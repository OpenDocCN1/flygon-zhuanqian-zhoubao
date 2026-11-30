# DeepSeek Harness 普通人指南：别被技术参数绕晕

龙哥又催我更新，说我已经很久没发文了。我搪塞：年纪大了，提不动笔。龙哥直接把自己最近的产出列表甩过来，一看那个数量，我只能鼓掌致敬。为了跟上他的节奏，我决定还是得写点东西。

一开始想复出聊聊 FDE，但回归之作总该轻松点，于是就有了这篇《普通人视角下的 DeepSeek Harness》，还特意做了漫画版，算是在“AI 混子”这条路上又往前迈了一步。

把这篇当下饭菜来读。要是哪里看不懂，大概率是我也没搞明白，千万别来问我。悄悄说一句：这个时候发出来，大概没几个人会刷到，我很安全。哈哈！好了，废话不多说，正文请移步飞书，那边阅读体验会好很多。AI 时代，开心最重要。

---

### 情况是这样的

DeepSeek 在 8 月 13 日悄悄甩出一个开源项目 Harness，命令行工具叫 dsh，当时全网刷屏。但细看就会发现：网上百分之九十的文章都在堆技术参数，普通人读完更懵。

它到底是啥？跟 WorkBuddy 有什么区别？普通人要不要学，怎么上手最快？插件社区现在最缺什么，机会在哪里？这些问题，没人用大白话说清楚。

所以我把自己当成「普通用户的互联网脑替」，把官方仓库、新闻稿、dsh-plugin 话题页和社区生态全部翻了一遍，用最接地气的几个问题把它讲透：

- 它到底是什么？
- 和 WorkBuddy 差在哪？
- 普通人要不要学、怎么上手最快？
- 插件社区现在最缺什么，机会藏在哪？

左边有目录，但上面列的几个问题不在目录里。

无论你是想「立刻把事做完」的普通用户，还是想「造自己的 Agent / 嵌进产品」的开发者，这篇都能帮你少走弯路、看清这波风口。

正文约 4000 字，建议喝着【冰阔乐】慢读。

---

### 一句话结论

DeepSeek Harness（dsh）是 DeepSeek 发布的开源 Agent 运行时底座（v0.1 开发者预览 / MIT 协议）。

它的本质不是「一个 Agent 产品」，而是「一个一切皆插件的 Agent 操作系统内核」。

WorkBuddy 则是面向终端用户的产品 AI 助手（你直接说需求，我来做）。

一句话区分二者：一个是造同事的工厂，一个是雇来干活的同事。

---

### 二者到底差在哪？

最根本的区别在定位层：

WorkBuddy：开箱即用。内置技能、专家、77+ 连接器、多模态生成，雇来就能干活。

DeepSeek Harness：裸运行时。模型、工具、UI、循环全是可替换插件，得你自己组装。

口号也截然不同：前者是“全场景 AI 工作台”，后者是“一切皆插件”。

两者关系：产品 vs 基础设施，不是谁替代谁，可以组合着用。

---

### 费用有点特别

DeepSeek Harness 开源免费，靠 DeepSeek API 模型收费。

WorkBuddy 本来是积分制/订阅，但由于现在暂时用混元3模型免费福利期，而且官方还送大量积分，普通场景间接等于不花钱。不过 WorkBuddy 不可能一直免费。

目标用户：清楚自己属于哪类人就会清晰很多。

DeepSeek Harness：开发者、极客、Vibe Coder、技术团队、Agent 构建者、想把 Agent 嵌进自己产品的人。

WorkBuddy：知识工作者、创作者、普通用户、职场人、企业、组织级协同。

---

### 护城河：各有千秋

DeepSeek Harness：开放架构 + 与自家模型的联合优化 + 插件网络效应。

WorkBuddy：腾讯生态（企微/腾讯文档/会议/乐享知识库/组织通讯录），连接器是它的魂。

灵魂发问：DeepSeek Harness 向 WorkBuddy 发问：你到底是一个模型调用工具，还是一个真正的工作操作系统？

---

### 「一切皆插件」怎么理解？

一个词：乐高底板。

DeepSeek Harness 基于一个叫 Cordis 的元框架。Cordis 只负责插件的「加载/卸载/依赖管理」，而 Agent 的所有具体组件都是不同的 Cordis 插件。

关键只有三件事：

