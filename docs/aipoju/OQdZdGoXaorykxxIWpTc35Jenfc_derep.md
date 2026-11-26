# AI幻术3步制作法：零基础也能出百万爆款短视频

各位朋友好，我是吴东子。

所谓AI幻术，本质上是利用AI绘图技术，把特定图案“藏匿”在一张表面平平无奇的照片之中，制造视觉上的“魔术”效果。这类内容自带新鲜感，在短视频平台迅速爆红，涌现出一大批播放量破百万、乃至千万的爆款作品。

把已经走红的梗、表情包用AI重新演绎一遍，这就是当下视频流量的密码所在。

我花了几天时间，把AI幻术的各种玩法都研究透彻，整理成一套完整的制作流程，包括图像抠取、稳定扩散基础配置、控制网参数设置三大步骤。只要按部就班地操作，你也能做出同样的AI幻术作品。

本文主要讲解四类玩法：
1. 风景幻术
2. 二次元幻术
3. 建筑幻术
4. 表情包幻术

文中需要的模型文件，已经打包放在文末网盘，无需大家再四处搜索。

希望这份指南能对你有帮助。

严禁抄袭搬运，侵权必究！

# 一、AI幻术究竟是什么

所谓AI幻术，本质上是将特定视觉元素“藏匿”在一张表面平平无奇的照片之中。

乍看之下一如常态，实则暗藏机关。拿下面这张图来说，放大观察，每个局部看起来都合理；可等画面缩小，一张熟悉的脸庞便浮现出来。

![](img/781e0e93cb58f0f0895c499087d0dff3.png)

还有下面这组城市街景：

![](img/d22d5723aa92495ca3cbf5b8157adb98.png)

![](img/4270a9f1ac8ccc71ffbcba38e6846db2.png)

风景照片里同样可以藏人：

![](img/a8d83f7ca2911fc89a1ecd32d568d0de.png)

![](img/b48da00cd0cd545c12c0ba557cc044ee.png)

不仅如此，二次元美女、小猫咪，甚至一栋房子，都能成为那个人隐身的载体：

![](img/07fa67fb0f7c310740da5c4ab6d414c6.png)

![](img/1a793372bb8bfdf55ad46500bdf1b45c.png)

![](img/5384a3d563b2aff9ef02849e49d2b2f1.png)

更有意思的是，把这些图片制作成视频后，隐藏的人物竟会直接起舞：

![](img/edd55f5498c5b919d1bd6ee7aea5e63f.png)

[8月24日.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/S0QKbj1I6orFu3xqmpicyM9FnIc)

这类有趣的图片和视频，发到抖音后能收获几十万点赞，在B站播放量更是能突破百万大关。

![](img/8919902f350f561eca7fa0dd7a9bd1f4.png)

![](img/312808c144e8dfac5c55524e5d019692.png)

而这些千变万化的图片与视频，借助AI绘画工具，仅需三步即可完成。接下来，我就带大家亲手实操一遍，制作出这些有趣的AI幻术作品。

# 二、三步搞定AI幻术图片

想要制作出隐藏人物的AI幻术图，整个流程可以拆成三步：

1. 图像抠取
2. 稳定扩散基础设置
3. 控制网参数配置

下面，就以一张城市夜景图为例，把具体步骤拆解给大家看。

![](img/1a212b271efd7c982f444787db387c52.png)

## 1. 制作遮罩图（图像抠取）

首先选定一张想要制作的图片，制作出黑白蒙版图，这个蒙版图后续在控制网设置里会用到。

![](img/75b072930180e77a8bff966fbd5d7a50.png)

![](img/d23e63c0d7c758501337eaba0ceae719.png)

抠图环节要用到稳定扩散的一个扩展插件，叫Segment Anything。

### Segment Anything扩展使用方法

这个扩展从安装到使用，一共分三步：

01. 安装扩展
02. 安装模型
03. 图像抠取

#### 01. 安装扩展

安装插件的过程非常简单，只需按下面步骤来：

①启动稳定扩散，点击“扩展”
②点击“可下载”
③点击“加载扩展列表”
④在搜索框里输入“segment”
⑤点击安装按钮

![](img/73c6b11180ed2289fc54e521a4e9f9f6.png)

