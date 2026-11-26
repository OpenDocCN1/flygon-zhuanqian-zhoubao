# ComfyUI零基础入门全攻略：AI工作流完整教程

大家好，我是行者，隶属于破局社区的“谱白灰”成员，同时运营公众号“行者AI绘画视频”。加入破局社区后，我研读了大量高质量精华帖，向众多大佬请教实战干货，个人认知和思维边界都得到了显著提升。特别感谢破局社区真诚利他的氛围，感谢所有愿意输出经验的分享者，让我们同频共进、共同成长。

本期我想跟大家聊聊ComfyUI在AI绘画中的工作流应用，希望对正在探索ComfyUI的朋友们有所帮助。

在当下的AI绘画领域，Midjourney与Stable Diffusion是两大主流平台，各有千秋，很多从业者习惯将多种工具组合起来：用ChatGPT撰写提示词，Midjourney出图，Stable Diffusion局部重绘，Pika或SVD生成视频，最后用剪映合成短视频。

ComfyUI与WebUI同属于Stable Diffusion的不同分支。作为AI绘图界的后来者，ComfyUI凭借独特的节点式工作流机制和更出色的显存优化，吸引了大量开发者和个人创作者。

## 手册导读说明

为了让不同基础的AI绘画爱好者都能快速上手ComfyUI，我特别整理了这份导读指南，希望能为不同水平的朋友提供学习参考。

> 若你尚未接触AI绘画，想先了解Stable Diffusion，

> 我的建议是先把第一章和第二章的Stable Diffusion基础知识看完，再去破局星球查看《AI绘画航海手册》，参加AI绘画小航海实操营，然后再回来学习ComfyUI。需要提醒的是，ComfyUI对完全零基础的新手并不十分友好。

> **推荐章节：**

1. 第一章：常见AI+应用场景——建立基础认知  
1. 第二章：模型Checkpoint、VAE（变分自解码器）、Embeddings、LORA的认识与理解

>

> 若你已经具备Stable Diffusion基础，想入门ComfyUI却无从下手，

> 有SD基础的朋友上手ComfyUI会更快，这也是本手册主要面向的人群。

> **推荐章节：**

1. 第三章：ComfyUI基础知识篇  
1. 第四章：ComfyUI基础工作流使用说明

> 学完前两章的工作流内容后，再进入第五章——进阶工作流的学习。

>

> 如果你已经比较熟练ComfyUI，可以直接翻到第五章，查阅进阶工作流内容。

> **推荐章节：**

1. ip-adapter灵活工作流  
1. instantID真人换脸工作流  
1. animatediff文生视频工作流  
1. SVD图生视频工作流  
1. 照片转卡通手办原创工作流《CuteYou!》  
1. 第六章：ComfyUI的几种变现场景

>

**本手册目标与学习路径：**

> **本手册目标：**

> 1、建立对AI绘画、AI视频常见应用场景的认知。

> 2、了解Stable Diffusion AI绘画的基础知识点。

> 3、学会搭建和使用ComfyUI工作流，实现一键换脸、真人转卡通等功能。

> 4、尝试DIY工作流，应用到实际场景，用AI赋能创作。

>

> **学习路径：**

> 1、通读本手册。

> 2、根据手册内容，进行实际操作训练

>

> **你将收获：**

> 1、掌握ComfyUI工作流的使用技能，掌握一门新的AI绘图工具。

> 2、入门AI视频，学会animatediff视频的制作方法。

> 3、了解AI绘画（视频）行业的变现场景。

>

![](img/fedf954ee0b9e40ca36e70a342a888cf.png)

## 第一章节：常见AI+应用场景

### AI短视频

使用AI制作视频，更容易抓住观众注意力。人工智能正在加速短视频内容的进化，AIGC为创作插上了想象的翅膀。央视也已经开始运用AI短视频。而OpenAI推出的Sora，更是为短视频领域带来了颠覆性突破。

绝了！AI视角下的神州大地 每一帧都是屏保

<https://player.bilibili.com/player.html?bvid=14u4m1g7yB&spm_id_from=333.337.search-card.all.click&vd_source=fcb0f3a530828c18e94e1f12aea8c348>

【视频生成模型】一口气看完openAI-sora的48个示例视频以及文字描述

<https://player.bilibili.com/player.html?bvid=1nx4y1y7Mt&spm_id_from=333.337.search-card.all.click&vd_source=fcb0f3a530828c18e94e1f12aea8c348>

### AI写真摄影

在AI摄影赛道，ComfyUI的节点式工作流极大地提升了制作效率。操作上，只需在ComfyUI中挑选一张需要替换的人脸，上传一张姿势参考照片，输入提示词，就能生成一张以该人脸为风格参考的创意图片。

![](img/e5742911d32d997f6e32f4dcd1d914fe.png)

左边展示的是原图，右边则是AI换脸后生成的创意写真。

![](img/9586929a5b24bb3eb9b04e7e615b9a3f.png)

![](img/b45596eb23ff11a962ce79315e5bd519.png)

小红书上的AI写真定制项目，非常适合新手入门，容易获得正面反馈：

![](img/79d933c73d815fc8035b4fe68e919dd9.png)

![](img/22b0da54b5b5b6b357f84fc249299944.png)

破局社区的AI写真快闪项目之后，小红书上的AI写真市场已经火爆起来。

![](img/1484ddd35f31cb48f8a7622112b103e4.png)

### AI美女号

除此之外，抖音上已经涌现出大量AI美女视频账号，视频质量高到几乎可以以假乱真。以下是两个示例账号。现在刷抖音，很多人都养成了先仔细甄别是不是真人的习惯。这类AI美女视频号，涨粉速度非常快。

![](img/3a583a326971b30990971e3cb9ecc9fb.png)

![](img/a445b7f8e59f8c41afe4df7972848aed.png)

### 老照片修复

借助AI工具，也可以修复历史悠久的人物老照片。下面展示的是用AI还原的李世民形象。

![](img/5b8ab8249a468b828cfed33a013ee7e2.png)

![](img/dc6c5ce0797e6f0249d088ee5572b8b0.png)

![](img/846f830488a9311bd7493680fc049370.png)

### 热播影视剧 Q版人物

热播电视剧的Q版人物，一方面自带流量，IP效应还能带来一波回忆杀，轻松涨粉过万。下面这组图片来自“一只小鹿鸭”的作品，在抖音和小红书都获得了不错的数据表现。

![](img/5038c3ada4076102ab709bf42448ae09.png)

《热辣滚烫》之后，小红书掀起了贾玲Q版风潮：

![](img/90c0a6c8d95581f0f105d4a5aad23569.png)

![](img/f00292351bc0b7e903a20bfed85a5050.png)

### 手办盲盒

利用AI制作手办盲盒

![](img/1e8a328e5492980da8ff29b4991e2ed9.png)

![](img/907a66ddcb52f3728d6fed0ee90c6c92.png)

### 视频转绘

视频转绘技术目前已经非常成熟，使用Stable Diffusion、ComfyUI等工具，可以轻松将真人或动漫视频进行风格转绘。

![](img/832b377cc5af6013afa3c0d1630c3ccd.png)

[cd3dd996-d16b-4811-b53a-f78b180c5166_2024-02-23_10-25-05.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FZdMbPotUoE9U5xaIeucR7XGnDb)

### AI艺术字

AI艺术字在去年受AI技术加持后就一直很火，现在抖音、小红书上已经出现了许多不同风格的作品。

![](img/bedbf8c7ece019a4c6bf9d3f8814cbe4.png)

![](img/88c030591bd2b02523480ed3123fb110.png)

> 当然，应用场景远不止于此。AI经过去年一年的进化，已经诞生了许多现象级应用。除了去年的机甲美女、赛博机车、艺术二维码、AI幻字，随着今年AI视频和Sora的发展，AI的应用必将出现更多创新玩法。

![](img/c0db895502fd08b2015e48ded5a1aa9c.png)

## 第二章节：Stable Diffusion基础知识

Stable Diffusion是一款功能强大的AI模型，能够帮助我们创作出惊艳的艺术作品。本节将介绍Stable Diffusion的安装基础知识，涵盖安装方式、常用模型（checkpoint、embedding、LORA）等内容。

> **本节目标：**

> 1、建立对于Stable Diffusion的基础认知。

> 2、了解SD的底层原理：部署和安装、模型、VAE、lora

> 3、了解SD1.5和SDXL大模型的区别

> 4、AI绘画LORA的分类和使用方法。

>

> **学习路径：**

> 1、阅读本手册。

> 2、根据手册内容，进行实操训练

> 3、非新手、小白用户，可直接跳过本章节，直达第三章ComfyUI基础知识

### 安装Stable Diffusion

安装Stable Diffusion是第一步，也是至关重要的一步。以下是几种常见的安装方式：

+   **秋葉aaak整合包**：可在B站搜索“秋葉aaak”。Stable Diffusion整合包有适合不同环境的版本。最新的WEBUI版本是【AI绘画·24年3月最新】Stable Diffusion整合包v4.7发布。

+   **云平台：**仙宫云、揽睿、青椒云等云平台，平台都提供了Stable Diffusion WEBUI以及ComfyUI的线上版本，可以在云平台上租用服务器使用。

### 模型Checkpoint

Checkpoint文件对模型训练者和使用者都非常重要。它们包含了模型参数和优化器状态等信息，是训练过程中的状态快照。对于使用者来说，可以把Checkpoint文件看作一种风格滤镜，比如肖像、漫画、水墨、写实风格等。通过选择对应的Checkpoint文件，可以将Stable Diffusion模型生成的结果转换为你想要的特定风格。

下载Checkpoint文件时，请查看相关的模型说明，作者通常提供了文件和使用说明，以帮助你更好地使用和理解文件。

![](img/429e80a931dc8713724c1096b563e596.png)

按照画风，Checkpoint可以分为三类：

![](img/06b6887c223957b0a95c5cbb2a48d906.png)

官方发布的Stable Diffusion 1.4/1.5/2.0/2.1等模型效果普遍较为平平，目前大家使用较多的是社区私炉模型。主流的模型下载网站包括：HuggingFace（需要开代理）、Civitai（需要开代理）、吐司、哩布等。

![](img/65cac6399cb0064dbf6a9510393afff0.png)

SD模型主要分为SD1.5和SDXL两大类型。

