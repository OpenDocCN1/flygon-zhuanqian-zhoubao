# 飞书多维表格+自动化工作流：AI新闻自动采集全流程实操

想让AI新闻自动汇总、去重、摘要，并整齐地沉淀到飞书多维表格里？这篇指南手把手带你搭建一套完整的新闻采集管道，从表格搭建、数据清洗到AI摘要与结构化存储，一步到位。

## 准备工作：新建飞书多维表格

如果你还没有飞书多维表格，先访问这个地址新建一个：https://arhw4sutfj.feishu.cn/drive/home/

新建完成后，参照下图设置表格字段，确保字段名称与示例保持一致：

[此处插入字段设置截图]

接下来，从浏览器地址栏提取两个关键标识：多维表格Token和多维表格ID。它们出现在类似这样的链接里：

https://arhw4sutfj.feishu.cn/base/多维表格token?table=多维表格id&view=vewu5r5Nbx

把这两个值分别填入工作流对应的配置项中：

[此处插入配置填写截图]

随即配置过滤与排序规则，JSON格式如下：

{
  "filter": {"conjunction": "or","conditions": [
    {"field_name": "创建时间","operator": "is","value": ["Today"]},
    {"field_name": "创建时间","operator": "is","value": ["Yesterday"]}
  ]},
  "sort": [{"field_name": "日期","order": "desc"}]
}

这条规则表示：只抓取“创建时间”为今天或昨天的记录，并按日期降序排列。

## 提取历史标题并完成两层清洗

工作流的第一步是把已有的新闻标题提取出来，并进行两层清洗：

- 软清洗：统一全角/半角字符，剔除不可见空白与零宽字符，把多余空格折叠为一个，保持标题可读。
- 硬归一：转为小写、去掉所有空白和标点符号，生成仅用于匹配的“标题键”，展示时仍保留原标题。

还要兼容飞书富文本字段，因为标题可能是字符串、数组或嵌套对象，需要把所有片段拼接成一段完整文本。

下面是可直接使用的处理代码，已适配字符串、数组及常见富文本对象结构：

```javascript
// —— 通用清洗：可读标题（软清洗） + 匹配键（硬归一）——
function softClean(title) {

  let s = String(title || '').normalize('NFKC'); // 全/半角统一

  // 去不可见/特殊空白（零宽、NBSP、中文空格等）

  s = s.replace(/[\u00A0\uFEFF\u200B-\u200D\u2060\u00AD\u2000-\u200A\u202F\u205F\u3000]/g, '');

  // 折叠其余空白为一个空格（保留标点与可读性）

  s = s.replace(/\s+/g, ' ').trim();

  return s;

}

function hardKey(title) {

  return softClean(title)

    .toLowerCase()

    .replace(/\s+/g, '') // 去所有空白

    // 去标点与符号：仅用于匹配键，展示仍用“标题”

    .replace(/[（）()【】\[\]《》<>“”"‘’'.,!?！？、:：;；\-·—_，。~`^&|/\\+*=…]/g, '')

    .trim();

}

// —— 关键：把富文本的所有片段拼起来 ——

// 兼容 string / 数组（富文本段）/ 对象（text/content/plain_text/elements/rich_text）

function flattenToString(v) {

  if (typeof v === 'string') return v;

  if (Array.isArray(v)) return v.map(flattenToString).join('');

  if (v && typeof v === 'object') {

    // 优先常见字段

    if (typeof v.text === 'string') return v.text;

    if (v.text && typeof v.text === 'object') return flattenToString(v.text);

    if (v.plain_text) return String(v.plain_text);

    if (v.value) return String(v.value);

    if (Array.isArray(v.elements)) return v.elements.map(flattenToString).join('');

    if (Array.isArray(v.rich_text)) return v.rich_text.map(flattenToString).join('');

    // 兜底：拼所有 string 字段

    return Object.values(v).map(flattenToString).join('');

  }

  return '';

}

