# 用 n8n 搭建热点新闻自动采集流水线

本期带来一套 n8n 自动化抓取热点资讯的实战工作流，帮你实现每日定时聚合、清洗去重、结构化入库。

我是小石学长，行动家加强营和 AI 智能体行动营的教练。

核心技术点涉及：爬虫、Firecrawl、RSS 订阅、飞书集成等。

该流程参考秋芝的架构进行升级，重点攻克去重机制与时区不一致的痛点。

你会学到一套低风险、高稳定、易扩展的资讯采集打法——优先 RSS/API，其次 Firecrawl 半托管抓取，最后才用 HTML 解析。掌握 Split In Batches + Wait 限流，去重 + 持久化做“冷静大脑”，最终亲手搭出可用的热点资讯工作流。

## 一）工作流全景图（先给概览，再讲细节）

### 1、PPRR 四步走（感知→策划→执行→复盘）

![](img/20c2076da477b8d3707183a7f87e0b80.png)

1）感知：Schedule Trigger 定时触发、RSS 源、Webhook

2）策划：Set / Code 统一字段、选定处理策略

3）执行：Split In Batches + Wait 限速，配合 HTTP / HTML / Firecrawl 取正文

4）复盘：去重、落库（Feishu Bitable / Notion）、告警监控（Error Trigger）

### 2、本期目标

1）每天定时把多路 RSS 聚合起来 → 清洗去重 →（可选）Firecrawl 抓正文 →（可选）LLM 摘要统一 → 写入飞书 Bitable / Notion

![](img/588d85c2706f46d7bbd318fbb6302b5d.png)

## 二）准备工作与环境

### 1、所需工具

1）一台可用的 n8n 环境（本地/云端/Docker 均可）

2）多个 RSS 订阅源

3）目标存储：飞书 Bitable 或 Notion（二选一或全用）

4）可选：Firecrawl API Key、LLM Key（做正文抓取/摘要）

补充：RSS 是什么？（Really Simple Syndication/简易信息聚合）

![](img/9b3ea567b5968ce267d48bb02ea5d29d.png)

注意：RSS 订阅链接也是有时间范围的，如果过期了需要替换

### 2、凭证清单（先配好，后续直接引用）

1）飞书：**Feishu Credentials**（应用凭证，Bitable 读写权限）

在N8N中安装飞书节点

保存当前工作流后在左下角打开设置

![](img/7a32beca49dd7c2fb87133b8055074c8.png)

进行安装

![](img/cb266095fa5e1719960ce97bec9e939f.png)

![](img/31cac646248cc548b86bd0aa00594981.png)

返回刚刚的地方进行安装即可

![](img/2d364ef0e03a966ffcbfcdf9dfeb9dcb.png)

别的类似的外部节点也都是这样安装即可。

然后回到工作流页面就能去进行使用了。

![](img/ceb0ef2f1d3582dbb45f8a792ac94bc0.png)

飞书凭证获取：

在飞书节点创建新的凭据

![](img/d21d7b0d202b6017668a22d870228a8c.png)

