# 零代码一天交付，AI编程接单复盘

嗨，我是码农飞哥，一直在践行 AI 编程。最近参加了小林老师的 AI 编程商单营，接了一个 1500 元的开发订单。全程我一行代码都没亲手敲，全部交给 Cursor 搞定，一天之内就开发完成并交付了，净赚 1500 元。这次实战让我深刻体会到，把 AI 编程用好，写代码不再是又累又费脑的事。

这篇文章我会完整复盘怎么接单、怎么报价、怎么用 Cursor 开发项目、怎么顺利收尾款的全过程。还会把每一步 AI 编程的操作都拆解清楚，就算没经验的新手也能看懂、能上手。

# 一、接到编程单子评估报价

端午节那会儿，有个客户通过公众号找到我微信，直接甩过来一份需求文档，问我能不能做，要多少钱。我看了一下需求文档，初步评估觉得难度不大，主要是用 SpringBoot 框架做一个电子签章系统，要实现电子签章、签章验证、签章图片管理这几个功能。

然后我按每天 1000 元的日薪标准，报了 2000 元。客户回复说自己是学生党，预算有限，最多只能给 1500 元。我斟酌了一下，同意了。给这类意图比较明确的客户报价，建议别报太低，可以稍高一点，这样后面还有讨价还价的空间。

[PRE0]

[PRE1]

[PRE2]

价格敲定之后，我给客户说了交付周期，承诺一周内完成。客户希望能更早，因为他 6 月 13 日要答辩。考虑到他的实际情况，我答应尽快交付。说实话，一周内做完一个完整的电子签章系统，对后端开发来说压力还是挺大的。

# 二、Cursor 如何助我开发

收到客户定金后，我立刻开始开发。要是按传统方式，人工分析需求、手写代码、手动部署，少说也得一个月才能搞定。我已经向客户承诺一周交付，走老路肯定来不及，这单子就要泡汤了。没办法，只能求助于 AI 编程工具 Cursor，让它帮我生成代码，我只负责最后的检查和审核。

PS：本文涉及的工具与环境说明

| 工具介绍 | 工具说明 |

| --- | --- |

| IDEA | Java 项目的集成开发环境 |

| Cursor | AI 编程工具 |

开发过程中，我大部分时间都在用 claude-4-sonnet 大模型，少数时候会切换到 gemini-2.5-pro 大模型。

##  一） 设置 Cursor 的规则

###  1、为什么要设置 Cursor 的规则

设置规则，主要是为了规范 Cursor 生成代码的风格，指定技术栈和软件版本之类的。因为客户明确要求用 Java + SpringBoot，所以得告诉 Cursor。有了明确规则，Cursor 写出来的代码更符合预期，不会每次都凭空发挥。

Cursor 有两类规则：一种是 User Rules，用来定义用户的使用习惯，比如 Cursor 输出用什么语言，生成代码时默认加什么注释，这条规则在换项目后依然有效。

我设置的 User Rules 有两条：

一条是：每次都要用审视的眼光，仔细看看我输入的内容有什么潜在问题，要犀利地指出来。如果觉得我说得太离谱，就直接骂回来，帮我立刻清醒。

另一条是：Always respond in 中文

[PRE3]

另一类是 Project Rules，用来规定当前项目里要遵循的规则，只对当前这个项目有效。

### **2、如何设置Cursor规则呢**

**第一步：获取官方推荐的编程规则**

客户的需求文档里明确写了要用 Java 技术栈，用 SpringBoot 框架。我得找到针对这个技术栈的最佳实践规则。

1.  打开 <https://cursor.directory/rules> 网站（这是 Cursor 官方推荐的规则库）

2.  在搜索框里输入 "Spring" 搜索

3.  找到官方推荐的 Java SpringBoot 开发规则

4.  点击复制按钮，把整段规则文本复制下来

[PRE4]

第二步：在 Cursor 中配置规则

1.  打开 Cursor 编辑器

2.  按快捷键 `Ctrl + ，`（Windows）或 `Cmd + ，`（Mac）打开设置

3.  在左侧菜单中找到 "Rules" 选项

4.  点击 "Add Rule" 按钮

5.  这时会自动创建一个 `。cursor/rules/cursorrules.mdc` 文件

[PRE5]

**第三步：粘贴规则内容**

把第一步复制的规则完整粘贴到 `cursorrules.mdc` 文件里。这个文件的作用是告诉 Cursor：

+   使用 Java 8+ 语法

+   遵循 SpringBoot 最佳实践

+   使用标准的项目结构（Controller-Service-Repository 分层）

+   遵循 RESTful API 设计规范

+   使用合适的注解和依赖注入

[PRE6]

## **二）需求拆解**

### **1、什么是"需求拆解"？**

**需求拆解**就是把客户给的大而模糊的需求，拆成一个个具体的、可执行的小任务。这就好比把"盖一栋房子"拆成"打地基"、"砌墙"、"装门窗"这些具体步骤。

把需求拆成小而具体的任务之后，大模型更容易理解并正确执行，还可以一个功能一个功能地开发，从而降低开发难度。

### 2、如何让Cursor进行需求拆解呢？

**第一步：准备需求文档**

我先把客户给的 Word 或 PDF 格式的需求文档转成 Markdown 格式，因为 Cursor 对 Markdown 的理解能力更强。

**第二步：让 AI 进行需求分析**

在 Cursor 的对话框里输入下面这段提示词：

