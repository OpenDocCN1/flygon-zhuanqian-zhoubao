# 《ComfyUI知识宝典：新手入门和使用教程》

> 来源：[https://jrnoijjrwm.feishu.cn/docx/XSoDdlZaBodYKvx1DFocNgWcnPg](https://jrnoijjrwm.feishu.cn/docx/XSoDdlZaBodYKvx1DFocNgWcnPg)

大家好，我是行者，破局新人，谱白灰战队成员，公众号行者AI绘画视频的主理人。

加入破局后刷了很多精华贴，看了很多高手无保留的操盘分享，思维和认知获得到了很大的拓展。 深刻地感受到了破局真诚，利他的气氛。感谢破局，感谢所有的分享者，链接同频者， 一起成长。

本篇分享一下我在AI绘画--ComfyUI工作流的一些分享，希望能帮助到对comfyui感兴趣的朋友。

主流的AI绘画Mindjourney和Stable Diffusion两大工具平台，各有优势。业内玩家通常会多种工具结合使用（使用ChatGPT生成提示词，MJ中生成图片，在SD中重绘，然后使用PIka,SVD等工具生成视频，最后放到剪映中合成短视频）。

ComfyUI和webUI都是Stable Diffusion的应用分支。ComfyUI是AI绘画的新秀，其独特的工作流机制+显存占用优化，吸引了更多的开发者和个人使用者。

## 手册导读说明

为了能让不同的AI绘画爱好者快速入门和使用ComfyUI，我特意制作了本手册导读说明，希望能帮忙不同水平的朋友更好地学习。

> 如果是没接触过AI绘画，想了解Stable Diffusion，

> 我个人的建议是看完第一和第二章节，学习Stable Diffusion：基础知识介绍篇，然后再去破局星球的看AI绘画航海手册，加入AI绘画小航海实操后再来学习。ComfyUI对完全无基础的小白用户不太友好。

> **章节推荐：**

1.  第一章节:常见AI+应用常见--建立基本认知

1.  [第二章节：模型Checkpoint、VAE（变分自解码器）、](https://jrnoijjrwm.feishu.cn/docx/XSoDdlZaBodYKvx1DFocNgWcnPg#part-PJvgdFL5PoHbV6xXwALcyL3SnMg)Embeddings、认识和理解LORA

>

> **如果你有Stable Diffusion基础，想**学习ComfyUI，但是不知道怎么入门，

> 有SD基础的用户，学习ComfyUI会比较快，这也是本手册的主要用户。

> **章节推荐：**

1.  第三章节：ComfyUI基础知识篇

1.  第四章节：ComfyUI基础工作流使用说明

> 完成这2章节的工作流学习后，再进入第五章节--进阶工作流的学习。

>

> **如果你是已经在熟悉使用ComfyU**I了，那么请往第五章节，查阅进阶工作流，

> **章节推荐：**

1.  ip-adapter 灵活工作流

1.  instantID 真人换脸工作流

1.  animatediff  文生视频工作流

1.  [SVD图生视频工作流](https://jrnoijjrwm.feishu.cn/docx/XSoDdlZaBodYKvx1DFocNgWcnPg#part-WZoJddJM7oyQNlxfpCqc8bbVn8g)

1.  照片转卡通手办原创工作流《CuteYou!》

1.  第六章节：ComfyUI的几种变现场景

>

**本手册目标和学习路径：**

> **手册目标：**

> 1、建立对于AI绘画，AI视频常用应用场景的认知。

> 2、了解Stable Diffusion AI绘画的基础知识点。

> 3、学会搭建和使用ComfyUIi工作流，一键换脸，真人转卡通工作流等

> 4、尝试DIY工作流，应用到实际场景中，用AI赋能。

>

> **学习路径：**

> 1、阅读本手册。

> 2、根据手册内容，进行实操训练

>

> **你将收获：**

> 1、掌握一门新的AI绘画工具，ComfyUI工作流使用技能

> 2、入门AI视频，学会animatediff视频的制作方法

> 3、了解AI绘画（视频）行业变现场景

>

![](img/fedf954ee0b9e40ca36e70a342a888cf.png)

## 第一章节：常见AI+应用场景

### **AI短视频**

AI生成的视频，更容易吸引眼球，AI在加速视频内容的进化，AIGC给创作带来了想象的翅膀。（央视已经使用AI短视频了）。OpenAI的Sora，也带来了短视频的革命性突破。

绝了！AI视角下的神州大地 每一帧都是屏保

<https://player.bilibili.com/player.html?bvid=14u4m1g7yB&spm_id_from=333.337.search-card.all.click&vd_source=fcb0f3a530828c18e94e1f12aea8c348>

【视频生成模型】一口气看完openAI-sora的48个示例视频以及文字描述

<https://player.bilibili.com/player.html?bvid=1nx4y1y7Mt&spm_id_from=333.337.search-card.all.click&vd_source=fcb0f3a530828c18e94e1f12aea8c348>

### **AI写真摄影**

在AI摄影领域，ComfyUI的工作流模式，很好的带来了效率的提升。在comfyui中，选择一张要替换的人脸，再上传一张姿势的参考照片，输入提示词，即可生成一张以人脸为参考风格的图片。

![](img/e5742911d32d997f6e32f4dcd1d914fe.png)

左侧是原图，右侧是AI换脸的创意写真图。

![](img/9586929a5b24bb3eb9b04e7e615b9a3f.png)

![](img/b45596eb23ff11a962ce79315e5bd519.png)

小红薯上的AI写真定制是新手入门容易取得正反馈的项目：

![](img/79d933c73d815fc8035b4fe68e919dd9.png)

![](img/22b0da54b5b5b6b357f84fc249299944.png)

破局AI写真快闪项目之后，小红书的AI写真已经杀疯了。。。

![](img/1484ddd35f31cb48f8a7622112b103e4.png)

### **AI美女号**

另外，抖音上已经有很多的AI美女视频号，视频质量方面几乎可以以假乱真了。比如下面2个账号。抖音现在刷到视频，都养成了先仔细看下是不是真人的习惯了。这种AI美女视频号，涨粉非常快。

![](img/3a583a326971b30990971e3cb9ecc9fb.png)

![](img/a445b7f8e59f8c41afe4df7972848aed.png)

### 老照片修复

使用AI工具，可以将历史悠久的人物（老照片）进行修复。下面是用AI还原李世民。

![](img/5b8ab8249a468b828cfed33a013ee7e2.png)

![](img/dc6c5ce0797e6f0249d088ee5572b8b0.png)

![](img/846f830488a9311bd7493680fc049370.png)

### 热播影视剧  Q版人物

热播电视剧的Q版人物，一方面不缺流量，IP也能带来一波回忆杀，轻松涨粉过万。下面这组图是一只小鹿鸭的作品，在某音和某书都有很好的数据。

![](img/5038c3ada4076102ab709bf42448ae09.png)

麻辣滚烫后小红薯一波贾玲Q版风：

![](img/90c0a6c8d95581f0f105d4a5aad23569.png)

![](img/f00292351bc0b7e903a20bfed85a5050.png)

### 手办盲盒

用AI制作手办盲盒

![](img/1e8a328e5492980da8ff29b4991e2ed9.png)

![](img/907a66ddcb52f3728d6fed0ee90c6c92.png)

### 视频转绘

视频转绘技术已经很成熟了，使用SD，comfyui等工具，可以轻松将真人（动漫）视频进行风格转绘。

![](img/832b377cc5af6013afa3c0d1630c3ccd.png)

[cd3dd996-d16b-4811-b53a-f78b180c5166_2024-02-23_10-25-05.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FZdMbPotUoE9U5xaIeucR7XGnDb)

### AI艺术字

AI艺术字，自去年在AI加持下，一直火到现在。现在某音，某书已经有着非常多的风格。

![](img/bedbf8c7ece019a4c6bf9d3f8814cbe4.png)

![](img/88c030591bd2b02523480ed3123fb110.png)

> 当然应用场景不只是这些，AI经过去年1年的进化，已经诞生了很多现象级应用。除了去年的机甲美女，赛博机车，艺术二维码，AI幻字。今年随着AI视频和SORA的发展，AI的应用必将很多创新的玩法。

![](img/c0db895502fd08b2015e48ded5a1aa9c.png)

## 第二章节：Stable Diffusion基础知识

Stable Diffusion，是一款强大的AI模型，让我们能够创造出惊**人的**艺术作品。本文将为您介绍如何安装Stable Diffusion的基础知识。安装、常用模型（checkpoint、embedding、LORA）等。

> **教程目标：**

> 1、建立对于Stable Diffusion的基础认知。

> 2、了解SD的底层原理：部署和安装，模型，VAE，lora

> 3、了解SD1.5和SDXL大模型的差别

> 4、AI绘画lora的分类和使用方法。

>

> **学习路径：**

> 1、阅读本手册。

> 2、根据手册内容，进行实操训练

> 3、非新手、小白用户，可直接跳过本章节，直达第三章ComfyUI基础知识

### 安装Stable Diffusion

Stable Diffusion的安装可能是第一步，但它绝对是重要的一步。以下是一些安装方式：

+   **秋葉aaak整合包**：[可在B站搜索，秋葉aaak。Stabl](https://www.bilibili.com/video/BV1iM4y1y7oA/?spm_id_from=333.999.0.0&vd_source=fcb0f3a530828c18e94e1f12aea8c348)e Diffusion整合包有适合不同环境的版本。最新的WEBUI版本是【AI绘画·24年3月最新】Stable Diffusion整合包v4.7发布。

+   **云平台：**仙宫云、揽睿、青椒云等云平台，平台都做了Stable Diffusion WEBUI以及Comfyui的线上版本，可以在云平台上租用服务器使用。

### **模型Checkpoint**

Checkpoint文件对于训练模型的作者和使用者都至关重要。它们包含了模型参数和优化器状态等信息，是训练过程中的状态快照。对于使用者而言，可以将 Checkpoint 文件理解为一种风格滤镜，例如肖像、漫画、水墨、写实风等。通过选择对应的 Checkpoint 文件，您可以将 Stable Diffusion 模型生成的结果转换为您所选择的特定风格。

下载Checkpoint文件时，请查看相关的模型说明，作者通常提供了文件和使用说明，以帮助您更好地使用和理解文件。

![](img/429e80a931dc8713724c1096b563e596.png)

Checkpoint按画风可以分为三类：

![](img/06b6887c223957b0a95c5cbb2a48d906.png)

**官方发布的Stable Diffusion1.4/1.5/2.0/2.1等模****型效**果都比较一般，现在大家用的比较多的，都是私炉模型。目前主流的模型下载网站有:HuggingFace（需要开代理）、Civitai（需要开代理） 、吐司、哩布等。

![](img/65cac6399cb0064dbf6a9510393afff0.png)

SD模型分为SD1.5和SDXL大模型两种类型：

Stable Diffusion XL 简称 SDXL，是最新的图像生成模型，在它出现之前，Stable Diffusion已经有2个大版本在用了，Stable 1.5和Stable 2.1。SDXL 1.0 在 stable 1.5的基础上做了改进。下载模型时要注意是SD1.5还是XL模型，SD1.5的lora和controlnet模型无法再SDXL模型上使用。

### **SDXL大模型**

**1.更有艺术感的图像**

SDXL 1.0 在色彩的鲜艳度和准确度方面做了很好的调整，对比度、光线和阴影都比上一代更好。

![](img/2e54017984f77b021d5b04cbba54208a.png)

SDXL 1.0 在光线上把握更加精准，光线效果、色彩对比更加真实。

![](img/52308ee32310481b3752ff35a1472951.png)

2.**更真实的图像**

而有了SDXL之后，就可以一步到位生成照片级的图像，SDXL默认生成1024*1024，而stable之前的图片是512*512，像素大小提高2倍，更清晰

![](img/afcdd03715fd649de7fabb4f48fe72b4.png)

**3.支持绘制不同风格的图片**

这个镜像自带了一个风格插件，用于实现 Stability AI 官方绘图产品中的绘图风格功能，使用这个插件，可以绘制不同风格的照片，看下边的选项很多，有3D、动漫、照片、数字、线画、插画、像素等很多风格。有了这个确实可以抛弃很多大模型和Lora模型了，所以说SDXL确实进步很大，建议大家试试。

![](img/8d9e77005fc7e40a036c500f8a8f8f3d.png)

![](img/ea9858584178ec8cc54597b3144f7535.png)

4.实际使用时，需要注意以下几点：

+   负面提示：与1.5、2.0版本相比，负面提示不再像之前那么必要了。许多常见的负面词汇是无用的，比如“Extra fingers”。

+   关键词权重：对于SDXL模型来说，1.5版本的权重很高。如果你要复用1.5模型的提示，可能需要降低权重。减少权重的效果比增加权重更好。

+   安全扩散：一定要使用safetensor版本的模型，它更安全，不会在你的机器上执行代码。

+   精修强度：为了获得最佳输出效果，请使用低强度的refiner。

+   Refiner：为了得到更好的效果，请使用一张有噪声的图片来使用refiner。

+   图像大小：SDXL模型的原生大小是1024×1024像素。虽然SDXL支持不同的宽高比，但图像质量对大小很敏感。以下是Stability AI官方图像生成器的尺寸，建议采用，如果需要更大尺寸的照片，可以再使用高清化放大。

+   21:9 – 1536 x 640

+   16:9 – 1344 x 768

+   3:2 – 1216 x 832

+   5:4 – 1152 x 896

+   1:1 – 1024 x 1024

+   ControlNet：ControlNet的模型基本都迁移到SDXL了，但是比较可惜的是tile模型还不能在SDXL中使用

### **VAE（变分自解码器）**

VAE负责将加噪后的潜空间数据转为正常图像，可以简单理解为模型的调色滤镜，主要影响画面的色彩质感。目前大多数新模型在文件中已经融合了VAE，还有一些作者会在model card中推荐合适的VAE。

VAE文件后缀一般是.pt，或者是.safetensor，存放路径是将VAE文件也放在models/Stable-diffusion文件夹下，然后将文件名改成和模型名一致，再在后缀.pt前添加.vae字段，这样就可以在加载模型时选择自动加载VAE了。

![](img/553e90fdb32c492b51bed20085b7b033.png)

### **Embeddings**

Embeddings技术可以将输入数据转化为向量表示，以便模型更好地进行处理和生。Embeddings可以用于控制人物特征、动作和风格。与其他模型（如LORA）相比，Embeddings的大小较小，更加方便存储和使用。它通常用于生成特定的样本，而不需要手动输入大量描述词汇。下面是一些常用的Embeddings：

+   **特定人物形象**：例如Corneo's D.va，这些Embeddings用于控制特定角色的特征。

+   **风格Embeddings**：用于控制生成图片的风格。

+   **画风Embeddings**：用于赋予生成图片不同的画风。

+   概念（Concept）Embeddings：用于实现不同概念或主题的图片生成。

+   **服饰Embeddings**：用于控制角色的服装。

![](img/82d427de816843b4cd8fd53cf25f0715.png)

**在C站或者liblibai网站上，可**以下载到常用的负面embeddings：

badhandv4、EasyNegativeV2（针对二次元模型训练的，解决肢体混乱、颜色混杂、灰度异常等等一系列负面问题，触发词easynegative）、Deep Negative V1.x（针对真人模型训练的。解决包括错误的人体解剖结构、令人反感的配色方案、颠倒的空间结构等等问题。触发词NG_DeepNegative_V1_75T。）

![](img/e3990973248d85b186726830030eb9a2.png)

### **LORA**

LORA是一种重要的技术，用于改善整体的画风，使生成的图片更具特定特征。LORA模型可以被用来实现以下几种效果：

![](img/6072146113cb9166ebc4d7e37dd722cb.png)

+   **人物角色LORA**：用于控制特定人物的外貌和特征。

+   **画风LORA**：改变生成图片的整体画风。

+   **概念（Concept）LORA**：用于实现特定概念或主题的图片生成。

+   **服饰LORA**：用于控制角色的服装。

![](img/3eb59141d9030932017d69380c7786a8.png)

**新手必备的lora：**

Detail Tweaker LoRA (细节调整LoRA)、leosam's filmgirl 胶片风 lora、Adjuster 衣物增/减 LoRA、Polaroid LoRA（拍立得LORA）、娜乌斯嘉角色lora、墨幽角色LoRa、国风未来lora、汉服宋服lora、小李国风系列。

需要注意的是，在LORA作者的信息总中会介绍  LORA 模型对应的底模和触发、权重，需要注意查看。

![](img/b99dbcf1d2c00de09e351ded0faa4458.png)

**加载LORA扩展模型方法：**

SD1.5版本：我们点击文生图下面红色小按钮，就可以显示扩展模型选项。

SD1.6版本如下图：点击窗口中的lora，TAB页切换。

![](img/3f9667af1a636be9e484554858decae5.png)

点击lora图片上的图标，可在弹出窗口页面维护触发词和权重，下次使用时可自动带出。

![](img/06b1fba11b7e6dc473c058418cc1df25.png)

在设置——扩展模型中，可以设置一些细节。比如设置模型展示方式是卡牌还是缩略图，卡牌宽高尺寸、LORA模型加载权重等等。

![](img/73e5e8d38f13aac48687052c8e2a5e07.png)

**LORA实际应用:**

使用真实系大模型+角色LORA，就可以得到一个真人coser形象。结合controlnet还可以设计角色的姿势及构图，定制自己的作品。

**人物角色模型：**

![](img/afac5ab7d25dec88382a1932b74c0114.png)

idillustration互联网插画风模型：

![](img/224a030e3638e6428fa00f55b0fb3c06.png)

**真实室内模型_realistic** interior design v1：

![](img/7a694114cba93c76b778d68af3d3d102.png)

**永一丨凤冠霞帔：**

![](img/0d66e27f4754cb11d8cb6cc2bb845444.png)

当你想强化作品中某种方面的特质时，可以叠加使用多个lora，例如使用人物+服装+风格lora来生成图片。具体使用时，你可以通过控制不同lora的权重，使得作品更像某一种lora。

> 学习完这个章节后，相信你对Stable Diffusion已经有了一定的基础了解。接下来的章节，就会转入comfyui，开始进入本手册的重点。

![](img/d1d451e2fee12d9fe8ec3d5d3efbc57f.png)

## **第三章节：**ComfyUI基础知识

介绍完Stable Diffusion的基础知识后，我们开始来介绍ComfyUI。本章节为comfyui的基础入门篇。

> **教程目标：**

> 1、了解 ComfyUI 的基础知识，建立认知概念。

> 2、了解ComfyUI 的优缺点，确认是否选用ComfyUI工具。

> 3、学会安装和部署，配置模型和lora，安装节点和工作流

> 4、使用秋叶启动器进行ComfyUI管理。

>

> **学习路径：**

> 1、阅读该手册。

> 2、根据手册内容，进行实操训练

> 3、有ComfyUI工作流使用基础的可跳过本章节

###

### ComfyUI是什么？

ComfyUI 是一个基于节点流程式的stable diffusion AI 绘图工具， 你可以把它想象成集成了stable diffusion功能的substance designer， 通过将stable diffusion的流程拆分成节点，实现了更加精准的工作流定制和完善的可复现性。（但节点式的工作流也提高了一部分使用门槛。）

**ComfyUI的操作区域：**

![](img/cdedb99c57aec656e30ad2b99a534fc7.png)

**WEBUI的操作区域：**

![](img/fa910b2540b363ffe47ae7610f55a1d0.png)

**从两张图的对比可以看出：**

1.底层的逻辑都是一样的：模型，VAE，参数设置区域，图片生成区域

2.WEBUI可视化界面，对新手又好。comfyui界面简洁，入门门槛比较高。

### 使用ComfyUI有哪些好处？

ComfyUI为Stable Diffusion提供了一个强大的节点流程操作界面，带来了更多的自由度和可复现性，同时降低了显存要求。ComfyUI生成图片时的速度相较于WebUI有10%~25%的提升,对显存占用小，现在8G显存就可以在comfyui上使用XL工作流了。

除了显卡优化以外，ComfyUI是一款易于上手的工作流设计工具，基于工作流节点设计，可视化工作流搭建，快速切换工作流，除了支持文生图，图生图，高清修复，面部修复，局部重绘，LORA等工作流节点，还支持多种插件，如Reactor、Controlnet、IPAdapter和AnimateDIFF等。

对应企业内部的工作流，可以搭建好工作流后，一键运行。比如一键替换背景，抠图。或者摄影类，搭建摄影工作流。comfyui节点流的一个很大优点是，你也可以直接导入别人分享的工作流，加载即可用。

### ComfyUI和SD WEBUI的优势和劣势对比

| ComfyUI和WEBUI对比分析 |  |  |
| --- | --- | --- |
| 优势 | 显存优化 | 低显存要求和快速启动： 在本地WEBUI使用中，SDXL 1.0 对GPU 的要求是N卡 12GB VRAM，使用SDXL模型绘画需要更多的显存资源，提高了SD XL模型的使用门槛。ComfyUI生成图片时的速度相较于WebUI有10%~25%的提升,对显存占用小，现在8G显存就可以在comfyui上使用XL工作流了。 |
|  | 灵活性 | 更高的生成自由度： ComfyUI允许用户自定义工作流程，调整模块连接以获得更灵活的生成效果。 |
|  | 共享模型 | 与Web UI共享环境和模型： 用户可以同时使用ComfyUI和Web UI，并且可以共享模型和环境。 |
|  | 可复现性 | 用户可以构建自己的工作流程，导出流程并与他人分享，同时在出现错误时能够清晰地定位问题。 |
|  | 图像还原功能 | 生成的图片可以还原整个工作流程，模型选择也会被保存。 |
| 劣势 | 操作门槛 | 操作门槛高： 使用ComfyUI需要具备清晰的逻辑和操作理解，相较于Web UI，有一定的学习门槛。 |
|  | 用户体验 | ComfyUI可灵活DIY的工作流模式对普通用户有一定的使用门槛，WEBUI的可视化操作界面对用户友好，可以很快找到需要的插件，使用方便。 |
|  | 插件丰富性 | 生态不如Web UI多： 相对于Web UI，ComfyUI的生态系统较小，虽然包含了常用的插件，但Web UI仍然拥有更多可用插件。 |

ComfyUI为Stable Diffusion提供了一个强大的节点流程操作界面，带来了更多的自由度和可复现性，同时降低了显存要求。它是深度学习领域的一项重要工具，对于那些希望深入了解和利用Stable Diffusion技术的用户来说，是一个不可多得的选择。

### 如何下载和安装ComfyUI

ComfyUI的使用也有本地部署和云平台使用2种方式。本地N卡（NVIDIA显卡），显存4G以上，即可选择本地部署的方案。（Comfyui对显卡的要求大幅降低，webUI要8G显卡才能玩得好）

下面是comfyui安装的几种方式：

**1.官网纯净版下载**

GitHub地址：https://github.com/comfyanonymous/ComfyUI

1.  首先从官方的github连接上找到最新的release包，下载下来，解压即可使用：

![](img/0c3417e2bca0b3b65717ef1e036fe280.png)

1.  点击进入Releases，点击下面的"Download link with stable pythorch 2.1 cu121"以下载安装包。

https://github.com/comfyanonymous/ComfyUI/releases

![](img/4ed0a8b959098fb346939af095631d5d.png)

1.  解压安装包到合适的位置，打开文件夹我们可以看到“run_nvidia_gpu”文件，双击就能启动 ComfyUI 。

![](img/970fe7fc3b0be71159bdeb9b4ee9b562.png)

1.  run_cpu.bat 点击启动程序是CPU模式，无显卡可使用，绘画速度慢，一些插件无法使用。

1.  runm_nvidi[a_g](https://so.csdn.net/so/search?q=gpu&spm=1001.2101.3001.7020)pu_bat 此文件启动程序则是gpu模式，根据显卡的配置，显卡越好，绘画的速度越快。

![](img/ec39a85bc2e9b1efcf2566e01b2f8f67.png)

浏览器会自动打开打开访问地址，加载默认的文生图工作流。

**2.使用整合包**

注意，官方纯净版初始安装中不包含模型和插件。为了方便使**用，也可以下载com**fyui整合包，比如秋葉aaaki大神、Blender无限圣杯、铁锅炖，整合了很多插件、模型、工作流。

**      新手用户，本地部署**，首选B站 秋葉aaaki大神的整合包。【AI绘画】ComfyUI整合包发布！解压即用 一键启动 工作流版界面

**使用教程：****h**ttps://www.bilibili.com/video/BV1Ew411776J/?spm_id_from=333.999.0.0

**整合包网盘链接**：https://pan.quark.cn/s/d352df2aa519

![](img/b71ddb3e26eb3d4080928ed52fdd9f68.png)

3.云平台使用

ComfyUI云平台推荐使用仙宫云，揽睿这2个云平台。 当然哩布和吐司也提供了在线使用comfyui工作流的能力了。

新手用户在使用comfyui工作流时经常遇到工作流安装，模型下载的问题，为了方便大家使用和体验ComfyUI，我在仙宫上部署了一个云端comfyui镜像包，开放给大家使用。

1.**镜像包介绍**

名称：行者AI绘画视频  摄影+视频工作流

注册地址：[https://www.xiangongyun](https://www.xiangongyun.com/register/1W8BDK).com/register/1W8BDK

镜像地址：[https://www.xiangongyun.com/image/det](https://www.xiangongyun.com/image/detail/2b6e9187-cb85-4ebd-89ee-00a19f83d1dd)[ail/2b6e9](https://www.xiangongyun.com/image/detail/98308b39-7d4c-5735-907c-a9b913819bc1?r=1W8BDK)187-cb85-4ebd-89ee-00a19f83d1dd?r=1W8BDK

新用户点我的邀请链**接**，可获得仙宫云5元新用户奖励  ，体验2个小时的4090作图时长。

镜像包支持多语言，已安装并配置好了Animatediff，IP adapter，Face ID，InstantID,内置一些常用的lora。顺带分享了我觉得比较实用的一些工作流.

2.**部署方式**

注册，登录后进入控制台。

1.点击部署新实例

![](img/695e25c84555a766a9ef646393424ff8.png)

2.在弹出的页面中选择RTX 4090，在镜像选择中---社区镜像---中搜索行者。

在社区镜像中---输入行者，点击选中

![](img/67ed8ac912267ba67efacdc63838f5cb.png)

![](img/8fb5088dd80b4867459851f8291bb078.png)

![](img/14d60a9e92b33004675193613b3d7caa.png)

3、选择 RTX4090 或者 RTX4090D（优先）显卡

选择显卡：4090 或者 4090 D 选择一个

![](img/5f726992cbf33e7e16d5f49a20497296.png)

4、选择显卡后，点击右下角的确认部署

![](img/eaac01effcfa9a5640161ba92414ec09.png)

5**、等待部署：（预计需要 2-3分钟**），部署完成在容器中点击仙宫云OS运行。

部署大概2-3分钟，耐心等待部署完成。

下面的是部署完成的图片，点击仙宫云OS，进入桌面。

![](img/1cca5ad262e7e27781aa6242feba7a14.png)

6、进入主页，打开 ComfyUI 图标，启动程序。

点击 ComfyUI 图标，启动程序。

![](img/d79348e9c5eaac3737f3bad47de5c238.png)

启动后，会弹出Mixlab插件的升级提示，点击close。

![](img/e34da08a0c0c2b8745b7843c83aace89.png)

7、**加载工作流（镜像内置）**

镜像内置了常用基础工作流。点击左侧的工作流加载图标，即可打开内置工作流。

镜像内用的是ComfyUI 旧版前端界面，如果想用新版本，可以在设置菜单切换。

可以点击** Browse** 加载本地工作流。

![](img/419cff231c4fafcc9496b42469eec9ba.png)

打开工作流，选择好模型和输入提示词，点击左上角的添加提示词队列。

8、**关机**

不使用镜像的时候，记得在容器实例页面操作销毁。

（不要存储镜像，否则会收取镜像空间费用）

记得一定要销毁，一定要销毁，一定要销毁，否则会持续扣费。

![](img/0c18a17ed71d52714a8aa573d1df575c.png)

如果大家害怕会忘记关键，可以选择定时关机。

![](img/fbff64e95c9532ce27bf0e9ba9e7463f.png)

**内置工作流**

镜像包整内置了当前热门的IPAdapter FaceID，InstantID，AnimateLCM，Portrait Master肖像大师，Animatediff视频动画,sdxl_lightning,Stable Cascade等工作流.大家快去愉快玩耍吧。在左上角的Workspace插件中，即可打开内置工作流。当然也可以点击Import插入本地工作流。

![](img/87fd8129e51db0b31cdf39ab040e115b.png)

### 配置模型、LORA

ComfyUI整合包虽然自带了pytorch和stable diffusion环境，但是不包括模型，所以需要将模型放置到ComfyUI对应目录中：

1.  大模型应放入"ComfyUI_windows_portable\ComfyUI\models\checkpoints"，

1.  VAE模型放入"ComfyUI_windows_portable\ComfyUI\models/vae"，

1.  Lora模型放入"ComfyUI_windows_portable\ComfyUI\models/loras"。

![](img/ea910a1fbd19abebc743e73e6d66df3f.png)

如果你本地电脑中有使用过WebUI，那么你的模型文件通常是放在stable-diffusion-webui目录下的，复制过来就会很浪费空间，所以ComfyUI的作者提供了使ComfyUI和Web UI共享相同的模型，以避免重复拷贝大量模型文件，

**修改方法：**

1.在ComfyUI目录中找到这个叫做 extra_model_paths.yaml.example的文件，并将后缀名example去掉：

![](img/035c00ad1019fd695dfb007ca7da1d07.png)

2.用记事本打开extra_model_paths.yaml文件，替换你本地webUI的路径地址：

把里面 base_path的路径改成你的 webui 的地址。比如我的是“F:\novelai-webui-aki-v3A”

![](img/e61df07b53540822c5891af717ba0fbb.png)

3.controlnet地址需修改成WEBUI的 controlnet 模型安装目录，“extensions\sd-webui-controlnet\models”。

启动ComfyUI就可以在模型栏读取到本地模型了：

![](img/d87fc960d441db87ad7665370796bf2a.png)

### **节点安装和工作流管理**

ComfyUI是典型的工作流模式,了解ComfyUI的工作机制的最佳方法是了解工作流的底层运行逻辑。有使用SD WEBUI基础的会比较快入门。

1.加载默认工作流

点击**“加载默认”**，加载文生图工作流。

工作流遵循的是SD模型的基本运行逻辑。也就是文本/图形prompt输入—潜空间（latent）解码这么一个过程。

2.加载预设好的工作流

通过菜单加载，导入设置好的工作流。

![](img/d26d406888844ade82933fee8e7eedbd.png)

3.**新建节点**

右键，在弹出的窗口中选择新建的节点：采样器，加载器，Animate Diff等。

也可以双击，调出搜索器：输入关键字，检索确认

![](img/e502b970076a498232cb12cac0bc2997.png)

4.**安装节点**

ComfyUI的插件节点管理体系，每个人都可以自行安装节点。一般来说，根据所需要的插件来安装对应的节点。

![](img/5d7e3eaee887e45e06908c1151138600.png)

在打开工作流，如果有缺少的节点，进入工作流后在界面上会有提示，在管理中，点击安装缺少节点。

![](img/24c7b9be323cb80ed729469ee35ee159.png)

### 更新ComfyUI

如果后面需要更新ComfyUI，可以直接使用ComfyUI中的update脚本，不需要重新下载和配置：

1.  在"ComfyUI_windows_portable\update"文件夹中找到"update_comfyui"和"update_comfyui_and_python_dependencies"两个文件。

1.  使用"update_comfyui"来更新ComfyUI，等待出现"Done"表示更新成功。

![](img/40c39c3292be06d0238a963b8712bc74.png)

1.  关于配置环境的更新，一般情况下不需要进行，除非有特殊需求。

1.  注意：comfyui新版本不要急着更新，否则容易出现更新后原先的工作流无法使用。(插件版本和comfyui不兼容，等插件适配后再升级好点）,本地部署的话建议更新前先备份一下。

### 使用秋葉启动器管理ComfyUI

秋葉aaaki大神做了comfyui整合包（见上面的安装章节），支持管理ComfyUI，这对Comfyui的使用者来说，是个好消息。

1）启动器安装

1.本地有部署webUI整合包（含秋葉aaaki启动器），从整合包中找到A启动器，复制出来，粘贴到comfyui目录下即可使用。

![](img/ca7f13df9d153710f8e57c6fcf4d1477.png)

2. 没有启动器的小伙伴，可以前往B站--秋葉aaaki的视频中下载（视频中有介绍使用方法）

地址：[【AI绘画】绘世启动器正式发布！一](https://www.bilibili.com/video/BV1ne4y1V7QU/?vd_source=fcb0f3a530828c18e94e1f12aea8c348)键启动/修复/更新/模型下载管理全支持！

2）将启动器复制到comfyui目录

双击启动器，启动后会自动下载组件，耐心等待下载完成即可。

![](img/affc70ccbfc624950975361ee3767bd2.png)

3）启动ComfyUI

主界面跟webUI一样。左侧是菜单，中间是文件目录（点击可直接打开），右下角的启动按钮。可在扩展界面中进行插件管理（更新，切换版本，卸载）

![](img/de32fc97256db6da13ccec94e3baecc6.png)

下载完成后会自动打开启动器。在界面上点击“一键启动”即可启动ComfyUI

弹出的一个命令提示符会有启动说明：

![](img/8e7042c9b1c81de1ba389422bf0f3f01.png)

自动打开默认的工作流：

![](img/22ef0fbb8135f0b8fc67f62cf6f6ac93.png)

1.  使用comfyui整合包，可以在整合包的插件管理中进行更新。

![](img/ca69b2f84583eb151021b3d2f935414e.png)

> 本章节系统地从comfyui介绍，优势和劣势的对比分析，以及系统讲解了使用comfyui工作流的前置条件：如果部署，配置环境和安装节点，工作流管理。

>

> 相信这个章节一定能加深同学们对comfyui的了解，以及是否继续往下学习comfyui。（对于没有SD基础的用户，确实准入门槛要高一些）

>

> 如果你已经准备好，继续深入学习comfyui，那请往下翻。

>

![](img/d225d316c834aab567f3da946db4260a.png)

## **第四章节：**ComfyUI基础工作流

本章节，开始对comfyui的底层出图逻辑：文生图、图生图、面部修复、高清放大等工作流进行拆解

> **教程目标：**

> 1、了解 ComfyUI 的出图逻辑。

> 2、学习文生图，生成第一张图

> 3、学习图生图，面部修复，高清修复完成一张满意的作品

>

> **学习路径：**

> 1、阅读该手册。

> 2、根据手册内容，进行实操训练

> 3、有ComfyUI工作流使用基础的可跳过本章节

### 文生图基础工作流

![](img/a744f50929370da1d76b42b4dfe6276d.png)

**工作流名称:文生图 工作流**

文生图（text2img）使用步骤

在构建text2img网络时，我们分为三个关键阶段：Clip阶段（黄色）、Unet阶段（红色）、以及Vae解码阶段（绿色）。

在这个过程中，节点的创建方式有两种：节点目录方式：通过鼠标右键呼出节点目录，你可以直接从目录中选择所需的节点。

![](img/52e855bf3efc22acc4b41caa4fbcb0e6.png)

1.  节点搜索窗口方式：双击鼠标呼出节点搜索窗口，如果你知道节点的名称，可以直接搜索，节省时间。

![](img/2fbcb5c89bd69466c4af5fb19ff19cbd.png)

1.  一旦节点被创建并连接好，你可以点击面板右侧的工具栏中的 "Queue Prompt"，开始生成图片。这个选项位于工具栏的最上方。

![](img/3279cd8f77ee1f0de3d028187066e6ee.png)

1.  要创建连接线，只需使用鼠标点击并拖动节点上的输出输入点即可完成。

通常，节点网络包括以下几个阶段：

**大模型加载器：**

首先，右键点击新建节点，选择加载器。你会看到许多加载器选项，它们的名称应该很熟悉。我们将使用的是“Checkpoint加载器（大模型加载器）”。在“Checkpoint名称”位置，选择我们需要的模型。

![](img/8b459e2388965c7988ddc1a732c534ce.png)

文本输入节点（CLIP 文本编码器）：

1.    接下来，我们需要添加关键词输入节点。CLIP 文本编码器它没有正面和负面关键词的区分，它们都使用一个名为“CLIP 文本编码器”的节点。

1.  我们使用相同的方法，右键点击新建节点，然后选择条件，再选择CLIP文本编码器。我们需要添加两个CLIP文本编码器，一个用于输入正面关键词，另一个用于输入负面关键词。

![](img/004b55799025a2f7cf8aad4a62edbf50.png)

1.   由于没有区分正面和负面关键词，我们可以自行修改名称和颜色，以区分它们。在节点上方，右键点击标题，输入名称后确定即可。同样，可以右键点击颜色来修改节点颜色。

![](img/528e6223d5382dc684fc771a1c981164.png)

1.    此时你可能会注意到“Checkpoint加载器”和“CLIP文本编码器”上都有一个黄色的连接点，它们都被命名为“CLIP”。我们将它们连接起来，只需将鼠标悬停在其中一个上面，会出现十字标识，然后按住鼠标左键并拖动到另一个节点的相应位置即可连接。

![](img/8fec6c3c24658706ef03c7dc8392361e.png)

**注意：**我们的Checkpoint加载器只有一个CLIP连接点，而我们需要连接正面和负面提示词。这里需要理解，一个节点可以有多个输出连接点，但作为输入节点，它只能连接一个。

**采样器：**

1.  右键点击采样，选择普通采样器。

1.  ksampler节点负责在潜空间生成图片。与Web界面中的生成参数基本相同。

![](img/973e011a85f0e5988aacdbeabd696ab2.png)

a. 随机种子：每张图都有一个随机的编号。

b. 运行后操作：种子可以是固定、增加（在原来的种子值上+1）、减少、随机。通常我们使用固定和随机。

c. 步数：设置我们生成这张图需要去除噪音的次数。

d. CFG：提示词引导系数，值越大，生成的图像越符合提示词。通常在8左右就足够了。

e. 采样器：有多个选项可供选择。我们需要在使用Web UI时进行选择。我会在后面的时间里逐一介绍它们的区别。通常我会选择euler_ancestral（Web UI中的Eulera）、dpmpp_2m（DPM++ 2m）、dpmpp_2m_sde_gpu。

f. 调度器：每一次迭代步数中控制噪声量大小的因素。一般我们选择normal或karras。

g. 降噪：与步数有关，1表示我们完全按照上方输入的步数进行处理，0.1表示10%。在这里我们填写1。

此时，左侧会显示四个可连接点：“模型”、“正面提示词”、“负面提示词”和“Latent”。

分别将“模型”和“Checkpoint加载器的模型”连接，“正面提示词”和“正面提示词的条件”连接，“负面提示词”和“负面提示词的条件”连接。此时还剩下一个“Latent”连接点，我们将其用于连接控制生成图像宽高的节点。

**宽高（空Latent）：**

1.  点击“Latent”并拖动到外部，然后选择“空Latent”以添加节点并进行连接。

![](img/6df71429537363e55708b8369fe31744.png)

SD1.5模型：常用512X768

SDXL模型：使用1024X1024,或者1024X1536

**VAE解码：**

1.  在Vae解码阶段，生成的图片从潜空间转换成RGB色彩空间。解码节点可以链接不同的VAE以获得不同的解码结果。

1.  右键点击新建节点，选择Latent，然后选择VAE解码。你也可以直接拖动方式添加。

1.  将“VAE解码的Latent”连接到“采样器的Latent”上，此时左侧会剩下一个VAE。

1.  我们可能注意到，“Checkpoint加载器”还剩下一个“VAE”未连接，我们将它与另一个VAE连接起来。可以选择直接连接大部分大模型中包含的VAE模型。

![](img/1de9bf51f696b6daf6ae828ae53ffcdd.png)

**保存图像：**

1.  右键点击新建节点，选择图像，然后选择保存图像（或者直接拖动添加）。

1.  这里有两种选择：“保存图像”和“预览图像”。

1.  预览节点用于预览图片，但不会保存它们。

1.  保存图像具有将生成的图像保存到“ComfyUI下的output”文件夹的功能。

![](img/bece3e428df9193126253350cfa65f03.png)

**生成图片：**

现在，我们已经连接了所有节点，接下来输入关键词，调整模型、LORA,VAE,步数、宽高等参数。然后，点击右侧设置面板中的“提示词队列”，或者使用快捷键“Ctrl+Enter”来生成图像。

![](img/8b41a68de467cfcad0a37aa32596681a.png)

在生成图像的过程中，你可以看到当前进行到哪一步，哪一个节点会被显示为绿色的框，这非常方便我们熟悉工作流程。

![](img/88a490a09827b436cc73c740fcf9f0d0.png)

##

![](img/51bd11aab7e1e335ebb1af0a31344ab8.png)

![](img/2a4a16bf04a3bea3ac504e28e8f47806.png)

![](img/61bc369cfecd94f94763c7dbc37c6696.png)

##

### 图生图基础流程

**工作流名称:图生图 工作流**

![](img/a6528602487687bb71b6e85681b3f8dc.png)

和SD webUI的图生图一样，Comfyui也支持图片输入，即输入形式为图片，再结合图片反推WD14 tagger，可实现输入图片为参考自动转为提示词。

下面这个图就是典型的1.5模型生成过程，SD的核心来源于Latent Diffusion这个工作。

![](img/e390a4908fb47fcdc1c18bfc0820b2bd.png)

SD在UNet中引入text condition来实现基于文本生成图像。它先采用一个autoencoder将图像压缩到latent空间。然后用扩散模型来生成图像的latents，最后送入autoencoder的decoder模块就可以得到生成的图像。

**图生图的流程：**

![](img/89ce24150c40c11a6ad3769005df46a1.png)

输入：图像 + prompt

输出：图像

这个流程的本身，就是加入了一个图像的参考。流程的本质就是让图像变成一个latent的输出。

**图生图工作流示例：**

其中Load Checkpoint模块代表对SD模型的主要结构进行初始化（VAE，U-Net），CLIP Text Encode表示文本编码器，可以输入prompt和negative prompt，来控制图像的生成，Load Image表示输入的图像，KSampler表示调度算法以及SD相关生成参数，VAE Encode表示使用VAE的编码器将输入图像转换成低维度的隐空间特征，VAE Decode表示使用VAE的解码器将低维度的隐空间特征转换成像素空间的生成图像。

与文字生成图片的过程相比，图片生成图片的预处理阶段，先把噪声添加到隐空间特征中。我们设置一个去噪强度（Denoising strength）控制加入多少噪音。如果它是0，就不添加噪音。如果它是1，则添加最大数量的噪声，使潜像成为一个完整的随机张量，如果将去噪强度设置为1，就完全相当于文本转图像，因为初始潜像完全是随机的噪声。

![](img/139ce5fd12d4a8dce9a7b8f9ba5fb1bf.png)

对比文生图的流程可以就可以发现，文生图的流程里面用到了上图的空latent，也就是潜空间信息是空的，而图生图里面则有很多来自图片的信息。

本质上，文生图的流程是主要把文本作为模型的参考生成；而图生图则是把图像的信息和文本的信息给到了模型去参考生成。

### FaceDetailer 面部修复工作流

人脸修复神器ADetailer在comfyui中无法使用，在comfyui中比较常用的是FaceDetailer插件来进行人脸修复。

SD的WebUI 中的面部修复神器 ADetailer，无法在ComfyUI 中使用。那么如何在ComfyUI中进行面部处理呢？ComfyUI 中也有几个面部修复功能，比如ComfyUI Impact Pack、FaceDetailer，以及换脸插件Reactor和IPAdapter。对于普通用户来说，FaceDetailer是比较简单的方式。本章介绍在 ComfyUI 中使用FaceDetailer来进行面部修复。

![](img/c340ca6186b1bfc1e50c92c62c0d5a3b.png)

工作流名称:faceID 工作流

> **示范样例：**

> 模型：majicMIX-realistic-麦橘写实-v7.safetensors

>

> 正面提示词：Low angle shooting, ultra wide angle shooting),absurd resolution,super high resolution,(masterpiece:1.2),a girl,long hair,messy hair,off shoulder dress,flowing silk,pleated dress,beautiful face,smile,lavender garden,sky,clouds,blue and pink flowers,full body,dynamic motion,best picture quality,look up,ultra wide angle,fisheye,lens focus,ultra realistic and detailed,high detail texture,Ultra high quality,16k,

>

> 负面提示词：nsfw,logo,text,badhandv4,EasyNegative,ng_deepnegative_v1_75t,rev2-badprompt,verybadimagenegative_v1.3,negative_hand-neg,mutated hands and fingers,poorly drawn face,extra limb,missing limb,disconnected limbs,malformed hands,ugly,

![](img/1029f3a8d0afa4acfe8da5e4e3d56dee.png)

连线：将模型连线到提示词，提示词连接到K采样器

![](img/f4a01f0e21aa3ac18f91083613501ae9.png)

加载FaceDetailer的工作流，调出面部细化节点：SAM 加载器 和 检测加载器 节点，以及内置在FaceDetailer加载器里了，不需要另外设置.(这些参数我都是用默认值，没有修改）

![](img/149ad7f8ded7a4812e63283f52877829.png)

同样的将模型，提示词，采样器，VAE连好线，点击运行：

原图和修复后的图片对比：

![](img/f917de19676596d93a16af8d2ddd830c.png)

![](img/97519ca7409c8cbbaf69ef76af172ec4.png)

### 高清修复的工作流

高清放大，是AI绘画和视频处理中最为基础而又关键的特效之一。在ComfyUI中，学会如何实现高清放大成为不可或缺的技能。

在实现高清放大的过程中，主要涉及到两种方法：LATENT（潜空间）系的放大和外置模型的放大。而在ComfyUI里，这两者的区别十分明显。

让我们简单了解一下工作流程：

1.  输入：prompt/（图像 + prompt）

1.  输入：图像

工作流名称：Advanced_HiRes_Fix高清修复

![](img/08651cc9953fa16bcae46b2a5d4f63cc.png)

![](img/74153029301050e848d4e63cdd2deee8.png)

这其中，Load Checkpoint模块代表对SD模型的主要结构进行初始化（VAE，U-Net）。CLIP Text Encode表示文本编码器，可以输入prompt和negative prompt，来控制图像的生成。Empty Latent Image表示初始化的高斯噪声，Load Upscale Model表示对超分辨率重建模型进行初始化。KSampler表示调度算法以及SD相关生成参数，VAE Decode表示使用VAE的解码器将低维度的隐空间特征转换成像素空间的生成图像，最后，Upscale Image表示将生成的图片进行超分。

> **示范样例：**

> **模型：**majicMIX-realistic-麦橘写实-v7.safetensors

> **正面提示词：**huge filesize,wallpaper,reality,realistic,photo_(medium),highly detailed,rich in details,detailed background,Detailed explanation,high details,natural colors,realistic texture,extremely detailed,photorealistic,intricate details,high clarity,intricate,masterpiece,best quality,1girl,druid,

> **负面提示词：**sketches, (worst quality:2), (low quality:2), (normal quality:2), lowres, bad anatomy, ((bad hands)), text, error, missing fingers, extra digit, fewer digits, cropped,jpeg artifacts, signature, watermark, username, blurry,

![](img/4d971d97871abfc0c521c908d6a9d7be.png)

在ksampler和VAE之间，简单增加upscale latent模块，就可以轻松实现图像的1.5倍放大。这是一种简单而高效的方法。

![](img/64a69cccfd9211b84a039a0bf143ba1d.png)

而如果选择使用外置模型放大，流程则稍显不同。在这个参考工作流程中，我们可以看到，外置模型放大的步骤是放在VAE decoder之后。换言之，首先生成低分辨率的图像，然后再基于这张图再次进行放大。

![](img/3cb355ba595bdbfcbb662801e9a4ef9e.png)

在ComfyUI中，WEBUI上常见的各种方法，即增加细节的放大，都已经被集成到一个节点里。这些方法在处理图像时起到了至关重要的作用。

然而，是否还有更复杂的放大方法呢？答案是肯定的。有一种方法是使用两个不同的模型进行放大，然后再通过imageblend的融合算法，将这两张分别放大的图片合成在一起。这样的做法能够最大限度地保留和增加图像的细节。

![](img/bb26bafe9cb43934cf953814200d534c.png)

![](img/888ee061e6c639d972eadaabeb4857c2.png)

### **LORA接入工作流**

Stable Diffusion生态很有魅力的一个因素是生态中有很多不同类型的lora，供玩家们组合。

工作流名称：lora工作流

![](img/64836e300e62cd8677064b4484799c55.png)

本章节介绍LORA的使用方法：

**加载LORA模型：**

需要在加载主模型之后加载LORA模型。涉及的节点包括了模型加载器、clip文字编码器，设置好相关的参数。

从上面的工作流程图中，可以看到LORA加载器被加载了两次，分别对应两个不同的lora模型（可以是一个人物lora+场景风格lora）。有需要的话也可以添加更多LORA模型。

![](img/0039193e97115800173f7aee3d9b0051.png)

> **范例提示词：**

> 正向提示词：

> best quality),((masterpiece)),(highres),1girl,blush,(seductive smile:0.8),star-shaped pupils,red china hanfu,hanfu,chinese clothes,hair ornament,necklace,jewelry,Beautiful face,

>

> 负面提示词：

> ng_deepnegative_v1_75t, badhandv4, (worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), watermark, (bad-hands-5:1.1) (Unspeakable-Horrors-Composition-4v:1.1)

>

![](img/ac9352518972fc05e8ae09a9ccac9136.png)

KSampler采样器：编码后的文本提示将传递到KSampler，这是一个生成模型的组件。在采样器中设置种子、步骤数、配置等参数来影响生成的图像质量和样式。

图像解码：生成的潜在图像会传递到VAE解码器，将这些向量解码成可视的图像。

![](img/a9ce756f74cc958ca4fccbc8e1ffb173.png)

生成的效果：使用普通工作流生成的图片，没有经过面部修复和高清放大，人像效果都是比较差的，如下图：

![](img/6804a7cb84f80550c53b1986b1c7e647.png)

> AI绘画离不开lora模型，学会lora工作流节点，才能灵活应用。

### 效率工作流

可以使用效率加载器来使用lora，并且生成的人脸后进行高清修复：

> Efficiency-nodes-comfyui是comfyUI上一款提升节点使用效率的插件。

> [h](https://github.com/LucianoCirino/efficiency-nodes-comfyui)ttps://github.com/LucianoCirino/efficiency-nodes-comfyui

![](img/52915b0364eb9e51ae5a35a8ad23066b.png)

工作流名称：HiResFix Script

**安装方法：**

在** ComfyUI管理器 **中搜索efficiency，点击安装（安装完成后要重启）

![](img/54e50eb3477e282280ee80ca277c8696.png)

基础的工作流（lora，CLIP文本编辑器），往往需要连接多个节点，对于新用户来说，入门ComfyUI有较高的使用门槛。

我们先来看下最简单的一个文生图的工作流，最简单的工作流都有这么多节点，还要把这么多节点连起来，对于刚入门的小白来说还是有些复杂的。

![](img/8fc71310b53d759fa0bb3a9f1ff94569.png)

使用Efficiency插件后，工作流可以做减法：

![](img/21b6cf62daf8698997f5efd1301e0689.png)

鼠标右键新建节点，效率节点，分别加载效率加载器和采样器。

新建节点->效率节点->堆栈->LORA堆

![](img/649d15dc7894a09a9129d7bd72ad86d9.png)

新建节点->效率节点->加载器->效率加载器|效率加载器(SDXL)

![](img/3b40190f73bf1792ac5435a1a7651c8a.png)

新建节点->效率节点->采样-> K 采样器(效率)| K 采样器(SDXL 效率)

![](img/61096cc2d5cadbe914b3a87a0fa2629e.png)

**效率加载器**中的参数包含了基本文生图的参数，Lora 模型。并且可以自由设置启用几个lora。

![](img/33b51b3a772690ca28f720ddbe92d6ce.png)

脚本：XY图表、高清修复、分块采样放大，

![](img/6ca00d33351e623556c828e93d1e4139.png)

我们使用官方提供的工作流来测试：

HiRes-Fixing 高清修复

![](img/00536b29ae012fc8d225e52d0a0313e1.png)

SDXL Refining & Noise Control Script

![](img/0fc86ed0e1f95d0ae0eb6913e400ad1d.png)

**XY Plot**: LoRA model_strength vs clip_strength

![](img/0d843e1a046c66ba6c2ace6c3d374d66.png)

**Stackin**g S**cripts: XY Pl**ot **+ Noise C**ontrol + HiRes-Fix

![](img/7c7ce000b47967b60d220a15ed2c0e04.png)

**Stacking Sc**rip**ts: Anima**teDiff + HiRes-Fix (with ControlNet)

![](img/3f56ac3a5e19ea5320297d8cf0cd653b.png)

Tiled Upscaler Script

![](img/40666c7231e1524abb358eefdea6cae3.png)

### Controlnet预处理器节点安装

虽然通过简单的提示词，在文生图和图生图中能生成不错的图片。但是如果要精准控图，实现人物姿势，深度图，画风迁移等进阶应用，就离不开ControlNet控图了。ControlNet的精准控图，是高手进阶技能，也是AI绘画的灵魂。

GitHub地址：[h](https://github.com/Fannovel16/comfyui_controlnet_aux)ttps://github.com/Fannovel16/comfyui_controlnet_aux

1.**节点安装**

使用controlnet需安装2个节点：

ComfyUI-Advanced-ControlNet

comfyui_controlnet_aux

ComfyUI-Advanced-ControlNet用于在AnimateDiff中使用ControlNet来控制动画中对象的动作。

在ComfyUI界面中打开Manager助手，搜索安装以下节点：

+   ComfyUI-Advanced-ControlNet

+   ControlNet Auxiliary Preprocessors

![](img/28dfbba8bd01c3222fd3d537144bf0cc.png)

安装完成后，在comfyUI--custom_nodes目录下会新建2个文件夹

安装完成后要重启ComfyUI才能完成载入刚才缺失的组件。

2.**模型下载**

如果你本地电脑中没有使用过WebUI，那么需要下载 ControlNet模型，下载放到ComfyUI > models > controlnet文件夹。

![](img/3ece58ca9778132d598e64a8107ca1a6.png)

如果你本地电脑中有使用过WebUI，用记事本打开extra_model_paths.yaml文件，替换你本地webUI的路径地址：

把里面 base_path的路径改成你的 webui 的地址。比如我的是“F:\novelai-webui-aki-v3A”

![](img/c9f31d5aab447cbe89b991bd82b66838.png)

把controlnet地址修改成WEBUI的 controlnet 模型安装目录，“extensions\sd-webui-controlnet\models”。

![](img/301076e534ec836a0eda5c25944de70a.png)

启动ComfyUI就可以在模型栏读取到本地模型了。

3.**刷新页面**

在 Load ControlNet Model (Advanced)里，选择对应模型

![](img/9383593c425eb6c608a0ebdef44ced2c.png)

4.**工作流节点说明**

![](img/87407812554a6f1cd35319099d098001.png)

工作流名称:ControlNet 工作流

这是一个基本的 Controlnet 设置，包括一个AUX预处理器（左上角），一个 Controlnet加载器（加载了openpos）， Controlnet应用（高级）用来设置参数，右侧分别是加载图像（图片上传窗）和预览窗口。这些设置根据你需要的模型来选择。

需要注意的是，第一次使用预处理器时需要下载，这个过程会根据您的互联网连接速度。

> 这个章节，系统讲解了comfyui文生图的节点拆解和连线说明，对于想学习comfyui来说，从基础的工作流掌握和拆解是必须的。

>

> 本章节还讲解了图生图，面部修复，高清修复，lora使用，ControlNet节点安装，效率工作流等基础工作流。

>

> 掌握了这些知识点，那么下一步就是深度的玩法了。

![](img/ea6299143421c6ac7c4fa98f517e66e9.png)

## **第五章节：**ComfyUI进阶工作流

> **教程目标：**

> ComfyUI还支持多种插件，如Reactor、Controlnet、IPAdapte、intantID和AnimateDIFF等。

>

> 1、学会comfyui高阶工作流的使用。

> 2、学会换脸，视频，卡通的制作。

> 3、完成通关关卡：ComfyUI照片转卡通手办原创工作流《CuteYou!》

>

> **学习路径：**

> 1、阅读该手册。

> 2、根据手册内容，进行实操训练

### IPAdapter 灵活工作流

> **ip-adapter是什么？**

>

> IP-adapter是腾讯Ai工作室发布的一个controlnet模型，功能类似于MJ的垫图功能，可以迁移图片的风格（最新的f faceID模型的换脸效果不错），在stable diffusion的webui和comfyui都可以使用。

>

> ip-adapter的应用场景有哪些？

> 基于ComFYUI的工作流的灵活性，使用ip-adapter、AnimateDiff、controlnet等结合有很多新的玩法，本篇着重介绍ComFYUI中ip-adapter的应用介绍。

![](img/bf47664c2ed5f41717b7755d79c694b3.png)

1.ip-adapter节点安装

**1）节点安装的方法：**

1.在插件管理中---安装节点--输入IPAdapter，点击安装（注意，安装下图红框选中的节点）

![](img/7f53c6d50157abdb9eaab5d29d21359f.png)

2.GIT安装

在github官网上下载节点文件，解压缩后放入本地文件目录中。

地址：https://github.com/cubiq/ComfyUI_IPAdapter_plus

![](img/14b9dfe8bc794ced42fe006f201603b4.png)

备注：安装好之后，需要重启ComFYUI，重启后在custom_nodes目录下可以看到IPAdapter文件夹。

![](img/ac7f6766e4a811b83be01ecf214d0781.png)

2**）下载模型文件：**

安装插件后，还需要下载模型文件，下载后放入models目录下。

SD1.5 和 SDXL 分别有不同的模型。

地址：https://huggingface.co/h94/IP-Adapter/tree/main

![](img/0b44dc35f5259dde29d514fa38f1142d.png)

模型下载完成以后放入以下目录：

![](img/11ad8f2506d8be51e56983ebe151ca0e.png)

然后再下载 两个图像编码器，两个图像编码器下载下来的文件名都是「model.safetensors」，我们可以重命名以做区分，比如sd15_clip.safetensors、sdxl_clip.safetensors。

![](img/3b7c81b79c628b773a534f4d132d8a87.png)

![](img/1fa6c51c17cccc4bf0b87a5582585a59.png)

下载好的文件放在 ComfyUI\models\clip_vision 目录下。

![](img/80441cfd8c260c2b2edd28deb485bc47.png)

打开工作流文件，界面上没有弹窗报错，节点没有标红，即可正常使用。

2.ip-adapter工作流使用

1）IPAdapter_face  换脸场景

使用ipadapter 换脸的模型（face和full face），我们只需要上传一张脸部的图片，输入我们想要的提示词就可以替换我们生成图片中人物的脸。实测效果还不错。

工作流名称：IPAdapter_face 工作流

![](img/94ec67fcb677fd0bcb08b16e2e1f0aa4.png)

sd1.5 和 sdxl 模型分别是「ip-adapter-plus-face_sd15.bin」和「ip-adapter-plus-face_sdxl_vit-h.bin」。

![](img/9ccee672ec6ee1a14919e68ca60a9bbd.png)

2）多张图片融合  上传多张图来融合图片风格。

上传多张图来融合图片风格,结合 IPAdapter控制每张图片的融合权重，最多可以设置 4 张图片。

示例：使用第一张图的人脸，第二张图的画风和场景，生成一张新的图片：

工作流名称：IPAdapter_batch_images 工作流

![](img/e6d32611f98d80873e79d543468fa69c.png)

![](img/138bcc8e6a003c0a57a77e7e7dbd4d9c.png)

**3）ipadapter_animated**iff(使用ipadapter生成视频)

![](img/939685bc11a6c1832a27916205f00ce1.png)

工作流名称：ipadapter_animatediff 工作流

### instantID 真人换脸工作流

> **InstantID是什么？**

> InstantID是一种基于扩散模型的图像生成技术，专注于实现零次（zero**-shot）身份保留（Identity-Pr**eserving）的个性化图像合成。该技术允许用户仅使用一张面部图像，就能在多种风格中生成个性化的图像，同时确保高保真度。

>

#### instantid特点

>

1.  InstantID，主要是使用 ControlNet 和 IP-Adapter 的组合来控制扩散过程中的面部特征。

1.  InstantID 同时支持 WebUI 和 ComfyUI。

1.  支持官方提供的8种风格，还可与PhotoMaker Styler通用。

>

> 项目地址：[https://github.com/ZHO-ZHO-Z](https://t.co/CYD1TAbmQN)HO/ComfyUI-InstantID

>

AI换脸技术发展迅速，roop，Reactor，ipadapter-faceid，photomaker，InstantID，换脸神器更新非常快。

对比lora训练，faceID，intantID，IPA，在人脸风格的迁移上，是目前AI换脸的主要方式。而最新出的InstantID，只需单个图像即可实现ID保留生成，相似度极高。（经过多轮测试，InstantID的换脸效果比faceID强）。

![](img/92b1288a47df32343f1e7948fcdf6e25.png)

1.**安装 | Install**

+   推荐使用 ComfyUI Manager管理器安装，安装完成后重启comfyui。

+   在 ComfyUI 管理器中搜索 「InstantID」，选择第一个安装。

![](img/baec77727a32143281cad6cedc1baafe.png)

**注意事项：**

1.  使用InstantID需安装InsightFace 模型（所有换脸的插件都需要）

1.  只支持 SDXL 系列模型

1.  显存要求高，至少12G显存

2.**风格 | Styles**

支持官方提供的8种风格

+   (No style)

+   Watercolor

+   Film Noir

+   Neon

+   Jungle

+   Mars

+   Vibrant Color

+   Snow

+   Line art

![](img/000becf0295a7ff137b497d9aa7377b0.png)

3.**工作流** **| workflows**

作者提供了InstantID基础工作流和InstantID风格化工作流（增加了配合ArtGallery的艺术可视化工作流）

**模型下载**

下载模型文件，放入 InstantID 的插件目录下：

\ComfyUI\custom_nodes\ComfyUI-InstantID\checkpoints

+   下载 InstantID/ControlNetModel 中的 config.json 和 diffusion_pytorch_model.safetensors ，将模型地址填入 📷ID ControlNet Loader 节点中（例如：ComfyUI/custom_nodes/ComfyUI-InstantID/checkpoints/controlnet）

+   下载 InstantID/ip-adapter 中的 ip-adapter.bin ，将其地址填入 Ipadapter_instantid Loader 节点中（例如：ComfyUI/custom_nodes/ComfyUI-InstantID/checkpoints）

+   下载 DIAMONIK7777/antelopev2 中的所有模型，将其放入 ComfyUI//custom_nodes/ComfyUI-InstantID/models/antelopev2 中

![](img/71c5a1a85d60d47c2feab4dd3d09ada3.png)

controlnet模型：

https://huggingface.co/InstantX/InstantID/tree/main/ControlNetModel

ipadapter模型：

https://huggingface.co/InstantX/InstantID/tree/main

**使用**

**InstantID基础工作流：**

第一个加载器，修改成本地存放 controlnet 模型的目录，以下是我本地的路径：

+

```
F:\ComfyUI-aki-v1.1\custom_nodes\ComfyUI-InstantID\checkpoints\controlnet
```

第二个加载器是大模型，选择 SDXL 版本的模型。

第三个加载器是 ip-adapter 的加载器，以下是我本地的路径：

+

```
F:\ComfyUI-aki-v1.1\custom_nodes\ComfyUI-InstantID\checkpoints
```

![](img/c0bfeb4e52109681c3127e13795f8a69.png)

在提示词风格化节点中，可以选择不同的风格。

![](img/6cab30b715112cc20828efc59e0a8b70.png)

第一张图放人脸，第二张图控制脸部的位置。

定2个ref image，将2个图像的人脸按照一定比例融合

![](img/b633f1972c80b0046cb3ecafbb90f29c.png)

InstantID风格化工作流：

工作流中多了一个可视化风格节点。

![](img/8132b15b5c540dca4f4288d3fc58db77.png)

中间的模型加载器不用管，这里是默认去网上下载的，当然也可以把这个节点换成从本地模型库去取。

![](img/363fdd8c721437f1351b3a490c25f72c.png)

可视化的风格化节点，总共有两个节点，第一个节点代表的是艺术家风格，我们可以尝试不同的艺术家风格类型。第二个节点是艺术运动。

![](img/e9e2c8f5209e4ba89cc8baae001198b3.png)

**工作流名称：**

1.  InstantID基础.json

1.  InstantID风格化.json

### animatediff  文生视频工作流

> **AnimateDiff是什么**

> AnimateDiff 是一个能够将个性化的文本转换为图像的扩展模型，它可以在无需特定调整的情况下实现动画效果。通过这个项目，用户可以将他们的想象力以高质量图像的形式展现出来，同时以合理的成本实现这一目标。随着文本到图象模型(例如，Stable Diffusion)和相应的个性化技术(例如，LORA和DreamBooth) 的进步，现在每个人都可以将他们的想象力转化为高质量的图像。随后，为了将生成的静态图像与运动动态相结合，对图像动画技术的需求也随之增加。

>

> **AnimateDiff使用场景**

> 动画创建:通过文本输入，用户可以创建个性化的动画图像，将静态图像转变为动态图像，为创意表达提供了一种新的方式。

> 视频制作: 为视频制作人员提供了一种新的工具，可以将文本描述转换为动画图像，从而丰富视频内容

抖音去年年底很火的一个女孩/一个男孩的一生视频，是使用ComfyUI+animatediff 生成的丝滑的视频。

![](img/143a47412ef0732cd2fb7b02902457d9.png)

#### AnimateDiff节点安装

ComfyUI-AnimateDiff-Evolved用于加载AnimateDiff的模型，ComfyUI-VideoHelperSuite用于加载视频或将多张图片合成视频，ComfyUI-Advanced-ControlNet用于在AnimateDiff中使用ControlNet来控制动画中对象的动作。

**Github地址:**https://github.com/Kosinkadink/ComfyUI-AnimateDiff-Evolved

1.  下载ComfyUI-AnimateDiff-Evolved,

1.  ComfyUI-VideoHelperSuite

1.  ComfyUI-Advanced-ControlNet

**1.安装插件**

1.  安装ComfyUI-Manager节点

1.  界面中打开Manager助手，分别搜索安装以下节点：

+   ComfyUI-AnimateDiff-Evolved、ComfyUI-VideoHelperSuite、ComfyUI-Advanced-ControlNet

![](img/d8bbbf23594876c96b3e285a5b931989.png)

+   ComfyUI-Advanced-ControlNet

+   ComfyUI-VideoHelperSuite

+   ControlNet Auxiliary Preprocessors

+   FizzNodes

节点安装在custom_nodes目录下，安装完成后需要重启ComfyUI。

**2.下载大模型**

真人写实模型:

majicMIX realistic 麦橘写实

https://www.liblib.art/modelinfo/bced6d7ec1460ac7b923fc5bc95c4540

Dreamshaper 8

https://civitai.com/models/4384/dreamshaper。

C站上的Dreamshaper 8这个模型

哩布上看排行榜TOP就对了：

![](img/c7440ba34a80b7c4eb1e21506b3acbf5.png)

下载好的模型放到ComfyUI > models > checkpoints目录。

3.下载AnimateDiff动态特征模型

官方提供的motion modules包括mm_sd_v14, mm_sd_v15和mm_sd_v15_v2，V3_sd_v15_mm，推荐下载mm_sd_v15_v2和V3_sd_v15_mm，下载后放在ComfyUI/custom_nodes/ComfyUI-AnimateDiff-Evolved/models目录下

![](img/84e275bf0cd8cccbe056dce383b7ffd7.png)

4.**下载运动模块**

可选项：也可以下载motion lora来影响基于v2版本的运动模块，将下载的模型放在ComfyUI/custom_nodes/ComfyUI-AnimateDiff-Evolved/motion-lora目录下

![](img/64b37cdfcb741283d448f3c9686a37f3.png)

**5.下载 VAE 模型**

下载VAE，放到ComfyUI > models > vae这个目录里。用的比较多的是8400这个VAE模型。将其放入 VAE 文件夹。

![](img/c8e808eaf2bcfac0bbe4e72c6e4007fe.png)

6.下载 ControlNet模型

下载 controlnet模型，放到ComfyUI > models > controlnet文件夹。（如果是共用本地webui的不用操作此步骤）

#### 使用 AnimateDiff 制作视频

animateDiff中最核心的节点是AnimateDIff Loader，输入中的model是sd的checkpoint模型；context_options是采样时使用的可选上下文窗口， 如果传入，则动画总长度没有限制， 如果未传入，动画长度将限制为 24 或 32 帧，具体取决于运动模块；motion_lora是motion module的lora模型，如果传入，会影响运动模型

要加载工作流程，可以单击 "加载" 或将工作流程拖到 ComfyUI 上。

有些节点应该是很容易理解的，我会对大多数节点做一些说明。

![](img/e161dbe2f852977f76af89c8945262c6.png)

**AnimateDiff 加载器**

![](img/2201f3e874be9fb3265a0a68b2ab86eb.png)

Loader 是使用 AnimateDiff 所需的唯一节点，它输出一个模型，该模型在传递到采样节点时将执行 AnimateDiff 功能。

输入：

+   model：为 AnimateDiff 使用而设置的模型。

+   context_options：采样时使用的可选上下文窗口；如果传入，则动画总长度没有限制。如果未传入，动画长度将限制为 24 或 32 帧，具体取决于运动模型。

+   Motion_lora：可选运动LoRA输入；如果传入，会影响运动。

+   Motion_model_settings：影响运动模型的可选设置。

+   model_name：与 AnimateDiff 一起使用的运动模型。

+   beta_schedule：SD 噪声调度程序。sqrt_linear是使用 AnimateDiff 的预期方式，具有预期的饱和度。然而，linear也可以给出有用的结果，所以请随意尝试。

+   motion_scale：改变运动模型生成的运动量 - 如果小于1，则运动量减少；如果大于 1，则运动更多。

输出：

+   MODEL：注入模型以执行 AnimateDiff 函数

AnimateDiff LoRA 加载器

允许将运动 LoRA 插入运动模型。当前的运动 LoRA 仅正确支持基于 v2 的运动模型。不影响采样速度，因为这些值在模型加载后被冻结。如果您在使用 LoRA 时遇到速度变慢的情况，请提出问题，以便我解决。目前，我知道的基于 v2 的三个模型是mm_sd_v15_v2、mm-p_0.5.pth和mm-p_0.75.pth。

输入：

+   lora_name：放置在ComfyUI/custom_node/ComfyUI-AnimateDiff-Evolved/motion-lora目录中的 Motion LoRA 的名称。

+   强度：Motion LoRA 的效果应该有多强（或多弱）。值太高可能会导致最终渲染中出现伪影。

+   prev_motion_lora：可选输入，允许将 LoRA 堆叠在一起。

输出：

+   MOTION_LORA：motion_lora 对象存储其后面链接的所有 LoRA 的名称 - 可以插入另一个 AnimateDiff LoRA Loader 的后面，或插入 AnimateDiff Loader 的motion_lora 输入。

![](img/1bded00438bf615e65c646451a1360a7.png)

模型加载节点

![](img/7127bdcac056c309f68db63336b95b15.png)

基础的文生图模块，使用前需要加载模型（要注意区分是SD1.5还是XL模型），VAE加载器。

相关模型需要先放到对应的的文件夹，否则会报错。

Clip提示词节点

![](img/03b7d84e58a25f434324b0288dab41a5.png)

输入正向，负向提示词。

**ControlNet节点**

![](img/7e04c7facae1aed911ce3a2c918e4534.png)

这是一个基本的 Controlnet 设置。根据我们所需要加载的Controlnet 设置（openpos,tile,deptp,lineart等）

**FizzNodes 提示调度器**

FizzNodes 的提示调度器，BathPromptSchedule.

+   pre_text - 提示之前要放在前面的文本（可以将正向质量提示词输入）。

+   app_text - 提示之后要放在后面的文本。

![](img/1ef7f9a69247915e1a7a150422c3016b.png)

**K采样器节点**

以下是一些参数的解释：

+   步骤（Steps）：通常设为20 步-30步，如果使用LCM lora，则只需在2-5之间。

+   CFG：可以适当增加，超过通常的稳定扩散设置。

+   Sampler（采样器）：写实，二次元，对应不同的选择。

+   Denoise（降噪）：除非在进行 Vid2Vid，否则将其保持为 1。如果您在进行 Vid2Vid，可以降低这个值，以保持与原始视频更接近。

![](img/fd731220d5d1d678939b1acf2e148640.png)

**保存图片节点**

![](img/2bae1f6d973a550ef7b31b42b581d19e.png)

以下是输出节点，最终将生成的结果存在下面路径：

![](img/509a07415aee48a3a0ccde9d81ce26d3.png)

+   请注意如何设置保存图像节点，以便将结果保存到文件夹中。

+   对于合并节点，默认会创建 GIF。请知道 GIF 看起来比单独的帧差很多，所以即使 GIF 看起来不太好，它在视频中可能看起来很棒。

+   frame_rate - GIF 的帧速率

+   loop_count - 在停止之前循环的次数。0 表示无限循环。

+   format - 更改输出格式，如 GIF、MP4 等。

+   pingpong - 视频将通过所有帧，然后返回，而不仅仅是单向播放。

+   save image - 保存视频的一帧图像（因为视频不包含元数据，这是一种保存工作流程的方法，如果您不同时保存图像的话）。

生成视频

点击Queue Prompt开始生成视频了.视频生成的进度可以在KSampler节点里面看绿色的进度条。

![](img/53e61c20233ac928eccd0bcddabaa2fa.png)

在ComfyUI的windows终端里也可以看到进度以及出现的错误信息：

![](img/7975619979fe9c82dd55ecf751d5467f.png)

生成结束后，视频会在AnimateDiff Combine这个组件里合成

![](img/f209bdfcedbf8c40f81c21d83a959ffb.png)

![](img/b77d7c213d58a4de196aba1d5afdbdd1.png)

![](img/52d913d6253a893e2065237857493734.png)

[aaa_readme_00001.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QVNhb65e6oRHfzxKwn0cA3XnnNh)

#### 一个女孩的一生 工作流

工作流名称：一个女孩的一生 工作流

> **一个女孩的一生：**

> "0" : "a new born baby girl lying on a crib crying, top view",

> "10" : "a new born baby girl lying on a crib crying, top view",

> "20" : "a 5 years old toddler",

> "30" : "a 5 years old toddler",

> "40" : "10 year old girl running",

> "50" : "10 year old girl running",

> "60" : "20 year old woman graduates from college, on campus",

> "70" : "20 year old woman graduates from college, on campus",

> "80" : "25 year old woman working in office, professional suit",

> "90" : "25 year old woman working in office professional suit",

> "100" : "35 year old woman holding a baby, casual clothing",

> "110" : "35 year old woman holding a baby, casual clothing",

> "120" : "50 year old woman, looking at viewer, casual clothing",

> "130" : "50 year old woman, looking at viewer, casual clothing",

> "140" : "80 year old woman, looking at viewer, casual clothing",

> "150" : "80 year old woman, looking at viewer, casual clothing",

> "160" : "90 year old woman, top view, lying on death bed, hospital clothing, eyes closed",

> "170" : "90 year old woman, top view, lying on death bed, hospital clothing, eyes closed"

![](img/1ed472a30e0459e78fd4b0e9b7cffd53.png)

[aaa_readme_00001.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DBlcb8vbrojB2YxZR6KcD764nyb)

> 除了示例中的例子，还有很多种AnimateDiff的组合方式，可以说文生图中的工作流都适用于AnimateDiff，只需要在model后添加motion module和motion lora即可。如果SD checkpoint选择的是SDXL，那motion module也要与之对应，选择支持SDXL的motion module。

### SVD图生视频工作流

> Stable Video Diffusion

> Stability AI （Stable Diffusion母公司），推出的AI 视频生成模型 Stable Video Diffusion,简称SVD。SVD的训练集很庞大，初始训练就用到了5亿7千万的视频片段，片段时长加起来有212年之久。

>

> 官方网址：https://www.stablevideo.com/

![](img/748953c51f3d42edca798bd6b7a7ebdc.png)

官网上每日免费40积分，一张图10积分，可以生成4张。SVD支持在ComfyU中使用，可在本地部署，部署完成后，即可免费无限制出生成视频。

![](img/75fa361a3ccd45e2543987532f1796b3.png)

工作流名称：ComfyUI+SVD文生图+图生视频 工作流

2）需要下载的模型：

1.  svd.safetensors (14帧），

1.  svd_xt.safetensors (25帧）

1.  svd_xt_1_1.safetensors (最新）

下载地址：

https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt-1-1/tree/main

https://huggingface.co/stabilityai/stable-video-diffusion-img2vid/tree/main

显卡要求最低12G，如果显存没达到要求的，建议去云端使用。

模型存放位置：ComfyUI/models/checkpoints（使用webUI共享模型的放SD-Stable-diffusion模型文件夹）

3）使用流程

核心节点：SVD

路径:条件-视频模型-SVD_图像到视频_条件

3）文生图工作流

使用XL大模型生成图片，再转绘成视频。

![](img/7e6475131df084c836b863e3bcfdf6f2.png)

4）图生图工作流

![](img/d214115094d772cdf659163bea5e1ddf.png)

上传一张图片即可。参数基本使用默认值，无需更改。

5）参数说明

1.  video_frames: 生成的视频帧数，svd和svd_xt2个模型，分别对应14帧和25帧。

1.  motion_bucket_id: 数字越大，视频中的运动越多，默认即可。

1.  fps: fps 数值越高，视频流畅度越高

1.  cfg:2.5-5之间

![](img/82461c75e5fed28f0d4a463a78ddf21b.png)

![](img/8c210655de09ae528961f549925fed15.png)

使用条件：SVD模型，最低8G显存要求。

![](img/60be29fe2a28593a072945ad39956c5c.png)

[SVD_00003.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/F2c1bQF3qobOKZxolYCcTU3Znze)

![](img/0058fdc4128a468828df4b9c7eef07d1.png)

[SVD_00012.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RSFLbGesWorGfoxiUZIc530SnLd)

### 照片转卡通手办原创工作流《CuteYou!》

> 照片转卡通手办原创工作流《CuteYou!》

> 出自大佬rui400获得openart的比赛冠军的卡通手办工作流！只需要一张照片，即可创作个性卡通人物！

>

> 本工作流需对comfyUI有一定的了解，建议在学习完上面的工作流后，再来通关使用此工作流。

>

> openart地址:https://openart.ai/workflows/rui400/cute-you/OWYLMYqWMViEeZXLjtqf

>

![](img/e7f9247c75aa437a2e4d5df5429da81d.png)

<https://player.bilibili.com/player.html?bvid=1Kj411s7Rc&buvid=XXC2A1FC411BED53E293CD5B040A336979636&from_spmid=main.space-contribution.0.0&is_story_h5=false&mid=a9Sex0Cx1oAzGeAQ9Jfn7A%3D%3D&p=1&plat_id=114&share_from=ugc&share_medium=android&share_plat=android&share_session_id=08b03dda-4b69-4518-b24e-cd78834f9541&share_source=COPY&share_tag=s_i&spmid=united.player-video-detail.0.0&timestamp=1710559673&unique_k=m3chXqU&up_id=10570268&vd_source=fcb0f3a530828c18e94e1f12aea8c348>

[https://www.bilibili.](https://www.bilibili.com/read/cv28500125/)com/read/cv28500125/

**CuteYou工作流使用帮助**

![](img/50cd748786575500698dff04f827d51b.png)

工作流名称：cute-youcreate-your-cartoon-likeness-using-1-photo 工作流

![](img/d841125bc61cd757277f8bd5b80aac75.png)

> 恭喜你，完成了本手册的所有学习要点。

> 那么，接下来，可以结合自己的实际应用场景来DIY工作流了。

> 以及，探索comfyui的变现场景。

![](img/5cd71b29120b69c8f1d5775564ec4bf4.png)

## **第六章节：**ComfyUI的几种变现场景

### AI写真变现

使用comfyui一键工作流，实现换脸，换场景。从几十到几百不等。

![](img/99c9382e4a033970606bbe49e60eaa6b.png)

### 定制工作流

为B端客户服务，定制特定工作流，比如室内设计工作流，视频制作工作流，价格几千起。

### 会员付费

基础工作流免费，引流。高级工作流收费。抖音和B站很多UP主，提供基础工作流，引流到私域收会员费。

### 卖工作流

小红书，咸鱼，都有店铺在上架销售工作流，从几百到几千。

![](img/9301bd73dc398083cab0b2e68a8ed50c.png)

![](img/c486f85c4604cde9006f91488481179b.png)

## 附录：

### 常用插件

ComfyUI还支持多种插件，它们可以增强用户的体验和功能。

| **插件名称** | **插件介绍** | **星级** |
| --- | --- | --- |
| [ComfyUI-Manager](https://github.com/ltdrdata/ComfyUI-Manager) | 工作流节点管理 | 必装 |
| AIGODLIKE-ComfyUI-Translation-main | 汉化ComfyUI的界面，使中文用户更容易理解和操作。安装后在设置界面选择中文 | 必装 |
| [Custom-Scripts](https://link.zhihu.com/?target=https%3A//github.com/pythongosssss/ComfyUI-Custom-Scripts) |  | 必装 |
| sdxl_prompt_styler | 提示词风格样式，这个插件允许用户自定义提示词的风格和样式，增加了生成图像的创造性。 |  |
| [OneButtonPrompt](https://link.zhihu.com/?target=https%3A//github.com/AIrjen/OneButtonPrompt) | 提示词中文输入： 该插件为用户提供中文输入功能，使用户可以更便捷地进行中文文本生成。 |  |
| [AlekPet](https://link.zhihu.com/?target=https%3A//github.com/AlekPet/ComfyUI_Custom_Nodes_AlekPet) | 中文翻译节点 |  |
| ComfyUI-AnimateDiff-Evolved | AnimateDiff 视频生成节点 |  |
| ComfyUI-Impact-Pack | 面部修复插件 |  |
| ComfyUI-WD14-Tagger | 提示词反推 |  |
| UltimateSDUpscale | 高清放大 |  |
| [workspace-](https://github.com/11cafe/comfyui-workspace-manager)[**manager**](https://github.com/11cafe/comfyui-workspace-manager) | 工作流管理插件 |  |

你可以通过GitHub下载这些插件并按照说明进行安装。

### 手册工作流

本手册用到的一些工作流会放到网盘供大家下载，在操作时可以打开工作流做对比。

1.基础工作流：文生图，图生图，面部修复，lora接入，高清修复，效率工作流

2.进阶工作流：Ip-Adapter、Controlnet、AnimateDiff动画、SVD文生视频、一个女孩的一生等进阶工作流

网盘地址：https://pan.quark.cn/s/444d90d4abc9

### 官方工作流

comfyui官方提供了很多工作流节点，打开comfyui的gihub地址，找到comfyui examples点进去。

网址：https://comfyanonymous.github.io/ComfyUI_examples/

![](img/921c4a89876fbe124220a9574088d2fb.png)

官方做好了很多常用的工作流，只需要保存图片，拖入到ComfyUI界面里，就能自动识别到工作流。

### OpenArt.ai

https://openart.ai/workflows/dev

OpenArt.ai是一个在线AI绘画艺术图片生成器工具，让你可以利用人工智能（AI）来创造和编辑图像。无论你是一个艺术家，设计师，作家，游戏开发者，还是市场营销人员，都可以在OpenArt上找到适合你的AI图像生成器，让你的想法变成现实。

这个网站有很多国外的工作流分享，比如前段时间很火的一个女孩的一生。

![](img/5f08593669c12deec50c3f3ce4f8ceec.png)

![](img/119f2346ecf8aa6d506fd961285b90e7.png)

## 欢迎链接作者

> 最后再介绍一下我自己，我是行者，AI破局初创合伙人，公众号细节控的主理人。

> 欢迎链接我，一起探讨AI绘画，AI视频，ComfyUI工作流的玩法，变现方式

> 我的VX:joshes