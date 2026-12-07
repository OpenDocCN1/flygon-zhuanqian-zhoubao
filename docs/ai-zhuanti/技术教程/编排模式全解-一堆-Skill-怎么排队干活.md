# 编排模式全解：一堆 Skill 怎么排队干活？







## 开场几句话

前面五篇已经把单个 Skill 的事情讲透了：它是什么、什么时候被唤起、模式怎么挑、内容怎么摆、上下文怎么管。如果你手里就一两个 Skill，读到那儿其实就够了。

可真实项目很少停在两三个。编码规范、代码审查、文档产出、部署、测试……五六个甚至十几个 Skill 一起挤在 `.claude/skills/` 下面，新麻烦随之而来：

**彼此之间怎么排？哪一步先动？谁来唤起谁？怎样拼成一条跑得通的流水线？**

这是工程层面的硬问题，不是概念游戏。绕不开两个老对手：git 版本管理上的牵扯，以及上下文被迅速吃满之后回答质量的滑坡。工程师们摸索正确的编排套路已经有一段时间，整体仍属试验性质、还在持续变动，但确实沉淀出了一些靠得住的选项。

下文会把 Claude Code 的编排工具箱按规模从小到大捋一遍——最底下的 Command → Agent → Skill 三段结构，再往上子代理模式、Builder-Validator 这一对搭档，直到原生的 Agent Teams。协作规模不同，对应模式也不同；挑错了代价很实在：token 白烧、产物一团乱，最后的效果甚至不如让单个 Agent 从头干到尾。

更细的内容放在飞书文档里：

