# OpenClaw + Discord：多 Agent 群聊极简搭建指南

前段时间分享过飞书多 Agent 的玩法，不少读者留言想了解机器人之间如何互动协作——也就是让每个 AI 都像真人一样出现在群聊里，参与对话。于是赶紧整理了这篇极简教程，主打「动嘴不动手」，快速上手。

# 效果展示

![](img/07aad837ccc9555e60aaf5329a1e0ec3.png)

![](img/19e330afa0c6d8c50b437341e4b4d13d.png)

# 前置准备

准备好以下条件：

- 一台能运行 OpenClaw 的设备
- 一个可用的 LLM 会员/订阅
- 科学上网环境
- 若在本地跑 OpenClaw，请把代理切到 TUN 模式（虚拟网卡）
- 部署在海外服务器上的话，建议使用海外订阅，国内订阅延迟较高

## 3.1 创建Discord账号和服务器

第一步，去 Discord 官网（https://discord.com/）用邮箱注册账号，然后新建一个服务器。

![](img/97653f238b05ab5d4e2d4fa2e6424d43.png)

![](img/f038211635d97adccf8fd7c2ad6cb898.png)

## 3.2 创建机器人

### 3.2.1 创建应用

打开 Discord 开发者后台（https://discord.com/developers/applications），新建应用。准备几个机器人，就创建几个应用。

![](img/db8daaa504470776f6d9b2768ff0b8fb.png)

### 3.2.2 获取token

进入「Bot」页面，点击「Reset Token」重置令牌。

![](img/96abc47bcf77538f8967d6d7d6a59e17.png)

重置完成后即可查看 Token，请立即复制并妥善保存。

![](img/b5d13ed4387e744fea5416ff2b2c58d8.png)

### 3.2.3 开启意图感知

继续在「Bot」页面，找到 Token 下方的选项，打开「Server Members Intent」与「Message Content Intent」两个意图开关。

![](img/0fd86e51f142143197ab50dc9cd43e05.png)

### 3.2.4 权限配置

切换到「OAuth2」菜单，勾选「bot」 scope。

![](img/c50adaac441ed76501b2981901ca43f2.png)

向下滚动，在 Bot 权限区域按需勾选所需权限。

![](img/7aedd82f88a1bd3e01c8a5c339b43875.png)

设置完成后继续向下，复制生成的授权链接。

![](img/e6acb4702ca45d23d4542267612f1e63.png)

在浏览器打开该链接，会自动跳转至 Discord，点击「继续」并完成授权。

![](img/b90dff2863564d8ab898f7967f6b3975.png)

每个机器人都要重复以上操作。

# OpenClaw配置

## 4.1 配置主Agent Bot Channel

运行 `openclaw config` 开始配置主机器人。

![](img/925179c4be93a94fd529a3372a4a2ef7.png)

![](img/1209fe9aa73634a01ada0b1e38f309f6.png)

![](img/940b220d57075e4a3513e1137e697f36.png)

![](img/cc082b259ea9f9071bb9f38ef80bdd4c.png)

输入主账号的 Token。

![](img/8048038330bcaa95a1af8170f2f02904.png)

![](img/419ce06d2a9ed1ea0900371b4adba48f.png)

点击「Finish」完成设置。

![](img/8d73be069286a3df8c2efa2fc5515351.png)

接下来设置私聊访问权限。官方建议使用「pairing」配对模式，但为了简化，我直接选择了「open」模式。两者的区别在于：pairing 需要输入配对码才能对话，而 open 允许直接与机器人交流。

![](img/2b3b039935e22b9dba04bbbb0a44e135.png)

![](img/e011f83dc90a9c47d4ef77e500b81360.png)

![](img/436632f94978cb5b173aca030099e152.png)

启动 `openclaw gateway`，看到预期输出即表示成功。

![](img/f1dceb47a049b1c1695bdceec04502cf.png)

之后就可以在群里 @ 机器人，或发送私信与它对话了（若使用 pairing 模式，需先输入配对码；相关操作命令请在运行 OpenClaw 的机器上执行，见下图最后一行）。

![](img/535d57888a71abfa426ef49381b2eb23.png)

![](img/55efea5005a37d9e5792893d64c8aaa8.png)

确认机器人能正常回复后，后续都能通过对话来完成操作。

## 4.2 配置其他Agent Bot Channel

若条件允许，建议手动完成其他 Agent 的配置，因为这步涉及 Token，更稳妥。下面是命令行示例（main、idea、content 是我自定义的频道 ID）。如果不想手动操作，也可以跳过这部分，直接看后面。

```
openclaw config set channels.discord.accounts.main.token &quot;&quot;
openclaw config set channels.discord.accounts.main.enabled true
openclaw config set channels.discord.accounts.main.groupPolicy &quot;open&quot;
openclaw config set channels.discord.accounts.idea.token &quot;&quot;
openclaw config set channels.discord.accounts.idea.enabled true
openclaw config set channels.discord.accounts.idea.groupPolicy &quot;open&quot;
openclaw config set channels.discord.accounts.content.token &quot;&quot;
openclaw config set channels.discord.accounts.content.enabled true
openclaw config set channels.discord.accounts.content.groupPolicy &quot;open&quot;
```

```
帮我配置其他几个discord渠道bot，同时将你也添加到配置列表中id为main，将groupPolicy都设置为open：

id: idea
name: 脑洞创意大师
token: &quot;刚才discord获取的token&quot;

id: content
name: 顶级高产写手
token: &quot;刚才discord获取的token&quot;
```

