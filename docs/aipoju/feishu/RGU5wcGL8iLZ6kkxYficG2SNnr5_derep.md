# AI 视频起号实操：Claude Code + MCP 打造油管爆款

来源：https://dxr9qmoialm.feishu.cn/docx/SnredfvrboHvaKxHqWRcAzzanns

各位好，我是XXX。加入赚钱行动家社群也将近两个月。此前在字节跳动等头部互联网企业任职，并在国资央企累计了十五年以上的互联网与云计算从业经验，涵盖 IaaS、PaaS、SaaS、公有云、混合云、容器、微服务以及人工智能应用等方向。目前专注于 AI 企业培训、AI 编程及出海落地，希望将 AI 真正落地，赋能有需要的客户，实现降本增效。

今天继续分享实操干货。本人技术出身，属于内向型人格，最近因一些私人事情情绪有些低落，幸好有龙哥及时帮我做心理疏导，特此感谢龙哥与赚钱社群，也让我更坚定了继续前行的决心，在这个时代遇到贵人实属不易。

还要提一个细节：上次分享的截图里 appid 和 key 没有打码，多谢西羊石团队的小石提醒，要不然俊哥的 API 可能已经欠费了。

# 一、爆款风向标：AI 视频起号新机会

龙哥和赚钱社群近期持续深耕出海方向。我闲暇时会浏览海外网络，注意到以下爆款信号：油管上有 AI 婴儿内容播放量突破千万，抖音同类视频点赞超过 30 万，数据非常惊人。即便没有流量分成或 YPP，单纯通过账号交易，这种最基础的商业模式也能形成闭环。除此之外，Claude Code + MCP 的作用远不止于编写代码。

油管：

![](img/03a10f513f0be47d148eccc58f9e05c5.png)

国内抖音：

![](img/a427e050b604bc014b1bf828ee5d20e2.png)

言归正传，今天的主题是 Claude Code + MCP。

考虑到部分朋友对 MCP 还不太熟悉，今天我会把这部分内容讲得更细致一些。

# 二、MCP 来龙去脉与安装方法

## 为什么要引入 MCP？

### 一、MCP 存在的必要性

Function Calling 时代已过：

过去的函数调用方式等于人工编写胶水代码，每接入一个新工具都得从头开始；而 MCP 相当于工具链的“通用接口”，插上即用，协议本身就是生产力。

### 二、四大核心痛点，一击即破

**上下文碎片化**

旧模式：各工具各自搭建上下文通道 → 反复造轮子，兼容性一团糟；

MCP 方案：结构化注入 + 跨会话状态持久化，定义一次，全局流通。

**模型更换成本高**

旧模式：从 GPT-4 切换到 Gemini = 重写 80% 对接代码；

MCP 方案：协议抽象层，换模型像换 SIM 卡一样简单，5 分钟就能迁移完成。

**安全与隐私失控**

旧模式：大模型可能扫描整个文件系统 → 存在数据越界风险；

MCP 方案：权限熔断机制，只开放当前文件或 API 白名单，敏感数据物理隔离。

**工具链整合反直觉**

旧模式：编译器、Linter、API 工具各自分立 → 堆砌式架构；

MCP 方案：工具链合并协议，本地工具立刻变成 AI 可调用的“原子能力”。

### 三、MCP 的本质：AI 的“神经系统”

标准化中间层 = 切断应用与模型的强耦合；

Claude Code 的“核武器”：

连接外部工具，如同“吸星大法”，兼并开发环境、云服务、硬件设备；

协议即霸权，终结碎片化，定义下一代 AI 工程标准。

终极价值：

MCP 并非功能升级，而是范式革命——从“写代码接入工具”进化到“发布协议吞并工具链”。

## MCP 安装指南

MCP 安装主要有 2 种方式

### 方式一：命令行安装

-s 参数：指定配置文件的存放位置，user 代表全局，local 代表项目；

-e 参数：设置环境变量。

以 firecrawl 这个强大的爬虫工具为例，请将 YOUR_API_KEY 替换成你自己的 Firecrawl API Key：

claude mcp add firecrawl -s user -e FIRECRAWL_API_KEY=YOUR_API_KEY -- npx -y firecrawl-mcp

![](img/2f462c144d4671b869ace8aa870f3928.png)

### 方式二：SSE 安装

官方也支持 SSE 模式，即 HTTP 流方式。SSE 意味着服务器部署在远端，也就是我们常说的云端，他人已完成配置，你通过客户端直接连接即可。

之前带 command 参数的配置，都是在本地机器上启动服务。

官方支持页面：https://www.anthropic.com/partners/mcp

![](img/2f462c144d4671b869ace8aa870f3928.png)

以高德地图为例，它支持 SSE 模式。

高德地图（SSE）

地址：https://lbs.amap.com/

claude mcp add --transport sse mcp_server_amap https://mcp.amap.com/sse?key=you-api-key

测试：天津最近天气怎么样

![](img/d070e4d4991ba4883f0b26fb21e18a86.png)

