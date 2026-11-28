# 3分钟出片！n8n+Coze复刻老纪先生漫画全攻略

大家好，我是后端小肥肠！还在羡慕老纪先生那些10万+的漫画吗？今天带来一个 n8n + Coze 的全新实战：全自动复刻老纪风格漫画。你只需要丢一个标题，AI就包办文案生成和作画，几分钟之内，神韵十足的漫画就直接躺在你的公众号草稿箱里。

前阵子基于 Coze 和 n8n 做的养生漫画自动化流水线收到了很多好评，不少社群朋友问能不能做出老纪先生那种味道，我的答案是肯定的。我花了半天时间搭建好了这套流程：

[PRE0]

使用起来非常简单，只需点击底部的【执行工作流】按钮，在弹出的表单中填写**文章标题**和需要生成的**图片数量**。

[PRE1]

等待大约3分钟，老纪先生同款漫画就会出现在我们的草稿箱中。

[PRE2]

[PRE3]

[PRE4]

下面开始正式的工作流搭建教程，文末还会附上老纪先生同款的AI绘画提示词，感兴趣的朋友赶紧收藏并跟着操作。

## 事前准备

本方案的图片生成依托通义万相2.5 MCP Server，需要先在阿里云百炼平台开通相应服务。

通义万相2.5-图像视频生成开通地址：  
https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.7f477980N1ex6P&tab=mcp#/mcp-market/detail/Wan25Media

## 工作流搭建步骤

完整的工作流如下，我将逐节拆解每个环节的作用。

### 1. 启动触发

开始节点选择 **On form submission**，意味着工作流会在表单提交后启动。

### 2. 生成文案

从开始节点出来后，新增一个 **AI Agent** 节点。它基于 Gemini 2.5 Pro，根据开始节点中输入的标题，生成符合老纪先生漫画风格的文案列表。

### 3. 制作封面图

文案生成完成后，再加一个 **AI Agent** 节点，专门从前置节点生成的文案列表中取出第一条内容，用来生成公众号封面图。

- 模型配置：新增 **OpenAI Chat Model**（或 DeepSeek Chat Model）。
- 工具配置：新增 **MCP Client Tool**，用于图片生成。
- Endpoint 填写：`https://dashscope.aliyuncs.com/api/v1/mcps/Wan25Media/sse`
- Server Transport 选择：**Server Sent Events (Deprecated)**
- Authentication 选择：**Header Auth**。点击 **Create new credential**，Name 填写 **Authorization**，Value 填写阿里云百炼的 Key（注意 Key 前面需要加上 **Bearer** 和一个英文空格）。最后把这个鉴权命名为 **bailian**。

接着新增 **Edit Fields** 节点，将封面图的字段名重命名为 **fm**。

### 4. 生成正文图片

新增 **Split Out** 节点，把前置节点生成的文案列表拆开，依次遍历。

然后新增 **AI Agent** 节点，根据传入的文案生成正文插图，配置方法与封面图生成一致，此处不再赘述。

之后新增 **Code in JavaScript** 节点，通过代码把前置节点生成的所有图片链接整理成一个数组。

### 5. 整合并发布

新增 **Merge** 节点：
- Mode 选择：Combine
- Combine By 选择：Position
- Number of Inputs 选择：2

这个节点用于集成前置节点生成的封面图和正文漫画。

接着新增 **HTTP Request** 节点，调用 Coze 工作流对漫画进行排版，并发布到公众号草稿箱。

- Method 选择：**POST**
- URL 填写：`https://api.coze.cn/v1/workflow/run`
- Authentication 选择：**Generic Credential Type**，Generic Auth Type 选择 **Header Auth**，在 Header Auth 中填入 Coze 凭证
- 打开 **Send Headers**，Specify Headers 选择 **Using Fields Below**，Name 填入 **Content-Type**，Value 填入 **application/json**
- 打开 **Send Body**，Body Content Type 选择 **JSON**，Specify Body 选择 **Using JSON**。JSON 内容填入：

```json
{
    "workflow_id": "7575075753932685318",
    "parameters": {
        "laoji_imgs": {{ $json.allLinks.toJsonString() }},
        "title": "{{ $('On form submission').item.json['文章标题'] }}",
        "wenan": {{ $('生成文案').item.json.output.toJsonString() }},
        "fm": {{ $json.fm.toJsonString() }}
    }
}
```

关于 Coze 端的工作流，运行步骤如下：

1. 开始节点接收文章标题、文案、封面图片和正文图片；
2. 进入循环组装图片与文案，生成老纪先生风格的漫画；
3. 基于插件将前置成果内容（封面、标题、正文漫画）发布到公众号草稿箱。

以上就是整个工作流的完整流程拆解，动手能力强的读者可以跟着教程实践一遍。

## 结语

在这个 AI 技术日新月异的时代，技术不应成为创作的门槛，而应是灵感的翅膀。通过今天拆解的 Coze + n8n 工作流，我们将原本耗时耗力的漫画创作过程，压缩成了一个简单的填空题。从输入标题到生成公众号草稿，只需几分钟，你也能批量生产出治愈人心的老纪先生风格漫画。这不仅是效率的提升，更是个人 IP 内容生产力的解放。

如本次分享对你有帮助，麻烦一键三连支持一下小肥肠，我们下期再见！