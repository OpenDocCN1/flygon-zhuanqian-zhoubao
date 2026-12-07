# ﻿# AI幻术全攻略：3步制作百万级爆款隐藏画面

大家好，我是XXX。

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

除了坤坤，任何有趣的照片都能当作素材。以姚明表情包为例，这类五官特征鲜明的图片，无需额外制作蒙版图，直接将原图上传到ControlNet，并适当提高控制权重，生成的画面轮廓就会非常清晰锐利。

把AI幻术与当下热点或网络热梗结合，视频更容易获得高流量。

三、AI幻术视频怎么做

制作AI幻术视频，本质上与出单张图片无异——视频本身就是大量图片的连续播放。不同之处在于，我们需要批量输出大量画面。整个流程可拆分为三个阶段：批量抠图、批量出图、视频合成。

1. 批量化抠图

首先需要把视频拆分成无数张照片，再为这些照片生成对应的蒙版图，具体分三步。

01. 安装插件

这款插件能直接将视频拆成逐帧图片，并同时生成对应的蒙版图，安装非常简单：

① 点开“拓展”；
② 选择“从网址安装”；
③ 在第一行粘贴网址：https://github.com/ClockZinc/sd-webui-IS-NET-pro.git；
④ 点击安装。

将网盘“IS-Net”文件夹中的模型放入以下位置：sd文件夹\extensions\sd-webui-IS-NET-pro\saved_models\IS-Net。完成后，插件即可正常使用。

02. 将视频转换成照片

重启Stable Diffusion，状态栏会出现新安装的插件isnet_pro。进入其页面，把视频文件拖入上传方框。开启“输出帧率控制”，将帧率设为10（帧率越高，输出的图片越多；为节省时间，建议设为10，即每秒提取十张画面）。新建一个文件夹用于存放生成的照片，将文件夹地址复制到“图片输入地址”，注意文件夹名称不要含中文。最后点击“gene_frame”生成。

获取路径的方式：鼠标右键点击文件夹，选择“复制文件地址”。粘贴时记得删除前后的双引号，否则会报错。

处理完成后，打开文件夹即可看到所有截取的图片。

03. 生成照片对应的蒙版

打开“ISNETpro2”页面。把前面存放照片的文件夹地址复制到“图片输入地址”。再新建一个文件夹用于保存蒙版图，将地址复制到“图片输出地址”，同样注意文件名不要有中文。最后点击“仅生成蒙版”。

处理完成后，你会得到黑白蒙版图。至此，全部图片的预处理工作就结束了。

2. 批量化出图

出图环节与单张制作逻辑相同，大模型、提示词和参数都保持一致，区别仅在于ControlNet中需选择“批量处理”。

01. 打开ControlNet，保持原有设置不动，点击“批量处理”。
02. 把黑白蒙版图片所在文件夹的完整路径复制并粘贴到“输入路径”。
03. 点击生成。

建议先用单张蒙版图做一次测试，确认参数设置没有问题后，再开始批量出图。出图所需时间取决于照片数量、分辨率设置和迭代步数，耐心等待图片生成完成即可。

3. 拼接成视频

全部画面生成完毕后，即可进行视频合成。

打开文件夹，找到刚生成好的照片，将其复制到一个新建文件夹中。注意新建文件夹不要有中文字符。

接着打开isnet-pro插件，将图片序列拼接成视频。将帧率设定为10，把刚才新建文件夹的地址复制到“输入地址”，再复制一个存放视频的文件夹地址，最后点击生成。

最后在剪映中添加你喜欢的背景音乐，成片就大功告成了。你可以回顾一下最终的成片效果。

四、结语

以上就是本篇的全部内容，希望能帮你创作出更多趣味盎然的AI幻术作品。对AI创作感兴趣的朋友，欢迎关注我的👸号“吴东子AI”，也可以把这篇教程分享给身边想学习的朋友。👸号里收录了我过往所有文章，并会持续更新实用的AI干货。

我是XXX，一直用大爷大妈也能听懂的方式，分享可落地实操的技术干货，我们下期再见！

网盘链接：https://pan.baidu.com/s/19Xnof-BSA-FubkMc_0XNhA?pwd=wdz6
提取码：wdz6