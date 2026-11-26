# Nano Banana：Google 悄悄上线的图片处理利器

Google 最近悄悄推出了一款图像处理新技术，直接集成进 Gemini，让用户对照片修改拥有更强掌控力。官方代号是 Gemini 2.5 Flash Image，但早前在 LMArena 曝光的「nano-banana」更有趣，于是大家统一称它为 Nano Banana。

此次更新已经登陆 Gemini 应用，免费和付费用户均可体验。换装、换景、把宠物照片融进去都行，关键是能稳住人脸，不走样。

![](img/26997d6d2e6162c3dc7b4cea0e6d7851.png)

亲手试过「香蕉」🍌之后，我最大的感触是：AI 正让创作变得前所未有地简单。

单就制图而言👇

- Midjourney 阶段：画面好看，但难以操控
- SD+ComfyUI 阶段：控制精准，但上手难
- Flux+GPT4o 阶段：简单易用，但身份保持一般
- 🍌Nano Banana 阶段：简单好用，人脸锁定极其出色

「香蕉」🍌在保持原貌方面，真的让人震撼！这两年我天天接触 AI，亲眼见证 AI 绘画从「玩具」蜕变为「生产力」。现在的效率提升不是 10 倍，是 100 倍！

## 什么是 Nano Banana？

说说 Nano Banana 到底是什么。它是 Google DeepMind 刚推出的图片处理新模型，自带有趣代号悄悄登场，随后就登上了社区榜首。

正式发布后，nano-banana 被登记为 gemini-2.5-flash-image-preview（nano-banana），目前仍位居榜首，总分 1362。

![](img/0f2a897313db210a0a50719e2f835e72.png)

放眼其他顶级图像模型的平均胜率，nano-banana 以 0.855 的高分遥遥领先。

![](img/d79ea437259c12a3408980e892f15b06.png)

它不仅是图片生成器，更是图片编辑器——修图能力明显强于纯生图能力。

最让人眼前一亮的是「面容锁定」功能。不再出现六个长相各异的"你"，鼻子忽大忽小、眼睛位置不对的尴尬一笔勾销。不管你怎么挪位置、换衣服、加道具，人物和宠物都能保持原来的模样。这就是它的核心卖点。

## Nano Banana 的强大编辑实力

来看看它实际怎么操作。Google AI Studio、Gemini、Google Vertex AI 或 Flux Labs AI 都能用它。

我用 Google AI Studio 演示，进入后选 models/nano-banana，也就是 gemini-2.5-flash-image-preview 模型。

> https://aistudio.google.com/prompts/new_chat

![](img/631e22a2857c97ab8f368113a168003e.png)

![](img/e113c92a919b224d359667f590a70080.png)

接着上传参考照片，下达指令。比如想把某位女士的睡衣换成裙子。

![](img/d8af5cf6fd8fb9761219953e76bd2804.png)

![](img/aeafeb92a983d4da7812d301ff141381.png)

两张图都上传后，输入这段指令：

> 把第二张图的衣服，穿在第一张图的女人身上，并给出一张完整的上半身照片。

就这样。等待大约 30 秒，最终成图就出来了。效果非常惊艳，人脸、耳坠、项链完全没变。

![](img/c51cb05cebae1108099e759cc0e1a465.png)

## 13 张图片拼合？这才是真正疯狂

再来个更炸裂的案例。X 平台上的 Travis Davids 分享了一个让我大开眼界的操作——他用 Nano Banana 把 13 张不同图片合并成一张完整作品。

这种做法听起来很疯狂，更让人惊叹的是，即使要处理这么多元素，模型依然能保证各部分协调统一。

Travis 用的指令是这样的：

> **一位**模特正在摆姿势，靠在一辆粉色宝马上。她身上穿着以下物品，场景背景是浅灰色。绿色外星人是一个钥匙扣，挂在粉色手提包上。模特的肩膀上还站着一只粉色鹦鹉。她旁边坐着一只戴着粉色项圈、戴着金色耳机的贵宾犬。

![](img/52cba41547a7839c7e32015c6c9b2abf.png)

看这个指令就知道有多复杂——模特、宝马、各种配饰、宠物、背景……13 个各不相同的元素要融合在一起，每个都要在合适位置，还要看起来自然。

## 老照片修复：时光倒流的魔法

