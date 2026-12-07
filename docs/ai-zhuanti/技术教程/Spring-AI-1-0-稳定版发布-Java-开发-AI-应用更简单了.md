# ﻿# Spring AI 1.0 稳定版发布，Java 开发 AI 应用更简单了

终于盼来了！Spring AI 1.0 稳定版重磅上线，从最初提交代码到今天，整整两年打磨。

![](img/a6f7f4c4d396c334a641053008480697.png)

有了这个框架，做 AI 开发简单得像喝水。Java 开发者们，是不是已经按捺不住？我个人已经激动不已，这无疑给 Java 回归 AI 领域注入了强心剂，让 Java 再次伟大！

![](img/abd59a51d26ae5a500036cacfdcf7515.png)

不过，不少朋友可能还搞不清 Spring AI 到底能做什么，凭什么能让 Java 这么出色？

恰好最近我带着编程导航的学员完成了一套 AI 超级智能体实战项目，说实话，Spring AI 我已经摸得门儿清了。

![](img/cc7923cf0b30bf309dcc1ff372cf18e1.png)

下面我快速梳理一下 Spring AI 的核心功能，看完之后保证你会忍不住点赞、收藏，并直呼“真香”。

## Spring AI 主要功能

### 1、模型调用能力

想要开发 AI 应用，调用大模型是绕不开的基础，程序需要能跟各类 AI 模型对话、发送提示语并拿到回复。这个框架给出了一个统一的接口，涵盖了 OpenAI GPT 系列、Claude、通义千问这些常见模型。

![](img/0c984927922b3cd6a9b0ce533d63068c.png)

借助这个框架的配置加抽象接口，调用模型变得简单多了，能够直接在配置里声明多个模型：
spring: ai: # 阿里大模型 dashscope: chat: options: model: qwen-max # 本地大模型 ollama: base-url: http://localhost:11434 chat: model: gemma3:1b # 谷歌大模型 vertex: ai: gemini: chat: options: model: gemini-1.5-pro-001 

接着，借助支持链式调用的 ChatClient，可以灵活地切换不同大模型：

// 使用 Spring AI 调用大模型 @Bean public ChatClient chatClient(ChatModel chatModel) { return ChatClient.builder(chatModel).build(); } public String doChat(String message) { ChatResponse response = chatClient .prompt(message) .call() .chatResponse(); return response.getResult().getOutput().getText(); } 

只要一行代码，就能开启流式响应，打出打字机效果：

chatClient .prompt(message) .stream() 

要是不借助这个框架，就得为每个模型单独写 API 调用，亲自拼请求、解响应，特别麻烦！

// 不使用 Spring AI 调用大模型 public String chatWithOpenAI(String message) { // 配置 OpenAI API OkHttpClient client = new OkHttpClient(); MediaType JSON = MediaType.get("application/json; charset=utf-8"); // 构建请求体 JSONObject requestBody = new JSONObject(); requestBody.put("model", "gpt-3.5-turbo"); JSONArray messages = new JSONArray(); JSONObject userMessage = new JSONObject(); userMessage.put("role", "user"); userMessage.put("content", message); messages.put(userMessage); requestBody.put("messages", messages); // 发送请求 RequestBody body = RequestBody.create(requestBody.toString(), JSON); Request request = new Request.Builder() .url("https://api.openai.com/v1/chat/completions") .header("Authorization", "Bearer " + OPENAI\_API\_KEY) .post(body) .build(); try (Response response = client.newCall(request).execute()) { String responseBody = response.body().string(); JSONObject jsonResponse = new JSONObject(responseBody); return jsonResponse.getJSONArray("choices") .getJSONObject(0) .getJSONObject("message") .getString("content"); } catch (Exception e) { return "Error: " + e.getMessage(); } } 

这个框架不仅提供统一接口支持多种大模型，让你轻松切换模型而不用改动业务代码，同时还能处理多模态输入，让 AI 一次处理文本、图像、音频等多种类型。

只要把图片等资源放进消息对象里，一起发给 AI 就行，用这个框架几行代码就能搞定：

