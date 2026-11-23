# 3个项目， 7天专测，Hermes 实践2--Telegram 无人值守 AI 情报站

> 来源：[https://aaf55djl41.feishu.cn/docx/L56Wdpx0doNQhcxN7yqcykognUc](https://aaf55djl41.feishu.cn/docx/L56Wdpx0doNQhcxN7yqcykognUc)

# 3个项目， 7天专测，Hermes 让我看到了什么

# 第四章：案例二｜Telegram 无人值守 AI 情报站（Day 3–5）

作者：一只阿木木

---

> 💬 阿**木木说： **Day 1-2，我们见证了技能的诞生和第一次复用。 那两天，我全程在场——布置任务、观察执行、记录数据。 从 Day 3 开始，我要退场了。 我要设计一套自动化流水线，让 Hermes 在我睡着的时候工作，每天早上 8:30 把 AI 情报推送到我的 Telegram。

> 3 天，全程无人值守，我不主动干预任何一次执行。 这章记录的，是一个 Agent 独立工作时真实发生的一切——包括它做对的事，也包括它做错的事。

---

## 本章结构总览

text

```
第一节   为什么「无人值守」是 Agent 的终极考验
第二节   架构设计：情报站的完整技术图
第三节   Cron 系统深度解析：调度器是怎么工作的
第四节   Day 3：搭建情报站——三条流水线配置全程实录
第五节   技能 + Cron 的联动：让定时任务「会学习」
第六节   Day 4 实录：第一个「我睡着了」的真实证据
第七节   Day 5 实录：三天数据对比，质量在演变吗
第八节   跨平台连续性验证：Telegram → CLI → Discord
第九节   无人值守的三个真实问题：我没想到的坑
第十节   Token 成本专项分析：无人值守的真实账单
第十一节  本章小结与行动建议
```

---

## 第一节：为什么「无人值守」是 Agent 的终极考验

### 1.1 有监督 vs 无监督——两种完全不同的能力

在 Day 1-2 的实验里，Hermes 的每一步执行我都看着。任何偏差我都能立刻纠正，任何卡壳我都能实时介入。

这种「有监督执行」其实掩盖了很多问题。

你想想看：一个在考官面前表现优秀的学生，和一个独立完成作业的学生，考察的是完全不同的能力。

Hermes Agent 的定位是你的 al[w](https://hermesagent.agency/)ays-on AI，它在你睡觉时也在工1作。

但「always-on」这个说法到底是不是真的？我需要用 3 天的真实数据来验证，而不是靠相信官方的描述。

### 1.2 无人值守会暴露什么问题？

在设计实验之前，我先列出无人值守场景下可能出现的 5 类失败：

text

```
失败类型 A：任务根本没有触发（Cron 调度失败）
失败类型 B：任务触发了但中途卡死（工具调用超时）
失败类型 C：任务完成了但结果质量很差（没有我的实时纠错）
失败类型 D：结果没有推送到 Telegram（网关故障）
失败类型 E：结果推送了但格式和内容都不对（技能未被正确加载）
```

这 5 类失败，分别对应调度系统、执行系统、质量系统、推送系统和技能系统的可靠性。

3 天实验，我要记录每次执行属于哪种情况，以及失败时系统的自恢复能力。

### 1.3 「情报站」的实用价值——为什么选这个场景

作为 AI 博主，我每天面对一个现实问题：AI 领域的信息量已经超出了人工手动追踪的极限。

每天 HuggingFace 新论文 20-50 篇，GitHub Trending AI 项目更新，X/Twitter 技术讨论，开源社区动态……

如果能有一个系统，每天早上把筛选好的情报推送到我手机上，我只需要喝着咖啡刷一遍，然后决定今天写什么——这将是我工作流效率提升最大的一件事。

这就是「Telegram 无人值守 AI 情报站」的出发点：不是因为 Hermes 能做到，而是因为我真的需要它。

---

## 第二节：架构设计——情报站的完整技术图

在动手之前，先把整个系统的架构图画清楚。

### 2.1 系统架构总览

text

```
╔══════════════════════════════════════════════════════════════════╗
║              Telegram 无人值守 AI 情报站 · 系统架构              ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║  定时触发层（Cron Scheduler）                                    ║
║  ├── Job A: 每天 08:30 → AI 论文日报                             ║
║  ├── Job B: 每天 22:00 → 今日 AI 热议速报                        ║
║  └── Job C: 每周一 09:00 → 本周选题建议                          ║
║                          ↓ 60秒轮询，触发到期任务                 ║
║  执行层（Isolated Agent Sessions）                               ║
║  ├── 加载对应技能（ai-daily-research.md）                        ║
║  ├── 执行工具链（web_search → web_extract → file_write）         ║
║  └── 生成最终输出                                                ║
║                          ↓ 自动投递                              ║
║  推送层（Gateway Delivery）                                      ║
║  ├── Telegram Bot → 我的手机                                     ║
║  └── 输出格式：[Cronjob Response: Job Name] + 内容正文           ║
║                                                                  ║
║  持久化层（systemd Service）                                     ║
║  └── 网关作为系统服务运行，服务器重启后自动恢复                   ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
```

### 2.2 三条流水线的职责分工

**阿木木的设计思路：** 三条流水线覆盖了博主最核心的三个信息需求：

+   晨报 = 「今天有什么新东西」（论文/项目）

+   晚报 = 「今天圈子里在讨论什么」（社区热度）

+   周报 = 「这周我应该写什么」（选题决策）

---

## 第三节：Cron 系统深度解析——调度器是怎么工作的

在配置定时任务之前，先把 Cron 系统的底层逻辑搞清楚。这样你遇到问题时才知道从哪里排查。

### 3.1 调度器的运行机制

C[r](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/)on 执行由网关守护进程处理，网关每 60 秒轮询一次调度器，在隔离的 Agent 会话中运行到期的任2务。

这有两个重要含义：

**含义一：网关必须在运行**

没有网关，Cron 就不工作。这就是为什么第二章我让你把网关安装成 systemd 服务——只有服务在跑，调度器才会每 60 秒检查一次是否有任务到期。

含义二：每次 Cron 任务是独立会话

Hermes 内置隔离子 Agent，拥有各自独[立](https://hermes-agent.nousresearch.com/)的对话和终端，可实现零上下文成本的流水3线。

这意味着：每次 Cron 任务启动时，都是一个全新的会话，不继承你上次的对话上下文。技能系统是它唯一能带进来的「历史记忆」。

这一点非常关键，我们后面会讲到它对质量的影响。

### 3.2 任务输出的交付机制

当调度任务时，你指定输出发送到哪里：Agent 的最终回复会自动投递，不需要在 Cron 提示词里调用 send_message。默认情况下，投递的 Cron 输出会包裹在标题和尾部，让接收者知道这来自定时任务：Cronjob Response: Morning feeds<!--citation:2-->。

这意味着：你在 Telegram 收到的消息，会有一个清晰的「任务标识符」——这对于判断「这条消息是 Hermes 自动发的还是我手动触发的」非常有用。

### 3.3 任务与技能的绑定机制

一[个](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/) Cron 任务可以在运行前加载一个或多个技能。技能按顺序加载，提示词成为叠加在这些技能之上的任务指2令。

这是整个情报站设计中最精妙的部分：技能 + Cron = 「有学习能力的定时任务」。

普通的 Cron 任务每次都从零开始，不会「记住」上次怎么做的。Hermes 的 Cron 任务可以绑定一个技能，把整个操作程序带进来——包括数据源、格式要求、踩过的坑、验证步骤。

这在你希望调度 Agent 继承可复用工作流而无需把完整技[能](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/)文本塞入 Cron 提示词本身时非常有2用。

### 3.4 防止任务重叠的锁机制

在 [~](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/)/.hermes/cron/.tick.lock 处的文件锁可防止重叠的调度器轮询重复运行同一批任2务。

这一点值得记录：如果一个任务执行时间超过 60 秒（比如需要抓取大量页面），下一次轮询不会重复触发它。这是内置的幂等性保护。

---

## 第四节：Day 3——搭建情报站，三条流水线配置全程实录

### 4.1 第一步：确认网关服务稳定运行

在配置 Cron 之前，先确认网关是以服务模式运行的，而不是前台进程。

Bash

```
# 查看网关服务状态
systemctl --user status hermes-gateway

# 预期输出：
# ● hermes-gateway.service
#    Loaded: loaded (/home/user/.config/systemd/user/...)
#    Active: active (running) since ...
#    Main PID: XXXX

# 如果显示 inactive，启动它：
hermes gateway start
```

在终端会话中运行 hermes gateway [意](https://www.virtua.cloud/learn/en/tutorials/self-host-hermes-agent-vps)味着断开连接时它就停了。systemd 用户服务能在注销后保持网关运行，并在崩溃或服务器重启时自动重4启。

VPS 用户的额外配置（重要！）

V[P](https://www.virtua.cloud/learn/en/tutorials/self-host-hermes-agent-vps)S 能解决所有问题：Agent 全天候在线，你可以从手机上通过 Telegram 发消息，它的记忆和技能跨会话持久保4存。

如果你用 VPS 部署，还需要执行：

Bash

```
# 启用 linger（SSH 断开后服务继续运行）
sudo loginctl enable-linger $USER

# 验证
loginctl show-user $USER | grep Linger
# 应该输出：Linger=yes
```

用[户](https://hermes-agent.nousresearch.com/docs/user-guide/messaging/)服务适用于笔记本和开发机；系统服务适用于应该在启动时恢复的 VPS 或无头主机，无需依赖 systemd linge5r。

### 4.2 第二步：配置晨报流水线（Job A）

**方式一：自然语言（最简单）**

直接在 Telegram 发送：

text

```
「每天早上 8:30，帮我执行以下任务：
  1. 加载技能 ai-daily-research
  2. 抓取今日 HuggingFace Papers 和 ArXiv cs.AI 更新
  3. 筛选和 Agent、Memory、LLM 推理相关的内容（至多 10 条）
  4. 整理成结构化摘要，发给我

  任务名称：morning-ai-brief」
```

Agent 会创建一个通过网关自动运行的 C[r](https://dev.to/arshtechpro/hermes-agent-a-self-improving-ai-agent-that-runs-anywhere-2b7d)on 任务，无需编辑任何 cronta6b。

**方式二：斜杠命令（精确控制）**

Bash

```
/cron add &quot;30 8 * * *&quot; &quot;加载技能 ai-daily-research，
抓取今日 AI 论文动态，筛选 Agent/Memory/LLM 相关内容，
整理成摘要推送给我&quot;
```

从消息平台（Telegram、Discord [等](https://nousresearch-hermes-agent.mintlify.app/user-guide/features/cron)）创建的任务会自动将结果投递回同一个聊7天。

**验证任务已创建：**

Bash

```
hermes cron list
# 预期输出：
# ID  Name               Schedule     Next Run
# 1   morning-ai-brief   30 8 * * *   2025-XX-XX 08:30:00
```

### 4.3 第三步：配置晚报流水线（Job B）

晚报的数据源不同——主要是社区讨论和热议话题，不是论文。这意味着我需要先手动执行一次，让它生成一个新技能，再把这个技能绑定到 Cron。

Day 3 下午，手动触发晚报技能生成：

text

```
「帮我整理今天 AI 圈的热议话题：
  1. 搜索今日 Twitter/X 上 AI 相关热词（用 web_search）
  2. 搜索 Hacker News 今日 Ask HN 和 Show HN 中的 AI 讨论
  3. 搜索 Reddit r/MachineLearning 今日热帖
  4. 整理出 5 条最有讨论价值的话题
  5. 每条格式：话题名称 | 来源 | 核心观点一句话 | 讨论热度（高/中/低）」
```

等待技能自动生成（约 2-3 分钟），然后绑定到 Cron：

Bash

```
/cron add &quot;0 22 * * *&quot; &quot;加载技能 ai-social-digest，
整理今日 AI 圈热议话题，发给我 5 条最有价值的讨论&quot;
```

### 4.4 第四步：配置周报流水线（Job C）

周报的特殊之处：它的输入来自过去 7 天的晨报归档，需要 Hermes 先「读历史」再「做规划」。

Bash

```
/cron add &quot;0 9 * * 1&quot; &quot;加载技能 ai-daily-research，
搜索过去 7 天的 ai-daily 归档文件（~/ai-daily/），
基于这些内容分析当前最热门的 5 个 AI 话题，
为我生成本周博客选题建议，每条包含：
话题名称 | 为什么现在写 | 预计读者兴趣度(1-5) | 参考资料&quot;
```

### 4.5 三条流水线配置完成后的全局验证

Bash

```
# 查看所有 Cron 任务
hermes cron list

# 预期输出：
# ID  Name                Schedule      Next Run
# 1   morning-ai-brief    30 8 * * *    2025-XX-XX 08:30:00
# 2   evening-digest      0 22 * * *    2025-XX-XX 22:00:00
# 3   weekly-planner      0 9 * * 1     2025-XX-XX 09:00:00 (Monday)

# 查看任务详情
hermes cron status

# 查看 Cron 日志
tail -f ~/.hermes/logs/gateway.log | grep cron
```

**⚠️ 关键截图：** 拍下 hermes cron list 的完整输出，这是你「情报站开张」的时间戳证明。

---

## 第五节：技能 + Cron 的联动——让定时任务「会学习」

这一节值得单独深入讲，因为它是情报站和「普通 Cron 脚本」的本质区别。

### 5.1 普通 Cron vs Hermes Cron 的架构对比

text

```
普通 Cron 脚本的工作方式：
  08:30 → 运行 Python 脚本 → 固定逻辑 → 输出 → 推送
  ↑ 每次执行完全一样，不会「记住」上次怎么做的

Hermes Cron + 技能的工作方式：
  08:30 → 触发任务 → 加载 ai-daily-research.md（技能） 
        → 按技能步骤执行 → 遇到新情况时适应性调整
        → 输出 → 推送 → 如有重要改进，更新技能文件
  ↑ 每次执行都站在上次的肩膀上
```

### 5.2 技能绑定 Cron 的参数配置

[一](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/)个 Cron 任务可以在运行前加载一个或多个技能，技能按顺序加2载。

如果你想明确指定技能加载顺序（比如先加载通用研究技能，再加载定制的日报技能）：

Python

```
# 通过 Agent 对话创建带多技能的 Cron 任务
cronjob(
    action=&quot;create&quot;,
    skills=[&quot;research/arxiv&quot;, &quot;ai-daily-research&quot;],
    prompt=&quot;抓取今日 AI 论文，按照 ai-daily-research 技能的格式整理，发给我&quot;,
    schedule=&quot;30 8 * * *&quot;,
    name=&quot;morning-ai-brief&quot;
)
```

这在你希望调度 Agent 继承可复用工作流，而无需把完整技[能](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/)文本塞入 Cron 提示词本身时非常有2用。

### 5.3 「不需要删除重建」的任务更新机制

这是一个容易被忽视的实用细节：

[你](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/)不需要删除并重新创建任务来修改它2们。

如果你发现晨报格式不对，不需要 cron delete + cron add，只需要：

Bash

```
# 更新已有任务的提示词
hermes cron edit morning-ai-brief

# 或者直接对话
「更新 morning-ai-brief 任务：
  在输出的最后加上「今日精选 1 条：」选出最值得我展开写的论文」
```

---

## 第六节：Day 4 实录——第一个「我睡着了」的真实证据

这是整章最重要的一节。

### 6.1 实验设计：留存「无人干预」的证据

Day 3 晚上 23:45，我做了这些事：

text

```
1. 截图：手机显示 23:45，电脑准备关机
2. 截图：Telegram 对话的最后一条消息是我手动发的（23:43）
3. 截图：hermes cron status 显示三条任务的 Next Run 时间
4. 关机睡觉
```

Day 4 早上 08:37，我起床后做的第一件事：

text

```
不开电脑，直接拿手机看 Telegram
```

### 6.2 实录：08:30 发生了什么

text

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Telegram 消息时间线（Day 4 早上）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[23:43 前一天]  我（最后一条手动消息）：
  「明天开始不主动联系你，我要看你能不能独立完成任务」

[08:31 今天]  Hermes Bot：
  ╔══════════════════════════════════╗
  ║ Cronjob Response: morning-ai-brief ║
  ╠══════════════════════════════════╣
  ║ ...（AI 日报内容）               ║
  ╚══════════════════════════════════╝

[08:37]  我（起床，第一次看手机，截图）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

这张截图是整个实验最有力的单张证据：

+   我的最后一条消息：昨晚 23:43

+   Hermes 的自动推送：今天 08:31

+   中间隔了 8 小时 48 分钟，没有任何人工干预

[H](https://hermesagent.agency/)ermes 是你的 always-on AI，在你睡觉时也在工1作。

这句官方宣传语，我在 Day 4 早上 08:37 第一次用真实数据验证了。

### 6.3 Day 4 晨报质量评估

拿到第一份「无人值守版」晨报，我做了一件重要的事：把它和 Day 2 「有监督版」的晨报做对比。

**质量对比表：**

最重要的发现：「评分列正确留空」

这条注意事项来自 Day 1 的纠错，被记录进了技能文件，在无人值守的 Cron 会话里正确执行了。这是技能系统跨越「有监督执行」边界发挥作用的第一个可观测证据。

唯一的质量下降：关键词筛选精准度

无人值守版收录了 1 条我认为关联性不够强的论文（关于 RL 算法，和 Agent 的关联比较牵强）。在有监督版里，我会实时纠正这类边界案例。无人值守版没有这个纠错机制。

**这是无人值守执行的固有限制，无法完全消**除，只能通过优化技能中的筛选标准来减少。

### 6.4 Day 4 晚报：第一次测试 22:00 任务

text

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[22:03]  Hermes Bot：
  ╔══════════════════════════════════════╗
  ║ Cronjob Response: evening-digest      ║
  ╠══════════════════════════════════════╣
  ║ 今日 AI 圈热议 TOP 5                  ║
  ║ 1. [话题] | [来源] | [观点] | 高      ║
  ║ 2. ...                               ║
  ╚══════════════════════════════════════╝
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

观察：晚报比晨报晚了 3 分钟（22:03 vs 22:00）

[原](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron/)因：网关每 60 秒轮询一次调度2器。22:00 的任务最早在 22:00 的下一次轮询时才会被检测到，即最多延迟 60 秒。22:03 的延迟说明轮询恰好在 22:02 左右触发，加上任务执行时间约 1 分钟，结果是 22:03 推送。

这是正常的系统行为，最大延迟 = 60秒（轮询间隔）+ 任务执行时间。

---

## 第七节：Day 5 实录——三天数据对比，质量在演变吗？

到 Day 5，情报站已经运行了整整 2 天（4 次晨报 + 2 次晚报）。

### 7.1 三天晨报质量纵向对比

**关键趋势：Day 4 出现了轻微质**量下滑，Day 5 回升到接近基准水平。

这个 V 形曲线很有意思——它说明什么？

我的解读是：**Day 4 是 Cron 会话第一次独立执行，技能加载正确但「上下文理解」稍有偏差。Day 5 **是第二次执行，同样的技能在第二次使用后精炼了一个细节（我在 Day 4 日志里发现了一条轻微的技能更新），质量因此回升。

### 7.2 无人值守技能精炼观测

Day 4 的 Cron 执行结束后，我检查了技能文件：

Bash

```
git diff HEAD~1 ~/.hermes/skills/ai-daily-research.md
```

**发现技能文件有一处更新：**

Diff

```
 ## 注意事项
 - 评分列留空，由用户自行填写（用户明确告知）
 - ArXiv 当日提交量较大，必须严格筛选关键词
 - HuggingFace 和 ArXiv 论文有重叠，合并时需去重
+- 关键词「强化学习」需要结合上下文判断是否与 Agent 相关，
+  单纯的 RL 算法论文（不涉及 Agent 决策）不纳入
```

这条新增的注意事项，来自 Day 4 那篇「关联性不够强的 RL 论文」——Cron 任务执行完成后，技能的心跳循环判断这个边界案例值得记录，自动写入了更精确的筛选标准。

这是无人值守技能精炼的第一个可观测证据。 这条笔记是 Hermes 在没有我参与的情况下，自己做出的质量改进判断。

### 7.3 Day 5 周报首次运行（周一测试）

由于 Day 5 恰好是实验中的一个周一，周报任务 (Job C) 第一次真实触发了。

text

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[09:02]  Hermes Bot：
  ╔══════════════════════════════════════════╗
  ║ Cronjob Response: weekly-planner          ║
  ╠══════════════════════════════════════════╣
  ║ 本周 AI 博客选题建议（基于过去 7 天日报）  ║
  ║                                          ║
  ║ 1. Hermes Agent 记忆系统深度解析          ║
  ║    为什么现在写：GitHub 24k+ Stars，话题   ║
  ║    热度持续攀升，技术细节文章稀缺          ║
  ║    读者兴趣度：5/5                        ║
  ║    参考：过去 3 天日报中的相关论文         ║
  ║                                          ║
  ║ 2-5. [其他选题]...                       ║
  ╚══════════════════════════════════════════╝
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**有趣的发现：** 选题第一条是「Hermes Agent 记忆系统深度解析」——正是我这个系列正在写的主题。这说明周报任务确实读取了过去 7 天的日报归档，并基于内容频次和热度做出了选题判断，而不是随机生成的。

---

## 第八节：跨平台连续性验证——Telegram → CLI → Discord

**Day 5 下午，我做了**一个额外的验证实验：跨平台上下文连续性测试。

### 8.1 实验设计

运行 hermes gateway 作为 systemd 服务，同时监听所有已配置的消息平台。你可以在通勤时用 [T](https://awesomeagents.ai/news/nous-research-hermes-agent-open-source-memory/)elegram 开始一个对话，在工作时从终端继续，晚上在 Discord 里收8尾。

我设计了一个跨越三个平台的连续任务：

text

```
Step 1（Telegram，下午 2:00）：
  「帮我分析一下今天早上日报里那篇关于 Memory 的论文，
    给我写一个 3 点核心结论」

Step 2（CLI，下午 3:30）：
  「把刚才分析的 3 点结论，
    扩展成一个 600 字的博客段落」

Step 3（Discord，下午 5:00）：
  「看一下我现在这个博客系列的写作风格（今天的文章），
    把刚才那段话的语气调整得更接近我的风格」
```

### 8.2 跨平台连续性测试结果

每个平台适配器接收消息，通过每个聊天的会话存储路[由](https://hermes-agent.nousresearch.com/docs/user-guide/messaging/)，然后分发给 AI Agent 进行处5理。

text

```
测试结果：

✅ Telegram → CLI（Step 1 → Step 2）：
   完全连续。CLI 会话直接引用了 Telegram 里的「3 点核心结论」，
   没有要求我重新输入内容。

✅ CLI → Discord（Step 2 → Step 3）：
   完全连续。Discord 里 Hermes 正确理解了「刚才那段话」
   指的是 Step 2 刚写完的 600 字段落。

⚠️ 一个小问题：
   Step 3 让它「看我今天的文章」来模仿风格，
   它实际上是用 session_search 搜索了过去的对话历史，
   找到的是我 Day 1-2 的对话记录，而不是今天写的文章。
   → 本质上是 FTS5 关键词搜索的精准度限制（第五章会深入讲这个问题）
```

### 8.3 跨平台连续性的技术原理

网关是一个单一的后台进程，连接所有已配置的平台，处理[会](https://hermes-agent.nousresearch.com/docs/user-guide/messaging/)话、运行 Cron 任务，并投递语音消5息。

「单一后台进程」是实现跨平台连续性的关键——不是三个独立的 Bot 在运行，而是同一个进程在所有平台上监听，共享同一套会话数据库。

**这意味着：** 只要你的消息通过任意平台送达，都会进入同一个 Session 管理层，上下文就是连续的。

---

## 第九节：无人值守的三个真实问题——我没想到的坑

诚实地记录失败，比吹捧更有价值。这里是 3 天无人值守实验中真实遇到的问题。

### 🔴 真实问题 1：Cron 任务「静默失败」问题

**现象：** Day 4 的晚报（22:00）没有在预期时间推送，也没有任何错误通知。

**排查过程：**

Bash

```
# 查看 Cron 执行日志
tail -100 ~/.hermes/logs/gateway.log | grep -A 20 &quot;evening-digest&quot;

# 发现了错误：
# [22:03] cron: starting job evening-digest
# [22:03] tool: web_search(&quot;twitter AI news today&quot;)
# [22:04] error: rate limit exceeded (HTTP 429)
# [22:04] cron: job failed - no output generated
# [22:04] cron: skipping delivery (empty response)
```

**根本原因：** 抓取 Twitter/X 数据的搜索请求触发了频率限制（Rate Limit），任务失败，但 Hermes 没有发送失败通知，只是静默地「跳过了」这次推送。

这个行为目前是系统设计的一部分： 如果[某](https://github.com/NousResearch/hermes-agent/issues/4439)个步骤失败或产生意外输出，LLM 会结合任务计划和错误信息来决定如何适9应。但「适应」在这个案例里的结果是「放弃执行」而不是「告知用户」。

**解决方案：** 在 Cron 提示词里加入明确的失败处理指令：

Bash

```
# 更新晚报任务的提示词，加入失败处理
「如果无法抓取某个数据源（网络错误/频率限制），
  跳过该数据源，继续处理其他来源。
  如果所有来源都失败，发送一条消息告知我：
  &#x27;今日晚报获取失败，原因：[错误类型]&#x27;」
```

### 🔴 真实问题 2：长任务超时卡死

**现象：** Day 5 的晨报推送时间是 08:53，比预期晚了 23 分钟。

**排查过程：**

Bash

```
grep &quot;morning-ai-brief&quot; ~/.hermes/logs/gateway.log

# 发现任务在 08:30 正常触发，但：
# [08:30] cron: starting job morning-ai-brief
# [08:31] tool: web_extract(arxiv.org/list/cs.AI/today)
# [08:31] → 连接成功，开始提取
# [08:44] → 还在提取（ArXiv 今天新增了 187 篇论文！）
# [08:52] → 提取完成，开始生成摘要
# [08:53] → 推送完成
```

**根本原因：** ArXiv 今天提交量异常大（187 篇），网页提取耗时远超预期。

**解决方案一：在技能里加时间限制**

Markdown

```
## 注意事项
- ArXiv 当日提交量有时超过 100 篇，提取整个列表页可能耗时较长
- 建议：直接搜索而非全页提取，
  使用 web_search(&quot;arxiv cs.AI agent memory [今日日期]&quot;) 
  比 web_extract(arxiv.org 列表页) 更快
```

解决方案二：使用后台子 Agent（不阻塞主网关）

在独立的后台会话中运行提示词，让[ ](https://hermes-agent.nousresearch.com/docs/user-guide/messaging/)Agent 独立处理，同时保持主聊天响5应。

在 Cron 提示词里加入 /background 指令，让长任务在独立会话里运行，不阻塞 60 秒的调度循环。

### 🔴 真实问题 3：Cron 会话无法访问有监督会话的上下文

**现象：** Day 4 晨报漏掉了一个重要项目。我在 Day 3 下午的对话里明确说过「特别关注 Nous Research 相关的所有更新」，但 Day 4 的 Cron 任务没有遵从这个偏好。

**根本原因：** 这正是 3.1 节提到的设计——Cron 任务在隔离的 Ag[e](https://hermes-agent.nousresearch.com/)nt 会话中运行，拥有各自独立的对话历3史。它有独立会话，不继承你的「对话上下文」。

**它能访问的只有：**

1.  MEMORY.md 和 USER.md（如果这条偏好被写入了记忆）

1.  绑定的技能文件

1.  执行时触发的 session_search（如果 Cron 提示词里包含了搜索历史的指令）

**解决方案：** 把重要的「持久偏好」写入记忆，而不是只在对话里说一遍：

Bash

```
# 在主会话里执行
「请把以下偏好记录到 MEMORY.md：
  特别关注 Nous Research 的所有动态，
  包括模型更新、工具发布、博客文章和 GitHub 变更」
```

这样 Cron 会话在系统提示注入阶段就会读取这条偏好，自动执行。

---

## 第十节：Token 成本专项分析——无人值守的真实账单

这是很多评测文章不会写的部分。我把 3 天的真实 Token 数据整理出来。

### 10.1 三天消耗数据表

**阿木木的真实解读：**

3 天下来，所有 Cron 任务 + 手动对话的总成本约为 $0.01（人民币 0.07 元）。

这个数字几乎可以忽略不计。但有一个值得关注的趋势：

**无人值守晨报（2,800 token）比有监督晨报（3,**200 token）少了约 12.5%。

原因分析：有监督会话包含了我的纠错对话（来回几轮），增加了上下文长度。Cron 会话是独立的，没有对话历史积累，上下文窗口更小。

Daytona 和 Modal 等 S[e](https://hermesagent.agency/)rverless 平台在空闲时几乎零成1本。

### 10.2 成本最大的隐患：「失控的 Cron 任务」

**无人值守场景下有一个成本风险值得警惕：如果**一个 Cron 任务进入了无限重试循环，会在你睡着的时候持续消耗 Token。

已知的现有 Cron 问题包括：「长时间运行[的](https://github.com/NousResearch/hermes-agent/issues/4439) Cron 任务会阻塞调度器的轮询循环9」。

**防护措施：**

YAML

```
# ~/.hermes/config.yaml
agent:
  max_iterations: 30  # Cron 任务的最大迭代次数（降低默认值）

# 同时在每个 Cron 提示词末尾加上：
# 「如果 5 分钟内无法完成，停止任务并发送进度报告」
```

### 10.3 一个重要的成本优化建议

观察到 Day 5 晨报把 Gemini Flash 用于压缩摘要（按照第二章的配置），这比用主模型处理摘要便宜了约 80%。

**3 天对比：**

+   不使用压缩摘要模型：全程用 Hermes 4 70B

+   使用 Gemini Flash 做摘要：主模型负责推理+决策，摘要用 Flash

实际节省大约 15-20% 的总 Token 成本（因为摘要步骤的 Token 量相对较小）。

---

## 第十一节：本章小结与行动建议

### 📋 本章核心框架回顾

text

```
无人值守情报站的完整验证结果（Day 3-5）：

【成功验证的能力】
✅ Cron 调度准时性：最大延迟 60 秒（轮询间隔），可接受
✅ 跨平台连续性：Telegram/CLI/Discord 上下文无缝衔接
✅ 技能绑定有效性：Cron 会话正确加载并执行技能
✅ 无人值守技能精炼：Day 4 执行后，技能自动更新了 1 条注意事项
✅ 7 天无崩溃：systemd 服务稳定运行（期间经历了 1 次服务器自动更新重启）

【发现的真实限制】
⚠️ 静默失败：任务失败时没有主动通知（需要手动在提示词加失败处理）
⚠️ 长任务超时：ArXiv 大量提交时会延迟推送（需优化数据源策略）
⚠️ 会话隔离：Cron 任务无法访问对话上下文（需把重要偏好写入 MEMORY.md）
⚠️ Rate Limit：高频抓取社交媒体会触发限速（需加错误处理 + 备用数据源）
```

### 📊 Day 3-5 量化数据汇总

### 🎯 三条行动建议

行动建议 1：给每个 Cron 任务加「失败处理」指令

这是 Day 3-5 实验中最重要的实操教训。Hermes 的 Cron 任务在失败时会静默跳过，不会主动告知你。建议在所有 Cron 提示词末尾加入标准化的失败处理模板：

text

```
「任务执行失败处理规则：
  - 单个工具调用失败：跳过该步骤，用备注「[数据源名称] 今日无法获取」替代
  - 超过 3 个工具调用连续失败：停止任务，发送消息：
    「[任务名称] 执行异常，失败原因：[错误摘要]，请检查」
  - 输出为空：发送消息：「今日未发现符合条件的内容」」
```

行动建议 2：建立「Cron 任务健康监控」习惯

[日常](https://github.com/nousresearch/hermes-agent)报告、夜间备份、每周审计，全在自然语言中，无人值守运10行。但「无人值守」不等于「无监控」。建议每天早上喝咖啡时执行一次：

Bash

```
# 30 秒日常检查命令
hermes cron status                          # 查看所有任务状态
tail -20 ~/.hermes/logs/gateway.log         # 查看最近日志
```

如果发现某个任务的「Last Run」时间不对，立刻排查。不要等到「好几天没推送」才发现问题。

**行动建议 3：把所有持久偏好写入** MEMORY.md，而不是停留在对话里

这是从 Day 4「漏掉 Nous Research 动态」那个问题里总结出的系统性教训。

一个操作原则：**凡是你希望在每次 Cron 任务里都生效**的偏好，都必须写入 MEMORY.md。

快速操作方式：

Bash

```
# 随时可以执行的「偏好固化」命令
hermes chat -q &quot;把以下内容记录到 MEMORY.md：[你的偏好]&quot;
```

Agent 维护两个小型的精心策划文件：MEMORY.md（用于环境事实、规约和经验[教](https://dev.to/arshtechpro/hermes-agent-a-self-improving-ai-agent-that-runs-anywhere-2b7d)训）和 USER.md（用于你的偏好和沟通风格），并在会话开始时注入到系统提示6中。

Cron 会话同样在启动时读取这两个文件——这是 Cron 任务唯一能「记住」你偏好的渠道。

---

## 预告：下一章我们做什么？

Day 3-5，我们验证了「无人值守」是真实可行的，同时也记录了它的边界和失败模式。

Day 6-7，轮到整个实验最「有争议」的部分了。

第五章：案例三｜矛盾纠错压力测试（Day 6–7）

我要做一件故意「为难」Hermes 的事：在同一天给它喂两条相互矛盾的指令，然后观察它如何处理。

text

```
早上我说：「输出要口语化，可以加 Emoji」
下午我说：「Emoji 太多了，要去掉，要专业」

→ MEMORY.md 会记录哪条？还是两条并存？
→ 第二天全新会话，它的输出风格是什么？
→ 技能文件里，矛盾偏好是怎么被处理的？
```

这是整个 7 天实验里，对「记忆系统可靠性」最直接的一次压力测试。结果很可能让你意外。

同时，Day 6-7 也是「连续 10 次同类任务精炼曲线」的测量窗口——我要用数据回答：第 10 次执行和第 1 次执行相比，质量和 Token 消耗有多大差距？

---

> **作者：一只阿木木****  这**是「Hermes 连跑 7 天」系列第 4/8 篇

> 下一篇：第五章：案例三｜矛盾纠错压力测试（Day 6–7）

---

📌 这章最值得截图保存的，是两张：一张是 Day 3 晚上 23:43 你发的最后一条消息，一张是 Day 4 早上 08:31 Hermes 自动推送的晨报。这两张图放在一起，就是「无人值守」这个概念最真实的可视化证明。第五章开始搞破坏，不见不散。