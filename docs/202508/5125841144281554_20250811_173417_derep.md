# 12个Claude Code进阶玩法：让AI从“会回答”走向“能交付”

> 原作者：瓜子给你快点啃

> 原文入口：https://wx.zsxq.com/dweb2/index/topic_detail/5125841144281554

![img\_v3\_02p1\_3f8deca0-b177-480b-a15f-91bd1a5d40dg.jpg](img/6bdf9cb8a7bdb7e19d83d2ea6cb196ef.png)

**类型一：多智能体编队（Multi-Agent Orchestration）**

**底层思路：** 把复杂任务拆成多个AI角色，让它们分工、协作，甚至互相挑错，从而完成单体模型很难单独搞定的工作。

1. **OODA小队：观察 → 判断 → 决策 → 行动**

**\- 它能解决什么？** 建立四个子代理，分别承担“观察”“定位”“决策”“行动”职责，并行推进复杂任务，最后交给主代理做汇总。

**\- 为什么有效**：每个角色只专注一类工作，例如收集信息、建立模型、做判断或执行落地，上下文更清爽；用一点时间成本换取更稳的结果。

**\- 示例参考**：

```

```

**原帖与 .md 示例仓库：**

**[https://www.reddit.com/r/ClaudeAI/comments/1m8yt48/claude\_code\_now\_supports\_subagents\_so\_i\_tried/](https://www.reddit.com/r/ClaudeAI/comments/1m8yt48/claude_code_now_supports_subagents_so_i_tried/)**

2. **“挑刺者 + 执行者”组合**

*   **它是干嘛的？** 一个子代理专门扮演质疑者，负责找问题、提反对意见，并识别代码里的可疑内容；另一个子代理则专心把功能做出来。

*   **核心价值**：相当于给实现过程加一道复核工序，适合多人协作或多代理共同验收。

*   **示例参考（概念提示词）**：

```

```

**参考来源：**

*   **讨论帖中的首条建议**： **[https://www.reddit.com/r/ClaudeAI/comments/1mdyc60/whats\_your\_best\_way\_to\_use\_subagents\_in\_claude/](https://www.reddit.com/r/ClaudeAI/comments/1mdyc60/whats_your_best_way_to_use_subagents_in_claude/)**

*   代码示例： **[GitHub - darcyegb/ClaudeCodeAgents: A set of useful QA agents for Claude Code.](https://github.com/darcyegb/ClaudeCodeAgents)**

3. **规格与实现双角色：规格守门员 + 严格施工员**

**\- 适用场景**：一个子代理像产品经理，只维护需求规格文档；另一个子代理像开发，严格按文档落地。

**\- 关键机制**：形成“写规格 → 做实现 → 再回到规格校验”的循环，并把需求追踪写进文档和任务拆解里。

**\- 示例参考**（开源仓库自带四组命令）：

```

```

**原帖与开源实现：**

*   **[https://www.reddit.com/r/ClaudeCode/comments/1meoqqz/specdriven\_development\_inside\_claude\_code\_with/](https://www.reddit.com/r/ClaudeCode/comments/1meoqqz/specdriven_development_inside_claude_code_with/)**

*   **[GitHub - pdoronila/cc-sdd: Spec Driven Development Workflow inside Claude-Code](https://github.com/pdoronila/cc-sdd)**

**类型二：结构化流程（Structured Workflow）**

**核心要点：** 给复杂开发过程建立一套清楚、可复用、自动执行的 SOP，让项目推进更像一条标准流水线。

4. **“规划 - 任务 - 收尾”命令链（plan-mode + 四个 /slash）**

*   **它做什么？** 在 Claude Code 中搭一套项目管理命令流，把大项目拆成“先规划，再列任务，然后执行，最后收尾”的闭环。

*   **带来什么改变？** 减少AI随意发挥，让复杂开发过程更有秩序，每一步都能追溯。还可以搭配 Git Hooks 做自动检查，未满足规划要求的代码直接拦下。

*   **实现逻辑**：借助 plan-mode 和自定义斜杠命令，先让AI生成规划文件（[plan.md](http://plan.md)），再产出任务清单 [tasks.md](http://tasks.md)，随后逐项推进，最后做总结、核对 git 改动并提交。

**示例参考**（四个命令的最小版本）：

```

```

**原帖（含命令体与 Hook 示范）：**

**[https://www.reddit.com/r/ClaudeAI/comments/1m7zlot/how\_planmode\_and\_four\_slash\_commands\_turned/](https://www.reddit.com/r/ClaudeAI/comments/1m7zlot/how_planmode_and_four_slash_commands_turned/)**

5. **Figma 转前端：MCP 连接设计稿，尽量贴近原稿**

**\- 用途**：在 Claude Code 中读取 Figma 设计内容，提取组件并生成页面代码（HTML/CSS/JS 或指定框架），实现接近像素级还原，让前端外包流程更自动。

**\- 工作原理**：通过 MCP 将 Figma 变为可调用的工具，Claude Code 获取 frame/layer 等设计对象，再按预设技术栈输出代码。

**示例参考**（建议在项目目录中运行，避免污染全局环境）：

```

```

**参考原文：**

**[https://www.reddit.com/r/mcp/comments/1luomse/its\_been\_nice\_knowing\_you\_frontend\_devs\_claude/](https://www.reddit.com/r/mcp/comments/1luomse/its_been_nice_knowing_you_frontend_devs_claude/)**

6. **让 Claude Code 产出 HTML 幻灯片**

*   **做什么用的？** 让模型直接生成基于 HTML 的演示页，例如 Reveal.js 或 Marp，快速完成技术分享、产品讲解。

*   **怎么实现？** AI读取 Markdown 的结构，再转换成对应幻灯片框架需要的 HTML 结构和样式。

**示例参考**：

```

```

**原文链接：[https://x.com/LinearUncle/status/1951081509890433407](https://x.com/LinearUncle/status/1951081509890433407)**

**类型三：能力边界外扩（Limitless Capability Expansion）**

**核心理念：** 突破 Claude Code 本地运行环境的限制，借助 MCP（Module Communication Protocol）等机制，连接外部工具、服务和数据，让可用能力持续扩展。

7. **远程接入 Zapier / Workato 自动化平台**

*   **这是什么玩法？** 让 Claude Code 通过远程 MCP 服务器，直接调用 Zapier、Workato 等自动化工具。

*   **价值在哪？** 🤯 你可以直接用自然语言说：“把这个GitHub issue同步到Jira，并在Slack里通知产品经理。” 只要接入成功，Zapier背后8000多个SaaS应用都可能成为 Claude Code 可调用能力。

*   **执行路径**：Claude Code 把指令发给远程 Zapier MCP 服务器，服务器再把自然语言转成 Zapier 工作流并执行。

*   **示例参考：**

```

```

*   **原文链接：[https://docs.anthropic.com/en/docs/agents-and-tools/remote-mcp-servers](https://docs.anthropic.com/en/docs/agents-and-tools/remote-mcp-servers)**

8. **直接套用职业级命令与插件：CCPlugins**

*   **它是什么？** 社区整理出来的一套实践清单和插件集合。

*   **为什么值得用？** 不用重复造轮子。里面有现成的命令、组织方式和插件，能帮你省下每周不少重复操作时间。

**示例参考**：

```

```

*   **原文链接：**

    *   经验贴： **[https://x.com/iannuttall/status/1949793422425915606](https://x.com/iannuttall/status/1949793422425915606)**

    *   插件库： **[GitHub - brennercruvinel/CCPlugins: Best Claude Code framework that actually save time. Built by a d](https://github.com/brennercruvinel/CCPlugins)**

9. **Playwright 配合 Cookie 记忆，减少重复登录**

*   **它是干嘛的？** 把浏览器自动化工具 Playwright 和 Claude Code 结合，让模型能操作浏览器完成复杂任务；再借助 Cookie 注入，省去重复登录。

*   **能带来什么？** 适合做端到端 Web 自动化测试、数据抓取、表单填写等。免登录技巧能明显提升重复任务的执行效率。

*   **原理是什么？** Claude Code 编写并运行 Playwright 脚本；Cookie 方案是在第一次手动登录后保存浏览器 Cookie，后续脚本直接加载，从而保持登录状态。

**示例参考**：

```

```

**示例参考（Playwright 脚本中的关键片段）：**

```

```

*   **原文链接：[https://x.com/nsthorat/status/1940423904138519010](https://x.com/nsthorat/status/1940423904138519010)**

10. **用 YouTube Scraper 做选题雷达（Google API）**

*   **它解决什么问题？** 让 Claude Code 借助 Google API 编写 YouTube 数据抓取器，批量获取某个频道的视频标题、简介、评论数等信息，用于竞品分析或内容洞察。

*   **实现方式**：通过 Google API 官方 SDK 完成授权后，用代码请求 YouTube Data API，拿到结构化的频道与视频数据。

**示例参考**（在 Claude 会话中一次完成）：

```

```

**原文链接：[https://x.com/moritzkremb/status/1950890353378070942](https://x.com/moritzkremb/status/1950890353378070942)**

**类型四：开发者体验升级（Developer Experience Enhancement）**

**关注点：** 不只让AI更强，也让人用得更顺。通过工具与技巧优化操作体验、提升效率、控制成本，让 Claude Code 的使用过程更舒服、更可控。

11. **“让CC给自己做一个GUI”**

*   **这是什么操作？** 一种“套娃”式玩法：让 Claude Code 给自己生成一个 VS Code 扩展，用图形界面来操作自己。

*   **意义在哪？** 这很能体现 Claude Code 的能力上限：它不仅能写业务代码，也能写工具代码，甚至可以参与“自我增强”。从此不一定只靠终端，也能进入有界面的 Agent 使用方式。

*   **实现逻辑**：你用自然语言描述想要什么样的 VS Code 扩展、需要哪些按钮，它就会生成 package.json、extension.ts 等所需文件。

**示例参考（指令）**：

```

```

**原文链接： [https://www.reddit.com/r/ClaudeAI/comments/1lemauo/no\_more\_terminal\_just\_used\_claude\_code\_to\_create/](https://www.reddit.com/r/ClaudeAI/comments/1lemauo/no_more_terminal_just_used_claude_code_to_create/)**

12. **成本及性能观察**

*   **它能做什么？** 开启 Claude Code 内置的 OpenTelemetry (OTel) 监控，或者安装社区的 ccusage 面板，实时查看AI任务消耗和产出情况。

*   **为什么重要？** 当你大量使用 Agent 时，成本和性能会直接影响体验。这个方式让你像专业运维一样，用数据来管理AI资源，避免月底面对意外账单。

*   **背后逻辑**：Claude Code 运行时会产生用量和性能指标，OTel 或 ccusage 可以将其可视化，变成容易理解的看板。

```

```

**原文链接：** **[https://docs.anthropic.com/en/docs/claude-code/monitoring-usage](https://docs.anthropic.com/en/docs/claude-code/monitoring-usage)**

我的判断很直接：**Claude Code 最重要的优势，不是给出更漂亮的答案，而是成为一套更稳定的交付体系。**