# 用 Flux 画 AI 写真照，逼真到朋友以为我要结婚了

> 来源：[https://esouqpttmy.feishu.cn/docx/WkNUdZHbNoyv5ox031scByV0ndc](https://esouqpttmy.feishu.cn/docx/WkNUdZHbNoyv5ox031scByV0ndc)

Hello，大家好，我是元峰。

好像最近大家都不怎么聊 SD 了，都一股脑转战到 Flux 这边了。Flux，这也许是目前最牛的开源 AI 画图工具了吧，尤其画人脸，非常逼真。以前那些开源绘图模型，比如大名鼎鼎的 SD，在这方面都得甘拜下风。

最爽的是，使用 Flux，我们只需要用浏览器就能搞定，不用高配置的电脑，也不用写那些看起来就头疼的代码。

今天我们就带大家玩玩，**如何在 Flux 中训练 Lora，做自己的** AI 写真，而且效果绝对让你惊掉下巴。

我刚刚试了一下，把手机里的一堆自拍照片丢给 AI。大概 20分钟之后，我就看到各种各样脑洞大开的图片被画出来了，全是我自己当主角，简直不要太带感！

![](img/a9e9aa84b41e3f6020a54d1dbb976ee0.png)

最经典的就是张 AI 写真图，发给朋友看，他张口就问：“你要结婚了吗？“ 愣是没发现是 AI 画的，hhh。🥲

接下来，我就手把手教你怎么微调训练 Flux，让它给你画出专属于你的 AI 图片。保证又好玩，又简单，而且绝对让你兴奋得跳起来！

对了，要是你还不太了解Flux是啥，没关系，我给你推荐之前写的这篇文章：

[120 亿参数背后，Flux.1 如何击败 AI 绘画界的三巨头？附免费使用方法](https://esouqpttmy.feishu.cn/wiki/Ox9twv1yTi1l1Skc4vyc3HjtnOd?from=from_copylink)

**在开始之前，你需要：**

+   至少 10 张被训练者的清晰照片

+   [Replicate ](https://replicate.com)帐户

+   训练 AI 模型的付款方式（国外信用卡💳，只需 2 美元）

如果你已经准备好这些了，下面我们就开始吧。

![](img/78e73fd0c558267db9a6e84b5ba2b3f3.png)

# 在 Replicate 中微调 Flux 炼 Lora

## 第 1 步：准备训练图像

微调 Flux 的第一步是准备训练图像，收集至少 10 张自己的照片。

+   这些图像应清晰地显示脸部，针对不同的角度和照明条件，为 Flux 提供多种可供学习的内容。

+   它们可以是 WebP、JPG 和 PNG 格式

+   使用高清图像，最好至少为 1024x1024 或更高分辨率（如果可能）

+   文件名和纵横比并不重要

![](img/2302853b99010f1c581e3a0105a28f1a.png)

请记住，你的图像在角度和照明方面越多样化，你的结果就越好。但是，使用更多图像将导致训练时间更长。

收集完图像后，将它们放入 zip 文件中（无需密码），可以随意命名 zip 文件。

## 第 2 步：选择一个独特的触发词

当提示微调图像模型时，在生成图像时在文本提示中使用唯一的“触发词”作为标识符非常重要。

例如，你不应该使用“人”或“狗”等通用词。相反，可以使用你的名字（例如“metafeng”）作为触发词。

以下是选择触发词时需要考虑的一些事项：

+   它应该是独特的，例如MY_UNIQ_TRGGR ，但没有任何长度限制。

+   它不应该是任何语言中现有的单词，例如dog或cyberpunk 。

+   它不应该是TOK ，因为如果你想将它们结合起来，它会与其他微调发生冲突。

+   大小写并不重要，但大写字母可以帮助在视觉上区分触发词与文本提示的其余部分。

现在请保留你的触发词是独一无二的，一旦你训练了模型，后面都会使用它。

## 第 3 步：训练通量图像模型

现在是重要的部分：**训练模型**。打开你的 Replicate 帐户，然后在“探索”选项卡下找到“flux-dev-lora-trainer.”

![](img/6dfd06566a2daad00050298b31021728.png)

在“**创建训练**”部分中，设置模型目标。你可以使用现有模型或创建新模型。

![](img/b545bc3d4e362b7888886230e3677c7b.png)

在**此示**例中，让我们创建一个名为“metafeng-flux”的新模型，用我自己的照片进行训练。确保将可见性设置为“私有”，避免其他用户访问。

![](img/ede81d9ab07148ec7b1644d4ddaef53a.png)

在输入图像部分中，上传包含训练图像的 zip 文件。

![](img/e2999497f07f7e1a4303c7c9a8c9c9f0.png)

接下来，设置你在步骤 2 中选择的触发关键字。

![](img/1d2ccc1345af2573401b5552326813b6.png)

**将其余字**段保留为默认值，最后单击“创建训练”按钮。

![](img/63f714f56c55fd44bc8f2759078bde9f.png)

请记住，如果你不添加付款方式，训练将不会开始。

![](img/e4c158fec7fbc069541bd7dfd185bf32.png)

![](img/13442beab68f5f1b3ab103babb456a73.png)

这里支付可能需要用到虚拟信用卡。

![](img/ac2ac6b4699874a31ae3cea3a3ddc21f.png)

训练完成后，你将看到成功状态和如下消息：

训练过程大约需要 20 分钟才能完成**，但这取**决于队列长度。要监控进度，请转到“训练”页面并选择正在训练的模型。

**正在训练中**

![](img/4a2997ec8638c428512b91187c9d6192.png)

**22分钟后，训练完成！**

![](img/55be5c1dc5d3235a9f0d2638a94d1755.png)

> 训练成功了！你现在可以在我们的网络游乐场中运行并了解有关你训练过的模型的更多信息，或者开始通过Replate API运行预测。

**现在我们已经**可以对微调后的模型进行测试运行。单击“运行训练模型”即可开始。在写提示词时，请确保在提示词中包含trigger_word ，例如我的是 metafeng这样可以在绘图过程中触发我们训练的 Lora。

#  生成图像

现在便可以开始生成自定义出图了。让我们尝试一个例子：

> Prompt: metafeng, wearing a tuxedo posing for a magazine in a red carpet show, the room is well lit, he’s facing the camera, fhalf body shot

> metafeng，穿着燕尾服在红地毯秀上为杂志摆姿势，房间光线充足，他面对镜头，半身拍摄

![](img/85736ae1cfa26b99e6d823bd031f4697.png)

天啊，当我第一次看到这张照片时，我很惊喜，当然也很开心。看看它的真实程度以及它与我的脸相似度是如此之高。它既奇怪又搞笑，同时又令人惊奇！

![](img/0b07d8e0c7033a2ac9c127e37a2b01f1.png)

完美复刻了我在训练集中的一张形象照的动作。

这里还有更多：

> Prompt: metafeng, studio photoshoot, wearing white polo, and black pants, smiling

> metafeng，工作室拍摄，穿着白色 Polo 衫和黑色裤子，微笑

![](img/4d3aeb1079708d398398a747811b70f3.png)

> Prompt: metafeng, in a white oversize T-shirt posing for a brand shooting in front of a skyblue backround, full body shot

> metafeng，身穿白色超大 T 恤，在天蓝色背景前摆出品牌拍摄的全身照

![](img/59c325d265199839732a8ca88f8c4692.png)

当然，也有翻车的时候，硬生生把我“变性”了，整成了一个娇滴滴的妹子。。。

![](img/027de82eb303ddcb48b101ddf1298e60.png)

> Prompt: metafeng, In the office, sitting in front of the computer, thinking carefully

> Metafeng，在办公室里，坐在电脑前，仔细思考

![](img/c426f68a26ea77d68ff7fae0fd8ba8df.png)

![](img/a6d6fa410de86cfae855ecdf288f3f4d.png)

Flux 的表现确实让我大吃一惊。我也没想到它能做得这么好。整体效果和文字描述简直是绝配，主题和想要的也基本一模一样。最厉害的是，可以把手画得非常完美，要知道手可是很多 AI 绘画工具的老大难呢！

你是不是已经蠢蠢欲动了，大家可以尽管去试试不同的提示词。别不好意思，就要玩起来！我懂你的感受，这东西太上瘾了，哈哈，一不小心就画了一大堆。

**要查**看生成图像的历史记录，请转到“预测”选项卡并单击 ID 链接。

![](img/debe0ac5bf6751063a2ebe03f1eceb66.png)

你还可以通过 API 访问此模型并将其集成到你的自定义应用程序中。下面是 Node.js 中的示例代码：

```
import Replicate from &quot;replicate&quot;;

const replicate = new Replicate({
  auth: process.env.REPLICATE_API_TOKEN,
});

const output = await replicate.run(
  &quot;metafeng/metafegn-flux:4636fa811036020fae1d96f39454a55cafXXXXXXXXX&quot;,
  {
    input: {
      model: &quot;dev&quot;,
      lora_scale: 1,
      num_outputs: 1,
      aspect_ratio: &quot;1:1&quot;,
      output_format: &quot;webp&quot;,
      guidance_scale: 3.5,
      output_quality: 90,
      prompt_strength: 0.8,
      extra_lora_scale: 1,
      num_inference_steps: 28
    }
  }
);
console.log(output);
```

# 变现**思路**

**定制服务：**定利用 Flux 模型的强大图像生成能力，我们可以为用户提供个性化的图像或艺术作品。这种服务可以针对个人用户、企业或品牌需求，通过提供独特的图像创作来实现盈利。

根据图像的复杂程度和生成的数量收取费用。例如，每张定制图像收取固定费用，或根据项目的规模和要求制定报价。也可以提供不同的服务套餐，例如基础套餐（少量图像）、高级套餐（更多图像和定制需求）、专业套餐（复杂图像和高级定制）。

**API 集成：**通过将 Flux 模型的 API 集成到其他应用程序或服务中，提供图像生成能力，并通过 API 调用费用实现盈利。这种方法可以将 Flux 的功能扩展到更多的平台和应用中。在对应应用上推出会员订阅服务，用户可以选择不同的订阅计划，获取高级功能和更多的图像生成选项。

**联盟营销： **推广相关的 AI 工具获**取推荐佣金，**比如刚刚我们在使用 Replicate 平台微调训练过程中需要国外信用卡，而我推荐的 wildcard 信用卡，不仅充值方便，使用支付宝就可以直接充值付款，每邀请一个新用户，可以赚 $2 美元。提现也非常快，点击“奖励提现”直接就提现至我们的支付宝里面了。

![](img/58bb01130197bec6c9be38ce7359eb4b.png)

还能充值常见的 AI 工具，ChatGPT，Claude，Midjourney 等等。

![](img/ade9fbf7c1db2a01664257824ad86927.png)

# 最后的想法

总的来说，用微调后的 Flux 模型来生成自己的图片真是太有意思了！而且你想想，才训练了 1000 步就能达到这效果，简直是又快又便宜，花个 2 美元就搞定了。出来的结果真的很棒，跟我长得特别像，而且跟提示词描述也挺贴合的。

不过要提醒一下，这篇文章用的是 DEV 版本的模型，不是 Pro 版的。如果你想要更厉害的图像生成效果，那 Flux Pro 绝对是首选。它在跟随提示词、画面质量、细节表现还有多样性输出方面都是一流的，比 Dev 版强大多了。所以要是想要更好的图片，用 Pro 版准没错!