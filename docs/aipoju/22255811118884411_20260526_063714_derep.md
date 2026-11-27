# AI 人生操作系统：今晚就能搭好的 Obsidian 库（附模板）

撰文：一只阿木木  
发布于：2026-05-26  
原文：https://wx.zsxq.com/dweb2/index/topic_detail/22255811118884411  

别再把文章收藏却不打开。跟着下面的顺序，今晚就能把 AI 请进你的 Obsidian 笔记库，让它自动帮你生成知识页面。

先说个真实情况——如果全靠自己摸索，搭建 vault 框架很容易花掉好几个小时，还会在“到底怎么分类”的纠结里反复打转。本文就是为了帮你绕过这个坑。

#Obsidian #知识库 #AI人生系统  

更多内容请移步飞书文档  
https://aaf55djl41.feishu.cn/wiki/CE2xw8ervio0ItkXtW9cgqIpnGd?from=from_copylink  

---

## 准备工作：只需这三样

不需要懂命令行（我会给出不碰终端的备选方案）。不需要懂 MCP（先用最简单的接入方式）。不需要懂 Python。

如果你想走完整的 Claude Code 路线，不需要是开发者，但得愿意打开一个终端。如果连终端都不想碰，每个环节我都会附上“无终端版”。

---

## 第一阶段：搭好物理骨架（约 10 分钟）

### 第一步：新建知识库

打开 Obsidian，点击左下角“管理库（Manage Vaults）”，再点“新建库（New Vault）”。

命名建议：用自己的名字，或者直接叫 LifeOS。不要叫 Obsidian，否则后面容易混淆。

选一个你熟悉的本地文件夹路径，点“创建”。

✅ 完成。一个空白知识库已经建好。

### 第二步：新建文件夹结构

在左侧文件区，依次新建以下文件夹。不要跳过，也不要随意改名——后面 AI 的配置就是按这些名称写的：

```
00-Inbox
01-Projects
02-Areas
03-Resources
04-Archives
05-Periodic
06-People
Templates
```

接着在 `03-Resources/` 下再新建两个子目录：

```
03-Resources/
├── wiki--我的第一个主题    ← 先建一个，名字换成你想研究的领域
└── ref--工具收藏           ← 普通参考资料
```

在 `wiki--我的第一个主题/` 下再新建三个子目录：

```
wiki--我的第一个主题/
├── raw
├── wiki
└── output
```

在 `00-Inbox/` 下再新建三个子目录：

```
00-Inbox/
├── fleeting    ← 闪念
├── clippings   ← 网页剪藏
└── voice       ← 语音转文字
```

整个库的物理骨架就这样搭完了。

### 第三步：安装三个核心插件

打开 Obsidian 设置（左下角齿轮图标）→“第三方插件”→“浏览”。

**Obsidian Web Clipper**  
这是浏览器扩展，不在插件市场里。去浏览器扩展商店搜索“Obsidian Web Clipper”安装。安装后点击扩展图标 → 设置，选择你的库名，默认保存路径改为 `00-Inbox/clippings`。它能把网页内容捕获并转为 Markdown，还能提取页面标题、标签等元数据。

**Obsidian Git**  
在插件市场搜索“Git”，安装“Obsidian Git”并启用。它把 Git 版本控制带进你的库，支持自动提交、拉取、推送，并在 Obsidian 内查看变更。

为什么需要 Git？因为你把 AI 请进来写文件之后，万一它写错了，你需要能“撤销”。Git 是你的安全网。

设置里把“自动提交间隔”改为 10 分钟。这样每 10 分钟你的库就有一个快照。

如果你从来没用过 Git：暂时跳过这一步，先把系统跑起来，第一周结束后再回来配置。不装不影响主流程。

**Templater**  
插件市场搜索“Templater”安装启用。后面的周期笔记模板要用到它。

---

## 第二阶段：写好三个核心文件（约 20 分钟）