// 调用多模态模型 String response = ChatClient.create(chatModel).prompt() .user(u -> u.text("描述这张图片中的内容") .media(MimeTypeUtils.IMAGE\_PNG, new ClassPathResource("/yupi.png"))) .call() .content(); 

要是不用这个框架，多模态处理就会复杂得多：

// 不使用 Spring AI 的多模态实现 public String analyzeImage(String textPrompt, File imageFile) { // 读取图像文件并编码为 Base64 String base64Image = ""; try { byte\[\] fileContent = Files.readAllBytes(imageFile.toPath()); base64Image = Base64.getEncoder().encodeToString(fileContent); } catch (IOException e) { return "Error reading image file: " + e.getMessage(); } // 构建请求体，不同模型的格式差异很大 JSONObject requestBody = new JSONObject(); requestBody.put("model", "gpt-4-vision-preview"); JSONArray messages = new JSONArray(); JSONObject userMessage = new JSONObject(); userMessage.put("role", "user"); // 构建复杂的内容数组 JSONArray contentArray = new JSONArray(); // 添加文本部分 JSONObject textContent = new JSONObject(); textContent.put("type", "text"); textContent.put("text", textPrompt); contentArray.put(textContent); // 添加图像部分 JSONObject imageContent = new JSONObject(); imageContent.put("type", "image\_url"); JSONObject imageUrl = new JSONObject(); imageUrl.put("url", "data:image/png;base64," + base64Image); imageContent.put("image\_url", imageUrl); contentArray.put(imageContent); userMessage.put("content", contentArray); messages.put(userMessage); requestBody.put("messages", messages); // 发送请求并解析响应... // 代码略 } 

除此之外，这个框架提供了强大的 Advisors 机制，有点像 AOP，能在模型调用前后加入额外逻辑，增强 AI 能力。

比如，用内置的日志 Advisor，一行代码就能在调用 AI 前后记录日志：

// 使用 Advisors 增强 ChatClient public String doChatWithAdvisors(String message, String chatId) { ChatResponse response = chatClient .prompt() .user(message) // 添加日志 Advisor .advisors(new LoggingAdvisor()) .call() .chatResponse(); return response.getResult().getOutput().getText(); } 

Advisor 的用处远不止于此，比如在调用 AI 前检查提示词是否安全，或者在拿到 AI 回复后存进数据库，等等。

### 2、提示词工程

提示工程（Prompt Engineering）是一门比较复杂的学问，指的是通过精心设计提示词，让 AI 更准确地明白用户意图，生成更符合预期的回答，降低出现幻觉（编造虚假信息）的概率，同时提升 AI 模型性能并节省成本。

这个框架靠 Prompt 和 PromptTemplate 这两个类来完成提示工程。

Prompt 类可以把多种不同类型的提示词统一封装起来，方便发送给大模型：

// 用户提示词 Message userMessage = new UserMessage(userText); // 系统提示词 Message systemMessage = new SystemMessage(systemText); Prompt prompt = new Prompt(List.of(userMessage, systemMessage)); 

借助 PromptTemplate，可以创建支持变量替换的提示词模板，方便后续维护和复用：

// 使用 Spring AI 的提示模板 PromptTemplate promptTemplate = new PromptTemplate("你好，我是XXX，我擅长{skill}"); Prompt prompt = promptTemplate.create(Map.of( "name", "鱼皮", "skill", "编程" )); ChatResponse response = chatClient.call(prompt); 

要是不用这个框架，就得手动或者借助工具类去拼接提示词字符串，会麻烦很多：

// 不使用 Spring AI 需要手动字符串拼接 String name = "AI 恋爱顾问"; String skill = "解决恋爱问题"; String promptText = "你好，我是" + name + "，我擅长" + skill; // 还需自行实现条件逻辑、变量转义等 if(hasCondition) { promptText += "，我注意到你可能遇到了" + conditionType + "问题"; } // 调用 API 需自行封装请求 Response response = apiClient.sendPrompt(promptText); 

