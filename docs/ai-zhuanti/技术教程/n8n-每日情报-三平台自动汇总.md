# n8n 每日情报：三平台自动汇总





大家好，我是XXX，写过程序，现在主要做 AI 应用与自动化案例。

最近研究 n8n，我被一个麻烦困住了：想找高质量教程，得同时盯视频站、论坛和短消息平台。视频站要翻热门课，论坛要蹲讨论，短消息平台要追动态；一天下来一两个钟头没了，还常被杂讯带偏。学习本该专注，却先耗在找材料上。

后来我换了个思路：别自己大海捞针，让流程把内容递到面前。

我用 n8n 搭了一条自动情报链路：每天定点从三个平台收集热门条目，交给模型提炼要点，再生成结构化简报，通过邮件送出。现在每天花几分钟扫一眼，就能抓住重点，其余时间继续钻技术。

这篇会把搭建过程完整讲一遍：云服务与抓取平台准备、三端收集节点、模型总结、飞书存储、邮件发送。跟着做，可以减少资料焦虑，把精力还给学习。

> n8n 系列第 12 篇，全文约 7.7K 字，从搭节点到写文档用了一周。希望对你有帮助。

> 飞书文档：https://y1wlzvhuwaa.feishu.cn/wiki/NqBEweKQfi4FoykrcOccFLNinDf?from=from_copylink

---

## 整体逻辑

按预设检索词，流程每天自动从 YouTube、Reddit、X 抓取热门内容。模型先做摘要和解读，写入飞书数据表；接着语言模型整理版式，最后通过邮件推送。

## 一、前置资源与账号

### 1. YouTube 来源：Google Cloud 与 API 授权

云控制台细节可参考我此前关于 Google 授权的文章，这里说重点。

- 登录 Google Cloud，新建项目，启用 YouTube Data API。
- 在 API 管理页确认相关服务已开启；若没有，搜索 YouTube 后启用。
- 记下 ClientID 和 Client Secret，回到 n8n 建立授权信息，用 Google 账号完成确认。

**频道编号 Channel ID**

Channel ID 是频道唯一编号，类似证件号：

- 全球唯一；
- 改名、换头像都不变；
- 常见形式：UC 开头，后接 22 位字符，例如 UCoy6cTJ7Tg0dqS-DI-_REsA。

获取办法：打开频道主页，查看网页源代码，搜索 channel。

另外，频道 RSS 也能盯更新，后面可以单独试一条链路。

### 2. 通用抓取：Apify

Apify 是云端抓取与自动化平台，现成 Actor 覆盖 TikTok、Instagram、YouTube、X 等。

- 每月赠送 5 美元额度，轻度使用够用。
- 官网：https://apify.com/
- 注册：https://console.apify.com/sign-up，可用 Google、GitHub 或邮箱。
- API Key：登录后进入 Settings -> API & Integrations。
- n8n 首次使用，需要点右侧加号，搜索 Apify，安装社区节点。
- 把 Key 填进 Apify 授权信息。

### 3. Reddit 来源：账号与 OAuth

Reddit 2005 年上线，是大型新闻讨论社区，可理解为海外知乎。r/n8n 是质量不错的子版块。

- 先注册账号。
- 访问 https://www.reddit.com/prefs/apps，创建应用。
- 类型选 Web，回调地址可写本地。
- 生成后复制 ClientID、Secret，填入 n8n 授权。

### 4. 飞书数据表

对接飞书前，先建应用，拿应用 ID 与密钥，并完成授权。细节可参考我此前写的飞书对接教程。

数据表按三类内容拆分：影片、帖子、推文。字段会在节点部分说明。

### 5. 邮件发送：SMTP

要把简报发到邮箱，需要 SMTP。

以 🐧 邮箱为例：

1. 登录邮箱，进入设置。
2. 打开账号与安全 -> 安全设置 -> 生成授权码。
3. 在 n8n 添加 SMTP 授权：
   - User：邮箱地址
   - Password：授权码
   - HOST：smtp.qq.com
   - Port：465
   - SSL/TLS：开启
   - Client Host Name：自定义，例如 qq_n8n

## 二、YouTube 内容拉取链路

### 1. 定时触发

设置定时触发，每天 7 点启动。国内时区选 Asia/Shanghai。

