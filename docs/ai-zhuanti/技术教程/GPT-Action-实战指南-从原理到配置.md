# GPT Action 实战指南：从原理到配置

![](img/f8163e5a8a319ebb6c5e30da73c64a3a.png)

大家好，我是 Longtalk宇龙，AI 提示词实战教练，航海社群里的提示词入门教程出自我手。

接触 AI 并练习提示词后，不少朋友都会困惑：Agent 到底是什么？它和 GPT 有什么联系？学完提示词，还能往哪个方向延伸？

其实，有了 GPT，我们可以迅速把提示词转化成一个个“产品”，让每个人都能亲手打造出优秀的 GPT。

这时候，要做出差异化就显得尤为关键。而能让 GPT 与众不同的重要功能之一，正是 Action（自定义行动）。接下来我会从 Agent 说起，讲解 GPT 中 Action 的运作机制、能实现什么功能、具体怎么操作。

全文约 6000 字，完整阅读大约需要 ⏰30 分钟，阅读后你将获得：

1.  梳理 **AI-Agent**、**GPT** 与 **Action** 的关联，筑牢认知基础；

2.  亲手配置多种 **GPT Action**，直观体验其差异化效果；

3.  透析 **Action** 的底层运作逻辑，为后续优化指明方向。

本文整理自直播回放，完整视频可[在这里看到](https://www.bilibili.com/video/BV11G411i7hP/?spm_id_from=333.999.0.0)

## 初识 AI-Agent

![](img/d7e08b5ae126fee0d435f6c144ebda01.png)

想聊 Action，得先搞清楚 Agent。

在 AI 领域，Agent 通常被译为“代理”、“智能代理”或“智能体”。

按计算机领域的设想：**智能体 Agent** 是一种特殊程序，它能感知环境，自主采取行动（**Action**）达成目标，无需人时刻指挥。

![](img/d79c198756aebe4ffe33116ee2dc0ff7.png)

整个过程可拆解为四步：

1. 智能体通过【传感器】感知环境；

2. 判断【当前处于什么状况】；

3. 按照预设的【条件/行为规则】，触发行动（**Action**）；

4. 调用【执行器】完成任务，最终改变环境。

以扫地机器人为例：

1. 扫地机器人靠红外传感器感知环境；

2. 它发现灰尘或杂物；

3. 按照预设清理规则，判定需要前往清理（**Action**）；

4. 它驱动轮子、吸尘器和扫把，吸入灰尘，环境变干净了；

5. 判断环境里是否还有灰尘，或决定下一步怎么走……（持续循环）

![](img/eaf83e080901d3486bfc3c65c4697bc1.png)

电影《钢铁侠》里的人工智能助手贾维斯（Jarvis），正是 Agent 概念的典型体现。设定中，贾维斯具备这些能力：

1. 辅助托尼·斯塔克（钢铁侠）完成日常工作和战斗

2. 管理、控制和运行斯塔克大厦及钢铁侠内部系统

3. 复杂的数据处理、决策制定和问题解决能力

4. 快速的语音交互反应，交互性极强

**看起来是不是很厉害？**我们把关键词加粗：

1. **辅助**托尼·斯塔克（钢铁侠）进行**日常工作**和战斗

2. **管理、控制**和运行斯塔克大厦和钢铁侠内部的**系统**

3. 复杂的**数据处理**、**决策制定**和**问题解决**能力

4. 快速的**语音交互**反应，高度的交互性

**单看加粗部分，是不是和目前的 GPT 能力有点相似？**

![](img/26dfdafcadd865e30820025cee9f064d.png)

再看另一个 **Agent**，Agent Smith，出自《黑客帝国》的史密斯探员，能力大约是：

1. 抓人

2. 打人

3. Ctrl+C,Ctrl+V,Ctrl+V,Ctrl+V,Ctrl+V,Ctrl+V,Ctrl+V,Ctrl+V,Ctrl+V,Ctrl+V……

跟能放火箭、能战斗的 Jarvis 相比——他只会出拳和开枪，所以我姑且认为他弱一点。

假如 Jarvis 代表了人类对未来 Agent 想象的高标准，那么他和 GPT 之间可能隔了 n 个 Agent Smith，**GPT** 和他们相比基本就是 Baby：

![](img/11b483ed7b5f61b198250f3a4d849f50.png)

当然，这个 Baby **Agent** 也有不少能力。

![](img/0c7109c9137803f89dac0a63bc01f95e.png)

Lilian Weng 是 OpenAI 的应用人工智能研究负责人，也是 GPT-4 的开发者。

![](img/4fe04c8f4c09b2fcea8e2233b2ab5c9c.png)

她在个人博客文章《大语言模型驱动的自动智能体（Agent）》中，阐述了 OpenAI 构想中的 **Agent** 系统：

![](img/da026f530fd1f82dec5318bdc4358f3b.png)

“大型语言模型的潜力不仅仅在于生成流畅的文本、故事、论文和程序；

它还能被视为一个强大的通用问题解决工具。”

对比开头提到的计算机领域通用版本，Lilian 进一步具体化了 **Agent** 的能力模型：

![](img/33bc3944f613a27fc8926afcaa6562df.png)

在 Lilian 看来，**Agent** 的能力被具象为三大类：

**1. 规划**

**2. 记忆**

**3. 使用工具（工具+行为 ****Action****）**

你可能记得——在早先的 **GPT-4** 里，画图工具 Dall-E、Bing 搜索、插件和代码解释器，都需要切换不同的会话/窗口才能实现。

后来 **GPT-4** 变成了 **GPT：All-Tools**，可以在一个会话中，依据用户需求和上下文自主选择工具，并执行行动——这个行动，就是 OpenAI 所定义的“**Action**”，如下图：

![](img/47ec3d621da7b7ac2458fc9efb019337.png)

当你让它搜索或作画时，**GPT** 会先考虑如何使用工具，接着会出现一个小图示，告诉你它正在尝试调用工具完成任务。

![](img/52e89f4a3d95de611b353f4a02fa7ec3.png)

到现在，你应该能搞清楚 **AI-Agent**、**GPT** 和 **Action** 之间的关系了：

**GPT**（All-Tools，也就是当前大家正在开发的“GPTs”），是 OpenAI 交出的关于传统 **Agent** 定义的一份答卷——它具体描绘了在大语言模型（LLM）驱动下 **Agent** 系统的落地方式。

简单说：采用 LLM 驱动，通过外部 API 获取信息并执行行动（**Action**），这也是本文后半部分所说的 **Action** 定义，如下：

## 先配置 Webpilot Action

![](img/b722f15f321824d7a61de0ff88ba8539.png)

如果想挑一个最容易上手的 Action，**Webpilot** 应该是首选：

![](img/f1e44bb3cc454f61f54ad6ccf95eb78a.png)

它能让你的 GPT 支持比原本的“WebBrowsing”更实时的联网功能，同时还能抓取网络上的文本和部分链接，用法也很简单，只需 30 秒：

**第一步：**在新建的 GPT 里取消勾选 **WebBrowsing**，因为两者的作用都是让 GPT 访问网络资源，不取消勾选可能会有冲突。

![](img/893bda9c8dcfe4dc34d0a81622dcaab3.png)

**第二步**，点击添加 Actions（Add actions）：

![](img/47338448def90968377ee70350dbb5c9.png)

**第三步，**点击 import from URL，填入：[https://gpts.webpilot.ai/gpts-openapi.yaml](https://gpts.webpilot.ai/gpts-openapi.yaml)

![](img/9fabc2f01f9b1a2ff31bbdb30df79166.png)

这时你会发现 Schema（组织和结构）区域出现了一大段文字，暂时不用管。接着在最下方的隐私政策（Privacy Policy）里填入：[https://gpts.webpilot.ai/privacy_policy.html](https://gpts.webpilot.ai/privacy_policy.html)，如下图所示：

![](img/70ed727f5b8ebc9673be790b69fc4e2c.png)

随后点击左上角返回保存即可。你甚至不需要编写 Prompt，直接保存就能开始使用。

可以测试一下效果：

![](img/60dd76caeab30c421eb541d20d3893d2.png)

我们可以问同样的问题：“保亭有哪些正在上映的电影”。

Webpilot 和 GPT-4 自带搜索一样，都会先搜索找到豆瓣电影页面，再把页面内容总结给你。只不过 GPT-4 的内容相比之下明显不够完整，而 Webpilot 版本能返回 15 条电影结果。

![](img/9df7e48fdedf07205a5b32b9317a2cd0.png)

![](img/f366f453b4ba9f4165f2519a4364a7b6.png)

因此，当你在 GPT 中加入 Webpilot 后，绝大部分网上的文本都能作为原材料被进一步加工。比如，你可以用下面的 Prompt 做一个菜谱助手，让它先搜索，再处理信息：

但 Webpilot 的短板也很明显——**它只能读取网页的纯文本内容**。

如果我们想要更进一步，比如获取更精确的信息和内容，那就需要自己动手制作 Action 了。

## 再编写自定义 Action

你有没有试过问 GPT 某部电影讲了什么？比如：**“奥本海默”这部电影讲了什么？**

![](img/7449ac5bb4350f1e647622955e567b9d.png)

GPT-4 会这样回答：包含概览、开头、展开、总结，非常典型的 GPT 风格回复，而且你能看到链接里有蓝色的引号，说明这是通过 Bing 搜索后获得的知识。

再看另一个版本：这是我制作的一个“**找电影**” GPT Demo：

![](img/c7dbf75e6ad0de6acfa7728f2aa11c9a.png)

感觉如何，是不是看起来丰富多了？除了电影信息，还有背景知识、主视觉图，当然还有用户评论。

![](img/1dc2f6fbcb1802109decdef13f17f7eb.png)

和上一个相同的地方是：顶部也有一个和 GPT 使用搜索及作画时类似的小图示，“**Talkto**”，意为和某人聊天——**它在和谁聊天？**

在回答这个问题之前，我们先看一下 Prompt：

使用中文对话，当用户想找电影时，输出以下内容：

- 详细介绍和主视觉图（取自 'backdrop_path'）

- 主要剧情

- 观影前需要了解的背景和知识

- 搜索网上的评论并总结，你可以使用 webpilot 来寻找

你可能注意到了，这里面有两个英文单词：

![](img/dff7aed9a75b20e683713ba07cc22f58.png)

它们分别对应了我在 GPT 中设置的两个 Action：一个代表 themoviedb 的某条数据，一个代表使用 webpilot 这个工具。

**[api.themoviedb.org](api.themoviedb.org)**

看起来是不是像个网址？没错，这就是一个网址：

**api.\*\*[themoviedb.org](themoviedb.org)**

![](img/62e2e93ff675e3927314609d42c72e87.png)

[themoviedb.org](themoviedb.org) 是一个电影数据库，api 是它的二级域名——就像门牌号一样，让 GPT 能到这里取数据，也就是刚才 “Talkto” 的对象。

接下来，我教大家如何快速上手这个 Action。

## 搭建“找电影” GPT

![](img/ff627bede9939732a7d06ad0b610c503.png)

因为调用 TMDB 是需要 API KEY 的，所以我们需要先前往 [themoviedb.org](themoviedb.org) 注册并申请一个 API KEY。注册后，还需点击邮箱验证邮件里的链接才能使用，注册流程这里就不赘述了。

![](img/58a6211fba4b58f5f9a77e7436175cfb.png)

![](img/d295a91c648805fb753b7ae5ad64b01d.png)

注册完成后，依次点击右上角头像 - 账户设置 - API - 请求 API 密钥 - click here

![](img/31a08819d94f31f9057d32478742f92c.png)

选择 Developer 开发者，将协议拉到最底部然后 Accept 接受。

![](img/db13c7e77322c5c94edcc6ea3d2ebe90.png)

使用类型：**网站**。应用名称随便填，URL 填 ChatGPT 官网即可，简介必须用英文写，下面除了邮箱外（因为要接收验证码），大致填写提交即可，支持中国手机号。

![](img/68316b46d1a32872695dec2eab0c9717.png)

填完后就能获得 **API 密钥** 和 **API 读访问令牌** 了，找个小本本先记下下面的 ‘**API 读访问令牌**’ 备用。

### 构建 GPT

新建一个 GPT，名称和描述随便写，**Instructions** 使用以下内容：

使用中文对话，当用户想找电影时，输出以下内容：

- 详细介绍和主视觉图（取自 'backdrop_path'）

- 主要剧情

- 观影前需要了解的背景和知识

- 搜索网上的评论并总结，你可以使用 webPilot 来寻找

添加一个上一步的 Webpilot Action。

继续添加一个新的 Action，在 **Schema** 里粘贴以下内容：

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

点击 **Authentication** 的齿轮，勾选 **APIKEY，Bearer。**

![](img/ecb2069bbd357582e2f9499693dbacfc.png)

在中间的 API KEY 栏填入你之前记在小本本上的 **API 读访问令牌**，点击 Save 保存。

最后，在 **Privacy policy** 里填入：[https://www.themoviedb.org/privacy-policy](https://www.themoviedb.org/privacy-policy)

如果你配置没错，GPT 的内容应该如下：

![](img/c7d20d9833b7795b13d1fa7d5d75c44e.png)

完成！保存你的 GPT，输入一个电影试试看，如果有用，可以在评论区留言。

## Action 背后的原理

![](img/8f38bcf4db5198ae48a96c8002460c6a.png)

大家每天使用🛰️、看视频、通过新闻获取信息，都知道是因为“上网”，是因为我们接入了“互联网”才能获得这些信息。

当你在使用线上产品——也就是网上的服务时，不同软件和服务之间就靠 API 接口来进行主要的数据交换。

![](img/47d89fb62a040e23450aa85768ef9faa.png)

API 就像是一个信差，它接受一端的请求，告诉对方系统你想要做什么，然后把返回的信息发回给你。

![](img/663a54df8a031b3e4edf464d81fbc2da.png)

在这个例子里，GPT 就通过预先配置的 Action 中的 TMDB API，获取了电影相关的专有信息。

![](img/829271ec15625087cfde37143b8cbf73.png)

当我问 “奥本海默” 这部电影讲了什么之后：GPT 识别到了我的意图，按照 Prompt 执行第一个任务。

![](img/310dfc9e7ad01952688057b10729e7e8.png)

使用 Action 去 The Movie DB 寻找相关数据，从数据中取出 **backdrop_path** 这个数据作为主视觉图，然后处理剧情数据、生成背景知识。

最后使用 **webpilot** 搜索评价，返回整理后的数据，也就是最终你看到的结果：

![](img/7049db4b69e55532e19442d889d90cdc.png)

接下来，我们继续深入 GPT Action 的配置项：

![](img/66b82e633ac23e4c8aaaa04c12331b7a.png)

配置一个 Action，你需要：

1.  **Schema**：（下图）通过导入或者直接填写，相当于给 Baby GPT 的一个 **📓 操作手册**，告诉它 **可以去哪、干什么、需要准备什么。** 这个示例的版本很简单，真正的会更复杂一些。

![](img/a4c20b0f90fece888b0241f9b4aab759.png)

# GPT Action 配置实操指南：从零接入外部数据

![](img/f8781c889c8b4472df10ed59055c0003.png)
Schema 提交之后，系统会自动生成一份可执行操作列表，这个列表称作 Availableactions。它覆盖 operationId、请求方式 get 以及对应路径。把整套接口说明当成操作手册，Availableactions 里收录的就是全部可用指令。

![](img/c27309a9dae8a2244a0bb0cc25e6b9aa.png)
Authentication 即身份验证，可以把它看作出入凭证。没有这个凭证，请求就无法通过校验，也就获取不到数据。

![](img/6d1443a9f0b4c22c020b6e40bd453d2d.png)
Privacypolicy 是用户隐私条款。因为 BabyGPT 会把用户的需求发送到外部服务器，所以必须附上一份数据保护声明。这类页面通常放在页面底部，直接把对应的链接粘贴进去即可。

接下来，拆解一下 Schema 的构造：

![](img/56cde1ce4baea0c41e26ced016105950.png)
看到这里觉得头晕，很正常。这涉及前端开发的知识，我们目前还没在认知里建立起相关的对应关系。

![](img/dcd88c4b79937ef7f8a4af5f5275d080.png)
下面这个界面一看就知道是什么——一个电影检索结果页，搜索词是“奥本海默”，呈现了两笔记录，每条都包含海报、片名、上映日期、简介。页面地址是这样的：https://www.themoviedb.org/search?query=奥本海默

![](img/e2e2ae2895e888d9d5427b4065a61479.png)
先聊域名：网站域名是 www.themoviedb.org。它相当于网络坐标，标明网站在互联网上的位置。在这里，它指向 themoviedb.org 站点，用来定位和访问。为了方便对照，我把完整网址和 Schema 里红框标注的部分放在一起比对。你会发现两者并不完全一样，原因在于一个面向普通访客，另一份面向开发者，有点像 ChatGPT 网页端与 ChatGPT API 的区别。

![](img/c9889e4a93fa2e2620c9b650181ab3e0.png)
再说路径：/search。这个路径用于指向网站上某个具体页面的位置。在这个例子里，它通常就是检索功能入口。

![](img/476294eed20b819217bd2300431b93a7.png)
query 是一个检索参数。“query”代表参数名称，“奥本海默”是赋给它的值。完整网址的完整含义是：访问 themoviedb.org 上的检索功能，执行关键词为“奥本海默”的查询，也就是说我想找一部名为“奥本海默”的电影。

编写提示词时，有些人喜欢用等号以及冒号，本质上都是变量写法。请牢记这种感觉，后面还会反复用到这个概念。

![](img/203cd54f46ac57ecf20f8e557463abcd.png)
换句话说，刚才 TMDB 的动作实际上就是打开了上面这个网址，传入 query 以及 language 两个参数，发起请求，然后获取数据，过程如下：

![](img/57c93bfdcdc07dfe9178aa69fbd86a0d.png)
虽然我们大致明白 GPT 发送请求的机制，但可能还有一个疑问：我该到哪里发请求？检索参数又该怎么填？答案是：查阅 API 文档。

![](img/25786c85994b2db0ac14c83066d7d08c.png)
直接到官网查找即可。API 的使用规范通常写在技术文档页面或专门的 API 文档里。从 TMDB 主页的“更多”入口进去，其他网站大体相同。本次示例用到的是 TMDB 的电影检索接口，文档地址是：https://developer.themoviedb.org/reference/search-movie，该页面的内容如下：

![](img/62ef441feb3b61a344b92adce93471db.png)
API 文档会非常详细地说明如何使用接口。左侧导航栏里还有很多其他 API，我们先不关注，先看右侧部分，图片可以点击放大查看。

![](img/8bfccfd5119422355c6792584ae24ddd.png)
页面右上角的认证区域，可以看到你的 API 令牌，也能看到和设定档里一致的部分，包含 url、请求方式 get（红框标注），要用到的检索参数，一个是 query（蓝框），另一个是 language（黄框）。这个 API 的功能是：根据电影的原名、译名或别名进行检索。——输入 query 关键词，请求成功后，就会返回匹配的电影列表。

![](img/b745437c427b434e46c7250351a973b6.png)
右侧 RESPONSE（响应）区域呈现了请求后返回的数据示例。左边的 query 框中填入“奥本海默”，language 填 zh-CN，点击“Try it”，紧接着就会“啪”地跳出一大段资料。

![](img/323b25a13d82fdcdc97c3505b71248d5.png)
这种数据格式为 JSON。只需知道，这种写法方便程序读写，显得略显复杂，但仔细观察会发现，这个数据结构其实和之前的脑图大致相同。是否记清之前提到的键值对？

![](img/7c116122dc70c250618860200bced524.png)
可以看到呈现了两条结果，难道不很眼熟吗？没错，API 获取的资料和网页结果列表页基本一致。区别在于，网页拿到资料后做了样式美化，而原始资料更加原始。

![](img/14e35edf0bd52ff15876ed951db79e14.png)
这是第一条结果的资料，对应界面里的内容。你会发现展示的字段比页面看到的要多——这是因为有些资料虽然不在前端显示，但被保留下来用于支持筛选功能。

![](img/c5774a84d1d2e5024498f6ece76c0481.png)
请留意此处呈现了“backdrop_path”，是否记清先前的提示词是如何编写的？“取出 backdrop_path 这个字段用作主图”。这里是一个图片地址，只是后半段。就像拼图一样，只有两半拼在一起才是完整图片链接。

![](img/3fe0c2d28aaa85fed2c1cf7dfc8c0670.png)
TMDb 官方 API 文档（https://developer.themoviedb.org/docs/image-basics）里说明了如何拼接出完整图片链接：

![](img/2aee8584195fa5315763f9cd454ffe20.png)
但因为 BabyGPT 已经是个经验丰富的 GPT 了——事实上，它已经内置了 TMDb 平台的训练资料（好比口袋里已经揣着半张地图）——所以即使你不特别说明，它也能自行拼出完整图片链接。

![](img/4d13dcfa506f0e73447507bdb5867318.png)
对于一些它不太了解的 API，仍须在提示词里告诉它该怎么使用。比如说，其余资料也可以用类似方式让 ChatGPT 处理，比如让它列出：上映日期 'release_date'、评分 'vote_average'、评分人数 'vote_count'：

![](img/286f33e006d82b562237b2e0e0bce4e8.png)
它能够很好地完成对资料的处理。当然，既然 BabyGPT 已经足够成熟，如果返回资料的字段标识本身就明明白白，你可以在提示词里直接要求它输出，无需输入具体的字段标识，它会自行识别。

![](img/770eeeaa4db086d8fbe048a33440fd9b.png)
最后，把 Action 的操作流程梳理如下：

![](img/591a660ee47f1be203a5ea359c4e208b.png)
1. 首先，构思哪类 GPT，以及是否需要外部数据——这两步先后顺序无关紧要；
2. 接着，前往你需要的外部数据源查找 API 文档，或者根据需求自行开发一个 API，亦可找现存可用的 Action；
3. 最后，根据 API 文档，编写 Action 中的 Schema，以及 Prompt（定义如何处理获取后的信息）。

**结语**

![](img/646744d17eb10d9835f67e951da2e4df.png)
回顾一下：今天我们从 AI 领域中的“智能体与动作”聊起，接着介绍 OpenAI 所定义的智能体（Agent）能力框架。

随后，我们详细聊了 ChatGPT 里的动作（搜索、绘图、代码运行工具），以及 GPT 产品线里各种各样的动作。采用一个新手友好的 ActionWebpilot，能来访问网页并获取实时文本内容。

最后，我们初步认识了 API 的概念，以及 GPT 如何开展交互与外部数据。

如果你对动作机制颇感兴趣，可沿以下方向继续深入：

1. 系统学习 API 知识
2. 在网上查找可用的 API 进行练习
3. 挖掘 GPT Action 潜力

下面是本人认为相对新手友好的知识框架，但大家也知道：很难只在单次分享或一篇内容中就掌握完整的动作相关知识。

学习虽然没有终点，但设有分阶段目标。

大家可以通过后续看到的不同教程与资料，识别知识里的共性与关联逻辑，继续深化对这个主题的理解，构建个人的知识体系。

感谢你能看到这里。