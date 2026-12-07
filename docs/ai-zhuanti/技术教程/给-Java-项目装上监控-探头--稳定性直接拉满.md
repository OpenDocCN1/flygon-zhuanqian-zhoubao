# 给 Java 项目装上监控“探头”，稳定性直接拉满！







前段时间我们完成了 AI 零代码应用生成平台的主要功能，支持单句即可生成复杂网站，并提供实时预览与可视化编辑。

![](img/56014b2fb5c74846c0e5aecf1a4076ba.png)

光有功能还远远不够，若要对标大厂标准，就得补上全方位的可观测性能力，让系统运行状态透明可见，为用户提供更稳定可靠的服务。

换个角度说，这就是业余作品与企业级产品的分界线。相信不少朋友的项目做完就搁置了，根本没考虑过要去监控运行状况。

![](img/bffd4b94764429fe82ba4b6008c08b60.png)

接下来我带大家系统梳理可观测性相关技术，同样是手把手教学：

1. 可观测性基础知识  
2. ARMS 系统监控实战  
3. Prometheus + Grafana 业务监控实战  

⭐️ 推荐观看视频版：https://bilibili.com/video/BV1QPYDztEtW  

本项目代码开源：https://github.com/liyupi/yu-ai-code-mother  

编程导航的朋友可以看到完整的项目教程：

![](img/e06c5f247d254bc3f8925959c39445ea.png)

## 一、可观测性基础知识

可观测性（Observability）通俗来讲，就是通过系统对外输出的数据，推断其内部运行状态的能力。放在软件开发里，就是依靠日志、指标、链路追踪等信息，全面把握系统运行情况，从而尽早发现并解决问题。

你可以把它简单理解为“监控”，但它的边界比传统监控更广、更深。

### 相关概念

接下来先认识几个和可观测性密切相关的术语。

#### 维度与指标

维度用于给数据贴标签、做分类的属性，比如用户 ID、应用 ID、模型名称等，核心在于说明“是什么”。

指标则是可量化的数值，比如请求次数、响应耗时、Token 消耗量等，核心在于说明“有多少”。

简言之：维度用于筛选，指标用于计算。

举例说明：

- 维度：user_id=12345, app_id=67890, model_name=deepseek-chat  
- 指标：requests_total=100, response_time=1.5s, tokens_used=2000  

#### 监控数据的分类

实施可观测性时，需重点关注以下四类数据：

1）系统指标：CPU 使用率、内存占用、磁盘 I/O、网络流量等基础设施层面的监控数据。

2）应用指标：接口响应时间、QPS、错误率、JVM 状态等应用层面的性能数据。

3）业务指标：结合平台业务逻辑，例如 AI 模型调用次数、Token 消耗量、用户活跃度等。

4）调用链：分布式系统中，一个请求可能会经过多个服务组件。**Trace** 表示一个完整请求的调用链路，而 **Span** 则代表调用链中的一个操作单元。通过 Trace 和 Span，能够清晰看到请求在系统中的流转过程，快速定位性能瓶颈。

![image-20250822185608263](img/fd80cc58cd6236b7493f76b0ab35acf0.png)

#### 百分位数

性能监控中经常会出现 P50、P75、P90、P99，它们叫作百分位数。

1. P50：中位数，50% 的请求响应时间都在这个值以下  
2. P75：75% 的请求响应时间都在这个值以下  
3. P90：90% 的请求响应时间都在这个值以下  
4. P99：99% 的请求响应时间都在这个值以下  

举个例子，若某接口的 P99 响应时间是 500ms，意味着 99% 的请求都能在 500ms 内完成，只有 1% 可能超过这个时间。P99 指标特别适合发现系统异常，因为它能暴露偶发的长尾延迟问题。

![](img/a1f1e087552317a70cb3bad2664300ac.png)

💡 注意，别把这里的百分位数和优先级 P0、P1、P2 搞混了。

### 如何落地？

想要构建完善的可观测性体系，需要解决几个核心问题：

1）观测什么？

根据业务特点确定关键指标，既要覆盖系统层面的通用指标，也要包含业务特有的监控维度。

2）如何采集？

数据采集是基础，可通过代码埋点、探针技术、日志分析等方式实现。

3）存放在哪里？

监控数据量大且连续，需要选择合适的存储方案，例如时序数据库或专门的监控系统。

4）如何展示？

最终要通过直观的图表和仪表板把数据呈现出来，通常需要实时监控（页面自动刷新）。

![](img/4a87c8d2f3ed9e7329a885db32ff2866.png)

接下来，本项目将带大家实战 2 种主流的可观测性落地方案：

1）使用 ARMS 平台进行系统指标监控：开箱即用的方案，集成阿里云 ARMS 等监控平台，能快速获得全面的系统层监控能力。

2）使用 Prometheus + Grafana 进行业务指标监控：当前最主流的开源监控方案，自定义能力强，生态丰富。

## 二、ARMS 系统监控

### ARMS 是什么？

