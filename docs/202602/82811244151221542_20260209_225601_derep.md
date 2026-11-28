# OpenClaw 2.6 排障与降本实录



大家好，我是XXX。

我的 AI 助手在后台反复重启了 4671 次，而我此前几乎没有察觉。

直到有一天，我发现定时任务连续三天没有执行：早晨的选题推送不见了，晚上的 X 运营候选没有生成，认证监控也悄无声息。最初我以为只是普通故障，随手翻了日志，结果挖出了一个相当隐蔽的问题。

这篇内容会完整复盘排查过程，并顺便对 OpenClaw 2.6 做一轮系统优化。最终效果是：token 成本下降约 30% 到 50%，记忆丢失问题也基本消失。

下面这些配置都可以直接复制使用。

![](img/96d72474f5a8fd76db4900cfed891cd8.png)

—— ✦ ——

**01 事故现场：4671 次无效重启**

我使用的是 OpenClaw 2.6，一个支持 7×24 小时运行的 AI 助手框架。它负责选题管理、Twitter 运营、日程提醒等工作，基本相当于一个“数字员工”。

某天我执行了一条命令查看服务状态：

```bash
journalctl --user -u openclaw-gateway --since "3 days ago" | grep "start" | wc -l
```

结果返回：

**4671。**

![](img/077408532b5a19677b75bcdf3292ef12.png)

三天内重启 4671 次，平均大约每 5 秒崩溃一次，然后再次启动，再崩溃，再启动，陷入循环。

更麻烦的是，我完全没有感知。因为用户级服务看上去一直在正常运行，消息也能正常响应。真正受影响的是 cron 调度器，定时任务被连续漏掉了三到四天。

**根因：两个同名服务互相冲突**

排查后发现问题原因非常简单：

• **用户级服务**（`~/.config/systemd/user/openclaw-gateway.service`）：正常运行，并占用 18789 端口。

• **系统级服务**（`/etc/systemd/system/openclaw-gateway.service`）：每隔 5 秒尝试启动，发现端口已被占用后立刻退出，随后又被 systemd 拉起。

两个同名服务同时存在，一个正常占用端口，另一个不断尝试启动并失败。结果是约 36 小时的 CPU 资源被无意义消耗，cron 调度状态也被反复打乱，`nextRunAtMs` 甚至被推到了一个不存在的时间点。

出现原因大概率是某次执行 `openclaw gateway install` 时，用户级和系统级各生成了一份服务文件。

**经验：升级或重装 OpenClaw 后，可以执行 `systemctl list-units | grep openclaw` 检查是否存在重复服务。**

—— ✦ ——

**02 三步完成修复**

修复过程并不复杂，主要就三步：

```bash
# 1. 停止并禁用多余的系统级服务
sudo systemctl stop openclaw-gateway.service
sudo systemctl disable openclaw-gateway.service

# 2. 删除系统级服务文件（建议先备份）
sudo rm /etc/systemd/system/openclaw-gateway.service

# 3. 重新加载 systemd 配置
sudo systemctl daemon-reload
```

保留用户级服务正常运行即可。

—— ✦ ——

**03 系统优化：9 项配置调整**

修完故障后，我决定顺便对照 OpenClaw 2.6 的最新文档，把配置整体梳理一遍。

最终调整了 9 项，带来的变化是：token 成本下降 30% 到 50%，记忆丢失风险显著降低，整体使用体验也更稳定。

以下内容逐条说明，均可直接参考。

![](img/eedc8676d33825917235fa2b55ffe8c3.png)

**① contextPruning：自动裁剪旧内容，降低 token 消耗**

```json
"contextPruning": {
  "mode": "cache-ttl",
  "ttl": "5m"
}
```

**调整前**：每次对话都会携带全部历史 tool 输出，随着对话变长，token 消耗持续增加。

**调整后**：超过 5 分钟的 tool 输出会自动裁剪，上下文保持更精简。

这一项预计能减少 **20% 到 30% 的 token 消耗**。

需要注意的是，它只影响发送给 LLM 的上下文，不会删除磁盘上的 session 历史，`.jsonl` 文件仍然完整保留。

**② compaction safeguard：降低记忆丢失风险**

```json
"compaction": {
  "mode": "safeguard",
  "memoryFlush": true
}
```

OpenClaw 在对话过长时会自动压缩上下文，也就是 compaction。但默认模式下，压缩过程可能误伤重要记忆。

`safeguard` 模式会在压缩前先执行一次“记忆刷盘”，把关键信息写入 `MEMORY.md`，尽量避免内容丢失。

**没有记忆能力的 AI 助手，很容易变成高级复读机。因此这项建议开启。**

**③ subagents 模型降级：降低后台任务成本**

```json
"subagents": {
  "model": "minimax/MiniMax-M2.1",
  "archiveAfterMinutes": 30
}
```

**调整前**：子任务，例如 cron 定时任务、后台处理任务，默认继承主模型 Claude Opus 4.6，成本较高。

**调整后**：子任务改用 MiniMax-M2.1，费用大约只有 Opus 的三分之一。

很多 cron 任务并不需要最强模型，比如发送早报、执行监控，能满足需求即可。**算力应该用在更关键的地方。**

同时，`archiveAfterMinutes` 从 60 调整为 30，子 session 回收更快，有助于降低内存占用。

**④ heartbeat 降频 + activeHours**

```json
"heartbeat": {
  "intervalMinutes": 120,
  "activeHours": "08:00-24:00"
}
```

**调整前**：每 30 分钟心跳一次，全天 24 小时运行，每天共 48 次。

