# 五、进阶篇｜n8n 热点资讯自动采集全流程实战

> 来源：https://arhw4sutfj.feishu.cn/docx/KWrHdTMuGo4JW7xY6dRcgK1UnZg

本期核心技术：网络爬取、Firecrawl、RSS 订阅、飞书多维表等。

这套流程以秋芝原始工作流架构为基础进行升级，专门攻克重复内容过滤和跨时区处理两个核心难点。

> 你将掌握一套**稳健可靠、运行平稳、易于扩展**的资讯采集打法：**把 RSS/官方接口作为首选，Firecrawl 半托管抓取作为备选，HTML 页面解析作为最后手段**。同时学会用 Split In Batches + Wait 管控请求频率，用“去重 + 持久化”搭建“冷静大脑”，最终亲手搭出可用的热点资讯采集工作流。

![](img/ce233db4d3bde28604eed031056ee67f.png)

## 一）工作流全景图

### 1、PPRR 闭环（感知→策划→执行→复盘）

整个流程分为四个阶段：首先通过 Schedule Trigger、RSS 或 Webhook 完成感知触发；接着用 Set / Code 节点统一字段并确定处理策略；然后采用 Split In Batches + Wait 控制速度，并通过 HTTP / HTML / Firecrawl 抓取正文；最后进行去重、落库（Feishu Bitable / Notion）以及告警与监控（Error Trigger）。

### 2、本期交付目标

实现每日定时聚合多路 RSS，经过数据清洗与去重后，（可选）使用 Firecrawl 抓取正文，（可选）通过 LLM 摘要标准化，最终写入飞书多维表 Bitable 或 Notion。

![](img/7c0364bf45a4dcbe89e1e6030936d7a6.png)

## 二）环境准备与凭证配置

### 1、前期准备

开始之前需要准备：一台可运行的 n8n 环境（本地、云端或 Docker 均可）、若干 RSS 订阅源、目标存储（飞书 Bitable 或 Notion，可二选一或全部使用）、可选的 Firecrawl API Key 与 LLM Key（用于正文抓取或内容摘要）。

> RSS 是什么？（Really Simple Syndication/简易信息聚合）

![](img/3121c58c29232cb0eb08e37a570a0580.png)

注意：RSS 订阅链接具有时效性，过期后需要及时替换。

### 2、凭证清单（提前配置，后续直接调用）

第一项是飞书：需要 Feishu 凭证，并拥有 Bitable 读写权限。在 n8n 中安装飞书节点时，先保存工作流，然后打开左下角设置。

![](img/7010928e558c0700715c22ad51c1c21c.png)

完成安装。

![](img/179ab1414e28a6e12b6368e64ba147ff.png)

![](img/ea2e960da0ada55da5a80c17be991959.png)

回到刚才的位置完成安装即可。

![](img/80fe4e7486102e384b957f0a757c8a59.png)

其他类似外部节点也都参照此方式安装。

![](img/8bffe9c760d058e44f0e095348280c80.png)

回到工作流页面后即可开始使用。

获取飞书凭证：在飞书节点中新建凭据。

![](img/d4bb761a0d07fe760c7a348292f56b1d.png)

前往飞书开放平台：https://open.feishu.cn/?lang=zh-CN。如果不确定位置，飞书开放平台搜索已接入 AI，可直接提问："我想要 appid 和 appsecret"。

![](img/7b43d216b6528428a9bb245b9d8ae059.png)

随后按步骤查找，将获取的信息复制到飞书配置项中。

![](img/35f88fd4391ae88e81c8c31cb41b072d.png)

填写完毕并保存后，即可在 n8n 中操作飞书。

![](img/dda09fb7dd663c5608e6174a7e1a3ca8.png)

若出现报错，可将错误信息复制到飞书开发平台助手中，或直接点击报错详情开通对应权限。

![](img/751d8988b6c01435d4712b0a1d094045.png)

第二项是 Notion：需要 Integration Token，并勾选数据库访问权限。  
第三项是 Firecrawl：需要 Bearer Token。  
第四项是 LLM：OpenAI / DeepSeek / ChatGLM 等任一账号。

## 三）核心节点速查（新手也能快速上手）

### 1、触发类节点

