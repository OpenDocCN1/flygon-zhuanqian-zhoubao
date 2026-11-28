# 每月百来元，让公众号日更跑起来

先把成本算清楚，整套方案并不贵：

- 服务器按年付费：一次性支出约 300～1200 元。
- 微调模型训练：每月约 35 元，折合 5 美元。
- DeepSeek API：支撑每天一篇文章，每月约 10～20 元。
- 出图 API：每月约 70 元，折合 10 美元。
- 服务器若改成月付：每月约 24～99 元。

把这些项目合在一起，每月总支出大约在 100～200 元。

这笔投入换来的结果是：每天都能产出一篇达到发布标准的公众号文章，而你只需要花 5～10 分钟审核、修改并发布。

如果你的公众号能把内容带来的流量导入私域，并进一步做知识付费，那么哪怕一个月只卖出一套几百元的课程，这笔投入也已经算回正；如果多成交几单，回报可能是几倍、几十倍。

## 常见疑问

**不会写代码怎么办？**  
把每个脚本的初始框架直接交给 AI，让它“帮我补全这个脚本”，它就会输出完整代码。

**微信公众号一定要认证吗？**  
个人号就可以，不强制企业认证。不过完成认证后，可用的 API 权限会更多。

**发布频率怎么安排更合适？**  
新号可以先每天发 1 篇，等账号稳定后，每周 3～5 篇即可。比起数量，内容质量更关键。

**被平台识别出 AI 内容会有什么影响？**  
微信目前通常不会因为内容是 AI 生成就直接封号，但如果完读率太低，推荐权重会下降。因此，去 AI 味和质量把关这两步不能省。

**大概多久能看到收入？**  
如果走私域知识付费路线，通常 1～2 个月可能开始有成交；如果只靠流量主广告，可能需要 3～6 个月。

到这里，整套教程已经覆盖了公众号盈利逻辑、AI 自动化内容流水线、质量控制以及数据复盘，基本每一步都能照着执行。

如果你看完仍然不知道从哪里开始，可以把这篇文章全选复制，交给 AI，并告诉它：“我想用 OpenClaw 自动化运营公众号，帮我从第一步开始。”

