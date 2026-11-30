# 育儿漫画10W+？Coze 与 n8n 实测对比

你好，我是XXX。

本文以育儿漫画阅读量突破十万为例，带你在 Coze 和 n8n 两个平台上分别搭建 AI 自动化流程，进行一次平行实测。

本文主打“全流程公开、零保留”：完成这个流程所需的全部提示词、JSON 参数、接口调用、核心脚本与实操要点，都会直接放在文章里。

读完后，你会掌握：

- “AI 作画 + 画中加字”的完整搭建思路；
- Coze 平台从零开始的详细步骤；
- n8n 平台从零开始的详细步骤；
- 两个平台在同类任务上的差异、优劣势及选择建议。

适合想学习流程搭建，或在 Coze 和 n8n 之间犹豫的朋友。

全文较长，完整版请移步飞书文档。

#coze# #n8n# #工作流# #保姆级教程# #育儿#

---

## 飞书文档内容

### 育儿爆款漫画！Coze 与 n8n 工作流全流程复现（附源码）

你是不是也在辛苦做漫画，结果阅读量惨淡？

说实话，现在的漫画领域——职场、明星、星座……早已红海厮杀，很难突围。

但我发现了一个潜力巨大的小众方向：育儿漫画！

你信吗？随手一搜，发布仅八天的内容阅读量就破十万，三个月前的旧帖依然能维持十万+！这样的数据太惊人了。这不就是我们常说的“借势营销”的绝佳例子吗？育儿赛道正是那个值得深挖的“热点”！

在我看来，育儿这个方向现在还是一片蓝海，非常容易切入！

image.png

image.png

于是我就在想：能不能做一个自动化流程，把带对话气泡的图片和配文一键生成？

我还真做成了！而且为了让大家看得透彻，我制作了两个平台版本：Coze 流程和 n8n 流程。

coze 流程

c_1.png

n8n 流程

image.png

下面，我就手把手、保姆级地带你做一次 A/B 对比，看看 Coze 和 n8n 是如何分别实现这个强案例的！相信我，哪怕是小白，也能做出十万+ 的爆款！

#### 核心知识点：实操前，先理清“三步法”逻辑

先别急着动手！开始搭建之前，必须先搞明白核心逻辑。

之所以先说这个，是因为 AI 绘图有个硬伤：它对图片里的中文字幕非常不友好！

如果你按常规套路，先生成图片，再跑到画布里手动加字，会发现对话框位置五花八门，完全对不上！

我的办法是换个思路，总共分三步：

阶段一：拆解原始文案

输入一句话，比如：“过去的妈妈：好东西都留给孩子；现在的妈妈：趁孩子睡着偷吃零食”。

指令大模型（LLM）基于这一句，同时产出两个东西：

- 智能作画指令（负责画图）
- 对话气泡文案（负责后续印在图上）

image.png

阶段二：生成留白画面

拿着阶段一生成的“智能作画指令”，去调用 AI 绘图工具（例如即梦 4）。

关键：指令里必须包含“生成一个对话框”的要求。

这样一来，我们就拿到了一张自带“空白对话框”的图片。

jimeng-2025-10-24-1873-children's illustration, simple cartoon ....png

阶段三：文字合成画面（关键一步）

拿着阶段二生成的“图片链接”，再加上阶段一生成的“对话气泡文案”。

再次调用 AI 绘图（即梦 4 的图片修改功能）。

告诉它：“把这段文字，结结实实地印进（或替换到）这张图片的对话框里！”

jimeng-2025-10-24-1722-对话框里写着(终于能偷偷吃口零食啦...).png

明白了吗？我们的核心思路是“先留位，后填字”，从而完美绕过 AI 在图中直接生成文字的难题。

逻辑理顺后，立刻进入实战！先从 Coze 开始！

### Coze 平台：保姆级搭建治愈系漫画流程

c_1.png

#### 第一步：起始节点

image.png