**调整后**：每 2 小时一次，并且只在 08:00 到 24:00 之间执行，每天共 8 次。

人在休息时，并不需要系统每隔半小时确认一次状态。

**⑤ identity：让 AI 拥有明确身份**

```json
"identity": {
  "agents": {
    "main": {
      "name": "小墨",
      "emoji": "🐈⬛"
    }
  }
}
```

配置后，AI 在群聊中可以识别“@小墨”，自动 ack reaction 也会带上身份标识。这个改动不大，但实际体验会好很多。

**⑥ inbound debounce：合并连续消息**

```json
"inbound": {
  "debounceMs": 3000
}
```

如果你在 Telegram 中连续发送 3 条消息，OpenClaw 不会分别处理 3 次，而是等待 3 秒后合并处理。这样既能节省 token，也能减少重复回复带来的等待。

**⑦ session reset：空闲后自然过期**

```json
"session": {
  "resetMode": "idle",
  "idleMinutes": 240
}
```

连续 4 小时没有对话后，session 会自动重置。相比固定时间重置，这种方式更自然，即使深夜聊到凌晨 2 点，也不会被强制中断。

**⑧ userTimezone：修正时区**

```json
"userTimezone": "Asia/Shanghai"
```

这一项很容易被忽略。如果时区不正确，AI 对“今天”“明天”的理解会混乱，cron 任务的触发时间也可能发生偏移。**这类基础配置，最好一开始就设置好。**

**⑨ cron 链接修复**

升级到 2.6 后，一些旧配置没有同步更新：

• 文档索引 URL 仍指向旧域名 `docs.clawd.bot`，需要改为 `docs.openclaw.ai`。

• 认证监控命令仍使用旧的 `clawdbot`，需要改为 `openclaw`。

**框架版本升级后，务必检查 cron 任务中的硬编码路径和命令。** 这类问题通常不会报错，只会静默失效。

—— ✦ ——

**04 进阶方案：用 QMD 替代默认记忆搜索**

完成基础优化后，我又研究了一个社区中讨论较多的省 token 方案：QMD。

QMD 是一个本地优先的搜索工具，结合 BM25、向量检索和重排序机制来查找 Markdown 文件。OpenClaw 2.6 原生支持将其作为记忆后端。

**为什么要替换？**

默认记忆搜索依赖远程 embedding API，例如 OpenAI、Gemini 或 Voyage。每次搜索都会调用一次 API。而 QMD 在本地运行，**没有 API 费用，没有网络延迟，数据也不需要离开本机**。

社区中有用户反馈，启用 QMD 后 token 消耗可减少 **60% 到 97%**。原因是它只把最相关的 2 到 3 句话放入上下文，而不是整段塞入记忆内容。

**配置方式：**

```bash
# 1. 安装 QMD
bun install -g https://github.com/tobi/qmd

# 2. 确认 qmd 命令可用
qmd --version
```

然后在 OpenClaw 配置中加入：

```json
"memory": {
  "backend": "qmd"
}
```

重启 Gateway 后生效。Markdown 文件仍然是唯一的数据来源，QMD 只负责检索。

**注意事项：**

• QMD 目前仍属于实验性功能，建议先在子 agent 中测试。

• 需要单独安装 QMD CLI。

• 如果记忆文件数量较少，例如少于 50 个，默认的 SQLite 向量搜索也足够使用。

—— ✦ ——

**05 OpenClaw 2.6 还有哪些值得关注的变化？**

顺便整理一下 2.6 版本的重要更新，方便判断是否值得升级：

• **模型支持**：原生支持 Anthropic Opus 4.6 和 OpenAI Codex gpt-5.3-codex。

• **xAI（Grok）接入**：现在可以将 Grok 作为 provider 使用。

• **Web UI token 仪表盘**：可以直接查看 token 消耗趋势。

• **Voyage AI 原生支持**：记忆向量搜索新增一种 embedding 选择。

• **Cron 调度修复**：修复了多个定时任务漏跑、提醒无法送达的问题。这一点我感受很深。

• **安全增强**：增加 skill/plugin 代码安全扫描，`config.get` 响应会自动脱敏。

• **Compaction 重试**：上下文溢出时支持多次压缩重试，不会直接崩溃。

**如果你仍在使用 2.5 或更早版本，建议尽快升级。** 尤其是 cron 调度修复，2.5 版本在部分场景下可能出现定时任务静默停跑。

—— ✦ ——

**最终效果**

| 项目 | 调整前 | 调整后 |
| --- | --- | --- |
| Token 成本 | 基准 | 下降 30% 到 50% |
| 记忆丢失风险 | 存在 | 基本消除 |
| 子任务成本 | 全量使用 Opus | 降低 60% 以上 |
| 无效心跳 | 48 次/天 | 8 次/天 |
| Cron 任务 | 漏跑 3 到 4 天 | 全部恢复 |
| 记忆搜索 | 远程 API | 本地 QMD（可选） |

—— ✦ ——

**写在最后**

AI 助手并不是安装完成后就能长期稳定运行。

它需要定期检查和维护，就像设备需要保养一样。如果长期不处理，小问题可能积累成大故障。

这次排查发现了一个反复重启 4671 次的隐藏故障，同时也带来了 30% 到 50% 的成本优化。**整个过程耗时不到 2 小时。**

如果你也在使用 OpenClaw，建议现在执行：

```bash
systemctl list-units | grep openclaw
```

确认是否存在“幽灵服务”在悄悄占用资源。

**工具会不断升级，但不会自动变得更好。真正决定效果的，是持续优化它的人。**