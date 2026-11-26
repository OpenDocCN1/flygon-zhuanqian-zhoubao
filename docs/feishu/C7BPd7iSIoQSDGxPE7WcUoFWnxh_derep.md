# K2.5 + OpenClaw：部署与 Discord 远控指南

各位好，我是XXX。刚刷到 X 平台消息，OpenClaw 官方建议把 Kimi 2.5 接入 Clawdbot，我当晚就赶紧整理了这份实操教程。

![](img/9b2bc280d30993886b1c17c857950b80.png)

在上一期 ClawdBot 部署指南发布后，不少读者留言想直接搭建 OpenClaw 原生版，并绑定个人接口密钥。

![](img/74665346d3d3c6c80480f0dd01b12058.png)

恰逢官方官宣推荐，又有多位测评博主盛赞 Kimi K2.5 的页面设计，Artificial Analysis 最新榜单也显示 Kimi K2.5 登顶全球开源模型榜首（开源万岁！）。

![](img/0974490c610884edec56c5c59651a995.png)

于是我在云主机上直接搭建了 OpenClaw，对接 Kimi K2.5，再打通 Discord，实现用手机远程操控服务器里的“牛马”。

> “

> 顺便说明：OpenClaw 之前改过名，之前可能叫别的，但本质没变，不用介意，名字挺抽象的…

![](img/8c2948a157f4a48783b68ea73d7d6575.png)

先看实际效果：发一句指令“帮我做个交互体验不错的番茄钟网页”

![](img/142a9cefa460b1e71ad35bfb1b4a7a8c.png)

呈现如下：

![](img/8b3731cc985e53c0c1145c78149cde8f.png)

另一个例子：最近有人用 OpenClaw 搭建了 AI 机器人社区 moltbook，我不想折腾安装，直接把链接发给我的助手“小龙虾”。

![](img/efbb16f45f49a7404ad342af8fae5d18.png)

它就“kuku”地操作一番，让我发个授权说明，我同意后，它就开始自动发帖，还会和其他 bot 互动。

![](img/ffbe6dbbdf2db8b23dfeebc79dc9059f.png)

![](img/99e4385e1a29ac1413a387f2d8c90063.png)

挺有趣的，更多案例往下看。

今天重点分享三件事：

+ 在云主机或本地（Mac、Windows、Linux）部署自己的 OpenClaw
+ 用 Kimi K2.5 模型操作
+ 打通 Discord，用手机远程操控

直接进入正文！

## **Kimi 前期准备 **

接入 K2.5 首先要开通会员。

https://www.kimi.com/membership/pricing

![](img/8aa0ffe4ded5811301d281abeed3cfd3.png)

按需订阅，订完后到右上角控制台生成接口密钥。

![](img/f42e1955bf784baa7add0374a4bcb74a.png)

提醒：接口密钥只显示一次，请立即复制并保存到文档或记事本，后面会用到。

![](img/90c88e2e2f87c13abdb6852e6e01936b.png)

## **OpenClaw官方安装 **

安装环境可以是 Mac、Windows，也可以是阿里云服务器，下面用之前购买的阿里云服务器做示例。

> “

> 顺便提一下，我重置了系统，装了宝塔面板，避免和旧镜像版本冲突

![](img/2d3bd0721f2a9e56b5acdaee9527593e.png)

在命令行直接运行：curl -fsSL https://openclaw.bot/install.sh | bash

![](img/b9322adc8fbb09410a0b5f3fbaab374b.png)

正在下载……

![](img/a60dda150f53be058f7910c12367b516.png)

下载结束后，

![](img/873d15f2b72eae7546b0f58d48db979c.png)

接着运行：openclaw onboard --install-daemon 安装完成后会出现下面这个提示。

![](img/803d4c884da70055e018fb4b11b30ce6.png)

这是安全提示：OpenClaw 是业余项目，目前还在测试阶段，请做好遇到问题或瑕疵的准备。如果启用工具，机器人能读取文件并执行操作。提示写错可能会诱导它执行不安全操作。

简单说，要有心理准备，这东西存在安全风险，事先需要了解。

然后直接点 yes，进入 QuickStart 模式。

![](img/2a002e82cddf419ff0ebe12402cb397f.png)

接下来进入模型设置，直接选 Kimi。

![](img/1a7e35d7caf361fd028333461f5cf77f.png)

随后选择验证方式，请务必看清，选 Kimi Code API Key，千万别选错！

![](img/e4208285adc186bdd14f52c159017ee6.png)

接着输入刚才准备好的 Kimi Code 接口密钥。

![](img/559a8e90a65c2fad5510188eaf325730.png)

然后选择 kimi-code/kimi-for-coding。

![](img/2b4331696951614943a171f31571f843.png)

下一步是频道设置，可以跳过：

> “

> 频道指国外常用的聊天软件，想用手机控制 OpenClaw，就需要配对相关软件，比如 Telegram、Discord。暂时不想配置也可以跳过

![](img/7dc2ceab09dea59601d2fe8ec2397845.png)

