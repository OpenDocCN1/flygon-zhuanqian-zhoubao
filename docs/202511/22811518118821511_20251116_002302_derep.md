# ﻿# 零基础也能搞定！Coze中英文儿歌视频工作流搭建全攻略

大家好，我是XXX，Java后端程序员，长期关注AI智能体和AI编程。这期带来一份超详细的Coze工作流搭建指南，手把手教你从零开始做一个“中英文儿歌视频生成器”。输入一个主题（比如“动物”“水果”），就能自动出一段适合孩子英语启蒙的短视频。内容比较长，建议先收藏，再跟着步骤操作。

## 这个工作流能做什么？

它的核心功能很明确：根据用户给的主题，自动制作一首中英文对照的儿歌视频。主要应用场景是儿童英语单词启蒙。

成品视频包含五类素材：
- 图片素材：AI绘制的卡通画面
- 文字素材：中文单词与对应英文
- 背景音乐：轻快的儿歌伴奏
- 单词配音：每个词的语音朗读
- 特效素材：金粉闪烁效果，增加童趣感

## 搭建思路：从结果倒推流程

不要盲目添加节点，建议先倒推业务流程：

要生成最终视频，得先准备好图片、音频、字幕等素材；
图片需要AI绘画提示词，音频需要语音合成，文字需要大模型创作；
所有素材齐全后，再用剪映小助手把它们拼成可导出的视频草稿。

所以，工作流需要串联这些能力：大模型写歌词、AI画图、语音合成、代码整理数据、剪映插件合成视频。

## 具体搭建步骤（新手看得懂）

### 第一步：新建工作流
打开扣子平台（https://www.coze.cn/），登录后进入开发平台，找到“资源库”新建工作流。注意，工作流名称必须是英文、拼音或数字，不能用中文。

### 第二步：添加主流程节点
按顺序添加以下节点：

**开始节点**
设置输入参数 `input`，类型为字符串，用于接收用户输入的主题，例如“动物”“蔬菜”“水果”。

**大模型-文案生成节点**
让AI扮演儿歌编曲家，根据主题随机生成10句儿歌。输出格式必须严格遵守，比如：
“猫 猫 Cat / Cat Cat Cat”
“狗 狗 Dog / Dog Dog Dog”
每组中英文单独成行，不要带数字或其他多余内容。

**代码节点1：歌词格式化**
把大模型生成的长文本，按照换行符拆分成数组，方便后续逐条处理。

**代码节点2：提取单词**
从拆分后的数组中，按规则提取出中文单词，用来后续生成图片。

**文案图片提示词生成节点**
大模型根据每个单词，生成一段适合AI绘画的提示词。要求是“角色+场景+行为”，画面要适合小朋友观看，风格活泼可爱，不要直接照搬示例文案。

**循环生成图片节点**
循环调用图片生成插件，为每个单词生成一张图。建议在正向提示词里加上“3D卡通风格、8K高清、主体突出、表情丰富、背景虚化”等关键词。

**循环生成音频节点**
在循环体内完成两件事：语音合成生成单词配音，并获取每段音频的时长数据。

**代码节点3：素材数据整理**
把音频链接、图片链接、字幕文本、时间轴等整理成剪映小助手需要的JSON格式，同时加入背景音乐和“金粉闪闪”特效。

**剪映小助手插件节点**
依次添加以下操作：
- 创建草稿
- 向草稿添加图片素材
- 向草稿添加字幕素材
- 向草稿添加特效素材
- 向草稿添加背景音乐
- 向草稿添加单词阅读音频
- 保存草稿

**结束节点**
输出最终的草稿地址，用于后续下载和导出。

### 第三步：试运行与导出视频
搭建完成后，点击试运行，输入一个主题（比如“水果”）。运行结束后会得到一个草稿链接。把链接复制到剪映小助手下载视频，然后用剪映专业版打开最新草稿，检查效果无误后直接导出。

## 必装工具与路径配置