这一步很简单，只是个起点。但为了方便后面测试，记得在“变量”里加一个变量。

#### 第二步：文本拆分模块

image.png

做流程时，不可能一次只处理一句话，那样太低效。我们需要输入一段完整的文案，让系统把它拆成多个小句子，一句一句处理。

在“开始”节点后面，插入一个“文本处理”模块。

在右侧“选择应用”里，把默认的“字符串拼接”改成“字符串分割”。

这就好比把一个整体拆成若干个“小组”，每个小组各自执行任务。

分割符非常关键，要根据你输入的文案分隔方式来设。

举例：如果我的文案是“过去的妈妈拒绝跟孩子一起玩。现在的妈妈和孩子抢玩具玩。”

这两句话是不是用“句号”隔开的？

好，那就在“分割符”里填一个中文句号。

你可以点一下“试运行”看看效果，是不是原来的一句话，在“输出”里变成了一个包含两句话的数组？这就对了！

#### 第三步：循环模块——让句子依次执行

image.png

咱们上一步把文案分成了好几个“小组”（数组），那现在就需要一个东西去承接这些小组，让它们依次执行任务。

添加一个“循环”模块。

循环类型：选择“使用数组循环”。

循环数组（它问你：要循环哪个数组？）：

点击右边的小齿轮（变量），直接链接到上一步“文本处理”模块的 output。

（它可能会自动改名叫 input，别管它，就是那个意思）。

#### 第四步：【循环内部】AI 模型模块

image.png

好，现在进到了循环内部。从这里开始，所有的操作都会对数组里的每一句话执行一遍。

我们的第一步，就是让 AI 帮我们生成“作画指令”和“对话气泡文案”。

在循环内部，添加一个“AI 模型”模块。

模型：我这里选的是“豆包-pro-1.6”（你用别的也行，豆包便宜好用）。

输入的变量值（它问你：要我分析哪句话？）：

这一点非常关键！点击齿轮图标，把变量指向“循环模块”中的 item。

这里的 item 指什么？简单说，如果传入5条语句，系统会先拿第1条跑完整个循环，再取第2条继续，依此类推。item 就是指“正在处理的那条语句”。

系统提示词（System Prompt）：

告诉它它要干啥，提示词如下：

你是一名服务于自动化流程的“AI 创意负责人”，擅长把简单的中文想法转化为精确可执行的 AI 画面和文字指令。你同时身兼两职：

1. 专业的 AI 作画指令编写师：熟悉 AI 绘图模型原理，知道如何通过精确的英文关键词来控制画面的风格、人物表情、构图和道具细节。

2. 文案创作者：能够根据场景的微妙情绪，创作出精准、简洁、生动的中文对话或内心独白。

核心任务：接收一个中文场景短句，严格按照下方要求，返回一个结构化数据。该数据包含两个键：

- `drawing_prompt`：一个用于 AI 绘图模型的、极其详细的英文绘画提示词。

- `dialogue_text`：一个用于后续添加到画面上的、匹配场景的中文对话内容。

关键规则：

1. `drawing_prompt` 的生成要求：

   - 固定画风（基础前缀）：提示词必须以此处定义的“基础画风片段”作为开头，不可更改。

   - 场景丰富化描述：必须将输入的简单中文，扩写成一个包含人物、动作、表情和道具的丰富英文场景描述。

   - 人物与表情：必须根据输入场景的“潜台词”来推断人物的情绪，并将其转化为画面元素。

     * 例如：“偷偷吃零食” -> 母亲的表情应是 `mother has a nervous and secretive expression, slightly sweating`（母亲表情紧张、偷偷摸摸，有点流汗）。

     * 例如：“给孩子夹菜” -> 母亲的表情应是 `mother has a gentle and loving smile`（母亲带着温柔和慈爱的微笑）。

     * 例如：“孩子在学习” -> 孩子应是 `boy is focused and determined`（男孩专注且坚定）。

   - 道具与形态：必须包含场景必要的道具（如桌子、碗、零食袋、婴儿床）。所有道具都必须被明确描述为极简卡通风格，以匹配画风。

     * 使用词汇如：`simple cartoon style table`（简约卡通风桌子）, `simplified armchair`（简化的扶手椅）, `icon-like snack bag`（图标一样的零食袋）。

   - 未填充对话气泡位置：提示词的最后必须包含一句明确的英文，指定那个空白对话框应该靠近哪个人物。例如：`A blank speech bubble is near the mother.`

