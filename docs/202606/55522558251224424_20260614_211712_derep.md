# 让 Obsidian 自己生长：一次自动化改造复盘







# 让 Obsidian 自己生长：一次自动化改造复盘

**三个组件接力，全程不必我插手：Obsidian-Skills、Codex 与 Obsidian-Wiki 怎样把零散笔记攒成一张网**

## 开场先做个体检：你的库是不是已经「僵住」了？

先别急着学新工具，做个自测。

把你的 Vault 打开，然后老实回答三个问题：

> **1\. Inbox 里躺着多少条至今没动过的笔记？**

> **2\. 最近一次在库里翻出旧笔记、并且真的拿它做了判断，是哪一天？**

> **3\. 有多少笔记是孤岛——没有 wikilink、没有标签、也没有任何一篇笔记指向它？**

多数人的答卷长得很像：Inbox 攒了几十条，上一次真正用上检索是上个月，孤岛比例超过六成。

**问题不在你不够勤快，而在结构本身。**

只要一个库全靠手工喂料、手工连线、手工归档，它天生就带着三处硬伤：

text

Plain

```Plain
缺陷 1：输入速度 > 处理速度
```

**接下来要做的，是给这个库装一台自己会转的引擎。**

思路一句话说清：维护工作交给 LLM，Obsidian 只负责看，底层始终是彼此连着的 markdown 文件，而不是烂在聊天记录里的对话。

更多内容请移步：

