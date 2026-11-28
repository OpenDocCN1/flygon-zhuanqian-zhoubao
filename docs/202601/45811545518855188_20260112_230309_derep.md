# 10W+人物故事视频，我用Coze做成了一条流水线





大家好，我是XXX，平时主要分享AI智能体方面的实操干货。今天这份教程要聊的是：怎样借助Coze工作流，一键产出人物故事视频。感兴趣的朋友建议先码住，跟着做一遍就上手了~

人物故事这类视频最近热度不低，社群里有群友跑来问我：这种玩法Coze能做吗？我特意去视频号把那条原片扒出来看了看（点赞10w+、转发10w+、小心心10w+），结果发现它的做法相当朴素——几张图片打底，字幕与时间线做点合并，然后把素材拼接起来：

![](img/6ac7ca2f1c8ccf62e673eba30ee68aa5.png)

这类内容眼下流量可观，更关键的是还能开通橱窗带货。从下面这张图能看出，同类视频橱窗的公开数据也挺漂亮（仅为示例数据，并非我本人的真实收益）：

![](img/efecd91b7d08316d44b570f46b646835.png)

光心动没用，我昨晚直接拉着群友连夜把这个工作流跑通了：

![](img/f76258edf85619710ae8827ba3d6010b.png)

用法可以说毫无门槛：在开始节点里填上人名、自定义文案（选填）、背景音乐，等上几分钟，一份剪映草稿就到手了：

![](img/9ec50f2d2a34caabf912776efd50a4bf.png)

接下来要做的，仅仅是把它导进剪映，完整视频就出来了（我只做了前面几个分段，主要用于演示效果）：

![](img/c41b7b1bf0199f2908317f502353092c.png)

