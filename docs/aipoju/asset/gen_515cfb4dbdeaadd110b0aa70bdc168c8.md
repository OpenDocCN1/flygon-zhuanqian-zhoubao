# Spring AI 升级 1.0.0 全攻略：依赖迁移与代码适配实录

Spring AI 正式发布 1.0.0 版本后，许多还在跑预览版的项目都面临升级压力。依赖坐标变了、API 接口变了，甚至包路径也变了，稍不留心就容易报错。下面这份升级笔记，是我对照官方文档逐一核对后整理的，从依赖替换到代码修复，一步步帮你完成平滑迁移。

## 一、依赖管理统一升级

先在 dependencyManagement 里引入 Spring AI 的 BOM，把版本号锁定在 1.0.0，后续子模块就不用再逐个指定版本了：

<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>1.0.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

接下来是客户端相关的 starter 替换。旧版本里手动指定了 1.0.0-M6，新版本全部交给 BOM 管理，只需要写坐标即可：

<!-- 本地部署大模型 -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-model-ollama</artifactId>
</dependency>
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-markdown-document-reader</artifactId>
</dependency>
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-pgvector-store</artifactId>
</dependency>
<!-- Spring AI MCP Client -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-client</artifactId>
</dependency>

对应的旧版坐标分别是 spring-ai-ollama-spring-boot-starter、spring-ai-mcp-client-spring-boot-starter，并带有明确版本号，新版已统一更名并移除了版本标签。

改完依赖后，建议装上 Maven Helper 插件扫描一下冲突：

[PRE0]

如果控制台提示没有 Spring AI 相关冲突，就说明依赖配置没问题：

[PRE1]

## 二、MCP 服务端依赖调整

如果你的项目包含 MCP 服务端，除了上面的 BOM，还需要加上快照仓库地址，并引入服务端启动器：

<repositories>
    <repository>
        <id>spring-snapshots</id>
        <name>Spring Snapshots</name>
        <url>https://repo.spring.io/snapshot</url>
        <releases>
            <enabled>false</enabled>
        </releases>
    </repository>
    <repository>
        <id>central-portal-snapshots</id>
        <name>Central Portal Snapshots</name>
        <url>https://central.sonatype.com/repository/maven-snapshots/</url>
        <releases>
            <enabled>false</enabled>
        </releases>
        <snapshots>
            <enabled>true</enabled>
        </snapshots>
    </repository>
</repositories>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webmvc</artifactId>
</dependency>

操作思路和前面一致：先引仓库和依赖管理，再更新这一个 starter 即可。

## 三、代码层面的破坏性变更

版本号跳到 1.0.0 后，不少接口发生了不兼容调整，而官方文档有时并没有明确提示，这时候只能去读源码，参考类似 SimpleLoggerAdvisor 的实现方式来修改自己的组件。

### 1. Advisor 顾问适配

很多 Advisor 相关的接口和方法都变了，属于典型的破坏性变更，官方文档对此并未做出明确说明：

[PRE2]

自定义日志拦截器 MyLoggerAdvisor 可以这样重写：

@Slf4j
public class MyLoggerAdvisor implements CallAdvisor, StreamAdvisor {
    @Override
    public String getName() {
        return this.getClass().getSimpleName();
    }

    @Override
    public int getOrder() {
        return 0;
    }

    private ChatClientRequest before(ChatClientRequest request) {
        log.info("AI Request: {}", request.prompt());
        return request;
    }

    private void observeAfter(ChatClientResponse chatClientResponse) {
        log.info("AI Response: {}", chatClientResponse.chatResponse().getResult().getOutput().getText());
    }

    @Override
    public ChatClientResponse adviseCall(ChatClientRequest chatClientRequest, CallAdvisorChain chain) {
        chatClientRequest = before(chatClientRequest);
        ChatClientResponse chatClientResponse = chain.nextCall(chatClientRequest);
        observeAfter(chatClientResponse);
        return chatClientResponse;
    }

    @Override
    public Flux<ChatClientResponse> adviseStream(ChatClientRequest chatClientRequest, StreamAdvisorChain chain) {
        chatClientRequest = before(chatClientRequest);
        Flux<ChatClientResponse> chatClientResponseFlux = chain.nextStream(chatClientRequest);
        return (new ChatClientMessageAggregator()).aggregateChatClientResponse(chatClientResponseFlux, this::observeAfter);
    }
}

