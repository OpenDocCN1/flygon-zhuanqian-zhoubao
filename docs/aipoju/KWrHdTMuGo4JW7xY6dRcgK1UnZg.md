# 五、 进阶｜n8n 爬虫技巧 & 热点资讯自动收集实战

> 来源：[https://arhw4sutfj.feishu.cn/docx/KWrHdTMuGo4JW7xY6dRcgK1UnZg](https://arhw4sutfj.feishu.cn/docx/KWrHdTMuGo4JW7xY6dRcgK1UnZg)

主要知识点： 爬虫，firecrawl，RSS 信息订阅，飞书 等等

这个工作流是参考秋芝的工作流的骨架，进一步升级的，尤其针对去重逻辑和时区不一致问题。

> 你将收获：一整套**低风险、高稳定、易扩展**的资讯采集打法——**优先 RSS/API**，其次 **Firecrawl** 半托管抓取，最后才用 **HTML 解析**。还会学会用 Split I**n Batche**s + Wait 做限流**、用 去重 + 持久化 做“**冷静大脑”，并最终亲手搭出可用的热点资讯工作流。

## 一）工作流地图（先给全景，再走细节）

### 1、PPRR 循环（Perceive→Plan→Run→Reflect）

![](img/ce233db4d3bde28604eed031056ee67f.png)

1）感知：Schedule Trigger / RSS / Webhook

2）规划：Set / Code 统一字段、决定处理策略

3）执行：Split In Batches + Wait 限速批处理、HTTP / HTML / Firecrawl 抓正文

4）回顾：去重、落库（Feishu Bitable / Notion）、告警与监控（Error Trigger）

### 2、实战成品（今日目标）

1**）每日定**时聚合多路 RSS →** 清洗/去**重 →（可选**）Firecrawl 抓正**文 →（可选**）LLM 摘要标准**化 → 写入飞书多维表 Bitable / Notion

![](img/7c0364bf45a4dcbe89e1e6030936d7a6.png)

## 二）预备知识与环境

### 1、你需要准备

1）一台可用的 n8n 环境（本地/云端/Docker 均可）

2）若干 RSS 源

3）目标存储：飞书 Bitable 或 Notion（二选一或全用）

4）可选：Firecrawl API Key、LLM Key（做正文抓取/摘要）

> 补充：什么是RSS？(Really Simple Syndication/简易信息聚合)

![](img/3121c58c29232cb0eb08e37a570a0580.png)

注意：RSS订阅链接也是有时间范围的，如果过期了需要替换

### 2、凭证清单（先配好，后续直接引用）

1）飞书：Feishu Credentials（应用凭证，Bitable 读写权限）

在N8N中安装飞书节点

保存当前工作流后在左下角打开设置

![](img/7010928e558c0700715c22ad51c1c21c.png)

进行安装

![](img/179ab1414e28a6e12b6368e64ba147ff.png)

![](img/ea2e960da0ada55da5a80c17be991959.png)

返回刚刚的地方进行安装即可

![](img/80fe4e7486102e384b957f0a757c8a59.png)

别的类似的外部节点也都是这样安装即可。

然后回到工作流页面就能去进行使用了。

![](img/8bffe9c760d058e44f0e095348280c80.png)

飞书凭证获取：

在飞书节点创建新的凭据

![](img/d4bb761a0d07fe760c7a348292f56b1d.png)

去到飞书开发者平台：https://open.feishu.cn/?lang=zh-CN

如果不知道在哪里找，飞书开发者平台的搜索功能已经接入了AI，直接问问题即可

> 我想要appid和appsecret

![](img/7b43d216b6528428a9bb245b9d8ae059.png)

后续即可根据这个步骤进行查找，复制到我们飞书里面。

![](img/35f88fd4391ae88e81c8c31cb41b072d.png)

填完之后进行保存即可在N8N中操作飞书

![](img/dda09fb7dd663c5608e6174a7e1a3ca8.png)

如果报错，把这个报错信息复制到飞书开发平台助手里面，或者直接点击报错详情，去开通对应权限

![](img/751d8988b6c01435d4712b0a1d094045.png)

2）Notion：Integration Token（勾选数据库访问）

3）Firecrawl：**Bearer Token**

4）LLM：OpenAI / DeepSeek / ChatGLM 等任一账号

## 三）核心节点“上手就会用”

1、触发类

1）Schedule Trigger：到点开工。设“每天 09:01”即可每日拉资讯。

2）Webhook / Respond to Webhook：即时指令触发；IM 场景先回“收到，处理中…”，后台继续跑。

2、控**制流

1）I**F（红绿灯）：{{$json.sta**tusCode ===** 200}} 才放**行；HTTP 节点勾** Continue On Fail，**用 IF 接住**失败分**支。

2）**Switch（立交桥）：按 {**{$json.chan**nel**}} 或 {{$j**son.tool_name}} 分路（wechat/feishu/telegram 或由 LLM-Planner 决定的工具）。

3）Merge（汇合点）：把“正文块”和“页面 ID”合到一条 item 再写 Notion；常用 Combine 与 Append。

4）Split In Batches（分餐出锅）：一批 20 条，批间 Wait 1000ms，不触发限流。

5）Wait（等灯器）：批间暂停/定点继续/等待回调。

3、数**据加工**

1**）Set**：短期记忆/统一字段。把“标题/内容/日期/链接/媒体”统一好，下游不乱。

2）Code：瑞士军刀。去重、哈希、时间格式化、拼 Notion children blocks 都能做。

4、抓**取与解析

1）RSS F**eed** Read：最稳渠道，拿**结构化**数据；必**要时可忽略自签证书（可信源才用）**。

2）HTTP** Request：万能抓手；加 UA/超时/重试，连各类 API。

3）HTML：CSS 选择器提取正文（如公众号 #page-content），再交给 Code 清洗。

4）Firecrawl：当 RSS 没有/正文太短时，用 /search 或 /scrape 兜底，scrapeOptions.formats:["markdown"] 直取正文。

5、落**地存储

1）飞书 **Bit**able：结**构化沉淀，便于筛选/报表/二次流转。

2）Notion：知识库归档，正文可用 children 追加。

## 四）三层“采集金字塔”（稳定度优先）

1、优先 RSS / 官方 A**PI（**最稳）

1**）RSS 自带结构化；用** Set 统一 schema 即可落库。

2）配合 RSSHub Radar 快速发现订阅源或 RSSHub 规则。

2、半托管抓取 Firecrawl（高效）

1）/search：搜索 + 正文抽取一步到位（要正文请加 formats:["markdown"]）。

2）/scrape / /crawl：单页或递归抓站点；并发、代理、Stealth、Webhook 可控。

3、兜底 HTML 解析（灵活但易碎）

1）HTML 节点 + CSS 选择器抽取；结构变动易碎，需监控失败并准备回退。

2）不可信 HTML 先清洗再下游（防 XSS）。

## 五）动手：从 0 到 1 搭“热点资讯自动收集”

### 1、创建工作流 & 定时启动

1）拖 Schedule Trigger：每天 09:01（贴近团队节奏）

![](img/08c0f40334e09defeb630270fc8c9b54.png)

注意⚠️：需要激活工作流之后才能定时执行任务，且执行的时间一般是你安装docker的系统的网络时间

（如果你开了魔法，那会在你的魔法当地的时间执行，比如美国早上九点零五，并不是北京时间早上九点零五）

![](img/9e993db6fcd8cdc6d3a7d960c69e6d01.png)

解决方案：设置好容器的时间，比如docker 参考我们之前部署的命令 用的是上海的时间（和北京时区时间是一致的）

### 2、接入 4 路 RSS

1**）RSS Feed Rea**d ×4（示例 用浏览器打开）

+   https://rsshub.app/aibase/news

+   https://www.qbitai.com/feed

+   https://plink.anyfeeder.com/weixin/AI_era（或你常看公众号的 RSS 转链）

+   你自选 一些国内科技源

更多的RSS可以通过这个谷歌插件获得：

RSSHUB插件：https://chromewebstore.google.com/detail/rsshub-radar/kefjpfngnndepjbopdmoebkipbgkggaa

安装后固定到浏览器边框

![](img/91692a1f4d3cd1b0710fbb6fc32b8a40.png)

到对应的想要订阅的页面，通过右上角这个RSSHub插件即可，有些页面没有就暂时没办法订阅

![](img/cc104b2ce9cd72b868657be0c8e4cfda.png)

2）每路接** Limit(6**)：防单源刷屏

![](img/42784398a7aed86f8e5845076b7c5a63.png)

### 3、统一字段（Set：标题/日期/内容/链接/媒体）

1）标题：{{$json.title}}

2）日期：{{$json.pubDate || $json.date}}

3）内容：{{$json.content || $json['content:encodedSnippet']}}

4）链接：{{$json.link || $json.guid}}

5）媒体：填该源名称（如“腾讯科技/量子位/聚合网站”）

![](img/3d36ea0dcf7bf1e3b5ec05baf4db6f99.png)

### 4、合并四路数据

1）拖** Merge（多输入**） 合流，大拼盘产出

![](img/354500542a9c2a5dada0340f57edbefd.png)

### 5、只保留“今天”的新闻（北京时间）

1**）Filter/I**F 用下式（比较“年月日”）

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

1）查询表格现有内容   Bitable：record:search 拉“今天/昨天”已入库标题集合

如果你之前没有飞书多维表格，就需要新建一个 网址：https://arhw4sutfj.feishu.cn/drive/home/

![](img/3902f1a6dd7be614554e2c16ce5904c0.png)

![](img/124813fee53cdc56413b2ce5a7cc1352.png)

表格字段要设置和下图一样的

![](img/b1cc45679a3ccfc70944adc37011dc48.png)

然后在浏览器中的这两个地方分别是多维表格token和多维表格id

![](img/dad8cc23592e2add6eec8d39a5e391b0.png)

> https://arhw4sutfj.feishu.cn/base/多维表格token?table=多维表格id&view=vewu5r5Nbx

填到如下对应的内容

![](img/e317996981379235161b4422f1a13866.png)

对应json

```
{
  &quot;filter&quot;: {&quot;conjunction&quot;: &quot;or&quot;,&quot;conditions&quot;: [
    {&quot;field_name&quot;: &quot;创建时间&quot;,&quot;operator&quot;: &quot;is&quot;,&quot;value&quot;: [&quot;Today&quot;]},
    {&quot;field_name&quot;: &quot;创建时间&quot;,&quot;operator&quot;: &quot;is&quot;,&quot;value&quot;: [&quot;Yesterday&quot;]}
  ]},
  &quot;sort&quot;: [{&quot;field_name&quot;: &quot;日期&quot;,&quot;order&quot;: &quot;desc&quot;}]}

```

2**）Cod**e 提取 提取历史标题 →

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

3）筛选A减B-去重  Merge → Combine by field：fieldsToMatchString = 标题_key，joinMode = keep Non-Matches（只保留新标题）

搜索Merge节点

![](img/3128f179f22e42a035f20d3e763ca012.png)

![](img/ed3539fb841738c7ab97090b2c0fdfdd.png)

### 7、内存去重（最低可行）

把从RSS搜到的标题相同的只保留一份数据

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

### 8、（可选）抓正文 —— Firecrawl 兜底       可以不用

1**）I**F：当 {{**$json.内容?.le**ngth < 30}} 才走 Firecrawl

2）HTTP Request：GET https://api.firecrawl.dev/v1/search

+   Headers：Authorization: Bearer <key>

+   Query：q={{$json.标题}}、limit=3、scrapeOptions={"formats":["markdown"]}
 3）取 results[].markdown 首个非空回填 内容
 4）量大时包一层 Split In Batches(20) + Wait(1000ms)

### 9、（可选）摘要标准化 —— LLM + Structured Output

DeepseekAPIKey获取：https://platform.deepseek.com/api_keys

在这里进行充值即可，10元可以用很久

1**）LLM Chai**n（Temperature ≤ 0.3）

```
把你收到的新闻信息都整理成干净的格式，内容需要总结为摘要，以下是新闻：

标题 ：{{ $json[&#x27;标题&#x27;] }} 内容：{{ $json[&#x27;内容&#x27;] }} 日期：{{ $json[&#x27;日期&#x27;] }} 链接：{{ $json[&#x27;链接&#x27;] }} 媒体：{{ $json[&#x27;媒体&#x27;] }}

注意：不要改变标题的值
```

![](img/249c4bcd9b275e9e2e06335e47a54b9b.png)

2）Structured Output Parser：兜底 JSON 语法

记得AI Agent节点要勾选 Require Specific Output Format 才会显示这个节点的连接处

![](img/df4149b7fb3e3914e850a0635f1fa818.png)

![](img/ae1dc7c3bc6847e187df98d869119383.png)

具体内容

```
{
  &quot;标题&quot;:&quot;xxxx&quot;,
  &quot;日期&quot;: &quot;&quot;,
  &quot;内容&quot;: &quot;国内第一个 ai 大模型诞生了&quot;,
  &quot;媒体&quot;:&quot; 国内媒体新&quot;,
  &quot;链接&quot;:&quot;http://www.baidu.com&quot;
}
```

3）**Set**：把 output.* 回填主字段

![](img/b48e0e42f2800730a57cfdbeae4e4bc7.png)

```
日期：{{ $(&#x27;筛选A减B-去重&#x27;).item.json[&#x27;日期&#x27;] }}
内容：{{ $json.output[&#x27;内容&#x27;] }}
媒体：{{ $json.output[&#x27;媒体&#x27;] }}
链接：{{ $json.output[&#x27;链接&#x27;] }}
标题：{{ $json.output[&#x27;标题&#x27;] }}
```

### 10、写入飞书 Bitable（结构化沉淀）

![](img/8c632dad97f1ff6a5a7a693b2a9fcbbf.png)

1**）Feishu Node（bita**ble:table:record:add）

我们操作的是飞书里面的多维表格

![](img/a3f7509cdbd5a2d1a6735bc5d7ae2893.png)

如果不知道多维表格Token和多维表格ID在哪里拿 请参考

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

如果你在执行工作流的过程中报错了，那大概率是飞书的具体权限不行，把这个报错复制到飞书开放平台或者去问豆包，然后开启对应权限即可。

![](img/688c79fa1c66b3516ffe0f2569f7bce1.png)

另外要注意⚠️，多维表格建立在云盘中，不然可能报下面这个错误

![](img/babc9066b27363929508b492a79c8a2f.png)

2）Split In Batches + Wait 包住（20 条/批，1s 间隔），避免风控

![](img/b99610b6f7fb0eb53619076797fe734a.png)

### 11、（可选）发送到飞书机器人

如果还想发到飞书群里面，那就要结合飞书机器人。也可以结合飞书里面的日历来看自己接下来的日程。

我们先开通日历功能权限，也和上面一样的道理，直接在飞书开发文档里面提问即可。

![](img/b8ae1aed904c9c55e22d73db02f6d855.png)

![](img/b98575f824be18698508de80a658b479.png)

![](img/e44ff8981ad8104235e84d7c30c701ef.png)

Agent详情

![](img/f3aea48584ba1446bd741f78b146af2b.png)

查询多维表格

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

获取日历列表

![](img/297576ee02faa4c6fdcfe089b65d021f.png)

开始时间：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) }}

