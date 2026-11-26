# Windows 部署 OpenClaw 指南：借助 WSL2 建立隔离区，让文件更安全

你好，我是XXX，从事编程十二年，目前投身 AI 创业。

近期我在钻研一个课题：如何让 Windows 上的普通用户，也能放心地运行 OpenClaw（小龙虾）。

为此，我精心构思了一套落地方案。

这套方案不走 Windows 原生安装路线，也不只是简单开启共享文件夹，而是将 OpenClaw 完整部署在 WSL2 的 Linux 环境中运行，并且关闭 Windows 磁盘的自动挂载，不使用 root 权限。

这样配置后，AI 默认无法接触宿主机硬盘，也无法自行重新挂载 Windows 分区。

你依然可以从 Windows 外部访问 WSL2 内部文件，手动拷贝结果；但 OpenClaw 本身始终被限制在隔离环境内。

如果你想在 Windows 上使用 OpenClaw，同时格外看重文件安全，我认为这是目前比较稳妥的方案之一。

![](img/73dddead9f7f13fea69837f72d64524e.png)

想象一下：你让 AI 处理文件，结果它擅自闯入 C 盘，把桌面、文档、下载文件夹里的内容都带走了，你能接受吗？

或许有人会觉得：“没那么严重吧？”

但这并非危言耸听。

只要程序拥有文件读写权限，再加上脚本、技能（Skill）和自动化流程日益复杂，用户真正担心的从来不是“能否安装成功”，而是：

**安装完成后，边界到底在哪里？**

用大白话来说：

**他们追求的不是“能跑起来”，而是“可控”。**

这也是为什么，今天我想重点聊的不是“Windows 原生安装 OpenClaw”，而是：

Windows + WSL2 + 安全隔离组合。

## 为何我不太推荐直接在 Windows 上原生安装

首先要说明：

Windows 原生安装本身是可以使用的。

但如果你打算继续深入：

+ 技能（Skill）

+ bash 脚本

+ Python 工具

+ 自动化流程

+ 定时任务

+ 各种 CLI 小工具

你很快就会发现，很多生态天生更亲近 Linux。

更重要的是，原生安装虽然少走了一步，但它与你的 Windows 文件系统距离更近。

你的桌面、下载、文档、项目目录，大多都和它共享同一个大环境。

这时候，如果用户提出这样一个问题：

“万一以后某个 Skill 跑偏了，会不会删掉本机文件？”

你很难靠一句轻飘飘的“应该不会”来让人放心。

## WSL2 带来的，不只是方便，还有清晰的边界

可以把 WSL2 看作：

Windows 系统中的一个独立 Linux 运行区域。

OpenClaw、Node.js、各种 Skill、bash 脚本，都能在这个区域里运行。

只要你把工作区放在 WSL2 自身的 Linux 文件系统里，例如：

```
/home/你的用户名/
```

那么绝大部分日常操作，影响的就只是这个 Linux 运行区域，而不是整个 Windows 系统。

这便是它的首层价值：

**生态体验更顺畅。**

因为很多 OpenClaw Skill 默认就假设你具备这些工具：

+ bash

+ curl

+ grep

+ python3

+ chmod

+ shell 脚本

在 WSL2 里，这些都非常自然。

第二层价值，则是安全感。

WSL2 至少能帮你把运行环境拆分成一层。

金句先放在这里：

**WSL2 本身并非天生绝对安全，但它更容易构建出“默认隔离、最小暴露”的环境。**

![](img/6e03df125d4ef64611ade59a6b00290b.png)

## 先对比一下：直接在 Windows 上安装 vs 放进 WSL2 安装

很多人一听到 WSL2，第一反应是：“会不会太复杂？”

别急，我们先不聊命令，先看结果。

### 如果直接在 Windows 上原生安装 OpenClaw

优点很明显：

+ 上手快

+ 步骤少

+ 很适合“先装上试试”

但代价也不容忽视：

+ 后续很多 Skill 生态不如 Linux 顺手

+ shell 脚本、bash 工具链兼容性更麻烦

+ 心理上离 Windows 主文件系统更近

+ 团队用户更容易担心“误删本机文件”

### 如果选择放进 WSL2

前面会多走两步：

+ 先安装 WSL2

+ 再安装 Ubuntu

但带来的好处也很实际：

+ Linux 生态更顺

+ 后续折腾 Skill 更舒服

+ 运行环境更容易隔离

+ 更适合做“默认安全”的推广方案

所以这不是“谁更高级”的问题。

而是：

> 原生安装适合快速试用，WSL2 安装更适合长期使用。

