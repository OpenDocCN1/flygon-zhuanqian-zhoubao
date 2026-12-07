# ﻿# 12 小时实战复盘：Flux 如何撬动📕 AI 美女矩阵

九月十二号晚上，我很荣幸作为龙哥孵化的 IP 代表，在龙哥直播间里连麦，聊聊个人 IP 如何从零开始。那场好几千人围观的直播，让我感受与众不同。后来我翻看评论区，发现圈外朋友对 AI 依然存在巨大的认知盲区和信息壁垒：

第一，认知太浅。很多人对 AI 只是皮毛，连数字虚拟人、AI 视频、智能体、RPA 这些基础应用都没概念，更别提在 AI 时代搭建个人 AIP、打造第二增长曲线。

第二，信息差大。比如老照片复活，再比如现在📕上的网红贵妇号（赚钱圈不少人可能也不知道），这种信息差价值极大，知道的人都在悄悄赚钱。

这篇文章，我打算借 L 叔在📕操盘 AI 网红贵妇的信息差，聊聊 AI 时代的认知升级。

文章目录：

第一章节：信息差的黄金价值
第二章节：Flux 实战案例拆解（📕贵妇、新闻人物、Lora 应用、一键换脸等场景）
第三章节：Flux 的四种上手路径
第四章节：AIP：AI 工具与个人 IP 双手抓
第五章节：实战致胜：躬身入局才能赚钱

全文约七千多字，配图较多，阅读约需 15 分钟。建议前往飞书文档查看：

---

### 第一章节：信息差的黄金价值

先说 L 叔的事。他的聊天记录最近在网上刷屏，各个社群都在转发。他用 Flux 生成逼真美女图，在📕上玩矩阵号，平台 AI 没查出是 AI 作品，反而给推荐流量，搜索页面也被占满。他养了一千三百多个号，再批量卖给商家。

image.png

再说时间线。八月二十日，我已经在段老湿群里分享了 Flux 镜像包。当时好像只有元峰老师在用，他不只开直播讲 Flux，还炼制了自己的人像 Lora，执行力和敏感性让我非常佩服。

image.png

直到最近，📕矩阵美女号火了，很多不玩 AI 绘画的也来找我请教。但一提 Flux 要学 ComfyUI 工作流，很多人就被自己劝退了。

这就是致命的信息差。ComfyUI（AI）现在门槛低多了，不再是极客、高端玩家专属。

这跟周六深圳赚钱线下会分享时一样，现场好些人问我：没有 SD 基础，电脑配置一般，能不能玩 ComfyUI？

ComfyUI 进化快。除了本地部署（需高性能电脑+调试环境），现在能在线出图（比如哩布），租云服务器（如仙宫云、揽睿），开发者还能把工作流做成小程序。完全不懂 SD 或 ComfyUI 的小白，也能直接用别人部署好的工作流出图。

再讲个值钱的信息差：赚钱 AI 绘画行动营七月第二期已教 ComfyUI 工作流，我是教练，很多学员直接用我搭的赚钱行动 ComfyUI 云端镜像（内置工作流和模型），加载即用，几乎没限制。（七月镜像已销毁）

这次赚钱行动营，不报真吃亏。

image.png

---

### 第二章节：Flux 实战案例拆解（📕贵妇、新闻人物、Lora 应用、一键换脸等场景）

这时候，大家可能很好奇 Flux 到底是什么，下面我来科普一下，以及 Flux 工作流能完成哪些任务。已经是 ComfyUI 用户或用过 Flux 的朋友可以跳过本章。

#### 一、Flux 是什么

Stability AI 在三月底陷入资金和运营双重压力，内部出现动荡，联合创始人被解雇，关键团队成员 Robin 也选择退出。

沉默四个月后，Stable Diffusion 原班团队重新出发，推出了开源文本到图像模型 FLUX.1，多项表现超越 Midjourney 和 DALL-E。

Black Forest Labs 这家新兴黑马已拿到 3200 万美元融资。

image.png

四个月后，Robin 宣布创业新计划，成立 Black Forest Labs。八月一日，Black Forest Labs 发布 FLUX.1 图像生成模型。

官方博客称，模型在图像细节、提示词遵循、风格多样性、场景复杂性等方面达行业领先。官网 ELO 评分显示，FLUX.1 已超 Midjourney-V6.0 和 Stable Diffusion3-Ultra。