- **剪映专业版**：从剪映官网（https://www.capcut.cn/）下载安装，安装后记得在设置里配置草稿保存路径。
- **剪映小助手**：可通过指定页面（https://www.51aigc.cc/#/home?user_id=359818）下载安装，安装后将“草稿路径”与剪映专业版的路径保持一致，这样才能正确读取生成的草稿。

## 想调整效果？按这个表修改

| 需求 | 修改位置 |
|------|---------|
| 更换背景音乐 | 代码节点（素材数据整理） |
| 调整单词数量 | 大模型文案生成提示词 |
| 修改字幕位置 | 剪映小助手字幕插件节点 |
| 改变图片风格 | 图片提示词生成节点 |
| 更换视频特效 | 代码节点（素材数据整理） |
| 增减图片数量 | 大模型文案生成提示词 |
| 更换配音音色 | 语音合成节点 |
| 调整字幕颜色/大小/字体 | 剪映小助手添加字幕节点 |

## 最后

整个工作流搭建好后，你就拥有了一个“输入主题、一键出视频”的自动化工具。无论是做英语启蒙内容，还是给孩子制作专属动画，都能派上用场。如果对你有帮助，记得点赞收藏，有问题欢迎在评论区留言交流！

# Coze智能体与工作流：从零开始的实操指南

想快速拥有一个智能体？新建时直接关联已有工作流，即可直接使用，无需从头搭建。

## 一、工作流导入导出方法

### 8.1 TXT文件处理
导出时，开始节点和结束节点的内容不会被包含。
导入后，需要重新设置开始和结束节点的内容以及参数。
操作非常简单：复制TXT文本，新建工作流，把内容粘贴进去即可。

### 8.2 压缩文件导入导出
需要开通9.9元会员。
开通后，按照菜单提示直接完成导出或导入。

![图片](35c0b883-aa49-48df-8562-34985834117b.png)

## 二、工作流常见问题汇总

**Q1：测试的主题有哪些？**
可以选择动物、植物、蔬菜、颜色、生活用品、玩具等。

**Q2：提示资源分不足报错**
需要充值9.9元开通会员。

**Q3：剪映小助手下载资源时报错，无法下载素材**
先确认工作流里的各个素材是否生成成功，再检查MP3文件和背景音乐地址能否正常打开。

**Q4：如何检查工作流节点的执行结果是否正常？**
展开每个节点，查看输入数据节点数据，核对数据是否正确，包括格式是否正确。

**Q5：小助手下载后，剪映中找不到文件？**
检查小助手和剪映对应的草稿地址目录是否保持一致。

**Q6：小助手下载素材时出现报错？**
请检查草稿地址是否正确，地址中不要包含双引号，应使用标准的URL地址。

## 三、代码节点详细解析

### 1. 什么时候使用代码节点
代码节点通常用于处理数据，将数据整理成所需格式。当大模型处理后的数据格式不符合需求时，使用代码来处理，大多是做格式转换。

### 2. 为什么不用大模型节点而使用代码节点
大模型也可以处理数据格式，但会消耗token，并且可能出现幻觉。使用代码节点更稳定、成本更低，缺点是需要你具备一些基础代码知识；也可以借助AI辅助生成代码节点的代码。

### 3. 代码节点的模板代码 python
```python
# 从参数对象中读取输入，字段名为 contents
# Python模板示例
async def main(args: Args) -> Output:
    params = args.params
    # 取出输入内容
    contents = params['contents']
    # 编写自定义数据处理逻辑
    # 输出结果，供下游节点调用，必须严格对应 key1
    ret: Output = {
        "key1": "aaa"
    }
    return ret
```

## 四、智能体和工作流的变现方式
- 工作流教学收徒
- 工作流定制
- 卖做好的工作流

## 五、Coze会员购买
工作流运行需要消耗资源分，因此需要购买会员，一般购买9.9的会员即可，一个月30000资源分。

![图片](f7d52e3e-0ada-4cae-a4d4-2576095ee7b2.png)