结束时间：{{ (Math.floor((Math.floor(Date.now()/1000) + 28800) / 86400) * 86400 - 28800) + 604800 + 86399 }}

### 12、（可选）写入 Notion（知识库归档）

1）Notion Create Page：写元数据

![](img/ef0102912813136e4c3c257b3021dec7.png)

2）HTTP **PATC**H /v1/blocks/{id}/children：把前面 Code 生成的 blocks 作为正文 children 追加

### 13、收尾 & 观测（可选）

1**）Error Trigge**r：任何节点**报错 **→ 飞书群/Slack 提醒（摘要 + trace_id）

2）关键 Set 记录 trace_id/source/cost_ms/batch_index 等，便于排错

## 六）可复制片段

1）北京时间格式化（表达式）

```
{{ new Date($json.pubDate || $json.date || $json.发布时间)
  .toLocaleString(&#x27;zh-CN&#x27;,{ timeZone:&#x27;Asia/Shanghai&#x27;, hour12:false })
  .replace(/\//g,&#x27;-&#x27;).replace(&#x27;,&#x27;,&#x27;&#x27;) }}
```

2）今日过滤（表达式）

（见第 5 步「只保留今天」的代码，直接复制）

3）URL → MD5（Code）

（见第 7 步，直接复制）

4）批处理限速（范式）

