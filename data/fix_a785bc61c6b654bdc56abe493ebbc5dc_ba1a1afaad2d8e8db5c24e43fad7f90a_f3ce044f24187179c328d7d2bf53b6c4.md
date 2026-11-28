# AI 业务监控落地：Prometheus + Grafana 实战指南

想要完整还原一次请求的全过程，首先需要抓住最底层的请求特征。监控体系的基础原料包含以下字段：

- 请求发生的精确时刻，例如 `2025-08-14 19:30:10`
- 应用标识，比如 `yu-ai-code-mother`
- 接口路径，即具体被调用的 API 地址，例如 `/api/app/generate`
- HTTP 方法，请求方式如 `POST`
- 响应状态码，代表请求成败，例如 `200`
- 接口耗时，服务端处理所花时间，例如 `150ms`
- 客户端 IP，请求来源地址，如 `127.0.0.1`
- 用户 ID，业务层面的用户标识，例如 `12345`

有了这些原子级数据，监控平台就能从多个维度进行汇总分析，比如：

1. 按时间维度聚合，统计每分钟、每小时或每天的请求量  
2. 按接口维度聚合，评估各接口的性能表现  
3. 按状态码聚合，计算成功率与错误率  
4. 按用户聚合，挖掘用户行为模式  

## 三、Prometheus + Grafana 业务监控

前面我们借助 ARMS 完成了系统层面的监控，这种方法上手快，能快速覆盖通用系统指标。不过 ARMS 更多关注基础设施和通用指标。如果你想关注业务特有的数据，比如大模型的 Token 消耗、用户活跃度等，就需要一套自定义的监控方案。

回到最初，我们需要亲自解决四个核心问题：

1. 监控什么？聚焦 AI 模型调用相关的业务指标  
2. 怎么采集？在代码中植入埋点，主动采集数据  
3. 存到哪里？借助 Prometheus 时序数据库保存指标  
4. 怎么展示？利用 Grafana 搭建可视化监控面板  

接下来，我们围绕这四个问题，依次展开方案设计。

### 监控指标设计

