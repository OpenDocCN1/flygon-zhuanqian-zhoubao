[PRE0]

英文提示词：

这是一张街头人像照片。人物手持粉色泰迪熊与一瓶水，身着白色连身裙，外搭黑色开衫，头发松散地披散成波浪卷，左腕戴着手表。背景为住宅区，可见房屋和路边停放的汽车，天空阴沉，似乎是阴天。人物正在摆姿势拍摄，整体氛围休闲放松。

中文：

这是一张在街道上拍摄的人像照片。主体手持粉红色泰迪熊和一瓶水，着白裙配黑开衫，发丝松散卷曲，左手腕上戴着手表。背景为住宅街区，有房屋和路边停车，天气阴沉，似乎是多云天。人物正在摆姿势拍照，整体感觉休闲放松。

[PRE1]

先聊聊提示词从哪里来。渠道之一是访问哩布、吐司或 C 站等平台，在模型或 LoRA 详情页，作者通常会附带提示词，直接复制使用即可。

[PRE2]

另一种思路是通过工具“反向解析”提示词。市面上这类反推工具不少，常见的有 SD、WD14，还有下文将要介绍的这个工具。

[PRE3]

第三条路径是利用工作流来反推提示词。以 Joy_caption 插件为例，它目前被认为是反推提示词效果最好的插件之一。

[PRE4]

除此之外，还有一些进阶手段，例如图生图工作流、基于 WD14 的提示词反推节点、大模型反推，以及 IP-Adapter 风格迁移等。

### 三）Flux 风格的模型和 lora

前面提到的基于 FLUX 训练的模型和 LoRA，可以在哩布等线上平台获取。FLUX 生态目前已比较成熟，众多创作者制作了不同风格和类型的 LoRA。操作上很简单：在工作流里更换 LoRA，就能生成不同风格的模特，无论是御姐还是萝莉，统统都能满足。

[PRE5]

下面是用墨幽随拍-F.1_v1 生成的示例图：

[PRE6]

接下来是使用不同高级西装 LoRA 生成的一组图片：

**操作步骤如下：**

1. 在模型或 LoRA 页面中，挑中满意的作品后，点击“一键生图”即可在线出图。

2. 进入打开的在线 ComfyUI 工作流页面，点击右上角的“开始生图”。

3. 若需调整提示词，在提示词输入框填入修改后的英文内容。

4. 点击“开始生图”后稍作等待，图片即可生成；生成完成后，也能在哩布图库里找到所有作品。

[PRE7]

[PRE8]

[PRE9]

另一种方式是将模型和 LoRA 下载后，放入本地 ComfyUI 的对应文件夹中，具体可参考前文“新闻女孩”和“小红书”两个章节。

### 四）换脸节点

不少朋友咨询，FLUX 工作流能否实现换脸效果。行者测试了多个工作流，效果都不尽如人意。目前 ComfyUI 尚未支持 instantid 或 PuLID 换脸插件。不过，下面介绍两种可行的替代方案。

#### PuLID 换脸

PuLID 换脸插件现已支持在线使用，访问其官方网站即可一键生成图片（目前尚未适配 ComfyUI，并且有使用次数限制）。

[PRE10]

FLUX PuLID 在线体验地址：https://huggingface.co/spaces/yanze/PuLID-FLUX

[PRE11]

我亲自测试了一下，左侧是原始模特照片，右侧是 AI 生成的结果，整体效果相当不错。

[PRE12]

[PRE13]

再来一组人物测试，这次采用 PuLID 默认的“神仙姐姐”作为模特参考：

> 提示词：This is an image of a person wearing a pink and white cycling outfit， which includes a jersey， shorts， and a helmet。 The person is sitting on a red bicycle, and there's a field with trees in the background. The person is wearing sunglasses and has long hair. The setting appears to be a rural or semi-rural area, given the open space and the presence of trees. The cycling outfit suggests that the person is engaged in cycling as a sport or recreational activity

[PRE14]

再附一段提示词示例：

> 提示词：This is a high-resolution photograph featuring a young Asian woman standing indoors。 She has a slender physique and fair skin, with long, straight, dark brown hair cascading over her shoulders. Her facial features are delicate, with large, almond-shaped eyes accentuated by subtle makeup, and a full, pink-lipped smile. She wears a form-fitting, lavender-hued dress that highlights her hourglass figure, featuring thin spaghetti straps and a low V-neckline.

