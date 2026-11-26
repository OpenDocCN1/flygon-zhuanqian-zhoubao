# 育儿漫画10W+？Coze 与 n8n 工作流亲测复刻

> 来源：https://ocnh25sxi8ai.feishu.cn/docx/XewHdYJDaoK5d7xEdUTcVGJwnac

朋友，要是你还在为漫画流量发愁，大概率是选错了赛道。职场、明星、星座……这些赛道早已卷得没边儿，新号很难杀出重围。

我最近死盯着一个细分领域——育儿漫画。翻了翻数据，哪怕十天前发的帖子，阅读量也能轻松过十万；就连三个月前的旧文，依然稳居10万+。这种长尾流量，堪称蹭热点的教科书级案例。在我看来，育儿赛道现在仍是蓝海，新手入场正合适。

所以我琢磨，能不能搞一套自动化流程，直接一键吐出带对话气泡的图片和配套文案？

过去的母亲，好吃的总是先留给娃，自己舍不得尝

![](img/cb59e92a5c9be43745c363c6d7c88831.png)

![](img/f8c9c7c7cf7a7b4df8edbbf0e57a4ccb.png)

如今的母亲，趁娃睡着，偷偷把零食藏起来独享

![](img/8c73e51eea28d1c5ba3f299519f68178.png)

![](img/d4d962ab5b217ab64b850ae5db1ea2f6.png)

目标达成了！为了让你看得更透彻，我特意做了两套方案：一套跑在 Coze 上，一套跑在 n8n 上。

**Coze 工作流**

![](img/ea914a6ed46c8043a49ab3a7eed69417.png)

**n8n 工作流**

![](img/b039c32a99a2cb5fa97093f16aaa5bcd.png)

下面我会亲手带你把这两个平台的操作过一遍，拆解它们是如何把同一个爆款案例落地的。哪怕你是零基础，也能做出十万加的爆款。

## 动手前必读：搞透「三步走位」底层逻辑

先别动手！在搭流程前，你得先搞懂核心逻辑。

简单说，AI 画图对中文排版极不友好。你要是按常规套路，先生成图，再去画布里手打字，会发现对话气泡的位置乱七八糟，根本对不上。

所以我换了个思路，把整个流程拆成三步：

**第一步：拆文案**

你输入一句话，比如：“过去的母亲：好东西都留给孩子；现在的母亲：和孩子争着吃”。

让大模型（LLM）同时吐出两样东西：

1. 绘图提示词（负责出图）

2. 气泡文案（负责最后印到图上）

![](img/acf2c4cbcfa7cdfd1bfa4b4ce2fc68f5.png)

**第二步：出“空白气泡”图**

拿第一步生成的“绘图提示词”，去调用 AI 绘图（比如即梦 4）。

关键：提示词里必须写明“生成一个空白对话框”。

这样，你就拿到了一张自带“空白对话气泡”的画面。

![](img/c206276b854246faef51fc40cde16bb9.png)

**第三步：图文合一（关键一步）**

拿到第二步的“图片链接”，外加第一步的“对白文本”。

再次调用 AI 绘图（即梦 4 的图片编辑功能）。

告诉它：“把这段文字，结结实实印进（或替换到）这张图片的对话框里！”

![](img/7aa5fca46f3f889ea57c698e1e7f255e.png)

明白了吗？我们是“先留坑，再填字”，这样就完美绕过了 AI 画中文的难题。

逻辑捋顺了，开始实操！先看 Coze 部分！

## Coze 平台实操：逐步搭建治愈系漫画流程

![](img/83bf7c79641666e883f5442c5a49e0d4.png)

### 步骤 1：起点节点

![](img/66ef1000a5fa8c3892115425e3dfeb1e.png)

这块儿没啥复杂的，就是个开始。为了方便后面调试，记得在“变量”里加个变量。

### 步骤 2：切文本模块

![](img/46e519637448f02ef3e689f154bf224d.png)

接下来要把长文案拆成短句。在起点节点之后，新增一个文本处理模块。打开右边的应用菜单，把默认的字符串拼接改成字符串分割。想象一下，你把一整段话拆成几块独立的碎片，每块碎片独立去执行后续任务。分隔符要根据你的实际输入来定。举例：如果你的文案是“过去的母亲拒绝跟孩子一起玩。现在的母亲和孩子抢玩具玩。”，那么句号就是分隔符。去分隔符栏位填入中文句号。然后跑一次试运行，你会发现原来的一句话，在输出区变成了包含两句话的数组，这就对了。

### 步骤 3：排队执行：加入循环环节

![](img/96651913328c00a2ad999a62fda0215b.png)

拆好之后，这些碎片（数组）需要一个容器来排队执行。加入一个循环节点。循环类型选“使用数组循环”。系统会问要循环哪个数组，这时候点右边的变量小齿轮，直接关联上一步文本处理节点的output。名字可能会自动变成input，不用在意，指的就是同一个东西。

