# 0512 AI动画广告片实战拆解

> 来源：https://arhw4sutfj.feishu.cn/docx/E9KCdFzyFoZQS3x9ZkRcSCEPnHb

# 参考图片

![](img/96336774adb292e09b8c896fa0b19c6e.png)

![](img/0001dbb3574a9a3ff2efd042cf3efc0c.png)

![](img/d1d351fb6d33ba21ffca632293de93fc.png)

# 参考视频

![](img/fece7f9d8389535cace8b12577657001.png)

[WeChat_20250314153645.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DMlObgwlnoXQ8ax5AwNcTJSEnAg)

![](img/ca0cbe3cb10a6e071c2d621444d7ce6b.png)

[WeChat_20250313222541.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VbO6bnJtZo7LOHxvqUYcfPeVn7e)

## 品牌故事脉络

我们以云南的地域风貌与季节氛围为切入点，展开创意联想，核心思路是“地方符号 × 产品关联 + 信任背书”。在叙事层面，通过三辈家庭成员随时代更迭的故事，凸显品牌的历史沉淀，并以此为蓝本搭建整支AI视频脚本。

![](img/22fbb2eded063e041e6491e61816c1a3.png)

![](img/fbe4acb9dd359e9897f5e049dd4425df.png)

![](img/e5905f4cdb92f3795394805b7caa40e0.png)

## 全流程制作回顾

这支影片是为投标项目而制作，核心目标是让品牌调性与智能技术深度结合。在短暂的几十秒画面中，我们将艺术字体、流畅长镜、首尾衔接帧、Deforum视觉特效、AI原创音乐等当前主流的AI手段整合在一起，采用卡通动画形式，讲述云南三辈家庭与澳诺999的品牌情感纽带。

![](img/feb4e715ab5b698948b304c91d0b002c.png)

## 工具箱与技术参数对照表

| 制作环节 | 工具组合 | 核心工艺 | 参数说明 | 出现位置 |

| --- | --- | --- | --- | --- |

| 角色与分镜搭建 | Midjourney、Stable Diffusion、即梦 | 立体人物设计、分镜图绘制 | 依据参考图与指令进行调控：3D卡通中国白族女性，穿着红色对襟上衣配天蓝色宽袖，深蓝色绣花长裙，头戴彩绣帽子带白色绒毛球，传统民族服饰细节精准，优雅端庄，皮克斯动画风格 3d cartoon character design,a young East Asian woman wearing traditional ethnic attire. (long black hair tied up behind the head) adorned with a colorful,intricately embroidered hat with white fluff on top. Her outfit features a red vest over a pink long-sleeve shirt,with a blue skirt and decorative sash.,(simple white background:1.2),in the style of Pixar,cartoon characters | 人物造型定稿、各场景分镜设计 |

| 艺术字呈现 | Stable Diffusion | 艺术字生成 | 详细参数见后文 | 片头标题“云南”、“春天”、“样样嘎” |

| 产品画面合成 | Photoshop、comfyUI | 产品图像融入 | — | 将999产品融入分镜画面 |

| FPV航拍素材 | Runway | 第一人称无人机高速穿梭 | 核心提示词设定为：First person view shot, hyper-speed fly, dynamic motion, dynamic blur, timelapse, 30x speed. | 片头标题“云南”、“春天”、“样样嘎” |

| AI视频素材 | 可灵、即梦 | AI视频内容生成 | 核心提示词逻辑为：角色+场景+动作 | 各段视频片段 |

| 时空穿梭特效 | Stable Diffusion | Deforum动态特效 | 详细参数见后文 | 女孩奔跑穿越不同场景、30年前母亲为女孩量身高（民族服饰）穿梭到30年后长大女孩为自己女儿量身高（现代服饰） |

| 数字人对口型 | 即梦 | AI数字人嘴型匹配 | 即梦大师对口型 | 片尾店员角色口播 |

| 连贯长镜头 | 可灵、Pixverse、Runway、海螺AI | 全程一个镜头 | 首尾帧+提示词控制，详细参数见后文 | — |

