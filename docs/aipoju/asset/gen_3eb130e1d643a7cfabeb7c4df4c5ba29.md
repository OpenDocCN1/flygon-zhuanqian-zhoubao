🔥 手把手搭建公众号文章智能分析流水线，运营数据一目了然！

想让公众号运营不再靠“感觉”，而是靠数据说话？这套自动化分析流水线，能帮你把海量文章数据拆解成可执行的选题策略。下面直接上干货，附完整搭建路径。

---

### 一、分析报告的“标准答案”长什么样？

在动手搭建流程前，先明确终极产出物。AI 分析师跑完数据后，只吐出一个 JSON 对象，不含任何废话。它要包含四大板块：

1. **核心洞察**：1~2 条最关键的策略建议，以及 2~3 个最亮眼的指标（比如“传播之王：XX 标签”）。
2. **标签表现**：聚合全文内容标签，算出每个标签的平均热度分和传播指数。
3. **爆款文章**：取综合热度分最高的 TOP 5，附账号、标签、热度/传播/价值三项指数，并用 1~2 句话点明共性。
4. **选题矩阵**：按“传播指数×内容价值指数”划分黄金选题、引流利器、深度内容，并给出 3~5 条具体选题建议。

[PRE0]

{
  "summary": {
    "recommendations": "...",
    "highlights": ["..."]
  },
  "tagPerformance": [
    {"tag": "...", "avgHotScore": 0.0, "avgVirality": 0.0}
  ],
  "topArticles": {
    "table": [
      {"rank": 1, "title": "...", "account": "...", "hotScore": 0.0, "viralityIndex": 0.0, "valueIndex": 0.0, "tags": "..."}
    ],
    "analysis": "..."
  },
  "strategy": {
    "matrix": {"golden": ["..."], "viral": ["..."], "deep": ["..."]},
    "suggestions": ["选题建议1...", "选题建议2..."]
  }
}

[PRE1]

$json

[PRE2]

---

### 二、n8n 版：如何把模型接进自动化流程？

如果你选用 n8n 搭建，核心在于把 OpenAI 大模型接入 AI Agent 节点。

**连接步骤：**
1. 拖出一个 OpenAI Chat Model 节点，凭证处选好你的 DeepSeek 密钥。
2. 把该节点的输出端连到 AI Agent 节点的“Model”输入端。
3. 执行节点，输出即为最终生成的单文件 HTML 报告代码。

[PRE3]

+ **连接 Model **：
1. OpenAI **Chat Model**: 拖一个 OpenAI Chat Model 节点出来，在 Credentials 里选你的 deepseek 凭证。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Model”输入点。

[PRE4]

[PRE5]

1. 执行节点。OUTPUT 即为最终生成的单文件 HTML 报告代码。

### 步骤 18： HTTP Request - 调用 HCTI API 获取

HTML 转图片并保存

[PRE6]

[PRE7]

1. 在 AI Agent (前端) 节点后添加 HTTP Request 节点。

1. 配置节点参数：

+   **Method**: POST

+   **URL**: https://hcti.io/v1/image

[PRE8]

[PRE9]

+   **Authentication**: Generic Credential Type -> Basic Auth -> （选择/创建 HCTI 凭证）。

+   **Send Headers**: **打开 （ON）** -> Content-Type： application/json。

+   **Send Body**: **打开 （ON）** -> Body Content Type： JSON。

+   **JSON Body**:

+   模式选择 **Expression**。

+   内容：

[PRE10]

（假设 AI 输出 HTML 的字段为 text，请根据实际情况调整）。

1. 执行节点。OUTPUT 中包含图片 url。

1. 后续添加 HTTP Request （Method: GET， Response Format: File） 和 Write Binary File 节点，即可下载并保存图片。（可加可不加～）

---

### 三、Coze 版：另一条搭建路径

Coze（扣子）平台搭建逻辑与 n8n 类似，但操作体验不同。有一点需要特别注意：**Coze 是云端平台，而 wechat2rss 部署在本地 Docker 里**。因此，Coze 要访问本地服务，必须先做内网穿透。

#### 前置准备：用 Ngrok 搭“本地 ↔ 公网”的桥梁

这是 Coze 专属步骤，但非常关键！

1. 下载 Ngrok，去官网拿对应版本安装包。
2. 注册 Ngrok 账号，进 Dashboard 复制你的 Authtoken。
3. 终端进入 Ngrok 目录，执行：`ngrok config add-authtoken <你的Authtoken>`
4. 启动隧道：`ngrok http 8080`
5. 从输出日志里抓到 `https://<随机字符>.ngrok-free.app` 这样的公网地址，复制保存，后面 Coze 配置要用。

[PRE11]

> 💡 特别提示：Coze 是云平台，而我们的 wechat2rss 部署在本地 Docker。为了让 Coze 能访问到本地服务，我们需要先进行内网穿透设置。

[PRE12]

1. 下载并安装 Ngrok：访问 Ngrok 官网（https://ngrok.com/）下载对应版本。

[PRE13]

1. 获取 Authtoken：注册 Ngrok 账号，登录后在 Dashboard 页面找到 Authtoken 并复制。

[PRE14]

1. 连接账号：在命令行（终端）进入 Ngrok 目录，执行 `ngrok config add-authtoken <你的Authtoken>`。（按照最上方的走）
1. 启动隧道！：执行 `ngrok http 8080`。

[PRE15]

⚠️ 重要提醒：
- Ngrok 免费版的网址是临时的，每次重启都会变，记得同步更新 Coze 里的配置。
- Ngrok 命令行窗口要保持持续运行。

#### 正式步骤：Coze 工作流三步走

**步骤 1：开始节点**
移除默认输入参数，因为工作流是主动触发的。

[PRE16]

**步骤 2：HTTP 请求节点 - 获取订阅列表**

1. 添加一个 HTTP 节点。
2. 参数配置：
   - 请求方法：GET
   - 请求 URL：`https://<你的Ngrok随机字符>.ngrok-free.app/list?k=你的密码`
   - **关键！** 把 `<你的Ngrok随机字符>.ngrok-free.app` 换成 Ngrok 生成的公网域名，把 `你的密码` 换成 wechat2rss 的 RSS_TOKEN。
   - Headers / Params / Body 留空。
3. 测试：运行节点，查看 输出 → body.data 是否包含公众号列表。

[PRE17]

**步骤 3：代码节点 - 整理初始数据**

提取关键字段，并对链接格式做预处理。

1. 在 HTTP 节点后添加 代码 节点。
2. 参数配置：
   - 输入变量：input = HTTP 请求节点的 body
   - 代码（Python）：...

[PRE18]

---

搭建完成后，你就拥有一套从“抓取公众号数据 → AI 深度分析 → 出报告 → 生成图片”的完整自动化链路了。选题不再拍脑袋，数据自己会说话！

如果这篇搭建指南对你有帮助，记得点赞收藏，有问题欢迎在评论区聊聊。