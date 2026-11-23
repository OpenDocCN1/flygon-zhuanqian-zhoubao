# ClaudeCode+mcp快速起号：生成油管千万播放的ai视频

> 来源：[https://dxr9qmoialm.feishu.cn/docx/SnredfvrboHvaKxHqWRcAzzanns](https://dxr9qmoialm.feishu.cn/docx/SnredfvrboHvaKxHqWRcAzzanns)

大家好，我是刚加入破局行动家2个月的俊哥，之前在互联网头部大厂字节跳动，国央企有超过15年互联网与云计算⾏业经验，涵盖 IaaS、PaaS、SaaS 公有云混合云容器微服务与⼈⼯智能应⽤，目前深耕AI企培，AI编程及出海落地，立志把AI真正落地赋能给有需要的客户，实现降本增效。

今天我们继续分享干货，本身俊哥是技术出身，i人一个，最近几天因为一些事情导致有些emo，好在有洋哥在，及时帮我进行了心理建设，感谢洋哥感谢破局，更加深了我做下去的决心，这个时代能遇到贵人不容易。

还有个细节 上次分享里我发的截图里 appid和key 都没有打码，感谢西羊石团队的小石提醒，否则俊哥现在api都该欠费了。

# 一、爆款风向标

最近洋哥和破局一直要深耕出海方向, 我最近没事就浏览外网发现如下爆款风向标，油管超千万播放的AI婴儿，抖音点赞30万，数据都非常夸张，哪怕没有流量主或者YPP， 你就是卖账号，这种最原始的生意，以这种起号方式，也是不错的商业闭环，除此之外我在想claudecode+mcp除了写代码 其实还有其他功能。

youtube：

![](img/03a10f513f0be47d148eccc58f9e05c5.png)

国内抖音：

![](img/a427e050b604bc014b1bf828ee5d20e2.png)

我们书归正传，今天主题是ClaudeCode+mcp

怕有些圈友看不太懂，今天我就细化下mcp这块

# 二、mcp产生及其安装

## 为什么需要 MCP（Model Context Protocol）

### MCP：终结 AI 工具链的“黑暗时代”​

#### 1. 为什么需要 MCP？​

+   Function Calling 已死​：

+   传统 Function Calling = 手写胶水代码，每次对接新工具都要重造轮子；

+   MCP = 工具链的 USB-C 接口，插上即用，协议即生产力。

#### 2. 四大痛点，一刀斩断

+   上下文碎片化

+   旧模式：每个工具自建上下文管道 → 重复造轮子，兼容性地狱；

+   MCP 解法：​结构化注入 + 跨会话状态持久化，一次定义，全域流通。

+   模型切换成本

+   旧模式：GPT-4 切 Gemini = 重写 80% 对接代码；

+   MCP 解法：​协议抽象层，换模型如同换 SIM 卡，5 分钟完成迁移。

+   安全与隐私失控

+   旧模式：LLM 可能扫荡整个文件系统 → 数据越狱风险；

+   MCP 解法：​权限熔断机制，仅开放当前文件/API 白名单，敏感数据物理隔离。

+   工具链整合反人类

+   旧模式：编译器/Linter/API 工具各自为战 → 缝合怪架构；

+   MCP 解法：​工具链吞并协议，本地工具秒变 AI 可调用的“原子能力”。

#### 3. MCP 的本质：AI 的“神经系统”​

+   标准化中间层 = 切断应用与模型的 强耦合；

+   Claude Code 的核武器​：

+   连接外部工具如 吸星大法，吞并开发环境、云服务、硬件设备；

+   协议即 霸权，终结碎片化，定义下一代 AI 工程标准。

终极价值​：

MCP 不是功能升级，是 范式革命 —— 从“写代码接工具”进化到“发协议吞工具链”。

## MCP安装

mcp 的安装方式安装主要有以下2种

### 方式一：直接使用命令安装

-s 参数：表示执行配置文件的存储位置  user：全局  local：项目

-e 参数：设置环境变量

比如 firecrawl这个是超强的爬虫工具

需要把 YOUR_API_KEY 替换为你实际的 Firecrawl API key

claude mcp add firecrawl -s user -e FIRECRAWL_API_KEY=YOUR_API_KEY -- npx -y firecrawl-mcp

### 方式二：使用 SSE 方式安装

目前官方支持 SSE 的方式，也就是 HTTP stream 的方式

SSE 表示服务器在远程，也就是我们常说的云端使用，别人已经帮你配置好，你通过客户端直接连接就行。

前面之前配置的有 command 的参数，都是会在本地配置的电脑启动服务的

官网支持：https://www.anthropic.com/partners/mcp

![](img/2f462c144d4671b869ace8aa870f3928.png)

这里拿高德地图举例，他是支持 SSE 模式的。

高德地图（SSE）

地址：https://lbs.amap.com/

claude mcp add --transport sse mcp_server_amap https://mcp.amap.com/sse?key=you-api-key

测试：最近天津的天气怎么样

![](img/d070e4d4991ba4883f0b26fb21e18a86.png)

输出：

![](img/5280fec3847bbbeaa95dc6ca2af433c2.png)

## MCP 常用命令

### 查看MCP列表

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

### 查看 mcp 状态

命令如下：

```
/mcp
```

![](img/97cb5df7efe14f265c353dde0460d4d1.png)

就会显示 mcp 的状态

![](img/6793a2db42016ce20eedb79726edca51.png)

# 三、ClaudeCode+mcp生成爆款提示词

我解释下 下面截图里有majunerp的含义，是俊哥本名的拼音majun 又加了个 erp这个IT单词 构成了 我的用户名及目录

![](img/5bce587ab4e30870acf6ef36a13a7b58.png)

本地实操的claudeCode 安装环境(windows wsl),具体细节 请见星球其他圈友 都有很详细的实操，包括windows和mac版本，这里我就不在赘述了，后面所有都统一使用vscode+ClaudeCode

## 通过aistudio mcp拆解爆款视频

这里ai视频 选用veo3 大模型 通过aistudio访问

![](img/be5cb7d34bd89cd15eaf0154a031c15b.png)

申请api key

![](img/70730c356051e1edd049291897361703.png)

![](img/2e7212a3f85d061687749660e57386ab.png)

![](img/6b148db6adc14a0ec197a5d60a0d8216.png)

安装 aistudio mcp

![](img/4f1fac7099aca562bb72231517365b53.png)

最近之前的镜像站一直在抽风，所以切到kimi k2了 这个不是咱的重点，效果如下图还可以，不知道怎么切换的小伙伴可以找我。最后装完如下

![](img/af403e757045fa044ce53ab95b55237a.png)

![](img/1b04d47f43ac3c203ba40a183bd029c0.png)

其中ClaudeCode命令如下，有需要这个pdf的圈友可以联系我

![](img/84db6dd450db8b030f1189d0166ffb47.png)

根据上面抖音中的爆款视频进行拆解并生成提示词，大家可以看下(视频好有爱)

![](img/b188dbb60ef3961c0c335816f01e0864.png)

[俊哥AI的抖音 - 抖音_2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MhqfbL2GXorcinxrjdvcRSRgnmc)

![](img/c9b14789b3f8f907b05cdcd1fa8b45dd.png)

把中文名字最后改成英文名 jungeai.mp4, 请求mcp

![](img/5cdafc2ba534d0c2e02c675424f6a06f.png)

![](img/af324109d93dd86279995cf858f96b02.png)

![](img/ccd5b6b738663782ca4dbd661d4cf317.png)

![](img/79817c3c0e3426c6eeaf8465f466674e.png)

vscode+claudeCode 王炸组合已经无敌了  生成提示词如下

![](img/78af199374263f2406c11651ddea0848.png)

![](img/71ab16a5ea7f93b11c573df935dd8453.png)

## 安装mcp服务流程

如果需要安装其他mcp组件步骤如下

俊哥推荐 mcp 服务网站如下

![](img/beba8242530df42bce231ea195e60088.png)

安装命令如下

![](img/62bd785c90085aa8c880eeff2a61437f.png)

点击这里获得key

![](img/78b7f8e83a003331111adc4a2f8874c8.png)

把key考下来

![](img/73270391029a64231bd8606d894865db.png)

最后拼成完整的安装命令

claude mcp add --transport http  gemini  https://server.smithery.ai/@bsmi021/mcp-gemini-server/mcp?api_key=you_api_key&profile=scary-goat-GNR0oD

# 四、生成ai视频

可以看到claudecode简直无敌了 ，除了写代码还能产生提示词,把上面生成的提示词 在veo3里去生成视频如下

![](img/fd5391a7126e24a596975d3daf07995a.png)

大家可以播放看下 好可爱

![](img/a8d50ad58548abe7a1ddc271a3adba80.png)

[Baby_Kung_Fu_Master_s_Interview.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FG9HbQy28o0jSvxOHx7c5Se7nge)

最后

Claude Code + MCP：从写代码到造流水线， 其实可以干很多工作，比如剪辑和生成短视频。

用自然语言驱动AI自动剪辑、生成短视频，暴力提升创作效率

Vibe Working已来：告别机械劳动，用AI做创意指挥官

未来工作拼的是决策密度，不是劳动力密度， 每个人都能用ClaudeCode抓热点、生成剧本，自动化生产爆款内容

**行动起来！用AI加**速你的自动化！​

如果在使用中遇到问题，或者想了解更多AI自动化技巧，​欢迎找俊哥交流讨论​！

感谢破局，感谢洋哥！ 一个人可以走的很快，但一群人才能走得更远！