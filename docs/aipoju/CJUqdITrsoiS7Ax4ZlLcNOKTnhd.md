# 爆肝 12 个小时：一文揭秘小红书嘎嘎乱杀的 Flux 工作流

> 来源：[https://jrnoijjrwm.feishu.cn/docx/CJUqdITrsoiS7Ax4ZlLcNOKTnhd](https://jrnoijjrwm.feishu.cn/docx/CJUqdITrsoiS7Ax4ZlLcNOKTnhd)

大家好，我是行者，现居深圳。AI 破局俱乐部初创合伙人， AI 绘画行动营教练。感谢洋哥，感谢破局，加入合伙人的 5 个月，个人 AIP 实现了全网 AI 3 万 AI 粉，知识付费月收入连续破万的小成绩。

很荣幸地在 9 月 12 号晚上，作为洋哥孵化出来的IP，在洋哥直播间连麦分享自己的IP怎么从0到1的。

抱着洋哥大腿上了几千多人场观的直播，感受真是完全不一样。看评论区，发现很多圈外的人对 AI 的认知差和信息差还是存在很大的思维盲区的：

1.严重的认知差：对于 AI 的认知是很肤浅的，最基础的 AI 应用都没概念（数字人、AI视频，智能体，RPA等），更不用说在 AI 时代建立自己的 AIP，构建第二曲线。

2.巨大的信息差：不用说之前的老照片动起来，像现在的小红书网红名媛（估计破局圈内也有好多人不知道），这种信息差的价值是很巨大的，知道的都在默默搞钱了。

今天这篇文章，借下 L 叔的小红书网红这个信息差，写一篇关于 AI 时代认知的文章。

## **本文目录**

>

> 第一章节：一个信息差价值成金

> 第二章节：Flux 案例分享（小红书名媛、新闻女孩、Lora 使用、一键 换脸等场景）

> 第三章节：Flux 4种 使用方法

> 第四章节：AIP：左手 AI、右手 IP

> 第五章节：躬身入局，把手弄脏=赚钱

本篇文章较长，文字 7066 字，图片内容较多，阅读时间大概 15 分钟，为了更好的阅读体验请前往飞书查阅。

https://jrnoijjrwm.feishu.cn/docx/CJUqdITrsoiS7Ax4ZlLcNOKTnhd?from=from_copylink

## 一、 一个信息差价值成金

L 叔的那个聊天记录火了，好多群都在转发。

他用 Flux 生成逼真美女，在小红书上做矩阵号，小红书没检测到是 AI，还给推流，把搜索页都占了。

养了 1300 多个号，卖给商家。

![](img/54910ae068f59e2fdb04c7b533e387f4.png)

其实，Flux 我做了个镜像，8 月 20 号我就在段老湿群里放出了。

貌似只有元峰老师在用，元峰老师还开了直播了讲 Flux，更是炼制了自己的人像 lora，元峰老师的执行力和敏感性着实让我佩服。

![](img/cb44c82bfb4d2e024d3c836c91829047.png)

直到昨天小红书的矩阵美女号，好多不玩 AI 绘画的也在问行者， 但是一问是 Flux 是要学 ComfyUI 工作流，很多人又被自己劝退了。

这又是一个要命的信息差。ComfyUI（AI） 发展到现在，入门门槛已经低很多了，ComfyUI 也不是之前那种极客、高端玩家才能玩得动的。

这跟周六深圳破局线下会议分享，现场好些人问行者，没有 SD 基础、没用好的电脑，能不能玩 ComfyUI 一样。

![](img/d802a59d845cc3f85684373246e0bc32.png)

ComfyUI 已经进化得很快了，现在除了本地部署（需配备高性能电脑+调试环境），已经可以在线使用（比如哩布在线出图）、和租赁云端服务器（仙宫云，揽睿等云平台），开发者更是可以直接将 ComfyUI 工作流部署成小程序供用户使用，不会 SD/ComfyUI 的小白用户，完全可以使用别人部署好的工作流来出图。

**再说一个值钱的信息差：**

破局 AI 绘画行动营，7 月份的破局行动已经是第二期 教 ComfyUI 工作流了，行者是行动营教练，很多小伙伴用

我搭好的破局行动 ComfyUI 云端镜像（内置了工作流和模型），简单加载即可使用，完全没有那么多的使用限制。（7 月份的破局行动镜像已销毁）

![](img/84cb59f2abe0b9b2376a75ca2466fe3d.png)

这次破局行动营，谁不报谁吃亏。

## 二、Flux AI 绘画新王者

这个时候，很多人都很关注 Flux 是什么了吧，接下来给大家科普下 Flux 及通过 Flux 工作流能干嘛。

ComfyUI 使用者、已使用过 Flux 的可自己跳过这一章节。

### 一）Flux 介绍

今年 3 月底，Stability AI 遭遇了资金和运营上的压力，内部动荡，联合创始人遭到解职，而关键团队成员 Robin 也决定退出。

经过 4 个月的沉寂，Stable Diffusion 的原团队再次出发，他们推出了性能卓越的开源文本到图像模型 FLUX.1，其表现在多个方面超越了 Midjourney 和 DALL-E。

这家新兴的黑马企业 Black Forest Labs 已成功获得 3200 万美元的融资支持。

![](img/264f644eea66c2b64dbfb8c4ce39bb98.png)

经过 4 个月的时间，Robin 宣布了新的创业计划，成立了 Black Forest Labs。8 月 1 日，Black Forest Labs 发布了他们的 FLUX.1 图像生成模型。

官方博客宣称，该模型在图像细节呈现、提示词的遵循度、风格多样性以及场景复杂性方面均达到了行业领先水平。其官方网站上公布的 ELO 评分显示，FLUX.1 已经超过了 Midjourney-V6.0 和 Stable Diffusion3-Ultra 的评分。

官方网址：https://blackforestlabs.ai/

![](img/6af8b786c3b24ba83bbf729a303cc1d0.png)

### 二**、FLUX 优势说明**

看评测说得很厉害的样子，那么 FLUX 到底厉害在哪，我们来看看优势说明。

+   **提升的图像品质**：FLUX 能够以更高的分辨率生成令人印象深刻的视觉效果，并支持各种自定义分辨率比例的直接绘图输出。在美学评分 ELO 上，FLUX 的得分在很多方面都超过了 SD3 和 MJ6。

+   **先进的人体解剖学和逼真度**：FLUX 在直接生成完美手指和脚趾的绘图方面取得了近乎完美的成果，显著降低了多指或畸形出现的概率。直白点说，就是画的手、脚比较不会变形，比如多手指，少手指等。

+   精确的英文文字渲染和复杂提示处理：FLUX 能够精确渲染英文文字，并且能够准确遵循复杂的提示语，展现出卓越的处理能力。

![](img/5600aa6fc3348523e13d158ce5d60aa1.png)

对于小白理解，简化来说就是生成的图片效果更好，分辨率更好，生成的人物手脚不会那么容易蹦。

## 三、Flux  案例分享

那么接下来介绍几个 Flux 我们常见的应用场景。

### 一）新闻女孩

![](img/884840898b8f14d69548b3159ae265ba.png)

FLUX 开了场 TED“真人”演讲在推特上的热度急剧上升，使用 FLUX Dev 生成图片，再到 Runway Gen3  生成视频，数字人口播已经难辩真假，更进一步推动了 FLUX 的广泛认知。

而这种效果是使用最基础的 FLUX 工作流就可以实现的，接下来我教大家怎么复刻。

**打开工作流：**

工作流名称： flux1-dev.json

> **使用说明：**

1.  加载 flux1-dev.json 工作流，选择模型，低显存选择 FP8 模型（目前用的最多的）

1.  输入英文提示词，选择参数，调整图片生成比率（1024X1024 或者 1024X1536）

1.  点击运行，等待生成图片。

>

> 1.模型存放地址：ComfyUI\models\unet

> 2.工作流和模型可在文末网盘下载

![](img/e32730a92f0d32038e4c4e3c5c4a9100.png)

**新闻女孩提示词：**

> 提示词：

> A captivating young china woman is captured mid-speech,exuding confidence and charm. Her long,black hair cascades down her back,and her bright,expressive face is accentuated by a subtle,sultry smile. Her piercing green eyes sparkle with intelligence as she gestures with her left hand,showcasing a delicate silver ring on her pinky finger. She holds a sleek,black microphone in her right hand,speaking with passion and convicti

> She wears a fitted, The uniform is adorned with intricate,shimmering patterns that catch the light,adding a touch of sophistication and glamour. A green lanyard with multiple badges and logos hangs around her neck,featuring the "AIGC" logos prominently.

> Behind her,a blurred background with a white banner containing logos and text suggests a professional or conference setting. The overall scene is vibrant and dynamic,capturing the energy of a live presentation. The woman's poised demeanor and alluring smile command attention,conveying a sense of intelligence,confidence,and subtle sensuality.

>

> 中文：

> 一位迷人的中国年轻女子在演讲中被捕捉到，流露出自信和魅力。她乌黑的长发垂在背上，她那明亮而富有表现力的脸被一个微妙而闷热的微笑所衬托。她用左手做手势时，那双锐利的绿眼睛闪烁着智慧的光芒，小指上戴着一枚精致的银戒指。她右手拿着一个光滑的黑色麦克风，充满激情和自信地说话

> 她穿着合身的制服，制服上装饰着错综复杂、闪闪发光的图案，这些图案能捕捉到光线，增添了一丝精致和魅力。她的脖子上挂着一条带有多个徽章和标志的绿色系索，上面醒目地印有“AIGC”标志。

> 在她身后，一个模糊的背景，上面有一个白色的横幅，上面有标志和文字，暗示着一个专业或会议环境。整个场景充满活力和动感，捕捉到了现场演示的能量。这位女士沉稳的举止和迷人的微笑吸引了人们的注意，传达出一种智慧、自信和微妙的性感。,

**生成图片：**

![](img/1b10e417b755ed547c5b49d782ea7eed.png)

FLUX 生成的图片已经很逼真了，以前 AI 出的图，是一眼 AI，现在 AI 出的图，10 分钟都看不出是 AI 生成的。（当然自己得先过滤掉偶尔出现的瑕疵图片）

**可灵转视频：**

![](img/e91a9502c14803a8d8fb0fd94b1a77bb.png)

> 输入提示词：一位女士在交谈时面带微笑，谈话时还用手比划着。（使用的是元峰老师提供的提示词）

**下面是可灵生成的视频：**

![](img/70a3f980211926283d349363f917fc08.png)

[高表现_一位女士在交谈时面带微笑_谈话时还用手比划着_.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HqoRbxgs7o1cvDxf2YncEeeanEb)

然后再用飞影转出数字人，（飞影我没充钱，这一步演示不了了）。

![](img/4e1c151ce41e46f10c3330542d5af814.png)

### 二）小红书名媛

L 叔小红书嘎嘎乱杀的工作流，是使用 Flux 制作的”无情的小红书网红制造机“工作流。

这种图的制作方法要比刚才新闻女孩的方法复杂一点，能避过小红书的 AI 检测，也能让人肉眼看不出是 AI 生成的。

在标准工作流上更换 Flux 模型，增加人脸 lora，再增加一些滤镜（如细节增强_Detaile、美颜 lora），就能起到不一样的效果。当然 AI 生成的图片偶尔还是会出现手的问题，后面还是要做一些修手，修脸的节点。

当然，列为看官，也不是说你看了这篇文章就能完全复刻 L 叔的效果，他的工作流是不断迭代和优化的。

接下来就举一个基础工作流增加 LORA 的使用案例。

**打开工作流：**

工作流名称：FLux-lora 工作流

> **使用说明：**

1.  加载 FLux-lora 工作流

1.  选择好 lora、设置好参数

1.  输入英文提示词，调整图片生成比率（1024X1024 或者 1024X1536）

1.  点击运行，等待生成图片。

>

> 1.模型存放地址：ComfyUI\models\unet

> 2.lora 存放地址：ComfyUI\models\loras

> 3.演示的是 lora：清一色高级西装_v1.0 Lora

**打开工作流：**

使用这个工作流，更换模型和 lora，即可生成逼真的，不同人脸的写实图片。

![](img/c8f4167ae0a07a2410a849253134c41c.png)

**输入提示词：**

> 英文提示词：

> This is an image of a person wearing a pink and white cycling outfit, which includes a jersey, shorts, and a helmet. The person is sitting on a red bicycle, and there's a field with trees in the background. The person is wearing sunglasses and has long hair. The setting appears to be a rural or semi-rural area, given the open space and the presence of trees. The cycling outfit suggests that the person is engaged in cycling as a sport or recreational activity.

>

> 中文：

> 这是一张穿着粉白色自行车服的人的照片，其中包括一件运动衫、短裤和一顶头盔。这个人坐在一辆红色的自行车上，背景是一片有树的田野。此人戴着墨镜，留着长发。考虑到开阔的空间和树木的存在，环境似乎是一个农村或半农村地区。骑行装备表明该人将骑行作为一项运动或娱乐活动。

![](img/fc02dca02350a1e0440471407c57e0ba.png)

> 英文提示词：

> The image is a high-resolution photograph featuring a young Asian woman standing outdoors on a sunny beach. She has long, straight, dark brown hair and a fair complexion. She is wearing a fitted, light grey short-sleeve top with a square neckline and a high-waisted, grey pencil skirt that accentuates her slender physique. Her outfit is stylish and modern, with a minimalist aesthetic. She is holding a small, tan leather handbag over her left shoulder, and her right hand is raised in a peace sign, adding a playful touch to her expression. The background reveals a tranquil beach scene with a clear blue sky and gentle waves lapping the shore. A tall palm tree with a smooth trunk stands to her left, and a row of white lounge chairs with cushions is positioned behind her. The beach is sandy, and a few distant figures are seen enjoying the sun and the water. The overall mood is relaxed and serene, capturing a moment of leisure and enjoyment.

>

> 中文：

> 这张照片是一张高分辨率照片，照片中一位年轻的亚洲女性站在阳光明媚的海滩上。她有一头又长又直的深棕色头发，皮肤白皙。她穿着一件合身的浅灰色短袖上衣，方领，高腰灰色铅笔裙，突显了她苗条的身材。她的服装时尚而现代，具有极简主义美学。她左肩上扛着一个棕色的小皮包，右手举着一个和平的手势，为她的表情增添了一丝俏皮。背景展现出宁静的海滩景色，湛蓝的天空和轻柔的海浪拍打着海岸。她左边有一棵树干光滑的高大棕榈树，身后放着一排带靠垫的白色躺椅。海滩是沙质的，可以看到几个远处的人在享受阳光和水。整体氛围轻松宁静，捕捉到一瞬间的悠闲和享受。

![](img/b2c391091e07396b237224b8950b13f3.png)

> 英文提示词：

> This is a photo of a person standing on a street. The individual is holding a pink teddy bear and a bottle of water. They are wearing a white dress with a black cardigan, and their hair is styled in loose waves. The person is also wearing a watch on their left wrist. The background shows a residential area with houses and a car parked on the street. The sky is overcast, suggesting it might be a cloudy day. The person appears to be posing for the photo, and the overall mood of the image is casual and relaxed.

>

> 中文：

> 这是一张站在街上的人的照片。这个人拿着一只粉红色的泰迪熊和一瓶水。他们穿着白色连衣裙和黑色开衫，头发梳成松散的波浪形。此人的左手腕上还戴着一块手表。背景显示了一个有房子和停在街上的汽车的住宅区。天空阴沉，预示着可能是阴天。这个人似乎在为照片摆姿势，图像的整体情绪是随意和放松的。

![](img/65eb580d7920dd5c47b90ef705271f56.png)

这里要简单说一下，提示词的来源：

第一种，在哩布、吐司、或者 C 站上，模型和 lora 页面，作者和创造者会提供提示词，我们复制下来即可。

![](img/226721457ecb4ec678c8ea6729b299e5.png)

第二种方法，就是使用一些工具进行反推：

反推提示词工具有很多，比如 SD，WD14，以及下面的这个工具。

![](img/882c3935eba3ec670df0933fd0581e18.png)

第三种方法，就是反推提示词工作流：

比如使用 Joy_caption 插件，进行反推，Joy_caption 是目前反推提示词最好的插件了，

![](img/dbf5f5b4656b55f6ba27356b3c41d0e8.png)

当然，还有高阶的方法，比如使用图生图工作流、WD14 反推提示词节点，大模型反推，IP-Adapter 风格迁移等方法。

### 三）Flux 风格的模型和 lora

####

上一步提到的基于 FlUX 训练的模型和 lora，可以在哩布等在线平台下载。

Flux 生态已经很成熟了，有好多创作者炼制了各种风格、类型的 lora。

简单一点，在使用工作流时替换 lora，生成的模特就是不同 STYLE，御姐、萝莉都到碗里来。

![](img/c869c66cde9c58caab705630e33db84c.png)

使用的墨幽随拍-F.1_v1 出的图片：

![](img/467dd6373959badab86365a866c6a3a5.png)

使用不同清一色高级西装 lora 出的图片：

![](img/6918ba091da89d9a34e8b83fe4af9da9.png)

**使用方法也简单：**

1.在模型或者 lora 页面，看到满意的图片，点击 一键生图  在线生成图片

1.  在打开的在线 ComfyUI 工作流界面，直接点击右上角的开始生图。

1.  如果要修改提示词，在提示词输入区域输入修改过的英文提示词。

1.  点击开始生图后，等待生成图片。（生成后也可以在哩布的图库中找到所有图片）

![](img/ebfd5e5cf00cb33e5c14c4ba85a327ef.png)

![](img/324c58e09cd5f3b6bd7d003ee6158cc1.png)

第二种，是下载模型和 lora，放入本地 ComfyUI 文件夹中，可参考上面新闻女孩，小红书两个小节。

### 四）换脸节点

有几个朋友问过我，使用 Flux 工作流能不能增加换脸效果。行者测了几个工作流效果都不理想。目前 ComfyUI 中还没有支持 instantid、 PuLID 换脸插件。但是可以使用下面的 2 种替代方法。

####  PuLID 换脸

PuLID 换脸插件已支持在线使用了，在官方网站上，即可一键出图（现在还不支持 ComfyUI，且有使用次数限制）

![](img/ce7e6f8361b3ff88fe572f4d6d985fb6.png)

Flux Pulid 在线体验：https://huggingface.co/spaces/yanze/PuLID-FLUX

我试了下，左边是模特图，右侧是 AI 生成的效果图。效果还是不错的。

![](img/4c420393dd9019b0462fdd07c42b78d0.png)

我们再来另一组人物测试，使用 PuLID 默认的神仙姐姐作为模特：

> 提示词：This is an image of a person wearing a pink and white cycling outfit， which includes a jersey， shorts， and a helmet。 The person is sitting on a red bicycle, and there's a field with trees in the background. The person is wearing sunglasses and has long hair. The setting appears to be a rural or semi-rural area, given the open space and the presence of trees. The cycling outfit suggests that the person is engaged in cycling as a sport or recreational activity

![](img/600932417f1fbb9476978fd0ece97e15.png)

![](img/545799e677a1d001f26eec845497413b.png)

> 提示词：This is a high-resolution photograph featuring a young Asian woman standing indoors。 She has a slender physique and fair skin, with long, straight, dark brown hair cascading over her shoulders. Her facial features are delicate, with large, almond-shaped eyes accentuated by subtle makeup, and a full, pink-lipped smile. She wears a form-fitting, lavender-hued dress that highlights her hourglass figure, featuring thin spaghetti straps and a low V-neckline.

> In her hands, she holds a small, decorative folding fan with a floral design, adding a touch of elegance to her appearance. Her nails are manicured and her makeup is subtle, with a focus on her eyes and lips. The background consists of a rich, red rose wall mural, creating a romantic ambiance. The setting appears to be a cozy, dimly lit café or lounge, with a wooden table and chairs visible to the right, and a warm, ambient lighting from fairy lights adding a soft glow to the scene. The overall composition is elegant and intimate, with a focus on the subject's serene and confident demeanor.

![](img/6c4b945960904ff5712cc55d00b25d7f.png)

目前，字节 PuLID 体验有使用次数限制，出到第五张图就报错了。如果要继续使用，那得多注册几个账号来薅算力了。

从使用效果来说，肯定是没有自己训练的 Flux lora 效果要好。但是比较训练 lora 是一个技术活，足以难住大部分人。使用 Flux PuLID 一致性风格迁移，是否能满足需求，那得自己评估了。

当然，我们还是期待 PuLID 能早点支持 ComfyUI 调用，这样就能在节点中自己添加 lora，ControlNet 模型，放大，修复等节点。

#### 黑神话工作流

另外一种简单的方法是或者使用 B 站二狗子的黑神话工作流，就是一个进化版的换脸工作流。

> **使用说明：**

1.  加载 黑神话工作流。json 工作流，默认模型已经选择好，下载到本地模型文件夹中

1.  上传参考图，再上传人脸图

1.  点击运行，等待生成图片。

>

> 1.模型存放地址：ComfyUI\models\checkpoints

> 2.黑神话工作流和模型可在文末网盘下载

![](img/aa806806eab4293a60e3e922c5a71b8b.png)

生成的图片：

![](img/6e1bc89f9f8542df96c9e2ebc0a84489.png)

### 五）炼制专属脸模

当然，对于有追求的玩家来说，想要一个专属模特，那就自己练个 lora，咱们元峰老师都能自己出结婚证了。

Xlabs 已经推出了基于 FLUX 的 Lora 模型的训练脚本，我们在哩布上看到的脸模，其实都是创作者炼制的。

![](img/6568284098c85f3bcfad2a9b88d4576e.png)

昨天行者练的小红书网红 lora：

用小红书网红数据集练的。

炼制 Flux 技术难点较多，这方面的教程待日后完善后再写教程。

![](img/18dd524637864b08256a778b3bbff3d6.png)

![](img/c919bc048e4525619b7735b87f3550f0.png)

## 六、Flux 使用方法

首先简单科普下 ComfyUI，Flux 模型的主要使用方式是 ComfyUI（SD webUI 也可以）。

ComfyUI 是一个基于节点流程式的 stable diffusion AI 绘图工具， 你可以把它想象成集成了 stable diffusion 功能的 substance designer， 通过将 stable diffusion 的流程拆分成节点，实现了更加精准的工作流定制和完善的可复现性。（但节点式的工作流也提高了一部分使用门槛。)