## 六、如何查看资源分消耗情况
进入coze首页：https://www.coze.cn/home

点击左下角进去：

![图片](018cacee-d253-4180-8c0c-f54fd7a6728a.png)

![图片](bfe6df8b-c27d-4bc1-ba6a-7516ea1e4982.png)

## 七、可复制版本提示词

{
  "output": "苹果 苹果 Apple\nApple Apple Apple\n香蕉 香蕉 Banana\nBanana Banana Banana\n草莓 草莓 Strawberry\nStrawberry Strawberry Strawberry\n葡萄 葡萄 Grape\nGrape Grape Grape\n橙子 橙子 Orange\nOrange Orange Orange\n西瓜 西瓜 Watermelon\nWatermelon Watermelon Watermelon\n桃子 桃子 Peach\nPeach Peach Peach\n梨 梨 Pear\nPear Pear Pear\n樱桃 樱桃 Cherry\nCherry Cherry Cherry\n柠檬 柠檬 Lemon\nLemon Lemon Lemon"
}

{
  "infos": [
    "苹果 苹果 Apple",
    "Apple Apple Apple",
    "香蕉 香蕉 Banana",
    "Banana Banana Banana",
    "草莓 草莓 Strawberry",
    "Strawberry Strawberry Strawberry",
    "葡萄 葡萄 Grape",
    "Grape Grape Grape",
    "橙子 橙子 Orange",
    "Orange Orange Orange",
    "西瓜 西瓜 Watermelon",
    "Watermelon Watermelon Watermelon",
    "桃子 桃子 Peach",
    "Peach Peach Peach",
    "梨 梨 Pear",
    "Pear Pear Pear",
    "樱桃 樱桃 Cherry",
    "Cherry Cherry Cherry",
    "柠檬 柠檬 Lemon",
    "Lemon Lemon Lemon"
  ]
}

{
  "words": [
    "苹果",
    "香蕉",
    "草莓",
    "葡萄",
    "橙子",
    "西瓜",
    "桃子",
    "梨",
    "樱桃",
    "柠檬"
  ]
}

{
  "output": [
    "https://s.coze.cn/t/BGj49efLhBA/",
    "https://s.coze.cn/t/VgdIf9eyfF4/",
    "https://s.coze.cn/t/xFxRAWi4Tdg/",
    "https://s.coze.cn/t/Lv🐧dbHXelA/",
    "https://s.coze.cn/t/reMTFk6du5o/",
    "https://s.coze.cn/t/kRpBbrt8ago/",
    "https://s.coze.cn/t/mVEJ0glDb5w/",
    "https://s.coze.cn/t/_edNbeKh2V0/",
    "https://s.coze.cn/t/9Nete41XgFQ/",
    "https://s.coze.cn/t/oHETBd1OSmk/"
  ]
}