这是整篇教程里最重要的部分。把这三个文件写好，AI 才真正“入住”你的库。

### 核心文件一：CLAUDE.md（AI 行为宪法）

在库根目录（最顶层，不在任何文件夹里）新建一个文件，命名为 `CLAUDE.md`。

它是整个设置的核心大脑，一个放在库里的纯 Markdown 文件，精确地告诉 AI 如何作为你的库助手行事。它定义了文件夹结构、你遵循的规范、调用哪些技能，以及任何塑造 AI 操作方式的偏好。

把以下内容复制进去，然后按照 `[ ]` 里的提示填入你自己的信息：

```markdown
# [你的名字]的人生操作系统 — AI 行为宪法

版本：1.0 | 创建：[今天日期]

---

## 我是谁

我是[你的职业/角色]，主要关注[你的1-2个核心领域]。

我同时管理工作项目、个人成长、生活事务和专业知识积累。

你是我的个人知识管理 agent，帮我维护这个 vault。

---

## Vault 结构

| 文件夹 | 用途 | 你的权限 |

|---|---|---|

| 00-Inbox/ | 所有新信息的统一入口 | 读写 |

| 01-Projects/ | 有截止日期的主动项目 | 读写 |

| 02-Areas/ | 持续维护的责任领域 | 读写 |

| 03-Resources/wiki--*/ | LLM-Wiki 知识子库 | wiki/目录读写，raw/目录只读 |

| 03-Resources/ref--*/ | 普通参考资料 | 读写 |

| 04-Archives/ | 完成或失活内容 | 只读 |

| 05-Periodic/ | 日/周/月/年笔记 | 读写 |

| 06-People/ | 人物档案 | 读写 |

| Templates/ | 笔记模板 | 只读 |

---

## 信息路由规则

收到任何新信息，按以下顺序判断：

1. 是可执行任务/项目决策？

   → 路由到 01-Projects/ 或 02-Areas/，创建 checkbox 任务

2. 属于已有 wiki 子库的知识片段？

   → 复制到对应 wiki 子库的 raw/，通知我运行 /ingest

3. 可以形成新研究主题（预计≥5篇相关源）？

   → 在 03-Resources/ 创建新 wiki--{主题}/ 子库

4. 普通参考资料，不需要 AI 编译？

   → 存入 03-Resources/ref--{类别}/

5. 涉及特定人物？

   → 更新或创建 06-People/{人名}.md

6. 以上都不符合？

   → 留在 00-Inbox/fleeting/，等周回顾人工判断

---

## 每次会话开始时，你要做的事

1. 读取 05-Periodic/daily/ 里今天的日记（如果存在）

2. 扫描 00-Inbox/ 里未处理的文件

3. 告诉我：今天有什么需要我关注的？

---

## 每个项目文件夹的标准结构

每个 01-Projects/ 下的项目必须有 PROJECT.md：

\`\`\`

---

status: active

deadline: YYYY-MM-DD

area: [关联领域]

---

## 项目背景

## 当前状态（上次更新：日期）

## 下一步行动

- [ ] 具体下一步

\`\`\`

---

## 你绝对不能做的事

1. 绝不删除任何文件（只能归档到 04-Archives/）

2. 绝不修改 raw/ 目录里的文件

3. 没有来源支撑时，不创造关联，标注"待确认"

4. 不确定时，问我，不要猜

5. 绝不把日记等私人内容摄入任何 wiki 子库

---

## 我的偏好

- 回答我用中文，简洁直接，不废话

- 我喜欢用类比解释复杂概念

- 帮我写内容时，模仿我的语气：[描述你的语气风格]

```

每次 AI 连接，它都能读取这个文件，以“已经了解你的世界”的状态开始工作。

### 核心文件二：SCHEMA.md（Wiki 知识架构）

进入你刚才建的 `03-Resources/wiki--我的第一个主题/` 文件夹，新建 `SCHEMA.md`：

