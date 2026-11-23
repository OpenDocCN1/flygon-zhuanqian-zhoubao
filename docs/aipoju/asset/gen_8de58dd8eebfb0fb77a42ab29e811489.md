# N8N + 飞书：AI 自动写稿配图全流程

循环节点执行完毕后，点击“+”号，新增一个 Code 节点。关键连线：从“Loop Over Items”底部的 done 输出端，拉一条线到这个新节点。

节点设置如下：

Language：JavaScript

Code：粘贴下面这段（已优化）代码：

```javascript
// 1. 把每个 item 里 webpages[].content 全部收集起来
const items = $input.all();

const contents = items.flatMap(it => {
  const pages = it.json?.webpages ?? [];
  return pages
    .map(p => p?.content || p?.summary || "")
    .filter(Boolean);
});

// 2. 清洗：剔除 URL 与 Markdown 链接
const cleanContents = contents.map(c => {
  return c
    // 去掉 Markdown 链接 [文字](http://xxx)
    .replace(/\[.*?\]\(https?:\/\/.*?\)/g, "")
    // 去掉裸露的 http/https 链接
    .replace(/https?:\/\/\S+/g, "")
    // 去掉多余空格
    .trim();
});

// 3. 用换行符把所有片段拼成一篇长文本
const combined = cleanContents.join("\n\n");

// 4. 从“人工选中文章”节点取 token 和 ID
const src = $('Edit Fields').first().json;
const 表格token = src['飞书表格Token'];
const 表格ID = src['飞书表格ID'];

// 5. !! 【BUG 修正点】!!
//    字段名为 '选中文章ID'
const 记录ID = src['选中文章ID'];

// 6. 返回所需全部数据
return [{
  json: {
    表格token,
    表格ID,
    记录ID,
    合并内容: combined
  }
}];
```

执行该步骤。预期 OUTPUT 为 1 条数据，包含 表格token、记录ID 和 合并内容。

## 步骤 7：Feishu Lite 节点 - 素材存回表格

作用：把上一步“打包”好的合并内容，更新到飞书表格中选中的那一行。

在 Code_Packager 节点之后追加 Feishu Lite 节点。

节点参数配置：

Credentials（凭证）：你的飞书机器人  
Operation：更新记录  
多维表格 Token：fx 表达式 {{ $json.表格token }}  
多维表格 ID：fx 表达式 {{ $json.表格ID }}  
记录 ID (Record ID)：fx 表达式 {{ $json.记录ID }}

请求体 JSON (Body)：

务必切换到 Expression 模式。

```json
{
  "fields":{
    "素材":{{ $json['合并内容'].toJsonString() }}
  }
}
```

🔍 关键知识点（踩坑实录）

为什么要用 .toJsonString()？因为抓取到的“素材”内容（$json.合并内容）里，很大概率包含双引号等特殊字符。

如果直接在 fx 模式下写 { "fields": { "素材": $json.合并内容 } }，飞书 API 可能会因 JSON 格式不正确而拒绝请求。

最稳妥的做法是：Expression 模式 + {{ ... .toJsonString() }}，确保 N8N 在发送前把长字符串安全转义。

---

## 工作流（四）：AI 文章写作

本章目标：让 N8N 自动读取飞书表格同一行里的全部材料（原文、AI 分析、新素材），把它们合并成一个超级 Prompt 交给 AI，生成一篇带 HTML 排版的新文章、新标题，以及配图提示词，最后再写回飞书。

### 步骤 1：Set 节点 - 配置中心

作用：预先配置本项目需要的所有 Key 和 ID。

在 Set 节点中，Fields to Set 添加以下 4 个字符串字段：

- Name: 阿里AIKey，Value: [粘贴你的阿里百炼 AccessKey Secret]
- Name: 飞书表格Token，Value: [粘贴你的表格 Token]
- Name: 飞书表格ID，Value: [粘贴你的表格 ID]
- Name: 选中文章ID，Value: [粘贴你一直在用的那个 rec... ID]

运行一次。

### 步骤 2：Feishu Lite 节点 - 读取所有材料

作用：把选中那一行的全部数据（原文、AI 分析、新素材等）一次性读取出来。

配置节点参数：

Credentials：我的飞书机器人  
Operation: 查询记录-通过记录 ID  
多维表格 Token：fx 表达式 {{ $json['飞书表格Token'] }}  
多维表格 ID：fx 表达式 {{ $json['飞书表格ID'] }}  
记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

运行。OUTPUT 应该显示 1 条数据。

### 步骤 3：Code 节点 - 组装超级 Prompt

