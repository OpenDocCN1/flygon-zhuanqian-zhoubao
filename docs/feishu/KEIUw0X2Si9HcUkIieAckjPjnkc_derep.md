# 苹果 WWDC 2024 速览：Apple Intelligence 重构系统级 AI，史上最强计算器也登场

各位好，我是XXX，AI 领域的长期观察者。昨夜的苹果全球开发者大会（WWDC 2024）堪称科技圈的焦点事件，无数开发者与果粉熬夜守候，共同见证这一历史时刻。

作为一向低调审慎的科技巨头，苹果在人工智能领域长期保持沉默，如今终于打破僵局，不再是局外人，而是以崭新姿态强势入局。

在本次备受瞩目的开发者大会上，苹果终于揭开了 Apple Intelligence 的神秘面纱。这是苹果在人工智能领域的重大突破，将深度融入 iOS 18、iPadOS 18 及全新的 macOS Sequoia，为用户带来空前的智能体验。

![](img/e7edebd8d3d4e51eca4132f6d8e6608a.png)

主旨演讲开篇先是回顾了一系列系统更新，AI 话题则被安排在最后环节。老实说，操作系统的常规迭代并无太多惊艳之处，看直播时几乎要打瞌睡，因此这里就不赘述系统更新部分。

![](img/c6f41d8828ab03a133623f0dda45600e.png)

下文将重点梳理苹果在 AI 领域的颠覆性创新！

## Apple Intelligence

苹果对“AI”的诠释颇为独特：此处的 AI 并非我们常说的“人工智能 (Artificial Intelligence)”，而是苹果全新打造的“苹果智能 (Apple Intelligence)”概念。

![](img/3643d29a8b498758ae688723d188a2c1.png)

Apple Intelligence 的核心看点包括以下几个方面：

**语言理解与内容创作**

- 操作系统层面的全新写作工具已内置邮件、备忘录、Pages 等应用，支持一键改写、校对与摘要。
- 邮件应用可查看收件箱摘要，并提供智能回复建议。
- 备忘录与电话应用支持录音、语音转文字，并自动生成内容总结。

**图像生成与编辑**

- “图像游乐场”可依据现有照片与文字提示，生成自定义表情包等图像。
- 照片编辑能力升级，能识别并移除画面背景中的干扰物体。
- “回忆”功能可根据用户描述，调用图库素材制作具有独特叙事结构的“电影”。

**Siri 全面进化**

- Siri 换上焕新外观，功能大幅扩展，可在苹果自家及第三方应用中执行数百项新操作。
- 未来还将加入屏幕理解能力，实时理解用户在应用中的操作并作出相应反馈。

先来看一段 5 分钟的精彩总结视频，开开眼界。

![](img/6c9d69cfbfdb8e28a48f6f3a32676882.png)

[wwdc 2024 5分钟总结.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UZ8dbTn1goTwJ3xOrxZc82fenuc)

### 个性化体验

- 重要通知会自动置于前台。

![](img/19979b1768530eb1eff26c7f1fa03c38.png)

### 深度理解用户背景（借助设备上的应用程序）

未来最了解你的，可能不再是你母亲，而是你的 iPhone。

![](img/0b496c681ce62776f3eaea1c2dc498cc.png)

### 通话录音与笔记转换

![](img/c115e68b5f7433c6d8dd0dfe6a5bcc5a.png)

## Siri 与 ChatGPT

Siri 经历了全面进化：对话方式更自然，搭载更智能的 Apple Intelligence 生成式 AI 模型，并带来全新的界面与交互体验。

![](img/1b7e819d1f2213de6e8a96f719558c6b.png)

### 向 ChatGPT-4o 发问

![](img/690b12df69ca2094fa1ff637aea2836d.png)

当 Siri 无法解答你的问题时，你可以免费将其接入 OpenAI 的 ChatGPT-4o 模型。苹果承诺，你的信息与请求细节不会被记录，隐私得到保障。

与 OpenAI 政策一致，免费用户无需创建账号即可使用 GPT-4o；OpenAI 付费用户也能关联账号，使用付费功能。苹果透露，未来还会接入更多 AI 模型。

![](img/6ecaf2794acaebbf84d1ebf00a7bc41e.png)

