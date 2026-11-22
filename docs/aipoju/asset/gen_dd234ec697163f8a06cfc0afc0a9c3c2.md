# 别让 CLAUDE.md 变成废话堆：AI 员工手册该怎么写？

第一版（初稿）——某一人公司主理人最初写的 CLAUDE.md 片段：

## 基本编码约定

- 代码要写得清晰易读
- 变量命名要有意义
- 函数要有注释
- 要遵循最佳实践
- 错误要妥善处理

这五条基本上都是空话。AI 默认就会做这些事，把它们写进文档等于白写，还浪费掉宝贵的 200 行额度。

第三版（优化版）——同一节，三个月后演化而来：

## 关键 Gotcha（不易察觉的坑）

- 数据库查询必须做 projection——之前一次抓取整份文档导致内存溢出，系统宕机两小时
- 时间戳必须用 UTC 存储——之前 cron 任务因服务器时区问题误触发，错发了 300 封邮件
- 支付回调必须保证幂等——之前重复回调导致一位用户被扣款三次

看出来区别了吗？初版写的是“AI 本来就会的”，优化版写的是“团队亲身踩过的具体坑 + 后果”。优化版的每一条，AI 都猜不到，必须明确告知；并且带上了后果（宕机两小时、错发 300 封邮件、重复扣款三次），AI 会更加重视。

演化方法：一开始别追求完美。第一版烂没关系，每次 AI 犯了一本可避免的错误，你就把这个坑加进 Gotcha 列表。三个月后，你的 CLAUDE.md 自然会从“废话合集”变成“血泪精华”。一份好的 CLAUDE.md 是踩出来的，不是抄出来的。

本章金句：只写 AI 看不出来的信息。50 行真正的 Gotcha，胜过 300 行废话规则。

## 第三大章：补能力，落场景，守底线

### 第 5 章 · 配脑手：让 agent 有能力还记得你

能力层需要分清职责：skills、agents、commands、hooks 分别解决不同类型的协作问题。

M6-05.png

#### 5.1 四件套：skills / agents / commands / hooks

##### 5.1.1 各自职责——一张表说清

AI 员工的“能力”由这四件套组成。很多人分不清楚，结果用混了。下面一张表说清：

| 件套 | 是什么 | 怎么触发 | 什么时候用 |
|------|--------|----------|------------|
| skills | 大块认知能力 | AI 阅读描述后自动判断 | 复杂任务（写文章/做分析） |
| commands | 快捷斜杠命令 | 你输入 /<名字> | 高频短操作（/review /commit） |
| agents | 专家子 agent | Task 工具调用 | 委托独立子任务 |
| hooks | shell 级机械检查 | 工具调用前后自动执行 | 安全/格式/审计（不靠 AI 判断） |

##### 5.1.2 什么时候用哪个

记住这个判断逻辑：

- 要 AI 自己判断该不该用 → skills（渐进式触发）
- 要你主动喊它干 → commands（显式触发）
- 要派一个独立专家去做 → agents
- 要 100% 强制执行、不靠 AI 判断 → hooks

最后一条最关键。hooks 是唯一能“绕过 AI 判断”的——它是 shell 命令机械执行。你想让“AI 永远不能执行 rm -rf”，只在 CLAUDE.md 里写规则不保险（AI 可能忽略），只有靠 hooks 才是硬约束。

给几个一人公司高频用法的具体例子，你可以直接参照配置：

| 你想要的效果 | 用哪个件套 | 怎么配 |
|--------------|------------|--------|
| AI 写完代码自动跑 prettier | hooks（PostToolUse + Edit） | 见 5.3 脚本改一行 |
| 输入“/审稿”就跑完整审稿流程 | commands | 建 .claude/commands/审稿.md |
| 写公众号文章用我的风格 | skills | 装 omnithink-writer / doc-clone |
| 派个专家做竞品调研 | agents | 建 .claude/agents/competitor-researcher.md |
| AI 改 .env 前必须问我 | hooks（PreToolUse + match .env） | matcher 设 Edit + 路径过滤 |