### 3、对话记忆

会话记忆（Chat Memory）让 AI 能够保存多轮对话历史，理解上下文，实现连贯的对话体验，避免 AI 出现断片的情况。

借助这个框架的 Advisor 机制，一行代码就能轻松打开对话记忆：

// 使用 Spring AI 的会话记忆 public String doChatWithMemory(String message, String chatId) { ChatResponse response = chatClient .prompt() .user(message) .advisors( // 将对话记忆保存到内存中 new MessageChatMemoryAdvisor(new InMemoryChatMemory()) ) .call() .chatResponse(); return response.getResult().getOutput().getText(); } 

还能设置会话 id 来做隔离，并设置上下文大小限制等参数：

// 使用 Spring AI 的会话记忆 public String doChatWithMemory(String message, String chatId) { ChatResponse response = chatClient .prompt() .user(message) .advisors( // 将对话记忆保存到内存中 new MessageChatMemoryAdvisor(new InMemoryChatMemory()) ) .advisors(spec -> spec.param(CHAT\_MEMORY\_CONVERSATION\_ID\_KEY, chatId) .param(CHAT\_MEMORY\_RETRIEVE\_SIZE\_KEY, 10)) .call() .chatResponse(); return response.getResult().getOutput().getText(); } 

它会自动处理上下文窗口大小限制，避免超过模型最大 token 上限。

要是不用这个框架，就需要手动管理对话历史，代码量会一下子暴增：

// 不使用 Spring AI 的会话记忆实现 Map<String, List<Message>> conversationHistory = new HashMap<>(); public String chat(String message, String userId) { // 获取用户历史记录 List<Message> history = conversationHistory.getOrDefault(userId, new ArrayList<>()); // 添加用户新消息 Message userMessage = new Message("user", message); history.add(userMessage); // 构建完整历史上下文 StringBuilder contextBuilder = new StringBuilder(); for (Message msg : history) { contextBuilder.append(msg.getRole()).append(": ").append(msg.getContent()).append("\\n"); } // 调用 AI API String response = callAiApi(contextBuilder.toString()); // 保存 AI 回复到历史 Message aiMessage = new Message("assistant", response); history.add(aiMessage); conversationHistory.put(userId, history); return response; } 

这个框架做得非常出色，把会话存储和保存机制分开了，我们可以自定义 ChatMemory，把对话历史存在数据库等持久化存储里。

### 4、RAG 检索增强生成

RAG（Retrieval-Augmented Generation）是一种利用外部知识来增强 AI 生成结果的技术，通过从知识库检索相关信息并注入到提示词里，让 AI 利用这些信息生成更准确的回答。

就拿我带着大家做的 AI 恋爱大师应用来说，我为 AI 准备了一套专门针对恋爱问答的知识库文档：

![](img/891f734ee5469bd150948fee72eab9a9.png)

用 RAG 技术，AI 能从我自定义的知识库中拿到特定领域的最新信息，不仅能减少大模型的幻觉（防止瞎编内容），还能顺便推广一下自己的课程，岂不美哉？

所以 AI 的回复不能全信哦～

![](img/00eab60a9922b264630ac68940956ade.png)

RAG 的完整工作流程分为四步：文档收集和切割、向量转换与存储、文档过滤和检索、查询增强与关联。

![](img/e6d4bca848e8c1b8b1c5602a2bf793d5.png)

这个框架为 RAG 全流程的实现提供了支持：

1）文档读取。直接用这个框架提供的文档加载器，各种类型的文档都能轻松读取：

# 用 Spring AI 构建智能应用：RAG、工具调用与 MCP 全攻略

想让大模型读懂你的私有知识库，或者让它调用外部工具完成实际操作？如果从零开始写 RAG 或工具调用框架，代码量会让你望而却步。Spring AI 把这些复杂流程都封装了起来，几行代码就能搞定。下面我们拆解看看它是如何简化开发的。

### 基础 RAG：从文档加载到向量检索