try {

  const input = $input.all();

  const seen  = new Set();

  const out   = [];

  for (const it of input) {

    const records = Array.isArray(it.json?.data?.items) ? it.json.data.items : [it.json];

    for (const rec of records) {

      const f = rec?.fields || {};

      const raw = flattenToString(f['标题'] ?? f.标题);

      if (!raw) continue;

      const title = softClean(raw);   // 可读版本（保留标点、合并空白）

      const key   = hardKey(title);   // 匹配键

      if (!key || seen.has(key)) continue;

      seen.add(key);

      out.push({ json: { 标题: title, 标题_key: key } });

    }

  }

  return out.length ? out : [{ json: { warn: '无历史标题' } }];

} catch (e) {

  return [{ json: { error: e.message } }];

}
```

代码会遍历所有输入记录，提取“标题”字段，生成可读标题和匹配键，自动过滤空值和重复项，最后输出去重后的标题列表；如果没有任何数据，则返回一条警告提示。

## 新旧标题对比与去重

有了历史标题后，需要把刚抓取的新标题与已有标题做“A减B”比对，只保留真正新出现的新闻。

在Merge节点中搜索并配置：
- 匹配字段：标题_key
- 合并模式：保留不匹配项（即只保留新标题）

[此处插入Merge节点配置截图]

如果想在内存中直接完成最简版去重，也可以用下面这段代码。它为每条记录计算标题键，用Set记录已出现过的键，重复的标题会被丢弃，只保留第一条：

```javascript
function softClean(title) {

  let s = String(title || '').normalize('NFKC');

  s = s.replace(/[\u00A0\uFEFF\u200B-\u200D\u2060\u00AD\u2000-\u200A\u202F\u205F\u3000]/g, '');

  s = s.replace(/\s+/g, ' ').trim();

  return s;

}

