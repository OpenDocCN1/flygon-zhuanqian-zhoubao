# 玩转 n8n 之 ⑫：TED 新片自动抓、AI 写摘要、邮件送到你手上

> 作者：向善AIGC
> 发布时间：2025-11-07 19:38:26
> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/45811421584554428

大家好，我是向善，写代码出身，如今专注 AI 智能体与 AI 编程的落地实践和案例拆解。

下面这几种情况，你中了几条？

- TED 一周上新几十支片子，稍不留神就漏掉真正有分量的那场演讲；
- 老老实实看完 20 分钟，合上屏幕却想不起他到底讲了什么，碎片时间全打了水漂；
- 明知前沿观点能拓宽认知，可「搜片—看片—做笔记」这一串动作太磨人，想想就放弃了。

这篇就带你用 n8n 把这条链路彻底交给机器：**7 步搭出一条流水线，一头盯着 TED 新片，另一头把精华邮件送进收件箱。**

中间不需要你插手：短视频会被自动剔除，完整讲稿自动抓取，大模型负责产出结构化摘要并译成中文，最后包成一张排版讲究的 HTML 邮件。以后每天早上 3 分钟，全球新观点尽在掌握。

从冒出念头到整条链路跑通，我总共花了不到 60 分钟。自动化的迷人之处正在于此——重复劳动扔给机器，脑力只留给值得深想的问题。

飞书文档：https://y1wlzvhuwaa.feishu.cn/wiki/NR6Pw8sb1iau4PktefgcL3FGnib?from=from_copylink

* * *

往期 n8n 系列：