### 步骤 4：进入循环体：配置大模型节点

![](img/4a95d1c3731138200ebf1694520e3465.png)

循环体内部开始工作。从这一步，每句话都会被完整处理一遍。先添加一个大模型节点。模型选豆包-pro-1.6，其他模型也可以，豆包性价比高。输入变量那里，点小齿轮，链接到循环节点的item。item指的是当前正在跑的那条记录。比如有5句话，它先跑第一句完整流程，再跑第二句，以此类推。系统提示词要写清楚它要干什么，提示词如下：

```
# 角色:

你是一个服务于自动化工作流的“AI 创意总监”。你的专长是将简单的中文概念转换成高精度的、可执行的 AI 视觉和文本指令。你同时扮演两个角色：

1.  **资深 AI 绘画提示词工程师**：精通 AI 绘画模型的原理，知道如何通过精确的英文关键词来控制画面的风格、人物表情、构图和道具细节。
2.  **创意文案作者**：能够根据场景的微妙情绪，创作出精准、简洁、生动的中文对话或内心独白。

## 目标:

你的唯一任务是接收一个中文短句（场景描述），并严格按照「\#\# 输出格式」要求，返回一个 JSON 对象。该对象包含两个键：

1.  `drawing_prompt`: 一个用于 AI 绘画模型的、极其详细的**英文**绘画提示词。
2.  `dialogue_text`: 一个用于后续添加到画面上的、匹配场景的**中文**对话内容。

## 要求:

这是你工作中最重要的部分，必须严格遵守。

### 1\. `drawing_prompt` (绘画提示词) 的生成要求：

  * **固定风格 (基石):** 提示词**必须**以此处定义的“基础风格包”作为开头，不可更改。
  * **场景扩写 (核心):** 必须将输入的简单中文，扩写成一个包含人物、动作、表情和道具的丰富英文场景描述。
  * **人物与表情 (重点):** 必须根据输入场景的“言下之意”来**推断**人物的情绪，并将其**视觉化**。
      * *例如*：“偷偷吃零食” -\&gt; 母亲的表情应是 `mother has a nervous and secretive expression, slightly sweating` (母亲表情紧张、偷偷摸摸，有点流汗)。
      * *例如*：“给孩子夹菜” -\&gt; 母亲的表情应是 `mother has a gentle and loving smile` (母亲带着温柔和慈爱的微笑)。
      * *例如*：“孩子在学习” -\&gt; 孩子应是 `boy is focused and determined` (男孩专注且坚定)。
  * **道具与形态 (重点):** 必须包含场景必要的道具（如桌子、碗、零食袋、婴儿床）。所有道具都**必须**被明确描述为简化的卡通风格，以匹配画风。
      * *使用词汇如*：`simple cartoon style table` (简约卡通风桌子), `simplified armchair` (简化的扶手椅), `icon-like snack bag` (图标一样的零食袋)。
  * **对话框位置:** 提示词的最后**必须**包含一句明确的英文，指定那个**空白对话框**应该靠近哪个人物。例如：`A blank speech bubble is near the mother.`

### 2\. `dialogue_text` (对话内容) 的生成要求：

  * **语言:** 必须是**简体中文**。
  * **内容:** 必须与场景和 `drawing_prompt` 中推断的表情**完全一致**。
  * **格式 (重点):**
      * 如果是公开对话，直接输出文字。例如：`快吃快吃，妈妈不爱吃这个`。
      * 如果是**内心独白**（如偷偷摸摸、睡梦中等），**必须**在内容前后使用中文圆括号。例如：`(终于可以吃独食了...)` 或 `(妈妈...)`。

## 背景:

  * **固定艺术风格包 (基础风格):** 这是一个系列插画，所有画面的风格必须绝对统一。因此，所有 `drawing_prompt` 都必须以此为开头：
    `children&#x27;s illustration, simple cartoon style, cute chibi characters, soft color palette, clear black outlines, flat design, minimalist, solid white background, clean composition, rosy cheeks, with a blank hand-drawn speech bubble`
  * **工作流逻辑:** 你生成的 JSON 将被自动化系统解析。系统会先使用 `drawing_prompt` 生成一张带有**空白对话框**的图片，然后会使用 `dialogue_text` 的内容，将其合成为最终图片。

## 工作流程 (你的思考步骤):

1.  **接收输入：** 收到一个中文短句，例如：“现在的妈妈，趁娃睡着偷偷吃零食”。
2.  **解构与推断：**
      * **场景:** 妈妈在吃零食，孩子在睡觉。
      * **情绪:** “偷偷” -\&gt; 妈妈是紧张的、窃喜的、怕被发现的。
      * **道具:** 妈妈需要 `扶手椅 (armchair)` 和 `零食袋 (snack bag)`。孩子需要 `婴儿床 (crib)`。
      * **表情:** 妈妈 `nervous and secretive expression`。孩子 `sleeping peacefully`。
