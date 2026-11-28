# 想省钱用 Claude Code？国产模型替代方案来了（附全流程）

很多人都在夸 Claude Code 是目前体验最棒的 AI 编程助手，用过的人都觉得很惊艳。再加上 AnyCode 这个图形化界面的出现，操作起来更顺手了。

不过问题来了：公司之前给每人每月 100 美元的额度，后来统一收回到网页端管理。那如果还想在 AnyCode 里继续用 Claude Code，该怎么办？

我搜了一圈，大多数方法对普通人来说门槛太高。绕不过去的两个门槛：一是得有网络条件，二是得掏钱买 Claude 模型。官方最便宜的 Pro 版虽然性价比不错，但一个月也要 20 美元。

反复试下来，我找到了一条更亲民的路子：继续用 Claude Code 这个工具，但把底层模型换成国内的。在国产模型里，MiniMax 测试后我觉得最划算——一个月 20 元，对于普通用户来说绰绰有余，除非你要写极其复杂的程序或做深度分析。

下面把完整操作流程分享给大家，建议收藏，一步步来。

## 第一步：安装 AnyCode

Any Code 是专门为 AI 编程工作流设计的桌面应用，兼容 Claude Code CLI、OpenAI Codex 和 Google Gemini CLI 三大引擎。它集成了项目管理、会话控制、成本追踪、智能翻译和高级扩展功能，通过可视化界面和多引擎架构，让 AI 辅助开发更高效。

### 为什么选 Any Code？

- 三引擎架构：Claude Code、OpenAI Codex、Google Gemini 一键切换，无缝集成
- 会话管理：多标签页、历史记录、实时流式输出、多引擎统一管理
- 成本追踪：多模型定价、Token 统计、使用分析仪表盘、成本优化建议
- 扩展系统：MCP 集成、Hooks 自动化、Claude 扩展管理、自定义工具
- 智能翻译：中英文透明翻译、渐进式翻译、翻译缓存、8 种内容提取策略
- 自动上下文管理：智能监控、自动压缩、Token 优化、压缩历史管理
- 开发者友好：Git 集成、代码上下文搜索、Slash 命令、多项目管理
- 现代化 UI/UX：深色/浅色主题、流畅动画、响应式设计、国际化支持

### AnyCode 安装

开源仓库地址：https://github.com/anyme123/Any-code

我司办公电脑多为 Mac，Mac 安装包可在此下载：any-code_5.28.5_x64.app.tar.gz

支持架构：Apple Silicon (ARM64) + Intel (x86_64)

### 依赖环境安装

Node.js 安装：https://nodejs.org/zh-cn/download，去官网下载对应版本安装包，建议装最新版。

Claude Code 安装：先切换 npm 淘宝源，在终端运行

npm config set registry https://registry.npmmirror.com

然后安装：

sudo npm install -g @anthropic-ai/claude-code

验证安装：

claude --version

正常显示版本号就成功了。

## 第二步：在 AnyCode 中接入 MiniMax M2.7 模型

打开设置，找到环境变量，添加如下配置：

ANTHROPIC_MODEL: Minimax M2.7

[PRE0]

ANTHROPIC_BASE_URL: https://api.minimaxi.com/anthropic

ANTHROPIC_AUTH_TOKEN: 你的 MiniMax API Key

ANTHROPIC_MODEL: MiniMax-M2.7

配置完成后，会话列表里就会出现 2.7 模型，可以把它设为默认模型。

[PRE1]

## 第三步：没有 MiniMax 账号的，先办一个 20 元/月的体验计划

订阅链接：https://platform.minimaxi.com/subscribe/token-plan?code=E0WYKlFFGI&source=link

MiniMax Token Plan 已上线，新增语音、音乐、视频和图片生成权益。

订阅后你会得到一个 API Key：

[PRE2]

把这个 Key 复制到第二步的 AnyCode 设置里就行了。

## 第四步：开始用 AnyCode 开发

新建一个项目，选好代码路径，就能开始对话开发了。

[PRE3]

[PRE4]

如果你也在做副业，或者想用 AI 提升工作效率，欢迎跟我一起交流。