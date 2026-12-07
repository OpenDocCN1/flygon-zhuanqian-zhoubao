# 我把 565 个 Skills 从头翻到尾，然后助理彻底成了“我的人”





大家好，我是XXX。

昨天一整天我什么都没干，就在啃 Clawdbot（现在改名叫 Moltbot）官方仓库里那 565 个 Skills。数量太大，翻到后面眼睛都花了。

挑完之后，有二十来个我觉得跟我合得来，一个没落下，全给我那个 AI 助理装上了：

![](img/72907f3ed2e7fe86afd8e240e1cce6a5.png)

下面把过程和我踩到的坑一并说清楚。你照着走一遍，也能养出一个真正认得你的私人助理。

## 00 头一件事：让它先把你读明白

skill 一个都别急着装。**顺序错了会白忙——助理得先知道你是谁。**

这是我助理脑子里的记忆文件长什么样：

![](img/4adebad1702c7baa7274154baef06321.png)

做法一点不玄。我把以前写自己经历的那几篇👸号翻出来，整篇丢给它：

![](img/e9bef13f94957b3d7398a7fde59901ef.png)

它自己就把关键片段抽走，攒成长期记忆。往后不管是我问问题还是让它帮我拿主意，出发点都是“我这个人”：

![](img/4cdf98c41a09fe08c3e24f61e7999141.png)

## 01 邮件先交给 gog

第一个上场的是 gog，负责跟 Gmail 打通。

你要做的只有一件事：去 Google Cloud Console 弄一个 OAuth token 递给它。要是这一步卡住了，直接让它手把手带你走。

