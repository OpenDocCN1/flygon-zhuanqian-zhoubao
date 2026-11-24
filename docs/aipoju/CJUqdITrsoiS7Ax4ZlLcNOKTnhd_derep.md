# 小红书AI美女矩阵揭秘：Flux工作流12小时实战拆解

> 来源：https://jrnoijjrwm.feishu.cn/docx/CJUqdITrsoiS7Ax4ZlLcNOKTnhd

我是行者，目前定居深圳。担任AI破局俱乐部联合创始人，兼任AI绘画行动营教练，特别感谢洋哥与破局平台。成为合伙人五个月以来，我的个人AIP在全网积累了三万AI粉丝，知识变现月收稳过万。

9月12日晚，我很荣幸作为洋哥孵化的IP，在洋哥直播间连麦，拆解个人IP如何从零到一。那场几千人同屏的直播，感受与以往完全不同。翻看评论区，发现圈外朋友对AI存在明显认知盲区：

第一，认知肤浅：很多人对AI的认识仅停留在表层，连数字人、AI视频、智能体、RPA等基础概念都模糊不清，更别提在AI时代搭建个人AIP、构建第二增长曲线。

第二，信息滞后：就像之前的老照片动起来，如今小红书上那些网红名媛（就连破局圈子里不少人也未必听闻），背后的信息差价值巨大，知情者正在悄悄变现。

本文就借L叔在小红书经营网红账号所背后的信息差切入，聊聊AI时代的认知升级。

## 一、信息差本身就是金矿

L叔的聊天记录近来在各大社群疯传，堪称现象级。他借助Flux生成极具真实感的女性形象，在小红书上布局矩阵账号。平台不仅未识别出AI痕迹，反而给予流量推荐，甚至让搜索页面被这类账号占据。目前他已运营超过1300个号，并将其出售给商家。![](img/54910ae068f59e2fdb04c7b533e387f4.png)

值得一提的是，我早在八月二十日就将Flux镜像分享到了段老湿的社群里。据我所知，目前主要由元峰老师在使用，他不仅开直播讲解Flux，还自行训练了人像Lora模型。元峰老师的执行力与敏锐度令人钦佩。![](img/cb44c82bfb4d2e024d3c836c91829047.png)

直到最近，小红书上的矩阵美女账号引起广泛关注，不少不玩AI绘画的人也来找我请教。一旦提到用Flux得学ComfyUI工作流，很多人就自己打退堂鼓了。这本身就是个致命的信息差。事实上，ComfyUI的发展已大幅降低入门门槛，早已不是只有极客或高级玩家才能触及的工具。

这让我想起上周六深圳破局线下分享会的场景，现场不少人也问我：没有SD基础，也没有高性能电脑，还能上手ComfyUI吗？![](img/d802a59d845cc3f85684373246e0bc32.png)

如今的ComfyUI已经进化很快。除了传统的本地部署（需要高性能电脑并配置调试环境），用户还可以选择在线出图（如哩布平台），或租用云端服务器（例如仙宫云、揽睿等）。开发者甚至能将ComfyUI工作流直接封装成小程序供大众使用。对于完全不懂SD或ComfyUI的新手来说，完全可以直接调用他人搭建好的工作流来生成图片。

再分享一个值得关注的信息差：破局AI绘画行动营七月开启的第二期，主讲的正是ComfyUI工作流。作为行动营的教练，我搭建的破局行动ComfyUI云端镜像（内置工作流与模型）供学员使用，加载即可上手，几乎没有使用限制。（注：七月份的镜像已销毁）![](img/84cb59f2abe0b9b2376a75ca2466fe3d.png)

所以，这次破局行动营，不参加真的会亏大了。

## 二、Flux：AI绘画的新王者

到这里，大家一定很好奇Flux到底是什么。接下来我就为大家科普一下Flux，以及利用Flux工作流可以做些什么。如果你已经是ComfyUI老用户，或是曾经上手过Flux，这部分可以跳过不看。

