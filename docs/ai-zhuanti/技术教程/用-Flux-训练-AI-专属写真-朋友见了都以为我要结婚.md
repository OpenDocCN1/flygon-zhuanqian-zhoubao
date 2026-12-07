# ﻿# 用 Flux 训练 AI 专属写真，朋友见了都以为我要结婚

嗨，我是XXX，过去在 AI 圈拿过 27 个平台奖项。最近 AI 作图社区里，聊 SD 的越来越少，大家都转向了 Flux。如果说当下开源 AI 绘图工具里人脸表现谁最强，Flux 大概能排第一，尤其在人像方面，老牌的 Stable Diffusion 也只能甘拜下风。

用 Flux 最轻松的地方在于，只需打开浏览器就能操作，既不需要高配电脑，也不需要写那些令人头疼的代码。

今天我就来聊聊，怎么在 Flux 里训练 LoRA，专属自己的 AI 写真。把手机里的自拍照扔进去，大约 20 分钟后模型就训练好了，能直接出图。完整教程已放在飞书文档，需要的朋友可以查阅。

---

### 飞书文档内容

# 用 Flux 训练 AI 专属写真，朋友见了都以为我要结婚

我先把最离谱的结果说在前头：我把手机里的一堆自拍扔给 AI，大约 20 分钟后，各种脑洞大开的图片就出炉了，全是我本人当主角，十分带感！

[d1420d180eb0f186f3e5254e6371cca.png]

最经典的那张 AI 人像，发给朋友后，他一开口就问：“你要结婚了吗？”他完全没看出这是 AI 生成的，hhh。🥲

再自我介绍一下，我是XXX。

近来似乎大家都不怎么提 SD 了，反而全涌向 Flux。Flux 大概是目前最强的开源 AI 绘图程序了吧，尤其擅长生成人脸，逼真度极高。那些曾经响当当的开源模型，比如 Stable Diffusion，在人像方面确实差了一截。

用 Flux 最省心的是，只需浏览器就能搞定，既不需要高性能电脑，也不需要编写晦涩难懂的代码。

今天我们就动手实践，看看如何在 Flux 中训练 LoRA，制作自己的 AI 人像，保证效果让你眼前一亮。

如果你对 Flux 还不太熟悉，没关系，可以参考我之前写的文章：

Flux.1 带着 120 亿参数，如何战胜 AI 绘图界三大巨头？并附免费使用渠道

动手之前，你需要准备：

- 至少 10 张被训练者的高清照片
- Replicate 账号
- 支付方式（境外信用卡💳，约 2 美元）

如果这些都齐了，我们就正式开始。

[image.png]

### 在 Replicate 里微调 Flux 并训练 LoRA

#### 第一步：准备训练图像

微调 Flux 的起点是准备训练图像，搜集至少 10 张自己的照片。

这些图片要清晰展示脸部，并且涵盖不同的拍摄角度和光线条件，给模型提供多样的学习素材。

支持的格式有 WebP、JPG 和 PNG。

建议使用高清图片，分辨率最好在 1024x1024 或以上（如果条件允许）。

文件名和宽高比无所谓。

记住，图像在角度和光照上越丰富，效果通常越好。不过图片越多，训练耗时也会越长。

[image.png]

#### 第二步：选一个独一无二的标识词

在对微调模型提示词进行指令时，生成图片时在文本提示中加入一个唯一的“标识词”作为标记非常重要。

比如，不要用“人”或“狗”这种通用词。不如用你的名字（例如“metafeng”）作为标识词。

选标识词时，有几点需要注意：

- 应该独特，比如 MY_UNIQ_TRGGR，长度不限。
- 不能是任何语言里已有的单词，比如 dog 或 cyberpunk 。
- 不能是 TOK，因为如果你想把多个模型组合，它会和其他微调产生冲突。
- 大小写都不重要，但用大写字母能在视觉上帮你把标识词和提示词的其他部分区分开。

请务必保证你的标识词独一无二，因为训练完模型后，后面都会一直用到它。

#### 第三步：训练图像模型

现在进入关键环节：训练模型。打开你的 Replicate 账号，在“探索”标签页下找到“flux-dev-lora-trainer”。

[image.png]

在“创建训练”区域，设定模型目标。你可以使用已有模型，也可以创建新模型。

[image.png]

在这个例子里，我们创建一个名为“metafeng-flux”的新模型，用自己的照片训练。记得把可见性设为“私有”，防止其他用户访问。

[image.png]

[image.png]

接着，设定你在第二步选好的标识关键字。

[image.png]

其余字段保持默认，最后点击“创建训练”按钮。

[image.png]

请记住，如果不添加付款方式，训练不会启动。

这里支付可能需要用到虚拟信用卡。

[image.png]
[image.png]

训练完成后，你会看到成功状态和相关提示：

训练大约需要二十来分钟完成，具体时间取决于队列长度。想监控进度，去“训练”页面，选中正在训练的模型即可。

[image.png]

22 分钟后，训练完成！

[image.png]

