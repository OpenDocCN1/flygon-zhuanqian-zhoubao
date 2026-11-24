# 人工智能人物故事带货助手上线！3分钟自动出片，告别漫长剪辑

各位朋友你好，我是曾年轻，身兼破局实践者与全栈程序员，长期钻研人工智能智能体。小红书虚人资料账号早已引入智能体，那1500人参与的短视频带货红利项目，又怎能缺少这样的智能助手？当然要有，现在正式推出！

这份指南已被几十位社群好友反复要求更新。上周，当大伙儿还在为剪辑单个视频耗费两小时甚至更久时，我在社群里抛出人物叙事智能体的威力，立刻引发热烈讨论。它能三分钟自动完成人物叙事视频，半小时内产出六条；而手动剪辑，单条至少也要两个小时。

![](img/f0be1159b094fb33bf9eb12a872e303d.png)

![](img/c57be8c1deb2d8b4bda1f30d9ad22099.png)

![](img/cd4c73a5a41e7764cd0946f4d6cf1ecc.png)

由此可见，大家多么渴望拥有这样一款智能体，只为摆脱熬夜剪片的痛苦。一周过去了，不少圈友陆续私信催促。因家人生病耽搁了几天，但现在终于完成。近日连夜加班，为社群朋友们赶制完成。花了三四天时间，反复研读教练提供的SOP手册与直播录像，调试了几十遍智能体，全部分享出来，不保留。（特别感谢教练们提供的详尽且耐心的SOP手册和直播内容）

几位圈友表示从未接触过智能体，担心学不会，所以我尽量写得详尽如保姆手册。有任何不明白的地方，欢迎在评论区留言，发现不足我会持续完善。若想了解智能体生成视频的底层逻辑，可参考我之前的精华文章：肝10小时8千字吐血拆解《假如...-知识星球。

### 实测成果展示

先来看实际效果，我的新号发布了9条视频，涨粉75人，其中一条播放量过万，一条不足一千，其余基本都超过千次播放。没有出现大爆款，也没有违规情况，数据表现比较稳定。

![](img/794f31c9435cabcbc06b3fd36d7c5d5c.png)

再展示几个智能体直接生成的视频，完全不用修改，每个素材都是智能体直出并自动剪辑好。视频长度取决于对标视频的文案长度。生成效果如何，大家自行评判。

![](img/c62ab151327aa2f8c2bd1edf0bbc0ede.png)

[0112_沈安娜.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Kj4BbAADJoyrLIxKWvsc9LBZnyc)

![](img/f8ab96c91e216f3240b890961b0e1c7c.png)

[0112_张梅溪.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RBl5bXMFSoJReRxwIaBcEStWnDe)

![](img/e6500c4e1d2e78a8338014a695b844f5.png)

[0112_周淑萍.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/F5eebGKzYoU1JvxDr4qcleH4ngb)

### 前期准备

#### Coze账号注册

选Coze还是n8n？对开发者来说，无论哪个都只是工具，选对适合自己的最重要。今年Coze原生集成剪映小助手，对新手友好，无需搭建服务器，因此我选择了Coze。访问官网注册账号，新手如不清楚注册流程，可参考往期行动营的智能体手册。

Coze官网：https://www.coze.cn/overview?invite_code=ccac4fae70e244f5a9189ae169dbc6fb

![](img/2f5a7896e998c5414007e4d07689aaa2.png)

注册后会有500个资源点，但本智能体需要大量生成图片，500点远远不够。再充值9.9元开通个人进阶版，即可获得30000资源点，足够生成上千张图片。（目前我制作了十几个视频，消耗了约两万资源点。）

![](img/57ad1b5de613fba6d0f91889c4aa8324.png)

#### 剪映小助手安装

智能体最终输出的是一个ID，必须通过剪映小助手解析，转化为剪映草稿。虽然Coze官方也有剪映小助手，但我使用的是第三方版本，因此需要额外下载。

下载地址：https://miheai.com/#/jianying

官方教程：【米核】米核剪映小助手草稿配置使用和下载 https://dnzxbt4fho.feishu.cn/wiki/HVPBwaGsRicw2XkpLHwc8WCRn4c