| 后期剪辑包装 | AE、剪映、PR | 视频抠像、少量特效、剪辑包装 | — | — |

| 配乐制作 | Suno | AI音乐生成 | 详细参数见后文 | 视频配乐 |

本片几乎囊括了市面主流AI工具，针对不同场景做了反复测试，最终挑选效果最佳的结果用于成片。

![](img/a08dc10e58e3a2f4988fa04d8a89543a.png)

![](img/22d9d0b7bf2f0f1c1cc45fab7512e777.png)

接下来，我们来看看具体的制作细节。

## 角色视觉塑造

完成品牌核心分析与需求梳理后，我们进入角色设计阶段。因要展现云南少数民族三辈家庭形象，单靠SD或Midjourney很难达到理想效果，因此我们同步尝试了三条路径：

第一，借助SD里的IP-Adapter和OpenPose，根据实拍照片生成角色；

第二，使用即梦，优化提示词后出图；

第三，用GPT-4o把真实人物照片转化为动画角色。

下面展示的是前两种方式的效果图：

![](img/e13829854e3aecc98113013510438fff.png)

若采用GPT-4o，后续不太方便生成连续一致的人物形象，加上4o的生成图像的速度较慢，我们放弃了这个方式。

![](img/551536a29c12477b0cb87fce6600ea41.png)

## 片头艺术字

影片开头的三组连续艺术字，把将要展现的地区时间以及结合风土人情的内容展现得非常好，结合Runway的FPV无人机运镜，看起来非常的丝滑。

> 参数：

> A vibrant and colorful spring scene in Yunnan,Pixar animation style,bright sunlight,lush greenery,blooming flowers in vivid colors,butterflies and birds flying,lively atmosphere,detailed textures of plants and petals,cheerful and energetic mood,animated film aesthetics,warm lighting,clear blue sky,picturesque countryside scenery,<lora:皮克斯风格场景_v1.0:0.6>,outdoor,

> Negative prompt: EasyNegative,badhandv4,ng_deepnegative_v1_75t,(worst quality:2),(low quality:2),(normal quality:2),lowres,((monochrome)),((grayscale)),bad anatomy,DeepNegative,skin spots,acnes,skin blemishes,(fat:1.2),facing away,looking away,tilted head,lowres,bad anatomy,bad hands,missing fingers,extra digit,fewer digits,bad feet,poorly drawn hands,poorly drawn face,mutation,deformed,extra fingers,extra limbs,extra arms,extra legs,malformed limbs,fused fingers,too many fingers,long neck,cross-eyed,mutated hands,polar lowres,bad body,bad proportions,gross proportions,missing arms,missing legs,extra digit,extra arms,extra leg,extra foot,teethcroppe,signature,watermark,username,blurry,cropped,jpeg artifacts,text,error,(mole:1.3),

> Steps: 30, Sampler: DPM++ 2M, Schedule type: Karras, CFG scale: 7, Seed: 2953891285, Size: 1456x816, Model hash: d6548414b4, Model: disneyPixarCartoon_v10, Denoising strength: 0.9, Clip skip: 2, ControlNet 0: "Module: scribble_pidinet, Model: control_v11p_sd15_scribble [d4ba51ff], Weight: 1.5, Resize Mode: Crop and Resize, Processor Res: 512, Threshold A: 0.5, Threshold B: 0.5, Guidance Start: 0.0, Guidance End: 1.0, Pixel Perfect: True, Control Mode: Balanced", ControlNet 1: "Module: ip-adapter-auto, Model: ip-adapter-plus_sd15 [c817b455], Weight: 0.8, Resize Mode: Crop and Resize, Processor Res: 512, Threshold A: 0.5, Threshold B: 0.5, Guidance Start: 0.0, Guidance End: 1.0, Pixel Perfect: True, Control Mode: Balanced", Lora hashes: "皮克斯风格场景_v1.0: eeccb6c6d54c", TI hashes: "EasyNegative: c74b4e810b03, badhandv4: 5e40d722fc3d, ng_deepnegative_v1_75t: 54e7e4826d53", Version: v1.10.1

