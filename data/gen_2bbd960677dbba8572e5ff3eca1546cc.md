# 30分钟装好OpenClaw：把手机变成内容流水线

> 作者：新侠
> 发布时间：2026-02-10 03:11:49
> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/82811241581525112

引言：这篇稿子是我和 OpenClaw 一起完成的，我自己敲进去的字不到一百个，剩下的都由它出稿，我只做微调与最后确认。你读到的每一段，都来自手机上的一次次对话。

上周我在云电脑里装了 OpenClaw，从动手到能正常跑起来，前后半小时。

之后的两三天，我基本都在折腾 skill 体系、把素材库归置好、把工作流一遍遍调试。到这一步，选题收集和素材整理已经能自动跑了——你现在读的这篇文章，就是这套流程吐出来的。

举个真实例子：

我在 Telegram 里丢一句「记录选题：OpenClaw 零基础实战」。

它就自动把这条塞进选题库。

接着我说「深化选题：OpenClaw 零基础实战」。

它先去本地素材库里翻一遍，再联网搜官方文档、教程和测评，最后生成一份 Brief 文件。

[PRE0]

得说清楚：这不是"点一下就出成品"。

中间我要不停跟它对话、掰方向、补细节，token 和时间都烧了不少。但好处很实在：这些事我在手机上就能干，不必守着电脑。

也得泼盆冷水：OpenClaw 绝不是装完就能直接用的傻瓜软件。

安装和配置本身确实半小时搞定，可要想让它**真的替你干活、贴合你自己的习惯**，折腾是免不了的。

这两三天我基本都在调 skill、改配置、踩坑、再迭代。

这篇适合谁：

\- 不排斥折腾的人

\- 想把 AI 助手塞进日常工作流的人（做研究、记笔记、搞自动化同样适用，不限于自媒体）

不适合谁：

\- 指望"一键装好"的人

\- 不愿碰命令行的人

\- 一看见配置文件就头大的人

下面是正文，enjoy：

> OpenClaw 是什么
> 
> 安装接入
> 
> 踩坑与配置
> 
> 实战演示

