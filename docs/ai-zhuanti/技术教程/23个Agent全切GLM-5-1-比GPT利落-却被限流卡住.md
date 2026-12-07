# 23个Agent全切GLM-5.1：比GPT利落，却被限流卡住


>

>


大家好，我是XXX。

今天我把团队里的23个AI Agent，从GPT全面迁到了智谱GLM-5.1。一天实验下来，成果不少：一个完整站点落地，一条多Agent协作链路跑通，15个session累计发出1556条消息。整体状态很稳：不宕机、不犯迷糊，废话也比GPT少。

不过，有一个问题确实让人头疼。

![Hermes里24个profile全部跑在glm-5.1](img/fe128b60cf0ea2de13b46c9412785d47.png)

—— ✦ ——

**01 换模型的起因**

![Hermes Agent — 开源多平台AI Agent框架](img/706f88502b492c84c882b9469c1f98f9.png)

我用的Agent框架是Hermes，开源项目，能在Telegram、Discord、CLI等环境里跑，也支持多模型、多Agent并行。我这边23个Agent各有岗位：墨微负责👸号，墨探做增长调研，墨策写PRD，墨引管SEO，墨界写代码，等等。

过去它们都跑在GPT上。效果不是不行，但两个点很消耗人。

第一，成本不低。23个Agent同时在线，早晚日报、定时任务、临时协作一叠加，Token消耗非常快。

第二，话太多。GPT系列常常过于“主动”：让它改配置，它先讲原因，再讲步骤，最后还补总结。一个Agent这样还行，23个都这样，节奏就被拖慢了。

因此，当智谱推出GLM-5.1编程API后，我干脆把默认模型整体切换过去。

![GLM-5.1：智谱旗舰模型，对齐Claude Opus 4.6，长任务能跑8小时](img/ea75472cfa04f451433c57f117e8902b.png)

—— ✦ ——

**02 切换过程：配置改两行**

Hermes切模型很轻量。全局配置位于「~/.hermes/config.yaml」，主要改三处：默认模型设为glm-5.1，提供方设为zai，接口地址指向https://open.bigmodel.cn/api/coding/paas/v4。

接着用脚本把所有profile的配置文件同步一遍，再重启gateway即可。

从动配置到23个Agent全部上线，我只花了5分钟。

—— ✦ ——

**03 实测：GLM-5.1跑Agent到底行不行？**

一整天里，我重点验证了三件事。

**1）让小墨从零做Hermes Agent 101站点**

我把任务交给主Agent小墨，让它独立产出一个面向新手的入门站。它先查阅Hermes的GitHub仓库、Release Notes和官方文档，随后完成了一整套页面：

- 手写30KB的单页应用「index.html」
- 包含Hero区、9个核心能力卡片、7天入门路线、OpenClaw迁移说明、FAQ
- 补齐SEO配置，包括sitemap、robots.txt、llms.txt、Schema.org结构化数据
- 一键部署到Cloudflare Pages

站点已经可访问：hermes101.pages.dev。

![小墨用GLM-5.1独立搭出的Hermes101入门站](img/e9cc2361f7a3f7687c83216a2cdc0957.png)

整个过程我没有手写代码。小墨借助GLM-5.1跑了172条消息，自己把活干完了。

**2）打通多Agent串行流水线**

今天的重点在这里。

先说背景：Telegram里的Bot默认无法读取其他Bot消息，这是平台长期限制，导致Bot之间很难协作。后来Telegram在@BotFather中开放了Bot-to-Bot Communication Mode，Bot可以通过「@OtherBot」提及或reply互相通信；4月3日上线的Bot API 9.6，又把Managed Bots相关能力进一步释放出来。

换句话说，多Bot协作是最近才真正具备落地条件。

我把23个Agent的Bot-to-Bot Mode全部开启，拉进同一个共享Telegram群，先验证通信是否通畅：

![小墨@墨影测试，墨影秒回ACK](img/3cda89b3cf127baf48a0bb3a3c15b61a.png)

链路通过后，我开始搭流水线。

之前这些Agent在群里各自为战，缺少串联机制。以建站为例，合理顺序应是调研、PRD、预算、合规、SEO策略、设计、开发、部署、验收、推广，后一步依赖前一步产出。