首先要确定要跟踪哪些维度和业务指标。参考 [LangChain4j 可观测性文档](https://docs.langchain4j.dev/tutorials/observability)，可以获取以下数据：

#### 监控维度

1. 用户 ID  
2. 应用 ID  
3. 模型名称  
4. 最大输出 Token 数（maxOutputTokens）  
5. AI 生成的回复内容  
6. 模型停止生成的原因（Finish Reason）  
7. 调用状态（成功或失败）  
8. 请求发生时间  
9. 调用失败时的错误详情  

#### 核心指标

1. 输入 Token 数量  
2. 输出 Token 数量  
3. 总 Token 消耗量  
4. 响应时长  

#### 可开展的分析

数据齐全后，可以开展多方面的分析：

1. 模型调用趋势：按分钟、小时或天为窗口，统计不同模型、用户、应用的调用次数变化  
2. 模型性能表现：分析各模型的平均响应时间，以及 P50/P90/P95/P99 等响应时间分位数  
3. Token 消耗情况：在不同时间窗口内，监控输入 Token、输出 Token 和总 Token 的使用量  
4. 热门应用排行：按调用次数对应用排序，找出调用 AI 最频繁的应用  
5. 用户活跃排行：按调用次数对用户排序，找出调用 AI 最频繁的用户  
6. 应用 Token 消耗排行：按 Token 消耗量对应用排序，识别耗 Token 最多的应用  
7. 用户 Token 消耗排行：按 Token 消耗量对用户排序，识别耗 Token 最多的用户  
8. 错误分布分析：统计各模型的失败次数，以及不同错误类型所占比例  

### 数据采集机制

在业务监控中，数据采集依赖开发者手动埋点，因为只有业务开发者清楚要采集什么、从哪里采集、什么时候采集。

与业界主流的可观测性实践一致，我们的策略是在业务层采集 **最原始、最细粒度** 的数据。这样在查询层才能灵活地进行聚合分析。

具体怎么获取这些原始数据呢？

LangChain4j 提供了 [可观测性支持](https://docs.langchain4j.dev/tutorials/observability/)，通过自定义 Listener 可以获取大模型的调用信息。

[PRE0]

### 数据存储方案：Prometheus

即便没接触过 Prometheus，也知道可以用数据库来存储监控数据。

比如把监控数据写入 MySQL 等关系型数据库（或 Elasticsearch），之后再从数据库读取。这种方式适合需要长期保存详细数据的场景，灵活性高，可以用 SQL 做复杂查询和关联分析。

但缺点也很明显：监控数据写入频繁，频繁操作数据库容易拖累应用性能。

所以，专业的事情还是交给专业的中间件！

#### Prometheus 是什么？

[Prometheus](https://prometheus.io/docs/introduction/overview/) 是一个开源监控系统，专门为时序数据的采集、存储和查询而设计。

Prometheus 的核心思想：把所有监控数据以 **时间序列** 形式存储。根据它的 [数据模型](https://prometheus.io/docs/concepts/data_model/)，每条时间序列由指标名称和一组标签唯一标识。例如 `http_requests_total{method="POST", handler="/api/yupi"}` 表示记录 POST 请求接口总数的一个时间序列。

这样一来，Prometheus 可以高效处理监控场景中的时间范围查询，比如查询过去一小时内各接口的平均响应时间，或列出 CPU 使用率超过 80% 的服务器。

#### 核心组件架构

Prometheus 包含几个职责分明的关键组件：

1. Prometheus Server：整个系统的核心，负责数据采集、存储和查询。它会定期从配置的目标 **拉取** 指标数据，写入本地的时序数据库，并提供 PromQL 查询语言支持复杂分析。  
2. Exporter：相当于翻译器，把第三方系统（如数据库、操作系统、消息队列等）的指标转换为 Prometheus 格式。Node Exporter 可采集 Linux 系统的 CPU、内存、磁盘指标；MySQL Exporter 可采集数据库性能指标。  
3. Alertmanager：负责告警规则处理和通知分发。当指标触发预设告警条件时，它会将告警发送给相应人员或系统，支持邮件等多种通知方式。  
4. 客户端库：提供各种编程语言的 SDK，方便开发者在应用代码中埋点采集自定义指标。这些库封装了指标类型的创建与管理，让开发者专注于业务逻辑。  

[PRE1]

#### 数据采集原理

Prometheus 采用 **拉取模式** 采集指标，而不是由应用主动推送数据，这是它的核心特征。

它会定期向配置的目标发起 HTTP 请求，从 `/metrics` 端点获取指标数据。

拉取模式的优势：

1. 简单可靠：基于标准 HTTP 协议，无需复杂消息队列或特殊网络配置  
2. 监控目标发现与管理更灵活：Prometheus 可通过服务发现机制自动发现新目标；同时把监控控制权交给 Prometheus，避免目标服务推送失败影响业务逻辑  

通过 [Jobs 和 Instances](https://prometheus.io/docs/concepts/jobs_instances/) 配置需要拉取的数据任务和服务实例。Prometheus 抓取目标时，会自动为每条时间序列添加 `job` 和 `instance` 标签标识数据来源。同时还会生成一些元指标，比如 `up` 表示目标是否可达，`scrape_duration_seconds` 记录抓取耗时，这些信息对监控系统自身的健康检查非常有用。

#### 指标类型

如果要在项目中自定义指标采集，需要先了解 Prometheus 的 4 种核心 [指标类型](https://prometheus.io/docs/concepts/metric_types/)，每种类型针对不同监控场景优化：

1. Counter：累积计数器，只能增加或重置为零，适合统计请求总数、错误次数等单调递增指标。在 AI 监控场景中，`ai_model_requests_total`（大模型请求总数）就是典型的 Counter 指标。  
2. Gauge：仪表盘类型，数值可任意上下波动，适合记录当前状态值，比如内存使用量、当前在线用户数、队列长度等。  
3. Histogram：直方图类型，用于观察数据分布情况，比如请求响应时间分布。它会自动生成多个时间序列，包括各桶计数、总和及总数，可用于计算百分位数等统计指标。  
4. Summary：与 Histogram 类似，但在客户端预先计算百分位数，适合需要精确百分位数计算且对网络传输有要求的场景。  

通过合理选择指标类型，可以用最小的存储开销获得最大的监控价值。

#### 存储机制

提到拉取模式，可能有朋友误以为 Prometheus 不存储数据，但实际上它拥有高性能的时间序列数据库 [TSDB](https://prometheus.io/docs/prometheus/latest/storage/)，单节点就能处理数百万个时间序列，足以满足大多数企业监控需求。

新写入的数据首先存入内存，达到时间阈值（每 2 小时一个数据块）后批量写入磁盘。这种设计既保证查询性能，又提供良好的写入吞吐量。预写日志 WAL 机制确保了数据可靠性，即使系统崩溃也不会丢失数据。

[PRE2]

### 什么是 Grafana？

[Grafana](https://grafana.com/) 是一个开源的数据可视化平台，专门用于创建监控看板。它能连接多种数据源（包括 Prometheus、MySQL、PostgreSQL、Elasticsearch 等），并提供丰富的图表类型和可视化选项。

[PRE3]

虽然 Grafana 是功能非常丰富的企业级产品，拥有告警管理、用户权限控制、插件生态、云服务集成等高级特性，但就我们目前的需求而言，把它当作一个看板工具即可，掌握如何创建看板和接入数据展示就够了。

### 环境准备

接下来开始搭建 Prometheus + Grafana 监控环境。

为了照顾不便安装 Docker 或不熟悉 Docker 的同学，这里使用普通的安装方式。会用 Docker 的同学，用 Docker 启动会更方便。

#### Prometheus 安装

1. 访问 [Prometheus 下载页面](https://prometheus.io/download/)，选择对应操作系统和架构。  
2. 下载并解压到不含中文路径的目录。  
3. 查看默认配置文件 `prometheus.yml`，关键配置如下：

\# 抓取配置 scrape\_configs: # Prometheus 自身监控 - job\_name: "prometheus" static\_configs: - targets: \["localhost:9090"\] labels: app: "prometheus" 

默认配置会监控 Prometheus 自身，这样可以先测试环境是否正常。

4. 启动 Prometheus：

./prometheus --config.file=prometheus.yml 

启动成功后会在 9090 端口提供服务。

5. 访问 [http://localhost:9090](http://localhost:9090/) 进入管理界面，建议开启本地时间（否则时间可能少 8 个小时）：

[PRE4]

访问 http://localhost:9090/metrics 可以看到 Prometheus 自身暴露的指标数据：

[PRE5]

这就是 Prometheus 期望的指标数据格式，每个应用都需要在 `/metrics` 端点暴露类似的数据。

6. 在 Prometheus 查询界面可输入 [PromQL 表达式](https://prometheus.io/docs/prometheus/latest/querying/basics/) 查看指标：

prometheus\_target\_interval\_length\_seconds 

这个指标记录了 Prometheus 抓取目标之间的实际时间间隔，比如你配置每 15 秒抓取一次，实际可能是 14.8 秒或 15.2 秒，这个指标就记录这些实际值。

[PRE6]

7. 在 Graph 页签可查看可视化图表，比如计算过去 1 分钟内 Prometheus 每秒平均创建的内存数据块数：

rate(prometheus\_tsdb\_head\_chunks\_created\_total\[1m\]) 

如图：

[PRE7]

#### Grafana 安装

1. 访问 [Grafana 下载页面](https://grafana.com/grafana/download)，根据操作系统选择对应安装包。  
2. 按照对应系统的 [安装文档](https://grafana.com/docs/grafana/latest/setup-grafana/installation/) 进行安装。比如 Windows 系统直接执行 `grafana-server.exe`，Mac 系统执行下列命令：

./bin/grafana server 

3. 访问 [http://localhost:3000](http://localhost:3000/) 查看看板，默认登录账号密码都是 `admin`：

[PRE8]

#### Grafana 与 Prometheus 集成

Grafana 与 Prometheus 协作的 [工作原理](https://grafana.com/docs/grafana/latest/datasources/prometheus/) 很简单：Grafana 通过 HTTP API 从 Prometheus 查询数据，再以图表形式展示。用户可以编写 PromQL 表达式实现灵活数据分析。

下面先跑通整合流程。

1. 参考 [官方文档](https://grafana.com/docs/grafana/latest/getting-started/get-started-grafana-prometheus/)，登录 Grafana 后，先添加 Prometheus 作为数据源：

[PRE9]

配置 Prometheus 服务器地址，然后测试连接：

[PRE10]

2. 快速导入现成的仪表板模板：

[PRE11]

3. 进入看板页面，查看导入的看板：

[PRE12]

4. 查看看板详情，一个仪表板可以包含多个 Panel（图表面板）：

[PRE13]

每个 Panel 都可以查看具体的数据、状态和查询语句：

[PRE14]

### 开发实现

环境准备就绪后，接下来在 AI 零代码应用生成平台中实现业务监控功能。

#### 1、引入项目依赖

在 `pom.xml` 中加入必要的依赖：

<dependency> <groupId>org.springframework.boot</groupId> <artifactId>spring-boot-starter-actuator</artifactId> </dependency> <dependency> <groupId>io.micrometer</groupId> <artifactId>micrometer-registry-prometheus</artifactId> </dependency> 

建议理解每个依赖的作用：

1. [spring-boot-starter-actuator](https://docs.spring.io/spring-boot/reference/actuator/enabling.html)：Actuator 提供生产就绪的监控基础设施，暴露各种管理和监控端点。它是应用与外部监控系统交互的窗口，但本身不负责指标数据的采集。  
2. micrometer-core：Micrometer 是真正的指标采集引擎，负责采集 JVM、HTTP、数据库等各种指标数据。它提供统一的 API 让开发者创建自定义指标（类似于一个门面），是整个监控体系的数据生产者。