![](img/012a632c300dbdfe087d4f0ad3bb9fe5.png)

小伙伴们可以去看我在星球的精华帖《ComfyUI 知识宝典：新手入门和使用教程》，或者去看破局行动 AI 绘画行动营的手册。

https://t.zsxq.com/HuHXo 文章地址

### 一）官方在线体验

如何使用 FLUX.1？ 最便捷的方式是在开源平台 Replicate 上可用。

Black Forest Labs 官网：https://blackforestlabs.ai。

**在线体验方式：**

+   专业版：https://replicate.com/black-forest-labs/flux-pro

+   开发者版：https://replicate.com/black-forest-labs/flux-dev

+   快速版：https://replicate.com/black-forest-labs/flux-schnell

体验地址：https://replicate.com/black-forest-labs

官方的 3 个版本，提供了在线体验的环境。

![](img/d40afb2ef579f33dca82967f408afb34.png)

以 flux-dev 开发版为例，打开页面，输入提示词，选择分辨率，点击运行即可，在 1 分钟内就生成图片。

![](img/2143b724a524061ee1d88b937e7802a0.png)

### 二）在线平台使用

LIBLIB 平台提供在线的 FLUX.1 工作流，内置了模型，使用时只需要点击一键运行即可。

哩布上已经有多个开发者发布了 Flux 在线工作流，可在工作流区域，选择使用。

