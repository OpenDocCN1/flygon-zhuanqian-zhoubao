# ﻿# Windows 安装 OpenClaw：WSL2 隔离，文件更放心

大家好，我是XXX，码龄十二年，现在专注 AI 创业。最近一直在想一件事：怎样才能让普通 Windows 用户，也能安心地把小龙虾（OpenClaw）跑起来？

于是我专门设计了一套方案。

这套方案的核心，不是直接在 Windows 上原生安装，也不是随便新建共享文件夹，而是把 OpenClaw 整个迁入 WSL2 的 Linux 环境中运行，同时关闭对 Windows 磁盘的默认挂载，并且不分配 root 权限。

这样一来：OpenClaw 默认无法触碰宿主机硬盘，也无法自行挂载 Windows 分区。你仍然可以从 Windows 资源管理器里访问 WSL2 内部文件，手动把结果拷出来；但 OpenClaw 本身始终被限制在隔离环境内。

如果你既想在 Windows 上使用 OpenClaw，又非常看重文件安全，这应该是目前比较稳妥的路径。

完整教程已整理至飞书文档：[飞书文档链接]

## 用户真正担心的，从来不是“能不能装上”

有没有过这样的场景：你让 AI 处理文件，结果它一不小心跑进 C 盘，把桌面、文档、下载夹里的东西一并带走？想到这个，是不是心里发慌？

不少人听到这里会说：“会有那么夸张吗？”

其实并非危言耸听。

只要工具拥有文件读写权限，再加上脚本、技能（Skill）、自动化流程越来越复杂，用户关心的早已不只是“能不能装好”，而是：

装好之后，边界到底在哪里？

说白了，大家想要的不是单纯“能跑起来”，而是“可控”。

所以今天我要聊的主角，不是“Windows 原生安装 OpenClaw”，而是：

Windows + WSL2 + 安全隔离。

## 为什么我不太推荐直接原生安装

先说清楚：Windows 原生安装并非不可用。

但如果你打算继续深入，去玩 Skill、bash 脚本、Python 工具、自动化流程、定时任务、各种 CLI 小工具，很快就会发现，很多生态天生更偏向 Linux。

更重要的是，原生安装虽然省了一步，但它离你的 Windows 文件系统更近。桌面、下载、文档、项目目录，很多都和它处在同一个大环境里。

这时候，如果用户追问：“万一以后某个 Skill 跑偏了，会不会把我电脑里的东西删掉？”

你很难轻飘飘地说一句“应该不会”就让人放心。

WSL2 解决的，不仅是“方便”，还有“边界”。

你可以把 WSL2 想象成 Windows 里的一个轻量级 Linux 小房间。OpenClaw、Node.js、各种 Skill、bash 脚本，都能在这个小房间里运行。

只要把工作区放在 WSL2 自己的 Linux 文件系统里，比如 /home/你的用户名/，那么大部分日常操作影响的都只是这个 Linux 小房间，而不是整个 Windows 系统。

这就是它的第一层价值：生态更顺。

因为很多 OpenClaw Skill 默认就假设你有 bash、curl、grep、python3、chmod、shell 脚本这些东西，在 WSL2 里都很自然。

第二层价值，则是安全感。

WSL2 至少先帮你把运行环境分了一层。

先把金句放这儿：

WSL2 并非天生绝对安全，但它更容易打造出“默认隔离、最小暴露”的环境。

## 原生安装与 WSL2 安装，该如何抉择？

很多人看到 WSL2，第一反应是：“是不是太复杂了？”

别急，我们先不谈命令，先谈结果。

直接原生安装 OpenClaw，你会得到这些优点：

- 上手快
- 步骤少
- 很适合“先装上试试”

但代价也很明显：

- 后续很多 Skill 生态不如 Linux 顺手
- shell 脚本、bash 工具链兼容性更麻烦
- 心理上离 Windows 主文件系统更近
- 团队用户更容易担心“误删本机文件”

如果装进 WSL2：

前面会多走两步：先装 WSL2，再装 Ubuntu。

但换来的东西也很实在：

- Linux 生态更顺
- 后续折腾 Skill 更舒服
- 运行环境更容易隔离
- 更适合做“默认安全”的推广方案

所以这不是“哪个绝对更高级”的问题，而是：

原生安装适合快速试用，WSL2 安装适合长期使用。