[https://aaf55djl41.feishu.cn/wiki/Ds1wwGyGsiCp2ok0lJEcBTWUnYf?from=from\_copylink](https://aaf55djl41.feishu.cn/wiki/Ds1wwGyGsiCp2ok0lJEcBTWUnYf?from=from_copylink)

---

### 飞书文档内容

【飞书文档内容】

让 Obsidian 自己生长：一次自动化改造复盘

🤖让 Obsidian 自己生长：一次自动化改造复盘

三个组件接力，全程不必我插手：Obsidian-Skills、Codex 与 Obsidian-Wiki 怎样把零散笔记攒成一张网

开场先做个体检：你的库是不是已经「僵住」了？

先别急着学新工具，做个自测。

1. Inbox 里躺着多少条至今没动过的笔记？

2. 最近一次在库里翻出旧笔记、并且真的拿它做了判断，是哪一天？

3. 有多少笔记是孤岛——没有 wikilink、没有标签、也没有任何一篇笔记指向它？

多数人的答卷长得很像：Inbox 攒了几十条，上一次真正用上检索是上个月，孤岛比例超过六成。

问题不在你不够勤快，而在结构本身。

只要一个库全靠手工喂料、手工连线、手工归档，它天生就带着三处硬伤：

text

缺陷一：写得进来的速度，永远快过消化得了的速度
       → 于是 Inbox 只进不出

缺陷二：笔记与笔记之间没人牵线
       → 孤岛越堆越多，所谓知识图谱只是装饰

缺陷三：缺少固定的复盘整理节奏
       → 老笔记一层层沉底，再也不会浮上来

接下来要做的，是给这个库装一台自己会转的引擎。

思路一句话说清：维护工作交给 LLM，Obsidian 只负责看，底层始终是彼此连着的 markdown 文件，而不是烂在聊天记录里的对话。

一、先看清这套体系的三层结构

AI 深度阅读实验室的自动化流水线，可以拆成上下三层：

text

最上层，读懂（obsidian-skills）
       → 让 Agent 真正认得 Obsidian 的那套写法
       → 对症：AI 一动手就把 wikilink、frontmatter、canvas 弄坏

中间层，动手（obsidian-cli）
       → 让 Agent 能直接对 Vault 读写
       → 对症：Agent 与 Vault 之间原本没有通道

最下层，养护（Codex + obsidian-wiki）
       → 清空 Inbox、补上链接、重建索引，全自动
       → 对症：人工维护既费时间又容易忘

三层缺一层都跑不起来。 只搭第一层，Agent 读得进去却写得乱七八糟；只搭第二层，Agent 写得进去却不懂 Obsidian 的门道；只搭第三层，自动化有了，产出的东西却不合规范。

二、五个 Skill 逐个拆开讲

kepano/obsidian-skills 这个仓库里放了五个 skill，各自对应一种 Obsidian 文件格式或一项能力，每个 skill 就是一个装着 SKILL.md 的独立目录。

由于它遵循公开的 Agent Skills 规范，这些 skill 不只服务 Anthropic 自家的工具链——Claude Code、Codex CLI、Gemini CLI，以及任何兼容 Agent 的客户端都能直接调用。

动手之前，先把每个 skill 的能力边界和触发条件摸透。

Skill 1：obsidian-markdown，专管 Obsidian 写法的语法教练

这个 skill 教 Agent 怎么写出、改好带 wikilinks、embeds、callouts、properties 等专有语法的 Obsidian Flavored Markdown。碰到 Obsidian 的 .md 文件它就会启动，只要你嘴里出现 wikilinks、callouts、frontmatter、tags、embeds 或「Obsidian 笔记」这些词。

它凭什么排第一？

Claude Code 天生不认识 Obsidian 的私有格式。让它建笔记，wikilink 可能被写坏；让它改 .base，吐出来的 JSON 直接失效；让它碰 .canvas，生成的内容在 Obsidian 里压根打不开。 少了这个 skill，Claude 很可能给你写出标准 Markdown 链接（[Note Name](note-name.md)），图谱视图和反向链接跟着一起废掉。

obsidian-markdown 盯住的核心写法：

Markdown

# Obsidian Flavored Markdown 关键规则

## Wikilinks（内部链接）

正确：[[笔记名称]]

错误：[笔记名称](笔记名称.md)

## 带别名的 Wikilink

[[笔记名称|显示文字]]

## Embeds（嵌入）

![[笔记名称]]           # 嵌入整篇笔记

![[笔记名称#章节标题]]  # 只嵌入某一节

![[图片.png]]           # 嵌入图片

## Callouts（标注块）

> [!info] 信息标注

> 这里是内容

> [!warning] 警告

> 注意这件事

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

怎么唤起：

Bash

# 在 Claude Code / Codex 会话里

/obsidian-markdown

# 此后产出的所有 .md 都会按 OFM 规范来

Skill 2：obsidian-cli，Agent 伸进 Vault 的那双手

装上 obsidian-cli，Agent 就能通过 Obsidian CLI 读笔记、建笔记、做搜索、管任务与属性，还能碰插件和主题开发那一摊——重载插件、跑 JavaScript、抓报错、截图、查 DOM 都在射程内。

有一点要注意：它是通过 CLI 跟一个正在运行的 Obsidian 实例对话，所以 Obsidian 必须开着。

命令分类速查：

Bash

# ─── 文件操作 ───────────────────────────────

obsidian read file="路径/文件名.md"        # 把内容读出来

obsidian create name="路径/文件名"          # 新建一篇

  content="内容"

  template="模板名"

obsidian append file="文件名" content="追加内容"  # 往后接一段

obsidian delete file="文件名"              # 删掉

# ─── 搜索 ────────────────────────────────────

obsidian search query="关键词"            # 全文找

obsidian search tag="标签名"              # 按标签找

obsidian search property="status" value="active"  # 按属性找

# ─── 属性管理 ────────────────────────────────

obsidian property:set file="文件名"       # 写入属性

  name="status" value="done"

obsidian property:get file="文件名"       # 读出属性

  name="status"

# ─── 链接与图谱 ──────────────────────────────

obsidian backlinks file="文件名"          # 谁指向了它

obsidian tags                             # 全部标签清单

obsidian links file="文件名"             # 它指向了谁

# ─── 任务管理 ────────────────────────────────

obsidian tasks:list file="文件名"        # 列出待办

obsidian tasks:complete file="文件名"    # 勾掉第 3 行

  line=3

# ─── 每日笔记 ────────────────────────────────

obsidian daily:read                       # 打开今天那篇

obsidian daily:append content="内容"     # 往今天那篇里补

# ─── 插件开发（进阶）────────────────────────

obsidian plugin:reload name="插件名"     # 重载插件

obsidian js:run code="..."               # 执行 JS

obsidian dom:inspect selector=".class"   # 看看 DOM 长啥样

Skill 3：obsidian-bases，让 Vault 长出数据库能力

obsidian-bases 负责教 Agent 写和改 Obsidian Bases（.base 文件），里面可以带视图、过滤器、公式和摘要。遇到 .base 文件、需要给笔记做类数据库视图时它会启动，你提到 Bases、表格视图、卡片视图、过滤器、公式，它同样会启动。

Bases 是 2025 年上线的东西，它把每个 Vault 变成了一个迷你数据库：表格视图能建，查询能过滤，跨笔记的记录也能互相关联。

.base 的骨架长这样：

JSON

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

唤起并顺手建一个读书库：

Bash

/obsidian-bases

# 建一个读书追踪用的数据库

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

文件落地之后，Obsidian 会自己把整个库里 type: book-note 的笔记扫一遍，实时画成一张会动的表格。 你不必手动刷新，它永远停在最新状态。

Skill 4：json-canvas，把关系画成一张图

json-canvas 让 Agent 能生成和编辑 JSON Canvas 文件（.canvas），节点、边、分组、连接都能摆。处理 .canvas、画可视化画布、做思维导图或流程图时触发。

.canvas 的骨架：

JSON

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

一条容易踩的坑：JSON 字符串里换行要写 \n，别写两个字面反斜杠加 n——Obsidian 会老老实实把它显示成 \ 和 n 两个字符。

实战：让 Agent 画一张模块知识图谱

Bash

/json-canvas

# 把本课程的 Skill Stack 画成全景图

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

# 让智能体替你打理知识仓

先放一段画布结构，它呈现的是“导入—确认—推动—归档”的链路：内容生产与行动落地，最终都汇入长期资料仓。

```json
"text":"# dbs-content\n内容产出"},

      {"id":"n5","type":"text","x":300,"y":400,"width":200,"height":100,

       "text":"# dbs-action\n行动落地"},

      {"id":"n6","type":"text","x":150,"y":600,"width":200,"height":100,

       "text":"# Obsidian Vault\n长期归档"}

    ],

    "edges": [

      {"id":"e1","fromNode":"n1","toNode":"n3","label":"导入"},

      {"id":"e2","fromNode":"n2","toNode":"n3","label":"确认"},

      {"id":"e3","fromNode":"n3","toNode":"n4","label":"推动"},

      {"id":"e4","fromNode":"n3","toNode":"n5","label":"推动"},

      {"id":"e5","fromNode":"n4","toNode":"n6","label":"归档"},

      {"id":"e6","fromNode":"n5","toNode":"n6","label":"归档"}

    ]

  }'
```

这张图想说明的是：内容生产与执行力并不是终点，真正有价值的是把过程沉淀进可长期复用的资料仓。

## Skill 5：defuddle：网页净化入库

当你丢给模型一个网址，希望它阅读、分析或总结时，Defuddle 会先把页面正文抽出来，转成干净的 Markdown，同时清掉推广位、侧栏、推荐模块等干扰项，减少不必要的 token 消耗。

它适合处理在线文档、文章、博客以及普通网页。只有一种情况不需要它：链接本身已经以 .md 结尾，因为那已经是 Markdown，直接交给 WebFetch 即可。

你可以把它理解成一台页面净化器：进去的是嘈杂网页，出来的是规整文本与结构化元数据。

激活 + 使用：

```bash
/defuddle

# 将文章净化后放进收件箱
obsidian create \
  name="00-Inbox/文章-$(date +%Y%m%d)-某篇文章" \
  content="$(defuddle --md https://example.com/article)"

# 更完整的剪藏流程
defuddle --md https://某个URL \
  -o ~/.tmp/clipped.md

obsidian create \
  name="00-Inbox/剪藏-$(date +%Y%m%d)" \
  content="$(cat ~/.tmp/clipped.md)"

obsidian property:set \
  file="00-Inbox/剪藏-$(date +%Y%m%d)" \
  name="source" value="https://某个URL"
```

模型拿到页面后，会沿用 Defuddle 的思路剥离非正文内容，再按 OFM 的 frontmatter 规范保存成一篇干净条目。这和浏览器里的网页剪藏扩展能力相近，但更自动化，也更容易写成脚本反复执行。

## 三、让智能体读懂资料仓

### Step 1：先载入规则

这些技能不会自动出现。准备处理 .md、.base、.canvas 或网页之前，先输入对应的斜杠命令，把格式规范载入当前对话。

一次会话可以这样开场：

```bash
# 开场按任务载入技能
/obsidian-markdown    # 写或改 .md 条目
/obsidian-bases       # 建或改 .base 查询
/json-canvas          # 建或改 .canvas 图
/defuddle             # 净化网页

# 可同时载入多个
/obsidian-markdown
/json-canvas
```

### Step 2：给资料仓做一次全面体检

第一次深度使用前，先让智能体通读整个资料仓：

```bash
# 启用 markdown 规则与命令行工具
/obsidian-markdown

# 读取仓库结构
obsidian tags          # 检查标记是否规范
obsidian search query="type: atom"   # 统计原子条目
obsidian search tag="book"           # 查看书籍记录

# 请求健康报告
「请评估这个资料仓的状态：
  1. 哪些条目缺少 type？
  2. 哪些条目没有任何 wikilink？（孤岛）
  3. 收件箱里有哪些条目放置超过三天？
  4. 标记是否杂乱？（是否存在近似标记）
  请按优先级给出修复方案」
```

### Step 3：处理最常见的格式毛病

问题 A：旧式链接写法

```bash
/obsidian-markdown

「请找出资料仓里所有使用
 [文字](路径.md) 的链接，
 并转换为 [[文字]] 形式。
 动手前先给出待改文件清单，
 我确认后再改。」
```

问题 B：frontmatter 缺字段

```bash
「请查看 02-Skills/atoms/ 下的条目，
  找出缺少 type、source、topics、atom-type 的记录。
  先列清单，再逐项补齐（每一步都要我确认）。」
```

问题 C：标记过于杂乱

```bash
obsidian tags

# 发现杂乱标记后
「我的资料仓里有这些标记：
  [列出混乱标记]
  请设计一套层级清晰的新标记，
  并把旧标记批量替换。
  约束：层级最多三级，每个条目最多5个标记。」
```

## 四、Bases 实战：搭三个查询面板

目标很明确：借助 obsidian-bases 建立三个核心查询面板，让资料仓从“堆积条目”升级为“可检索系统”。

### 数据库 A：原子追踪

```bash
/obsidian-bases

obsidian create name="System/Bases/知识原子库.base" \
  content='{
    "filters": {
      "and": [
        {"field": "status", "operator": "!=", "value": "archived"},
        {"field": "type", "operator": "=", "value": "atom"}
      ]
    },
    "columns": [
      {"field": "atom-type", "width": 130},
      {"field": "confidence", "width": 90},
      {"field": "topics", "width": 210},
      {"field": "source", "width": 170},
      {"field": "date", "width": 100},
      {"field": "title", "width": 260}
    ],
    "sort": [{"field": "date", "direction": "desc"}],
    "groupBy": "atom-type"
  }'
```

建好后，它会自动呈现全部原子条目，并按 insight、anti-pattern、framework、case 分组；日期从新到旧排列，最新内容置顶；点击任意一行即可打开对应条目。

### 数据库 B：读书追踪

```bash
obsidian create name="System/Bases/读书追踪.base" \
  content='{
    "filters": {
      "and": [
        {"field": "type", "operator": "=", "value": "book-note"}
      ]
    },
    "columns": [
      {"field": "status", "width": 90},
      {"field": "atoms-count", "width": 80},
      {"field": "skill-path", "width": 190},
      {"field": "date-finished", "width": 110},
      {"field": "date-started", "width": 110},
      {"field": "author", "width": 140},
      {"field": "title", "width": 240}
    ],
    "sort": [
      {"field": "status", "direction": "asc"},
      {"field": "date-started", "direction": "desc"}
    ]
  }'
```

### 数据库 C：项目诊断看板

```bash
obsidian create name="System/Bases/项目看板.base" \
  content='{
    "filters": {
      "and": [
        {"field": "status", "operator": "!=", "value": "archived"},
        {"field": "type", "operator": "=", "value": "diagnosis-report"}
      ]
    },
    "columns": [
      {"field": "layer", "width": 70},
      {"field": "skills-used", "width": 190},
      {"field": "project", "width": 140},
      {"field": "date", "width": 110},
      {"field": "status", "width": 90},
      {"field": "title", "width": 240}
    ],
    "sort": [{"field": "date", "direction": "desc"}]
  }'
```

三个面板齐备后，再补一个总控页：

````bash
# 建立总控页
/obsidian-markdown

obsidian create name="System/主控面板" \
  content="---

type: dashboard

updated: $(date +%Y-%m-%d)

tags: [system, dashboard]

---

# 技能栈总控

## 查询面板

![[知识原子库]]

![[读书追踪]]

![[项目看板]]

## 近七日收件箱

```dataview

LIST

FROM '00-Inbox'

WHERE date(file.ctime) > date(today) - dur(7 days)

SORT file.ctime DESC

```

## 近期活跃原子

```dataview

LIST source

FROM '02-Skills/atoms'

SORT date DESC

LIMIT 10

```

## 命令备忘

| 命令 | 用途 |

|------|------|

| /dbs | 打开商业诊断入口 |

| /obsidian-markdown | 载入 OFM 规范 |

| /obsidian-bases | 载入查询编辑 |

| /json-canvas | 载入画布编辑 |

| /defuddle | 净化网页 |

| /dbs-save | 保存当前诊断 |

"
````

## 五、Codex + obsidian-wiki：让资料仓自动维护

核心思路只有一句：把 Codex 当成一个不露面的代理，定时起跑，专门处理那些“知道该做却总拖着不做”的整理工作。

它不需要聊天窗口。无头运行，读取文件树，执行规则，然后退出。分工也很清楚：推理交给 Claude，机械操作交给 Codex。

### Step 1：安装 obsidian-wiki

可以免克隆安装：

```bash
# 安装
pip install obsidian-wiki

# 初始化并指向仓库
obsidian-wiki setup --vault ~/Documents/My-Vault

# 校验
obsidian-wiki list      # 查看37个技能
obsidian-wiki info      # 查看配置
```

初始化会把配置写入 ~/.obsidian-wiki/config，并把 37 个技能装进所有支持的代理，包括 Claude Code、Cursor、Codex、Gemini、Hermes、Pi、Copilot、Trae、Kiro 等。技能以软链接方式安装，后续执行 pip install -U obsidian-wiki 即可同步升级。

### Step 2：理解它的工作模式

obsidian-llm-wiki 的目标，是把团队原始研究文件夹变成经过审查、可查询、能自我改进的 Obsidian wiki。它的原则是 headless-first，也就是无界面优先；只引用来源，不猜测。

工作流如下：

```text
原始素材（00-Inbox/raw/）

        ↓ obsidian-wiki ingest

Wiki 页面（wiki/）
  - 摘要
  - 概念
  - 反链
  - 冲突报告

        ↓ 人工审查

已审查知识（decisions/、architecture/、runbooks/）

        ↓

持续迭代
```

把原始素材放进 raw/，编译成 wiki/ 中的摘要、概念、反链和冲突报告；向代理提问时，得到带引用的答案；有价值的答案归档到 00-Inbox/AI-Output/。只有经过人工审查的内容，才会晋升到 decisions、architecture 和 runbooks。

### Step 3：给 Codex 安排自动维护任务

任务 A：每日收件箱清理

创建 System/Scripts/daily-inbox.md：

```markdown
# Codex 每日任务：收件箱清理

## 目标

处理 00-Inbox/ 中停留超过24小时的条目

## 规则

### 1. 归类

- 有 `type: atom` → 移到 02-Skills/atoms/

- 有 `type: book-note` → 移到 01-Books/

- 有 `type: content-output` → 移到 04-Outputs/

- 无 type → 加 `needs-review`，暂留收件箱

### 2. 元数据补全

- 缺 date → 用创建时间补上

- 缺 tags → 依据正文补1-2个标记

### 3. 孤岛检查

- 移动后没有任何 wikilink → 加 `orphan`

- 寻找可能相关的条目并建议连接

## 收尾

git add . && git commit -m "auto: 每日 Inbox 清理 $(date +%Y%m%d)"
```

无头执行：

```bash
# 终端运行，无需界面
codex --headless \
  --task "执行 System/Scripts/daily-inbox.md 里的任务" \
  --vault ~/Documents/My-Vault \
  --quiet

# 也可交给 obsidian-wiki
obsidian-wiki ingest --source "00-Inbox/*.md"
```

任务 B：每周知识图谱重建

创建 System/Scripts/weekly-graph.md：

```markdown
# Codex 每周任务：图谱维护

## 1. 反链审计

遍历 02-Skills/atoms/ 下的条目

读取「关联原子」字段

核对被关联条目是否回链
```

自动流程一旦跑起来，资料仓的整理就不再依赖某一天的自觉。

没找到对应条目？打开目标笔记，在「关联原子」里补上目标链接。

## 任务 2：标签归并

先跑一次 `obsidian tags`，重点看两类情况：

- 只挂在一篇记录上的标签：评估是否能并入更大的分类
- 含义接近的标签，比如 business 与 business-model：选一个作为主标签，其余归队

## 任务 3：补全 Canvas 关系图

打开 `System/Canvas/Skill-Stack-全景图.canvas`，对照最近新增的 atoms 与 concept-cards。

如果图里还没出现，就把它们挂到对应集群节点下。

## 任务 4：汇总每周知识增量

筛出 date 落在此周内的新增条目，整理成《本周知识增量报告》。

保存位置：

```text
System/WeeklyReview/$(date +%G-W%V).md
```

## 做完之后

提交一次变更：

```bash
git add -A && git commit -m "auto: 每周图谱维护 $(date +%G-W%V)"
```

## 任务 C：每月 Vault 体检（每月 1 日跑）

```markdown
# Codex 月度任务：Vault 体检

## 统计口径

- 按 type 分类统计条目总量
- 本月新增原子数
- 孤立条目比例：没有 wikilink 的条目 ÷ 全部条目
- Inbox 平均停留天数：从创建到归档
- Top 10 热门标签
- Top 10 高频被引条目（价值节点）

## 输出位置

保存到：

```text
System/MonthlyReport/$(date +%Y-%m).md
```

内容需包含上述指标，以及环比变化。

## 行动建议

基于体检结果给出 3 条可执行建议。

不要写空泛建议，要具体到：

```text
第 X 个孤立条目与第 Y 个原子高度相关，建议补充互链
```

## 完成动作

```bash
git add -A && git commit -m "auto: 每月体检 $(date +%Y-%m)"
```
```

## Step 4：配置 cron 定时执行

第一次使用 Codex CLI 时，写任务定义、跑通测试通常需要 2-3 小时，cron 配置还要再花约 30 分钟。

这属于一次性投入。配置完成后，后续 Vault 维护的时间成本几乎可以忽略。

这笔账很划算：一次性投入两三个小时，换来长期免手动整理。

```bash
crontab -e

# 每天 07:00：收件箱任务
0 7 * * * codex --headless \
  --task "执行 /path/to/vault/System/Scripts/daily-inbox.md" \
  --quiet >> /path/to/logs/daily.log 2>&1

# 每周一 08:00：索引重建
0 8 * * 1 obsidian-wiki rebuild-index \
  --vault /path/to/vault \
  >> /path/to/logs/weekly.log 2>&1

# 每月 1 日 09:00：体检
0 9 1 * * codex --headless \
  --task "执行 /path/to/vault/System/Scripts/monthly-report.md" \
  --quiet >> /path/to/logs/monthly.log 2>&1
```

验证 cron 是否真的在运行：

```bash
# 查看日志
tail -f /path/to/logs/daily.log

# 手动触发一次测试
codex --headless \
  --task "读取 /path/to/vault/00-Inbox/ 的内容，列出条目及其 type 字段" \
  --quiet
```

## 六、进阶：defuddle 配合 Obsidian 的研究流水线

你可以直接让 Claude 汇总会议记录，例如：

```text
把本周会议记录汇总成周度摘要，保存到 Weekly Reviews/2026-W10.md
```

在获得许可后，Claude 会读取记录，按 OFM 结构撰写摘要，并保存到你指定的位置。

再往前一步，可以把这套流程扩展成“文章/论文自动入库”流水线：

```bash
/defuddle
/obsidian-markdown

# 文章剪藏 + 整理
"处理下面这个链接：

  [粘贴文章 URL]

  请：
  1. 用 defuddle 清洗正文
  2. 生成 OFM 条目，frontmatter 包含 type: clipping、source、date、topics
  3. 提炼 3 个候选原子
  4. 放入 00-Inbox/
  5. 在 daily 中追加一条剪藏记录"
```

完整路径可以这样走：

```text
URL 输入
  ↓
defuddle 清洗
  ↓
干净 Markdown
  ↓
obsidian-markdown 规范化
  ↓
标准 OFM 条目
  ↓
提炼 3 个候选原子
  ↓
obsidian create
  ↓
00-Inbox/剪藏-YYYYMMDD.md
  ↓
obsidian daily:append
  ↓
今日记录追加剪藏信息
  ↓
Codex daily-inbox 次日归类
  ↓
02-Skills/atoms/ 或 01-Books/
```

## 七、知识晋升机制：分级准入

obsidian-wiki 里很关键的一条原则是：只有经过审查的内容，才进入 decisions、architecture、runbooks 这些高可信区域。

Skill Stack 把这条原则落成“四级晋升制”：

```text
L0：00-Inbox/
原始输入，尚未整理
24 小时内处理，Agent 会提醒

  ↓

L1：01-Books/ 或 02-Skills/atoms/
已归类，等待深化
被引用 3 次以上 → 进入晋升候选

  ↓

L2：02-Skills/frameworks/
经验证的框架卡
要求：至少 3 个真实案例支撑，写清失效条件，并能用于可追溯决策

  ↓

L3：System/Principles/
个人第一性原理
要求：影响过重大判断，有案例记录，属于无需检索即可调用的认知工具
```

可以用 Agent 来跟踪晋升：

```bash
/obsidian-bases

# 创建一张晋升候选表
# 过滤条件：type=atom，confidence=high
# 展示字段：title、atom-type、source、date
# 排序：date 倒序
```

每月也可以让 Agent 做一次晋升审计：

```text
请检查 02-Skills/atoms/ 下所有 confidence: high 的原子：
1. 过去 30 天里，哪些被至少 2 篇其他条目引用？
2. 哪些原子在 dbs-action、goal、diagnosis 的存档中实际出现过？
3. 给出建议升级到 frameworks 级的清单
4. 逐个说明升级理由
```

## 八、整体自动化结构

```text
输入层
  书籍 PDF     → book-to-skill → 01-Books/
  网页 URL     → defuddle      → 00-Inbox/
  手写记录     → obsidian-cli  → 00-Inbox/
  dbs 诊断     → dbs-save      → 03-Projects/
  内容产出     → obsidian create → 04-Outputs/

        ↓

00-Inbox 暂存区

        ↓
Codex daily（每日 07:00）

    自动归档 / 标记 needs-review

        ↓

正式区域
  01-Books/      书籍与技能
  02-Skills/     atoms、frameworks、concepts
  03-Projects/   诊断与执行
  04-Outputs/    发布内容

        ↓
Codex weekly（每周一 08:00）
图谱维护、补充反向引用

        ↓
Canvas 关系图

        ↓
Codex monthly（每月 1 日 09:00）
体检报告、晋升审计

        ↓
System/Principles/
第一性原理库
```

每一步都会留下 git 提交记录，任意状态都可以回滚。

## 九、常见问题拆解

Q1：obsidian-cli 提示无法连接 Obsidian

```bash
# 先打开 Obsidian 桌面端
obsidian help  # 能返回命令列表，说明连接正常

# 如果仍失败
# 打开：设置 → 社区插件 → 搜索 CLI → 确认已启用
```

Q2：Codex 无头运行后格式混乱

```bash
# 在任务 .md 顶部加入格式约束：

# - 双链使用 [[文件名]]
# - 每篇条目都要有 YAML frontmatter
# - 标签写成 #标签，元数据中写 tags: [标签1, 标签2]
# - JSON 字符串里的换行用 \n
```

Q3：自动任务跑完后，如何确认没出错？

```bash
# 查看提交历史
git log --oneline | head -20

# 查看某次提交改了什么
git show HEAD~1

# 出错就回滚
git revert HEAD~1
```

Q4：obsidian-wiki 和 obsidian-skills 是什么关系？

两者是配套关系，缺一个都不完整。

## 十、结语：从静态资料到自运转系统

很多资料存放处最后都变成了沉睡仓库：东西塞进去，就再也没被打开过。

问题不在 Obsidian，也不在个人懒，而是缺少持续运转的机制。

obsidian-skills 的出现，把个人知识管理工具和自主 AI Agent 连接起来，让 Vault 与数据结构可以被更结构化、更程序化地操作。

这意味着 Obsidian 不再只是被动容器，而开始变成能被 Agent 主动整理的知识基础设施。

关系网络会自己生长。Codex CLI 承担索引与连接工作：新条目进入后，它会扫描 Vault，找出涉及相似概念、方法或作者的旧条目，并补上互链。新条目指向旧条目，旧条目也更新“另见”部分。互链正是关系网络的价值所在。

真正目标是让资料从“需要你伺候”变成“自己生长”。你负责放入高质量内容：书籍、原子、诊断报告。整理、建链、生成报告、提交存档，交给系统。

跑顺之后，你会发现三个月前读到的某个原子，出现在今天的商业诊断报告里。这不是偶然，而是互链自动完成了连接。

这才是活资料库的手感。

💡 一个总需要你维护的资料库，最终大概率会被放弃；一个能自动维护自己的资料库，才更像真正的第二大脑。用这套系统，让知识从“存进去”变成“长出来”。