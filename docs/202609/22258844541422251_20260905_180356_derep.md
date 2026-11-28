# 用 Codex × Obsidian × 飞书搭个人 AI 操作系统：六模块全景拆解



## 核心理念：不是在安装软件，是在培养会自我进化的“外脑”

网上已经有太多安装步骤了，读完很快就忘。本文想聊的是另一回事：你和 AI 之间该建立什么样的关系，以及一旦理清关系，该如何着手。工具只是手段，核心问题是：你想成为什么样的人？

## 序章：一个一直没想明白的问题

你注意到过一个怪现象吗？

AI 能力越来越强，用 AI 的人也越来越多，但绝大多数人跟 AI 交互的习惯，和用搜索引擎没什么区别：提出问题，得到答案，关掉页面，去忙下一件。

知识没有沉淀，思考没有积累。第 100 次对话，和第 1 次对话一样孤立。

你请来了一位记忆力无限的天才，但每次见面，都要重新介绍你自己。

这是因为，我们对 AI 的想象还停留在“工具”的层面。

工具是用来完成单次任务的：锤子、计算器、搜索引擎，用完即走。

而你真正需要的是一个会持续进化的外脑。一个随着你的思考不断生长、越用越懂你、越用越强的操作系统。

不是工具，是基础设施。

Paul Graham 有一句话我反复想：

> "Live in the future, and build what's missing."

活在未来，然后去造那里缺少的东西。

问题是，大多数人没有“活在未来”——他们只是在用今天的思维，接触着明天的工具。

这篇文章，就是帮你真正活进去。

更多内容：

