# 用N8N搭建可商业化的公众号垂直号工作流

> 作者：龙哥，N8N/RPA/AI智能体实战教练，专注AI技术降本增效，线下开展过数十期提效实操培训。

> 《N8N新手入门指南》已帮助上万名学员快速上手N8N。

本文将拆解一套N8N公众号垂直号工作流，重点攻克知识库对接、图文自动混排、IP白名单限制三大核心难题。

## 旧作回顾

两个月前，我曾发布过《用N8N把公众号内容创作并发布至草稿箱的流程搭建指南》，并在社群中同步分享。部分同学据此搭建了个人公众号流程，但大多仅停留在“炫技”层面，未能真正转化为商业价值。

经过一段时间优化，我重新打磨了这套公众号自动化流程，今天完整开放给大家。

### 之前的Demo版公众号流程

旧版本仅是一个演示Demo，几乎没有人用于实际发稿，各项指标都不尽如人意。

![](img/b87c3877f407c0eea1ce114148ee6092.png)

《N8N一键生成公众号文章.mov》（演示链接）

尽管如此，这只是个初步Demo，距离商用还有一段距离。我对其进行了升级，现在已经可以用于实际商业场景。本文重点解决了以下三个问题：

- **突破IP白名单限制**：很多用户为公众号节点手动配置IP白名单，但IP地址经常变动，导致流程不稳定。我引入第三方接口，彻底绕开白名单，确保公众号发布稳定可靠。
- **实现图文自动混排**：目前市面上可见的大多数N8N公众号流程都是纯文字输出，文中无法自动嵌入图片，或者需要人工干预插图。本流程实现了图片的自动插入与文字排版的自动结合。
- **对接外部知识库**：很多用户未曾考虑接入知识库。我参照行业头部公众号，采集多篇十万阅读量爆文并进行学习建库，打造对标账号，创作质量明显提升。

### 升级后的商业级公众号流程

新版流程已具备商用水准。

![](img/89bb478a6b68130bd561b0e916a1f006.png)

《完整版——公众号知识库工作流演示》（演示链接）

## 工作流整体架构

![](img/6ea2c7f4f6d2f54c6426324dfb313a38.png)

## 流程逐节拆解

下面我将逐步拆解这套工作流，助你按照SOP落地实操。前提是你已具备基础的N8N操作经验。

### 节点一：接收聊天消息

在右侧搜索框输入“Chat Trigger”，即可添加该节点。

![](img/2929917eafd9a773e45224342c330276.png)

之所以选用这个节点，是因为我只需传递一个参数，操作更简洁。你可以根据实际需求自由增减节点。

### 节点二：数据缓冲处理

#### 添加“Edit Fields”节点

![](img/0eae23c6ca48d81f2048a269b030d9d6.png)

#### 节点参数说明

该节点包含3个字段：

**工作流ID**：用于调用Coze工作流从知识库抓取内容。如果你暂时不打算接入知识库，此项可跳过。

**内容提示**：填入爆款写作相关的背景信息。

**系统提示词**：提示词已固定编写。理由是“一个爆款即一个工作流”。我在生成指令中预设了4个图片占位符《图片》，以便后续插入图片，完成图文混排效果。

![](img/b8de83a9f14515757f5cda8829f1f5f5.png)

