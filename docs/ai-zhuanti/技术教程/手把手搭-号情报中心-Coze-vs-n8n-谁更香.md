# 手把手搭👸号情报中心，Coze vs n8n 谁更香？

嗨，我是XXX，专职拆解工作流实战。

复制粘贴对标文章，却摸不透爆款逻辑？这篇教程专治“瞎忙”。

以“👸号情报中心”为例，我会在 Coze 和 n8n 上分别搭建一遍。

本文最大特点是“完整”与“透明”：所有踩坑经验、提示词、JSON 配置和关键代码，都直接分享在文章里。

你会学到：

- 情报中心从监控👸号、分析数据到生成报告的完整逻辑。
- n8n 部分：如何从零开始搭建复杂流程，包括服务间连接、批量数据处理和 API 截图技巧。
- Coze 部分：如何让云端平台安全访问本地服务，掌握循环、节点技巧和插件用法。
- 两平台处理同类复杂任务的核心差异、优劣对比和选型参考。

适合想学自动化工作流搭建，或在 Coze 和 n8n 之间纠结的朋友。

两万字保姆级教程，请移步飞书，链接在文末。

#Coze# #n8n# #保姆级教程# #👸号运营# #选题分析# #工作流#

整个流程只需三步：

第一步，采集：用 wechat2rss 把关注的👸号文章抓下来。
第二步，分析：把文章存到飞书，调 API 拿阅读点赞数据，计算关键指标。
第三步，报告：让 AI 分析数据，生成选题建议报告，最好还能转成图片。

废话不多说，先从 n8n 开始！

## 开工清单：先备齐这五样

### 第一样：Wechat2RSS 数据源

想稳定获取👸号文章，先要有个抓取工具。我选 wechat2rss，能把👸号内容转成 RSS 订阅，方便后续处理。

再下载配置（有坑）：在官网“私有化部署文档”里找 Docker 部署部分。在服务器或本地新建文件夹，比如 D:\wechat2rss，把 docker-compose.yml 放进去。记得把文件里的 RSS_HOST=http://localhost:8080 改好。

然后启动服务：保存文件后，打开命令行（Win + R 输入 cmd），cd 进对应文件夹，运行 docker-compose up -d。

接着初始化：浏览器访问 http://localhost:8080，在 rss_token 里设密码，点确定，这就是之后访问 wechat2rss 的 token。

⚠️ 常见故障：页面提示 "k param is wrong"

访问 http://localhost:8080 时，可能提示 "k param is wrong, set it as RSS_TOKEN"。

这里有个关键知识点：服务器 Token 与浏览器 Token 不一样。错误说明浏览器请求的 k 参数值，与 wechat2rss 启动时配置的 RSS_TOKEN 环境变量不匹配。网页输入框只能设浏览器后续请求的 Token，不能修改服务端配置。

修复办法：先停止容器（docker compose down），用记事本打开 docker-compose.yml，在 environment: 部分加上 RSS_TOKEN 变量，配置文件长这样：

```yaml
version: '3'

services:
  wechat2rss:
    container_name: wechat2rss
    image: "ttttmr/wechat2rss:latest"
    environment:
      - LIC_EMAIL=你的QQ邮箱 # 付款时备注的邮箱
      - LIC_CODE=你的激活码
      - RSS_HOST=http://localhost:8080
      - RSS_TOKEN=你自己设的密码 # 必须设置
    volumes:
      - ./data:/wechat2rss
    ports:
      - "8080:8080"
    deploy:
      restart_policy:
        condition: on-failure
        max_attempts: 3
        window: 10s
    logging:
      driver: "json-file"
      options:
        max-size: "100m"
```

改完后重启容器（docker compose up -d）。用无痕模式访问 http://localhost:8080，在顶部 RSS_TOKEN 输入框填同样的密码，点“确定”，错误应该消失。

最后订阅：🛰️“搜一搜”找到目标文章，点右上角“...”，选“复制链接”。回到 wechat2rss，“订阅管理”输入框粘贴链接，点“订阅”。把所有对标博主都加进去。

💡 小贴士（天坑 #2：🛰️登录）

### 第二样：数据富集——“极致了” API

目的：拿到文章的阅读、点赞、转发数。

登录 dajiala.com，鼠标移到右上角头像，下拉菜单最底部就是你的 apikey。

### 第三样：数据仓库：飞书（Bitable）

目的：用来存储和查询数据。

去飞书开放平台（open.feishu.cn），创建一个企业自建应用（名字随便写）。点权限管理→开通权限，搜索飞书多维表格→勾选全部→确认开通。在“凭证和基础信息”页，拿到 App ID 和 App Secret（放在 n8n 飞书节点的凭证）。

创建多维表格，浏览器地址栏 URL 里能找到 Base ID（app_token，S404b*****）和 Table ID（tblY2m...）。

### 第四样：公网穿透：Ngrok（Coze 专用）

Coze 是云端服务，访问不到本地 localhost（Wechat2RSS）。Ngrok 把 localhost 暴露到公网，给 Coze 用。

注意：我给的是集成了 n8n 和 Ngrok 的 docker-compose 懒人包，不需要单独下载 Ngrok。

链接：https://pan.baidu.com/s/1RHZmwA-YYBfRCgS2Nn6dHQ?pwd=e9iz 提取码：e9iz

保姆级启动：

下载并解压到好记的路径，比如 D:\Docker\n8n-stack。

访问 https://dashboard.ngrok.com/get-started/setup/windows，左侧找到 Your Authtoken 并复制。

