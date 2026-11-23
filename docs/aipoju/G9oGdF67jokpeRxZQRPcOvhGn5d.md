# Windows 安装 OpenClaw 万字保姆教程：用 WSL2 隔离，安全感直接拉满

> 来源：[https://qnc80j2zlx.feishu.cn/docx/G9oGdF67jokpeRxZQRPcOvhGn5d](https://qnc80j2zlx.feishu.cn/docx/G9oGdF67jokpeRxZQRPcOvhGn5d)

> 大家好，我是嘟嘟，前 12 年程序员，现在创业 AI 赛道。

> 最近我一直在研究一件事：怎么让普通 Windows 用户，也能更安心地把小龙虾（OpenClaw）跑起来。

>

> 所以这次我认认真真设计了一套方案。

> 它不是直接原生安装，也不是简单开个共享目录，而是把OpenClaw 完整放进 WSL2 的 Linux 环境里运行，同时关闭对 Windows 磁盘的默认挂载，并且不给 root 权限。

>

> 这样做的结果是：AI 默认碰不到宿主机硬盘，也没能力自己重新挂载 Windows 分区。

>

> 你仍然可以在 Windows 外部访问 WSL2 里的文件、手动把结果拷出来，但 OpenClaw 本身始终被限制在隔离环境里。

>

> 如果你既想在 Windows 上用 OpenClaw，又最在意文件安全，我觉得这就是目前更稳的一套方案。

如果有一天，你让 AI 帮你处理文件，结果它一脚踩进 C: 盘，把桌面、文档、下载里的东西一起带走，你心不心梗？

很多人看到这里会说：“没那么夸张吧？”

还真不是危言耸听。

因为只要工具有文件访问权限，脚本、Skill、自动化流程又越来越复杂，用户真正担心的从来不是“能不能装上”，而是：

**装上之后，边界在哪里？**

说人话就是：

**他们要的不是能跑，而是可控。**

这也是为什么，今天我要讲的主角不是“Windows 原生安装 OpenClaw”，而是：

Windows + WSL2 + 安全隔离。

![](img/73dddead9f7f13fea69837f72d64524e.png)

## 为什么我不太建议你直接原生安装

先说清楚：

不是 Windows 原生安装不能用。

而是如果你后面准备继续玩：

+   Skill

+   bash 脚本

+   Python 工具

+   自动化流程

+   定时任务

+   各种 CLI 小玩意

那你很快就会发现，很多生态天然更偏 Linux。

而且更关键的是，原生安装虽然省了一步，但它离你的 Windows 文件系统也更近。

你桌面、下载、文档、项目目录，很多都天然和它处在同一个大环境里。

这时候，一旦用户问你一句：

“万一以后某个 Skill 跑偏了，会不会把我电脑里的东西删了？”

你很难用一句轻飘飘的“应该不会”让人放心。

## WSL2 解决的，不只是“方便”，还有“边界”

你可以把 WSL2 理解成：

Windows 里的一个轻量级 Linux 小房间。

OpenClaw、Node.js、各种 Skill、bash 脚本，都可以在这个小房间里跑。

只要你把工作区放在 WSL2 自己的 Linux 文件系统里，比如：

```
/home/你的用户名/
```

那大部分日常操作，影响的就只是这个 Linux 小房间，而不是你的整个 Windows 系统。

这就是它的第一层价值：

**生态更顺。**

因为很多 OpenClaw Skill 默认假设你有这些东西：

+   bash

+   curl

+   grep

+   python3

+   chmod

+   shell 脚本

这些在 WSL2 里都很自然。

第二层价值，是安全感。

WSL2 至少先帮你把运行环境分了一层。

金句先放这儿：

**不是 WSL2 天生绝对安全，而是它**更容易做出“默认隔离、最小暴露”的环境。

![](img/6e03df125d4ef64611ade59a6b00290b.png)

## 先做个最关键的对比：原生安装 vs WSL2 安装

很多人一看到 WSL2，就觉得“是不是太复杂了”。

别急，我们先不谈命令，先谈结果。

### 如果直接原生安装 OpenClaw

你会得到这些优点：

+   上手快

+   步骤少

+   很适合“先装上试试”

但代价也很明显：

+   后续很多 Skill 生态不如 Linux 顺手

+   shell 脚本、bash 工具链兼容性更麻烦

+   心理上离 Windows 主文件系统更近

+   团队用户更容易担心“误删本机文件”

### 如果装进 WSL2

前面会多走两步：

+   先装 WSL2

+   再装 Ubuntu

但换来的东西也很实在：

+   Linux 生态更顺

+   后续折腾 Skill 更舒服

+   运行环境更容易隔离

+   更适合做“默认安全”的推广方案

所以这不是“哪个绝对更高级”的问题。

而是：

> 原生安装适合快速试用，WSL2 安装适合长期使用。

## 但别神话 WSL2：默认情况下，它还是能看到你的 Windows 盘

这里有个坑，很多人容易忽略。

WSL2 默认会把 Windows 的磁盘挂载进 Linux 里，常见就是：

```
/mnt/c
/mnt/d
/mnt/e
```

这意味着什么？

意味着如果你什么都不配置，虽然 OpenClaw 跑在 WSL2 里，但它理论上还是有机会访问到：

+   C: 盘

+   D: 盘

+   你的桌面

+   你的下载目录

+   你的项目文件

所以如果你真的在意安全，只装 WSL2 还不够，关键是要把默认挂载关掉。

## 这套安全方案的核心思路

我推荐你这样设计：

### 第一步：OpenClaw 全部跑在 WSL2 的 Linux 文件系统里

例如：

```
/home/dudumd/.openclaw
/home/dudumd/workspace
```

### 第二步：关闭 WSL2 对 Windows 磁盘的自动挂载

也就是让它默认看不到 /mnt/c、/mnt/d。

### 第三步：用普通用户运行 OpenClaw，彻底锁死权限

避免 root 用户下被重新挂载 Windows 磁盘。详见后面的章节。

### 第四步：文件交换通过 \\wsl$\ 从 Windows 侧访问

不需要挂载任何东西，Windows 资源管理器直接输入 \\wsl$\Ubuntu\ 就能访问 WSL2 里的文件。详见后面的章节。

这套方案的妙处在于：WSL2 里的程序出不去，但你从 Windows 随时进得来。

## 实际安装步骤：从 Windows 到 OpenClaw

下面这部分，按顺序来就行。

### 在 Windows 里安装 WSL2

打开 **管理员 PowerShell**，执行：

```
wsl --install
```

如果系统提示重启，就重启。

[更](https://blog.csdn.net/weixin_44818765/article/details/157736533)多详细关于wsl安装的参考这篇

https://blog.csdn.net/weixin_44818765/article/details/157736533

装完后，系统通常会带一个 Ubuntu。

你可以使用命令进入，输入CMD+R，弹出窗口后输入CMD，就打开命令行窗口了。

然后执行一下命令就进入Ubuntu系统了。

```
wsl -d Ubuntu
```

![](img/acf4f117dd56aafa1ec977e4ac3c38c4.png)

或者在搜索窗口搜 ubuntu也行。

![](img/9b2c3c2f579592d0fed43100d46ddf53.png)

第一次打开 Ubuntu 时，会让你创建：

+   Linux 用户名

+   Linux 密码

记好就行。

### 先更新 Ubuntu

进入 Ubuntu 后执行：

```
sudo apt update &amp;&amp; sudo apt upgrade -y
```

![](img/47b71a97422f64f490527608b7b55f6d.png)

### 安装 Node.js 22+

OpenClaw 需要 Node 22 或更高版本。

推荐直接这样装：

```
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
```

装完检查：

```
node -v
npm -v
```

如果能看到版本号，就说明装好了。

### 国内用户先切 npm 镜像

如果你在国内，这一步很值。

```
npm config set registry https://registry.npmmirror.com
npm config get registry
```

如果输出的是：https://registry.npmmirror.com

就对了。

### 安装 OpenClaw

```
npm install -g openclaw@latest
openclaw --version
```

如果能看到版本号，就说明装好了。

### 首次初始化

```
openclaw onboard
```

#### **6.1 告知风险**

![](img/0a80bf204a2e27013f56d30c9b689504.png)

#### 6.2 引导面板模式：选择“快速开始”​

![](img/19e963a7bdfa17a7a879e56a442dae8b.png)

#### **6.3 设置 AI 模型**

选择 AI 提供商：这里我们选择 MiniMax。

![](img/286e4798ed347e85890bd397077c755e.png)

这里选择M2.5然后输入API Key

![](img/af1a8125f7ea1ad88f101bad5a205104.png)

选择默认模型：​

![](img/3f08c00fe2155d8b532d4753adb5eff5.png)

#### 6.4 配置与 OpenClaw 通信的渠道

![](img/0e4b91dd41b86ad9b0278bb89d958856.png)

#### **6.5 搜索这个也先跳过**

![](img/f7d5fc5327b1d214953e6937ffc8d64d.png)

#### **6.6 配置 Skills**

Skills 也先跳过，后续可通过 Web UI 界面配置：​

![](img/607cbf5a2e09f587445d363173b905bd.png)

#### **6.7 配置 Hooks**

Hooks 我们暂不需要配置。使用上下箭头选择 Skip for now，按下 空格键 选中，然后回车。

![](img/74b99b95f35cca6f410c5f2f29128328.png)

此时开始自动安装 Gateway 服务：​

![](img/972a66e9f5ffe2e0ac14e73d630ee608.png)

稍等片刻，Gateway 服务安装完成，开始选择启动机器人的方式：​

![](img/7a7e32b6684711422e912a9178f7d2f9.png)

然后基础配置就好了，就会弹出一个页面。

到这里，OpenClaw 基础上就已经跑起来了，接下来接入飞书。

###  接入飞书

现在我们先来接入下飞书通道。

#### **7.1 创建飞书应用**

[使用自己的飞书账号登录飞书开放平台](https://open.feishu.cn/app?lang=zh-CN)（https://open.feishu.cn/app?lang=zh-CN）。进行平台之后，点“企业自建应用”页签，然后点击“创建企业自建应用”。

![](img/e45236e65408dde23af654478bb7bd66.png)

![](img/dba342f133c54658b7694f937ec825e8.png)

#### **7.2 添加应用能力**

点击左**侧添加应用能**力菜单，在“按能力能力添加”页签，选择机器人，点击“添加”。

![](img/946a22f1da2b4104dde95f0ced2bbc34.png)

#### **7.3 获取凭证信息**

点击左侧导航栏点“凭据与基础信息”，在页面找到 AppID 和 AppSecret，复制并保存到自己的私密文件内。

![](img/8c984ae21a5622b154fa9ccbf7e33bde.png)

这2个值，一会要用到。

#### **7.4 安装飞书渠道插件**

我们回到WSL2这边的环境，新版 OpenClaw 飞书插件已经随主包内置。

如果

```
 openclaw plugins list
```

已经能看到 Feishu，就不要再执行下面命令

```
openclaw plugins install @openclaw/feishu
```

如果没有，再执行。

![](img/c8468fc7ebcdc2493a4b5535000a535b.png)

#### **7.5 添加飞书渠道（会让你填 **App ID / App Secret）

```
openclaw channels add
```

会弹出让你选择渠道，我们选择飞书

然后会让你输入App ID 和 App Secet，这里就把我们刚才复制的这2个属性贴入。

![](img/68884e701cf9b9dbe557c4e087430670.png)

这里搞定后，就回到飞书控制台继续设置。

#### **7.6 权限管理**

复制下面文档

```
{
  &quot;scopes&quot;: {
    &quot;tenant&quot;: [
      &quot;aily:file:read&quot;,
      &quot;aily:file:write&quot;,
      &quot;application:application.app_message_stats.overview:readonly&quot;,
      &quot;application:application:self_manage&quot;,
      &quot;application:bot.menu:write&quot;,
      &quot;bitable:app&quot;,
      &quot;bitable:app:readonly&quot;,
      &quot;cardkit:card:write&quot;,
      &quot;contact:contact.base:readonly&quot;,
      &quot;contact:user.employee_id:readonly&quot;,
      &quot;corehr:file:download&quot;,
      &quot;docs:doc&quot;,
      &quot;docs:doc:readonly&quot;,
      &quot;docs:document.comment:create&quot;,
      &quot;docs:document.comment:read&quot;,
      &quot;docs:document.comment:update&quot;,
      &quot;docs:document.content:read&quot;,
      &quot;docs:document:export&quot;,
      &quot;docs:document:import&quot;,
      &quot;docx:document&quot;,
      &quot;docx:document.block:convert&quot;,
      &quot;docx:document:create&quot;,
      &quot;docx:document:readonly&quot;,
      &quot;docx:document:write_only&quot;,
      &quot;drive:drive&quot;,
      &quot;drive:drive:readonly&quot;,
      &quot;event:ip_list&quot;,
      &quot;im:chat&quot;,
      &quot;im:chat.access_event.bot_p2p_chat:read&quot;,
      &quot;im:chat.members:bot_access&quot;,
      &quot;im:message&quot;,
      &quot;im:message.group_at_msg:readonly&quot;,
      &quot;im:message.group_msg&quot;,
      &quot;im:message.p2p_msg:readonly&quot;,
      &quot;im:message:readonly&quot;,
      &quot;im:message:send_as_bot&quot;,
      &quot;im:resource&quot;,
      &quot;sheets:spreadsheet&quot;,
      &quot;wiki:wiki&quot;,
      &quot;wiki:wiki:readonly&quot;
    ],
    &quot;user&quot;: [
      &quot;aily:file:read&quot;,
      &quot;aily:file:write&quot;,
      &quot;im:chat.access_event.bot_p2p_chat:read&quot;
    ]
  }
}
```

在飞书开发平台左侧的权限管理下贴进去。

![](img/c8713677d11ca12a2b8c1062e792b111.png)

#### **7.7 事件和回调**

左侧导航栏点“事件与回调”，在“**事件配**置”页签里，选择订阅方式为“使用 长连接 接收事件”，保存。

![](img/875ef780ffa33191d3e0261119992fff.png)

**当前页签下，点击**“添加事件”，搜索并添加接收消息（必选），其他按需选，回调配置选择"使用长连接接收回调"，把飞书建议的权限全加上。

![](img/0043399a3e7243da8cbf375964e0aef4.png)

输入 接收消息，然后确定。

![](img/9d0e2e430ca6e67c2088da476f02c1fe.png)

然后回调配置也是一样，设置下长链接就行。

![](img/1ee9ff6a9afa9a92f535fc96b28c692b.png)

#### **7.8 发布应用版本**

**

到此都配置**好了，就可以发布了，点击左侧菜单 版本管理与发布

![](img/3db755b611ea08d32c95edb6e1b5d28d.png)

发布后，你再飞书里面可以看到一个消息，打开就让你审核

![](img/007b64f1f9bc0254a4953f0d7cd4ca26.png)

![](img/603c4842ff6c3b530ddf82817287f1ce.png)

![](img/2a51e9185395c28ec32e69d01af4901d.png)

审核过了就可以用了，在飞书消息那边，点击最新的 打开应用，就弹出你的机器人聊天了。

![](img/e95e961c0ac9bcc007e6355880a6853e.png)

#### **7.9 配对授权**

连上后，你在飞书里给机器人发消息，首次会走配对：

![](img/c5aff2d485ac16d1bd814f8846d107b1.png)

我们要复制最后一行：openclaw pairing approve feishu CR99BNHU

然后去终端那边粘贴这行，这样才算授权通过。

![](img/e1632deda9bc23ca32a6ac5838615380.png)

最后重启下网关 openclaw gateway就行了。

最后验证下再给你的小龙虾发条消息，有回复就没错

![](img/142dc6720936d2ab1a0d9ab4a4a29b3f.png)

好了，到此飞书打通小龙虾也搞定了，下面开始做最重要的安全隔离。

## 关键一步：把 Windows 磁盘默认隔离掉

这一步才是整篇文章真正的灵魂。

目前初始状态下，双向互通的，就是Windows可以直接访问WSL2，而WSL2也可以访问Windows。

![](img/25e6766ce3cb909bc8862904f8bfcb03.png)

那这样风险有点高，万一WSL2下的小龙虾乱来，偷偷进入window的C盘搞破坏，那还得了。

使用命令可以看出来。

```
LS /mnt
```

![](img/394c9f3c2992d9fe6d397ac20f26b7ee.png)

上面就是默认有挂载的，所以还是有风险。所以，要解决掉这个风险。

那我们要做的，就是关闭WSL2可以访问Windows这一层，这样不就做到了完全隔离了吗，太强了！

在 WSL2 里执行：

```
cat &gt;&gt; /etc/wsl.conf &lt;&lt; &#x27;EOF&#x27;

[automount]

enabled = false

EOF
```

上面这个命令大家运行有问题的话，有个更简单的

我们直接用下面命令在window窗口输入就行了

```
\\wsl$\Ubuntu\etc
```

这个命令可以让我们直接在widnow下面访问到WSL2里面的目录，非常好用，文件复制过去都支持。

![](img/95fe62308429eb058265a3962b6529cd.png)

直接右键文本编辑下，新增输入下面这样就行。

![](img/1401516758e1c1daeddc5ba994a297b2.png)

你的 wsl.conf 可能已经有 [boot] 段，不要替换它，在后面**追加**新的配置段。最终文件应该长这样：

```
[boot]
systemd=true

[automount]
enabled = false

[interop]
appendWindowsPath = false
```

三段各管各的：

+   [boot]：启用 systemd，OpenClaw 守护进程需要它

+   [automount]：关闭 Windows 磁盘自动挂载，这是隔离的核心

+   [interop]：不把 Windows 的 PATH 带进 Linux，避免启动时一堆路径翻译报错

保存后，回到 Windows PowerShell 执行：

```
wsl --shutdown
```

这样之后：​

✅ Windows 仍然可以通过 \wsl$\ 访问 WSL2 文件 — 不受影响

✅ WSL2 里不再有 /mnt/c/、/mnt/d/ — OpenClaw 碰不到你的 Windows 文件

重新打开 Ubuntu。

这时候再执行：

```
ls /mnt/c/
ls /mnt/d/
```

![](img/b5bb5a26282c2c4316723c19de7f8696.png)

注意：/mnt/c、/mnt/d 这些**空目录壳子可能还在**，这是正常的。关键是看里面的内容 —— 如果执行 ls /mnt/d/ 返回为空，说明配置生效了。

这意味着：

你的 WSL2 默认已经碰不到 Windows 磁盘里的文件了。

![](img/8dec58546fc4dec491beec4496f6a6dc.png)

## 再加一层锁：不要用 root 运行 OpenClaw

关掉自动挂载之后，你可能会想：那是不是彻底安全了？

还差一步。

因为如果你用 root 用户运行 OpenClaw，它理论上可以执行：

```
mount -t drvfs D: /mnt/d
```

一条命令就能把 Windows 磁盘重新挂回来。虽然 AI 不太可能主动干这事，但"理论上能做到"和"根本做不到"是两回事。

解决方法很简单：用普通用户跑 OpenClaw。

我的用户名是 dudumd，大家最早创建 WSL2 的时候有让你输入用户名设置的。

```
# 如果你之前用 root 安装的，先把配置迁移给普通用户
cp -r /root/.openclaw /home/dudumd/.openclaw
chown -R dudumd:dudumd /home/dudumd/.openclaw

# 切换到普通用户
su - dudumd
```

普通用户执行 mount 会直接被系统拒绝 —— Permission denied。

这样就算 OpenClaw 的某个 Skill "想"重新挂载你的 Windows 磁盘，Linux 内核也会直接拦住，不需要靠 AI 自觉。

那安装 Skill 需要 root 权限怎么办？

不用担心。OpenClaw 的 **Skills 安**装在用户目录 ~/.openclaw/ 下面，不需要 root。偶尔需要装系统级依赖时，用 sudo apt install xxx 单独提权就行 —— sudo 只对那一条命令生效，OpenClaw 本身依然是普通用户在跑。

关掉挂载是锁门，用普通用户是把钥匙收起来。两步都做了，才是真正的安全。

## OpenClaw 怎么知道路径变了？

**不需要改**路径。OpenClaw 自动读取当前用户的 ~/.openclaw/。当你用 su - dudumd 切到普通用户后，~ 就变成了 /home/dudumd/，OpenClaw 自然就读 /home/dudumd/.openclaw/ 了。

所以流程就是：

+   root 用户 → ~ = /root/ → 读 /root/.openclaw/

+   dudumd 用户 → ~ = /home/dudumd/ → 读 /home/dudumd/.openclaw/

不需要改任何配置，切用户就行。

这时候还要改一下3个文件东西，openclaw.json、sessions、logs这些，核心是第一个openclaw.json里面目前还保留着root的一些路径，我们需要完全切换到我们的/home/dudumd/下。

在WSL2里面的Ubuntu终端上执行以下命令批量替换

```
python3 - &lt;&lt;&#x27;PY&#x27;
import json
from pathlib import Path

p = Path(&#x27;/home/dudumd/.openclaw/openclaw.json&#x27;)
obj = json.loads(p.read_text())

s = json.dumps(obj, ensure_ascii=False)
s = s.replace(&#x27;/root/.openclaw/workspace&#x27;, &#x27;/home/dudumd/.openclaw/workspace&#x27;)
s = s.replace(&#x27;/root/.openclaw/extensions/feishu&#x27;, &#x27;/home/dudumd/.openclaw/extensions/feishu&#x27;)

obj = json.loads(s)
p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + &#x27;\n&#x27;)

print(&#x27;fixed openclaw.json&#x27;)
PY
```

然后直接删掉sessions和logs重建。

```
rm -rf /home/dudumd/.openclaw/agents/main/sessions
rm -rf /home/dudumd/.openclaw/logs
mkdir -p /home/dudumd/.openclaw/agents/main/sessions
mkdir -p /home/dudumd/.openclaw/logs
```

搞定这个后重启openclaw

```
openclaw gateway
```

## 工作区应该放哪里

以后你的 OpenClaw 工作区、脚本、Skill、临时文件，尽量都放在 WSL2 自己的目录里。

例如：

```
mkdir -p ~/workspace
mkdir -p ~/.openclaw
```

你可以简单理解成：

+   ~/workspace：你干活的地方

+   ~/.openclaw：OpenClaw 自己的数据目录

尽量别把这些东西放进 Windows 侧的目录。即使你后面因为特殊需要重新开了挂载，也别把工作区放在 Windows 盘上：

```
# 这些地方不要放工作区
/mnt/c/Users/你的名字/Desktop
/mnt/c/Users/你的名字/Documents
```

因为我们折腾这一套，目的就是让 OpenClaw 离 Windows 主文件系统远一点。

## 如果必须交换文件，怎么做最稳

关掉了自动挂载之后，很多人会问：那我 Windows 和 WSL2 之间怎么传文件？

答案是：不需要重新挂载，Windows 本身就能直接访问 WSL2 的文件。

### 方法：通过 \\wsl$\ 直接访问

在 Windows 资源管理器的地址栏输入：

```
\\wsl$\Ubuntu\home\dudumd\.openclaw\
```

把"dudumd"换成你自己的 Linux 用户名，就能看到 WSL2 里 OpenClaw 的所有文件。

而且这是**双向的**：

+   从 Windows 复制文件**粘贴进** WSL2 目录 ✅

+   从 WSL2 目录复制文件**粘贴到** Windows ✅

![](img/f6aab3b2adf65eab18b6c46a482bbd57.png)

建议把这个路径**右键 → 固定到快速访问**，以后随时能打开。

![](img/d3d742e576a00023f1fbf232d903bf58.png)

### 这个方案为什么更好

你可能会想：那我在 D 盘建个共享目录，再挂载进 WSL2 不行吗？

技术上可以，但那样做有两个问题：

1.  重新挂载等于又把 Windows 文件暴露给了 WSL2 里的程序

1.  WSL2 通过 /mnt/ 访问 Windows 文件性能会慢 3-5 倍

而 \\wsl$\ 方案的妙处在于：

+   **方向是反的** —— 是你在 Windows 侧主动去看 WSL2 的文件

+   WSL2 里的程序无法反向访问 Windows —— 隔离没有被打破

+   文件实际存在 Linux 文件系统里 —— 读写性能最好

说得再直白一点：

**你不是给 OpenClaw 一把你家的钥匙，而是你自己拿着钥**匙去它的房间拿东西。主动权始终在你手里。

## 这套方案适合谁

特别适合下面三类人：

1.  **对文件安全很敏感的人**
 担心误删、误改、误操作。

1.  后续准备深度玩 Skill 生态的人
 因为很多 Skill 在 Linux 环境里更顺。

1.  团队内要推广 OpenClaw 的人
 你给别人推荐方案时，不能只考虑”我能装上”，还要考虑”别人敢不敢用”。

而 WSL2 这套方案，刚好能把“可用性”和“安全感”一起补上。让大家可以在Window电脑上畅玩你的小龙虾，又不用担心安全问题。

## 最后总结一下

如果你只是想在 Windows 上把 OpenClaw 装起来，原生安装当然更直接。

但如果你还在意：

+   Skill 兼容性

+   Linux 工具链

+   文件隔离

+   误删风险

那我更推荐你走：

**W****indows ****+ WSL**2 + Ubuntu + OpenClaw + 关闭自动挂载 + 普通用户运行 + \\wsl$\ 文件访问

**这套方案不一**定是最短的，但它很可能是 长期最省心的。

最后送你一句今天的结尾金句：

> **真正让人安心的，不是 AI 永远不**犯错，而是就算它犯错，也别碰到你的家底。

或者再说狠一点：

> 与其期待工具永远听话，不如先把它关进你能承受风险的边界里。

如果你也准备在 Windows 上长期玩 OpenClaw，别只图省一步，先把环境搭稳，后面会轻松很多。