[ARMS](https://armsnext.console.aliyun.com/) 是阿里云提供的应用实时监控服务，基于探针技术，**能够在不修改应用代码的情况下**，自动采集和分析应用性能数据，快速构建实时监控能力。

还记得前面提到的“落地可观测性”的 4 个核心问题吗？ARMS 给出了这样的答案：

1）观测什么？

ARMS 能够监控 Java 应用性能（CPU、内存、线程、GC 等）、应用调用链追踪、异常分析诊断、请求数、错误数、平均耗时、连接池/线程池监控等全方位指标。

2）如何采集？

通过 Java Agent 技术，在 JVM 启动时加载监控代理，实现无侵入式的数据采集。

3）存放在哪里？

数据存储在阿里云的分布式存储系统中，用户无需关心存储细节。

4）如何展示？

ARMS 提供了丰富的 Web 控制台，支持多维度的数据分析和可视化展示。

![](img/1e3e7aea07d06cf0c61c0fbd5e725ca6.png)

### 接入 ARMS

在使用任何云产品之前，都要先了解其 [计费规则](https://help.aliyun.com/zh/arms/application-monitoring/product-overview/billing-description)，保护好自己的钱包。

好在 ARMS 提供的免费资源，通常足够个人测试使用：

![](img/fec8aad0ecad195175764845328d5def.png)

下面开始接入 ARMS。首先访问 [ARMS 控制台](https://arms.console.aliyun.com/?accounttraceid=f665b274f2dd4a82b30ae1ac90df7514lmmw#/intgr/integrations?menu=server-app)，第一次使用需要开通服务。

进入接入中心，选择 Java 应用监控：

![](img/f80a14d81cfd125cb969cb50e0ef871b.png)

选择手动安装 Agent：

![](img/6a9e1e276891b6c5a5c3b5613825d8e4.png)

按照指引下载 Agent 包：

![](img/b90202b62882b9e212b7147d62139020.png)

下载完成后解压到合适的位置。

复制启动命令，注意替换目录路径和应用名称。你也可以选择开启应用安全功能，它能够提供 [应用层面的安全监控能力](https://help.aliyun.com/zh/arms/application-security/product-overview/what-is-application-security?spm=5176.arms.console-base_help.dexternal.7c48f167HlhHqR)，帮你抵御一些漏洞攻击。

![](img/b8db7ee4d829408cb274a0077fefb213.png)

在 IDE 中编辑项目的启动配置，将复制的命令参数添加到 `VM options` 中：

\-javaagent:/Users/yupi/Tools/AliyunJavaAgent/aliyun-java-agent.jar -Darms.licenseKey=xxx -Darms.appName=yu-ai-code-mother 

![](img/37f97d43b507c818f5636500f98c69e4.png)

接下来启动项目。启动会比平时慢一些，这是正常的，因为引入 Agent 会拖慢启动速度。

看到下图信息就表示启动成功了，默认数据会上报到杭州区域：

![](img/ac2422421706847a44f1614fad23698c.png)

最后，回到 ARMS 控制台的应用列表页面，就能看到刚刚接入的应用了：

![](img/8004b786e54c3542149867a640577857.png)

### 指标监控

下面看看 ARMS 都提供了哪些指标监控，了解即可。

#### 应用概览

点击进入应用详情页，首先看到的是应用概览标签页。建议切换到新版视图，效果更好。

![](img/30b2cbaf364b4fbba944d9526f236af7.png)

在这个页面可以看到应用的核心性能指标，包括请求数、响应时间、错误数等关键数据。

#### 应用拓扑

应用拓扑页面展示了项目的依赖关系图，可以清晰地看到应用和各种中间件的连接情况：

![](img/44c2f86cae35e70fc56cd29e9b0994ea.png)

这个视图对于理解系统架构和排查依赖问题有用。

#### 提供服务

提供服务页面能够统一展示所有接口的调用情况，包括请求量、错误数、平均耗时等核心指标：

![](img/79c40c181801f094b9221c415b983943.png)

点击具体接口还可以深入分析该接口的详细数据（这就是所谓的“下钻分析”）：

![](img/cd1c9812b3699b4326f8d3e966b6c69e.png)

ARMS 还提供了 SQL 调用分析功能，能够监控数据库操作的性能：

![](img/c8fe4c424544afd961c6a798bb3832f4.png)

以及 NoSQL（如 Redis）的调用分析：

![](img/7d227d168354f97e03c9309a90e5edd3.png)

还提供了异常分析功能，可以帮助快速定位和解决应用中的异常问题：

![](img/432114b172cbfc1ae969ba5be8831527.png)

#### 调用链分析

调用链分析是 ARMS 的核心功能之一，可以深度分析单次请求的完整调用路径，快速定位瓶颈点：

![](img/5e080ce08e5769ca51da8c4516263cd1.png)

点击具体的调用记录，在 Trace 详情页面可以看到请求经过的每个环节和对应的耗时，右侧还能显示当时的 JVM 状态：

![](img/dd90a69dec3e084dd54c4ba5cc7645bf.png)

在全链路聚合页面可以清晰地看到树形的调用结构：

![](img/f352197f5c95177f9f51f426f0cfbc7d.png)

点击分析后，会根据特定的 serviceName 和 span 进行过滤分析：

![](img/9c6d752614b562d1ea97554b482d33cf.png)

其中，错误 / 慢 Trace 分析功能特别实用，能够一秒定位到性能瓶颈：

![](img/3a0f8b65a4501a7b0b4ed44408a01d63.png)

#### 依赖服务

依赖服务页面专门监控应用对外部服务的调用情况，比如数据库、缓存等：

![](img/5e931c710c01fec16ed641081c487c39.png)

可以深入到具体依赖的详情页面，比如数据库详情：

![](img/44a367a1a3406f45254fca495600a9de.png)

这里能够看到执行的具体 SQL 语句和慢 SQL，一目了然！

![](img/0423a171f56d405b060a0ee2a3010ffc.png)

还能分析哪些请求对数据库的消耗最大：

![](img/53d0cf101d50a23ad8a36d10df9743c6.png)

#### 实例监控

实例监控页面展示服务器本身的运行状态：

![](img/5315c3b5d6de8e8528583f861d87bff5.png)

可以深入查看某个实例的详细信息：

![](img/4fbaa762d31f40b2d9d9748411d3c85e.png)

JVM 监控提供了堆内存、垃圾回收等关键指标：

![](img/09dee038ecdc5eafb155787b26982019.png)

线程池监控帮助了解线程的使用情况：

![](img/9dc3cbe68ba841cb862c6cfde0b5d39a.png)

甚至还有连接池监控，比如数据库连接池：

![](img/22d9b2d052569ddd4b39b85f40f568c9.png)

机器负载监控显示了系统层面的资源使用情况，比如 CPU、内存利用率，如果发现利用率较高，可能要考虑升配；较低则表示可能存在浪费。

![](img/a4d58feb78422bb09850d3edd525b84d.png)

#### 场景化分析

ARMS 还提供了 5 大场景化分析功能：

1. 异常分析  
2. 日志分析  
3. 数据库分析  
4. 调用链分布  
5. 上下游分析  

我觉得异常分析比较实用，能够按照异常名称进行分类展示，可以快速查看某类异常的出现情况，以及查看异常堆栈信息，从而快速定位错误：

![](img/77dc231a0ccfdf91ea83664cf576fa0b.png)

#### 事件分析

事件分析页面用于管理各种告警事件：

![](img/4424ce9739dd5abbe1708bd6ce56154e.png)

#### 应用配置

在应用配置页面可以设置数据采样率、自定义探针收集的指标：

![](img/7654a4e7c0146a540a57e5afd55a0f8d.png)

还可以开启一些高级功能，比如 Arthas 监控、持续性能剖析等：

![](img/d4e1cd796c89e95d39ed5858c19d666d.png)

💡 不过需要注意的是，收集的数据越多，费用也会相应增加，请按需开启。测试完成后记得关闭不必要的监控功能，避免产生不必要的费用。

### 告警能力

监控和告警天生一对，通常是配套使用的，告警机制能够在问题发生时及时通知相关人员。

创建告警规则的流程很简单：

![](img/5b7d7e98cec969a9c9a7eb6da1bcfdec.png)

ARMS 支持阈值检测和区间检测两种模式。以监控慢 SQL 次数为例：

![](img/b255d2507c044b888d71a794e3f28b79.png)

可以配置告警通知方式、时间段、重复策略等：

![](img/09a4291df84a5b74a554687d2ebbd8a1.png)

创建完成后，可以在告警规则列表中看到，并且支持测试功能：

![](img/9b426c37497d31c7bcc8e713fac0e517.png)

还有一些常见的告警配置，比如应用响应时间超过阈值、错误率超过阈值、数据库连接数过高、JVM 内存使用率过高等。

💡 不过要注意合理配置告警，而且要配置分级告警，否则可能就会出现大家对告警已经麻了，有告警也不处理的情况。

### 扩展知识 - 怎么自己实现监控平台？

可能有同学好奇，为什么 ARMS 只是在启动命令中加了几个参数，就能实现这么全面的监控功能？而且能够支持那么灵活的筛选？这背后的技术原理是什么？

#### 探针技术

首先，数据是通过探针技术 `Java Agent` 收集的。Java Agent 是 JVM 提供的机制，允许在 Java 应用启动时或运行时动态修改字节码，从而实现无侵入式的监控。

利用探针进行监控的原理如下：

1. 字节码增强：Java Agent 通过 Java Instrumentation API 在类加载时拦截字节码，动态插入监控代码。

2. 方法织入：在关键方法（如 HTTP 请求处理、数据库调用等）的入口和出口处织入监控逻辑，记录执行时间、参数、返回值等信息。

3. 数据收集：织入的监控代码会收集各种性能数据，并通过网络传输到监控平台。

4. 链路追踪：通过在请求上下文中传递唯一标识，将分布式调用链串联起来，形成完整的 Trace。

这种方式的优势在于完全不需要修改业务代码，只需要在 JVM 启动时指定 Agent，就能获得全面的监控能力。

![image-20250822185251523](img/34649540043a71eca4f9f0386d814007.png)

#### 数据的维度划分

监控平台之所以能提供如此灵活的筛选和分析能力，关键在于合理的数据维度设计。

以一个 HTTP 请求为例，监控系统会记录 **最细粒度** 的维度信息：

# AI 监控落地：Prometheus + Grafana 业务看板搭建指南

想要还原一次完整的请求链路，必须先抓住最基础的请求特征。监控系统的“原材料”就是这些请求字段：

请求发生的精确时间戳，例如 `2025-08-14 19:30:10`；应用标识，比如 `yu-ai-code-mother`；具体的接口路径，如 `/api/app/generate`；HTTP 方法，例如 `POST`；响应状态码，代表请求成败，比如 `200`；接口耗时，服务端处理所花时间，如 `150ms`；客户端 IP，请求来源地址，如 `127.0.0.1`；以及业务维度的用户 ID，例如 `12345`。

有了这些原子级数据，监控平台就能开展多维度聚合分析，比如按分钟、小时或天统计请求量；按接口评估性能表现；按状态码计算成功率与错误率；按用户挖掘行为模式。

## 三、Prometheus + Grafana 业务监控

之前借助 ARMS 实现了系统级监控，这种方式简单高效，适合快速获得全面的监控能力。但 ARMS 主要关注通用系统指标，如果要监控业务特有的指标，比如大模型的 Token 使用量、用户活跃度等，就需要自定义的监控方案。

回到最初的几个核心问题，都需要我们自己来考虑：

第一，统计什么？监控 AI 模型调用相关的业务指标。
第二，如何收集？通过在代码中埋点的方式主动收集数据。
第三，如何存储？使用 Prometheus 时序数据库存储指标数据。
第四，如何展示？通过 Grafana 构建可视化监控仪表板。

下面进入方案设计阶段，依次对这几个问题展开。

### 监控指标设计

首先要明确要监控哪些维度和业务指标。根据 [LangChain4j 可观测性文档](https://docs.langchain4j.dev/tutorials/observability)，可以获取以下数据：

**维度方面：**
- 用户 ID
- 应用 ID
- 模型名称
- 最大输出 Token 数（maxOutputTokens）
- AI 回复消息内容
- 模型生成停止的原因（Finish Reason）
- 调用状态（成功或失败）
- 请求时间
- 调用失败时的错误信息

**指标方面：**
- 输入 Token 数量
- 输出 Token 数量
- 总消耗 Token 数量
- 响应时长

有了这些数据，能进行的分析非常丰富：

1. 模型调用分析：统计不同时间窗口（分钟/小时/天）内各模型、用户、应用的调用次数趋势
2. 模型性能分析：分析各模型的平均响应时间，以及响应时间分布的 P50/P90/P95/P99 百分位数
3. Token 消耗分析：监控不同时间窗口（分钟/小时/天）内输入 Token、输出 Token、总 Token 的消耗
4. 热门应用排行：按调用次数对应用进行排序，识别调用 AI 最频繁的应用
5. 用户活跃排行：按调用次数对用户进行排序，识别调用 AI 最频繁的用户
6. 应用 Token 消耗排行：按 Token 消耗量对应用进行排序，识别消耗最高的应用
7. 用户 Token 消耗排行：按 Token 消耗量用户进行排序，识别消耗最高的用户
8. 错误分析：统计各模型的失败次数，以及不同错误类型的分布占比

### 数据收集方式

在业务监控中，数据收集需要开发者手动埋点，因为只有业务开发者才知道要收集什么信息、从哪里收集、什么时候收集。

跟业界主流的可观测性实现方案一样，我们的策略是在业务层收集 **最原始、最细粒度** 的数据，这样在查询层就能进行灵活的聚合分析。

怎么获取原始数据呢？

LangChain4j 提供了 [可观测性支持](https://docs.langchain4j.dev/tutorials/observability/)，通过定义 Listener 来获取大模型的调用信息。

![](img/63c544a91499bef5a7d543e11c0d9cf6.png)

### 数据存储方案 - Prometheus

即使没有学过 Prometheus，也应该知道可以通过数据库存储的方式实现监控统计。

比如将监控数据存储到 MySQL 等关系型数据库中（或者 Elasticsearch），之后从数据库中读取。适合需要持久化保存详细数据的场景，而且比较灵活，可以自己写 SQL 实现复杂的查询和关联分析。

但缺点是收集监控数据可能会比较频繁，需要频繁写入数据库，容易对应用性能产生影响。

因此，专业的事情交给专业的中间件来做吧！

#### 什么是 Prometheus？

[Prometheus](https://prometheus.io/docs/introduction/overview/) 是一个开源的监控系统，专门为时序数据的收集、存储和查询而设计。

Prometheus 的核心理念是将所有监控数据以 **时间序列** 的形式存储。根据它的 [数据模型](https://prometheus.io/docs/concepts/data_model/)，每个时间序列都由指标名称和一组标签唯一标识。比如 `http_requests_total{method="POST", handler="/api/yupi"}` 就表示一个记录 POST 请求接口总数的时间序列。

这样一来，Prometheus 能够高效地处理监控场景中的时间范围查询，比如过去一小时内各个接口的平均响应时间、CPU 使用率超过 80% 的服务器列表等。

#### 核心组件架构

Prometheus 包含几个关键组件，职责明确：

1. Prometheus Server：整个系统的核心，负责数据收集、存储和查询。它定期从配置的目标 **拉取** 指标数据，将数据存储在本地的时序数据库中，并提供 PromQL 查询语言来支持复杂的数据分析。
2. Exporter：翻译器，将第三方系统（如数据库、操作系统、消息队列等）的指标转换为 Prometheus 格式。比如 Node Exporter 可以收集 Linux 系统的 CPU、内存、磁盘等指标，MySQL Exporter 可以收集数据库的性能指标。
3. Alertmanager：处理告警规则和通知分发。当指标触发预设的告警条件时，它负责将告警信息发送给相应的人员或系统，支持邮件等多种通知方式。
4. 客户端库：提供各种编程语言的 SDK，方便开发者在应用代码中埋点收集自定义指标。这些库封装了指标类型的创建和管理，让开发者能够专注于业务逻辑。

![](img/a7b1d02d9d0e16bc7f3e093d8b56037b.png)

#### 数据收集原理

Prometheus 采用 **拉取模式** 来收集指标数据，而不是由项目主动推送数据，这是它的核心特征。

它会定期向配置的目标发起 HTTP 请求，从 `/metrics` 端点获取指标数据。

拉模式的好处是：

1. 简单可靠：基于标准 HTTP 协议，无需复杂的消息队列或特殊的网络配置
2. 监控目标的发现和管理更加灵活：Prometheus 可以通过服务发现机制自动发现新的监控目标。而且将监控的控制权交给 Prometheus，可以避免目标服务的监控数据推送失败影响业务逻辑。

我们可以通过 [Jobs 和 Instances](https://prometheus.io/docs/concepts/jobs_instances/) 配置需要拉取的数据任务和服务实例，当 Prometheus 抓取目标时，会自动为每个时间序列添加 `job` 和 `instance` 标签来标识数据来源。同时还会生成一些元指标，比如 `up` 指标表示目标是否可达，`scrape_duration_seconds` 记录抓取耗时，这些信息对于监控系统自身的健康检查非常有用。

#### 指标类型

如果想在项目中自定义指标收集，需要先了解 Prometheus 的 4 种核心 [指标类型](https://prometheus.io/docs/concepts/metric_types/)，每种类型都针对不同的监控场景进行了优化。

1. Counter：累积计数器，只能增加或重置为零，适合统计请求总数、错误次数等单调递增的指标。在我们的 AI 监控场景中，`ai_model_requests_total` 大模型请求总数就是一个典型的 Counter 指标。
2. Gauge：仪表盘类型，数值可以任意上下波动，适合记录当前状态值，比如内存使用量、当前在线用户数、队列长度等。
3. Histogram：直方图类型，用于观察数据分布情况，比如请求响应时间的分布。它会自动生成多个时间序列，包括各个桶的计数、总和以及总数，可以用来计算百分位数等统计指标。
4. Summary：和 Histogram 类似，但它在客户端预先计算百分位数，适合需要精确百分位数计算但对网络传输有要求的场景。

通过合理选择指标类型，我们可以用最小的存储开销获得最大的监控价值。

#### 存储机制

提到拉模式，可能会有朋友误以为 Prometheus 不存储数据，实际上它拥有自己的高性能时间序列数据库 [TSDB](https://prometheus.io/docs/prometheus/latest/storage/)，单节点就能处理数百万个时间序列，满足大部分企业的监控需求。

新写入的数据首先存储在内存中，达到时间阈值（每 2 小时一个数据块）后批量写入磁盘，这种设计在保证查询性能的同时也提供了良好的写入吞吐量。预写日志 WAL 机制确保了数据的可靠性，即使系统崩溃也不会丢失数据。

![image-20250822185304390](img/5799817ab764204023c4fc52280d91cd.png)

### 什么是 Grafana？

[Grafana](https://grafana.com/) 是一个开源的数据可视化平台，专门用于创建监控看板。它可以连接多种数据源（包括 Prometheus、MySQL、PostgreSQL、Elasticsearch 等），并提供丰富的图表类型和可视化选项。

![](img/9a626d0879d2858001e7ca2bdfc8a4aa.png)

虽然 Grafana 是一个功能非常丰富的企业级产品，拥有告警管理、用户权限控制、插件生态、云服务集成等高级特性，但对于我们目前的需求来说，将它当作一个看板工具来使用，知道怎么创建看板和接入数据进行展示就足够了。

### 环境准备

接下来我们先开始搭建 Prometheus + Grafana 监控环境。

为了照顾不便安装 Docker 或不熟悉 Docker 的同学，我这里使用普通的安装方式，会 Docker 的同学用 Docker 启动更方便。

#### Prometheus 安装

第一步：访问 [Prometheus 下载页面](https://prometheus.io/download/)，选择对应的操作系统和架构。

第二步：下载并解压到不包含中文路径的目录。

第三步：查看默认配置文件 `prometheus.yml`，关键配置如下：

\# 抓取配置 scrape\_configs: # Prometheus 自身监控 - job\_name: "prometheus" static\_configs: - targets: \["localhost:9090"\] labels: app: "prometheus" 

默认配置会监控 Prometheus 自己，这样我们可以先测试环境是否正常。

第四步：启动 Prometheus：

./prometheus --config.file=prometheus.yml 

启动成功后会在 9090 端口提供服务。

第五步：访问 [http://localhost:9090](http://localhost:9090/) 进入管理界面，建议开启本地时间（不然时间可能少 8 个小时）：

![](img/82cd3eb95530753aa48feb8eb9c2087c.png)

访问 http://localhost:9090/metrics 可以看到 Prometheus 自身暴露的指标数据：

![](img/59450fccd48b6ba361283cd9832b347c.png)

这就是 Prometheus 期望的指标数据格式，每个应用都需要在 `/metrics` 端点暴露类似的数据。

第六步：在 Prometheus 查询界面可以输入 [PromQL 表达式](https://prometheus.io/docs/prometheus/latest/querying/basics/) 查看指标：

prometheus\_target\_interval\_length\_seconds 

这个指标记录了 Prometheus 抓取目标之间的实际时间间隔，比如你配置每 15 秒抓取一次，但实际可能是 14.8 秒或 15.2 秒，这个指标就记录这些实际值。

![](img/9534ba68c27398221f4fea0ec80b4d02.png)

第七步：在 Graph 页签可以查看可视化图表，比如计算过去 1 分钟内 Prometheus 每秒平均创建的内存数据块数：

rate(prometheus\_tsdb\_head\_chunks\_created\_total\[1m\]) 

如图：

![](img/37b5f75f305838e5b5bc86a6cef50263.png)

#### Grafana 安装

第一步：访问 [Grafana 下载页面](https://grafana.com/grafana/download)，根据操作系统选择对应的安装包。

第二步：按照对应系统的 [安装文档](https://grafana.com/docs/grafana/latest/setup-grafana/installation/) 进行安装。比如 Windows 系统直接执行 `grafana-server.exe`，Mac 系统执行下列命令：

./bin/grafana server 

第三步：访问 [http://localhost:3000](http://localhost:3000/) 查看看板，默认登录账号密码都是 `admin`：

![](img/14491ebec9da1e2557d060ac7b63a425.png)

#### Grafana 整合 Prometheus

Grafana 与 Prometheus 打配合的 [工作原理](https://grafana.com/docs/grafana/latest/datasources/prometheus/) 很简单：Grafana 通过 HTTP API 从 Prometheus 查询数据，然后以图表形式展示。用户可以编写 PromQL 表达式来实现灵活的数据分析。

下面我们先来跑通一下整合流程。

第一步：参考 [官方文档](https://grafana.com/docs/grafana/latest/getting-started/get-started-grafana-prometheus/)，登录 Grafana 后，需要先添加 Prometheus 作为数据源：

![](img/c9653ae674e29a6a607a2a0fc7c470ad.png)

配置 Prometheus 服务器地址，然后测试连接：

![](img/f0a53da847d1017b3a28c496771e4625.png)

第二步：快速导入现成的仪表板模板：

![](img/03825caf8959ecea8191f21fcaa79d8d.png)

第三步：进入看板页面，查看导入的看板：

![](img/ced28d5dbdcd9b99318a0ff95ca7debc.png)

第四步：查看看板详情，一个仪表板可以包含多个 Panel（图表面板）：

![](img/c157708aae91a1b174057da42ec4ae27.png)

每个 Panel 都可以查看具体的数据、状态和查询语句：

![](img/34647ae5c5ef7b468f5490f62603b512.png)

### 开发实现

环境准备就绪后，接下来在我们的 AI 零代码应用生成平台中实现业务监控功能。

#### 1、引入依赖

在 `pom.xml` 中添加必要的依赖：

<dependency> <groupId>org.springframework.boot</groupId> <artifactId>spring-boot-starter-actuator</artifactId> </dependency> <dependency> <groupId>io.micrometer</groupId> <artifactId>micrometer-registry-prometheus</artifactId> </dependency> 

建议大家理解每个依赖的作用：

第一，[spring-boot-starter-actuator](https://docs.spring.io/spring-boot/reference/actuator/enabling.html)：Actuator 提供生产就绪的监控基础设施，暴露各种管理和监控端点。它是应用与外部监控系统交互的窗口，但本身不负责指标数据的收集。

第二，micrometer-core：Micrometer 是真正的指标收集引擎，负责收集 JVM、HTTP、数据库等各种指标数据。它提供统一的 API 让开发者可以创建自定义指标（类似于一个门面），是整个监控体系的数据生产者。

# Spring Boot AI 对接 Prometheus 监控指南

要把 Spring Boot 应用的监控数据送到 Prometheus，micrometer-registry-prometheus 适配器是核心。它的作用是把 Micrometer 收集到的指标转换成 Prometheus 能识别的文本协议，并在应用中自动暴露 `/actuator/prometheus` 接口。Prometheus Server 只需定时轮询该地址，就能抓取标准格式的监控数据，进而完成持续监控与告警配置。

#### 2、开放 Actuator 监控端点

想让 Prometheus 抓到指标，首先要在 `application.yml` 里启用 Actuator，并暴露需要的端点：

management:
  endpoints:
    web:
      exposure:
        include: health,info,prometheus
  endpoint:
    health:
      show-details: always

重启项目后，浏览器打开 `http://localhost:8123/api/actuator/prometheus`，即可查看 Spring Boot 内置的系统级监控指标。

![](img/10f4a66ba0a80883e95d8486bce4f352.png)

#### 3、跨线程监控上下文传递

业务监听器常常需要拿到业务维度信息（比如 appId、userId），这时候用 ThreadLocal 传递比较合适。

1）在 `monitor` 包下新建上下文实体 MonitorContext：

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class MonitorContext implements Serializable {
    private String userId;
    private String appId;

    @Serial
    private static final long serialVersionUID = 1L;
}

根据实际需要，还可以扩充 `requestId`、`chatHistoryId` 等字段。

2）编写上下文持有者 MonitorContextHolder，封装 ThreadLocal 的存、取、删操作：

@Slf4j
public class MonitorContextHolder {
    private static final ThreadLocal<MonitorContext> CONTEXT_HOLDER = new ThreadLocal<>();

    /**
     * 写入监控上下文
     */
    public static void setContext(MonitorContext context) {
        CONTEXT_HOLDER.set(context);
    }

    /**
     * 读取当前监控上下文
     */
    public static MonitorContext getContext() {
        return CONTEXT_HOLDER.get();
    }

    /**
     * 移除监控上下文
     */
    public static void clearContext() {
        CONTEXT_HOLDER.remove();
    }
}

3）在 `AppServiceImpl` 的 `chatToGenCode` 方法里写入上下文，并在 AI 流式调用结束后清理：

// 5. 参数校验通过后，把用户消息存入对话历史
chatHistoryService.addChatMessage(appId, message, ChatHistoryMessageTypeEnum.USER.getValue(), loginUser.getId());

// 6. 初始化监控上下文
MonitorContextHolder.setContext(
    MonitorContext.builder()
        .userId(loginUser.getId().toString())
        .appId(appId.toString())
        .build()
);

// 7. 发起 AI 流式代码生成
Flux<String> codeStream = aiCodeGeneratorFacade.generateAndSaveCodeStream(message, codeGenTypeEnum, appId);

// 8. 整合 AI 返回内容并在流结束后落盘对话历史
return streamHandlerExecutor.doExecute(codeStream, chatHistoryService, appId, loginUser, codeGenTypeEnum)
    .doFinally(signalType -> {
        // 流结束时清理（无论成功、失败还是取消）
        MonitorContextHolder.clearContext();
    });

清理操作必须放在流式响应结束时执行，而不是方法返回之前，这样整个请求生命周期内都能从上下文里读到业务信息。

#### 4、实现 AI 业务指标采集器

接下来编写 AiModelMetricsCollector，负责汇总业务数据并转换成 Prometheus 指标。核心思路很简单：把最细粒度的数据按维度分类统计即可。

采集器需要提供多个方法，分别记录请求量、错误数、Token 消耗和响应耗时，下面只列出核心代码：

@Component
@Slf4j
public class AiModelMetricsCollector {
    @Resource
    private MeterRegistry meterRegistry;

    // 按指标类型缓存已创建的监控对象，防止重复注册
    private final ConcurrentMap<String, Counter> requestCountersCache = new ConcurrentHashMap<>();
    private final ConcurrentMap<String, Timer> responseTimersCache = new ConcurrentHashMap<>();

    /**
     * 记录请求次数
     */
    public void recordRequest(String userId, String appId, String modelName, String status) {
        String key = String.format("%s_%s_%s_%s", userId, appId, modelName, status);
        Counter counter = requestCountersCache.computeIfAbsent(key, k ->
            Counter.builder("ai_model_requests_total")
                .description("AI模型总请求次数")
                .tag("user_id", userId)
                .tag("app_id", appId)
                .tag("model_name", modelName)
                .tag("status", status)
                .register(meterRegistry)
        );
        counter.increment();
    }

    // 错误记录和 Token 统计代码略

    /**
     * 记录响应耗时
     */
    public void recordResponseTime(String userId, String appId, String modelName, Duration duration) {
        String key = String.format("%s_%s_%s", userId, appId, modelName);
        Timer timer = responseTimersCache.computeIfAbsent(key, k ->
            Timer.builder("ai_model_response_duration_seconds")
                .description("AI模型响应时间")
                .tag("user_id", userId)
                .tag("app_id", appId)
                .tag("model_name", modelName)
                .register(meterRegistry)
        );
        timer.record(duration);
    }
}

这里有两点要注意：

1. 指标类型选用：Counter 适合累加类指标（如请求次数、错误次数、Token 数量）；Timer 适合统计耗时（如 AI 模型响应时间）。
2. 缓存监控对象：Micrometer 对相同维度组合会生成唯一指标，通过缓存复用 Counter / Timer 实例，避免每次调用都执行一遍 `builder()...register()` 流程。

#### 5、编写 AI 调用监听器

利用 LangChain4j 写监听器来驱动指标采集，这是整套监控体系的核心。下面是监听 AI 请求与响应的关键代码：

@Component
@Slf4j
public class AiModelMonitorListener implements ChatModelListener {
    // 存储请求开始时刻
    private static final String REQUEST_START_TIME_KEY = "request_start_time";
    // 跨线程传递监控上下文
    private static final String MONITOR_CONTEXT_KEY = "monitor_context";

    @Resource
    private AiModelMetricsCollector aiModelMetricsCollector;

    @Override
    public void onRequest(ChatModelRequestContext requestContext) {
        // 写入请求开始时间戳
        requestContext.attributes().put(REQUEST_START_TIME_KEY, Instant.now());

        // 从本地线程上下文取出业务信息
        MonitorContext context = MonitorContextHolder.getContext();
        String userId = context.getUserId();
        String appId = context.getAppId();
        requestContext.attributes().put(MONITOR_CONTEXT_KEY, context);

        // 解析模型名称
        String modelName = requestContext.chatRequest().modelName();

        // 上报请求发起指标
        aiModelMetricsCollector.recordRequest(userId, appId, modelName, "started");
    }

    @Override
    public void onResponse(ChatModelResponseContext responseContext) {
        Map<Object, Object> attributes = responseContext.attributes();

        // 从上下文属性中恢复监控信息
        MonitorContext context = (MonitorContext) attributes.get(MONITOR_CONTEXT_KEY);
        String userId = context.getUserId();
        String appId = context.getAppId();

        // 解析模型名称
        String modelName = responseContext.chatResponse().modelName();

        // 上报成功请求
        aiModelMetricsCollector.recordRequest(userId, appId, modelName, "success");

        // 记录响应耗时
        recordResponseTime(attributes, userId, appId, modelName);

        // 记录 Token 消耗
        recordTokenUsage(responseContext, userId, appId, modelName);
    }

    // 错误监听逻辑略

    /**
     * 记录响应耗时
     */
    private void recordResponseTime(Map<Object, Object> attributes, String userId, String appId, String modelName) {
        Instant startTime = (Instant) attributes.get(REQUEST_START_TIME_KEY);
        Duration responseTime = Duration.between(startTime, Instant.now());
        aiModelMetricsCollector.recordResponseTime(userId, appId, modelName, responseTime);
    }

    /**
     * 记录 Token 使用量
     */
    private void recordTokenUsage(ChatModelResponseContext responseContext, String userId, String appId, String modelName) {
        TokenUsage tokenUsage = responseContext.chatResponse().metadata().tokenUsage();
        if (tokenUsage != null) {
            aiModelMetricsCollector.recordTokenUsage(userId, appId, modelName, "input", tokenUsage.inputTokenCount());
            aiModelMetricsCollector.recordTokenUsage(userId, appId, modelName, "output", tokenUsage.outputTokenCount());
            aiModelMetricsCollector.recordTokenUsage(userId, appId, modelName, "total", tokenUsage.totalTokenCount());
        }
    }
}

两个关键细节需要注意：

1. 线程切换：请求监听通常在主线程触发，但响应监听可能运行在其他线程，因此要通过 AI 上下文的 attributes 在线程间传递上下文数据。
2. 时长计算：请求发起时记录时间戳，响应返回时再计算时间差，得到精确的响应时长。

随后，把监听器注册到 AI 模型配置类 `ReasoningStreamingChatModelConfig` 和 `StreamingChatModelConfig` 中：

@Resource
private AiModelMonitorListener aiModelMonitorListener;

@Bean
@Scope("prototype")
public StreamingChatModel streamingChatModelPrototype() {
    return OpenAiStreamingChatModel.builder()
        // ... 省略其他配置
        .listeners(List.of(aiModelMonitorListener))
        .build();
}

#### 6、验证监控生效情况

前端发起一次 AI 对话请求（需经过 `chatToGenCode` 接口），检查监听器是否被正常触发。

请求监听器成功触发，且能正确获取上下文业务信息：

![](img/d68fd15d6849effc0e619ce9ab547a1d.png)

响应监听器触发，并能读取请求耗时与上下文数据：

![](img/ce01c1e26470fa2df6e391b651466361.png)

查看 Prometheus 指标输出：

![](img/57a920b9c8284531346d2ab8588bfa81.png)

可以看到相同维度的指标已自动聚合，各项监控数据统计无误。

#### 7、配置 Prometheus 抓取任务

为 Prometheus 添加一个抓取任务，让其定期从应用拉取监控数据：

# 抓取配置
scrape_configs:
  # Prometheus 自身监控
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']

  # Spring Boot 应用监控
  - job_name: 'yu-ai-code-mother'
    metrics_path: '/api/actuator/prometheus'
    static_configs:
      - targets: ['localhost:8123']
    scrape_interval: 10s
    scrape_timeout: 10s

使用新配置启动 Prometheus：

./prometheus --config.file=<配置文件路径>

启动后，可在 Prometheus 中查询自定义的业务监控指标：

![](img/34a268783eab2df510a06c4f23e7bc49.png)

#### 8、搭建 Grafana 监控看板

数据准备就绪之后，接下来在 Grafana 中搭建监控看板，把 AI 模型的调用量、响应时长、Token 消耗等关键指标以可视化方式呈现出来。

手动做图太累？让 AI 帮你生成 Grafana 看板 JSON

一个个手动建图表，不仅费时费力，还容易出错。其实有一条更高效的捷径：直接让 AI 帮你生成完整的看板 JSON 配置，一键导入即用。

想让 AI 出活儿，你只需要给它三样东西：明确的需求说明、一份数据样例，还有 Grafana 的规范要求。剩下的交给 AI，它就能帮你输出可直接使用的配置文件。

拿到 JSON 之后，直接导入到平台里，就能快速搭建起完整的监控看板：

![](img/3eea49959e2597e299f59c36cf92b34d.png)

![](img/97596f28eee13c5a5fae78ca1a71b2fa.png)

配置代码已整理到开源仓库：https://github.com/liyupi/yu-ai-code-mother/blob/master/grafana/ai_model_grafana_config.json 

实际呈现效果如下：

![](img/aa1bab0ba7544bbe51d7c41c6ecd7198.png)

好了，本期内容就到这里。希望大家掌握这些技术点和可观测性的落地套路，为项目构建合理的监控分析体系，把 AI 应用做得更稳更可靠。

## 更多

💻 编程学习交流：[编程导航](https://github.com/liyupi/code-nav)  

📃 简历快速制作：[老鱼简历](https://github.com/liyupi/laoyujianli)  

✏️ 面试刷题神器：[面试鸭](https://github.com/liyupi/mianshiya)