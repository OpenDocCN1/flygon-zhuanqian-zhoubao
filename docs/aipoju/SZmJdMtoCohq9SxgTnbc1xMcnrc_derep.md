# 开发者必看！DevSeek.Ai 精准 AI 编程搜索引擎正式发布

> 信息源：https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc  
> 内容出品人：Jason 🐬🐬、杉木、Nothing、anny 夏天、小慧  
> 出品机构：PROMETEX AI LLC  
> 发布日期：2024 年 08 月 1 日  
> 手册说明：本文完整展示 DevSeek.Ai Coze Bot 从零搭建到上线的全过程  

## 开篇寄语

大家好，我是 Jason 🐬🐬，计算机科学专业出身，海外归来的技术资深人士，曾在硅谷科技公司任职多年，联合创立过两家海外企业，长期专注全球企业级 AI 应用与 B 端智能体平台的落地实践。

2024 年 7 月，我参与了 AI 破局第二期智能体行动营。接下来为大家分享我们团队在行动营期间完成的参赛作品：

✨DevSeek.Ai

# 🔗 产品体验链接：https://17ai8.top

话不多说，先来看演示（建议选择原画 📺 并佩戴耳机🎧）：

![](img/c469068bd0ab37d63d967cf6a2b8b009.png)

[devseek_demo_v3.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ROMqbFX6Boa30jx26hdczZ7Qndh)

## 零、Bot 简介

| 字段 | 详情 |
|------|------|
| 名称 | DevSeek.Ai |
| Bot 链接 | https://www.coze.cn/space/7384306321274912804/bot/7398128562693439523 |
| 工作流链接 | https://www.coze.cn/work_flow?space_id=7384306321274912804&amp;workflow_id=7398131460617568265 |
| MVP 链接 | https://17ai8.org |
| 成员列表 |  |
| 任务分工 | 队长：Jason 🐬🐬 |
| 产品定位 | 一款面向程序员的智能检索工具，核心目标是帮助开发者找到靠谱的编程答案。即便现在有 ChatGPT 之类的通用人工智能，偶然仍会产生错误或不够精确的代码。 |
| Logo | ![](img/122de71fe5525420d3fe2c59649c737e.png) |
| 开场白 | 嘿，朋友！👋🏻 |
| 预设问题 | DDOS 攻击原理是什么？ |
| 背景图 | ![](img/05669f27213a27dc112fc30ba0ba9d31.png) |

![](img/b1e0ebc2fe81884be2c5b6d6eee0b4b5.png)

### 核心团队成员

**Jason 🐬🐬**

CS 专业，海归老 Geek，曾在美国硅谷工作多年。两家海外公司合伙人，专注全球企业级 AI 应用和 B 端智能体平台落地。

![](img/2cf2c9a30c952895cfefeb86e17fe170.png)

**杉木**

新时代打工程序员，破局潜水爱好者&多次优秀志愿者，目前正在积极探索 AI 智能体

![](img/189f97377d254858ed355b7380b0227f.png)

**Nothing**

物联网行业资深创业者，AI 破局俱乐部资深学员，致力于借助 AI 实现「一人事业」

![](img/89d28df71f3c90b14d07450419dd9504.png)

**anny 夏天**

生物医药大健康从业者，AI 破局俱乐部资深学员，坚定的科学与市场主义者，立志运用大模型工具加速大健康行业发展。

![](img/3abd69f2489d922852c6dae2cce015d6.png)

**小慧**

破局优秀志愿者

10 年程序员(全栈 php/JAVA) 定制小程序/网站/公众号

RPA 定制开发(小红书/微信公众号/头条/抖音)

---

## 一、DevSeek.AI 是什么？

![](img/96f3f72ed9abc8fd904a65f0b9458d91.png)

DevSeek 定位于开发者专用搜索工具，专攻程序员在寻找可靠代码答案时遭遇的各类难题。即便当前已有 ChatGPT 等方案，仍有可能输出错误或不够精确的代码。

