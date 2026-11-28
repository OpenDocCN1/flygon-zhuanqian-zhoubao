# Claude Code Skills 指南 1：Markdown 凭什么能管住 AI







## 开场

Claude Code Skills 这个名字，你八成听过。装过一两个的人也不少。在终端里敲下 `/frontend-design`，Claude 给出的东西明显不一样，那一刻多少有点惊喜。

接下来呢？

变在哪儿、为什么变、怎么变的，你答不上来。万一它不灵了，你也不知道从哪儿开始查。更让人心里没底的是：那些装了却从没碰过的 Skills，会不会反过来拖累 Claude？

这些疑问的源头，其实是同一个最朴素的问题：

**一个 Markdown 文件，凭什么能改动一个 AI 模型的行为？**

把它想明白，你才具备搭建、挑选、排错所有 Skill 的地基。想不明白，后面 Description 怎么写、模式怎么挑、架构怎么编排，全是在流沙上起高楼。

更多内容请移步飞书文档

[https://aaf55djl41.feishu.cn/wiki/MmW9wK2bziE2pOkNfSfc21LvnIe?from=from\_copylink](https://aaf55djl41.feishu.cn/wiki/MmW9wK2bziE2pOkNfSfc21LvnIe?from=from_copylink)

---

### 飞书文档正文

【飞书文档内容】

Skill 的本质：一个 Markdown 文件为何能改动 AI 的行为

这是「Claude Code Skills 完全指南」系列的头一篇，整套 10 篇，拼成一张完整的知识网。

开场

Claude Code Skills 这名字你多半听过，装过几个的也大有人在。终端里敲一行 `/frontend-design`，Claude 的输出确实变了样，心里会冒出一丝惊喜。

然后呢？

你不知道它凭什么变，不知道怎么变的，更不知道失效时该去哪儿排查。你也不确定，那些装了却从未打开的 Skills，是不是正在悄悄拉低 Claude 的水准。

答案全压在同一个最基础的问题上：一个 Markdown 文件，究竟怎样改动一个 AI 模型的行为？

这件事想通了，你才算有了搭建、挑选、调试 Skill 的起点。想不通，后面的 Description 设计、模式选择、编排架构，全是在沙子上盖楼。

一、Skill 究竟是什么？——最准确的定义

先把几个流传很广的误会清掉。

Skill 不是插件，不是能独立跑起来的程序。它不会给 Claude 添什么新本事——好比给一个人念一遍说明书，他不会因此就学会弹钢琴。

那它是什么？

说白了，Skill 就是结构化文档，一个 Markdown 文件，负责教 Claude Code 怎样把某类业务动作做对。你开口说一句需求，Claude 识别出意图，把对应 Skill 调出来，再按里面那套多步流程把活干完。

有技术作者讲得更加干脆：Skills 就是提示词，只不过是精心组织过的提示词，底色仍是提示词。

听着挺平淡。可设计上的巧思，恰恰藏在这份平淡里。要看清这一点，得先知道 Skill 长什么样。

一个 Skill 的完整形态

每个 Skill 都是一个目录，入口文件叫 SKILL.md。目录里还可以放可选的附件：给 Claude 填空用的模板、示范输出该长什么样的样例、Claude 能直接跑的脚本，或者更细的参考材料。

一个常见的目录结构：

text

my-skill/

├── SKILL.md           # 主指令文件（必需）

├── templates/         # 模板文件

│   └── report.md

├── references/        # 参考资料

│   └── style-guide.md

├── examples/          # 示例输出

│   └── sample.md

└── scripts/           # 可执行脚本

    └── validate.sh

SKILL.md 内部又分两块：夹在 --- 之间的 YAML frontmatter，负责告诉 Claude 何时该用它；以及 Markdown 正文，写着 Skill 被调用后要照办的指令。

最简的样子：

YAML

---

name: explain-code

description: Explains code with visual diagrams and analogies.

  Use when explaining how code works, teaching about a codebase,

  or when the user asks "how does this work?"

---

Markdown

When explaining code, always include:

1. **Start with an analogy**: Compare the code to something from everyday life

2. **Draw a diagram**: Use ASCII art to show the flow

3. **Walk through the code**: Explain step-by-step what happens

4. **Highlight a gotcha**: What's a common mistake or misconception?

name 那行让它变成一个 /slash-command（敲 /explain-code 就能手动喊出来），description 则帮 Claude 判断什么时候该自动加载。

就这样。不必去 API 注册，没有编译环节，没有运行时，也不用管依赖。一个文件夹、一个 Markdown，摆到对的位置，Skill 就齐了。

于是本文最要紧的问题来了：这么朴素的构造，凭什么撬动这么明显的行为变化？

二、底层逻辑：按需披露

2.1 全塞进去，为什么行不通？

谈 Skill 怎么运作之前，得先弄清它当初要解决什么问题。

Agent 的上下文窗口不是白给的，塞满了要付复合代价。窗口里每一个 token 都在三处消耗你：一是钱，无论直接调 API 还是间接吃额度，你都在按 token 付费；二是时间，输入越长响应越慢，而注意力机制的扩展性并不好；三是质量，长上下文本身就会让效果滑坡。

有条公式得刻进脑子：信息多，不等于效果好。恰恰相反，无关信息是在主动帮倒忙。

其他条件相同时，窗口里装的全是聚焦、相关的东西（样例、该看的文件、工具调用及其结果），LLM 干活的水平会明显高过窗口里堆满杂物的情形。

说得再土一点：有人分析过 Claude Code 的系统提示，里面大约 50 条各自独立的指令。视所用模型而定，这已经吃掉了 agent 能稳妥遵守的指令总量的近三分之一——而这还没算 rules、plugins、skills 和用户自己的话。

也就是说，Claude 能同时记住并照做的指令条数是有限的。多一条无关的，就摊薄一分它对真正要紧那条的注意力。

Skill 的设计起点正在这里：不是喂给 Claude 更多东西，而是在对的时刻，递上对的那一份。

2.2 三层加载机制

做 Skills 最要紧的概念叫渐进式披露（Progressive Disclosure）：先只给够 Agent 判断下一步的信息，等它真需要了，再往里补细节。

落到实现上，Skills 分三层往里灌上下文：Skill 摘要（元数据）、正文（详细指令）、引用文件（补充资料），每一层都只在被需要的那一刻才触发。

画张图更清楚：

text

┌─────────────────────────────────────────────────────────────┐

│                    第 1 层：元数据                            │

│                                                              │

│  常驻 · 约 100 token · 所有 Skill 的 name + description       │

│                                                              │

│  干什么：Claude 每次开场先扫一遍这些元数据，                    │

│        据此判断哪些 Skill 跟手头的活有关                       │

├─────────────────────────────────────────────────────────────┤

│                    第 2 层：完整指令                          │

│                                                              │

│  按需 · < 5,000 token · SKILL.md 的 Markdown 正文             │

│                                                              │

│  干什么：Claude 认定某个 Skill 相关后，才去读全套指令           │

├─────────────────────────────────────────────────────────────┤

│                    第 3 层：支持文件                          │

│                                                              │

│  按需 · 不限体积 · 脚本、模板、参考文档                        │

│                                                              │

│  干什么：只有 SKILL.md 里明确点了名，                         │

│        Claude 才去碰这些文件                                   │

└─────────────────────────────────────────────────────────────┘

这套架构的效率很高：元数据那一层（百来个 token），Claude 扫一遍可用 Skills，找出对得上的；全套指令（不到 5,000 token）要等 Claude 判定适用才加载；随包的资源和文件，更是要点名才动。于是多个 Skills 同时挂着，也不会把 Claude 的窗口撑爆。

Anthropic 官方有个说法：Claude 翻你的 Skill，像新员工翻入职手册，每个任务只取需要的那几页。

2.3 走一遍完整流程

拿一个处理 PDF 的 Skill 举例。开场，系统提示里挂着一句话："PDF Processing - Extract text and tables from PDF files, fill forms, merge documents"。用户说："Extract the text from this PDF and summarize it"。Claude 去读 SKILL.md，全套指令进上下文。它判断：这次不涉及填表单，于是 FORMS.md 没被打开。然后照着 SKILL.md 的指令把活干完。

有个细节值得盯住：用户问的是营收，Claude 读完 SKILL.md，看见里面提到 reference/finance.md，便用 bash 把那份文件取来。sales.md 和 product.md 就静静躺在磁盘上，一个上下文 token 都没花。

一个 token 都不占——这正是渐进式披露最值钱的地方。你装 30 个 Skill，只要当前任务只牵扯 1 个，剩下 29 个的正文和附件根本不进你的窗口。

2.4 由此推出的一个结论

这套结构带来一个多数人没留意的事实：

你的 Skill 能不能被用上，全押在第 1 层那百来个 token 的 name 与 description 上。

换句话说，被发现的重担，全压在 description 肩上。写得太虚，比如"helps with documents"，Claude 根本判断不出该在什么场合喊它。得写具体："Use when working with PDF files and need to extract text and tables." 默认情形下，何时启用哪个 Skill，由 Claude 看着任务内容和 description 自己拿主意。

description 怎么写，是本系列第 2 篇的全部内容。眼下只需记一句：它不是给人看的说明书，它是给模型看的扳机。

三、它究竟怎么改动模型的行为？

三层加载搞明白了，还得再往下挖一层：那些指令到底怎样"钻"进 Claude 的行为里？

3.1 上下文注入：一场精心安排的"误会"

Skill 的选择环节，代码层面并没有算法路由，也没有意图分类。Claude Code 不用 embedding，不用分类器，也不做模式匹配。它只是把所有可用 Skills 排成文字描述，塞进 Skill 工具的提示里，剩下的交给 Claude 的语言模型自己判。这是纯粹的 LLM 推理。没有正则，没有关键词命中，没有基于机器学习的意图识别。决断发生在 Claude 的 transformer 前向传播里，不在应用代码中。

Claude 一旦决定用某个 Skill：

系统照一条很朴素的流程走：把 SKILL.md 这个 Markdown 读进来，摊开成详细指令，当作一条新的用户消息塞进对话上下文，顺带调整执行环境（能用的工具、用哪个模型），然后在这个被丰富过的环境里接着往下聊。

这里有个细节格外关键：Skill 的指令是以"用户消息"的身份注入的。

于是站在 Claude 的"视角"，它像是忽然收到一条来自用户的、极其详尽专业的请求，被告知接下来该按什么步骤、什么标准、什么格式干活。模型并不"知道"这是 Skill——它只是在消化一段高质量的、结构工整的上下文。

3.2 所以"步骤"和"资料"得分家

注入机制看懂了，一条关键的 Skill 设计原则也就顺出来了：

一个结构良好的 Claude Code Skill，根本原则是把"做什么"与"知道什么"拆开。过程（Process）= Claude 完成任务要依次走的步骤——写进 SKILL.md。上下文（Context）= 把步骤走对所需的背景、规则、领域知识、样例和参考数据——放进 reference 文件。

为什么非得拆？

SKILL.md 只讲过程时，Claude 清楚知道该怎么处理它；一旦它又兼职知识库，模型就得自己分辨哪几句是命令、哪几句是背景——而这份分辨并不总能做对。

一条反直觉却极其实用的规矩：SKILL.md 要写成菜谱，别写成百科。

菜谱会说"先打蛋，再筛面粉"，这是过程。面粉有几个品种、鸡蛋的营养构成、烤箱如何导热，这些知识搁别处，要查再翻。

3.3 顺便说清了某些 Skill 为何白装

原理摸透，一个重要的实验结论也就不难懂了。

Vercel 的测评给出这样的数字：把一份压缩到 8KB 的文档索引直接嵌进 AGENTS.md（也就是常驻上下文），通过率 100%；而 Skills 即便明确指示 agent 去用，最高也只到 79%。不给指示时，Skills 的表现和压根没有文档一模一样。

再具体些：在 56% 采用默认 Skill 配置的评测场景里，agent 压根没调用 Next.js 文档 Skill。取信息的路就在手边，它偏不走。最后 53% 的通过率，和基线分毫不差。

这告诉了我们什么？

这与大量关于 LLM 校准的研究结论一致——模型会系统性地高估自己知道多少。

说白了：Claude 总觉得答案自己已经掌握，于是懒得去翻 Skill。这不是 Skills 的缺陷，这是 LLM 的天性。

但这并不等于 Skills 没价值，只是你得清楚它到底擅长什么。

四、Skills 真正的用处：两类，两种用法

Anthropic 在今年三月更新了官方指南，头一回把 Skills 明确划成两类。这套分类，正是判断"什么时候该用、什么时候别用"的钥匙。

4.1 能力提升型（Capability Uplift）

这类 Skill 让 Claude 去做基础模型要么做不到、要么做得时好时坏的事。Anthropic 那套文档创建 Skills 就是范例，它们把某些技术与套路固化下来，产出质量胜过干巴巴的提示。

常见场合：PDF 里精确定位文本、生成特定格式的图表、按严苛规范写代码。

不过这类 Skill 有个要紧的特性：随着模型变强，它可能慢慢变得不那么必要。到那一天何时来临，Evals（评测）会告诉你。

4.2 偏好编码型 Skill（Encoded Preference）：把团队流程固化下来

这类 Skill 承载的工作流，Claude 每一步单拎出来都做得了；Skill 的价值在于按你们团队的习惯把这些步骤排成一条线。举个具体的：按既定标准逐条核对 NDA 的 Skill，或者从多个 MCP 接口取数、拼出一份周报的 Skill。

它比前一类更耐放，但值不值钱，取决于它跟你真实干活的路径贴合到什么程度。而 Evals 要量的，恰恰就是这个贴合度。

4.3 这个划分为什么不能含糊

Vercel 那组“Skill 打不过 AGENTS.md”的对照测试，验的是第一类能力——参考资料检索：某个 API 怎么写、函数签名长什么样、特定框架版本里的惯用模式。评测考的是 agent 能否检索到这些参考知识——agent 需要掌握特定框架版本的 API 语法、函数签名与使用模式。这些信息属于事实型、静态、体积很小——正因为它压缩率高、体积小，才适合长期驻留在上下文里。

Skill 真正能打出效果的战场在第二类——把你手上的流程编排起来。

五、真实案例：有 Skill 和无 Skill 之间的断层

案例 1：LangChain 内部评测——82% 对 9%

LangChain 自己做的内部测评里，Claude Code 挂上 Skills 之后任务完成率是 82%；把 Skills 摘掉，同一批任务只剩 9%。

这跟 Vercel 那种二十几个百分点的落差不是一个量级，而是 73 个百分点的鸿沟。原因在哪？

LangChain 关心的不是“Claude 知不知道某个 API”，而是“Claude 能不能按正确顺序走完一整套流程”。这恰好落在偏好编码型 Skill 的能力半径内。

评测里被盯住的指标有这么几项：该触发时 Skill 有没有被调用？不该触发时它有没有保持沉默？agent 最终把任务做完了吗？一个任务往往拆成好几步，统计完成的步骤数，才能把“彻底崩了”和“只差临门一脚”分开。Claude Code 一共跑了几轮？就算不挂 Skills 也能做完，挂上之后或许能省下不少轮次。以及 Claude Code 消耗的真实时长是多少？

案例 2：一家公司把整个业务跑在 Skills 上

有位创始人已经在 8 个并行 worktree 里用 Claude Code 做开发、发版本。他干脆把公司日常运营也搬进了 Claude Code。当他丢出一句“给 alpha 用户起个邮件草稿”，Claude 先读出意图，把 co-comms Skill 拉进来，接着走一条多步流程：靠 git config 确认发件人是谁、加载这个人的语气配置、把此前发给同一收件人的历史邮件调出来做语感对齐、写出草稿、落到磁盘，然后停住——必须等到明确批准才会发出去。

全程纯 Skills。没有 agent 去指挥别的 agent。没有工作流引擎。没有任务队列。

每个 Skill 就是一份独立的 Markdown 文件，套同一个七段式模板：frontmatter、什么时候用、上下文、流程、输出格式、护栏，再加一个脱离外部系统也能跑的独立模式。

整套东西大约 2,000 行 Markdown，摊在 12 个 Skill 文件、5 个命令、2 个 agent 和一小撮规则里。对外通过 MCP 服务器接了 8 个系统——Linear、Gmail、Google Calendar、Help Scout、Notion、Sentry、Stripe 和 Granola。数据库那边只摆了 4 张表。

2,000 行 Markdown 撑住一家公司的运转。Skill 的分量就在这里——不靠技术有多复杂，靠的是把人的工作流一字不差地翻译成 AI 能执行的指令。

案例 3：安全审查——输出从“看运气”变成“稳定成型”

一位 WooCommerce 插件开发者做了个安全审查 Skill。起因是 Claude 的默认安全审查“感觉……不太稳”。有时候刨得很深，有时候敷衍了事，拿不到可预期的结构。这简直是 Skill 的教科书场景。

他做了一组 A/B 评测（挂 Skill 对不挂 Skill 的基线 Claude），结果基线拿到 90.5%——漏掉了结构化的通过项检查，也漏掉了几处 WooCommerce 特有的门道。有意思的是，Skill 版本查得更细，耗时反而更短。

要点在于：Skill 的价值不止“这次做对了”，而是“每次都按同一套方式做对”。这就是偏好编码型 Skill 的内核——一致性。

六、常见误区

误区 1：「Skill 不就是升级版提示词？写进 CLAUDE.md 不就行了？」

不行，三条理由：

一是加载时机。CLAUDE.md 会跟着每一个会话进场，所以里面的内容必须放之四海皆准。Skill 只在用得上的时候才被拉进来。你要是把数据库建模指南塞进 CLAUDE.md，Claude 做前端活儿时就会被它带偏注意力。

二是结构化程度。Skill 自带目录，模板、脚本、参考文档、示例都能各归其位。Skills 还多了几项可选能力：一个放支持文件的目录、由 frontmatter 决定调用方是你还是 Claude、以及 Claude 在场景匹配时自动把它载入。Claude Code Skills 走的是 Agent Skills 开放标准，能跨多个 AI 工具复用。

三是可测试性。Anthropic 给出了基准测试模式，拿你自己的评测跑标准化评估。模型换代之后、或者你回头改 Skill 时，都能重跑一遍。它记录评测通过率、耗时和 token 消耗。CLAUDE.md 里的一段话想做 A/B 很难，Skill 却可以。

误区 2：「装得越多越好」

回到第 2 节的原理：元数据层每个 Skill 只吃大约 100 token，但你的 CLAUDE.md 该尽量精简指令——理想状态是只留下对所有任务都通用的那部分。同理，30 个 Skill 的元数据叠起来就是 3,000 token 的系统提示膨胀。更要紧的是——

在拆得很细的构建/Lint/测试分项数据里，Skill 在个别指标上反而输给了基线（测试通过率 58% 对 63%），这说明环境里那些没人用的 Skill 可能带来噪音或干扰。

闲置的 Skill 并不免费。它有可能把 Claude 的表现往下拽。

误区 3：「Skill 写完就收工」

有位开发者坦白：好几个月里，他做 Claude Code Skills 靠的是一种只能叫“求神拜佛”的路子。写好 SKILL.md。测一遍。发出去。向 LLM 之神小声祷告。然后该干嘛干嘛。它真在该出场时出场了吗？¯\\_(ツ)_/¯。它真让 Claude 的输出变好了吗？说实话……不清楚。

这就带出了 Skill 开发里最要紧、却几乎被所有人跳过的那个动作。

七、你今天就能上手的 3 件事

Anthropic 官方最佳实践文档里有一条看着朴素、实际能把多数人的工作流掀翻的建议：

别急着堆文档，先把评测搭起来。 这样你的 Skill 才是冲着真问题去的，而不是冲着你想象出来的问题。具体走法：找差距——先不挂 Skill，让 Claude 跑几个有代表性的任务，把具体的失败点和缺失的上下文记下来；建评测——写三个场景，专门去测这些差距；立基线——量出没有 Skill 时 Claude 的成绩；写最少的指令——只补到刚好填平差距、能通过评测为止；再迭代——跑评测，跟基线比，打磨。

顺着这条原则，再叠上全文的分析，你的行动清单如下：

✅ 行动 1：先摸清手里已有的 Skill

随便挑一个你装过的 Skill，打开它的目录，找到 SKILL.md。把 frontmatter（那大约 100 token 的元数据）和 Markdown 正文（那不超过 5,000 token 的指令）分开读。然后问自己：

它属于能力提升型，还是偏好编码型？

description 是给人看的说明，还是给模型看的触发条件？

SKILL.md 里只有步骤，还是步骤和知识搅在了一起？

✅ 行动 2：跑一次 Before/After

挑一个你常用的 Skill。同一个任务，挂和不挂各跑一遍，把两边的输出截图摆在一起。要是看不出差别——恭喜，你逮到了一个该删的 Skill。

Anthropic 的说法是：别凭想象提前造 Skill。等你手上有真实且反复出现的任务，再去造。最好的 Skill 处理的是你三天两头碰上的事。动手前先问：这件事我是不是至少干过 5 次？往后是不是至少还要干 10 次？两个答案都是“是”，这个 Skill 才立得住。

✅ 行动 3：给 Skill 库做减法

把当前装着的 Skills 全列出来。逐个问：

最近一次它被触发，我说得出是什么时候吗？

它做过 Before/After 对比吗？

它要解决的问题，我每周都会撞上吗？

三个问题里只要有一个答“否”，就认真想想卸载。别忘了：闲置的 Skill 留在环境里会带来噪音，系统干净点更划算。

八、全文知识框架

text

Skill 的本质

│

├── 物理结构

│   └── 一个目录 + SKILL.md（frontmatter + markdown 正文）+ 可选支持文件

│

├── 工作原理

│   ├── 渐进式披露：三级加载（元数据 → 指令 → 支持文件）

│   ├── 上下文注入：Skill 指令以用户消息的形式进入对话

│   └── 路由方式：全靠 LLM 推理，没有算法路由

│

├── 两种类型

│   ├── 能力提升型：补上 Claude 做不好的事（模型一进步就可能失效）

│   └── 偏好编码型：编排 Claude 本来就会的步骤（耐久，但要守住忠实度）

│

├── 核心价值

│   ├── 不是“塞进更多信息”→ 是“在对的时刻给出对的信息”

│   ├── 不是“把 Claude 变聪明”→ 是“把 Claude 变稳定”

│   └── 不是“一次性指令”→ 是“可版本化、可测试、可拼装的知识单元”

│

└── 关键约束

    ├── 发现全靠 description（约 100 token 定生死）

    ├── 闲置的 Skill 不免费（会掺进噪音）

    └── 写完不算完（还得评测、还得改）

下一篇预告

Skill 的本质搞明白之后，实战里撞上的第一个问题是：你精心写的 Skill，为什么就是不触发？

第 2 篇会钻进 description 字段的设计门道。我会给出一套基于真实测试的完整框架，讲清怎么写出能让 Claude 认出来的 description——顺带说明为什么多数人写的 description，其实是写给自己看的，跟模型没关系。

本文是「Claude Code Skills 完全指南」系列的第 1 篇，共 10 篇。全系列目录：