它在修复老照片方面同样出色。比如一张大约 1960 年代在保加利亚村庄修建大桥的老照片，经过 Nano Banana 修复后，画质明显提高，细节更丰富，就像时光倒流。

![](img/4309262f4b06c3c3691823aceaf13aae.png)

![](img/19a8533bebfa69af78296ee9724e42b4.png)

把它和 Veo3 视频生成结合在一起，甚至能让静止的老照片“活”过来。人物一致性、世界观理解和指令遵循，表现都相当不错。

![](img/fb14a8518f64ea0fca5a23f5d055e936.png)

[X2Twitter.com_WplBh69j5dqsQ47t_720p.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/E7V3baZlIo5bpdxlG8HcinTtnqd)

## 使用小技巧

想让效果从“良好”提升到“卓越”，可以把以下专业策略融入工作流。

+   **描述要非常具体**：你提供的信息越详细，就越能掌控结果。别只说“奇幻盔甲”，要详细描述：“华丽的精灵板甲，蚀刻有银叶图案，带有高领和猎鹰翅膀形状的肩甲。”

+   **补充背景和目的**：说明图片的用途。模型对上下文的理解会影响最终输出。例如，“为高端极简护肤品牌设计徽标”会比“设计徽标”产生更好的结果。

+   **反复修改**：别指望第一次尝试就能生成完美的图片。利用模型的对话特性进行小幅更改。然后，您可以继续提出提示，例如“效果很棒，但能让光线更暖一些吗？”或“保持所有内容不变，但让角色的表情更严肃一些。”

+   **分步说明**：对于包含许多元素的复杂场景，请将提示拆分为多个步骤。“首先，创作一幅清晨薄雾笼罩的宁静森林背景。然后，在前景色中添加一个长满苔藓的古老石祭坛。 最后，在祭坛上放置一把发光的剑。”

+   **使用“语义负提示”**：不要说“没有汽车”，而是积极地描述所需的场景：“一条空旷的荒凉街道，没有任何交通迹象。”

+   **控制镜头**：使用摄影和电影语言来控制构图。例如wide-angle shot、macro shot、low-angle perspective等字词。

## 完美替换经典电影画面

疯狂的远不止于此。Nano Banana 不仅能精准换脸，还能配合可灵 AI 或 Veo3 生成视频，甚至让角色开口说话！

这几乎是影视行业的颠覆性冲击！

想象下面这些场景：

![](img/6dac7316a835ec118c212ed59735b382.png)

[7.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VUbTbkSdgog6ktxmFJHcnocYnih)

你可以把老马 P 进《教父》，让他和川建国密谋大事！

![](img/defd7a81d235c3e36748ee26a28be94f.png)

[3.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RwsHbEO3mormRXxXgb3cAFpEnge)

钢铁侠突然闯进言情剧，画面违和感十足却又莫名喜感！

![](img/0589a54464a0f4da5a3bdb16912a52c2.png)

[2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/L7ExbsZ9moD39WxBIUqcNKdInrh)

小李子自己和自己演对手戏，一人分两角毫无破绽！

![](img/396114ef69182d319f3481c9500bd42c.png)

[5.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/GdGSbTb5koFazRxsFdyckm5wnbg)

扎克伯格秒变蜘蛛侠，在高楼之间荡来荡去！

![](img/9ecf520ee05ee37ba54699ce9d3b7967.png)

[6.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/G1TZbaAW5o2gprxQHZBcc6HnnEc)

《复联》里亲吻的对象突然从黑寡妇变成死侍，这个画面简直绝了！

这不是科幻，这是现实！

以前影视公司花几百万才能搞定的特效，现在普通人三分钟就能完成。当每个人都能做出电影级特效，整个创意产业的门槛将被彻底打破。

## 实操教程：四步让图片里的人开口说话

说了这么多，你一定想知道具体怎么操作。下面我分享一套完整的实操流程，教你如何让 Nano Banana 生成的照片里的人物真正“活”过来。

### 第一步：用 Nano Banana 生成基础图片

我用了之前的一个外国人形象，让他穿上西装坐在直播间。

> 提示词：让图片二的男人换上图片一的衣服，坐在直播间里直播

![](img/99334358c9ab465e1f7908fc25cf4f0a.png)

### 第二步：用必火 AI 让图片动起来

进入必火 AI 的文生数字人功能页面

![](img/367a13c584ec0ef2b07e45851e40d746.png)

