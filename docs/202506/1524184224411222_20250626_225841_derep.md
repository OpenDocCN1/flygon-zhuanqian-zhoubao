# Spring AI Alibaba 1.0 正式发布！核心更新 + 老项目升级指南







Spring AI 刚稳定发布 1.0 版本，紧随其后的 Spring AI Alibaba 也推出了 1.0 GA 正式版，升级速度确实快。

框架更新让人又爱又恨：喜欢功能更丰富、更好用；却也要面对新知识的学习成本，还有老项目的重构工作。

![](img/229928993e8070aeba0cf39eb25c72a0.png)

接下来，我帮大家梳理清楚，节省大量摸索时间，快速掌握三点：

1. Spring AI Alibaba 是什么？

2. 1.0 版本有哪些重大更新？

3. 老项目该如何平滑升级？

该踩的坑都帮大家踩完了，坚持看完这期内容，你一定会有所收获。

## Spring AI Alibaba 是什么？

如果你还不熟悉 Spring AI，它是 Spring 官方维护的 AI 开发框架，核心目标是让开发者用更少的代码、更快地开发各种 AI 应用。而 Spring AI Alibaba 是在 Spring AI 的基础上进行扩展，它深度整合了阿里自家的大模型平台与各类技术组件，并且额外支持工作流、多智能体应用的快速开发。

![](img/aec5a48e5f52b01e7c9f399a4b089ae5.png)

由于它和 Spring AI 兼容，功能更全面，更新更及时，文档也更清晰，更符合国内开发者的习惯，因此我更推荐优先选用 Spring AI Alibaba 来做 AI 开发。

![](img/b5fdfad624f0bc4b304bb5dbe0273c0c.png)