### 1、Flux 是什么

时间回到今年三月底，Stability AI因资金链紧张及运营压力陷入内部动荡，联合创始人被迫离职，核心成员Robin也选择退出。沉默四个月后，原Stable Diffusion团队重新出发，推出了开源的文本生成图像模型FLUX.1，在多项指标上超越了Midjourney和DALL-E。背后的新兴黑马公司Black Forest Labs已获得三千两百万美元融资。![](img/264f644eea66c2b64dbfb8c4ce39bb98.png)

四个月后，Robin公布新的创业计划，创办了Black Forest Labs。八月一日，该公司正式发布FLUX.1图像生成模型。官方博客表示，该模型在图像细节表现、指令遵循程度、风格多样性以及场景复杂度等方面均处于行业领先地位。官网公布的ELO评分显示，FLUX.1已高于Midjourney-V6.0与Stable Diffusion3-Ultra。官网地址：https://blackforestlabs.ai/![](img/6af8b786c3b24ba83bbf729a303cc1d0.png)

### 2、FLUX 的核心优势

既然评价如此之高，FLUX究竟有何过人之处？我们来看具体的优势：

- **画质显著提升**：FLUX能够输出更高分辨率的惊艳视觉效果，并且支持直接绘制各种自定义比例的图片。在美学ELO评分上，FLUX在诸多方面已经超越了SD3与MJ6。

- **人体结构更精准，逼真度更高**：FLUX在直接生成完美手指和脚趾方面表现接近完美，大幅降低了多指或畸形的概率。通俗地说，生成的手和脚不再容易出现变形，比如多出来手指或手指不足的情况。

- **英文文字渲染精准，复杂指令处理能力强**：FLUX能够精确呈现英文文字，并准确执行复杂的提示词，展现出卓越的处理能力。

对于初学者来说，简单总结就是：生成的图片更好看，分辨率更高，人物的手脚不再容易出错。![](img/5600aa6fc3348523e13d158ce5d60aa1.png)

## 三、Flux 实战案例分享

接下来介绍几个Flux常见的应用场景。

### 1）新闻女孩：从静态图到数字人视频

FLUX曾在推特上引发一场“真人”TED演讲的热潮，热度迅速飙升。该案例使用FLUX Dev生成图片，再配合Runway Gen3制作视频，生成的数字人口播已经难以分辨真假，极大地推动了FLUX的广泛认知。而这一切，只需使用最基础的FLUX工作流即可实现。下面我就教大家如何复刻。![](img/884840898b8f14d69548b3159ae265ba.png)

**如何打开工作流：**

工作流名称：flux1-dev.json

**使用步骤：**

1. 加载flux1-dev.json工作流，并选择模型（显存较低可选用FP8模型，目前最为常用）

2. 输入英文提示词，设置好参数，并调整图片生成比例（可选1024×1024或1024×1536）

3. 点击运行，等待图片生成

>

> 1. 模型存放路径：ComfyUI\models\unet

> 2. 工作流文件与模型可在文末网盘下载

![](img/e32730a92f0d32038e4c4e3c5c4a9100.png)

**新闻女孩案例提示词（示例）：**

> 英文提示词：

> A confident young Chinese woman captured mid-speech on stage, long black hair cascading down her back, expressive face with a subtle warm smile. Her sharp green eyes reflect intelligence as she gestures with her left hand, wearing a delicate silver ring on her pinky. She holds a sleek black microphone in her right hand, speaking passionately. Dressed in a fitted uniform adorned with intricate shimmering patterns that catch the light. A green lanyard with multiple badges and logos hangs around her neck, with "AIGC" clearly visible. Behind her, a blurred background shows a white banner with logos and text, indicating a professional conference setting. The scene is vibrant and dynamic, capturing live presentation energy. Her poised demeanor and charming smile convey intelligence, confidence, and subtle allure.

