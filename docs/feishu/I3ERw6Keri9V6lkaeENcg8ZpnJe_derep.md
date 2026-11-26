# 🛰️读书 MCP 本地部署：用 Cursor 搭建私人读书知识库

> 来源：https://ult16lvzhl.feishu.cn/docx/TjQ5dAhMyoD6TixoWpUcxY7wnWN

> 嗨，我是XXX，赚钱精英教练，长期专注 RPA、智能体以及 AI 编程方向。本期要跟大家分享一款我亲手打磨的 AI 小工具。

>

> 你是否希望 Cursor 能帮你把🛰️读书里的笔记自动梳理，实现跨书籍的知识关联，让检索、记忆与应用都更高效？这套 MCP 方案正好可以做到。

>

> 全套工具安装包已上传至夸克网盘：[点击下载](https://pan.quark.cn/s/0dfc05982adb)

>

> 实操过程中如果遇到问题，欢迎到星球评论区留言交流。

>

> 如果这期内容对你有帮助，记得点个赞。后续我会继续更新“最强 AI 工具”系列。

>

> 顺便说一句，AI 编程真的很实用，最近我也开发了不少有趣的小工具，后续会持续分享。

>

> 小提示：如果你已经是 MCP 资深玩家，可以直接跳到第 2 章，开始动手实操。

# 1、认识🛰️读书 MCP 服务端

## 1）MCP 协议是什么

### 1、MCP 是什么

MCP 的全称是 Model Context Protocol，是一套专门为大语言模型设计的通讯标准。通俗地说，它让 AI 能够借助 API 跟外部系统“对话”，跳出训练数据的局限，去处理原本无法完成的任务。

### 2、MCP 的核心功能

1. **能力扩展**：AI 可以调用外部工具、数据源和服务，不再被训练数据的边界所限。

1. **实时联动**：模型能与实时系统对接，抓取最新消息，或者直接执行即时操作。

1. **自定义扩展**：开发者能自建 MCP 服务器，赋予模型垂直领域能力。

1. **统一接口**：一套标准协议，让各种工具与大模型无缝对接。

### 3、MCP 在 Cursor 中的作用

Cursor 是一款内置 AI 功能的代码编辑器，它借助 MCP 与外部服务建立连接：

1. **注册服务器**：用户可以在 Cursor 里配置、注册自己的 MCP 服务器。

1. **调用功能**：你在 Cursor 提问或下达任务时，它会走 MCP 协议去调用对应服务。

1. **结果回显**：服务器返回的内容会直接整合进 Cursor 的对话窗口，供你查看。

### 4、常见 MCP 平台推荐

这里列出几个常见的 MCP 服务平台，方便你查找和接入。

#### 1）MCPSO

+   **网址**: https://mcpso.com

+   **定位**: 提供联网搜索能力的 MCP 服务

+   **特点**:

+   实时抓取网络信息

+   可接入支持 MCP 的编辑器

+   无需本地部署，开箱即用

#### 2）MCP Hub

+   **网址**: https://mcphub.dev

+   **定位**: MCP 服务聚合与发现平台

+   **特点**:

+   列出多种 MCP 服务并附评分

+   帮你发现并连接不同服务

+   提供文档和使用说明

#### 3）ModelScope MCP

+   **网址**: https://www.modelscope.cn/mcp

+   **定位**: MCP 服务目录与发现平台

+   **特点**:

+   提供 MCP 服务列表与评级

+   支持发现并接入不同服务

+   附带文档与使用指南

## 2）🛰️读书 MCP Server 核心特点

> mcp-server-weread 是专门为🛰️读书打造的 MCP 服务端程序，能把你的书籍、笔记、划线等数据，提供给支持 MCP 的大模型客户端（比如 Cursor、Claude Desktop）使用。

>

> 这是一款基于 MCP 协议的自定义服务器，主要特点如下：

>

1.  **数据接入**：凭 Cookie 登录你的🛰️读书账号，读取书籍、笔记和划线。

1.  **知识检索**：用自然语言就能查个人阅读记录和笔记。

1.  **跨书整合**：打破书本界限，按主题或关键词汇总知识。

1.  **笔记生成**：根据划线和评论，自动产出结构化读书笔记。

1.  **私密安全**：本地部署，数据不外传，隐私有保障。

### 1、主要功能点

+   拉取🛰️读书书架

+   在书架里搜索图书

+   导出图书笔记与划线

+   抓取热门书评

+   按章节梳理笔记和划线

+   对接支持 MCP 的大模型客户端

### 2、主要工具

![](img/6b179535078e73103d55fb88a5b52e46.png)

### 3、主要技术栈

+   Node.js

+   TypeScript

# 2、搭建步骤

下面我带大家一步步完成整个部署。

![](img/c665ede2ff8d1b1df75ed42aa66135ca.png)

> **重点提醒：本地部署更安全、更私密**

>

+   **数据隐私**：🛰️读书 MCP Server 本地部署，避免敏感 Cookie 暴露给第三方

+   **个人使用**：配置面向个人场景，不对外共享

## 1）安装 Node.js

MCP Server 基于 Node.js 开发，属于 JavaScript/TypeScript 项目，必须装 Node.js 运行环境才能跑起来。

去官网 https://nodejs.org/en，点 Download Node.js（LTS），下载后一直下一步安装就行。

![](img/3b8bcf60f33c94c89b3d4680ff9e3c47.png)

![](img/b44f50594c9f15fae76b7c59603e4de8.png)

[node-v22.16.0-x64.msi](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Rg23bpjbHoWlHAxcb3Hc5oygn8c)

## 2）安装 Git

Git 是分布式版本控制工具，克隆🛰️读书 MCP Server 项目时需要它。

如果你直接用我提供的工具包里的项目，这步可以跳过。

去 https://git-scm.com/downloads 下载 Git，安装时一直下一步即可。

![](img/f52c21262468f54ab145df7b67bb222f.png)

![](img/77c1b62932b0bedf59b321cb55818a61.png)

[Git-2.49.0-64-bit.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HdYYbBzieoFs1bxrCRdcX1dpnQb)

## 3）安装 Cursor

Cursor 是建立在 VSCode 基础上的 AI 增强代码编辑器，在 MCP 生态里很重要。

1.  **MCP 客户端支持**

    +   **原生 MCP 支持**：Cursor 是少数原生支持 MCP 协议的编辑器，能直接连 MCP 服务（例如🛰️读书 MCP Server）。

    +   **集成体验**：无缝集成 MCP 服务，写代码时也能直接调用服务提供的信息。

1.  **AI 辅助编程功能**

    +   **智能代码补全**：根据上下文给出精准代码建议。

    +   **代码生成**：用自然语言描述就能生成代码片段或整个函数。

    +   **代码解释**：讲解复杂代码段，帮你理清逻辑。

非强制用 Cursor，Trae 等其他编辑器也可以。

下载：https://www.cursor.com/cn，安装时一直下一步即可。

![](img/bcd43fc52a46d79822c361964a875757.png)

![](img/8c4b1a91db0d55b3ca81828fbccf0bca.png)

[CursorUserSetup-x64-1.0.0.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Pkc1bP7fso8jq5x8YPecoVqjntd)

## 4）安装🛰️读书 MCP 项目

+   **Windows**：以管理员身份运行命令提示符或 PowerShell

### 1、克隆项目

```
## 
git clone https://github.com/freestylefly/mcp-server-weread.git
```

当然，也可以用我文章最前面提供的工具包，我都放里面哈。

![](img/3d3efe9b539255dbeae7d1cc41709075.png)

[mcp-server-weread-master.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/PwykbIqYuoQCRexpyqBcFaNinQ0)

### 2、安装依赖

```
## **进入项目目录**
cd mcp-server-weread
## 安装依赖
npm install
```

> `cd mcp-server-weread` 和 `npm install` 一起用，目的是进入项目目录并安装所有依赖包。这是 Node.js 项目的第一步，为后续编译运行做准备。装完后会出现 node_modules 文件夹，里面是所有第三方库和工具。

## 5）获取🛰️读书 Cookie

打开 Chrome，访问 https://weread.qq.com/web/shelf，登录🛰️读书网页版。

接着按 F12，切到 Network 面板，随便找个请求（可参考截图），找到 Cookie 并全部复制，保存备用。

**定期更新**：🛰️读书 Cookie 可能过期，记得定期更新。

![](img/1b066f56bfa1fe7a8b92f5442818a3dd.png)

## 6）在 Cursor 中配置 MCP

配好 mcp.json 后，🛰️读书 MCP Server 就能以你的身份访问🛰️读书内容，并通过 MCP 协议把这些能力交给 Cursor 等 AI 工具，实现对个人阅读数据的智能检索和利用。

打开 Cursor 设置，找到 MCP Tools，点 New MCP Server，添加自定义服务器。

![](img/8ce8e64ef17120fb4bef167074b5790c.png)

在 Cursor 的 mcp.json 配置里加入以下内容：

```
{
  **  &quot;mcpServer**s&quot;: {
        &quot;mcp-s**erver-wer**ea**d&quot;: {
**            **&quot;comma****n****d****&quot;**: &quot;node&quot;,
  **     ****     &quot;args&quot;: [
**  ** **** **            &quot;D:\\githubProjects\\mcp-server-weread-master\\build\\index.js&quot;
            ],
            &quot;env&quot;: {
                &quot;WEREAD_COOKIE&quot;: &quot;上面我们拿到的微信读书Cookie&quot;
            }
        }
    }
}
```

注意：`D:\githubProjects\mcp-server-weread-master\build\index.js` 这段路径要改成你自己的！

对了，MCP Tools 里的 mcp-server-weread 应该显示绿色图标，才表示正常可用。

![](img/96d5876f0f2b8b651b277b9643a79590.png)

![](img/5e44eda4f41612da13380d29d9ec6a34.png)

## 7）启动🛰️读书 MCP 项目

### 1、构建项目

```
nm run build
```

> `npm run build` 是 Node.js 项目常用命令，用于构建或编译代码。

>

> 运行 `npm run build` 时，npm 会：

1.  查找项目的 package.json 文件

1.  在 package.json 的 scripts 对象里找名为 "build" 的脚本

1.  执行该脚本定义的命令

### 2、启动服务

```
node build/index.js
```

![](img/7353f4cf0decee6a6f01c596985eff0a.png)

> `node build/index.js` 用于启动 Node.js 应用。在这里，它用来启动已经编译好的服务器代码，让 MCP 服务运行起来，等待 Cursor 的请求。这是部署 Node.js 应用的标准做法。

# 3、使用效果

配置完成后，就能在 Cursor 对话框里直接使用，实现：

+   把书架上的书全查一遍

+   按主题搜索笔记内容

+   把不同书里的观点打通整合

+   自动生成读书笔记

+   搭建个人知识框架

### 1）我的书架有哪些书籍？

![](img/4c63730c1933ed2d60ba6fe5302d93ae.png)

### 2）我最喜欢的书籍是哪本？

![](img/4577e67eea279381a9abeda7e998c106.png)

### 3）如果我要去面试 Java 架构师，你建议我看哪些书籍？

![](img/581d4af19a29463a16c4f6d0485ee3e4.png)

### 4）帮我总结下某本书

![](img/f9eee7355e2cbafa9af5a71f644ef086.png)

### 5）帮我找出所有关于并发编程的内容

![](img/9a4766d69b1198ec5d38b83494c00b7c.png)

# 4、心得总结

> 🛰️读书 MCP Server 的出现，让阅读体验不再局限于传统纸质书。借助 AI，它能把零散的知识点串联起来，构建更有结构的个人知识网络。从“查笔记”到“懂笔记”，再到“收知识”“用知识”，这个工具不仅提升了学习效率，还拓宽了思维边界。希望这个项目能帮更多读者挖掘阅读积累，让知识真正成为改变生活的力量。

用 Cursor 提问，就能快速获取书架和笔记，让 AI 帮你整合总结知识。

它还能支持主题搜索、知识整合和知识地图构建，提高知识利用率。

总结一下，这款 AI 工具能非常方便地帮你完成🛰️读书知识查询与整合。

有了它，以后在🛰️读书里只管划线、写笔记，剩下的交给 MCP 神器：

1、查看书架

2、查找笔记

3、知识整合

4、生成读书笔记

**甚至可以生成网页！**

![](img/140d4ab11264d8d3ad4c09992cd4debf.png)

[wxRead.html](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/PDJ2b2nB6oBlNxxl8Xucv6TAnhG)

![](img/3becdc17654f5e885add649d978b53db.png)

# 5、关于雪见

![](img/75a5dfcfa286891c96469a6388907aec.png)

![](img/4e95f64daf2bc7302313e29af6665601.png)

![](img/5cf7893720e6d7b179a7303f40bd9e7d.png)

![](img/4f3f7ce166a9a51e7474006bdaf34d7d.png)

# 6、感谢赚钱

感谢赚钱提供这么好的平台，看到好多朋友都在分享自己的 AI 工具，雪见受益匪浅，越分享越幸运~
