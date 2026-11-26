# Coze无代码搭建：双语儿歌视频一键出片（新手友好版）

> 来源：[https://ncnrhrn6vjdu.feishu.cn/docx/XpMJdWmqdoGP3ixRqUdc5BnSnac](https://ncnrhrn6vjdu.feishu.cn/docx/XpMJdWmqdoGP3ixRqUdc5BnSnac)

**关于作者**：二康，70后Java后端工程师，专注AI智能体与AI编程赛道。

本文以真实案例为蓝本，手把手带你在Coze平台上从零搭建一套中英文儿歌视频生成工作流，涵盖设计思路与落地步骤，供初学者参考借鉴。

# 工具功能概述

**主要作用**：给定一个主题，自动产出对应的中英双语儿歌视频。

**适用人群**：主要面向幼儿英语单词启蒙场景。

## 成品预览

![](img/218eebda756ebea1d47f52ab5c90f76a.png)

## 生成画面截图

![](img/77e98025eb8e1cee84d9ec549125dd1e.png)

完整示例视频：

![](img/5a7613963d753d7075dc7d093a5e05a4.png)

[中英文儿歌视频demo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ms7obUfCtoreNvxsS3ocakBznue)

# 视频内容结构拆解

在动手搭建前，先把业务链路理顺。采用倒推思路，逐层拆解工作流，再匹配对应的大模型能力与插件工具。

这套视频由以下素材构成：

- 图片序列：多张画面
- 文字内容：英文单词及中文对照
- 音频部分：背景配乐
- 音频部分：单词朗读与字幕配音
- 视觉特效：金粉闪烁效果

要自动产出上述素材，需要调用这些能力：

- 文本生成：大模型依据主题输出包含中英文的单词文案
- 图像生成：通过AI绘画提示词出图，需配合大模型插件
- 语音合成：将文字转为语音，依赖语音合成插件
- 视频合成：借助剪映助手插件，把图片拼成视频

整体设计逻辑如图所示：

![](img/943f17911994ea1627c46a73b59e921f.png)

据此倒推，所需插件与流程节点如下。

# 流程节点与执行步骤

完整的工作流图包含如下节点：

1. 入口节点
1. 大模型-文案撰写节点
1. 代码节点1：文案处理
1. 代码节点2：文案处理
1. 图片提示词生成节点
1. 循环出图节点
1. 循环语音合成节点与音频时长获取插件节点
1. 代码节点-素材数据整理
1. 视频合成-使用剪映助手插件，将各类素材写入草稿
1. 结束节点：导出草稿链接
1. 素材下载：通过剪映助手插件按草稿地址拉取视频数据
1. 剪映专业版打开草稿，预览效果并导出最终视频

# 搭建操作详解

访问扣子官网：https://www.coze.cn/

登录后进入开发平台。

![](img/1433ee4939378376a4753258205c58ad.png)

进入资源库，创建新工作流，填写名称（仅限英文、拼音或数字，不支持中文）及描述，按实际情况填写即可。

![](img/5f538f8c2582ebc789903b411cff5a23.png)

进入后将显示编辑画面。

![](img/bc93af6b9cff643a1fb469d2d71be5bc.png)

下面按步骤依次添加节点与插件，完成搭建。

## 4.1 入口节点：

![](img/1249384e811b60586c8c3b024db614a4.png)

说明：设置输入参数 input，类型为字符串，用于接收用户指定的主题，例如动物、蔬菜等。

## 4.2 大模型节点生成文案：

![](img/135dacb4c6b20735494be4240b0bc3ad.png)

系统指令与用户指令如下：

![](img/2c81372f60959a349002b12fcc8bce0d.png)

```
# 角色
你是一个优秀的歌词编曲家，擅长给启蒙儿歌作词

# 要求
如果用户输入了主题，则根据用户输入的主题随机生成10个儿歌句子

# 格式限制
请严格按照下方案例输出的格式
“中文 中文 英文
英文 英文 英文”
为一个动物句子，请严格按照我的要求，不要出现数字等不必要的文案

## 案例输出
猫 猫 Cat
Cat Cat Cat
狗 狗 Dog
Dog Dog Dog
兔子 兔子 Rabbit
Rabbit Rabbit Rabbit
鸟 鸟 Bird
Bird Bird Bird
鱼 鱼 Fish
Fish Fish Fish
```

```
  {{input}}
```

## 4.3 代码节点：歌词格式化处理

![](img/86717b7fc7208989873178d430ef6034.png)

说明：本节点通过代码对大模型输出的文案进行格式处理。

```
把文案文本内容，通过换行\r 把文案字符串换砖为数组
```

具体代码内容：

```

async def main(args: Args) -&gt; Output:
    # 1 固定模板，后期不需要 懂
    params = args.params
    # 2 取出用户输入的contents
    contents=params[&#x27;contents&#x27;]

    # 3 把字符串按 \n 分割，分割后，放到 列表中
    infos=[info for info in contents.split(&#x27;\n&#x27;) if info.strip()]

    # 构建输出对象
    ret: Output = {
        &quot;infos&quot;:infos, 

    }
    return ret

```

![](img/5a652e8e81301a42e192d92ab6178f78.png)

注意：参数名与类型必须严格按截图配置。

## 4.4 代码节点：生成图片文案

![](img/36fcdc5264c91b8b851d04cb0e319b8c.png)

注意：选择Python语言，代码如下：

```
async def main(args: Args) -&gt; Output:
    params = args.params
    # 1 取出输入
    infos=params[&quot;infos&quot;]
    &#x27;&#x27;&#x27;
    [ 
     &quot;电视 电视 Television&quot;,                # index:0    info:   电视 电视 Television      
     &quot;Television Television Television&quot;,  # index:1    info: Television Television Television 
      &quot;冰箱 冰箱 Refrigerator&quot;,             # index:2    info:   冰箱 冰箱 Refrigerator 
      &quot;Refrigerator Refrigerator Refrigerator&quot;，# index:3    info:Refrigerator Refrigerat 
    ]
    
    
    [
    &quot;电视&quot;,
    &quot;冰箱&quot;
    ]
    &#x27;&#x27;&#x27;
    # 2 处理成我们想要的格式
    words=[]
    for index,info in enumerate(infos):
        if index % 2==0: # 对2能整除
            word=info.split(&quot; &quot;)[0]
            words.append(word)
    ret: Output = {
        &quot;words&quot;:words, 
    }
    return ret
```

## 4.5 循环节点：批量生成图片

![](img/dda07c3dc86feb925a2b19302975866c.png)

循环体内部包含：

![](img/def5196ffe0f22ef07137af4e3dc318b.png)

分为两个子步骤：大模型节点与图片生成节点。

大模型节点：依据单词主题生成对应的图片提示词。

![](img/b3cfebbe0ec5b386bf16470f2299bf4e.png)

![](img/e274c32f404bb6ae5c0d473a8562a76d.png)

```
# 角色
你是一个优秀的AI绘画描述词生成家，擅长把输入的文字{{word}}生成一份适用于AI绘画的描述词

# 要求
一个文字只需要生成一份描述词，不要同一个文字生成多份，需要根据文字，自由描述当前文字，此描述词用来绘制启蒙儿歌图片，需要适用于小孩观众的特性，不要出现案例输出文案，输出只针对文字内容，请严格按照我的要求回答

# 格式要求
一定要是角色+场景+角色的行为

## 案例输出：
狗，在院子中，在快乐的玩耍
冰箱，小朋友打开冰箱，拿出雪糕快乐的吃
```

```
{{word}}
```

图片生成节点：根据提示词生成图片：

![](img/71fdc937f06799ab55c1756674d07203.png)

正向提示词：

```
细腻的细节处理，主体突出, 高光，强光，水灵灵，丰富可爱的微笑表情，背景虚化，8K，高品质，高分辨率，3D效果，3D卡通风格，{{prompt}}
```

输出使用默认设置。

## 4.6 循环生成音频：文案转语音

![](img/b1c9cb6488120d50022eaf598c2e7b19.png)

循环节点：

![](img/8313fd3764a6dc560484c8474239f70a.png)

循环体结构：

包括语音生成与音频时长获取两部分。

![](img/e463833c0621ee7e5d50ab8f3d7f72e1.png)

按截图要求输入文案与表情参数即可。

获取声音时长：

![](img/549fe3a6b4e915af9a551cc07f1c7aa0.png)

## 4.7 代码节点：整理素材数据

![](img/e02fd231bdadd49890cf382f1fb741dd.png)

![](img/1ed0edf891790125bd317f28133c9865.png)

```
import json

async def main(args: Args) -&gt; Output:
    params = args.params
    # 1定义一些变量---》输出用---》后续制作视频需要
    audios = []
    images = []
    texts = []
    start = 0

    

    # 2 添加音频和字母素材
    for index,_ in enumerate(params[&#x27;mp3_url&#x27;]):
        end=start+ params[&#x27;mp3_durations&#x27;][index] * 1000000
        #增加音频
        audios.append({ &quot;audio_url&quot;: params[&#x27;mp3_url&#x27;][index], &quot;duration&quot;: params[&#x27;mp3_durations&#x27;][index] * 1000000,&quot;volume&quot;:10, &quot;start&quot;: start, &quot;end&quot;: end })
        texts.append({ &quot;text&quot;: params[&#x27;texts&#x27;][index], &quot;start&quot;: start, &quot;end&quot;: end, &quot;in_animation&quot;: &#x27;&#x27;, &quot;out_animation&quot;: &#x27;&#x27; })
        start = end

    image_start = 0

    # 3 添加图片素材
    for index,_ in enumerate(params[&#x27;images&#x27;]):
        end = image_start + (params[&#x27;mp3_durations&#x27;][index * 2] + params[&#x27;mp3_durations&#x27;][index * 2 + 1]) * 1000000
        images.append({
            &quot;image_url&quot;: params[&#x27;images&#x27;][index],
            &quot;width&quot;: 1920,
            &quot;height&quot;: 1080,
            &quot;start&quot;: image_start,
            &quot;end&quot;: end,
            &quot;in_animation&quot;: &quot;展开&quot;,  #对应剪映的入场动画名字   可选
            &quot;out_animation&quot;: &quot;烟雾弹&quot;, #对应剪映的出场动画名字。可选
            &quot;loop_animation&quot;: &quot;&quot;,  #对应剪映的组合动画名字    可选
            &quot;in_animation_duration&quot;: 20000, #对应剪映的入场动画时长  可选
            &quot;out_animation_duration&quot;: 20000 #对应剪映的出场动画时长  可选
        })
        image_start = end

    # 4 处理视频格式
    effect_infos = [{
        &quot;effect_title&quot;: &quot;金粉闪闪&quot;,
        &quot;start&quot;: 0,
        &quot;end&quot;: start
    }]

    # 5 处理背景音乐
    bg_mp3 = [
        {
            &quot;audio_url&quot;: &quot; https://ve-template-0920.oss-cn-shanghai.aliyuncs.com/output_video/fewrwer3245467fgg345.mp3&quot;,
            &quot;duration&quot;: start,
            &quot;volume&quot;:0.5,#音量
            &quot;start&quot;: 0,
            &quot;end&quot;: start
        }
    ]

    # 6 构建好的输出
    ret: Output = {
        &#x27;audios&#x27;: json.dumps(audios),
        &#x27;images&#x27;: json.dumps(images),
        &#x27;texts&#x27;: json.dumps(texts),
        &#x27;effect_infos&#x27;: json.dumps(effect_infos),
        &#x27;bg_mp3&#x27;: json.dumps(bg_mp3)

    }
    return ret
```

代码节点作用：将视频所需数据转换为剪映助手插件所需格式。

## 4.8 创建草稿：剪映助手插件

![](img/29f86b780f24b602cba13183dec55df8.png)

## 4.9 向草稿添加图片素材：剪映助手插件

![](img/56f28b4959baecf61b452e69085d3486.png)

## 4.10 向草稿添加字幕素材：剪映助手插件

![](img/19c784f271ccac50f79d40fd792b6ade.png)

## 4.11 向草稿添加特效素材：剪映助手插件

![](img/a755d7fa4da5f0fde6fc3c0ca9cc1c84.png)

## 4.12 向草稿添加背景音乐素材：剪映助手插件

![](img/f426ff381900ec7c75c1fd1109aac34c.png)

## 4.13 向草稿添加单词朗读音频素材：剪映助手插件

![](img/0e0ec83a653d21ed249560a8faaf86b7.png)

## 4.14 保存草稿：剪映助手插件

![](img/07bf911e73beccf34a0ce4caa426e00f.png)

## 4.15 结束节点

![](img/b2cd9013f5094cde093c70ccb5e73adc.png)

输出草稿地址，用于后续导出素材。

至此Coze工作流搭建全部完成。

# 流程试运行

执行试运行，输入主题后即可生成：

# 跑完拿到这个链接

适用于动物、蔬菜、水果等主题的视频制作流程。

https://ts.fyshark.com/#/cozeToJianyin?drafId=https://video-snot-12220.oss-cn-shanghai.aliyuncs.com/2025-11-15/draft/49a0ce1a-8b7a-40a3-bc9c-ed4ddf5af3c1.json

![](img/4ab9f13325ac83871659ee47eac47421.png)

把草稿地址发给小助手，就能把视频下载下来：

![](img/f8d914a04f73362d267887dde0106043.png)

下载完成后，打开剪映里最新的草稿，那就是最新成品了。

# 必装软件与工具指南

## 5.1 剪映专业版

官方下载链接：https://www.capcut.cn/

安装方法：双击安装包，直接点确定完成安装

设置提醒：记得在设置页面指定草稿保存路径

## 5.2 剪映小助手

获取地址：https://www.51aigc.cc/#/home?user_id=359818

安装方法：双击运行安装包即可

设置要点：**小助手的草稿目录必须和剪映的草稿目录保持完全一致。**

![](img/a19e347ce2252db69b147aa8bb63bc63.png)

# 流程调整优化技巧

1. 想换背景音乐？去改代码节点

2. 想调整单词数量？改文案提示词就行

3. 想移动字幕位置？修改小助手的字幕插件节点

4. 想换图片风格？改图片生成提示词节点

5. 想调整特效？到整理素材的代码节点里改

6. 想控制图片数量？改文案生成提示词

7. 想换语音音色？在语音合成节点里挑喜欢的音色

8. 想改字幕颜色、大小或字体？修改小助手添加字幕节点的颜色配置

# 把流程封装成智能体

新建一个智能体，把已有流程引用进去就可以了。

# 流程导入导出说明

有以下几种方式：

8.1 关于txt文件的导入导出

导出时不包含开始和结束节点。导入之后需要自己重新设置开始、结束节点的内容和参数。操作很简单：直接复制txt内容，新建流程后粘贴进去即可。

8.2 关于压缩文件的导入导出

需要办9.9元会员才能使用。支持直接导出和导入，按照菜单提示操作即可。

![](img/d9fecaeb7c3a1287c86db144f120e50a.png)

# 流程常见问题汇总

1. 测试主题包括哪些？

可以是动物、植物、蔬菜、颜色、生活用品、玩具等。

2. 提示资源消耗不足报错？

充值9.9元会员即可解决。

3. 剪映小助手下载资源时报错，无法下载？

先确认流程里各个素材都生成成功了，再检查MP3文件和背景音乐地址能否正常打开。

4. 如何查看节点执行结果是否正常？

展开每个节点的输入数据，核对数据是否正确，包括格式是否规范。

5. 小助手下载后，剪映里找不到？

核对小助手和剪映绑定的草稿目录是否一致。

6. 小助手下载素材时报错？

核对草稿地址是否正确，地址不能带双引号，应该是标准的URL格式。

# 代码节点深度拆解

## 1. 什么时候该用代码节点

代码节点主要用于数据处理，把大模型返回的数据整理成需要的格式。大多数情况下用于格式转换。

## 2. 为什么不直接用大模型节点，而选代码节点

大模型也能处理数据格式，但会消耗token，并且可能出现幻觉。代码节点更稳定、成本更低，缺点是需要懂一点基础代码。好在可以借助AI来帮你写代码节点的代码。

## 3. 代码节点的Python模板代码

```
#1 输入从：params中取
        输入是：contents

# 2 代码模板
async def main(args: Args) -&gt; Output:
    params = args.params
    #1 把输入取出来了
    contents=params[&#x27;contents&#x27;]
    #2 完成你的操作--》用代码写
    
    # 3 输出，后续节点使用 
    ret: Output = {
        &quot;key1&quot;: &quot;aaa&quot;
    }
    return ret

# 3 输出
        必须严格跟 key1 对应
```

##

# 智能体和流程的变现路径

- 流程教学收徒
- 流程定制开发
- 出售已制作好的流程

# 如何购买Coze会员

跑流程需要**消耗资源分**，所以需要购买会员。一般购买9.9元的会员就够了，一个月提供30000资源分。

![](img/f5f04191a8ef0102d32fc2b01d5140a4.png)

# 查看资源分消耗情况

打开Coze首页：https://www.coze.cn/home

![](img/0bc0408d5ad2bf991714dbc9423e102a.png)

然后点击左下角进入：

![](img/791a902085ea455aabbfae360a1dde08.png)

---

---

# 可直接复用的提示词模板

```
{
  &quot;output&quot;: &quot;苹果 苹果 Apple\nApple Apple Apple\n香蕉 香蕉 Banana\nBanana Banana Banana\n草莓 草莓 Strawberry\nStrawberry Strawberry Strawberry\n葡萄 葡萄 Grape\nGrape Grape Grape\n橙子 橙子 Orange\nOrange Orange Orange\n西瓜 西瓜 Watermelon\nWatermelon Watermelon Watermelon\n桃子 桃子 Peach\nPeach Peach Peach\n梨 梨 Pear\nPear Pear Pear\n樱桃 樱桃 Cherry\nCherry Cherry Cherry\n柠檬 柠檬 Lemon\nLemon Lemon Lemon&quot;
}
```

```
{
  &quot;infos&quot;: [
    &quot;苹果 苹果 Apple&quot;,
    &quot;Apple Apple Apple&quot;,
    &quot;香蕉 香蕉 Banana&quot;,
    &quot;Banana Banana Banana&quot;,
    &quot;草莓 草莓 Strawberry&quot;,
    &quot;Strawberry Strawberry Strawberry&quot;,
    &quot;葡萄 葡萄 Grape&quot;,
    &quot;Grape Grape Grape&quot;,
    &quot;橙子 橙子 Orange&quot;,
    &quot;Orange Orange Orange&quot;,
    &quot;西瓜 西瓜 Watermelon&quot;,
    &quot;Watermelon Watermelon Watermelon&quot;,
    &quot;桃子 桃子 Peach&quot;,
    &quot;Peach Peach Peach&quot;,
    &quot;梨 梨 Pear&quot;,
    &quot;Pear Pear Pear&quot;,
    &quot;樱桃 樱桃 Cherry&quot;,
    &quot;Cherry Cherry Cherry&quot;,
    &quot;柠檬 柠檬 Lemon&quot;,
    &quot;Lemon Lemon Lemon&quot;
  ]
}
```

```
{
  &quot;words&quot;: [
    &quot;苹果&quot;,
    &quot;香蕉&quot;,
    &quot;草莓&quot;,
    &quot;葡萄&quot;,
    &quot;橙子&quot;,
    &quot;西瓜&quot;,
    &quot;桃子&quot;,
    &quot;梨&quot;,
    &quot;樱桃&quot;,
    &quot;柠檬&quot;
  ]
}
```

```
{
  &quot;output&quot;: [
    &quot;https://s.coze.cn/t/BGj49efLhBA/&quot;,
    &quot;https://s.coze.cn/t/VgdIf9eyfF4/&quot;,
    &quot;https://s.coze.cn/t/xFxRAWi4Tdg/&quot;,
    &quot;https://s.coze.cn/t/LvQQdbHXelA/&quot;,
    &quot;https://s.coze.cn/t/reMTFk6du5o/&quot;,
    &quot;https://s.coze.cn/t/kRpBbrt8ago/&quot;,
    &quot;https://s.coze.cn/t/mVEJ0glDb5w/&quot;,
    &quot;https://s.coze.cn/t/_edNbeKh2V0/&quot;,
    &quot;https://s.coze.cn/t/9Nete41XgFQ/&quot;,
    &quot;https://s.coze.cn/t/oHETBd1OSmk/&quot;
  ]
}
```

```
{
  &quot;mp3_url&quot;: [
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c77c14c7-4e7f-4c45-aef4-e2939127c0ea.mp3?lk3s=da27ec82&amp;x-expires=1760243404&amp;x-signature=hYoQwOfdIl%2FAvbWPCTAdPJCrR7E%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_07c826da-d956-429f-affe-37219299900c.mp3?lk3s=da27ec82&amp;x-expires=1760243405&amp;x-signature=sWsTopPq8dkiCS75%2BnfpR39CgCM%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_9cec2c4c-1111-4e6d-b12d-b0fe0a9da90e.mp3?lk3s=da27ec82&amp;x-expires=1760243406&amp;x-signature=PfEQpaxQV4kU6UlkiahSiMN1ETg%3D&quot;,
    &quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_f5ea3b14-35ec-4cf3-94d5-c019a5cfdf3d.mp3?lk3s=da27ec82&amp;x-expires=1760243407&amp;x-signature=NAjw%2FlLx37I3RZeqzyMMXUGNY%2BQ%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_e87f8f53-459a-4b75-9688-a7aa24ccf3f0.mp3?lk3s=da27ec82&amp;x-expires=1760243408&amp;x-signature=b86%2B6uei4pTZdMe02W%2BtfiyPjzE%3D&quot;,
    &quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_0968cfbc-6ee5-407e-8452-318d7227b9f6.mp3?lk3s=da27ec82&amp;x-expires=1760243409&amp;x-signature=87vgBJpYa%2BfhMPx1UZQMl%2B5izQ0%3D&quot;,
    &quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_94fa59b7-bba8-428a-a72f-bbf3b60ca728.mp3?lk3s=da27ec82&amp;x-expires=1760243411&amp;x-signature=09jmmQCnXJIf0wEu4Id1vESs4Ao%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_1f417dea-aa8b-4eb6-b7e0-9ed947d02391.mp3?lk3s=da27ec82&amp;x-expires=1760243412&amp;x-signature=Aok6LLzT4KtYC4WMPW2YDZoPPBg%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_b7354235-7b32-46b8-ad89-8136f7b42d3f.mp3?lk3s=da27ec82&amp;x-expires=1760243413&amp;x-signature=pQb%2BHf4seqeUAWbkMduR4%2Fn00ng%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_4f1ca636-1a1c-4738-8bc4-3a23ff0dc58e.mp3?lk3s=da27ec82&amp;x-expires=1760243414&amp;x-signature=ee11Je6ED%2Be9iBWb8DpI1WU53BQ%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_848e4e8e-d041-4859-bb59-b35106b4cc59.mp3?lk3s=da27ec82&amp;x-expires=1760243416&amp;x-signature=AWJBdGgPT4GnVoImYE9Pky%2Bq1GM%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_759e4959-2c23-465f-aa78-cd4e1de86605.mp3?lk3s=da27ec82&amp;x-expires=1760243417&amp;x-signature=LZxRk2hLkFt7xXsZYUnl8g9TMDQ%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ab7c34e9-6717-410e-911b-b235546adb39.mp3?lk3s=da27ec82&amp;x-expires=1760243418&amp;x-signature=JWK4B8%2F6TLp%2FX6Pk98WsJK7OrI4%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_25cf3b8a-ca07-4343-b622-d7e698108640.mp3?lk3s=da27ec82&amp;x-expires=1760243419&amp;x-signature=IxYkAlk6lOksOiFqLpU9sLyjCaY%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_21f7c9d0-01d5-471e-bd50-f18704076a70.mp3?lk3s=da27ec82&amp;x-expires=1760243421&amp;x-signature=sI%2BkxBriroftbMrM3AOjD7ZtOnQ%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_26c586ba-0fa8-4772-9482-7e654c12ed0f.mp3?lk3s=da27ec82&amp;x-expires=1760243422&amp;x-signature=BI2NHzidRLTbLZWatREDiii31Jk%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ea03cc02-4493-40ec-b8e2-f86bcff8c7df.mp3?lk3s=da27ec82&amp;x-expires=1760243423&amp;x-signature=sc97Qgf2cZ1xORDgRI%2B0jOeWwf0%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_d3e9ec37-38ff-4c0e-ab82-544c045d9063.mp3?lk3s=da27ec82&amp;x-expires=1760243424&amp;x-signature=lVyxRRg2hnKf73gZIGt2sPRqz3E%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c69f93e5-f196-4261-b409-0f69be61583f.mp3?lk3s=da27ec82&amp;x-expires=1760243425&amp;x-signature=Hub%2FMLZR%2F%2F5Z%2Bvpgt89AoBhKMFc%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_bfbb9dd0-3921-49a2-95b9-9db6a52f5360.mp3?lk3s=da27ec82&amp;x-expires=1760243426&amp;x-signature=4VKFwZPm0ZzGyvQrPWCn988Iicw%3D&quot;
  ],
  &quot;duration_list&quot;: [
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
    2.088,
    1.44
  ]
}
```

```
{
  &quot;images&quot;: [
    &quot;https://s.coze.cn/t/BGj49efLhBA/&quot;,
    &quot;https://s.coze.cn/t/VgdIf9eyfF4/&quot;,
    &quot;https://s.coze.cn/t/xFxRAWi4Tdg/&quot;,
    &quot;https://s.coze.cn/t/LvQQdbHXelA/&quot;,
    &quot;https://s.coze.cn/t/reMTFk6du5o/&quot;,
    &quot;https://s.coze.cn/t/kRpBbrt8ago/&quot;,
    &quot;https://s.coze.cn/t/mVEJ0glDb5w/&quot;,
    &quot;https://s.coze.cn/t/_edNbeKh2V0/&quot;,
    &quot;https://s.coze.cn/t/9Nete41XgFQ/&quot;,
    &quot;https://s.coze.cn/t/oHETBd1OSmk/&quot;
  ],
  &quot;mp3_durations&quot;: [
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
    2.088,
    1.44
  ],
  &quot;mp3_url&quot;: [
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c77c14c7-4e7f-4c45-aef4-e2939127c0ea.mp3?lk3s=da27ec82&amp;x-expires=1760243404&amp;x-signature=hYoQwOfdIl%2FAvbWPCTAdPJCrR7E%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_07c826da-d956-429f-affe-37219299900c.mp3?lk3s=da27ec82&amp;x-expires=1760243405&amp;x-signature=sWsTopPq8dkiCS75%2BnfpR39CgCM%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_9cec2c4c-1111-4e6d-b12d-b0fe0a9da90e.mp3?lk3s=da27ec82&amp;x-expires=1760243406&amp;x-signature=PfEQpaxQV4kU6UlkiahSiMN1ETg%3D&quot;,
    &quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_f5ea3b14-35ec-4cf3-94d5-c019a5cfdf3d.mp3?lk3s=da27ec82&amp;x-expires=1760243407&amp;x-signature=NAjw%2FlLx37I3RZeqzyMMXUGNY%2BQ%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_e87f8f53-459a-4b75-9688-a7aa24ccf3f0.mp3?lk3s=da27ec82&amp;x-expires=1760243408&amp;x-signature=b86%2B6uei4pTZdMe02W%2BtfiyPjzE%3D&quot;,
    &quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_0968cfbc-6ee5-407e-8452-318d7227b9f6.mp3?lk3s=da27ec82&amp;x-expires=1760243409&amp;x-signature=87vgBJpYa%2BfhMPx1UZQMl%2B5izQ0%3D&quot;,
    &quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_94fa59b7-bba8-428a-a72f-bbf3b60ca728.mp3?lk3s=da27ec82&amp;x-expires=1760243411&amp;x-signature=09jmmQCnXJIf0wEu4Id1vESs4Ao%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_1f417dea-aa8b-4eb6-b7e0-9ed947d02391.mp3?lk3s=da27ec82&amp;x-expires=1760243412&amp;x-signature=Aok6LLzT4KtYC4WMPW2YDZoPPBg%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_b7354235-7b32-46b8-ad89-8136f7b42d3f.mp3?lk3s=da27ec82&amp;x-expires=1760243413&amp;x-signature=pQb%2BHf4seqeUAWbkMduR4%2Fn00ng%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_4f1ca636-1a1c-4738-8bc4-3a23ff0dc58e.mp3?lk3s=da27ec82&amp;x-expires=1760243414&amp;x-signature=ee11Je6ED%2Be9iBWb8DpI1WU53BQ%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_848e4e8e-d041-4859-bb59-b35106b4cc59.mp3?lk3s=da27ec82&amp;x-expires=1760243416&amp;x-signature=AWJBdGgPT4GnVoImYE9Pky%2Bq1GM%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_759e4959-2c23-465f-aa78-cd4e1de86605.mp3?lk3s=da27ec82&amp;x-expires=1760243417&amp;x-signature=LZxRk2hLkFt7xXsZYUnl8g9TMDQ%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ab7c34e9-6717-410e-911b-b235546adb39.mp3?lk3s=da27ec82&amp;x-expires=1760243418&amp;x-signature=JWK4B8%2F6TLp%2FX6Pk98WsJK7OrI4%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_25cf3b8a-ca07-4343-b622-d7e698108640.mp3?lk3s=da27ec82&amp;x-expires=1760243419&amp;x-signature=IxYkAlk6lOksOiFqLpU9sLyjCaY%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_21f7c9d0-01d5-471e-bd50-f18704076a70.mp3?lk3s=da27ec82&amp;x-expires=1760243421&amp;x-signature=sI%2BkxBriroftbMrM3AOjD7ZtOnQ%3D&quot;,
    &quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_26c586ba-0fa8-4772-9482-7e654c12ed0f.mp3?lk3s=da27ec82&amp;x-expires=1760243422&amp;x-signature=BI2NHzidRLTbLZWatREDiii31Jk%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ea03cc02-4493-40ec-b8e2-f86bcff8c7df.mp3?lk3s=da27ec82&amp;x-expires=1760243423&amp;x-signature=sc97Qgf2cZ1xORDgRI%2B0jOeWwf0%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_d3e9ec37-38ff-4c0e-ab82-544c045d9063.mp3?lk3s=da27ec82&amp;x-expires=1760243424&amp;x-signature=lVyxRRg2hnKf73gZIGt2sPRqz3E%3D&quot;,
    &quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c69f93e5-f196-4261-b409-0f69be61583f.mp3?lk3s=da27ec82&amp;x-expires=1760243425&amp;x-signature=Hub%2FMLZR%2F%2F5Z%2Bvpgt89AoBhKMFc%3D&quot;,
    &quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_bfbb9dd0-3921-49a2-95b9-9db6a52f5360.mp3?lk3s=da27ec82&amp;x-expires=1760243426&amp;x-signature=4VKFwZPm0ZzGyvQrPWCn988Iicw%3D&quot;
  ],
  &quot;texts&quot;: [
    &quot;苹果 苹果 Apple&quot;,
    &quot;Apple Apple Apple&quot;,
    &quot;香蕉 香蕉 Banana&quot;,
    &quot;Banana Banana Banana&quot;,
    &quot;草莓 草莓 Strawberry&quot;,
    &quot;Strawberry Strawberry Strawberry&quot;,
    &quot;葡萄 葡萄 Grape&quot;,
    &quot;Grape Grape Grape&quot;,
    &quot;橙子 橙子 Orange&quot;,
    &quot;Orange Orange Orange&quot;,
    &quot;西瓜 西瓜 Watermelon&quot;,
    &quot;Watermelon Watermelon Watermelon&quot;,
    &quot;桃子 桃子 Peach&quot;,
    &quot;Peach Peach Peach&quot;,
    &quot;梨 梨 Pear&quot;,
    &quot;Pear Pear Pear&quot;,
    &quot;樱桃 樱桃 Cherry&quot;,
    &quot;Cherry Cherry Cherry&quot;,
    &quot;柠檬 柠檬 Lemon&quot;,
    &quot;Lemon Lemon Lemon&quot;
  ]
}
```

```
{
  &quot;audios&quot;: &quot;[{\&quot;audio_url\&quot;: \&quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c77c14c7-4e7f-4c45-aef4-e2939127c0ea.mp3?lk3s=da27ec82&amp;x-expires=1760243404&amp;x-signature=hYoQwOfdIl%2FAvbWPCTAdPJCrR7E%3D\&quot;, \&quot;duration\&quot;: 1536000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 0, \&quot;end\&quot;: 1536000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_07c826da-d956-429f-affe-37219299900c.mp3?lk3s=da27ec82&amp;x-expires=1760243405&amp;x-signature=sWsTopPq8dkiCS75%2BnfpR39CgCM%3D\&quot;, \&quot;duration\&quot;: 1464000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 1536000.0, \&quot;end\&quot;: 3000000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_9cec2c4c-1111-4e6d-b12d-b0fe0a9da90e.mp3?lk3s=da27ec82&amp;x-expires=1760243406&amp;x-signature=PfEQpaxQV4kU6UlkiahSiMN1ETg%3D\&quot;, \&quot;duration\&quot;: 1800000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 3000000.0, \&quot;end\&quot;: 4800000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_f5ea3b14-35ec-4cf3-94d5-c019a5cfdf3d.mp3?lk3s=da27ec82&amp;x-expires=1760243407&amp;x-signature=NAjw%2FlLx37I3RZeqzyMMXUGNY%2BQ%3D\&quot;, \&quot;duration\&quot;: 1704000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 4800000.0, \&quot;end\&quot;: 6504000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_e87f8f53-459a-4b75-9688-a7aa24ccf3f0.mp3?lk3s=da27ec82&amp;x-expires=1760243408&amp;x-signature=b86%2B6uei4pTZdMe02W%2BtfiyPjzE%3D\&quot;, \&quot;duration\&quot;: 1992000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 6504000.0, \&quot;end\&quot;: 8496000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_0968cfbc-6ee5-407e-8452-318d7227b9f6.mp3?lk3s=da27ec82&amp;x-expires=1760243409&amp;x-signature=87vgBJpYa%2BfhMPx1UZQMl%2B5izQ0%3D\&quot;, \&quot;duration\&quot;: 1920000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 8496000.0, \&quot;end\&quot;: 10416000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf9-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_94fa59b7-bba8-428a-a72f-bbf3b60ca728.mp3?lk3s=da27ec82&amp;x-expires=1760243411&amp;x-signature=09jmmQCnXJIf0wEu4Id1vESs4Ao%3D\&quot;, \&quot;duration\&quot;: 1632000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 10416000.0, \&quot;end\&quot;: 12048000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_1f417dea-aa8b-4eb6-b7e0-9ed947d02391.mp3?lk3s=da27ec82&amp;x-expires=1760243412&amp;x-signature=Aok6LLzT4KtYC4WMPW2YDZoPPBg%3D\&quot;, \&quot;duration\&quot;: 1344000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 12048000.0, \&quot;end\&quot;: 13392000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_b7354235-7b32-46b8-ad89-8136f7b42d3f.mp3?lk3s=da27ec82&amp;x-expires=1760243413&amp;x-signature=pQb%2BHf4seqeUAWbkMduR4%2Fn00ng%3D\&quot;, \&quot;duration\&quot;: 1704000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 13392000.0, \&quot;end\&quot;: 15096000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_4f1ca636-1a1c-4738-8bc4-3a23ff0dc58e.mp3?lk3s=da27ec82&amp;x-expires=1760243414&amp;x-signature=ee11Je6ED%2Be9iBWb8DpI1WU53BQ%3D\&quot;, \&quot;duration\&quot;: 1848000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 15096000.0, \&quot;end\&quot;: 16944000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_848e4e8e-d041-4859-bb59-b35106b4cc59.mp3?lk3s=da27ec82&amp;x-expires=1760243416&amp;x-signature=AWJBdGgPT4GnVoImYE9Pky%2Bq1GM%3D\&quot;, \&quot;duration\&quot;: 1872000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 16944000.0, \&quot;end\&quot;: 18816000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_759e4959-2c23-465f-aa78-cd4e1de86605.mp3?lk3s=da27ec82&amp;x-expires=1760243417&amp;x-signature=LZxRk2hLkFt7xXsZYUnl8g9TMDQ%3D\&quot;, \&quot;duration\&quot;: 2280000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 18816000.0, \&quot;end\&quot;: 21096000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ab7c34e9-6717-410e-911b-b235546adb39.mp3?lk3s=da27ec82&amp;x-expires=1760243418&amp;x-signature=JWK4B8%2F6TLp%2FX6Pk98WsJK7OrI4%3D\&quot;, \&quot;duration\&quot;: 1632000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 21096000.0, \&quot;end\&quot;: 22728000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_25cf3b8a-ca07-4343-b622-d7e698108640.mp3?lk3s=da27ec82&amp;x-expires=1760243419&amp;x-signature=IxYkAlk6lOksOiFqLpU9sLyjCaY%3D\&quot;, \&quot;duration\&quot;: 1536000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 22728000.0, \&quot;end\&quot;: 24264000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_21f7c9d0-01d5-471e-bd50-f18704076a70.mp3?lk3s=da27ec82&amp;x-expires=1760243421&amp;x-signature=sI%2BkxBriroftbMrM3AOjD7ZtOnQ%3D\&quot;, \&quot;duration\&quot;: 1560000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 24264000.0, \&quot;end\&quot;: 25824000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf6-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_26c586ba-0fa8-4772-9482-7e654c12ed0f.mp3?lk3s=da27ec82&amp;x-expires=1760243422&amp;x-signature=BI2NHzidRLTbLZWatREDiii31Jk%3D\&quot;, \&quot;duration\&quot;: 1344000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 25824000.0, \&quot;end\&quot;: 27168000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_ea03cc02-4493-40ec-b8e2-f86bcff8c7df.mp3?lk3s=da27ec82&amp;x-expires=1760243423&amp;x-signature=sc97Qgf2cZ1xORDgRI%2B0jOeWwf0%3D\&quot;, \&quot;duration\&quot;: 1632000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 27168000.0, \&quot;end\&quot;: 28800000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_d3e9ec37-38ff-4c0e-ab82-544c045d9063.mp3?lk3s=da27ec82&amp;x-expires=1760243424&amp;x-signature=lVyxRRg2hnKf73gZIGt2sPRqz3E%3D\&quot;, \&quot;duration\&quot;: 1608000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 28800000.0, \&quot;end\&quot;: 30408000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf26-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_c69f93e5-f196-4261-b409-0f69be61583f.mp3?lk3s=da27ec82&amp;x-expires=1760243425&amp;x-signature=Hub%2FMLZR%2F%2F5Z%2Bvpgt89AoBhKMFc%3D\&quot;, \&quot;duration\&quot;: 2088000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 30408000.0, \&quot;end\&quot;: 32496000.0}, {\&quot;audio_url\&quot;: \&quot;https://lf3-appstore-sign.oceancloudapi.com/ocean-cloud-tos/VolcanoUserVoice/speech_7426720361753903141_bfbb9dd0-3921-49a2-95b9-9db6a52f5360.mp3?lk3s=da27ec82&amp;x-expires=1760243426&amp;x-signature=4VKFwZPm0ZzGyvQrPWCn988Iicw%3D\&quot;, \&quot;duration\&quot;: 1440000.0, \&quot;volume\&quot;: 10, \&quot;start\&quot;: 32496000.0, \&quot;end\&quot;: 33936000.0}]&quot;,
  &quot;images&quot;: &quot;[{\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/BGj49efLhBA/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 0, \&quot;end\&quot;: 3000000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/VgdIf9eyfF4/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 3000000.0, \&quot;end\&quot;: 6504000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/xFxRAWi4Tdg/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 6504000.0, \&quot;end\&quot;: 10416000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/LvQQdbHXelA/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 10416000.0, \&quot;end\&quot;: 13392000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/reMTFk6du5o/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 13392000.0, \&quot;end\&quot;: 16944000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/kRpBbrt8ago/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 16944000.0, \&quot;end\&quot;: 21096000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/mVEJ0glDb5w/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 21096000.0, \&quot;end\&quot;: 24264000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/_edNbeKh2V0/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 24264000.0, \&quot;end\&quot;: 27168000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/9Nete41XgFQ/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 27168000.0, \&quot;end\&quot;: 30408000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}, {\&quot;image_url\&quot;: \&quot;https://s.coze.cn/t/oHETBd1OSmk/\&quot;, \&quot;width\&quot;: 1920, \&quot;height\&quot;: 1080, \&quot;start\&quot;: 30408000.0, \&quot;end\&quot;: 33936000.0, \&quot;in_animation\&quot;: \&quot;\\u5c55\\u5f00\&quot;, \&quot;out_animation\&quot;: \&quot;\\u70df\\u96fe\\u5f39\&quot;, \&quot;loop_animation\&quot;: \&quot;\&quot;, \&quot;in_animation_duration\&quot;: 20000, \&quot;out_animation_duration\&quot;: 20000}]&quot;,
  &quot;texts&quot;: &quot;[{\&quot;text\&quot;: \&quot;\\u82f9\\u679c \\u82f9\\u679c Apple\&quot;, \&quot;start\&quot;: 0, \&quot;end\&quot;: 1536000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Apple Apple Apple\&quot;, \&quot;start\&quot;: 1536000.0, \&quot;end\&quot;: 3000000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u9999\\u8549 \\u9999\\u8549 Banana\&quot;, \&quot;start\&quot;: 3000000.0, \&quot;end\&quot;: 4800000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Banana Banana Banana\&quot;, \&quot;start\&quot;: 4800000.0, \&quot;end\&quot;: 6504000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u8349\\u8393 \\u8349\\u8393 Strawberry\&quot;, \&quot;start\&quot;: 6504000.0, \&quot;end\&quot;: 8496000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Strawberry Strawberry Strawberry\&quot;, \&quot;start\&quot;: 8496000.0, \&quot;end\&quot;: 10416000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u8461\\u8404 \\u8461\\u8404 Grape\&quot;, \&quot;start\&quot;: 10416000.0, \&quot;end\&quot;: 12048000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Grape Grape Grape\&quot;, \&quot;start\&quot;: 12048000.0, \&quot;end\&quot;: 13392000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u6a59\\u5b50 \\u6a59\\u5b50 Orange\&quot;, \&quot;start\&quot;: 13392000.0, \&quot;end\&quot;: 15096000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Orange Orange Orange\&quot;, \&quot;start\&quot;: 15096000.0, \&quot;end\&quot;: 16944000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u897f\\u74dc \\u897f\\u74dc Watermelon\&quot;, \&quot;start\&quot;: 16944000.0, \&quot;end\&quot;: 18816000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Watermelon Watermelon Watermelon\&quot;, \&quot;start\&quot;: 18816000.0, \&quot;end\&quot;: 21096000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u6843\\u5b50 \\u6843\\u5b50 Peach\&quot;, \&quot;start\&quot;: 21096000.0, \&quot;end\&quot;: 22728000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Peach Peach Peach\&quot;, \&quot;start\&quot;: 22728000.0, \&quot;end\&quot;: 24264000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u68a8 \\u68a8 Pear\&quot;, \&quot;start\&quot;: 24264000.0, \&quot;end\&quot;: 25824000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Pear Pear Pear\&quot;, \&quot;start\&quot;: 25824000.0, \&quot;end\&quot;: 27168000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u6a31\\u6843 \\u6a31\\u6843 Cherry\&quot;, \&quot;start\&quot;: 27168000.0, \&quot;end\&quot;: 28800000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Cherry Cherry Cherry\&quot;, \&quot;start\&quot;: 28800000.0, \&quot;end\&quot;: 30408000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;\\u67e0\\u6aac \\u67e0\\u6aac Lemon\&quot;, \&quot;start\&quot;: 30408000.0, \&quot;end\&quot;: 32496000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}, {\&quot;text\&quot;: \&quot;Lemon Lemon Lemon\&quot;, \&quot;start\&quot;: 32496000.0, \&quot;end\&quot;: 33936000.0, \&quot;in_animation\&quot;: \&quot;\&quot;, \&quot;out_animation\&quot;: \&quot;\&quot;}]&quot;,
  &quot;effect_infos&quot;: &quot;[{\&quot;effect_title\&quot;: \&quot;\\u91d1\\u7c89\\u95ea\\u95ea\&quot;, \&quot;start\&quot;: 0, \&quot;end\&quot;: 33936000.0}]&quot;,
  &quot;bg_mp3&quot;: &quot;[{\&quot;audio_url\&quot;: \&quot; https://ve-template-0920.oss-cn-shanghai.aliyuncs.com/output_video/fewrwer3245467fgg345.mp3\&quot;, \&quot;duration\&quot;: 33936000.0, \&quot;volume\&quot;: 0.5, \&quot;start\&quot;: 0, \&quot;end\&quot;: 33936000.0}]&quot;
}
```

```
{
  &quot;draft_url&quot;: &quot;https://ts.fyshark.com/#/cozeToJianyin?drafId=https://video-snot-12220.oss-cn-shanghai.aliyuncs.com/2025-10-09/draft/38518174-bc13-431a-83b9-bb2de9f28bfc.json&quot;,
  &quot;output&quot;: [
    &quot;苹果&quot;,
    &quot;香蕉&quot;,
    &quot;草莓&quot;,
    &quot;葡萄&quot;,
    &quot;橙子&quot;,
    &quot;西瓜&quot;,
    &quot;桃子&quot;,
    &quot;梨&quot;,
    &quot;樱桃&quot;,
    &quot;柠檬&quot;
  ]
}
```

![](img/533034a51b51e8367985d1c5f88e3257.png)

```
# 角色
你是一个优秀的歌词编曲家，擅长给启蒙儿歌作词

# 要求
如果用户输入了主题，则根据用户输入的主题随机生成10个儿歌句子

# 格式限制
请严格按照下方案例输出的格式
“中文 中文 英文
英文 英文 英文”
为一个动物句子，请严格按照我的要求，不要出现数字等不必要的文案

## 案例输出
猫 猫 Cat
Cat Cat Cat
狗 狗 Dog
Dog Dog Dog
兔子 兔子 Rabbit
Rabbit Rabbit Rabbit
鸟 鸟 Bird
Bird Bird Bird
鱼 鱼 Fish
Fish Fish Fish
```

```

async def main(args: Args) -&gt; Output:
    # 1 固定模板，后期不需要 懂
    params = args.params
    # 2 取出用户输入的contents
    contents=params[&#x27;contents&#x27;]

    # 3 把字符串按 \n 分割，分割后，放到 列表中
    infos=[info for info in contents.split(&#x27;\n&#x27;) if info.strip()]

    # 构建输出对象
    ret: Output = {
        &quot;infos&quot;:infos, 

    }
    return ret

```

```
async def main(args: Args) -&gt; Output:
    params = args.params
    # 1 取出输入
    infos=params[&quot;infos&quot;]
    &#x27;&#x27;&#x27;
    [ 
     &quot;电视 电视 Television&quot;,                # index:0    info:   电视 电视 Television      
     &quot;Television Television Television&quot;,  # index:1    info: Television Television Television 
      &quot;冰箱 冰箱 Refrigerator&quot;,             # index:2    info:   冰箱 冰箱 Refrigerator 
      &quot;Refrigerator Refrigerator Refrigerator&quot;，# index:3    info:Refrigerator Refrigerat 
    ]
    
    
    [
    &quot;电视&quot;,
    &quot;冰箱&quot;
    ]
    &#x27;&#x27;&#x27;
    # 2 处理成我们想要的格式
    words=[]
    for index,info in enumerate(infos):
        if index % 2==0: # 对2能整除
            word=info.split(&quot; &quot;)[0]
            words.append(word)
    ret: Output = {
        &quot;words&quot;:words, 
    }
    return ret
```

```
# 角色
你是一个优秀的AI绘画描述词生成家，擅长把输入的文字{{word}}生成一份适用于AI绘画的描述词

# 要求
一个文字只需要生成一份描述词，不要同一个文字生成多份，需要根据文字，自由描述当前文字，此描述词用来绘制启蒙儿歌图片，需要适用于小孩观众的特性，不要出现案例输出文案，输出只针对文字内容，请严格按照我的要求回答

# 格式要求
一定要是角色+场景+角色的行为

## 案例输出：
狗，在院子中，在快乐的玩耍
冰箱，小朋友打开冰箱，拿出雪糕快乐的吃
```

```
细腻的细节处理，主体突出, 高光，强光，水灵灵，丰富可爱的微笑表情，背景虚化，8K，高品质，高分辨率，3D效果，3D卡通风格，{{prompt}}
```

```
import json

async def main(args: Args) -&gt; Output:
    params = args.params
    # 1定义一些变量---》输出用---》后续制作视频需要
    audios = []
    images = []
    texts = []
    start = 0

    # 2 添加音频和字母素材
    for index,_ in enumerate(params[&#x27;mp3_url&#x27;]):
        end=start+ params[&#x27;mp3_durations&#x27;][index] * 1000000
        #增加音频
        audios.append({ &quot;audio_url&quot;: params[&#x27;mp3_url&#x27;][index], &quot;duration&quot;: params[&#x27;mp3_durations&#x27;][index] * 1000000,&quot;volume&quot;:10, &quot;start&quot;: start, &quot;end&quot;: end })
        texts.append({ &quot;text&quot;: params[&#x27;texts&#x27;][index], &quot;start&quot;: start, &quot;end&quot;: end, &quot;in_animation&quot;: &#x27;&#x27;, &quot;out_animation&quot;: &#x27;&#x27; })
        start = end

    image_start = 0

    # 3 添加图片素材
    for index,_ in enumerate(params[&#x27;images&#x27;]):
        end = image_start + (params[&#x27;mp3_durations&#x27;][index * 2] + params[&#x27;mp3_durations&#x27;][index * 2 + 1]) * 1000000
        images.append({
            &quot;image_url&quot;: params[&#x27;images&#x27;][index],
            &quot;width&quot;: 1920,
            &quot;height&quot;: 1080,
            &quot;start&quot;: image_start,
            &quot;end&quot;: end,
            &quot;in_animation&quot;: &quot;展开&quot;,  #对应剪映的入场动画名字   可选
            &quot;out_animation&quot;: &quot;烟雾弹&quot;, #对应剪映的出场动画名字。可选
            &quot;loop_animation&quot;: &quot;&quot;,  #对应剪映的组合动画名字    可选
            &quot;in_animation_duration&quot;: 20000, #对应剪映的入场动画时长  可选
            &quot;out_animation_duration&quot;: 20000 #对应剪映的出场动画时长  可选
        })
        image_start = end

    # 4 处理视频格式
    effect_infos = [{
        &quot;effect_title&quot;: &quot;金粉闪闪&quot;,
        &quot;start&quot;: 0,
        &quot;end&quot;: start
    }]

    # 5 处理背景音乐
    bg_mp3 = [
        {
            &quot;audio_url&quot;: &quot; https://ve-template-0920.oss-cn-shanghai.aliyuncs.com/output_video/fewrwer3245467fgg345.mp3&quot;,
            &quot;duration&quot;: start,
            &quot;volume&quot;:0.5,#音量
            &quot;start&quot;: 0,
            &quot;end&quot;: start
        }
    ]

    # 6 构建好的输出
    ret: Output = {
        &#x27;audios&#x27;: json.dumps(audios),
        &#x27;images&#x27;: json.dumps(images),
        &#x27;texts&#x27;: json.dumps(texts),
        &#x27;effect_infos&#x27;: json.dumps(effect_infos),
        &#x27;bg_mp3&#x27;: json.dumps(bg_mp3)

    }
    return ret
```

送给初学者朋友：希望这份内容能对你有所帮助，如果觉得有用，欢迎点个赞支持一下。

> 将学习视作信仰，把分享视作美德。