> 中文：

> 一位自信的年轻中国女性在舞台上演讲，长长的黑发垂在背后，表情丰富的脸上带着一抹微妙而温暖的微笑。她锐利的绿眼睛闪烁着智慧光芒，左手做手势，小指上戴着精致的银戒指。右手握着光滑的黑色麦克风，充满激情地演讲。她穿着合身的制服，上面装饰着精美闪亮的图案，捕捉光线。脖子上挂着绿色挂绳，上面有多个徽章和标志，醒目印着“AIGC”。身后模糊的背景显示带有标志和文字的白色横幅，暗示专业会议场景。整个画面充满活力与动感，捕捉现场演示能量。她沉稳的举止和迷人的微笑传达出智慧、自信与微妙的魅力。

**生成效果：** ![](img/1b10e417b755ed547c5b49d782ea7eed.png) 用Flux出图已经足够逼真。以前AI作图一眼就能看出来，如今AI生成的图片，就算仔细看十分钟也不一定能看出是人工智能做的。（当然，前提是要先把偶尔出现的瑕疵图筛选掉）

**转化为视频：** ![](img/e91a9502c14803a8d8fb0fd94b1a77bb.png) 输入提示词：“一位女士在交谈时面带微笑，谈话时还用手比划着。”（该提示词由元峰老师提供）

**可灵生成的视频如下：** ![](img/70a3f980211926283d349363f917fc08.png) [高表现_一位女士在交谈时面带微笑_谈话时还用手比划着_.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HqoRbxgs7o1cvDxf2YncEeeanEb)

接下来还可以用飞影生成数字人。（由于我未为飞影充值，此步骤无法演示）。![](img/4e1c151ce41e46f10c3330542d5af814.png)

### 2）小红书名媛：Lora 工作流实操

L叔在小红书上取得惊人成绩的工作流，是基于Flux制作的“小红书网红制造机”。与刚才介绍的新闻女孩案例相比，这种制作方法稍微复杂一些，既能绕过小红书的AI检测，又能让人肉眼难以分辨是AI生成的。

具体做法是在标准工作流的基础上更换Flux模型，加入人脸Lora，并叠加一些滤镜（例如细节增强_Detail、美颜Lora），就能呈现出不同的视觉效果。当然，AI生成的图片偶尔仍会出现手部问题，后期仍需添加修手、修脸等节点进行处理。

各位读者也不要误以为看完这篇文章就能完全复刻L叔的效果，他的工作流一直在不断迭代和优化之中。

接下来，我将以一个基础工作流加载Lora的案例来示范。

**如何打开工作流：**

工作流名称：FLux-lora工作流

**使用步骤：**

1. 加载FLux-lora工作流

2. 选择好Lora模型，并设定好相关参数

3. 输入英文提示词，并调整图片生成比例（可选1024×1024或1024×1536）

4. 点击运行，等待图片生成

>

> 1. 模型存放路径：ComfyUI\models\unet

> 2. Lora存放路径：ComfyUI\models\loras

> 3. 本次演示使用的Lora为：清一色高级西装_v1.0 Lora

使用这个工作流，只需更换模型和Lora，即可生成逼真且面部各异的写真图片。

![](img/c8f4167ae0a07a2410a849253134c41c.png)

**提示词示例：**

第一组：

> 英文提示词：

> A person dressed in pink and white cycling gear, including a jersey, shorts, and a helmet, sitting on a red bicycle. The background shows a field with trees, suggesting a rural or semi-rural area due to the open space and trees. The person wears sunglasses and has long hair, indicating that cycling is being pursued as a sport or recreational activity.

> 中文：

> 这是一张穿着粉白色骑行装的人的照片，装备包括运动上衣、短裤和头盔。此人骑在一辆红色自行车上，背景是一片点缀着树木的田野。此人佩戴墨镜，留着长发。考虑到开阔的空间和周围的树木，环境看起来像是农村或半农村地区。这套骑行服表明此人将骑行当作一项运动或休闲活动。