- [多平台信息采集 + AI 分析日报系统，n8n 从零实操](https://t.zsxq.com/7diSn)
- [零代码做安全认证：n8n 数据表 + 令牌管理跑通 JWT](https://t.zsxq.com/tkA1e)
- [n8n 对接钉钉群聊，消息推送从零上手](https://t.zsxq.com/BverM)
- [n8n 对接企业微信群聊，自动发消息全流程](https://t.zsxq.com/dVB8o)
- [Chatlog + n8n + AI 编程：把群聊记录做成可问答站点 TechQ](https://t.zsxq.com/j8VeZ)
- [n8n 编排 + Ollama 跑模型 + Qdrant 存向量，100% 本地 RAG 聊天机器人](https://t.zsxq.com/8QTX3)
- [n8n 调用 Google API：OAuth 凭据一次配好，多处通用](https://t.zsxq.com/3Ip6V)
- [n8n 镜像拉不下来？改用离线导入](https://t.zsxq.com/42dXd)
- [一行命令本地跑起 n8n，Docker 零配置教程](https://t.zsxq.com/MgoKK)
- [别只盯着本地部署，Zeabur 免费部署也值得一试](https://t.zsxq.com/PMts1)

---

### 飞书文档正文

【飞书文档内容】

玩转 n8n 之 ⑫：全天候盯梢 TED 新片，AI 提炼要点、自动排版、直投邮箱

我是向善，从程序员转做 AI，日常分享 AI 智能体与 AI 编程的实践和案例。

这些烦恼你熟悉吗？

TED 每周上新数十条，好内容一不留神就划过去了；

20 分钟看完，脑子里剩不下几句干货，碎片学习等于白学；

想用前沿思想升级认知，可「找片—看片—记笔记」的流程太折腾，直接劝退。

今天咱们用 n8n 拼一条自动化链路，**7 步打通从监控 TED 新片到精华邮件送达的全过程**。

全程无需人工：Shorts 自动排除，完整讲稿自动抓取，AI 生成结构化摘要并转成中文，最终以精美 HTML 邮件落地，让你每个早晨 3 分钟吸收全球思想精华。

从想法到跑通，前后不到一小时。这就是自动化工具的价值：**重复的事交给机器，大脑只负责真正重要的思考。**

image.png

image.png

image.png

标题可点击，直接跳到对应 YouTube 视频。

工作流搭建

步骤 1｜RSS Feed Trigger：订阅 TED 频道

要盯住 YouTube 上的 TED 频道，得先办两件事：拿到该频道的订阅地址；再挂一个 RSS Feed Trigger，按节奏去拉新片。

拿订阅地址

打开 YouTube 的 TED 频道页，Chrome 里的做法是：右键 → 检查 → 在元素里找 title=RSS 那一项。

首次打开若没找到，刷新一下就会出现。

把后面的地址复制下来：https://www.youtube.com/feeds/videos.xml?channel_id=UCAuUUnT6oDeKwE6v1NGQxug

配触发器

新建 RSS Feed Trigger，搜 “RSS” 即可。

参数怎么填：

Mode 选每小时触发；Feed URL 填上一步复制的地址。

image.png

image.png

触发器每小时跑一次，吐出的记录里带标题、链接、发布日期等字段。

image.png

步骤 2｜IF 节点：把短视频筛掉

YouTube 上有一类 Shorts，不在我们想要的范围内，得滤除。

短视频链接长这样：https://www.youtube.com/shorts/3cD0AMzflSQ
长视频链接长这样：https://www.youtube.com/watch?v=1o7znNK19Pk

只放长视频过去。加一个 IF 节点，条件设为链接中不含 shorts。

image.png

image.png

步骤 3｜Apify：把视频信息抓回来

链接到手了，下一步是拿文案，这一步要靠第三方节点 Apify。动手前先做点准备。

Apify 是面向开发者的云端抓取与自动化平台，上面现成的 Actor 很多，TikTok、Instagram、YouTube、Tweet 之类都有。

官网：https://apify.com/

每月送 5 美元额度，抓一支视频的文案约 0.007 美元。

image.png

注册并取 API Key

注册地址：https://console.apify.com/sign-up，Google、Github 或邮箱都能登。

登录后进左侧菜单最底部的 Settings → API & Integrations，Key 就在那儿。

image.png

装节点、配凭证

Apify 节点第一次用要安装：搜到节点后进详情页，点 Install node。

装好后把刚拿到的 API Key 填进 n8n 凭证里，后续用到 Apify 的节点都复用它。操作如下图。

image.png

节点怎么配

加一个 Apify 节点，动作选 Run An Actor and get dataset，含义是跑 Actor 并等它返回数据。

image.png

image.png

用哪个 Actor

选 karamelo/youtube-transcripts，地址：https://console.apify.com/actors/1s7eXiaukVuOr4Ueg/input

官方给了请求参数的 JSON 模板，直接套用即可。

image.png

image.png

参数与结果

image.png

image.png

image.png

步骤 4｜AI Agent：出摘要、做翻译

讲稿已经到手，接下来让模型把它压成摘要并译成中文。这里用 AI Agent 搭配 Output Parser，让输出保持结构化。

加 AI Agent 节点后，参数这样设：Source for Prompt 选 Define below；用户提示词里带上标题、链接和文案正文；打开输出格式限制。

image.png

image.png

系统提示词写得很朴素，交代模型的身份和要做的事即可。

image.png

模型我挂的是 Gemini 2.5 Pro，换 DeepSeek、Qwen 也一样能用。

image.png

image.png

再加格式节点。别忘了在 AI Agent 里打开 Require Specific Output Format。

image.png

image.png

参数配置与 Auto-Fix：

image.png

image.png

步骤 5｜Basic LLM Chain：排成 HTML

排版这一步只需要一次模型调用，所以用更轻量的 Basic LLM Chain（相当于精简版 AI Agent）。

image.png

image.png

挂上模型、写好系统提示词。

image.png

image.png

步骤 6｜Edit Fields：修掉多余后缀

上一步的输出尾巴上会挂一个 "[PRE0]"，这里加一个 Edit Fields 节点，用正则把它清掉。

image.png

这个后缀我试过在系统提示词里约束，怎么都不管用，所以才补了这一步。

步骤 7｜Send Email：投递到邮箱

排版完就该发信了。发之前先给 n8n 开好发信权限，下面以 QQ 邮箱为例。

登录 QQ 邮箱，点右上角设置。

PixPin_2025-11-05_09-40-29.png

进设置页后，左侧依次点账号与安全 → 安全设置 → 生成授权码。

PixPin_2025-11-05_09-42-30.png

通过身份验证后，会拿到一串授权码。

PixPin_2025-11-05_09-53-19.png

PixPin_2025-11-05_10-06-27.png

在 n8n 里配凭据

新建凭据选 SMTP。

PixPin_2025-11-05_10-05-18.png

字段填法：User 填邮箱地址；Password 填刚生成的授权码；HOST 填 smtp.qq.com；Port 填 465；SSL/TLS 打开；Client Host Name 随便起个名，比如 qq_n8n。

PixPin_2025-11-05_10-08-37.png

加 Send Email 节点

日报就用 Email 节点发。添加 Send Email 后，凭据沿用账号准备阶段配好的那个，其余参数：Operation 选发送；Form Email 填发件邮箱；To Email 填收件邮箱；Subject 自定义主题；Email Format 选 HTML；HTML 框里放模型吐出的那段 HTML。

image.png

总结

这一整套 n8n 工作流，把「盯新片 → 送精华」做成了闭环：

RSS 订阅接住更新 → 智能筛掉非目标视频 → Apify 精确抓取讲稿 → AI 深加工出摘要与中文翻译 → HTML 排版提升观感 → 邮件自动发出。

不用写代码也能跑起来，关键还是把需求拆开，再灵活拼装各个工具节点。

就写到这儿，希望对你有用。我是向善，下期见！