# Skills + Codex + Wiki：Obsidian 知识网络自动生长实录

> 来源：[https://aaf55djl41.feishu.cn/docx/YCsHdFARxoFDWLxed1OcGAG8n6d](https://aaf55djl41.feishu.cn/docx/YCsHdFARxoFDWLxed1OcGAG8n6d)

# 🤖 Skills + Codex + Wiki：Obsidian 知识网络自动生长实录

一只阿木木 ——**公开建造我的 AI 第二大脑**

## 开篇自检：你的 Obsidian 库还「活」着吗？

启动你的 Obsidian 仓库，试着回答下面三个问题：

> **1. 你的收件箱（Inbox）里，目前堆积了多少尚未处理的笔记？**

> 2. 你最近一次从仓库里调出某条笔记并应用到实际决策，是什么时候？

> 3. 仓库中有多少条“孤岛笔记”——没有维基式链接、没有标签、也未被其他笔记引用？

绝大多数人的反馈是：收件箱积压几十条，上次调用笔记还在上个月，孤立笔记超过六成。

问题不出在你的勤奋程度，而在系统本身的设计缺陷。

依赖人工运维的知识库，存在三大结构性弱点：

text

[PRE0]

我们的目标，是为知识库安装一套「自动运转的引擎」。

核心思路是：让大语言模型担任“维护员”，Obsidian 担任“查看器”，知识始终以彼此链接的 Markdown 文件形式存在，而非被锁在对话记录中。

## 一、三层架构：AI 自动化体系的基石

AI 深度阅读实验室打造的自动化体系，共分为三层：

text

[PRE1]

三层环环相扣、缺一不可。只有第一层，Agent 能读取内容但输出格式混乱；只有第二层，Agent 能够生成内容却不懂 Obsidian 的运作逻辑；只有第三层，具备自动化能力却写不出符合 Obsidian 规范的内容。

## 二、Obsidian 五大技能深度拆解

kepano/obsidian-skills 仓库中提供了五个技能模块，每个模块对应一种特定的 Obsidian 文件类型或能力，每个技能都是一个独立文件夹，内含 SKILL.md 说明文件。

这些技能遵循开放的 Agent Skills 标准，因此可以与 Claude Code、Codex CLI、Gemini CLI 以及所有兼容的 Agent 工具搭配使用，并不受限于 Anthropic 自家的工具链。

在开始实操前，有必要先弄清每个技能的适用边界与触发条件。

### 技能一：obsidian-markdown —— AI 撰写 Obsidian 笔记的“语法向导”

obsidian-markdown 技能可协助 Agent 创建并编辑包含维基式链接、块引用、折叠块、属性等 Obsidian 特有语法的 Obsidian 方言 Markdown。当处理 .md 文件，或用户提及维基式链接、折叠块、元数据、标签、块嵌入或 Obsidian 笔记时，该技能会被激活。

为何此技能是基础中的基础？

Claude Code 默认并不熟悉 Obsidian 的专属文件格式。在创建笔记时，它可能破坏维基式链接语法；编辑 .base 文件时，可能产生无效的 JSON 数据；书写 .canvas 文件时，输出结果在 Obsidian 中无法正常打开。若缺少此技能，Claude 可能会采用标准 Markdown 链接写法（如 [Note Name](note-name.md)），从而损坏 Obsidian 的关系图谱与反向链接功能。

obsidian-markdown 所涵盖的核心语法包括：

Markdown

[PRE2]

**如何触发：**

Bash

[PRE3]

### 技能二：obsidian-cli —— AI 操作仓库的“助手之手”

obsidian-cli 技能使 Agent 能够通过 Obsidian 命令行界面读取、新建、检索和管理笔记、任务与属性，同时也支持插件与主题开发工作，涵盖重新加载插件、执行 JavaScript 脚本、捕获异常、截屏及检查 DOM 等操作。

使用此技能时，需通过命令行与已运行的 Obsidian 实例交互，前提是 Obsidian 必须处于打开状态。

**命令分类一览表：**

Bash

[PRE4]

### 技能三：obsidian-bases —— 将仓库转化为数据库

obsidian-bases 技能协助 Agent 创建与编辑带有视图、筛选条件、公式与摘要的 Obsidian Bases（即 .base 文件）。当处理 .base 文件、构建笔记的数据库式视图，或用户提及 Bases、表格视图、卡片视图、过滤器或公式时，该技能会被调用。

Obsidian Bases 于 2025 年推出，让每个仓库都变成了轻量级数据库，用户可以借此建立表格视图、执行筛选查询，并实现跨笔记的数据关联。

**.base 文件的核心结构如下：**

JSON

[PRE5]

**激活技能并创建读书数据库：**

Bash

[PRE6]

一旦该 .base 文件建立完成，Obsidian 就会自动扫描仓库中所有标记为 type: book-note 的笔记，并将其实时渲染为动态表格。无需人工维护，数据始终保持最新状态。

### 技能四：json-canvas —— 将知识图谱转化为可视化画布

json-canvas 技能协助 Agent 创建与编辑带有节点、连线、分组和关联的 JSON Canvas 文件（.canvas）。在处理 .canvas 文件、制作可视化画布、思维导图或流程图时，该技能会被触发。

.canvas 文件的核心结构：

JSON

[PRE7]

**关键注意事项：**

在 JSON 字符串中进行换行时，必须使用 \n，而不能使用字面上的 \\n，否则 Obsidian 会将后者渲染为反斜杠和字母 n 的组合。

实战演示：让 Agent 生成模块知识图谱

Bash