![](img/fc02dca02350a1e0440471407c57e0ba.png)

第二组：

> 英文提示词：

> A high-resolution photo of a young Asian woman standing outdoors on a sunny beach. She has long straight dark brown hair and fair skin. She wears a fitted light grey short-sleeve top with a square neckline and a high-waisted grey pencil skirt, highlighting her slender figure. Her outfit is stylish and modern, with a minimalist aesthetic. She carries a small tan leather handbag over her left shoulder, and her right hand makes a peace sign, adding a playful touch to her expression. The background reveals a tranquil beach scene with a clear blue sky and gentle waves lapping the shore. A tall palm tree with a smooth trunk stands to her left, and a row of white lounge chairs with cushions is positioned behind her. The beach is sandy, and a few distant figures are seen enjoying the sun and the water. The overall mood is relaxed and serene, capturing a moment of leisure and enjoyment.

> 中文：

> 一张高分辨率照片，年轻亚洲女性站在阳光明媚的海滩上。她有一头长直的深棕色头发，肤色白皙。她穿着合身的浅灰色短袖方领上衣，搭配高腰灰色铅笔裙，凸显苗条身材。整体造型时尚现代，极简风格明显。她左肩挎着一个小巧的棕色皮包，右手比出和平手势，为表情增添几分俏皮。背景是一片宁静的海滩景色：湛蓝天空下，轻柔的海浪拍打着海岸。她左侧有一棵树干光滑的高大棕榈树，身后摆放着一排带靠垫的白色躺椅。海滩是沙质的，远处能看到几个人正在享受阳光和海水。整体氛围轻松平静，捕捉到了休闲惬意的瞬间。

![](img/b2c391091e07396b237224b8950b13f3.png)

> 英文提示词：

> A street photograph captures a person standing outdoors. In hand, they carry a pink teddy bear and a water bottle. Attire consists of a white dress layered with a black cardigan, hair falling in loose waves. A watch sits on the left wrist. Behind them lies a neighborhood setting with homes and a street-parked car. Overcast skies hint at cloudy weather. The subject seems to be posing, giving the shot a laid-back, easygoing vibe.

>

> 中文：

> 街头照片中，一名人士站立路边，手提粉色泰迪熊与一瓶水。身穿白色连身裙，外披黑色开衫，头发自然垂散成松散卷发；左腕挽有腕表。背景为居民社区，可见房屋与路边停放的汽车，天空阴云密布，似阴天将至。模特似在为镜头摆姿势，全画面氛围轻松惬意。

![](img/65eb580d7920dd5c47b90ef705271f56.png)

先聊聊提示词从哪里来。途径之一：进入哩布、吐司或 C 站等平台，打开模型或 LoRA 详情页，作者通常会公开提示词，直接复制使用即可。

![](img/226721457ecb4ec678c8ea6729b299e5.png)

途径之二：借助工具做反向解析。这类工具不在少数，常见的有 SD、WD14，以及下文要介绍的工具。

![](img/882c3935eba3ec670df0933fd0581e18.png)

途径之三：通过工作流反推提示词。推荐 Joy_caption 插件，它目前是提示词反推效果最佳的插件。

![](img/dbf5f5b4656b55f6ba27356b3c41d0e8.png)

除了这些基础手段，还有进阶玩法，例如图生图流程、基于 WD14 的提示词反推节点、大模型反推，以及 IP-Adapter 风格迁移等。

### 三）Flux 风格的模型与 LoRA 风格库

前文所述基于 FLUX 训练的模型与 LoRA，可在哩布等线上平台获取。FLUX 生态目前十分成熟，众多创作者制作了各类风格与类型的 LoRA。操作很简便：在工作流中更换 LoRA，即可输出不同风格的模特，御姐、萝莉等尽在其中。

