# 1分钱，把ClawdBot搬上云端





这段时间只要你在科技圈里晃一圈，就很难躲开 **ClawdBot**（后来改叫 Moltbot、OpenClaw）这个话题。上线没几周，它的 Star 数就一路狂飙，直接冲过十万大关，连 Andrej Karpathy 这样的硅谷技术标杆、还有一批头部投资人，都公开表达了看好。

![](img/4cea3e743aaa93caeaf543138d35a626.png)

**它凭什么这么受追捧？** 关键在于，ClawdBot 把“会聊天的机器人”升级成了“能办事的数字管家”。你面对的不再是一个网页上的输入框，而是这样一个存在：通过 **飞书、Telegram** 里的一条消息，它就能接手你的电脑，全天候替你回邮件、排日程，甚至啃下流程复杂的活儿——说白了，就是一个赛博版的分身。

热度一起来，连锁反应也跟着来了：Mac Mini 被抢到缺货，国内几家云厂商火速上线了点击即用的部署模板。

**可真正动手时，多数人卡在了同一道坎上：部署。** 作为一个爱折腾 AI 的人，我用最硬核的路子把整条链路走通了——**花 1 分钱，你就能拥有一台属于自己的云端 ClawdBot，并且接上国产阵营里最能打的 Kimi K2.5。**

硅谷大佬的顶配不用羡慕，这篇实操记录会一步步带你薅云资源的羊毛，用极低的成本攒出一个全能型私人助理。

### 一、准备工作：先把云端地基打好

**选型思路：** 挑百度云的特惠版，图的是“活得下去”和“试错便宜”。

**1. 开服务器：** 打开百度云官网。

![](img/861ebc23f4bd349b97eb7501254e42dd.png)

**2. 挑配置：** 点“立即部署”，锁定**特惠版（2核4G，200G SSD）**。带智能体，这套配置跑得稳，价钱也划算。

![](img/a23cea90f47a1f68bdcea758f819a9aa.png)

![](img/628befdb9603b84e33615356b453fd95.png)

![](img/9346cc7dee12fee85bb22d29386480e6.png)

**3. 系统初始化：** 付款结束，进控制台。

![](img/44ed5442b0f725bb778feca139c7f9e7.png)

![](img/d5e9a99a9aff288c49a2e32039b32867.png)

接下来两件事必须做：

1.  **改密码：** 设一个足够复杂的强密码。

2.    

![](img/af9b3c56f4459565282a759c63689c69.png)

![](img/7cfc77d01a2be0a102f54a2a4814a8c9.png)

1.  **登进系统：** 走 SSH，或者用控制台自带的远程登录。

![](img/302215215e0408be42492e9f55bda87b.png)

![](img/6f822ad0ce944c7a0f836325528fe549.png)

### 二、核心步骤：把 ClawdBot 的逻辑配明白

这一环相当于给智能体装大脑，而大脑要靠大模型来驱动。要做的事，是让 Kimi 的 API 和消息通道（TG / 飞书）对接起来。要是你手上已经有别的大模型，把配置换成对应那家的就行。

#### 1\. 拿到 Kimi API Key

1.  **买套餐：**Kimi 官网的价格页

2.  **建密钥：** 去控制台生成一串 sk-xxx，收好备用。

![](img/eb1506b3cb8e35464a9eeabf71a1c7d4.png)

#### 2\. 写入配置

登进服务器终端，用下面的命令做结构化写入。**（提醒：把代码里的 your-api-key 换成你自己的真实密钥）**

Bash

\# 配置模型供应方（Kimi K2.5）

clawdbot config set models '{

"mode": "merge",

"providers": {

"kimi": {

"baseUrl": "https://api.kimi.com/coding/",

"apiKey": "你的Kimi\_API\_Key",

"api": "anthropic-messages",

"models": \[

{

"id": "kimi-k2.5",

"name": "kimi-k2.5",

"reasoning": true,

"input": \["text", "image"\],

"contextWindow": 200000,

"maxTokens": 32768

}

\]

}

}

}'

\# 配置 Agent 默认行为

clawdbot config set agents '{

"defaults": {

"model": { "primary": "kimi/kimi-k2.5" },

"workspace": "/root/clawd",

"compaction": { "mode": "safeguard" },

"maxConcurrent": 4

}

}'

### 三、把你的沟通渠道接上

#### 渠道 A：Telegram（技术玩家、跨区沟通更顺手）

1.在 TG 里找 @BotFather，发一条 /newbot。

![](img/2e70c1374dfdc0c8157e8067904f752f.png)

2.起个名字，再定一个唯一 ID（结尾必须是 bot）。

![](img/bf75e3cae525a8b280afd20f1fd81be2.png)

3.把 API Token 存下来，填进 ClawdBot 的 channels 配置里。

####   

#### 渠道 B：飞书（国内办公、团队协作更合适）

1.进飞书开放平台，新建一个“自建应用”。

![](img/934fde112d5c33d3c71694392aad6915.png)

建好之后，在应用管理页里：

翻到“凭证与基础信息”，把 App ID 与 App Secret 抄下来，后面 Clawdbot 的身份校验要用它们。

![](img/2c385bfe23b6fa556d30ef32efd17cfe.png)

**2.打开机器人能力：** 在应用能力里勾上“机器人”。

![](img/e87e496379a68f8d0a15cd458cf78cc5.png)

**3.配权限：** im:message（收发消息）、im:chat（群管理）、contact:user.base（用户信息）这三项都要勾。

![](img/03da02976e10dd78d039c6a56fe1131a.png)

**4.配事件订阅：** 到“事件与回调”里启用**长连接**，再把 im.message.receive\_v1 加进来。

![](img/2aaac8639d948bcf84c4abb92d08242d.png)

**5.发布：** 建好版本并发出去，之后在飞书对话框里就能直接喊它干活。

![](img/9ef769058879476aa19bec97db3cb3b1.png)

### 四、启动与运行

配置都齐了，敲下引导命令：

Bash

clawdbot onboard

![](img/8bffb171cc249c209b25b325e75317ae.png)

顺着向导一步步走完

![](img/84734b9dbaa18cb3fbfe85265077a601.png)

![](img/fce5d4af9ebad14c3fd9e7088acb9f36.png)

![](img/3499c46d65056a9a184eecc47f382cda.png)

![](img/772ca1de2e821ff87eb97641785ddbba.png)

到这一步就大功告成，去飞书里给它派任务吧。

![](img/fc4bd117e9c444cc053cda7418fb13c0.png)