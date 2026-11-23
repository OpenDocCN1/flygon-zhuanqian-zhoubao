# n8n 做自动化 × Ollama 跑模型 × Qdrant 存向量 ，搭建 100% 本地检索增强生成（RAG）聊天机器人（实操教程）

> 来源：[https://y1wlzvhuwaa.feishu.cn/docx/W2NydnCpBoYkoUxW2VEcMc4KnWb](https://y1wlzvhuwaa.feishu.cn/docx/W2NydnCpBoYkoUxW2VEcMc4KnWb)

# 一、前言

**大家好，我是向善，一名从程序员转型的 AI 实践**者，专注于 AI 智能体和 AI 编程。

最近，有幸成为 AI 智能体进阶（n8n）训练营志愿者，收获颇丰，学到了大量的 n8n 知识，为破局官方点赞。

之前公司有个项目给某三甲医院搭建本地的大模型管理平台。本地部署了 Deepseek、Qwen 国内大模型。

还部署了 Dify ，当时版本还没到 1.0 期间解决 bug 掉了不知道多少头发。

有个想法，能不能通过 n8n 搭配本地大模型实现 100% 的本地化 RAG 部署。

大模型本地的、n8n 本地的、数据库本地的，来个私有化全流程！

说干就干！！！

本案例使用 n8n、Ollama 和 Qdrant 构建 100% 本地 RAG。

工作流效果预览：

![](img/634475734f033e78732c9d7b1ced65b0.png)

# 二、环境搭建

需要用到的软件：

+   Docker Desktop : Docker 版本≥ 20.10。

+   Ollama：一个开源框架，用于本地部署、运行和管理大模型语言工具。（部署本地大模型）

+   Qdrant：一款开源、高性能向量数据库/向量搜索引擎。（存数据）

## 安装 Docker Desktop

> 系统版本：

+   Windows 10 最低要求 21H2 (内部版本 19044)

+   Windows 11 21H2 及以上版本

> 必须有 WSL 环境，管理员执行 wsl --install 并重启系统

官网地址：https://www.docker.com/products/docker-desktop/

![](img/2aec63fab17137e6e5e4bb9d0f0256a8.png)

苹果系统版本：M系列CPU选择 Apple Silicon ，Intel 或 AMD CPU选择 Intel Chip 。

Windows版：AMD 架构、ARM 架构。市面上大多数都是 AMD 架构的。

安装后启动 Docker Desktop。

## docker-compose 配置文件

```
.
├── docker-compose.yml
├── data
│   ├── ollama          # Ollama 模型持久化
│   ├── n8n_storage     # n8n 持久化
│   └── qdrant          # Qdrant 向量持久化
└── .env                # 环境变量集中管理（可选）
```

100% 本地化部署，实现功能如下：

+   Ollama 官方镜像（GPU/CPU 自适应）：本地部署大模型。

+   Qdrant 向量数据库（官方镜像，持久化到本地磁盘）：私有数据全在本地

+   统一放在自定义桥接网络 llm-net 中，方便后续扩展

+   所有数据卷统一放在 ./data 目录下，便于备份与迁移

为了方便管理使用 Docker 配置安装环境。

我们使用 docker compos**e 定义了一个多容器应用栈，用于部署一个本地大**语言模型（LLM）+ 向量数据库(Qdrant) + 自动化工作流平台（n8n） 的集成系统。

三者通过 Docker 网络 llm-net 互通，构成一个可本地运行的 AI 自动化平台。

docker-compose 具体配置如下：

### n8n 服务

[玩转n8n之③：简化版，一行命令本地部署 n8n（Docker 零配置保姆级教程）](https://y1wlzvhuwaa.feishu.cn/wiki/S3uRwNT6tiuIeBkyciTc7EdxnFf)加训练营的小伙伴应该很熟悉，我也写过一篇文章介绍 n8n 部署： 。

n8n 服务作为自动化工作流工具，可以连接 ollama 和 Qdrant。

```
  n8n:
    image: docker.n8n.io/n8nio/n8n  
    container_name: n8n       # 镜像名称
    restart: always
    environment:              # 环境变量
      - GENERIC_TIMEZONE=${GENERIC_TIMEZONE}
    ports:
      - 5678:5678             #端口映射
    volumes:
      - ./data/n8n_storage:/home/node/.n8n     #挂载位置
    networks:
      - llm-net               ##统一网络方便管理
    depends_on:
      - qdrant
```

### Qdrant 服务

```
  qdrant:
    image: qdrant/qdrant:latest
    container_name: qdrant
    restart: unless-stopped
    ports:
      - &quot;6333:6333&quot; # REST API
      - &quot;6334:6334&quot; # gRPC
    volumes:
      - ./data/qdrant:/qdrant/storage   ## 加载位置
    environment:
      QDRANT__SERVICE__HTTP_PORT: 6333
      QDRANT__SERVICE__GRPC_PORT: 6334
    networks:
      - llm-net
    healthcheck:
      test: [&quot;CMD&quot;, &quot;curl&quot;, &quot;-f&quot;, &quot;http://localhost:6333/healthz&quot;]
      interval: 30s
      timeout: 5s
      retries: 3
```

### ollama 服务

```
  ollama:
    image: ollama/ollama:latest
    container_name: ollama
    restart: unless-stopped
    ports:
      - &quot;51434:11434&quot;
    # environment:
      # 如需代理下载模型，可放开下一行
      # HTTP_PROXY: ${HTTP_PROXY:-}
      # HTTPS_PROXY: ${HTTPS_PROXY:-}
    volumes:
      - ./data/ollama:/root/.ollama   # 持久化保存位置
    # 【可选】GPU 支持：注释掉了 GPU 配置，若你有 NVIDIA GPU，可取消注释以启用加速。
    # deploy:
    #   resources:
    #     reservations:
    #       devices:                  
    #         - driver: nvidia
    #           count: all
    #           capabilities: [gpu]
    networks:
      - llm-net
    healthcheck:
      test: [&quot;CMD&quot;, &quot;ollama&quot;, &quot;list&quot;]
      interval: 30s
      timeout: 5s
      retries: 3
```

### 网络配置

+   三者共用同一个 Docker 网络 llm-net，可通过容器名互相访问：

+   ollama:11434

+   qdrant:6333

+   n8n:5678

```
networks:
  llm-net:
    driver: bridge
```

完整的配置文件向善已经编写好自行下载。

仓库参考地址：https://github.com/jesusLove/xs-n8n-rag

## 启动服务

### **启动**

克隆项目，在项目目录中执行命令启动：

```
docker compose up -d
```

启动完成后，在 Docker Desktop 中可以看到容器：

![](img/813a78b144ad01785e8f77ea47e3d90e.png)

### **验证**

+   Ollama 服务：curl http://localhost:51434/api/tags 验证 ollama 是否安装成功

![](img/e1f676e404151410031f8854258ee7d1.png)

+   Qdrant 服务：curl http://localhost:6333/healthz

![](img/f1973d12a5b719f3e8e67a23bf5d1932.png)

+   Qdrant 控制台：http://localhost:6333/dashboard#/welcome

+   后面存储的文件，可以通过它看到结果。

![](img/9a9a3ea4e702b54d54d102a13679a53c.png)

### **停止/清理**

```
docker compose down
# 如需同时删除数据卷
# docker compose down -v
```

### **常见问题排查**

+   无 GPU 的机器把 deploy.resources.reservations.devices 整块删掉即可。

+   端口冲突请自行修改 ports左侧宿主机端口。向善：启动 ollama 时提示 11434 被占用，将配置文件中的 11434:11434 改成 51434:11434。

+   若在中国大陆拉取镜像慢，可在 /etc/docker/daemon.json 里配置镜像加速器。

# 三、本地模型

本地模型需要两个:

+   对话模型：例如：llama3.1 、Qwen3、DeepSeek。

+   嵌入模型：一种将文档转为向量的模型，例如：mxbai-embed-large、nomic-embed-text

如果你的内网或本地有大模型，可以直接复用无需重复安装。

查找模型可以前往 Ollama 官网：https://ollama.com/

![](img/a86d6fc0b69684860126dfaf965b9887.png)

本项目需要两种模型

+   大语言 llama3.1 8b：代替外接大模型，用于对话交流。（PS：仅做演示，根据需要切换更高版本的即可）

+   嵌入模型 mxbai-embed-large：简单的理解：把传入的文件转换成向量的工具。

## 安装大模型

大模型选型，根据需求、本地设备性能选择合适的模型。

开源模型：DeepSeek、Qwen 、GLM 等。 本项目作为演示，使用 llama3.1 8b 也可以 qwen3 。

> PS：不能再高了，电脑实在带不动要卡死啦！！！

通过 Docker 部署的 ollama，安装 llama3.1 8b 模型，提供两种方法。

1.  方法一：Docker容器执行命令

打开 Docker Desktop 找到容器，找到 ollama  点击后面的三个点，然后点击 view details。

![](img/ba466d0e391e308ad51ef8b256d414a5.png)

进入 ollama 容器详情页，点击 Exec 执行 ollama run llama3.1:8b。

![](img/040b76906fa24027f8c021caea12762c.png)

1.  **方法二：命令执行安装**

需要切换到项目目录中，就是 docker-compose.yml 所在的目录，执行一行命令

```
docker compose exec ollama ollama run llama3.1:8b
```

安装成功后，验证下：

![](img/b5d9020987744634bba2b1e840e729ce.png)

## 安装嵌入模型

安装方法同大模型一样，嵌入模型使用指令：ollama pull mxbai-embed-large。

![](img/6bf7e788a851d34881bfbf20c5cc867c.png)

## 验证安装结果

查看安装结果：ollama list

![](img/ff725cd213e1aef7048e39eb2bbf5d85.png)

# 四、搭建工作流

> 不要重复造轮子

>

> 大多数人做错的事：每次都从空白 n8n 画布开始。

>

> 你应该做的事：总是先搜索现有模板。在前人的基础上增进。

>

> 前提是你已经入门的 n8n。

在 n8n 官网模板库中，搜索模板。

![](img/d4c8f8fa4669abbfa61c7b0c9e29a04f.png)

本案例就是用下面的模板案例：

https://n8n.io/workflows/5148-local-chatbot-with-retrieval-augmented-generation-rag/

工作流程完全可以复用，只需改个别节点参数即可。

下面我们开始搭建工作流。

首先，从数据存储工作流开始，本工作流的任务是将上传的文件向量化存到Qdrant数据库中。

## 数据存储 Data Ingestion

![](img/96f18cd4afb049145b4919139c29eec0.png)

### 表单：上传文件

表单节点，比较简单，只需一个文件上传的表单元素即可。

![](img/750a8e55adf8b6a400d04277442ea2d9.png)

### 向量数据库： Qdrant Vector Store

使用 Qdrant 之前需要配置凭证，因为 Qdrant 和 n8n 配置在同一 Docker 容器中，我们只需通过内部容器名称和端口号即可访问。

配置 Qdrant 数据库 n8n 凭证

![](img/ddf82142ee81c0f9e05e89e12954e8f8.png)

引入节点

![](img/492ec18cc557e5861586fa47629bc4ea.png)

参数配置：

![](img/92ed0e21e20fb467397b12cd949aac9c.png)

操作模式分别是：

获取多个、插入文档、检索文档（作为链/工具的向量存储）和检索文档（作为 AI 代理的工具）

选择的模式决定了您可以使用该节点执行的操作以及可用的输入和输出。

因为我们要插入文档，所以选择 Insert Document 模式。

![](img/f2c8e4cca6ef79163ae1a2d32f627633.png)

+   Qdrant 集合：输入要使用的 Qdrant 集合的名称。

+   使用 ByID：起个名字，数据库没有会自动创建。

### 嵌入模型：Embeddings Ollama

使用 Ollama 之前需要配置凭证，因为ollama 和 n8n 配置在同一 Docker 容器中，我们只需通过内部容器名称和端口号即可访问。

+   Base URL: `http://ollama:11434` 端口号是容器内部的，不是映射到宿主设备的端口号。

+   API KEY：为空即可。

![](img/7a260041e67f5fda8cd665276c2bc0c6.png)

### 数据加载器：Default Data Loader

默认数据加载节点：用于加载二进制数据文件或JSON数据，用于向量存储。

![](img/18d70d5789d89e510bdfa685b5d60d02.png)

Text Spliting 选择自定义，会让你选择文件分割节点。

### 文本分割节点：Recursive Character Text Splitter

递归字符文本分割节点递归地分割文档数据，尽可能长时间地保持所有段落、句子和单词在一起。

需要配置两个参数：

+   Chunk Size: 块大小，每个块中的字符数。

+   Chunk Overlap: 块重叠：块之间的重叠量，一般设置为 1/4 即可。

![](img/6fad8a1c8a30c7bb90c2b6860f13e1ad.png)

到这里，我们数据存储工作流已经搭建完成。

下面继续搭建数据检索工作流，也非常简单。

## 数据检索 RAG Chatbot

工作流预览：实现逻辑也比较简单。

![](img/842e0849f7703a2b4b947fdc7c4bf55c.png)

### 触发器节点

一个对话触发器，没啥好说的，没有参数。

![](img/f1cfbc8b55751c6f22f1e273f35bfe52.png)

![](img/47cddb7cba2c32f52a8fd3a8717494dd.png)

### AI Agent

Agent 节点，系统提示词如下：

![](img/25cf51d2d260b7a59a0695d751fe79e0.png)

### Ollama Chat Modal

对话模型选择前面安装的 llama3.1:8b。

![](img/0a18db63ca9dd2f7eb85ff4d1f60464d.png)

### Simple Memeory

添加记忆功能，参数默认即可。

![](img/c12fd29eb23b6f1f6ce436b28d948d47.png)

### 向量数据库：Qdrant Vector Store

![](img/10d69ccda3dcb262582f70abe933364c.png)

1.  模式：选择检索文档（作为 AI 代理的工具）

1.  集合：和存储工作流一致，都是 rag_chatbox。

### 嵌入模型：Embeddings Ollama

嵌入模型，和数据存储工作流共用一个，参数一致。

![](img/c9a9f7029d450b3ca730a6d66b26d1f5.png)

## 测试工作流

### 文件上传

数据存储工作流上传文件后，可以通过 Qdrant 的面板中查看。查看地址：http://localhost:6333/dashboard#/collections

下面是刚刚上传的文件，已经自动创建了 Collections 名称。

![](img/4a334657a9bd54d97b86a65c4a145a8b.png)

### 检索测试

![](img/4d73aeb5d9d261ee0cb6dfbc6c861304.png)

想检索工作流提问，大模型会通过 Qdrant 检索数据然后回答问题。

![](img/69dda224d57e52c8c0634ec0d5a33aaf.png)

由于本地电脑性能不行，部署在 ollama 中的大模型运行速度太慢。

真怕电脑CPU扛不住！！！

![](img/95849fabc32705d18eccd58c1dbc895d.png)

除了本地部署还可以使用第三方 API 服务商，例如硅基流动。

# 五、补充：接入硅基流动 （可选）

电脑配置实在太低了，看着爆表的 CPU 使用率 （450%！！！），和超慢的本地大模型运行速度。

决定接入硅基流动大模型和嵌入模型

## 注册账号 & 创建 API 密钥

官网地址：https://www.siliconflow.cn/

![](img/eecd0e5ec3fea635573a51b9292656d3.png)

创建 API 密钥

![](img/261c56f116aa82d8acc18cbd8d836aa0.png)

> 账号记得充值，没有钱是无法调用 API 的。

## 配置 n8n 凭证

添加凭证时，从头翻到尾也没法硅基流动的 API 配置。

![](img/72dccfdeb7b71a7ccf011ccec28f5d0c.png)

如何解决呢？

很简单，硅基流动 API 支持 OpenAI 方式调用，我们只需使用 OpenAI 的配置即可。

![](img/4514ed2b18b47141daa2348763abcb83.png)

只需把 Base URL 改成 https://api.siliconflow.cn/v1

API Key : 设置上面创建的密钥。

## 修改工作流（替换模型）

### 嵌入模型替换

![](img/359fa406519cf310a5d21c1aa38b7002.png)

硅基流动提供的模型还是比较多的，前往官网查看模型介绍，收费价格。

![](img/12de0c1d71a0a923dd3ad651553c6806.png)

这里选择个免费

![](img/a57090a71d2d98f812557915bbd36afd.png)

### 大模型替换

对话模型，配置同上面。

![](img/d3573a8ff72f5ff6da70635bebcb9d65.png)

在模型广场找合适的模型：

![](img/4a155a2b427e0a38991a4af84b4bf8a5.png)

## 测试

切换完成后

![](img/69845118436308d573a32914c9bc442c.png)

时间消耗对比，速度提升很明显。

数据检索时间：从 6m35s 降到 21s 。

![](img/72211c8f937b4b57efc06c1f634e0887.png)

> 总结下：

> 个人不建议使用本地大模型，除非你的设备性能很好，API 服务平台的足够用了还不卡。

>

> 对于企业来说，像医院这种内网环境，自己部署大模型还是比较推荐的。

# 六、最后

到这里，本地 AI 三件套：Ollama 跑模型 + Qdrant 存向量 + n8n 做自动化，适合构建私有、离线、可扩展的 AI 应用系统已经搭建完成。

虽然案例还有很多需要优化的地方，作学习过程中的实践案例足够了。

AI 智能体进阶（n8n）第 6 天，学到了很多知识，感谢各位破局、教练、领队老师们。

特别点赞手册，非常详细，大量的案例，训练营只有21天，时间不够用根本学不完。