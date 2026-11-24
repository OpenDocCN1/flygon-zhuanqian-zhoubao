# AI二次元变真人实操教程：3步做爆款，音乐推广号怎么变现

各位朋友，我是吴东子。

小时候看动漫、玩游戏，是不是都好奇过那些二次元角色要是出现在现实里会是什么样子？曾经这只能靠脑补，如今AI绘画技术能直接把它们“还原成真人”。

不仅限于动漫主角、游戏英雄，连古代名人画像、旧式QQ头像这类非实拍图像，都能转化为现实照片。无论是单纯解馋，还是拿去做文创科普、教育辅助，都很有用。把这些图片剪成视频发布，既能涨粉收赞，也能当音乐推广号来赚钱。

下面我就把制作流程详细拆解一遍，跟着做，你也能出同样的图。文末网盘里已整理好所有模型包，免去你四处找资源的麻烦。花了不少精力整理，希望能帮到你。

# 一、AI动漫真人化能带来什么价值

## 1.二次元角色“三维化”

从前超爱的《火影忍者》里那个女忍者，现在用AI就能看见她现实中的模样。

![](img/17be73c98dae67ddd4055a5758a31bf7.png)

![](img/096a78049f8bf9e807ef8f94227be3a7.png)

![](img/6b588fe33e635174b99b056029a5156c.png)

童年女神静香，换成真人版也是个甜美小姑娘。

![](img/b5445ed1ee5a742c4393a0470fc2b408.png)

![](img/7af6ee2685987008ded0ed92a830b556.png)

## 2.游戏英雄变真人形象

动漫之外，游戏里的角色也能做成真人照片。

下面是《王者荣耀》某位英雄的还原：

![](img/1730680f75cadc80c4d8a96929fc657c.png)

![](img/6b8190812e8c8ffd8d1e47a5fae7e6a8.png)

![](img/568b68058e53d655224769b437eb23dd.png)

还有《拳皇》里的一位格斗角色：

![](img/de2124ac86260d1a2254f809b41b03ad.png)

![](img/b06dbcb44e7cfb51dbd7f3face23e2aa.png)

## 3.古画名人也能有真实容貌

小学课本里的中国古代四大美人，大家都听过，可留下的画像太抽象，根本想象不出真实长相。

现在可以借助AI复原，看看她们到底是什么样子，也能用于文创或教学。

下面是杨贵妃杨玉环：

![](img/fa851ec1659c6156633c06c66061d725.png)

![](img/9c05223edb1bd76e6158aa2074df9192.png)

![](img/ad86c210180be58f806a9ed77bdb2b2c.png)

再来是乾隆皇帝：

![](img/5cd0c5e6b29f29af4d9bcf486e9f0490.png)

![](img/7d8885d7456cfe7a53813f4f7c019d99.png)

总之，任何不是实拍照片的图像——动漫人物、游戏角色、古画肖像、经典QQ头像——都能用AI技术变成现实样貌。

![](img/e70b35771a35418bd4dd7d42c03a5ee5.png)

![](img/46fa2dcc65a3bac32e782e6c143c88dd.png)

![](img/13451eadb6131abd32bc5d8b5350b0ce.png)

![](img/9eab09efe693e7266261d9006f3ea21a.png)

## 4.做视频涨粉、接音乐推广单

抖音上有专门发“动漫美女变真人”的账号，多条视频点赞几十万，粉丝接近50万。

![](img/232e0e3e35f9b8126e55c9ca480cb085.png)

![](img/dba83dcc7a3500f32b57a56eb92bc1f0.png)

再给视频配上背景音乐，就能接音乐推广任务赚钱。因为这类AI视频本身很抓眼球，比普通音乐号更有竞争力。

![](img/16a81a0181bc57cf5bf84713f998ed9a.png)

下面进入具体制作教程。

# 二、动漫转真人的两种路径

做动漫真人化主要分为两类：

第一类，完全复制原图的构图和人物姿势。

![](img/153d5ffa8f8ee266df3430b34ebc9005.png)

![](img/762eb065360d79f2e1e77d062b669f2a.png)

第二类，只借鉴原图的人物特征，生成一张全新照片，可以换不同构图和姿势。

![](img/4fc8bc38b48640c91b3eb7f7d4664d0c.png)

![](img/668c3a2f7c64cb6def80409499eedc11.png)

接下来分别讲解这两种情况的制作方法。

# 三、完全复原原图构图与姿势

想要把参考图的结构、构图、人物动作完全还原，主要有两种途径：一种是SD的图生图功能；另一种是ControlNet里的Tile模型。