输出：

![](img/5280fec3847bbbeaa95dc6ca2af433c2.png)

## MCP 常用命令速查

### 查看 MCP 列表

```
claude mcp list
```

![](img/c9446ac469de0e52429fbb96fffe2801.png)

### 查看某个 MCP 的详细配置

```
claude mcp get playwright
```

![](img/341f62bfeff7bcd03d7228024f334cca.png)

### 删除某个 MCP

```
claude mcp remove &quot;playwright&quot; -s user
```

### 查看 MCP 运行状态

执行命令：

```
/mcp
```

![](img/97cb5df7efe14f265c353dde0460d4d1.png)

即可查看 MCP 状态

![](img/6793a2db42016ce20eedb79726edca51.png)

# 三、Claude Code + MCP 生成爆款提示词

先解释一下下方截图里的 majunerp 是什么意思：是我本名 majun 加上 IT 单词 erp 组成的，构成了我的用户名和目录。

![](img/5bce587ab4e30870acf6ef36a13a7b58.png)

本地实操环境为 Windows WSL，详细步骤星球里其他圈友已经写得很清楚，涵盖 Windows 和 Mac 版本，这里就不赘述了。后面统一使用 vscode + Claude Code。

## 通过 AI Studio MCP 拆解爆款视频

这里选用 Veo3 大模型，通过 AI Studio 访问。

![](img/be5cb7d34bd89cd15eaf0154a031c15b.png)

申请 API Key

![](img/70730c356051e1edd049291897361703.png)

![](img/2e7212a3f85d061687749660e57386ab.png)

![](img/6b148db6adc14a0ec197a5d60a0d8216.png)

安装 AI Studio MCP

![](img/4f1fac7099aca562bb72231517365b53.png)

之前的镜像站一直不稳定，所以切换到了 Kimi K2，这不是重点，效果如下图还不错，不会切换的朋友可以找我。安装完成后如下

![](img/af403e757045fa044ce53ab95b55237a.png)

![](img/1b04d47f43ac3c203ba40a183bd029c0.png)

下面是 Claude Code 命令，需要这份 PDF 的朋友可以找我。

![](img/84db6dd450db8b030f1189d0166ffb47.png)

根据上面抖音里的爆款视频进行拆解并生成提示词，大家可以看看（这个视频真有爱）

![](img/b188dbb60ef3961c0c335816f01e0864.png)

[XXXAI的抖音 - 抖音_2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MhqfbL2GXorcinxrjdvcRSRgnmc)

![](img/c9b14789b3f8f907b05cdcd1fa8b45dd.png)

把中文名字最后改成英文名 jungeai.mp4，然后请求 MCP

![](img/5cdafc2ba534d0c2e02c675424f6a06f.png)

![](img/af324109d93dd86279995cf858f96b02.png)

![](img/ccd5b6b738663782ca4dbd661d4cf317.png)

![](img/79817c3c0e3426c6eeaf8465f466674e.png)

vscode + Claude Code 这组“王炸”组合无敌了，生成的提示词如下

![](img/78af199374263f2406c11651ddea0848.png)

![](img/71ab16a5ea7f93b11c573df935dd8453.png)

## 安装 MCP 服务流程

如果需要安装其他 MCP 组件，步骤如下

俊哥推荐的 MCP 服务网站如下

![](img/beba8242530df42bce231ea195e60088.png)

安装命令如下

![](img/62bd785c90085aa8c880eeff2a61437f.png)

点击这里获取 Key

![](img/78b7f8e83a003331111adc4a2f8874c8.png)

把 Key 记下来

![](img/73270391029a64231bd8606d894865db.png)

完整命令：

claude mcp add --transport http  gemini  https://server.smithery.ai/@bsmi021/mcp-gemini-server/mcp?api_key=you_api_key&profile=scary-goat-GNR0oD

# 四、生成 AI 视频

可以看到 Claude Code 简直无敌，除了写代码还能生成提示词，把上面生成的提示词放到 Veo3 里生成视频，如下所示

![](img/fd5391a7126e24a596975d3daf07995a.png)

大家可以播放看看，好可爱

![](img/a8d50ad58548abe7a1ddc271a3adba80.png)

[Baby_Kung_Fu_Master_s_Interview.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FG9HbQy28o0jSvxOHx7c5Se7nge)

最后

Claude Code + MCP：从写代码到构建流水线，其实可以处理很多工作，比如视频剪辑和短视频生成。

用自然语言驱动 AI 自动剪辑、生成短视频，大幅提升创作效率

Vibe Working 已经到来：告别机械劳动，用 AI 担任创意指挥官

未来的工作比拼的是决策密度，而不是劳动力密度，每个人都能用 Claude Code 捕捉热点、撰写剧本，自动化生产爆款内容

**行动起来！用 AI 加速你的自动化！**

使用中遇到问题，或想了解更多 AI 自动化技巧，欢迎找俊哥交流讨论！

感谢赚钱，感谢龙哥！一个人可以走得很快，但一群人才能走得更远！
