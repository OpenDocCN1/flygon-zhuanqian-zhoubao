# Loop Engineering 进化图谱：从 ReAct 到 /goal 的范式转移





* * *

## 目录

1. 一条推文，点燃范式变革  
2. 回归本源：什么是 Loop Engineering？  
3. 技术血脉：四年沉淀，同源延续  
4. 循环架构全景：10 类 Loop 深度拆解  
5. /goal 与 /loop：原生循环原语诞生  
6. 生产级 Loop 的五大支柱  
7. 循环工程七大失效模式与对策  
8. 成本现实：数据说话  
9. 多 Agent 编排：Loop Engineering 的下一层  
10. 零基础入门：30 天实践路径  
11. 未来推演：Loop Engineering 之后何去何从？

---

## 第一章：一条推文，点燃范式变革

2026 年 6 月 8 日凌晨，OpenAI 工程师 Peter Steinberger（@steipete，OpenClaw 创始人）在 X 平台发布了一条简短动态，迅速斩获 650 万次阅读：

> *"你不应该再手动提示 AI 编程代理了。你应该设计提示你的代理的循环。"*

只有这两句话，既没有配图，也没有代码仓库链接。

然而，这两句话像针尖一样扎进开发者社区的神经。评论区瞬间沸腾：这是什么意思？该如何操作？

紧接着，Anthropic Claude Code 的创建者 Boris Cherny 跟进表示："我不再直接提示 Claude 了。现在是循环在提示 Claude，并决定下一步该做什么。我的工作变成了编写循环。"

两位身处 AI 编程工具核心位置的人，几乎同时表达同一观点。这并非巧合，而是一个范式正在临界点爆破。

“Loop Engineering”这一术语，由 Google 工程师 Addy Osmani 在 2026 年 6 月正式提出并体系化。本文的目标，是将这个概念从“一次推文的灵感”，还原为一张完整的技术地图。

更多内容请移步：

