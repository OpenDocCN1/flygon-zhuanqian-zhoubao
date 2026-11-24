# 内容工厂搭建全攻略：从技能选型到本地知识库

## 内容工厂常用技能一览

在内容工厂场景中，以下技能非常实用，按功能和适用场景整理如下：

| 技能名称 | 核心功能 | 适用时机 |
| --- | --- | --- |
| lark-doc | 读取飞书文档并提炼核心内容 | 将飞书中的 SOP 等标准流程沉淀到知识库 |
| lark-base | 读写飞书多维表格 | 选题池、资产表等信息的录入与管理 |
| wechat-mp-writer | 覆盖公众号从写作到发布的完整流程 | 内容发布环节（如第五节） |
| wechat-topic-intelligence | 自动监控公众号热点并生成选题池 | 日常选题自动化 |
| knowledge-pipeline | 从飞书、公众号、网页等渠道向 Obsidian 进行全链路知识采集 | 批量归档整理知识库 |
| find-skills | 搜索并安装合适的技能 | 不确定该使用哪个 Skill 时，先咨询它 |

## 怎么找到合适的 Skill

当你明确需要某个功能，却不确定是否已有现成 Skill，可以通过以下几个渠道寻找：

### 1. find-skills + npx skills CLI

find-skills 本身也是一个 Skill，安装完成后，Claude 就能协助你在 Skill 生态中搜索。你也可以直接在终端使用：

[PRE0]

### 2. skills.sh 官方市场

skills.sh 是 Skills 生态的官方市场，你可以浏览所有已发布的 Skill，查看安装量、文档和示例，并按场景检索。

### 3. ClawHub 社区平台

clawhub.ai/skills 是由社区维护的 Skill 发现平台，汇集了大量社区贡献的技能，按功能分类，非常适合寻找非官方的专业场景 Skill。

### 4. GitHub 精选列表

- travisvn/awesome-claude-skills：社区精选的 Skill 合集  
- ComposioHQ/awesome-claude-skills：侧重集成场景的精选列表

### 5. 自己优化（重要）

虽然市面上 Skill 数量众多，但真正贴合你需求的，仍需结合 skill-creator（无论是 Anthropic 版本还是 Codex 内置版）以及自身工作流程进行优化和迭代。

[PRE1]

在 Codex 中使用也很简单：输入 $skill 并选择，即可引用该技能。核心在于先将你的业务流程和对应方案以文档形式梳理清楚。

[PRE2]

## Obsidian：本地知识库，非普通笔记软件

### 1、Obsidian 的核心价值

Obsidian 的优势不在于界面美观，而在于本地存储、纯 Markdown 格式、支持搜索，并且 Codex 可以直接读写。

需要记住一个关键区别：聊天记录适合讨论交流，而 Obsidian 适合沉淀结论、构建文档之间的关联。有价值的知识不应埋没在聊天框里，而应整理进知识库，实现可搜索、可被 Codex 下次读取、可转化为内容工厂素材，以便下次复用。

[PRE3]

### 2、Obsidian 同步插件

除了前面提到的 Obsidian Web Clipper，还可以通过 get 笔记或微信消息进行同步。

#### 微信信息同步

使用微信服务号“笔记同步助手”，输入 obsidian，下载软件、配置 apikey 并启用插件，转发给笔记同步助手，然后在 Obsidian 点击左侧同步按钮即可。

[PRE4]

[PRE5]

[notehelper-2.10.7.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XkjbbpvaHo0ZY0xPCoacGpQZnih)

#### get 笔记同步

[PRE6]

[obsidian-get-notes.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Htw5b35w6oEWWmx9bbrc1KOKnKd)

### 3、LLM Wiki

光有上述内容还不够。Obsidian 作为笔记工具已有多年，随着 AI 的兴起，它正逐渐成为人机协作、构建“永生大脑”的优秀载体，而这需要一个更好的桥梁。

比较经典的方案是 OpenAI 早期核心成员 Andrej Karpathy 分享的 LLM Wiki 理念：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

[PRE7]

很多人基于这一思想开发了相关工具，核心都是搭建一个系统，方便 AI 检索、理解并长期维护。本次我们采用一个 LLM Wiki 软件配合 Codex（负责整理原始资料、建立 Wiki 文件索引、封装和使用 Skill 及脚本、长期维护知识库），即可将复杂理论落地实践。

