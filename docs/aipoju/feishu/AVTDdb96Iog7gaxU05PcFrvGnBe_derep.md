# AI建筑设计快速上手：线稿秒变彩图，三步搞定效果图

大家好，我是XXX。

简单来说，AI建筑设计就是利用AI绘画程序，将只有黑白线条的建筑草图，转化为丰富多彩的逼真渲染图。

对专业建筑师而言，短时间内产出多套方案供客户挑选，工作效率明显提升。普通爱好者也能凭创意，瞬间批量产出十几种风格迥异的建筑效果图。哪怕是小孩子随意涂鸦的草图，也能借助AI绘画变成真实建筑场景。

我亲自实测了十余种建筑风格，整理成这套完整的制作流程。本文将围绕三个核心环节展开：模型安装、SD基础参数、Controlnet配置。跟着步骤来，你也能做出同样的AI建筑效果图。

涵盖中式庭院、未来科幻、城市鸟瞰、线稿手绘、平面设计等多种风格。

文中用到的全部模型文件已打包放在文末网盘，无需另行搜寻。整理过程耗时不少，希望能帮到你。

严禁抄袭搬运，违者必究。

# 一、AI建筑设计是什么

AI建筑设计的本质，是用AI绘画工具把黑白线稿渲染成彩色效果图。

几分钟之内，一张线稿就能拆解出多种甚至十几种不同风格的建筑表现，设计师能在短时间内呈现多份意向方案给客户。

![](img/9692a63de0f09da01d899953adb42ccc.png)

![](img/5994bf119c9f0e92097437cb6a7b3174.png)

这个功能也可以拿来娱乐：把普通建筑改造成科幻电影场景；不喜欢的话，也能切换成复古中国风；甚至孩子的一张简笔画，也能经AI绘画转化为现实建筑。

![](img/6142196c7eead74211a074500166f402.png)

![](img/f1e4fbfc012c27d2412b0a1af9953ec5.png)

![](img/ebb1a39c10c42b150ab6f674525bf2d7.png)

![](img/b51e49d5b8b0aa72f57ccd44f9e9e452.png)

房间装修风格也能一键更换；城市规划鸟瞰图，AI工具也能一键生成效果图；室内平面设计图同样可以制作。

![](img/05df083548af58f1a8d0ed7a50aa1150.png)

![](img/075047df8450202d2db81d3ed8763d56.png)

![](img/387b05bfc252a23f6b3be559c52898d2.png)

![](img/0ecd00cb631d24b65e91230f0c013fe2.png)

![](img/9cd83fc62aff8f3372a1862f58aca66c.png)

![](img/d380bdf29008fdb65839d2b55fd592a1.png)

# 二、利用AI工具将画作转化为效果图的具体步骤

整个流程可以拆分为三步：安装模型、调整SD基础参数、配置Controlnet。

接下来以一张具体线稿为例，详细拆解每一步操作。

![](img/96afa1a03e9ea362daeebede23efe09a.png)

## 1. 模型安装

想要出图效果好，需要安装两类必备模型：

01. 基础大模型
02. Lora模型

基础大模型直接决定出图质量；Lora模型则有助于更好地控制图片特征和风格。

### 01. 安装基础大模型

想要出图效果好，首先得有一个实用的基础大模型。

市面上建筑类大模型繁多，我测试了很多之后，才挑选出一个出图稳定且实用的版本，为了节省大家寻找时间，已经放在网盘里。

安装方法非常简单：

只需从网盘“大模型”文件夹下载模型文件。

![](img/da44ad420e7ebb1cc0b2ea509f64c52e.png)

接着将文件夹内模型复制到对应目录：

> 存放路径：SD文件夹\sd-webui-aki-v4.2\sd-webui-aki-v4.2\models\Stable-diffusion

![](img/478c477ae366c1840bf796f8c7688cc1.png)

### 02. 安装Lora模型

此操作与安装基础大模型基本一致，只是复制目标文件夹不同。

先从网盘下载Lora模型文件。

![](img/c3760f18d1d088ec5a14cde58433d47a.png)

再把Lora模型复制到指定文件夹。

![](img/43eab9e3e205a4d02baff233656f02a7.png)

模型安装完成后，记得重启SD，这样在SD界面中才能看到新增模型。

## 2. SD基础设置

SD基础设置包含三项：

01. 选择大模型
02. 编写关键词
03. 设置参数

### 01. 选择大模型

直接选中刚才添加好的基础大模型即可。

![](img/e89617665eed537bff9dc5f11d319b5a.png)

### 02. 编写关键词

由于图片风格需要借助Lora来控制，因此在编写关键词之前，先把所需Lora添加进去。

先点击生成下方的红色按钮。

