# Coze智能体实战：拆解《假如书籍会说话》短视频制作全过程

我是曾年轻，在北京打拼六年的全栈开发人员，也是破局行动家。去年年底入驻破局社群至今半年，早期聚焦通用AI工具，后随洋哥对AI智能体爆发的判断，开始把重心转向“AI工具+智能体”赛道。

六月参加MCP智能体行动营时，发现反响热烈，参与人数破千，其中不少非技术背景的朋友也在跟学，说明这个方向确实很受欢迎。

想学智能体，可以先啃概念，破局行动手册内收录了8万字的Coze新手指南；另一条更有效的路径，是拆解他人成品，学习他们的智能体搭建逻辑。

本文耗时超10小时、撰写约8千字，将从视频底层原理、程序员视角的分析路径，以及Coze工作流搭建三个维度，拆解近期爆火的《假如书籍会说话》，揭秘Coze是如何制作这类视频的。

我自己也刷到过这个视频，惊觉居然是智能体生产的，市面上也冒出不少讲这类智能体的教程。我收藏了视频，暗自想：要是我也做个智能体批量生产视频，是不是就能无脑发内容？结果懒癌发作，光有想法没立刻行动，一直拖到现在。如今不止《假如书籍会说话》走红，火柴人心理学、老黄历解读、裸眼3D视频等同类型内容也都很火。

![](img/ae90e7baebc2f8ba267774cdf847dae6.png)

最近我转向智能体方向，从零开始学习。心里始终有个念头：一定要把这类视频的智能体做出来。于是我翻遍了抖音、小红书、公众号、B站等平台，发现要么只是简单演示，要么只贴几个关键步骤，要么直接引流送源码或卖源码，没有一家能把制作原理讲得透彻。道理很简单：工作流设计相当繁杂，想讲明白需要投入不少精力。

对这类视频感兴趣的人，大致只有两类：第一类，好奇爆款视频背后的制作原理，未必想要源码；第二类，对智能体情有独钟。

第一类人更关注制作原理，未必在意源码；第二类人拿到源码后，却缺乏系统教程讲解制作逻辑，还得自己摸索。可工作流节点密密麻麻，复杂得让人望而却步。对有编程思维的程序员来说，调试摸索一阵就能明白；但对非程序员、尤其是刚入门的小白，复杂的工作流设计确实门槛较高。我刚好属于第二类，同时也是个有6年全栈开发经验的程序员。说白了，AI智能体也可以看作一种编程，只不过是可视化编程。

接下来，我将以程序员的眼光，沿软件工程的核心生命周期（需求、需求分析、技术调研、设计、开发），拆解这类视频智能体的设计思路，带大家掀开《假如书籍会说话》的底牌。

## 视频结构与业务需求剖析

先来看看博主的原视频：

![](img/39cb0af704c22c0fc1166dad0651093a.png)

[下载.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UOqwbuVf1o1pzjxK6Ztc4k2Hnff)

这类视频到底是怎么制作的？得先聊聊视频的组成。稍微懂点剪辑的人都知道（我自己也就只有一点点剪辑基础），一个视频主要由画面、音频、字幕三部分构成。

画面可调整尺寸、缩放、画质、蒙版、动画；音频可更换音色、调整语速、音量；字幕可设置字体、字号、颜色、样式。

再反复打磨上面那段视频，我们来数一数里面涉及了哪些素材。整体可分为两部分。

第一部分，前6秒的开场白：

声音：
一种音色，语速和音量有起伏；
配有2种音效。

画面：
固定背景图。

字幕：
3句固定话术，“假如书籍会说话” + “今日对话” + 书名；
字幕特效酷炫，3句分别做了不同的视觉处理。

第二部分，主体对话环节：

声音：
采用主持人访谈模式，两种音色轮流对话，一位是主持人，一位是书籍作者或书中主人公。

字幕：
单句不超过20字；
关键字变色，醒目突出。

画面：
固定背景图；
主持人发言时，左下角淡入主持人形象并左右滑动；
作家发言时，右上角淡入作家形象并左右滑动。
其实就是一张图片加了点动态特效。

这样拆解下来，视频也没那么复杂。画面基本就几张图片，真正的核心在于字幕和音频。

做过剪辑的都知道，短视频的制作就像积木搭建，靠视频、图片、音频、文字和各种特效层层叠加。

看看剪映里的素材：

![](img/a589e1840e2fe295830ca63304c77da2.png)

是不是清晰多了？沿着时间轴主线，逐个叠加素材。

## 功能落地与实现路径

