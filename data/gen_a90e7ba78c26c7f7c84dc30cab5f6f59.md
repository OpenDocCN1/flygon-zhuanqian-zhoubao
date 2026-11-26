# 用 n8n 把公众号变成 RSS，8 步走完整流程

想在 RSS 阅读器里追更微信公众号？用 n8n 搭建一套自动化工作流，就能把公众号文章抓取、筛选、去重，再同步到飞书多维表格。下面是完整实操步骤，关键细节和踩坑点都标注好了。

## 第一步：运行 HTTP 节点，确认数据结构

先执行 HTTP 节点，查看 OUTPUT → JSON 视图。你应该能看到一个名为 `data` 的数组，里面装着每个订阅号的 `id`、`name` 和 `link`。

**鉴权要点**：URL 末尾需要附带你的 `RSS_TOKEN`，作为 `k` 参数进行鉴权。鉴权方式选择 `None`，其余选项保持默认即可。

**⚠️ 注意**：`wechat2rss` 返回的 `link` 有时会带上错误前缀，或者直接是 `localhost` 地址，这会导致后续节点无法正常访问。

## 步骤 2：Split Out - 拆分列表

HTTP 节点返回的是一个 `data` 数组，需要把它“解包”，才能让 n8n 逐条循环处理。

[PRE0]

+   Field to Split Out: `data`

## 步骤 3：Edit Fields - 修复路径

上一步完成后，请仔细检查 OUTPUT 中的 `link` 字段。有时它会包含错误的前缀（如 `https://http://`）或使用了 `localhost`，这会导致后续节点无法访问。

[PRE1]

操作方法：

1.  在 HTTP Request 节点后添加一个 Edit Fields (Set) 节点。
1.  配置节点参数：

    +   **Mode**: Manual Mapping
    +   **Include Other Input Fields**: 务必打开（ON），以保留 `id` 和 `name` 字段。
    +   点击 Add Field 添加一个字段映射：

    +   **Key**: `link`（覆盖原字段）
    +   **Value**: 使用表达式（Expression）

[PRE2]

该表达式会移除可能的错误前缀，并将 `localhost` 替换为正确的 `host.docker.internal`。

执行节点，检查 OUTPUT，确认 `link` 字段已修正为 `http://host.docker.internal:8080/feed/...` 格式。

## 步骤 4：RSS Feed Read - 获取所有文章

使用 n8n 内置的 RSS Feed Read 节点可以方便地获取 RSS 内容。

[PRE3]

1.  在 Edit Fields 节点后添加一个 RSS Feed Read 节点。
1.  配置节点参数：

    +   **URL**: 使用表达式（**Expression**）

[PRE4]

节点会自动使用上一步修正后的 `link`，并附带 `k` 参数进行鉴权。

执行节点，OUTPUT 会包含来自所有订阅源的文章列表，通常每个 `item` 代表一篇文章。n8n 这个节点会自动完成抓取和拆分，很方便。

## 步骤 5：Filter - 筛选指定时间范围的文章

我们只对近期发布的文章感兴趣。

[PRE5]

1.  在 RSS Feed Read 节点后添加一个 Filter 节点。
1.  配置节点参数，点击 Add Condition 添加条件：

    +   **Value 1**: 使用表达式 `fx` `{{ $json.isoDate }}`（RSS Feed Read 节点提供的标准日期字段）
    +   **Operation**: Date & Time -> Is After
    +   **Value 2**: 使用表达式 `fx` `{{ $now.minus({ 'days': 7 }).toISO() }}`（筛选过去 7 天内的文章。可根据需要调整 `days` 或使用 `hours`）

执行节点，OUTPUT 的 `item` 数量会减少，只保留符合时间条件的文章。

## 步骤 6：飞书查询记录 - 获取旧数据

把飞书里所有“旧文章”的标题拉出来，准备和“新文章”对比。

[PRE6]

[PRE7]

1.  在 Filter 节点后添加一个 Feishu 节点。
1.  配置节点参数：

    +   **Credential**: 选择你的飞书凭证。

[PRE8]

[PRE9]

    +   **Resource**: 多维表格（Bitable）
    +   **Operation**: 查询记录（Record: Create）
    +   **多维表格 Token**: 填写目标表格的 App Token（appT...）。
    +   **多维表格 ID**: 填写目标表格的 Table ID（tbl...）。
    +   **请求体 JSON（Body）**:

        +   模式选择 **Fixed**。
        +   粘贴以下 JSON（请将 "标题" 等中文键名替换为你飞书表格中对应的实际列名 ！):

[PRE10]

## 步骤 7：Code - 去重

用 JavaScript 对比 Filter（新）和 Bitable（旧）两个列表，只输出“真正的新文章”。

[PRE11]

+   配置节点参数：

    +   **Language**: JavaScript
    +   **Mode**: Run Once for All Items（为所有项目运行一次）

> 🔍 踩坑实录 #1：为什么不用 Merge 节点？
>
> “n8n 自带的 Merge 节点，我劝你别用。它的 Input 2 Field 永远显示红色 undefined（就像咱俩遇到的），这是个界面 Bug，能把新手吓死。”

> 🔍 踩坑实录 #2：n8n 的“天书语法”
>
> “这个坑，我赌 9 成的新手都会掉进去。我一开始用 `$node["Filter"].json`，以为能拿到‘Filter’节点的所有文章。但 n8n 不这么想。”
>
> “这个语法只会抓取第 1 个条目，导致 `newArticles` 是个对象（Object），而不是数组（Array）。你对一个对象用 `.filter()`，它当然报错：`.filter is not a function`。”
>
> “💡 Pro-Tip（划重点）: 抓取全部条目的正确姿势是 `$("Filter").all().map(item => item.json)`。记住这个 `.all()`，这才是它和 `$node` 语法的核心区别。”

## 步骤 8：Code（Python）- HTML 内容转 Markdown

公众号原文是 HTML 格式，包含大量样式信息，不利于 AI 处理。我们需要将其转换为更简洁的 Markdown 格式。

[PRE13]

+   配置节点参数：

    +   **Language**: Python
    +   **Mode**: Run Once for All Items（为所有项目运行一次）

> ⚠️ 第三个注意点：Code 节点的 Mode 设置！
>
> 此处必须选择 Run Once for All Items 模式，因为代码需要处理包含多篇文章的输入列表（items）。若选择 Run Once for Each Item，会导致 `items is not defined` 错误。