Stable Diffusion XL，简称SDXL，是最新的图像生成模型。在它出现之前，Stable Diffusion主要流行两个大版本：Stable 1.5和Stable 2.1。SDXL 1.0是在Stable 1.5基础上进行了改进。下载模型时要注意区分是SD1.5还是XL模型，因为SD1.5的Lora和ControlNet模型无法在SDXL模型上使用。

### SDXL大模型

**1. 画面更具艺术感**

SDXL 1.0在色彩的鲜艳度和准确度方面做了很好的优化，对比度、光影和阴影表现都比上一代更出色。

![](img/2e54017984f77b021d5b04cbba54208a.png)

SDXL 1.0对光影的把握更加精准，光线效果、色彩对比更加真实。

![](img/52308ee32310481b3752ff35a1472951.png)

**2. 画面更加真实**

有了SDXL之后，就可以一步到位生成照片级图像，SDXL默认生成1024×1024，而早期Stable Diffusion图片是512×512，像素大小提升2倍，画面更加清晰。

![](img/afcdd03715fd649de7fabb4f48fe72b4.png)

**3. 支持绘制多种风格图片**

该模型自带一个风格插件，用于实现Stability AI官方绘图产品中的绘图风格功能。使用这个插件，可以绘制3D、动漫、照片、数字、线画、插画、像素等多种风格。有了这个功能，确实可以舍弃很多大模型和Lora模型，所以说SDXL进步明显，建议大家试试。

![](img/8d9e77005fc7e40a036c500f8a8f8f3d.png)

![](img/ea9858584178ec8cc54597b3144f7535.png)

4. 实际使用时，需要注意以下几点：

+   负面提示：与1.5、2.0版本相比，负面提示不再像以前那么必要。许多常见的负面词汇已经无用，比如“Extra fingers”。

+   关键词权重：对于SDXL模型来说，1.5版本的权重较高。如果你要复用1.5模型的提示词，可能需要降低权重。减少权重的效果比增加权重更好。

+   安全扩散：一定要使用safetensor版本的模型，它更安全，不会在你的机器上执行代码。

+   精修强度：为了获得最佳输出效果，请使用低强度的refiner。

+   Refiner：为了得到更好的效果，请使用一张带有噪声的图片来配合refiner。

+   图像大小：SDXL模型的原生尺寸是1024×1024像素。虽然SDXL支持不同宽高比，但图像质量对尺寸比较敏感。以下是Stability AI官方图像生成器推荐的尺寸，建议采用；如果需要更大尺寸的照片，可以再使用高清化放大。

    +   21:9 – 1536 x 640  
    +   16:9 – 1344 x 768  
    +   3:2 – 1216 x 832  
    +   5:4 – 1152 x 896  
    +   1:1 – 1024 x 1024  

+   ControlNet：ControlNet的模型基本都已迁移到SDXL，但遗憾的是tile模型目前还不能在SDXL中使用。

### VAE（变分自解码器）

VAE负责将加噪后的潜空间数据转换为正常图像，可以简单理解为模型的“调色滤镜”，主要影响画面的色彩质感。目前大多数新模型在文件中已经融合了VAE，也有一些作者会在model card中推荐合适的VAE。

VAE文件后缀一般是.pt，或者是.safetensor，存放路径是将VAE文件放在models/Stable-diffusion文件夹下，然后将文件名改成和模型名一致，再在后缀.pt前添加.vae字段，这样就能在加载模型时自动加载VAE了。

![](img/553e90fdb32c492b51bed20085b7b033.png)

### Embeddings

Embeddings技术可以把输入数据转化为向量表示，方便模型进行处理和生成。Embeddings可用于控制人物特征、动作和风格。与LORA等其他模型相比，Embeddings体积更小，存储和使用更加便捷。它通常用于生成特定样本，而无需手动输入大量描述性词汇。下面是一些常用的Embeddings：

+   **特定人物形象**：例如Corneo's D.va，这些Embeddings用于控制特定角色的特征。

+   **风格Embeddings**：用于控制生成图片的风格。

+   **画风Embeddings**：用于赋予生成图片不同的画风。

+   概念（Concept）Embeddings：用于实现不同概念或主题的图片生成。

+   **服饰Embeddings**：用于控制角色的服装。

![](img/82d427de816843b4cd8fd53cf25f0715.png)

在C站或liblibai网站上，可以下载到常用的负面embeddings：

badhandv4、EasyNegativeV2（针对二次元模型训练，解决肢体混乱、颜色混杂、灰度异常等问题，触发词easynegative）、Deep Negative V1.x（针对真人模型训练，解决错误人体解剖结构、令人反感的配色方案、颠倒的空间结构等问题，触发词NG_DeepNegative_V1_75T。）

![](img/e3990973248d85b186726830030eb9a2.png)

### LORA

LORA是一种重要的技术，用于优化整体画风，让生成的图片更具特定特征。LORA模型可以用来实现以下几种效果：

![](img/6072146113cb9166ebc4d7e37dd722cb.png)

+   **人物角色LORA**：用于控制特定人物的外貌和特征。

+   **画风LORA**：改变生成图片的整体画风。

概念LoRA，专门用来生成特定主题或意象的图片。
服饰LoRA，则聚焦于角色穿搭的精准把控。

![](img/3eb59141d9030932017d69380c7786a8.png)

如果你刚入门，不妨先尝试这些LoRA：Detail Tweaker LoRA（细节优化）、leosam's filmgirl 胶片质感、Adjuster 服装增减、Polaroid LoRA（拍立得风格）、娜乌斯嘉角色、墨幽角色、国风未来、汉服宋服、小李国风系列等。

提醒一下：每位LoRA作者的详情页通常会注明适配底模、触发词及推荐权重，使用前请务必核对。

![](img/b99dbcf1d2c00de09e351ded0faa4458.png)

怎么加载LoRA扩展模型？
SD1.5版本：在文生图页面下方找到红色小按钮，点击即可展开扩展模型面板。
SD1.6版本：参照下图，点击窗口中的LoRA，切换TAB页即可。

![](img/3f9667af1a636be9e484554858decae5.png)

点击LoRA缩略图上的图标，会弹出配置窗口，在这里可以维护触发词和权重，下次调用会自动带出。

![](img/06b1fba11b7e6dc473c058418cc1df25.png)

进入“设置—扩展模型”，还能调节更多细节：比如模型展示为卡牌还是缩略图、卡牌尺寸、LoRA默认加载权重等。

![](img/73e5e8d38f13aac48687052c8e2a5e07.png)

LoRA实战：将写实大模型与角色LoRA结合，就能做出真人coser效果；再配合Controlnet，可以设定人物姿态和画面构图，定制专属作品。

人物角色模型：

![](img/afac5ab7d25dec88382a1932b74c0114.png)

idillustration互联网插画风模型：

![](img/224a030e3638e6428fa00f55b0fb3c06.png)

真实室内模型_realistic interior design v1：

![](img/7a694114cba93c76b778d68af3d3d102.png)

永一丨凤冠霞帔：

![](img/0d66e27f4754cb11d8cb6cc2bb845444.png)

想要强化画面某方面的特质，可以叠加多个LoRA，例如人物+服装+风格LoRA同时使用。实际操作中，通过调整各个LoRA的权重，可以让画面更偏向某一个LoRA的风格。

![](img/d1d451e2fee12d9fe8ec3d5d3efbc57f.png)

恭喜，你已经掌握了Stable Diffusion的基础。下一章我们将进入ComfyUI，这也是本手册的重点所在。

## 第三章节：ComfyUI快速上手

讲完Stable Diffusion基础，现在正式介绍ComfyUI。本章是基础入门篇。

> 本章目标：

> 1、建立对ComfyUI的基础认知。

> 2、梳理ComfyUI的优劣，判断是否适合你。

> 3、学会安装部署、模型与LoRA配置、节点和工作流安装。

> 4、用秋叶启动器管理ComfyUI。

>

> 学习建议：

> 1、先通读本章。

> 2、按内容动手实践。

> 3、已有ComfyUI工作流基础的可跳过本节。

ComfyUI是什么？

ComfyUI是一款基于节点流程的Stable Diffusion AI绘图工具。你可以把它想象成融合了Stable Diffusion功能的Substance Designer：将绘图流程拆解为独立节点，从而实现更精准的工作流定制和更好的可复现性。（当然，节点式工作流也会稍微提高上手门槛。）

ComfyUI操作区域：

![](img/cdedb99c57aec656e30ad2b99a534fc7.png)

WEBUI操作区域：

![](img/fa910b2540b363ffe47ae7610f55a1d0.png)

两张图对比告诉我们：

1. 底层逻辑相同：模型、VAE、参数设置区域、图片生成区域。

2. WEBUI拥有可视化界面，新手更友好；ComfyUI界面简洁，但入门门槛相对较高。

为什么选ComfyUI？

ComfyUI为Stable Diffusion提供了强大的节点流程操作界面，带来更高的自由度和可复现性，同时降低显存需求。与WebUI相比，ComfyUI出图速度提升10%~25%，显存占用更小，如今8G显存就能在ComfyUI上跑XL工作流。

除了显卡优化，ComfyUI也是一款易于上手的工作流设计工具。基于节点的可视化搭建，支持快速切换工作流；除文生图、图生图、高清修复、面部修复、局部重绘、LoRA等节点外，还兼容Reactor、Controlnet、IPAdapter、AnimateDIFF等插件。

针对企业内部流程，可以搭建好工作流后一键运行，例如一键更换背景、抠图，或者构建摄影工作流。ComfyUI节点流的一大好处是，可以直接导入他人分享的工作流，加载即可使用。

ComfyUI与WebUI优劣对比

| 对比维度 | ComfyUI | WebUI |
| --- | --- | --- |
| 显存 | 要求低，8G显存可跑XL，出图快10%~25% | SDXL 1.0通常需要N卡12G显存，门槛较高 |
| 灵活性 | 自由度高，可自定义工作流，调整模块连接 | 相对固定 |
| 模型共享 | 能与WebUI共享环境和模型 | — |
| 可复现性 | 工作流可导出分享，出错易定位 | — |
| 图像还原 | 生成的图片可还原完整工作流，模型选项也会保存 | — |
| 操作门槛 | 需要逻辑理解，门槛较高 | 更友好 |
| 用户体验 | DIY工作流对普通用户有一定门槛 | 可视化界面，插件易找易用 |
| 插件生态 | 生态较小，常用插件齐全 | 插件更多 |