对比下面三张图，两种方法出的人像差别不大，只不过Tile模型生成的细节更丰富，会自动添加原图里没有的元素。

![](img/06c3cc63a9f53f3ccf42205aab828184.png)

![](img/3092a030b7128ef8bab43e61c12af970.png)

![](img/d57b27584b338115ba6eccdd98811ba7.png)

整体操作分三步，只有第三步不同：

1. 选基础大模型  
2. 写提示词  
3. 设置参数  

下面拿一位动漫角色做示例，演示全过程：

![](img/9c3fe5fa127a30d42ff074d968c49c48.png)

## 1.图生图方法

### 01.选基础模型

要选写实类的大模型。我比较推荐两个，出图效果好，人脸也讨喜：majic Mix 和 极氪写实MAX。

> 模型文件已放网盘，需要的自行下载。

![](img/82193aa755d487d23a1b189c7debc7f9.png)

### 02.写提示词

提示词的作用是用文字描述原图内容，把画面“翻译”出来。

可以借助“WD1.4标签器”插件，上传原图后，它会自动识别并输出关键词。

![](img/00ad89ed31dbbc456b11b868439c79c1.png)

把这些词复制到翻译软件里，简单检查一遍，删掉不适合出图的词，比如 haruno sakura、肚脐切口、头发入口、衣服切口等。

![](img/1e1ecdca763066ca9c3b7799ba1f2323.png)

为了提高画质，再加上一些画质增强词，如“大师杰作”“最高质量”等。想让人物更好看，关键是加Lora模型。

> 网盘里分享了几款常用Lora，不同Lora和不同权重组合，能塑造不同风格的美女。

![](img/6b18ca56bcad920d6765ca1bd0cc2c4c.png)

![](img/3fd95b750838afaf9ce109b4d22cc8f6.png)

最终整理好的提示词如下：

> Best quality,masterpiece,ultra high res,(photorealistic:1.4),

> 1girl,solo,pink hair,navel,long hair,crossed arms,green eyes,forehead mark,cherry blossoms,looking at viewer,red hairband,hairband,jewelry,breasts,earrings,sleeveless,closed mouth,smile,bare shoulders,medium breasts,floating hair,branch,stomach,

> <lora:mix4:0.4>,<lora:不要油光和网红脸的lora_v1:0.4>,<lora:Gini_S2:0.3>,

> 最佳质量，杰作，超高分辨率，（照片真实感：1.4），

> 1女孩，独唱，粉色头发，肚脐，长发，双臂交叉，绿色眼睛，前额标记，樱花，看着观众，红色发带，发带，珠宝，胸部，耳环，无袖，闭着嘴，微笑，裸露肩膀，中等胸部，漂浮的头发，树枝，胃，

> <lora:mix4:0.4>,<lora:不要油光和网红脸的lora_v1:0.4>,<lora:Gini_S2:0.3>,

然后把通用负面提示词也复制到SD：

> 通用负面提示词：

