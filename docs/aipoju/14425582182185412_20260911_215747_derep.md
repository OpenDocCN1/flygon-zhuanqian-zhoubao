# 别再花钱买GEO了，Agent Ready才是真标准，我能帮任何站拿满分

Cloudflare最近推出了一个名为"Is It Agent Ready"的检测工具（isitagentready.com），专门扫描网站，评估站点对AI agent的友好程度，采用五大维度、二十项指标，满分一百分，最高可达Level 5 Agent-Native等级。

我拿自己的网站hotelcorporatecodes.com去测，结果是整套二十项全部通过，拿下满分一百分，不仅是某个子维度的高分，是完整测试项的全满分。

![image.png](img/95e3a8e244e148f28e4d4b5f974fdb61.png)

这不是空话，你可以当场在官方渠道核实：https://isitagentready.com/hotelcorporatecodes.com

## GEO到底是什么骗局

先把核心结论摊开。

市面上现在有一整套围绕GEO（Generative Engine Optimization，生成式引擎优化）的商业产业链。他们教站长制作llms.txt文件，教内容切分成小块（chunking），教专门为AI重写文案，教刷提及次数（mentions），教给网站加上特殊的schema markup。

但2026年5月15日，Google官方发布了一份技术文档，其中明确表述：

"From Google Search's perspective, optimizing for generative AI search is optimizing for the search experience, and thus still SEO."

对应链接：https://developers.google.com/search/docs/fundamentals/ai-optimization-guide?hl=zh-cn

用大白话翻译：从Google搜索的角度看，为生成式AI搜索做优化，本质上就是优化搜索体验，仍然属于SEO范畴，根本不需要一套独立的GEO框架。

在这份官方文档中，Google逐条否定了市面上GEO课程在推销的那些内容。llms.txt文件？没必要。内容切块（chunking）？没必要，Google系统能理解完整网页。专门为AI改写内容？没必要，AI本身能理解同义词和语义。刻意刷mentions？核心排名系统看的是内容质量，而非出现次数。专门给AI加structured data？也没必要专门额外添加schema。

外媒Search Engine Journal的报道标题直接点破："Google's New AI Search Guide Calls AEO And GEO 'Still SEO'"。

整套产业链在兜售的东西，被标准制定者自己否定了。那些花高价购买GEO优化服务的站长，实际上买了Google明确表示"不需要做"的事。

## 真正发生了怎样的变化

格局确实发生了转变，但绝非GEO鼓吹者所说的那种方式。

过去传统SEO的优化对象是搜索引擎爬虫。站长需要让爬虫读懂HTML代码，让爬虫知道页面主题，从而获得排名。

现在多出了一个新层级：AI agent。

AI agent和传统爬虫完全不同。爬虫只负责抓取，不执行操作；而AI agent可以阅读、理解、操作，甚至能替用户完成具体任务。Google官方文档新增了"Agentic Experiences"章节，将AI agent定义为"能够代替用户执行任务的自主系统"。

Cloudflare推出的这款检测工具，测的正是你的网站对AI agent是否友好，涵盖五个维度：

第一，Discoverability（可发现性）：AI agent能否找到你的站点，涉及robots.txt、sitemap、Link headers、DNS-AID等。

第二，Content（内容呈现）：AI agent读取页面时能否获得整洁的格式。例如"Markdown for Agents"，Cloudflare会自动将HTML转换为markdown返回给AI，节省token消耗。

第三，Bot Access Control（机器人访问控制）：你的站点对AI爬虫的态度。通过Content Signals明确告知AI：我的内容可以用于搜索，也可以作为AI输入使用。

第四，Protocol Discovery（协议发现）：AI agent能否找到你的API，并与站点进行交互，包括MCP Server Card、Agent Skills、API Catalog、OAuth等。

第五，Commerce（商务交易）：AI agent能否在你的站点上完成交易操作，涉及x402、UCP等。

这不是某个SEO公司凭空编造的方法论，而是全球最大CDN基础设施供应商制定的技术标准，Google官方文档也指向同一方向。

## 我如何让任何网站都拿满分

答案不在于模板，而在于协议。

以hotelcorporatecodes.com为例，它的DNS-AID记录中有一条：key65409=/ai/index.ilang。

这个.ilang文件是I-Lang协议的索引。AI agent通过DNS发现站点后，读取该文件，便能了解站点具备什么功能、该如何与之交互。

I-Lang是什么？是我编写的AI原生通信协议，采用MIT开源协议，地址是ilang.ai。

Cloudflare Agent-Ready检测所涵盖的各项内容——robots.txt中的Content-Signal、Link headers中的service-desc和service-meta、DNS-AID中的SVCB记录、Markdown内容协商、API Catalog、Agent Skills发现、MCP等——本质上都是I-Lang协议在不同技术层面上的体现。

并非我专门为某个站点做了二十项优化才让它通过检测，而是检测标准本身所测试的内容，我的协议天然就覆盖了。

这就好比考试大纲的起草人去参加考试，他拿高分不是因为复习得更用力，而是大纲里的知识点他本来就会，因为这些知识点是他自己定义的。

因此，我能让任何网站拿满分。不是为每个站点手动去配置二十项独立指标，而是给任何站点加上一层I-Lang，它就会自动满足Agent-Ready的全部要求。

给任何站点接入I-Lang，相当于为它安装了一套AI agent能够读懂的通信层：在robots.txt中加入Content-Signal和Agentmap，在Link headers中挂载service-desc和api-catalog，在DNS中添加AID记录并指向index.ilang，开启Cloudflare的Markdown for Agents。这些不是二十个孤立的配置项，而是同一个协议在不同技术层面的展开。

## 这对站长意味着什么

这意味着SEO的格局确实发生了变化，但变化的方向与市面上宣传的完全不同。

市面上流行的GEO，本质上是在内容层面玩文字游戏：切割内容、添加标记、重写措辞、人为刷提及。Google官方已经明确表态，这些做法毫无价值。

真正变化的，是基础设施层面。你的网站需要具备与AI agent对话的能力，让它能够发现你、理解你、使用你。这不是修改页面文案就能解决的，而是需要增加一层通信协议。

而I-Lang，正是这层通信协议。

其他人还在讨论如何优化内容以便AI引用，而AI读懂网站语言的通信标准，是我制定的。

这不是简单的维度差距，而是当你还在学习一门外语时，另一个人已经在定义这门语言的语法了。

协议地址：ilang.ai，MIT开源。检测工具地址：isitagentready.com，欢迎自行测试。

一个是通信协议，一个是考试标准。之所以能拿下满分，是因为答案就在协议里。