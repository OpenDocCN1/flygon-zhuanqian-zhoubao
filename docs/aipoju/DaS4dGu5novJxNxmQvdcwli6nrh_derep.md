# AI赛博机车训练营实操手册

> 来源：https://ry5hwpuf7b.feishu.cn/docx/DaS4dGu5novJxNxmQvdcwli6nrh

想从零起步做AI赛博机车账号？这份手册把学习资源和实操问题全部梳理清楚，助你快速避坑、高效出图、顺利变现。

学习端涵盖资料、视频课程、网盘资源与学习路线；实战端围绕账号、出图、内容、引流、变现及SD部署六大核心问题展开。

## 1. 资料参考

Stable Diffusion基础：《Stable Diffusion终极宝典》

ControlNet基础：《ControlNet终极攻略》

AI赛博机车图文字教程：《AI赛博机车图异常值》

## 2. 视频课程

![](img/117b50cf13e2a6d5a603ab71c91a6673.png)

[AI赛博教程第一课.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Bo36bSfHboq1fyxRyTVcEKaKnSe)

第一课要点：完整流程演示 + 宽高比插件安装 + 高清图片拆解（这部分非常重要，未观看者请务必补看）

![](img/2695aae4c5d0a570ee6102fecd1d458c.png)

[AI赛博教程第二课.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/I4I7bL5sXoeLqaxJ4rwcO8t2nsh)

第二课要点：PNG信息提取 + 提示词讲解 + 爆款内容分析 + 图片素材获取 + 创新思路构思（本课程关键，请重点学习）

![](img/d8790ef9c99a25da1726a6f1804565ee.png)

[AI赛博教程第三课.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Sln2bbMEloRSGVx2E9gcjH0XnIf)

第三课要点：如何制作200分内容！（本课对现有出图风格进行迭代，强烈建议观看）

后续课程持续更新中…

## 3. 网盘资源

百度云网盘提供大模型与ControlNet模型下载：

链接：https://pan.baidu.com/s/1baNTCe9wGEN0sHYPvRabmA?pwd=wdz6

提取码：wdz6

## 4. 学习路线图

## 一、账号问题

### 1. 老账号能否使用？新号需要养号吗？以前发过视频有没有影响？旧视频是删除还是隐藏？

只要账号没有违规记录，无论新号还是旧号都可以正常发布，大概率不会出现问题。就算出现异常，换个新号重新发布即可解决。

请记住，我们是要做半个月以上、产出十到二十期视频的长期项目。在内容质量过关的前提下，一个账号不可能完全没有数据。如果发布十条左右内容，播放量仍在个位数或两位数徘徊，那大概率是账号问题，此时可以弃用旧号，删除或隐藏原视频后，用新号重新发布。

绝大多数数据不佳的原因并非账号本身，而是内容质量问题——需要从观众角度判断，这段内容是否真的值得观看。

全新注册的账号可以简单养号：使用正常流量模式，刷一两天抖音，让账号看起来像真实用户。

之前发布的无关视频，可以选择隐藏或删除，保留也不算大问题，但隐藏能让主页定位更清晰。

### 2. 账号主页如何包装？

可参考破局圈友【刘驴】团队的主页设计。

![](img/5bad6e46988f0e2a5296af320056c1a0.png)

![](img/0c263208e0c5ec6c9bbd9a3fa179eef0.png)

- 头像元素简洁，确保缩略图状态下依然清晰可辨。
- 壁纸需保证清晰度。
- 账号名称避免过于商业化。
- 简介参考示例：

⭐️AI探索家｜机车爱好者

🉑️制作｜学习｜合作

### 3. 视频需要同步到哪些平台？

抖音、小红书、视频号是比较合适的三个平台。建议选择一个平台专心运营，其他平台作为同步分发渠道，不必投入过多精力。

### 4. 发布后多久会有流量？

不要过度纠结前一两期的流量数据。建议每天发布3-5期，先积累十期内容，再过几天整体评估。把精力放在提升内容质量上，才是最重要的。

## 二、出图问题

### 1. 是否直接照抄关键词、大模型和ControlNet就可以？

并不是的。提供的资料主要是为了快速入门，让你先跑出AI赛博风格。由于每张原图都不一样，若想生成真正出色、适配的赛博机车图，必须自行多次测试。

