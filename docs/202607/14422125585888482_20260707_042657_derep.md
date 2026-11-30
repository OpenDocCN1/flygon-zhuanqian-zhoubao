# ﻿# Obsidian 碎片自动生长：Skills + Codex + Wiki 知识网实操复盘

XXX —— 公开构建我的 AI 第二大脑

## 开篇自测：你的 Obsidian 库为什么会“死”？

打开你的 Obsidian 资料库，先回答三个问题：

> **1.** 你的 Inbox 文件夹里，此刻还沉睡着多少条未处理的笔记？  
> **2.** 你上一次从资料库里调出笔记，并用它支撑实际决策，是什么时候？  
> **3.** 资料库里有多少条“孤岛笔记”——既没加双向链接，也没打标签，更没有被其他笔记引用？

大多数人的回答高度一致：Inbox 里积压着几十条，最后一次检索还是上个月，孤立笔记比例超过 60%。

这不关乎勤奋，而是系统设计的缺陷。

完全靠人工维护的知识库，存在三个结构性缺陷：

- 输入节奏超过消化节奏，Inbox 长期堆积；
- 笔记之间缺乏自动关联，孤立笔记增多，知识图谱流于形式；
- 缺少定期梳理机制，旧笔记沉底，鲜有人再次查看。

text

Plain

```Plain
缺陷 1：输入速度 > 处理速度
```

我们要做的，是给知识库装上一台“自动运转的引擎”。

核心理念：让大模型充当维护者，Obsidian 只做查看器，全部知识以相互关联的 Markdown 文件保存，不再被困在聊天记录里。

完整内容请移步

---

### 一、三层架构概述

AI 深度阅读实验室的自动化体系，共分三层：

第一层：理解层（obsidian-skills）

       → 让 AI Agent 真正“读懂”Obsidian 格式

       → 解决：AI 生成的内容破坏 wikilink、frontmatter、canvas 格式

第二层：操作层（obsidian-cli）

       → 让 AI Agent 直接读写 Vault

       → 解决：Agent 与 Vault 之间的操作通道问题

第三层：维护层（Codex + obsidian-wiki）

       → 实现 Inbox 自动清理、链接自动建立、索引自动重建

       → 解决：人工维护的时间成本和遗忘问题

三层缺一不可。只有第一层，Agent 能读但格式乱；只有第二层，Agent 能写但不懂 Obsidian 逻辑；只有第三层，有自动化但写出来的内容不符合 Obsidian 规范。

### 二、五大 Obsidian Skills 深度解析

kepano/obsidian-skills 仓库提供五个 skill，每个 skill 针对一种特定的 Obsidian 文件格式或能力，每个 skill 是一个包含 SKILL.md 文件的独立文件夹。

因为遵循开放的 Agent Skills 规范，这些 skills 可以与 Claude Code、Codex CLI、Gemini CLI 以及任何其他兼容 Agent 配合使用——不局限于 Anthropic 的工具链。

在进入操作之前，必须深度理解每个 skill 的边界和触发时机。

#### 技能一：obsidian-markdown，AI 撰写 Obsidian 笔记的“语法老师”

obsidian-markdown skill 帮助 Agent 创建和编辑带有 wikilinks、embeds、callouts、properties 以及其他 Obsidian 特有语法的 Obsidian Flavored Markdown。它在处理 Obsidian 的 .md 文件时触发，当用户提到 wikilinks、callouts、frontmatter、tags、embeds 或 Obsidian 笔记时使用。

为什么这个 skill 是基础？

Claude Code 默认不了解 Obsidian 的专有文件格式。当它创建笔记时，可能会破坏 wikilink 语法；当它编辑 .base 文件时，会生成无效的 JSON；当它写 .canvas 文件时，输出的内容根本无法在 Obsidian 中打开。如果没有这个 skill，Claude 可能会写出标准 Markdown 链接格式（[笔记名称](笔记名称.md)），这会破坏 Obsidian 的图谱视图和反向链接。

obsidian-markdown 覆盖的核心语法：