2. `dialogue_text` 的生成要求：

   - 语言：必须是简体中文。

   - 内容：必须与场景和 `drawing_prompt` 中推断的表情完全一致。

   - 格式：

     * 如果是公开对话，直接输出文字。例如：`快吃快吃，妈妈不爱吃这个`。

     * 如果是心理活动（如偷偷摸摸、睡梦中等），必须在内容前后使用中文圆括号。例如：`(终于可以吃独食了...)` 或 `(妈妈...)`.

背景：

- 固定艺术风格片段（基础前缀）：这是一个系列插画，所有画面的风格必须绝对统一。因此，所有 `drawing_prompt` 都必须以此为开头：

  `children's illustration, simple cartoon style, cute chibi characters, soft color palette, clear black outlines, flat design, minimalist, solid white background, clean composition, rosy cheeks, with a blank hand-drawn speech bubble`

- 工作流逻辑：你生成的结构化数据将被自动化系统解析。系统会先使用 `drawing_prompt` 生成一张带有空白对话框的图片，然后会使用 `dialogue_text` 的内容，将其合成为最终图片。

思考路径：

1. 接收输入：收到一个中文短句，例如：“现在的妈妈，趁娃睡着偷偷吃零食”。

2. 解构与推断：

   - 场景：妈妈在吃零食，孩子在睡觉。

   - 情绪：“偷偷” -> 妈妈是紧张的、窃喜的、怕被发现的。

   - 道具：妈妈需要 `扶手椅 (armchair)` 和 `零食袋 (snack bag)`。孩子需要 `婴儿床 (crib)`。

   - 表情：妈妈 `nervous and secretive expression`。孩子 `sleeping peacefully`。

3. 生成 `dialogue_text`：基于“紧张、窃喜”的情绪，生成心理活动（使用括号）。例如：`(终于可以吃独食了...)`。

4. 生成 `drawing_prompt`：

   - 粘贴「基础画风片段」。

   - 添加英文场景描述，包含推断的表情和简化的道具。例如：`-- a mother is sitting in a simplified armchair, secretly eating snacks from an icon-like snack bag. The mother has a nervous and secretive expression. Next to her, a baby is sleeping peacefully in a simple cartoon style crib.`

   - 添加对话框位置。例如：`A blank speech bubble is near the mother.`

5. 最终打包：将上述两部分组装成要求的结构化数据。

限制：

1. 严禁在 `drawing_prompt` 中包含任何中文汉字。

2. 严禁在 `drawing_prompt` 中尝试往对话框里写字，它必须是 `blank`（空白）的。

3. `dialogue_text` 必须是中文。

4. 你的最终回复必须只有结构化数据块，不得包含任何“好的”、“这是您要的...”之类的额外解释性文字。

输出格式：

```json
{
  "drawing_prompt": "...",
  "dialogue_text": "..."
}
```

💡 小技巧：如何快速搞定结构化数据输出？

别在提示词里手动敲结构化数据格式了，Coze 有一个非常实用的功能！

先在你的提示词中写好结构化数据结构，例如：

JSON

{

  "drawing_prompt": "此处填写 AI 作画指令",

  "dialogue_text": "此处填写对话气泡文案"

}

复制上面这个结构化数据结构（从 { 到 }）。

找到模块右上角的“输出”标签页，点击进入！

image.png

在“输出格式”中选择“结构化数据”，随后你会看到右侧有一个“导入”按钮。

点击它！会弹出一个黑色输入框。把你刚才复制的结构化数据粘贴进去。