[https://aaf55djl41.feishu.cn/wiki/NkJowfHbRiTV0DkmHXScwAnOntf?from=from\_copylink](https://aaf55djl41.feishu.cn/wiki/NkJowfHbRiTV0DkmHXScwAnOntf?from=from_copylink)

---

### 飞书文档内容

【飞书文档内容】

编排模式全解：一堆 Skill 怎么排队干活？

「Claude Code Skills 完全指南」系列走到第六篇，建议把前五篇过完再往下看。

开场几句话

前面五篇已经把单个 Skill 的事情讲透了：它是什么、什么时候被唤起、模式怎么挑、内容怎么摆、上下文怎么管。如果你手里就一两个 Skill，读到那儿其实就够了。

可真实项目很少停在两三个。编码规范、代码审查、文档产出、部署、测试……五六个甚至十几个 Skill 一起挤在 .claude/skills/ 下面，新麻烦随之而来：

彼此之间怎么排？哪一步先动？谁来唤起谁？怎样拼成一条跑得通的流水线？

这是工程层面的硬问题。绕不开两个老对手：git 版本管理上的牵扯，以及上下文被迅速吃满之后回答质量的滑坡。工程师们摸索正确的编排套路已经有一段时间，整体仍属试验性质、还在持续变动，但确实沉淀出了一些靠得住的选项。

下文会把 Claude Code 的编排工具箱按规模从小到大捋一遍——最底下的 Command → Agent → Skill 三段结构，再往上子代理模式、Builder-Validator 这一对搭档，直到原生的 Agent Teams。协作规模不同，对应模式也不同；挑错了代价很实在：token 白烧、产物一团乱，最后的效果甚至不如让单个 Agent 从头干到尾。

一、Claude Code 的六个扩展点

聊编排之前，先数清手上有哪些积木。

2025 年 2 月，Claude Code 刚露面时只是个能改文件、能跑 bash 的终端聊天工具。到现在，它已经长成一个带六个扩展入口的可扩展平台。

各能力公开的节奏大致是：MCP 在 2024 年 11 月，Subagents 在 2025 年 7 月，Hooks 在 2025 年 9 月，Plugins 与 Skills 同在 2025 年 10 月，Agent Teams 则等到 2026 年 2 月。

难点从来不是记时间，而是判断什么场合该动哪个入口。名字听着都差不多，要解决的问题却相去甚远。

先画一张图，把每个扩展点在编排里的位置标出来：

text

┌──────────────────────────────────────────────────────────────┐
│                     编排体系全景                               │
│                                                               │
│  ┌─────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐  │
│  │ CLAUDE.md│   │  Skills   │   │   MCP    │   │  Hooks   │  │
│  │ 常驻背景 │   │ 取用式知识│   │ 外接工具 │   │ 硬性关卡 │  │
│  │ 一开机就在│   │ 用到才载入│   │ 随时待命 │  │ 一次不落 │  │
│  └─────────┘   └──────────┘   └──────────┘   └──────────┘  │
│        ↓              ↓              ↓              ↓        │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │                  单会话内编排                              │ │
│  │   Subagents：主会话里派生，上下文各自独立，回传一份摘要    │ │
│  └─────────────────────────────────────────────────────────┘ │
│        ↓                                                     │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │                  跨会话编排                                │ │
│  │   Agent Teams：多个彼此独立的会话，能对话，共用任务清单     │ │
│  └─────────────────────────────────────────────────────────┘ │
│        ↓                                                     │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │                  跨工具编排                                │ │
│  │   Plugins：把 Skills + Agents + Hooks 打成一个包，跨项目发 │ │
│  └─────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────┘

本文只谈中间那两层：一个会话之内怎么排，以及跨会话怎么排。绝大多数人真正需要、也最容易踩坑的，正是这块。

二、地基：Command → Agent → Skill

2.1 三层各管一段

Command → Agent → Skill 这套结构，是几乎所有主流编排流程的底座。绕来绕去，各种工作流最后都收拢到同一条骨架上：Research → Plan → Execute → Review → Ship。

三层的分工是这样的：

斜杠命令的角色是调度。你可以在命令里写清楚：起哪个子代理、拉哪条 skill 或工作流、把活儿按「调研 → 扫代码库 → 落文档」这样串起来，而不是指望一次调用包办全部。命令和 Skills 的差别主要在封装形态和使用体感：命令是单个文件条目，在终端里能用 /... 被发现和补全；Skills 一般是一个目录，里面还捎带模式、模板、脚本之类的附属文件。

text

                Command（入口）

               「/deploy-feature」

                       │

                       ▼

                Agent（角色/执行者）

          「backend-architect agent」

          · 独立上下文窗口

          · 自定义系统提示

          · 受限的工具集

                       │

                       ▼

                Skill（知识/标准）

          「api-conventions skill」

          · 编码规范

          · 审查标准

          · 输出模板

自定义命令已经被并进 Skills。放在 .claude/commands/deploy.md 的文件，和放在 .claude/skills/deploy/SKILL.md 的 Skill，都会生成一个 /deploy，行为一致。你原有的 .claude/commands/ 文件照旧可用。Skills 额外给了几样东西：一个能放附属文件的目录、frontmatter 里可选「由你触发还是由 Claude 触发」，以及 Claude 判断相关时自动载入的能力。

2.2 子代理到底是什么

子代理是专门吃某一类任务的专业 AI 助手。每一个都在自己的上下文窗口里跑，配着自己的系统提示、自己能用哪些工具、自己的一套权限。除了内置的那几个，你也能自建——自定义提示、限定工具范围、设定权限模式、挂 Hooks 和 Skills 都行。

定义方式是带 YAML frontmatter 的 Markdown 文件，手写或者用 /agents 命令生成都可以。

一份写得完整的 frontmatter 长这样：

YAML

---

name: api-developer

description: Implement API endpoints following team conventions

skills:

  - api-conventions          # 预加载的 Skills

  - error-handling-patterns

tools:

  - Read

  - Write

  - Edit

  - Bash

model: sonnet                # 可指定模型

memory: project              # 持久化记忆

---

Implement API endpoints. 

Follow the conventions and patterns from the preloaded skills.

2.3 把 Skill 提前塞进子代理

skills 字段的作用，是在子代理启动那一刻就把 Skill 的正文灌进它的上下文。子代理因此开局就带着领域知识，不必在干活途中再去发现和加载。

注意灌进去的是完整正文，而不是一个「可以调用」的接口。子代理也不会自动继承父对话里的 Skills，你得一条条写明。

这一点值得留意，它和第二篇里花大篇幅讲的 description 触发机制是两条路：预加载模式下，发现环节被整个跳过了，正文已经在那儿，Claude 无需「决定」要不要加载。

它正好是「在 Skill 里用子代理」的反面。走子代理的 skills 字段，是子代理掌握系统提示、由它加载正文；走 Skill 里的 context: fork，是把正文注入你指定的那个代理。底层用的是同一套系统。

2.4 子代理的记忆能跨会话留存

memory 字段给子代理开出一个跨对话长期存在的目录。它靠这个目录一点点攒东西：代码库里的套路、调过的坑、架构上定过的调子。

于是你的代码审查子代理能「记得」上一轮翻出过哪些毛病，下一轮直接拿来用——这才算真正的跨会话积累。

三、Anthropic 给出的三种工作流模式

具体的编排技巧之上，还压着一层更抽象的视角：工作流模式。2026 年 3 月，Anthropic 正式给出了三种核心模式的官方指引。

需要多个 Agent 搭伙时，你真正要判断的是哪种模式配得上眼下的问题。我们和几十个做 AI Agent 的团队一起磨过，落到生产环境里，这三种模式几乎盖住了所有常见场景：顺序、并行、评估器-优化器。各自对付的问题不一样，选歪了就得在延迟、token 或者可靠性上还账。

原则很简单：从能解决问题的最简模式起步，默认先上顺序。

模式 1：顺序工作流

流程的走向是预先定好的，但每一步内部照样能用上 Agent 的推理和工具调用。这种模式下，你既拿到单步里的 Agent 智力，又拿到整条任务上可预期的节奏。

它其实就是第四篇那个 Pipeline 架构搬到多 Agent 层面的样子：

text

Agent A          Agent B          Agent C

(研究)    →      (实现)    →      (审查)

  │                │                │

  └─ 输出文件 ──→  └─ 输出代码 ──→  └─ 审查报告

落到 Claude Code 里，顺序流靠 子代理 + 任务依赖 搭出来：

YAML

# 任务 1：研究

Task(description="Research authentication patterns", 

     subagent_type="researcher")

# 任务 2：实现（依赖任务 1）

Task(description="Implement OAuth2", 

     subagent_type="api-developer",

     depends=["task-1"])

# 任务 3：审查（依赖任务 2）

Task(description="Review implementation", 

     subagent_type="code-reviewer",

     depends=["task-2"])

模式 2：并行工作流

其中一种玩法是投票：几个 Agent 看同一份东西，你把各自结论汇总。反过来，下面几种情况别用并行——Agent 之间需要层层累积上下文，或者后一个必须踩在前一个的产物上；API 配额之类的资源约束让并发反而更慢；又或者你还没想好怎么处理不同 Agent 给出的互相打架的结论。

并行的底线只有一条：任务之间真的互不依赖，才谈得上并行。

text

          ┌─ Agent A（安全审查）──┐

          │                       │

输入代码 ──┼─ Agent B（性能审查）──┼─→ 聚合报告

          │                       │

          └─ Agent C（架构审查）──┘

文档分析是另一个好用的场景：并行去抽主题、判情感、核事实，最后把结论并到一起。一句实用建议：动手写并行 Agent 之前，先把汇总方案定下来。

模式 3：评估器-优化器（Builder-Validator）

解法朴素得让人意外：把「造」和「验」拆开。一个 Agent 自己干、自己查，它检查工作时踩的坑和当初写错的坑是同一个。

这不是 AI 独有的毛病，人也一样。你不会让写这段代码的开发者当唯一评审，总要拉第二双眼睛进来——一个没带着最初那些假设的人。Agent 同样该这么对待。

构建 Agent 负责写，验证 Agent 负责读，两者的活永不重叠。

Builder-Validator 在 Claude Code 中的样子：

text

Builder Agent                    Validator Agent

(有写权限)                       (只读权限)

     │                                │

     ├─ 写代码 ──────────────────→ 审查代码

     │                                │

     │           ← 反馈 ──────────────┤

     │                                │

     ├─ 修复 ────────────────────→ 再次审查

     │                                │

     │           ← 通过 ──────────────┤

     ↓                                

   完成

Claude 会把整张任务依赖图生成出来，给每个组件配上 Builder-Validator，末尾再加一个集成验证器。你审一遍计划、点批准，Agent 们就开跑。

四、Hooks：编排里的硬骨架

上面这些编排套路里，有个常被低估的零件：Hooks。

Hooks 是你自己写的 shell 命令，挂在 Claude Code 生命周期的特定时点触发。它给的是确定性控制——保证某些动作一定会发生，而不是指望 LLM 自己想起来去执行。

少了 Hooks，CLAUDE.md 里的规则只是建议。装上 Hooks，它们才变成拦得住人的关卡。

4.1 编排为什么离不开 Hooks？

# Skills 靠自觉，Hooks 靠强制

同一句指令，Skill 只是"建议"，模型大概率会听；Hook 是"闸门"，它必然生效。做编排设计时，这条分界线决定成败。

Hook 的价值在于：它挂在 Claude 工作流的 17 个生命周期节点上，把原本靠运气的环节变成硬性卡点。触发不看提示怎么措辞，也不看模型当时心情如何——每一次都执行。

## 4.2 编排中最常用的 Hook 事件

高频使用的事件可以归为几组（Claude Code 一共开放了 17 种事件类型）：

**会话类**：SessionStart 与 Stop 分别落在会话的开场和收尾，适合做环境准备、资源清理、消息推送。

**工具类**：PreToolUse 与 PostToolUse 卡在 Claude 调用工具的前后两侧，写文件、跑 bash、搜代码都覆盖得到。

**子代理类**：SubagentStop 在子代理交活时触发。注意 Hook 对子代理的动作同样生效，也就是说安全闸门是递归覆盖的，不会留下盲区。

**退出码是关键细节。** Exit 0 = 放行；Exit 2 = 拦下这个动作；Exit 1 = Hook 自己出错，但不阻塞，动作照旧往下走。结论很直接：任何承担安全职责的 Hook，必须用 exit 2 才算真正"管得住"。

## 4.3 三种 Hook 类型

有些判断没法写成死规则，需要模型来掂量——这类场景可以交给基于提示的 Hook 或基于 Agent 的 Hook，由 Claude 模型来做条件评估。

```text
类型 1：Command Hook（规则驱动）

  → 本质是一段 Shell 脚本，触发即运行
  → 适合：格式化、lint、安全扫描
  → 代价：不额外烧 token

类型 2：Prompt Hook（模型判断）

  → 把判断请求丢给一个轻量模型（默认 Haiku）
  → 适合：任务是否收尾、产出质量如何
  → 代价：额外 2,000-5,000 token

类型 3：Agent Hook（完整子代理）

  → 拉起一个子代理做重型评估
  → 适合：代码评审、安全审计
  → 代价：明显更高，别随手用
```

文中示例走的是 Stop Hook 路线：追问模型"交代的活儿是否都干完了"。一旦回答 `"ok": false`，Claude 就得接着干，而返回的 reason 会直接变成它的下一步指令。

## 4.4 编排中 Hooks 的关键角色

在多个 Skill 协同的编排里，Hook 扮演三种角色。

**第一，质量闸门。** 活没干完就不许宣布完工。Stop 事件在 Claude 每次准备收尾时响一次，Hook 返回拦截，它只能继续。再叠一个 Prompt Hook，让另一个快速的模型独立核对"任务清单是否清完、测试是否跑过"，你就得到一个能自查的 Agent。

**第二，安全护栏。** 危险命令在落地之前就被掐掉。挂一个 PreToolUse Hook 逐条审视 bash 命令，命中 `rm -rf` 之类模式，或者把 curl 的输出直接管进 bash，一律拦。自主执行的速度保住了，护栏也在了。

**第三，自动格式化。** 代码不需要谁提醒就保持整齐：每当 Claude Code 写入或改动文件，PostToolUse Hook 顺手跑一遍格式化工具。

这里有个容易踩的坑：格式化工具一旦真的动了文件，Claude 每次都会收到一条关于改动的系统提醒，上下文窗口就被这样一点点吃掉。更划算的做法是把格式化挪到 Stop Hook，在提交那一刻统一处理，而不是每编辑一次就折腾一次。

## 五、子代理编排：一个会话内部的协作

### 5.1 子代理 vs Skill：什么时候用哪个？

哪怕任务听上去"只是先摸一摸情况"，子代理也常常更划算——它让 Claude 大量读、大量搜，而这些中间产物不会一股脑倒进你的主线程。计划模式尤其吃这套：Claude Code 往往先放一个探索型子代理去扫仓库，回来时只交一份精炼过的相关文件与模式地图，主对话因此保持清爽。

分界线在于：直接调用 Skill，走的是它自己那套固定流程；编排器在跑的时候，由它结合上下文决定该派哪些 Agent。所以编排器是默认选项，Skill 用于精确点名。

编排器（自动）："把第 5 讲翻成 Quarto"——需要哪些 Agent，它自己判断。Skill（显式）："/qa-quarto Lecture5"——你就是要那套对抗式的批评—修补循环，一步不多。两条路都通。编排器表达的是"交给你了，看着办"；Skill 表达的是"我要什么我很清楚"。

### 5.2 功能特定子代理 vs 通用子代理

正确的姿势是：造带专属上下文的专用子代理，再配 Skill 做渐进披露；而不是堆一堆什么都能干的 QA 子代理、后端工程师子代理。

这是一条要紧的设计原则。别去建一个叫 "qa-agent" 的万金油，改建成 "auth-module-reviewer"，把认证相关的 Skill 与规范预先装进去。

```yaml
# ❌ 通用型：上下文过宽
---
name: qa-agent
description: General QA testing
---
Test the code for bugs.

# ✅ 专用型：目标窄、效率高
---
name: auth-reviewer
description: Review authentication module changes
skills:
  - auth-conventions
  - security-checklist-owasp
tools:
  - Read
  - Grep
  - Glob
---
Review authentication code. Focus on:
- Token handling and expiration
- Session management
- OWASP Top 10 vulnerabilities
Use the preloaded security checklist for systematic evaluation.
```

### 5.3 一个完整的单会话编排示例

来看真实场景：用户丢来一句"给我实现一个新的 API 端点"。

```text
用户输入："为用户配置文件添加一个 PATCH 端点"

┌──────────────────────────────────────────────────────┐
│ 主会话                                                │
│                                                       │
│ 1. Claude 读懂需求 → 编排启动                          │
│                                                       │
│ 2. 放出一个调研子代理                                  │
│    ├─ 摸清已有路由的组织方式                           │
│    ├─ 确认认证中间件怎么挂                             │
│    ├─ 过一遍数据库 schema                              │
│    └─ 只回一份摘要（约 50 token）                      │
│                                                       │
│ 3. 拿摘要做依据，装载 api-conventions Skill            │
│                                                       │
│ 4. 动手写端点                                          │
│    ├─ 路由                                             │
│    ├─ 入参校验                                         │
│    ├─ 控制器                                           │
│    └─ 异常兜底                                         │
│                                                       │
│ 5. PostToolUse Hook 顺手格式化                         │
│                                                       │
│ 6. Stop Hook 拉 Prompt 检查                            │
│    ├─ "入参校验有吗？" → 有                            │
│    ├─ "异常处理有吗？" → 有                            │
│    └─ "测试呢？"       → 没有 → 继续干                 │
│                                                       │
│ 7. 补测试                                              │
│                                                       │
│ 8. Stop Hook 再响一次 → 全过 → 收工                    │
└──────────────────────────────────────────────────────┘
```

这条链上三者分工清楚：子代理做调研，把上下文隔在外面；Skill 注入编码规范这份知识；Hook 提供确定性收尾把关。

## 六、Agent Teams：跨会话的协作

一个会话扛不动的时候——任务复杂度已经越过了单个 Claude Code 会话的边界——就该换到跨会话编排。

Agent Teams 还是实验特性，它让你把多个 Claude Code 会话拉到同一个项目上并行推进。其中一个会话当组长：分派活儿、协调节奏、汇总产出。队友各在自己的上下文窗口里独立干活，而且彼此之间可以直接对话。

### 6.1 子代理 vs Agent Teams：关键区别

差在通信能力。子代理被关在一个会话里，成果只能上报给主代理，彼此之间发不了消息，也没法在任务中途交换新发现，更没有主代理当二传手就协调不起来。Agent Teams 把这个瓶颈整个拆掉：队友互相发消息、从共享清单里自己认领任务、遇到问题一起解。你甚至能越过组长，直接找某个队友聊。

打个比方：子代理是你一个个分派出去、各跑各腿的承包商；Agent Teams 是一支会互相通气、会互相挑刺的队伍。

### 6.2 什么时候用 Agent Teams？

最能发挥的场景有几种：做调研和评审——几名队友分头查问题的不同侧面，然后交换并质疑彼此的结论；开新模块或新功能——每人咬下一块互不干扰的部分；用竞争性假设排障——队友并行验证不同猜想，更快逼近答案；跨层改动——前端、后端、测试各由一名队友兜住。

前提是队友之间能真正独立。反过来，强顺序的任务、多人改同一个文件、依赖关系密如蛛网的工作，单会话或子代理更省事。

### 6.3 规模与成本

队友变多，协调成本跟着涨：通信量、任务分派、潜在冲突都在增加。而且收益会衰减，过了某个点，加人并不能同比提速。多数流程从 3-5 名队友起步比较稳。

一支 3 人队伍烧掉的 token，大致是把同样工作放在单会话里顺序做完的 3-4 倍；但复杂任务上省下来的时间，通常够抵这笔账。

### 6.4 Agent Teams 实操

开启之后，一句话就能拉队伍："create an agent team with 3 teammates to refactor these modules in parallel"。终端里用 Shift+Down 轮换查看各队友，也能单独给某一位发消息。

比较顺的节奏是：探索协作阶段交给 Agent Teams，进入实现阶段切到 Builder-Validator 模式——那个阶段质量闸门更要紧。

## 七、编排的决策框架

手上来了个真实任务，模式怎么选？

```text
问题 1：一个会话能做完吗？

  │
  ├─ 能 → 问题 2：要拆成多步吗？
  │         │
  │         ├─ 不用 → 直接上 Skill，编排免谈
  │         │
  │         └─ 要 → 问题 3：步骤之间存在依赖吗？
  │                   │
  │                   ├─ 有 → 顺序子代理（Pipeline）
  │                   │
  │                   └─ 无 → 并行子代理
  │
  └─ 不能 → 问题 4：Agent 之间要互通消息吗？
            │
            ├─ 不用 → 各开独立子代理，分别回报主会话
            │
            └─ 要 → Agent Teams
```

多 Agent 工作流远非人人适用，对 95% 的 Agent 辅助开发任务而言根本派不上用场。眼下它只是拿下较大项目的一条昂贵且仍属实验性的路。

一条铁律：永远挑最简单的编排模式起步。

别在第一天就把六个扩展点全用上。分层往上叠：Skills + MCP 先吃掉 80% 的流程；Hooks 接管那些枯燥的活儿——lint、测试、护栏；上下文开始变沉了，再上 Subagents 做委派。

## 八、反模式：编排中最常见的错误

**反模式 1：什么都塞给子代理**

Claude Code 确实支持自定义子代理，但工作流一复杂，这套就不灵了。子代理有启动成本、要吃 token、还有通信开销。任务只是让 Claude 守几条编码规范——用 Skill，别动子代理。子代理只在需要隔离上下文或并行推进时才值得出场。

**反模式 2：Agent Team 里队友塞太多**

每人手上 5-6 个任务是保持产出的舒适区，再多就陷在上下文切换里。手上散着 15 个独立任务，3 名队友是不错的起点。只有当并行本身确实带来收益时才扩编。三名专注的队友，通常强过五个分心的。

**反模式 3：并行之前没想好怎么汇总**

一条经验：动手做并行 Agent 之前，先把聚合方案定下来。

三个并行 Agent 各交一份评审报告，而你事先没约定冲突结论怎么合——拿到的不是"三倍效率"，是"三倍混乱"。

**反模式 4：拿复杂编排去对付简单问题**

单个 Claude Code 会话本来就是做单一功能的最优解。

绝大多数活儿——写个函数、修个 Bug、审一遍代码——单会话配 1-2 个 Skill 绰绰有余。编排留给真正硬的骨头：横跨多个模块的重构、前后端一起动的新功能、需要多种专业视角的审计。

**反模式 5：Skill 和 Hook 的职责划不清**

Hook 给你的真正优势是确定性掌控。它把提示里那种客气话（"代码写完记得跑测试"）变成每次都落地的动作，你的开发标准因此永远在线。你不是在期待，你是在执行。

判断法则：假如你已经在 SKILL.md 里写下"ALWAYS run tests"，而 Claude 时不时跳过——这个需求该做成 Hook，而不是 Skill 里的一句叮嘱。Skill 管那些"可能需要判断力"的事；Hook 管那些"必须每次都发生"的事。

## 九、一个完整的生产级编排案例

最后看一个把所有零件拼起来的真实场景：一套全栈功能开发流程。

```text
.claude/

├── agents/

│   ├── researcher.md           # 调研子代理（只读）

│   ├── api-builder.md          # API 落地子代理

│   ├── test-writer.md          # 测试编写子代理

│   └── code-reviewer.md        # 评审子代理（只读）

|

├── skills/

│   ├── api-conventions/        # API 编码约定

│   │   ├── SKILL.md

│   │   └── references/

│   │       └── rest-standards.md

│   ├── test-patterns/          # 测试写法范式

│   │   └── SKILL.md

│   └── deploy/                 # 上线流程

│       └── SKILL.md

|

├── commands/

│   └── implement-feature.md    # 编排入口

|

└── settings.json               # Hooks 配置
```

编排入口 implement-feature.md：

```markdown
---
name: implement-feature
description: >
  Full-stack feature implementation workflow.
  Use when implementing a new feature that involves API, tests, and review.
argument-hint: "[feature description]"
---

# Feature Implementation Workflow

## Phase 1: Research

Spawn a subagent with the "researcher" agent to:

1. 摸清该功能涉及的现有代码结构

2. 找出可以沿用的既有范式

3. 列出需要改动的文件清单

## 第二阶段：方案规划

结合调研结论：

1. 把实施步骤整理成一份清单
2. 将方案提交用户确认
3. 未获得用户明确同意，不得进入第三阶段

## 第三阶段：落地实现

调用 "api-builder" 代理，并预先装载 api-conventions 技能：

1. 编写 API 端点
2. 补上入参校验
3. 补齐异常处理

## 第四阶段：测试

调用 "test-writer" 代理，并预先装载 test-patterns 技能：

1. 编写覆盖主流程与边界情况的单元测试
2. 执行测试并修复失败项

## 第五阶段：评审

调用 "code-reviewer" 代理（只读权限），附带安全清单：

1. 对照编码规范检查全部改动
2. 排查安全漏洞
3. 若发现问题 → 退回第三阶段

## 第六阶段：提交

仅在第五阶段通过之后：

1. 暂存改动
2. 撰写符合 conventional commit 规范的提交信息
3. 创建 PR

Hooks 配置 — settings.json：

JSON

{

  "hooks": {

    "PostToolUse": [

      {

        "matcher": "Write|Edit",

        "hooks": [

          {

            "type": "command",

            "command": "npx prettier --write \"$(jq -r '.tool_input.file_path')\" 2>/dev/null"

          }

        ]

      }

    ],

    "Stop": [

      {

        "hooks": [

          {

            "type": "prompt",

            "prompt": "Check if the implementation is complete. Verify: 1) All tests pass 2) No TODO comments left 3) Error handling exists for all endpoints. If incomplete, explain what remains."

          }

        ]

      }

    ],

    "PreToolUse": [

      {

        "matcher": "Bash",

        "hooks": [

          {

            "type": "command",

            "command": "jq -r '.tool_input.command' | grep -qE '(rm -rf|git push --force|DROP TABLE)' && echo 'Blocked: dangerous command' && exit 2 || exit 0"

          }

        ]

      }

    ]

  }

}

全流程的交互实录：

text

用户：/implement-feature "Add user profile PATCH endpoint"

Claude：进入 Phase 1 — 派出研究子代理……

        [研究子代理在独立上下文中扫描代码库]

        调研结论摘要：现有 GET /users/:id，技术栈为 Express + TypeORM……

Claude：Phase 2 — 实施方案：

        1. 新增 PATCH /users/:id 路由

        2. 增加 UpdateUserDto 校验

        3. 编写 controller 逻辑

        4. 改造 user.service

        是否继续？

用户：继续

Claude：Phase 3 — 派出 api-builder 子代理（预载 api-conventions）

        [api-builder 完成端点实现]

        [PostToolUse Hook 对每个文件自动格式化]

Claude：Phase 4 — 派出 test-writer 子代理

        [test-writer 编写并执行测试]

        ✅ 12 个用例全部通过

Claude：Phase 5 — 派出 code-reviewer 子代理（只读）

        [code-reviewer 审查所有改动]

        ⚠️ 查出 1 处问题：email 字段缺少格式校验

        → 退回 Phase 3 修补

Claude：修补完毕 → Phase 5 复审 → ✅ 通过

        [Stop Hook 触发 → Prompt 检查 → 全部完成]

Claude：Phase 6 — 创建 PR

        feat(users): add PATCH /users/:id for profile updates

十、今天就能动手的三件事

✅ 行动 1：盘点你的编排需求

把当前项目里所有跨多个步骤的工作流列出来，逐个自问：

text

□ 多步骤目前靠手动串联？ → 可以交给 Command 来编排

□ Claude 时常漏掉某个步骤？ → 该上 Hook 了（光靠 Skill 里的指令不够）

□ 某些步骤需要干净的上下文？ → 用子代理

□ 步骤之间要传递信息？ → 也许该用 Agent Teams

□ 一个 Skill 就能搞定？ → 别把编排搞复杂

✅ 行动 2：造一个面向具体功能的子代理

点 Create new agent，再选 Personal。这样它会被存到 ~/.claude/agents/，你所有项目都能调用。

起步可以简单些——做一个审查子代理：预载你的编码规范 Skill，工具权限限定为只读。下次做代码审查时用它跑一遍，再和主会话直接审查的结果对比，差别一目了然。

✅ 行动 3：装上你的第一个 Hook

挑最简单、最安全、回报也最高的那个开始：

桌面通知 → 立刻能感受到的体验提升。保护敏感文件 → 这道安全网你以后会庆幸装了。Prettier 自动格式化 → 干掉最高频的那类后续请求。

写进项目的 .claude/settings.json 即可。从这一刻起，Claude 每次改完文件都会自动格式化。不用记，不用提醒 Claude，也不用在 Skill 里写一句 "ALWAYS format"——它自己就会发生。

全文知识框架速览

text

编排模式完全指南

│

├── 六个扩展点

│   ├── CLAUDE.md（常驻上下文）

│   ├── Skills（按需加载的知识）

│   ├── MCP（接入外部工具）

│   ├── Hooks（确定性的关卡）

│   ├── Subagents（同会话内的隔离协作）

│   └── Agent Teams（跨会话互相通信）

│

├── 三层结构：Command → Agent → Skill

│   ├── Command：入口与编排脚本

│   ├── Agent：带角色的执行者（独立上下文 + 预载技能）

│   └── Skill：知识本体与标准

│

├── 三种工作流形态

│   ├── 顺序型：步骤之间存在依赖

│   ├── 并行型：步骤彼此独立

│   └── 构建—校验型：生成与验证分离

│

├── Hook 的三重身份

│   ├── 质量关卡（Stop + Prompt）

│   ├── 安全护栏（PreToolUse + exit 2）

│   └── 自动格式化（PostToolUse）

│

├── 决策路径

│   ├── 单一功能 → 单会话 + Skill

│   ├── 多步且相互依赖 → 串行子代理

│   ├── 多步且互不依赖 → 并行子代理

│   └── 需要彼此通信 → Agent Teams

│

└── 底层原则

    ├── 永远从最简模式起步

    ├── Skill 与 MCP 已能覆盖 80% 的场景

    ├── Hook 管"必须发生"，Skill 管"应该发生"

    ├── 专用子代理胜过通用子代理

    └── 对 95% 的任务来说，多 Agent 属于过度设计

下一篇预告

到这里，我们的讨论都停留在"现在"——怎么设计、怎么搭建、怎么编排 Skill。可还有个更长远的问题悬着：

今天沉淀的知识，到了明天还管用吗？

第 7 篇要聊的是如何搭一套能持续复利增长的知识管理体系——管理的对象不只是 Skill，而是你与 Claude 协作全程产出的所有知识资产。从 CLAUDE.md 到 Skill，再到子代理的记忆，怎样让系统越用越聪明？

本文属于「Claude Code Skills 完全指南」系列的第 6 篇，系列共 10 篇。全系列目录：