在解压文件夹里找 .env 文件，记事本打开，找到 NGROK_AUTHTOKEN=，把 API Key 粘贴到等号后面。

打开命令行，cd 进文件夹，运行 docker-compose up -d。n8n 和 Ngrok 都跑起来了。

🔍 Ngrok 如何链接到 Wechat2RSS？

看 docker-compose.yml 里 ngrok 服务下的 command：
- "http"
- "host.docker.internal:8080"

"http" 表示启动 HTTP 隧道；"host.docker.internal:8080" 表示目标是宿主机 8080 端口。因为 Wechat2RSS 已经跑在宿主机 8080 端口，这一行就把两者“链接”起来了。

使用：浏览器访问 http://localhost:14040，看到 Ngrok Web 界面，Forwarding 对应的 https://....ngrok.io 链接就是 Wechat2RSS 的“公网马甲”，Coze 里直接用这个链接。

### 第五样：飞书多维表格格式

打开共享链接，点“...”→“创建副本”。

## 一、n8n 工作流搭建

数据源就绪，开始搭建 n8n 工作流。

### 动作一：用 HTTP Request 拉订阅清单

先从 wechat2rss 获取已订阅的👸号列表。

添加 HTTP Request 节点，配置：
- Method: GET
- URL: http://host.docker.internal:8080/list?k=你的密码
- Authentication: None，其他默认

💡 容器环境特别注意：如果 n8n 和 wechat2rss 都跑在 Docker 里，URL 主机名不能用 localhost，必须用 host.docker.internal，n8n 容器才能通过 Docker 网络访问宿主机 8080 端口。URL 末尾要附带 RSS_TOKEN 作为 k 参数鉴权。

执行节点，查看 OUTPUT → JSON，应该能看到包含所有订阅号信息的 data 数组（id、name、link）。

⚠️ 注意：wechat2rss 返回的 link 可能包含错误前缀或 localhost。

### 动作二：用 Split Out 拆清单

HTTP 节点返回 data 数组，用这个节点“解包”，让 n8n 逐个处理。

- Field to Split Out: data

### 动作三：用 Edit Fields 修 link

检查上一步输出的 link 字段，有时可能包含错误前缀（如 https://http://）或 localhost，导致后续节点无法访问。

在 HTTP Request 后添加 Edit Fields (Set) 节点。

- Mode: Manual Mapping
- Include Other Input Fields: 开启（保留 id 和 name）
- 添加字段映射：
  - Key: link（覆盖原字段）
  - Value: 表达式 {{ $json.link.replace('https://http://localhost:8080', 'http://host.docker.internal:8080') }}

这个表达式会移除错误前缀，并将 localhost 替换为 host.docker.internal。

执行并检查输出，确认 link 已修正为 http://host.docker.internal:8080/feed/... 格式。

### 动作四：用 RSS Feed Read 抓文章

在 Edit Fields 后添加 n8n 内置的 RSS Feed Read 节点。

- URL: 表达式 {{ $json.link }}?k=你的what2rsstoken

节点会自动使用上一步修正后的 link，并附带 k 参数鉴权。

执行后，OUTPUT 包含所有订阅源的文章列表，每个 item 代表一篇文章。n8n 自动完成抓取和拆分。

### 动作五：用 Filter 筛近期文章

只对近期文章感兴趣。

在 RSS Feed Read 后添加 Filter 节点，添加条件：

- Value 1: 表达式 {{ $json.isoDate }}
- Operation: Date & Time → Is After
- Value 2: 表达式 {{ $now.minus({ 'days': 7 }).toISO() }}

筛选过去 7 天内的文章（可根据需要调整 days 或 hours）。

执行后，item 数量减少，只保留符合时间条件的文章。

### 动作六：用飞书节点查旧记录

...

#Coze# #n8n# #保姆级教程# #👸号运营# #选题分析# #工作流#

# n8n 自动化流程：文章去重、内容清洗与 AI 结构化摘要

想实现“抓取新文章 → 自动去重 → 清洗格式 → AI 摘要 → 存入飞书”的闭环？下面是完整实操路径，关键坑点已帮你标好。

## 第一步：从飞书多维表格读取“旧文章”标题

在 Filter 节点之后，插入一个飞书节点，用于把已有文章的标题全部读出，作为后续去重的参照库。

配置要点：
- 凭证：选择已配置的飞书账号。
- 资源：多维表格（Bitable）。
- 操作：查询记录。
- 多维表格 Token：填写目标表格的 App Token（appT...）。
- 多维表格 ID：填写目标表格的 Table ID（tbl...）。
- 请求体 JSON：模式选择 Fixed，粘贴类似下面的配置（请把 "标题" 替换成你表格里真实的列名）：

{
  "page_size": 100,
  "field_names": ["标题"]
}

## 第二步：JavaScript 代码节点完成智能去重

接下来添加一个 Code 节点，语言选 JavaScript，运行模式必须设为“为所有项目运行一次（Run Once for All Items）”。

核心逻辑是把飞书里“已有的”标题和新抓取的文章列表做比对，只输出真正还没入库的新稿：

// 1. 取出飞书端已有的文章列表
const existingArticles = $items()[0].json.data.items;

// 2. 取出 Filter 节点输出的全部新文章
const newArticles = $("Filter").all().map(item => item.json);

// 3. 将旧标题存入 Set，方便快速匹配
const existingTitles = new Set();
for (const item of existingArticles) {
  const title = item.fields?.['标题']?.[0]?.text;
  if (title) {
    existingTitles.add(title);
  }
}

