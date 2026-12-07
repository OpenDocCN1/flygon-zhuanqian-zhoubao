# 让任意 AI 编程 Agent 一键切换大模型


>

>


## Magpie 是什么

Magpie 是一款零成本的本地网关工具，能让每个 AI 编程 Agent 都连上你想用的任何模型。它会扫描你电脑里已安装的 AI 编程助手，并显示当前各自调用的模型。只需接入一次 DeepSeek、Kimi、GLM、Qwen、OpenRouter、Ollama，或者你已经订阅的 Claude、ChatGPT，就能在 Claude Code、Codex、Gemini CLI 以及其他 Agent 里一键换模型。

![图片.png](img/a51496ceae94e4d095b4479a3d77265b.png)

**兼容 29 款 Agent**：Claude Code、Codex、Gemini CLI、OpenCode、Claude Desktop、OpenChamber、MiMo Code、Pi、OmO、Goose、Cursor CLI、Copilot CLI、Crush、DeepSeek Harness、Command Code、fx、omp、Devin、Hermes Agent、Kimi Code、Droid、Cline CLI、Qoder、Qoder CN、Grok Build、ZCode、WorkBuddy、OpenHanako、Alma

**对接 26 家以上模型供应商**：DeepSeek、Kimi、GLM、Qwen、MiniMax、StepFun、百度千帆、腾讯云、华为云 MaaS、火山方舟、Anthropic、OpenAI、Gemini、Mistral、xAI、Groq、OpenRouter、Together、Fireworks、硅基流动、NVIDIA NIM、ModelScope、AiHubMix、302.AI、Ollama、LM Studio

## 运作原理

Magpie 在本机运行一个网关，监听地址为 `127.0.0.1:3425`。它同时兼容 OpenAI Chat Completions、OpenAI Responses 和 Anthropic Messages 三类协议，并能在它们之间进行转换——包括流式输出、函数调用、思维链等内容。这样一来，即便某个 Agent 原生不支持某家供应商，也能通过 Magpie 使用。

![图片.png](img/8c2904b01819ea7146c821b6894d9bfd.png)

工具会直接读写每个 Agent 自身的配置文件，因此更换模型只会动相关条目，不会改动配置里的其他设置。Agent 列表中只会展示你电脑上真正安装或配置过的程序。

## 解决的核心痛点

*   **协议互不兼容**：Claude Code 只识别 Anthropic 格式，Codex 只适配 OpenAI Responses，Gemini CLI 则使用自有协议。Magpie 充当中间翻译层，流式传输、工具调用、推理过程全部覆盖，让任意 Agent 都能调用原生不支持的供应商。

*   **单一 Agent 内调用全模型**：同一个 Agent 内部，可以随时切换并使用所有已接入的模型。

子龙以近期热度较高的 DeepSeek-V4.1-Flash 模型为例进行说明。

## DeepSeek-V4.1-Flash 详解

简单来说，这是 V4.1 系列中体积最小的成员，主打低延迟与低成本，绝非功能阉割版。

*   9 月 10 日首次发布，10 月 17 日悄悄迭代至 **1017 版本**（网页端、移动端、API 同步更新，模型标识依然是 `deepseek-flash`）；

*   参数总量 552B，但输入时仅激活约 8B，输出约 16B，因此速度快且成本低；

*   支持 **1M 上下文窗口**、最大输出长度 384K、原生具备图片理解能力；

*   权重采用 MIT 协议开源，用户可自行部署；

*   定价（每百万 token，非高峰时段半价）：输入 2 元、缓存命中 0.04 元、输出 8 元。

1017 版本值得关注的地方在于官方宣称的“帕累托改进”——**评分提升的同时，任务耗时和输出长度反而缩短了**：Terminal-Bench 从 31.2 提升至 42.3，ProgramBench 从 20.3 提升至 29.1，DeepSWE 达到 77.0 并排名第一，而单价保持不变。

![图片.png](img/163136cd9572d4d19094729f6bdc1b03.png)

## 零成本使用途径

WorkBuddy 国际版现已开放 DeepSeek-V4.1-Flash 免费体验。

多注册几个账号，就能实现 token 自由。

## 将免费模型接入 Codex 的三步操作

### 第 1 步：安装 Magpie

前往 GitHub 下载：[https://github.com/yetone/magpie-releases/releases，根据操作系统，选择版本。](https://github.com/yetone/magpie-releases/releases，根据操作系统，选择版本。)

![图片.png](img/d5bdf18b31d856763991db9af521b4ff.png)

### 第 2 步：接入供应商并完成登录

打开「供应商」页面 → 点击添加供应商 → 选择供应商，例如 WorkBuddy 国际版，然后在浏览器中登录即可。

![图片.png](img/42bcc82f2c4597d6efedf7b1c765085e.png)
![图片.png](img/0261561dc126dbb56dbcac15954671bd.png)

保存之后，供应商页面上方就会显示已添加的供应商。

![图片.png](img/442f1a110721d388dbba94c8747f0e12.png)

### 第 3 步：让 Agent 接入 Magpie

完成接入后，即可在 Agent 中使用所有模型。只需打开对应 Agent 的开关即可。

![图片.png](img/f84e6326dc8bb24bd7141c00ca76505e.png)

接入完成后需要重启 Agent。

笔者使用的是 WorkBuddy。

![图片.png](img/422973e307cb2e1504b787c3e9acdc9f.png)

## 如何使用更划算

给复杂架构设计或高难度任务分配顶尖模型，日常一般性工作交给普通模型，这样既能节省算力，也能让高性能模型在关键场景发挥最大价值。