https://www.liblib.art/workflows

![](img/a2b33d97e46c05cf6b8c1d689bfa9af0.png)

打开工作流后，输入提示词，点击右上角的开始生图，即可使用。（普通用户每天送一定作图使用额度，哩布冲会员生成图片速度会快点，）

![](img/12d54a21586da6a3ce65b9a730881946.png)

### 三）云服务器使用

在使用 ComfyUI 工作流时经常遇到插件安装，模型下载的问题，创作者（平台方）可以在云端部署 ComfyUI 镜像包，用户租赁云平台服务器，即可使用平台的显卡资源和创作者部署好的工作流。

![](img/611ba5bc196e40c8aa417d2f942b854d.png)

![](img/5db87e40dc15e683db9b9496f459d73b.png)

像 7 月份的破局行动营，就是使用行者部署的镜像的。打开镜像，模型，lora，工作流都是内置好的，开箱即用。一个小时两块多，体验 4090 24 显卡出图的快感。

![](img/cc25d79237f87d984fc1b21a1ba886ef.png)

### 四）本地部署

ComfyUI 的本地安装有两种方式：下载官方纯净版，以及整合包（如葉 aaaki 大神、Blender 无限圣杯）。官方纯净版不带插件和模型，环境比较稳定。整合包会内置常用插件，基础模型，插件的安装和升级更方便。