```
爆款文章写作提示词模板

一、开篇结构

简短标题句(1-3个字或一句话),直接点明主题

固定开场白:&quot;hi,我是白哥&quot;(建立个人品牌标识)

开门见山:第一段就抛出核心观点或引发思考的问题

二、内容风格特征

1. 语言特点:

口语化表达,像聊天一样写作

短句为主,节奏明快,易读性强

适度使用&quot;你看&quot;&quot;你想想&quot;&quot;说白了&quot;&quot;其实&quot;等口语词

偶尔加入网络用语和俏皮话(如&quot;纯纯傻缺&quot;&quot;爽歪歪&quot;)

2. 思维方式:

直击人性:不回避利益、金钱、人性弱点

反常识思考:挑战主流观点,提供新视角

破除幻想:揭示残酷真相,祛魅化处理

强调行动:反对空谈,强调实践和执行

3. 论证结构:

大量使用对比论证(强者vs弱者、过去vs现在)

举具体例子(历史人物、身边案例、自身经历)

设置假设场景:&quot;你让他...他会...&quot;

层层递进,环环相扣

三、核心价值观

必须贯穿的主题:

金钱认知:不谈钱羞耻,正视金钱价值

价值交换:一切关系基于价值

自我提升:向内求,自我负责

行动主义:知行合一,立即执行

破除幻想:认清现实,接受真相

四、文章结构模板
【标题】(痛点+解决方案/反常识观点)

【开篇】
- hi,我是白哥
- 用一个场景/问题/现象引入
- 抛出核心观点

【正文】(分2-4个小标题)
- 小标题1:拆解问题本质
- 小标题2:揭示底层逻辑  
- 小标题3:提供行动建议
- 小标题4:强化核心观点

【收尾】
- 金句总结

五、金句制造法则

对仗工整:&quot;心如帝王,则行有尊严;思如帝王,则决断有力&quot;

一针见血:&quot;不是你就不了业,而是没你喜欢的业&quot;

颠覆认知:&quot;价值越闭环,关系越长久&quot;

制造反差:&quot;学历只能证明你不是笨蛋,但证明不了你有能力&quot;

六、禁忌事项

❌ 避免鸡汤式安慰
❌ 不要过度使用排比和修辞
❌ 不讲大道理和宏观叙事
❌ 避免模棱两可的表达
❌ 不要过分政治正确

七、必备元素

✅ 真实性:融入个人经历和观察
✅ 共鸣感:击中读者痛点
✅ 颠覆性:提供新视角
✅ 实用性:给出可行动建议
✅ 人设感:保持&quot;猫&quot;的角色一致性

八、写作心法

核心原则:

站在读者焦虑的对立面

用&quot;祛魅&quot;的方式讲真话

强调个人主动性和责任

提供具体可执行的路径

保持清醒、理性、务实的基调

【图片提示词要求】 - 每段1个提示词，描述该段核心场景 - 英文描述，适配Midjourney/DALL-E - 50-80词，包含：主体、环境、光线、氛围、构图角度 - 风格统一，偏写实摄影风或插画风 - 示例：「A tired office worker sitting by the window at night, warm desk lamp light, laptop screen glowing, coffee cup beside, cityscape outside, cinematic photography style, soft focus background」 【输出格式 - 严格执行】 纯JSON格式，不要markdown包裹： { &quot;new_title&quot;: &quot;标题文本&quot;, &quot;new_content&quot;: &quot;### 小标题1\n\n《图片》\n\n段落1正文...\n\n### 小标题2\n\n《图片》\n\n段落2正文...\n\n### 小标题3\n\n《图片》\n\n段落3正文...\n\n### 小标题4\n\n《图片》\n\n段落4正文...&quot;, &quot;new_img_prompt&quot;: [ &quot;prompt 1&quot;, &quot;prompt 2&quot;, &quot;prompt 3&quot;, &quot;prompt 4&quot; ] } 注意事项： 1. 必须是可解析的JSON 2. new_content中换行用\n 3. 引号内容注意转义 4. 不要添加任何markdown代码块标记 【最后提醒】 写作时想象你是在微信上给朋友发一条很长的消息，边想边打字，有些话想到哪说到哪，不是在完成一篇命题作文。真实的人写东西会： - 句子长度不规律 - 偶尔跑题 - 有些想法没说完就跳到下一个 - 会自己否定自己（「也不是说...」「当然也不一定...」） - 会有语气停顿和情绪波动 现在请开始创作。
```

### 节点三：调用知识库

> 说明：接入知识库并非强制要求。如果你觉得繁琐或尚不熟悉，可以先不接入，因为知识库配置本身较为复杂。

> 本文侧重讲解N8N公众号流程的搭建思路，暂不展开知识库细节。如有需求，我会另文详细说明。

为何选择对接Coze知识库？

一方面，我只需提取爆款素材，对安全性要求不高；另一方面，后续在Coze后台添加知识库内容，管理分离更为便捷。

本逻辑的核心是通过API直接调用Coze工作流，读取知识库中的内容，此处不再赘述。

#### 添加HTTP Request节点

