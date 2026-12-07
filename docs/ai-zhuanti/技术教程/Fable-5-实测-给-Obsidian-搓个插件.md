# Fable 5 实测：给 Obsidian 搓个插件



原文地址：https://wx.zsxq.com/dweb2/index/topic_detail/55522518428254544

本人苍何，目前人在广州。

Anthropic 刚刚把新旗舰 Fable 5 推到台前，官方称它是当前最强。

![](img/868a3730ae2f2b8d91d28a534276cdf5.png)

每次出门总能碰上模型更新，本来我真没打算熬着夜折腾。

清晨刚醒，我先给 WeSight 换上了 Fable 5 这颗新大脑。

![](img/78307befb1c60700a3ba279110243acf.png)

接着让它把 WeSight 现有的执行引擎和模型搭配都捋一遍，找出问题。

![](img/5dfaff1fc3ca7a0d0d6c65e15722a32e.png)

它回了一份很细的体检报告，从程序故障一路谈到界面交互，像个老手在审新人的代码。

![](img/1d287bb0cb5e867696c254f928727923.png)

毛病这么多，我可不敢让它直接动手。现在它的价格高得吓人，修几个小问题就能把额度烧穿。

讲真，只是让 Fable 5 分析 WeSight 并改几处故障，我那 5 小时窗口就见底了。

![](img/3c68d5602f96d15647a6127d6d407971.png)

看了眼消耗和速度，TPS 只能说普通；对比 glm-5.1-highspeed 那种三四百 tokens/s 的模型，它并不抢眼。

![](img/be3617611f7022a2ce6b44e27691511f.png)

更扎眼的是烧钱速度，几件小事下来，Token 像流水一样没了。

![](img/5dd7aa20c38e9c1e66b7a43426c20445.png)

这真让人无奈，海外用户也常提到类似情况。这种小任务，也许不值得动用这么昂贵的模型。

![](img/bf5bfc537714458d67e6d46e53fdc71f.png)

前一份额度清空后，我立刻切换另一个 Claude 账号，想验证它写代码是不是真有传说中那么强。

我把该项目在 GitHub 上的源码整包递过去，让它依托这个项目产出 Obsidian 插件。

发出需求后不到两小时半，它就交活了。

![](img/74d788f2f9591236fbbf1fc13fcbee8f.png)

成品把 WeSight 底层能力完整接了过来：本机的 Claude Code、Codex、OpenCode 等模型 CLI 都能被识别，环境自动检查，再同步进 Obsidian。

![](img/0632f7c3c928e7c5298fbb758507cf2a.png)

用户也能自行补充外部模型，因此在 Obsidian 里可以统一调用 Claude Code、Codex 和 OpenCode，体验相当顺。

不用像 Claudian 那样，每次更换 Claude 的编码模型，还要借助 cc-switch 重新配置；在 Obsidian 里就能直接安排 Claude Code 干活。

简单说，它把 Claudian 与 cc-switch 两件事合并了：只需首次打开并完成配置，后面就能一直用。

之后我会把这个插件上架到 Obsidian 的插件商店，想蹲后续可以在评论里喊我。

这次是在 WeSight 内接好 Fable 5 后，基本一次成型。

![](img/5e40892bc971dcf6eec2a4fb9078877f.png)

要说惊讶吗？确实挺惊讶。官方表示，任务链路拉长、复杂度提高，Fable 5 的优势会更突出。

所以它在各项评测里拿到 SOTA 也就不奇怪了。

![](img/c1d1487c76c21e1b8c93a82a5259229c.png)

多数基准里它都排在最前，Agent 编程、知识工作、科研和视觉尤其强。

一位海外博主做过尝试：全程只用截图做视觉判断，不接任何外部工具，让模型自己打游戏，50 分钟打通《宝可梦火红》。

![](img/1a97ca6195ff2ccdf92f7bf5f2dae1bd.png)

也有人只用一段指令，就让它还原出《我的世界》中的场景。

![](img/61693ec0dabcfb45395c3832cd748518.png)

更夸张的是，有人用 Fable 5 搭出了一个 Windows 系统。

![](img/0d7b16e49d6db478e5038f39c45272d6.png)

我本来觉得 Anthropic 会掏出 Mythos，也就是所谓“神话模型”。

![](img/6e24bc5b1b19c25b9d6adae3eb909b81.png)

四月时 Claude Mythos Preview 一露面，行业就被震住了：据说联合了约五十家公司，发现一万多个高危及重大漏洞，还牵出 zcash 漏洞，引发加密资产行情下挫。

两个月后，Mythos 没开放，来的是 Fable 5，中文可理解为“寓言”。

官方解释是，神话级模型一旦放出，风险也会跟着来。如果缺少配套防护，它在网络安全等领域的力量可能被滥用，造成真实破坏。

![](img/b1bee17539eab4a5c97badfcf8456acc.png)

所以 Fable 5 被加了限制：只要问题涉及网络安全或漏洞，就会被挡住。

我最初让它检查 WeSight 漏洞，请求直接被拒。

![](img/22d0451ee054fecd072189f38c5bf086.png)

Anthropic 的说法是，Fable 5 的防护机制可以识别网络安全、生物、化学、蒸馏相关请求；一旦误判（平均低于 5%），会提醒用户。

不过他们还是向少量网络防御方与重要基础服务提供者开放了 Claude Mythos 5。它和 Fable 5 共用底座，只是部分安全限制被解除。

![](img/278fb965b141e05f6bb4369f88493701.png)

这确实有点夸张。

如今 Claude 客户端里已经能用到 Fable 5，不过要升级会员。

![](img/4e04a84e1f12dec5eac0329209b40b08.png)

若你属于 AI 先行者联盟，也可以找我，账号、会员都能想办法。

在 Claude 的编码工具里也能直接用 Fable 5，前提是登录你的 Claude 账户，并且账户有会员。

![](img/eb5ee344bef5bd6886933bd85a6daae2.png)

你也可以把它接入 WeSight 统一管理，这样在 WeSight 中使用 Claude Code 会更方便。

甚至在飞书中也能指挥 WeSight 里的 Claude Code、Codex 等。

![](img/b67614003c439503415f414b16aa5ab3.png)

Anthropic 提到，即日起至 6 月 22 日，Fable 5 免费纳入 Pro、Max、Team 及按席位计费的企业版。

之后只能通过 API 使用，价格会很高。

跟 Codex 一比，这份慷慨多少打了折扣，5 小时用量也跑不了几个任务。

![](img/1f709e956a02b5e0974b2bb59d21f813.png)

我也试了它的写作能力，比 4.7、4.8 明显更好，有 4.6 的感觉；唯一短板就是价格。

我甚至有点担心做 Claude 的那群人：他们亲手做出 Claude，未来也许要看着 Claude 取代自己。

真的，这大概是人类最接近“造物主”的时刻。

寓言不只是讲故事，而是借故事说明道理。

Fable 想说的，也许是：AI 距神只差最后一步。

而这最后一步，连 Anthropic 也不愿跨。

但对大多数用户来说，与其担心它哪天成神，不如想想在它成神前，自己能拿它做什么。

**工具一直更新，真正关键的是使用工具的人**。

你用过 Fable 5 吗？体验如何，留言区聊聊。

共勉。