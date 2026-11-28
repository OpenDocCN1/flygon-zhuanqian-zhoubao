# Cursor的隐藏玩法

> 撰文：越山
> 发布于 2025-01-20 19:13:50
> 原文：https://wx.zsxq.com/dweb2/index/topic_detail/2858158882225581

我是XXX，坐标重庆。AI 编程工具 Cursor 已经用了好几个月，攒了些心得，拿出来说说。

真正好用的产品，是不用翻说明书也能上手的。Cursor 在这点上做得不错——核心动作就是聊天，你把需求讲出来，它把代码交给你。不过想让它真正替你省时间，光会打字还不够，得懂 AI、摸熟工具。下面是我总结的最佳实践，外加几个不太常见的玩法。

# 基础操作

Cursor 是个能力挺全的 AI 编程搭子：生成代码、补注释、造测试用例，都能代劳。

## 三步装好

1. **取安装包**：打开官网 https://www.cursor.com/ ，按自己的系统（Mac、Windows 或 Linux）挑对应版本。
2. **跑安装**：双击安装包，顺着提示走完。
3. **进账号**：首次启动注册一个，老用户直接登录。

## 核心能力

### 让 AI 写代码

1. **唤起**：Windows/Linux 按 Ctrl+K，Mac 按 Command+K。
2. **讲需求**：对话框里用大白话描述，比如“用 OpenCV 写个读取 mp4 的 Python 函数”。
3. **定去留**：结果出来后，Accept 留下，Reject 丢掉。

### 注释与优化

1. **补注释**：选中已有代码，Ctrl+K 让它写出详细注释。
2. **求优化**：选中代码后按 Ctrl+L 开聊，问它这段在干什么、哪里能改得更好。

### 补测试用例

给出输入，它能自动生成测试用例，帮你确认代码是否可靠。

### 项目层面

1. **跨文件动手**：Ctrl+I 面向整个项目改，新建、删除文件都在射程内。
2. **挂外部知识库**：把外部文档加进来，写代码时随时问答。

# 用得顺手的经验

Cursor 门槛低，聊两句就有代码。想真正提效，下面这些值得照做。

### 1. 把目标讲清楚

1. **描述要具体**：“用 Python 和 Flask 做一个用户注册功能”，比笼统一句“写个注册”强得多。
2. **拆步推进**：复杂功能切成几段，先落地登录，再往上加注册。

### 2. 提示词有讲究

1. **系统提示**：在设置里写 System Prompt，把需求和习惯交代清楚，AI 的建议会更贴合你。
2. **给约束**：点明技术栈与限制，例如“用 TypeScript，遵循最佳实践”。

### 3. 快捷键练熟

1. **自动补全**：Tab 触发智能补全，片段来得很快。
2. **边写边问**：Ctrl+L 唤出对话框，即时交流、即时找答案。

### 4. 过审与留痕

1. **逐段审**：AI 产出别照单全收，确认符合项目要求、风格统一。
2. **上 Git**：开发过程配合版本管理，改动可追溯，也更安全。

### 5. 文档和注释别省

1. **早出文档**：项目起步就让它生成一份像样的 README，目标和功能都写明白。
2. **顺带注释**：生成代码时一并要注释，可读性立刻不同。

### 6. 把外部知识接进来

1. **导入开发文档**：当成知识库挂上去，写的时候随时查、随时问。

### 7. 保持更新

1. **版本勤升**：定期更新到最新版，新功能和缺陷修复都在里面。

这几条落到位，Cursor 的上限才真正打开，效率与代码质量会一起往上走。

# 偏门技巧

### 界面换中文

插件市场搜“简体中文”，安装 “Chinese (Simplified) (简体中文) Language Pack for Visual Studio Code”，重启即变中文界面。
换语言的路子：View → Command Palette，输入 Configure Display Language，挑一个就行。

![](img/1a795159357998cd94d40f8dacd44f4b.png)

### 快速配好 .cursorrules

插件市场搜 “Cursor rules”，装 “花生: 中文 Cursor Rules”；回到资源管理器，右键点 “花生: 添加 Cursor 规则文件”。
它预置了常见的前后端规则，比手动复制粘贴省一点事。

