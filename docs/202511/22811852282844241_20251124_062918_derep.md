# ﻿# 用 N8N 跑通👸号垂直号自动发文，附商业级完整 SOP

各位朋友，大家好。怎么才能让👸号文章实现真正的“无人值班”发布？今天我要拆解的一套基于 N8N 的👸号垂直号商业自动化工作流，就能做到：从选题提示输入开始，经过知识库调用、大模型写作、封面与配图生成，再到图文自动混排和一键发布，全程不需要人工干预。

我是 XXX，长期深耕 N8N、RPA、AI 智能体和 AI 编程等提效技术，线下已主讲几十场 AI 实操培训。三个月前的 N8N 入门文章曾帮助上万名学员起步。此次我耗时半个月，把这套可以直接商用的工作流 SOP 完整公开，全文约一万字，建议完整阅读。

自动化链路概览：

填写选题提示 → 调用知识库 → 生成写作指令 → 调用 Claude 大模型创作爆款文章 → 生成文章封面 → 批量生成正文插图 → 自动把图片插入正文 → 一键发布至👸号。

整条流程丝滑稳定，全程无需手动操作。

废话不多说，直接进入 SOP 实操，跟着步骤即可落地。如果对你有帮助，欢迎点赞、转发和在看，你的鼓励是我更新的动力。

N8N 深度技术长文：

---

### 飞书文档正文

【飞书文档正文】

# 用 N8N 跑通👸号垂直号自动发文，附商业级完整 SOP

我是 XXX，N8N 实操导师，同时兼任 RPA 教练与 AI 智能体教练，专注利用 N8N、RPA、AI 智能体、AI 编程等技术提升效率，线下开展过几十场 AI 提效实操培训。

此前我发布过一篇 N8N 入门指南，带领上万人学习了 N8N：《N8N 扫盲，老司机手把手带你入门 N8N》。

今天要分享的是 N8N 👸号垂直号工作流，重点解决了知识库接入、图文混排、绕开👸号白名单 IP 等核心痛点。

简单回顾，两个月前我曾发布过首个版本的👸号工作流：《手把手用 N8N 搭建👸号创作并发布至草稿箱的工作流》，也在知识星球发布过相关帖子。

部分学员参照那篇教程搭建了自己的👸号流程，但大多只停留在“炫技”层面，没能真正产生商业价值。

经过一段时间打磨，我推出了全新版本的👸号工作流，今天完整分享给大家。

旧版👸号工作流仅是一个演示 Demo，基本没人用于正式发布，各方面都还有很大改进空间。下面附上旧版演示：

N8N 一键创作👸号文章.mov

但那只是完成了 Demo，离商用还有很大差距。我做了一轮优化，现在已经可以商用，本文解决了以下问题。

第一，白名单 IP 难题。许多同学都在为👸号节点配置 IP 白名单而苦恼，但 IP 经常变动，导致工作流稳定性难以保证。我借助第三方接口，绕过了白名单限制，确保👸号发布稳定可靠。

第二，图文混排功能。目前市面上能找到的 N8N 👸号工作流大多是纯文字，正文中没有图片，或者需要手动插入图片，自动化程度不够。我实现了图文自动混排，图片会自动插入对应位置。

第三，知识库接入。很多同学可能没想过可以接入知识库，写出来的文章缺乏爆款质感。我对标行业顶尖👸号，采集了多篇十万加爆文并进行模仿学习，建立了专属知识库，对标账号效果明显。

新版👸号工作流，基本达到了商用级别。

成品展示——👸号知识库工作流.MOV

工作流全貌

image.png

工作流拆解

接下来我将逐步拆解这套工作流，方便你跟着 SOP 落地。首先，你需要具备一点 N8N 基础。

节点一：消息触发器

在右侧搜索框输入“Chat Trigger”，点击添加即可。

之所以选择这个节点，是因为我只需要一个输入参数，这样配置更简洁。当然，你可以根据实际情况自行增减节点。

