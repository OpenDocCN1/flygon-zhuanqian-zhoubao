清晨五点半，Radar 悄悄上线，把新一天的信息重新打捞一遍——你还在睡，一天的活已经开始了。

上午十点，Pixel 开工。封面、正文配图、社交平台卡片，它一次性全包，前后十来分钟。

十点一刻，图片推到你手机上。你只需要挑一张顺眼的封面，点确认。

十点半，内容发布。剩下的时间完全归你，泡杯咖啡，做点跟工作无关的事。

……

夜里九点，Metric 接班。它先把当天内容的数据捞回来，压成一份日报；要是这天正好是周日，还会多产出两份：信源质量周报和管道效率周报。收尾时，它把结论分别写进 Editor 与 Quill 的反馈目录。全程约十五分钟。

九点一刻，日报躺在你手机里，可能就是这么一句："今天这篇在知乎收藏率不错，可以做成系列。"这句判断不会烂在报表里——明天 Editor 给选题打分时，它就是权重的一部分。

十点，系统彻底安静。你安心睡。

## 7.2 一天下来，你真正要拍板的事

| 时刻 | 你的动作 | 花多久 |
| --- | --- | --- |
| 06:35 | 扫一眼晨报 | 3 分钟 |
| 07:40 | 选题点头（回个数字即可） | 2 分钟 |
| 09:30 | 过终稿、留意见 | 10-15 分钟 |
| 10:15 | 定封面、放行 | 3 分钟 |
| 21:15 | 翻翻数据日报 | 3 分钟 |
| 合计 | | 21-26 分钟 |

25 分钟，你只做判断，执行全交给系统。

再看改造前的样子：光是读三条推送、在三个后台之间来回跳，40 到 60 分钟就没了，文章还一个字没写。

## 八、文件怎么摆，配置怎么写

### 8.1 完整目录一览

```text
~/.openclaw/

├── openclaw.json                          # 主配置（6 Agent 声明）
│
├── workspace-radar/                       # Radar 工作区
│   ├── SOUL.md
│   ├── sources.md                         # 信息源总清单
│   ├── feeds.opml                         # RSS 订阅源文件
│   └── skills/
│       ├── blogwatcher/
│       ├── airadar/
│       └── browser-automation/
│
├── workspace-cortex/                      # Cortex 工作区
│   ├── SOUL.md
│   ├── dispatch-rules.md                  # 分拣规则（可被 Metric 反馈修改）
│   └── memory/                            # Cortex 的分拣偏好记忆
│
├── workspace-editor/                      # Editor 工作区
│   ├── SOUL.md                            # 已更新（6 维评分）
│   ├── style-guide.md
│   └── memory/
│       ├── topic-history.json             # 历史选题记录
│       └── metric-feedback.md             # Metric 的最新反馈
│
├── workspace-quill/                       # Quill 工作区
│   ├── SOUL.md
│   ├── style-guide.md
│   └── memory/
│       ├── writing-preferences.json
│       └── metric-feedback.md
│
├── workspace-pixel/                       # Pixel 工作区
│   ├── SOUL.md
│   ├── brand-assets/
│   └── skills/
│       └── openai-image-gen/
│
├── workspace-metric/                      # Metric 工作区
│   ├── SOUL.md                            # 已更新（三新职责）
│   └── memory/
│       └── historical-data.json
│
└── shared-output/                         # 共享输出目录
    ├── radar/
    │   ├── raw-intel-2026-03-03.json
    │   └── ready-2026-03-03.flag
    ├── cortex/
    │   ├── morning-brief-2026-03-03.md    # 管道 A
    │   ├── intel-digest-2026-03-03.md     # 管道 B
    │   ├── topic-feed-2026-03-03.md       # 管道 C
    │   ├── cross-reference-2026-03-03.json
    │   └── ready-2026-03-03.flag
    ├── editor/
    │   └── topic-cards-2026-03-03.md
    ├── quill/
    │   ├── research-2026-03-03.md
    │   ├── outline-2026-03-03.md
    │   ├── draft-2026-03-03.md
    │   └── final-2026-03-03.md
    ├── pixel/
    │   ├── covers/
    │   ├── inline/
    │   └── social/
    └── metric/
        ├── daily-2026-03-03.md
        ├── system-health-2026-03-03.md
        ├── weekly/
        │   ├── content-review-W09.md
        │   ├── source-quality-W09.md
        │   └── pipeline-efficiency-W09.md
        └── feedback/
            ├── to-editor.md
            └── to-quill.md
```