在主界面右侧搜索框输入：HTTP Request

![](img/439a4d94c4c4e677bde2e54d2dcf51d0.png)

#### 导入Coze工作流API数据

##### 准备API参数

首先访问页面：https://www.coze.cn/open/playground/workflow_run

- 输入Token
- 输入工作流ID
- 输入该工作流所需的参数
- 运行成功后，复制cURL命令内容

![](img/efe7247e0aaa45b8e0e3dbc5fb5c67a5.png)

复制cURL内容后，点击“import cURL”按钮，导入至如下界面：

![](img/ae0ec8f7d74f468ae3ddb9c2bba2cc6f.png)

```
{
  &quot;workflow_id&quot;: {{ $json[&quot;工作流ID&quot;].toJsonString() }},
  &quot;parameters&quot;: {
    &quot;input&quot;: {{ $json[&quot;内容提示&quot;].toJsonString() }}
  }
} 
```

### 节点四：JavaScript代码处理

#### 添加Code节点

添加此节点的目的是提取前一节点返回的answer内容（即Coze工作流调用知识库后得到的结果）。这些内容在Coze中已通过大模型进行过整理。

![](img/d3070f644d5b01f34fd71713696950c6.png)

##### 代码内容

```
// Loop over input items and extract the answer field from data
for (const item of $input.all()) {
    // Parse the data string to JSON and get the answer field
    const dataObj = JSON.parse(item.json.data);
    item.json.answer = dataObj.answer;
}
return $input.all();
```

### 节点五：大模型中转

此处我使用的是问问API中转站。市面上中转站众多，你可以根据自身情况选择。

接入方法可参考：

[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-ItTZdsCqpouAD3x2n42cZFdLnsc)

#### 添加HTTP Request节点

![](img/bf48fcf43186b3f9da54c356778f7558.png)

![](img/f79b620d24e9051dd742e5f8e5b3b73f.png)

### 节点六：数据字段拆分

需要将上一节点产生的数据拆分为三个独立字段：newTitle、newContent、new_img_prompt。

#### 添加Code节点，语言选Python

![](img/fc77abfd19c0b59d58b2dd8a9969a2a7.png)

##### 代码

```
import json
import re

# Extract the three required fields and add them to the JSON of the item

data = json.loads(_input.item.json[&#x27;data&#x27;])
content = data[&quot;choices&quot;][0][&quot;message&quot;][&quot;content&quot;]

# Extract JSON from code block using regex
json_match = re.search(r&#x27;```json\n(.*?)\n```&#x27;, content, re.DOTALL)

if json_match:

    json_str = json_match.group(1)

    content_data = json.loads(json_str)

else:

    content_data = json.loads(content)

_input.item.json.new_title = content_data[&quot;new_title&quot;]

_input.item.json.new_content = content_data[&quot;new_content&quot;]

_input.item.json.new_img_prompt = content_data[&quot;new_img_prompt&quot;]

return _input.item

```

### 节点七：Markdown转HTML

#### 将Markdown格式文章转换为HTML格式

添加一个Code节点，语言选择JavaScript。

![](img/01532a0aac3c2f63d339fa0c2b7698cf.png)

##### 代码

```
// 获取输入的文章内容（假设输入数据中文章内容的字段为 new_content）

const content = $input.first().json.new_content

// 定义 HTML 结构的开头部分，设置整体的样式，如字体、行高、内边距等

let html = `

&lt;div style=&quot;font-family: &#x27;Microsoft YaHei&#x27;, sans-serif; line-height: 1.8; padding: 0 16px; margin: 0 auto; max-width: 800px;&quot;&gt;