## 别神话 WSL2：默认情况下，它还能看到 Windows 盘

不过得泼点冷水：默认情况下，WSL2 还是能看到 Windows 盘。

这是很多人容易忽略的坑。

WSL2 默认会把 Windows 磁盘挂载进 Linux，常见的就是 /mnt/c、/mnt/d、/mnt/e。

这意味着什么？

意味着如果你什么都不配置，虽然 OpenClaw 跑在 WSL2 里，但它理论上还是有机会访问到 C 盘、D 盘、你的桌面、你的下载目录、你的项目文件。

所以如果你真的在意安全，只装 WSL2 还不够，关键是要把默认挂载关掉。

## 这套安全方案的核心思路

我推荐你这样设计：

第一步：OpenClaw 全部跑在 WSL2 的 Linux 文件系统里，例如 /home/你的用户名/.openclaw、/home/你的用户名/workspace。

第二步：关闭 WSL2 对 Windows 磁盘的自动挂载，让它默认看不到 /mnt/c、/mnt/d。

第三步：用普通用户运行 OpenClaw，彻底锁死权限，避免 root 用户下被重新挂载 Windows 磁盘。（详细操作见后面章节）

第四步：文件交换通过 \\wsl$\ 从 Windows 侧访问。不需要挂载任何东西，Windows 资源管理器直接输入 \\wsl$\Ubuntu\ 就能访问 WSL2 里的文件。（详细操作见后面章节）

这套方案的妙处在于：WSL2 里的程序出不去，但你从 Windows 随时进得来。

## 安装全流程：Windows 到 OpenClaw

下面按顺序操作。

### 第一步：在 Windows 上装 WSL2

打开管理员 PowerShell，执行：

```bash
wsl --install
```

如果系统提示重启，就重启。

更多 WSL 安装细节可参考：https://blog.csdn.net/weixin_44818765/article/details/157736533

装完后，系统通常会自带一个 Ubuntu。你可以打开命令行窗口，执行：

```bash
wsl -d Ubuntu
```

或者在搜索窗口搜索 ubuntu 打开也行。

第一次打开 Ubuntu 时，会让你创建 Linux 用户名和密码，记得保存。

### 更新 Ubuntu 系统

进入 Ubuntu 后执行：

```bash
sudo apt update && sudo apt upgrade -y
```

### 安装 Node.js 22 及以上

OpenClaw 需要 Node 22 或更高版本。推荐直接这样装：

```bash
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
```

装完检查：

```bash
node -v
npm -v
```

如果能看到版本号，就说明装好了。

### 国内网络切换 npm 镜像

如果你在国内，这一步很重要：

```bash
npm config set registry https://registry.npmmirror.com
npm config get registry
```

如果输出的是 https://registry.npmmirror.com，就对了。

### 安装 OpenClaw

```bash
npm install -g openclaw@latest
openclaw --version
```

如果能看到版本号，就说明装好了。

### 首次初始化 OpenClaw

执行：

```bash
openclaw onboard
```

- 风险提示：[图示]
- 引导面板模式：选择“快速开始”：[图示]
- 设置 AI 模型：选择 AI 提供商，这里选 MiniMax。选 M2.5 并输入 API Key，再选择默认模型：[图示]
- 配置与 OpenClaw 通信的渠道：[图示]
- 搜索项先跳过：[图示]
- 配置 Skills：Skills 先跳过，后续可通过 Web UI 界面配置：[图示]
- 配置 Hooks：Hooks 暂不需要配置。使用上下箭头选择“Skip for now”，按空格键选中，然后回车。[图示]

此时开始自动安装 Gateway 服务：[图示]
稍等片刻，Gateway 服务安装完成，开始选择启动机器人的方式：[图示]

然后基础配置就好了，就会弹出一个页面。

到这里，OpenClaw 基础上就已经跑起来了，接下来接入飞书。

## 对接飞书

现在先来接入飞书通道。

### 7.1 新建飞书应用

### 7.2 添加机器人能力

点击左侧“添加应用能力”菜单，在“按能力添加”页签，选择机器人，点击“添加”。[图示]

### 7.3 获取 AppID 与 AppSecret

点击左侧导航栏的“凭据与基础信息”，在页面找到 AppID 和 AppSecret，复制并保存到私密文件内。

这两个值，一会儿要用到。[图示]

### 7.4 安装飞书插件

