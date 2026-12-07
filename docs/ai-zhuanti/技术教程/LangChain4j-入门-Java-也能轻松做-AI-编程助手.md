# LangChain4j 入门：Java 也能轻松做 AI 编程助手

> 文/鱼皮  
> 发布：2025-07-11 19:47:35  
> 原文：https://wx.zsxq.com/dweb2/index/topic_detail/5125828555215444

我是XXX。现在做 AI 应用，已经成了不少开发者提升竞争力的重要加分项。此前我用 Spring AI 陪大家做过一个开源智能体项目：https://github.com/liyupi/yu-ai-agent 。这一回，换到另一个常被拿来对比的 Java AI 框架——LangChain4j，带你快速跑通。

这套教程不讲空理论，而是借一个编程助手项目，把 LangChain4j 的常用能力和关键特性串起来。跟完以后，你收获的不只是框架知识，还多了一段能写进简历的实践经历。

全文篇幅不短，接近万字，建议先收藏；配着视频看会更顺。  
视频教程：https://bilibili.com/video/BV1X4GGziEyr  
项目源码：https://github.com/liyupi/ai-code-helper

## 先把需求说清楚

我们要做的助手，能回答编程学习、项目实践、求职面试等疑问，并给出建议，覆盖：

1. 学习路线怎么定  
2. 项目怎么选、怎么练  
3. 求职流程如何准备  
4. 高频面试题如何拆解  

![](img/48c1bf8dd8c277f58024f22c6cad3d85.png)

落地时，先得让模型能正常聊天，并记住前后几轮；进阶一点，可让它调用工具联网查资料，也能挂接自有知识库，把经验沉淀进去。

![](img/e26e56c93d604ca6b1dff379e9038513.png)

若全部手写，成本并不低，所以借助开发框架提效更划算。

## LangChain4j 是什么角色

Java AI 圈里，Spring AI 与 LangChain4j 都常被提及。两者都备好了可直接调用的 API，覆盖对话记忆、结构化返回、RAG 知识库、调用工具、MCP、SSE 流式返回等常见能力。

实际用下来，概念和写法有相似之处，插件生态也都能配合 Spring Boot。编码细节和手感有差别，好坏更多取决于个人习惯。

怎么选？先跟我用 LangChain4j 做完项目，最后你自己就有答案。

## 开始搭项目

### 初始化工程

用 IDEA 新建 Spring Boot 工程，JDK 选 21；虽然 17 也能跑，但 21 更稳。

![](img/17457d654cc47ccd44771aed27b3dc84.png)

依赖用 Spring Boot 3.5.x，勾选 Spring MVC 和 Lombok。

![](img/15c00ce10b4fc0b0be8ce762abc3bf2f.png)

建好后把配置后缀改成 yml。

![](img/3f2737f24158c861ba2c481ffae78603.png)

建议再建 application-local.yml，放本地敏感项，并写进 .gitignore，别误传公开仓库。

### 先跑通对话：ChatModel

ChatModel 是与模型交互的底层入口。先加一个模型依赖，这里用阿里云百炼的整合包，版本 1.1.0-beta7，便于 Spring Boot 接入。然后去百炼控制台拿 key，别外泄。

![](img/61fecd4dc60048443e1193eb9bb5fb52.png)

配置里写模型名和 key；追求效果选 qwen-max，想平衡效果、速度和成本就选 qwen-plus。

![](img/8c17c5114ded977906e6ec5b54d737ab.png)

也可以不走自动装配，用 builder 手动造对象，参数如 apiKey、modelName、temperature、maxTokens 等按需设置；LangChain4j 里这种写法很常见。接着写 AiCodeHelper，注入 qwenChatModel，做一个简单 chat 方法，借助 Lombok 打日志。再补一个测试类，向模型问好。

![](img/e678baba5a64eeb789194df37c63e8df.png)

若 Lombok 报找不到符号，去 IDEA 注解处理器设置里改用项目内 Lombok。

![](img/3d27e1ee4ce14351fd240a2a285dfc8d.png)

调整注解处理器配置后，再试一次。

![](img/b7a2550c19b24f83cba03a5cf94d7ca9.png)

### 多模态：消息里塞图片

多模态指模型能同时理解或生成文本、图像、音频、视频、PDF 等不同数据。

![](img/de8b5d467f0461c4d3e2986bc6d3c486.png)

LangChain4j 允许在用户消息里附带媒体资源。

![](img/e76d132ff85c429168897027e7a7a6e1.png)

先写一个可接收自定义 UserMessage 的方法，再写测试传入图片，例如 codefather logo。

![](img/6f8ba6720dcc64fff5ecb2b1661d8aa0.png)

![](img/82d5b4f5f67afa4d3ca6f267f7e207a4.png)

但 qwen-max 当时并不能直接读图，说明关键不在编码，而在模型本身是否具备该能力。官网有模型能力表，最终仍要实测。