综上，ComfyUI为Stable Diffusion提供了强大的节点化操作界面，自由度高、可复现、显存要求低。对于想深入钻研Stable Diffusion技术的用户来说，这是一个值得选择的工具。

ComfyUI下载与安装

ComfyUI支持本地部署和云平台使用两种方式。本地使用N卡（NVIDIA显卡），显存4G以上即可选择本地部署。（ComfyUI对显卡要求大幅降低，而WebUI要8G显卡才能比较流畅）

下面介绍几种安装方式：

1. 官网纯净版

GitHub地址：https://github.com/comfyanonymous/ComfyUI

从官方GitHub最新Release包下载，解压后即可使用：

![](img/0c3417e2bca0b3b65717ef1e036fe280.png)

进入Releases，下载“Download link with stable pythorch 2.1 cu121”安装包。

https://github.com/comfyanonymous/ComfyUI/releases

![](img/4ed0a8b959098fb346939af095631d5d.png)

解压到合适位置，打开文件夹，双击“run_nvidia_gpu”文件即可启动ComfyUI。

![](img/970fe7fc3b0be71159bdeb9b4ee9b562.png)

run_cpu.bat是CPU模式，没有显卡也能用，但绘图速度慢，部分插件无法使用。run_nvidia_gpu_bat是GPU模式，显卡性能越强，绘图速度越快。

![](img/ec39a85bc2e9b1efcf2566e01b2f8f67.png)

浏览器会自动打开访问地址，加载默认的文生图工作流。

2. 整合包

官方纯净版初始安装不包含模型和插件。为了方便使用，也可以下载ComfyUI整合包，例如秋葉aaaki大神、Blender无限圣杯、铁锅炖等，它们整合了大量插件、模型和工作流。

新手本地部署推荐B站秋葉aaaki大神的整合包。【AI绘画】ComfyUI整合包发布！解压即用 一键启动 工作流版界面。

教程：https://www.bilibili.com/video/BV1Ew411776J/?spm_id_from=333.999.0.0

网盘：https://pan.quark.cn/s/d352df2aa519

![](img/b71ddb3e26eb3d4080928ed52fdd9f68.png)

3. 云平台使用

ComfyUI云平台推荐仙宫云、揽睿。哩布和吐司也提供在线使用ComfyUI工作流的功能。

新手在使用ComfyUI工作流时常遇到安装工作流、下载模型的问题。为了让大家更方便地使用和体验ComfyUI，我在仙宫云上部署了一个云端ComfyUI镜像包，开放给大家使用。

1. 镜像包介绍

名称：行者AI绘画视频 摄影+视频工作流

注册地址：https://www.xiangongyun.com/register/1W8BDK

镜像地址：https://www.xiangongyun.com/image/detail/2b6e9187-cb85-4ebd-89ee-00a19f83d1dd?r=1W8BDK

新用户使用我的邀请链接注册，可获得仙宫云5元新用户奖励，体验2小时的4090作图时长。

镜像包支持多语言，已安装并配置好Animatediff、IP Adapter、Face ID、InstantID，内置一些常用LoRA，还分享了一些我觉得实用的工作流。

2. 部署方式

注册登录后进入控制台。

1. 点击部署新实例

![](img/695e25c84555a766a9ef646393424ff8.png)

2. 在弹出页面中选择RTX 4090，镜像选择中---社区镜像---搜索行者。

在社区镜像中---输入行者，点击选中

![](img/67ed8ac912267ba67efacdc63838f5cb.png)

![](img/8fb5088dd80b4867459851f8291bb078.png)

![](img/14d60a9e92b33004675193613b3d7caa.png)

3、选择RTX4090或者RTX4090D（优先）显卡

选择显卡：4090或4090D选一个

![](img/5f726992cbf33e7e16d5f49a20497296.png)

4、选择显卡后，点击右下角的确认部署

![](img/eaac01effcfa9a5640161ba92414ec09.png)

5、等待部署：（预计需要2-3分钟），部署完成后在容器中点击仙宫云OS运行。

部署大约需要2-3分钟，请耐心等待完成。

下方是部署完成的截图，点击仙宫云OS，进入桌面。

![](img/1cca5ad262e7e27781aa6242feba7a14.png)

6、进入主页，打开ComfyUI图标，启动程序。

点击ComfyUI图标启动程序。

![](img/d79348e9c5eaac3737f3bad47de5c238.png)

启动后，会弹出Mixlab插件升级提示，点击close。

![](img/e34da08a0c0c2b8745b7843c83aace89.png)

7、加载工作流（镜像内置）

镜像内置了常用基础工作流。点击左侧工作流加载图标，即可打开内置工作流。

镜像内使用的是ComfyUI旧版前端界面，如想使用新版本，可在设置菜单中切换。

也可以点击Browse加载本地工作流。

![](img/419cff231c4fafcc9496b42469eec9ba.png)

打开工作流，选择好模型并输入提示词，点击左上角的添加提示词队列。

8、关机

不使用镜像时，请在容器实例页面操作销毁。

（不要存储镜像，否则会收取镜像空间费用）

务必销毁，务必销毁，务必销毁，否则会持续扣费。

![](img/0c18a17ed71d52714a8aa573d1df575c.png)

如果担心忘记关机，可以选择定时关机。

![](img/fbff64e95c9532ce27bf0e9ba9e7463f.png)

内置工作流

镜像包内置了当前热门的IPAdapter FaceID、InstantID、AnimateLCM、Portrait Master肖像大师、Animatediff视频动画、sdxl_lightning、Stable Cascade等工作流。大家快去愉快玩耍吧。在左上角的Workspace插件中，即可打开内置工作流。当然也可以点击Import插入本地工作流。

![](img/87fd8129e51db0b31cdf39ab040e115b.png)

模型与LoRA配置

ComfyUI整合包虽然自带了PyTorch和Stable Diffusion环境，但不包含模型，因此需要将模型放入ComfyUI对应目录：

1. 大模型放入"ComfyUI_windows_portable\ComfyUI\models\checkpoints"

2. VAE模型放入"ComfyUI_windows_portable\ComfyUI\models/vae"

3. LoRA模型放入"ComfyUI_windows_portable\ComfyUI\models/loras"

![](img/ea910a1fbd19abebc743e73e6d66df3f.png)

如果你本地电脑之前使用过WebUI，模型文件通常位于stable-diffusion-webui目录下，直接复制过来会浪费空间。ComfyUI作者提供了让ComfyUI和WebUI共享同一套模型的方法，避免重复拷贝大量模型文件。

修改方法：

1. 在ComfyUI目录中找到extra_model_paths.yaml.example文件，去掉后缀名example：

![](img/035c00ad1019fd695dfb007ca7da1d07.png)

2. 用记事本打开extra_model_paths.yaml文件，替换成你本地WebUI的路径地址。

将base_path路径改为你的webui地址。例如我的路径是“F:\novelai-webui-aki-v3A”：

![](img/e61df07b53540822c5891af717ba0fbb.png)

3. Controlnet地址需修改为WEBUI的Controlnet模型安装目录，“extensions\sd-webui-controlnet\models”。

启动ComfyUI后即可在模型栏读取到本地模型：

![](img/d87fc960d441db87ad7665370796bf2a.png)

节点安装与工作流管理

ComfyUI是典型的工作流模式。想要理解ComfyUI的运行机制，最好的办法是了解工作流的底层逻辑。有SD WebUI基础的用户上手会更快。

1. 加载默认工作流

点击“加载默认”，加载文生图工作流。

工作流遵循SD模型的基本运行逻辑，即文本/图形Prompt输入—潜空间（Latent）解码。

![](img/d26d406888844ade82933fee8e7eedbd.png)

2. 加载预设好的工作流

通过菜单加载，导入已设置好的工作流。

![](img/e502b970076a498232cb12cac0bc2997.png)

3. 新建节点

右键点击，在弹出窗口中选择新建节点：采样器、加载器、Animate Diff等。

也可以双击调出搜索器，输入关键字检索并确认。

4. 安装节点

ComfyUI的插件节点管理体系，每个人都可以自行安装节点。一般来说，根据所需的插件安装对应节点。

![](img/5d7e3eaee887e45e06908c1151138600.png)

加载工作流后，界面若提示缺节点，别慌——进入管理器，把缺失的节点安装上就行。![](img/24c7b9be323cb80ed729469ee35ee159.png)

### 升级 ComfyUI

稍后想更新 ComfyUI，不用重新下载整套程序，直接跑自带的更新脚本即可。

打开 "ComfyUI_windows_portable\update" 文件夹，里面有 "update_comfyui" 和 "update_comfyui_and_python_dependencies" 两个文件。

先运行 "update_comfyui"，等看到 "Done" 就算成功。![](img/40c39c3292be06d0238a963b8712bc74.png)

至于 Python 依赖环境的更新，平时基本不用动，除非有特殊要求。

提醒一下：新版本别急着装，否则之前的工作流可能跑不通——插件和 ComfyUI 版本不兼容，等插件适配后再升级更稳妥。若是本地部署，更新前最好备份一下，防止出问题。

### 用秋葉启动器管理 ComfyUI

秋葉aaaki 大神做了 ComfyUI 整合包（前面安装章节提过），自带启动器管理功能，对 ComfyUI 用户来说是个大利好。

1）安装启动器

1. 若你本地已部署 webUI 整合包（里面带秋葉aaaki 启动器），把 A 启动器从中复制，粘贴到 ComfyUI 根目录即可。![](img/ca7f13df9d153710f8e57c6fcf4d1477.png)