首先要把知识文档“喂”给模型。假设你有一份存放在类路径下的 Markdown 文件，可以用资源加载器读取它，再通过 Markdown 文档阅读器进行解析。配置时可以开启按水平线拆分文档、保留代码块，并为每条记录附加来源标签，最后把解析出的文档对象全部收集进列表。

```java
public List<Document> loadKnowledgeBase() {
    List<Document> docs = new ArrayList<>();
    Resource resource = resourceLoader.getResource("classpath:documents/knowledge.md");
    
    MarkdownDocumentReaderConfig config = MarkdownDocumentReaderConfig.builder()
            .withHorizontalRuleCreateDocument(true)
            .withIncludeCodeBlock(true)
            .withAdditionalMetadata("source", "knowledge-base")
            .build();
    
    MarkdownDocumentReader reader = new MarkdownDocumentReader(resource, config);
    docs.addAll(reader.get());
    return docs;
}
```

接着，基于嵌入模型构建简单向量存储，把上述文档批量写入向量数据库，完成索引构建。

```java
SimpleVectorStore vectorStore = SimpleVectorStore.builder(embeddingModel)
        .build();

List<Document> documents = documentLoader.loadDocuments();
vectorStore.add(documents);
```

最关键的一步是检索增强问答。借助 Spring AI 的 QuestionAnswerAdvisor，只需在聊天客户端中注入该顾问并关联向量存储，系统就会在用户提问时自动从知识库中检索相关片段，并把检索结果作为上下文交给大模型，生成更准确的回答。整个过程只需要一行代码配置顾问，其余的检索与提示词组装全部自动完成。

```java
ChatResponse response = chatClient.prompt()
        .user(question)
        .advisors(new QuestionAnswerAdvisor(vectorStore))
        .call()
        .chatResponse();
```

如果不借助 Spring AI，你就要亲手实现一遍 RAG 流程：先把用户问题转为向量，再遍历数据库中的所有文档计算余弦相似度，筛选出超过阈值的片段，按相关度排序后截取前三条，手动拼接系统提示词和用户问题，最后再调用模型生成答案。代码逻辑繁琐，易错且难以维护。

```java
public String generateAnswerWithKnowledge(String query) {
    float[] queryVector = embeddingService.embedText(query);
    
    List<Document> relevantDocs = new ArrayList<>();
    for (Document doc : vectorDatabase.getAllDocuments()) {
        float similarity = calculateCosineSimilarity(queryVector, doc.getVector());
        if (similarity > 0.5) {
            relevantDocs.add(doc);
        }
    }
    
    relevantDocs.sort((a, b) -> Float.compare(
            calculateCosineSimilarity(queryVector, b.getVector()),
            calculateCosineSimilarity(queryVector, a.getVector())));
    
    relevantDocs = relevantDocs.subList(0, Math.min(3, relevantDocs.size()));
    
    StringBuilder prompt = new StringBuilder();
    prompt.append("使用以下信息回答问题:\\n\\n");
    for (Document doc : relevantDocs) {
        prompt.append("---\\n").append(doc.getContent()).append("\\n---\\n\\n");
    }
    prompt.append("问题: ").append(query);
    
    return aiService.generateResponse(prompt.toString());
}
```

### 进阶检索：ETL 流程、多查询扩展与自定义检索

除了基础能力，Spring AI 还提供了完整的 ETL 支持，能够快速完成文档抽取、切片处理和向量入库，让数据准备阶段变得高效。

![](img/c3cd990bae1166ce9c21081542e85493.png)

为了提高召回率，可以使用多查询扩展器。它会针对原始问题生成多个查询变体，从不同角度去匹配文档，大幅提升检索命中的几率。比如针对“谁是程序员鱼皮？”这样的问题，扩展器可以衍生出多个相关查询，分别送往向量存储检索。

```java
MultiQueryExpander queryExpander = MultiQueryExpander.builder()
        .chatClientBuilder(chatClientBuilder)
        .numberOfQueries(3)
        .build();

List<Query> queries = queryExpander.expand(new Query("谁是程序员鱼皮？"));
```