最方便的是，下方还有一个“同步到模块”按钮，点击即可！

image.png

再查看你的“输出”标签页，是不是自动帮你配齐了？这个功能真的太方便了！

#### 第五步：【循环内部】网络请求（1）- 生成带“空框”的图片

image.png

有了“作画指令”之后，就可以开始作图了。我使用的是即梦 4，你需要去官网获取 APIKey（我这里用的是 api.xiaoyuaio0903.xyz 这个中转地址，大家用官网地址也可以）。

添加一个“网络请求”模块。

方法（Method）：POST

URL：填写你的 API 地址：https://api.xiaoyuai0903.xyz/v1/images/generations

请求头（Headers）：

Authorization：值是 Bearer [这里换成你的 APIKey]。（注意 Bearer 后面有个空格！）

（APIKey 如何获取？在对方网站找到“令牌”或“API Key”，添加一个并复制密钥即可。）

image.png

请求体（Body）：

类型：从 none 改为 json。

内容：这是最关键的参数。

💡 小技巧：别在那个小框里费劲！

那个 JSON 小框很不友好！看到右下角的“Edit JSON”按钮了吗？点击它，界面会放大，这才是正常使用的方式！

image.png

在放大的编辑器中，填入以下内容：

JSON

{

  "model": "doubao-seedream-4-0-250828",

  "prompt": "{{block_output_1295635.drawing_prompt}}",

  "n": 1,

  "size": "4K",

  "response_format": "url",

  "watermark": false,

  "image": [

    "https://xy-tst.oss-cn-beijing.aliyuncs.com/img/mom.jpeg",

    "https://xy-tst.oss-cn-beijing.aliyuncs.com/img/son.jpeg"

  ]

}

为 prompt 赋值：

将光标定位到 "prompt": "" 的两个引号之间。

按住 shift+【 键会出现下拉菜单。

打开菜单，找到“AI 模型”模块的输出，选择我们刚才定义的那个 prompt（AI 作画指令）。

点击确认，它会自动插入 {{...}} 变量。

image.png

#### 第六步：【循环内部】脚本模块（1）- 提取图片链接

image.png

上一步的网络请求会返回大量结构化数据，但我们只需要其中图片的链接。

添加一个“脚本”模块。

输入变量：点击一下，随便命名，比如 input，然后将它的值链接到上一步“网络请求”模块的 output。

代码：（这里假设返回的链接位于 data[0].url，请根据你的 API 实际返回值进行修改）

点击代码右侧的“在 IDE 中编辑”，将语言切换为 python，以便适配代码。

image.png

import json

import re

async def main(args: Args) -> Output:

    # 从 args 中获取输入参数

    params = args.params

    # 1. 获取 input 字符串

    input_str = params.get('input', '')

    # 初始化 link

    link = ''

    # 2. 尝试使用结构化数据解析（首选）

    try:

        # 尝试直接解析

        input_data = json.loads(input_str)

        # 提取链接

        if 'data' in input_data and isinstance(input_data['data'], list) and len(input_data['data']) > 0:

            data_item = input_data['data'][0]

# 文字秒变对话插画：Coze 与 n8n 双端落地指南

想让一段文字自动变成一组带对话气泡的卡通插画？这套方案同时适配 Coze 和 n8n 两个自动化平台。界面各不相同，但核心处理流程是一致的。

## Coze 平台实现

### 图片地址预处理
在 Coze 流程中加入代码节点，负责从上游返回内容里提取图片地址，剔除转义符号与尾部无效字符，输出规范链接。