上面聊的是业务，那功能层面怎么落地？是不是有种感觉：好像有点思路，又想不出怎么实现。

没错，结合上述分析，原理其实就是一个时间线，把字幕、音频、图片等素材加到时间轴上。

怎么做时间线？就是给每个素材标上共同的起点，以及各自的开始时间和结束时间。

如此一来，问题就转化成了：用智能体去生产一个个素材。按素材种类划分，还是那三类：字幕、音频、图片。

而AI大模型最拿手的，莫过于文本文案。通过大模型根据主题生成对话文案（即字幕），再将文本转化为一段段音频。画面固定不变。大致思路就这样有了。

## 技术可行性调研

大致思路有了，技术层面能跑通吗？

文案生成方面，大模型轻松搞定。第一个卡点是：文案如何转成音频？Coze（扣子）官方自带语音合成插件，可根据文本生成音频。

![](img/8710503f8381eef5a07e799f62fc2ace.png)

支持调节语言、音色、语速，音色列表超过200种。

![](img/c5f12f16202e209d51f50c35f3a294e8.png)

第二个卡点是：如何剪辑，把素材整合成完整视频？

这就要用到一个第三方插件：速推AIGC的剪映小助手。

官网：https://www.51aigc.cc/#/home?user_id=359818

它具体怎么工作？

首先，Coze插件里内置了速推的“视频合成_剪映小助手”插件，支持添加字幕、音频、动画、特效、蒙版、关键帧等。

![](img/c8189c36c5a0c2d4485273a106ad9a21.png)

所有操作都会上传到速推AIGC云端，只返回给你一个链接地址。

![](img/e091e3d870941baa77c163ff31e3f052.png)

访问该地址还需额外下载剪映小助手，借此生成剪映草稿。

![](img/9a8bc4ff4ddbb625c047a3f094587f21.png)

最后，在剪映里打开这个草稿即可。

## 工作流架构设计

到这一步，感觉自己好像能做了，但认真想如何设计，又好像头绪不清。前面说过，视频制作就像堆积木，一个个素材叠加而成；做工作流也一样，像堆积木一样一个个搭建。

所以我们再来看看这张图，思考怎么制造这些“积木”。

![](img/a8e500f0ee1f0d1408ca78a9293b6a43.png)

整个工作流程分为两大部分：

开场白部分：

1. 字幕素材：3段固定字幕，最后一句取用户输入的书名；
2. 音频素材：根据每段字幕生成对应音频；
3. 特效素材：固定位置放置固定特效；
4. 画面素材：固定背景图；
5. 素材整理：给以上所有素材标记开始时间和结束时间；
6. 视频合成：将素材逐一添加，合成视频。

访谈部分：

1. 字幕素材：利用大模型根据输入的书名生成对话访谈记录；要求能标识角色，每句话不超过20字。
2. 音频素材：遍历每段访谈记录，分别生成音频。
3. 画面素材：固定背景图，右下角加上自己的昵称；准备2张角色图片，根据字幕中的角色切换展示对应图片。
4. 素材整理：给以上所有素材标记开始时间和结束时间；
5. 视频合成：将素材逐一添加，合成视频。

基本流程如下：

## 从零开发与实操落地

先看整体工作流实现（节点较多，截图可能不够清晰，后续会逐步剖析源码）：

![](img/68410c68e106ab6854f38ee9ffa93b5a.png)

访谈对话字幕生成

首先是开始节点，用户输入书名、作者、IP名。

![](img/64a5bce89054054e998c3922acd0a665.png)

为防止用户长时间等待，可以设置一个“输出”节点，及时提醒用户。

接下来的核心环节是利用大模型生成对话文案：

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
```
json

{

    "role_list": [

        {

            "role_name": "[主持人]"

        },

        {

            "role_name": "[书籍]"

        }

    ],

    "text_list":[

                {

                   "order": 1,

                    "line": "[台词]",

                   "role_name":"主持人"

                },

                {

                   "order": 2,

                    "line": "[台词]",

                   "role_name":"书籍"

                },

                {

                   "order": 3,

                    "line": "[台词]",

                   "role_name":"主持人"

                },

                {

                   "order": 4,

                    "line": "[台词]",

                   "role_name":"书籍2"

                },

                {

                   "order": 5,

                    "line": "[台词]",

                   "role_name":"主持人"

                },

                {

                   "order": 6,

                    "line": "[台词]",

                   "role_name":"书籍"

                }

    ]

}

```

