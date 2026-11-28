# 一机双装：OpenClaw 与 Hermes 共存方案

各位好，我是XXX。近期不少朋友都想在同一台服务器里把 OpenClaw 和 Hermes 都装上。可腾讯云这边，OpenClaw 与 Hermes Agent 似乎只能二选一，导致很多人没法先装下来试试，再决定要不要迁移。

![](img/0cbe9903cd721815e8e7da74f746fced.png)

工欲善其事必先利其器。

好了，今天就来聊聊内网环境下部署 Hermes 的方法。安装 Hermes Agent 理论上只需一条命令，可 GitHub 访问经常超时。如果源码拉不下来也没关系，我已经帮你准备好文件。先新建一个名为 .hermes 的文件夹。

curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

![](img/a9dcafa4cee02fb86af9ca44142b0dd3.png)

把下载好的源码放进 /root/.hermes 目录里。

![](img/724641c19777d0a1ccb193c0900fac01.png)

![](img/5db00866f0d4f7645635a18aa8d25f44.png)

步骤 0：打开登录页面。

![](img/f414eda4aa05cd0d0df2c7512ab14a08.png)

步骤 1：先用命令解压，进入 /root/.hermes 目录：

cd /root/.hermes

![](img/8c5fff56d660cd56e7f031f1e0a86eaf.png)

sudo unzip hermes-agent-main.zip

步骤 2：进入解压后的目录：

cd hermes-agent-main

![](img/fffcf60da1cd5d6f292fa6a0a49d720f.png)

步骤 3：执行自动配置脚本：

sudo ./setup-hermes.sh

这个过程会花点时间，期间注意网络有没有断开。

![](img/d57328375fdb882397aef9cfc2f512d0.png)

步骤 4：配置 API key，自行选择即可。

![](img/94b21106e4b4b46230753431b50e7f9a.png)

步骤 4（续）：渠道切换方式

hermes gateway setup

选飞书作为渠道。

![](img/09f3f08be3c64ab424778a4c9162d061.png)

接着安装飞书插件，访问 https://open.feishu.cn/ 前往飞书官网申请机器人。

![](img/e3f8f033d9b6a0dc3fd7f4b5f22486bf.png)

![](img/1c2e84fdfacba2520938dce845c088c1.png)

添加机器人。

![](img/0363974e555b85089fea24b0a76180d4.png)

把 AppId 与 App Secret 填进去。

![](img/40efbf3ba5afb47f12c31a2465f29503.png)

在通道里选飞书，填入对应的 AppID 和 Secret。

![](img/597d3e2fc65095871858ab5d392a75f4.png)

填好以后就能发布，飞书里就能正常聊天了。

![](img/3a81c9a0becde535cea8ac8ccb128cea.png)

这样一来，OpenClaw 无需卸载，Hermes 也能正常跑起来。

配置完毕后执行：

source ~/.bashrc

![](img/a3d84c09e6eada65141c8f58799f370f.png)

Hermes Agent 使用 hermes <子命令> 的形式，涵盖安装配置、会话管理、网关连接、定时任务、技能管理等完整流程。

「hermes-agent-main.zip」下载链接：https://pan.quark.cn/s/b82d3ba7caec

![](img/d107bd7d28b16fd2e4fb549401dc8d45.png)

###

![](img/e52886e4973238cb5cecd29784f3bd6e.png)

![](img/aff720c07ef2ac39b820e79a4184fcaf.png)

如果你能正常访问 GitHub，也可以用 SSH 方式直接装到服务器上，方便后续同步更新，或者走 git clone 路径。

还有一种方法是找“小龙虾”协助安装。

使用 git ssh 安装 Hermes：git@github.com:NousResearch/hermes-agent.git
需要先让小龙虾帮你生成 SSH 密钥。

![](img/980e4f576e20dcfccac14e37fdf44408.png)

打开 GitHub，进入 Settings → SSH and GPG keys → New SSH key。

![](img/e3fc53d7b2d554d8c5352d0f487c07e1.png)

![](img/0845c82b97cada94bc595b718280361e.png)

Title：VM-0-14-ubuntu 或 Hermes Server
Key type：Authentication Key
Key：粘贴小龙虾给你的那整行内容。

操作完成后，让小龙虾把 Hermes 安装进 /root/.hermes/ 目录。

![](img/1fb9e340bcdfe31b7694a8cfc76f30b0.png)

![](img/57dbf735f0bb463a4a0343f92b642025.png)

安装完记得检查一下是否下载成功。

![](img/4da613e7afcceb93b796849909e1761c.png)

成功后，就可以继续参照之前的步骤做配置。

最后想聊聊一个更深层的话题。在当下的人工智能环境中，技术层面的东西属于“术”，而真正能变现的才是“道”。想靠智能化工具突围，不能只在操作层面占优，更要在底层逻辑上领先。

**技术是手段，用技术创造价值才是目的。**

会安装 OpenClaw、会部署 Hermes、会对接飞书机器人、会解决 GitHub 访问慢的问题，这些都有用，但都属于“术”的范畴。

“术”解决的是：软件能不能启动，环境能否搭好，智能体能不能正常交谈。

而“道”到底指什么？是你明白这个工具要解决什么具体问题。你知道自己为什么要部署 Hermes，知道它能否接入自己的内容生产链路，知道它能否把文字、图片、视频、分发环节串在一起，知道能否把一次摸索沉淀成别人也能复用的方法。

很多人懂得不少道理，却过不好这一生。问题不在于不懂，而在于做不到。以前，懂业务逻辑的人常常缺乏执行力；懂技术的人又不一定懂业务和变现。但人工智能出现以后，这种局面开始改变。

**人工智能从根本上弥补的是执行力。**

你掌握的业务规则，可以让智能化系统去执行；你想要的内容流程，可以靠智能体来串联；你过去一个人很难长期坚持的事情，现在可以交给工作流自动运行。

所以未来真正有优势的人，不单单是工具使用最娴熟的人，而是最先把自身的经验、规则、流程沉淀下来的。

工具本身是术，流程起到桥梁作用，规则则是道。无论是 OpenClaw 还是 Hermes，都不是最终目的。关键在于：你能不能把它们变成属于自己的生产体系。

越早着手这件事，越早拥有话语权。当别人还在问“这个工具怎么装”的时候，你已经在思考：**我能不能用它搭出一条属于自己的智能化内容产线？** 这才是智能化时代真正的赚钱之处。

![](img/477005f3a7c89edc48df841aa45e1424.png)

系统搭建参考：https://t.zsxq.com/NZGEg