# 肝10小时8千字吐血拆解《假如书籍会说话》coze智能体制作流程

> 来源：[https://lqgz7wouh4x.feishu.cn/docx/Ks7udXhrTo3qpvxd9egc20aQnjh](https://lqgz7wouh4x.feishu.cn/docx/Ks7udXhrTo3qpvxd9egc20aQnjh)

大家好，我是曾年轻，北漂6年程序员，破局行动家，24年底加入破局已有半年有余，之前定位泛类型AI工具类方向，现在看洋哥预测AI智能体方向爆火，而技术研发是我的优势，遂正逐步向AI工具 + 智能体细分领域转型。

6月份参加了MCP智能体行动营，发现这个行动营爆火，竟然上千人参加，而其中不少非程序员也在学习，看来挺多人都对这个方向挺感兴趣的。

学习智能体，首先，是学习概念，破局行动手册里有8万字的coze保姆级教程，

其次，最好的方式是拆解，拆解并学习别人的智能体制作流程。

**而本文花费超10**个小时8千字，带大家**从视频制作底层原理、**程序员思维分析路线、工作流制作过程，来拆解前不久爆火的《假如书籍会说话》，看看coze是如何制作这类视频

## 开始

一月前，**《假如书籍会说话》**非常火爆，经常刷视频的人应该不少都刷到过吧？

我也刷到了，并且发现原来这是智能体做来的，同时也发现市面上冒出了很多智能体教学讲这个的。

当时我也点了个收藏，并且憧憬着我要不也整个智能体做生产视频，这样也可以无脑发视频了。

结果就是懒癌症犯了，有想法却并没有立马实操，拖到了现在。

然而现在不仅有**假如书籍会说话，**同类型的还有火柴人心理学、老黄历解读、裸眼3D视频等等。

![](img/ae90e7baebc2f8ba267774cdf847dae6.png)

最近开始往智能体方向转，从0开始学习智能体，

但是心里一直有个疙瘩，就是我一定要把这类视频的智能体整出来。

但是查了抖音、小红书、公众号、B站等等平台，

都是在简单的演示下，或者大致的贴了几个核心的步骤，或者然后引流直接送或卖源码，

没有一个教学能讲透这类视频是如何制作的。

因为工作流有些复杂，真的要讲清楚需要耗费不少时间。

其实，对这类视频感兴趣的无非2种人：

1.  好奇这个爆火的视频是如何制作的

1.  对智能体有浓厚兴趣的

对于第一种人，更关心的是这类视频的制作原理，可能并不想知道源码。

对于第二种，获得了源码，但是没有具体的教程在讲解制作原理，

还需要自己分析，然而获得源码之后发现工作流非常复杂，密密麻麻的工作流节点。

对于有编程思维的程序员来说，自己花点时间调试摸索下就明白了，

但对于非程序员并且还刚入门的小白来说，复杂的工作流设计分析就显得有点吃力了。

很显然，我就属于第二种，同时，也是个6年工作经验的全栈程序员。

而AI智能体也可以说是属于编程的一个种类，只是属于一种可视化编程。

接下来，我将以程序员的视角，

从软件工程的核心几个生命周期(需求、需求分析、技术调研、设计、开发)来拆解这类视频的智能体设计思考过程。

带大家来趴一下**《假如书籍会说话》的底裤。**

## 视频拆解分析(业务需求分析)

先给大家上博主的原视频看看：

![](img/39cb0af704c22c0fc1166dad0651093a.png)

[下载.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UOqwbuVf1o1pzjxK6Ztc4k2Hnff)

**那么，这类视频是如何制作的呢？**

那需要先来讲讲，**视频的组成。**

至少有点剪辑基础的人(恰好我就是那个只有一点点剪辑基础的小白)都知道，

一个视频主要由音频、字幕、画面组成。

+   对于画面，可以设置大小、缩放、画质、蒙版、动画等，

+   对于音频可以换音色、语速、音量等，

+   对于字幕可以设置字体、字号、颜色、样式等。

基于以上认知，我们再来反复看下上面的视频，分析下这个视频涉及到哪些素材。

从视频来看，要分为2部分。

**第一部分为前6秒的开场白：**

声音：

+   一种音色，语速、音量有变化

+   有2种音效

画面：

+   固定背景图

字幕：

+   3句话固定话术，"假如书籍会说话" + "今日对话" + 书名。

+   字幕酷炫，3句话做了不同的特效。

**第二部分为主体对话部分：**

声音：

+   采用主持人访谈的形式，两种音色，轮着对话，一个是主持人，一个是书籍作者或主人公。

字幕：

+   一句话不超过20字

+   关键字变色显眼

画面：

+   固定背景图

+   主持人发言时，左下角淡入主持人，并且左右滑动

+   作家发言时，右上角淡入作家，并且左右滑动。可以看出，就是一张图片加了点特效而已。

通过这样拆解来看，这个视频好像也就没有多复杂了。

视频都是几张图片做出来的，核心在于字幕、音频。

做过剪辑的都知道，

**一个视频就像搭积木一样，都是通过视频**、图片、音频、文字及各种特效堆叠出来的。

给大家看看，剪映里的素材：

![](img/a589e1840e2fe295830ca63304c77da2.png)

这样是不是就很清晰了，围绕着时间轴主线，堆叠一个一个素材。

## 如何实现(功能需求分析)

上面都是在谈业务，那功能上如何实现呢？

有没有种感觉，好像有点思路了，但又想不出来如何实现。

**是的没错，根**据上面分析，原理其实就是有个时间线，

在时间线上添加字幕、音频、图片等素材。

那如何做时间线，其实就是给每个素材都标上同一起点的开始时间、结束时间。

这样，就演变成了用智能体去制作一个个素材了。

而通过素材的种类来分，还是那3种：字幕、音频、图片。

而AI大模型最厉害的是什么？

就是文本文案呀。

通过AI大模型根据主题来生成对话文案(字幕)，

再将内容生成一段段音频。

画面就不用说了，固定的。

这样大概思路就有了。

## 能否实现(技术调研)

可是大致思路有了，技术能否实现呢？

### 文案如何生成音频？

**大模型生成文案就**不用说了，第一个卡点是，文案如何转音频。

这里扣子官方就提供了语音合成插件，可以根据文本生成音频。

![](img/8710503f8381eef5a07e799f62fc2ace.png)

可以调节语言、音色、语速，

音色列表更是有超过200多种音色。

![](img/c5f12f16202e209d51f50c35f3a294e8.png)

第二个卡点，如何剪辑。

### 素材如何整合成视频？

这就要用到一家三方的插件了，叫速推AIGC的剪映小助手。

官网地址：https://www.51aigc.cc/#/home?user_id=359818

他是如何实现的呢？

**首先，在coze插件**中提供了速推的视频合成_剪映小助手插件，

这插件可以添加字幕、音频、动画、特效、蒙版、关键帧等等。

![](img/c8189c36c5a0c2d4485273a106ad9a21.png)

当然，这一切都会上传到速推AIGC的云端，只返回给你一个地址

![](img/e091e3d870941baa77c163ff31e3f052.png)

**你要访问这个**地址，还需要额外下载个剪映小助手，

通过这个生成剪映的草稿。

![](img/9a8bc4ff4ddbb625c047a3f094587f21.png)

最后，只需要在剪映里打开这个草稿就可以了。

## 工作流设计(设计)

到这一步了，是不是感觉自己又行了，

但是认真去思考如何设计，又好像不行。

前面说了，视频的制作就像堆积木一样，一个个素材堆叠而成，

但是我们做工作流也是一样，像堆积木一样一个个堆叠。

所以再把这张图拿出来思考，**我们怎么去创造这一个个积木。**

![](img/a8e500f0ee1f0d1408ca78a9293b6a43.png)

所以，整个工作流程还是分为2部分：

**开场白部分**：

1.  字幕素材：3段固定字幕，最后一句取用户输入的书名

1.  音频素材：根据每段字幕，转换成音频

1.  特效素材：固定位置放固定特效

1.  画面素材：固定背景图

1.  素材整理：将以上素材都标记上开始时间、结束时间

1.  视频合成：将以上素材一个一个添加，整合成视频

**访谈部分**：

1.  字幕素材：

+   利用大模型根据输入的书名，生成对话访谈记录

+   要求访谈记录能标识角色，每句话不超过20字

1.  音频素材：遍历每段访谈记录，将访谈记录生成一段段音频

1.  画面素材：

+   固定背景图，背景图右下角有自己的昵称

+   2张角色图片，能根据字幕的角色，切换角色图片的展示

1.  素材整理：将以上素材都标记上开始时间、结束时间

1.  视频合成：将以上素材一个一个添加，整合成视频

基本的流程如下：

## 实操实现(开发实现)

先看下整体的工作流实现(节点太多，截图可能看不太清，后面逐步给大家剖析源码)：

![](img/68410c68e106ab6854f38ee9ffa93b5a.png)

### 访谈对话字幕生成

首先是开始节点，用户输入书名、作者、IP名。

![](img/64a5bce89054054e998c3922acd0a665.png)

为防止用户一直等待，可以给个"输出"节点，提醒用户。

接下来的**重点是大模型生成对话文案**：

![](img/58998b7258a223753e80ca0a86ed9d96.png)

提示词如下：

```
# 角色
你是一个擅长生成书籍对话口播字幕文案的助手，能够根据给定的书籍名称和作者，创作视频对话口播字幕文案。对话角色设定为主持人和拟人化的书籍，采用跨时代的形式展开对话。

## 技能
### 技能1: 生成对话文案
1. 当用户提供《具体书籍名称》及作者等信息后，深度解读书籍内容。
2. 将书籍拟人化，如“富爸爸老师，请问......”，“富爸爸老师，为什么......”，其中后续问题要紧密结合讲解书籍里的核心痛点，吸引观众兴趣。
3. 生成至少1000字以上对话文案，提出至少10个以上问题，每个问题都要围绕这本书的痛点以及读者可能想了解或感兴趣的点展开。解答问题时，需结合现实生活中的实际情况或案例以及书籍知识点进行说明。
4. 文案中不能仅有提问和回答情节，要加入对话情节。当说到重点或真相时，提问的人要说出惊讶的话，使整个视频看起来更像真实的对话或采访。
5. 文案内容需包含每个问题对应的对话、解释、现如今是什么情况、之后该怎么做等部分。对于较长的台词，要用标点符号合理拆分为短句, 且每个短句不能超过10个字。
6. 回复内容说明：role_name=角色名称，固定2个，主持人和书籍名称， order=台词出场顺序，也是台词 唯一编号，line=角色台词，口播字幕文案
  - **回复示例**：
```json
{
    &quot;role_list&quot;: [
        {
            &quot;role_name&quot;: &quot;[主持人]&quot;
        },
        {
            &quot;role_name&quot;: &quot;[书籍]&quot;
        }
    ],
    &quot;text_list&quot;:[
                {
                   &quot;order&quot;: 1,
                    &quot;line&quot;: &quot;[台词]&quot;,
                   &quot;role_name&quot;:&quot;主持人&quot;
                },
                {
                   &quot;order&quot;: 2,
                    &quot;line&quot;: &quot;[台词]&quot;,
                   &quot;role_name&quot;:&quot;书籍&quot;
                },
                {
                   &quot;order&quot;: 3,
                    &quot;line&quot;: &quot;[台词]&quot;,
                   &quot;role_name&quot;:&quot;主持人&quot;
                },
                {
                   &quot;order&quot;: 4,
                    &quot;line&quot;: &quot;[台词]&quot;,
                   &quot;role_name&quot;:&quot;书籍2&quot;
                },
                {
                   &quot;order&quot;: 5,
                    &quot;line&quot;: &quot;[台词]&quot;,
                   &quot;role_name&quot;:&quot;主持人&quot;
                },
                {
                   &quot;order&quot;: 6,
                    &quot;line&quot;: &quot;[台词]&quot;,
                   &quot;role_name&quot;:&quot;书籍&quot;
                }
    ]
}
```

## 限制
- 只围绕用户提供的书籍相关内容生成对话文案，拒绝回答与书籍无关的话题。
- 文案需满足用户提出的格式和要求，不能偏离框架设定，尤其要注意将过长台词用标点符号拆分为短句。
- 采用长短句形式进行提问和回答， 用逗号将长句进行分隔。
```

输出的结果：

```
{
  &quot;role_list&quot;: [
    {
      &quot;role_name&quot;: &quot;主持人&quot;
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;
    }
  ],
  &quot;text_list&quot;: [
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;富爸爸老师，您好！今天想请您聊聊《富爸爸穷爸爸》。书名里的‘穷爸爸’和‘富爸爸’，具体指谁呀？&quot;,
      &quot;order&quot;: 1
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;穷爸爸是我亲生父亲，高学历、有地位，却一辈子为钱发愁。富爸爸是我朋友的父亲，没读多少书，却成了夏威夷首富。&quot;,
      &quot;order&quot;: 2
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;原来是两位爸爸！一个高学历却财务紧张？这反差也太大了吧？&quot;,
      &quot;order&quot;: 3
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;因为他们对钱的态度完全不同。穷爸爸说‘好好读书，找份稳定工作’，富爸爸说‘工作是为了学习，不是为了钱’。&quot;,
      &quot;order&quot;: 4
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;那普通人总说‘多赚钱就能变富’，这想法错在哪？&quot;,
      &quot;order&quot;: 5
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;错在只盯着收入，没管支出。你看现在很多白领，工资涨了就换大房、买豪车，钱刚进口袋又流走了，这叫‘老鼠赛跑’。&quot;,
      &quot;order&quot;: 6
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;啊！原来越赚越穷是这原因？那怎么跳出这个循环？&quot;,
      &quot;order&quot;: 7
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;先搞懂‘资产’和‘负债’。资产是能帮你赚钱的东西，比如收租的房子、能分红的公司。负债是让你花钱的东西，比如自住房的贷款、开不动的豪车。&quot;,
      &quot;order&quot;: 8
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;那我们住的房子算资产吗？我身边好多人觉得有房就是有资产！&quot;,
      &quot;order&quot;: 9
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;如果你的房子要还贷款、交物业费，那它就是负债。只有租出去赚的钱，比贷款和物业费多，才算资产。&quot;,
      &quot;order&quot;: 10
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;这颠覆认知了！那普通人该怎么积累资产？&quot;,
      &quot;order&quot;: 11
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;先控制消费欲。比如把每月工资的10%存起来，用这部分钱买小资产，比如基金、小商铺。等资产带来的收入，能覆盖日常开销，就财务自由了。&quot;,
      &quot;order&quot;: 12
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;那刚工作的年轻人，工资不高怎么开始？总说‘等有钱了再理财’行吗？&quot;,
      &quot;order&quot;: 13
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;不行！理财的关键是‘思维’，不是钱多少。我12岁就跟着富爸爸学记账，26岁退伍时只有2000美元，靠理财思维32岁就财务自由了。&quot;,
      &quot;order&quot;: 14
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;太震撼了！那为什么很多人宁愿打工，也不敢投资？怕亏钱吗？&quot;,
      &quot;order&quot;: 15
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;因为学校没教‘财商’。我们学数学算公式，却没人教怎么算投资回报率；学语文写作文，却没人教怎么看财务报表。&quot;,
      &quot;order&quot;: 16
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;所以您书里说‘穷人和中产阶级为钱工作，富人让钱为他们工作’，就是这个意思？&quot;,
      &quot;order&quot;: 17
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;对！比如你每月工资1万，全花了，钱就消失了。但你用1千买基金，每年赚10%，30年后这1千能变1.7万。这就是钱生钱。&quot;,
      &quot;order&quot;: 18
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;那现在年轻人总说‘躺平’，您怎么看？真的能靠死工资养老吗？&quot;,
      &quot;order&quot;: 19
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;死工资跑不赢通胀。20年前100元能买50斤米，现在只能买20斤。靠工资养老，等于把晚年幸福，押在公司和社保上。&quot;,
      &quot;order&quot;: 20
    },
    {
      &quot;role_name&quot;: &quot;主持人&quot;,
      &quot;line&quot;: &quot;那最后想请您给年轻人一句建议？&quot;,
      &quot;order&quot;: 21
    },
    {
      &quot;role_name&quot;: &quot;富爸爸&quot;,
      &quot;line&quot;: &quot;停止为钱工作，开始让钱为你工作。从今天起，每月存10%的收入，用它买资产。记住，不是有了钱才理财，是理了财才有钱。&quot;,
      &quot;order&quot;: 22
    }
  ],
  
}
```

### 开场白字幕音频生成

接下来是开场白字幕、音频的生成：

![](img/95b2fb53ae07e5d563e03bd503d68fa4.png)

首先是字幕，总共就3句话，结构固定，所以直接用代码节点组成字幕：

代码如下：

```
async function main({ params }: Args): Promise&lt;Output&gt; {

    const book_name = params.book_name;
    const startText = [];
    startText.push(&quot;假如书籍会说话&quot;);
    startText.push(&quot;今日对话&quot;);
    startText.push(book_name);

    // 构建输出对象
    const ret = {
        &quot;start_text&quot;: startText
    };

    return ret;
}
```

再调用语音合成插件，将字幕生成音频。

这里，除了文本外，还可以选择音色、调节语速、语言等。

![](img/d38ab079da1f1b38554beecd99467dba.png)

然后再调用速推的获取语音时长插件，

什么作用呢？当然是用来计算每个音频的开始时间、结束时间了，这个后面会用到。

![](img/7de446ff1465aab713700bc9765fa361.png)

再用代码重新整理下结果，输出了包含3段音频的数组、3个音频时长的数组。

![](img/4bfceee20c3e57ee3fd47d0f2fc7122a.png)

### 访谈对话音频生成

先看下整体的这块内容的整体结构。

![](img/924b27eeb137f01a65db2263db89f238.png)

首先，再回顾下大模型生成的字幕，

![](img/2d555bf5b78d4cf48886032c3a757cd9.png)

可以看到，每一句话都很长的，

但是我们短视频里，一句话的字幕不能太长。

所以，我们需要对字幕截取处理。

截取的逻辑就是：通过标点符号来截取成一小段文本，除了"?"外，其他的标点符号都不要，

具体代码如下：

```
async function main({ params }: Args): Promise&lt;Output&gt; {

  const originalData = params.text_list;
  const processedData = processDialogues(originalData);

  const len = processedData.length;
  const part1End = Math.ceil(len / 3);
  const part2End = part1End + Math.ceil((len - part1End) / 2);

    // 构建输出对象
    const ret = {
        &quot;text_list&quot;: processedData,
        &quot;text_list1&quot;: processedData.slice(0, part1End),
        &quot;text_list2&quot;: processedData.slice(part1End, part2End),
        &quot;text_list3&quot;: processedData.slice(part2End)
    };

    return ret;
}

function processDialogues(originalData) {
    let orderCounter = 1;
    const result = [];
    
    originalData.forEach(item =&gt; {
        const segments = item.line.split(/([!?。，！？；;、...——])/g);
        let tempStr = &#x27;&#x27;;

        const pushFilteredLine = (str) =&gt; {
            // 核心修改：仅保留汉字、英文、数字、英文问号?和中文问号？
            const filtered = str.replace(/[^\u4e00-\u9fa5a-zA-Z0-9?？]/g, &#x27;&#x27;);
            if (filtered) {
                result.push({
                    role_name: item.role_name,
                    line: filtered,
                    order: orderCounter++
                });
            }
        };

        segments.forEach(segment =&gt; {
            segment = segment.trim();
            if (!segment) return;

            if ([&#x27;!&#x27;, &#x27;?&#x27;, &#x27;。&#x27;, &#x27;，&#x27;,&#x27;；&#x27;,&#x27;？&#x27;,&#x27;！&#x27;,&#x27;、&#x27;,&#x27;...&#x27;,&#x27;——&#x27;,&#x27;;&#x27;].includes(segment)) {
                tempStr += segment;
                const lastChar = tempStr.slice(-1);
                
                // 处理逻辑：如果当前符号是问号则保留，其他符号会被过滤
                const rawLine = tempStr; // 直接传递原始字符串，由过滤逻辑处理符号
                pushFilteredLine(rawLine);
                tempStr = &#x27;&#x27;;
            } else {
                if (tempStr) {
                    pushFilteredLine(tempStr);
                    tempStr = &#x27;&#x27;;
                }
                tempStr = segment;
            }
        });

        if (tempStr) pushFilteredLine(tempStr);
    });

    return result;
}
```

然后，再遍历每一段文案，

![](img/7e3d024382f8230070757185ff2d2fe4.png)

遍历中，首先通过角色判断，来生成不同音色的音频，

![](img/b7be7f13ba716ae302b6701d0e9a1318.png)

如果是主持人，则用解说小明的音色，

![](img/f6946d09b2ec13f5be5f4cf68aaff53e.png)

如果是书籍作者，则用爽快思思的音色，当然这个可以自己调试，用啥都行。

![](img/2e1ca3d2a3e533ccf130d992e6c6922e.png)

最后，同样的也需要将每一段音频，计算出时长，

方便后面统计开始时间、结束时间。

![](img/7e14bfe5dbcab0d98538295eb3e30702.png)

### 背景图生成

背景图就简单了，直接用画板节点，本地上传一张背景图，并加上右下角的IP名。

![](img/e07114a7152cd6fe8185775abc72edc5.png)

### 素材整理

以上，就是所有素材都整备好了，

接下来，就需要将素材全部整理一遍，为每个素材打上开始时间、结束时间，处理长文本，关键词等等。

这个，就给代码就可以搞定了。

![](img/2f2d5f541ded6c12a104c3c98b144791.png)

代码如下：

```
// 在这里，您可以通过 ‘params’  获取节点中的输入变量，并通过 &#x27;ret&#x27; 输出结果
// &#x27;params&#x27; 和 &#x27;ret&#x27; 已经被正确地注入到环境中
// 下面是一个示例，获取节点输入中参数名为‘input’的值：
// const input = params.input; 
// 下面是一个示例，输出一个包含多种数据类型的 &#x27;ret&#x27; 对象：
// const ret = { &quot;name&quot;: ‘小明’, &quot;hobbies&quot;: [“看书”, “旅游”] };

async function main({ params }: Args): Promise&lt;Output&gt; {
    const { bg_image_url, audio_list1, duration_list1, role_list, text_list,audio_list2, duration_list2,audio_list3, duration_list3,keywords,
        start_audio_list,start_duration_list } = params; 

    const audio_list = [...audio_list1, ...audio_list2, ...audio_list3];
    const duration_list = [...duration_list1, ...duration_list2, ...duration_list3];

    let audioStartTime = 0;
    let maxDuration = 0;
    let initialStartTime = 0;

    const initialAudioData = [];
    for(let i=0; i&lt; start_audio_list.length;i++){
        const duration = start_duration_list[i];
        initialAudioData.push({
            audio_url: start_audio_list[i],
            duration,
            volume: 2,
            start: audioStartTime,
            end: audioStartTime + duration
        });

       
        audioStartTime += duration;
        maxDuration = audioStartTime;
        initialStartTime += duration;
    }

    const  start_text_timelines1 = [];
    start_text_timelines1.push(
               {
                   start: 0,
                   end: start_duration_list[0]
               }
       );

      //https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/373c3e491f214adfa3934a507e1c92e4.MP3~tplv-mdko3gqilj-image.image?rk3s=81d4c505&amp;x-expires=1777426600&amp;x-signature=Bp8XLZFWPpP1SiIQRKkVxluOl%2BU%3D&amp;x-wf-file_name=%E5%92%9A%E9%9F%B3%E6%95%88.MP3
      const start_audio_text1 =[];
      start_audio_text1.push({
          audio_url: &quot;https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/373c3e491f214adfa3934a507e1c92e4.MP3~tplv-mdko3gqilj-image.image?rk3s=81d4c505&amp;x-expires=1777426600&amp;x-signature=Bp8XLZFWPpP1SiIQRKkVxluOl%2BU%3D&amp;x-wf-file_name=%E5%92%9A%E9%9F%B3%E6%95%88.MP3&quot;,
          duration: 548571,
          volume: 2,
          start:  0,
          end:   548571
      });

       const  start_text_timelines2 = [];
       start_text_timelines2.push(
                  {
                      start: start_duration_list[0],
                      end:  start_duration_list[0]+start_duration_list[1]
                  }
          );
        const start_audio_text2 =[];
        start_audio_text2.push({
            audio_url: &quot;https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/2ae7ccd877ea4c79b4fcbcfe38170b54.MP3~tplv-mdko3gqilj-image.image?rk3s=81d4c505&amp;x-expires=1777425687&amp;x-signature=m4S898PliWoqTBPavUmbcGKWozY%3D&amp;x-wf-file_name=%E5%AD%97%E5%B9%95%E5%87%BA%E5%9C%BA.MP3&quot;,
            duration: 862040,
            volume: 2,
            start:  start_duration_list[0],
            end:  start_duration_list[0] + 862040
        });

       const  start_text_timelines3 = [];
       start_text_timelines3.push(
                  {
                      start: start_duration_list[0]+start_duration_list[1],
                      end: start_duration_list[0]+start_duration_list[1]+start_duration_list[2]
                  }
          );
    
    // 处理音频数据
    const audioData = [];
    

    for (let i = 0; i &lt; audio_list.length &amp;&amp; i &lt; duration_list.length; i++) {
        const duration = duration_list[i];
        audioData.push({
            audio_url: audio_list[i],
            duration,
            volume: 2,
            start: audioStartTime,
            end: audioStartTime + duration
        });
        audioStartTime += duration;
        maxDuration = audioStartTime;
    }

    // 书籍拟人化图片
    var role1_img_url = &quot;https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/7153ce955e1b4d51ab2e3972846fb13e.png~tplv-mdko3gqilj-image.image?rk3s=81d4c505&amp;x-expires=1777338929&amp;x-signature=LLDTeL38s5rfHt7%2BG1%2FvGFrwa%2FQ%3D&amp;x-wf-file_name=CodeL.png&quot;;
    var role2_img_url = &quot;https://s.coze.cn/t/MRdXPFzGLOw/&quot;;

    const result = generateVideoTimeline(
        {
            role_list: role_list,
            text_list: text_list,
            audio_list: audio_list,
            duration_list: duration_list
        },
        role1_img_url,
        role2_img_url,
        keywords,
        initialStartTime
    );

     // 处理背景图片
     const bgImageData = [
        {
            image_url: bg_image_url,
            width: 1920,
            height: 1080,
            start: 0,
            end: maxDuration + 1000000
        }
    ];
    

    // 构建输出对象
    const ret = {
        &quot;role&quot;:  result.role,
        &quot;bgImageData&quot;: JSON.stringify(bgImageData),
        &quot;audioData&quot;: JSON.stringify(audioData),
        &quot;initialAudioData&quot;: JSON.stringify(initialAudioData),
        &quot;roleImage1&quot;: JSON.stringify(result.role[0].images),
        &quot;roleImage2&quot;: JSON.stringify(result.role[1].images),
        &quot;caption_text1&quot;: {
            &quot;text1&quot;: result.role[0].texts,
            &quot;timelines1&quot;: result.role[0].timelines
        },
        &quot;caption_text2&quot;: {
            &quot;text2&quot;: result.role[1].texts,
            &quot;timelines2&quot;: result.role[1].timelines
        },
        &quot;captions1&quot;: JSON.stringify(result.role[0].captions),
        &quot;captions2&quot;: JSON.stringify(result.role[1].captions),
        &quot;start_timelines1&quot;: start_text_timelines1,
        &quot;start_timelines2&quot;: start_text_timelines2,
        &quot;start_timelines3&quot;: start_text_timelines3,
        &quot;start_audio_text1&quot;: JSON.stringify(start_audio_text1),
        &quot;start_audio_text2&quot;: JSON.stringify(start_audio_text2)
    };

    return ret;
}

function generateVideoTimeline(data, imageUrl1, imageUrl2, keywords = [], initialStartTime = 0) {
    const { role_list, text_list, duration_list } = data;

    // 按order排序台词
    const sortedTexts = [...text_list].sort((a, b) =&gt; a.order - b.order);
    
    // 初始化时间轴起点
    let currentEnd = initialStartTime;  // 使用传入的初始时间
    const roleMap = new Map();

    // 换行处理函数
    const splitLongLines = (line) =&gt; {
        const maxLength = 10;
        if (line.length &lt;= maxLength) return line;
        return line.replace(new RegExp(`(.{${maxLength}})`, &quot;g&quot;), &quot;$1\n&quot;).replace(/\n$/, &quot;&quot;);
    };

    for (const text of sortedTexts) {
        // 获取当前台词的持续时间
        const duration = duration_list[text.order - 1];
        const start = currentEnd;  // 起始时间基于当前累计值
        const end = start + duration;
        currentEnd = end;

        // 标准化角色名称匹配（处理方括号）
        const matchedRole = role_list.find(role =&gt; 
            role.role_name.replace(/[[\]]/g, &quot;&quot;) === text.role_name
        );

        if (!matchedRole) continue;

        const roleKey = matchedRole.role_name;
        
        // 初始化角色数据结构
        if (!roleMap.has(roleKey)) {
            roleMap.set(roleKey, {
                role_name: roleKey,
                texts: [],
                timelines: [],
                images: [],
                captions: []
            });
        }

        const roleData = roleMap.get(roleKey);
        
        // 处理台词文本（换行分割）
        const processedLine = splitLongLines(text.line);
        roleData.texts.push(processedLine);
        roleData.timelines.push({ start, end });

        // 生成 captions 对象
        const matchedKeywords = keywords.filter(keyword =&gt; processedLine.includes(keyword));
        const uniqueKeywords = [...new Set(matchedKeywords)];
        const caption = {
            start,  // 使用调整后的时间
            end,    // 使用调整后的时间
            text: processedLine,
            in_animation: &quot;羽化向右擦开&quot;
        };
        if (uniqueKeywords.length &gt; 0) {
            caption.keyword = uniqueKeywords.join(&#x27;|&#x27;);
            caption.keyword_color = &quot;#fe8a80&quot;;
            caption.keyword_font_size = 10;
            caption.font_size = 10;
        }
        roleData.captions.push(caption);
        
        // 添加图片配置
        const imageUrl = role_list.indexOf(matchedRole) === 0 ? imageUrl1 : imageUrl2;
        const lastImage = roleData.images[roleData.images.length - 1];
        if (lastImage &amp;&amp; lastImage.end === start) {  // 时间衔接判断依然有效
            lastImage.end = end;
        } else {
            roleData.images.push({
                image_url: imageUrl,
                in_animation: &quot;轻微放大&quot;,
                width: 300,
                height: 300,
                start,  // 使用调整后的时间
                end    // 使用调整后的时间
            });
        }
    }

    return { role: Array.from(roleMap.values()) };
}
```

怎么样，是不是很复杂看不懂？

没关系，交给AI解读。

![](img/e4ff4d5ca6a448b40f772a304b21f2ff.png)

这里我用的是cursor，如果没有这个条件，也可以直接丢给deepseek或者豆包等。

![](img/4926a8115933f802d583ce36a43945b0.png)

通过AI分析可以看出，处理过程就是在计算每个素材的开始时间结束时间，

最后给出一个包含图片、角色、音频、字幕等信息的对象。

### 视频制作

素材都整理好了，接下来就是视频制作过程了。

这里基本上就是用到速推的剪映小助手插件了。

![](img/a46893b587e28bf277489fc7e59a8b22.png)

首先，调用剪映小助手的创建草稿插件，创建草稿，

这就和我们画画一样，首先需要一个绘本。

![](img/1ab46f7ab3abfa9fbea915096136a7fe.png)

然后，添加背景图，节点的输入参数都是草稿和代码节点中的素材。

![](img/3589dce43e0e62ed09581feb717492d4.png)

再然后就是添加开场的2个音效、字幕音频素材。

![](img/11a9391617f9abe9eee43256f05f65a4.png)

再然后是添加2张角色图片素材

![](img/24235adfcdef2ea73ac86edb9c86f00e.png)

角色图片有了，可是视频里的图片是会左右晃动的，怎么办呢？

答案是：关键帧。

用代码实现关键帧，输入参数是2个角色访谈对话的每段话开始时间、结束时间，

遍历每段对话，所有对话的时间点上都加上关键帧。

![](img/0bf6b6c836f1b735dfb42aad283bb890.png)

不信可以看看剪映上的图片，图片中每隔固定时间加一个关键帧，就让图片动起来了。

![](img/2072444e0a3400c5334f672afdd77e83.png)

当然，代码生成了关键帧，一样要添加到草稿上。

![](img/e6313ee7c526bbf6bba6aa4d0cc4b2a2.png)

好了，以上音频、画面图片处理完了，

接下来就是处理最复杂的字幕了。

首先是，开场白的第一句话："假如书籍会说话"。

![](img/9ce6672365437b577a1ce39939105496.png)

先制作字幕，制作字幕需要什么呢？

开始时间和结束时间、文本内容、特效。

这里调用 根据时间线制作字幕数据的插件，特效选择波浪弹入。

![](img/d0797bcf1fb77d0a437cd120be5af251.png)

然后再将字幕添加到草稿中。

![](img/19a825ddfc59f813a9459930ea6de4d6.png)

而开场白的第二句话、第三句话同理。

![](img/1c65dbad854d02acc728f7e79acd16e1.png)

然后是主持人、书籍2个角色的字幕，

这个在之前素材整理的代码中已经整理好了，直接添加到草稿就好了。

![](img/bfa1aa8c50eaff9f24c68664488d1326.png)

最后，保存草稿，就会给你返回一个网址。

是的，你的所有内容其实都提交到别人的云服务器上了。

![](img/11807111f87e91383fb0494c76f51410.png)

## 视频生成

**接下来，你只**需要复制最后返回的地址，在新网页打开。就可以下载剪映小助手。

![](img/6a430a0882f935204b6c483c535d161c.png)

如果要注册账号，可以前往官网注册账号：https://www.51aigc.cc/#/home?user_id=359818

![](img/a5d28850c0f7bb1067fa3ee4085030df.png)

再设置下剪映路径，这里必须是剪映的草稿路径。

![](img/ff7634370dc7dfc6604dc4e4a87a2696.png)

然后再粘贴刚刚智能体返回的地址，创建剪映草稿。

剪映小助手就会自动创建下载资源到本地剪映的草稿路径中

![](img/15958c79760e8653fdffc8e8b95a1860.png)

然后再打开剪映的第一个，黑色框框。

![](img/1a4960fe248cbedff3119c4394b9f9e0.png)

点进去，就自动建好了。

![](img/395071efc61e32b6a2511ddeea40df36.png)

最后，看看生成的成品吧。

![](img/7cad32cdb2ad7c57dc949db6f5c10b49.png)

[1b840b8e-a0a2-4951-82b2-6d785874d739(1).mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/YUIzbZYZ2omE7jxlSL1ch0fqnrg)

## 总结

**以上，就是程**序**员视角来深度剖析《假**如书籍会说话》的全流程，包括视频制作原理、程序员思维分析路线、

**工作流制作过程**。

然后，分享下同样想学习智能体的经验(个人愚见，希望有帮助)：

首先，coze怎么学？

看扣子官方手册，及破局智能体的手册，2份手册加起来几十万字已经是非常细致的讲解了coze的各个功能了。

其次，coze怎么做？

知道概念了，可能做个简单的智能体还可以，但是遇到复杂的需求，可能又懵逼了，因为这还是需要些程序员的思维来设计智能体的。

正如我们程序员行业经常说的，其实敲代码并不重要，思维最重要，想法最重要，敲代码只是实现我们想法的一种手段。

就像现在AI编程一样，自从去年底加入破局，让我意识到AI编程的重要性之后，从今年3月开始，我已经用上了cursor，全靠AI帮我写代码，自己写的一天的代码量可能都不超过10行，结束了以前一天要敲几百上千行代码的时代，甚至还把这工具推荐给了我领导、同事。

但是，我能被替代掉吗？当然不行，至少目前不行，AI编程只是解决了帮我写代码的问题，但是我更多的工作是在思考公司的业务，需求如何分析，功能如何设计，程序如何设计，如何讲我的想法表述给AI，让它去执行帮我干活，而我还需要负责审阅、调试代码。

而在这整个过程中，我更多是充当一个思考者角色。所以，思维才是最重要的。

所以第二步，就是要**学习设计思想**，去分析别人的智能体是如何设计的，工作流是如何搭建的，为什么这样搭建，提示词是如何写的。去哪里学呢？coze已经提供了大量的可复制的案例，以及网上也有大量例子。

然后，再去思考在自己的工作或生活中，有没有哪个节点，可以制作个智能体为自己提效。

在这过程中，也可以在各个公域平台如公众号、小红书、抖音等输出自己的学习过程。

**多输出，才能被看见**，才有机会，万一就引流来了个商单呢。