本地安装 ComfyUI 的硬件环境是：Windows 系统，NVIDIA 显卡，显存 6G 以上。

![](img/228727c492ea166d69da8b731e87d121.png)

ComfyUI 的最新版本现已兼容 Flux 模型，您只需将 ComfyUI 升级至最新版即可享受这一新功能。

ComfyUI 官方文档：https://comfyanonymous.github.io/ComfyUI_examples/flux/

github 地址： https://github.com/black-forest-labs/flux

![](img/2f69c265cbfb2bcc83ebe7514d118fa8.png)

## 七、AIP：左手 AI、右手 IP

最后，回到本文的主题。

拥抱 AI 是当下必须要走的道路。

覆巢之下无完卵，不是你不行，大环境下大家都很难。

那么，对我们来说，最正确的方式是应该是拥抱 AI，启动自己的 AIP 之路，打造第二曲线。

像小红书网红名媛项目，L 叔说他的主要模式是卖号。

但是对我们其他人来说，还是得认真思考 Flux 及 ComfyUI 工作流在我们实际业务场景的结合应用。比如摄影、电商、数字人等领域。

行者觉得最正确的姿势应该是左手 AI，右手 IP。

![](img/be4f890e920f1b566e5a2a3fbc72ba38.png)

在 AI 领域，有 3 条路径：

