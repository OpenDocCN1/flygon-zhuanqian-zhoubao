# AutoCode 4.0：三大平台通吃，中文一句话出成品


> 时间：2026-03-19 03:04:42
> 原文：https://wx.zsxq.com/dweb2/index/topic_detail/45811254145858488

赚钱的朋友们，我是XXX。

从最初那个 1.0 一路走到 4.0.1，AutoCode 的每一步进展我都在这儿跟大家汇报过。这次不是小修小补，而是一个真正的分水岭，所以我单独开一篇来说。

* * *

## 更新了什么

概括成一句话：**Claude Code、Codex、OpenCode，现在这三个 AI 编程平台都能跑 AutoCode 了。**

过去它只在 Claude Code 里转。如今你把工具换成哪一个都无所谓，同样那 39 项技能，装进去直接开工，一行都不用改。

换句话说，它已经从"某个平台的附属插件"，升级成了**走到哪儿都能带的通用技能包**。

* * *

## 新来的朋友，先认识一下 AutoCode

这是我自己开源做的东西。装好之后，你用中文把想法讲出来，剩下的交给 AI。

举个最直白的例子，你说"给我做一个记账网页"。

它接下来会自动走完全程：先把需求跟你对一遍 → 挑定技术路线 → 切成一个个小任务 → 落代码 → 补测试 → 推上线 → 把网址递给你。

**你一行代码都不用敲，英语不用会，编程基础也不用有。**

39 项技能内置其中，触发全自动。没有要背的命令，没有要学的流程。感觉就像在跟一个干了多年的程序员聊天：你说要什么，他负责交付。

* * *

## AI 为什么是普通人的机会

在互联网这行摸爬 25 年，我看得很清楚：过去 25 年翻涌过的每一轮浪潮——建站、SEO、电商、短视频——入场前都横着一道同样的坎，**你得先把一门手艺练出来，才谈得上挣钱。**

AI 这一轮把规矩改了。

改在哪儿？**你不用先掌握什么，你只要清楚自己想要什么。**

搁以前，想有个网站，HTML、CSS、JavaScript 得啃三个月才能上手；或者掏几千块请人做，成品不合心意，改都改不动。

换成现在，"帮我做个网站"一句话扔出去，二十五分钟后东西就在那儿了。不满意？再补一句"底色换蓝的，加个联系表单"，几分钟搞定。

门槛下降的幅度不是从 100 掉到 80，而是**从 100 直接归零**。

学生、全职带娃的妈妈、退休的长辈、一辈子没碰过代码的人——只要能讲清自己要什么，就能做出来。

**这正是 AutoCode 想干的事。**

* * *

## 苹果电脑？不必

很多人默认写 AI 代码得有台 Mac。真不用。

一台每月 6 美元的云主机就够了，手边任何电脑、任何手机都能接上去。

👉 **[dev.ilang.ai](https://dev.ilang.ai)** — 刚注册送 **$300 额度**，撑一年多没问题

Windows 台式机、安卓手机、用了很多年的旧机器、网吧的电脑，全部可以。连上主机，打开即用。

**零基础的操作顺序：**

* 1. 上 [dev.ilang.ai](https://dev.ilang.ai) 注册，支付宝就能付

* 2. 一分钟开一台最低配的服务器

* 3. 拿手边任意电脑或手机连过去

* 4. 敲一行命令把环境备齐：`curl -fsSL https://raw.githubusercontent.com/ilang-ai/autocode/main/setup.sh | bash`

* 5. 敲 `claude` 启动

* 6. 讲一句："帮我安装 autocode 插件，地址 github.com/ilang-ai/autocode"

* 7. 张嘴说你想要什么，收工

仓库的 README 里备着完整的新手手册，每一步都细到能照着截图比。

* * *

## 关于花销

AI 编程里最容易被忽略的开销，是 token。AutoCode 底下压了一层压缩协议，**token 消耗自动往下砍 60% 往上**。

你什么都不用操作，省钱这件事自己就发生了。

同样一个站，别人烧掉 20 美元的 token，你只花 7 美元。结果一模一样，差出来的都留在你口袋里。

* * *

## 关于记性

上午做了一半关掉，隔天再打开，上下文它全记着。不用重新讲一遍来龙去脉，接着往下做。

它还会把你的偏好存下来：偏爱哪种视觉风格、惯用哪些技术、说话喜欢什么调子。**用得越久，它越顺手，也越懂你。**

* * *

## 具体能拿它干什么

下面几个真实例子，你原样抄过去就能试：

**想捣鼓个小工具变现：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**想给自己搭个网站：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**想做个提升效率的小玩意自用：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**想给家里的小买卖做个页面：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**上面每一条，只要把话讲出去，二十五分钟上下成品就到手。**

* * *

## 1.0 到 4.0.1，来路回顾

一直追更新的老朋友们大概记得这些节点：

* **1.0** — 起点，内置 3 项技能，只认 Claude Code

* **3.0** — 技能扩到 38 项，需求到上线整条链路都盖住了

* **3.1** — 塞进 I-Lang 压缩协议，token 用量砍掉六成

* **3.3** — 补上长期记忆、语种自动识别、新手排障引导

* **3.4** — README 出到 11 种语言，海外用户也能上手

* **4.0** — **新增 Codex 与 OpenCode 的适配层，三平台一锅端**

* **4.0.1** — 11 个语种的文档同步补进三平台装法

迭代有多疯？**4.0 和 4.0.1 是同一个下午先后发出来的。** 在 AI 时代，产品刷新的计量单位是分钟。

* * *

## 三个平台分别怎么装

**Claude Code（首选）：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**Codex（OpenAI）：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**OpenCode（开源）：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

* * *

## 写在最后

有个念头我一直没变过：**技术该是所有人手里的工具，而不是程序员的专属特权。**

AutoCode 做的正是这件事。编程不用学，苹果电脑不用买，英文不用懂。你只管把想要的东西讲明白。

39 项技能，三个平台，跨天记得住，token 省六成。开源，不要钱，永久。

> *你开口说一句，编程全程自动跑完。*

> 

> GitHub：[github.com/ilang-ai/autocode](https://github.com/ilang-ai/autocode) 服务器：[dev.ilang.ai](https://dev.ilang.ai)（新人 $300 额度） 协议：[ilang.ai](https://ilang.ai) MIT · 免费 · 永久

有疑问去评论区找我。这一路，多谢各位陪着走。