**原文链接：**[https://pa23ntdf1gf.feishu.cn/wiki/GEKdw34eai7BVTkdxZmczQ0qnuh?from=from\_copylink](https://pa23ntdf1gf.feishu.cn/wiki/GEKdw34eai7BVTkdxZmczQ0qnuh?from=from_copylink)

---

### 飞书文档内容

【飞书文档内容】

10W+人物故事视频，我用Coze做成了一条流水线

大家好，我是XXX，专注AI智能体干货教程的分享。这次要教大家的是，用Coze工作流一条命令生成人物故事视频。

1. 前言

人物故事视频最近势头正猛，有群友在群里问我Coze能不能复刻。于是我翻出了视频号的原片（点赞10w+、转发10w+、小心心10w+），拆开一看，制作手法简单得让人意外：图片 + 字幕时间线合并 + 素材拼接。

image.png

流量好只是其一，更香的是这类视频可以挂橱窗。看下面这张图，同类账号橱窗的公开数据相当能打（示例数据，不是我的真实收入）：

image.png

于是我当晚就领着群友一起把它落地了：

image.png

工作流跑起来很省事：开始节点填入人名、自定义文案（可以不填）、背景音乐，稍等几分钟，剪映草稿就生成了：

image.png

剩下的事情只有一件——导入剪映，成片即成（我只做了开头几个分段，用来展示）：

image.png

成品视频：

6bedc481-5558-4ef8-9b6e-7d4c0a4d9c20(1).mp4

2. 工作流搭建

完整工作流见下图，下面我逐个节点讲清楚它各自干什么。

image.png

整条链路的搭建思路可以归纳成七步：

1. 录入人物名称，录入文案（可选），上传背景音乐

2. 先判断有没有传文案：传了就把它切成文案列表；没传就交给大模型自己生成一份文案列表

3. 把文案列表做拆分，并对时间线做合并处理

4. 依据文案合成配音，同时拿到配音的时间线

5. 依据文案产出文生图提示词，再据此生成图片

6. 用代码把配音、图片、背景音乐、字幕文案整理成飞书小助手能识别的格式

7. 建剪映草稿，把字幕、配音、图片、背景音乐依次塞进去

废话不多说，开始拆。

开始节点：需要往里传的参数量不多，back_music（.MP3格式的文件）、person（人物名字）、content（视频文案，想自己写就直接传进来）。

image.png

选择器：紧跟在开始节点后面，接过来的content先做空值判断。为空就走下游的大模型节点去生成文案；不为空则交给文本处理节点做分段。

image.png

内容分段：属于文本处理节点，按句号把用户给的文案切开，输出一个字符串数组。

image.png

怕新手看不明白，我举个例。节点输入：

句子1。句子2。句子3。

过完内容分段节点后，输出变成：

[

句子1，

句子2，

句子3

]

人物传记(大模型)：大模型节点，输入人名后自动生成人物故事视频文案，底层用的是DeepSeekV3.2，记得在技能里挂上搜索插件，这样产出的文案会更贴合真实情况。

image.png

提示词怎么写的（这段思路可以直接丢给豆包，让它替你生成提示词）：

先用搜索工具联网查这个人物的生平事迹，再按自传格式写文案：

1. 检索该人物的生平经历

2. 动笔写文案，按照开篇、成就、叙事、深挖内核、主题升华的结构来组织视频文案

4. 语句要通顺，不能出现夸大事实之类的硬伤

变量聚合：作用是从上游取出最终定稿的那版视频文案。

image.png

循环文案打散：人物传记(大模型)吐出来的文案，单句时长偏长，得先打散，再统计每个小片段的时长、算出各自的时间游标，为后面写入剪映草稿做准备。

image.png

audio_part（文案配音与获取时长子工作流）：专门负责给text_splitter切散后的口播稿配音，并把每段配音的时长取回来。

image.png

代码（合并打散后的音频、文案、音频时间线）：文案在上一环节被切碎了，这里要再把它们拼回成一个个属性数组，方便后续文生图以及组装剪映草稿数据。

image.png

同样怕新手看不懂，我把输入输出的数据样例列一下。节点输入：

   {

      "audio_list": [

        "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_eba04d02-ca0a-453e-be97-2e063d8049a5.mp3?lk3s=da27ec82&x-expires=1768453983&x-signature=7kS%2BQUTS5xUxecMmMEMswjl4vLs%3D",

        "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_d51cf1e3-b6e0-4d82-b4a0-b8a2a7c386f6.mp3?lk3s=da27ec82&x-expires=1768453984&x-signature=4jhmAhvehNqD3tnBgoV83K4PCI0%3D",

        "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_c4514ed9-a5d1-4a52-9060-70a5dfa72251.mp3?lk3s=da27ec82&x-expires=1768453986&x-signature=DirWU3cdxKx8Ja62xURNqbynIE0%3D",

        "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_b55d24f3-b331-4585-b29d-43afe6a5d216.mp3?lk3s=da27ec82&x-expires=1768453987&x-signature=NFEGzbLoWR5UeBvrXCiL2UzU45M%3D"

      ],

      "part_list": [

        "她是中国最强豪门缔造者",

        "凭借一己之力培养的后代",

        "不仅启蒙了全中国，更在科学、教育",

        "医学等多个领域创造了中国近代史上的奇迹"

      ],

      "part_time_list": [

        2880000,

        2928000,

        4152000,

        4416000

      ],

      "sum_time": 14376000,

      "wenan": "她是中国最强豪门缔造者，凭借一己之力培养的后代，不仅启蒙了全中国，更在科学、教育、医学等多个领域创造了中国近代史上的奇迹。"

    }

跑完代码节点，输出如下：

{

  "part_list": [

    "她是中国最强豪门缔造者",

    "凭借一己之力培养的后代",

    "不仅启蒙了全中国，更在科学、教育",

    "医学等多个领域创造了中国近代史上的奇迹"

  ],

  "part_time_list": [

    2880000,

    2928000,

    4152000,

    4416000

  ],

  "sum_time": [

    14376000

  ],

  "audio": [

    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_eba04d02-ca0a-453e-be97-2e063d8049a5.mp3?lk3s=da27ec82&x-expires=1768453983&x-signature=7kS%2BQUTS5xUxecMmMEMswjl4vLs%3D",

    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_d51cf1e3-b6e0-4d82-b4a0-b8a2a7c386f6.mp3?lk3s=da27ec82&x-expires=1768453984&x-signature=4jhmAhvehNqD3tnBgoV83K4PCI0%3D",

    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_c4514ed9-a5d1-4a52-9060-70a5dfa72251.mp3?lk3s=da27ec82&x-expires=1768453986&x-signature=DirWU3cdxKx8Ja62xURNqbynIE0%3D",

    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426725529589628955_b55d24f3-b331-4585-b29d-43afe6a5d216.mp3?lk3s=da27ec82&x-expires=1768453987&x-signature=NFEGzbLoWR5UeBvrXCiL2UzU45M%3D"

  ]

}

循环生图：拿上游那份文案列表（part_list）去做文生图。

image.png

循环生图—根据人物传记内容生成文生图提示词(大模型)：大模型节点，用的是豆包编程模型，职责很明确——读入文案，产出人物故事的文生图提示词。

image.png

提示词思路（这段思路丢给豆包，让它帮你写提示词）：

你的身份是一位经典人像摄影师，拿手的是干净、庄重、高画质的黑白肖像。

核心任务：通读全篇文案 (wenan) 摸清人物身份与气质，再依据片段文案 (input) 落实具体动作与画面。

视觉红线：剧情再跌宕，画面也必须保持影楼级的洁净度。斑点、噪点、脏痕、过度皮肤瑕疵，一律不许出现。

循环生图—图像生成：扣子自带的图像生成节点，模型选Seedream4.0，比例设9:16，提示词就用上一步大模型节点的输出。

image.png

文本处理（获取背景音乐链接）：文本处理节点，负责从开始节点上传的.mp3背景音乐里把文件链接提取出来。

image.png

信息组装代码：到这一步，图片、背景音乐、配音、字幕四样视频要素都齐了，这个节点把它们规整成数组格式，变成视频剪映小助手能吃的结构。当然，用插件节点来做也行，看你习惯。

image.png

create_draft：剪映小助手插件，用来生成一个空的剪映草稿。

image.png

add_images：剪映小助手插件，往空草稿里放图片。

image.png

add_audios_添加人声：剪映小助手插件，往空草稿里放人声解说。

image.png

add_audios_添加背景音：剪映小助手插件，往空草稿里放背景音乐。

image.png

add_captions：剪映小助手插件，往空草稿里放字幕。

image.png

save_draft：剪映小助手插件，负责保存草稿。

image.png

结束节点：把save_draft输出的剪映草稿接过来，之后就能合成最终视频。

image.png

整条工作流到这就全部拆解完了，手快的读者不妨照着跑一遍。

4. 结语

靠这套 Coze + 剪映 的自动化流水线，原先要耗掉好几个小时的活儿——写文案、找素材、配音对轨、剪辑合成——现在几分钟就收工。它不只是把中视频、短视频的制作门槛压了下来，更关键的是，高质量内容可以批量往外产。

如果这篇分享帮到了你，麻烦顺手一键三连支持一下小肥肠，我们下期见~

Msz1bGUCBos2kNxyrRfc4TYhnfe.png