### 2. 参数集中

把常用静态值放进 Set 节点，后续维护更省事。

### 3. 拉取热门影片

使用官方 YouTube 节点，动作选 Get Many Videos。

- 授权：选择已建 YouTube 授权。
- Resource：Video
- Operation：Get
- 数量：不返回全部，取前 5。
- Filters：
  - Query：检索词
  - Published After：前一天
  - Region Code：US
  - Order：Relevance
  - Safe Search：Moderate

执行后能拿到标题、描述、缩略图、频道名、发布时间等，后续写入飞书表。

### 4. 补充详情

前一节点缺少播放、点赞、评论，需要调 YouTube Data API。

- 请求：GET https://www.googleapis.com/youtube/v3/videos
- 认证：复用 YouTube 授权。
- part：snippet,statistics,contentDetails
- id：上一步得到的条目 ID

在 n8n 里用 HTTP 节点发送请求。

### 5. 过滤短内容

返回里的 contentDetails 含 duration，格式为 ISO 8601，例如 PT15M48S。

为了质量，只保留超过 3 分 30 秒的内容。可以用代码节点判断：

```javascript
{{
(() => {
  const raw = $json.items[0].contentDetails.duration
  const parse = value => {
    const hit = value.match(/P(?:(\d+)D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/)
    if (!hit) return 0
    const d = Number(hit[1] || 0)
    const h = Number(hit[2] || 0)
    const m = Number(hit[3] || 0)
    const s = Number(hit[4] || 0)
    return d * 86400 + h * 3600 + m * 60 + s
  }
  return parse(raw) >= 210
})()
}}
```

将结果接到 IF 节点，即可筛掉短内容。

### 6. 提取字幕

要拿文案，需要第三方接口，这里选 Apify。

- 费用约 $7/1000 条，每月有 5 美元免费额度。
- 节点操作：Run Actor and get dataset items。
- Actor：karamelo/youtube-transcripts
- 输入页：https://console.apify.com/actors/1s7eXiaukVuOr4Ueg/input
- 参数：先选 API Key 授权，再选资源 Actor 与动作。

---

走完这条链路，资料会主动出现，学习时间也能回到技术本身。

# n8n 多平台热点抓取与 AI 日报自动化

整套玩法可以拆成四段：先拿公开内容，再让智能模型读透，随后写入表格，最后拼成一份日报。

官方已经给出 JSON 入参骨架，实际使用时，把链接里的视频编号替换成目标值即可。

当视频资料和字幕文本都到手后，就轮到模型对内容做提炼。

### 选 Actor 的经验
在 Apify 官方仓库里检索 “Youtube Transcript”，会看到 350 多个结果。挑选时先看调用量，使用人数多通常意味着稳定性被验证过；再看计费方式，包月和按次并存，低频使用更适合按次付费。

## 步骤 7：让模型读字幕并产出解读
此时素材已经齐备，下一步是把字幕稿交给模型，生成简要结论和深入拆解。

把上一环节得到的 captions 送入模型，推荐 Gemini 2.5 Pro，能力越强越稳。

系统提示词可以这样组织：
- 角色：内容分析与摘要助手。
- 预处理：把 “NA10”“NADN”“nadn”“NA-10”“na10” 等误识别写法统一改成 “n8n”，不区分大小写。
- 输出：只保留 Markdown 两节。第一节 “快速摘要”，2–3 句说清观点、证据、结论；第二节 “深度摘要”，3–5 个实心圆点，每点一个概念/步骤/结论，并补 1–2 句背景。
- 不要客套开头或结尾。
- 返回对象包含 title、link、quickSummary、deepSummary。
- videoID 要拼到链接尾部：https://www.youtube.com/watch?v={{ $json.videoId }}
- 非中文内容先译成中文，整体用中文输出。

以上只是参考，可按业务微调。目标是提炼字幕里的观点、论据与结论。

为了让输出稳定，勾选 Require Specific Output Format，Output Parser 选 Structured Output Parser，给 JSON 示例，并打开 Auto-Fix Format，修复模型用轻量款。

## 步骤 8：整理视频字段
这里用 Code 单元把每条视频的信息拼成统一结构。遍历输入项，取出模型 output，再从 $('Filter Out Shorts') 对应位置拿 statistics、snippet、id，最后组装。