> In her hands, she holds a small, decorative folding fan with a floral design, adding a touch of elegance to her appearance. Her nails are manicured and her makeup is subtle, with a focus on her eyes and lips. The background consists of a rich, red rose wall mural, creating a romantic ambiance. The setting appears to be a cozy, dimly lit café or lounge, with a wooden table and chairs visible to the right, and a warm, ambient lighting from fairy lights adding a soft glow to the scene. The overall composition is elegant and intimate, with a focus on the subject's serene and confident demeanor.

目前，字节 PuLID 体验有使用次数限制，出到第五张图就报错了。如果要继续使用，那得多注册几个账号来薅算力了。

从使用效果来说，肯定是没有自己训练的 Flux lora 效果要好。但是比较训练 lora 是一个技术活，足以难住大部分人。使用 Flux PuLID 一致性风格迁移，是否能满足需求，那得自己评估了。

当然，我们还是期待 PuLID 能早点支持 ComfyUI 调用，这样就能在节点中自己添加 lora，ControlNet 模型，放大，修复等节点。

#### 黑神话工作流

另一个更简单的办法是使用 B 站 UP 主“二狗子”的黑神话工作流，这本质上是一个进化版的换脸工作流。

> **使用说明：**

1. 加载“黑神话工作流”.json 文件，默认模型已预设，下载后放入本地模型文件夹。

2. 上传参考图片，接着上传人脸图片。

3. 点击运行，等待图片生成。

> 模型存放路径：ComfyUI\models\checkpoints
> 黑神话工作流及模型可在文末网盘下载。

[PRE15]

以下是生成效果图：

[PRE16]

### 五）炼制专属脸模

当然，如果你追求更高，想要独家模特，不妨自己训练一个 LoRA——就连元峰老师都能亲手“出结婚证”了。

Xlabs 已经推出了基于 FLUX 的 LoRA 训练脚本，哩布上看到的那些脸模，实则皆是创作者自行训练的成果。

[PRE17]

下面是行者昨日训练的小红书网红 LoRA：

该模型基于小红书网红数据集训练而成。

训练 FLUX 涉及的技术难点较多，相关教程将在日后完善后再发布。

[PRE18]

[PRE19]

## 六、Flux 使用方法

先简单科普一下 ComfyUI。FLUX 模型的主要使用方式是 ComfyUI（当然 SD webUI 也可以）。

ComfyUI 是一款基于节点流程的 Stable Diffusion AI 绘画工具，你可以把它理解为融合了 Stable Diffusion 功能的 Substance Designer，将绘画流程拆分为各个节点，从而实现更精准的工作流定制和更好的可复现性。（当然，节点式工作流也提高了一定的上手门槛。）

[PRE20]

想深入了解的朋友，可以查看我在星球发布的精华帖《ComfyUI 知识宝典：新手入门和使用教程》，或者参考破局行动 AI 绘画行动营的手册。

https://t.zsxq.com/HuHXo（文章链接）

### 一）官方在线体验

想知道如何使用 FLUX.1？最便捷的方式是在开源平台 Replicate 上体验。

Black Forest Labs 官网：https://blackforestlabs.ai。

在线体验入口：

+ 专业版：https://replicate.com/black-forest-labs/flux-pro

+ 开发者版：https://replicate.com/black-forest-labs/flux-dev

+ 快速版：https://replicate.com/black-forest-labs/flux-schnell

体验汇总地址：https://replicate.com/black-forest-labs

官方三个版本均提供了在线体验环境。

[PRE21]

以 FLUX-dev 开发版为例，打开页面后，输入提示词，选择分辨率，点击运行，大约 1 分钟就能得到生成的图片。

[PRE22]

### 二）在线平台使用

LIBLIB 平台也提供 FLUX.1 的在线工作流，内置模型，使用时点击“一键运行”即可。

哩布上已有多位开发者发布 FLUX 在线工作流，可在工作流区域选用。

https://www.liblib.art/workflows

[PRE23]