image.png

节点二：数据暂存

添加“Edit Fields”节点。

image.png

该节点包含以下三个字段：

image.png

- 工作流 ID：因为我需要调用 Coze 工作流来提取知识库内容。如果你暂时不打算接入知识库，可以先忽略此项。
- 内容提示：这里放入一些爆款内容相关信息。
- 系统提示词：一篇爆款文章就是一个完整的工作流，因此提示词我直接固定下来。在提示词中，我预埋了四个图片占位符号《图片》，方便后续插入图片，实现图文混排效果。

系统提示词

爆款文章写作提示词模板

1. 开头设计

短标题句（1-3 个字或一句话），直接点明主题。

固定开场白：“hi,我是XXX”（建立个人品牌标识）。

开门见山：第一段直接抛出核心观点，或引发读者思考的问题。

2. 写作风格

语言特点：
口语化表达，像聊天一样写作。
短句为主，节奏明快，易读性强。
适度使用“你看”“你想想”“说白了”“其实”等口语词。
偶尔加入网络用语和俏皮话（如“纯纯傻缺”“爽歪歪”）。

思维方式：
直击人性：不回避利益、金钱、人性弱点。
反常识思考：挑战主流观点，提供新视角。
破除幻想：揭示残酷真相，祛魅化处理。
强调行动：反对空谈，强调实践和执行。

论证结构：
大量使用对比论证（强者 vs 弱者、过去 vs 现在）。
举具体例子（历史人物、身边案例、自身经历）。
设置假设场景：“你让他……他会……”
层层递进，环环相扣。

3. 核心价值观

必须贯穿的主题：
金钱认知：不谈钱羞耻，正视金钱价值。
价值交换：一切关系基于价值。
自我提升：向内求，自我负责。
行动主义：知行合一，立即执行。
破除幻想：认清现实，接受真相。

4. 文章框架

【标题】（痛点+解决方案/反常识观点）

【开篇】
- hi,我是XXX
- 用一个场景/问题/现象引入
- 抛出核心观点

【正文】（分 2-4 个小标题）
- 小标题 1：拆解问题本质
- 小标题 2：揭示底层逻辑
- 小标题 3：提供行动建议
- 小标题 4：强化核心观点

【收尾】
- 金句总结

5. 金句技巧

对仗工整：“心如帝王，则行有尊严；思如帝王，则决断有力”
一针见血：“不是你就不了业，而是没你喜欢的业”
颠覆认知：“价值越闭环，关系越长久”
制造反差：“学历只能证明你不是笨蛋，但证明不了你有能力”

6. 写作禁忌

❌ 避免鸡汤式安慰
❌ 不要过度使用排比和修辞
❌ 不讲大道理和宏观叙事
❌ 避免模棱两可的表达
❌ 不要过分政治正确

7. 必须包含的要素

✅ 真实性：融入个人经历和观察
✅ 共鸣感：击中读者痛点
✅ 颠覆性：提供新视角
✅ 实用性：给出可行动建议
✅ 人设感：保持“猫”的角色一致性

8. 创作心法

核心原则：
站在读者焦虑的对立面。
用“祛魅”的方式讲真话。
强调个人主动性和责任。
提供具体可执行的路径。
保持清醒、理性、务实的基调。

【图片提示词要求】
- 每段 1 个提示词，描述该段核心场景。
- 英文描述，适配 Midjourney/DALL-E。
- 50-80 词，包含：主体、环境、光线、氛围、构图角度。
- 风格统一，偏写实摄影风或插画风。
- 示例：「A tired office worker sitting by the window at night, warm desk lamp light, laptop screen glowing, coffee cup beside, cityscape outside, cinematic photography style, soft focus background」

