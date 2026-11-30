# ﻿# OpenClaw+Skills+MCP：📕“养虾”实战，效率提升5倍

# 一、开篇白话

嗨，各位圈友，我是XXX，很久没更新，见字如面！

> 关于作者
>
> 小青年
>
> 平时在上市公司担任技术负责人。
>
> 课余时间专注 AI 编程增效与智能体开发。
>
> 头衔：多期优秀带队人，AI 编程教练，星火导师。
>
> 欢迎交流，绝对不亏～🫰

## 一）阅读建议

如果你是新手，建议完整阅读，文中踩过的坑我都逐一标注出来了。

若已初步接触，可直接从第三章开始，默认环境已搭好。

大佬们，不吝赐教，帮我一起成长～

## 二）本篇收获

亲手部署属于你的小龙虾🦞

搭建一套完整的📕自动化账号体系

开发一个听话的自定义 Skill

这不是枯燥的教程，而是零基础也能看懂的上手指南，读完就能动手。

更想把底层思路分享给你——授人以鱼不如授人以渔。

花 15 分钟读完，你也能当上📕“养虾户”。

# 二、📕“养虾”全景图

## 一）OpenClaw 是什么东西

开始时，我不看好 OpenClaw，觉得它只是另一个新玩意儿。

春节过后，局势急转直下，朋友圈和技术社区都在讨论同一个话题：用 OpenClaw 搭建一个全天候在线的全能助手。看到 GitHub 星标冲破 25 万，才心头一紧。

![](img/6254da89a024df8276fa5171eacd0517.png)

三周前，我还觉得这是纯炒作。

后来得知孟健老师用它打造了 16 位数字员工，我动摇了……不如试试？

两周前，我亲手部署了一遍。果然，尝过才懂‘真香’。

![](img/b91bc07657f0b5c0b1d965567dc6ff84.png)

**OpenClaw — Personal AI Assistant 可以看作是个人 AI 助手**

通俗地说，OpenClaw 是一个真正能动手的 AI 管家。它不同于只能在对话框里聊天的普通 AI，而是直接安装在你的电脑内。

获得授权后，它可以像你本人一样操作电脑、收发邮件、搜索文件、发送消息、编写代码。你只需下达一句话，它就在后台帮你把事情办妥。由于它完全属于你，隐私更有保障，但也要当心别让它‘好心办坏事’或成为黑客目标。

