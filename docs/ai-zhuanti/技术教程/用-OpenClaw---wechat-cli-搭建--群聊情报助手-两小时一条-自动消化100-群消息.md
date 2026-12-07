# 用 OpenClaw + wechat-cli 搭建🛰️群聊情报助手：两小时一条，自动消化100+群消息







加了几十上百个行业🛰️群，每天消息如雪片般飞来。不看又怕漏掉关键信息，要是逐条翻阅，根本没那个精力。我花了一个上午，把 OpenClaw 和 wechat-cli 拼成了一套自动情报系统：每两小时自动总结活跃群里的新消息，直接推到飞书私聊。

---

## 效果预览

大约每两小时，飞书私信里会收到一条群聊情报简报：

![image.png](img/3a4eef58bc185a19a8fca3a75768b055.png)

一分钟内读完，所有群动态一目了然。

---

## 两大核心工具

### wechat-cli：命令行🛰️数据查询工具

[wechat-cli](https://github.com/lqzhgood/wechat-cli) 是基于 Python 的命令行工具，通过读取🛰️本地数据库查消息，无需 Hook 🛰️进程。常用命令如下：

| 命令 | 作用 |
| --- | --- |
| `sessions` | 最近会话列表（群名称、未读数、最后一条消息） |
| `history "群名" --limit 20` | 拉取指定群的最近消息 |
| `new-messages` | 增量获取自上次检查以来的新消息 |
| `stats "群名"` | 群聊统计（消息量、活跃时段、Top 发言者） |
| `search "关键词"` | 搜索消息内容 |

**核心机制**：`new-messages` 会维护一个状态文件（`~/.wechat-cli/last_check.json`），记录上次检查时间，以后只返回增量。这样定时巡检非常高效。

### OpenClaw：AI Agent 运行平台

OpenClaw 是我的 AI Agent 运行平台。支持多 Agent 管理、Cron 定时任务、多通道（飞书/Telegram/🛰️）消息收发。关键能力：

* **Agent 定义**：每个 Agent 拥有独立的 SOUL.md（人设）和 AGENTS.md（工作流程）
* **Cron 定时**：支持 cron 表达式，可将任务分发到特定 Agent session
* **Announce 推送**：任务结果自动推送到指定通道

---

## 架构设计

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

**为什么不用静态群名单？** `sessions` 返回的群按最近活跃时间排序，天然覆盖“最近有人在聊的群”。沉默群自动下沉，新群自动加入，基本不用手动维护。

**为什么逐群拉取 history 而不是直接用 `new-messages`？** `new-messages` 返回的是过去所有时段的增量消息（其中包含凌晨的👸号推送），还需要手动过滤。而 `history --limit 20` 直接返回最新 20 条，天然是最近两小时内的群聊内容，更适合制作“情报简报”。

---

## 实操步骤

### 1. 安装 wechat-cli

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

⚠️ 需要🛰️ PC 端保持登录状态。

### 2. 创建 Agent 文件

在 OpenClaw 的 agents 目录下创建 Agent：

**SOUL.md** —— 设定 Agent 人设和输出规范：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

**AGENTS.md** —— 工作流程：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

⚠️ 两处容易踩坑：

* wechat-cli 所有命令前必须加 `$env:PYTHONIOENCODING='utf-8'`，否则群名含 emoji 时会出现 GBK 编码报错
* **不要把 `sessions` 里的 `unread` 计数当总结依据**——那是累计未读数，不是过去两小时的消息量

### 3. 配置 OpenClaw

在 `openclaw.json` 中添加 Agent 定义：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

注册飞书通道（用于推送结果）：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

添加绑定（Agent ↔ 飞书通道）：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

⚠️ 注意：Agent 绑定**不要加 `"type": "route"`**——那是给 fallback 路由用的。直接用 agentId 绑定即可，和主 Agent 的绑定方式保持一致。

### 4. 创建 Cron 任务

⚠️ **Cron 任务必须在“🛰️群聊助手”的飞书窗口中创建**——让 Agent 自己建自己的 cron，这样推送才会从它自己的飞书通道发出。如果在主 Agent 窗口创建，推送会走主 Agent 的通道。

直接把这段提示词发给🛰️群聊助手：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

Agent 会逐次调用 `cron add` 创建 9 个任务。`sessionTarget: "isolated"` 让每次执行在独立 session 中运行，避免干扰主会话。

**为何要从 Agent 自己的窗口创建？** Cron 任务归属于创建它的 session 所在的 Agent。如果在 Commander 窗口创建，推送会走 Commander 的飞书 bot 发出，而不是🛰️群聊助手的通道。让 Agent 自己建 cron，才能保证推送从正确的飞书 bot 发出。

### 5. 测试与调优

**坑 1：unread 与实际消息量的区别**

Agent 第一次直接把 `sessions` 返回的 `unread` 数当作消息量，结果显示 626 条未读，看起来很吓人，但实际上那只是累计未读数，毫无参考价值。

**修复**：改为逐群用 `history --limit 20` 拉取实际消息内容。效果立竿见影：

| 对比维度 | 修复前 | 修复后 |
| --- | --- | --- |
| 数据来源 | sessions 未读数 | history 实际消息 |
| 接单群总结 | "668条未读" 毫无信息 | 具体需求：MMG建模、MPC控制 |
| 有效群数 | 11个（大量无效） | 7个（全部有实质内容） |
| 耗时 | 1m49s | 1m15s |

**坑 2：Agent 绑定加了 `type: "route"` 导致飞书通道不通**

绑定时加了 `"type": "route"`，导致接收和推送都失败。去掉 `type` 后恢复正常——Agent 绑定和 fallback 路由是两回事。

**坑 3：Cron 推送走错了通道**

从 Commander 窗口创建的 cron，推送结果会从 Commander 的飞书 bot 发出，而不是🛰️群聊助手。解决方法：**在🛰️群聊助手自己的飞书窗口创建 cron**，让任务归属于正确的 agent。

---

## 模型与费用参考

### 推荐：MiMo V2.5（当前使用）

我使用的是小米 MiMo 开放平台的 MiMo V2.5 模型，综合能力强，很适合做信息总结。

**定价**（每百万 tokens）：

| 上下文长度 | 输入（命中缓存） | 输入（未命中） | 输出 |
| --- | --- | --- | --- |
| ≤ 256K | ¥0.56 | ¥2.80 | ¥14.00 |
| 256K - 1M | ¥1.12 | ¥5.60 | ¥28.00 |

好消息是目前可以**白嫖**——用推荐码注册即送 ¥10 体验金（40 天有效）。按每次运行约 50K tokens 计算，体验金够跑几百次。

**注册方式**：

> 通过邀请码注册 MiMo 开放平台，即得 ¥10 API 体验金。邀请码：**2HF2AV**
> 
> 注册链接：[https://platform.xiaomimimo.com?ref=2HF2AV](https://platform.xiaomimimo.com?ref=2HF2AV)
> 
> （注册后点控制台左下方入口填入邀请码，体验金 40 天有效）

OpenClaw 配置：在 `openclaw.json` 的 `models.providers` 中添加：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

详细配置文档：[https://platform.xiaomimimo.com/docs/zh-CN/integration/openclaw](https://platform.xiaomimimo.com/docs/zh-CN/integration/openclaw)

### 长期备选：DeepSeek V4 Flash

体验金用完后，建议切换到 DeepSeek V4 Flash，性价比极高：

| | 输入（命中缓存） | 输入（未命中） | 输出 |
| --- | --- | --- | --- |
| 每百万 tokens | ¥0.02 | ¥1.00 | ¥2.00 |

每天 9 次 × 50K tokens ≈ 450K tokens，按 20% 缓存命中率估算，日均成本不到 ¥1。

### 运行成本一览

| 项目 | 成本 |
| --- | --- |
| wechat-cli | 免费开源 |
| OpenClaw | 免费开源 |
| MiMo V2.5 | 体验金内免费 / 后续 ¥0.5-1/天 |
| DeepSeek V4 Flash | ¥0.5-1/天 |
| 每次运行 token | ~50K（输入45K + 输出5K） |

---

## 小结与进阶方向

**核心收获**：这个方案的核心价值不在于技术本身，而在于它把“被动刷群”变成了“主动情报推送”。以前你可能打开🛰️刷 10 分钟群聊、翻 5 个群才能拼凑出今天的动态，现在 30 秒读完一条简报就够了。

**还可以进一步拓展**：

1. **关键词监控**：在 AGENTS.md 中配置“如果出现 X 关键词则标红”，自动告警重要信息
2. **跨群趋势**：多群同时出现某个话题时自动标注“今日关注”
3. **自动入库**：把简报输出到飞书多维表格或 Notion，积累成可搜索的群聊情报库
4. **Webhook 联动**：关键信息触发 n8n 工作流，自动通知相关人
5. **多模型切换**：日常用免费模型省钱，高价值群用更强模型做深度分析