![](img/f71e101870e0c2cb75d5c71526dcad5f.png)

这么多年过去了，原来苹果标志缺失的，正是这一块！

### 运作原理演示

![](img/07731876c22fc90b7e0afc849de20095.png)

Apple Intelligence 系统架构图，通过编排技术（Siri 底层的全新名称）来决定哪些任务在本地处理，哪些交由云端处理。

![](img/a83a9aa0fafb85c89d30603443252645.png)

苹果采用混合模型方案，结合设备端大模型与云端模型，以实现隐私与性能的平衡。

### 隐私至上的架构设计

**设备端大模型**

- 在 iPhone、iPad 与 Mac 上直接进行本地处理。
- 苹果凭借业界领先的芯片算力，在设备本地部署了强大的大模型。
- 该本地大模型可利用用户的个人数据（邮件、照片、备忘录等），提供高度个性化和情境化的智能服务。
- 日常大部分任务均可在本地完成，无需上传云端，有效保护用户隐私。

![](img/d40b35759b9c1654b78b3ea0f52f49eb.png)

目前看来，“苹果智能”套件在手机端本地运行，仅能在 A17 Pro 处理器上流畅跑动，也就是说只适用于 iPhone 15 Pro 与 iPhone 15 Pro Max；而搭载 M 系列芯片的 iPad 均可运行。

**云端模型**

- 对于超出本地大模型能力的算力需求，苹果将引入名为“私有云计算”的云端模型。
- 设备端的语义索引用于组织与查找相关信息。
- 用户数据在加密后才会传输至云端处理，苹果自身无法访问这些数据。
- 云端模型的隐私协议将开放外部审查，确保数据安全。

![](img/43a206321e44fee3d02444b8fb554c80.png)

难道这就是 OpenAI 将 ChatGPT 核心功能与最强模型免费向所有人开放的原因吗？苹果向你保证，使用 ChatGPT 时隐私保护是内置的——你的 IP 地址将被隐藏，OpenAI 不会存储请求。

- Siri 也进行了视觉改良。它不再是常规符号，而是会在 iPhone 屏幕边缘呈现跑马灯效果。
- 得益于语言理解能力的提升，你能以比以往任何时候都更自然的方式与 Siri 对话。
- Siri 现在能够理解先前的上下文。
- 你可以通过双击锁屏底部，随时向 Siri 输入文字。
- Siri 还能回答关于你 Apple 产品的疑问，例如询问如何发送预定的 iMessage 或电子邮件，Siri 会向你展示操作步骤。

![](img/b2ea92789a4cf733626e7c7d1b167e18.png)

### 在屏幕上执行操作

更酷的功能来了：Siri 现在能识别你当前屏幕上的内容，并执行应用内操作。例如，当你填写需要驾照号码的表格时，Siri 可以找到你的驾照照片，提取号码并自动填入。

等等……Siri 会监控我的屏幕活动吗？这有点让人担忧。

![](img/2e4fae4d9426035283db42a0e0080009.png)

![](img/50b613aeccf4726b8ba56b4accc6048b.png)

- 你可以要求 Siri 向你展示照片。
- 例如，你可以让 Siri 显示在特定地点、穿着特定颜色衣服的特定人物的所有照片；你还可以要求 Siri 修饰图像并应用不同滤镜。

![](img/e165ca2d48491dcf65066b5a78d9d63d.png)

![](img/bc131e7dd5c311866061c3353513e6bb.png)

全新的 Siri 能够自主操作，Jim 博士给出了详细解读。

这一切仰赖 Ferret-UI 这一视觉语言模型，它犹如一位智能侦探，能读懂 iOS 屏幕上的图标、小部件与文字，并理解它们之间的关系与功能。如此一来，Siri 不仅能自主学会使用 App，其他开发者也能通过 App Intents 让 Siri 直接调用他们的 App 功能。

![](img/4b6e7963ccb990673880d78477b4c3d7.png)