![](img/50887a40162ee0cb4756b86eb1d9fd24.png)

然后选中Lora，在列表中选择想要的模型。

![](img/f06556171072a2912cc48dd5ff0f4ac7.png)

这样就能看到Lora模型已添加至正面关键词。

![](img/5b724c715e9512a64300a6e14057feb3.png)

编写关键词前要注意：有些大模型带有触发关键词，必须先在正面关键词中填写触发词，模型才会生效。

例如我们使用的这个大模型，触发词就是"LAOWANG"。

![](img/9634926a021c395a9a70cdf25ac1b5fd.png)

添加完Lora和触发关键词后，就可以开始编写关键词了。

由于每张线稿的建筑各不相同，需要描述线稿建筑以及希望出现的画面。

> 例图关键词：

> <Lora:(设计)现代小型建筑xs architectural-6:1>，LAOWANG,Highest quality,ultra-high definition,masterpiece, 8k quality，

> modern architecture,morden style,retro architecture, luxurious architecture, Single family villa

> 通用负面关键词：

> (worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy,DeepNegative, skin spots, acnes, skin blemishes,(fat:1.2),facing away, looking away,tilted head, lowres,bad anatomy,bad hands, missing fingers,extra digit, fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing arms,missing legs,extra digit, extra arms, extra leg, extra foot,teethcroppe,signature, watermark, username,blurry,cropped,jpeg artifacts,text,error,

![](img/06489ff43dfb63dd691e43fccf596cbf.png)

### 03. 设置参数

迭代步数设为30。

采样方法选用DPM++2Sa karras。

该模型推荐分辨率在1024*768以上，因此宽度和高度可以适当调高。

把所有参数都设置好之后，第二步便算完成。

## 3. Controlnet设置

先把图片拖入Controlnet框内，然后点击“启用”、“完美像素模式”、“允许预览”。

控制类型选择“Scribble涂鸦”，其实选“canny硬边缘”和“Lineart线稿”也可以。各位可以逐一尝试，不过经过大量测试后，我觉得“Scribble涂鸦”更适合发挥SD的优势。

控制权重设定在1-1.3之间，点击中间的小火花图标预览，然后点击生成。

![](img/b1433f1b5bdae975482602bbd4088551.png)

这里需要注意，由于每张线稿不同，Controlnet参数并非固定不变，需要根据线稿与出图效果不断调整。

最后直接点击生成，第一张线稿图就完成了。

![](img/e1407181bed5597444e4aa4610195719.png)

## 4. 局部重绘

如果对图片某部分不满意，可以利用Controlnet的“局部重绘”，把不想要的部分涂黑，重新生成该部分。

![](img/1b44a046636e60805e8fefed2bc91881.png)

![](img/9edc6a711cded4dca26daa82807ed795.png)

![](img/d8c755a9b7776146764248ea5c1c4839.png)

## 5. 各类风格Lora与关键词

为了让大家能创作不同建筑风格，我尝试了众多Lora模型并出了很多图，整理出部分出图效果不错的建筑风格Lora和关键词，都已打包放在网盘，直接下载即用。

### 中式庭院风

Lora:<Lora:Isometric_Chinese_style_architecture_v1:1>

> 关键词：

> <Lora:Isometric_Chinese_style_architecture_v1:1>,LAOWANG,Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)
> Chinese style, Chinese courtyard, detached villa, Chinese architecture,

![](img/263bc6eb3032d2f1b4ce11d87203a4d7.png)

![](img/deb407108908dbf64b983217ed6751c0.png)

### 未来科幻风

Lora：architecture <Lora:新科幻Neo Sci-Fi_v1.0:1>

> 关键词：

> architecture <Lora:新科幻Neo Sci-Fi_v1.0:1>，Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)
> LAOWANG,architectural photography, science fiction style, cyberpunk style, science fiction architecture,

![](img/1e6d2435995e3b4120c0c4e3ab4aa258.png)

![](img/6e4bcec0353a842c34698e97272bef2f.png)

### 魔幻月夜风

Lora:<Lora:xsarchitectural-12NightMoonsci-fi:1>

触发词：

FOREGROUND前景

MOONLIGHT REFLECTION月光倒影，SACREDNESS神圣，LANDSCAPE景观，BRIGHT明亮，FHD食物及卫生局，4K，HIGH RESOLUTION高分辨率，REALISTIC现实，HYPERREALISM超现实主义

> 关键词：

> <Lora:xsarchitectural-12NightMoonsci-fi:1>,Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)，
> LAOWANG,,retro architecture, luxurious architecture, Moonlight reflection, sacred, landscape, producing many glowing minerals,space,bright,