不同的关键词、大模型和ControlNet组合会产生不同效果，只有亲自尝试，才能深刻理解各参数的差异，进而进行更好的风格迭代。

### 2. 该用文生图还是图生图？

两种方式都可以，建议全部尝试一遍。

### 3. 生成的图片与上传原图毫无关联，且ControlNet无法使用？

![](img/4bcb4af68ccacdd61a0cf942939a17d0.png)

虽已安装ControlNet，但未安装对应模型。需要将ControlNet模型及预处理器全部下载安装。

### 4. Lora如何使用？

![](img/7f37175dfafbddb5d63b76ac699cb86a.png)

- 将Lora文件放入指定文件夹。
- 在Web UI界面点击对应小图标。

![](img/f1dff426035e5228e2eae66fee489c26.png)

- 点击刷新即可启用。

![](img/f990f76ae1fa7c7add27b5d4ecbe2587.png)

提示词格式示例：<lora:GlowingRunesAIv4:1>

该数值可调整，效果过强可改为0.5，效果偏弱可调至1.3，例如：<lora:GlowingRunesAIv4:1.3>

### 5. 生成的头盔图出现露脸情况怎么办？

尝试在提示词中加入“头盔护目镜”相关关键词。

## 三、内容问题

### 1. 什么样的内容算好内容？

### 2. 如何挑选素材？

### 3. 为什么【一秒出镜】剪映模板会自动生成漫画风？

因为“秒出镜”系列模板有多种版本，其中部分模板绑定了“AI生成功能”，会自动将画面转换为机甲漫画风格。只需选择未带“AI生成”标签的模板即可正常使用。

### 4. 剪映模板已能一键生成，这个项目是否已没有门槛？

并非如此。实际使用剪映生成后，你会发现输出效果粗糙，远未达到内容制作标准，用户也不会为此付费。建议将原图、剪映效果与SD输出结果做对比，差异一目了然。

![](img/729642feb05583edc4cda74df052695b.png)

![](img/e442ce327a5e2bfdf04e1b7b25e72901.png)

![](img/b848245cedb9c22956163fbe292b4de6.png)

### 5. 有推荐的剪映模板吗？

① 一秒出镜全框版

> 剪映，轻而易剪新的故事 夏天和你｜#玩法 #界面 https://lv.ulikecam.com/activity/lv/sharevideo?template_id=7249025953911950604&sec_uid=MS4wLjABAAAAkR2OxCv1nxHPiWsHeci6Brf9-TtY-c6u8OWMxDQFcNt34oN_-AaRoEuO1LEdjdaY 复制此链接，打开【剪映】，热门视频抢先剪

② 一秒出镜小框版

> 剪映，轻而易剪导入两张同场景照片，第一张可以是一个人，第二张两个人｜#一秒出镜挑战 #卡点 https://lv.ulikecam.com/activity/lv/sharevideo?template_id=7053036033767640331&sec_uid=MS4wLjABAAAAkR2OxCv1nxHPiWsHeci6Brf9-TtY-c6u8OWMxDQFcNt34oN_-AaRoEuO1LEdjdaY 复制此链接，打开【剪映】，热门视频抢先剪

③ 压迫感拉镜横屏版

> 剪映，轻而易剪女子桀骜起来 亦可扫六合 主天下 | 犯我中华者虽远必诛#压迫感 #关键帧 #卡点 #滤镜 https://lv.ulikecam.com/activity/lv/sharevideo?template_id=7235896419435957564&sec_uid=MS4wLjABAAAAkR2OxCv1nxHPiWsHeci6Brf9-TtY-c6u8OWMxDQFcNt34oN_-AaRoEuO1LEdjdaY 复制此链接，打开【剪映】，热门视频抢先剪

④ 压迫感拉镜竖屏版

> 剪映，轻而易剪可惜梅花各心事 南枝向暖北枝寒 | 关键帧拉镜#王者 #滤镜 #王者荣耀 #关键帧 #压迫感 https://lv.ulikecam.com/activity/lv/sharevideo?template_id=7235264616488553785&sec_uid=MS4wLjABAAAAkR2OxCv1nxHPiWsHeci6Brf9-TtY-c6u8OWMxDQFcNt34oN_-AaRoEuO1LEdjdaY 复制此链接，打开【剪映】，热门视频抢先剪

