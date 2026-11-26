# 0 OpenC 零基础入门指南：从部署到实战，一篇搞定

来源：[https://ivsvk92wba4.feishu.cn/docx/KhxIdddY2oiQKWx2H4EcYJa4nGh](https://ivsvk92wba4.feishu.cn/docx/KhxIdddY2oiQKWx2H4EcYJa4nGh)

大家好，我是天津老秦，专注AI副业实战，一人企业探索者，自由职业从业者。目前已协助近百位朋友完成OpenClaw的部署，并对接飞书机器人，实现多agent配置，希望本指南能对你有所帮助。

# 一、关于OpenClaw

## 一）OpenClaw是什么

OpenClaw 是一款自托管的AI网关，能把WhatsApp、Telegram、Discord、iMessage、飞书等即时通讯工具与AI编程助手打通。在本地电脑上运行这个网关，它就充当了中间的桥梁。

简单说，OpenC 让你拥有一个驻扎在本地、能够真干实活的AI助手，而非仅限于网页对话的机器人。它能帮你处理文件、操纵浏览器、发送消息、开展调研……就像有一位数字员工在你的电脑里工作。

[PRE0]

## 二）OpenClaw使用场景

[PRE1]

## 三）OpenClaw主要优势

+   自建部署，数据更私密：网关部署在自身服务器，聊天记录和API密钥不会外泄  
+   一次配置，多端通用：设置好网关后，所有聊天软件共用同一个AI  
+   体量轻，上手快：单一进程即可搞定，无需复杂微服务  
+   插件可扩展：官方未覆盖的平台，可靠社区插件补充  
+   原生支持AI Agent：不只是大模型，还兼容工具调用、多轮对话与上下文记忆  

# 二、准备工作

需要提前安装Node.js与Git。

## 一）Node.js安装

前往Node.js官网（https://nodejs.org/zh-cn/download）下载适合你系统的安装包。下载完毕直接安装，然后在电脑终端中输入：

[PRE2]

安装完成后，打开终端（Windows使用PowerShell或CMD，Mac使用Terminal），执行：

[PRE3]

若显示出版本号，则说明安装成功。

[PRE4]

切记不要选用过低版本。

### 2、mac

使用 Homebrew 安装（推荐开发者）

这是管理版本与更新最灵活的方法，特别适合开发者。

1.  若尚未安装Homebrew，先行安装。

1.  启动“终端”（Terminal）：

按照如下操作，可以调出终端。

+   按下键盘上的 Command (⌘) + 空格键

+   在弹出的搜索框中输入 终端 或 Terminal

+   看到 终端 出现后，回车打开

[PRE5]

粘贴并运行以下命令：

[PRE6]

按提示输入电脑密码，等待安装结束。

1.  **安装 Node.js**：在终端执行安装命令，Homebrew会自动下载并安装Node.js与npm：

[PRE7]

1.  验证安装，检查Node.js版本：

[PRE8]

## 二）Git安装

### 1、windows

访问官网：https://git-scm.com/downloads，选择对应版本，下载Git。

下载完成后打开安装包，一路点击“Next”，安装至默认路径即可。

[PRE9]

[PRE10]

### 2、mac

使用 Homebrew 安装（推荐开发者）

这是管理版本与更新最灵活的方法，特别适合开发者。

1.  若尚未安装Homebrew，先行安装。

1.  启动“终端”（Terminal）：

按照如下操作，可以调出终端。

+   按下键盘上的 Command (⌘) + 空格键

+   在弹出的搜索框中输入 终端 或 Terminal

+   看到 终端 出现后，回车打开

[PRE11]

粘贴并执行以下命令：

[PRE12]

按提示输入电脑密码，等待安装完成。

1.  **安装 Git**

在终端中执行：

[PRE13]

1.  **验证安装**

执行 git --version，若出现版本号（如 git version 2.42.0），则表示安装成功。

## 三）Visual Studio 安装（mac无需安装）

下载地址：https://visualstudio.microsoft.com/zh-hans/

[PRE14]

[PRE15]

安装完成后，验证安装结果：

+   以管理员身份打开 PowerShell

+   右键点击 Windows 图标，选择“Windows PowerShell（管理员）”

[PRE16]

[PRE17]

依次运行以下命令：

[PRE18]

[PRE19]

[PRE20]

[PRE21]

Mac用户打开终端的方法：

1.  按下键盘上的 Command (⌘) + 空格键

1.  在弹出的搜索框中输入 终端 或 Terminal

1.  看到 终端 出现后，回车打开

[PRE22]

# 三、安装OpenClaw

在刚打开的 PowerShell 窗口中，执行如下命令，用来安装OpenClaw：（Windows和Mac都输入如下命令）

[PRE23]

[PRE24]

出现如上提示，说明安装成功，可验证是否安装，输入如下命令：

[PRE25]

[PRE26]

当然还可以使用官方一键脚本安装。

Windows系统

[PRE27]

macOS/Linux系统

[PRE28]

# 四、OpenClaw配置

## 一）基本配置（初始化）

在命令行窗口执行：

[PRE29]

执行后，进行交互式配置，显示如下图，是一些警告提示，直接点击【yes】

[PRE30]

选择“**QuickStart**”，并回车

[PRE31]

接下来让你选择API，如下图：

[PRE32]

这块注意，我强调一下：如果你有哪个平台的key，就可以选对应的模型。

如果之前都没接触过，可以跟老秦做相同的实操步骤（如下）。

我是购买阿里云的 Coding Plan Pro，所以我选择按照如下配置，没买不要紧，跟着我做即可，配置完下面内容再去买也来得及。

安装结束后会自动出现提示信息，请根据提示信息完成 OpenClaw 配置，参考配置如下：

[PRE33]

[PRE34]

[PRE35]

[PRE36]

[PRE37]

[PRE38]

## 二）购买阿里云**Coding Plan API**

访问地址：https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

支付宝扫码登录，输入手机号，验证码，如果是首次登录，有可能会有如下提示。

[PRE39]

别慌，去认证一下即可，就是支付宝扫码认证。

认证成功继续打开如上链接的地址，这次页面显示如下图，选择“立即购买”

[PRE40]

如下两个套餐，按需购买，看自己的需求量，首月都挺便宜的。

[PRE41]

如下是套餐详情，老秦选择是Pro，看量；如果你刚刚摸索，可以选择Lite套餐，反正后面可以升级。

[PRE42]

购买后，再次刷新如下页面

https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

可以看到套餐专属API Key，把它复制下来，后面会用到。

[PRE43]

## 三）配置Coding Plan的URL和模型

1.  打开刚才的终端命令行。

1.  运行以下命令打开 Web UI

[PRE44]

会显示如下地址，复制到浏览器打开

[PRE45]

输入如下命令，打开网关：（注意，网关打开不要关闭，否则无法访问页面啦）

[PRE46]

把刚才复制的链接，复制在浏览器中，打开。

[PRE47]

**然后在Web UI的左侧**菜单栏中选择Config > Raw。

[PRE48]

1.  修改配置文件。

**如**下是完整配置文件示例（注：请将 YOUR_API_KEY 替换为您的 Coding Plan API key。）。

也就是说改个key后，直接复制到对应位置即可。