![](img/01b54db439473c01470d090ef8703089.png)

框架对多模态适配还在完善，容易踩坑，先了解用法即可，也可换 OpenAI 等模型试试。

### 系统提示词：先定人设

系统提示词是对用户不可见的规则，用来约束模型行为与角色边界，相当于告诉它“你是谁、能做什么”。本项目可这样设定：

你是编程领域的小助手，帮助用户解答编程学习、项目实践和求职面试相关的问题，并给出建议。重点关注四个方向：规划清晰的编程学习路线、提供项目学习建议、给出求职全流程指南、分享高频面试题和面试技巧。请用简洁易懂的语言回答，帮助用户高效学习与求职。

![](img/51e5a94464e90b78e7ecb494d4815131.png)

使用方式很简单：构造系统消息，与用户消息一起发给模型。改造 chat 方法即可。

![](img/c722307d26c23675716cbf8dfe14c809.png)

再跑测试，预设就生效了。

### AI Service：声明式更省事

在学更多特性前，先认识 LangChain4j 的核心开发范式 AI Service。它把 AI 应用抽象成服务，提供更高层、更好用的 API。

#### 基本用法

先加 langchain4j 1.1.0 依赖，然后定义接口，用 @SystemMessage 写提示词；提示词太长，可放到 resources/system-prompt.txt，再用 fromResource 引用。接着写配置工厂，通过 AiServices.create 生成实现。底层靠 Java 反射做代理，自动完成入参与出参转换，我们只写接口和注解。写测试调用，Debug 后能看到代理类生成，提示词也起作用。

![](img/223f03ee328149e2466e199a13743960.png)

#### 交给 Spring Boot

如果不想手写 create，可引入 langchain4j-spring-boot-starter 1.1.0-beta7，并给服务加 @AiService，容器会自动创建实例。

先给一个精简的声明式接口示例：

```java
@AiService
interface Helper {
  @SystemMessage(fromResource = "role.txt")
  String ask(String q);
}
```

启用前，把旧工厂类上的 `@Configuration` 注释掉，避免重复装配；再跑测试，链路正常：

![](img/51437048e2c33c9c1d17aa28f0ebc43a.png)

这种写法省事，但参数空间有限。我更建议自行组装服务，后续扩展也沿此模式。

### 上下文连续：ChatMemory

聊天记忆就是让模型接住前文，保持多轮连贯。这是智能应用中的常见能力。

手写需要维护历史、控制长度、按用户隔离，较繁琐。

```java
Map<String, List<Msg>> box = new HashMap<>();
String reply(String q, String uid) {
  var list = box.computeIfAbsent(uid, k -> new ArrayList<>());
  list.add(new Msg("user", q));
  var text = list.stream().map(m -> m.role + ":" + m.text).collect(joining("\n"));
  var a = remote(text);
  list.add(new Msg("bot", a));
  return a;
}
```

#### 现成组件接入

LangChain4j 的 `MessageWindowChatMemory` 可限制条数，超出自动丢弃。构建时注入：

```java
var mem = MessageWindowChatMemory.withMaxMessages(8);
var svc = AiServices.builder(Helper.class)
  .chatModel(model).chatMemory(mem).build();
```

测试：

```java
svc.ask("我叫阿蓝");
svc.ask("我叫什么？");
```

Debug 可见消息序列：

![](img/aa25b723f4b37f0b5806d3d7d2ca8ff1.png)

结果说明记忆生效：

![](img/a25e9641808e3966c99ba97ae73b3fb5.png)

#### 进阶

默认存内存，重启丢失。可实现 `ChatMemoryStore` 落库。

![](img/47d3ebea9ce08e989c95e73c71991ef4.png)

多用户隔离，可加 `memoryId` 注解参数，调用传房间号：

```java
String ask(@MemoryId long room, @UserMessage String q);
```

构建时按编号创建：

```java
AiServices.builder(Helper.class)
  .chatMemoryProvider(id -> MessageWindowChatMemory.withMaxMessages(8)).build();
```

### 让模型按格式返回

把文本转换成 JSON、对象或列表，便于程序处理。

![](img/a39a5f8c368dfa15d3b535348300f99d.png)

三种路线：

1. 模型侧结构约束  
2. 提示词配合 JSON 模式  
3. 纯提示词  

默认第三种，在输入后追加格式要求。

```text
任务：抽取人员资料。
输出：仅 JSON。
字段：name、age、height、married、occupation。
规则：缺失 null；age 数字；married 布尔；无解释。
```

开发中通常改返回类型即可，框架自动转换。

![](img/2d66b0fe6a15550fe8ce9b911c59ef31.png)

示例：生成学习建议。

```java
@SystemMessage(fromResource = "role.txt")
Report report(String q);
record Report(String title, List<String> tips) {}
```

测试：