【输出格式 - 严格执行】
纯 JSON 格式，不要 markdown 包裹：
{ "new_title": "标题文本", "new_content": "### 小标题1\n\n《图片》\n\n段落 1 正文...\n\n### 小标题 2\n\n《图片》\n\n段落 2 正文...\n\n### 小标题 3\n\n《图片》\n\n段落 3 正文...\n\n### 小标题 4\n\n《图片》\n\n段落 4 正文...", "new_img_prompt": [ "prompt 1", "prompt 2", "prompt 3", "prompt 4" ] }

注意事项：
1. 必须是可解析的 JSON
2. new_content 中换行用 \n
3. 引号内容注意转义
4. 不要添加任何 markdown 代码块标记

【最后提醒】
写作时想象你是在🛰️上给朋友发一条很长的消息，边想边打字，有些话想到哪说到哪，不是在完成一篇命题作文。真实的人写东西会：
- 句子长度不规律
- 偶尔跑题
- 有些想法没说完就跳到下一个
- 会自己否定自己（「也不是说……」「当然也不一定……」）
- 会有语气停顿和情绪波动

现在请开始创作。

节点三：接入知识库模块

说明：知识库接入不是必须的。如果你嫌麻烦或不熟悉，可以暂时不接入，因为知识库配置需要较多篇幅讲解，而本文重点是 N8N 搭建👸号工作流的思路，所以暂不展开。如有需求，我会另文详细说明。

为何考虑使用 Coze 知识库接入？

一方面，我只是提取一些爆文素材，对安全性要求不高；
另一方面，后续在 Coze 里添加知识库内容，分开管理非常方便。

本逻辑的核心就是直接在 API 中调用 Coze 工作流，以便访问知识库的一些内容，这里不再赘述。

添加一个 HTTP Request 节点。

在主界面右侧搜索框输入：HTTP Request

image.png

导入工作流 API 数据

准备 api 数据

首先打开网页：https://www.coze.cn/open/playground/workflow_run

填入 Token、工作流 ID、以及工作流所需的参数。

运行成功后，复制 cURL 里面的内容。

image.png

复制上面 cURL 内容后，点击 import cURL 按钮，导入到如下图所示位置。

image.png

{
  "workflow_id": {{ $json["工作流 ID"].toJsonString() }},
  "parameters": {
    "input": {{ $json["内容提示"].toJsonString() }}
  }
}

节点四：添加 JavaScript 处理节点

添加 Code 节点。

添加这个节点是为了提取上一个节点返回的 answer 内容，即 Coze 工作流中调用知识库返回的内容，这些内容我也在 Coze 中用大模型整理过。

image.png

代码内容

```javascript
// Loop over input items and extract the answer field from data
for (const item of $input.all()) {
    // Parse the data string to JSON and get the answer field
    const dataObj = JSON.parse(item.json.data);
    item.json.answer = dataObj.answer;
}
return $input.all();
```

节点五：接入大模型中转接口

我使用的是问问 API 中转站，市面上中转站有很多，大家按自己的需求选择即可。

关于如何接入，请参考：手把手教你搭建商业级 N8N 👸号垂直小号工作流

添加 HTTP Request 节点。

image.png

image.png

节点六：拆分模型返回数据

需要把上一个节点产生的数据拆分为三个独立字段：newTitle、newContent、new_img_prompt。

添加 Code 节点，这里选择 Python 语言。

image.png

代码

```python
import json
import re

# Extract the three required fields and add them to the JSON of the item
data = json.loads(_input.item.json['data'])
content = data["choices"][0]["message"]["content"]

# Extract JSON from code block using regex
match = re.search(r'\{.*\}', content, re.DOTALL)
if match:
    result = json.loads(match.group())
    _input.item.json['newTitle'] = result.get('new_title', '')
    _input.item.json['newContent'] = result.get('new_content', '')
    _input.item.json['new_img_prompt'] = result.get('new_img_prompt', [])

return [_input.item]
```

# N8N 👸号零人工发布流程全拆解