官网：https://blackforestlabs.ai/

image.png

#### 二、FLUX 厉害在哪

评测说得天花乱坠，那 FLUX 到底有多强？看看优势：

图像品质更高：FLUX 能更高分辨率生成震撼视觉效果，支持自定义比例直接输出。美学 ELO 评分多方面超 SD3 和 MJ6。

人体结构更写实：FLUX 直接画完美手指和脚趾近乎完美，大幅降低多指畸形概率。直白说，手脚不容易变形，多指少指情况大幅减少。

英文文字和复杂提示处理精准：FLUX 能精确渲染英文文字，准确执行复杂提示词，处理能力强。

image.png

对新手简单总结：图片效果更好，分辨率更高，人物手脚不再那么容易“炸掉”。

#### 三、Flux 常见应用

接下来介绍几个 Flux 常见应用场景。

##### 一）新闻人物

image.png

FLUX 在推特上开场 TED“真人”演讲，热度急剧飙升，用 FLUX Dev 生成图片，再配合 Runway Gen3 制作视频，数字人口播难辩真伪，推高了 FLUX 知名度。

这种效果只需最基础的 FLUX 工作流即可实现，下面我来教大家如何复刻。

打开工作流：
工作流名称：flux1-dev.json

使用说明：
加载 flux1-dev.json 工作流，选择模型，低显存选 FP8 模型（目前用得最多）；输入英文提示词，设置参数，调整图片生成比例（1024×1024 或 1024×1536）；点击运行，等待生成图片。

1.模型存放路径：ComfyUI\models\unet
2.工作流和模型可在文末网盘下载

image.png

新闻人物提示词（核心内容概括）：

一位中国年轻女性正在演讲，展现出自信与魅力。她留着及背的黑色长发，脸上带着含蓄而迷人的微笑，一双锐利的绿眼睛闪烁着智慧光芒，左手做手势时小指上戴着精致银戒指，右手握着光滑黑色麦克风，充满激情地演讲。她穿着合身制服，上面有复杂闪光图案，脖子上挂着印有“AIGC”标志的绿色挂绳。背景模糊，可见带有标志和文字的白色横幅，暗示专业会议场景。整体画面充满活力，传递出智慧、自信与微妙性感。

中文释义与上述内容对应，便于理解。

生成图片：
ComfyUI_temp_qmhph_00010_.png

FLUX 生成的图片已经非常逼真。以前 AI 出的图一眼就能看出来，现在 AI 生成的图片，仔细看十分钟都未必能发现是 AI 所为。（当然，需要先过滤掉偶尔出现的瑕疵图片）

用可灵转视频：
image.png

输入提示词：一位女士在交谈时面带微笑，谈话时还用手比划着。（这是元峰老师提供的提示词）

下面是可灵生成的视频：
高表现_一位女士在交谈时面带微笑_谈话时还用手比划着_.mp4

再用飞影转出数字人。（飞影我没充值，这一步暂无法演示。）

image.png

##### 二）📕贵妇

L 叔在📕上“杀疯了”的工作流，是用 Flux 制作的“无情的📕网红制造机”工作流。

这种图的制作方法比刚才的新闻人物稍微复杂一些，既能避开📕的 AI 检测，也能让肉眼看不出是 AI 生成的。

在标准工作流基础上更换 Flux 模型，加入人脸 Lora，再叠加一些滤镜（如细节增强 Detail、美颜 Lora），就能产生不同效果。当然，AI 生成的图片偶尔仍会出现手部问题，后期还需要做修手、修脸的节点处理。

不过，读完这篇文章并不意味着你就能完全复刻 L 叔的效果，他的工作流一直在不断迭代和优化。

接下来举一个在基础工作流中增加 Lora 的使用案例。

打开工作流：
工作流名称：FLux-lora 工作流

使用说明：
加载 FLux-lora 工作流；选择好 Lora、设置好参数；输入英文提示词，调整图片生成比例（1024×1024 或 1024×1536）；点击运行，等待生成图片。

1.模型存放路径：ComfyUI\models\unet
2.Lora 存放路径：ComfyUI\models\loras
3.演示使用的 Lora：清一色高级西装_v1.0 Lora