```markdown
# [你的主题名] Wiki Schema

---

## 这个 wiki 是什么

编译关于[主题]的结构化知识库。

原则：不写我自己的观点，只编译来源于 raw/ 的内容。

---

## 页面类型

### concepts/（概念页）

- 命名：概念名称.md

- 必须包含：定义（1句话）、为什么重要、核心机制、相关概念链接、来源引用

- 禁止：在没有原文支撑的情况下添加推测

### sources/（来源摘要）

- 命名：YYYY-MM-DD_标题简称.md

- 必须包含：原始文件路径、核心主张（≤200字）、更新了哪些概念页

- 禁止：超过 300 字

### entities/（人物/机构/产品页）

- 命名：名称.md

- 必须包含：基本信息、与本主题的关系、关键观点/作品

### synthesis/（综合分析）

- 创建条件：≥3个来源支撑同一跨概念洞察

- 必须标注：基于哪些来源、哪些概念

---

## 每个页面的 frontmatter 标准

\`\`\`yaml

---

type: concept | source | entity | synthesis

created: YYYY-MM-DD

updated: YYYY-MM-DD

confidence: high | medium | low

last_verified: YYYY-MM-DD

source_count: 数字

---

\`\`\`

---

## 发现矛盾时

1. 两个相关页面都加 ⚠️ contradicts 标注

2. 在 synthesis/conflicts/ 创建记录

3. 不擅自决定哪个正确

---

## 绝对不做

- 修改 raw/ 里任何文件

- 创建没有来源支撑的页面

- 删除已有页面（只更新）

- 把不属于[主题]的内容摄入

```

把 Schema 文件视为最重要的文件——这一点决定了 wiki 的质量上限。

### 核心文件三：daily-template.md（每日日记模板）

在 `Templates/` 文件夹下新建 `daily-template.md`：

```markdown

---

date: {{date:YYYY-MM-DD}}

type: daily

week: {{date:YYYY-[W]WW}}

---

# {{date:YYYY年MM月DD日}}，{{date:dddd}}

---

## ☀️ 今日意图

今天最重要的一件事：

---

## 📥 今日捕获

<!-- 所有想法、信息、随手记都先写这里 -->---

## ✅ 任务

### 今天要做

- [ ] 

### 从昨天延续

<!-- AI 会自动从昨天的日记里搬过来 -->

---

## 📝 工作日志

<!-- 按时间记录今天做了什么 -->

---

## 🌙 今日复盘

完成了什么：

卡住在哪里：

明天的重点：

---

## 💡 值得提炼的洞察

<!-- 今天有没有产生值得存入 wiki 的知识？标记出来 -->

#distill-candidate

```

---

## 第三阶段：把 AI 接进你的库（三种方案可选）

这是整篇教程里技术含量最高的部分。我给你三个方案，从易到难，选适合你的一个。

### 方案 A：免终端版（适合完全不懂技术的读者）

**工具：** Claude.ai 网页版（需要 Claude Pro）

**接线方式：** 手动复制粘贴（虽然有点 low，但够用）

**具体做法：**

1. 打开 Claude.ai，开始新对话  
2. 把 CLAUDE.md 的内容复制，粘贴进对话框，发送  
3. 然后说：“你已经了解我的 vault 结构了。现在我需要你帮我处理以下内容：”  
4. 把你要处理的笔记内容粘贴进来  

**优点：** 零配置，今天就能用  

**缺点：** 每次对话都要重新粘贴 CLAUDE.md（或者创建一个 Claude Project，把 CLAUDE.md 存在 Project Instructions 里，就不用每次粘贴了）

Claude Project 方案：在 Claude.ai 里创建一个 Project，命名为“我的 LifeOS”，在“Project Instructions”里粘贴 CLAUDE.md 内容。之后所有对话都在这个 Project 里进行，Claude 会记住你的库规则。

### 方案 B：MCP 方案（适合有一点技术基础的读者）

**工具：** Claude Desktop + MCPVault  

