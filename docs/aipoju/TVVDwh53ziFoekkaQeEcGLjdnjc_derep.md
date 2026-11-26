# Chrome + MCP + RPA：告别 AI 浏览器，让浏览器秒变 AI 助手

近期我把大部分精力都花在了 AI 编程项目和两个行动营的交付上，RPA 自动化好久没碰了。但心里总有个疑问：现在 AI 编程这么火，难道真的跟 RPA 没关系吗？当然不是。小红书、知乎、X、Reddit 等平台都能用这套方法！

# AI 浏览器大事记

![](img/53a1c5c5a06478dcf2f8bbdbf58b7ca7.png)

前几天科技圈有件大事，对这家公司来说可能是最好的归宿：拥有 Arc 和 Dia 两款 AI 浏览器的 The Browser Company，被 Atlassian 以 6.1 亿美元（约 43 亿人民币）收购。并入 Atlassian 后，公司依然独立运作。懂技术的朋友应该知道 Atlassian 的招牌产品：Jira、Confluence、BitBucket。Arc 浏览器隶属 The Browser Company，靠颠覆性体验积累了上百万高粘性用户；AI 浏览器 Dia 则在 6 月正式亮相。

说到 AI 浏览器，有没有替代品？当然有：新出的 Chrome MCP Server，配合 RPA，刚好补齐了自动化的“最后一公里”。

---

停止让重复劳动耗尽创造力！手动登录网站、抓取数据、制作报表……这种脏活累活，每天都在重复，早该自动化了。

今天带来硬核干货：用 Claude Code + Chrome MCP + RPA，打造一台全天候在线的浏览器智能助手。你一边喝咖啡，AI 就能自动生成运营报表、监控竞品动态，甚至直接帮你操作浏览器。

👉 为什么这套靠谱？

+   **全程本地跑**：所有操作在本地完成，不用担心数据泄露
+   **直接接管 Chrome**：沿用你日常的浏览器，保留所有登录状态和使用习惯
+   **20 多种操作**：截图、网络监控、书签管理、跨标签页搜索等通通支持
+   **可编程 + RPA 定时**：通过 Claude Code + RPA 命令行，实现全自动流水线

# 一、装 Claude Code

关于 Claude Code 的安装，可以参考之前星球文章，配置好国内大模型就行，门槛为零。这儿重点说说怎么对接破局官方平台，因为最近 CC 母公司因故把中国区禁用了，为了方便圈友，我专门写了这套对接教程，稳定有保障。

### 接模型

base url 地址是：https://breakout.wenwen-ai.com

问问平台（https://breakout.wenwen-ai.com/regi[问问API使用说明书](https://yunhefuture.feishu.cn/wiki/HqCUwFb6jiEJVEk2ll4c4RiJnqh)ter?aff=6sEV）的使用手册：

wenwen 平台加令牌，然后复制

![](img/64b57627e3c16e78802f75f87b71a5ea.png)

退出 ClaudeCode 模式，进控制台，输入如下命令做配置，最后切换到问问平台中转服务

![](img/48b801504d761d0213ecf280e553d2b6.png)

进 zcf 配置命令行后，分别输入 3 和 2 两个数字选项做配置，最后在配置项填入 api-url 和 api-key，如下图

```
npx zcf
```

选 3

![](img/18af61946485c84084807c54b0dbccbb.png)

选 2 修改配置

![](img/9097652f3f7a8c8179d8d506e22e2cef.png)

回主菜单，退出

![](img/5f3416bf079c4514b754bf19db0794b8.png)

已切到问问平台

![](img/769dbcfea1e6caf155d16280bcfa21a6.png)

测试成功

![](img/75b62188bbcf87eb1d9db6c4df934ae4.png)

![](img/2620b40ec2f8d12391d460c3b7d6cb8b.png)

# 二、Chrome MCP Server 是什么东西

别让浏览器自动化白白浪费时间！试试 Chrome MCP Server——能让 AI 直接接管浏览器，操作溜到飞起，效率提升不止一级！

👉 Chrome MCP Server 到底是啥？

简单说，这是一个基于 Chrome 插件的 MCP 协议服务器，能把浏览器变成 AI 的“傀儡”。你平时用的 Chrome（含登录态、配置、插件），全都能被 Claude 等 AI 助手直接调用，实现：

+   🤖 **自动化操作**：点击、填表、截图、爬数据……一句话搞定
+   🧠 **语义搜索 & 内容分析**：内置向量数据库，智能读懂网页内容
+   📑 **跨标签页协作**：AI 同时操作多个页面，上下文无缝切换
+   🔒 **完全本地运行**：隐私零泄露，敏感操作再也不怕传云端

🚀 跟传统方案（比如 Playwright）比，强在哪？

💡 核心功能一览（硬核玩家必看）：

