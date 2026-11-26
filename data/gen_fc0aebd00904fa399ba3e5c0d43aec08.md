# 做飞书AI工作流的几个月，我才明白：拖垮团队的从来不是技术

这篇算是我们过去几个月做飞书AI工作流的一次坦诚复盘。

从2025年12月起，我们用飞书工作流打通了AI带货视频的生成、交付和私域获客。那段时期确实有成绩：飞书AI工作流表格售出50多套，也陆续有客户咨询、成交和转介绍。

但后来产品端出现问题，销量开始下滑。

起初我们以为，是模型不稳、接口不稳、技术不够强。复盘之后才发现，情况远不止于此。

真正的问题在于：我们对产品模式的思考不够深入。工具能不能跑通是一回事，客户会不会用、能不能用出结果、能不能持续维护，又是完全另一回事。

所以这篇文章不想包装成功经验，也不想美化案例。只想把我们真实经历过的事情讲清楚：怎么起步的，怎么卖出去的，中间踩了哪些坑，赚过什么钱，又为什么后来销量掉下来了。

回头看，有些做法确实幼稚，但都是我们一步步踩出来的。

# 一、为什么我们会做飞书 AI 工作流

我们原本在跨境电商和海外营销领域深耕多年，也积累了一些TAP机构资源。做久了之后发现，跨境卖家在内容制作上总有几个绕不开的痛点。

达人沟通周期太长。一个视频从沟通需求到最终交付，快的要两三周，慢的则要一两个月。

成本也不低。腰尾部达人一条视频几十到上百美元很正常，更棘手的是，视频上线前没人能保证它到底能不能转化。传统实拍也一样，场地、演员、设备、剪辑一套下来成本高昂，最终效果还要靠运气。

所以我们一直在思考：有没有一种办法，能以更低成本、更快速度，批量产出能带货的短视频？

2025年底到2026年初，AI视频生成发生了明显变化。sora2、Veo3、Seedance 2.0等工具相继出现，我们第一次感觉到：AI视频不只是“看着很炫”，真有机会落地到带货场景里。

当时我们做了一个判断：

如果把AI视频生成能力接入飞书，让客户在飞书里填写商品信息、卖点、目标人群，系统自动生成视频，并把结果写回表格，这件事应该有市场。

理由有两方面：一方面，飞书工作流有一定技术门槛，普通卖家未必会搭；另一方面，跨境卖家确实需要低成本、高频地产出短视频。

现在回头看，这个判断不算错。真正出问题的地方在于，我们当时过分看重“能不能跑起来”，却把“后续怎么交付、怎么续费、怎么规模化”想得太简单。

2025年12月，我们正式启动了这个项目。

# 二、我们是怎么把飞书 AI 工作流搭起来的

## 2.1 一开始的技术选型

我们的技术栈并不复杂，基本都围绕飞书生态展开。

+   飞书多维表格：存放客户信息、商品信息、订单记录、生成结果

+   飞书自动化：负责触发流程，比如客户提交需求后自动进入生成环节

+   飞书开放平台 API：处理自动化本身覆盖不到的逻辑

+   sora2/Veo3 / Seedance 2.0：负责最终视频生成

早期我们也用过扣子（Coze）搭工作流，通过云雾 API 调用 Sora2。那个阶段主要是为了先把流程跑通，没有太多架构设计。

最初的流程很简单：

客户在飞书里提交视频需求，自动化流程被触发，系统调用视频生成模型，生成完成后把链接写回多维表格，再通知客户。

听起来不复杂，但真正开始交付时，问题会一个接一个地冒出来。

## 2.2 三个版本的变化

### 第一版：扣子 + 飞书多维表格

第一版是跟着教程搭建的。扣子负责跑工作流，飞书多维表格作为客户填写需求的入口，生成后把视频链接写回表格。

这个版本的优点只有一个：能跑。

但问题也很明显。客户一多，管理就开始混乱。多个客户的需求混在一起，状态也容易互相影响。出问题时很难查清，到底是扣子的问题、API 的问题，还是表格配置的问题，经常只能靠猜。

**最致命的是，当时用的云雾 API 调用 Sora2，经常崩溃。** 客户填了需求，等半小时甚至一小时，最后只收到“生成失败”。这种体验非常伤信任。

第一版，只调用 sora2

[PRE0]

[PRE1]

### 第二版：外包做飞书 AI 工作流

为了让系统更稳定，我们找了外部技术团队，做了一套基于飞书自动化和多维表格的 AI 工作流，不再依赖扣子。

这个版本确实比第一版稳定，但新问题也随之而来。

外包交付之后，后续维护跟不上。遇到 bug，对方响应慢；想加新功能，要么报价很高，要么说实现不了。更尴尬的是，有些问题他们自己也不一定能立刻定位。

那时候才意识到：如果这个东西是你的核心业务，技术不能完全交给别人。哪怕一开始自己不会，也得慢慢啃下来。

### 第三版：自己接手，边学边改

后来我们被迫自己学飞书开发。自动化、API、Webhook、多维表格权限、字段结构、日志表，这些东西都是一边出问题一边学。

从第一版 Demo 到能交付客户使用，大概花了一个月。

现在的流程大致是：

第一步，客户在飞书表单里填写商品名称、核心卖点、目标人群、视频风格等信息。

第二步，自动化流程根据客户选择的类型，调用不同模型。主流程用 sora2/Veo3 / Seedance 2.0，备用流程接可灵。文案优化和商品图生成，则用 Grok 和其他生图工具补充。

第三步，视频生成完成后，结果写回多维表格，并通过飞书消息通知客户。客户可以直接在表格里预览、下载。

