# 零成本上云！OpenClaw 云端部署保姆级教程

各位正在寻找突破的朋友，大家好，我是鹿先森，祝开工大吉，一路破局！

最近破局圈子里，大家最关注的大概就是 OpenClaw。之前发布的本地部署教程引发了不错的反响，甚至到了除夕夜零点，群里还有小伙伴在疯狂讨论怎么上手。这得感谢洋哥分享的一段话，正是那番话深深打动我，让我在大年初一就关起门来潜心钻研，推掉所有应酬，全力攻克 OpenClaw 的各种玩法。事实证明，春节假期的付出是值得的。这篇熬夜整理出来的教程，直接给公众号带来了 5000+ 的涨粉（再次感谢洋哥春节期间的电话指导～）。

今天把这份《OpenClaw 云服务器免费部署实操指南》分享给大家，希望能帮大家少走弯路，早日把这个超级 AI 助理用起来！#OpenClaw# #AI编程# #AI工具#

---

## 为什么推荐云端？

在和社群朋友交流时，我发现一个普遍痛点：本地搭建太慢，还对电脑配置有要求。有的朋友用的是老旧的 Windows 7，插件都装不上；有的朋友觉得必须让电脑 24 小时开机才能用，又费电又不方便。

为了解决这些问题，我春节期间连夜整理了这篇《OpenClaw 零成本云端部署实操指南》，大概读 10 分钟，建议收藏慢慢看。

不用让电脑 24 小时开机，也不需要高性能显卡，只需要一次性操作，把 OpenClaw 搬到云端，又稳又免费！哪怕不懂技术，跟着步骤走，新手也能轻松上手。

本教程零基础照做，只要几个步骤，就能拥有你的专属超级 AI 助手。

## OpenClaw 是什么？

很多朋友只听过 ChatGPT 或 DeepSeek，对 OpenClaw 比较陌生。简单来说，OpenClaw 就是一个既能陪你聊天，又能自主执行复杂任务的 7×24 小时超级数字员工。

这里想跟大家分享洋哥的一段话。也正是受这段话的启发，我整个春节假期放弃了休息与走亲访友，义无反顾地 All in 探索 OpenClaw 的各种玩法。这份死磕产出的教程，也为我的公众号带来了 5000+ 的涨粉，再次感谢洋哥春节期间的电话指导～

OpenClaw 能帮大家干的事远比想象的多。

它可以同时守着微信、QQ、飞书、Telegram，24 小时秒回。

你出门在外，手机发句话就能打开家里电脑的文件、启动程序。

你想做个网站，跟它说一句，它自己写代码、设计页面、上线发布，全程不用你动手。

你还可以用它组一支 AI 团队，一个管写文章、一个管技术、一个管运营，像真公司一样分工干活。

它能帮你每天盯热点、查信息、写公众号文章，还能模仿你喜欢的博主风格。

跟普通 AI 不一样，它有长期记忆，记得你是谁、在做什么。

你设好时间，它到点主动催你干活。画图、数据分析、做出海、管社交媒体，几千个技能装上就能用。这一切的成本，一天不到一杯咖啡的钱。

## 它是怎么运作的？

OpenClaw 的核心逻辑，是把 AI 从“网页里的对话框”解放出来，不需要安装任何新 App，通过你常用的聊天软件（比如飞书、微信、QQ 等）来指挥它干活。

它不仅能秒回天气查询或周报撰写，更厉害的是它具备了“动手能力”，能 7x24 小时帮你整理文件、爬取数据甚至写代码改 Bug，真正实现了从“陪聊”到“做事”的进化。

通过“OpenClaw + 大模型 + 聊天软件”的组合，为你打造一个完全免费、随时待命的专属超级 AI 助理。

最棒的是这套方案高度灵活，不仅支持本地或云端部署，大模型和聊天平台也能随心切换，怎么顺手怎么来。

整体部署思路如下：

BcXjbhAabosjSnxLU5fcPI6InsM.png

接下来我们正式开始~

---

## 安装步骤

### 第一阶段：0 元领取腾讯云服务器

这步主要是“薅”腾讯云的羊毛，通过 CodeBuddy 的活动来领，前提是必须是新用户且实名认证。

CodeBuddy 是个编程领域的开发工具，对本次教程不重要，我们只是借它来领服务器。