回到 WSL2 这边的环境。新版 OpenClaw 飞书插件已经随主包内置。

如果 `openclaw plugins list` 已经能看到 Feishu，就不要再执行下面命令：

```bash
openclaw plugins install @openclaw/feishu
```

如果没有，再执行上面这条命令。[图示]

### 7.5 添加飞书渠道

执行：

```bash
openclaw channels add
```

会弹出让你选择渠道，选择飞书。然后输入 App ID 和 App Secret，把刚才复制的这两个属性贴入。[图示]

搞定后，回到飞书控制台继续设置。

### 7.6 配置权限

复制下面这段 JSON：

```json
{
  "scopes": {
    "tenant": [
      "aily:file:read",
      "aily:file:write",
      "application:application.app_message_stats.overview:readonly",
      "application:application:self_manage",
      "application:bot.menu:write",
      "bitable:app",
      "bitable:app:readonly",
      "cardkit:card:write",
      "contact:contact.base:readonly",
      "contact:user.employee_id:readonly",
      "corehr:file:download",
      "docs:doc",
      "docs:doc:readonly",
      "docs:document.comment:create",
      "docs:document.comment:read",
      "docs:document.comment:update",
      "docs:document.content:read",
      "docs:document:export",
      "docs:document:import",
      "docx:document",
      "docx:document.block:convert",
      "docx:document:create",
      "docx:document:readonly",
      "docx:document:write_only",
      "drive:drive",
      "drive:drive:readonly",
      "event:ip_list",
      "im:chat",
      "im:chat.access_event.bot_p2p_chat:read",
      "im:chat.members:bot_access",
      "im:message",
      "im:message.group_at_msg:readonly",
      "im:message.group_msg",
      "im:message.p2p_msg:readonly",
      "im:message:readonly",
      "im:message:send_as_bot",
      "im:resource",
      "sheets:spreadsheet",
      "wiki:wiki",
      "wiki:wiki:readonly"
    ],
    "user": [
      "aily:file:read",
      "aily:file:write",
      "im:chat.access_event.bot_p2p_chat:read"
    ]
  }
}
```

在飞书开发平台左侧的权限管理下，把这段内容贴进去。[图示]

### 7.7 事件与回调设置

左侧导航栏点“事件与回调”，在“事件配置”页签里，选择订阅方式为“使用长连接接收事件”，保存。[图示]

当前页签下，点击“添加事件”，搜索并添加“接收消息”（必选），其他按需选。回调配置选择“使用长连接接收回调”，把飞书建议的权限全加上。[图示]

输入“接收消息”，然后确定。[图示]

然后回调配置也是一样，设置下长连接就行。[图示]

### 7.8 发布应用

到此都配置好了，就可以发布了。点击左侧菜单“版本管理与发布”。[图示]

发布后，你在飞书里可以看到一个消息，打开就让你审核。[图示][图示][图示]

审核过了就可以用了，在飞书消息那边，点击最新的“打开应用”，就弹出你的机器人聊天了。[图示]

### 7.9 配对授权

连上后，你在飞书里给机器人发消息，首次会走配对：[图示]

我们要复制最后一行：`openclaw pairing approve feishu CR99BNHU`

然后去终端那边粘贴这行，这样才算授权通过。[图示]

最后重启下网关：`openclaw gateway`

最后验证下，再给你的小龙虾发条消息，有回复就没错。[图示]

好了，到此飞书打通小龙虾也搞定了，下面开始做最重要的安全隔离。

## 核心步骤：默认隔离 Windows 磁盘

这一步才是整篇文章真正的灵魂。

目前初始状态下，双向互通的，就是 Windows 可以直接访问 WSL2，而 WSL2 也可以访问 Windows。[图示]

那样风险有点高，万一 WSL2 下的 OpenClaw 乱来，偷偷进入 Windows 的 C 盘搞破坏，那还得了。

使用命令可以看出来：

```bash
ls /mnt
```

上面就是默认有挂载的，所以还是有风险。所以，要解决掉这个风险。

那我们要做的，就是关闭 WSL2 可以访问 Windows 这一层，这样不就做到了完全隔离了吗，太强了！

在 WSL2 里执行：

```bash
cat >> /etc/wsl.conf << 'EOF'
[automount]
enabled = false
EOF
```