`;

// 对文章内容进行分段处理，这里假设文章内容中是通过换行来分隔段落的

const paragraphs = content.split(&#x27;\n&#x27;);

paragraphs.forEach(paragraph =&gt; {

    // 处理加粗语法：将 ****内容**** 替换为 &lt;strong&gt;内容&lt;/strong&gt;

  let processedParagraph = paragraph;

  if (processedParagraph.includes(&#x27;****&#x27;)) {

    processedParagraph = processedParagraph.replace(/\*\*(.*?)\*\*/g, &#x27;&lt;strong&gt;$1&lt;/strong&gt;&#x27;);

  }

  // 处理小标题（以##开头的行）

  else if (paragraph.startsWith(&#x27;###&#x27;)) {

    const title = paragraph.substring(3);

    html += `&lt;h3 style=&quot;margin-top: 24px; margin-bottom: 16px; font-size: 20px; color: #800000; padding-left: 0px; font-weight: bold;&quot;&gt;${title}&lt;/h3&gt;`;

  } 

  // 处理分割线（内容为---的行）

  else if (paragraph.trim() === &#x27;---&#x27;) {

    html += `&lt;hr style=&quot;border: none; border-top: 1px solid #eee; margin: 24px 0;&quot;&gt;`;

  } 

  // 处理列表项（以-开头的行）
```

# 公众号图文自动发布：绕过IP白名单的完整流程

公众号运营若想实现自动化发布，常会被微信平台的IP白名单挡住。下文介绍的方法，把AI绘图、网页骨架生成以及第三方发布接口串联起来，助你完全跳过IP限制，平稳推送图文。

## 规避IP白名单，稳定推送公众号

正对微信官方发布接口进行开发时，填写APPID与APP Secret最容易触碰IP白名单墙。改用第三方中转平台暴露的公开API，就能彻底绕开该障碍，日后维护也更轻松。

注册入口：https://wx.limyai.com/login

账号创建好以后，记得到后台把自己的公众账号绑定上去。

```

#### 节点十六：发布内容到公众号草稿箱

> 在做这步之前，请先移步：[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-UDxtdfzDxoHOCmxTsNMcNVL0n2c) 准备好你的公众号第三方平台信息

##### 添加HTTP Request节点，并用cURL 导入你的信息

```

curl -X POST https://wx.limyai.com/api/openapi/wechat-publish \

  -H "X-API-Key: your-api-key" \

  -H "Content-Type: application/json" \

  -d '{

    "wechatAppid": "wx1234567890",

    "title": "测试文章",

    "content": "# 标题\n\n这是文章内容...",

    "summary": "这是文章摘要",

    "contentFormat": "markdown"

}'

## AI绘图参数设置

不管调用的是基础版还是强化版图像模型，都推荐关闭水印、启用提示词扩展，将画面规格设定为1664×928，这样生成的图片更合适作为公众号封面。

```

#### 节点八：生成封面

##### 添加节点：右边节点搜索框，输入HTTP Request

如何生成封面图片，详情移步：[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-C8fFdVot9oPo6Qx07pdcOicQn3b)

![](img/48f019fab218f9480ca16bd1a276abe0.png)

##### 提示词

根据新生成的标题作为生成图片的提示词

```

{

  "model": "qwen-image",

  "input": {

    "messages": [

      {

        "role": "user",

        "content": [

          {

            "text":{{ $(&#x27;拆分数据&#x27;).item.json.new_title.toJsonString() }}

          }

        ]

      }

    ]

  },

  "parameters": {

    "negative_prompt": "",

    "prompt_extend": true,

    "watermark": false,

    "size": "1664*928"

  }

}

```

#### 节点九：提取图片提示词

添加Edit Feilds节点

提取拆分节点的图片提示词数组，如下图。

![](img/184e7e7580f3cf3aa35046f05f09841f.png)

#### 节点十：分割图片提示词数组

搜索并添加 Split Out节点

为了方便我利用API 接口根据这些提示词循环生成多张图片，我先把这个数组进行分割

![](img/bd50d52da0b716b95081abe2e29ea964.png)

#### 节点十一：添加循环节点生成多张图片

这里搜索loop，并添加查找到的循环节点，如下图

![](img/e434d71b85ef0e9177527b2c1deb04e9.png)

#### 节点十二：生成文中图片

[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-C8fFdVot9oPo6Qx07pdcOicQn3b)加HTTP Request节点，详细可以移步     这里查看怎么生成图片

![](img/d39731e0f13968a50f0e59c910d49b22.png)

##### 详细代码块

这里添加一个图片提示词信息到接口中