```markdown
# Obsidian 风格 Markdown 关键规则

## Wikilinks（内部链接）

正确：[[笔记名称]]

错误：[笔记名称](笔记名称.md)

## 带别名的 Wikilink

[[笔记名称|显示文字]]

## Embeds（嵌入）

![[笔记名称]]           # 嵌入完整笔记

![[笔记名称#章节标题]]  # 嵌入指定章节

![[图片.png]]           # 嵌入图片文件

## Callouts（标注块）

> [!info] 信息标注

> 这里是内容

> [!warning] 警告

> 请注意这件事

> [!tip] 技巧

> 实用提示

## Properties / Frontmatter

---

type: atom

date: 2026-06-13

tags: [concept, business]

status: active

---

## 标签规则

#单个标签

#嵌套/标签/结构
```

激活方式：

Bash

# 在 Claude Code / Codex 会话中

/obsidian-markdown

# 之后所有生成的 .md 内容都会遵循 OFM 规范

#### 技能二：obsidian-cli，AI 操作 Vault 的“双手”

obsidian-cli 让 Agent 能够通过 Obsidian CLI 读取、创建、搜索和管理笔记、任务、属性等，还涵盖插件和主题开发，包括重载插件、运行 JavaScript、捕获错误、截图和检查 DOM 等操作。

使用时需通过 CLI 与正在运行的 Obsidian 实例交互，前提是 Obsidian 已打开。

完整命令分类速查表：

```bash
# ─── 文件操作 ───────────────────────────────

obsidian read file="路径/文件名.md"        # 读取文件内容

obsidian create name="路径/文件名"          # 创建新笔记
  content="内容"
  template="模板名"

obsidian append file="文件名" content="追加内容"  # 追加内容

obsidian delete file="文件名"              # 删除文件

# ─── 搜索 ────────────────────────────────────

obsidian search query="关键词"            # 全文搜索

obsidian search tag="标签名"              # 按标签搜索

obsidian search property="status" value="active"  # 按属性搜索

# ─── 属性管理 ────────────────────────────────

obsidian property:set file="文件名"       # 设置属性
  name="status" value="done"

obsidian property:get file="文件名"       # 读取属性
  name="status"

# ─── 链接与图谱 ──────────────────────────────

obsidian backlinks file="文件名"          # 查看反向链接

obsidian tags                             # 列出所有标签

obsidian links file="文件名"             # 查看出链

# ─── 任务管理 ────────────────────────────────

obsidian tasks:list file="文件名"        # 列出任务

obsidian tasks:complete file="文件名"    # 标记任务完成
  line=3

# ─── 每日笔记 ────────────────────────────────

obsidian daily:read                       # 读取今日笔记

obsidian daily:append content="内容"     # 追加到今日笔记

# ─── 插件开发（进阶）────────────────────────

obsidian plugin:reload name="插件名"     # 重载插件

obsidian js:run code="..."               # 运行 JS

obsidian dom:inspect selector=".class"   # 检查 DOM
```

#### 技能三：obsidian-bases，把 Vault 变成数据库

obsidian-bases 帮助 Agent 创建和编辑带有视图、过滤器、公式和摘要的 Obsidian Bases（.base 文件），在处理 .base 文件、创建笔记的类数据库视图时触发，或当用户提到 Bases、表格视图、卡片视图、过滤器或公式时使用。

Obsidian Bases 于 2025 年发布，把每个 Vault 变成了轻量级数据库——允许用户创建表格视图、过滤查询，以及跨笔记的关联记录。

.base 文件的核心结构：

```json
{
  "filters": {
    "and": [
      {"field": "tags", "operator": "contains", "value": "atom"},
      {"field": "status", "operator": "!=", "value": "archived"}
    ]
  },
  "columns": [
    {"field": "title", "width": 300},
    {"field": "topics", "width": 200},
    {"field": "atom-type", "width": 120},
    {"field": "confidence", "width": 100},
    {"field": "date", "width": 120}
  ],
  "sort": [
    {"field": "date", "direction": "desc"}
  ]
}
```

激活 + 创建读书数据库：

```bash
/obsidian-bases

# 创建读书追踪数据库

obsidian create name="System/Bases/读书追踪.base" \
  content='{
    "filters": {
      "and": [
        {"field": "type", "operator": "=", "value": "book-note"},
        {"field": "status", "operator": "!=", "value": "archived"}
      ]
    },
    "columns": [
      {"field": "title", "width": 250},
      {"field": "author", "width": 150},
      {"field": "status", "width": 100},
      {"field": "atoms-count", "width": 80},
      {"field": "date-started", "width": 120}
    ],
    "sort": [{"field": "date-started", "direction": "desc"}]
  }'
```

