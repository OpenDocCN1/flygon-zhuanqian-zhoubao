# OpenClaw配置Discord多Agent协作交互版

> 来源：[https://my.feishu.cn/docx/EweMdgtW6ovh0LxTJIfcPG1xnie](https://my.feishu.cn/docx/EweMdgtW6ovh0LxTJIfcPG1xnie)

之前写了飞书的多agent的文章，有小伙伴提到了bot之间写作互相交互的方式

就是机器人全员露脸，和人一样在群里对话沟通

然后我就火速更了这篇，仍然是极简教程，能动嘴尽量不动手

# 效果展示

![](img/07aad837ccc9555e60aaf5329a1e0ec3.png)

![](img/19e330afa0c6d8c50b437341e4b4d13d.png)

# 前置准备

+   一个运行openclaw的机器

+   一个LLM订阅

+   科学上网

+   如果运行OpenClaw的是本地机器需要将梯子开启TUN（虚拟网卡模式）

+   如果是海外的服务器，更推荐使用海外的订阅，用国内订阅延迟会比较高

# 配置Discord

## 3.1 创建Discord账号和服务器

1.  访问官网使用邮箱注册即可：https://discord.com/

1.  创建服务器

![](img/97653f238b05ab5d4e2d4fa2e6424d43.png)

![](img/f038211635d97adccf8fd7c2ad6cb898.png)

## 3.2 创建机器人

### 3.2.1 创建应用

1.  进入开发者后台： https://discord.com/developers/applications

1.  创建应用，需要几个bot就创建几个应用

![](img/db8daaa504470776f6d9b2768ff0b8fb.png)

### 3.2.2 获取token

进入 Bot 菜单点击重置Token： Reset Token

![](img/96abc47bcf77538f8967d6d7d6a59e17.png)

重置之后就可以看到token了，复制保存下来

![](img/b5d13ed4387e744fea5416ff2b2c58d8.png)

### 3.2.3 开启意图感知

还是Bot菜单，在Token的下方

开启 Server Members Intent 和 Message Content Intent

![](img/0fd86e51f142143197ab50dc9cd43e05.png)

### 3.2.4 权限配置

1.  进入OAuth2菜单

1.  勾选bot

![](img/c50adaac441ed76501b2981901ca43f2.png)

1.  向下滑，然后勾选Bot权限

![](img/7aedd82f88a1bd3e01c8a5c339b43875.png)

1.  勾选完成后再向下滑，复制URL

![](img/e6acb4702ca45d23d4542267612f1e63.png)

1.  复制之后在浏览器中打开，会自动跳转到discord中，然后点继续和授权即可

![](img/b90dff2863564d8ab898f7967f6b3975.png)

1.  每个机器人都重复一遍

# OpenClaw配置

## 4.1 配置主Agent Bot Channel

1.  运行 openclaw config 配置主bot

![](img/925179c4be93a94fd529a3372a4a2ef7.png)

![](img/1209fe9aa73634a01ada0b1e38f309f6.png)

![](img/940b220d57075e4a3513e1137e697f36.png)

![](img/cc082b259ea9f9071bb9f38ef80bdd4c.png)

输入主账号的Token

![](img/8048038330bcaa95a1af8170f2f02904.png)

![](img/419ce06d2a9ed1ea0900371b4adba48f.png)

然后点击Finish

![](img/8d73be069286a3df8c2efa2fc5515351.png)

配置私聊访问权限（**注**意这里官方推荐 pairing，我为了省事直接设置为open了，使用pairing就是需要输入配对码，open就是可以直接和机器人对话）

![](img/2b3b039935e22b9dba04bbbb0a44e135.png)

![](img/e011f83dc90a9c47d4ef77e500b81360.png)

![](img/436632f94978cb5b173aca030099e152.png)

运行openclaw gateway启动，能看到这个内容就说明ok了

![](img/f1dceb47a049b1c1695bdceec04502cf.png)

然后就可以在群里艾特机器人或者私聊对话了（如果使用了paring，则输入配对码，下图最后一行在OpenClaw的机器上执行一下）

![](img/535d57888a71abfa426ef49381b2eb23.png)

![](img/55efea5005a37d9e5792893d64c8aaa8.png)

成功看到回复之后，接下来的事情就可以用嘴来操作了

## 4.2 配置其他Agent Bot Channel

有条件的话这一步仍然推荐手动配置，毕竟涉及到了token，命令行如下（main、idea、content是我给channel取的id）

如果不会或者实在不想手动执行，忽略命令行再往下看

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

这一步的目的是更细粒度的频道控制，同时也防止机器人之间的回复循环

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

这一步的目的是帮助机器人识别到和自己相关的指令

```
为每个agent配置 mentionPatterns 都设置三条匹配规则：
1. user id
2. id
3. name
```

![](img/0f49ccd48ac444c4de6e527524ccdb80.png)

# 人设

> 先了解一下几个配置文件的作用：

+   SOUL.md——定义AI的核心人格、价值观和行为准则

+   AGENTS.md——设置代理角色、任务分工和协作逻辑

+   USER.md——描述用户画像、偏好习惯和期望的交互方式（让ai怎么称呼你）

可以和每个bot私聊沟通创建对应文件，我这里贴出来其中一个例子，可以参考下方描述（仅供参考！）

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

机器人id在开发者后台

![](img/27e583c68942dd759609ba3e03f1ab8e.png)

服务器id、渠道id、用户id需要开启开发者模式

+   discord左下角，点击设置

![](img/44434c7fe480b1e15b7257f75a2e3bd0.png)

![](img/1fe1bd8c2b4440578606ac8d2dc261cd.png)

+   服务器id

![](img/9e82eeae479f80fd989453c9bfa2f6af.png)

![](img/a2cfaf9dd76f535d0171724a8d618738.png)

+   频道id

![](img/e85ec21dac8e06aef8989e081d077472.png)

+   用户id

![](img/be8ee85f0282ab0f6b3c47ead2a2047b.png)

## 群里添加了多个机器人，但是对话框@其中的一些没反应，配置也没问题

去频道中右侧列表点击提及

![](img/7a8f7f4fa9552f4e720bc1ebb34daecb.png)

## 提示需要审批，但是又看不到审批推送

channel节点添加如下配置：

```
&quot;execApprovals&quot;: {
        &quot;enabled&quot;: true,
        &quot;approvers&quot;: [
          &quot;你的用户id&quot;
        ]
      }
```

## 如何忽略审批

去改 ~/.openclaw/exec-approvals.json

```
&quot;askFallback&quot;: &quot;full&quot;
&quot;ask&quot;: &quot;off&quot;
```