作用：把所有材料（原文、素材、AI 分析）提取出来，合并成一个巨大的字符串，作为 Prompt 发送给 AI。

在 Feishu Lite 节点之后添加 Code 节点。

配置节点参数：

Language: JavaScript

Code：粘贴以下代码：

```javascript
let a = "爆款理由：" + $input.first().json.data.records[0].fields["AI爆款理由"][0].text + "|"
let b = "文章目标：" + $input.first().json.data.records[0].fields["文章目标"][0].text + "|"
let c = "参考文章：" + $input.first().json.data.records[0].fields["正文"][0].text + "|"
let d = "用户画像：" + $input.first().json.data.records[0].fields["用户画像"][0].text + "|"
let e = "素材：" + $input.first().json.data.records[0].fields["素材"][0].text + "|"

return [{
  data: a + b + c + d + e
}]
```

运行。OUTPUT 应为 1 条数据，data 字段里是合并后的长字符串。

### 步骤 4：HTTP 节点 - 调用 AI 进行写作

作用：把上一步合并好的 Prompt “喂”给 AI。

在 Code 节点之后添加 HTTP Request 节点。

配置节点参数：

Method: POST  
URL: https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions  

Headers：  
Authorization: (表达式) Bearer {{ $('Set').item.json['阿里AIKey'] }}  
Content-Type: application/json  

Body (JSON，fx / Expression 模式)：  
粘贴以下代码：

```json
{
  "model": "qwen-plus",
  "messages": [
    {
      "role": "system",
      "content": "You are a helpful assistant. When given a JSON array of article items, parse the array and evaluate each item for viral potential. Follow the user's output schema exactly and do not produce any extra commentary—only return valid JSON."
    },
    {
      "role": "user",
      "content": "你是一名资深新媒体写作专家，擅长公众号爆款文章的拆解与创作。我将提供以下信息：1. 同行文章（作为参考，分析其结构和亮点，但不能抄袭）。2. 爆款理由（同行文章为什么能火的核心要素）。3. 用户画像（目标读者是谁，他们的兴趣、痛点、需求）。4. 文章目标（比如：引发共鸣、提供干货、塑造权威、带动转化）。5. 关键词（文章必须包含的核心词）。6. 素材（文章可用的数据、案例、故事、观点）。你的任务：1. 根据以上信息写一篇【公众号原创文章】，必须原创，不能照搬同行文章。2. 借鉴同行文章的爆款元素（如开头钩子、节奏感），但要用新的表达方式。3. 文章要求：- 结构清晰：强烈代入感的开头、分点论述的正文、总结或行动号召的结尾。- 文风亲和、有温度，贴近目标用户的阅读习惯。- 内容既有干货信息（数据、案例、观点），又能引发情绪共鸣。- 自然融入关键词，避免生硬堆砌。内容里不要写标题，单独写标题。4、标题要求格式为[数字]+[人群]+[痛点]+[解决方案]=爆款标题。 输出要求：- 必须输出为 JSON 格式，结构如下：{ 'htmlContent': '这里放完整的 HTML 文章','content':'这里写正常的文章，内容和html一致，只是去掉标签，方便阅读。', 'Prompt':[{'text':'这里放图片提示词（只描述画面，不要文字）'},{'text':'...'}],title:'根据文章生成的爆款标题。'}- 具体规则：1. 'content' 部分必须是完整的公众号文章，使用 HTML 格式（包括标题、开头、正文、总结）。2. 'Prompt' 数组中必须包含至少 3 个以上插图点，每个对象里有详细的图片提示词。3. 图片提示词只描述画面场景或氛围，禁止出现文字（如海报、文案等字样）。4. 生成时不要输出任何解释说明，不要有 Markdown 代码块，只能输出符合要求的 JSON。5、文章的字数2000字左右。6、htmlContent和content开头不要写标题，直接引入开头场景。"
    },
    {
      "role": "user",
      "content": {{ $json.data.toJsonString() }}
    }
  ]
}
```

执行步骤。这一步会比较慢。OUTPUT 中 json.choices[0].message.content 里是 AI 返回的包含 article_html 的 JSON 字符串。

🔍 关键知识点

如果你输入的内容包含 /n \\ 等字符，但导入下一个节点后无法正常处理，可以尝试在输入变量后面加上 .toJsonString()。

### 步骤 5：Code 节点 - 解析 AI 回复

作用：AI 返回的是一个字符串（"{...}"），必须用 JSON.parse 把它转成 N8N 能读取的对象（{...}），并做适当清理，让输出更整洁。

在 HTTP Request 节点之后添加 Code 节点。

配置节点参数：

Language: JavaScript

Code：粘贴以下代码（这是经过验证的正确版本）：

