# 半天啃完Claude托管智能体文档

> 作者：零号数字人

> 发布时间：2026-04-09 22:53:57

> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/45544412444842258

你好，我是林浩。一个文科背景的人，现在正在补课：AI编程、Agent自动化。Anthropic刚上线了Claude Managed Agents，我花大半天翻了官方资料，下面把重点拆成更容易看懂的版本。

## 先说核心

Claude Managed Agents，可以理解为一套“开箱即用”的智能体方案：Anthropic把可配置的智能体运行框架，以及云端托管基础设施一起打包提供。

你不用手写agent循环，也不用自己搭沙盒。平台会备好运行环境，Claude在云端容器里执行任务，最后按用量结算。

它更适合：持续时间长的任务、异步流程，以及需要云端资源支撑的Agent应用。

官方原话是：“Pre-built, configurable agent harness that runs in managed infrastructure. Best for long-running tasks and asynchronous work.”

## 和Claude Code怎么区分

很多人第一反应都会问这个。两者不是同一类产品：

- Claude Code：命令行工具，运行在你自己的电脑上，主要给开发者个人使用。本地会话结束就停止，适合代码开发、文件处理这类本地任务。
- Managed Agents：云端API服务，运行在Anthropic托管的容器里，面向企业产品和业务系统集成。它支持长时间运行，可以通过API嵌入产品，适合SaaS集成、异步任务、多Agent协作。

可以这样记：Claude Code更像你本机里的AI程序员；Managed Agents更像云端的AI员工团队。前者服务你，后者服务你的产品。

## 和Manus有什么不同

Manus来自中国公司Monica，是一款面向终端用户的通用AI Agent平台，定位是给普通用户提供“AI员工”。

两者的差别可以粗暴概括：

- Managed Agents：Anthropic，美国公司，做开发者基础设施，API形态。需要会写代码、调接口。能力包括Bash、文件操作、网页搜索、MCP。计费按API token和工具调用。代表用户有Notion、Sentry、Atlassian。
- Manus：Monica，中国公司，做终端应用，Web/APP形态。注册账号即可使用。能力包括网页浏览、代码执行、数据分析、多平台访问。采用积分制计费。主要用户是个人和小团队。

一句话：Managed Agents更像给开发者铺“水电煤”，Manus更像直接给普通用户送服务。一个偏ToB，一个偏ToC。

## 四个核心概念

官方文档里反复出现四个概念：

1. Agent：把模型、系统提示词、工具、MCP服务器、Skills组合起来。定义一次，可多次复用。可以理解成“员工的大脑”。

2. Environment：预先配置好的容器模板，里面可以装Python、Node.js、Go等包，也能设置网络规则和挂载文件。可以理解成“员工的办公桌”。

3. Session：一次具体运行。它是Agent在特定Environment里执行任务的实例。可以理解成“员工正在做的一件事”。

4. Events：你的应用和Agent之间传递的消息，包括用户输入、工具结果、状态更新。可以理解成“双方沟通记录”。

## 5步跑通

官方Quickstart大致流程如下：

1. 创建Agent：配置模型、提示词、工具、MCP服务器、Skills。创建后通过ID引用。

2. 创建Environment：准备云端容器，预装依赖包，设置网络访问规则和文件挂载。

3. 启动Session：组合Agent和Environment配置，开启一个运行会话。

4. 发送Events并接收流式结果：把用户消息作为事件发出，Claude会自主调用工具，并通过SSE持续返回过程。

5. 中途可调整或终止：执行中继续发送事件，可以引导方向；也可以打断并改变路线。

可用工具包括：Bash、文件读写/编辑/glob/grep、网页搜索与抓取、MCP服务器。

## 费用怎么估

目前公开信息里，成本主要有三块：

- Token费用：按Anthropic API标准价格计算。Claude Opus 4.6为$5/$25每百万tokens，Sonnet 4.6为$3/$15每百万tokens。
- 工具调用：部分工具不额外收费，部分按调用量计费；网页搜索约10美元/千次。
- 容器运行：按会话时长和资源使用量计费，运行状态下0.08美元/会话小时，空闲不计费。

具体价格以platform.claude.com/pricing为准，创建Session前最好先估算成本。

## 哪些公司在用

Anthropic列出的案例包括：

- Notion：用户可以直接在工作区里给Claude派任务，同时跑多个任务。
- Sentry：从发现bug到提交修复代码走自动化流程，几周完成上线。
- Atlassian：把智能体接入Jira，开发者可以直接在Jira里分配任务。
- Rakuten：各部门部署专项智能体，基本一周内上线。

## Beta状态和门槛

目前Managed Agents还处于Beta阶段：

- 所有Managed Agents接口都需要带上managed-agents-2026-04-01 beta header。
- SDK会自动处理这个header。
- Outcomes、Multi-agent、Memory等能力属于Research Preview，需要申请访问。

开始使用之前，需要准备：

1. Claude API Key，可在settings/keys创建。
2. Beta Header，由SDK自动设置。
3. Managed Agents访问权限，默认对所有API账户开放。

## 最后

这类产品的出现说明，AI智能体正在从“尝鲜玩具”走向“生产工具”。

对开发者来说，不必重复造轮子。harness、沙盒、凭证管理交给平台，自己专注业务逻辑。

对企业来说，落地速度会更快。Notion、Sentry这些案例已经证明，几周跑通一个智能体工作流并不夸张。

如果觉得这篇有帮助，点个赞。官方文档在platform.claude.com/docs/en/managed-agents/overview，建议亲手试一次。