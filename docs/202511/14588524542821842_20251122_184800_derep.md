# Antigravity 实测：谷歌新一代 AI 编程 IDE，Gemini 3 与 Claude 4.5 限时免费

最近 AI 圈被 Gemini 3 占据头条，但随之推出的 Antigravity 却容易被冷落。我是XXX，40 岁，专注智能体开发与 AI 编程。今天带大家拆解谷歌这款宣称能重塑编程体验的新 IDE。

如果把 Gemini 3 看作大脑，Antigravity 更像能动手执行的躯干。它不只是编辑器，而是谷歌为“智能体开发时代”打造的下一代 AI 代理式开发平台。AI 在这里不再只吐出代码片段，而是能像真人程序员一样，自主操控终端、浏览网页、管理文件。

下面我将快速带你了解 Antigravity，并重点攻克大家最头疼的登录问题，完成从安装到实战的全过程。

## 一、Antigravity 是什么？核心看点

Antigravity 是 Google 推出的全新 AI 代理式开发平台。它和传统的 VS Code 不同之处在于，AI Agent 被独立封装，能够直接操作编辑器、终端和浏览器。

该平台定位于即将到来的“Agent 开发时代”，与最新的 Gemini 3 深度集成，同时兼容 Claude、GPT-OSS 等第三方模型。目前已在 Windows、macOS、Linux 上开放公开预览，且可免费使用。

主要亮点包括：

- **以智能体为核心的架构**：不只是代码补全，内置独立 Agent 面板，能够像资深开发者一样拆解任务、运行终端指令、操作文件。
- **原生浏览器交互**：不需要安装 Chrome DevTools MCP 之类的插件，浏览器已直接内置在 IDE 里。Agent 可以在开发器内部打开网页、滚动阅读论文甚至截图，实现端到端的网页操作。
- **多模型免费窗口**：主打 Gemini 3 Pro 和 Claude 4.5 Sonnet 两大顶级模型。公开预览期间，这些模型目前都是免费的。
- **双模式开发**：提供 Planning（规划模式）和 Fast（快速模式）。默认的规划模式适合复杂任务，Agent 会先进行调研、再拆解任务，最后才执行。
- **可验证交付物（Artifacts）**：类似 Claude 的 Artifacts，能输出可视化的交付成果，方便开发者直接 Review 和反馈。

## 二、安装与登录问题排查

**获取与安装**

访问官网 https://antigravity.google/download，下载对应系统（Windows/macOS/Linux）的安装包。网络上必须开启全局代理，建议使用 TUN 模式，确保 IDE 流量全部走代理。

安装本身很简单，下载后直接运行即可。真正麻烦的是登录：使用 Google 账号登录后，页面无法跳回 IDE，一直卡在“设置账号信息”界面。

**登录受阻如何破**

遇到这种情况，不要纠结旧账号。最稳妥的办法是注册一个新的 Google 账号，步骤如下：

1. 开启网络工具，节点选择美国（US），并开启全局/TUN 模式。
2. 在浏览器里注册新的 Google 账号。
4. 这样注册的新号通常能自动识别环境，无需强制手机验证即可成功。

用这个新账号在 Antigravity 里登录，之前卡住的界面会立刻通过，顺利进入开发器。

提示：Antigravity 主要面向非 Workspace 用户或特定地区用户，美区环境下的新个人账号通常能完美绕过限制。

## 三、基础设置详细教程

Antigravity 的设置分两部分：一部分是 IDE 本身的偏好设置，和 VS Code 差不多，包括编辑器、工作台、窗口等，可按个人喜好调整（比如我习惯深色背景，全部设为 dark 模式）。

另一部分是 Antigravity Agent 的设置，点击右上角“Open Agent Manager”进入，涉及 Agent、浏览器、编辑器等模型交互选项，例如文件编辑权限、Agent 交付物是否需要人工审核、终端命令是否自动执行等。

进入 IDE 后，为了更符合中文开发者习惯，建议做以下配置：

**把界面改成中文**

Antigravity 基于 VS Code 二次开发，设置逻辑相同：

- 按 Ctrl+Shift+P 调出命令面板。
- 输入 Configure Display Language。
- 选择中文（简体）。若没有选项，去左侧插件市场搜索“Chinese”插件安装，然后重启。

**强制 Agent 用中文回答**

默认情况下，Gemini 和 Claude 即使你用中文提问，也可能回复英文。可通过全局规则（Rules）来约束：

- 在 IDE 右上角找到 Customizations 图标。
- 添加全局 Rules，会打开一个名为 GEMINI.md 的配置文件。
- 在文件里写入以下规约：

> **基本准则**
> 
> - 保持简单：遵循 KISS 原则，喜欢简洁可维护，反对过度设计。
> - 深度剖析：基于第一性原理分析问题，擅长借助工具提高效率。
> - 实事求是：以事实为最高标准，如有错误请直言不讳，助我进步，务实重于教条。
> 
> **工作流程**
> 
> - 循序渐进：多轮对话迭代，明确并落实需求。设计或编码前，务必完成前期调研并搞清疑点。
> - 结构化步骤：严格按“构思方案 → 提交审核 → 拆解为具体任务”执行。
> 
> **语言规定**
> 
> - 所有回复、思考过程和任务清单，一律使用中文。
> - 固定指令：`Implementation Plan, Task List and Thought in Chinese`

设置完成后，Agent 的思考过程和代码解释都会变成中文。

**切换扩展市场到 VS Code 官方 Marketplace**

改完后，扩展搜索和安装就等同于 VS Code 官方 Marketplace，后续安装 AMP、GitHub Theme、VS Code Icon 等扩展都按此操作。

步骤：

a. 主菜单中 Settings -> Antigravity Settings -> Editor，找到以下两项，把 URL 改成 VS Code 地址。

b. Marketplace Item URL 输入：https://marketplace.visualstudio.com/items

c. Marketplace Gallery URL 输入：https://marketplace.visualstudio.com/_apis/public/gallery

**配置 MCP 工具**

Antigravity 支持 MCP（Model Context Protocol），可扩展 Agent 能力。

在 Manage MCP servers 界面，可添加 GitHub、Paypal 等工具，或自定义 MCP 服务，让 AI 能读取更多外部上下文。

## 四、实验案例：Antigravity 能干什么

Antigravity 引入了一套标准的工程化流程。当你提出需求（比如“帮我写个 HTML 转 PPT 的工具”），它不会急着写代码，而是像经验丰富的高级工程师，先甩给你一个任务列表：

- 调研与设计：自动生成 design.md 和 requirements.md。
- 实施计划：生成 implementation_plan.md。
- 执行编码：按计划开始动手。

在这个过程中，你可以像 Review 同事文档一样，直接在它的计划书上批注。这种“基于文档的沟通”（Document-driven），比基于对话的沟通（Chat-driven），上下文稳定性高出不止一个量级。

**测试案例：复刻一个 ChatGPT 页面**

帮我复刻一个 ChatGPT 官网页面：https://chatgpt.com/

## 五、总结

目前 Antigravity 处于公开预览阶段，核心的 Gemini 3 Pro 和 Claude 4.5 Sonnet 模型均可免费使用，这无疑是当下最大的红利。虽然存在“锁区”导致的登录门槛，但只要按本文提供的“美区新号 + 全局网络”方案，就能轻松绕过限制，体验丝滑的开发流程。

趁着收费前，建议大家赶紧下载配置，亲自感受一下谷歌这款“反重力”神器的魅力。

详细配置步骤和截图，请移步飞书文档：

https://dt22es3zm0.feishu.cn/wiki/OvzIwPSCaioYTukyj64cknHtnod?from=from_copylink