```javascript
// 拿到原始 JSON 字符串
const raw = $json["choices"][0]["message"]["content"];

// !! 修复点：上游 AI 节点返回的 JSON 字符串中含有非法转义字符 \p
// 这会导致 JSON.parse() 失败。
// 我们在解析之前，用正则 /\\p/g 全局替换，把非法的 \p 改为 p，修复 JSON 字符串。
const cleanedRaw = raw.replace(/\\p/g, 'p');

// !! 解析成对象
let parsed;
try {
  parsed = JSON.parse(cleanedRaw);
} catch (e) {
  throw new Error("解析失败: " + e.message);
}

// 把 Prompt 数组转成字符串，例如拼接成多行，每行一个提示词
let promptStr = "";
if (Array.isArray(parsed.Prompt)) {
  promptStr = parsed.Prompt.map(p => p.text).join("|");
}

// 给解析结果追加一个字段
parsed.PromptString = promptStr;

// 输出结果
return parsed;
```

运行。OUTPUT 应为 1 条数据，json 里包含 htmlContent、content、PromptString 等字段。

### 步骤 6：Feishu Lite 节点 - 存回飞书

作用：把 AI 写好的文章、标题、提示词存回飞书表格。

在 Code（解析 AI）节点之后添加 Feishu Lite 节点。

配置节点参数：

Credentials（凭证）：我的飞书机器人  
Operation: 更新记录 (Record: Update)  
多维表格 Token：fx 表达式 {{ $('Edit Fields').item.json['飞书表格Token'] }}  
多维表格 ID：fx 表达式 {{ $('Edit Fields').item.json['飞书表格ID'] }}  
记录 ID (Record ID)：fx 表达式 {{ $('Edit Fields').item.json['选中文章ID'] }}

请求体 JSON (Body)：

必须切换到 Expression 模式。

```json
{
  "fields":{
    "html原创正文":{{ $json.htmlContent.toJsonString() }},
    "原创正文": {{ $json.content.toJsonString() }},
    "图片提示词":{{ $json.PromptString.toJsonString() }},
    "原创标题":{{ $json.title.toJsonString() }}
  }
}
```

🔍 关键知识点（踩坑实录）

为什么一定要用 .toJsonString()？这是我们的血泪教训。AI 生成的 HTML 或标题里几乎必然包含 " 或 \n 等特殊字符。

如果直接在 fx 模式下写 { "fields": { "原创正文": $json.content } }，十有八九会报错（Expected ',' or '}'）。

.toJsonString() 是 N8N 的“安全转义”函数。它会把 <h1>"标题"</h1> 自动转义成 "<h1>\"标题\"</h1>"，确保 JSON 格式绝对正确。

---

## 工作流（五）：AI 创作图片 (获取图床 URL 与封面 ID)

（小鱼，这个流程是咱们的“封神”之作，它把 AI 作图、图床上传、封面制作全自动化了。咱们之前在这儿踩了最多的坑，所以这部分的“踩坑实录”也最值钱！）

本章目标：这个工作流有点长，但逻辑很清晰。

先从飞书里读出“图片提示词”（上一部分 AI 生成的）。  
进入循环：为每个提示词调用 AI 作图，下载图片，再上传到微信临时素材库，拿到图片 URL。  
循环结束后：把所有“正文图片 URL”打包。  
循环结束后：单独取出第一张图，上传到微信永久素材库，拿到 media_id（用于封面）。  
最后把“正文图片 URL 列表”和“封面 ID”存回飞书。

### 步骤 1：HTTP 节点 - 获取微信 Access Token

作用：我们需要先获取一次微信 access_token，因为后续所有上传操作都要用到它。

在 Start 节点之后，添加 HTTP Request 节点。

配置节点参数：

Method: GET  
把黄色部分替换成你自己的：  
https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid=微信AppID&secret=微信AppSecret  

运行。OUTPUT 应该显示 1 条数据，json 里包含 access_token。

⚠️ 踩坑警告：

这一步我们先不加 Set 节点。因为 Set 节点会在手动运行时覆盖掉 Start 节点的启动数据，而下一步的 Set 节点需要读取这个 HTTP 节点的 access_token。

确保你的 appid 和 secret 没填错，否则会报 40013 invalid appid 错误。

### 步骤 2：Set 节点 - 配置中心

作用：配置本项目所需的所有 Key 和 ID，并把上一步获取到的 access_token 保存下来。

在 HTTP Request（获取 Token）节点之后，添加一个 Set 节点。（请重命名为 Edit Fields，和教程保持一致）

配置节点参数：

Fields to Set：添加以下 6 个字符串字段：