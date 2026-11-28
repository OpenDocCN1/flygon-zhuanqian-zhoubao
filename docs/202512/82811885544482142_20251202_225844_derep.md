# Codex＋飞书MCP：AI自动写稿实战







大家好，我是XXX。

飞书早就成了打工人手机里的常驻选手，我自己写的东西也一并丢在里面存档。这几天我在折腾📕的虚拟资料，发现这类资料想要原创，几乎绕不开 AI 的帮忙。于是脑子里冒出一个念头：能不能把 MCP 用起来，让 AI 自己动手把资料生成好，我腾出手来干别的？

顺着这条线找下去，官方其实早就把本地跑 MCP 的路子铺好了。折腾了几轮之后，我终于用编程工具把飞书的 MCP 顺利接通。

这篇文章要讲的，就是在 Codex cli 里挂载飞书 MCP、让它替我们省时间的完整过程。

# 1.飞书端准备

文档地址：[https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/mcp_integration/mcp_installation)

头一回知道，玩 MCP 之前竟然要备齐这么一大堆设置

![](img/f962ac409a71c2efb2634615ed4ceef8.png)

照官方文档走就行，不过为了写清楚，我还是逐条拆开讲一遍。

## 1.1 进入开发者后台

先把飞书的开发者后台登录进去。

