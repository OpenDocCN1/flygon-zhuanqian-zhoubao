# Java做AI应用：LangChain4j上手

> 作者：鱼皮  
> 发布时间：2025-07-11 19:47:35  
> 原文地址：https://wx.zsxq.com/dweb2/index/topic_detail/5125828555215444

我是程序员鱼皮。当下，AI应用开发正在成为开发者提升竞争力的重要加分项。之前我用Spring AI带大家做过一个开源的AI超级智能体项目：https://github.com/liyupi/yu-ai-agent 。这次把镜头转向另一个主流Java AI框架——LangChain4j，带你快速入门。

这套内容不打算堆砌理论，而是围绕一个“编程小助手”项目，把LangChain4j的常见用法和核心特性串起来。跟完一遍，你不只是了解框架，还能多出一段可以写进简历的项目经历。

全文接近一万字，建议先收藏；如果搭配视频观看，理解会更顺畅。  
完整视频教程：https://bilibili.com/video/BV1X4GGziEyr  
项目源码：https://github.com/liyupi/ai-code-helper

## 先把需求捋清楚

我们要做的是一款AI编程小助手，能帮用户答疑解惑，也能给出编程学习和求职方向上的建议，比如：

1. 如何规划编程学习路线  
2. 项目该怎么选、怎么练  
3. 程序员求职流程怎么准备  
4. 常见面试题怎么应对  

[PRE0]

想把这件事落地，第一步是让AI具备基础问答能力，并且能记住多轮对话。再往上走，还可以接入工具联网查资料，也可以挂载自己的知识库，让回答更有经验沉淀。

[PRE1]

如果这些能力全部从零手写，工作量并不小。因此更现实的做法，是借助AI开发框架来提升效率。

## LangChain4j适合谁？

在Java AI开发领域，Spring AI和LangChain4j都是比较常见的选择。它们都提供了大量开箱即用的API，帮助开发者调用大模型，并实现常见AI能力，比如：

1. 对话记忆  
2. 结构化输出  
3. RAG知识库  
4. 工具调用  
5. MCP  
6. SSE流式输出  

就我的实际体验来看，两者有不少概念和用法是相通的，也都有插件扩展，并且能与Spring Boot项目结合。区别主要体现在编码细节和使用手感上，哪个更好，往往因人而异。

那么实际开发中该怎么选？

我的建议是：先用LangChain4j完整做一遍项目，最后再下判断。因为等你做完，自己大概率也会有想法。

## 进入AI应用开发

### 建立项目骨架

打开IDEA，新建一个Spring Boot项目。JDK建议选择21，因为LangChain4j最低支持17，但21会更省心：

[PRE2]

依赖选择上，使用Spring Boot 3.5.x，并引入Spring MVC和Lombok：

[PRE3]

项目创建完成后，先把配置文件后缀改成`yml`，方便后续填写配置。

[PRE4]

这里建议单独创建一个`application-local.yml`，把开发阶段用到的敏感配置放进去，并加入`.gitignore`，避免误传到公开仓库。

### 跑通基础对话：ChatModel

ChatModel是整个流程里最基础的交互组件，负责和大模型打交道。

首先需要引入至少一个AI大模型依赖。这里选择阿里云百炼的整合包，方便和Spring Boot项目配合：

引入`langchain4j-community-dashscope-spring-boot-starter`，版本为`1.1.0-beta7`。

接着去阿里云百炼平台获取调用密钥，注意不要泄露：

[PRE5]

回到项目里，在配置文件中补上模型名称和API Key。模型可以按需要选择：追求效果可选`qwen-max`；如果想兼顾效果、速度和成本，可以选`qwen-plus`。

[PRE6]

除了让Spring Boot自动构建ChatModel，也可以通过构造器手动创建。这种方式更灵活，在LangChain4j里会经常用到：

`ChatModel qwenModel = QwenChatModel.builder()...build();`

有了ChatModel，就可以创建`AiCodeHelper`类，注入`qwenChatModel`，写一个简单对话方法，并用Lombok打印日志：

`@Service @Slf4j public class AiCodeHelper { ... }`

再写一个单元测试，向AI打个招呼：

`@SpringBootTest class AiCodeHelperTest { ... }`

以Debug模式运行测试，看到AI输出后，说明基础链路已经跑通：