使用这个工作流，更换模型和 Lora，即可生成逼真、不同人脸的写实照片。

image.png

输入提示词：

英文提示词：
This is an image of a person wearing a pink and white cycling outfit, which includes a jersey, shorts, and a helmet. The person is sitting on a red bicycle, and there's a field with trees in the background. The person is wearing sunglasses and has long hair. The setting appears to be a rural or semi-rural area, given the open space and the presence of trees. The cycling outfit suggests that the person is engaged in cycling as a sport or recreational activity.

中文释义：
这是一张穿着粉白色自行车服的人的照片，其中包括一件运动衫、短裤和一顶头盔。这个人坐在一辆红色的自行车上，背景是一片有树的田野。此人戴着墨镜，留着长发。考虑到开阔的空间和树木的存在，环境似乎是一个农村或半农村地区。骑行装备表明该人将骑行作为一项运动或娱乐活动。

fa75b689902d3fd6550406da7dd3130.png

英文提示词：
The image is a high-resolution photograph featuring a young Asian woman standing outdoors on a sunny beach. She has long, straight, dark brown hair and a fair complexion. She is wearing a fitted, light grey short-sleeve top with a square neckline and a high-waisted, grey pencil skirt that accentuates her slender physique. Her outfit is stylish and modern, with a minimalist aesthetic. She is holding a small, tan leather handbag over her left shoulder, and her right hand is raised in a peace sign, adding a playful touch to her expression. The background reveals a tranquil beach scene with a clear blue sky and gentle waves lapping the shore. A tall palm tree with a smooth trunk stands to her left, and a row of white lounge chairs with cushions is positioned behind her. The beach is sandy, and a few distant figures are seen enjoying the sun and the water. The overall mood is relaxed and serene, capturing a moment of leisure and enjoyment.

中文释义：
这张照片是一张高分辨率照片，照片中一位年轻的亚洲女性站在阳光明媚的海滩上。她有一头又长又直的深棕色头发，皮肤白皙。她穿着一件合身的浅灰色短袖上衣，方领，高腰灰色铅笔裙，突显了她苗条的身材。她的服装时尚而现代，具有极简主义美学。她左肩上扛着一个棕色的小皮包，右手举着一个和平的手势，为她的表情增添了一丝俏皮。背景展现出宁静的海滩景色，湛蓝的天空和轻柔的海浪拍打着海岸。她左边有一棵树干光滑的高大棕榈树，身后放着一排带靠垫的白色躺椅。海滩是沙质的，可以看到几个远处的人在享受阳光和水。整体氛围轻松宁静，捕捉到一瞬间的悠闲和享受。

ComfyUI_00066_.png

---

### 第三章节：Flux 的四种上手路径

Flux 主要有四种使用方式，具体的操作步骤和界面演示，请移步飞书原文查阅。

image.png

---

### 第四章节：AIP：AI 工具与个人 IP 双手抓

在 AI 时代，构建个人 IP 不能只靠传统手段，必须左手拥抱 AI 工具，右手打磨个人 IP，才能在新周期中建立属于自己的第二曲线。完整展开请见飞书文档。

---

### 第五章节：实战致胜：躬身入局才能赚钱

光看不练假把式。只有真正躬身入局，把手弄脏、把工具用熟，才能在 AI 浪潮中获得真正的变现能力。更多实战细节，欢迎前往飞书文档查看。

Flux + ComfyUI 全流程实操指南

一张街头随拍照片：画面中的女生手捧粉色泰迪熊，另一只手拿着矿泉水，身穿白裙外搭黑色开衫，卷发垂落肩头，左腕佩戴手表。背景是居民楼与路边停放的车辆，天空阴云密布，整体氛围松散惬意，像是在为镜头自然摆 pose。

先说说提示词从哪里弄。最直接的办法，是去哩布、吐司或 C 站等模型与 LoRA 发布页，作者通常会附上对应提示词，直接复制就能用。如果你手头已有图片，想反向获取提示词，可以借助 SD、WD14 等反推工具，或者更进阶地使用 Joy_caption 插件——它目前是反推效果最出色的选择之一。除此之外，还有一批高阶玩法，例如图生图工作流、WD14 反推节点、大模型反推，以及 IP-Adapter 风格迁移，都可以帮你把图像转化成可用的提示词。