流程跑顺之后，客户从提交需求到拿到视频，快的时候 5 到 10 分钟能完成。慢的时候主要取决于视频长度和模型队列。并且支持客户批量生成

最终版：[对外案例展示-专业工作流46项](https://ecn79ilqgklz.feishu.cn/base/XCchbhzj2avg1FscB87ciM5Dnc0?from=from_copylink)

[PRE2]

[PRE3]

[PRE4]

**我们做出来的视频**

[PRE5]

[7f78505183032cd4cf54b06caa7e309f.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Pe5QbKsomo734qxMBd2cMfA8n7c)

[PRE6]

[f53b1c2781912aac7bf777c48135cd5f.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Jf4Ibe4DFou0PCxJS2QcbsahnuL)

[PRE7]

[63d1da51029b7b7624aa5865cb6e4864.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/KmqUbd5PYo8YRExOEkscdgn1nkb)

[PRE8]

睡衣

[PRE9]

[150627d89c3542a1d92cdfbbaf999f17.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Pg5gb9ltEoFwpMxQjrEcDZu1nWg)

棉签

[PRE10]

[8e2f1379ba55ea340226d4723bb5f069.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/G1WSbotLdoFkFsxMvXFcj5O9n6f)

短袖

[PRE11]

[e6f7f98b39026baa751e5bced52d41d2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZT59b3Y66oQlnjxnN06cSaRrnbh)

鞋子

[PRE12]

[496f7c893c932152cc4065ccdfd5bc4f.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/JS2mbyH5JoPqrxxMIdWcZjU5nBc)

地板清洁

[PRE13]

[0c42e3f2405ef91742a4273a567a2ec0.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ix8ObT8DdoH8tFx00u0cvDawnvf)

服装

[PRE14]

[e2c0707090286fd28cf3ff6846187e21.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/TFWNbWZ36ob901xChx6cdQWTnlg)

外贸

[PRE15]

[2dba316fe3eaf87c9d39cc9435c174e7.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AS7mbSLKwofsjcx6BlxcgcksnO3)

家清

[PRE16]

[9ey_Pgbn0w4g-moVjX0Yp.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/TBFwbn3fJoQS5MxP15acZS3DnMg)

保健品

[PRE17]

[dDMbhgkUFUuPVyMkali8c (1).mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CbIrbAvYJoBnV7xNpSScqUoDnOf)

卷放棒

[PRE18]

[eac756d4-798d-4b00-8653-08a009ab44b5 (1).mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/T1A5b3OwJo1dPixr1axcW0JWnHU)

急救包

[PRE19]

[S_kg2TkGEVx7yj4PFfY-F.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Mc5Cbce1boZvwmxwso3cVcxmnjh)

雨鞋套

[PRE20]

[2451de6b-d1e7-47c1-a086-5d75d12514ae.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ChenbOT3pooZ56xjvZ0crgykn1e)

除螨喷雾

[PRE21]

[-_bvxaznChjOf4Aj3uTRr.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/L3AvbhVClooIxLxm6GMcmG4nnaf)

精油

[PRE22]

[0P15UIZgoK1TDOn41oyTa.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Rvb1b4hGYoT0PfxMnVPcL8cgn9d)

短袖

[PRE23]

[f0e9d6e3-137e-435b-8e12-6cb299a83a54.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Qdkib8JlIo8sz7xPJCWcaRgbnlE)

投影

[PRE24]

[P4-iepZsIPAUhRRRa6Ra- (1).mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Mtobbwj8ToAMvPxadCmcMNVUnhm)

包包

[PRE25]

[bd9e3cf1-e738-48f5-9d38-443bc3fd1e10.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Mwbsb3QEloylI1x9ClscqV5Znsj)

厨房围裙

[PRE26]

[Sl0VWQNxgXApUYqOS_uPh.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/G5mVbj7I5ozrARx2XnMc6Q97n4b)

保健品

[PRE27]

[ZZ6MXAUjJS-kTzktwVDtg.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EoRBbLOaVoe33HxBh3xcokmdnHh)

喷雾

[PRE28]

[ZZuXXc0KTqrJAG14cqwzp.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/KcMPbAJfPoh25Zx4IqUcpbyMn2g)

## 2.3 这中间踩过的坑

### 坑一：把系统建在不稳定的低价接口上

2026年1月开始，我们踩了一个很大的坑。

当时 Sora2 是我们的主力视频模型。为了降低成本，我们使用三方接口去调用 Sora2，单次成本大约在 0.06～0.2 元之间。

这个价格看起来很有吸引力，但背后的风险也很明显。这种低价接口不是标准官方链路，稳定性、风控、可持续性都很难保证。

刚开始只是偶尔报错，比如 500 错误、超时、生成失败。有时候同样的参数，今天能跑，明天就跑不出来。我们最初还以为是小问题，于是加了重试机制，失败后自动重试。

但后来发现，重试只能解决一部分问题，解决不了底层链路不稳定的问题。

2026年1月起，OpenAI 官方风控明显加强，很多三方接口陆续出现不可用、限流、失效的情况。我们也直接受到影响。那段时间最痛苦的不是技术问题本身，而是客户的感知。

客户不会关心你后面用了什么接口，也不会关心你遇到了什么风控、限流、模型波动。客户只会觉得：

我付钱了，为什么这个东西不能正常用？

那时候我们一天要同时面对十几个客户的质疑。每天大量时间不是在优化产品，而是在解释、补救、排查、安抚客户。人的心力基本都耗在这件事上。

这就是我们3月份最真实的状态。

后来 Sora2 这条链路基本走不通，我们依托低价 Sora2 搭建起来的视频工作流也几乎失效。最后只能重新调整方案，切换到 Veo3、Seedance 2.0，同时把可灵接进来作为备用模型。

这件事给我们最大的教训是：