CodeBuddy 活动地址：https://www.codebuddy.cn/promotion/?ref=nbwhuavovbd

注：不下载 CodeBuddy 也能免费领，只是这样只能领 1 个月时长，活跃 7 天还能再延期 2 个月。

具体操作：

1. 点右上角登录，微信扫码登录。

Qmlnb2Sf3osBsNxy6LHcknRWnye.png

2. 微信扫码授权后，系统会跳到手机号绑定环节，按提示接收并输入验证码完成绑定。

WmiWbmc9Ko4cJyxX3fCc5dWAnOc.png

3. 回到活动页面，点“立即领奖”。

SiT2bU7BBoowtZxhYGVcfYvEnyd.png

TcXYbAlj5ovkA2xRmy8cwy3Mnyb.png

4. 系统会自动跳到 CodeBuddy 官网并开始下载安装包，如果没自动触发，就点页面右上角的“下载”按钮手动获取。

Qt54bO8OboDnjAxa8pLclv7mnch.png

5. 安装软件：打开本地下载文件夹，找安装包双击运行。在安装向导里勾选“我同意此协议”，一路点“下一步”，最后点“安装”，等完成就行。

DQIhbD7OUo3bgfxTFgfcjBymnNg.png

VecEbLfJQooxYIxOPYbczz7tnbk.png

Uawwb0DAhogwZ4xNuBjcqTs6nLg.png

GR1gb0xNAojARoxdJrTcSPpfnvf.png

6. 客户端登录：安装完启动 CodeBuddy，点界面上的“登录”按钮。（注意是在 CodeBuddy 内部打开的浏览器）

Enb5bFXTMoGJkgxzDyoceRJGn4e.png

系统会自动跳转浏览器授权，选“个人版”。

FTPrbJee4oHAw0xIzSmcBKINnfb.png

验证通过就登录成功了。

FCSgb9fbqoAUH9xCgRfcmBVCnVc.png

网页授权完成后自动返回客户端，出现下面界面就代表登录成功。

CWKxbbPVpoiayMxfnQ2c9Ftpntf.png

7. 再次领奖：回到网页活动页，再点“立即领奖”，允许浏览器调起 CodeBuddy 客户端。

W4K8byJqCoRFvmx9j5CcxCV1ncU.png

客户端右上角点“立即领取”。如果弹出“是否打开外部网站”提示，务必点“打开”。

N2xpbkCSRo4ytjxPfUdcSzD7nue.png

NlUrb67NLos369xbQ3IcQCghnEc.png

系统会跳回网页端，最后一次点“立即领取”，按指引完成微信授权登录。

KsGSbwBxCoSxINxQoeKcVDEun2e.png

接下来这部分需要在 CodeBuddy 内部浏览器完成：

DjoZbLcpmo6m8HxHYR0cq8Henvh.png

TJFBbdvyZoL0ycxfUQ8ctOT0nyf.png

D2INbeYnwoW4M7xPmYQcq3rMn5g.png

重点来了：买配置

往下滑，找“轻量应用服务器”专区，选第一个配置（2 核 2G 4M），点“立即购买”。

EDjmbRAreopfjYxgLRqchYlAnoe.png

区域建议选离你物理位置最近的城市（我选的是北京），镜像保持默认或按需选，点“立即购买”。

ZTsMbZA8ionavLxKnNJcznWCnbc.png

确认订单金额是 0 元，默认勾选“余额支付”（不用真的扣钱），直接点“确认支付”。

YAqCbc4LqoEOOZxX2yOc2SNKnCc.png

这样服务器就到手了。

### 第二阶段：服务器初始化与重装系统（关键）

1. 看状态

付完款后，点左上角“服务器”菜单，这时候实例状态显示“创建中”。

RxCqboWpVoa37cxj3GycTmgDnFh.png

找不到地址可以点这个链接：https://console.cloud.tencent.com/lighthouse/instance/index?rid=4

ENMdbaJQZobxzlxifODctuVOnSb.png

等个 1~2 分钟，状态变成“运行中”，服务器就创建成功了。

CFmIbsbZ0oqwCxxJ1oycVaRAnqf.png

2. 重装系统（关键）

实例卡片右上角点“...”，选“重装系统”。

HzCObQGqOova8LxtMeHcT3CanMb.png

镜像选“使用应用模板”，找到并勾选 OpenClaw。

