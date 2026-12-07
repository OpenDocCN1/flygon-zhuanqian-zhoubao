# 腾讯云轻量服务器配Hermes：从安装到开聊全流程







AI 这个圈子，最不缺的就是新面孔。OpenClaw 才热了两三个月，一个叫 Hermes（爱马仕）的 AI Agent 就冒了出来，抢走了不少目光。就连 OpenClaw 的作者 Peter Steinberger 也在推特上公开提问：Hermes 到底是个啥？

![](img/33dd4b7e6eec35a9f84659c71fd18095.png)

Hermes Agent 出自 Nous Research——一家在开源 AI 圈颇有分量的实验室。它早年靠微调开源大模型（Hermes 系列）打出名声；当模型能力逐渐触到天花板，团队判断真正的卡点在“落地执行”和“记忆留存”。于是 Hermes Agent 诞生了，定位相当明确：一个能陪你一起成长的智能体（An Agent That Grows With You），具备长期记忆、能自行产出新技能，属于可以全天候跑在任何平台上的自主 Agent。

从 2 月上线到现在，它已经迭代了 8 个版本，GitHub 上的 Star 数冲到 59k+，并且还在往上走。不少 OpenClaw 的老玩家上手 Hermes 之后，反倒觉得 OpenClaw 有点“笨”了。

原因在哪？

OpenClaw 的配置门槛高，劝退了一大批人；就算配通了，还得随时应付冒出来的各种毛病，工作流要自己搭、要自己一点点“喂”。它能干活，但怎么干，得你亲口交代清楚。

Hermes 的差异化就落在这里——自改进学习循环。任务收尾时它会自己复盘，把走过的路径、积累的经验、踩过的坑整理成 skill 文件存下来，下次遇到同类任务自动调用。这才是真正意义上的“自己长大”。

![](img/f0cd5cff98806570f73e47d159c2fedf.png)

那 OpenClaw 是不是就此失宠？倒也不是。

它爆火之后衍生出大量“虾”品种，配套的 skill 社区热闹又活跃，优质技能随手就能捡来用。而且“养虾”过程里那种“这是我自己的 AI”的归属感，别的东西替代不了。龙虾本身的能力依旧能打，还会越用越强——前提是你舍得投入时间去喂、去调教。

铺垫了这么多，想亲自试试 Hermes 的话，本地、Docker、VPS 三种装法都能选。考虑到圈里不少朋友用的是腾讯云，这篇就单独讲腾讯云上的部署方式。

# 腾讯云上装 Hermes 的具体步骤

### **1. 装上 Hermes**

先买一台（或者重装一台）轻量应用服务器，创建时走“应用模板”，在模板里挑 Hermes Agent。

![](img/e8912eb08a6337b62914c5d51b1f63e0.png)

装完之后，应用管理页面会把已安装的软件信息列出来。

![](img/656e2a6b9148b62dee990f9cdeeb7e22.png)

接下来进入配置环节。

### **2. 登录服务器**

在概览页点“免密登录”，一键进入实例。

![](img/e2ba8ab11812b8c2cc9135eab2c80043.png)

进去之后先确认当前用户是不是轻量云，不是的话执行：

su lighthouse

执行完成后：

![](img/4d9cbb151404d7d29fd80a9866caeca5.png)

再核对一下版本号和安装路径：

hermes version

![](img/37f0dea29337d59ead2ef942542bba1d.png)

### **3. 配置模型**

演示用的是 MiniMax Token Plan。

打开 MiniMax API 开放平台，选择 Token Plan：https://platform.minimaxi.com/subscribe/token-plan?code=JUQsmRL19X&source=link

挑一个合适的档位，比如 29 元的 Starter 套餐：

![](img/aafe22c26bf09dada1ac68c71645093a.png)

接着进“账户管理 - 套餐管理 - Token Plan Key”，点复制。

![](img/4d01216a29df82827144531e52cca38b.png)

回到服务器，敲入模型配置命令：

hermes model

按你想配的模型，选对应的序号：

![](img/f09fd87d325e0560107fc6ba652772de.png)

