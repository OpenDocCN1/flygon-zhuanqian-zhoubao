# ControlNet终极指南：7天搞定15种模型

> 来源：[https://ry5hwpufb.feishu.cn/docx/NeqIdWC9PovqQ6xruAJcErqHnxc](https://ry5hwpufb.feishu.cn/docx/NeqIdWC9PovqQ6xruAJcErqHnxc)

大家好，我是吴东子

> 全部干货更新在公众号「吴东子AI」

本文是Stable Diffusion系列的第三弹，聚焦ControlNet完整攻略。

之前提到，想让SD真正落地，Lora和ControlNet是绕不开的两大核心能力。

Lora负责把想要的主体或场景训练成专属模型。

ControlNet则负责更精准地掌控模型及最终画面。

Lora教程此前已发布，感兴趣的朋友可以回顾。

ControlNet总共有15种模型，每种对应不同的提取方式，适用不同场景，不同场景变现空间也不同。

我用了一周时间把全部15种模型逐一实测，跑通完整流程，才完成本文。

文章包含功能简介、安装方法、模型提取方式、实操案例，以及以下几个有趣的玩法：

1. 动漫转真人

2. 真人转动漫

3. 控制人物姿态与表情

4. 线稿AI上色

5. 锁定主角

跟着步骤操作，大家都能上手。

所需整合包和模型已打包放到网盘，链接在文末。

整理花费了不少心力，希望对你有帮助。

**严禁抄袭搬运，必究到底！**

# 一、ControlNet能实现哪些效果？

## 1.操纵人物姿态

能够掌控出图中人物的姿态、面部表情，甚至每根手指的骨骼分布。

![](img/9bfc8fc88fd05e70a90e37960f9cc03b.png)

![](img/6cf6dddf23db5e7eb3872e51be8772a1.png)

## 2.线稿智能上色

![](img/a5731657b91104cf91463286e31c2981.png)

![](img/17f6102ee6b47ffe9d0e05a969d1fa75.png)

![](img/48683f4a984856b4bbde314f4fc06f56.png)

![](img/9b1da3e81da639ef6b730a9adbcda2aa.png)

## 3.画质修复

![](img/89bafc7daba852ce4686fd607746056a.png)

![](img/fffe22e05c0ec5ae53ca13687895d8a1.png)

## 4.动漫转写实照片

![](img/95287a72d9aee8c3bd89e77c5ba7572d.png)

![](img/c75be5b0e222f101d2cd55d548d1cfe5.png)

ControlNet还有更多进阶用法，后续文章会逐一详细拆解。

# 二、ControlNet核心原理解析

AI绘画的最终目标，是让生成的图与脑海中的想象保持一致。

但实际情况是，随机性太强。

很多时候能不能出好图，只能靠大量「抽卡」，用数量来对冲概率。

想要提高「出图与想象一致」的概率，关键在于掌握三个核心要素：

**1.提示词**

**2.Lora**

**3.ControlNet**

提示词负责定下画面的大致构图。

Lora负责让画面主体符合需求。

ControlNet负责精细化操控图片中的各种元素，包括主体、背景、风格、形式等。

提示词的用法在SD教程里已经讲过，更多靠平时积累，通过A/B测试摸索每个词的影响，从而培养提示词思维。

Lora训练教程也已完成，在《炼丹Lora终极攻略》里。

本文重点讲ControlNet的使用方法，把15种模型逐一演示，让你知道每种模型的作用和具体操作，从而真正掌握ControlNet。

ControlNet的核心逻辑是：你提供一张参考图，选择一种提取方式，生成一张新图片。

比如提供一张图，可以提取其中人物的骨架，进而在新图中生成同样姿势的人。

可以提取画面中的线稿，进而生成同样线稿的画面。

可以提取已有的风格，进而生成同样风格的画面。

使用时不用纠结哪种模型更好，关键是你脑海里想要什么样的画面。

多去尝试，也可以多种模型组合，最终把图片变成你想要的样子。

# 三、ControlNet部署与更新流程

在正式学习ControlNet之前，先更新版本，否则部分功能可能无法正常使用。

安装分为四个步骤：

+ 下载ControlNet

+ 更新ControlNet

+ 安装预处理器

+ 安装模型

## 1.下载ControlNet

通过整合包安装的Stable Diffusion通常已经内置ControlNet插件。

检查SD底部是否有ControlNet，如果没有的话，需要先下载插件。

> 如果已经安装了插件，可以直接跳到下一步更新ControlNet。

![](img/cfd011510534f2767806805066631088.png)

下载步骤：

①点击顶部状态栏中的“扩展”

②点击“加载扩展列表”按钮

③在搜索框里输入“controlnet”

④找到controlnet，点击右侧的安装按钮

> 因为我已经下载好了，所以搜索结果里没有显示controlnet

![](img/90014088e7c1aafb721b09e7ea5089c2.png)

等待安装完成即可。

## 2.更新ControlNet

①打开SD启动界面，点击最左侧的“版本管理”

②点击“扩展”

③找到controlnet，点击右侧的“更新”按钮

![](img/4b50849bf8f76d84300a307f62c688c8.png)

## 3.下载预处理器

预处理器模型放在了网盘（网盘链接在文章最后）。

下载网盘里的《1.预处理器》文件夹。

里面有一个“downloads”文件夹。

把**整个文件夹**复制到SD的文件夹里面。

具体位置：SD文件 > extensions > sd-webui-controlnet > annotator

![](img/0ccc686c24c37a40208bb72fc90c7c8c.png)

## 4.下载模型

下载网盘里的《2.模型》文件夹。

里面有14个模型，把这些模型复制到SD文件夹里。

具体位置：SD文件 > models > ControlNet

![](img/c2986b5d82593a2f3a86d4389c6eb787.png)

到这里，ControlNet就已经安装完成了。

# 四、ControlNet基础操作流程

ControlNet一共有14个模型，理论上就对应14种用法。

甚至可以两个或者多个ControlNet一起用，这样就有更多的玩法。

但无论如何，它们的具体操作步骤都差不多。

> 接下来先讲解ControlNet的统一操作方法

> 再讲解ControlNet每一个模型的功能

我们就用最常用的“控制姿势”作为例子。

详细讲解ControlNet的具体操作步骤：

+ 1.基础设置

+ 2.ControlNet的使用

现在我们需要让黑色衣服的小姐姐摆出白色衣服小姐姐的动作，得到最右边的照片。

![](img/659a7cff22086a0a9530f593f32502fe.png)

## 1.基础设置

首先先正常生成一张满意的照片。

这里的基础设置就是：选大模型、写关键词、用Lora、参数设置等等。

这一步的内容在Stable Diffusion的教程里面都有详细讲到，这里就不再具体去拆解了。

> 《Stable Diffusion终极宝典》链接：...（如果忘记了或者有不懂的可以看回这篇文章）

![](img/843ef35a293f5e6f3a857796302f8ca3.png)

这时候直接点击生成就得到了一张比较满意的照片。

![](img/72fe271683c2fea079c164d3fb5d016f.png)

为了等一下加上ControlNet控制姿势也能生成出来一样的照片，我们要固定照片的随机数种子。

![](img/bf6dec6079bd52cc504285fc54828891.png)

接下来我们就在ControlNet里面控制小姐姐的姿势。

## 2.ControlNet的使用

ControlNet的使用方法就只有两步：

+ 上传图片

+ 选模型

滑到SD最下面打开ControlNet的面板。

![](img/e3ba16eae845aab38de1a13a3eaeb44a.png)

上传一张人物姿势的照片。

下面的“**启用**”按钮一定要打开，其他按钮可以按照我的选。

> 电脑显存比较低还可以打开“低显存模式”，但是照片生成速度会比较慢。

![](img/7539a8b0854e6c96195c067a132219af.png)

看到控制类型有很多个选项，这个其实就是快捷键。

选中“OpenPose”。

就会自动帮我们加载预处理器和模型。

![](img/3e1fac9e55fea4ea516fa60903b93588.png)

点开 **预处理器** 的选项卡，里面的所有预处理器都是去识别照片姿势的，只是识别的东西有多有少。

我们这里就用最普通的“openpose”。

> 其他的会在后面细讲。

![](img/b8e6d16c5f4a8abc032b300e8e9ac18c.png)

点击爆炸按钮 “💥” 就可以在图片右边看到预处理之后的人物姿势线条。

![](img/fcc5a1ef1d036b54a62cb4c6a579a5ab.png)

最后点击生成，小姐姐就摆出我们指定的姿势了。

![](img/2627957d02c93bcf0aa3a023ccb6d643.png)

![](img/6e9317336774e83e9f9e821f41a4e9d2.png)

ControlNet不同功能的实现其实就是上传不一样的照片，然后选用不一样的预处理器和模型。

一般情况下，预处理器和模型名字一样，是配套使用的。

ControlNet是辅助我们生成想要的照片的一个工具。

我们的大模型和关键词也非常关键。

要换照片风格一定要记得**换大模型**。

> 一般情况下二次元图片用anything

> 真实照片可以用chilloutmix

接下来我们就看一下每一种预处理器和模型都有什么用。

# 五、OpenPose姿态控制详解

这一节讲的是openpose模型，主要控制生成照片人物的姿势。

这里的姿势有**身体姿势、表情、手指形态**三个。

可以只控制某一个或者两个，也可以三个一起控制。

> 身体姿势

> 身体姿势+脸部表情

> 只有脸部表情

> 身体姿势+手指+表情

> 身体姿势+手指

![](img/840136cf012201d2d37a8ad6e3b55b45.png)

## 1.控制身体姿势

一般情况下，在SD里面生成一张照片，照片人物的动作都是随机的。

但ControlNet可以让生成出来的人物摆出任何你想要的姿势。

![](img/99dcba4efcfb30c2e695a5d70a4345a8.png)

![](img/f99f9682fad1e2e1bb4448ec871272f9.png)

首先我们正常设置大模型和关键词。

然后打开ControlNet，上传自己想要生成的姿势照片。

配置如下：

预处理器：openpose        模型：openpose

![](img/7a32dcacdf34b7585a1acb07b03c782f.png)

点击预处理的爆炸按钮就可以看到，模特的姿势被提取成了一个火柴人。

里面的小圆点就是人体的重要关节节点。

![](img/bee775a3f45dde292abb35260b340663.png)

看看生成出来的照片，模特的姿势就几乎完全复刻出来了。

![](img/53bdd5b2416fbd9cbbb045e64f27c617.png)

## 2.控制人物姿势和手指

除了识别人物整体的姿势以外，还可以识别手指的骨骼。

这样在一定程度上就可以避免生成多手指或者缺少手指的照片。

![](img/085e40f64170acd9a09cd7ba8944cb91.png)

![](img/5bfec7f19d024be241d2e78e66780bd4.png)

具体的操作跟前面是一样的。

只是预处理器的选择不同。

配置如下：

**预处理器：openpose_hand       模型：openpose**

![](img/ddaef8203c1b900b3ee145b88a7f3cc5.png)

看看SD预处理之后的火柴人，在人体整体姿势的基础上，还多了线条和节点表示手指。

![](img/9f2ccc37eeaa361ca744a8ceec08995f.png)

## 3.控制人物表情

openpose除了控制人物的姿势，还可以控制人物的表情。

> 但是用ControlNet复刻人物表情比较适合放特写的大头照

> 这样识别出来的五官才会更加精确

> 相对应的也只能生成出来大头照

![](img/65d201d55e87099af3d25e4dd3e0f1a6.png)

![](img/f271883d48fb256445e78a166e8d55ef.png)

这里我们又换了一个预处理器。

配置如下：

**预处理器：openpose_faceonly       模型：openpose**

![](img/38e9bf23c0dfe71c11924f7f12cb69ae.png)

预处理之后就是把模特的脸型五官用点描出来。

![](img/a3503ea5f037adc49319c5f1a43f68ff.png)

看看生成出来的照片，脸型和五官在一定程度上都还原了。

> 但是，如果你生成的照片用了Lora

> 再用ControlNet控制表情可能会导致生成出来的照片跟Lora的人不太像

> 因为生成出来的照片的人物五官和脸型都被ControlNet影响了

![](img/8b7c15bb00e405a1d9cf297f13caed07.png)

## 4.全方面控制人物姿势

这里我们是把人物的整体姿势、手指、表情都复刻了。

![](img/c4579dae024a0c3aeace3db75f90cda0.png)

![](img/34ff8c20222efcb11818fe55dfdc439c.png)

配置如下：

**预处理器：openpose_full       模型：openpose**

![](img/e5f1d466aa8aedefe36aee590cffc4e6.png)

看看处理后的照片就会有我们上面说到的所有东西。

![](img/2b2c1f28299e1fbea56569e0e4141885.png)

## 5.自由编辑火柴人

有时候预处理器处理出来的火柴人可能会不太准确。

又或者我们需要更加细致的去调节。

这时候我们可以再安装一个插件，这样我们就可以自己去调节预处理之后的火柴人。

![](img/83d0b107643f71206fb7bbb6ca9055a5.png)

### 01.安装插件的方法：

①在“扩展”里点击“可下载”页面

②点击“加载扩展列表”

③在搜索框里输入“openpose”

④安装“sd-webui-openpose-editor”

![](img/66e16492e84946fb6a66e81cf004899b.png)

⑤点击“已安装”页面

⑥点击“应用更改并重载前端”按钮

![](img/e262ffe3d2420c8db7afa2e79145b1f5.png)

这样插件就安装好啦！

### 02.插件的使用方法

接着我们回到ControlNet里面。

点击预处理后的图像旁边的“编辑”按钮，就可以自行去编辑火柴人的节点。

> 如果打开编辑按钮是空白的，那就先点击一下预处理之后的图片，再去编辑。

![](img/6a0c3bb376c4496a5f5d1ed86a76b46b.png)

把鼠标放到圆形节点上面，就可以调整位置。

调整好了之后，点击左上角的“发送姿势到ControlNet”就可以啦。

![](img/946d323cd1f90f978eb536c5d288893d.png)

这样通过自己的调节，把腿的节点拉长，就可以生成一个大长腿美女了。

![](img/500485a4baa48c96f0e909b4f015682c.png)

![](img/831e45f34af1be295c112409f03c13ec.png)

## 6.小结

识别人体姿势有五个预处理器，在这里有一些我自己选预处理器的小技巧。

在日常使用中，如果原图的手指骨骼比较清晰，可以用识别到手指的预处理器。

如果识别出来的手指线条比较乱，自己调整也没调整好，那就只识别身体姿势。

不然生成出来的照片手指反而更乱了。

控制表情的最好用在生成近景特写图片，这样识别出来的才比较准确。

![](img/bd18b3318570393c79a205d679083633.png)

# 六、线条提取模型解析

这一节会讲到lineart、canny、softedge、scribble、mlsd五种模型。

它们都是用来提取画面的线稿，再用线稿生成新的照片。

![](img/0d5ab17e815abcc11013c2ef633df362.png)

## 1.lineart

lineart是一个专门提取线稿的模型，可以针对不同类型的图片进行不同的处理。

点击选择“Lineart”，预处理器和模型就会自动切换。

![](img/73d6cfe6de807878f2c5bb6e8907f483.png)

点开预处理器。

里面的各种模型可以识别不同图片的线稿。

> 动画风：lineart_anime 或 lineart_anime_denoise  
> 铅笔素描：lineart_coarse  
> 真实摄影：lineart_realistic  
> 黑白线画：lineart_standard  

![](img/abe667ce8d0fce21d9b388a80c7d8d09.png)

### 01.二次元图像处理

从动漫画面中提取线稿，随后进行重新着色。

![](img/0b4c8f3b3e8a57e56e170930e92549c5.png)

![](img/5c8e6187511fdf515b1344789d377400.png)

处理动漫图像前，请先切换到**二次元专用的大模型**。

提示词方面，建议加入一些提升画质的词汇，并简要描述图中出现的主体物体。

特别注意：输出尺寸的比例必须与原图保持一致。如果比例不匹配，系统会自动裁剪并放大，导致画面变形。

ControlNet 参数配置：

**预处理器**：lineart_anime 或 lineart_anime_denoise，**模型**：lineart  

![](img/3f9c6de4521c9730cc0a460abbd99baf.png)

不妨将两种预处理器的结果对比一下，挑选自己更中意的那一个。

**lineart_anime**

![](img/709fb537b170738e2dad01df5247b8f7.png)

![](img/9c8b453a7c58fe9abb7d56d64fd36378.png)

lineart_anime_denoise  

![](img/9c0e67e1cfa3fc03363428e13a186165.png)

![](img/716f487d021ff60ba5c1debe1f9341d4.png)

### 02.素描风格图像

![](img/db25b505505f09aa6a842e3f1143c692.png)

![](img/d14af5162e9ce180fa0dfbe57b735a5f.png)

ControlNet 参数设置：

**预处理器**：lineart_coarse，**模型**：lineart  

![](img/2d2e08a5eb26e01eeb2dfc65eb0f170d.png)

### 03.真实照片处理

上传一张自己的照片，提取其中的线稿，生成二次元风格的头像。

![](img/d304a68d00f15ab9d5b1e65202a79d3c.png)

![](img/465fcd404d237ad1db9ea2c545bcfc63.png)

若想获得二次元效果，必须先更换为合适的大模型。

ControlNet 模型选择：

**预处理器**：lineart_realistic，**模型**：lineart  

真人照片转为二次元时，五官比例容易出现不匹配的情况，此时可以适当降低 ControlNet 的权重。

![](img/ce684d25f8e26f87ed52682685c190f3.png)

此外，也可以把真实照片转换成另一张长相非常相似的真实照片。

![](img/965416fb1cbf599d9fcc209bb2d14a5e.png)

![](img/dee12ef11675a7a9dd477183dce90471.png)

### 04.黑白线画

![](img/fa3f866b989a198b83e36b4036da65b9.png)

![](img/d87936da5af2b193c758bfce6a2c4ef0.png)

![](img/53430ffd90f63e69a203b80e380f5685.png)

ControlNet 参数设置：

**预处理器**：lineart_standard，**模型**：lineart  

![](img/6a1dec807e250c8f5af2166d11516819.png)

## 2.Canny 边缘检测

Canny 能够捕捉画面中绝大多数线条，从而最大限度地还原原图，尤其适合二次元图像。

![](img/d25928276036dc7704e579f1bcb462ec.png)

![](img/fcc7f85bfc1d2f03644505b0642098e7.png)

ControlNet 模型选择：

预处理器：canny，模型：canny  

![](img/eb346d68bd62b17a3ea67b1f971f89ab.png)

![](img/b3dbfb8644f89428d50f7efea3480038.png)

![](img/dfa874248c63859141ae62128276180e.png)

## 3.SoftEdge 软边缘

SoftEdge 只能捕捉图像的大致轮廓，线条较为柔和，这样 Stable Diffusion 就有更大的发挥空间。

![](img/d64629762c77a7a93379eaf2d8e4febf.png)

![](img/b69450153a80a294092b524d962a0389.png)

ControlNet 模型选择：

**预处理器**：softedge_pidinet，**模型**：softedge  

![](img/a1c6394ab81a5e219c10cc73a4cb3889.png)

![](img/d45c7ae96be0bb22c10098b48fd49fb7.png)

![](img/29489a5e18de05e85241ede819eab997.png)

## 4.MLSD 直线检测

该模型仅能识别直线，因此仅适用于房屋设计场景。

![](img/b6472127c093a0a696d443e6bd26a2e5.png)

![](img/8fb109f6e2184b31c77fbd6f2dc1783f.png)

ControlNet 模型选择：

预处理器：mlsd，模型：mlsd  

![](img/e3e83ac901924d2817842147309c32d0.png)

预处理后的图像中只保留直线，绿色植物、瓶子等带有弧度的线条会被忽略。

![](img/44b886b0e7f37d3bc91dc0f9d0b4193c.png)

## 5.Scribble 涂鸦

该功能与图生图中的涂鸦功能类似。将自己随意画制的草图导入，再输入关键词，即可得到线条一致的照片。

![](img/70d493faee2f46c0cb7f6488f1d08b4f.png)

![](img/99b830cb766045db31fa47f0c239001a.png)

ControlNet 模型选择：

预处理器：invert，模型：scribble  

![](img/9a946a366dd59ae2762c683a1864c2fa.png)

## 6.线稿模型选择指南

线稿识别模型种类繁多，若不确定在什么场景下选用哪个，可以参考我的建议：

1. 需要最大程度还原原图：canny  
2. 仅想控制构图，留给 Stable Diffusion 更多发挥空间：softedge  
3. 真实照片、素描照片：lineart  
4. 建筑与室内装修：mlsd  

# 七、空间深度约束（Depth）

能够精准复刻房屋线条，同时让物品与镜头的前后关系非常清晰。

![](img/8a933fbf4274f6cd708ef28ae1865826.png)

![](img/df07530340edcdf938bcd79045c0a0ab.png)

ControlNet 模型选择：

预处理器：depth_leres++，模型：depth  

![](img/6a66799f337c7e3bfb048d85859f3aea.png)

# 八、物品分类约束（Seg）

识别图像中的不同物体，并用不同颜色进行区分。

![](img/630d2fe29b19d1c8e25f2be1907e9594.png)

![](img/6eb37f709030d514b5eba27137a7ea59.png)

ControlNet 模型选择：

预处理器：seg_ofade20k，模型：seg  

![](img/e40bb1f036d5c9187e6d3c1e5c7d61a0.png)

你可以将 Seg 色块图下载下来，在 PS 或其他修图软件中修改图中物体的颜色，这样 Stable Diffusion 就会依据颜色生成特定物品。

> 网盘文档中列出了各颜色对应的物品类型  

![](img/b69a836a9267afecb33108be6b1db9ef.png)

![](img/b8a0948826be2b58b54573882c7e0923.png)

## 小结：建筑装修模型对比

到这里，建筑装修已经有三种模型可供选择：

1. 只还原整体结构：mlsd  
2. 还原物品的先后关系：depth  
3. 较好地还原原图中已有物品，并希望自行后期编辑色块、改变室内装修结构：seg  

Depth 和 Seg 除建筑外，也适用于人物照片。

# 九、风格约束模型

本节将介绍 Shuffle、Reference、Normal、T2IA 这四个模型。

![](img/fa24d16bbeea70167781f343a83ee6e7.png)

## 1.Shuffle 风格迁移

把其他图片的画风迁移到自己的照片上。第一张为原图，其余三张分别是水墨画、油画、赛博朋克风格迁移后的效果。

![](img/2510b7e98229b82b1fd08a8638e7fe43.png)

![](img/8a307d8f59d8a87518f7556f288892d0.png)

![](img/b6f96daa85aac4d79ff23b832d22ea18.png)

![](img/c9b0bf0f6c810f9203f58c5c31edee6c.png)

先使用大模型和关键词生成一张自己喜欢的图片，并锁定随机种子。

接着打开 ControlNet，将另一张照片的画风迁移到自己的照片中。

ControlNet 参数设置：

预处理器：shuffle，模型：shuffle  

> 用 Shuffle 可能会影响原图形状，可以适当调整“控制介入时机”参数。  

> 建议设置在 0.2~0.3 之间。  

> 可以先生成大体形状，再更改画风。  

> 或者使用两个 ControlNet：一个锁定线稿，一个负责影响画风。  

![](img/f578b0c996056ab8ca149adf0e84b490.png)

## 2.Reference 角色还原

能够很好地还原原图中的角色。

### 01.让静态照片“动起来”

让原本坐着的小狗跑起来。

![](img/9d761b62078562f0913695936e1888cb.png)

![](img/00be00131cd401f32083039d969e017b.png)

选择写实风格的大模型，关键词输入：一只狗在草地上快乐地奔跑  

![](img/3aaaa46c06612bb21de3a921044522f0.png)

ControlNet 模型选择：

预处理器：reference，无需模型  

![](img/bc1540731924a0a2919fdfad97f537c9.png)

### 02.人物角色精准还原

给 Stable Diffusion 一张人物参考图，它会根据五官、发型来还原该人物。

![](img/4b46d07fc15b469852158013dbf2eff4.png)

![](img/48baa5eb7293a1bb81dbd08a0de14bf5.png)

具体操作与上述相同。

关键词还可以加入情绪描述，或更换不同的服装、发型。

![](img/0dbc76b947d5b0cc6422304db1f1c969.png)

![](img/fd3de7b7b48bd100ae7e7820d7ad9c99.png)

## 3.Normal 法线模型

该模型可参考原图的明暗关系，并还原原图姿势。

![](img/9f0af40afe23cbf6fce6c1970c556055.png)

![](img/e745dcd5548bf4947ed06b9e475ca4e1.png)

ControlNet 参数配置：

**预处理器**：normal_bae，**模型**：normalbae  

![](img/7c495244e3a0b70cd5229c336cf3f35e.png)

## 4.T2IA 特殊模型

T2IA 这个模型比较特殊，不同的预处理器需要搭配不同的模型。

它主要具备三个功能：

1. 将原图颜色模糊成马赛克，再重新生成图片。  
2. 提取素描线稿，生成真人照片（效果不佳，建议直接使用 lineart）。  
3. 参考原图风格，生成相似风格的照片。  

参考原图的颜色，将原图模糊成马赛克，再生成图片

![](img/309efe6350723e2ec7d6a4a8cb8e39a8.png)

![](img/895c4dc2d5e7072339e359f25e011eb2.png)

ControlNet 参数设定：

**预处理器**：t2ia_color_grid，**模型**：t2iadapter_color  

![](img/c3eb6af65acd8b4afe070d677170ed24.png)

# 十、重绘功能（Inpaint）

与图生图中的局部重绘类似，但 Inpaint 能让重绘部分与原图融合得更自然。

## 1.画面内容消除与修复

![](img/4ba6665e805ec4f38af6f75cc6196ab3.png)

![](img/b55c138af9ac16e5102be1b222c9fa1b.png)

![](img/af773b59c4f83d2eee430c51e7ef0a1b.png)

关键词填写照片背景的描述词。

ControlNet 模型选择：

**预处理器**：inpaint_global_harmonious，**模型**：inpaint  

> inpaint_global_harmonious 预处理器会对整张图进行重绘，重绘后整体融合效果较好，但色调会发生变化。  

> inpaint_only 则只重绘涂黑的区域。  

为了让重绘后的图片更像原图，可以把控制权重拉满。

![](img/47d6c248cdc30417604d3221e02c40a3.png)

可以对比一下图生图局部重绘的效果，不如 Inpaint。

> 这张图是我在生成十几张之后挑选出来比较满意的一张。  

![](img/878cdb80e36266bd6b68f03e0b06a310.png)

## 2.人物换装操作

![](img/5df58c9313f252e170b262f533da41c6.png)

![](img/d621786130d4dfe6f7c19dcd68ddf0bc.png)

操作方法与上述相同，只需更换关键词的描述内容。

# 十一、特效模型（IP2P）

给照片添加特效。

目前该功能实际用途不大，主要用于娱乐，比如让房子变成冬天、让房子着火。

![](img/ce9e157fb590936dd6f844aec476d064.png)

![](img/3793c2cb3307419c1995f711e665bd91.png)

![](img/ab31f6dc7793894321c99b99551b6a85.png)

此处需要输入的关键词比较特殊，要在关键词里输入：make it ....（让它变成...）。

例如让它变成冬天，就输入：make it winter。

ControlNet 参数配置：

预处理器：无，模型：ip2p  

![](img/a716908b95fd13de9fa83bedf4bb5169.png)

# 十二、照片细节增强（Tile）

Tile 模型的玩法不少。

## 1.图像画质修复

![](img/16e956651dd6202c8dea3fbe1cad5653.png)

![](img/5817ecce1710a68654a679b6bea62837.png)

ControlNet 参数设定：

预处理器：tile_resample，模型：tile  

![](img/3ac328b4eb11bcb22b41e793e261d7af.png)

不过这种修复画质的方法可能不太适合真人照片。因为 Tile 模型的工作原理是先忽略照片的一些细节，再补充一些细节，而 Stable Diffusion 自己添加的细节可能会导致生成的照片与原图不太像。

![](img/dd7ee477c365752da808dcc360089394.png)

![](img/dd4eed85d0d11a4401385b9f057b2628.png)

## 2.草图涂鸦处理

![](img/b9e42b039940872f743ab00dcf006da6.png)

![](img/5f4a0cf02adf9c90b2aee4585568906d.png)

## 3.真人照片动漫化

![](img/773df3995c155e3924f0877717af7d48.png)

![](img/1624a9ed26f86ef2b6060d28f21d2f80.png)

## 4.动漫照片写实化

![](img/739bcdf17b0d1725224982a88e4d1576.png)

![](img/1ce75726713994fbce60bfe25835a51a.png)

![](img/1715b61bc09584d2e69d1f2ae38c8114.png)

![](img/42cc619bdf6e93fe4e92ec67c3a35c7a.png)

# 十七、结语

这是整个 ControlNet 的思维导图。

希望能帮助大家更好地梳理 ControlNet 的功能用途。

目前使用 Stable Diffusion 很多时候仍在“抽卡”，ControlNet 只是能提高成图概率，并不代表用上它就一定能出满意的照片，模型、关键词和参数仍需反复调整。

随着 AI 技术不断迭代升级，未来还会有新模型、新技术出现，AI 绘画最终或许能做到——生成的图与脑海中想象的画面一致。

如果你对 AI 感兴趣，可以关注我的公众号：吴东子 AI，也欢迎分享给身边想学 AI 技术的朋友。里面有我之前发过的所有文章，之后也会持续更新实用的 AI 教程。

你好，我是吴东子。

我一直致力于用“大白话”拆解复杂知识，确保哪怕是没接触过的长辈也能听得懂、学得会。我分享的每一条内容，都是经得起实践检验、可以直接落地的干货。

本期分享就到这里，我们下期文章再见！

📁 网盘资源：https://pan.baidu.com/s/1EFXv7dgWu2vIH86gwSpfkQ?pwd=4dxj
🔑 提取码：4dxj

📖 吴东子AI账号简介：https://ry5hwpuf7b.feishu.cn/wiki/space/7283841978071072772?ccm_open_type=lark_wiki_spaceLink