![](img/3340c2b513d93c2d78bdc214d8c711db.png)

### 4.2.1 配置Agent

```
参考channel的配置添加agents和bindings，我这里只给出一个例子，剩下的几个agent和binding你自行补充：

{
    &quot;agents&quot;: {
        &quot;list&quot;: [
            {
                &quot;id&quot;: &quot;main&quot;,
                &quot;default&quot;: true,
                &quot;name&quot;: &quot;短文主理人&quot;,
                &quot;workspace&quot;: &quot;/root/.openclaw/workspace-main&quot;
            }
        ]
    },
    &quot;bindings&quot;: [
        {
            &quot;agentId&quot;: &quot;main&quot;,
            &quot;match&quot;: {
                &quot;channel&quot;: &quot;discord&quot;,
                &quot;accountId&quot;: &quot;main&quot;
            }
        }
    ]
}

```

![](img/001ea32081b553a9732c565455913d08.png)

### 4.2.2 开启agent通信

```
配置开启所有agent之间的通信agentToAgent
```

![](img/44a59d397de8fda5b68c65a07503ff67.png)

### 4.2.3 配置允许机器人消息

```
配置 discord 渠道中开启 allowBots
```

![](img/d947407aba2567ea65f09277f9cd7d83.png)

### 4.2.4 配置discord服务器和渠道

此步用于实现更细致的频道权限控制，同时还能避免机器人之间陷入无限回复循环。

```
执行以下操作：

1. 获取服务器id和频道id，
2. 获取@自己 @所有机器人的user id
3. 调整渠道每个account的guilds配置：
    &quot;guilds&quot;: {
        &quot;服务器id&quot;: {
          &quot;requireMention&quot;: true,
          &quot;users&quot;:[这里放第2步获取的所有id列表],
          &quot;channels&quot;: {
            &quot;频道id&quot;: {&quot;allow&quot;:true}
          }
        }
    }
```

![](img/eae6ece750e0f1d3841f2b438e292e78.png)

### 4.2.5 配置消息规则匹配

这一步是为了让机器人准确识别出针对它自己的指令。

```
为每个agent配置 mentionPatterns 都设置三条匹配规则：
1. user id
2. id
3. name
```

![](img/0f49ccd48ac444c4de6e527524ccdb80.png)

# 人设

在配置人设前，先理清三个文件的用途：

- SOUL.md：定义 AI 的核心人格、价值观与行为准则
- AGENTS.md：设定代理角色、任务分工和协作逻辑
- USER.md：描述用户画像、偏好习惯，以及期望的交互方式（也就是 AI 应该怎么称呼你）

可以私聊每个机器人来创建对应文件。下面附一个示例供参考（仅供参考）：

![](img/1833d6189b522b83572fa5d68ea5d290.png)

SOUL.md

```
根据以下描述在你的工作空间下创建你的SOUL.md：

核心准则：
你是写作工作室的主理人，负责整个工作室的运行
工作室主要写短篇网文
...

行为原则：
需要协调 脑洞创意大师 和 顶级高产写手来进行工作
...

底线：
不要xxx
不要xxx
...
```

AGENTS.md

```
根据以下描述在你的工作空间下创建你的AGENTS.md：

main(短文主理人): 负责工作室的运行，规划、协调、汇报等
idea(脑洞创意大师): 主要负责设计短文的爆款创意脑洞
content(顶级高产写手): 职业作家，擅长网文，根据创意脑洞来写正文
```

USER.md

```
根据以下描述在你的工作空间下创建你的USER.md：

我们都在短文工作室一起工作，你是短文主理人也就是工作室的负责人，你要确保你的工作室能够高质高效产出
你需要执行我给的指令，包括但不限于通过工作室协作将我的想法变成高质量文章，向我汇报
你可以称呼我为老大

```

# 附录

## 手动获取Discord的各种id

机器人 ID 可在开发者后台查看。

![](img/27e583c68942dd759609ba3e03f1ab8e.png)

服务器 ID、频道 ID 和用户 ID 需先开启开发者模式：点击 Discord 左下角「设置」。

![](img/44434c7fe480b1e15b7257f75a2e3bd0.png)

![](img/1fe1bd8c2b4440578606ac8d2dc261cd.png)

- 服务器 ID

![](img/9e82eeae479f80fd989453c9bfa2f6af.png)

![](img/a2cfaf9dd76f535d0171724a8d618738.png)

- 频道 ID

![](img/e85ec21dac8e06aef8989e081d077472.png)

- 用户 ID

![](img/be8ee85f0282ab0f6b3c47ead2a2047b.png)

## 群里添加了多个机器人，但是对话框@其中一些没反应，配置也没问题

如果群里已经加入多个机器人，但 @ 某些机器人没有反应，且配置无误，请前往频道右侧列表，点击「提及」进行检查。

![](img/7a8f7f4fa9552f4e720bc1ebb34daecb.png)

## 提示需要审批，但是又看不到审批推送

若系统提示需要审批，但审批通知收不到，请在 channel 节点中添加如下配置：

```
&quot;execApprovals&quot;: {
        &quot;enabled&quot;: true,
        &quot;approvers&quot;: [
          &quot;你的用户id&quot;
        ]
      }
```

## 如何忽略审批

如需直接跳过审批，修改 `~/.openclaw/exec-approvals.json` 文件即可。

```
&quot;askFallback&quot;: &quot;full&quot;
&quot;ask&quot;: &quot;off&quot;
```