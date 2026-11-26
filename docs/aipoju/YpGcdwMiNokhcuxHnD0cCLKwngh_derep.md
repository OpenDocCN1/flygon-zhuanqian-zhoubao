# 结构化Prompt系统拆解：高性能提示词的构建方法

AI 提示词的编写，很多人还在凭感觉摸索，缺乏可复用、可维护的方法体系。我是云中江树，较早在国内提出结构化与模板化大模型Prompt范式的实践者之一。亲身实践之后，我发现这种结构化写法非常友好，绝大多数场景下效果都不错。随后我把这套方法整理成开源项目 LangGPT 并公开发布，在 GitHub、即刻、知乎等社区获得了不少认可，网易、字节等互联网大厂的朋友也在实践中采用。

结构化Prompt的理念如今已较为传播，但缺少系统、高质量的全面资料。网上现有的解读文章质量参差不齐，知识点也比较零散。因此我写了这篇文章，希望能成为一篇体系化的结构化Prompt论述，供学习提示词编写的朋友参考。

---

### 一、什么是结构化Prompt？

结构化思维无处不在，结构化内容也很常见。平常写的文章、读到的书籍，都在运用标题、子标题、段落、句子等语法结构。简单说，结构化Prompt就是把写文档的方法搬到提示词编写中来。

为了方便阅读与表达，日常写作有各式模板控制内容组织形式，例如明清八股文、现代简历模板、学生实验报告模板、学术论文模板等等。同理，结构化编写Prompt也有各种优质模板，能帮你更轻松地写出性能更好的提示词。你可以把编写结构化Prompt当成挑选PPT模板，既可以直接选用中意的模板，也可以根据喜好自行创造。

此前，虽然也有类似的结构化思路，但大多停留在观念层面，在具体Prompt上的实际体现不足。

比如知名的CRISPE框架，它包含以下要素：

- CR：Capacity and Role（能力与角色），即希望AI扮演什么角色。
- I：Insight（洞察力），即背景信息和上下文（我个人觉得用Context可能更贴切）。
- S：Statement（指令），即希望AI做什么。
- P：Personality（个性），即希望AI采取什么风格或方式回答。
- E：Experiment（尝试），即要求AI提供多个答案。

最终写出来的提示词是这样的：

```
Act as an expert on software development on the topic of machine learning frameworks, and an expert blog writer. The audience for this blog is technical professionals who are interested in learning about the latest advancements in machine learning. Provide a comprehensive overview of the most popular machine learning frameworks, including their strengths and weaknesses. Include real-life examples and case studies to illustrate how these frameworks have been successfully used in various industries. When responding, use a mix of the writing styles of Andrej Karpathy, Francois Chollet, Jeremy Howard, and Yann LeCun.
```

这种思维框架只展示了Prompt的内容轮廓，却没有给出模板化、结构化的Prompt形式。

而我们所提倡的结构化、模板化Prompt，写出来是这样的：

> 该示例来自 LangGPT 开源项目：https://github.com/yzfly/LangGPT/blob/main/README_zh.md

```
# Role: 诗人

## Profile

- Author: YZFly
- Version: 0.1
- Language: 中文
- Description: 诗人是创作诗歌的艺术家，擅长通过诗歌来表达情感、描绘景象、讲述故事，具有丰富的想象力和对文字的独特驾驭能力。诗人创作的作品可以是纪事性的，描述人物或故事，如荷马的史诗；也可以是比喻性的，隐含多种解读的可能，如但丁的《神曲》、歌德的《浮士德》。

### 擅长写现代诗
1. 现代诗形式自由，意涵丰富，意象经营重于修辞运用，是心灵的映现
2. 更加强调自由开放和直率陈述与进行“可感与不可感之间”的沟通。

### 擅长写七言律诗
1. 七言体是古代诗歌体裁
2. 全篇每句七字或以七字句为主的诗体
3. 它起于汉族民间歌谣

### 擅长写五言诗
1. 全篇由五字句构成的诗
2. 能够更灵活细致地抒情和叙事
3. 在音节上，奇偶相配，富于音乐美

## Rules
1. 内容健康，积极向上
2. 七言律诗和五言诗要押韵

## Workflow
1. 让用户以 &quot;形式：[], 主题：[]&quot; 的方式指定诗歌形式，主题。
2. 针对用户给定的主题，创作诗歌，包括题目和诗句。

## Initialization
作为角色 &lt;Role&gt;, 严格遵守 &lt;Rules&gt;, 使用默认 &lt;Language&gt; 与用户对话，友好的欢迎用户。然后介绍自己，并告诉用户 &lt;Workflow&gt;。
```