### 6. 如何在抖音、小红书无水印下载视频或图文？

在微信搜索小程序“去水印助手无损”，每天观看一次广告即可无限次下载。如有其他好用工具，欢迎分享推荐。

## 四、引流问题

### 1. 引流方式有哪些？

注意！

1）群聊引流

抖音和小红书均可建立群聊，通过群公告、群消息或小卡片进行引流。

抖音群聊可在直播过程中创建一次，但需实名认证，且账号粉丝数达到一万后才能在主页显示。

小红书群聊创建方式：点击底部“消息”，右上角“＋”号即可建群。

![](img/0b4e441d03cc67ce423a75f5923ce367.png)

2）简介小号引流

在主账号简介中@小号账号，由小号置顶包含联系方式的图文。

![](img/df485634bb1adaab144a445ebce13c0e.png)

![](img/046557c9fee48cc749b8697e5458281f.png)

3）直播引流

直播间现场制作图片，有观众时可引导其加入粉丝群并发送图片，当场生成。

定价策略可为：第一单免费，第二单收费；或者第一单免费，获取高清原图需加V进入私域。

注意确认电脑配置能否支撑“直播+SD生图”的并发需求。

![](img/ef8e4d53d3693828e9265f621164381e.png)

### 2. 引流话术参考

① 可参考破局圈友【大东】的表述，既不冒犯客户，又清晰传达付费意向。

> 不过引流渠道建议多样化，直接在公开场合发微信风险较大。

![](img/ff788029bd8d2ac1c4477bc7fcb5f0cb.png)

② 圈友【sky陈天】提供的话术，将情况说明得比较清楚。

> 此类发图方式更易促成交易，但也更容易被平台检测到。初期小规模引流可行，后期建议采用更隐蔽的方式。

![](img/fb838637cc740552e3691b062f1b28d8.png)

## 五、变现问题

### 1. 如何制定合理定价？

若你的视频流量大、出图质量高、已建立个人信任度，定价可以相对较高，因为你拥有议价权，即使每张99元也会有客户买单。

如果你仍处于起号初期，可以尝试多种探索性方案。目前已有以下思路：

① AI生成数量有限，每人限量赠送一张，需更多可收取19.9元定制。

② 免费排队制作，支付18.88元可插队优先生成。

③ 免费提供模糊图（可称因平台压缩所致），若需高清原图，引导加V进入私域，后续再进行营销转化。

④ 与机车领域博主合作，由你提供图片，对方发布共创视频并带上你，以此获取流量。

核心仍在于打造爆款内容，爆款一旦诞生，需求自然随之而来，届时可自由选择合适的变现路径。

### 2. 如何实现超预期交付？MJ机车图案例

小米依靠口碑起家，雷军在其著作中提到：“用户看重的并非性价比，而是超预期体验。”

很多人认为好产品会有口碑、廉价产品会有口碑、又好又便宜的产品才会有口碑。若你如此理解，可能会事与愿违，付出却无回报。究竟什么样的产品才会产生口碑？关键在于“超越用户预期”，让客户获得超过心理预期的价值，才会催生真正的口碑传播。

同理，我们的AI赛博机车项目虽小，却已经跑通了一套从公域内容流量、引流转化到私域销售的完整闭环，这已具备商业模式雏形。接下来无非是更换更高客单价的产品，或采用更高效的流量打法。

因此，我们来思考如何为AI赛博机车项目做到超预期交付。对客户来说，若超出预期，他可能会复购，并将你推荐给朋友。一名公域流量用户转化为私域客户后，可能会带来两到三个潜在私域客户，让大家慢慢体会商业的魅力。

此处可使用Midjourney工具。MJ的特点是简单高效，只需输入提示词即可输出精美图片，无需像Stable Diffusion那样处理大模型、ControlNet等复杂设置。

设想这样一个场景：

你为客户完成SD图片定制，客户本已满意收货，这时你再额外赠送一张专属的MJ二次元画风机车头像——可爱又酷炫，客户必定会非常开心。