上面这个命令大家运行有问题的话，有个更简单的方法：我们直接在 Windows 窗口输入 `\\wsl$\Ubuntu\etc`，就能访问到 WSL2 里面的目录，非常好用，文件复制过去都支持。[图示]

直接右键文本编辑打开，新增输入下面这样就行：[图示]

你的 wsl.conf 可能已经有 [boot] 段，不要替换它，在后面追加新的配置段。最终文件应该长这样：

```ini
[boot]
systemd=true

[automount]
enabled = false

[interop]
appendWindowsPath = false
```

三段各管各的：

- [boot]：启用 systemd，OpenClaw 守护进程需要它
- [automount]：关闭 Windows 磁盘自动挂载，这是隔离的核心
- [interop]：不把 Windows 的 PATH 带进 Linux，避免启动时一堆路径翻译报错

保存后，回到 Windows PowerShell 执行：

```bash
wsl --shutdown
```

这样之后，WSL2 里的程序默认看不到 Windows 盘，OpenClaw 被牢牢限制在隔离环境内。你依然可以随时从 Windows 进入 WSL2 拷贝文件，但 AI 再也无法随意越界了。

# OpenClaw + WSL2：让 Windows 文件“摸不着” AI

先说一个能让你松一口气的细节：Windows 侧通过 \\wsl$\ 通道访问 WSL2 文件的能力，完全没受影响，照常可用。

但在 WSL2 内部，曾经习以为常的 /mnt/c/、/mnt/d/ 挂载点已经不会自动出现，OpenClaw 也就接触不到 Windows 分区里的数据。

打开 Ubuntu 终端，试着输入 ls /mnt/c/ 和 ls /mnt/d/。不要对 /mnt/c 或 /mnt/d 以空文件夹形式存在感到奇怪，这很正常。真正要确认的是文件夹里是否真的没有内容，若 ls 命令没有任何输出，就说明自动挂载已经成功关闭。

简单来说，WSL2 已经与 Windows 磁盘默认“断联”，OpenClaw 默认无法读写 C 盘或 D 盘里的文件。

不过，仅仅关闭自动挂载还不够，还得补上第二道防线：不要让 OpenClaw 以 root 身份运行。

你或许会想，自动挂载都关了，难道还不算安全吗？还差最后一步。root 权限下的 OpenClaw，理论上能通过一条 mount 指令把 Windows 磁盘重新挂载回来。AI 大概率不会主动这么做，但“可能做到”和“绝对做不到”，终究是两回事。

对策很简单：以普通用户身份启动 OpenClaw。这里以初始化 WSL2 时设定的用户名 dudumd 为例，实际操作时请替换成你自己的用户名。

如果你最初是以 root 身份完成安装的，需要把配置迁移到普通用户目录下：

```bash
cp -r /root/.openclaw /home/dudumd/.openclaw
chown -R dudumd:dudumd /home/dudumd/.openclaw
```

随后切换到普通用户：

```bash
su - dudumd
```

普通用户再想执行 mount，系统会直接拒绝，提示 Permission denied。如此一来，即便某个 Skill 试图重新挂载 Windows 磁盘，Linux 内核也会直接拦截，不必指望 AI 自觉克制。

安装 Skill 是否需要 root？完全不需要。OpenClaw 的 Skill 默认写在当前用户的 ~/.openclaw/ 目录里。偶尔要装系统级依赖，用 sudo apt install 临时提权一次就行，sudo 只对当前那条命令有效，OpenClaw 本身仍然由普通用户运行。

关闭自动挂载相当于锁门，以普通用户运行则相当于把钥匙收好。两步都完成，才算真正安全。

OpenClaw 会如何感知路径变化？无需手动改任何配置。它会自动读取当前登录用户的 ~/.openclaw/。切换到 dudumd 后，~ 就指向 /home/dudumd/，OpenClaw 也就自然去读 /home/dudumd/.openclaw/ 了。

简单梳理一下：root 身份下，~ 等于 /root/，读取 /root/.openclaw/；dudumd 身份下，~ 等于 /home/dudumd/，读取 /home/dudumd/.openclaw/。不需要改任何配置，切换用户即可。

接下来还要处理三份内容：openclaw.json、sessions 与 logs。重点是 openclaw.json，里面还残留着 root 的路径，需要全部替换成你的 /home/dudumd/ 路径。

在 Ubuntu 终端里执行下面这段 Python 脚本批量替换：