1.职场+AI，利用 AI 加持，增加自己的职场核心力。

在未来几年，你的职场竞争力要高于你的竞争者，比如我举的 RPA 工程师的例子，我们公司有专门的 RPA 工程师，收入不低，还很稳定。

2.建立自己的 AIP，发展第二曲线

在公域输出，建立自己的专业形式，用内容和价值吸引受众，有了私域，IP 叠加自己的专业优势，爆发起来会非常可怕。

**3.就是搞钱路线了**

参加破局行动营，刷破局的精华贴和风向标，有很多搞钱商机，抓住一个都是轻松赚到 10 倍破局门票的。

而找到契合自己的 IP 方向的项目，项目=流量，流量=产品，产品=赚米，左手项目，右手 IP，这也是一个完整的闭环点。

职场之外，哪怕 1 块钱也是多赚的。拿着副业的收入，去旅游，给父母买礼物，去消费，感觉完全是不一样的。

## 八、躬身入局，把手弄脏

有句话叫：明白了很多道理，却依然过不好。

Ai 的机会还很大，真正进入 AI 圈的人其实还很少。

好多人觉得自己是小白，没有技能，害怕学不会。

把时间花在过多的内耗上，没有实际行动

这里，真正感谢破局，教会了我们祛魅，给了我们行动的路径。

已经加入破局的小伙伴们，投身 AI，用最快的速度建立起自己的元能力。

只要认真参加行动营，找好定位，聚焦在一个垂直的领域，深耕 3 个月，就是行业的高手了。

从用户需求和用户价值角度出发，输出自己的产品服务，AIP 就起来了。

最后，真心的感谢洋哥，感谢破局。

洋哥搭建的破局生态体系，给了我们快速破圈的机遇。

在 AI 时代，我们一起创富。

## 九、资料分享

Flux 模型，工作流：

链接： https://pan.baidu.com/s/14SQpi0PIMNROnjD-kKKLdg?pwd=9c38 提取码： 9c38

黑神话模型和工作流：

链接： https://pan.baidu.com/s/1iu5ddZzBC3o9VKdX9ArmEg?pwd=vi54 提取码： vi54

> 最后再介绍一下我自己，我是行者，AI 破局初创合伙人，IP 定位是 AI 绘画视频。

> 主要方向： AI 绘画，AI 视频，ComfyUI 工作流的玩法等。