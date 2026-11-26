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

```
缺陷 1：输入速度 &gt; 处理速度
       → Inbox 永远积压

缺陷 2：笔记之间没有自动建立连接
       → 孤立笔记越来越多，知识图谱是假的

缺陷 3：没有定期整理机制
       → 旧笔记沉底，永远不会被再次看到
```

我们的目标，是为知识库安装一套「自动运转的引擎」。

核心思路是：让大语言模型担任“维护员”，Obsidian 担任“查看器”，知识始终以彼此链接的 Markdown 文件形式存在，而非被锁在对话记录中。

## 一、三层架构：AI 自动化体系的基石

AI 深度阅读实验室打造的自动化体系，共分为三层：

text

```
第一层：理解层（obsidian-skills）
       → 让 AI Agent 真正「读懂」Obsidian 的格式
       → 解决：AI 生成的内容破坏 wikilink、frontmatter、canvas 格式

第二层：操作层（obsidian-cli）
       → 让 AI Agent 直接读写 Vault
       → 解决：Agent 和 Vault 之间的操作通道

第三层：维护层（Codex + obsidian-wiki）
       → 自动化 Inbox 清理、链接建立、索引重建
       → 解决：人工维护的时间成本和遗忘问题
```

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

```
# Obsidian Flavored Markdown 关键规则

## Wikilinks（内部链接）
正确：[[笔记名称]]
错误：[笔记名称](笔记名称.md)

## 带别名的 Wikilink
[[笔记名称|显示文字]]

## Embeds（嵌入）
![[笔记名称]]           # 嵌入整个笔记
![[笔记名称#章节标题]]  # 嵌入某个章节
![[图片.png]]           # 嵌入图片

## Callouts（标注块）
&gt; [!info] 信息标注
&gt; 这里是内容

&gt; [!warning] 警告
&gt; 注意这件事

&gt; [!tip] 技巧
&gt; 实用提示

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

**如何触发：**

Bash

```
# 在 Claude Code / Codex 会话中
/obsidian-markdown

# 之后所有生成的 .md 内容都会遵循 OFM 规范
```

### 技能二：obsidian-cli —— AI 操作仓库的“助手之手”

obsidian-cli 技能使 Agent 能够通过 Obsidian 命令行界面读取、新建、检索和管理笔记、任务与属性，同时也支持插件与主题开发工作，涵盖重新加载插件、执行 JavaScript 脚本、捕获异常、截屏及检查 DOM 等操作。

使用此技能时，需通过命令行与已运行的 Obsidian 实例交互，前提是 Obsidian 必须处于打开状态。

**命令分类一览表：**

Bash

```
# ─── 文件操作 ───────────────────────────────
obsidian read file=&quot;路径/文件名.md&quot;        # 读取文件内容
obsidian create name=&quot;路径/文件名&quot;          # 创建新笔记
  content=&quot;内容&quot;
  template=&quot;模板名&quot;
obsidian append file=&quot;文件名&quot; content=&quot;追加内容&quot;  # 追加内容
obsidian delete file=&quot;文件名&quot;              # 删除文件

# ─── 搜索 ────────────────────────────────────
obsidian search query=&quot;关键词&quot;            # 全文搜索
obsidian search tag=&quot;标签名&quot;              # 按标签搜索
obsidian search property=&quot;status&quot; value=&quot;active&quot;  # 按属性搜索

# ─── 属性管理 ────────────────────────────────
obsidian property:set file=&quot;文件名&quot;       # 设置属性
  name=&quot;status&quot; value=&quot;done&quot;
obsidian property:get file=&quot;文件名&quot;       # 读取属性
  name=&quot;status&quot;

# ─── 链接与图谱 ──────────────────────────────
obsidian backlinks file=&quot;文件名&quot;          # 查看反向链接
obsidian tags                             # 列出所有标签
obsidian links file=&quot;文件名&quot;             # 查看出链

# ─── 任务管理 ────────────────────────────────
obsidian tasks:list file=&quot;文件名&quot;        # 列出任务
obsidian tasks:complete file=&quot;文件名&quot;    # 标记任务完成
  line=3

# ─── 每日笔记 ────────────────────────────────
obsidian daily:read                       # 读取今日笔记
obsidian daily:append content=&quot;内容&quot;     # 追加到今日笔记

