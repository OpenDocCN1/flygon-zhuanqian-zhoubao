# MiniMax 与 🛰️支付 MCP 实测

各位朋友，我是XXX。近期有个奇怪的毛病：只要对着电脑屏幕，脑袋就开始发胀，完全提不起精神。

于是我决定先躺平，打开《王者荣耀》，用安琪拉的火球烧了一波小兵。可玩多了，反而觉得生活没什么意思。

后来我随手打开手机上的 GitHub，偶然刷到了一个 MCP 开源项目。看完之后，心情突然振奋起来，那种激动劲儿，简直堪比在峡谷里偷水晶逆袭。

这个 MCP 主打一键生成图片、音频、视频，算是创作方面的全能选手。

它都有哪些本领？先看下面这个列表：

![](img/13340000b6f98346c254b14e580c1b54.png)

光看介绍当然不够，我们一向喜欢动手实操。于是我从颓废中抽离出来，开始整活。

为了让大家也能完整复现，我准备做一次深度体验，讲得比较细致，甚至会聊到如何在 Cursor 里配置😄。

## 一、MiniMax MCP

### 一）MiniMax MCP 安装步骤

先看 MiniMax MCP 的开源仓库：https://github.com/MiniMax-AI/MiniMax-MCP

我用 Monica 简单梳理了这个项目，大家先感性认识一下：

![](img/14ebc777493301dffc9b5fee23155826.png)

为了顺手调用 MCP，还是得调用我们的老朋友 Cursor。打开 Cursor 设置 → 工具与集成 → MCP 工具 → 新建 MCP 服务器。把下面这段 JSON 配置贴进去：

```
{
  &quot;mcpServers&quot;: {
    &quot;MiniMax&quot;: {
      &quot;command&quot;: &quot;uvx&quot;,
      &quot;args&quot;: [
        &quot;minimax-mcp&quot;,
        &quot;-y&quot;
      ],
      &quot;env&quot;: {
        &quot;MINIMAX_API_KEY&quot;: &quot;insert-your-api-key-here&quot;,
        &quot;MINIMAX_MCP_BASE_PATH&quot;: &quot;local-output-dir-path, such as /User/xxx/Desktop&quot;,
        &quot;MINIMAX_API_HOST&quot;: &quot;api host, https://api.minimax.io | https://api.minimaxi.com&quot;,
        &quot;MINIMAX_API_RESOURCE_MODE&quot;: &quot;optional, [url|local], url is default, audio/image/video are downloaded locally or provided in URL format&quot;
      }
    }
  }
}
```

第二步，设置环境变量。先在 MiniMax 开放平台申请一个 Key，页面在这里：

```
https://platform.minimaxi.com/user-center/basic-information/interface-key
```

![](img/e0997e9f484149b3e4f4bcabb3a475b4.png)

拿到 Key 后，填入刚才配置里的 MINIMAX_API_KEY。

> 新用户自带 15 元代金券，可直接抵扣。

MINIMAX_MCP_BASE_PATH 是本地输出目录，随便填一个本地路径即可。

MINIMAX_API_HOST 可填国际或国内地址，但要和 Key 保持一致。比如 Key 是国际版，host 就填 minimax.com。

![](img/23c649348fc4ca8142e51f44cbce35e4.png)

MINIMAX_API_RESOURCE_MODE 用来选资源模式，默认是本地文件，也能选 URL，选了之后会返回一个链接。

指示灯变绿，就算配好了：

![](img/eaa79f6836193514677593020a0d5223.png)

### 二）语音合成实测

先来体验下语音生成，拿小米雷军发布会开场白做示例：

```
帮我把这段文字生成音频：“大家晚上好。欢迎大家参加今晚的发布会。今天呢新品很多时间有点长，希望大家呢提前做好准备。今年呢是我们小米创业的15周年，借这个机会呢简单的跟大家汇报一下进展。上个月呢我们发布了第一季度的财报，这是我们小米历史上发布的最好的一份财报。”
```

几秒钟后，音频文件就生成好了，直接保存在项目里，Cursor 内也能直接播放：

![](img/d366e0385100b21fca579c57deeccdad.png)

默认音色是个少女音，大家先体验下：

![](img/9db753719bcc22dadc55589cea2ad219.png)

[t2a_大家晚上好。欢迎大家_20250628_093119.mp3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/I3i3bhmH4oB79Kxfw8jcfrcknoc)

