# AI动漫真人化全攻略：3步打造爆款，音乐推广号轻松变现

大家好，我是吴东子。

从童年到现在，我们接触过的动漫作品和游戏数不胜数。其中的人物大多是二次元形象，你是否好奇过，如果他们出现在现实世界，长什么模样？

如今，借助AI绘画技术，我们可以把这些二次元角色还原成真实的人像。

不仅限于动漫人物和游戏英雄，古代画像、经典的QQ头像等，同样能转化成现实样貌。

无论是出于好奇，还是用于文创科普、教育辅助，这项技术都能派上用场。

把这些图片制成视频发布到网络平台，不仅能收获点赞和粉丝，还能作为音乐推广号进行变现。

下面我将详细拆解动漫转真人的制作流程，跟着步骤操作，你也能做出同样的效果。

文末附带网盘链接，里面已打包好所需模型文件，无需另行搜集。

整理过程耗费不少时间，希望能对你有所帮助。

# 一、动漫转真人的实际价值

## 1.动漫角色照进现实

这是我小时候特别喜欢的《火影忍者》里的一位女忍者。现在，AI能生成她在现实中的样子。

[PRE0]

[PRE1]

[PRE2]

还有我们心中的童年女神静香，在现实世界里也是一位十分可爱的少女。

[PRE3]

[PRE4]

## 2.游戏角色真人化

除了动漫人物，游戏里的英雄也能被还原成现实形象。

下面是《王者荣耀》中的一位英雄：

[PRE5]

[PRE6]

[PRE7]

这是《拳皇》中的一位格斗角色：

[PRE8]

[PRE9]

## 3.古画与肖像还原

我们从小学就开始了解中国古代四大美人，却一直不清楚她们究竟有多美，因为留存的画像过于抽象，难以想象。

现在，可以通过这些古画复原她们的真实容颜，适用于文创或教育场景。

下面是杨贵妃杨玉环的还原图：

[PRE10]

[PRE11]

[PRE12]

还有乾隆皇帝：

[PRE13]

[PRE14]

无论是动漫角色、游戏人物、古代画像，还是经典QQ头像，凡是非真实照片的图像，现在都能用AI技术转化为现实样貌。

[PRE15]

[PRE16]

[PRE17]

[PRE18]

## 4.做内容涨粉与变现

抖音上有专门做“动漫女生变真人美女”的账号，多条视频点赞数达数十万，粉丝接近50万。

[PRE19]

[PRE20]

此外，还可以给视频配上背景音乐，通过音乐推广获得收益。

这类AI内容本身很容易吸引观众，因此比普通音乐推广账号更具优势。

[PRE21]

接下来，我们将详细讲解动漫转真人的具体制作方法。

# 二、动漫转真人的两种类型

动漫转真人可分为两类：

第一类是完全复原原图的构图与人物姿势。

[PRE22]

[PRE23]

第二类是参考原图人物特征，生成一张全新照片，可以呈现不同的构图和姿势。

[PRE24]

[PRE25]

下面将分别针对这两种情况讲解制作方法。

# 三、完整复原原图结构

若要完全还原参考图的结构、构图及人物姿势，主要有两种方法：

一种是使用图生图功能；另一种是使用ControlNet中的Tile模型。

对比下面三张图，两种方法生成的人物差别不大，唯一区别是Tile模型生成的图像细节更丰富，会自动添加原图中没有的元素。

[PRE26]

[PRE27]

[PRE28]

具体操作可分为三步（只有第三步不同）：

1. 选大模型
2. 写关键词
3. 参数设置

接下来以这位动漫人物为例，演示具体步骤：

[PRE29]

## 1.图生图流程

### 01.挑选基础大模型

我们需要的是写实类大模型。推荐两个效果较好、人脸也比较讨喜的模型：majic Mix 和 极氪写实MAX。

> 模型文件已放入网盘，有需要的朋友可自行下载。

[PRE30]

### 02.编写提示词

提示词主要用来描述原始照片的内容，通过文字把画面描绘出来。

可以借助“WD1.4标签器”插件，上传原图后，它会自动识别画面并输出关键词。

[PRE31]

将这些关键词复制到翻译软件中，简单检查后，删除不适合出图的词汇，例如 haruno sakura、肚脐切口、头发入口、衣服切口等。

[PRE32]

为了提高画质，还需要加入一些画质提升词，如“大师杰作”、“最高质量”等。

若想让生成的人物更好看，关键在于加入Lora模型。

> 网盘里提供了几款常用Lora，不同Lora和不同权重组合，能塑造出不同风格的美女。

[PRE33]

[PRE34]

最终整理好的关键词如下：

> Best quality,masterpiece,ultra high res,(photorealistic:1.4),