今天我做了一套Pipeline回调机制：

1. 小墨创建Pipeline，用JSON状态文件管理进度，并把Step 1派给墨探。
2. 墨探完成后，发送「@hermes_xiaomo_bot /pipeline-done hermes101-site step-1」。
3. 小墨收到回调，将当前步骤标记完成，再派发Step 2给墨策。
4. 后续步骤依次推进，直到10步全部结束。

这条流水线跑通了。10个Agent按串行方式接力，像工厂线一样自动往前走。

**3）排查Bot-to-Bot通信问题**

过程中碰到几个真实问题，GLM-5.1表现出的排错能力让我有点意外。

**问题1：Bot之间@不到**

一开始，其他Agent收不到小墨的@。GLM-5.1自行查阅Telegram Bot API文档，确认需要使用正确的mention entity格式，并写脚本通过Telegram API发送带mention entity的消息，最终解决。

**问题2：API Key缺失**

某个Agent的gateway报错「Provider 'zai' is set but no API key found」。GLM-5.1查看Hermes provider源码，发现zai provider的「extra_env_vars」会依次寻找「GLM_API_KEY」「ZAI_API_KEY」「Z_AI_API_KEY」，而profile目录下「.env」只有「GLM_API_KEY」。随后它补齐了所有profile的key。

**问题3：ALLOWED_USERS没包含Bot ID**

Bot之间消息被「TELEGRAM_ALLOWED_USERS」拦截。GLM-5.1查出23个Bot的ID，并一次性加入白名单。

这几个问题，基本都是它自己定位、自己修复，我主要在旁边观察。

—— ✦ ——

**04 体感对比：GLM-5.1 vs GPT**

一天用下来，几个感受比较直接。

**执行力更强。** 接到任务就直接推进，不搞冗长铺垫。改配置就改配置，查日志就查日志，不会先来一段“我来帮你分析”。

**排障能力在线。** 遇到API报错、配置缺失、权限问题，它能顺着线索追下去：翻源码、查环境变量、对比配置。这个水平原本我以为只有Claude和GPT-5级别模型才稳定具备。

**中文理解更顺。** 作为国产模型，它对中文指令意图把握更准，尤其配置、路径、环境变量中英混排时，理解成本更低。

**上下文压缩后恢复快。** Hermes有自动context压缩机制，GLM-5.1压缩后还能接上任务，不容易出现突然“断片”。

但问题也很明显：并发限制。

—— ✦ ——

**05 硬伤：并发rate limit**

这是GLM-5.1用于Agent时最大的痛点。

当多个Agent同时工作，比如今天同时有3到4个Agent处理各自任务，就会触发rate limit。API返回429，Agent只能卡住等待。

![小墨实测：Rate limit reached, waiting 2.14s before retry](img/bf13475d3902f406a1f16fd0c269f7d9.png)

如果场景只是单个Agent对话，影响不大。但多Agent并发本来就是Agent框架的重要能力，这个限制会直接拖累团队效率。

我目前用了几个临时办法：

- 错峰调度：定时任务之间隔开10分钟
- 串行Pipeline：让多Agent走流水线，而不是硬并行
- 增加retry：遇到429自动等待再试

这些只能缓解，不能根治。希望智谱后续能放开并发限制。

—— ✦ ——

**06 结论：国产模型跑Agent，能用，而且表现不差**

我的判断是：GLM-5.1已经站在国产模型跑Agent的第一梯队。

它的长板很清楚：执行直接、话少、中文好、排障稳。对于需要操作终端、浏览器、文件系统的Agent来说，这些能力很关键。

短板也清楚：并发限流。如果你的使用场景是单Agent，或者多Agent串行，GLM-5.1已经可以替代GPT；如果是多Agent高频并行，还得等智谱把限流放开。

我现在的打法是：日常任务交给GLM-5.1，高并发场景回退GPT。这样成本直接省了一半。

国产模型在Agent赛道上的差距，其实没有很多人想象中那么大。

—— ✦ ——

> 📍 如果你也在用AI Agent做项目，可以试试Hermes。hermes101.pages.dev上有完整入门指南。
>
> 觉得有用，转给写代码的朋友。
>
> 有问题评论区聊，我都会看。
>
> 你觉得国产模型什么时候能全面替代GPT跑Agent？