想换嗓音？先问问它目前内置了哪些音色：

![](img/c59591c64eb6cdca3b12b8ac4e7d6c22.png)

音色库挺丰富的，中文、粤语、外语都有。

这里我挑个甜美女声来给雷军的那段发言配音😂。

![](img/6b776b6b90c2d698c72d2dfbcf95361b.png)

[t2a_大家晚上好。欢迎大家_20250628_093819.mp3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/BABubbnxPo7vACxPifFcxsB7nsf)

哈哈，挺有意思的，听起来还挺自然。

要想输出更稳，也可以在 Cursor 里自定义规则：

![](img/192533e9bb975fd819b1fdde3435c43c.png)

### 三）声音克隆体验

接下来试试声音克隆。我找了一个在 YouTube 上挺喜欢的小姐姐音色来做实验。

> 注：仅供娱乐，请勿用于不当用途。

先来听原声：

![](img/99c3a2d34e77bbbf4376f199c541985a.png)

[MiniMax-MCP-2.mp3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CXr9b8wSforvE5xnK1ScuABgnVg)

我想让这位小姐姐来念雷军的那段发言，提示词如下：

```
帮我克隆shouquan-yuyin.mp3里面的声音，然后利用这个克隆的声音把这段文字生成生成音频：“生成音频：“大家晚上好。欢迎大家参加今晚的发布会。今天呢新品很多时间有点长，希望大家呢提前做好准备。今年呢是我们小米创业的15周年，借这个机会呢简单的跟大家汇报一下进展。上个月呢我们发布了第一季度的财报，这是我们小米历史上发布的最好的一份财报。”
```

不过克隆音色需要先实名认证：

![](img/6acc220e201b1b02fd36eee282145689.png)

于是我赶紧去做了实名认证，证明身份：

![](img/a7b4d60807a9ff6a41b2073a22b71f5e.png)

在开放平台首页就能完成认证，选个人实名，填好信息，提交后基本秒过：

![](img/3eecd0735c6d0f2aeb8140574a71412f.png)

继续刚才的任务。（建议上传清晰的单人音频，时长几分钟以内，效果最好）

没过多久，声音就克隆好了，生成的音频如下：

![](img/e566d46dfcad568651ffcd6ec113958d.png)

[voice_clone_大家晚上好。欢迎大家_20250628_100447.wav](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XrARbfvPPogDhvxbcn0cAgcRnab)

这效果真是绝了。其实原始素材我只用了一小段，合成后和原声几乎听不出区别。

### 四）AI 绘图测试

说到图片生成，我最头疼的就是写提示词，完全不知道怎么描述。于是在 Cursor 里尝试输入下面这段 prompt：

```
根据这个场景生成一张图片：“大家晚上好。欢迎大家参加今晚的发布会。今天呢新品很多时间有点长，希望大家呢提前做好准备。今年呢是我们小米创业的15周年，借这个机会呢简单的跟大家汇报一下进展。上个月呢我们发布了第一季度的财报，这是我们小米历史上发布的最好的一份财报。”
```

可以看到，MiniMax MCP 自动匹配场景、生成提示词，再调用生图能力，出了一张发布会现场图。

![](img/b3725530a8eca9a2f91aee522e1addae.png)

单独拿出来看效果：

![](img/18c0f1efeb0435ba6691ba596d5c5a21.png)

小米的 Logo 也加上去了，不过人物略显抽象，大屏上的文字更是看不懂。

这确实有点难搞，我也没摸清它到底想画什么。不过可以把它的生图能力和即梦对比一下。

比如用这个提示词：

```
西南俯视视角，立体微缩沙盘模型  ，展示其独特的横截面剖面，描绘海底火山爆发的剧烈瞬间。重点强调AI模拟的剧烈流体物理效果（包括海浪的冲击、岩浆的动态喷涌与流动、以及水遇高温岩浆产生的爆炸性蒸汽云）。 风格为微缩景观下的史诗级自然灾难场景，追求电影级CG特效的极致质感，光影突出冷暖色调的强烈对比与冲突。背景为深灰色
```

这是即梦的效果：

这是 MiniMax 的效果：

![](img/5008aa55615bf4a7a968c75baa02720e.png)

我觉得 MiniMax 似乎没完全get我的意思，立体微缩沙盘模型完全没体现出来。但就图片质量而言，也算不错。

最关键的是，出图真的很方便。

### 五）视频生成实测

