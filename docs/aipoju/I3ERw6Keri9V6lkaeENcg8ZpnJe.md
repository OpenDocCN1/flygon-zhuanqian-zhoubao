# 手把手带你完成《微信读书MCP神器》本地部署，实现读书笔记的自动化整理和知识整合！！！

> 来源：[https://ult16lvzhl.feishu.cn/docx/TjQ5dAhMyoD6TixoWpUcxY7wnWN](https://ult16lvzhl.feishu.cn/docx/TjQ5dAhMyoD6TixoWpUcxY7wnWN)

> **大家好，我是雪见，破局精**英教练，聚焦 RPA+智能体+AI编程 赛道，今天给大家带来我的AI工具。

>

> 如何利用**微信读书MCP**在**Cursor**中构建个人书籍知识库，通过AI实现读书笔记的自动化整理和知识整合，从而提高查询、记忆及使用效率。

>

> [**所有工具**](https://pan.quark.cn/s/0dfc05982adb)安装包，雪见都放这里了：点击下载

>

> 对了，如果大家在实操的过程中，遇到了什么问题，都可以在星球评论哈~

>

> 大家感兴趣的话，可以点点赞哈，我后面再分享我的最强AI工具系列~

>

> 讲真，AI编程是真好用，最近一段时间开发了很多好玩的工具，后续给大家继续分享~

对了，如果你是MCP老司机，请直接移步《章节2》，直接实操开干~

对了，如果你是MCP老司机，请直接移步《章节2》，直接实操开干~

对了，如果你是MCP老司机，请直接移步《章节2》，直接实操开干~

# 1、微信读书 MCP Server

## 1）什么是 MCP (Model Control Protocol)

### 1、MCP 的基本概念

MCP (Model Control Protocol) 是一种协议标准，专为增强大型语言模型(LLM)的功能而设计。它允许语言模型通过API与外部服务和应用程序进行通信，从而扩展模型的能力范围，使其能够执行原本无法完成的任务。

### 2、MCP 的核心功能

1.  **能力扩展**：MCP使语言模型能够访问外部工具、数据源和服务，突破了模型原有的知识边界和功能限制。

1.  **实时交互**：通过MCP，模型可以与实时系统交互，获取最新信息或执行实时操作。

1.  **自定义功能**：开发者可以创建自定义的MCP服务器，为模型提供特定领域的能力。

1.  **标准化接口**：MCP提供了一个标准化的接口，使不同的服务和工具可以与语言模型无缝集成。

### 3、MCP在Cursor中的应用

Cursor是一款集成了AI功能的代码编辑器，它通过MCP实现了与外部服务的连接：

1.  **服务器注册**：Cursor允许用户配置和注册自定义的MCP服务器。

1.  **功能调用**：当用户在Cursor中提问或要求执行特定任务时，Cursor会通过MCP协议调用相应的服务。

1.  **结果整合**：服务器返回的结果会被整合到Cursor的对话界面中，提供给用户。

### 4、常见的 MCP 网站和服务

MCP (Model Control Protocol) 是一种用于控制和管理 AI 模型的协议，允许客户端应用程序（如 Cursor 编辑器）与各种知识库和服务进行交互。分享几个常见的 MCP 网站和服务：

#### 1）MCPSO

+   **网址**: https://mcpso.com

+   **功能**: 提供网络搜索能力的 MCP 服务

+   **特点**:

+   支持实时网络搜索

+   可集成到支持 MCP 的编辑器中

+   无需本地部署，直接使用

#### 2）MCP Hub

+   **网址**: https://mcphub.dev

+   **功能**: MCP 服务的集中目录和发现平台

+   **特点**:

+   提供各种 MCP 服务的列表和评级

+   允许用户发现和连接到不同的 MCP 服务

+   包含服务文档和使用指南

#### 3）ModelScope MCP

+   **网址**: https://www.modelscope.cn/mcp

+   **功能**: MCP 服务的集中目录和发现平台

+   **特点**:

+   提供各种 MCP 服务的列表和评级

+   允许用户发现和连接到不同的 MCP 服务

+   包含服务文档和使用指南

## 2）微信读书 MCP Server的特点

> mcp-server-weread 是一个为微信读书提供 MCP（Model Context Protocol）服务的工具，支持将微信读书的书籍、笔记和划线数据提供给支持MCP的大语言模型客户端，如Cursor、Claude Desktop。

>

> 微信读书 MCP Server 是一个基于MCP协议的自定义服务器，它的特点包括：

>

1.  **数据接入**：通过Cookie访问用户的微信读书账户，获取书籍信息、笔记和划线内容。

1.  **知识检索**：允许用户通过自然语言查询来检索自己的阅读内容和笔记。

1.  **跨书整合**：能够跨越不同书籍，基于主题或关键词整合知识点。

1.  **笔记生成**：可以基于用户的划线和评论自动生成结构化的读书笔记。

1.  **私密性**：本地部署方式确保用户数据的安全和隐私。

### 1、主要功能点

+   从微信读书获取书架信息

+   搜索书架中的图书

+   获取图书的笔记和划线

+   获取图书的热门书评

+   支持按章节组织笔记和划线

+   与支持MCP协议的LLM客户端无缝集成

### 2、主要工具

![](img/6b179535078e73103d55fb88a5b52e46.png)

### 3、主要技术栈

+   Node.js

+   TypeScript

# 2、搭建步骤

接下来，让雪见带着大家一起实操整个搭建过程。

![](img/c665ede2ff8d1b1df75ed42aa66135ca.png)

> **重要的事情说3遍！！！**

>

> 为啥要本地部署？因为更加安全和隐私。

> 为啥要本地部署？因为更加安全和隐私。

> 为啥要本地部署？因为更加安全和隐私。

>

+   **数据隐私**：微信读书 MCP Server 本地部署，避免敏感 Cookie 暴露给第三方

+   **个人使用**：配置通常针对个人使用场景，不共享给其他用户

## 1）安装 Node.js

> MCP Server 是基于 Node.js 开发的：微信读书 MCP Server 是一个 JavaScript/TypeScript 项目，需要 Node.js 环境来运行。没有 Node.js，你无法启动和使用这个服务。

打开网址：https://nodejs.org/en，然后点击 Download Node.js（LTS），下载后一直点下一步安装即可。

![](img/3b8bcf60f33c94c89b3d4680ff9e3c47.png)

![](img/b44f50594c9f15fae76b7c59603e4de8.png)

[node-v22.16.0-x64.msi](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Rg23bpjbHoWlHAxcb3Hc5oygn8c)

## 2）安装 Git

> Git 是一个分布式版本控制系统，在克隆这个微信读书 MCP Server 项目时，安装 Git 是必要的！

> 如果直接用的雪见的工具包里面的项目，不需要这个步骤哈。

网址：https://git-scm.com/downloads，下载 Git 后，一直点下一步安装即可。

![](img/f52c21262468f54ab145df7b67bb222f.png)

![](img/77c1b62932b0bedf59b321cb55818a61.png)

[Git-2.49.0-64-bit.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HdYYbBzieoFs1bxrCRdcX1dpnQb)

## 3）安装 Cursor

> Cursor 是一个基于 VSCode 的 AI 增强型代码编辑器，在 MCP (Model Control Protocol) 生态系统中扮演着重要角色。

>

1.  MCP 客户端支持

+   **原生 MCP 支持**：Cursor 是少数原生支持 MCP 协议的代码编辑器之一，可以直接连接到 MCP 服务（如微信读书 MCP Server）

+   **集成体验**：提供了无缝的 MCP 服务集成体验，可以在编辑代码时直接访问 MCP 服务提供的信息

>

1.  AI 辅助编程功能

+   **智能代码补全**：Cursor 内置了强大的 AI 代码补全功能，可以根据上下文提供准确的代码建议

+   **代码生成**：可以根据自然语言描述生成代码片段或整个函数

+   **代码解释**：能够解释复杂的代码段，帮助理解代码逻辑

也不一定非要用Cursor，大家可以用trae或者其他什么都行。

下载地址：https://www.cursor.com/cn，下载后，一直点下一步安装即可。

![](img/bcd43fc52a46d79822c361964a875757.png)

![](img/8c4b1a91db0d55b3ca81828fbccf0bca.png)

[CursorUserSetup-x64-1.0.0.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Pkc1bP7fso8jq5x8YPecoVqjntd)

## 4）安装微信读书MCP项目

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

> cd mcp-server-weread 和 npm install 这两个命令组合使用，目的是进入微信读书 MCP Server 项目目录并安装该项目所需的所有依赖包。这是使用 Node.js 项目的第一步，为后续的编译和运行做准备。安装完依赖后，项目中会出现 node_modules 目录，包含所有需要的第三方库和工具。

## 4）获取微信读书Cookie

打开谷歌浏览器，输入：https://weread.qq.com/web/shelf，然后登录微信读书网页版

接着按F12，切换到Network，然后随便找一个请求，可以参考我截图的，再找到Cookie，全部复制下来保存备用。

**定期更新**：微信读书的 Cookie 可能会过期，需要定期更新。

![](img/1b066f56bfa1fe7a8b92f5442818a3dd.png)

## 5）在Cursor中配置MCP

通过正确配置 mcp.json，微信读书 MCP Server 能够代表用户访问微信读书的内容，并通过 MCP 协议将这些能力提供给 Cursor 等 AI 工具，实现对个人阅读数据的智能检索和利用。

**打**开Cursor设置，点击MCP Tools，然后点击 New MCP Server，去添加我们自定义的MCP Server。

![](img/8ce8e64ef17120fb4bef167074b5790c.png)

在Cursor的MCP配置中mcp.json添加以下配置：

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

注意：**D:\\githubProjects\\mcp-server-we**read-master\\build\\index.js 这个需要修改成自己的！

对了，一定要看到MCP Tools里面的 mcp-server-weread有个绿色图标，说明正常可用。

![](img/96d5876f0f2b8b651b277b9643a79590.png)

![](img/5e44eda4f41612da13380d29d9ec6a34.png)

## 6）启动微信读书MCP项目

### 1、构建项目

```
nm run build
```

> npm run build 是一个常用的 Node.js 项目命令，用于构建或编译项目代码。

>

> 当我们运行 npm run build 命令时，npm 会：

1.  查找项目的 package.json 文件

1.  在 package.json 的 scripts 对象中寻找名为 "build" 的脚本

1.  执行该脚本定义的命令

###

### 2、启动服务

```
node build/index.js
```

![](img/7353f4cf0decee6a6f01c596985eff0a.png)

> node build/index.js 是一个用于启动 Node.js 应用的命令，在微信读书 MCP Server 的上下文中，它用于启动已编译好的服务器代码，使 MCP 服务开始运行并等待来自 Cursor 的请求。这是部署和运行 Node.js 应用的标准方式之一。

# 3、使用效果

配置完成后，我们就可以在Cursor对话框中直接使用，实现：

+   查询书架上的所有书籍

+   搜索特定主题的笔记内容

+   跨书整合不同观点

+   自动生成读书笔记

+   构建个人知识框架

### 1）我的书架有哪些书籍？

![](img/4c63730c1933ed2d60ba6fe5302d93ae.png)

### 2）我最喜欢的书籍是哪本？

![](img/4577e67eea279381a9abeda7e998c106.png)

### 3）如果我要去面试Java架构师，你建议我看哪些书籍？

![](img/581d4af19a29463a16c4f6d0485ee3e4.png)

### 4）帮我总结下某本书

![](img/f9eee7355e2cbafa9af5a71f644ef086.png)

### 5）帮我找出所有关于并发编程的内容

![](img/9a4766d69b1198ec5d38b83494c00b7c.png)

# 4、心得总结

> 微信读书MCP Server项目的出现，使我们的阅读体验超越了传统书籍**。借助人**工智能**的力量，**它将零散的**知识链接**起来，**构建出更**具结构的个人知识网络。从“查找笔记”到“理解笔记”，再到“收集知识”和“应用知识”，这个工具不仅提升了学习效率，还拓宽了我们的思维视野。希望通过这个项目，能够帮助更多的读者充分挖掘自身的阅读积累，让知识真正成为改变生活的重要力量。

我们可以通过Cursor提问，可以快速获取书架信息和笔记内容，利用AI帮助我们整合和总结知识。

还可以帮助我们进行主题搜索、知识整合和知识地图构建，提升知识利用效率。

总之，就是这个AI工具可以很方便的，帮我们完成一些微信读书知识查询及整合！

有了这个，后面微信读书你只管划线+笔记，然后用这个MCP神器来

1、查看书架

2、查找笔记

3、知识整合

4、生成读书笔记

**甚至是生成网页！**

![](img/140d4ab11264d8d3ad4c09992cd4debf.png)

[wxRead.html](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/PDJ2b2nB6oBlNxxl8Xucv6TAnhG)

![](img/3becdc17654f5e885add649d978b53db.png)

# 5、关于雪见

![](img/75a5dfcfa286891c96469a6388907aec.png)

![](img/4e95f64daf2bc7302313e29af6665601.png)

![](img/5cf7893720e6d7b179a7303f40bd9e7d.png)

![](img/4f3f7ce166a9a51e7474006bdaf34d7d.png)

# 6、感谢破局

感谢破局提供这么好的平台，看到好多朋友都在分享自己的AI工具，雪见受益匪浅，越分享越幸运~