![](img/c869c66cde9c58caab705630e33db84c.png)

墨幽随拍-F.1_v1 模型生成的示例图：

![](img/467dd6373959badab86365a866c6a3a5.png)

接下来是调用不同高级西装 LoRA 生成的图片组：

**具体操作步骤：**

1. 在模型或 LoRA 详情页，选中心仪作品，点击“一键生图”即可在线出图。
2. 进入打开的在线 ComfyUI 工作流页面，点击右上角“开始生图”。
3. 若需调整提示词，在提示词输入框填入修改后的英文内容。
4. 点击“开始生图”后稍作等待，图片即可生成；生成完成后，也能在哩布图库里找到所有作品。

![](img/6918ba091da89d9a34e8b83fe4af9da9.png)

![](img/ebfd5e5cf00cb33e5c14c4ba85a327ef.png)

![](img/324c58e09cd5f3b6bd7d003ee6158cc1.png)

另一种方式是把模型和 LoRA 下载到本地 ComfyUI 对应文件夹，具体操作可参考前文“新闻女孩”和“小红书”两个章节。

### 四）换脸节点方案

有朋友咨询，FLUX 工作流能否实现换脸效果。行者实际测试了多个工作流，效果都不尽如人意。目前 ComfyUI 尚未适配 instantid 或 PuLID 换脸插件。不过，下面介绍两种可行的替代方案。

#### PuLID 在线换脸

PuLID 换脸插件现已支持在线使用，访问其官方网站即可一键生成图片（目前尚未适配 ComfyUI，并且有使用次数限制）。

![](img/ce7e6f8361b3ff88fe572f4d6d985fb6.png)

FLUX PuLID 在线体验地址：https://huggingface.co/spaces/yanze/PuLID-FLUX

![](img/4c420393dd9019b0462fdd07c42b78d0.png)

我亲自测试了一下，左侧是原始模特照片，右侧是 AI 生成的结果，整体效果相当不错。

![](img/600932417f1fbb9476978fd0ece97e15.png)

![](img/545799e677a1d001f26eec845497413b.png)

接下来另一组人物测试，这次采用 PuLID 默认的“神仙姐姐”作为模特参考：

> 提示词：This image shows a person dressed in a pink and white cycling kit, consisting of a jersey, shorts, and a helmet. They are seated on a red bicycle, with a tree-filled field visible in the background. The individual wears sunglasses and has long hair. The environment looks rural or semi-rural, evidenced by the open space and surrounding trees. The attire indicates the person is cycling for sport or leisure.

![](img/6c4b945960904ff5712cc55d00b25d7f.png)

再附一段提示词示例：

> 提示词：A high-resolution photo captures a young Asian woman standing inside. She has a slim build and fair complexion, with long straight dark brown hair flowing over her shoulders. Her features are refined, featuring large almond-shaped eyes highlighted by light makeup and a full smile with pink lips. She is wearing a fitted lavender dress that accentuates her hourglass silhouette, with slender spaghetti straps and a plunging V-neck.

> She holds a small decorative folding fan with a floral pattern in her hands, lending an elegant touch. Her nails are manicured, and her makeup is understated, emphasizing the eyes and lips. Behind her is a rich red rose wall mural, crafting a romantic atmosphere. The location seems to be a cozy, dimly lit café or lounge, with wooden tables and chairs visible on the right, and warm fairy lights providing a gentle glow. The composition is elegant and intimate, centered on the subject’s calm and confident presence.

目前字节 PuLID 体验次数有上限，生成到第五张图就会报错。若想继续使用，只能多注册几个账号来薅算力。

从实际效果来看，自行训练的 Flux LoRA 自然更好。不过训练 LoRA 门槛较高，足以劝退大多数人。使用 Flux PuLID 做一致性风格迁移能否满足需求，还得自行评估。