① 没有「特权内核」：框架内部没有需要打补丁的核心。所有能力（连 Agent 循环本身都是插件）都能在「配置层」被替换或重组，永远不用改 dsh 源码。

② 插件通过「服务 + 事件」协作：每个插件向共享 Context 贡献服务（Service）、类型化事件（Typed Event）、可逆副作用（Reversible Effect）。卸载时，所有注册自动回滚，不留孤儿状态。

③ Cordis 的「时空可组合性」：时间上，卸载组件时副作用能完整回滚，每个 Context 变换都带一个「逆」；空间上，依赖可声明，Context 一变就反向通知。官方甚至给出演算，证明该性质能从单个组件传导到整个系统。

大白话解释：

你装过那种“安装后就定型”的软件吗？DeepSeek Harness 把每一块都做成随时能换的零件。底层是一个只管插件的微内核，职责就一件事：谁该加载、谁该卸载、彼此怎么协作。

往上分三层组装：第一层是必装基础包，第二层是打包好的组合包，第三层是按名字定位的补丁，覆盖具体插件。

最上面是四种运行模式，换模式就是换一套插件组合，一行代码不用改。模型、工具、文件、沙箱，连驱动整个 Agent 运转的主循环，全都是插件。运行时想换哪块换哪块。

写代码最怕什么？怕改一个地方，全塌。

DeepSeek Harness 用三条机制兜底：

第一，每个插件从排队、启动、运行到卸载，全程有记录，状态一目了然；

第二，谁先启动不由写的先后顺序定，由依赖关系定——声明需要某个能力，那个能力没就位就安静排队，不崩；

第三，插件卸了，它开过的定时器、挂过的监听器、注册的子插件，全部自动清干净。

它跟别的 Agent 框架最大的不同，不是“支持插件”，而是“整个产品就是插件的组合”。

想扩展，不是在源码上打补丁，是在旁边挂一个，拆了还能原样回滚。

好的系统不追求“我多完整”，它追求“哪块都能换”。

综上所述：所有能力靠「服务 + 类型化事件 + 可逆副作用」协作。最关键是 Cordis 的时空可组合性：卸载一个插件可以完整回滚，插件之间的依赖可以声明反向通知。结果就是永远不必改 dsh 的源码，只在配置层换插件、拼插件。

所以「一切皆插件」不是营销话术，而是一种工程承诺：任何能力都不是写死的，都能用配置换掉或拼出新组合。

---

### 插件怎么用？怎么自己做？

用别人的插件：

跑 `npx @deepseek-ai/dsh web` 起一个 Web UI（默认 http://127.0.0.1:3080）。

装好 npm 包后，在 `cordis.patch.yml` 或 `--patch` 里挂载。用 `--dump-config` 看实际加载了哪些东西。

具体命令：

```bash
# 1. 启动 DSH Web（默认 http://127.0.0.1:3080）
npx @deepseek-ai/dsh web

# 2. 安装插件（dsh plugin 会把命令转发给 pnpm，三种来源都支持）
dsh plugin --profile web add <npm包>              # 已发布的 npm 包
dsh plugin --profile web add"github:作者/仓库名"   # 直接从 GitHub 装
dsh plugin --profile web add./本地插件目录          # 本地路径

# 3. 重启 dsh 服务，刷新页面，设置页里管理插件
```

装好后，声明了 `dsh.bundle` 的插件会自动进入 profile 的层栈并生效。纯 Cordis 插件通过 profile 的 `cordis.patch.yml` insert 行挂载（配置 HMR 实时生效，不用重启）。

去哪找插件？

https://github.com/0xsline/awesome-deepseek-harness

自己做插件：

先学 Cordis 插件系统（地基）；在 Creation 模式里实验；在 `package.json` 里用 `dsh` 字段声明 bundle；打包挂到 profile，打上 `dsh-plugin` 标签发布。

官方教程：

https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/develop/basic/index.zh.md  
https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/develop/basic/publish.zh.md

如果嫌麻烦，走简单路径：

1. 直接用创造模式让 Agent 对话式生成动态插件；
2. 用 `create-dsh-plugin` 脚手架秒建骨架：https://www.npmjs.com/package/create-dsh-plugin；
3. 用 vlln/plugin-registry 的 `make-dsh-plugin` skill 引导：https://github.com/vlln/plugin-registry；
4. Electricitysheep/dsh-handbook 是 0 到 1 深度手册：https://github.com/Electricitysheep/dsh-handbook；
5. 官方仓库内置教 Agent 写插件的 Skill（cordis-plugin-development、editing-cordis-compositions）。