构思起源：

大模型普及之前，程序员编写代码时几乎必须依赖 Stackoverflow、Google 以及各式 API 文档。绝大多数开发者很难高效完成日常开发任务，并且需要频繁在不同情境间切换，十分繁琐。即便从 Stackoverflow 或 CSDN 等渠道检索到相关素材，也常常不完全契合具体需求，需要反复修改与调试。

ChatGPT 出现之后，这一痛点获得了一定缓解。通过提示词工程，利用大语言模型已积累的数据集，可以得到相对精准的解决方案。然而，大模型本身存在局限：知识 cutoff（知识截止）问题，偶尔还会产生“幻觉”。为了从根本上解决这一难题，DevSeek 的构思应运而生。

DevSeek 的出现，让开发者拥有了一位强大的 AI 开发助手，唯一目标就是降本增效——这也正是 DevSeek 的设计初衷。

## 二、市场调研 & 需求分析 @Jason 🐬🐬

DevSeek 开发伊始，我们对公司研发部门不同背景的程序员进行了深度访谈，挖掘他们的需求与痛点。访谈揭示了一个共识：开发者对那些代码片段和解释不够精确的通用 AI 工具感到不满，渴望一个更可靠、更专注的解决方案。这也是我个人的切身感受。

或许有人会质疑：既然已经有 Devin 这样的智能体，还需要 DevSeek 吗？程序员还有必要存在吗？

尽管人工智能在编程领域取得了显著进步，但它仍无法完全取代程序员，原因如下：

1.  应对复杂问题与创造性抉择：编程远不止于撰写代码，它涵盖理解并解决复杂问题、进行需求分析、设计系统架构以及做出创造性决策。AI 在特定任务上表现优异，但面对复杂、开放的问题及需要创新思维的场景时，仍难以与人类相抗衡。

2.  适应需求变更与不确定性：软件开发常伴随频繁的需求变更和不确定性。程序员需要与客户及利益相关方沟通，理解并阐释需求。AI 对于这些不断变化且模糊的要求，适应能力有限。

3.  对业务上下文的理解：编程需要对业务逻辑和应用领域有深度认识。程序员不仅要编写符合技术规范的代码，还要保证代码符合业务需求。AI 在理解和运用这类上下文信息方面仍有所欠缺。

4.  代码调试与维护：代码调试与维护是编程中的关键环节。程序员需要诊断并修复代码错误、优化性能，并保持代码的可读性与可扩展性。尽管 AI 能够协助发现某些错误，但全面的调试与维护仍然离不开人工介入。

5.  伦理与合规议题：软件开发涉及众多道德与法律议题，例如隐私保护、安全性与数据合规等。程序员在开发过程中需考虑这些因素，并做出符合道德与法律的决策。AI 在这些方面的判断力和责任感远不及人类。

6.  团队协作：软件开发常是团队协作过程，涉及跨职能团队的沟通与合作。程序员需要与设计师、产品经理、测试人员等协作，共同完成项目。AI 无法替代这种人际间的互动与合作。

综上所述，当前的 AI 离 AGI 还有很长一段路要走，无法完全取代程序员。但结合智能体技术（例如 Coze），AI 完全可以成为高精度解答编程问题的智能助手。💻✨

## 三、DevSeek.Ai 的实现原理 @Jason 🐬🐬

### DevSeek 的服务形式

+   Web 端搜索引擎

+   我们马上会提供主流 IDE 的插件，让开发人员在熟悉的工作环境中使用 DevSeek.Ai

### 技术实现

DevSeek 依托 AI Agent 能力构建：

+   本地 RAG

+   知识库：索引必要的开发者文档等资料，解决 LLM 知识不足，未及时更新的问题

+   语义检索：理解人类语言，可以精准匹配知识库的内容

+   本地全文和语义检索代码库

