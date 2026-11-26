# Obsidian 知识库自动化指南：高效剪藏、智能体检与自动运维

## 5、defuddle：把网页自动净化并写入笔记库

defuddle 是一款终端工具，能把网页转化为干净的 Markdown 正文，自动剔除广告、导航条、推荐区等干扰项，降低 Token 消耗，方便后续存入笔记库。它适用于在线文档、博客、新闻文章等常规网页。如果链接本身以 .md 结尾，说明已经是 Markdown 格式，可直接抓取，无需再用 defuddle 处理。

启用该功能：

/defuddle

**场景一：清洗后直接写入收件箱**

```bash
obsidian create \
  name="00-Inbox/网页-$(date +%Y%m%d)-示例文章" \
  content="$(defuddle --md https://example.com/page)"
```

**场景二：完整网页剪藏流程**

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

Claude 在抓取页面后，会沿用 defuddle 的处理逻辑去除非正文干扰，并按规范的 OFM 前置元数据格式保存为干净的 Markdown 笔记。这与 Obsidian 浏览器剪藏扩展的功能相似，但更进一步，支持自动化脚本与批量操作。

## 三、让 AI 深度读懂你的个人知识库

这些功能模块不会自动载入。处理特定文件类型之前，必须先运行匹配的斜杠命令，将格式规则加载到当前会话中。

**会话启动示例：**

```bash
# 根据任务类型加载对应 skill
/obsidian-markdown    # 编辑 .md 笔记时使用
/obsidian-bases       # 创建或修改 .base 数据库时使用
/json-canvas          # 制作或修改 .canvas 图谱时使用
/defuddle             # 处理网页链接时使用

# 涉及多种文件类型时，可一次性加载多个
/obsidian-markdown
/json-canvas
```

开启会话后，先按本次任务的类型加载相应的 skill，保证后续操作能正确识别文件格式。

### 第一步：确认命令加载的时机

### 第二步：请 AI 对你的 Vault 做全面体检

初次深度使用，先让 AI 完整读取你的知识库：

```bash
/obsidian-markdown
```

接着执行基础检查：

```bash
obsidian tags             # 核查标签体系是否规范
obsidian search query="type: atom"   # 统计原子笔记总数
obsidian search tag="book"           # 查看图书笔记分布情况
```

然后下达诊断指令，要求 AI 输出健康报告：

> 「请帮我诊断这个 Vault 的健康状态：
> 1. 有多少笔记缺少 type 属性？
> 2. 有多少笔记没有指向其他笔记的 wikilink？（孤立笔记）
> 3. 有多少笔记在 00-Inbox 中停留超过三天未处理？
> 4. 标签体系是否混乱？（是否有大量近似标签）
> 请按优先级给出修复建议。」

### 第三步：修复 Vault 中常见的格式问题

**问题 A：历史笔记使用了错误的链接格式**

在 Vault 中搜索所有采用 `[文字](路径.md)` 写法的链接，将其统一改为 `[[文字]]` 的 Wiki 链接形式。修改前先列出需要处理的文件，确认无误后再执行替换。

**问题 B：frontmatter 缺少必要属性**

检查 `02-Skills/atoms/` 目录下所有笔记，找出缺少 `type`、`source`、`topics`、`atom-type` 字段的文件，列出清单，逐一补充，每处都需你确认。

**问题 C：标签规范化**

运行 `obsidian tags` 查看现有标签。如果标签混乱，就设计一套规范体系，把旧标签批量替换成新标签。规则：层级不超过三级，每篇笔记最多保留五个标签。

## 四、用 obsidian-bases 建立三个核心数据库视图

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

这个视图会把全部知识原子按 insight、anti-pattern、framework、case 分组，日期倒序排列，最新的永远置顶；点击任意行即可直接打开对应笔记。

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

三个数据库就位后，新建一张主控面板笔记，把三个视图嵌入进去，并加入本周待处理、最近活跃原子、快捷命令速查等模块。

## 五、利用 Codex + obsidian-wiki 实现 Vault 自动运维

核心思路：让 Codex 充当“无界面 Agent”，定期在后台运行，处理那些“人知道该做却总拖延”的整理工作。分工上，Claude 负责推理、写作与分析；Codex 负责机械操作，完成任务后自行退出。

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

obsidian-wiki 将团队原始研究资料转化为可审查、可查询、能自我改进的 Obsidian wiki，设计原则是“无界面优先”——引用来源，绝不猜测。

核心流程：

- 原始素材（00-Inbox/raw/ 目录）
- ↓ obsidian-wiki ingest
- Wiki 页面（wiki/ 目录）：摘要页、概念页、反向链接、矛盾报告
- ↓ 人工审查
- 已审查知识（decisions/、architecture/、runbooks/）
- ↓ 持续迭代

把原始素材丢进 raw/ 目录，编译成 wiki/ 里的摘要、概念页、反向链接和矛盾报告；向 Agent 提问时获得带引用的答案；有用的答案归档到 00-Inbox/AI-Output/。只有经过审查的知识，才会晋升到 decisions、architecture 和 runbooks。

### 第三步：为 Codex 建立自动维护任务

#### 任务 A：每日 Inbox 清理（每天自动运行）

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

#### 任务 B：每周知识图谱重建（每周一自动运行）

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