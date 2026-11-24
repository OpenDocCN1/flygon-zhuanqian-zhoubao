# 淘宝卖了50万！AI老照片修复暴利揭秘：Flux.1 Kontext+可灵AI，旧照片开口说话实操

> 来源：[https://esouqpttmy.feishu.cn/docx/NSQhdCaAWojv3kx2LNYcPH2cnVg](https://esouqpttmy.feishu.cn/docx/NSQhdCaAWojv3kx2LNYcPH2cnVg)

![](img/1ab3ea08d2e2f4f1b801d48953120ff8.png)

去年同期，AI圈里正火一个暴利生意——老照片修复。

![](img/63729a4abadf7a6942d67ee6179c7215.png)

起因是可灵AI刚上线，大家都在尝试让老照片在视频里“动”起来。我也跟着试了一波，没想到月入好几千。一年过去了，这个市场不仅没降温，反而越来越火爆。

![](img/a4ded2208d9765d206c90308a84ddc30.png)

今天偶然发现，某宝上单次修复服务标价50元，销量已经超过1万单！

而现在，随着AI技术不断迭代升级，这个项目的成本更低、修复效果更好、利润空间更大！

今天，我就把这门“数字炼金术”的完整玩法分享给你。

## 为什么说修复老照片是个好生意？

这是一个典型的刚需市场。

几乎每个家庭都珍藏着泛黄或破损的老照片，它们承载着无法估量的情感与记忆。尤其是40岁以上人群，既有付款意愿，也有消费能力。

与此同时，AI大幅降低了技术门槛，修复质量却在不断提升。

去年我们还在用美图秀秀这类工具给旧照片上色，今年已经有了Flux.1 Kontext这样的顶级模型。修复效果与过去相比天壤之别，成本反而大幅下降！

先来看一组前后对比图。

![](img/b81270f4f45c222a65ce7be9eb0fa919.png)

![](img/9d57d4242b3423b5ab7a1907b448aa3c.png)

此外，这个项目还可以不断升级服务，拉高客单价。

从单纯的照片修复，到老照片转成视频（采用可灵2.1模型），客单价很容易翻倍。

## 成本与利润空间大揭秘

用Flux.1 Kontext做基础修复，单张图片成本仅0.04美元，折合人民币约0.3元！

![](img/27ddbe0dfa462920f43d3d01df865832.png)

若算上多次生成调试（大约10次抽卡）以及后期PS精修的时间成本，单张照片的总成本也就5-8元。

而市场售价呢？基础修复30-80元，高级修复配视频动态效果80-150元！

算笔账：

+ 基础修复：成本8元，售价50元，毛利率84%

+ 高级修复+视频：成本15元，售价100元，毛利率85%

**这个利润率，是不是非常诱人！**

## 如何开始操作

接下来，我亲自示范如何用Flux.1 Kontext模型完成老照片修复。

### 第一步：准备ComfyUI工具

使用Comfy UI客户端，支持通过微信和支付宝充值API积分。

> https://www.comfy.org/zh-cn/download

![](img/9adb3f6f3de070f3ac8c6b68acbe595a.png)

下载安装包，按步骤安装即可。

进入工作界面之后，在左上角的**【工作流】**中进入**【图像 API】**，就能找到 **Flux.1 Kontext** 模型。

![](img/c247917bf57ad50fe12efe54c3e45b9a.png)

### 第二步：选择模型版本

+ FLUX.1 Kontext [pro]：速度更快，单张0.04美元，性价比高

+ FLUX.1 Kontext [max]：质量更好，单张0.08美元，适合高端客户

这里我选择的是 Pro 版本，进入之后会看到 3 个节点。

![](img/2b0db741f3f8e7be45f429d3e5d344ed.png)

最左边上传图片，中间写提示词，需要是英文输入，最右边是图片输出。

![](img/e62a8e92b71a920631358fda2c4898a6.png)

### 第三步：核心参数设置

+ aspect_ratio（宽高比）：建议设置和原图比例一致，效果更好

+ guidance（提示引导系数）：默认3.0，保持不变即可

+ **steps（采样步数）：**默认50，影响图像质量和生成时间

+ **seed（随机种子）：**可用于复现特定效果

+ control_after_generate：默认randomize，每次生成不同效果

+ prompt_upsampling：建议false，结果更可控

跑节点之前，需要先登录账户和充值积分。

![](img/898b2c9ac9413c0ca8a2311362947fb4.png)

![](img/ef323efb5a92b7742c457bd881691b74.png)

这是修复后的效果，可以对比下。

![](img/a976e1889033a384b9cfbbc51dfdf1a8.png)

![](img/ddbbae9b23bd6b471ee55a8a65c01bc7.png)

![](img/d99dbcc87ff61e8a5be10db17c947d7d.png)

### Flux Kontext 提示词技巧（官方提供）

基础修改：

+ 简单直接："Change the car color to red"

+ 保持风格："Change to daytime while maintaining the same style of the painting"

风格转换

**原则：**

+ 明确命名风格："Transform to Bauhaus art style"

+ 描述特征："Transform to oil painting with visible brushstrokes, thick paint texture"

+ 保留构图："Change to Bauhaus style while maintaining the original composition"

角色一致性

**框架：**

+ 具体描述："The woman with short black hair"而非"她"

+ 保留特征："while maintaining the same facial features, hairstyle, and expression"

+ 分步修改：先改背景，再改动作

文本编辑

+ 使用引号："Replace 'joy' with 'BFL'"

+ 保持格式："Replace text while maintaining the same font style"

常见问题解决

**人物变形过大**

❌ 错误："Transform the person into a Viking"

✅ 正确："Change the clothes to be a viking warrior while preserving facial features"

**构图位置移动**

❌ 错误："Put him on a beach"

✅ 正确："Change the background to a beach while keeping the person in the exact same position, scale, and pose"

**风格套用不准**

❌ 错误："Make it a sketch"

✅ 正确："Convert to pencil sketch with natural graphite lines, cross-hatching, and visible paper texture"

核心原则

1.  **具体明确** - 使用精确描述，避免模糊词汇

2.  **分步编辑** - 复杂修改分为多个简单步骤

3.  **明确保留** - 说明哪些要保持不变

4.  **动词选择** - 用"更改"、"替换"而非"转换"

最佳实践模板

**对象修改：**

"Change [object] to [new state], keep [content to preserve] unchanged"

**风格转换：**

"Transform to [specific style], while maintaining [composition/character/other] unchanged"

**背景替换：**

"Change the background to [new background], keep the subject in the exact same position and pose"

**文本编辑：**

"Replace '[original text]' with '[new text]', maintain the same font style"

> **小贴士：** 指令越详细，Kontext 越能准确理解并保持画面一致性。

### 第四步：图片转视频

使用可灵 AI 最新的 2.1 模型。

> **h**ttps://klingai.kuaishou.com/h5-app/invitation?code=6BEEFZJAKSVU

> 可灵AI周年庆活动进行中！**使用我的邀请码 6BEEFZJAKSVU 成为新会员，首月可额外加赠 50% 创作积分（灵感值），快来让灵感成真～**

进入之后选择图生视频，选择最新的 2.1 模型，然后根据画面写提示词。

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

这个项目，虽然是一年前就开始做的，但还有几个我的独家心得想分享给大家。

1.  渠道很关键：除了某宝，可以尝试小红书、闲鱼、社区团购等渠道

2.  服务分级：设置基础版、标准版、高级版三档服务，提高客单价

3.  二次营销：每个客户平均有3-5张老照片需求，做好一张就能带来更多订单

4.  节日营销：清明节、母亲节、父亲节、重阳节等，都是需求爆发期

5.  口碑传播：修复效果好，很容易带来亲友介绍的新客户

老照片修复这个项目，技术门槛低，利润空间大，市场需求稳定，非常适合个人副业或小团队创业。

# 第二部分：让老照片“开口说话”完整实操

在时光长河里，每一张照片都承载着一段独特记忆，静静诉说着过往故事。如果这些静止画面能被唤醒，让曾经的笑容再次绽放，让沉默的声音重新响起，会是怎样奇妙体验？

你手里拿着一张泛黄老照片，可能是深爱的人、祖辈，也可能是童年玩伴。岁月在照片上留下痕迹，但爱与记忆永不褪色。现在，借助AI科技魔法，我们可以赋予老照片新生命，让它们不仅是回忆载体，更是情感传递者。

今天，我们走进神奇世界，用AI技术让老照片开口讲话，讲述安慰、鼓励、甚至未曾说出口的爱。这不仅是技术展示，更是心灵触碰，与过去深情对话。

让我们一起探索如何使用**可灵AI+数字人**技术，将珍贵照片转化为可以说话的视频，让爱与记忆在数字世界重生。

![](img/b193e850706e4165e3daf3e73ca12f7f.png)

![](img/846bbfe53fe36df903648eeb01b05ec1.png)

[AI让老照片开口讲话2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HGvMbKrZUoac1pxKsIJcUog7nsh)

![](img/4ebb7e59af0f93726c3bb25f79565cb8.png)

[邓丽君开口讲话.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Oke8b4Svmobi9JxzdFHcs6hVnJe)

![](img/d5dc5ef75ee863c6087b5091dab2d503.png)

[让哥哥重新回归.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QN8Xb03VxoSSmmxnJr3cM5nCngh)

如果你已经接触过数字人，或曾制作过数字人视频，这个过程不会陌生。但对刚接触这项技术的朋友，接下来的实操教程将是全新体验。

## 第一步：准备老照片

> 让老照片开口讲话，对照片有要求：

1.  **人物数量**：照片中最好只有一个人

2.  **构图要求**：最好是只有上半身构图

3.  **清晰度要求**：五官必须清晰可见

为演示全流程，我们以邓丽君照片为例实操。首先，在百度找一张符合要求的照片。

![](img/a6a30ec729da844cffb5c8974d57e6a1.png)

筛选后，发现这张图片比较符合要求。

![](img/8ae0601040481f7203eeff69b5d994bf.png)

接下来，裁剪照片，去掉多余部分，只保留人物主体。通常最终画面比例选3:4或9:16不错。

![](img/83041b109c1153c2de96d0a0c64ef85f.png)

因原始图片清晰度不够理想，可用AI技术让图片更清晰。

我优先尝试用Flux.1 Kontext优化和放大图片质量。

![](img/46686360191a9c8813d6346e527a55cf.png)

然而，用Flux.1 Kontext修复时遇到问题：无论怎么调提示词，生成的人脸都无法很好保留邓丽君特征。

按官方推荐的角色一致性框架操作，问题依然存在：

### 角色一致性

> **框架：**

+   具体描述："The woman with short black hair"而非"她"

+   保留特征："while maintaining the same facial features, hairstyle, and expression"

+   分步修改：先改背景，再改动作

### 人物变化过大

> ❌ 错误："Transform the person into a Viking"

> ✅ 正确："Change the clothes to be a viking warrior while preserving facial features"

![](img/061fba3686eb327b39fcfee0f49de86c.png)

![](img/8b1af94ae326b1afffabacbb106ea047.png)

![](img/f8425cb703a141fba54da588f2157c48.png)

## 第二步：AI图片复刻虚拟形象

**反复尝试后**，我决定放弃 Flux.1 Kontext ，换可灵AI，通过垫图方式实现。

> **可灵AI官网： ****h**ttps://klingai.kuaishou.com/h5-app/invitation?code=6BEEFZJAKSVU**

> 这个视频生成工具超好用！**使用我的邀请码 6BEEFZJAKSVU 成为新会员，首月可额外加赠 50% 创作积分（灵感值），快来让灵感成真～**

1.  首先进入到**【图片生成】**模块

![](img/93e0d1c8e70756b7f6a2a6a9af9466da.png)

1.  选择**【参考生图】****，上传准备好的原图，然后选择【单图参考】模式

1.  为了更好地还原原照片细节特征，选择【角色特征】选项，并根据图片描述写提示词。

![](img/b0dfc97e978c363e2f9da67e0e3013c0.png)

1.  选择合适的尺寸和出图数量

![](img/bb5ac2bff138f6724f8e0011c73ef2e0.png)

1.  点击立即生成，耐心等待约1分钟，图片就会生成完成

![](img/a07a03260f30341a185303ba849fc0c1.png)

1.  从生成的图片中选择一张最满意的，进行放大处理，然后点击【生成视频】

![](img/9707a993fd71ea463d4abf740dd59363.png)

1.  此时系统会自动跳转到可灵的AI视频界面，在这里我们需要添加描述词，选择合适的生成模式，然后等待视频生成

![](img/096c1243a0a5bcc5b9f3d39a9773e731.png)

几分钟之后，视频就会生成完成。建议多生成几个版本，然后从中选择效果最满意的一个。

![](img/46b42963be682793915addf1a808be32.png)

[女士讲话素材.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CLqPbPtPkoI4hOx29zkcowImnEc)

![](img/893e8b85a0b25a7caf16367997735125.png)

[女士讲话视频.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/NPtrbTbWNo8J2Lxe6MPce8RXn7b)

虚拟形象已经搭建完毕，接下来就要利用人工智能技术让她真正开口说话。

## 第三步：创作工具 | 必火 AI 平台

素材都准备好之后，我会详细展示在必火AI平台，如何把刚生成的AI分身变成真实可用的虚拟形象。

> 平台入口：https://www.b**ihuoai.com（请在电脑浏览器里打开）

## 第四步：外貌复制

![](img/c343d328768a6f66609a3afab96ed44d.png)

首先进入【创作后台】界面。

整个外貌复制流程很简单直观：找到【外貌复制】页面，点【快速复制】，给AI分身起个名字，上传之前准备的视频，系统自动处理剩下的步骤，操作很便捷。

![](img/13e0a70ce14fd7e329f409afd705201f.png)

## 第五步：音色复制

接下来要复制邓老师的声音，让AI替身拥有更逼真的音色表现。

![](img/6d31a7b6e7006def569b864abc08dc2d.png)

1. 打开【声音复制】页面  
2. 点击【快速复制】按钮  
3. 上传事先准备好的邓老师原音文件  

![](img/3e6ac4af14b7ca6ff055113a0d4f865d.png)

[真人原声音频40s.WAV](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ce6PbMFZ3oBeD6xOlhYcHMLznZg)

音频档上传完毕并确认后，声音复制流程就顺利结束了。

![](img/6857c215f47fcc50b3e87bd3ca1f1853.png)

## 第六步：影片合成 | 文字驱动

接下来是最令人期待的环节——让AI分身开口说话。

![](img/79da8ea742aee21e1e7d360badef977a.png)

挑选刚才复制好的形象，然后点【去创作】。

![](img/6a4abbf5c6a9d19af8ad14f0b44cf696.png)

> 各位朋友，我是这位传奇歌手的AI分身。人工智能技术真是太神奇了，这让我能以崭新的形式回来见到大家——只需一张旧照片，就能让我再次唱响熟悉的旋律，说出心里话，我内心无比激动。
> 
> 请问观看的朋友们，有几位一直是我忠实的听众，相伴我走过这些年？

进入后台之后，填入脚本内容，挑选选定的声音，系统会自动生成同步的嘴型影片。

![](img/e6515fe077e25bb95736602d2e5d9281.png)

模型方面推荐选【超清进阶】，画质会更出色。

语言那边我选择了【粤语】，更能贴合邓老师的风格。

制作完成后，把影片存到电脑，以便后续剪辑。

![](img/769c4a0ec9d6903ffe2d988310f0d53f.png)

[合成讲话视频.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Vc6zbZEIto3QQpxcQ9cc5L7Xned)

AI分身开始说话。

## 第七步：影片合成 | 音频触发

除了文字驱动，亦可采用音频触发。提前准备音频档案上传，就能让AI分身说话或演唱。

![](img/6eb470a056fc89c56f88d9afd6078998.png)

[经典歌曲音频.MP3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AsALbGk0voV3VNxEgpxcm2PjnUc)

这是事先准备好的经典歌曲音频档案，直接上传即可合成。

![](img/4ba8e6eddb24c539f4b22f75ae0a8f41.png)

上传音频后稍等片刻，下面来看最终效果。

![](img/d9e35f28bfd17b6aa8a355d3761389d3.png)

[AI演唱视频.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Cb7dbmjeIoFtPdxBSW4c37jxnQg)

AI分身演绎经典歌曲。

## 第八步：后期处理 | 剪映

最终环节，用剪映把生成的素材拼接剪辑，做出完整作品。

借助剪映，可将各个片段自然衔接，加上配乐与转场，让影片更生动有趣。

![](img/d928de8a7205ce24828a0fe874f520fe.png)

下面分享几个之前做好的优秀案例：

![](img/f2ddf2f23e789f70737f50320109e8cb.png)

[AI让旧照片开口说话2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/KAPhb35CGowVinx3AwVcWd1Lnnh)

![](img/3ed150b377f0cfbb1e5fbd44cac376be.png)

[分身开口视频.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QOkzbJRgHoC1SFxIBdEcXXCynvh)

![](img/918fd0e090a09cba4f5e2e24fcd4b50c.png)

[亲人重聚短片.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Pl4mbvkCZoiq5uxQDgdcB4YInXd)

按照上面的步骤，一张静止的旧图就变成了会说话、可以歌唱的影片。

这门技术不只能让我们重新“见到”已故的亲人，还能听到他们亲自说出想表达的话。

这便是人工智能带来的奇迹：时间倒转、往事再现、情感长存。

去年的帖子，感兴趣的朋友可以对照着看：

> https://t.zsxq.com/FdMkq

![](img/acef67220b89d8d9a17cb3163009fa5d.png)