#### 02. 安装模型

Segment Anything还需要配套模型，大家只需从网盘下载“sam”文件夹。

接着把文件夹里的模型文件放到指定目录：

> 存放位置：SD文件夹\extensions\sd-webui-segment-anything\models\sam

![](img/d7de4c6e60a339c37a6571ff843a5881.png)

安装完成后，重新打开扩展，点击“应用更改并重启”，扩展页面才会出现。

![](img/362b4f4bf1288d186a4ed9a45a3f76b6.png)

#### 03. 图像抠取

回到稳定扩散界面，点击“segment anything”打开插件页面：

![](img/15c11819a128c3fbd57e586d9ee6f112.png)

上传需要抠图的照片：

![](img/0361d85d0cbc2ce95870335303719255.png)

用**鼠标左键**点击，会产生黑色点，标记你想要保留的部分，可以围绕人物打一圈。

用**鼠标右键**点击，会产生红色点，标记你想要排除的部分。

![](img/8c5629617323978d00e004a0c0df0a31.png)

打点完成后，点击“预览分离结果”，即可生成蒙版图：

![](img/f394ff27ef80d92b71d40067fc3f18fb.png)

一次会抠出三组图片，挑一张抠得最完整的保存下来。

> 如果三张都不够完整，多打点几次，重新分离即可。

![](img/e261e022660dbccf1933e9f88680e071.png)

图片处理完成后，就可以用这个蒙版图去生成最终作品了。

## 2. 稳定扩散基础设置

稳定扩散基础设置包含三项：

01. 挑选基础模型
02. 编写提示词
03. 设定参数

### 01. 挑选基础模型

可以选择二次元模型，也可以选择写实模型。就像这张城市夜景图，使用的就是写实类大模型。

![](img/a929473d64f42c11a91661da0688bdc3.png)

如果没有这个模型，可以从网盘下载majicmix文件夹。

把文件夹里的大模型复制到SD目录，放入models下的Stable-diffusion文件夹。

> 存放位置：SD文件夹\models\Stable-diffusion

![](img/ffa8b5fc0955d62a3a55e8f82b4dee32.png)

### 02. 编写提示词

提示词需要多次尝试，通过不断出图积累，形成自己的词库。

下面是我跑了很多次后，发现出图比较稳定的城市夜景提示词，大家可以直接参照使用：

