# 云端Dify部署实战手册

## 用Ollama与Dify，在Docker里搭一套私有大模型平台





配套飞书资料：  
https://e38ecivpgx.feishu.cn/docx/GkKgdwh70oJaMDxA1QAc0ZRPnUd?from=from_copylink

适用系统：Linux。  
更推荐 Ubuntu 24.04，Ubuntu 22.04 也可以跑；如果只有 CentOS，就把它当作备选方案。

整体思路并不复杂：先准备 Docker，再把 Ollama 跑起来，并拉取 BGE-M3 与阿里 Qwen2-7B；接着用 WebUI 验证 Ollama 是否能正常对话；等基础链路通了，再部署 Dify，让 Dify 连上 Ollama，完成问答服务。

如果还想继续加码，可以补上 Xinference。服务器没有显卡时，选 CPU 版本；个人电脑则默认走 GPU 版本。随后把 Xinference 里的 Rerank 模型接入 Dify，就能搭出 Dify + BGE-M3 + Qwen2-7B + Rerank 的私有化知识库。

下面是具体操作。

**先装 Docker**

开始之前，确认服务器已经准备好 Docker。没有的话，可以去官网获取对应安装包：  
https://www.docker.com/products/docker-desktop

**获取 Ollama 镜像**

打开终端，可以直接拉取镜像：

```bash
docker pull ollama/ollama
```

也可以走官方脚本安装：

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**启动 Ollama 容器**

用下面的命令把 Ollama 放到后台运行，并把 11434 端口开放出来：

```bash
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

如果准备启用 host 网络，则换成这条命令：

```bash
docker run -d --network=host --add-host=host.docker.internal:host-gateway -v ollama:/root/.ollama -p 11434:11434 -e OLLAMA_HOST=0.0.0.0 --name ollama ollama/ollama
```

**把需要的模型装进容器**

进入 Ollama 容器，然后运行想用的模型。例如 Qwen2-7B：

```bash
docker exec -it ollama ollama run qwen2:7b
```

也可以先进入容器内部：

```bash
docker exec -it ollama /bin/bash
```

进去后再执行：

```bash
ollama run qwen2:7b
```

在容器里，可以用 `df`、`top` 这类命令观察状态。想离开容器时，按 Ctrl-P，再按 Ctrl-Q。

Ollama 支持的模型可以在官网模型库查看：ollama.com/library。看到需要的模型后，直接用对应命令拉取即可。比如：

```bash
ollama run qwen2:7b
```

这条命令会自动下载并启动模型。

示例如下：

```bash
ollama pull bge-m3
```

![](img/24e2d59f49f9e1183494407cd44e4a17.png)

```bash
ollama run bge-m3
Error: "bge-m3" does not support chat
```

![](img/7d1d9eb571590a691fcea3f9af3007dd.png)

```bash
ollama run qwen2:7b
```

**配置 WebUI，先跑通对话**

这里可以先用 WebUI 和 Ollama 做一次直接交互。常见选择是 ollama-webui：  
https://github.com/open-webui/open-webui

如果 Ollama 是本地安装的，可以用这条命令启动 WebUI：

```bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

启动后，浏览器访问 http://localhost:3000 即可。

如果 Ollama 本身就是用 Docker 跑的，那就看下面这条：