```javascript
// 汇总视频字段
const rows = $input.all();

rows.forEach((row, i) => {
  const ai = row.json.output;
  const raw = $('Filter Out Shorts').all()[i].json.items[0];
  const { statistics, snippet, id } = raw;

  row.json = {
    id,
    publishedAt: snippet.publishedAt,
    originalTitle: snippet.title,
    title: ai.title || '',
    link: ai.link || '',
    channelTitle: snippet.channelTitle,
    channelId: snippet.channelId,
    quickSummary: ai.quickSummary || '',
    deepSummary: ai.deepSummary || '',
    viewCount: statistics.viewCount || '',
    likeCount: statistics.likeCount || '',
    favoriteCount: statistics.favoriteCount || '',
    commentCount: statistics.commentCount || ''
  };
});

return rows;
```

执行后即可得到统一字段。

## 步骤 9：写入飞书多维表格
用飞书组件选择批量新增记录。对接细节可参考我此前写的 n8n 对接飞书多维表格教程。关键是 fields 的键名和类型必须和表结构对齐。

## 三、Reddit 内容采集链路
Reddit 这条链路更轻，按下面顺序搭即可。

### 步骤 1、2：定时触发与参数设置
与 YouTube 链路共用触发器和参数组件。

### 步骤 3：拉取 Reddit 帖子
选 Reddit 组件的 Get Many Post。先完成授权，采集对象选 Post（也支持 Post Comment、Profile、Subreddit、User），动作选 Get Many，子版块填 n8n，条数先设 5，过滤选 Rising Posts，也就是近期互动上升较快的内容。

### 步骤 4：清洗帖子
用 IF 组件留下最近 24 小时内且正文非空的内容。示例中 5 条里 1 条为空，过滤后剩 4 条，之后交给模型处理。

### 步骤 5：模型总结
模型设置沿用 YouTube 链路：加入 AI Agent，填用户与系统提示词，模型选 Gemini Pro 2.5，并打开 Require Specific Output Format。

提示词可写为：
你是一名内容与摘要分析助手。请阅读 Reddit Post，用 2–3 句给出核心观点、主要依据和结论，方便读者快速抓住重点。不要寒暄。返回对象为 { "title": "", "summary": "..." }。如果原文不是中文，翻译为中文，整体中文输出。

再添加 Structured Output Parser，启用 Auto Fix。因为输出格式已约束，Output Parser 里也要同步调整。结果会包含中文标题与摘要。

### 步骤 6：帖子字段整理
增加 Code 单元，把模型输出和 $('Filter Reddit Posts') 的结果按位置配对，整理成存储用对象。

```javascript
// 帖子字段汇总（示意）
item.json = {
  id: post.id,
  summary: output.summary,
  title: output.title,
  originalTitle: post.title,
  channal: post.subreddit,
  url: post.url,
  likeCount: post.ups,
  commentCount: post.num_comments,
  createdAt: post.created
};
```

### 步骤 7：写入多维表格
继续用飞书批量新增记录，表格 Token 与 ID 从参数组件读取。注意列名、类型与表定义一致。

## 四、X（Tweet）内容采集链路
X 侧也走 Apify，成本约每千条 0.25 美元。

### 步骤 1、2：定时触发与参数设置
复用 YouTube 的触发器与参数设置。

### 步骤 3：抓取推文
Actor 地址：https://console.apify.com/actors/CJdippxWmn9uRfooo/input 。可先在页面里调好条件，再把 JSON 复制进 n8n。主要条件：关键词 n8n，最多 50 条，类型 Top，互动门槛为转发至少 100、喜欢至少 50。时间先不写死，留给 n8n 动态传入，其他条件可按需调整。

回到 n8n，添加 Apify 组件，动作选 “Run an Actor and Get Dataset”，Actor 用 By URL 方式填入。把 JSON 粘贴进去后改三处：
- SearchTerms：取自步骤 2 参数组件。
- Since：用 $now.minus(1, 'days') 表示前一天。
- Until：当前时间。

### 步骤 4：合并结果
用 Aggregate 组件把数组整理起来，便于后续。可顺手删掉无用字段，减少模型 Token 消耗。