LhjzbGLO9oQkbaxGo8fc2Sn0nUg.png

设置凭证：设个复杂的服务器密码，一定要记住。

OHsXbmWHKoPeYoxcRYKcUGJfnUg.png

确认重装，勾选“无需备份，直接重装”，点确定，微信扫码验证。

3. 进控制面板

等大约 2 分钟，实例状态变成“运行中”后，点实例名称进详情页。点顶部“应用管理”标签页，这里就是 OpenClaw 的核心控制台，接下来的模型连接和通道配置都在这里完成。

G7V5bhP2IoKhsXxHcBtcE0CTnZb.png

腾讯云控制台提供的 OpenClaw 可视化配置对小白还是挺友好的。

### 第三阶段：OpenClaw 模型配置

目前支持腾讯混元、腾讯云 DeepSeek、MiniMax、千问等国内大模型，本教程推荐用智谱 AI，中文理解好，关键是新用户赠送 2000 万免费 Token。

怎么拿智谱 API Key：

去智谱开放平台注册账号。

👉 注册链接：https://www.bigmodel.cn/glm-coding?ic=SKWP5KUA95

image.png

手机号验证码登录。

image.png

登录后会看到这个界面，2000 万 tokens 体验包就到手了。如果没弹出，说明你是老号之前领过。

image.png

可以在“财务-资源包管理-我的资源包”查看，有很多资源包，按次数的、按时间按量的都有。https://www.bigmodel.cn/console/overview

image.png

可以用默认的 API Key，也可以自己创建。如果 2000 万用完了，可以自己充值，然后添加新的 API Key，点右上角 API Key。输入名称，确定。

image.png

这样能给不同应用用不同的 API Key，达到隔离效果，统计也更精准。

配置 OpenClaw

回到腾讯云服务器的“应用管理”面板。

模型厂商：选智谱 AI

API Key：粘贴刚才复制的 Key

模型名称：填 GLM-4.5-Air

选 GLM-4.5Air（跟赠送额度里的其中一个对应），最后点“添加并应用”，OpenClaw 会自动重启。

image.png

点“添加并应用”，等片刻，右上角出现“模型添加应用成功”提示，模型配置就完成了。

IQL5bM2ebolircxvziDcqkYUnTc.png

注意：有多个厂商的 API Key 可以一键切换，很丝滑。

BWYeb92HeohsIzxxWDAclEjCnac.png

### 第四阶段：渠道集成（配置飞书机器人）

打开飞书开发者后台 https://open.feishu.cn

YYWEb4i0voUiQnxAlzbc8PPSn9T.png

1. 创建企业自建应用

CHgjb5G4LoeQU1xuBpvcEeARnRg.png

填信息：输入应用名称（比如“鹿先森超级 AI 助手”）、描述，点“创建”。

ZVxMbLWpYovSSNxVUNrcxPq8nLd.png

2. 拿应用凭证（App ID & Secret）

进应用详情页后，左侧菜单点“凭据与基础信息”。这里有两个核心数据，立刻复制保存到记事本（后面配服务器要用）：

App ID：应用唯一标识（比如 cli_a91e3d...）

App Secret：应用密钥（比如 Qt4sv5CA...）

TPdobjn6com3poxGUWccsfGwn7f.png

3. 给应用加机器人

左侧导航栏找“添加应用能力”。点“机器人”卡片后的“添加”。

MTm8bvM9Zo72ewxh6NccRagJnLc.png

加完后，左侧菜单会多一个“机器人”选项，代表你的应用已经有对话能力。

PrZ8bVDztoXMWsx9egOcQHjEnLb.png

4. 配置权限（关键）

为了让机器人能收发消息，必须开通相关权限。

点左侧“权限管理”-“开通权限”。

UOERbzUtxoGdYxxngexcSz4Ongh.png

权限搜索框输入 im:（注意冒号是英文）。

批量开通：勾选搜出来所有跟“即时通讯”有关的权限（比如获取单聊/群聊消息、发送消息等），点“批量开通”并确认。

DIbybGRUcomQzOxy54hcXnofnHd.png

5. 发布第一个版本

点左侧菜单的“版本管理与发布”，点右上角的“创建版本”按钮。

LmchbdkfwoSBe3x4R6ccjyFUnNc.png