三、玩转 Flux 风格模型与 LoRA
基于 Flux 训练的模型和 LoRA，可以在哩布等线上平台直接下载。如今 Flux 生态已经相当成熟，大量创作者发布了不同风格、不同类型的 LoRA，替换工作流中的 LoRA，就能让出图的模特风格大变样，无论是御姐气质还是萝莉感，都能轻松拿捏。例如使用墨幽随拍-F.1_v1 生成的图片（MoYou_00009_.png），或者套用清一色的高级西装 LoRA 出图（ComfyUI_00003_.png），效果各有千秋。

具体怎么用？第一种是在线生图：在模型或 LoRA 页面看到满意样例，点“一键生图”，进入在线 ComfyUI 工作流界面后，直接点击右上角的开始生图即可。如需改写提示词，在输入框里填入修改后的英文 Prompt，然后点击生成并等待出图，成品也会保存在哩布图库里。第二种是本地部署：把模型和 LoRA 下载后，放入本地 ComfyUI 的对应文件夹，具体操作可参照前文“新闻女孩”和“📕”两个章节。

四、换脸节点方案
有读者咨询，Flux 工作流能不能加入换脸功能。我实际测试了几个工作流，效果都不理想。目前 ComfyUI 里还不支持 InstantID、PuLID 这类换脸插件，不过可以用两种替代方案来实现。

第一种是 PuLID 换脸。该插件已经支持在线使用，打开官网即可一键出图，不过暂不支持 ComfyUI，并且有次数限制。体验地址：https://huggingface.co/spaces/yanze/PuLID-FLUX。我实际试了，左边是原始模特图，右边是 AI 生成结果，整体效果不错。也用 PuLID 默认的“神仙姐姐”模特做过另一组测试，分别配了骑行装和紫色连衣裙的场景提示词，出图同样出色。但要注意，字节 PuLID 有次数限制，大概生成五张图后就会报错，想继续用就得多注册几个账号来“薅”算力。

就效果而言，PuLID 暂时还比不上自己训练的 Flux LoRA，毕竟训练 LoRA 门槛较高，不是所有人都能轻松上手。用 Flux PuLID 做一致性风格迁移能否满足你的需求，还得自行评估。我们也期待 PuLID 尽早适配 ComfyUI，到时候就能在节点里自由加入 LoRA、ControlNet、放大、修复等模块了。

第二种更简单的办法，是使用 B 站博主“二狗子”分享的“黑神话”工作流，这是一个进化版的换脸流程。使用时，加载黑神话工作流 JSON 文件（默认模型已选好，下载后放入本地模型文件夹），先上传参考图，再上传人脸图，点击运行并等待生成即可。模型存放路径为：ComfyUI\models\checkpoints。黑神话工作流和相关模型，可以在文末的网盘里下载。

五、炼制专属脸模
如果你追求更个性化的模特，最好的方式还是训练属于自己的 LoRA。有了专属脸模，就能随心所欲地生成理想形象。Xlabs 已经推出了基于 FLUX 的 LoRA 训练脚本，哩布上那些人气脸模，其实全是创作者自己炼制出来的。比如我之前用📕网红数据集训练了一版 LoRA，效果可见（ComfyUI_00009_.png、ComfyUI_00013_.png）。不过 Flux 训练涉及的技术难点不少，相关教程还在完善中，日后会专门发布。

六、Flux 使用全攻略
Flux 模型的主流用法是通过 ComfyUI（当然 Stable Diffusion WebUI 也能跑）。ComfyUI 本质上是一款基于节点流程的 AI 绘图工具，你可以把它理解为集成了 Stable Diffusion 功能的 Substance Designer——把绘图流程拆分成一个个节点，从而实现更精准的工作流定制和更好的可复现性。当然，节点式操作也意味着更高的上手门槛。

想深入了解的朋友，可以查看我在星球里的精华帖《ComfyUI 知识宝典：新手入门和使用教程》，或者“赚钱行动 AI 绘画行动营”的手册，文末有相关链接。

下面分四种方式来说怎么上手 Flux。

