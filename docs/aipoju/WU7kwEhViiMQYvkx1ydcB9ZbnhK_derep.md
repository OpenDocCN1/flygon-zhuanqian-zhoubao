# 本地化 RAG 实战教程：n8n + Ollama + Qdrant 搭建私有知识助手

# 一、前言

大家好，我是向善，曾从程序员转行，目前专注 AI 智能体与 AI 编程的实际应用。

很荣幸担任“AI 智能体进阶（n8n）”训练营志愿者，这段时间钻研 n8n 收获很大，特向官方项目点赞。

以前在某三甲医院参与过一个本地大模型管理平台的建设，现场落地过 DeepSeek、Qwen 等国产模型，也尝试过尚未发布 1.0 版本的 Dify，为了修复 Bug 真是掉了不少头发。

心里一直有个念头：能否把 n8n 和本地大模型结合，打造一套完全在本地运行的 RAG 方案？

模型本地化、n8n 本地化、向量库也本地化，实现端到端的私有化部署。

想法一有，立刻动手！

本篇将以 n8n、Ollama 和 Qdrant 为核心组件，手把手教你搭建 100% 本地运行的 RAG 系统。

工作流运行效果先睹为快：

![](img/634475734f033e78732c9d7b1ced65b0.png)

# 二、环境搭建

搭建环境前，需要安装以下软件：

- Docker Desktop，版本至少 20.10；
- Ollama，开源框架，用于在本机部署、运行和管理大语言模型；
- Qdrant，开源高性能向量数据库，负责保存向量数据。

## 安装 Docker Desktop

关于操作系统，需要满足以下条件：

- Windows 10：21H2 版本（内部版本 19044）及以上；
- Windows 11：21H2 及以上版本。

前提是已安装 WSL 环境，需以管理员身份执行 wsl --install，并重启系统。

官方下载页：https://www.docker.com/products/docker-desktop/

![](img/2aec63fab17137e6e5e4bb9d0f0256a8.png)

macOS 用户，M 系列芯片选 Apple Silicon，Intel 或 AMD 处理器选 Intel Chip。

Windows 用户，大部分设备为 AMD 架构，请依据实际 CPU 类型选择。

安装完成后，启动 Docker Desktop。

## 容器编排配置

```
.
├── docker-compose.yml
├── data
│   ├── ollama          # Ollama 模型持久化
│   ├── n8n_storage     # n8n 持久化
│   └── qdrant          # Qdrant 向量持久化
└── .env                # 环境变量集中管理（可选）
```

本方案实现 100% 本地化部署，具体包含：

- Ollama 官方镜像（GPU/CPU 自适应）：在本机运行大模型。
- Qdrant 官方镜像（持久化到本地磁盘）：私有数据全部保存在本地。
- 三者统一放在自定义桥接网络 llm-net 中，方便后续扩展。
- 所有数据卷统一放在 ./data 目录下，备份与迁移更方便。

为了便于管理，采用 Docker Compose 配置安装环境。下面的文件定义了一个多容器应用栈，集成了本地大语言模型（LLM）、向量数据库（Qdrant）和自动化平台（n8n）。

三者通过 Docker 网络 llm-net 互通，构成一个可在本地运行的 AI 自动化平台。

docker-compose 具体配置如下：

### n8n 服务