![](img/c3f716d13aeecfd8e1e19453625100d0.png)

![](img/a3bfba4c31858d72bed89a0683340958.png)

### 城市鸟瞰图

Lora:<Lora:老王MIR建筑鸟瞰表现增强_v0.6废物版:1>

> 关键词：

> <Lora:老王MIR建筑鸟瞰表现增强_v0.6废物版:0.5>, LAOWANG,(extremely detailed CG unity 8k wallpaper)
> Aerial view, urban planning, modern urban design, modern style architecture, metropolis, (extremely detailed CG unit 8k wallpaper), (masterpiece), (best quality), (super detail), (best illustration), (best shadow),

![](img/ca161e0ec00f01df5e293dae81526f23.png)

![](img/090bf6537bc2a9bb876d8fadc0462c81.png)

### 室内平面图

Lora：<Lora:lwpm-v0.1P:1>

触发词：Rendering floor plan

> 关键词：<Lora:lwpm-v0.1P:1>,Rendering floor plan, LAOWANG, Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)
> apartment floor plan rendering, interior design top view, white background, best details, complete furniture,

![](img/0721ff93e75841fe088d94e1ad858029.png)

![](img/7f9677ea137d74cdc0b0ca09160c2253.png)

### 苏式园林风

Lora:<Lora:suzhouyuanlinV1 (1):1>

触发词：

EAST_ASIAN_ARCHITECTURE东亚建筑

ARCHITECTURE建筑

BRIDGE舰桥

BUILDING建筑物

GARDEN花园

> 关键词：

> <Lora:suzhouyuanlinV1 (1):1>,Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)，
> LAOWANG,retro architecture, luxurious architecture, Buildings, gardens, bridges, East Asian architecture, Suzhou gardens

![](img/c9e659a667e54e66829514577ad9855a.png)

![](img/4b636b647294e7b4c6c9d7e143b8f8a9.png)

### 水彩漫画风

Lora：<Lora:JZCG021-Comic building:1>

触发词：JZCG021

> 关键词：

> <Lora:JZCG021-Comic building:1>,JZCG021,scenery, outdoors, motor vehicle, sky, car, tree, ground vehicle, cloud, building, multiple girls, road, window, street, walking, day, lamppost, blue sky, city, sign, crosswalk, artist name, multiple boys<Lora:XSArchi_113:1>, (masterpiece),(high quality), best quality, real,(realistic), super detailed, (full detail),(4k),8k,

![](img/0a4c6ce9094e17c7c61fa594a89012ea.png)

![](img/6b49f5f7fb2a61865d767e3c6d3c074f.png)

### 漫画风建筑线稿

Lora：<Lora:XSArchi_113FacadeOfMangaStyleBuilding漫画风格建筑正面:1>

> 正面提示：<Lora:XSArchi_113FacadeOfMangaStyleBuilding漫画风格建筑正面:1>,Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)，

> LAOWANG,modern architecture, modern style,retro architecture, luxurious architecture,

![](img/774bde1149b8b52fd11574da020abbec.png)

### 热带海岛度假风

Lora:Delfino _ Plaza

触发词：Delfino _ Plaza

> 正面提示：

> <Lora:Delfino_Plaza:1>,Delfino_Plaza,Highest quality,ultra-high definition,masterpiece, 8k quality，

> LAOWANG,modern architecture, modern style,retro architecture, luxurious architecture, Tropical, Beach

![](img/35c2f30de137d2cda570ef1cdde51bcd.png)
![](img/0e9f482037adc4ab70636e1f575312f3.png)

除了文中列出的这些建筑 Lora，网盘内还放置了更多可用模型，触发词同样已标注清楚。看完本文后，你可以自行参照教程进行测试，体验实际效果。这里就不再逐个贴出各风格示例图了。

# 三. 室内空间设计

若你准备家居装修，可以借助 Controlnet 完成室内空间设计。无论是尚未装修的毛坯房，还是已入住的住宅，都能快速呈现不同的装饰风格。

![](img/6b4f2774428bc36ccdeeaabbcf6fe366.png)
![](img/1ba530cb099335a23ca50e26910d8a89.png)

整个流程只需三步即可完成：

1.上传房间照片
2.选择控制类型
3.输入提示词

## 1. 导入室内照片

操作与前文一致，直接将图片拖入上传区域即可。

![](img/6141b48740b0624d0539acad8cbe38e8.png)

## 2. 确定控制方式

可供选择的有两类：

### 01.MLSD 直线检测

该模式仅会提取房间内的直线结构。若你希望在更换风格的同时，也一并更新室内陈设，可以选择此项。

![](img/e7e2e32515a52571f0c522c997603343.png)
![](img/a70c3f1b2767a43d0363ddb53e75f869.png)

