Skill 5：defuddle — 网页内容自动清洗入库

defuddle 是一个 CLI 工具，专门从网页中提取干净的 Markdown 正文，剔除广告、侧边栏、推荐模块等冗余信息，既节省 token 又方便入库。适用于在线文档、博客、文章等标准网页。若链接本身以 .md 结尾，说明已经是 Markdown 格式，无需 defuddle，直接抓取即可。

激活命令：

/defuddle

使用示例：把文章清洗后存入 Inbox

```bash
obsidian create \
  name="00-Inbox/文章-$(date +%Y%m%d)-某篇文章" \
  content="$(defuddle --md https://example.com/article)"
```

更完整的网页剪藏工作流：

```bash
defuddle --md https://某个URL \
  -o ~/.tmp/clipped.md

obsidian create \
  name="00-Inbox/剪藏-$(date +%Y%m%d)" \
  content="$(cat ~/.tmp/clipped.md)"

obsidian property:set \
  file="00-Inbox/剪藏-$(date +%Y%m%d)" \
  name="source" value="https://某个URL"
```

Claude 抓取页面后，会按照 defuddle 的处理逻辑剥离非内容元素，并以正确的 OFM frontmatter 保存干净的 Markdown 笔记。效果相当于 Obsidian 浏览器剪藏扩展，但支持自动化和脚本化。

三、让 Agent 深度读懂你的知识库

这些功能模块并不会自动加载。在处理特定文件类型前，需要先运行对应的斜杠命令，把格式规则载入当前对话：

- 编辑 .md 笔记：/obsidian-markdown
- 创建或改动 .base 库：/obsidian-bases
- 制作或修改 .canvas 图谱：/json-canvas
- 处理网页链接：/defuddle

若任务涉及多种文件，可一次性加载多个命令。

Step 1：激活顺序的正确理解

会话开始时，根据本次任务类型加载对应 skill：

```bash
/obsidian-markdown    # 如果要写/编辑 .md 笔记
/obsidian-bases       # 如果要创建/修改 .base 数据库
/json-canvas          # 如果要创建/修改 .canvas 图谱
/defuddle             # 如果要处理网页 URL
```

Step 2：让 Agent 做 Vault 全面体检

首次深度使用时，先让 Agent 读懂你的整个 Vault：

```bash
/obsidian-markdown
```

然后执行以下检查：

```bash
obsidian tags          # 看现有标签体系是否规范
obsidian search query="type: atom"   # 看有多少原子笔记
obsidian search tag="book"           # 看书籍笔记分布
```

接着下达诊断指令，让 Agent 出具健康报告：

「请帮我诊断这个 Vault 的健康状态：

  1. 有多少笔记没有 type 属性？

  2. 有多少笔记没有 wikilink 到其他笔记？（孤立笔记）

  3. 有多少笔记在 00-Inbox 里超过3天未处理？

  4. 标签体系是否混乱？（有没有大量相似标签）

  给我一个优先级排序的修复建议」

Step 3：修复 Vault 里最常见的格式问题

问题 A：历史笔记用了错误的链接格式

找出 Vault 中所有采用 [文字](路径.md) 写法的链接，把它们统一改成 [[文字]] 的 Wiki 链接格式。改动前先列出受影响的文件清单，确认无误后再执行替换。

问题 B：frontmatter 缺少必要属性

检查 02-Skills/atoms/ 目录下的全部笔记，找出缺少 type、source、topics、atom-type 这些字段的文件，列出清单后逐一补全（每一处都需要你确认）。

问题 C：标签规范化

运行 obsidian tags 查看现有标签。如果发现标签混乱，就设计一套规范体系，把旧标签批量替换为新标签。规则是：层级不超过三级，每篇笔记最多保留五个标签。

四、用 obsidian-bases 构建三个核心数据库视图

目标是让知识库从「笔记堆砌」升级为「可查询的知识系统」。

数据库 A：知识原子追踪库

创建文件 System/Bases/知识原子库.base，配置如下：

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

这个视图会自动按 insight / anti-pattern / framework / case 分组展示所有知识原子，按日期倒序排列，最新的永远置顶；点击任意行即可直接打开对应笔记。

数据库 B：读书追踪与进度管理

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

数据库 C：项目诊断状态看板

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

三个数据库就位后，创建主控面板笔记 System/主控面板：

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
|
```

五、用 Codex + obsidian-wiki 实现 Vault 自动维护

核心思路：让 Codex 充当「无界面 Agent」，定期后台运行，处理那些「人知道该做却总拖延」的整理工作。分工上，Claude 负责推理、写作与分析；Codex 负责机械操作，完成任务后自行退出。

Step 1：安装 obsidian-wiki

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

Skills 以软链接形式安装，执行 pip install -U obsidian-wiki 即可在所有兼容的 Agent 中同步升级。

Step 2：理解 obsidian-wiki 的工作模式

obsidian-wiki 将团队原始研究资料转化为可审查、可查询、能自我改进的 Obsidian wiki，设计原则是「无界面优先」——引用来源，绝不猜测。

核心流程：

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

把原始素材丢进 raw/ 目录，编译成 wiki/ 里的摘要、概念页、反向链接和矛盾报告；向 Agent 提问时获得带引用的答案；有用的答案归档到 00-Inbox/AI-Output/。只有经过审查的知识，才会晋升到 decisions、architecture 和 runbooks。

Step 3：建立 Codex 自动维护任务

任务 A：每日 Inbox 清理（每天自动运行）

创建 System/Scripts/daily-inbox.md 任务文件：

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
codex --headless \
  --task "执行 System/Scripts/daily-inbox.md 里的任务" \
  --vault ~/Documents/My-Vault \
  --quiet

# 或者通过 obsidian-wiki 执行
obsidian-wiki ingest --source "00-Inbox/*.md"
```

任务 B：每周知识图谱重建（每周一自动运行）

创建 System/Scripts/weekly-graph.md：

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