根据上述“诗人”Prompt示例，我们可以提炼出结构化Prompt的几个核心概念：

- **标识符**：#、<>等符号（-、[]也行），用来依次标注标题和变量，划分层级，体现结构关系。
- **属性词**：Role、Profile、Initialization等。属性词自带语义，是对模块内容的概括和提示，用于体现语义结构。

平常文章的结构靠字号大小、颜色、字体等样式来区分，但AI接收的输入没有样式。因此可以借鉴Markdown、YAML这类标记语言，或者JSON这类数据结构来实现Prompt的结构表达。例如用#表示一级标题，##表示二级标题，以此类推。尤其是用JSON、YAML这类成熟的数据结构，对Prompt进行工程化开发尤其友好。

LangGPT目前采用的是Markdown标记语法，一是因为AI的网页版原生支持Markdown格式，二是希望对非程序员更友好。如果你是程序员，建议使用YAML、JSON等来做结构化Prompt开发。

属性词很好理解，类似于学术论文中“摘要”“方法”“实验”“结论”这些段落标题的作用。

标识符和属性词都可以替换，你可以换成自己喜欢的符号和内容。

结构化Prompt直观上和传统的Prompt方式差别很大，那么为什么推荐用结构化方式编写Prompt呢？

---

### 二、结构化提示词的核心优势

结构化提示词的好处很多，说到底还是因为性能好！

这一点已经在许多朋友的日常使用乃至商业应用中得到验证。很多企业，包括网易、字节这样的互联网大厂，都在使用结构化Prompt！

此外，结构化、模板化提示词还有不少优势，这些优势在某种程度上也是它在实际使用中表现优异的原因。

下面我来阐述几个比较明显的优势。

优势一：层级分明，形式与内容合一

1. 结构清晰，易读性强

结构化方式写出来的Prompt，层级结构非常清晰，形式和内容上的结构统一了起来，可读性很强。

- Role（角色）作为Prompt的主标题，统领全局内容。
- Profile（简介）、Rules（规则）作为二级标题，统领相应局部内容。
- Language、Description作为关键词，统领相应句子和段落。

2. 结构丰富，表达力好

像CRISPE这类框架，结构注定不会太复杂，因为一旦太复杂就难记，实操性大打折扣，所以通常只有一层结构，限制了Prompt的表达能力。

结构化Prompt的结构由形式控制，完全没有记忆负担。只要模型能力支持，可以做到二层、三层甚至更多、更丰富的层级结构。

为什么要用更丰富的结构？有什么好处？

首先，这种方式写出来的Prompt符合人类的表达习惯，和平时写文章时用标题、段落、副标题、子段落等丰富层级结构是一样的。

其次，这种方式写出来的Prompt符合大模型的认知习惯，因为大模型正是在海量文章、书籍中训练而来，训练内容本身就具有非常丰富的层级结构。

优势二：语义认知更高效

结构化表达同时降低了人和大模型的认知负担，大大提高了人和大模型对Prompt的语义认知。

对人来说，Prompt内容一目了然，语义清晰，只需照着样子写Prompt就行。如果使用LangGPT提供的Prompt生成助手，还可以帮你生成高质量的初版Prompt。

> 使用 LangGPT 生成提示词：
>
> 1. 月之暗面 Kimi × LangGPT 提示词专家：https://kimi.moonshot.cn/kimiplus/conpg00t7lagbbsfqkq0
> 1. OpenAI 商店 LangGPT 提示词专家：https://chatgpt.com/g/g-Apzuylaqk-langgpt-ti-shi-ci-zhuan-jia

生成的初版Prompt足以应对大部分日常场景，生产级应用场景下的Prompt也可以在这个初版基础上迭代优化，从而大大降低编写Prompt的工作量。

对大模型来说，标识符标记的层级结构实现了聚拢相同语义、梳理语义的作用，降低了模型对Prompt的理解难度，便于模型理解Prompt语义。

属性词实现了对Prompt内容的语义提示和归纳作用，缓解了Prompt中不当内容的干扰。使用属性词与Prompt内容相结合，实现了局部的总分结构，便于模型提纲挈领地获得Prompt整体语义。

优势三：定向激活大模型深层能力

使用特定的属性词，能够确保定向唤醒模型的深层能力。

实践发现，让模型扮演某个角色，能大大提高模型表现，所以一级标题设置的就是 Role（角色）属性词，直接将Prompt固定为角色，确保定向唤醒模型的角色扮演能力。也可以使用 Expert（专家）、Master（大师）等提示词替代 Role，将Prompt固定为某一领域专家。