{
  "mp3_url": [
    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c77c14c7-4e7f-4c45-aef4-e2939127c0ea.mp3?lk3s=da27ec82&x-expires=1760243404&x-signature=hYoQwOfdIl%2FAvbWPCTAdPJCrR7E%3D",
    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_07c826da-d956-429f-affe-37219299900c.mp3?lk3s=da27ec82&x-expires=1760243405&x-signature=sWsTopPq8dkiCS75%2BnfpR39CgCM%3D",
    "https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_9cec2c4c-1111-4e6d-b12d-b0fe0a9da90e.mp3?lk3s=da27ec82&x-expires=1760243406&x-signature=PfEQpaxQV4kU6UlkiahSiMN1ETg%3D",
    "https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_f5ea3b14-35ec-4cf3-94d5-c019a5cfdf3d.mp3?lk3s=da27ec82&x-expires=1760243407&x-signature=NAjw%2FlLx37I3RZeqzyMMXUGNY%2BQ%3D",
    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_e87f8f53-459a-4b75-9688-a7aa24ccf3f0.mp3?lk3s=da27ec82&x-expires=1760243408&x-signature=b86%2B6uei4pTZdMe02W%2BtfiyPjzE%3D",
    "https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_0968cfbc-6ee5-407e-8452-318d7227b9f6.mp3?lk3s=da27ec82&x-expires=1760243409&x-signature=87vgBJpYa%2BfhMPx1UZQMl%2B5izQ0%3D",
    "https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_94fa59b7-bba8-428a-a72f-bbf3b60ca728.mp3?lk3s=da27ec82&x-expires=1760243411&x-signature=09jmmQCnXJIf0wEu4Id1vESs4Ao%3D",
    "https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_1f417dea-aa8b-4eb6-b7e0-9ed947d02391.mp3?lk3s=da27ec82&x-expires=1760243412&x-signature=Aok6LLzT4KtYC4WMPW2YDZoPPBg%3D",
    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_b7354235-7b32-465f-ad89-8136f7b42d3f.mp3?lk3s=da27ec82&x-expires=1760243413&x-signature=pQb%2BHf4seqeUAWbkMduR4%2Fn00ng%3D",
    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_4f1ca636-1a1c-4738-8bc4-3a23ff0dc58e.mp3?lk3s=da27ec82&x-expires=1760243414&x-signature=ee11Je6ED%2Be9iBWb8DpI1WU53BQ%3D",
    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_848e4e8e-d041-4859-bb59-b35106b4cc59.mp3?lk3s=da27ec82&x-expires=1760243416&x-signature=AWJBdGgPT4GnVoImYE9Pky%2Bq1GM%3D",
    "https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_759e4959-2c23-465f-aa78-cd4e1de86605.mp3?lk3s=da27ec82&x-expires=1760243417&x-signature=LZxRk2hLkFt7xXsZYUnl8g9TMDQ%3D",
    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ab7c34e9-6717-410e-911b-b235546adb39.mp3?lk3s=da27ec82&x-expires=1760243418&x-signature=JWK4B8%2F6TLp%2FX6Pk98WsJK7OrI4%3D",
    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_25cf3b8a-ca07-4343-b622-d7e698108640.mp3?lk3s=da27ec82&x-expires=1760243419&x-signature=IxYkAlk6lOksOiFqLpU9sLyjCaY%3D",
    "https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_21f7c9d0-01d5-471e-bd50-f18704076a70.mp3?lk3s=da27ec82&x-expires=1760243421&x-signature=sI%2BkxBriroftbMrM3AOjD7ZtOnQ%3D",
    "https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_26c586ba-0fa8-4772-9482-7e654c12ed0f.mp3?lk3s=da27ec82&x-expires=1760243422&x-signature=BI2NHzidRLTbLZWatREDiii31Jk%3D",
    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ea03cc02-4493-40ec-b8e2-f86bcff8c7df.mp3?lk3s=da27ec82&x-expires=1760243423&x-signature=sc97Qgf2cZ1xORDgRI%2B0jOeWwf0%3D",
    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_d3e9ec37-38ff-4c0e-ab82-544c045d9063.mp3?lk3s=da27ec82&x-expires=1760243424&x-signature=lVyxRRg2hnKf73gZIGt2sPRqz3E%3D",
    "https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c69f93e5-f196-4261-b409-0f69be61583f.mp3?lk3s=da27ec82&x-expires=1760243425&x-signature=Hub%2FMLZR%2F%2F5Z%2Bvpgt89AoBhKMFc%3D",
    "https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_bfbb9dd0-3921-49a2-95b9-9db6a52f5360.mp3?lk3s=da27ec82&x-expires=1760243426&x-signature=4VKFwZPm0ZzGyvQrPWCn988Iicw%3D"
  ],
  "duration_list": [
    1.536,
    1.464,
    1.8,
    1.704,
    1.992,
    1.92,
    1.632,
    1.344,
    1.704,
    1.848,
    1.872,
    2.28,
    1.632,
    1.536,
    1.56,
    1.344,
    1.632,
    1.608,
    2.088

这份水果双语素材包，专门为语言启蒙和教学制作准备，囊括了十种常见水果，并配套了清晰图片与短小音频，直接拿来即用。

视觉端提供十张水果图片，涵盖苹果、香蕉、草莓、葡萄、橙子、西瓜、桃子、梨、樱桃、柠檬，画面干净明亮，适合做成闪卡或课件插图。

听觉端共二十段音频，每种水果都附带中文和英文两个录音，每段长度在1.3秒至2.3秒之间，节奏轻快，适合反复跟读。配套文本统一采用“中文连读 + 英文连读”的模式，强化单词记忆。

不论是居家早教，还是课堂教学，这套素材都能省去你搜图剪音的步骤，打开就能开始教学或制作内容。

素材中仅包含一段音频文件的元数据（如音频地址、时长、音量、起止时间等），并未提供任何可供改写的文案正文、标题或核心观点。因此无法进行“表述迥异、观点一致”的文案改写。

如需按要求撰写全新文案，请提供包含实际文本内容的【素材】，我会为你完成标题改写与正文重构。

# 10种水果英文，这么教孩子最快！

想让孩子尽早开口说英文？别急着买昂贵的启蒙课，冰箱里、水果盘里就藏着最好的教材。

整理了10种宝宝最常吃的水果，附上中英文对照，家长可以截图保存，吃水果时随手教一句：

苹果对应的是 Apple，香蕉读作 Banana，草莓是 Strawberry，葡萄说成 Grape，橙子念作 Orange，西瓜是 Watermelon，桃子读 Peach，梨是 Pear，樱桃叫 Cherry，柠檬是 Lemon。

建议边吃边读，比如递给孩子一片苹果时说："这是苹果，英文是Apple。"重复几次，宝贝很快就能反应过来。

适合0-6岁英文启蒙，简单实用，不枯燥。快收藏，明天早餐时就能开始练！

# 儿歌AI绘画词，这样生成

想让人工智能为儿童启蒙歌曲绘制出既童真又清晰的插图？关键在于掌握一套专属的提示词生成逻辑。

## 生成核心规则

每一组输入词只对应一套描述词，不重复、不多版本。创作时要紧扣当前词义，自由展开描写，最终输出的内容直接用于AI绘画。

针对小朋友的观众特征，画面风格需软萌、亮眼、易读懂。描述词必须严格遵循：**角色 + 场景 + 角色正在做的事情**。

比如，当输入“小狗”时，会生成类似“小狗，在院子里，正欢快地追逐蝴蝶”这样的表述；再如“冰箱”，则会变成“小朋友打开冰箱，拿出雪糕，嘴里咬着笑得特别甜”。

为了提升图像质感，系统会自动叠加一组画质与光影关键词：主体突出、细节细腻、背景虚化，光线充足带有高光与强光效果，角色面带丰富可爱的微笑表情，显得水灵灵的；整体定调为3D卡通风格，追求8K高分辨率、高品质画面，并在末尾拼接 {{prompt}} 变量。

## 自动化素材处理流程

配套代码能把零散的音频、字幕和图片自动串成一条可用的视频时间线：

- 遍历每一段MP3，将音频地址、时长、起止时间点、音量大小打包；与此同时，把歌词文字与对应时间戳配对，生成不带入场/出场动画名称的字幕条目。
- 处理图片时，按两倍音频时长计算每张画面的显示区间，画布固定为1920×1080，入场动画设为“展开”，出场动画设为“烟雾弹”，入场和出场时长均为20秒，循环动画留空。
- 全片统一添加“金粉闪闪”视觉特效，覆盖从开始到结束的全部时长。
- 背景音乐单独设置，音量为0.5，从头播放到尾。
- 最终把音频列表、图片列表、文字列表、特效信息和背景音乐都序列化成JSON字符串，一次性输出，方便后续视频合成系统直接调用。

## 写在最后

如果你正处于小白阶段，希望以上整理能给你带来一些启发。觉得这份内容有帮助，欢迎点个赞支持一下。

学习是一种信仰，传播知识是一种美德。