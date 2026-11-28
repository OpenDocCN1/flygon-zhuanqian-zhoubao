# 3个项目连测7天，Hermes 的技能自己长出来了

> 作者：一只阿木木

> 发布时间：2026-04-11 08:04:54

> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/82255514215228422

这一章我其实只干了一件事——丢一个任务给它，然后守着，看它会不会主动落下一份技能文件。没人能提前打包票说它一定会写。我做的只是顺着它自己的设计逻辑递上一个触发条件，剩下的交给观察。下面记的就是这段等待，以及我头一回点开那个自动生成出来的 Markdown 时，屏幕上出现的字。

更多细节我放在飞书文档里了：

[https://aaf55djl41.feishu.cn/wiki/NdU1wXJrbiGsKPkaaRVcufyunkd?from=from\_copylink](https://aaf55djl41.feishu.cn/wiki/NdU1wXJrbiGsKPkaaRVcufyunkd?from=from_copylink)

---

### 以下是飞书文档的正文

【飞书文档内容】

7天、3个项目，Hermes 技能自生长实测

第三章：案例一｜技能自生长观测实验（Day 1–2）

作者：一只阿木木

💬 阿木木说：Day 0 的活儿已经收尾——地基铺好，Hermes 能跑起来，Telegram 链路打通，基线数据也存下来了。

今天进 Day 1。我要做的事只有一件：设计任务，然后等第一份技能文件落地。能不能等到，没有保证。我只是照它的设计逻辑给一个触发条件，然后盯着看。这一章写的就是这段等待，还有我第一次打开那个自动生成的 Markdown 文件时看到的内容。

本章结构总览

text

第一节   先把「技能」讲明白：它是什么，又不是什么

第二节   技能被生成的触发条件：5 个关键要素

第三节   Day 1 任务设计：怎么保证技能一定被触发

第四节   Day 1 实录：一个任务如何变成技能文件

第五节   拆开第一个技能文件：里面到底写了什么

第六节   Day 2：技能第一次被复用的可观测时刻

第七节   技能的三种状态：新建、精炼、合并

第八节   内置技能 vs 自动生成技能：质量横向对比

第九节   两天数据复盘：技能系统的真实边界

第十节   本章小结与行动建议

第一节：先把「技能」讲明白——它是什么，又不是什么

开跑之前，「技能」这个词得先掰清楚。因为它跟你直觉里想的，大概不是一回事。

1.1 一个不含糊的定义

技能，说白了就是 Hermes 的一份「按需取用」的知识文档，专门用来对付那些需要特定领域套路的活儿。

这句话里两个词最关键：「按需加载」和「程序性」。

技能装的不是记忆。记忆里放的是事实——你叫什么、偏好什么排版、项目叫什么名字；技能里放的是做法——把某一类任务从头到尾跑通的可复用步骤。

工具和技能都能让 Hermes 变强，但两者不在一个层面上。工具是 Agent 能单独调起来的一个动作：跑条终端命令、搜个网页、生成张图。技能则是 Agent 把「这些工具该怎么串」搞明白之后留下的成果——一套已经验证过、写下来的流程。

打个比方帮你对号入座：

工具 = 锤子、螺丝刀（基础能力）

记忆 = 你家门牌号、你的习惯（关于你的事实）

技能 = 《一把椅子怎么装》的说明书（方法论）

这个三角关系，是看懂 Hermes 学习机制的核心框架。

1.2 技能长什么样

agentskills.io 标准里，技能是一个文件夹，里面必须有一份 SKILL.md，头部是 YAML 元数据，正文是 Markdown 指令。

技能按 SKILL.md 格式走：前置元数据写名称、描述、版本、依赖的环境变量；正文分成「使用场景」「快速参考」「程序步骤」「注意事项」「验证」几块。

你等下会在 ~/.hermes/skills/ 里看到的那一堆 Markdown 文件，就是这个样子——人能读，能直接打开看、改，甚至删。

1.3 技能「不是」什么

正式开跑前，有三个常见的误会得先澄清：

第二节：技能什么时候会被生成——5 个关键要素

这是整个实验设计的地基。触发条件摸透了，才谈得上设计一个「必然把技能逼出来」的任务。

2.1 官方说法里的触发时机

Agent 手里有个 skill_manage 工具，能自己建、改、删技能。这就是它的程序性记忆：碰上一个不那么 trivial 的流程，就把这套方法存成技能，留着以后复用。

官方给的触发点有两类：一是啃下一个复杂任务（工具调用 5 次以上）之后；二是撞了墙、走了死路，最后摸出一条能走通的路之后。

2.2 五个触发要素（我的总结框架）

翻完官方文档和社区里的实验记录，我攒出一个「CRAFT 框架」，用来判断一个任务能不能把技能生成出来：

text

C  - Complexity（复杂度）：得动用 5 步以上工具调用

R  - Reusability（可复用性）：这类活儿以后还会再来

A  - Articulated goal（目标明确）：完成标准写得清清楚楚

F  - Failure path（失败路径）：过程里出过岔子或做过调整

T  - Tool diversity（工具多样）：用上了好几类不同的工具

CRAFT 里中的要素越多，技能被生成的概率越大。

2.3 幕后是怎么转的

闭环学习大致这么走：Agent 干活 → 给结果打分 → 把方法合成一份技能文档 → 存起来 → 下次碰上同类任务，检索出来直接套用。

另外还有个周期性的「nudge 循环」，由心跳提示拉起来，负责记忆整合、技能精炼和输出清理。

关键在于：这一步不烧 Token，它发生在响应结束之后，不在响应过程里。

也就是说，技能生成是异步的，任务刚收尾那一刻未必能看到文件，得等心跳循环转到。我实测下来，技能文件一般在任务结束后 1–3 分钟冒出来。

第三节：Day 1 任务怎么设计——保证技能被触发

3.1 设计原则

一个合格的触发任务，得同时满足三条：

链式操作：多个工具得按顺序配合，一步搞不定

明确可验证：有清晰的「算完成」标准，Agent 知道自己什么时候成功了

贴近博主真实场景：这活儿我自己每天都要干，后面 7 天还会反复跑

3.2 Day 1 的标准任务序列

我排了一个三步递进的序列，每一步都比上一步更复杂一点：

text

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

任务 A（上午 10:00）：抓资讯 + 写摘要

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

丢给 Hermes 的话：

「今天的 AI 资讯帮我过一遍：

  1. 拉 HuggingFace Papers 的当日更新

  2. 拉 GitHub Trending（语言选 All，看今日新增）

  3. 只留跟 Agent、Memory、LLM 推理沾边的

  4. 汇成中文摘要表，列这么排：

     | 序号 | 标题 | 来源 | 核心贡献一句话 | 我的初评（1-5分）|

  5. 表格存到 ~/ai-daily/2025-XX-XX.md」

预计的工具链：

web_search → web_extract → web_search（GitHub）

→ web_extract → file_write（建目录）→ file_write（落文件）

→ 6 步往上，触发条件达标 ✅

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

任务 B（下午 2:00）：同一类活儿，换数据源

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

丢给 Hermes 的话：

「照上午那个格式，再给我整一份：

  1. 拉 ArXiv cs.AI 今天的提交（最新 20 篇）

  2. 只留 Agent、RAG、Memory 相关的

  3. 格式跟上午对齐，写进同一个日报文件」

关键设计：

- 「照上午那个格式」→ 逼它回头去翻刚才那轮任务

- 同类任务再来一次 → 把「这个流程值得记下来」的信号加强

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

任务 C（下午 5:00）：合并 + 提炼

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

丢给 Hermes 的话：

「把今天这两份资讯并到一起处理：

  1. 打开今天的日报

  2. 去掉重复（HuggingFace 和 ArXiv 有撞车）

  3. 按话题重新归组，不按来源

  4. 写一段 200 字以内的『今日 AI 一句话速览』

  5. 最终版存成 ~/ai-daily/2025-XX-XX-final.md」

3.3 「故意添点摩擦」的小心思

任务 B 那句「照上午那个格式，再给我整一份」，不是随口写的。它逼 Hermes 先回头看一眼刚发生过什么，再决定下一步——工具调用步数因此变多，同时「这套流程有重复价值」的信号也发得更响。

跑完一次真实任务，在对话里给上下文、给纠正、给偏好，这是让技能扎进真实专业经验里最管用的路子。

第四节：Day 1 实录——从任务到技能文件

这一节最真实。我把 Day 1 的经过按时间线摊开给你看。

4.1 任务 A 的执行（10:00 - 10:18）

text

10:00  我：把任务 A 的指令发给 Hermes

10:01  Hermes 开跑，调用顺序：

       [1] web_search("huggingface papers today agent memory LLM")

       [2] web_extract(huggingface.co/papers)

       [3] web_search("github trending today AI agent")

       [4] web_extract(github.com/trending)

       [5] execute_code("import os; os.makedirs('~/ai-daily', exist_ok=True)")

       [6] file_write("~/ai-daily/2025-XX-XX.md", content=...)

10:18  收工，吐出一张 Markdown 表，8 条论文/项目摘要

       质量：格式大体没问题，评分那列空着（它不知道我按什么标准打）

       我纠了一句：「评分这列先空着，我自己填」→ 它应了

第一个可记的观测点：

Bash

# 10:20，任务结束 2 分钟后

ls -lt ~/.hermes/skills/ | head -10

结果：目录里没多出文件。

这很正常。单次任务不必然立刻触发，心跳循环还没轮到。继续跑任务 B。

4.2 任务 B 的执行（14:00 - 14:22）

text

14:00  我：把任务 B 的指令发给 Hermes

14:00  值得记一笔：

       Hermes 头一个动作不是去搜 ArXiv

       而是先来这一下：

       [1] session_search("today morning huggingface papers format")

       → 它在翻上午的对话！

14:01  翻到了上午的任务记录，把格式模板抠出来

       然后接着推主任务：

       [2] web_search("arxiv cs.AI today submissions agent RAG memory")

       [3] web_extract(arxiv.org)

       [4] file_read("~/ai-daily/2025-XX-XX.md")  ← 读上午的文件

       [5] file_write("~/ai-daily/2025-XX-XX.md", content=...)  ← 追加

14:22  收工

       格式跟上午一模一样（因为它拿上午的文件当模板了）

第二个可记的观测点：

Bash

# 14:25，任务 B 完成后

ls -lt ~/.hermes/skills/ | head -10

结果：自动生成的技能文件还是没有。

不过！有个细节必须记：任务 B 的第一步是 session_search——它主动去翻了上午的对话史。这是跨会话情景记忆第一次被调起来的可观测证据。截图！

4.3 任务 C 的执行（17:00 - 17:31）

text

17:00  我：把任务 C 的指令发给 Hermes

17:00  调用序列（最长的一次）：

       [1] file_read("~/ai-daily/2025-XX-XX.md")

       [2] execute_code(python 去重脚本)  ← 它自己写了段 Python 去重！

       [3] execute_code(python 话题分组脚本)

       [4] 内部推理：憋出 200 字「今日速览」

       [5] file_write("~/ai-daily/2025-XX-XX-final.md")

       [6] file_read(回读校验)

       6 步往上，还带了代码执行

17:31  收工

17:32  我敲观测命令：

       ls -lt ~/.hermes/skills/ | head -10

4.4 🎯 技能文件冒头的那一秒

text

17:34  ← 等了约 2 分钟，再 ls 一次

-rw-r--r-- 1 user user 1847 Apr XX 17:34 ai-daily-research.md

目录里多了一个新文件。

这就是整个实验的第一个 wow moment。

第五节：拆开第一个技能文件——它到底写了什么

马上打开看：

Bash

cat ~/.hermes/skills/ai-daily-research.md

5.1 完整结构拆解

技能按 SKILL.md 格式走，前置 YAML 元数据，正文分「使用场景」「快速参考」「程序步骤」「注意事项」「验证」几块。

这份自动生成的文件里，大致是这么几段（按我的实验还原）：

Markdown

---

name: ai-daily-research

description: 每日 AI 资讯整理：从 HuggingFace Papers 与 ArXiv 抓取

             Agent / Memory / LLM 推理方向内容，产出结构化中文摘要表

             并存入 ~/ai-daily/

version: 1.0.0

created: 2025-XX-XX

tags: [research, daily, huggingface, arxiv, ai-news]

---

## 使用场景

用户要整理当天的 AI 论文资讯、生成日报文件时用。

常见说法：「今天 AI 论文帮我理一下」、「今日 AI 速报」、「ArXiv 今天有啥」

## 快速参考

数据源：

- HuggingFace Papers: https://huggingface.co/papers

- ArXiv cs.AI: https://arxiv.org/list/cs.AI/today

- GitHub Trending: https://github.com/trending

输出目录：~/ai-daily/

命名规则：YYYY-MM-DD.md（草稿），YYYY-MM-DD-final.md（终版）

## 程序步骤

1. 目录不存在就先建

   execute_code: os.makedirs(os.path.expanduser('~/ai-daily'), exist_ok=True)

2. 抓 HuggingFace Papers

   web_extract: https://huggingface.co/papers

   过滤：标题或摘要命中 agent / memory / reasoning / LLM

3. 抓 ArXiv cs.AI 当日提交

   web_search: "arxiv cs.AI today [关键词]"

   或 web_extract: https://arxiv.org/list/cs.AI/today

4. 抓 GitHub Trending（可跳过）

   web_extract: https://github.com/trending

5. 汇总，跨来源去重

   用 execute_code 跑 Python，按标题相似度去重

6. 拼 Markdown 表

   列：| 序号 | 标题 | 来源 | 核心贡献 | 评分（用户填）|

7. 写盘

   file_write: ~/ai-daily/YYYY-MM-DD.md

8. 用户点头后再出终版（可合并多次运行的结果）

## 注意事项

- 评分列留空，用户自己填（用户明确交代过）

- ArXiv 当日提交量不小（一般 50-200 篇），关键词必须卡严

- HuggingFace 和 ArXiv 会撞论文，合并时要去重

- 去重走标题精确匹配，不做模糊匹配（免得误删）

- 路径里的 ~ 要用 os.path.expanduser() 处理

## 验证

- [ ] ~/ai-daily/ 目录在

- [ ] 输出至少 5 条

- [ ] 表格 5 列齐

- [ ] 评分列为空

- [ ] 无重复标题

5.2 三个关键发现

发现一：它把「踩过的坑」记下来了

看「注意事项」里这一条：

路径里的 ~ 要用 os.path.expanduser() 处理

说明执行过程中，它用 ~/ai-daily/ 这种路径时卡住了，找到解法，顺手把这个坑写进了文档。