地址：[https://open.feishu.cn/app](https://open.feishu.cn/app)

![](img/1c5e9ac24dfc2e192fd66a1fc0e6f72d.png)

## 1.2新建一个自建应用

看到“企业”两个字先别慌，直接无视就好，本质就是新建一个有各种功能的 APP。

点“创建企业自建应用”

![](img/27d2db8b73631562da9e4a1971eea54e.png)

名称、描述填上，再点创建

![](img/76661ae8efb0e5b82a7f77a03fd87dbc.png)

## 1.3留存凭证

建完之后页面会跳到凭证那一栏，这里的 APP ID 和 APP Secret 记得抄下来存好

![](img/d79c523a7654e50ae94b972047614c39.png)

## 1.4挑选应用能力

这一步是给刚建的 APP 配功能

![](img/6613f567a5633da28047af06aef4bfb7.png)

例如想把机器人拉进群里聊天，加一个就是了，全看各自需要。我只用得上文档操作，所以只加了个机器人。

## 1.5开通权限

整个流程里最要紧的一环就是权限，进到下面这个页面

![](img/cdb71524dd205a4e939ddaf4fd02f7c2.png)

把“开通权限”点下去

![](img/cdb71524dd205a4e939ddaf4fd02f7c2.png)

页面上分成用户权限和应用权限两类。在我看来：用用户权限建出来的文章归属你自己；应用权限生成的文章不会落进你的云文档，而是挂在这个 APP 名下。因此这里只勾用户权限就够了

![](img/41a3bf176b75c8cbd32eff6f20b2617e.png)

权限名称那一栏可以全选，选完确认开通

![](img/13e36b64206ea3bb24936a8b7422a952.png)

对应的权限这会儿已经全部生效

![](img/fb7e8547b1a5c2a08b64cda41c4c21b2.png)

## 1.6补上本地回调

事情还没结束，权限放通之后还留着一步，切到安全设置页面

![](img/44fb2a80f0bd07d78c6cc0ae9bc92c92.png)

重定向 URL 那一栏填上：[http://localhost:3000/callback](http://localhost:3000/callback)

![](img/6072663b827c39b488115f68bac70044.png)

填它的目的是让本地能顺利唤起浏览器里的认证页面

## 1.7发布

收尾动作很简单，点一下创建版本

![](img/09edead28cea87c56d95f3903656e7ce.png)

版本号填 1.0.0，描述也写上，保存

![](img/24ed334581838dafb9d371b4916be96f.png)

再点确认发布

![](img/9a2b912941cb3b15e5b1503d13e1be00.png)

发布就完成了

![](img/0e1cdb4f19fce3099f0bb2810b3058db.png)

# 2.装上 OpenAPI MCP

动手之前，请确认电脑上 Node 环境已经装好，具体步骤可参考这篇文章：[Node的安装与使用](https://ai.feishu.cn/wiki/Nn1TwmqSRiB9yskobxmckAAPnRc)；

## 2.1 打开 PowerShell

博主用的是 Windows，所以下面只演示 Windows 的做法。在搜索框里敲 PowerShell。

![](img/4343f9baa8cdd0792bd70fa89fa20364.png)

## 2.2 粘贴下载命令

窗口开好后，把下载命令粘进去

npx -y @larksuiteoapi/lark-mcp login -a <your\_app\_id> -s <your\_app\_secret>

注意 <> 不用带上，your\_app\_id 换成前面存下来的 APP id，your\_app\_secret 换成前面存的 App Secret。拿上面那个例子来说，实际敲进去的是

npx -y @larksuiteoapi/lark-mcp login -a cli\_a9a4c5f89bc2 -s byop0dG9Upx3bwFurpQT0yL

![](img/d58fa804fa4e3ad1014dae04edac5edd.png)

等安装跑一会儿，界面弹出来以后点授权就行

![](img/6e3c5ec1d4235cf7b35464e1e2e9cf56.png)

# 3.调 Codex

头两步跟具体用哪个 AI 工具无关，只要想在 AI 里用飞书 MCP，这两步都跳不过。我最近写代码基本都交给 Codex，所以就拿它当例子来讲 MCP 怎么配，你完全可以照着自己顺手的工具来。

给 Codex 配 MCP，最省事的路子是改 config.toml。

Codex 的配置文件通常躺在 C:\\Users\\用户名\\.codex\\config.toml

把这个文件找出来，用顺手的编辑器打开

![](img/59cf46bf651f7fed21338d957e7c0bc2.png)

官方给的写法是下面这样，不过我试过之后发现这么配动不动就失灵。

{

"mcpServers": {

"lark-mcp": {

"command": "npx",

"args": \[

"-y",

"@larksuiteoapi/lark-mcp",

"mcp",

"-a",

"<your\_app\_id>",

"-s",

"<your\_app\_secret>",

"--oauth"

\]

}

}

}

落到 Codex 里要改成下面这样：npx 替换成 npx.cmd，再补上 startup\_timeout\_ms = 60\_000，为的是给 Codex 留出足够时间把飞书 MCP 加载完

\# 飞书/Lark 官方 MCP 服务配置

\[mcp\_servers.feishu\]

command = "npx.cmd"

args = \[

"-y", 

"@larksuiteoapi/lark-mcp", 

"mcp", 

"-a",

"cli\_a9aef85bd5",

"-s",

"HJWE6nRrAB9Zd654vi6KqGB",

"--oauth" 

\]

env = { SystemRoot="C:\\\\Windows", PROGRAMFILES="C:\\\\Program Files" }

startup\_timeout\_ms = 60\_000

跟图里一样，关键就是红框圈住的那几行。

![](img/fcd21217ab1b34646660125e5e48e8c6.png)

# 4.跑一次试试

把终端打开，敲 Codex 命令，能看见 feishu MCP 正在被加载

![](img/e3efc1763433a1d374bc269cebb1d520.png)

再输入/MCP 看一眼清单

![](img/9191aae7051d0ba27848264efd09f604.png)

飞书 MCP 这会儿已经处于可用状态。

![](img/3d7e594ed8c9fa191dcab06ef1632d2e.png)

那就实测一把：使用飞书MCP帮我创建一篇AI编程发展历史的文章

![](img/1e3cca9301a568e8138d86a224121be0.png)

结果里给回了一个飞书链接

![](img/5cbf48fae9d0bf72210e3517ed56269b.png)

到这儿整条链路就打通了，AI 操控飞书写稿这件事算是跑通

![](img/c45b1e252e5667e9b9571f3efa7eaa60.png)

# 5.写在最后

上面演示的只是个门槛很低的例子，AI 操作飞书的玩法其实空间很大：仿写稿件、👸号追热点、写虚拟资料、媒体人找选题、各类创作等等。

看着飞书里那篇由 AI 自动产出的文章，我心里冒出一种说不清的奇妙感——就像给自己招了个不用打卡、也不用休息的写作搭子。

从前，敲字、整理、排版这些活儿要占掉我大把时间；如今手指动一下，AI 就把琐碎流程全跑完了。创作不再是我一个人的事，而是人与工具共同交付的成果。

希望我们都能尝到这种“双手被解放”的痛快！