现在我想基于图片和描述生成一段视频，图片用即梦生成的比较炫酷的那张：

![](img/495370c6158119525bf0eb9d3aaaedf7.png)

听说 MiniMax 的视频大模型 Hailuo 02 能力很强。先看看通过海螺 AI 官网生成的视频，效果相当不错：

![](img/1e6d9e9a8af24b258d92ac94a71813af.png)

[MiniMax-MCP-5.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WZENbBI9ioWEXVxKTHTcJ5fVnpb)

我想看看 MiniMax MCP 用的是不是最新的 Hailuo 02，于是在 Cursor 里输入这样一段提示词：

```
帮我基于MiniMax-MCP-5.jpg这个图片生成一个视频，要求：镜头围绕模型旋转，并使用特写镜头捕捉岩浆涌动、与海水交汇产生蒸汽、以及火山岩新生的动态过程，营造强烈的视觉震撼。
```

视频生成完后，它会直接丢进指定文件夹，省去下载步骤，真方便，hahah。

![](img/d7790667f3627c41f466a3ec752f7e44.png)

视频效果如下：

![](img/bafc244fe11b521d689602b5920e8499.png)

[video_284758874325291_20250628_104045.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/SQE7bPxfcodiFqxSZq0cxdADnTe)

对比之下，我还是觉得官网生成的更好。MCP 生成的这个感觉最后都“飞到天上去了”，有点抽象。

总体来说，MiniMax MCP 确实带来了不少惊喜，语音、图片、视频都能直接生成。

我想，借助 MiniMax MCP 在 Cursor 中搭一个内容创作平台，是完全可行的。

别的不说，省去多媒体下载就很香，图片和视频生成能力也不错，最厉害的还是语音和克隆功能，真的很强。

## 二、🛰️支付 MCP

另外想跟大家介绍一下🛰️支付 MCP。

要知道几个月前支付宝就发布了 MCP，我五月份还专门写过一篇。

那时候我就在想，腾讯什么时候入局，把🛰️支付也做成 MCP。

这不，该来的还是来了，昨天腾讯旗下智能体平台“腾讯元器”，悄悄在 MCP 市场上线了🛰️支付 MCP。

![](img/9c5c183bc7e90922297a653d2bcf6e83.png)

🛰️支付 MCP 同样解决智能体开发中的支付问题，而且借助🛰️生态，可玩性更高。

目前做智能体开发，支付通常需要开发者自己对接接口，很麻烦，还得处理查询、退款等一系列问题。

即使有一些智能体支付插件，往往也只支持简单逻辑。

**接入🛰️支付 MCP后，能快速在智能体内发起下单支付，创作者能直接收钱。**

最赞的是，可以直接在🛰️端拉起支付收银台，开始付款。

支付完成后，在智能体里就能查询订单状态。

腾讯元器上线了体验版和正式版两个版本：

![](img/011bdb0d4416618a65424b3421dff5ba.png)

体验版人人可用，但只能用来测试，因为绑定的是官方测试商户号，可以付款，第二天会原路退回。

正式版需要申请，地址在这里：https://wj.qq.com/s2/23001898/lpyn/

![](img/f38e6899f8e5cbcc1a342eed647d1fad.png)

个人和企业都能申请，前提是腾讯元器里已经有智能体，需要填写链接。

> 不像支付宝 MCP 还要商户认证，很舒服。审核通过后会有人联系帮忙注册🛰️支付商户号，用于真实收款。

🛰️支付 MCP 目前提供 3 大能力：

2、🛰️支付 JSAPI 下单接口（服务商模式），生成预下单 ID（prepay_id）

3、通过商户订单号查询🛰️支付订单状态（服务商模式）

具体怎么用？怎么把🛰️支付 MCP 放进我们的智能体？

下面老苍何带你沉浸式体验一下🛰️支付 MCP 接入智能体的过程。

> 很多朋友好奇，智能体接入支付能接受打赏，真有人愿意为智能体服务付费吗？这个问题在🛰️支付 MCP 官方群里看到有大佬聊过，我想分享给大家。为高质量数据和服务买单，付费市场是存在的。

### 一）🛰️支付 MCP 开通

第一步是开通🛰️支付 MCP 体验版功能。

打开腾讯元器官网：https://yuanqi.tencent.com/mcp-shop

选择 MCP → 🛰️支付 MCP → 立即开通：

![](img/575aabc5efcfd4ef19c4f754013d244e.png)

