# 别再心疼API账单：官网也能零成本用

OpenClaw 出现后，智能体才算真正有了抓手，可一想到每月的大模型 API 支出，难免皱眉：聊上几句就在消耗 token，攒多了也是真金白银。

于是换个思路：把 OpenClaw 自带的浏览器能力利用起来，再搭一个本地代理，把官网网页版链路接通，让调用不再依赖 API 计费。

现在，DeepSeek 官网这套代理已经验证能跑；只要网页端本身允许免费对话，理论上也能照搬类似做法。接下来看关键实现。

## 核心做法

官网对话页说白了是个 Web 应用，每次向服务端发请求，都会带上有效的身份认证头。要做的是让 OpenClaw 在本地操控一个已登录官网的 Chrome，把凭据截下来，再用它继续发起自动化请求。这样就像拿到了临时通行证，可以复用官网接口，而不必消耗 token。

整个流程可以拆成四步：

1. 接管浏览器：通过 Playwright 的 CDP 接入本地 Chrome，直接复用已登录状态。
2. 截取凭据：监听浏览器发出的网络流量，把身份认证头提取出来。
3. 处理 PoW：遇到部分请求时，需要现场计算 Proof-of-Work 反爬答案，这里用 WASM SHA3 动态求解。
4. 还原流式内容：官网接口会返回 SSE 流，还得解析其中的自定义标记，最终拼成完整答复。

## 本地链路怎么跑

OpenClaw 以 OpenAI API 客户端的形态发出 POST /v1/chat/completions，并携带 Bearer lwt-xxx，请求发到本机 127.0.0.1:3100 的 local-web-token。

这个 Express 服务里，server.ts 管入口与鉴权，deepseek.ts 对接 DeepSeek，doubao.ts 对接 Doubao；store.ts 保存凭据，capture.ts 负责抓取浏览器凭据，pow.ts 借 WASM 解反爬。之后，它会伪装成浏览器，用直接 HTTPS 请求打到 DeepSeek / Doubao 官网 API，例如 chat.deepseek.com/api/v0/chat/completion。

## 实际效果

跑通之后，你可以在 OpenClaw 中免费调用 DeepSeek 最新模型，对话都从本地代理直通官网，不必再为 token 付费。

如果要用工具调用，建议选 deepseek v3.3（非深度思考模式），否则思考耗时太长，对急脾气不太友好。要是你也在琢磨怎么压低 AI 使用成本，可以试试这套路线。

![](img/e21ba567a27f9e0c13a00a703d5cdba8.png)