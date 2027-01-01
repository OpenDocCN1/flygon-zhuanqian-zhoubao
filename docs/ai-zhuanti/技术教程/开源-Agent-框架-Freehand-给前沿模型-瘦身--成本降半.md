# 开源 Agent 框架 Freehand：给前沿模型“瘦身”，成本降半

微软亚洲研究院携手西安交通大学、浙江大学和复旦大学，共同开源了一款名为 Freehand 的 Agent 框架，采用 MIT 开源协议，已在 PyPI 上架，代码托管于 GitHub 的 microsoft/FreeHand 仓库。

这款框架的核心思路很简单：拆掉现有 Agent 框架中那些精心搭建的“脚手架”，只保留最基础的三样东西——一个 bash 终端、一份模型能自行修改的记忆文件，以及一个每轮显示花销的仪表盘。

在开发之前，团队对主流方案做过一次审计。通过阅读源码和抓取 API 数据，他们逐一检查了 Codex CLI、Claude Code、Gemini CLI、DeepSeek Harness、OpenCode 以及 Pi，发现模型还未接触到具体任务，框架就已经预设了三大限制：一是系统提示词动辄几千字，直接写死工作流（比如 Codex 用约 3.3K 词规定 rg 优先检索和并行读取）；二是本可由终端完成的操作被拆分为十几个甚至三十多个专用工具，超时与轮询间隔也写死在代码里；三是对话历史只增不减，模型无权删改，只能被动等到上下文达到 80% 或 90% 的硬阈值才被外部截断。

Freehand 将初始静态前缀压缩到约 0.35K Token，核心由四个部分组成：约 200 词的客观描述性提示词，只说明循环如何运行、有哪些工具、如何修改记忆文件，不规定工作流，运行中也不插入提醒；一个 bash(command, timeout_s) 接口，超时由模型自行决定，默认 120 秒，可设置 1 到 86400 秒；一个模型完全自主编辑的 transcript.json，模型可通过脚本直接修改，以清理日志或压缩历史；每轮末尾追加一行仪表盘，显示轮次、上下文体积、输入输出 token、已缓存量、花费和耗时。

评测覆盖 5 个基准：Terminal-Bench 4、Terminal-Bench Science、Agents' Last Exam、OSWorld 2.1、AutomationBench，测试对象为 GPT-6-astra、Claude Opus 5.5、Gemini 4 Carbon 三款前沿模型，对手是各家官方原厂 Harness 以及 OpenCode、Pi、DeepSeek Harness。

结果显示，在 11 组前沿模型维度的综合对比中，Freehand 平均提升 5.1% 分数，单任务平均花费从 7.34 降至 3.73，降幅达 49.2%；在同机器、同网络端点下的 5 路同步复测中，平均每题耗时 6.25 分钟，比竞品快 17% 到 62%。

但边界非常明显，也很重要：换回中低端模型，官方 Harness 重新占优。Terminal-Bench 4 上的反向验证显示，GPT-6 Sol 用 Codex 得 34.9%，用 Freehand 仅 29.2%，低 5.7 个百分点；Claude Sonnet 5.5 用 Claude Code 得 41.6%，用 Freehand 34.9%，低 6.7 个百分点；DeepSeek V4.1 Flash 用 DeepSeek Harness 得 28.9%，用 Freehand 23.8%，低 5.1 个百分点。写死的规则对弱模型是拐杖，对前沿模型则是牢笼，这就是分水岭。

还有一个必须说明的风险：Freehand 目前没有内置沙箱，没有执行审批弹窗，命令以本地用户权限直接运行。团队建议放在容器或虚拟机中进行隔离测试。

适合人群：日常依靠 Agent 执行长任务、按 token 或按任务结算成本的用户。静态前缀从 3.3K 砍到 0.35K、单任务成本降低近一半，这直接体现在账单上；做 Agent 交付外包的，同样报价能多留近一半毛利。手头只有中低端模型的，别急着更换，实测结果是负向的。

工具地址：github.com/microsoft/FreeHand，论文 arXiv:2612.02442。
