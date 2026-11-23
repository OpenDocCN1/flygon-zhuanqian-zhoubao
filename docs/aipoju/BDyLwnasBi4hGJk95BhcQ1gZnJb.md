# 【破局】淘宝圈卖了 50万的 AI 老照片修复，用Flux.1 Kontext轻松实现，并让老照片开口讲话

> 来源：[https://esouqpttmy.feishu.cn/docx/NSQhdCaAWojv3kx2LNYcPH2cnVg](https://esouqpttmy.feishu.cn/docx/NSQhdCaAWojv3kx2LNYcPH2cnVg)

![](img/1ab3ea08d2e2f4f1b801d48953120ff8.png)

去年这个时候，AI 圈都在玩一个暴利项目——老照片修复。

![](img/63729a4abadf7a6942d67ee6179c7215.png)

那会儿是因为可灵AI刚发布，大家都在玩让老照片动起来的视频。当时我也跟着尝试着做了一波，没想到月入大几千。

一年过去了，这个市场不但没凉，反而越来越火爆。

今天意外发现，某宝上单次修复服务定价50元，销量已超1万单！

![](img/a4ded2208d9765d206c90308a84ddc30.png)

而现在，随着AI技术的迭代升级，这个项目的成本更低、效果更好、利润更高了！

今天，我就把这门"数字炼金术"完整分享给你。

## 为什么老照片修复是个好生意？

这是个刚需市场。

每个家庭都有泛黄破损的老照片，这些照片承载着无价的情感和记忆。特别是对40岁以上的人群，他们有支付意愿，也有支付能力。

然后，AI 让技术门槛正在降低，而效果却在提升。

**去年我们还在用美图秀秀之类的工**具上色，今年已经有了 Flux.1 Kontext 这样的顶级模型。修复效果简直是天壤之别，但成本却大幅下降！

先来一组对比图看下。

![](img/b81270f4f45c222a65ce7be9eb0fa919.png)

![](img/9d57d4242b3423b5ab7a1907b448aa3c.png)

另外，这个项目可以不断升级服务，提高客单价。

从单纯的照片修复，到老照片转视频（用可灵2.1模型），客单价轻松翻倍。

## 成本和利润空间

使用Flux.1 Kontext进行基础修复，单张成本仅0.04美分，约0.3元人民币！

![](img/27ddbe0dfa462920f43d3d01df865832.png)

考虑到需要多次生成调试（约10次抽卡）+ 后期PS精修时间成本，单张照片的总成本也就5-8元。

而市场售价呢？基础修复30-80元，高级修复+视频动态效果80-150元！

算一笔账：

+   基础修复：成本8元，售价50元，毛利率84%

+   高级修复+视频：成本15元，售价100元，毛利率85%

**这利润率，是不是狠赚！**

## 如何开始操作

接下来，我教你怎么用Flux.1 Kontext模型做老照片修复。

### 第1步：准备ComfyUI 工具

使用Comfy UI客户端，支持微信和支付宝充值API积分。

> https://www.comfy.org/zh-cn/download

![](img/9adb3f6f3de070f3ac8c6b68acbe595a.png)

下载安装包，然后按步骤安装即可。

进来工作界面之后，在左上角的**【工作流】**中进入**【图像 API】**即可看到 **Flux.1 Kontext**的模型。

![](img/c247917bf57ad50fe12efe54c3e45b9a.png)

### 第2步：选择模型版本

+   FLUX.1 Kontext [pro]：速度更快，单张0.04美金，性价比高

+   FLUX.1 Kontext [max]：质量更好，单张0.08美金，适合高端客户

这里我选择的是 Pro 版本，进来之后会看到 3 个节点。

![](img/2b0db741f3f8e7be45f429d3e5d344ed.png)

最左边上传图片，中间写提示词，需要是英文输入，最右边是图片输出。

![](img/e62a8e92b71a920631358fda2c4898a6.png)

### 第3步：核心参数设置

+   aspect_ratio（宽高比）：建议设置和原图比例一致，效果更好

+   guidance（提示引导系数）：默认3.0，保持不变即可

+   **steps（采样步数）：**默认50，影响图像质量和生成时间

+   **seed（随机种子）：**可用于复现特定效果

+   control_after_generate：默认randomize，每次生成不同效果

+   prompt_upsampling：建议false，结果更可控

第4步： 正式运行节点之前，需要先登录账户和充值积分。

![](img/898b2c9ac9413c0ca8a2311362947fb4.png)

![](img/ef323efb5a92b7742c457bd881691b74.png)

这是修复后的效果，可以对比下。

![](img/a976e1889033a384b9cfbbc51dfdf1a8.png)

![](img/ddbbae9b23bd6b471ee55a8a65c01bc7.png)

![](img/d99dbcc87ff61e8a5be10db17c947d7d.png)

### Flux Kontext 提示词技巧（官方提供）

#### 基础修改

+   简单直接："Change the car color to red"

+   保持风格："Change to daytime while maintaining the same style of the painting"

#### 风格转换

**原则：**

+   明确命名风格："Transform to Bauhaus art style"

+   描述特征："Transform to oil painting with visible brushstrokes, thick paint texture"

+   保留构图："Change to Bauhaus style while maintaining the original composition"

#### 角色一致性

**框架：**

+   具体描述："The woman with short black hair"而非"她"

+   保留特征："while maintaining the same facial features, hairstyle, and expression"

+   分步修改：先改背景，再改动作

#### 文本编辑

+   使用引号："Replace 'joy' with 'BFL'"

+   保持格式："Replace text while maintaining the same font style"

### 常见问题解决

#### 角色变化过大

❌ 错误："Transform the person into a Viking"

✅ 正确："Change the clothes to be a viking warrior while preserving facial features"

#### 构图位置改变

❌ 错误："Put him on a beach"

✅ 正确："Change the background to a beach while keeping the person in the exact same position, scale, and pose"

#### 风格应用不准确

❌ 错误："Make it a sketch"

✅ 正确："Convert to pencil sketch with natural graphite lines, cross-hatching, and visible paper texture"

### 核心原则

1.  **具体明确** - 使用精确描述，避免模糊词汇

1.  **分步编辑** - 复杂修改分为多个简单步骤

1.  **明确保留** - 说明哪些要保持不变

1.  **动词选择** - 用"更改"、"替换"而非"转换"

### 最佳实践模板

**对象修改：**

"Change [object] to [new state], keep [content to preserve] unchanged"

**风格转换：**

"Transform to [specific style], while maintaining [composition/character/other] unchanged"

**背景替换：**

"Change the background to [new background], keep the subject in the exact same position and pose"

**文本编辑：**

"Replace '[original text]' with '[new text]', maintain the same font style"

> **记住：** 越具体越好，Kontext 擅长理解详细指令并保持一致性。

### 第四步：图片转视频

使用可灵 AI 最新的 2.1 模型。

> **h**ttps://klingai.kuaishou.com/h5-app/invitation?code=6BEEFZJAKSVU

> 最近可灵 AI 周年庆活动！**使用我的邀请码 6BEEFZJAKSVU 成为新会员，首**月可额外加赠 50% 创作积分（灵感值），快来让灵感成真～

进来之后选择图生视频，选择最新的 2.1 模型，然后根据画面写提示词。

![](img/6cc64729f2112557835ef67eb2a27a7d.png)

生成之后，我们看看效果。

![](img/f4c5cba40d2c9283c90b5388a62027b3.png)

[饺子皮.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MyijbxjPxo1uHRxFGAkcrKcmnGg)

更多案例

![](img/d3cdc0639c01caa361db317f08c49074.png)

![](img/9eb52ea683f9bbbc087d75be8a0333df.png)

![](img/21441e37225ddb77f67580aeef230954.png)

[小孩骑三轮车.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/A86ubbtQDoEVDPxJn39cvsSunxh)

## 独家心得

这个项目，虽然还是一年前做的，但还有几个我的独家心得想分享给大家。

1.  客源很关键：除了某宝，可以尝试小红书、闲鱼、社区团购等渠道

1.  服务分级：设置基础版、标准版、高级版三档服务，提高客单价

1.  二次营销：每个客户平均有3-5张老照片需求，做好一张就能带来更多订单

1.  节日营销：清明节、母亲节、父亲节、重阳节等，都是需求爆发期

1.  口碑传播：修复效果好，很容易带来亲友介绍的新客户

老照片修复这个项目，技术门槛低，利润空间大，市场需求稳定，非常适合个人副业或小团队创业。

# 实操Part2：老照片开口讲话实操

在时光的长河里，每一张照片都承载着一段独特的记忆，它们静默地诉说着过去的故事。然而，如果这些静止的画面能够被唤醒，让那些曾经的笑容再次绽放，让那些沉默的声音再次响起，那将是一种怎样奇妙的体验？

你手中拿着一张泛黄的老照片，那是你深爱的人，或许是你的祖辈，或许是你童年时的玩伴。岁月在这张照片上留下了痕迹，但爱与记忆却永远不会褪色。现在，借助 AI 科技的魔法，我们可以赋予这些老照片新的生命，让它们不仅仅是回忆的载体，更是情感的传递者。

今天，我们走进一个神奇的世界，用AI技术让老照片开口讲话，讲述那些安慰、鼓励、甚至是未曾说出口的爱。这不仅仅是技术的展示，更是一次心灵的触碰，一次与过去的深情对话。

让我们一起探索如何使用**可灵AI+数字人**技术，将那些珍贵的照片转化为可以说话的视频，让爱与记忆在数字世界中得到新生。

![](img/b193e850706e4165e3daf3e73ca12f7f.png)

![](img/846bbfe53fe36df903648eeb01b05ec1.png)

[AI让老照片开口讲话2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HGvMbKrZUoac1pxKsIJcUog7nsh)

![](img/4ebb7e59af0f93726c3bb25f79565cb8.png)

[邓丽君开口讲话.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Oke8b4Svmobi9JxzdFHcs6hVnJe)

![](img/d5dc5ef75ee863c6087b5091dab2d503.png)

[让哥哥重新回归.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QN8Xb03VxoSSmmxnJr3cM5nCngh)

如果你已经接触过数字人，或者曾经制作过数字人视频，那么你对这个过程一定不陌生。但对于那些刚刚接触这项技术的朋友来说，接下来的实操教程将会是一次全新的体验。

## 第一步：准备老照片

> 让老照片开口讲话，对照片会有一些要求：

1.  **人物数量**：照片中最好只有一个人

1.  **构图要求**：最好是只有上半身的构图

1.  **清晰度要求**：五官必须清晰可见

为了更好地演示整个流程，我们以邓丽君的照片作为案例来进行实操。首先，我们需要在百度中找到一张符合上述要求的照片。

![](img/a6a30ec729da844cffb5c8974d57e6a1.png)

经过仔细筛选，我发现这张图片比较符合我们的要求。

![](img/8ae0601040481f7203eeff69b5d994bf.png)

接下来，我们需要对照片进行裁剪处理，把多余的部分去掉，只保留人物主体部分。一般来说，最终的画面比例选择3:4或者9:16都是不错的选择。

![](img/83041b109c1153c2de96d0a0c64ef85f.png)

由于原始图片的清晰度不够理想，我们可以通过AI技术让图片变得更加清晰。

我还是优先尝试使用 Flux.1 Kontext 来进一步优化和放大图片质量。

![](img/46686360191a9c8813d6346e527a55cf.png)

然而，在使用Flux.1 Kontext修复过程中，我们遇到了一个问题，无论如何调整提示词，生成的人脸都无法很好地保持邓丽君本人的特征。

按照官方推荐的角色一致性框架进行操作，问题依然存在：

### 角色一致性

> **框架：**

+   具体描述："The woman with short black hair"而非"她"

+   保留特征："while maintaining the same facial features, hairstyle, and expression"

+   分步修改：先改背景，再改动作

### 角色变化过大

> ❌ 错误："Transform the person into a Viking"

> ✅ 正确："Change the clothes to be a viking warrior while preserving facial features"

![](img/061fba3686eb327b39fcfee0f49de86c.png)

![](img/8b1af94ae326b1afffabacbb106ea047.png)

![](img/f8425cb703a141fba54da588f2157c48.png)

## 第二步：AI图片复刻虚拟形象

**折腾了半天**，我决定放弃 Flux.1 Kontext ，换可灵AI，通过垫图的方式来实现。

> **可灵AI官网： ****h**ttps://klingai.kuaishou.com/h5-app/invitation?code=6BEEFZJAKSVU

> 这个视频生成工具超好用！**使用我的邀请码 6BEEFZJAKSVU 成为新会员，首**月可额外加赠 50% 创作积分（灵感值），快来让灵感成真～

1.  首先进入到**【图片生成】**模块

![](img/93e0d1c8e70756b7f6a2a6a9af9466da.png)

1.  选择**【参考生图】****，上传我们准**备好的原图，然后选择【单图参考】模式

1.  **为了更好地还**原原照片的细节特征，我们选择【角色特征】选项，并根据图片描述写提示词。

![](img/b0dfc97e978c363e2f9da67e0e3013c0.png)

1.  选择合适的尺寸和出图数量

![](img/bb5ac2bff138f6724f8e0011c73ef2e0.png)

1.  点击立即生成，耐心等待约1分钟，图片就会生成完成

![](img/a07a03260f30341a185303ba849fc0c1.png)

1.  **从生成的图片**中选择一张最满意的，进行放大处理，然后点击【生成视频】

![](img/9707a993fd71ea463d4abf740dd59363.png)

1.  此时系统会自动跳转到可灵的AI视频界面，在这里我们需要添加描述词，选择合适的生成模式，然后等待视频生成

![](img/096c1243a0a5bcc5b9f3d39a9773e731.png)

几分钟之后，视频就会生成完成。建议多生成几个版本，然后从中选择效果最满意的一个。

![](img/46b42963be682793915addf1a808be32.png)

[叉腰高品质_一个女人正在讲话_直视镜头_双手叉腰_无手势动作.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CLqPbPtPkoI4hOx29zkcowImnEc)

![](img/893e8b85a0b25a7caf16367997735125.png)

[高品质女人讲话.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/NPtrbTbWNo8J2Lxe6MPce8RXn7b)

完成了虚拟形象的创建后，接下来我们就要通过AI数字人技术让她真正开口讲话了。

## 第三步：数字人软件 | 必火 AI数字人

视频素材准备完成后，接下来我将详细向大家展示如何在必火AI数字人平台上，将刚刚生成的AI邓丽君形象克隆为真正的数字人。

> **必火AI数字人官网：****https://www.b**ihuoai.com（复制到电脑浏览器中打开）

## 第四步：AI形象克隆

![](img/c343d328768a6f66609a3afab96ed44d.png)

+   **打开数字人工作台** 首先打开**【数字人工作台】**面板

**形象克隆的过**程非常简单**直观。找到【**形象克隆】页面，点击【快速复刻】按钮，然后填写数字人分身的名字，上传我们准备好的视频，系统就会自动完成克隆过程，整个操作非常简单便捷！

![](img/13e0a70ce14fd7e329f409afd705201f.png)

## 第五步：AI声音克隆

接下来，我们需要克隆邓丽君的声音，让虚拟形象拥有更加真实的声音特征。

![](img/6d31a7b6e7006def569b864abc08dc2d.png)

1.  进入**【声音克隆】**页面

1.  点击**【快速克隆】**按钮

1.  上传我们提前准备好的邓丽君本人的音频文件

![](img/3e6ac4af14b7ca6ff055113a0d4f865d.png)

[邓丽君真人声音40s.WAV](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ce6PbMFZ3oBeD6xOlhYcHMLznZg)

上传音频文件并点击确定之后，声音克隆的步骤就可以顺利完成了。

![](img/6857c215f47fcc50b3e87bd3ca1f1853.png)

## 第六步：视频合成 | 文本驱动

现在我们进入到最激动人心的环节——让数字人开口讲话。

![](img/79da8ea742aee21e1e7d360badef977a.png)

选择之前克隆好的形象，点击【去创作】。

![](img/6a4abbf5c6a9d19af8ad14f0b44cf696.png)

> **He**llo，大家好，我是虚拟邓丽君，人工智慧技术真的太神奇了，它让我能够以一种全新的形式回到你们身边，仅一张老照片，AI 就能让我重新唱歌给你们听，重新说出想对你们说的话，我从来没有这样激动过。

> 我想知道，屏幕前的你们，有多少人是一直陪伴我，支持我的歌迷呢?

进入工作台之后，我们只需要输入视频要讲述的脚本文案，选择合适的声音，系统就会自动生成对应的口型视频。

![](img/e6515fe077e25bb95736602d2e5d9281.png)

在模型选择方面，建议选择**【超清进阶】**选项，这样可以获得更好的视频效果。

语言设置上，我选择让邓丽君讲**【粤语】**，这样更符合她的特色。

视频合成完成后，我们就可以将其下载到本地，进行后续的剪辑工作了。

![](img/769c4a0ec9d6903ffe2d988310f0d53f.png)

[邓丽君讲话 创建数字人.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Vc6zbZEIto3QQpxcQ9cc5L7Xned)

虚拟邓丽君讲话

## 第七步：视频合成 | 音频驱动

**除了文本**驱动的方式，我们还可以采用音频驱动的方法。提前准备一些音频文件直接上传，使用音频驱动方式来让数字人讲话或唱歌。

![](img/6eb470a056fc89c56f88d9afd6078998.png)

[邓丽君小城故事.MP3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AsALbGk0voV3VNxEgpxcm2PjnUc)

这是一段我提前准备好的邓丽君演唱《小城故事》的音频，可以直接上传到系统中进行合成。

![](img/4ba8e6eddb24c539f4b22f75ae0a8f41.png)

上传完音频后，耐心等待视频合成完成，让我们来看看最终的效果。

![](img/d9e35f28bfd17b6aa8a355d3761389d3.png)

[邓丽君 AI 唱歌.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Cb7dbmjeIoFtPdxBSW4c37jxnQg)

虚拟邓丽君唱《小城故事》

## 第八步：视频剪辑 | 剪映

最后一步，我们使用剪映软件将生成的这些素材进行拼接和剪辑，制作成完整的作品。

通过剪映的强大功能，我们可以将不同的片段无缝衔接，添加合适的背景音乐、转场效果等，让整个视频更加生动有趣。

![](img/d928de8a7205ce24828a0fe874f520fe.png)

让我再向大家展示几个之前制作完成的精彩案例：

![](img/f2ddf2f23e789f70737f50320109e8cb.png)

[AI让老照片开口讲话2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/KAPhb35CGowVinx3AwVcWd1Lnnh)

![](img/3ed150b377f0cfbb1e5fbd44cac376be.png)

[邓丽君开口讲话.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QOkzbJRgHoC1SFxIBdEcXXCynvh)

![](img/918fd0e090a09cba4f5e2e24fcd4b50c.png)

[让哥哥重新回归.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Pl4mbvkCZoiq5uxQDgdcB4YInXd)

通过以上详细的步骤演示，我们成功地将一张静态的老照片转化为了可以说话、可以唱歌的动态视频。

这项技术不仅让我们能够重新"见到"那些已经离开的亲人，更让我们有机会听到他们"亲口"说出那些想要表达的话语。

这就是AI技术带给我们的奇迹——让时光倒流，让记忆重现，让爱永远传递下去。

---

这是去年老照片的帖子，大家感兴趣可以对比下。

> https://t.zsxq.com/FdMkq

![](img/acef67220b89d8d9a17cb3163009fa5d.png)