有人到这里脑子出现问号？别瞅我，去问 AI。

---

### DSH 和 WorkBuddy，该选哪个？

一句话：

要「立刻把事做完」 → 用 WorkBuddy  
要「造自己的 Agent / 嵌进产品 / 要可观测可审计」 → 用 DSH

用 WorkBuddy 当……

想立刻把事做完：写稿、研究、数据分析、做图/视频、自动化任务；要开箱即用的能力（技能、专家、飞书/GitHub/腾讯文档等连接器）；不想碰基础设施、不想配环境；你是终端用户 / 知识工作者 / 商业创作者。

用 DeepSeek Harness 当……

想造自己的 Agent，或把 Agent 嵌进产品；需要完全可控的运行时：换模型、换工具、换 UI、改循环逻辑；需要可观测/可审计/可回放（长任务、失败恢复、合规）；你是开发者 / 工程师 / AI 创业者。

---

### 想用好 DSH，学点啥？

我劝你别没事找事，但真想钻研，应该重点攻克：

Cordis 插件系统（地基中的地基）、TypeScript（DSH 生态主语言）、DSH 架构分层（session / system-prompt / tools / agent / agent-loop / llm）、Seam 思想、四种运行模式（尤其 PTC 和 Creation）、append-only 日志与 Trajectory 轨迹回放（真杀器）、插件工程化。

给你一条阶梯，从会用 → 会造 → 会教，初步掌握就行：

第 0 层 · 概念（1-2 天）

搞懂 Model + Harness = Agent；Agent Loop（步骤/轮次/工具调用流水线）；对应官方架构文档。

https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.zh.md

第 2 层 · 使用（1-2 周）

1. 学习命令（压缩、目标、计划）、Skills 编写与挂载、子代理、工作流、MCP 客户端配置；  
2. 成本优化：理解 KV cache 与缓存命中率、prompt 精简、上下文压缩策略；  
3. 把 Claude Code/Codex 的 Skills 迁移过来；  
4. 熟悉插件 dsh-skillport：https://github.com/Jesse-njx/dsh-skillport

第 3 层 · 插件（2-4 周，这是拉开差距的关键）

1. 官方插件开发教程 + 发布教程；  
2. 用创造模式对话式造插件；学 make-dsh-plugin skill；  
3. 每天刷 dsh-plugin topic 和 awesome 列表，拆解高分插件源码。

https://github.com/topics/dsh-plugin

第 4 层 · 框架（1-2 个月，别学了，认清自己）

学透 Cordis：插件生命周期、ctx 服务、inject 依赖、事件四模式（emit/waterfall/parallel/serial）、ctx.effect 可逆副作用；TypeScript + Node + pnpm；阅读 node_modules/@deepseek-ai/ 下 150+ 包的 README 和 patch 文件。

第 5 层 · 工程与生态（痴心妄想）

订阅 DeepSeek Harness Discord 和 GitHub Discussions；关注 dsh-handbook、learn-workbuddy；反向学习 AdamPlatin123 兼容性雷达的检查方法论（DSH 几乎每天发版，插件漂移是常态，能诊断兼容性问题本身就是稀缺技能）。

https://discord.gg/Ycq5dCaS4  
https://github.com/Electricitysheep/dsh-handbook  
https://github.com/adongwanai/learn-workbuddy  
https://github.com/AdamPlatin123/awesome-dsh-plugins

---

### 大家都写了，你还能写什么？

已经有的：首发实测、安装教程。

接下来大概率出现的：插件 Top10 推荐、与 Claude Code/Codex 详细横评、薅羊毛/省钱攻略（8/17 涨价 + 免费额度路由）。

想做差异化，就该做别人不做的事：

1) 真上手：从 0 写一个插件，show 代码、打包、挂载、跑通，这是硬通货。  
2) 讲透 Cordis 的「时空可组合性 + 无特权内核」，别人讲不清，你讲清，能吸引同行。  
3) 可观测性专题：append-only 日志 + Trajectory 回放/分叉，这是 DSH 相对竞品的真杀器，几乎没人深挖。  
4) 「DSH vs Claude Code vs Codex vs WorkBuddy，什么时候用谁」：给具体场景，不做情绪判断。  
5) 「缺口就是机会」：自己造一个缺失插件并开源，既是内容又是作品。