这个 .base 文件一经创建，Obsidian 会自动扫描 Vault 中所有 type: book-note 的笔记，即时渲染成动态表格。无需手动更新，始终保持最新。

#### 技能四：json-canvas，把知识图谱变成可视化画布

json-canvas 帮助 Agent 创建和编辑带有节点、边、组和连接的 JSON Canvas 文件（.canvas），在处理 .canvas 文件、创建可视化画布、思维导图、流程图时触发。

.canvas 文件的核心结构：

```json
{
  "nodes": [
    {
      "id": "node001",
      "type": "text",
      "x": 0,
      "y": 0,
      "width": 300,
      "height": 150,
      "text": "# 核心概念\n这是一个文本节点"
    },
    {
      "id": "node002",
      "type": "file",
      "x": 400,
      "y": 0,
      "width": 300,
      "height": 200,
      "file": "02-Skills/atoms/原子-旁观者视角.md"
    },
    {
      "id": "group001",
      "type": "group",
      "x": -50,
      "y": -50,
      "width": 800,
      "height": 400,
      "label": "决策框架集群"
    }
  ],
  "edges": [
    {
      "id": "edge001",
      "fromNode": "node001",
      "toNode": "node002",
      "label": "延伸到"
    }
  ]
}
```

关键注意事项：

在 JSON 字符串里换行必须使用 \n，不要写成 \\n——Obsidian 会把后者渲染成字符 \ 和 n。

实战：用 Agent 生成模块知识图谱

```bash
/json-canvas

# 生成本课程的 Skill Stack 知识图谱

obsidian create \
  name="System/Canvas/Skill-Stack-全景图.canvas" \
  content='{
    "nodes": [
      {"id":"n1","type":"text","x":0,"y":0,"width":200,"height":100,
       "text":"# book-to-skill\n书籍→Agent知识"},
      {"id":"n2","type":"text","x":300,"y":0,"width":200,"height":100,
       "text":"# dbs-deconstruct\n概念拆解"},
      {"id":"n3","type":"text","x":150,"y":200,"width":200,"height":100,
       "text":"# dbs-diagnosis\n商业诊断"},
      {"id":"n4","type":"text","x":0,"y":400,"width":200,"height":100,
       "text":"# dbs-content\n内容生产"},
      {"id":"n5","type":"text","x":300,"y":400,"width":200,"height":100,
       "text":"# dbs-action\n执行力"},
```

# 把 Obsidian 打造成自动运转的知识库：剪藏、体检、数据库与 Codex 运维全攻略

## 网页内容自动清洗并写入笔记库

如果你经常需要把网页内容存进 Obsidian，defuddle 正好能帮上忙：它是个命令行小工具，能把网页抓取成干净的 Markdown 正文，自动剔除广告、侧边栏、导航条和推荐模块，大幅降低 Token 消耗，方便后续入库。它适合处理在线文档、博客文章、新闻页等常规网页。如果链接本身以 .md 结尾，说明已经是 Markdown 格式，可以直接抓取，没必要再用 defuddle 处理。

先激活该技能：

/defuddle

**直接存入收件箱**

```bash
obsidian create \
  name="00-Inbox/网页-$(date +%Y%m%d)-示例文章" \
  content="$(defuddle --md https://example.com/page)"
```

**完整剪藏的两步走**

```bash
defuddle --md https://某个链接 \
  -o ~/.tmp/clipped.md

obsidian create \
  name="00-Inbox/剪藏-$(date +%Y%m%d)" \
  content="$(cat ~/.tmp/clipped.md)"

obsidian property:set \
  file="00-Inbox/剪藏-$(date +%Y%m%d)" \
  name="source" value="https://某个链接"
```

Claude 抓取页面后，会沿用 defuddle 的处理逻辑剥离非正文干扰项，并按规范的 OFM 前置元数据格式保存为干净的 Markdown 笔记。这跟 Obsidian 浏览器剪藏扩展功能类似，但更进一步，支持自动化脚本和批量操作。