安装软件：https://github.com/nashsu/llm_wiki

llm_wiki 用于构建知识图谱，它不会直接接管整个 Obsidian 仓库，也不负责保存所有原始文件。

更稳妥的做法是让 LLM Wiki 使用独立项目目录（例如 /Users/shitengda/Documents/Obsidian/knowledge-base），再通过脚本和 Obsidian 总控台将其与真实资料库关联。

如果你是新手，可以先直接安装软件，熟悉 Knowledge、Files、Graph 和 Deep Research 等视图。

[PRE8]

[PRE9]

[PRE10]

[LLM.Wiki_0.4.9_aarch64.dmg](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MGjobpqUZoHxEmxNnBMcChBMngf)

[PRE11]

[LLM.Wiki_0.4.9_x64-setup.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Wg9gbHV0soJTymxycRhcVUVznkd)

打开软件创建项目时，建议将项目目录指向：

[PRE12]

该目录下会有 raw 和 wiki 两层：raw 层保存证据和索引，wiki 层保存真正进入知识图谱的知识页。Obsidian 主仓库是人类阅读的地方，LLM Wiki 项目则是 AI 编译上下文的地方，两者通过自动化脚本保持同步。

[PRE13]

## GitHub：工具和 Skill 的来源地

对于不写代码的人来说，GitHub 的价值主要体现在两点：发现好用的开源工具，以及获取 Skill 模板。

看到一个 GitHub 项目时，只需关注四个地方就够了：README（项目功能说明）、Releases（稳定版本入口）、Issues（他人踩过的坑）、Star 数量与最近更新时间（判断项目是否活跃）。

你也可以利用 Codex 开发项目并推送到 GitHub。私有仓库仅供自己或团队使用，公开仓库则任何人都能访问。比如我的 https://github.com/Standed/codex-history-share 就是公开项目，能帮助解决 Codex 从 ChatGPT 账号切换到 API 使用后，左侧聊天记录消失的问题。

[PRE14]

GitHub 是程序员用于代码项目管理的专业工具，以前主要依赖命令行或专用编程工具操作，现在有了 Codex，安装插件并授权后即可简单使用。

[PRE15]

[PRE16]

当你让 Codex 批量处理文件时，一定要具备回退能力。

基本原则：原始资料只读，AI 生成的内容写入新文件，Skill 每次迭代都保留旧版本，批量操作前先备份，最好先让 Codex 初始化当前 GitHub 仓库并推送到远程。

## 飞书接入：两种方式不一样，切勿混淆

飞书与 Claude 配合有两种完全不同的接入方式，本质差异很大，使用前务必区分清楚：

### 方式一：lark-cli / feishu-docx（模拟个人账号）

这类工具通过你的飞书个人账号 Cookie 操作飞书，Agent 读写文档时使用的是“你的身份”，就像你本人在飞书上操作一样。你有权限查看的文档它就能读，没有权限的它也读不了。

- 适合场景：读取你自己的飞书文档、SOP、课程资料，相当于让 Agent 替你打开飞书、复制文档内容  
- 凭证来源：浏览器 F12 抓取 Cookie，有效期通常 1-7 天，过期需重新获取或基于新建的 CLI 应用  
- 典型工具：feishu-docx（导出飞书文档为 Markdown）、lark-cli 个人模式  
- 安全注意：Cookie 是个人身份凭证，不能提交到 Git 或写进代码里  

[PRE17]

### 方式二：飞书开放平台（AppID + AppSecret 应用机器人）

这是在飞书开放平台开发者后台创建一个飞书应用/机器人，获取 AppID 和 AppSecret，并为该机器人单独开通权限。机器人拥有独立身份，它能访问的文档范围由权限配置决定，与你的个人账号完全独立。

- 适合场景：团队自动化通知、批量写入多维表格、稳定的服务端集成；机器人可 24 小时运行，不依赖个人登录状态  
- 凭证来源：飞书开放平台后台生成，长期有效  
- 典型用途：把选题池自动写入飞书多维表格（lark-base Skill）、往群里推送通知  
- 配置方式：需要在文档/知识库中手动将机器人添加为成员，否则无法读取内容  

[PRE18]

[PRE19]

[PRE20]