2. 没有启动器的朋友，可以去 B 站秋葉aaaki 的视频里下载（视频里有使用教程）。
链接：[【AI绘画】绘世启动器正式发布！一键启动/修复/更新/模型下载管理全支持！](https://www.bilibili.com/video/BV1ne4y1V7QU/?vd_source=fcb0f3a530828c18e94e1f12aea8c348)

2）把启动器放入 ComfyUI 目录

双击启动器，启动后会自动下载组件，耐心等待下载完成即可。![](img/affc70ccbfc624950975361ee3767bd2.png)

3）启动 ComfyUI

主界面和 webUI 差不多：左边菜单，中间文件目录（点一下打开），右下角启动按钮。扩展界面可以管理插件（更新、切换版本、卸载）。![](img/de32fc97256db6da13ccec94e3baecc6.png)

组件下载完，启动器会自动弹出。界面里点“一键启动”就能开启 ComfyUI。

会跳出一个命令行窗口，里面有启动说明：![](img/8e7042c9b1c81de1ba389422bf0f3f01.png)

接着会自动打开默认工作流：![](img/22ef0fbb8135f0b8fc67f62cf6f6ac93.png)

用整合包的话，能直接在插件管理里更新。![](img/ca69b2f84583eb151021b3d2f935414e.png)

> 这一章会系统梳理 ComfyUI 的基本介绍、优势与劣势对比，以及使用工作流前的准备工作（部署、环境配置、节点安装、工作流管理等）。
>
> 读完这部分，你会对 ComfyUI 有更深的认识，也能帮你决定要不要继续深入（零 SD 基础的朋友，入门门槛确实较高）。
>
> 如果你已经准备好，想继续钻研 ComfyUI，请继续往下看。![](img/d225d316c834aab567f3da946db4260a.png)

## 第四章节：ComfyUI 基础工作流

本章开始拆解 ComfyUI 底层出图逻辑，涵盖文生图、图生图、面部修复、高清放大等工作流。

> **本章目标：**
>
> 1. 搞懂 ComfyUI 的出图逻辑。
> 2. 学会文生图，生成第一张图。
> 3. 学会图生图、面部修复、高清修复，做出一张满意的作品。
>
> **学习路径：**
>
> 1. 通读本章。
> 2. 按照手册内容进行实操训练。
> 3. 已经有 ComfyUI 工作流基础的可跳过本章。

### 文生图基础工作流

**本次示例：文生图工作流**

下面讲文生图（text2img）的具体步骤。

搭建 text2img 网络时，分为三个关键阶段：CLIP 阶段（黄色）、UNet 阶段（红色）、VAE 解码阶段（绿色）。

创建节点有两种方式：
- 鼠标右键调出节点目录，直接从里面选需要的节点。

![](img/52e855bf3efc22acc4b41caa4fbcb0e6.png)
- 双击鼠标呼出搜索窗口，若知道节点名称，可直接搜索，更省时。

![](img/2fbcb5c89bd69466c4af5fb19ff19cbd.png)
节点建好并连接后，点击右侧工具栏最上方的 "Queue Prompt"，即可开始生成图片。

![](img/3279cd8f77ee1f0de3d028187066e6ee.png)
想要拉连线，只需用鼠标点击节点上的输出或输入点并拖动即可。

一般节点网络包含下面这些环节：

**大模型载入器**

首先右键新建节点，选加载器。会看到很多加载器选项，名称应该都很熟悉。我们用的是 “Checkpoint 载入器（大模型加载器）”。在 “Checkpoint 名称” 处，选中需要的模型。

![](img/8b459e2388965c7988ddc1a732c534ce.png)

**文本输入节点（CLIP 文本编码器）**

接下来要添加关键词输入节点。CLIP 文本编码器不区分正面和负面词，两者都使用名为 “CLIP 文本编码器” 的节点。

操作方法一样：右键新建节点，选条件，再选 CLIP 文本编码器。需要添加两个，一个输入正面词，一个输入负面词。

![](img/004b55799025a2f7cf8aad4a62edbf50.png)

由于没有自带正负区分，可以自己修改名称和颜色来做标记。在节点标题上右键，输入名称后确定；同样，右键点击颜色也能修改节点颜色。

![](img/528e6223d5382dc684fc771a1c981164.png)

这时你会注意到，“Checkpoint 载入器”和 “CLIP 文本编码器” 上都有一个黄色连接点，都叫 “CLIP”。把鼠标悬停在其中一个节点上，会出现十字标识，按住左键拖到另一个节点对应位置，就能连接起来。

**注意：**Checkpoint 载入器只有一个 CLIP 连接点，但我们要连正负两个提示词。这里要明白：一个节点可以有多个输出端，但作为输入节点，一次只能连一个。

![](img/8fec6c3c24658706ef03c7dc8392361e.png)

**采样器**

右键点击采样，选普通采样器。

ksampler 节点负责在潜空间生成图片，参数和 Web 界面里的生成设置差不多。

![](img/973e011a85f0e5988aacdbeabd696ab2.png)

- 随机种子：每张图的随机编号。
- 运行后操作：种子可以固定、在原值基础上加1、减1或随机。通常选固定和随机。
- 步数：生成这张图需要去噪的次数。
- CFG：提示词引导系数，值越大，生成图越贴合提示词。通常 8 左右就够了。
- 采样器：选项很多，Web UI 里也能选。我会在后面逐一介绍区别。常用 euler_ancestral（Web UI 中的 Eulera）、dpmpp_2m（DPM++ 2m）、dpmpp_2m_sde_gpu。
- 调度器：每次迭代步数中控制噪声大小的因素。一般选 normal 或 karras。
- 降噪：跟步数相关，1 表示完全按输入步数处理，0.1 表示 10%。这里填 1。

连好后，左侧会出现四个连接点：“模型”、“正面提示词”、“负面提示词”和 “Latent”。分别把 “模型” 连到 Checkpoint 载入器的模型，“正面提示词” 连到正面条件，“负面提示词” 连到负面条件。还剩一个 “Latent” 接口，用来连接控制图片宽高的节点。

**宽高（空 Latent）**

点击 “Latent” 并拖到外部，然后选 “空 Latent” 添加节点并连接。

![](img/6df71429537363e55708b8369fe31744.png)

SD1.5 模型：常用 512X768
SDXL 模型：用 1024X1024，或 1024X1536

**VAE 解码**

VAE 解码阶段，生成的图片从潜空间转成 RGB 色彩空间。解码节点可以链接不同的 VAE，得到不同解码结果。

右键新建节点，选 Latent，再选 VAE 解码。或者直接拖动添加。

把 “VAE 解码的 Latent” 连到 “采样器的 Latent”上，这时左边还剩一个 VAE。

可能注意到，“Checkpoint 载入器”还剩一个 VAE 没连，把它和另一个 VAE 连起来。大多数大模型自带 VAE，可以直接连。

![](img/1de9bf51f696b6daf6ae828ae53ffcdd.png)

**保存图像**

右键新建节点，选图像，再选保存图像（或者直接拖动添加）。

这里有两个选项：“保存图像”和“预览图像”。

预览节点用于预览图片，但不保存。

保存图像能把生成的图存到 “ComfyUI/output” 文件夹。

![](img/bece3e428df9193126253350cfa65f03.png)

**生成图片**

所有节点连好后，输入关键词，调整模型、LORA、VAE、步数、宽高等参数。然后点击右侧设置面板里的 “提示词队列”，或使用快捷键 “Ctrl+Enter” 生成图像。

![](img/8b41a68de467cfcad0a37aa32596681a.png)

生成图像过程中，能看到当前进行到哪一步，哪个节点会被绿色框标记，方便熟悉工作流程。

![](img/88a490a09827b436cc73c740fcf9f0d0.png)

##

![](img/51bd11aab7e1e335ebb1af0a31344ab8.png)

![](img/2a4a16bf04a3bea3ac504e28e8f47806.png)

![](img/61bc369cfecd94f94763c7dbc37c6696.png)

##

### 图生图基础流程

**本次示例：图生图工作流**

![](img/a6528602487687bb71b6e85681b3f8dc.png)

和 SD webUI 的图生图类似，ComfyUI 也支持图片输入，即输入图片，再结合 WD14 tagger 反推提示词，实现以图为参考自动生成词条。

下图是典型的 1.5 模型生成过程，SD 的核心源于 Latent Diffusion 工作。

![](img/e390a4908fb47fcdc1c18bfc0820b2bd.png)

SD 在 UNet 中引入文本条件，实现基于文本生成图像。先用 autoencoder 将图像压缩到潜空间，再用扩散模型生成图像的 latents，最后送入 autoencoder 的 decoder 模块，就得到生成图像。

**图生图流程**

![](img/89ce24150c40c11a6ad3769005df46a1.png)

输入：图像 + 提示词
输出：图像

这个流程本质上就是加入图像参考，让图像变成 latent 输出。

**图生图工作流示例**

Load Checkpoint 模块负责初始化 SD 模型主要结构（VAE、U-Net）；CLIP Text Encode 是文本编码器，输入正向和负向提示词来控制生成；Load Image 是输入图像；KSampler 是调度算法和 SD 生成参数；VAE Encode 用 VAE 编码器把输入图转成低维隐空间特征；VAE Decode 用 VAE 解码器把低维隐空间特征转成像素空间的生成图像。

跟文生图比，图生图的预处理阶段会先往隐空间特征里加噪声。设置去噪强度（Denoising strength）控制加多少噪音。是 0 就不加噪，是 1 就加最大噪声，让潜像变成完全随机张量。去噪强度设为 1，就等于文生图，因为初始潜像全是随机噪声。

![](img/139ce5fd12d4a8dce9a7b8f9ba5fb1bf.png)

对比可知，文生图用的是空 latent，潜空间信息是空的；图生图里包含来自图片的信息。
本质上，文生图是以文本为参考生成；图生图是把图像信息和文本信息一起给模型参考生成。

### FaceDetailer 人脸修复流程

人脸修复神器 ADetailer 在 ComfyUI 中没法用，ComfyUI 中比较常用的是 FaceDetailer 插件来做人脸修复。

SD WebUI 里的面部修复神器 ADetailer，无法在 ComfyUI 中使用。那 ComfyUI 怎么处理人脸？ComfyUI 也有几个面部修复功能，比如 ComfyUI Impact Pack、FaceDetailer，以及换脸插件 Reactor 和 IPAdapter。对普通用户来说，FaceDetailer 是比较简单的方式。本章介绍在 ComfyUI 中用 FaceDetailer 做面部修复。

![](img/c340ca6186b1bfc1e50c92c62c0d5a3b.png)

**本次示例：faceID 工作流**

> **示范样例：**
>
> 模型：majicMIX-realistic-麦橘写实-v7.safetensors
>
> 正面提示词：Low angle shooting, ultra wide angle shooting),absurd resolution,super high resolution,(masterpiece:1.2),a girl,long hair,messy hair,off shoulder dress,flowing silk,pleated dress,beautiful face,smile,lavender garden,sky,clouds,blue and pink flowers,full body,dynamic motion,best picture quality,look up,ultra wide angle,fisheye,lens focus,ultra realistic and detailed,high detail texture,Ultra high quality,16k,
>
> 负面提示词：nsfw,logo,text,badhandv4,EasyNegative,ng_deepnegative_v1_75t,rev2-badprompt,verybadimagenegative_v1.3,negative_hand-neg,mutated hands and fingers,poorly drawn face,extra limb,missing limb,disconnected limbs,malformed hands,ugly,

