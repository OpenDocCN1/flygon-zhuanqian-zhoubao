# ClaudeCode+MCP+RPA:抛弃AI浏览器，打通最后一公里让Chrome秒变智能助手

> 来源：[https://dxr9qmoialm.feishu.cn/docx/L0yVdrCBYofGghxT3Crcq9ZznJb](https://dxr9qmoialm.feishu.cn/docx/L0yVdrCBYofGghxT3Crcq9ZznJb)

俊哥最近一直在忙着AI编程及两个行动营交付工作，所以RPA自动化已经老久没关注了，然后我就想现在最火的AI编程难道就没有RPA的场景吗？答案显然不是。这套方法用在 小红书、知乎、X、Reddit上均可以！

# AI浏览器

![](img/53a1c5c5a06478dcf2f8bbdbf58b7ca7.png)

前几天科技界发生一件大事，对于这家技术公司可能是最好的安排！拥有Arc和Dia两款AI浏览器的The Browser Company，被企业协作软件公司Atlassian以6.1亿美元（约为43亿人民币）重金收购，公司并入Atlassian后仍将保持独立运作。技术出身的同学应该知道Atlassian的知名产品 jira,Confluence,BitBucket。The Browser Company旗下的Arc浏览器，以颠覆性的产品体验吸引了上百万高粘性用户。今年6月AI浏览器Dia发布。

谈到AI浏览器，我就在想有没有能替代AI浏览器的，答案是最近新出的chrome MCP server，结合RPA打通自动化最后一公里！

---

别再让重复劳动榨干你的创造力！​ 每天手动登录网站、抓数据、做报表，这种脏活累活早该自动化了。

今天给大家搞点**硬核干货**​：用 Claude Code +** Chrome MCP +R**PA打造一个24小时在线的浏览器智能助手，让你一边喝咖啡，一边让AI自动生成运营报表、监控竞品动态，甚至直接帮你操作浏览器。

**👉 为什么这玩意儿靠谱？​**

+   **本地化运行**​：所有操作都在本地完成，不用怕数据泄露

+   **无缝接管浏览器**​：直接利用你日常使用的 Chrome，保留所有用户习惯和登录状态

+   **支持20+种操作**​：包括截图、网络监控、书签管理、跨标签页搜索等等

+   **可编程+RPA定时任务**​：通过 Claude Code+RPA 命令行实现全自动流水线

# 一、安装 Claude Code

可以参考之前星球文章，安装 Cluade Code，并配置好国内大模型，无需任何门槛，这里就着重说下破局官方平台，因为最近CC母公司因一些原因把中国给禁用了，所以为了广大圈友方便，我这里特意写下对接破局官方平台，稳定有保障

### 对接模型

base url 地址是：https://breakout.wenwen-ai.com

问问平台（https://breakout.wenwen-ai.com/regi[问问API使用说明书](https://yunhefuture.feishu.cn/wiki/HqCUwFb6jiEJVEk2ll4c4RiJnqh)ter?aff=6sEV）的使用手册：

wenwen 平台添加令牌，然后复制

![](img/64b57627e3c16e78802f75f87b71a5ea.png)

![](img/48b801504d761d0213ecf280e553d2b6.png)

退出 ClaudeCode 模式进到控制台，输入如下命令进行配置后最终切换到问问平台中转服务

```
npx zcf
```

进到 zcf 配置命令行后 ，再分别输入 3 和 2 数字选项进行配置，最后在配置上 api-url api-key，如下截图所示

![](img/18af61946485c84084807c54b0dbccbb.png)

选 3

![](img/9097652f3f7a8c8179d8d506e22e2cef.png)

选 2 修改配置

![](img/5f3416bf079c4514b754bf19db0794b8.png)

返回主菜单，然后退出

![](img/769dbcfea1e6caf155d16280bcfa21a6.png)

已切换到问问平台

![](img/75b62188bbcf87eb1d9db6c4df934ae4.png)

测试成功

![](img/2620b40ec2f8d12391d460c3b7d6cb8b.png)

# 二、Chrome MCP Server到底是啥

别再让浏览器自动化浪费你的时间！​ **试试 Chro**me MCP Server——这玩意儿能直接让 AI 接管你的浏览器，操作骚到飞起，效率提升不止一个档次！

👉 什么是 Chrome MCP Server？​

简单说，它是一个基于 Chrome 插件的 MCP 协议服务器，能把你的浏览器变成 AI 的“傀儡”

。你日常用的 Chrome（包括登录态、配置、插件）全都能被 Claude 等 AI 助手直接调用，实现：

+   🤖 自**动化操作​**：点击、填表、截图、爬数据……一句话搞定

+   🧠 语**义搜索 & 内容分析​**：内置向量数据库，智能理解网页内容

+   📑 跨**标签页协作​**：AI 同时操作多个页面，上下文无缝切换

+   🔒 完**全本地运行​**：隐私零泄露，敏感操作再也不怕上传云端

🚀 和传统方案（比如 Playwright）比，强在哪？​

💡 核心功能一览（硬核玩家必备）：​

1.  **20+ 工具支持**​：截图、网络监控、书签管理、历史记录、交互操作……甚至能语义搜索网页内容

1.  **SIMD 加速**​：WASM SIMD 优化向量运算，速度提升 4–8 倍

1.  **跨模型兼容**​：不仅 Claude，任何 LLM（Cursor、Cherry Studio 等）都能接

1.  **流式 HTTP 通信**​：响应快，支持实时交互

**📌 适用场景：​**

+   **运营/数据分析**​：自动抓竞品数据、生成报表、监控页面动态

+   **开发者**​：调试页面、自动化测试、提取 API 数据

+   **日常办公**​：整理书签、批量关标签、跨页面复制内容

+   **隐私敏感用户**​：本地处理银行、企业数据，拒绝云端泄露

**总结一下**​：

如果你受够了 Playwright 的臃**肿、Sele**nium 的反人类配置，或者单纯想彻底解放双手，Chrome MCP Server 值得一试。目前几乎吊打传统方案

**⚠️ 注意**​：

+   需 Node.js ≥ 18.19.0，Chrome 最新版

+   暂不支持 WSL（仅 Win/Mac 原生）

+   配置略复杂，但 GitHub 有详细教程（搜 hangwin/mcp-chrome）

**搞起来就一个字：爽！​** 浏览器自动化终于能说人话了（自然语言指令），这才是2025年该有的效率工具

github地址：https://github.com/hangwin/mcp-chrome

## 一）安装mcp-chrome 浏览器插件

下载地址：https://github.com/hangwin/mcp-chrome/releases

下载完以后，解压

![](img/a2cab0b89d8c89a04765154c82515bf9.png)

## 二）安装插件

+   • 打开 Chrome 并访问 chrome://extensions/，并打开右上角的 开发者模式

+   俊哥用的edge，效果一样 ，因为都是chrome内核的

![](img/d481ab56c298e3bb5a9561ac179f90d4.png)

+   • 启用 "开发者模式"

+   • 点击 "加载已解压的扩展程序"，选择你下载插件的位置

![](img/106dbad30a74eb482f14bbfd2884332f.png)

+   • 点击右上角扩展程序并置顶插件

![](img/d7c68a6a5e1e0d96decca7979bf3323b.png)

+   • 点击插件图标打开插件，发现服务未连接

![](img/63950cc0a21af5b8f6b1b1b52754388c.png)

![](img/27f953dba1ba5e368244697d54a87091.png)

是因为mcp-chrome服务其实比并未启动，需要安装该服务，接着往下看！

## 三）安装 mcp-chrome-bridge

安装指令：

```
npm install -g mcp-chrome-bridge
```

mcp-chrome-bridge 相当于是充当了claude code 和 插件之间的桥梁，安装以后，和上一步安装的chrome插件打通，这样就可以让AI操作安装了插件的浏览器了

![](img/bd353135343e7fb8db4c743b6c10fc69.png)

服务装好之后，直接在浏览器里点开那个置顶的插件图标，一键连接，MCP Server 就通了！

更骚的是——插件界面连 MCP Server 的配置信息都给你生成好了，直接点击「复制配置」，就能把它接入任何支持 MCP 的客户端！

🚀 比如这些：

+   **Cursor**​ Trae

+   **Cherry Studio**、**LM Studio**​（本地模型 playground）

+   甚至 **Dify**、**n8n**​（自动化/低代码平台）也都能接！

**💡 今天咱们重点演示怎**么把它对接到 Claude Code，用它来搞定日常自动化——写周报、抓数据、处理文件……统统一句话搞定！

👇 继续往下看，带你实操手把手接进去！

![](img/4ba9fb741e62c8f832d623c0dab9fb9d.png)

# 三、在Claude Code 中添加MCP服务

为什么要选择Claude Code 呢？

因为他是命令行工具，我们可以直接通过输入 claude 的指令执行任务，这就意味着，可以通过定时任务自动化了，我们不需要天天手动启动任务了。

## 一）将MCP Server添加到claude code

我们需要先把MCP添加进Claude Code，这样才能让AI帮我们控制浏览器。

首先，命令行终端输入 claude ，然后，输入/quit 退出

这样，在我们系统的用户home下就会自动生成一个 .claude.json 的隐藏文件，打开后可以看到claude的配置信息都在这里

然后，我们在命令行输入一下指令添加我们的能操作浏览器的MCP Server：

```
claude mcp add --transport http mcp-chrome http://127.0.0.1:12306/mcp --scope user
```

![](img/a81a07cd61435b14bd1ed45a1d1e76c0.png)

当然，添加MCP server的方式很多，具体可以参考官方文档：

https://docs.anthropic.com/en/docs/claude-code/mcp#option-2%3A-add-a-remote-sse-server

输入：claude mcp list 看下已经添加的mcp 服务列表：

![](img/ce0c6d697c2a4fc6da2c5000acb7caf2.png)

进入用户目录下，找到 .claude.json 看下添加的mcp server：

![](img/0f5e19bb58352a942849b1b5b019a9b0.png)

## 二）Claude Code使用MCP Server

首先，命令行输入 claude 进入后，输入 /mcp 查看服务列表：

两次回车后，可以看到mcp 的 tools 列表：

mcp-chrome 提供了丰富的工具供我们完成日常绝大多数场景下的自动化：

![](img/8221051873b4604a5b88cb2a449e3a08.png)

Chrome mcp 提供的工具

![](img/e88fc449360916c407315e5fea515a37.png)

![](img/d0f3255cc421d3b925264dcea7a2f075.png)

可以再按两次esc 键回退到命令行输入界面

# 四、测试cc+chrome mcp

## 一）分析自媒体平台博主账号信息

```
帮我收集一下知乎博主的账号粉丝数，文章发布数量等账号信息，然后生成一份该博主的账号分析报告，博主 新智元
```

## 二）分析结果

这个 MCP server通过执行不同的tools完成了搜索，点击，找到了博主账号 新智元的信息，并根据采集到的数据形成了账号分析报告

执行过程 调用了chrome mcp

![](img/880374609a55d771fe9317913a0fbdbd.png)

浏览器自动打开

![](img/d865d8c70a3803e34f75afc5e09976f2.png)

继续进行

![](img/3faba2d4a663066a57f17455383d900e.png)

![](img/dc00010bc417ec09b93abf7b166b46da.png)

最后形成了整体账号分析报告

![](img/23321d14dca42b81577d4fee3713b78c.png)

# 五、通过八爪鱼RPA打通最后一公里

如上，如果仅仅只是通过claude交互界面，手动发出指令，完成任务，这不叫自动化，真正的自动化要完全解放我们的双手，现在还剩最后一公里，那就是：让机器替我们给AI发出指令。

## 一）命令行执行测试

claude code 允许我们通过命令的的形式，在不进入他的交互界面与AI交互，下面还是以上面的测试例子，来通过命令行指令让 claude code 执行任务：

```
claude --dangerously-skip-permissions -p 帮我收集一下“新智元”这个知乎博主的账号粉丝数，文章发布数量等账号信息，然后生成一份该博主的账号分析报告，并把这份报告保存到 D:\wample\coding\me\mcp-chrome 目录下
```

注意：--dangerously-skip-permissions 参数是允许 claude code 跳过所有权限检查 -p 后面要跟上你自己的提示词，需要先在claude code 里面调试好，确保运行没问题，再通过 -p 参数执行命令

命令行测试一下执行效果：

![](img/ea2bd9032630c3e09314c7b8c2e10939.png)

浏览器自动打开

![](img/72c86414c2441dafa9dc1cddb9e2f143.png)

![](img/f6e5f7363130ec694e5776a0409963ab.png)

## 二）控制台执行结果

![](img/d73c0106cc2aff9e6e8f0fccd88f6629.png)

内容如下

![](img/27825d0698b54046675334e10642766c.png)

## 三）打开八爪鱼RPA

测试命令没问题后，接下来通过八爪鱼RPA，创建一个RPA应用，通过dos指令，填入以上指令，让RPA帮我们执行这个指令

![](img/1f0c9ff6cc8bda66b620762dcffbbf8a.png)

![](img/ddb482bfc6f37577846278c5003f55b1.png)

用定时触发器执行这个流程，这样就完成了完全自动化的闭环，不用每天手动执行指令了，每天指定时间自动触发执行任务

到这里，最后一公里完成~

# 六、结语

🔥搞**定！​ **这套 C**hrome MCP +** Claude Code + RPA 的组合拳，你已经完整打通了。这意味着你亲手搭建了一套强悍的浏览器自动化系统，彻底告别手工重复操作，进入了智能全自动时代。

🚀效**率直接拉满​****：你实现的不仅**仅是“自动化”，而是工作效率的飙升。过去需要你盯屏、手动采集、整理数据的繁琐工作，现在全部交给AI智能体7x24小时无人值守完成。

✨**核心能力**​：

+   **智能操控**​：AI能直接接管你的浏览器，完成点击、填写、跳转等一系列操作，完全替代手工。

+   **数据感知**​：它能自动采集竞品数据、监控动态变化，并生成报告，让你更快掌握信息。

+   **全天候运行**​：通过RPA设置定时任务触发命令行，实现真正的24小时不间断自动化运营。

👉立**刻动手试试​**：

+   把你手头那些**重复性的工作流程**梳理一下，直接让Claude Code帮你自动化。

+   尝试用**自然语言下指令**让AI操作浏览器，你会发现它的便利。

技术迭代非常快，只停留在手动操作迟早会落后。 掌握自动化，就是握紧了未来的生产力杠杆。