[玩转n8n之③：简化版，一行命令本地部署 n8n（Docker 零配置保姆级教程）](https://y1wlzvhuwaa.feishu.cn/wiki/S3uRwNT6tiuIeBkyciTc7EdxnFf) 参加过训练营的同学应该很熟悉，我也写过关于 n8n 部署的文章。

n8n 作为自动化流程工具，负责对接 Ollama 与 Qdrant。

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

### Ollama 服务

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

- 三个服务共用同一个 Docker 网络 llm-net，可通过容器名互相访问：
  - ollama:11434
  - qdrant:6333
  - n8n:5678

```
networks:
  llm-net:
    driver: bridge
```

完整的 docker-compose 文件已经整理好，可以自行下载。

仓库参考地址：https://github.com/jesusLove/xs-n8n-rag

## 启动服务

### 启动

克隆项目，在项目目录中执行命令启动：

```
docker compose up -d
```

等容器启动起来后，打开 Docker Desktop 就能看到它们了：

![](img/813a78b144ad01785e8f77ea47e3d90e.png)

### 验证

检查 Ollama 是否正常：curl http://localhost:51434/api/tags

![](img/e1f676e404151410031f8854258ee7d1.png)

验证 Qdrant 服务：curl http://localhost:6333/healthz

![](img/f1973d12a5b719f3e8e67a23bf5d1932.png)

打开 Qdrant 控制台：http://localhost:6333/dashboard#/welcome

之后上传的文件，都能在这里面看到存储结果。

![](img/9a9a3ea4e702b54d54d102a13679a53c.png)

### 停止/清理

```
docker compose down
# 如需同时删除数据卷
# docker compose down -v
```

### 常见问题排查

如果没有显卡，直接把 deploy.resources.reservations.devices 这段配置去掉就行。

若端口被占用，请调整配置文件中 ports 左侧的宿主机端口号。例如 Ollama 启动时报 11434 被占用，可将 11434:11434 改成 51434:11434。

在中国大陆拉取镜像慢，可在 /etc/docker/daemon.json 里配置镜像加速器。

# 三、模型准备

跑 RAG 需要两类模型，一个负责聊天，一个负责向量化。

- 聊天模型：llama3.1、Qwen3、DeepSeek 等均可。
- 向量模型：mxbai-embed-large、nomic-embed-text 等，用于将文档转换成向量。

如果你局域网或本地已经有模型，可以直接复用，无需重新拉取。

想找合适的模型，可以上 Ollama 官网看看：https://ollama.com/

![](img/a86d6fc0b69684860126dfaf965b9887.png)

本示例需要装两个模型：

- llama3.1 8b：用于对话，替代云端大模型。（仅做演示，实际可换更高版本。）
- mxbai-embed-large：通俗说，就是把文件变成向量的工具。

## 安装聊天模型

模型选择要结合自身需求和电脑性能。

常见开源模型有 DeepSeek、Qwen、GLM 等。这里以 llama3.1 8b 作为演示，Qwen3 也可以。

> 小提醒：别选太大的模型，配置跟不上会卡死。

通过 Docker 运行的 Ollama，安装 llama3.1:8b 有两种途径。

第一种：在容器内执行命令。

打开 Docker Desktop，找到 ollama 容器，点右边三个点，选 view details。

![](img/ba466d0e391e308ad51ef8b256d414a5.png)

进入容器详情页面，点击 Exec，执行 ollama run llama3.1:8b。

![](img/040b76906fa24027f8c021caea12762c.png)

第二种：用命令行安装。

切换到存放 docker-compose.yml 的项目文件夹，运行一行命令：

```
docker compose exec ollama ollama run llama3.1:8b
```

装好之后，验证一下：

![](img/b5d9020987744634bba2b1e840e729ce.png)

## 安装向量模型

安装步骤和聊天模型一样，执行：ollama pull mxbai-embed-large。

![](img/6bf7e788a851d34881bfbf20c5cc867c.png)

## 检查已装模型

运行 ollama list 查看结果：

![](img/ff725cd213e1aef7048e39eb2bbf5d85.png)

# 四、搭建自动化工作流

> 没必要从零开始

> 很多人习惯打开 n8n 空白画布从头搭，其实这不是好办法。

> 更好的做法是：先找现成模板，在前人基础上改进。

> 前提是你已经了解 n8n 基础操作。

去 n8n 官网模板库里搜索。

![](img/d4c8f8fa4669abbfa61c7b0c9e29a04f.png)

本例使用的模板是：

https://n8n.io/workflows/5148-local-chatbot-with-retrieval-augmented-generation-rag/

这个流程可以直接复用，只需微调部分节点参数。

下面开始实操。

先搭建数据导入流程，它的作用是把上传的文件向量化，写入 Qdrant 数据库。

## 搭建数据导入流程

![](img/96f18cd4afb049145b4919139c29eec0.png)

### 文件上传表单

表单节点很简洁，只需要放一个文件上传组件就行。

![](img/750a8e55adf8b6a400d04277442ea2d9.png)

### 向量库写入节点

用 Qdrant 之前得先配凭证。因为 Qdrant 和 n8n 都在同一个 Docker 环境里，直接走内部容器名和端口号即可。

配置 Qdrant 数据库 n8n 凭证

![](img/ddf82142ee81c0f9e05e89e12954e8f8.png)

引入节点

![](img/492ec18cc557e5861586fa47629bc4ea.png)

参数配置：

![](img/92ed0e21e20fb467397b12cd949aac9c.png)

可选操作模式涵盖：批量获取、写入文档、检索文档（作为链/工具的向量存储）、检索文档（作为 AI 代理工具）。

选什么模式，决定了节点能做什么操作，以及有哪些输入输出。

我们要插入文档，因此选 Insert Document 模式。

![](img/f2c8e4cca6ef79163ae1a2d32f627633.png)

- Qdrant 集合：填要用的集合名字。
- 使用 ByID：随便起个名，数据库里没有会自动创建。

### Ollama 向量化节点

用 Ollama 之前也要配凭证。Ollama 和 n8n 在同一个 Docker 环境里，通过内部容器名和端口号访问。

- Base URL：`http://ollama:11434`，这个端口是容器内部端口，不是映射到宿主机的端口。
- API KEY：留空即可。

![](img/7a260041e67f5fda8cd665276c2bc0c6.png)

### 默认数据加载器

默认数据加载节点，用来加载二进制文件或 JSON 数据，供向量存储使用。

![](img/18d70d5789d89e510bdfa685b5d60d02.png)

Text Splitting 选自定义，然后选文本分割节点。

### 递归字符文本分割器

递归字符文本分割节点会递归拆分文档数据，尽量保持段落、句子和单词的完整。

要配两个参数：

- Chunk Size：块大小，每个块多少字符。
- Chunk Overlap：块重叠量，块之间重叠多少，一般填 1/4 就行。

![](img/6fad8a1c8a30c7bb90c2b6860f13e1ad.png)

到这里，数据导入流程就搭好了。

接下来搭建问答检索流程，也很简单。

## 搭建问答检索流程

流程预览：逻辑也很简单。

![](img/842e0849f7703a2b4b947fdc7c4bf55c.png)

### 对话触发器

一个对话触发器，不用设参数。

![](img/f1cfbc8b55751c6f22f1e273f35bfe52.png)

![](img/47cddb7cba2c32f52a8fd3a8717494dd.png)

### AI 代理节点

Agent 节点，系统提示词如下：

![](img/25cf51d2d260b7a59a0695d751fe79e0.png)

### Ollama 对话模型

对话模型选前面装的 llama3.1:8b。

![](img/0a18db63ca9dd2f7eb85ff4d1f60464d.png)

### 简单会话记忆

加上记忆功能，参数默认就行。

![](img/c12fd29eb23b6f1f6ce436b28d948d47.png)

### 向量库检索节点

这个节点负责从 Qdrant 里检索和用户问题相关的向量片段，当作上下文喂给大模型，完成 RAG 闭环。

![](img/10d69ccda3dcb262582f70abe933364c.png)

1. 检索模式：启用文档检索（作为 AI 代理的工具）

1. 集合配置：与存储工作流保持一致，均命名为 rag_chatbox。

### 向量嵌入模型：Embeddings Ollama

嵌入模型与数据存储流程共用同一套，参数设置完全一致。

![](img/c9a9f7029d450b3ca730a6d66b26d1f5.png)

## 功能验证流程

### 文件上传

完成文件上传后，可在 Qdrant 控制面板查看，地址：http://localhost:6333/dashboard#/collections

新上传的文件会自动生成对应的 Collections 名称。

![](img/4a334657a9bd54d97b86a65c4a145a8b.png)

### 检索测试

![](img/4d73aeb5d9d261ee0cb6dfbc6c861304.png)

提交检索问题时，大模型会通过 Qdrant 检索数据并据此作答。

![](img/69dda224d57e52c8c0634ec0d5a33aaf.png)

本地设备性能一般，Ollama 中运行的大模型响应较慢。

CPU 使用率直线飙升，真心担心扛不住！！！

![](img/95849fabc32705d18eccd58c1dbc895d.png)

除本地部署外，还可接入第三方 API 服务，如硅基流动。

# 五、补充：接入硅基流动（可选）

电脑配置偏低，CPU 占用率高达 450%，本地模型运行迟缓。

于是决定接入硅基流动的大模型与嵌入模型。

## 注册账号并获取 API 密钥

官网：https://www.siliconflow.cn/

![](img/eecd0e5ec3fea635573a51b9292656d3.png)

创建 API 密钥

![](img/261c56f116aa82d8acc18cbd8d836aa0.png)

> 账户需提前充值，余额不足无法调用 API。

## 配置 n8n 凭证

在 n8n 中添加凭证时，未找到专门针对硅基流动的配置项。

![](img/72dccfdeb7b71a7ccf011ccec28f5d0c.png)

破解方法很简单：

硅基流动的 API 支持 OpenAI 调用协议，直接使用 OpenAI 的配置即可。

![](img/4514ed2b18b47141daa2348763abcb83.png)

只需将 Base URL 改为 https://api.siliconflow.cn/v1

API Key 填入刚才生成的密钥。

## 替换工作流模型

### 嵌入模型更换

![](img/359fa406519cf310a5d21c1aa38b7002.png)

硅基流动平台模型种类丰富，可前往官网查看模型介绍及定价。

![](img/12de0c1d71a0a923dd3ad651553c6806.png)

此处选择了一款免费模型。

![](img/a57090a71d2d98f812557915bbd36afd.png)

### 大模型更换

对话模型的配置方式同上。

![](img/d3573a8ff72f5ff6da70635bebcb9d65.png)

可在模型广场中挑选合适的模型：

![](img/4a155a2b427e0a38991a4af84b4bf8a5.png)

## 测试效果

替换完成后

![](img/69845118436308d573a32914c9bc442c.png)

速度对比显著，检索耗时大幅降低。

数据检索时间从 6 分 35 秒缩短至 21 秒。

![](img/72211c8f937b4b57efc06c1f634e0887.png)

> 总结：

> 除非本地硬件性能强劲，否则不推荐使用本地大模型；若 API 平台够用且运行顺畅，优先选择云端服务。

> 但对于医院等企业内网环境，自行部署大模型仍更为合适。

# 六、结语

至此，本地 AI 三件套——Ollama 运行模型、Qdrant 存储向量、n8n 编排自动化——已全部搭建完毕，适用于构建私有、离线、可扩展的 AI 应用系统。

案例仍有优化空间，但作为学习实践已足够。

本次为 AI 智能体进阶（n8n）第 6 天的学习笔记，收获很多，特别感谢破局、教练、领队老师们。

特别点赞该手册，内容详尽、案例丰富，训练营为期 21 天，时间有限，知识远未学完。