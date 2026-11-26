# OpenClaw + Skills + MCP：零基础打造小红书自动运营系统，效率飙升5倍

> 来源：[https://my.feishu.cn/docx/KRHfdbwlHo5eecx4GSKcZysInKb](https://my.feishu.cn/docx/KRHfdbwlHo5eecx4GSKcZysInKb)

# 一、前言

嗨，各位朋友，很久不见，一见文字如晤面。我是小青年。

> 关于我

> 小青年

> 白天在上市公司担任技术负责人。

> 业余时间钻研 AI 编程提效，做 AI 智能体开发，多次带领团队突围，资深 AI 编程教练。

>

> 认识一下，绝不亏～🫰

## 一）阅读指南

如果你是小白，建议完整阅读，我把掉进去的坑都详细标注了。

如果你已经入门，可直接跳到第三部分，默认你环境已就绪。

如果你是大佬，不吝赐教，助我进步～

## 二）本文能给你带来什么

自己动手搭一只专属小龙虾🦞

构建一套完整的小红书自动化机器人

开发一个只听你话的专属 skill

重点是，这不是普通教程，而是傻瓜式指南，看懂即会，动手即成。

更关键的是，我不仅传授步骤，更想把底层逻辑交给你。授人以鱼不如授人以渔。

相信我，花15分钟读完，你也能当上龙虾养殖户。

# 二、OpenClaw 与小红书全景图

## 一）小龙虾到底是什么

起初，我并未把 OpenClaw（代号：小龙虾）当回事，觉得不过是个新奇玩具。

春节过后，局势骤变，全网刷屏。大街小巷、技术圈子，讨论的都是同一个话题：如何用 OpenClaw 构建自己的7×24小时全能助手。看到它在 GitHub 上星标突破250k，我才感到一阵激动。

![](img/cee87012858d1fe3417b3747c2b757ab.png)

说实话，三周前，刷到满屏 OpenClaw，我只有一个想法：这是炒作，肯定是炒作！

让我改变主意的，是孟健老师用它搭建了16个数字员工，我动摇了……不如试一下？

说干就干，两周前，我亲手部署了一遍。好吧，承认“真香定律”，亲身体验才知道。

![](img/7a0d42100a37a27e256245baa3e8cc5c.png)

**OpenClaw**，中文名“人工智能个人助理”。

简单说，你可以把它想象成一个真正听懂指令并动手执行的AI助手。跟那些只能在聊天窗口里待着的AI不同，它直接运行在你的本地电脑中。

得到你的授权后，它就能像你本人一样操作电脑、读取邮件、查找文件、发送消息、编写代码。你只要下达一句指令，它就能在后台帮你完成任务。由于是你私有的，隐私性更有保障，但同时也要警惕它“好心办坏事”成为黑客攻击目标。

项目仓库：https://github.com/openclaw/openclaw

## 二）我对小龙虾的理解

深入研究后才恍然大悟，原来小丑是我自己。它绝非简单的“聊天+AI”，背后是一个高可用的AI Agent编排引擎。

简单来说，小龙虾的核心组件包括：

**指令端：**通过聊天通讯工具下发指令，接收后再向下传递。

**Agent管理：**通过单个Agent执行指令，或多个Agent协同完成任务。

**AI模型：**结合大模型，根据指令分析并给出答案。

**技能加持：**内置特定能力与技巧，借此功能快速输出结果。

## 三）小龙虾与小红书的结合

言归正传，小龙虾如何与小红书结合？回想一下，我们发布小红书笔记的流程是什么。

寻找对标-确定选题-撰写正文-制作封面-发布笔记。加入小龙虾后，它的位置又在哪里呢。

来看看它的全貌图。

聊天工具下发指令 → agent开始执行 → skill寻找对标 → AI写选题 → AI写正文 → AI制作封面 → MCP发布笔记。

![](img/657c4f8c646770b6fb6a5c4e17b063e2.png)

整个流程由小龙虾统筹协调，全面把控，完成小红书笔记自动发布。这就是本文要拆解的：如何用 OpenClaw 实现小红书高产量发布笔记。

# 三、安装与部署实操

## 一）云端服务安装

### 1、领取云服务器

目前可以用腾讯云免费领取服务器，体验3个月，之后再决定是否购买。

接下来去免费领取部署环境。

前提条件两个：

1. 腾讯云新用户

2. 账户信息已实名认证

活动页面：https://www.codebuddy.cn/promotion/?ref=ci5j8n6bw

右上角登录后，使用微信登录。

![](img/b736f1d1bf081464deabb6cc7f4c4655.png)

往下翻，找到本次目标。

![](img/1dc9e2e743dadb809df0b0355f043e4a.png)

最终就是下载腾讯的开发工具 CodeBuddy。

![](img/408808bc952905cfec5c31cd54cb4b2c.png)

然后无脑安装，最多更改安装路径，安装完成后。

![](img/044543e126bc2d22ee78e58dc27b5864.png)

接着找到活动链接。

![](img/fcedd05ac1abb5bbb2eda21bce58567e.png)

会提示扫码登录。

![](img/59959af11c9bbf3f6934a256f86d1b50.png)

或者直接打开这个链接登录：

https://cloud.tencent.com/login?theme=auth&s_url=https%3A%2F%2Fcloud.tencent.com%2Fopen%2Fauthorize%3Fscope%3Dlogin%26app_id%3D100043485966%26redirect_url%3Dhttps%3A%2F%2Fwww.codebuddy.ai%2Fv2%2Fmarket-baas-server%2Fbaas%2Ftencentcloud%2Fcallback%26state%3DdYRmXJMbS6zsoKW4FGyYrOWmZ8AeK-EP%26lang%3Den

微信扫码后进行授权。

![](img/8f1d9b9f9ff70a4d75fda2f25c6b2ac9.png)

先把红包封面领了，一个不漏。

![](img/453b57d2ef750e6db42ca2fd8164ac6e.png)
![](img/aeb9079a29993b314b1e760149a19935.png)

再点击【去完成】，就会看到0元活动，目前每日限量，需要早点领取，我已经领过了。

![](img/47926dea7bea852d11e0381a6602f122.png)

实际上是0元，如果不是0元就说明不是新用户。购买后，就能看到自己的服务器了。

![](img/f57630712c38d056e75d735d5f74b291.png)

### 2、部署 OpenClaw

来到关键一步，部署 OpenClaw，傻瓜式操作。先重装带有OpenClaw的系统。

![](img/180ecd86212b3f669cb5dc79eff3ffc3.png)

选择【使用应用模板】，模板选第一个：OpenClaw 小龙虾模板。

![](img/00710a3d66a414df7b945cb17785d790.png)

登录凭证【重装后设置】不重要，备份选【无需备份，直接重装】，新服务器里也没什么东西，备份无所谓，然后点击【确认】再【确定】。稍等片刻即可。

![](img/e3e7503cba79baa130594f671e52a7a7.png)

等待服务器图标变成龙虾图标就行。

![](img/a910544ef3117f9898a26d5a777a3489.png)
![](img/3f38708df82e62dff0f60ece8d96745c.png)

就这样，我们顺利“吃到龙虾”，恭喜成为纯正的虾友！撒花～

## 二）Win10本地部署

这部分就不多介绍了，留下一个脚本，可以直接挂在闲鱼上卖。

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

# 四、飞书对接实操指南

![](img/0bee7aab101516ae6878c059a872007e.png)

想要把系统接入飞书，首要任务是把大模型通道打通。如果你还是腾讯云的新注册用户，通常会出现领取弹窗，名额是200万个token，不过按文字来算实际只有100万个可用。

申请地址：https://console.cloud.tencent.com/lkeap/packages

![](img/4912fbd6c7daa17f9a24313e7f17b22e.png)

接下来，先生成一条 API Key。

![](img/aa71af64953f2f2cd651e142912f8dd7.png)

生成完成后，点击“查看”并把 Key 复制下来。

![](img/b40fc924544e9d412a695a92f5b3200b.png)

然后返回服务器的 models 页面。因为此次赠送的是腾讯云的 DeepSeek token，模型端建议采用“2 + 3”的组合：把刚才复制的 Key 填入第 3 个位置，接着点击第 4 项进行添加。

![](img/37eff2e165fa818400fa7f94cb932edf.png)

添加后，模型会出现在下方列表，状态通常显示为“应用中”。这里顺便提一句，我目前使用的是智普的模型，具体原因后文会说明。

至此，大模型（文中称为“龙虾模型”）的配置就已经完成了。

![](img/8af2073d51a6d3379e0f38b8461148e3.png)

第二阶段：配置飞书机器人

### 1、新建应用

打开飞书开放平台（开发者后台）：https://open.feishu.cn/app?lang=zh-CN

创建一个企业自建应用，依次填写应用名称、应用描述和应用图标，完成后提交。

![](img/3b1a936ae64e739d2671023e8a6b6bee.png)

创建成功后会直接进入应用详情页，此时需要复制 AppID 和 App Secret 两个凭证。

![](img/0e98158f80c1aaa5b2c30f858ff6647a.png)

回到龙虾服务器的通道设置，选择飞书渠道，将刚才复制的 ID 和 Secret 分别填入对应栏位，点击“添加并应用”。操作完成后，界面会出现第 3 步的提示结果。

![](img/a8f99e313c40397ce783cb320a225218.png)

到这里，难道就结束了？当然不是，真正的配置才刚刚开始。

### 2、设置事件与回调

继续在飞书后台完善信息，添加一个机器人——它将是未来与你对话的虚拟助手。

![](img/b06d8da68b66f3cd6379cf9024202723.png)

接下来开始配置飞书的事件订阅和回调地址。

![](img/972446621ef81084aa0ad6db754c82e3.png)

![](img/562d8b53d77041d8e03a67e9fa9f0ee4.png)

⚠️特别提醒：如果此时出现“应用未建立长连接”的报错，请回头核对之前填写的机器人 AppID 和 App Secret 是否正确。

搜索并添加“接收消息”事件，选中后确认提交。

![](img/e0a7ba4ef258dc1ce2139e74192a1726.png)

![](img/f230e9dac1a9d936f9a095c698bc45d6.png)

关于群组权限，建议直接全部开启，免得后期再返工。继续添加事件，点击【消息与群组】模块，开通相应权限（这里可以全部勾选，我个人只勾选了四个），最后确认添加。

![](img/3fb4a4c34ff9fea19a24bf5aed1bb824.png)

![](img/898f54f058ed76f3635cbcc065e6bb5d.png)

![](img/21fbbdf7c2666e32493bc1795dc4f01d.png)

配置完成后的界面效果如下：

![](img/9bdc438920d7f177321fa5b21fd79a0f.png)

接着设置回调方式。统一选择“长连接接收回调”，无需手动添加回调地址。

![](img/c8cff791cf3a66134aada351b64ffb6c.png)

![](img/2445cd988bdae009bd9efdd0d04fd1c1.png)

### 3、开通权限管理

![](img/f2f89d558885ac31d13e07cc4905d2ca.png)

如果不确定要填写什么内容，建议多查阅官方说明文档：https://docs.openclaw.ai/channels/feishu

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

把内容贴进去，即刻开通权限

![](img/82fa8d9f6d95eda89ebaff7f11eb6d2a.png)

![](img/46bbb635279e322a260f0c41506e2bc6.png)

![](img/6984eed1070951f1913c4b45c84bb934.png)

![](img/1ceb2a602179c757905d5aa1bc0672d5.png)

### 4、部署新版

看到刺眼的黄色提示，心里挺别扭的，赶紧打包发个新版。记住，只有发布并完成相应配置，这些设置才会真正生效～

![](img/dc40a6662ee2bab74efa58aba7ce5628.png)

![](img/e7ed3844d22adcd641a3c0153e492273.png)

![](img/02698766107eb0c20b6c46729827b811.png)

审核不用担心，很快就能过。

![](img/eea805ab6f12959182771b2e04187167.png)

发布完成，大功告成。

直接释放大招，无需问为什么，重启 OpenClaw，防止意外发生。

![](img/1c9251b031416d5de40af14bd000be86.png)

## 三）确认机器人运行状态

先看看当前都有哪些 agents 正在活跃

```
openclaw agents list
```

![](img/512e7be1f422578865c51494fc0e54d6.png)

接着，确认飞书和小龙虾的通道连接是否正常

```
openclaw channels status --probe
```

![](img/2c8764c346ba66d4e54c369501ea716e.png)

全部正常，运行稳定。

## 四）开始聊天

进入私聊，搜索刚才配置的机器人名称

![](img/ee3ace6f84838ab232d9c8acb6625212.png)

点进去后，先看一眼

![](img/3500315bac4b821caa3b3bd83e3f09fa.png)

开局就栽了，直接落地成盒，吃个大亏。这是什么情况？这其实跟蓝牙设备配对类似，还需要在服务器端完成认证。

回到服务器首页，登录进入

![](img/1478da753bfbf769db2a2bd073eb5f36.png)

![](img/5b7b116d449529b68beee9aec5304f9f.png)

直接登录，输入之前的鉴权指令 openclaw pairing approve feishu xxxx，回车确认

![](img/ef9585191cbe102736cc74acb4f4ca5e.png)

出现这个内容就表示成功了

![](img/0bf7a5942b2433322960c1b920f5fb12.png)

回到飞书对话界面，继续，哇塞，虾总管开始输入了

![](img/029a892a3c01039ef35d77698549e9b4.png)

嘿，有回复了

![](img/de5bbb46b1337687304e0c4bc9c1d23f.png)

最后核对一下用的模型是不是我们设置的

![](img/140eb89873853f2bde6204f8db4a7ec6.png)

到这里，上半部分就搞定了：通过聊天工具发送指令，利用 AI 大模型检索，给出答案。接下来解决下半部分。

# 五、龙虾自动发布实操

## 一）小红书技能

### 1、小红书技能是什么

运行在特定 AI 助手或框架上的功能模块或插件。有了这些“技能”，AI 就具备了执行具体任务的能力。

核心目标是实现自动化、提升效率。过去需要人工手动完成的一连串繁琐步骤，现在可以通过组合不同的“技能”，让 AI 自动串联执行。

在我们的服务器页面里，可以看到预装的 skills

![](img/f9589522a0bd13df68e30c8f99dd4533.png)

点击【获取更多 skills】，或者直接访问 ClawHub 网站：https://clawhub.ai/skills?sort=downloads

在顶部搜索【xhs】，就能看到与小红书相关的 skills，这次我们选第一个来安装，因为它排在第一位，下载量高达 6.6k。

![](img/f277378f0dbe4e9afaaa871f35a695b1.png)

也可以在服务器内使用 clawhub 命令进行搜索

```
clawhub search &quot;xhs&quot;
```

![](img/26a3cfce2378aad8c6b68f472a4b2025.png)

不过命令行界面不够直观，也不太确定哪个才是目标，因此还是推荐使用网页端搜索。

### 2、怎么安装

点击详情，进入详情介绍页面，先下载 skill 包

![](img/4a9aec0d6cef782beda3cdbea690130d.png)

下载完成后，可以在本地解压，也可以直接上传到服务器再解压，本地解压更方便（mac 下载后通常会自动解压）。

![](img/00936d35a313b28a74d919790b9aefdc.png)

上传到服务器时，注意路径为：/root/.openclaw/skills/

由于这是一个隐藏文件夹，选择文件时需要打开“显示隐藏文件”的选项。

![](img/7d6029031783fc7afd27b93318e6a4a9.png)

接着将整个文件上传到 skills 目录下，

![](img/f1f35aad9be9efbf3a74ad710e8bfec3.png)

结果如下所示

![](img/359068eb5fce77f66033ad01e300694c.png)

重启 openclaw 网关，可以直接在网页端操作，也可以在服务器命令行执行

```
openclaw gateway restart
```

![](img/67bc35f2d5565276d21bbadf4b4efd00.png)

验证一下已安装的 skills，确认新安装的小红书 skill 是否生效

```
openclaw skills list
```

![](img/fa3beea8c80d79c003154e77bd1a04cd.png)

最后我们找到了刚才安装的小红书 skill。

## 二）小红书 MCP

### 1、小红书 MCP 定义

小红书 MCP 并非单一工具，而是一类遵循“模型上下文协议”（Model Context Protocol，简称 MCP）的服务器程序。它的核心作用是充当智能“翻译官”和“执行者”，在 AI 平台与小红书平台之间搭建一条标准化的沟通通道。

### 2、安装方法

其实 skill 详情页里有 mcp 安装流程，但我使用起来不太顺手，所以把这部分内容也记录下来。

#### 1) Xvfb

Xvfb 是一个虚拟显示器工具，其实可以不用，但 skills 依赖它，直接安装即可。

先查看关于 xvfb 的信息

```
# 检查是否安装了 xvfb
which Xvfb

# 如果没有安装，安装它
# CentOS/RHEL/OpenCloudOS:
sudo yum install xorg-x11-server-Xvfb -y
```

安装完成后，配置系统开机自启，不建议手动启动，否则每次都要手动操作。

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

接着执行启动

```
sudo systemctl daemon-reload &amp;&amp; sudo systemctl enable xvfb &amp;&amp; sudo systemctl start xvfb
```

检查运行状态

```
ps -ef | grep Xvfb
```

![](img/d3bd726f9f750927050d9fbdb7e3fee9.png)

#### 2）安装小红书 mcp

打开项目地址：https://github.com/xpzouying/xiaohongshu-mcp/releases ，下载最新版本。

这里涉及适配问题，需要根据自己的系统环境选择，执行命令

```
hostnamectl
```

![](img/27d2b2c8d36b73947c305d02d4fc8f28.png)

> x86_64=amd64

> aarch64=arm64

![](img/01a76052cf218eeabe2563cc3293e112.png)

下载完成后，创建对应的文件目录

注意：目录必须创建正确，不能随意更改，否则后续排查问题和修改文件会非常麻烦。

在刚登录服务器时执行

```
mkdir -p ~/xiaohongshu-mcp &amp;&amp; cd ~/xiaohongshu-mcp
```

![](img/fbd98a0020324b58c7c7327be15f9722.png)

千万不要搞错！！！

上传整个 tar 文件，然后解压

![](img/dd8ff3d754c8d5174a6239182f3453c8.png)

在当前目录解压

```
tar xf xiaohongshu-mcp-linux-amd64.tar ./
```

![](img/31c69af19e91ab08c3551417e7e80b4f.png)

解压完成后

![](img/9ef6c80314c5767276007d2417f9c29a.png)

授权访问

```
chmod +x xiaohongshu-*
```

启动 MCP，同样采用系统开机自启方式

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

查看运行状态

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

这一步我走了不少弯路，卡了两天。最后无奈选择了最笨重的登录方式。mcp 提供了三种登录方式，

第一种：快捷扫码（get_login_qrcode）。直接用手机扫码登录，但我没成功。

第二种：截图扫码（登录工具 + Xvfb 截屏）。我也尝试过了，截取了小红书首页的登录二维码，但也没成功。

第三种：手动存储 cookie。最终，我用这种方式解决了登录问题，事实上，最笨的方法往往能解决最棘手的问题。

**先获取小红书 cookie**

在 PC 端登录小红书，按下 F12，获取 cookie 信息，一定要完整复制。

![](img/482599f2eea545d800f38c2bb156b491.png)

重点来了，cookie 的存储位置非常关键，位置不对就会一直提示未登录，所以文件位置至关重要。

转换脚本，把 xxx 替换成 cookie 字符串。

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

配置完成后，重启 mcp，并验证登录状态：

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

打通成果

![](img/265b30dc6cbb67f18e52f56b5baf48e3.png)

OpenClaw 已经与小红书实现互通，这意味着你可以直接在平台上发布笔记、发送评论等操作。

**API 信息配置**

最后一步，要配置用于生成笔记标题、正文以及封面图的接口信息。我们选用智普 AI 大模型和腾讯混元的密钥（这两项设置非常简单，这里就不展开细说了）。

为了更灵活，配置文件也设计成可动态调整的形式。

```
cd /root/.openclaw/skills/xhs-1/scripts/ 

vim config.sh
```

填写以下内容，并替换成你自己的密钥。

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

让配置文件生效。

```
source config.sh
```

#### 4）启动自动发布流程

在正式发布笔记之前，最稳妥的方式是先检查系统状态，或者直接让 OpenClaw 进行自检。

执行命令

```
sh /root/.openclaw/skills/xhs-1/check_env.sh 
```

![](img/f862d5a67acb262fae3442a788d72e92.png)

确认各项状态全部正常后，即可开始发布。

```
@机器人名称，用skill方式创作一篇关于&quot;东北方言&quot;的互动笔记。可以自己决定选题和正文图片等，尽可能避开询问我
```

![](img/79999e928115634340f4b939030bac09.png)

之所以要加上「尽量避免向我提问」，是因为这个技能本质上是一场交互式对话发布：每一步都需要你手动确认才会继续。若想实现全自动化，就不可能一步步地回复确认了。

交互确认环节

![](img/1e78fa6832dbfbc8c49a9c514adddba0.png)

![](img/e4e3bc4a8a73179e7adcc59bed3f24a0.png)

![](img/7713d070540f6560c90536bacce5dfaa.png)

![](img/9df35f1129447c8554774a552bc44fee.png)

![](img/40b4534a707c5c176393c01b9544812c.png)

流程看起来稍微繁琐，但换来的是高质量的笔记。

3 到 5 分钟后，你的笔记就能出现在小红书上了。

![](img/8b4457b70fc70df9e3a9e48279ff8211.png)

发出的笔记会直接以“已发布”状态出现，而不是单独的草稿——这是我自己设置的权限。至于草稿功能，还没有深入研究过。

爽不爽？这一整套流程终于跑通了。表面上看很简单，实际操作起来还是有一定难度的。

会有朋友说，何必这么麻烦，直接让 OpenClaw 搞定不就行了？

说实话，直接用确实很丝滑，但一旦出问题，你得亲自修复；而且如果你想开发自己的技能，后续也会更加困难。

开头已经说过，这不是普通教程，而是要定制一个专属于你的机器人。因此，我们需要开发一套真正“听懂你话”的自定义技能。

## 三）打造专属小红书技能

### 1、自定义技能文件

先来看看刚才安装的技能文件里都包含哪些内容。

![](img/e34169afe5930a6d6413e64ece9c003b.png)

核心文件解析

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

制作自己的技能时，可以修改 references 目录下的文件，以及 scripts 目录下的内容。

比如我在 generate.sh 中做了改动，自定义了图片生成提示词，配合“照葫芦画瓢”和 AI 的加持，脚本和指南就算完成了。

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

修改完成，这是我重新整理后的版本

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

等基础环境搭建妥当，就能着手调用这些脚本，跑通自动化流程了。

### 2、部署小红书自动化机器人

先确认小红书龙虾的工作区是否存在

![](img/388b6e505eba5b0d3143532b11090b02.png)

结果显示，claw-xhs 工作区并未出现。之前测试时倒是有过，重启后可能自动加载，索性不纠结这个细节，直接手动新建一个即可。

![](img/2370987b7667592b8a568ca85c729333.png)

记得，新建的路径必须跟之前配置的小红书龙虾空间路径保持一致。

接着，要分别新建三个 Markdown 文件：

![](img/d7daea6abd8282f6c56918d7a22939f9.png)

| 文件名 | 主要功能 | 是否必选 | 大白话解释 |

| --- | --- | --- | --- |

| SOUL.md | 构建 AI“灵魂底座”：设定智能体核心身份、性格属性、语调基调、价值准则及行为禁区 | 必填 | 告诉 AI 自己的身份，比如“你是个犀利的产品经理”或“你是专业写作助手” |

| AGENTS.md | 拟定 AI“工作手册”：明确工作流程、记忆管理规范、安全权限边界，以及群聊中的行为规范等 | 非必填 | 指导 AI 如何开展工作，例如“会话启动时自动读取哪些文件”、“关键信息该如何存档” |

| USER.md | 建立“用户画像”：记录使用者的背景、偏好、常用工具或特定诉求，让 AI 能提供更个性化的服务 | 建议填写 | 让 AI 明白“我在为谁服务”，更好地契合你的使用习惯 |

基于上述三个文件的功能与定位，简单梳理如下：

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

title: "小红书自动化正文示例"

date: YYYY-MM-DD

cover: share/xhs/YYYY-MM-DD-封面图.jpg

## 发布正文

下面是小红书正文示例，段落分明，配合表情符号，并加入互动引导语。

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

配置完成后，新疑问浮现：既有之前的小红书 skills，又有我们自定义的流程 skills，小龙虾到底该执行哪一个？

与其瞎猜，不如直接询问。

![](img/3b7b9249ddc3dacb2e803ac3f6a2ec07.png)

那就尽情尝试吧。

关于小红书 skills：

![](img/c03c2e1c18dbe0ff3c8bd807fcd7a82a.png)

运行结果：

![](img/456e4a545b489c66fc567d09e5cb5a8d.png)

关于自定义 skills：

![](img/88ed2bb4abf5c05801915ff412df5b12.png)

运行结果：

![](img/0f526ffd89a1e1c54b3a53f45f8df7f3.png)

完整的 openclaw.json 配置文件：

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

关键模块一览

| 模块 | 功能说明 |
| --- | --- |
| channels | 所有对话代理的交互渠道 |
| bindings | 路由解析，根据代理定位匹配通道 |
| tools | 代理之间的协作通信 |
| agents.list | 代理的操作空间 |
| models | AI 模型的参数设置 |

# 六、核心收获与总结

## 一）整体回顾

### 部署建议

安装指南网上有很多，挑一个适合自己的即可。官方文档讲得很清楚，照着步骤来，部署并不算难，踩坑的情况也不多。

真正容易卡壳的，是小红书技能模块和 MCP 的网络连通。哪怕只是一个文件的保存路径不对，也可能让你停滞很久。

### 技能的本质

小红书 Skill 不应被简单理解为“插件”，它更像是一位“数字员工”，能够全天候不间断地为你工作。它掌握多种本领，通过不同技能的组合拳来达成目标。只有看清这一点，你才能科学地设计工作流，而不是试图把所有功能都堆进一条指令里。

### 如何自定义技能

其实并不复杂。把你想完成的任务拆成若干步骤，逐步执行；遇到不会的，直接向 AI 请教，它通常能提供解决思路，还能帮你提升效率。

## 二）核心价值

### 从“聊天”到“执行”的根本转变

现在的 AI 对话大多停留在聊天工具里：你提问题，它给建议，然后你还要自己复制、润色、执行。OpenClaw 小龙虾走的是另一条路——先把它的“手脚”定义好，之后它就能直接操控电脑、运行脚本、读写文件、调用 API。从“动口”到“动手”的飞跃，才是 OpenClaw 受到追捧的真正原因，而非仅仅是一个聊天机器人。

### 个人工作室的理想落地方案

“一人公司”不再只是概念，而是可以拥有一支 AI 团队的现实。你入睡时，它们各司其职、继续工作：每天为你备好素材、做好记录，甚至已经发布了多篇小红书笔记、公众号文章和短视频，完成各类计划与提醒。你只需投入前期培养和后期优化，之后就能轻松得像喝杯咖啡一样。

### 效率的质变

使用小龙虾之前，一篇小红书笔记从选题到发布，至少需要四十分钟左右。

使用之后，无需人工干预，下达指令后，十分钟就能产出一份六十分的笔记。

在信息化时代，效率始终是第一位的。在有限的时间里做更多的事情，才是真正的赢家。

### 致谢

特别感谢破局平台和洋哥，洋哥搭建了一个资源极其丰富的平台，各位大神无私分享、全力贡献。

也要感谢这个伟大的时代，让我们都能在风口处扬眉吐息，找到属于自己的价值所在。

亲身体验，弄脏双手！祝愿每个人都能找到自己的突围之路！

我是小青年，下期见～