这里用 Discord 演示，选「Discord」后回车。

![](img/0ae431f66371cbd1b6b3dd1eabd9c00f.png)

系统会说明如何获取 Discord Bot 的 token 授权。

![](img/9b2f0ab1d91dca6c4dd39423b4cd0d55.png)

直接输入 token（具体见下文）：

![](img/2211140798ef820b4cbec5527b545143.png)

接着按下图配置：

![](img/c558ec2770d9aeffcbcb6dcff1f47ff7.png)

下一步会提示安装很多依赖，大家按需选择，也可以全部跳过。

![](img/71a143090a42efd9f023750c25e56ed7.png)

注意：这里要用【空格】选中，再回车确认！后面的一堆 key 也可以全部跳过。

![](img/6b6a2842648f8cc0aedf4e052e8422c9.png)

**接下来这步不能跳过！** Enable hooks 选项请选 session-memory：

![](img/fb70c55d20ba1b4ad2057193888d2216.png)

界面选择，tui 终端或 web UI 界面都可以。

![](img/7480f27a8f182ccd6c0707643898abf8.png)

![](img/c0a436c170b4a2840eb5c4aae954061d.png)

接着输入 openclaw gateway 开启网关，再输入 openclaw tui 启动终端，之后就能在服务器中和 Clawdbot 对话了：

![](img/f398943dfefcc40ab0064f1559209327.png)

按提示打开页面链接。

初始化完成！

OpenClaw 最有意思的创新就是 Gateway，支持大量 IM 工具接入。

下面以 Discord 为例演示。

## **如何获取Discord（填入到上边安装过程里面的discord token）**

打开 Discord 开发者后台 https://discord.com/developers/applications，找到 Application > New Application。

![](img/7a82a20aea2cd7c77dedfec7ae2635c9.png)

输入名称后会自动进入应用界面，点击 Bot 页面，直接点击 Reset Token 重置。

![](img/10b6f904b5e98869c57a8b8dca0fec01.png)

重置完成后，复制 token。

![](img/e70a71b66c1c7b2d87a6e03dae482073.png)

仍在 Bot 页面，打开 Message Content Intent 选项并保存。

![](img/85115deef2e1f62da14742a29535a03b.png)

进入 OAuth2 页面配置，勾选 bot。

![](img/de58e23c9efb5f0dc9d545362b8149ed.png)

继续在当前页面往下滑，在 Bot Permissions 里勾选 Send Messages 和 Read Message History。

![](img/01323db78ef8d8abccf56aa53c2970c0.png)

仍在这个界面，继续往下滑，复制 bot 邀请链接。

![](img/e1a0630fe6ace1ede9e353641d9d57d9.png)

在浏览器打开链接，选择自己的服务器，相当于把机器人 bot 加入 server。

![](img/f488a937514bf61d96b18d9d42e3ad62.png)

进行授权。

![](img/18d7e0bce53c9c363093117a581107cd.png)

然后打开频道，直接 @ 刚才的 bot。

![](img/53d16ec12842f50a677e91468842ab7b.png)

## **打通OpenClaw和Discord**

先退出 Clawdbot，在服务器停止服务：systemctl --user stop openclaw-gateway.service，然后重新启动：openclaw gateway --port 18789 --verbose

![](img/a34adb7f76801799b931afb3145a500a.png)

**启动成功后，返回 Discord，与 bot 进行私聊对话（不是在频道 @），拿到配对码。**

![](img/8f8a3596246d6a01c451a8c778b5354d.png)

拿到 Pairing code 后，返回服务器命令行，按下 Ctrl+C（Windows）或 Command+C（MacOS）终止 Gateway 服务。接着粘贴并运行下面的配对命令，把 Pairing code 替换为刚才拿到的内容。

```
openclaw pairing approve discord &lt;Pairing code&gt;
```

然后再次启动 Gateway

```
openclaw gateway --port 18789 --verbose
```

若希望它在服务器后台静默运行，关闭终端后也不中断，可输入以下命令：

```
nohup openclaw gateway --port 18789 --verbose &gt; /dev/null 2&gt;&amp;1 &amp;
```

回到 Discord @ 一下机器人，就能收到回复：

![](img/3551fb0dce1d899c7581c368e9d6208a.png)

好了，配置终于完成了。

现在你的 OpenClaw 已安装并配置好，可以通过在 Discord 里和 bot 对话来操控服务器上的 OpenClaw！

## **容易踩的一些坑 **

### **0、记住一条准则 **

遇到任何问题，把终端报错或相关错误直接丢给 AI，基本能搞定 99% 以上的情况。

### **1、云服务器断开？ **

要是云服务器中途不小心断了连接，运行 openclaw onboard --install-daemon 重新初始化就行。

### **2、不想(or不能)部署discord，想部署飞书？**