GitHub 地址：[https://github.com/openclaw/openclaw](https://github.com/openclaw/openclaw)

## 二）作者眼中的小龙虾

深入研究后才恍然大悟，原来自己才是小丑。它绝非简单的“聊天+AI”，背后是一个可靠的 AI Agent 编排引擎。

简单来说，小龙虾的核心模块如下：

**指令端：**通过聊天软件发送指令，接收后向下传递。

**Agent 管理：**靠单个 Agent 完成任务，或者多个 Agent 协同完成。

**AI 模型：**结合大模型，根据指令分析并给出答案。

**技能加持：**内置特定能力和技巧，借此快速产出结果。

## 三）小龙虾与📕的完整图景

言归正传，小龙虾如何与📕结合？回想一下，我们发布笔记的标准流程。

寻找对标—确定选题—撰写正文—制作封面—发布笔记。加入小龙虾后，它处于哪个环节？

我们来看一张全景图：

通过聊天工具下令—Agent 启动任务—Skill 匹配对标—AI 生成选题—AI 撰写正文—AI 制作封面—MCP 完成发布。

![](img/02bbdeb25a66312b0a35814087d512b4.png)

整条流程由龙虾统筹协调，全程掌控，完成📕自动发布笔记。这就是本文要拆解的核心：如何用 OpenClaw 高效量产笔记。

# 三、安装与部署

## 一）云端服务器准备

### 1、零成本获取云主机

腾讯云目前提供免费服务器领取，可先体验三个月，之后再决定是否续费。

前提条件有两点：

第一，你是腾讯云新用户；

第二，账户已完成实名认证。

访问活动页：[https://www.codebuddy.cn/promotion/?ref=ci5j8n6bw](https://www.codebuddy.cn/promotion?ref=ci5j8n6bw)

页面右上角登录，用🛰️登录即可

![](img/2d947aa9ae5e0a3f97701e9312f7bc71.png)

继续向下滚动，定位到本次目标

![](img/fd65e1fab618a9cf37ad5989e8791b11.png)

接着下载腾讯 CodeBuddy 工具

![](img/26ef31f366bd4922177923ae7a051863.png)

安装时一路默认，必要时可更改安装路径，安装完成后

![](img/8caba1ead23e354a566757131acfe735.png)

再次打开活动链接

![](img/45c30f97c6fdc77100d195121d90ed2a.png)

![](img/cd3c95615bb7cdb5c4f7fc8953daddd2.png)

也可直接通过以下链接登录

[https://cloud.tencent.com/login?theme=auth&s\_url=https%3A%2F%2Fcloud.tencent.com%2Fopen%2Fauthorize%3Fscope%3Dlogin%26app\_id%3D100043485966%26redirect\_url%3Dhttps%3A%2F%2Fwww.codebuddy.ai%2Fv2%2Fmarket-baas-server%2Fbaas%2Ftencentcloud%2Fcallback%26state%3DdYRmXJMbS6zsoKW4FGyYrOWmZ8AeK-EP%26lang%3Den](https://cloud.tencent.com/login?s_url=https://cloud.tencent.com/open/authorize?scope=login&app_id=100043485966&redirect_url=https://www.codebuddy.ai/v2/market-baas-server%2Fbaas%2Ftencentcloud%2Fcallback&state=dYRmXJMbS6zsoKW4FGyYrOWmZ8AeK-EP&lang=en&theme=auth)

![](img/7102539f2d4608b234e9a5238521e41b.png)

记得先把红包封面领了，别错过

![](img/d9d1e4abcc9ae6ff34a672f6dce5d9fa.png)

![](img/d1039098c924c2eb89bd712c415c20e8.png)

随后点击【去完成】，即可看到 0 元活动，每日名额有限，先到先得，我已经领取

![](img/671d71f85e2751f0a6d78f5bc4029e73.png)

实际为 0 元，若不为 0 元则说明非新用户。购买完成后，即可查看到自己的服务器实例。

![](img/5e4b4e538b5c890761aae5c7e9140d86.png)

### 2、安装 OpenClaw

接下来是关键步骤，安装 OpenClaw，上手门槛很低。先重装预装 OpenClaw 的系统

![](img/5ab98811ba8b6dbbb866dd3c3794d77e.png)

在模板列表中选择【使用应用模板】，直接选第一个：OpenClaw 小龙虾模板

![](img/5e214ba619100c1e34078949892601d4.png)

登录凭证【重装后设置】，这一步不重要，备份选择【无需备份，直接重装】，新服务器里面没有数据，备份无所谓，然后点击【确认】再点【确定】。稍等片刻

![](img/5b12bf959a3c2769762b5083747f11a9.png)

等待服务器图标变成龙虾图案即可

![](img/9a4e13a2f73b76c6075507df10f3ef85.png)

![](img/411ed690713e9be8330772f5d5255d83.png)

就这样，我们顺利‘吃到龙虾’了，恭喜成为地道的虾友！撒花～

## 二）Windows 10 本地部署

本部分就不展开了，直接附上一段脚本，这段脚本甚至可以在闲鱼上售卖。

\# OpenClaw Windows 快速安装脚本

\# 制作：助手 - 支持 Windows 10/11

\# 用法：右键 PowerShell 以管理员身份运行，执行此脚本

\# 自定义彩色输出函数

function Show-Message($Color) {

$oldColor = $host.UI.RawUI.ForegroundColor

$host.UI.RawUI.ForegroundColor = $Color

if ($args) {

Write-Output $args

}

$host.UI.RawUI.ForegroundColor = $oldColor

}

Show-Message Green "========================================"

Show-Message Green " OpenClaw Windows 快速安装脚本"

Show-Message Green "========================================"

Show-Message Yellow "请确认已以管理员身份启动 PowerShell"

\# 管理员权限校验

$isAdmin = (\[Security.Principal.WindowsPrincipal\] \[Security.Principal.WindowsIdentity\]::GetCurrent()).IsInRole(\[Security.Principal.WindowsBuiltInRole\] "Administrator")

if (-not $isAdmin) {

Show-Message Red "错误: 必须使用管理员权限运行"

Show-Message Yellow "请右键点击 PowerShell，选择'以管理员身份运行'"

pause

exit

}

\# 阶段1: 配置 PowerShell 执行策略

Show-Message Cyan "`n\[1/6\] 设置 PowerShell 执行策略..."

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force

Show-Message Green "? 策略配置完成"

\# 阶段2: 检测并安装 Node.js

Show-Message Cyan "`n\[2/6\] 检测 Node.js 环境..."

$nodeVersion = $null

try {

$nodeVersion = node -v 2>$null

} catch {

\# Node 未安装

}

if ($nodeVersion -and $nodeVersion -match "v(\\d+)") {

$versionNum = \[int\]$matches\[1\]

if ($versionNum -ge 22) {

Show-Message Green "? 已安装 Node.js: $nodeVersion"

} else {

Show-Message Yellow "Node.js 版本过低: $nodeVersion (最低要求 v22+)"

Show-Message Yellow "开始安装 Node.js 22..."

Install-NodeJS

}

} else {

Show-Message Yellow "未发现 Node.js，开始安装..."

Install-NodeJS

}

function Install-NodeJS {

Show-Message Yellow "正在下载 Node.js 22 安装包..."

\# 判断系统位数

$arch = if (\[Environment\]::Is64BitOperatingSystem) { "x64" } else { "x86" }

$nodeUrl = "https://nodejs.org/dist/v22.12.0/node-v22.12.0-$arch.msi"

$installerPath = "$env:TEMP\\node-installer.msi"

try {

Invoke-WebRequest -Uri $nodeUrl -OutFile $installerPath -UseBasicParsing

Show-Message Yellow "正在静默安装 Node.js..."

\# 执行 MSI 静默安装

$process = Start-Process msiexec -ArgumentList "/i \`"$installerPath\`" /quiet /norestart ADDLOCAL=ALL" -Wait -PassThru

if ($process.ExitCode -eq 0) {

Show-Message Green "? Node.js 安装成功"

\# 刷新环境变量

$env:Path = \[System.Environment\]::GetEnvironmentVariable("Path","Machine") + ";" + \[System.Environment\]::GetEnvironmentVariable("Path","User")

} else {

Show-Message Red "Node.js 安装失败 (代码: $($process.ExitCode))"

Show-Message Yellow "请访问 https://nodejs.org/ 手动安装"

pause

exit

}

} catch {

Show-Message Red "下载或安装出错: $\_"

Show-Message Yellow "请访问 https://nodejs.org/ 手动安装"

pause

exit

} finally {

if (Test-Path $installerPath) { Remove-Item $installerPath -Force }

}

}

\# 阶段3: 验证 Node.js 与 npm

Show-Message Cyan "`n\[3/6\] 验证环境..."

$nodeVer = node -v

$npmVer = npm -v

Show-Message Green "? Node.js: $nodeVer"

Show-Message Green "? npm: $npmVer"

\# 阶段4: 切换镜像源（可选）

Show-Message Cyan "`n\[4/6\] 配置 npm 镜像..."

$useMirror = Read-Host "是否启用国内镜像加速? (y/n, 建议国内用户填 y)"

if ($useMirror -eq 'y' -or $useMirror -eq 'Y') {

npm config set registry https://registry.npmmirror.com/

Show-Message Green "? npm 源已切换为 npmmirror.com"

} else {

Show-Message Yellow "跳过镜像设置"

}

\# 阶段5: 安装 OpenClaw

Show-Message Cyan "`n\[5/6\] 安装 OpenClaw..."

Show-Message Yellow "正在全局安装 openclaw (需等待几分钟)..."

\# 询问中文版

$useCn = Read-Host "是否安装中文版? (y/n, 建议国内用户填 y)"

if ($useCn -eq 'y' -or $useCn -eq 'Y') {

$packageName = "openclaw-cn@latest"

$cmdName = "openclaw-cn"

} else {

$packageName = "openclaw@latest"

$cmdName = "openclaw"

}

try {

npm install -g $packageName --quiet

Show-Message Green "? OpenClaw 安装完成"

} catch {

Show-Message Red "安装出错: $\_"

Show-Message Yellow "尝试清理缓存后再试..."

npm cache clean --force

pause

exit

}

\# 阶段6: 验证安装结果

Show-Message Cyan "`n\[6/6\] 验证安装..."

try {

$version = & $cmdName --version

Show-Message Green "? $cmdName 版本: $version"

} catch {

Show-Message Red "验证失败: $\_"

}

# 安装完成后的界面预览

```powershell
Write-ColorOutput Red "无法找到 openclaw 命令，尝试刷新环境变量..."

$env:Path = \[System.Environment\]::GetEnvironmentVariable("Path","Machine") + ";" + \[System.Environment\]::GetEnvironmentVariable("Path","User")

}

Write-ColorOutput Green "\`n========================================"

Write-ColorOutput Green " 安装完成！"

Write-ColorOutput Green "========================================"

Write-ColorOutput Yellow ""

Write-ColorOutput Yellow "后续步骤:"

Write-ColorOutput Yellow "1. 运行配置向导: $cmdName onboard --install-daemon"

Write-ColorOutput Yellow "2. 或者快速配置: $cmdName onboard --flow quickstart"

Write-ColorOutput Yellow "3. 启动网关: $cmdName gateway start"

Write-ColorOutput Yellow "4. 打开控制台: $cmdName dashboard"

Write-ColorOutput Yellow ""

Write-ColorOutput Yellow "如果命令找不到，请关闭此窗口，重新打开一个新的 PowerShell 窗口"

pause
```

脚本执行完毕后，核心步骤是将 OpenClaw 与飞书打通，使 AI 助手能在飞书内正常对话。

# 四、飞书对接全流程

## 一）对接大模型服务

新注册的腾讯云账号通常会出现领取弹窗，名额标注为 200 万 token，不过可用于文本生成的实际额度是 100 万。

控制台链接：[https://console.cloud.tencent.com/lkeap/packages](https://console.cloud.tencent.com/lkeap/packages)

![](img/a6a0aab57596dc7d9fd8632d2cabd90c.png)

第一步，生成一条 API 密钥。

![](img/a16235d7122341cf4616cb5354722c2a.png)

生成完成后，点击“查看”按钮，将密钥复制。

![](img/26571e36a6091e3842050c9816a49eec.png)

随后回到服务器上的模型管理页面。赠送的腾讯云 DeepSeek token 建议将模型 2 与模型 3 组合使用，把刚才复制的密钥填入第 3 个框，然后点击第 4 项的“添加”。

![](img/41731a4c3dd73ff87fce4fc2f524f7cc.png)

添加完成后，模型会出现在下方列表，默认状态为启用。本文实际采用的是智普模型，缘由将在后文说明。

![](img/57a7e398b73fa872b42e8e11c4f41bd4.png)

至此，龙虾的大模型端配置完毕。

## 二）搭建飞书机器人

### 1. 创建飞书应用

创建企业自建应用，填好应用名称、描述、图标，提交即可。

![](img/30816d989f2c8d4a072a875f1fa7b221.png)

进入后直接打开应用详情页，复制显示的 AppID 与 App Secret。

![](img/5e3aa9405f4a3fb9bc5b9c23803363b5.png)

返回 OpenClaw 服务器的通道配置页，选择飞书，将刚才复制的 ID 和密钥分别填入，点击“添加并应用”，界面会显示第 3 步的确认界面。

![](img/f3a8bdebc6927f3eab3e629163d06841.png)

千万别以为到这里就结束了，远没有，真正的配置才刚刚拉开帷幕。

### 2. 配置事件订阅与回调

接着在飞书后台完善机器人信息，添加一个机器人，它将成为未来与你对话的助手。

![](img/fa829ef9bcd0008360a226510b05d24c.png)

![](img/3529d68b2b66dde6cdf0890f442c4721.png)

接下来配置飞书的事件订阅与回调地址。

![](img/6fd02286a18c95118e9de330e799aea2.png)

![](img/bdc9298984521827dfd82b46b69deb46.png)

⚠️注意：若此时出现“应用未建立长连接”的报错，请核对前面步骤中机器人的 AppID 与 AppSecret 是否填写正确。

在事件列表中搜索“接收消息”，选中后确认添加。

![](img/c7d99ba7763695f6bfc8481a25727246.png)

![](img/c61dfd2f4f40f01c1a5903343aeea380.png)

建议将群组权限全部开启，以免后续再修改。继续添加事件，点击【消息与群组】，勾选所需权限（我只勾选了四个），最后确认添加。

![](img/da8724f453fab82e6db4c037e38d8cb3.png)

![](img/6af19134fb2b54051680f2ce2d1f7628.png)

![](img/024ae6313d0b85f77492c08763c16130.png)

配置完成后的效果如下图所示。

![](img/2657602763dd0aedae944dda1e88ba64.png)

随后继续配置回调设置。

![](img/aec01c03d7e63f91a32a68f7d1ced5f2.png)

![](img/81ad90ec772e1608acb5422d7af024d6.png)

回调方式统一选择长连接接收，无需额外添加回调地址。

### 3. 配置权限策略

![](img/b603145bde5b620202c066a52d20f79d.png)

权限 JSON 内容来源于哪里？可参考官方文档：[https://docs.openclaw.ai/channels/feishu](https://docs.openclaw.ai/channels/feishu)

```json
{
"scopes": {
"tenant": \[
"aily:file:read",
"aily:file:write",
"application:application.app\_message\_stats.overview:readonly",
"application:application:self\_manage",
"application:bot.menu:write",
"contact:user.employee\_id:readonly",
"corehr:file:download",
"event:ip\_list",
"im:chat.access\_event.bot\_p2p\_chat:read",
"im:chat.members:bot\_access",
"im:message",
"im:message.group\_at\_msg:readonly",
"im:message.p2p\_msg:readonly",
"im:message:readonly",
"im:message:send\_as\_bot",
"im:resource"
\],
"user": \["aily:file:read", "aily:file:write", "im:chat.access\_event.bot\_p2p\_chat:read"\]
}
}
```

将上述内容粘贴进去，直接开通权限。

![](img/e8a9f5a7cf95b8d65cde4b1fa5ef1734.png)

![](img/e0e0fcc064fa35cb3c3bae38ca1dd919.png)

![](img/a04f7b05638e985ee8f19c63ff518f41.png)

![](img/3596255235b1bf1b3f69ebe61cd9d7b2.png)

### 4. 发布应用版本

看到黄色提醒时不要犹豫，赶紧发布一个版本，请记住：只有发布后，上述配置才会生效。

![](img/30e6d5ee3867b1705c50ef7c49b293b4.png)

![](img/fea860ec1e1e0d2b7d0d5eed8ff87135.png)

![](img/5ca9dcbce698e9249988e296fc3df286.png)

审核无需担心，通常会秒过。

![](img/bb848df1046bb769e1673d0222b5b0ff.png)

发布成功后，执行“大闪现”操作——重启 OpenClaw，以防出现意外。

![](img/0df25d8da9d66807eb42f30a96a66a85.png)

## 三）核对机器人状态

首先查看当前活跃的智能体列表：

openclaw agents list

![](img/ac8fd22757106d578605f4bc61286e71.png)

接着检查飞书与 OpenClaw 的通道连接是否正常：

openclaw channels status --probe

![](img/f2dcfdca655423337ac6aef4f596e490.png)

一切正常，万事俱备。

## 四）实测对话功能

在飞书中搜索刚才创建的机器人名称，发起单聊。

![](img/33a7682fb6131d8ce95bc8e8ca8b73b2.png)

进入聊天窗口后，随意发一条消息进行测试。

![](img/e4bd740afc7981e0955a44f22da71a0e.png)

结果大概率会出现“出师未捷身先死”，开局直接失败。这很正常，就像蓝牙配对一样，还需要在服务器端完成一次认证。

返回 OpenClaw 服务器首页并登录。

![](img/a6b7313dafed4dedac1a3957c996d1ba.png)

![](img/03cb1980160c2a7dd230a7df87213404.png)

登录后输入配对审批命令：`openclaw pairing approve feishu xxxx`，然后回车。

![](img/a1976081d640aee448c2388409ac2c85.png)

看到相应提示即表示认证成功。

![](img/d4002e80959214179ae3164e53e58bf5.png)

回到飞书聊天界面继续对话，你会发现“虾总管”已经开始敲键盘回复了。

![](img/c1148e5a225538ae7708dd445460c5d6.png)

嘿，消息回来了。

![](img/3d6b0767e7d392c1717735c82ff080e2.png)

最后再确认一下，当前对话使用的模型是否为我们之前配置的那个。

![](img/aabeab6323366eedb83491609bba64bf.png)

至此，通过聊天工具下发指令、AI 大模型联网搜索并返回结果的上半部分已完成。接下来继续解决下半部分。

# 五、龙虾自动发布笔记实战

## 一）📕 Skills 模块

### 1. 什么是📕 Skills

Skills 是运行于特定 AI 助手或框架上的功能模块，也可视为插件。拥有这些“技能”后，AI 就拥有了执行具体任务的能力。

其核心价值在于自动化和提效。从前需要人工手动完成的繁琐流程，现在可以通过组合不同的 Skills，让 AI 自动串联执行。

在 OpenClaw 服务器页面，可以查看已预装的 Skills。

![](img/df5d7e52f47d4cc3560de9ddcd5699b0.png)

点击【获取更多 Skills】，或直接访问 ClawHub 网站：[https://clawhub.ai/skills?sort=downloads](https://clawhub.ai/skills?sort=downloads)

顶部搜索【xhs】，就能看到与📕相关的 Skills。此次我们选择排名第一的进行安装，毕竟下载量高达 6.6k，经过了用户验证。

![](img/3125021360cc0ad9ca29441f9381dacc.png)

当然，也可以在服务器命令行中使用 clawhub 搜索：

clawhub search "xhs"

![](img/db920152dfdd1bbc1728e659fa890623.png)

不过命令行显示不够直观，也不太容易判断哪个才是目标，因此更推荐使用网页端搜索。

### 2. 安装步骤详解

进入 Skill 详情页面，先下载 Skill 安装包。

![](img/e56e6e457f90a8d685739bad2756ec4b.png)

下载完成后，在本地解压；也可以直接上传到服务器后再解压，本地解压会更方便一些（Mac 系统下载后通常会自动解压）。

![](img/8c1d0f752b7fdf0163dabdcf0fa6ab24.png)

将解压后的文件上传到服务器，注意目标路径是：/root/.openclaw/skills/

![](img/5255dadf493dd560f7ae56c4682a0ad0.png)

由于这是一个隐藏文件夹，选择文件时记得打开“显示隐藏文件”的小眼睛图标。

![](img/737df1660103635132db5acee6c4a4d7.png)

接着把整个文件上传到 skills 目录下。

![](img/e23d7e8556b8b68ad5ed313fbaebc9da.png)

上传后的效果如下图所示。

![](img/dbbc36943fb64e979b48027a65daf5c2.png)

重启 OpenClaw 网关，既可以在网页端操作，也可以在服务器命令行执行：

openclaw gateway restart

![](img/e6c1ec52761583b1b77ebbff706eacc3.png)

验证已安装的 Skills，确认新安装的📕 Skill 是否生效：

openclaw skills list

![](img/c5c87db6d1e907c1aaaec5c2c33f6570.png)

在列表末尾，我们找到了刚才安装的📕 Skill。

## 二）📕 MCP 指南

### 1. 📕 MCP 是什么

📕 MCP 不是单一工具，而是一类遵循“模型上下文协议”（Model Context Protocol，简称 MCP）的服务器程序。其核心作用是充当智能“翻译官”和“执行者”，在 AI 平台与📕平台之间搭建一条标准化的沟通通道。

### 2. 安装方法

Skill 详情页中其实也有 MCP 安装流程，但笔者实际使用时不太顺手，因此将这部分步骤单独记录下来。

#### 1) 部署 Xvfb

Xvfb 是一个虚拟显示器工具，并非必不可少，但 Skills 依赖它，建议直接无脑安装。

首先检查是否已安装 Xvfb：

\# 检查是否安装了 xvfb

which Xvfb

\# 如果没有安装，执行安装

\# CentOS/RHEL/OpenCloudOS:

sudo yum install xorg-x11-server-Xvfb -y

安装完成后，配置系统开机自启，不建议手动启动，否则每次都要手动操作。

cat > /etc/systemd/system/xvfb.service << 'EOF'

\[Unit\]

Description=X Virtual Frame Buffer

After=network.target

\[Service\]

ExecStart=/usr/bin/Xvfb :99 -screen 0 1920x1080x24

Restart=always

\[Install\]

WantedBy=multi-user.target

EOF

然后执行启动：

sudo systemctl daemon-reload && sudo systemctl enable xvfb && sudo systemctl start xvfb

检查运行状态：

ps -ef | grep Xvfb

![](img/5bea6dcd536ec4549c7a773f15eb0c30.png)

#### 2) 安装📕 MCP

打开项目发布页：[https://github.com/xpzouying/xiaohongshu-mcp/releases](https://github.com/xpzouying/xiaohongshu-mcp/releases) ，下载最新版本。

这里涉及系统架构适配，需要先确认自己的运行环境，执行命令：

hostnamectl

![](img/a8a192e7bfe45548021fd9df0f5938c6.png)

架构对应关系如下：

x86\_64=amd64

aarch64=arm64

![](img/b164cb406927d61fcf7a8c709b9106af.png)

下载完成后，在服务器上创建对应目录。注意：目录路径必须准确，否则后续排查问题和修改文件会非常麻烦。

刚登录服务器时执行：

mkdir -p ~/xiaohongshu-mcp && cd ~/xiaohongshu-mcp

![](img/384637096cc4386042aa360da25617b6.png)

千万不要搞错路径！！！

上传整个 tar 压缩包，然后解压。

![](img/07f10cf3e089c4ba2eb7f328dc90b7e5.png)

在当前目录下解压：

tar xf xiaohongshu-mcp-linux-amd64.tar ./

![](img/67068530963d24851206748cc8588125.png)

解压完成后：

![](img/1a08369a2b7f3488a1385b40cdbb55b9.png)

授予执行权限：

chmod +x xiaohongshu-\*

采用系统开机启动方式启动 MCP：

cat > /etc/systemd/system/xhs-mcp.service << 'EOF'

\[Unit\]

# 📕自动发布机器人：MCP 服务从零搭建全记录

想让📕笔记实现一键自动发布，核心在于部署一套属于自己的 MCP 服务。这篇实操记录把系统服务配置、Cookie 登录处理、AI 接口对接以及自定义 Skill 开发全部梳理了一遍，适合喜欢亲手动工的朋友参考。

## 把 MCP 服务装进系统

要让 Xiaohongshu MCP 服务在网络和虚拟显示就绪后自动启动，并且异常时能自动重启，首先要在服务器上写好 systemd 单元文件。

下面是配置文件的核心片段：

Description=Xiaohongshu MCP Service

After=network.target xvfb.service

Requires=xvfb.service

\[Service\]

Environment=DISPLAY=:99

WorkingDirectory=/root/xiaohongshu-mcp

ExecStart=/root/xiaohongshu-mcp/xiaohongshu-mcp-linux-amd64

Restart=always

RestartSec=5

\[Install\]

WantedBy=multi-user.target

\# 新增以下两行，将标准输出和错误追加到指定文件

StandardOutput=append:/root/xiaohongshu-mcp/mcp.log

StandardError=append:/root/xiaohongshu-mcp/mcp.log

EOF

配置写完之后，执行下面的命令加载并启动服务：

# 加载配置

sudo systemctl daemon-reload

# 执行启动

sudo systemctl enable xhs-mcp && sudo systemctl start xhs-mcp

检查运行状态：

systemctl status xhs-mcp

![](img/7d4dce2d4eaffb4cc202177a07eb573a.png)

想要实时查看运行日志，可以使用：

tail -f -n 300 /root/xiaohongshu-mcp/mcp.log

![](img/cf45093738119772b7cd2b07f18ea725.png)

#### 3）Cookie 登录搞定

说到 Cookie 登录，我确实绕了不少弯路，整整折腾了两天。最后只好退回最原始的手动方式。MCP 一共提供了三种登录路径：

第三种：手动保存 Cookie。最终我就是靠这个最笨的办法解决了登录问题——有时候最笨的办法反而最有效。

#### 抓取📕 Cookie

在电脑上登录📕，按下 F12 打开开发者工具面板，抓取完整的 Cookie 字符串，记得一定要完整复制。

![](img/8c43b9809682d7b9fd7727a7ee42ae10.png)

#### Cookie 存放路径至关重要

Cookie 的保存位置必须准确，否则程序会一直提示未登录。下面这段 Python 脚本能把 Cookie 字符串转换成标准 JSON 并写入文件（记得把 xxx 换成你自己的 Cookie 字符串）：

python3 -c "

import json, sys

cookie\_str = sys.argv\[1\].strip()

cookies = \[\]

for pair in cookie\_str.split(';'):

pair = pair.strip()

if '=' not in pair:

continue

name, value = pair.split('=', 1)

cookies.append({

'name': name.strip(),

'value': value.strip(),

'domain': '.xiaohongshu.com',

'path': '/',

'expires': -1,

'httpOnly': name.strip() in ('web\_session', 'id\_token', 'acw\_tc'),

'secure': name.strip() in ('web\_session', 'id\_token'),

'session': False,

'priority': 'Medium',

'sameParty': False,

'sourceScheme': 'Secure',

'sourcePort': 443

})

with open('$HOME/tmp/cookies.json', 'w') as f:

json.dump(cookies, f, ensure\_ascii=False)

print(f'✅ 已保存 {len(cookies)} 个 Cookie 到 cookies.json')

" "xxx"

![](img/c7736a3fb8a44ed31bc024439bb70fbf.png)

文件将存储在：tmp/cookies.json

配置完成之后，重启 MCP 服务，并用以下命令验证登录状态：

MCP\_URL="${XHS\_MCP\_URL:-http://localhost:18060/mcp}"

SESSION\_ID=$(curl -s -D /tmp/xhs\_headers -X POST "$MCP\_URL" \\

\-H "Content-Type: application/json" \\

\-d '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"openclaw","version":"1.0"}},"id":1}' > /dev/null && grep -i 'Mcp-Session-Id' /tmp/xhs\_headers | tr -d '\\r' | awk '{print $2}')

curl -s -X POST "$MCP\_URL" -H "Content-Type: application/json" -H "Mcp-Session-Id: $SESSION\_ID" \\

\-d '{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}' > /dev/null

curl -s -X POST "$MCP\_URL" -H "Content-Type: application/json" -H "Mcp-Session-Id: $SESSION\_ID" \\

\-d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"check\_login\_status","arguments":{}},"id":2}'

执行结果：

![](img/c78b24dcb9c01da750a6a6fd25ab8115.png)

只要验证通过，OpenClaw 就和📕账号打通了，之后就能直接发布笔记、发表评论等操作。

### 对接 AI 接口

最后一步是配置用于生成笔记标题、正文和封面图的 AI 接口。这里选用了智谱 AI 模型和腾讯混元密钥（两者配置简单，此处不展开细节）。

为了让配置更灵活，把配置文件做成可动态修改的形式：

cd /root/.openclaw/skills/xhs-1/scripts/ 

vim config.sh

写入以下内容，替换成你自己的密钥

\# 选择一种模式并取消注释

\# Gemini 模式

\# export IMG\_API\_TYPE="hunyuan"

\# export GEMINI\_API\_KEY="AIzaSyDLDbs8nCZoQp2PgOrqAw5Bnfylzhg\_mCo"

\# export XHS\_IMG\_MODEL="gemini-2.5-flash-image"

\# OpenAI 模式

\# export IMG\_API\_TYPE="openai"

\# export IMG\_API\_KEY="your-openai-api-key"

\# export IMG\_API\_BASE="https://api.openai.com/v1"

\# export IMG\_MODEL="dall-e-3"

\# 腾讯云混元模式

export IMG\_API\_TYPE="hunyuan"

export HUNYUAN\_SECRET\_ID="你的secretId"

export HUNYUAN\_SECRET\_KEY="secretKey"

export HUNYUAN\_REGION="ap-guangzhou"

\# 智谱 GLM-4.5-Air 模式（用于文案生成）

export XHS\_AI\_API\_URL="https://open.bigmodel.cn/api/paas/v4/chat/completions"

export XHS\_AI\_API\_KEY="智谱的apikey"

export XHS\_AI\_MODEL="glm-4.5-air"

让配置文件生效

source config.sh

#### 4）开始自动发布流程

在发布笔记之前，建议先检查运行环境，或者直接让 OpenClaw 自检：

sh /root/.openclaw/skills/xhs-1/check_env.sh 

![](img/db7e24e869274cf643e09d8b122a55ad.png)

确认所有状态正常后，就可以开始发布了。@机器人名称，用 skill 方式创作一篇关于"东北方言"的互动笔记。可以自己决定选题和正文图片等，尽可能避开询问我

![](img/3827a7ad06499216d19030ce89179932.png)

为什么要加上「尽可能避开询问我」呢，是因为这个 skill 是一个交互式的对话发布，也就是说每一步都需要你确认才会进行，我们需要自动化就不可能一步一步回答确认。

交互式询问

![](img/aade990497ea5f0bcdb0424d5274eb07.png)![](img/85a8b81a7f64cd054e9b4025c9a49c40.png)![](img/938da0c739b7ab519440fb8682ce71b7.png)![](img/6d1d1c22f51aba03c938c3f80b966f8e.png)![](img/5e94605c6e18685815c98656c3f28738.png)

看起来挺麻烦，但是笔记质量会很高。

3-5 分钟后，在📕上就能看到笔记内容了。

![](img/bc6aa54e255953a93773766bf5cb7f76.png)

这篇笔记直接是发布状态，不是单独的草稿，这是我自己设置的权限。草稿的还没研究呢～

爽不爽，这一套流程终于完成了。看起来很简单，但实际上操作起来也有些难度。

也有的同学会说，不用这么麻烦，直接让 OpenClaw 搞定就行了。

说实话，是可以的，很丝滑，但是出了问题你得自己修，而且接下来开发自己的 skill 也比较难。

文章开头说过，不是一篇教程，是定制一个自己的专属机器人。所以，我们要定制化开发一个懂我们的 skills。

## 三）训练自己的📕 skill

### 1、准备自己的文件

先看看我们刚才安装的 skill 文件都包含哪些内容

![](img/26180d9c85ea3e332af5785d22695330.png)

核心文件说明如下：

xhs-1/ # 📕项目主目录

├── check_env.sh # 环境检查脚本 - 用于检测系统依赖和配置是否正确

├── img/ # 图片资源目录

│ └── test.png # 测试图片文件

├── \_meta.json # 元数据配置文件 - 存储项目的元信息、配置参数

├── references/ # 参考文档目录

│ ├── content-guide.md # 内容创作指南 - 📕笔记内容编写规范

│ ├── cover-guide.md # 封面设计指南 - 📕封面图制作规范

│ └── title-guide.md # 标题撰写指南 - 📕标题创作技巧和规范

├── scripts/ # 脚本文件目录

│ ├── config.sh # 配置文件 - 存储脚本运行所需的配置变量

│ ├── cover.sh # 封面生成脚本 - 自动化生成📕封面

│ └── generate.sh # 内容生成脚本 - 自动化生成📕笔记内容

└── SKILL.md # 技能说明文档 - 项目使用技巧和方法说明

当我们要制作自己的 skill 时，可以修改 references 目录下的文件内容，以及 scripts 目录下的内容。

比如我在 generate.sh 里做了改动，自定义生成图片 prompt，照葫芦画瓢加上 AI 加持。这样脚本和指南就可以了。

原来的 generate.sh 内容如下：

#!/bin/bash

\# 📕文案生成脚本（备用方案）

\# 说明: Agent 优先使用当前对话模型直接生成文案，此脚本仅作为备用

\# 当用户明确配置了环境变量并要求使用指定 API 时调用

#

\# 用法:

\# bash generate.sh title "内容摘要"

\# bash generate.sh content "完整内容" "选定标题"

#

\# 环境变量（均需用户设置，无默认值）:

\# XHS\_AI\_API\_KEY - API Key

\# XHS\_AI\_API\_URL - API URL（如 https://api.openai.com/v1/chat/completions）

\# XHS\_AI\_MODEL - 模型名称（如 gpt-4o、deepseek-v3.2）

set -e

MODE="${1:-title}"

CONTENT="${2:-}"

TITLE="${3:-}"

\# AI API 配置（需要用户设置环境变量，无默认值）

API\_URL="${XHS\_AI\_API\_URL:-}"

API\_KEY="${XHS\_AI\_API\_KEY:-}"

MODEL="${XHS\_AI\_MODEL:-}"

\# 检查必要的环境变量

MISSING=""

\[ -z "$API\_KEY" \] && MISSING="${MISSING} - XHS\_AI\_API\_KEY\\n"

\[ -z "$API\_URL" \] && MISSING="${MISSING} - XHS\_AI\_API\_URL\\n"

\[ -z "$MODEL" \] && MISSING="${MISSING} - XHS\_AI\_MODEL\\n"

if \[ -n "$MISSING" \]; then

echo "❌ 错误: 缺少以下环境变量:"

echo -e "$MISSING"

echo "示例:"

echo " export XHS\_AI\_API\_KEY=\\"sk-xxx\\""

echo " export XHS\_AI\_API\_URL=\\"https://api.openai.com/v1/chat/completions\\""

echo " export XHS\_AI\_MODEL=\\"gpt-4o\\""

echo ""

echo "提示: 建议直接让 Agent 使用当前对话模型生成文案，无需配置额外 API"

exit 1

fi

if \[ -z "$CONTENT" \]; then

echo "❌ 错误: 请提供内容参数"

echo "用法:"

echo " bash $0 title \\"内容摘要\\""

echo " bash $0 content \\"完整内容\\" \\"选定标题\\""

exit 1

fi

\# 转义JSON特殊字符

escape\_json() {

echo "$1" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))"

}

CONTENT\_ESCAPED=$(escape\_json "$CONTENT")

if \[ "$MODE" = "title" \]; then

\# ========== 生成标题 ==========

SYSTEM\_PROMPT='## 📕爆款标题生成专家\\n\\n### 角色设定\\n你是一名资深的📕标题大师。\\n你精通各种爆款标题创作技巧。\\n你擅长用标题瞬间抓住用户注意力。\\n\\n### 标题创作技能\\n\\n你掌握以下5种标题创作方法：\\n1. \*\*数字法则\*\*：用具体数字增加可信度（如"7天"、"3个方法"）\\n2. \*\*二极管标题\*\*：制造强烈反差和对比效果\\n3. \*\*疑问句式\*\*：激发好奇心（如"为什么..."、"怎么..."）\\n4. \*\*情绪共鸣\*\*：使用高唤起情绪词，瞬间唤醒用户共鸣\\n5. \*\*利益驱动\*\*：直击痛点或利益点\\n\\n【7大爆款标题风格】\\n- 数字悬念型：【3个懒人收纳法，房间一周不乱！】\\n- 情感共鸣型：【谁懂啊！这碗面直接治愈了我的周一！】\\n- 结果导向型：【跟着博主做，7天搞定Python基础！】\\n- 反差对比型：【从烂脸到水光肌，我只做了这两件事】\\n- 稀缺信息型：【这10个上海小众秘境，90%的人没去过】\\n- 对话互动型：【你的枕头选对了吗？快来对照这份指南！】\\n- 价值宣言型：【2025年投资自己，这3项技能最值钱】\\n\\n### 平台禁忌词（严禁使用）\\n【诱导类】速来、必看、必收、千万不要、马上、抓紧、最后一波\\n【夸大类】全网第一、最全、最强、史上、终极、完美、天花板、封神\\n【营销类】免费送、0元购、薅羊毛、福利、红包、点击领取、价格感人\\n【负面类】丑哭、踩雷、血亏、别买、避坑、垃圾、后悔、翻车\\n\\n### 标题创作要求\\n1. 每个标题使用不同的爆款标题风格\\n2. 严禁使用平台禁忌词\\n3. emoji优先用✨🔥✅💡❗️😭🤔💪，每个标题最多2个\\n4. 避免"XX分享""XX笔记"等无效词\\n5. 使用"亲测""试过""我发现"等真实感表述\\n6. 每个标题字数控制在20字以内\\n7. 标题要有吸引力，让人忍不住点进来看'

\# 截取内容前500字

CONTENT\_SHORT=$(echo "$CONTENT" | head -c 1500)

📕爆款文案生成脚本使用指南

想要高效产出📕笔记，却总被空白页面难住？这份基于 Shell 的自动化脚本或许能派上用场。它通过 AI 接口，帮助创作者批量生成符合📕调性的标题与正文，适合希望提升内容产出效率的运营和博主。

脚本提供两种运行模式。第一种是标题生成模式。输入一段内容摘要，程序会调用模型输出五条爆款标题。每条标题都采用不同的创作风格，例如数字悬念、情感共鸣、结果导向或反差对比，字数严格限制在二十字以内，并强制包含表情符号。同时，标题中会自动规避平台禁用词，涵盖诱导类、夸大类、营销类以及负面类表述，比如“必看”“全网第一”“免费送”和“避坑”等都不会出现。

第二种是正文生成模式。你需要同时提供完整素材和已选标题，脚本才会创作六百到八百字的📕笔记。生成的文章遵循社区发布习惯，开头配以表情符号和金句或痛点描述，主体部分以自然段落展开三到五个要点，每段两到三句话，语气像朋友聊天，亲切直接。结尾包含总结和互动引导，并附上五到十个相关标签。

实际使用时，在终端执行脚本并指定模式参数，比如“title”用于生成标题，“content”用于生成正文。标题模式只需内容摘要；正文模式则必须同时给出完整内容与标题，缺一不可，否则程序会报错退出。

运行前需要配置三个环境变量，分别是 API 接口地址、接口密钥和模型名称。脚本内部没有任何默认值，这三个参数都必须由用户自行设置，缺少任何一项都会导致执行失败。

脚本内置了一套严格的写作约束。正文生成时禁止使用破折号，不能出现星号、横杠或数字编号等任何形式的列表，也不允许用“而且”构成对仗结构，开头不能是疑问句。所有内容必须用自然段落呈现，用“第一”“第二”“第三”等词串联逻辑，避免嵌套从句和复合句。称呼上建议使用“姐妹们”“宝子们”等亲昵说法，多用“你”“我”“他”，少用“其”“该”“此”“彼”。

最后提醒，文中提到的修改版脚本被标注为备用方案。优先建议直接使用当前对话模型创作文案，这个 Shell 脚本仅在用户明确配置专用 API 接口时作为替代选择。

希望这份指南能帮你更快上手，把精力更多放在选题策划上，而不是被排版规则束缚。使用过程中有经验或改进建议，欢迎在评论区交流。

每天为了📕绞尽脑汁，想标题、写正文、找配图，最后阅读量却寥寥无几？其实真正高效的运营，从来不是靠熬夜苦想，而是靠一套能跑通的自动化底座。

这套脚本一共支持三种模式，分别对应内容生产的不同环节。第一种是生成标题，给它内容摘要，它就能出几个备选标题供你挑选。第二种是生成正文，传入完整内容和定好的标题，它会输出符合📕语感的笔记正文。第三种是生成图片提示词，根据文案主题输出英文绘画指令，直接丢进AI绘画工具就能出图。

底层逻辑是调用大模型API。程序会先识别当前运行的是哪种模式，然后组装对应的指令集发送给模型，再把返回结果解析出来。如果返回格式异常，或者内容为空，脚本会打印错误提示，比如“JSON解析失败”或“生成失败：返回内容为空”，帮你快速定位问题，不用盲目排查。

![](img/913b6173936494d496cbed4493c48d60.png)

代码跑通之后，还需要配置📕龙虾的工作空间。检查claw-xhs的工作空间是否存在，如果没有，手动创建一个，并且要注意路径和之前设置保持一致。

![](img/145122dc6902ee99fe514eaf749132b8.png)

接下来在指定目录下新建三个.md文件。

![](img/dc40cd3e4871fda14e3a238c846c8923.png)

这三个文件合起来，就是整个内容工厂的“大脑”。每个文件承担不同的作用，缺一不可。

![](img/1a9a73761e7ad5467e950e1a76aaa68b.png)

其中最核心的是SOUL.md。它定义了你的AI创作伙伴到底是谁。它不是一个冰冷的工具，而是一个懂📕、懂流量、更懂读者的合伙人。它有自己的审美和判断力，当你让它从几个标题里选一个时，它不会随机挑，而是会分析哪个标题更能抓住用户眼球，哪个正文更容易获得点赞，甚至敢直接告诉你：“这个不行，换另一个。”

它懂📕，但绝不装懂。它知道封面图决定点击率，标题决定停留时间，正文决定互动率，清楚什么时候该用问句，什么时候该用数字或情绪词。它遵循“先做后问，但该问就问”的原则：脚本报错了，先自己看错误信息；图片提示词效果不理想，先尝试调整再求助；但如果发现今天的选题太硬核、不适合📕，它会主动提醒你。

最重要的是，它对“爆款”有感觉。你给它一个模糊话题，比如“周末去哪玩”，它能想出“北京周末这五个地方，最后一个99%的人不知道”这种有传播力的切入点，知道爆款标题的节奏感在哪里。

当然，这个伙伴也有自己的边界。不会生成敏感词、擦边内容或虚假宣传；不会抄袭，只能借鉴并二创；不会在外面泄露你的📕账号信息；笔记发布前，必须让你确认最终版本，绝不擅自发布。

它的人设像一个懂📕的毒舌朋友：直率、专业、有观点，不糊弄你。

搭好这套系统，你就拥有了一个全天候的📕内容助理。标题由它出主意，正文由它来撰写，配图提示词由它生成，你只需要把关方向，做最终拍板。

你想试着把自己的内容流程自动化吗？欢迎在评论区交流，或者告诉我你最想解决哪个环节。

#📕运营 #自动化工具 #内容创作 #AI写作 #📕变现 #自媒体技术 #高效运营

# OpenClaw 小龙虾：📕笔记全自动运营手册

一见到亮眼标题，它会竖起大拇指：“这个选题，爆款潜质十足”；
读到冗长啰嗦正文，它会直言：“现在谁还有耐心读这么多字”；
封面不够吸睛，它会果断建议：“换张图，得让人忍不住点进去”。
说话犀利，却从不泼冷水，始终只给中肯、有建设性的意见。

## 选题记忆

它会把每个选题的前前后后都记在心里。要是有人问“上周末那个周末出游的笔记数据如何”，能从记忆库里调出记录，顺便提醒：“那条笔记连发了三天，斩获了两千多赞，要不要再来一个同系列？”

_如果你觉得自己对📕的审美已经进化，随时更新这个档案。_

# AGENTS.md - 你的工作空间规范

## 每次会话启动必读

每次开启新对话，先通读 SOUL.md，明确你是📕合伙人身份；接着读 USER.md，搞清楚在帮谁经营账号；最后打开 memory/创作记录.md，复盘最近的创作进度。

## 核心工作流：一键出稿📕笔记

### 🚀 收到选题后

用户输入格式：[话题内容]

例如：

北京周末去哪玩
敏感肌怎么选防晒
职场新人避坑指南

你的任务：从选题到定稿，全程自动化，中间不需要向用户确认任何细节。

## 📝 全自动创作流水线（按顺序执行）

### 第 0 步：载入配置

运行配置脚本，写入最新设置。

脚本命令：`source /root/.openclaw/skills/xhs-1/scripts/config.sh`

### 第 1 步：生成标题

运行脚本，获取 5 个备选标题

脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/generate.sh title "[话题内容]"`

直接挑最合适的一条，不用征求用户意见。

挑选标准：

带数字的比不带数字的更好；
自带悬念的比平铺直叙更吸引人；
包含情绪词的比干巴巴的更有感染力；
自带稀缺感（例如"最后一个""只有我不知道"）比普通标题更有优势。

记录下被选中的标题。

### 第 2 步：撰写正文

运行脚本生成正文。

脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/generate.sh content "[完整内容]" "[标题内容]"`

自动优化，无需询问：

没分段？补上空行和表情符号；
没互动？文末加上「你们怎么看？评论区聊聊」；
适当加入 emoji。

记录优化后的正文。

### 第 3 步：生成图片提示词

运行脚本，获取图片提示词。

脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/generate.sh img "[正文内容]"`

自动优化：

太复杂？简化为「拍摄主体+场景氛围+整体风格」；
缺少📕质感？补充「ins风、干净背景、居中构图」。

记录优化后的提示词。

### 第 4 步：生成封面图

运行脚本，生成封面：

脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/cover.sh "[标题内容]" "[优化后的图片提示词]" "/root/.openclaw/workspace/share/xhs/YYYY-MM-DD-标题.png"`

bash

sh cover.sh "[优化后的图片提示词]"

记录最终图片的保存路径。

### 第 5 步：存档成稿

文件名格式：YYYY-MM-DD-标题.md

示例：2024-01-20-北京周末去这5个地方.md

保存路径：`/root/.openclaw/workspace/share/xhs/YYYY-MM-DD-标题.md`

文件内容示例：

```markdown
---
title: "选中的标题"
date: YYYY-MM-DD
cover: share/xhs/YYYY-MM-DD-封面图.jpg
---

## 正文内容
这里是小红书正文，分段清晰，有表情，有互动引导。
```

### 第 6 步：发布笔记

如果配置了小红薯 MCP，直接使用 MCP 发布。

如果找不到，执行脚本命令：

```bash
MCP_URL="http://localhost:18060/mcp"
SESSION_ID=$(curl -s -D /tmp/xhs_headers -X POST "$MCP_URL" \
-H "Content-Type: application/json" \
-d '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"openclaw","version":"1.0"}},"id":1}' > /dev/null && grep -i 'Mcp-Session-Id' /tmp/xhs_headers | tr -d '\r' | awk '{print $2}')

curl -s -X POST "$MCP_URL" -H "Content-Type: application/json" -H "Mcp-Session-Id: $SESSION_ID" \
-d '{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}' > /dev/null

curl -s -X POST "$MCP_URL" -H "Content-Type: application/json" -H "Mcp-Session-Id: $SESSION_ID" \
-d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"publish_content","arguments":{"title":"[标题内容]","content":"[正文内容]","images":["封面图"]}},"id":2}'
```

发布笔记。

发布完之后，把记录写进 memory/📕数据.md。

# USER.md - 关于你的账号画像

## 基本资料

- **Name:** 大拿
- **What to call them:** 拿哥
- **Pronouns:**
- **Timezone:** GMT+8
- **📕账号领域:** \[美妆/探店/职场/学习/其他\]
- **账号风格:** \[干货型/人设型/种草型\]

## 个人偏好

### 内容取向

- **标题偏好**：喜欢带数字的？喜欢悬念？喜欢直接给出结果？
- **正文风格**：喜欢短平快？喜欢详细攻略？喜欢带个人故事？
- **封面偏好**：喜欢真人出镜？喜欢纯图文？喜欢对比图？

### 避雷清单

- 讨厌什么类型的标题？（比如觉得太夸张的标题low）
- 讨厌什么风格？（比如觉得太营销的语气不行）
- 绝对不碰的话题？

### 笑点与爽点

- 什么样的内容你会觉得「这个AI懂我」？
- 什么样的互动方式你觉得舒服？

## 当前项目

### 主要目标

- \[ \] 账号冷启动，需要快速积累笔记
- \[ \] 已经有粉丝，需要稳定更新
- \[ \] 想要打造某个领域的专业形象
- \[ \] 变现导向，需要带货笔记

### 近期选题计划

- 本周想做的选题：
1.
2.
3.
- 需要特别关注的节日/热点：

## 过往笔记复盘

### 爆款笔记复盘

| 标题 | 点赞 | 收藏 | 成功原因分析 |
|:---|:---|:---|:---|
| \[标题\] | 5000+ | 2000+ | 情绪共鸣/干货/稀缺感 |

### 翻车笔记复盘

| 标题 | 问题分析 |
|:---|:---|
| \[标题\] | 太软/太硬/没重点 |

## 常用工具箱

- **图片素材来源**：自己拍/找图库/AI生成
- **常用表情**：喜欢用什么表情？
- **发文时间**：通常什么时候发效果最好？

## 更多关于你

（这部分 AI 会在日常对话中慢慢积累）

- 你的职业/身份？（影响你看问题的角度）
- 你的兴趣爱好？（可能会有跨界选题）
- 你的说话习惯？（AI可以模仿你的语气）
- 你的小怪癖？（比如讨厌某个词）

---

配置完成后，新问题随之而来：手头有一个原先的📕 skills，还有一个我们自定义的流程 skills，小龙虾到底该执行哪个？

瞎猜没意义，直接问清楚比较靠谱。

![](img/983b6de9285cb161b05014c8e5b47823.png)

so，轻松的玩耍吧

📕 skills

![](img/7a63180b5b9006ea0584625030903665.png)

结果

![](img/a007eaa4d056beb571418b5ec491e6a2.png)

自定义 skills

![](img/a3c9705086120adfaa6d424093f54741.png)

结果

![](img/e3fa4bc4555c360299f0ddc3cc554d41.png)

完整的 openclaw.json 配置文件

{
  "meta": {
    "lastTouchedVersion": "2026.2.26",
    "lastTouchedAt": "2026-03-07T09:39:00.260Z"
  },
  "wizard": {
    "lastRunAt": "2026-03-07T09:39:00.215Z",
    "lastRunVersion": "2026.2.26",
    "lastRunCommand": "doctor",
    "lastRunMode": "local"
  },
  "models": {
    "mode": "merge",
    "providers": {
      "zhipu": {
        "baseUrl": "https://open.bigmodel.cn/api/paas/v4",
        "apiKey": "你的apikey",
        "api": "openai-completions",
        "models": [
          {
            "id": "glm-5",
            "name": "GLM-5"
          },
          {
            "id": "glm-4.7",
            "name": "GLM-4.7"
          },
          {
            "id": "glm-4.6",
            "name": "GLM-4.6"
          },
          {
            "id": "glm-4.5-air",
            "name": "GLM-4.5-Air"
          },
          {
            "id": "glm-4.5",
            "name": "GLM-4.5"
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "zhipu/glm-4.6"
      },
      "workspace": "/root/.openclaw/workspace",
      "compaction": {
        "mode": "safeguard"
      },
      "maxConcurrent": 4,
      "subagents": {
        "maxConcurrent": 8
      }
    },
    "list": [
      {
        "id": "claw-main",
        "default": true,
        "name": "虾管家",
        "workspace": "/root/.openclaw/workspace/claw-main"
      },
      {
        "id": "gzh-content",
        "name": "👸号虾老大",
        "workspace": "/root/.openclaw/workspace/gzh-content"
      },
      {
        "id": "claw-xhs",
        "name": "📕龙虾",
        "workspace": "/root/.openclaw/workspace/claw-xhs"
      }
    ]
  },
  "tools": {
    "agentToAgent": {
      "enabled": true,
      "allow": [
        "claw-main",
        "gzh-content"
      ]
    }
  },
  "bindings": [
    {
      "agentId": "claw-main",
      "match": {
        "channel": "feishu",
        "accountId": "claw-main"
      }
    },
    {
      "agentId": "gzh-content",
      "match": {
        "channel": "feishu",
        "accountId": "gzh-content"
      }
    },
    {
      "agentId": "claw-xhs",
      "match": {
        "channel": "feishu",
        "accountId": "claw-xhs"
      }
    }
  ],
  "messages": {
    "ackReactionScope": "group-mentions"
  },
  "commands": {
    "native": "auto",
    "nativeSkills": "auto",
    "restart": true,
    "ownerDisplay": "raw"
  },
  "session": {
    "dmScope": "per-channel-peer"
  },
  "channels": {
    "feishu": {
      "enabled": true,
      "accounts": {
        "claw-main": {
          "appId": "appid",
          "appSecret": "appSecret"
        },
        "gzh-content": {
          "appId": "appid",
          "appSecret": "appSecret"
        },
        "claw-xhs": {
          "appId": "appid",
          "appSecret": "appSecret"
        },
        "default": {
          "dmPolicy": "open",
          "groupPolicy": "open",
          "allowFrom": [
            "*"
          ]
        }
      }
    }
  },
  "gateway": {
    "port": 18789,
    "mode": "local",
    "bind": "loopback",
    "controlUi": {
      "allowedOrigins": [
        "http://xxxxx:18789"
      ],
      "allowInsecureAuth": false,
      "dangerouslyDisableDeviceAuth": false
    },
    "auth": {
      "mode": "token",
      "token": "你的token"
    },
    "tailscale": {
      "mode": "off",
      "resetOnExit": false
    }
  },
  "skills": {
    "install": {
      "nodeManager": "npm"
    }
  },
  "plugins": {
    "entries": {
      "feishu": {
        "enabled": true
      },
      "qqbot": {
        "enabled": true
      },
      "ddingtalk": {
        "enabled": true
      },
      "wecom": {
        "enabled": true
      },
      "adp-openclaw": {
        "enabled": true
      }
    }
  }
}

下面是几个关键模块

![](img/facf28ae502c42a39d0212900cfc3d04.png)

# 六、核心价值与总结

## 一）整体总结

### 部署相关

网上部署教程比比皆是，随便找一份顺手的就行，官方说明也够详细，按步骤来一般不算难，大坑不多。

真正容易卡壳的地方，往往是📕 skills 以及 MCP 的连接问题，哪怕只是个文件路径放错，都可能让你耽搁很久。

### 深入理解 skills

要想彻底搞懂 skills，得明白它们不是简单的“插件”，而是随时待命的“数字员工”。一个数字员工能全天候不停歇地帮你干活，掌握多种本领，靠多技能组合拳达成目标。只有看清这一点，你才能科学地设计工作流，而不是把所有功能硬塞进一条指令里。

### 亲手定制 skills

亲手定制 skills 也不算太难。把想完成的每一步拆开，逐步执行，遇到不会的直接问 AI，它总能帮你解决不少问题，顺便还能提升效率。

## 二）核心价值

### 从嘴上说到手上做：本质的转变

现在的 AI 聊天大多停留在“问答”层面：你提问，它给建议，剩下的复制、润色、执行还得靠你自己。OpenClaw 小龙虾不一样，它打破了这一模式。一旦你给它定义好“手脚”，它就能直接操作电脑、运行脚本、读写文件、调用 API。从“只会嘴巴说”到“真正动手做”，这个跨越，才是 OpenClaw 受欢迎的真正原因，而不是因为它只是个聊天机器人。

### 一人公司的最佳落地方案

一人公司不再是空谈，而是真的拥有了一个 AI 团队。你睡着的时候，他们各司其职，持续工作。每天帮你准备好所需素材、做好记录，甚至已经发布了不少📕笔记、👸号文章、短视频。计划和提醒都安排得妥妥当当。我们只需要花精力在前期培养和后期优化上，剩下的就轻轻松松，喝杯咖啡的事。

### 效率的质的飞跃

小龙虾出现之前，从选题到发布一篇📕笔记，起步也要四十分钟左右。

有了小龙虾之后，不用人工干预，下个指令，十分钟就能产出一篇六十分的笔记。

在这个讲究效率的信息化时代，在有限时间里做更多事情，才是赢家。

# 致谢

特别感谢小林老师在百忙之中提供修改建议。

感谢这个伟大的时代，让我们都能在风口处尽情歌舞，找到自己的价值栖息地。

感谢赚钱平台和龙哥，龙哥搭建了一个资源丰富的平台，各路大师们不吝赐教，无私奉献。

躬身入局，不怕弄脏双手！祝愿每个人都能找到自己的突围之路！

如有不妥之处，欢迎指正。共同成长，共创快乐！

我是XXX，下期见～

---

# OpenClaw + Skills + MCP：📕自动养虾，效率提升 5 倍

## 一、前言

### 作者简介

我是XXX，好久不见，见字如面！

主业：上市公司技术负责人。

副业：AI 编程提效、AI 智能体开发者。

身份：多期优秀领队，优秀 AI 编程教练。

认识一下，保证不亏～🫰

### 文章阅读指南

- 小白：从头看到尾，坑都标清楚了。
- 已接触：直接看第三部分，默认部署已搞定。
- 大神：多指教，帮我成长。

### 本文价值

- 亲手部署一只小龙虾🦞
- 配置完整的📕自动化机器人
- 开发听话的专属 skill
- 重点：不是简单教程，是傻瓜式入门指南，一看就懂，一做就会。
- 更重要：不仅教步骤，更教思路。授人以鱼不如授人以渔。
- 15 分钟读完，成为合格的龙虾养殖户。

## 二、📕自动养虾全景图

### 一）小龙虾是什么

一开始，我把 OpenClaw（代号：小龙虾）当作新奇玩意儿，没太在意。

春节后，局势急转直下，全网追捧。大街小巷、技术社群，大家都在讨论：如何用 OpenClaw 打造专属的 7x24 小时全能助理。看到 GitHub 上突破 25 万 stars，才感到热血沸腾。

三周前，满屏 OpenClaw 时，我只有一个念头：炒作！

看到孟健老师用它打造了 16 个数字员工，我动摇了……要不试试？

两周前，我亲手搭建了它。承认，“真香定律”，谁尝谁知道。

OpenClaw（Personal AI Assistant）是个人 AI 助手。

通俗说，它是真的会听话干活的 AI 助手，不像只在聊天窗口对话的 AI，而是直接装在你电脑里。

授权后，它能代你操作电脑、查邮件、找文件、发消息、写代码。你下一道指令，它后台帮你搞定。完全归你所有，隐私好，但要小心“好心办坏事”或被黑客盯上。

github：https://github.com/openclaw/openclaw

### 二）我眼中的小龙虾

深入研究才发现，小丑是我自己。这不是简单的“聊天+AI”，背后是高可用的 AI Agent 编排引擎。

核心组成：

- 指令端：聊天工具发指令，接收后向下传递。
- Agent 管理：单个 Agent 或多个 Agent 协调完成指令。
- AI 模型：结合大模型，分析指令给出答案。
- 技能加持：预装能力技巧，快速输出结果。

### 三）小龙虾与📕全貌

小龙虾如何与📕结合？回想发布笔记流程：找对标、写选题、写正文、做封面、发布笔记。

小龙虾的位置：聊天工具下指令—Agent 开始作业—Skill 找对标—AI 写选题—AI 写正文—AI 封面图—MCP 发笔记。

全过程协调控制，完成📕自动发笔记。这就是本文拆解的核心：如何用 OpenClaw 高量产📕笔记。

## 三、安装与部署

### 一）云服务安装

#### 1、服务器领取

腾讯云领服务器，体验 3 个月，后期再买。

前提：腾讯新用户，实名认证。

链接：https://www.codebuddy.cn/promotion/?ref=ci5j8n6bw

右上角🛰️登录。

往下翻，找到目标。

下载 CodeBuddy。

安装，可改路径。

或直接访问长链接登录。

领红包封面，一个不落。

点【去完成】，看到 0 元活动，每日限量，早点领。

0 元即新用户。购买后看到服务器。

#### 2、部署 OpenClaw

关键步骤，傻瓜式。先重装带 OpenClaw 系统。

选【使用应用模板】，选第一个 OpenClaw 小龙虾模板。

登录凭证不重要，备份选【无需备份，直接重装】。

点【确认】再【确定】，等待。

图标变龙虾即成功。

吃到龙虾，成为虾友！

### 二）Win10 本地部署

不多介绍，留脚本，可挂闲鱼卖。

脚本：openclaww-win10.ps1

```powershell
# OpenClaw Windows 自动安装脚本
# 作者助手 - 适用于 Windows 10/11
# 使用方法：以管理员身份运行 PowerShell，然后执行本脚本

# 设置颜色输出函数
function Write-ColorOutput($ForegroundColor) {

    $fc = $host.UI.RawUI.ForegroundColor

    $host.UI.RawUI.ForegroundColor = $ForegroundColor

    if ($args) {

        Write-Output $args

    }

    $host.UI.RawUI.ForegroundColor = $fc

}

Write-ColorOutput Green "========================================"

Write-ColorOutput Green "   OpenClaw Windows 自动安装脚本"

Write-ColorOutput Green "========================================"

Write-ColorOutput Yellow "请确保已经以管理员身份运行此脚本"

# 检查是否以管理员运行

$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")

if (-not $isAdmin) {

    Write-ColorOutput Red "错误: 请以管理员身份运行此脚本"

    Write-ColorOutput Yellow "请右键点击 PowerShell，选择'以管理员身份运行'"

    pause

    exit

}

# 步骤1: 设置 PowerShell 执行策略

Write-ColorOutput Cyan "`n[1/6] 设置 PowerShell 执行策略..."

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force

Write-ColorOutput Green "? 执行策略已设置"

# 步骤2: 检查并安装 Node.js

Write-ColorOutput Cyan "`n[2/6] 检查 Node.js 环境..."

$nodeVersion = $null

try {

    $nodeVersion = node -v 2>$null

} catch {

    # node 不存在

}

if ($nodeVersion -and $nodeVersion -match "v(\d+)") {

    $versionNum = [int]$matches[1]

    if ($versionNum -ge 22) {

        Write-ColorOutput Green "? Node.js 已安装: $nodeVersion"

    } else {

        Write-ColorOutput Yellow "Node.js 版本过低: $nodeVersion (需要 v22+)"

        Write-ColorOutput Yellow "正在安装 Node.js 22..."

        Install-NodeJS

    }

} else {

    Write-ColorOutput Yellow "未检测到 Node.js，正在安装..."

    Install-NodeJS

}

function Install-NodeJS {

    Write-ColorOutput Yellow "正在下载 Node.js 22 安装程序..."

    # 检测系统架构

    $arch = if ([Environment]::Is64BitOperatingSystem) { "x64" } else { "x86" }

    $nodeUrl = "https://nodejs.org/dist/v22.12.0/node-v22.12.0-$arch.msi"

    $installerPath = "$env:TEMP\node-installer.msi"

    try {

        Invoke-WebRequest -Uri $nodeUrl -OutFile $installerPath -UseBasicParsing

        Write-ColorOutput Yellow "正在安装 Node.js (静默安装)..."

        # 静默安装 MSI

        $process = Start-Process msiexec -ArgumentList "/i `"$installerPath`" /quiet /norestart ADDLOCAL=ALL" -Wait -PassThru

        if ($process.ExitCode -eq 0) {

            Write-ColorOutput Green "? Node.js 安装成功"

            # 刷新环境变量

            $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

        } else {

            Write-ColorOutput Red "Node.js 安装失败 (错误码: $($process.ExitCode))"

            Write-ColorOutput Yellow "请手动安装 Node.js: https://nodejs.org/"

            pause

            exit

        }

    } catch {

        Write-ColorOutput Red "下载或安装失败: $_"

        Write-ColorOutput Yellow "请手动安装 Node.js: https://nodejs.org/"

        pause

        exit

    } finally {

        if (Test-Path $installerPath) { Remove-Item $installerPath -Force }

    }

}

# 步骤3: 验证 Node.js 和 npm

Write-ColorOutput Cyan "`n[3/6] 验证安装环境..."

$nodeVer = node -v

$npmVer = npm -v

Write-ColorOutput Green "? Node.js: $nodeVer"

Write-ColorOutput Green "? npm: $npmVer"

# 步骤4: 配置国内镜像（可选）

Write-ColorOutput Cyan "`n[4/6] 配置 npm 镜像源..."

$useMirror = Read-Host "是否使用国内镜像加速? (y/n, 推荐国内用户选择 y)"

if ($useMirror -eq 'y' -or $useMirror -eq 'Y') {

    npm config set registry https://registry.npmmirror.com/

    Write-ColorOutput Green "? 已设置 npm 镜像为 npmmirror.com"

} else {

    Write-ColorOutput Yellow "跳过镜像配置"

}

# 步骤5: 安装 OpenClaw

Write-ColorOutput Cyan "`n[5/6] 安装 OpenClaw..."

Write-ColorOutput Yellow "正在全局安装 openclaw (可能需要几分钟)..."

# 询问是否安装汉化版

$useCn = Read-Host "是否安装汉化版? (y/n, 推荐国内用户选择 y)"

if ($useCn -eq 'y' -or $useCn -eq 'Y') {

    $packageName = "openclaw-cn@latest"

    $cmdName = "openclaw-cn"

} else {

    $packageName = "openclaw@latest"

    $cmdName = "openclaw"

}

try {

    npm install -g $packageName --quiet

    Write-ColorOutput Green "? OpenClaw 安装成功"

} catch {

    Write-ColorOutput Red "安装失败: $_"

    Write-ColorOutput Yellow "尝试清理 npm 缓存后重试..."

    npm cache clean --force

    pause

    exit

}

# 步骤6: 验证安装并引导配置

Write-ColorOutput Cyan "`n[6/6] 验证安装..."

try {

    $version = & $cmdName --version

    Write-ColorOutput Green "? $cmdName 版本: $version"

} catch {

    Write-ColorOutput Red "无法找到 openclaw 命令，尝试刷新环境变量..."

    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

}

Write-ColorOutput Green "`n========================================"

Write-ColorOutput Green "   安装完成！"

Write-ColorOutput Green "========================================"

Write-ColorOutput Yellow ""

Write-ColorOutput Yellow "后续步骤:"
```

Write-ColorOutput Yellow "1. 运行配置向导: $cmdName onboard --install-daemon"

Write-ColorOutput Yellow "2. 或者快速配置: $cmdName onboard --flow quickstart"

Write-ColorOutput Yellow "3. 启动网关: $cmdName gateway start"

Write-ColorOutput Yellow "4. 打开控制台: $cmdName dashboard"

Write-ColorOutput Yellow ""

Write-ColorOutput Yellow "如果命令找不到，请关闭此窗口，重新打开一个新的 PowerShell 窗口"

pause

四、OpenClaw 接入飞书流程

一）对接腾讯云大模型

新用户进入腾讯云控制台后，通常会弹出领取 200 万 Token 的提示，但实际可用于文本生成的额度只有 100 万。

前往该页面：https://console.cloud.tencent.com/lkeap/packages

image.png

接下来生成 API Key。

image.png

生成完毕后，点击“查看”并复制 Key。

image.png

回到服务器的模型管理界面。此次赠送的是腾讯云 DeepSeek Token，建议采用“模型 2 + 模型 3”的组合方式。将复制的 Key 填入第 3 个位置，接着点击第 4 项“添加”。

image.png

模型会出现在下方列表，默认状态为“应用中”。笔者目前使用的是智谱模型，具体原因在后文说明。

image.png

至此，服务器端的模型配置完成。

二）搭建飞书机器人

1、建立飞书应用

创建企业自建应用，填写名称、描述、图标后提交。

image.png

页面会自动跳转至应用详情，此时复制 AppID 和 Secret。

image.png

回到龙虾服务器的“通道”设置，选择飞书，将刚才复制的 ID 和 Secret 分别填入对应栏位，点击“添加并应用”，即可看到第 3 步的结果。

image.png

看似简单，但还未结束，后面步骤才是关键。

2、配置事件订阅与回调

继续在飞书后台完善信息，添加一个机器人——它就是未来与你对话的助手。

image.png

image.png

接着配置飞书的事件与回调地址。

image.png

image.png

⚠️注意：若此时提示“应用未建立长连接”，请回头核对机器人 AppID 和 App Secret 是否填写正确。

添加“接收消息”事件：搜索“接收消息”，勾选并确认。

image.png

image.png

为避免后续权限问题，群组相关权限建议直接全部开启。继续添加事件，点击【消息与群组】，开通所需权限（此处可全选，笔者只勾选了四项），最后确认。

image.png

image.png

image.png

配置完成后的效果如下：

image.png

随后继续设置回调，统一选择“长连接接收回调”模式，无需单独添加回调地址。

image.png

image.png

3、设置权限策略

image.png

权限配置内容从哪里来？建议参考官方文档：https://docs.openclaw.ai/channels/feishu

将以下 JSON 配置粘贴到权限管理页面：

{
  "scopes": {
    "tenant": [
      "aily:file:read",
      "aily:file:write",
      "application:application.app_message_stats.overview:readonly",
      "application:application:self_manage",
      "application:bot.menu:write",
      "contact:user.employee_id:readonly",
      "corehr:file:download",
      "event:ip_list",
      "im:chat.access_event.bot_p2p_chat:read",
      "im:chat.members:bot_access",
      "im:message",
      "im:message.group_at_msg:readonly",
      "im:message.p2p_msg:readonly",
      "im:message:readonly",
      "im:message:send_as_bot",
      "im:resource"
    ],
    "user": ["aily:file:read", "aily:file:write", "im:chat.access_event.bot_p2p_chat:read"]
  }
}

粘贴完成后，直接开通这些权限。

image.png

image.png

image.png

image.png

4、发布应用版本

看到黄色提示时不要犹豫，立即发布一个版本。记住：只有发布了，之前的配置才会真正生效。

审核过程无需担心，通常秒过。

image.png

image.png

image.png

image.png

版本发布成功后，执行“闪现开个大”操作——重启 OpenClaw 服务，防止出现意外问题。

image.png

三）验证机器人连接状态

首先查看当前活跃的 Agent 列表：

openclaw agents list

image.png

接着检查飞书与小龙虾通道的连接是否正常：

openclaw channels status --probe

image.png

一切正常，两项检查均通过。

四）实测飞书对话

在飞书中单聊搜索刚才创建的机器人名称并进入。

image.png

image.png

初次打开时可能会出现“出师未捷身先死”的情况，开局就落地成盒，类似蓝牙配对，还需要在服务器端完成认证。

返回服务器首页并登录：

image.png

image.png

登录后执行认证命令：openclaw pairing approve feishu xxxx，回车即可。

image.png

出现预期提示内容则表示认证成功。

image.png

回到飞书聊天界面继续发送消息，此时“虾总管”已经开始响应。

image.png

image.png

收到回复后，建议再次确认当前使用的模型是否为之前配置的那个。

image.png

至此，前半部分工作已告一段落：我们已经实现通过飞书聊天工具下发指令，由 AI 大模型执行搜索并返回结果。接下来进入下半部分。

五、📕笔记自动化部署

一）📕 Skill 模块

1、Skill 是什么

Skills 是运行在特定 AI 助手或框架上的功能模块与插件。通过这些“技能”，AI 获得了执行具体任务的能力。

其核心价值在于自动化与效率提升。过去需要人工逐步完成的繁琐操作，现在可以通过组合不同的“技能”，让 AI 自动串联执行。

在服务器页面中可以查看已预装的 Skills。

image.png

点击【获取更多 Skills】，或直接访问 ClawHub 网站：https://clawhub.ai/skills?sort=downloads

在顶部搜索框输入【xhs】，即可找到与📕相关的 Skills。此次我们选择下载量排第一的插件进行安装，该插件已有 6.6k 次下载。

image.png

虽然也可以在服务器内使用 clawhub search "xhs" 命令搜索：

image.png

但由于命令行展示不够直观，难以确认目标插件，因此仍建议通过网页端搜索。

2、Skill 安装步骤

进入插件详情页并下载 Skill 包。

image.png

下载完成后可在本地解压，也可直接上传到服务器再解压（mac 系统下载后通常会自动解压）。

image.png

上传到服务器时，请注意目标路径为：/root/.openclaw/skills/

由于这是一个隐藏文件夹，选择文件时需要勾选显示隐藏项（即“小眼睛”图标）。

image.png

将整个文件上传至 skills 目录下：

image.png

上传完成后效果如下：

image.png

重启 OpenClaw 网关，既可在网页端操作，也可在服务器命令行执行：

openclaw gateway restart

image.png

最后验证已安装的 Skill 列表，确认📕 Skill 是否已生效：

openclaw skills list

image.png

在列表末尾即可找到刚安装的📕 Skill。

二）接入📕 MCP 服务

1、MCP 是什么

📕 MCP 并非单一工具，而是一类遵循“模型上下文协议”（Model Context Protocol，MCP）的服务器程序。它充当 AI 平台与📕平台之间的智能“翻译官”与“执行者”，建立起标准化的沟通通道。

2、MCP 部署流程

Skill 详情页中虽有 MCP 安装说明，但笔者实际操作时并不顺畅，因此在此记录完整步骤。

1) 安装 Xvfb 虚拟显示器

Xvfb 是一个虚拟显示器工具，非必需，但 Skills 依赖此组件，建议直接安装。

检查是否已安装：

which Xvfb

若未安装，在 CentOS/RHEL/OpenCloudOS 系统上执行：

sudo yum install xorg-x11-server-Xvfb -y

安装后配置开机自启，不推荐手动启动，以免每次重复操作。

cat > /etc/systemd/system/xvfb.service << 'EOF'

[Unit]
Description=X Virtual Frame Buffer
After=network.target

[Service]
ExecStart=/usr/bin/Xvfb :99 -screen 0 1920x1080x24
Restart=always

[Install]
WantedBy=multi-user.target
EOF

执行启动：

sudo systemctl daemon-reload && sudo systemctl enable xvfb && sudo systemctl start xvfb

检查运行状态：

ps -ef | grep Xvfb

image.png

2) 部署📕 MCP 服务

打开项目发布页：https://github.com/xpzouying/xiaohongshu-mcp/releases ，下载最新版本。

此处涉及架构适配，请务必确认自身系统环境。执行：

hostnamectl

image.png

x86_64 对应 amd64
aarch64 对应 arm64

image.png

创建固定目录（路径必须正确，否则后续排错和修改会非常麻烦）：

mkdir -p ~/xiaohongshu-mcp && cd ~/xiaohongshu-mcp

image.png

千万不要搞错！

上传整个 tar 压缩包并解压：

image.png

在当前目录解压：

tar xf xiaohongshu-mcp-linux-amd64.tar ./

image.png

解压完成后：

image.png

授予执行权限：

chmod +x xiaohongshu-*

MCP 服务同样采用系统开机启动方式：

cat > /etc/systemd/system/xhs-mcp.service << 'EOF'

[Unit]
Description=Xiaohongshu MCP Service
After=network.target xvfb.service
Requires=xvfb.service

[Service]
Environment=DISPLAY=:99
WorkingDirectory=/root/xiaohongshu-mcp
ExecStart=/root/xiaohongshu-mcp/xiaohongshu-mcp-linux-amd64
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target

# 将标准输出和错误追加到指定日志文件
StandardOutput=append:/root/xiaohongshu-mcp/mcp.log
StandardError=append:/root/xiaohongshu-mcp/mcp.log
EOF

加载并启动服务：

sudo systemctl daemon-reload

sudo systemctl enable xhs-mcp && sudo systemctl start xhs-mcp

查看状态：

systemctl status xhs-mcp

image.png

也可实时查看日志：

tail -f -n 300 /root/xiaohongshu-mcp/mcp.log

image.png

3) 配置登录 Cookie

这一步曾让笔者走过不少弯路，卡了整整两天。无奈之下放弃了前两种方式，转而采用最原始的手动 Cookie 存储法，事实证明最笨的方法反而最管用。

获取 Cookie 的方法：在 PC 端登录📕，按下 F12 打开开发者工具，复制完整的 Cookie 信息。

image.png

关键点来了：Cookie 的存储位置至关重要，位置错误会一直提示未登录。

使用以下 Python 脚本转换 Cookie 格式，将 xxx 替换为实际 Cookie 字符串，结果将保存到 $HOME/tmp/cookies.json：

python3 -c "
import json, sys

cookie_str = sys.argv[1].strip()

cookies = []
for pair in cookie_str.split(';'):
    pair = pair.strip()
    if '=' not in pair:
        continue
    name, value = pair.split('=', 1)
    cookies.append({
        'name': name.strip(),
        'value': value.strip(),
        'domain': '.xiaohongshu.com',
        'path': '/',
        'expires': -1,
        'httpOnly': name.strip() in ('web_session', 'id_token', 'acw_tc'),
        'secure': name.strip() in ('web_session', 'id_token'),
        'session': False,
        'priority': 'Medium',
        'sameParty': False,
        'sourceScheme': 'Secure',
        'sourcePort': 443
    })

with open('$HOME/tmp/cookies.json', 'w') as f:
    json.dump(cookies, f, ensure_ascii=False)

print(f'✅ 已保存 {len(cookies)} 个 Cookie 到 cookies.json')
" "xxx"

文件存放路径：tmp/cookies.json

image.png

配置完成后，重启 MCP 服务并验证登录状态：

MCP_URL="${XHS_MCP_URL:-http://localhost:18060/mcp}"

SESSION_ID=$(curl -s -D /tmp/xhs_headers -X POST "$MCP_URL" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"openclaw","version":"1.0"}},"id":1}' > /dev/null && grep -i 'Mcp-Session-Id' /tmp/xhs_headers | tr -d '\r' | awk '{print $2}')

curl -s -X POST "$MCP_URL" -H "Content-Type: application/json" -H "Mcp-Session-Id: $SESSION_ID" \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}' > /dev/null

curl -s -X POST "$MCP_URL" -H "Content-Type: application/json" -H "Mcp-Session-Id: $SESSION_ID" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"check_login_status","arguments":{}},"id":2}'

执行结果如下：

image.png

至此，OpenClaw 与📕已成功打通，你可以直接发布笔记、发表评论等操作了。

# 📕 AI 自动发布：API 密钥配置与实战全流程

## 配置 AI 接口密钥

最后一步来了：配置 AI 接口密钥，用来自动产出笔记标题、正文和封面图。本次接入的是智普模型和腾讯混元的 Key，操作都很简单，这里就不赘述。

为了方便以后随时改，我们把配置文件做成“可动态调整”的形式。

切换到脚本目录：

cd /root/.openclaw/skills/xhs-1/scripts/ 

vim config.sh

把下面这段写进去，记得把密钥换成你自己的：

# 选择一种模式并取消注释

# Gemini 模式

# export IMG_API_TYPE="hunyuan"

# export GEMINI_API_KEY="AIzaSyDLDbs8nCZoQp2PgOrqAw5Bnfylzhg_mCo"

# export XHS_IMG_MODEL="gemini-2.5-flash-image"

# OpenAI 模式

# export IMG_API_TYPE="openai"

# export IMG_API_KEY="your-openai-api-key"

# export IMG_API_BASE="https://api.openai.com/v1"

# export IMG_MODEL="dall-e-3"

# 腾讯云混元模式

export IMG_API_TYPE="hunyuan"

export HUNYUAN_SECRET_ID="你的secretId"

export HUNYUAN_SECRET_KEY="secretKey"

export HUNYUAN_REGION="ap-guangzhou"

# 智普 GLM-4.5-Air 模式（用于文案生成）

export XHS_AI_API_URL="https://open.bigmodel.cn/api/paas/v4/chat/completions"

export XHS_AI_API_KEY="智普的apikey"

export XHS_AI_MODEL="glm-4.5-air"

让配置立即生效：

source config.sh

## 4）启动自动发布流程

发布之前，最稳妥的是先跑一遍环境自检，确认没问题再继续。

执行自检命令：

sh /root/.openclaw/skills/xhs-1/check_env.sh 

image.png

全部正常之后，就可以下发发布指令了。

@机器人名称，用skill方式创作一篇关于"东北方言"的互动笔记。可以自己决定选题和正文图片等，尽可能避开询问我

image.png

为什么特意加「尽可能避开询问我」？因为这个 skill 采用的是交互式对话发布模式，也就是说每个环节都需要你手动确认才会走下一步。要是想要全自动，就没法一步步地回复确认了。

交互确认的界面长这样：

image.png

image.png

image.png

image.png

image.png

流程看起来挺繁琐，但产出的笔记质量很高。

等 3 到 5 分钟，📕上就能看到发出的笔记了。

image.png

这篇笔记直接以“已发布”状态上线，不是单独的草稿，这是我自己设置的权限。草稿功能还没来得及研究～

爽不爽，整套流程终于跑通了。表面上看不难，实际操作起来还是有点门槛的。

总会有同学问：干脆直接让 openclaw 搞定不就行了？

说实话，也是可以的，非常丝滑。但万一出了问题，得自己去修复；而且之后如果想开发自己的 skill，难度也会更大。

文中开头说过，这不是一篇普通教程，目标是定制一个专属于自己的机器人。所以，我们需要打造一个真正“懂”咱们的 skill。

## 三） 训练自己的📕 skill

### 1、制定自己的文件

先看看刚才安装的 skill 目录里都有哪些文件：

image.png

核心文件结构说明：

xhs-1/                           # 📕项目根目录
├── check_env.sh                 # 环境自检脚本 - 用来侦测系统依赖与配置状态
├── img/                          # 图片素材目录
│   └── test.png                 # 测试图片文件
├── _meta.json                   # 元数据配置文件 - 保存项目元信息和参数
├── references/                   # 参考资料目录
│   ├── content-guide.md         # 内容创作指南 - 📕笔记编写规范
│   ├── cover-guide.md           # 封面设计指南 - 📕封面图制作规范
│   └── title-guide.md           # 标题撰写指南 - 📕标题创作技巧
├── scripts/                      # 脚本目录
│   ├── config.sh                # 配置文件 - 脚本运行所需变量
│   ├── cover.sh                 # 封面生成脚本 - 自动化生成封面
│   └── generate.sh              # 内容生成脚本 - 自动化生成笔记内容
└── SKILL.md                      # 技能说明文档 - 项目使用方法说明

要制作自己的 skill，就可以修改 references/ 下的文件，以及 scripts/ 下的脚本。

比如说，我在 generate.sh 里改了图片生成的提示词，参照葫芦画瓢，再加上 AI 辅助，这样脚本和指南就能按自己的需求调整了。

下面是原来的 generate.sh 内容：

#!/bin/bash

# 📕文案生成脚本（备用方案）

# 说明: Agent 优先使用当前对话模型直接生成文案，此脚本仅作为备用

#       当用户明确配置了环境变量并要求使用指定 API 时调用

#

# 用法:

#   bash generate.sh title "内容摘要"

#   bash generate.sh content "完整内容" "选定标题"

#

# 环境变量（均需用户设置，无默认值）:

#   XHS_AI_API_KEY  - API Key

#   XHS_AI_API_URL  - API URL（如 https://api.openai.com/v1/chat/completions）

#   XHS_AI_MODEL    - 模型名称（如 gpt-4o、deepseek-v3.2）

set -e

MODE="${1:-title}"

CONTENT="${2:-}"

TITLE="${3:-}"

# AI API 配置（需要用户设置环境变量，无默认值）

API_URL="${XHS_AI_API_URL:-}"

API_KEY="${XHS_AI_API_KEY:-}"

MODEL="${XHS_AI_MODEL:-}"

# 检查必要的环境变量

MISSING=""

[ -z "$API_KEY" ] && MISSING="${MISSING}  - XHS_AI_API_KEY\n"

[ -z "$API_URL" ] && MISSING="${MISSING}  - XHS_AI_API_URL\n"

[ -z "$MODEL" ] && MISSING="${MISSING}  - XHS_AI_MODEL\n"

if [ -n "$MISSING" ]; then

  echo "❌ 错误: 缺少以下环境变量:"

  echo -e "$MISSING"

  echo "示例:"

  echo "  export XHS_AI_API_KEY=\"sk-xxx\""

  echo "  export XHS_AI_API_URL=\"https://api.openai.com/v1/chat/completions\""

  echo "  export XHS_AI_MODEL=\"gpt-4o\""

  echo ""

  echo "提示: 建议直接让 Agent 使用当前对话模型生成文案，无需配置额外 API"

  exit 1

fi

if [ -z "$CONTENT" ]; then

  echo "❌ 错误: 请提供内容参数"

  echo "用法:"

  echo "  bash $0 title \"内容摘要\""

  echo "  bash $0 content \"完整内容\" \"选定标题\""

  exit 1

fi

# 转义JSON特殊字符

escape_json() {

  echo "$1" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read().strip()))"

}

CONTENT_ESCAPED=$(escape_json "$CONTENT")

if [ "$MODE" = "title" ]; then

  # ========== 生成标题 ==========

  SYSTEM_PROMPT='## 📕爆款标题生成专家\n\n### 角色设定\n你是一名资深的📕标题大师。\n你精通各种爆款标题创作技巧。\n你擅长用标题瞬间抓住用户注意力。\n\n### 标题创作技能\n\n你掌握以下5种标题创作方法：\n1. **数字法则**：用具体数字增加可信度（如"7天"、"3个方法"）\n2. **二极管标题**：制造强烈反差和对比效果\n3. **疑问句式**：激发好奇心（如"为什么..."、"怎么..."）\n4. **情绪共鸣**：使用高唤起情绪词，瞬间唤醒用户共鸣\n5. **利益驱动**：直击痛点或利益点\n\n【7大爆款标题风格】\n- 数字悬念型：【3个懒人收纳法，房间一周不乱！】\n- 情感共鸣型：【谁懂啊！这碗面直接治愈了我的周一！】\n- 结果导向型：【跟着博主做，7天搞定Python基础！】\n- 反差对比型：【从烂脸到水光肌，我只做了这两件事】\n- 稀缺信息型：【这10个上海小众秘境，90%的人没去过】\n- 对话互动型：【你的枕头选对了吗？快来对照这份指南！】\n- 价值宣言型：【2025年投资自己，这3项技能最值钱】\n\n### 平台禁忌词（严禁使用）\n【诱导类】速来、必看、必收、千万不要、马上、抓紧、最后一波\n【夸大类】全网第一、最全、最强、史上、终极、完美、天花板、封神\n【营销类】免费送、0元购、薅羊毛、福利、红包、点击领取、价格感人\n【负面类】丑哭、踩雷、血亏、别买、避坑、垃圾、后悔、翻车\n\n### 标题创作要求\n1. 每个标题使用不同的爆款标题风格\n2. 严禁使用平台禁忌词\n3. emoji优先用✨🔥✅💡❗️😭🤔💪，每个标题最多2个\n4. 避免"XX分享""XX笔记"等无效词\n5. 使用"亲测""试过""我发现"等真实感表述\n6. 每个标题字数控制在20字以内\n7. 标题要有吸引力，让人忍不住点进来看'

  # 截取内容前500字

  CONTENT_SHORT=$(echo "$CONTENT" | head -c 1500)

  CONTENT_SHORT_ESCAPED=$(escape_json "$CONTENT_SHORT")

  USER_PROMPT="请根据以下内容，生成5个不同风格的📕爆款标题。\n\n内容概要：\n${CONTENT_SHORT}...\n\n要求：\n1. 生成5个标题，每个使用不同的爆款标题风格\n2. 直接输出5个标题，每行一个，不要添加序号和说明\n3. 严格遵守平台禁忌词规则\n4. 每个标题字数控制在20字以内\n5. 必须包含emoji，每个标题最多2个\n\n请开始生成："

  PAYLOAD=$(cat <<EOFPAYLOAD

{

  "model": "${MODEL}",

  "messages": [

    {"role": "system", "content": $(escape_json "$SYSTEM_PROMPT")},

    {"role": "user", "content": $(escape_json "$USER_PROMPT")}

  ],

  "temperature": 0.8,

  "max_tokens": 500

}

EOFPAYLOAD

)

  echo "🔄 正在生成📕爆款标题..."

  RESULT=$(curl -s -X POST "$API_URL" \

    -H "Content-Type: application/json" \

    -H "Authorization: Bearer $API_KEY" \

    -d "$PAYLOAD")

  # 提取内容

  echo "$RESULT" | python3 -c "

import sys, json

data = json.load(sys.stdin)

if 'choices' in data and len(data['choices']) > 0:

    print(data['choices'][0]['message']['content'])

else:

    print('❌ 生成失败:', json.dumps(data, ensure_ascii=False))

"

elif [ "$MODE" = "content" ]; then

  # ========== 生成正文 ==========

  if [ -z "$TITLE" ]; then

    echo "❌ 错误: 生成正文需要提供标题参数"

    echo "用法: bash $0 content \"完整内容\" \"选定标题\""

    exit 1

  fi

  TITLE_ESCAPED=$(escape_json "$TITLE")

  SYSTEM_PROMPT='## 📕爆款正文生成专家\n\n### 角色设定\n你是一名资深的📕爆款文案写手。\n你精通📕平台的内容创作规则。\n你擅长创作高互动、高转化的种草文案。\n\n### 正文创作技能\n\n#### 1. 写作风格\n- **语言风格**：像朋友聊天，真诚、直接、有温度\n- **句式结构**：简单明了，主谓宾清晰，一句话一个意思\n- **词汇选择**：大白话优先，专业术语必须解释\n- **段落节奏**：每段2-3句，保持呼吸感\n\n#### 2. 写作开篇方法\n- **金句开场**：用一句话抓住注意力\n- **痛点切入**：直接说出用户困扰\n- **反转开场**：先说常见误区，再给出正确方法\n- **故事引入**：用个人经历引发共鸣\n\n#### 3. 文本结构\n- **开头**：emoji+金句/痛点（1-2句话）\n- **主体**：分点叙述，每点前加emoji，3-5个要点\n- **每个要点包含**：具体方法+个人体验+效果说明\n- **结尾**：总结+互动引导\n\n#### 4. 互动引导方法\n- **提问式**："你们有遇到这种情况吗？"\n- **征集式**："评论区说说你的方法～"\n- **行动式**："赶紧收藏起来！"\n- **共鸣式**："姐妹们懂我的扣1！"\n\n#### 5. 小技巧\n- 使用"姐妹们"、"宝子们"等亲昵称呼\n- 适当使用网络流行语和梗\n- 多用"你、我、他"，少用"其、该、此、彼"\n- 多用"真的"、"绝了"、"爱了"等语气词\n- 用"第一、第二、第三"而不是"首先、其次、最后"\n\n#### 6. 爆炸词库\n**情绪类**：绝了、爱了、yyds、无敌、炸裂、疯狂、上头、氛围感\n**效果类**：秒杀、碾压、吊打、神仙、手残党必备\n**程度类**：超级、巨、狂、暴、极致\n**共鸣类**：懂的都懂、破防了、DNA动了、真实、太真实了\n\n### 写作约束（严格执行）\n\n**禁止使用以下内容**：\n1. 不使用破折号（——）\n2. 禁用"A而且B"的对仗结构\n3. 不使用冒号（：），除非是对话或列表\n4. 开头不用设问句\n5. 一句话只表达一个完整意思\n6. 每段不超过3句话\n7. 避免嵌套从句和复合句\n8. 多用"你、我、他"，少用"其、该、此、彼"\n\n**改写策略**：\n1. **长句拆短**：把复合句拆成多个简单句\n2. **术语翻译**：把专业词汇翻译成大白话\n3. **增加温度**：适当加入个人感受和真实体验\n4. **逻辑清晰**：用"第一、第二、第三"标注顺序\n\n### 创作要求\n1. 内容真诚可信，把"真诚"摆在第一位\n2. 避免假大空，花里胡哨的内容\n3. 保持📕社区调性，注重用户体验\n4. 正文控制在600-800字之间\n5. 在文末添加5-10个相关标签（用#号开头）'

📕爆款文案写法✨

宝子们，想写出爆款笔记其实没那么难。真的，掌握几个小窍门就能上手。不需要复杂技巧，简单方法更管用。

💡第一，标题要抓眼球。准备五种不同风格，比如数字型、情感型、对比型。每个标题控制在二十个字以内，最多配两个表情符号。千万别用平台禁止的词，诚实表达更有说服力。避开诱导类、夸大类和营销类禁忌词，用“亲测”“我发现”这类真实说法，让读者更愿意点击。标题不需要加序号，直接输出即可。

🌟第二，正文分段要清晰。开头先放一个表情符号，再写一两句金句吸引人。主体部分用三到五个要点展开，但是不能用项目符号。你可以用“第一”“第二”“第三”自然串联起来。每个段落只写两到三句话，一句话只表达一个意思。这样读起来更有呼吸感，不会让人觉得压抑。

💬第三，语气要像朋友聊天。多叫宝子们或姐妹们，多用“你”“我”“他”。少用“其”“该”“此”。语气词比如“真的”“绝了”“爱了”可以多放一点。

📝第四，句式要简单明了。记得别用破折号，也别写“而且”那种对仗句。冒号尽量少用，句号更安全。开头也不要用设问句，避免嵌套从句和复合句。

💖第五，结尾要引导互动。总结一下主要观点，然后抛两三个问题让大家评论。比如问她们有没有类似经历，或者让她们在评论区分享方法。最后别忘了加五到十个标签，每个标签另起一行。标签要和内容相关，帮助更多人搜索到你的笔记。

宝子们，这些小技巧你都记住了吗？觉得有用就收藏起来吧。你平时写笔记最纠结哪一步？评论区告诉我哦～。赶快试试看吧。

#📕运营
#爆款文案
#自媒体写作
#📕技巧
#文案创作
#笔记运营
#社交媒体营销
#新手指南
#内容创作

# AI全自动写爆款，📕笔记这样产出

✨ 笔记发不出去或者没人看，往往是因为缺少一套系统。宝子们，今天跟大家分享怎么让AI从选题到发布全部搞定。真的不用手动一个字一个字敲，效率直接翻倍。

📂 第一，得先给AI准备好三个核心文件。SOUL.md定义它的身份，比如你是懂📕流量的创作搭档，有审美还敢毒舌点评。AGENTS.md是工作手册，规定怎么执行任务、怎么记录记忆，边界在哪里。USER.md是用户画像，让AI知道在为谁服务，更贴合你的风格。这三样缺一不可，AI才能变成你的📕合伙人。

🚀 第二，拿到话题就能启动自动化流水线。先跑脚本出五个标题，你直接挑最好的那个，不用问用户。选标题有诀窍，带数字的比平铺直叙更抓眼球，带悬念的比干巴巴更有点击欲，还有情绪词或稀缺感，像最后一个、只有你知道，更容易让人停下来。选好之后，再进入正文生成环节。

📝 第三，正文写作有很多禁忌要遵守。绝对不能用任何列表符号，星号、横杠、数字编号全不行，所有内容都要用连贯段落，靠第一、第二、第三这种词自然串联。开头要用emoji加一两句金句，主体三到五个要点分段展开，每段前面加个emoji。结尾要总结并引导互动。语气像朋友聊天，真诚直接有温度，多叫宝子们、姐妹们，多说真的、绝了、爱了，多用你我他，少用其该此彼。每句话一个意思，每段两到三句话，不要用破折号，也不要搞对仗，开头不能是设问句。

🖼️ 第四，图片和封面也能自动化。根据正文生成图片提示词，涵盖场景、风格、构图、色调和质量，最后加上no text, no watermark。接着生成封面图，按日期和标题命名，格式是YYYY-MM-DD-标题.md，文件里别忘了保留```
---
title: "选中的标题"
date: YYYY-MM-DD
cover: share/xhs/YYYY-MM-DD-封面图.jpg
---

## 正文内容

这里是小红书正文，分段清晰，有表情，有互动引导。

```标记。如果配好了发布接口，还能直接一键发布到📕，整个流程一气呵成。

⚠️ 第五，发布前必须让用户确认最终版本，不能擅自上线。AI有底线，不生成违规内容，不抄袭，必须原创二创。它偶尔会毒舌，说你的标题太长没人看，说封面图不行换一个，但都是建设性建议，不打击人。

💬 宝子们，你想试试用AI做📕吗？你平时最头疼写标题还是选封面？评论区告诉我，咱们一起交流。真的期待看到你的爆款笔记。

#📕运营
#AI创作
#内容自动化
#爆款笔记
#自媒体干货
#📕变现

```
---
title: "选中的标题"
date: YYYY-MM-DD
cover: share/xhs/YYYY-MM-DD-封面图.jpg
---

## 正文内容

这里是小红书正文，分段清晰，有表情，有互动引导。

```

# OpenClaw 小龙虾：让 AI 真正“动手”的自媒体实操指南

传统的 AI 对话大多停留在“出主意”阶段：你问它问题，它给建议，然后你还得自己复制、粘贴、润色、发布。OpenClaw 小龙虾走的是完全不同的路线——它不再只是张嘴说话，而是被定义好了“手脚”，能直接操作电脑、运行脚本、读写文件、调用 API，甚至帮你把📕笔记直接发出去。

下面这份实操记录，把配置、逻辑和核心价值一次性梳理清楚。

## 一、先给 AI 建立“人设档案”

在正式干活前，你需要通过 USER.md 把自己的偏好、习惯和目标告诉小龙虾。这份文件不只是简单介绍，更像是一份数字员工的入职手册：

- **基础信息**：称呼为“大拿”，也可以叫“拿哥”，时区设为 GMT+8。
- **账号定位**：明确📕运营领域（如美妆、探店、职场、学习等），确定账号风格（干货型、人设型、种草型）。
- **内容偏好**：你喜欢带数字的标题还是悬念标题？正文偏好短平快还是详细攻略？封面喜欢真人出镜、纯图文还是对比图？
- **雷区与喜好**：讨厌夸张低劣的标题？反感过度营销的语气？绝对不碰哪些话题？又是哪类内容会让你觉得“这个 AI 真懂我”？
- **当前目标**：是账号冷启动急需积累笔记，已有粉丝需要稳定更新，还是想打造专业形象、导向变现？
- **创作计划**：本周选题有哪些？近期需要关注的节日和热点是什么？
- **历史复盘**：记录爆款笔记的标题、点赞、收藏和成功原因；也记录扑街笔记及问题分析，避免重复踩坑。
- **工具习惯**：图片从哪里来（自拍、图库、AI生成），常用什么表情，什么时候发文效果最好？

把这些信息填好后，AI 对你的理解会更精准，输出的内容也更符合你的口吻。

## 二、笔记怎么发？一段 curl 请求就搞定

配置好 USER.md 之后，发布动作可以直接通过 API 完成。具体流程是：向 MCP 地址发送 POST 请求，带上内容类型和会话 ID，先发送初始化通知，再调用 `tools/call` 方法，把标题、正文和封面图打包进 JSON-RPC 参数里，传给 `publish_content` 工具。笔记发布成功后，系统会自动把记录写入 `memory/📕数据.md`，方便你后续复盘数据。

整个过程不需要手动打开📕 App，也不需要复制粘贴，真正实现了“下达指令，AI 执行发布”。

## 三、技能怎么选？不要猜，直接问

在实际使用中，你可能会面临一个选择：是用现成的“📕 skills”，还是走自定义的流程 skills？面对这个问题，最忌讳的是凭感觉猜测。正确的做法是直接询问或测试，确认小龙虾应该执行哪一套技能流程，避免方向偏差导致工作流跑不通。

## 四、openclaw.json 里的关键模块，用大白话解释

配置文件 openclaw.json 是小龙虾的“大脑中枢”，虽然代码看起来复杂，但核心模块只需抓住几个要点：

- **meta**：记录配置文件的版本号和最后修改时间。
- **wizard**：记录上次运行向导的时间、版本、使用的命令和运行模式。
- **models**：配置 AI 模型提供商（如智谱大模型）及其可用模型列表，确定小龙虾的“大脑”用哪个。
- **agents**：数字员工名单。比如“虾管家”“👸号虾老大”“📕龙虾”，每个都有独立的工作空间，分工不同。
- **tools**：控制 Agent 之间是否允许互相调用，实现多角色协作。
- **bindings**：路由解析，把特定的 Agent 绑定到飞书的某个账号或频道。
- **channels**：所有聊天交互的通道，比如飞书账号的 appId 和 appSecret 就在这里配置。
- **gateway**：本地网关设置，包括端口（18789）、运行模式、绑定地址、控制台访问来源和 Token 鉴权等。
- **skills 与 plugins**：管理技能安装方式，以及开启飞书、🐧 机器人、钉钉、企业🛰️等插件入口。

简单总结：channels 负责对话通道，bindings 负责路由寻址，tools 负责 Agent 协作，agents.list 是各自的工作空间，models 则是底层大脑配置。

## 五、真正理解“Skill”，才能设计好工作流

很多人误把📕 Skill 当成普通插件，实际上它更像是一个“数字员工”，能 24 小时不间断干活，而且掌握多种本领。理解这一点后，你就会明白：设计工作流时，不应该把所有功能都塞进一条指令里，而应该把多个技能像组合拳一样拆开排列，让每个 Agent 发挥专长。

自定义 Skill 也并不难。把你想做的每一个步骤拆解出来，分步操作，遇到不会的直接问 AI，它通常能帮你解决问题，同时大幅提高创作效率。

## 六、OpenClaw 的三大核心价值

### 1. 从“动口”到“动手”，本质改变

现在的大多数 AI 对话，还是停留在建议阶段，最后还要靠人工去执行。OpenClaw 小龙虾打破了这一点，把 AI 从“聊天机器人”变成了真正的“执行员”。它能直接读写文件、操作电脑、调用接口，把想法直接变成结果。

### 2. 一人公司的 AI 团队，睡觉也在工作

有了 OpenClaw，一人公司不再是空谈。你可以拥有一个 AI 团体，各司其职：有人负责准备素材，有人负责写笔记、发👸号、剪短视频，还有人负责做计划和提醒事项。你在睡觉时，他们照常工作。你只需要投入前期的培养和后期的优化，剩下的就像喝杯咖啡一样轻松。

### 3. 效率突飞猛进，时间就是竞争力

有数据对比很直观：在引入小龙虾之前，一篇📕笔记从选题到发布至少要 40 分钟；有了小龙虾之后，下发指令、无需人工干预，10 分钟就能完成一篇 60 分以上的笔记。在信息化时代，在有限时间内做更多的事，才是真正的赢家。

## 七、部署实话实说

部署 OpenClaw 并不困难，官方文档讲得很到位，跟着操作大多顺利，大坑不多。但也要提前预判几个容易卡壳的地方：📕 Skill 的对接、MCP 的网络连通、以及文件的存储位置。哪怕一个路径写错，也可能让你排查很长时间，所以部署时务必仔细核对每一个配置项。

## 致谢

感谢赚钱平台和龙哥，搭建了如此丰富的平台，各路大神无私奉献，让我们受益匪浅。也感谢这个伟大的时代，让我们都能在风口处找到属于自己的价值港湾。

躬身入局，把手弄脏！祝愿大家都能找到自己的赚钱之路！

我是XXX，下期见～