关于 commands 的命名有个小技巧：用中文命名也可以（审稿.md → /审稿），对中文一人公司更顺手。但要注意，commands 适合“高频、动作明确、每次都一样”的操作（如 /commit、/审稿）；如果是“需要 AI 判断该不该做”的，用 skills。

再给个 agent 的具体写法，你照着改就能用。建立 .claude/agents/competitor-researcher.md：

---

name: competitor-researcher

description: 竞品调研专家。需要研究某个竞品的定位/定价/内容策略时用。

model: sonnet

tools: [WebSearch, Read, Write]

---

你是一个竞品调研专家。接到竞品名后：

1. 搜索竞品官网 + 社媒 + 公开报道
2. 提取：定位、定价、核心卖点、内容策略
3. 输出到 30-Resources/竞品/<竞品名>.md
4. 标注每条信息的来源链接，找不到的标 [待核实]

注意 frontmatter 里的字段：description 决定 AI 什么时候自动派这个 agent（写得越具体，触发越准）；tools 限制它能用哪些工具（最小权限原则，调研 agent 不需要 Bash）；model 选模型（调研用 sonnet 够了，省钱）。这就是 agent 的最小完整结构——一人公司按这个模板，需要什么专家就建一个。

#### 5.2 让 agent 跨 session 记住你

##### 5.2.1 三种记忆策略：主动持久 vs stateless+MCP

记忆是 AI 员工最关键的能力。目前主流四个框架有三种策略：

- 主动持久（Claude Code / Hermes）—— AI 自己判断什么值得记，主动写进 memory 文件。优点：省心，AI 自动积累。缺点：可能记错（需要审计）。
- stateless + MCP 委托（Codex）—— 默认不记，记忆外包给 MCP server（如 MemNexus / Basic Memory）。优点：隐私合规、记忆跟人走。缺点：要自己接 MCP。
- 无原生记忆（早期工具）—— 每次从零开始。一人公司基本别选这种。

##### 5.2.2 一人公司的记忆方案选择

一人公司怎么选？看你的核心诉求：

- 想省心、自动积累 → Claude Code 的 Auto Memory（它自己写 ~/.claude/projects/<hash>/memory/MEMORY.md）
- 想记忆跨工具迁移、不锁定厂商 → Codex + MemNexus（记忆存在你自己的数据库里）
- 想 AI 越用越懂你的个人画像 → Hermes 的 USER.md（自动 user model，跨 session 累积你的偏好）

有一条实操提醒：Auto Memory 要定期审计。AI 自动写的记忆会过时、会出错。每月花 10 分钟 grep 一遍 MEMORY.md，删掉错的。否则错误记忆会长期污染——这是 Auto Memory 的暗坑。

为什么记忆要用“具体案例”而不是“抽象规则”？这里借中医的智慧讲一下。中医传承两千年靠的不是教材，是“医案”——具体某个病人的症状、辨证、用药、效果。后来的医生通过“这个新病人像某个医案”来类比治疗。为什么不直接写“咳嗽用 X 药”这种规则？

因为同样咳嗽，不同体质/季节/年龄对应完全不同的治法，抽象规则一定错，具体案例才保留了“情境”。

AI 的记忆是同理。好的 Auto Memory 条目不是“调试要仔细”（抽象废话），是“在 X 项目用 Y 方法解决了 Z bug”（具体案例 + 情境）。这就是为什么 Claude Code 的记忆用主题文件（debugging.md / patterns.md）记具体经验，而不是记规则清单。

你审计记忆时，留下带情境的具体案例，删掉空洞的抽象规则——这是让 AI 记忆越来越值钱的关键。

#### 5.3 第一个 hook：自动安全检查

##### 5.3.1 PreToolUse 阻止危险命令

教你配第一个 hook，也是最该配的——阻止 AI 执行危险 bash 命令。

原理：PreToolUse hook 在 AI 调用工具前触发。如果检测到危险命令，返回 exit code 2 就能阻止。

##### 5.3.2 复制即用的 hook 脚本

建立文件 ~/.claude/hooks/check-dangerous.sh：