![](img/1029f3a8d0afa4acfe8da5e4e3d56dee.png)

连线步骤：模型接提示词，提示词接 K 采样器。

![](img/f4a01f0e21aa3ac18f91083613501ae9.png)

加载 FaceDetailer 工作流，调出面部细化节点：SAM 加载器和检测加载器节点，以及 FaceDetailer 加载器内置的内容，不需要另外设置。（这些参数我都是用默认值，没有修改）

![](img/149ad7f8ded7a4812e63283f52877829.png)

同样把模型、提示词、采样器、VAE 连好线，点击运行：
原图和修复后的图片对比：

![](img/f917de19676596d93a16af8d2ddd830c.png)

![](img/97519ca7409c8cbbaf69ef76af172ec4.png)

### 高清修复工作流指南

高清放大是 AI 绘画和视频处理中最基础又关键的特效之一。在 ComfyUI 里，学会实现高清放大是必不可少的技能。

实现高清放大主要涉及两种方法：LATENT（潜空间）系放大和外置模型放大。而在 ComfyUI 里，这两者区别很明显。

简单了解一下工作流程：

1. 输入：提示词 /（图像 + 提示词）
2. 输入：图像

工作流名称：Advanced_HiRes_Fix 高清修复

![](img/08651cc9953fa16bcae46b2a5d4f63cc.png)

![](img/74153029301050e848d4e63cdd2deee8.png)

# ComfyUI 工作流全攻略：从基础节点到进阶控图

搭建 ComfyUI 基础流程，首先要理清几个关键节点。Load Checkpoint 负责加载并初始化 SD 模型主体（包含 VAE 与 U-Net）；CLIP 文本编码器接收正向与负面提示词，引导画面生成方向；Empty Latent Image 对应起始高斯噪声；Load Upscale Model 用于初始化超分辨率重建模型。KSampler 调度采样算法及 SD 生成参数，VAE Decode 将低维潜空间特征解码为像素图像，最后 Upscale Image 完成画面放大。

> **参考配置：**
>
> **模型文件：**majicMIX-realistic-麦橘写实-v7.safetensors
>
> **正向提示词：**huge filesize,wallpaper,reality,realistic,photo_(medium),highly detailed,rich in details,detailed background,Detailed explanation,high details,natural colors,realistic texture,extremely detailed,photorealistic,intricate details,high clarity,intricate,masterpiece,best quality,1girl,druid,
>
> **负面提示词：**sketches, (worst quality:2), (low quality:2), (normal quality:2), lowres, bad anatomy, ((bad hands)), text, error, missing fingers, extra digit, fewer digits, cropped,jpeg artifacts, signature, watermark, username, blurry,

![](img/4d971d97871abfc0c521c908d6a9d7be.png)

只需在 KSampler 与 VAE 之间插入 upscale latent 模块，即可轻松实现 1.5 倍图像放大，方法简单高效。

![](img/64a69cccfd9211b84a039a0bf143ba1d.png)

若改用外部模型进行放大，流程会有所变化。参考工作流显示，外置放大步骤位于 VAE 解码器之后：先渲染出低分辨率图像，再在其基础上进行二次放大。

![](img/3cb355ba595bdbfcbb662801e9a4ef9e.png)

ComfyUI 已将 WebUI 中常见的细节增强放大方式整合到单个节点中，这些方法对提升画质至关重要。想要更复杂的方案吗？答案是肯定的。可以使用两个不同模型分别放大，再通过 imageblend 融合算法把两张放大图合并，最大程度保留并丰富图像细节。

![](img/bb26bafe9cb43934cf953814200d534c.png)

![](img/888ee061e6c639d972eadaabeb4857c2.png)

### LORA 工作流快速接入

Stable Diffusion 生态之所以迷人，部分原因在于海量 Lora 模型可供组合。

工作流名称：lora 工作流

![](img/64836e300e62cd8677064b4484799c55.png)

本节重点说明 Lora 的使用：加载 Lora 模型必须在主模型加载完成之后进行，涉及模型加载器与 CLIP 文本编码器，并设置好相关参数。工作流图中，Lora 加载器被加载了两次，分别对应两个不同的 Lora（如人物 Lora + 场景风格 Lora），如有需要也可添加更多。

![](img/0039193e97115800173f7aee3d9b0051.png)

> **参考提示词：**
>
> 正向提示词：
>
> best quality),((masterpiece)),(highres),1girl,blush,(seductive smile:0.8),star-shaped pupils,red china hanfu,hanfu,chinese clothes,hair ornament,necklace,jewelry,Beautiful face,
>
>
> 负面提示词：
>
> ng_deepnegative_v1_75t, badhandv4, (worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), watermark, (bad-hands-5:1.1) (Unspeakable-Horrors-Composition-4v:1.1)

![](img/ac9352518972fc05e8ae09a9ccac9136.png)

KSampler 采样器：编码后的文本提示会传入 KSampler，这是生成模型的核心组件。在采样器里设置种子、步数、CFG 等参数，就能影响生成图像的质量和风格。

图像解码：生成的潜在图像会传递到 VAE 解码器，把这些向量解码成可见图像。

![](img/a9ce756f74cc958ca4fccbc8e1ffb173.png)

实际效果：仅使用基础工作流，未做面部修复和高清放大，生成的人像通常较差，如下图所示：

![](img/6804a7cb84f80550c53b1986b1c7e647.png)

> AI 绘画绕不开 Lora 模型，掌握 Lora 工作流各节点，才能灵活应用。

### 高效工作流实践

可以借助效率加载器使用 Lora，并在生成人脸后进行高清修复：

