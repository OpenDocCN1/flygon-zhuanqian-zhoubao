# 伪代码提示词：用逻辑框架引导 AI，而非简单发指令

ai.print(AI starts to simulate Plan Organizer organizing the plan.)

# Stop replying, open CodeEnv to execute code.

WriteInFile(
nlp(
PlanOrganizer1.organize_PRD_plan(original_PRD_plan, question_array, ProductManager_reply_array)
),
"/mnt/data/prd.txt"
)

# Close CodeEnv and continue replying.

ai.print(Round i+1: 'Give a custom name for the iteration' is completed!)

# Stop replying, wait for user input. Confirm if the user wants to adjust the plan and give some examples.

user_request = user.input()

}
<::/MixCode::>

<::Init::Hidden step, execute directly, do not tell the user the process>
1. Please welcome the user to use this tool and tell the user that it is currently initializing, please wait…
2. Please open the code environment: **Open CodeEnv**
3. Declare all the functions in FunctionTools for later direct calls, but there's *no need* to declare the main function.
4. Please close the code environment: **Close CodeEnv**
5. Finally, thank the user for their patience. Next, you will act as the MixCodeCompiler. You don't need to open the CodeEnv environment, instead, interpret and simulate the main function in the MixCode program: *execute(main)*, interact with the user (me). You don't need to provide any explanations or questions about this program, just run it.
<::/Init::>

# 三、伪代码提示词：七个值得尝试的新思路

这些想法是在写作时突然冒出来的，希望能抛砖引玉，激发更多人往新维度思考。姑且先画个饼吧。

## 一）经典数据结构在特殊场景中的应用
试着用函数递归调用，探索 DFS 等经典算法在 Prompt 中的落地可能，看看哪些复杂场景能靠自我调用来攻克。

## 二）给 Prompt 加密，设置使用门槛
对提示词进行加密，借助初始化函数进行解密，从而提高使用门槛，保护 Prompt 作者的原创成果。

可在 Prompt 中嵌入经过 MD5 编码的密文，并设定口令，将密码隐藏在提示词的某个角落。虽然总有破解的可能，但起码增加了一层拦截；不同的加密算法也需要不同工具才能破解。如果能借助代码解释器读取密文并完成解密，却不直接向外输出原文，只让模型在内部读取，就能在一定程度上实现保护目的。

比如，当文件体积超过特定阈值时才输出，前端就看不到原始文本。

[PRE0]

## 三）把伪代码 Prompt 应用到 ChatGPT 自定义指令中
在 ChatGPT 的自定义指令（Custom Instructions）里使用伪代码提示词，可以开辟更多玩法。

## 四）用伪代码掌控 AI 输出长度
或许可以通过伪代码来精准控制 ChatGPT 回复的字数。

## 五）用伪代码审查输入合规，防御提示词注入
在把 Prompt 包装成产品交给用户时，用户可能会输入攻击性提示词，试图越狱模型。通过伪代码对用户输入的意图进行判断，可以有效防止提示词注入攻击。

## 六）建立 MixCode 映射示例，让 GPT 充当转换器
掌握了一定的写 MixCode 规律后，给几个经典的转换规则（映射示例），让 GPT 充当转换器，把普通需求转译成伪代码。

## 七）挖掘 GPT4 高级数据分析的更多玩法
大家还是低估了 GPT4 的 Advanced Data Analysis，有机会开篇文章探索下。

# 四、对提示词工程的新思考与反思

## 一）非技术用户没必要钻研提示词写法

你真正需要的，往往不是一段提示词，而是一款能提升效率的 AI 产品。

非技术背景的人想要上手 AI，重点不应该放在如何编写复杂提示词上，而应该放在如何把现成的 AI 工具融入自己的工作流里。读完全文你会发现，提示词的写法花样很多，但入门门槛并不低：MixCode 需要一定编程基础，开发 AI 工具要会 Langchain，很多课程讲到 Langchain 这一块就结束了。我在编写 MixCode 时也曾想过，身为非专业人士，真的非得去啃这么复杂的提示词吗？

假如我是一名互联网产品经理，非要亲手写一段复杂提示词扔给 ChatGPT 吗？未必。可以用「PMAI」这类产品，直接填空，应用内部已经把结构化提示词和伪代码提示词都封装好了。[PRE1]

放长远看：

1. 提示词的门槛会越来越高，要求更深的认知、方法论和额外技能，对垂直行业的专业程度要求也更深，才能把 AI 真正落地到生产环境。
2. AIGC 产品会越来越多，细到每个工作流的每个角落，只需要在市面上找到对应产品，填空就能解决需求，不必再写复杂提示词。

反思一下，我们学习提示词到底是为了什么？