1.  **20+ 工具支持**：截图、网络监控、书签管理、历史记录、交互操作……甚至能语义搜索网页内容
2.  **SIMD 加速**：WASM SIMD 优化向量运算，速度提升 4–8 倍
3.  **跨模型兼容**：不光是 Claude，任何 LLM（Cursor、Cherry Studio 等）都能接
4.  **流式 HTTP 通信**：响应快，支持实时交互

**📌 适用场景：**

+   **运营/数据分析**：自动抓竞品数据、生成报表、监控页面动态
+   **开发者**：调试页面、自动化测试、提取 API 数据
+   **日常办公**：整理书签、批量关标签、跨页面复制内容
+   **隐私敏感用户**：本地处理银行、企业数据，拒绝云端泄露

**总结一下：**

受够了 Playwright 的臃肿、Selenium 的反人类配置？或者单纯想彻底解放双手？Chrome MCP Server 值得一试。目前几乎吊打传统方案。

**⚠️ 注意：**

+   需要 Node.js ≥ 18.19.0，Chrome 最新版
+   暂不支持 WSL（仅 Win/Mac 原生）
+   配置略复杂，但 GitHub 有详细教程（搜 hangwin/mcp-chrome）

**行动起来就一个字：爽！** 浏览器自动化终于能听懂人话了（自然语言指令），这才是 2025 年该有的效率工具。

github 地址：https://github.com/hangwin/mcp-chrome

## 一）安装 mcp-chrome 浏览器插件

下载地址：https://github.com/hangwin/mcp-chrome/releases

下完之后，解压

![](img/a2cab0b89d8c89a04765154c82515bf9.png)

## 二）装插件

+   • 打开 Chrome，访问 chrome://extensions/，打开右上角“开发者模式”
+   作者用的是 Edge，效果一样，因为都是 Chrome 内核

![](img/d481ab56c298e3bb5a9561ac179f90d4.png)

+   • 开启“开发者模式”
+   • 点“加载已解压的扩展程序”，选你下载插件的位置

![](img/106dbad30a74eb482f14bbfd2884332f.png)

+   • 点右上角扩展程序，把插件置顶

![](img/d7c68a6a5e1e0d96decca7979bf3323b.png)

+   • 点插件图标打开插件，发现服务未连接

![](img/63950cc0a21af5b8f6b1b1b52754388c.png)

![](img/27f953dba1ba5e368244697d54a87091.png)

这是因为 mcp-chrome 服务其实还没启动，需要装这个服务，往下看！

## 三）装 mcp-chrome-bridge

安装指令：

```
npm install -g mcp-chrome-bridge
```

mcp-chrome-bridge 充当 Claude Code 和 插件之间的桥梁，装完后，跟上一步装的 Chrome 插件打通，这样 AI 就能操作装了插件的浏览器了

![](img/bd353135343e7fb8db4c743b6c10fc69.png)

服务装好后，直接在浏览器里点那个置顶的插件图标，一键连接，MCP Server 就通了！

更妙的是——插件界面直接帮你生成 MCP Server 的配置信息，点「复制配置」，就能接入任何支持 MCP 的客户端！

🚀 比如这些客户端：

+   **Cursor**、Trae
+   **Cherry Studio**、**LM Studio**（本地模型 playground）
+   甚至 **Dify**、**n8n**（自动化/低代码平台）也都能接！

**💡 今天咱们重点演示怎么把它对接到 Claude Code，用它来搞日常自动化——写周报、抓数据、处理文件……统统一句话搞定！**

👇 继续往下看，手把手带你接进去！

![](img/4ba9fb741e62c8f832d623c0dab9fb9d.png)

# 三、在 Claude Code 里加 MCP 服务

为什么选 Claude Code？

因为它是命令行工具，能直接输入 claude 指令执行任务，这意味着可以走定时任务自动化，不需要每天手动启动。

## 一）把 MCP Server 加进 Claude Code

得先把 MCP 加到 Claude Code，AI 才能帮你控制浏览器。

先在命令行终端输入 claude，然后输入 /quit 退出

这样，在系统用户目录下会自动生成一个 .claude.json 隐藏文件，打开就能看到 claude 的配置信息都在这儿

接着，在命令行输入如下指令，加我们的能操作浏览器的 MCP Server：

```
claude mcp add --transport http mcp-chrome http://127.0.0.1:12306/mcp --scope user
```

![](img/a81a07cd61435b14bd1ed45a1d1e76c0.png)

当然，加 MCP server 的方法很多，具体参考官方文档：

https://docs.anthropic.com/en/docs/claude-code/mcp#option-2%3A-add-a-remote-sse-server

输入：claude mcp list，看下已经加的 mcp 服务列表：

![](img/ce0c6d697c2a4fc6da2c5000acb7caf2.png)