[https://aaf55djl41.feishu.cn/wiki/C11OwyACbiFsm0kXLWacUS8en1d?from=from_copylink](https://aaf55djl41.feishu.cn/wiki/C11OwyACbiFsm0kXLWacUS8en1d?from=from_copylink)

---

## 第二章：回归本源：什么是 Loop Engineering？

学习新概念时，最危险的事是被定义束缚。我们先从第一性原理出发。

### 2.1 现实软件工程的本质

实际的软件工程很难靠单次指令就搞定。项目中总存在隐蔽约束、测试不稳定、遗留代码规范、部署约束、产品权衡以及需求不完整等问题。

因此，把真实任务交给 AI 时，你真正在做的其实是迭代：发出指令、查看输出、定位问题、再次指令、再次查看……在这个环节里，你本身就是循环的操控者。

Loop Engineering 的核心目标，就是让你从这个控制位置上退下。

### 2.2 核心定义

Loop Engineering 指的是设计、运行并持续优化反馈回路的工作方法，让 AI 编程代理能够规划任务、修改代码、观察运行结果，并不断调整方案，直到软件目标达成。

它不是把 AI 工具当作一次性代码生成器，而是把软件工作视为一个迭代系统：定义目标、检查代码库、做出修改、运行验证、读取结果、决定下一步。

用一句话说明：Loop Engineering 是构建一套系统，让代理在既定目标下自主运行，而非你亲自输入每一条提示。杠杆点从“单次提示质量”转移到“提示生成与验证的系统架构”上。

### 2.3 与 Prompt Engineering 的本质区别

Prompt Engineering 追求的是“措辞如何才能换来好答案”；Loop Engineering 思考的是“如何搭建系统，让 AI 自我提问、自我校验并持续迭代”。前者优化的是单条输入，后者构建的是完整的反馈闭环。

### 2.4 Loop 与 Automation 的区别

自动化执行的是预设步骤序列；而循环内部包含决策逻辑——代理主动判断目标是否达成，并据此决定是否继续循环。关键差异在于是否有目标验证环节。

简单说：自动化是脚本，循环是自带判断力的脚本。

---

## 第三章：技术血脉：四年沉淀，同源延续

Loop Engineering 不是凭空出现的。它有清晰的技术血缘：ReAct（2022）→ AutoGPT（2023）→ ralph（2025）→ /goal（2026 春）→ 编排循环（现在）。

让我们逐层拆解。

### 3.1 奠基石：Chain of Thought（2022 之前）

在 ReAct 之前，有一个更基础的突破：Chain of Thought（CoT）提示。

CoT 通过引导模型产生中间推理步骤，激发了其解决复杂推理问题的能力，为具备涌现式规划能力的 Agent 铺平了道路。

但 CoT 的问题是：它只能思考，不能行动。思考完了，任务还得靠外部工具执行。ReAct 正是为了填补这个鸿沟。

### 3.2 第一范式：ReAct（2022）

ReAct（Reasoning + Acting，推理 + 行动）源自 2022 年 Yao 等人的研究。它确立了 Thought—Action—Observation 核心循环，将思考与行动观察结合，首次构建了现代 Agent 范式，能够自主思考、决策并执行复杂任务。

ReAct 循环的节拍如下：

```
Thought: 我需要找到用户数据库中的所有过期 token
Action: search_database(query="tokens WHERE expiry < NOW()")
Observation: 找到 1,247 条过期记录
Thought: 现在我需要删除它们，但应先备份
Action: backup_table("user_tokens")
Observation: 备份成功，文件：backup_20260617.sql
Thought: 现在可以安全删除了
Action: delete_records(condition="expiry < NOW()")
Observation: 已删除 1,247 条记录
Thought: 任务完成，清理成功。
FINISH
```

循环按照 Thought → Action → Observation → Thought → Action → Observation 往复运行，直到 Agent 判断已掌握足够信息得出结论。

ReAct 的优势在于：部分 Agent 框架会让模型事先生成完整计划，再逐步执行。这在可预测任务中有效，但早期步骤出现意外结果时，计划难以适应。ReAct 每一步都重新评估，因此在动态环境中更稳健。

ReAct 是 LangChain AgentExecutor 和大多数生产级编程 Agent 内部的模式，是任何循环工程工作的默认起点。

ReAct 的局限在于：循环本身是完整的，但 Thought 环节依赖模型内部知识，没有从失败中吸取教训的机制。换言之，ReAct 每次都从零出发，失败后不记得原因。这正是 Reflexion 需要解决的问题。

### 3.3 自我进化：Reflexion（2023）

Reflexion 在 ReAct 基础上追加了记忆与自我批评层。一次尝试失败后，Agent 会把语言化的教训写入情节记忆缓冲区，后续尝试读取这些记忆，在同一会话内跨试验不断改进，无需重新训练。简言之：ReAct 是单次循环，Reflexion 是能从自身失败中学习的循环。

Reflexion 的工作流：

```
第一次尝试 → 失败
    ↓
自我反思："我用了错误的 API 端点，应该用 v2 而不是 v1"
    ↓ 写入记忆
第二次尝试（携带反思记忆）→ 更接近成功
    ↓
自我反思："token 格式正确了，但缺少 Authorization header"
    ↓ 写入记忆
第三次尝试（携带累积记忆）→ 成功
```

何时该用 Reflexion，何时该用 ReAct？

Reflexion 是带自我评估层的 ReAct。任务完成或失败后，Agent 生成一份关于哪里出问题的批评，将其存入记忆并注入下一次尝试的上下文。它比 ReAct 更昂贵（需要额外的 LLM 调用进行反思），在需要试错的任务上表现更好：调试、不熟悉的代码库、创造性问题解决。对于简单的检索任务，通常不值得增加这个开销。

### 3.4 长记忆扩展：CoALA 与 MPR（2023-2025）

Reflexion 的自我反思仅限于当前会话，下一个 session 就会消失。

为解决这一局限，CoALA（Sumers et al., 2023）提供了包含长期记忆的认知蓝图。Meta-Policy Reflexion（MPR，Wu and Qu, 2025）进一步提炼谓词式通用规则，将碎片化经验固化为可跨任务复用的元策略。

这意味着：Agent 在项目 A 中学到的经验，可以被保留并应用到项目 B。

### 3.5 平行加速：ReWOO 与 LLMCompiler（2024）

当任务包含多个独立子任务时，顺序执行 ReAct 效率较低。

LangChain 的 LLMCompiler 通过并行运行独立步骤，报告了相比顺序 ReAct 3.6 倍的速度提升（Kim et al., ICML 2024）。代价是：当早期步骤出现意外结果时，适应性不如 ReAct。

### 3.6 Ralph Loop：极简主义的胜利（2025）

Ralph Loop 由 Geoffrey Huntley 在 2026 年初命名（取自《辛普森一家》中的 Ralph Wiggum）。它在普通 while 循环中运行编程 Agent：将同一提示输入写好的规格文档，让 Agent 完成任务并提交，接着用干净上下文启动新实例，再次输入相同提示，重复直到满足成功标准。智能源自清晰规格、可验证结果以及外部状态文件，而非冗长的单次会话。

Ralph 的核心洞察是：上下文窗口是敌人。每次迭代都用全新上下文重启，比让背负历史包袱的 Agent 继续工作更高效。

### 3.7 技术谱系全图

```
Chain of Thought (2020)
        │
        ▼
ReAct: Thought→Action→Observation (2022)
        │
        ├──→ Reflexion: +自我批评记忆层 (2023)
        │         │
        │         └──→ CoALA: +长期记忆蓝图 (2023)
        │                   │
        │                   └──→ MPR: +跨任务元策略 (2025)
        │
        ├──→ Plan-and-Execute: +预规划 (2023)
        │
        ├──→ ReWOO/LLMCompiler: +并行执行 (2024)
        │
        └──→ Ralph Loop: +外部 while 循环 (2025)
                    │
                    ▼
            /goal & /loop 原语 (2026)
                    │
                    ▼
        Multi-Agent Orchestration Loops (现在)
```

---

## 第四章：循环架构全景：10 类 Loop 深度拆解

目前存在 10 种不同类型的 Agent 循环，从 ReAct（2022）到 Ralph Loop 和 OpenAI 的 /goal 命令。

下面是完整的分类与使用场景指南：

### 类型 1：Basic ReAct Loop（基础 ReAct 循环）

核心结构：Thought → Action → Observation → 循环

适用场景：

任务需要动态决策（不能预先规划所有步骤）

单一 Agent，工具调用频繁

中等复杂度任务（10-50 步以内）

代码骨架：

```python
from langchain.agents import create_react_agent, AgentExecutor

agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, max_iterations=20)
result = executor.invoke({"input": "修复所有 TypeScript 类型错误"})
```

优势：最简单、文档最全、最易调试

劣势：无法从失败中吸取教训；长任务容易撑爆上下文窗口

---

### 类型 2：Reflexion Loop（反思循环）

核心结构：ReAct + 失败后自我批评 → 记忆注入 → 再试

适用场景：

调试不明原因的 bug

处理不熟悉的大型代码库

需要多次试错才能找到正确路径的任务

代码骨架：

```python
memory_buffer = []

for attempt in range(max_attempts):
    result = react_agent.run(task, context=memory_buffer)
    if is_success(result):
        break
    # 自我批评步骤
    critique = llm.invoke(f"""
        任务：{task}

        尝试结果：{result}

        问题所在：请分析失败原因，给出下次应避免的具体教训。

    """)
    memory_buffer.append(critique)
```

优势：跨试验持续改进；适合复杂调试

劣势：token 消耗较高；批评质量取决于提示设计

---

### 类型 3：Plan-and-Execute Loop（规划执行循环）

核心结构：先规划完整步骤 → 按序执行每步

适用场景：

步骤可预测的工作流（如：生成财务报告、处理保险理赔）

你能提前写出人类检查清单的任何任务

最适合定义明确的多步工作流，其中你能合理预测步骤顺序。处理保险理赔、生成财务报告、编排数据管道任务——任何你能为人类写清单的事情。

局限：当问题空间过于动态或模糊，无法提前规划时就会失效。如果重新规划在大多数任务中都会触发，你同时在承受规划成本和适应成本。这时最好用 ReAct 的逐步灵活性，或能原生处理分支的图式 Agent。

---

### 类型 4：ReWOO Loop（并行推理循环）

核心结构：提前推理所有工具调用 → 并行执行 → 综合结果

适用场景：

多个独立子任务可以同时运行

需要从多个 API 聚合信息

优势：LLMCompiler 实现的并行执行报告了相比顺序 ReAct 3.6 倍的速度提升。

劣势：早期步骤失败时无法灵活调整

---

### 类型 5：Ralph Loop（极简外部循环）

核心结构：while True: 新实例 + 相同提示 + 外部状态检查

```bash
#!/bin/bash

MAX_ITER=20
iter=0

while [ $iter -lt $MAX_ITER ]; do
    claude -p < task_prompt.md
    # 外部验证
    if npm test 2>&1 | grep -q "All tests passed"; then
```

# Agent 循环机制全解析：/goal、/loop 与多 Agent 编排

```bash
        echo "✅ 任务完成，共迭代 $iter 次"

        break

    fi

    iter=$((iter + 1))

    echo "第 $iter 次迭代，测试未通过，继续..."

done
```

核心洞察：每轮都注入全新上下文，远比让筋疲力尽的智能体继续跑更有效。

适用场景：缺陷测试与修复、代码与规范对齐、任何需要反复执行直至验证通过的工作。

## 类型 6：/goal 循环（原生目标循环）

Claude Code 在 2.1.139 版本（2026 年 5 月 12 日发布）中引入了 /goal 指令。你只需定义一个完成条件，Claude 就会跨多轮自主运作，直到条件达成，期间系统会自动记录耗时、轮次与 Token 消耗。

```bash
# 在 Claude Code 中

/goal 所有 TypeScript 编译错误被修复，npm run build 返回退出码 0

/goal 原语已成 2026 年最受关注的 Agent 原语，因为它正是让循环在无人看管时自行判定“任务完成”的关键部件。
```

核心认知：目标的好坏取决于证明它的证据好坏。像“让结账流程更好”这样模糊不清的指令，循环无法自行打分，随时可能擅自收工。有经验的无人值守智能体运营者都趋向同一方案：明确期望的最终状态、列出证明成功所需的证据、划定不可逾越的约束，并设定轮次或 Token 预算的硬上限。智能体只是执行者，你的工作是撰写那些在宣告“完成”之前必须通过的验收测试。

构建 /goal 条件的模板如下：

```bash
/goal [期望的最终状态], [证明成功的可验证证据], 
      [不得违反的约束], [硬性上限]

# 例子：

/goal 结账流程重构完成，

      npm test 全部通过 + npm run build 无错误 + 手动测试用例列表通过，

      不得修改 payment/ 目录中的文件，

      最多 30 轮迭代或 $5 token 预算

# ❌ 坏的例子：

/goal 让代码更好  # 无法验证，循环永远不知道何时停止
```

## 类型 7：/loop 循环（调度循环）

/loop 负责定时重复的提示任务，与 /goal（运行至可验证条件达成）不同，它会一直运行直到你手动终止；两者还能配合 hooks、子代理和 worktree 隔离一起使用。

```bash
# 监控所有 PR，有新评论时自动修复

/loop babysit all my PRs

# 等价于：

# - 每隔 X 分钟检查所有打开的 PR

# - 发现 CI 失败 → 自动修复 → 推送

# - 发现新评论 → 启动独立 worktree 子代理处理

# - 没有任务时 → 动态延长等待时间
```

动态间隔：若不指定间隔，Claude 会依据实际运行情况，在 1 分钟到 1 小时之间自行选取延迟——构建刚结束时等待更短，暂无待办任务时则延长。自定义默认值：项目目录下的 loop.md 会取代裸 /loop 的内置维护提示。

## 类型 8：Stop Hook 循环（终止拦截循环）

这是 /goal 的底层机制之一。LLM 容易主观认定任务已完成而提前退出。Stop Hook 会拦截退出请求，核对完成标准是否真正达成（测试通过、覆盖率超标、类型检查无误），未达标则重新注入任务提示。

```yaml
# .claude/hooks.yaml

stop_hook:

  command: "npm test && npx tsc --noEmit"

  on_nonzero: reinject  # 测试失败时，重新注入任务

  on_zero: allow_stop   # 测试通过时，允许退出
```

## 类型 9：Maker-Checker 循环（生产-验证双智能体循环）

单一模型实例容易产生确认偏差，乐于给自己的作业打高分，却挖不出自己的 bug。破解之道：拆分工作。让一个子代理（maker）专注起草代码，另一个独立的子代理（checker）专责对照测试、规范和 linter 进行验证。

```python
maker_agent = Agent(

    model="claude-opus-4",

    system_prompt="你是一个专注于实现功能的编程 Agent，不负责评判质量。"

)

checker_agent = Agent(

    model="claude-sonnet-4",

    system_prompt="你是一个严苛的代码审查 Agent，只评判是否通过测试和规格，不参与实现。"

)

# maker 生成代码

code = maker_agent.run(task)

# checker 独立验证

verdict = checker_agent.run(f"验证以下代码是否符合规格：\n{code}")

if not verdict.passes:

    # 循环：带反馈重试

    code = maker_agent.run(task + f"\n上次尝试的问题：{verdict.feedback}")
```

## 类型 10：多 Agent 编排循环（Multi-Agent Orchestration Loop）

这是最高级形态。一个编排智能体管理多个专业子智能体，形成嵌套循环结构。Boris 在 2026 年 6 月公布了让 Opus 自主运行数小时甚至数天的五大技巧：Auto 权限模式——Claude 在每次写入文件时不再停下来请求批准；动态工作流——为大型任务编排数百甚至数千个子代理。这种模式将在第九章详细展开。

# 第五章：/goal 与 /loop——原生循环原语的诞生

## 5.1 为何这是历史性转折点

让早期采用者感到惊讶的是，这不再需要从零开始搭建。一年前，循环意味着一堆只有你自己看得懂的 Bash 脚本。到了 2026 年中，这些组件已经内置在产品里了。

Peter Steinberger 关于循环所需条件的清单，几乎完整对应 OpenAI Codex 应用，同一份清单也几乎一一映射到 Anthropic 的 Claude Code。当你意识到这种形态在不同工具之间是相同的，你就不再纠结哪个 Agent 更好，而是开始设计一套无论使用哪款工具都能运行的循环。

## 5.2 Claude Code /goal 深度剖析

/goal 指令于 2026 年 5 月 11 日的 v2.1.139 版本加入 Claude Code，这是一个跨轮次运行的原生循环，会一直持续直到你编写的条件为真，并且由一个独立的轻量模型在每轮结束后对工作进行评分。

/goal 的工作机制：

```text
用户: /goal 所有单元测试通过，没有 TypeScript 错误，覆盖率 > 80%

Claude 内部:

  轮次 1: 修复 TypeError in auth.ts → 运行测试 → 5/20 通过

  评分模型: "距离目标还远，继续"

  轮次 2: 修复 null reference in user.service.ts → 测试 → 12/20 通过

  评分模型: "有进展，继续"

  轮次 3: 修复 async/await 错误 → 测试 → 19/20 通过，覆盖率 75%

  评分模型: "测试接近通过，覆盖率不足，继续"

  轮次 4: 增加测试 → 20/20 通过，覆盖率 83%

  评分模型: "所有条件满足，允许停止"

Claude: ✅ 目标达成。
```

写好 /goal 条件的模板：

```bash
/goal [期望的最终状态], [证明成功的可验证证据], 

      [不得违反的约束], [硬性上限]

# 例子：

/goal 结账流程重构完成，

      npm test 全部通过 + npm run build 无错误 + 手动测试用例列表通过，

      不得修改 payment/ 目录中的文件，

      最多 30 轮迭代或 $5 token 预算

# ❌ 坏的例子：

/goal 让代码更好  # 无法验证，循环永远不知道何时停止
```

## 5.3 Claude Code /loop 深度剖析

/loop 用于定期重复的提示任务，会一直运行直到你手动停止。

```bash
# Boris Cherny 的经典用法

/loop babysit all my PRs

# 等价于：

# - 每隔 X 分钟检查所有打开的 PR

# - 发现 CI 失败 → 自动修复 → 推送

# - 发现新评论 → 启动独立 worktree 子代理处理

# - 没有任务时 → 动态延长等待时间
```

用 loop.md 自定义行为：

```markdown
# loop.md（项目根目录）

# 覆盖 /loop 的默认提示

## 我的循环任务

1. 检查 GitHub Actions 中的失败 CI

2. 阅读错误日志，识别根本原因

3. 创建一个 worktree 隔离的子代理来修复

4. 如果修复需要超过 10 分钟，暂停并通知我

5. 检查有新评论的 PR，判断是否可自动响应

## 不允许做

- 不得合并任何 PR，即使 CI 通过

- 不得修改 .env 文件

- 不得安装新的 npm 依赖
```

## 5.4 OpenAI Codex /goal 对照参考

OpenAI Codex 提供 Automations 用于无提示的重复工作，并添加了一个 /goal 指令（2026 年 4 月 30 日于 Codex CLI 0.128.0 发布），内置 worktrees、skills 以及 TOML 定义的子代理。

两个平台的趋同表明：这并非某家公司的产品决策，而是 Agent 时代的必然架构选择。

# 第六章：构建生产级循环的五大基石

一个可落地的循环包含五大组件外加一个记忆存储：负责发现与分类的调度自动化、防止并行智能体冲突的 Git worktrees、用于捕获项目知识的技能、让智能体接入真实工具的插件与 MCP 连接器，以及将生产者与检查者分离的子代理。

让我们逐一拆解。

## 基石 1：Worktrees——给并行智能体筑起隔离边界

问题：两个智能体同时修改同一文件，会导致状态损坏。

```bash
# ❌ 危险：两个 Agent 在同一工作目录

agent_1: 修改 src/auth.ts（行 45）

agent_2: 修改 src/auth.ts（行 47）

# 结果：git 冲突，或更糟——静默覆盖
```

```bash
# ✅ 安全：每个 Agent 有隔离的 worktree

git worktree add /tmp/agent-auth-fix feature/fix-auth

git worktree add /tmp/agent-test-fix feature/fix-tests

# Agent 1 在 /tmp/agent-auth-fix 工作

# Agent 2 在 /tmp/agent-test-fix 工作

# 互不干扰，完成后 PR 合并
```

把并行任务隔离到专用目录，使用原生 Git worktrees。在 Claude Code 里，可以传递 --worktree 标志，或让子代理使用 isolation: worktree 配置；runner 会创建一个干净的 checkout 来执行任务，完成后销毁该 worktree。

## 基石 2：Skills 与 CLAUDE.md——消除冷启动问题

问题：在启动自主循环前，必须解决“冷启动”难题。智能体在不同运行之间会遗忘一切，这意味着它们会自信地猜测项目规范，除非你把规范写下来。

解决方案：CLAUDE.md——放在项目根目录的 Markdown 文件，智能体每次启动时都会自动读取。

```markdown
# CLAUDE.md

## 项目概况

这是一个 Next.js 14 + TypeScript + Prisma 的 SaaS 项目。

数据库：PostgreSQL（开发环境：localhost:5432）

## 代码规范

- 所有新文件必须有 TypeScript 类型

- API 路由在 /app/api/ 下，使用 Next.js Route Handlers

- 数据库操作只能通过 /lib/db.ts 的封装函数进行

- 禁止直接 import Prisma client，使用 `import { db } from '@/lib/db'`

## 测试规范

- 单元测试：Vitest，文件命名 *.test.ts

- 运行：`npm test`

- 覆盖率要求：> 80%

## 不允许修改的文件

- /lib/auth.ts（认证逻辑，需人工审查）

- /prisma/schema.prisma（数据库结构变更需 DBA 审批）

- .env*（环境变量）

## 提交规范

格式：`type(scope): description`

例如：`fix(auth): handle expired token refresh`
```

## 基石 3：MCP 服务器——扩展智能体的工具表面

智能体工具工程包含七个平面框架：循环策略、工具表面、上下文、沙箱、多智能体路由、可观测性、模型路由。

MCP（模型上下文协议）正是这个“工具表面”层的标准化实现。一个只能读取文件的智能体是受限的。通过 MCP，你可以让智能体接入：

```json
// .claude/mcp.json

{

  "servers": {

    "github": {

      "command": "npx @modelcontextprotocol/server-github",

      "env": { "GITHUB_TOKEN": "${GITHUB_TOKEN}" }

    },

    "postgres": {

      "command": "npx @modelcontextprotocol/server-postgres",

      "args": ["postgresql://localhost/mydb"]

    },

    "filesystem": {

      "command": "npx @modelcontextprotocol/server-filesystem",

      "args": ["/workspace"]

    }

  }

}
```

现在你的智能体可以：读取 GitHub PR、查询数据库、管理文件——全部在统一的工具接口之下。

## 基石 4：子代理——专业化分工

Claude Code 的子代理是专门处理特定任务类型的专业 Claude 实例。每个实例在独立的上下文窗口中运行，拥有自定义系统提示、受限的工具列表和独立权限。

将旁支任务委托给一个拥有独立上下文窗口、工具和模型的子实例，而非把每次研究都堆进同一个对话。主会话能保持专注于核心工作。

实际的子代理配置：

```markdown
# .claude/agents/code-reviewer.md

---

name: code-reviewer

model: claude-sonnet-4

tools: [read_file, list_directory]

description: "代码审查专家。触发条件：当主 Agent 完成代码修改后请求审查时。"

---

你是一个严格的代码审查 Agent。你只做以下事情：

1. 检查代码是否符合项目规范（参考 CLAUDE.md）

2. 检查是否有明显的安全漏洞

3. 检查测试覆盖率是否充足

你不编写代码，只评判代码。

输出格式：PASS / FAIL，以及具体理由。
```

子代理的成本现实：每个子代理、团队成员、工作流代理和后台会话都从同一计划配额中扣除，十个并行代理会以十倍速度消耗配额。CloudZero 2026 年 5 月的分析估计，单个开发者正常的单会话工作流每天约需 $13，三个并行代理为 $30-40/天，五到十个代理则为 $50-130/天。

## 基石 5：可观测性——让循环变得可见

一个无法观察的循环，跟没有循环没什么两样——你既不知道它在做什么，也不知道问题出在哪里。

```python
import logging

from dataclasses import dataclass

from typing import List

@dataclass

class LoopTelemetry:

    iteration: int

    action_taken: str

    observation: str

    state_hash: str  # 用于检测"原地转圈"

    token_cost: float

    timestamp: str

class ObservableLoop:

    def __init__(self, max_iter=20, budget_usd=5.0):

        self.max_iter = max_iter

        self.budget_usd = budget_usd

        self.telemetry: List[LoopTelemetry] = []

        self.total_cost = 0.0

    def run(self, goal: str):

        for i in range(self.max_iter):

            # 执行一步

            result = self.agent.step(goal)

            # 记录遥测

            t = LoopTelemetry(

                iteration=i,

                action_taken=result.action,

                observation=result.observation,

                state_hash=hash(str(result.state)),

                token_cost=result.cost,

                timestamp=datetime.now().isoformat()

            )

            self.telemetry.append(t)

            self.total_cost += result.cost

            # 检测原地转圈

            if i > 2:

                recent_states = [t.state_hash for t in self.telemetry[-3:]]

                if len(set(recent_states)) == 1:

                    logging.warning(f"🔄 检测到循环停滞（连续 3 步状态相同），中止")

                    break

            # 预算检查
```

if self.total_cost > self.budget_usd:

    logging.warning(f"💰 预算超限（${self.total_cost:.2f}），中止")

    break

# 目标验证

if self.verify_goal(goal, result):

    logging.info(f"✅ 目标达成，共 {i+1} 步，花费 ${self.total_cost:.2f}")

    break

很多团队习惯给 Agent 加上各种钩子：提交前跑 Lint、禁止改动生成文件、分支名必须带 Issue 编号、依赖变动后触发安全扫描、测试前暂停。乍看像 CI 流水线，实则更像反复编辑的循环。

# 第七章：循环工程七大致命陷阱与自救方案

大部分 Agent 循环项目翻车，通常源于四个根本问题：缺乏强制停机条件、目标描述模糊、长对话导致上下文溢出、成本管控缺失。然而实际生产环境里，失效方式远比这更多。

### 致命陷阱 1：无限循环（Infinite Loop）

表现：Agent 空转两小时，账单照单全收，任务毫无进展。

起因：大语言模型本身不具备“停止”的意识。它分不清何时该收手，只觉得继续下去是合理的。

警示案例：Uber 工程师团队在四个月内，用 Claude Code 和 Cursor 把全年 AI 预算花光了，之后被迫给每人每个工具每月设上限 1500 美元。业内有句公认的话：“没护栏，就会出现无限循环，账单远超预算。”

自救方案——设立三道防线：

Python

# 三道防线

MAX_ITERATIONS = 20      # 1. 硬性迭代上限

MAX_BUDGET_USD = 5.0     # 2. 美元预算上限

MAX_STAGNATION = 3       # 3. 连续无进展步骤上限

# 实现

iter, cost, stagnation = 0, 0.0, 0

prev_state = None

while iter < MAX_ITERATIONS and cost < MAX_BUDGET_USD:

    result = agent.step()

    cost += result.token_cost

    iter += 1

    # 无进展检测

    if result.state == prev_state:

        stagnation += 1

        if stagnation >= MAX_STAGNATION:

            break  # 死法3的防御

    else:

        stagnation = 0

    prev_state = result.state

    if verify_goal(result):

        break

### 致命陷阱 2：目标漂移（Goal Drift）

表现：你本只想让它修复登录 Bug，结果它把整个鉴权体系都重构了一遍。

起因：目标定义太模糊，Agent 会凭自身理解去定义什么叫“更好”。

自救方案：目标里必须明确“不能做什么”：

Bash

/goal 修复 auth.ts 第 127 行的 null reference 错误，

      单元测试全部通过，

      不得修改任何其他文件，

      不得重构或重命名任何函数

### 致命陷阱 3：上下文溢出（Context Overflow）

表现：长时间会话后，Agent 开始“忘记”早期指令，前后改动相互矛盾。

起因：上下文窗口有限，长会话中早期信息会被逐步压缩或丢弃。你让它去检查认证管道，窗口已经膨胀到 70%，再过两轮提示，它就会自动压缩历史，思路也随之丢失。引入子代理，正是为了解决这个问题。

自救方案——Ralph Loop 策略：每次迭代都用全新上下文：

Python

# Ralph Loop 策略：每次迭代用新鲜上下文

def ralph_loop(spec_file, max_iter=20):

    for i in range(max_iter):

        # 每次都是全新的 Agent 实例

        agent = create_fresh_agent()

        # 上下文来自外部状态文件，不是对话历史

        context = load_external_state("loop_state.json")

        result = agent.run(

            spec=open(spec_file).read(),

            context=context

        )

        # 把进度保存到外部状态，而不是对话中

        save_external_state("loop_state.json", result.progress)

        if result.complete:

            break

### 致命陷阱 4：自我认同偏差（Self-Grading Bias）

表现：Agent 汇报“任务已完成”，可实际问题根本没解。

起因：单个模型实例自带确认偏差，它乐意给自己的作业打高分，却挖不出自家 Bug。

自救方案：采用 Maker-Checker 分离机制，或引入外部验证：

Python

# 永远不要用同一个模型验证自己的工作

# ❌ 错误

result = agent.run(task)

verdict = agent.run(f"你刚才的工作做得对吗？{result}")  # 必然说"对"

# ✅ 正确

result = maker_agent.run(task)

verdict = subprocess.run(["npm", "test"])  # 机械验证

# 或

verdict = checker_agent.run(f"独立验证：{result}")  # 不同模型

### 致命陷阱 5：子代理递归爆炸（Sub-agent Recursion Explosion）

表现：主 Agent 孵化子代理，子代理又继续孵化，形成失控的树状结构。

最危险的是子—子代理递归：子 Agent 在没有硬性上限时，会不断生出更多 Agent。

自救方案：在每个子代理的系统提示词里，明确写死行为边界：

Python

# 在每个子代理 prompt 中明确声明

system_prompt = """

你是一个专业的测试修复子代理。

规则：

- 你只能修复你被分配的一个测试文件

- 你不能派生任何子代理

- 最多尝试 5 次，然后报告失败原因

- 超过 10 分钟自动中止

"""

### 致命陷阱 6：静默失败（Silent Failure）

表现：循环看似正常退出，实际却没做任何事，或者做错了，你却浑然不知。

起因：沉默不等于成功。没有护栏时，Agent 默认会继续执行，甚至错误地认为自己成功了。

自救方案：强制要求结构化输出：

Python

from pydantic import BaseModel

class LoopResult(BaseModel):

    status: Literal["success", "failure", "partial"]

    completed_tasks: List[str]

    failed_tasks: List[str]

    evidence: str  # 必须提供可验证的证据

    next_steps: List[str]

# Agent 必须按此格式输出，否则视为失败

result = agent.run_structured(task, output_schema=LoopResult)

assert result.evidence != "", "拒绝没有证据的'成功'"

### 致命陷阱 7：权限蔓延（Permission Creep）

表现：Agent 擅自访问生产数据库，或不小心把代码推送到 main 分支。

安全问题必须直白点：无人看管的循环，也是无人看管地犯错的循环。

自救方案：遵循最小权限原则：

JSON

// .claude/agents/bug-fixer.json

{

  "tools": [

    "read_file",

    "write_file",     // 只能写，不能删

    "run_bash"        // 只能运行 npm test，不能 git push

  ],

  "permissions": {

    "allow": ["src/**", "tests/**"],

    "deny": [".env*", "prisma/**", ".git/**"]

  },

  "bash_allowlist": ["npm test", "npm run lint", "tsc --noEmit"]

}

# 第八章：成本真相——数字不会撒谎

Loop Engineering 最大的隐患之一是成本。多轮、多 Agent 的运行会把费用指数级放大。

## 8.1 单 Agent 与多 Agent 的成本差异

每个子代理都从同一配额池中扣费，因此十个并行代理的消耗速度是单个的十倍。粗略估算：普通单会话工作流每天约 13 美元；三个并行代理每天 30–40 美元；五到十个代理每天 50–130 美元。

## 8.2 成本估算的心智模型

想要掌控预算，先得心里有数。下面以 Claude Opus 为例，列出常见操作的大致花费：

text

基础成本估算（以 Claude Opus 为例）：

- 单次简单提示：$0.01-0.05

- 一个 ReAct 循环（20 步）：$0.5-2.0

- 一个带 Reflexion 的循环（5 次尝试）：$2.0-8.0

- 一个 /goal 运行（30 轮）：$3.0-15.0

- 并行 5 个 /goal 循环：$15-75

月度成本场景：

- 轻度使用（每天 2-3 次循环）：每月 50-150 美元

- 中度使用（每天 5-10 次循环）：每月 200-500 美元

- 重度使用（Uber 级别）：每月可能超过 1000 美元

## 8.3 成本控制的四道防线

若想防止账单失控，可在代码层面设置四道防线：

Python

class BudgetedLoop:

    def __init__(self):

        self.daily_budget = 10.0      # 每日预算 $10

        self.loop_budget = 2.0        # 单次循环预算 $2

        self.alert_threshold = 0.8    # 80% 时预警

    def pre_flight_check(self):

        """运行前估算成本"""

        estimated = self.estimate_cost()

        if estimated > self.loop_budget:

            raise BudgetException(f"预估成本 ${estimated} 超过预算 ${self.loop_budget}")

    def on_each_step(self, cost):

        """每步检查"""

        self.spent += cost

        if self.spent > self.loop_budget * self.alert_threshold:

            logging.warning(f"⚠️ 已用 {self.spent/self.loop_budget*100:.0f}% 预算")

        if self.spent > self.loop_budget:

            raise BudgetExceededException("预算耗尽，中止循环")

    def use_model_routing(self, task_complexity):

        """根据任务复杂度选择模型"""

        if task_complexity == "simple":

            return "claude-haiku-3"    # 最便宜

        elif task_complexity == "medium":

            return "claude-sonnet-4"   # 平衡

        else:

            return "claude-opus-4"     # 最强但最贵

# 第九章：多 Agent 编排——循环工程的进阶形态

单 Agent 循环只是入门。真正强大的系统是多 Agent 编排循环。

### 9.1 单 Agent 为何天然有上限？

单 Agent 的 ralph 模式已成过去，多 Agent 监督才是新台阶。单 Agent 的根本限制有三点：上下文窗口天生是线性的，无法实现真正并行；认知边界存在，同一个 Agent 既当专家又当裁判很难做到；存在故障单点，一旦这个 Agent 崩溃，整个任务就会夭折。

### 9.2 多 Agent 编排的基本形态

多 Agent 编排的核心结构可简化为：

text

                    ┌─────────────────┐

                    │  Orchestrator   │

                    │  (任务分解/路由) │

                    └────────┬────────┘

              ┌──────────────┼──────────────┐

              ▼              ▼              ▼

    ┌──────────────┐ ┌──────────────┐ ┌──────────────┐

    │ Worker A     │ │ Worker B     │ │ Worker C     │

    │ (后端修复)   │ │ (前端修复)   │ │ (测试生成)   │

    │ worktree: A  │ │ worktree: B  │ │ worktree: C  │

    └──────┬───────┘ └──────┬───────┘ └──────┬───────┘

           │                │                │

           └────────────────┼────────────────┘

                            ▼

                  ┌──────────────────┐

                  │ Checker/Verifier │

                  │ (独立验证所有结果)│

                  └──────────────────┘

所有路由都由编排器显式分配，Worker 分头处理，最后由独立验证者收口。

### 9.3 用 LangGraph 实现多 Agent 编排

生产环境中，Agent 不应直接互相调用，所有路由必须显式声明。LangGraph 负责流程控制，CrewAI 负责思考逻辑，二者分工至关重要。

Python

from langgraph.graph import StateGraph, END

from typing import TypedDict, List

class OrchestratorState(TypedDict):

    task: str

    subtasks: List[str]

    results: dict

    final_result: str

    verified: bool

# 定义节点

def decompose(state):

    """分解任务为并行子任务"""

    subtasks = orchestrator_llm.invoke(f"将任务分解为独立子任务：{state['task']}")

    return {"subtasks": subtasks.list}

def execute_parallel(state):

    """并行执行所有子任务"""

    with ThreadPoolExecutor() as executor:

        futures = {

            task: executor.submit(worker_agent.run, task)

            for task in state['subtasks']

        }

        results = {task: future.result() for task, future in futures.items()}

    return {"results": results}

def verify(state):

    """独立验证所有结果"""

    # 重要：使用不同于 worker 的模型

    verdict = checker_llm.invoke(

        f"独立验证以下结果是否满足原始目标：\n"

        f"目标：{state['task']}\n"

        f"结果：{state['results']}"

    )

    return {"verified": verdict.passes, "final_result": verdict.summary}

def route_after_verify(state):

    if state['verified']:

        return END

    else:

        return "decompose"  # 失败则重新分解任务

# 构建图

graph = StateGraph(OrchestratorState)

graph.add_node("decompose", decompose)

graph.add_node("execute", execute_parallel)

graph.add_node("verify", verify)

graph.set_entry_point("decompose")

```python
graph.add_edge("decompose", "execute")

graph.add_edge("execute", "verify")

graph.add_conditional_edges("verify", route_after_verify)

app = graph.compile()
```

## 9.4 多智能体编排的核心准则

大多数任务根本用不上五个智能体。先只设一个主控 Agent，只有在上下文隔离能带来实际收益时，再引入专家节点。一个务实的重构团队配置：主控 Agent 负责规划与集成，外加一两个执行子 Agent（后端或前端），再配一个测试子 Agent 和一个审查子 Agent。重点在于消除瓶颈，而不是让流程看起来花哨。

## 第十章：零起点快速入门——实战路径

### S1：先搞透循环的本质

#### Day 1：细读基础奠基论文

花时间深入研读那些奠定基础的学术论文。

#### D2：用 LangChain 跑通你的首个 ReAct 智能体

下面这段是最小 ReAct Agent 的完整示例：

```python
# 最小 ReAct Agent

pip install langchain langchain-anthropic

from langchain_anthropic import ChatAnthropic

from langchain.agents import create_react_agent, AgentExecutor

from langchain.tools import tool

@tool

def run_tests() -> str:

    """运行项目测试，返回结果"""

    import subprocess

    result = subprocess.run(["npm", "test"], capture_output=True, text=True)

    return result.stdout + result.stderr

@tool

def read_file(path: str) -> str:

    """读取文件内容"""

    return open(path).read()

llm = ChatAnthropic(model="claude-sonnet-4-5")

agent = create_react_agent(llm, [run_tests, read_file], prompt)

executor = AgentExecutor(agent=agent, tools=[run_tests, read_file], max_iterations=10)

result = executor.invoke({"input": "找出测试失败的原因并修复"})
```

#### D3：旁观循环运行，不要插手

启动智能体，跟踪它完整的思考-行动-观察环节，重点记录：

哪些决策是明智的？

在哪里出现了卡顿？

哪里明明该收尾却迟迟未止？

这种亲自观察的收获，远超任何教程。

### S2：植入反思机制与安全护栏

#### D1：构建反思回路

下面是反思回路的参考实现：

```python

def reflexion_loop(task: str, max_attempts: int = 5):

    memory = []

    for attempt in range(max_attempts):

        # 将历史教训拼接进上下文

        context = "\n".join([f"教训 {i+1}: {lesson}" for i, lesson in enumerate(memory)])

        # 运行一次 ReAct

        result = react_agent.run(task, additional_context=context)

        if verify(result):

            print(f"✅ 第 {attempt+1} 次尝试成功")

            return result

        # 自我复盘

        critique = llm.invoke(f"""

        任务：{task}

        这次尝试的产出：{result}

        请分析：本次失败的原因是什么？下次应当做出哪些调整？

        提炼一条具体、可执行的教训（不超过 50 字）。

        """)

        memory.append(critique.content)

        print(f"📝 第 {attempt+1} 次失败，教训：{critique.content}")

    return None
```

#### D2：编写首个 CLAUDE.md

为你手头的某个项目写 CLAUDE.md，内容要涵盖：

项目技术栈

代码规范

禁止修改的文件列表

测试执行方式

#### D3：架设三道防线

落实三层防护：迭代次数上限、预算上限、停滞检测（可参考第七章示例代码）。

### S3：原生工具上手实践

#### D1：Claude Code /goal 快速入门

安装并初始化 Claude Code：

```bash

# 安装

npm install -g @anthropic-ai/claude-code

# 基础 /goal 实验

cd your-project

claude

# 在 Claude Code 中：

/goal 修复 src/utils.ts 中的所有 TypeScript 类型错误，tsc --noEmit 返回退出码 0，最多 15 轮
```

观察重点：

它如何验证目标是否达成？

它在什么时机自行判定“已完成”？

Stop Hook 是否被触发？

#### D2：尝试 /loop 指令

在 Claude Code 中尝试 /loop：

```bash

# 在 Claude Code 中尝试

/loop 每 30 分钟检查一次 CI 状态，如果有失败，尝试修复

# 或：

/loop babysit my open PRs
```

#### D3：配置首个子代理

参照第六章“基石 4”的配置，新建一个 code-reviewer.md 子代理，并在实际任务中投入使用。

### S4：多智能体体系实战演习

#### D1：搭建 Maker-Checker 闭环

挑选一项你经常重复的工作（比如编写单元测试），搭建完整的 Maker-Checker 机制：

Maker Agent 生成测试用例

Checker Agent 负责评审

未通过则由 Maker 修改

重复上述过程，直到 Checker 同意或达到设定上限

#### D2：用 Worktree 做环境隔离

当需要同时推进两个任务时，使用独立 worktree 隔离，完成后再合并结果。

#### D3：规划首个自动化循环

选定一项你目前仍在手动处理的重复性工作（PR 检查、依赖更新、测试修复等），将其自动化为每日运行的 /loop。

### 里程碑自查清单

```text

□ 第一周：能够用代码讲清 ReAct 循环的每一个环节

□ 第一周：跑过不少于 3 个 ReAct Agent 实验

□ 第二周：完成自带 Reflexion 的循环构建

□ 第二周：个人项目拥有完整的 CLAUDE.md

□ 第二周：部署三层防护机制

□ 第三周：利用 /goal 完成一项实际任务

□ 第三周：利用 /loop 把一项重复工作自动化

□ 第三周：设置并启用一个子代理

□ 第四周：搭建完整的 Maker-Checker 系统

□ 第四周：拥有一个每日定时运行的 Loop

```

## 第十一章：未来展望——Loop Engineering 之后是什么

### 11.1 现阶段：Loop Engineering 步入成熟期（2026）

在 Agent AI 赛道里拿到最大红利的开发者，通常不是提示词玩得最花的，而是那些懂得设计边界分明、能稳定交付的循环系统的人——他们在 Loop Engineering 变成主流前，早已开始钻研。

### 11.2 近期方向：Swarm Engineering（2026 年下半年至 2027 年）

2026 年 6 月的一次讨论中，有人感叹：“ralph/goal 循环的时代已经过去，那套打法已过时。现在的方向是某种……”

这句话没能说完，但方向已经非常清晰：从单个循环的编排，转向“循环的循环”——多个 Agent 系统相互协调，形成 Swarm（蜂群）式架构。

Swarm Engineering 的特征预测：

动态角色分配：智能体不再锁定固定身份，而是按任务需要，在 Maker 与 Checker 之间灵活切换

去中心化编排：不再依赖中央调度器，智能体之间直接点对点协商

跨会话持久记忆：实现真正的组织级 AI 记忆，不再局限于单次对话

### 11.3 从业者该如何应对

```text

2022-2024：写好提示词 = 核心竞争力

2025：懂 Context Engineering = 差异化优势

2026：会 Loop Engineering = 必备技能

2027：掌握 Swarm Engineering = 下一个差异化优势

职能转变预测：

```

### 11.4 长期不会过时的内容

Loop Engineering 并非“AI 取代开发者”的叙事。真实的软件项目里，始终存在隐藏约束、不稳定的测试、遗留代码规范、部署规则、产品权衡以及需求不完整等问题。

这些模糊地带、权衡抉择和业务理解——依然需要人类来把关。

Loop Engineering 改变的是你的时间投入方式：从亲手执行每一个步骤，转向设计执行每一个步骤的系统。

### 结语：当下该做什么

先从 ReAct 起步。需要自我纠错时，再加入 Reflexion。面对长时间运行、触及上下文极限的任务，使用 Ralph Loop 或 /goal。运行前务必明确目标。在构建复杂系统之前，先把护栏立好。

Loop Engineering 本质上是一场设计层级的转变：从“亲自干活”，变成“管理干活的系统”。历史上这种转变反复出现——从手工作坊到流水线，从手写代码到 CI/CD，现在则是从手动提示到自治循环。

每一次转变，那些最先搞懂新层级的人，都获得了不成比例的杠杆。

现在是 2026 年 6 月。你手头有一个很小的时间窗口，可以在这个技能尚且稀缺之时掌握它。

### 参考资料

本文撰写于 2026 年 6 月。所有工具版本与功能请以官方最新文档为准。欢迎转发给你认为值得知道这件事的工程师朋友。