1）Split In **Batches：bat**chSize = 20

2）批尾 Wait 1000ms → 回到 Split（直到 noItemsLeft）

5）HTT**P 失败重试（设置）

1**）勾 Retry on Fail

2）Max Tries = 3，Wait Between Tries (ms) = 1000

3）长页面抓取适当把 Timeout 提高到 20–30s

6）Firecrawl /search（HTTP Request → Query）

+   q={{$json.标题}}、limit=3、scrapeOptions={"formats":["markdown"]}

+   Header：Authorization: Bearer <key>

7）HTML → 纯文本清洗（思路）

+   去标签/脚本/SVG；段落化；超长文分段（1500–2000 字），便于 Notion children/LLM

8）“A−B 去重”（Merge → Combine by field）

+   fieldsToMatchString = {{$json['标题']}}，joinMode = keepNonMatches（仅保留新标题）

## 七）常见坑（复盘清单）

1）**只拿到摘要没正文**：Firecrawl /search 记得带 sc**rapeOpti**ons.forma**ts:["markdow**n"]

2）批量**触发 42**9：**抓取/写入外包 Sp**lit + Wait；HTT**P 勾 Retry

3）H**TM**L 抽取空/乱：站点**改版或选择器失**效；走 ****Error Trigger** 告警并回退到 Firecrawl/RSS