## 三、让 AI 深度读懂你的个人知识库

### Step 1：激活顺序的正确理解

Obsidian 相关的技能并不会自动生效。当你要处理某类文件时，得先运行对应的斜杠命令，把规则装载进当前对话。

打开新会话时，按需加载：

```bash
# 根据本次任务类型，加载对应 skill
/obsidian-markdown    # 写或编辑 .md 笔记时使用
/obsidian-bases       # 创建或修改 .base 数据库时使用
/json-canvas          # 制作或修改 .canvas 图谱时使用
/defuddle             # 处理网页链接时使用

# 涉及多种文件类型时，可一次性加载多个
/obsidian-markdown
/json-canvas
```

加载完成后，后续操作才能正确识别文件格式。

### Step 2：让 AI 对你的 Vault 做全面体检

第一次深度使用，先让 AI 把整个知识库读一遍：

```bash
/obsidian-markdown
```

接着做基础检查：

```bash
obsidian tags             # 核查标签体系是否规范
obsidian search query="type: atom"   # 统计原子笔记总数
obsidian search tag="book"           # 查看图书笔记分布情况
```

然后，把下面这段诊断指令发给 AI，让它出一份健康报告：

> 「请帮我诊断这个 Vault 的健康状态：
> 1. 有多少笔记缺少 type 属性？
> 2. 有多少笔记没有指向其他笔记的 wikilink？（孤立笔记）
> 3. 有多少笔记在 00-Inbox 中停留超过三天未处理？
> 4. 标签体系是否混乱？（是否有大量近似标签）
> 请按优先级给出修复建议。」

### Step 3：修复 Vault 里最常见的格式问题

把 Vault 里那些常见的格式问题修掉。

**A. 旧笔记里的链接格式不对**

在 Vault 中搜索所有采用 `[文字](路径.md)` 写法的链接，把它们统一改成 `[[文字]]` 的 Wiki 链接形式。改之前先列出哪些文件需要修改，确认后再执行。

**B. 前置元数据缺字段**

检查 `02-Skills/atoms/` 目录下所有笔记，找出缺少 `type`、`source`、`topics`、`atom-type` 字段的文件，列出清单，逐一补充，每处都需你确认。

**C. 把标签整理规范**

运行 `obsidian tags` 查看现有标签。如果标签混乱，就设计一套规范体系，把旧标签批量替换成新标签。规则：层级不超过三级，每篇笔记最多保留五个标签。

## 四、用 obsidian-bases 搭建三个核心数据库视图

目标：借助 obsidian-bases 搭建三个核心数据库视图，让你的知识库从“笔记堆砌”升级为“可查询的知识系统”。

### 数据库 A：知识原子追踪库

创建文件 `System/Bases/知识原子库.base`，配置如下：

```json
{
  "filters": {
    "and": [
      {"field": "type", "operator": "=", "value": "atom"},
      {"field": "status", "operator": "!=", "value": "archived"}
    ]
  },
  "columns": [
    {"field": "title", "width": 280},
    {"field": "source", "width": 180},
    {"field": "topics", "width": 200},
    {"field": "atom-type", "width": 120},
    {"field": "confidence", "width": 100},
    {"field": "date", "width": 110}
  ],
  "sort": [{"field": "date", "direction": "desc"}],
  "groupBy": "atom-type"
}
```

开启后，系统会把所有知识原子按 insight、anti-pattern、framework、case 分类展示，按日期倒序排列，最新的排在最前面；点击任意一行，就能直接打开对应笔记。

### 数据库 B：读书追踪与进度管理

创建文件 `System/Bases/读书追踪.base`：

```json
{
  "filters": {
    "and": [
      {"field": "type", "operator": "=", "value": "book-note"}
    ]
  },
  "columns": [
    {"field": "title", "width": 250},
    {"field": "author", "width": 150},
    {"field": "status", "width": 100},
    {"field": "atoms-count", "width": 90},
    {"field": "skill-path", "width": 200},
    {"field": "date-started", "width": 120},
    {"field": "date-finished", "width": 120}
  ],
  "sort": [
    {"field": "status", "direction": "asc"},
    {"field": "date-started", "direction": "desc"}
  ]
}
```