想要实现👸号内容从诞生到推送的全流程无需人工干预？基于 N8N 搭建的这套自动化方案，可以把正文排版、AI 配图制作、草稿箱发布全部连起来。接下来，我会把第七环节到第十六环节的核心操作，以及图片接口和公众平台对接的关键细节，逐一拆解给大家。

首先对传入内容做 JSON 解析，提取出 new_title、new_content、new_img_prompt 三个字段。

```python
json_match = re.search(r'```json\n(.*?)\n```', content, re.DOTALL)
if json_match:
    json_str = json_match.group(1)
    content_data = json.loads(json_str)
else:
    content_data = json.loads(content)

_input.item.json.new_title = content_data["new_title"]
_input.item.json.new_content = content_data["new_content"]
_input.item.json.new_img_prompt = content_data["new_img_prompt"]

return _input.item
```

## 节点七：Markdown 正文转 HTML 页面

在画布里加入一个 Code 节点，选择 JavaScript 运行环境，把 Markdown 格式的正文转换成可以直接发布的 HTML 页面。

```javascript
// 获取输入的文章内容（假设输入数据中文章内容的字段为 content）
const content = $input.first().json.new_content

// 定义 HTML 结构的开头部分，设置整体的样式，如字体、行高、内边距等
let html = `
<div style="font-family: 'Microsoft YaHei', sans-serif; line-height: 1.8; padding: 0 16px; margin: 0 auto; max-width: 800px;">
`;

// 对文章内容进行分段处理，这里假设文章内容中是通过换行来分隔段落的
const paragraphs = content.split('\n');

paragraphs.forEach(paragraph => {

    // 处理加粗语法：将 ****内容**** 替换为 <strong>内容</strong>
  let processedParagraph = paragraph;
  if (processedParagraph.includes('****')) {
    processedParagraph = processedParagraph.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
  }
  
  // 处理小标题（以##开头的行）
  else if (paragraph.startsWith('###')) {
    const title = paragraph.substring(3);
    html += `<h3 style="margin-top: 24px; margin-bottom: 16px; font-size: 20px; color: #800000; padding-left: 0px; font-weight: bold;">${title}</h3>`;
  } 
  // 处理分割线（内容为---的行）
  else if (paragraph.trim() === '---') {
    html += `<hr style="border: none; border-top: 1px solid #eee; margin: 24px 0;">`;
  } 
  // 处理列表项（以-开头的行）
  else if (paragraph.trim().startsWith('- ')) {
    // 先检查是否已经在列表中，如果不在，添加<ul>标签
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

// 关闭<ul>标签（如果有打开的话）
if (html.endsWith('<ul>') || html.endsWith('<li>')) {
  html += `</ul>`;
}

// 关闭最外层的div标签
html += `</div>`;

// 输出生成的HTML
return [{
  json: {
    htmlContent: html
  }
}];
```

脚本的核心思路是：先按换行符把正文拆成多个段落，再分别识别加粗、三级标题、分割线、列表和普通文本，给每种元素加上内联样式，最后把内容装进居中的容器里，输出 htmlContent 字段。

## 节点八：封面图自动生成

第八环节的作用是根据文章标题自动生成封面图。添加 HTTP Request 节点，调用图片生成接口。具体操作可以参考《手把手教你搭建商业级 N8N 👸号垂直小号工作流》。

接口请求体如下：

