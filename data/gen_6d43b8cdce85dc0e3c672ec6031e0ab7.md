# AI幻术全攻略：3步制作百万级爆款隐藏画面

大家好，我是吴东子。

你可能在短视频平台刷到过这种内容：表面上是一张再普通不过的城市夜景或风景图，但当你把图片缩小，或者把它做成视频，一个熟悉的人物竟然从画面里“跳”出来，甚至直接起舞。这就是所谓的AI幻术——用人工智能技术，把特定元素隐藏进看似正常的图片里。

这类作品凭借“新奇有趣”的特质，在短视频平台迅速走红，不少视频播放量突破百万甚至千万。把曾经走红的网络梗、表情包用AI重新演绎一遍，正成为当下获取流量的捷径。

我花了几天时间，把AI幻术的各种玩法都研究透彻，梳理出一套可直接复用的制作流程。不管你想做风景、二次元、建筑还是表情包风格的幻术图，跟着这篇指南一步步操作，都能复制出同款效果。文末我也把所需的模型文件全部打包好，放在了网盘里，省得你再到处搜寻。

下面直接进入实操。

## 一、什么是AI幻术？

AI幻术的核心，是把你想呈现的元素“藏”进一张表面完全正常的图片里。

近距离看，画面的每个细节都很自然；但当你把图片缩小，或者把它做成动态视频，隐藏的主体就会浮现出来。比如，一张城市夜景图缩小后，竟能看清一位知名男子；同理，风景画、二次元美女、可爱猫咪、甚至一栋房子，都可以承载这个隐藏身份。

更有意思的是，等这些图片变成视频，隐藏的人物还能直接起舞。不少博主在抖音上发布这类作品，轻松收获几十万点赞；在B站，播放量也能达到上百万级别。

接下来，我就用一张城市夜景图为例，带你完成一张AI幻术图的全过程。

## 二、三步走，快速生成AI幻术图片

制作AI幻术图，只需三步：抠图、SD基础设置、Controlnet设置。

### 1. 抠图

首先，选定你想制作的原图，抠出一张黑白蒙版图，这张蒙版图在后面Controlnet环节会用到。

抠图用到的是SD的“segment anything”插件。安装和使用分三步：

第一步，安装插件。打开SD，点击“扩展”，选择“可下载”，点击“加载扩展列表”，在搜索框输入“segment”，然后点击安装。

第二步，安装模型。Segment anything还需要配套模型。你只需要下载文末网盘里的“sam”文件夹，把里面的模型文件放入：SD文件夹\extensions\sd-webui-segment-anything\models\sam。装好后，回到扩展页面，点击“应用更改并重启”，插件界面才会出现。

第三步，开始抠图。回到SD，打开“segment anything”插件页面，上传待处理的照片。用鼠标左键点击你想要保留的部分（可以围绕人物打一圈），用鼠标右键点击不想要的部分。点完之后，点击“预览分离结果”生成蒙版图。系统会一次给出三组图，挑一张抠得最完整的保存；如果都不理想，就多打点几个点，重新分离。

到此，蒙版图就准备好了。

### 2. SD基础设置

SD基础设置包含三项：选大模型、写关键词、设置参数。

第一，选大模型。可以选写实风格，也可以选二次元风格。上面那张城市夜景图，用的就是写实大模型。如果你没有，可以从文末网盘下载“majicmix”文件夹，把大模型复制到：SD文件夹\models\Stable-diffusion。

第二，写关键词。关键词需要多试多积累，形成自己的词库。下面是我经过多次出图后，比较稳定的城市夜景正向词，你可以直接复制：

The highest quality, masterpiece, high-definition image quality, rich details, City night view, Road, cars, architecture, streets, transportation, bustling city, lighting, plants, Water, Reflection, Sky, clouds, Colorful lights, headlights

配套的通用负面词：

EasyNegative, ng_deepnegative_v1_75t, badhandv4, (worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy, DeepNegative, skin spots, acnes, skin blemishes, (fat:1.2), facing away, looking away, tilted head, lowres, bad anatomy, bad hands, missing fingers, extra digit, fewer digits, bad feet, poorly drawn hands, poorly drawn face, mutation, deformed, extra fingers, extra limbs, extra arms, extra legs, malformed limbs, fused fingers, too many fingers, long neck, cross-eyed, mutated hands, polar lowres, bad body, bad proportions, gross proportions, missing arms, missing legs, extra digit, extra arms, extra leg, extra foot, teethcropped, signature, watermark, username, blurry, cropped, jpeg artifacts, text, error

第三，设置参数。根据你原图的长宽比，调整生成图片的宽度和高度即可。

### 3. Controlnet设置

把刚才保存好的黑白蒙版图，拖入Controlnet的图像区域。

接着，选择“qrcode monster”模型（没有的话自行安装，模型也在文末网盘里，路径：sd文件夹\models\ControlNet）。

控制权重建议设在0.75到1.5之间，权重越大，隐藏人物的轮廓会越清晰。

最后点击“生成”，你的第一张AI幻术图就完成了。

## 三、不同风格的关键词合集

为了让你能制作更多种风格的幻术图，我最近花了大量时间，把市面上比较热门的类型都实测了一遍，出了几百张图后，整理出几套好用且出图稳定的关键词，全部打包在网盘里，直接复制即可。

这里列几组供参考：

**风景图**
正向词：The highest quality, masterpiece, high-definition image quality, rich details, Mountains, blue sky, clouds, plants, trees, lake, beautiful scenery
中文：最高质量、杰作、高清画质、丰富细节、山、蓝天、云、植物、树木、湖泊、美丽风景

如果想让隐藏人物的轮廓更明显，可以生成黑色轮廓的图片。方法是：在Controlnet设置里，把预处理器改为“invert”，这样黑白区域就会互换。

**二次元女孩**
正向词：The highest quality, masterpiece, high-definition image quality, rich details, 1 girl, delicate facial features, big eyes, long hair, Dress, exquisite clothing, Upper body, with a garden in the background
中文：1个女孩、精致五官、大眼睛、长发、连衣裙、精致服装、上半身、背景为花园

**房子/建筑**
正向词：The highest quality, masterpiece, high-definition image quality, rich details, 1house, yard, residence, outdoors
中文：1栋房子、庭院、住宅、户外

## 结语

以上就是AI幻术图片的完整制作方法。文中用到的所有模型文件，我都已经整理好，放在文末的网盘链接里，你不需要再自己到处找。

花了不少时间整理这份教程，希望对你有帮助。本教程仅供学习交流，严禁抄袭搬运。