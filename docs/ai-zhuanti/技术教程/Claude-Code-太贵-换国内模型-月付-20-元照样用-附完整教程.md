# Claude Code 太贵？换国内模型，月付 20 元照样用（附完整教程）

说实话，Claude Code 是我用过体验最震撼的 AI 编程助手，真有种“惊艳”的感觉。再加上 AnyCode 这款图形化界面，上手更顺手，操作更直观。

可最近公司把原来每人每月 100 美元的个人额度收回，统一迁到网页端管理。如果还想在 AnyCode 里继续跑 Claude Code，该怎么办？

我搜遍了常见办法，对普通用户来说大多数门槛都太高。绕不过两道坎：一是得解决网络问题，二是得购买 Claude 模型。哪怕选官方最便宜的 Pro 订阅，一个月也要 20 美元。

反复实验后，我找到了更亲民的路子：继续用 Claude Code 这个工具，但把底层模型换成国内的。在国产模型里，MiniMax 经过我测试，性价比最合适——一个月 20 元人民币，普通人写写代码、做分析绰绰有余，除非你要处理极其复杂的逻辑程序。

下面是完整操作流程，建议收藏，按顺序来。

## 为什么选它？

AnyCode 是专门为 AI 编程工作流打造的桌面程序，适配 Claude Code CLI、OpenAI Codex 和 Google Gemini CLI 三个引擎。它把项目管理、会话控制、费用追踪、智能翻译和高级扩展都做在了一起，通过可视化界面和多引擎架构，让 AI 辅助开发更顺手。

- 兼容三类引擎：Claude Code、OpenAI Codex、Google Gemini，可一键切换，集成顺畅
- 会话控制：多标签页、历史记录、实时流式输出、多个引擎统一管理
- 开支追踪：多模型定价、Token 计数、使用分析面板、成本优化建议
- 扩展体系：MCP 对接、Hooks 自动化、Claude 插件管理、自定义工具
- 智能翻译：中英文透明转换、渐进式转换、翻译缓存、8 种内容提取策略
- 上下文管理：智能监控、自动压缩、Token 优化、压缩历史管理
- 开发者友好：Git 对接、代码上下文检索、斜杠命令、多项目管理
- 现代界面：深色/浅色主题、流畅动画、响应式布局、多语言支持

## 安装 AnyCode 桌面端

开源仓库：https://github.com/anyme123/Any-code

我司办公机器大多是 Mac，Mac 安装包可在此获取：any-code_5.28.5_x64.app.tar.gz

适用架构：Apple Silicon (ARM64) 与 Intel (x86_64)

### 环境准备

先装 Node.js：https://nodejs.org/zh-cn/download，去官网下载对应版本的安装包，推荐最新版。

再装 Claude Code：先把 npm 镜像切到淘源，在终端执行

npm config set registry https://registry.npmmirror.com

然后安装：

sudo npm install -g @anthropic-ai/claude-code

验证是否成功：

claude --version

正常显示版本号即可。

## 第二步：把 MiniMax M2.7 接入 AnyCode

打开设置，进入环境变量，新增如下配置：

ANTHROPIC_MODEL Minimax M2.7

![](img/a9be83c785dc7974c59b35586a6e09e5.png)

ANTHROPIC_BASE_URL: https://api.minimaxi.com/anthropic

ANTHROPIC_AUTH_TOKEN: 你的 MiniMax API Key

ANTHROPIC_MODEL: MiniMax-M2.7

保存后，会话列表里会出现 2.7 模型，可以把它设为默认模型。

![](img/871aea9616eb6736cfa9e6d759076764.png)

## 第三步：开通 MiniMax 套餐

如果你还没有 MiniMax 账号，可以先订阅 20 元/月的体验计划：

https://platform.minimaxi.com/subscribe/token-plan?code=E0WYKlFFGI&source=link

MiniMax Token Plan 已上线，新增语音、音乐、视频和图片生成权益。

订阅完成后，你会拿到一个 API Key：

![](img/6a98f19c4c41e7b1952955c8cbfce193.png)

把这个 Key 复制到上一步的 AnyCode 设置里就行了。

## 第四步：开始使用 AnyCode

新建一个项目，选好代码所在路径，就能开始对话开发了。

![](img/170f03bea38783156a909adb45306a95.png)

![](img/d6f42de94a2c1620b296dcf726e6fb6b.png)

如果你也在做副业，或者想用 AI 提升工作效率，欢迎一起交流。