[https://aaf55djl41.feishu.cn/wiki/BaWrwP0fbiRAqEkyEq4cdXm7nIf?from=from_copylink](https://aaf55djl41.feishu.cn/wiki/BaWrwP0fbiRAqEkyEq4cdXm7nIf?from=from_copylink)

---

## 一、先把蓝图画出来，再说怎么走

动手之前，先搞清楚一件事：

这套系统到底是什么结构？

因为如果你不理解结构，你只是在按教程操作。按教程操作的问题是——一旦出了教程范围，你就不知道该怎么办了。

不妨把个人 AI 操作系统看作一座三层塔：

```text
┌─────────────────────────────────────────────────┐
│         第三层：交付层（飞书）                     │
│   你和世界交互的界面。任务进来，结果出去。           │
│    Multi-Agent   qiaomu   feishu-bridge     │
├─────────────────────────────────────────────────┤
│         第二层：执行层（Codex）                    │
│   真正干活的地方。Skills是它的工具箱。              │
│    awesome-codex-skills    Distilly           │
├─────────────────────────────────────────────────┤
│         第一层：知识层（Obsidian）                  │
│   系统的地基。所有知识在这里生长和沉淀。             │
│    Obsidian Skills   Codex插件   llm-wikid  │
└─────────────────────────────────────────────────┘
```

这三层有一个方向性：

知识向上涌，结果向外流。

你输入的每一篇文章、每一次会议、每一个想法，都先沉入第一层——知识层。Codex 在第二层把它们变成行动。飞书在第三层把结果交给你和你的团队。

然后结果再回流回知识层。闭环。

理解了这个结构，你就会理解接下来的每一个模块为什么存在——而不只是“它是一个工具”。

蓝图画好了。我们开始走。

## 模块一：知识层——让你的大脑开始自我生长

### 这一层解决的根本问题

万维钢在《精英日课》里反复讲一个概念：知识的半衰期。

你今天读到的东西，一周后大概还记得 30%，一个月后可能只剩 10%。

这不是你的记忆力差。这是人类大脑的正常运转方式。

问题在于，我们现在每天接触的信息量，是我们大脑演化时从未预设过的。大脑根本装不下。

大多数人的解决方案是——记笔记。

但记笔记有一个致命的隐患：你记了，但你找不到。你找到了，但它们之间没有连接。一堆孤岛，不是知识体系。

### 1-A | llm-wikid：最快速抵达“第一次心动时刻”的路径

这是整个系统里你应该最先动手的项目。

原因很简单：它能让你在几小时内就看到效果。而一旦你看到效果，你就会真正相信这件事值得继续投入。

它的底层逻辑来自 Andrej Karpathy 的一个洞见：

大多数人用 LLM 处理文档的方式像 RAG——把文件扔进去，每次查询时让 AI 重新检索。这虽然有效，但 AI 是每次从零开始重新发现知识。没有积累。

Karpathy 的替代方案是：让 LLM 不去检索原始文档，而是增量构建并维护一个持久的 Wiki。

"知识被编译一次，然后保持更新——而不是每次查询都重新推导。"

结果：Wiki 是一个持久的、复利的产物。

这就是 llm-wikid 做的事。

你把原始素材扔进一个文件夹。AI 读取它们，编译出结构化的 Wiki 页面，带有交叉引用，运行偏见检查，维护主索引。

然后，每当你添加新内容，这个 Wiki 就自动更新、自动连接、自动进化。

你不需要整理。整理这件事，交给 AI。

```text
你的行为：

  剪藏一篇文章 → 放进 raw/

  写一篇日记   → 放进 raw/

  开完一个会   → 会议纪要 → 放进 raw/

系统的行为：

  自动读取 → 提取实体和概念

  → 创建或更新 Wiki 页面

  → 生成交叉链接

  → 更新主索引

  → 移入 processed/

你得到的：

  一个越来越稠密、越来越智能的知识图谱

  不需要你手动整理任何东西
```

Vault 目录结构（克隆即用）：

```text
my-wiki/（你的 Obsidian Vault）

├── raw/                    ← 你所有的输入都扔这里

│   └── processed/          ← AI 处理完自动归档

├── wiki/

│   ├── entities/           ← 人/公司/产品（具体事物）

│   ├── concepts/           ← 方法论/框架/技术（抽象思想）

│   ├── synthesis/          ← 跨领域洞见（AI 主动生成）

│   └── index.md            ← 全局目录（自动维护）

├── crm/                    ← 人脉层

├── journal/                ← 日记层

├── skills/                 ← Persona 存储（模块三用到）

├── CLAUDE.md               ← Wiki 系统的 schema（核心配置）

└── AGENTS.md               ← 你的 AI 操作手册
```

CLAUDE.md 是整个系统的大脑。

Agent 读取 CLAUDE.md 就掌握了整个系统的一切。那个文件是控制整个系统的 schema。

这是你需要用心写的第一份文档。不要复制粘贴别人的。因为它定义的是你的知识体系应该长成什么样子。

你的第一个 CLAUDE.md 核心规则（模板）：

```markdown
# 这个 Wiki 的目标

把我每天接触的信息，变成一个持续生长的知识体系。

核心原则：知识被编译一次，持续更新——不是每次重新推导。

# 页面类型定义

- entity/：具体的事物（人/公司/产品/事件）

- concept/：抽象的思想（方法论/框架/技术/理论）

- synthesis/：我的综合判断（多来源交叉后的洞见）

# 处理规则

1. raw/ 中的新文件 → 提取实体和概念 → 创建/更新对应页面

2. 每个页面必须有至少 3 个 [[内链]]

3. 有来源冲突时：列出两种观点，标注来源，不强行合并

4. 主观判断必须标注：来源/时间/可信度

# 质量检查

- 孤立节点（零内链）标记为 #待完善

- 每次处理后更新 wiki/index.md

- 来源不明的内容标注 #待验证
```

Obsidian Graph View：你的系统健康仪表盘

当你的 Wiki 开始运转，Graph View 会变成一幅活地图。

一个健康的知识图谱长什么样？

```text
健康信号 ✅               警报信号 ⚠️

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

节点之间密集连接          大量孤立节点

核心概念有 10+ 连接         中心节点连接 <3 个

没有孤岛                  明显的“信息孤岛”群

CRM 节点链接到 Wiki 实体      人名与概念完全分离

Journal 链接形成时间轴      日记与知识体系脱节
```

当你的 Graph View 从稀疏的散点，变成一张密集的蜘蛛网——那一刻，你会真正理解什么是“知识的复利”。

### 1-B | Obsidian Skills + Agent Client 插件：打通知识层与执行层的桥梁

一个关键问题：

llm-wikid 让你的知识自动生长。但 Codex 和其他 Agent 怎么读到这些知识？

这就是要解决的问题。

Obsidian Skills 的作用：把你的 Vault 暴露给所有兼容 Agent——Claude Code、Codex、OpenCode——通过统一的标准接口，不需要为每个工具单独配置。

Agent 可以像读取代码库一样读取、搜索和操作你的个人笔记。将笔记变成 Agent 的记忆，而不是将内容复制粘贴到聊天窗口。

Agent Client 插件的作用：在 Obsidian 内部直接开启一个 Agent 交互面板。

你不需要切换到终端，不需要切换到浏览器。你在 Obsidian 里写笔记，发现一个问题，直接在侧边栏问 Agent——Agent 读取你的 Vault 上下文，给出有依据的回答，还能直接修改你的笔记。

这两者合在一起的效果：

```text
以前的工作流：

  Obsidian 写笔记 → 切换到 ChatGPT → 手动粘贴上下文

  → 得到答案 → 切换回 Obsidian → 手动整理

现在的工作流：

  Obsidian 写笔记 → 侧边栏直接问 → Agent 读取 Vault

  → 给出答案 → 直接修改笔记

  （全程不离开 Obsidian）
```

安装路径（两步）：

```bash
#  Obsidian Skills → Codex 可调用

cp -r obsidian-skills/skills/ ~/.codex/skills/

#  Agent Client 插件 → Obsidian 内交互

# Obsidian → Settings → Community Plugins

# → 搜索 或 "Claudian" 或 "LLM Wiki" 或 "Agent Client" → Install

# → Settings → 选 Provider → 输入 API Key → Test → Save
```

支持的模型提供商（16+ 个）：Anthropic / OpenAI / Codex OAuth / Gemini / DeepSeek / Ollama / LM Studio / Qwen / Grok / Kimi……

也就是说，无论你用哪家的模型，都能接入。

知识层完整闭环长这样：

```text
你输入内容（Web Clipper / 手写日记 / 会议纪要）

          ↓

    raw/ 文件夹

          ↓

    llm-wikid 自动处理

          ↓

  wiki/ 生成结构化页面 + 交叉链接

          ↓

   Obsidian Skills 将 Vault 暴露给 Codex

          ↓

   Agent Client 插件在侧边栏直接交互

          ↓

  修改/扩展/提问 → 结果写回 Vault

          ↓

  知识图谱持续加密、变厚、变聪明
```

这个闭环一旦跑通，有一个反直觉的体验：

你会开始主动想往里面放内容。

因为你知道，你放进去的每一样东西都不会消失，都会被整理，都会和其他知识产生连接。

这和以前那种“记了也没用”的笔记感觉，完全不一样。

## 模块二：执行层——给 Codex 装备它的工具箱

### 这一层解决的根本问题

有了知识层，你的系统有了“记忆”。

但记忆本身不能行动。

你需要技能。

技能是什么？技能是“当遇到 X 类型的任务时，应该按照 Y 流程去做”。

awesome-codex-skills 就是一个技能库。它里面装的，是别人已经把“怎么做”想清楚并封装好的能力模块——你直接拿来用，不需要从零发明。

### 2-A | awesome-codex-skills：你的能力工具箱

这是一个实用 Codex Skills 的精选列表，用于自动化 Codex CLI 和 API 的工作流。Skills 告诉你的 Agent 如何工作。

重要的心理转变：

安装 Skill，不是在“配置软件”。

安装 Skill，是在教会你的 Agent 一种新的工作方式。

就像你雇了一个全科医生，然后再给他报了一个专科培训班。每装一个 Skill，你的 Agent 就会多会一门手艺。

推荐首批安装的 Skills（按使用频率排序）：

```text
🔴 高频必装（几乎每天都会触发）：

├── create-plan          → 规划任何项目/任务

├── content-research-writer → 调研 + 写作一气呵成

└── meeting-notes-and-actions → 会后自动整理

🟡 中频推荐（每周触发）：

├── connect-apps         → 打通飞书/邮件/GitHub

└── canvas-design        → 结合 Obsidian Canvas 做思维导图

🟢 专项使用（按需触发）：

├── gh-fix-ci            → CI 失败自动修复

└── pr-review-ci-fix     → PR 自动审查
```

Skills 与你三层系统的连接：

安装与验证：

```bash
git clone https://github.com/ComposioHQ/awesome-codex-skills.git

cd awesome-codex-skills

# 批量安装

cp -r ./create-plan             ~/.codex/skills/

cp -r ./content-research-writer ~/.codex/skills/

cp -r ./meeting-notes-and-actions ~/.codex/skills/

cp -r ./connect-apps            ~/.codex/skills/

cp -r ./canvas-design           ~/.codex/skills/
```

关键验证——三步串联测试：

```text
Step 1：

  在 Obsidian raw/ 放入一篇行业文章

  → llm-wikid 处理 → wiki/ 生成页面（模块一验证）

Step 2：

  在 Codex 中调用 content-research-writer Skill

  → 让它读取 wiki/ 中已有的知识（不重复）

  → 基于现有知识 + 增量新内容，输出一篇文章

Step 3：

  文章写入 Obsidian raw/ → 再次触发 llm-wikid

  → wiki/ 再次更新

  → 知识图谱又变厚了一点
```

当你跑通 Step 1-2-3，你就建立了执行→知识→再执行的正向循环。

这个循环一旦启动，每一次任务都在同时产出两样东西：结果和知识。

### 2-B | Distilly：把“人”蒸馏成可调用的 Persona

这是整个系统里最性感的部分。

# 给 AI 注入你的灵魂：用 Distilly 打造专属数字分身

很多时候，用 AI 写东西，总觉得少了点什么。

先抛个问题：交给 AI 写文章，你最常遇到的麻烦是什么？

往往不是模型能力不够，而是它“没有你的味儿”。

语气不对，用词生硬，思维框架完全陌生，你还得花大量时间改稿。

根源在于：AI 每次都在和陌生人打交道，得从零开始了解你。

Distilly 要解决的，正是这个“陌生感”。

它的做法是：把一个人的思维方式、表达风格、决策框架，系统地蒸馏成一个可调用的角色文件。

把这个文件装进 Codex，就成了 AI Agent 的“默认人格”。

从此，每次让 Agent 输出内容，它都是以你的方式在思考和表达。

Distilly 把人格拆成六层：

text

Layer 1: 红线    ← 你绝不会说/做的事（底线）

Layer 2: 身份    ← 你是谁，专业定位是什么

Layer 3: 语感    ← 语言风格、惯用词、节奏感

Layer 4: 决策    ← 面对复杂问题的思考路径

Layer 5: 社交    ← 协作方式、沟通偏好

Layer 6: 进化    ← 使用中实时累积的修正记录

         +

工作技能模块：

  - 覆盖领域    你擅长的领域边界

  - 标准流程    你处理任务的固定步骤

  - 输出偏好    你偏好的格式、长度、结构

  - 经验库      你的案例与判断

这套人设不是死板的配置。

它支持新文件自动差异分析并合并，对话里的即时纠正会立刻生效，版本会自动归档、随时回滚。

每当你说“这不是我的风格，我通常会……”，这句话会直接写入第六层。下次它就会避开同样的错误。

它一直在向你学习。

给“数字分身”喂料，素材比例很有讲究：

text

素材类型          占比    目的

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

你写过的文章      40%    表达层（怎么说）

重要决策记录      25%    决策层（怎么想）

工作方法论文档    20%    执行层（怎么做）

沟通样本（脱敏）  15%    人际层（怎么协作）

素材要多样，这是关键。

只放文章，蒸出来的是写作腔调，不是决策方式；只放方法论，蒸出来的是标准作业程序，不是活人。

你提供的素材越立体，蒸出来的分身越像你。

把蒸馏结果存入 Obsidian，让全系统都能调用：

Bash

# 把 Distilly 产出放进 Obsidian SKILLS 目录

cp -r distilly/output/my-profile/ ~/my-wiki/skills/self/

# 在 AGENTS.md 中注册：

## 默认Persona规则

- 内容输出类任务 → 加载 skills/self/persona.md

- 技术决策类任务 → 加载 skills/self/tech-decision.md

- 如果用户纠正了我的风格 → 立即写入 skills/self/correction-log.md

从这一刻起，你的本地知识库既存放思想图谱，也躺着你的人格副本。AI 替身开始成形。

执行层的完整能力如下：

text

Codex 引擎

  ├──  Skills工具箱（会做什么）

  │     ├── 调研写作

  │     ├── 项目规划

  │     ├── 会议整理

  │     ├── 代码审查

  │     └── 跨平台连接

  │

  └──  Distilly Persona（怎么做这件事）

        ├── 用你的框架思考

        ├── 用你的风格输出

        ├── 在你的边界内决策

        └── 持续学习你的纠正

技能决定“能做什么”，人格决定“怎么做”。两者合一，才是真正属于你的 AI 代理人。

模块三：交付层——让飞书成为你和 AI 的神经中枢

知识层和执行层都跑在本地机器上，可你不总守在电脑前。

在地铁、会议室、饭桌上，灵感一闪而过，或者急需一个任务结果，都打不开电脑。

要是有团队，知识和成果又该怎么流向其他人？

飞书交付层解决的，正是这两个问题：

随时随地访问你的 AI 操作系统

结果自动流向正确的人和地方

3-A｜ feishu-bridge：把手机变成远程操作台

普通的 AI Bot，只是个聊天窗口。

feishu-bridge 却不一样。

它把 AI 编程助手的每一项能力——实时流式输出、待办进度追踪、Agent 分发状态、Context 用量监控、配额告警——原生渲染到飞书消息卡片里。

text

┌─────────────────────────────────────────────┐

│  📋 正在分析竞品报告...                        │

│                                             │

│  ◉ 读取文档结构         ← 实时进度             │

│  ☑ 提取关键数据   ✓                           │

│  ☑ 与已知信息比对 ✓                           │

│  ◻ 生成对比分析         ← 进行中              │

│  ◻ 写入 Obsidian                             │

│                                             │

│  [✅ 继续]  [⏸ 暂停]  [❌ 终止]              │

│                                             │

│  Context: 38K / 200K  ·  预计完成: ~4min    │

└─────────────────────────────────────────────┘

text

你在外面，掏出手机，发一条消息：“帮我分析一下今天剪藏的那篇竞品文章”。

然后把手机放回口袋，继续忙自己的事。

5 分钟后，手机震动了。

飞书卡片告诉你：分析完成，已写入 Obsidian，飞书文档链接在这里。

你的本地电脑，在你不在的时候，一直在工作。

安装（推荐用 npm 全局安装）：

Bash

npm i -g @modelzen/feishu-codex-bridge

# 启动控制台

feishu-codex-bridge web

# → 扫码绑定飞书应用 → 完成

三种权限模式，按信任等级选择：

text

plan        → 只规划，不执行。适合公开项目/首次测试

auto-edit   → 可修改文件，危险操作需确认。适合日常工作

danger      → 绕过所有确认直接执行。适合个人信任环境

text

建议先从 auto-edit 开始，它在自动化程度和安全性之间取得了最佳平衡。

3-B｜qiaomu + lark-cli：让 Agent 真正操作飞书，而不只是聊天

聊天和操作，是两码事。

聊天：Agent 告诉你“可以去创建一个飞书文档”。

操作：Agent 直接帮你建好文档、填上内容、发给指定的人。

qiaomu-feishu-lark-agent 加上官方的 lark-cli，赋予了 Agent 真正操作飞书工作空间的能力。

lark-cli 的能力边界（这才是它真正的价值）：

Bash

# 消息——直接发

lark-cli msg send --chat-id xxx --text "报告完成，请查收"

# 文档——直接造（从 Obsidian Markdown 一键转换）

lark-cli doc create \

  --title "AI Agent调研报告" \

  --from-md ~/my-wiki/wiki/concepts/AI-Agent.md

# 飞书文档→回流Obsidian（双向同步）

lark-cli doc export --doc-id xxx --format md \

  > ~/my-wiki/raw/feishu-$(date +%Y%m%d).md

# 任务——直接创建

lark-cli task add \

  --title "跟进FDE项目方案" \

  --due "2026-09-15" \

  --assignee "ou_xxx"

# 日历——直接预约

lark-cli cal add \

  --title "AI系统复盘会" \

  --start "2026-09-10 15:00" \

  --end "2026-09-10 16:00"

最关键的一条命令——Obsidian ↔ 飞书双向同步：

Bash

# Obsidian Wiki 页面 → 飞书文档（一键）

lark-cli doc create \

  --from-md ~/my-wiki/wiki/concepts/目标页面.md

# 飞书文档 → 流回 Obsidian raw/（一键）

lark-cli doc export --doc-id xxx --format md \

  > ~/my-wiki/raw/feishu-import.md

这意味着：你的 Obsidian 是知识的“母库”，飞书是知识的“展示面”。两者实时同步，互为镜像。

3-C｜飞书 Multi-Agent：让不同任务找到对应专家

现在你有了强大的执行能力（Codex + Skills + Persona）。

现在你有了随时随地触达的手段（feishu-bridge）。

现在你有了操作飞书的能力（qiaomu + lark-cli）。

最后一块拼图：把这些能力分配给不同角色，让各司其职。

这就是飞书 Multi-Agent 的价值——一 Bot 多 Agent，群聊隔离，Agent 间可互相通信协作。

text

你的飞书工作空间

│

├── 私聊「主控」          ← 你的所有需求，发这里

│     Main Agent（路由器）

│     接收 → 分析任务类型 → 路由到对应群组

│

├── 群聊「调研室」         ← Research Agent

│     接入：content-research-writer Skill

│     读取：wiki/ 已有知识

│     写入：raw/research/（回流Obsidian）

│

├── 群聊「内容工厂」        ← Writer Agent

│     接入：Distilly 你的 Persona

│     读取：调研室的产出

│     写入：飞书文档 + raw/articles/

│

├── 群聊「开发空间」        ← Coder Agent

│     接入：gh-fix-ci + pr-review-ci-fix

│     读取：GitHub PR/CI 报告

│     写入：wiki/engineering/

│

└── 群聊「知识整理」        ← Wiki Agent

      接入：obsidian-skills

      读取：所有 raw/ 输入

      写入：维护整个 wiki/ 体系

text

Agent 间通信，是任务流转的关键。

text

你的一句话 → “帮我写一篇关于 AI Agent 的深度文章”

Main Agent 分析 → 这需要先调研，再写作

  ↓

调研室 Research Agent → 执行调研 → 写入 raw/

  ↓ 自动通知

内容工厂 Writer Agent → 读取调研结果 + 你的 Persona → 写文章

  ↓ 自动通知

你的私聊 ← “文章完成，飞书文档链接：xxx”

全程你只说了一句话。

text

交付层的完整闭环：

text

你（手机飞书）

  ↓ 发出需求

⑬ feishu-bridge → 本地 Codex 接收任务

  ↓ 执行

② Skills + ⑤ Persona → 调用能力，用你的风格处理

  ↓ 读取知识

⑥ Obsidian Skills → 从 Wiki 知识库获取上下文

  ↓ 产出结果

⑫ qiaomu + lark-cli → 写入飞书文档/创建任务/发送消息

  ↓ 知识回流

⑭ llm-wikid → 结果写入 raw/ → 更新 Wiki

  ↓ 汇报完成

⑬ feishu-bridge → 手机飞书收到完成卡片

text

## 模块四：AGENTS.md——你的 AI 操作系统宪法

如果说 CLAUDE.md 是知识体系的图纸，那 AGENTS.md 就是整个系统的宪法。

它定义的是：任何一个 Agent 被激活时，应该如何行动。

这不是给用户看的，这是给你的 AI 系统自己看的。

AGENTS.md 终版结构：

Markdown

# MASTER AGENTS.md

# [你的名字]的 AI 超级个体操作系统

---

## 系统身份

我是 [你的名字] 的 AI 操作系统。

知识中台：Obsidian（~/my-wiki）

执行引擎：Codex

协作交付：飞书

---

## 知识层规则

- 所有处理结果必须回流到 raw/ 或对应 wiki/ 页面

- 读取知识时优先使用 wiki/ 已有内容，避免重复生成

- 新的实体/概念自动创建对应 wiki/ 页面

---

## Persona 加载规则

- 内容输出类任务 → 加载 skills/self/ + skills/writing/

- 技术决策类任务 → 加载 skills/tech/

- 战略规划类任务 → 加载 skills/mentor/

- 纠正记录 → 即时写入 skills/self/correction-log.md

---

## Skills 调用优先级

1. 先检查 wiki/ 中是否已有相关知识

2. 调用对应 Skill 执行任务

3. 结果写入 Obsidian

4. 通过 lark-cli 同步到飞书（如需要）

---

## 飞书 Agent 分工

- 私聊@Bot → Main Agent → 路由分发

- 调研室群 → Research Agent（content-research-writer）

- 内容工厂群 → Writer Agent（Persona + wiki 知识库）

- 开发空间群 → Coder Agent（gh-fix-ci + pr-review）

- 知识整理群 → Wiki Agent（obsidian-skills）

---

## 自动化规则

- 持续监控：raw/ 有新文件 → 立即触发 llm-wikid 处理

- 周期任务：wiki/index.md 保持更新

- 质量检查：扫描孤立节点，标记 #待完善

---

## 质量标准

（继承自 CLAUDE.md 的 Wiki 质量规则）

（继承自 Distilly Persona 的输出风格规则）

Markdown 结束

这份文档，是你系统的“一句话真相”。

任何新加入的 Agent，读完它，就知道自己身处一个怎样的系统，应该如何行动。

## 模块五：三大实战场景——系统跑起来后，你能做什么

理论讲得够多了。

来看看这套系统在真实生活里，究竟是什么感觉。

### 场景一：从一个想法到一篇发出去的文章

text

起点：你在地铁里，刷到一篇关于 FDE 角色的推文，觉得很有意思

      → 用 Web Clipper 一键剪藏到 raw/

中间（系统自动完成，你什么都不用做）：

  ↓ llm-wikid 处理推文内容

  ↓ 发现“FDE”在 wiki/concepts/ 中已有页面

  ↓ 增量更新页面，补充新的观点

  ↓ 交叉链接到 wiki/entities/相关公司、wiki/concepts/Agent

到了公司，你打开飞书对主控 Bot 说：

  “帮我写一篇深度文章，主题是 FDE 角色在 AI 时代的价值”

系统运转：

  → Main Agent 路由到「调研室」

  → Research Agent 读取 wiki/concepts/FDE.md（已有知识）

    + 补充网络最新资讯（增量）

  → 通知「内容工厂」

  → Writer Agent 加载你的 Distilly Persona

  → 用你的框架思考，用你的语言写作

  → 通过 lark-cli 创建飞书文档

  → 飞书文档链接推送到你的私聊

终点：你打开飞书文档，微调两处，发布。

      文章写入 raw/articles/ → Wiki 再次更新

      你的知识图谱，又厚了一点。

总耗时：你自己做的事，不超过 10 分钟。
text

### 场景二：一次会议，变成一套行动体系

text

起点：一次重要的产品会议结束

      → 把会议纪要文字发给主控 Bot

系统运转：

  → Planner Agent 调用 meeting-notes-and-actions Skill

  → 提取行动项 → lark-cli task add（飞书任务自动创建，含截止日期）

  → 提取人名 → 更新 crm/（对应人脉档案）

  → 提取讨论的产品概念 → 更新 wiki/concepts/

  → 提取决策记录 → 写入 journal/YYYY-MM-DD.md

  → 生成结构化会议纪要飞书文档

  → 发送给所有与会者

终点：会议结束 30 分钟后，所有人都收到了清晰的纪要和各自的任务。

      知识沉淀到 Obsidian。

      下次开会，Wiki 里已经有上次会议的决策背景。

这就是“组织记忆”的雏形。
text

### 场景三：你出差三天，系统独立运转

text

起点：你出发前告诉主控 Bot：

      “我三天后回来，帮我把这个方向的资料持续收集整理”

系统运转（你不在的三天）：

  → Wiki Agent 持续监控 raw/（你的关注源自动推文/RSS/关注账号）

  → 每有新内容进入 raw/ → llm-wikid 处理 → Wiki 更新

  → 每天生成一份「知识增量日报」→ 推送到你飞书

  → 如遇重要内容 → feishu-bridge 推送 [重要] 卡片

你回来：

  → 打开飞书 → 三天的知识增量摘要

  → 打开 Obsidian → 知识图谱扩展了几十个节点
text

总结

这套系统把“能做什么”和“怎么做”统一在一起，让 AI 不再是一个不懂你的通用工具，而是一个懂你的风格、按你的方式思考、为你工作的数字分身。

# 失联三天，AI 外脑却在“加班”

试着下这样一条指令：“把过去三天里最核心的洞见，整理成一份报告。”  
系统会在二十分钟内把它交到你手上。

哪怕你脱离网络整整三天，系统一刻也不会歇工，知识还在持续沉淀。

---

## 模块六：系统的天花板，以及如何冲破

### 你迟早会撞上的第一堵墙

任何人搭建这套系统，总会在某个时刻碰到同一个问题：

系统越来越庞杂，反而越看不清它到底在跑什么逻辑。

这不是你的能力短板，而是所有复杂系统的通病。

赚钱之法只有一个：让 AGENTS.md 保持最新。

把 AGENTS.md 当成你和系统签署的协议。系统做的每一件事，都要能在文档里找到对应的规则。一旦系统做出了让你意外的行为，打开 AGENTS.md，把你的新理解补充进去。

系统越透明，这份协议就越精确。

---

### 把 Distilly 蒸馏从“你”扩展到“整个知识体系”

第一阶段，你蒸馏的是你自己。

第二阶段，蒸馏的对象可以更广：

```text
优先级    蒸馏对象           存储路径              调用场景
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
P0       你自己             skills/self/          所有输出任务
P0       你的核心导师       skills/mentor/         战略决策类
P1       你的写作风格       skills/writing/        文章创作类
P1       你的技术决策模式   skills/tech/           技术选型类
P2       行业KOL的框架      skills/kol-xxx/        特定领域判断
P3       离职同事的方法论   skills/colleague-xxx/  组织知识留存
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

还有一点要单独拿出来讲：最值得蒸馏的，不是那些“名人大V”，而是你处于巅峰状态时的决策逻辑。

你写过的最好那篇文章，你做过的最明智的一个抉择，你最有洞见的那次复盘——把那个“状态最好的你”凝固成一个 Persona。

以后每次产出，都从那个最佳状态出发。

---

### 如何判断系统已经成熟？

不要去数工具有多少个，也别去数装了多少个 Skills。只看两点。

第一点：你是否开始主动往系统里投喂内容？

如果你还在犹豫“要不要用”，说明还没成熟。如果你开始自发地想“把这个东西存进去”，说明已经成熟。

第二点：系统吐出的知识，是否在反向指导你的决策？

如果 Wiki 里的内容只是被存档，从来不被翻阅，系统还没成熟。如果你在做决策时，会下意识想去 Wiki 查一查，系统已经成熟。

真正把这套系统搭好的人，会发现一件比笔记升级更有用的事：一个用得越多越聪明、无需人工运营的系统。

这就是知识的复利，而复利，需要时间。

---

### 尾声

Paul Graham 说过一句话，我觉得特别适合所一直想干点事的人：

“获得创业点子的方法，不是试着去想创业点子。”

你越是正襟危坐地“想”，越想不出来。

你只需要开始活在未来里，缺什么自然就会浮现。

这套系统也一样。你不需要先把它想透，再行动。

只做一件事：

把你近期看到的三篇让你觉得“挺有意思”的文章，丢进 raw/ 文件夹。

启动 llm-wikid，眼看着它们转化为 Wiki 里的首批节点，眼看着它们和既有内容产生关联，眼看着一个全新的思想节点在知识图谱里第一次点亮。

在那一刻，你会明白：这不是在配置软件，而是在打造一个会持续学习你、持续替你思考、持续替你积累的外脑。

而这个外脑，在你入睡之后，依然在运转。

---

你的 AI 操作系统

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

模块一  知识层   →  llm-wikid

                   Obsidian 技能集

                   Agent Client 插件

                  [ 让大脑自主生长 ]

模块二  执行层   →  awesome-codex-skills

                   Distilly

                  [ 技能与人格融合，成就真正代理人 ]

模块三  交付层   →  feishu-bridge

                   qiaomu + lark-cli

                   飞书 Multi-Agent

                  [ 结果随时就位 ]

模块四  宪法层   → AGENTS.md

                  [ 系统的核心宪章 ]

模块五  实战层   → 三大场景

                  [ 系统活跃之后，你能做什么 ]

模块六  进化层   → 扩展蒸馏 + 成熟标志

                  [ 突破天花板的路径 ]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

现在，把你收藏的文章丢进 raw/ 文件夹。