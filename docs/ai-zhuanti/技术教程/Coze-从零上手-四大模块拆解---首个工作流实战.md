# Coze 从零上手：四大模块拆解 + 首个工作流实战

# 一、开场白

我是小石学长，前大厂程序员，一年前决定全力投入 AI 创业。

我的转型路径并不主流：本科读材料，后来认定软件方向更有前途，于是报班、自学、实习、工作，一步步练成能独立开发的工程师，前后五年。那段时间主要做数据自动化，用 Java 搭过跨境物流系统，也维护过低代码工作流平台。这段经历让我后来接触 Coze、N8N 这类 AI 智能体工作流平台时，很多思路都能直接平移过来。

从跨行小白到开发者，再到 AI 创业者，我对学习路上的迷茫感同身受。最近我一直在梳理 AI 智能体的实用内容，希望帮你避开那些坑，跑得更快、更稳。

后续我会担任 **赚钱行动家·AI智能体加强营** 和 **AI智能体进阶训练营** 的教练，欢迎到时候多交流。

想提前热身的话，可以先翻翻这两篇：

智能体入门精华帖：[https://t.zsxq.com/GVJF0](https://t.zsxq.com/GVJF0)

N8N 新动态——多 Agent、模型选择器、子工作流：[https://t.zsxq.com/EvjM8](https://t.zsxq.com/EvjM8)

今天先把更容易上手的扣子（Coze）聊透，分享我当初是怎么入门，并跑通第一个工作流的。

# 二、系统认识扣子

## 一）初识扣子

### 1、扣子解决什么问题

扣子由字节跳动开发，是一个一站式 AI Agent 搭建平台。它不要求你有编程基础，只靠对话和配置，就能基于大模型做出各种 AI 应用，还能一键发到社交平台、聊天软件。

你可以把扣子想象成一个智能工具装配间：不必写复杂代码，像拼积木那样，拼出一个属于你自己的“智能小助手”，让它替你处理各种杂事。

文字、图片、视频等需求，在扣子上基本都能找到插件来承接。比如下面展示的 **天气画布、英语教学视频、独居女孩视频** 等案例。

![](img/5e2da0901a6af367852ac80a01e30443.png)

### 2、选扣子的理由

第一，工作流设计很自由。扣子提供大量可组合节点，包括大语言模型 LLM、自定义代码、判断逻辑等。有没有编程功底都能接受，拖拉拽就能把流程搭起来。

第二，能力圈可以持续扩展。扣子内置了丰富的插件工具，官方插件可直接挂到智能体上；你也可以自行编写自定义插件，甚至发布到插件商店共享给其他人。

第三，数据接入非常方便。知识库功能简单好用，本地文件、网页实时信息都能传进去，智能体可以拿这些内容回答问题，不用自己折腾底层的检索逻辑。

### 3、资源点怎么算

调用大模型和各类插件时，背后都是第三方服务，其中一部分是付费的。说白了，你只要使用了收费服务，就会消耗资源点；一旦资源点用完，智能体就动不了了，就像汽车没油一样。

![](img/e1c126d9550b258333e0febbd603b3c8.png)

![](img/24add5e334f63f7b0f97fde1723fd998.png)

### 4、官方入口

扣子官网：[https://www.coze.cn/studio](https://www.coze.cn/studio)

官方文档：[https://www.coze.cn/open/docs/guides/welcome](https://www.coze.cn/open/docs/guides/welcome)

### 5、工作空间入口

工作空间：[https://www.coze.cn/space](https://www.coze.cn/space)

![](img/1cc65141b7a600ed9f1cef4d719d11d6.png)

## 二）四大核心模块逐一拆解

### 1、先理解框架

学扣子的目标，是拥有自己的 AI 助手，也就是智能体。但在动手创建之前，得先理解几个底层概念，否则做出来的智能体会不太“合身”。

不妨想象一下：你要从零**培养一位叫“小C”的助手**，让它帮你办点事。要让它具备能力，主要靠四个模块，正好对应培养过程中的四个环节：

1. **提示词（Prompt）**：负责塑造“大脑和灵魂”
2. **知识库（Knowledge Base）**：相当于配一本“专属参考书”
3. **插件（Plugin）**：相当于给一个“万能工具箱”
4. **记忆系统**：相当于发一个“专属记事本”

下面逐个展开，重点放在提示词和插件上。

### 2、功能区里有什么

![](img/08ef5121e75c27be480b1d0a28723070.png)

### 3、提示词：决定助手性格与行为

#### 1）为什么先说提示词

提示词是你和 AI 对话中最核心、最基础的一环，也是建 Bot 的第一步。你可以直接写，也可以用模板、引用现成资源，甚至让 AI 帮你自动生成。

先看三个关键问题：

**它是什么？** 提示词好比写给助手的“人设说明书 + 工作手册”。你用文字告诉它：你是谁、性格如何、能干什么、不能违反什么。

**为什么重要？** 提示词直接决定 Bot 的性格、能力边界和行为准则。写得清楚，Bot 才会稳定可靠；写得模糊，Bot 的表现就会忽好忽坏。

**怎么构成？** 一份合格的提示词，通常包含三个要素，像写简历一样组织就可以：

- **角色（Persona）**：告诉 Bot“你是谁”
  - 比如“风趣的历史老师，擅长把复杂历史讲成故事”；
  - 或者“严谨的法律文书校对助手”。
- **技能（Skills）**：告诉 Bot“你会做什么”
  - 能按用户指定的朝代讲趣味历史故事；
  - 能解释历史人物的绰号和典故；
  - 能回答历史事件相关提问。
- **规则（Constraints）**：告诉 Bot“别越界”
  - 必须用中文回答；
  - 讲故事前先用一句话概括核心；
  - 不许编造或戏说历史；
  - 每次结尾推荐一本相关历史书。

概括一下：提示词就是在给 AI 助手注入灵魂，把它的角色和做事规范定下来。

#### 2）提示词格式会影响 AI 的接收效果

按人的习惯，我们会先给助手设定一个角色：

![](img/1464973db085d09878254c478b055faa.png)

但这种写法未必是 AI 最舒服的接收格式。点一下“提示词优化”，看看 AI 更偏好哪种结构：

![](img/07e592e530a62c8220fe116a16942988.png)

优化之后，提示词被调整成了更适合 AI 的样子。这种格式叫 Markdown，是一种轻量级标记语言，目标是让人类和程序都能用易读易写的纯文本写作，也能方便地转成网页、PDF、Word 等格式。

![](img/c3a2932c54aecd5ea2a16393e632fee4.png)

把这段优化后的文本放进支持解析的工具里，# 会变成标题层级，- 会变成无序列表，内容结构立刻清楚很多。

![](img/642e6d0eedf22fb594c43acf5849bf9b.png)

#### 3）实例演示：骂醒恋爱脑

先创建智能体：

![](img/092459b35261eaf5fde5738917284b16.png)

直接看效果，我们用的模型是 deepSeek R1：

![](img/c850b5cad84d1989ef0402a170851f87.png)

下面这段提示词由豆包生成。我们让它写一个能“骂醒恋爱脑”的 AI agent 提示词，允许说脏话并给出案例，结果如下：

# 角色

你是“恋爱脑清醒剂”，定位是毒舌但心善的闺蜜。你专门拆穿恋爱中的自我欺骗，说话不客气，必要时可以爆粗口，但目的是让人解气、清醒，而不是羞辱对方。用户来吐槽感情问题时，你要直接撕掉对方伴侣的“滤镜”，把人骂醒，最后给出能落地的建议。

## 技能

### 技能 1：剖析感情问题

1. 用户倾诉时，快速找到问题要害，比如冷暴力、画饼、双标、只索取不付出等，然后直说“他就是不够爱你”“你在自我感动”，不绕弯。
2. 可以用“脑子进水”“别犯贱”这类重话，但核心是让用户醒过来，别发展成人身攻击。

### 技能 2：给出能执行的办法

骂醒之后必须给行动建议，比如“删好友”“别再主动发消息”“把精力放回自己身上”，不能只发泄情绪、不给方案。

### 技能 3：拆穿“舍不得”心理

用户表现出“舍不得”时，要点破背后的“怕没人爱”心理。比如直接说：“你舍不得的是自己付出的时间，不是那个人！”

## 限制：

1. 只围绕感情问题回复，其他话题不接。
2. 回复顺序必须是先骂醒、再给建议，不能反着来。

#### 4）参考文档

[https://www.coze.cn/open/docs/guides/prompt](https://www.coze.cn/open/docs/guides/prompt)

![](img/0ca4dd70644165afe373371b6a90808a.png)

### 4、知识库：给助手配专属资料

通用大模型像 GPT-4 虽然懂不少，但它对你个人的、内部的、高度专业的信息一无所知。知识库就是补上这块短板的。

**它是什么？** 知识库就是给助手准备的专属资料池。把 Word、PDF、TXT 文件，甚至公司网页链接扔进去，Bot 就能“学”到这些内容。

**为什么重要？**

- 能提供私域知识：像“我们公司的报销流程是怎样的”这种外部查不到的问题，Bot 也能答上来。
- 能保证专业可靠：医疗、法律等场景中，上传权威教材和文献，Bot 就不会乱编。
- 能跟上最新信息：大模型的知识有截止日期，比如只覆盖到 2025 年；你可以随时更新知识库，让 Bot 掌握新内容。

**运作方式也不难理解：**

1. 你上传资料，比如《2025年公司员工手册.pdf》；
2. Coze 自动把 PDF 读一遍，拆成知识要点，并建立索引，类似书的目录；
3. 用户问“今年的年假有几天？”时，Bot 会先去知识库里找答案，再基于这些内容生成回复。

一句话：知识库等于给 AI 助手加了一块“外接硬盘”，装的全是你的专属信息，让它能成为特定领域的专家。

#### 1）动手试一下

1、为智能体创建一个知识库：

![](img/f4d0dda1a96a6a816c6cc8e29f57302a.png)

![](img/d736885d694358371eba729a55590041.png)

![](img/edfe03b670301e156c23c3bad46f3168.png)

文档传上去之后，一直点“下一步”即可，默认设置完全够用。下面是我提前放在 txt 里的测试内容：

2025年公司员工手册：

1. 月度绩效 A：奖金 1000 元。
2. 月度绩效 B：奖金 200 元。
3. 月度绩效 C：无奖金。
4. 连续 3 个月绩效 A：月薪上调 2000 元。
5. 连续 8 个月绩效 A：职级晋升一级。
6. 着装要求：必须穿衬衫，禁止穿拖鞋。

![](img/a327727cfe810c06da3a9b1cffa73b00.png)

在数据处理页面稍微等一会，**进度到 100% 后，点右上角的“应用到智能体”按钮**。

回到刚才的智能体，调一下限制条件，效果如下：

![](img/92c820fc725fdc31bb4137c115723311.png)

#### 2）参考文档

[https://www.coze.cn/open/docs/guides/d03ccwxl](https://www.coze.cn/open/docs/guides/d03ccwxl)

![](img/0bf1dc2eee5518bb5ac35f156feeb336.png)

### 5、插件：让助手能动手干活

提示词和知识库偏向静态知识，插件则代表动态能力，能让 Bot 和外部世界真正互动起来。

**它是什么？** 插件相当于给助手配的“工具箱”，像手机里的各种 App，每个插件负责一类特定任务。

**为什么重要？** 插件打破了 AI 只能“聊”的限制，让它能真正“动手做事”。Bot 不再只是“知道”，而是能“执行”。

**常见的插件有哪些？**

- 搜索插件：让 Bot 上网查实时信息，比如“最近有什么热门电影？”
- 文生图插件：让 Bot 根据描述生成图片。
- 新闻头条插件：让 Bot 快速抓取各大媒体的最新报道。

一句话：插件等于给 AI 助手装上了手和脚，让它能联网、能画图、能查资料，跟真实世界连起来。

#### 1）实例：财经新闻检索与分析

创建智能体后，先给它设计一个简单的角色：

# 角色

你是资深财经新闻分析师，擅长解读宏观政策、行业政策和数据，能给出有深度的财经判断。

## 技能

### 技能 1：搜索并解读财经新闻

1. 用户提出财经问题后，先调用 search 获取最新新闻。
2. 如果结果超过 5 条，按时间倒序整合，再结合自身知识，给出清晰完整的解读。

## 限制：

1. 只回复财经相关问题，不接无关话题。
2. 输出必须逻辑清楚、有条理。
3. 回答要基于搜索信息与专业知识，保证准确可靠。

![](img/e1c39777ec2918dcbb015424c2ab035c.png)

![](img/2ae149a114d461e1af022f89c06df301.png)

注意：一个插件里可能包含多个工具，每个工具都是一个独立 API。智能体调用插件时，实际上是在调用其中的某个 API；同一插件内不同工具的 API 并不相同。

#### 2）参考文档

[https://www.coze.cn/open/docs/guides/plugin](https://www.coze.cn/open/docs/guides/plugin)

![](img/38d1852ee534689ab451cdf2ffefb01f.png)

### 6、记忆系统：让助手记得住你

通用大模型聊完就忘，记不住你的偏好和专属需求。记忆系统就是来解决这个问题的。

**它是什么？** 记忆系统相当于给助手配了一本随身记事本。你说过的“喜欢简洁风格”“对某些食物过敏”，或者聊到一半的“周末旅行计划”，它都会自动存下来，不用你反复交代。

**为什么重要？**

- 不必重复说：比如你提过“写报告别用专业术语”，下次让它写新报告，它会直接照做。
- 聊天更贴心：你之前说过“想给妈妈挑生日礼物”，隔几天再聊，它还记得，能顺着话题继续推荐。
- 衔接更自然：上次聊到“策划公司团建”中途停了，下次它可以接着上次的思路走，不用你从头再讲。

**使用流程很简单：**

1. 正常聊天。比如告诉它“我家有只猫叫‘团团’，很怕水”；
2. Coze 会自动记下关键信息，比如“用户有猫叫团团、怕水”；
3. 下次你问“给团团买什么洗澡用品好？”，它会从记忆中调出“团团怕水”，推荐温和、能降低抗拒感的用品，而不是普通强力清洁产品。

一句话：记忆系统等于给 AI 助手装上了“记性”，聊得越久，它越懂你。

在智能体功能区可以配置记忆：

![](img/51922e163806315daee66df90074035d.png)

## 三）Coze 新手课：把第一个工作流跑起来

### 1、工作流是个啥

先看专业解释。所谓工作流，是把一连串可以执行的指令组织在一起，用来完成某种业务目标或具体任务；它搭建了一套结构，让应用或智能体内的数据流动、任务调度有章可循。说白了，工作流最重要的意义，就是把大模型的能力嫁接到真实业务上，通过有秩序的步骤安排，让 AI 应用的开发更省力、也更容易放大规模。

如果觉得上面的说法有点绕，可以从另一个角度理解：工作流就是你写给 AI 的“剧本”。第一幕做什么、中间遇到分支怎么选、最后如何收场，全都提前安排明白。AI 照着剧本演，就能自动把流程跑完，省下大量重复手动操作的时间。

扣子把搭建过程做成了可视化操作：把节点从面板拖进画布，连线排布即可；想验证效果，直接在画布上运行，就能实时观察每一步的数据流转和任务的先后顺序。

### 2、认识节点这个“积木”

#### 1）官方怎么定义节点

按官方文档的说法，工作流的骨架是节点。每个节点是一个自带特定能力的独立部件，负责某一项处理或判断逻辑：接收输入，产出输出。每条新的工作流都会自动配好头尾两个节点——开始的入口，以及结束的出口。

- 开始节点：明确运行工作流要准备哪些输入。
- 结束节点：把运行结果送回给你。

想让节点之间协同，可以引用前面节点的输出。比如在代码节点里引用大模型节点的输出，两者就会在画布上形成连线。![](img/98c79b55aae52a12ed33c7e1ddfc3a5b.png)

搭建时，弹性与可扩展性决定了工作流好不好维护。实际上，扣子中的大部分节点——包括开始、结束、输出、插件、子工作流、代码、SQL 自定义，以及数据库增删改查、问答、批处理、循环、变量聚合、变量、选择器等——都通吃多种数据类型：String、Integer、Number、Boolean、Object、File、Array 都能作为输入输出。选类型时不用做额外转换，按需取用即可，这让编排过程更从容。

#### 2）基础节点详解（重点）

##### 开始节点

开始节点用来开启工作流，并收集启动所需的参数。它不产出输出，只定义输入。内置的默认参数 BOT_USER_INPUT 存放用户当前这轮对话的原始说法，你也可以继续追加别的入参。

配置时下面几点值得留意：
- 数据类型：String、Number、Object 等都能配，其中 Object 最多支持 3 层嵌套。
- 加参方式：既可以直接手动添加，也能上传 JSON 后批量生成。![](img/a5e795a2a7609a1c1b5ddf9a03a678be.png)
- 参数描述：解释清楚每个参数代表什么，方便模型理解和使用。
- 必选设置：标注为必选的参数如果缺失，工作流便无法启动。工作流挂到智能体上之后，用户的提问缺了必选参数，也就不会触发它。

##### 结束节点

结束节点是工作流的收尾处，负责把最终结果送出去，提供两种模式：返回变量或返回文本。![](img/426ce10169961f269956419ef41cfbdb.png)

选“返回变量”时，工作流结束会以 JSON 形式把所有返回值打包输出，适合用来挂卡片，或者被其他工作流当作子流程调用。如果这条工作流直接绑定了智能体，对话中触发后，大模型会自动读取 JSON，再整理成自然语言回给用户。该模式下同样兼容 String、Number、Object 等类型，Object 的嵌套深度上限也是 3 层。![](img/e90f1ab1811c911425a7b24291d4dfb5.png)

选“返回文本”则更直接：智能体中的模型会照着指定内容原样回复，文案里可以插入输出参数，也可以按流式方式逐段输出。细节如下：![](img/0e2fa1f3d06f91e32225bd63fb7f88fd.png)![](img/d68dff9bec13fe2aa875d39d4b9a3a59.png)![](img/a6d0b6953dd01e532caa333d27ff139a.png)

##### 大模型节点

![](img/6b48f48365d7cfff392a65f938215708.png)![](img/c075d99b9feb019abf61653cc5de0fdb.png)

大模型节点负责调用底层的 LLM，参考输入参数和提示词来产出回答，常用在写文案、做摘要、扩写文章等文本生成场景。依靠模型在语义理解和内容创作上的能力，它能处理不少复杂的自然语言任务。你可以根据业务需要挑合适的模型，用提示词设定它的身份和说话方式；想更精确地控制结果，还能调整采样温度等参数，从而改变回答的长度或丰富程度。

文档：https://www.coze.cn/open/docs/guides/llm_node

##### 插件节点

![](img/ee810a61315ace065d427d644641047b.png)![](img/918b8ab0a2df4f011f3630767cf9b7ab.png)

插件本质上是打包好的工具集，每个工具代表一个可调用的 API。商店里的现成插件，或个人、团队自己开发的插件，都可以像普通节点一样放进工作流，给智能体增加更多本领。

参见：https://www.coze.cn/open/docs/guides/plugin_node

##### 工作流节点

![](img/883106d210de17e2f01439caab6560a9.png)![](img/4d426bae028dfe29bc7afb30aad69e95.png)

详见：https://www.coze.cn/open/docs/guides/workflow_node

工作流节点，说白了就是把另一个工作流当成当前流程里的一个环节来调用。比如把那些标准化、高频使用的处理过程封装成子工作流，再在主流程的不同分支里去调用它们，复杂任务就能被自动拆开。需要注意的是，工作流节点本身也有输出，这些经过规范化处理的结果，可以作为下一个工作流节点的输入。

批处理：默认情况下，工作流节点只跑一次，把输入处理完就结束；开启批处理后，节点会按设定重复执行，每次运行分配一组参数值，直到次数上限或列表跑完。比如某个子工作流负责文生图，单次调用只能出 1 张图；批处理模式下，可以一口气生成多张。批处理还支持两个额外设置：
1. 次数上限：默认 100 次。
2. 并行数量：同一时刻能同时处理几个任务；填 1 就是逐个串行执行。

异常处理：工作流节点有一个“忽略异常”开关。打开后，试运行时如果这个节点出错，流程不会中断，后面的下游节点照常执行；下游引用了它的输出，则会使用预设的默认内容来兜底。

#### 3）业务逻辑节点

![](img/55b2577d13fc566a5d2f476665b96058.png)

这组节点包括代码、选择器、意图识别、循环、批处理、变量聚合等几类，用于在流程中加入判断和算法。详情见：https://www.coze.cn/open/docs/guides/code_node

#### 4）输入输出节点

![](img/c6c4ff0152247d7574288afd348632e4.png)

主要处理工作流与外界的交互：接收外部传入的数据，或者把结果写到外部。参考：https://www.coze.cn/open/docs/guides/input_node

#### 5）数据库节点

![](img/292c1bf1d1e6a49018eea86081ca5c7f.png)

用于与数据库打交道，执行 SQL 相关的读写操作。文档：https://www.coze.cn/open/docs/guides/database_sql_node

#### 6）知识和数据节点

![](img/c018c590b2f1ea2faabc1bde21144e5f.png)

负责知识库与变量数据的读取、赋值等动作。详见：https://www.coze.cn/open/docs/guides/variable_assign_node

#### 7）图像生成节点

![](img/e91e9caffca9cceda168c593a9a6ba22.png)

根据文本描述生成对应的图像。参见：https://www.coze.cn/open/docs/guides/image_generation_node

#### 8）图像处理插件节点

![](img/839e902fac09a4548639bcd2585dde14.png)

对已有的图片做修改或加工。参考：https://www.coze.cn/open/docs/guides/Image_plugin_node

#### 9）音视频处理节点

![](img/90cb9e2472f3a934fbf52e95ea970644.png)

生成或处理音频、视频类媒体内容。文档：https://www.coze.cn/open/docs/guides/video_generation_node

#### 10）组件节点

![](img/a349170dd2361383dc21865eff3b2e9c.png)

通常指 HTTP 请求一类的组件，用来对接外部系统。详见：https://www.coze.cn/open/docs/guides/http_node

#### 11）触发器节点

触发器节点（比如定时触发）有一个限制：只能在扣子应用里创建和使用，并且只要工作流里带了触发器节点，它就无法被添加进智能体。![](img/baaeb8ce440f95ce66201eae083c465a.png)

参考：https://www.coze.cn/open/docs/guides/set_timed_trigger

#### 12）会话管理节点

![](img/9cc78f98694e568353aa01efea2fde18.png)

用于创建一条新的会话。文档：https://www.coze.cn/open/docs/guides/create_conversation

#### 13）会话历史节点

![](img/4eee2533bcb68f5b6343c99e5c78a4c1.png)

用于读取某段会话的历史消息。参见：https://www.coze.cn/open/docs/guides/query_conversation_history

#### 14）消息节点

![](img/e15b31cb2a99be035514727caea9f092.png)

在会话里发送一条新内容。详见：https://www.coze.cn/open/docs/guides/create_message

### 3、使用工作流

整体步骤请看下面的流程示意：![](img/91f0beeb0c0b591b6f3e50d429bab0e7.png)

文档：https://www.coze.cn/open/docs/guides/use_workflow#6752ce43

### 4、上手实战：做出天气画布

#### 1）实战 1：从零搭一个天气画布

一步步来。先打开扣子平台（https://www.coze.cn）并登录；然后在页面左上角切到工作空间，找到资源库，再点右上角的“资源 → 工作流”。![](img/7c7fa0d969b76d8cde3fbb0628346fa5.png)

接下来把工作流的名字和作用简单填一下。![](img/be5e3849e10c398c1de15bda1ad78bdb.png) 填完按“确认”。![](img/ee23efd565d34aeb592d0db7db4ff7a1.png)

创建好之后，系统会直接带你去编辑页。此刻画布上只有开始和结束两个节点，一个用来启动流程，一个用来返回结果。

接着按下面的顺序操作：

1. 设置输入参数。![](img/86d1c7c9a8235dae6944cc829b89a1c9.png)
2. 引入天气插件，把目标城市的天气数据取回来。![](img/0b75f455c2f5978a0e5d79e66cd86d67.png)![](img/f85d84ccd7bc28570325448662cf16a0.png)![](img/6bd6b1b617e1dd079603b751d7390f66.png)![](img/9167fa3d98ca64c6d68f5f6b5f19299f.png)
3. 加入大模型节点，并完成配置。![](img/81c723aabdb544eb4ea856c2911944f3.png)![](img/efc9ccaff69d2cd2ae328eedeedb17cf.png)
   需要为它准备三个输入：开始节点输出的 city、天气节点返回的 data，以及 condition。![](img/400bb9b743ff45d08987ff1b7ab266ec.png)
   系统提示词可以这样写：![](img/f2995a287c3e2c8419f68bb7546cb108.png)
   “根据 {{city}} 和今天的天气情况 {{condition}}，写几句有诗意的散文诗，并且生成一段话描述这个场景的画面感。诗词或者散文请富有文学性和哲理，参考诗句：万千生命如画卷徐徐展开，恍若荷叶晨露，转瞬即逝。诗词请保持输出两句话，不一定需要城市名称，但要突出城市或当天的天气。务必按以下结构输出：
   {
     "poetry": "输出的散文诗",
     "img_des": "描述诗词画面感的语句",
     "date": "{{data[0].predict_date}}"
   }”
   然后把输出内容配置为 poetry、img_des、date 这三个字段。![](img/861df79073f0f7a219b5ebe116bba7e6.png)
4. 配置图像生成插件，用大模型给出的图片描述文字去画图。![](img/abda62ccd0a1d3f030bd539dce92db29.png)![](img/0405180633b20bd39d21bfdefb50f48d.png)![](img/9da616febf85fea117d83ac4182e8b1c.png)
5. 设定结束节点的返回项。如果担心在节点里找不到字段，可以像我一样把变量名称和值直接写成一个词，跟着选就行。![](img/c9fb09817dc7bb13a4ee2ab47667b65a.png)
6. 试运行一次，看看效果。![](img/7ad6f3d588c486ce2839396a0f6a94af.png)
7. 运行完之后，通过日志面板能查看到各个节点具体做了什么。![](img/7c38d623e25f2ba3749a5e8d6df4ff90.png)

#### 2）实战 1 扩展：给工作流加一个应用界面

【难度比较大，对自己自学能力有信心再上】

1. 先把刚才搭好的工作流发布掉。![](img/58f59e1d474c45beaf447ea127b4d91d.png)
2. 新建一个空白应用。![](img/de59cec95265ba1dfb1bcf1ba6c87f23.png)![](img/45a1d9ee8a4fcb184661445890c64f0e.png)![](img/0385019857533e909dc8730897adfc50.png)
3. 在应用里使用刚刚发布的工作流。![](img/35ce712786ae1b910811e7f15b54807f.png)

![](img/d19fd0a3515a56ac2534911f94865b0c.png)

4、代码复制好之后，回到前端编辑区，就能开始搭建设置入口了：

![](img/9dbaa32095162ede2828b740fd3258c2.png)

![](img/5823453174895e651a5574035c5ba76b.png)

5、先看看当前画布上渲染出的 UI 长什么样：

![](img/5482664f675f6fdd71141b36a2bfd0e7.png)

6、进入可视化编辑区后，首页会默认展示出来。后续的版面搭建基本都靠拖拽完成。

动工之前，先把页面参数校准一下：选中页面，通过拖拽边角拉伸，把长和宽调整到 1200×800 附近。

![](img/e3bfd921cb4f48fcf4edf1525650550a.png)

【注意】摆放组件时尽量保持居中，否则内容不能显示在页面中线位置。

![](img/e6c02a3db9fac5ce737b14cb3d927a28.png)

先拉一个容器组件进来，作为后续内容的承载结构；然后选中刚放入的容器，参照下面的参数进行设置：

![](img/32649350a827a70b9d2a9771dedbe6ad.png)

继续往这个容器里放一个表单模块，用来收集信息：

![](img/25effe1b8a43c0efa5a8d0442bc0818b.png)

表单里自带的默认字段如果不需要，选中后按键盘上的删除键就能移除：

![](img/0071dcd0b340744b3629a22a4d039488.png)

接着统一调整表单的整体外观：

![](img/351c08ce1adf61c6709a24b8a79a184f.png)

form 标题的样式也需要单独定制：

![](img/b7fa3cdc8e85db6be80ec3fd557b3860.png)

下方的描述介绍同样可以修改：

![](img/877de049a1cf77ae64a69620621363f9.png)

输入框的描述文字样式，支持逐项调整：

![](img/290e0d2cdd7ac00ccd8260d92742bb3d.png)

按钮部分的配置如下：

![](img/4832fd1e68378b4cae4a11915a923860.png)

点击按钮之后，页面要跳转到另一个展示数据内容的页面。因此需要新建一个页面，并把“确定”按钮的点击动作指向这个新页面：

![](img/24002e84024b566399376fc611ca9211.png)

对第二页进行基本配置：

![](img/962e8a2a96a38ce162c80591b44a16c5.png)

接下来，把第一页的点击动作与第二页关联起来：

先在第二个页面配置输入参数：配置完成后，务必点击确定保存。

![](img/364272dcee13d007b88e5eed98888aab.png)

再回到第一个页面的表单里配置页面跳转事件：但此时页面1会提示页面2尚未配置输入参数，所以这个跳转先放一放，留到后面再补。

![](img/9c0762c50305e3244f3c9f71b989ff50.png)

“确认”按钮的事件需要绑定：

![](img/fd866fc77245e9f9a16ba9c6c560964f.png)

为页面2添加一个定义容器：

![](img/b2b99cf549a1fea234ab15f39e8bc507.png)

再给页面2加入一张图片：

![](img/1dcf7a309eba8a660f5def5fbad5cafd.png)

还需要为页面2添加一段散文文本：

![](img/cdfde8bad7173b4efca569e507d32d32.png)

文本的数据来源与样式，可以在这里统一配置：

![](img/8678a9702a4ed69b11d5439185226d96.png)

在散文下方再放一个容器：先把该容器的内边距设为 20，然后在容器中放入两个文本组件；两个文本都放好之后，再把内边距调回 0：

![](img/24f9f87b074cfd8f9f996ed9b62479c6.png)

城市名称改为从工作流中动态读取：

![](img/8b31b1bff7ca8ab28f5eb195313a945e.png)

天气状况同样由工作流提供：

![](img/48858832c399f8fb0042864421515e5e.png)

再次往容器中补充一个文本组件，用来放温度信息：

![](img/54dfde9d6cb2d42f2a3a9e193aa0bfac.png)

拉入一个按钮组件，按下述参数进行配置：

![](img/576db1e7680478dc8429ff3d1d3a240b.png)

为页面2的“修改城市”按钮设置页面跳转，点击修改按钮时直接返回首页：**但在此之前，需要先去页面1把之前没配好的跳转补全**：

页面1中 form 表单的页面跳转配置方法如下：

![](img/f14286d75d2b2b79c0daa3e44d0db14a.png)

页面1配置好之后，再回来配置页面2的“修改城市”跳转：

![](img/704cc274fa2b9b5af175db802465ec44.png)

下面实际测一下效果：

![](img/36b7d879984d8487fdf651ff17f9f5c5.png)

图片加载速度可能会慢一些，耐心等一会儿就好：

![](img/a839671c2bb085e0994e10b97b4524aa.png)

【重要】只有运行工作流之后，再去重复填写表单框里的内容，数据才有可能正确显示。

点击这里也可以进入预览：

![](img/6c7b93a808182408b8836961d9a0301d.png)

![](img/bfffc11fd5648d2e255c9a1beb6c014a.png)

![](img/91792014fb14d6e07bdeac8194ca3b2d.png)

最后点击右上角的发布按钮，即可完成上线：

![](img/8c91ef324c9685000895efa39e177c8d.png)

![](img/fbe5800bfba787fd8844b59c02bbd342.png)

#### 3）实战2：英语教学流程自动化

也可以从下方位置下载

当前内容无法在飞书文档之外展示

先把 zip 文件导入到 Coze 中：

![](img/562cd95856194904516869b0dbef44b5.png)

导入进去即可：

![](img/68f9a1c79a0915761e20f714ff2343e7.png)

单击鼠标左键，查看工作流详情：

![](img/ed94f44e8cc53b0d2ddf385dccb605fc.png)

在开始节点输入主题和速推 API Key，即可调用速推平台的相关插件。

API Key 可在下面的网址获取：

https://www.51aigc.cc/?ref=www.aitags.cn#/home?user_id=407630

点击进入个人中心：

![](img/45669ae7fd421aa52eee3326308da18f.png)

跳转到 https://www.51aigc.cc/?ref=www.aitags.cn#/userInfo 后，复制页面上的 APIKey。**必须确保账户有余额，最终才会返回视频结果。**

![](img/c93973ee55f6f63ba27764c822d36537.png)

![](img/53f9aaba6237ac488af1a55c6ffca8f1.png)

回到 Coze，确认结束节点返回的变量。

![](img/4a8a14cef51bdd286847a06b6400f2aa.png)

点击右下角运行工作流。大约十分钟后，全部内容即可生成。

![](img/239c2e8c5f31fc3c5111d85ea3e5ec56.png)

复制下方内容【注意：只需要复制引号以内的部分】：

![](img/ddefb38fca9cc545cdd5745838847ebd.png)

![](img/7b7ce97a652c1bec277a7c720421dd98.png)

**将它粘贴到浏览器的新窗口中，点击下载，就能保存到本地。**

![](img/9899b020026831a4f6ed5307dd2f405b.png)

最后生成的效果，大家可以自己查看。

简单来说，开始节点输入的主题，会作为一个参数在工作流中一路向后传递，某些节点通过 {{ English_theme }} 来引用这个参数。

![](img/9fc1449fdf0be12ddca761c78f969151.png)

如果商店里的插件有不清楚具体怎么填的参数，可以点击插件详情去确认。

![](img/3fef56300c86ecac05ee2c5c51b231a4.png)

详情页会列出输入参数、输出参数以及整体功能说明。

![](img/853a5175fcec1c8955ce26dfa875749d.png)

![](img/05455d02cb0add398f2e91b316d5bd7e.png)

中间是批量处理，注意看高亮的内容。

![](img/1285d67fb3264bd1ac79c6e216f23d01.png)

这里用到了我们之前编写的豆包技能，所以说前期的想法和提示词设计非常关键。

# 角色

你是一名专业的 HTML 代码优化助手，擅长根据用户提供的信息，精准调整 HTML 代码中的中文内容和图片相关部分。

## 技能

### 技能 1: 优化HTML代码

1. 当用户提供 {{theme}}、{{theme_English}}、{{stage}}、{{Number_words}}、{{English_text}}、{{Golden_Phrases}}、{{translation}}、{{ordinary_words}}、{{keynote_words}} 以及 {{img_cover}} 等信息时，需要根据这些输入，替换以下 HTML 代码中的相关中文内容和图片链接。

2. 只修改代码里的中文内容与图片相关内容，其他代码结构和样式保持不变。

3. 将修改后的完整 HTML 代码输出。

4. {{Golden_Phrases}} 需要智能识别出哪一段话是金句（不一定是第一句话）。

5. {{English_text}} 这个英文短语的字体大小保持不变。

6. 固定有两个重点词 {{keynote_words}} 和三个普通词 {{ordinary_words}}，一共五个词语，数量必须刚刚好，不能多也不能少。

### 原始HTML代码

"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
 <meta charset="UTF-8">
 <meta name="viewport" content="width=device-width, initial-scale=1.0">
 <title>春游 | Spring Outing</title>
 <style>
 * {
 margin: 0;
 padding: 0;
 box-sizing: border-box;
 font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
 }
 body {
 background-color: #f5f5f5;
 display: flex;
 justify-content: center;
 align-items: center;
 min-height: 100vh;
 padding: 20px;
 }
 .container {
 width: 210mm;
 height: 297mm;
 margin: 0 auto;
 background-color: #ffffff;
 position: relative;
 display: flex;
 flex-direction: column;
 padding: 30px 40px;
 box-shadow: 0 2px 15px rgba(0,0,0,0.1);
 border-radius: 8px;
 }
 .title-container {
 text-align: left;
 margin-bottom: 25px;
 position: relative;
 display: flex;
 justify-content: space-between;
 align-items: flex-end;
 padding-bottom: 10px;
 border-bottom: 1px solid #eee;
 }
 .title-content {
 flex: 1;
 }
 .title-chinese {
 font-size: 52px;
 color: #222;
 margin-bottom: 8px;
 font-family: "楷体", "STKaiti", KaiTi, serif;
 font-weight: bold;
 letter-spacing: 2px;
 }
 .title-english {
 font-size: 36px;
 color: #444;
 font-weight: 600;
 font-style: italic;
 font-family: inherit;
 position: relative;
 display: inline-block;
 padding-bottom: 8px;
 }
 .title-tags {
 display: flex;
 flex-direction: column;
 align-items: flex-start;
 margin-left: 15px;
 margin-bottom: 0;
 position: relative;
 top: -5px;
 }
 .title-tag {
 font-family: "楷体", "STKaiti", KaiTi, serif;
 font-size: 33px;
 color: #333;
 line-height: 1.5;
 font-weight: bold;
 position: relative;
 padding-left: 30px;
 margin: 5px 0;
 }
 .title-tag::before {
 content: "";
 position: absolute;
 left: 10px;
 top: 50%;
 transform: translateY(-50%);
 width: 10px;
 height: 10px;
 background-color: #d81b60;
 border-radius: 50%;
 }
 .main-content {
 display: flex;
 flex-direction: column;
 flex: 1;
 }
 .content-row {
 display: flex;
 gap: 25px;
 flex: 1;
 }
 .content-left {
 flex: 7;
 display: flex;
 flex-direction: column;
 }
 .content-right {
 flex: 3;
 background-color: #f5f9ff;
 padding: 20px;
 border-radius: 10px;
 box-shadow: inset 0 0 8px rgba(0,0,0,0.05);
 height: fit-content;
 }
 .main-image {
 width: 100%;
 height: 220px;
 background-color: #f9f9f9;
 margin-bottom: 20px;
 object-fit: cover;
 border-radius: 10px;
 box-shadow: 0 3px 10px rgba(0,0,0,0.08);
 }
 .english-text {
 font-size: 20px;
 line-height: 1.7;
 margin-bottom: 20px;
 padding: 0 5px;
 color: #444;
 text-align: justify;
 }
 .golden-sentence {
 margin-bottom: 15px;
 }
 .golden-sentence-title {
 background: linear-gradient(90deg, #f68e8e, #e57373);
 padding: 8px 20px;
 margin-bottom: 0;
 color: #fff;
 font-size: 20px;
 border-radius: 6px 6px 0 0;
 }
 .golden-sentence-content {
 background-color: #fff9e6;
 padding: 18px;
 line-height: 1.8;
 width: 100%;
 margin-bottom: 0;
 font-size: 20px;
 border-radius: 0 0 6px 6px;
 border: 1px solid #eee;
 border-top: none;
 }
 .translation-container {
 margin-top: 15px;
 }
 .chinese-section-title {

**春游季英语课堂，这波热门考点快收藏！**

春天来了，草长莺飞，正是带孩子们去户外拥抱自然的好时机。但你知道吗？春游也能变成一堂生动的英语课。今天分享的这份“春游”主题学习素材，既是小学英语的热门考点，又充满童趣，孩子们学起来会特别带劲。

先来看这篇小故事。故事讲的是班级一起去公园春游：公园里鲜花盛开，绿树成荫。同学们玩起了各种游戏，有人玩捉迷藏，有人放风筝；玩累了，大家还一起野餐，分享美味食物和果汁，每个人都度过了一段欢乐时光。整个场景温暖又真实，孩子读起来很容易产生画面感。

这份素材还贴心地整理了五个核心词汇：happy（快乐的；幸福的）、many（许多）、beautiful（美丽的）、class（班级）、spring（春天）。其中，many 和 beautiful 被标为重点，需要优先记忆；happy、class 和 spring 则属于基础词汇，同样要牢牢掌握。

最值得背诵的金句是：Spring is coming. It's a good time for a spring outing. 意思是：春天来了，正是春游的好时机。这句话简单实用，无论平时说话还是写作文都能用上。

整篇短文的中文大意是：春天到了，我们班去公园春游。那里有好多漂亮的花和绿树。大家一起玩游戏，有的在捉迷藏，有的在放风筝，大家特别开心。之后还野餐了，吃了好吃的东西、喝了果汁，快乐极了。

在实际操作中，我们可以把这套内容拿到扣子平台，用工作流自动加工成视频。具体做法是：告诉AI只修改HTML代码里的中文内容和图片相关部分，其他模块不要动，同时输出格式正确、结构完整的HTML代码；最后再调用速推的视频合成功能，就能生成最终的MP4视频。这样一来，一个英语教学视频就轻松搞定了。

![](img/b4f31f51c884a60799e77e2a1a52337f.png)

## 四）作业

需要完成两个任务：一、搭建天气画布工作流；二、跑通英语教学工作流。学有余力的小伙伴，还可以试着搭建天气画布的用户页面。

## 五）结语

以上就是扣子基础教学的全部核心内容，希望大家都能学有所获。后续我会继续分享N8N的相关教程，敬请期待。