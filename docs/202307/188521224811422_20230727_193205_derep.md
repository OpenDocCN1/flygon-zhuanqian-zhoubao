# ﻿# 用SD玩转发光字：副业轻松小赚几百元

大家好，我是XXX，手里握着六枚“AI之心”徽章，一直在钻研各类AI工具，践行AI超级个体路径，目前正在“AI之心”社群的写作训练营里打卡学习。本期给大家拆解一个真实案例：如何靠Stable Diffusion做艺术发光字，在副业中多赚几百元。

文章按以下思路展开：
环境搭建、发光字制作、海报字设计、SD+Midjourney+PS组合出图、多平台引流、变现路径。

完整版已同步至飞书文档，需要的朋友可以前往查阅。

AmTlbexSyoMwRTx0MR6ckUYKntg.jpg

---

你好，我是XXX，六颗“AI之心”持有者，AI超级个体践行者，热爱钻研AI工具，正在“AI之心写作营”中学习。今天来聊聊我用SD艺术字小赚几百块的实战经历。

**一、搭建好SD运行环境**

本地安装的教程网上已经很多，这里不再重复。推荐大家用B站秋叶大神的整合包，很受欢迎，不过对电脑配置要求比较高。

CGcibuV6XoFpIRxMrTCcbV2znab.png

秋叶大神B站教程：https://www.bilibili.com/video/BV1iM4y1y7oA/?share_source=copy_web&vd_source=6c09aa7f53b69992e1cd572bbd2dbf94

我自己更习惯用AutoDL云服务器跑SD，开机就能用，不受本地硬件限制。操作可以参考星球里小潘总的教程，很详细，小白也能上手。

云端的好处：
- 对电脑配置没要求
- 操作简单，不用自己配环境
- 能直接挂百度网盘和阿里云盘，文件不用下到本地

YKYNbIxoGo3qqMx00g6cX1sEnbc.png
QVUabMUhfo3EsyxbsXQcH2DGnYb.png

照这个流程走完，ControlNet插件已经自带了，不用另外下载。

**二、光影艺术字怎么做**

首先准备基础模型：diffusion_pytorch_model 或 beautifulRealistic_v60。

ControlNet要用Brightness模型，这个不是官方自带的，需要自己下载，扔进autodl-tmp/models/controlnet/文件夹。网盘资料我已经分享过了。

Vt7nbHJXqoa6PtxRPo6coFBsnOb.png

百度网盘：https://pan.baidu.com/s/1puGMdHA1YLoin8poZNH28A 提取码：0vck

然后设置SD参数：

CWEZbcrPvor5UDxZQAFc43yEnUc.png
T1SJb03pZouTNbxDt7hcjwW4nxf.png

模型(ckpt)：diffusion_pytorch_model
采样器：DPM++SDE Karras
步数：25-30
尺寸：横图832:512，竖图512:832
批次：Batch count 4，每次出4张

接着准备提示词。我收集了三组正向提示词，适合不同场景。

**第一组正向提示词：**

A melancholic autumn scene in a vast flower field,a gentle breeze rustling through the dry grass,fallen leaves scattered among the flowers, a bittersweet atmosphere, a moment of quiet contemplation,1girl,long hair,white_skirt, high-waist_shorts, outfit ,roses,(dynamic angle:1.1),vivid,Soft and warm color palette, delicate brushwork, evocative use of light and shadow, wide shot,subtle details in the wilting flowers,high contrast,color contrast

中文意思是：广阔花田里的忧郁秋景，微风拂过干草，落叶散落花丛，弥漫着苦乐交织的氛围，是一个安静沉思的时刻。画面中有一个女孩，长发、白裙、高腰短裤并饰以玫瑰花。（动态角度:1.1）色彩生动柔和温暖，精致笔触呈现光影效果，广角镜头呈现，凋零花朵中的细微细节与高对比度、色彩对比相得益彰。

**第二组正向提示词：**

High quality photography works, perspective, shooting on the overpass, fair skin, full body photos, cute (little girl robot), gorgeous colors, manipulator, short, pink big eyes (starry eyes), Pigtail with gradually light pink, sweet and happy style, dynamic ten foot running posture, (walking on the glass walkway), (artificial intelligence), warm background, soft (light effect), lipstick light pink, (eyes) camera close-up, Prism effect, white armor adorned with colored circles, (cartoon humanoid mechanical art style), deep red Lolita skirt style

