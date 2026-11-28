# 24小时待命！我的 AI 私人助理 Clawdbot 部署全记录

嗨，我是XXX。最近我在服务器上部署了一个名为 Clawdbot 的 AI 助手，用下来觉得非常好用。它不是那种只会聊天的机器人，而是一个真正能替你办事的 AI 伙伴：能操作服务器、能收发邮件、能抓取推特动态，还能记住你说过的每一句话。

先让它自我介绍一下：

![](img/8ab2f785912cfea25ba225863578da02.png)

怎么样，介绍得够全面吧？这种智能程度，已经不能简单把它当作普通 AI 了。部署到服务器之后，它就是 7×24 小时待命，随时响应。

下面我把完整的搭建步骤分享给大家。

## 00 准备工作：你需要一台服务器

Clawdbot 最近很火，有人把它安装在 Mac Mini 上，直接操控 macOS。

不过我不太建议专门为此入手一台 Mac Mini（除非你预算充足）。

理由很简单：

- 普通服务器已经能覆盖它绝大部分功能
- Mac 上的浏览器自动化表现一般
- 服务器更稳定，支持 7×24 不间断运行

当然，你也可以把它装在自己的电脑上，但有几个不便：

- Windows 支持不够好
- 电脑做不到 24 小时开机
- 安全风险：它需要较高权限，万一误操作会有隐患

我使用的是 Hetzner 的服务器，配置 2 核 4G，每月约 5 美元，非常便宜：

[https://www.hetzner.com/](https://www.hetzner.com/)

![](img/e6acf57cdd3c05dea60c050ff44d2c79.png)

系统默认是 Ubuntu，非常适合部署 Clawdbot。

## 01 安装 Clawdbot（三条命令就够了）

第一步：安装 Node.js 22 及以上版本

```
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt-get install -y nodejs
```

第二步：全局安装 Clawdbot

```
sudo npm install -g clawdbot@latest
```

第三步：运行初始化向导

```
clawdbot onboard --install-daemon
```

向导会帮你配置：

- Anthropic、OpenAI 等模型的 API Key
- Telegram、WhatsApp 等聊天渠道
- 工作目录（默认 /root/clawd）

![](img/a607e00e05f77a097c70704d987c6014.png)

> 小提示：skills、hooks 等功能可以先跳过，以后按需添加。

配置完成后，启动服务：

```
clawdbot gateway start
```

如果暂时不接聊天渠道，可以直接在终端里对话：

```
clawdbot tui
```

## 02 接入 Telegram（手机随时能找到它）

这是我最推荐的方式——通过 Telegram 和 AI 对话，手机和电脑都能用。

具体步骤：

1. 打开 Telegram，搜索 @BotFather
2. 发送 /newbot，按提示起名（用户名必须以 bot 结尾）
3. 复制生成的 token（形如 123456789:ABCdef...）

![](img/24573efdad94bef79cb0a61fd998ac77.png)

把 token 告诉 AI，它会自动写入配置：

```
  {
    "channels": {
      "telegram": {
        "enabled": true,
        "botToken": "你的token",
        "dmPolicy": "pairing"
      }
    }
  }
```

接着在 Telegram 里获取配对码，发给 AI：

![](img/5c41f1f38625468899e1a375d4f2c19b.png)

AI 会帮你完成配对操作：

```
 clawdbot pairing approve telegram <配对码>
```

搞定！现在可以在 Telegram 里正常聊天了：

![](img/a5d5060be8d77a02e27947c9b3d3d34a.png)

接下来可以给它起个名字、讲讲你的故事，让它逐步了解你：

![](img/b3c98604aa080595c5fceba0b240bb07.png)

## 03 接入 Gmail（让 AI 帮你处理邮件）

这是我目前最想要的功能——在手机上回复海外邮件太痛苦了。

我直接让它完成 Gmail 接入：

![](img/0b0443f042c08597e8a48d3eaec45258.png)

现在它可以帮我：

- 整理收件箱
- 筛选重要邮件
- 起草回复

## 04 接入 Grok 搜索（比 Brave 更强）

官方建议用 Brave API 做搜索，但社区共识是：Grok 4.1 效果更好。

而且 Grok 还能搜 Twitter，相当于多了一个重要的社交媒体渠道。

直接告诉 AI：

```
对于搜索，你用 Grok 4.1 的 API 代替 Brave，
参考文档：https://docs.x.ai/docs/guides/tools/search-tools
我的 API Key 是 xxx
```

![](img/339db5e38efca76237684423d91d8093.png)

接入之后，它就具备了 Twitter 实时搜索能力：

![](img/b1276019d0cb42db25ad1546cd4bcc6e.png)

这比单纯的网页搜索要强得多。

## 05 关于 Token 消耗：接个便宜模型做兜底

说实话，Token 消耗还是挺快的。我的 Claude Pro 很快就超限了。

解决方案：接一个便宜的模型做备用，比如 MiniMax。日常对话走便宜模型，复杂任务再用 Claude，成本可控。

![](img/6d0ac78bdeabecfec5aa7f2fa1eecea1.png)

## 06 最强大的能力：记忆

这是我觉得 Clawdbot 最厉害的地方。

它的记忆不存在云端，而是存在本地 Markdown 文件里：

- 每日笔记：memory/YYYY-MM-DD.md，记录当天发生的事情
- 长期记忆：MEMORY.md，存放精炼后的重要信息、偏好、决策

每次新会话启动，它会自动读取记忆。定期还会自己整理、归档。

这意味着：

- 记忆不受上下文限制
- 成本几乎为零（只是读文件）
- 聊得越多，它越了解你

当 AI 知道了你的一切——习惯、偏好、说话方式——它就能：

- 帮你做决策
- 用你的口吻写文章
- 真正成为你的数字分身

写在最后

目前我的助手刚上线，很多 Skills 还没安装，后续我会继续分享实用场景。

就现在的体验来说，它对我的价值是：

**一个能操控服务器的 ChatGPT + 能处理邮件 + 能搜推特 + 有长期记忆**

我打算用它替代 ChatGPT 一段时间试试。而且手机 Telegram 随时能用，比在电脑前方便多了。