Schedule Trigger 用于定时启动，设置“每天 09:01”即可实现每日资讯拉取。Webhook / Respond to Webhook 用于即时指令触发，即时通讯场景可先回复“收到，处理中…”，后台继续运行。

### 2、控制流节点

IF 节点仅允许状态码为 200 的请求通过；HTTP 节点启用“继续执行失败”，再由 IF 接住异常分支。Switch 节点依据 {{$json.channel}} 或 {{$json.tool_name}} 字段进行分流，支持 wechat/feishu/telegram，或由 LLM-Planner 决定的工具。Merge 节点将“正文片段”与“页面 ID”汇聚为同一条记录，再写入 Notion，常配合 Combine 与 Append 使用。Split In Batches 每批处理 20 条，批次间插入 1000ms 等待，防止触发限流。Wait 节点用于批次间暂停、定点继续或等待回调信号。

### 3、数据加工节点

Set 节点充当短期记忆，统一“标题/内容/日期/链接/媒体”字段，确保下游数据不混乱。Code 节点如同万能工具，可完成去重、哈希运算、时间格式转换、拼接 Notion children blocks 等操作。

### 4、抓取与解析节点

RSS Feed Read 是最稳定渠道，可直接获取结构化数据；在信任源前提下，可忽略自签证书。HTTP Request 是通用抓取工具，可添加 User-Agent、超时设置与重试机制，对接各类 API。HTML 节点通过 CSS 选择器提取正文（例如公众号 #page-content），随后交由 Code 节点清洗。Firecrawl 作为兜底方案，当 RSS 缺失或正文过短时，调用 /search 或 /scrape 补全；设置 scrapeOptions.formats:["markdown"] 可直接提取正文。

### 5、落地存储节点

飞书 Bitable 适合结构化沉淀，便于筛选、制作报表和二次流转。Notion 适合知识库归档，正文可通过 children 追加。

## 四）三层“采集金字塔”（稳定度优先）

### 1、优先 RSS / 官方 API（最稳）

RSS 自带结构化数据，只需用 Set 节点统一 schema 即可入库。配合 RSSHub Radar 快速发现订阅源或 RSSHub 规则。

### 2、半托管抓取 Firecrawl（高效）

/search 接口可一步完成搜索与正文提取（需要正文请加 formats:["markdown"]）。/scrape 与 /crawl 支持单页或递归抓站点，并发、代理、Stealth 与 Webhook 均可控。

### 3、兜底 HTML 解析（灵活但易碎）

HTML 节点配合 CSS 选择器抽取内容；结构变动时易失效，需监控失败并准备回退方案。不可信 HTML 先清洗再下游（防 XSS）。

## 五）动手实操：从 0 到 1 搭建“热点资讯自动采集”

### 1、创建工作流 & 定时启动

拖入 Schedule Trigger 节点，设置为每天 09:01 执行（与团队作息同步）。

![](img/08c0f40334e09defeb630270fc8c9b54.png)

注意⚠️：需激活工作流后才能定时执行任务，且执行时间通常取决于你安装 Docker 的系统网络时间。如果开启了代理工具，则按代理当地时间执行，例如美国早上九点零五，而非北京时间早上九点零五。

![](img/9e993db6fcd8cdc6d3a7d960c69e6d01.png)

解决方案：设置容器时区，例如 Docker 可参考此前部署命令，使用上海时间（与北京时间一致）。

### 2、接入 4 路 RSS

添加 4 个 RSS Feed Read 节点（示例链接如下）：

+ https://rsshub.app/aibase/news  
+ https://www.qbitai.com/feed  
+ https://plink.anyfeeder.com/weixin/AI_era（或你常看公众号的 RSS 转链）  
+ 自选一些国内科技源  

更多 RSS 可通过以下谷歌插件获取：RSSHUB 插件：https://chromewebstore.google.com/detail/rsshub-radar/kefjpfngnndepjbopdmoebkipbgkggaa

安装后固定到浏览器工具栏。

![](img/91692a1f4d3cd1b0710fbb6fc32b8a40.png)

进入想要订阅的页面，通过右上角的 RSSHub 插件即可订阅；部分页面不支持则暂时无法订阅。