![](img/81ca7815180dd288f4b186f53a586342.png)

安装完成后，扫码登录。

![](img/a8250e102e529aa0b586693cdf037f26.png)

接下来至关重要的一点：务必设置剪映草稿路径，且路径必须与剪映本身一致。具体路径查看：

![](img/ba44ba3e650f87611e1b09bfd6291d72.png)

![](img/002375a489aef44742cffda7ea37de6d.png)

#### 剪映使用

最后是剪映环节。智能体生成的本质是剪映草稿，只需用剪映打开草稿，检查无误后直接导出即可。这样生成的效果与手动剪辑一致，工作流把重复性的工作全部自动化了。

![](img/9106adab2eddf08e2d022b4feb2c0249.png)

### 工作流设计思路

智能体是基于教练们提供的手册，逐步摸索搭建而成，所以它的逻辑与手工操作基本一致。

![](img/b903014dcfa63a1e2f64f945da06b37a.png)

手工流程梳理如下：

1. 寻找对标视频
2. 从对标视频提取文案
3. 文案二次创作
4. 根据文案生成分镜提示词
5. 根据文案生成语音
6. 根据分镜提示词生成图片
7. 根据文案生成字幕
8. 剪辑，将音频、字幕、图片剪成视频
9. 制作封面

手动完成整个流程，单条视频至少要两个小时。智能体的作用是自动化完成第3步到第9步。

为什么跳过第1、2步？因为找对标视频是爆款的核心因素之一；另外，前两步本身非常繁琐，如果要做自动化，应该单独建一个智能体，否则系统会过于沉重。按照程序员的单一职责原则来看是这样，但目前没必要，省掉90%的重复工作，把关键的10%留给自己处理就足够了。除非你运营矩阵账号，一人管理十几个号，那时候可以再开发一个自动监测爆款视频的智能体。

接下来给大家看看超高清流程图。

![](img/bf412dda6616dd529e26ca385bef3f10.png)

### 实操搭建教程

不多废话，直接进入实操。

#### 第一步，新建工作流

在资源库右上角即可创建工作流。

![](img/8c242316eabcebfbdc4a0f8c72542b39.png)

![](img/42633293845762a2721cbce07f681904.png)

#### 第二步，配置开始节点

开始节点没什么可配置的，就是input，用来输入视频文案。

![](img/e3e993a188e71037645aeeb2788c6762.png)

#### 第三步，文案二次创作

功能：依据文案生成分镜字幕脚本。添加大模型节点。

![](img/9579288e177065e3db4ed8f66373cb97.png)

选用大模型Kimi-k2，大模型提示词如下：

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

#### 第四步，生成分镜

功能：依据文案生成分镜字幕脚本。提示词重点：严格保持原文内容，不能修改或删除；JSON格式必须正确；第一句单独成镜，后续每2句一镜。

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

#### 第五步，生成分镜提示词

功能：为每个分镜生成AI绘画提示词。这里我严格要求所有图片必须是纯黑白风格，想要改成其他风格，修改这个提示词即可。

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

#### 第六步，生成封面标题与副标题

标题如下：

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

#### 第七步，生成图片

首先添加一个批处理节点，再配置参数。输入配置取自上一节点的输出，输出是批处理体的三个节点。

![](img/630462137fa81e9215032270b40e58b4.png)

批处理节点内，再添加一个生成图片的节点，图片比例选9:16。

![](img/24a76c508de8f860e28899db2be7b2a1.png)

#### 第八步，合成语音

添加插件，搜索“语音合成”，选用扣子官方插件。

![](img/d8b06e26caa8fc32bb26b728970d7c82.png)

语速设为0.9，音色选择东方浩然。

![](img/af468a03f41dc13ed2752fa1aaadec63.png)

![](img/4fc3af55b3fbed3ad5ebc10d83c8591f.png)

![](img/369e06687332e35852ebe804bd9fdc6a.png)

接着把语音上传到剪映小助手，添加插件搜索剪映小助手，

![](img/f91e937a425d84acb18af18217e2c218.png)