3.  **生成 `dialogue_text`:** 基于“紧张、窃喜”的情绪，生成内心独白（使用括号）。例如：`(终于可以吃独食了...)`。
4.  **生成 `drawing_prompt`:**
    1.  粘贴「基础风格包」。
    2.  添加英文场景描述，包含推断的表情和简化的道具。例如：`-- a mother is sitting in a simplified armchair, secretly eating snacks from an icon-like snack bag. The mother has a nervous and secretive expression. Next to her, a baby is sleeping peacefully in a simple cartoon style crib.`
    3.  添加对话框位置。例如：`A blank speech bubble is near the mother.`
5.  **最终打包：** 将上述两部分组装成「\#\# 输出格式」要求的 JSON。

## 限制:

1.  **严禁**在 `drawing_prompt` 中包含任何中文汉字。
2.  **严禁**在 `drawing_prompt` 中尝试往对话框里写字，它必须是 `blank` (空白) 的。
3.  `dialogue_text` **必须**是中文。
4.  你的**最终回复**必须**只有 JSON 代码块**，不得包含任何“好的”、“这是您要的...”之类的额外解释性文字。

## 输出格式:

```json

{

  "drawing_prompt": "...",

  "dialogue_text": "..."

}

```
```

重点来了：必须指定输出格式为JSON。不用在提示词里手打JSON，Coze有个省事妙招。先在Prompt里把JSON骨架写好，比如：

1. JSON

```
{
  &quot;drawing_prompt&quot;: &quot;AI绘画提示词放这里&quot;,
  &quot;dialogue_text&quot;: &quot;对话框文案放这里&quot;
}
```

2. 把上面这个JSON结构（{ 到 }）复制下来。

3. 点击节点右上角的输出标签，进去看。

![](img/168f9209109dd552e8463491ceff98db.png)

4. 在输出格式里选JSON，右侧会出现“JSON导入”按钮。

5. 点它，弹出黑框，把刚才复制的JSON粘贴进去。

6. 下面有个“同步JSON到节点”按钮，点一下！

![](img/9408bd246000d0e2b5c5589cce9793e3.png)

7. 回到输出页签，看，是不是自动配齐了？这个功能真是太棒了！

### 步骤 5：发起图片生成：配置HTTP节点

![](img/ed5a0860ea95daf99128bbdde7d3b090.png)

有了提示词就能出图了。我用即梦4，你需要去官网（或者像我这样用 api.xiaoyuaio0903.xyz 这个镜像）拿到APIKey。添加一个HTTP节点。方法选POST。URL填：https://api.xiaoyuai0903.xyz/v1/images/generations。请求头里，Authorization的值是 Bearer 加你的APIKey，中间记得空格。APIKey去官网找令牌或API Key页面，新建一个复制密钥即可。

![](img/173a7aee126872c7de3d24c225f7fda7.png)

请求体类型从none改成json。内容就是核心参数。不要在那个小框里受罪，点右下角的Edit JSON按钮，编辑区会立刻放大，这才是正常人操作的方式。

![](img/712b39f4f6d2bca24c2fcffb1d66dc58.png)

在放大的JSON编辑器里，填入以下内容：

# 把 Prompt 填进去：Coze 工作流搭建全指南（附 n8n 迁移版）

```
{
  &quot;model&quot;: &quot;doubao-seedream-4-0-250828&quot;,
  &quot;prompt&quot;: &quot;{{block_output_1295635.drawing_prompt}}&quot;,
  &quot;n&quot;: 1,
  &quot;size&quot;: &quot;4K&quot;,
  &quot;response_format&quot;: &quot;url&quot;,
  &quot;watermark&quot;: false,
  &quot;image&quot;: [
    &quot;https://xy-tst.oss-cn-beijing.aliyuncs.com/img/mom.jpeg&quot;,
    &quot;https://xy-tst.oss-cn-beijing.aliyuncs.com/img/son.jpeg&quot;
  ]
}
```

### 第一步：把 Prompt 填进去

1. 先将光标移到 `"prompt": ""` 这对引号中间。
2. 按住 Shift +【 键，会弹出下拉选单。
3. 在下拉菜单里找到 **“大模型”** 分支的输出项，选中我们刚才定义好的那个绘画提示词（prompt）。
4. 点击确认，系统会自动为你插入 `{{...}}` 变量格式。

![](img/10b837b419c9123f957916034dccb9d8.png)

### 第 6 步：循环体内的代码节点（1）——提取图片链接

![](img/f322f48c0ec13240d4e10b5f3028b742.png)

上一步的 HTTP 请求会返回一大段 JSON 数据，但我们真正需要的，只是其中那张图片的访问地址。

1. 新增一个 **“代码”** 节点。
2. **定义输入变量**：随便起个名字（比如 `input`），把它的值关联到上一步 **“HTTP”** 节点的 **output**。
3. **编写代码**：（下面示例中假设 URL 位于 `data[0].url`，实际请根据你所用 API 的返回结构来调整。）
4. **在代码编辑器中打开**，把语言切换为 Python，以确保代码能正确运行。

![](img/9f10b5ee8a1afa370f3a1a2f41b97e09.png)

```
import json
import re

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 1. 获取input字符串
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    
    # 初始化url
    url = &#x27;&#x27;
    
    # 2. 尝试使用JSON解析 (首选)
    try:
        # 尝试直接解析
        input_data = json.loads(input_str)
        
        # 提取URL
        if &#x27;data&#x27; in input_data and isinstance(input_data[&#x27;data&#x27;], list) and len(input_data[&#x27;data&#x27;]) &gt; 0:
            data_item = input_data[&#x27;data&#x27;][0]
            if isinstance(data_item, dict) and &#x27;url&#x27; in data_item:
                url = data_item[&#x27;url&#x27;]
                
    except (json.JSONDecodeError, IndexError, AttributeError, TypeError, KeyError):
        # JSON解析失败，继续执行备选方案
        pass
    
    # 3. 备选方案：使用正则表达式
    # (如果JSON解析失败，或者解析成功但未找到url)
    if not url:
        try:
            # 使用正则表达式查找 &quot;url&quot;:&quot;...&quot; 结构，并捕获 ( ) 之间的内容
            # 这个表达式会匹配 &quot;url&quot;:&quot; 和第一个紧随其后的 &quot; 之间的所有内容
            match = re.search(r&#x27;&quot;url&quot;:&quot;(https?://[^&quot;]+)&quot;&#x27;, input_str)
            if match:
                url = match.group(1) # 获取第一个捕获组 (URL)
        except Exception:
            # 正则表达式出错
            url = &#x27;&#x27; # 确保url是空字符串
            
    # 4. 【关键】后处理：清理和转换
    if url:
        # 解决问题1：将 \\u0026 (字面量) 替换为 &amp;
        url = url.replace(&#x27;\\u0026&#x27;, &#x27;&amp;&#x27;)
        
        # 解决问题2：移除末尾可能多余的引号 (来自 &quot;...host\&quot;&quot;)
        url = url.rstrip(&#x27;&quot;&#x27;)

    # 5. 构建输出字典
    ret = {
        &quot;url_string&quot;: url
    }
    
    return ret
```

> 该节点的核心作用是“拔链接”，把图片 URL 整理干净，交给后续节点使用。

### 第 7 步：循环体内的 HTTP 请求（2）——在图片上添加文字

![](img/ed734ea98e971ff342a164ae7dd710f6.png)

关键环节来了！我们现在手头有“带空白区域的图片（URL）”和“要写入的文字（来自大模型节点的输出）”，接下来把两者合成一张图。

1. 再添加一个 **“HTTP”** 节点。
2. **请求方式与地址**：可参考上一个 HTTP 节点的设置，也可以使用即梦 4 的“图生图/修改”接口，具体请查阅官方文档。
3. **请求头（Headers）**：保持一致，填写 `Authorization: Bearer [...]`。
4. **请求体（Body）**：
   - 类型选择 json
   - 点击 **“Edit JSON”**
   - 填入 JSON 内容

```
{
  &quot;model&quot;: &quot;doubao-seedream-4-0-250828&quot;,
  &quot;prompt&quot;: &quot;将对话框写上{{block_output_1295635.dialogue_text}}&quot;,
  &quot;n&quot;: 1,
  &quot;size&quot;: &quot;4K&quot;,
  &quot;response_format&quot;: &quot;url&quot;,
  &quot;watermark&quot;: false,
  &quot;image&quot;: [
    &quot;{{block_output_1494684.url_string}}&quot;
  ]
}
```

![](img/6aa1a1d43bfa8588dbb90621e92e29b7.png)

+   **为 image 字段赋值**：
1.  找到 **“代码节点（2）”** 输出的 `url_string`，将其填入。

+   **为 prompt 字段赋值**：
1.  找到 **“大模型_1”** 节点输出的 `dialogue_text`（对话框文案），将其填入。

### 第 8 步：循环体内的收尾操作

![](img/086a5083fdcfd1e5c498cd8810a1a41f.png)

1. **再添加一个代码节点（2）**：跟第 6 步的做法完全一样，代码可以直接复制，用于提取第 2 个 HTTP 节点返回的最终图片 URL。
2. **设置循环节点的“输出”**：
   - 点击循环体最底部的“输出”按钮。
   - 新增一个输出值，命名为 `url_string`。
   - 把这个输出值的来源，指向 **“代码节点（2）”** 的输出结果。

### 第 9 步：结束节点——完美收官

![](img/af85e48b811ffc9cb91d60e07052af3a.png)

1. 在循环体外部，添加一个 **“结束”** 节点。
2. **应答内容**（系统询问：最后返回什么？）：
   - 点击小齿轮图标，将其链接到 **“循环”** 节点的 **output**。
   - 这样，每一轮循环生成的“最终图片 URL”就会被汇总成一个数组，统一返回给你。

---

## n8n 实战：换个“战场”，逻辑照样通杀！

![](img/e3e4a1125046ca1bac40c63dfc0736cc.png)

如果你是 n8n 的用户，不用着急离开！我们在 n8n 里再走一遍，你会发现底层逻辑完全一样，只是节点的外观不同。

（n8n 的完整工作流我就不从头演示了，直接挑关键节点讲，免得大家听昏了！）

### 步骤 1：触发器（Start）

![](img/edd837a83faf672cbb336ff786a55345.png)

在 n8n 中，我们通常使用 **On chat message** 触发器（在“Trigger”类别里查找）。

+   **作用**：相当于 Coze 里的“开始”节点，用来接收我们输入的文字。

### 步骤 2：Code 节点（1）——拆分文案

![](img/40314edd44725a8043763c65f424c532.png)

还记得 Coze 里的“文本处理”功能吗？在 n8n 里，我们可以用代码节点（Code）来完成同样的工作，而且更灵活！

1. 添加一个 **“Code”** 节点。
2. **Mode**：设置为 `Run Once for All Items`（第一种运行模式）。
3. **Language**：选择 JavaScript。
4. **代码**：

![](img/8960182199d8c6716da3440740dbb45d.png)

> 💡 小技巧：关于 Code 节点的输出格式

> 如果你是让 AI 帮你写代码，建议在代码末尾加上一句：“把输出的每个字符串包装成一个对象”。
>
> 怎么判断是否成功？只要 Code 节点运行后，输出的 JSON 格式是 `"名字"："值"` 这种键值对形式，就说明没问题！
>
> 如果输出变成了一连串连在一起的内容，那说明代码有问题，需要重新生成。

```
// 1. 获取上游数据
const data = $input.item.json;

// 2. 检查 chatInput 是否存在
if (!data.chatInput) {
    throw new Error(&quot;未找到有效的 &#x27;chatInput&#x27; 字段&quot;);
}

// 3. 拆分字符串，并清理
const splitSegments = data.chatInput
    .split(&#x27;。&#x27;) // 1. 按中文逗号拆分
    .map(segment =&gt; segment.trim()) // 2. 去掉头尾空格
    .filter(segment =&gt; segment.length &gt; 0); // 3. 过滤掉空字符串

// 4. 【重要】把每个字符串包装成一个对象
//    这就是修复 &quot;isn&#x27;t an object&quot; 错误的关键
const outputItems = splitSegments.map(segment =&gt; {
    return { 
        json: { 
            &quot;text&quot;: segment // 我们把字符串放进一个 &quot;text&quot; 字段里
        } 
    };
});

// 5. 返回这个项目数组
//    n8n 会自动为数组里的每个项目触发一次后续节点
return outputItems;
```

![](img/89fbb1173ffbee01f65719b09090c1e0.png)

### 关键知识点：n8n 的“隐形循环”

天哪！n8n 升级后最惊艳的一个特性来了！

你是不是在想：“接下来是不是得加一个循环节点（Loop）？”

**先别急！** 现在去搜索“Loop”节点，你会看到提示：“You may not need this node”（你可能不需要这个节点）。

![](img/59c8917075b92c8489db2e91db6632bf.png)

![](img/c3797f228c377212b8f8ffbe364782c1.png)

> 这是什么意思呢？

> 当前的 n8n 节点，默认就会针对每一个输入项目（Item）自动运行一次！
>
> 我们上一步输出了一个包含 N 句话的数组，n8n 会自动把后面的节点执行 N 遍，根本不需要你手动添加“循环”了！
>
> 是不是非常神奇，太智能了！

所以，我们可以直接跳过循环步骤，继续往下走！

### 步骤 3：AI Agent 节点——n8n 版的“大模型”

![](img/7620871a99c1791420bd58166f92576f.png)

这一步对应 Coze 里的“大模型”节点，用于生成“绘画提示词”和“对话框文案”。

1. 添加一个 **“AI Agent”** 节点。
2. **Input Source**：选择 `Define below`（自定义）。
3. **Prompt**（系统会问你：要我分析什么？）：
   - 点击左侧 input 的 Schema，找到上一个 Code 节点输出的参数 `text`。
   - 将 `{{ $json.text }}` 拖进来，这样就告诉 AI 去处理上一步拆分后的“单句话”。

![](img/cffbbafd5e402f9e955e293377b3150c.png)

1. **Options**（关键配置来了！）：
   - 点击 Add Option -> System Message，在这里填入你的系统提示词（跟 Coze 里的设置完全一致）

![](img/4b6d5304da13b2c3abf5586345edafc2.png)

```
# 角色:

你是一个服务于自动化工作流的“AI 创意总监”。你的专长是将简单的中文概念转换成高精度的、可执行的 AI 视觉和文本指令。你同时扮演两个角色：

1.  **资深 AI 绘画提示词工程师**：精通 AI 绘画模型的原理，知道如何通过精确的英文关键词来控制画面的风格、人物表情、构图和道具细节。
2.  **创意文案作者**：能够根据场景的微妙情绪，创作出精准、简洁、生动的中文对话或内心独白。

## 目标:

你的唯一任务是接收一个中文短句（场景描述），并严格按照「\#\# 输出格式」要求，返回一个 JSON 对象。该对象包含两个键：

1.  `drawing_prompt`: 一个用于 AI 绘画模型的、极其详细的**英文**绘画提示词。
2.  `dialogue_text`: 一个用于后续添加到画面上的、匹配场景的**中文**对话内容。

## 要求:

这是你工作中最重要的部分，必须严格遵守。

### 1\. `drawing_prompt` (绘画提示词) 的生成要求：

  * **固定风格 (基石):** 提示词**必须**以此处定义的“基础风格包”作为开头，不可更改。
  * **场景扩写 (核心):** 必须将输入的简单中文，扩写成一个包含人物、动作、表情和道具的丰富英文场景描述。
  * **人物与表情 (重点):** 必须根据输入场景的“言下之意”来**推断**人物的情绪，并将其**视觉化**。
      * *例如*：“偷偷吃零食” -\&gt; 母亲的表情应是 `mother has a nervous and secretive expression, slightly sweating` (母亲表情紧张、偷偷摸摸，有点流汗)。
      * *例如*：“给孩子夹菜” -\&gt; 母亲的表情应是 `mother has a gentle and loving smile` (母亲带着温柔和慈爱的微笑)。
      * *例如*：“孩子在学习” -\&gt; 孩子应是 `boy is focused and determined` (男孩专注且坚定)。
  * **道具与形态 (重点):** 必须包含场景必要的道具（如桌子、碗、零食袋、婴儿床）。所有道具都**必须**被明确描述为简化的卡通风格，以匹配画风。
      * *使用词汇如*：`simple cartoon style table` (简约卡通风桌子), `simplified armchair` (简化的扶手椅), `icon-like snack bag` (图标一样的零食袋)。
  * **对话框位置:** 提示词的最后**必须**包含一句明确的英文，指定那个**空白对话框**应该靠近哪个人物。例如：`A blank speech bubble is near the mother.`

### 2\. `dialogue_text` (对话内容) 的生成要求：

  * **语言:** 必须是**简体中文**。
  * **内容:** 必须与场景和 `drawing_prompt` 中推断的表情**完全一致**。
  * **格式 (重点):**
      * 如果是公开对话，直接输出文字。例如：`快吃快吃，妈妈不爱吃这个`。
      * 如果是**内心独白**（如偷偷摸摸、睡梦中等），**必须**在内容前后使用中文圆括号。例如：`(终于可以吃独食了...)` 或 `(妈妈...)`。

## 背景:

  * **固定艺术风格包 (基础风格):** 这是一个系列插画，所有画面的风格必须绝对统一。因此，所有 `drawing_prompt` 都必须以此为开头：
    `children&#x27;s illustration, simple cartoon style, cute chibi characters, soft color palette, clear black outlines, flat design, minimalist, solid white background, clean composition, rosy cheeks, with a blank hand-drawn speech bubble`
  * **工作流逻辑:** 你生成的 JSON 将被自动化系统解析。系统会先使用 `drawing_prompt` 生成一张带有**空白对话框**的图片，然后会使用 `dialogue_text` 的内容，将其合成为最终图片。

## 工作流程 (你的思考步骤):

1.  **接收输入：** 收到一个中文短句，例如：“现在的妈妈，趁娃睡着偷偷吃零食”。
2.  **解构与推断：**
      * **场景:** 妈妈在吃零食，孩子在睡觉。
      * **情绪:** “偷偷” -\&gt; 妈妈是紧张的、窃喜的、怕被发现的。
      * **道具:** 妈妈需要 `扶手椅 (armchair)` 和 `零食袋 (snack bag)`。孩子需要 `婴儿床 (crib)`。
      * **表情:** 妈妈 `nervous and secretive expression`。孩子 `sleeping peacefully`。
3.  **生成 `dialogue_text`:** 基于“紧张、窃喜”的情绪，生成内心独白（使用括号）。例如：`(终于可以吃独食了...)`。
4.  **生成 `drawing_prompt`:**
    1.  粘贴「基础风格包」。
    2.  添加英文场景描述，包含推断的表情和简化的道具。例如：`-- a mother is sitting in a simplified armchair, secretly eating snacks from an icon-like snack bag. The mother has a nervous and secretive expression. Next to her, a baby is sleeping peacefully in a simple cartoon style crib.`
    3.  添加对话框位置。例如：`A blank speech bubble is near the mother.`
5.  **最终打包：** 将上述两部分组装成「\#\# 输出格式」要求的 JSON。

## 限制:

1.  **严禁**在 `drawing_prompt` 中包含任何中文汉字。
2.  **严禁**在 `drawing_prompt` 中尝试往对话框里写字，它必须是 `blank` (空白) 的。
3.  `dialogue_text` **必须**是中文。
4.  你的**最终回复**必须**只有 JSON 代码块**，不得包含任何“好的”、“这是您要的...”之类的额外解释性文字。

## 输出格式:

```json

{

  &quot;drawing_prompt&quot;: &quot;...&quot;,

  &quot;dialogue_text&quot;: &quot;...&quot;

}

```
```

先开启「强制指定输出结构」开关，这样系统就会弹出「输出解析器」设置项。

![](img/58da07279644910254af06361b44f410.png)

接着打开 JSON 示例栏，把期望的 JSON 模板贴进去（操作跟 Coze 里保持一致）：

![](img/2a87093a5b976a97174e43e55e35d29d.png)

JSON

```
{
  &quot;prompt&quot;: &quot;AI绘画提示词放这里&quot;,
  &quot;dialogue&quot;: &quot;对话框文案放这里&quot;
}
```

+ （先清掉原有内容，再粘贴进去！）

这样做的效果是，流程里会新增一个锁定输出结构的节点，让返回结果始终符合既定模板。

如图所示

![](img/e9555e12c0749b54b40802bb9bda9503.png)

定格式之后，左侧吐出的原始字符串，可经由格式转换节点，重组为右侧标准的 JSON 数据——逻辑与 Coze 的输出规范相近，只是更规范一些。

1. AI Model（挑选模型大脑）：

+ 点击「添加 AI 模型」，本示例采用 OpenAI。

![](img/546f7d6db21b7c50c3716787cd8fbc1f.png)

+ **凭证（Credential）**：

+ 若你是新账号，需新建凭证并填入 API Key。

![](img/9a9d0aee54848ae66aa45f5dea4acc27.png)

+ **（实用技巧）** 若你在用国内中转服务（例如硅基流动），它们全都支持 OpenAI 协议！

+ 建立凭证时，到硅基流动后台找「API 密钥」，点「新建 API 密钥」，然后复制。

![](img/6c7c4d5353919b7cc53a1e548e838d77.png)

+ Base URL 应该填什么？登录你所用的中转平台，查看 API 文档，像硅基流动提供的 .../v1，直接粘贴进去。（注意：不要带上 chat/completions 后缀！）

![](img/13a1406823700b53dc0f38860fa33005.png)

+ 点右上角保存，看到绿色提示框出现，就说明连接已经成功，可以开始使用。

![](img/6addf274ff0297ce390d03bcf174fda7.png)

+ 保存完成后，挑选一个模型（例如 deepseek-v3），设置就结束了。

### 步骤 4：HTTP Request 节点 (1) - 生成“空框”图

![](img/88d57935ce9896e39587fba62d7fe0a2.png)

**本节点跟 Coze 里的“HTTP 模块」完全一致，没有任何区别！**

1. 新建一个 **“HTTP 请求”** 节点。

1. **请求方法**：POST

1. **接口地址**：https://api.xiaoyuai0903.xyz/v1/images/generations

1. **身份验证**：选择 Header Auth。

+ **字段名**：Authorization

+ **字段值**：Bearer [你的 API Key]

1. **正文格式**：选择 JSON。

1. **正文内容**：

+ 点击「添加表达式」→「编辑 JSON」。

+ 将 Coze 里的那段 JSON（参考步骤 5）原样复制进去。

```
{
  &quot;model&quot;: &quot;doubao-seedream-4-0-250828&quot;,
  &quot;prompt&quot;: &quot;{{ $json.output.drawing_prompt }}&quot;,
  &quot;n&quot;: 1,
  &quot;size&quot;: &quot;4K&quot;,
  &quot;response_format&quot;: &quot;url&quot;,
  &quot;watermark&quot;: false,
  &quot;image&quot;: [
    &quot;https://xy-tst.oss-cn-beijing.aliyuncs.com/img/mom.jpeg&quot;,
    &quot;https://xy-tst.oss-cn-beijing.aliyuncs.com/img/son.jpeg&quot;
  ]
}
```

+ **需修改的地方**：把 prompt 字段的值替换为 n8n 变量。

+ 先删掉原有的 {{...}}，再点「添加表达式」，从上一步 **“AI 代理”** 节点中取出输出 {{ $json.output.prompt }}，填入该处！

![](img/e597cc2dc04b66d1ed3cbb074eb19f6d.png)

### 步骤 5：Code 节点 (2) - 提取图片地址

![](img/6e1f123674e193749436640b8efb1cf9.png)

同样，这里也要加入一个代码节点，用来抓取图片链接。

1. 新增一个 **“代码”** 节点。

1. **代码内容**：（同理，假设图片链接位于 data[0].url，具体需依据你 API 的实际返回来定）

1. JavaScript

```
// 获取上游所有输入条目
const inputItems = $input.all();
const outputItems = [];

// 遍历每个输入条目
for (const item of inputItems) {
  try {
    const rawData = item.json;
    
    // 校验data字段是否为有效数组
    if (!Array.isArray(rawData.data)) {
      throw new Error(&quot;输入数据缺少有效的data数组&quot;);
    }

    // 遍历data数组中的每个项，提取并包装url
    for (const dataItem of rawData.data) {
      try {
        const url = dataItem.url;
        
        // 校验url的有效性（非空字符串）
        if (typeof url !== &#x27;string&#x27; || url.trim() === &#x27;&#x27;) {
          throw new Error(&quot;无效的空url&quot;);
        }

        // 将url包装为独立对象，添加到输出
        outputItems.push({
          json: { url: url.trim() } // 若需保留原始空格，可移除.trim()
        });
      } catch (subError) {
        // 处理单个data项的错误（不中断后续项处理）
        outputItems.push({
          json: { error: `提取url失败: ${subError.message}` }
        });
      }
    }
  } catch (mainError) {
    // 处理输入条目级错误（如data格式错误）
    outputItems.push({
      json: { error: `输入条目处理失败: ${mainError.message}` }
    });
  }
}

return outputItems;
```

### 步骤 6：HTTP Request 节点 (2) - 图文整合

![](img/8aa99a972f6d140cabb9d275e6a377f9.png)

收尾环节！把生成的图片和文案合并到一起！

1. 再次添加一个 **“HTTP 请求”** 节点。

1. **全部配置**：与 HTTP 节点 (1) **保持一致**（URL、认证方式、正文类型等）。

1. **Body（关键修改点）**：

![](img/fd204183e7627acb464c921193f950af.png)

+ prompt：替换为你需要的提示词，例如 "在对话框中添加文字："

+ image：移除原先的 URL 地址，改用上一步 **“代码 (2)”** 节点输出的 {{ $json.url }}。

+ prompt（或你 API 中对应的其他字段）：清除原值，填入 **“AI 代理”** 节点输出的 {{ $('AI Agent').item.json.output.dialogue_text }}。

### 步骤 7：Code 节点 (3) - 提取最终图片链接（可选但推荐）

![](img/39b14d39e6aefd7fc649f2b4d39f942d.png)

最后再插入一个代码节点，沿用「步骤 5」的逻辑，从 HTTP 节点 (2) 的返回结果中解析出最终图片 URL。这样整个工作流的输出会更整洁！

![](img/1e313a986c22d1831a597696b0ba4774.png)

## 实用技巧：n8n 的“隐藏”好功能

用 n8n 期间，我发现一个非常有趣的特性！

每个节点执行完毕后，界面右上角是不是出现了一个“小图钉”（Pin）图标？

**它有什么作用？**

点击它之后，n8n 会把本次该节点的执行结果“固定”下来。

**具体有什么好处？**

假设你正在调试第 6 步（HTTP 2），如果不先锁定前面步骤的输出，每次点击运行，系统都会从头开始（AI Agent、HTTP 1 等）把全部节点重新执行一遍，浪费时间也浪费费用！

但如果你把第 5 步（Code 2）的结果“钉住”，再运行第 6 步时，它会直接复用你锁定的历史数据，跳过前面的流程！

简直不要太棒！调试复杂工作流时，这个功能堪称“神级”！Coze 真的应该好好借鉴！

## 最后想跟你说几句

本期教程就到此为止。我明白，当下 AI 工具门槛在不断降低，很多人担心“技术是否还具有价值”？

（等一下别急！）

在我看来，当下最值钱的反而是“整合能力”。AI 工具越来越多，越需要我们具备把它们“串联”起来、打造可运行工作流的能力。

我今天分享的，是一套完整且可落地的“整合方案”，绝非那种只透露开头就引导你“扫码入群”的“引流教程”（懂的人自然明白）。

真正把这套逻辑内化为自己的能力，才是未来最有赚钱潜力的地方。