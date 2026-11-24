# SD 艺术字变现实操：轻松赚个几百块

各位好，我是元峰。持有六枚「AI 之心」徽章，作为 AI 超级个体的实践者，我一直在钻研各类 AI 工具，目前也在「AI 之心」写作营里打卡学习。

本次想和大家聊聊，我最近是怎么借助 SD 制作艺术字，顺手小赚几百块的。

![](img/34c2932063ed92561d7dc7c7955863f1.png)

艺术二维码刷屏之后，紧跟着是赛博朋克机车风，最近又轮到光影文字走红了。其实制作门槛并不高，核心就是调用 Stable Diffusion 的 ControlNet 插件。

# 一、艺术字制作流程

## 一）搭建 SD 运行环境

### 本地部署方案

SD 的本地安装步骤网上教程很多，这里就不再展开。特别推荐 B 站秋叶大神的整合包，目前人气很高。不过要注意，本地运行对电脑硬件配置要求较高。

![](img/8fca9128ad5fc1be0844a3e60d7eea56.png)

https://www.bilibili.com/video/BV1iM4y1y7oA/?shar

### 云端部署方案（AutoDL）

我个人更习惯用 AutoDL 云服务器来跑 SD，开箱即用，不受本地硬件条件限制。具体搭建流程可以参考星球里小潘总整理的教程，步骤很细，零基础也能轻松上手：

- 对电脑配置要求低
- 操作简单，无需自行配置环境
- 可直接关联百度网盘和阿里云盘，文件无需下载到本地

![](img/9c38884434cbf5d3c0a8958bf8300422.png)

![](img/5019db266f744d92d16dcb09fcdda069.png)

按此方式部署好之后，ControlNet 插件已经内置，不需要再手动额外下载。

## 二）光影文字效果制作

- 基础大模型：diffusion_pytorch_model 或 beautifulRealistic_v60
- ControlNet 模型：本次用到的是 Brightness 模型，它不是官方自带的 ControlNet 模型，需要自行下载，文件放在之前分享的网盘里。
- 下载完成后，把模型丢进 autodl-tmp/models/controlnet/ 目录下。

![](img/b6e6a9795bbf351394d111e74ecb5d93.png)

百度网盘链接：https://pan.baidu.com/s/1puGMdHA1YLoin8poZNH28A 提取码：0vck

### SD 生成参数

![](img/c3a4e515011e1f399951389b8ea20b24.png)

![](img/5d1724ac142491b67422febd4246cf7d.png)

基础模型（ckpt）：diffusion_pytorch_model  
采样器：DPM++SDE Karras  
采样步数：推荐 25-30 步  
图像尺寸：按原图比例设置，横图可用 832×512，竖图可用 512×832  
批次数量：4（即每轮出图张数）

### 提示词库

我搜集了三组可用的提示词。

#### 提示词组 1

**正向提示词：**

A melancholic autumn scene in a vast flower field,a gentle breeze rustling through the dry grass,fallen leaves scattered among the flowers, a bittersweet atmosphere, a moment of quiet contemplation,1girl,long hair,white_skirt, high-waist_shorts, outfit ,roses,(dynamic angle:1.1),vivid,Soft and warm color palette, delicate brushwork, evocative use of light and shadow, wide shot,subtle details in the wilting flowers,high contrast,color contrast

中文对照：广阔花田里的忧郁秋景。微风拂过枯草，落叶铺散花丛，氛围苦乐交织。这是片安静沉思的时刻。画面里是一位长发女孩，身着白裙、高腰短裤，点缀玫瑰花。(动态角度：1.1)色彩生动柔和，笔触细腻，光影运用出色，采用大景别拍摄。凋谢花卉的细节微妙，高对比度与色彩对比交相辉映。

#### 提示词组 2

**正向提示词：**

High quality photography works, perspective, shooting on the overpass, fair skin, full body photos, cute (little girl robot), gorgeous colors, manipulator, short, pink big eyes (starry eyes), Pigtail with gradually light pink, sweet and happy style, dynamic ten foot running posture, (walking on the glass walkway), (artificial intelligence), warm background, soft (light effect), lipstick light pink, (eyes) camera close-up, Prism effect, white armor adorned with colored circles, (cartoon humanoid mechanical art style), deep red Lolita skirt style

中文释义：高品质摄影作品，透视构图，天桥取景，肤色白皙，全身照，可爱小型机器人女孩，色彩鲜艳，机械臂，身材娇小，粉色大眼睛（星空眼），渐变浅粉色马尾辫，甜美欢快风格，十指跑步姿势，（行走于玻璃栈道），（人工智能元素），温暖背景，柔和光效，浅粉口红，（特写）眼部相机，棱镜效果，白色盔甲点缀彩色圆圈，（卡通拟人机械美术风格），深红色洛丽塔裙风格。

#### 提示词组 3（我最常用）

**正向提示词：**

masterpiece,best quality,highres,street,light,at night