```java
var r = svc.report("我学编程两年半，请给我学习建议");
```

运行后对象化：

![](img/5f2df6133eef5a81c9ce94e9c4a28daa.png)

若 JSON 不稳，可用结构约束强制定义字段，可靠性更高。

```java
var fmt = jsonSchema("Person", required("name", "age", "height", "married"));
var req = chatRequest(fmt, q);
```

### 融合检索与生成：RAG

RAG 先查资料再生成，能缓解时效与幻觉。像回答前翻小抄，企业客服常用。

![](img/9ca96a4ccb9d6a8d94c1f6672b5b5c4b.png)

我放了 4 个文件到 `resources/docs`：

![](img/97acf9e136d795f2b52f0eb9624d0d34.png)

LangChain4j 三档：尝鲜、标准、进阶。

#### 尝鲜档

引入 easy-rag：

```xml
<dependency>
  <artifactId>langchain4j-easy-rag</artifactId>
</dependency>
```

流程：读文档、向量化、内存库、绑定检索器。

```java
var docs = load("docs");
ingest(docs, store);
var svc = AiServices.builder(Helper.class)
  .contentRetriever(from(store)).build();
```

默认齐全，适合快速验证。

#### 标准档

四步：读文档、切段、补文件名、自定义模型与检索器。

配置：

```yaml
embedding:
  model: <embedding-model>
  key: <KEY>
chat:
  model: <chat-model>
```

RagConfig：

```java
@Bean
ContentRetriever retriever(EmbeddingModel embed, EmbeddingStore<TextSegment> store) {
  var docs = load("docs");
  var split = paragraph(1000, 200);
  ingest(docs, split, embed, store, addFileName());
  return search(store, embed, 5, 0.75);
}
```

服务绑定：

```java
var svc = AiServices.builder(Helper.class)
  .contentRetriever(retriever).build();
```

接着补测试：

```java
@Test
void chatWithRag() {
    Result<String> result = aiCodeHelperService.chatWithRag("怎么学习 Java？有哪些常见面试题？");
    System.out.println(result.content());
    System.out.println(result.sources());
}
```

以调试模式跑一次，控制台会打印出被切开的文本块，可以看到相邻块之间留有一部分重复的内容：

![](img/4bff78ae6a5c4bc3fd4bdf5a16883b92.png)

再翻一下对话记忆，真正发给大模型的提示词一目了然——它已经被检索到的资料二次加工过了：

![](img/7f2808f9e1d0b2fa3c4162f51c3d1520.png)

![](img/dba02103cbece28ff20c98830b8e44f2.png)

模型吐出来的答复，质量也对得起这套流程：

![](img/2af28d338805490e7789d7fce47122ba.png)

#### 顺带把出处亮出来

如果能在答案下方标清楚"这段话是从哪儿来的"，读者对内容的信任度会明显提升：

![](img/eb81536b3612e478c734df144fa456ea.png)

这件事在 LangChain4j 里落地起来并不费劲：在 AI Service 的方法签名上把返回值套一层 Result，就能拿到包装后的对象，RAG 到底引用了哪些原文、这一轮烧了多少 Token，全都在里面。

```java
@SystemMessage(fromResource = "system-prompt.txt")
Result<String> chatWithRag(String userMessage);
```

对应的测试也顺手改一下，多打印几样东西：

```java
@Test
void chatWithRag() {
    Result<String> result = aiCodeHelperService.chatWithRag("怎么学习 Java？有哪些常见面试题？");
    String content = result.content();
    List<Content> sources = result.sources();
    System.out.println(content);
    System.out.println(sources);
}
```

跑起来就能看到，引用到的原文已经被取出来了：

![](img/14388b9e185e888e1d8b9f1df19f9169.png)

#### 想更灵活？上进阶版 RAG

到这一步，一套规规矩矩的 RAG 已经成型，日常场景基本够用。要是嫌标准版太死板，进阶版把查询转换器、查询路由、内容聚合器、内容注入器这些都塞了进来，整条链路被拆成可编排的流水线（RAG pipeline）。

![](img/05f918d1ad09b4bd92c7f1bd33303ca8.png)

流程编排完毕，最后交给 RetrievalAugmentor，再挂到 AI Service 上：

```java
AiServices.builder(xxx.class)
        ...
        .retrievalAugmentor(retrievalAugmentor)
        .build();
```