最后送一个彩蛋，里面也是之前很多圈友反复问到的问题：[https://zhangmei.feishu.cn/docx/QIJUdkMm6o9VcexCQkkc0OjFnkR](https://zhangmei.feishu.cn/docx/QIJUdkMm6o9VcexCQkkc0OjFnkR)。就写作体验来说，OPUS 4.6 依旧是我更推荐的选择。

---

### 飞书文档内容

## OpenClaw API 中转站接入指南

### 为什么可以考虑它

- 价格通常是官方渠道的 1～3 折：490 元人民币可充值 1200 美元额度，约 6 亿 token。
- 国内网络可直接连接，不需要额外代理；支持支付宝或微信，用人民币充值。
- 50 多个模型共用一个 Key，只需要切换 model id。
- 走官方链路直连，不会掺水，不会降智，也不会偷换模型。
- 同时兼容两类协议：OpenAI Chat Completions 与 Anthropic Messages。
- Extended Thinking 深度思考可以正常开启，budget 可拉满到 128k。
- 余额长期有效，不会过期。
- 可接入常见工具：Claude Code、Codex、CC-Switch、TRAE、WorkBuddy、OpenClaw。

注册入口：  
https://openclaw-api.com/register?aff=BMTXSWJ5

注册完成后，进入控制台，用支付宝或微信充值，再创建 API Key 即可开始使用。

### 场景一：腾讯云 OpenClaw 后台接入（无 Agent）

操作路径：腾讯云轻量服务器控制台 → 应用管理 → 自定义模型。

进入自定义模型后，把对应配置粘贴进去，将 API Key 替换成你自己的密钥，然后点击“添加并应用”。

Claude 系列公共配置：

- provider：openclaw-relay
- base_url：https://openclaw-api.com
- api：anthropic-messages
- api_key：填写你的 Key

可添加模型：

- Claude Opus 4.8（最新最强）：model.id 为 claude-opus-4-8，name 为 Claude Opus 4.8
- Claude Opus 4.7：model.id 为 claude-opus-4-7，name 为 Claude Opus 4.7
- Claude Opus 4.6（带深度思考，推荐）：model.id 为 claude-opus-4-6，name 为 Claude Opus 4.6
- Claude Sonnet 5：model.id 为 claude-sonnet-5，name 为 Claude Sonnet 5
- Claude Sonnet 4.6（性价比之选）：model.id 为 claude-sonnet-4-6，name 为 Claude Sonnet 4.6

GPT / Grok 系列公共配置：

- provider：openclaw-relay
- base_url：https://openclaw-api.com/v1
- api：openai-completions
- api_key：填写你的 Key

可添加模型：

- GPT 5.6 Terra（OpenAI 最新）：model.id 为 gpt-5.6-terra，name 为 GPT 5.6 Terra
- GPT 5.5：model.id 为 gpt-5.5，name 为 GPT 5.5
- Grok 4.5：model.id 为 grok-4.5，name 为 Grok 4.5

### 场景二：已有 Agent（自部署 OpenClaw）接入

如果你已经自己部署了 OpenClaw Agent，无论是放在服务器还是本地，都需要在配置文件中新增 provider。

第一步：编辑配置文件

打开 openclaw.json，通常位于 ~/.openclaw/openclaw.json，然后在 models.providers 下添加配置。

新增节点建议命名为 openclaw-api，核心字段如下：

- baseUrl：https://openclaw-api.com
- apiKey：填写你的 Key
- api：anthropic-messages
- timeoutSeconds：900

models 中可加入以下模型：

| 模型 ID | 显示名 | reasoning | contextWindow | maxTokens | input |
| --- | --- | --- | --- | --- | --- |
| claude-opus-4-6 | Claude Opus 4.6 Thinking | true | 200000 | 128000 | text, image |
| claude-opus-4-7 | Claude Opus 4.7 | true | 200000 | 128000 | text, image |
| claude-opus-4-8 | Claude Opus 4.8 | true | 200000 | 128000 | text, image |
| claude-sonnet-4-6 | Claude Sonnet 4.6 | true | 200000 | 128000 | text, image |

第二步：切换默认模型

在 agents.defaults.model 中修改：

- primary 设置为：openclaw-api/claude-opus-4-6
- fallbacks 中保留你原来的备用模型

第三步：重启使其生效

执行：

openclaw gateway restart

重启完成后，所有 session 都会走新模型，包括 cron 任务、subagent 和心跳机制。

### GPT 系列需要单独配置

由于 GPT 系列使用的是 OpenAI 协议，需要另外新增一个 provider。

节点名建议使用：openclaw-api-openai

核心字段：

- baseUrl：https://openclaw-api.com/v1
- apiKey：填写你的 Key
- api：openai-completions
- timeoutSeconds：600

models 中可加入：

| 模型 ID | 显示名 | contextWindow | maxTokens | input |
| --- | --- | --- | --- | --- |
| gpt-5.5 | GPT 5.5 | 128000 | 16384 | text, image |
| gpt-5.6-terra | GPT 5.6 Terra | 128000 | 16384 | text, image |

### 对话中切换模型

在 OpenClaw 对话框里直接输入命令即可：

- /model openclaw-api/claude-opus-4-6：切换到 Claude Opus 4.6
- /model openclaw-api/claude-opus-4-7：切换到 Claude Opus 4.7
- /model openclaw-api/claude-opus-4-8：切换到 Claude Opus 4.8
- /model openclaw-api/claude-sonnet-4-6：切换到 Claude Sonnet 4.6

### 注意事项

- Claude 系列的 base_url 是 https://openclaw-api.com，api 使用 anthropic-messages。
- GPT 系列的 base_url 是 https://openclaw-api.com/v1，api 使用 openai-completions。
- Extended Thinking 不需要额外配置，只要设置 reasoning: true，budget 会跟随 maxTokens 自动拉满。
- maxTokens 建议设置为 128000，给模型留出足够思考空间。
- timeoutSeconds 建议设置为 600～900，因为深度思考模型响应时间会更长。
- 余额不会过期，按 token 计费，用多少扣多少。

### 全部可用模型

Claude 系列（Anthropic 协议）：

- claude-opus-4-8
- claude-opus-4-7
- claude-opus-4-6
- claude-sonnet-5
- claude-sonnet-4-6
- claude-haiku-4-5-20251001

GPT 系列（OpenAI 协议）：

- gpt-5.6-luna
- gpt-5.6-sol
- gpt-5.6-terra
- gpt-5.5
- gpt-5.5-openai-compact
- gpt-5.4
- gpt-5.4-mini
- gpt-5.4-openai-compact

其他：

- grok-4.5