![](img/22eb025e5a0a4177ee54417cde1ad653.png)

![](img/9e379f54a8ebba1e39edb45ac627cee9.png)

![](img/fadafa9cc3b66785822599cf27ae991a.png)

![](img/f8c87c1358c865deb1e94d48720e178a.png)

![](img/b127470fe60fbd5e51455fd91ef62150.png)

使用的主要是SD里面的图生图功能，结合轮廓控制和风格参考。

![](img/205770fac231e0910027b25486c03b2a.png)

详细文章：https://mp.weixin.qq.com/s/U0rEQExr6EKvrxrBgCCfEA

## Deforum时空穿梭

使用Stable Difussion生成极具特色的AI视频特效，让每一帧都是AI原创的，用两张图片作为首帧和尾帧，中间每个图片都是用AI基于提示词随机生成的，给人一种时空穿梭的感觉。

![](img/99d1f0d7ffeee14e0d63dd0c88430ad6.png)

[deforum-1.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Tl8abJ0pko5j26xZnVacQDvEnpC)

最后再通过剪辑精细化调整，增加胶片质感，结合倒计时和年代变化的动画，让画面整体表现得更加易懂和有质感。

![](img/8dc8d8b5ffdc60a200a14f2bd76d59e1.png)

![](img/b44edeea86c6c60729d2f62b74a7ac92.png)

[deforum成片片段-1.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/SCumbH1q5oTDqFxKjzOcLTLPnWl)

## 单镜贯穿场景

这段我们希望是小女孩在云南的古镇，梯田，泸沽湖，滇池等地方欢快的跑步，展现当地特殊的一些风景，所以先用mj生成了这些高质量卡通风景，然后再把角色融进图片中，降低了生成图片中既要生成人物又生成景色的难度。

![](img/b6548b5daef3e237c54c0b46c445a729.png)

中间生成视频的部分提示词如下，当时用的工具主要是可灵，现在Vidu在动画效果上支持也比较好，大家可以去尝试。

![](img/c0d246880bab5d96c4c60bbaf628ad1b.png)

> Prompt:

> 小女孩在欢快地奔跑，镜头跟随她灵动的身姿，背景由云南古镇丝滑变化成乡村的小路，阳光洒在她红扑扑的脸蛋上，民族服饰的流苏随风摆动。

## 背景局部修补

当时发现通过即梦直出的一些场景不符合那个年代，比如柜子，沙发，床，家居等物品，所以接着在即梦里面使用局部重绘功能去替换背景。

![](img/2ead17feaeb01a18b0cdf57625960917.png)

![](img/c3e1fbb68fd29a7764b6b7e6b7844be8.png)

## 品牌产品融入

PS去修好关键帧

![](img/2299d47b4670189e076ee7dff839e353.png)

AE追踪

## AI原创音乐

这里歌词是先用AI生成的，然后人工去进行调整，最后再在Suno里面按照歌词来生成对应的音乐。

![](img/f92914e4990f6bd5c1b14dee82171fd8.png)

把歌词和歌曲风格输入suno，生成大量AI音乐，不断调整提示词，挑选最合适的作为背景音乐。

![](img/dbc5433077ab0d50ea10cb93c1039dc7.png)

歌词：

撕开小彩虹 甜甜嘴里藏

条条小火箭 蹦进小手掌

钙锌手牵手 吸收一级棒

营养蹦蹦跳 长高摸太阳

九九九澳诺 天天在歌唱

澳诺钙锌天天见！营养吸收样样嘎！

歌曲：

![](img/474a745d11b135f4d89f548aa5b8712c.png)

[撕开小彩虹 甜甜嘴里藏 (1).mp3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QrkwbIs6jogmbcxCq9oce1dMnNh)

![](img/f7de1250159e17b977f7579a4a36d0e2.png)

[撕开小彩虹 甜甜嘴里藏 (2).mp3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/T5VFbcognoDYtIxnGchcJobGnCb)

利用deepseek生成背景音乐歌词的初版，然后人工进行调整。

![](img/ffef3e1b79497a67f5f1a3e12874ca2a.png)
