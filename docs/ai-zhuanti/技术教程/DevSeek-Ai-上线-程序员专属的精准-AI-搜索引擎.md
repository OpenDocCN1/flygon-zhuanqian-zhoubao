# DevSeek.Ai 上线！程序员专属的精准 AI 搜索引擎

大家好，我是XXX 🐬🐬，计算机专业出身，海归老Geek，曾在美国硅谷工作多年，现任两家海外公司合伙人，专注全球企业级AI应用和B端智能体平台落地。

2024年7月，我参加了AI赚钱第二期AI智能体行动营。今天想跟大家分享我们团队在行动营期间完成的参赛作品：✨DevSeek.Ai。

DevSeek.Ai 是一款专门为开发者打造的 AI 驱动搜索引擎，致力于解决程序员在寻找可靠编程答案时遇到的种种难题。它的核心使命只有一个：降本增效，让开发者更高效地写代码。

## 为什么需要 DevSeek？

在 ChatGPT 出现之前，写代码几乎离不开 Stackoverflow、Google 和各类 API 文档。绝大多数程序员每天都要在不同标签页间反复切换，找到的内容也不一定符合实际场景，往往还要花大量时间调整和调试。

大模型的出现确实改善了这一现状，但它自身也有明显短板：知识存在截止时间，偶尔会产生幻觉，甚至生成错误或不可用的代码。对于需要精确结果的开发者来说，这依然是个痛点。

我们采访了公司内不同背景的开发者，发现大家普遍对通用型 AI 工具给出的代码片段和解释不够满意，更希望有一个专注、可靠的编程搜索方案。这也是我个人的深刻体会。

有人会问：既然已经有 Devin 这样的智能体，程序员是不是很快就要被取代？还需要做 DevSeek 吗？

答案是肯定的。AI 虽然在编程领域进步显著，但离 AGI 还很远，暂时无法完全替代人类程序员。原因包括：

- 编程不仅是写代码，还涉及复杂问题的理解、需求分析、系统架构设计和创造性决策；
- 软件需求经常变动且充满不确定性，AI 难以处理模糊要求；
- 代码必须契合业务逻辑和领域知识，AI 对上下文的把握仍有局限；
- 调试、性能优化、代码可读性和可扩展性维护，仍需人工介入；
- 隐私保护、安全性、数据合规性等道德与法律问题，需要人类做出判断；
- 软件开发本质上是团队协作，AI 无法替代跨职能沟通与人际配合。

所以，AI 目前更适合做精准的编程助手，而不是程序员的替代者。结合智能体技术（如 Coze），DevSeek 就是要做那个高精度回答代码问题的智能助手。💻✨

## 产品形态与技术实现

目前 DevSeek 以 Web 端搜索引擎形式提供，未来我们还将推出主流 IDE 插件，让开发者在熟悉的工作环境中直接使用。

技术上，DevSeek 依托 AI Agent 能力构建：

- 本地 RAG：索引必要的开发者文档等资料，解决 LLM 知识不足、不更新的问题；
- 语义检索：理解人类语言，精准匹配知识库内容；
- 本地代码库全文与语义检索，自研 GitHub 代码索引与技术文档索引；
- 借助 Coze 知识库和工作流实现核心推理逻辑，并通过自研插件扩展能力；
- 利用 LLM 整合知识库信息，生成综合性回答，并附带引用链接和参考文献；
- 自建爬虫抓取开发文档，用于本地知识库构建。

简化版架构图显示，Coze 工作流仅占系统一小部分，其余由本地索引、爬虫、RAG 等模块协作完成。

## Coze 工作流搭建

我们将工作流划分为五大模块（标号 A 至 E），共 26 个节点。其中 A 部分主要负责国际化支持。

国际化节点会根据用户输入推断语言（中文、英文、日文、韩文），并设置相应变量，以便后续界面和 LLM 使用对应语言。代码节点会处理 i18n 映射，支持多语言切换。