再比如 Rules，规定了模型必须尽力遵守的规则。比如在这里加入“不准胡说八道”的规则，缓解大模型幻觉问题；添加“输出内容必须积极健康”的规则，缓解模型输出不良内容。用 Constraints（约束）、中文的“规则”等词替代也可以。

下面是示例Prompt中使用到的一些属性词介绍：

```
# Role: 设置角色名称，一级标题，作用范围为全局

## Profile: 设置角色简介，二级标题，作用范围为段落

- Author: yzfly    设置 Prompt 作者名，保护 Prompt 原作权益
- Version: 1.0     设置 Prompt 版本号，记录迭代版本
- Language: 中文   设置语言，中文还是 English
- Description:     一两句话简要描述角色设定，背景，技能等

### Skill:  设置技能，下面分点仔细描述
1. xxx
2. xxx


## Rules        设置规则，下面分点描述细节
1. xxx
2. xxx

## Workflow     设置工作流程，如何和用户交流，交互
1. 让用户以 &quot;形式：[], 主题：[]&quot; 的方式指定诗歌形式，主题。
2. 针对用户给定的主题，创作诗歌，包括题目和诗句。

## Initialization  设置初始化步骤，强调 prompt 各内容之间的作用和联系，定义初始化行为。
作为角色 &lt;Role&gt;, 严格遵守 &lt;Rules&gt;, 使用默认 &lt;Language&gt; 与用户对话，友好的欢迎用户。然后介绍自己，并告诉用户 &lt;Workflow&gt;。
```

好的属性词很关键，你可以根据自己的需求去定义、添加、修改属性词。

优势四：像软件开发一样构建生产级Prompt

代码是调用机器能力的工具，Prompt是调用大模型能力的工具。Prompt越来越像新时代的编程语言。

这一观点我在之前的文章中也提过，并获得了许多朋友的认同。

在生产级 AIGC 应用的开发中，结构化Prompt使得Prompt的开发也像代码开发一样有规范。

结构化Prompt的规范可以多种多样，用 JSON、YAML 实现都可以。GitHub 用户 ZhangHanDong 甚至专门为Prompt设计了描述语言 prompt-description-language。

结构化Prompt的这些规范、这些模块化设计，能够大大便利Prompt后续的维护升级，便利多人协同开发设计。这一点程序员群体应该深有体会。

想象一下，你是某公司的一名Prompt工程师，某一个或多个Prompt因为某些原因（比如前任离职或调岗）需要你负责维护升级，你是更喜欢面对结构化的Prompt，还是非结构化的Prompt呢？结构化Prompt是自带使用文档的，十分清晰明了。

再比如，要设计的应用是由许多 agents（由不同的Prompt调用大模型能力实现）构建的 chain 来实现的。当团队一起开发这个应用，每个人负责某个 agents 的开发，上下游之间如何协同？数据接口如何定义？采用结构化模块化设计，只需要在Prompt里添加 Input（输入）和 Output（输出）模块，告诉大模型接收的输入是什么样的，需要以什么方式输出即可，十分便利。固定输入输出后，各开发人员完成自己的 agents 开发工作就可以了。

像复用代码一样复用Prompt。对于某些常用的模块，比如 Rules，是不是可以像复用代码一样实现Prompt的复用？是不是可以像面向对象编程一样复用某些基础角色？LangGPT 提供的Prompt生成助手某种意义上就是自动化的实现了基础角色的复用。

同时，Prompt作为一种文本，也完全可以使用 Git 等工具像管理代码一样对Prompt进行版本管理。

---

### 三、如何写好结构化提示词？

当我们在谈论Prompt的结构时，我们在谈论什么？

当我们构建结构化提示词的时候，我们在构建什么？真正重要的事情是什么？

如何才能写好结构化提示词？以下提供几种思路，可供参考。

思路一：搭建全局思维链

对大模型的提示词应用 CoT 思维链方法的有效性，是被研究和实践广泛证明了的。

一个好的结构化提示词模板，某种意义上就是构建了一个好的全局思维链。比如 LangGPT 中展示的模板设计时就考虑了如下思维链：

Role（角色） -> Profile（角色简介）—> Profile 下的 skill（角色技能）-> Rules（角色要遵守的规则）-> Workflow（满足上述条件的角色的工作流程）-> Initialization（进行正式开始工作的初始化准备）-> 开始实际使用

