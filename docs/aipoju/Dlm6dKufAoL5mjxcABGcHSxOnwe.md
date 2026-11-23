# AI 人物故事带货智能体来了！3分钟自动生成，告别2小时剪辑，降维打击！

> 来源：[https://my.feishu.cn/docx/Dlm6dKufAoL5mjxcABGcHSxOnwe](https://my.feishu.cn/docx/Dlm6dKufAoL5mjxcABGcHSxOnwe)

### 前景

大家好，我是曾年轻，破局行动家，全栈开发程序员，专注于AI智能体。

小红书虚拟资料都有智能体，

同样1500人参加的短视频带货红利项目怎么能没有智能体呢？

必须得有，这不来了！

这篇教程，**被几十个圈友催更****。

就在上周，当大家还在**辛辛苦苦地**花 至**少 2 个小时剪一个视频 **时，

我在群**里一分享——人物故事智能体的威力，群里瞬间炸裂！

**3 分钟自动生人物故**事视频，

半小时我做了 6 **条。

**而手动操作剪辑，至少需要 2 小时 才能完成一条。

![](img/f0be1159b094fb33bf9eb12a872e303d.png)

![](img/c57be8c1deb2d8b4bda1f30d9ad22099.png)

![](img/cd4c73a5a41e7764cd0946f4d6cf1ecc.png)

可想而知，大家是多么迫切的想要一个智能体，

告别辛辛苦苦熬夜剪辑视频的烦恼。

都过去一周了，陆陆续续都有圈友私信催更。

奈何最近家人生病一直拖着。

但是，虽迟但到！

今天加班加点，给圈友们赶出来。

花费三四天时间，

反复观看教练的SOP手册及直播，

调试几十次的智能体，

毫无保留的分享！

（在此感谢教练们非常详细且耐心的SOP手册及直播内容）

有好几个圈友都说自己没接触过智能体，

问我能不能学会，

我尽量给大家写保姆级点吧，

有问题或者不清楚的可以在评论区提问，

不清晰的不足的地方我再改进。

想知道智能体生成视频原理的，可以看我上一篇精华帖：肝10小时8千字吐血拆解《假如...-知识星球

### 智能体成果

先给大家看看效果，我的一个新号，9条视频，75粉，一条上万，一条低于1千，其他基本上都过千了。

没有什么大爆吧，也没有什么违规，数据相对稳定。

![](img/794f31c9435cabcbc06b3fd36d7c5d5c.png)

再给大家看几个智能体直出的视频，

是的，什么都不用改，

视频的每个素材都是智能体直出并且自动剪辑好。

视频的长短取决于对标视频的文案长短。

生成的视频效果如何，自行评判。

![](img/c62ab151327aa2f8c2bd1edf0bbc0ede.png)

[0112_沈安娜.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Kj4BbAADJoyrLIxKWvsc9LBZnyc)

![](img/f8ab96c91e216f3240b890961b0e1c7c.png)

[0112_张梅溪.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RBl5bXMFSoJReRxwIaBcEStWnDe)

![](img/e6500c4e1d2e78a8338014a695b844f5.png)

[0112_周淑萍.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/F5eebGKzYoU1JvxDr4qcleH4ngb)

### 准备工作

#### coze账号

选coze还是选n8n？

其实无论选哪个，在我们程序员眼里都只是个工具，选择合适的最重要。

而coze今年天然和剪映小助手集成，对小白友好，还不用搭建服务器，所以我选择了coze。

上这官网注册账号，如果有小白不太明白如何注册的，可以看历史行动营的智能体手册。

coze官网：https://www.coze.cn/overview?invite_code=ccac4fae70e244f5a9189ae169dbc6fb

![](img/2f5a7896e998c5414007e4d07689aaa2.png)

注册之后，就会有500资源点，但是咱们这个智能体需要生成大量图片，这是不够用的，

再充值个9.9的个人进阶版，就会有30000资源点，足够大家生成上千张图片了。（我目前生成了一二十个视频，花费了2万资源点）

![](img/57ad1b5de613fba6d0f91889c4aa8324.png)

#### 剪映小助手

智能体最后生成的只有一个id，这个id还需要用剪映小助手解析，解析成剪映草稿。

coze官方也出了剪映小助手，不过我用的是三方的，所以还需要下载个剪映小助手。

下载地址：https://miheai.com/#/jianying

官方教程见：[【米核】米核剪映小助手草稿配置使用和下载](https://dnzxbt4fho.feishu.cn/wiki/HVPBwaGsRicw2XkpLHwc8WCRn4c)

![](img/81ca7815180dd288f4b186f53a586342.png)

下载之后，扫码登录

![](img/a8250e102e529aa0b586693cdf037f26.png)

然后，一个最重要的设置，一定要设置剪映的草稿路径，必须和剪映一样。

![](img/ba44ba3e650f87611e1b09bfd6291d72.png)

剪映的草稿路径看这里：

![](img/002375a489aef44742cffda7ea37de6d.png)

#### 剪映

这个就不用多说了，最终生成的视频其实就是剪映草稿，所以还需要用剪映打开草稿，检查下有没有问题，然后直接导出就好了。

这个就是生成后剪映直接打开的成果，和大家手动剪辑的效果是一样的，工作流将重复性的工作自动化。

![](img/9106adab2eddf08e2d022b4feb2c0249.png)

### 工作流流程设计

#### 手工操作流程

其实智能体，都是我反复研究教练们给的手册，一步步搭建出来的，

所以智能体的流程，基本上和手工操作的流程大致是一致的。

![](img/b903014dcfa63a1e2f64f945da06b37a.png)

整理下流程就是：

1.  找对标视频

1.  对标视频文案提取

1.  文案二创

1.  文案生成分镜提示词

1.  文案生成音频

1.  分镜提示词生成图片

1.  文案生成字幕

1.  剪辑，将音频、字幕、图片剪辑成视频

1.  制作封面

这样一步步下来，基本上一个视频制作至少需要2个小时。

而智能体，就是负责将第3步-第9步全部工作流自动化。

为什么没有第1、2步？

首先，爆款的核心一大部分原因就取决于找对标视频，

其次，第一二步又是一大繁琐的工作流，真要做应该另起一个智能体，不然就太重了。

在我们程序员的编程世界里，叫尽可能的遵循单一职责原则。

但是我觉得在当前没有必要，能省掉90%的重复性工作，将10%的核心交给自己就可以了。

除非你上了矩阵号，一人搞10个号，就可以再搞个自动监测爆款视频智能体。

#### 工作流流程

接下来给大家看看，超高清流程图吧。

![](img/bf412dda6616dd529e26ca385bef3f10.png)

### 工作流搭建实操教程

废话不多说了，接下来实操教程。

#### 第一步，创建工作流

资源库的右上角即可创建工作流。

![](img/8c242316eabcebfbdc4a0f8c72542b39.png)

![](img/42633293845762a2721cbce07f681904.png)

#### 第二步，设置开始节点

也没啥好设置的，开始节点就是input,用来输入视频文案。

![](img/e3e993a188e71037645aeeb2788c6762.png)

#### 第三步，文案二创

**功能**: 根据文案生成分镜字幕脚本

添加一个大模型节点。

![](img/9579288e177065e3db4ed8f66373cb97.png)

大模型选择Kimi-k2，

大模型提示词：

```
你是一位专业的短视频文案创作者，现在需要你帮我二创一下文案，有以下几点要求：

1、不改变句子意思，不要增加和删减内容，不改变段落；
2、开头黄金三秒的文案修改一定要慎重，第一段也可以与原文相同；
3、说人话，创作出的文案要口语话，让中老人易理解。
4、尽量与原文案保持字数相同；
5、修改程度40％以上
```

![](img/3ba591f7f744d8a6219edab0254ba2a1.png)

![](img/1f86f74a5e3ca062595dcc30842aea9b.png)

#### 第四步，文案生成分镜

功能: 根据文案生成分镜字幕脚本

提示词重点：

+   严格保持原文内容,不能修改或删除

+   JSON格式必须正确

+   第一句单独成镜,后续每2句一镜

系统提示词：

```
# 角色
你是一位专业的故事创意转化师，你能够深入理解故事文案的情节、人物、场景等元素，用生动且具体的语言为绘画创作提供清晰的指引。

## 技能
### 技能1： 生成分镜字幕
1. 当用户提供故事文案时，仔细分析文案中的关键情节、人物形象、场景特点等要素。
2. 文案分镜， 生成字幕cap：
    - 字幕文案分段： 第一句单独生成一个分镜，后续每个段落均由2句话构成，语句简洁明了，表达清晰流畅，同时具备节奏感。
    - 分割文案后特别注意前后文的关联性与一致性，必须与用户提供的原文完全一致，不得进行任何修改、删减。字幕文案必须严格按照用户给的文案拆分，不能修改提供的内容更不能删除内容


===回复示例===
[{
          &quot;cap&quot;:&quot;字幕文案&quot;
}]
===示例结束===

## 限制:
- 只围绕用户提供的故事文案进行分镜绘画提示词生成和主题提炼，拒绝回答与该任务无关的话题。
- 所输出的内容必须条理清晰，分镜绘画提示词要尽可能详细描述画面，主题必须为2个字。 
- 视频文案及分镜描述必须保持一致。
- 输出内容必须严格按照给定的 JSON 格式进行组织，不得偏离框架要求。
- 只对用户提示的内容进行分镜，不能更改原文
- 严格检查 输出的json格式正确性并进行修正，特别注意json格式不要少括号，逗号等
```

![](img/db01d41abef323f6ba436f5b573e2584.png)

#### 第五步，分镜生成分镜提示词

**功能**: 为每个分镜生成AI绘画提示词

这里的提示词， 我是严格要求了所有图片必须为纯黑白风格，如果想改成其他风格，修改这个提示词即可。

系统提示词：

```
# 角色
根据分镜字幕cap生成绘画提示词desc_prompt。

## 技能
### 技能 1:  生成绘画提示
1. 根据分镜字幕cap，生成分镜绘画提示词 desc_promopt，每个提示词要详细描述画面内容，包括人物动作、表情、服装，场景布置、色彩风格等细节。
2、核心规则：所有画面必须为【纯黑白风格】，全程锁定黑白影调，无任何彩色元素；
3、拆解文案核心要素：必须要有人物性别/年龄/身份、故事时代背景、人物服饰风格、所处场景环境、核心动作状态、整体情绪氛围，无要素遗漏；
4、统一画质与质感：复古质感摄影，清晰胶片颗粒、老照片年代肌理，自然光影（光线明暗严格匹配场景氛围），人物的服饰/发型/道具100%贴合对应时代特征，画面无任何现代元素，高清8K分辨率，构图饱满有故事感；
5. 要联系分镜的上下文间关联性，保持人物一致性，重点突出人物。
6. 其中第一张图为封面图，必须为主角的正面照，重点突出主角人物，能根据全文识别人物的服装等形象。
7、固定输出格式：严格分为「基础风格」和「场景细节」两个独立板块，分行呈现；「基础风格」适配文案的时代背景+黑白摄影属性，「场景细节」精准对应人物/动作/环境/情绪；
8、适配性要求：可完美兼容男性/女性人物、任意历史时代/背景，无风格与时代局限。

===回复示例===
[
  {
    &quot;cap&quot;: &quot;字幕文案&quot;,
    &quot;desc_promopt&quot;: &quot;分镜图像提示词&quot;
  }
]
===示例结束===

## 限制:
- 只对用户提供的json内容补充desc_prompt字段，不能更改原文
- 严格检查输出的 json 格式正确性并进行修正，特别注意 json 格式不要少括号，逗号等
- 合规限制：禁止在提示词中出现任何敏感政治符号、特定历史人物相关标识，所有时代特征元素需使用中性化描述（如将特定纪念徽章改为「圆形纪念徽章」，避免触发内容审核拦截；
```

![](img/91220ac141cfd50115b33878da298b3b.png)

![](img/de8098d678017cc9c3e41ea9f12f74d3.png)

#### 第六步，文案生成封面图的标题和副标题

标题就是这个：

![](img/5f45e5a4763958795f257cb7eec5e32f.png)

系统提示词：

```
# 角色
你是一个专注于人物故事内容生成的助手，专门根据用户提供的视频文案，生成符合“悬念+反差+人物标签”风格的主角人物名字及副标题，精准还原人物故事中的核心身份冲突与传奇特质。

## 技能

### 技能1：生成主角人物名字
1. 提取文案中主角人物名字

### 技能3：创作符合规范的副标题
1. 生成2句子标题，要求：
风格：走 “悬念 + 反差 + 人物标签” 路线，用短句突出人物的身份 / 经历冲突（比如 “豪门出身 + 落魄结局”“高光身份 + 意外选择”）；
结构：开头带人物身份标签，中间加核心反差事件，结尾留钩子（类似 “她是 XX，却 XX”“他曾 XX，更是 XX”）；
每句不超过12字；


## 参考例子
-------
{
  &quot;title&quot;: &quot;巴金&quot;,
  &quot;subtitle&quot;: [
    &quot;他活了101岁&quot;,
    &quot;一生却只爱过一个女人&quot;
  ]
}
{
&quot;title&quot;: &quot;盛恩颐&quot;,
&quot;subtitle&quot;: [
&quot;他是民国第一败家子&quot;,
&quot;更是把百亿家产挥霍一空&quot;
]
}
{
&quot;title&quot;: &quot;黄逸梵&quot;,
&quot;subtitle&quot;: [
&quot;她给了张爱玲横溢的才华&quot;,
&quot;却也毁了她的一生&quot;
]
}
{
&quot;title&quot;: &quot;张梅溪&quot;,
&quot;subtitle&quot;: [
&quot;她是出身将门的千金&quot;,
&quot;却不顾家人反对下嫁流浪汉&quot;
]
}
-------
-------
-------

## 限制条件
- **主题范围**：仅处理人物故事类视频文案，拒绝无关主题（如风景、科技等）的输入。
- **输出格式**：严格按要求返回JSON格式：{&quot;title&quot;:&quot;{主角人物名字}&quot;,&quot;subtitle&quot;:&quot;[{子标题},{子标题}]&quot;}，格式错误视为无效输出。
- **内容客观性**：副标题需基于文案事实提炼，避免加入个人情感或主观推测，确保逻辑与文案完全匹配。
```

![](img/4dc25295781d6550e48930b90c488be6.png)

![](img/28a1f481a6ab9d58d10e20204da0075c.png)

#### 第七步，分镜提示词生成图片

首先，我们要添加一个批处理节点，再配置参数。

输入配置就是上一个节点的输出。

输出就是批处理体的三个节点。

![](img/630462137fa81e9215032270b40e58b4.png)

批处理节点里，再添加一个生成图片的节点。

图片比例选择9:16

![](img/24a76c508de8f860e28899db2be7b2a1.png)

#### 第八步，文案合成语音

添加插件，搜索“语音合成”，选择扣子官方的插件。

![](img/d8b06e26caa8fc32bb26b728970d7c82.png)

语速选择0.9，音色选择东方浩然

![](img/af468a03f41dc13ed2752fa1aaadec63.png)

![](img/4fc3af55b3fbed3ad5ebc10d83c8591f.png)

![](img/369e06687332e35852ebe804bd9fdc6a.png)

接下来我们要将语音上传到剪映小助手，

添加插件搜索剪映小助手，

![](img/f91e937a425d84acb18af18217e2c218.png)

选择获取音频时长，

![](img/821725a7b50307bfbe1932541e360119.png)

配置上个节点的语音即可。

![](img/a10454ddc33e648b04541ddee97d4e30.png)

#### 第九步，整理素材

通过前面操作，所有素材都准备好了，

接下来就是将所有素材都梳理下，按照时间轴的顺序，一个一个整理，

这个很核心，会计算出所有素材的起始时间。

代码给大家准备好了，直接复制粘贴吧,想了解代码的，就把代码节点丢给AI来给你分析。

```
// 在这里，您可以通过 ‘params’  获取节点中的输入变量，并通过 &#x27;ret&#x27; 输出结果
// &#x27;params&#x27; 和 &#x27;ret&#x27; 已经被正确地注入到环境中
// 下面是一个示例，获取节点输入中参数名为‘input’的值：
// const input = params.input; 
// 下面是一个示例，输出一个包含多种数据类型的 &#x27;ret&#x27; 对象：
// const ret = { &quot;name&quot;: ‘小明’, &quot;hobbies&quot;: [“看书”, “旅游”] };

async function main({ params }: Args): Promise&lt;Output&gt; {

    const { image_list, audio_list, duration_list, scenes } = params;

    // ================== 音频 &amp; 图片时间轴 ==================
    const audioData = [];
    let audioStartTime = 0;
    let maxDuration = 0;

    const imageData = [];

    for (let i = 0; i &lt; audio_list.length &amp;&amp; i &lt; duration_list.length; i++) {
        const duration = duration_list[i];

        audioData.push({
            audio_url: audio_list[i],
            duration,
            start: audioStartTime,
            end: audioStartTime + duration
        });

        imageData.push({
            image_url: image_list[i],
            start: audioStartTime,
            end: audioStartTime + duration,
            width: 1440,
            height: 1080,
            ...( (i - 1) % 2 === 0 ? {
                in_animation: &quot;轻微放大&quot;,
                in_animation_duration: 100000
            } : {})
        });

        audioStartTime += duration;
        maxDuration = audioStartTime;
    }

    // ================== 字幕处理（剧情字幕） ==================
    const captions = scenes.map(item =&gt; item.cap);
    const subtitleDurations = duration_list;

    const { textTimelines, processedSubtitles } = processSubtitles(
        captions,
        subtitleDurations
    );

    // ================== 开场标题（主 + 副） ==================
    const introDuration = duration_list[0];

    // -------- 主标题 --------
    const title = params.title;
    const title_list = [];
    const title_timelimes = [];

    if (title) {
        title_list.push(title);
        title_timelimes.push({
            start: 0,
            end: introDuration
        });
    }

    // -------- 副标题（拆成两套）--------
    const childtitle = params.childtitle || [];

    const childtitle_list = [];
    const childtitle_timelines = [];

    const childtitle_list1 = [];
    const childtitle_timelines1 = [];

    if (Array.isArray(childtitle)) {
        if (childtitle[0]) {
            childtitle_list.push(childtitle[0]);
            childtitle_timelines.push({
                start: 0,
                end: introDuration
            });
        }

        if (childtitle[1]) {
            childtitle_list1.push(childtitle[1]);
            childtitle_timelines1.push({
                start: 0,
                end: introDuration
            });
        }
    }

    // ================== 固定声明字幕（单独输出） ==================
    const notice_text_list = [
        &quot;图片AI创作，无不良引导，仅供参考&quot;
    ];

    const notice_text_timelines = [{
        start: 0,
        end: maxDuration
    }];

    // ================== 音效 &amp; BGM ==================
    const kc_audio_url =
        &quot;https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/c04e7b48586a48f1863e421be4b10cf1.MP3~tplv-mdko3gqilj-image.image&quot;;

    const bg_audio_url =
        &quot;https://mymusic.tos-cn-beijing.volces.com/%E6%88%91%E7%88%B1%E4%BD%A0%E4%B8%AD%E5%9B%BD.MP3&quot;;

    const bg_audio_data = [{
        audio_url: bg_audio_url,
        duraion: maxDuration,
        start: 0,
        end: maxDuration
    }];

    const kc_audio_data = [{
        audio_url: kc_audio_url,
        duration: 4884897,
        start: 0,
        end: 4884897
    }];

    // ================== 输出 ==================
    return {
        audioData: JSON.stringify(audioData),
        bgAudioData: JSON.stringify(bg_audio_data),
        kcAudioData: JSON.stringify(kc_audio_data),
        imageData: JSON.stringify(imageData),

        // 剧情字幕
        text_timielines: textTimelines,
        text_captions: processedSubtitles,

        // 主标题
        title_list,
        title_timelimes,

        // 副标题
        childtitle_list,
        childtitle_timelines,
        childtitle_list1,
        childtitle_timelines1,

        // 固定声明字幕
        notice_text_list,
        notice_text_timelines
    };
}





const SUB_CONFIG = {
    MAX_LINE_LENGTH: 12,
    SPLIT_PRIORITY: [&#x27;。&#x27;,&#x27;！&#x27;,&#x27;？&#x27;,&#x27;，&#x27;,&#x27;,&#x27;,&#x27;：&#x27;,&#x27;:&#x27;,&#x27;、&#x27;,&#x27;；&#x27;,&#x27;;&#x27;,&#x27; &#x27;], // 补充句子结束符
    TIME_PRECISION: 3
};

function splitLongPhrase(text, maxLen) {
    if (text.length &lt;= maxLen) return [text];
    
    // 严格在maxLen范围内查找分隔符
    for (const delimiter of SUB_CONFIG.SPLIT_PRIORITY) {
        const pos = text.lastIndexOf(delimiter, maxLen - 1); // 关键修改：限制查找范围
        if (pos &gt; 0) {
            const splitPos = pos + 1;
            return [
                text.substring(0, splitPos).trim(),
                ...splitLongPhrase(text.substring(splitPos).trim(), maxLen)
            ];
        }
    }

    // 汉字边界检查防止越界
    const startPos = Math.min(maxLen, text.length) - 1;
    for (let i = startPos; i &gt; 0; i--) {
        if (/[\p{Unified_Ideograph}]/u.test(text[i])) {
            return [
                text.substring(0, i + 1).trim(),
                ...splitLongPhrase(text.substring(i + 1).trim(), maxLen)
            ];
        }
    }

    // 强制分割时保证不超过maxLen
    const splitPos = Math.min(maxLen, text.length);
    return [
        text.substring(0, splitPos).trim(),
        ...splitLongPhrase(text.substring(splitPos).trim(), maxLen)
    ];
}

const processSubtitles = (
    captions,
    subtitleDurations,
    startTimeμs = 0 // 新增参数：起始时间（单位微秒，默认0）
  ) =&gt; {
    const cleanRegex = /[\u3000\u3002-\u303F\uff00-\uffef\u2000-\u206F!&quot;#$%&amp;&#x27;()*+\-./&lt;=&gt;?@\\^_`{|}~]/g;
    
    let processedSubtitles = [];
    let processedSubtitleDurations = [];
    
    captions.forEach((text, index) =&gt; {
      const totalDuration = subtitleDurations[index];
      let phrases = splitLongPhrase(text, SUB_CONFIG.MAX_LINE_LENGTH);
      
      phrases = phrases.map(p =&gt; p.replace(cleanRegex, &#x27;&#x27;).trim())
                     .filter(p =&gt; p.length &gt; 0);
  
      if (phrases.length === 0) {
        processedSubtitles.push(&#x27;[无内容]&#x27;);
        processedSubtitleDurations.push(totalDuration);
        return;
      }
  
      const totalChars = phrases.reduce((sum, p) =&gt; sum + p.length, 0);
      let accumulatedμs = 0;
      
      phrases.forEach((phrase, i) =&gt; {
        const ratio = phrase.length / totalChars;
        let durationμs = i === phrases.length - 1 
          ? totalDuration - accumulatedμs
          : Math.round(totalDuration * ratio);
  
        processedSubtitles.push(phrase);
        processedSubtitleDurations.push(durationμs);
        accumulatedμs += durationμs;
      });
    });
  
    // 时间轴生成（从指定起始时间开始）
    const textTimelines = [];
    let currentTime = startTimeμs; // 使用传入的起始时间
    
    processedSubtitleDurations.forEach(durationμs =&gt; {
      const start = currentTime;
      const end = start + durationμs;
      
      textTimelines.push({
        start: start, // 直接使用整数
        end: end
      });
      
      currentTime = end; // 自动累计到下一段
    });
  
    return { textTimelines, processedSubtitles };
  };


```

输入参数和代码，按照这个填就好了。

![](img/9909849a91970584a6b48c42390aa572.png)

而输出参数，可以说是非常多，

![](img/4fbe03669c0112a6e8be5c4f6d7549ed.png)

但是，可以不用自己填的，

教你一招，自动填好。

就是直接点试运行，

![](img/697f56a8ff460b29bef412b3221848a3.png)

让执行可以运行到这个代码节点，

然后就会有个“同步输出”按钮，

点击一下自动填好。

![](img/151497a90891f8dd5d85ef139034d36a.png)

#### 第十步，创建剪映小助手草稿

后面的操作，都是和剪映小助手有关。

插件选择剪映小助手的create_draft。

![](img/0f80bfa15dca28b1233af06e340fd1d1.png)

![](img/15eb114f9750f51c3d48a9661b640a8e.png)

#### 第十一步，上传音色

输入参数关联的哪个节点，看我框中的内容

![](img/6441bfa104b7827fdb1334a29018a89f.png)

#### 第十二步，上传图片

![](img/c09e595a2f65d7d56c1523997f999891.png)

#### 第十三步，上传背景音乐

![](img/f7660a64629e16b642867735658ad842.png)

#### 第十四步，上传关键帧

首先，我们要创建关键帧，

这里用代码节点即可创建。

代码：

```
import json

async def main(args: Args) -&gt; Output:
    params = args.params

    segment_ids = params[&#x27;segment_ids&#x27;]      # 图片 / 视频 segment id 列表
    times = params[&#x27;duration_list&#x27;]           # 对应音频时长（微秒）

    # 参数校验：数量必须一致
    if len(segment_ids) != len(times):
        raise ValueError(&quot;segment_ids 与 duration_list 数组长度不一致&quot;)

    keyframes = []

    for idx, seg_id in enumerate(segment_ids):
        # 第一张图不做缩放动画（如果需要可去掉这行）
        if idx == 0:
            continue

        # 当前段音频时长（微秒）
        audio_duration = int(float(times[idx]))

        # 交替缩放方向，避免视觉疲劳
        cycle_idx = idx - 1
        if cycle_idx % 2 == 0:
            start_scale = 1.0
            end_scale = 1.5
        else:
            start_scale = 1.5
            end_scale = 1.0

        # 起始关键帧（0 秒）
        keyframes.append({
            &quot;offset&quot;: 0,
            &quot;property&quot;: &quot;UNIFORM_SCALE&quot;,
            &quot;segment_id&quot;: seg_id,
            &quot;value&quot;: start_scale,
            &quot;easing&quot;: &quot;linear&quot;
        })

        # 结束关键帧（随音频结束）
        keyframes.append({
            &quot;offset&quot;: audio_duration,
            &quot;property&quot;: &quot;UNIFORM_SCALE&quot;,
            &quot;segment_id&quot;: seg_id,
            &quot;value&quot;: end_scale,
            &quot;easing&quot;: &quot;linear&quot;
        })

    return {
        &quot;keyFrames&quot;: json.dumps(keyframes)
    }

```

这个代码节点里一定要选Python

![](img/00c357d3e83bf23acf53186ad9be8cb2.png)

![](img/f0d28698cf8e5fe7523d5a466e89d170.png)

创建好后，再上传关键帧。

![](img/07301f47503aa2e58eee172f7c02908f.png)

#### 第十五步，上传字幕和标题

首先，我们制作个字幕。

![](img/82e76a754c9d775a3a7192fa8aa3176e.png)

再制作个封面图上的标题。

![](img/5c0b7d7e6c18b05833f255b761dfeefb.png)

再做个封面上的子标题。

![](img/2684faf5f0640e497fd652a8c951dac8.png)

再做个封面上最小面的“图片AI创作，无不良引导，仅供参考”。

![](img/473f72f7e4661e9a53028432322a460e.png)

然后就是上传字幕。

![](img/209018bf5cee3a7c0382955d84b215ef.png)

上传标题

![](img/934e83177580fd793c6325e588f2d5e0.png)

上传子标题。

![](img/5a18d63720a0cb98497dfb2731901205.png)

上传AI图片提示。

![](img/c8f29c48c4281b428f4185176f1dc45d.png)

#### 第十六步，设置结束节点

终于到结束节点了，最核心的就是要输出create_draft的draft_id。

我们只要这个id即可。

![](img/9c962d4fd42c2f73402a091b6d6ede2a.png)

最后的输出结果是这样的：

![](img/1dc18e1be122845650641abe553c7ab5.png)

### 使用教程

工作流搭建完了，再来看看整体的使用有多简单。

#### 第一步，寻找对标并提取文案

这步和手动操作一样，用元宝提取文案。

![](img/daa5464b6be3fdcd6f007721e5a3ff42.png)

![](img/2ae6c9555b74a4f635255075335a0b31.png)

#### 第二步，工作流生成视频id

点击试运行，再输入文案。

![](img/a7e477689f9b2b17caf44989972d5c5f.png)

然后等待3-6分钟,就会得到一个id

![](img/5822416636a71cb00f103720bb651acc.png)

#### 第三步，剪映小助手解析视频

打开剪映，输入ID，点击创建剪映草稿，

这个工具就会自动下载视频到剪映草稿中。

![](img/7119fa90377e6ce11b58ad136a8fca90.png)

#### 第四步，剪映导出视频

打开剪映，就会看到最新的一个视频，第一次看到是全黑色的，

点进去再出来就正常了。

![](img/bce1efc4f1090b38ac49a7897b1a7a62.png)

点进去之后，就可以看到成品了。

![](img/30bbbab5f1b94df7df1fdd7d71255cf5.png)

最后，选择导出即可。

![](img/cc4db895a0753d2cb7f49f7dd2f9b732.png)

### 视频教程

大家太热情了，小白党福利来了。

考虑到有很多没接触过智能体的小白，

所以录制了个视频教程，

因为在上班，所以是无声的哈。

视频主要展示工作流里每一个节点的配置的细节，

毕竟图文还是写不清楚的。

建议下载视频下来，用剪映打开，

逐帧跟着视频每个节点的配置实操。

<https://lqgz7wouh4x.feishu.cn/minutes/embed/obcnbc1k9mu4lil556h2xpvn?from=ccm>

### 踩过的坑

#### 报错问题1：非法节点报错

大家在手动制作视频时，

应该都感受过了国内大模型如豆包、deepseek会出现敏感词违规了吧，

用coze也是同理，coze会检查输入时的文案，

是否会出现政治人物名字等违规词。

具体的报错信息为：存在非法的节点。

![](img/472997effc8425fa7aeb0365fe5b3894.png)

![](img/d42a3a2d5deca7e3933a74c5e09262da.png)

解决办法就是，不要用文字，

可以换成文件上传，然后添加一个读取文件的节点来获取文字。

操作方法是，输入节点里把input改成txt文件上传，

![](img/4321485e46cf918c868a0bd6b7b462a8.png)

再添加一个读取文件的节点，

![](img/709a7986d148625299dd53de4a40438b.png)

![](img/a91b8d90963b9b1c8b2eaf977f941d95.png)

再把二创文案节点，input里换成read节点就可以了。

![](img/55a0f0334ffa174f3ce6bf2bb43e15dd.png)

也可以用读取飞书多维表格来解决（我是用的这个方法，大家自行研究吧）。

#### 图片生成限制

一样同理，重点在第五步，

生成的分镜提示词里，包含政治人物或军事敏感词，

然后在第七步会报错，无法生成图片。

在第五步的提示词里，我特地加了限制出现敏感词，

但还是有概率出现，这块还需要调试。

#### 如何避免同质化

改提示词！

第三步的文案二创提示词，

第五步的分镜生成提示词都可以改。

#### 需要多少费用

大家最关心的就是做视频需要多少费用，

如果自己手工操作剪辑的话，首先需要花上百给剪映充值，

其次需要用即梦生成大量的图片，给即梦充值。

而coze智能体，费用只有一项，给coze充值资源点。

免费用户500资源点，

9.9升级到个人进阶版，就有3万资源点。

本工作流最消耗资源的，

就是图片生成和语音合成，其次是大模型的消耗。

![](img/0a8fba4335ab66a9432525bb3c431d44.png)

预估一个5分钟的视频，大概需要1千资源点左右。

3万资源点大概可以生成20-30个视频。

我的账号目前消耗了2万资源点，大概做了一二十个视频，

当然还有反复调试的失败品也消耗了不少，

所以算下来，还是很划算的。

![](img/c241442d98ea547ec75e62ba10a3f2f1.png)

![](img/8dc9da438c0c7615360c76ada92dfde7.png)

#### 报错问题2：关键帧节点报错

这是最常见的情况，报错信息是：request sandbox failed err:segment_ids 与 duration_list 数组长度不一致

不用问，就是生成图片触发敏感词了。

可以看到，输入节点里，duration_list是11，segment_ids是10，长度不一样

![](img/c58d28e5190e0b336343b76662882484.png)

那么直接看批处理节点，可以看到序号4这张图片是空的，从0开始计算，那就是第五张图片

![](img/bebe651e7bec5d47cf09dcf1bb9f81d0.png)

直接找第5张图片，可以看到，失败！

原因写的很清楚，提示词不安全，触发敏感词了。

![](img/c5c1d64eefd9c30271221497d9d0a6d6.png)

如何解决？

第一种办法，换个文案。

第二种办法，把这个提示词丢给豆包，

问豆包这个提示词触发了什么敏感词，

然后给这个提示词继续加敏感词限制，我已经加了一些了，但是我也不知道敏感词有哪些，

可以你自己调试。

![](img/9a7d4d8a541bdc9d9f1798607da759e7.png)

第三种改关键帧代码节点，把红圈里的替换成方框里的,

意思就是跳过检查，可以保证工作流正常运行，

但是会导致的结果就是，剪映里丢失一张图片。

那么自己手动补一张图片就可以了。

![](img/06921a9cc09d953d5e8738bd40374fac.png)

#### 报错问题3：workflow cancel by system

这是coze并发问题

![](img/c21bf08ed5e3a5f3dcebc33081dfd7d7.png)

把这里改成1就可以了

![](img/c99546da5d26fc64c49d3565c67841d7.png)

### 总结

工作流节点较多，对完全0基础的小白，可能还略有难度，需要非常细心，

同时可以看看以前的智能体行动手册，了解一些基础知识。

一个稳定运行的智能体，需要反复的调试、优化，

并不是一蹴而就的。

这类视频能不能爆，很大因素取决于视频文案。

而视频文案又取决于对标视频的文案，

以及二创文案的提示词。

所以要想差异化，心思可以重点放在找对标视频及提示词改造上。

当然剩下的就是运气了。

## 重！磅！福！利！

你的工作流，搭建好了吗？

从周五发帖到今天，

已经见到太多圈友竟然真的能从上午搭建搭到晚上，

甚至搭建了好几天，

而且还很多都是零基础，甚至coze是啥都不知道的圈友。

**但是，他们竟然真的搭建出来了！**

甚至是上了年纪的，对电脑都还不是太熟练的，

我很感动，没想到一篇帖子竟然能帮助到这么多人。

有不少有基础的自己搭建出来了，

当然我也协助了二三十个零基础圈友搭建出来了。

![](img/f7df370c95b96729870da2552639e391.png)

![](img/ba266b9153db5b323f08ee0b84cad8d4.png)

![](img/dadc5d9e2a21eb8bb0601f469beb4081.png)

![](img/599afb057a140e66468873077f48e4ad.png)

![](img/00437d56b135c77a1118f0f33ef4a640.png)

![](img/827749267fb4575e62c5f0f923e43263.png)

![](img/272e1de62c0db08163cca20c8015bfda.png)

![](img/51c68d4f15462db46108d72686ca1086.png)

![](img/7775896a1fddf954c7271b0aacb820fe.png)

![](img/c391a1e38c45ef87afe8658518481015.png)

![](img/f4f244b7ca06d9cb5f7cbb7d25c39f9b.png)

![](img/2a76872c3b661bb36154e9eb8e38b42d.png)

但是，依然还有不少小白在评论区或者私信遇到问题，

哪怕是刚刚，还有几个圈友在星球私信请教，

怎么办？

![](img/47ac45df9ca4b633b6cb054683b98674.png)

![](img/30cf09daf8c66b0ae0af9bb2872948e9.png)

![](img/c2689b696d12e58274b7a1ec03b619f1.png)

我要公开源码了！

纯纯小白的伸手党复利！

**大家感谢破局平台吧。**

![](img/dabc68531f797fc45d4b095153a02fbc.png)

工作流直接给你，你直接导入，就可以直接使用！

**源码**

这个是源码

![](img/475cf1b538622711fb3e92676939d8bc.png)

[Workflow-renwugushi_poju_2-draft-1521.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Y3qjbNCWVoNaiZxv8fGcpnPBnud)

下载这个源码，

![](img/bcaaf16b815e769227eee810bedb6f4a.png)

然后在这导入，就可以直接使用了。

所有问题都解决好了，放心食用~

怎么使用呢？

把对标文案放到txt文件里，然后上传到input（这样可以避免敏感词）

这里我多加了一个参数music，也给大家准备好了，直接下载

（主要前面教程里用的是我云服务的在线音乐，大家太热情了，一直在烧我的流量，上午欠费了，所以换成本地音乐）

音乐下载在这，在这，下载音乐然后上传

![](img/409ad411edf653c56fab35fcbba49157.png)

[我爱你中国.MP3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FGcIbcbOCozuUDx1ov3clc5EnrC)

参考这个截图：

等待几分钟，就出来了。

![](img/6d76f79e338d0c35c00730197424225f.png)

然后怎么使用，就看看前面的使用教程吧。

当然，想学习这个智能体的，我也录制了35分钟的有声讲解视频可以学习：

<https://my.feishu.cn/minutes/embed/obcnbwv87q3a53335z8sohjr?from=ccm>

最后，祝大家都能爆爆爆单！