### 数据库 C：项目诊断状态看板

创建文件 `System/Bases/项目看板.base`：

```json
{
  "filters": {
    "and": [
      {"field": "type", "operator": "=", "value": "diagnosis-report"},
      {"field": "status", "operator": "!=", "value": "archived"}
    ]
  },
  "columns": [
    {"field": "title", "width": 250},
    {"field": "project", "width": 150},
    {"field": "status", "width": 100},
    {"field": "layer", "width": 80},
    {"field": "date", "width": 120},
    {"field": "skills-used", "width": 200}
  ],
  "sort": [{"field": "date", "direction": "desc"}]
}
```

### 建立主控面板笔记 `System/主控面板`

```markdown
---
type: dashboard
updated: $(date +%Y-%m-%d)
tags: [system, dashboard]
---

# Skill Stack 主控面板

## 核心数据库视图

![[知识原子库]]

![[读书追踪]]

![[项目看板]]

## 本周待处理

```dataview
LIST
FROM '00-Inbox'
WHERE date(file.ctime) > date(today) - dur(7 days)
SORT file.ctime DESC
```

## 最近活跃的原子

```dataview
LIST source
FROM '02-Skills/atoms'
SORT date DESC
LIMIT 10
```

## 快速命令速查

| 命令 | 功能 |
|------|------|
| /dbs | 启动商业诊断路由 |
| /obsidian-markdown | 激活 OFM 格式规范 |
| /obsidian-bases | 激活数据库编辑 |
| /json-canvas | 激活 Canvas 编辑 |
| /defuddle | 网页清洗入库 |
| /dbs-save | 存档当前诊断 |
```

三个数据库都配好之后，新建一张主控面板笔记，把三个视图都嵌进去，再补充上本周待处理、最近活跃原子和快捷命令速查。

## 五、利用 Codex + obsidian-wiki 实现 Vault 自动运维

核心思路很简单：让 Codex 在后台充当一个没有界面的 Agent，定期自动跑那些“人知道该做，却总拖着不做”的整理工作。分工很清晰——Claude 负责推理、写作和分析，Codex 负责机械性的操作，跑完任务就自己退出。

### 第一步：安装 obsidian-wiki

无需克隆，直接通过 pip 安装：

```bash
pip install obsidian-wiki
```

初始化（指向你的 Vault 路径）：

```bash
obsidian-wiki setup --vault ~/Documents/My-Vault
```

验证安装：

```bash
obsidian-wiki list      # 列出已安装的全部 37 个 skill
obsidian-wiki info      # 查看配置信息
```

Skills 以软链接形式安装，执行 `pip install -U obsidian-wiki` 即可在所有兼容的 Agent 中同步升级。

### 第二步：理解 obsidian-wiki 的运作方式

obsidian-wiki 的作用，是把团队原来散落的研究资料，变成一个可以审查、能查询、还能自我完善的 Obsidian wiki。它的设计原则是“无界面优先”——讲究引用来源，绝不凭空猜测。

整套流程是这样的：先把原始素材丢进 `00-Inbox/raw/` 文件夹，运行 `obsidian-wiki ingest`，系统就会在 `wiki/` 文件夹里生成摘要页、概念页、反向链接和矛盾报告。人工审查之后，有价值的内容归档到 `00-Inbox/AI-Output/`，只有经过审核的知识，才会被晋升到 `decisions/`、`architecture/` 或 `runbooks/`，之后持续迭代优化。

### 第三步：为 Codex 建立自动维护任务

#### 任务 A：每天清理一次收件箱（自动运行）

创建 `System/Scripts/daily-inbox.md` 任务文件：

```markdown
# Codex 每日任务：Inbox 清理

## 任务目标

扫描 00-Inbox/ 目录，处理所有超过24小时未归档的笔记

## 执行规则

### 规则 1：自动归类

- 如果笔记有 `type: atom` → 移动到 02-Skills/atoms/
- 如果笔记有 `type: book-note` → 移动到 01-Books/
- 如果笔记有 `type: content-output` → 移动到 04-Outputs/
- 如果笔记没有 type 属性 → 打上 `needs-review` 标签，留在 Inbox

### 规则 2：frontmatter 检查

- 检查每个笔记的 frontmatter 是否完整
- 缺少 date 属性 → 用文件创建时间填入
- 缺少 tags 属性 → 根据内容自动打1-2个标签

### 规则 3：孤立笔记检测

- 检查移动后的笔记是否有任何 wikilink
- 如果没有 → 打上 `orphan` 标签
- 搜索 Vault 中可能与之相关的笔记，建议添加链接

## 完成后

git add . && git commit -m "auto: 每日 Inbox 清理 $(date +%Y%m%d)"
```