**核心原理：** Server 把你的 Obsidian vault 暴露给 Claude。Claude 只能访问你明确配置的 vault 目录。集成直接使用你的本地 Markdown 文件。  

而且有一个超级方便的特性——Obsidian 甚至不需要在运行。

**安装步骤：**

第一步：安装 Node.js（去 nodejs.org 下载安装，全程下一步即可）  
第二步：安装 Claude Desktop（去 claude.ai/download 下载）  
第三步：配置 MCP。打开终端（Mac 是 Terminal，Windows 是 PowerShell），粘贴：

```bash
claude mcp add-json obsidian-vault '{
  "type": "stdio",
  "command": "npx",
  "args": ["-y", "@bitbonsai/mcpvault@latest", "/你的vault完整路径"]
}' --scope user
```

把 `/你的vault完整路径` 替换成你实际的 vault 路径。

Mac 示例：`/Users/你的名字/Documents/LifeOS`

Windows 示例：`C:\Users\你的名字\Documents\LifeOS`

第四步：重启 Claude Desktop。

第五步：测试连接。在 Claude Desktop 里输入：

“请列出我 Obsidian vault 的根目录结构”

如果看到你的文件列表，说明连接成功了。

**安全说明：** 只有你明确放进 prompt 的文件内容才会发送给 AI 服务商。Agent 是在本地读取文件的，不会批量上传整个 vault。话虽如此，任何你粘贴进 Claude 对话的内容都会经过 Anthropic 的服务器——如果你需要完全隐私，考虑本地模型。

### 方案 C：Claude Code 完整版（适合愿意用终端的读者）

这是最完整的方案，也是 Karpathy 本人使用的方式。实际操作中，LLM agent 开在一侧，Obsidian 开在另一侧。LLM 根据对话做出修改，你实时浏览结果——跟随链接，查看知识图谱，阅读更新的页面。Obsidian 是 IDE；LLM 是程序员；wiki 是代码库。

**安装步骤：**

第一步：安装 Claude Code。打开终端：

```bash
npm install -g @anthropic-ai/claude-code
```

第二步：安装 Obsidian Skills（Obsidian CEO 开源的 AI 技能库）。

把这个 repo 的内容添加到你 Obsidian vault 的 `/.claude` 文件夹里（或者你用来运行 Claude Code 的那个文件夹）。

```bash
cd /你的vault路径

git clone https://github.com/kepano/obsidian-skills.git .obsidian-skills-temp

cp -r .obsidian-skills-temp/skills .claude/skills

rm -rf .obsidian-skills-temp
```

没有这些 Skills，Claude Code 可能会创建格式错误的笔记——比如不知道用 YAML frontmatter，或者不知道 `[[wikilink]]` 是 Obsidian 的内部链接语法。

第三步：在 vault 目录里启动 Claude Code：

```bash
cd /你的vault路径

claude
```

Claude Code 启动后，会自动读取根目录的 CLAUDE.md，立刻知道你的整个系统规则。

这个组合——技能（Skills）+ Claude 指令（CLAUDE.md）直接住在你的 vault 里——让 Claude 从一个通用 AI 变成了一个理解你的具体系统、遵守你个人规范的定制助理。

---

现在，打开 Obsidian，从第一步开始。今晚就能跑通。

# 第四部分：点火——首次让系统跑起来

框架已经搭好，系统提示词也写完了，AI 接口已经对接。接下来，最关键的一步来了：让它真的动起来。

我会按照实际使用的先后顺序，带你跑通三个核心场景。

### 初步整理收件箱（约 5 分钟）

先挑 3 到 5 篇你迟迟未读的文章，用 Web Clipper 抓取并存入 00-Inbox/clippings/ 目录。

接着启动 Claude，输入以下指令：

text

请处理 00-Inbox/clippings/ 目录下的新增条目。

对每个文件执行：

1. 判定内容类型（知识/任务/参考）

2. 依据 CLAUDE.md 中的路由规则，指出其归属位置