[PRE7]

如果遇到Lombok找不到符号的报错：

[PRE8]可以调整IDEA的注解处理器配置，改为使用项目中的Lombok：

[PRE9]

### 多模态玩法：Multimodality

多模态，指的是模型能够同时理解或生成多种类型的数据，比如文本、图片、音频、视频、PDF等。

[PRE10]

在LangChain4j里，用户消息中是可以携带图片、音视频、PDF等媒体资源的。

[PRE11]

先写一个支持传入自定义`UserMessage`的方法：

`public String chatWithMessage(UserMessage userMessage) { ... }`

然后编写测试，传入一张图片：

`@Test void chatWithMessage() { ... ImageContent.from("https://www.codefather.cn/logo.png") ... }`

但实际效果可能并不理想，因为`qwen-max`当时还无法直接查看或分析图片：

[PRE12]

[PRE13]

这也说明，多模态开发最关键的地方并不在编码，而在模型本身是否支持。可以在LangChain4j官网查看模型能力支持表，但最终还是要以实际测试为准。

[PRE14]

目前框架对多模态的适配仍在完善中，稍不注意就可能报错。所以这里先了解用法即可，感兴趣的同学也可以换OpenAI等其他模型来尝试。

### 给AI设定角色：SystemMessage

系统提示词是一种隐藏指令，用来规定AI的行为规则和角色定位。用户通常看不到它，但它相当于告诉AI：“你是谁，你能做什么。”

结合本项目需求，可以这样写：

你是编程领域的小助手，帮助用户解答编程学习、项目实践和求职面试相关问题，并给出建议。重点关注四个方向：规划清晰的编程学习路线、提供项目学习建议、给出求职全流程指南、分享高频面试题和面试技巧。请用简洁易懂的语言回答，帮助用户高效学习与求职。

编程导航的同学可以回看AI超级智能体项目第3期，里面有提示词优化相关讲解。

[PRE15]

想使用系统提示词，最直接的方式是创建一个系统消息，并和用户消息一起发送给AI。可以改造`chat`方法：

`private static final String SYSTEM_MESSAGE = """...""";`

`public String chat(String message) { SystemMessage systemMessage = SystemMessage.from(SYSTEM_MESSAGE); UserMessage userMessage = UserMessage.from(message); ... }`

再次运行测试，会发现系统预设已经生效：

[PRE16]

### 更高效的方式：AI Service

在学习更多特性之前，需要先了解LangChain4j里非常重要的开发模式——AI Service。它提供了更上层的抽象，让AI应用可以像普通服务一样开发。

#### 认识AI Service

先引入`langchain4j`依赖：

`langchain4j`，版本`1.1.0`。

然后创建一个编程助手AI Service，采用声明式写法：

`public interface AiCodeHelperService { @SystemMessage("你是一位编程小助手") String chat(String userMessage); }`

不过提示词比较长，直接写进注解并不优雅，所以可以在`resources`目录下新建`system-prompt.txt`来存放：

`@SystemMessage(fromResource = "system-prompt.txt") String chat(String userMessage);`

接着编写工厂类，用于创建AI Service：

`@Configuration public class AiCodeHelperServiceFactory { @Resource private ChatModel qwenChatModel; @Bean public AiCodeHelperService aiCodeHelperService() { return AiServices.create(AiCodeHelperService.class, qwenChatModel); } }`

调用`AiServices.create`后，就能得到AI Service的实现类。它的底层原理是通过Java反射创建代理对象，由代理对象完成输入和输出转换。我们不需要关心内部细节，只要写接口和注解即可。

编写单元测试，调用我们开发的AI Service：

`@SpringBootTest class AiCodeHelperServiceTest { @Resource private AiCodeHelperService aiCodeHelperService; @Test void chat() { ... } }`

Debug运行后，可以看到代理类被生成，系统提示词也生效了。相比之前手动拼接系统消息，这种方式显然更方便。

[PRE17]

#### 在Spring Boot项目中使用

如果觉得手动调用`create`方法比较麻烦，可以在Spring Boot项目中引入整合依赖：

`langchain4j-spring-boot-starter`，版本`1.1.0-beta7`。

然后给AI Service加上`@AiService`注解，就能自动创建服务实例了。