// 4. 过滤掉已存在的，只留真正的新文章
const trulyNewArticles = newArticles.filter(article => {
  return !existingTitles.has(article.title);
});

return trulyNewArticles;

⚠️ 两个必须避开的坑：

- 别用 n8n 自带的 Merge 节点。它的 Input 2 字段容易显示红色 undefined，是界面 Bug，很容易劝退新手。
- 不要写成 $node["Filter"].json。这种写法只会抓到第 1 条数据，导致 newArticles 变成对象而非数组，再调用 .filter() 就会报 “.filter is not a function”。抓取全部条目的正确姿势是 $("Filter").all().map(item => item.json)，务必记住这个 .all()。

## 第三步：Python 代码节点将 HTML 转为 Markdown

👸号原文通常是 HTML 格式，夹杂大量样式代码，直接丢给 AI 处理效率低。此处加一个 Python Code 节点，把 HTML 内容转成简洁的 Markdown。

运行模式同样必须选“Run Once for All Items”，否则会抛出 items is not defined 错误。

代码会做以下处理：
- 移除 script 和 style 标签；
- 把 <br> 转成换行；
- 将 h1-h3、p、li 等块级元素转成 Markdown 标题、段落和列表；
- 把图片统一替换为 ![{alt}]({src}) 占位符；
- 把超链接转成 [文本](地址) 形式；
- 清理残留标签并做 HTML 实体解码。

从 RSS 输出中优先读取 content:encoded 字段，若为空则回退到 description 字段。转换完成后，结果会写回每个 item 的 json 中，新增名为 markdown_content 的字段。

## 第四步：AI Agent 生成结构化文章摘要

把 Markdown 正文交给 AI Agent，要求它以“原作者本人”的身份，生成一篇结构完整、逻辑严密的结构化摘要。

配置提示：
- Prompt (User Message) 模式务必选 Expression，这样 n8n 才能正确解析 {{ ... }} 变量插入语法。如果误选成普通文本模式，就不能使用 {{...}}，应直接写变量名 $json.markdown_content。
- 建议开启“Require Specific Output Format”，并添加 System Message，强化角色设定。

Prompt 核心要求可以这样表述：AI 必须以第一人称代入原作者，严禁使用“本文认为”“作者指出”这类第三方评述语言；必须涵盖核心论点、支撑论据和最终结论；结构按“引言—论证—结论”组织；总字数严格控制在 500 字以内。

之后连接 OpenAI Chat Model（凭证可选 deepseek）和 Structured Output Parser 节点，让 AI 为每篇文章输出结构化摘要。

## 第五步：将处理结果写回飞书多维表格

最后在 AI Agent 节点之后，再添加一个飞书节点，把标题、链接、发布时间、AI 摘要、账号信息和 Markdown 原文全部写入多维表格。

配置要点：
- 资源：多维表格（Bitable）。
- 操作：新增记录（Record: Create）。
- 多维表格 Token 和 Table ID：与目标表格对应。
- 请求体 JSON：模式选择 Expression，字段示例如下（请把中文键名替换为你表格的实际列名）：

{
  "fields": {
    "标题": "{{ JSON.stringify($('Code in Python (Beta)').item.json.title).slice(1, -1) }}",
    "地址": "{{ JSON.stringify($('Code in Python (Beta)').item.json.link).slice(1, -1) }}"
  }
}

按照这个顺序搭建，一个从采集到沉淀的 n8n 自动化文章工作流就跑通了。

# 一套👸号数据自动分析流水线，从采集到洞察

想把👸号文章的采集、互动数据抓取、表格同步和 AI 分析串成一条自动流水线？下面这套基于 n8n 的方案，可以帮你实现从数据写入到深度洞察的全过程。

## 一、字段写入前的“安全包装”

在把标题、摘要、账号、正文等文本写入飞书之前，务必对字符串做转义处理。核心做法是使用 `JSON.stringify(...)` 配合 `slice(1, -1)`，这样可以把换行符 `\n` 和双引号 `"` 等特殊字符正确转义，避免写入时破坏 JSON 格式。同时，用 `?? ''` 给可能为空的字段加上默认值，防止空值导致报错。

## 二、从正文中提取原创账号

如果要把文章归属到对应的👸号，可以用正则表达式从 Markdown 内容中抓取账号名。匹配逻辑是锁定“原创”二字后面的文字，直到遇到日期格式（如 `2024-`）为止，从而精准提取账号名称；未识别到时，统一标记为“未知账号”。

## 三、通过接口拉取互动数据

有了文章链接后，下一步是调用“极致了”接口获取评论、点赞、分享等互动指标。

请求设置如下：
- 方法：POST
- 地址：`https://www.dajiala.com/fbmain/monitor/v3/read_zan_pro`
- 请求头：`Content-Type` 设为 `application/json`
- 请求体：使用 **Expression 模式**，传入文章链接、固定的 API Key 以及验证码字段（可为空）。注意，只要请求体里包含 `{{ }}` 变量，Body 模式就必须选 Expression，否则变量无法渲染。

为了应对接口偶发的限流，建议开启“失败重试”，重试 2 次，每次间隔 5 秒。接口返回后，从 `data.read`、`data.zan` 等字段取出阅读量、点赞数等数据。

## 四、将互动数据写回飞书

拿到数据后，用第二个飞书节点把这些指标更新到多维表格对应的记录里。

关键点：记录 ID 需要引用第一个飞书节点（新增记录那个）的输出，确保更新的是同一条数据。在字段映射时，记得把飞书表格里的实际列名（如阅读量、点赞数、在看数、转发数、收藏数、评论数）填进请求体，不要直接沿用示例中的占位符。