> WWDC 上大家都期盼见到焕然一新的 Siri。事实上，苹果已发布一篇论文，披露了超出预期的更多细节。论文名为“Ferret-UI”，是一种多模态视觉-语言模型，能读懂 iOS 移动屏幕上的图标、组件与文字，并推断其空间关系及功能含义。
>
> 你可以向 Ferret-UI 提问：
>
> - 概述这张截图的内容；
> - 为交互元素 [bbox] 提供最贴切的功能短语；
> - 判断 UI 元素 [bbox] 是否可点击。
>
> 有了这种强大的屏幕理解能力，添加动作输出使其成为完整设备助手并不困难。
>
> 论文还详细说明了数据集与 iOS UI 基准的构建。这种前所未有的开放性，真正重新定义了苹果的 AI 研究方向。
>
> 这篇论文四月悄然发布，几乎未做宣传。https://arxiv.org/abs/2404.05719

![](img/82f3dc4d10a124c35edf2e3b5a7b3371.png)

### Siri 可查找与请求信息

![](img/b29de74a6f39ceac0187a3ff88c582a6.png)

[Siri与其他APP交互.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZEDSb32yToK9nExMhJXcPVQPnAc)

- 例如，当你询问朋友航班何时到达时，Siri 会通过搜索 iMessages 和电子邮件自动找到相关信息。

![](img/da1e6786d830d35263b0f12ad9d2788c.png)

Apple 正把人工智能驱动的写作能力集成到各应用中，几乎覆盖你书写的每一个地方，包括邮件、笔记及第三方应用。

### （API）可通过在应用中声明函数来使用

![](img/43c3176714e42b62ac39cc9db815ae2c.png)

Apple 还发布了 App Intents API，让开发者能将应用操作与内容深度集成到跨平台系统体验（包括 Siri、聚焦、小组件、控制中心等）中。

可在以下链接了解更多关于 App Intents API 的信息：https://developer.apple.com/documentation/appintents

### Siri 全新书写工具

#### 校对与摘要

告别 Grammarly 和 Quillbot！Apple 的校对功能在整个 iOS 上免费提供语法、用词和句式建议。它附带解释的编辑建议，帮助改善你的写作。

对于长文章，摘要工具可提炼关键点供快速查看，或为收件人创建简短概述。它还能在你的收件箱中总结长邮件，让你迅速掌握每条消息要点。

Apple 还更新了智能回复。虽然这并非新功能，但由 Apple Intelligence 驱动的升级让它更精准。

因此，这些内置于操作系统的新功能与免费功能，几乎令市场上的第三方写作工具失去了市场。

![](img/6f712ef1a32a8297db7df316e91fb21b.png)

Siri 能够总结电子邮件，而不仅仅是邮件的前几行。

![](img/5138fcc09833aef7d26bcc4a6f639265.png)

#### 改写功能

全新的“重写”功能会为你的草稿生成替代版本，让你选出更符合风格或语气的版本。根据预览，选中文本时，重写功能会以小蓝按钮形式显示。

![](img/fde115ffba742daf40fb50c3ea194e42.png)

点击它，你会看到选项，可让写作更“友好”、“专业”或“简洁”。你甚至可以下达特定指令，比如“把这写成诗”。

![](img/9377ec11a27b21a119ec8923ac45c9ed.png)

- 回答问题并帮助 Siri 生成回复

例如，Siri 会通过屏幕 UI 提示你选择开车还是乘坐 Uber，并根据你的回答生成回复。

![](img/009810837ad9112024d82789096b4588.png)

- 适用于第三方应用程序、邮件与 Pages

## Genmoji：AI 生成的表情符号

Apple 推出了 Genmoji，将表情符号提升到新高度。

![](img/2a89cce5cdca57f22db0bae8100b3eb9.png)

[Genmoji.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CaRHbKNueoEfKRxthk3c0o8Rnjg)

用户现在可以通过输入描述来创建原创表情符号，Genmoji 将出现并提供额外选项。

以下是一些示例：根据提示生成表情符号图像

![](img/fd01a91e26fc1523d6447451773d094e.png)

### 根据照片库中人物照片的草图生成图像

你甚至可以根据照片为朋友和家人创建 Genmoji。跟表情符号一样，Genmoji 可以内嵌到消息中，或作为贴纸或 Tapback 反应共享。这为你的消息体验增添有趣的个性化元素。

![](img/33f5affcdab6dcdb7ada854f8af1a63e.png)

## AI 驱动的照片应用