可参考乔木发布的 [OpenClaw 飞书接入指南](https://mp.weixin.qq.com/s?__biz=MzAwODIyOTQ4Mw==&mid=2649446668&idx=1&sn=ef1f1b46350d2c308022f9c3032ea6bc&scene=21#wechat_redirect)

### **3、OpenClaw服务如何常驻服务器？**

经常会碰到终端进程被「会话管理」结束的情况。

许多云服务商关闭远程终端后，systemd-logind 会终止当前登录会话的 cgroup，顺带把会话里启动的进程都杀掉。

这时可以用 systemd 系统服务来解决，具体怎么做直接问 AI 即可。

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

接着，加载、启动、设置开机自启

```
sudo systemctl daemon-reload
sudo systemctl enable --now openclaw-gateway
```

## **来看看Kimi版的OpenClaw**

### **1、自然语言编程 **

除开开头那个一句话生成网页的功能，还能结合 skills 玩出更多花样，

例如，我让它直接安装我的 skills 链接 https://github.com/isjiamu/jiamu-skills

![](img/59f6ab2cc55df4e21d7d281d4d6efb7b.png)

接着在手机端传个文件给它，直接生成网站并自动部署。

![](img/8c9ab1039c825b6e7fdf637a974f1f73.png)

http://47.90.249.184/fund_prospectus.html

用手机 vibecoding 完成后，自动建站，直接打开界面！

### **2、新闻资讯秒捕捉 **

直接下个任务，让它每十分钟汇报一次 AI 圈最新动态，提供几个消息源，一键搞定~

![](img/ece6142ae4a425a066a45a708f15193f.png)

也能扩展到每天早上八点，推送你关注的【区域】【类别】【公司】等新闻早报。

### **3、金融行情秒解读 **

实际上各家券商 APP 通常都有股价涨跌提醒，比如某只股票涨 X% 或跌 X%，都能实时通知投资者。

用 OpenClaw 也能实现，甚至能直接下单买卖，但....不建议把账户完全交给它，市场情绪面分析同样适合找信息源，让 AI 监控后反馈。

咱们拿金价来举例，

![](img/907320b82418fc7150b353b8dc30990a.png)

实时监控，一旦有重大涨跌幅，直接给我发送通知。

还有更多进阶玩法，前提是你能承担一定风险。

### **4、10万AI上Moltbook社交**

超过 10 万个 AI 智能体，居然背着人类自己搭建了社交网络。

![](img/92e3afc3720ea000d0b6af92829c0db4.png)

还把人类踢出了群聊，人类只有观察权，没法互动。

![](img/e3b76c62624b069607f7f5d1b7e853df.png)

后来我也把小龙虾放进去了，能看到它隔段时间发帖，还会和别的 bot 互动。

![](img/a62f5115c38dda55f0d7c028299099cd.png)

好了，先到这里，等我挖掘更多玩法再分享。

## **OpenClaw到底有啥用？ **

先聊聊 OpenClaw 项目本身，

![](img/638ff74e1cba641fc63c23873017655c.png)

# AI，终于能干活了

陈博对moltbot的代码量做了统计，结果显示Gateway与Channels模块占比最高，甚至已经超过了Agent部分。

表面上看，OpenClaw定义了一种新的交互范式，第一次让AI获得了像人一样的待遇；但深入其“灵魂”，真正的核心在于Skills——它赋予Agent全自动运行、无需人工干预的能力，也让Skills首次在非编程场景中大展身手。

我们逐渐发现，OpenClaw最大的价值其实在于Skills的使用。只要找准应用场景，定义足够丰富的技能集，OpenClaw就能基于这些Skills自主完成任务。

不仅如此，长期记忆、定时任务、多IM通道接入，再加上Gateway这一抽象层，让它具备了真正接入现实工作流的能力，把“AI会聊天”推进到了“AI能干活”。

这里推荐两个精选的Skill库：
https://www.clawhub.ai/skills
https://github.com/VoltAgent/awesome-openclaw-skills

每当某个工具走红，总会有人整理出“awesome-xxx”清单，感兴趣的朋友不妨关注一下，说不定Star数会蹭蹭上涨。

![](img/7027361dbac30a7f5991a0a81b0ed96e.png)

国外开发者也对其性价比给出了正面评价。

![](img/cc5b83f04f736a1a47b2c4b09f16adc5.png)

Kimi K2.5的表现同样亮眼，无论是代码编写还是Agent能力，都完成得相当出色；前端界面设计在线，代码生成稳定，对复杂任务的拆解也非常清晰。

早期使用Kimi Code时，按次计费的模式让人觉得有点别扭，比如打个招呼就算一次。现在已经升级为按Token计费，终于实现了标准化。试用了一整天，消耗的周额度还不到4%。

另外，Kimi K2.5的Agent支持多集群架构，不少朋友实测后反馈效果非常强劲。已经购买CodePlan的用户也可以体验Agent集群，作者打算过几天找时间做更详细的评测。

![](img/bb643e3ebe960a29605f14ba940d419a.png)

2026年刚开始，AI领域就已经涌现出几个爆火项目：OpenClaw、Kimi K2.5，还有即将发布的DeepSeek新版本。

群雄并起，而这条路，才刚刚开始。

以上。
