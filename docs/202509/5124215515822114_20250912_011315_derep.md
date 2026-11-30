# 一条命令，管住6款AI编程CLI







我是XXX。这段时间腾讯「CodeBuddy 系」的产品声量不小，随着 CodeBuddy Code 上线，腾讯也成了**业内第一家把各种形态的 AI 编程都覆盖住的公司**。

不过腾讯手里还有另一张牌，人气比不上 CodeBuddy，但我实际上手试过，感受挺好，今天顺便聊聊。

它叫 CloudBase AI CLI。

**定位很特别：头一个跟云开发平台深度打通的 AI CLI 统一管理工具。**

听着有点绕？翻译一下。

**过去你想同时用 Claude Code、Qwen Code、Codex 这些命令行工具，得一个个装、一个个配。**

**CloudBase AI CLI 干脆把它们收进同一个入口，你在里面随意调遣，然后用人话把需求讲出来就行。**

ps：腾讯刚推出的 CodeBuddy Code，如今也被收进 CloudBase AI CLI 了。

 ![](img/f7276a3746ae9424a8d8107689287c83.png)

除了"统一入口"这件事，它还能：

1.  数据库和后端服务一起写，全栈活儿都接

2.  写完一键丢上云端托管

3.  DeepSeek、Kimi 这类热门模型已经预置，也允许接自己的

4.  本地电脑、云主机、VS Code/CodeBuddy，在哪儿都能跑

5.  能干的场景不少：🛰️小程序、Web 应用、后端服务、UniAPP 应用等

那就从零开始，看看到底怎么用。

![](img/a84ed9a7c01b1aab7f8a00fca701ee47.png)

## **一、装好并跑起来**

### **1、安装 CloudBase AI CLI**

装的过程简单到只有一行命令。

**Mac/Linux/Windows WSL 用户，跑这个：**

curl https://static.cloudbase.net/cli/install/install.sh -fsS | bash

![](img/cb47c8524e6a1b32f61ede44d87b1da5.png)

**用 Windows PowerShell 的，换成这条：**

irm https://static.cloudbase.net/cli/install/install.ps1 | iex

### **2、初始化 AI 配置**

装完之后别急着干活，先把 AI 配置过一遍。

建个新目录并钻进去：

cd /path/to/your/project

站在项目目录里敲 tcb ai，CloudBase AI CLI 就起来了：

![](img/1046d84795c1cd7c6e1171e982e228f4.png)

一眼能看出，它肚子里已经塞了好几个常见 CLI，目前是这些：

**腾讯自家 CodeBuddy Code、Anthropic 的 Claude Code、阿里的 Qwen Code、OpenAI 的 Codex、Cursor CLI，还有 aider。**

顺手挑一个你用得最顺的，「↑↓」上下移动就能选。

这里拿 Claude Code 做个示范。

选中之后会发现，**配置的路子给了两条**：

![](img/079764cde9b45986aad07621e8c143bc.png)

**① 第一条：借用 CloudBase 服务**

啥都不用填。登录腾讯云开发，挑好环境和模型供应商即可。

目前内置了 Deepseek 与 Kimi 两个选择：

![](img/14c86a5bc08c23eb440c183c42c1b3c6.png)

模型选定，接下来的操作跟你在 Claude Code、Qwen Code 里没什么两样，把要做什么说清楚就行。

ps：内置模型用的人一多就容易卡顿，赶时间的话建议走下面的自定义方案。

**② 第二条：自己填 BASE URL 和 API KEY**

这条路是把地址和密钥都攥在自己手上。

Kimi、智谱、Claude 的 Base URL 官方已经备好，点选即可（当然也能手填别的）：

![](img/512f84b1e0ccb4ac0a910ce4f9f3099d.png)

选好之后，把对应的 API KEY（Token）贴进去：

![](img/ddf73a28bfe1ca74eacafe475c51da81.png)

密钥去哪儿领：

**Kimi：**

[https://platform.moonshot.cn/console/api-keys](https://platform.moonshot.cn/console/api-keys)

![](img/5d88faf5693d98756dd0729f25606bb4.png)

**智谱大模型开放平台 BigModel：**

[https://bigmodel.cn/](https://bigmodel.cn)

依次进「个人中心」-「项目管理」-「API keys」，点「添加新的 API Key」，复制出来的那串就是。

![](img/6c25a4c63fbab5173eebc5aff4f01b12.png)

**Claude：**

[https://console.anthropic.com/](https://console.anthropic.com)

Token 填妥，就能挑个模板开工了（不用模板也完全没问题）：

![](img/3e59fb02aba10ffbfe35b0b295883ce8.png)

### **3、编程**

到这里，玩法和 Claude Code、Qwen Code 这些 CLI 完全对齐，把需求丢进去即可：

![](img/2c4380f3442ed63f61935c4cef4c8d63.png)

![](img/c16f9130ab3c9bb1ea824f75406c6b38.png)

出码速度不慢，功能也对得上，一轮就成型了。

下面重点看它的后端功底。

## **二、全栈开发能力**

后端服务它同样能写。

为了验一验，我加了条新需求：

让用户填自己爱吃的美食，再存进数据库。

![](img/ea5b7c497d94a0385986e8504eb7525c.png)

它先丢来一个交互式对话框，让我把需求再确认一遍：

![](img/935fdf1cf1176f8c69caf9b630d2b58f.png)

点头之后，它先去建了个云开发数据库集合，随后才动手写后端逻辑：

![](img/677f9b12f21b329f9f1eddeafbbe5067.png)

写完我在界面上随手记了几样吃的，云数据库那边同步就变了：

![](img/f7a3729790111d590f0b8e7ac11e9528.png)

落库的地方是文档型云数据库：

![](img/f4722f815af84181074086e68a3dc42f.png)

## **三、部署托管**

代码写完了，在 CloudBase AI CLI 里也能一键发出去。

先打生产包，再钻进构建产物目录。还是刚才那个例子，构建结束后项目里会多出一个 dist 文件夹。

cd dist进去，敲：

tcb hosting deploy -e envId #envId 换成你自己的

文件就上传到云端了，点开给出的链接即可访问。

![](img/00a7bb21850feb64ab04e72c912e8c94.png)

tcb hosting detail -e envId #查看域名与站点状态

上面演示的是丢到根目录，想放到指定路径的指定文件也行，细节翻官方文档：

CloudBaes 官方文档：[https://docs.cloudbase.net/cli-v1/hosting](https://docs.cloudbase.net/cli-v1/hosting)

## **四、写在最后**

CLI 这条路，走的人明显多了起来。

比起 GUI（图形界面），命令行（CLI）的好处摆在那儿：能直接嵌进你原本的开发流程，批量处理和自动化任务干起来更顺手，而且不挑环境，哪儿都能开工。

腾讯这次的做法是把主流 CLI 一网打尽，再靠内置的 CloudBase AI Toolkit，把开发和部署托管这两头串成一条线。

我自己从头用到尾，衔接得挺顺。

还有些功能没展开，等真用到了再聊。想提前了解的，官方文档写得很全。

CloudBase AI CLI 官方使用文档：

[https://docs.cloudbase.net/cli-v1/ai/introduce](https://docs.cloudbase.net/cli-v1/ai/introduce)