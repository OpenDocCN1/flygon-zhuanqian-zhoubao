# DeepSeek Harness 普通人指南：不懂代码也能读懂

洋哥问我：“你怎么这么久没发文章了？”我赶紧甩锅：“我老了，手指头都不听使唤了。”洋哥不讲道理，直接晒出自己最近的发文清单——那产出量一出来，我只能鼓掌致敬。为了不落在他后面，我还是得动动笔。

起初我想聊聊 FDE，但回归作总得轻松一点，于是就有了这篇《普通人视角下的 DeepSeek Harness》，算是给自己在“AI 混子”这条路上又刷了个进度条。

把这篇当下饭菜来读。要是有看不懂的地方，大概率是我也没搞明白，所以千万别来问我。偷偷说一句：选在这个时段发布，大概没什么人能看到，我挺安全的。哈哈！好了，不多啰嗦，正文请移步飞书，那边阅读体验更好。AI 时代，开心第一。

---

## 先说背景：为什么要写这篇

DeepSeek 在 8 月 13 日悄悄开源了 Harness（命令行工具叫 dsh），刷了一圈朋友圈。但你翻完会发现：90% 的文章都在堆技术参数，普通人越看越懵。

它到底是个啥？跟 WorkBuddy 有什么区别？我要不要学？怎么上手最快？插件社区现在最缺什么，机会又藏在哪？

没人讲人话。所以我把自己当成“普通用户的互联网脑替”，把官方仓库、新闻稿、dsh-plugin 话题页和社区生态全扒了一遍，用最接地气的方式讲清楚。

本文不短，建议备好饮料慢慢读。

## 一句话定义：它到底是什么？

DeepSeek Harness（dsh）是 DeepSeek 发布的开源 Agent 运行时底座，目前是 v0.1 开发者预览版，采用 MIT 协议。

它的本质不是“一个 Agent 产品”，而是“一切皆插件”的 Agent 操作系统内核。

而 WorkBuddy 是面向终端用户的产品级 AI 助手——你直接说需求，它来执行。

用一句话区分：一个是造同事的工厂，一个是雇来干活的同事。

## 核心区别：WorkBuddy 和 DSH 差在哪？

最根本的差别在于定位：

- WorkBuddy：开箱即用。内置技能、专家、77+ 个连接器、多模态生成，雇来就能干活。
- DeepSeek Harness：裸运行时。模型、工具、UI、循环全是可替换插件，得你自己组装。

它们的口号也截然不同：前者是“全场景 AI 工作台”，后者是“一切皆插件”。

关于关系，不是谁替代谁，而是产品 vs 基础设施，可以组合着用。

## 费用和适合谁

DeepSeek Harness 开源免费，靠 DeepSeek API 模型收费。

WorkBuddy 本来是积分制或订阅，但现在处于混元3模型免费福利期，官方还送大量积分，普通场景间接等于不花钱。不过它不可能一直免费。

目标用户也很明确：

- DeepSeek Harness：开发者、极客、Vibe Coder、技术团队、Agent 构建者、想把 Agent 嵌进自己产品的人。
- WorkBuddy：知识工作者、创作者、普通用户、职场人、企业、组织级协同。

搞清楚自己属于哪类，选型就清晰多了。

## 护城河各有千秋

DeepSeek Harness 靠开放架构、与自家模型的联合优化、插件网络效应筑墙。

WorkBuddy 靠腾讯生态（企微、腾讯文档、会议、乐享知识库、组织通讯录），连接器是它的魂。

这里有个灵魂发问：DSH 壁咚 WorkBuddy，问它——你到底是一个模型调用工具，还是一个真正的工作操作系统？

## “一切皆插件”到底怎么理解？

用一个词概括：乐高底板。

DSH 基于一个叫 Cordis 的元框架。Cordis 只负责插件的“加载/卸载/依赖管理”，而 Agent 的所有具体组件，都是不同的 Cordis 插件。

理解这套设计，只需记住三件事：

**第一，没有“特权内核”。**
框架内部没有一个需要打补丁的核心。所有能力（连 Agent 循环本身）都是插件，都能在“配置层”被替换或重组。你永远不用改 dsh 的源码。

**第二，插件通过“服务 + 事件”协作。**
每个插件向共享 Context 贡献服务、类型化事件、可逆副作用。插件卸载时，它的所有注册会被自动回滚，不留孤儿状态。

**第三，Cordis 的“时空可组合性”。**
- 时间可组合性：卸载一个组件时，副作用能完整回滚，每个 context 变换都带一个“逆”，由运行时追踪。
- 空间可组合性：依赖可声明，context 一变就反向通知组件。官方甚至给出一套演算，证明该性质能从单个组件传导到整个系统。

