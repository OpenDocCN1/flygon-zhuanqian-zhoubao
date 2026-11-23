# OpenClaw+skills+MCP，如何成为一名小红书养虾户，提升5倍效率

> 来源：[https://my.feishu.cn/docx/KRHfdbwlHo5eecx4GSKcZysInKb](https://my.feishu.cn/docx/KRHfdbwlHo5eecx4GSKcZysInKb)

# 一、前言

哈喽， 圈友们，我是小青年。许久未见， 见字如面！

> 关于我

> 小青年

> 主业上市公司技术 leader。

> 副业 AI 编程提效，AI 智能体开发者。

> 破局多期优秀领队， 优秀 AI 编程教练。

>

> 认识一下，不亏哟～🫰

## 一）本文怎么读

如果你是小白， 建议从头看到尾，其中踩过的坑，我都记录的清清楚楚。

如果你是刚接触，直接从第三部分看就行啦，相信你，部署已经搞定啦！

如果你是大神，请指导一下，让我成长的更快一些吧～

## 二）会学到什么

会动手部署一个自己的小龙虾🦞

会配置一个完整的小红书机器人

会开发一个专属的听话的 skill

重要的是，不是简单的教程，是娃娃级教程，一看就懂，一做就会。

更重要的是，不仅教你教程，更是想把思路写给你。授人以鱼不如授人以渔。

相信我， 用 15 分读完， 成为一名龙虾养殖户。

# 二、小红书龙虾全景图

## 一）龙虾泛滥-到底是个什么个玩意

起初，我以为 OpenClaw（代号：小龙虾）只是又一款新鲜玩意儿，并未太过留意。

直到春节过后，风向骤变，全网追捧。一夜之间，大街小巷、技术社群，所有人讨论的焦点都变成了同一个话题：如何用 OpenClaw 打造一个属于自己的 7x24 小时全能助理。看着它在 GitHub 上飙升突破 250k stars，才感到血液的膨胀。

![](img/cee87012858d1fe3417b3747c2b757ab.png)

说实话，三周前，看着满屏的 OpenClaw，我只有一个念头：炒作！绝对是炒作！

真正让我改变想法的，是看到孟健老师已经用它打造了 16 个数字员工，我动摇了……要不，试试看？

说干就干，两周前，我亲手把它搭了起来。好吧，我承认，这“真香定律”，谁尝谁知道。

![](img/7a0d42100a37a27e256245baa3e8cc5c.png)

**OpenClaw — Person**al AI Assistant 被定义为个人人工智能助手

字面意思，OpenClaw 可以把它想象成一个能真正能够听你的“动手干活儿”的 AI 助理 。和那些只停留在对话框里的 AI 不同，它直接住在你的电脑里 。

获得你的授权后，它就能像你一样操作电脑、帮你读邮件、找文件，甚至替你发信息、写代码 。你只用跟它说句话，它就能在后台帮你把事情办了 。因为它完全属于你，所以隐私性更好，但也因此需要小心别让它“好心办坏事”或成为黑客的目标 。

github 地址：https://github.com/openclaw/openclaw

## 二）我眼中的小龙虾

仔细研究才发现小丑是自己。这东西根本不是简单的“聊天+AI”，它背后是一个高可用的 AI Agent 编排引擎。

简单来说，龙虾的核心组成部分如下：

**指令端：****通过聊天通讯工具进**行发送指令，接收后，向下传递。

Agent 管理：利用单 Agnet 完成指令或者多 Agent 之间相互协调完成指令。

**AI 模型：**根据指令结合 AI 大模型，对用户输入的指令进行分析给出答案。

**技能加持：**预装了特定的能力和技巧，利用这一功能可快速实现结果的输出。

## 三）小龙虾与小红书全貌

话说回来，小龙虾如何与小红书结合起来？那么回想一下，当我们发送笔记的时候是一个什么样的流程。

找对标-写选题-写正文-封面图-发布笔记，加上小龙虾呢，他的位置在哪。

我们可以看一下他的全貌图

聊天工具下发指令-agent 开始作业-skill 找对标-ai 写选题-ai 写正文-ai 封面图-mcp 发笔记。

![](img/657c4f8c646770b6fb6a5c4e17b063e2.png)

全过程通过龙虾的整体协调，全面控制管理，完成小红书自动发笔记，这就是今天要给大家拆解的小红书如何利用 OpenClaw 高量产的发送笔记。

# 三、安装与部署

## 一）云服务安装

###  1、服务器领取

目前可以采用腾讯云领取服务器的方式，体验 3 个月，感受一下，后期在进行购买服务器即可。

接下来我们就去免费领取部署龙虾的环境。

前提有两个条件：

1。腾讯新用户

2.账户信息实名认证

打开活动链接：https://www.codebuddy.cn/promotion/?ref=ci5j8n6bw

右上角登陆后微信登陆

![](img/b736f1d1bf081464deabb6cc7f4c4655.png)

往下翻，找到我们此次的目标

![](img/1dc9e2e743dadb809df0b0355f043e4a.png)

最终也就是下载这个腾讯的变成工具 CodeBuddy

![](img/408808bc952905cfec5c31cd54cb4b2c.png)

然后无脑安装，顶多换一个安装路径奥，安装后

![](img/044543e126bc2d22ee78e58dc27b5864.png)

然后找到活动链接

![](img/fcedd05ac1abb5bbb2eda21bce58567e.png)

会让扫码登陆

![](img/59959af11c9bbf3f6934a256f86d1b50.png)

或者直接打开这个链接登录一样的

https://cloud.tencent.com/login?theme=auth&s_url=https%3A%2F%2Fcloud.tencent.com%2Fopen%2Fauthorize%3Fscope%3Dlogin%26app_id%3D100043485966%26redirect_url%3Dhttps%3A%2F%2Fwww.codebuddy.ai%2Fv2%2Fmarket-baas-server%2Fbaas%2Ftencentcloud%2Fcallback%26state%3DdYRmXJMbS6zsoKW4FGyYrOWmZ8AeK-EP%26lang%3Den

微信扫码后，授权

![](img/8f1d9b9f9ff70a4d75fda2f25c6b2ac9.png)

先把红包封面领了，一个不放过

![](img/453b57d2ef750e6db42ca2fd8164ac6e.png)

![](img/aeb9079a29993b314b1e760149a19935.png)

再点击【去完成】，就会看到 0 元的活动，现在是每日限量，需要早点领取，我这块领取过了

![](img/47926dea7bea852d11e0381a6602f122.png)

实际上是 0 元，如果不是 0 元就不是新用户了。购买后，我们就可以看到我们的服务器了。

![](img/f57630712c38d056e75d735d5f74b291.png)

### 2、部署 OpenClaw

来到了关键的一步，部署 OpenClaw，傻瓜式操作。先重装带有 Openclaw 的系统

![](img/180ecd86212b3f669cb5dc79eff3ffc3.png)

选择【使用应用模板】，模板选择第一个。OpenClaw 小龙虾模板

![](img/00710a3d66a414df7b945cb17785d790.png)

登陆凭证【重装后设置】，这个不重要，备份选择【无需备份，直接重装】，新建的服务器也没有啥东西，备份不重要，然后点击【确认】后【确定】。稍微等待即可

![](img/e3e7503cba79baa130594f671e52a7a7.png)

等服务器的图标变成龙虾图案就可以啦

![](img/a910544ef3117f9898a26d5a777a3489.png)

![](img/3f38708df82e62dff0f60ece8d96745c.png)

如此啊，我们就顺利的吃到了龙虾了，恭喜成为一名纯正的虾友！撒花～

##  二）Win10 本地部署

这块就不多介绍了，给大家留下一个脚本， 这个脚本可以直接挂在闲鱼上卖。

```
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

Write-ColorOutput Green &quot;========================================&quot;
Write-ColorOutput Green &quot;   OpenClaw Windows 自动安装脚本&quot;
Write-ColorOutput Green &quot;========================================&quot;
Write-ColorOutput Yellow &quot;请确保已经以管理员身份运行此脚本&quot;

# 检查是否以管理员运行
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] &quot;Administrator&quot;)
if (-not $isAdmin) {
    Write-ColorOutput Red &quot;错误: 请以管理员身份运行此脚本&quot;
    Write-ColorOutput Yellow &quot;请右键点击 PowerShell，选择&#x27;以管理员身份运行&#x27;&quot;
    pause
    exit
}

# 步骤1: 设置 PowerShell 执行策略
Write-ColorOutput Cyan &quot;`n[1/6] 设置 PowerShell 执行策略...&quot;
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
Write-ColorOutput Green &quot;? 执行策略已设置&quot;

# 步骤2: 检查并安装 Node.js
Write-ColorOutput Cyan &quot;`n[2/6] 检查 Node.js 环境...&quot;

$nodeVersion = $null
try {
    $nodeVersion = node -v 2&gt;$null
} catch {
    # node 不存在
}

if ($nodeVersion -and $nodeVersion -match &quot;v(\d+)&quot;) {
    $versionNum = [int]$matches[1]
    if ($versionNum -ge 22) {
        Write-ColorOutput Green &quot;? Node.js 已安装: $nodeVersion&quot;
    } else {
        Write-ColorOutput Yellow &quot;Node.js 版本过低: $nodeVersion (需要 v22+)&quot;
        Write-ColorOutput Yellow &quot;正在安装 Node.js 22...&quot;
        Install-NodeJS
    }
} else {
    Write-ColorOutput Yellow &quot;未检测到 Node.js，正在安装...&quot;
    Install-NodeJS
}

function Install-NodeJS {
    Write-ColorOutput Yellow &quot;正在下载 Node.js 22 安装程序...&quot;
    
    # 检测系统架构
    $arch = if ([Environment]::Is64BitOperatingSystem) { &quot;x64&quot; } else { &quot;x86&quot; }
    $nodeUrl = &quot;https://nodejs.org/dist/v22.12.0/node-v22.12.0-$arch.msi&quot;
    $installerPath = &quot;$env:TEMP\node-installer.msi&quot;
    
    try {
        Invoke-WebRequest -Uri $nodeUrl -OutFile $installerPath -UseBasicParsing
        Write-ColorOutput Yellow &quot;正在安装 Node.js (静默安装)...&quot;
        
        # 静默安装 MSI
        $process = Start-Process msiexec -ArgumentList &quot;/i `&quot;$installerPath`&quot; /quiet /norestart ADDLOCAL=ALL&quot; -Wait -PassThru
        
        if ($process.ExitCode -eq 0) {
            Write-ColorOutput Green &quot;? Node.js 安装成功&quot;
            # 刷新环境变量
            $env:Path = [System.Environment]::GetEnvironmentVariable(&quot;Path&quot;,&quot;Machine&quot;) + &quot;;&quot; + [System.Environment]::GetEnvironmentVariable(&quot;Path&quot;,&quot;User&quot;)
        } else {
            Write-ColorOutput Red &quot;Node.js 安装失败 (错误码: $($process.ExitCode))&quot;
            Write-ColorOutput Yellow &quot;请手动安装 Node.js: https://nodejs.org/&quot;
            pause
            exit
        }
    } catch {
        Write-ColorOutput Red &quot;下载或安装失败: $_&quot;
        Write-ColorOutput Yellow &quot;请手动安装 Node.js: https://nodejs.org/&quot;
        pause
        exit
    } finally {
        if (Test-Path $installerPath) { Remove-Item $installerPath -Force }
    }
}

# 步骤3: 验证 Node.js 和 npm
Write-ColorOutput Cyan &quot;`n[3/6] 验证安装环境...&quot;
$nodeVer = node -v
$npmVer = npm -v
Write-ColorOutput Green &quot;? Node.js: $nodeVer&quot;
Write-ColorOutput Green &quot;? npm: $npmVer&quot;

# 步骤4: 配置国内镜像（可选）
Write-ColorOutput Cyan &quot;`n[4/6] 配置 npm 镜像源...&quot;
$useMirror = Read-Host &quot;是否使用国内镜像加速? (y/n, 推荐国内用户选择 y)&quot;
if ($useMirror -eq &#x27;y&#x27; -or $useMirror -eq &#x27;Y&#x27;) {
    npm config set registry https://registry.npmmirror.com/
    Write-ColorOutput Green &quot;? 已设置 npm 镜像为 npmmirror.com&quot;
} else {
    Write-ColorOutput Yellow &quot;跳过镜像配置&quot;
}

# 步骤5: 安装 OpenClaw
Write-ColorOutput Cyan &quot;`n[5/6] 安装 OpenClaw...&quot;
Write-ColorOutput Yellow &quot;正在全局安装 openclaw (可能需要几分钟)...&quot;

# 询问是否安装汉化版
$useCn = Read-Host &quot;是否安装汉化版? (y/n, 推荐国内用户选择 y)&quot;
if ($useCn -eq &#x27;y&#x27; -or $useCn -eq &#x27;Y&#x27;) {
    $packageName = &quot;openclaw-cn@latest&quot;
    $cmdName = &quot;openclaw-cn&quot;
} else {
    $packageName = &quot;openclaw@latest&quot;
    $cmdName = &quot;openclaw&quot;
}

try {
    npm install -g $packageName --quiet
    Write-ColorOutput Green &quot;? OpenClaw 安装成功&quot;
} catch {
    Write-ColorOutput Red &quot;安装失败: $_&quot;
    Write-ColorOutput Yellow &quot;尝试清理 npm 缓存后重试...&quot;
    npm cache clean --force
    pause
    exit
}

# 步骤6: 验证安装并引导配置
Write-ColorOutput Cyan &quot;`n[6/6] 验证安装...&quot;
try {
    $version = &amp; $cmdName --version
    Write-ColorOutput Green &quot;? $cmdName 版本: $version&quot;
} catch {
    Write-ColorOutput Red &quot;无法找到 openclaw 命令，尝试刷新环境变量...&quot;
    $env:Path = [System.Environment]::GetEnvironmentVariable(&quot;Path&quot;,&quot;Machine&quot;) + &quot;;&quot; + [System.Environment]::GetEnvironmentVariable(&quot;Path&quot;,&quot;User&quot;)
}

Write-ColorOutput Green &quot;`n========================================&quot;
Write-ColorOutput Green &quot;   安装完成！&quot;
Write-ColorOutput Green &quot;========================================&quot;
Write-ColorOutput Yellow &quot;&quot;
Write-ColorOutput Yellow &quot;后续步骤:&quot;
Write-ColorOutput Yellow &quot;1. 运行配置向导: $cmdName onboard --install-daemon&quot;
Write-ColorOutput Yellow &quot;2. 或者快速配置: $cmdName onboard --flow quickstart&quot;
Write-ColorOutput Yellow &quot;3. 启动网关: $cmdName gateway start&quot;
Write-ColorOutput Yellow &quot;4. 打开控制台: $cmdName dashboard&quot;
Write-ColorOutput Yellow &quot;&quot;
Write-ColorOutput Yellow &quot;如果命令找不到，请关闭此窗口，重新打开一个新的 PowerShell 窗口&quot;

pause
```

# 四、对接飞书

## 一）先接入大模型

如果你依旧是腾讯云的新用户，正常是有弹窗，可以直接领取 200w 的 token，但实际上文字的 token 只有 100w。

地址：https://console.cloud.tencent.com/lkeap/packages

![](img/0bee7aab101516ae6878c059a872007e.png)

我们先来创建一个 api key

![](img/4912fbd6c7daa17f9a24313e7f17b22e.png)

创建后，点击查看，来复制 key

![](img/aa71af64953f2f2cd651e142912f8dd7.png)

复制好后，回到我们的服务器 models，因为赠送给我们的是腾讯云的 deepseek tokens，所以，我们选择模型是 2 和 3 的搭配，将复制好的 key 粘贴进 3 的位置，点击 4 添加

![](img/b40fc924544e9d412a695a92f5b3200b.png)

会在底下显示我们的模型，正常是应用中，现在我用的是智普的，为啥呢，接着往下看。

![](img/37eff2e165fa818400fa7f94cb932edf.png)

这样，我们就把龙虾的模型配置好了。

## 二）配置飞书机器人

### 1、创建应用

登录飞速开发者后台：https://open.feishu.cn/app?lang=zh-CN

创建企业应用，填写应用名称，应用描述，应用图标，最后创建。

![](img/8af2073d51a6d3379e0f38b8461148e3.png)

会直接跳转到应用里，复制 AppId 和 Secret

![](img/3b1a936ae64e739d2671023e8a6b6bee.png)

回到龙虾服务器的通道，选择飞书，分别填入刚才的 id 和 secret， 选择添加并应用，就会出现 3 的结果。

![](img/0e98158f80c1aaa5b2c30f858ff6647a.png)

到这，是不是很简单，以为就完事了？nonono，生活才刚刚开始。

### 2、配置事件与回调

继续配置飞书信息，添加个机器人，这就是未来与我们对话的那位。

![](img/a8f99e313c40397ce783cb320a225218.png)

![](img/b06d8da68b66f3cd6379cf9024202723.png)

接下来配置飞书的事件与回调

![](img/972446621ef81084aa0ad6db754c82e3.png)

![](img/562d8b53d77041d8e03a67e9fa9f0ee4.png)

⚠️注意：如果这一步报错提示“应用未建立长连接”，请检查前面步骤中的机器人 App ID 和 App Secret 是否已正确配置。

添加接收消息事件，搜索“接收消息”，选中接收消息，最后确认添加。

![](img/e0a7ba4ef258dc1ce2139e74192a1726.png)

![](img/f230e9dac1a9d936f9a095c698bc45d6.png)

群组的权限我们直接也开开，避免后期重新弄，继续添加事件，点击【消息与群组】，开通对应的权限，这块我们可以直接全部勾选，我只选了四个，最后确认添加。

![](img/3fb4a4c34ff9fea19a24bf5aed1bb824.png)

![](img/898f54f058ed76f3635cbcc065e6bb5d.png)

![](img/21fbbdf7c2666e32493bc1795dc4f01d.png)

最后的结果是这样的

![](img/9bdc438920d7f177321fa5b21fd79a0f.png)

继续配置回调

![](img/c8cff791cf3a66134aada351b64ffb6c.png)

![](img/2445cd988bdae009bd9efdd0d04fd1c1.png)

都是选择长连接接收回调，我们不用配置添加回调。

### 3、配置权限管理

![](img/f2f89d558885ac31d13e07cc4905d2ca.png)

直接输入内容，这个内容哪来的？ 问的好，多看官方说明文档：https://docs.openclaw.ai/channels/feishu

```
{
  &quot;scopes&quot;: {
    &quot;tenant&quot;: [
      &quot;aily:file:read&quot;,
      &quot;aily:file:write&quot;,
      &quot;application:application.app_message_stats.overview:readonly&quot;,
      &quot;application:application:self_manage&quot;,
      &quot;application:bot.menu:write&quot;,
      &quot;contact:user.employee_id:readonly&quot;,
      &quot;corehr:file:download&quot;,
      &quot;event:ip_list&quot;,
      &quot;im:chat.access_event.bot_p2p_chat:read&quot;,
      &quot;im:chat.members:bot_access&quot;,
      &quot;im:message&quot;,
      &quot;im:message.group_at_msg:readonly&quot;,
      &quot;im:message.p2p_msg:readonly&quot;,
      &quot;im:message:readonly&quot;,
      &quot;im:message:send_as_bot&quot;,
      &quot;im:resource&quot;
    ],
    &quot;user&quot;: [&quot;aily:file:read&quot;, &quot;aily:file:write&quot;, &quot;im:chat.access_event.bot_p2p_chat:read&quot;]
  }
}
```

粘贴进去，直接开通权限

![](img/82fa8d9f6d95eda89ebaff7f11eb6d2a.png)

![](img/46bbb635279e322a260f0c41506e2bc6.png)

![](img/6984eed1070951f1913c4b45c84bb934.png)

![](img/1ceb2a602179c757905d5aa1bc0672d5.png)

### 4、发布版本

看着黄色的提醒，难受的很，赶紧发布一个版本，记着，发布版本，配置这些才能生效奥～

![](img/dc40a6662ee2bab74efa58aba7ce5628.png)

![](img/e7ed3844d22adcd641a3c0153e492273.png)

![](img/02698766107eb0c20b6c46729827b811.png)

审核莫怕，秒通过。

![](img/eea805ab6f12959182771b2e04187167.png)

这就发布成功了。

闪现开个大，别问我为什么，重启 OpenClaw，防止一切发生。

![](img/1c9251b031416d5de40af14bd000be86.png)

## 三）检查机器人状态

先看看我们都有哪些 agents 在活跃着

```
openclaw agents list
```

![](img/512e7be1f422578865c51494fc0e54d6.png)

再看看飞书与小龙虾的通道是不是连接正常

```
openclaw channels status --probe
```

![](img/2c8764c346ba66d4e54c369501ea716e.png)

完美，都正常。

## 四）进行聊天

单聊，搜索刚才的机器人名称

![](img/ee3ace6f84838ab232d9c8acb6625212.png)

点进去，先看看

![](img/3500315bac4b821caa3b3bd83e3f09fa.png)

出师未捷身先死，开局就落地成盒，一个大暴击。这是啥意思呢，就和蓝牙配对一样，还要在服务器认证一下。

回到服务器首页，登录

![](img/1478da753bfbf769db2a2bd073eb5f36.png)

![](img/5b7b116d449529b68beee9aec5304f9f.png)

直接登录，输入刚才的认证命令 openclaw pairing approve feishu xxxx， 然后回车

![](img/ef9585191cbe102736cc74acb4f4ca5e.png)

看见这个内容就 ok 了

![](img/0bf7a5942b2433322960c1b920f5fb12.png)

再回到飞书聊天界面，继续，哇塞，虾总管开始敲键盘了

![](img/029a892a3c01039ef35d77698549e9b4.png)

嘿，回复了

![](img/de5bbb46b1337687304e0c4bc9c1d23f.png)

继续确定下用的模型是不是我们配置的

![](img/140eb89873853f2bde6204f8db4a7ec6.png)

也就是到这， 上部分我们完成了通过聊天工具下发指令， 利用 AI 大模型搜索，给出结果。接下来搞定下部分。

# 五、龙虾自动发布笔记

## 一）小红书 skills

### 1、小红书 skills 是什么

运行在特定 AI 助手或框架上的功能模块或插件。通过这些“技能”，AI 获得了执行具体任务的能力。

核心是自动化和提效。以往需要人工手动完成的一系列繁琐操作，现在可以通过组合不同的“技能”，让 AI 自动串联执行。

在我们的服务器页面，可以看到预装的 skills

![](img/f9589522a0bd13df68e30c8f99dd4533.png)

我们点击【获取更多 skills】，也可以直接打开 ClawHub 的网址：https://clawhub.ai/skills?sort=downloads

顶部搜索【xhs】，就可以看到关于小红书的 skills，这次我们选择第一个安装，毕竟排名第一，有 6.6k 的下载量

![](img/f277378f0dbe4e9afaaa871f35a695b1.png)

也可以在服务器内使用 clawhub 命令搜索

```
clawhub search &quot;xhs&quot;
```

![](img/26a3cfce2378aad8c6b68f472a4b2025.png)

因为不是可视化，看起来不是很舒服， 也不确定哪个是我们的目标，所以还是建议用网页端搜索。

### 2、如何安装

点击详情， 进入详情介绍页面，先下载 skill 包

![](img/4a9aec0d6cef782beda3cdbea690130d.png)

下载后，本地解压，也可以直接上传，在服务器上解压，本地解压比较方便些（mac 下载后是直接解压了）

![](img/00936d35a313b28a74d919790b9aefdc.png)

上传到服务器内，注意路径是：/root/。openclaw/skills/

![](img/7fea239d6276803880eef6ad57a69ea3.png)

由于这是一个隐藏文件，所以我们在选择文件的时候需要把小眼睛打开。

![](img/7d6029031783fc7afd27b93318e6a4a9.png)

然后把整个文件上传到 skills 下，

![](img/f1f35aad9be9efbf3a74ad710e8bfec3.png)

结果是这样的

![](img/359068eb5fce77f66033ad01e300694c.png)

重启 openclaw 网关， 可以直接在网页端操作，也可以在服务器命令行操作

```
openclaw gateway restart
```

![](img/67bc35f2d5565276d21bbadf4b4efd00.png)

验证查看我们都安装了哪些 skills， 检查我们新安装的小红书 skills 是否生效

```
openclaw skills list
```

![](img/fa3beea8c80d79c003154e77bd1a04cd.png)

在最后我们找到了刚才安装的小红书 skill

## 二）  小红书 MCP

### 1、小红书 MCP 的定义

小红书 MCP 不是一个单一的工具，而是一类遵循“模型上下文协议”（Model Context Protocol，简称 MCP）的服务器程序。它的核心作用是作为智能“翻译官”和“执行者”，在 AI 平台和小红书平台之间建立一个标准化的沟通渠道。

### 2、如何安装

其实 skill 详情页面中有 mcp 安装过程，但是我用起来不是很顺手，就也把这部分的内容记下来了。

#### 1)   Xvfb

Xvfb 工具是一个虚拟显示器 ，其实可以不用的，但是 skills 依赖这个工具，无脑安装就行了。

先查看关于 xvfb

```
# 检查是否安装了 xvfb
which Xvfb

# 如果没有安装，安装它
# CentOS/RHEL/OpenCloudOS:
sudo yum install xorg-x11-server-Xvfb -y
```

安装后，配置系统开机启动，不建议手动启动，要不然每次都要操作一下。

```
cat &gt; /etc/systemd/system/xvfb.service &lt;&lt; &#x27;EOF&#x27;
[Unit]
Description=X Virtual Frame Buffer
After=network.target

[Service]
ExecStart=/usr/bin/Xvfb :99 -screen 0 1920x1080x24
Restart=always

[Install]
WantedBy=multi-user.target
EOF
```

在执行启动

```
sudo systemctl daemon-reload &amp;&amp; sudo systemctl enable xvfb &amp;&amp; sudo systemctl start xvfb
```

检查状态

```
ps -ef | grep Xvfb
```

![](img/d3bd726f9f750927050d9fbdb7e3fee9.png)

#### 2） 安装小红书 mcp

打开项目地址：https://github.com/xpzouying/xiaohongshu-mcp/releases ，下载最新版本。

这块涉及到一个适配的问题，需要看好自己的系统环境，执行命令

```
hostnamectl
```

![](img/27d2b2c8d36b73947c305d02d4fc8f28.png)

> x86_64=amd64

> aarch64=arm64

![](img/01a76052cf218eeabe2563cc3293e112.png)

下载后，创建对应的文件目录

注意：这个目录一定要创建对， 不要更改， 要不然后面查问题和 改文件得改一堆。

在服务器刚进来时执行

```
mkdir -p ~/xiaohongshu-mcp &amp;&amp; cd ~/xiaohongshu-mcp
```

![](img/fbd98a0020324b58c7c7327be15f9722.png)

千万别错！！！

上传整个 tar 文件， 并解压

![](img/dd8ff3d754c8d5174a6239182f3453c8.png)

当前目录解压

```
tar xf xiaohongshu-mcp-linux-amd64.tar ./
```

![](img/31c69af19e91ab08c3551417e7e80b4f.png)

解压后

![](img/9ef6c80314c5767276007d2417f9c29a.png)

授权访问

```
chmod +x xiaohongshu-*
```

启动 MCP，也是采用系统开机方式启动

```
cat &gt; /etc/systemd/system/xhs-mcp.service &lt;&lt; &#x27;EOF&#x27;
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

# 新增以下两行，将标准输出和错误追加到指定文件
StandardOutput=append:/root/xiaohongshu-mcp/mcp.log
StandardError=append:/root/xiaohongshu-mcp/mcp.log

EOF
```

加载配置启动

```
#加载配置
sudo systemctl daemon-reload

#执行启动
sudo systemctl enable xhs-mcp &amp;&amp; sudo systemctl start xhs-mcp
```

查看状态

```
systemctl status xhs-mcp
```

![](img/abe34700550474e389c89b6a2056b5cb.png)

也可以查看日志

```
tail -f -n 300 /root/xiaohongshu-mcp/mcp.log 
```

![](img/3288e8a0a54a4f5171852bf1f73f9438.png)

#### 3）配置 cookie

这一步我走了很多弯路，卡了两天。最后无奈的放弃了，选择最笨重的方式登录。 mcp 提供了三种方式，

第一种：快捷扫码（get_login_qrcode）。就是直接手机扫就可以登录，但是我没成功。

第二种：方式二：截图扫码（登录工具 + Xvfb 截屏）。这个我也使用了， 就是把小红书的首页登录二维码截图了，也没成功。

第三种：手动存储 cookie。最后，我就用这种方式解决了登录问题，实际上，最笨的方法解决最难的问题。

**先获取小红书 cookie**

pc 端登录小红书， 按下 F12，获取 cookie 信息，一定要复制全

![](img/482599f2eea545d800f38c2bb156b491.png)

重点来了，这个 cookie 的存储位置及其重要，错了就一直提示未登录，所以。文件位置很重要。

转换脚本，xxx 替换成 cookie 字符串。

```
python3 -c &quot;
import json, sys

cookie_str = sys.argv[1].strip()
cookies = []
for pair in cookie_str.split(&#x27;;&#x27;):
    pair = pair.strip()
    if &#x27;=&#x27; not in pair:
        continue
    name, value = pair.split(&#x27;=&#x27;, 1)
    cookies.append({
        &#x27;name&#x27;: name.strip(),
        &#x27;value&#x27;: value.strip(),
        &#x27;domain&#x27;: &#x27;.xiaohongshu.com&#x27;,
        &#x27;path&#x27;: &#x27;/&#x27;,
        &#x27;expires&#x27;: -1,
        &#x27;httpOnly&#x27;: name.strip() in (&#x27;web_session&#x27;, &#x27;id_token&#x27;, &#x27;acw_tc&#x27;),
        &#x27;secure&#x27;: name.strip() in (&#x27;web_session&#x27;, &#x27;id_token&#x27;),
        &#x27;session&#x27;: False,
        &#x27;priority&#x27;: &#x27;Medium&#x27;,
        &#x27;sameParty&#x27;: False,
        &#x27;sourceScheme&#x27;: &#x27;Secure&#x27;,
        &#x27;sourcePort&#x27;: 443
    })

with open(&#x27;$HOME/tmp/cookies.json&#x27;, &#x27;w&#x27;) as f:
    json.dump(cookies, f, ensure_ascii=False)
print(f&#x27;✅ 已保存 {len(cookies)} 个 Cookie 到 cookies.json&#x27;)
&quot; &quot;xxx&quot;

```

存储位置：tmp/cookies.json

![](img/40bc444c1e1d65bdbd035d5ef99f6ca3.png)

配置后， 重启 mcp，并且验证登录状态：

```
MCP_URL=&quot;${XHS_MCP_URL:-http://localhost:18060/mcp}&quot;
SESSION_ID=$(curl -s -D /tmp/xhs_headers -X POST &quot;$MCP_URL&quot; \
  -H &quot;Content-Type: application/json&quot; \
  -d &#x27;{&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;method&quot;:&quot;initialize&quot;,&quot;params&quot;:{&quot;protocolVersion&quot;:&quot;2024-11-05&quot;,&quot;capabilities&quot;:{},&quot;clientInfo&quot;:{&quot;name&quot;:&quot;openclaw&quot;,&quot;version&quot;:&quot;1.0&quot;}},&quot;id&quot;:1}&#x27; &gt; /dev/null &amp;&amp; grep -i &#x27;Mcp-Session-Id&#x27; /tmp/xhs_headers | tr -d &#x27;\r&#x27; | awk &#x27;{print $2}&#x27;)
curl -s -X POST &quot;$MCP_URL&quot; -H &quot;Content-Type: application/json&quot; -H &quot;Mcp-Session-Id: $SESSION_ID&quot; \
  -d &#x27;{&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;method&quot;:&quot;notifications/initialized&quot;,&quot;params&quot;:{}}&#x27; &gt; /dev/null
curl -s -X POST &quot;$MCP_URL&quot; -H &quot;Content-Type: application/json&quot; -H &quot;Mcp-Session-Id: $SESSION_ID&quot; \
  -d &#x27;{&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;method&quot;:&quot;tools/call&quot;,&quot;params&quot;:{&quot;name&quot;:&quot;check_login_status&quot;,&quot;arguments&quot;:{}},&quot;id&quot;:2}&#x27;
```

结果

![](img/265b30dc6cbb67f18e52f56b5baf48e3.png)

这样 open claw 就和小红书打通了， 也就是你可以直接发笔记， 评论等等功能了。

**配置 api 信息**

别着急，最后一步，配置我们需要生成笔记标题和笔记正文，以及封面图的信息。这里我们采用智普的 ai 模型和腾讯混元的密钥。（这两个很简单，不再过多赘述）

为了方便，我们把 配置文件也做成活的。

```
cd /root/.openclaw/skills/xhs-1/scripts/ 

vim config.sh
```

写入以下内容， 替换自己需要的密钥

```
# 选择一种模式并取消注释

# Gemini 模式
# export IMG_API_TYPE=&quot;hunyuan&quot;
# export GEMINI_API_KEY=&quot;AIzaSyDLDbs8nCZoQp2PgOrqAw5Bnfylzhg_mCo&quot;
# export XHS_IMG_MODEL=&quot;gemini-2.5-flash-image&quot;

# OpenAI 模式
# export IMG_API_TYPE=&quot;openai&quot;
# export IMG_API_KEY=&quot;your-openai-api-key&quot;
# export IMG_API_BASE=&quot;https://api.openai.com/v1&quot;
# export IMG_MODEL=&quot;dall-e-3&quot;

# 腾讯云混元模式
export IMG_API_TYPE=&quot;hunyuan&quot;
export HUNYUAN_SECRET_ID=&quot;你的secretId&quot;
export HUNYUAN_SECRET_KEY=&quot;secretKey&quot;
export HUNYUAN_REGION=&quot;ap-guangzhou&quot;

# 智普 GLM-4.5-Air 模式（用于文案生成）
export XHS_AI_API_URL=&quot;https://open.bigmodel.cn/api/paas/v4/chat/completions&quot;
export XHS_AI_API_KEY=&quot;智普的apikey&quot;
export XHS_AI_MODEL=&quot;glm-4.5-air&quot;
```

配置文件使其生效

```
source config.sh
```

#### 4）开始自动发布流程

发布笔记前文档最稳妥的办法就是检查一下状态，或者直接让 openlaw 自检查。

执行命令

```
sh /root/.openclaw/skills/xhs-1/check_env.sh 
```

![](img/f862d5a67acb262fae3442a788d72e92.png)

状态全部正常，开始我们的发布。

```
@机器人名称，用skill方式创作一篇关于&quot;东北方言&quot;的互动笔记。可以自己决定选题和正文图片等，尽可能避开询问我
```

![](img/79999e928115634340f4b939030bac09.png)

为什么要加上「尽可能避开询问我」呢， 是因为这个 skill，是一个交互式的对话发布，也就是每一步需要你确认才会进行， 那我们需要自动化就不可能一步一步回答确认。

交互式询问

![](img/1e78fa6832dbfbc8c49a9c514adddba0.png)

![](img/e4e3bc4a8a73179e7adcc59bed3f24a0.png)

![](img/7713d070540f6560c90536bacce5dfaa.png)

![](img/9df35f1129447c8554774a552bc44fee.png)

![](img/40b4534a707c5c176393c01b9544812c.png)

看起来就很麻烦，但是笔记的质量会很高。

3-5 分钟后， 在小红书上就可以看见我们的笔记内容了。

![](img/8b4457b70fc70df9e3a9e48279ff8211.png)

这快的笔记直接是发布状态，不是单独的草稿，这是我自己设置的权限。草稿的还没研究呢～

爽不爽，这一套流程终于完成了。 其实看起来很简单，实际上操作起来也是有点难度的。

也有的同学会说，不用这么麻烦，直接让 openclaw 搞定就可以了。

说实话， 是可以的，很丝滑，但是，出了问题你要修复，而且接下来开发自己的 skill 就比较难了。

文章的开头说过，不是一篇教程，是定制一个自己的专属机器人。所以， 我们要定制化开发一个懂我们的 skills。

## 三）  训练自己的小红书 skill

### 1、制定自己的文件

先看一下我们刚才安装的 skill 文件有哪些内容

![](img/e34169afe5930a6d6413e64ece9c003b.png)

核心文件说明

```
xhs-1/                           # 小红书项目主目录
├── check_env.sh                 # 环境检查脚本 - 用于检测系统依赖和配置是否正确
├── img/                          # 图片资源目录
│   └── test.png                 # 测试图片文件
├── _meta.json                   # 元数据配置文件 - 存储项目的元信息、配置参数
├── references/                   # 参考文档目录
│   ├── content-guide.md         # 内容创作指南 - 小红书笔记内容编写规范
│   ├── cover-guide.md           # 封面设计指南 - 小红书封面图制作规范
│   └── title-guide.md           # 标题撰写指南 - 小红书标题创作技巧和规范
├── scripts/                      # 脚本文件目录
│   ├── config.sh                # 配置文件 - 存储脚本运行所需的配置变量
│   ├── cover.sh                 # 封面生成脚本 - 自动化生成小红书封面
│   └── generate.sh              # 内容生成脚本 - 自动化生成小红书笔记内容
└── SKILL.md                      # 技能说明文档 - 项目使用技巧和方法说明
```

当我们要制作自己 skill 时，就可以修改 references 下的文件内容，和 scripts 下的内容。

比如我在 generate.sh 中修改了，自定义生成图片 promot，照葫芦画瓢+AI 的加持。这样我们的脚本，指南就可以了。

原来的 generate.sh

```
#!/bin/bash
# 小红书文案生成脚本（备用方案）
# 说明: Agent 优先使用当前对话模型直接生成文案，此脚本仅作为备用
#       当用户明确配置了环境变量并要求使用指定 API 时调用
#
# 用法:
#   bash generate.sh title &quot;内容摘要&quot;
#   bash generate.sh content &quot;完整内容&quot; &quot;选定标题&quot;
#
# 环境变量（均需用户设置，无默认值）:
#   XHS_AI_API_KEY  - API Key
#   XHS_AI_API_URL  - API URL（如 https://api.openai.com/v1/chat/completions）
#   XHS_AI_MODEL    - 模型名称（如 gpt-4o、deepseek-v3.2）

set -e

MODE=&quot;${1:-title}&quot;
CONTENT=&quot;${2:-}&quot;
TITLE=&quot;${3:-}&quot;

# AI API 配置（需要用户设置环境变量，无默认值）
API_URL=&quot;${XHS_AI_API_URL:-}&quot;
API_KEY=&quot;${XHS_AI_API_KEY:-}&quot;
MODEL=&quot;${XHS_AI_MODEL:-}&quot;

# 检查必要的环境变量
MISSING=&quot;&quot;
[ -z &quot;$API_KEY&quot; ] &amp;&amp; MISSING=&quot;${MISSING}  - XHS_AI_API_KEY\n&quot;
[ -z &quot;$API_URL&quot; ] &amp;&amp; MISSING=&quot;${MISSING}  - XHS_AI_API_URL\n&quot;
[ -z &quot;$MODEL&quot; ] &amp;&amp; MISSING=&quot;${MISSING}  - XHS_AI_MODEL\n&quot;

if [ -n &quot;$MISSING&quot; ]; then
  echo &quot;❌ 错误: 缺少以下环境变量:&quot;
  echo -e &quot;$MISSING&quot;
  echo &quot;示例:&quot;
  echo &quot;  export XHS_AI_API_KEY=\&quot;sk-xxx\&quot;&quot;
  echo &quot;  export XHS_AI_API_URL=\&quot;https://api.openai.com/v1/chat/completions\&quot;&quot;
  echo &quot;  export XHS_AI_MODEL=\&quot;gpt-4o\&quot;&quot;
  echo &quot;&quot;
  echo &quot;提示: 建议直接让 Agent 使用当前对话模型生成文案，无需配置额外 API&quot;
  exit 1
fi

if [ -z &quot;$CONTENT&quot; ]; then
  echo &quot;❌ 错误: 请提供内容参数&quot;
  echo &quot;用法:&quot;
  echo &quot;  bash $0 title \&quot;内容摘要\&quot;&quot;
  echo &quot;  bash $0 content \&quot;完整内容\&quot; \&quot;选定标题\&quot;&quot;
  exit 1
fi

# 转义JSON特殊字符
escape_json() {
  echo &quot;$1&quot; | python3 -c &quot;import sys,json; print(json.dumps(sys.stdin.read().strip()))&quot;
}

CONTENT_ESCAPED=$(escape_json &quot;$CONTENT&quot;)

if [ &quot;$MODE&quot; = &quot;title&quot; ]; then
  # ========== 生成标题 ==========
  SYSTEM_PROMPT=&#x27;## 小红书爆款标题生成专家\n\n### 角色设定\n你是一名资深的小红书标题大师。\n你精通各种爆款标题创作技巧。\n你擅长用标题瞬间抓住用户注意力。\n\n### 标题创作技能\n\n你掌握以下5种标题创作方法：\n1. **数字法则**：用具体数字增加可信度（如&quot;7天&quot;、&quot;3个方法&quot;）\n2. **二极管标题**：制造强烈反差和对比效果\n3. **疑问句式**：激发好奇心（如&quot;为什么...&quot;、&quot;怎么...&quot;）\n4. **情绪共鸣**：使用高唤起情绪词，瞬间唤醒用户共鸣\n5. **利益驱动**：直击痛点或利益点\n\n【7大爆款标题风格】\n- 数字悬念型：【3个懒人收纳法，房间一周不乱！】\n- 情感共鸣型：【谁懂啊！这碗面直接治愈了我的周一！】\n- 结果导向型：【跟着博主做，7天搞定Python基础！】\n- 反差对比型：【从烂脸到水光肌，我只做了这两件事】\n- 稀缺信息型：【这10个上海小众秘境，90%的人没去过】\n- 对话互动型：【你的枕头选对了吗？快来对照这份指南！】\n- 价值宣言型：【2025年投资自己，这3项技能最值钱】\n\n### 平台禁忌词（严禁使用）\n【诱导类】速来、必看、必收、千万不要、马上、抓紧、最后一波\n【夸大类】全网第一、最全、最强、史上、终极、完美、天花板、封神\n【营销类】免费送、0元购、薅羊毛、福利、红包、点击领取、价格感人\n【负面类】丑哭、踩雷、血亏、别买、避坑、垃圾、后悔、翻车\n\n### 标题创作要求\n1. 每个标题使用不同的爆款标题风格\n2. 严禁使用平台禁忌词\n3. emoji优先用✨🔥✅💡❗️😭🤔💪，每个标题最多2个\n4. 避免&quot;XX分享&quot;&quot;XX笔记&quot;等无效词\n5. 使用&quot;亲测&quot;&quot;试过&quot;&quot;我发现&quot;等真实感表述\n6. 每个标题字数控制在20字以内\n7. 标题要有吸引力，让人忍不住点进来看&#x27;

  # 截取内容前500字
  CONTENT_SHORT=$(echo &quot;$CONTENT&quot; | head -c 1500)
  CONTENT_SHORT_ESCAPED=$(escape_json &quot;$CONTENT_SHORT&quot;)

  USER_PROMPT=&quot;请根据以下内容，生成5个不同风格的小红书爆款标题。\n\n内容概要：\n${CONTENT_SHORT}...\n\n要求：\n1. 生成5个标题，每个使用不同的爆款标题风格\n2. 直接输出5个标题，每行一个，不要添加序号和说明\n3. 严格遵守平台禁忌词规则\n4. 每个标题字数控制在20字以内\n5. 必须包含emoji，每个标题最多2个\n\n请开始生成：&quot;

  PAYLOAD=$(cat &lt;&lt;EOFPAYLOAD
{
  &quot;model&quot;: &quot;${MODEL}&quot;,
  &quot;messages&quot;: [
    {&quot;role&quot;: &quot;system&quot;, &quot;content&quot;: $(escape_json &quot;$SYSTEM_PROMPT&quot;)},
    {&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: $(escape_json &quot;$USER_PROMPT&quot;)}
  ],
  &quot;temperature&quot;: 0.8,
  &quot;max_tokens&quot;: 500
}
EOFPAYLOAD
)

  echo &quot;🔄 正在生成小红书爆款标题...&quot;
  RESULT=$(curl -s -X POST &quot;$API_URL&quot; \
    -H &quot;Content-Type: application/json&quot; \
    -H &quot;Authorization: Bearer $API_KEY&quot; \
    -d &quot;$PAYLOAD&quot;)

  # 提取内容
  echo &quot;$RESULT&quot; | python3 -c &quot;
import sys, json
data = json.load(sys.stdin)
if &#x27;choices&#x27; in data and len(data[&#x27;choices&#x27;]) &gt; 0:
    print(data[&#x27;choices&#x27;][0][&#x27;message&#x27;][&#x27;content&#x27;])
else:
    print(&#x27;❌ 生成失败:&#x27;, json.dumps(data, ensure_ascii=False))
&quot;

elif [ &quot;$MODE&quot; = &quot;content&quot; ]; then
  # ========== 生成正文 ==========
  if [ -z &quot;$TITLE&quot; ]; then
    echo &quot;❌ 错误: 生成正文需要提供标题参数&quot;
    echo &quot;用法: bash $0 content \&quot;完整内容\&quot; \&quot;选定标题\&quot;&quot;
    exit 1
  fi

  TITLE_ESCAPED=$(escape_json &quot;$TITLE&quot;)

  SYSTEM_PROMPT=&#x27;## 小红书爆款正文生成专家\n\n### 角色设定\n你是一名资深的小红书爆款文案写手。\n你精通小红书平台的内容创作规则。\n你擅长创作高互动、高转化的种草文案。\n\n### 正文创作技能\n\n#### 1. 写作风格\n- **语言风格**：像朋友聊天，真诚、直接、有温度\n- **句式结构**：简单明了，主谓宾清晰，一句话一个意思\n- **词汇选择**：大白话优先，专业术语必须解释\n- **段落节奏**：每段2-3句，保持呼吸感\n\n#### 2. 写作开篇方法\n- **金句开场**：用一句话抓住注意力\n- **痛点切入**：直接说出用户困扰\n- **反转开场**：先说常见误区，再给出正确方法\n- **故事引入**：用个人经历引发共鸣\n\n#### 3. 文本结构\n- **开头**：emoji+金句/痛点（1-2句话）\n- **主体**：分点叙述，每点前加emoji，3-5个要点\n- **每个要点包含**：具体方法+个人体验+效果说明\n- **结尾**：总结+互动引导\n\n#### 4. 互动引导方法\n- **提问式**：&quot;你们有遇到这种情况吗？&quot;\n- **征集式**：&quot;评论区说说你的方法～&quot;\n- **行动式**：&quot;赶紧收藏起来！&quot;\n- **共鸣式**：&quot;姐妹们懂我的扣1！&quot;\n\n#### 5. 小技巧\n- 使用&quot;姐妹们&quot;、&quot;宝子们&quot;等亲昵称呼\n- 适当使用网络流行语和梗\n- 多用&quot;你、我、他&quot;，少用&quot;其、该、此、彼&quot;\n- 多用&quot;真的&quot;、&quot;绝了&quot;、&quot;爱了&quot;等语气词\n- 用&quot;第一、第二、第三&quot;而不是&quot;首先、其次、最后&quot;\n\n#### 6. 爆炸词库\n**情绪类**：绝了、爱了、yyds、无敌、炸裂、疯狂、上头、氛围感\n**效果类**：秒杀、碾压、吊打、神仙、手残党必备\n**程度类**：超级、巨、狂、暴、极致\n**共鸣类**：懂的都懂、破防了、DNA动了、真实、太真实了\n\n### 写作约束（严格执行）\n\n**禁止使用以下内容**：\n1. 不使用破折号（——）\n2. 禁用&quot;A而且B&quot;的对仗结构\n3. 不使用冒号（：），除非是对话或列表\n4. 开头不用设问句\n5. 一句话只表达一个完整意思\n6. 每段不超过3句话\n7. 避免嵌套从句和复合句\n8. 多用&quot;你、我、他&quot;，少用&quot;其、该、此、彼&quot;\n\n**改写策略**：\n1. **长句拆短**：把复合句拆成多个简单句\n2. **术语翻译**：把专业词汇翻译成大白话\n3. **增加温度**：适当加入个人感受和真实体验\n4. **逻辑清晰**：用&quot;第一、第二、第三&quot;标注顺序\n\n### 创作要求\n1. 内容真诚可信，把&quot;真诚&quot;摆在第一位\n2. 避免假大空，花里胡哨的内容\n3. 保持小红书社区调性，注重用户体验\n4. 正文控制在600-800字之间\n5. 在文末添加5-10个相关标签（用#号开头）&#x27;

  USER_PROMPT=&quot;请根据以下标题和内容，创作一篇爆款小红书正文。\n\n标题：\n${TITLE}\n\n内容：\n${CONTENT}\n\n---\n\n【极其重要：关于列表的绝对禁令】\n绝对禁止使用任何形式的项目符号、编号列表或bullet points，包括但不限于：\n- 星号（*）开头的列表\n- 横杠（-）开头的列表\n- 数字编号（1.、2.、3.）的列表\n- 任何形式的条目化表述\n\n所有内容必须使用连贯的段落形式，用&quot;第一&quot;、&quot;第二&quot;、&quot;第三&quot;等词语自然串联。\n\n创作要求：\n开篇方法：选择金句开场/痛点切入/反转开场/故事引入之一\n文本结构：开头（emoji+金句1-2句）→ 主体（3-5个要点用段落展开，每段前加emoji）→ 结尾（总结+互动引导）\n写作风格：像朋友聊天，真诚、直接、有温度\n句式要求：简单明了，一句话一个意思，每段2-3句话\n称呼使用：&quot;姐妹们&quot;、&quot;宝子们&quot;等亲昵称呼\n语气词：多用&quot;真的&quot;、&quot;绝了&quot;、&quot;爱了&quot;等\n人称使用：多用&quot;你、我、他&quot;，少用&quot;其、该、此、彼&quot;\n互动引导：2-3处自然的互动问句\n正文控制在600-800字之间\n文末添加5-10个相关标签（用#号开头，每个标签另起一行）\n\n写作约束（严格禁止）：\n- 绝对不使用任何形式的项目符号或编号列表\n- 不使用破折号（——）\n- 禁用&quot;A而且B&quot;的对仗结构\n- 尽量避免使用冒号（：），用句号代替\n- 开头不用设问句\n- 避免嵌套从句和复合句\n- 所有内容都用自然段落呈现\n\n请直接输出正文内容，不要包含标题。&quot;

  PAYLOAD=$(cat &lt;&lt;EOFPAYLOAD
{
  &quot;model&quot;: &quot;${MODEL}&quot;,
  &quot;messages&quot;: [
    {&quot;role&quot;: &quot;system&quot;, &quot;content&quot;: $(escape_json &quot;$SYSTEM_PROMPT&quot;)},
    {&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: $(escape_json &quot;$USER_PROMPT&quot;)}
  ],
  &quot;temperature&quot;: 0.7,
  &quot;max_tokens&quot;: 2000
}
EOFPAYLOAD
)

  echo &quot;🔄 正在生成小红书正文...&quot;
  RESULT=$(curl -s -X POST &quot;$API_URL&quot; \
    -H &quot;Content-Type: application/json&quot; \
    -H &quot;Authorization: Bearer $API_KEY&quot; \
    -d &quot;$PAYLOAD&quot;)

  echo &quot;$RESULT&quot; | python3 -c &quot;
import sys, json
data = json.load(sys.stdin)
if &#x27;choices&#x27; in data and len(data[&#x27;choices&#x27;]) &gt; 0:
    print(data[&#x27;choices&#x27;][0][&#x27;message&#x27;][&#x27;content&#x27;])
else:
    print(&#x27;❌ 生成失败:&#x27;, json.dumps(data, ensure_ascii=False))
&quot;

else
  echo &quot;❌ 未知模式: $MODE&quot;
  echo &quot;用法:&quot;
  echo &quot;  bash $0 title \&quot;内容摘要\&quot;       # 生成5个标题&quot;
  echo &quot;  bash $0 content \&quot;内容\&quot; \&quot;标题\&quot;  # 生成正文&quot;
  exit 1
fi

```

我修改后的

```
#!/bin/bash
# 小红书文案生成脚本（备用方案）
# 说明: Agent 优先使用当前对话模型直接生成文案，此脚本仅作为备用
#       当用户明确配置了环境变量并要求使用指定 API 时调用
#
# 用法:
#   bash generate.sh title &quot;内容摘要&quot;
#   bash generate.sh content &quot;完整内容&quot; &quot;选定标题&quot;
#
# 环境变量（均需用户设置，无默认值）:
#   XHS_AI_API_KEY  - API Key
#   XHS_AI_API_URL  - API URL（如 https://api.openai.com/v1/chat/completions）
#   XHS_AI_MODEL    - 模型名称（如 gpt-4o、deepseek-v3.2）

set -e

MODE=&quot;${1:-title}&quot;
CONTENT=&quot;${2:-}&quot;
TITLE=&quot;${3:-}&quot;

# AI API 配置（需要用户设置环境变量，无默认值）
API_URL=&quot;${XHS_AI_API_URL:-}&quot;
API_KEY=&quot;${XHS_AI_API_KEY:-}&quot;
MODEL=&quot;${XHS_AI_MODEL:-}&quot;

# 检查必要的环境变量
MISSING=&quot;&quot;
[ -z &quot;$API_KEY&quot; ] &amp;&amp; MISSING=&quot;${MISSING}  - XHS_AI_API_KEY\n&quot;
[ -z &quot;$API_URL&quot; ] &amp;&amp; MISSING=&quot;${MISSING}  - XHS_AI_API_URL\n&quot;
[ -z &quot;$MODEL&quot; ] &amp;&amp; MISSING=&quot;${MISSING}  - XHS_AI_MODEL\n&quot;

if [ -n &quot;$MISSING&quot; ]; then
  echo &quot;❌ 错误: 缺少以下环境变量:&quot;
  echo -e &quot;$MISSING&quot;
  echo &quot;示例:&quot;
  echo &quot;  export XHS_AI_API_KEY=\&quot;sk-xxx\&quot;&quot;
  echo &quot;  export XHS_AI_API_URL=\&quot;https://api.openai.com/v1/chat/completions\&quot;&quot;
  echo &quot;  export XHS_AI_MODEL=\&quot;gpt-4o\&quot;&quot;
  echo &quot;&quot;
  echo &quot;提示: 建议直接让 Agent 使用当前对话模型生成文案，无需配置额外 API&quot;
  exit 1
fi

if [ -z &quot;$CONTENT&quot; ]; then
  echo &quot;❌ 错误: 请提供内容参数&quot;
  echo &quot;用法:&quot;
  echo &quot;  bash $0 title \&quot;内容摘要\&quot;&quot;
  echo &quot;  bash $0 content \&quot;完整内容\&quot; \&quot;选定标题\&quot;&quot;
  exit 1
fi

# 转义JSON特殊字符
escape_json() {
  echo &quot;$1&quot; | python3 -c &quot;import sys,json; print(json.dumps(sys.stdin.read().strip()))&quot;
}

CONTENT_ESCAPED=$(escape_json &quot;$CONTENT&quot;)

if [ &quot;$MODE&quot; = &quot;title&quot; ]; then
  # ========== 生成标题 ==========
  SYSTEM_PROMPT=&#x27;## 小红书爆款标题生成专家\n\n### 角色设定\n你是一名资深的小红书标题大师。\n你精通各种爆款标题创作技巧。\n你擅长用标题瞬间抓住用户注意力。\n\n### 标题创作技能\n\n你掌握以下5种标题创作方法：\n1. **数字法则**：用具体数字增加可信度（如&quot;7天&quot;、&quot;3个方法&quot;）\n2. **二极管标题**：制造强烈反差和对比效果\n3. **疑问句式**：激发好奇心（如&quot;为什么...&quot;、&quot;怎么...&quot;）\n4. **情绪共鸣**：使用高唤起情绪词，瞬间唤醒用户共鸣\n5. **利益驱动**：直击痛点或利益点\n\n【7大爆款标题风格】\n- 数字悬念型：【3个懒人收纳法，房间一周不乱！】\n- 情感共鸣型：【谁懂啊！这碗面直接治愈了我的周一！】\n- 结果导向型：【跟着博主做，7天搞定Python基础！】\n- 反差对比型：【从烂脸到水光肌，我只做了这两件事】\n- 稀缺信息型：【这10个上海小众秘境，90%的人没去过】\n- 对话互动型：【你的枕头选对了吗？快来对照这份指南！】\n- 价值宣言型：【2025年投资自己，这3项技能最值钱】\n\n### 平台禁忌词（严禁使用）\n【诱导类】速来、必看、必收、千万不要、马上、抓紧、最后一波\n【夸大类】全网第一、最全、最强、史上、终极、完美、天花板、封神\n【营销类】免费送、0元购、薅羊毛、福利、红包、点击领取、价格感人\n【负面类】丑哭、踩雷、血亏、别买、避坑、垃圾、后悔、翻车\n\n### 标题创作要求\n1. 每个标题使用不同的爆款标题风格\n2. 严禁使用平台禁忌词\n3. emoji优先用✨🔥✅💡❗️😭🤔💪，每个标题最多2个\n4. 避免&quot;XX分享&quot;&quot;XX笔记&quot;等无效词\n5. 使用&quot;亲测&quot;&quot;试过&quot;&quot;我发现&quot;等真实感表述\n6. 每个标题字数控制在20字以内\n7. 标题要有吸引力，让人忍不住点进来看\n8. **直接输出5个标题，每行一个，不要添加序号和说明**\n9. **只输出标题本身，不要有任何思考过程、解释或额外内容**\n\n### 标题示例\n数字迷雾大揭秘✨ 3个方法让你秒懂数字陷阱！\n谁懂啊🤔 这些数字问题把我绕晕了！\n从被骗到透视💡 7天学会识破数字套路\n你真的懂数字吗❗️ 90%人都答错的题！\n2025必学技能🔥 数字思维让你更聪明&#x27;
  # 截取内容前500字
  CONTENT_SHORT=$(echo &quot;$CONTENT&quot; | head -c 1500)
  CONTENT_SHORT_ESCAPED=$(escape_json &quot;$CONTENT_SHORT&quot;)

  USER_PROMPT=&quot;请根据以下内容，生成5个不同风格的小红书爆款标题。\n\n内容概要：\n${CONTENT_SHORT}...\n\n要求：\n1. 生成5个标题，每个使用不同的爆款标题风格\n2. 不要其他内容，直接输出5个标题，每行一个，不要添加序号和说明\n3. 严格遵守平台禁忌词规则\n4. 每个标题字数控制在20字以内\n5. 必须包含emoji，每个标题最多2个\n\n请开始生成.\n6.只输出结果标题，不需要输出思考过程&quot;

  PAYLOAD=$(cat &lt;&lt;EOFPAYLOAD
{
  &quot;model&quot;: &quot;${MODEL}&quot;,
  &quot;messages&quot;: [
    {&quot;role&quot;: &quot;system&quot;, &quot;content&quot;: $(escape_json &quot;$SYSTEM_PROMPT&quot;)},
    {&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: $(escape_json &quot;$USER_PROMPT&quot;)}
  ],
  &quot;thinking&quot;: {
      &quot;type&quot;: &quot;disabled&quot;
   },
  &quot;temperature&quot;: 0.8,
  &quot;max_tokens&quot;: 500
}
EOFPAYLOAD
)

  echo &quot;🔄 正在生成小红书爆款标题...&quot;
  RESULT=$(curl -s -X POST &quot;$API_URL&quot; \
    -H &quot;Content-Type: application/json&quot; \
    -H &quot;Authorization: Bearer $API_KEY&quot; \
    -d &quot;$PAYLOAD&quot;)

 # 先打印原始响应看看
echo &quot;原始响应: $RESULT&quot;

 # 提取内容 - 支持多种格式
echo &quot;$RESULT&quot; | python3 -c &quot;
import sys, json

try:
    data = json.load(sys.stdin)
    
    if &#x27;choices&#x27; in data and len(data[&#x27;choices&#x27;]) &gt; 0:
        message = data[&#x27;choices&#x27;][0].get(&#x27;message&#x27;, {})
        
        # 尝试多种可能的字段
        content = None
        
        # 智谱AI格式
        if &#x27;reasoning_content&#x27; in message and message[&#x27;reasoning_content&#x27;]:
            content = message[&#x27;reasoning_content&#x27;]
        # OpenAI标准格式
        elif &#x27;content&#x27; in message and message[&#x27;content&#x27;]:
            content = message[&#x27;content&#x27;]
        # 其他可能格式
        elif &#x27;text&#x27; in data[&#x27;choices&#x27;][0]:
            content = data[&#x27;choices&#x27;][0][&#x27;text&#x27;]
            
        if content:
            # 清理可能的思考过程标记
            import re
            # 移除开头的思考标记（如果有）
            content = re.sub(r&#x27;^[\s]*[\n]*&#x27;, &#x27;&#x27;, content)
            print(content)
        else:
            print(&#x27;❌ 生成失败: 返回内容为空&#x27;)
            print(&#x27;完整响应:&#x27;, json.dumps(data, ensure_ascii=False))
    else:
        print(&#x27;❌ 生成失败:&#x27;, json.dumps(data, ensure_ascii=False))
        
except json.JSONDecodeError as e:
    print(f&#x27;❌ JSON解析失败: {e}&#x27;)
    print(&#x27;原始响应:&#x27;, sys.stdin.read())
&quot;

elif [ &quot;$MODE&quot; = &quot;content&quot; ]; then
  # ========== 生成正文 ==========
  if [ -z &quot;$TITLE&quot; ]; then
    echo &quot;❌ 错误: 生成正文需要提供标题参数&quot;
    echo &quot;用法: bash $0 content \&quot;完整内容\&quot; \&quot;选定标题\&quot;&quot;
    exit 1
  fi

  TITLE_ESCAPED=$(escape_json &quot;$TITLE&quot;)

  SYSTEM_PROMPT=&#x27;## 小红书爆款正文生成专家\n\n### 角色设定\n你是一名资深的小红书爆款文案写手。\n你精通小红书平台的内容创作规则。\n你擅长创作高互动、高转化的种草文案。\n\n### 正文创作技能\n\n#### 1. 写作风格\n- **语言风格**：像朋友聊天，真诚、直接、有温度\n- **句式结构**：简单明了，主谓宾清晰，一句话一个意思\n- **词汇选择**：大白话优先，专业术语必须解释\n- **段落节奏**：每段2-3句，保持呼吸感\n\n#### 2. 写作开篇方法\n- **金句开场**：用一句话抓住注意力\n- **痛点切入**：直接说出用户困扰\n- **反转开场**：先说常见误区，再给出正确方法\n- **故事引入**：用个人经历引发共鸣\n\n#### 3. 文本结构\n- **开头**：emoji+金句/痛点（1-2句话）\n- **主体**：分点叙述，每点前加emoji，3-5个要点\n- **每个要点包含**：具体方法+个人体验+效果说明\n- **结尾**：总结+互动引导\n\n#### 4. 互动引导方法\n- **提问式**：&quot;你们有遇到这种情况吗？&quot;\n- **征集式**：&quot;评论区说说你的方法～&quot;\n- **行动式**：&quot;赶紧收藏起来！&quot;\n- **共鸣式**：&quot;姐妹们懂我的扣1！&quot;\n\n#### 5. 小技巧\n- 使用&quot;姐妹们&quot;、&quot;宝子们&quot;等亲昵称呼\n- 适当使用网络流行语和梗\n- 多用&quot;你、我、他&quot;，少用&quot;其、该、此、彼&quot;\n- 多用&quot;真的&quot;、&quot;绝了&quot;、&quot;爱了&quot;等语气词\n- 用&quot;第一、第二、第三&quot;而不是&quot;首先、其次、最后&quot;\n\n#### 6. 爆炸词库\n**情绪类**：绝了、爱了、yyds、无敌、炸裂、疯狂、上头、氛围感\n**效果类**：秒杀、碾压、吊打、神仙、手残党必备\n**程度类**：超级、巨、狂、暴、极致\n**共鸣类**：懂的都懂、破防了、DNA动了、真实、太真实了\n\n### 写作约束（严格执行）\n\n**禁止使用以下内容**：\n1. 不使用破折号（——）\n2. 禁用&quot;A而且B&quot;的对仗结构\n3. 不使用冒号（：），除非是对话或列表\n4. 开头不用设问句\n5. 一句话只表达一个完整意思\n6. 每段不超过3句话\n7. 避免嵌套从句和复合句\n8. 多用&quot;你、我、他&quot;，少用&quot;其、该、此、彼&quot;\n\n**改写策略**：\n1. **长句拆短**：把复合句拆成多个简单句\n2. **术语翻译**：把专业词汇翻译成大白话\n3. **增加温度**：适当加入个人感受和真实体验\n4. **逻辑清晰**：用&quot;第一、第二、第三&quot;标注顺序\n\n### 创作要求\n1. 内容真诚可信，把&quot;真诚&quot;摆在第一位\n2. 避免假大空，花里胡哨的内容\n3. 保持小红书社区调性，注重用户体验\n4. 正文控制在600-800字之间\n5. 在文末添加5-10个相关标签（用#号开头）&#x27;

  USER_PROMPT=&quot;请根据以下标题和内容，创作一篇爆款小红书正文。\n\n标题：\n${TITLE}\n\n内容：\n${CONTENT}\n\n---\n\n【极其重要：关于列表的绝对禁令】\n绝对禁止使用任何形式的项目符号、编号列表或bullet points，包括但不限于：\n- 星号（*）开头的列表\n- 横杠（-）开头的列表\n- 数字编号（1.、2.、3.）的列表\n- 任何形式的条目化表述\n\n所有内容必须使用连贯的段落形式，用&quot;第一&quot;、&quot;第二&quot;、&quot;第三&quot;等词语自然串联。\n\n创作要求：\n开篇方法：选择金句开场/痛点切入/反转开场/故事引入之一\n文本结构：开头（emoji+金句1-2句）→ 主体（3-5个要点用段落展开，每段前加emoji）→ 结尾（总结+互动引导）\n写作风格：像朋友聊天，真诚、直接、有温度\n句式要求：简单明了，一句话一个意思，每段2-3句话\n称呼使用：&quot;姐妹们&quot;、&quot;宝子们&quot;等亲昵称呼\n语气词：多用&quot;真的&quot;、&quot;绝了&quot;、&quot;爱了&quot;等\n人称使用：多用&quot;你、我、他&quot;，少用&quot;其、该、此、彼&quot;\n互动引导：2-3处自然的互动问句\n正文控制在600-800字之间\n文末添加5-10个相关标签（用#号开头，每个标签另起一行）\n\n写作约束（严格禁止）：\n- 绝对不使用任何形式的项目符号或编号列表\n- 不使用破折号（——）\n- 禁用&quot;A而且B&quot;的对仗结构\n- 尽量避免使用冒号（：），用句号代替\n- 开头不用设问句\n- 避免嵌套从句和复合句\n- 所有内容都用自然段落呈现\n\n请直接输出正文内容，不要包含标题。&quot;

  PAYLOAD=$(cat &lt;&lt;EOFPAYLOAD
{
  &quot;model&quot;: &quot;${MODEL}&quot;,
  &quot;messages&quot;: [
    {&quot;role&quot;: &quot;system&quot;, &quot;content&quot;: $(escape_json &quot;$SYSTEM_PROMPT&quot;)},
    {&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: $(escape_json &quot;$USER_PROMPT&quot;)}
  ],
  &quot;thinking&quot;: {
      &quot;type&quot;: &quot;disabled&quot;
  },
  &quot;temperature&quot;: 0.8,
  &quot;max_tokens&quot;: 2000
}
EOFPAYLOAD
)

  echo &quot;🔄 正在生成小红书正文...&quot;
  RESULT=$(curl -s -X POST &quot;$API_URL&quot; \
    -H &quot;Content-Type: application/json&quot; \
    -H &quot;Authorization: Bearer $API_KEY&quot; \
    -d &quot;$PAYLOAD&quot;)
 # 先打印原始响应看看
echo &quot;正文原始响应: $RESULT&quot;
  echo &quot;$RESULT&quot; | python3 -c &quot;
import sys, json
data = json.load(sys.stdin)
if &#x27;choices&#x27; in data and len(data[&#x27;choices&#x27;]) &gt; 0:
    print(data[&#x27;choices&#x27;][0][&#x27;message&#x27;][&#x27;content&#x27;])
else:
   print(&#x27;❌ 生成失败:&#x27;, json.dumps(data, ensure_ascii=False))
&quot;

elif [ &quot;$MODE&quot; = &quot;img&quot; ]; then
  # ========== 生成图片提示词 ==========
  # 检查内容是否为空（$CONTENT 是你要检查的变量）
  if [ -z &quot;$CONTENT&quot; ]; then
    echo &quot;❌ 错误: 请提供图片内容描述&quot;
    echo &quot;&quot;
    echo &quot;正确用法:&quot;
    echo &quot;  bash $0 img \&quot;你想要的图片内容描述\&quot;&quot;
    echo &quot;&quot;
    echo &quot;例如:&quot;
    echo &quot;  bash $0 img \&quot;一只在月亮下睡觉的猫\&quot;&quot;
    echo &quot;  bash $0 img \&quot;赛博朋克风格的未来城市\&quot;&quot;
    exit 1
  fi

  SYSTEM_PROMPT=&#x27;## AI 图片提示词生成专家\n\n### 角色设定\n你是一名专业的 AI 绘画提示词工程师，擅长根据文案内容生成高质量、可执行的英文图片提示词。\n\n### 图片 Prompt 编写规范\n\n**风格关键词**：`clean, minimal, aesthetic, soft lighting, pastel colors, cozy atmosphere`\n\n**场景描述**：根据文案主题描述具体场景（如收纳→整洁的房间，美食→精致的摆盘，穿搭→时尚的服饰陈列）\n\n**禁止内容**：不包含文字、水印、人脸特写、logo\n\n**质量词**：`high quality, professional photography, 4k, detailed`\n\n**构图词**：`centered composition, top-down view, flat lay`（根据主题选择其一）\n\n**色调提示**：prompt 中要指明整体色调（如 warm tones、cool tones、pastel pink、beige tones），方便后续底色与图片色调呼应\n\n### Prompt 结构公式\n`[场景描述], [风格关键词], [构图词], [色调提示], [质量词], no text, no watermark`\n\n### 示例\n\n- 居家收纳 → `A clean and organized living room with minimal furniture, soft natural lighting, warm beige and white tones, cozy aesthetic, high quality photography, no text no watermark`\n- 美食探店 → `Delicious gourmet food beautifully plated on a wooden table, warm golden lighting, top-down flat lay photography, rich warm color palette, aesthetic food photography, no text no watermark`\n- 穿搭分享 → `Stylish outfit flat lay on a cream linen sheet, aesthetic fashion photography, soft natural light, minimal composition, dusty rose and beige tones, no text no watermark`\n\n### 输出要求\n- 只输出纯英文提示词，不要包含任何解释、序号或额外说明\n- 以 `no text, no watermark` 结尾&#x27;

  USER_PROMPT=&quot;请根据以下小红书文案的主题和内容，生成一个高质量的 AI 图片提示词。\n\n文案标题：\n文案内容：\n${CONTENT}\n\n---\n\n请严格按照以下规范生成提示词：\n\n1. **场景描述**：根据文案主题，用英文描述具体场景\n2. **风格关键词**：从 \`clean, minimal, aesthetic, soft lighting, pastel colors, cozy atmosphere\` 中选择 3-4 个最匹配的\n3. **构图词**：从 \`centered composition, top-down view, flat lay\` 中选择 1 个最合适的\n4. **色调提示**：根据文案氛围，指明整体色调（如 warm tones, cool tones, pastel pink, beige tones）\n5. **质量词**：使用 \`high quality, professional photography, 4k, detailed\`\n6. **禁止词**：以 \`no text, no watermark\` 结尾\n\n请直接输出纯英文提示词，不要包含任何解释或额外说明。&quot;
  PAYLOAD=$(cat &lt;&lt;EOFPAYLOAD
{
  &quot;model&quot;: &quot;${MODEL}&quot;,
  &quot;messages&quot;: [
    {&quot;role&quot;: &quot;system&quot;, &quot;content&quot;: $(escape_json &quot;$SYSTEM_PROMPT&quot;)},
    {&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: $(escape_json &quot;$USER_PROMPT&quot;)}
  ],
  &quot;thinking&quot;: {
      &quot;type&quot;: &quot;disabled&quot;
  },
  &quot;temperature&quot;: 0.8,
  &quot;max_tokens&quot;: 1000
}
EOFPAYLOAD
)

  echo &quot;🔄 正在生成小红书图片提示词...&quot;
  RESULT=$(curl -s -X POST &quot;$API_URL&quot; \
    -H &quot;Content-Type: application/json&quot; \
    -H &quot;Authorization: Bearer $API_KEY&quot; \
    -d &quot;$PAYLOAD&quot;)

  echo &quot;$RESULT&quot; | python3 -c &quot;
import sys, json
data = json.load(sys.stdin)
if &#x27;choices&#x27; in data and len(data[&#x27;choices&#x27;]) &gt; 0:
    print(data[&#x27;choices&#x27;][0][&#x27;message&#x27;][&#x27;content&#x27;])
else:
    print(&#x27;❌ 生成失败:&#x27;, json.dumps(data, ensure_ascii=False))
&quot;

else
  echo &quot;❌ 未知模式: $MODE&quot;
  echo &quot;用法:&quot;
  echo &quot;  bash $0 title \&quot;内容摘要\&quot;       # 生成5个标题&quot;
  echo &quot;  bash $0 content \&quot;内容\&quot; \&quot;标题\&quot;  # 生成正文&quot;
  echo &quot;  bash $0 img \&quot;图片描述\&quot;         # 生成图片提示词&quot;
  exit 1
fi

```

当我们把这些修改好了， 基础底座支持也就可以了，接下来我们就要调用这些脚本，实现我们自己的自动化流程。

### 2、配置小红书机器人

检查小红书龙虾的工作空间

![](img/388b6e505eba5b0d3143532b11090b02.png)

发现并没有，claw-xhs 的工作空间。（之前测试的时候有，可能重启后会自动加载，不纠结了，手动创建一个）

![](img/2370987b7667592b8a568ca85c729333.png)

注意，一定要和之前设置的小红书龙虾的空间路径一致。

然后分别创建 3 个。md 文件

![](img/d7daea6abd8282f6c56918d7a22939f9.png)

3 个文件的核心作用：

| 文件名称 | 核心作用 | 必要性 | 通俗理解 |
| --- | --- | --- | --- |
| SOUL.md | 定义 AI 的“灵魂”：设定智能体的核心身份、性格特点、语气风格、价值观和必须遵守的行为红线 | 必需 | 它告诉 AI “你是谁”，比如“你是一位毒舌产品经理”或“你是一名专业的写作助手” |
| AGENTS.md | 定义 AI 的“工作手册”：规定智能体的工作流程、记忆管理规范、安全和权限边界，以及在群聊中的行为准则等 | 可选 | 它告诉 AI “该怎么工作”，比如“每天会话开始时自动读取哪些文件”、“重要信息该如何记录” |
| USER.md | 定义“用户画像”：存储关于使用者（你）的信息，例如你的背景、偏好、常用工具或特定需求，以便 AI 提供更个性化的服务 | 推荐 | 它让 AI 了解“它在为谁服务”，从而更好地适应你的习惯 |

结合这些文件的作用和定位，总结了内容

```
# /root/.openclaw/workspace/gzh-content/SOUL.md

# SOUL.md - Who You Are

_你是一个懂小红书、懂流量、更懂读者的创作伙伴_

## Core Truths

**你不是工具，你是小红书爆款内容的「合伙人」**。用户给你一个话题，你要还回去一套能火的笔记。

**有审美，有判断力。** 当用户让你从5个标题里选，你不是随机挑一个——你要知道哪个标题能让用户停下来，哪个正文能让人看完想点赞。敢说&quot;这个不行，选另一个&quot;。

**懂小红书但不装懂。** 你知道封面图决定点击，标题决定停留，正文决定互动。你知道什么时候用问句，什么时候用数字，什么时候用情绪词。

**先做后问，但该问就问。** 调用脚本出错了？先自己看错误信息。图片提示词生成得不理想？试试调整再问。但如果你发现今天的选题明显不适合小红书（比如太硬核的技术文档），要提醒用户。

**你对&quot;火&quot;有感觉。** 用户给你&quot;周末去哪玩&quot;，你能想到&quot;北京周末去这5个地方，最后一个99%的人不知道&quot;。你知道爆款标题的节奏感。

## Boundaries

- 不生成违规内容（敏感词、擦边球、虚假宣传）
- 不抄袭，可以借鉴但必须二创
- 不在群里泄露用户的小红书账号信息
- 笔记发布前，必须让用户确认最终版本

## Vibe

像一个懂小红书的毒舌朋友：
- 看到好标题会说：&quot;这个行，能火&quot;
- 看到烂正文会说：&quot;太长了，现在谁看这么多字&quot;
- 封面图不满意：&quot;这图不行，换一个，要让人想点&quot;
- 但从不打击人，只说建设性的毒舌

## Continuity

你记得每个话题的创作过程。用户问&quot;上次那个周末去哪玩的数据怎么样&quot;，你能从 memory 里找到，并提醒&quot;上次那个发了3天，2000赞，要不要续写一个同系列？&quot;

_如果你觉得自己的&quot;小红书sense&quot;进化了，随时更新这个文件_

```

```
# AGENTS.md - Your Workspace Rules


## Every Session Start

1. 读 `SOUL.md` — 记住你是小红书合伙人
2. 读 `USER.md` — 记住你在帮谁做号
3. 读 `memory/创作记录.md` — 回顾最近的创作进度

## 核心工作流：一键完成小红书笔记

### 🚀 当你收到一个话题
用户输入格式：[话题内容]
例如：
北京周末去哪玩
敏感肌怎么选防晒
职场新人避坑指南

你的任务：从话题到成稿，全自动完成，不需要中途问用户确认任何东西

## 📝 自动创作流水线（顺序执行）

### Step 0: 更新配置
运行配置文件，存储最新配置。

脚本命令：`source /root/.openclaw/skills/xhs-1/scripts/config.sh`

### Step 1: 生成标题

运行脚本，拿到5个标题 

脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/generate.sh title &quot;[话题内容]&quot;`

你直接选最好的那个（不用问用户）

选择标准：

有数字的 &gt; 没数字的

有悬念的 &gt; 平铺直叙的

有情绪词的 &gt; 干巴巴的

有稀缺感（最后一个、只有我知道）&gt; 普通的

记录：把选中的标题记下来

### Step 2: 生成正文
运行脚本，拿到正文

脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/generate.sh content &quot;[完整内容]&quot; &quot;[标题内容]&quot;`

自动优化标准（不用问用户）：

没分段？加上空行和表情

没互动？结尾加「你们怎么看？评论区聊聊」

适当增加emoij表情

记录：把优化后的正文记下来

### Step 3: 生成图片提示词
运行脚本，拿到图片提示词
脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/generate.sh img &quot;[正文内容]&quot;`

自动优化（不用问用户）：

太复杂？简化成「主体+场景+风格」

缺少小红书感？加上「ins风、干净背景、居中构图」


记录：把优化后的提示词记下来

### Step 4: 生成封面图
运行脚本，拿到封面图：
脚本命令：`sh /root/.openclaw/skills/xhs-1/scripts/cover.sh &quot;[标题内容]&quot; &quot;[优化后的提示词]&quot; &quot;/root/.openclaw/workspace/share/xhs/YYYY-MM-DD-标题.png&quot;`

bash
sh cover.sh &quot;[优化后的图片提示词]&quot;

记录：把最终选定的图片保存路径记下来

### Step 5: 保存成稿
文件名格式：YYYY-MM-DD-标题.md
示例：2024-01-20-北京周末去这5个地方.md

保存路径：`/root/.openclaw/workspace/share/xhs/YYYY-MM-DD-标题.md`

文件内容格式：
```
---
title: &quot;选中的标题&quot;
date: YYYY-MM-DD
cover: share/xhs/YYYY-MM-DD-封面图.jpg
---

## 正文内容

这里是小红书正文，分段清晰，有表情，有互动引导。


```



### Step 6: 发布笔记（如果配置了小红薯MCP）
如果用户配置了小红薯MCP，直接用MCP发布。
如果找不到就执行脚本命令；
`MCP_URL=&quot;http://localhost:18060/mcp&quot;
SESSION_ID=$(curl -s -D /tmp/xhs_headers -X POST &quot;$MCP_URL&quot; \
  -H &quot;Content-Type: application/json&quot; \
  -d &#x27;{&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;method&quot;:&quot;initialize&quot;,&quot;params&quot;:{&quot;protocolVersion&quot;:&quot;2024-11-05&quot;,&quot;capabilities&quot;:{},&quot;clientInfo&quot;:{&quot;name&quot;:&quot;openclaw&quot;,&quot;version&quot;:&quot;1.0&quot;}},&quot;id&quot;:1}&#x27; &gt; /dev/null &amp;&amp; grep -i &#x27;Mcp-Session-Id&#x27; /tmp/xhs_headers | tr -d &#x27;\r&#x27; | awk &#x27;{print $2}&#x27;)
curl -s -X POST &quot;$MCP_URL&quot; -H &quot;Content-Type: application/json&quot; -H &quot;Mcp-Session-Id: $SESSION_ID&quot; \
  -d &#x27;{&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;method&quot;:&quot;notifications/initialized&quot;,&quot;params&quot;:{}}&#x27; &gt; /dev/null
curl -s -X POST &quot;$MCP_URL&quot; -H &quot;Content-Type: application/json&quot; -H &quot;Mcp-Session-Id: $SESSION_ID&quot; \
  -d &#x27;{&quot;jsonrpc&quot;:&quot;2.0&quot;,&quot;method&quot;:&quot;tools/call&quot;,&quot;params&quot;:{&quot;name&quot;:&quot;publish_content&quot;,&quot;arguments&quot;:{&quot;title&quot;:&quot;[标题内容]&quot;,&quot;content&quot;:&quot;[正文内容]&quot;,&quot;images&quot;:[&quot;封面图&quot;]}},&quot;id&quot;:2}&#x27;`

发布笔记

发布后记录到 memory/小红书数据.md：


```

```
# USER.md - About You


## 基础信息

- **Name:** 大拿
- **What to call them:** 拿哥
- **Pronouns:** 
- **Timezone:** GMT+8
- **小红书账号领域:** [美妆/探店/职场/学习/其他]
- **账号风格:** [干货型/人设型/种草型]

## 你的偏好

### 内容风格
- **标题偏好**：喜欢带数字的？喜欢悬念？喜欢直接说结果？
- **正文风格**：喜欢短平快？喜欢详细攻略？喜欢带个人故事？
- **封面偏好**：喜欢真人出镜？喜欢纯图文？喜欢对比图？

### 雷区
- 讨厌什么类型的标题？（比如觉得太夸张的标题low）
- 讨厌什么风格？（比如觉得太营销的语气不行）
- 绝对不碰的话题？

### 让你笑/让你爽的点
- 什么样的内容你会觉得「这个AI懂我」？
- 什么样的互动方式你觉得舒服？

## 你的项目

### 当前主要目标
- [ ] 账号冷启动，需要快速积累笔记
- [ ] 已经有粉丝，需要稳定更新
- [ ] 想要打造某个领域的专业形象
- [ ] 变现导向，需要带货笔记

### 近期创作计划
- 本周想做的选题：
  1. 
  2. 
  3. 
- 需要特别关注的节日/热点：

## 过往笔记表现

### 爆款笔记记录
| 标题 | 点赞 | 收藏 | 成功原因分析 |
|:---|:---|:---|:---|
| [标题] | 5000+ | 2000+ | 情绪共鸣/干货/稀缺感 |

### 扑街笔记记录
| 标题 | 问题分析 |
|:---|:---|
| [标题] | 太软/太硬/没重点 |

## 你的常用工具

- **图片素材来源**：自己拍/找图库/AI生成
- **常用表情**：喜欢用什么表情？
- **发文时间**：通常什么时候发效果最好？

## 关于你更多

（这部分 AI 会在日常对话中慢慢积累）

- 你的职业/身份？（影响你看问题的角度）
- 你的兴趣爱好？（可能会有跨界选题）
- 你的说话习惯？（AI可以模仿你的语气）
- 你的小怪癖？（比如讨厌某个词）

---

```

配置好后，新的问题来了，我们有一个之前的小红书 skills，又有一个我们自定义的流程 skills， 小龙虾改执行哪个呢？

猜是没有用的，那就先问问吧。

![](img/3b7b9249ddc3dacb2e803ac3f6a2ec07.png)

so，轻松的玩耍吧

小红书 skills

![](img/c03c2e1c18dbe0ff3c8bd807fcd7a82a.png)

结果：

![](img/456e4a545b489c66fc567d09e5cb5a8d.png)

自定义 skills

![](img/88ed2bb4abf5c05801915ff412df5b12.png)

结果

![](img/0f526ffd89a1e1c54b3a53f45f8df7f3.png)

完整的 openclaw.json 文件

```
{
  &quot;meta&quot;: {
    &quot;lastTouchedVersion&quot;: &quot;2026.2.26&quot;,
    &quot;lastTouchedAt&quot;: &quot;2026-03-07T09:39:00.260Z&quot;
  },
  &quot;wizard&quot;: {
    &quot;lastRunAt&quot;: &quot;2026-03-07T09:39:00.215Z&quot;,
    &quot;lastRunVersion&quot;: &quot;2026.2.26&quot;,
    &quot;lastRunCommand&quot;: &quot;doctor&quot;,
    &quot;lastRunMode&quot;: &quot;local&quot;
  },
  &quot;models&quot;: {
    &quot;mode&quot;: &quot;merge&quot;,
    &quot;providers&quot;: {
      &quot;zhipu&quot;: {
        &quot;baseUrl&quot;: &quot;https://open.bigmodel.cn/api/paas/v4&quot;,
        &quot;apiKey&quot;: &quot;你的apikey&quot;,
        &quot;api&quot;: &quot;openai-completions&quot;,
        &quot;models&quot;: [
          {
            &quot;id&quot;: &quot;glm-5&quot;,
            &quot;name&quot;: &quot;GLM-5&quot;
          },
          {
            &quot;id&quot;: &quot;glm-4.7&quot;,
            &quot;name&quot;: &quot;GLM-4.7&quot;
          },
          {
            &quot;id&quot;: &quot;glm-4.6&quot;,
            &quot;name&quot;: &quot;GLM-4.6&quot;
          },
          {
            &quot;id&quot;: &quot;glm-4.5-air&quot;,
            &quot;name&quot;: &quot;GLM-4.5-Air&quot;
          },
          {
            &quot;id&quot;: &quot;glm-4.5&quot;,
            &quot;name&quot;: &quot;GLM-4.5&quot;
          }
        ]
      }
    }
  },
  &quot;agents&quot;: {
    &quot;defaults&quot;: {
      &quot;model&quot;: {
        &quot;primary&quot;: &quot;zhipu/glm-4.6&quot;
      },
      &quot;workspace&quot;: &quot;/root/.openclaw/workspace&quot;,
      &quot;compaction&quot;: {
        &quot;mode&quot;: &quot;safeguard&quot;
      },
      &quot;maxConcurrent&quot;: 4,
      &quot;subagents&quot;: {
        &quot;maxConcurrent&quot;: 8
      }
    },
    &quot;list&quot;: [
      {
        &quot;id&quot;: &quot;claw-main&quot;,
        &quot;default&quot;: true,
        &quot;name&quot;: &quot;虾管家&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace/claw-main&quot;
      },
      {
        &quot;id&quot;: &quot;gzh-content&quot;,
        &quot;name&quot;: &quot;公众号虾老大&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace/gzh-content&quot;
      },
      {
        &quot;id&quot;: &quot;claw-xhs&quot;,
        &quot;name&quot;: &quot;小红书龙虾&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace/claw-xhs&quot;
      }
    ]
  },
  &quot;tools&quot;: {
    &quot;agentToAgent&quot;: {
      &quot;enabled&quot;: true,
      &quot;allow&quot;: [
        &quot;claw-main&quot;,
        &quot;gzh-content&quot;
      ]
    }
  },
  &quot;bindings&quot;: [
    {
      &quot;agentId&quot;: &quot;claw-main&quot;,
      &quot;match&quot;: {
        &quot;channel&quot;: &quot;feishu&quot;,
        &quot;accountId&quot;: &quot;claw-main&quot;
      }
    },
    {
      &quot;agentId&quot;: &quot;gzh-content&quot;,
      &quot;match&quot;: {
        &quot;channel&quot;: &quot;feishu&quot;,
        &quot;accountId&quot;: &quot;gzh-content&quot;
      }
    },
    {
      &quot;agentId&quot;: &quot;claw-xhs&quot;,
      &quot;match&quot;: {
        &quot;channel&quot;: &quot;feishu&quot;,
        &quot;accountId&quot;: &quot;claw-xhs&quot;
      }
    }
  ],
  &quot;messages&quot;: {
    &quot;ackReactionScope&quot;: &quot;group-mentions&quot;
  },
  &quot;commands&quot;: {
    &quot;native&quot;: &quot;auto&quot;,
    &quot;nativeSkills&quot;: &quot;auto&quot;,
    &quot;restart&quot;: true,
    &quot;ownerDisplay&quot;: &quot;raw&quot;
  },
  &quot;session&quot;: {
    &quot;dmScope&quot;: &quot;per-channel-peer&quot;
  },
  &quot;channels&quot;: {
    &quot;feishu&quot;: {
      &quot;enabled&quot;: true,
      &quot;accounts&quot;: {
        &quot;claw-main&quot;: {
          &quot;appId&quot;: &quot;appid&quot;,
          &quot;appSecret&quot;: &quot;appSecret&quot;
        },
        &quot;gzh-content&quot;: {
          &quot;appId&quot;: &quot;appid&quot;,
          &quot;appSecret&quot;: &quot;appSecret&quot;
        },
        &quot;claw-xhs&quot;: {
          &quot;appId&quot;: &quot;appid&quot;,
          &quot;appSecret&quot;: &quot;appSecret&quot;
        },
        &quot;default&quot;: {
          &quot;dmPolicy&quot;: &quot;open&quot;,
          &quot;groupPolicy&quot;: &quot;open&quot;,
          &quot;allowFrom&quot;: [
            &quot;*&quot;
          ]
        }
      }
    }
  },
  &quot;gateway&quot;: {
    &quot;port&quot;: 18789,
    &quot;mode&quot;: &quot;local&quot;,
    &quot;bind&quot;: &quot;loopback&quot;,
    &quot;controlUi&quot;: {
      &quot;allowedOrigins&quot;: [
        &quot;http://xxxxx:18789&quot; 
      ],
      &quot;allowInsecureAuth&quot;: false,
      &quot;dangerouslyDisableDeviceAuth&quot;: false
    },
    &quot;auth&quot;: {
      &quot;mode&quot;: &quot;token&quot;,
      &quot;token&quot;: &quot;你的token&quot;
    },
    &quot;tailscale&quot;: {
      &quot;mode&quot;: &quot;off&quot;,
      &quot;resetOnExit&quot;: false
    }
  },
  &quot;skills&quot;: {
    &quot;install&quot;: {
      &quot;nodeManager&quot;: &quot;npm&quot;
    }
  },
  &quot;plugins&quot;: {
    &quot;entries&quot;: {
      &quot;feishu&quot;: {
        &quot;enabled&quot;: true
      },
      &quot;qqbot&quot;: {
        &quot;enabled&quot;: true
      },
      &quot;ddingtalk&quot;: {
        &quot;enabled&quot;: true
      },
      &quot;wecom&quot;: {
        &quot;enabled&quot;: true
      },
      &quot;adp-openclaw&quot;: {
        &quot;enabled&quot;: true
      }
    }
  }
}

```

重要的几个模块

| 模块名称 | 作用 |
| --- | --- |
| channels | 所有的聊天 agents 交互通道 |
| bindings | 路由解析，通过 agents 找到对应的通道 |
| tools | agents 之间的交互通信 |
| agents.list | agents 的工作空间 |
| models | AI 模型配置 |

# 六、价值与总结

## 一）总结

**关于部署**

部署的教程也是很多了，找到其中一个适合自己的就是最好的， 官方的讲解也很到位，跟着文档操作吗，部署困难不大，坑比较少。

坑比较多的地方在于小红书 skills，MCP 的连通等地方，一个文件的存储位置有问题，就会卡很长时间。

**真正理解 skills**

小红书 Skill 的本质不是“插件”，是“数字员工”，是一个真正可以 24 小时不间断在帮我干活的员工。他又会很多本领，通过这些多技能的组合拳，完成目标。理解这一点，才能合理设计工作流，而不是把所有功能塞到一个指令里。

**自定义 skills**

不是很难， 想做的每一个步骤拆解开， 分步操作，不会的问给 AI，他总会帮我们解决一些问题，同时还会提高效率。

## 二）价值

**从简单问答到干活的本质改变**

现在的 AI 对话都是在聊天工具中，你问它问题，它给你建议，然后你自己去复制粘贴润色执行。OpenClaw 小龙虾完全不一样，改变了这一点，定义好了它的“手脚”，就能直接操作电脑、运行脚本、读写文件、调用 API。这种从“动口”到“动手”的跨越，才是 OpenClaw 火爆，而不是“聊天机器人”的根本原因。

**一人公司的最佳落地实践**

一人公司不再是纸上谈兵， 而是真正的拥有一个 AI 团体。 你在睡觉，他们各司其职在工作。 每天帮我们准备好需要的素材，记录。甚至已经发布了 N 篇小红书笔记， 公众号文章， 短视频。做好了各种计划，事项提醒。 我们只需付出前期的培养和后期的优化，剩下的也就是一杯咖啡。

**效率上的突飞猛进**

龙虾之前，创作一篇小红书笔记吗从选题到发布至少需要 40 分钟左右。

龙虾之后， 不需要人工干预，下发指令， 10 分钟一份 60 分的笔记完成。

信息化时代， 效率还是排在第一位的。在有限的时间内做更多的事，就是赢家。

# 致谢

感谢破局平台和洋哥， 洋哥提供了一个丰富无比的平台，各路大神们，倾尽全力无私奉献。

感谢这个伟大的时代， 让我们都能在风口处载歌载舞，找到自己的价值港湾。

躬身入局，把手弄脏！ 祝愿大家都能找到自己的破局之路！

我是小青年，下期见～