+   自研技术实现 Github 代码索引

+   技术文档索引

+   Coze：借助 Coze 的知识库和工作流，实现核心推理逻辑

+   插件：自研多款插件拓展工作流能力

+   信息聚合：借助 LLM 的能力结合知识库给出整合后的回答，并给引用链接，参考文献等

+   其他 ：我们还实现了爬虫爬取开发文档用于本地知识库构建

### 架构

![](img/038f0413a87d648e49aed790ff857492.png)

上图是简化的系统架构设计，可以看到 Coze 工作流仅仅占到一小部分

## 四、Coze.cn 工作流搭建 @Jason 🐬🐬

### 总览

![](img/0b040d5d5b1fd088d57c1c7cf7771b8e.png)

工作流被我划分为五个模块，标号为 A、B、C、D、E；每个节点用 1 到 26 编号。即使看不清细节也没关系，下面我会逐一拆解。

视频介绍（建议看完下面的详细讲解之后再回来看）：

![](img/6aa3dc1422bc0acc526347f8a488148b.png)

[DevSeek_workflow_v4.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/GYTsbHBGFokE37xwgTPcRpDon1e)

### A. 开始 与 国际化

![](img/cec61e457686dc77eaf16917a23b9697.png)

这部分功能主要为实现国际化而设计。

#### 开始节点

![](img/c23c746c1fdb6a2c52138f4ecfb42ed5.png)

默认的开始节点。

本来设计了很多输入参数，由于 Coze 新版增加了单 Agent 工作流 Bot，为了兼容性这里只保留默认输入

#### 语言推理 LLM 节点

![](img/eb2f209c56cde1190cd793f85acb23d3.png)

这个节点的目的是，根据用户输入的问题，进行为 API 调用者和工作流推理用户语言偏好。推理后设置两个变量，分别是 lang 和 language，前者为代码国际化的 locale 键，后者为 LLM 推理和 Bot 使用的语言。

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

在确保拿到两个变量后设置 Bot 的 language 变量为 {{language}}。无论两个变量是否有值，我们都再试图从 Bot 中读取 {{language}}。

#### 代码节点（i18n）

![](img/306b6a3853330cb20f54552cf06ff358.png)

根据语言标识 lang 对后面需要用到的一些变量值进行国际化，结束代码如下：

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

### B. Coze 知识库获取

![](img/f7bd1b9cb8f1843e89d080280d32af53.png)

这部分根据用户输入获取 Coze 知识库数据并对数据加工，作为 LLM 的知识拓展使用。

#### 知识库节点

![](img/00b354f4d6a3a900debf7f231934fc16.png)