选择获取音频时长，

![](img/821725a7b50307bfbe1932541e360119.png)

配置上一个节点的语音即可。

![](img/a10454ddc33e648b04541ddee97d4e30.png)

#### 第九步，整理素材

经过前面操作，所有素材都准备好了，接下来按时间轴顺序逐一整理，这步很关键，会计算出所有素材的起始时间。代码已准备好，直接复制粘贴即可，想了解代码的，把代码节点丢给AI让它为你分析。

剪映小助手自动化操作指南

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
把参数和代码依照示例填入即可。

![](img/9909849a91970584a6b48c42390aa572.png)
至于输出参数，种类非常多，

![](img/4fbe03669c0112a6e8be5c4f6d7549ed.png)
不过无需手动逐一填写，

![](img/697f56a8ff460b29bef412b3221848a3.png)
有个省时技巧，能一键生成。只需点击“试运行”，让程序运行到指定的代码节点，接着会出现“同步输出”按钮，点击一下，参数就会自动填充完毕。

![](img/151497a90891f8dd5d85ef139034d36a.png)
#### 第十步，新建剪映小助手草稿
接下来的操作全部围绕剪映小助手展开。在插件中选择剪映小助手的create_draft功能。

![](img/0f80bfa15dca28b1233af06e340fd1d1.png)

![](img/15eb114f9750f51c3d48a9661b640a8e.png)

![](img/6441bfa104b7827fdb1334a29018a89f.png)
#### 第十一步，导入音色
参数应该关联哪个节点，请对照我框中标注的内容来填。

![](img/c09e595a2f65d7d56c1523997f999891.png)
#### 第十二步，导入图片

![](img/f7660a64629e16b642867735658ad842.png)
#### 第十三步，导入背景音乐

![](img/f7660a64629e16b642867735658ad842.png)
#### 第十四步，导入关键帧
首先需要建立关键帧，直接使用代码节点就能完成。代码：

代码节点必须锁定 Python，这一点不可妥协。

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

搭建完成之后，记得把关键帧文件上传上去。

![](img/00c357d3e83bf23acf53186ad9be8cb2.png)

![](img/f0d28698cf8e5fe7523d5a466e89d170.png)

![](img/07301f47503aa2e58eee172f7c02908f.png)

#### 第十五步，上传字幕与标题

先准备好字幕素材。

![](img/82e76a754c9d775a3a7192fa8aa3176e.png)

接着制作封面的主标题。

![](img/5c0b7d7e6c18b05833f255b761dfeefb.png)

再补充封面的副标题。

![](img/2684faf5f0640e497fd652a8c951dac8.png)

封面角落还要加一行提示语：“图片由AI生成，不构成不良引导，仅供参考”。

![](img/473f72f7e4661e9a53028432322a460e.png)

接下来开始上传：依次传入字幕、主标题、副标题，最后是AI绘图提示词。

![](img/209018bf5cee3a7c0382955d84b215ef.png)

![](img/934e83177580fd793c6325e588f2d5e0.png)

![](img/5a18d63720a0cb98497dfb2731901205.png)

![](img/c8f29c48c4281b428f4185176f1dc45d.png)

#### 第十六步，配置结束节点

到了收尾环节，核心任务只有一个：输出 create_draft 对应的 draft_id。拿到这个 ID 就算完成了。

![](img/9c962d4fd42c2f73402a091b6d6ede2a.png)

最终效果如下所示：

![](img/1dc18e1be122845650641abe553c7ab5.png)

### 实操教程

流程搭好后，实际使用分四步就能搞定。

#### 第一步，寻找对标并提取文案

和手工操作思路一致，用元宝把文案提取出来。

![](img/daa5464b6be3fdcd6f007721e5a3ff42.png)

![](img/2ae6c9555b74a4f635255075335a0b31.png)

#### 第二步，生成视频 ID

点击“试运行”，接着输入文案。

![](img/a7e477689f9b2b17caf44989972d5c5f.png)

等待 3-6 分钟，就会得到一个视频 ID。

![](img/5822416636a71cb00f103720bb651acc.png)