> EasyNegative, ng_deepnegative_v1_75t, badhandv4,(worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy,DeepNegative, skin spots, acnes, skin blemishes,(fat:1.2),facing away, looking away,tilted head, lowres,bad anatomy,bad hands, missing fingers,extra digit, fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing arms,missing legs,extra digit, extra arms, extra leg, extra foot,teethcroppe,signature, watermark, username,blurry,cropped,jpeg artifacts,text,error,

这样提示词就写好了。

![](img/36cae53640a6760f354b1ca398b47567.png)

### 03.设置参数

在图生图页面上传原图。

![](img/4269939b43d74732c5f26e3b11d487ab.png)

看下面的参数设置：

迭代步数：30  
采样方法：DPM++2M Karras  
重绘尺寸要和原图比例一致，点三角尺图标可自动同步参数。

如果同步上来的数值太大或太小，可以自己除以2或乘以2，建议控制在1000左右。

![](img/cd4b3d98af7b33bc4d8791a3e6987e3b.png)

还有一个最关键的参数——重绘幅度，它直接决定生成的图片和原图像不像。建议先设0.5，出一张看看效果。

**根据出图结果再去调整重绘幅度**

> 不同图片需要的重绘幅度不同，得慢慢摸索。

> 出来的图不够真实，就提高重绘幅度。

> 出来的图和原图差别太大，就降低重绘幅度。

![](img/30a1d88d9bfbb789f1e39271f6bd2670.png)

下面这几组对比图供参考，重绘幅度越低，越还原原图：

![](img/a19dded59116d3c787a0d18ffec45827.png)

![](img/5b4c98de5fd948d6218498a18e68a227.png)

![](img/f3659bae5d205d317beead3818a4f24e.png)

最后点击生成，一张动漫角色的现实人像就完成了。

![](img/9959e35954f24481a5a8c28cedef0b36.png)

![](img/06c3d3b9e701793768a00af557e6af90.png)

## 2.Tile方法

接下来看第二种方法。

之前用的是SD的图生图，现在改用文生图里的ControlNet功能。

第1、2步（选大模型、写提示词）和上面一样，可以直接复制之前的提示词。

![](img/1c2276da16c86a2a5f95e64726344495.png)

第3步参数设置也基本一样。

![](img/c6ec62278b30b0f6cbffb17cb2ad1ffc.png)

唯一区别在ControlNet：

打开ControlNet，上传原图，开启“启用”和“完美像素模式”；控制类型选Tile，控制权重设0.7左右。

![](img/1e2de7f869ddaf80f8ea896a50a10eaf.png)

参数设好后点击生成。

![](img/53144c61700976ad322032f2e2172654.png)

![](img/5cdec17572a59f4183669169e90a7748.png)

两种方法效果接近，主要区别在细节处理，建议都试试。

![](img/ba0bd4ec614780b4edef0974d09900ff.png)

![](img/bf62cf355c4a3128884242ce86e317b0.png)

![](img/b5e79a249ea4b1dee6a6f52900c28336.png)

![](img/6e3abbcec36e04fa06e81de0042f072d.png)

![](img/4d7c0d2eb86fd4a7d231270a0cf48876.png)

![](img/1d1747131f321b902aee1825766a5f9c.png)

# 四、只提取人物特征生成新照片

上面两种方法出的图，构图和人物姿势跟原图几乎一样。

除此之外，还可以生成人物特征相似，但姿势不同的照片。

![](img/4058e03def2b90b9f3c1056a5c0e9291.png)

![](img/c343815487c62c68cd86e495ccdc1ab1.png)

用到的是ControlNet里的IP-Adapter模型。

操作步骤和前面一样，只有第三步不同：

1. 选大模型  
2. 写提示词  
3. 设置参数  

大模型和提示词按前文方法设置。

![](img/66d26186bdfac2e66e7b204d0f532972.png)

在ControlNet里选IP-Adapter模型，控制权重设0.7左右。

![](img/031baa7e0319d087a6b291254ef36a1f.png)

生成的图片会参考原图的人物外表和服装，也能实现动漫人物真人化。

![](img/01310a1a539afc9cf01780c7a203bf76.png)

![](img/c5b2e577a37d7ccb56509d63c613dd90.png)

![](img/b272b431ee38fefbdd49af783891f33a.png)

![](img/2596e7913bf3c0c57108ea4ea6d3d285.png)

# 五、特殊角色的处理技巧

除了常见动漫人物，还有些比较特殊的角色，比如静香、阿尼亚，它们身体比例和五官比例跟真人差异很大，直接处理可能会出现惊悚效果。

![](img/96b0f0d57d987cc4b5a13300bcdc84ef.png)

![](img/843a0f124807694e9990c373e49d08c1.png)

针对身体比例不同的情况，最好的办法是裁剪原图，只保留头部。

![](img/5a185612146c550c68c926150ed7d37b.png)

对于五官比例不同的问题，可以通过加大重绘幅度来解决。

![](img/84626d680a507e97746a6920572a9c4f.png)

![](img/2952b03f84124776b8815000094f1233.png)

![](img/109c3a695d6a3254d84b5e1371f84e66.png)

![](img/2d3cff8f7416ec53e85b7c2726a0d7c8.png)

也可以尝试IP-Adapter，效果如下：

![](img/4fc4550fb4ed101fb8b1b8e245d7f95f.png)

![](img/aa4788cca257e00a43d6f38b63b5a7f2.png)

![](img/ca0f5f9b645c22a95c9a1b4384c7d2f8.png)

![](img/7649239deb4115fa635b9b0bd337c5cc.png)

# 六、结语

好了，本期内容就分享到这里，希望能帮你制作出心仪的二次元人物现实人像。

我是吴东子，我们下期文章再见！

好消息！相关资源已经上传至百度网盘，点击下方链接即可快速保存：

https://pan.baidu.com/s/1Dq4IE8q_ZfJdVeuxHGlkjA?pwd=wdz6

提取口令：wdz6

复制链接到百度网盘，输入口令后即可下载资源。