![](img/b67ca72ce0ce6430ebc8d0811b8d3e4a.png)

### 高级模型怎么一直用下去

白嫖总有额度见底那天，撞上 You've reached your trial request limit 时，按稳定程度从低到高有三条路：

1. 注销账号，重新登录

![](img/f67badeb90c1235db41eab68f5aabedf.png)

1. 换机器 ID，工具可从这里取 https://github.com/yuaotian/go-cursor-help
2. 闲鱼买订阅，价格便宜；共享号存在被封的风险
3. 官方订阅，20 刀每月，觉得值就付费，这条最稳

### 快速摸清一个项目

真实开发里，接手历史代码、翻一个新 GitHub Repo 是常事。文档残缺、代码又绕、自己也不是大神，硬啃源码实在太慢。有 AI 就换了个局面。

![](img/4d498b004efa4eac4f5ea90fcc318f4c.png)

前几天我刷到 https://github.com/ericciarla/trendFinder ，想弄懂它。做法是在 Cursor 里打开该项目，Ctrl+L 唤出 Chat，把需求写明白：请梳理这个 repo，简洁清晰地讲清项目目的、软件架构、关键模块和数据架构，方便我二次开发。 随后 Ctrl+Enter，切到与 Codebase 对话。

多轮追问都支持，关于这个项目的一切疑问都能在 Chat 里解决。摸老代码、上手新仓库，效率完全不一样。

去年有个 bloop.ai 也做这类对话，当时挺好用，如今已经式微。更好的工具一出现，用户会毫不留情地丢掉旧的。AI 时代，知识和工具都老得飞快。

### 个人知识库

跟 Codebase 对话，本质是把整个项目文件夹做了一遍 RAG。效果未必最佳，速度一定最快。
把 Codebase 的对象从代码换成文本，一个个人知识库就成形了。Cursor 瞬间变成轻量版 AnythingLLM，零门槛且高效。
我有一批讲打造个人 IP 的电子书放在某个目录。在 Cursor 里打开它，Ctrl+L 开聊，问一句“个人 IP 的核心定义是什么”，再 Ctrl+Enter 与 Codebase 对话。
知识一口气灌进来的那种爽，很难形容。

![](img/b8b794a3a0ce153ca17de95b66a05df9.png)

### 把聊天记录导出来

聊出来的东西有价值，想存档或分享，可 Cursor 目前没有顺手的保存入口，全选复制也别扭。

**插件导出**

推荐 SpecStory，安装方式和前面那个中文插件一样。

![](img/f27184a827dcfda28bb20e06261fe945.png)

装完按 Ctrl+Shift+P（或 查看 → 命令面板），输入 share，联想项里会出现 SpecStory: Share Composer and Chat History，点它并挑中要导的会话，内容就落到一个网页上。

![](img/e26c53965d436e7f40570f937431c63a.png)

生成的网页长这样 https://share.specstory.com/stories/a2ba22b1-f4f6-4929-9f30-2e2337a77d52

![](img/ad138dcd6bcf57aa981f29ab4560a16f.png)

**本地浏览器导出**

不愿把对话发到公网，就在本机跑一个 cursor-chat-browser 服务，安装与用法参考 https://github.com/thomas-pedersen/cursor-chat-browser
跑起来后打开 http://localhost:3000/ ，按时间找到对应的 Chat 或 Composer 记录，点 Download。

![](img/4f1d4bd710d8d73caaa93bdfe56fa2a7.png)

### 写稿、改简历

Cursor 底层调的是 GPT-4o、Claude-3.5-sonnet 这类大模型，而大模型本就能写东西，所以 Cursor 自然也能写。
习惯 Markdown 的人会觉得很顺：把文风与要求写进 .cursorrules，在 composer 里下指令，初稿很快就出来；哪段要打磨，选中后用 Ctrl+K 内联对话，让 AI 单独收拾那一节。

![](img/9a0040a81dcfdb79a5f46fa6e339ebd1.png)

同理，简历能改，论文、教案、专利申请也都能写。

你要是还有别的 Cursor 用法，评论区留个言。

#AI编程