# ─── 插件开发（进阶）────────────────────────
obsidian plugin:reload name=&quot;插件名&quot;     # 重载插件
obsidian js:run code=&quot;...&quot;               # 运行 JS
obsidian dom:inspect selector=&quot;.class&quot;   # 检查 DOM
```

### 技能三：obsidian-bases —— 将仓库转化为数据库

obsidian-bases 技能协助 Agent 创建与编辑带有视图、筛选条件、公式与摘要的 Obsidian Bases（即 .base 文件）。当处理 .base 文件、构建笔记的数据库式视图，或用户提及 Bases、表格视图、卡片视图、过滤器或公式时，该技能会被调用。

Obsidian Bases 于 2025 年推出，让每个仓库都变成了轻量级数据库，用户可以借此建立表格视图、执行筛选查询，并实现跨笔记的数据关联。

**.base 文件的核心结构如下：**

JSON

```
{
  &quot;filters&quot;: {
    &quot;and&quot;: [
      {&quot;field&quot;: &quot;tags&quot;, &quot;operator&quot;: &quot;contains&quot;, &quot;value&quot;: &quot;atom&quot;},
      {&quot;field&quot;: &quot;status&quot;, &quot;operator&quot;: &quot;!=&quot;, &quot;value&quot;: &quot;archived&quot;}
    ]
  },
  &quot;columns&quot;: [
    {&quot;field&quot;: &quot;title&quot;, &quot;width&quot;: 300},
    {&quot;field&quot;: &quot;topics&quot;, &quot;width&quot;: 200},
    {&quot;field&quot;: &quot;atom-type&quot;, &quot;width&quot;: 120},
    {&quot;field&quot;: &quot;confidence&quot;, &quot;width&quot;: 100},
    {&quot;field&quot;: &quot;date&quot;, &quot;width&quot;: 120}
  ],
  &quot;sort&quot;: [
    {&quot;field&quot;: &quot;date&quot;, &quot;direction&quot;: &quot;desc&quot;}
  ]
}
```

**激活技能并创建读书数据库：**

Bash

```
/obsidian-bases

# 创建读书追踪数据库
obsidian create name=&quot;System/Bases/读书追踪.base&quot; \
  content=&#x27;{
    &quot;filters&quot;: {
      &quot;and&quot;: [
        {&quot;field&quot;: &quot;type&quot;, &quot;operator&quot;: &quot;=&quot;, &quot;value&quot;: &quot;book-note&quot;},
        {&quot;field&quot;: &quot;status&quot;, &quot;operator&quot;: &quot;!=&quot;, &quot;value&quot;: &quot;archived&quot;}
      ]
    },
    &quot;columns&quot;: [
      {&quot;field&quot;: &quot;title&quot;, &quot;width&quot;: 250},
      {&quot;field&quot;: &quot;author&quot;, &quot;width&quot;: 150},
      {&quot;field&quot;: &quot;status&quot;, &quot;width&quot;: 100},
      {&quot;field&quot;: &quot;atoms-count&quot;, &quot;width&quot;: 80},
      {&quot;field&quot;: &quot;date-started&quot;, &quot;width&quot;: 120}
    ],
    &quot;sort&quot;: [{&quot;field&quot;: &quot;date-started&quot;, &quot;direction&quot;: &quot;desc&quot;}]
  }&#x27;
```

一旦该 .base 文件建立完成，Obsidian 就会自动扫描仓库中所有标记为 type: book-note 的笔记，并将其实时渲染为动态表格。无需人工维护，数据始终保持最新状态。

### 技能四：json-canvas —— 将知识图谱转化为可视化画布

json-canvas 技能协助 Agent 创建与编辑带有节点、连线、分组和关联的 JSON Canvas 文件（.canvas）。在处理 .canvas 文件、制作可视化画布、思维导图或流程图时，该技能会被触发。

.canvas 文件的核心结构：

JSON

```
{
  &quot;nodes&quot;: [
    {
      &quot;id&quot;: &quot;node001&quot;,
      &quot;type&quot;: &quot;text&quot;,
      &quot;x&quot;: 0,
      &quot;y&quot;: 0,
      &quot;width&quot;: 300,
      &quot;height&quot;: 150,
      &quot;text&quot;: &quot;# 核心概念\n这是一个文本节点&quot;
    },
    {
      &quot;id&quot;: &quot;node002&quot;,
      &quot;type&quot;: &quot;file&quot;,
      &quot;x&quot;: 400,
      &quot;y&quot;: 0,
      &quot;width&quot;: 300,
      &quot;height&quot;: 200,
      &quot;file&quot;: &quot;02-Skills/atoms/原子-旁观者视角.md&quot;
    },
    {
      &quot;id&quot;: &quot;group001&quot;,
      &quot;type&quot;: &quot;group&quot;,
      &quot;x&quot;: -50,
      &quot;y&quot;: -50,
      &quot;width&quot;: 800,
      &quot;height&quot;: 400,
      &quot;label&quot;: &quot;决策框架集群&quot;
    }
  ],
  &quot;edges&quot;: [
    {
      &quot;id&quot;: &quot;edge001&quot;,
      &quot;fromNode&quot;: &quot;node001&quot;,
      &quot;toNode&quot;: &quot;node002&quot;,
      &quot;label&quot;: &quot;延伸到&quot;
    }
  ]
}
```

**关键注意事项：**

在 JSON 字符串中进行换行时，必须使用 \n，而不能使用字面上的 \\n，否则 Obsidian 会将后者渲染为反斜杠和字母 n 的组合。

实战演示：让 Agent 生成模块知识图谱

Bash

```
/json-canvas