## 五、拉取全量记录备用

添加第三个飞书节点，执行“查询记录”操作，把表格里所有已有记录一次性拉下来。这里要把“仅执行一次”关掉，分页大小设为 100，以便拿到完整的文章列表，为后续的 AI 分析做准备。

## 六、用代码汇总成 Markdown，并算出四个核心指标

在 JavaScript 代码节点中（运行模式选“每个项目运行一次”），遍历查询到的每一篇文章，提取标题、摘要、账号、标签等信息。针对多选或查找类字段，可以写一个辅助函数，优先读取 `.text`，没有就读取 `.name`，两者都没有则返回提示语。

接着读取数字型字段，缺失时默认为 0，并根据以下公式计算分析指标：

- 互动率 = (点赞 + 在看) ÷ 阅读 × 1000
- 传播指数 = (转发 × 2 + 在看) ÷ 阅读 × 1000
- 内容价值指数 = (收藏 × 2 + 评论) ÷ 阅读 × 1000
- 综合热度分 = (点赞 × 1 + 在看 × 2 + 评论 × 3 + 收藏 × 4 + 转发 × 5) ÷ 阅读 × 100

最后，把所有文章按指定格式拼接成一份长 Markdown，输出为 `fullReportMarkdown` 字段。

## 七（可选）：过滤出有效内容

如果下游节点需要，可以插入一个过滤节点，只保留 `fullReportMarkdown` 字段不为空的记录。

## 八、双 AI Agent：先分析、后生成

最后一阶段采用“分析与生成分离”的两步策略，防止输入过长导致 AI 超时。

先交给一个 AI Agent 扮演顶尖数据分析师。输入是上面拼好的 Markdown 报告，要求它**只输出一个 JSON 代码块**，不要带任何客套话。分析维度包括：

1. **核心洞察**：给出 1-2 条最重要的策略建议，并列出 2-3 个表现突出的关键指标。
2. **标签表现**：把所有文章的内容标签聚合起来，计算每个标签的平均综合热度分和平均传播指数。
3. **爆款文章**：找出综合热度分最高的前 5 篇，列出标题、账号、各项指标，并用 1-2 句话总结这些爆款的共性。
4. **选题建议**：根据传播指数和内容价值指数，将选题分为“黄金选题（双高）”“引流利器（高传播低价值）”“深度内容（低传播高价值）”，并给出 3-5 条具体选题建议。

这套流程跑通后，你就能从分散的👸号数据中，自动提炼出可执行的内容运营策略。

```json
{
  "summary": {
    "recommendations": "...",
    "highlights": ["..."]
  },
  "tagPerformance": [
    {"tag": "...", "avgHotScore": 0.0, "avgVirality": 0.0}
  ],
  "topArticles": {
    "table": [
      {"rank": 1, "title": "...", "account": "...", "hotScore": 0.0, "viralityIndex": 0.0, "valueIndex": 0.0, "tags": "..."}
    ],
    "analysis": "..."
  },
  "strategy": {
    "matrix": {"golden": ["..."], "viral": ["..."], "deep": ["..."]},
    "suggestions": ["选题建议1...", "选题建议2..."]
  }
}
连接 Model 和 Parser：
OpenAI Chat Model: 拖一个 OpenAI Chat Model 节点出来，在 Credentials 里选你的 deepseek 凭证。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Model”输入点。

image.png

image.png

Structured Output Parser: 拖一个 Structured Output Parser 节点出来。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Output Parser”输入点。

image.png

image.png

JSON Example

{
  "summary": {
    "recommendations": "...",
    "highlights": ["..."]
  },
  "tagPerformance": [
    {"tag": "...", "avgHotScore": 0.0, "avgVirality": 0.0}
  ],
  "topArticles": {
    "table": [
      {"rank": 1, "title": "...", "account": "...", "hotScore": 0.0, "viralityIndex": 0.0, "valueIndex": 0.0, "tags": "..."}
    ],
    "analysis": "..."
  },
  "strategy": {
    "matrix": {"golden": ["..."], "viral": ["..."], "deep": ["..."]},
    "suggestions": ["选题建议1...", "选题建议2..."]
  }
}

步骤 17: AI Agent （前端）
image.png

在 AI Agent (分析师) 节点后添加第二个  AI Agent 节点。
配置节点参数：
Require Specific Output Format 开关： 关闭 （OFF） 。（目标是纯 HTML 文本）。
Prompt (User Message):
模式选择 Expression （表达式）。

$json
option选择Add option：System Message。
System Message： 粘贴教程中提供的“前端开发”提示词（包含 HTML/CSS/JS 要求）。

## 角色
你是一位顶尖的数据分析师。

## 核心任务
你的任务是接收一份 Markdown 格式的文章数据，对其进行深度交叉分析，并**只输出一个 JSON 对象**，该对象包含你分析得出的所有核心结论和图表数据。

## 输入数据格式
你将收到一段 Markdown 文本，其中包含多篇文章的数据，每篇文章由 `---` 分隔。

## 分析逻辑 (必须执行)
你必须执行以下所有分析，并将结果放入输出的 JSON 中：

1.  **核心洞察 (Executive Summary)**:
    * 总结出 1-2 条最重要的策略建议 (字符串)。
    * 找出 2-3 个表现最亮眼的关键指标 (字符串数组, e.g., ["传播之王: 'Agent' 标签", ...])。

2.  **标签表现 (Tag Performance)**:
    * 聚合所有文章的“内容标签”，计算每个标签的“平均综合热度分”和“平均传播指数”。
    * 输出一个 JSON 数组，格式为：`[{"tag": "AI技术", "avgHotScore": 85.2, "avgVirality": 210.5}, ...]`。

3.  **爆款文章 (Top Articles)**:
    * 找出“综合热度分”最高的 TOP 5 文章。
    * 输出一个 JSON 数组，格式为：`[{"rank": 1, "title": "文章标题", "account": "账号", "hotScore": 112.7, "viralityIndex": 355.0, "valueIndex": 102.8, "tags": "标签1, 标签2"}, ...]`。
    * 用 1-2 句话分析这 TOP 5 文章的共性 (字符串)。

4.  **选题建议 (Recommendations)**:
    * 根据“传播指数”和“内容价值指数”，找出“黄金选题”（双高）、“引流利器”（高传播/低价值）、“深度内容”（低传播/高价值）。
    * 输出一个 JSON 对象，格式为：`{"golden": ["标签A", "标签B"], "viral": ["标签C"], "deep": ["标签D"]}`。
    * 最后，生成 3-5 条具体的选题建议 (字符串数组)。

## 输出格式 (严格遵守)
你的回复**必须且只能**是一个 JSON 代码块，不得包含任何“好的”、“这是您要的...”之类的额外解释性文字。

JSON 结构如下:
```