```python
python3 - <<'PY'

import json

from pathlib import Path

p = Path('/home/dudumd/.openclaw/openclaw.json')

obj = json.loads(p.read_text())

s = json.dumps(obj, ensure_ascii=False)

s = s.replace('/root/.openclaw/workspace', '/home/dudumd/.openclaw/workspace')

s = s.replace('/root/.openclaw/extensions/feishu', '/home/dudumd/.openclaw/extensions/feishu')

obj = json.loads(s)

p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')

print('fixed openclaw.json')

PY
```

然后清理并重建 sessions 与 logs：

```bash
rm -rf /home/dudumd/.openclaw/agents/main/sessions
rm -rf /home/dudumd/.openclaw/logs
mkdir -p /home/dudumd/.openclaw/agents/main/sessions
mkdir -p /home/dudumd/.openclaw/logs
```

搞定之后重启 OpenClaw：

```bash
openclaw gateway
```

关于工作区的位置，建议把 OpenClaw 的工作区、脚本、Skill 和临时文件都统一放在 WSL2 自己的目录中。可以先建立：

```bash
mkdir -p ~/workspace
mkdir -p ~/.openclaw
```

通俗来讲，~/workspace 是你实际操作的区域，而 ~/.openclaw 是 OpenClaw 专属的数据目录。

尽量避免把这些内容放在 Windows 那边的文件夹里。即使你之后因为特殊情况重新打开挂载，也不要把工作区丢进 Windows 盘符，比如 /mnt/c/Users/你的名字/Desktop 或 /mnt/c/Users/你的名字/Documents。我们这么折腾，核心目的就是让 OpenClaw 尽量远离 Windows 主文件系统。

若要在 Windows 和 WSL2 之间交换文件，最稳妥的做法是什么？答案是：无需重新挂载，Windows 原生就能直接访问 WSL2 的文件。

操作方式是通过 \\wsl$\ 进入。在 Windows 资源管理器的地址栏输入：

```
\\wsl$\Ubuntu\home\dudumd\.openclaw\
```

把 dudumd 换成你自己的 Linux 用户名，就能看到 WSL2 里 OpenClaw 的全部文件。

而且这是双向的：

- 从 Windows 把文件复制粘贴进 WSL2 目录 ✅
- 从 WSL2 目录把文件复制粘贴到 Windows ✅

建议将该路径右键固定到“快速访问”，以后随时都能打开。

也有人会问，我在 D 盘建个共享文件夹，再挂载进 WSL2 可以吗？技术上行得通，但会带来两个问题：重新挂载等同于把 Windows 文件再次暴露给 WSL2 内的程序；WSL2 经 /mnt/ 访问 Windows 文件，性能会下降 3-5 倍。

\\wsl$\ 方案的精妙之处在于方向相反：是你在 Windows 侧主动去查看 WSL2 的文件；WSL2 内的程序无法反向访问 Windows，隔离关系没有被打破；文件实际存放在 Linux 文件系统里，读写效率最高。

说得更直白些：你不是把家门钥匙交给 OpenClaw，而是自己拿着钥匙去它的房间取东西。主动权始终掌握在你手中。

这个方案特别适合哪些人？主要有三类：

- 对文件安全敏感，担心误删、误改或误操作；
- 准备深入探索 Skill 生态，因为很多 Skill 在 Linux 环境里体验更好；
- 团队内部要推广 OpenClaw，推荐方案时不仅要考虑“我能装上”，还要考虑“别人敢不敢用”。

WSL2 这套组合，正好把“可用性”和“安全感”都补齐了，让大家在 Windows 电脑上畅快使用，又不用担心安全问题。

最后总结一下。如果你只是想在 Windows 上尽快安装 OpenClaw，原生安装当然更直接。但如果你还关注 Skill 兼容性、Linux 工具链、文件隔离和误删风险，我更推荐这套组合：

**Windows + WSL2 + Ubuntu + OpenClaw + 关闭自动挂载 + 普通用户运行 + \\wsl$\ 文件访问**

这套方案不一定是最快捷的，但很可能是长期最省心的。

送你一句话：真正让人安心的，不是 AI 永远不出错，而是就算它出错，也碰不到你的家底。

或者更直接点：与其希望工具永远听话，不如先把它关进你能承受风险的边界里。

如果你也打算在 Windows 上长期使用 OpenClaw，别只图省一步，先把环境搭稳，后面会轻松很多。