4）Notion 写失败：字段名/类型与 DB schema 不一致，或标题字段不是 title 类型

5）时区错位：课程内所有“今天/日期”统一按 Asia/Shanghai（表达式里已处理）

6）遇到文章创建时间不对，且有重复，从分页查询和标题匹配两个地方优化

![](img/499f3e715548499f1acbf5ce1702c6e8.png)

![](img/39ea07de24c159d484337cd6d250a5f8.png)

## 八）补充

针对没有RSS源的，我们可以直接爬取网页，主要使用的就是FireCrawl这个工具

1. FireCrawl：http://firecrawl.dev/

2. FireCrawl Github：https://github.com/mendableai/firecrawl

3. firecrawl参数说明：https://docs.firecrawl.dev/advanced-scraping-guide

节点安装：

![](img/d094cd4588b7dd9bcf2ef7c58fbec65e.png)

![](img/12bbc50f3d2de59b7531e91a888b1bdb.png)

增加节点凭证

![](img/35e20c574ce8caf207b8ed03dd80cb59.png)

再去firecrawl(https://www.firecrawl.dev/app/api-keys)去复制apikey

![](img/d8959a9ef826cc0a12081bf1ed913a8c.png)

![](img/06f34e0ed7972d0e1c5f39ff4c528e52.png)

主要使用这个方法

![](img/69406f50995c56256f9093b7c04d7d52.png)

然后结合AI Agent来处理

![](img/ef622ca2bb3276f203474b996f958a21.png)

提示词参考如下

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
禁止任何额外内容： 绝对禁止在 JSON 数据之外添加任何文本、解释、注释、代码块标记 (```json) 或任何形式的 markdown 格式。你的输出必须能直接被 JSON 解析器使用。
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
    &quot;title&quot;: &quot;深度分析：新的全球贸易协定将如何影响市场&quot;,
    &quot;url&quot;: &quot;[https://example-news.com/2025/08/15/analysis-global-trade-deal](https://example-news.com/2025/08/15/analysis-global-trade-deal)&quot;
  }
]

# 输入数据

基础 URL: {{ $json.data.metadata.url }}
Markdown 内容:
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