与此同时，查询重写器可以把用户的原始话术转化为更精准、更专业的检索语句，让检索过程更有针对性。

```java
public String doQueryRewrite(String prompt) {
    QueryTransformer queryTransformer = RewriteQueryTransformer.builder()
            .chatClientBuilder(builder)
            .build();
    
    Query query = new Query(prompt);
    Query transformedQuery = queryTransformer.transform(query);
    return transformedQuery.text();
}
```

![](img/9a5b2c6e8a6d26435bb6ff0605b4d50a.png)

如果对检索规则有更细粒度的要求，Spring AI 也支持自定义文档检索器。你可以设置相似度阈值、限制返回条数，甚至根据文档元信息进行精确过滤。例如，只检索相似度高于 0.73 的前五条记录，并且文档名称必须等于“鱼皮”。

```java
DocumentRetriever retriever = VectorStoreDocumentRetriever.builder()
        .vectorStore(vectorStore)
        .similarityThreshold(0.73)
        .topK(5)
        .filterExpression(new FilterExpressionBuilder()
                .eq("name", "鱼皮")
                .build())
        .build();
```

### 5、让 AI 会用工具：工具调用实战

大模型本身无法直接联网、操作文件或查询数据库，但通过工具调用机制，它可以借助外部程序完成这些任务，获取实时信息或执行具体操作。这个机制的本质是：由提示词引导模型选择合适的工具，再由程序执行工具并将结果返回，供模型继续生成回答。

利用 Spring AI，定义工具非常简单。只需在普通 Java 类中，用 @Tool 注解标注方法，并用 @ToolParam 说明参数含义，即可快速暴露一个可供 AI 调用的功能。比如做一个百度搜索工具，只需写一个带注解的 searchWeb 方法。在聊天时，将该工具类传入 chatClient，Spring AI 就会自动处理模型与程序之间的交互，完成工具调用和结果回传，开发者无需关心底层细节。

![](img/932dd83d95da8d8b4b16087b1f8f2184.png)

```java
public class WebSearchTool {
    @Tool(description = "Search for information from Baidu Search Engine")
    public String searchWeb(
            @ToolParam(description = "Search query keyword") String query) {
        return "搜索结果: " + query + " 的相关信息...";
    }
}
```

```java
ChatResponse response = chatClient
        .prompt()
        .user(message)
        .tools(new WebSearchTool())
        .call()
        .chatResponse();
```

反之，如果不使用 Spring AI，你需要手动拼接包含工具定义的 JSON 提示词，调用模型判断是否该调用工具，解析返回的工具调用指令，逐个执行对应方法，再把执行结果发回模型生成最终答案。整个链条拆解开来，包含提示词构建、JSON 解析、循环调用、二次生成等多个环节，代码量成倍增加。

```java
public String handleUserRequest(String userMessage) {
    String toolDefinition = """
        { "tools": [ { "name": "searchWeb", "description": "Search for information from Baidu Search Engine",
        "parameters": { "type": "object", "properties": { "query": { "type": "string",
        "description": "Search query keyword" } }, "required": ["query"] } } ] }
        """;
    
    JsonObject aiResponse = callAiWithTools(userMessage, toolDefinition);
    
    if (aiResponse.has("tool_calls")) {
        JsonArray toolCalls = aiResponse.getAsJsonArray("tool_calls");
        List<String> toolResults = new ArrayList<>();
        
        for (JsonElement toolCall : toolCalls) {
            String toolName = toolCall.getAsJsonObject().get("name").getAsString();
            JsonObject args = toolCall.getAsJsonObject().get("arguments").getAsJsonObject();
            
            if ("searchWeb".equals(toolName)) {
                String query = args.get("query").getAsString();
                String result = searchWeb(query);
                toolResults.add(result);
            }
        }
        
        return callAiWithToolResults(userMessage, toolCalls, toolResults);
    }
    
    return aiResponse.get("content").getAsString();
}
```

Spring AI 还支持工具上下文，允许你向工具传递额外参数，例如实现用户身份认证；同时提供直接返回模式，让工具结果跳过大模型二次加工，直接返回给用户。