### 02.SEG 语义分割

该模式会用颜色块锁定房间内全部物件，使其保持原样。若你只想更换装饰风格，又不希望动原有家具，建议选择这一项。

![](img/1a38e36a448ac70f5050ffb112fc6b0a.png)
![](img/351069949aeb1b754b9c23d27f70fdab.png)

大家可以根据自己的需求自由选择。

## 3. 编写提示词

加载 Lora 及其触发词之后，还需要在正面提示词中描述你希望呈现的家具与物件，例如白色沙发、咖啡色茶几等。完成后点击生成按钮即可。

此外，我们还整理了一份室内设计提示词分类表，撰写时可供参考。

![](img/0891909f81082da718b7c67ca5123bbd.png)
[XXX的建筑设计关键词分类查询](https://ry5hwpuf7b.feishu.cn/sheets/EMsjsHPNahgSIhtmLnEcAj5dnld?from=from_copylink)

#### 末世废土：

Lora:<Lora:末日风格室内_v1.0:1>

Lora触发词：Future style

> 正面提示：

> <Lora:末日风格室内_v1.0:1> ，highest quality,ultra-high definition,masterpiece, 8k quality,Many details,(extremely detailed CG unity 8k wallpaper)

> LAOWANG, one bedroom, Reasonable layout，Future style, apocalyptic style, bedroom, bed

![](img/a9edb47831fa56186b0a306a4d3e9334.png)

#### 新中式家居：

Lora： <Lora:素雅新中式_室内设计_三绘_01:0.6>

Lora触发词：xzs

> 正面提示：

> <Lora:素雅新中式_室内设计_三绘_01:0.6>,highest quality,ultra-high definition,masterpiece, 8k quality，Many details，(extremely detailed CG unity 8k wallpaper)

> LAOWANG,xzs, interior design, living room, reasonable layout, Chinese style, Chinese elements, Chinese furniture, Chinese furniture

![](img/25893e6a2017645fa07b581ea95a642a.png)

#### 赛博未来：

Lora:<Lora:赛博朋克室内设计_V1.0 (1):1>

Lora触发词：cyberpunk style

> 正面提示：<Lora:赛博朋克室内设计_V1.0 (1):1>，highest quality,ultra-high definition,masterpiece, 8k quality，Many details，(extremely detailed CG unity 8k wallpaper)

> LAOWANG,One bedroom, Reasonable layout，cyberpunk style, futuristic style, interior design, blue and purple neon lights, dim lighting, gorgeous, detailed,

![](img/1331fd52f0454c559a8aac8e3b7c280d.png)

#### 户型平面图：

Lora:<Lora:lwpm-v0.1P:1>

> 正面提示：<Lora:lwpm-v0.1P:1>, LAOWANG, Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)

> apartment floor plan rendering, interior design top view, white background, best details, complete furniture,

![](img/1cac6b6aaf7d9da4ff2aa1ced8b25cd9.png)

## 4. 毛坯户型

由于毛坯房内部没有任何家具，设计前需要先采用上述方法为毛坯户型生成初步模型。

![](img/adc222654649c026b28f5bf445ef751e.png)

第一步，利用 Controlnet 勾勒房间大致轮廓，控制模式选择“Depth 深度”。

![](img/4d0109e48da92175d623d45dbc88a712.png)

接着，生成一张房间初稿图。

![](img/d978ae5889b99a5633e008aa4d906b89.png)

随后，将这张图导入图生图的局部重绘工具，把无家具区域涂抹掉。

![](img/abde1288da64e95813d40716587700b8.png)

接着在提示词中加入你想要的家具，反复出图，直到得到理想效果。

![](img/fda9561a01a687587f2c9f8227a04453.png)

# 四、结语

本文就介绍到这里，希望能帮你创作出更多有趣好玩的 AI 作品。

对 AI 有兴趣的朋友，欢迎持续关注，也可以把这篇教程分享给身边想学 AI 技术的伙伴。

文中包含了我之前发布的全部文章，后续也会持续更新实用的 AI 实操内容。

我是XXX，以大白话方式分享可落地的 AI 内容，我们下期文章再见！

网盘链接：https://pan.baidu.com/s/1ykkDLluXc_E9cC7_tK7Gwg?pwd=wdz6

提取码：wdz6

室内设计关键词查询：[XXX的建筑设计关键词分类查询](https://ry5hwpuf7b.feishu.cn/sheets/EMsjsHPNahgSIhtmLnEcAj5dnld?from=from_copylink)

XXXAI账号简介：https://ry5hwpuf7b.feishu.cn/wiki/space/7283841978071072772?ccm_open_type=lark_wiki_spaceLink