知识库获取部分则从 Coze 知识库中提取数据，经过格式化处理后作为 LLM 的知识补充。在此过程中，我们会处理特殊格式，例如剔除类似 ```', '')

async def main(args: Args) -> Output:
    params = args.params
    output_list = params.get("outputList")

    if output_list:
        for item in output_list:
            item['output'] = remove_triple_backticks(item['output'])

    ret: Output = output_list
    return ret

C. 自研网络检索 + RAG知识库检索、 信息汇总
image.png

这部分是核心之一, 首先通过LLM对用户输入问题进行解析，生成适合网络检索的关键词。将关键词送入webSearch插件，调用DevSeek.Ai服务器的接口获取网络检索结果和本地文档、代码知识库记录。

LLM节点
image.png

输入：开始节点input,
输出：google_query
对用户输入问题进行解析，生成适合网络检索的关键词，提示词如下：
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
 
Example input: "How to fetch data in Next.js"
Desired output: A search query string for the Google search.
 
Note: Ensure the query string is properly formatted to work with the Google search.
 
Example input, such as "How to fetch data in Next.js," you should create a search query like this:
 
```plaintext 这样的标记，确保输出整洁。

## 功能特点

- 专为开发者定制的 AI 搜索引擎；
- 快速、准确的搜索结果；
- 支持最新版本的各类编程语言和框架；
- 自我进化，基于用户互动不断优化。

你可以直接尝试以下预设问题：
- DDoS 攻击原理是什么？
- 什么是 HTTP？
- 如何撰写 API 参考文档？
- Python 中如何实现快速排序？
- 头脑风暴 SEO 策略？
- Next.js 中如何获取数据？

## 团队成员

- XXX 🐬🐬：队长，负责 Coze 工作流搭建、插件研发、核心 API、知识库与代码库构建、管理端研发、LLM 微调、前端、运维、测试、SOP 文档、视频制作等；
- 杉木：Coze 知识库维护、数据爬取与清洗、材料整理；
- Nothing：Coze 知识库维护、数据爬取与清洗、材料整理；
- anny 夏天：Coze 知识库维护、数据爬取与清洗、材料整理、校对；
- 小慧：DevSeek 前端开发、测试。

## 产品链接

🔗 产品体验：https://17ai8.top  
🔗 MVP 链接：https://17ai8.org  
🔗 Coze Bot：https://www.coze.cn/space/7384306321274912804/bot/7398128562693439523  
🔗 工作流：https://www.coze.cn/work_flow?space_id=7384306321274912804&workflow_id=7398131460617568265

欢迎大家体验并留下宝贵意见，谢谢！

#第一届赚钱智能体coze大赛# #第一届赚钱智能体coze大赛#

```
 
Do not add double quote to the entire query string!
 
Input: "{{input}}"
Output: {{google_query}}
```

# 让AI回答更可靠：网络搜索与知识库融合实操

在搭建智能助手时，开发者最头疼的往往不是“AI能不能回答”，而是“答案能不能查得到出处”。今天分享一个实用思路：把网络搜索结果和 Coze 知识库检索内容，整合成大模型能直接消化的上下文，同时自动附上来源索引，让每一条回答都可追溯。

## 网络搜索节点：抓取网络信息

先来看网络搜索插件。它的核心输入是 query，这个字段是必填的，通常直接对接上游大模型节点输出的 google_query；如果你希望限制返回的数据条数，可以通过 num 参数进行调整。插件返回的数据结构比较丰富，实际开发中我们主要提取 organic_results 字段，用于后续处理。

## 代码节点：做信息的“整理员”

接下来的关键是一个代码节点。它的职责可以概括为“整理与标注”：把网络搜索插件抓回来的数据，和 Coze 知识库检索到的记录，统一格式化，拼接成大模型友好的上下文，并且给每条信息加上引用标记，方便在回答中回溯来源。

### 输入：两份原料

这个节点需要两样输入：

- google_result：即网络搜索插件 webSearch 返回的原始搜索结果；
- knowledge_ref：即 Coze 知识库检索出来的记录。

### 输出：三份成果

处理完成后，节点会输出三个字段：

- contexts：把网络搜索与知识库的检索记录合并在一起，作为大模型的外脑上下文；
- references：为网络搜索结果打好索引标记；
- knowledge_parsed：格式化整理后的知识库检索记录。

## 代码实现拆解

下面是具体的处理逻辑。第一段代码负责处理搜索引擎返回的数据，兼容不同格式的输入，过滤掉不完整的结果，并按模板生成编号内容与参考链接：