训练成功了！你现在可以在网络游乐场里运行模型，了解训练过的模型的更多信息，或者直接通过 Replicate API 运行预测。

现在我们可以对微调后的模型做一次测试运行。点击“运行训练模型”开始。编写提示词时，记得在里面加入触发词，比如我的是 metafeng，这样才能在绘图时触发我们训练的 LoRA。

#### 开始生成图像

现在可以生成自定义图片了。先试一个例子：

Prompt: metafeng, wearing a tuxedo posing for a magazine in a red carpet show, the room is well lit, he’s facing the camera, fhalf body shot

metafeng，身着燕尾服在红毯杂志拍摄中摆姿势，房间光线充足，他面向镜头，半身特写

[image.png]

哇，第一次看到这张照片时，我很惊喜，也很开心。看看它的逼真程度，以及和我脸的相似度有多高。既奇怪又搞笑，同时又让人惊奇！

[image.png]

完美复刻了训练集里一张形象照的动作。

还有更多：

Prompt: metafeng, studio photoshoot, wearing white polo, and black pants, smiling

metafeng，工作室拍摄，穿白色 Polo 衫和黑色裤子，微笑

[c349a3f861bf46b437d8b59db2a339f.png]

Prompt: metafeng, in a white oversize T-shirt posing for a brand shooting in front of a skyblue backround, full body shot

metafeng，穿着白色超大 T 恤，在天蓝色背景前摆出品牌拍摄的全身照

[image.png]

当然，也有翻车的时候，硬生生把我“变性”了，整成了一个娇滴滴的姑娘。。

[ce4c0f505b0f5a100db8541ac6f7f0c.jpg]

Prompt: metafeng, In the office, sitting in front of the computer, thinking carefully

metafeng，在办公室里，坐在电脑前，仔细思考

[image.png]

[image.png]

Flux 的表现确实让我大吃一惊。我也没想到它能做得这么好。整体效果与文字描述简直完美契合，主题和想要的也几乎如出一辙。最厉害的是，手部画得非常完美，要知道手部绘制是许多 AI 绘图工具的老大难问题！

你是不是已经跃跃欲试了？大家尽管去尝试不同的提示词。别不好意思，就要大胆玩起来！我懂你的感受，这东西太上瘾了，哈哈，一不小心就生成了一大堆。

要查看生成图像的历史记录，请转到“预测”标签页，点击 ID 链接。

[image.png]

你也可以通过 API 访问这个模型，把它集成到自己的应用程序里。下面是 Node.js 示例代码：

import Replicate from "replicate";

const replicate = new Replicate({

  auth: process.env.REPLICATE_API_TOKEN,

});

const output = await replicate.run(

  "metafeng/metafegn-flux:4636fa811036020fae1d96f39454a55cafXXXXXXXXX",

  {

    input: {

      model: "dev",

      lora_scale: 1,

      num_outputs: 1,

      aspect_ratio: "1:1",

      output_format: "webp",

      guidance_scale: 3.5,

      output_quality: 90,

      prompt_strength: 0.8,

      extra_lora_scale: 1,

      num_inference_steps: 28

    }

  }

);

console.log(output);

### 变现思路

**定制服务**：借助 Flux 模型强大的图像生成能力，我们可以为用户提供个性化的图像或艺术作品。这类服务可以面向个人用户、企业或品牌需求，通过提供独特的图像创作来实现盈利。

收费可以依据图像复杂度和生成数量。比如每张定制图收固定费用，或按项目规模和要求报价。也可以划分不同服务套餐：基础套餐（少量图像）、高级套餐（更多图像和定制需求）、专业套餐（复杂图像和高级定制）。

**API 集成**：通过把 Flux 模型的 API 集成到其他应用或服务中，提供图像生成能力，并靠 API 收费盈利。这样可以把 Flux 的功能扩展到更多平台和应用。在相应应用上推出会员订阅，用户选择不同订阅计划，获得高级功能和更多图像生成选项。

**联盟营销**：推广相关 AI 工具可获推荐佣金。就像我们在 Replicate 平台微调训练时需要境外信用卡，我推荐的 Wildcard 这张信用卡，充值方便，用支付宝就能直接充值付款。每邀请一个新用户，可赚 2 美元。提现也很快，点击“奖励提现”直接到支付宝。

[image.png]

还能充值常见的 AI 工具，ChatGPT、Claude 和 Midjourney 等平台。

[image.png]

### 最后想法

总的来说，用微调后的 Flux 工具生成自己的照片太有意思了！而且你想想，只训练了 1000 步就能达到这种效果，又快又便宜，花个 2 美元就搞定了。出来的结果非常棒，跟我长得特别像，而且和提示词描述也很贴合。

不过要提醒一下，这篇文章用的是 DEV 版本的程序，不是 Pro 版。如果你想要更强的图像生成效果，Flux Pro 绝对是首选。它在遵循提示词、画面质量、细节表现和多样性输出方面都很一流，比 Dev 版强大很多。所以想要更好的图片，用 Pro 版没错！