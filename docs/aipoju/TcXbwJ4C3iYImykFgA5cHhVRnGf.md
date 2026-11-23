# 从订阅工具到本地流水线：我如何把会议纪要做成一条优雅的自动化流程

> 来源：[https://dcnhdgcfgvbe.feishu.cn/docx/OyYcd3gpsoJa90x9r1uc1JF6nrb](https://dcnhdgcfgvbe.feishu.cn/docx/OyYcd3gpsoJa90x9r1uc1JF6nrb)

# 前言 被“马拉松会议”逼出来的自动化

## 崩溃的真实场景

![](img/c95d4140740f4ebde8466d69cf6059b2.png)

事情的起因，是一次突如其来的“顶班”。

**领导**安排我紧急支援一个项目。那个项目的特点可以用两个字概括：会多。每天 6-8 小时的马拉松式会议，虽然不需要我主讲，但必须全程在线待命。

作为一个典型的“单线程选手”，这种高强度的分心操作让我几近崩溃：耳朵要听会，眼睛要看代码，手在敲键盘，脑子还要在两种上下文之间疯狂切换。结果就是——白天的时间被会议填满，原本的工作只能拖到晚上加班补。

更搞心态的是，我还得手动整理会议纪要。

我试过 国产众多会议记录工具，少的可怜的额度，还限制单次时长 120 分钟。面对 6 小时的长会，我得把它切成三段录，录完还得手动合并、精修。

那种感觉极其糟糕——**你明知道这场会议对你来说价值密度极低，但你又不得不在场**，你还非得将心力投入ROI 极低的事上。

## 一个凌晨的念头

在某个加班到凌晨的夜晚，盯着屏幕上的代码，我突然冒出一个念头：

> **“**既然只是为了捕捉那 1% 的有效信息，有没有办法让 AI 替我‘听会’，把 6 小时的废话直接压缩成 5分钟的决策清单？”

刚好那段时间在参加 n8n 行动营，我决定不再忍受，自己动手搞一个自动化工具。思路非常简单粗暴：

1.  **本地转录****：用 **Mac 的 Whisper 模型处理录音，零成本且隐私安全。

1.  **AI 总结**：用 DeepSeek 把逐字稿提炼成“决策点 + 待办清单”。

1.  **自动归档**：通过 n8n 工作流，生成 Markdown 文件直接存入 Obsidian。

## 20天后的成果

![](img/6c480c9d6e1fdf4d5e44a1052faa5ab0.png)

工具完成后的20 天里，这条流水线帮我扛掉了 28 场会、约 168 小时录音。如果按我以前的节奏，整理这些纪要每月要花掉大概 40 小时上下（1 小时会议至少 1.5 小时人工整理），现在基本压缩到 2–3 小时就能收尾，粗算下来效率提升在 18 倍左右。

为了验证这套方案到底“值不值”，我专门去扒了市面上主流竞品的最新定价（截至 2026 年 2 月）：

**数据不说谎：**

**即使对****比市面**上“杀疯了”的补贴价，这套本地系统的成本依然只有它的 30%。更不用说对比那些动辄上千元的专业版工具，立省 95% 以上。

更重要的是：在这 20 天里，我再也没有手动整理过一次会议纪要。

现在的流程变成了这样：

> **选**中会议录音 → 右键点击“AI会议转记” → 喝杯咖啡 → 收到飞书通知 + Obsidian 自动归档

![](img/1f4cc99f7eea086cc6ce98050d91987a.png)

这就是我理解的自动化——让低价值的重复劳动，无感地流入你的知识库，把注意力还给真正重要的工作。

## **怎么看这篇文章？**

这篇不是「一次性看完就忘」的爽文，更是我从被会议拖垮，到把会议变成本地自动化流水线的一份拆解笔记。为了方便按需阅读，我简单做个「地图导航」：

> 第一章：市场调研——为什么大厂工具总差点意思？

> 如果你正在用（或准备上手）通义听悟、钉钉闪记、讯飞听见这些工具，这一章会帮你算清：是续费更划算，还是干脆自己搭一套本地方案更值。

>

> **第二章：成果展示与性能指标**

> 如果你担心「自己搓一套」效果不靠谱，这一章会用真实的数据、样例和对比，给你看这条流水线到底能省下多少时间和钱，值不值得你花 3 天搭一遍。

>

> 第三章：进阶玩法——从「省钱」到「优雅」

> 如果你已经有一套能跑的转写+总结流程，但总觉得用起来别扭，这一章会讲我怎么把它打磨成「右键一下 → 喝口水 → 纪要自己长出来」的那种顺手程度。

>

> **第四章：工具选择与避坑指南**

> 如果你已经开始动手，正被各种 Docker 映射、路径权限、模型配置这些细节折磨，这一章基本就是一份「少踩两天坑」的生存手册，你可以按问题直接翻对应的小节。

>

> 第五章：从 0-1 构建会议自动化系统（3 天 SOP）

> 如果你只是想照着抄一套，从第一行代码到右键快捷指令都能落地，这一章就是完整的三天路线图：今天装环境、明天跑通核心代码、后天接上 n8n 和 Mac 快捷指令。

你完全不需要从头到尾一口气读完它。把这篇文章，当成你搭自己那条「会议自动化流水线」时，随时可以回来翻一翻的手册就够了。

# 第一章 市场调研：为什么大厂工具总差点意思？

## 1.1  第一重困境：免费额度的杯水车薪

免费版的转录工具，本质上都停留在“尝鲜”层面，用来撑起日常会议完全不现实。

每天 6–8 小时的会议量，只要你稍微依赖它们，几乎一周之内就能把各家产品的免费额度摸到底：不是按天只给你二三十分钟，就是按月只给你几小时，而且还会附带各种隐性前提（只能实时转写、不能导入录音，只能本家会议软件才能用）。

结果就是，你每次开会前都得心算一下“今天还能用几分钟”，真正需要它帮忙的时候，要么额度见底，要么时长超限。免费额度在广告上看起来很大方，落到高频会议场景里，其实就是典型的“饿不死、也吃不饱”

这就是商业转录工具的**第一重困境：免费额度的杯水车薪**。

![](img/92a35cf5d40a526c73b72d775cd5203b.png)

我实测了市面上主流的国产工具：

1、听脑AI免费版，每日仅20分钟转写时长，对于动辄数小时的会议来说，塞牙缝都不够。

2、讯飞听见个人版看似每月 200 小时，但只给「外部导入文件转文字」5 小时/月。像我这种每月约 132 小时、还要处理腾讯会议、钉钉和自研系统录屏的场景，这点额度几乎一次就能用光，只能 pass。

3、腾讯会议AI 助手、钉钉闪记，这些高度绑定生态，虽然没有限额，但只能本家转录。

4、通义听悟，这是唯一一个前期有赠送免费额度，并且用完后支持外部导入、按需转写、单次时长满足 6 小时。

这些设计逻辑，就是用“饿不死也吃不饱”的免费额度，引导你走向付费。

## 1.2 第二重困境：高昂的成本与严重的额度不足

于是转向付费，却立刻撞上第二重困境：高昂的成本与严重的额度不足。让我给你算一笔残酷的账：

**核心矛盾浮现：** 即使你支付了¥69、¥89甚至更高的月费，获得的月度转录小时数可能都无法满足基本需求。

**这形成了一个“付费的贫穷陷阱”**：你以为花钱买了“无限”，结果花钱买来的是“限制”和“操作复杂度”。

更让人沮丧的是，几乎所有商业工具在输出格式上高度趋同，最终给你一份需要二次加工的“文字流水账”。

它们并未解决“从语音到可分发纪要”的最后一公里问题。

![](img/2382cc74c3deec3f3c86a920cff32479.png)

## **1.3 破局出路：本地化方案**

那么，是否存在一个接近零成本、无单次时长限制、无月度额度焦虑、且能直接输出结构化 Markdown 纪要的解决方案？

答案是：有，那就是**本地化方案**。

![](img/968795fc33dc8661107cc80569abf812.png)

它为何能做到？因为它的成本结构完全不同。商业工具的定价承载了云服务、算力租赁、产品研发和盈利的压力，必须通过“额度限制”和“功能分层”来确保收入。

而本地化方案，一旦部署，边际成本几乎为零。它的无限制不是“**馈赠”，**而是由技术路径（本地计算）决定的天然属性。

商业工具无法提供类似方案，正是因为其成本结构决定了它们必须“计量”和“限制”。这不仅是技术问题，更是商业模式问题。它们售卖的是“服务额度”，而不是“彻底的工具所有权”。

看清这个本质，困境的根源就不再是“工具不好用”，而是我们试图用一套“计量付费”的范式，去满足一个需要“无限量、定制化”的真实需求。矛盾不可调和，破局的钥匙，必然在另一个维度。

# **第二章 成果展示与性能指标**

## **2.1 MVP是什么**

**我花了一天，搭建了一个最小可**行性产品（MVP）：音视频 → 逐字稿 → 纪要

### **2.1.1 核心流程**

![](img/fd8083dbe44a673a96ed3968e065f683.png)

```
音视频文件 → Whisper转录（本地） → 逐字稿 → DeepSeek总结 → MD纪要
```

### **2.1.2 为什么叫MVP**

**MVP（Minimum Viab**le Product）= 最小可行性产品

我选择"最小"，是因为：

+   只做最核心的功能：转录+总结

+   不做花哨的自动化：没有Mac快捷指令、没有n8n工作流、没有Obsidian自动归档

+   快速验证可行性：当天就能跑通

选择"可行性"，是因为：

+   转录准确率95%+（Whisper turbo模型）

+   总结质量高（DeepSeek V3）

+   成本可控（¥3-6/月）

### **2.1.3 输入输出**

**输入**：音视频文件（支持MP4、M4A、MP3、WAV等格式）

**输出**：MD格式会议纪要

+   文件位置：/Users/{用户}/Documents/Meeting-Notes/

+   命名规范：2026-01-31_10:48_{文件名}_纪要.md

+   可搜索、可追溯

## 2.2 **量化成果**

> **这条流水线到底跑出了什么结果？**

先看一个「把它当正规工具用了一阵子」之后的账。

我没有刻意刷数据，而是按真实工作节奏使用这套 MVP：遇到会就录、录完就丢进去。到目前为止，它帮我扛下了这样一批活：

也就是说，在没有改动日常开会习惯的前提下，我已经悄悄把「168 小时的录音」从待办清单里抹掉，只留下可以检索、可回溯的 Markdown 纪要。

### **2.2.1处理能力**

> **一台“会议修罗场”的专用加速器**

这套流水线跑在一台很普通的设备上：

+   硬件环境：Mac mini M4，16GB 内存

+   模型组合：Whisper turbo-4bit（本地转录）+ DeepSeek V3（云端总结）

在这个配置下，不同时长的会议实测表现大致是这样：

换句话说：无论是早会、评审还是那种把人榨干的 6 小时长会，它都能在「你去倒一杯水、回个消息」的时间里，把结果端上来。

### **2.2.2效率对比**

> 从“边听边记”到“全自动后视镜”

如果完全手动整理，一场会议通常要经历这样一套流程：

1.  把录音/视频重新过一遍（60–360 分钟不等）

1.  边听边补关键内容，再打一次字（约 30 分钟）

1.  最后再整理成一份能给老板/同事看的文档（30–150 分钟）

在 MVP 模式下，这套流程变成了非常简单的四步：

1.  把文件拖给脚本 → 1 秒

1.  等待本地转录 → 2.5–30 分钟

1.  等待总结 → 10–60 秒

1.  打开生成好的 MD → 1 分钟内浏览

同样一场会议，两种方式的时间消耗如下：

拉到月度维度看，会更直观一点。

以我自己的节奏为例：

+   月均会议量：20–30 场（以 1–2 小时为主）

+   传统做法：每月需要大约 30–45 小时来整理纪要

+   使用 MVP 后：每月只要 1.8–2.75 小时

拆成数字就是：

换算成人话：每个月凭空多出 28–42 小时，大致相当于重新拿回了 1–1.5 个完整工作日，而且是不需要「额外加班」那种。

## 2.3 成本成果

> 从“月费订阅”到“按量付电费”

前面讲的是「它能多快帮你省时间」，这一节则是「它要你花多少钱」。

### 2.3.1 和主流付费工具的三年账单对比

如果交给市面上主流的 SaaS 工具，同等会议量通常意味着一个「长期订阅关系」。基于公开价位，简单拉一条三年期对比：

同样是三年，主流 SaaS 的成本梯度基本在「几百到四千」之间，而这套本地方案更接近于「每年一顿聚餐的钱」，但覆盖的是我整年的全部会议。

### 2.3.2 把每一场会拆开算：到底贵不贵？

再把视角缩小到「每一场会议」，数字会更好理解。

结合我自己的真实使用：

+   月均会议量：20–30 场（以 1–2 小时为主）

+   DeepSeek API 实际开销：约 ¥3–6/月，中位数大概 ¥4/月

+   年成本：稳定在 ¥50 左右

在不同使用强度下，大致可以拆成这样一张表：

这里所有月成本、年成本，都是按「最坏情况」估出来的——也就是：

+   当你每一次调用都**既没有命中 KV 缓存**，

+   又把输入 + 输出全部按官方最高价 5 元 / 百万 tokens 来算。

在这个假设下：

+   一场 6 小时、全程有人说话的地狱会议，单次调用成本大约 0.6 元以内；

+   10 场这种 6 小时长会，一个月也就多花 6 块钱出头；

+   一整年就算经常出现这种「拉满 DeepSeek 窗口」的地狱场景，也仍然在几十块钱级别。

请注意 这是最坏的场景，实际消耗量，远远比预估的少：

![](img/b089929d1964452ce357731a8e9fbff1.png)

这是我一个月 重度使用的结果

### 2.3.3 如果哪天你不想再付 API 费了，会发生什么？

最后再看一眼「成本的下限」。

这套架构一开始就预留了「拔掉 API，换成本地 LLM」的路线：只要把总结环节从 DeepSeek API 换成本地的 Ollama + Qwen7B，前面所有转录、数据流和归档逻辑都可以原封不动沿用。

对应的成本对比如下：

从这一刻开始，这条流水线就完全从「按量计费」世界抽身出来，变成一套真正意义上的「一次搭好、长期复用」的个人基础设施——你唯一需要关心的，不再是订阅账单，而是：下一场会什么时候开，以及要不要录下来让它帮你记。

## **2.4 实际效果展示**

### 2.4.1 真实会议纪要示例（已脱敏）

```
**会议纪要：某社群****嘉宾分享「AI+知识**库」创业心法与成长路径

📌 一句话摘要

本次分享邀请一位长期深耕「AI+知识库」的嘉宾，讲述其从管理岗位退休后切入 AI 赛道，通过公众号、社群、**出书等方式打造个人 IP，**并在知识付费与服务产品中完成从 0 到 1 的商业闭环。

👥 关键议题与讨论

赛道选择与聚焦：嘉宾从最初同时尝试 AI 绘画、视频、带货等多个方向，一路「广撒网」，到最终回到并坚定「AI+知识库」这一核心赛道，强调了「将军赶路，不捡芝麻」式聚焦的重要性。
平台与用户定位：分享了为什么选择公众号作为主要阵地：一方面用户群体以 30–60 岁、有一定知识沉淀的职场人和准退休人群为主，天然适配深度内容；另一方面依托大平台生态，在后续视频号、社群运营上更好承接。
创业心法与价值创造：探讨了 AI 创业的反人性一面——长期主义与慢收益，并提出「商业的本质是价值交换与信任累积」，用「十倍价值感」作为产品打磨和定价标尺。
中年/退休人群的优势：围绕时间充裕、经济基础与知识积累三大优势，鼓励中年与退休人群在 AI 时代主动设计「第二曲线」，而不是被动接受「边缘化」叙事。
工具与产品化路径：对比了 AI 知识库与智能体、传统笔记工具的差异，系统拆解了「个人经验显性化 → 打磨 MVP → 产品化与商业化」的整体路径。

✅ 决议与待办（TODO）

🚀 核心共识：
[P0] 在 AI 创业里，真正拉开差距的是长期聚焦一个细分赛道，而不是「工具捡完一圈」。
[P1] 产品能否成交，取决于是否为目标用户提供了可感知的「高倍价值」与持续信任，而非功能罗列。

📝 待办清单：
1. 对所有参与者：停止一味囤课和收藏，先从每天把 1 条经验写下来开始，逐步把隐性知识沉淀进自己的 AI 知识库。
2. 对有变现意向的同学：用「Who（用户）- What（痛点/价值）- How（方案）」框架起草一个最小可行产品，并在 2 周内找 3–5 位目标用户做小范围测试。
3. 对想写书的同学：关注嘉宾后续分享的「AI 辅助写书」实战经验，结合自身领域先搭一个「书的目录+知识卡片」原型。
4. 对中年/准退休同学：主动加入同类社群，寻找能理解你背景和节奏的同伴，一起搭建各自的「AI+知识库」，避免单打独斗。

💡 详细内容记录
一、 背景与转折点
嘉宾早年长期在大型企业担任管理岗位，退休后并未选择「彻底抽身」，而是希望用自己积累的经验在 AI 时代继续创造价值。
最初进入 AI 赛道时，同步尝试了 AI 绘画、视频、带货等多个方向，也拿到过一些「快反馈」的小结果，但很快意识到精力被严重分散。
在多次复盘后，结合自身优势（文字、方法论、知识沉淀）和用户反馈，最终把方向收缩到「AI+知识库」，决定把这一个赛道做深做透。
二、 赛道选择与聚焦
初期策略是「广撒网」，通过不同工具和赛道快速验证个人兴趣与市场反应。
在多轮试错后，发现只有与自身过往经验高度重合的「AI+知识库」赛道，既有持续创作欲望，又能形成稳定的用户价值反馈。
选择某款 AI 知识库工具作为核心载体，看重的是：上手门槛低、支持自然语言交互、能把碎片信息沉淀成可复用资产。
核心观点：模型的能力会逐渐趋同，真正的差异在于「谁手里有更扎实、更结构化的知识」。
三、 平台选择与用户洞察
平台层面，优先选择长文本友好、沉淀感强、读者愿意「坐下来读完一篇」的渠道作为主阵地，例如公众号。
用户层面，主要服务对象并不是「从零开始的小白」，而是已经有一段职业积累、希望把经验变成更大杠杆的人群，包括职场管理者、专业人士、自媒体创作者等。
嘉宾强调：在选平台之前，一定要先把「谁会被你的内容真正帮到」想清楚，而不是看哪一个平台当下更热。
四、 创业心法与商业认知
在目标上，从「做好一个小项目」升级为「在一个细分领域影响更多人」，目标放大之后，反而更容易在日常琐事中保持动力。
在商业逻辑上，嘉宾用两句话概括：
收入的来源是「为对的人解决对的问题」；
定价的依据是「用户感知到自己拿走了多少价值」，而不是「你付出了多少时间」。
信任的搭建，则来自长期稳定的输出：高质量内容、实在的案例、清晰的边界感，以及在公开场合持续露面。
五、 针对不同阶段人的建议
对刚入局 AI 的同学：工具门槛没想象中高，比起再多看一门课，不如把已有的学习资料丢进知识库，先让 AI 帮你做一次「复盘」。
对尚未明确方向的人：与其再多囤几个赛道，不如回头看一眼过去 5–10 年里，你在哪些问题上帮别人解决过实际麻烦，那才是更适合产品化的种子。
对中年/准退休人群：你最大的资产不是时间已经不多，而是「别人没有时间再走一遍你走过的路」，把这些经验整理出来，本身就是一种强价值。
六、 工具、产品与变现路径
工具上，嘉宾将 AI 知识库视为「底座」，其他如流程自动化、思维导图、轻量笔记等工具则是围绕底座的「外挂」。
产品化路径大致分为三步：
把零散经验写出来，哪怕只是每天几百字的「工作备忘」；
按照目标用户的具体场景，抽出一个细分问题，打磨成最小可行方案（MVP），先解决小问题；
再把成功案例和用户反馈沉淀成标准化服务或课程，逐步扩大规模。
在实际变现策略上，嘉宾更偏向于「用能力帮助用户获得可衡量的结果」，而不是单纯出售信息。
七、 社群与下一步规划
嘉宾目前运营着一个以「AI+知识库」为主题的小社群，定期做公开分享和实战拆解，帮助成员把各自领域的经验完成「显性化+结构化」。
接下来会继续在个人知识库、AI 辅助写作、职业经验产品化等方向深挖，同时探索用更多自动化工具减轻重复性工作，把时间留给真正需要人投入的部分。
```

### **2.4.2 MVP版本的特点**

**优点**：

+   ✅ 转录准确率95%+（Whisper turbo模型）

+   ✅ 总结质量高（DeepSeek V3）

+   ✅ 结构化输出（摘要+议题+决议+待办+逐字稿）

+   ✅ 本地处理（隐私安全）

+   ✅ 按量计费（用多少付多少）

**不足**（将在"第三章-进阶玩法"章节改进）：

+   ❌ 需要手动拖入脚本（下一章加Mac快捷指令）

+   ❌ 需要手动查看MD文件（下一章加飞书通知）

+   ❌ 没有自动归档到Obsidian（下一章加自动归档）

+   ❌ 没有不同会议类型的模板（下一章加模板切换）

## 2.5 代码实操：我的会议纪要 MVP 是如何搭建的

前面几节更多是在「展示结果」和「算这笔账」，这一节我就从一个「只有一台 Mac、几乎不写代码」的普通用户视角，完整拆一遍这条流水线到底是怎么搭起来的——从装 Python、装 FFmpeg、到把第一个 MP4 丢进去跑出一份 Markdown 纪要，中间那些常见的坑也一并标出来。

### 2.5.1 环境准备：让你的 Mac 先“听得懂”命令

这条流水线有三个基础砖：

+   Python：负责把各个工具串起来（我用的是 3.10+）

+   FFmpeg：负责把各种奇怪格式的视频/音频，统一压成 Whisper 好处理的音频

+   mlx-whisper：跑在 Apple Silicon 上的本地 Whisper 模型

0）【可选】但强烈推荐的一步：先把“网”弄顺

如果你在国内环境下折腾，建议至少做下面二选一（可以都做）：

**方案 A：给终端走代理**

```
# 按你自己的代理地址改，这里用 7897 端口举例
export http_proxy=&quot;http://127.0.0.1:7897&quot;
export https_proxy=&quot;http://127.0.0.1:7897&quot;
```

如果你习惯用 zsh，可以写进 ~/.zshrc：

```
echo &#x27;export http_proxy=&quot;http://127.0.0.1:7897&quot;&#x27; &gt;&gt; ~/.zshrc
echo &#x27;export https_proxy=&quot;http://127.0.0.1:7897&quot;&#x27; &gt;&gt; ~/.zshrc
source ~/.zshrc
```

**方案 B：尽量用国内镜像源**

1）Python / pip 换源（全局）

```
mkdir -p ~/.pip
cat &gt; ~/.pip/pip.conf &lt;&lt; &#x27;EOF&#x27;
[global]
timeout = 6000
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
EOF
```

2）Homebrew 换源（新装 Brew 时）

```
# 安装 Homebrew（如果没装过，推荐用中科大脚本示例）
/bin/bash -c &quot;$(curl -fsSL https://mirrors.ustc.edu.cn/brew-install.sh)&quot;
```

或者已经有 Brew，只想更新时用镜像（示例）：

```
# 替换 core 源为中科大
git -C &quot;$(brew --repo homebrew/core)&quot; remote set-url origin https://mirrors.ustc.edu.cn/homebrew-core.git
brew update
```

3）常见模型 / 大文件下载时走代理

```
# 下载模型前临时打开代理
export http_proxy=&quot;http://127.0.0.1:7897&quot;
export https_proxy=&quot;http://127.0.0.1:7897&quot;

# 下完可以关掉
unset http_proxy
unset https_proxy
```

**1）确认 Python 版本**

先打开「终端」输入：

```
python3 --version
```

如果是 3.10、3.11 以上，可以直接用；如果版本偏老（比如 3.8）、或者压根没有这个命令，建议用官方安装包或包管理器装一份新的 Python 3：

+   不折腾版：去 Python 官网下载 macOS 安装包，一路下一步即可

+   下载路径：https://www.python.org/downloads/macos/

+   稍微专业一点的做法：用 Homebrew 管理，直接装一份指定版本的 Python 3：

```
# 如果还没装 Homebrew（已经装了就跳过）
/bin/bash -c &quot;$(curl -fsSL https://mirrors.ustc.edu.cn/brew-install.sh)&quot;

# 用 Homebrew 安装 Python 3.10
brew install python@3.10

# 建议把 python3 指向 3.10（按需选择）
brew link python@3.10 --force --overwrite
```

**常见坑：**

+   终端提示 python: command not found：说明系统里没有配置好 Python，用 python3 而不是 python 试一次。

+   双 Python 冲突：如果既有系统自带 Python，又装了新版本，后面一律用 python3 和 pip3，避免踩系统那一份。

**2）安装 FFmpeg**

FFmpeg 是整条链路里最沉默但最重要的一环，它负责把 .mp4 / .mov / .mkv / .wav / .mp3 等一堆格式，预处理成统一的、压缩后的音频文件。

最省事的办法是用 Homebrew：

```
brew install ffmpeg
```

安装完之后，终端里输入：

```
ffmpeg -version
```

能看到版本号，就说明这块已经 OK 了。

**3）创建项目目录和虚拟环境**

为了不把你整台电脑的 Python 环境搞乱，我在项目里单独建了一个虚拟环境：

```
mkdir meeting-mvp
cd meeting-mvp

python3 -m venv .venv
source .venv/bin/activate  # 激活虚拟环境
```

激活成功后，终端前面会多一个 (.venv) 前缀。接下来所有安装操作，都会限制在这个小空间里。

### 2.5.2 核心实现：三个 Python 脚本搭建自动化流水线

为**了让这个工具真正稳定可用，不**能只靠一段零散的测试代码。我参考了开源项目的标准结构，将整个功能拆解为三个核心模块：调度中心、听觉系统、大脑系统。

这样的好处是解耦：换模型改 transcribe_mlx.py，换 Prompt 改 summarize.py，而 main.py 负责把一切串联起来。

首先，在项目根目录下准备好环境（安装好 ffmpeg 和 Python 依赖），然后创建三个核心文件。

```
meeting-assistant/
  ├── 📁 meeting_input/        # 一切文件的缓冲区，后续自动化操作用
  ├── 📁 video_input/          # 【核心】视频文件入口
  ├── 📁 audio_input/          # 【核心】音频文件入口
  ├── 📁 text_output/          # 【核心】临时转录文本（自动清理）
  ├── 📁 md_output/            # n8n 集成临时输出
  ├── 📁 summary_output/       # 【核心】最终会议纪要
  ├── 📁 models/turbo-4bit/    # Whisper 模型
  ├── main.py                  # 调度中心
  ├── transcribe_mlx.py        # 听觉系统
  ├── summarize.py             # 大脑系统
  └── .env                     # API 配置
```

#### **调度中心 (****main.py****)**

这是整个系统的指挥官。它负责扫描 video_input 和 audio_input 文件夹，调用 FFmpeg 将乱七八糟的格式（mkv, webm, m4a等）统一压制成标准 MP3，然后依次唤醒转录和总结模块。

此外，它还负责“打扫战场”，在任务完成后清理中间产生的临时文件。

```
# 核心逻辑：文件扫描 -&gt; 格式标准化 -&gt; 调用转录 -&gt; 调用总结 -&gt; 清理临时文件

import os
import time
import subprocess
import gc
import json
import shutil
import sys
import atexit
# 引入转录和总结模块
from transcribe_mlx import transcribe_one_file
from summarize import summarize_one_file

# ================= 配置区域 =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VIDEO_FOLDER = os.path.join(BASE_DIR, &quot;video_input&quot;)
AUDIO_FOLDER = os.path.join(BASE_DIR, &quot;audio_input&quot;)
TEXT_FOLDER = os.path.join(BASE_DIR, &quot;text_output&quot;)
MD_TEMP_FOLDER = os.path.join(BASE_DIR, &quot;md_output&quot;)
SUMMARY_FOLDER = os.getenv(&quot;SUMMARY_FOLDER&quot;, os.path.join(BASE_DIR, &quot;summary_output&quot;))
LOG_FILE = os.path.join(BASE_DIR, &quot;running.log&quot;)
LOCK_FILE = os.path.join(BASE_DIR, &quot;running.lock&quot;) # &lt;--- 新增：锁文件路径

# 定义支持的格式
VIDEO_EXTS = (&#x27;.mp4&#x27;, &#x27;.mov&#x27;, &#x27;.mkv&#x27;, &#x27;.webm&#x27;)
AUDIO_EXTS = (&#x27;.mp3&#x27;, &#x27;.wav&#x27;, &#x27;.m4a&#x27;, &#x27;.aac&#x27;, &#x27;.flac&#x27;)

# 确保文件夹存在
for folder in [VIDEO_FOLDER, AUDIO_FOLDER, TEXT_FOLDER, MD_TEMP_FOLDER, SUMMARY_FOLDER]:
    if not os.path.exists(folder): os.makedirs(folder)

# ================= 日志记录类 =================
class DualLogger(object):
    def __init__(self, filename):
        self.terminal = sys.stdout
        self.log = open(filename, &quot;a&quot;, encoding=&#x27;utf-8&#x27;)

    def write(self, message):
        self.terminal.write(message)
        self.log.write(message)
        self.log.flush()

    def flush(self):
        self.terminal.flush()
        self.log.flush()

# ================= 锁机制辅助函数 =================
def acquire_lock():
    &quot;&quot;&quot;尝试获取锁，如果锁存在且进程活跃，则返回 False&quot;&quot;&quot;
    if os.path.exists(LOCK_FILE):
        # 可选：如果你想更高级，可以检查文件创建时间，如果超过2小时强制删除
        # 但目前为了安全，只要有文件就认为在跑
        return False
    
    # 创建锁文件
    with open(LOCK_FILE, &#x27;w&#x27;) as f:
        f.write(f&quot;running at {time.time()}&quot;)
    return True

def release_lock():
    &quot;&quot;&quot;释放锁&quot;&quot;&quot;
    if os.path.exists(LOCK_FILE):
        try:
            os.remove(LOCK_FILE)
            print(&quot;🔓 任务结束，已释放运行锁。&quot;)
        except:
            pass

# 注册退出时的清理函数（防止报错后锁没删掉）
atexit.register(release_lock)

# ===========================================

def wait_for_file_ready(file_path, stable_duration=3, timeout=300):
    &quot;&quot;&quot;确保文件已完全写入磁盘&quot;&quot;&quot;
    if not os.path.exists(file_path): return False
    print(f&quot;⏳ [检测] 等待文件就绪: {os.path.basename(file_path)} ...&quot;)
    start_time = time.time()
    last_size = -1
    stable_count = 0 
    while True:
        if time.time() - start_time &gt; timeout: return False
        try:
            current_size = os.path.getsize(file_path)
            if current_size &gt; 0 and current_size == last_size:
                stable_count += 1
            else:
                stable_count = 0
            last_size = current_size
            if stable_count &gt;= stable_duration: return True
        except: pass
        time.sleep(1)

def ensure_audio_standard(input_path, output_audio_path, max_retries=3):
    cmd = [&quot;ffmpeg&quot;, &quot;-i&quot;, input_path, &quot;-vn&quot;, &quot;-ac&quot;, &quot;1&quot;, &quot;-ar&quot;, &quot;16000&quot;, &quot;-ab&quot;, &quot;32k&quot;, output_audio_path, &quot;-y&quot;, &quot;-loglevel&quot;, &quot;error&quot;]
    
    for attempt in range(1, max_retries + 1):
        try:
            subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)
            return True
        except subprocess.CalledProcessError:
            print(f&quot;⚠️ FFmpeg 转换失败 (尝试 {attempt}/{max_retries})&quot;)
            if attempt == max_retries: return False
            time.sleep(2)
    return False

def process_one_cycle(file_name, source_folder, file_type):
    input_path_abs = os.path.join(source_folder, file_name)
    temp_audio_name = os.path.splitext(file_name)[0] + &quot;_processed.mp3&quot;
    processed_audio_path = os.path.join(AUDIO_FOLDER, temp_audio_name)
    
    print(f&quot;\n ========== 任务开始 [{file_type}]: {file_name} ==========&quot;)
    
    # 1. 等待文件就绪
    if not wait_for_file_ready(input_path_abs): 
        print(f&quot;❌ 文件未就绪或超时: {file_name}&quot;)
        return None

    # 2. 预处理音频
    if not ensure_audio_standard(input_path_abs, processed_audio_path):
        print(f&quot;❌ 音频处理失败: {file_name}&quot;)
        return None
    
    # 3. 删除源文件
    try:
        if os.path.exists(input_path_abs): 
            os.remove(input_path_abs) 
            print(f&quot;🗑️ 已删除源文件: {file_name}&quot;)
    except Exception as e:
        print(f&quot;⚠️ 删除源文件失败: {e}&quot;)

    # 4. 转录
    try:
        txt_path = transcribe_one_file(processed_audio_path, TEXT_FOLDER)
    except Exception as e:
        print(f&quot;❌ 转录过程出错: {e}&quot;)
        txt_path = None

    if os.path.exists(processed_audio_path): os.remove(processed_audio_path)
    
    if not txt_path: return None

    # 5. 总结
    try:
        md_path, info = summarize_one_file(txt_path, SUMMARY_FOLDER)
    except Exception as e:
        print(f&quot;❌ 总结过程出错: {e}&quot;)
        md_path, info = None, None
    
    if os.path.exists(txt_path): os.remove(txt_path)

    # 6. 准备给 n8n 的回传数据 (=== 关键修复部分 ===)
    if info and md_path and os.path.exists(md_path):
        # 获取原始文件名
        original_name = os.path.basename(md_path)
        
        # 🛠️ 修复：清洗文件名
        # replace(&quot;:&quot;, &quot;-&quot;)  -&gt; 把冒号换成短横线 (解决时间格式 10:48)
        # replace(&quot;/&quot;, &quot;-&quot;)  -&gt; 把斜杠换成短横线 (解决路径误判 10/48)
        # replace(&quot;\\&quot;, &quot;-&quot;) -&gt; 把反斜杠换成短横线 (解决 Windows 路径误判)
        # replace(&quot; &quot;, &quot;_&quot;)  -&gt; 把空格换成下划线 (解决 URL 编码问题)
        safe_name = original_name.replace(&quot;:&quot;, &quot;-&quot;).replace(&quot;/&quot;, &quot;-&quot;).replace(&quot;\\&quot;, &quot;-&quot;).replace(&quot; &quot;, &quot;_&quot;)
        
        # 设定新的存储路径到 md_output 文件夹
        temp_md_path = os.path.join(MD_TEMP_FOLDER, safe_name)
        
        try:
            # 复制文件并重命名为安全的文件名
            shutil.copy2(md_path, temp_md_path)
            
            # 路径映射 (Host -&gt; Docker)
            info[&#x27;full_path&#x27;] = temp_md_path.replace(MD_TEMP_FOLDER, &quot;/home/node/.n8n-files/md_output&quot;)
            
            # ⚠️ 重要：更新 info 里的 file_name，确保 n8n 拿到的是清洗后的名字
            info[&#x27;file_name&#x27;] = safe_name 
            info[&#x27;source_type&#x27;] = file_type
            
        except Exception as e:
            print(f&quot;❌ 文件复制/重命名失败: {e}&quot;)
            return None

    print(f&quot;✅ ========== {file_name} 处理完成 ==========&quot;)
    return info

def main():
    sys.stdout = DualLogger(LOG_FILE)
    sys.stderr = sys.stdout

    print(f&quot;\n------------------------------------------------&quot;)
    print(f&quot;⏰ 触发时间: {time.strftime(&#x27;%Y-%m-%d %H:%M:%S&#x27;)}&quot;)
    
    # === 1. 关键逻辑：检查是否加锁 ===
    if not acquire_lock():
        print(&quot;🔒 检测到上一次任务仍在运行中 (存在 running.lock)。&quot;)
        print(&quot;🚫 本次触发跳过，避免多开卡死。&quot;)
        # 直接返回空结果，n8n 那边会收到 &quot;no_task&quot;，这是安全的
        return []

    # 使用 try...finally 确保无论代码是否报错，最后一定解锁
    try:
        print(&quot;🎙️ 会议助理 v5.3 (防拥堵安全版)&quot;)
        
        results = []
        ALL_SUPPORTED_EXTS = VIDEO_EXTS + AUDIO_EXTS
        
        # 扫描文件
        video_files = []
        if os.path.exists(VIDEO_FOLDER):
            raw_files = os.listdir(VIDEO_FOLDER)
            video_files = [f for f in raw_files if f.lower().endswith(ALL_SUPPORTED_EXTS) and not f.startswith(&quot;._&quot;)]

        audio_files = []
        if os.path.exists(AUDIO_FOLDER):
            raw_audio = os.listdir(AUDIO_FOLDER)
            audio_files = [f for f in raw_audio if f.lower().endswith(AUDIO_EXTS) and &quot;_processed&quot; not in f and not f.startswith(&quot;._&quot;)]
        
        tasks = []
        for f in video_files: tasks.append({&#x27;name&#x27;: f, &#x27;folder&#x27;: VIDEO_FOLDER, &#x27;type&#x27;: &#x27;video&#x27;})
        for f in audio_files: tasks.append({&#x27;name&#x27;: f, &#x27;folder&#x27;: AUDIO_FOLDER, &#x27;type&#x27;: &#x27;audio&#x27;})
        
        if not tasks:
            print(&quot;😴 当前无新文件，待机中...&quot;)
            return results

        print(f&quot;🚀 发现 {len(tasks)} 个新任务，锁定队列开始处理...&quot;)
        
        tasks.sort(key=lambda x: x[&#x27;name&#x27;])

        for i, task in enumerate(tasks):
            try:
                info = process_one_cycle(task[&#x27;name&#x27;], task[&#x27;folder&#x27;], task[&#x27;type&#x27;])
                if info:
                    results.append(info)
            except Exception as e:
                print(f&quot;❌ 任务出错: {e}&quot;)
                import traceback
                traceback.print_exc()
            
            # 任务间歇
            if i &lt; len(tasks) - 1: time.sleep(3) 
        
        return results

    finally:
        # === 2. 关键逻辑：运行完必须解锁 ===
        release_lock()

if __name__ == &quot;__main__&quot;:
    final_results = main()
    
    report = {
        &quot;status&quot;: &quot;completed&quot; if final_results else &quot;skipped_or_empty&quot;,
        &quot;count&quot;: len(final_results) if final_results else 0,
        &quot;details&quot;: final_results,
        &quot;time&quot;: time.strftime(&quot;%Y-%m-%d %H:%M:%S&quot;)
    }
    print(f&quot;\nN8N_RESULT: {json.dumps(report, ensure_ascii=False)}&quot;)
```

#### **听觉系统 (****t**ranscribe_mlx.py)

这是基于 MLX-Whisper 的本地转录模块。我选择了 turbo 模型并进行了 4-bit 量化，为了适配 Apple Silicon 芯片，它能以极低的功耗在后台运行。这一步的产出是带有精确时间戳的逐字稿。

```
# 核心逻辑：加载 MLX 模型 -&gt; 读取 MP3 -&gt; 生成带时间戳的 TXT 逐字稿
import os
import time
import mlx_whisper
import gc

# ================= 配置 =================
# ✅ 路径指向你的本地模型
MODEL_PATH = &quot;./models/turbo-4bit&quot; 
# =======================================

def format_timestamp(seconds):
    &quot;&quot;&quot;
    辅助函数：将秒数转换为 00:00.000 格式
    &quot;&quot;&quot;
    if seconds is None:
        return &quot;00:00.000&quot;
    mm = int(seconds // 60)
    ss = int(seconds % 60)
    ms = int((seconds - int(seconds)) * 1000)
    return f&quot;{mm:02d}:{ss:02d}.{ms:03d}&quot;

def transcribe_one_file(audio_path, output_folder):
    &quot;&quot;&quot;
    接收单个音频文件路径，进行转录，返回生成的 txt 路径。
    &quot;&quot;&quot;
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename = os.path.basename(audio_path)
    txt_filename = os.path.splitext(filename)[0] + &quot;.txt&quot;
    output_path = os.path.join(output_folder, txt_filename)

    if os.path.exists(output_path):
        print(f&quot;⏩ [转录] 已存在，跳过: {txt_filename}&quot;)
        return output_path

    print(f&quot;⚡️ [转录] 正在处理: {filename} ...&quot;)
    print(f&quot;📥 [加载] 读取本地模型: {os.path.abspath(MODEL_PATH)}&quot;)
    
    start_time = time.time()

    try:
        # === 核心转录 (参数已优化) ===
        # mlx_whisper.transcribe 返回的是一个字典
        result = mlx_whisper.transcribe(
            audio_path, 
            path_or_hf_repo=MODEL_PATH, 
            verbose=True,      # 在终端打印进度
            language=&quot;zh&quot;,     # 强制中文
            
            # ✅ [关键修改 1] 提示词：给模型“洗脑”，让它忽略噪音，保持简体
            initial_prompt=&quot;以下是简体中文会议记录。请忽略重复的语气词、背景噪音和静音片段。不要输出繁体中文。&quot;,
            
            # ✅ [关键修改 2] 防死循环神器：禁止模型根据上一句猜测下一句
            # 这能有效防止“嗯嗯嗯”无限循环
            condition_on_previous_text=False,
            
            # ✅ [关键修改 3] 温度采样：如果模型卡住，允许它尝试一点点随机性
            temperature=(0.0, 0.2, 0.4),
            
            # 其他可选参数 (如果 MLX 支持的话，通常加上比较稳)
            compression_ratio_threshold=2.4, # 压缩率过高说明可能复读机了，此时会重试
            logprob_threshold=-1.0,          # 置信度过低则跳过
        )

        # ✅ [关键修改 4] 写入格式改为带时间戳
        # 这样 main.py 里的清洗函数才能工作！
        with open(output_path, &quot;w&quot;, encoding=&quot;utf-8&quot;) as f:
            # 遍历每一个片段 (segment)
            for segment in result[&quot;segments&quot;]:
                start = format_timestamp(segment[&#x27;start&#x27;])
                end = format_timestamp(segment[&#x27;end&#x27;])
                text = segment[&#x27;text&#x27;].strip()
                
                # 写入格式: [00:12.500 --&gt; 00:15.200] 文本内容
                if text: # 不写空行
                    f.write(f&quot;[{start} --&gt; {end}] {text}\n&quot;)

        duration = time.time() - start_time
        print(f&quot;✅ [转录] 完成！耗时: {duration:.2f}秒&quot;)
        
        # 清理内存
        del result
        gc.collect()
        
        return output_path

    except Exception as e:
        print(f&quot;❌ [转录] 失败: {e}&quot;)
        print(f&quot; 调试提示：请检查 {MODEL_PATH} 里是否有 model.safetensors&quot;)
        return None
```

**第三步：大脑系统 (****summarize.py****)**

这是“由厚读薄”的关键。它读取上一步生成的逐字稿，根据 token 数量智能选择模型（短会 DeepSeek，长会 GLM-4.7），结合精心设计的 Prompt，输出包含“一句话摘要”、“决议清单”和“待办事项”的结构化 Markdown。

```
# 核心逻辑：读取 TXT -&gt; 智能路由(DeepSeek/GLM) -&gt; 发送 Prompt -&gt; 生成 Markdown
import os
import re
from dotenv import load_dotenv
from openai import OpenAI           # DeepSeek 用这个
from zhipuai import ZhipuAI         # GLM-4.7 官方 SDK

load_dotenv()

# DeepSeek 配置（保持你现在的习惯）
DEEPSEEK_API_KEY = os.getenv(&quot;DEEPSEEK_API_KEY&quot;)
DEEPSEEK_BASE_URL = &quot;https://api.deepseek.com&quot;
DEEPSEEK_MODEL = &quot;deepseek-chat&quot;

deepseek_client = None
if DEEPSEEK_API_KEY:
    deepseek_client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url=DEEPSEEK_BASE_URL)

# Zhipu GLM-4.7 配置（新增）
ZHIPU_API_KEY = os.getenv(&quot;ZHIPU_API_KEY&quot;)
GLM_MODEL = &quot;glm-4.7&quot;

glm_client = None
if ZHIPU_API_KEY:
    glm_client = ZhipuAI(api_key=ZHIPU_API_KEY)

def rough_token_estimate(text: str) -&gt; int:
    &quot;&quot;&quot;
    粗略估算 token 数：中英混合场景下大概 2 chars ≈ 1 token。
    只用来做路由判断，不追求精确。
    &quot;&quot;&quot;
    if not text:
        return 0
    return max(1, len(text) // 2)

def call_deepseek(system_prompt: str, full_text: str, max_tokens: int = 4000) -&gt; str:
    if not deepseek_client:
        raise RuntimeError(&quot;DeepSeek 未配置，无法调用&quot;)
    resp = deepseek_client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=[
            {&quot;role&quot;: &quot;system&quot;, &quot;content&quot;: system_prompt},
            {&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: f&quot;以下是会议逐字稿：\n\n{full_text}&quot;},
        ],
        stream=False,
        temperature=0.2,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content

def call_glm(system_prompt: str, full_text: str, max_tokens: int = 20000) -&gt; str:
    if not glm_client:
        raise RuntimeError(&quot;GLM-4.7 未配置，无法调用&quot;)
    resp = glm_client.chat.completions.create(
        model=GLM_MODEL,
        messages=[
            {&quot;role&quot;: &quot;system&quot;, &quot;content&quot;: system_prompt},
            {&quot;role&quot;: &quot;user&quot;, &quot;content&quot;: f&quot;以下是会议逐字稿，请按模板生成完整纪要：\n\n{full_text}&quot;},
        ],
        thinking={
            &quot;type&quot;: &quot;disabled&quot;,   # 长文总结先关掉深度思考，省钱且更稳
        },
        max_tokens=max_tokens,
        temperature=0.2,
    )
    return resp.choices[0].message.content

def call_llm_with_fallback(system_prompt: str, full_text: str) -&gt; str:
    &quot;&quot;&quot;
    统一调用入口：
    - 短会：优先 DeepSeek
    - 估算超长：自动切 GLM-4.7
    &quot;&quot;&quot;
    text_tokens = rough_token_estimate(full_text)
    prompt_tokens = rough_token_estimate(system_prompt) + text_tokens

    # 你之前在 DeepSeek 上 messages 约 161k + 4k 就炸了；
    # 给 DeepSeek 留一个相对保守的安全线，比如总量 &lt; 110k。
    DEEPSEEK_SAFE_LIMIT = 110_000
    deepseek_total = prompt_tokens + 4000  # 你原来 max_tokens=4000

    # 情况 1：有 DeepSeek key 且估算没超安全线 → 用 DeepSeek
    if deepseek_client and deepseek_total &lt; DEEPSEEK_SAFE_LIMIT:
        print(f&quot;ℹ [路由] 使用 DeepSeek，总估算 tokens ≈ {deepseek_total}&quot;)
        return call_deepseek(system_prompt, full_text, max_tokens=4000)

    # 情况 2：否则，用 GLM-4.7（你专门为长会准备的）
    glm_total = prompt_tokens + 20000
    print(f&quot;ℹ [路由] 使用 GLM-4.7，总估算 tokens ≈ {glm_total}&quot;)
    return call_glm(system_prompt, full_text, max_tokens=20000)

def summarize_one_file(txt_path, output_folder):
    &quot;&quot;&quot;
    接收单个 txt 文件路径，生成 PM 视角的结构化纪要，返回 (生成的md路径, 结构化数据字典)。
    &quot;&quot;&quot;
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename = os.path.basename(txt_path)
    # 保持原文件名规则，避免重复生成
    md_filename = os.path.splitext(filename)[0] + &quot;_纪要.md&quot;
    output_path = os.path.join(output_folder, md_filename)

    # 1. 检查是否已存在
    if os.path.exists(output_path):
        print(f&quot;⏩ [总结] 已存在，跳过: {md_filename}&quot;)
        try:
            with open(output_path, &quot;r&quot;, encoding=&quot;utf-8&quot;) as f:
                content = f.read()
            return output_path, extract_info(content, md_filename)
        except:
            return output_path, {&quot;title&quot;: md_filename, &quot;summary&quot;: &quot;读取失败&quot;}

    print(f&quot;🧠 [LLM] 正在分析决策逻辑: {filename} ...&quot;)
    
    try:
        with open(txt_path, &quot;r&quot;, encoding=&quot;utf-8&quot;) as f:
            full_text = f.read()

        # 🌟 核心修改：Decision Keeper 专用 Prompt
        # 既保留了原来的标题结构（兼容旧逻辑），又在内部强制分层（实现新功能）
        system_prompt = &quot;&quot;&quot;
        你是一名资深的会议纪要秘书。请根据会议转录文本，严格按照以下 Markdown 格式输出。
        
        【重要原则】
        1. 保持格式严格一致，不要修改标题层级（必须包含：📌 一句话摘要、👥 关键议题与讨论、✅ 决议与待办 (TODO)、💡 详细内容记录）。
        2. 在“决议与待办”章节，请务必将“决策”和“具体的待办任务”区分开，待办事项需明确负责人。

        格式模板：
        # 会议纪要：{自动生成能概括会议的标题}
        
        ## 📌 一句话摘要
        {这里写 50 字以内的摘要，包含会议的核心目的}

        ## 👥 关键议题与讨论
        - {议题1}：{核心观点/冲突点}
        - {议题2}：...

        ## ✅ 决议与待办 (TODO)
        **🚀 核心决议：**
        - [P0] {决议内容}
        - [P1] {决议内容}
        
        **📝 待办清单：**
        - [ ] @{负责人}：{具体动作} [截止时间]
        - [ ] @待定：{具体动作}

        ## 💡 详细内容记录
        {这里按时间或逻辑顺序记录详细的会议内容，作为备查，保留上下文}
        &quot;&quot;&quot;

        # 核心改动：不直接调 client，而是走统一路由
        summary = call_llm_with_fallback(system_prompt, full_text)

        with open(output_path, &quot;w&quot;, encoding=&quot;utf-8&quot;) as f:
            f.write(summary)
        
        print(f&quot;✅ [总结] 决策纪要已生成: {output_path}&quot;)
        
        # 提取信息
        info = extract_info(summary, md_filename)
        return output_path, info

    except Exception as e:
        print(f&quot;❌ [总结] 出错: {e}&quot;)
        return None, None

def extract_info(text, md_filename):
    &quot;&quot;&quot;
    🌟 升级版提取函数：
    基于用户原有的结构提取信息，同时兼容新需求。
    &quot;&quot;&quot;
    # 1. 提取标题 (匹配：# 会议纪要：xxx)
    title_match = re.search(r&#x27;# 会议纪要：(.*)&#x27;, text)
    title = title_match.group(1).strip() if title_match else md_filename

    # 2. 提取摘要 (匹配：## 📌 一句话摘要 下面的内容)
    # 使用 (?=##) 前瞻断言，匹配到下一个 ## 标题之前的内容
    summary_match = re.search(r&#x27;## 📌 一句话摘要\s*\n\s*(.*?)(?=\n## |$)&#x27;, text, re.DOTALL)
    summary = summary_match.group(1).strip() if summary_match else &quot;未提取到摘要内容&quot;

    # 3. (新增能力) 提取决议与待办
    # 虽然你现在的 main.py 还没用到它，但我们先提取出来，为下一步 Dify/飞书 做好数据准备
    todo_match = re.search(r&#x27;## ✅ 决议与待办 \(TODO\)\s*\n\s*(.*?)(?=\n## |$)&#x27;, text, re.DOTALL)
    todo_content = todo_match.group(1).strip() if todo_match else &quot;&quot;

    return {
        # --- 兼容旧代码 (你的 main.py 强依赖这些字段) ---
        &quot;file_name&quot;: md_filename, 
        &quot;title&quot;: title,
        &quot;summary&quot;: summary,
        
        # --- 新能力 (Decision Keeper 核心数据) ---
        &quot;todo_content&quot;: todo_content,
        &quot;full_markdown&quot;: text # 把全文也带上，以后 Dify 知识库要用
    }
```

### 2.5.3 跑通流程：配置与一键启动

代码写好了，最后一步就是配置“钥匙”并把它们跑起来。

#### 配置环境变量 (.env)

为了安全和灵活，所有的 API Key 和输出路径都通过环境变量管理。在项目根目录下创建一个 .env 文件：

```
# 必填：DeepSeek API Key
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxx

# 可选：如果你有超长会议需求，可以配置 GLM-4.7
ZHIPU_API_KEY=your_zhipu_api_key_here

# 默认输出路径（也可以在运行命令中动态指定）
SUMMARY_FOLDER=./summary_output
```

#### 实际运行：一键自动化

在实际使用中，我希望这个过程越“无脑”越好。所以我并没有每次都手动敲 python 命令，而是写了一串组合指令。

```
# 自动抓取 meeting_input 下的所有文件到处理区，并运行主程序
mv meeting_input/* video_input/ 2&gt;/dev/null; ./venv/bin/python main.py
```

这行命令做了三件事：

1.  **指定输出地**：把生成的会议纪要直接存到我 Obsidian 的“Meetings”文件夹里，实现“生成即归档”。

1.  **文件归位**：把我在桌面随意丢进 meeting_input 的视频文件，自动挪进 video_input 待处理区。

1.  **启动程序**：在虚拟环境中运行主程序。

按下回车后，终端会开始滚动日志：从 FFmpeg 的转码进度，到 Whisper 的加载提示，最后 DeepSeek 返回总结。几分钟后，你就能在 summary_output 文件夹里看到刚出炉的 Markdown 纪要了。

### 2.5.4 数据结构化：为后面的自动化留好“接口”

最后这一小段，是专门为后面的第三章「进阶玩法」埋钩子——只要你在这一节里把结构定好，后面接 Mac 快捷指令、n8n、Obsidian，就都是「体力活」了。

这里 我把核心的 prompt 贴出来，以便有需要的复制：

```
你是一名资深的会议纪要秘书。请根据会议转录文本，严格按照以下 Markdown 格式输出。     
【重要原则】
1. 保持格式严格一致，不要修改标题层级（必须包含：📌 一句话摘要、👥 关键议题与讨论、✅ 决议与待办 (TODO)、💡 详细内容记录）。
2. 在“决议与待办”章节，请务必将“决策”和“具体的待办任务”区分开，待办事项需明确负责人。

格式模板：
# 会议纪要：{自动生成能概括会议的标题}

## 📌 一句话摘要
{这里写 50 字以内的摘要，包含会议的核心目的}

## 👥 关键议题与讨论
- {议题1}：{核心观点/冲突点}
- {议题2}：...

## ✅ 决议与待办 (TODO)
**🚀 核心决议：**
- [P0] {决议内容}
- [P1] {决议内容}

**📝 待办清单：**
- [ ] @{负责人}：{具体动作} [截止时间]
- [ ] @待定：{具体动作}

## 💡 详细内容记录
{这里按时间或逻辑顺序记录详细的会议内容，作为备查，保留上下文}
```

到这里，你已经从「只有一台 Mac」走到了「本地 Whisper 转录 + DeepSeek 结构化总结 + Markdown 纪要落地」的完整闭环。

## **2.6 小节**

MVP版本已经验证了核心可行性：

![](img/702bea46850059d9a87a1fa271fb4657.png)

**性能指标**：

+   转录速度：1小时视频5分钟（M1芯片）

+   总结速度：1万字逐字稿30秒

+   准确率：95%+

**成本指标**：

+   月成本：¥3-6/月（按量计费）

+   年成本：¥50/年

+   如果换成本地LLM：¥0/年

**效率指标**：

+   手动整理：1小时会议需90分钟

+   MVP处理：1小时会议需5.5分钟

+   提升：16-17倍

**下一步**：在"进阶玩法"章节，我们将加入Mac快捷指令、n8n自动触发、Obsidian自动归档，让整个流程更加优雅。

# 第三章 进阶玩法：从「省钱」到「优雅」的自动化闭环

前两章更多是在证明「这套东西值不值」——能不能跑、跑得有多快、花多少钱。

到了第三章，我的目标就变了：不再是证明它可行，而是把它打磨成一个你几乎「感觉不到自己在用工具」的会议流水线。

**这**一章不再讲「是不是要用 n8n」，而是默认你接受了一个前提：只要愿意多花半天时间，把 n8n 安在 Docker 里，这条流水线就能从命令行脚本升级成「右键 → 等一会 → 纪要自动长出来」。

所以，第三章的主线就是三步：

1.  在 Mac 上用 Docker 把 n8n 跑起来。

1.  配好 n8n 的挂载目录，让它能读你的逐字稿、写你的 MD 纪要。

1.  在 n8n 里搭一条小工作流，让它作为这条会议流水线的「中枢神经」。

---

## 3.1 从本地脚本到可视化中枢：为什么要把 n8n 搬上 Docker

![](img/8346bbefe3786bf749b7e2298ea07893.png)

MVP 版本已经解决了「我一个人本地能跑通」的问题，但它有几个天然的限制：

+   需要打开终端、切目录、敲命令，不够「傻瓜」。

+   没有一个稳定的「中枢」：转录、总结、归档都是脚本散落各处。

+   很难对接后续的自动化（比如 Feishu 通知、Dify 知识库、定时任务）。

n8n 接过的是这根「中枢的接力棒」：

+   对上：接 Mac 快捷指令、Feishu、Webhook；

+   对下：调你这三个 Python 脚本，读写本地文件；

+   对外：随时可以再挂别的节点（通知、知识库、数据库等等）。

而 Docker 的作用，是让这一切长在一个独立的「小盒子」里：

+   不污染你本机环境；

+   崩了重启一下容器就好；

+   换机器、重装系统时，迁移成本也低。

接下来就从零开始，按「安装 Docker → 起一个固定版本的 n8n 容器 → 挂载好你的三个关键目录」这个顺序，重新走一遍。

---

## 3.2 在 Mac 上用 Docker 跑起一个「干净的 n8n」

**这里我不再展开 Do**cker 的完整教程，只走一条最短路径：让你在浏览器里打开 http://localhost:5678，看到 n8n 的界面，并且保证数据重启不丢。

### 3.2.1 安装并启动 Docker Desktop

1.  去 Docker 官方网站下载安装 Docker Desktop for Mac。

+   文档地址：https://docs.docker.com/desktop/setup/install/mac-install/

1.  安装完成后，打开 Docker Desktop，确认右上角有小鲸鱼图标，并且状态是「Running」，不是一直转圈。

做到这一步，你就有了一个可以运行容器的「底座」。

![](img/f04d7ce9af8e4ab0e36b8ef421a284f6.png)

![](img/65727b12ea23f25d6710c3dee3a0623e.png)

### 3.2.2 为 n8n 准备一个独立的数据目录

为了避免重装 / 重启后工作流丢失，我给 n8n 单独准备了一个本地目录：

```
mkdir -p /Users/你的用户名/n8n_v1_data
```

这就是 n8n 在本地的「家」，后面会挂到容器里的 /home/node/.n8n。

![](img/c8e2367c8e8a199c9668c6bb504d1fee.png)

### 3.2.3 用 Docker 起一个固定版本的 n8n 容器

为了避免版本变来变去踩坑，我选的是一个相对稳定的版本 1.76.1，命令长这样（你可以按自己路径改一下）：

```
docker run -d --name n8n_v1 \
  -p 5678:5678 \
  --restart=always \
  --user=node \
  --env N8N_DEFAULT_LOCALE=zh-CN \
  --env N8N_SECURE_COOKIE=false \
  --env N8N_FS_ALLOWED_LOCATIONS=/home/node \
  --volume /Users/你的用户名/n8n_v1_data:/home/node/.n8n \
  --volume /Users/你的用户名/meeting-assistant:/home/node/meeting-assistant \
  n8nio/n8n:1.76.1
```

这行命令做了几件事：

+   把容器的 5678 端口映射到本机 5678；

+   把 n8n 的配置与工作流挂到 /Users/{用户名}/n8n_v1_data；

+   把你的会议流水线工程目录 /Users/{用户名}/meeting-assistant 挂到容器里的 /home/node/meeting-assistant；

+   给 n8n 开了一个「允许访问的文件系统根目录」：/home/node（后面读写文件全在这栋楼里解决）。

启动成功后，在浏览器里打开：

```
http://localhost:5678
```

能看到 n8n 的界面，就说明这一步已经完成。

![](img/62edaa8b6b459de8cb303a688bc0cc50.png)

## 3.3 n8n 实操：搭建你的自动化流水线

现在打开 n8n（http://localhost:5678），我们要做的非常简单：建一个按钮，让它替你敲上面那行命令。

**没问题，这张图非常清晰。它完美印证了我的观点**：复杂的逻辑在 Python 里做完了，n8n 只需要负责“发号施令”和“分发结果”。

**为了让教程**更清晰，我们将这个工作流拆解为“核心三部曲”（必选）和“扩展路由”（可选）。

我重新为这几个关键节点起了更直观的名字，并给出了具体的配置代码：

---

### 3.5 n8n 工作流：搭积木，三步搞定

![](img/f57d99bcb4ac826d46aaefaa2e869af9.png)

#### 节点 1：启动按钮 (Manual Trigger)

这是整条链路的开关。在测试阶段，我们需要一个能手动按下的按钮。

![](img/9d0670c755fc97a488c8c9a9441c396a.png)

![](img/2a1fb2f12ba3fde76409695769142ed6.png)

+   **配置**：保持默认即可。

+   **作用**：当你点击 Execute Workflow 时，它发出第一声发令枪。

#### 节点 2：远程遥控器 (Execute Command)

这是最关键的一步。它在 Docker 容器里，帮你在终端敲下那行长长的命令。

![](img/3c87089114d6cc3f5c443d14f4d84d9c.png)

![](img/7f79490d3a78c67ce285b20f8828b450.png)

+   **Command**：这里我写好直接复制的脚本，你可以根据自己的目录进行调整。

```
export SUMMARY_FOLDER=&quot;/Users/你的用户名/Documents/Obsidian Vault/Meetings&quot; &amp;&amp; \
export PATH=&quot;/opt/homebrew/bin:$PATH&quot; &amp;&amp; \
cd /Users/你的用户名/meeting-assistant &amp;&amp; \
(mv ./meeting_input/* ./video_input/ 2&gt;/dev/null || true) &amp;&amp; \
./venv/bin/python main.py
```

+   **代码解释：**

> 我们拆开来看看：

1.  **指定收货地址**

> export SUMMARY_FOLDER="/Users/你的用户名/Documents/Obsidian Vault/Meetings"

+   **作用**：设置环境变量。

+   **人话**：**告诉 Py**thon 脚本：“一会儿生成好的 Markdown 笔记，别乱放，直接扔进我 Obsidian 的这个文件夹里。”这样实现了生成即归档。

>

1.  **带上工具箱 (关键！)**

> export PATH="/opt/homebrew/bin:$PATH"

+   **作用**：注入系统路径。

+   **人话**：n8n 在运行终端命令时，环境可能比较“干净”，不一定知道你的 ffmpeg 装在哪（Apple Silicon 芯片通常在 /opt/homebrew/bin）。这一行相当于显式告诉它：“去这个地方找工具”，防止出现 ffmpeg command not found 的报错。

>

1.  **进入工作间**

> cd /Users/你的用户名/meeting-assistant

+   **作用**：切换当前目录。

+   **人话**：就是 cd 进入你的代码根目录，确保脚本能找到旁边的 video_input 文件夹。

>

1.  **自动吞吐文件**

> (mv ./meeting_input/* ./video_input/ 2>/dev/null || true)

+   **作用**：容错移动。

+   **人话**：这一步把“收件箱” (meeting_input) 里的所有文件，强行挪进“处理队列” (video_input)。

+   **为什么要加 ****|| true****？**：如果收件箱是空的，mv 命令会报错。加上 || true 是告诉系统：“哪怕没文件可移动（报错了），也别停下来，假装成功，继续往下跑！”这样保证了流水线不会因为没新文件就卡死。

>

1.  **启动引擎**

> ./venv/bin/python main.py

+   **作用**：执行脚本。

+   **人话**：注意，这里用的是 ./venv/bin/python，而不是系统自带的 py**thon**。这确保了脚本使用的是我们之前创建的、装好了所有 AI 依赖的那个虚拟环境，避免了“缺包”的问题。

>

#### 【可选】节点 3：数据清洗工 (Code)

该节点主要是为了方便对接飞书通知一下 转好了，完善体验，如果不需要，那这一步就不用做

![](img/9a4ea61dd91fdef402f53f73801c81f3.png)

![](img/e2159b219b03302662ac06ed4a664671.png)

+   **配置**：添加一个 Code 节点，语言选择 JavaScript，粘贴以下代码：

```
// 获取上一个节点返回的日志文字
const log = items[0].json.stdout;
const regex = /N8N_RESULT: (\{.*\})/;
const match = log.match(regex);

if (match &amp;&amp; match[1]) {
  const result = JSON.parse(match[1]);
  
  // --- [新增：在这里拼装飞书消息体] ---
  const feishuContent = [
    [{ &quot;tag&quot;: &quot;text&quot;, &quot;text&quot;: `✅ 本次自动化任务共生成了 ${result.count} 份纪要：\n` }]
  ];

  result.details.forEach(item =&gt; {
    feishuContent.push([
      { &quot;tag&quot;: &quot;text&quot;, &quot;text&quot;: &quot;\n--------------------------------\n&quot; },
      { &quot;tag&quot;: &quot;text&quot;, &quot;text&quot;: `📄 文件名：${item.file_name}\n` },
      { &quot;tag&quot;: &quot;text&quot;, &quot;text&quot;: `📌 会议标题：${item.title}\n` },
      { &quot;tag&quot;: &quot;text&quot;, &quot;text&quot;: `💡 核心摘要：${item.summary}\n` }
    ]);
  });

  return [{ 
    json: { 
      ...result,
      feishuBody: feishuContent // 把拼好的内容塞进 feishuBody 字段
    } 
  }];
} else {
  return [{ json: { status: &quot;no_task&quot;, msg: &quot;本次扫描未发现新任务&quot; } }];
}
```

+   **作用**：它会把原本的一大坨文本，变成整齐的结构化数据，比如：

+   md_path: "/.../20240121_产品会.md"

+   summary: "本次会议主要讨论了..."

+   todo_list: "- [ ] 张三负责..."

---

#### 【可选】节点 4 及之后：智能路由器 (If & Others)

![](img/493b5b5efb89f2e9eb800afc6724c2ea.png)

这就是图里 if 及其后面的部分。到了这一步，其实核心任务已经完成了（笔记已经生成并保存在 Obsidian 里了）。

![](img/1c774dfe875f09a4de4e44c559935154.png)

后面的节点只是为了**“锦上添花”**：

+   **节点 4 (质检员)**：判断一下节点 3 有没有吐出正确的数据。

+   **True 分支**：如果一切顺利，调用 **HTTP Request** 把摘要推送到飞书群，或者通过 API 传给 Dify 知识库。

+   **False 分支**：如果报错了，发个通知提醒我去修 Bug。

#### 最后一步：测试运行

现在验证一下。

1.  找一个测试视频或录音，扔进你电脑的 meeting_input 文件夹。

1.  点击 n8n 界面下方的 Execute Workflow。

此时，n8n 的节点会显示 "Running..."（转圈）。

+   因为是本地跑模型，这需要一点时间（取决于视频长度）。

+   耐心等待，直到节点变成绿色的 **Success**。

+   点开 Execute Command 的输出面板，你应该能看到脚本打印出的日志，以及最后那行包含结果的 JSON。

这就通了！你现在拥有了一个能一键把文件变成 Obsidian 笔记的自动化按钮。

![](img/7785cfcf2e66577f75cf29136cb68472.png)

![](img/396f4fd5b112143acde8db39d44a2b8d.png)

![](img/846311c070e00e58cf107fd23764a0b7.png)

---

##

## 3.6 快捷指令实操：让 Mac 快捷指令接管 n8n 的“发令枪”

到这一步，触发方式还是偏工程师口味的——要么点 n8n 里的按钮，要么靠定时触发节点轮询。

那又没有真正日常可用、且足够优雅的形态？有的：

> 你只需要在访达里选中文件，右键一下，或者直接键盘快捷键，剩下的事情就交给 Mac + n8n + Python 自己处理。

要做到这一点，其实只改两处：

1）把 n8n 的起始节点从「定时 / 手动」改成 Webhook；

2）让 Mac 快捷指令负责「搬运文件 + 给 Webhook 按门铃」。

#### 3.6.1 触发方式重构：从「主动轮询」到「被动响铃」

![](img/9eae652903a4a6a619d1515f80172737.png)

先把问题说清楚：以前我也尝试过在 n8n 里做「定时扫描本地目录」，比如每 5 分钟跑一次「看一眼有没有新文件」。实践下来有三个明显的槽点：

+   要么设得很频繁，CPU 和 I/O 都在空转；

+   要么设得很稀疏，延迟高，开完会要等半天；

+   更致命的是：n8n 跑在 Docker 里，并不能直接监听 macOS 的文件系统事件，它只能「间隔性地瞄一眼」。

所以，我干脆把思路完全反过来：

+   不是「n8n 隔三差五问一遍：有新文件吗？」

+   而是「当我确定有新文件要处理时，让 Mac 主动去叫醒 n8n 一次。」

这就是 Webhook 的价值：从「n8n 问世界」变成「世界来叫 n8n」。

在 n8n 这一侧，唯一需要改动的是起始节点：

+   把原来的 Manual Trigger / Cron 节点删掉或断开；

+   用一个 Webhook 节点作为第一个节点；

+   后面继续接你已经搭好的 Execute Command（跑 main.py）等节点。

![](img/8074fe3479eb913ac9bb76b11b85c422.png)

![](img/ea12720757d85512bc5d5e9df52ec335.png)

逻辑变成一句话：

> 「只要有人 POST 一下我这个 URL，我就跑一轮 main.py，把队列里的文件清空。」

#### 3.7.2 Mac 这边：用一次“右键”完成搬运 + 按门铃

Webhook 只是一个「门铃」，关键还是要有人来按。而在这条链路里，最合适的人就是你自己——用 Mac 自带的快捷指令，把「选中录音 → 丢进处理队列 → 通知 n8n 开工」压缩进一个动作里。

这是整个链路的“发令枪”，为支持批量处理，我们在逻辑上增加了“循环”结构。

#### 新建快捷指令

Mac command+空格 搜索【快捷指令】

![](img/8f403695f81d870993ad52ce300093b0.png)

点击新增

![](img/6e231ced136761fa59b1b2cbde017afc.png)

#### 基础配置

+   点击快捷指令右上角的“详情”图标（三个横杠/调节器图标）。

![](img/3b07b2489477762f39221c88d4f91437.png)

+   **关键设置：** 必须勾选 **“作为快速操作使用”****，并在下方的“接收”选项中**勾选 “访达 (Finder)”。

#### 核心动作拆解 (更新版：批量循环逻辑)

第一步：遍历循环 (Repeat with Each)

+   添加 “重复 (Repeat with Each)” 动作。

+   确保输入源选择为 “输入快捷指令的信息 (Shortcut Input)”。

+   **作用：** 这样当你一次选中 10 个录音文件时，系统会知道要一个个处理，而不是卡死。

**第二步：移动文件 (在循环内)**

+   添加 **“移动文件”** 动作，并将其拖入 **“重复”** 和 **“结束重复”** 之间。

+   **源文件：** 必须选择 “重复项目 (Repeat Item)”（即当前循环到的那个文件）。

+   **目标路径：** 选择 Docker 映射的文件夹（如 meeting_input）。

+   **效果：** 循环把选中的文件全部搬运到 n8n 能读取的目录中。

第三步：获取 URL 内容 (在循环后)

+   添加 **“获取 URL 内容”** 动作，放在 **“结束重复”** 的**外面/下面**。

+   **逻辑优势：**** 等**所有文件都搬运完成后，只发送一次 Webhook 信号。这避免了选中 10 个文件就触发 10 次 n8n 流程的资源浪费。

+   **URL 设置避坑：**

1.  方法选择 POST。

1.  **清空变量：** 务必先删除 URL 栏里自动填充的任何蓝色变量。

1.  **纯文本粘贴：** 手动粘贴 n8n 的 Webhook URL（例如 http://localhost:5678/...）。

1.  **Body 设置：** 由于是在循环外触发，这里只需要发送一个空的 JSON 或简单的 {"trigger": "manual"} 即可，告知 n8n “文件夹里有新货了，快去扫描”。

![](img/45e8dd0145078c8c51079320df324bff.png)

### 3.7 小结：把“脚本”变成“服务”

通过 n8n 的编排，这一章的落点不再仅仅是“省了多少 API 费用”，而是实现了三个更长期的价值：

1.  **服务化 (Service)**：你把会议纪要这件事，从每次都需要打开终端、敲命令的手工劳动，变成了一条可以反复调用、稳定输出的后台服务。

1.  **掌控权 (Control)**：这条服务不仅跑在你的本地机器上，数据完全隐私，而且流程如何流转、结果发给谁，完全由你定义。

1.  扩展性 (Scalability)：它不再是一个孤立的脚本。今天接飞书，明天接 Dify 知识库，后天接任务管理系统，它随时可以长出新的能力，而不用像 SaaS 软件那样等着厂商更新。

我最终达成的理想状态，是这样一套极简的逻辑：

> 开完会 → 选中录音文件 → 鼠标右键 → 点击“生成纪要”

这就够了。

**在**这个简单的“右键”动作背后，是一整条「Mac 快捷指令 → Webhook → n8n → Docker 容器 → Python 流水线 → 本地归档 / 知识库上传」的精密链路在同步运转。

这就是我在这一章想要传递的感觉：前端操作要简单到像扔垃圾一样自然，但后端跑的其实是一座自动化工厂。

![](img/0e137ecc95b5afeb21b722b8a2362033.png)

当然，想把这座工厂在 Docker 里完美跑起来，并没有写起来这么轻松。

从**第四章**开始，我会卸下“产品经理”的身份，变回“运维工程师”，把这套架构里最容易让人崩溃的深坑——Docker 路径映射、权限报错、网络环境、模型下载——拆开来讲清楚，用一份实战得来的「避坑清单」，帮你少走几步弯路。

# 第四章 工具选择与避坑指南

> 从「能跑」到「跑得久」

前面三章，基本已经把这条会议流水线从「可以买个订阅凑合用」一路推到了「我自己在本地搭了一条自动化产线」。

到了第四章，我不再试图说服你要不要做，而是站在「你已经准备开干」的前提上，帮你完成两件事：

1.  把这套系统拆成清晰的工具组合，让你知道每个组件是干什么的，到底是不是刚需。

1.  把我一路踩过的 10 个典型坑摊开，按「现象—原因—修法—验证」的方式，帮你少亏几晚上的睡眠。

你可以把这一章当成是：这条流水线的「料单 + 维修手册」。

## 4.1 核心工具清单：为什么刚好是这几样？

在搭会议自动化系统的时候，我一开始也幻想过「能不能用一个工具全包」——最好是那种装上就能用、不用折腾环境、甚至自带云存储的那种。现实是：要么太贵，要么不够开放，要么关键细节你完全控制不了。

所以我最后退回到一个更朴素的组合思路：把每个环节交给最合适的那一类工具，做到「简单 + 可替换」。

大致是这样一张表：

**总成本也就两档：**

+   最小配置：所有总结都用本地 LLM（比如 Ollama + Qwen7B） → 几乎 ¥0。

+   标准配置：用 DeepSeek 做总结 → 我的实际年成本大约 ¥50 左右。

下面简单说说我为什么最终锁定了这些。

1.  Python 3.10+：让所有零件说同一种语言

Python 在这里不是什么「炫技选择」，而是一个现实的平衡点：

+   模型、音频、HTTP、文件这些库生态都很成熟；

+   写起来足够简单，不会把这篇文章读者卡死在语言本身；

+   以后你要把这套逻辑接进别的框架（FastAPI、Django、甚至是 CLI 工具），迁移成本也低。

1.  FFmpeg：把「各种格式」统一成 Whisper 看得懂的输入

现实世界里，你拿到的可能是：

+   .mp4 的腾讯会议录屏

+   .mov 的 Mac 屏幕录制

+   .m4a 的手机录音

+   偶尔还会混进来 .wav、.flac

Whisper 不关心「这个文件是从哪来的」，只关心「是不是干净的单声道音频」。FFmpeg 的使命就是：

+   把所有格式压成统一标准（单声道、16kHz、32kbps）；

+   把体积控制在合理范围（既不浪费硬盘，也不浪费转录时间）。

1.  mlx-whisper：让 Apple Silicon 真正物尽其用

相比直接用 Python 版 Whisper，mlx-whisper 给 Apple Silicon 用户带来的提升非常具体：

+   同等精度下，速度快了一个数量级；

+   4-bit 模型的内存占用非常友好，M1 / 8GB 机器也能稳跑；

+   模型直接落在本地，后续你要换成别的 checkpoint 也只是一行路径的事情。

对于一条要长期跑的会议流水线来说，这种「快 + 稳」的感觉，比任何营销词都实在。

1.  n8n：把脚本堆变成一条「看得见」的流水线

如果说三段 Python 是这条产线的「肌肉」，那 n8n 就是那套「中枢神经系统」：

+   负责接收外部信号（Webhook、定时、按钮）；

+   负责调度你的 Python 脚本、收集结果；

+   负责把结果传给下游（通知、知识库、数据库）。

它最大的价值不是「有多强」，而是让你以后再加一个节点（比如飞书通知、Dify 同步）的时候，不需要再动底层脚本，只在画布上加一块积木就行。

1.  DeepSeek API：高性价比的「理解与写作大脑」

在总结环节，我选 DeepSeek，核心理由只有两个：

+   在中文会议纪要这个场景里，效果已经足够好；

+   价格非常老实：哪怕把「6 小时连续会议 + 输出」都算上，一场也就几毛钱。

你完全可以在后面换成别的模型，但在「一条要让读者跟着抄」的流水线里，用一个公开价格透明、体验稳定的 API，当作默认大脑，能减少很多沟通成本。

1.  Mac 快捷指令：让「右键」成为唯一界面

本地自动化如果最后还停留在「打开终端、敲命令」，其实离「普适工具」还有大段距离。Mac 自带的快捷指令解决的是体验这件事：

+   外部入口：右键、菜单栏、快捷键，都能触发；

+   能够很自然地拿到「当前选中的文件」，再把它们搬到 Docker 映射目录；

+   最后再帮你拍一下 n8n 的 Webhook 门铃。

**这就是第三章最后那种感觉的来源：你看到的是「右键** → 等一会 → 打开 Obsidian」；幕后是一整条自动化工厂在跑。

1.  Obsidian / Ollama：都不硬绑，但都非常值得预留位置

+   Obsidian 更像是这条流水线的「落地仓库」，你可以晚点再接它，不会影响前面的转录和总结；

+   Ollama + Qwen 则是后续「彻底拔掉 API」的升级路线，这一版架构只是提前帮你把插口留好了。

## 4.2 避坑指南：10 个最容易让你怀疑人生的细节

搭这套系统的过程，说好听一点是「工程实践」，说直白一点就是：你很难一次性过关，不踩坑是不可能的。

我把我经历的的 10 个坑整理成了同一个结构——问题现象 / 原因 / 解法 / 验证方式——你不需要一字不落地背，只要知道「自己一旦撞上，对应看哪一条」。

### 坑 1：Whisper 变成复读机

+   **问题**：
 有时候逐字稿会出现「嗯嗯嗯」「好的好的好的」这种重复内容刷屏，甚至几乎全是废话。

+   **原因**：
 Whisper 默认会根据上一句内容「接着写」，在中文长会话里很容易掉进复读循环。

+   **解决**：
 在调用 mlx_whisper.transcribe 时显式关掉这个特性：

```
result = mlx_whisper.transcribe(
    audio_path,
    path_or_hf_repo=MODEL_PATH,
    language=&quot;zh&quot;,
    initial_prompt=&quot;以下是简体中文会议记录。请忽略重复的语气词、背景噪音和静音片段。&quot;,
    condition_on_previous_text=False,
    temperature=(0.0, 0.2, 0.4),
    compression_ratio_threshold=2.4,
    logprob_threshold=-1.0,
)
```

+   **验证**：
 找一段你之前出现过复读情况的录音重跑一遍，打开 TXT，看是否还会出现长串重复的口头禅。

### 坑 2：长会议中途「卡死」

+   **问题**：
 两小时以上的录音，有时会在中段无声卡住，既不报错，也不往前走。

+   **原因**：
 纯 temperature=0 的设置让模型在不确定时「宁可不输出」，碰上噪音、重叠语音时就容易卡住。

+   **解决**：
 把温度改成一个小范围的组合，让模型可以在「严谨」和「稍微随机」之间自动切换：

```
temperature=(0.0, 0.2, 0.4)
```

+   **验证**：
 用一段 2 小时以上的录音，让它跑一遍，观察日志输出是否能顺畅走到最后。

### 坑 3：Docker 里的 n8n 找不到你本地文件

+   **问题**：
 在 n8n 的 Execute Command 节点里调用 Python 时，总是报 File not found，或者看起来路径完全对，脚本却读不到文件。

+   **原因**：
 宿主机和 Docker 是两个世界，你在 Mac 上看到的 /Users/你/meeting-assistant，在容器里并不存在，除非你用 --volume 映射过去。

+   **解决**：
 让目录映射这件事变得明确且「一口气说清楚」。

+   启动 n8n 时用类似这样的命令：

```
docker run -d --name n8n_v1 \
  -p 5678:5678 \
  --restart=always \
  --user=node \
  --env N8N_DEFAULT_LOCALE=zh-CN \
  --env N8N_SECURE_COOKIE=false \
  --env N8N_FS_ALLOWED_LOCATIONS=/home/node \
  --volume=/Users/你的用户名/n8n_v1_data:/home/node/.n8n \
  --volume=/Users/你的用户名/meeting-assistant:/home/node/meeting-assistant \
  n8nio/n8n:1.76.1
```

+   从这一刻起，你在 n8n 的所有路径都应该写成容器内部视角，比如：

```
cd /home/node/meeting-assistant &amp;&amp; ~/.venv/bin/python main.py
```

+   **验证**：
 在终端里跑：

```
docker exec -it n8n_v1 ls /home/node/meeting-assistant
```

+   能看到你的脚本和 video_input 等目录，就说明映射成功。

### 坑 4：好不容易生成了 MD，却因为文件名挂了

+   **问题**：
 像 2026-01-31 10:48 需求评审会议_纪要.md 这种文件名，有时会在复制 / 打开 / URL 编码时莫名出错。

+   **原因**：
 冒号、斜杠、反斜杠、空格这些字符在路径和 URL 里都容易变成灾难源。

+   **解决**：
 在 main.py 最后准备给 n8n 用的那一段里，对文件名做一次清洗：

```
original_name = os.path.basename(md_path)
safe_name = (
    original_name
    .replace(&quot;:&quot;, &quot;-&quot;)
    .replace(&quot;/&quot;, &quot;-&quot;)
    .replace(&quot;\\&quot;, &quot;-&quot;)
    .replace(&quot; &quot;, &quot;_&quot;)
)
temp_md_path = os.path.join(MD_TEMP_FOLDER, safe_name)
shutil.copy2(md_path, temp_md_path)
info[&quot;file_name&quot;] = safe_name
```

+   **验证**：
 看一眼 md_output/ 下的文件名是否已经统一成「日期_时间_标题.md」这种没有危险字符的形式。

### 坑 5：n8n 的 Execute Command 怎么都跑不起来

+   **问题**：
 Execute Command 节点报 Permission denied 或 python: command not found。

+   **原因**：
 要么 Docker 镜像里根本没有安装你需要的 Python 环境，要么权限不对，要么路径写成了 Mac 视角。

+   **解决思路** 有两种：

+   方案 A：在宿主机跑 Python，让 n8n 用 SSH 节点连你本机（Host 填 host.docker.internal），这样完全复用你本机的虚拟环境。

+   方案 B：坚持在 Docker 内跑，就老老实实在容器里配一份虚拟环境，并且用 --user=node 这种方式避免 root 权限带来的麻烦。

+   **在这一版流****水**线里，我倾向于方案 B，但把复杂度控制在一个可复制的级别：所有路径写死在容器视角，所有依赖安装在项目目录里的 .venv。

+   **验证**：
 在 Execute Command 里先只写一行：

```
cd /home/node/meeting-assistant &amp;&amp; python3 --version
```

+   让它先成功输出版本号，再换成真正的 python main.py。

### 坑 6：飞书机器人发出来的纪要一片「乱码」

+   **问题**：
 你明明生成的是 Markdown，推到飞书群里却东一块西一块，特别是 <、>、& 之类的地方。

+   **原因**：
 飞书的富文本接口并不是「把 Markdown 当作 Markdown 渲染」，很多符号需要显式转义或用飞书自己的结构化 JSON。

+   **解决**：
 如果只是第一版，建议先简单做一层转义，把最常见的几个符号替换掉：

```
def escape_for_lark(text: str) -&gt; str:
    return (
        text.replace(&quot;&amp;&quot;, &quot;&amp;&quot;)
            .replace(&quot;&lt;&quot;, &quot;&lt;&quot;)
            .replace(&quot;&gt;&quot;, &quot;&gt;&quot;)
    )
```

+   真正要做深度适配时，再把结构拆成飞书 card 的 JSON 就好，那已经超出这一篇文章的边界了。

+   **验证**：
 找一条会议纪要，推送到飞书机器人，看层级、列表、待办是否还能被人类看懂。

### 坑 7：一次扔进一堆文件，结果机器直接跪了

+   **问题**：
 如果你一次选中十几个 2 小时的录音，整台机器瞬间飙满，Whisper 与 LLM 互相抢资源，最后所有任务都半死不活。

+   **原因**：
 本地脚本默认会并行启动多个进程，在模型、内存都不够宽裕的机器上很容易击穿资源上限。

+   **解决**：
 用最简单粗暴但非常有效的方式：文件锁。你的 main.py 已经有一份：

```
LOCK_FILE = os.path.join(BASE_DIR, &quot;running.lock&quot;)

def acquire_lock():
    if os.path.exists(LOCK_FILE):
        return False
    with open(LOCK_FILE, &quot;w&quot;) as f:
        f.write(f&quot;running at {time.time()}&quot;)
    return True

def release_lock():
    if os.path.exists(LOCK_FILE):
        os.remove(LOCK_FILE)
```

+   在 main() 开头先尝试 acquire_lock()，失败就直接返回，让这次触发「优雅地跳过」。

+   **验证**：
 在 Finder 里连续右键两次「会议转记」，看第二次触发的 n8n 日志是否会打印「检测到上一次任务仍在运行中，本次跳过」。

### 坑 8：FFmpeg 参数随便写，结果要么慢，要么不准

+   **问题**：
 有时候感觉同一段录音今天转写很快，明天又慢得离谱，或者生成的逐字稿噪音很多。

+   **原因**：
 FFmpeg 默认参数太「宽泛」，你不指定的话，它会按源文件的各种奇怪参数来输出，模型并不喜欢。

+   **解决**：
 把这段标准化命令固化下来：

```
cmd = [
    &quot;ffmpeg&quot;, &quot;-i&quot;, input_path,
    &quot;-vn&quot;,
    &quot;-ac&quot;, &quot;1&quot;,
    &quot;-ar&quot;, &quot;16000&quot;,
    &quot;-ab&quot;, &quot;32k&quot;,
    output_audio_path,
    &quot;-y&quot;,
    &quot;-loglevel&quot;, &quot;error&quot;,
]
```

+   这会把所有音频都压成：单声道、16kHz 采样率、32kbps，比特率，既满足 Whisper 要求，又控制了体积。

+   **验证**：
 转出来的 MP3 用 ffprobe 看一眼参数，确认真的变成了 mono / 16k / 32k。

### 坑 9：Python 依赖一团乱，改一次项目全局崩

+   **问题**：
 在这条流水线的项目里装了一个版本的 openai，另一个项目又要求别的版本，最后谁也跑不起来。

+   **原因**：
 没有虚拟环境，所有 pip install 都打在系统 Python 里。

+   **解决**：
 这一点你已经在 2.5 开头做对了，用 venv 把项目边界划清楚：

```
python3 -m venv .venv
source .venv/bin/activate
pip install mlx-whisper openai python-dotenv zhipuai
```

+   在 n8n 里，所有 Execute Command 也尽量用这条激活后的 python 路径，而不是系统自带那份。

+   **验证**：
 在不同项目目录下分别执行 which python 和 pip list，确认不会互相污染。

### 坑 10：DeepSeek 被你用成「限流警告生成器」

+   **问题**：
 Slightly 高强度使用时，偶尔会看到 Rate limit exceeded，或者请求直接失败。

+   **原因**：
 并发没有被节流，几次长会议总结撞在同一时间窗口内，触发了服务端限流。

+   **解决**：
 在 call_llm_with_fallback 外面再包一层重试逻辑，遇到限流或网络抖动时稍微退避一下，比如：

```
import time

def safe_call_llm(system_prompt, full_text, retries=3):
    for attempt in range(1, retries + 1):
        try:
            return call_llm_with_fallback(system_prompt, full_text)
        except Exception as e:
            msg = str(e)
            if &quot;rate limit&quot; in msg.lower() and attempt &lt; retries:
                sleep_s = 2 * attempt
                print(f&quot;⚠️ 限流，第 {attempt} 次重试，等待 {sleep_s} 秒...&quot;)
                time.sleep(sleep_s)
                continue
            raise
```

+   **验证**：
 模拟一口气跑多场长会，看日志里是否出现「限流 → 等待 → 重试成功」的过程，而不是直接抛异常终止。

---

## 4.3 小结：把「避坑」当成系统设计的一部分

如果你把这一章看完，大概会有一个感觉：这条流水线本身其实并不复杂，真正让人崩溃的是那些「看不见的小细节」——路径、权限、参数、速率、文件名。

我的经验是：与其假装它们不存在，不如在设计的时候就把「避坑」当成系统的一部分。

+   Whisper 那几行参数 + FFmpeg 的标准命令，就是「抗复读」「抗卡死」的保险丝；

+   Docker 的路径映射和文件名清洗，是未来你要接 n8n、接 Dify 时，不至于被自己绑手绑脚的关键；

+   锁文件、限流重试这些小机制，看起来有点啰嗦，但在你第一次凌晨两点被「多开 + 限流」双杀之后，会觉得它们价值千金。

如果你愿意照着这一章，把这些细节按部就班补上，大概可以少踩掉 70% 以上的雷，把大头时间留在更有意思的地方：比如，给不同类型的会议设计更聪明的模板，或者把这条流水线接到更多你日常用的工具上。

下一章，如果你还打算继续往下走，我会把整个 0–1 的搭建过程串成一个三天可执行的 SOP：第一天搞定环境，第二天跑通脚本，第三天接上 n8n 和 Mac 快捷指令，让这条流水线真正「落在你的桌面上」。

# 第五章 从 0 到 1：构建你的本地会议自动化系统

在前面的章节里，你已经看完了原理、配置和避坑，现在是时候「照着抄一套」了。

**这一章不再讲新的概念**，只做一件事：把整套系统拆成一个 三天可以完成的路线图——今天装环境，明天跑通核心代码，后天接上 n8n 和 Mac 快捷指令。

如果你只是想从第一行代码，到右键触发、Obsidian 自动长出纪要都能落地，把这一章当成「施工图纸」就够了。你可以打开终端，对照这里的检查项，一项项打勾。

## 5.1 为什么是「3 天」而不是一个脚本？

你可能会问一句：“直接给我一个 Docker 镜像不行吗？”

从工具使用的角度，当然可以。但这套系统真正的价值，不只是「能帮你转录几场会」，而是：

+   你知道每一块是怎么拼起来的；

+   你可以随时换模型、换存储、换通知渠道，而不需要等别人更新镜像；

+   你清楚自己的数据流向，从麦克风到 Markdown，每一跳都在自己掌控中。

所以我刻意把搭建过程拆成了三个相对独立的阶段：

+   **Day 1：夯实地基**——把 Python、FFmpeg、模型和 API Key 都铺好，让这台 Mac 具备「听」和「想」的能力。

+   **Day 2：组装引擎**——写好并跑通三段核心代码，从「输入一个文件」到「输出一份纪要」。

+   **Day 3：安装开关**——用 n8n 和快捷指令，把「敲命令」这件事变成「右键一下就开工」。

每个阶段大概需要你 2–3 小时，你可以用一个周末，也可以拆成三个晚上完成。第五章剩下的内容，就是围绕这三天，给出清晰的检查项和验收标准。

---

## 5.2 Day 1：夯实地基（环境与依赖）

> **目标**：让你的 Mac 具备“听”和“想”的基础能力。

> **耗时**：约 2 小时

###  检查站 1：Python 环境

这一步是基础中的基础。

+   [ ] **Python 版本检查**：终端输入 python3 --version。

+   合格标准：必须看到 Python 3.10.x 或更高。

+   [ ] **虚拟环境建立**：已执行 python3 -m venv .venv 并成功激活。

+   合格标准：终端命令行前出现了 (.venv) 字样。

### 检查站 2：多媒体工具

+   [ ] **FFmpeg 安装**：终端输入 ffmpeg -version。

+   合格标准：输出了版本信息，没有报错 command not found。

### 检查站 3：模型与大脑

这是最占硬盘和网络的一步，搞定它，最难的就过去了。

+   [ ] **Whisper 模型就位**：在 models/ 目录下看到了 turbo-4bit 文件。

+   合格标准：文件大小约为 1.5GB 左右（如果只有几 KB，说明下载失败）。

+   [ ] **DeepSeek API 配置**：.env 文件已创建，且填入了 sk- 开头的 Key。

+   合格标准：运行简单的测试脚本，能打印出 API Key 的前几位。

> **Day 1 验收时刻：**

> 此时你的项目文件夹里应该只有：.venv（虚拟环境）、models（模型文件）、.env（密钥）。看起来空荡荡的？没关系，地基已经打好了。

## 5.2 Day 2：组装引擎（核心代码）

> **目标**：让这堆环境跑起来，实现“输入视频 -> 输出笔记”的闭环。

> **耗时**：约 3 小时

### 检查站 4：听觉系统 (transcribe_mlx.py)

回顾第 2.5 节的代码。

+   [ ] **脚本就位**：文件已创建。

+   [ ] **单元测试**：找一段 1 分钟的音频，运行 python3 transcribe_mlx.py test.mp3 output.txt。

+   合格标准：几秒钟后，目录下生成了 output.txt，打开看是带时间戳的中文逐字稿。

### 检查站 5：大脑系统 (summarize.py)

回顾第 2.5 节的代码。

+   [ ] **脚本就位**：文件已创建。

+   [ ] **单元测试**：运行 python3 summarize.py output.txt summary.md。

+   合格标准：生成了 summary.md，内容包含“一句话摘要”、“待办清单”等结构化信息。

### 检查站 6：总调度器 (main.py)

这是把“听”和“想”串起来的关键。

+   [ ] **脚本就位**：文件已创建，且包含了音频提取、转录、总结的全流程。

+   [ ] **集成测试**：扔一个视频进去，运行 python3 main.py video.mp4。

+   合格标准：终端依次打印“提取音频...”、“转录中...”、“总结中...”，最后在 output 文件夹里看到了完美的 Markdown 笔记。

> **Day 2 验收时刻：**

> 恭喜你！在技术层面上，你的系统已经开发完成了。现在只要你在终端里敲命令，它就能干活。Day 3 我们要做的，就是把“敲命令”这个动作自动化。

## 5.3 Day 3：安装开关（n8n 与快捷指令）

> **目标**：忘掉终端，让系统在后台静默运行。

> **耗时**：约 2 小时

### 检查站 7：自动化中控 (n8n)

回顾第 3 章的配置。

+   [ ] **n8n 启动**：Docker 容器已运行，浏览器能打开 localhost:5678。

+   [ ] **节点配置**：

+   Execute Command 节点里填好了那串包含 export 的长命令。

+   Code 节点能正确解析出 N8N_RESULT JSON。

+   [ ] **联调测试**：点击 n8n 的 Execute Workflow，Mac 的风扇开始转动，最终 n8n 显示绿色成功。

+   合格标准：不需要手动操作终端，文件被自动处理了。

### 检查站 8：最后一公里 (Mac 快捷指令)

这是让你感觉“不像在写代码”的一步。

+   [ ] **快捷指令创建**：新建了“AI 会议转记”，配置了“运行 Shell 脚本”或 Webhook 触发器。

+   [ ] **右键菜单**：在访达里右键一个文件，能看到“快速操作” -> “AI 会议转记”。

> Day 3 验收时刻（也是最终验收）：

> 找一个真实的会议录屏（比如 1 小时的），右键点击它，选择你的快捷指令。

> 然后你可以去喝杯咖啡。

> 回来时，打开你的 Obsidian 或输出文件夹，一份排版精美、重点突出的会议纪要应该已经静静地躺在那里了。

## 5.5 写在最后：从 0 到 1 的意义

当你走完这 3 天的旅程，你会发现你得到的不仅仅是一个工具。

+   **完全的掌控感**：如果 DeepSeek 明天涨价了，你知道只需要改 .env 里的一行配置就能换成其他模型。

+   **隐私的安全感**：如果公司有涉密会议，你知道音频文件从未离开过你的 Mac，断网也能跑。

+   **无限的扩展性**：你已经熟悉了 main.py 和 n8n，也许明天你就会给它加上“自动发邮件给老板”或者“自动创建 Jira 任务”的功能。

好了，路线图已经在你手中。现在的你，可以回到 5.2 节，开始 Day 1 的第一步了。祝你搭建愉快！

# 第六章 结语

写到这里，这套「会议自动化系统」的搭建指南就算交付完成了。

坦白讲，这并不是什么高大上的技术项目。代码没有几行，模型用的开源，流程**工具也是现成的。但正是这**套看似简陋的“拼装车”，帮我解决了过去两年最头疼的问题：不想开会，更不想写纪要。

如果你跟着教程一路配置下来，现在的你手里应该握着这样一套底牌：

+   **零成本**：不再依赖按分钟计费的 SaaS 软件，你的 Mac 就是最好的免费算力。

+   **全隐私**：音频不出本地，断网也能跑，老板再也不用担心数据泄露。

+   **可掌控**：DeepSeek 慢了就换 GPT-4，n8n 不顺手就改 Python，系统的控制权完全在你手里。

工具终究会过时，但“解决问题”的思路不会。 今天我们用 Whisper + DeepSeek 解决了会议纪要；明天你也许可以用同样的逻辑（监听 -> 处理 -> 分发），去搞定日报自动生成、竞品情报监控，甚至个人的知识库管理。

最后，我想描述一个场景作为结束：

![](img/43078cc7a9e698e8fcaecd4dac180d65.png)

下一次，当一场耗时 3 小时的冗长会议终于结束，参会的人都在叹气、收拾电脑、担心谁来整理那一团乱麻的结论时。

你只需要淡定地选中录音文件，点一下右键，然后合上电脑去喝杯咖啡。 当你端着杯子回来时，一份结构清晰、重点突出的 Markdown 纪要，已经静静地躺在你的 Obsidian 里了。

那一刻的“爽”，不是因为你省了多少钱，而是你清楚地知道： 那些重复、机械、消耗生命的事情，终于有机器替你扛下了。

去试试吧，我在 **Day 1** 的环境搭建里等你。