设应用版本号（格式必须是 x.x.x.0.0），更新说明随便填，比如“初次发布”或“鹿先森超级 AI 助手第一次发布”。

F4vKb68QUoXMawx7LskcI02Ynkg.png

注意：只有企业版允许加到群聊。

保存后页面会弹窗提示确认提交发布申请，点“确认发布”。飞书客户端就会收到一条消息。企业飞书需要管理员审批，个人飞书通常自动通过。

T6WobwBxgozesdxANREcSTgznRe.png

WkUNbJIkhonxX8xiAfycDkhYnOf.png

填回凭证，完成对接

回到腾讯云控制台（https://console.cloud.tencent.com/lighthouse/instance/index?rid=4），点你的服务器卡片，再进“应用管理”页面。

配置通信通道（Channel）：找到“Channel 配置”区域，选“飞书”。把之前飞书后台保存的 App ID 和 App Secret 准确填进对应输入框。点下方“添加并应用”。

留意右上角弹出的“配置成功”绿色提示框。一旦出现，说明 OpenClaw 已经成功接管你的飞书应用！

回填上面保存的 App ID，App Secret，点“添加并应用”，右上角会滑出来“配置成功”。

CzLgbnSSUo4Q5zxlyv2ci3ywn0g.png

接下来你可以在飞书浏览器或客户端搜你的机器人名字，开始对话。

LEPNbew11ooZLuxWsz7cRECmn4f.png

如果没猜错，这时候你下面没有对话输入框。

BTsFbHvb5oAC8Rxey0Ncg1yNnbb.png

这时候需要回到飞书后台配置事件与回调。

### 最后一环：配置事件与回调

再次回到飞书开发者后台：

事件与回调 -> 事件配置 -> 订阅方式 -> 使用长链接 -> 保存

DQfBbUgI9oPTmDxCDixcyZiPncf.png

事件与回调 -> 事件配置 -> 添加事件 -> 搜索“接收消息” -> 勾选保存

image.png

事件与回调 -> 回调配置 -> 订阅方式 -> 使用长链接 -> 保存

OdLTb3eLzolhf1xpgPFcpwzfnGd.png

注意：在飞书开放平台改任何配置（比如加权限、配事件）后，不会立即生效，必须重新创建版本发布。

LSxLbZUSIosX5Tx6TTvcYjIvnQb.png

创建版本 -> 填版本号 -> 填更新说明 -> 保存

QDIcbEWlCovmVfxBN35c3rJbnKP.png

### 第五步：联调与最终测试

回到飞书客户端，再搜并打开你的机器人对话窗口。这时候底部的输入框已经解锁可用，不再是灰色或不可交互状态。

KhocbIf6NottOSxHrI8cTsuDnIg.png

现在试着发句“你好”，开启你的 AI 助理之旅吧！

IjujbAfqkoSmY4xqnGfcQT8Tnqg.png

完美收工~

这套流程走下来，虽然比本地部署稍微麻烦一点，但绝对值回票价！

最后展示一下它的“实战能力”，我让鹿先森超级 AI 助手帮我给这篇教程起几个标题，大家觉得哪个好？

我刚刚熬夜爆肝一篇教程，请你帮我写一个爆款标题，文章内容如下：~~~~

B6tgb1aLdoDBoixDTJbclJoMn0f.png

但这仅仅是 OpenClaw 的冰山一角！

现在我已经把它全面加入到我的自媒体创作流程中了。

image.png

image.png

---

## OpenClaw 核心答疑宝典（持续更新）

本文档只是针对上面这篇安装教程里容易碰到的问题，提供一些补充解决方案。

### 问题一：免费大模型 Token 怎么拿？

方法有不少，下面列几种常见的。

#### 方式一：零撸智谱 GLM-4，免费领 2000 万 Token

第一步：在智谱开放平台注册账号。

👉 注册地址：https://www.bigmodel.cn/glm-coding?ic=SKWP5KUA95

image.png

用手机号验证码登录。

image.png

第二步：登录之后会出现这个界面，2000 万 tokens 体验包就到手了。要是没弹出来，说明你是老账号，之前已经领过。

image.png

可以去“财务-资源包管理-我的资源包”看看，里面会有很多资源包，有按次算的，也有按时间和按量算的。https://www.bigmodel.cn/console/overview

image.png

可以用默认的 API Key，也可以自己新建一个。