### 8.2 openclaw.json 里的六个 Agent

```json
{
  "agents": {
    "list": [
      {
        "id": "radar",
        "name": "Radar 信息雷达",
        "workspace": "~/.openclaw/workspace-radar",
        "model": "sonnet",
        "sandbox": { "mode": "all", "scope": "agent" },
        "tools": {
          "allow": ["read", "exec", "write"],
          "deny": ["email_send", "file_delete"]
        },
        "maxConcurrent": 4,
        "notes": "只采集不分析。写入仅限 shared-output/radar/"
      },
      {
        "id": "cortex",
        "name": "Cortex 中枢大脑",
        "workspace": "~/.openclaw/workspace-cortex",
        "model": "sonnet",
        "sandbox": { "mode": "all", "scope": "agent" },
        "tools": {
          "allow": ["read", "write"],
          "deny": ["exec", "shell", "email_send"]
        },
        "maxConcurrent": 2,
        "notes": "读取 radar 输出，写入 cortex 输出。无执行权限。"
      },
      {
        "id": "editor",
        "name": "Editor 选题官",
        "workspace": "~/.openclaw/workspace-editor",
        "model": "sonnet",
        "sandbox": { "mode": "all", "scope": "agent" },
        "tools": {
          "allow": ["read", "write"],
          "deny": ["exec", "shell"]
        },
        "maxConcurrent": 2
      },
      {
        "id": "quill",
        "name": "Quill 写手",
        "workspace": "~/.openclaw/workspace-quill",
        "model": "opus",
        "sandbox": { "mode": "all", "scope": "agent" },
        "tools": {
          "allow": ["read", "write", "exec"],
          "deny": ["email_send", "file_delete"]
        },
        "maxConcurrent": 2
      },
      {
        "id": "pixel",
        "name": "Pixel 设计师",
        "workspace": "~/.openclaw/workspace-pixel",
        "model": "sonnet",
        "sandbox": { "mode": "all", "scope": "agent" },
        "tools": {
          "allow": ["read", "write", "exec"],
          "deny": ["shell", "file_delete"]
        },
        "maxConcurrent": 2
      },
      {
        "id": "metric",
        "name": "Metric 数据分析师",
        "workspace": "~/.openclaw/workspace-metric",
        "model": "sonnet",
        "sandbox": { "mode": "all", "scope": "agent" },
        "tools": {
          "allow": ["read", "write"],
          "deny": ["exec", "shell", "edit", "file_delete"]
        },
        "maxConcurrent": 2,
        "notes": "write 仅限 shared-output/metric/ 和 feedback/"
      }
    ]
  }
}
```

## 九、从 X-01 搬过来：动手改这几处

5 个 Agent 的旧架构你已经跑通了？升级到本文这套 6 Agent 联动，按下面的顺序走就行。

### 9.1 迁移清单