Codex 无头执行命令：

```bash
# 在终端执行（无需打开聊天界面）
codex --headless \
  --task "执行 System/Scripts/daily-inbox.md 里的任务" \
  --vault ~/Documents/My-Vault \
  --quiet

# 或者通过 obsidian-wiki 执行
obsidian-wiki ingest --source "00-Inbox/*.md"
```

#### 任务 B：每周一重建知识图谱（自动运行）

创建 `System/Scripts/weekly-graph.md`：

```markdown
# Codex 每周任务：知识图谱维护

## 任务 1：反向链接审计

扫描所有 02-Skills/atoms/ 的笔记

找出「关联原子」字段列出的笔记

检查对方笔记有没有反向引用回来

如果没有 → 在对方笔记的「关联原子」字段补充链接

## 任务 2：标签清理

运行 obsidian tags，找出：

- 只有1个笔记使用的标签 → 考虑合并
- 名称相似的标签（如 business 和 business-model）→ 统一

## 任务 3：更新 Canvas 图谱
```

# 别再手动整理笔记了！Obsidian 知识库全自动运维指南

你的 Obsidian 库是不是也正在变成一座「数字坟场」？笔记越积越多，想找的东西却越来越难翻出来？这往往不是因为你不够勤快，而是缺乏一套自动维护机制。下面这份指南，将教你如何让知识库从「需要你反复清理」，进化成「会自己生长」的系统。

---

## 一、每周与每月：让系统替你写知识报告

每周，系统会自动扫描你本周新增的笔记——筛选条件是笔记的 date 属性落在当前周内——然后生成一份「本周知识增量快报」，保存到 `System/WeeklyReview/2026-W10.md` 这类按周命名的文件里。动作完成后，会通过 git 提交一次，提交信息大致如下：`auto: 每周图谱维护 2026-W10`。

每月 1 号，还会跑一次更全面的「Vault 健康体检」。这份月报会统计以下指标：

- 当前笔记总量，并按 type 分类；
- 本月新增的原子数量；
- 孤立笔记比例（即没有任何双向链接的笔记数除以总笔记数）；
- Inbox 条目从创建到归档的平均天数；
- 本月最活跃的十个标签；
- 被引用次数最多的十条笔记，也就是你知识库里最高价值的节点。

报告存入 `System/MonthlyReport/2026-05.md`，并特别标注与上月的对比变化。

为了避免空泛建议，系统还会基于上述数据，给出三条切实可行的优化方案。例如：指出某个孤立原子与某个已有框架卡高度相关，建议补上双向链接；而不是泛泛而谈「多整理一下」。月报生成后，同样会通过 `git commit -m "auto: 每月健康报告 2026-05"` 把这次体检存档。

---

## 二、定时自动化：一次配置，长期省力

首次设置需要花两三个小时编写任务定义并测试，再加半小时配置 cron，属于一次性成本。设好以后，日常维护几乎为零。两小时的一次性投入，换来永久免手动整理，这笔账非常划算。

你可以在终端里编辑 `crontab`，加入三条自动调度：

- 每天早上 7:00，让 Codex 无头运行 Inbox 清理脚本；
- 每周一早上 8:00，重建 Obsidian 索引并执行图谱维护；
- 每月 1 号早上 9:00，生成健康报告。

每次运行产生的日志会分别写入对应的 `.log` 文件。你可以用 `tail -f` 实时查看日志，也可以手动触发一次测试任务，确认自动化流程跑通。

---

## 三、进阶工作流：defuddle + Obsidian，打造全自动研究助手

如果你想更进一步，可以直接提示 Claude：「把本周所有会议笔记汇总成一份每周摘要，保存到 Weekly Reviews/2026-W10.md」。在你授权下，Claude 会读取笔记，按 OFM 规范撰写摘要，并存入你指定的位置。