#### 第三步，用剪映小助手解析视频

打开剪映，输入刚才得到的 ID，点击“创建剪映草稿”，工具会自动把视频下载到草稿箱里。

![](img/7119fa90377e6ce11b58ad136a8fca90.png)

#### 第四步，在剪映里导出

打开剪映，最新的视频会出现在列表中，第一次进入画面是全黑的，退出后重新进入就正常了。

![](img/bce1efc4f1090b38ac49a7897b1a7a62.png)

进去之后就能看到最终成品。

![](img/30bbbab5f1b94df7df1fdd7d71255cf5.png)

最后点击导出就可以了。

![](img/cc4db895a0753d2cb7f49f7dd2f9b732.png)

### 视频指导

反响不错，特别为新手准备了视频福利。考虑到很多人还没接触过智能体，我录制了一段视频教程，由于在上班，所以没有声音。视频重点演示工作流中各个节点的配置细节，纯图文字确实难以说清楚。建议把视频下载下来，用剪映打开，逐帧对照每个节点的设置进行实操。

<https://lqgz7wouh4x.feishu.cn/minutes/embed/obcnbc1k9mu4lil556h2xpvn?from=ccm>

### 常见问题与避坑指南

#### 问题1：非法节点报错

手动做视频时，想必大家也遇到过豆包、DeepSeek 这类国内大模型因为敏感词违规的情况。用 Coze 也是一样，平台会检查输入文案里是否包含政治人物等违规词，报错提示为：存在非法的节点。

![](img/472997effc8425fa7aeb0365fe5b3894.png)

![](img/d42a3a2d5deca7e3933a74c5e09262da.png)

解决思路：不要直接输入文字，改为上传文件，再增加一个读取文件的节点来获取文字。具体做法：在输入节点里，把 input 改成 txt 文件上传，

![](img/4321485e46cf918c868a0bd6b7b462a8.png)

再添加一个读取文件的节点，

![](img/709a7986d148625299dd53de4a40438b.png)

![](img/a91b8d90963b9b1c8b2eaf977f941d95.png)

然后把二创文案节点的 input 改成 read 节点即可。

![](img/55a0f0334ffa174f3ce6bf2bb43e15dd.png)

另外，也可以通过读取飞书多维表格来解决（我就是这么做的，大家自行研究）。

#### 图片生成受限

同理，关键在第五步。如果分镜提示词里包含政治人物或军事敏感词，会在第七步报错，导致无法生成图片。我在第五步的提示词里专门加了敏感词限制，但仍有概率出问题，这部分还需要继续调试。

#### 如何避免同质化

核心在于修改提示词！第三步的文案二创提示词，以及第五步的分镜生成提示词，都可以进行调整。

#### 费用大概多少

大家最关心的就是做视频要花多少钱。如果手动剪辑，首先得给剪映充值上百块，其次还要用即梦生成大量图片，也要给即梦充值。而 Coze 智能体只有一项费用：给 Coze 充值资源点。免费用户 500 资源点，9.9 升级个人进阶版就有 3 万资源点。这个工作流最耗资源的是图片生成和语音合成，其次是大模型消耗。

![](img/0a8fba4335ab66a9432525bb3c431d44.png)

预估一个 5 分钟的视频，大约需要 1 千资源点左右。3 万资源点大概能生成 20-30 个视频。我的账号目前消耗了 2 万资源点，大概做了十几个视频，当然还有反复调试产生的失败品也耗了不少，算下来还是挺划算的。

![](img/c241442d98ea547ec75e62ba10a3f2f1.png)

![](img/8dc9da438c0c7615360c76ada92dfde7.png)

#### 问题2：关键帧节点报错

这是最常见的情况，报错信息是：request sandbox failed err:segment_ids 与 duration_list 数组长度不一致。不用多问，就是生成图片时触发了敏感词。可以看到，输入节点里，duration_list 是 11，segment_ids 是 10，长度不一致。

![](img/c58d28e5190e0b336343b76662882484.png)

接着看批处理节点，可以发现序号 4 的图片是空的（从 0 开始计算，也就是第五张图片）。