> 城市夜景提示词：
>
> The highest quality, masterpiece, high-definition image quality, rich details,
>
> City night view, Road,cars,architecture, streets, transportation, bustling city, lighting, plants,Water, Reflection,Sky, clouds,Colorful lights, headlights
>
> 最高的质量，杰作，高清画质，丰富的细节，
>
> 城市夜景、道路、汽车、建筑、街道、交通、繁华城市、灯光、植物、水、倒影、天空、云朵、五颜六色的灯光、车灯
>
> 通用反向提示词：
>
> EasyNegative, ng_deepnegative_v1_75t, badhandv4,(worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy,DeepNegative, skin spots, acnes, skin blemishes,(fat:1.2),facing away, looking away,tilted head, lowres,bad anatomy,bad hands, missing fingers,extra digit, fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing arms,missing legs,extra digit, extra arms, extra leg, extra foot,teethcroppe,signature, watermark, username,blurry,cropped,jpeg artifacts,text,error

### 03. 设定参数

根据图片比例调整宽度和高度即可。

![](img/6d1cf17af81a13b017a7fb7ad8a0819e.png)

## 3. 控制网参数配置

先把刚才保存的蒙版图拖入图像框中。

接着选用qrcode monster模型，如果没有，可以自行安装。

> 模型放在网盘，存放位置：sd文件夹\models\ControlNet

控制权重设为0.75~1.5，权重数值越大，人物轮廓越清晰。

![](img/18c504460e77cad0fc4175b8d4eb73cc.png)

最后点击生成按钮，你的第一张AI幻术图片就制作完成了。

![](img/649d4126a06a0dc7954127943a8cc142.png)

![](img/c126fb81ae3497485a6940292f8d4964.png)

![](img/59f8b95eeaf154e153aee9202f4e732d.png)

![](img/28dc69d7deb723a4d9f158b88608adf3.png)

![](img/f6e7e8677d7b70ada9f58f7c7e23a1a2.png)

![](img/189254d1dd76f4b0f9f98a0a4ef65070.png)

以上就是AI幻术图片的制作方法。

为了方便大家制作不同风格的AI幻术图片，我花了很多时间测试了市面上热门的类型，出了几百张图后，终于整理出几套好用且出图稳定的提示词，已经打包放在网盘里，大家可以直接抄作业。

## 4. 各类风格提示词参考

### 风景图

提示词：

> The highest quality, masterpiece, high-definition image quality, rich details,
>
> Mountains, blue sky,clouds, plants, trees,lake, beautiful scenery
>
> 最高的质量，杰作，高清的图像质量，丰富的细节，
>
> 山，蓝天，云，植物，树木，湖泊，美丽的风景

![](img/57215ddb4e7bd4f0fd7861c84e73c2ed.png)

![](img/d9447f7001e910aeebbdd9c59525817b.png)

![](img/fbb03dfcacfb9212a27f82931423d42d.png)

若想让人物轮廓更明显，可以生成人物轮廓为黑色的图片：

![](img/9e2e92858fdfb69979dc5314970d0df2.png)

![](img/0475b67e6deb8f9be93d7b728f658fe4.png)

![](img/24ed03bc24e2a2d951809589593eee58.png)

在控制网设置里，把预处理器选为invert，就能把黑白区域反转过来。

![](img/1d7a1d77a3b6024b7208b12f4e98b2a9.png)

### 二次元女孩

提示词：

> The highest quality, masterpiece, high-definition image quality, rich details,
>
> 1 girl, delicate facial features, big eyes, long hair,
>
> Dress, exquisite clothing,
>
> Upper body, with a garden in the background
>
> 最高的质量，杰作，高清的图像质量，丰富的细节，
>
> 1个女孩，精致的五官，大眼睛，长发，
>
> 连衣裙，精致的服装，
>
> 上半身，背景为花园

![](img/291a94b500a0dc7712a627631c688184.png)

![](img/40cae067c74bef12e568e296276fd9fe.png)

![](img/4bd32c692a32fe3d01e8a8a48cd361f2.png)

### 房子

提示词：

> The highest quality, masterpiece, high-definition image quality, rich details,
>
> 1house, yard, residence,outdoors
>
> 最高的质量，杰作，高清的图像质量，丰富的细节，
>
> 1房子、庭院、住宅、户外，

![](img/373e1cab756dfa4e25bfe348d0909284.png)

![](img/ad3f3029b165cb9c6d72fe46b1e402cc.png)

![](img/14773d9f7c9bcf177243134ed3358b59.png)

### 表情包

除了坤坤之外，还可以用其他有趣的图片，比如姚明的表情包：

![](img/a74e1f815869f21732dc535d832a2bb3.png)

![](img/bba031e4fc1646f2bbb3c4b9c489e0e4.png)

像姚明表情包这种需要五官轮廓的图片，不需要抠遮罩图。

直接把原图上传到控制网，并适当提高控制权重，生成的图片轮廓就会更清晰。

![](img/aa6e1f50118aa66b2ae6951c193773f4.png)

用AI幻术结合当下热点或流行梗，视频流量会更大。

# 三、AI幻术视频制作流程

制作AI幻术视频与制作图片原理相同，因为视频本质上是无数张图片组成的。区别在于，这次是从生成一张照片，变成批量生成大量照片。

操作步骤变为：

1. 批量图像抠取
2. 批量图片生成
3. 剪辑合成视频

最终效果如下：

![](img/9d3116b3b3a75aab37177ea3ebb84275.png)

[8月24日.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/SENYbRr34oj9FtxtgU1cA2yTnYf)

接下来看具体操作。

## 1. 批量图像抠取

首先需要将视频拆分成无数张照片，再为这些照片生成对应的遮罩图。分三步：

01. 安装扩展
02. 将视频转换成照片
03. 生成这些照片对应的遮罩图

### 01. 安装扩展

这个扩展能直接把视频拆分成大量照片，并生成对应遮罩图。

安装很简单：

①点开“扩展”
②选择“从网址安装”
③在第一行粘贴网址：https://github.com/ClockZinc/sd-webui-IS-NET-pro.git
④点击安装按钮

![](img/167abda1945bdb96702a409ac192d72a.png)

将网盘里《IS-Net》文件夹中的模型放到：

> 储存地址：sd文件夹\extensions\sd-webui-IS-NET-pro\saved_models\IS-Net

![](img/de824cecbb4fc3a24125b19241074d23.png)

这样扩展就安装好了。

### 02. 视频拆帧

①重启stable diffusion，状态栏即可看到新扩展——isnet_pro
②打开isnet_pro页面
③把视频拖进方框
④开启输出帧率控制，设置为10。帧率越高，生成图片越多；为节省时间，这里设为10帧，即每秒视频出十张图
⑤新建一个文件夹，把文件地址复制到“图片输入地址”，用于存放生成的照片（**注意文件夹名字不要有中文**）
⑥点击“gene_frame”生成

![](img/f3905b845a13e51fecef9582c2c1defb.png)

> 复制文件地址的方法如下：
> 鼠标右键点击文件夹，选择“复制文件地址”

![](img/8ee65cad8ac395b80cfc61fc742dea2f.png)

接着把文件地址粘贴进去。

> 注意，要删掉前后的双引号，否则会报错。

![](img/3d596cad909dfd4a417f4a72124306c5.png)

照片处理完成后，就能在文件夹里看到所有截取的图片。

![](img/72bbf31e55a145912189ca1eba433e11.png)

### 03.批量生成图像蒙版

① 启动“ISNETpro2”界面

② 将之前保存图片的文件夹路径，填入“图片输入地址”

③ 新建一个文件夹专门放蒙版，把路径贴到“图片输出地址”**请确保文件名不含中文**

④ 点击“仅生成蒙版”按钮

![](img/9b7f0a285df04dbf9a3baabecc914b0a.png)

这时候处理完的图片就是这样的黑白蒙版

![](img/64827512a8237568b71bd33ff9a0dddd.png)

到这里全部图片就处理好啦，接下来就是生成图片

## 2.批量生成图片

这部分跟单张出图没区别，大模型、提示词和参数设置都保持不变

唯一的差别在于，要在ControlNet里选“批量处理”

01.打开ControlNet，参数不动，点击“批量处理”

02.把黑白蒙版图片的完整路径，粘贴到“输入路径”

03.点击“生成”按钮

> 建议先用单张蒙版做个测试，确认参数没问题后再进行批量出图

![](img/8f7aef0b8582aed8a580db0d1c6e3a55.png)

生成所需时间取决于照片数量、分辨率以及迭代步数，请耐心等待图片完成

## 3.将图片拼成视频

所有图片出图完成后，就能开始剪辑视频了

打开文件夹图标“📂”，把刚生成的照片找出来，放进新建的文件夹里

> 新建文件夹时，不要使用中文字符

![](img/30d75c0e2affd37319904367f2646b08.png)

接着打开 isnet-pro 插件，将图片拼接为视频

帧率设为 10

把新建文件夹的路径填入“输入地址”

再复制一个用来保存视频的文件夹路径

最后点击生成

![](img/b65a0768dd8d248a9c515a12f9aabfb1.png)

最后在剪映里加上自己喜欢的背景音乐，就能欣赏最终作品了

![](img/e3de54dfba2c3bfc3dee6b6c13cd4f39.png)

# 四、结束语

这就是本期内容的全部了，希望能帮你创作出更多有趣的AI幻术图片

对AI感兴趣的朋友，欢迎关注我的公众号：吴东子AI，也可以把这篇教程分享给身边想学AI技术的小伙伴

公众号里收录了我之前的所有文章，后面也会持续分享实用的AI操作干货

我是吴东子，用大爷大妈都听得懂的方式，讲落地可执行的AI教程，下期文章再见！

网盘链接：https://pan.baidu.com/s/19Xnof-BSA-FubkMc_0XNhA?pwd=wdz6

提取码：wdz6

吴东子AI账号简介：https://ry5hwpuf7b.feishu.cn/wiki/space/7283841978071072772?ccm_open_type=lark_wiki_spaceLink