# 生成本课程的 Skill Stack 知识图谱
obsidian create \
  name=&quot;System/Canvas/Skill-Stack-全景图.canvas&quot; \
  content=&#x27;{
    &quot;nodes&quot;: [
      {&quot;id&quot;:&quot;n1&quot;,&quot;type&quot;:&quot;text&quot;,&quot;x&quot;:0,&quot;y&quot;:0,&quot;width&quot;:200,&quot;height&quot;:100,
       &quot;text&quot;:&quot;# book-to-skill\n书籍→Agent知识&quot;},
      {&quot;id&quot;:&quot;n2&quot;,&quot;type&quot;:&quot;text&quot;,&quot;x&quot;:300,&quot;y&quot;:0,&quot;width&quot;:200,&quot;height&quot;:100,
       &quot;text&quot;:&quot;# dbs-deconstruct\n概念拆解&quot;},
      {&quot;id&quot;:&quot;n3&quot;,&quot;type&quot;:&quot;text&quot;,&quot;x&quot;:150,&quot;y&quot;:200,&quot;width&quot;:200,&quot;height&quot;:100,
       &quot;text&quot;:&quot;# dbs-diagnosis\n商业诊断&quot;},
      {&quot;id&quot;:&quot;n4&quot;,&quot;type&quot;:&quot;text&quot;,&quot;x&quot;:0,&quot;y&quot;:400,&quot;width&quot;:200,&quot;height&quot;:100,
       &quot;text&quot;:&quot;# dbs-content\n内容生产&quot;},
      {&quot;id&quot;:&quot;n5&quot;,&quot;type&quot;:&quot;text&quot;,&quot;x&quot;:300,&quot;y&quot;:400,&quot;width&quot;:200,&quot;height&quot;:100,
       &quot;text&quot;:&quot;# dbs-action\n执行力&quot;},
      {&quot;id&quot;:&quot;n6&quot;,&quot;type&quot;:&quot;text&quot;,&quot;x&quot;:150,&quot;y&quot;:600,&quot;width&quot;:200,&quot;height&quot;:100,
       &quot;text&quot;:&quot;# Obsidian Vault\n永久沉淀&quot;}
    ],
    &quot;edges&quot;: [
      {&quot;id&quot;:&quot;e1&quot;,&quot;fromNode&quot;:&quot;n1&quot;,&quot;toNode&quot;:&quot;n3&quot;,&quot;label&quot;:&quot;输入&quot;},
      {&quot;id&quot;:&quot;e2&quot;,&quot;fromNode&quot;:&quot;n2&quot;,&quot;toNode&quot;:&quot;n3&quot;,&quot;label&quot;:&quot;澄清&quot;},
      {&quot;id&quot;:&quot;e3&quot;,&quot;fromNode&quot;:&quot;n3&quot;,&quot;toNode&quot;:&quot;n4&quot;,&quot;label&quot;:&quot;驱动&quot;},
      {&quot;id&quot;:&quot;e4&quot;,&quot;fromNode&quot;:&quot;n3&quot;,&quot;toNode&quot;:&quot;n5&quot;,&quot;label&quot;:&quot;驱动&quot;},
      {&quot;id&quot;:&quot;e5&quot;,&quot;fromNode&quot;:&quot;n4&quot;,&quot;toNode&quot;:&quot;n6&quot;,&quot;label&quot;:&quot;沉淀&quot;},
      {&quot;id&quot;:&quot;e6&quot;,&quot;fromNode&quot;:&quot;n5&quot;,&quot;toNode&quot;:&quot;n6&quot;,&quot;label&quot;:&quot;沉淀&quot;}
    ]
  }&#x27;
```

### 技能 5：defuddle 自动清洗网页并入库

启用 defuddle 技能后，会调用 Defuddle 命令行工具，把网页抓取并转化为整洁的 Markdown 文本，剔除导航栏、广告等冗余内容，从而降低 Token 消耗。当用户把网址交给它做阅读或分析时就可以派上用场，适配各类在线文档、博客、文章以及普通网页。注意，如果链接本身是以 .md 结尾，就没必要再处理，直接用 WebFetch 抓取即可。

只需把 URL 丢给 Defuddle，它就会帮你过滤掉横幅广告、侧边栏、相关推荐等干扰项，保留核心正文与结构化元信息，输出规范的 Markdown。你可以把它想象成网页净化器，将杂乱无章的页面变成清爽的排版。

**激活 + 使用：**

Bash

```
/defuddle

# 把一篇文章清洗后存入 Inbox
obsidian create \
  name=&quot;00-Inbox/文章-$(date +%Y%m%d)-某篇文章&quot; \
  content=&quot;$(defuddle --md https://example.com/article)&quot;

# 更完整的网页剪藏工作流
defuddle --md https://某个URL \
  -o ~/.tmp/clipped.md

obsidian create \
  name=&quot;00-Inbox/剪藏-$(date +%Y%m%d)&quot; \
  content=&quot;$(cat ~/.tmp/clipped.md)&quot;

obsidian property:set \
  file=&quot;00-Inbox/剪藏-$(date +%Y%m%d)&quot; \
  name=&quot;source&quot; value=&quot;https://某个URL&quot;
```

Claude 拿到页面之后，会运行 defuddle 的清洗逻辑，去掉所有非正文内容，并按标准的 OFM frontmatter 格式把整理好的 Markdown 笔记保存下来。其功能跟 Obsidian 浏览器剪藏插件很像，差别在于这里是全自动、可编程的。

## 三、让 Agent 深度理解你的 Vault

### Step 1：激活顺序的正确理解

这些技能并不会自动生效。当你要处理某种特定格式的文件时，得先执行对应的斜杠命令——/obsidian-markdown、/obsidian-bases 或 /json-canvas，这样才能把格式规则载入 Claude 的本次会话里。

**正确的会话开启顺序：**

Bash

```
# 会话开始时，根据本次任务类型，加载对应 skill
/obsidian-markdown    # 如果要写/编辑 .md 笔记
/obsidian-bases       # 如果要创建/修改 .base 数据库
/json-canvas          # 如果要创建/修改 .canvas 图谱
/defuddle             # 如果要处理网页 URL

# 可以同时加载多个（本次任务涉及多种文件类型）
/obsidian-markdown
/json-canvas
```

### Step 2：让 Agent 做 Vault 全面体检

初次深度使用时，建议先让 Agent 通读你的整个知识库：

Bash

```
# 激活 obsidian-markdown + obsidian-cli
/obsidian-markdown

# 让 Agent 读取 Vault 结构
obsidian tags          # 看现有标签体系是否规范
obsidian search query=&quot;type: atom&quot;   # 看有多少原子笔记
obsidian search tag=&quot;book&quot;           # 看书籍笔记分布

# 让 Agent 给出 Vault 健康诊断
「请帮我诊断这个 Vault 的健康状态：
  1. 有多少笔记没有 type 属性？
  2. 有多少笔记没有 wikilink 到其他笔记？（孤立笔记）
  3. 有多少笔记在 00-Inbox 里超过3天未处理？
  4. 标签体系是否混乱？（有没有大量相似标签）
  给我一个优先级排序的修复建议」
```

### Step 3：修复 Vault 里最常见的格式问题

问题 A：旧笔记中的链接格式不正确

Bash

```
/obsidian-markdown

「请帮我找到 Vault 里所有使用了
 [文字](路径.md) 格式的链接，
 并把它们改成 [[文字]] 的 wikilink 格式。
 改之前先列出哪些文件需要修改，
 确认后再执行。」
```

问题 B：frontmatter 里缺少必填字段

Bash

```
「请帮我检查 02-Skills/atoms/ 目录下的所有笔记，
  找出缺少以下属性的：type、source、topics、atom-type。
  列出清单，然后帮我逐一补充（需要我确认每一个）。」
```

**问题 C：统一标签写法**

Bash

```
obsidian tags
# 看到混乱标签后

「我的 Vault 里有这些标签：
  [列出混乱标签]
  请帮我设计一个规范的标签体系，
  并把旧标签批量替换成新标签。
  规则：层级不超过三级，每个笔记标签不超过5个。」
```

## 四、Bases 数据库视图实战

**目标：** 借助 obsidian-bases 创建三个核心数据库视图，把你的知识库从简单的"笔记堆砌"转变成"可检索的知识体系"。

### 数据库 A：知识原子追踪库

Bash

```
/obsidian-bases

obsidian create name=&quot;System/Bases/知识原子库.base&quot; \
  content=&#x27;{
    &quot;filters&quot;: {
      &quot;and&quot;: [
        {&quot;field&quot;: &quot;type&quot;, &quot;operator&quot;: &quot;=&quot;, &quot;value&quot;: &quot;atom&quot;},
        {&quot;field&quot;: &quot;status&quot;, &quot;operator&quot;: &quot;!=&quot;, &quot;value&quot;: &quot;archived&quot;}
      ]
    },
    &quot;columns&quot;: [
      {&quot;field&quot;: &quot;title&quot;, &quot;width&quot;: 280},
      {&quot;field&quot;: &quot;source&quot;, &quot;width&quot;: 180},
      {&quot;field&quot;: &quot;topics&quot;, &quot;width&quot;: 200},
      {&quot;field&quot;: &quot;atom-type&quot;, &quot;width&quot;: 120},
      {&quot;field&quot;: &quot;confidence&quot;, &quot;width&quot;: 100},
      {&quot;field&quot;: &quot;date&quot;, &quot;width&quot;: 110}
    ],
    &quot;sort&quot;: [{&quot;field&quot;: &quot;date&quot;, &quot;direction&quot;: &quot;desc&quot;}],
    &quot;groupBy&quot;: &quot;atom-type&quot;
  }&#x27;
```

**这个视图会自动呈现：**

+ 所有知识原子，按 insight / anti-pattern / framework / case 分组
+ 按日期倒序，最新的永远在最上面
+ 点击任意行，直接打开对应笔记

### 数据库 B：读书追踪与进度管理

Bash

```
obsidian create name=&quot;System/Bases/读书追踪.base&quot; \
  content=&#x27;{
    &quot;filters&quot;: {
      &quot;and&quot;: [
        {&quot;field&quot;: &quot;type&quot;, &quot;operator&quot;: &quot;=&quot;, &quot;value&quot;: &quot;book-note&quot;}
      ]
    },
    &quot;columns&quot;: [
      {&quot;field&quot;: &quot;title&quot;, &quot;width&quot;: 250},
      {&quot;field&quot;: &quot;author&quot;, &quot;width&quot;: 150},
      {&quot;field&quot;: &quot;status&quot;, &quot;width&quot;: 100},
      {&quot;field&quot;: &quot;atoms-count&quot;, &quot;width&quot;: 90},
      {&quot;field&quot;: &quot;skill-path&quot;, &quot;width&quot;: 200},
      {&quot;field&quot;: &quot;date-started&quot;, &quot;width&quot;: 120},
      {&quot;field&quot;: &quot;date-finished&quot;, &quot;width&quot;: 120}
    ],
    &quot;sort&quot;: [
      {&quot;field&quot;: &quot;status&quot;, &quot;direction&quot;: &quot;asc&quot;},
      {&quot;field&quot;: &quot;date-started&quot;, &quot;direction&quot;: &quot;desc&quot;}
    ]
  }&#x27;
```

### 数据库 C：项目诊断状态看板

```
obsidian create name=&quot;System/Bases/项目看板.base&quot; \
  content=&#x27;{
    &quot;filters&quot;: {
      &quot;and&quot;: [
        {&quot;field&quot;: &quot;type&quot;, &quot;operator&quot;: &quot;=&quot;, &quot;value&quot;: &quot;diagnosis-report&quot;},
        {&quot;field&quot;: &quot;status&quot;, &quot;operator&quot;: &quot;!=&quot;, &quot;value&quot;: &quot;archived&quot;}
      ]
    },
    &quot;columns&quot;: [
      {&quot;field&quot;: &quot;title&quot;, &quot;width&quot;: 250},
      {&quot;field&quot;: &quot;project&quot;, &quot;width&quot;: 150},
      {&quot;field&quot;: &quot;status&quot;, &quot;width&quot;: 100},
      {&quot;field&quot;: &quot;layer&quot;, &quot;width&quot;: 80},
      {&quot;field&quot;: &quot;date&quot;, &quot;width&quot;: 120},
      {&quot;field&quot;: &quot;skills-used&quot;, &quot;width&quot;: 200}
    ],
    &quot;sort&quot;: [{&quot;field&quot;: &quot;date&quot;, &quot;direction&quot;: &quot;desc&quot;}]
  }&#x27;
```

### 知识库自动驾驶：三大数据库背后的控制台

Bash

```
# 创建 Skill Stack 主控面板笔记
/obsidian-markdown

obsidian create name=&quot;System/主控面板&quot; \
  content=&quot;---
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
\`\`\`dataview
LIST
FROM &#x27;00-Inbox&#x27;
WHERE date(file.ctime) &gt; date(today) - dur(7 days)
SORT file.ctime DESC
\`\`\`

## 最近活跃的原子
\`\`\`dataview
LIST source
FROM &#x27;02-Skills/atoms&#x27;
SORT date DESC
LIMIT 10
\`\`\`

## 快速命令速查
| 命令 | 功能 |
|------|------|
| /dbs | 启动商业诊断路由 |
| /obsidian-markdown | 激活 OFM 格式规范 |
| /obsidian-bases | 激活数据库编辑 |
| /json-canvas | 激活 Canvas 编辑 |
| /defuddle | 网页清洗入库 |
| /dbs-save | 存档当前诊断 |
&quot;
```

## 五、用 Codex 搭配 obsidian-wiki，让 Obsidian 库实现自动运维

**核心思路：** 把 Codex 当成一个没有界面的后台代理，按时启动，替你完成那些「明明知道该处理，却总被搁置」的整理活儿。

不需要对话窗口。Codex 在后台静默运行，扫描 Vault 目录，按既定规则动作，完成后退出。协作模式很清晰：Claude 来负责深度思考——写作、总结、分析；Codex 来负责具体执行——搬运、归类、整理。

### Step 1：部署 obsidian-wiki

obsidian-wiki 无需克隆即可安装：执行 `pip install obsidian-wiki`，接着运行 `obsidian-wiki setup --vault /path/to/your/vault`。setup 指令会生成 `~/.obsidian-wiki/config` 配置文件，并将全部 37 个技能分发给每个受支持的 Agent（包括 Claude Code、Cursor、Codex、Gemini、Hermes、Pi、Copilot、Trae、Kiro 等）。

Bash

```
# 安装
pip install obsidian-wiki

# 初始化（指向你的 Vault 路径）
obsidian-wiki setup --vault ~/Documents/My-Vault

# 验证安装
obsidian-wiki list      # 列出所有已安装的 37 个 skill
obsidian-wiki info      # 查看配置信息
```

各项技能通过软链接方式部署，之后执行 `pip install -U obsidian-wiki`，就能在所有兼容的 Agent 里一并完成升级。

### Step 2：吃透 obsidian-wiki 的运行机制

obsidian-llm-wiki 会把团队的原始研究文件夹转化为经过审核、可检索、能自我优化的 Obsidian 知识库。它的设计信条是 headless-first（无界面优先）：引用出处，绝不凭空臆造。

obsidian-wiki 的核心流程：

text

```
原始素材（00-Inbox/raw/ 目录）
        ↓ obsidian-wiki ingest
Wiki 页面（wiki/ 目录）
  - 摘要页
  - 概念页
  - 反向链接
  - 矛盾报告
        ↓ 人工审查
已审查知识（decisions/、architecture/、runbooks/）
        ↓
持续迭代
```

先把原始素材丢进 raw/ 目录，系统会编译成 wiki/ 目录下的摘要页、概念条目、反向链接以及矛盾提示报告。向 Agent 提问时，你会拿到带有出处引用的答案；而那些有价值的回答，会被归档到 00-Inbox/AI-Output/。只有通过审查的知识，才有资格被提升至 decisions、architecture 和 runbooks。

### Step 3：为 Codex 设定自动维护任务

任务 A：每日清理收件箱（每天自动执行）

新建 System/Scripts/daily-inbox.md 任务文件：

Markdown

```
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
git add . &amp;&amp; git commit -m &quot;auto: 每日 Inbox 清理 $(date +%Y%m%d)&quot;
```

**Codex 无界面执行命令：**

Bash

```
# 在终端执行（无需打开聊天界面）
codex --headless \
  --task &quot;执行 System/Scripts/daily-inbox.md 里的任务&quot; \
  --vault ~/Documents/My-Vault \
  --quiet

# 或者通过 obsidian-wiki 执行
obsidian-wiki ingest --source &quot;00-Inbox/*.md&quot;
```

任务 B：每周重建知识图谱（每周一自动执行）

新建 System/Scripts/weekly-graph.md：

Markdown

```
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
读取 System/Canvas/Skill-Stack-全景图.canvas
检查是否有新增的 atoms 或 concept-cards 没有出现在图谱中
如果有 → 添加到对应的集群节点

## 任务 4：生成本周知识摘要
扫描本周新增的所有笔记（date 属性在本周内）
生成一份「本周知识增量报告」
存入 System/WeeklyReview/$(date +%Y-W%V).md

## 完成后
git add . &amp;&amp; git commit -m &quot;auto: 每周图谱维护 $(date +%Y-W%V)&quot;
```

任务 C：每月 Vault 健康检查报告（每月 1 日执行）

Markdown

```
# Codex 每月任务：Vault 健康报告

## 统计指标
- 总笔记数（按 type 分类）
- 本月新增原子数
- 孤立笔记比例（无 wikilink 的笔记 / 总笔记数）
- Inbox 平均清理时间（笔记从创建到归档的天数）
- 最活跃的标签 Top 10
- 最多被引用的笔记 Top 10（最高价值知识节点）

## 输出格式
生成 System/MonthlyReport/$(date +%Y-%m).md
包含上述指标 + 与上月对比的变化

## 行动建议
基于健康报告，给出3条具体的优化建议
（不是「整理一下」这种废话，是「第X个孤立笔记
  与第Y个原子高度相关，建议添加双向链接」）

## 完成后
git add . &amp;&amp; git commit -m &quot;auto: 每月健康报告 $(date +%Y-%m)&quot;
```

### Step 4：配置 cron，让 Codex 定时无人值守运行

初次接触 Codex CLI 的开发者，写任务文件和测试通常需要 2~3 小时，配置 cron 大约 30 分钟。但这只是一次性投入，设置完成之后，Vault 维护的持续时间成本几乎为零。算笔账就明白：花两三个小时一次性搞定，远好过永远手动整理。

Bash

```
# 编辑 cron 任务
crontab -e

# 添加以下三行
# 每天早上 7:00 运行 Inbox 清理
0 7 * * * codex --headless \
  --task &quot;执行 ~/Documents/My-Vault/System/Scripts/daily-inbox.md 的任务&quot; \
  --quiet &gt;&gt; ~/.obsidian-wiki/logs/daily.log 2&gt;&amp;1

# 每周一早上 8:00 运行图谱维护
0 8 * * 1 obsidian-wiki rebuild-index \
  --vault ~/Documents/My-Vault \
  &gt;&gt; ~/.obsidian-wiki/logs/weekly.log 2&gt;&amp;1

# 每月1日早上 9:00 运行健康报告
0 9 1 * * codex --headless \
  --task &quot;执行 ~/Documents/My-Vault/System/Scripts/monthly-report.md 的任务&quot; \
  --quiet &gt;&gt; ~/.obsidian-wiki/logs/monthly.log 2&gt;&amp;1
```

**确认 cron 是否正常运转：**

Bash

```
# 查看运行日志
tail -f ~/.obsidian-wiki/logs/daily.log

# 手动触发一次测试
codex --headless \
  --task &quot;读取 ~/Documents/My-Vault/00-Inbox/ 的内容，
          列出所有笔记及其 type 属性&quot; \
  --quiet
```

## 六、defuddle 加持 Obsidian，打造全自动研究助手

你可以直接下指令给 Claude：「把本周全部会议记录整理成一份每周摘要，存到 Weekly Reviews/2026-W10.md」。Claude 会在你允许的前提下，读取相关笔记，按 OFM 格式撰写摘要，并保存到你指定的位置。

把这套模式推广，就能形成「研究论文自动入库」流水线：

Bash

```
/defuddle
/obsidian-markdown

# 完整的研究论文剪藏 + 整理流水线
「帮我处理以下 URL 的内容：
  [粘贴你想阅读的文章 URL]

  请：
  1. 用 defuddle 提取干净的 markdown
  2. 生成符合 OFM 规范的笔记，
     frontmatter 包含：type: clipping, source, date, topics
  3. 把关键观点提炼成 3 个候选原子
  4. 存入 00-Inbox/，等待我处理
  5. 在 daily 笔记里追加一条「今日剪藏」记录」
```

**完整的输出路径如下：**

text

```
URL 输入
  ↓ defuddle 清洗
干净 Markdown
  ↓ obsidian-markdown 规范格式
规范 OFM 笔记
  ↓ 原子提炼（3个候选）
  ↓ obsidian create
00-Inbox/剪藏-YYYYMMDD.md
  ↓ obsidian daily:append
今日笔记追加剪藏记录
  ↓ Codex daily-inbox（次日自动归类）
02-Skills/atoms/ 或 01-Books/
```

## 七、构建「知识晋升机制」——不是每条笔记都值得被重视

这是 obsidian-wiki 最核心的设计理念之一：

只有经过审查的知识，才能晋升到 decisions、architecture 和 runbooks。

在 Skill Stack 工作流里，这一原则被具体化为「知识晋升四级制」：

text

```
第0级：00-Inbox/（原始输入，未处理）
  ↓ 24小时内处理（Codex 自动催促）

第1级：01-Books/ 或 02-Skills/atoms/（已归类，待深化）
  ↓ 被引用3次以上 → 晋升候选

第2级：02-Skills/frameworks/（经过验证的框架卡）
  要求：有3个以上真实案例支撑，有失效条件描述
  ↓ 被用于实际决策，且结果可追踪

第3级：System/Principles/（个人第一性原理）
  要求：影响了你的重大判断，有记录的案例
  这是你真正内化的知识，不需要查就能调用的认知工具
```

**让 Agent 来执行晋升管理：**

Bash

```
/obsidian-bases

# 创建晋升候选追踪库
obsidian create name=&quot;System/Bases/知识晋升追踪.base&quot; \
  content=&#x27;{
    &quot;filters&quot;: {
      &quot;and&quot;: [
        {&quot;field&quot;: &quot;type&quot;, &quot;operator&quot;: &quot;=&quot;, &quot;value&quot;: &quot;atom&quot;},
        {&quot;field&quot;: &quot;confidence&quot;, &quot;operator&quot;: &quot;=&quot;, &quot;value&quot;: &quot;high&quot;}
      ]
    },
    &quot;columns&quot;: [
      {&quot;field&quot;: &quot;title&quot;, &quot;width&quot;: 250},
      {&quot;field&quot;: &quot;atom-type&quot;, &quot;width&quot;: 120},
      {&quot;field&quot;: &quot;source&quot;, &quot;width&quot;: 180},
      {&quot;field&quot;: &quot;date&quot;, &quot;width&quot;: 110}
    ],
    &quot;sort&quot;: [{&quot;field&quot;: &quot;date&quot;, &quot;direction&quot;: &quot;desc&quot;}]
  }&#x27;
```

Bash

```
# 每月让 Agent 做晋升审计
「请帮我检查 02-Skills/atoms/ 里所有 confidence: high 的原子：
  1. 哪些在过去30天内被至少2篇其他笔记引用？
  2. 哪些原子，我在 dbs-action/goal/diagnosis 的存档中用到过？
  3. 给出「建议晋升到 frameworks 级别」的原子列表
  4. 对每个候选，说明晋升理由」
```

## 八、Vault 自动化全景图

（此处为 Vault 自动化架构总图占位）

```
═══════════════════════════════════════════════════════
            Skill Stack 知识库自动化架构
═══════════════════════════════════════════════════════

外部输入
┌─────────────────────────────────────────┐
│ 书籍 PDF    → book-to-skill → 01-Books/ │
│ 网页 URL    → defuddle      → 00-Inbox/ │
│ 手动笔记   → obsidian-cli  → 00-Inbox/ │
│ dbs 诊断   → dbs-save      → 03-Projects/ │
│ 内容产出   → obsidian create→ 04-Outputs/ │
└──────────────────┬──────────────────────┘
                   ↓
            00-Inbox（暂存区）
                   ↓ Codex daily（每天 07:00）
          ┌────────┴────────┐
          ↓                  ↓
    自动归类              标记待审
   正确格式              needs-review
          ↓
    正式知识区
┌──────────────────────────────────┐
│ 01-Books/    （书籍 + Skill）    │
│ 02-Skills/   （原子 + 框架）    │
│  └ atoms/                       │
│  └ frameworks/（晋升后）        │
│  └ concepts/（概念卡）          │
│ 03-Projects/ （诊断 + 执行）    │
│ 04-Outputs/  （发布内容）       │
└──────────────┬───────────────────┘
               ↓ Codex weekly（每周一 08:00）
         图谱维护 + 反向链接补充
               ↓
         知识图谱（Canvas）
               ↓ Codex monthly（每月1日 09:00）
         健康报告 + 晋升审计
               ↓
    System/Principles/（第一性原理库）

═══════════════════════════════════════════════════════
所有操作均有 git commit 记录，可随时回溯任何状态
═══════════════════════════════════════════════════════
```

## 九、常见问题深度拆解

### Q1：运行 obsidian-cli 时出现「无法连接到 Obsidian」提示

Bash

```
# 原因：Obsidian 没有打开
# 解决：先打开 Obsidian 桌面 App，再运行命令

# 验证连接
obsidian help   # 如果返回命令列表，说明连接正常

# 如果连接还是失败
# 检查 Obsidian 的 CLI 插件是否已启用
# 设置 → 社区插件 → 搜索「CLI」→ 确认已启用
```

### Q2：Codex 以无头方式运行完毕后，输出内容格式乱了

Bash

```
# 原因：Codex 不了解 Obsidian 格式规范
# 解决：在 Codex 任务文件里加入格式说明

# 在任务 .md 文件的开头加入：
「执行本任务时，严格遵守以下 Obsidian 格式规范：
  - 内部链接使用 [[文件名]] 格式，不使用 [文字](路径.md)
  - 所有笔记必须有 frontmatter（YAML 块）
  - 标签使用 #标签 格式，frontmatter 里用 tags: [标签1, 标签2]
  - 换行在 JSON 字符串里用 \n，不用字面换行」
```

### Q3：自动化流程执行完毕，该如何确认没有异常？

Bash

```
# 查看 git 提交历史，验证每次自动提交的内容
git log --oneline | head -20

# 查看具体某次提交改了什么
git show HEAD~1

# 如果发现错误，回滚
git revert HEAD~1   # 撤销上一次自动提交
```

### Q4：obsidian-wiki 与 obsidian-skills 到底有何不同？

**建议做法：两者并用，缺一不可。**

## 十、作业：交付规范与验收

Markdown

```
═══════════════════════════════════════════
📋 作业清单
═══════════════════════════════════════════

【必交作业】

□ 1. 激活并验证五大 obsidian-skills
     要求：每个 skill 激活后，执行一个命令，
           截图证明格式输出正确
     重点：obsidian-markdown 生成的笔记，
           wikilink 格式必须正确

□ 2. 完成 Vault 健康体检
     让 Agent 诊断你的 Vault，记录：
     - 孤立笔记数量和比例
     - 格式不规范的笔记数量
     - Inbox 积压情况
     提交：体检报告截图

□ 3. 创建三个 Bases 数据库视图
     - 知识原子库（按 atom-type 分组）
     - 读书追踪（按 status 排序）
     - 项目看板（按 date 排序）
     提交：三个数据库在 Obsidian 中的截图

□ 4. 创建一个 Canvas 知识图谱
     内容：把你的核心概念卡可视化
     要求：至少有10个节点、5条连线
     提交：Canvas 截图

□ 5. 用 defuddle 完成一次网页剪藏入库
     找一篇你觉得有价值的文章
     完整运行：defuddle → 规范格式 → Inbox → 提炼3个原子
     提交：原始 URL + 最终存入的原子笔记截图

□ 6. 建立一个 Codex 自动化任务
     创建 System/Scripts/daily-inbox.md
     手动执行一次，验证结果正确
     提交：任务文件截图 + 执行结果截图

□ 7. git commit 记录
     格式：「vault: Obsidian 自动化架构搭建完成 YYYYMMDD」

【选交作业（加分）】

○ 8. 设置 cron 定时任务
     让 daily-inbox 自动每天运行
     一周后截图 git log，展示自动提交记录

○ 9. 完整实现「知识晋升机制」
     创建晋升追踪库（Bases）
     找到3个值得晋升的原子，执行晋升操作
     提交：晋升前后的对比截图

○ 10. 建立「Vault 主控面板」
      整合三个数据库视图 + 本周统计 + 快速命令速查
      提交：主控面板在 Obsidian 中的截图

═══════════════════════════════════════════
【作业提交格式】
1. Bases 数据库截图（3张）
2. Canvas 图谱截图（1张）
3. git log 截图（显示自动化提交记录）
4. 一段文字：
   「搭建自动化之前，我的 Vault 最大的问题是___，
    现在解决了___，
    下一步我想自动化的是___」
文件命名：作业-[你的名字]-vault.pdf
═══════════════════════════════════════════
```

## 十一、后记：知识库不是「坟场」，而是「会生长的系统」

许多人打造的知识库，实际上是一座「数字坟场」——资料一旦入库，便再难重见光明。

**问题出在没有维护机制，既不怪 Obsidian，也不怪你懒惰。**

obsidian-skills 的问世，在个人知识管理工具与自主 AI Agent 之间搭起了关键桥梁，使我们能够以结构化、程序化的方式操作 Obsidian Vault 及其数据结构。

这意味着，Obsidian 头一次从「被动的笔记容器」，转变为「Agent 能够主动操作的知识基础设施」。

知识图谱能够自主生长。Codex CLI 担任索引与链接 Agent 的角色——每当新笔记加入，它就会扫描整个 Vault，寻找涉及相近概念、方法或作者的笔记，并双向添加交叉链接：新笔记指向相关旧笔记，旧笔记的「另见」栏目也会补充对新笔记的引用。这种双向链接，正是知识图谱的核心价值所在。

这就是我们真正想达成的目标：让你的知识库从「需人工维护」，转变为「能自主生长」。

你把书籍、原子笔记、诊断报告等内容喂进去，Codex 会负责整理、创建链接、生成报告、提交存档。你只需要专注「输入高质量内容」，剩下的维护工作交给系统。

待系统运行起来，你会发现：三个月前读的一本书中的某个知识点，会出现在今天的商业诊断报告中。这绝非巧合，而是自动构建的双向链接把它们串联了起来。

这，才是「活的知识库」真正该有的样子。

> 💡 「需要你亲自维护的知识库，迟早会被你遗弃；能够自我维护的知识库，才是你真正的第二大脑。」 借助这套系统，让你的知识从「被存储」转变为「自然生长」。

---
