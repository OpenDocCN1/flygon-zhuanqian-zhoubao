# Claude Code + MCP：AI 视频起号实操，油管千万播放复盘

来源：[https://dxr9qmoialm.feishu.cn/docx/SnredfvrboHvaKxHqWRcAzzanns](https://dxr9qmoialm.feishu.cn/docx/SnredfvrboHvaKxHqWRcAzzanns)

嗨，我是俊哥，加入破局行动家社群才两个月。之前在字节跳动等头部互联网大厂工作过，在国企和央企也有过积淀，互联网与云计算领域深耕超十五年，涉及 IaaS、PaaS、SaaS，公有云、混合云、容器、微服务以及 AI 应用。目前主攻 AI 企业培训、AI 编程和出海落地，希望把 AI 真正落地，帮助需要的客户降本增效。

今天接着分享干货。说点个人的，我技术出身，属于典型的 I 人，最近几天遇到一些事，情绪有点低落，多亏洋哥及时出手帮我梳理心态，特此感谢洋哥和破局社群，也让我更坚定了继续前行的决心。在这个时代，能遇到贵人真的不易。

顺便提个小插曲：上次分享的截图里，appid 和 key 没有打码，多亏西羊石团队的小石及时提醒，不然我的 API 账单可能已经爆了。

## 一、爆款内容风向标

洋哥和破局社群一直在布局出海方向。我平时喜欢刷外网，最近发现一个很猛的爆款信号：YouTube 上播放量突破千万的 AI 婴儿视频，抖音端点赞也突破 30 万，数据非常惊人。即使没有流量分成或 YPP，单纯卖账号也能形成商业闭环，这种起号路径很有参考价值。除此之外，我一直在思考，Claude Code + MCP 除了写代码，还能玩出什么新花样。

youtube：

[PRE0]

国内抖音：

[PRE1]

言归正传，今天重点聊 Claude Code + MCP。有些朋友可能对 MCP 比较陌生，我今天把它拆解得细致一些。

## 二、MCP 由来与安装实操

### 为什么需要 MCP（模型上下文协议）

#### MCP：给 AI 工具链终结“黑暗时代”

##### 1. MCP 存在的意义

Function Calling 已经过时：

传统 Function Calling = 手写胶水代码，每次接入新工具都要从零开始；

MCP 就像工具链的 USB-C 接口，插上就能用，协议就是生产力。

##### 2. 四大痛点，一刀解决

上下文碎片化

旧模式：每个工具各自搭建上下文通道 → 重复造轮子，兼容性成地狱；

MCP 方案：结构化注入 + 跨会话状态持久化，定义一次，全域通用。

模型切换成本

旧模式：从 GPT-4 切换到 Gemini = 要重写 80% 的对接代码；

MCP 方案：协议抽象层，换模型就像换 SIM 卡，五分钟搞定迁移。

安全与隐私失控

旧模式：LLM 可能扫描整个文件系统 → 存在数据越界风险；

MCP 方案：权限熔断机制，只开放当前文件或 API 白名单，敏感数据物理隔离。

工具链整合反人性

旧模式：编译器、Linter、API 工具各自为政 → 架构像缝合怪；

MCP 方案：工具链合并协议，本地工具秒变成 AI 可调用的“原子能力”。

##### 3. MCP 的本质：AI 的“神经系统”

标准化中间层 = 切断应用与模型的强耦合；

Claude Code 的核心武器：

连接外部工具犹如“吸星大法”，吞并开发环境、云服务、硬件设备；

协议即霸权，终结碎片化，定义下一代 AI 工程标准。

### 终极价值：

MCP 不只是功能升级，而是范式革命——从“写代码去对接工具”，进化到“发布协议来吞并工具链”。

### MCP 安装指南

MCP 主要有两种安装方式。

#### 方式一：使用命令直接安装

-s 参数：指定配置文件存储位置，user 代表全局，local 代表项目。

-e 参数：设置环境变量。

以火抓取（Firecrawl）为例，这是个强大的爬虫工具。把 YOUR_API_KEY 换成你自己的 Firecrawl API Key：

claude mcp add firecrawl -s user -e FIRECRAWL_API_KEY=YOUR_API_KEY -- npx -y firecrawl-mcp

#### 方式二：使用 SSE 方式安装

官方目前支持 SSE 方式，也就是 HTTP 流方式。

SSE 意味着服务器在远端，也就是常说的云端，别人已经配置好，你只需通过客户端连接即可。

之前用 command 参数配置的，都是在本地电脑上启动服务。

官网支持：https://www.anthropic.com/partners/mcp

[PRE2]

拿高德地图做例子，它支持 SSE 模式。

高德地图（SSE 模式）

地址：https://lbs.amap.com/

claude mcp add --transport sse mcp_server_amap https://mcp.amap.com/sse?key=you-api-key

测试一下：天津最近天气如何

[PRE3]

输出结果：

[PRE4]

### MCP 常用命令汇总

#### 查看 MCP 列表

[PRE5]

[PRE6]

#### 查看某个 MCP 的详细配置

[PRE7]

[PRE8]

#### 删除某个 MCP

[PRE9]

#### 查看 MCP 状态

命令如下：

[PRE10]

[PRE11]

就会显示 MCP 状态。

[PRE12]

## 三、Claude Code + MCP 生成爆款提示词

先解释一下下面截图里出现的“majunerp”，是我本名“majun”加上 IT 词汇“erp”组合而成的，成了我的用户名和目录名。

[PRE13]

本地实操的 Claude Code 环境是 Windows WSL，具体细节星球里其他圈友已经写得很详细，涵盖 Windows 和 Mac 版本，这里就不赘述了。后面统一使用 VS Code + Claude Code。

### 通过 AI Studio MCP 拆解爆款视频

这里选用的 AI 视频模型是 Veo3，通过 AI Studio 访问。

[PRE14]

申请 API Key

[PRE15]

[PRE16]

[PRE17]

安装 AI Studio MCP

[PRE18]

最近镜像站不稳定，所以切换到了 Kimi K2，这不是重点，效果如下图还不错。不清楚怎么切换的朋友可以找我。安装完成后如下：

[PRE19]

[PRE20]

下面是 Claude Code 命令，需要这份 PDF 的朋友可以联系我。

[PRE21]

基于上面抖音里的爆款视频进行拆解并生成提示词，大家看下（这个视频很有爱）：

[PRE22]

[俊哥AI的抖音 - 抖音_2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MhqfbL2GXorcinxrjdvcRSRgnmc)

[PRE23]

把中文名字最后改成英文名 jungeai.mp4，请求 MCP

[PRE24]

[PRE25]

[PRE26]

[PRE27]

VS Code + Claude Code 这组“王炸”组合已经无敌，生成的提示词如下：

[PRE28]

[PRE29]

### 安装 MCP 服务流程

如果需要安装其他 MCP 组件，步骤如下。

我推荐的 MCP 服务网站如下：

[PRE30]

安装命令如下

[PRE31]

点击这里获取 Key

[PRE32]

把 Key 记下来。

[PRE33]

最后拼成完整的安装命令：

claude mcp add --transport http  gemini  https://server.smithery.ai/@bsmi021/mcp-gemini-server/mcp?api_key=you_api_key&profile=scary-goat-GNR0oD

## 四、生成 AI 视频

可以看出 Claude Code 简直无敌，除了写代码还能生成提示词，把上面生成的提示词放到 Veo3 里生成视频，如下：

[PRE34]

大家可以播放看看，好可爱。

[PRE35]

[Baby_Kung_Fu_Master_s_Interview.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FG9HbQy28o0jSvxOHx7c5Se7nge)

最后

Claude Code + MCP：从写代码到构建流水线，其实能做很多事情，比如视频剪辑和短视频生成。

用自然语言驱动 AI 自动剪辑、生成短视频，暴力提升创作效率。

Vibe Working 已到来：告别机械劳动，用 AI 担任创意指挥官。

未来的工作比拼的是决策密度，而非劳动力密度，每个人都能用 Claude Code 抓热点、写剧本，自动化产出爆款内容。

**行动起来！用 AI 加速你的自动化！**

使用中遇到问题，或想了解更多 AI 自动化技巧，欢迎找我交流讨论！

感谢破局，感谢洋哥！一个人可以走得很快，但一群人才能走得更远！