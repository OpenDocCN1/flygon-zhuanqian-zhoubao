# 零基础速懂MCP（第一部分）

最近刷AI圈动态，发现纳米AI上线了MCP工具箱，再结合龙哥和圈友之前的MCP分享，忍不住想问一句：MCP Server到底能用来做什么？

![图片.png](img/134efc81542594d274e438882663e8c2.png)

![图片.png](img/91ff2db64f5557a9d041472ee2f154bb.png)

# 一、MCP（模型上下文协议）到底是指什么

### 1、向DeepSeek请教

![图片.png](img/b9e3b103ea13b7af8dfd8b309c1f658e.png)

```

```

👉 回答记录：https://chat.deepseek.com/a/chat/s/8a2d86f9-2376-429a-a427-48bbce7f2548

> 提问MCP时，记得补全“Model Context Protocol”。之前我没带全称，模型就给出了很多其他名词的解释，很容易混淆。

下面是整理出的核心结论：

1. **本质**：MCP，全称Model Context Protocol，中文叫模型上下文协议，属于一种协议标准。
2. **作用**：让ChatGPT、Claude、DeepSeek等大模型能更方便地连接和使用工具、数据、系统。
3. **形象类比**：可以把它看作AI世界里的“USB接口”。

| 物理世界的USB接口 | MCP（模型上下文协议） |
| --- | --- |
| 给手机充电 | 让大模型读取电脑本地文档 |
| 接上耳机 | 对接数据库 |
| 插入U盘 | 访问GitHub网站 |
| 连接显示器 | 调用高德地图服务 |
| 插上音箱 | 调用XMind思维导图制作服务 |
| …… | …… |

4. **过去没有MCP时**：想让程序调用各平台功能，开发者得分别去开发者平台申请Key，再调用API。每新增一个工具，就要编写相关代码；要连接本地数据库，还需要写适配逻辑。

5. **有了MCP后**：按照MCP规范写一次，之后多个AI模型都能使用。

6. **常见应用场景**

| 应用场景 | 引入MCP后的效果 |
| --- | --- |
| 智能编程助手 | 告诉AI需求，它能直接读取GitHub代码，帮你修Bug |
| 数据分析 | 非技术人员也能用自然语言，让AI分析Excel数据 |
| 自动化工作流 | 比如让AI自动查天气、订机票、发邮件 |

### 2、在星球里搜一下

印象中星球有不少帖子提到这个，了解概念后，想看看圈友们在MCP上有什么有趣探索。

* 伟豪老师用Cursor配合Firecrawl MCP（开源Web爬虫工具），抓新闻，生成每日新闻日报海报。
* 胡汉三老师用Cursor和高德地图 MCP，约会场景快速得到两人之间的咖啡店列表。
* 闫小林老师用Trae和Figma MCP（设计平台），实现从UI设计到网页制作。
* 卫星老师研究了在Cline（VsCode插件）、Cursor、Windsurf中配置Github MCP，实现从Github获取仓库内容。
* 杰一学长自己制作安装了即梦MCP，并用这个批量生成图片。
* 伟豪老师利用Dify+MCP组合，解决了上传知识库回答数据不准的问题。
* 卫星老师在Cursor中使用mcp-hotnews-server，实现从平台获取热榜信息。
* 无名老师给出思路，MCP协议允许用户集成自定义工具到Cline（Github上开源的VsCode插件）上，打造一个可“无限扩展能力的”本地智能体平台。
* 十米老师试用了高德地图MCP来“规划上海2日亲子游”，用飞书云文档MCP将AI回复的内容传到自己的飞书云文档。

看下来感觉MCP没有想象中那么难，很多MCP都是准备好了的，直接选中使用就没事了。

![图片.png](img/91ff2db64f5557a9d041472ee2f154bb.png)

# 二、MCP实战之工具篇

在星球搜索过程中，除了MCP使用案例，还看见好多圈友发了对应的风向标。各个平台都有MCP广场，选哪个主要看你最熟悉哪个平台，如果没有熟悉的就选第一个。

### 1、MCP广场

例如：

* 纳米AI的智能体中的万能工具箱（电脑软件端）👉https://bot.n.cn/

![图片.png](img/88a02327d2326b1d2f44b3879fcd522a.png)

* 魔搭社区上线MCP广场 👉https://modelscope.cn/mcp

![图片.png](img/b2ec6769e6ecc94374f39f36a54e3857.png)

* 阿里云百炼 👉https://bailian.console.aliyun.com/?tab=mcp#/mcp-market

![图片.png](img/d35c3413f68a42da78abcf3529840ff9.png)

* 讯飞星辰 👉https://mcp.xfyun.cn/

![图片.png](img/10c745c8b46ce7e6f93e4a5b5ef84f47.png)

* 蚂蚁百宝箱的MCP专区，有支付宝 MCP Server（体验版）

![图片.png](img/7097066733ca2fef848bdc1a1bdcda6b.png)

### 2、编程小伙伴看这里

* MCP 官方文档：https://modelcontextprotocol.io/introduction
* GitHub MCP 服务器：https://github.com/github/github-mcp-server
* VS Code Agent Mode官方文档：https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode
* Trae 内置 MCP 市场 👉https://www.trae.com.cn/

![图片.png](img/214977a4ecaec78d9e1325b928a2d4c4.png)![图片.png](img/0b07aa7b7402f0e9ca918dec6bf27fa9.png)

* FastAPI-MCP，将FastAPI应用的接口转换为Model Context Protocol（MCP）工具

![图片.png](img/91ff2db64f5557a9d041472ee2f154bb.png)