借助自然语言支持，搜索照片和视频更便捷。例如，你说“弗兰克在公园里和她的狗玩”即可搜索特定时刻。视频搜索也得到增强，可在剪辑中找到特定片段。

![](img/da3e4682e471f2903b502c61ee4b3d84.png)

通过“回忆”，用户可输入描述，Apple Intelligence 将根据照片主题撰写带章节的故事，并将其安排成一部电影，同时匹配 Apple Music 歌曲建议。

对于图库中存有成千上万张照片的人来说，这个功能非常贴心，我迫不及待想尝试。

根据 Apple 说法，用户的照片和视频将保存在设备上，不会与 Apple 或其他人共享。

跨应用执行操作：比如，如果你要播放朋友在 iMessage 中发给你的歌曲，Siri 会找到该特定人消息，并用音乐应用播放该歌曲。

![](img/89dc99c1a9ad665f00db782579e3d966.png)

## 图像游乐场 Image Playground

图像游乐场是 Apple 对 Midjourney、OpenAI 的 DALL-E 或 Google 的 Imagen 的回应。它是由 Apple Intelligence 驱动的文本生成图像工具。

![](img/6c94da7fb4d9bac5c2991b27d28a8761.png)

[图像游乐场.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZQj1bqa3aoIF5Mx9MTYc54T0ntb)

它集成在消息和笔记等应用中，并作为独立应用提供，允许用户轻松尝试各种概念和风格。用户可以输入描述、选择个人照片并挑选喜欢的风格来生成图像。

以下是独立应用的外观：

![](img/ef9a823aa9cd0963a2cb1600a3d9d8cf.png)

![](img/4273a1c47e6c192372973c6ce3171937.png)

未提及 Apple 是否使用自家图像模型，因此他们可能正在使用 OpenAI 的 DALL-E 3。

### 将草图转换为图像 Image Wand

在笔记中，Apple Pencil 工具调色板中的图像魔杖功能可将草图变为令人愉悦的图像。

![](img/48dcb3b9787f1e41b88a602ad76b6b9e.png)

![](img/59e868dcc163b1fe442d0b9a70fa2245.png)

![](img/6dc116947ab44a7627d25add838e72d9.png)

[Image Wand.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RvjnbDa25oyTQNxF8O3cVA4anwh)

粗糙的草图可转化为更精美的图像，用户甚至可以选择空白空间，根据周围区域的上下文创建图像。

如果你是开发者，Apple 将发布图像游乐场 API，以便将其集成到你的应用中。这非常令人兴奋。

### 将人物从背景中删除

![](img/147f865f80592b484a193082142eed31.png)

![](img/a1ad61d3966678fe549d0f986918fbc6.png)

[照片编辑.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ff6Zb3uWsoHCKJxBx1Hcxu7unwd)

### 把 AI 画图能力装进你的 App
开发者能通过 Image Playground API 在自家软件里生成图片。

![](img/0ed678aa56fa278c1a9929b771f9629d.png)

### Xcode 让 Apple Intelligence 代码在设备本地运行

![](img/7d4e789b5d9151a01e614f1601dd2182.png)

## 哪些机型支持 Apple Intelligence？

WWDC 2024 的大幕刚刚落下，大家都跃跃欲试。但先别急，得先搞清楚适配条件——这些 AI 新功能并非全系通吃，对硬件配置有明确要求。就 iPhone 来说，仅 iPhone 15 Pro 和 iPhone 15 Pro Max 能运行 Apple Intelligence。

要是你手头是旧款机型，哪怕能升级到 iOS 18（比如 iPhone 13），也没法使用这套智能系统。iPad 和 Mac 用户也要注意，必须搭载 M1 或更高级别芯片才能解锁 Apple Intelligence，老款 iPad 和 Mac 只能在一旁看着。

发布时间上，Apple Intelligence 会在今年夏季率先在美国开启小范围测试，秋季推出测试版，明年才会全面开放。

# 苹果 AI 的未来蓝图

WWDC 2024 上，苹果发布了一系列前沿技术和新产品，尤其在人工智能和终端设备领域有重大突破。此次大会不仅彰显了苹果在软硬件结合上的创新，也清晰勾勒出其 AI 战略布局。

## 向开发者开放 AI 能力