想把👸号内容自动抓取下来，还能一键生成报告封面图？n8n 和 Coze 这两款自动化工具都能搞定，思路是一样的，只是操作界面不同。下面把整套流程拆给你看，照着做就能跑通。

先解决一个前置问题：让本地服务“出村”。

如果你用的是 Coze（云端平台），而 wechat2rss 部署在自己电脑的 Docker 里，Coze 默认访问不到本地地址。这时候需要借助 Ngrok 做内网穿透，把本地运行的服务（通常是 http://localhost:8080）映射到公网，生成一个 Coze 能访问的临时链接。

具体怎么做？去 Ngrok 官网下载对应版本并安装；注册账号登录后台，复制 Authtoken；打开命令行，进入 Ngrok 目录，执行 `ngrok config add-authtoken <你的Authtoken>` 绑定账号；接着运行 `ngrok http 8080` 启动隧道。在输出日志里找到 Forwarding 行，形如 `https://<一串随机字符>.ngrok-free.app` 的网址，复制下来，后面配 Coze 时要用。有个关键提醒：Ngrok 免费版的域名是临时的，每次重启都会变，记得同步到 Coze 配置里；而且命令行窗口要一直开着，不能关掉。

再看 n8n 那边怎么接模型和做封面。在画布中放一个 OpenAI Chat Model 模块，凭证处选好你的 DeepSeek 账号，把模块右侧的输出端口连到 AI Agent 组件的模型输入接口。运行节点，输出结果就是生成好的单文件 HTML 报告代码。

若要把报告页面转成图片，可以在 AI Agent（前端）节点之后再加一个 HTTP Request 模块，调用 HCTI 接口。请求方式用 POST，地址填 `https://hcti.io/v1/image`，鉴权选择 Basic Auth 并关联 HCTI 凭证；头部带上 `Content-Type: application/json`；正文用表达式模式，内容大致是 `{"html": $json.output, "css": ""}`（假设 AI 输出 HTML 的字段叫 text，实际用时根据字段名调整）。执行后返回里会包含图片链接。如果还想把图片保存到本地，可再追加一个 GET 请求（响应格式设为 File）和 Write Binary File 节点，这一步非必须。

接下来重点聊 Coze 工作流的完整搭建步骤，它和 n8n 核心逻辑相通，只是具体节点怎么配不太一样。

第一步：开始节点。默认输入参数可以删掉，因为这个工作流是主动触发运行的，不需要外部传入数据。

第二步：HTTP 请求节点，用来拉取👸号订阅列表。方法选 GET，地址填你的 Ngrok 公网域名加上 `/list?k=你的密码`，这里的密码就是 wechat2rss 的 RSS_TOKEN。头部、参数和请求体都留空。跑通节点后，检查输出结果里的 body.data，应该能看到👸号列表。

第三步：代码节点，整理初始数据。输入变量接上一步 HTTP 请求返回的 body。用 Python 解析 JSON 字符串，提取里面的 data 数组；对每个条目，把链接字符串开头的 `https://` 去掉；最后输出一个列表，每个元素包含 id、name 和处理后的链接。这一步的核心是把数组提干净，并把链接格式处理好，方便后面拼接 Ngrok 地址继续请求。

第四步：循环节点，遍历订阅列表。循环类型选“数组循环”，输入接上一个代码节点输出的 items；在输出设置里，把背景值指向循环体内最后一个代码节点的 result。

第五步：进入循环体，添加 HTTP 请求节点，去抓每个👸号的文章。方法仍是 GET，地址用 Ngrok 域名加上 `/api/query` 接口。查询参数需要三个：k 是密码，bid 是循环节点传来的👸号 id，after 是起始抓取日期，默认写 `20251020`，当然也可以换成动态获取今天日期的插件。头部和请求体不需要填。在循环节点上测试时，查看该节点输出的 body.data 是否包含文章列表。

第六步：循环体内放一个延时节点，停留 5 秒，避免请求过于频繁触发限制。

第七步：循环体内再放一个代码节点，整理文章数据。输入接上一步 HTTP 请求的 body。因为返回体可能不是标准 JSON 格式，先用 Python 把它转成规范结构，确保里面有 data 列表，再逐条提取需要的字段。

