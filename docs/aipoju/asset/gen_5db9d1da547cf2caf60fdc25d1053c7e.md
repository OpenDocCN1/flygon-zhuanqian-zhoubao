# GPT Action实操指南：让你的AI助手真正“动起来”

[PRE0]

大家好，我是 Longtalk宇龙，专注AI领域的提示词教练，之前航海社群里的提示词入门教程便出自我手。

接触AI、钻研提示词的过程中，不少朋友常会困惑：Agent到底指什么？它和GPT有何关联？学完提示词之后，还能进阶到哪里？

其实，借助GPT我们可以迅速把提示词包装成“产品”，让普通人也能轻松搭建出优质的GPT应用。

而此时，做出差异化显得尤为关键。让GPT与众不同的功能之一，正是Action（自定义行动）。接下来，我将从Agent的概念聊起，拆解GPT中Action的运作机制，探讨能实现哪些功能，以及具体如何操作。

全文约6000字，完整阅读大概需要⏰30分钟，不过你会收获：

1. 梳理**AI-Agent**、**GPT**与**Action**的关联，夯实认知根基；

2. 亲手配置多种**GPT Action**，直观体验其差异化效果；

3. 透析**Action**的底层逻辑，为后续优化找准方向。

本文整理自直播回放，完整视频可在[这里观看](https://www.bilibili.com/video/BV11G411i7hP/?spm_id_from=333.999.0.0)

## 认识AI-Agent

[PRE1]

聊**Action**之前，得先搞明白**Agent**。

在人工智能领域，**Agent**常被译作“代理”、“智能代理”或“智能体”。

从计算机科学的角度来看：**智能体Agent**是一类特殊的计算机程序，它能感知周围环境，并自主执行行动（**Action**）以达成目标，无需时刻有人指挥。

[PRE2]

这个过程可以拆解为四步：

1. 智能体借助【传感器】捕捉环境信息；

2. 判断【当前处于何种情境】；

3. 基于预设的【条件/行为规则】，触发行动（**Action**）；

4. 调用【执行器】去完成任务，进而改变环境。

拿扫地机器人来说：

1. 扫地机器人靠红外传感器感知周遭；

2. 它察觉到了灰尘或杂物；

3. 按照预设清理规则，判定需要过去清理（**Action**）；

4. 它驱动轮子、吸尘器和扫把，前往吸入灰尘，让环境变干净；

5. 再次检查环境是否还有灰尘，或决定下一步移动路径……（不断循环）

[PRE3]

《钢铁侠》里的AI助手贾维斯（Jarvis）正是基于Agent的构想。在设定中，贾维斯具备以下能力：

1. 协助托尼·斯塔克（钢铁侠）处理日常事务并参与战斗；

2. 管理、控制并运行斯塔克大厦及钢铁侠内部系统；

3. 强大的数据处理、决策制定和问题解决能力；

4. 极快的语音交互响应，交互性极强。

**看起来是不是很厉害？**我们把重点词加粗：

1. **协助**托尼·斯塔克（钢铁侠）进行**日常事务**和战斗；

2. **管理、控制**并运行斯塔克大厦和钢铁侠内部的**系统**；

3. 复杂的**数据处理**、**决策制定**和**问题解决**能力；

4. 快速的**语音交互**反应，交互程度高。

**只看加粗部分，是不是和当下的****GPT****能力颇为相似？**

[PRE4]

再来看另一个**Agent**——史密斯探员（Agent Smith），出自《黑客帝国》，大概拥有这些能力：

1. 抓人；

2. 打人；

3. Ctrl+C, Ctrl+V, Ctrl+V, Ctrl+V, Ctrl+V, Ctrl+V, Ctrl+V, Ctrl+V, Ctrl+V, Ctrl+V……

跟会放火箭、能战斗的贾维斯对比——史密斯只会出拳和开枪，所以我觉得它稍逊一筹。

假设贾维斯代表了人类对未来**Agent**的高标准想象，那么它与GPT之间可能还隔着n个**Agent**史密斯，**GPT**和它们相比，基本就是个Baby：

[PRE5]

当然，这个Baby **Agent**自身也拥有不少能力。

[PRE6]

LilianWeng是OpenAI的应用人工智能研究负责人，同时也是GPT-4的开发者之一。

[PRE7]

她在个人博客文章《大语言模型驱动的自动智能体（Agent）》中，阐述了OpenAI构想中的**Agent**系统：

[PRE8]

“大型语言模型的潜力不仅仅在于生成流畅的文本、故事、论文和代码；

它还能被视为一个强大的通用问题解决工具。”

对比开头提到的计算机领域通用版本，Lilian进一步将**Agent**的能力模型具体化：

[PRE9]

在Lilian看来，**Agent**的能力可归纳为三大类：

**1. 规划**

**2. 记忆**

**3. 使用工具（工具 + 行为 ****Action****）**

你可能还记得——早先的**GPT-4**里，Dall-E作画、Bing搜索、插件和代码解释器，都需要在不同会话或窗口间切换才能实现。

后来**GPT-4**演变为**GPT：All-Tools**，可以在一个会话中，根据用户需求和上下文自主选择工具并采取行动——这种行动，就是OpenAI所定义的“**Action**”，如下图所示：

[PRE10]

当你让它搜索或作画时，**GPT**会先思考如何调用工具，随后会出现一个小图示，提示你它正在尝试使用工具完成你的任务。

[PRE11]

到现在，你应该已经理清**AI-Agent**、**GPT**与**Action**的关系：

**GPT**（All-Tools，也就是当前大家正在开发的“GPTs”），是OpenAI交出的关于传统**Agent**定义的一份答卷——它具体描绘了在大语言模型（LLM）驱动下，**Agent**系统的落地方式。

简单说：采用LLM驱动，通过外部API获取信息并执行行动（**Action**），这也是本文后半部分所指的**Action**定义，如下：

## 配置Action

[PRE12]

如果要挑一个最容易上手的Action，**Webpilot**应该是首选：

[PRE13]

它能让你的GPT支持比原生“WebBrowsing”更实时的联网功能，同时抓取网络上的文本和部分链接，使用起来也非常简单，只需30秒：

**第一步：**在新建的GPT里取消勾选**WebBrowsing**，因为两者的作用都是让GPT访问网络资源，不取消勾选可能会产生冲突。

[PRE14]

**第二步**，点击添加Actions（Addactions）：

[PRE15]

**第三步，**点击importfromURL，填入：[https://gpts.webpilot.ai/gpts-openapi.yaml](https://gpts.webpilot.ai/gpts-openapi.yaml)

[PRE16]

这时你会发现Schema（组织结构）区域出现了一大段文字，暂时不用管。接着在最下方的隐私政策（PrivacyPolicy）栏填入：[https://gpts.webpilot.ai/privacy_policy.html](https://gpts.webpilot.ai/privacy_policy.html)，如下图所示：

[PRE17]

之后点击左上角的返回保存即可。你甚至不需要编写Prompt，直接保存就能开始使用。

可以测试一下效果：

[PRE18]

我们问同样的问题：“保亭有哪些正在上映的电影”。

Webpilot和GPT-4自带搜索一样，都会先搜索找到豆瓣电影页面，再把页面内容总结给你。只不过GPT-4的内容相比之下明显不够完整，而Webpilot版本能返回15条电影结果。

因此，当你在GPT中加入Webpilot后，绝大部分网上的文本都能作为原材料被进一步加工。比如，你可以使用下面的Prompt打造一个菜谱助手，让它先搜索，再处理信息：

[PRE19]

[PRE20]

但Webpilot的短板也很明显——**它只能读取网页的纯文本内容**。

如果我们想要更进一步，比如获取更精确的信息和内容，那就需要自己动手制作Action了。

## 编写自定义Action

你有没有试过问GPT某部电影讲了什么？比如：

**“奥本海默”这部电影讲了什么？**

[PRE21]

GPT-4会这样回答：包含概览、开头、展开、总结，非常典型的GPT风格回复，而且你能看到链接里有蓝色的引号，说明这是通过Bing搜索后获得的知识。

再看另一个版本：这是我制作的一个“**找电影**”GPT Demo：

[PRE22]

感觉如何，是不是看起来丰富多了？除了电影信息，还有背景知识、主视觉图，当然还有用户评论。

[PRE23]

和上一个相同的地方是：顶部也有一个和GPT使用搜索及作画时类似的小图示，“**Talkto**”，意为和某人聊天——**它在和谁聊天？**

在回答这个问题之前，我们先看一下Prompt：

使用中文对话，当用户想找电影时，输出以下内容：

- 详细介绍和主视觉图（取自'backdrop_path'）

- 主要剧情

- 观影前需要了解的背景和知识

- 搜索网上的评论并总结，你可以使用webpilot来寻找

你可能注意到了，这里面有两个英文单词：

[PRE24]

它们分别对应了我在GPT中设置的两个Action：一个代表themoviedb的某条数据，一个代表使用webpilot这个工具。

**[api.themoviedb.org](api.themoviedb.org)**

看起来是不是像个网址？没错，就是一个网址：

**api.****[themoviedb.org](themoviedb.org)**

[PRE25]

[themoviedb.org](themoviedb.org)是一个电影数据库，api是它的二级域名——就像门牌号一样，让GPT能到这里取数据，也就是刚才“Talkto”的对象。

接下来，我教大家如何快速上手这个Action。

## 完成“找电影”GPT

[PRE26]

因为调用TMDB需要APIKEY，所以我们需要先前往[themoviedb.org](themoviedb.org)注册并申请一个APIKEY。注册后，还需点击邮箱验证邮件里的链接才能使用，注册流程这里就不赘述了。

[PRE27]

[PRE28]

注册完成后，依次点击右上角头像 - 账户设置 - API - 请求API密钥 - clickhere

[PRE29]

选择Developer开发者，将协议拉到最底部然后Accept接受。

[PRE30]

使用类型：**网站**。应用名称随便填，URL填ChatGPT官网即可，简介必须用英文写，下面除了邮箱外（因为要接收验证码），大致填写提交即可，支持中国手机号。

[PRE31]

填完后就能获得**API密钥**和**API读访问令牌**了，找个小本本先记下下面的‘**API读访问令牌**’备用。

### 构建GPT

新建一个GPT，名称和描述随便写，**Instructions**使用以下内容：

使用中文对话，当用户想找电影时，输出以下内容：

- 详细介绍和主视觉图（取自'backdrop_path'）

- 主要剧情

- 观影前需要了解的背景和知识

- 搜索网上的评论并总结，你可以使用webPilot来寻找

添加一个上一步的WebpilotAction。

继续添加一个新的Action，在**Schema**里粘贴以下内容：

openapi: "3.1.0"

info:

title: "The movie finder"

description: "Finding movies in themoviedb"

version: "v1.0.0"

servers:

\- url: "https://api.themoviedb.org"

paths:

/3/search/movie:

get:

description: "Find movie for a query"

operationId: "SearchMovie"

parameters:

\- name: "query"

in: "query"

description: "Keywords for searching movies"

required: true

schema:

type: "string"

\- name: "language"

in: "query"

description: "languages (ISO 639-1 tags) , e.g. 中国='zh-CN'"

required: true

schema:

type: "string

点击**Authentication**的齿轮，勾选**APIKEY，Bearer。**

[PRE32]

在中间的APIKEY栏填入你之前记在小本本上的**API读访问令牌**，点击Save保存。

最后，在**Privacy policy**里填入：[https://www.themoviedb.org/privacy-policy](https://www.themoviedb.org/privacy-policy)

如果你配置没错，GPT的内容应该如下：

[PRE33]

完成！保存你的GPT，输入一个电影试试看，如果有用，可以在评论区留言。

## Action背后的原理

[PRE34]

大家每天使用微信、看视频、通过新闻获取信息，都知道是因为“上网”，是因为我们接入了“互联网”才能获得这些信息。

当你在使用线上产品——也就是网上的服务时，不同软件和服务之间就靠API接口来进行主要的数据交换。

[PRE35]

API就像是一个信差，它接受一端的请求，告诉对方系统你想要做什么，然后把返回的信息发回给你。

[PRE36]

在这个例子里，GPT就通过预先配置的Action中的TMDB API，获取了电影相关的专有信息。

[PRE37]

当我问“奥本海默”这部电影讲了什么之后：GPT识别到了我的意图，按照Prompt执行第一个任务。

[PRE38]

使用Action去TheMovieDB寻找相关数据，从数据中取出**backdrop_path**这个数据作为主视觉图，然后处理剧情数据、生成背景知识。

最后使用**webpilot**搜索评价，返回整理后的数据，也就是最终你看到的结果：

[PRE39]

接下来，我们继续深入GPT Action的配置项：

[PRE40]

配置一个Action，你需要：

1. **Schema**：（下图）通过导入或者直接填写，相当于给Baby GPT的一个**📓操作手册**，告诉它**可以去哪、干什么、需要准备什么。**这个示例的版本很简单，真正的会更复杂一些。

[PRE41]