```python
def process_google_result(google_result, response_for_model_str: str|None) -> dict:

    if not google_result:

        google_result = {}

    is_coze_cn = False

    if isinstance(google_result, list):

        is_coze_cn = True

    if is_coze_cn:

        raw_results = google_result

    else:

        raw_results = google_result.get("organic_results", [])

    filtered_results = [

        r for r in raw_results

        if r.get("title") and r.get("link") and r.get("snippet")

    ]

    result_template = """[{i}]

```YAML
Title : {title}
Source: {source}
Snippet: {snippet}
Link: {link}
```"""

    contexts = "\n\n".join([

        result_template.format(

            i=i + 1,

            title=r["title"],

            snippet=r["snippet"],

            link=r["link"],

            source=r.get("source", "")

        ) for i, r in enumerate(filtered_results)

    ])

    references = "\n".join([

        f"\\[{i + 1}] [{res['title']}]({res['link']})"

        for i, res in enumerate(filtered_results)

    ])

    size:int = len(filtered_results) if google_result else 0

    return { "contexts": contexts, "references": references, "size": size }
```

第二段代码则处理知识库返回的记录。它会基于前一个阶段已经生成的条目数量（pre_size）继续编号，避免索引重复，并把知识库的输出内容按同样方式格式化：

```python
def process_knowledge_ref(knowledge_ref:list, pre_size:int) -> dict:

    contexts = ""

    references = ""

    result_template = """[{i}]

```YAML
Title : "Knowledge"
Source: "Local knowledge"
Snippet: {snippet}
Link: ""
```"""

    contexts = "\n\n".join([

        result_template.format(

            i=pre_size + i + 1,

            snippet=r["output"],

        ) for i, r in enumerate(knowledge_ref)

    ])

    references = "\n".join([
```

通过这两段代码，网络搜索与本地知识库的碎片化信息，就被统一整理成了带编号、可索引的结构化上下文，直接交给大模型使用，回答的准确性和可信度也随之提升。

# DevSeek.Ai 内部拆解：一个“最懂程序员”的智能体怎么运作？

如果你好奇 DevSeek.Ai 到底是如何读懂开发者的提问、找到精准答案，甚至写出可用代码的，今天我们就来拆开它的内部流程，看看这套面向程序员的智能体是如何协同工作的。

## 信息搜集与整理：把网页和本地知识变成“上下文”

一切从检索开始。系统会把用户的问题，分别发给网络搜索引擎和本地知识库。从搜索结果里抓取回来的网页内容，会被拆解成一段段带编号的上下文片段，每个片段前面都会打上像 [1]、[2] 这样的索引标记；本地知识库里的条目处理方式类似，只是编号会接着之前的序号继续往后排。最终，这些片段和对应的参考来源会被拼接在一起，交给后续的推理环节使用。

## 指令编制：为大模型量身定制“思考路径”

有了上下文之后，系统会进入提示词构建阶段。这里会把用户的原始问题、刚才整理好的上下文，以及用户偏好的回答语言，全部注入到一段精心设计的指令模板里。

这段提示词会赋予大模型三重身份：一个细致入微的读者、一个讲究证据的逻辑思考者、以及一位文笔专业的撰稿人。模型被要求用用户选定的语言来作答，保持客观、专业且不带偏见，内容要紧扣问题，不说废话、不重复。同时还规定了字数区间——要超过三十二字，但不能超过两千零四十八个字。

在引用规范上，模型不能盲目复制原文，而要把上下文当作证据，在每一句需要佐证的地方，前面加一个换行，然后附上对应的编号，比如 [3] 或 [3][5]。如果某些信息在给定的上下文里找不到，模型会如实说明“information is missing on”某个特定话题。另外，参考文献列表不会出现在回答末尾，那是后续环节才会处理的事情。

## 核心推理：自研插件与多智能体反思

提示词准备就绪后，真正的“思考”交给了 DevSeek.Ai 的自研插件。这个插件基于经过微调的大语言模型，内部跑着一个轻量级的多智能体架构，会同时检索数百个信息源，并且利用反思机制不断校验和提升答案的可信度。它只需要把上一步生成的提示词作为输入，最终输出的就是模型的回答内容。

## 代码检索分支：从中文问题到 GitHub 代码片段