本次大会的一大看点，是苹果把 AI 能力以 API 形式开放，让开发者调用接口构建自有应用。这一动作表明苹果高度重视开发者生态，也预示着苹果生态内的软件即将迎来 AI 改造——这句并非夸张之词，因为应用才是 AI 真正的落地场景。

以 Apple Intelligence 为例，它融合了个性化智能与隐私保护架构，是苹果 AI 战略的核心部分。开发者借助 API，可以把邮件改写、图像生成等智能特性集成进自家应用。

Siri 也迎来升级，新版 Siri 能处理更复杂任务并理解上下文，交互更智能。开发者通过 Siri API 制作语音控制应用，将大幅提升 App 的易用性与互动感。

## 私有大模型与 AI 应用的价值

发布会上，苹果与 ChatGPT 合作，同时强调每个人都该拥有私有化大模型，这与苹果一贯重视用户隐私的理念高度一致。通过在设备端处理数据，苹果既能提供强大 AI 能力，又能守护隐私。

要实现这一目标，设备端语义索引和私有云计算是关键技术。用户数据可在本地处理，无需上传云端，隐私更安全。

苹果始终认为，应用是 AI 真正的出口。通过强化 Siri 和 Apple Intelligence，苹果希望在应用层推广 AI。例如，Siri 可在不同应用间执行操作并生成个性化回复，给用户带来前所未有的便利。

苹果并非唯一布局 AI 硬件的厂商，微软、联想等公司也在为自家设备植入 AI。未来，硬件设备都会被 AI 加持，采用本地与云端双模型协作模式。比如联想推出的 YOGA Pro16s AI 元启，内置了联想小天。

![](img/0bc7c50cb11bde3902004db2a8fdb79b.png)

![](img/68fd7a22a7036ac63570f66765a799e5.png)

微软还推出了面向 AI 体验的全新品类"Windows 11 AI PC"，融合强劲 AI 硬件与云端 ChatGPT，标志着 Windows 平台迎来数十年最大变革，PC AI 创新进入新篇章。

![](img/cea72a9022756c3dbee824606b4daf95.png)

总而言之，无论是苹果还是微软生态，本地加云端的组合模式，都将成为未来标配。

## 苹果硬件依然领跑市场

凭借创新硬件与生态系统，苹果继续稳居全球终端设备市场头部。此次发布会进一步巩固了领先位置，重点更新包括：

VisionOS 2 引入了空间照片、SharePlay 等特性，用户体验再上台阶。例如，佳能相机支持录制空间视频，Vimeo 应用也已适配 VisionOS，体现了苹果在生态扩展上的用心。

iOS 方面，新增应用图标自由布局、可自定义控制中心、多页控制中心等功能，让用户能更灵活地个性化 iPhone 体验。

这些提升既体现了苹果在软硬件方面的实力，也彰显其持续优化用户体验的决心。

## 苹果的 AI 战略与远景

回顾 WWDC 2024，苹果正致力于构建自有 AI 生态，期望在该领域重现“iPhone 时刻”的成功。凭借 API 开放、终端智能化增强以及对隐私的重视，苹果有望继续引领 AI 应用风向。

VisionOS、iOS、iPadOS、macOS 与 Apple Watch 的生态系统扩展，表明苹果正在多平台推进 AI。这种跨平台协同，将为用户带来更统一、更智能的体验。

接下来，我们逐一看看各系统都有哪些新变化。

# VisionOS 2

+ Vision Pro 即将在以下国家/地区上市

![](img/031458ad7a48910b20606d4fc2a3205d.png)

+ 支持将 2D 照片自动转换为空间照片

+ 查看照片时，可用 SharePlay 与他人共享

+ 握拳即可查看时间并进入主屏幕

+ Display 支持将屏幕显示为宽屏模式

+ 推出全新 TabletopKit Enterprise API 框架

+ 佳能相机现已支持录制空间视频

+ 全新 Vimeo 应用现已适配 VisionOS

![](img/5d3bb57b980e0ce1e8774b6749b9575a.png)

# iOS

![](img/f717a80bdf418e1be0d1bb66e39fdfa4.png)

### iPhone 主界面更自由

App 图标可放置在屏幕任意位置

![](img/8407b739fb90a5e783aa06e7f6e9e618.png)

支持更改 App 图标颜色