## 不过别把 WSL2 神话了：默认情况下，它依然能看到你的 Windows 磁盘

这里有个坑，很多人容易忽略。

WSL2 默认会把 Windows 的磁盘挂载进 Linux 里，常见形式就是：

```
/mnt/c
/mnt/d
/mnt/e
```

这意味着什么？

意味着如果你什么都不配置，虽然 OpenClaw 跑在 WSL2 里，但它理论上仍有机会访问到：

+ C: 盘

+ D: 盘

+ 你的桌面

+ 你的下载目录

+ 你的项目文件

所以如果你真的看重安全，仅装 WSL2 还不够，关键在于关闭默认挂载。

## 这套安全方案的核心设计

我建议你这样设计：

### 第一步：OpenClaw 全部运行在 WSL2 的 Linux 文件系统里

例如：

```
/home/dudumd/.openclaw
/home/dudumd/workspace
```

### 第二步：关闭 WSL2 对 Windows 磁盘的自动挂载

也就是说，让它默认看不到 /mnt/c、/mnt/d。

### 第三步：用普通用户运行 OpenClaw，彻底锁死权限

避免 root 用户下被重新挂载 Windows 磁盘。详见后面章节。

### 第四步：文件交换通过 \\wsl$\ 从 Windows 侧访问

不需要挂载任何东西，Windows 资源管理器直接输入 \\wsl$\Ubuntu\ 就能访问 WSL2 里的文件。详见后面章节。

这套方案的妙处在于：WSL2 里的程序出不去，但你从 Windows 随时可以进来。

## 实际操作步骤：从 Windows 到 OpenClaw

下面这部分，按顺序来就行。

### 在 Windows 里安装 WSL2

打开 **管理员 PowerShell**，执行：

```
wsl --install
```

如果系统提示重启，就重启。