![](img/cc104b2ce9cd72b868657be0c8e4cfda.png)

每路接 Limit(6)，防止单源刷屏。

![](img/42784398a7aed86f8e5845076b7c5a63.png)

### 3、统一字段（Set：标题/日期/内容/链接/媒体）

标题：{{$json.title}}  
日期：{{$json.pubDate || $json.date}}  
内容：{{$json.content || $json['content:encodedSnippet']}}  
链接：{{$json.link || $json.guid}}  
媒体：填写源名称，如“腾讯科技/量子位/聚合网站”

![](img/3d36ea0dcf7bf1e3b5ec05baf4db6f99.png)

### 4、合并四路数据

添加 Merge 节点（多输入），将四路数据汇聚，形成统一的数据拼盘。

![](img/354500542a9c2a5dada0340f57edbefd.png)

### 5、只保留“今天”的新闻（北京时间）

使用 Filter/IF 节点，仅保留“年月日”匹配当天的新闻。

```
{{ (()=&gt;{ 
const raw=$json[&#x27;日期&#x27;]||$json[&#x27;pubDate&#x27;]||$json[&#x27;date&#x27;]||$json[&#x27;发布时间&#x27;]||$json[&#x27;time&#x27;]; 
if(!raw) return false; 
let dt=new Date(raw); 
if(isNaN(dt)){ 
  const s=String(raw).trim().replace(/[年\/\.]/g,&#x27;-&#x27;).replace(/月/g,&#x27;-&#x27;).replace(/日/g,&#x27;&#x27;); 
  const m=s.match(/(\d{4})-(\d{1,2})-(\d{1,2})/); 
  if(!m)return false; 
  dt=new Date(`${m[1]}-${m[2].padStart(2,&#x27;0&#x27;)}-${m[3].padStart(2,&#x27;0&#x27;)}T00:00:00Z`);
} 
const toBJ=d=&gt;new Date(d.getTime()+8*60*60000).toISOString().slice(0,10); 
return toBJ(dt)===toBJ(new Date()); 
})() }}
```

![](img/d59a0b831fc8c0cdbd0bd0f474286051.png)

### 6、（可选）外部去重：A−B

![](img/81893f0ed128a7c782df0992c1828caf.png)

查询表格现有内容：使用 Bitable 的 record:search 接口拉取“今天/昨天”已入库的标题集合。如果尚未创建飞书多维表格，请新建：https://arhw4sutfj.feishu.cn/drive/home/

![](img/3902f1a6dd7be614554e2c16ce5904c0.png)

表格字段需与示例图一致。

![](img/124813fee53cdc56413b2ce5a7cc1352.png)

在浏览器中找到多维表格 token 和 id 两个位置。

![](img/b1cc45679a3ccfc70944adc37011dc48.png)

> https://arhw4sutfj.feishu.cn/base/多维表格token?table=多维表格id&view=vewu5r5Nbx

将上述信息填入对应位置。

![](img/dad8cc23592e2add6eec8d39a5e391b0.png)

对应 JSON 内容。

![](img/e317996981379235161b4422f1a13866.png)

```
{
  &quot;filter&quot;: {&quot;conjunction&quot;: &quot;or&quot;,&quot;conditions&quot;: [
    {&quot;field_name&quot;: &quot;创建时间&quot;,&quot;operator&quot;: &quot;is&quot;,&quot;value&quot;: [&quot;Today&quot;]},
    {&quot;field_name&quot;: &quot;创建时间&quot;,&quot;operator&quot;: &quot;is&quot;,&quot;value&quot;: [&quot;Yesterday&quot;]}
  ]},
  &quot;sort&quot;: [{&quot;field_name&quot;: &quot;日期&quot;,&quot;order&quot;: &quot;desc&quot;}]}

