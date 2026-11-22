安装脚本执行完毕后，屏幕会出现类似这样的提示：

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

接下来进入重点：把 OpenClaw 与飞书打通，并让 AI 能在飞书里正常对话。

# 四、飞书机器人快速接入指南

## 一）先对接大模型

如果你是腾讯云的新用户，通常会弹出领取礼包，名义上有 200 万 token，不过实际能用于文字的只有 100 万。

控制台地址：[https://console.cloud.tencent.com/lkeap/packages](https://console.cloud.tencent.com/lkeap/packages)

[PRE0]

第一步，先生成一份 API Key。

[PRE1]

生成完成后点击“查看”，把 Key 复制下来。

[PRE2]

随后返回服务器的模型管理页面。由于赠送的是腾讯云 DeepSeek 的 token，建议选择模型 2 与模型 3 的组合，把刚才复制的 Key 填入第 3 个位置，然后点击第 4 项“添加”。

[PRE3]

添加后，模型会出现在下方列表，默认处于应用状态。这里笔者使用的是智普的模型，原因在后文说明。

[PRE4]

至此，龙虾的大模型端就配置完毕。

## 二）搭建飞书机器人

### 1、建立飞书应用

打开飞书开发者后台：[https://open.feishu.cn/app?lang=zh-CN](https://open.feishu.cn/app?lang=zh-CN)

创建企业自建应用，填写应用名称、描述和图标，提交后即可创建。

[PRE5]

创建完成后会直接进入应用详情页，此时复制 AppID 与 App Secret。

[PRE6]

回到 OpenClaw 服务器的通道配置，选择飞书，分别填入刚才复制的 ID 和密钥，点击“添加并应用”，界面会出现第 3 步的确认结果。

[PRE7]

到这里，别以为万事大吉了，非也，真正的配置才刚刚开始。

### 2、设置事件与回调

继续在飞书后台完善机器人信息，添加一个机器人，它就是未来与你对话的助手。

[PRE8]

[PRE9]

接着配置飞书的事件订阅与回调地址。

[PRE10]

[PRE11]

⚠️注意：若此时提示“应用未建立长连接”，请排查之前步骤中机器人的 AppID 和 AppSecret 是否填写正确。

搜索并添加“接收消息”事件，确认后保存。

[PRE12]

[PRE13]

关于群组权限，建议直接全部开启，避免后期补救。继续添加事件，点击【消息与群组】，勾选所需权限（笔者只勾选了四项），确认添加。

[PRE14]

[PRE15]

[PRE16]

配置完成后的效果如图所示。

[PRE17]

随后继续配置回调设置。

[PRE18]

[PRE19]

回调方式统一选择长连接接收，无需额外添加回调地址。

### 3、配置权限管理

[PRE20]

权限 JSON 内容从哪里获取？可参考官方文档：[https://docs.openclaw.ai/channels/feishu](https://docs.openclaw.ai/channels/feishu)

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

把上述内容粘贴进去，直接开通权限。

[PRE21]

[PRE22]

[PRE23]

[PRE24]

### 4、发布应用版本

看到黄色提醒时不要犹豫，赶紧发布一个版本，记住：只有发布后，上面的配置才会生效。

[PRE25]

[PRE26]

[PRE27]

审核无需担心，通常秒过。

[PRE28]

发布成功后，来个“大闪现”——重启 OpenClaw，以防万一。

[PRE29]

## 三）验证机器人运行状态

首先查看当前活跃的智能体列表：

openclaw agents list

[PRE30]

再检查飞书与 OpenClaw 的通道连接是否正常：

openclaw channels status --probe

[PRE31]

一切正常，万事俱备。

## 四）开始聊天

在飞书中搜索刚才创建的机器人名称，发起单聊。

[PRE32]

进入聊天窗口后，先随便发条消息试试。

[PRE33]

结果很可能是“出师未捷身先死”，开局直接失败。这很正常，就像蓝牙配对一样，还需要在服务器端完成一次认证。

回到 OpenClaw 服务器首页并登录。

[PRE34]

[PRE35]

登录后输入配对审批命令：`openclaw pairing approve feishu xxxx`，然后回车。

[PRE36]

看到相应提示即表示认证成功。

[PRE37]

回到飞书聊天界面继续对话，你会发现“虾总管”已经开始敲键盘回复了。

[PRE38]

嘿，消息回来了。

[PRE39]

最后再确认一下，当前对话使用的模型是不是我们之前配置的那个。

[PRE40]

至此，通过聊天工具下达指令、AI 大模型联网搜索并返回结果的上半部分就完成了。接下来继续解决下半部分。

# 五、龙虾小红书自动发布实战

## 一）小红书 Skills

### 1、什么是小红书 Skills

Skills 是运行在特定 AI 助手或框架上的功能模块，也可以理解为插件。有了这些“技能”，AI 就具备了执行具体任务的能力。

其核心价值在于自动化与提效。以前需要人工手动完成的繁琐流程，现在可以通过组合不同的 Skills，让 AI 自动串联执行。

在 OpenClaw 服务器页面，可以查看已预装的 Skills。

[PRE41]

点击【获取更多 Skills】，或者直接打开 ClawHub 网站：[https://clawhub.ai/skills?sort=downloads](https://clawhub.ai/skills?sort=downloads)

顶部搜索【xhs】，就会看到与小红书相关的 Skills。此次我们选择排名第一的那个进行安装，毕竟下载量高达 6.6k，用户验证过。

[PRE42]

当然，也可以在服务器命令行中使用 clawhub 搜索：

clawhub search "xhs"

[PRE43]

不过命令行显示不够直观，也不太容易判断哪个才是目标，因此更推荐使用网页端搜索。

### 2、安装步骤

进入 Skill 详情页面，先下载 Skill 安装包。

[PRE44]

下载完成后，在本地解压；也可以直接上传到服务器后再解压，本地解压会更方便一些（mac 系统下载后通常会自动解压）。

[PRE45]

将解压后的文件上传到服务器，注意目标路径是：/root/.openclaw/skills/

[PRE46]

由于这是一个隐藏文件夹，选择文件时别忘了打开“显示隐藏文件”的小眼睛图标。

[PRE47]

接着把整个文件上传到 skills 目录下。

[PRE48]

上传后的效果如图所示。

[PRE49]

重启 OpenClaw 网关，既可以在网页端操作，也可以在服务器命令行执行：

openclaw gateway restart

[PRE50]

验证已安装的 Skills，确认新安装的小红书 Skill 是否生效：

openclaw skills list

[PRE51]

在列表末尾，我们找到了刚才安装的小红书 Skill。

## 二）小红书 MCP

### 1、小红书 MCP 是什么

小红书 MCP 并非单一工具，而是一类遵循“模型上下文协议”（Model Context Protocol，简称 MCP）的服务器程序。它的核心作用是充当智能“翻译官”和“执行者”，在 AI 平台与小红书平台之间搭建一条标准化的沟通通道。

### 2、安装方法

Skill 详情页中其实也有 MCP 安装流程，但笔者实际使用时不太顺手，因此把这部分步骤单独记录下来。

#### 1) 安装 Xvfb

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

[PRE52]

#### 2）安装小红书 MCP

打开项目发布页：[https://github.com/xpzouying/xiaohongshu-mcp/releases](https://github.com/xpzouying/xiaohongshu-mcp/releases) ，下载最新版本。

这里涉及系统架构适配，需要先确认自己的运行环境，执行命令：

hostnamectl

[PRE53]

架构对应关系如下：

x86\_64=amd64

aarch64=arm64

[PRE54]

下载完成后，在服务器上创建对应目录。注意：目录路径必须准确，否则后续排查问题和修改文件会非常麻烦。

刚登录服务器时执行：

mkdir -p ~/xiaohongshu-mcp && cd ~/xiaohongshu-mcp

[PRE55]

千万不要搞错路径！！！

上传整个 tar 压缩包，然后解压。

[PRE56]

在当前目录下解压：

tar xf xiaohongshu-mcp-linux-amd64.tar ./

[PRE57]

解压完成后：

[PRE58]

授予执行权限：

chmod +x xiaohongshu-\*

采用系统开机启动方式启动 MCP：

cat > /etc/systemd/system/xhs-mcp.service << 'EOF'

\[Unit\]