### 6、标准接入外部系统：MCP 协议详解

MCP（模型上下文协议）是一套开放标准，旨在增强 AI 与外部系统的交互能力。它为 AI 模型连接不同的数据源、工具和服务提供了统一的方式，让 AI 能够访问最新数据、执行复杂操作，并与已有系统集成。你可以把它理解为 AI 应用的标准连接端口，类似于 USB 让各种外设能够快速接入电脑，MCP 让 AI 能够轻松接入各种能力插件，既降低了开发者的理解成本，也有助于构建丰富的 MCP 服务生态。

![](img/b4f9bef3b3b2a61f96e43ec9aa4f01a8.png)

在 Spring AI 中，接入他人的 MCP 服务非常便捷。只需在配置文件中定义 MCP 服务信息（例如高德地图服务的启动命令、参数和 API 密钥），然后在应用程序中通过资源注入工具回调提供者，将其作为工具传给聊天客户端即可。MCP 服务暴露的所有工具都能直接被 AI 使用，无需额外编写适配代码。

```json
{
  "mcpServers": {
    "amap-maps": {
      "command": "npx",
      "args": ["-y", "@amap/amap-maps-mcp-server"],
      "env": { "AMAP_MAPS_API_KEY": "你的API密钥" }
    }
  }
}
```

```java
@Resource
private ToolCallbackProvider toolCallbackProvider;

public String doChatWithMcp(String message) {
    ChatResponse response = chatClient
            .prompt()
            .user(message)
            .tools(toolCallbackProvider)
            .call()
            .chatResponse();
    
    return response.getResult().getOutput().getText();
}
```

当然，Spring AI 也让开发 MCP 服务变得简单。你依然可以用 @Tool 注解定义能力方法，然后通过工具回调提供者的构建器将其注册为 MCP 服务，对外提供标准化接口。

```java
public class ImageSearchTool {
    @Tool(description = "search image from web")
    public String searchImage(@ToolParam(description = "Search query keyword") String query) {
        return "https://www.codefather.cn";
    }
}

@Bean
public ToolCallbackProvider imageSearchTools() {
    return MethodToolCallbackProvider.builder()
            .toolObjects(new ImageSearchTool())
            .build();
}
```

如果不使用 Spring AI，你就需要引入 MCP 官方 SDK 进行开发，或者自己从零实现协议，工作量显然要大得多。

# 不借助 Spring AI 手写 MCP，代码量直接劝退？

你是否好奇，如果不依赖 Spring AI，纯手写一个 MCP 客户端是怎样的体验？

先来拆解一下完整流程。

首先，需要自行启动 MCP 服务进程，例如通过 npx 启动高德地图的 MCP 服务器。
接着，要手动获取该进程的标准输入流和输出流，搭建双向通信通道。
然后，按照 JSON-RPC 2.0 协议，构造 initialize 握手消息并发送给服务端。
收到响应后，解析出服务端提供的全部工具定义。
把这些工具定义交给大模型，发起首次对话。
如果模型返回了 tool_calls，就需要逐个拆解处理。
每一个工具调用都要封装成 executeFunction 请求，通过输出流发给 MCP 服务。
读取服务端返回的执行结果，存入结果列表。
把工具执行结果连同原始请求，一起回传给大模型，让它生成最终回答。
最后，记得销毁 MCP 进程，避免资源泄漏。

看完这十步，你应该明白为什么用 Spring AI 开发 AI 应用会这么顺手。

除了简化 MCP 接入，Spring AI 还内置大模型输出评估功能，能分析 AI 回答与用户输入和上下文的相关性；同时提供完整的可观测性能力，帮助开发者监控 AI 应用运行状态。

不过，这些特性目前还不够成熟，Spring AI 距离真正成熟还有一段路要走。未来很可能会推出智能体工作流编排框架，值得期待。

本期内容就到这里，我们下期见咯！

#Java# #Spring AI# #AI# #开发交流# #程序员# #计算机# #编程#