中文意思是：高品质摄影作品，透视，天桥拍摄，白皙皮肤，全身照，可爱小女孩机器人，艳丽色彩，机械手，矮个，粉色大眼睛（星光眼），逐渐浅粉色辫子，甜美快乐风格，动感十足跑步姿势，（走在玻璃栈道上），（人工智能），温暖背景，柔和光效，浅粉色口红，（眼睛）特写，棱镜效果，白色盔甲饰彩色圆圈，（卡通人形机械艺术风格），深红色洛丽塔裙风格。

**第三组正向提示词（我最常用这一组）：**

masterpiece,best quality,highres,street,light,at night

思路是把street关键词换成女孩、沙滩、大海等等，其他不动。

**反向提示词：**

((((nsfw)))),EasyNegative,badhandv4,ng_deepnegative_v1_75t,(worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy,DeepNegative, skin spots, acnes, skin blemishes,(fat:1.2),facing away, looking away,tilted head, lowres,bad anatomy,bad hands, missing fingers,extra digit, fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing arms,missing legs,extra digit, extra arms, extra leg, extra foot,teethcroppe,signature, watermark, username,blurry,cropped,jpeg artifacts,text,error,Lower body exposure

**三、ControlNet参数怎么调**

第一步，先在PS或可画里做好黑底白字的垫图。

WY0ib7ZauoGLaAx2ShYcEYOAnjf.png

第二步，参数设置如下：

ENvkbnlZZoBX92xTyaxcbFsUnhb.png

启用、完美像素模型、允许预览这三个勾都要打上。
预处理选none。
模型选control_v1p_sd15_brightness.safetensors，就是刚才从网盘下载的那个。

最关键的两个参数：
- Control Weight：建议0.4-0.65。数值大，文字更明显，但跟背景融合就差。文字复杂可以调高，简单图案调低，多试几次。
- Ending Control Step：建议0.6-0.75。控制ControlNet什么时候停止工作。数值大，模型融合时间短，文字融合度差；数值小，介入太早会破坏结构，看不清文字。要根据图案复杂程度反复调。

最后做高清化：选中图片，点高清化。

EophbvlVPoED9CxM1xQczC39n3o.png

缩放2倍或4倍，放大模型用R-ESRGAN 4X+。

PmqYbu3rvooNxExsSjecILOpnNe.png

下载右边的高清大图就行。

Lc9Db7UmMoUNbcxG64KccLtan1b.png

**四、海报文字制作**

MaSZb95WVojNE1xNVEwcLIcxn9f.png
OjRBbB1e4ohwEcxaIwCcPoo0nDc.png

SD参数：
大模型：revAnimated_v122.safetensors
正向：Highest quality, masterpiece, Buddha, towering statues, temple, graphic tablet, incense burner...（按主题替换中间部分）
反向：EasyNegative,bad quality

YZQkb14sqoGzPYxHgSbcb8zfnWh.png

ControlNet设置：
先做白底黑字的垫图（跟光影图正好相反）。

PJSPbhmqWorN5PxpZjQcKtyMnBd.png

勾选启用、完美像素模型、允许预览。
预处理：invert (from white bg & black line)
模型：control_v11f1p_sd15_depth fp16(4b72d323]
Control Weight：1，可调
Ending Control Step：1，可调

**五、SD+Midjourney+PS个性化合成**

AI佛祖这个方向我研究得够多了。最近📕冒出一种AI账号，目标人群很简单：就是不想上班的打工人。

这种账号靠的就是吐槽性的文案+搞怪的图片，图片一般都是用 Midjourney 做出来的，咒语网上一堆，后面我会帖出来。

和之前📕爆火的不想上班、不想打工的表情包账号差不多。看了一圈，这类账号数据最好的一条几千赞，目前做的人还很少。就想和这种海报字做一个结合。

不过变现手段比较单一，目前就看到用📕笔记带货、卖课程的。

算是一个非常小众的方向。

WQgebpHkHoGRBDxJ7mAck9Hqn1b.jpg

但刚刚我们用 SD 生成的图片略显单调，还缺少一些佛祖的元素。

Midjourney 搞怪佛祖

/imagine prompt: buddha FACE,light GRAY,behind the table and work overtime,black eyevery tired kbhit, napping on the chair wooden fish,The computer shines light on the face, full body futuristic office, Burning incense, by warm candlelightv --ar 512:688 --v 5.2 --q 2

Ze28bIKfCoCTkBxNR8Wc0QyNnZh.png

结合图片主题，“上班 OR 上香”，选择第 4 张，更符合氛围。

左边是工作的电脑，而佛祖却在“摸鱼”睡觉，右边是上香。

图中的上香部分只出来一部分，再用 Mj 的“平移”功能，向右边延伸一下，使画面变得完整。

TizVbHc6CoBnDux4FryceapSnhe.png

用 PS 融合

1) 对 Mj 生成的图片保留主题，扣除背景

