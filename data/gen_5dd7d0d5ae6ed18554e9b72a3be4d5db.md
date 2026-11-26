# 用N8N搭建可商业化的公众号垂直号工作流

> 作者：龙哥，N8N/RPA/AI智能体实战教练，专注AI技术降本增效，线下开展过数十期提效实操培训。

> 《N8N新手入门指南》已帮助上万名学员快速上手N8N。

本文将拆解一套N8N公众号垂直号工作流，重点攻克知识库对接、图文自动混排、IP白名单限制三大核心难题。

## 旧作回顾

两个月前，我曾发布过《用N8N把公众号内容创作并发布至草稿箱的流程搭建指南》，并在社群中同步分享。部分同学据此搭建了个人公众号流程，但大多仅停留在“炫技”层面，未能真正转化为商业价值。

经过一段时间优化，我重新打磨了这套公众号自动化流程，今天完整开放给大家。

### 之前的Demo版公众号流程

旧版本仅是一个演示Demo，几乎没有人用于实际发稿，各项指标都不尽如人意。

[PRE0]

《N8N一键生成公众号文章.mov》（演示链接）

尽管如此，这只是个初步Demo，距离商用还有一段距离。我对其进行了升级，现在已经可以用于实际商业场景。本文重点解决了以下三个问题：

- **突破IP白名单限制**：很多用户为公众号节点手动配置IP白名单，但IP地址经常变动，导致流程不稳定。我引入第三方接口，彻底绕开白名单，确保公众号发布稳定可靠。
- **实现图文自动混排**：目前市面上可见的大多数N8N公众号流程都是纯文字输出，文中无法自动嵌入图片，或者需要人工干预插图。本流程实现了图片的自动插入与文字排版的自动结合。
- **对接外部知识库**：很多用户未曾考虑接入知识库。我参照行业头部公众号，采集多篇十万阅读量爆文并进行学习建库，打造对标账号，创作质量明显提升。

### 升级后的商业级公众号流程

新版流程已具备商用水准。

[PRE1]

《完整版——公众号知识库工作流演示》（演示链接）

## 工作流整体架构

[PRE2]

## 流程逐节拆解

下面我将逐步拆解这套工作流，助你按照SOP落地实操。前提是你已具备基础的N8N操作经验。

### 节点一：接收聊天消息

在右侧搜索框输入“Chat Trigger”，即可添加该节点。

[PRE3]

之所以选用这个节点，是因为我只需传递一个参数，操作更简洁。你可以根据实际需求自由增减节点。

### 节点二：数据缓冲处理

#### 添加“Edit Fields”节点

[PRE4]

#### 节点参数说明

该节点包含3个字段：

**工作流ID**：用于调用Coze工作流从知识库抓取内容。如果你暂时不打算接入知识库，此项可跳过。

**内容提示**：填入爆款写作相关的背景信息。

**系统提示词**：提示词已固定编写。理由是“一个爆款即一个工作流”。我在生成指令中预设了4个图片占位符《图片》，以便后续插入图片，完成图文混排效果。

[PRE5]

[PRE6]

### 节点三：调用知识库

> 说明：接入知识库并非强制要求。如果你觉得繁琐或尚不熟悉，可以先不接入，因为知识库配置本身较为复杂。

> 本文侧重讲解N8N公众号流程的搭建思路，暂不展开知识库细节。如有需求，我会另文详细说明。

为何选择对接Coze知识库？

一方面，我只需提取爆款素材，对安全性要求不高；另一方面，后续在Coze后台添加知识库内容，管理分离更为便捷。

本逻辑的核心是通过API直接调用Coze工作流，读取知识库中的内容，此处不再赘述。

#### 添加HTTP Request节点

在主界面右侧搜索框输入：HTTP Request

[PRE7]

#### 导入Coze工作流API数据

##### 准备API参数

首先访问页面：https://www.coze.cn/open/playground/workflow_run

- 输入Token
- 输入工作流ID
- 输入该工作流所需的参数
- 运行成功后，复制cURL命令内容

[PRE8]

复制cURL内容后，点击“import cURL”按钮，导入至如下界面：

[PRE9]

[PRE10]

### 节点四：JavaScript代码处理

#### 添加Code节点

添加此节点的目的是提取前一节点返回的answer内容（即Coze工作流调用知识库后得到的结果）。这些内容在Coze中已通过大模型进行过整理。

[PRE11]

##### 代码内容

[PRE12]

### 节点五：大模型中转

此处我使用的是问问API中转站。市面上中转站众多，你可以根据自身情况选择。

接入方法可参考：

[手把手教你搭建商业级N8N公众号垂直小号工作流](https://svox0dxsvym.feishu.cn/wiki/HzIQwlmOkieJXwka5KCcnN0Gnlc#share-ItTZdsCqpouAD3x2n42cZFdLnsc)

#### 添加HTTP Request节点

[PRE13]

[PRE14]

### 节点六：数据字段拆分

需要将上一节点产生的数据拆分为三个独立字段：newTitle、newContent、new_img_prompt。

#### 添加Code节点，语言选Python

[PRE15]

##### 代码

[PRE16]json\n(.*?)\n[PRE17]

### 节点七：Markdown转HTML

#### 将Markdown格式文章转换为HTML格式

添加一个Code节点，语言选择JavaScript。

[PRE18]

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