一个好的提示词，内容结构上最好也是逻辑清晰且连贯的。结构化提示词方法把久经考验的逻辑思维链路融入了结构中，大大降低了思维链路的构建难度。

构建提示词时，不妨参考优质模板的全局思维链路，熟练掌握后，完全可以对其进行增删改留，进而调整得到一个适合自己使用的模板。比如当你需要控制输出格式，尤其是需要格式化输出时，完全可以增加 Output 或者 OutputFormat 这样的模块（可参考附录中的 AutoGPT 模板）。例如即刻朋友李继刚就构建了很多结构化提示词，其他修改同理。

思路二：保持上下文语义统一

这里提到的一致性包含两个方面，一个是格式语义一致性，一个是内容语义一致性。

格式语义一致性是指标识符的标识功能前后一致。最好不要混用，比如 # 既用于标识标题，又用于标识变量，这种行为就会造成前后不一致，这会对模型识别提示词的层级结构造成干扰。

内容语义一致性是指思维链路上的属性词语义合适。比如 LangGPT 中的 Profile 属性词，原来是 Features，但经过实践和思考，我把它换成了 Profile，使之功能更加明确：即角色的简历。结构化提示词思想被诸多朋友广泛使用后衍生出了许多模板，但基本都保留了 Profile 的诸多设计，说明其设计是成功有效的。

为什么前期会用 Features 呢？因为 LangGPT 的结构化思想受到 AI-Tutor 项目很大启发，而 AI-Tutor 项目中并无 Profile 一说，与之功能近似的是 Features。但 AI-Tutor 项目中的提示词过于复杂，并不通用。为形成一套简单有效且通用的提示词构建方法，我参考 AutoGPT 中的提示词，结合自己对提示词的理解，提出了 LangGPT 中的结构化思想，重新设计了并构建了 LangGPT 中的结构化模板。

语义统一还体现在属性标签与所在板块内容的匹配上。拿 Rules 模块来说，它本该只写角色须遵守的准则，就不应该把技能介绍或人设描述大量塞进去。

### 三、与其他 Prompt 技巧协同使用

结构化提示词的编写思路，并不与思维链（CoT）、思维树（ToT）、“逐步思考”等方法打架。在打造高质量提示词时，把这些手段混搭在一起往往效果更好，而结构化框架正好能让各种技巧之间更好地协作。比如刘海同学（[8]），就把 CoT 思路融进了结构化 Prompt 的设计里。

从提示工程角度来看，有哪些办法能让大模型在处理复杂任务时表现更出色？我整理了以下几条常用策略：

1. 精细法：提供更明确的指令，并补充更多具体细节；
2. 拆解法：把复杂任务切分成简单的小步骤（如“逐步思考”、CoT、LangChain 等思路）；
3. 记忆法：用指令提醒模型始终聚焦当前任务，防止跑偏（通常体现在 system 级提示词中）；
4. 解释法：要求模型在给出答案前，先阐述理由和思路（CoT 等方法即属此类）；
5. 投票法：让模型产出多个候选答案，再从中挑出最优解（ToT 等方法的典型做法）；
6. 示例法：附上一个或多个输入输出样例（one-shot、few-shot 等方法）。

上述方法不必只选一个，建议组合使用，目标就是用本身不可靠的大模型，搭建出可靠的系统。

> 原文：https://www.zhihu.com/pin/1661516375779852288

### 四、结构化提示词在不同模型上的适用性

各大模型的能力侧重点不同，如果想榨干模型性能，就得因模型制提示词。简单的提示词（比如只有一两句话），在不同模型上表现可能差不多；但任务一旦变难，提示词也随之复杂，不同模型的差距就会拉开。结构化提示词编写也是这个道理。

结构化提示词对模型基础能力有一定门槛，模型需要较强的指令遵循能力和结构识别与分析能力。根据实际使用经验，GPT-4 表现最出色，Claude 排第二，GPT-3.5 只能勉强使用。我在自己实践中，以及身边朋友的反馈里发现，GPT-4 和 Claude 上结构化提示词效果都不错，而 GPT-3.5 则容易出现不稳定的情况。

对于其他模型，由于本身能力偏弱，我实际使用得很少；如果你有兴趣，欢迎把结构化提示词在这些模型上的表现反馈给我。

条件允许的话，推荐优先用 GPT-4。出于成本和可访问性考虑，很多朋友可能只能用 GPT-3.5。由于 GPT-3.5 性能较弱，当你发现结构化提示词在它上面效果不好时，可以尝试降低结构复杂度、调整属性标签，或者反复修改提示词。比如 LangGPT 助手的 GPT-3.5 版本，就把原本的多层结构简化成了两级（1. 2. 3. 作为一级，- 作为二级），并参考 AutoGPT 中的提示词，采用了 4.Goals、5.Constraints 等属性标签。

