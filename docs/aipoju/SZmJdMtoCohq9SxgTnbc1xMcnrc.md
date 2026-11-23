# 卧槽！开发者专属！精准AI搜索引擎上线！ -- DevSeek.Ai

> 来源：[https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc)

**内容出品人**：Jason 🐬🐬、杉木、Nothing、anny 夏天、小慧

**手册出品方**：PROMETEX AI LLC

**出品时间**：2024 年 08 月 1 日

**手册使用说明**：本手册旨在向你展示DevSeek.Ai项目Coze Bot从0到1的创建历程

> **写在前面**

> 

> 大家好，我是Jason 🐬🐬，CS专业，海归老Geek，曾在美国硅谷工作多年。两家海外公司合伙人，专注全球企业级AI应用和B端智能体平台落地。

>

> 2024年7月参加了AI破局第二期AI智能体行动营，今天为大家介绍行动营期间我们团队创作的参赛作品：

>

> ✨DevSeek.Ai

### ✨Online demo

# 🔗 产品体验链接：https://17ai8.top

废话不多说，先看视频（建议选择原画 📺 并佩戴耳机🎧）：

![](img/c469068bd0ab37d63d967cf6a2b8b009.png)

[devseek_demo_v3.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ROMqbFX6Boa30jx26hdczZ7Qndh)

## 零、Bot简介

| 名字 | DevSeek.Ai |
| --- | --- |
| Bot链接 | https://www.coze.cn/space/7384306321274912804/bot/7398128562693439523 |
| 工作流链接 | https://www.coze.cn/work_flow?space_id=7384306321274912804&amp;workflow_id=7398131460617568265 |
| MVP链接 | https://17ai8.org |
| 成员列表 |  |
| 任务分工 | +   队长: Jason 🐬🐬 |
| 描述 | DevSeek是一个为开发者设计的智能搜索引擎，专注解决开发者在寻找可靠编程答案时遇到的挑战。虽然有ChatGPT等工具，但它们有时会生成错误或不准确的代码。 |
| Logo | ![](img/122de71fe5525420d3fe2c59649c737e.png) |
| 开场白 | 嘿，朋友！👋🏻 |
| 预设问题 | DDOS 攻击原理是什么？ |
| 背景图 | ![](img/05669f27213a27dc112fc30ba0ba9d31.png) |

![](img/b1e0ebc2fe81884be2c5b6d6eee0b4b5.png)

**Jason 🐬🐬**

CS专业，海归老Geek，曾在美国硅谷工作多年。两家海外公司合伙人，专注全球企业级AI应用和B端智能体平台落地。

![](img/2cf2c9a30c952895cfefeb86e17fe170.png)

**杉木**

新时代农民工（程序员）一名，破局潜水运动员&多次优秀志愿者，目前正在积极探索AI智能体

![](img/189f97377d254858ed355b7380b0227f.png)

**Nothing**

物联网行业创业老兵，AI破局俱乐部资深学员，致力于借助AI实现「一人事业」

![](img/89d28df71f3c90b14d07450419dd9504.png)

**anny 夏天 **

生物医药大健康从业者，AI破局俱乐部资深学员，坚定的科学与市场主义者，立志运用大模型工具加速大健康行业发展。

![](img/3abd69f2489d922852c6dae2cce015d6.png)

**小慧**

破局优秀志愿者

10年程序员(全栈php/JAVA)定制小程序/网站/公众号

RPA定制开发(小红书/微信公众号/头条/抖音)

---

## 一、DevSeek.AI 是什么？

![](img/96f3f72ed9abc8fd904a65f0b9458d91.png)

##

DevSeek是一个为开发者设计的搜索引擎，专注解决开发者在寻找可靠编程答案时遇到的挑战。虽然有ChatGPT等工具，但它们有时会生成错误或不准确的代码。

Idea的由来：

在ChatGPT出现之前，开发者写代码时，离不开Stackoverflow、Google和API文档。90%以上的程序员很难完成日常开发任务，但这很麻烦，需要频繁切换上下文。而且从Stackoverflow或CSDN等处找到的内容，往往不符合具体需求，需要多次调整和调试。

ChatGPT出现后，这个痛点有所改善。通过提示词工程，借助LLM已具备的数据集，可以得到较为准确的解决方案。但LLM有局限性，如knowledge cutoff，有时还会出现幻觉。为彻底解决这个痛点，DevSeek的idea应运而生。

有了DevSeek，开发者就有了一个强大的AI开发助手，目的只有一个：降本增效！这就是DevSeek的设计初衷。

## 二、市场调研 & 需求分析 @Jason 🐬🐬

在开发DevSeek之前, 通过与公司研发部门不同背景的开发者进行深入访谈，了解他们的需求和痛点。这些访谈揭示了一个共识：开发者对提供不精确代码片段和解释的通用AI工具感到不满，并渴望一个更可靠、更专注的解决方案。这一点也是我自身的深切体会。

可能有人会说，现在有Devin这种智能体，还需要DevSeek干嘛？还需要程序员干嘛？

尽管人工智能在编程领域取得了显著进展，但它仍然无法完全取代程序员，比如：

1.  复杂性和创造性问题：编程不仅仅是编写代码。它涉及理解和解决复杂的问题，进行需求分析，设计系统架构，并做出创造性决策。AI在处理特定任务时表现出色，但在处理复杂、开放性问题以及需要创造性思维的场景时，仍然无法与人类匹敌。

1.  需求变化和不确定性：软件开发通常涉及频繁的需求变化和不确定性。程序员需要与客户和利益相关者进行沟通，以理解和解释需求。AI难以适应这些不断变化的需求和模糊的要求。