官方还提供了一个基于 Spring AI Alibaba 的开源 [智能体调试广场](https://github.com/springaialibaba/spring-ai-alibaba-examples/tree/main/spring-ai-alibaba-playground)，代码公开，本身就是个学习 AI 开发的好项目。

![](img/d89be700b6a40ba1dcf1836bc8ba1786.png)

只需运行官方给出的 Docker 命令，就能在本地启动项目。

![](img/a3522752baaa628e1c44452644a15531.png)

启动之后，你可以在本地体验对话机器人、多轮对话、图片生成、工具调用、RAG 知识库、MCP 集成等核心能力。

![](img/a8714ebb726b96ff4dd06918d4e33f09.png)

![](img/a0a30912108c777bff676ee5a0f3e620.png)

## 1.0 版本有哪些重大更新？

结合官方文档和个人实践，我认为 Spring AI Alibaba 1.0 的更新可以用“突破”二字来概括。

为什么这么说？先来看几个值得关注的更新点。

### 1、Graph 多智能体框架

这是 1.0 版本的最大看点。借助 [Spring AI Alibaba Graph](https://java2ai.com/docs/1.0.0.2/tutorials/graph/whats-spring-ai-alibaba-graph)，开发者能快速搭建复杂的工作流和多智能体系统，完全不用操心底层流程编排、上下文记忆等繁琐细节。

举例来说，假设我们要开发一个“自媒体自动发文工具”，可以借助可视化 AI 智能体平台快速搭出工作流：

![](img/658402e6a4af3663b7e704dda423d138.png)

若现成平台无法满足定制化需求，则可使用 Graph 多智能体框架，调用预置节点自定义工作流。上图对应的代码如下：

// 创建工作流 StateGraph stateGraph = new StateGraph("内容生成工作流", stateFactory) // 添加工作流节点 .addNode("start", node_async(new StartNode())) // 初始化工作流 .addNode("topic_generation", node_async(new TopicGenerationNode())) // 根据输入生成文案 .addNode("content_collection", node_async(new ContentCollectionNode())) // 从网络收集相关素材 .addNode("content_integration", node_async(new ContentIntegrationNode())) // 组合文案和素材 .addNode("api_publish", node_async(new ApiPublishNode())) // 调用接口发布文章 .addNode("result_output", node_async(new ResultOutputNode())) // 输出最终结果 // 定义节点间的执行顺序 .addEdge(START, "start") // 工作流启动 → 开始节点 .addEdge("start", "topic_generation") // 开始节点 → 主题生成 .addEdge("topic_generation", "content_collection") // 主题生成 → 素材收集 .addEdge("content_collection", "content_integration") // 素材收集 → 内容整合 .addEdge("content_integration", "api_publish") // 内容整合 → API 发布 .addEdge("api_publish", "result_output") // API 发布 → 结果输出 .addEdge("result_output", END); // 结果输出 → 工作流结束

![](img/fe7bf5debe14940a7b14522ebb8bfd97.png)

尽管这个示例不算复杂，但智能体工作流门槛不低，涉及智能体协作、任务拆分、路由策略、状态管理等内容。之后我会在 [编程导航](https://codefather.cn/) 的项目和个人账号里，分享更多这方面的实战经验与技术解析。

### 2、生态集成

1.0 版本继续发挥优势，把传统后端开发与 AI 开发结合得更紧密，通过集成更多技术组件和云服务，帮助传统业务更快接入 AI，加速 AI 应用落地。

来看几个典型的集成案例。

#### 1）用 Nacos 统一管理 MCP 服务

Nacos 是主流的服务注册中心，也是微服务架构的关键，用于服务发现与调用。如果 AI 项目要用到很多 MCP 服务，可以把各类 MCP 服务信息注册到 Nacos；需要用 MCP 时，再从 Nacos 获取服务信息。这样一来，MCP 服务就能实现集中管理和动态更新，更加规范。

官方文档：https://java2ai.com/docs/1.0.0.2/tutorials/basics/spring-ai-alibaba-mcp-nacos-introduce

![](img/5d9405edb740107ae99aa1829de4b3fe.png)

#### 2）用 Nacos 动态管理 Prompt

在传统 AI 开发中，Prompt 常被硬编码在代码里，每次微调都要重新发布代码，很不灵活。Spring AI Alibaba 集成 Nacos 后，解决了这个痛点。

开发者可以把 Prompt 模板存在 Nacos 配置中心，应用启动时自动从 Nacos 拉取最新配置。在 Nacos 里修改 Prompt 后，应用能实时感知并自动更新，无需重启，让 Prompt 迭代更灵活。

参考文档：https://java2ai.com/docs/1.0.0.2/practices/dynamic-prompt/dynamic-prompt

![](img/476eebd7064b3d5a182e1cc2dbed2b1a.png)

#### 3）对接 AI 大模型与云端知识库

这个能力之前就有，但仍值得提一下。与阿里云百炼平台无缝对接，一键接入通义千问等阿里系大模型；还能直接对接云知识库，企业只需在可视化界面上传文档、制作知识库分割，几行代码就能让 AI 基于知识库回答问题。

![](img/5b82ca36a33adc9967fbbf861921936e.png)

#### 4）增加可观测性支持

Spring AI 自带可观测性能力，运行时可获取 AI 调用情况，例如调用次数、响应时间、Token 消耗等关键指标。这些数据可以轻松接入阿里云 ARMS、Zipkin 等监控工具，开发者能实时监控 AI 模型，快速定位性能瓶颈。

![](img/6560f8284e588e89b6a99fa2a49372f0.png)

### 3、前沿案例

最近 Spring AI Alibaba 连续推出几个新项目：

1）[JManus 通用智能体平台](https://github.com/alibaba/spring-ai-alibaba/tree/main/spring-ai-alibaba-jmanus/)：堪称 Java 版的 OpenManus，用户用自然语言描述需求，AI 就能自动规划并执行，直到任务完成。

![官方示例](img/8c72db6bd2dd309d6591318f4cda8ac5.png)

2）[NL2SQL 智能体框架](https://java2ai.com/blog/spring-ai-alibaba-nl2sql)：专为 Java 开发者设计，用中文描述数据库查询需求，AI 自动生成对应 SQL，让数据分析更简单。

![](img/2a134cec12f80a705b3011b389ed6a0a.png)

3）[DeepResearch 深度调研智能体](https://github.com/alibaba/spring-ai-alibaba/tree/main/spring-ai-alibaba-deepresearch)：基于多智能体架构，整合网络搜索、网页爬取、数据分析，能自动完成复杂调研报告。

![官方提供的 DeepResearch 工作流](img/5ae70ab8e2d9871ffc598c142960e02e.png)

这些并不属于框架本身的功能更新，却很好地展示了 Spring AI Alibaba 在不同场景下的效果。如果你要开发类似项目，可以直接参考官方提供的这些案例。

### 4、细节优化

此外，1.0 版本还优化了一些功能细节。比如我发现 [会话记忆能力](https://java2ai.com/docs/1.0.0.2/get-started/chatbot/#%E5%A2%9E%E5%8A%A0%E8%81%8A%E5%AE%B0%E8%83%BD%E5%8A%9B) 现在支持 jdbc、redis、elasticsearch 等多种存储插件，AI 对话记录可以持久化保存。

![](img/5bb92ca730e92b8af0cb19d458cf317e.png)

更多细节欢迎大家阅读官方文档自行探索。

* * *

前面提到的“突破”，体现在 AI 助手从“只能对话”进化到了“能做事”。

过去用 Spring AI，只能开发简单的对话型 AI 应用，功能比较单一。现在有了 Spring AI Alibaba 1.0 的 Graph 能力和生态集成，我们能更快地开发出复杂的智能体应用。

当然，Spring AI Alibaba 不是唯一选择，LangChain4j、LangGraph，还有 Spring 之父最新推出的 [embabel-agent](https://github.com/embabel/embabel-agent) 也都不错。

选框架时，我更看重 **生态**。可以思考一下，你的项目是否需要和其他服务深度集成？

就拿我们团队来说，目前也在使用 Spring AI Alibaba，主要原因是我们已经用了不少阿里开源中间件和云服务，用这个框架开发成本更低。毕竟有大厂背书，我对它的前景很看好，但得说一句，现在文档更新速度有点跟不上框架迭代，智能体框架的学习成本确实偏高。

官方提供了 [主流 Java AI 框架的选型对比](https://java2ai.com/docs/1.0.0.2/faq/#有没有主流-java-ai-框架的选型对比)，供参考：

![](img/55aa4ac21b23744f45fd024ec1dbf782.png)

## 实战：老项目如何升级到 1.0？

接下来进入实战，我用自己之前开源的 [AI 超级智能体项目](https://github.com/liyupi/yu-ai-agent) 来演示，如何把老版本 Spring AI Alibaba 项目升级到 1.0。请大家认真看，因为有些变动官方文档都没明确写，是我在升级过程中摸索出来的宝贵经验。

> 项目指路：https://github.com/liyupi/yu-ai-agent

![](img/dca6f8981a5f22907ec9518578986b3e.png)

**友情提醒**：这个项目涉及向量数据库、MCP 服务、API Key 等外部依赖，直接下载是跑不起来的，这属于正常现象。必须按照项目说明补充相应配置，需要配置的地方我都已详细标注。

![](img/8b4d07c12d9517404ca3b1c2c95f18b7.png)

建议大家先新建一个本地配置文件，然后我们开始把 Spring AI Alibaba 从 **1.0.0-M6.1** 升级到 **1.0.0.2**。

### 第一步：依赖更新

项目分为主项目和 MCP 服务子项目两部分，需要分别更新。

#### 主项目依赖更新

1）更新 Spring AI Alibaba 基础依赖，从官方文档复制依赖管理配置并引入依赖：

<dependencyManagement> <dependencies> <dependency> <groupId>com.alibaba.cloud.ai</groupId> <artifactId>spring-ai-alibaba-bom</artifactId> <version>1.0.0.2</version> <type>pom</type> <scope>import</scope> </dependency> </dependencies> </dependencyManagement> <dependencies> <dependency> <groupId>com.alibaba.cloud.ai</groupId> <artifactId>spring-ai-alibaba-starter-dashscope</artifactId> </dependency> </dependencies>

2）更新 Spring AI 相关依赖

参考 [官方文档](https://docs.spring.io/spring-ai/reference/getting-started.html) 进行升级，首先引入仓库配置，确保能正确拉取 Spring AI 相关依赖：

<repositories> <repository> <id>spring-snapshots</id> <name>Spring Snapshots</name> <url>https://repo.spring.io/snapshot</url> <releases> <enabled>false</enabled> </releases> </repository> <repository> <name>Central Portal Snapshots</name> <id>central-portal-snapshots</id> <url>https://central.sonatype.com/repository/maven-snapshots/</url> <releases> <enabled>false</enabled> </releases> <snapshots> <enabled>true</enabled> </snapshots> </repository> </repositories>

在这个过程中，可以通过 [Maven 仓库](https://central.sonatype.com/artifact/org.springframework.ai/spring-ai-bom) 查看最新版本信息：

![](img/b66bfd29e49a2deaf63e1fff7dd2ab5f.png)

然后添加依赖管理配置，注意版本号不用加 SNAPSHOT 后缀，直接用 `1.0.0` 版本。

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

![](img/728c285750cf440fdab21747227c9612.png)

如果控制台提示没有 Spring AI 相关冲突，就说明依赖配置没问题：

![](img/8b494f0597da0effe567e50170a2082b.png)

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

![](img/589c36118c1b251721d4ffb4ddec904a.png)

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

![](img/7b9c6b6233ca313d6d0f88b63e4ac982.png)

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

# Spring AI Alibaba 框架升级实战笔记

在配置层面，还需要加入类似这样的代码片段：

.advisors(spec -> spec.param(ChatMemory.CONVERSATION_ID, chatId))

接着，针对基于文件持久化的会话记忆类 FileBasedChatMemory 做适配。由于 ChatMemory 接口的 get 方法签名发生了变化，相应的 get 方法也要跟着调整：

@Override
public List<Message> get(String conversationId) {
    return getOrCreateConversation(conversationId);
}

此外，还有一个容易被忽略的小改动：MyKeywordEnricher 类需要修改导入路径。原来的关键词元数据增强器类位于 org.springframework.ai.transformer 包下，现已迁移至 org.springframework.ai.model.transformer 包，因此对应的 import 语句也要作出相应变更。

回顾整个 Spring AI Alibaba 框架升级过程，修改点不少，每个功能模块都要逐一测试，确实挺耗时间的。这也正是说明，在企业开发中常听到“系统能跑就别乱动”的道理。

本次升级涉及的全部代码改动，我都已开源到 GitHub，提交记录也比较清晰，欢迎大家对照学习。如果发现有遗漏的地方，欢迎在评论区留言，我会继续补充和完善。

不得不感叹，技术更新换代真的太快了。不过，快速迭代也让我们能用上更强大的 AI 开发能力。接下来我会基于新版技术，带大家实战一套全新的 AI 全栈项目，记得关注，敬请期待~