还有个容易被忽略的坑：前面图省事用的是内存向量库，于是每次重启都得把文档重新灌一遍、嵌入模型重新跑一遍，时间全耗在这上面。真做项目请换成独立存储，[官方已经对接了不少第三方实现](https://docs.langchain4j.dev/integrations/embedding-stores/)，我个人更偏向 PG Vector——现有的关系库装个插件就具备向量能力，附带的特性还很丰富。

![](img/34cbc5c9f344992eee83a037bcb83340.png)

### 让模型借工具办事 - Tools

所谓工具调用（Tool Calling），说白了就是给大模型开一扇外挂的门，让它去干那些自身能力覆盖不到的事。

人和它同理：光靠两只手摆不平的活儿，就打开工具箱找家伙。

工具的形式不受限，联网检索、打第三方接口、读外部数据、跑一段指定逻辑，都算。举个例子，用户问"上海今天天气如何"，模型脑内并没有这份数据，于是它转手去触发"天气查询工具"，把活干完。

有一点必须掰扯清楚：并不是模型那头的服务器替你跑了工具，也不是你把工具源码打包发过去让它执行。模型能做的只有提需求——"这步我需要 XX 工具"。真正动手的是我们自己的应用，跑完把结果递回去，它才接着往下推。

![](img/932dd83d95da8d8b4b16087b1f8f2184.png)

我们要的联网检索，正好可以走这条路。把需求收窄一点：让 AI 借 [面试鸭刷题网站](https://www.mianshiya.com/) 去找题。

做法不复杂，因为面试鸭的搜索页 **允许把关键词塞进 URL 参数**，剩下的交给 **Jsoup** 去解析页面、把题目清单抠出来就行了。

我爬我自己，属实有点魔幻。不过各位别学，账号很容易被风控掉。

![](img/eea4af9aed5bf264bbe6f5b4898df516.png)

第一步，把 Jsoup 拉进来：

```xml
<dependency>
    <groupId>org.jsoup</groupId>
    <artifactId>jsoup</artifactId>
    <version>1.20.1</version>
</dependency>
```

第二步，在 `tools` 包下写工具类，`@Tool` 注解一贴，工具就声明好了。这里有个务必上心的细节：**工具本身和入参的描述要认真写**，模型能不能挑对工具，全看这段文字。

```java
@Slf4j
public class InterviewQuestionTool {

    /**
     * 按关键词到面试鸭站点抓取对应的题目清单
     *
     * @param keyword 检索词，例如 "redis"、"java多线程"
     * @return 题目清单；抓取失败时返回错误描述
     */
    @Tool(name = "interviewQuestionSearch", value = """
            Retrieves relevant interview questions from mianshiya.com based on a keyword. Use this tool when the user asks for interview questions about specific technologies, programming concepts, or job-related topics. The input should be a clear search term.
            """)
    public String searchInterviewQuestions(@P(value = "the keyword to search") String keyword) {
        List<String> questions = new ArrayList<>();
        // 关键词先做编码，否则中文会出问题
        String encodedKeyword = URLEncoder.encode(keyword, StandardCharsets.UTF_8);
        String url = "https://www.mianshiya.com/search/all?searchText=" + encodedKeyword;
        Document doc;
        try {
            doc = Jsoup.connect(url)
                    .userAgent("Mozilla/5.0")
                    .timeout(5000)
                    .get();
        } catch (IOException e) {
            log.error("get web error", e);
            return e.getMessage();
        }
        // 题目藏在表格单元格的链接里，逐个取出
        Elements questionElements = doc.select(".ant-table-cell > a");
        questionElements.forEach(el -> questions.add(el.text().trim()));
        return String.join("\n", questions);
    }
}
```

第三步，把这个工具挂到 AI Service 上：

```java
// 构造 AI Service
AiCodeHelperService aiCodeHelperService = AiServices.builder(AiCodeHelperService.class)
        .chatModel(qwenChatModel)
        .chatMemory(chatMemory)
        .contentRetriever(contentRetriever) // RAG 检索增强生成
        .tools(new InterviewQuestionTool()) // 工具调用
        .build();
```

第四步，写个测试看看工具是否真的被用上了：

```java
@Test
void chatWithTools() {
    String result = aiCodeHelperService.chat("有哪些常见的计算机网络面试题？");
    System.out.println(result);
}
```

调试跑起来，模型确实伸手去抓了工具：

![](img/65adc29fd423af22740078958bc0d88a.png)

题目清单也顺利捞了回来：

![](img/2131ccba21d6a364cf61e816206b6f67.png)

从 Debug 面板还能看到，AI Service 已经把工具装载完毕：

![](img/79fc1b4fb3d8c960f213c6b2d88d99f9.png)

会话记忆里同样留有工具被调用的完整轨迹：

![](img/de5cffcc9bb0b5d8aac2d78149741b81.png)

最终输出和预想的一致：

![](img/866daf9d9839597f9358bacfb7cd673c.png)

上面演示的是最省事的一种写法——声明式。LangChain4j 其实还留了编程式的路子，不过我猜你不会有兴趣（除非要动态造工具）。

![](img/eb48c0f062a16da4c209b844667ab8b8.png)

工具的世界远不止联网搜索：读写文件、生成 PDF、调起终端、绘制图表，都是常见款。这些既能自己动手实现，也能借 MCP 直接拿来别人做好的。

### 换个思路：模型上下文协议 - MCP

MCP（Model Context Protocol，模型上下文协议）是个开放标准，它要解决的问题是让 AI 和外部系统打交道时不再各说各话。有了它，AI 接触外部工具、资源和服务的路径被统一起来，于是拿实时数据、跑复杂操作、跟既有系统对接，都有了固定套路。

打个比方，MCP 之于 AI 应用，相当于 USB 之于电脑。USB 让各种外设有了统一的插法，MCP 让模型接数据源和工具也有了统一插法。

![](img/60dcfd9d575d8e89872f2b34614724f2.png)

一句话概括：接上 MCP，AI 应用就能借用他人提供的服务把能力边界往外推，查地理位置、操作数据库、部署站点，甚至走支付，都不在话下。

刚才靠工具调用搞定了站内搜题，接下来换个玩法，用 MCP 实现 **全网检索**，这也是 MCP 最典型的落地场景之一。

第一步，去 MCP 服务市场翻一翻 Web Search，这里推荐 [下面这个](https://mcp.so/server/zhipu-web-search/BigModel?tab=content)，理由是它提供 SSE 在线调用，不必在本地折腾安装和启动，省心。

![](img/33442952a5c3b6508bfdd0d7589b068d.png)

不过得留个心眼，别人的服务通常要 API Key，计费方式多为按用量结算。

所以先去 [平台控制台把 Key 领了](https://www.bigmodel.cn/usercenter/proj-mgmt/apikeys)，后面要用：

![](img/4f5cdfd232ff8f5379f4291642bfe57e.png)

接下来是让程序用上这个 MCP 服务。这里有个不友好的地方：LangChain 对 MCP 的支持称不上完善，官方文档连该引哪个依赖都没写。我最后是翻开源仓库才找到的：

![](img/4a603efaa1cc7a6698b1a5d0812f3ad2.png)

依赖先加上：

```xml
<!-- https://mvnrepository.com/artifact/dev.langchain4j/langchain4j-mcp -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
    <version>1.1.0-beta7</version>
</dependency>
```

配置文件里补一项 Key：

```yaml
bigmodel:
  api-key: <Your Api Key>
```

接着新建 `mcp.McpConfig`，照官方套路先和 MCP 服务握上手，再把 McpToolProvider 这个 Bean 造出来：

```java
@Configuration
public class McpConfig {

    @Value("${bigmodel.api-key}")
    private String apiKey;

    @Bean
    public McpToolProvider mcpToolProvider() {
        // 与 MCP 服务建立通讯
        McpTransport transport = new HttpMcpTransport.Builder()
                .sseUrl("https://open.bigmodel.cn/api/mcp/web_search/sse?Authorization=" + apiKey)
                .logRequests(true)  // 打开日志，细节看得更清楚
                .logResponses(true)
                .build();
        // 造一个 MCP 客户端
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .key("yupiMcpClient")
                .transport(transport)
                .build();
        // 从客户端把工具取出来
        McpToolProvider toolProvider = McpToolProvider.builder()
                .mcpClients(mcpClient)
                .build();
        return toolProvider;
    }
}
```

提醒一句，上面走的是 SSE 通道。若你选择用 npx 或 uvx 在本地把 MCP 服务拉起来，得先装好相应工具，再用下面这段建立连接：

```java
McpTransport transport = new StdioMcpTransport.Builder()
        .command(List.of("/usr/bin/npm", "exec", "@modelcontextprotocol/server-everything@0.6.2"))
        .logEvents(true) // 想把流量打进日志就打开
        .build();
```

最后，在 AI Service 里把 MCP 工具也带上：

```java
@Resource
private McpToolProvider mcpToolProvider;

// 构造 AI Service
AiCodeHelperService aiCodeHelperService = AiServices.builder(AiCodeHelperService.class)
        .chatModel(qwenChatModel)
        .chatMemory(chatMemory)
        .contentRetriever(contentRetriever) // RAG 检索增强生成
        .tools(new InterviewQuestionTool()) // 工具调用
        .toolProvider(mcpToolProvider)      // MCP 工具调用
        .build();
```

配套测试：

```java
@Test
void chatWithMcp() {
    String result = aiCodeHelperService.chat("什么是程序员鱼皮的编程导航？");
    System.out.println(result);
}
```

跑完之后翻日志，检索的全过程都记录在案：

![](img/e9b7988121a9f914ba072152d3b43c1d.png)

MCP 服务确实起作用了，答案里的内容来自线上检索：

![](img/b97d7850fce6f21e54e7d6b83d84aa2b.png)

顺带一提，官方文档目前还没给出用 LangChain4j 写 MCP 的做法，而且现阶段用 Java 去开发 MCP 也不算推荐选项。

### 加上一道闸门 - Guardrail

护轨这名字我个人觉得起得一般，理解成拦截器就行。它分两类：输入护轨（input guardrails）与输出护轨（output guardrails），一个卡在请求发出之前，一个卡在响应回来之后，中间可以塞各种附加动作，比如调模型前先做鉴权，调完顺手记日志。

![](img/84fa161589372f98ebe7caee18ff0d80.png)

那就拿敏感词练个手：请求还没送到模型那儿，先过一遍词表，命中就直接拦下。

新建 `guardrail.SafeInputGuardrail`，把 InputGuardrail 接口实现掉：

在 LangChain4j 里给模型加一层输入检查，思路并不复杂：先把用户发来的文本统一转成小写，再按非字母数字符号切开，逐个单词和敏感词库比对。只要命中，就立刻返回拦截结果；没命中，就放行。下面的示例把 `kill` 和 `evil` 设为禁用词。

![](img/2b28fe1fdb653de5f844c1a269ac2eab.png)

接下来，把这个检查器挂到 AI 服务接口上。接口上加上 `@InputGuardrails({SafeInputGuardrail.class})`，同时保留普通问答和报告生成两个入口，并定义学习报告的数据结构。

```java
@InputGuardrails({SafeInputGuardrail.class})
public interface AiCodeHelperService {
    @SystemMessage(fromResource = "system-prompt.txt")
    String chat(String userMessage);

    @SystemMessage(fromResource = "system-prompt.txt")
    Report chatForReport(String userMessage);

    record Report(String name, List<String> suggestionList) {
    }
}
```

为了验证效果，可以故意写一条带敏感词的测试用例，比如让模型处理 `kill the game`。

```java
@Test
void chatWithGuardrail() {
    String result = aiCodeHelperService.chat("kill the game");
    System.out.println(result);
}
```

运行后可以看到，请求会在进入模型前被拦住，并抛出异常：

![](img/61c7cb5e72d4b04fe4846e08c788bff0.png)

如果输入内容没有触发敏感词，流程就会正常走通：

![](img/dcd59608e8e3f0163891ef3f8877c8e5.png)

除了检查用户输入，也可以再加一层输出检查，对模型返回的内容做二次校验。

### 日志与可观测性

过去我们习惯靠 Debug 看程序运行情况，这种方式在本地临时排查还行，但放到生产环境显然不合适。官方专门提供了[日志](https://docs.langchain4j.dev/tutorials/logging)和[可观测性](https://docs.langchain4j.dev/tutorials/observability)方案，方便我们定位问题、观察调用细节。

#### 打开日志

开启日志并不麻烦。可以在创建模型时打开开关，也可以在 Spring Boot 配置里声明。开启后，请求和响应内容都能打印出来。

```java
OpenAiChatModel.builder()
    // 其他配置
    .logRequests(true)
    .logResponses(true)
    .build();
```

```yaml
langchain4j.open-ai.chat-model.log-requests = true
langchain4j.open-ai.chat-model.log-responses = true
logging.level.dev.langchain4j = DEBUG
```

不过，并不是每个 ChatModel 都支持这套日志能力。比如实测下来，`QwenChatModel` 就不支持。遇到这种情况，就只能转向可观测性方案。

#### 自定义观测监听

更灵活的方式，是自己写一个 Listener，把 ChatModel 的请求、响应和异常信息都捕获下来。

新建 `listener.ChatModelListenerConfig`，用于输出三类关键信息：

```java
@Configuration
@Slf4j
public class ChatModelListenerConfig {
    @Bean
    ChatModelListener chatModelListener() {
        return new ChatModelListener() {
            @Override
            public void onRequest(ChatModelRequestContext requestContext) {
                log.info("onRequest(): {}", requestContext.chatRequest());
            }

            @Override
            public void onResponse(ChatModelResponseContext responseContext) {
                log.info("onResponse(): {}", responseContext.chatResponse());
            }

            @Override
            public void onError(ChatModelErrorContext errorContext) {
                log.info("onError(): {}", errorContext.error().getMessage());
            }
        };
    }
}
```

但如果目标模型是 `QwenChatModel`，只声明 Listener 可能不会生效。这时需要手动创建一个自定义的 Qwen 模型实例。

新建 `model.QwenChatModelConfig`，在构造 ChatModel 时把 Listener 绑进去：

```java
@Configuration
@ConfigurationProperties(prefix = "langchain4j.community.dashscope.chat-model")
@Data
public class QwenChatModelConfig {
    private String modelName;
    private String apiKey;

    @Resource
    private ChatModelListener chatModelListener;

    @Bean
    public ChatModel myQwenChatModel() {
        return QwenChatModel.builder()
            .apiKey(apiKey)
            .modelName(modelName)
            .listeners(List.of(chatModelListener))
            .build();
    }
}
```

之后，把项目里原来注入的 `ChatModel` 改成 `myQwenChatModel`，避免与 Spring Boot 自动装配的实例发生冲突。

再次发起调用，就能看到更完整的请求、响应和异常信息了：

![](img/4f04c02db4cae53fae3ff61fe06c5235.png)

### 让 AI 对外提供服务

到这里，AI 能力基本已经具备，但目前还只能在本地跑。要真正交给前端使用，还需要把它包装成一个可访问的服务接口。

普通业务接口通常是同步返回，但 AI 对话类场景往往需要较长时间生成内容。如果一直让用户干等，体验会很差。更合适的做法，是采用 SSE 实时推送内容，让回答像打字机一样逐字出现，交互感受会好很多。

#### 用 SSE 做流式接口

LangChain4j 支持两种流式输出方式。需要注意的是，流式模式下不能使用结构化输出。

第一种是让对话方法返回 `TokenStream`，并配置流式模型。

```java
interface Assistant {
    TokenStream chat(String message);
}

StreamingChatModel model = OpenAiStreamingChatModel.builder()
    .apiKey(System.getenv("OPENAI_API_KEY"))
    .modelName(GPT_4_O_MINI)
    .build();

Assistant assistant = AiServices.create(Assistant.class, model);

TokenStream tokenStream = assistant.chat("Tell me a joke");
tokenStream
    .onPartialResponse((String partialResponse) -> System.out.print(partialResponse))
    .onRetrieved((List<Content> contents) -> System.out.println(contents))
    .onToolExecuted((ToolExecution toolExecution) -> System.out.println(toolExecution))
    .onCompleteResponse((ChatResponse response) -> System.out.println(response))
    .onError((Throwable error) -> error.printStackTrace())
    .start();
```

我更推荐第二种方式：用 `Flux` 替代 `TokenStream`。如果你熟悉响应式编程，应该会很快上手。只要让 AI 对话方法返回 `Flux<String>` 即可。

```java
interface Assistant {
    Flux<String> chat(String message);
}
```

先引入响应式依赖：

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-reactor</artifactId>
    <version>1.1.0-beta7</version>
</dependency>
```

接着，为 AI Service 增加一个流式方法，并顺便支持多用户会话记忆：

```java
// 流式对话
Flux<String> chatStream(@MemoryId int memoryId, @UserMessage String userMessage);
```

因为要用到流式模型，还需要补一段配置：

```yaml
langchain4j:
  community:
    dashscope:
      streaming-chat-model:
        model-name: qwen-max
        api-key: <Your Api Key>
```

构建 AI Service 时，把普通模型和流式模型都注入进来，同时补齐会话记忆、检索增强、工具调用等能力：

```java
@Resource
private StreamingChatModel qwenStreamingChatModel;

AiCodeHelperService aiCodeHelperService = AiServices.builder(AiCodeHelperService.class)
    .chatModel(myQwenChatModel)
    .streamingChatModel(qwenStreamingChatModel)
    .chatMemory(chatMemory)
    .chatMemoryProvider(memoryId -> MessageWindowChatMemory.withMaxMessages(10)) // 每个会话独立存储
    .contentRetriever(contentRetriever) // RAG 检索增强生成
    .tools(new InterviewQuestionTool()) // 工具调用
    .toolProvider(mcpToolProvider) // MCP 工具调用
    .build();
```

然后编写 Controller。为了调试方便，这里先用 GET 请求：

```java
@RestController
@RequestMapping("/ai")
public class AiController {
    @Resource
    private AiCodeHelperService aiCodeHelperService;

    @GetMapping("/chat")
    public Flux<ServerSentEvent<String>> chat(int memoryId, String message) {
        return aiCodeHelperService.chatStream(memoryId, message)
            .map(chunk -> ServerSentEvent.<String>builder()
                .data(chunk)
                .build());
    }
}
```

服务端配置可以这样写：

```yaml
server:
  port: 8081
  servlet:
    context-path: /api
```

启动项目后，用 CURL 验证：

```bash
curl -G 'http://localhost:8081/api/ai/chat' \
  --data-urlencode 'message=我是程序员鱼皮' \
  --data-urlencode 'memoryId=1'
```

此时可以观察到内容是一段一段返回的：

![](img/ff880cb13b01db9b522fd1ac806d3f86.png)

#### 后端放行跨域

前端要调用这个接口，还得在后端配置跨域。可以在 `config` 包下新增一个全局跨域配置类：

```java
/**
 * 全局跨域配置
 */
@Configuration
public class CorsConfig implements WebMvcConfigurer {
    @Override
    public void addCorsMappings(CorsRegistry registry) {
        // 覆盖所有请求
        registry.addMapping("/**")
            // 允许发送 Cookie
            .allowCredentials(true)
            // 放行哪些域名（必须用 patterns，否则 * 会和 allowCredentials 冲突）
            .allowedOriginPatterns("*")
            .allowedMethods("GET", "POST", "PUT", "DELETE", "OPTIONS")
            .allowedHeaders("*")
            .exposedHeaders("*");
    }
}
```

这里要注意：`.allowedOrigins("*")` 和 `.allowCredentials(true)` 不能同时使用。出于安全考虑，跨域请求不允许一边开放所有来源，一边携带 Cookie 等认证信息。

## 用 AI 生成前端

这个项目并不需要复杂页面，所以完全可以借助 AI 快速生成前端代码，大幅缩短开发时间。这里使用主流 AI 开发工具 Cursor，目标是尽量不手写代码，直接产出符合需求的前端工程。

### 准备提示词

写 Prompt 时，最好把需求、技术栈、后端接口信息都交代清楚。如果有原型图、后端代码，也可以一并提供。

可以这样描述：

```text
你是一名专业前端工程师，请根据下面的信息生成一套前端项目代码。

## 需求
应用名称：《AI 编程小助手》
功能：帮助用户解答编程学习、求职面试相关问题，并给出建议。
页面数量：只有一个主页。
页面形态：聊天室风格。
上方展示聊天记录，用户消息靠右，AI 消息靠左。
下方放输入框。
进入页面时自动生成一个聊天室 id，用于区分不同会话。
通过 SSE 调用 chat 接口，实时展示回答内容。

## 技术选型
1. Vue3
2. Axios

## 后端接口信息
接口前缀：http://localhost:8081/api

## SpringBoot 后端接口代码
@RestController
@RequestMapping("/ai")
public class AiController {
    @GetMapping("/chat")
    public Flux<ServerSentEvent<String>> chat(int memoryId, String message) {
        return aiCodeHelperService.chatStream(memoryId, message)
            .map(chunk -> ServerSentEvent.<String>builder()
                .data(chunk)
                .build());
    }
}
```

如果使用 Windows 系统，最好再补一句：请使用 Windows 支持的命令完成任务。

### 执行开发

在项目根目录下创建前端目录 `ai-code-helper-frontend`，用 Cursor 打开该目录，把 Prompt 粘贴进去执行。建议选择 Agent 模式，并启用 Thinking 深度思考模型，效果会更好，推荐 Claude。

![](img/87106cf0ac53180ff33b1927b9b1872f.png)

除了源代码，连项目说明文档 `README.md` 也一并生成了，效率确实很高。

![](img/c3e9a1e4d7bf74ff4494ea5df5b0f141.png)

代码生成之后，先把它跑起来：可以在终端里敲入 `npm run dev`，也可以打开 `package.json`，通过调试按钮把服务拉起来：

![](img/b31dae34e3fe83c83cf4176f6cc50d67.png)

### 运行后怎么验收

前端起来之后，别急着看界面漂亮不漂亮，先确认交互能不能走通，再检查页面呈现。若发现操作没反应，例如消息发出去却收不到回应，就按 F12 调出浏览器开发者工具，先看前端报错；与此同时，也别忘了翻一翻后端日志里的异常。不同报错要结合实际场景判断。这里会牵扯到一部分前端排查经验，不太熟前端的朋友可以大胆向 AI 提问，让它协助定位并修复问题。**要是反复尝试仍无结果，不必硬耗！**直接采用鱼皮提供的代码即可。

比如我碰上过后端 SSE 连接异常的情况，就把完整报错丢给 AI，让它给方案：

![](img/a355c2696541d1dcfe9e4329ec4dc342.png)

项目顺利启动后，看看实际页面：

![](img/240be972e9072535a038e87cd83de048.png)

![](img/417ffad846ac8fe586e6bb29ec0fc224.png)

当交互与视觉都通过检查后，建议先把当前版本提交保存，避免后面被 AI 改写的内容覆盖掉原本可用的实现。之后若想继续扩展，可以慢慢加需求，例如让 AI 的答复以 Markdown 形式呈现。

![](img/83556c12b98920896d615b2e73f0dd80.png)

## 总结与框架选择

到这里，LangChain4j 实战流程就讲完了。大家是真学会了，还是只是看过？

再回到最开始那个疑问：**真正做项目时，AI 开发框架到底该怎么挑？**

以 Spring AI 与 LangChain4j 为例，你更偏向哪一款？我个人更欣赏 Spring AI 的编写方式；同时，它当前覆盖的能力也更广，再加上国内有 Spring AI Alibaba 这样的大厂力量参与，整体生态更成熟，遇到坑时也更容易找到解法。LangChain4j 的长处，则是它不必绑定 Spring 工程，使用时更灵活、更自由。

当然，这类工具不用全都精通，先把一个吃透即可，很多设计思路和常见用法彼此接近：

![](img/b7b9b573b143c0d240d627bd8db55dd7.png)

最后提醒一句，今天这个小项目其实是在为接下来要在[编程导航](https://codefather.cn/)上带大家做的 AI 项目热身。如果愿意继续追更，别忘了点个赞支持一下~