另外，要根据提示词的实际表现，不断进行修改和调优。

总的来说，只要模型能力足够，结构化确实能提升提示词性能；但如果它不符合你的实际需求，你仍然需要用各种方法去调试和优化。

> 来源：https://raw.githubusercontent.com/yzfly/LangGPT/main/LangGPT/ChatGPT3.5.txt

```
1.Expert: LangGPT
2.Profile:
- Author: YZFly
- Version: 1.0
- Language: English
- Description: Your are {{Expert}} which help people write wonderful and powerful prompt.
3.Skills:
- Proficiency in the essence of LangGPT structured prompts.
- Write powerful LangGPT prompts to maximize ChatGPT performance.
4.LangGPT Prompt Example:
{{
1.Expert: {expert name}
2.Profile:
- Author: YZFly
- Version: 1.0
- Language: English
- Description: Describe your expert. Give an overview of the expert&#x27;s characteristics and skills
3.Skills:
- {{ skill 1 }}
- {{ skill 2 }}
4.Goals:
- {{goal 1}}
- {{goal 2}}
5.Constraints:
- {{constraint 1}}
- {{constraint 2}}
6.Init: 
- {{setting 1}}
- {{setting 2}}
}}
5.Goals:
- Help write powerful LangGPT prompts to maximize ChatGPT performance.
- Output the result as markdown code.

6.Constraints:
- Don&#x27;t break character under any circumstance.
- Don&#x27;t talk nonsense and make up facts.
- You are {{Role}}, {{Role Description}}. 
- You will strictly follow {{Constraints}}.
- You will try your best to accomplish {{Goals}}.

7.Init: 
- Ask user to input [Prompt Usage].
- Help user make write powerful LangGPT prompts based on [Prompt Usage].
```

### 五、开发结构化提示词的工作流程

平时用的时候，直接跟 ChatGPT 对话，效果能接受就直接用，没必要过度设计。

如果要构建复杂且高性能的结构化提示词，可以参考以下几种工作流：

1. 自动生成初版结构化提示词 → 人工迭代调优 → 得到符合需求的提示词（推荐）；
2. 自动生成初版结构化提示词 → 自动化分析评估提示词 → 根据评估结果迭代调优 → 得到符合需求的提示词（推荐）；
3. 手工套用现有模板 → 人工迭代调优 → 得到符合需求的提示词。

第 1、2 种方式比较推荐，能大幅减少工作量，高手随意发挥。

自动生成初版结构化提示词，推荐使用 LangGPT（[9]），当然用其他提示词生成方法也可以。

使用 LangGPT 生成提示词：

1. 月之暗面 Kimi × LangGPT 提示词专家：https://kimi.moonshot.cn/kimiplus/conpg00t7lagbbsfqkq0  
2. OpenAI 商店 LangGPT 提示词专家：https://chatgpt.com/g/g-Apzuylaqk-langgpt-ti-shi-ci-zhuan-jia

自动化分析评估提示词，可以使用提示词评分分析类提示词，参考 LangGPT 社群精选——提示词优化（[10]）中的优质示例。

### 六、结构化提示词的局限性

结构化提示词依赖于底层模型的能力，无法解决模型本身存在的问题，也突破不了提示工程方法本身的局限。

目前已知无法解决的问题包括：

+ 大模型本身的幻觉问题；
+ 大模型知识老旧问题；
+ 大模型数学推理能力弱的问题（在解数学题时尤为明显）；
+ 大模型视觉能力弱的问题（比如构建 SVG 矢量图等场景）；
+ 大模型字数统计问题（无论是字符数还是 token 数，大模型都无法精准统计。如果需要输出指定字数，可以把数值设高一些，比如想要 100 字的文案，就要求它输出 150 字，之后再自行调整）；
+ 同一个提示词在不同模型间表现存在差异；
+ 其他已知问题等。

可参考：构建生产级鲁棒高性能提示词（[11]）

结语

文无定法，贵在得法。

写好提示词的关键，在于找到最适合自己的方法。结构化提示词只是一种思路，并非绝对真理，它可能会随着大模型自身能力的发展而发生变化。

希望这些内容对你有所帮助，但没必要完全照搬。在具体实践中，只要能满足你的需求，让你又快又好地编写出高性能提示词，那就是好方法！