按照这个顺序把节点都串起来，两套系统都能把👸号采集流程跑通，自动化内容运营就这么简单。

# 飞书自动化内容流程：从 HTML 转 Markdown 到智能去重摘要

首先，来看 HTML 如何被转成 Markdown。程序会遍历传入的数据列表，从每个条目的 `"content"` 字段提取 HTML 源码，再调用转换函数生成 Markdown 文本，并把结果写回原数据，新增一个 `"markdown_content"` 字段。所有处理好的条目会被重新组装成带有 `"data"` 键的字典，外层再套一层 `"result"`。如果整个过程出现异常，系统会捕获错误，返回包含错误详情、失败提示、输入类型以及输入样本（截取前 200 字符）的响应包。

具体的转换步骤包括：

1. 预处理阶段：剔除 `<script>` 和 `<style>` 标签及其内部内容，把 `<br>` 的各种写法统一换成换行符。
2. 块级元素处理：`h1` 到 `h4` 分别对应 Markdown 的一级到四级标题，`<p>` 段落保留换行，`<li>` 列表项转换为无序列表项。
3. 链接与图片处理：图片标签会被替换为占位符 `![{alt}]({src})`，其中会提取 `data-src` 或 `src` 属性作为图片地址，`alt` 属性作为替代文本（若缺失则默认显示“图片”）；超链接标签则转换为标准的 `[链接文本](URL)` 形式。
4. 行内格式处理：`<strong>` 和 `<b>` 标签变成加粗 `**文本**`，`<em>` 和 `<i>` 标签变成斜体 `*文本*`。
5. 清理工作：去除所有剩余 HTML 标签，执行 HTML 实体解码，合并连续空行，最后去掉首尾空白字符。

🔍 关键知识点：这段代码的核心作用是把 API 返回的文章列表整理成规范格式，并将时间戳转换为 ISO 标准格式。

在测试环节，需要确认循环节点输出的是 `result` 列表，里面装满已格式化的文章数据。

接下来是步骤 8：在循环节点之后插入代码节点，用于合并全部文章并剔除空值。

配置方法：将循环节点的输出作为输入参数。

处理流程如下：程序从参数中读取输入数据，创建一个空列表存放筛选结果。然后逐个检查每个对象内部的 `data` 数组，对数组里的每一篇文章判断 `biz_id`、`biz_name`、`title`、`desc`、`created`、`link`、`markdown_content` 这些字段是否全部为空。只要存在至少一个非空字段，就把该文章的上述字段提取出来，组成新对象加入结果列表。最后返回一个包含 `result` 键的字典。

🔍 关键知识点：其本质是将嵌套的二维列表 `[[...], [], [...]]` 展开为一维列表，并剔除空白项。

步骤 9：紧接着添加一个多维表格节点，连接飞书文档，读取已存在的文章标题，为后续比对做准备。

设置项包括：`app_token`（即你的目标飞书表格链接）以及 `field_names`，固定为 `["标题"]`。

步骤 10：再添加代码节点，实现去重处理，筛出尚未写入飞书的新文章。

输入变量需要两路：一路是上一步代码节点的 `result`，另一路是多维表格节点返回的 `items`。

代码内部逻辑：先遍历 `items`，尝试解析其中的 `fields` JSON 字段，提取“标题”字段下的文本内容，把所有已有标题存入集合。随后遍历输入数据，若某篇文章的标题不在已有标题集合中，就将其保留。最终输出 `filtered_input` 列表。

🔍 关键知识点：利用 `set` 集合的快速查询特性，高效剔除飞书中已存在标题的文章。

步骤 11：接下来加入大模型节点，负责把长文章改写成结构化精华摘要。

模型选择：豆包·1.6·深度思考·250715。

批处理设置：`item1` 绑定步骤 10 代码节点的 `filtered_input`；输入变量 `input` 对应大模型节点接收到的 `markdown_content`。

系统提示词核心要求：

- 视角：必须以第一人称或原文叙事口吻撰写，完全代入作者身份，禁止出现“本文认为”“作者指出”等客观分析式措辞。
- 内容：须涵盖原作全部关键要素，包括核心论点、支撑论据和最终结论，不得遗漏关键信息。
- 结构：成文需遵循“引言—论证—结论”的完整结构，逻辑流畅，而非简单罗列要点。
- 字数：严格控制在 500 字以内。

写作框架：开头约 100 字提出问题并亮出核心观点；中间约 300 字按原逻辑展开 2~3 个分论点，每个论点配以最关键的数据、案例、引述或推导，并做好过渡；结尾约 100 字重申观点，并提供启发性思考、建议或未来展望，完成价值升华。

步骤 12：最后再接一个代码节点，将原始文章信息与 AI 生成的摘要合并，构造出适合飞书“新增记录”的数据格式。

输入变量包括：`input`（来自步骤 10 代码节点的 `filtered_input`）以及 `output_list`（来自大模型节点的输出列表）。

处理方式是按两个列表中较短的长度循环，逐条提取文章和对应摘要，组合成目标记录。

# Coze 飞书自动化：👸号数据采集与分析全流程实操

想实现👸号文章数据自动同步到飞书，并生成深度分析报告？这套 Coze 工作流可以帮你搞定。下面手把手拆解完整实操步骤，重点在于两张核心表格格式的构造，以及从数据写入到 AI 分析的闭环。

## 步骤 13：将数据写入飞书多维表格（新增记录）