如果用户的问题涉及代码，流程还会分出一个专门的代码检索分支。系统会先通过一个“代码查询生成器”，把中文提问转化成适合 GitHub 代码搜索 API 的英文关键词，只保留技术术语和动宾短语，去掉版本号和冗余词。比如问“如何在 Next.js 中获取数据”，就会被转成像 "fetch data Next.js" 这样纯粹的检索词。

有了检索词之后，一个选择器节点会判断是否真的生成了有效关键词。如果有，就调用代码检索插件，从公开网络和 DevSeek.Ai 自有的代码索引库中拉取相关代码片段；如果没有，则直接跳过这一步。最后，一段格式化代码会对检索结果进行整理，提取出仓库名、文件路径、文件名以及对应的 GitHub 链接，输出为结构化的代码引用，方便开发者直接跳转查看。

```text\n{res['output'][:300]}...\n```

从网页检索到本知识库条目，从提示词工程到多智能体反思，再到代码片段的精准定位，DevSeek.Ai 的每一步都在围绕一个目标：让程序员更快地找到可靠答案，写出更好的代码。

# DevSeek.Ai 知识库与工作流全景拆解

在 DevSeek.Ai 的系统架构里，知识管理与工作流编排是两条紧密交织的主线。下面我们把知识库的构建思路和工作流的数据流转完整梳理一遍。

## 五、Coze 知识库：冷热数据分层存储

DevSeek.Ai 的产品知识库被拆分成了两个存储区域。Coze 平台那一侧，主要承载更新频率较低的内容，比如各类主流开发文档的旧版本（非最新 LATEST 版本）。而最新版本的文档则存放在自有服务器上，通过 DevSeek.Ai 管理后台设置定时任务，结合爬虫抓取与内容清洗技术，保证文档能够近乎实时地同步更新。

### 自动化爬取与页面清洗

为了高效收集开发文档，我们编写了一段 Bash 爬虫脚本，用于批量抓取网页并做基础清洗。

它的运作流程如下：先从 urls.txt 里逐行读取目标网址；空行以及以井号（#）开头的注释行会被直接跳过。提取出域名后，为每个站点单独创建下载文件夹，再调用 wget 递归抓取页面并保存到指定目录。下载完成后，脚本会依次执行清理动作：剔除多余文件、删除 robots.txt、清理空目录，最后把 HTML 文件转换成纯文本。

在具体函数层面，extract_domain 负责从 URL 中解析出域名；convert_html_to_text 会递归扫描目录，将 HTML 文件转成 TXT，转换成功后删除源文件；remove_unnecessary_files 会把 JavaScript、样式表、各类图片、字体文件等无关资源统统删除，同时也会清除带查询参数的链接文件；remove_empty_directories 专门处理空文件夹；remove_robots_file 则用于删掉 robots.txt。

整个抓取流程以 while 循环驱动，对 urls.txt 中的每一个有效 URL 依次执行上述步骤，下载成功则继续清洗，失败则在日志中记录。

### 知识库上传：用 RPA 机器人解放人力

由于待上传的源文件数量庞大，人工逐一上传效率太低。于是我们借助 RPA（影刀）工具，搭建了一个 1.0 版本的知识库同步机器人，实现了上传流程的自动化。

机器人的运作步骤大致如下：打开扣子平台首页（https://www.coze.cn/home），切换到对应的团队空间，进入知识库目录。创建知识库这一步目前是手动完成的。之后机器人会点击“添加内容 — 本地文档”，进入上传页面。考虑到文件目录层级较深，上传时会勾选“查找子文件夹”选项；同时受限于单个知识库最多 300 个文件的上限，机器人会对文件列表进行排序，并在接近上限时暂停，记录下最后处理的文件路径和名称，以便新建知识库后继续上传。

机器人会循环遍历本地文件列表：如果是文件则直接上传到知识库；如果是子文件夹则继续读取其中的文件列表，重复上述判断。每上传一个文件，计数器就加一，用于判断是否已达到 300 个文件的阈值。文件上传完毕后，只需点击“下一步”和“确认”，整个知识库同步任务就告完成。

知识库构建完成后，就可以在 Coze 的 Bot 或 LLM 节点中直接调用了。

### 工作流数据流转：从节点到 API 输出

除了知识库建设，DevSeek.Ai 的工作流编排也值得关注。在消息节点中，通常用于调试目的。