[https://github.com/moltbot/skills/tree/main/skills/steipete/gog/SKILL.md](https://github.com/moltbot/skills/tree/main/skills/steipete/gog/SKILL.md)

```


# 1. 获取 Google OAuth credentials（从 Google Cloud Console）
```

现在邮箱我基本不自己看了。哪些要紧、哪些可以扔、哪些该回，它先过一遍：

![](img/45111cd080b5cdf873fa5840bbfae83d.png)

## 02 让它自己升级，也让它摸清自己的家底

紧跟着装的是两块地基。

**自动更新**：版本它自己盯着，到点自己换，我不用惦记：

[https://github.com/moltbot/skills/tree/main/skills/maximeprades/auto-updater/SKILL.md](https://github.com/moltbot/skills/tree/main/skills/maximeprades/auto-updater/SKILL.md)

![](img/9dcf41c741b34fdb623c4756fe6277aa.png)

**文档同步**：让它对自己的能力清单心里有数，之后你甚至能反过来指挥它去改 Clawdbot 本身：

[https://github.com/moltbot/skills/tree/main/skills/aranej/clawd-docs-v2/SKILL.md](https://github.com/moltbot/skills/tree/main/skills/aranej/clawd-docs-v2/SKILL.md)

![](img/5b1c6d7c310dadb7d087fb28a8a7f07b.png)

## 03 PDF 打不开，那就现场装一个

我的美国公司刚落地，注册那批要紧文件我想让它替我收着：

![](img/f90002190faef946236e57accdbf91d7.png)

它回我一句：PDF 我看不了。行，那就让它自己想办法：

[https://github.com/moltbot/skills/blob/main/skills/steipete/markdown-converter/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/steipete/markdown-converter/SKILL.md)

![](img/a3b83132bee5fbd2fcb6229a161b2b93.png)

装好之后，英文的公司注册材料、税务文件它张嘴就能读、能懂。我再也不用一页一页跟英文死磕了。

## 04 每天一张回顾卡片，外加准点叫人

**每日回顾**这个我玩得最开心，到点自动生成一张当天的回顾图：

[https://github.com/moltbot/skills/blob/main/skills/dbhurley/daily-recap/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/dbhurley/daily-recap/SKILL.md)

![](img/931506ce2e8b64d029b2bb95d428e969.png)

它要画图，那就顺手把 Nano Banana Pro 也装上：

[https://github.com/moltbot/skills/blob/main/skills/steipete/nano-banana-pro/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/steipete/nano-banana-pro/SKILL.md)

成品长这样，说实话挺惊喜：

![](img/370ed8420c6160c188358ec0ea7f5bae.png)

配套还有邮件晨报和定时提醒，让它每天主动把要紧的东西端到我面前：

[https://github.com/moltbot/skills/blob/main/skills/am-will/morning-email-rollup/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/am-will/morning-email-rollup/SKILL.md)

[https://github.com/moltbot/skills/blob/main/skills/julianengel/remind-me/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/julianengel/remind-me/SKILL.md)

![](img/8a905d1222c5c791f93d3e1e2d35a54a.png)

## 05 刷 Twitter 这活儿外包了

Bird 一装，我 Twitter 上的信息流它直接就能翻：

[https://github.com/moltbot/skills/blob/main/skills/steipete/bird/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/steipete/bird/SKILL.md)

![](img/1c405fc2beb116dee8d62ddc912805a6.png)

## 06 把机器腔调洗掉

下面这两个是我用得最勤的，专门收拾 AI 写出来的那股味儿：

[https://github.com/moltbot/skills/blob/main/skills/itsflow/de-ai-ify/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/itsflow/de-ai-ify/SKILL.md)

[https://github.com/moltbot/skills/blob/main/skills/biostartechnology/humanizer/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/biostartechnology/humanizer/SKILL.md)

![](img/481b014215530e8db1c0dd627753e7ed.png)

流程就是：👸号和邮件先让 AI 出草稿，再拿这两个洗一遍，读起来才像人写的。

## 07 陪自己变好的那几个

这一组是我私心最喜欢的：

• 芒格观察者：借查理·芒格那套多元思维模型，帮你把决定重新过一遍

• 自信与自爱：把微小的成绩记下来，正向反馈一点点攒

• 心理疏导模式：底层是 CBT、ACT 这些正经框架

• 每周复盘：一周干了什么、想了什么，自动汇总

[https://github.com/moltbot/skills/blob/main/skills/jdrhyne/munger-observer/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/jdrhyne/munger-observer/SKILL.md)

[https://github.com/moltbot/skills/blob/main/skills/jhillin8/self-love-confidence/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/jhillin8/self-love-confidence/SKILL.md)

[https://github.com/moltbot/skills/blob/main/skills/thesethrose/therapy-mode/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/thesethrose/therapy-mode/SKILL.md)

[https://github.com/moltbot/skills/blob/main/skills/itsflow/weekly-synthesis/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/itsflow/weekly-synthesis/SKILL.md)

![](img/f7e49523b420cbffa268b444958c776c.png)

## 08 英文技术视频，丢个链接就完事

两个 YouTube 相关的 skill，字幕和内容它都能拿：

[https://github.com/moltbot/skills/blob/main/skills/steipete/video-transcript-downloader/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/steipete/video-transcript-downloader/SKILL.md)

[https://github.com/moltbot/skills/blob/main/skills/michaelgathara/youtube-watcher/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/michaelgathara/youtube-watcher/SKILL.md)

![](img/2b49c0dc04de3282b48a03ce36787e4b.png)

往后刷到不错的技术分享，链接甩过去，几秒钟换回一份完整摘要。

## 09 一句话就出一张流程图

还翻到一个基于 Excalidraw 的画图 skill，你用嘴描述，它给你出规规矩矩的流程图：

[https://github.com/moltbot/skills/blob/main/skills/swiftlysingh/excalidraw-flowchart/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/swiftlysingh/excalidraw-flowchart/SKILL.md)

![](img/52c405f5de35abd8d6cafade422176e0.png)

## 10 出海的人，这个别错过

做海外产品的朋友，这个我推得很用力——**营销专家**，一个模块里塞了 23 个子模块，SEO、文案、转化率、付费投放、定价，全在里面：

[https://github.com/moltbot/skills/blob/main/skills/jchopard69/marketing-skills/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/jchopard69/marketing-skills/SKILL.md)

[https://github.com/moltbot/skills/blob/main/skills/thesethrose/marketing-mode/SKILL.md](https://github.com/moltbot/skills/blob/main/skills/thesethrose/marketing-mode/SKILL.md)

![](img/14ddd60f6cce8cac5266549d9a95f701.png)

做出海的人都懂，SEO、SEM、Affiliate 这些散得七零八落，身边随时有个成体系的营销顾问能问，太省事了。

## 11 待办清单有人替你盯

最后一个是 Todo 管理：

[https://github.com/moltbot/skills/tree/main/skills/jdrhyne/todo-tracker/SKILL.md](https://github.com/moltbot/skills/tree/main/skills/jdrhyne/todo-tracker/SKILL.md)

![](img/1ab8b14e60e4dc0f0dc9483757e1566f.png)

## 最后聊两句

配置清单就是上面这些。全部装完，我心里冒出一个念头：ChatGPT 可以退休了。

常有人问我，**Clawdbot 究竟赢 ChatGPT 在哪儿？**

我一般这么答：

1. **记忆是你能攥在手里的。** ChatGPT 那套记忆又浅又不听你话，记什么、忘什么你说了不算。Clawdbot 把长期记忆落成文件，天天往里写，想翻旧账随时翻。

2. **能力是自己拼出来的。** skill 系统摆在那儿，邮件、营销、YouTube、流程图、心理疏导，要哪个装哪个。这种颗粒度的定制，ChatGPT 给不了。

3. **它能碰到的东西多得多。** token 它替你存，文件它替你读，各种服务它替你连。要紧的资料放它那儿当备份，要用随时调，而且它读得懂内容。

4. **最根本的差别：** ChatGPT 说到底是个聊天工具，而 **Clawdbot 是个真的私人助理**——你甚至可以拿它当个人来相处。

**想给自己也弄一个的，去试就完了。**