用键盘上下方向键把光标移到 MiniMax China，回车确认：

![](img/9799ca2fe39be4bd79daa9adaa353d5d.png)

把刚复制的 API Key 粘贴进去（输入时不会显示，粘一遍就行），回车确认。Base URL 填：https://api.minimaxi.com/anthropic

再用上下方向键挑选模型名称，比如 MiniMax-M2.7，回车确认。

![](img/5dd263c3b6484d97afd78cf2f6a95e51.png)

模型这块就配好了。

![](img/595fb7d255f169e0404bad44e0b27849.png)

### **4. 配置通道**

这里拿飞书举例。先打开飞书开放平台：https://open.feishu.cn/app?lang=zh-CN

点“创建企业自建应用”，填好名称和描述，点击创建：

![](img/badc1a5b6c72c0a4ae7cf9f9ec6dd85f.png)

添加机器人：

![](img/679e9f51878511bf2e36d6eeaf46e207.png)

拿到 App ID 和 App Secret：

![](img/292eb29be1cd8003a4ff7386c21932e3.png)

回到服务器，输入：

hermes gateway setup

进入互动配置，选择你要接入的通道/平台：

![](img/0d5317ab120b5adf02ac5de475b76f57.png)

参照下图，按顺序把 App ID、App Secret、DOMAIN、CONNECTION_MODE 填好，回车确认：

![](img/3e8a6259455de538aed5e3d937491fa0.png)

配对方式选 Use DM pairing：

![](img/51441d6a3405a342b6485c7d4ff91703.png)

切回飞书开放平台，左侧找到“事件与回调”，点“订阅方式”右边的编辑图标 ✍️，选择“使用长连接接收事件”，保存：

![](img/3bfda15c4fab60def8c82a855162b712.png)

点“添加事件”，搜索“接收消息”，添加并开通权限：

![](img/5ecd9faea33ba34dc4b8d4601ce451c6.png)

回调同样选“使用长连接接收回调”：

![](img/89e5694af0539cef47578244a5a2c053.png)

点“添加回调”，选“卡片回传交互”：

![](img/521cdb52ce6e2aa84aa400ddd3e0aaba.png)

左侧进入“版本管理与发布”，填好应用版本号和更新说明，保存、确认发布，把应用发出去：

![](img/1750c9d8a9bba1b8f3076738c8564753.png)

打开飞书，进入刚创建的应用，点右上角的设置 ⚙️，复制应用机器人的会话 ID：

![](img/da96bb12a275820ff537ebad6a50f224.png)

回到服务器，粘贴到 Home chat ID 处，回车确认：

![](img/abb79205883b7ee0b9bbbcbf18ece510.png)

按上下键可以继续配置其他平台通道，也可以直接选 Done 收尾：

![](img/f8c2682c7ca9f5399d87b54844e3bc24.png)

飞书这边配置成功，启动网关：

![](img/b28e9286913952e8b80b09c550d05fbb.png)

运行方式选默认配置并启动：

![](img/633c731415636f346d72315529fb64ac.png)

![](img/d93c69b225060a8d79880d6c2b3eacea.png)

在飞书应用里随便发一条消息，把回复的最后一行复制下来，粘到服务器完成配对：

![](img/8631f6048d243b4f475bfa7df7608d55.png)

![](img/5c6b701314d77743d3904f915c3fe52f.png)

### **5. 开始对话**

![](img/d7049f6cd9a5ea1d1ede2f64ff527fa7.png)

执行过程中的每一步都能看到：

![](img/ab1ea70cf21b058ad381254262fdf489.png)

进入轻量应用服务器，memories 文件夹里多了一个 USER.md 文件，不过这里卡住了：markdown 文件打不开。

![](img/c25fa3660423e0dbf435c1d8f0cccf92.png)

工单已经提交，腾讯一整天都没回音（对比之下，阿里云的工程师晚上十点多收到工单，直接打电话过来处理，腾讯这效率实在不敢恭维），差评！

这篇就先写到这儿。大家不妨装一个，亲自对比一下它和 OpenClaw 的差别，看自己更中意哪一个。后续有新发现，再来更新。