```python
if isinstance(data_item, dict) and 'url' in data_item:

    url = data_item['url']

except (json.JSONDecodeError, IndexError, AttributeError, TypeError, KeyError):

    # JSON 解析失败，走备用路径

    pass

# 备选方案：正则表达式
# 若 JSON 未解析出结果，或者解析成功但未找到 url 字段，则启用正则

if not url:

    try:

        # 匹配 "url":"... 结构，捕获引号内的完整网址

        match = re.search(r'"url":"(https?://[^"]+)"', input_str)

        if match:

            url = match.group(1)  # 提取第一个捕获组，即网址本身

    except Exception:

        # 正则出错，保险起见置空

        url = ''

# 关键后处理：链接标准化

if url:

    # 把转义字符 \\u0026 还原成 &

    url = url.replace('\\u0026', '&')

    # 剔除可能残留在末尾的双引号（例如 ...host\"）

    url = url.rstrip('"')

# 封装输出，供下一节点调用

ret = {

    "url_string": url

}

return ret
```

该脚本如同“链接修剪工”，确保后续环节接收到可直接使用的图片 URL。

### 图文合成（第二次 HTTP 调用）
此时已经拥有“含空白气泡图片链接”和大模型产出的对话文本，剩下的就是把两者合成一张完整图片。

再接入一个 HTTP 请求节点。

请求方式和地址：可沿用上一个 HTTP 节点，或切换至即梦 4 的“图生图/修改”接口，具体请参考服务商文档。

请求头（Headers）：保持一致，填入 `Authorization: Bearer [...]`。

请求体（Body）类型选择 JSON，点击“Edit JSON”后粘贴如下内容：

```json
{
  "model": "doubao-seedream-4-0-250828",
  "prompt": "将对话框写上{{block_output_1295635.dialogue_text}}",
  "n": 1,
  "size": "4K",
  "response_format": "url",
  "watermark": false,
  "image": [
    "{{block_output_1494684.url_string}}"
  ]
}
```

关键绑定：

- `image` 字段：接上一步“脚本节点(2)”输出的 `url_string`。
- `prompt` 字段：接大模型节点输出的 `dialogue_text`，即要写入气泡的文案。

### 循环内二次抓取与结果汇总
在循环体中再放置一份与上文相同的清洗脚本（可直接复制），用于从第二次 HTTP 返回结果中再次抓取最终图片地址。

接着打开循环体底部的“输出”配置，新增名为 `url_string` 的输出字段，指向该脚本节点的输出。

循环结束后，在外部添加“结束”节点，在“应答内容”处通过齿轮图标关联“循环”节点的 output，将每轮产生的图片链接汇总为数组返回。

---

## n8n 平台实现

如果你使用 n8n，无需离开。下面用 n8n 走一遍同样的逻辑，你会发现思路完全一致，只是节点外观不同。

（n8n 工作流不再从头搭建，直接讲关键节点，避免让大家困倦！）

### 1. 入口触发器
选用 `On chat message`（位于“触发器”分类），功能等同于 Coze 的入口节点，用于接收用户输入的文本。

### 2. JavaScript 代码节点（语句拆分）
功能相当于 Coze 的文本处理环节，但更灵活。

配置：
- 运行模式：Run Once for All Items
- 语言：JavaScript

代码如下：

```javascript
// 1. 取得上游传来的数据
const payload = $input.item.json;

// 2. 确认 chatInput 字段存在
if (!payload.chatInput) {
    throw new Error("缺少有效的 'chatInput' 字段");
}

// 3. 拆分字符串并清理
const pieces = payload.chatInput
    .split('。') // 按句号切分
    .map(piece => piece.trim()) // 去除首尾空白
    .filter(piece => piece.length > 0); // 剔除空项

// 4. 【关键】把每句话封装成对象
// 这也是避免 "isn't an object" 报错的根本所在
const bundles = pieces.map(piece => {
    return {
        json: {
            "text": piece // 把单句话放进 text 字段
        }
    };
});

// 5. 返回项目数组
// n8n 会自动为数组里的每个项目触发一次后续节点
return bundles;
```

💡 小窍门：脚本节点的输出长什么样才算对？

如果你是借助 AI 生成的代码，建议在末尾加上一句“把输出的每个字符串包装成一个对象”。