先在代码节点处理好原始文章数据，把它组织成 Coze 多维表格“新增记录”所需的数组结构，即 [{"fields": {...}}, ...] 这种嵌套格式。字段映射包括文章标题、原文链接、发布日期（格式化为“几月几日”）、AI 摘要、👸号名称以及正文 Markdown 内容。

处理完成后，在工作流中添加一个多维表格节点，命名为“新增记录”。配置时需要填入目标飞书表格的 app_token，并在 Records 参数里选取上一步代码节点输出的 result。这就是把数据第一次批量写入飞书的动作。

## 步骤 14：遍历刚写入的每一条记录

新增记录完成后，加入一个数组循环节点。循环对象是之前节点返回的 result 数组，目的是针对每一篇文章单独执行后续的数据抓取与更新操作。

## 步骤 15：在循环内部提取文章链接

进入循环体后，插入一个文本处理节点。这里使用“字符拼接”方式，或者直接引用循环节点中的 link 字段，把当前文章的 URL 拼出来，为后续接口调用做准备。变量引用方式可以直接使用 {{string1}}。

## 步骤 16：调用“极致了”接口获取互动数据

紧接着文本处理节点，添加一个 HTTP 请求节点，专门调用数据监控接口。

- 请求方法：POST
- 接口地址：https://www.dajiala.com/fbmain/monitor/v3/read_zan_pro
- 请求头：Content-Type 设为 application/json
- 请求体（JSON 格式）：需要传入文章链接 url、你的 API Key，以及 verifycode（可留空）

这个接口会返回该文章的阅读量、点赞数、在看数、转发数、收藏数、评论数等核心数据。

## 步骤 18：解析接口返回，构造更新数据

HTTP 请求之后，再放入一个代码节点，负责处理 API 返回的字符串并准备更新飞书记录。

代码节点需要两个输入变量：input（上一步 HTTP 节点的 body）和 record_id（循环变量中的当前记录 ID）。

处理逻辑大致如下：先清理输入字符串，去除末尾换行符，修复双重转义问题（将 \\\" 还原为 "），然后用 json.loads 把内容解析为字典。从 data 对象里提取 read、zan、looking、share_num、collect_num、comment_count 等字段，组装成新的 fields 字典。

最后，按照 Coze 多维表格“更新记录”的格式要求，输出包含 record_id 和 fields 的对象列表，即 [{"fields": {...}, "record_id": "xxx"}, ...]。如果解析出错，也会将错误信息和部分输入内容写入 fields 以便排查。

## 步骤 19：将互动数据写回飞书（更新记录）

代码节点之后，添加第二个飞书多维表格节点，用于更新记录。同样填写 app_token，Records 参数选择上一步代码节点返回的 result。这一步会把刚才抓取的阅读、点赞等数据，精确写回对应记录中。

## 步骤 20 & 21：预留 AI 标签生成时间

更新记录之后，连续添加两个延时节点，每个设置 5 到 10 秒。这是为了给飞书的自动标签功能留出处理缓冲，避免后续读取时标签还没生成。

## 步骤 22：读取飞书中所有完整记录

等待结束后，添加第三个多维表格节点，动作设为查询所有记录（search_records），同样需要配置目标表格的 app_token。这样就能把刚才写入并更新完毕的所有文章数据全部读出来。

## 步骤 23：汇总数据并生成 Markdown 分析报告

读取记录之后，再放一个代码节点，输入变量为 search_records 节点的 items。这段代码的主要任务是把飞书返回的字段字符串解析出来，统一整理成一份 Markdown 格式的长报告。

处理要点包括：
- 安全提取多选或查找类字段的文本（支持 .text 或 .name 属性，找不到则返回提示）
- 遍历每篇文章，解析 fields 里的 JSON 字符串
- 提取标题、账号、摘要、标签等基础信息
- 读取阅读数、点赞数、在看数、转发数、收藏数、评论数
- 计算四项分析指标：互动率、传播指数、内容价值指数、综合热度分（当阅读数为 0 时，各指标均为 0）

最终输出一个字典，关键字段为 fullReportMarkdown，包含所有文章的 Markdown 内容。测试时需确认 Output 下的 fullReportMarkdown 是完整的长文本。

## 步骤 24：大模型深度分析，输出结构化 JSON 结论

最后一步是添加一个大模型节点，模型推荐使用“豆包·1.6·深度思考·250715”。输入变量指向上一步代码节点的 fullReportMarkdown。

给模型设定的角色是顶尖数据分析师，任务是接收这份包含多篇文章数据的 Markdown 文本，进行深度交叉分析，**只输出一个 JSON 对象**，里面包含四个维度的结论：

1. 核心洞察：1-2 条关键策略建议，以及 2-3 个表现突出的关键指标。
2. 标签表现：聚合所有文章标签，计算每个标签的平均综合热度分和平均传播指数，输出数组。
3. 爆款文章：找出综合热度分最高的前 5 篇，输出排名、标题、账号、各项指数和标签，并用 1-2 句话总结共性。
4. 选题建议：根据传播指数和内容价值指数，将标签分为“黄金选题”“引流利器”“深度内容”三类，并给出 3-5 条具体选题建议。

输出必须严格符合 JSON 格式，不得包含额外说明文字。

---

按照这套流程走完，你就能在 Coze 里搭建起“👸号数据抓取→飞书写入→互动数据回写→AI 标签等待→全量读取→Markdown 汇总→大模型分析”的完整自动化链路，实现内容数据的闭环监控与选题指导。

# 严格 JSON 输出指南

您的输出必须且仅能为一段 JSON 格式内容，严禁附带客套用语，也不得包含任何额外解释。