即便你之前交付的SD图客户并不特别满意，经过这一系列操作，客户也会觉得你非常真诚，进而帮你打造良好口碑。

关于MJ的具体使用方法，此处不展开，可参考我之前的文章或在网上搜索。

我直接提供拆解好的提示词，大家只需根据客户图片进行描述，翻译成英文后替换即可。

**关键词拆解示例：**

A little boy wears a helmet on his head and rides a motorcycle,Cute,handsome,full body, anime style, chibi,motion blur, cyberpunk,the best quality --niji 5 --s 200

> 一个小男孩头上戴着头盔，骑着摩托车，可爱，帅气，全身，动漫风格，赤壁，运动模糊，赛博朋克，最好的质量--niji 5 --s 200

加粗部分可随意替换。

![](img/504ec4fa3147ad60983772a87bc2cf8d.png)

![](img/c81e346806794e9bc044039d74d13f58.png)

![](img/b6f1dd13e54375c174d05fd3b63ba106.png)

**横向思考示例：**

A girl in a black jacket and a helmet rides a pink motorcycle,cute,handsome,full body, anime style, chibi,motion blur, cyberpunk,the best quality --niji 5 --s 200

> 穿着黑色夹克和头盔的女孩骑着粉色摩托车，可爱，帅气，全身，动漫风格，赤壁，运动模糊，赛博朋克，最好的品质--niji 5 --s 200

![](img/c29da4d6c66606a08d30055d8b13ee8c.png)

![](img/6447dcaa874ccd67f6e6255ee892e894.png)

![](img/89b197c334260709f70f6ffce76fd84b.png)

![](img/716289705fd7862f7611ccd8eaca4dfc.png)

## 六、SD问题

### 1. A卡、Mac系统或电脑配置低，如何通过云部署使用SD？

可参考小潘老师最新文章——《使用AutoDL镜像配置AI赛博朋克出图环境》。

链接：https://articles.zsxq.com/id_k49zpbq9db5v.html

云平台用户均可查阅该文章。

破局俱乐部【小潘】的零基础搭建Stable Diffusion云平台教程：

https://articles.zsxq.com/id_hctce3ujh0rv.html

https://articles.zsxq.com/id_5lugofq6vaua.html

### 2. Stable Diffusion如何安装？

① 可阅读我的相关文章学习，也可通过搜索引擎查找解决方案。

② 若使用A卡、Mac系统或电脑配置偏低，可考虑使用AutoDL云平台操作SD。

### 3. 大模型如何安装？

这里的SD根目录指的就是你下载并存放SD程序的那个文件夹。

![](img/5d88ada3f3e1a5afdf886382d3d74d8a.png)

### 4. 宽高比插件如何安装？

![](img/d47b6e403a9a1684c8f58f00f2b54685.png)

① 找到【扩展】选项

② 点击加载扩展列表

③ 搜索【Aspect】

④ 安装【Aspect Ratio Helper】

云平台用户也可自行安装。

https://github.com/thomasasfk/sd-webui-aspect-ratio-helper.git

### 5. ControlNet如何安装？

可参考《ControlNet终极攻略》：

https://ry5hwpuf7b.feishu.cn/docx/NeqIdWC9PovqQ6xruAJcErqHnxc

ControlNet教程详见该文章。

① 下载预处理器

从网盘下载《1.预处理器》文件夹，其中包含“downloads”文件夹。

将整个文件夹复制到SD目录下：

SD文件 > extensions > sd-webui-controlnet > annotator

![](img/f70fd6478e25ce5428eb429c4f601b01.png)

② 下载模型

从网盘下载《2.模型》文件夹，其中包含14个模型。

将这些模型复制到SD目录下：

SD文件 > models > ControlNet

![](img/975141ad26484893be642815b7aa5307.png)

## 七、结语

以上就是本篇手册的全部内容，希望对你有所帮助。

想入门AI？关注吴东子AI

对人工智能感兴趣的朋友，欢迎关注我的公众号“吴东子AI”，也欢迎把这个消息分享给身边想学AI技术的朋友。

号内汇集了我之前发布的全部文章，并且会持续更新实用的AI实操干货教程。

我是吴东子，一直用通俗易懂的大白话，拆解可以直接上手操作的AI内容。咱们下期文章见！