PPwVbuptTo7jcHxVNWOcFGEznDc.png

2) 抠图，拿出被覆盖的文字部分“香”，图层放置到最上面

YIAcbeEAConR5mxMK5bczJYsnnh.png

3) 换佛祖形象，因为这个图中佛祖不太符合，所以换一个更像如来佛祖的那种。

SJzsbgNbjoBLADxROrVc5JGvnbd.png

4) 最后，觉得融合不到位的地方，用“创成式填充”功能修修补补即可。

ExzEb96UAopOKxxCp4qcHdiPnDc.gif

**六、制作视频**

除了绘制图片，我们也可以将画好的图片制作为视频。

例如最近刀郎的新歌《罗刹海市》又跟当时的《2002年的第一场雪》一样，一夜间火遍大江南北。有意思的是，这首歌充满了讽刺和暗喻。

e9db52348dd081450fd52de5dfe3a6a.jpg

下面的 3 句歌词里面有一些词 “马户”，“又鸟” 就很容易结合前面的光影文字和海报文字做图。“罗刹国” 紧扣歌名主题，“马户”即驴，“又鸟”即鸡。

罗刹国向东两万六千里

那马户不知道他是一头驴，那又鸟它不知道她是一只鸡

可是那从来煤蛋儿生来就黑，不管你咋样洗呀那也是个脏东西

罗刹国成品合集.png

视频软件我选择的是剪映，里面搜“罗刹海市”，一堆的模板，选一个合适的把自己的图替换进去。注意，最好画面和歌词匹配对应起来。

d975abcbdd603fc7a08b54df3cb3a0c.jpg

Show time！

C0C306BF-B69C-4F1C-9295-338498E64122.MP4

**七、铺内容获取流量**

一）👸号

UdFjbIsj2ogGyZxRzAJcGTPNnRe.png

二）📕

IF9qbprVzoi98Zx0zvhclBbgnSd.jpg

三）抖音

FRphbHvH3oNznbxAQS2cXXOenhc.jpg

四）知乎

PpLobbskOozfvjxQqT1cDfBGnGx.png
Z7TMbMN42oaXRGxl4n3cKOMMnTg.png

五）视频号

image.png

通过本次光影文字这个主题文章，在各个平台进行分享。获得了一些流量，虽然数据量不大，但是对比同账号，这次的流量都是刷新新高的。

核心就是：美化作品，追热点，日更，多平台分发，广撒网。

**八、我如何进行变现**

一）定制图片

image.png

二）卖课收徒弟

ONuXbcA2Lo2gHwx0qq1cR2fwnbc.jpg

非常丝滑的引流

9a362c9ae7c7058647a20329f485f7e.jpg

三）课程群接单

Z0X0b2KeToVTcQxIFJvc2cUHnY3.jpg

**九、总结**

在本文中，我详细地探讨了如何利用 Stable Diffusion 技术和 ControlNet 插件制作光影文字的全面步骤，包括准备基础模型、设置提示词、配置 ControlNet 参数等重要环节。文章的核心在于阐述如何通过 ControlNet 引入预设的文字图层，并与 Stable Diffusion 生成的图像进行高效融合。

此外，我还分享了如何创作文字海报的一种独特方法。先通过 SD 技术生成艺术字，借助 Midjourney 生成背景图像，再使用 PS 进行融合。利用这种独特的方法结合不同 AI 工具，我们可以创作出更为丰富多元化的图像作品。也可以将图片制作为视频。

对于 AI 创作新手，我们推荐了一款易于安装的 Stable Diffusion 教程以及一个简洁易操作的云端部署方案，后者对硬件配置的要求相对较低。此外我也还分享了我通过这些 AI 绘画作品获得更大流量的有效渠道。

结合最近几天的咨询情况，列举出了如何将此类创作转化为收益的有效途径，包括提供定制服务、销售相关课程、学员接单等多种方法，这些都应该能为创作者提供宝贵的参考价值。

其实最近的项目，无论宝宝彩超，AI 小和尚，SD 艺术字，其实万变不离其宗，关键就是先入局，持续学习，再优化。

最后，非常感谢龙哥和小林组局 “AI 之心写作营”，特别是小林对我文章的梳理及提供建议思路，才会让整体作品更完善。

如果此文你对有帮助，欢迎点个赞，听说点赞的人都会有好运锦鲤附身，流量大爆发哦。

23.png