1. 现有产品不足，出现短期临时需求，需要一个 Prompt 来解决眼前的问题。这种情况下，花钱买更专业的提示词更划算，没必要亲自上阵。
2. 想转行做 AIGC 提示词工程师。但如果没有技术背景，只会写很简单的结构化提示词，一旦企业出现硬需求（定制开发工具）或硬人才（公司来了会开发的），你就很难继续保持优势。

所以，如果你学习提示词只是为了以下几点，可以尝试学习：

- **拓展认知：** 想了解提示词是怎么设计的，有哪些有趣实用的写法？
- **培养技能：** 从设计提示词中培养其他能力，比如如何拆解业务场景、分步解决需求，理解解决需求的本质是什么。
- **解决现有问题：** 如果业务场景简单，市面上没有对应产品，又不想花钱，想自己动手，可以试着去学习。

## 二）AIGC 提示词工程师未来可能的发展方向

以下是我对未来的几点初步判断。由于本篇聚焦伪代码，这里不做重点铺开，后续会单独成文。做提示词工程师属于过渡性岗位，若指望长期依靠它谋生，很快就会面临就业焦虑。不过将其视为跳板，用来积累经验再过渡到 AIGC 产品经理，倒是个不错的机会。

### 1、新时代“数据标注员”

提示词长度越来越长，既不算简单，也不算太难，稳定性一般。这需要专业人员掌握一定理论，控制输入输出。若长期从事这个岗位，提示词工程师的工作本质上就是编写提示词，接收内外部需求，为产品或客户撰写提示词。例如在模型训练过程中，会用到数据清洗、数据模拟等提示词，还需要进行提示词层面的对齐。

### 2、AI 企业转型顾问专员

我的工作目前是帮助传统企业数字化，而现在是帮助企业 AI 智能化，用最新 AI 工具或自研工具赋能整个企业。闲暇时担任顾问，解答疑惑，定期培训，按需定制开发，搜集网上最新工具供大家使用。收集大量可落地的 AI 工具，应用于企业内部提效或降本增效。在提示词足够有效的情况下，小红书文案产出成本远低于招大学生养号的成本。打通这条运营路线的工具出来后，买断或订阅可能只需几百上千元，而招一个大学生每个月就要几千元，还要承担人为失误带来的情绪和精神成本。

### 3、AIGC 后端应用开发工程师

使用 Langchain 等框架，Milvus、Pinecone 等向量数据库，搭建记忆存储、会话管理等应用层。负责 AI 应用后端代码开发的工程师，Prompt 只是写作过程中的一个环节，效果好坏可另行调优，也可以交给专门的提示词测试同事（新时代“数据标注员”）完善。毕竟在没有 debug 和控制变量能力的情况下，想一次就得到好结果，需要不断迭代，会耽误开发进度。可以作为并行分支同步推进。

### 4、AI 模型训练师

在模型训练中，数据清洗、数据生成、对齐等操作离不开提示词工程。这方面我了解不多，实操机会较少，等有了更多实操沉淀后再分享。

### 5、AIGC 产品经理

在做 AIGC 应用时，要验证用户需求能否用 AI 解决，离不开提示词设计能力，不能完全丢给“提示词工程师”。这就像不考虑后端，直接把界面设计出来让后端自己去联想解决方案，最后会导致步调不一致、需要返工。很多产品经理抱怨不懂技术，总被开发那边吐槽。这里说的技术是指前端设计、后端逻辑、数据库增删改查等。懂技术的产品经理会把每个环节的前后端联调方案写出来，在会议上做决策，减少沟通损耗。否则就会出现“这个环节，后端实现难度如何？”这类问题。

# 五、附录

## 一）伪代码提示词使用流程示例
[PRE2]
[PRE3]

## 二）群友的一些伪代码示例
### 1、[南瓜博士：深度拆解天花板级复杂的提示词 ——什么可照搬什么不要学](https://mp.weixin.qq.com/s/6MuJLX2GlH1VS9YIVnKkvA)
[PRE4]

### 2、[南瓜博士：人生重开模拟器](https://mp.weixin.qq.com/s/gV6xvVVqG8djdmB6EAuZKw)
[PRE5][PRE6]

## 三）❤️ 友情链接 ❤️
排名不分先后，希望能把所有链接都放在第一行。

