# MCP + Cursor：我的开发效率直接起飞







最近我把 Cursor 和 MCP 组合在一起使用，整个开发节奏完全变了，效率提升得非常明显。今天来拆解一下，这两者到底是怎么协同工作的。

## 一、MCP 到底是什么？

简单说，MCP 是一套开放协议，专门用来规范应用程序如何把上下文传递给大语言模型。你可以把它想象成 AI 领域的“USB-C 接口”：就像 USB-C 让各种设备能用同一套标准连接外设，MCP 也让 AI 模型能用同一套标准，接入各种数据源和外部工具。

这个协议是由 Claude 的母公司 Anthropic 推动并开源的。说句实话，最早有机会主导这个标准的本应该是 OpenAI。要是 OpenAI 在刚发布 GPT 的时候就推动一套通用协议，大家大概率都会接受。可惜 OpenAI 已经变成了“封闭式”公司，只推出了封闭的 GPTs，错失了这个机会。而这种需要行业共识的标准，很少能靠社区自发形成，通常还是得靠大厂来牵头。

## 二、为什么非得是 MCP？

读到这里，你可能会问：2023 年 OpenAI 发布 Function Calling 时，不也能实现类似功能吗？之前提过的 AI Agent，不就是用来整合各种服务的吗？为什么还要冒出个 MCP？

Function Calling、AI Agent 和 MCP 到底有什么不同？

**1. Function Calling**

这是 AI 模型根据上下文自动触发函数执行的机制。它确实是 AI 和外部系统之间的一座桥梁，但问题在于，不同模型的实现方式不一样，代码集成方式也各异，全部由各 AI 平台自己定义。

**2. Model Context Protocol（MCP）**

MCP 是一个标准协议，堪比电子设备里的 Type-C 标准（既能充电又能传数据），让 AI 模型能够无缝对接各种 API 和数据源。

它的目标是取代碎片化的 Agent 代码集成，让 AI 系统更可靠、更高效。一旦建立通用标准，服务商就能基于协议推出自己的 AI 能力，开发者也不用反复造轮子，通过开源项目就能搭建起强大的 AI Agent 生态。此外，MCP 还能在不同应用和服务之间保留上下文，增强 AI 自主执行任务的能力。

**3. AI Agent**

AI Agent 是一个能自主运行、为达成特定目标而工作的智能系统。和传统 AI 聊天只给出建议、还需要人工执行不同，AI Agent 可以分析局势、做出决策，然后自行行动。

AI Agent 可以读取 MCP 提供的功能说明，理解更多上下文，进而在各种平台和服务上自动完成任务。

用大白话串一下：MCP 把各种服务和平台的能力清单告诉 AI Agent；AI Agent 结合上下文和模型推理，判断是否需要调用某个服务；然后通过 Function Calling 执行函数；这个函数是 MCP 告诉 Function Calling 的；最后，MCP 协议提供的具体代码完成整个流程。

MCP 对社区生态最大的好处有两点：

第一，标准化。有了统一协议，AI 模型和已有服务交互时，不需要为每个模型单独写集成代码。

第二，生态繁荣。大家都在同一个协议基础上构建，开发者可以专注做出更强大的应用，而不是浪费时间在重复造轮子上。

## 三、MCP 是怎么工作的？

MCP 的核心是客户端-服务器架构，主机应用可以同时连接多个服务器。

![](img/bb5c8c6fed1bd8b1e058183cc3dbb844.png)

1. MCP 主机：想要通过 MCP 读取数据的程序，比如 Claude Desktop、IDE 或其他 AI 工具。
2. 客户端：和服务器保持一对一连接的协议客户端。
3. 服务器：轻量级程序，通过标准化的模型上下文协议对外暴露特定功能。
4. 本地数据源：MCP 服务器能安全访问的你电脑里的文件、数据库和服务。
5. 远程服务：MCP 服务器能通过互联网（比如 API）连接到的外部系统。

你可以把 MCP Server 看作一个“翻译官”加“安全管理员”，它负责把 AI 和你的本地环境（文件系统、数据库或 API）连接起来。