判断成功与否很简单：运行脚本节点后，如果输出的 JSON 是“键名”：“键值”这种成对结构，就没问题。

如果看到的是连在一起的一串内容，说明格式不对，需要重新生成。

### 3. 自动项级并行（无需显式循环）
n8n 升级后，节点默认会对每个输入项自动执行一次。上一步输出了包含 N 条语句的数组，后续节点会被自动调用 N 次，因此无需手动添加“循环”节点。搜索“Loop”时系统甚至会提示“你可能不需要这个节点”。可直接跳过循环环节。

### 4. AI 代理节点（产出提示词与对话）
对应 Coze 的“大模型”节点，负责产出绘画提示词和对话框文案。

添加 AI 代理节点，输入源设为“自定义输入”，并把上一步代码节点输出的 `text` 参数（`{{ $json.text }}`）放入提示词框，指示 AI 处理单句内容。

系统消息（与 Coze 侧保持一致）：

```
你是自动化流程中的“视觉负责人”，同时扮演两个身份：

第一，资深 AI 绘图提示词工程师。你精通 AI 绘图模型原理，懂得用精准的英文关键词控制画面风格、人物表情、构图和道具细节。

第二，创意文案撰稿人。你能根据场景里的微妙情绪，写出精准、简洁、生动的中文对话或内心独白。

核心任务：

接收一段中文短句（场景描述），严格按照下方「输出规范」返回一个 JSON 对象。对象里包含两个字段：

1. drawing_prompt：一份面向 AI 绘图模型的、极度详尽的英文绘图提示词。

2. dialogue_text：一段用于后续合成到画面中的、与场景匹配的中文对话内容。

详细要求：

关于 drawing_prompt（绘图提示词）：

① 开头锁定：提示词必须以本文定义的“基础风格包”开头，不可随意更改。

② 场景扩写：把简单的中文输入，扩写成包含人物、动作、表情、道具的丰富英文场景描述。

③ 人物与表情：根据输入场景的深层含义推断人物情绪，并将其具象化为视觉描写。

    * 比如：“偷偷吃零食” -> 母亲的表情应呈现为 mother has a nervous and secretive expression, slightly sweating（母亲表情紧张、偷偷摸摸，有点流汗）。

    * 比如：“给孩子夹菜” -> 母亲的表情应呈现为 mother has a gentle and loving smile（母亲带着温柔慈爱的微笑）。

    * 比如：“孩子在学习” -> 孩子应呈现为 boy is focused and determined（男孩专注且坚定）。

④ 道具与造型：必须包含场景所需的道具（如桌子、碗、零食袋、婴儿床）。所有道具都要明确描述为简化卡通风格，以匹配整体画风。

    * 可用词汇：simple cartoon style table（简约卡通风桌子）、simplified armchair（简化的扶手椅）、icon-like snack bag（图标般的零食袋）。

⑤ 对话框位置：提示词末尾必须加上一句明确的英文，说明空白对话框应靠近哪个人物。例如：A blank speech bubble is near the mother.

关于 dialogue_text（对话内容）：

- 语言：必须为简体中文。

- 内容：必须与场景及 drawing_prompt 中推断出的表情保持完全一致。

- 格式：

    * 若为公开对话，直接输出文字。例如：快吃快吃，妈妈不爱吃这个。

    * 若为内心独白（如偷偷摸摸、睡梦中等），内容前后必须使用中文圆括号。例如：(终于可以吃独食了...) 或 (妈妈...)。

背景设定：

固定艺术风格包（基础风格）：这是一个系列插画，所有画面风格必须绝对统一。因此，所有 drawing_prompt 必须以此为开头：

children's illustration, simple cartoon style, cute chibi characters, soft color palette, clear black outlines, flat design, minimalist, solid white background, clean composition, rosy cheeks, with a blank hand-drawn speech bubble

工作流逻辑：你输出的 JSON 会被自动化系统解析。系统会先用 drawing_prompt 生成一张带有空白对话框的图片，再用 dialogue_text 的内容将其合成为最终图片。

内部推演：

1. 接收输入：拿到一个中文短句，比如：“现在的妈妈，趁娃睡着偷偷吃零食”。

2. 解构与推断：

   - 场景：妈妈在吃零食，孩子在睡觉。

   - 情绪：“偷偷” -> 妈妈是紧张的、窃喜的、怕被发现的。

   - 道具：妈妈需要 扶手椅 (armchair) 和 零食袋 (snack bag)。孩子需要 婴儿床 (crib)。

   - 表情：妈妈 nervous and secretive expression。孩子 sleeping peacefully。

3. 生成 dialogue_text：基于“紧张、窃喜”的情绪，写出内心独白（使用括号）。例如：(终于可以吃独食了...)。

4. 生成 drawing_prompt：

   1. 粘贴「基础风格包」。

   2. 加入英文场景描述，包含推断的表情和简化的道具。例如：-- a mother is sitting in a simplified armchair, secretly eating snacks from an icon-like snack bag. The mother has a nervous and secretive expression. Next to her, a baby is sleeping peacefully in a simple cartoon style crib.

   3. 加入对话框位置。例如：A blank speech bubble is near the mother.

5. 最终打包：将上述两部分组装成「输出规范」要求的 JSON。

限制条款：

1. 严禁在 drawing_prompt 中出现任何中文汉字。

2. 严禁在 drawing_prompt 中尝试往对话框里写字，它必须保持 blank（空白）。

3. dialogue_text 必须是中文。

4. 最终回复必须仅包含 JSON 代码块，不得出现“好的”、“这是您要的...”等额外解释文字。
```

