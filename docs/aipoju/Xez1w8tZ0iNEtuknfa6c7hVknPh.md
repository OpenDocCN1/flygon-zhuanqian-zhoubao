# 【破局】Nano Banana：Google 悄然投下的图像编辑核弹

> 来源：[https://esouqpttmy.feishu.cn/docx/EQEodljixoq0CAxaV2Nc0b2RnGk](https://esouqpttmy.feishu.cn/docx/EQEodljixoq0CAxaV2Nc0b2RnGk)

Goo**gle 发布了一个全新**的图像编辑模型，让用户在 Gemini 中拥有更强大的照片编辑控制能力。这个模型的官方名称是 Gemini 2.5 Flash Image，但几周前在 LMArena 上泄露的名称"nano-banana"显然更有趣，也更有个性。现在全网都在叫它 Nano Banana。

这个更新现在已经在 Gemini 应用中上线，付费和免费用户都能使用。你可以换衣服、换背景，或者把宠物照片融合进去，而且这个模型会尽可能保持人物面部的一致性。

![](img/26997d6d2e6162c3dc7b4cea0e6d7851.png)

用完香蕉🍌，最大的感受就是AI 真的能让生产越来越简单。

就单从画图这个方面👇

✅ Midjourney时代：图片画风精美，但不可控

✅ SD+ComfyUI时代：精准控制，但技术门槛高

✅ Flux+GPT4o时代：简单但一致性还不够强

🍌Nano Banana 时代：简单+一致性完美融合

香蕉🍌的一致性，真的被震撼到了！这两年，每天都在用 AI， 我见证了AI绘画从"玩具"到"生产工具"的华丽转身。现在的效率提升不是10倍，是100倍！

## 什么是 Nano Banana？

Nano Banana 是 Google DeepMind 推出的全新图像编辑模型，凭借一个有趣的代号悄然登场，然后突然就在社区排行榜上拿到了第一名。

在官方发布后，nano-banana 现在被标记为 gemini-2.5-flash-image-preview (nano-banana)，依然稳居榜首，得分 1362。

![](img/0f2a897313db210a0a50719e2f835e72.png)

看看它与其他顶级图像模型的平均胜率，nano-banana 以 0.855 的最高分数遥遥领先。

![](img/d79ea437259c12a3408980e892f15b06.png)

Nano Banana 不仅仅是图像编辑器，它还是图像生成器。不过它的图像编辑功能明显强于生成能力。

**最大的亮点是相貌保持能力**。再也不会出现六个长得略有不同的"你"，鼻子乱变、眼睛不一致的情况了。无论你怎么折腾位置、服装或道具，宠物和人物都能保持原有的样子。这就是它的核心卖点

## Nano-Banana 的惊人编辑能力

让我用实际例子来展示 nano-banana 的工作方式。你可以在 Google AI Studio、Gemini、Google Vertex AI 或 Flux Labs AI 上使用它。

我用 Google AI Studio 来演示，进入后选择 models/nano-banana，也是 gemini-2.5-flash-image-preview模型。

> https://aistudio.google.com/prompts/new_chat

![](img/631e22a2857c97ab8f368113a168003e.png)

![](img/e113c92a919b224d359667f590a70080.png)

接下来上传参考图片并设置提示词。比如我想把一个美女的睡衣换成裙子。

![](img/d8af5cf6fd8fb9761219953e76bd2804.png)

![](img/aeafeb92a983d4da7812d301ff141381.png)

分别上传两张图之后，输入这个提示词：

> 把第二张图的衣服，穿在第一张图的女人身上，并给出一张完整的上半身照片。

就这么简单。等待30秒，最终图片就出来了。效果相当惊艳，人脸、耳坠、项链完全没变。

![](img/c51cb05cebae1108099e759cc0e1a465.png)

## 13张图片合并？这才是真正的疯狂

更炸裂的案例来了。X 上的 Travis Davids 分享了一个让我震撼的操作——他用 Nano Banana 把 13 张不同的图片合并成了一张完整的作品。

这种操作听起来就很疯狂，但更震撼的是，即使处理这么多元素，模型依然能保持各个部分的一致性和协调性。

Travis 用的提示词是这样的：

> **一个**模特正在摆姿势，靠在一辆粉色宝马上。她穿着以下物品，场景背景是浅灰色。绿色外星人是一个钥匙扣，它挂在粉色手提包上。模特的肩膀上还有一只粉色鹦鹉。她旁边坐着一只穿着粉色项圈和金色耳机的贵宾犬。

![](img/52cba41547a7839c7e32015c6c9b2abf.png)

看这个提示词就知道有多复杂——模特、宝马、各种配饰、宠物、背景...13个不同的元素要融合在一起，每一个都得在合适的位置，还要看起来自然。

## 老照片修复：时光倒流的魔法

用来修复老照片，效果同样出色。比如这张大概是 1960 年代在保加利亚村庄建造桥梁的老照片，经过 Nano Banana 修复后，画质清晰度大幅提升，细节丰富，仿佛时光倒流。

![](img/4309262f4b06c3c3691823aceaf13aae.png)

![](img/19a8533bebfa69af78296ee9724e42b4.png)

结合 Veo3 视频生成，甚至能让静态的老照片"活"起来。角色一致性、世界观理解和指令遵循，表现都相当出色。

![](img/fb14a8518f64ea0fca5a23f5d055e936.png)

[X2Twitter.com_WplBh69j5dqsQ47t_720p.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/E7V3baZlIo5bpdxlG8HcinTtnqd)

## 使用小技巧

如需将效果从“好”提升到“出色”，请将以下专业策略融入您的工作流程。

+   **内容要非常具体**：您提供的信息越详细，您就越能掌控结果。不要使用“奇幻盔甲”，而是详细描述：“华丽的精灵板甲，蚀刻有银叶图案，带有高领和猎鹰翅膀形状的肩甲。”

+   **提供背景信息和意图**：说明图片的用途。模型对上下文的理解会影响最终输出。例如，“为高端极简护肤品牌设计徽标”会比“设计徽标”产生更好的结果。

+   **迭代和优化**：不要期望第一次尝试就能生成完美的图片。利用模型的对话特性进行小幅更改。然后，您可以继续提出提示，例如“效果很棒，但能让光线更暖一些吗？”或“保持所有内容不变，但让角色的表情更严肃一些。”

+   **使用分步说明**：对于包含许多元素的复杂场景，请将提示拆分为多个步骤。“首先，创作一幅清晨薄雾笼罩的宁静森林背景。然后，在前景色中添加一个长满苔藓的古老石祭坛。 最后，在祭坛上放置一把发光的剑。”

+   **使用“语义负提示”**：不要说“没有汽车”，而是积极地描述所需的场景：“一条空旷的荒凉街道，没有任何交通迹象。”

+   **控制相机**：使用摄影和电影语言来控制构图。例如wide-angle shot、macro shot、low-angle perspective等字词。

## 完美替换经典电影画面

继续疯狂，Nano Banana 不仅能完美换脸，还能结合可灵 AI 或者 Veo3 生成视频，甚至让角色开口说话！

**这简直是影视行业的核弹级颠覆！**

**想象一下这些场景：**

![](img/6dac7316a835ec118c212ed59735b382.png)

[7.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VUbTbkSdgog6ktxmFJHcnocYnih)

你可以把老马P到《教父》里，让他跟川建国密谋大事！

![](img/defd7a81d235c3e36748ee26a28be94f.png)

[3.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RwsHbEO3mormRXxXgb3cAFpEnge)

钢铁侠突然出现在言情剧里，画面违和感十足却又莫名喜感！

![](img/0589a54464a0f4da5a3bdb16912a52c2.png)

[2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/L7ExbsZ9moD39WxBIUqcNKdInrh)

小李子自己跟自己演对手戏，一人分饰两角毫无违破绽！

![](img/396114ef69182d319f3481c9500bd42c.png)

[5.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/GdGSbTb5koFazRxsFdyckm5wnbg)

扎克伯格秒变蜘蛛侠，在高楼大厦间荡来荡去！

![](img/9ecf520ee05ee37ba54699ce9d3b7967.png)

[6.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/G1TZbaAW5o2gprxQHZBcc6HnnEc)

《复联》里亲吻的对象突然从黑寡妇变成死侍，这画面简直绝了！

**这不是科幻，这是现实！**

以前影视公司花几百万做的特效，现在普通人 3 分钟就能完成。当人人都能做出电影级特效的时候，整个创意产业的门槛将被彻底打破。

## 实操教程：四步让图片中的人物开口讲话

说了这么多，你一定好奇具体怎么操作。我来分享一个完整的实战流程，教你如何让 Nano Banana 生成的图片中的人物真正"活"起来。

### 第一步：第一步：用 Nano Banana 生成基础图片

这里我用了之前的一个老外形象，让他穿上西装坐在直播间。

> 提示词：让图2的男人换上图1的衣服，坐在直播间进行直播

![](img/99334358c9ab465e1f7908fc25cf4f0a.png)

### 第二步：**使用必火AI让图片动起来**

进入必火AI的文生数字人功能页面

![](img/367a13c584ec0ef2b07e45851e40d746.png)

> 网址：https://www.bihuoai.com/workspace/digital-human/text-to-digital-human

![](img/dd5146da635eab8cc40dc8f102cec6be.png)

1.  切换到形象转视频（让静态图片转为动态视频）

1.  上传刚刚 Nano Banana 生成的图片

1.  选择动作幅度

1.  选择生成时长（建议10秒）

1.  点击生成视频

1.  视频生成完成后，点击"制作数字人"，快速克隆为数字人形象

这一步的关键是让静态图片具备基础的动态效果和口型变化能力。

### 第三步：让此形象开口讲话

在数字人制作界面：

![](img/07893cb3423e0739f29a56d9026f3717.png)

1.  选择刚刚克隆好的形象

1.  为此形象选择合适的声音（可以选择不同的音色和语调）

1.  输入让数字人讲的文案内容

1.  选择合适的数字人模型（建议超清4K以获得最佳效果）

1.  点击生成视频，等待2-5分钟完成生成

1.  可以进入AI智能剪辑功能对生成的数字人视频进行快速剪辑

![](img/8a4bb913d5c86ad5a55889b066532bf6.png)

[Nano Banana老外数字人视频.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/O1P2btG8ioukZxxrtEdcfGbdnNg)

![](img/4a85fd8d6bc1292fd773ad0e1c2b65ef.png)

[未命名.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UcAqbOxh1oDaUcxrLUVcr2lCnLf)

### 第四步：快速AI智能剪辑

在智能剪辑界面：

![](img/f470a24de6a361762171556215d48e4b.png)

1.  选择合适的剪辑模板（根据内容类型选择）

1.  填写视频标题

1.  添加背景音乐增强氛围

1.  点击开始智能剪辑视频

![](img/529c9422f96c6457e351fa4cb8e954cb.png)

[2712956d17700a6ba389fce0849184cd.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/IBrLbXUZMocHuUxWsjYcA3TIn7f)

模版1

![](img/07cbfd98a82c46020dff71bef075d094.png)

[f2a4232867cb209a2ab69328d0094f91.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ESnebFl2lodTFFxTlDYcnSYzn9b)

模版2

经过这四个步骤，一个完整的会说话的数字人视频就制作完成了。整个过程大约需要10-15分钟，但效果却能达到专业级水准。

### 解决了AI生成数字人形象的最大痛点

作为一个做数字人这么久的人，我一直头疼的就是AI画虚拟人物一致性问题。

以前要保持同一个人物在不同场景下的面部特征一致，需要大量的训练和调试。现在有了 Nano Banana，这个困扰我很久的问题终于得到了完美解决。

目前虽然它还不能完全控制图片比例，但这已经是时间问题了。也许明天，Google 就又会放出更强大的功能，我们拭目以待。

## 在哪里使用Nano Banana？

看到这里，你肯定迫不及待想要体验 Nano Banana 的强大功能了。好消息是，现在有多个平台都支持这个模型，而且有些还提供免费试用机会。

### Gemini（官方渠道）

> **网址：**https://gemini.google.com/

这是 Google 官方提供的渠道，付费和免费用户都能使用。界面简洁，操作直观，是体验 Nano Banana 最直接的方式。不过免费版本可能有使用次数限制。

![](img/c1bda9580d9f0dd9e69b5150ad8b0032.png)

### Google AI Studio（官方渠道）

> **网址：**https://aistudio.google.com/

这是面向开发者的平台，功能更加全面，可以进行更复杂的模型调用和参数设置。如果你想深度体验 Nano Banana 的各种功能，这里是最佳选择。

![](img/2dab2ab4be16d4d3293462099486cc59.png)

### Lovart（限时免费福利）

> **网址：**https://www.lovart.ai/zh/home

**重点推荐！** 截止到9月1日前，Loveart 提供 Nano Banana 模型的限时免费使用。界面友好，支持中文，对国内用户非常友好。如果你想免费体验这个强大的模型，现在就是最好的机会。

平台提供了丰富的预设模板和样式，搭配Agent模式，即使是新手也能快速上手制作出专业级的图像效果。

![](img/4d9d9ee9487e0053ae4125e5f8f4f6ab.png)

![](img/d079561943e932d6477095602bfd6eea.png)

![](img/9b819be6bb5c70cb17d8fe19a269e8f9.png)

![](img/dac8190c0bf65ef3828ed33a18bff242.png)

### Higgsfield（会员畅用）

> **网址：**https://higgsfield.ai/image/nano_banana

Higgsfield 为会员用户提供了非常优惠的政策：只要是网站会员，1年内可以无限制使用 Nano Banana 模型。对于需要大量使用图像编辑功能的用户来说，这是一个非常划算的选择。

平台界面专业，功能齐全，还提供了详细的使用教程和案例分享，适合专业创作者和设计师使用。

![](img/1a47265a39be76b877869de2bdd36749.png)

![](img/3571eca4dac05b0024ed8c86ce775b3a.png)

![](img/79b1ac0c985e6176f4519e17c8743391.png)

### Gemini 官方API

> 使用 Gemini（又称 Nano Banana）生成图片：

> https://ai.google.dev/gemini-api/docs/image-generation?hl=zh-cn

Gemini 可以通过对话方式生成和处理图片。你可以通过文字、图片或两者结合的方式向 Gemini 发出提示，从而以前所未有的控制力来创建、修改和迭代视觉内容：

+   **Text-to-Image**：根据简单或复杂的文本描述生成高质量图片。

+   图片 + Text-to-Image（编辑）：提供图片，并使用文本提示添加、移除或修改元素、更改风格或调整色彩分级。

+   **多图到图（合成和风格迁移）**：使用多张输入图片合成新场景，或将一张图片的风格迁移到另一张图片上。

+   **迭代优化**：通过对话逐步优化图片，进行细微调整，直到达到理想效果。

+   **高保真文本渲染**：准确生成包含清晰易读且位置合理的文本的图片，非常适合用于徽标、图表和海报。

#### 图片生成（文生图）

以下代码演示了如何根据描述性提示生成图片。

```
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO

client = genai.Client()

prompt = (
    &quot;Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme&quot;
)

response = client.models.generate_content(
    model=&quot;gemini-2.5-flash-image-preview&quot;,
    contents=[prompt],
)

for part in response.candidates[0].content.parts:
    if part.text is not None:
        print(part.text)
    elif part.inline_data is not None:
        image = Image.open(BytesIO(part.inline_data.data))
        image.save(&quot;generated_image.png&quot;)
```

![](img/e8f0a94cbee38b5318838b8e9edf7377.png)

AI 生成的图片：一家以 Gemini 为主题的餐厅中的纳米香蕉菜肴

#### 图片修改（图生图）

以下示例演示了如何上传以 base64 编码的图片。如需了解多张图片、较大载荷和支持的 MIME 类型，请参阅图片理解页面。

```
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO

client = genai.Client()

prompt = (
    &quot;Create a picture of my cat eating a nano-banana in a &quot;
    &quot;fancy restaurant under the Gemini constellation&quot;,
)

image = Image.open(&quot;/path/to/cat_image.png&quot;)

response = client.models.generate_content(
    model=&quot;gemini-2.5-flash-image-preview&quot;,
    contents=[prompt, image],
)

for part in response.candidates[0].content.parts:
    if part.text is not None:
        print(part.text)
    elif part.inline_data is not None:
        image = Image.open(BytesIO(part.inline_data.data))
        image.save(&quot;generated_image.png&quot;)
```

![](img/265f6fadec12288623908b9d752454af.png)

AI 生成的图片：一只猫正在吃香蕉

**选择建议：**

+   **新手体验**：推荐 Loveart，免费且界面友好

+   **偶尔使用**：选择 Gemini 官方渠道

+   **开发需求**：Google AI Studio 是最佳选择

+   **重度用户**：Higgsfield 会员服务最划算

无论选择哪个平台，Nano Banana 的核心功能都是一样的。关键是要多实践，多尝试不同的提示词和组合方式，才能真正掌握这个强大工具的精髓。

## 100个Nano Banana用法（附提示词）

这是一个精选的 Gemini-2.5-Flash-Image（也称为 Nano Banana）生成图像与提示词合集。借助 Google 的前沿图像生成模型，全面展示 Gemini 在 AI 图像生成与编辑方面的先进能力，并不断探索创意表达的新可能。

> https://github.com/JimmyLv/awesome-nano-banana

![](img/98b177ad6b05a80dcb2c7477807d1785.png)

![](img/a28943eea057c477f11408a39f47a137.png)

## 最后的想法

可能有人会说，这不就是又一个图像模型嘛，有什么大不了的。但我觉得 Nano Banana 的意义远不止如此。

回想一下过去几年，AI 图像处理就像是个"工具箱"——生成图片用这个模型，编辑照片用那个模型，虚拟试衣又是另一个模型，想让人物在不同场景保持一致？得去找 LoRA 或者自己训练。

Nano Banana 改变了这个游戏规则。它就像一个多面手，生成、编辑、试衣、融合...什么都能干，而且干得还不错。还要什么复杂的工作流，还要什么 ComfyUI，现在仅仅需要一个模型，一句提示词。

不过话说回来，这对那些专门做单一功能的创业公司来说可能不是什么好消息。比如专门做虚拟试衣的、做图像训练的，现在 Gemini 里就自带这些功能，用户还会花钱买你的"专业服务"吗？

这不只是技术升级，更像是行业洗牌。当一个工具能顶好几个工具用的时候，整个市场的玩法都要变了。用户的期待也会跟着变——既然你能做这个，为什么不能做那个？

说白了，Nano Banana 可能只是个开始，真正的变化还**在后头。我们正在见证一个新**时代的到来——AI 创意工具的大一统时代。