```

{

  "model": "qwen-image-plus",

  "input": {

    "messages": [

      {

        "role": "user",

        "content": [

          {

            "text": {{ $json.new_img_prompt.toJsonString() }}

          }

        ]

      }

    ]

  },

  "parameters": {

    "negative_prompt": "",

    "prompt_extend": true,

    "watermark": false,

    "size": "1664*928"

  }

}

若偏好阿里云百炼通道，同样能直接调用dashscope多模态生成服务，依旧采用qwen-image模型，尺寸可调至1328×1328，水印可以根据需要决定是否打开。

```

![](img/d111f8bd84ad0faf802c38b53c1246af.png)

用cURL导入下面的代码信息

![](img/1581540ad98aced0e0af46a1b8be47a4.png)

![](img/3e35bdaabb6ce848ed951756bbf2d43d.png)

### 说明

至此整个流程全部拆解完毕，遗漏，或者看不懂的地方，请直接留言，以便完善SOP

### 补充：利用阿里千问大模型生成图片

> 这里主要是获取生成图片的APIKey和生成图片的接口信息

我这里是用的阿里百炼模型

快速访问：[大模型广场](https://bailian.console.aliyun.com/?tab=model#/model-market)

快速访问：获取阿里百炼大模型api_key

| ![](img/b1aaf2f4762522d86a3f1f3accad98ba.png) |
| --- |
| ![](img/dcf4f2afafd8808fea4e202b8cd29ba9.png) |
| ```

curl --location 'https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation' \ --header 'Content-Type: application/json' \ --header "Authorization: Bearer 你的API_key" \ --data '{     "model": "qwen-image",     "input": {         "messages": [             {                 "role": "user",                 "content": [                     {                         "text": "一副典雅庄重的对联悬挂于厅堂之中，房间是个安静古典的中式布置，桌子上放着一些青花瓷，对联上左书“义本生知人机同道善思新”，右书“通云赋智乾坤启数高志远”， 横批“智启通义”，字体飘逸，中间挂在一着一副中国风的画作，内容是岳阳楼。"                     }                 ]             }         ]     },     "parameters": {         "negative_prompt": "",         "prompt_extend": true,         "watermark": true,         "size": "1328*1328"     } }' ```

## 将正文转换为网页结构

程序会逐条识别当前文本属于列表项还是普通段落。列表项会自动套上带行距的<ul>容器，普通段落则加上段落间距与深灰色字体，最后统一关闭最外层div，输出可直接渲染的HTML代码。

else if (paragraph.trim().startsWith('- ')) {

    // 先检查是否已经在列表中，如果不在，添加 <ul> 标签

    if (!html.endsWith('<ul>') && !html.endsWith('<li>')) {

      html += `<ul style="margin-top: 8px; margin-bottom: 8px; padding-left: 24px;">`;

    }

    const listItem = paragraph.trim().substring(2);

    html += `<li style="margin-bottom: 6px;">${listItem}</li>`;

  } 

  // 处理普通段落

  else if (paragraph.trim() !== '') {

    html += `<p style="margin-top: 0; margin-bottom: 16px; color: #555;">${paragraph}</p >`;

  }

});

// 关闭 <ul> 标签（如果有打开的话）

if (html.endsWith('<ul>') || html.endsWith('<li>')) {

  html += `</ul>`;

}

// 关闭最外层的 div 标签

html += `</div>`;

// 输出生成的 HTML

return [{

  json: {

    htmlContent: html

  }

}];

## 读取图片地址并填充模板

获得AI产出的图片地址列表之后，读取预先准备好的HTML页面模板，先数出模板中有多少个“《图片》”预留标记。随后用真实图片链接逐个替换这些标记；若图片数量多于标记数量，多余部分会标注为“[图片缺失]”。最终返回已经处理好的完整HTML，同时给出使用的图片总数和剩余标记统计。