> Efficiency-nodes-comfyui 是提升 ComfyUI 节点使用效率的插件。
>
> [h](https://github.com/LucianoCirino/efficiency-nodes-comfyui)ttps://github.com/LucianoCirino/efficiency-nodes-comfyui

![](img/52915b0364eb9e51ae5a35a8ad23066b.png)

工作流名称：HiResFix Script

安装方法：

在 ComfyUI 管理器中搜索 efficiency 并点击安装（安装完成后需重启）

![](img/54e50eb3477e282280ee80ca277c8696.png)

基础工作流（包含 Lora、CLIP 文本编辑器等）通常需要连接大量节点，新手上手 ComfyUI 门槛较高。先来看最简单的文生图流程：即便是最基础的工作流也包含众多节点，还需要把它们逐一连接，对刚入门的小白来说确实有些复杂。

![](img/8fc71310b53d759fa0bb3a9f1ff94569.png)

引入 Efficiency 插件后，工作流可以进行“减法”简化：

![](img/21b6cf62daf8698997f5efd1301e0689.png)

鼠标右键新建节点，效率节点，分别加载效率加载器和采样器。

新建节点->效率节点->堆栈->LORA 堆

![](img/649d15dc7894a09a9129d7bd72ad86d9.png)

新建节点->效率节点->加载器->效率加载器|效率加载器(SDXL)

![](img/3b40190f73bf1792ac5435a1a7651c8a.png)

新建节点->效率节点->采样-> K 采样器(效率)| K 采样器(SDXL 效率)

![](img/61096cc2d5cadbe914b3a87a0fa2629e.png)

**效率加载器**里的参数涵盖了基本文生图设置和 Lora 模型，还可以自由选择启用多少个 Lora。

![](img/33b51b3a772690ca28f720ddbe92d6ce.png)

脚本功能：XY 图表、高清修复、分块采样放大，

![](img/6ca00d33351e623556c828e93d1e4139.png)

使用官方提供的工作流进行测试：

HiRes-Fixing 高清修复

![](img/00536b29ae012fc8d225e52d0a0313e1.png)

SDXL Refining & Noise Control Script

![](img/0fc86ed0e1f95d0ae0eb6913e400ad1d.png)

**XY Plot**: LoRA model_strength vs clip_strength

![](img/0d843e1a046c66ba6c2ace6c3d374d66.png)

**Stacking Scripts: XY Plot + Noise Control + HiRes-Fix**

![](img/7c7ce000b47967b60d220a15ed2c0e04.png)

**Stacking Scripts: AnimateDiff + HiRes-Fix (with ControlNet)**

![](img/3f56ac3a5e19ea5320297d8cf0cd653b.png)

Tiled Upscaler Script

![](img/40666c7231e1524abb358eefdea6cae3.png)

### ControlNet 预处理器安装指南

单纯靠提示词，在文生图和图生图中都能出不错的图。但如果想精准控图——比如人物姿势、深度图、画风迁移等进阶玩法——就离不开 ControlNet 控图。ControlNet 的精准控图是进阶技能，也是 AI 绘画的灵魂。

GitHub 地址：[h](https://github.com/Fannovel16/comfyui_controlnet_aux)ttps://github.com/Fannovel16/comfyui_controlnet_aux

1. 节点安装

使用 ControlNet 需要安装两个节点：

ComfyUI-Advanced-ControlNet

comfyui_controlnet_aux

ComfyUI-Advanced-ControlNet 用于在 AnimateDiff 中使用 ControlNet 来控制动画中对象的动作。

在 ComfyUI 界面中打开 Manager 助手，搜索并安装以下节点：

+   ComfyUI-Advanced-ControlNet

+   ControlNet Auxiliary Preprocessors

![](img/28dfbba8bd01c3222fd3d537144bf0cc.png)

安装完成后，comfyUI--custom_nodes 目录下会新增两个文件夹。安装完成后需要重启 ComfyUI，才能加载刚才缺失的组件。

2. 模型下载

如果你本地电脑中没有使用过 WebUI，那么需要下载 ControlNet 模型，并放入 ComfyUI > models > controlnet 文件夹。

![](img/3ece58ca9778132d598e64a8107ca1a6.png)

如果你本地电脑中有使用过 WebUI，用记事本打开 extra_model_paths.yaml 文件，替换你本地 WebUI 的路径地址：

把里面 base_path 的路径改成你的 WebUI 的地址。比如我的是“F:\novelai-webui-aki-v3A”

![](img/c9f31d5aab447cbe89b991bd82b66838.png)

把 ControlNet 地址修改成 WEBUI 的 ControlNet 模型安装目录，“extensions\sd-webui-controlnet\models”。

![](img/301076e534ec836a0eda5c25944de70a.png)

启动 ComfyUI 后，即可在模型栏读取到本地模型。

4. 刷新页面

![](img/9383593c425eb6c608a0ebdef44ced2c.png)

在 Load ControlNet Model (Advanced) 中选择对应模型

![](img/87407812554a6f1cd35319099d098001.png)

工作流名称：ControlNet 工作流

这是一个基础的 ControlNet 设置，包括一个 AUX 预处理器（左上角）、一个 ControlNet 加载器（加载了 openpose）、ControlNet 应用（高级）用于设置参数，右侧分别是加载图像（图片上传窗）和预览窗口。这些设置根据所需模型选择。

注意：第一次使用预处理器时需要下载，下载速度取决于你的网络连接。

> 本章系统讲解了 ComfyUI 文生图的节点拆解和连线说明，对于想学习 ComfyUI 来说，从基础的工作流掌握和拆解是必须的。
>
> 本章还讲解了图生图、面部修复、高清修复、Lora 使用、ControlNet 节点安装、效率工作流等基础工作流。
>
> 掌握了这些知识点，那么下一步就是深度的玩法了。

![](img/ea6299143421c6ac7c4fa98f517e66e9.png)

## 第五章节：ComfyUI 进阶工作流

> **教程目标：**
>
> ComfyUI 支持多种插件，如 Reactor、ControlNet、IPAdapter、InstantID 和 AnimateDiff 等。
>
> 1、学会 ComfyUI 高阶工作流的使用。
> 2、学会换脸、视频、卡通的制作。
> 3、完成通关关卡：ComfyUI 照片转卡通手办原创工作流《CuteYou!》
>
> **学习路径：**
>
> 1、阅读该手册。
> 2、根据手册内容，进行实操训练

### IPAdapter 灵活应用工作流

> **IP-Adapter 是什么？**
>
> IP-Adapter 是腾讯 AI 工作室发布的一个 ControlNet 模型，功能类似于 MJ 的垫图功能，可以迁移图片的风格（最新的 FaceID 模型换脸效果不错），可在 Stable Diffusion 的 WebUI 和 ComfyUI 中使用。
>
> IP-Adapter 的应用场景有哪些？
>
> 基于 ComfyUI 工作流的灵活性，结合 IP-Adapter、AnimateDiff、ControlNet 等有很多新玩法，本文重点介绍 ComfyUI 中 IP-Adapter 的应用。

![](img/bf47664c2ed5f41717b7755d79c694b3.png)

1. IP-Adapter 节点安装

**1）节点安装的方法：**

1. 在插件管理中---安装节点--输入 IPAdapter，点击安装（注意，安装下图红框选中的节点）

![](img/7f53c6d50157abdb9eaab5d29d21359f.png)

2. Git 安装

在 GitHub 官网上下载节点文件，解压缩后放入本地文件目录中。

地址：https://github.com/cubiq/ComfyUI_IPAdapter_plus

![](img/14b9dfe8bc794ced42fe006f201603b4.png)

备注：安装好之后，需要重启 ComfyUI，重启后在 custom_nodes 目录下可以看到 IPAdapter 文件夹。

![](img/ac7f6766e4a811b83be01ecf214d0781.png)

2）**下载模型文件：**

安装插件后，还需要下载模型文件，放入 models 目录下。SD1.5 和 SDXL 分别有不同的模型。

地址：https://huggingface.co/h94/IP-Adapter/tree/main

![](img/0b44dc35f5259dde29d514fa38f1142d.png)

模型下载完成以后放入以下目录：

![](img/11ad8f2506d8be51e56983ebe151ca0e.png)

然后再下载两个图像编码器，两个图像编码器下载下来的文件名都是「model.safetensors」，可重命名区分，如 sd15_clip.safetensors、sdxl_clip.safetensors。

![](img/3b7c81b79c628b773a534f4d132d8a87.png)

![](img/1fa6c51c17cccc4bf0b87a5582585a59.png)

下载好的文件放在 ComfyUI\models\clip_vision 目录下。

![](img/80441cfd8c260c2b2edd28deb485bc47.png)

打开工作流文件，界面上没有弹窗报错，节点没有标红，即可正常使用。

2. IP-Adapter 工作流使用

1）IPAdapter_face 换脸场景

使用 IPAdapter 换脸的模型（face 和 full face），只需上传一张脸部图片，输入想要的提示词即可替换生成图片中人物的脸。实测效果不错。

工作流名称：IPAdapter_face 工作流

![](img/94ec67fcb677fd0bcb08b16e2e1f0aa4.png)

SD1.5 和 SDXL 模型分别是「ip-adapter-plus-face_sd15.bin」和「ip-adapter-plus-face_sdxl_vit-h.bin」。

![](img/9ccee672ec6ee1a14919e68ca60a9bbd.png)

2）多张图片融合：上传多张图片来融合图片风格，结合 IPAdapter 控制每张图片的融合权重，最多可设置 4 张图片。

示例：使用第一张图的人脸，第二张图的画风和场景，生成一张新图片：

工作流名称：IPAdapter_batch_images 工作流

![](img/e6d32611f98d80873e79d543468fa69c.png)

![](img/138bcc8e6a003c0a57a77e7e7dbd4d9c.png)

**3. IPAdapter 联动 AnimateDiff 视频生成实战**

![](img/939685bc11a6c1832a27916205f00ce1.png)

本次拆解的工作流文件为 ipadapter_animatediff

### InstantID 人像置换工作流

> InstantID 是什么？

> InstantID 的本质是一款基于扩散模型的图像生成方案，主攻零样本（zero-shot）的人脸身份保留。换句话说，只需要一张人脸照片，用户就能在多种艺术风格里生成高保真的个性化图像，原貌不丢失。

>

#### InstantID 主要特点

>

1. 从技术路线看，InstantID 把 ControlNet 与 IP-Adapter 结合在一起，用来在扩散过程中精准操控面部细节。

2. 兼容性方面，它既能在 WebUI 里运行，也能在 ComfyUI 里使用。

3. 官方内置了 8 种风格预设，并且可以和 PhotoMaker Styler 一起使用。

>

> 项目仓库：[https://github.com/ZHO-ZHO-Z](https://t.co/CYD1TAbmQN)HO/ComfyUI-InstantID

>

当下 AI 换脸工具迭代极快，roop、Reactor、ipadapter-faceid、PhotoMaker 以及 InstantID 都在不断更新。如果把 LoRA 训练、FaceID、InstantID、IPA 等人脸风格迁移方案拿来比较，InstantID 是目前的主流路径之一。最新的 InstantID 只需要一张图片就能完成身份保留生成，人脸相似度非常高。多轮实测表明，InstantID 的换脸效果优于 FaceID。

![](img/92b1288a47df32343f1e7948fcdf6e25.png)

**1. 插件安装 | Install**

+ 首选通过 ComfyUI Manager 管理器完成安装，安装结束后记得重启 ComfyUI。

+ 在 ComfyUI 管理器里搜索「InstantID」，安装排在第一位的那个插件。

![](img/baec77727a32143281cad6cedc1baafe.png)

**使用前须知：**

1. 使用 InstantID 前必须安装 InsightFace 模型（所有换脸插件都依赖它）。

2. 目前仅支持 SDXL 系列大模型。

3. 对显存要求较高，建议至少准备 12G 显存。

**2. 内置风格 | Styles**

官方共提供 8 种风格：

+ (No style)

+ Watercolor

+ Film Noir

+ Neon

+ Jungle

+ Mars

+ Vibrant Color

+ Snow

+ Line art

![](img/000becf0295a7ff137b497d9aa7377b0.png)

**3. 工作流文件 | workflows**

作者提供了 InstantID 基础工作流和 InstantID 风格化工作流（后者还融合了 ArtGallery 艺术可视化流程）。

模型资源获取

请把模型文件放入 InstantID 插件目录：\ComfyUI\custom_nodes\ComfyUI-InstantID\checkpoints

+ 从 InstantID/ControlNetModel 下载 config.json 与 diffusion_pytorch_model.safetensors，并在 📷ID ControlNet Loader 节点里填入模型路径（例如：ComfyUI/custom_nodes/ComfyUI-InstantID/checkpoints/controlnet）。

+ 从 InstantID/ip-adapter 下载 ip-adapter.bin，并把路径填入 Ipadapter_instantid Loader 节点（例如：ComfyUI/custom_nodes/ComfyUI-InstantID/checkpoints）。

+ 下载 DIAMONIK7777/antelopev2 的全部模型，放到 ComfyUI//custom_nodes/ComfyUI-InstantID/models/antelopev2。

![](img/71c5a1a85d60d47c2feab4dd3d09ada3.png)

ControlNet 模型可在此获取：

https://huggingface.co/InstantX/InstantID/tree/main/ControlNetModel

IP-Adapter 模型可在此获取：

https://huggingface.co/InstantX/InstantID/tree/main

使用步骤

InstantID 基础工作流操作：

第一个加载器需要指向本地 ControlNet 模型所在文件夹，以下是我电脑上的路径示例：

+

```
F:\ComfyUI-aki-v1.1\custom_nodes\ComfyUI-InstantID\checkpoints\controlnet
```

第二个加载器对应 SDXL 版本的基础大模型。

第三个加载器用于加载 ip-adapter，我本地的存放位置如下：

+

```
F:\ComfyUI-aki-v1.1\custom_nodes\ComfyUI-InstantID\checkpoints
```

![](img/c0bfeb4e52109681c3127e13795f8a69.png)

提示词风格化节点中，可以切换不同的风格。

![](img/6cab30b715112cc20828efc59e0a8b70.png)

第一张图片放入人脸，第二张图片用来控制人脸位置。

设置两个 ref image，把两张图中的人脸按特定比例融合。

![](img/b633f1972c80b0046cb3ecafbb90f29c.png)

InstantID 风格化工作流：

这个工作流里额外增加了一个可视化风格节点。

![](img/8132b15b5c540dca4f4288d3fc58db77.png)

工作流中间的模型加载器暂时不用动，它默认会从网络下载模型，如果你愿意，也可以把这个节点换成从本地模型库读取。

![](img/363fdd8c721437f1351b3a490c25f72c.png)

可视化风格化节点总共包含两个部分：第一个节点对应艺术家风格，可以尝试不同的艺术家流派；第二个节点对应艺术运动。

![](img/e9e2c8f5209e4ba89cc8baae001198b3.png)

工作流文件：

1. InstantID基础.json

1. InstantID风格化.json

### AnimateDiff 文生视频工作流

> AnimateDiff 是什么

> AnimateDiff 的核心定位是一个文本转图像的扩展模型，无需专门微调就能生成动画效果。借助这个项目，用户能以较低成本把创意转化为高质量图像。随着文生图模型（如 Stable Diffusion）和个性化技术（如 LoRA、DreamBooth）不断进步，每个人都能把想象力变成高质量图片。紧接着，为了让静态图像动起来，图像动画技术的需求也应运而生。

>

> AnimateDiff 适用场景

> 动画创作：通过文本输入，用户可以制作个性化动画图像，让静态画面动起来，为创意表达提供全新方式。

> 视频制作：为视频创作者提供新工具，把文字描述转化为动画图像，丰富视频内容。

去年年底在抖音走红的“一个女孩/一个男孩的一生”视频，就是用 ComfyUI 加上 AnimateDiff 做出的丝滑动画。

![](img/143a47412ef0732cd2fb7b02902457d9.png)

#### AnimateDiff 节点部署

ComfyUI-AnimateDiff-Evolved 负责加载 AnimateDiff 模型，ComfyUI-VideoHelperSuite 用于加载视频或把多张图片合成视频，ComfyUI-Advanced-ControlNet 则用于在 AnimateDiff 中借助 ControlNet 控制动画里物体的动作。

源码地址：https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved

需要安装的插件：

1. ComfyUI-AnimateDiff-Evolved

2. ComfyUI-VideoHelperSuite

3. ComfyUI-Advanced-ControlNet

**1. 插件安装**

1. 安装 ComfyUI-Manager 节点

2. 在管理器界面里，分别搜索并安装以下节点：

+ ComfyUI-AnimateDiff-Evolved、ComfyUI-VideoHelperSuite、ComfyUI-Advanced-ControlNet

![](img/d8bbbf23594876c96b3e285a5b931989.png)

+ ComfyUI-Advanced-ControlNet

+ ComfyUI-VideoHelperSuite

+ ControlNet Auxiliary Preprocessors

+ FizzNodes

这些节点安装在 custom_nodes 目录下，安装完毕后需要重启 ComfyUI。

**2. 下载基础大模型**

真人写实模型：

majicMIX realistic 麦橘写实

https://www.liblib.art/modelinfo/bced6d7ec1460ac7b923fc5bc95c4540

Dreamshaper 8

https://civitai.com/models/4384/dreamshaper。

在 C 站上也能找到 Dreamshaper 8 模型，或者直接去哩布查看排行榜 TOP。

![](img/c7440ba34a80b7c4eb1e21506b3acbf5.png)

下载完成后，把模型文件放入 ComfyUI/models/checkpoints 目录。

3. 下载运动特征模型

官方提供的 motion modules 包括 mm_sd_v14、mm_sd_v15、mm_sd_v15_v2 和 V3_sd_v15_mm，推荐下载 mm_sd_v15_v2 与 V3_sd_v15_mm，下载完成后放入 ComfyUI/custom_nodes/ComfyUI-AnimateDiff-Evolved/models 目录。

![](img/84e275bf0cd8cccbe056dce383b7ffd7.png)

4. 下载运动 LoRA（可选）

如果需要，也可以下载 motion lora 来影响基于 v2 版本的运动模块，把下载的模型放在 ComfyUI/custom_nodes/ComfyUI-AnimateDiff-Evolved/motion-lora 目录下。

![](img/64b37cdfcb741283d448f3c9686a37f3.png)

5. 下载 VAE 模型

下载 VAE 并放入 ComfyUI/models/vae 目录。比较常用的是 8400 这个 VAE 模型，放进 VAE 文件夹即可。

![](img/c8e808eaf2bcfac0bbe4e72c6e4007fe.png)

6. 下载 ControlNet 模型

下载 ControlNet 模型，放入 ComfyUI/models/controlnet 文件夹。（如果你和本地 WebUI 共用模型，可以跳过此步骤）

#### 用 AnimateDiff 制作视频

在 AnimateDiff 体系中，最关键的节点是 AnimateDiff Loader。它的 model 输入接的是 SD 的 checkpoint 模型；context_options 是可选上下文窗口，传入后动画总长度不受限，不传的话会被运动模块限制在 24 或 32 帧；motion_lora 是运动模块的 LoRA 模型，加入后会改变运动表现。

加载工作流时，可以点击“加载”或者直接把工作流拖到 ComfyUI 界面上。很多节点比较直观，下面我来逐一说明。

![](img/e161dbe2f852977f76af89c8945262c6.png)

**AnimateDiff 载入器**

![](img/2201f3e874be9fb3265a0a68b2ab86eb.png)

Loader 是运行 AnimateDiff 必须的节点，它会输出一个模型，该模型传给采样节点后就会执行 AnimateDiff 功能。

输入参数：

+ model：用于 AnimateDiff 的基础模型。

+ context_options：采样时的可选上下文窗口；传入后动画总长度不受限制。不传的话，动画长度会被运动模型限制在 24 或 32 帧。

+ Motion_lora：可选运动 LoRA 输入；传入后会影响运动表现。

+ Motion_model_settings：运动模型的可选配置。

+ model_name：与 AnimateDiff 配合使用的运动模型名称。

+ beta_schedule：SD 噪声调度程序。sqrt_linear 是 AnimateDiff 的预期用法，饱和度符合预期。linear 也能产生有用结果，建议多试试。

+ motion_scale：改变运动模型生成的运动量——小于 1 则运动减弱，大于 1 则运动增强。

输出参数：

+ MODEL：注入模型以执行 AnimateDiff 功能

AnimateDiff 运动 LoRA 载入器

允许把运动 LoRA 插进运动模型。目前运动 LoRA 只正确支持基于 v2 的运动模型。这些值在模型加载后被冻结，所以不影响采样速度。如果用 LoRA 时感觉变慢，欢迎反馈。已知的基于 v2 模型包括 mm_sd_v15_v2、mm-p_0.5.pth 和 mm-p_0.75.pth。

输入：

+ lora_name：放在 ComfyUI/custom_node/ComfyUI-AnimateDiff-Evolved/motion-lora 目录里的 Motion LoRA 名称。

+ 强度：Motion LoRA 的作用强度。数值过高可能导致最终渲染出现伪影。

+ prev_motion_lora：可选输入，允许把多个 LoRA 堆叠在一起。

输出：

+ MOTION_LORA：motion_lora 对象存储其后链接的所有 LoRA 名称，可以接到另一个 AnimateDiff LoRA Loader 之后，也可以接到 AnimateDiff Loader 的 motion_lora 输入。

![](img/1bded00438bf615e65c646451a1360a7.png)

模型加载模块

![](img/7127bdcac056c309f68db63336b95b15.png)

基础文生图模块，使用前需要加载模型（注意区分是 SD1.5 还是 XL 模型），以及 VAE 加载器。

相关模型要先放进对应的文件夹，否则会报错。

Clip 提示词模块

![](img/03b7d84e58a25f434324b0288dab41a5.png)

输入正向提示词和负向提示词。

ControlNet 控制模块

![](img/7e04c7facae1aed911ce3a2c918e4534.png)

这是一个基础的 ControlNet 设置。根据你要加载的 ControlNet 类型（openpose、tile、depth、lineart 等）来配置。

FizzNodes 提示调度器

![](img/1ef7f9a69247915e1a7a150422c3016b.png)

FizzNodes 提供提示调度器 BathPromptSchedule。

+ pre_text - 提示之前要放在前面的文本（可以填入正向质量提示词）。

+ app_text - 提示之后要放在后面的文本。

![](img/fd731220d5d1d678939b1acf2e148640.png)

K 采样器参数说明

以下是几个关键参数的解释：

+ 步骤（Steps）：一般建议 20 到 30 步，若使用 LCM LoRA，则 2 到 5 步即可。

+ CFG：可以适当调高，超过常规稳定扩散设置。

+ Sampler（采样器）：写实风格和二次元风格分别对应不同的采样器。

+ Denoise（降噪）：除非在做 Vid2Vid，否则保持为 1。进行 Vid2Vid 时可适当降低，让生成结果更贴近原始视频。

![](img/2bae1f6d973a550ef7b31b42b581d19e.png)

输出保存模块

![](img/509a07415aee48a3a0ccde9d81ce26d3.png)

下面是输出节点，最终结果会保存到指定路径：

![](img/53e61c20233ac928eccd0bcddabaa2fa.png)

+ 注意保存图像节点的设置，确保结果存入文件夹。

+ 合并节点默认生成 GIF。要知道 GIF 的画质通常不如单独帧，不过即使 GIF 看起来一般，放进视频里可能效果还不错。

+ frame_rate - GIF 的帧率

+ loop_count - 循环次数，0 表示无限循环。

+ format - 输出格式，比如 GIF、MP4 等。

+ pingpong - 视频会播放完所有帧，然后倒放回来，而不是单向播放。

+ save image - 保存视频的一帧图片（因为视频文件不包含元数据，这是一种保存工作流的方法，如果你不同时保存图片的话）。

生成视频

点击 Queue Prompt 开始生成视频。生成进度可以在 KSampler 节点里的绿色进度条中查看。

在 ComfyUI 的 Windows 终端里，也能看到进度信息和出现的错误提示：

![](img/7975619979fe9c82dd55ecf751d5467f.png)
渲染完成后，视频片段将由 AnimateDiff Combine 节点进行汇总合成。

![](img/f209bdfcedbf8c40f81c21d83a959ffb.png)![](img/b77d7c213d58a4de196aba1d5afdbdd1.png)![](img/52d913d6253a893e2065237857493734.png)

[aaa_readme_00001.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QVNhb65e6oRHfzxKwn0cA3XnnNh)

### 女孩的一生：AI 成长工作流

工作流名称：女孩的一生：AI 成长工作流

这个流程用人工智能还原一个女性从出生到生命终点的完整历程。各时间段对应的画面描述如下：

- 0–10 帧：新生儿女婴躺在婴儿床上哭闹，俯拍视角 — "a new born baby girl lying on a crib crying, top view"
- 10–20 帧：同上（保持婴儿床哭闹场景） — "a new born baby girl lying on a crib crying, top view"
- 20–30 帧：5 岁幼儿 — "a 5 years old toddler"
- 30–40 帧：同上（5 岁幼儿） — "a 5 years old toddler"
- 40–50 帧：10 岁女孩奔跑 — "10 year old girl running"
- 50–60 帧：同上（10 岁女孩奔跑） — "10 year old girl running"
- 60–70 帧：20 岁女性大学毕业，校园场景 — "20 year old woman graduates from college, on campus"
- 70–80 帧：同上（20 岁女性大学毕业，校园场景） — "20 year old woman graduates from college, on campus"
- 80–90 帧：25 岁女性办公室工作，穿职业套装 — "25 year old woman working in office, professional suit"
- 90–100 帧：同上（25 岁女性办公室工作，职业套装） — "25 year old woman working in office professional suit"
- 100–110 帧：35 岁女性抱着婴儿，休闲装扮 — "35 year old woman holding a baby, casual clothing"
- 110–120 帧：同上（35 岁女性抱着婴儿，休闲装） — "35 year old woman holding a baby, casual clothing"
- 120–130 帧：50 岁女性，看着镜头，休闲装 — "50 year old woman, looking at viewer, casual clothing"
- 130–140 帧：同上（50 岁女性，看着镜头，休闲装） — "50 year old woman, looking at viewer, casual clothing"
- 140–150 帧：80 岁女性，看着镜头，休闲装 — "80 year old woman, looking at viewer, casual clothing"
- 150–160 帧：同上（80 岁女性，看着镜头，休闲装） — "80 year old woman, looking at viewer, casual clothing"
- 160–170 帧：90 岁女性，俯拍，躺在医院病床上，穿院服，双眼闭合 — "90 year old woman, top view, lying on death bed, hospital clothing, eyes closed"
- 170–180 帧：同上（90 岁女性，俯拍，躺在医院病床上，院服，双眼闭合） — "90 year old woman, top view, lying on death bed, hospital clothing, eyes closed"

各阶段提示词精确匹配，确保不同年龄段之间画面自然过渡。

![](img/1ed472a30e0459e78fd4b0e9b7cffd53.png)

[aaa_readme_00001.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DBlcb8vbrojB2YxZR6KcD764nyb)

AnimateDiff 的组合方式远不止这些示例。实际上，绝大多数文生图工作流都可以迁移到 AnimateDiff，只需在模型之后加入运动模块和运动 LoRA。若选用 SDXL 检查点，记得挑选匹配 SDXL 的运动模块。

### SVD 图生视频工作流

Stable Video Diffusion，简称 SVD，是 Stable Diffusion 母公司 Stability AI 推出的 AI 视频生成模型。该模型训练数据极其庞大，初始阶段就使用了 5.7 亿段视频片段，总时长高达 212 年。

官方网址：https://www.stablevideo.com/

![](img/748953c51f3d42edca798bd6b7a7ebdc.png)

官网每天免费发放 40 积分，每张图片消耗 10 积分，可生成 4 个视频。SVD 同样可以在 ComfyUI 内运行，支持本地部署，安装完成后便可不限次数免费生成视频。

![](img/75fa361a3ccd45e2543987532f1796b3.png)

### ComfyUI+SVD 文生图与图生视频工作流

工作流名称：ComfyUI+SVD 文生图与图生视频工作流

需下载的模型文件：
- svd.safetensors（输出 14 帧）
- svd_xt.safetensors（输出 25 帧）
- svd_xt_1_1.safetensors（最新版本）

下载链接：
https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt-1-1/tree/main
https://huggingface.co/stabilityai/stable-video-diffusion-img2vid/tree/main

显存建议最低 12G，若本地显存不足，可改用云端服务。模型应放入 ComfyUI/models/checkpoints 目录（如需与 webUI 共享，则放在 SD-Stable-diffusion 模型文件夹中）。

使用流程：

核心节点为 SVD，位置在：条件 - 视频模型 - SVD_图像到视频_条件

文生图流程：先借助 XL 大模型生成图像，再将其转绘为视频。

![](img/7e6475131df084c836b863e3bcfdf6f2.png)

### 图生图工作流

![](img/d214115094d772cdf659163bea5e1ddf.png)

图生图流程：只需上传任意一张图片，参数保持默认设置即可，无须手动调整。

### 参数说明

- video_frames：视频总帧数。svd 对应 14 帧，svd_xt 对应 25 帧。
- motion_bucket_id：数值越大，画面运动幅度越大，默认即可。
- fps：帧率越高，视频播放越流畅。
- cfg：建议范围为 2.5 到 5。

![](img/82461c75e5fed28f0d4a463a78ddf21b.png)![](img/8c210655de09ae528961f549925fed15.png)

运行 SVD 模型的最低显存门槛为 8G。

![](img/60be29fe2a28593a072945ad39956c5c.png)

[SVD_00003.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/F2c1bQF3qobOKZxolYCcTU3Znze)

![](img/0058fdc4128a468828df4b9c7eef07d1.png)

[SVD_00012.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RSFLbGesWorGfoxiUZIc530SnLd)

### CuteYou！照片变卡通手办工作流

这套工作流来自 OpenArt 比赛冠军 rui400，只需一张照片就能制作个性化的卡通手办形象。使用前建议先掌握 ComfyUI 基础，学习完前面的工作流后再尝试。

OpenArt 页面：https://openart.ai/workflows/rui400/cute-you/OWYLMYqWMViEeZXLjtqf

![](img/e7f9247c75aa437a2e4d5df5429da81d.png)

<https://player.bilibili.com/player.html?bvid=1Kj411s7Rc&buvid=XXC2A1FC411BED53E293CD5B040A336979636&from_spmid=main.space-contribution.0.0&is_story_h5=false&mid=a9Sex0Cx1oAzGeAQ9Jfn7A%3D%3D&p=1&plat_id=114&share_from=ugc&share_medium=android&share_plat=android&share_session_id=08b03dda-4b69-4518-b24e-cd78834f9541&share_source=COPY&share_tag=s_i&spmid=united.player-video-detail.0.0&timestamp=1710559673&unique_k=m3chXqU&up_id=10570268&vd_source=fcb0f3a530828c18e94e1f12aea8c348>

延伸阅读：https://www.bilibili.com/read/cv28500125/

### CuteYou 工作流使用说明

![](img/50cd748786575500698dff04f827d51b.png)

工作流名称：cute-youcreate-your-cartoon-likeness-using-1-photo 工作流

![](img/d841125bc61cd757277f8bd5b80aac75.png)

恭喜你，已学完本手册全部核心知识点。随后，你可以根据实际应用场景自行 DIY 工作流，并探索 ComfyUI 的商业变现可能。

![](img/5cd71b29120b69c8f1d5775564ec4bf4.png)

## 第六章：ComfyUI 变现场景

### AI 人像照片变现

借助 ComfyUI 一键式工作流，实现换脸与换场景，单次收费几十元至几百元不等。

![](img/99c9382e4a033970606bbe49e60eaa6b.png)

### B 端定制工作流

面向企业客户提供定制化工作流，例如室内设计、视频制作等，起步价通常在几千元。

### 会员付费模式

基础工作流免费用于引流，高级工作流收费。众多抖音和 B 站 UP 主会发布免费工作流，将用户导入私域并收取会员费。

### 工作流商品销售

小红书、闲鱼等平台均有店铺上架工作流文件，售价从几百元到几千元。

![](img/9301bd73dc398083cab0b2e68a8ed50c.png)![](img/c486f85c4604cde9006f91488481179b.png)

## 附录：

### 实用插件清单

ComfyUI 支持多种插件，能提升用户体验和功能。

| 插件名称 | 插件介绍 | 星级 |
| --- | --- | --- |
| [ComfyUI-Manager](https://github.com/ltdrdata/ComfyUI-Manager) | 插件节点管理 | 必装 |
| AIGODLIKE-ComfyUI-Translation-main | 界面汉化工具，让中文用户更易上手。安装后在设置中切换语言 | 必装 |
| [Custom-Scripts](https://link.zhihu.com/?target=https%3A//github.com/pythongosssss/ComfyUI-Custom-Scripts) | 自定义脚本扩展 | 必装 |
| sdxl_prompt_styler | 提示词风格样式插件，支持自定义图像生成风格，提升创作灵活性 | — |
| [OneButtonPrompt](https://link.zhihu.com/?target=https%3A//github.com/AIrjen/OneButtonPrompt) | 中文输入提示词插件，让中文文本生成更便捷 | — |
| [AlekPet](https://link.zhihu.com/?target=https%3A//github.com/AlekPet/ComfyUI_Custom_Nodes_AlekPet) | 节点中文翻译工具 | — |
| ComfyUI-AnimateDiff-Evolved | AnimateDiff 视频生成节点 | — |
| ComfyUI-Impact-Pack | 人脸修复插件 | — |
| ComfyUI-WD14-Tagger | 提示词反推工具 | — |
| UltimateSDUpscale | 高清图像放大插件 | — |
| workspace-manager | 工作流管理插件 | — |

插件可通过 GitHub 下载，按说明安装即可。

### 本手册工作流资源

本手册涉及的部分工作流已上传网盘，方便操作时对照参考。

基础类：文生图、图生图、面部修复、LoRA 接入、高清修复、效率工作流
进阶类：IP-Adapter、Controlnet、AnimateDiff 动画、SVD 文生视频、女孩一生工作流等

夸克网盘地址：https://pan.quark.cn/s/444d90d4abc9

### 官方工作流示例

ComfyUI 官方提供了大量常用工作流节点。访问 ComfyUI GitHub，进入 comfyui examples 页面即可查看。

网址：https://comfyanonymous.github.io/ComfyUI_examples/

![](img/921c4a89876fbe124220a9574088d2fb.png)

官方已准备好多种实用工作流，只需保存图片，拖入 ComfyUI 界面，即可自动识别并加载。

### OpenArt.ai 平台

https://openart.ai/workflows/dev

OpenArt.ai 是一个基于 AI 的在线绘画与图像编辑平台。无论你是艺术家、设计师、作家、游戏开发者还是市场营销人员，都能在这里找到合适的 AI 图像生成器，把创意变为现实。该平台汇集了大量海外工作流资源，包括之前非常火爆的“女孩一生”案例。

![](img/5f08593669c12deec50c3f3ce4f8ceec.png)![](img/119f2346ecf8aa6d506fd961285b90e7.png)

### 作者联系方式

我是行者，AI 破局项目初创合伙人，公众号“细节控”的主理人。欢迎与我交流 AI 绘画、人工智能视频以及 ComfyUI 工作流的玩法和变现方式。

微信：joshes