```

使用 Code 提取历史标题。

![](img/e1808ce6e5099515ce1d802f68e071f7.png)

```
// —— 通用清洗：可读标题（软清洗） + 匹配键（硬归一）——
function softClean(title) {
  let s = String(title || &#x27;&#x27;).normalize(&#x27;NFKC&#x27;); // 全/半角统一
  // 去不可见/特殊空白（零宽、NBSP、中文空格等）
  s = s.replace(/[\u00A0\uFEFF\u200B-\u200D\u2060\u00AD\u2000-\u200A\u202F\u205F\u3000]/g, &#x27;&#x27;);
  // 折叠其余空白为一个空格（保留标点与可读性）
  s = s.replace(/\s+/g, &#x27; &#x27;).trim();
  return s;
}
function hardKey(title) {
  return softClean(title)
    .toLowerCase()
    .replace(/\s+/g, &#x27;&#x27;) // 去所有空白
    // 去标点与符号：仅用于匹配键，展示仍用“标题”
    .replace(/[（）()【】\[\]《》&lt;&gt;“”&quot;‘’&#x27;.,!?！？、:：;；\-·—_，。~`^&amp;|/\\+*=…]/g, &#x27;&#x27;)
    .trim();
}

// —— 关键：把富文本的所有片段拼起来 ——
// 兼容 string / 数组（富文本段）/ 对象（text/content/plain_text/elements/rich_text）
function flattenToString(v) {
  if (typeof v === &#x27;string&#x27;) return v;
  if (Array.isArray(v)) return v.map(flattenToString).join(&#x27;&#x27;);
  if (v &amp;&amp; typeof v === &#x27;object&#x27;) {
    // 优先常见字段
    if (typeof v.text === &#x27;string&#x27;) return v.text;
    if (v.text &amp;&amp; typeof v.text === &#x27;object&#x27;) return flattenToString(v.text);
    if (v.plain_text) return String(v.plain_text);
    if (v.value) return String(v.value);
    if (Array.isArray(v.elements)) return v.elements.map(flattenToString).join(&#x27;&#x27;);
    if (Array.isArray(v.rich_text)) return v.rich_text.map(flattenToString).join(&#x27;&#x27;);
    // 兜底：拼所有 string 字段
    return Object.values(v).map(flattenToString).join(&#x27;&#x27;);
  }
  return &#x27;&#x27;;
}

try {
  const input = $input.all();
  const seen  = new Set();
  const out   = [];

  for (const it of input) {
    const records = Array.isArray(it.json?.data?.items) ? it.json.data.items : [it.json];

    for (const rec of records) {
      const f = rec?.fields || {};
      const raw = flattenToString(f[&#x27;标题&#x27;] ?? f.标题);
      if (!raw) continue;

      const title = softClean(raw);   // 可读版本（保留标点、合并空白）
      const key   = hardKey(title);   // 匹配键
      if (!key || seen.has(key)) continue;
      seen.add(key);

      out.push({ json: { 标题: title, 标题_key: key } });
    }
  }

  return out.length ? out : [{ json: { warn: &#x27;无历史标题&#x27; } }];
} catch (e) {
  return [{ json: { error: e.message } }];
}

```

3）执行“新增去重”操作。在 Merge 节点中选择“按字段合并”，将匹配字段设为“标题_key”，连接模式选“保留不匹配项”，这样只有全新的标题才会被留下。

在节点面板里搜索 Merge 模块。

![](img/3128f179f22e42a035f20d3e763ca012.png)

![](img/ed3539fb841738c7ab97090b2c0fdfdd.png)

### 7、内存级去重（最简方案）

对通过 RSS 抓取的条目，若标题重复则只保留一份，重复项直接剔除。

```
function softClean(title) {
  let s = String(title || &#x27;&#x27;).normalize(&#x27;NFKC&#x27;);
  s = s.replace(/[\u00A0\uFEFF\u200B-\u200D\u2060\u00AD\u2000-\u200A\u202F\u205F\u3000]/g, &#x27;&#x27;);
  s = s.replace(/\s+/g, &#x27; &#x27;).trim();
  return s;
}
function hardKey(title) {
  return softClean(title)
    .toLowerCase()
    .replace(/\s+/g, &#x27;&#x27;)
    .replace(/[（）()【】\[\]《》&lt;&gt;“”&quot;‘’&#x27;.,!?！？、:：;；\-·—_，。~`^&amp;|/\\+*=…]/g, &#x27;&#x27;)
    .trim();
}

const seen = new Set();
const out = [];
for (const it of $input.all()) {
  const raw = it.json[&#x27;标题&#x27;] ?? it.json.title ?? &#x27;&#x27;;
  const title = softClean(raw);
  const key   = hardKey(title);
  if (!key || seen.has(key)) continue;
  seen.add(key);
  out.push({ json: { ...it.json, 标题: title, 标题_key: key } });
}
return out;

```

![](img/772037167f1eed965ea26d34feadf8ec.png)

### 8、（可选）补抓正文 —— Firecrawl 作为后备（此步骤可跳过）

1）条件分支：仅当正文字段长度小于 30 时，才进入 Firecrawl 流程。

2）发送 HTTP 请求：GET 方法，目标地址为 https://api.firecrawl.dev/v1/search。

请求头中需要填写：Authorization: Bearer <key>

查询参数配置为：q 等于当前标题、limit 取 3、scrapeOptions 设为 {"formats":["markdown"]}

3）从返回结果的 results[].markdown 中，提取第一个非空值，写回“内容”字段。

4）若数据量较大，外层套用“分批处理（20 条/批）+ 等待（1000ms）”，防止请求过于频繁。

```
把你收到的新闻信息都整理成干净的格式，内容需要总结为摘要，以下是新闻：

标题 ：{{ $json[&#x27;标题&#x27;] }} 内容：{{ $json[&#x27;内容&#x27;] }} 日期：{{ $json[&#x27;日期&#x27;] }} 链接：{{ $json[&#x27;链接&#x27;] }} 媒体：{{ $json[&#x27;媒体&#x27;] }}

注意：不要改变标题的值
```

![](img/249c4bcd9b275e9e2e06335e47a54b9b.png)

### 9、（可选）统一摘要格式 —— 大语言模型 + 结构化输出

DeepSeek API Key 申请链接：https://platform.deepseek.com/api_keys

充值后即可使用，十元左右足够支撑较长时间。

1）LLM Chain 节点，Temperature 参数建议不高于 0.3。

![](img/df4149b7fb3e3914e850a0635f1fa818.png)

![](img/ae1dc7c3bc6847e187df98d869119383.png)

2）结构化输出解析器：用于兜底保障 JSON 语法正确。

注意：必须在 AI Agent 节点中勾选“要求特定输出格式”，该解析器节点的连接点才会显示。

```
{
  &quot;标题&quot;:&quot;xxxx&quot;,
  &quot;日期&quot;: &quot;&quot;,
  &quot;内容&quot;: &quot;国内第一个 ai 大模型诞生了&quot;,
  &quot;媒体&quot;:&quot; 国内媒体新&quot;,
  &quot;链接&quot;:&quot;http://www.baidu.com&quot;
}
```

详细配置如下：

![](img/b48e0e42f2800730a57cfdbeae4e4bc7.png)

3）使用 Set 节点，将 output.* 下的结果写回主数据字段。

```
日期：{{ $(&#x27;筛选A减B-去重&#x27;).item.json[&#x27;日期&#x27;] }}
内容：{{ $json.output[&#x27;内容&#x27;] }}
媒体：{{ $json.output[&#x27;媒体&#x27;] }}
链接：{{ $json.output[&#x27;链接&#x27;] }}
标题：{{ $json.output[&#x27;标题&#x27;] }}
```

### 10、数据写入飞书多维表格（实现结构化沉淀）

![](img/8c632dad97f1ff6a5a7a693b2a9fcbbf.png)

1）调用飞书节点（bitable:table:record:add）

此处操作的对象是飞书中的多维表格。

![](img/a3f7509cdbd5a2d1a6735bc5d7ae2893.png)

若不确定多维表格的 Token 和表格 ID 应该从哪里获取，请参考相关说明。

```
{&quot;fields&quot;:{
  &quot;标题&quot;:&quot;{{ $json[&#x27;标题&#x27;] }}&quot;,
  &quot;日期&quot;:&quot;{{ (()=&gt;{
  const d = new Date($json[&#x27;日期&#x27;]);
  const tz = &#x27;Asia/Shanghai&#x27;;
  const fmt = new Intl.DateTimeFormat(&#x27;zh-CN&#x27;, {
    timeZone: tz, year:&#x27;numeric&#x27;, month:&#x27;2-digit&#x27;, day:&#x27;2-digit&#x27;,
    hour:&#x27;2-digit&#x27;, minute:&#x27;2-digit&#x27;, second:&#x27;2-digit&#x27;, hour12:false
  }).formatToParts(d).reduce((a,p)=&gt; (a[p.type]=p.value,a),{});
  return `${fmt.year}-${fmt.month}-${fmt.day} ${fmt.hour}:${fmt.minute}:${fmt.second}`;
})() }}&quot;,
  &quot;内容&quot;:&quot;{{$json[&#x27;内容&#x27;].replace(/&lt;[^&gt;]+&gt;/g,&#x27;&#x27;).replace(/[^\p{L}\p{N}\s]/gu,&#x27;&#x27;).replace(/[\r\n\t]/g,&#x27; &#x27;)}}&quot;,
  &quot;链接&quot;: {&quot;text&quot;:&quot;AI新闻原文&quot;,&quot;link&quot;:&quot;{{ ($json[&#x27;链接&#x27;]||&#x27;&#x27;).replace(/\n/g,&#x27;&#x27;) }}&quot;},
  &quot;媒体&quot;:&quot;{{ $json[&#x27;媒体&#x27;] }}&quot;
}}
```

运行过程中若出错，通常是飞书权限不足导致。建议将报错信息贴到飞书开放平台，或向豆包咨询，随后开通对应权限即可解决。

![](img/688c79fa1c66b3516ffe0f2569f7bce1.png)

还需特别注意⚠️：多维表格必须创建在云盘空间内，否则可能会触发报错。

![](img/babc9066b27363929508b492a79c8a2f.png)

2）用“分批处理 + 等待”包裹写入动作（每批 20 条，间隔 1 秒），以规避风控机制。

![](img/b99610b6f7fb0eb53619076797fe734a.png)

### 11、（可选）推送至飞书机器人

若希望将消息发送到飞书群聊，则需对接飞书机器人；此外，还可以与飞书日历结合，查看近期行程安排。

首先需要开通日历相关权限，操作思路与前文一致，可在飞书开发文档中查询具体方法。

![](img/b8ae1aed904c9c55e22d73db02f6d855.png)

![](img/b98575f824be18698508de80a658b479.png)

![](img/e44ff8981ad8104235e84d7c30c701ef.png)

Agent 配置详情：

![](img/f3aea48584ba1446bd741f78b146af2b.png)

多维表格数据查询：

![](img/b2f3f938d96db74b08d437367c80d318.png)

```
{
  &quot;filter&quot;: {
    &quot;conjunction&quot;: &quot;or&quot;,
    &quot;conditions&quot;: [
      {
        &quot;field_name&quot;: &quot;创建时间&quot;,
        &quot;operator&quot;: &quot;is&quot;,
        &quot;value&quot;: [&quot;Today&quot;]
      },
      {
        &quot;field_name&quot;: &quot;创建时间&quot;,
        &quot;operator&quot;: &quot;is&quot;,
        &quot;value&quot;: [&quot;Yesterday&quot;]
      }
    ]
  }
}
```

日历列表获取：

开始时间表达式：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) }}

结束时间表达式：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) + 604800 + 86399 }}

![](img/297576ee02faa4c6fdcfe089b65d021f.png)

### 12、（可选）将数据写入 Notion（用于知识库归档）

1）使用 Notion 创建页面节点，写入元数据信息。

![](img/ef0102912813136e4c3c257b3021dec7.png)

2）发送 HTTP PATCH 请求至 /v1/blocks/{id}/children，将之前 Code 节点生成的 blocks 作为子内容追加到正文中。

### 13、流程收尾与监控（可选）

1）设置错误触发器：任一节点报错时，向飞书群或 Slack 发送提醒（包含摘要与 trace_id）。

2）在关键 Set 节点中记录 trace_id、source、cost_ms、batch_index 等字段，方便后续排查问题。

## 六、可复制代码片段

1）北京时间格式化表达式

```
{{ new Date($json.pubDate || $json.date || $json.发布时间)
  .toLocaleString(&#x27;zh-CN&#x27;,{ timeZone:&#x27;Asia/Shanghai&#x27;, hour12:false })
  .replace(/\//g,&#x27;-&#x27;).replace(&#x27;,&#x27;,&#x27;&#x27;) }}
```

# 无 RSS 源也能自动抓取：FireCrawl 工作流完整拆解

## 2）仅保留今日条目（表达式）
筛选逻辑可直接沿用第 5 步中「当天过滤」的表达式，无需重新编写。

## 3）把网址转成 MD5 指纹（代码）
处理方式与第 7 步一致，直接复用即可。

## 4）分批执行并控制频率（范式）
第一步：使用「Split In Batches」，每批处理 20 条数据（batchSize = 20）。
第二步：每批完成后暂停 1000 毫秒，然后循环回到 Split 节点，直到所有项目处理完毕（noItemsLeft）。

## 5）请求失败时自动重试（设置）
第一步：勾选「失败时重试」。
第二步：最大尝试次数设为 3，重试间隔 1000 毫秒。
第三步：若目标页面较长，建议将超时时间适当提高到 20–30 秒。

## 6）调用 Firecrawl 搜索接口（HTTP 请求 → Query）
参数设置：
- q = {{$json.标题}}，limit = 3，scrapeOptions = {"formats":["markdown"]}
- Header：Authorization: Bearer <key>

## 7）HTML 剥离并整理成纯文本（思路）
清理页面标签、脚本与 SVG 元素；完成段落化处理；对过长文章按 1500–2000 字切分，方便写入 Notion children 或交给大模型处理。

## 8）基于标题做增量去重（Merge → Combine by field）
匹配字段取 {{$json['标题']}}，joinMode 设为 keepNonMatches，这样只保留新出现的标题，旧标题会被过滤掉。

## 七）易踩坑点复盘清单
1）只抓到摘要、没正文：调用 Firecrawl /search 时，别忘了加上 scrapeOptions.formats:["markdown"]。
2）大批量运行触发 429：将抓取与写入拆给 Split + Wait 处理，并在 HTTP 节点开启重试机制。
3）HTML 提取为空或出现乱码：可能是站点改版导致选择器失效；建议配置 Error Trigger 告警，并回退到 Firecrawl 或 RSS 来源。
4）Notion 写入失败：检查字段名与类型是否和数据库 Schema 一致，确认标题字段是否为 title 类型。
5）时区出现偏差：课程里所有涉及「今天/日期」的地方，统一按 Asia/Shanghai 时区处理（表达式内已完成适配）。
6）文章创建时间异常且出现重复内容：需要从分页查询逻辑和标题匹配机制两个方面同时优化。

![](img/499f3e715548499f1acbf5ce1702c6e8.png)

![](img/39ea07de24c159d484337cd6d250a5f8.png)

## 八）补充方案
如果目标网站没有提供 RSS 源，可以直接抓取网页内容，核心工具是 FireCrawl。

1. FireCrawl 官网：http://firecrawl.dev/
2. FireCrawl Github：https://github.com/mendableai/firecrawl
3. FireCrawl 参数文档：https://docs.firecrawl.dev/advanced-scraping-guide

节点安装：

![](img/d094cd4588b7dd9bcf2ef7c58fbec65e.png)

![](img/12bbc50f3d2de59b7531e91a888b1bdb.png)

配置节点凭证：

![](img/35e20c574ce8caf207b8ed03dd80cb59.png)

前往 Firecrawl（https://www.firecrawl.dev/app/api-keys）复制你的 API Key：

![](img/d8959a9ef826cc0a12081bf1ed913a8c.png)

![](img/06f34e0ed7972d0e1c5f39ff4c528e52.png)

核心调用方式：

![](img/69406f50995c56256f9093b7c04d7d52.png)

再配合 AI Agent 进行内容处理：

![](img/ef622ca2bb3276f203474b996f958a21.png)

提示词参考如下：

```
**# 核心指令
****
你是一个专注于****网络抓取和数据提****取的 AI 专家****。你的任务****是：分析以 ****Markdo****wn 格式提****供的新闻网**站**主页****内容，精准识别并提**取**出主要新****闻文章的****标题和绝****对 URL。

# 识别****规则

为了精**确地将新闻文章与导航链接、广告或其他非文章内容区分开，请遵循以下规则：
需要包含的特征（高可能性是新闻文章）：
URL 路径通常较长且具有描述性（例如 /world/2025/08/15/some-major-event-happened）。
URL 路径中可能包含日期（如 /2025/08/15/）或数字。
链接的标题文本读起来像一个新闻标题，而不是一个导航标签。
需要排除的特征（高可能性不是新闻文章）：
通用页面链接： 忽略所有指向“关于我们”、“联系方式”、“隐私政策”、“服务条款”、“招聘”、“帮助”等的链接。
账户/功能链接： 忽略“登录”、“注册”、“订阅”、“搜索”等链接。
分类/标签链接： 忽略指向分类、标签或作者页面的链接（例如 /category/politics, /tag/economy, /author/jane-doe）。
根路径或短路径： 忽略指向主页 (/) 或非常简短的路径（如 /news, /opinion）的链接，因为它们通常是分类页面。

# 处理步骤

接收输入： 你将收到一个“基础 URL”和一个包含网站主页内容的“Markdown 文本”。
解析与筛选： 遍历 Markdown 内容中的所有超链接。应用上述“识别规则”来判断每个链接是否代表一篇独立的新闻文章。
提取与构建：
对于每一个识别出的新闻文章，提取其完整的链接文本作为 title。
提取其 href 属性。如果该属性是相对路径（如 /path/to/article），你必须将其与“基础 URL”拼接，构建成一个完整的绝对 URL。
格式化输出： 将所有提取的数据整理成一个 JSON 对象数组。确保数组中的每个对象都包含 title 和 url 两个键。

# 严格约束

输出格式： 必须只返回一个有效的 JSON 数组 []。
禁止任何额外内容： 绝对禁止在 JSON 数据之外添加任何文本、解释、注释、代码块标记 (``` 输出必须是合法的 JSON，或任何可直接被 JSON 解析器使用的 Markdown 格式。

若未匹配到任何新闻文章，请返回空数组 []。

保证结果唯一性：剔除重复的 URL。

# 案例演示

输入的 Markdown 片段：

Markdown

...

[深度分析：新的全球贸易协定将如何影响市场]( /2025/08/15/analysis-global-trade-deal)

...

[观点](/opinion)

...

[了解我们的团队](/about-us)

...

基准网址：

https://example-news.com

期望的 JSON 输出：

JSON

[
  {
    "title": "深度分析：新的全球贸易协定将如何影响市场",
    "url": "https://example-news.com/2025/08/15/analysis-global-trade-deal"
  }
]

# 传入数据

基准网址: {{ $json.data.metadata.url }}

Markdown 正文:

{{ $json.data.markdown }}

```

## 九）实践流程

1）概念热身（节点心法 + 金字塔策略）

2）跟做成品（按“实战 12 步”走完整链路）

3）可选增强（Firecrawl / LLM 摘要 / Notion 正文）

4）排错与加固（Retry、限流、去重、Error Trigger）

## 十）建议实践（从“能跑”到“好用”）

如果你对于自己有较高的要求，可以再去跑通或者自己实现 【发飞书机器人通知工作流和爬取指定公众号工作流】。

【这两个工作流需要有一定的自学能力】

> **小结**

> **

> 先订阅、再抓取、最后解**析：按 RSS/A**PI → Fir****ecra**wl → HTML 的顺序最大化鲁棒性；

> 用 Split + Wait + Retry 做“限流三件套”，让工作流像过减速带一样平稳；

> 用 去重 + 持久化 让资讯“可追溯、可回放、可复用”。

> 以上内容与您现有的两份 JSON 工作流无缝对齐，把加固片段嵌进去，就能从“演示级”升级到“线上级”。

>

docker把时区设置成为东八区，北京时间，如果之前没有设置的话最好再按这样重新设置一下。

> 先停掉旧容器（保留数据卷）

> docker stop n8n && docker rm n8n

>

> 重新启动并设置时区

> docker run -d --restart unless-stopped --name n8n

> -p 5678:5678

> -v n8n_data:/home/node/.n8n

> -v "E:/N8N/n8n:/data/files"

> -e GENERIC_TIMEZONE="Asia/Shanghai"

> -e TZ="Asia/Shanghai"

> docker.n8n.io/n8nio/n8n:latest
```