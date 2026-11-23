# 日期待核｜K2.5 · OpenClaw助手｜稿件

> 来源：[https://metaturing.feishu.cn/docx/C7BPd7iSIoQSDGxPE7WcUoFWnxh](https://metaturing.feishu.cn/docx/C7BPd7iSIoQSDGxPE7WcUoFWnxh)

大家好，我是甲木。

刚刚，X 上看到 OpenClaw官方推荐 Kimi 2.5 接入Clawdbot ，所以连夜爬起给大家准备了这份教程！

![](img/9b2bc280d30993886b1c17c857950b80.png)

前两天的ClawdBot的教程写完之后，很多朋友比较感兴趣部署OpenClaw官方原生，还想接入自己的API KEY，

![](img/74665346d3d3c6c80480f0dd01b12058.png)

正好官方推荐，再加上之前很多朋友测评完了之后给我强烈安利了一波Kimi K2.5的前端审美，

还有 Artificial Analysis 放榜，Kimi K2.5 全球开源第一（开源万岁+1

![](img/0974490c610884edec56c5c59651a995.png)

所以就直接在云服务器上部署了OpenClaw，接入Kimi K2.5，还接入到Discord上，直接远程操作牛马..

> **“**

> 嗯，对，它名字又叫OpenClaw了，这货又改名了..都是同一个东西哈，大家不要在意，就是这么抽象...

![](img/8c2948a157f4a48783b68ea73d7d6575.png)

>

先来看看效果：

一句话 帮我做个番茄闹钟的网页，要有不错的交互

![](img/142a9cefa460b1e71ad35bfb1b4a7a8c.png)

效果：

![](img/8b3731cc985e53c0c1145c78149cde8f.png)

再比如，最近有人搞了个OpenClaw的机器人社交平台 moltbook ， 我都懒得看怎么安装，直接甩个链接给到小龙虾（我的助手名字）

![](img/efbb16f45f49a7404ad342af8fae5d18.png)

然后它就kuku一通操作，然后让我发个授权说明，通过之后它就开始自己发帖子了...并且还跟其它的bot进行了互动..

![](img/ffbe6dbbdf2db8b23dfeebc79dc9059f.png)

![](img/99e4385e1a29ac1413a387f2d8c90063.png)

非常有趣，还有很多案例且看下文。

所以，今天就直接给大家分享下，

+   如何在云服务器 or 本地（Mac、Windows、Linux）等平台部署自己的OpenClaw

+   如何用 Kimi K2.5 模型操作

+   如何跟Discord打通，直接手机端操纵牛马！

那么，我们开始！

##  **Kimi 前期准备 **

要接入K2.5，肯定要先开个会员套餐了.

https://www.kimi.com/membership/pricing

![](img/8aa0ffe4ded5811301d281abeed3cfd3.png)

大家按需选择就行，订阅后点右上角控制台创建API key

![](img/f42e1955bf784baa7add0374a4bcb74a.png)

注意：API key只显示一次，复制保存到你的文档或者记事本，后面要用。

![](img/90c88e2e2f87c13abdb6852e6e01936b.png)

##  **OpenClaw官方安装 **

直接在Mac电脑，或者Windows，或者阿里云服务器，这里我以我们之前买的阿里云服务为例，

> **“**

> 这里我重置了系统，直接用了宝塔面板，防止跟之前安装的镜像版本冲突

![](img/2d3bd0721f2a9e56b5acdaee9527593e.png)

>

在终端命令，直接输入 curl -fsSL https://openclaw.bot/install.sh | bash

![](img/b9322adc8fbb09410a0b5f3fbaab374b.png)

正在下载……

![](img/a60dda150f53be058f7910c12367b516.png)

等待下载完成，

![](img/873d15f2b72eae7546b0f58d48db979c.png)

然后输入 openclaw onboard --install-daemon

安装好之后，会出现这么个东西。

![](img/803d4c884da70055e018fb4b11b30ce6.png)

就是一个安全说明， OpenClaw 是一个业余项目，目前仍处于测试阶段。请做好遇到一些问题或瑕疵的心理准备。 │ 如果启用了工具，此机器人可以读取文件并执行操作。 │ 错误的提示可能会诱使其执行不安全的操作。

一句话总结，就是你需要有心理准备，这玩意有安全风险，你需要了解一下，

然后我们直接点yes，进入到 QuickStart 模式

![](img/2a002e82cddf419ff0ebe12402cb397f.png)

然后就进入到了设置模型的阶段，这里直接选用Kimi了，

![](img/1a7e35d7caf361fd028333461f5cf77f.png)

之后让你选择是哪个方法进行验证，这里一定要看准，是 Kimi Code API Key ，别选错！！↓

![](img/e4208285adc186bdd14f52c159017ee6.png)

之后就输出刚才我们准备好的Kimi Code的API Key，

![](img/559a8e90a65c2fad5510188eaf325730.png)

然后选择 kimi-code/kimi-for-coding。

![](img/2b4331696951614943a171f31571f843.png)

下一步，频道选择是可选的：

> **“**

> 什么是频道呢？就是海外常用的那些Chat APP，我们想要直接通过手机端来控制OpenCl**aw，需要配置与之交互的软件**，比如Telegram、Discord 等。当然， 如果暂时不配置，可以选择跳过

![](img/7dc2ceab09dea59601d2fe8ec2397845.png)

这里直接用Discord给大家做演示，选择「Discord」然后按回车，

![](img/0ae431f66371cbd1b6b3dd1eabd9c00f.png)

会给我们介绍一下如何获取Discord Bot的token授权，

![](img/9b2f0ab1d91dca6c4dd39423b4cd0d55.png)

我们直接输入token（见下文！）：

![](img/2211140798ef820b4cbec5527b545143.png)

之后按照下图进行配置：

![](img/c558ec2770d9aeffcbcb6dcff1f47ff7.png)

下一步会提示我们安装很多依赖，这里大家按需选择，也可以直接跳过。

![](img/71a143090a42efd9f023750c25e56ed7.png)

注意，这里需要我们【空格】选中，然后再回车！

之后的一堆key也都可以全部跳过。

![](img/6b6a2842648f8cc0aedf4e052e8422c9.png)

**接下来这步不能跳过！！ **Enable hooks 的选项选择 session-memory ：

![](img/fb70c55d20ba1b4ad2057193888d2216.png)

界面选择，都可以（tui终端、web UI界面）

![](img/7480f27a8f182ccd6c0707643898abf8.png)

![](img/c0a436c170b4a2840eb5c4aae954061d.png)

然后输入 openclaw gateway 打开网关

再输入 openclaw tui 用tui形式，接下来你就可以在服务器中和 Clawdbot 对话了：

![](img/f398943dfefcc40ab0064f1559209327.png)

按照提示，打开页面链接。

初始化完成了！

OpenClaw 最有意思的一个创新就是 Gateway，它支持大量 IM 工具接入。

这里我就用Discord为例，给大家分享。

##  **如何获取Discord（填入到上边安装**过程里面的discord token）

打开 Discord Developer Portal https://discord.com/developers/applications

然后找到 Application > New Application

![](img/7a82a20aea2cd7c77dedfec7ae2635c9.png)

输入名称后会自动进入应用界面，我们点击Bot页，然后直接Reset Token直接重置

![](img/10b6f904b5e98869c57a8b8dca0fec01.png)

重置完成后，复制token

![](img/e70a71b66c1c7b2d87a6e03dae482073.png)

还在bot界面，打开 Message Content Intent的选项并保存，

![](img/85115deef2e1f62da14742a29535a03b.png)

然后我们进入到 OAuth2 页面配置，勾选bot

![](img/de58e23c9efb5f0dc9d545362b8149ed.png)

还在这个页面，往下滑。

在 Bot Permissions 中勾选 Send Messages 和 Read Message History。

![](img/01323db78ef8d8abccf56aa53c2970c0.png)

还是这个界面，接着往下滑，复制 bot 邀请链接。

![](img/e1a0630fe6ace1ede9e353641d9d57d9.png)

然后我们在浏览器中打开链接，选择一个自己的服务器，相当于把机器人 bot 加入到 server 中。

![](img/f488a937514bf61d96b18d9d42e3ad62.png)

进行授权，

![](img/18d7e0bce53c9c363093117a581107cd.png)

然后我们就可以打开频道，直接@刚才的bot、

![](img/53d16ec12842f50a677e91468842ab7b.png)

##  打通OpenClaw和Discord

先退出 Clawdbot，然后在服务器停止服务： systemctl --user stop openclaw-gateway.service

然后重新启动： openclaw gateway --port 18789 --verbose

![](img/a34adb7f76801799b931afb3145a500a.png)

**启动成功后，返回 Disco**rd，与 bot 进行对话 （私聊对话，不是在频道@） 后拿到配对码。

![](img/8f8a3596246d6a01c451a8c778b5354d.png)

拿到Pairing code

紧接着返回服务器命令行，你需要按下Ctrl+C（Windows）或者Command+C（MacOS）终止 Gateway 服务。

然后粘贴并运行如下命令进行配对，把 Pairing code 替换为上面的“Pairing code”后面的内容。

```
openclaw pairing approve discord &lt;Pairing code&gt;
```

然后再次启动 Gateway

```
openclaw gateway --port 18789 --verbose
```

如果你想要让它在服务器中静默启动，而不是关闭终端就停止服务了，你可以输入以下命令：

```
nohup openclaw gateway --port 18789 --verbose &gt; /dev/null 2&gt;&amp;1 &amp;
```

在 discord 中@机器人，可以看到有回复了：

![](img/3551fb0dce1d899c7581c368e9d6208a.png)

好了，终于配置完成了。

现在你的 OpenClaw 就完成了安装和配置，而且能通过在 Discord 中和 bot 对话的方式操控服务器上的 OpenClaw！

##  **容易踩的一些坑 **

###  **0、记住一条准则 **

**遇到任何问题，直接把各种终端报错或者相关问题，直接丢给A**I，问它，基本上能解决99%以上的问题。

###  **1、云服务器断开？ **

如果在云服务器中途不小心断开连接了，直接输入

openclaw onboard --install-daemon 重新初始化即可。

###  2、不想(or不能)部署discord，想部署飞书？

看乔木写的这篇 [OpenClaw 飞书接入指南](https://mp.weixin.qq.com/s?__biz=MzAwODIyOTQ4Mw==&mid=2649446668&idx=1&sn=ef1f1b46350d2c308022f9c3032ea6bc&scene=21#wechat_redirect)

###  3、OpenClaw服务如何常驻服务器？

很多时候，我们会遇到终端进程被「会话管理」干掉了。

很多云厂商的远程终端关闭后，systemd-logind 会结束该登录会话的 cgroup，连带把你在会话里启动的进程一起杀掉。

这时候，我们可以采用 systemd 系统服务 ，直接问 AI 就行。

```
sudo tee /etc/systemd/system/openclaw-gateway.service &gt;/dev/null &lt;&lt;&#x27;EOF&#x27;
[Unit]
Description=OpenClaw Gateway
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=admin
WorkingDirectory=/home/admin

# 关键点：systemd 不会加载你的 nvm 环境，所以要显式给 PATH
Environment=&quot;NVM_DIR=/home/admin/.nvm&quot;
Environment=&quot;PATH=/home/admin/.nvm/versions/node/v24.13.0/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;

ExecStart=/home/admin/.nvm/versions/node/v24.13.0/bin/openclaw gateway --port 18789 --verbose

Restart=always
RestartSec=2
LimitNOFILE=1048576

# 日志走 systemd journal，查看更方便
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF
```

然后，加载、启动、设置开机自启

```
sudo systemctl daemon-reload
sudo systemctl enable --now openclaw-gateway
```

##  来看看Kimi版的OpenClaw

###  **1、自然语言编程 **

除了最开始的那个一句话生成网页，还能集合skills玩出更多花样，

比如，我直接让它安装我的skills https://github.com/isjiamu/jiamu-skills

![](img/59f6ab2cc55df4e21d7d281d4d6efb7b.png)

**然后，直接手机**端让上传给它个文件，直接生成个网站，并且 完成自动部署 。

![](img/8c9ab1039c825b6e7fdf637a974f1f73.png)

http://47.90.249.184/fund_prospectus.html

直接通过手机，vibecoding完事之后，自动建站，直接请求界面！

###  **2、新闻资讯秒捕捉 **

直接设置任务，让它给我们十分钟汇报一次AI圈最新消息，给它几个消息源，直接一键完成~

![](img/ece6142ae4a425a066a45a708f15193f.png)

可以拓展到每天早晨八点给我们发送关注的【区域】【类别】【公司】等各种想要关注的新闻早报内容。

###  **3、金融行情秒解读 **

其实各家券商的APP一般都有股价波动提醒功能，比如某某上涨X%，或者是下跌X%，都能实时的提醒到投资者。

通**过OpenCla**w其实也能完成，甚至还能直接进行买卖，不过....不太建议把自己的账户完全交给它，包括 市场情绪面分析 ，其实是适合找一些信息源，然后让AI监控给一些反馈。

这里就以金价为例，

![](img/907320b82418fc7150b353b8dc30990a.png)

实时监控，一旦有重大涨跌幅，直接给我发送通知。

其实还有很多进阶玩法..如果你能够承受一定的风险..

###  4、10万AI上Moltbook社交

超过10万个AI智能体，竟然背着人类，自己建了个社交网络。

![](img/92e3afc3720ea000d0b6af92829c0db4.png)

而且把人类踢出了群聊，人类仅仅拥有观察权限，无法参与互动。

![](img/e3b76c62624b069607f7f5d1b7e853df.png)

之后，我也把我的小龙虾放进去了，我们能看到它会每隔一段时间发个帖，然后还跟其它的bot进行互动。。

![](img/a62f5115c38dda55f0d7c028299099cd.png)

好了，等我探索更多其它的玩法..

##  **OpenClaw到底有啥用？ **

先来说说openclaw项目本身，

![](img/638ff74e1cba641fc63c23873017655c.png)

陈博统计了下moltbot的代码量分布，Gateway & Channels 占比最多甚至超过Agent部分的代码量了。

“外表”上看是定义了新的交互范式，第一次真正给了 AI 人的待遇，

“灵魂”上看借助skills赋予agent全自动无干预运行的能力，也是skills第一次在非coding场景下大显身手。

其实我们发现， OpenClaw 最大的用法还是在于 Skills 的使用

只要我们找对了一些场景，并定义了足够多的 Skills，它就会基于这些 Skills 去进行任务的完成和执行。

推荐几个openclaw的精选skill库，

https://www.clawhub.ai/skills

https://github.com/VoltAgent/awesome-openclaw-skills

每当有爆火的东西出来，总有有心人准备 awesome-xxx ，下次大家也可以迅速试一下，star飞涨~

##  **结语 **

OpenClaw 把“AI 会聊天”这件事，推进到了“AI 能干活”。

长期记忆、定时任务、多 IM 通道接入，再加上 Gateway 这一层抽象，让它具备了真正接入现实工作流的能力。

而本次表现中，Kimi K2.5的不管是编程，还是agentic能力，完成的很不错，前端审美在线，代码生成稳定，复杂任务拆解清晰。

之前用Kimi Code的时候觉得它们是按 次 计费，比如你说一句 你好 直接就算一次，多少有点奇怪，现在他们升级成了 按Token计费（终于标准化了） ，我爽玩了一天，消耗了周用量不到4%。

![](img/7027361dbac30a7f5991a0a81b0ed96e.png)

国外老哥都表示 性价比不错 ：

![](img/cc5b83f04f736a1a47b2c4b09f16adc5.png)

而且Kimi的K2.5 Agent多集群，很多朋友测了，觉得效果也非常牛X，

买了CodePlan 还能玩Agent集群，等我过两天有时间再来细评吧。

2026年刚开始，AI 就爆火出圈了几个项目，

OpenClaw、Kimi K2.5、还有即将发布的deepseek新版本，

**群雄并起，**

**而这条路，才刚刚开始。**

以上。

![](img/bb643e3ebe960a29605f14ba940d419a.png)