把这套逻辑扩展，就能搭建「研究论文自动入库」流水线：

1. 你粘贴一篇想读的文章 URL；
2. defuddle 把网页内容提取成干净的 Markdown；
3. obsidian-markdown 按 OFM 标准生成笔记，frontmatter 包含 `type: clipping`、`source`、`date`、`topics`；
4. 系统从中提炼三个候选原子；
5. 笔记先存入 `00-Inbox/`；
6. 同时在今日笔记里追加一条「今日剪藏」记录；
7. 次日，Codex daily-inbox 自动把它归入 `02-Skills/atoms/` 或 `01-Books/`。

整条链路是：URL 进入 → defuddle 清洗 → 规范 OFM 笔记 → 原子候选提炼 → Inbox 暂存 → 每日笔记登记 → 自动归类到正式知识区。

---

## 四、知识晋升机制：不是所有笔记都该平等对待

这是整个 obsidian-wiki 最核心的设计哲学之一：只有经过审查的知识，才有资格晋升到 decisions、architecture 和 runbooks 层级。

在 Skill Stack 工作流里，这被具体化为「知识晋升四级制」：

- **第 0 级：`00-Inbox/`**  
  原始输入，尚未处理。要求在 24 小时内完成处理，Codex 会自动催促超时条目。

- **第 1 级：`01-Books/` 或 `02-Skills/atoms/`**  
  已归类，但仍待深化。当某条笔记被其他笔记引用三次以上时，就进入晋升候选名单。

- **第 2 级：`02-Skills/frameworks/`**  
  经过验证的框架卡。门槛是：有三个以上真实案例支撑，并明确标注失效条件；且该框架曾用于实际决策，结果可追溯。

- **第 3 级：`System/Principles/`**  
  你的个人第一性原理。必须是影响过你重大判断，并且有案例记录支撑的知识。这是你真正内化的认知工具，不用查就能直接调用。

为了不靠人工记忆，可以用 Agent 建立「知识晋升追踪库」。每月让 Agent 对 `02-Skills/atoms/` 中 `confidence: high` 的条目做审计：哪些在过去三十天内被至少两篇其他笔记引用？哪些出现在过你的 `dbs-action/goal/diagnosis` 归档中？给出建议晋升到 frameworks 级别的原子清单，并逐一说明理由。

---

## 五、Vault 自动化架构全景图

整套系统可以概括为一条流水线：

外部内容先进入暂存区。书籍 PDF 经 `book-to-skill` 进入 `01-Books/`；网页 URL 经 defuddle 进入 `00-Inbox/`；手动笔记经 obsidian-cli 进入 `00-Inbox/`；dbs 诊断结果进入 `03-Projects/`；内容产出进入 `04-Outputs/`。

`00-Inbox/` 是缓冲地带。每天早上 7 点，Codex daily 自动运行：把条目归类到正确格式，标记待审的需复审。随后内容进入正式知识区，包括 `01-Books/`、`02-Skills/`（下分 atoms、frameworks、concepts）、`03-Projects/`、`04-Outputs/`。

每周一早上 8 点，Codex weekly 接手：维护图谱，检查是否有新增的 atoms 或 concept-cards 尚未出现在图谱中，若有则把它们加入对应的集群节点，并补充反向链接，把新知识织进 Canvas 知识图谱。

每月 1 号早上 9 点，Codex monthly 再运行一次：输出健康报告，完成晋升审计，最终让结晶化的知识沉淀到 `System/Principles/` 第一性原理库里。

所有自动操作都会有 git commit 记录，任何状态都能随时回溯。

---

## 六、常见问题排查

实际运行中，你可能会遇到以下情况：

- **obsidian-cli 报「无法连接到 Obsidian」**：通常是因为桌面 App 没打开。先启动 Obsidian，再执行命令。用 `obsidian help` 验证连接是否正常；如果还是不行，检查社区插件里的 CLI 是否已启用。
- **Codex 无头模式跑完后格式混乱**：原因是它不熟悉 Obsidian 规范。解决办法是在任务文件开头写明格式约定：内部链接必须用 `[[文件名]]`，不要用 `[文字](路径.md)`；每篇笔记都要有 YAML frontmatter；标签用 `#标签`，frontmatter 里用 `tags: [标签1, 标签2]`；JSON 字符串里的换行用 `\n`，不要直接换行。
- **想验证自动化有没有出错？** 查 `git log --oneline` 看最近的提交记录，用 `git show` 查看某次提交的具体改动；如果发现问题，`git revert` 可以一键撤销上一次自动提交。
- **obsidian-wiki 和 obsidian-skills 有什么区别？** 两者不是非此即彼的关系，而是互补的。正确用法是两者结合，缺一不可。

