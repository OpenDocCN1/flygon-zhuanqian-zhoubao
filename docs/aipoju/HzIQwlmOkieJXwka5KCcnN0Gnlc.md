# 手把手教你搭建商业级N8N公众号垂直小号工作流

> 来源：[https://svox0dxsvym.feishu.cn/docx/PPTpdv6smomUaPxNQBycioRWnCd](https://svox0dxsvym.feishu.cn/docx/PPTpdv6smomUaPxNQBycioRWnCd)

> 你好，我是龙哥，N8N教练，RPA教练和AI智能体教练,专注于使用N8N，RPA，AI智能体，AI编程等AI技术提效，在线下做过几十场AI提效技术实操培训。

>

> [N8N扫盲，老司机手把手带你入门N8N](https://svox0dxsvym.feishu.cn/wiki/JhLYwtsj2iCYQskHf15c6tuYnmh?from=from_copylink)写的一篇N8N入门贴带领了上万人学习了N8N

今天给大家呈现的是N8N公众号垂直小号工作流，处理了：知识库，图文混排，绕开白名单IP等核心痛点问题。

### 回顾

[手把手教你用N8N搭建公众号创作与发布到草稿箱工作流](https://svox0dxsvym.feishu.cn/wiki/ApmQweWaxi0G3bkOSCBcUXGnnhh?from=from_copylink)实我在两个月之前分享过公众号工作流： ，也在星球发过这样的帖子。

很多同学或多或少参照过这篇文章搭出了自己的公众号工作流，但大部分同学只是止步于炫技而无益于商业化。

我经过一段时间的打磨，做出了全新的公众号工作流，今天毫无保留的分享给大家。

##### 原来的公众号工作流

**旧版公众号工作流，**只是一个demo，估计没有人用它来发文章，止步于炫技。下面是原来的工作流，相当于Demo版的，各方面都很差

![](img/b87c3877f407c0eea1ce114148ee6092.png)

[N8N一键创作公众号文章.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FuNBbYohHobetHxENqzcosSAnyb)

但实际上这只是完成了一个Demo，作为商用还差了一大截，我做了一段优化，可以商用了，而我这篇文章解决了以下问题。

+   **首先就是白名单IP问题 **很多同学都是苦哈哈的自己配公众号节点的白名单，但因为IP经常会发生变化，所以这个公众号工作流，聊胜于无，稳定性更是无从谈起，而我利用第三方接口，绕开了白名单问题，保证了发布公众号的稳定性。

+   **图文混排 **目前市面上能搜到的N8N公众号工作流都是干巴巴的文字，文字里面没有插入图片，或者需要自己手动在文中插入图片，不够自动化，我实现了图文自动混排，自动插入图片。

+   **接入知识库，****可能很多同学都没想到过接入知识库，写出来的文字效果没**那么好，我对标行业大佬的公众号，采集了多篇十万加爆文，并学习模仿，建立知识库，做对标账号，效果显著。

**新版公众号工作流，**基本达到了商用级别了。

![](img/89bb478a6b68130bd561b0e916a1f006.png)

[成品——公众号知识库工作流.MOV](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Jzgnbes39o3s1Cxq94ucOhbDnCg)

### 工作流全貌

![](img/6ea2c7f4f6d2f54c6426324dfb313a38.png)

### 工作流拆解

> 接下来我一步步拆解这套工作流方便你也能跟着我的SOP来落地，首先说明你需要有一点点N8N基础

#### 节点一：When chat message received

在右边搜索框输入Chat Trigger，点击即可添加。

![](img/2929917eafd9a773e45224342c330276.png)

这里选择这个节点是因为我只有一个参数，这样做更方便，大家可以按自己的实际情况添加节点。

#### 节点二：数据缓冲

##### 添加节点Edit Fields

![](img/0eae23c6ca48d81f2048a269b030d9d6.png)

##### 节点配置说明

这里面有3个参数：

![](img/b8de83a9f14515757f5cda8829f1f5f5.png)

**工作流ID：**因为我需要调用Coze工作流，提取知识库内容，如果你暂时还不打算接入知识库，可以先忽略工作流ID。

**内容提示：**这里面就放一点爆款内容信息

**系统提示词：****一个爆款就是一个工作流，所以提示词我就写死**了，在提示词这里注意下，我在生成内容中埋了4个图片占位符号《图片》，方便我后续插入图片，实现图文混排效果。

##### 系统提示词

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

#### 节点三：知识库调用

> 说明：知识库接入不是必须的，如果你嫌麻烦或不熟可以暂时不接入知识库，毕竟知识库接入也需要花很大段内容来讲解。

> 因为本文重点是讲N8N搭建公众号工作流的思路，所以暂时不写，如果有需要，我会另写一篇文章。

为什么会考虑使用Coze知识库接入呢？

一方面我只是提取一些爆文素材，安全性要求没那么高，

另一方面我后续添加知识库内容，只需要在Coze里添加，分开管理非常方便。

本逻辑的核心就是直接在API中调用Coze 工作流以便来访问知识库的一些内容，这里不赘述。

##### 添加一个HTTP Request节点

在主界面右边搜索框输入：HTTP Request

![](img/439a4d94c4c4e677bde2e54d2dcf51d0.png)

##### 导入工作流API数据

###### 准备api数据

首先打开网页：https://www.coze.cn/open/playground/workflow_run

+   填入Token

+   填入工作流ID

+   填入这个工作流需要的参数

+   运行成功后，复制cURL里面的内容

![](img/efe7247e0aaa45b8e0e3dbc5fb5c67a5.png)

复制上面cURL内容后，然后点击import cURL 按钮导入到如下图

![](img/ae0ec8f7d74f468ae3ddb9c2bba2cc6f.png)

```
{
  &quot;workflow_id&quot;: {{ $json[&quot;工作流ID&quot;].toJsonString() }},
  &quot;parameters&quot;: {
    &quot;input&quot;: {{ $json[&quot;内容提示&quot;].toJsonString() }}
  }
} 
```

#### 节点四：Code in JavaScript

##### 添加Code节点

添加这个节点是为了提取上一个节点返回的answer内容，即Coze工作流中调用知识库返回的内容，这里面返回的内容我也在Coze中用大模型整理过。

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

#### 节点五：大模型中转站

大模型我这里使用的是问问API中转站，中转站有很多，大家按自己的需求来就好了。

怎么接入移步到

[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-ItTZdsCqpouAD3x2n42cZFdLnsc)

##### 添加HTTP Request节点

![](img/bf48fcf43186b3f9da54c356778f7558.png)

![](img/f79b620d24e9051dd742e5f8e5b3b73f.png)

#### 节点六：拆分数据

需要把上一个节点产生的数据中三个独立字段，拆分为：newTitle，newContent,new_img_prompt

##### 添加Code节点，这里选择Python语言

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

#### 节点七：Code2 js> html

##### 把Markdown格式内容转换成HTML格式

添加一个Code节点，语言选择JavaScripit

![](img/01532a0aac3c2f63d339fa0c2b7698cf.png)

##### 代码

```
// 获取输入的文章内容（假设输入数据中文章内容的字段为 content）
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
  else if (paragraph.trim().startsWith(&#x27;- &#x27;)) {
    // 先检查是否已经在列表中，如果不在，添加&lt;ul&gt;标签
    if (!html.endsWith(&#x27;&lt;ul&gt;&#x27;) &amp;&amp; !html.endsWith(&#x27;&lt;li&gt;&#x27;)) {
      html += `&lt;ul style=&quot;margin-top: 8px; margin-bottom: 8px; padding-left: 24px;&quot;&gt;`;
    }
    const listItem = paragraph.trim().substring(2);
    html += `&lt;li style=&quot;margin-bottom: 6px;&quot;&gt;${listItem}&lt;/li&gt;`;
  } 
  // 处理普通段落
  else if (paragraph.trim() !== &#x27;&#x27;) {
    html += `&lt;p style=&quot;margin-top: 0; margin-bottom: 16px; color: #555;&quot;&gt;${paragraph}&lt;/p &gt;`;
  }
});