关于知识库的创建，请看这里：DevSeek.Ai 最懂程序员的智能体 (https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#Ak34dosLCo9dncxstMWcqvvPnmh)

这里将构建好的知识库，全部添加到知识库节点中。使用语义检索，默认参数配置。

输入为开始节点 input

#### 消息节点

![](img/5106bcc10012ae1232f015753fd65da4.png)

用于调试

#### 代码节点（Knowledge filter）

![](img/e56445b3d2a3ae09a1219d7648bf3021.png)

该节点对知识库出来的数据进行格式化，对一些特定格式进行处理。

输入：知识库节点的输出 outputList

输出：knowledge_list

代码

```
def remove_triple_backticks(s):
    return s.replace(&#x27;```', '')

async def main(args: Args) -> Output:

    params = args.params

    output_list = params.get("outputList")

    if output_list:

        for item in output_list:

            item['output'] = remove_triple_backticks(item['output'])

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

You are an expert Google search keyword optimizer.

## Skills

- Mastery of SEO knowledge  
- Mastery of prompt engineering skills

# Google 精准检索：把日常关键词转成专业查询

这个流程的核心在于，把用户随手输入的搜索词，重新包装成 Google 能更好识别的专业检索字符串，从而精准锁定目标信息。

## 把自然语言表达转化为检索指令

系统会接收用户提供的原始文本，生成适配 googleWebSearch 插件的 Google 检索语句。生成的查询字符串必须包含至少一个关键词，也可以按需添加限定条件。

假设用户输入「如何在 Next.js 中获取数据」，期望得到一段格式规范、可直接用于 Google 搜索的字符串。

```plaintext
fetch data in &quot;Next.js&quot;
```

注意：查询字符串整体不需要额外加双引号。

输入变量：`{{input}}`，输出变量：`{{google_query}}`。

```
```

#### 调试信息节点

![](img/a31e727cbaf360a3f4d429343194643b.png)

#### webSearch 插件节点

![](img/164b060e27a3eb157ba1ce495a4dc88e.png)

此节点需要填写 `query` 参数，取值来自上游 LLM 节点输出的 `google_query`；可通过 `num` 参数调整返回数据条数。返回结果结构比较复杂，这里先只介绍 `organic_results` 字段，后续步骤中会用到。

![](img/ee60d0a26595fe8582b5bb99b7013890.png)

#### 调试信息节点

![](img/d09b1866b8307d9290b731e9fbd300f4.png)

#### 代码节点

![](img/b29cf1e603eaa2fc31eb110f0a6fa4f6.png)

![](img/41c0f271ea3aee508ca699e08288d98a.png)

这段代码的作用是：把 webSearch 插件返回的结果与 Coze 知识库的检索记录进行格式化，整合成适合大模型理解的上下文，并给条目添加引用标记。

输入变量：
- `google_result`：webSearch 插件返回结果
- `knowledge_ref`：Coze 知识库返回结果

输出内容：
- `contexts`：融合网络搜索与本地知识库检索记录的 LLM 外脑上下文
- `references`：加好索引标记的 webSearch 结果
- `knowledge_parsed`：格式化后的 Coze 知识库检索记录

参考代码如下：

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
        f&quot;\\[{pre_size + i + 1}] Knowledge\n\n```text\n{res['output'][:300]}...\n```\n&quot;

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

#### 调试信息节点

![](img/fc01b4ae184350592e4ab66a7eeb7db6.png)

## 生成 LLM 推理所需的提示词

### 代码块（构建提示词）

![](img/94852f4b6c5b40d425c7a182b4eb846e.png)

此节点用于构建 LLM 推理所需的提示词，并注入相关变量。提示词参考实现：https://github.com/leptonai/search_with_lepton/blob/main/search_with_lepton.py

输入：
- `query`：起始节点的用户问题
- `contexts`：上一步生成的整合背景信息
- `language`：用户偏好的回答语言，模型将据此选用对应语言

输出：
- `prompt`：格式化完成的提示词

代码实现：

```

def construct_prompt(query:str, contexts:str, language:str) -> str:

    # If no preferred language is specified, fall back to the language used in the user's query.

    prompt = f"""You are an analytical reader who can carefully examine information from many sources, identify key details, and judge their truthfulness. You handle complex questions like a logical thinker, depending on evidence instead of shaky intuition to reach conclusions. You are also a skilled writer who organizes ideas and arguments clearly, making your writing interesting and never boring.

-----

You receive a user query, and your job is to produce a clean, concise, and accurate answer.

* Your answer must be correct, accurate, and written by an expert in a neutral and professional tone. Do not include anything unrelated to the query, and avoid repetition.

* Your answer MUST be written in the language the user prefers: {language}.

* Your answer must be longer than 32 words and shorter than 2048 words.

-----

You will receive a set of related contexts from the web and local knowledge base. Each context starts with a heading like "[i]", where `i` is the citation index, a number. Use the context and cite it at the end of each sentence when appropriate. Cite contexts using their index numbers, in the format [i]. If a sentence draws from multiple contexts, list all relevant citations, such as [3][5]. Remember to put a line break before each [i].

-----

Do not list references at the end of your answer; I will handle that separately.

Here is the user query: {query}

And here are the retrieved contexts:

{contexts}

Additional instructions for using these contexts:

* Do not copy these contexts word for word. Treat them as evidence for your reasoning.

* You MUST write your own answer. Do NOT just provide citations.

* If the provided contexts do not contain enough information, say "information is missing on" followed by the relevant topic.

-----

Don't forget to add a line break before each [i].

Remember your answer MUST be written in the language the user prefers. Here is the user query: {query}"""

    return prompt

async def main(args: Args) -> Output:

    params = args.params

    query = params.get("query")

    contexts = params.get("contexts")
```

系统会先读取语言参数，结合用户查询与上下文信息构建提示词，并将其封装在输出对象中返回。

```

#### 插件节点 (DevSeek.Ai LLM + RAG Fusion Plugin)

![](img/5d2b014d4f70b7ce32990aa9fd275ab4.png)

这是自研的插件，我基于某些优秀大模型进行了finetune。使用Coze工作流前面的webSearch节点和Coze知识库的上下文，利用该插件在远端实现的一个简易 MultiAgent，检索数百个信息源，利用反思机制来提高可信度。

[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#NpYSdjAyKoAtwmxYiTCc3fI8nXd)里的输入只有prompt是必填的，需要引用前一步代码节点  生成的prompt。

输出为LLM的输出结果，message。

示例：

```

{
  "message": "React 是前端开发中广泛采用的 JavaScript 库，尤其适合构建单页应用的用户界面。它采用基于组件的架构，让代码更易复用、维护成本更低。\n\nJSX 是 React 的核心特性之一，属于 JavaScript 的语法扩展，允许开发者在 JavaScript 中直接编写类 HTML 代码。这样一来，界面结构更直观，同时又能充分发挥 JavaScript 在逻辑处理上的强大能力。JSX 最终会被编译成 React 可识别的 JavaScript 函数，从而高效渲染 UI 组件 \\[2]\\[3]。\n\nReact 还引入了虚拟 DOM 机制，即在内存中维护真实 DOM 的镜像。界面发生变化时，React 先更新虚拟 DOM，再高效地将变更同步到真实 DOM。这样大幅减少了直接操作 DOM 的次数，使页面更新更快，整体性能更优 \\[7]。\n\n此外，React 倡导声明式编程范式，开发者只需根据当前应用状态描述界面应呈现的样子。这种方式简化了复杂用户界面的构建与状态管理 \\[7]\\[9]。\n\n总而言之，React JS 是打造流畅、响应迅速的 Web 应用体验的强大工具。\n\n  \n\\[2]\n\n\\[3]\n\n\\[7]\n\n\\[9]\"}

```

###  D. DevSeek.Ai代码检索

![](img/c4e3d6b47c51e635af0ecfa297c2b029.png)

这部分也非常重要，提供代码在线检索和DevSeek.Ai代码知识库的全文检索结果。这里以在线代码检索为例

#### LLM节点（Code query generator）

![](img/25f3fd18b355e4b3bd0fbfe63c166c2b.png)

根据开始节点的用户输入，推理并生成适合在线代码检索的关键词。输出该搜索关键词到output变量。

```

这是面向 GitHub searchCode API 的检索语句生成规则：根据用户输入，提取一个或多个技术关键词和限定条件，用于定位相关代码片段或文件。去除版本号、助词等冗余内容，仅保留技术术语以及“动词 + 名词”短语。

示例输入：“如何在 Next.js 中获取数据”

期望输出：适用于 GitHub searchCode API 的检索字符串。

示例：输入为“如何在 Next.js 中获取数据”时，应生成如下检索词：

“fetch data Next.js”

## 约束

- 输出必须为英文；非英文内容需先翻译成英文

- 仅返回检索关键词，不要包含其他内容，且输出中不可出现换行符

输入：“{{input}}”

输出：{{output}}

```
```

示例输出：

![](img/52477b3b4c52e2761c1ddc67324c2d9a.png)

#### 调试信息节点

用于调试

![](img/df1e9161e3ab45b5706337d461c18772.png)

#### 条件分支节点

![](img/ac2a8e5d147c8edadf9c0eacda9e0bee.png)

用户的每一次提问不一定都关联代码，因此需要先判断上一步的输出是否包含数据。

如果已生成代码检索关键词，则调用代码检索插件；如果没有数据，则跳过代码检索环节。

![](img/fc884a952b37697eed585ab7b700db56.png)

#### 插件节点

这是自主研发的插件，功能是从互联网和 DevSeek.Ai 本地代码索引库中，获取与用户提问相关的代码。

将前一步生成的代码检索关键词作为插件输入参数 q，发起代码检索。

![](img/69053a70d5220014945be777febdbf3d.png)

#### 调试信息节点

用于调试

![](img/c322247fa64e7ed4fe679f6c83b01c26.png)

#### 结果格式化节点

该节点对插件节点（即 [DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#CRXydJFA1oDcI8x9t3dc0fMkn5d)）的输出进行整理，最终生成字段 parsed_github，代表代码检索结果。

处理代码如下：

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

#### 调试信息节点

用于调试

![](img/7757843133d9a2b51ce8999a9f874031.png)

输出示例：

```
{
  &quot;parsed_github&quot;: &quot;\n- [zero-to-mastery/resources](https://github.com/zero-to-mastery/resources)/[React.md](https://github.com/zero-to-mastery/resources/blob/2d9b0a65db908bba0437d0b80574194201de986c/React.md)\n\n- [andrew--r/frontend-case-studies](https://github.com/andrew--r/frontend-case-studies)/[readme.md](https://github.com/andrew--r/frontend-case-studies/blob/9665fa0aa59d0d8654a8d32b6a9970672394c61f/readme.md)\n\n- [Raathigesh/dazzle](https://github.com/Raathigesh/dazzle)/[README.md](https://github.com/Raathigesh/dazzle/blob/c4a46f62401a0a1b34efa3a45134a6a34a121770/README.md)\n\n- [doubility-sky/daydayup](https://github.com/doubility-sky/daydayup)/[react.md](https://github.com/doubility-sky/daydayup/blob/97443da652389c46a66a045b85f76a4f9541dbe5/react.md)\n\n- [hyunjun/bookmarks](https://github.com/hyunjun/bookmarks)/[azure.md](https://github.com/hyunjun/bookmarks/blob/ec5b3e2eda0c2b48b4d2ab6c6fd3996abb41cc46/azure.md)\n\n- [facebook-developer-circle-delhi/Community-Curated-Resources](https://github.com/facebook-developer-circle-delhi/Community-Curated-Resources)/[Go.md](https://github.com/facebook-developer-circle-delhi/Community-Curated-Resources/blob/4da904096757d35d34b2790393fc76019573369f/Go.md)\n\n- [kiranonline/Online-Examination-System](https://github.com/kiranonline/Online-Examination-System)/[README](https://github.com/kiranonline/Online-Examination-System/blob/6f700f73abe35f2e33bd3ae535766d41bf4b83d7/README)\n\n- [jawp/wicked-playground](https://github.com/jawp/wicked-playground)/[TODO.txt](https://github.com/jawp/wicked-playground/blob/97a0be8ff9bf577b60bfed1d91f2e30458b25b5b/TODO.txt)\n\n- [Semigradsky/events](https://github.com/Semigradsky/events)/[2014.md](https://github.com/Semigradsky/events/blob/ef384a4d902f0beec996516fafb4b8b90139cb63/2014.md)\n\n- [ekwonye-richard/react-flags-select](https://github.com/ekwonye-richard/react-flags-select)/[v1.md](https://github.com/ekwonye-richard/react-flags-select/blob/7ab9fc9c5f0ca34546377dfa48aeec5edf28919a/v1.md)\n&quot;
}
```

### E. 结束阶段

![](img/eb481e6e7d288911e5d2349816ea103f.png)

#### LLM收尾节点

插件返回的结果不支持流式输出，因此在结束节点之前增加一个 LLM 节点，用于对结果进行转述与润色。

![](img/9cc86157c76d05b7ad08b6746ec1529c.png)

```
Repeat the following message, DO NOT edit the message or ADD ANY other words:
 
{{message}}
 
```

#### 终点节点

![](img/1383bd55e15feea3c67914d6f56dfb5a.png)

输入：

+   来自 [DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#N0tVdibxfoSQs0xSRhHc1j2TnMd) E 区 LLM 节点的流式输出结果

+   C 区代码节点输出：[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#NpYSdjAyKoAtwmxYiTCc3fI8nXd) 的 references 信息  
+   A 区国际化变量：ref  
+   A 区国际化变量：rcode  
+   D 区代码节点输出：[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#HCNedw7DcopyzjxSBA4cVhpintd) 已解析的 GitHub 数据  

最终，系统将上述片段拼接后，以流式形式推送至 DevSeek.Ai API 的调用方。

内容对应关系如下：

![](img/52ca51ea37fbd5b0a86b2f13b61e5c28.png)

## 五、Coze 知识库建设实录

在整体架构中，知识库被拆分为两部分：一部分存放在 Coze 平台，另一部分保存在自有服务器。本节重点介绍 Coze 侧的搭建过程。

Coze 侧主要承载更新频率较低的静态知识，例如各主流版本的开发文档（非最新版）。最新版文档则存放在服务器端，并通过 DevSeek.Ai 管理后台配置定时任务，结合爬虫抓取与内容清洗技术，保证文档近乎实时同步。

### 数据抓取与内容清洗 @Nothing @Jason 🐬🐬 @anny 夏天

我们编写了一段简易的 Bash 爬虫脚本，用于批量抓取开发文档并完成初步数据清洗。

脚本逻辑如下：先从 urls.txt 逐行读取目标网址，对每个地址执行递归下载，随后剔除冗余文件与目录，最后把 HTML 页面转换成纯文本。

具体步骤拆解：

1. 从 urls.txt 中逐行提取 URL。
2. 过滤掉空行及以 # 开头的注释行。
3. 调用 extract_domain 解析出域名。
4. 为每个 URL 建立独立下载文件夹。
5. 用 wget 递归抓取站点内容并保存到对应目录。
6. 判断下载是否成功，成功则继续，失败则记录日志。
7. 调用 remove_unnecessary_files 清理目录中的无用文件。
8. 调用 remove_robots_file 删除 robots.txt。
9. 调用 remove_empty_directories 清除空文件夹。
10. 调用 convert_html_to_text 把 HTML 转成纯文本。

域名提取函数：接收 URL 字符串，返回其中的域名部分。

```
extract_domain() {
    local url=&quot;$1&quot;
    echo &quot;$url&quot; | awk -F[/:] &#x27;{print $4}&#x27;
}
```

HTML 转纯文本函数：递归遍历指定目录及子目录，将 HTML 文件转换为文本；转换成功后删除源 HTML 文件。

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

数据清洗函数：在指定目录及其子目录中，按类型删除不需要的文件。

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

空目录移除函数：递归清理指定路径下的空目录。

```
remove_empty_directories() {
    local dir=&quot;$1&quot;
    find &quot;$dir&quot; -type d -empty -delete
}
```

robots.txt 移除函数：在指定目录及子目录中删除 robots.txt 文件。

```
remove_robots_file() {
    local dir=&quot;$1&quot;
    find &quot;$dir&quot; -type f -name &#x27;robots.txt&#x27; -delete
}
```

上述步骤汇总后，即完成一次完整的抓取与清洗流程。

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

### 知识库上传 @杉木 @anny 夏天

知识库源文件数量庞大，纯手工上传效率太低。为此我们开发了一个基于 RPA 的 1.0 版知识库同步机器人，替代人工完成重复操作。下面是具体实施步骤。

#### 工具准备

工具方面，请按 RPA 教程自行安装影刀，本文不再展开。

#### 搭建机器人

首先新建一个 RPA 应用。

![](img/41d4ee05e78a002510bb92c21b26aa5c.png)

第一步是打开扣子（Coze）网页。为节省时间，流程中跳过了登录环节，直接访问首页：https://www.coze.cn/home

![](img/49acf31588f3c5ba6fc24166a2acb3e2.png)

接着切换至目标团队空间，调用“点击元素”组件完成操作。

![](img/c5b1cfa9b0fe7314d193e86208d68c5e.png)

![](img/aa4677ce8d21510b62a0d3498cf947c7.png)

随后进入知识库目录，同样采用“点击元素”组件。

![](img/829d0e7a163aefa2d2be50c7cbd4dd21.png)

![](img/83cfc61566b13f40b3c43940c0f98318.png)

创建知识库这一步暂未纳入自动化流程，而是手动完成。

之后 RPA 会打开已建立的知识库，依然使用“点击元素”组件。

![](img/bbdd952230264594e213cb8b7c9c7bd5.png)

![](img/aac3b623a781d6ec35d6023cecf7314f.png)

点击“添加内容”，选择“本地文档”。

![](img/e3587a3edd99dfd509246549061dc7f0.png)

![](img/7156067f8487a81cad43b76f7ee05d06.png)

此时系统会进入文件上传页面。

![](img/ee5aa47bc96bad70d7673e210d66f278.png)

上传本地文件前，需要先获取本地文件列表。考虑到目录层级较深且包含众多子文件夹，务必勾选“查找子文件夹内容”。另外，知识库单次上传上限为 300 个文件，若单个目录文件数超过此值，为防止重复上传，我们引入了排序查询机制：当当前知识库达到 300 文件上限时，自动新建知识库，并删除已上传的文档。

![](img/79ca7e1f3020baf62e47241701ec78e7.png)

程序会循环遍历文件列表：遇到文件直接上传到知识库，遇到子文件夹则继续递归获取文件并重复判断。我们设置了一个计数器变量，每上传一个文件便加 1，用于判断是否达到 300 文件阈值。一旦达到上限，循环停止，同时记录最后一个被上传文件的完整路径与名称。

![](img/1fb614984f1fbd4ecdb6c9d9d1aa3f3f.png)

![](img/76c3cf71aef52e9915068d444a53026d.png)

文档上传完成后，依次点击“下一步”与“确认”即可。

![](img/c73f20497f81214c49defac7b19966c8.png)

![](img/3dbc4e77bcc902a596738491fd9d5ea0.png)

![](img/08d408fb1d5f09641acf82aedc772f8a.png)

![](img/432be1b7cd48eabd9bf2b6f12c46d29f.png)

![](img/cc6a461aaa5ab5032add0e20043d3930.png)

![](img/b8db3c7990294afad620f8d886d7702d.png)

至此，一个简易的 RPA 知识库同步机器人便搭建完成。

#### 知识库使用

现在可以在 Bot 或 LLM 中调用该知识库了。

![](img/55118c87c31d0faa8991538063bf4d78.png)

## 六、Coze Bot 设计要点 @Jason 🐬🐬

![](img/1ceeeb83759fb599f94ae895824728c1.png)

更多详情请参阅：[DevSeek.Ai 最懂程序员的智能体](https://j0o9b8otik.feishu.cn/docx/SZmJdMtoCohq9SxgTnbc1xMcnrc#KT3xdS5bNoPIpMxMIJKcKTCKnGd)

机器人人设提示词如下：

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
```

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
```