打开工作流页面后，输入提示词，点击右上角的“开始生图”即可使用。（普通用户每天会获得一定的生图额度，哩布会员生成速度会更快。）

[PRE24]

### 三）云服务器使用

使用 ComfyUI 工作流时，常会遇到插件安装、模型下载等问题。创作者或平台方可以在云端部署 ComfyUI 镜像包，用户租用云平台服务器后，即可调用平台的显卡资源和已部署好的工作流。

[PRE25]

[PRE26]

以 7 月份的破局行动营为例，就是使用行者部署的镜像。打开镜像后，模型、LoRA 和工作流均已内置，开箱即用。一小时只需两块多，就能体验 4090 24G 显卡出图的快感。

[PRE27]

### 四）本地部署

ComfyUI 本地安装主要有两种方式：下载官方纯净版，或者使用整合包（例如葉 aaaki 大神、Blender 无限圣杯等）。官方纯净版不包含插件和模型，环境更稳定；整合包则内置常用插件和基础模型，安装与升级都更方便。

本地运行 ComfyUI 的硬件要求：Windows 系统，NVIDIA 显卡，显存 6GB 及以上。

[PRE28]

ComfyUI 最新版本现已支持 FLUX 模型，只需将 ComfyUI 升级到最新版本即可使用。

ComfyUI 官方文档：https://comfyanonymous.github.io/ComfyUI_examples/flux/

GitHub 地址：https://github.com/black-forest-labs/flux

[PRE29]

## 七、AIP：左手 AI、右手 IP

最后，回到本文核心主题。

拥抱 AI 是当下必须走的道路。

“覆巢之下，无完卵”，这并非你个人的问题，在大环境下，每个人都面临困难。

因此，对我们而言，最正确的做法是拥抱 AI，开启自己的 AIP 之路，构建第二曲线。

以小红书网红名媛项目为例，L 叔的主要模式是出售账号。

但对我们其他人来说，仍需认真思考 FLUX 与 ComfyUI 工作流如何结合到实际业务场景中，例如摄影、电商、数字人等领域。

行者认为最正确的姿态是：左手 AI，右手 IP。

[PRE30]

在 AI 领域，主要有三条发展路径：

第一，职场 + AI。利用 AI 提升自身职场核心竞争力。未来几年，你的职场竞争力需要高于竞争对手，比如我提到的 RPA 工程师案例，我们公司有专门的 RPA 工程师，收入不错，职位也很稳定。

第二，建立自己的 AIP，发展第二曲线。在公域平台输出内容，打造专业形象，用内容和价值吸引受众，积累私域流量后，IP 叠加专业优势，爆发力会非常强大。

第三，搞钱路线。参加破局行动营，研读精华贴和风向标，里面有许多赚钱商机，抓住其中一个，轻松赚回十倍的门票费用。

找到适合自己的 IP 项目方向，项目等于流量，流量等于产品，产品等于收益，左手项目，右手 IP，这也是一个完整的闭环。

职场之外，哪怕只赚一块钱也是多赚的。用副业收入去旅行、给父母买礼物、消费享受，感觉完全不同。

## 八、躬身入局，把手弄脏

有句老话：明白了很多道理，却依然过不好。

AI 的机会依然巨大，但真正进入 AI 圈层的人其实还很少。

许多人自认为是小白，没有技能，害怕学不会。

把大量时间花在内耗上，却迟迟没有行动。

在此，要特别感谢破局，它教会我们祛魅，指明了行动路径。

已经加入破局的朋友，请投身 AI，用最快的速度建立起自己的元能力。

只要认真参加行动营，找准定位，聚焦一个垂直领域，深耕三个月，你就能成为行业高手。

从用户需求和用户价值出发，输出自己的产品和服务，AIP 就能跑通。

最后，衷心感谢洋哥，感谢破局。

洋哥搭建的破局生态体系，为我们提供了快速破圈的机遇。

在 AI 时代，让我们一起创富。

## 九、资料分享

FLUX 模型及工作流：

链接： https://pan.baidu.com/s/14SQpi0PIMNROnjD-kKKLdg?pwd=9c38 提取码：9c38

黑神话模型及工作流：

链接： https://pan.baidu.com/s/1iu5ddZzBC3o9VKdX9ArmEg?pwd=vi54 提取码：vi54