当然，我们依然期待 PuLID 尽快支持 ComfyUI 调用，那样就能在节点中自由添加 LoRA、ControlNet 模型、放大、修复等功能。

#### 黑神话进化换脸工作流

还有一个更简单的办法，就是使用 B 站 UP 主“二狗子”的黑神话工作流，这本质上是一个进化版的换脸工作流。

> **使用说明：**

1. 加载“黑神话工作流”.json 文件，默认模型已预设，下载后放入本地模型文件夹。
2. 上传参考图片，接着上传人脸图片。
3. 点击运行，等待图片生成。

> 模型存放路径：ComfyUI\models\checkpoints
> 黑神话工作流及模型可在文末网盘下载。

![](img/aa806806eab4293a60e3e922c5a71b8b.png)

以下是生成效果图：

![](img/6e1bc89f9f8542df96c9e2ebc0a84489.png)

### 五）训练专属脸部 LoRA

当然，如果你追求更高，想要独家模特，不妨自己训练一个 LoRA——就连元峰老师都能亲手“出结婚证”了。

Xlabs 已经推出了基于 FLUX 的 LoRA 模型训练脚本，哩布上看到的那些脸模，实则皆是创作者自行训练的成果。

![](img/6568284098c85f3bcfad2a9b88d4576e.png)

下面是行者昨日训练的小红书网红 LoRA：

该模型基于小红书网红数据集训练而成。

训练 FLUX 涉及的技术难点较多，相关教程将在日后完善后再发布。

![](img/18dd524637864b08256a778b3bbff3d6.png)

![](img/c919bc048e4525619b7735b87f3550f0.png)

## 六、Flux 使用全攻略

先简单科普一下 ComfyUI。FLUX 模型的主要使用方式是 ComfyUI（当然 SD webUI 也可以）。

ComfyUI 是一款基于节点流程的 Stable Diffusion AI 绘画工具，你可以把它理解为融合了 Stable Diffusion 功能的 Substance Designer，将绘画流程拆分为各个节点，从而实现更精准的工作流定制和更好的可复现性。（当然，节点式工作流也提高了一定的上手门槛。）

![](img/012a632c300dbdfe087d4f0ad3bb9fe5.png)

想深入了解的朋友，可以查看我在星球发布的精华帖《ComfyUI 知识宝典：新手入门和使用教程》，或者参考破局行动 AI 绘画行动营的手册。

https://t.zsxq.com/HuHxq（文章链接）

### 一）官方在线体验

想知道如何使用 FLUX.1？最便捷的方式是在开源平台 Replicate 上体验。

Black Forest Labs 官网：https://blackforestlabs.ai。

**在线体验入口：**

+   专业版：https://replicate.com/black-forest-labs/flux-pro

+   开发者版：https://replicate.com/black-forest-labs/flux-dev

+   快速版：https://replicate.com/black-forest-labs/flux-schnell

体验汇总地址：https://replicate.com/black-forest-labs

官方三个版本均提供了在线体验环境。

![](img/d40afb2ef579f33dca82967f408afb34.png)

以 FLUX-dev 开发版为例，打开页面后，输入提示词，选择分辨率，点击运行，大约 1 分钟就能得到生成的图片。

![](img/2143b724a524061ee1d88b937e7802a0.png)

### 二）在线平台操作

LIBLIB 平台也提供 FLUX.1 的在线工作流，内置模型，使用时点击“一键运行”即可。

哩布上已有多位开发者发布 FLUX 在线工作流，可在工作流区域选用。

https://www.liblib.art/workflows

![](img/a2b33d97e46c05cf6b8c1d689bfa9af0.png)

打开工作流页面后，输入提示词，点击右上角的“开始生图”即可使用。（普通用户每天会获得一定的生图额度，哩布会员生成速度会更快。）

![](img/12d54a21586da6a3ce65b9a730881946.png)

### 三）云服务器部署

