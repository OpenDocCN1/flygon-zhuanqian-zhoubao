# 10w+“育儿”爆款！Coze vs n8n 工作流保姆级复现（附完整源码）

> 来源：[https://ocnh25sxi8ai.feishu.cn/docx/XewHdYJDaoK5d7xEdUTcVGJwnac](https://ocnh25sxi8ai.feishu.cn/docx/XewHdYJDaoK5d7xEdUTcVGJwnac)

哎，我的朋友，你是不是也在吭哧吭哧做漫画，结果流量根本没法看？（别开腔，我知道你就是！）

凭良心说话，现在的漫画赛道，什么职场、明星、星座……早就卷成麻花了！

**预计阅读时间：8 分钟**

但是，我挖到了一个宝藏赛道——**育儿漫画**！

你敢信吗？我随手一搜，“八天前的就阅读10万加”，“**三个月前的也10万加”！这流量，简直了！这不就**是咱们聊过的“追热点”营销策略的完美案例吗？育儿赛道就是那个值得深挖的‘热点’！

所以我感觉，育儿这个赛道现在还是一片蓝海，简直太好“干”了！

![](img/cb59e92a5c9be43745c363c6d7c88831.png)

![](img/f8c9c7c7cf7a7b4df8edbbf0e57a4ccb.png)

**所以我就**在想，咱们能不能搞一个工作流，把这种带对话框的图片和文案，一键生成？！

以前的妈妈，好吃的留给孩子吃自己不舍得吃

![](img/8c73e51eea28d1c5ba3f299519f68178.png)

**现在的妈妈，趁娃睡着偷偷吃零食**

![](img/d4d962ab5b217ab64b850ae5db1ea2f6.png)

你猜怎么着？我还真给它做出来了！而**且，为了让你们看**得过瘾**，我做了两个版**本：Coze 工作流 和 n8n 工作流。

**coze工作流**

![](img/ea914a6ed46c8043a49ab3a7eed69417.png)

**n8n工作流**

![](img/b039c32a99a2cb5fa97093f16aaa5bcd.png)

这篇教程，我就手把手、保姆级地带你A/B对比，看看这两个平台是怎么实现同一个牛X案例的！相信我，小白也能做出10w+爆款！

##  关键知识点：开工前，你必须搞懂的“三步法”逻辑

先别急着上手！在开始搭工作流之前，你必须先搞懂咱们的核心逻辑。

为啥要先说这个？因为AI绘画有个天坑：它对中文的字幕添加效果，非常不友好！

你如果常规操作，先生成图片，再跑到画布里去打字，你会发现那个对话框的位置千奇百怪，你根本对不上！

所以，我的方法（快夸我！）是反过来的，总共分三步：

1.  **第一步：文案拆分**

+   我们输入一句话（比如：“以前的妈妈：好的都给孩子；现在的妈妈：跟孩子抢吃的”）。

+   让大模型（LLM）把这句话**同时生成两个东西**：

1.  **AI绘画提示词**（用来画图的）

1.  **对话框文案**（用来最后印在图上的）

![](img/acf2c4cbcfa7cdfd1bfa4b4ce2fc68f5.png)

1.  **第二步：生成“空”对话框图片**

+   拿着第一步生成的“AI绘画提示词”，去调用AI绘画（比如即梦4）。

+   **关键**：这个提示词里，必须包含“**生成一个对话框**”的指令。

+   这样，我们就得到了一张带了“空对话框”的图片。

![](img/c206276b854246faef51fc40cde16bb9.png)

1.  **第三步：图文结合（神来之笔）**

+   拿着第二步生成的“图片URL”，再加上第一步生成的“对话框文案”。

+   **再次**调用AI绘画（即梦4的图片修改功能）。

+   告诉它：“把这段文字，给我结结实实地印在（或替换）到这张图片的对话框里去！”

![](img/7aa5fca46f3f889ea57c698e1e7f255e.png)

看明白没？我们是**先画框，再印字**！这就完美解决AI画中文字的难题。

好，逻辑捋顺了，上实战！我们先从 Coze 开始！

##  Coze 实战：保姆级搭建“治愈系”漫画工作流

![](img/83bf7c79641666e883f5442c5a49e0d4.png)

### 步骤 1：开始节点

![](img/66ef1000a5fa8c3892115425e3dfeb1e.png)

**这个没啥好说**的，就是个开始。但为了方便咱后面测试，你得在“变量”那里添加一个变量。

### 步骤 2：文本处理节点

![](img/46e519637448f02ef3e689f154bf224d.png)

我们做工作流，肯定不能一次只处理一句话对吧？（那也太low了）。我们肯定是要喂给它一大段文案，让它咔咔咔全部分割成小句子，一句一句处理。

1.  在“开始”后面，添加一个 **“文本处理”** 节点。

1.  **在右边的“选择**应用”里，把默认的“字符串拼接”改成 “字符串分割”。

+   这就好比把一个大整体，分成了几个“小组”，让每个小组去执行任务。

1.  **分割符**：这里是重点。看你输入的文案是用什么隔开的。

+   比如我输入的文案是：“以前的妈妈拒绝跟孩子一起玩。现在的妈妈和孩子抢玩具玩。”

+   那这两句话是不是用 **“句号”** 隔开的？

+   **O**K，那就在“分割符”里填上一个 。 （中文句号）。

1.  你可以点一下“试运行”看看效果，是不是原来的一句话，在“输出”里变成了一个包含两句话的数组？这就对了！

### 步骤 3：循环节点 - 排好队，一个一个来

![](img/96651913328c00a2ad999a62fda0215b.png)

咱们上一步把文案分成了好几个“小组”（数组），那现在就需要一个东西去承接这些小组，让它们排队执行任务。

1.  添加一个 **“循环”** 节点。

1.  **循环类型**：选择 **“使用数组循环”**。

1.  **循环数组**（它问你：要循环哪个数组？）：

+   **点击右边的小**齿轮（变量**），直接链接**到上一步 “文本处理” 节点的 output。

+   （它可能会自动改名叫 input，别管它，就是那个意思）。

### 步骤 4：【循环体内】大模型

![](img/4a95d1c3731138200ebf1694520e3465.png)

**好，现在**进到了循环体内部。从这里开始，所有的操作都会对数组里的每一句话执行一遍。

我们的第一步，就是让AI帮我们生成“绘画提示词”和“对话框文案”。

1.  在循环体内，添加一个 **“大模型”** 节点。

1.  **模型**：我这里选的是 **“豆包-pro-1.6”**（你用别的也行，豆包便宜好用）。

1.  **输入的变量值**（它问你：要我分析哪句话？）：

+   这个巨重要！点小齿轮，链接到 **“循环节点”** 里的那个 **item**。

+   item 是啥意思？就是说，假如你有5句话进来了，它会先取“第1句”跑完整个循环体，再回来取“第2句”跑一遍，以此类推。这个 item 就是“当前正在处理的那句话”。

1.  系统提示词（System Prompt）：

+   告诉它它要干啥，提示词如下：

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

+   **最重要的**是告诉它输出格式，也就是 JSON！

> 💡 Pro-Tip: (小技巧) 怎么快速搞定JSON输出格式？

> 别傻乎乎地在 Prompt 里手打 JSON 格式了，Coze 有个宝藏功能！

1.  在你的 Prompt 里，先写好你的 JSON 结构，比如：

1.  JSON

```
{
  &quot;drawing_prompt&quot;: &quot;AI绘画提示词放这里&quot;,
  &quot;dialogue_text&quot;: &quot;对话框文案放这里&quot;
}
```

1.  **复制** 上面这个 JSON 结构（{ 到 }）。

1.  看到节点右上角的 **“输出”** 页签了吗？点进去！

![](img/168f9209109dd552e8463491ceff98db.png)

1.  **在“输出格式”里**选“JSON”，然后你会看到右边有个 “JSON导入” 的按钮。

1.  点它！会弹出一个黑框。把你刚复制的 JSON 粘贴进去。

1.  最绝的是，它下面有个按钮叫 **“同步JSON到节点”**！点它！

![](img/9408bd246000d0e2b5c5589cce9793e3.png)

1.  你再看你的“输出”页签，是不是自动帮你配齐了？我的天，这功能太爽了！

### 步骤 5：【循环体内】HTTP 请求 (1) - 生成带“空框”的图

![](img/ed5a0860ea95daf99128bbdde7d3b090.png)

现在我们有“绘画提示词”了，该去画图了。这里我用的是即梦4，你需要去它官网（我这里用的是 api.xiaoyuaio0903.xyz 这个壳，你们用官网的也一样）拿APIKey。

1.  添加一个 **“HTTP”** 节点。

1.  **方法 (Method)**：POST

1.  **URL**：填你的API地址：https://api.xiaoyuai0903.xyz/v1/images/generations

1.  **请求头 (Headers)**：

+   Authorization：值是 Bearer [这里换成你的APIKey]。（注意 Bearer 后面有个空格！）

+   （APIKey 怎么拿？去它们网站，找“令牌”或“API Key”，添加一个，复制那个密钥就完事了。）

![](img/173a7aee126872c7de3d24c225f7fda7.png)

1.  **请求体 (Body)**：

+   **类型**：从 none 改成 **json**。

+   **内容**：这个就是最关键的参数了。

> 💡 Pro-Tip: (小技巧) 别在小框里受罪！

> **那个 JSON 小框太**反人类了！看到它右下角的 “Edit JSON” 按钮了吗？点它！瞬间放大，这才是人用的！

![](img/712b39f4f6d2bca24c2fcffb1d66dc58.png)

>

+   在放大的 JSON 编辑器里，填入以下内容：

+   JSON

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

+   **给 ****prompt**** 赋值**：

1.  把光标定位到 "prompt": "" 的两个引号中间。

1.  按住shift+【 键就会出现下拉菜单。

1.  点开它，找到 **“大模型”**** 节点的输出**，选择我们刚才定义的那个 prompt（AI绘画提示词）。

1.  点一下，它就自动帮你插入 {{...}} 变量了。

![](img/10b837b419c9123f957916034dccb9d8.png)

### 步骤 6：【循环体内】代码节点 (1) - 扒链接

![](img/f322f48c0ec13240d4e10b5f3028b742.png)

上一步的 HTTP 请求会返回一大堆 JSON，但我们只想要里面那张图片的 URL。

1.  添加一个 **“代码”** 节点。

1.  **输入变量**：点一下，随便起个名，比如 input，然后把它的值链接到上一步 **“HTTP”** 节点的 **output**。

1.  **代码**：(这里假设它返回的 URL 在 data[0].url 里，你得根据你API的实际返回值修改)

1.  **点击代码右边的“在IDE中编辑” 将**语言切换成python 这样才能适配代码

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

+   **作用**：这个节点就是为了“扒链接”，把图片的URL干净地交给下一个节点用。

### 步骤 7：【循环体内】HTTP 请求 (2) - 往图上印字！

![](img/ed734ea98e971ff342a164ae7dd710f6.png)

最关键的一步来了！我们现在有“带空框的图”(URL)，也有“要写的字”(大模型节点的输出)，把它们合体！

1.  再添加一个 **“HTTP”** 节点。

1.  **方法** 和 **URL**：跟上一个 HTTP 节点一样（或者用即梦4的“图生图/修改”API，看文档）。

1.  **请求头 (Headers)**：一样，Authorization: Bearer [...]。

1.  **请求体 (Body)**：

+   **类型**：json

+   点 **“Edit JSON”**

+   **内容**：

1.  JSON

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

+   **给**** image**** 赋值**：

1.  找到 **“代码节点(2)”** 的输出 url_string，把它插进去。

+   **给 ****prompt ****赋值**：

1.  找到 **“大模型_1”** 节点的输出，选择那个 dialogue_text（对话框文案），把它插进去。

### 步骤 8：【循环体内】收尾工作

![](img/086a5083fdcfd1e5c498cd8810a1a41f.png)

1.  **代码节点 (2)**：**再加一个代码节**点，跟步骤6一样(代码都是一模一样的，复制一下就行)，用来扒这个 HTTP(2) 节点返回的最终图片URL。

1.  **循环节点的“输出”**：

![](img/af85e48b811ffc9cb91d60e07052af3a.png)

+   点一下循环体最下面的那个“输出”。

+   添加一个输出值，比如叫 url_string。

+   把它的值，链接到 **“代码节点(2)”** 的输出上。

### 步骤 9：结束节点 - 完美收工

![](img/e3e4a1125046ca1bac40c63dfc0736cc.png)

1.  在循环体外面，添加一个 **“结束”** 节点。

1.  **应答内容**（它问你：最后要返回啥？）：

+   点小齿轮，链接到 **“循环”** 节点的 **output**。

+   这样，它就会把每一次循环生成的“最终图片URL”汇总成一个数组，一起返回给你！

---

##  n8n 实战：换个“战场”，逻辑照样通杀！

![](img/edd837a83faf672cbb336ff786a55345.png)

我的朋友，如果你是 n8n 的玩家，别急着走开！咱们用 n8n 再来一遍，你会发现，逻辑是完全一样的，只是“零件”长得不一样！

（n8n 的工作流我就不从头搭了，直接讲节点，不然你们都睡着了！）

### 步骤 1：触发器 (Start)

![](img/40314edd44725a8043763c65f424c532.png)

在 n8n 里，我们一般用 On chat message 这个触发器（在“Trigger”里找）。

+   **作用**：就跟 Coze 的“开始”节点一样，用来接收咱们输入的文案。

### 步骤 2：Code 节点 (1) - 拆分文案

![](img/8960182199d8c6716da3440740dbb45d.png)

还记得 Coze 里的“文本处理”吗？在 n8n 里，我们用代码节点（Code）来干这个活儿，更灵活！

1.  添加一个 **“Code”** 节点。

1.  **Mode**：改成 Run Once for All Items （第一个模式）。

1.  **Language**：JavaScript

1.  **代码**：

1.  JavaScript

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

> 💡 Pro-Tip: (小技巧) code节点的输出格式？

> 这里有一个小技巧，如果你是用ai帮你写的代码的话最后在后面加一句“把输出的每个字符串包装成一个对象”

> 怎么判断是否成功，只要你的code节点运行后出来的json格式是“名字”：“值”这样的就是成功了！

![](img/89fbb1173ffbee01f65719b09090c1e0.png)

> 如果是这种连在一起的这样的就说明你的这个有问题，需要重新生成。

![](img/59c8917075b92c8489db2e91db6632bf.png)

### 关键知识点：n8n 的“隐形循环”

我的天！n8n 现在升级后最绝的一个点来了！

你可能在想：“小鱼，咱们下一步是不是该加个循环节点（Loop）？”

**先别开腔！** 你现在去搜“Loop”节点，会发现它提示你：“You may not need this node”（你可能不需要这玩意儿）！

![](img/c3797f228c377212b8f8ffbe364782c1.png)

![](img/7620871a99c1791420bd58166f92576f.png)

> **这是什么意思呢？**

> 现在的 n8n 节点，默认就会自动为每一个输入的项目（Item）运行一次！

> 咱们上一步输出了一个包含 N 句话的数组，n8n 会自动把后面的节点执行 N 遍！根本不需要你手动加“循环”了！

> 妈呀，这是不是非常奇特！太智能了！

所以，我们直接跳过循环，进入下一步！

### 步骤 3：AI Agent 节点 - n8n 的“大模型”

![](img/cffbbafd5e402f9e955e293377b3150c.png)

这一步对标 Coze 的“大模型”节点，用来生成“绘画提示词”和“对话框文案”。

1.  添加一个 **“AI Agent”** 节点。

1.  **Input Source**：选 Define below（自定义）。

1.  **Prompt**（它问你：要我分析啥？）：

+   点击左边的input的Schema然后找到上一个code节点的输出的参数text。

+   把这个 {{ $json.text }} 拖进来。这就告诉它，处理上一步拆分后的“单句话”。

![](img/4b6d5304da13b2c3abf5586345edafc2.png)

1.  **Options**（关键配置来了！）：

+

+   点击 Add Option -> System Message，在这里填你的系统提示词（跟coze的一模一样）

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

+   Output Format（输出格式）：

+   勾选 Require Specific Output Format 后，这里会多出一个 Output Parser 选项。

![](img/58da07279644910254af06361b44f410.png)

+   点进去，在 JSON Example 里，把你想要的 JSON 格式粘贴进去（跟 Coze 里那个一样）：

![](img/2a87093a5b976a97174e43e55e35d29d.png)

+   JSON

```
{
  &quot;prompt&quot;: &quot;AI绘画提示词放这里&quot;,
  &quot;dialogue&quot;: &quot;对话框文案放这里&quot;
}
```

+   （记得把上面的内容清空再粘贴！）

+   作用就是会多出一个固定输出格式的节点，为了将输出的内容格式进行固定。

如图

![](img/e9555e12c0749b54b40802bb9bda9503.png)

因为固定好了输出格式，因此左边生成出来的一串字符串通过格式转换节点修改成右边的json格式的内容（其实就是跟coze的输出格式作用一样，但是这个正式一点）

1.  AI Model (选个AI大脑)：

+   点击 Add AI Model，这里我用的是 OpenAI。

![](img/546f7d6db21b7c50c3716787cd8fbc1f.png)

+   **Credential (凭证)**：

+   如果你是新用户，就创建新凭证，填 API Key。

![](img/9a9d0aee54848ae66aa45f5dea4acc27.png)

+   **（宝藏技巧）** 如果你用的是国内的“壳”，比如“硅基流动”这种，它们都是兼容 OpenAI 接口的！

+   创建凭证时，API Key 在硅基流动-------API密钥--------新建API密钥----------复制。

![](img/6c7c4d5353919b7cc53a1e548e838d77.png)

+   Base URL 填什么？去你的“壳”网站，找到 API 文档，比如硅基流动的 .../v1，把这个 .../v1 粘贴进去。（后面的 chat/completions 不要！）

![](img/13a1406823700b53dc0f38860fa33005.png)

+   点击右上角保存，当出现绿色框的时候就代表链接完毕可以进行使用了。

![](img/6addf274ff0297ce390d03bcf174fda7.png)

+   保存后，选择一个模型（比如 deepseek-v3），搞定！

### 步骤 4：HTTP Request 节点 (1) - 生成“空框”图

![](img/88d57935ce9896e39587fba62d7fe0a2.png)

**这个节点和** Coze 里的“HTTP 节点”一模一样！ 真的，一模一样！

1.  添加一个 **“HTTP Request”** 节点。

1.  **Method**：POST

1.  **URL**：https://api.xiaoyuai0903.xyz/v1/images/generations

1.  **Authentication**：选 Header Auth。

+   **Name**：Authorization

+   **Value**：Bearer [你的APIKey]

1.  Bod**y Co**ntent Type：选 JSON。

1.  **Body**：

+   点击 Add Expression -> Edit JSON。

+   **把 Coze** 里的那个 JSON（步骤5）直接复制过来。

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

+   **改动点**：把 prompt 的值，改成 n8n 的变量。

+   删除原来的 {{...}}，点击 Add Expression，找到上一步 **“AI Agent”** 节点的输出 {{ $json.output.prompt }}，插进去！

![](img/e597cc2dc04b66d1ed3cbb074eb19f6d.png)

### 步骤 5：Code 节点 (2) - 扒链接

![](img/6e1f123674e193749436640b8efb1cf9.png)

同样，我们需要一个代码节点来“扒链接”。

1.  添加一个 **“Code”** 节点。

1.  **代码**：(同样，假设 URL 在 data[0].url，你得看你 API 的实际返回！)

1.  JavaScript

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

### 步骤 6：HTTP Request 节点 (2) - 合体

![](img/8aa99a972f6d140cabb9d275e6a377f9.png)

最后一步！把图和文案合在一起！

1.  再添加一个 **“HTTP Request”** 节点。

1.  **所有配置**：跟 HTTP 节点 (1) **完全一样**（URL、Auth、Body Type...）。

1.  **Body (改动点)**：

![](img/fd204183e7627acb464c921193f950af.png)

+   prompt：改成你要的提示词，比如 "将对话框里的文字写上："

+   image**：删除原来的 URL**，插入上一步 “Code (2)” 节点的输出{{ $json.url }}。

+   prompt**(或你的API里对应**的字段)：删除原来的，插入 “AI Agent” 节点的输出 {{ $('AI Agent').item.json.output.dialogue_text }}。

### 步骤 7：Code 节点 (3) - 扒最终链接（可选但推荐）

![](img/39b14d39e6aefd7fc649f2b4d39f942d.png)

最后，再加一个 Code 节点，用和“步骤 5”一样的逻辑**，扒出来 HTT**P 节点 (2) 返回的最终图片 URL。这样你的工作流输出会非常干净！

---

##  Pro-Tip: n8n 玩家的“宝藏”技巧

我在用 n8n 的时候发现一个巨好玩的功能！

**你看到每个节点运行完，**右上角是不是有个 “小图钉” (Pin)？

![](img/1e313a986c22d1831a597696b0ba4774.png)

**这玩意儿是干啥的？**

**你点一下它，n8n 就会把**这个节点这一次的运行结果给“钉住”！

**有啥用？**

假**设你现在要调试第 **6 步（HTTP 2），如果你不“钉住”前面的结果，你每次点运行，它都会从头（AI Agent、HTTP 1...）把所有节点全跑一遍！又要花时间又要花钱！

但如果你把第 5 步（Code 2）的结果给“钉住”了，那你再去运行第 6 步时，它会直接调用你钉住的那个“历史数据”，而不会重新跑前面的流程！

我的天！这个功能对于调试复杂流程来说，简直是“神”！Coze 真的需要好好学学这一点！

## 我的一些“心里话”

好，教程到这就结束了。我知道，现在 AI 工具越来越简单，很多人会焦虑“技术是不是不值钱了？”

**（先别开**腔！）我反倒觉得，现在最值钱的是“整合” 的能力。AI 工具越多，越需要我们有能力把它们“串”在一起，变成一个能跑通的“工作流”。

我今天给你的，是一套完整的、跑得通的‘整合方案’，不是那种只给你看个开头就让你‘扫码进群’的‘引流教程’（你懂的！）。

把这套逻辑真正变成你自己的东西，这，才是我觉得以后最能赚钱的地方。