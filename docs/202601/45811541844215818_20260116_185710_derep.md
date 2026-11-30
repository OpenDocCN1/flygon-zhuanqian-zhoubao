# Claude Skills 全攻略：2026 最新入门与实操

大家好，我是XXX。关于 Claude Skills，我酝酿这篇笔记已久。眼下这东西热度极高，我浏览过不少大神的拆解，也囤了一大堆学习资料。在反复钻研官方技术博客之后，我想把自己的上手体验和心得整理出来，供大家参考。

本文将围绕五个模块展开：

1. Claude Skills 是什么
2. Claude Skills 与 MCP 的异同
3. Skills 的使用方法
4. 几款实用的 Skills 推荐
5. 如何自定义 Skills

![](img/e0c3b8c8c940902c2eedf96734795da1.png)

# Claude Skills 是什么

在我看来，Claude Skills 就像是大模型的“技能工具箱”，内部是一套可重复使用的指令集。它把团队的工作流、业务逻辑以及领域知识进行封装，从而弥补 AI 在专业领域知识上的不足。具体来说，Skills 把特定的程序化知识、业务规则和可执行脚本打包在一起，让 Agent 的运行像标准工作流一样更加稳定可靠。

![](img/670d2e7d27b95c78ae5bde6d2b1b8542.png)

从实际使用角度看，Skills 本质上是一个装有指令、脚本和资源文件的文件夹，大模型可以按需动态加载。其底层机制叫作“渐进式披露”，意思就是只在真正需要时，才载入技能的详细说明，这样可以节省宝贵的上下文空间。Skills 引入了一种全新的人机协作范式：以前每次对话都要手动喂给 AI 背景资料和操作手册，现在只需把这些知识打包成技能，交给 AI 去调用即可。

![](img/65e58dfa05f2456686054cd387d4cae1.png)

搞清楚 Skills 之前，得先明白当前 AI 存在哪些痛点：

第一，对话具有临时性。每次新开一个聊天窗口，都得从零开始，AI 很难记住之前的讨论内容、项目背景或团队流程。

第二，知识比较分散。团队积累的经验（比如数据结构、业务逻辑）散落在 Wiki 和各类文档里，AI 无法直接读取。

第三，重复劳动过多。开发者或用户需要在提示词里反复解释细节，既费时间，也容易导致 AI 产出不稳定。

![](img/0f19cebf6ed2fe455ed190584b5b8e48.png)

打个比方，这就好比新入职的员工想要快速融入项目，必须掌握大量知识和技能。而 Skills 则像是专门为 AI 定制的模块化知识包，让它能够快速上手。

![](img/3378f75ddf6e6326b7302402d033f52a.png)

Skills 的核心机制是“渐进式披露”（Progressive Disclosure）。它通过分层加载信息，确保 AI 在需要时就能拿到相应知识，同时把上下文的利用效率发挥到极致。

![](img/a99b0b62dcfc4c610f521678bbb6ffba.png)

如果从目录结构来看，一个典型的 Skills 文件夹通常包含三部分：

1. scripts：用于存放可执行脚本。
2. references：用于存放按需加载的详细文档，例如数据库表结构、API 规范、代码片段等。
3. SKILL.md：核心指令文件，定义触发条件和执行指引。

![](img/5cffe226f8482e0023e4213dce1d46ea.png)

接下来，我们来拆解一下 SKILL.md 的内部结构：

![](img/a91b1de22af30d35d22609356a6dd2ed.png)

一个 Skill 能否被精准激活，很大程度上取决于 SKILL.md 中 description 部分的质量。这不只是简单的关键词匹配，而是 Claude 基于语义，对该技能的能力范围和适用场景进行理解。

![](img/3205f5db1e68b05a2fe13861f4273b90.png)

Skills 是打造强大 AI Agent 的关键基石，但它不会单打独斗。要想释放最大价值，还得搞清楚它在 Anthropic 生态中，如何与其他组件协同配合。

![](img/54f3d3eeb36d93a32830774a805813a2.png)

# 与 MCP 的区别与联系

大家最容易混淆的，莫过于 Skills 与 MCP 的区别。

![](img/bfe4fd341e89c7bcda094a6e64484871.png)