[更](https://blog.csdn.net/weixin_44818765/article/details/157736533)关于 WSL 安装的更多细节，可参考这篇

https://blog.csdn.net/weixin_44818765/article/details/157736533

装完后，系统通常会自带一个 Ubuntu。

你可以使用命令进入，按下 CMD+R，弹出窗口后输入 CMD，就能打开命令行窗口。

然后执行一下命令就能进入 Ubuntu 系统了。

```
wsl -d Ubuntu
```

![](img/acf4f117dd56aafa1ec977e4ac3c38c4.png)

或者在搜索窗口搜 ubuntu 也行。

![](img/9b2c3c2f579592d0fed43100d46ddf53.png)

第一次打开 Ubuntu 时，会让你创建：

+ Linux 用户名

+ Linux 密码

记好就行。

### 先更新 Ubuntu

进入 Ubuntu 后执行：

```
sudo apt update &amp;&amp; sudo apt upgrade -y
```

![](img/47b71a97422f64f490527608b7b55f6d.png)

### 安装 Node.js 22+

OpenClaw 需要 Node.js 22 或更高版本。

推荐直接这样安装：

```
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
```

装完后检查：

```
node -v
npm -v
```

如果能看到版本号，就说明安装成功了。

### 国内用户先切 npm 镜像

如果你在国内，这一步很有必要。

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

如果能看到版本号，就说明安装成功了。

### 首次初始化

```
openclaw onboard
```

#### **6.1 告知风险**

![](img/0a80bf204a2e27013f56d30c9b689504.png)

#### 6.2 引导面板模式：选择“快速开始”

![](img/19e963a7bdfa17a7a879e56a442dae8b.png)

#### **6.3 设置 AI 模型**

选择 AI 提供商：这里我们选择 MiniMax。

![](img/286e4798ed347e85890bd397077c755e.png)

这里选择 M2.5，然后输入 API Key

![](img/af1a8125f7ea1ad88f101bad5a205104.png)

选择默认模型：

![](img/3f08c00fe2155d8b532d4753adb5eff5.png)

#### 6.4 配置与 OpenClaw 通信的渠道

![](img/0e4b91dd41b86ad9b0278bb89d958856.png)

#### **6.5 搜索这个也先跳过**

![](img/f7d5fc5327b1d214953e6937ffc8d64d.png)

#### **6.6 配置 Skills**

Skills 也先跳过，后续可通过 Web UI 界面配置：

![](img/607cbf5a2e09f587445d363173b905bd.png)

#### **6.7 配置 Hooks**

Hooks 我们暂时不需要配置。使用上下箭头选择 Skip for now，按下 空格键 选中，然后回车。

![](img/74b99b95f35cca6f410c5f2f29128328.png)

此时开始自动安装 Gateway 服务：

![](img/972a66e9f5ffe2e0ac14e73d630ee608.png)

稍等片刻，Gateway 服务安装完成后，开始选择启动机器人的方式：

![](img/7a7e32b6684711422e912a9178f7d2f9.png)

然后基础配置就完成了，就会弹出一个页面。

到这里，OpenClaw 基础部分就已经跑起来了，接下来接入飞书。

### 接入飞书

现在我们先来接入飞书通道。

#### **7.1 创建飞书应用**

[使用自己的飞书账号登录飞书开放平台](https://open.feishu.cn/app?lang=zh-CN)（https://open.feishu.cn/app?lang=zh-CN）。进入平台后，点击“企业自建应用”页签，再点击“创建企业自建应用”。

![](img/e45236e65408dde23af654478bb7bd66.png)

![](img/dba342f133c54658b7694f937ec825e8.png)

#### **7.2 添加应用能力**

点击左侧“添加应用能力”菜单，在“按能力添加”页签，选择机器人，点击“添加”。

![](img/946a22f1da2b4104dde95f0ced2bbc34.png)

#### **7.3 获取凭证信息**

点击左侧导航栏的“凭据与基础信息”，在页面上找到 AppID 和 AppSecret，复制并保存到自己的私密文件里。

![](img/8c984ae21a5622b154fa9ccbf7e33bde.png)

这两个值，一会儿要用到。

#### **7.4 安装飞书渠道插件**

我们回到 WSL2 这边的环境，新版 OpenClaw 飞书插件已经随主包内置。

如果

```
 openclaw plugins list
```

已经能看到 Feishu，就不要再执行下面的命令

```
openclaw plugins install @openclaw/feishu
```

如果没有，再执行。

![](img/c8468fc7ebcdc2493a4b5535000a535b.png)

#### **7.5 添加飞书渠道（会让你填 **App ID / App Secret）**

```
openclaw channels add
```

会弹出让你选择渠道，我们选择飞书

然后会让你输入 App ID 和 App Secret，这里就把刚才复制的这两个属性贴入。

![](img/68884e701cf9b9dbe557c4e087430670.png)

这里搞定后，就回到飞书控制台继续设置。

#### **7.6 权限管理**

复制下面这段文档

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

在飞书开发平台左侧的权限管理里贴进去。

![](img/c8713677d11ca12a2b8c1062e792b111.png)

#### **7.7 事件和回调**

## 飞书应用事件与回调设置

打开侧边导航，进入“事件与回调”模块。
切换至“事件设置”标签页。
把订阅方式改成“使用长连接接收事件”，点击保存。

![](img/875ef780ffa33191d3e0261119992fff.png)

停留在当前页面，点击“添加事件”。
搜索“接收消息”并添加（此项必选），其余事件可按需勾选。
回调配置选择“使用长连接接收回调”，把飞书推荐的权限全部勾选。

![](img/0043399a3e7243da8cbf375964e0aef4.png)

在搜索框填入“接收消息”，然后确定。

![](img/9d0e2e430ca6e67c2088da476f02c1fe.png)

回调配置部分操作类似，开启长连接即可。

![](img/1ee9ff6a9afa9a92f535fc96b28c692b.png)

#### 7.8 应用版本发布

全部设置完毕，就可以发布。进入左侧菜单的“版本管理与发布”。

![](img/3db755b611ea08d32c95edb6e1b5d28d.png)

发布完成后，飞书里会收到一条消息，点进去进行审批。

![](img/007b64f1f9bc0254a4953f0d7cd4ca26.png)

![](img/603c4842ff6c3b530ddf82817287f1ce.png)

![](img/2a51e9185395c28ec32e69d01af4901d.png)

审批通过后即可使用。回到飞书消息列表，点击最新的“打开应用”，机器人对话窗口就会弹出来。

![](img/e95e961c0ac9bcc007e6355880a6853e.png)

#### 7.9 机器人配对授权

连接成功后，在飞书里给机器人发一条消息，首次会触发配对流程：

![](img/c5aff2d485ac16d1bd814f8846d107b1.png)

把最后一行复制下来：openclaw pairing approve feishu CR99BNHU

到终端粘贴这条执行，授权才算完成。

![](img/e1632deda9bc23ca32a6ac5838615380.png)

接着重启网关：openclaw gateway。

最后给小龙虾发条消息验证，能回复就说明没问题。

![](img/142dc6720936d2ab1a0d9ab4a4a29b3f.png)

飞书与小龙虾已打通，接下来进入核心环节——安全隔离。

## 核心操作：阻断 WSL2 对 Windows 磁盘的访问

这一步才是全文真正的精髓。

出厂默认情况下，Windows 和 WSL2 是双向互通的：Windows 能直达 WSL2，WSL2 也能进入 Windows。

![](img/25e6766ce3cb909bc8862904f8bfcb03.png)

这存在一定风险。万一 WSL2 里的小龙虾失控，悄悄溜进 Windows C 盘捣乱，后果不堪设想。

用命令查看一下挂载情况就知道了。

```
LS /mnt
```

![](img/394c9f3c2992d9fe6d397ac20f26b7ee.png)

可以看到默认已经挂载了，风险依然存在，必须解决。

思路很简单：关闭 WSL2 访问 Windows 的通道，实现彻底隔离。

在 WSL2 里执行：

```
cat &gt;&gt; /etc/wsl.conf &lt;&lt; &#x27;EOF&#x27;

[automount]

enabled = false

EOF
```

如果上面这条命令运行报错，有个更简单的替代办法：直接在 Windows 窗口输入下面这条。

```
\\wsl$\Ubuntu\etc
```

这条命令能让你直接从 Windows 进入 WSL2 目录，复制文件也很方便。

![](img/95fe62308429eb058265a3962b6529cd.png)

右键打开文本编辑器，把下面内容新增进去就行。

![](img/1401516758e1c1daeddc5ba994a297b2.png)

如果 wsl.conf 里已经有了 [boot] 段，别替换，只需在后面追加新的配置段。最终文件长这样：

```
[boot]
systemd=true

[automount]
enabled = false

[interop]
appendWindowsPath = false
```

各段职责分明：

+ [boot]：启用 systemd，OpenClaw 守护进程依赖它
+ [automount]：禁用 Windows 磁盘自动挂载，隔离的关键所在
+ [interop]：不把 Windows 的 PATH 带进 Linux，避免启动时跳出一堆路径翻译错误

保存完，切回 Windows PowerShell，运行：

```
wsl --shutdown
```

完成后：

✅ Windows 照样能通过 \wsl$\ 访问 WSL2 文件，不受影响
✅ WSL2 里不再出现 /mnt/c/、/mnt/d/，OpenClaw 碰不到你的 Windows 文件

重新打开 Ubuntu 终端。

接着执行：

```
ls /mnt/c/
ls /mnt/d/
```

![](img/b5bb5a26282c2c4316723c19de7f8696.png)

注意：/mnt/c、/mnt/d 这种空目录壳子可能还在，属正常现象。关键看里面内容——如果 ls /mnt/d/ 返回空，就说明配置生效了。

这意味着：

WSL2 默认已经碰不到 Windows 磁盘里的文件了。

![](img/8dec58546fc4dec491beec4496f6a6dc.png)

## 额外保险：以普通用户身份运行 OpenClaw

自动挂载关掉后，你可能会想：这样是不是就万无一失了？

还差最后一步。

如果用 root 身份运行 OpenClaw，理论上它能执行：

```
mount -t drvfs D: /mnt/d
```

一条指令就能把 Windows 磁盘重新挂回来。虽然 AI 不太可能主动这么干，但“理论上可行”和“根本做不到”还是有本质区别的。

办法很简单：换普通用户运行 OpenClaw。

我的用户名是 dudumd，你最初创建 WSL2 时已经设过用户名。

```
# 如果你之前用 root 安装的，先把配置迁移给普通用户
cp -r /root/.openclaw /home/dudumd/.openclaw
chown -R dudumd:dudumd /home/dudumd/.openclaw

# 切换到普通用户
su - dudumd
```

普通用户执行 mount 会被系统直接拒绝，提示 Permission denied。

这样一来，就算 OpenClaw 某个 Skill 想重新挂载 Windows 磁盘，Linux 内核也会直接拦截，不用靠 AI 自觉。

那安装 Skill 需要 root 权限怎么办？

别担心。OpenClaw 的 Skills 安装在用户目录 ~/.openclaw/ 下，不需要 root。偶尔要装系统级依赖时，用 sudo apt install xxx 单独提权即可——sudo 只对那条命令生效，OpenClaw 本身始终是普通用户在跑。

关掉挂载等于锁门，用普通用户等于收好钥匙。两步都做了，才是真正的安全。

## 路径自动适配，无需手动改

不用改路径。OpenClaw 会自动读取当前用户的 ~/.openclaw/。用 su - dudumd 切到普通用户后，~ 就变成了 /home/dudumd/，OpenClaw 自然就会读 /home/dudumd/.openclaw/。

流程如下：

+ root 用户 → ~ = /root/ → 读 /root/.openclaw/
+ dudumd 用户 → ~ = /home/dudumd/ → 读 /home/dudumd/.openclaw/

不用改任何配置，切换用户就行。

这时候还要处理 3 个文件：openclaw.json、sessions、logs。重点是 openclaw.json，里面目前还留着 root 的路径，需要全部切换到 /home/dudumd/ 下。

在 WSL2 里的 Ubuntu 终端执行以下命令批量替换：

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

然后删掉 sessions 和 logs 重新建立。

```
rm -rf /home/dudumd/.openclaw/agents/main/sessions
rm -rf /home/dudumd/.openclaw/logs
mkdir -p /home/dudumd/.openclaw/agents/main/sessions
mkdir -p /home/dudumd/.openclaw/logs
```

搞定后重启 OpenClaw。

```
openclaw gateway
```

## 工作区建议放在哪？

以后你的 OpenClaw 工作区、脚本、Skill、临时文件，最好都放在 WSL2 自己的目录里。

例如：

```
mkdir -p ~/workspace
mkdir -p ~/.openclaw
```

简单理解：

+ ~/workspace：你日常干活的地方
+ ~/.openclaw：OpenClaw 自己的数据目录

尽量别把这些东西放在 Windows 侧目录。哪怕日后因为特殊需求重新开启挂载，也不要把工作区放在 Windows 盘符里：

```
# 这些地方不要放工作区
/mnt/c/Users/你的名字/Desktop
/mnt/c/Users/你的名字/Documents
```

折腾这一套的目的，就是让 OpenClaw 远离 Windows 主文件系统。

## 文件怎么传最稳妥

关掉自动挂载后，不少人会问：Windows 和 WSL2 之间怎么传文件？

答案是：不用重新挂载，Windows 本身就能直接访问 WSL2 文件。

### 方式：借助 \\wsl$\ 直连

在 Windows 资源管理器地址栏输入：

```
\\wsl$\Ubuntu\home\dudumd\.openclaw\
```

把“dudumd”换成你自己的 Linux 用户名，就能看到 WSL2 里 OpenClaw 的所有文件。

而且这是双向的：

+ 从 Windows 复制文件并粘贴到 WSL2 目录 ✅
+ 从 WSL2 目录复制文件并粘贴到 Windows ✅

![](img/f6aab3b2adf65eab18b6c46a482bbd57.png)

建议把这个路径右键“固定到快速访问”，以后随时打开。

![](img/d3d742e576a00023f1fbf232d903bf58.png)

### 这样做的优势在哪

你可能会想：在 D 盘建个共享目录，再挂载进 WSL2 行不行？

技术上可行，但有两个问题：

1. 重新挂载等于又把 Windows 文件暴露给了 WSL2 里的程序
1. WSL2 通过 /mnt/ 访问 Windows 文件，性能会慢 3-5 倍

\\wsl$\ 方案的妙处在于：

+ 方向相反——由你在 Windows 侧主动查看 WSL2 文件
+ WSL2 里的程序无法反向访问 Windows，隔离没被打破
+ 文件实际存在 Linux 文件系统里，读写性能最好

说直白一点：

**你不是把家门钥匙交给 OpenClaw，而是自己拿着钥匙去它的房间取东西。主动权始终掌握在你手中。**

## 谁适合这套方案？

特别适合下面三类人：

1.  **对文件安全很敏感的人**
    担心误删、误改、误操作。
1.  **计划深入玩转 Skill 生态的人**
    因为很多 Skill 在 Linux 环境里跑得更顺。
1.  **团队内要推广 OpenClaw 的人**
    推荐方案时，不能只考虑“我能装上”，还要考虑“别人敢不敢用”。

WSL2 这套方案正好能兼顾“可用性”与“安全感”，让大家在 Windows 电脑上尽情使用小龙虾，又不用担心安全问题。

## 最后总结

如果你只是想在 Windows 上装 OpenClaw，原生安装当然更直接。

但如果你还在意：

+ Skill 兼容性
+ Linux 工具链
+ 文件隔离
+ 误删风险

那我更推荐这套组合：

**Windows + WSL2 + Ubuntu + OpenClaw + 关闭自动挂载 + 普通用户运行 + \\wsl$\ 文件访问**

这套方案未必是最短的，但很可能是长期最省心的。

送你一句话：

> 真正让人安心的，不是 AI 永远不出错，而是就算它出错，也碰不到你的家底。

或者更直接点：

> 与其指望工具永远听话，不如先把它关进你能承受的风险边界里。

如果你打算在 Windows 上长期玩 OpenClaw，别只图一时省事，先把环境搭稳，后面会轻松很多。