去到飞书开发者平台：[https://open.feishu.cn/?lang=zh-CN](https://open.feishu.cn/?lang=zh-CN)

如果不知道在哪里找，飞书开发者平台的搜索功能已经接入了AI，直接问问题即可

我想要appid和appsecret

![](img/a755474add0db36b9438fdcf49f7a334.png)

后续即可根据这个步骤进行查找，复制到我们飞书里面。

![](img/1c8cee0310e3d5f975177d0cc250abba.png)

填完之后进行保存即可在N8N中操作飞书

![](img/e9669100d7a8a82a7cea3afe92318538.png)

如果报错，把这个报错信息复制到飞书开发平台助手里面，或者直接点击报错详情，去开通对应权限

![](img/ad8f73605c14142c1ee598d9c35aa998.png)

2）Notion：**Integration Token**（勾选数据库访问）

3）Firecrawl：**Bearer Token**

4）LLM：OpenAI / DeepSeek / ChatGLM 等任一账号

## 三）核心节点“上手就会用”

1、触发类

1）**Schedule Trigger**：到点开工。设“每天 09:01”即可每日拉资讯。

2）**Webhook / Respond to Webhook**：即时指令触发；IM 场景先回“收到，处理中…”，后台继续跑。

2、控制流

1）**IF（红绿灯）**：{{$json.statusCode === 200}} 才放行；HTTP 节点勾 **Continue On Fail**，用 IF 接住失败分支。

2）**Switch（立交桥）**：按 {{$json.channel}} 或 {{$json.tool\_name}} 分路（wechat/feishu/telegram 或由 LLM-Planner 决定的工具）。

3）**Merge（汇合点）**：把“正文块”和“页面 ID”合到一条 item 再写 Notion；常用 **Combine** 与 **Append**。

4）**Split In Batches（分餐出锅）**：一批 20 条，批间 **Wait 1000ms**，不触发限流。

5）**Wait（等灯器）**：批间暂停/定点继续/等待回调。

3、数据加工

1）**Set**：短期记忆/统一字段。把“标题/内容/日期/链接/媒体”统一好，下游不乱。

2）**Code**：瑞士军刀。去重、哈希、时间格式化、拼 Notion children blocks 都能做。

4、抓取与解析

1）**RSS Feed Read**：最稳渠道，拿结构化数据；必要时可忽略自签证书（可信源才用）。

2）**HTTP Request**：万能抓手；加 UA/超时/重试，连各类 API。

3）**HTML**：CSS 选择器提取正文（如👸号 #page-content），再交给 Code 清洗。

4）**Firecrawl**：当 RSS 没有/正文太短时，用 /search 或 /scrape 兜底，scrapeOptions.formats:\["markdown"\] 直取正文。

5、落地存储

1）**飞书 Bitable**：结构化沉淀，便于筛选/报表/二次流转。

2）**Notion**：知识库归档，正文可用 children 追加。

## 四）三层“采集金字塔”（稳定度优先）

1、优先 RSS / 官方 API（最稳）

1）RSS 自带结构化；用 **Set** 统一 schema 即可落库。

2）配合 **RSSHub Radar** 快速发现订阅源或 RSSHub 规则。

2、半托管抓取 Firecrawl（高效）

1）/search：搜索 + 正文抽取一步到位（要正文请加 formats:\["markdown"\]）。

2）/scrape / /crawl：单页或递归抓站点；并发、代理、Stealth、Webhook 可控。

3、兜底 HTML 解析（灵活但易碎）

1）HTML 节点 + CSS 选择器抽取；结构变动易碎，需监控失败并准备回退。

2）不可信 HTML 先清洗再下游（防 XSS）。

## 五）动手：从 0 到 1 搭“热点资讯自动收集”

### 1、创建工作流 & 定时启动

1）拖 **Schedule Trigger**：每天 09:01（贴近团队节奏）

![](img/3a8392cfe25f4fe5e893bd66c9fd5d5e.png)

注意⚠️：需要激活工作流之后才能定时执行任务，且执行的时间一般是你安装docker的系统的网络时间

（如果你开了魔法，那会在你的魔法当地的时间执行，比如美国早上九点零五，并不是北京时间早上九点零五）

![](img/5303bf704e5f86dbcdc5780460eddeca.png)

解决方案：设置好容器的时间，比如docker 参考我们之前部署的命令 用的是上海的时间（和北京时区时间是一致的）

### 2、接入 4 路 RSS

1）**RSS Feed Read** ×4（示例 用浏览器打开）

1.  [https://rsshub.app/aibase/news](https://rsshub.app/aibase/news)

2.  [https://www.qbitai.com/feed](https://www.qbitai.com/feed)

3.  [https://plink.anyfeeder.com/weixin/AI\_era（或你常看👸号的](https://plink.anyfeeder.com/weixin/AI_era%EF%BC%88%E6%88%96%E4%BD%A0%E5%B8%B8%E7%9C%8B%E5%85%AC%E4%BC%97%E5%8F%B7%E7%9A%84) RSS 转链）

4.  你自选 一些国内科技源

更多的RSS可以通过这个谷歌插件获得：

RSSHUB插件：[https://chromewebstore.google.com/detail/rsshub-radar/kefjpfngnndepjbopdmoebkipbgkggaa](https://chromewebstore.google.com/detail/rsshub-radar/kefjpfngnndepjbopdmoebkipbgkggaa) 

安装后固定到浏览器边框

![](img/8aee1c0ae95891084aa5a1d6db9800ce.png)

到对应的想要订阅的页面，通过右上角这个RSSHub插件即可，有些页面没有就暂时没办法订阅

![](img/7598f4b7bb644eb81743d6dee7ae1260.png)

2）每路接 **Limit(6)**：防单源刷屏

![](img/1d82035871f956d4c0adfa28f27973af.png)

### 3、统一字段（Set：标题/日期/内容/链接/媒体）

1）标题：{{$json.title}}

2）日期：{{$json.pubDate || $json.date}}

3）内容：{{$json.content || $json\['content:encodedSnippet'\]}}

4）链接：{{$json.link || $json.guid}}

5）媒体：填该源名称（如“腾讯科技/量子位/聚合网站”）

![](img/640b072d16d3d2573497b733cfd9438a.png)

### 4、合并四路数据

1）拖 **Merge（多输入）** 合流，大拼盘产出

![](img/989bf8a5f0b3a49d2815cd96dbbf251e.png)

### 5、只保留“今天”的新闻（北京时间）

1）**Filter/IF** 用下式（比较“年月日”）

暂时无法在飞书文档外展示此内容

![](img/7c6701e83b678fc767c2166241c0007a.png)

### 6、（可选）外部去重：A−B

![](img/9d9c68958805f45fd31b589d6b06fadc.png)

1）查询表格现有内容 **Bitable：record:search** 拉“今天/昨天”已入库标题集合

如果你之前没有飞书多维表格，就需要新建一个 网址：[https://arhw4sutfj.feishu.cn/drive/home/](https://arhw4sutfj.feishu.cn/drive/home/)

![](img/12b97afef0dff6df725536ca095b7231.png)

![](img/10e7fe74202f8b0e7942079a956e6811.png)

表格字段要设置和下图一样的

![](img/bed031e39761b87abfa25884e28aa248.png)

然后在浏览器中的这两个地方分别是多维表格token和多维表格id

![](img/d5beb2bcee42c38dfc0c4392f4c377bc.png)

[https://arhw4sutfj.feishu.cn/base/多维表格token?table=多维表格id&view=vewu5r5Nbx](https://arhw4sutfj.feishu.cn/base/%E5%A4%9A%E7%BB%B4%E8%A1%A8%E6%A0%BCtoken?table=%E5%A4%9A%E7%BB%B4%E8%A1%A8%E6%A0%BCid&view=vewu5r5Nbx)

填到如下对应的内容

![](img/1e8f1891b9c8baf7be66134171fd10fc.png)

对应json

暂时无法在飞书文档外展示此内容

2）**Code** 提取 提取历史标题 →

![](img/dceb508252dc38d9ab09992cabb9c773.png)

暂时无法在飞书文档外展示此内容

3）筛选A减B-去重 **Merge → Combine by field**：fieldsToMatchString = 标题\_key，joinMode = keep Non-Matches（只保留新标题）

搜索Merge节点

![](img/7e67b233e196ce4a55ed60c79a2c8ff7.png)

![](img/7e47ce65fc8bc4ca61dd9c2e3c6dfd26.png)

### 7、内存去重（最低可行）

把从RSS搜到的标题相同的只保留一份数据

暂时无法在飞书文档外展示此内容

![](img/3963ab8b27c9214fdd001406d2480721.png)

### 8、（可选）抓正文 —— Firecrawl 兜底 可以不用

1）**IF**：当 {{$json.内容?.length < 30}} 才走 Firecrawl

2）**HTTP Request**：GET [https://api.firecrawl.dev/v1/search](https://api.firecrawl.dev/v1/search)

1.  Headers：Authorization: Bearer <key>

2.  Query：q={{$json.标题}}、limit=3、scrapeOptions={"formats":\["markdown"\]}

3.   3）取 results\[\].markdown 首个非空回填 内容

4.   4）量大时包一层 **Split In Batches(20) + Wait(1000ms)**

### 9、（可选）摘要标准化 —— LLM + Structured Output

DeepseekAPIKey获取：[https://platform.deepseek.com/api\_keys](https://platform.deepseek.com/api_keys)

在这里进行充值即可，10元可以用很久

1）**LLM Chain**（Temperature ≤ 0.3）

暂时无法在飞书文档外展示此内容

![](img/db9673fa5e76745948e0acabb5f1f31c.png)

2）**Structured Output Parser**：兜底 JSON 语法

记得AI Agent节点要勾选 Require Specific Output Format 才会显示这个节点的连接处

![](img/4daa43260148c8df2fe65025fa86fbdf.png)

![](img/788f748b0f30fdbfeab01a5087a3b559.png)

具体内容

暂时无法在飞书文档外展示此内容

3）**Set**：把 output.\* 回填主字段

![](img/506007df0149bb3ca037cb859f64331c.png)

暂时无法在飞书文档外展示此内容

### 10、写入飞书 Bitable（结构化沉淀）

![](img/76d109e3afe9fca2f32a09d2f988fbac.png)

1）**Feishu Node（bitable:table:record:add）**

我们操作的是飞书里面的多维表格

![](img/c6baca03cef2dd963fbe4f2af6e0e169.png)

如果不知道多维表格Token和多维表格ID在哪里拿 请参考

暂时无法在飞书文档外展示此内容

如果你在执行工作流的过程中报错了，那大概率是飞书的具体权限不行，把这个报错复制到飞书开放平台或者去问豆包，然后开启对应权限即可。

![](img/cd51bbacae711ed263a616809a54021f.png)

另外要注意⚠️，多维表格建立在云盘中，不然可能报下面这个错误

![](img/a29ded72c3587a4bf0e60e156d899602.png)

2）**Split In Batches + Wait** 包住（20 条/批，1s 间隔），避免风控

![](img/f01e35bfc92f4034a7faedcddd2957c9.png)

### 11、（可选）发送到飞书机器人

如果还想发到飞书群里面，那就要结合飞书机器人。也可以结合飞书里面的日历来看自己接下来的日程。

我们先开通日历功能权限，也和上面一样的道理，直接在飞书开发文档里面提问即可。

![](img/aef22166ae96217636b0293c0def1c97.png)

![](img/42e70ecc83d3672f6841152e1442ee0e.png)

![](img/b39d06ee23a5a083ab9d8c2f782ac0ba.png)

# n8n 热点资讯自动采集：RSS 订阅、智能去重、多端落库

想让 AI 圈的热点自动汇总到飞书多维表或 Notion，却担心漏掉重要内容、时区错乱、接口限流？这份指南手把手教你用 n8n 搭建一套稳定可扩展的资讯采集线。核心打法是“优先走 RSS/官方接口，不够再用 Firecrawl 补抓，HTML 解析只做最后兜底”，并叠加分批限速、统一北京时间、持久化去重，把自动化流程从“演示版”真正推向生产环境。

## 流程全景：四阶段闭环

整套自动化遵循“感知—规划—执行—复盘”的路径：

- 感知：Schedule Trigger 定时启动、RSS 订阅、Webhook 即时触发。
- 规划：Set 节点统一字段，Code 节点决定处理路线。
- 执行：Split In Batches 分批处理，配合 Wait 暂停，通过 HTTP、HTML 或 Firecrawl 拉取正文。
- 复盘：去重过滤、写入飞书 Bitable / Notion，Error Trigger 捕捉异常并发送告警。

目标形态：每日定时聚合多路 RSS → 内容清洗与去重 →（可选）Firecrawl 抓正文 →（可选）LLM 生成标准摘要 → 写入飞书 Bitable 或 Notion。

![](img/f0182ce803642a66e7e6dc65d7b4eccd.png)

日期区间表达式（参考）：
- 开始时刻：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) }}
- 结束时刻：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) + 604800 + 86399 }}

![](img/17cc77575f74463c5ffecbaa69ac7d85.png)

![](img/3d68ed3378e72b3d6f2b45401809d38a.png)

## 上线前必备：环境与凭证

确保以下条件已就绪：

- 一台可用的 n8n 实例（本地、云端或 Docker 均可）
- 若干 RSS 源
- 目标存储：飞书 Bitable 或 Notion（可二选一，也可全部使用）
- 可选：Firecrawl API Key、LLM Key（用于抓取正文与生成摘要）

提前配置好下列凭证：

1. 飞书：访问飞书开发者平台获取 AppID 与 AppSecret，在 n8n 中创建具备 Bitable 读写权限的凭证。安装飞书节点后，在流程设置里引用。若报错，可将错误信息复制到飞书开发平台助手排查缺失权限。
2. Notion：集成 Token，并勾选数据库访问权限。
3. Firecrawl：Bearer Token。
4. LLM：OpenAI、DeepSeek、ChatGLM 等任一账号。

## 核心节点速览

**触发类**
- Schedule Trigger：按固定时间启动，例如每天早上 9:01。
- Webhook / Respond to Webhook：即时触发，可先回复“收到，处理中…”，再在后台继续执行。

**控制流**
- IF：仅当状态码为 200 时放行；HTTP 节点开启“继续执行失败”，失败分支由 IF 接住。
- Switch：依据渠道或工具名称分流，如🛰️/飞书/Telegram，或由 LLM 规划器决定。
- Merge：把正文块与页面 ID 合并为同一条记录，再写入 Notion。
- Split In Batches：每批 20 条，批间暂停 1 秒，避免触发限流。
- Wait：批次间隔、定点继续或等待回调。

**数据加工**
- Set：充当短期记忆，统一标题、内容、日期、链接、媒体来源等字段。
- Code：执行去重、哈希计算、时间格式化、拼接 Notion 子区块等操作。

**抓取与解析**
- RSS Feed Read：最稳定的结构化数据源；对可信源可忽略自签证书。
- HTTP Request：通用抓取工具，添加 UA、超时与重试，连接各类 API。
- HTML：使用 CSS 选择器提取正文，再经 Code 清洗；注意不可信 HTML 先清洗，防止 XSS。
- Firecrawl：当 RSS 缺失或正文过短时兜底，使用 /search 或 /scrape，并带上 scrapeOptions.formats:["markdown"] 直接获取正文。

**落地存储**
- 飞书 Bitable：结构化沉淀，便于筛选、报表与二次流转。
- Notion：知识库归档，正文可通过子区块追加。

### 12、（可选）写入 Notion（知识库归档）

1）**Notion Create Page**：写入元数据

![](img/a05cfee96108a098c77fcec20f5aa8bf.png)

2）**HTTP PATCH /v1/blocks/{id}/children**：把前面 Code 节点生成的 blocks 作为正文 children 追加

### 13、收尾 & 观测（可选）

1）**Error Trigger**：任意节点报错 → 飞书群/Slack 发送提醒（附摘要 + trace_id）

2）关键 **Set** 记录 trace_id/source/cost_ms/batch_index 等，便于排错

![](img/d5dd02d061e33b5d8a8e4c6689d1cbfb.png)

![](img/ea2d6b7e14535cb5f7c17f1051797b31.png)

## 三层采集塔（稳定为先）

**第一层：RSS / 官方 API（最稳）**
RSS 自带结构化，统一 schema 后直接落库。可配合 RSSHub Radar 插件快速发现订阅源。

**第二层：Firecrawl 半托管抓取（高效）**
/search 一步完成搜索与正文抽取（需加 formats:["markdown"]）；/scrape / /crawl 支持单页或递归抓站，并发、代理、隐身模式、Webhook 均可控。

**第三层：HTML 解析兜底（灵活但易碎）**
HTML 节点 + CSS 选择器提取；页面结构一旦变动就容易失效，需配套失败监控与回退方案。

## 从零搭建：热点资讯自动收集

### 1、新建流程并设定时触发

拖入 Schedule Trigger，设为每天 09:01。注意：流程需激活后才会定时执行，且按 Docker 所在系统的网络时间运行。若你使用了代理，可能会按代理所在地区的时间执行，因此建议将容器时区设为上海时间（与北京时间一致）。

### 2、接入四条 RSS 源

添加 4 个 RSS Feed Read 节点，示例源：
- https://rsshub.app/aibase/news
- https://www.qbitai.com/feed
- https://plink.anyfeeder.com/weixin/AI_era
（或你常用的👸号 RSS 转链）

每路后面接一个 Limit 节点，设为 6，防止单一来源刷屏。更多 RSS 源可通过浏览器插件“RSSHub Radar”获取。

### 3、字段统一化

使用 Set 节点统一以下字段：
- 标题：{{$json.title}}
- 日期：{{$json.pubDate || $json.date}}
- 内容：{{$json.content || $json['content:encodedSnippet']}}
- 链接：{{$json.link || $json.guid}}
- 媒体：填写来源名称，如“量子位/腾讯科技/聚合网站”

### 4、汇总四路信息

使用 Merge（多输入）节点将四路数据汇聚为一个大拼盘。

### 5、仅保留当日新闻

用 Filter/IF 节点，基于东八区时间比较“年月日”，过滤掉非当日条目。

### 6、（可选）外部去重：A 减 B

查询表格中已有的“当日/昨日”标题集合，仅保留新标题，实现增量写入。

![](img/04261af395828067d226defb36f03890.png)

![](img/24ec5d3e8f17e455ec13968bda1a3b23.png)

## 可直接复用的片段

1. **东八区时间格式化（表达式）**
   使用东八区时间戳计算表达式，将当前时间对齐至当日零点。

2. **当日过滤（表达式）**
   沿用步骤 5「仅保留当日」里的代码，直接复制。

3. **URL → MD5（Code）**
   参考相关步骤代码，直接复用。

4. **批处理限速（范式）**
   - Split In Batches：batchSize = 20
   - 批尾 Wait 1000ms → 返回 Split，直到 noItemsLeft

5. **HTTP 失败重试（设置）**
   - 勾选“失败时重试”
   - Max Tries = 3，Wait Between Tries (ms) = 1000
   - 长页面抓取可将 Timeout 提高到 20–30 秒

6. **Firecrawl /search（HTTP Request → Query）**
   - q={{$json.标题}}、limit=3、scrapeOptions={"formats":["markdown"]}
   - Header：Authorization: Bearer <key>

7. **HTML → 纯文本清洗（思路）**
   - 去除标签、脚本、SVG；段落化；超长文本分段（1500–2000 字），便于 Notion 子区块或 LLM 处理

8. **“A 减 B 去重”（Merge → Combine by field）**
   - fieldsToMatchString = {{$json['标题']}}，joinMode = keepNonMatches（仅保留新标题）

## 常见踩坑与复盘清单

1. 只拿到摘要没正文：Firecrawl /search 记得带上 scrapeOptions.formats:["markdown"]。
2. 批量触发 429：抓取/写入环节用 Split + Wait；HTTP 节点勾选重试。
3. HTML 抽取空或乱码：站点改版或选择器失效；启用 Error Trigger 告警，回退到 Firecrawl 或 RSS。
4. Notion 写入失败：检查字段名与类型是否与数据库 Schema 一致，标题字段必须是 title 类型。
5. 时区错位：流程内所有“当日/日期”统一按 Asia/Shanghai（表达式内已处理）。
6. 文章创建时间错误且出现重复：从分页查询和标题匹配两处优化。

![](img/633e4581159403feae493abf5442569f.png)

## 补充：没有 RSS 源怎么办？

可直接爬取网页，主要工具是 Firecrawl。
- 官网：http://firecrawl.dev/
- Github：https://github.com/mendableai/firecrawl
- 参数文档：https://docs.firecrawl.dev/advanced-scraping-guide

节点安装：
![](img/764af52a6b5aa138e3b1bbe31b64e502.png)

![](img/71614dfa2abbf867e61cdcda2e979781.png)

增加节点凭证：
![](img/dc6ba914038b02dcb3d8cc28bdafb9af.png)

再去 Firecrawl 控制台复制 API Key：
![](img/31eceae03b869661ff0eb6ca86e0afd6.png)

主要使用这个方法：

然后结合 AI Agent 来处理：

提示词参考如下：

## 进阶建议：从“可运行”到“实用”

如果你对品质要求较高，可以尝试自行实现“发飞书机器人通知流程”和“爬取指定👸号流程”。这两个流程需要一定的自学能力。

**小结**
- 先订阅、再抓取、最后解析：按 RSS/API → Firecrawl → HTML 的顺序，最大化鲁棒性。
- 用 Split + Wait + Retry 做限流组合，让流程像过减速带一样平稳。
- 用 去重 + 持久化 让资讯“可追溯、可回放、可复用”。

以上内容与你现有的两份 JSON 流程无缝对齐，把这些加固片段嵌进去，就能从“演示版”升级到“生产级”。

## Docker 容器时区配置

为 n8n 容器设置东八区（北京时间）。若此前未配置，建议按以下命令重新设置：

先停掉旧容器（保留数据卷）：
```
docker stop n8n && docker rm n8n
```

重新启动并设置时区：
```
docker run -d --restart unless-stopped --name n8n
  -p 5678:5678
  -v n8n_data:/home/node/.n8n
  -v "E:/N8N/n8n:/data/files"
  -e GENERIC_TIMEZONE="Asia/Shanghai"
  -e TZ="Asia/Shanghai"
  docker.n8n.io/n8nio/n8n:latest
```

若需复制对应工作流节点，可移步飞书文档：https://arhw4sutfj.feishu.cn/docx/KWrHdTMuGo4JW7xY6dRcgK1UnZg?from=from_copylink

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

# Firecrawl 节点部署 + AI 智能新闻抓取实操教程

想要高效抓取网页内容，并借助 AI 自动提取新闻标题与链接？Firecrawl 是个非常实用的选择。下面这份实操指南，手把手带你完成节点安装、凭证配置，并附上可直接套用的 AI 提示词模板。

## 一、节点安装与凭证配置

官方进阶参数文档可在此查阅：https://docs.firecrawl.dev/advanced-scraping-guide

1. **安装节点**  
   按照系统要求完成 Firecrawl 节点的部署。

   image.png

2. **添加节点凭证**  
   在控制台中完成相关凭证的填写与绑定。

   image.png

3. **获取 API Key**  
   前往 Firecrawl API 密钥页面复制你的 API Key：https://www.firecrawl.dev/app/api-keys

   image.png

## 二、核心使用方式

节点部署完成后，可按照以下主要方式进行调用：

image.png

单靠抓取往往还不够，真正的效率提升来自将其与 AI Agent 结合，对抓取回来的网页内容进行智能处理：

image.png

## 三、AI Agent 提示词模板（可直接复制）

下面这段提示词专门用于指导 AI 从新闻网站主页的 Markdown 内容中，精准识别并提取新闻文章标题与绝对 URL：

你是一位专注于 Web 抓取与结构化数据提取的 AI 专家。当前任务：解析以 Markdown 呈现的新闻站点首页，准确锁定主要新闻条目的标题与绝对地址。

### 甄别准则

为把真正的新闻文章与菜单导航、广告位及其他干扰项区分开，请参照以下标准：

**应当保留的特征（大概率是新闻文章）：**
- URL 路径较长，并带有描述性信息（例如 /world/2025/08/15/some-major-event-happened）
- 路径中出现日期片段（如 /2025/08/15/）或数字 ID
- 锚文本本身读起来像新闻标题，而非导航栏项

**应当剔除的特征（大概率不是新闻文章）：**
- 通用页面：跳过“关于我们”、“联系我们”、“隐私政策”、“服务条款”、“招聘信息”、“帮助中心”等链接
- 账号与功能类：忽略“登录”、“注册”、“订阅”、“搜索”等链接
- 分类与归档：不采集分类页、标签页、作者页（例如 /category/politics、/tag/economy、/author/jane-doe）
- 根路径与过短路径：过滤主页 (/) 或极短路径（如 /news、/opinion），它们通常是列表页而非单篇文章

### 操作流程

1. **接收输入**：你会获得一个“基础 URL”以及一段包含网站首页内容的 Markdown 文本。
2. **解析筛选**：扫描 Markdown 中的全部超链接，依据上述甄别准则判断每个链接是否对应独立新闻文章。
3. **提取组装**：对确认的新闻条目，提取完整链接文本作为 title；取出 href 属性，若是相对路径（例如 /path/to/article），则与基础 URL 拼接生成完整绝对 URL。
4. **格式化产出**：将所有结果整理成一个 JSON 对象数组，每个对象必须只包含 title 和 url 两个字段。

### 强制性要求

- 输出格式：仅返回一个合法的 JSON 数组 []。
- 绝对禁忌：JSON 数据之外不得出现任何额外文字、说明、注释或代码块标记 ```json) 或任何形式的 markdown 格式。你的输出必须能直接被 JSON 解析器使用。
空结果： 如果根据规则没有找到任何新闻文章，必须返回一个空的数组 []。
唯一性： 确保返回结果中的文章是唯一的，去除任何重复的 URL。

# 示例

输入 Markdown (部分):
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
    "url": "[https://example-news.com/2025/08/15/analysis-global-trade-deal](https://example-news.com/2025/08/15/analysis-global-trade-deal)"
  }
]

# 输入数据

基础 URL: {{ $json.data.metadata.url }}
Markdown 内容:
{{ $json.data.markdown }}

九）实践流程

1）概念热身（节点心法 + 金字塔策略）
2）跟做成品（按“实战 12 步”走完整链路）
3）可选增强（Firecrawl / LLM 摘要 / Notion 正文）
4）排错与加固（Retry、限流、去重、Error Trigger）

十）建议实践（从“能跑”到“好用”）

如果你对于自己有较高的要求，可以再去跑通或者自己实现 【发飞书机器人通知工作流和爬取指定公众号工作流】。

【这两个工作流需要有一定的自学能力】

小结

先订阅、再抓取、最后解析：按 RSS/API → Firecrawl → HTML 的顺序最大化鲁棒性；
 用 Split + Wait + Retry 做“限流三件套”，让工作流像过减速带一样平稳；
 用 去重 + 持久化 让资讯“可追溯、可回放、可复用”。
 以上内容与您现有的两份 JSON 工作流无缝对齐，把加固片段嵌进去，就能从“演示级”升级到“线上级”。

docker把时区设置成为东八区，北京时间，如果之前没有设置的话最好再按这样重新设置一下。

先停掉旧容器（保留数据卷）
docker stop n8n && docker rm n8n

重新启动并设置时区
docker run -d --restart unless-stopped --name n8n 
-p 5678:5678 
-v n8n_data:/home/node/.n8n 
-v "E:/N8N/n8n:/data/files" 
-e GENERIC_TIMEZONE="Asia/Shanghai" 
-e TZ="Asia/Shanghai" 
docker.n8n.io/n8nio/n8n:latest

```