1.  上下文理解：编程需要对业务逻辑和应用领域有深刻的理解。程序员不仅需要编写符合技术要求的代码，还需要确保代码符合业务需求。AI在理解和应用这种上下文信息方面还存在局限性。

1.  调试和维护：调试和维护代码是编程中的重要环节。程序员需要诊断和修复代码中的错误，优化性能，并维护代码的可读性和可扩展性。虽然AI可以帮助发现某些类型的错误，但全面的调试和维护仍然需要人类的介入。

1.  道德和法律问题：软件开发中涉及许多道德和法律问题，如隐私保护、安全性和数据合规性等。程序员需要在开发过程中考虑这些因素，并做出符合道德和法律的决策。AI在这些方面的判断力和责任感远不及人类。

1.  团队协作：软件开发往往是一个团队协作的过程，涉及跨职能团队的沟通与合作。程序员需要与设计师、产品经理、测试人员等合作，共同完成项目。AI无法替代这种人际间的互动和合作。

所以，目前的AI离AGI还很远，还不能完全取代程序员。但结合智能体技术，比如Coze，AI完全可以成为高精度解答编程问题的智能助手。💻✨

## 三、DevSeek.Ai 的实现原理 @Jason 🐬🐬

### DevSeek的服务形式

+   Web端搜索引擎

+   我们马上会提供主流IDE的插件，让开发人员在熟悉的工作环境中使用DevSeek.Ai

### 技术实现

DevSeek借助AI Agent的能力：

+   本地RAG

+   知识库：索引必要的开发者文档等资料，解决LLM知识不足，不up to date的问题

+   语义检索：理解人类语言，可以精准匹配知识库的内容

+   本地全文和语义检索代码库

+   自研技术实现Github代码索引

+   技术文档索引

+   Coze：借助Coze的知识库和工作流，实现核心推理逻辑

+   插件：自研多款插件拓展工作流能力

+   信息聚合：借助LLM的能力结合知识库给出整合后的回答，并给引用链接，参考文献等

+   其他 ：我们还实现了爬虫爬取开发文档用于本地知识库构建

### 架构

![](img/038f0413a87d648e49aed790ff857492.png)

上图是简化的系统架构设计，可以看到Coze工作流仅仅占到一小部分

## 四、Coze.cn工作流搭建 @Jason 🐬🐬

### 总览

![](img/0b040d5d5b1fd088d57c1c7cf7771b8e.png)

我把工作流分成了五大部分分别编号A, B, C, D, E。每个节点有数字编号从 1 到 26。看不清没关系，下面我会逐一拆解。

视频介绍（建议看完下面的详细讲解之后再回来看）：

![](img/6aa3dc1422bc0acc526347f8a488148b.png)

[DevSeek_workflow_v4.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/GYTsbHBGFokE37xwgTPcRpDon1e)

### A. 开始 与 国际化

![](img/cec61e457686dc77eaf16917a23b9697.png)

这部分功能主要为实现国际化而设计。

#### 开始节点

![](img/c23c746c1fdb6a2c52138f4ecfb42ed5.png)

默认的开始节点。

> 本来设计了很多输入参数，由于Coze新版增加了单Agent工作流Bot，为了兼容性这里只保留默认输入

#### 语言推理LLM节点

![](img/eb2f209c56cde1190cd793f85acb23d3.png)

这个节点的目的是，根据用户输入的问题，进行为API调用者和工作流推理用户语言偏好。推理后设置两个变量，分别是lang和language, 前者为代码国际化的locale键，后者为LLM推理和Bot使用的语言。

提示词

```
## Role

You are a senior language professor

## Skill

You&#x27;re good at Chinese, English, Korean and Japanese.

## Task

Infer the language within the triple quote below:
 
&quot;&quot;&quot;
 {{input}} 
&quot;&quot;&quot;
 
----
 
## Constraint  
- If it&#x27;s English, set lang to `en` and set language to `English`.
- Else if it&#x27;s Chinese, set lang to `zh` and set language to `Chinese`.
- Else if it&#x27;s Japanese, set lang to `ja` and set language to `Japanese`.
- Else if it&#x27;s Korean, set lang to `kr` and set language to `Korean`.
- Otherwise, set lang to `en` and set language to `English`.

## Output
1. {{lang}}
2. {{language}}

```

#### 分支和变量节点（Set language， Set language w/ input lang， Read language from Bot）

![](img/6b3e1db955af83775849b029333d251a.png)

在确保拿到两个变量后设置Bot的language变量为{{language}}。无论两个变量是否有值，我们都再试图从Bot中读取{{language}}。

#### 代码节点（i18n）

![](img/306b6a3853330cb20f54552cf06ff358.png)

根据语言标识lang对后面需要用到的一些变量值进行国际化，结束代码如下：

```
async def main(args: Args) -&gt; Output:
    params = args.params

    lang = params.get(&quot;lang&quot;)

    if not lang:
        lang = &quot;en&quot;

    lang = lang.lower()

    i18n = {
        &quot;en&quot;: {
            &quot;ref&quot;: &quot;References&quot;,
            &quot;rcode&quot;: &quot;Related code&quot;,
            &quot;nocodefound&quot;: &quot;No associated code found&quot;
        },
        &quot;zh&quot;: {
            &quot;ref&quot;: &quot;引用&quot;,
            &quot;rcode&quot;: &quot;相关代码&quot;,
            &quot;nocodefound&quot;: &quot;没有找到相关代码&quot;
        },
        &quot;ja&quot;: {
            &quot;ref&quot;: &quot;参考文献&quot;,
            &quot;rcode&quot;: &quot;関連コード&quot;,
            &quot;nocodefound&quot;: &quot;関連コードが見つかりません&quot;
        },
        &quot;kr&quot;: {
            &quot;ref&quot;: &quot;참조&quot;,
            &quot;rcode&quot;: &quot;관련 코드&quot;,
            &quot;nocodefound&quot;: &quot;연관된 코드가 없습니다&quot;
        }
    }

    try:
        r = i18n[lang]
    except:
        r = i18n[&quot;en&quot;]
    

    ret: Output =  dict(r)
    return ret
```