这里的核心思路是更换街景（street）等场景关键词，比如可替换为女孩、沙滩、大海等，其余部分保持不变。

**反向提示词：**

(((nsfw))),EasyNegative,badhandv4,ng_deepnegative_v1_75t,(worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy,DeepNegative, skin spots, acnes, skin blemishes,(fat:1.2),facing away, looking away,tilted head, lowres,bad anatomy,bad hands, missing fingers,extra digit, fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing arms,missing legs,extra digit, extra arms, extra leg, extra foot,teethcroppe,signature, watermark, username,blurry,cropped,jpeg artifacts,text,error,Lower body exposure

### ControlNet 参数设置

1）先用 PS 或可画等工具，制作好黑底白字的底图。

![](img/809994593ed6f992a9847a2ea3021e42.png)

2）参数设置如下

![](img/e1fab76e18245ca7d06ef91c9c4e1281.png)

启用：打勾  
像素完美模型：打勾  
允许预览：打勾  
预处理器：none（无需选择）  
模型文件：control_v1p_sd15_brightness.safetensors（即之前从网盘下载的文件）

接下来要重点调整的是两个参数：Control Weight 与 Ending Control Step。

Control Weight：推荐区间 0.4-0.65。我反复试过后发现，数值越大，图案越清晰，但文字与背景的融合度会下降。大家可以多次尝试，文字比较复杂时可适当调高，简单图案则调低。

Ending Control Step：建议设为 0.6-0.75。它决定 ControlNet 在哪一步停止介入。数值越大，留给模型融合的时间越少，文字融合效果越差；数值越小，模型介入过早可能破坏既有结构，导致文字辨认困难。具体数值需根据图案复杂程度自行摸索。

### 图片高清化

选中心仪图片，点击“高清化”按钮。

![](img/0d95e6d24be72b3031adaf1217ec9d08.png)

缩放倍数：可选 2 倍、4 倍或其他倍数，自行设定。  
上放模型：R-ESRGAN 4X+

![](img/46352570f969f9b75b352e2a91eb78ed.png)

处理完成后，下载右侧的高清大图即可。

![](img/1543f1c41d8642d7c32bf8fdfa7f5478.png)

牛逼

![](img/c8def731e8addf3c53d1a0342ae22baf.png)

元峰

![](img/cbe5062bd9497af1a07b33d7c31eaba9.png)

gptfeng

## 三）海报艺术字制作

![](img/b0a1eb3e3683077969783d656744254e.png)

![](img/f5c5ec506ff0dff71d9e5f5e44b2ee04.png)

### SD 参数设置

基础模型：revAnimated_v122.safetensors

正面提示词：

Highest quality, masterpiece  
Buddha , towering statues, temple, graphic tablet, incense burner,  
这部分需要根据实际场景与主题自行替换。

反面提示词：

EasyNegative,bad quality

![](img/5b8e0b4d2fb6432a87e4f18d66de688b.png)

### ControlNet 参数设置

首先用 PS 或可画等工具，制作好白底黑字的底图（这与光影文字的黑底白字相反）。

![](img/2a6be078fe800eae7dbb13d7065ee68b.png)

启用：勾选  
完美像素模型：勾选  
允许预览：勾选  
预处理器：invert (from white bg & black line)  
模型：control_v11f1p_sd15_depth fp16(4b72d323]  
Control Weight：1（具体数值可按图片情况调整）  
Ending Control Step：1（具体数值可按图片情况调整）

### SD 艺术字与 Midjourney 背景结合

先说说“AI 佛祖”这个梗，这届打工人我真是服了。最近小红书冒出一种新型 AI 账号，受众非常明确：就是那些不想上班的打工人。

这类账号的核心玩法是“吐槽文案 + 搞怪图片”，图片通常用 Midjourney 生成，提示词网上随处可见，之后我会分享。

与早前小红书爆火的“打工人”表情包账号类似。我观察了一圈，这类账号表现最好的一条能拿到几千个赞，而目前入局的人还很少。我想把这种风格和海报艺术字结合起来。

不过变现路径较为单一，目前只看到通过小红书笔记带货和售卖课程。这属于一个非常小众的细分方向。

![](img/34948499b15661f4b74fd94ede4de65a.png)

不过刚才用 SD 生成的图片稍显单调，缺少佛祖相关元素。

### 用 Midjourney 生成搞怪佛祖

/imagine prompt: buddha FACE,light GRAY,behind the table and work overtime,black eyevery tired kbhit, napping on the chair wood**en fish,The computer shines light on the face, full body futuristic office, Burning incense, by warm candlelightv --ar 512:688 --v 5.2 --q 2

![](img/04029d9a24789a2ab567a3fbc0ef3f01.png)

围绕“上班还是上香”的主题，挑选第 4 张图，最符合氛围。

图中左侧是办公电脑，佛祖却在椅子上“摸鱼”睡着了；右侧是上香场景。

上香部分只露出了一部分，可以用 Midjourney 的“平移”功能向右延伸，让画面更完整。

![](img/dbf72a507f82888f48473f2a5748ef13.png)

### 用 PS 进行图片融合

1) 保留 Midjourney 生成图的主题，去除背景。

