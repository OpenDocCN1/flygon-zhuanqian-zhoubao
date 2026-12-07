# 12.8 万 Star，Anthropic 选择了打官司





大家好，我是XXX。

先看几个数字感受一下量级：Star 12.8 万，贡献者 800 位，每月 500 万开发者在用。这个叫 OpenCode 的开源 AI 编程 Agent，已经把 Claude Code 逼到墙角——Anthropic 上周干脆走了法律程序。

这事的分量不在"又有个开源项目火了"。真正的看点是：闭源 AI 编程工具头一回搬出官司，去拦一个开源对手。

—— ✦ ——

**01 一句话认识 OpenCode：能自己换模型的 Claude Code 平替**

![OpenCode 官网首页](img/bc40a714727aeb8e067964e0ba159f18.png)

OpenCode 是完全开源的 AI 编程 Agent，终端里能跑，有桌面端，也有 IDE 扩展。卖点就三条：

1. **模型不挑**。Claude、GPT、Gemini、DeepSeek 乃至本地模型，75 多家供应商随便换。
2. **编辑器不挑**。终端 TUI、桌面客户端、VS Code 插件，你在哪儿敲代码它就跟到哪儿。
3. **不收钱**。核心能力开源免费，零预算也能用起来。

![OpenCode GitHub 仓库](img/a6069defcc8e56e37096833af4740b16.png)

还有几件事反倒是 Claude Code 做不了的：

- 同一个项目里同时开好几个 Agent 并行干活
- 会话能生成分享链接，同事一点就能看到你的上下文
- 支持直接用 GitHub Copilot 账号登录
- 支持直接用 ChatGPT Plus/Pro 账号登录
- 会按项目语言自动挂载对应的 LSP

换句话说，你手上那份 Copilot 或者 ChatGPT Plus 的月费，可以被 OpenCode 直接利用起来。

—— ✦ ——

**02 Anthropic 为何坐不住：订阅用户被"借"走了**

起因并不复杂：OpenCode 曾允许用户拿 Claude Pro / Max 的订阅账号登录，照样调 Claude 模型。做法是把客户端伪装成 Claude Code，发出同样的 OAuth 请求头。

![Anthropic 法律行动 HN 讨论](img/f5d2d8555a41c60e6e5b895ae4530523.png)

Anthropic 分三步应对：

1. 上技术防护，把订阅 OAuth token 挡在非官方客户端之外
2. 封掉一批借第三方工具消耗订阅的账号
3. 上周正式起诉 OpenCode

OpenCode 那边反应也利索：Claude Pro/Max 订阅登录和 Claude API key 的支持，一并砍掉。

根子在哪？Claude Code 的 20 美元档订阅是包月不限量的。第三方工具要是都能拿同一个订阅号去调模型，Claude Code 的门槛就形同虚设。Anthropic 的态度很明白：API 按量付费没问题，拿包月订阅去喂别的工具不行。

Reddit 上一条高赞评论把这事说透了：「Anthropic 正在激励用户留在自己的产品生态里，而不是在 API 之上构建外部工具。」

—— ✦ ——

**03 它能顶替 Claude Code 吗？已经有人试过**

安全领域的 Daniel Miessler 拿 OpenCode 从零写完了一整个博客。

![Daniel Miessler 的对比评测](img/07d929cded4ebbba8efcdb83aae7d0da.png)

他给出的答案是：「在这个任务上，OpenCode 和 Claude Code 一样好。」

动手前他怀疑 Claude Code 藏着独门配方——上下文怎么管、记忆怎么维护、多文件多步骤怎么串联。实测下来，OpenCode 在这些环节并没有输。

他的推断是：所谓配方并不独门，大概率就是围绕上下文窗口与记忆管理的一整套扎实工程实践。别的工具把编排策略补齐，差距掉得会很快。

HN 上也有唱反调的：

- **吃资源**：用 TypeScript 写的 TUI，内存常冲到 1GB 以上，有人调侃"一个终端界面要 1GB 内存？"
- **迭代太猛**：功能今天加上明天拿掉，测试跟不上，偶尔踩坑
- **代码太厚**：那套庞大的 TypeScript 代码库，复杂度可能超出了实际需求

![HN 社区讨论](img/006978774e68c7e2a7da3224b92389a8.png)

还有个对比挺扎心：OpenAI 用 Rust 写的 Codex CLI，Claude Code 打满 CPU 要吃掉好几个 GB 内存，Codex 只要 80MB 内存、6% 的 CPU。

> 真正要回答的不是"OpenCode 能不能用"，而是"你肯为开源的自由多承担多少麻烦"。

—— ✦ ——

**04 怎么选：两类人，两条路**

我的结论比较直接。

**该换 OpenCode 的：**

- 手上已有 Copilot 或 ChatGPT Plus 订阅，想让 AI 编程 Agent 不再多花钱
- 不愿意被 Anthropic 生态锁住，希望模型随时可换
- 看重开源可控，代码要能审能改
- 团队有多 Agent 并行、会话共享的协作需求

**该留 Claude Code 的：**

- 只用 Claude 模型，压根没有换模型的需求
- 更看重拿起来就能用的稳定，不想在配置上花时间
- 团队已经把 Anthropic 那套东西（Agent Teams、MCP 等）用得很深

一个粗线条的算法：每月 AI 编程开销超过 40 美元，而且同时用两家以上模型供应商，OpenCode 基本一定更省。只用 Claude、又贪恋包月不限量那份踏实，Claude Code 依然最省心。

—— ✦ ——

**05 再往大看：AI 编程的"安卓时刻"到了**

Anthropic 递出的这份诉状，让我想起当年 Google 与 Oracle 为 Java 打的那场官司。

开源替代品强到让闭源巨头搬出法律武器，本身就说明它早已不是玩票。

12.8 万 Star 远不是上限。800 位贡献者意味着项目的存续不押在某一家公司身上；每月 500 万活跃用户意味着，即便 Anthropic 官司赢了，人也不会往回走。

AI 编程工具正在走移动端的老路：Claude Code 像 iPhone，精致、封闭、体验统一；OpenCode 像安卓，自由、开放，碎是碎了点，可生态没有天花板。

结局，历史里已经写过了。

—— ✦ ——

有用就转给身边写代码的朋友。

有问题评论区聊，我每条都看。