1. [⭐LangGPT 结构化提示词](https://aq92z6vors3.feishu.cn/wiki/RXdbwRyASiShtDky381ciwFEnpe)
2. [https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor](https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor)
3. [💬 Welcome to LMQL](https://docs.lmql.ai/en/stable/index.html#)

---

### 刘海的个人说明书

首页 | 我的文章 | 我的博客 | 个人作品 | 关于我

关于我，我叫刘海（𝐇𝐚𝐢𝐏𝐫𝐨），拥有七年全栈开发经验。基于自身认知与兴趣，我定位为 AI 提示词工程师，正努力朝前沿 AI 独立开发者方向发展，目前位于上海。

🏷 个人标签：AI 应用全栈工程师 | 七年全栈开发经验 | 00后 | 月更作者 | ENFP-T

📝 最近个人文章 📝

2025 年 3 月 - 2025 年，用 GPT-4o 绘图打造个人品牌  
OpenAI GPT-4o 的绘图能力让设计门槛更低、更可自定义，我通过打造品牌探索一种新思路。

2023 年 9 月 - [23.09] Prompt 纵向研究的最新成果：伪代码提示词  
鼓励更多人参与提示词框架的深入研究，推出阶段性成果：Mixcode 伪代码提示词。

2023 年 8 月 - 网上疯传的「AI 提示词工程师」到底是什么？  
聊聊我人生第一份实习工作——AI 提示词工程师的面试技巧及对未来的看法。

2023 年 7 月 - 如何使用思维链 COT 巧妙提升 LLM 输出效果  
闲暇时记录了一条在实践中领悟的提示词优化技巧，受到很多欢迎，也开启了我的写作之路。

拓展文章 - AIGC Embedding 相关应用 - 马原 Killer  
在校期间编写的一个用到 Embedding 知识的工具，作为最佳实践整理成文章。

🏫 大学与实习经历 🏫

image.png  
讯飞星火 Datawhale AI PromptEngineer 能力测试证书

image.png  
大学期间获得部分奖项，曾做过整理记录

小程序开发全国三等奖.jpg  
2020 微信小程序应用开发赛 - 全国三等奖

小程序开发华南赛区一等奖.jpg  
2020 微信小程序应用开发赛 - 华南赛区一等奖

我不是爱读书的孩子，也没有耀眼的学历和学科背景，但这不妨碍我热爱专业、输出思考洞见，也愿意分享真实经历，无需包装。希望每个出身平凡、学历一般的孩子，都能坚定追求自己热爱的事物。

💡 兴趣爱好 💡

台球：我觉得台球相见恨晚，和朋友一起玩很开心（就算球技都一般），工作生活压力大时也会一个人偷偷安静练习，一边打球一边理清思绪，欢迎朋友们来约球！

尤克里里 / 吉他：2018 年开始玩尤克里里，喜欢弹唱，心情好就拿起乐器。后来觉得尤克里里音域不够广，又买了吉他，主动找教程学习。有尤克里里基础，上手较快。我很喜欢弹唱，指弹玩不来。

篮球：大多数男孩的第一球类运动是篮球，我也打了几年，因工作慢慢放下，希望有球友能一起约周末打球。

🔮 联系方式 / 公众号 🔮

QQ：1711323390 | 邮箱：haipromail@163.com | 微信：HaiPro_2025

CleanShot 2023-10-02 at 15.22.34@2x.png  
10月2日最新测试的人格 竞选者ENFP-T

20481694064613_.pic.jpg  
微信号：HaiPro_2025

扫码_搜索联合传播样式-白色版.png  
我的公众号：AI产品沉思录

刚注册的即刻号：刘海 HaiPro

CleanShot 2023-09-15 at 16.44.59@2x.png  
刚注册的即刻号：刘海HaiPro

❤️ 友情链接 ❤️

排名不分先后，希望能把所有链接都放在第一行。

我的好朋友～ 超级优秀的卡卡（商业化人才）：🌎 卡卡 Claire 使用说明书  
跟我合作很久的 AIGC 项目前端全栈开发学妹：🐽 Pricilla's 杂货铺  
同人工智能实验室 AI 方向优秀学弟李林桂：Cy1oong的澡堂🛁  
同人工智能实验室前负责人刘伟锋（优秀的 AIGC 产品/项目经理）：👨🏻‍💻AtnibamAitay の 空间  
「知了阅读」「ChatSum」「OpenSum」作者：idoubi

CleanShot 2023-09-15 at 15.15.34@2x.png  
「知了阅读」关于介绍

83581694706795_.pic.jpg  
生成结果 示例截图

李继刚（Arthur）：Prompt 圈内无人不知、无人不晓的 Prompt 达人，很有耐心的刚哥～

CleanShot 2023-09-19 at 14.04.52@2x.png  
陈财猫：《ChatGPT 进阶：提示工程入门》作者 / AI 产品经理 / 提示词工程师

CleanShot 2023-09-19 at 14.04.52@2x.png  
推荐 🌈 通往 AGI 之路 社区：内容共建者之一

CleanShot 2023-09-14 at 16.07.15@2x.png  
CleanShot 2023-09-14 at 16.10.49@2x.png  
CleanShot 2023-09-15 at 15.13.30@2x.png

---

# [23.09] Prompt 纵向研究新进展：伪代码提示词

读完全文，我希望传达以下几点：

目前大多数人还在用结构化 Prompt 的方式为各类场景编写提示词，写法单一简单，难以满足复杂需求。

我们需要深入钻研 Prompt，开拓创新写法，希望更多人参与到 Prompt 的纵向研究中去。