用大白话解释：

你装过那种“装好就定型”的软件吧？DSH 把每一块都做成能随时换掉的零件。底层是一个只管插件的微内核，职责只有一件事：谁该加载、谁该卸载、彼此怎么协作。

往上分三层组装：第一层是必装的基础包，第二层是一组组打包好的组合包，第三层是补丁，按名字定位到具体插件去覆盖。

最上面是四种运行模式，换模式就是换一套插件组合，一行代码都不用改。模型、工具、文件、沙箱，连驱动整个 Agent 运转的主循环本身，全都是插件。运行时想换哪块换哪块。

你写代码最怕什么？怕改一个地方，全塌。

DSH 用三条机制兜底：

1. 每个插件从排队、启动、运行到卸载，全程有记录，状态一目了然；
2. 谁先启动不由写的先后顺序定，由依赖关系定——你声明需要某个能力，那个能力没就位，你就安静排队，不崩；
3. 插件卸了，它开过的定时器、挂过的监听器、注册的子插件，全部自动清干净。

它跟别的 Agent 框架最大的不同，不是“支持插件”，而是“整个产品就是插件的组合”。

想扩展，不是在源码上打补丁，是在旁边挂一个，拆了还能原样回滚。

好的系统不追求“我多完整”，它追求“哪块都能换”。

所以，“一切皆插件”不是营销话术，而是一种工程承诺：任何能力都不是写死的，你都能用配置把它换掉或拼出新组合。

## 怎么用别人的插件？怎么自己做？

**用别人的插件：**

跑 `npx @deepseek-ai/dsh web` 起一个 Web UI（默认 http://127.0.0.1:3080）。

装好 npm 包后，在 `cordis.patch.yml` 或 `--patch` 里挂载；用 `--dump-config` 看实际加载了哪些东西。

具体命令：

```bash
# 1. 启动 DSH Web
npx @deepseek-ai/dsh web

# 2. 安装插件（三种来源都支持）
dsh plugin --profile web add <npm包>              # 已发布的 npm 包
dsh plugin --profile web add "github:作者/仓库名"   # 直接从 GitHub 装
dsh plugin --profile web add ./本地插件目录          # 本地路径

# 3. 重启 dsh 服务，刷新页面，到设置页管理插件
```

装好后，声明了 `dsh.bundle` 的插件会自动进入 profile 的层栈并生效。纯 Cordis 插件通过 profile 的 `cordis.patch.yml` insert 行挂载，配置 HMR 实时生效，不用重启。

**去哪找插件？**

https://github.com/0xsline/awesome-deepseek-harness

**自己做插件：**

先学 Cordis 插件系统（这是地基）；在 Creation 模式里实验；在 `package.json` 里用 `dsh` 字段声明你的 bundle；打包挂到 profile，打上 `dsh-plugin` 标签发布出去。

官方插件开发教程 + 发布教程：

https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/develop/basic/index.zh.md  
https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/develop/basic/publish.zh.md

如果嫌麻烦，简单路径来了：

1. 直接用创造模式，让 Agent 对话式生成动态插件；
2. 用 `create-dsh-plugin` 脚手架秒建插件骨架：https://www.npmjs.com/package/create-dsh-plugin；
3. 用 vlln/plugin-registry 的 `make-dsh-plugin` skill 引导：https://github.com/vlln/plugin-registry；
4. Electricitysheep/dsh-handbook 是 0 到 1 深度手册（安装/插件开发/性能调优）：https://github.com/Electricitysheep/dsh-handbook；
5. 官方仓库还内置了教 Agent 写插件的 Skill（cordis-plugin-development、editing-cordis-compositions）。

看到这里脑子出现问号了？没关系，你不去问 AI，你瞅我干啥？

## 什么时候用 WorkBuddy，什么时候用 DSH？

一句话讲清楚：

- 要“立刻把事做完” → 用 WorkBuddy
- 要“造自己的 Agent / 嵌进产品 / 要可观测可审计” → 用 DSH

**用 WorkBuddy 当……**

你想立刻把事做完：写稿、研究、数据分析、做图/视频、自动化任务；

你要的是开箱即用的能力（技能、专家、飞书/GitHub/腾讯文档等连接器）；

你不想碰基础设施、不想配环境；

你是终端用户 / 知识工作者 / 商业创作者。

**用 DeepSeek Harness 当……**

你想造一个自己的 Agent，或把 Agent 嵌进你的产品；