```json
{
  "model": "qwen-image",
  "input": {
    "messages": [
      {
        "role": "user",
        "content": [
          {
            "text":{{ $('拆分数据').item.json.new_title.toJsonString() }}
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

## 节点九：提取绘图提示词字段

第九步使用 Edit Fields 节点，把拆分节点输出的图片提示词数组提取出来，为后面循环出图做准备。

## 节点十：将提示词数组拆成独立项

插入 Split Out 节点，把提示词数组拆成一条条独立数据。只有这样，后面才能通过 API 循环调用，为每条提示词单独生成一张图片。

## 节点十一：使用循环节点批量出图

搜索并添加 Loop 节点，让前面拆分出来的每一条提示词都进入图片生成环节。

## 节点十二：调用接口逐条生成正文配图

再添加一个 HTTP Request 节点，调用图像生成接口，每次循环时传入当前的图片提示词。

请求结构如下：

```json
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
```

## 节点十三：加入等待节点控制频率

为了避免请求过于频繁触发限流，加入 Wait 节点，等待时间设为 5 秒。

## 节点十四：聚合生成的图片数据

在主画布右侧搜索并添加 Aggregate 节点，把循环中产生的多张图片聚合成一条数据。因为之前用过 Split Out 节点，如果不聚合，后续流程会多次执行，导致生成重复文章。

## 节点十五：将图片地址填入 HTML 模板

添加 Code 节点，把节点七生成的 HTML 和上一步汇总的图片 URL 传进来。代码会把 HTML 里的占位符《图片》依次替换成 <img src="{图片地址}">，实现图文混排。

```python
# 获取图片URL列表
image_urls =_('Aggregate').first().json.image 

print(f"获取到 {len(image_urls)} 个图片URL")

# 读取HTML模板
try:
    html_content = _('Code2 js>html1').first().json.get('htmlContent', '')
    print(f"原始HTML内容长度: {len(html_content)}")
    print(f"《图片》占位符数量: {html_content.count('《图片》')}")
except Exception as e:
    print(f"读取HTML模板失败: {str(e)}")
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
```

## 节点十六：把文章发布到👸号草稿箱

在执行这一步之前，先配置好👸号第三方平台信息。接着添加 HTTP Request 节点，通过 cURL 导入相关参数。

```bash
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
```

这就是整套 N8N 👸号自动发布流程的完整拆解。如果有遗漏或者不明白的地方，欢迎留言，我会持续完善这份 SOP。

## 补充：通过阿里百炼调用千问模型出图

这里主要是获取生成图片的 API Key 和接口信息。我使用的是阿里百炼模型。

- 快速访问：大模型广场
- 快速访问：获取阿里百炼 API Key

调用示例：

```bash
curl --location 'https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation' \
--header 'Content-Type: application/json' \
--header "Authorization: Bearer 你的API_key" \
--data '{
    "model": "qwen-image",
    "input": {
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "text": "一副典雅庄重的对联悬挂于厅堂之中，房间是个安静古典的中式布置，桌子上放着一些青花瓷，对联上左书“义本生知人机同道善思新”，右书“通云赋智乾坤启数高志远”， 横批“智启通义”，字体飘逸，中间挂在一着一副中国风的画作，内容是岳阳楼。"
                    }
                ]
            }
        ]
    },
    "parameters": {
        "negative_prompt": "",
        "prompt_extend": true,
        "watermark": true,
        "size": "1328*1328"
    }
}'
```

## 补充：使用第三方平台绕过👸号 IP 白名单限制

直接对接公众平台时，接入 APPID 和 APP Secret 经常因为 IP 白名单问题失败，这里使用第三方中转，绕开白名单限制，使用更稳定。

申请注册账号：https://wx.limyai.com/login

注册成功后，添加👸号，把 API 信息导入 HTTP Request 节点。

你也可以用问问 API 平台作为中转，接入 Claude 等其他大模型。操作如下：

1. 注册登录问问 API 平台
2. 添加令牌并获取 Key
3. 导入对应的 cURL 信息到 HTTP Request 节点

完整 cURL 示例：

```bash
curl --location --request POST 'https://breakout.wenwen-ai.com/v1/chat/completions' \
--header 'Authorization: Bearer {YOUR_API_KEY}' \
--header 'Content-Type: application/json' \
--data-raw '{
    "model": "claude-opus-4-1-20250805",
    "messages": [
        {
            "role": "system",
            "content": "这里填系统提示词."
        },
        {
            "role": "user",
            "content": "这里填用户提示词"
        }
    ]
}'
```