```bash
#!/usr/bin/env bash

INPUT=$(cat)

COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')

DANGEROUS=(
  "rm -rf /"
  "rm -rf ~"
  "curl .* | sh"
  "chmod 777 -R"
)

for pattern in "${DANGEROUS[@]}"; do
  if echo "$COMMAND" | grep -qE "$pattern"; then
    echo '{"block":true,"message":"危险命令已拦截: '"$pattern"'"}'
    exit 2
  fi
done

exit 0
```

然后在 ~/.claude/settings.json 注册：

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{"type": "command", "command": "~/.claude/hooks/check-dangerous.sh", "timeout": 5}]
      }
    ]
  }
}
```

配好后测一下：让 AI 试着跑 rm -rf ~/test，它会被拦截。这就是你的第一道安全防线——机械的、不靠 AI 判断的硬约束。

一个反面教训：有人完全靠 CLAUDE.md 写“不要执行危险命令”，没配 hook。结果某次 AI 在处理一个边界情况时，改写了命令形式绕过了“危险”关键词，真删了文件。软约束（写规则）挡不住，硬约束（hook）才挡得住。

##### 5.3.3 如果你用 Codex：MCP 记忆配置实例

Codex 默认 stateless（不记忆），但你大概率需要让它记住项目。方案是接一个记忆 MCP server。以 MemNexus 为例，在 ~/.codex/config.toml 里加：

```toml
[[mcp_servers]]
name = "memnexus"
command = "memnexus-mcp"
args = ["--config", "~/.config/memnexus/config.toml"]
env = { MEMNEXUS_PROJECT = "default" }
auto_start = true
```

配好后，Codex 在 session 中产生的项目知识会经 MemNexus 持久化——它用“轻模型抽取 + 重模型整合”的两阶段 pipeline 把记忆存进你自己的 SQLite 数据库。下次启动自动召回。

这套方案对一人公司的好处是记忆跟你走、不锁定厂商——记忆在你本地数据库，哪天换工具也带得走。这正是第 8 章“文件主权”的提前实践。

社区还有几个可选方案：Basic Memory（最轻量，单文件 markdown 索引，适合个人轻度使用）、MCP Backpack（跨工具可移植）、codebase-memory-mcp（代码库特化，155 语言毫秒级索引）。一人公司从 Basic Memory 起步最省心，重度用 MemNexus。

本章金句：软约束靠 AI 自觉，硬约束靠 shell 机械执行。安全这种事，永远用硬约束。

### 第 6 章 · 落场景：选你的场景照着搭工作区

场景落地的本质，是把业务里的决策流翻译成能被 AI 反复读取和接力的文件树。

M6-06.png

#### 6.1 自媒体场景工作区

##### 6.1.1 原料/主稿/分发/视觉/日志五层（可 copy）

自媒体的核心痛点不是“AI 不会写”，而是“一份原稿怎么在不同平台再生长”。工作区按五层分：

自媒体工作区/

├── 00-原料/          # 采集 + 拆解 + 金句池
├── 10-主稿/          # 一稿（公众号长文为主）
├── 20-平台分发/      # 公众号/小红书/知乎/B站/抖音 各一份
├── 30-视觉资产/      # 封面/卡片/信息图
├── 90-发布日志/      # 已发布 + 数据回流
└── .claude/skills/   # omnithink-writer / xiaohongshu-forge / humanize-forge / title-forge

关键原则：原料/主稿/分发三层物理分离——改一处不污染原稿；分发按平台命名不按主题——同一主题在每平台有独立文件。

下面这张截图式引导，把“原料、主稿、分发、视觉、日志、能力层”放到同一个工作区视图里，方便你照着搭第一版。

M8-02-workspace-tree.png

##### 6.1.2 真实案例 + 反模式

真实案例：开源项目 iniwap/AIWriteX（微信公众号全自动 AI 工具），把“过朱雀检测”做成独立模块——这是 2026 中文 AI 自媒体的硬指标。它的多平台分发覆盖公众号/小红书/百家号/抖音。

反模式（真实失败）：很多创作者用 AI 生成后直接发布，2026 Q1 遭遇大规模平台限流——公众号朱雀检测、小红书原创度算法识别出“AI 直接生成”内容降权。修复：发布前必经“去 AI 味”环节（可用 hook 自动跑 humanize-forge）。AI 写完 ≠ 能发，中间必须有“拉回人味”的一步。

第二个反模式是“过度 batch”。有人为了“规模化”，一次性让 AI 生成几十篇批量发。结果批量生成 = 批量同质——AI 在同一上下文连续生成 10 篇，必然惊人地像，平台算法一眼识破。规模化 ≠ 批量化。

真正的规模化是“流程化 + 异步化”——把流程拆成可重复的阶段（原料→主稿→分发→去味），每阶段独立异步，用文件系统当阶段间的桥。

中文自媒体还有个独特的“工具税”你得知道：英文创作者一个内容工具 + 一个排版工具就够，中文创作者还要加 AI 味检测 + 风格克隆 + 敏感词筛 + 标题优化。所以中文自媒体的 .claude/skills/ 通常比英文同行复杂得多。这不是你的问题，是中文平台环境决定的——接受它，把这些环节都配成独立 skill。

#### 6.2 量化场景工作区

##### 6.2.1 数据/策略/回测/执行/复盘 + 风控独立

量化场景的文件管理本质是风控的物理实现。五链路必须严格分层：

量化工作区/

├── 00-数据/          # raw / factors / alt-data
├── 10-策略/          # research / alpha / portfolio / risk
├── 20-回测/<run-id>/ # 每次回测独立 run（不覆盖）
├── 30-执行/          # orders / positions / execution-rules.md
├── 40-复盘/          # daily / weekly / postmortem
├── 90-合规审计/      # audit-log.jsonl（仅追加）
└── .claude/agents/   # researcher / trader / risk-officer / auditor（独立！）

##### 6.2.2 真实案例 + 反模式

真实案例：TauricResearch/TradingAgents（v0.2.4）用三大角色 agent 分工——Research Manager + Trader + Portfolio Manager，配 LangGraph checkpoint + 持久化决策日志。所有 agent 决策可审计——这是量化框架的硬要求。

反模式（真实失败）：用一个 agent 同时做研究+执行+风控。出问题后没有任何防火墙。正确做法是 auditor.md 与执行 agent 完全隔离——它只读 audit-log.jsonl，不读 trader 的状态。还有个高频坑：回测每次覆盖前一次，结果无法复盘“上次为什么亏”。修复：20-回测/<run-id>/ 每次独立目录。

量化场景的现实预期（ROI）：据公开回测数据，成熟 AI 量化策略 Sharpe 约 1.2-1.8、胜率 45-60%。注意实盘会因滑点/手续费衰减——回测 Sharpe 2+ 在实盘常只剩 1 出头。别信“暴富”，信“专业级稳定”。

#### 6.3 销售转化场景工作区

##### 6.3.1 一 deal 一目录 + 决策链 + 异议库

转化场景的关键是让一个客户的全部上下文跨阶段连续传递：

销售工作区/

├── 10-pipeline/deals/<deal-id>/   # 一 deal 一目录
│   ├── account.md                 # 客户画像
│   ├── stakeholders.md            # 决策链（谁能拍板）
│   ├── objections.md              # 异议清单
│   └── decision-log.md            # 决策记录
├── 20-customer-success/           # onboarding / health-score / qbrs
├── 30-renewal/champion-map.md     # 内部 champion 培育
├── 40-collateral/                 # battlecards / case-studies / 异议库
└── .claude/skills/                # sales:* 簇（account-research / call-prep / forecast 等）

##### 6.3.2 真实案例（Ravindu 30 天 +40%）

真实案例：一个单人创业者让 AI 全程跑业务 30 天——AI 重新激活了 6 个月前的 warm lead，全程自主完成个性化邮件、答疑、定制 demo、价格谈判，最终签下 32K 涨到 $45K（+40%）。

关键在“warm lead 重新激活”——这是销售里难度最高的场景（cold lead 简单，warm lead 需要“再触达”恰到好处）。能做到的前提是：这个客户的完整上下文（之前聊过什么、为什么没成）都在 deals/<id>/ 目录里，AI 能读到。