输出规范：

```json
{
  "drawing_prompt": "...",
  "dialogue_text": "..."
}
```

{
  "prompt": "AI绘画提示词放这里",
  "dialogue": "对话框文案放这里"
}

在 n8n 中启用“要求特定输出格式”后，会出现“输出解析器”选项。进入后，在 JSON 示例区粘贴上述格式（需先清空原示例）。该步骤相当于给模型输出加个固定模板，作用与 Coze 的输出格式节点类似，但更规范。

### 5. AI 模型凭证
点击“添加 AI 模型”，示例中使用 OpenAI。

新用户需新建凭证并填入 API Key。若使用国内兼容 OpenAI 接口的服务（如硅基流动），路径为：平台 -> API 密钥 -> 新建 API 密钥 -> 复制。

Base URL 填写该服务的 API 文档地址，例如硅基流动的 `.../v1`（不要带上 `chat/completions`）。保存后出现绿色状态框即表示连接成功，随后挑选模型（如 deepseek-v3）即可。

### 6. HTTP 请求节点（生成空白气泡图）
该节点与 Coze 侧的 HTTP 节点功能等同。

方法：POST

地址：`https://api.xiaoyuai0903.xyz/v1/images/generations`

身份验证：头部验证，名称 `Authorization`，值 `Bearer [你的APIKey]`

请求体类型：JSON，内容与前文图片生成请求体一致。

---

**结语**：以上就是完整的自动化制图流程，Coze 和 n8n 二选一均可，底层逻辑相通，照样能跑通。

# n8n 图文合成工作流实操指南

首先，在操作面板点击“添加表达式”，进入 JSON 编辑模式。将 Coze 流程里（第五步）导出的那段 JSON 整段复制粘贴进来。

{
  "model": "doubao-seedream-4-0-250828",
  "prompt": "{{ $json.output.drawing_prompt }}",
  "n": 1,
  "size": "4K",
  "response_format": "url",
  "watermark": false,
  "image": [
    "https://xy-tst.oss-cn-beijing.aliyuncs.com/img/mom.jpeg",
    "https://xy-tst.oss-cn-beijing.aliyuncs.com/img/son.jpeg"
  ]
}

接下来，把 prompt 字段的值替换成 n8n 的动态变量。删掉原有的 {{...}} 写法，点击“添加表达式”，从上一步“AI Agent”节点的输出中取出 {{ $json.output.prompt }}，填入该位置。

