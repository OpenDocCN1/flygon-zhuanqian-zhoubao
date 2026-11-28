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