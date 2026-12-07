# OpenClaw + Kimi K2.5：手把手搭建24小时AI助手（附700+技能资源库）

大家好，我是XXX。

前几天在X平台看到OpenClaw官方宣布适配Kimi 2.5并接入Clawdbot，于是熬夜整理了这份从零部署的实操指南。官方背书之外，不少朋友在测评后也强烈推荐Kimi K2.5的界面设计，再加上它在Artificial Analysis开源榜单上拿下全球第一，我直接在云服务器上搭建了OpenClaw，接入了Kimi模型，并且打通了Discord，实现了用手机随时随地远程调度“AI牛马”。

顺便说一句，OpenClaw和ClawdBot其实是同一个东西，之前改过名，大家不用在意。

下面就是完整教程，建议收藏。

---

## 先看实际效果

只需一句话：“帮我做个番茄闹钟的网页，交互要流畅”，AI就能直接生成并运行。

除此之外，你还可以把它接入Discord，在手机端发送指令，让它自动在社交平台发帖，并和其他机器人互动。比如有人基于OpenClaw搭建了机器人社交平台moltbook，我直接把我的助手“小龙虾”放了进去，它会定期发帖、跟其他bot聊天，而人类只能旁观，无法参与。

很有意思，对吧？那我们开始动手。

---

## 准备Kimi账号与API Key

想接入Kimi K2.5，首先需要开通会员。

访问 https://www.kimi.com/membership/pricing，按需订阅。订阅完成后，进入右上角的控制台，创建一组API key。

⚠️ 注意：API key只展示一次，请立即复制并妥善保存到文档或记事本中，后面部署时会用到。

---

## 安装OpenClaw

OpenClaw支持在Mac、Windows以及云服务器上运行。下面以阿里云服务器为例演示。

先重置一下系统，避免和之前的镜像版本冲突，也可以安装宝塔面板管理。

在终端执行一键安装命令：

curl -fsSL https://openclaw.bot/install.sh | bash

下载完成后，继续运行：

openclaw onboard --install-daemon

接下来会弹出一段安全提示。OpenClaw目前是业余项目，仍处于测试阶段，使用时可能会遇到Bug或瑕疵。此外，如果启用了工具，机器人能够读取文件并执行操作，错误的指令可能导致不安全行为。简单来说，使用前要有心理准备，了解潜在风险。

确认无误后输入yes，进入快速启动模式。

然后选择模型，直接挑Kimi。

验证方式这里很关键：**必须选 Kimi Code API Key**，千万别选错。

接着粘贴你之前保存的Kimi Code API Key。

模型路径选择 kimi-code/kimi-for-coding。

关于“频道”，这是可选项。频道指的是Telegram、Discord这类海外常用聊天软件，如果你想通过手机远程控制OpenClaw，就需要配置；暂时不需要也可以跳过。

我下面以Discord为例演示。选中“Discord”后回车。

系统会提示如何获取Discord Bot的token，直接输入即可。

接下来会出现一堆依赖安装选项，按需选择，或者直接跳过。但有一项不能跳：**Enable hooks**，请选择 session-memory。

界面模式随你选，支持终端（tui）或者Web界面。

安装完毕后，输入：

openclaw gateway

再输入：

openclaw tui

现在你就可以在服务器端和Clawdbot对话了。按照提示打开页面链接，初始化就完成了。

OpenClaw最有意思的设计是Gateway，它支持接入大量即时通讯工具。下面我用Discord来展示如何打通。

---

## 获取并配置Discord Bot

打开 Discord 开发者门户：https://discord.com/developers/applications

找到 Application > New Application，创建一个新应用。

进入应用后台，点击左侧的Bot页面，然后点击Reset Token重置令牌，复制生成的token。

仍在Bot页面，打开“Message Content Intent”开关并保存。

接着切换到OAuth2页面，勾选“bot”。

继续向下滑动，在Bot Permissions里勾选 Send Messages 和 Read Message History。

再往下，复制机器人的邀请链接。

在浏览器打开这个链接，选择你自己的Discord服务器，把bot加进去并完成授权。

回到Discord，@刚才创建的bot，就能开始对话了。

---

## 打通OpenClaw与Discord

先退出当前的Clawdbot对话，在服务器上停止网关服务：

systemctl --user stop openclaw-gateway.service

重新启动网关，指定端口：

openclaw gateway --port 18789 --verbose

启动成功后，回到Discord，跟bot发起私聊（不要在频道里@），私聊对话结束后会拿到一组配对码（Pairing code）。

回到服务器命令行，按Ctrl+C（Windows）或Command+C（Mac）终止网关服务。

然后运行配对命令，把<Pairing code>换成你刚拿到的代码：

openclaw pairing approve discord <Pairing code>

配对完成后，再次启动网关：

openclaw gateway --port 18789 --verbose

如果你希望网关在后台静默运行，关闭终端后也不中断，可以使用：

nohup openclaw gateway --port 18789 --verbose > /dev/null 2>&1 &