### 步骤 5：模型筛选
AI Agent 设置与前两条链路相同。让模型分析返回的 60 条推文，按吸引力挑出 5 条，并归纳重复出现的主题或热门话题。

### 步骤 6：拆分数据
用 Split Out 组件把模型输出里的 top_tweets 数组拆开，方便写入表格。

### 步骤 7：写入多维表格
沿用飞书批量新增记录，表 Token 和 ID 仍从参数组件取，表结构与字段类型按前文对齐。

## 五、日报生成链路
生成日报前，先把三类来源的信息整形。

### 步骤 1：YouTube 信息整形
加 Aggregate 组件，选择 All Item Data（Into a Single List），输出字段命名 youtubeData，Include 选 All Fields。

### 步骤 2：Reddit 信息整形
同样聚合 Reddit Posts，字段名 redditData。

### 步骤 3：Tweet 信息整形
用 Edit Field 组件，把上一环节 output 改名为 tweetData。

### 步骤 4：合并三类信息
三个对象分别在三个组件里，需要 Merge 组件汇合。模式选 Combine，合并方式选 Position，输入数量 3。

### 步骤 5：生成 HTML 日报
用 Basic LLM Chain，接入 Model 并选 Gemini 2.5 Pro，优先强模型。模型任务：读取 youtubeData、redditData、tweetData，输出中文 HTML 邮件摘要。

提示词要点：
- 输入对象包含 youtubeData、redditData、tweetData；tweetData 内有 top_tweets 与 trending_topics。
- 只输出有效 HTML 字符串，非中文转中文。
- 展示范围：YouTube 前 3 个视频，Reddit 前 3 篇帖子，Tweet 前 3 条推文，trending_topics 全量。
- 样式全部内联。顶部横幅用 135 度渐变，颜色从 #667eea 到 #764ba2，白字、30px 内边距、12px 圆角、下方留白、居中、轻阴影。
- 版块标题使用对应颜色渐变。卡片白底、20px 内边距、10px 圆角、轻阴影，左侧 4px 色条。
- 分隔线可用 hr，样式为无边框、顶部 2px #e0e0e0、上下 40px 外边距。
- 颜色分配：YouTube 用 #FF0000 到 #CC0000；Reddit 用 #FF4500 到 #FF5700；X 用 #1DA1F2 到 #0d8bd9；内容创意用 #11998e 到 #38ef7d。
- 页面结构从顶部横幅开始，主标题可设为“每日 AI 与自动化简报”。

# 用自动化夺回被“找资料”吞掉的时间

过去，我的每天都被“搜集教程”拖住。YouTube、Reddit、X 三个平台来回切换，只为在信息堆里挑出几个可靠的 n8n 学习资源。一刷就是一两小时，要么遇到重复内容，要么漏掉高质量帖子。信息量越大，筛选负担越重，时间不知不觉就被“找资料”给占据了。

后来，我建立了一套自动化日报机制。每天早上七点，收件箱准时收到一份筛选好的简报：YouTube 上的热门视频、Reddit 上的优质帖子、X 上互动高的推文，都被预先归类。系统甚至会把视频字幕转写为文字，并提炼出核心观点。它像一位私人信息助理，把噪音过滤掉，只留下值得关注的内容。

当然，这套机制并不完美。Apify 免费额度每月只有 5 美元，监控十个关键词差不多就要撑到极限；YouTube API 的调用配额每天有上限，若想扩大采集范围，就得额外增加额度。但这些限制不影响核心价值——它帮我每天夺回了一两个小时。

有了这套机制，我不再把精力耗费在“寻找素材”上，而是真正开始“消化吸收”。我可以跟着筛选出来的视频，逐个练习 n8n 节点配置；也可以顺着 Reddit 的帖子，做一些进阶实验。时间从信息的搬运工，变成了能力的构建者。

说到底，折腾自动化工具，从来不是为了让自己偷懒，而是为了把有限时间留给更重要的事。工具的意义，不在于替代人，而在于把人从重复劳动中解放出来。

```html"前缀和 "```

别再在“淘洗信息”上浪费光阴，试着把时间花在“把信息变成能力”上。因为真正决定你成长的，从来不是搜集了多少资料，而是你把多少资料，转化成了自己的能力。