![](img/c92d18740273665c8c00a0cbbb912f32.png)

![](img/3353dfd53d722a483a45313933d26ed8.png)

### 控制中心可自定义

![](img/503c5f7a933db672803f3b6bf0461777.png)

+ 控制中心支持多个页面

+ 控制中心可自定义

+ 开发者可借助 Controls API 提供小部件，这些控件也能在锁定屏幕上使用

![](img/2cb16247cf1e22da245611f936e49687.png)

### 隐私方面的升级

+ 锁定或隐藏 App

![](img/28e4eca87c1322c66a8b5ec09b13d6d3.png)

+ 支持隐藏 App

![](img/74d0e37485f9e4c0b1933d11e17f0796.png)

+ 管理 App 的联系人访问权限

+ 参照图像访问控制，可选择与 App 共享的联系人

+ 配对配件时无需请求本地网络权限

+ （使用专用的配件连接对话框）

### iMessage 新增功能

+ 支持稍后发送消息

+ 可用表情符号作为消息回应

![](img/b9da59d1a71b3ebf182cfe4dd17e9b57.png)

+ 文本格式支持，包括加粗、下划线、删除线等

![](img/122060de01bd29d7e00d6773a34a3b97.png)

+ 支持通过卫星发送 iMessage

### 邮件App更新

+ 设备端邮件分类

![](img/3c443d801fdd76651bc187f1bbd49039.png)

+ 分类包含社交、促销、购物订单、更新等，并按公司归类，例如可查看 United Airlines 的所有邮件

![](img/098059ef3ffb6f6bb599976fc8a95a16.png)

### 地图新增功能

+ 徒步地图（美国）

![](img/fcbddeefd55c0a58e469d6fea5a1d701.png)

+ 通过 Tap to Cash 汇款（无需电话号码）

![](img/cc09066f2763d72bd7b7f2106e78d327.png)

+ 在线使用 Apple Pay 付款时，可选择积分或分期付款

![](img/b35de1680c57e8e999ddcf61103c523e.png)

### 游戏模式

+ 最大限度减少后台活动

+ 提高连接 AirPods 时的响应速度

![](img/0d791ebfd87d52b0056471f39ddd0444.png)

### 照片App重新设计

+ 照片应用全新设计

+ 基于主题、人物和旅行的收藏将显示在照片网格下方

![](img/826e03606f50328d1542920c32ed0b6a.png)

### iOS 与 macOS 独立密码 App

![](img/05cd7b1bf28ec75e753e046b0873216c.png)

# iPadOS 18

![](img/037ee74ccfb34b20110dc60aae4a0ce9.png)

+ 浮动标签栏（可扩展为侧边栏），支持将侧边栏项目拖入浮动栏

### SharePlay 屏幕共享：点击并绘制，指示对方点击位置

![](img/84edfd997c2a344a67ca29a26f4abc99.png)

### iPad 终于有了计算器 App

最令人意外的当属 iPad 计算器功能。iPad 问世 14 年后，iPadOS 18 终于推出了计算器 App，回应了用户长久期待。苹果的理念是：迟到，但做得最好。

![](img/e1538920b82192b25bdc51ffeaf0b5ec.png)

[iPad 上的实时数学计算器.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZtfkbRLueoZ0yjxtBzfcJyGLnba)

计算器内置全新数学笔记功能，支持用 Apple Pencil 手写数学表达式，输入更直观自然。在等号后稍作停顿，App 会自动给出计算结果，结果同样以手写形式呈现，亲切直观。功能覆盖从基础到科学级别的各种运算，甚至支持变量赋值、插入图形，并在同一图形上叠加多个方程，十分强大，对学生和专业人士都很实用。

有了这款计算器，高考题还需要亲自动手吗？

这一功能也扩展至 Notes App，iPadOS 18 为其带来 Smart Script，显著提升手写清晰度，让书写与阅读更流畅。使用 Apple Pencil 随时记笔记时，功能会自动修复笔迹，使其更清晰。苹果表示，该功能基于强大的“设备端机器学习风格”实现，简单说就是人工智能。

![](img/ea2fcdf43488c4b19523ea2c83ee9861.png)

### 公式笔记，结果即时显示

+ 用 Apple Pencil 在笔记中书写数学方程式，结果会自动计算并显示在屏幕上

