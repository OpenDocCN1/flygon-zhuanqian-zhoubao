# 100% 本地化 RAG 聊天机器人：n8n + Ollama + Qdrant 搭建指南

大家好，我是XXX。之前是一名程序员，现在专注 AI 智能体和 AI 编程的落地实践。

最近有幸担任“AI 智能体进阶（n8n）”训练营的志愿者，通过系统学习 n8n 的自动化编排，收获颇丰，也要给官方点个赞。

过往曾参与某三甲医院的本地大模型管理平台项目，环境内部署了 DeepSeek、Qwen 等国产模型。那时候还在使用 Dify，正好赶上它尚未发布 1.0 版本，修起 Bug 来真是掉了不少头发。

基于这些经历，我一直在琢磨：能否让 n8n 联手本地大模型，跑通一套 100% 本地的 RAG 架构？模型在本地、n8n 在本地、向量库也在本地，完成端到端的私有化流程。

下面就把这套“全本地 RAG 聊天机器人”的搭建过程完整拆解给大家。

更详细的图文教程，请参考我的飞书文档：[n8n 做自动化 × Ollama 跑模型 × Qdrant 存向量，搭建 100% 本地检索增强生成（RAG）聊天机器人（实操教程）](https://y1wlzvhuwaa.feishu.cn/wiki/WU7kwEhViiMQYvkx1ydcB9ZbnhK?from=from_copylink)

之前发布的 n8n 相关文章：

*   [n8n × Google API 手把手从 0 到 1 搞定 OAuth 凭据，一次配置，百款通用](https://wx.zsxq.com/group/15552545485212/topic/1521215222185122)
*   [n8n 镜像拉取失败怎么办？试试离线导入吧！](https://wx.zsxq.com/group/15552545485212/topic/2854545242414241)
*   [简化版，一行命令本地部署 n8n（Docker 零配置保姆级教程）](https://wx.zsxq.com/group/15552545485212/topic/8854545515254582)
*   [还在本地部署 n8n 吗？推荐试试 Zeabur 免费部署实操教程。](https://wx.zsxq.com/group/15552545485212/topic/2854521458512281)

---

## 一、方案背景

本方案以 n8n 负责自动化编排，Ollama 在本机运行大语言模型，Qdrant 负责向量数据的存储与检索。三个组件全部安装在本地，数据不离开本机环境，特别适合对数据隐私和合规性有严格要求的场景。

更直观的图文步骤，可以查看上方飞书文档链接。

## 二、搭建本地运行环境

### 准备好所需工具

开始之前，请确保安装了以下软件：

- Docker Desktop（版本需 ≥ 20.10）
- Ollama：开源框架，用于在本地部署、运行和管理大模型
- Qdrant：开源高性能向量存储引擎，用于保存和检索向量

### 系统要求

Windows 用户注意：Windows 10 需要 21H2（内部版本 19044）及以上；Windows 11 需要 21H2 及以上。必须提前安装 WSL 环境，以管理员身份运行 `wsl --install` 并重启系统。

Docker Desktop 官方下载地址：https://www.docker.com/products/docker-desktop/

Mac 用户：M 系列芯片选择 Apple Silicon 版本，Intel 或 AMD CPU 选择 Intel Chip 版本。Windows 用户则依据实际 CPU 是 AMD 还是 ARM 架构来选择对应镜像。

安装完成后，启动 Docker Desktop。

### 编排文件与目录结构

为了方便备份和迁移，我把所有持久化数据统一放在 `./data` 目录下；三个容器共用一个自定义桥接网络 `llm-net`，也便于后续扩展。

目录结构如下：

```
.
├── docker-compose.yml
├── data
│   ├── ollama          # Ollama 模型持久化
│   ├── n8n_storage     # n8n 持久化
│   └── qdrant          # Qdrant 向量持久化
└── .env                # 环境变量集中管理（可选）
```

这是一个多容器应用栈，整合了本地大语言模型（LLM）、向量数据库（Qdrant）和自动化工作流平台（n8n），三者通过 `llm-net` 网络互通。

### 服务配置

#### n8n 容器

n8n 作为自动化工作流工具，负责连接 Ollama 与 Qdrant。

```yaml
n8n:
  image: docker.n8n.io/n8nio/n8n
  container_name: n8n
  restart: always
  environment:
    - GENERIC_TIMEZONE=${GENERIC_TIMEZONE}
  ports:
    - 5678:5678
  volumes:
    - ./data/n8n_storage:/home/node/.n8n
  networks:
    - llm-net
  depends_on:
    - qdrant
```

#### Qdrant 容器

Qdrant 提供 REST API 与 gRPC 接口，用于向量写入和检索。

```yaml
qdrant:
  image: qdrant/qdrant:latest
  container_name: qdrant
  restart: unless-stopped
  ports:
    - "6333:6333" # REST API
    - "6334:6334" # gRPC
  volumes:
    - ./data/qdrant:/qdrant/storage
  environment:
    QDRANT__SERVICE__HTTP_PORT: 6333
    QDRANT__SERVICE__GRPC_PORT: 6334
  networks:
    - llm-net
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:6333/healthz"]
    interval: 30s
    timeout: 5s
    retries: 3
```

#### Ollama 容器

Ollama 负责本地大模型的运行。配置中已注释 GPU 支持，如有 NVIDIA 显卡可取消注释 `deploy` 部分以启用加速。

```yaml
ollama:
  image: ollama/ollama:latest
  container_name: ollama
  restart: unless-stopped
  ports:
    - "51434:11434"
  # environment:
  #   HTTP_PROXY: ${HTTP_PROXY:-}
  #   HTTPS_PROXY: ${HTTPS_PROXY:-}
  volumes:
    - ./data/ollama:/root/.ollama
  # 【可选】GPU 支持：若有 NVIDIA 显卡，可取消注释 deploy 部分开启加速
  networks:
    - llm-net
  healthcheck:
    test: ["CMD", "ollama", "list"]
    interval: 30s
    timeout: 5s
    retries: 3
```

三个容器通过容器名即可互相访问：`ollama:11434`、`qdrant:6333`、`n8n:5678`。

网络部分：

```yaml
networks:
  llm-net:
    driver: bridge
```

完整配置文件已上传至 GitHub：https://github.com/jesusLove/xs-n8n-rag

### 启动与验证

在项目目录下执行：

```bash
docker compose up -d
```

启动后，打开 Docker Desktop 即可看到三个容器正在运行。

分别验证各服务是否正常：

- Ollama：`curl http://localhost:51434/api/tags`
- Qdrant：`curl http://localhost:6333/healthz`
- Qdrant 控制台：http://localhost:6333/dashboard#/welcome（之后上传的文件和向量集合都能在这里查看）

停止服务：

```bash
docker compose down
```

如需同时删除数据卷：

```bash
# docker compose down -v
```

### 常见问题排查

- 没有 GPU 的机器，把 `deploy.resources.reservations.devices` 整块删除即可。
- 端口冲突，修改 `ports` 左侧的宿主机端口。例如 Ollama 提示 11434 被占用，可将配置改成 `51434:11434`。
- 身在中国大陆拉取镜像较慢，可在 `/etc/docker/daemon.json` 中配置镜像加速器。

## 三、准备本地模型

跑通 RAG 需要两类模型：

1. **对话模型**：如 llama3.1、Qwen3、DeepSeek，用于与用户交谈。
2. **嵌入模型**：如 mxbai-embed-large、nomic-embed-text，用于把文档转换成向量。

如果内网或本地已经有大模型，可以直接复用，无需重复安装。模型可以在 Ollama 官网查找：https://ollama.com/

本项目以 `llama3.1 8b` 作为对话模型（仅作演示，根据设备性能可切换更高版本），`mxbai-embed-large` 作为嵌入模型。

> 提示：模型别选太大，否则本地显存或内存带不动，电脑容易卡死。

### 安装对话模型

通过 Docker 部署的 Ollama，安装 `llama3.1:8b` 有两种方法：

**方法一：Docker Desktop 操作**

打开 Docker Desktop，找到 Ollama 容器，点击右侧三个点，选择 "View details"，进入详情页后点击 "Exec"，执行命令：

```
ollama run llama3.1:8b
```

**方法二：命令行安装**

切换到 `docker-compose.yml` 所在目录，执行：

```bash
docker compose exec ollama ollama run llama3.1:8b
```

### 安装嵌入模型

安装方式相同，执行：

```
ollama pull mxbai-embed-large
```

### 验证安装

执行 `ollama list` 查看已安装的模型列表。

## 四、搭建自动化工作流

### 先找模板，别从零开始

大多数新手容易犯的错误是每次都从空白 n8n 画布搭起。更聪明的做法是：先搜索现成模板，在前人基础上改进。前提是你已经对 n8n 有基本入门。

可在 n8n 官网模板库中搜索。本案例直接复用下面这个模板：

https://n8n.io/workflows/5148-local-chatbot-with-retrieval-augmented-generation-rag/

工作流大体可复用，只需调整少数节点参数即可。

### 1. 数据存储流程（Data Ingestion）

这个流程的任务是把上传的文件向量化，写入 Qdrant 数据库。

- **表单节点**：上传文件，只需配置一个文件上传表单元素。
- **Qdrant 向量存储**：因为 Qdrant 和 n8n 跑在同一套 Docker 环境里，配置凭证时直接用内部容器名和端口访问即可。
  - 操作模式选择：Insert Document（插入文档）。
  - Qdrant 集合：自行输入集合名称，勾选 ByID，数据库中若不存在会自动创建。
  - 嵌入模型：Embeddings Ollama。Base URL 填写 `http://ollama:11434`（**注意：这是容器内部端口，不是宿主机映射端口**），API KEY 留空即可。
- **Default Data Loader**：用于加载二进制文件或 JSON 数据。
- **Recursive Character Text Splitter**：递归字符文本分割，尽量保持段落、句子和单词的完整性。
  - Chunk Size：每个块的字符数。
  - Chunk Overlap：块之间的重叠量，一般设为 1/4。

配置完毕，数据存储工作流就搭好了。

### 2. 数据检索流程（RAG Chatbot）

这个流程实现问答逻辑：

- **触发器节点**：对话触发器，无需特殊参数。
- **AI Agent**：配置系统提示词。
- **Ollama Chat 模型**：对话模型选择之前安装的 `llama3.1:8b`。
- **Simple Memory**：添加记忆功能，参数保持默认即可。
- **Qdrant 向量存储**：
  - 模式：检索文档（作为 AI 代理的工具）。
  - 集合：与存储流程一致，均为 `rag_chatbox`。
  - 嵌入模型：Embeddings Ollama，参数与存储流程保持一致。

### 3. 测试工作流

先在数据存储流程中上传文件，随后打开 Qdrant 控制台 http://localhost:6333/dashboard#/collections，就能看到自动创建的集合名称。

接着在检索流程中提问，大模型会先通过 Qdrant 检索相关数据，再基于检索结果回答问题。

这里要诚实说一下：受限于本地电脑性能，Ollama 中的大模型运行速度较慢，CPU 压力也很大，真担心处理器扛不住。

如果本地算力实在不足，除了硬跑本地模型，也可以切换成第三方 API 服务商，例如硅基流动。

## 五、补充：接入硅基流动（可选）

当本地配置太低、CPU 使用率爆表（甚至达到 450%！），又不想忍受缓慢的本地模型时，可以接入硅基流动的大模型和嵌入模型。

1. 注册账号并创建 API 密钥。
2. 官网地址：https://www.siliconflow.cn/

接入后，可根据需要在 n8n 工作流中替换模型节点，获得更流畅的响应速度。

---

如果你也想把数据掌握在自己手里，不妨按这套流程搭一套 100% 本地的私有 RAG 聊天机器人。

更多 n8n 相关经验，可以参考我之前的帖子：

- [n8n × Google API 手把手从 0 到 1 搞定 OAuth 凭据，一次配置，百款通用](https://wx.zsxq.com/group/15552545485212/topic/1521215222185122)
- [n8n 镜像拉取失败怎么办？试试离线导入吧！](https://wx.zsxq.com/group/15552545485212/topic/2854545242414241)
- [简化版，一行命令本地部署 n8n（Docker 零配置保姆级教程）](https://wx.zsxq.com/group/15552545485212/topic/8854545515254582)
- [还在本地部署 n8n 吗？推荐试试 Zeabur 免费部署实操教程。](https://wx.zsxq.com/group/15552545485212/topic/2854521458512281)

# n8n 接入硅基流动，私有 AI 工作流搭建指南

首先别忘了给账号充值，余额不足会导致无法调用 API。

在 n8n 中配置凭证时，你可能会发现从头到尾都找不到硅基流动的 API 设置选项。

没关系，其实很容易解决：硅基流动的 API 支持 OpenAI 协议调用，直接套用 OpenAI 的凭证模板就行。

具体步骤：将 Base URL 改为 https://api.siliconflow.cn/v1，API Key 填入刚才生成的密钥。

接下来调整工作流，把模型替换掉。

关于嵌入模型，硅基流动可选的模型非常多，可以去官网查看模型介绍和定价，这里挑一个免费的就好。

至于大模型，对话模型的配置方式和上面一样，到模型广场里选一个合适的即可。

切换完成后做个测试，速度提升非常明显，数据检索耗时从 6 分 35 秒直接缩短到 21 秒。

总结一下：个人观点，除非本地设备性能非常强劲，否则不太建议自行部署大模型，API 平台已经足够好用且流畅。但对于医院这类内网环境的企业，私有部署大模型仍然更为合适。

六、结语

到这里，由 Ollama 运行模型、Qdrant 存储向量、n8n 负责自动化组成的本地 AI 三件套，已经搭建出私有、离线、可扩展的 AI 应用系统。

案例仍有优化空间，作为学习过程中的实践已经足够。

AI 智能体进阶（n8n）第 6 天学习结束，收获颇丰，感谢赚钱、教练、领队老师们的指导。特别点赞这本手册，内容非常详细，案例丰富，训练营仅 21 天，时间有限，根本学不完。