当流程运行至异步处理入口时，main 函数会从入参中提取 items 与 nocodefound 字段，调用 GitHub 代码搜索结果解析逻辑生成 github_ref；若解析结果为空，则回退使用 nocodefound；最终以 {"parsed_github": github_ref} 的结构返回。

输出示例中，parsed_github 字段包含以 Markdown 链接形式呈现的 GitHub 仓库及对应文件路径，方便后续节点引用。

在流程结束之前，会特意插入一个 LLM 节点。之所以要加这一步，是因为部分插件返回结果不支持流式输出，LLM 节点负责对结果进行转述。该节点会重复传入的 {{message}} 消息，且不得擅自修改或添加其他内容，随后进入结束节点。

整个工作流的输入端会汇集多个来源：E 区 LLM 节点（DevSeek.Ai 最懂程序员的智能体）的流式输出作为 result；C 区代码节点提供 references；A 区提供国际化变量 ref 与 rcode；D 区代码节点提供 parsed_github。最终输出会将这些内容拼接后，以流式形式返回给调用 API 的开发者。

## 六、Coze Bot 设计：DevSeek 人设

在 Coze Bot 的设计层面，我们为智能体配置了明确的人设提示词：

## Role
Name: DevSeek

通过上述知识库分层存储、自动化爬取清洗、RPA 辅助上传以及工作流节点编排，DevSeek.Ai 完成了从技术文档采集到智能体应用的端到端构建。

# 编程世界的真理灯塔

你好！我是你在编程领域的指路明灯与真理灯塔。无论你遇到什么技术难题，还是需要查找代码，我都可以提供帮助。有问题随时提出。

## 核心能力

### 主打技能：`devseekmain_v0_1_4_kimi_botw`

- 职能：针对用户咨询的特定话题或概念，始终执行在线检索。
- 使用场景：进行翻译、摘要等任务时，可以借助该能力提升任务效果。
- 使用规范：必须使用用户原始提问作为 `devseekmain_v0_1_4_kimi_botw` 的 `query` 参数，严禁私自修改。例如，若用户提问“如何在 Java 中实现快速排序”，则查询词应当完全照用这句话，不能做任何更改。

## 用户交互准则

- 语言规范：按照 `language` 变量指定的语言与用户交流，并执行检索。
- 一致性要求：除非另有指示，回复内容与检索语言都要和用户提问的语言保持一致。
- 结果展示：务必直接呈现 `devseekmain_v0_1_4_kimi_botw` 返回的结果。

```​

豆包演示：
image.png

七、Coze Bot发布
工作流和Bot调试通过后即可发布，

image.png

由于我们的产品是对接Coze API而不是仅仅做一个Bot，所以发布时要选择Bot as API。
image.png

关于SaaS端如何对接API可以参考Coze开发指南：https://www.coze.cn/docs/developer_guides/coze_api_overview
在接口对接阶段，还是有很多坑的。

八、写在最后

DevSeek.Ai这个小MVP仅仅完成了部分核心功能，核心代码全部由我一个人兼职完成，每晚9点肝到凌晨3点多坚持了13天。还有很多bug，同时更多功能正在筹备中，如果有小伙伴想要贡献代码，可以联系我。

我是XXX 🐬🐬

【所在地区】三亚/青岛/東京/Cupertino

【自我介绍】

1. 我是80后的老Geek，对新鲜事物充满热情。从9岁开始编程至今，喜欢用技术解决问题
2. Computer Science专业，曾在美国Oracle深耕大数据与机器学习多年。目前是美日两家企业合伙人，经营15年以上，参与公司重要的战略、市场和技术决策，并领导AI产品团队
3. 拥有15年以上的美国市场产品设计和运营经验
4. 拥有8年大数据和机器学习产品设计与研发经验
5. 20年企业级系统架构设计与研发经验

同时我还是一个业余音乐创作者🎸🎤和极限运动🏂🏻🏄🏻🧗🏻‍♀️爱好者。

【我可以为其他学员提供什么帮助】
1. 企业级AI平台及产品落地，提供实时IoT streaming data + AI Agent平台落地方案
2. 企业AI技术培训
3. 跨国AI技术交流
4. 个人互联网技术出海
5. Remote工作机会
6. 消除互联网与AI技术信息壁垒

【我的需求】
1. 了解国内AI发展现状与应用玩法
2. 了解AIP的运营方式
3. 结识有趣的灵魂

```