# 《AI 绘画快闪项目复盘+作业贴》（纯小白版）

> 来源：[https://t14iv53d3yc.feishu.cn/docx/EciydlO28ojeiXxUQzYc3h1nnBe](https://t14iv53d3yc.feishu.cn/docx/EciydlO28ojeiXxUQzYc3h1nnBe)

# 一、自我介绍

> 大家好，我是大面包，坐标哈尔滨（欢迎大家来玩，可以联系我），准宝爸；（ps：感觉是不是我们哈尔滨的小伙伴太少了，很羡慕破局官方组织的线下聚会，如果有同城的小伙伴希望在下面留言哈～让我们哈尔滨的小伙伴也互动起来）；

> 本人于 24 年初，通过自行寻找，花了 699 大洋加入了破局俱乐部，进来超过了一周后，才得知有拉新活动，当时已经超过了三天无法退款，浅浅的当了一把冤大头（不是因为多花了钱，主要是真的很想加入小七姐的战队～附赠的战队福利真的是很超值），不过即使如此，还是感觉自己捡了大便宜，破局里面的干货真的是很多，导致进来之后的一段时间内，依旧处于焦虑、懵逼等状态中，给我的感受就是学不完！！根本学不完！！旧的知识没看完，每天新的帖子就又来了，后来根据大家的建议，决定静下心来，先集中看所有的精华帖，真的是收获满满！丰富了很多 AI 相关的知识！

> 在看精华帖期间，发现了在 23 年我们破局俱乐部举办了多次的快闪以及航海活动，开始了我的第二次后悔，后悔怎么没有早点发现这么好的圈子并加入，当时只能是希望 24 年的活动快一点举办，好尽快的参与进来，但没想到后期大佬们竟然把之前所有的活动整理好免费的发给大家，拿到手后的第一反应就是值了！！这么多内容放到外面别说 699，就算是 6999 也可能会有人付费吧？（破局内的小伙伴没有领取的快去找助理领取哦～～真的全是干货）

![](img/a2ac8ebc5b79df6f5f664e12af739fad.png)

> 惊讶后随之而来的第二个反应又是焦虑和懵逼了，一共四期，这么多条航线，我到底要选哪个？

![](img/2b3abbd80b5f1c4d31f0998dd6acca53.png)

> （仅仅是第三期航海的其中一小部分航线）

> 想全部学完是不可能的，完全没有那么多的时间和精力，于是决定听劝，根据自己实际的工作情况选择了 AI+绘画赛道（①准宝爸，每天晚上给孩子讲胎教故事，索性决定自己做；②以前需要专业的设计和绘图人员才能做的事，现在通过 AI 就可以实现 90%）和 AI+RPA（今年公司内部决定通过 RPA 平台进行提质增效，我是参与人员之一）两条航线的内容进行学习，也是取得了一些小的成果，决定继续坚持；

![](img/51fdda20b1e6f10edba31d078c025e8a.png)

（新增赞和收藏）

![](img/f0d4b0343a13038d3c02cd059077c258.png)

（新增粉丝）

（后续会单独写一篇 AI+睡前故事的 sop，这里不过多赘述）

在 3 月 1 日刷到洋哥的帖子，说要在 3 月 9 日举办破局第二期的第一个 AI 快闪活动，老师是吴东子，之前刷帖子的时候就发现他在去年 7 月份组织的第一次“AI 赛博朋克”爆火了一次，当时内心别提有多激动，信誓旦旦的告诉自己一定要参加并坚持下来，在 3 月 9 日也是凭借着自己的手速和网速，成功的加入到了“AI 写真快闪活动营 05”，同时也见证了这个活动的火爆以及圈友的热情，先是导致星球崩溃以及多次让大佬们增加新的名额。

接下来开始进入本次作业的正题，讲讲我按照本次快闪SOP进行实践所遇见的问题、产生的心得、以及最终产生的结果等，希望能够让后续要进行实操的小伙伴节省试错时间、少走一些弯路~~

PS：因为本人实在没什么写作功底，也是第一次尝试写类似的内容发给别人查看，为了防止逻辑顺序不通，反而给新手小伙伴造成困扰，所以我决定按照sop的顺序进行编写；

# 二、关于电脑配置及云平台的选择

## **2.1 使用本地部署还是云平台**

东子大佬在SOP中明确提出了,本地部署对于自己的电脑是有着一定要求的,最好是N卡，也就是“NVIDIA”，而且最少是在8GB以上，不过通过我这一周在群里看见大家的反馈来说，最好是保证在16GB以上，才能够有一定的效率，关于有些新手不知道如何查看自己的显卡类型及配置，直接去看东子大佬的SOP即可。

这里有些小伙伴查看下来发现自己的电脑配置不够，奈何目前还会处于这种热血沸腾、跃跃欲试的状态下，可能很有可能产生为了完成这次快闪，去购买一台新电脑的想法（别问我为什么知道，因为我就是，哈哈，但最终被老婆拦下了），建议一定一定一定不要冲动！！！！！可以先去租用云平台，先看看自己能不能坚持下来，毕竟后面可能会遇见各种问题导致执行力不强的小伙伴会一度导致放弃。

关于部署问题可以看下面这篇文章：（N卡相关的小伙伴可以参考，决定是本地部署还是使用云端）

> https://articles.zsxq.com/id_5quubmwxb6cl.html

各类部署方式的优缺点如下，大家根据自己实际情况可以自行选择：

![](img/861d06abf027ae6fb6ab502799c2a41d.png)

![](img/2a124dab9e0e184fbdb59518a1d04600.png)

![](img/fdac8f0ee8f35519fdb673e72b420a3a.png)

![](img/9548b57bcc7da17971874f571d9e4b00.png)

因为本人是MAC M1芯片电脑，所以着重给一下在MAC电脑上的一些建议（大家一定要听劝！！！！！！真的是一把辛酸泪），本人电脑的配置如下：

![](img/86b546cdadea88ffdb96317193351419.png)

因为当时考虑到云平台可能会遇到资源稀缺无法随时使用的弊端，所以决定在自己的电脑上进行本地化部署，实际操作起来可以说是一个接一个的问题，平台安装好后，遇见python相关的问题，还好我老婆是java开发，用了大半天的时间帮我解决好了python相关的问题，起码平台可以启动了。

接下来我说不建议的两点原因：

![](img/b75e7a9aa4210af1ef8a7566e11be741.png)

![](img/5a393f7cebb351b5ef356523fce9eea1.png)

![](img/da38ccc88ea8f19eeb8ec0b4f8cbd0f9.png)

![](img/51ad2b5bd54cade5df34661920630fcb.png)

（1）平台启动后，所有的插件、依赖等必要的东西，都要自己重新手动安装，其中肯定又会遇见各种奇奇怪怪的问题（部署方面遇到的问题，建议大家去“终端”里面把错误复制下来，然后教给GPT，让他来帮你分析错误原因以及给出解决方案，不要直接不说前因后果的把错误截图扔给老师来问怎么办，咱们的老师是给咱们答疑sop中遇见的各种问题的，而不是解决咱们自己部署问题的，1000个人在各自的环境下会遇见无数种不同的问题），而我在经历了如下错误导致小一天都没解决时，决定放弃了自己部署，决定选用云平台：

![](img/7c3b259f49705445f8ec2208f21373fc.png)

![](img/fc1c3498987f797a3e42f4524cc9b6f4.png)

（复制问题原因，交给gpt解决）

（2）以我的电脑配置为例，M1芯片，16G内存，测试出图的时间在1分钟左右，单说一分钟的话，大家的第一反应应该是可以接受，但大家要知道，使用SD绘画有一个抽卡的概念，你可能需要多次抽卡才能得到你想要的图片，比如你抽10次卡，就需要至少10分钟，那么如果你选用云平台，以3090显卡为例，一次生图的时间仅仅只需要15秒左右，10次也才2分钟，这个时间成本真的是以几何倍数来增长！！！更不要说炼模型所需要的时间。

所以如果你不是计算机专业的技术人员，不懂java、linux、python等技术，我是非常不建议你在MAC电脑上进行本地化部署的。

如果我说了这么多，你依旧要在自己的MACOS上部署，那么请参考如下教程并祝你好运（孩子咋这么不听劝呢，哈哈）：

> [在用了两个云平台后，终于决定在Mac上部署Stable Diffusion了！（保姆级教程，含踩坑点）](https://zngu6uo6q3.feishu.cn/docx/BjUHdfj6yo8LwxxbYpAceRTlnde)

> https://github.com/dtlnor/stable-diffusion-webui-localization-zh_CN   （安装后git汉化地址）

![](img/48c322add8fa0d19a63f8de6b549ed68.png)

![](img/5ba490bf6143720247861edca14f8a48.png)

部署期间遇见的报错参考资料，如遇同样问题可以参考：

> （1）https://blog.csdn.net/gxhuhuhu/article/details/136156085

> （2）https://blog.csdn.net/weixin_44184411/article/details/134479595（Stable Diffusion webui中的python版本切换）

> （3）https://www.python.org/downloads/source/

## **2.2关于使用云平台**

东子大佬在SOP中给了两个云平台的推荐，分别是OneThingAI和青椒云，我这里选择了OneThingAI，这里真的要实名表扬一下，感觉这个平台的工作人员真的很认真负责，能够及时解决问题，可以说是一对一服务；

![](img/166869b78878014adbc30db5a66c0616.png)

![](img/53e5f948f7e59afa7becc413efba387b.png)

![](img/cbde2b884d2eea0acdbf605bbaf4b1ea.png)

![](img/8e9790f12a0ce23c280d0495244c39c3.png)

### 2.2.1关于资源数量

很多小伙伴可能会有和我一样的顾虑，就是云平台的GPU资源有限，担心大多数时间都抢不到机器，经过一周的深度使用，我认为大可不必，起码我在使用的时候，大多数时间都是有资源的，实在没有的情况下，稍微等一会也是可以抢到的。

### 2.2.2关于充值金额

![](img/6ec1bf246b8e49042c464aff5a7cfab4.png)

东子大佬的SOP中写清楚了充值的活动，我是充值了50元，送了50元代金券，代金券可以直接抵扣，经过我一周的深度使用，在这一周内一共花费了63元，个人认为完全可以接受（大家可以参考）。

![](img/3247aa838e1088786479f214e4c147f0.png)

![](img/ca20f9596cf2e7bf8d09088a6b77b921.png)

![](img/a0205004efe2d72cbb11d0688c8bbeb9.png)

![](img/7a1ccfdef2a89a33c80a5233a885efa1.png)

（PS：大家记得用完一定关机，否则会一直计费，还好平台提供到时自动关机功能）

### 2.2.3OneThingAI平台快速入门及常见问题

> ➡️快速入门：https://onethingai.com/docs/

> ➡️常见问题：https://doc.weixin.qq.com/doc/w3_AR4AqQaxAKMGY85BAVkQdeBBhxbxb?scode=ABEAOwf9ACITRGpzLMAb8AJAbLANw

# 三、正式开始

充值完毕→创建自己的Stable Diffusion应用→启动“SDWebUi”，到这里，我们就可以正式按照教程开始学习啦~

在学习之间，我先按照我本人（仅代表我本人）的学习顺序，先把教程按照优先级进行排序放到下面：

SOP教程

> （1）[《从零开始学AI绘画，万字Stable Diffusion终极教程！全新升级版》](https://ry5hwpuf7b.feishu.cn/wiki/LiT2woqpHi4kKPkJ2bPcQaSsnZf)（一定要把这个从头到尾学习并实操，了解SD的基础操作、Lore、Controlnet等都是什么，让自己的脑袋里对SD有一个基本的认识，不要一上来就直接按照SOP进行实操，根本都不知道什么是SD，然后遇见问题就问老师，其实很多东西在这里面都有讲过）

> （2）https://www.bilibili.com/video/BV1yz4y137Yy/?vd_source=f28ae69773bff97b29bee446e7365cfe（上述的视频版，本人是根据上面的文字版教程进行操作的）

> （3）https://mp.weixin.qq.com/s/1VrqY6Rq6izOjmDLF9arcg（东子大佬的公众号文章教程）

> （4）[AI写真关键词](https://ry5hwpuf7b.feishu.cn/docx/KF14dl1ewozQRGxxOXwcr7dmntf)（大佬们整理好的适用于不同Lora的关键词，后续会频繁用到，建议先收藏）

> （5）https://civitai.com/models （免费下载Lora模型的网站，需要科学上网）

实操过程中，需要频繁用到通用的正向关键词及负向关键词，建议提前保存到一个便于复制的地方：

正向关键词：

> High quality,masterpiece,rich details,realistic photography,8k,high-definition image quality

负向关键词：

> EasyNegative, ng_deepnegative_v1_75t, badhandv4,(worst quality:2), (low quality:2), (normal

> quality:2), lowres, ((monochrome)), ((grayscale)), bad anatomy,DeepNegative, skin spots, acnes, skin

> blemishes,(fat:1.2),facing away, looking away,tilted head, lowres,bad anatomy,bad hands, missing

> fingers,extra digit, fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra

> fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long

> neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing

> arms,missing legs,extra digit, extra arms, extra leg, extra foot,teethcroppe,signature, watermark,

> username,blurry,cropped,jpeg artifacts,text,error

收藏好上述内容后，我们就可以进行实操啦~下面我会按照上述SOP教程链接的顺序进行实操，说明我在这过程中遇见的问题、注意的要点以及输出的成果的内容。

## 3.1《从零开始学Al绘画，万字Stable Diffusion终极教程！全新升级版》

### **3.1.1【第2期】关键词**

关键词是SD中非常重要的功能，也可以叫做提示词，我根据东子大佬的手册一步一步做，没有出现什么问题

![](img/822d9e0953e238e9243777c23e475441.png)

这里遇到的问题主要是在后续的“提示词插件”安装上，因为当时在操作这里的时候，用的是我MAC的本地环境，所以需要我手动进行安装，于是我按照东子大佬教程中的1-5步进行安装

![](img/dbbb13e9c7427efa1432a4a1c0337735.png)

大家可以看到，在“加载扩展列表”按钮旁边有一行git地址，当时我本地环境这一行是默认的一个地址，我没有注意，导致点击按钮时候什么也加载不出来，研究了好一会才发现地址和东子大佬图片上的不一样，复制了图上的地址才加载出来可扩展的插件列表（大家要注意一下这个问题，以免在小问题上浪费大量时间）。

这里展示一下我根据默认的几个模型，用教程中相同的提示词，生成的结果（作业）：

![](img/b63a9544076c6c67fc229f2085081444.png)

![](img/87602710faccc12bba58cc296494b2b5.png)

![](img/10bc142f0b637a4b487c6acde6960f27.png)

### 3.1.2【第3期】Lora模型

本章的教学直接按照东子大佬的教程学习即可，我主要说一下这里我主要遇到的问题（仅代表本人观点）：

（1）关于使用OneThingAI云平台Lora下载问题（按照步骤进行）：

①东子大佬在教程中演示的应该是在本地下载，我在这里主要讲一下我们使用云平台的话，应该怎么下载lora并应用

首先将东子大佬提供的网盘链接，保存到我们自己的百度网盘中：

> 网盘链接：https://pan.baidu.com/s/1IC70ojVkvcb1yJSRocJfkA?pwd=wdz6

> 提取码：wdz6

②将百度网盘，与OneThingAi中自己创建的应用进行绑定，如何绑定参考下面官方的教程链接：

> https://onethingai.com/docs/cloud_drive/     如何绑定授权

③绑定成功后，将Lora模型从百度网盘中，上传至我们应用对应的文件夹中

④上传具体步骤如下

![](img/ddfdfd1fa6abe16acee67bbcdebc32ef.png)

![](img/eaeeaa499d999c4dcb9dc9959f88e157.png)

![](img/dd09876f1d9457407ab0da115352c92d.png)

![](img/ee181a765c0c7694636840ed19115709.png)

⑤下载完毕后，回到SD主界面，依次点击Lora和刷新按钮（PS：这里会有很多小伙伴会发现点击刷新后，还是显示不出来lora模型，很大的原因是因为lora模型和左上角的SD模型不匹配，我们在左上角Stable Diffusion模型那里，换一个模型，在点击刷新就好了）

![](img/158450426e4f848d6e3444c32bbb6d42.png)

（2）这里展示一下用教程中相同的提示词和lora，生成的结果（作业）：

![](img/6587802f67b3c321c7dfabaeb3902360.png)

![](img/2dd44a54884ae915208398996d8924e4.png)

![](img/881d04edb0bc0a662fc612b52f153618.png)

![](img/22c026779a25295375c1cb6249de8c11.png)

模型为：majicMIX realistic 麦橘写实_v6.safetensors [e4a30e4607]

> 正向提示词（原封不动复制东子大佬）：

> Best quality,masterpiece,ultra high res,(photorealistic:1.4),

> (1girl:1.2),(solo:1.2),Exquisite facial features,highly detailed eyes,Exquisite hairstyle,long hair,Straight hair,(bangs:1.2),light smile,

> school uniform,

> indoors,(upper body:1.3),

> <lora:mix4:0.4>,<lora:不要油光和网红脸的lora_v1:0.4>,<lora:Gini_S2:0.3>,

> 负面提示词（通用）：

> EasyNegative,ng_deepnegative_v1_75t,badhandv4,(worst quality:2),(low quality:2),(normal quality:2),lowres,((monochrome)),((grayscale)),bad anatomy,DeepNegative,skin spots,acnes,skin,

> blemishes,(fat:1.2),facing away,looking away,tilted head,lowres,bad anatomy,bad hands,missing,

> fingers,extra digit,fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra,

> fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long,

> neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing,

> arms,missing legs,extra digit,extra arms,extra leg,extra foot,teethcroppe,signature,watermark,

> username,blurry,cropped,jpeg artifacts,text,error,

### **3.1.3【第4期】图生图**

本章的教学也是直接按照东子大佬的教程学习即可，完全走的通，我还是主要说一下这里我主要遇到的问题：

东子大佬教程2.2写关键词中，“WD1.4标签器”插件安装，在这之前我都是用的我MAC电脑本地跑的，直到安装这个插件用了我半天时间没安装上后，让我决定转战云平台（都安好的）。

![](img/a014396b1ae0ad0d8ae6ff737886ace5.png)

![](img/da498c8275eb8d4a119ab3a2f4f0b211.png)

![](img/a1e9e8284f8ea7617356654fcf57c71f.png)

**（感觉是网络的问题，弄了小一天也没解决，我把错误放到这里，有**懂的大神看看，此时我已经决定转战云平台）

换了云平台后，在此章节没遇见其它问题，下面直接输出作业：

![](img/70f39a473549e39bd008cc72c3325f92.png)

![](img/2fa688fd8843d84390a22b250db49365.png)

![](img/94052dce4943b21bddbdf392ac3731ee.png)

（二次元头像）

![](img/33267841ffad25862ca3a535ef404185.png)

![](img/ba5761d0371b2002aa5ba58b364ab893.png)

![](img/70eef0ac9d90db4c9e4da88e13b85fe2.png)

（人物在线换装-局部重绘）

![](img/87b98a5e974d0e3a96a92159eed20c38.png)

![](img/bc7ad288ce8e53a808e4840b6a48ff5e.png)

![](img/b35d31d1df953014c2cb01a5a2f90bd1.png)

（人物在线换装-涂鸦重绘）

### 3.1.4【第5期】Controlnet

本章的教学依旧是直接按照东子大佬的教程学习即可，完全走的通，在此章节没遇见其它问题，下面直接输出作业（由于模型较多，不逐一展示）：

![](img/d80bc79ffd09b25aa738f05e23ab3ca9.png)

![](img/687e379cfb3ba5dac2eec18a7dedee29.png)

（姿势约束，此处手部问题较多，准备后续找老师请教，如解决会及时更新）

![](img/eda154e67bc9e323e598a6f0e42a9ef8.png)

![](img/59e6e7876913143db17e6e6487122d8a.png)

![](img/ead661d108fea5fb7983feb9e3baf421.png)

![](img/d086ed3142b64104393d61f271489f9a.png)

（lineart-动漫照片）

![](img/57af4cc63d810d1008932cc06be8830c.png)

![](img/18094c66005c952181d9452c05c84de0.png)

![](img/312236dc91e0ddef03a711c41361a1ab.png)

![](img/2f2b675e29b86d3473c057b306b6e8cd.png)

（lineart-素描照片，基于三个不同的SD模型）

![](img/3119c0f1568f21a326ad1f8824d47513.png)

![](img/6c54f01e82b0bc312633fb22e67c5177.png)

![](img/5121529521ab788a71176ec4053f0af2.png)

![](img/691a3baae455aa06ef0222121de7b78c.png)

（lineart-写实照片，基于三个不同的SD模型）

![](img/945343d8a41d672736fd4f41c48aa320.png)

![](img/8ad166301ab8f91ab2af9cc3e6afb98e.png)

![](img/e3ac7ec3b4959a5b62613ff5b11d9ee2.png)

![](img/f429601171a9f46e0c028fefec996129.png)

（lineart-黑白线稿）

![](img/ce7a84e69462461d35b4d8deff9871db.png)

![](img/1d10baaaf5ceadeeea21fd93b11d0234.png)

![](img/c6ee624348a1a17f7182472eef26b025.png)

![](img/a85ddd87d5b0fa8f87f5937cf387b381.png)

（空间深度约束--depth）

![](img/1851e59d96338a846b381202c440ed0d.png)

![](img/a62b31b0fb24907844e5a713d98b3786.png)

![](img/a084dd0ef72317231f6ce64f4759a9bf.png)

（Recolor-给黑白老照片上色）

![](img/19e5631d4714a87e54cb5b8b8f5e082a.png)

![](img/88708fde25564ed77113480d5eca8028.png)

![](img/b638e7881f9c4e2598a4ce28d45f1204.png)

（Recolor-给人物头发、衣服换颜色）

![](img/bee3bc69579632ec3cb82668009b1c7a.png)

![](img/f9c929663de154667196f228b23530b6.png)

![](img/e584f1989d9f8da99a1ce7db0ecd4f56.png)

（特效--ip2p）

> 好了，那么到这里，我们基本已经阅读并实操了东子大佬的万字SD终极教程，并且已经了解SD的基础操作、知道了Lore、Controlnet等的作用，那么接下来终于可以开始实操我们本次快闪的正式SOP了~

## 3.2  AI写真变现项目丨超级训练营SOP手册

终于开始跟着本次SOP进行正式实操了，手册内的前半部分“云平台使用SD教程”、“学习地图”、“训练营作业”、“零基础Stable Diffusion教程”不做过多赘述，我们直接从“AI写真视频教程”开始“

### 3.2.1蒙版变装法

本章的内容依旧是按照视频一步一步进行操作即可，我主要和大家分享一下我遇见的问题以及展示作业：

本章的目的是生成人物脸部蒙版，用的是inpaint anything插件，视频中展示的是插件的安装方法，本地的小伙伴直接照做即可，但此时此刻我用的是OneThingAI云平台，平台的SD已经安装好了该插件，但在我进行使用的时候，遇到了如下问题：

![](img/b24f176395ff0c804f8b2562ac4d52f6.png)

hou（提示找不到这个插件）

我直接说解决办法：

1、通过百度网盘，将该插件先随便上传至一个文件夹中，例如我上传到lora文件夹；

![](img/e8459cdc0966448d7f9b350652d793f3.png)

![](img/d665d242d1cade4914e2137dfc2cad1d.png)

![](img/74973762c2328cfd32afb02aa6cf89be.png)

2、去lora文件夹中，找到该插件，移动到正确的位置；

![](img/7f51b115dc3c2ffacb089adec247f36e.png)

![](img/5105b6a84ebe33f235c265d4e33628ee.png)

![](img/ac3078722ed8c1f224582278f33dc8f4.png)

![](img/9971108f3f821c7587c50c1a5fd39fdb.png)

![](img/1f6df0a22b81872b907a63b9163f9740.png)

![](img/9c94453603de5990960079d72f1b3d2d.png)

![](img/7d20e0bb56ecaa845710fbe4370c66dc.png)

![](img/3ed349902c6fe48855e21106672a2d88.png)

![](img/50432c9ad974512d0429b24e86bccb93.png)

![](img/665edc7f9b79a6a77142368ed4a6c5ca.png)

![](img/5a22b75096c739e7be7c4cb835b3a1f7.png)

![](img/90e9249df38b5114b7c53c7a92a45b54.png)

![](img/f217044ca8d79d0f862381b4b7abdb61.png)

![](img/c08bbc522105aad2af5b52a09e301ed8.png)

![](img/4c4390124a803c2c38535aafa1005a6f.png)

3、移动成功后，返回我们的SD界面，再次点击“运行”按钮，神奇的事情就发生了~

![](img/524d36b1bea87187850c9e05a7357be1.png)

后续直接按照教程实操就好，我没有遇见其它问题，那么下面我直接交作业：

![](img/f58b0f89e66755b71d2485bd67e77507.png)

### 3.2.2模型生成法

> 模型生成法是我认为最像、最好用也是耗费时间最多的方法

这里老师们演示时用的是青椒云这个云平台，我也尝试了一下，发现了几个不友好的地方（仅代表个人意见，别犟，也别喷我，犟就是你对）：

（1）平台机器较少，蹲半个小时甚至一个小时也没抢到机器，而且不显示是否有机器，只能通过一直点开机键来抢机器

（2）抢到进去之后，感觉略卡（有可能是因为我的网速关系）

（3）需要先下载百度网盘，把训练的照片素材上传到百度网盘中，然后下载到云桌面进行训练使用，同时训练好的lore模型，也需要上传到百度网盘，再下来下来，如果没有百度网盘会员，这两个步骤会非常非常耗费时间，再加上训练模型的时间，很消耗耐心

基于以上问题，最后决定还是使用OneThingAI云平台进行模型炼制，步骤如下：

![](img/aa8abf24253fa5c3451f3892276a717c.png)

![](img/b7b46b5901f8ab4bd352b702c623473a.png)

![](img/8c07a898478697c0ef8be5929ea331a0.png)

随后我们进入到炼丹的主界面

![](img/18ad8d580b6805af978bbe16744328d7.png)

可能很多小伙伴看到之后和我的第一反应是一样的，什么？这是什么东西？我们应该怎么用？和视频中的差距也太大了吧？大家别急，我们星球的大佬虎哥非常及时的给我们出了一份保姆级的教程，大家可以去看一下：

![](img/b21827a945194eb2981d85b0a42d5910.png)

![](img/fcee0829324623749a064c7b93fc0648.png)

（评论真的是很贴切，救命了，哈哈）

有了这么详细的教程，那模型的炼制也就变的很简单了，准备好素材，耐心等待就行了。

在这里我要强调一下，素材的准备是非常重要的，我在炼制第一个模型的时候，因为素材的原因，起码我认为是失败了。

![](img/f9052bbe6bf692b900aff5e124d2137c.png)

（失败的素材，在同一个场景，同一件衣服下，拍了多张不同角度的照片）

后续换了素材后，按照虎哥的教程开始炼制lora模型、同时根据SOP的内容进行一步一步的操作，没有遇到其它的问题，下面直接交作业：

![](img/bdde9867c7f6b06a2e5fa918ad07198d.png)

![](img/33c9a843fb91125da94da6e7a601ca83.png)

![](img/5f538535100addfb3f4ef5254936be82.png)

（真的很像！！！！！）

### 3.2.3插件换脸法

插件换脸法是我认为这几种方法中速度最快，效率最高的，非常适合发朋友圈或者做引流，此处按照视频教程操作即可，没有遇到问题，直接输出作业：

![](img/7378eab341e364ee9c995921ada4f1db.png)

![](img/d1993907fd51042b8c39f9df7ad101a8.png)

![](img/ae464e203d541eeb374e2d8098a7be81.png)

![](img/a88d4327ac7699a97d09bf675cb701b4.png)

![](img/b960670b88c51253e0b90ee93eb49019.png)

![](img/ce102b69205fbe497edf1fb950acc995.png)

# 四、关于变现

东子老师SOP中关于变现的教程简直可以说是嚼碎了喂到嘴里，我相信按照教程进行操作，变现产生收益完全不是问题，因为上周因为主业的原因，实在是没时间进行变现方面的实操，但是抽空在车友群里帮朋友本人和孩子们简单的做了几张图，反馈都非常不错，相信如果发到朋友圈或者是接单变现肯定不成问题：

![](img/7a2261b3341365d710a1fb68956210ca.png)

![](img/24e6814ffc7d57e577ca439a4379a759.png)

![](img/b672446a39efc1bcd6741e373e3c5b75.png)

![](img/0f62f5e3256cf40f2fb31d967c1df519.png)

![](img/b79a6721d0bee43d7643cabf9e64fe0b.png)

![](img/26313e9c3143f1692399f4a9f12886a4.png)

![](img/f44b36cb5c801882c5ee5a427be77e78.png)

![](img/1a0d58ad051ce1bcd55dfae6c14ec53a.png)

# 五、感谢

在此非常感谢洋哥、东子等一系列大佬们的利他精神，把价值这么高的SOP免费分享给大家，让我们这种普通小白能够有接触AI、了解AI、学习AI甚至通过AI变现的机会；

其次非常感谢我们“写真快闪活动营05群”中“虎哥”、“许月|AI四时”、“如今RujinY”三位教练，无论何时，都在耐心的给我们解答过程中遇见的任何问题，非常感谢！

![](img/7cc588f7b170453d3c5f9c606329c2ad.png)

![](img/02e74ff64496d9995fdfe22a14e9df10.png)

![](img/20da7f71befced9d15fcca9f86baed64.png)

![](img/76fa8641eb6c55e6e22c051194041c28.png)