简单来说，MCP 是一套标准协议，好比 AI 的手脚，负责连接各种外部工具；而 Skills 侧重于程序化知识，赋予 AI 工作流能力，让它能稳定地完成特定任务。

举个例子：假设有一个调研报告 Skill，它可以借助 MCP 连接 Google Drive 查找最新周报，再从 GitHub 拉取竞品开源代码的数据。Skill 本身提供分析框架，告诉 AI 如何做 SWOT 分析，最后再交给 subagent 去执行。

![](img/d556b7d91e93998e16391067fa2a2ed0.png)

# Skills 怎么用

具体该如何使用 Skills 呢？目前不少 AI 编程环境都已支持，例如 Claude Code 和 OpenCode。下面就以 Claude Code 为例，分步骤说明使用方法。

**第一步：安装 Claude Code**

建议采用原生方式安装，相比 npm 更稳定，也能及时获得更新。在终端执行：

curl -fsSL https://claude.ai/install.sh | bash

然后切换到任意文件夹，在终端输入 claude 即可启动。

![](img/7ba03c96ad7d0340e900d3818e3ce6f1.png)

不过，使用前还需要配置 API。选择不少：官方 Claude 比较昂贵，中转 API 性价比更高，甚至可以选 GLM 4.7，相对划算。我个人还会装一个 CC Switch 工具，方便统一管理多个 API 的配置。

![](img/da2ae482345b0197917e273872cf7f86.png)

**第二步：在 Claude Code 中安装 Skills**

安装方式一共有三种：

方式一：自然语言安装。你可以直接下达指令，让 CC 帮你安装，比如：

帮我安装下 skill，项目地址是：https://github.com/anthropics/skills/blob/mai n/skills/pptx

![](img/46110eef0edf6750638f7c74debed6bb.png)

CC 能理解你的意图，并直接完成安装：

![](img/56237505c07df5093f80bf4df769ac9c.png)

方式二：手动安装。下载 Skill 的安装包，直接放入 .claude/skills/ 目录下：

![](img/70645382a26d237ecc6e1f243d80a931.png)

方式三：注册命令。在 Claude Code 中运行以下命令，将该仓库注册为 Claude Code 插件市场：

/plugin marketplace add anthropics/skills

然后，在插件市场中搜索相关插件：

![](img/6b2ea111689ebd39676618047ff19b90.png)

通过插件市场安装的 Skills，需要在 .claude/plugins/marketplaces/ 目录下查看：

![](img/9701111df02bb5ce8466c6606da5ea7b.png)

当然，也可以直接用命令安装插件：

/plugin install document-skills@anthropic-agent-skills

安装好 Skills 之后，需要重启 Claude Code。

使用时，你可以直接指定某个 Skill，也可以让 Agent 根据用户意图自动选用合适的 Skill。

例如输入提示词：

用 pptx skill 创建一个关于 Claude Skills 的演示文稿

![](img/04a901555824415d011c47df22b16f1f.png)

你会看到它先用 HTML 编写 PPT，然后调用 pptx Skill 中的 html2pptx.md 约束，把 HTML 转成 PPT。

![](img/b9eb6d3c04026ab6f165ed80e238e708.png)

而这个 html2pptx.md 约束文件，本质上是对 HTML 转 PPT 的一系列规则和条件，以 Markdown 形式进行约束。

![](img/7a0bc367c7bc7ef6dab5195f9e4303f3.png)

经过一番操作，Claude Skills 终于搞定了。

![](img/f82cdb0014cd7b0af31c5683c62a3b05.png)

我们来看下效果：

![](img/0f92a15803814efd8e90e701568509c1.png)

靠，效果非常不错。一个制作 PPT 的 Skill 就这样安装好了。

# 值得安装的 Skills 推荐

Anthropic 官方的 Skill 仓库里收录了不少实用的 Skill，开源地址：https://github.com/anthropics/skills

![](img/f0cc8cdb45a2fddc2435b55ff0838a9e.png)

另外，Skills 市场也是一个不错的来源：https://skillsmp.com/zh，目前已经收录了 58925 个 Skills：

![](img/354fc4b87c55f472af5bdeb4f88132c0.png)

你可以在这里用 AI 搜索想要的 Skill，也可以按分类浏览。