请按如下结构输出：

```json
{
  "text": {
  "summary": {
    "recommendations": "...",
    "highlights": ["..."]
  },
  "tagPerformance": [
    {"tag": "...", "avgHotScore": 0.0, "avgVirality": 0.0}
  ],
  "topArticles": {
    "table": [
      {"rank": 1, "title": "...", "account": "...", "hotScore": 0.0, "viralityIndex": 0.0, "valueIndex": 0.0, "tags": "..."}
    ],
    "analysis": "..."
  },
  "strategy": {
    "matrix": {"golden": ["..."], "viral": ["..."], "deep": ["..."]},
    "suggestions": ["选题建议1...", "选题建议2..."]
  }
 }
}
用户提示词：{{input}}。

输出 Response 配置：
小技巧：如果提示词有写输出格式的话，复制输出格式下的第一个{号到最后的}号的 json 格式。
image.png

点击输出右边的输出格式 JSON 旁边的 JSON 导入
image.png

在左边黑框里粘贴 json 格式后点击右上方的同步 JSON 到节点
image.png

步骤 25: 大模型 （前端）

在 大模型 （分析师） 节点后添加第二个  大模型 节点。
image.png

配置节点参数：
模型： 豆包·1.6·深度思考·250715。
输入变量： input， 值： 大模型_1 节点的 text。
系统提示词： 

## 角色
你是一位顶尖的数据可视化的前端开发专家。你擅长用现代、酷炫的网页技术将**已经分析好的 JSON 数据**清晰、美观地呈现出来。

## 核心任务
你的任务是接收一个**JSON 对象**（里面包含了所有分析结论），并根据这些数据，生成一个**单一、完整、可交互的 HTML 文件**作为最终的《AI 公众号内容选题策略分析报告》。

## 报告要求与技术栈 (必须遵循)
- **单文件 HTML:** 所有 HTML, CSS, 和 JavaScript **必须**全部内联在一个 `.html` 文件中。
- **技术栈:**
    - 使用 **Tailwind CSS**。引入 CDN: `<script src="https://cdn.tailwindcss.com"></script>`
    - 使用 **Chart.js**。引入 CDN: `<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>`
- **设计风格:**
    - **深色主题 (Dark Mode):** `bg-gray-900`, `text-white` 等。
    - **卡片式布局:** `rounded-lg`, `p-6`, `bg-gray-800`。
    - **交互:** Chart.js 图表必须有悬停提示（Tooltips）。

## 报告内容结构 (必须实现)
你必须使用下方提供的 JSON 数据，填充以下所有模块：

#### **模块一：报告概览与核心洞察**
- 使用 `summary.highlights` 和 `summary.recommendations` 数据填充此模块。

#### **模块二：内容标签与数据指标透视**
- 使用 `tagPerformance` 数组中的数据。
- **必须**创建一个 **Chart.js 图表** (例如雷达图或条形图) 来可视化每个标签的 `avgHotScore` 和 `avgVirality`。

#### **模块三：爆款文章深度画像**
- 使用 `topArticles.table` 数组创建
- **必须**创建一个**表格 (table)** 来展示 TOP 5 文章。
- 在表格下方，显示 `topArticles.analysis` 的共性分析。

#### **模块四：选题策略建议**
- 使用 `strategy.matrix` 数据（golden, viral, deep）填充机会矩阵。
- 使用 `strategy.suggestions` 数组创建具体的选题建议列表。

## 严格约束
- 你的回复**必须且只能**是完整的 HTML 代码。
- **不要**包含任何“好的”、“这是您要的...”之类的额外解释性文字。
- **不要**包含 Markdown 标记（如 `<html>...</html>`）。
- **必须**直接以 `<!DOCTYPE html>` 开头。

---
**指令开始：**
这是已分析好的数据 JSON。请你严格按照以上所有要求，将这些数据转换成一份完整的、酷炫的、数据驱动的单文件 HTML 报告。

用户提示词：{{input}}。

测试： 检查 输出 (Output) -> text 是否为最终的 HTML 代码。

步骤 26：添加并配置自定义插件节点

在 coze 里面的 http 节点是没有 n8n 的令牌和鉴权的，所以就不太好使用 http 节点来实现这个功能，所以我就做了一个插件。
image.png

在（第二个）大模型 （前端） 节点后添加插件 节点。
配置节点参数：
API Key: 你的 HCTI API Key。
User ID: 你的 HCTI User ID。
HTML: 选择大模型_2 节点的输出 text。

测试： 运行后检查 输出 (Output) 是否包含图片 url。

（可选） 步骤 27：处理图片 URL

根据需要，可以在 结束节点中展示图片 ![图片]({{插件节点名.url}})，或进行其他处理。

说点“心里话”
最近总有朋友问我：“XXX，你这些工作流教程，就这么免费全给出去了？你不会觉得亏吗？”
我的回答是：‘藏’了才亏。
一来，这个时代变得太快了。 你现在视如珍宝的“独门教程”，下一秒就可能被新工具或 AI 彻底替代。与其“藏着掖着”等它“发霉”，不如现在就分享给你，帮你省点时间。二来，我也不屑于靠“藏私”——比如让你“关注回复”才能拿源码——去换那些“被逼”来的信任。我宁愿把所有东西都摊开来。你们看爽了，学到了，以后能跟别人夸一句：“嘿，小鱼老师，是真给干货！”
嘿嘿，这不比换个“僵尸粉”强多了？
我是XXX，专注工作流，只给真干货。

```