> **一句话区分**  
> 读你自己的文档 → 使用个人账号（lark-cli 个人模式）；  
> 做团队自动化服务或写多维表格 → 使用 AppID/AppSecret（应用机器人）。  
> 两者权限体系独立，切勿混用。

## 搭建本地内容工厂

### 一）核心认知框架

工具认识清楚了，现在开始动手。在开始之前，先理解一个关键认知框架。

先看总图，再动手建目录。它讲清楚了新版系统的三层分工：AI 内容工厂资料库存放真实文件，Obsidian 作为人工总控台，LLM Wiki 负责编译 AI 可读的知识图谱。三者不是互相替代，而是各司其职。

[PRE21]

#### 1、Karpathy 式 Agent 工程思维

先说大多数人过去如何使用 AI：打开聊天窗口，把文章粘贴进去，问“帮我整理一下”，AI 回答后你复制出来，下次想用时再去找当时的聊天记录。资料和 AI 的回答都在聊天框里，每次任务结束，上下文就消失了。

这种方式有三个根本缺陷：

- **无法积累**：每次都从零开始，AI 不记得上次你整理了什么  
- **无法检索**：好内容埋在聊天历史里，下次想用找不到  
- **无法复用**：这次跑通了一个流程，下次还得重新解释一遍  

Andrej Karpathy（前 OpenAI 核心成员、特斯拉 AI 负责人）在他的 Agentic Engineering 思考笔记中提出了核心视角的转变：把文件系统当作人机协作的核心媒介，而非聊天窗口。

具体来说，这意味着：

**过去**：你 → 聊天框 → AI 回答 → 你复制出来（一次性，易丢失）

**最佳实践**：你通过目录结构 + AGENTS.md 将意图传达给 Agent；Agent 通过读写文件把结果传回给你；所有内容都持久化在本地，下次 Agent 进入就能接着干。

文件是持久的，聊天记录不是。Agent 的记忆 = 文件系统。

Karpathy 强调，为 Agent 提供良好的工作环境比给它更聪明的模型更重要。这个工作环境包括：

- **工作区**：清晰的目录结构，每类文件有固定位置  
- **参考资料**：AGENTS.md 告知 Agent 该工作区的规则、禁区、输出标准  
- **权限边界**：明确哪些文件可读写，哪些绝对不能动，什么情况必须停下来询问人工  
- **操作手册**：Skills 中写好的标准流程，Agent 无需每次猜测  
- **验收标准**：任务完成的具体标志，而非笼统的“整理好了”，例如“02_知识卡片/素材索引.md 中包含每篇文章的来源、主题、可复用场景”  

另一个关键点是上下文窗口管理。Agent 一次能处理的信息有限，把所有东西都丢给它只会让它迷失。优秀的工厂设计让 Agent 每次仅加载当前任务所需的那部分资料。这就是知识卡片要结构化、素材索引要细到字段级别的原因——方便 Agent 精准检索，无需每次加载整个仓库。

落到本节课的操作意义：搭建内容工厂不是建一个好看的文件夹，而是把你自己的工作意图“写进文件系统”。当你把目录规划好、把 AGENTS.md 写清楚、把知识卡片格式统一，你实际上是在为 Agent 建立一个“可重复进入的工作环境”。这个环境越清晰，Agent 每次进入的工作质量就越稳定。

下图可以帮助你把 Karpathy 式上下文工程理解为一个具体动作：不是把所有资料一次性丢给 AI，而是将散落文件编译成可调用的知识层，让 AI 每次进入工作区时都能拿到正确上下文。

[PRE22]

### 二）核心操作步骤

在安装好 Codex、Obsidian、llm wiki 等软件环境后，可进行进一步操作。

#### 1、建立目录结构

我们采用非常直接的做法：电脑里只保留两个真实根目录，一个放原始资料，一个放知识系统。

原始资料统一进入 /Users/shitengda/Documents/AI内容工厂资料库。这里放的是你电脑里真实存在的文件，包含飞书导出的文档、课程资料、公众号素材、短视频素材、合同发票、项目资产、脚本和工具代码。

知识系统统一放在 /Users/shitengda/Documents/Obsidian。这里包含 Obsidian 仓库、LLM Wiki 项目、自动化脚本和生成出来的知识图谱页面。

当前已经在本机落地的资料库目录是中文结构，大家参考着这个建就够了（截图让 Codex 去操作，要授予完全访问权限，重要内容先备份）：