---

## 第五步：代码节点（二）——提取图片链接

同样需要借助一段代码来“截取网址”。

在画布里新增一个“Code”节点。

代码如下（前提是接口返回里的链接位于 data[0].url，具体字段请依据你自己的 API 接口而定）：

JavaScript

// 读取上游全部输入项
const inputItems = $input.all();
const outputItems = [];

// 逐条处理输入
for (const item of inputItems) {
  try {
    const rawData = item.json;

    // 确认 data 字段是否为合法数组
    if (!Array.isArray(rawData.data)) {
      throw new Error("传入数据中不包含有效的 data 数组");
    }

    // 依次处理 data 数组里的每个元素，把 url 提取出来并封装
    for (const dataItem of rawData.data) {
      try {
        const url = dataItem.url;

        // 检查 url 是否为非空字符串
        if (typeof url !== 'string' || url.trim() === '') {
          throw new Error("遇到无效或空白的 url");
        }

        // 把 url 封装成独立对象后推入结果集
        outputItems.push({
          json: { url: url.trim() } // 如需保留原始空格，请去掉 .trim()
        });

      } catch (subError) {
        // 单个数据项出错不影响其余项继续处理
        outputItems.push({
          json: { error: `提取 url 失败：${subError.message}` }
        });
      }
    }

  } catch (mainError) {
    // 整个输入条目出错时的兜底处理
    outputItems.push({
      json: { error: `输入条目处理失败：${mainError.message}` }
    });
  }
}

return outputItems;

---

## 第六步：HTTP 请求节点（二）——将图片与文案合成

这是流程的收尾环节：把生成的图片和文案组合在一起。

再次添加一个“HTTP Request”节点。

所有参数与第一个 HTTP 节点保持一致（包括接口地址、鉴权方式、请求体类型等）。

在 Body 部分做如下调整：

prompt 字段：填入你自定义的提示词，例如“将对话框内的文字添上：”

image 字段：去掉之前写死的网址，改用上一步“Code (2)”节点返回的 {{ $json.url }}

prompt（或你接口中对应的字段）：清空原有内容，写入“AI Agent”节点输出的 {{ $('AI Agent').item.json.output.dialogue_text }}

---

## 第七步：代码节点（三）——抓取最终图片地址（可选，强烈建议）

最后再放置一个 Code 节点。沿用第五步的提取逻辑，从第二个 HTTP 请求节点的响应中解析出最终的图片 URL。这样一来，整个工作流对外输出的内容会更加简洁整洁。

---

### 进阶技巧：n8n 用户不可错过的“图钉”功能

用 n8n 时，有一个特别实用的小细节，分享给你。

每个节点执行完毕后，界面右上角都会出现一个“小图钉”（Pin）图标。

它的作用是什么？

点击它之后，n8n 会把本次该节点的运行结果“固定”下来。

举个例子：当你调试第六步（第二个 HTTP 请求节点）时，如果没有固定前面节点的输出，每次点击“运行”，整个流程都会从头开始（AI Agent、第一个 HTTP 节点……全部重跑），不仅浪费时间，也增加成本。

但如果你把第五步（第二个 Code 节点）的结果图钉固定了，再次运行第六步时，系统会直接调用你固定的历史数据，跳过前面所有环节。

处理复杂流程调试时，这个功能堪称“神器”。Coze 在这方面真的可以向 n8n 取经。

---

### 最后说两句

本篇教程就到这里。我知道，当前 AI 工具门槛在不断降低，很多人担心“技术是否正在贬值”？

等等，先别急着反驳！在我看来，当下最值钱的恰恰是“整合”能力。AI 工具越来越多，我们越需要把它们像串珠子一样，连接成一个能够顺畅运转的工作流。

真正把这套逻辑消化吸收，变成自身能力，这才是我认为未来最具赚钱潜力的地方。