[PRE0]

## 2）仅保留今日内容（表达式）
（代码见第 5 步「当天筛选」，直接复制即可）

## 3）URL 转 MD5（代码）
（参见第 7 步，直接复用）

## 4）分批次限流处理（范式）
1）拆分批次：Split In Batches，batchSize 设为 20
2）每批处理完后等待 1000 毫秒，循环返回 Split，直到 noItemsLeft

## 5）HTTP 请求失败重试（设置）
1）开启 Retry on Fail
2）Max Tries = 3，Wait Between Tries (ms) = 1000
3）抓取长页面时，将 Timeout 适当调高至 20–30 秒

## 6）Firecrawl /search 接口请求（HTTP Request → Query）
+ q={{$json.标题}}、limit=3、scrapeOptions={"formats":["markdown"]}
+ Header：Authorization: Bearer <key>

## 7）HTML 转纯文本清洗（思路）
+ 剔除标签、脚本及 SVG；进行段落化；长文章切分为 1500–2000 字一段，便于写入 Notion children 或交给 LLM

## 8）“新旧对比去重”（Merge → Combine by field）
+ fieldsToMatchString = {{$json['标题']}}，joinMode = keepNonMatches（只保留新标题）

## 七）常见坑（复盘清单）
1）只拿到摘要没正文：Firecrawl /search 记得带 scrapeOptions.formats:["markdown"]
2）批量触发 429：抓取与写入外包给 Split + Wait；HTTP 节点勾选 Retry
3）HTML 抽取为空或乱码：站点改版或选择器失效；配置 Error Trigger 告警，回退到 Firecrawl 或 RSS
4）Notion 写入失败：字段名或类型与数据库 Schema 不一致，或标题字段不是 title 类型
5）时区偏差：课程中所有“今天/日期”字段统一使用 Asia/Shanghai（表达式内已处理）
6）文章创建时间异常且出现重复：需在分页查询和标题匹配两个环节优化

[PRE1]

[PRE2]

## 八）补充方案
如果目标站点没有 RSS 源，可以直接抓取网页，核心工具是 FireCrawl。

1. FireCrawl：http://firecrawl.dev/
2. FireCrawl Github：https://github.com/mendableai/firecrawl
3. FireCrawl 参数说明：https://docs.firecrawl.dev/advanced-scraping-guide

节点安装：
[PRE3]

[PRE4]

配置节点凭证：
[PRE5]

前往 Firecrawl（https://www.firecrawl.dev/app/api-keys）复制你的 API Key：
[PRE6]

[PRE7]

核心调用方式：
[PRE8]

再配合 AI Agent 进行处理：
[PRE9]

提示词参考如下：
[PRE10] 输出必须是合法的 JSON，或任意可直接被 JSON 解析器使用的 Markdown 格式。

若未匹配到任何新闻文章，请返回空数组 []。

保证结果唯一性：剔除重复的 URL。

# 示例

输入 Markdown（片段）:

Markdown

...

[深度分析：新的全球贸易协定将如何影响市场]( /2025/08/15/analysis-global-trade-deal)

...

[观点](/opinion)

...

[了解我们的团队](/about-us)

...

基础 URL:

https://example-news.com

期望的 JSON 输出:

JSON

[
  {
    "title": "深度分析：新的全球贸易协定将如何影响市场",
    "url": "https://example-news.com/2025/08/15/analysis-global-trade-deal"
  }
]

# 输入数据

基础 URL: {{ $json.data.metadata.url }}

Markdown 内容:

{{ $json.data.markdown }}

[PRE11]