[PRE7]

这段提示词的作用，就是把大需求拆成一个个具体任务和功能模块。

[PRE8]

只花了几分钟，Cursor 就给我生成了完整的签章系统开发提示词，里面包含了系统技术栈要求、核心功能模块以及关键的技术要点。我基本不用改。

[PRE9]

最后附上完整的实现提示词：

[PRE10]java

**// **实现以下功能：

**- 上**传签章图片（PN**G/J**PG格式）

- **删除已**有签章

- **拖拽移动签章位**置

**- 鼠标缩放签章大小

- 预览签章效果

[PRE11]java

// 核心功能：

- PDF文件上传和预览

- 签章位置可视化选择

- PIN码验证机制

- 使用iText实现数字签名

- 嵌入数字证书

- 生成带签章的PDF

[PRE12]java

// 验证功能：

- 验证数字签名完整性

- 显示证书信息

- 显示签名算法详情

- 验证时间戳

- 显示签章者信息

[PRE13]

src/main/java/

├── com.signature.pdf/

│   ├── controller/          # 控制器

│   │   ├── SignatureController.java

│   │   ├── VerificationController.java

│   │   └── ImageController.java

│   ├── service/            # 服务层

│   │   ├── PdfSignatureService.java

│   │   ├── CertificateService.java

│   │   └── ImageManagementService.java

│   ├── model/              # 实体类

│   │   ├── SignatureInfo.java

│   │   └── VerificationResult.java

│   ├── config/             # 配置类

│   │   └── SecurityConfig.java

│   └── utils/              # 工具类

│       ├── PdfUtils.java

│       ├── CryptoUtils.java

│       └── CertificateUtils.java

src/main/resources/

├── static/                 # 静态资源

│   ├── css/

│   ├── js/

│   └── images/

├── templates/              # 模板文件

│   ├── signature.html      # 签章页面

│   ├── verification.html   # 验证页面

│   └── index.html         # 首页

└── application.properties

[PRE14]java

// 生成RSA密钥对和自签名证书

// 使用KeyPairGenerator和CertificateFactory

// 保存为PKCS12格式

[PRE15]java

// 使用iText的PdfSigner类

// 实现IExternalSignature接口

// 添加签名外观和位置信息

[PRE16]javascript

// 使用Canvas绘制PDF预览

// 实现拖拽和缩放功能

// Ajax异步提交签章请求

[PRE17]xml

&lt;dependencies&gt;

    <dependency>

        <groupId>com.itextpdf</groupId>

        <artifactId>itext7-core</artifactId>

        <version>7.2.5</version>

    </dependency>

    <dependency>

        <groupId>org.bouncycastle</groupId>

        <artifactId>bcprov-jdk15on</artifactId>

        <version>1.70</version>

    </dependency>

    <!-- 其他Spring Boot依赖 -->

</dependencies>

[PRE18]

Cursor 对需求的提炼能力确实不错，不仅抓住了核心功能，还补上了我可能忽略的一些细节。这份 AI 生成的"开发任务清单"，成了我后续开发的路线图。

## 三） 如何从 0 到 1 的快速搭建系统

有了开发提示词之后，编码就顺手多了。过去都要人工创建项目结构、写骨架代码，尤其是 Controller、Service、DAO 层的 CRUD 工作又费时又费力。最重要的是，完整的项目还得写前端页面，而这对我来说这个后端开发简直是灾难。

**第一步：投喂开发提示词**

我把前面 Cursor 生成的详细开发提示词完整复制到对话框里，然后在最后加上一句话：

[PRE19]

[PRE20]

**第二步：AI 自动生成项目骨架**

Cursor 花了几分钟，就把整个项目架构搭好了：

- **pom.xml**：包含所有必要的依赖（Spring Boot、iText、BouncyCastle 等）

- application.properties：数据库连接配置

- **项目目录结构**：标准的 Maven 项目结构

- **基础类文件**：Controller、Service、Entity 等空白类

选中 PdfSignatureApplication 主类，点击运行按钮，项目可以正常启动。真的不得不佩服 Cursor 的编码能力，要是以前最少得花半天。

[PRE21]

**第三步：逐步完善功能实现**

虽然项目能启动，但是 Controller 层、Service 层里的类都是空的。没关系，我们继续让 Cursor 去实现。

[PRE22]

关键技巧：使用 @ 符号引用文件

Cursor 有个很强大的功能，就是可以用 `@` 符号来引用项目中的文件或文件夹。这样 Cursor 就能看到具体的代码内容，生成的代码更准确。

我直接告诉 Cursor："请继续完成 @controller 里的配置。" 这里的 `@controller` 就是引用 controller 文件夹，让 Cursor 知道我要完善哪些文件。

[PRE23]

**第四步：AI 快速生成业务代码**

结果，Cursor 刷刷刷，没多久，接口框架代码就写好了：

+   SignatureController.java：处理 PDF 签章相关的 HTTP 请求

+   VerificationController.java：处理签章验证相关的请求

+   ImageController.java：处理签章图片管理的请求

+   **对应的 Service 类**：业务逻辑处理

+   **HTML 模板文件**：前端页面

这效率，真不是盖的！以前我吭哧半天的活儿，Cursor 可能一杯茶的工夫就搞定了。感觉就像从手动挡换到自动挡，我主要把握方向，偶尔介入关键点，验证功能点，有问题就发给它。

[PRE24]

**第五步：验证初步成果**