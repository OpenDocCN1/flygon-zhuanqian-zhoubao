# 阿里夸克“造点”平台首发！ Wan2.5+MJ7 测试效果简直绝了！

> 来源：[https://jrnoijjrwm.feishu.cn/docx/HVbsdMzIQoCB8YxYa2scfm10nZd](https://jrnoijjrwm.feishu.cn/docx/HVbsdMzIQoCB8YxYa2scfm10nZd)

> 我是行者，AIP 定位是 AI 视频（绘画双定位）。2 月份新榜公众号 AI 自媒体第四，北京国际电影节 AIGC 获奖者，公众号行者AI视频主理人！

小伙伴们，最近 AI 圈又出王炸！

夸克今天有大动作！他们新推出了个叫“造点”的AI创作平台，功能很全，直接把MJ V7给整合进去了。更厉害的是，连今天早上才新鲜出炉的Wan2.5，它也立马就给接上了！这速度，真是太热乎啊！

先说一下阿里云刚发布的 Wan2.5 模型：

> Wan2.5 视频生成模型，支持音视频同步生成！生成出来的 10 秒高清视频里，兼容多人对话、ASMR、背景音效和配乐，声音画面配合得很到位。

![](img/1dbe734a0f5c4bc02d7dc51f4ffd832f.png)

[31f4320224f343f3b1c06be5c0e32c1319d8_with_out_logo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HVYjba2oyo7LHnxGDVaceAdTnAc)

而且在人物保持一致、语义理解、切换不同风格这些关键能力上，也都比之前进步不少。

![](img/21aa3ff5aee5ad5de68804a867442433.png)

图片生成，用的则是审美很在线的 Midjourney V7 模型，成品质感相当不错。主体参考、风格一致性、Sref 等招牌功能一个不少。

之前很多小伙伴想用 MJ 却因为网络或者付费问题一直没试过，现在机会来了——不用科学上网，界面还是全中文的，操作起来特别友好！

![](img/31ca89f5be488a00e89bbb8f22167b12.png)

另外还有个好消息：从现在到 30 号，Wan2.5 新上线有 7 天免费体验机会。大家可以直接访问 zaodian.quark.cn，在夸克”造点“AI网页端找到”AI 生图“、”AI 生视频“入口，马上就能动手玩起来啦！

**附上：夸克创作者手册**：[《夸克造点 AI 应用手册》](https://alidocs.dingtalk.com/i/nodes/ydxXB52LJqLLqBLyS3QnMydbVqjMp697?utm_scene=person_space)

# 一、Wan2.5 视频

Wan2.5 生成视频，可以说是行者现在使用过效果最好的视频模型了。

行者本次评测的所有图片，都是先用夸克”造点“AI的 MJ7 生成图片（在下面的出图测试有完整的绘画提示词）。

![](img/8e94b5b553f208dbb439cea3b8572f68.png)

### 一）音视频同步

声音画面一起搞定！这个功能厉害在，它不光能生成视频，还能同时把匹配的声音也做出来，音视频同步生成。

生成的声音效果很逼真，比如多人说话声、让人放松的 ASMR、各种音效，还有背景音乐。语言上中文、英文等都能支持。

还有个实用的“通用音频驱动”功能。

简单说就是，不管你用文字还是图片来生成视频，都能额外传一段音频作为参考。模型就会根据你给的提示词或首帧图片，再配合这段音频的节奏和风格，来生成视频内容。

![](img/eb3c1557fb3dbf61ba8567c89869cae5.png)

这效果可以啊！

我试了个《海贼王》的场景：在海面上，路飞开心地唱歌，娜美挽着路飞的手。

> 提示词：中景正面固定镜头，海面上草帽男与橙发女在船上，男孩在唱歌，两人表情兴奋，高举手臂，船身随浪晃动。

![](img/83ac7d66b5dfafa4fde3beb590bb690a.png)

[91dcb61a84f442599a3ed9e2d13d3e5649ee_with_out_logo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZMHHbpqB6oyiAuxFessc62xinSf)

出来的视频是 1080P 高清画质的，人物动作、表情生动，路飞唱歌的口型都对得上！再加上上传的动画原声音乐，整个氛围感直接拉满，融合得超级棒。

第二个测试我选了白雪公主和七个小矮人。传统 AI 视频通常是让人物动起来，再加一些音效。但 WAN2.5 可真厉害，它直接能让白雪公主开口唱起歌来，感觉人物一下子就活过来了！

![](img/eec70e80ad56987ad818795292c35211.png)

> 提示词：中景正面固定镜头，雪地森林里女孩子穿蓝裙，七个小人围绕，表情欢快，女孩在唱歌，小人们或笑或动似在互动。

![](img/d04b2832b6a013b5d2d7329331b626e4.png)

[31f4320224f343f3b1c06be5c0e32c1319d8_with_out_logo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EpSQbG1jUoLus7xybdVcjPsZnrh)

下面附上官方的声音提示词指南：

**声音公式**基于 Wan2.5 模型原生音频能力，增加对人声、音效与背景音乐的描述，提高声音控制能力。

**提示词 ****= ****主体**** ****+ ****场景 ****+ ****运动 **+ 声音描述（人声/音效/背景音乐）

**声音描述：**声音描述是视频中声音要素及其随时间变化的描述，用来指导声音内容和声音氛围，使其与画面叙事精准配合，主要包括人声、音效、BGM 三类。

**人声 = “输入角色的说话内容” + 情绪** + 语调 + 语速 + 音色 + 口音

示例：一个男人在讲脱口秀，他说道："人脸识别最大的问题不是技术，而是我刚睡醒的脸"，语气轻松，语速适中，声音清亮，美式英文。

音效 = 音源材质 + 行为 + 环境音

示例：一个玻璃小球从桌面掉在木质地面上，发出“砰”的声音，室内安静环境。

背景音乐 = 背景音乐/配乐 + 风格

示例：雨夜，阴森窄小的走廊，尽头有一扇窗户，配有悬疑风格背景音乐。

### 二）图生视频

行者是可灵、即梦、Vidu 的年卡会员，每一次 AI 视频的进化，都给了创造者还大的惊喜。

![](img/3bf8be2a45d2e25c8709c0634020982c.png)

> 来，看看我。

镜头感十足，连音效都自带，是不是很带感？

> 提示词：近景，正面视角，固定镜头。画面：蓝调烟雾场景中，白衣古装女子戴银饰、白花。表情：魅惑。动作：手指向前方，衣袂轻动。提炼文字：近景正面固定镜头，蓝调烟雾场景中白衣古装女子戴银饰、白花，表情魅惑，手指向前方且衣袂轻动。

![](img/50d806b275629969ec6b47cccd67530b.png)

[c3f3f7034a0949f4bad8da7e513224a46674_with_out_logo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Fi7mbtJm5oWHhuxeww8cSPVanMX)

我把夸克”造点“AI的生成的‘银月 COS’美照图生视频，人物动态俏皮，眼神特别有魅力，而且视频还配了很搭的可爱音效，整体效果非常棒。

> 提示词：近景，正面视角，固定镜头。画面：古风场景中，猫耳女子着白衣，戴银饰。表情：魅惑。动作：轻抬手臂，耳尖微动。提炼文字：近景正面固定镜头，古风场景中猫耳女子着白衣、戴银饰，表情魅惑，轻抬手臂且耳尖微动

![](img/48d14438b32b1b530aecffc5cf68f641.png)

[d29f01dd120d4a659c834948aabb26eded7c_with_out_logo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZnKbbU8ZxoaqAlx7O5ZcuY8onqc)

### 三）首尾帧

造点，同时也支持首尾帧，上传 2 张图，自动生成一段视频。

![](img/c7d2d0861cf5b8c224a74360d221b50f.png)

[小王子合集.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FZUJbhwg6oHS33xdgdeckAhdn6e)

这个视频是行者用下面 3 张图，做了 2 个首尾帧拼接起来的。

![](img/ffada3b9fe9bc7eb54e218bfe62507c3.png)

使用通义万相 2.2 视频模型，分别上传首帧和尾帧，提示词很关键，尽量把转场和镜头效果写清楚。

![](img/7a6c0e0b91da8e4d68cdab2f44b610f0.png)

```
提示词：摄像机从起始帧中玫瑰的近景开始，沿着一道平滑的弧线向后、向上方拉远。在镜头移动的过程中，整个写实的世界开始解构：广袤的异星地表从画面边缘开始碎裂成发光的粒子并消散在太空中，地面迅速向中心收缩，最终只留下玫瑰根部那一小块土地，形成一颗独立的微型行星。与此同时，天空中真实的云层和星体也随之液化，像湿润的油彩一样被一股无形的力量搅动、融合，重新“绘制”成结束帧中那片色彩浓郁、笔触奔放的星云。当镜头拉远到结束帧的全景位置并缓缓停止时，我们看到小男孩正坐在那颗星球上，他伸出手，轻轻握住了那朵自始至终都作为画面中心的玫瑰
```

然后再把第二个首尾帧做好，把次图作为首帧，尾图作为尾帧。

![](img/aa7834b75854c6453b8c854a37c809f1.png)

第二组同样是使用夸克”造点“AI的生图的。

用了两个 Sref 风格代码出的图，我衔接起来做了首尾帧。

![](img/383f482df252a82e61261f7a7447271f.png)

```
提示词：摄像机保持固定机位，起始帧中背景墙上那些糖果般色彩斑斓的花朵开始“融化”，它们鲜艳的色素仿佛液化成了水彩颜料，缓缓地沿着花瓣向下流淌、滴落，最终在画面底部消散。随着色彩的褪去，花朵原本柔软梦幻的形态也随之重塑，凝固成结束帧中那些轮廓分明、层层叠叠的白色纸艺玫瑰。这股“去色”浪潮同样作用于女主角身上，她身上的蕾丝短上衣的纹理开始向下生长和蔓延，如同藤蔓般重新编织，最终构成了结束帧中那件完整的、带有复杂刺绣的婚纱。在此过程中，她缓缓地抬起低垂的头，将目光投向侧方，发型也同步地盘成一个优雅的发髻，当最后一抹色彩从画面中流失殆尽时，整个场景的灯光也由温暖柔和转为清冷典雅，完成了整个演变。
```

![](img/64ccecd700064c166054cc660c0ea06b.png)

[女孩.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VuVDbkB4koDsxBxaQ85ceR31nAd)

### 四）ASMR 治愈视频

没想到吧，AI ASMR 治愈视频都能生成，直接用文字描述就能做。

对于平时压力大、睡不好的年轻人来说，ASMR 是很受欢迎的放松方式，平台上这类内容需求很大。

> 提示词：Hyperrealistic photo。 A bed is floating on a vast sea of fluffy clouds at sunset. Floating castles can be seen in the distant clouds. A woman in a long white dress is walking towards the bed.The woman lies down on the cloud bed and then snuggles cozily under a duvet made of clouds, as a rainbow appears in the sky

![](img/ebdfd42fb49a4703205724932eabca6b.png)

[0cc632b7dad24ade97a2254606b039288a1a_with_out_logo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/LRkJbX9a4o9YDwxMYJLc1R50nXe)

# 二、MJ 生图体验

在 AI 生图领域，MJ 的地位不可替代，MJ 特有的美学效果，能帮助创作者突破了想象力的天花板，行者自己也是连续几年的 30 美刀包年会员了。

在夸克生图中，使用 Midjourney 的书写风格，一样的出大片：

> 接下来，行者从人像写实、国风、CG 风格、动漫、二次元、卡通、手办等各场景，进行实测。

## 一）实测场景

#### 写实

首先是 MJ 最突出的人像、真实感。我们输入一个真人肖像提示词：

> 提示词：真人写真，中国古风。微笑迷人。一位绝色美人，美人白梦妍，玉骨冰肌，眼睛宛若秋水一般，清澈、明亮，肌肤胜雪，黑发，绝美的容貌，完美的身材，黄色丝绸绣花紧身色旗袍，金丝刺绣，北京红墙背景，有绿植投影，朦胧美，高清质量

>

这质感真的无差别了。

![](img/fa807be86d7e3f0f058d65d49c0892ce.png)

试一下国外模特：

> 提示词：一张 INS 风格图片，画面中央是一位身穿红蓝色超人制服的金发女模特，制服上衣凸显出她明显的腹肌线条，下身搭配灰色短裤，展示出强壮的双腿。她将金色长发扎成辫子垂在肩后，自信地行走在纽约市的街道上。背景是典型的美国都市景观，现代建筑与街道交织，充满活力。整体风格写实，色彩鲜明，具有社交媒体视频的生动质感

![](img/f55e26db252707a762f17a8b6c5bd9a9.png)

#### 国风

接着试下国风元素，汉服、珠宝，刺绣。这种效果真的很出彩。

> 提示词：超写实电影级照片，一位极其美丽的年轻中国女性，身穿一套精致的、白色的、带有华丽银色刺绣和配饰的古代神话服饰。她梳着复杂的发髻，上面装饰着华丽的白色花朵和珠宝。她正处于一个神秘、充满薄雾的黑暗环境中，背景是模糊的、蓝色的光晕。她直视着镜头，表情平静而神秘。氛围感十足，充满仙气和魔法气息，8K，超高细节。她俏皮地用手指指向镜头，她的动作充满了喜悦和活力。

![](img/16df239caf415657d4a50e18b96b143b.png)

侠女画面：

> 提示词：一位身姿挺拔的女武者，身着深红色练功上衣与层叠飘动的黑色纹饰长裙，裙摆饰有精细图案，腰佩双剑鞘，整体造型灵感来自传统中国武侠服饰。她在满月下进行倒立练剑，位于古洛阳夜晚的染坊旁露天练武场上，汗水闪烁滴落于柔软泥地中。画面具有电影蒙太奇般的氛围，薄雾轻缭，月光勾勒出强烈的轮廓光与阴影对比，衣袂翻飞如武者之舞。视觉风格借鉴张艺谋与徐克武侠电影的强烈戏剧美感，4K 超高清画质，细节极其丰富，仿佛使用索尼α7R IV 与 50mm f/1.2 镜头拍摄。

![](img/c17fff37a7843a430ef61a32f27d4b2a.png)

#### CG 画风

「薇尔莉特 紫罗兰永恒花园」，是很多人最喜欢的二次元人物了，我们试下 CG 的风格出图：

> 薇尔莉特置身于一幅细节惊人的 3D 渲染游戏场景中，风格超现实且宏大。她优雅地立于富丽堂皇的哥特风环境中，身着一件精致繁复、饰有蕾丝与褶边的哥特式长裙。 cinematic 灯光柔和地照亮她，衬托出她流泻的金色长发和深邃的蓝眼睛，略带忧郁的典雅表情与戴着手套的机械双手形成微妙对比。背景中宏伟的建筑充满巴洛克美学，饰有华丽雕刻与细腻纹理，整体氛围梦幻而优雅，真实的光影与高质量渲染增强了画面的戏剧感和沉浸感。

![](img/67f5e34631fa4ebf5db782282989193b.png)

#### 创意设计

在创意设计上，对网页设计师，美术设计师的帮助也很大，轻松就能出精美设计图。

> 英文：Tablet screen displaying a 3D illustration of skin layers labeled with words: "stress"， "self-esteem"， "guilt"。 A woman’s hand points at the screen. Background: clean white table, blue-gray soft tones, clinical but aesthetic. Dreamy soft lighting, magical realism, hyperrealistic skin texture, whimsical editorial vibe, luxurious and ethereal atmosphere, shallow depth of field, soft focus background, ultra-detailed, high-fashion beauty concept

> 中文：平板屏幕上显示着一幅皮肤层的 3D 示意图，一只女性的手正指向屏幕。背景为洁净的白色桌面和蓝灰色柔和色调，兼具临床感与美学观感。梦幻般的柔光，魔幻现实主义风格，超写实的肌肤纹理，充满奇思的编辑氛围，奢华而空灵的气氛，浅景深使背景虚化柔和，整体细节极致，呈现高端时尚的美妆概念。

![](img/03439748e9d9aaa75f8c323c9cd95aa7.png)

> 提示词：一名孤独的宇航员站立在深空中发光的蓝色网格上，面向一道冲天耸立的巨大光柱，背景中繁星与星系闪烁，附近有两艘科幻风飞行器，左侧是一颗巨大的发光行星。画面充满霓虹光影和合成波风格，呈现 1980 年代复古未来科幻艺术感，采用电影级广角镜头，整体氛围梦幻而宏大。

![](img/7eb3b93d48926f9c2b5b996fc409954d.png)

#### 动漫 IP

七龙珠里的孙悟空，从小猴子变成宇宙第一，每一次成长都不容易。

> 动漫风格，《Dragon Ball》官方海报重设计版，孙悟空带着开心表情，做出动态战斗姿势，背景简约干净，采用漫画封面式布局，整体构图大胆时尚，色彩鲜明饱满，搭配影院级光影和精细细节，呈现现代流线型设计，高细节 8K 画质。

![](img/c38aba09088f5ec75e99e5b5f29c5e6d.png)

海贼王，不管是动漫还是漫改真实，都很受欢迎。

此生不悔入海贼，来世愿做船上人！我愿用整个青春来等路飞登王！

> 提示词：photorealistic photo of a 19-year-old Japanese teenager， cosplaying as Monkey D。 Luffy from One Piece. He has messy black hair, a small scar under his left eye, and a large X-shaped scar on his chest. He has a lean, muscular build with six-pack abs. He is wearing his iconic straw hat, an open red long-sleeve cardigan, yellow cuffed shorts, and a purple sash. He is standing on a tropical beach with turquoise ocean and palm trees in the background. He looks directly at the camera with a confident yet innocent smile. Cinematic lighting, 8k, hyper-detailed, shot on Canon EOS R5.4k,photorealistic, realistic lighting,Hyper-real

![](img/c56a96f8926f7a29e512bedb8b9a2435.png)

海贼王动漫版：

> An animated scene with Luffy and Nami from One Piece on a grand adventure, brimming with excitement and the spirit of exploration. Luffy, with his iconic straw hat and infectious grin, is stretching his arm out wide towards the horizon, showcasing his unique abilities. Beside him, Nami is consulting a nautical map, her orange hair flowing in the ocean breeze, a look of keen intelligence and curiosity on her face. They are on the deck of the Thousand Sunny, which is bursting through the waves of a crystal blue sea under a bright, sunny sky.

![](img/47cd4e338d7d32e4fee8ea708ce429b3.png)

#### 卡通

> 提示词：迪士尼风格，白雪公主和 7 个小矮人

卡通风格：

![](img/52fd88cfdf3ad29c445707cc6c2157d7.png)

真实风格：

![](img/ed6f635491789436fc0c3426b5e0eb4a.png)

#### 泡泡玛特

> 提示词：全新设计的泡泡玛特风格动画高清角色，类似 Labubu 但具有前所未见的独特造型，展现开心可爱的多样变化，形象生动、色彩鲜明，具备高清动画质感与潮流玩具气质。

这么可爱的娃娃，有没有治愈到你？

![](img/a5d86a55c12c5da36b5b9c7895e49e80.png)

## 二）特色功能说明

更难得的是，在产品设计上，生图界面，增加了不少体验更好的功能，比如智能提示润色功能、内置特征提示词。

实测下来，在交互体验设计，比 Midjourney 官网提升不少。

#### 智能润色

这个功能，是提示词优化，当我们输入了口语化的描述词后，可以让 AI 来帮我们润色。

![](img/2207524260967cacd3e4ab9a5265e2cf.png)

从生图对比可以看到，优化后的右侧图片，摄影感更强，人脸的细腻度更好。

![](img/2d8d5b2b9a195f6052395dd357d52c67.png)

#### 特征词

这个功能，大概意思是内置了很多人像的风格、光影、色彩提示词。

点击后选择我们要的元素，比如我选择了肖像精细，时尚摄影，梦幻效果，环境人像。

![](img/bb5f4a89358c71bc4bbcbf99e5eb7d93.png)

```
一位皮肤雪白、眼睛像星星一样明亮的超级美女站在北京紫禁城的红墙前。她穿着一件刺绣精美的传统旗袍。旗袍上的刺绣精致而生动，仿佛在讲述一个古老的故事。每一针每一线都显示出精湛的工艺。她的耳垂上挂着一对圆圆的珍珠耳环，在阳光下闪闪发光。她手腕上戴着一只精致的玉镯。碧绿的玉色如清泉，给她增添了一抹高贵和优雅。她的头发被小心地盘成一个经典的发髻，几缕头发垂在她的脸颊上，使她更加迷人。她手里拿着一把梅花折扇。扇骨细腻，扇面上的梅花栩栩如生，仿佛散发着淡淡的清香。紫禁城的红墙高大雄伟。朱红色的墙，经过岁月的洗礼，变得更加厚重和深刻。金色的瓦片在阳光下闪闪发光，像一片片闪闪发光的金子，与红色的墙壁形成鲜明的对比，构成了一幅宏伟的画面。美女微微侧过身去，用扇子捂着胸口，脸上带着淡淡的微笑。那微笑中既有对古建筑的敬畏，也有对传统文化的热爱。她优雅的姿态与紫禁城的雄伟相得益彰。她就像一个穿越时空的远古美人。整个场景充满了浓厚的历史韵味和艺术感染力。
```

优化过的提示词，明显增强了摄影感，还有光影效果。大家可以自行体验。

![](img/72cb5b3c916e6c51965aa5e9c440cb3b.png)

## 三）参考图说明

图像参考，对应了 MJ 官网的下面 3 个图片参考，分别是参考图片，参考风格，参考主体。

![](img/6424f65a944bdaad6f5817c4c7c32b7f.png)

MJ 官方的逻辑会有点绕，而且是全英文界面，夸克”造点“AI的这个操作界面还是很清晰的。

#### 智能参考

顾名思义，智能参考就是参考图片整体风格了，也就是垫图。

![](img/12046523ac9cc533816030f98c2b1329.png)

提示词太长了，我就不放了。上传参考图后参考人脸，生成了右侧的图片。

#### 主体参考

主体参考，就是参考人像特征，简单就是人脸、发型等。

参考主体后，生成的人物就跟上传的参考图很像了。

![](img/7d22f1a63a9e1f7070ce7444630e77b3.png)

#### 风格参考

接下来就是风格参考了，这个就比较有意思了，参考的是图片的风格。

比如，我上传的是一张唯美 CG 风格的图片。

![](img/baf1920096e48f258bd3bc0a602f9dd3.png)

构图参考提示词，画面风格参照参考图，下面这张图看着一目了然了。

![](img/3649232a6a3688d084ffd3647ca09f90.png)

## 四）美学控制

虽然是 MJ 老玩家了，但是「--exp」、「--stylize」 这些参数详解，不看教程还真记不住。

夸克的美学控制参数，有很详细的提示，用户能够快速理解这些参数的作用。

#### 风格化

名词解释：控制 Midjoumey 艺术风格的应用强度。数值越低，画面越贴近提示词；数值越高，画面艺术感越强。

![](img/17b4801db37d5828ae22cc25179d9f47.png)

> 提示词：采用极简平面设计与矢量艺术风格，结合喷漆艺术的彩色效果，描绘一位银色短发、戴眼镜、圆脸略带稚气的美丽女孩。她身穿黄黑色鲜明设计的制服，搭配带有创新齿轮图案的精致黑色长袜。画面具有概念艺术感，超高分辨率与复杂构图，色彩鲜艳、阴影真实，动态光线与细腻纹理展现精湛工艺，整体呈现大师级超写实质感。

大概了解了， 参数越高，出图的艺术风格感越强。

![](img/35d3faf1b7fa43abe20065a5b445de42.png)

#### 怪异化

名词解释：为图像增添超现实和“怪异”元素。数值越高，画面越奇特，适合实验性和先锋创作。

![](img/2dc4b3e287ca4c8a8145ced4fe854e81.png)

> 提示词：3D game illustration， Manga， Long shot， Full body-shot， panoramic view， The protagonist of"One Piece， " Nami， strong facial expression， intense emotional atmosphere， anime aesthetic， rendered in Octane， Three-quarter view， CG rendering， Unreal Engine 5， 32K， HDR， Wide shot， high detail， 3D rendering，UHD， 32k

这个就有点绕口了，我们来看下效果，感觉值越大的效果越好啊。

![](img/750b9851295962475a32837b5ae87780.png)

#### 多样化

名词解释：控制生成的四张图之间的差异程度。数值越低，四张图越相似；数值越高，四张图的构图和风格差异就越大，

![](img/f3dd06592630c438db9e580011cd3c51.png)

```
提示词：一幅高度精细、干净且现代感十足的漫画风格插画，描绘了一位身穿潮流街头服饰的美丽女孩。她自信地坐在施工中的摩天大楼边缘，双腿悬空，神情轻松又带一丝不羁，正用手机自拍。她身着紧身黑色打底裤、红白配色Air Jordan 1高帮运动鞋，搭配荧光粉Off-White上衣和时尚太阳镜，肩挎背包，强化了整体街头造型。画面背景呈现未完工的钢结构与远方城市天际线，凸显出高度与冒险感。色彩鲜明对比强烈，角色与服装细节描绘突出，采用清晰有力的漫画线条，整体风格动感又潮酷。
```

多样化数字为 0，生成的 4 张图风格是接近的：

![](img/60e21e06b3a4da552a488984d48f3460.png)

多样化数字为 100，生成的 4 张图完全看不出是相同提示词出的。

![](img/d66a62460434fc83ce7655916098f206.png)

## 五）Sref 样式代码

MJ 中各种有趣的样式代码--Sref ，搭配起来会很好玩。

加上这一串神奇的数字之后，效果截然不同。

```
提示词：Bridge attire, white dress, floral background, elegant, white whole body, Asian women, upscale, big flower pets, soft lighting, romantic, dreamy, luxurious, detailed texture, wide skirt, monochrome palette, light makeup, dreamy blue, high-quality images, ethereal, clear focus, studio photos, complex details, highly detailed, ultra-realistic, high-definition, professional photography, Nikon camera, high-quality, movie, 16K, ultra high resolution, super detail, 
```

原图：

![](img/a618f905e46328e27661775753e9fc60.png)

加了：--sref 18092025 风格代码

![](img/2b3eed38fb52b5508ab882633f24e666.png)

加了： --sref 19092025 风格代码

![](img/3b9b38e8e8358fb50b1c78f4897d1847.png)

下面是我在推特上看到的几组代码，用小王子这张图做的测试：

> 提示词：小王子和他的玫瑰花，在火星上

![](img/b54501d44c3fe5283de0dcdf053d1491.png)

## 六）个性化模型

比较遗憾的是，MJ 的个性化模型无法使用。

行者自己在 MJ 训练的几个模型，比如下面的这个国风模型：

![](img/8bc6d4cfa32f7df1f202737b71dd553e.png)

夸克生成的是官方的默认模型：

![](img/01480e909500d4f95dc74601cfab3890.png)

# 三、价格对比

会员价格，也是良心价。

MJ 官网基础包月，10 美元/月，大概六十人民币，可以生成 200 张图片。夸克”造点“AI的克标准会员，48 元/月元，可以生成 400 张图。

价格方面更是良心，用万 2.5 生成一个视频才 10 积分！wan2.5 上线，可以免费体验 7 天 2.5 视频的，还不赶紧来白嫖！

而图片一次出四张也只要 8 积分——性价比太好了。

![](img/fbcd403fa4b7c2c83ed4a6ffe9bde30b.png)

![](img/d04f7d238071a309e7d8bdd738780b9c.png)

# 四、总结

阿里云万相 2.5 视频的发布，又一次把 AI 视频工具卷出到另一个高度。

夸克”造点“ AIGC 创作平台，图片+视频双模型的组合，这大大降低了设计师、视频创作者的使用门槛。

对内容创作者来说，把握住工具的进化，优化我们的创作效率。