讲完理论，下面进入实战：我来演示一下如何在 Cursor 里配置 MCP，跑一个小案例，让你直观感受这组合的威力。

## 四、在 Cursor 里配置 MCP

首先得安装 Cursor 并注册登录，具体步骤可以参考另一篇教程。

接下来按顺序操作：

### 1、寻找 MCP 开源配置

可以直接去官网或 GitHub 搜索 MCP。下面是两个可以直接用的仓库，更多资源放在文末：

- https://github.com/wopal-cn/mcp-hotnews-server
- https://github.com/smithery-ai/reference-servers/tree/main/src/sequentialthinking

### 2、配置 mcp-hotnews-server

打开 mcp-hotnews-server：https://github.com/wopal-cn/mcp-hotnews-server。

这个服务器主要用来从各平台抓取热榜信息。

![](img/53f3d77b4190c71f7c0be76fa94e6298.png)

在 GitHub 页面里可以找到这样的配置：

{
  "mcpServers": {
    "mcp-server-hotnews": {
      "command": "npx",
      "args": [
        "-y",
        "@wopal/mcp-server-hotnews"
      ]
    }
  }
}

把它转成 Cursor 能识别的命令：

npx -y @wopal/mcp-server-hotnews --config "{\"sources\":\"[1,2,3,4,5,6,7,8,9]\"}"

启动 Cursor IDE，按照图示步骤进入 MCP 配置页面：

![](img/517892870a889b792f67d00256620c76.png)

输入名称，选择 Command 类型，粘贴上面的配置：

npx -y @wopal/mcp-server-hotnews --config "{\"sources\":\"[1,2,3,4,5,6,7,8,9]\"}"

这里的 sources 对应不同平台的编号：

![](img/53f3d77b4190c71f7c0be76fa94e6298.png)

![](img/8284c20eca2e3749badc4a2478193671.png)

点击保存，稍等片刻，如果出现绿色小点，就说明配置成功了。

![](img/c2950c1fc57418b7e1df736f3b7bac3b.png)

### 3、测试 MCP

打开 Cursor 的 Chat 对话框，切换到 Agent 模式，输入你的需求：

![](img/d1b96ff0d2b4d0189df1acfb332fcd09.png)

看看输出结果：搜索的是今日热榜新闻，总共抓取了 10 条，最终呈现了 3 条。

![](img/38163eebde60bda725e5d5dcbbedadd3.png)

接着再试一下知乎热榜：

![](img/05c7c6487f2238824765273f563cee00.png)

到此，我们就在 Cursor 里跑通了热榜 MCP 服务器。以后如果要开发类似热榜的功能，完全不需要再去一个一个对接接口、辛苦写爬虫。直接调用开源的 mcp-server，让 AI 帮忙完成就行。

## 总结：MCP 会带来哪些重大变化？

**1. 开放式工具连接能力**

通俗理解，就像手机能用蓝牙连接耳机、音箱，MCP 也能让 AI 助手轻松接入各种工具和数据源。

比如，AI 可以直接查公司数据库、分析本地文件、调用开发工具。

意义在于：AI 助手不再只会空谈，而是能真正帮你把具体工作做完。

**2. 标准化和开源优势**

就像 USB 接口成了通用标准，MCP 也提供了一个开放的标准，任何人都可以基于它开发和使用。

开发者可以随意为 AI 添加新功能，不用重新开发整个系统。

意义在于：大幅降低开发成本，加速 AI 工具普及，让更多创新落地。

**3. 智能代理的进化**

AI 助手会变得更聪明、更自主，能根据不同场景自己找到最合适的工具。

比如，可以自动为某家公司、某个部门或某个人定制超专业的 AI 助手。

意义在于：这带来了全新的 AI 使用方式，让 AI 助手更贴近实际需求，真正成为工作和生活中的好帮手。

总的来说，MCP 的出现就像给 AI 安装了一个“万能适配器”，让它更懂得如何使用各种工具，从而更好地融入日常工作，带来更实用、更个性化的 AI 体验。

相关链接：

https://github.com/appcypher/awesome-mcp-servers

https://modelcontextprotocol.io/introduction

https://github.com/wopal-cn/mcp-hotnews-server