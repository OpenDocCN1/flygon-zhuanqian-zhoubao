# CC Switch：Claude Code 模型一键切换全攻略

写代码时遇到棘手的算法，Claude Code 的回答不尽如人意，你想换成 GPT-4o 试试。于是只能开另一个终端，启动 Codex，把问题复制粘贴过去；不满意再切到 DeepSeek……

这种来回切换终端、反复复制的方式，又慢又容易出错。

能不能在同一个界面里，随手替换不同的 AI 模型？

可以。CC Switch 就是为此设计的。

它的核心定位：让 Claude Code、Codex、OpenCode 等 AI 编程助手，共用同一套模型管理面板。

## 一、CC Switch 是什么？

CC Switch 是开源的桌面级应用程序（GitHub：farion1231/cc-switch），核心能力包括：

- 集中维护各模型商的 API Key 与接入地址  
- 随时切换正在调用的模型  
- 适配 Claude Code、Codex、OpenCode、Gemini CLI 等多种命令行工具  
- 支持 Windows、macOS、Linux 全平台  

**为什么能跨模型商工作？**

Claude Code 的底层构建于 Anthropic SDK 之上，因此只能对标 Anthropic 规范的接口。而阿里云百炼、MiniMax、DeepSeek 等供应商都提供了 Anthropic 兼容端点，CC Switch 由此将它们串联，实现无缝切换。

## 二、支持哪些模型商？

经过实测，以下提供商可正常与 CC Switch 配合：

| 模型商 | Anthropic 兼容端点 | 推荐模型 | 接入条件 |
| :--- | :--- | :--- | :--- |
| 阿里云百炼 | coding.dashscope.aliyuncs.com/apps/anthropic | qwen3.5-plus / qwen3.6-plus | 需开通百炼 Coding Plan |
| MiniMax | api.minimaxi.com/anthropic | MiniMax-M2.7 | 需申请 API Key |
| DeepSeek | api.deepseek.com/anthropic | deepseek-v4-pro | 账户需有余额 |

## 三、安装指南

### 3.1 Windows 安装

**方案 A：安装版**
1. 前往 GitHub 发布页，抓取 `CC-Switch-<版本号>-Windows.msi` 安装包  
2. 运行 MSI 安装包，按向导完成安装  
3. 从开始菜单打开 CC Switch  

**方案 B：便携版（无需安装）**
下载 `CC-Switch-<版本号>-Windows-Portable.zip`，解压后直接双击 `cc-switch.exe` 即可运行。

### 3.2 macOS / Mac Mini 安装

推荐使用 Homebrew：

```bash
# 添加仓库
brew tap farion1231/ccswitch
# 安装应用
brew install --cask cc-switch
# 如有新版本，可用以下命令更新
brew upgrade --cask cc-switch
```

安装完成后，前往“应用程序”文件夹启动 CC Switch。

## 四、配置模型商

### 4.1 准备工作：获取 API Key

在配置之前，你需要先到各模型商平台申请好对应的 API Key。