> 网址：https://www.bihuoai.com/workspace/digital-human/text-to-digital-human

![](img/dd5146da635eab8cc40dc8f102cec6be.png)

1. 切换到“形象转视频”（让静态图片变成动态视频）

1. 上传刚才 Nano Banana 生成的图片

1. 选择动作幅度

1. 选择生成时长（建议10秒）

1. 点击生成视频

1. 视频生成完成后，点击"制作数字人"，快速克隆成数字人形象

这一步的关键是让静态图片拥有基础动态效果和口型变化能力。

### 第三步：让这个形象开口说话

在数字人制作界面：

![](img/07893cb3423e0739f29a56d9026f3717.png)

1. 选择刚才克隆好的形象

1. 为这个形象选择合适的声音（可以选择不同的音色和语调）

1. 输入让数字人讲的文案内容

1. 选择合适的数字人模型（建议超清4K，效果最好）

1. 点击生成视频，等待2-5分钟完成生成

1. 可以进入AI智能剪辑功能对生成的数字人视频进行快速剪辑

![](img/8a4bb913d5c86ad5a55889b066532bf6.png)

[外国人数字人视频.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/O1P2btG8ioukZxxrtEdcfGbdnNg)

![](img/4a85fd8d6bc1292fd773ad0e1c2b65ef.png)

[未命名视频.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UcAqbOxh1oDaUcxrLUVcr2lCnLf)

### 第四步：快速 AI 智能剪辑

在智能剪辑界面：

![](img/f470a24de6a361762171556215d48e4b.png)

1. 选择合适的剪辑模板（根据内容类型来选）

1. 填写视频标题

1. 添加背景音乐增强氛围

1. 点击开始智能剪辑视频

![](img/529c9422f96c6457e351fa4cb8e954cb.png)

模板 1

[f2a4232867cb209a2ab69328d0094f91.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ESnebFl2lodTFFxTlDYcnSYzn9b)

![](img/07cbfd98a82c46020dff71bef075d094.png)

模板 2

经过这四个步骤，一个完整的会说话的数字人视频就制作完成了。整个过程大约需要 10-15 分钟，但效果能达到专业水准。

### 解决了AI生成数字人形象的最大痛点

身为一名从事数字人工作多年的人，我一直头疼的就是 AI 画虚拟人物一致性问题。

以前要保持同一个人物在不同场景下的面部特征一致，需要大量的训练和调试。现在有了 Nano Banana，这个困扰我很久的问题终于得到了完美解决。

目前虽然它还不能完全控制图片比例，但这已经是时间问题了。也许明天，Google 就又会放出更强大的功能，我们拭目以待。

## 在哪里体验 Nano Banana？

看到这里，你肯定迫不及待想体验 Nano Banana 的强大功能了。好消息是，现在有多个平台都支持这个模型，有些还提供免费试用。

### Gemini（官方入口）

> **链接：**https://gemini.google.com/

这是 Google 官方提供的渠道，付费用户和免费用户都可以使用。界面简洁，操作直观，是体验 Nano Banana 最直接的方式。免费版本可能会有使用次数限制。

![](img/c1bda9580d9f0dd9e69b5150ad8b0032.png)

### Google AI Studio（官方入口）

> **链接：**https://aistudio.google.com/

这是面向开发者的平台，功能更全面，可以进行更复杂的模型调用和参数设置。想深度体验 Nano Banana 各种功能的用户，这里是最佳选择。

![](img/2dab2ab4be16d4d3293462099486cc59.png)

### Lovart（限时免费福利）

> **链接：**https://www.lovart.ai/zh/home

**强烈推荐！** 在 9 月 1 日之前，Lovart 提供 Nano Banana 模型的限时免费使用。界面友好，支持中文，对国内用户非常友好。想免费体验这个强大模型的用户，现在正是好时机。

平台自带丰富的预设模板和样式，配合 Agent 模式，新手也能快速上手，做出专业级图像效果。

![](img/4d9d9ee9487e0053ae4125e5f8f4f6ab.png)

![](img/d079561943e932d6477095602bfd6eea.png)

![](img/9b819be6bb5c70cb17d8fe19a269e8f9.png)

![](img/dac8190c0bf65ef3828ed33a18bff242.png)

### Higgsfield（会员畅用）

> **链接：**https://higgsfield.ai/image/nano_banana