同理，用于提升大模型推理能力的 ReReadingAdvisor 也要重写，核心是在请求发出前改写用户 Prompt：

/**
 * 自定义 Re2 Advisor
 * 可提高大型语言模型的推理能力
 */
public class ReReadingAdvisor implements CallAdvisor, StreamAdvisor {

    private ChatClientRequest before(ChatClientRequest chatClientRequest) {
        String userText = chatClientRequest.prompt().getUserMessage().getText();
        chatClientRequest.context().put("re2_input_query", userText);

        String newUserText = """
            %s Read the question again: %s
            """.formatted(userText, userText);

        Prompt newPrompt = chatClientRequest.prompt().augmentUserMessage(newUserText);
        return new ChatClientRequest(newPrompt, chatClientRequest.context());
    }

    @Override
    public ChatClientResponse adviseCall(ChatClientRequest chatClientRequest, CallAdvisorChain chain) {
        return chain.nextCall(this.before(chatClientRequest));
    }

    @Override
    public Flux<ChatClientResponse> adviseStream(ChatClientRequest chatClientRequest, StreamAdvisorChain chain) {
        return chain.nextStream(this.before(chatClientRequest));
    }

    @Override
    public int getOrder() {
        return 0;
    }

    @Override
    public String getName() {
        return this.getClass().getSimpleName();
    }
}

### 2. 工具调用适配

工具注册类的包路径变了，需要把导入语句从 org.springframework.ai.tool.ToolCallbacks 改为 org.springframework.ai.support.ToolCallbacks。

LoveApp 里的工具调用方法，把原来的调用方式改为 .toolCallbacks(toolCallbackProvider)。

另外，ToolCallAgent 的构造方法也要调整，目的是关掉 Spring AI 内置的工具执行机制，改用自定义流程和上下文维护：

public ToolCallAgent(ToolCallback[] availableTools) {
    super();
    this.availableTools = availableTools;
    this.toolCallingManager = ToolCallingManager.builder().build();
    this.chatOptions = DashScopeChatOptions.builder()
        .withInternalToolExecutionEnabled(false)
        .build();
}

### 3. RAG 知识库适配

PgVector 如果是手动引入的，就不需要 Spring Boot 自动配置，应该在启动类里把 DataSourceAutoConfiguration 排除：

[PRE3]

代码如下：

@SpringBootApplication(exclude = {
    DataSourceAutoConfiguration.class
})
public class YuAiAgentApplication {
    public static void main(String[] args) {
        SpringApplication.run(YuAiAgentApplication.class, args);
    }
}

RAG 相关的包名也变了，原来的 org.springframework.ai.chat.client.advisor.RetrievalAugmentationAdvisor 现在要改为 org.springframework.ai.rag.advisor.RetrievalAugmentationAdvisor。

创建 DashScopeApi 时，不再使用 new 关键字，改用构建者模式：

DashScopeApi dashScopeApi = DashScopeApi.builder()
    .apiKey(dashScopeApiKey)
    .build();

如果在 LoveApp 中想用 QuestionAnswerAdvisor，还需要额外加一个依赖，因为包所在的模块变了：

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-advisors-vector-store</artifactId>
</dependency>

### 4. 对话记忆适配

对话记忆的写法调整比较明显，新版把算法和存储分开了，支持更多存储方式。

基于内存的记忆初始化如下：

MessageWindowChatMemory chatMemory = MessageWindowChatMemory.builder()
    .chatMemoryRepository(new InMemoryChatMemoryRepository())
    .maxMessages(20)
    .build();

把记忆加入默认 Advisor 时，也要走构建者模式：

chatClient = ChatClient.builder(dashscopeChatModel)
    .defaultSystem(SYSTEM_PROMPT)
    .defaultAdvisors(
        MessageChatMemoryAdvisor.builder(chatMemory).build()
    )

会话 ID 的键名也做了变更，具体对应关系建议查阅官方对话记忆文档。

## 四、总结

从 1.0.0-M6 到 1.0.0 正式版，Spring AI 的坐标、包路径和部分核心 API 都有调整。只要按“先统一 BOM、再换 starter、最后修代码”的顺序来，基本都能顺利升级。遇到文档没说清楚的地方，别犹豫，直接翻源码往往是最快的办法。