---

## 七、作业标准与验收

如果你想系统性地把这套流程跑通，建议完成以下作业：

**必做项**

1. 激活并验证五大 obsidian-skills。每个 skill 启动后执行一条命令，截图证明输出格式正确；重点检查 obsidian-markdown 生成的笔记，wikilink 必须规范。
2. 完成 Vault 健康体检。让 Agent 诊断你的知识库，记录孤立笔记数量和比例、格式不规范笔记数量、Inbox 积压情况，并提交体检报告截图。
3. 创建三个 Bases 数据库视图：知识原子库（按 atom-type 分组）、读书追踪（按 status 排序）、项目看板（按 date 排序），提交 Obsidian 里的三张截图。
4. 建一个 Canvas 知识图谱，把核心概念卡可视化，至少十个节点、五条连线，提交截图。
5. 用 defuddle 做一次网页剪藏入库：挑一篇有价值的文章，跑完 defuddle → 规范格式 → Inbox → 提炼三个原子的完整流程，提交原始 URL 与最终原子笔记截图。
6. 建立一个 Codex 自动化任务：创建 `System/Scripts/daily-inbox.md`，手动跑一次并验证结果，提交任务文件与执行结果截图。
7. 提交 git commit 记录，提交信息格式为：`vault: Obsidian 自动化架构搭建完成 YYYYMMDD`。

**选做项（可加分）**

8. 设置 cron 定时任务，让 daily-inbox 每天自动运行；一周后截图 git log，展示自动提交记录。
9. 完整落地「知识晋升机制」：创建晋升追踪库（Bases），找出三个值得晋升的原子并执行晋升，提交前后对比截图。
10. 搭建「Vault 主控面板」，整合三个数据库视图、本周统计与快捷命令速查，提交面板截图。

提交时需要附上：三张 Bases 数据库截图、一张 Canvas 图谱截图、一张 git log 截图，以及一段文字：「搭建自动化之前，我的 Vault 最大的问题是__，现在解决了__，下一步我想自动化的是__」。文件命名为 `作业-[你的名字]-vault.pdf`。

---

## 八、结语：知识库不是「存档」，是「活的系统」

大多数人的知识库，本质上是一座「数字坟场」：东西丢进去，就再也没有见过天日。这不怪 Obsidian，也不怪你懒，问题出在缺乏维护机制。

obsidian-skills 的推出，标志着个人知识管理工具与自主 AI Agent 之间架起了一座重要桥梁。它让对 Obsidian Vault 及其数据结构的操作，变得更加结构化、程序化。换言之，Obsidian 第一次不再是「被动的笔记容器」，而变成了「可以被 Agent 主动驱动的知识基础设施」。

当这套系统真正跑起来，知识图谱会自动生长。Codex CLI 充当索引与链接代理，每当新笔记加入，它就会扫描整个 Vault，寻找引用相似概念、方法或作者的旧笔记，在两个方向上都补充交叉链接：新笔记指向相关旧笔记，旧笔记的「另见」部分也会反过来引用新笔记。这种双向链接，正是知识图谱最核心的价值。

我们的最终目标，是让你的知识库从「需要你反复维护」，转变为「会自己生长」。你只需要负责输入高质量的内容——书籍、原子、诊断报告——剩下的整理、建链接、生成报告、提交存档，全部交给系统。

当三个月前读的一本书里的某个原子，今天出现在你的商业诊断报告里，那绝非巧合。那是自动建立的双向链接把它们连了起来。

这就是「活的知识库」该有的感觉。

> 一个需要你维护的知识库，最终一定会被你抛弃；一个会自动维护自己的知识库，才是你真正的第二大脑。用这套系统，让你的知识从「存进去」变成「长出来」。