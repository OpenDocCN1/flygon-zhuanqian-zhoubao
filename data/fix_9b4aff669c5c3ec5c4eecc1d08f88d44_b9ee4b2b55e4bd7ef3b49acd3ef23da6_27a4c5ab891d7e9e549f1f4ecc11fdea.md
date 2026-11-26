# 0 OpenC 零基础上手：部署与配置全指南

来源：https://ivsvk92wba4.feishu.cn/docx/KhxIdddY2oiQKWx2H4EcYJa4nGh

大家好，我是天津老秦，主攻 AI 副业变现与一人企业探索，同时也是自由职业迷。迄今已协助将近一百名朋友完成 OpenClaw 部署，并对接飞书机器人，实现多智能体配置。希望本篇教程对你有所帮助。

# 一、关于 OpenClaw

## 一）OpenClaw 是什么

OpenC 属于自托管型的 AI 网关，能够把 WhatsApp、Telegram、Discord、iMessage、飞书等即时通讯工具与 AI 编程助手打通。在本机运行该网关之后，它就扮演起中间传话员的角色。

通俗来讲：OpenC 让你拥有一个常驻本地、能干实活的智能助手，而不是只能在网页里聊天的机器人。它可以帮你操作文件、控制浏览器、发送消息、开展调研……仿佛电脑里入职了一位数字员工。

[PRE0]

## 二）适用场景

[PRE1]

## 三）核心优势

+ 自建托管，数据更私密：网关部署在自有服务器上，聊天记录与接口密钥不会外传  
+ 一次部署，多端共用：配置完成后，各类聊天软件均可调用同一套 AI 能力  
+ 轻量快捷，易于上手：单进程即可运行，无需繁琐的微服务架构  
+ 插件扩展：官方暂未覆盖的平台，可由社区插件补充  
+ 原生支持 AI Agent：不只局限于大模型对话，还兼容工具调用、多轮交互与上下文记忆  

# 二、准备工作

在开始前，请先把 Node.js 与 Git 安装好。

## 一）Node.js 安装

前往 Node.js 官方下载页 https://nodejs.org/zh-cn/download 获取对应系统的安装包。下载结束后直接运行安装程序，随后在终端中执行：

[PRE2]

安装完成后，打开命令行窗口（Windows 用户使用 PowerShell 或 CMD，Mac 用户打开 Terminal），输入：

[PRE3]

若屏幕显示出版本号，即表示安装成功。

[PRE4]

请注意，不要安装过低的版本。

### 2、mac

推荐使用 Homebrew 进行安装（特别适合开发者）

这是管理版本与更新最灵活的方式。

1. 若尚未安装 Homebrew，请先完成安装。

1. 启动“终端”（Terminal）：

按下 Command (⌘) + 空格，在搜索框中输入“终端”或“Terminal”，回车打开。

[PRE5]

粘贴并执行以下命令：

[PRE6]

根据提示输入电脑开机密码，等待安装结束。

1. **安装 Node.js**：在终端执行安装命令，Homebrew 会自动下载并安装 Node.js 和 npm：

[PRE7]

1. 验证安装，检查 Node.js 版本：

[PRE8]

## 二）Git 安装

### 1、Windows

打开官网 https://git-scm.com/downloads，选择对应版本，下载 Git 安装包。

下载完成后打开安装程序，一路点击“下一步”，安装到默认路径即可。

[PRE9]

[PRE10]

### 2、Mac

推荐使用 Homebrew 进行安装（特别适合开发者）

这是管理版本与更新最灵活的方式。

1. 若尚未安装 Homebrew，请先完成安装。

1. 启动“终端”（Terminal）：

按下 Command (⌘) + 空格，在搜索框中输入“终端”或“Terminal”，回车打开。

[PRE11]

粘贴并执行以下命令：

[PRE12]

根据提示输入电脑开机密码，等待安装结束。

1. **安装 Git**

在终端中运行：

[PRE13]

1. **验证安装**

执行 git --version，若出现版本信息（例如 git version 2.42.0），则表示安装成功。

## 三）Visual Studio 安装（Mac 用户可跳过）

下载地址：https://visualstudio.microsoft.com/zh-hans/

[PRE14]

[PRE15]

安装完成后，验证安装结果：

+ 以管理员身份打开 PowerShell

+ 右键点击 Windows 图标，选择“Windows PowerShell（管理员）”

[PRE16]

[PRE17]

依次运行以下命令：

[PRE18]

[PRE19]

[PRE20]

[PRE21]

[PRE22]

Mac 用户如需打开终端，步骤如下：

1. 按下键盘上的 Command (⌘) + 空格

1. 在搜索框中输入“终端”或“Terminal”

1. 看到“终端”后，按 Enter 打开

# 三、安装 OpenClaw

在刚才打开的 PowerShell 窗口中，执行如下命令来安装 OpenClaw：（Windows 和 Mac 系统均输入相同命令）

[PRE23]

[PRE24]

出现相应提示信息后，说明安装成功。你可以输入以下命令进行验证：

[PRE25]

[PRE26]

此外，官方还提供了一键安装脚本。

Windows 系统

[PRE27]

macOS/Linux 系统

[PRE28]

# 四、OpenClaw 配置指南

## 一）初始化配置

在命令行窗口执行：

[PRE29]

执行后进入交互式配置，出现提示界面时，直接点击【yes】

[PRE30]

选择“**QuickStart**”，并回车

[PRE31]

接下来系统会让你选择 API，如下图所示：

[PRE32]

这里需要强调一点：如果你手头有某个平台的 Key，就选对应的模型。

如果此前完全没有接触过，可以跟着我的实操步骤进行（如下）。

我购买的是阿里云 Coding Plan Pro，所以按如下配置来。即使暂未购买也没关系，先跟着操作，配置完下面内容再去购买也来得及。

安装结束后会自动显示提示信息，请根据提示完成 OpenClaw 配置，参考如下：

[PRE33]

[PRE34]

[PRE35]

[PRE36]

[PRE37]

[PRE38]

## 二）购买阿里云 Coding Plan 接口

访问地址：https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

使用支付宝扫码登录，输入手机号和验证码，首次登录可能会出现提示。

[PRE39]

别担心，去完成认证即可，也就是支付宝扫码认证。

认证成功后继续打开上述链接，页面会显示如下图，选择“立即购买”

[PRE40]

下方有两个套餐，按需购买，首月价格都比较低。

[PRE41]

以下是套餐详情，我选择的是 Pro 套餐，按需查看；如果你刚开始摸索，可以选 Lite 套餐，后续随时可以升级。

[PRE42]

购买完成后，重新加载以下页面

https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

即可看到套餐专属的 API Key，将其复制下来，后续会用到。

[PRE43]

## 三）设置 Coding Plan 地址与模型

1. 打开之前的终端命令行。

1. 运行以下命令打开管理页面

[PRE44]

会显示如下地址，将其复制到浏览器中打开

[PRE45]

输入如下命令，启动网关：（注意，网关启动后不要关闭，否则页面无法正常访问）

[PRE46]

把刚才复制的链接，在浏览器中启动。

[PRE47]

**然后在 Web UI 左侧菜单栏中**选择 Config > Raw。

[PRE48]

1. 修改配置文件。

**如下是完整配置模板**（注：请将 YOUR_API_KEY 替换为你的 Coding Plan API key。）

也就是说，填入你的接口密钥后，直接粘贴到对应位置即可。