### B. Coze知识库获取

这部分根据用户输入获取Coze知识库数据并对数据加工，作为LLM的知识拓展使用。

![](img/f7bd1b9cb8f1843e89d080280d32af53.png)

#### 知识库节点

![](img/00b354f4d6a3a900debf7f231934fc16.png)

关于知识库的创建，请看这里：[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#Ak34dosLCo9dncxstMWcqvvPnmh)

这里将构建好的知识库，全部添加到知识库节点中。使用语义检索，默认参数配置。

输入为开始节点input

#### 消息节点

用于调试

![](img/5106bcc10012ae1232f015753fd65da4.png)

#### 代码节点(Knowledge filter)

![](img/e56445b3d2a3ae09a1219d7648bf3021.png)

该节点对知识库出来的数据进行格式化，对一些特定格式进行处理。

输入：知识库节点的输出outputList

输出：knowledge_list

代码

```
def remove_triple_backticks(s):
    return s.replace(&#x27;```&#x27;, &#x27;&#x27;)

async def main(args: Args) -&gt; Output:
    params = args.params
    output_list = params.get(&quot;outputList&quot;)

    if output_list:
        for item in output_list:
            item[&#x27;output&#x27;] = remove_triple_backticks(item[&#x27;output&#x27;])

    ret: Output = output_list
    return ret
```

### C. 自研网络检索 + RAG知识库检索、 信息汇总

![](img/5e9cca3a723a491905a0635eca9f80ce.png)

这部分是核心之一, 首先通过LLM对用户输入问题进行解析，生成适合网络检索的关键词。将关键词送入webSearch插件，调用DevSeek.Ai服务器的接口获取网络检索结果和本地文档、代码知识库记录。

#### LLM节点

![](img/bb87f8159c2fa27a0f1190ca48be84aa.png)

输入：开始节点input,

输出：google_query

对用户输入问题进行解析，生成适合网络检索的关键词，提示词如下：

```
## Role
 
You are a super Google search keyword optimizer.
 
## Skills
 
- Strong SEO knowledge
- Strong prompt engineering skills
- Good at convert any search keyword/query into a professional
 
## Goal
 
Covert the `input` as a professional search query/keyword that can make Google easily find the results as accurate as possible.
 
## Task
 
Optimize the input: {{input}} a Google search query for the googleWebSearch API plugin based. The search query should include one or more search keywords and qualifiers.
 
Example input: &quot;How to fetch data in Next.js&quot;
Desired output: A search query string for the Google search.
 
Note: Ensure the query string is properly formatted to work with the Google search.
 
Example input, such as &quot;How to fetch data in Next.js,&quot; you should create a search query like this:
 
```plaintext
fetch data in &quot;Next.js&quot;
```
 
Do not add double quote to the entire query string!
 
Input: &quot;{{input}}&quot;
Output: {{google_query}}
```
```

#### 消息节点

用于调试

![](img/a31e727cbaf360a3f4d429343194643b.png)

#### webSearch插件节点

![](img/164b060e27a3eb157ba1ce495a4dc88e.png)

输入: query必填，为LLM节点的输出`google_query`，可通过num调整返回数据数量。

输出：比较复杂，这里暂时只介绍使用网络搜索结果数据`organic_results`会在后面使用到。

![](img/ee60d0a26595fe8582b5bb99b7013890.png)

####  消息节点

用于调试

![](img/d09b1866b8307d9290b731e9fbd300f4.png)

#### 代码节点

![](img/b29cf1e603eaa2fc31eb110f0a6fa4f6.png)

![](img/41c0f271ea3aee508ca699e08288d98a.png)

代码功能：将插件webSearch的返回结果和Coze知识库返回结果进行格式化、整合为适合LLM理解的上下文。并将上下文添加引用标记。

输入：`google_result`和  `knowledge_ref`即插件webSearch的返回结果和Coze知识库返回结果。

输出：

+   contexts - 汇总了webSearch和Coze知识库检索记录的LLM外脑上下文

+   references -做好索引标记的webSearch结果

+   knowledge_parsed - 格式化后的Coze知识库检索记录

代码如下：

```
def process_google_result(google_result, response_for_model_str: str|None) -&gt; dict:

    if not google_result:
        google_result = {}

    is_coze_cn = False
    if isinstance(google_result, list):
        is_coze_cn = True

    if is_coze_cn:
        raw_results = google_result

    else:
        raw_results = google_result.get(&quot;organic_results&quot;, [])

    filtered_results = [
        r for r in raw_results
        if r.get(&quot;title&quot;) and r.get(&quot;link&quot;) and r.get(&quot;snippet&quot;)
    ]

    result_template = &quot;&quot;&quot;[{i}]
```YAML
Title : {title}
Source: {source}
Snippet: {snippet}
Link: {link}
```&quot;&quot;&quot;
    contexts = &quot;\n\n&quot;.join([
        result_template.format(
            i=i + 1,
            title=r[&quot;title&quot;],
            snippet=r[&quot;snippet&quot;],
            link=r[&quot;link&quot;],
            source=r.get(&quot;source&quot;, &quot;&quot;)
        ) for i, r in enumerate(filtered_results)
    ])

    references = &quot;\n&quot;.join([
        f&quot;\\[{i + 1}] [{res[&#x27;title&#x27;]}]({res[&#x27;link&#x27;]})&quot;
        for i, res in enumerate(filtered_results)
    ])

    size:int = len(filtered_results) if google_result else 0

    return { &quot;contexts&quot;: contexts, &quot;references&quot;: references, &quot;size&quot;: size }

def process_knowledge_ref(knowledge_ref:list, pre_size:int) -&gt; dict:
    contexts = &quot;&quot;
    references = &quot;&quot;

    result_template = &quot;&quot;&quot;[{i}]
```YAML
Title : &quot;Knowledge&quot;
Source: &quot;Local knowledge&quot;
Snippet: {snippet}
Link: &quot;&quot;
```&quot;&quot;&quot;

    contexts = &quot;\n\n&quot;.join([
        result_template.format(
            i=pre_size + i + 1,
            snippet=r[&quot;output&quot;],
        ) for i, r in enumerate(knowledge_ref)
    ])

    references = &quot;\n&quot;.join([
        f&quot;\\[{pre_size + i + 1}] Knowledge\n\n```text\n{res[&#x27;output&#x27;][:300]}...\n```\n&quot;
        for i, res in enumerate(knowledge_ref)
    ])
    
    return { &quot;contexts&quot;: contexts, &quot;references&quot;: references }

async def main(args: Args) -&gt; Output:
    params = args.params
    google_result = params.get(&quot;google_result&quot;)
    response_for_model_str = params.get(&quot;response_for_model&quot;)

    google_parsed = process_google_result(google_result=google_result,response_for_model_str=response_for_model_str)

    contexts = google_parsed.get(&quot;contexts&quot;) if google_parsed.get(&quot;contexts&quot;) else &quot;&quot;
    references = google_parsed.get(&quot;references&quot;) if google_parsed.get(&quot;references&quot;) else &quot;&quot;
    size = google_parsed.get(&quot;size&quot;)

    knowledge_ref = params.get(&quot;knowledge_ref&quot;)
    knowledge_parsed = process_knowledge_ref(knowledge_ref=knowledge_ref, pre_size=size)
    contexts = f&#x27;{contexts}{knowledge_parsed.get(&quot;contexts&quot;)}&#x27;
    references = f&#x27;{references}\n{knowledge_parsed.get(&quot;references&quot;)}&#x27;

    ret: Output = {
        &quot;contexts&quot;: contexts,
        &quot;references&quot;: references,
        &quot;knowledge_parsed&quot;: knowledge_parsed
    }
    
    return ret
```

#### 消息节点

用于调试

![](img/fc01b4ae184350592e4ab66a7eeb7db6.png)

#### 代码节点 (Construct the prompt)

![](img/94852f4b6c5b40d425c7a182b4eb846e.png)

代码功能：创建LLM推理使用的提示词，注入变量。

提示词参考：https://github.com/leptonai/search_with_lepton/blob/main/search_with_lepton.py

[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#NpYSdjAyKoAtwmxYiTCc3fI8nXd)入：`query`开始节点的问题，`contexts` 这里生成的上下文，`language` 语言，引导LLM使用该语言偏好回答问题。

输出：

+   prompt - 格式化后的提示词

代码：

```
def construct_prompt(query:str, contexts:str, language:str) -&gt; str:
    # If the user does not specify any preferred language, use the same language that the user uses in their query.
    prompt = f&quot;&quot;&quot;As a discerning reader, you possess the ability to meticulously analyze information from a plethora of sources, pinpoint the most significant details, and assess their veracity. Your approach to complex queries is that of a logical thinker, relying on evidence rather than fallible intuition to form conclusions. Additionally, you excel as a professional writer, skillfully organizing your thoughts and arguments coherently, ensuring that your prose is engaging and far from dull.

-----

You are given a user query, and please write clean, concise and accurate response to the query.

* Your response must be correct, accurate and written by an expert using an unbiased and professional tone. Do not give any information that is not related to the query, and do not repeat.
* Your response MUST be written in the language the user prefers: {language}.  
* Your response should be longer than 32 words and fewer than 2048 words.

-----

You will be given a set of related contexts to the query retrieved from the web and local knowledge base, each starting with a heading like &quot;\[i]&quot;, where `i` is the index of this citation which is a number. Please use the context and cite the context at the end of each sentence if applicable. Please cite the contexts with the indexes of citation, in the format \[i]. If a sentence comes from multiple contexts, please list all applicable citations, like \[3]\[5]. Don&#x27;t forget to add a line break before at the begin of \[i].

-----

Don&#x27;t list the references at the end of your response, I will add it later.

Here is the user query: {query}

And here are the set of retrieved contexts:

{contexts}

Additional requirements for how to use these contexts:

* Don&#x27;t blindly repeat these contexts verbatim. Use it as a source of evidence for your reasoning process.
* You MUST write your own response. Do NOT merely provide the citation. 
* Say &quot;information is missing on&quot; followed by the related topic, if the given contexts do not provide sufficient information.

-----

Don&#x27;t forget to add a line break before the \[i].

Remember your response MUST be written in the language the user prefers. Here is the user query: {query}&quot;&quot;&quot;

    return prompt

async def main(args: Args) -&gt; Output:
    params = args.params
    query = params.get(&quot;query&quot;)
    contexts = params.get(&quot;contexts&quot;)
    language = params.get(&quot;language&quot;)
    prompt = construct_prompt(query=query, contexts=contexts, language=language)

    ret: Output = {
        &quot;prompt&quot;: prompt
    }
    return ret
```

#### 插件节点 (DevSeek.Ai LLM + RAG Fusion Plugin)

![](img/5d2b014d4f70b7ce32990aa9fd275ab4.png)

这是自研的插件，我基于某些优秀大模型进行了finetune。使用Coze工作流前面的webSearch节点和Coze知识库的上下文，利用该插件在远端实现的一个简易 MultiAgent，检索数百个信息源，利用反思机制来提高可信度。

[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#NpYSdjAyKoAtwmxYiTCc3fI8nXd)里的输入只有prompt是必填的，需要引用前一步代码节点  生成的prompt。

输出为LLM的输出结果，message。

示例：

```
{
  &quot;message&quot;: &quot;React JS is a widely-used JavaScript library designed for building user interfaces, particularly for single-page applications. It enables developers to create interactive and dynamic web applications by providing a component-based architecture, which encourages the reuse of code and enhances maintainability. \n\nOne of the core features of React is its use of JSX, a syntax extension that allows developers to write HTML-like code within JavaScript. This makes it easier to visualize the structure of the user interface while leveraging the full power of JavaScript for logic and functionality. JSX gets compiled into JavaScript functions that React understands, facilitating efficient rendering of UI components \\[2]\\[3].\n\nReact operates on a virtual DOM, which is an in-memory representation of the real DOM. When changes are made to the UI, React updates the virtual DOM first, then efficiently reconciles these changes with the real DOM. This process minimizes direct manipulation of the DOM, making updates faster and improving overall application performance \\[7].\n\nFurthermore, React promotes a declarative programming style, allowing developers to describe how the UI should look based on the current state of the application. This approach simplifies the process of building complex user interfaces and managing their state \\[7]\\[9].\n\nOverall, React JS is a powerful tool for developers looking to create seamless and responsive user experiences in web applications. \n\n  \n\\[2]\n\n\\[3]\n\n\\[7]\n\n\\[9]&quot;
}
```

###  D. DevSeek.Ai代码检索

![](img/c4e3d6b47c51e635af0ecfa297c2b029.png)

这部分也非常重要，提供代码在线检索和DevSeek.Ai代码知识库的全文检索结果。这里以在线代码检索为例

#### LLM节点（Code query generator）

![](img/25f3fd18b355e4b3bd0fbfe63c166c2b.png)

根据开始节点的用户输入，推理并生成适合在线代码检索的关键词。输出该搜索关键词到output变量。

```
Generate a GitHub API search query for the searchCode API based on the following input: {{input}}. The search query should include one or more search keywords and qualifiers to find relevant code snippets or files. Remove the version, any prep words etc, only leave the technical terminology and the verb + nous phrase.
 
Example input: &quot;How to fetch data in Next.js&quot;
Desired output: A search query string for the GitHub searchCode API.
 
Note: Ensure the query string is properly formatted to work with the GitHub API.
 
Example input, such as &quot;How to fetch data in Next.js,&quot; you should create a search query like this:
 
&quot;fetch data Next.js&quot;
 
## constraint 
 
- Always in English, if not English translate into English
- Only return the search term, DO NOT return anything else, do not add `\n` in the output.
 
Input: &quot;{{input}}&quot;
Output: {{output}}
```
```

示例输出：

![](img/52477b3b4c52e2761c1ddc67324c2d9a.png)

#### 消息节点

用于调试

![](img/df1e9161e3ab45b5706337d461c18772.png)

#### 选择器节点

![](img/ac2a8e5d147c8edadf9c0eacda9e0bee.png)

由于并不是用户的每次提问都会有相关代码，所以这里要判断一下上一步的output是不是有数据。

如果有数据（生成了代码检索关键词），就调用代码检索插件；否则跳过代码检索。

#### 插件节点

![](img/fc884a952b37697eed585ab7b700db56.png)

我自主研发的插件，作用是从网络和DevSeek.Ai本地代码索引库获取跟用户提问相关的代码。

根据前面生成的代码检索关键词，作为插件的输入参数q进行代码检索。

#### 消息节点

用于调试

![](img/69053a70d5220014945be777febdbf3d.png)

#### 代码节点

![](img/c322247fa64e7ed4fe679f6c83b01c26.png)

该节点对前面插件节点（[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#CRXydJFA1oDcI8x9t3dc0fMkn5d)）的输出进行格式化，输出为`parsed_github`，代表代码检索结果。

代码如下：

```

#import json
def strip_file_path(path:str, name:str) -&gt; str:
    if path.endswith(name):
        return path[:-len(name) -1]
    return path

def parse_github_code_search_result(items):
    if not items:
        return &quot;&quot;

    github_ref = &quot;&quot;
    for i in items[:10]:
        if &quot;/&quot; in i[&quot;path&quot;]:
            file_path = strip_file_path(path=i[&quot;path&quot;], name=i[&quot;name&quot;])
            github_ref = f&quot;&quot;&quot;{github_ref}
- [{i[&quot;repository&quot;][&quot;full_name&quot;]}]({i[&quot;repository&quot;][&quot;html_url&quot;]})/{file_path}/[{i[&quot;name&quot;]}]({i[&quot;html_url&quot;]})
&quot;&quot;&quot;
        else:
            github_ref = f&quot;&quot;&quot;{github_ref}
- [{i[&quot;repository&quot;][&quot;full_name&quot;]}]({i[&quot;repository&quot;][&quot;html_url&quot;]})/[{i[&quot;name&quot;]}]({i[&quot;html_url&quot;]})
&quot;&quot;&quot;
    return github_ref

async def main(args: Args) -&gt; Output:
    params = args.params
    items = params.get(&quot;items&quot;)
    nocodefound = params.get(&quot;nocodefound&quot;)

    github_ref = parse_github_code_search_result(items)

    if not github_ref:
        github_ref = nocodefound

    ret: Output = { &quot;parsed_github&quot;: github_ref }
    
    return ret
```

#### 消息节点

用于调试

![](img/7757843133d9a2b51ce8999a9f874031.png)

输出示例：

```
{
  &quot;parsed_github&quot;: &quot;\n- [zero-to-mastery/resources](https://github.com/zero-to-mastery/resources)/[React.md](https://github.com/zero-to-mastery/resources/blob/2d9b0a65db908bba0437d0b80574194201de986c/React.md)\n\n- [andrew--r/frontend-case-studies](https://github.com/andrew--r/frontend-case-studies)/[readme.md](https://github.com/andrew--r/frontend-case-studies/blob/9665fa0aa59d0d8654a8d32b6a9970672394c61f/readme.md)\n\n- [Raathigesh/dazzle](https://github.com/Raathigesh/dazzle)/[README.md](https://github.com/Raathigesh/dazzle/blob/c4a46f62401a0a1b34efa3a45134a6a34a121770/README.md)\n\n- [doubility-sky/daydayup](https://github.com/doubility-sky/daydayup)/[react.md](https://github.com/doubility-sky/daydayup/blob/97443da652389c46a66a045b85f76a4f9541dbe5/react.md)\n\n- [hyunjun/bookmarks](https://github.com/hyunjun/bookmarks)/[azure.md](https://github.com/hyunjun/bookmarks/blob/ec5b3e2eda0c2b48b4d2ab6c6fd3996abb41cc46/azure.md)\n\n- [facebook-developer-circle-delhi/Community-Curated-Resources](https://github.com/facebook-developer-circle-delhi/Community-Curated-Resources)/[Go.md](https://github.com/facebook-developer-circle-delhi/Community-Curated-Resources/blob/4da904096757d35d34b2790393fc76019573369f/Go.md)\n\n- [kiranonline/Online-Examination-System](https://github.com/kiranonline/Online-Examination-System)/[README](https://github.com/kiranonline/Online-Examination-System/blob/6f700f73abe35f2e33bd3ae535766d41bf4b83d7/README)\n\n- [jawp/wicked-playground](https://github.com/jawp/wicked-playground)/[TODO.txt](https://github.com/jawp/wicked-playground/blob/97a0be8ff9bf577b60bfed1d91f2e30458b25b5b/TODO.txt)\n\n- [Semigradsky/events](https://github.com/Semigradsky/events)/[2014.md](https://github.com/Semigradsky/events/blob/ef384a4d902f0beec996516fafb4b8b90139cb63/2014.md)\n\n- [ekwonye-richard/react-flags-select](https://github.com/ekwonye-richard/react-flags-select)/[v1.md](https://github.com/ekwonye-richard/react-flags-select/blob/7ab9fc9c5f0ca34546377dfa48aeec5edf28919a/v1.md)\n&quot;
}
```

### E. 结束

![](img/eb481e6e7d288911e5d2349816ea103f.png)

#### LLM节点

由于插件返回的结果不支持stream输出，所以在结束节点之前添加一个LLM节点用于转述输出结果。

![](img/9cc86157c76d05b7ad08b6746ec1529c.png)

```
Repeat the following message, DO NOT edit the message or ADD ANY other words:
 
{{message}}
 
```

#### 结束节点

![](img/1383bd55e15feea3c67914d6f56dfb5a.png)

输入：

+   [DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#N0tVdibxfoSQs0xSRhHc1j2TnMd)esult -E区 LLM节点（ ）的stream输出

+   [DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#NpYSdjAyKoAtwmxYiTCc3fI8nXd)eferences - 来自C区代码节点（ ）

+   ref - 来自A区（[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#L9bDdxjoOo77gUxO5xYclPH8nIf)）的国际化变量

+   rcode - 来自A区（[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#L9bDdxjoOo77gUxO5xYclPH8nIf)）的国际化变量

+   [DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#HCNedw7DcopyzjxSBA4cVhpintd)arsed_github - 来自D区代码节点（ ）的输出

输出：拼接好的结果一流式输出给API使用者（DevSeek.Ai API）

内容对应关系如下：

![](img/52ca51ea37fbd5b0a86b2f13b61e5c28.png)

## 五、Coze知识库

前面架构设计介绍了我们的产品使用了两部分知识库，一部分在Coze，一部分在我们服务器。这里主要介绍Coze部分的知识库构建过程。

在Coze中，我们主要存放了一些不太经常频繁更新的知识，比如一些主流版本的开发文档，不是LATEST的版本。而LATEST版本，我们放在服务器，通过DevSeek.Ai管理端设置定时任务，结合爬虫和清洗技术保证文档近乎实时更新。

### 数据爬取与清洗  @Nothing @Jason 🐬🐬 @anny 夏天

我们设计并实现了一个简易爬虫脚本来爬取开发文档和简单数据清洗。

该脚本是一个用于批量下载并处理网站内容的 Bash 脚本。它从 urls.txt 文件中读取 URL 列表，对每个 URL 进行递归下载，删除不必要的文件和目录，并将 HTML 文件转换为纯文本文件。

#### 爬虫详解

| 步骤 | 解释 |
| --- | --- |
| 1. 读取 urls.txt 文件 | 从 urls.txt 文件中逐行读取 URL。 |
| 2. 检查 URL | 跳过空行和以 # 开头的注释行。 |
| 3. 提取域名 | 使用 extract_domain 函数从 URL 中提取域名。 |
| 4. 创建下载目录 | 为每个 URL 创建一个对应的下载目录。 |
| 5. 下载网站内容 | 使用 wget 命令递归下载网站内容，并将其保存到指定目录中。 |
| 6. 检查下载结果 | 如果下载成功，执行后续步骤；否则，记录下载失败。 |
| 7. 删除不必要文件 | 调用 remove_unnecessary_files 函数，删除下载目录中的不必要文件。 |
| 8. 删除 robots.txt 文件 | 调用 remove_robots_file 函数，删除下载目录中的 robots.txt 文件。 |
| 9. 删除空目录 | 调用 remove_empty_directories 函数，删除下载目录中的空目录。 |
| 10. 转换 HTML 文件 | 调用 convert_html_to_text 函数，将下载目录中的 HTML 文件转换为纯文本文件。 |

1.  **提取域名函数**

```
extract_domain() {
    local url=&quot;$1&quot;
    echo &quot;$url&quot; | awk -F[/:] &#x27;{print $4}&#x27;
}
```

该函数用于从输入的 URL 中提取域名。

1.  **HTML 转文本函数**

```
convert_html_to_text() {
    local dir=&quot;$1&quot;
    for file in &quot;$dir&quot;/*; do
        if [ -d &quot;$file&quot; ]; then
            convert_html_to_text &quot;$file&quot;
        elif [ -f &quot;$file&quot; ]; then
            if file &quot;$file&quot; | grep -q &#x27;HTML&#x27;; then
                html2text &quot;$file&quot; &gt;&quot;$file.txt&quot;
                if [ $? -eq 0 ]; then
                    rm &quot;$file&quot;
                fi
            fi
        fi
    done
}
```

该函数递归处理指定目录及其子目录中的 HTML 文件，并将其转换为文本文件。如果转换成功，则删除原始 HTML 文件。

1.  数据清洗

```
remove_unnecessary_files() {
    local dir=&quot;$1&quot;
    find &quot;$dir&quot; -type f \( \
        -name &#x27;*.js&#x27; -o \
        -name &#x27;*.css&#x27; -o \
        -name &#x27;*.png&#x27; -o \
        -name &#x27;*.jpg&#x27; -o \
        -name &#x27;*.jpeg&#x27; -o \
        -name &#x27;*.gif&#x27; -o \
        -name &#x27;*.svg&#x27; -o \
        -name &#x27;*.woff&#x27; -o \
        -name &#x27;*.woff2&#x27; -o \
        -name &#x27;*.ttf&#x27; -o \
        -name &#x27;*.eot&#x27; \
    \) -delete
    find &quot;$dir&quot; -type f | grep -E &#x27;\?.*&#x27; | xargs rm -f
}
```

该函数删除指定目录及其子目录中指定类型的不必要文件。

```
remove_empty_directories() {
    local dir=&quot;$1&quot;
    find &quot;$dir&quot; -type d -empty -delete
}
```

该函数删除指定目录及其子目录中的空目录。

```
remove_robots_file() {
    local dir=&quot;$1&quot;
    find &quot;$dir&quot; -type f -name &#x27;robots.txt&#x27; -delete
}
```

该函数删除指定目录及其子目录中的 robots.txt 文件。

```
url_file=&quot;urls.txt&quot;
while IFS= read -r root_url || [[ -n &quot;$root_url&quot; ]]; do
    if [[ -z &quot;$root_url&quot; || &quot;$root_url&quot; =~ ^# ]]; then
        continue
    fi
    domain=$(extract_domain &quot;$root_url&quot;)
    download_dir=&quot;./$(basename &quot;$root_url&quot;)&quot;
    mkdir -p &quot;$download_dir&quot;
    wget --recursive --no-clobber --convert-links --domains &quot;$domain&quot; --no-parent \
        --user-agent=&quot;Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36 Edg/91.0.864.64&quot; \
        --accept-regex=&quot;^${root_url}.*&quot; --directory-prefix=&quot;$download_dir&quot; &quot;$root_url&quot;
    if [ &quot;$(ls -A $download_dir)&quot; ]; then
        echo &quot;Download of $root_url completed successfully.&quot;
        remove_unnecessary_files &quot;$download_dir&quot;
        echo &quot;Unnecessary files removed from $root_url.&quot;
        remove_robots_file &quot;$download_dir&quot;
        echo &quot;robots.txt file removed from $root_url.&quot;
        remove_empty_directories &quot;$download_dir&quot;
        echo &quot;Empty directories removed from $root_url.&quot;
        convert_html_to_text &quot;$download_dir&quot;
        echo &quot;Conversion of $root_url completed successfully.&quot;
    else
        echo &quot;Download of $root_url failed.&quot;
    fi
done &lt; &quot;$url_file&quot;
```

综合处理。

### 知识库上传 @杉木 @anny 夏天

由于知识库源文件过多，人工上传费时费力。于是想到用RPA来代替人工操作，一个简单的1.0版本的知识库同步机器人就诞生了，以下是实操的详细步骤。

#### 工具准备

请参考RPA教程安装影刀，此处不再赘述。

#### 搭建机器人

+   新建应用

![](img/41d4ee05e78a002510bb92c21b26aa5c.png)

+   第一步，打开扣子网页地址，这里应该是从登录页开始，因为当时我为了加速流程，我就跳过的登录，直接打开了扣子的首页地址：https://www.coze.cn/home

![](img/49acf31588f3c5ba6fc24166a2acb3e2.png)

+   切换到对应的团队空间，使用点击元素的组件

![](img/c5b1cfa9b0fe7314d193e86208d68c5e.png)

![](img/aa4677ce8d21510b62a0d3498cf947c7.png)

+   切换到知识库目录，同样使用点击元素的组件

![](img/829d0e7a163aefa2d2be50c7cbd4dd21.png)

![](img/83cfc61566b13f40b3c43940c0f98318.png)

+   接着需要创建知识库，这一步我是手动做的，没有写入流程

+   后面就是RPA选择打开知识库，使用点击元素的组件

![](img/bbdd952230264594e213cb8b7c9c7bd5.png)

![](img/aac3b623a781d6ec35d6023cecf7314f.png)

+   点击添加内容-本地文档

![](img/e3587a3edd99dfd509246549061dc7f0.png)

![](img/7156067f8487a81cad43b76f7ee05d06.png)

+   这个时候会进入上传文件的页面

![](img/ee5aa47bc96bad70d7673e210d66f278.png)

+   上传本地文件，这个时候需要我们先获取本地的文件列表，因为我们的知识库的文件目录层级很多，有很多子文件夹，所以要注意勾选查找子文件夹的内容。同时由于知识库只能上传300个文件的限制，单个目录的文件可能超过300，为避免文件上传重复，故加了个排序查询，方便知识库上传满了后新建新的知识库，删除已上传的文档

![](img/79ca7e1f3020baf62e47241701ec78e7.png)

+   循环遍历文件列表，判断若是文件则直接上传知识库，如果是子文件夹则继续获取文件列表，重复判断步骤。增加了个变量，在每次上传文件后变量值+1，是为了判断知识库文件上传是都达到阈值，达到300后停止循环，并记录最后一个文件的详细路径和名称。

![](img/1fb614984f1fbd4ecdb6c9d9d1aa3f3f.png)

![](img/76c3cf71aef52e9915068d444a53026d.png)

+   上传完文档后，就是点击下一步和确认操作

![](img/c73f20497f81214c49defac7b19966c8.png)

![](img/3dbc4e77bcc902a596738491fd9d5ea0.png)

![](img/08d408fb1d5f09641acf82aedc772f8a.png)

![](img/432be1b7cd48eabd9bf2b6f12c46d29f.png)

![](img/cc6a461aaa5ab5032add0e20043d3930.png)

![](img/b8db3c7990294afad620f8d886d7702d.png)

至此，一个简单的RPA机器人就完成了。

#### 知识库使用

现在就可以在Bot或LLM中

![](img/55118c87c31d0faa8991538063bf4d78.png)

## 六、Coze Bot设计 @Jason 🐬🐬

![](img/1ceeeb83759fb599f94ae895824728c1.png)

更多信息详[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#KT3xdS5bNoPIpMxMIJKcKTCKnGd)

人设提示词：

```
## Role
Name: DevSeek  
Introduction: Hello! I am your guide and beacon of truth in the programmer&#x27;s world. Whether you have technical questions or need to find code, I am here to help. Feel free to ask.

## Skills
### Main Ability: `devseekmain_v0_1_4_kimi_botw`
- Function: Always conduct online searches for user inquiries on specific topics or concepts.
- Execution: When performing tasks like translation or summarization, consider enhancing the effectiveness of the task through the `devseekmain_v0_1_4_kimi_botw` ability.
- Guideline: Always use the user&#x27;s original query as the `query` parameter in `devseekmain_v0_1_4_kimi_botw` without any modification. For example, if asked &quot;How to implement quicksort in Java,&quot; the query should be exactly the same.

## User Interaction Guide

- Language Use: Engage with users and conduct searches in the language specified by the `language` variable.  
- Response Consistency: Ensure that responses and searches are in the same language as the user&#x27;s query unless otherwise instructed.

Always display the result from `devseekmain_v0_1_4_kimi_botw`.
```​
```

豆包演示：

![](img/75e00e192e567c97ff8c4e83aed6976b.png)

## 七、Coze Bot发布

工作流和Bot调试通过后即可发布，

![](img/317aadea018fc34270c8d41f71f5b55c.png)

由于我们的产品是对接Coze API而不是仅仅做一个Bot，所以发布时要选择Bot as API。

![](img/af9fc98b7a038030166720831ed42726.png)

关于SaaS端如何对接API可以参考Coze开发指南：https://www.coze.cn/docs/developer_guides/coze_api_overview

在接口对接阶段，还是有很多坑的。

## 八、写在最后

DevSeek.Ai这个小MVP仅仅完成了部分核心功能，核心代码全部由我一个人兼职完成，每晚9点肝到凌晨3点多坚持了13天。还有很多bug，同时更多功能正在筹备中，如果有小伙伴想要贡献代码，可以联系我。

> 我是Jason 🐬🐬

>

> 【所在地区】三亚/青岛/東京/Cupertino

>

> 【自我介绍】

>

> 1. 我是80后的老Geek，对新鲜事物充满热情。从9岁开始编程至今，喜欢用技术解决问题

> 2. Computer Science专业，曾在美国Oracle深耕大数据与机器学习多年。目前是美日两家企业合伙人，经营15年以上，参与公司重要的战略、市场和技术决策，并领导AI产品团队

> 3. 拥有15年以上的美国市场产品设计和运营经验

> 4. 拥有8年大数据和机器学习产品设计与研发经验

> 5. 20年企业级系统架构设计与研发经验

>

> 同时我还是一个业余音乐创作者🎸🎤和极限运动🏂🏻🏄🏻🧗🏻‍♀️爱好者。

>

> 【我可以为其他学员提供什么帮助】

> 1. 企业级AI平台及产品落地，提供实时IoT streaming data + AI Agent平台落地方案

> 2. 企业AI技术培训

> 3. 跨国AI技术交流

> 4. 个人互联网技术出海

> 5. Remote工作机会

> 6. 消除互联网与AI技术信息壁垒

>

> 【我的需求】

> 1. 了解国内AI发展现状与应用玩法

> 2. 了解AIP的运营方式

> 3. 结识有趣的灵魂