为了让阅读体验更好，正文我搬到了飞书： [https://jinhuaclub.feishu.cn/wiki/AXN2wDsCjiXXGOk4cNycTcqlnee?from=from\_copylink](https://jinhuaclub.feishu.cn/wiki/AXN2wDsCjiXXGOk4cNycTcqlnee?from=from_copylink)

---

### 飞书文档内容

【飞书文档内容】

30分钟装好OpenClaw：把手机变成内容流水线

引言：这篇稿子是我和 OpenClaw 一起完成的，我自己敲进去的字不到一百个，剩下的都由它出稿，我只做微调与最后确认。你读到的每一段，都来自手机上的一次次对话。

上周我在云电脑里装了 OpenClaw，从动手到能正常跑起来，前后半小时。

之后的两三天，我基本都在折腾 skill 体系、把素材库归置好、把工作流一遍遍调试。到这一步，选题收集和素材整理已经能自动跑了——你现在读的这篇文章，就是这套流程吐出来的。

举个真实例子：

我在 Telegram 里丢一句「记录选题：OpenClaw 零基础实战」。

它就自动把这条塞进选题库。

接着我说「深化选题：OpenClaw 零基础实战」。

它先去本地素材库里翻一遍，再联网搜官方文档、教程和测评，最后生成一份 Brief 文件。

bf4db1ec8a59e0e9416a55faaefd47c9.jpg

得说清楚：这不是"点一下就出成品"。

中间我要不停跟它对话、掰方向、补细节，token 和时间都烧了不少。但好处很实在：这些事我在手机上就能干，不必守着电脑。

也得泼盆冷水：OpenClaw 绝不是装完就能直接用的傻瓜软件。

安装和配置本身确实半小时搞定，可要想让它真的替你干活、贴合你自己的习惯，折腾是免不了的。

这两三天我基本都在调 skill、改配置、踩坑、再迭代。

这篇适合谁：

- 不排斥折腾的人

- 想把 AI 助手塞进日常工作流的人（做研究、记笔记、搞自动化同样适用，不限于自媒体）

不适合谁：

- 指望"一键装好"的人

- 不愿碰命令行的人

- 一看见配置文件就头大的人

下面是正文，enjoy：

OpenClaw 是什么

安装接入

踩坑与配置

实战演示

一、OpenClaw 是什么

它是个开源的个人 AI 助手，但别把它当成"聊天机器人"。

它拿到的是你这台电脑的最高操作权限。

开网页、读写文件、跑命令、调脚本，它都能直接上手，为了把一件事办成会想尽办法。举几个用法：

- 让它抓下某个网页的内容，分析完存进你的知识库

- 让它定时盯一个数据源，一有变动就通知你

- 让它整理文件、出报告，再推到指定渠道

更关键的是双重身份：它既当你的"数字分身"（替你操作电脑），也当你的"第二大脑"（用得越久越懂你）。

你的工作习惯、写作风格、常用工具、踩过的坑，它都会记下来。写内容也好，处理日常事务也好，跟人谈生意也好，都按你的路子来。

用得越久，它越贴你。到最后它不只是个工具，而是你的知识管理体系加上工作流自动化的中枢。

最妙的一点：你可以躺着、可以挤在地铁里，用手机发几条消息，原本得坐到电脑前才能完成的事就办好了。

跟 Codex/Claude Code 的区别

你可能会问，那它跟 Codex、Claude Code 差在哪？

Codex：

- 只能在电脑上操作

- 上班族或搞副业的人不方便（上班时间总不能开着 Codex）

Claude Code：

- 封得凶（我之前就被封过一次）

- 同样离不开电脑

OpenClaw：

1.手机随时遥控电脑

- 地铁上、咖啡厅里、床上，掏手机发消息就行

- 它跑在云电脑上，我这边电脑可以不关

2.数据留在本地

- 文件、素材、配置全在你自己的设备上

- 隐私外泄的顾虑小很多

3.能接 Telegram 这类聊天工具

- 不用另开网页或 App

- 在 Telegram 里聊着就把事办了

4.自动化（cron/提醒）

- 定时任务可以设（比如每天 8:10 推热点摘要）

- 提醒也能设（比如"2月11日 10:00 提醒我取消订阅"）

5.文件可以直接动手

- 读写文件、跑命令、调脚本都行

- 不必手动复制粘贴

6.工作流可定制，还有 skill 体系

- 自己能写 skill（理解成插件就行）

- 别人写好的 skill 可以从 ClawHub 装

7.越用越像你

- 记住你的习惯、风格、偏好

- 长成你的"第二大脑"

一句话概括：OpenClaw = 一个手机随时能指挥、跑在你自己设备上、并且越用越像你的 AI 助手。

二、安装接入

方案怎么选

OpenClaw 给了好几种装法：

各大厂的云端环境一键部署（推荐新手）

- 开箱能用，官方把镜像都封装好了

- 只要填 API key 和对话渠道

macOS/Windows/Linux 本地装

- 更适合有技术底子的用户

- 官方文档：https://docs.openclaw.ai/start/getting-started

- 安装命令：

macOS/Linux：curl -fsSL https://openclaw.ai/install.sh | bash

Windows (PowerShell)：iwr -useb https://openclaw.ai/install.ps1 | iex

本地环境我不推荐

OpenClaw 拿到的系统权限很高（能直接动文件、执行命令），而它现在还谈不上完善，一个误操作就可能把文件删掉。

所以我的建议是：

1.另买一台设备（Mac mini）

2.用 VPS 或者云电脑

我这里主要讲阿里云无影云电脑这条路（我自己用的就是它）。

- 我选的是最低配（4核8G）

- 套餐价格：每月十几块

- 核时点：2000点三十多块，够跑500小时

- 加起来：每月大概50-60元

阿里云无影云电脑一键部署

购买 OpenClaw 套餐

PC 端用户：- 登录 https://wuying.aliyun.com- 点无影商城，买 OpenClaw 套餐

Lnh9bqFlSorJenxETlfcFiqdnLb.png

移动端用户：- 在支付宝/微信小程序搜"无影云电脑"- 买 OpenClaw（Clawdbot）一键部署套餐

套餐里含：无影云电脑个人版黄金款月卡（带2000核时）

HEjUb6ssLopfinxGyUHc9VE9nhd.png

想让 7×24 不中断（可选）

要是你希望 OpenClaw 全天候在线（比如要跑定时任务），得把自动休眠关掉：

点云电脑的"管理"

进"策略"

把"断连定时关机/休眠"关掉

DSGsbJsCHoyVwixqJQGcDozJnyd.png

装客户端，把云电脑开起来

客户端下载地址：https://www.aliyun.com/product/wuying/download

macOS、Windows、Android、iOS 都有

登录账号

在云电脑列表里启动那台 OpenClaw 云电脑

填 API Key

云电脑起来后，打开 OpenClaw 配置面板：

M1KVbcJ9Doc7kKx42E7cqUY3nYc.png

TXvsbhBxGoOGi7xYOhvcgovYnWe.png

进模型设置里填 API Key：

模型：qwen3-max-2026-01-23

BASE URL：https://dashscope.aliyuncs.com/compatible-mode/v1

API KEY：到 https://bailian.console.aliyun.com 创建（sk- 开头）

Xls8bC3v8oec70xuandcYEvWnme.png

提醒一句：填完 API KEY，你用 OpenClaw 就会产生模型调用开销。

想换别的模型提供商也行，点切换通用模型，把 base url 和 API key 填进去就好

接 IM（通道设置）

在通道设置里挑你要用的 IM。镜像已经把接入逻辑封装好了，填对应密钥就行，不用额外开发和部署。

ZxpAbAYu5oSoKBx4uINcrKhdnUc.png

可选：

钉钉接入：详细步骤见 https://docs-lincore.wuying.com/zh/docs/guide/openclaw/ding-talk/

QQ 接入：详细步骤见 https://docs-lincore.wuying.com/zh/docs/guide/openclaw/qq/

飞书接入：详细步骤见 https://docs-lincore.wuying.com/zh/docs/guide/openclaw/feishu/

进阶路线：手动装 + 模型随意换（折腾党看这里）

先说明：上面那些都是阿里云官方的部署方式（用封装好的镜像）。

如果你想要更强的模型、想自己决定认证方式，可以走下面这条。

我是这么干的：

卸掉官方预装的那个：

- 把云电脑里预装的 OpenClaw 软件卸载

手动装 Linux 版 OpenClaw：

- 官方教程：https://docs.openclaw.ai/start/getting-started

- 安装命令：curl -fsSL https://openclaw.ai/install.sh | bash

接第三方：

- 配上第三方渠道的 Claude Code API Key

- 配上自己订阅的 Codex（OAuth 登录）

接 telegram

好处很直接：模型可以随便换。

- 第三方 API 那边我放了 Opus 4.6 和 Sonnet 4.5

- Codex 那边配了 GPT 5.2 和 GPT 5.3 Codex- 两边随时切

最舒服的是：换完模型，认证方式它自己会跟着换。API Key 认证还是 OAuth 认证，都不用我操心，切换起来很自由。

给新手的建议：

不想折腾，直接用阿里云封装好的镜像（走钉钉/QQ/飞书这些官方渠道对话），功能完全够用。

等以后想进阶，再去配个 Telegram 机器人。不过我还是建议有条件的朋友试试 Telegram 机器人这条路。

说说我为什么挑 Telegram。

Telegram 有个很强的能力：群组 + topic。

一个群里可以开多个 topic（相当于"分组会话"），每个 topic 都是独立会话。

我现在就分了这些：

-自媒体 Topic：跟内容创作有关

-Insight Topic：每天复盘、做总结

-Code Topic：聊代码

-General Topic：日常事务

-Chat：随便唠

-奏折：每天自动推 AI 新闻，外加昨天聊天记录的优化建议

各个 topic 互不打扰，多个任务能并行跑。

UynnbScmOog8QDxKmZ1cHKM5nob.jpg

三、踩坑与配置

这段是重点，我踩过的坑都摊开写，你照着绕开就行。

坑 1：浏览器登录态和稳定性

问题：一开始我拿 OpenClaw 自带的浏览器做 link read（链接收集），每次都是全新环境，得反复登录，结果被风控。

尝试 1：让它唤起本机 Chrome，但要装插件授权、还得手动逐个 tab 授权，一样麻烦。

最后定下来的做法：还是用自带浏览器，配固定 profile（profile="openclaw"），登录问题就解决了。

具体怎么弄：- 在 skill 里写明profile="openclaw"- 登录态就保住了，不用反复登

坑 2：cron job 的坑

问题 1：我最初用心跳唤醒（wakeMode="next-heartbeat"），网关一重启，心跳没接上，任务就没推。

问题 2：cron job 建好了，消息却没发到 Telegram，我这边收不到。

最后定下来的做法：换成wakeMode="now"（到点就执行，不靠 heartbeat）。

具体怎么弄：- 建 cron job 时写清wakeMode="now"- 时间一到就主动唤醒执行，跟 heartbeat 无关

坑 3：会话串台

问题：不同对话的消息互相串了（我在 topic 1 发的，topic 2 也收到了）。

最后定下来的做法：把会话强制隔开（session.dmScope = per-account-channel-peer+messages.queue.mode = interrupt）。

具体怎么弄：

- 编辑/home/admin/.openclaw/openclaw.json

- 把session.dmScope改成per-account-channel-peer

- 把messages.queue.mode改成interrupt

- 重启网关：openclaw gateway restart

坑 4：浏览器自动化的坑

问题 1：浏览器的 tab 不自己关，系统被拖慢。

最后定下来的做法：把自动关闭的逻辑迭代了一版（在 skill 里加了关 tab 的代码）。

问题 2：推特教程的关键内容在评论区，得额外抓。

最后定下来的做法：加了自动抓评论区 3-5 条的逻辑。

坑 5：Telegram Bot 权限收紧

问题：推特上有人被黑了（Bot 被陌生人接管）。

最后定下来的做法：对陌生私信默认走 pairing 模式（要手动批准）。

具体怎么弄：

- 别把dmPolicy改成open

- 定期看一眼openclaw pairing list

进阶 tips

最重要的一条：做完之后让它自己复盘、自己迭代。

每次踩坑，我都不满足于"改一次算了"，而是让 OpenClaw 把这次的经验写回 skill / memory / 配置文件。

举个例子：

- 发现 tab 不自动关 → 让它改 skill，把关 tab 的逻辑加上

- 发现 cron job 不推送 → 让它改 skill，把wakeMode="now"的说明补进去

- 发现会话串台 → 让它改配置，把会话隔离的规则写进去

这样一来，下次碰到同类问题，系统自己就绕开了。

语音输入真香：

顺带提一句，手机上用微信输入法的语音输入舒服得不行。

虽然跟 OpenClaw 本身没关系，但确实能把跟 AI 对话的效率拉高一大截。我现在基本不敲字了，全靠语音。

用 Obsidian 同步文档：

OpenClaw 产出的都是 Markdown，我就用 Obsidian 来同步。

做法是这样：

1.云电脑里也装一个 Obsidian，建好对应的 wiki 文件夹

2.开 Obsidian Sync 会员（每月 4 美金）

- 不开会员也有别的路子（比如 GitHub 同步或者插件同步）

- 但为了省事儿，我干脆开了

这样手机、笔记本、家里那台电脑，都能同步云电脑上更新后的文档。OpenClaw 写的文章、素材、笔记，我随时掏出手机就能看。

别被吓住：其实没那么费劲

看到上面这一堆配置，你可能觉得"太复杂了吧"。

实际上，这些配置文件不用你自己动手改。

这些做法听着麻烦，但你完全可以靠对话解决，OpenClaw 会自己去改、自己把整套流程走完。

基本上一部手机就够了，你不用亲手操作，只要把需求讲明白。

比如说：

- 你说"帮我配置会话隔离"，它就去改配置文件、重启网关

- 你说"帮我建个定时任务，每天 8:10 推热点摘要"，它就把 cron job 建好

- 你说"帮我把浏览器 profile 改成固定的"，它就去改 skill

所以上面那些"踩坑与配置"，主要是让你知道背后发生了什么，不是让你去手动敲。

四、实战演示

下面我把自己的 content-studio Skill 完整摊开讲，从选题一路到发布。

我的 content-studio 是怎么长出来的

先交代它是怎么一步步成型的。

第一阶段：只会写短视频文案

最早我只是想让 OpenClaw 帮我写抖音口播脚本。我在 Telegram 里发一句：

我：「写个抖音口播：OpenClaw 是什么」

它就给我一份口播稿。

但麻烦也随之来了：每回都从零开写，素材没有沉淀，出来的东西空得很。

第二阶段：加了公众号长文