![](img/d307d1616e373bd7f4e894e986eb2d12.png)

那么，哪些 Skill 值得安装？我挑了几款给大家推荐：

1. skill-creator。Anthropic 官方出品，能够自动编写 Skill 的 Skill。

![](img/4520c3421eb888e7383dc46e37f33ca1.png)

地址：https://github.com/anthropics/skills/tree/main/skills/skill-creator

2. Superpowers。一套完整的软件开发工作流 Skill，涵盖需求文档、开发、测试等环节。

![](img/e39ae10b02eac3c3ceca62370dac3bed.png)

地址：https://github.com/obra/superpowers

3. X Article Publisher Skill。专门用来发布 X 平台文章的 Skill，解决了此前的痛点。

![](img/1528ad6398571e6cfa127eb476279c2a.png)

地址：https://github.com/wshuyi/x-article-publisher-skill

4. NotebookLM skill。可以在 Claude Code 中直接与 NotebookLM 对话，并把 PDF 上传到 NotebookLM。

![](img/60f11f47bb46dbb8ee392aabbff7c625.png)

地址：https://github.com/PleasePrompto/notebooklm-skill

5. obsidian-skills。由 Obsidian 老板亲自开发的 Skill，能生成增强型 Markdown，自动添加标签和日期，且不破坏原有格式，生成内容可直接存入 Obsidian 库，还能直接生成 Obsidian Canvas 白板。这个 Skill 甚至可以直接在 Obsidian 内安装。

![](img/03d64a73e7d7225b70f89d46fc709ba2.png)

然后输入提示词：

用obsidian-skills画一个 canvas 来解读这一篇文章"开源版 Claude Code 火爆全网，已狂飙 51.7k Star。。。"

![](img/91bb141c2c69ec01c4dfbb54ee6b5370.png)

你会发现，图很快就生成出来了：

![](img/6632b9aba3dd58ccd39089f83084c7f9.png)

# 如何自制自己的 Skills？

![](img/12e299021f0a972aaaa77845229301d6.png)

我非常推荐先安装 Anthropic 官方的 skill-creator，它是专门用来创建 Skill 的 Skill。

![](img/4520c3421eb888e7383dc46e37f33ca1.png)

按同样的方法先把它装好：

帮我直接安装这个 skill，地址：https://github.com/anthropics/skills/blob/main/skills/skill-creator，克隆到我已有的技能目录 ~/.claude/skills 下

![](img/8f053e53f806f70db356216298bc3010.png)

接下来，就可以在 CC 里快速创建 Skill 了。输入：

创建一个 skill，能自动将 pdf 转为 PPT

![](img/407b4cbf09aa62fb2338cea203de5609.png)

然后就可以开始操作创建这个 Skill：

![](img/0a7d15c655e8ef6a5b76777d544bd305.png)

接下来什么都不用管，很快 Skill 就生成好了：

![](img/bd259b44349407bd0b1e00b19458a6fb.png)

对应的文件夹也创建完成了。

![](img/e9f7289eda44ad6e83dd63fc58577723.png)

为了验证，输入以下提示词：

帮我把“值得去的IT公司（武汉篇）.pdf”转为 ppt 格式

![](img/25813ae923bb922d7f70134fd9a374c1.png)

转换完成：

![](img/50114a25772a56c8f574d57320509064.png)

打开项目查看：

![](img/ec40120258be54bca83f2bc1d0a4a93d.png)

看看效果，没问题：

![](img/855cdf38838d4a2397d94e3dbb99e13a.png)

制作一个 Skill 只需几分钟，非常方便。

# 结语

Skills 改变了人与 AI 协作的基本模式，把零散的一次性提示词，转化为持久、可组合的知识资产。通过为 AI 构建可扩展的程序性记忆库，Skills 正在为下一代更强大、更自主、能与人类专家无缝协作的 AI Agent 打下基础。

Skills 把经验和方法打包成技能包，降低了跨领域使用的门槛，让普通人也能更轻松地创建自己的 Agent。

**在我看来，掌握 Skills，就是掌握了将组织智慧规模化的能力。**

未来，Skills 的热度只会持续高涨，涌现出更多优秀的 Skills。

好了，今天的分享就到这里。感谢你的阅读，我们下期再见。