3. 若属于你的 wiki 主题[你的主题名]，将其移入对应的 raw/ 文件夹

处理完毕后，输出一份处理报告。

AI 接着会逐一读取并分类，把每条的目的地告诉你。你只需审核、确认或修改。

首次运行时，AI 大概能正确路由 70% 到 80% 的条目。剩下的 20% 到 30% 需要你亲自调整——这不算失败，而是在向 AI 传授你的偏好。每次手动修正后，在 CLAUDE.md 中增写一条规则，系统会越来越精准。

### 首次将内容导入 Wiki（约 10 分钟，AI 工作你观看）

确认 wiki--我的第一个主题/raw/ 文件夹中已存入至少 3 篇文章（即上一步刚路由过去的那些）。

接着对 Claude 下达指令：请对 03-Resources/wiki--[你的主题名]/ 执行 /ingest 操作。

具体步骤如下：

1. 先读 SCHEMA.md，掌握 Wiki 的编写规范

2. 把 raw/ 目录下全部文件读一遍

3. 在 wiki/ 目录里新建概念页和来源摘要页，并打通交叉链接

4. 刷新 index.md（若不存在则新建）

5. 在 log.md 中登记本次导入情况

做完之后，告诉我：新建了多少页面？提取出哪些核心概念？有没有出现需要你裁决的矛盾？

随后你只需旁观。摄入期间，大模型会阅读来源、与你交流心得、撰写来源摘要、更新 10 到 15 个相关页面、刷新索引、在日志中追加记录。

当 AI 把你的第一篇文章转化为一张 Wiki 页面——配备正确的 wikilink、frontmatter、标签和 callout，并且在「Notes」栏自动将其与 Wiki 中另一个概念关联起来——你才会真正领略这套系统的威力。Wiki 越丰富，你越会注意到那些此前从未察觉的知识关联。

### 搭建日常工作流（5 分钟设置，长期受益）

在 Obsidian 设置里找到 Templater，把模板文件夹指向 Templates，并打开「新建文件时触发 Templater」选项。

接着在 05-Periodic/daily/ 文件夹上点右键，选「新建笔记」，套用 daily-template 模板。

你的第一篇日记就此诞生。

每天早晨（约 2 分钟）：

- 新建当天的日记
- 在「今日捕获」栏随手写下冒出来的想法
- 对 Claude 说：「读读今天的日记，告诉我哪些需要注意，并把昨天日记里的未完结任务带过来」

每天晚上（约 3 分钟）：

- 在「今日复盘」里回答三个问题
- 如果看见带有 #distill-candidate 标记的内容，对 Claude 说：「处理今天日记中的 distill-candidate，判断它们该归入哪个 Wiki 子库」

每次对话开始时：打开今天的日记、扫描 Inbox 中未处理的笔记、检查标记为 needs-review 的内容。每次对话结束时：把本次会话的摘要写进今天的日记。这是系统真正「学习」的核心机制。

# 第五部分：避坑指南——真实用户踩过的坑（必读）

这部分必须放在这里。只看成功案例，一旦踩坑就容易失去信心。

### 坑一：MCP 配置文件位置找不着

很多人会栽在这个坑里：Claude Code 的配置文件位置会随版本更新而变动，网上很多文档已经失效。

如果你配置了 MCP，但 Claude 报告找不到 Vault，不妨运行下面这条命令，看看当前版本该用哪个配置文件：

Bash

claude doctor

查看输出中的 MCP Config Diagnostics 部分，它会明确指向正确的配置文件。

### 坑二：Windows 系统下无法直接运行 npx

Windows 上，Claude Code 有时候无法直接执行 npx。

解决办法：在 MCP 配置里把 npx 换成 npx.cmd，或者使用完整路径。

Windows 上只要出现 MCP 连接故障，最快的办法是先切到方案 A（Claude Project 网页版），先把整个系统跑通，再回来攻克 MCP 问题。