![](img/22e4c531f682040362b53360be68fa50.png)

2) 抠出被遮挡的文字“香”，将该图层置于最顶层。

![](img/7059feabecbbc41e6df017d9d9de0947.png)

3) 替换佛祖形象，因为原图不够像如来佛，所以换成更像如来佛的素材。

![](img/5425c0f6b52a22b3a660ff126c956d7e.png)

4) 最后，融合不自然的地方，可以用“生成式填充”功能修补一下。

![](img/e7d52b108cae9495d22d66faac0dad7d.png)

## 四）视频制作

除了生成静态图片，也可以把画好的图制作成短视频。

以最近刀郎的新歌《罗刹海市》为例，它就像当年的《2002年的第一场雪》一样，一夜之间火遍大街小巷。有趣的是，这首歌里充满了讽刺与隐喻。

![](img/f1ae8febcb305fcd2283fce5c0be50b8.png)

下面三句歌词里出现的“马户”、“又鸟”等词，很适合结合光影文字和海报文字来做图。“罗刹国”紧扣歌曲主题，“马户”指驴，“又鸟”指鸡。

> 罗刹国向东两万六千里  
> 那马户不知道他是一头驴，那又鸟它不知道她是一只鸡  
> 可是那从来煤蛋儿生来就黑，不管你咋样洗呀那也是个脏东西

![](img/fc25231c9f5bb17fde3c31c3d9c13aaf.png)

我用的视频软件是剪映，里面搜索“罗刹海市”，会出很多模板，挑一个合适的把自己的图片替换进去。注意画面要和歌词对应上。

![](img/e88ffe4f3e9ca2dc7994ef9d830bf187.png)

Show time！

![](img/7809c18e6cfc55e8b49a04b81187caa9.png)

[C0C306BF-B69C-4F1C-9295-338498E64122.MP4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AuB0bPjsyoRzmxxDGUMcbD1hnDf)

# 二、多平台发布获流量

## 一）公众号

![](img/ea28be848c5eec5d4fbf2c4f48b6359e.png)

## 二）小红书

![](img/340055a441032ed4cf7d463a5f42a547.png)

## 三）抖音

![](img/7485daf7156d07d2b2d3125a122d06c6.png)

## 四）知乎

![](img/201c871b4a17ab3ed8c8498fc069fc6d.png)

![](img/56622e19a4cb7e0b18e4498c483bbd44.png)

## 五）视频号

![](img/8fe58c3838ba7346beddf4703be4db2c.png)

我把这次光影文字主题的内容分发到了各个平台。虽然数据量不算大，但对比同账号以往表现，本次的流量都创下了新高。

核心打法归结为：精雕细琢作品、紧盯热点事件、坚持每日更新、多平台同步发布、大规模铺量。

# 三、我的变现路径

## 一）提供图片定制服务

![](img/8677a9ed6793b81e7e3be913c6476e81.png)

## 二）销售课程并招收学员

![](img/2a6e207282545b32f6bca3b085b303d3.png)

引流过程顺畅自然

![](img/94d22fbcd8d397b639ab55b82c72e6fa.png)

## 三）课程社群承接订单

![](img/7335a6ec2293fe713d9d7b2d24f96f6a.png)

# 四、总结与复盘

本文重点梳理了基于 Stable Diffusion 搭配 ControlNet 插件，完成光影文字制作的完整流程。内容涵盖从基础模型准备、提示词编写，到 ControlNet 参数调试的各个关键环节。重点讲解如何借助 ControlNet 导入预设的文字图层，使其与 Stable Diffusion 生成的画面实现高效融合。

文中还介绍了一套制作文字海报的特色方法：先使用 Stable Diffusion 生成艺术字，再由 Midjourney 产出背景图像，最后在 Photoshop 中进行合成。通过组合不同的 AI 工具，能够创作出更丰富多样的图像作品；这些图片也可以进一步制作成视频。

针对 AI 绘画新手，文章推荐了安装简单的 Stable Diffusion 教程，以及一套上手门槛低的云端部署方案，后者对电脑硬件配置要求不高。我还分享了让 AI 绘画作品获得更高曝光的有效渠道。

根据最近几天的咨询反馈，我整理了几条将这类创作变现的实用路径，包括提供定制服务、出售课程、学员接单等，希望能为创作者提供有价值的参考。

放眼近期热门项目，不论是宝宝彩超、AI 小和尚还是 SD 艺术字，底层逻辑都大同小异。关键在于尽早入局、坚持学习、不断迭代优化。

最后要特别感谢洋哥和小林发起的“AI 之心写作营”，尤其是小林对文章的梳理和建议，让这篇作品更加完善。

如果这篇内容对你有帮助，欢迎点个赞。据说点赞的人会有锦鲤好运相伴，流量也会大爆发。

![](img/f2c9d3b07aaf0e63670907e3a17b2f4f.png)