进用户目录，找 .claude.json，看下添加的 mcp server：

![](img/0f5e19bb58352a942849b1b5b019a9b0.png)

## 二）Claude Code 用 MCP Server

先在命令行输入 claude 进去，再输入 /mcp 查看服务列表：

连按两次回车，就能看到 mcp 的 tools 列表：

mcp-chrome 提供了丰富的工具，能完成日常绝大多数自动化场景：

![](img/8221051873b4604a5b88cb2a449e3a08.png)

Chrome mcp 提供的工具

![](img/e88fc449360916c407315e5fea515a37.png)

![](img/d0f3255cc421d3b925264dcea7a2f075.png)

再按两次 esc 键，回到命令行输入界面

# 四、跑通 Claude Code + Chrome MCP

## 一）分析自媒体博主账号

```
帮我收集一下知乎博主的账号粉丝数，文章发布数量等账号信息，然后生成一份该博主的账号分析报告，博主 新智元
```

## 二）看结果

这个 MCP server 通过跑不同的 tools 完成了搜索、点击，找到了博主账号“新智元”的信息，并根据采集数据做了账号分析报告

执行过程调用了 chrome mcp

![](img/880374609a55d771fe9317913a0fbdbd.png)

浏览器自动打开

![](img/d865d8c70a3803e34f75afc5e09976f2.png)

继续进行

![](img/3faba2d4a663066a57f17455383d900e.png)

![](img/dc00010bc417ec09b93abf7b166b46da.png)

最后形成了完整账号分析报告

![](img/23321d14dca42b81577d4fee3713b78c.png)

# 五、用八爪鱼 RPA 堵上最后一公里

如上所述，如果只是靠 Claude 交互界面，手动发指令完成任务，不算真正的自动化。真正的自动化是要彻底解放双手。现在还剩最后一公里：让机器替我们给 AI 发指令。

## 一）命令行跑测试

Claude Code 允许通过命令的形式，在不进交互界面的情况下跟 AI 交互。下面还是拿上面的测试例子，用命令行指令让 Claude Code 执行任务：

```
claude --dangerously-skip-permissions -p 帮我收集一下“新智元”这个知乎博主的账号粉丝数，文章发布数量等账号信息，然后生成一份该博主的账号分析报告，并把这份报告保存到 D:\wample\coding\me\mcp-chrome 目录下
```

注意：--dangerously-skip-permissions 参数允许 Claude Code 跳过所有权限检查，-p 后面要跟你自己的提示词，得先在 Claude Code 里调试好，确保没问题，再用 -p 参数执行命令

命令行测试一下执行效果：

![](img/ea2bd9032630c3e09314c7b8c2e10939.png)

浏览器自动打开

![](img/72c86414c2441dafa9dc1cddb9e2f143.png)

![](img/f6e5f7363130ec694e5776a0409963ab.png)

## 二）看控制台结果

![](img/d73c0106cc2aff9e6e8f0fccd88f6629.png)

内容如下

![](img/27825d0698b54046675334e10642766c.png)

## 三）开八爪鱼 RPA

测试命令没问题后，接下来用八爪鱼 RPA，创建一个 RPA 应用，通过 DOS 指令，把上面那条指令填进去，让 RPA 帮你跑这个指令

![](img/1f0c9ff6cc8bda66b620762dcffbbf8a.png)

![](img/ddb482bfc6f37577846278c5003f55b1.png)

用定时触发器跑这个流程，就完成了完全自动化的闭环，不用每天手动执行指令了，每天指定时间自动触发任务

到这里，最后一公里完成～

# 六、结语

🔥 搞定！这套 Chrome MCP + Claude Code + RPA 的组合拳，你已经打通了。这意味着你亲手搭建了一套强悍的浏览器自动化系统，彻底告别手工重复操作，进入智能全自动时代。

🚀 效率直接拉满：你实现的不仅仅是“自动化”，而是工作效率的飙升。过去要你盯屏、手动采集、整理数据的繁琐工作，现在全部交给 AI 智能体 7×24 小时无人值守完成。

✨ **核心能力：**

+   **智能操控**：AI 能直接接管浏览器，完成点击、填写、跳转等操作，完全替代手工。
+   **数据感知**：能自动采集竞品数据、监控动态变化，并生成报告，让你更快掌握信息。
+   **全天候运行**：通过 RPA 设置定时任务触发命令行，实现真正的 24 小时不间断自动化运营。

👉 **立刻动手试试：**

+   把手头重复性的工作流程梳理一下，直接让 Claude Code 帮你自动化。
+   试着用自然语言下指令让 AI 操作浏览器，你会发现有多方便。

技术迭代很快，只停留在手动操作迟早会落后。掌握自动化，就是握紧了未来的生产力杠杆。