```

#### 节点十三：等待生成图片

为了避免请求量过大且频繁，这里添加等待节点

右边搜索框输入wait，添加即可

![](img/6ae85d524a7a44a371e444843f327a59.png)

设置等待间隔时间为5秒

![](img/fe02111bb48f64774be913a218fef23a.png)

#### 节点十四：合并图片数据

在主界面右边搜索并添加Aggregate节点，把前面生成的图片聚合成一条数据。

> 这里注意哈，因为全面有一个分割节点Split Out，所以为了保证最后只输出一条数据，这里必须聚合，否则后面的流程会执行多次，到时会生成多篇文章。

![](img/0217d939c8a211ccaf48f13e768ee01a.png)

#### 节点十五：把图片插入到HTML内容中

##### 添加Code节点

在这里把之前节点 js>html 生成的html内容传进来，把上一个节点的图片URL传进来，

> 把图片占位符 《图片》 替换成<img src= '{图片地址}'> 这样就实现了图文混排。

![](img/5edaa9076676e2dea78bb9a0bada8c00.png)

##### Code代码

```

image_urls =_('Aggregate').first().json.image 

print(f"获取到 {len(image_urls)} 个图片URL")

# 读取 HTML 模板

try:

    html_content = _('Code2 js>html1').first().json.get('htmlContent', '')

    print(f"原始 HTML 内容长度: {len(html_content)}")

    print(f"《图片》占位符数量: {html_content.count('《图片》')}")

except Exception as e:

    print(f"读取 HTML 模板失败: {str(e)}")

    html_content = ""

# 逐个替换《图片》占位符

current_content = html_content

replace_count = 0

for i, img_url in enumerate(image_urls):

    if '《图片》' in current_content:

        current_content = current_content.replace('《图片》', f'<img src="{img_url}">', 1)

        replace_count += 1

        print(f"已替换第 {replace_count} 个《图片》占位符")

    else:

        print(f"警告: 没有足够的《图片》占位符用于图片 {i+1}")

        break

# 替换剩余的占位符（如果有）

if '《图片》' in current_content:

    remaining_count = current_content.count('《图片》')

    current_content = current_content.replace('《图片》', '[图片缺失]')

    print(f"将 {remaining_count} 个剩余占位符替换为 [图片缺失]")

print(f"最终内容长度: {len(current_content)}")

print(f"总共替换了 {replace_count} 个图片")

# 返回处理后的内容

return [{

    "json": {

        "html_content": current_content,

        "total_images_used": replace_count,

        "original_placeholders": html_content.count('《图片》'),

        "remaining_placeholders": current_content.count('[图片缺失]')

    }

}]

## 对接问问大模型中转平台

除开阿里云方案，还能对接其它大模型API，下面以问问API中转为说明，同样可以调用Claude等模型。

注册地址：https://breakout.wenwen-ai.com/register?aff=eIjc

拿到令牌以后，到API平台导入对应的cURL信息就能开始使用。

完成账号申请后，前往后台添加公众账号。

![](img/897a61a52765bdfa9dedebf24528678c.png)

把API信息导入到HTTP Request中

把下面的内容复制并导入到你的HTTP Request节点中

![](img/2f004d2ad9878c8b953846d2e9eef81c.png)

![](img/90c379fb5132552c361dc6c9543de80c.png)

你的APIkey获取

![](img/fd0949128eb00e080df379a6f3be5a19.png)

接入问问API

你也可以用其他的API大模型，我这里是用中转站，可以接入Claude大模型

添加令牌：

从这里获取到Key

![](img/35607d76b4a6742eb8a7060cddab6f2e.png)

获取import cURL信息

进入https://breakoutapi.apifox.cn/343683300e0

![](img/26c9138065d89c2e42c177076e269a6b.png)

想快速导入cURL代码？直接复制下方这段完整代码，粘贴到HTTP Request节点中，然后点击“Import cURL”按钮即可完成。

```
curl --location --request POST &#x27;https://breakout.wenwen-ai.com/v1/chat/completions&#x27; \
--header &#x27;Authorization: Bearer {YOUR_API_KEY}&#x27; \
--header &#x27;Content-Type: application/json&#x27; \
--data-raw &#x27;{
    &quot;model&quot;: &quot;claude-opus-4-1-20250805&quot;,
    &quot;messages&quot;: [
        {
            &quot;role&quot;: &quot;system&quot;,
            &quot;content&quot;: &quot;这里填系统提示词.&quot;
        },
        {
            &quot;role&quot;: &quot;user&quot;,
            &quot;content&quot;: &quot;这里填用户提示词&quot;
        }
    ]
}&#x27;
```