1. 官方在线体验
最快捷的方式是去开源平台 Replicate 体验。Black Forest Labs 官网和 Replicate 页面都提供了在线环境，共有三个版本：专业版（Flux Pro）、开发者版（Flux Dev）、快速版（Flux Schnell）。以开发者版为例，打开页面后输入提示词，选择分辨率，点击运行，大约一分钟内就能生成图片。体验地址：https://replicate.com/black-forest-labs

2. 在线平台使用
LIBLIB（哩布）平台提供在线的 FLUX.1 工作流，内置了模型，使用时只需点击“一键运行”。哩布工作流区域有多个开发者发布的 Flux 在线工作流，打开后输入提示词，点击右上角开始生图即可。普通用户每天有免费额度，开通会员可以加速出图。

3. 云服务器使用
用 ComfyUI 工作流时，经常会遇到插件安装、模型下载等问题。创作者可以在云端部署 ComfyUI 镜像包，用户租用云服务器，就能直接用平台的显卡资源和已经配置好的工作流。就像“赚钱行动营”里使用的行者部署镜像一样，打开镜像就能开箱即用，模型、LoRA、工作流全都内置好了，体验 4090 24G 显卡出图的速度，一个小时只要两块多钱。

4. 本地部署
ComfyUI 本地安装有两种渠道：官方纯净版，或者整合包（比如葉 aaaki 大神、Blender 无限圣杯的版本）。纯净版不带插件和模型，环境更稳定；整合包内置了常用插件和基础模型，安装和升级更方便。本地运行需要 Windows 系统、NVIDIA 显卡，且显存最好在 6G 以上。最新版 ComfyUI 已兼容 Flux 模型，升级到最新版本即可使用。官方文档：https://comfyanonymous.github.io/ComfyUI_examples/flux/，Github 地址：https://github.com/black-forest-labs/flux

七、AIP：左手 AI，右手 IP
回到本文核心主题。拥抱 AI 是当下必须走的道路。覆巢之下无完卵，不是你个人不行，而是大环境下大家都面临困难。对我们来说，最正确的做法就是拥抱 AI，踏上 AIP 之路，打造自己的第二曲线。

比如📕网红名媛项目，L 叔的主要模式就是卖号。但对我们大多数人来说，更应该认真思考 Flux 与 ComfyUI 工作流如何结合到实际业务场景中，不管是摄影、电商还是数字人领域，都大有可为。

行者认为，最正确的姿势是“左手 AI，右手 IP”。

在 AI 变现方面，主要有三条路径：
第一，职场 + AI。利用 AI 提升自身核心竞争力。未来几年，你的职场竞争力需要高于竞争对手。比如公司里的 RPA 工程师，收入不错，职位也很稳定。
第二，建立自己的 AIP，发展第二曲线。在公域平台输出内容，建立专业形象，用价值吸引受众，积累私域流量，再叠加自身专业优势，一旦爆发，威力极大。
第三，搞钱路线。参加“赚钱行动营”，翻阅精华贴和风向标，里面藏着很多赚钱商机，抓住哪一个，都能轻松赚回十倍的门票费。

找到契合自己的 IP 项目，项目等于流量，流量等于产品，产品等于收入。左手拿着项目，右手拿着 IP，这本身就是一个完整的闭环。职场之外，哪怕只赚一块钱，也是多出来的收益。拿着副业收入去旅游、给父母买礼物、消费，感觉完全不同。

八、躬身入局，把手弄脏
有句老话说：“明白了很多道理，却依然过不好。” AI 的机会依然很大，但真正进入 AI 圈的人其实还很少。很多人自认是小白，觉得自己没有技能，害怕学不会，把时间浪费在过多的内耗上，却没有实际行动。

最后，衷心感谢龙哥，感谢“赚钱”。龙哥搭建的赚钱生态体系，给了我们快速破圈的机会。在 AI 时代，让我们一起创富。

九、资料分享
Flux 模型与工作流：
链接：https://pan.baidu.com/s/14SQpi0PIMNROnjD-kKKLdg?pwd=9c38 提取码：9c38

黑神话模型和工作流：
链接：https://pan.baidu.com/s/1iu5ddZzBC3o9VKdX9ArmEg?pwd=vi54 提取码：vi54

最后简单介绍一下我自己：我是XXX，AI 赚钱初创合伙人，IP 定位是 AI 绘画视频，主要深耕 AI 绘画、AI 视频以及 ComfyUI 工作流的玩法。