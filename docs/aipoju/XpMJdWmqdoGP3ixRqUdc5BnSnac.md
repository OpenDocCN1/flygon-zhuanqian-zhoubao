# 中英文儿歌视频制作coze工作流-保姆级教程-包教包会的那种

> 来源：[https://ncnrhrn6vjdu.feishu.cn/docx/XpMJdWmqdoGP3ixRqUdc5BnSnac](https://ncnrhrn6vjdu.feishu.cn/docx/XpMJdWmqdoGP3ixRqUdc5BnSnac)

# 关于作者：二康，70后Java后端程序员，聚焦AI智能体和ai编程领域

今天结合具体的实操案例，来帮大家从0到1手撸一个中英文儿歌视频制作coze工作流，包括设计思路和具体流程 希望对小白的朋友能有一些帮助。

# 工作流的功能介绍

主要功能：根据一个主题，生成对应中英文儿歌的视频

工作流的用途： 主要用于给儿童学习英语单词启蒙

## 工作流截图：

![](img/218eebda756ebea1d47f52ab5c90f76a.png)

## 生成的相关视频截图：

![](img/77e98025eb8e1cee84d9ec549125dd1e.png)

最终生成的视频：

![](img/5a7613963d753d7075dc7d093a5e05a4.png)

[中英文儿歌视频demo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ms7obUfCtoreNvxsS3ocakBznue)

# 视频素材组成分析

实现工作流，主要需要对业务流程必须先梳理清楚，通过倒推法，一步步组成工作流，选择合适的大模型和插件工具实现。

分析视频素材组成：

该视频的素材主要包括如下：

图片素材：一系列图片

文字素材：单词和汉字的文字

音乐素材-背景音乐： 背景音乐

音乐素材-单词字幕音频素材

特效素材：金粉闪闪效果

因此要实现这些素材的生成就需要如下：

大模型生成文字：根据主题生成单词文案包含汉字和英文单词

图片生成： 需要AI绘画提示词，根据主题生成提示词，需要大模型插件。

音频字幕：需要根据文字生成语音，需要语音合成的插件

根据图片素材生成视频： 需要视频合成-剪映小助手插件

设计流程如下图：

![](img/943f17911994ea1627c46a73b59e921f.png)

因此根据结果倒推需要如下插件和节点

# 工作流节点拆解和步骤

工作流成图如下：

包括如下节点和步骤：

1.  开始节点

1.  大模型-文案生成节点

1.  代码节点1：处理文案

1.  代码节点2：处理文案

1.  文案图片提示词生成节点

1.  循环文案图片生成节点

1.  循环文案字幕音频生成节点和音频时长数据生成插件节点

1.  代码节点-素材数据格式整理

1.  视频制作-使用视频合成-剪映小助手 合成各个素材元素，添加到草稿中

1.  结束节点：获取得到草稿地址

1.  下载视频素材：根据草稿地址使用剪映小助手下载视频素材各种数据

1.  剪映专业版软件打开草稿，查看视频效果，导出视频

# 工作流搭建具体步骤

打开扣子地址： https://www.coze.cn/

登录后，点 开发平台

![](img/1433ee4939378376a4753258205c58ad.png)

点开-资源库-新建工作流 输入名称（必须英文或拼音数字 不能使用中文）和描述即可。根据自己实际填写即可。

![](img/5f538f8c2582ebc789903b411cff5a23.png)

执行后出现设计界面

![](img/bc93af6b9cff643a1fb469d2d71be5bc.png)

根据如下具体的操作步骤，直接搭建即可。每一步需要添加不同的节点和插件，按照步骤添加即可。

##      4.1 开始节点：

![](img/1249384e811b60586c8c3b024db614a4.png)

说明：输入参数: input 类型：字符串  字段说明： 该字段表示单词的主题。比如： 动物，蔬菜 等

## 4.2 大模型节点生成文案：

![](img/135dacb4c6b20735494be4240b0bc3ad.png)

系统提示词和用户提示词如下：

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

说明： 该节点使用代码处理大模型生成的文案

```
把文案文本内容，通过换行\r 把文案字符串换砖为数组
```

具体代码节点：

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

注意：参数名称和类型严格按照截图的设置和输入

## 4.4 代码节点：生成图片文案

![](img/36fcdc5264c91b8b851d04cb0e319b8c.png)

注意选择代码为python 代码如下：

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

## 4.5 循环节点：循环生成图片

![](img/dda07c3dc86feb925a2b19302975866c.png)

循环体内结构：

![](img/def5196ffe0f22ef07137af4e3dc318b.png)

包括两部分： 大模型节点和图片生成节点：

大模型节点：根据主题单词，生成对应的图片提示词

大模型节点：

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

图片生成节点：根据上述的图片提示词，生成图片：

![](img/71fdc937f06799ab55c1756674d07203.png)

正向提示词

```
细腻的细节处理，主体突出, 高光，强光，水灵灵，丰富可爱的微笑表情，背景虚化，8K，高品质，高分辨率，3D效果，3D卡通风格，{{prompt}}
```

输出按照默认即可

## 4.6 循环生成音频 ：根据文案语音合成

![](img/b1c9cb6488120d50022eaf598c2e7b19.png)

循环节点

![](img/8313fd3764a6dc560484c8474239f70a.png)

循环体的结构：

包括两部分：生成音频和获取声音的时长

![](img/e463833c0621ee7e5d50ab8f3d7f72e1.png)

按照截图输入文案和表情即可

获取声音时长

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

代码节点：作用把视频需要的数据转换为下一步剪映小助手需要的格式

## 4.8  创建草稿：剪映下助手插件

![](img/29f86b780f24b602cba13183dec55df8.png)

## 4.9. 草稿中增加 图片素材：剪映下助手插件

![](img/56f28b4959baecf61b452e69085d3486.png)

## 4.10 草稿中增加 字幕素材：剪映下助手插件

![](img/19c784f271ccac50f79d40fd792b6ade.png)

## 4.11. 草稿中增加 特效素材：剪映下助手插件

![](img/a755d7fa4da5f0fde6fc3c0ca9cc1c84.png)

## 4.12. 草稿中增加 背景音乐素材：剪映下助手插件

![](img/f426ff381900ec7c75c1fd1109aac34c.png)

## 4.13. 草稿中增加 单词阅读音乐素材：剪映下助手插件

![](img/0e0ec83a653d21ed249560a8faaf86b7.png)

## 4.14 保存草稿：剪映下助手插件

![](img/07bf911e73beccf34a0ce4caa426e00f.png)

## 4.15 结束节点

![](img/b2cd9013f5094cde093c70ccb5e73adc.png)

输出草稿地址：下一步 导出素材使用。

到此coze工作流配置搭建全部完成。

## 工作流试运行：执行试运行 输入主题即可：

主题：如 动物，蔬菜，水果 等

# 运行完是个地址：

https://ts.fyshark.com/#/cozeToJianyin?drafId=https://video-snot-12220.oss-cn-shanghai.aliyuncs.com/2025-11-15/draft/49a0ce1a-8b7a-40a3-bc9c-ed4ddf5af3c1.json

![](img/4ab9f13325ac83871659ee47eac47421.png)

小助手输入 草稿地址下载视频：

![](img/f8d914a04f73362d267887dde0106043.png)

下载成功后，剪映打开最新草草稿就是最新的视频

# 相关软件和工具下载和安装

##    5.1 剪映专业版软件

下载地址： 剪映官方下载：https://www.capcut.cn/

安装方式：直接点击安装即可

配置：注意配置草稿路径

##    5.2 剪映小助手

下载地址：https://www.51aigc.cc/#/home?user_id=359818

安装方式：直接点击安装即可

配置：**草稿路径和剪映草稿路径要一致。**

![](img/a19e347ce2252db69b147aa8bb63bc63.png)

# 关于工作流优化和修改

1. 如何更换背景音乐

修改代码节点

2. 如何修改单词的数量

修改文案提示词

3. 如何修改字幕的位置

修改小小助手字幕插件节点

4. 如何修改图片的风格

修改图片生成提示词节点

5. 如何修改特效

修改整理素材代码节点

6. 如何修改图片的数量

修改文案生成提示词

7. 如何修改音频音色

修改语音合成节点 选择音色

8. 如何修改字幕的颜色和大小字体

修改小助手添加字幕节点颜色配置

# 如何把工作流封装为智能体

新建智能体，在智能体中引用工作流即可

# 关于工作流的导入导出方法

有几种方式：

8.1 关于txt文件导入导出

导出只能导出出了开始和结束节点的内容

导入时候需要重新设置开始和结束节点的内容和参数设置

直接复制粘贴txt文件即可。新建工作流，然后复制粘贴txt内容即可。

8.2 导出压缩文件导入导出

需要开会员9.9即可。

可以直接导出导入，直接菜单提示即可。

![](img/d9fecaeb7c3a1287c86db144f120e50a.png)

# 关于工作流常见问题汇总

1. 测试的主题有哪些？

可以是 动物，植物，蔬菜，颜色，生活用品 ，玩具 等

2. 资源消耗资源分不够报错

需要充值9.9会员即可。

3. 剪映小助手下载资源报错,不能下载资源

注意检查各个素材在工作流中是否成功生成，检查MP3文件和背景音乐地址是否能正常打开。

4. 如何检查工作流节点的执行结果是否正常?

展开每个节点的输入数据节点数据，检查数据是否正确包括格式是否正确。

5. 小助手下载后但是剪映中没有？

检查小助手和剪映射的草稿地址目录是否一致。

6. 小助手下载素材时候报错？

请检查草稿地址是否正确，地址不要有双引号，应该是标准的url地址。

# 关于代码节点的详细解析

##          1. 什么时候使用代码节点

代码节点一般是处理数据，整理数据为需要的格式。大模型处理后的数据格式不符合时候使用代码来处理，大部分是格式转换。

##          2. 为什么不用大模型节点而使用代码节点

大模型有时候也可以处理数据格式，但是需要消耗token，并且大模型有可能有幻觉，使用代码稳定，成本低，缺点是需要自己懂一些基本的代码。利用ai辅助可以生成代码节点的代码。

##          3. 代码节点的模板代码 python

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

# 关于智能体和工作流的变现方式

## 工作流教学收徒

## 工作流定制

## 卖做好的工作流

# 关于coze会员购买

**   **  工作流运行需要**消耗资源分**，因此需要购买会员，一般购买9.9的会员即可，一个月30000资源分

![](img/f5f04191a8ef0102d32fc2b01d5140a4.png)

# 如何查看资源分消耗情况

进入coze首页：https://www.coze.cn/home

![](img/0bc0408d5ad2bf991714dbc9423e102a.png)

---

点击左下角进去：

![](img/791a902085ea455aabbfae360a1dde08.png)

---

---

# 可复制版本提示词：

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

写在最后：希望对小白同学有点帮助，如果你喜欢这篇文章，请帮忙点个赞。

> 学习是一种信仰，分享是一种美德