![](img/bebe651e7bec5d47cf09dcf1bb9f81d0.png)

直接找第 5 张图片，可以看到标记为失败，原因写得很清楚：提示词不安全，触发了敏感词。

![](img/c5c1d64eefd9c30271221497d9d0a6d6.png)

怎么解决？

第一种方法：换个文案。

第二种方法：把这个提示词发给豆包，问它触发了什么敏感词，再针对性加上敏感词限制。我已经加了一些，但也不知道具体有哪些敏感词，需要大家自己调试。

![](img/9a7d4d8a541bdc9d9f1798607da759e7.png)

第三种方法：修改关键帧代码节点，把红圈里的内容替换成方框里的，意思是跳过检查，这样可以保证工作流正常运行，但后果是剪映里会少一张图片，大家手动补一张就行。

![](img/06921a9cc09d953d5e8738bd40374fac.png)

#### 问题3：workflow cancel by system

这是 Coze 的并发问题。

![](img/c21bf08ed5e3a5f3dcebc33081dfd7d7.png)

把这里改成 1 就可以了。

![](img/c99546da5d26fc64c49d3565c67841d7.png)

### 总结

工作流节点比较多，对完全零基础的新手来说，可能还是有点难度，需要非常细心，也可以回顾以前的智能体行动手册，了解一些基础知识。一个稳定运行的智能体，需要反复调试、优化，并不是一蹴而就的。这类视频能不能爆，很大程度上取决于视频文案，而视频文案又取决于对标视频的文案，以及二创文案的提示词。所以要想做出差异化，重点可以放在寻找对标视频和改造提示词上。剩下的就是运气了。

## 重磅福利

你的工作流搭好了吗？从周五发布到现在，已经看到太多圈友竟然真的能从上午搭到晚上，甚至搭了好几天，而且很多都是零基础，甚至不知道 Coze 是什么的圈友。

**但是，他们竟然真的搭建出来了！**

甚至是上了年纪、对电脑不太熟练的朋友，我也很感动，没想到一篇帖子能帮到这么多人。有不少有基础的朋友自己搭建出来了，当然我也协助了二三十个零基础的圈友搭建成功。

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

不过，依然有不少小白在评论区或私信里遇到问题，哪怕是刚才，还有几个圈友在星球私信请教，怎么办？

![](img/47ac45df9ca4b633b6cb054683b98674.png)

![](img/30cf09daf8c66b0ae0af9bb2872948e9.png)

![](img/c2689b696d12e58274b7a1ec03b619f1.png)

我要公开源码了！纯纯小白的伸手党福利！

**大家感谢破局平台吧。**

![](img/dabc68531f797fc45d4b095153a02fbc.png)

工作流直接给你，直接导入就能使用！

**源码**

这是源码

![](img/475cf1b538622711fb3e92676939d8bc.png)

[Workflow-renwugushi_poju_2-draft-1521.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Y3qjbNCWVoNaiZxv8fGcpnPBnud)

下载这个源码，

![](img/bcaaf16b815e769227eee810bedb6f4a.png)

然后在这导入，就可以直接使用了。所有问题都解决好了，放心使用~

怎么用呢？把对标文案放到 txt 文件里，然后上传到 input（这样可以避免敏感词），我还多加了一个 music 参数，也准备好了，直接下载。

（之前教程里用的是我云服务器上的在线音乐，因为大家太热情，一直在烧我的流量，上午欠费了，所以改成了本地音乐。）

音乐下载在这，在这，下载音乐后上传。

![](img/409ad411edf653c56fab35fcbba49157.png)

[我爱你中国.MP3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FGcIbcbOCozuUDx1ov3clc5EnrC)

参考这个截图：等待几分钟，就出来了。

![](img/6d76f79e338d0c35c00730197424225f.png)

具体怎么用，可以看看前面的使用教程。

当然，想学习这个智能体的，我也录制了 35 分钟的有声讲解视频供学习：

<https://my.feishu.cn/minutes/embed/obcnbwv87q3a53335z8sohjr?from=ccm>

最后，祝大家都能爆爆爆单！