// 关闭&lt;ul&gt;标签（如果有打开的话）
if (html.endsWith(&#x27;&lt;ul&gt;&#x27;) || html.endsWith(&#x27;&lt;li&gt;&#x27;)) {
  html += `&lt;/ul&gt;`;
}

// 关闭最外层的div标签
html += `&lt;/div&gt;`;

// 输出生成的HTML
return [{
  json: {
    htmlContent: html
  }
}];
```

#### 节点八：生成封面

##### 添加节点：右边节点搜索框，输入HTTP Request

如何生成封面图片，详情移步：[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-C8fFdVot9oPo6Qx07pdcOicQn3b)

![](img/48f019fab218f9480ca16bd1a276abe0.png)

##### 提示词

根据新生成的标题作为生成图片的提示词

```
{
  &quot;model&quot;: &quot;qwen-image&quot;,
  &quot;input&quot;: {
    &quot;messages&quot;: [
      {
        &quot;role&quot;: &quot;user&quot;,
        &quot;content&quot;: [
          {
            &quot;text&quot;:{{ $(&#x27;拆分数据&#x27;).item.json.new_title.toJsonString() }}
          }
        ]
      }
    ]
  },
  &quot;parameters&quot;: {
    &quot;negative_prompt&quot;: &quot;&quot;,
    &quot;prompt_extend&quot;: true,
    &quot;watermark&quot;: false,
    &quot;size&quot;: &quot;1664*928&quot;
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
  &quot;model&quot;: &quot;qwen-image-plus&quot;,
  &quot;input&quot;: {
    &quot;messages&quot;: [
      {
        &quot;role&quot;: &quot;user&quot;,
        &quot;content&quot;: [
          {
            &quot;text&quot;: {{ $json.new_img_prompt.toJsonString() }}
          }
        ]
      }
    ]
  },
  &quot;parameters&quot;: {
    &quot;negative_prompt&quot;: &quot;&quot;,
    &quot;prompt_extend&quot;: true,
    &quot;watermark&quot;: false,
    &quot;size&quot;: &quot;1664*928&quot;
  }
}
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
# 获取图片URL列表
image_urls =_(&#x27;Aggregate&#x27;).first().json.image 

print(f&quot;获取到 {len(image_urls)} 个图片URL&quot;)

# 读取HTML模板
try:
    html_content = _(&#x27;Code2 js&gt;html1&#x27;).first().json.get(&#x27;htmlContent&#x27;, &#x27;&#x27;)
    print(f&quot;原始HTML内容长度: {len(html_content)}&quot;)
    print(f&quot;《图片》占位符数量: {html_content.count(&#x27;《图片》&#x27;)}&quot;)
except Exception as e:
    print(f&quot;读取HTML模板失败: {str(e)}&quot;)
    html_content = &quot;&quot;

# 逐个替换《图片》占位符
current_content = html_content
replace_count = 0

for i, img_url in enumerate(image_urls):
    if &#x27;《图片》&#x27; in current_content:
        current_content = current_content.replace(&#x27;《图片》&#x27;, f&#x27;&lt;img src=&quot;{img_url}&quot;&gt;&#x27;, 1)
        replace_count += 1
        print(f&quot;已替换第 {replace_count} 个《图片》占位符&quot;)
    else:
        print(f&quot;警告: 没有足够的《图片》占位符用于图片 {i+1}&quot;)
        break

# 替换剩余的占位符（如果有）
if &#x27;《图片》&#x27; in current_content:
    remaining_count = current_content.count(&#x27;《图片》&#x27;)
    current_content = current_content.replace(&#x27;《图片》&#x27;, &#x27;[图片缺失]&#x27;)
    print(f&quot;将 {remaining_count} 个剩余占位符替换为 [图片缺失]&quot;)

print(f&quot;最终内容长度: {len(current_content)}&quot;)
print(f&quot;总共替换了 {replace_count} 个图片&quot;)

# 返回处理后的内容
return [{
    &quot;json&quot;: {
        &quot;html_content&quot;: current_content,
        &quot;total_images_used&quot;: replace_count,
        &quot;original_placeholders&quot;: html_content.count(&#x27;《图片》&#x27;),
        &quot;remaining_placeholders&quot;: current_content.count(&#x27;[图片缺失]&#x27;)
    }
}]
```

#### 节点十六：发布内容到公众号草稿箱

> 在做这步之前，请先移步：[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-UDxtdfzDxoHOCmxTsNMcNVL0n2c) 准备好你的公众号第三方平台信息

##### 添加HTTP Request节点，并用cURL 导入你的信息

```
curl -X POST https://wx.limyai.com/api/openapi/wechat-publish \
  -H &quot;X-API-Key: your-api-key&quot; \
  -H &quot;Content-Type: application/json&quot; \
  -d &#x27;{
    &quot;wechatAppid&quot;: &quot;wx1234567890&quot;,
    &quot;title&quot;: &quot;测试文章&quot;,
    &quot;content&quot;: &quot;# 标题\n\n这是文章内容...&quot;,
    &quot;summary&quot;: &quot;这是文章摘要&quot;,
    &quot;contentFormat&quot;: &quot;markdown&quot;
  }&#x27;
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
| ``` curl --location &amp;#x27;https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation&amp;#x27; \ --header &amp;#x27;Content-Type: application/json&amp;#x27; \ --header &amp;quot;Authorization: Bearer 你的API_key&amp;quot; \ --data &amp;#x27;{     &amp;quot;model&amp;quot;: &amp;quot;qwen-image&amp;quot;,     &amp;quot;input&amp;quot;: {         &amp;quot;messages&amp;quot;: [             {                 &amp;quot;role&amp;quot;: &amp;quot;user&amp;quot;,                 &amp;quot;content&amp;quot;: [                     {                         &amp;quot;text&amp;quot;: &amp;quot;一副典雅庄重的对联悬挂于厅堂之中，房间是个安静古典的中式布置，桌子上放着一些青花瓷，对联上左书“义本生知人机同道善思新”，右书“通云赋智乾坤启数高志远”， 横批“智启通义”，字体飘逸，中间挂在一着一副中国风的画作，内容是岳阳楼。&amp;quot;                     }                 ]             }         ]     },     &amp;quot;parameters&amp;quot;: {         &amp;quot;negative_prompt&amp;quot;: &amp;quot;&amp;quot;,         &amp;quot;prompt_extend&amp;quot;: true,         &amp;quot;watermark&amp;quot;: true,         &amp;quot;size&amp;quot;: &amp;quot;1328*1328&amp;quot;     } }&amp;#x27; ``` |

### 补充：微信公众号第三方平台API，绕开白名单IP问题

我们用最原始调用公众号平台API，接入APPID和APP Secret时候，总是因为IP白名单问题而失败，所以这里我绕开了白名单IP，就很稳了，再也不用担心IP问题。

申请注册账号：https://wx.limyai.com/login

##### 注册成功后，然后添加公众工号

![](img/897a61a52765bdfa9dedebf24528678c.png)

##### 把API信息导入到HTTP Request中

把下面的内容复制并导入到你的HTTP Request节点中

![](img/2f004d2ad9878c8b953846d2e9eef81c.png)

![](img/90c379fb5132552c361dc6c9543de80c.png)

##### 你的APIkey获取

![](img/fd0949128eb00e080df379a6f3be5a19.png)

### 接入问问API

你也可以用其他的API大模型，我这里是用中转站，可以接入Claude大模型

注册登录 [问问API平台](https://breakout.wenwen-ai.com/register?aff=eIjc)

##### 添加令牌：

从这里获取到Key

![](img/35607d76b4a6742eb8a7060cddab6f2e.png)

##### 获取import cURL信息

进入[API平台  ](https://breakoutapi.apifox.cn/343683300e0)

![](img/26c9138065d89c2e42c177076e269a6b.png)

完整cURL代码，把下面代码导入到HTTP Request节点中 点击按钮Import cURL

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