```bash
docker run -d --network=host -v open-webui:/app/backend/data -e OLLAMA_BASE_URL=http://host.docker.internal:11434 --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

还有另一种写法，只是多了端口映射，不加也能跑：

```bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
```

这些参数分别是什么意思？

- `docker run`：创建并启动一个新容器。
- `-d`：让容器在后台持续运行。
- `-p 3000:8080`：把本机 3000 端口映射到容器里的 8080 端口，之后访问 http://localhost:3000 就能打开服务。
- `--add-host=host.docker.internal:host-gateway`：把 `host.docker.internal` 指向 Docker 网关，方便容器访问宿主机服务。
- `-v open-webui:/app/backend/data`：挂载数据卷，保证容器重启后数据不丢。
- `--name open-webui`：给容器起名，方便后续管理。
- `--restart always`：容器退出或机器重启后，Docker 会自动拉起它。
- `ghcr.io/open-webui/open-webui:main`：使用 GitHub Container Registry 中的 open-webui 镜像，并指定 main 标签。

复制完成后，打开命令行执行即可。

![](img/9412c40ddcd4281f696e37227e515aaa.png)

等镜像下载完成，就可以访问本地 3000 端口了。也可以在 Docker 面板里直接点开访问。

**打开 WebUI**

现在，在浏览器里访问 http://localhost:3000，就能看到 WebUI。到这里，已经可以通过界面和模型对话了。

接下来安装 Dify。官方推荐用 Docker Compose 部署：  
https://docs.dify.ai/v/zh-hans/getting-started/install-self-hosted/docker-compose

部署完成后，通过 IP 访问 Dify。例如浏览器输入 http://localhost。

然后把 Dify 接到 Ollama 上，参考官方文档：  
https://docs.dify.ai/v/zh-hans/guides/model-configuration/ollama

注意：

![](img/f2b8e31cebf18ea1808a64a5b5bff2be.png)

到这一步，Dify 已经具备基础模型调用和检索能力。

如果希望检索更精准，还需要再接入 Rerank 模型。

Rerank 对显卡性能有要求。

![](img/fefadc349cba987cc12e3cfc6019f958.png)

资源不足时，流程可能无法顺利推进。

![](img/b16b584efe718e3427198246871f30b7.png)

系统内存不够会直接报错。

## 附1：Xinference 的 CPU 部署方式

Xinference 通常更适合 GPU 环境。GPU 安装可参考：

```bash
pip install "xinference[all]"
```

如果服务器没有显卡，可以选 CPU 版本。

通过 Docker 的 CPU 模式部署 Xinference，可以按下面步骤来。

先从 Docker Hub 拉取 CPU 镜像：

```bash
docker pull xprobe/xinference:latest-cpu
```

也可以使用阿里云镜像源：

```bash
docker pull registry.cn-hangzhou.aliyuncs.com/xprobe_xinference/xinference:latest-cpu
```

这一步会获取专门面向 CPU 优化的 Xinference 镜像。

然后启动容器，把容器里的 9997 端口映射到宿主机 8080 端口：

```bash
docker run -p 8080:9997 xprobe/xinference:latest-cpu xinference-local -H 0.0.0.0
```

也可以加上调试日志和模型源配置：

```bash
docker run -e XINFERENCE_MODEL_SRC=modelscope -p 8080:9997 xprobe/xinference:latest-cpu xinference-local -H 0.0.0.0 --log-level debug
```

如果需要持久化模型数据，可以挂载目录：

```bash
docker run -v /home/user/models:/models -e XINFERENCE_MODEL_SRC=modelscope -p 8080:9997 xprobe/xinference:latest-cpu xinference-local -H 0.0.0.0 --log-level debug
```

`--log-level debug` 不是所有场景都必须加。有些容器不加也能跑；在 Linux 下用 root 单次执行时，加上它更容易看清日志原因。

启动后，服务会绑定到主机的 0.0.0.0，方便通过网络访问。

如果想限制 Xinference 容器可使用的 CPU 资源，可以用 `--cpus` 或 `--cpu-shares`。例如限制最多使用 2 个 CPU 核心：

```bash
docker run -p 9997:9997 --cpus="2" xprobe/xinference:latest-cpu xinference-local -H 0.0.0.0
```

容器跑起来后，可以访问 http://localhost:9997 检查服务状态。正常情况下，应该能看到 Xinference 的 Web 界面或 API 响应。

按上述方式，就能在 CPU 模式下部署 Xinference，并按需限制资源。

## 附2：安装并接入 Rerank 模型

要用 Docker 启动并注册 bge-reranker-base，可以这样做。

先启动模型：

```bash
docker run -d --name reranker registry.cn-hangzhou.aliyuncs.com/fastgpt/bge-rerank-base:v0.1
```

如果需要端口映射：

```bash
docker run -d -p 6006:6006 --name bge-rerank-base registry.cn-hangzhou.aliyuncs.com/fastgpt/bge-rerank-base:v0.1
```

这条命令会从阿里云镜像仓库拉取 bge-rerank-base，并启动容器。

然后进行模型注册。注册方式通常是把模型服务地址或 API 信息提交到目标平台，具体要参考对应文档或接口。例如：

```bash
curl -X POST http://your-api-endpoint/register -d '{"model_name": "bge-reranker-base", "container_name": "reranker"}'
```

bge-m3 也可以用类似方式处理。

另一个可用命令是：

```bash
xinference launch --model-name bge-reranker-base --model-type rerank --endpoint http://localhost:9997
```

Rerank 模型准备好之后，回到 Dify 添加即可，操作方式和接入 Ollama 类似。

注意：能安装，不等于一定能运行。安装占用的是磁盘空间；真正调用模型时，才会拉起模型并消耗大量资源。如果模型跑不起来，可能报错，甚至导致机器卡死。这时应换更小的模型再试。

![](img/d0d60c8327605405bbd237d27b77871e.png)

普通知识库场景下，bge-m3:latest 的识别效果可以：

![](img/6143d04decaeb40b828ebed458b65014.png)

LLM 语义理解表现不错，但缺点是慢，模型体积也偏大。

![](img/d2c94751df53aeb1aa02979e099d1ad6.png)

最精准的方式，是同时启用向量检索和全文检索。

![](img/3a847e3b2af6c7ddab8dbb00fd144152.png)

多模型对比结果如下：

![](img/919e68a9a3dc1177c516bfd7a36571e7.png)

![](img/4a7aabb84077989f2bf5dc2e737005b8.png)

![](img/08391d1767c861c76e41edde411e0ad8.png)

总体测试结论：方案可用，但速度偏慢。

可以从两个方向优化：

1. LLM 改走线上服务，按 tokens 计费使用。  
2. 换更小的模型，例如把 7B 降到 2B 或 1.5B。  
3. Rerank 不建议直接去掉。缺少 Rerank 后，回答容易变乱，尤其是面对非知识库问题时更明显。