## 限制
- 只围绕用户提供的书籍相关内容生成对话文案，拒绝回答与书籍无关的话题。
- 文案需满足用户提出的格式和要求，不能偏离框架设定，尤其要注意将过长台词用标点符号拆分为短句。
- 采用长短句形式进行提问和回答， 用逗号将长句进行分隔。
```

大模型返回的内容：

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

### 短视频音频字幕生成实操

想把短视频的开场白做好，字幕和配音是第一步。下面拆解具体怎么生成：

![](img/95b2fb53ae07e5d563e03bd503d68fa4.png)

开场白的字幕就三句话，结构固定，直接用代码节点就能搞定：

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

之后调用语音合成插件，把字幕变成音频。这一步你可以自定义文本，还能挑选音色、调整语速、设置语言。

![](img/d38ab079da1f1b38554beecd99467dba.png)

再用速推的语音时长获取插件。它能算出每段音频的开始和结束时间，后面剪辑对齐会用到。

![](img/7de446ff1465aab713700bc9765fa361.png)

最后用一段代码把结果整理出来，输出两个数组：三段音频文件，以及对应的三段时长。

![](img/4bfceee20c3e57ee3fd47d0f2fc7122a.png)

### 访谈对话音频生成

先看看这部分的整体结构。

![](img/924b27eeb137f01a65db2263db89f238.png)

回顾大模型生成的字幕，会发现每句话都很长。但在短视频里，单句字幕不能过长，否则观众来不及阅读。

![](img/2d555bf5b78d4cf48886032c3a757cd9.png)

所以需要把字幕拆成短段。拆分逻辑是：按照标点符号切分，只保留问号“?”，其他标点都不要。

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

然后遍历每一段切分后的文本。

![](img/7e3d024382f8230070757185ff2d2fe4.png)

遍历时，先根据说话人角色决定用什么音色。

![](img/b7be7f13ba716ae302b6701d0e9a1318.png)

主持人就用“解说小明”的音色；

![](img/f6946d09b2ec13f5be5f4cf68aaff53e.png)

书籍作者就用“爽快思思”的音色，这个可以根据实际情况替换，随你调试。

![](img/2e1ca3d2a3e533ccf130d992e6c6922e.png)

同样，每一段音频都要算出时长，方便后面统一计算开始和结束时间。

![](img/7e14bfe5dbcab0d98538295eb3e30702.png)

### 背景图生成

背景图很简单：直接用画板节点，上传一张本地背景图，然后在右下角加上IP名称就行。

![](img/e07114a7152cd6fe8185775abc72edc5.png)

### 素材整理

上面的步骤做完，所有素材都准备好了。

![](img/2f2d5f541ded6c12a104c3c98b144791.png)

接下来把全部素材梳理一遍，给每段素材标记开始时间和结束时间，处理长文本、提取关键词等，用一段代码就能完成。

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

# AI制作《假如书籍会说话》短视频，全流程拆解

觉得头大、看不明白？没关系，交给人工智能来拆解。

![](img/e4ff4d5ca6a448b40f772a304b21f2ff.png)

我个人是在cursor里操作的；没有这方面条件的话，把内容发给deepseek、豆包之类的AI也可以。

![](img/4926a8115933f802d583ce36a43945b0.png)

AI拆解后你会发现，整个流程本质上是按每段素材的起止时间进行计算，最终输出一个集图片、人物、音频、字幕等于一体的数据对象。

### 视频制作实操步骤

首先，调用剪映小助手的“创建草稿”功能，新建一个草稿项目——这就好比画画前先要准备好画册。

![](img/a46893b587e28bf277489fc7e59a8b22.png)

接着加入背景图片，此时各节点所需的输入参数，就是草稿本身以及代码节点里的素材数据。

![](img/1ab46f7ab3abfa9fbea915096136a7fe.png)

接下来放入开头所需的两段音效，以及字幕对应的音频文件。

![](img/3589dce43e0e62ed09581feb717492d4.png)

之后，把两张人物立绘素材也导入进来。

![](img/11a9391617f9abe9eee43256f05f65a4.png)

图片放进去之后，你会发现画面里的人物会左右晃动，这该如何应对？办法就是使用关键帧。通过代码来生成关键帧，输入值是两位访谈角色每段对话的起止时间；程序会遍历全部对话，在每个时间节点上都打上关键帧。

![](img/24235adfcdef2ea73ac86edb9c86f00e.png)

你可以打开剪映检查一下：图片上每隔固定时间就插入一个关键帧，静态图就动了起来。

![](img/0bf6b6c836f1b735dfb42aad283bb890.png)

当然，代码生成的关键帧数据，同样需要写入草稿中。

![](img/2072444e0a3400c5334f672afdd77e83.png)

音频和画面都处理好了，接下来要攻克最复杂的环节——字幕。

![](img/e6313ee7c526bbf6bba6aa4d0cc4b2a2.png)

先从开场白的第一句入手：“假如书籍会说话”。要生成字幕，需要哪些要素？起止时间、字幕文本、动画特效。这里调用“按时间线生成字幕数据”的插件，特效选用“波浪弹入”。

![](img/9ce6672365437b577a1ce39939105496.png)

字幕数据就绪后，把它放入草稿里。

![](img/d0797bcf1fb77d0a437cd120be5af251.png)

开场白的第二句和第三句，处理方式完全一样。

![](img/19a825ddfc59f813a9459930ea6de4d6.png)

接下来处理主持人和“书籍”这两个角色的字幕，它们在前期素材整理代码里已经整理完毕，直接导入草稿即可。

![](img/1c65dbad854d02acc728f7e79acd16e1.png)

最后保存草稿，系统会返回一个链接。也就是说，你的全部内容实际上都已上传到对方的云服务器。

![](img/bfa1aa8c50eaff9f24c68664488d1326.png)

## 视频导出生成

接下来只需把刚才返回的链接复制出来，在新标签页打开，就能下载剪映小助手。

![](img/11807111f87e91383fb0494c76f51410.png)

如需注册账号，可访问官网：https://www.51aigc.cc/#/home?user_id=359818

![](img/6a430a0882f935204b6c483c535d161c.png)

随后设置剪映的路径，注意必须指向剪映的草稿文件夹。

![](img/a5d28850c0f7bb1067fa3ee4085030df.png)

接着把智能体返回的地址粘贴进去，创建剪映草稿。剪映小助手会自动将资源下载到本地剪映草稿目录。

![](img/ff7634370dc7dfc6604dc4e4a87a2696.png)

然后打开剪映，点开第一个黑色方块。

![](img/15958c79760e8653fdffc8e8b95a1860.png)

进入后，项目就自动生成好了。

![](img/1a4960fe248cbedff3119c4394b9f9e0.png)

最后，来看看生成的最终成片。

![](img/395071efc61e32b6a2511ddeea40df36.png)

[1b840b8e-a0a2-4951-82b2-6d785874d739(1).mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/YUIzbZYZ2omE7jxlSL1ch0fqnrg)

![](img/7cad32cdb2ad7c57dc949db6f5c10b49.png)

## 总结与学习建议

以上，便是以程序员视角对《假如书籍会说话》制作全过程的深度拆解，涵盖视频制作原理、程序员思维的分析路径，以及工作流的具体操作。

接下来，我想分享一些学习智能体的个人经验（仅供参考，希望对你有用）：

想学Coze，怎么入手？建议先阅读扣子官方手册和《破局智能体》手册，这两本资料加起来几十万字，对Coze的各项功能讲解得非常细致。

掌握概念后，Coze该如何实操？做简单的智能体问题不大，但面对复杂需求时可能又会感到无从下手，因为这仍然需要程序员式的思维来设计智能体。程序员圈子常说，写代码本身并不关键，思维方式才最重要，想法才最重要，代码只是把想法落地的工具之一。

就拿AI编程来说，去年底加入“破局”社群后，我意识到了AI编程的价值；从今年3月起，我开始使用Cursor，基本靠AI来编写代码，自己一天亲手敲的代码可能不超过10行，彻底结束了过去一天敲几百甚至上千行代码的时代，我也把这个工具推荐给了领导和同事。

但我会被AI取代吗？至少目前不会。AI编程解决了代码生成问题，但我的大部分工作依然是思考公司业务、分析需求、设计功能、架构程序、把想法清晰地传达给AI让它去执行，同时还要负责代码的审查和调试。在这个过程中，我更多扮演的是思考者角色，所以思维才是核心。

因此，第二步是学习设计思想：研究他人的智能体是如何设计的，工作流是如何搭建的，为什么要那样搭建，提示词又是如何编写的。学习渠道在哪里？Coze平台提供了大量可复制的案例，网上也有很多示例。

之后，回头审视自己的工作和生活，看看有没有哪个环节，可以通过制作智能体来提升效率。在这个过程中，也可以在公众号、小红书、抖音等公域平台上记录并分享自己的学习历程。

多产出，才会被更多人看到，才有机会——也许就能因此接到一个商单。