你需要完全可控的运行时：换模型、换工具、换 UI、改循环逻辑；

你需要可观测/可审计/可回放（长任务、失败恢复、合规）；

你是开发者 / 工程师 / AI 创业者。

## 想把 DSH 用好，要学点啥？

我劝你别没事找事，但如果真想深耕，应该重点攻克：

Cordis 插件系统（地基中的地基）、TypeScript（DSH 生态的主语言）、DSH 架构分层（session / system-prompt / tools / agent / agent-loop / llm）、Seam 思想、四种运行模式（尤其 PTC 和 Creation）、append-only 日志与 Trajectory 轨迹回放、插件工程化。

给你一个阶梯，从会用 → 会造 → 会教，初步掌握就行了：

**第 0 层 · 概念（1-2 天）**
搞懂 Model + Harness = Agent；Agent Loop（步骤/轮次/工具调用流水线）；对应官方架构文档。

**第 2 层 · 使用（1-2 周）**
1. 学习/命令（压缩、目标、计划）、Skills 的编写与挂载、子代理、工作流、MCP 客户端配置；
2. 成本优化：理解 KV cache 与缓存命中率、prompt 精简、上下文压缩策略；
3. 把 Claude Code/Codex 的 Skills 迁移过来；
4. 熟悉插件 dsh-skillport：https://github.com/Jesse-njx/dsh-skillport

**第 3 层 · 插件（2-4 周，这是拉开差距的关键）**
1. 官方插件开发教程 + 发布教程；
2. 用创造模式对话式造插件；学 make-dsh-plugin skill；
3. 每天刷 dsh-plugin topic 和 awesome 列表，拆解高分插件源码。

**第 4 层 · 框架（1-2 个月，别学了，认清自己）**
学透 Cordis：插件生命周期、ctx 服务、inject 依赖、事件四模式（emit/waterfall/parallel/serial）、ctx.effect 可逆副作用；TypeScript + Node + pnpm；阅读 node_modules/@deepseek-ai/ 下 150+ 包的 README 和 patch 文件。

**第 5 层 · 工程与生态（痴心妄想）**
订阅 DeepSeek Harness Discord 和 GitHub Discussions；关注 dsh-handbook、learn-workbuddy；反向学习 AdamPlatin123 兼容性雷达的检查方法论（DSH 几乎每天发版，插件漂移是常态，能诊断兼容性问题本身就是稀缺技能）。

## 大部分博主都写了，你还能写什么？

已经有的：首发实测、安装教程。

接下来必然出现的：插件 Top10 推荐、与 Claude Code/CodeX 详细横评、薅羊毛/省钱攻略（8/17 涨价 + 免费额度路由）。

你要做差异化，就该做这些他们不做的事：

1. 真上手：从 0 写一个插件，show 代码、打包、挂载、跑通，这是硬通货。
2. 讲透 Cordis 的“时空可组合性 + 无特权内核”，别人讲不清，你讲清，能吸引同行。
3. 可观测性专题：append-only 日志 + Trajectory 回放/分叉，这是 DSH 相对竞品的真杀器，几乎没人深挖。
4. “DSH vs Claude Code vs Codex vs WorkBuddy，什么时候用谁”：给具体场景，不做情绪判断。
5. “缺口就是机会”：自己造一个缺失插件并开源，既是内容又是作品。

## WorkBuddy 和 DSH 怎么组合？

别二选一，组合着用才猛：

- DSH 当生产车间：跑长任务、造定制 Agent。
- WorkBuddy 当交付前台：写插件代码、出图、接飞书 / 腾讯文档做分发。
- 还能用 WorkBuddy 自动化盯 dsh-plugin 的新插件，第一时间追上社区。

具体场景可以这样玩：

🛠 **造插件**：用 WorkBuddy 写/调试 TypeScript 插件代码（它本身就是强编码 Agent），再到 DSH 里 `npx dsh web` 实测调通。

🎨 **做素材**：用 WorkBuddy 的多模态生成（图像/视频）给你的 DSH 插件做 UI 皮肤、演示物料。

📚 **喂资料**：用 WorkBuddy 的研究/检索能力整理领域资料，沉淀成 DSH 插件的 Skill / 知识库。

🔁 **流水线**：DSH Agent 跑长任务（自主编程/多 Agent 协作）→ 输出到工作区 → WorkBuddy 接手润色、评审、发布，经飞书/腾讯文档分发。

👁 **监控生态**：用 WorkBuddy 自动化定时盯 dsh-plugin 话题 / GitHub，有新插件自动汇总推给你。

---

AI 时代，快乐最重要。