### 坑三：首次导入后，Wiki 看起来太空

这是最常见的「以为自己搞砸了」的误会。

若 raw/ 文件夹里只有 2 到 3 篇文章，Wiki 只会生成 5 到 8 个页面，页面间交叉链接也很少——这完全正常。

真正的实践者每天喂入 1 到 3 篇文章。Wiki 的密度需要时间沉淀。等到第 10 篇文章，你开始看到真正的网络；等到第 30 篇，Wiki 会向你展示那些你自己都未曾注意到的连接。

判断 Wiki 是否正常运作，标准不是页面总数，而是：每新增一篇文章，是否更新了已有页面？有更新就说明系统在积累，没有更新才需要排查配置。

### 坑四：Inbox 堆积如山

第一周结束时，你可能会发现 Inbox 里已经堆了 40 多条笔记，AI 尚未处理。

两百条未处理的笔记积压，会让 AI agent 变得一团混乱。

解决方案：每天处理，不让 Inbox 积压超过 10 条。如果实在忙不过来，就降低标准——并非每条都要路由，Inbox 里的内容可以在周回顾时批量处理，或直接删除。

00-Inbox/fleeting/ 中的闪念笔记，每周五清空一次——该保留的保留，不知该放哪的直接删掉，别让「以后可能有用」的心理变成负担。

### 坑五：AI 擅自修改 raw/ 目录下的文件

这是最严重的问题。出现了别慌。

这就是为什么第一步要安装 Obsidian Git：打开 Obsidian Git 的 Source Control View（左侧边栏），找到被修改的文件，右键选择「Discard Changes」，或运行下面这条命令：

Bash

git checkout -- 03-Resources/wiki--你的主题/raw/

随后在 CLAUDE.md 里把「绝对不能修改 raw/ 目录」这条规则加粗，并放到最顶部。

# 第六部分：一周后，你的系统会长成什么样

如果你完整按照教程走下来，一周后你的系统应该是这样的：

你将迎来第一个真正有价值的时刻：

你向 Wiki 提问，得到的答案不是泛泛的网络通答，而是基于你过去两周阅读内容的综合。

Claude 会读取热缓存（最近上下文），扫描索引，深入相关页面，综合出答案。它引用的是具体的 Wiki 页面，而非训练数据。

那个时刻，你才会真正理解整个系统在说什么。

### 今天就能做的最小动作

如果你读到这里，仍觉得「太多了，不知从何下手」——

那就只做这一件事：

用 Web Clipper 把三篇你最近想读的文章抓进 Obsidian，打开 Claude，告诉它：

我正在搭建 Obsidian + AI 知识管理系统。

这是我的 Vault 结构说明：[粘贴你的 CLAUDE.md 内容]

我目前 00-Inbox/clippings/ 里有三篇文章：

[列出三篇文章标题和正文]

请帮我判断这三篇文章的类型，以及在我的系统里该放哪里。

就这一件事，三分钟就够了。

接着看 Claude 怎么回复。那个回复，会告诉你下一步该改进 CLAUDE.md 的哪部分。

# 结语：真正的成功标准不是系统建好了

最后说一件比技术更重要的事。

很多人搭好了系统，两周后又放弃了。

不是因为系统不好，而是因为他们把「建系统」当成了终点，而非起点。

这套设置给你的，是一个能让 Claude 在其中工作的个人知识库。你的笔记、结构、规范，全都成了 Claude 带入每次交互的上下文。你越通过 CLAUDE.md 和自定义技能把它打磨得细致，它就越能反映你真正的思考和工作方式。

你需要的不是一个完美系统，而是一个能持续进化的系统。

它需要一点时间才能按照你想要的方式运行，但它真的会改变你每天使用 Obsidian 的方式。如果你试试——希望它对你也一样。

什么设计是对的，什么翻了车，Wiki 第一次让你看到自己都没注意到的知识连接是什么感觉。

三个月后，不管跑通了还是翻了车——来评论区告诉我。