---

### WorkBuddy 和 DSH，怎么组合？

别二选一，组合着用才猛：

DSH 当生产车间：跑长任务、造定制 Agent；  
WorkBuddy 当交付前台：写插件代码、出图、接飞书 / 腾讯文档做分发。  
还能用 WorkBuddy 自动化盯 dsh-plugin 新插件，第一时间追上社区。

具体可以这样玩：

🛠 造插件：用 WorkBuddy 写/调试 TypeScript 插件代码（它本身就是强编码 Agent），再到 DSH 里 `npx dsh web` 实测调通。

🎨 做素材：用 WorkBuddy 的多模态生成（图像/视频）给你的 DSH 插件做 UI 皮肤、演示物料。

📚 喂资料：用 WorkBuddy 的研究/检索能力整理领域资料，沉淀成 DSH 插件的 Skill / 知识库。

🔁 流水线：DSH Agent 跑长任务（自主编程/多 Agent 协作）→ 输出到工作区 → WorkBuddy 接手润色、评审、发布，经飞书/腾讯文档分发。

👁 监控生态：用 WorkBuddy 自动化定时盯 dsh-plugin 话题 / GitHub，有新插件自动汇总推给你。

---

AI 时代，快乐最重要。

🧠 构建 DSH 插件时，让 WorkBuddy 专家系统做架构顾问

img_36.png

image

想了解 DSH 插件社区目前的现状，以及还缺少什么？我在 GitHub 的 dsh-plugin 话题下梳理了社区已有的插件，并按功能将它们划分为 10 大类。

📚 学习与科研：这类出人意料地受欢迎  
📦 发行版与基础设施：打包分发正成为补位重点  
🎮 娱乐与整活：带有明显中国社区特色，氛围独具一格  
🔔 通知与集成：IM 对接才刚刚萌芽  
🔗 浏览器与电脑控制：仍处于早期阶段，尚未成熟  
🛠️ 工具、文档与数据类  
🤖 Agent 能力与工作流：记忆、自动化和多智能体协作是热门方向  
👁️ 视觉能力：在 V4 这类纯文本模型中属于刚需，也是全生态星标最高的插件方向  
💻 TUI 终端：官方仅有 Web 端，TUI 方向属于空白补位  
🎨 UI、皮肤与桌面增强：最大热点，官方界面极简，社区正在疯狂进行功能补充

img_37.png

image

一个规律很明显：社区用户更青睐「可见、有趣」的消费级插件。视觉、陪伴、内容、UI 类插件点赞居高；而底层基础设施类点赞普遍偏低。

以下是几款备受追捧的插件：

- colleague-skill：「数字生命」类 meme，偏情感方向，并非技术主流，参考时需打折看待  
- OpenBiliClaw：侧重内容发现  
- deeptide：macOS 端的编码 Agent  
- mobius：一款自进化的 Agent 操作系统  
- modlens：视觉方向插件  
- MuseAI：角色互动体验  
- agent-vision-toolkit：视觉工具集  
- dsh-web-ui：UI 功能合集  

最大的缺口，也正是最大的机会：

img_38.png

image

官方记忆插件 dsh-memory 已被移除，长期记忆功能属于刚需，目前市场空白；  
MCP 连接器生态薄弱，能够对接外部系统的桥梁太少；  
RAG 与向量库极为稀缺，知识库能力几乎是空白地带；  
语音、部署和移动端都还处于起步阶段；  
企业安全合规领域完全空白，尚无人涉足；  
中文本地化教程稀缺，这对内容创作者而言是难得的黄金窗口。

总结一下：DSH 将构建 Agent 的门槛，从编写框架降低到了拼装插件。接下来真正有价值的，在于你能否精准捕捉这些空白，打造出社区真正需要的插件。而 WorkBuddy 的作用，是帮你把脑中的创意快速转化为可组装的乐高积木。现在，去组装属于你自己的银河战舰吧。

关于作者  
潘达，连续创业者，一直坚信阅读、写作、科技与商业实践的价值。  
个人标语：以 AI 为杠杆，以人性为底层，追逐商业力量。