使用 ComfyUI 工作流时，常会遇到插件安装、模型下载等问题。创作者或平台方可以在云端部署 ComfyUI 镜像包，用户租用云平台服务器后，即可调用平台的显卡资源和已部署好的工作流。

![](img/611ba5bc196e40c8aa417d2f942b854d.png)

![](img/5db87e40dc15e683db9b9496f459d73b.png)

以 7 月份的破局行动营为例，就是使用行者部署的镜像。打开镜像后，模型、LoRA 和工作流均已内置，开箱即用。一小时只需两块多，就能体验 4090 24G 显卡出图的快感。

![](img/cc25d79237f87d984fc1b21a1ba886ef.png)

### 四）本地安装指南

ComfyUI 本地安装主要有两种方式：下载官方纯净版，或者使用整合包（例如葉 aaaki 大神、Blender 无限圣杯等）。官方纯净版不包含插件和模型，环境更稳定；整合包则内置常用插件和基础模型，安装与升级都更方便。

本地运行 ComfyUI 的硬件要求：Windows 系统，NVIDIA 显卡，显存 6GB 及以上。

![](img/228727c492ea166d69da8b731e87d121.png)

ComfyUI 最新版本现已支持 FLUX 模型，只需将 ComfyUI 升级到最新版本即可使用。

ComfyUI 官方文档：https://comfyanonymous.github.io/ComfyUI_examples/flux/

GitHub 地址： https://github.com/black-forest-labs/flux

![](img/2f69c265cbfb2bcc83ebe7514d118fa8.png)

## 七、AIP：左手 AI，右手 IP

最后，回到本文核心主题。

拥抱 AI 是当下必须走的道路。

“覆巢之下，无完卵”，这并非你个人的问题，在大环境下，每个人都面临困难。

因此，对我们而言，最正确的做法是拥抱 AI，开启自己的 AIP 之路，构建第二曲线。

以小红书网红名媛项目为例，L 叔的主要模式是出售账号。

但对我们其他人来说，仍需认真思考 FLUX 与 ComfyUI 工作流如何结合到实际业务场景中，例如摄影、电商、数字人等领域。

行者认为最正确的姿态是：左手 AI，右手 IP。

![](img/be4f890e920f1b566e5a2a3fbc72ba38.png)

在 AI 领域，主要有三条发展路径：

第一，职场 + AI。利用 AI 提升自身职场核心竞争力。未来几年，你的职场竞争力需要高于竞争对手，比如我提到的 RPA 工程师案例，我们公司有专门的 RPA 工程师，收入不错，职位也很稳定。

第二，建立自己的 AIP，发展第二曲线。在公域平台输出内容，打造专业形象，用内容和价值吸引受众，积累私域流量后，IP 叠加专业优势，爆发力会非常强大。

第三，搞钱路线。参加破局行动营，研读精华贴和风向标，里面有许多赚钱商机，抓住其中一个，轻松赚回十倍的门票费用。

找到适合自己的 IP 项目方向，项目等于流量，流量等于产品，产品等于收益，左手项目，右手 IP，这也是一个完整的闭环。

职场之外，哪怕只赚一块钱也是多赚的。用副业收入去旅行、给父母买礼物、消费享受，感觉完全不同。

## 八、躬身入局，实战出真知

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

## 九、资料与资源分享

FLUX 模型及工作流：

链接： https://pan.baidu.com/s/14SQpi0PIMNROnjD-kKKLdg?pwd=9c38 提取码：9c38

黑神话模型及工作流：

链接： https://pan.baidu.com/s/1iu5ddZzBC3o9VKdX9ArmEg?pwd=vi54 提取码：vi54

关于我

先做个简单的自我介绍👇

我是行者，AI破局初创项目的合伙人，IP定位锁定在AI绘画视频领域。

日常创作主要聚焦三个方向：ComfyUI工作流玩法、AI视频制作，以及AI绘画创作。