现在回到Discord，@机器人，应该就能收到回复了。安装配置全部完成，你可以通过Discord与bot对话来操控服务器上的OpenClaw。

---

## 常见坑与避雷指南

**0、遇到问题怎么解决？**

直接把终端报错或相关问题丢给AI，绝大多数情况都能搞定。

**1、云服务器断开重连？**

在云服务器中途断开了连接，直接执行：

openclaw onboard --install-daemon

重新初始化即可。

**2、不想用Discord，想接飞书？**

可以参考乔木写的OpenClaw飞书接入指南。

**3、如何让OpenClaw常驻服务器？**

很多云厂商关闭远程终端后，会话里的进程会被杀掉。这时可以用systemd创建系统服务。以下是示例配置，直接复制使用：

sudo tee /etc/systemd/system/openclaw-gateway.service >/dev/null <<'EOF'

[Unit]
Description=OpenClaw Gateway
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
User=admin
WorkingDirectory=/home/admin
Environment="NVM_DIR=/home/admin/.nvm"
Environment="PATH=/home/admin/.nvm/versions/node/v24.13.0/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
ExecStart=/home/admin/.nvm/versions/node/v24.13.0/bin/openclaw gateway --port 18789 --verbose
Restart=always
RestartSec=2
LimitNOFILE=1048576
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

然后加载、启动并设置开机自启：

sudo systemctl daemon-reload
sudo systemctl enable --now openclaw-gateway

---

## Kimi版OpenClaw的实战玩法

装好之后，可以尝试以下几种有趣的用法：

**1. 自然语言编程**

除了生成番茄闹钟网页，你还可以安装技能组，解锁更多花样。比如直接安装我的技能库：https://github.com/isjiamu/jiamu-skills

然后在手机端上传一个文件，AI能直接帮你生成网站，并完成自动部署。比如这个示例：http://47.90.249.184/fund_prospectus.html

手机端一键“vibecoding”，自动建站并上线，非常方便。

**2. 新闻资讯秒捕捉**

设置一个定时任务，让它每十分钟汇报一次AI圈最新动态。给它几个消息源，一键完成。你还可以扩展到每天早上八点，发送你关注的区域、类别、公司等新闻早报。

**3. 金融行情秒解读**

券商APP一般都有股价提醒，但通过OpenClaw也能实现，甚至可以直接下单。不过不建议把账户完全交给AI，更适合用来监控市场情绪，获取反馈。

以金价为例，可以实时监控，一旦出现重大涨跌幅，立即给你发送通知。

**4. 10万AI上Moltbook社交**

超过10万个AI智能体背着人类，自己建立了一个社交网络。人类被踢出了群聊，只有观察权限，无法互动。我也把助手“小龙虾”放了进去，它会定期发帖，并与其他bot互动。

---

## OpenClaw到底有什么用？

从项目本身来看，Gateway与频道模块的代码量甚至超过了Agent部分，这说明它对交互范式的重新定义非常深刻。

表面上，它给了AI“人的待遇”；本质上，它借助Skills让Agent具备全自动、无人干预运行的能力。Skills在非编程场景下首次大规模发挥作用。

如果你想探索更多技能，推荐两个精选技能库：

- https://www.clawhub.ai/skills
- https://github.com/VoltAgent/awesome-openclaw-skills

每当有新工具爆火，总会有人整理awesome-xxx清单，大家可以关注并尝试。

---

## 结语

OpenClaw把“AI会聊天”推进到了“AI能干活”。如果你也想拥有一个24小时在线的AI助手，不妨按着这份教程动手试试。

# Kimi K2.5 实测：按 Token 计费，一天只用 4% 额度

2026 年刚过，AI 赛道已经热闹非凡。OpenClaw、Kimi K2.5，以及即将登场的 DeepSeek 新版本，三方鼎立，局面才刚刚铺开。

说回 Kimi K2.5 本身。它内置持久记忆、定时自动化，支持多即时通讯渠道接入，外加一层网关抽象，这让它不再是一个单纯的聊天工具，而是真正能够融入实际业务流程的助手。

实际使用下来，K2.5 的代码能力和智能体表现都令人惊喜。界面设计很有质感，生成的代码运行稳定，面对复杂任务时，拆解步骤条理清晰，执行力度很高。

最让我意外的是计费方式。早期版本似乎是按调用次数扣费，哪怕只发一句"你好"也会被计一次，体验上很别扭。此次升级后，已切换为按 Token 计费，终于走向了标准化。我随意使用了一整天，发现每周额度消耗还没达到 4%，这个性价比确实很有竞争力。

海外用户的反馈也差不多，大家普遍认为物美价廉。

[图片]

另外，K2.5 的 Agent 采用多集群架构，不少朋友实测后反馈效果极佳。如果你订阅了 CodePlan，还可以体验多集群智能体。关于这部分，我打算过两天再单独做一期详细评测。

[图片]

总而言之，2026 年的 AI 战事才刚刚拉开序幕，Kimi K2.5 是其中一员强劲的玩家，后面的路还很长。

[图片]