![](img/17e077e0013d66ab7bb1f47823acde5a.png)

### 根据变量值显示图形与结果

![](img/0eb4f75a208a98d10857c69cbcc4331a.png)

+ 笔记 App 中的智能脚本

+ 手写改进（使用本地机器学习学习你的书写习惯）

# macOS Sequoia

![](img/051056fbfb35071a47b0adda5ea40a30.png)

### iPhone 镜像

+ 即便 iPhone 在另一个房间，你也能查看并控制其内容，支持无线操作

![](img/b3df0b9daf1a3813da9f3a8ad36954a3.png)

### iPhone 通知同步至 Mac

+ 点击通知后，App 会在 Mac 上打开，声音通过 Mac 扬声器播放

+ 即使 iPhone 处于充电或待机模式，也能在 Mac 上使用 iPhone

![](img/2db9201dc792aaeacfaf9db47f1480d3.png)

+ 支持将文件从 Mac 拖放至 iPhone

+ 窗口可自动排列到网格位置

![](img/a922aba1411eb0f84764b2e92071ef02.png)

### 演示者预览

+ 共享前预览窗口

+ 为视频添加背景（使用 macOS 原生 API）

![](img/2bcf435ad732ccbe3a41a2fa5e560aa4.png)

### Safari

+ （AI）利用机器学习检测并高亮信息（音乐、人物、电影、地点）

![](img/87c9bff8e8ac2fd16ace4d9f52406fa7.png)

+ （AI）获取文章摘要，并显示自动生成的目录

![](img/180a0c6ca43092326f84aacc99600b1f.png)

### 游戏

+ Gaming Porting Toolkit 2 让将 Windows 游戏移植到 Mac 更容易，也能轻松把 macOS 游戏导出到 iOS

![](img/5511e069054fc7ab2e67a97b9bdd46df.png)

### 音频与家居

+ 摇头拒接电话，点头接听电话

+ 游戏空间音频（开发者个性化空间音频 API）

+ 将电视节目中的音乐添加到资料库

+ 字幕优化

+ Portrait TV 桌面壁纸，Apple TV+ 节目可设为壁纸

![](img/b892c6ba62a1aab45606a71c2be78933.png)

# Apple Watch

![](img/c9ccc3c5ef489c20f17d4dc703102206.png)

### 锻炼强度追踪

+ （依据年龄、心率及其他数据评估）

![](img/5aff9c9ae0803fbc7314119af39fdb24.png)

### 自定义 iPhone 健身 App 的概览屏幕

![](img/0f4616c5ea1fffaf275accc82b38a956.png)

### 全新生命体征 App

+ 查看心率等指标，比较趋势，并在出现重大变化时接收通知

![](img/914fa56f8154d343b020bc5fef95e460.png)

### 智能堆叠

+ 小部件会自动添加，例如下雨时显示降水图

![](img/e7d000d79feda0a467302f0cd45b2b23.png)

### 双击 API

+ 在 App 中实现双击操作（双击即执行）

+ 为手表界面挑选完美照片

# 结语

本次 2024 年 WWDC，苹果向外界传递了一个明确信号：它不再满足于循序渐进的小步改进，而是要大胆突破技术边界，开启设备与日常生活深度融合的新时代。此次发布的内容展现了苹果的雄心壮志，预示未来设备会更加聪明，能够预判我们的需求，成为生活中不可或缺的伙伴。

作为苹果 AI 领域的招牌技术，Apple Intelligence 正推动个人计算迈入新纪元。这项技术让设备具备更深层的理解能力，在工作、学习和生活中更好地服务用户。

与此同时，iOS、iPadOS、macOS、watchOS 和 tvOS 等系统的一系列改进，进一步体现了苹果打造统一、直观生态系统的承诺。这些更新不仅提升用户体验，也确保苹果设备在不同场景下都能提供一致且高效的服务。

此次 WWDC 不仅是对苹果技术实力的展示，更是一次关于未来愿景的大胆宣言。我们期待苹果继续秉持创新精神，推动科技与人类生活深度融合，开启一个更加智能、更互联的未来。

![](img/f42d892a3e89588bb216fc809c020b55.png)

如果本文对你有帮助，欢迎为元峰点个赞👍。