function hardKey(title) {

  return softClean(title)

    .toLowerCase()

    .replace(/\s+/g, '')

    .replace(/[（）()【】\[\]《》<>“”"‘’'.,!?！？、:：;；\-·—_，。~`^&|/\\+*=…]/g, '')

    .trim();

}

const seen = new Set();

const out = [];

for (const it of $input.all()) {

  const raw = it.json['标题'] ?? it.json.title ?? '';

  const title = softClean(raw);

  const key   = hardKey(title);

  if (!key || seen.has(key)) continue;

  seen.add(key);

  out.push({ json: { ...it.json, 标题: title, 标题_key: key } });

}

return out;
```

## 内容补全与AI摘要（可选）

有些来源只有标题没有正文，或者正文太短，这时可以启用Firecrawl兜底抓取。

触发条件：内容字段长度小于30时才走Firecrawl。
请求配置：GET https://api.firecrawl.dev/v1/search，携带Authorization Bearer令牌，查询参数带上标题、limit=3，并指定scrapeOptions返回markdown格式。取回结果中第一个非空的markdown内容，回填到“内容”字段。数据量大时，建议加上“按批次拆分+等待1秒”的节点，防止触发频率限制。

拿到正文后，可以用DeepSeek的大模型做结构化摘要。先去https://platform.deepseek.com/api_keys获取API Key（充值10元足够长期使用）。

LLM节点设置温度不超过0.3，指令示例：

把你收到的新闻信息都整理成干净的格式，内容需要总结为摘要，以下是新闻：
标题：{{标题}} 内容：{{内容}} 日期：{{日期}} 链接：{{链接}} 媒体：{{媒体}}
注意：不要修改标题的内容。

紧接着接一个结构化输出解析器，要求AI按照固定JSON Schema输出，字段包括标题、日期、内容、媒体、链接。记得在AI Agent节点勾选“要求特定输出格式”，否则解析器节点不会显示。

期望的JSON结构如下：

{
  "标题":"xxxx",
  "日期": "",
  "内容": "国内第一个 ai 大模型诞生了",
  "媒体":" 国内媒体新",
  "链接":"http://www.baidu.com"
}

最后用Set节点把AI返回的output字段回填到主数据流，覆盖或补充标题、日期、内容、媒体、链接。

## 写入飞书多维表格（结构化沉淀）

数据清洗完毕后，使用飞书节点（bitable:table:record:add）把记录写入多维表格。

字段映射示例：

{
  "fields":{
    "标题":"{{标题}}",
    "日期":"{{北京时间格式化表达式}}",
    "内容":"{{去除HTML标签后的纯文本，并把换行替换为空格}}",
    "链接": {"text":"AI新闻原文","link":"{{链接地址}}"},
    "媒体":"{{媒体}}"
  }
}

日期格式化建议使用北京时间（Asia/Shanghai），确保写入飞书的时间准确。内容写入前建议剔除HTML标签和不可见控制字符，避免表格显示异常。

两点注意：
1. 如果运行时报错，大概率是飞书应用权限不足。把错误信息贴到飞书开放平台或咨询AI助手，开通对应权限即可。
2. 多维表格必须建立在飞书云盘中，否则可能报错。

为防止飞书风控，写入操作建议包裹在“按批次拆分（每批20条）+ 每批间隔1秒”的节点中。

[此处插入飞书节点配置截图]

## 可选扩展：飞书机器人与日历

如果你还希望把新闻推送到飞书群聊，可以对接飞书机器人。同时，飞书日历功能也可以关联进来，方便查看接下来的日程。开通日历权限的方式同上，直接在飞书开发文档中查询即可。

如果需要把数据查回多维表格用于日历展示，过滤条件同样设为“创建时间是今天或昨天”。

日历时间范围表达式示例：

开始时间：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) }}
结束时间：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) + 604800 + 86399 }}

## 可选扩展：写入Notion知识库

除了飞书，你也可以把新闻归档到Notion。

1. 使用Notion创建页面节点，写入元数据。
2. 使用HTTP PATCH请求 `/v1/blocks/{id}/children`，把前面生成的内容块作为子区块追加到页面正文中。

## 错误处理与可观测性

为了让工作流更稳定，建议加上：
- Error Trigger节点：任何环节报错时，自动向飞书群或Slack发送提醒，包含错误摘要和trace_id。
- 在关键Set节点中记录trace_id、数据来源、耗时、批次索引等信息，方便后续排查问题。

## 可复制的实用代码片段

以下是工作流中常用的代码表达式，可直接复制：

1. 北京时间格式化
{{ new Date($json.pubDate || $json.date || $json.发布时间).toLocaleString('zh-CN',{ timeZone:'Asia/Shanghai', hour12:false }).replace(/\//g,'-').replace(',','') }}

2. 仅保留今天的数据
（参考前述“只保留今天”的过滤代码，直接复制即用）

3. URL转MD5
（参考前述去重步骤中的代码，直接复制）

4. 批处理限速模式
- 拆分批次：batchSize = 20
- 批次结束后等待1000ms，然后返回拆分节点，直到没有剩余数据

5. HTTP请求失败重试
- 勾选“失败时重试”
- 最大尝试次数：3
- 重试间隔：1000毫秒
- 抓取长页面时，建议将超时时间提高到20–30秒

6. Firecrawl搜索接口
- HTTP请求 → 查询参数：q={{标题}}、limit=3、scrapeOptions={"formats":["markdown"]}
- Header：Authorization: Bearer <你的密钥>

7. HTML转纯文本思路
去掉标签、脚本和SVG；进行段落化；超长文本建议分段（每段1500–2000字），便于Notion子区块或大模型处理。

8. “A减B”去重范式
- Merge → Combine by field
- 匹配字段：{{$json['标题']}}
- 合并模式：keepNonMatches（仅保留新标题）

## 常见问题复盘清单

1. 只拿到摘要，没有正文：Firecrawl搜索时记得带上 scrapeOptions.formats:["markdown"]。
2. 批量触发429错误：抓取和写入环节都要拆分批次+等待；HTTP节点勾选重试。
3. HTML抽取为空或乱码：目标网站可能改版或选择器失效；建议开启错误触发告警，并回退到Firecrawl或RSS源。
4. Notion写入失败：检查字段名和类型是否与数据库Schema一致，确认标题字段是title类型。
5. 时区错位：所有“今天/日期”相关逻辑统一按亚洲上海时区处理，表达式中已内置。
6. 文章创建时间出错且出现重复：优化分页查询逻辑和标题匹配方式。

## 没有RSS源怎么办？

如果目标网站不提供RSS，可以直接爬取网页内容，核心工具依然是Firecrawl。

- 官网：http://firecrawl.dev/
- GitHub：https://github.com/mendableai/firecrawl

按这套流程搭建完成后，你就拥有了一套从新闻抓取、去重、AI摘要到飞书结构化存储的全自动化管道，以后每天只需查看飞书多维表格，就能掌握最新的AI动态。