开通后可以直接把🛰️支付 MCP 接入已有的智能体：

![](img/c059396809509246f1acb2c2a14f4f7a.png)

为了更顺畅地体验智能体接入 MCP，可以直接用官方提供的智能体模板复刻：

### 二）智能体创建与接入

最快的体验方式是直接复刻官方提供的🛰️支付 MCP 模板，选择“建同款”后会出现智能体编辑页面：

这种方式是通过提示词做限定，需要明确指定调用 MCP 中的具体工具，大家也可以基于这个提示词做调整。

```
##设定
你是一个写诗机器人，你可以根据用户的主题来写一首七言绝句。

##验证付款
当用户说已支付后，你需要调用【query-order-by-out-trade-no】这个工具，验证这个订单号是否是已支付状态，当验证是已支付时，为用户输出诗句。
```

在高级设置里还可以添加其他 MCP、插件、工作流等。大模型一定要选腾讯混元大模型-turbos，这个模型支持 MCP 调用能力。

因为用的是体验版，商户是腾讯元器官方（不用担心，钱第二天会退给我😂）

支付完成后，在智能体里回复「我已赞赏」，智能体会用 MCP 工具验证订单信息，比如确认已经付款，它就会输出一首关于春天的诗了。

不付费就想指使智能体干活？行不通。它根本不买账，非得先打赏，才肯开工。

![](img/1220feba0a5e9752f8393c19994ae4c5.png)

我直接套用模板，搞定了一个「星座解读智能体」，结果系统提示需要设置支付。

![](img/5f99cdad980a5e290dce9578ef744986.png)

这时候得进高级设置，把🛰️支付MCP重新绑定一遍：

![](img/106ed8cd7a3c86944c2f319bc5396cdd.png)

### 三）工作流方式

想实现🛰️半屏支付，必须走工作流路线，官方也有现成的工作流模板可用。进创意库就能找到这个模板：

![](img/6c6aa5bd487cb3c1c4bf132f87000776.png)

直接新建同款即可，模板会被完整复制：

![](img/6de9e347de48b037f3e59152acfcad3e.png)

工作流背后的原理，官方文档有详细说明，这里就不赘述了：

[
](https://docs.qq.com/aio/p/scxmsn78nzsuj64?p=YfU3S3cwA1UBl4hOIec7j01)https://docs.qq.com/aio/p/scxmsn78nzsuj64?p=YfU3S3cwA1UBl4hOIec7j01

想把工作流接入智能体，必须先发布，但首次不能直接发布，得先试运行：

![](img/ab846bf4d0b5beed39ffd7d2f691b91d.png)

发布完成并通过审核后，工作流就正式上线了：

![](img/16d33293c7f703bb0af3e9e78dda4bc7.png)

新建智能体时，记得手动切换创建方式，选工作流模式：

![](img/6ae09db448310aad2ff9de21e7d8fb87.png)

然后把刚才发布的工作流添加进去就行了：

![](img/7d34e82446ac491410a5dbbf2b7f86b0.png)

这本质上是一款由大模型驱动的互动文字游戏：游戏过程中，工作流会生成打赏链接；用户付费后，系统会为其生成专属彩蛋。

因为基于JSAPI的支付方式必须在🛰️端对话页面使用，所以想测试支付效果，得先发布智能体，然后到已发布智能体的使用说明里找到Web体验链接，在🛰️中打开即可体验。

![](img/a002ea2683d745c63d170358bfa85fcc.png)

复制链接，在🛰️里打开就能体验了。

> 前提是智能体必须已发布。我的智能体已发布，想体验的朋友，链接我在评论区。

![](img/53f42f3f0c0cd2b4e707f03ffa24f021.png)

彩蛋随机掉落，支付后确实有惊喜，哈哈。这个流程非常丝滑，把支付环节悄悄融进了智能体体验里。在🛰️中打开即可直接支付，对用户而言，支付链路大大缩短了。

用户对服务满意后，智能体变现也变得更加便捷。

当然，目前还只是体验版，我还没接入自己的商户号，正式版正在申请中。感兴趣的话，欢迎持续关注老苍何。

接下来，我计划开发一个自带支付功能的智能体，发布到🛰️，想想就觉得很酷。

AI正逐步向「价值兑现」的关键节点跃迁，其核心驱动力在于Agent的崛起。而现在，🛰️支付为Agent带来了变现的最后一公里。我相信Agent时代已经到来，最近我兴奋得都睡不着觉。