> 1girl,solo,pink hair,navel,long hair,crossed arms,green eyes,forehead mark,cherry blossoms,looking at viewer,red hairband,hairband,jewelry,breasts,earrings,sleeveless,closed mouth,smile,bare shoulders,medium breasts,floating hair,branch,stomach,

> <lora:mix4:0.4>,<lora:不要油光和网红脸的lora_v1:0.4>,<lora:Gini_S2:0.3>,

> 最佳质量，杰作，超高分辨率，（照片真实感：1.4），

> 1女孩，独唱，粉色头发，肚脐，长发，双臂交叉，绿色眼睛，前额标记，樱花，看着观众，红色发带，发带，珠宝，胸部，耳环，无袖，闭着嘴，微笑，裸露肩膀，中等胸部，漂浮的头发，树枝，胃，

> <lora:mix4:0.4>,<lora:不要油光和网红脸的lora_v1:0.4>,<lora:Gini_S2:0.3>,

接着，将通用负面关键词复制到SD中：

> 通用负面关键词：

> EasyNegative, ng_deepnegative_v1_75t, badhandv4,(worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy,DeepNegative, skin spots, acnes, skin blemishes,(fat:1.2),facing away, looking away,tilted head, lowres,bad anatomy,bad hands, missing fingers,extra digit, fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing arms,missing legs,extra digit, extra arms, extra leg, extra foot,teethcroppe,signature, watermark, username,blurry,cropped,jpeg artifacts,text,error,

这样提示词就写好了。

[PRE35]

### 03.参数调整

在图生图页面上传原图。

[PRE36]

查看下方参数设置：

迭代步数：30

采样方法：DPM++2M Karras

重绘尺寸应与原图比例一致，点击三角尺图标可自动同步参数。

如果同步后的参数过大或过小，可以自行除以2或乘以2，建议控制在1000左右。

[PRE37]

还有一个非常关键的参数——重绘幅度，它直接决定生成的图片与原图的相似程度。

建议先设为0.5，生成一张查看效果。

**根据生成结果再调整重绘幅度**

> 不同图片所需的重绘幅度不同，需要慢慢摸索。

> 生成图像不够真实，可适当提高重绘幅度。

> 生成图像与原图差异过大，则降低重绘幅度。

[PRE38]

可以参考下面几组对比照片，重绘幅度越低，图片越还原原图：

[PRE39]

[PRE40]

[PRE41]

最后点击生成，一张动漫角色的现实人像就完成了。

[PRE42]

[PRE43]

## 2.ControlNet Tile方式

接下来看第二种方法。

之前使用的是SD的图生图功能，现在改用文生图中的ControlNet功能。

第1、2步（选大模型、写关键词）与上述方法相同，可直接复制之前的关键词。

[PRE44]

第3步参数设置也基本一致。

[PRE45]

唯一区别在于ControlNet设置：

打开ControlNet，上传原图，开启“启用”和“完美像素模式”；控制类型选择 Tile，控制权重设为0.7左右。

[PRE46]

参数设置完成后，点击生成。

[PRE47]

[PRE48]

两种方法效果相近，主要差别在于细节处理，建议都尝试一下。

[PRE49]

[PRE50]

[PRE51]

[PRE52]

[PRE53]

[PRE54]

# 四、仅参考人物特征

前面两种方法生成的图片，在构图和人物姿势上与原图几乎一致。

除此之外，还可以生成人物特征相似，但姿势不同的照片。

[PRE55]

[PRE56]

使用的是ControlNet中的IP-Adapter模型。

操作步骤与前面相同，只有第三步不同：

1. 选大模型
2. 写关键词
3. 参数设置

大模型和关键词按前文方法设置。

[PRE57]

在ControlNet中选择IP-Adapter模型，控制权重设为0.7左右。

[PRE58]

生成的图片将参考原图的人物外观和服装，也能实现动漫人物真人化的效果。

[PRE59]

[PRE60]

[PRE61]

[PRE62]

# 五、特殊角色处理

除了常见动漫人物，还有一些比较特殊的角色，比如静香、阿尼亚，它们的身体比例和五官比例与真人差异较大，直接处理可能会出现惊悚效果。

[PRE63]

[PRE64]

针对身体比例不同的情况，最好的办法是裁剪原图，只保留头部。

[PRE65]

对于五官比例不同的问题，可以通过加大重绘幅度来解决。

[PRE66]

[PRE67]

[PRE68]

[PRE69]

也可以尝试使用IP-Adapter，效果如下：

[PRE70]

[PRE71]

[PRE72]

[PRE73]

# 六、结束语

好了，本篇内容就分享到这里，希望能帮你制作出心仪的二次元人物现实人像。

我是吴东子，我们下期文章再见！