Higgsfield 对会员用户的政策很优惠：只要是网站会员，一年之内可以无限制使用 Nano Banana 模型。需要大量使用图像编辑功能的用户，这是个很划算的选择。

平台界面专业，功能齐全，还提供了详细的使用教程和案例分享，适合专业创作者和设计师。

![](img/1a47265a39be76b877869de2bdd36749.png)

![](img/3571eca4dac05b0024ed8c86ce775b3a.png)

![](img/79b1ac0c985e6176f4519e17c8743391.png)

### Gemini 官方 API

> 使用 Gemini（也就是 Nano Banana）生成图片：

> https://ai.google.dev/gemini-api/docs/image-generation?hl=zh-cn

Gemini 能通过对话方式生成和处理图片。你可以用文字、图片，或者两者结合的方式向它发出指令，以前所未有的控制力来创建、修改和迭代视觉内容：

+   **文字生图**：根据简单或复杂的文字描述生成高质量图片。

+   图片+文字生图（编辑）：提供图片，并用文字提示添加、移除或修改元素、更改风格或调整色彩分级。

+   **多图合图（合成和风格迁移）**：使用多张输入图片合成新场景，或把一张图片的风格迁移到另一张图片上。

+   **迭代优化**：通过对话逐步优化图片，做细微调整，直到达到理想效果。

# Nano Banana 全能指南：Gemini 图像模型深度解析

## 高保真文本渲染

Nano Banana 能够精准渲染高保真文字，生成的图片里文字清晰好读、位置得当，非常适合制作徽标、图表以及海报等视觉素材。

## 文生图（图片生成）

下面这段代码展示了如何通过描述性提示词来生成图片。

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

AI 生成示例：一家以 Gemini 为主题的餐厅里，摆盘精美的纳米香蕉菜品。

## 图生图（图片修改）

如果你想对已有图片进行改造，可以上传用 base64 编码的图片。关于多图上传、大文件负载以及支持的 MIME 格式，请查阅图片理解页面。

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

AI 生成示例：一只正在吃香蕉的猫。

## 平台选择建议

不同使用场景下，可以参考以下推荐：

- 新手尝试：Loveart，免费且界面友好，上手门槛低。
- 偶尔使用：直接走 Gemini 官方渠道。
- 开发场景：Google AI Studio 是首选方案。
- 重度依赖：Higgsfield 会员服务性价比更高。

无论你选择哪个平台，Nano Banana 的核心能力都是相通的。想要真正驾驭这个强大工具，秘诀就在于多动手、多实验，不断尝试不同的提示词和组合方式。

## 100 个 Nano Banana 用法（附提示词）

这里收录了 Gemini-2.5-Flash-Image（也就是 Nano Banana）的图像生成与提示词合集。借助 Google 最前沿的图像生成模型，全面展示其在图片生成与编辑方面的先进能力，持续探索创意表达的新边界。

> https://github.com/JimmyLv/awesome-nano-banana

![](img/98b177ad6b05a80dcb2c7477807d1785.png)

![](img/a28943eea057c477f11408a39f47a137.png)

## 最后的想法

有人可能会问：这不就是又一个图像生成模型吗，有什么稀奇？

在我看来，Nano Banana 的意义远不止于此。

过去几年，AI 图像处理更像是一个“工具箱”：想生成图片用这个模型，修改照片得换那个，虚拟试衣又要另找一个，希望角色在不同场景中保持一致？那还得去寻找 LoRA 或自行训练模型。

Nano Banana 打破了这种格局。它像是一名全能选手，生成、编辑、虚拟试衣、图像融合……样样都能上手，效果也还不错。不再需要繁琐的工作流，也不必再去摆弄 ComfyUI，现在只需要一个模型，一句提示词就能搞定。

不过，这种变化对那些主打单一功能的创业公司来说，可能并不是好消息。比如专门做虚拟试衣的、做图像训练的，当 Gemini 自带这些能力时，用户还愿意掏钱购买你的“专业服务”吗？

这不只是一次技术迭代，更像是行业格局的重新洗牌。当一个工具能顶好几个工具使用时，整个市场的玩法都会随之改变，用户的预期也会水涨船高——既然你能做这件事，为什么不能做那件事？

总而言之，Nano Banana 可能仅仅是个开端，真正的变革还在后头。我们正站在一个新时代的门槛上——AI 创意工具的大一统时代已经到来。