```markdown
# X-01 → X-02 迁移清单

## 第一步：创建新 Agent（约 30 分钟）

- [ ] 创建 workspace-radar/ 目录
- [ ] 编写 Radar SOUL.md（可复制本文模板）
- [ ] 整理信息源总清单 sources.md（合并晨报+Scout+情报站的信源）
- [ ] 安装 Radar 所需 Skills
- [ ] 创建 workspace-cortex/ 目录
- [ ] 编写 Cortex SOUL.md（可复制本文模板）

## 第二步：停用旧 Agent（约 10 分钟）

- [ ] 停用原 Morning Agent 的 Cron 任务
- [ ] 停用原 Intel Agent 的 Cron 任务
- [ ] 停用原 Scout 的 Cron 任务
- [ ] 备份旧 Agent 的 memory/ 目录（以防万一）

## 第三步：更新现有 Agent（约 20 分钟）

- [ ] 更新 Editor SOUL.md（新增第 6 维评分 + 新输入源）
- [ ] 更新 Editor Cron 时间（7:00 → 7:30）
- [ ] 更新 Metric SOUL.md（新增三项职责）
- [ ] Quill 和 Pixel 的 SOUL.md 无需修改

## 第四步：更新配置（约 10 分钟）

- [ ] 更新 openclaw.json（添加 radar 和 cortex，移除 scout）
- [ ] 创建新的 Cron 任务（Radar 5:30 / Cortex 6:15）
- [ ] 确认 shared-output 目录结构正确
- [ ] 确认各 Agent 的读写权限正确

## 第五步：测试（约 60 分钟）

- [ ] 手动触发 Radar，确认 JSON 输出正常
- [ ] 手动触发 Cortex，确认三管道输出正常
- [ ] 确认晨报格式符合预期
- [ ] 确认 Editor 能读到 topic-feed
- [ ] 确认 Metric 能读到全链路数据
- [ ] 全链路跑一遍，确认时间衔接无冲突

## 第六步：观察（持续 1 周）

- [ ] 每天检查各 Agent 的运行日志
- [ ] 确认无信息遗漏（与旧系统输出对比）
- [ ] 确认成本下降（对比前后 API 账单）
- [ ] 收集你自己的使用体验，微调 Prompt
```

### 9.2 也可以并行一周，慢慢换

怕一刀切出问题？让新旧两套先同跑七天：

```text
第 1-3 天: 新旧系统并行运行

  旧系统: Morning + Scout + Editor + Quill + Pixel + Metric
  新系统: Radar + Cortex（只运行不推送）
  对比两套系统的输出差异

第 4-5 天: 切换前端

  新系统: Radar + Cortex 开始推送
  旧系统: Morning + Scout 停止推送，但后台继续运行
  你只看新系统的推送，但可以随时查看旧系统的输出做对比

第 6-7 天: 完全切换

  旧系统: 停止运行
  新系统: 全面接管
```

## 十、账单说话：省下来的有多少

### 10.1 一天的花费

| 角色 | 改造前 | 改造后 | 差额 |
| --- | --- | --- | --- |
| Morning Agent | $0.5-1.0 | ❌ 撤掉 | -$0.5-1.0 |
| Intel Agent | $0.5-1.5 | ❌ 撤掉 | -$0.5-1.5 |
| Scout | $0.5-1.5 | ❌ 撤掉 | -$0.5-1.5 |
| 🆕 Radar | — | $0.5-1.0 | +$0.5-1.0 |
| 🆕 Cortex | — | $0.3-0.8 | +$0.3-0.8 |
| Editor | $0.2-0.5 | $0.2-0.5 | 持平 |
| Quill | $3-8 | $3-8 | 持平 |
| Pixel | $0.5-1.0 | $0.5-1.0 | 持平 |
| Metric | $0.2-0.4 | $0.3-0.6 | +$0.1-0.2 |
| VPS | $0.3-0.5 | $0.3-0.5 | 持平 |
| 日均合计 | $5.7-14.4 | $5.1-12.4 | 每天省 $0.6-2.0 |

### 10.2 拉到月和年

| 口径 | 改造前 | 改造后 |
| --- | --- | --- |
| 月度成本 | $170-430 | $150-370 |
| 每月省下 | — | $18-60 |
| 每年省下 | — | $220-720 |

不过省钱并非最大收获。真正值钱的是注意力：决策时间从每天 40-60 分钟压到 25 分钟，一年攒出 90-150 小时。

这段时间正好用来干 Agent 干不了的事——想清楚品牌往哪走、去认识行业里的人、把一门新手艺学扎实。

## 十一、稳定跑满 30 天后的进阶操作

### 11.1 玩法一：晨报按场景分叉

跑顺之后，可以让 Cortex 针对不同场景吐不同版本的晨报：

```markdown
# Cortex 管道 A 扩展

## A1: 工作日晨报（周一至周五）

重点: 日程 + 邮件 + 行业热点 + 待办
语气: 高效、紧凑

## A2: 周末晨报（周六周日）

重点: 天气 + 轻松热点 + 本周回顾 + 下周预览
语气: 轻松、启发

## A3: 出差晨报（你标记出差时自动切换）

重点: 目的地天气 + 航班/高铁 + 当地新闻 + 会议准备
语气: 实用、简洁

## A4: 家人版晨报（推送给家人的简化版）
```