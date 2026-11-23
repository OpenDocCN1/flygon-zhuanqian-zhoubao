# 零下载、零成本，用 n8n 2.0 三步搞定视频提取

> 来源：[https://rvfdqgohv5q.feishu.cn/docx/TWO2dwMOzoH2fJxFlqpcZ4VEnRh](https://rvfdqgohv5q.feishu.cn/docx/TWO2dwMOzoH2fJxFlqpcZ4VEnRh)

**如果你像我一样，经常需要从 YouTube 视频中**提取内容做笔记或分析，你一定懂那种痛苦。

![](img/dcd54fa1676626092b46033b31316f53.png)

上周研究 n8n 2.0 的 Task Runners，我突然意识到一件事:

**既**然 Code 节点现在可以运行任何 Python 库，那我为什么还要下载视频？直接用 yt-dlp 提取字幕不就完了?

于是我搭了这么个东西：

![](img/3c5c522d6f0a428dda457c3e04acbeac.png)

[n8n Chat Hub.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Uob3bOHodox9hhxa7DAcL4GVn5f)

**现在我只需要在对话框里扔个链接，AI 助理就会自动调用我写**好的工作流，很快帮我提取字幕、分析内容。

零成本，零下载，零 Token。

**这得益于 n8n** 2.1 最新的 Chat Hub 功能——它能把你的工作流封装成类似 GPTs 的应用，用户根本不需要懂背后的逻辑，直接对话就能调用。

今天我要分享的，不只是怎么配置这套系统，还有我在过程**中踩过的坑，**如何利用 n8n 2.0 的代码执行自由，彻底解放双手的。

## 一、n8n 2.0 凭什么能做到这些？

### 一）Task Runner：魔法的根基

**在讲具体实现之前，我想**先聊聊 n8n 2.0 最大的更新——Task Runner。

以**前 n8n ****的 Python** 代码节点有个致命限制：它使用的是 Pyodide（WebAssembly 版的 Python），只能用它预装的那些包，无法安装 yt-dlp这些你想要的库。

JavaScript 节点倒是可以通过自定义 Docker 镜像装库，但配置起来比较麻烦。

2.0 的 Task Runner 改变了游戏规则。

它把代码执行单独抽离成一个容器，运行真正的 Python 环境（不再是 WebAssembly）。这意味着：

+   你可以定制自己的 Docker 镜像

+   想装什么 Python 库就装什么

+   只要 Python 能做的事，n8n 就能做

![](img/30dde289abdd488a267df46aab12a9df.png)

这种分离式架构还带来了额外的好处：

+   **安全性**：代码在隔离环境中运行，出错不会影响主工作流

+   **可扩展性**：可以启动多个运行器处理并发任务

+   **灵活性**：可以同时运行 Python 和 JavaScript 任务

### 二）打造自定义 Runner 镜像

说实话，这部分配置有点复杂。但搞懂了，你就拥有了 Python 生态的全部能力。

#### 1、为什么要自己做镜像?

官方的 runner 镜像就像毛坯房：有 Python 环境，有基础库，但没有 yt-dlp，也没有 pandas、numpy 这些常用库。

如果你在 Code 节点里直接 import yt_dlp，会报错：

![](img/976e2e0a75740a744c5235139d427846.png)

**这就是为什么我们需要自己打镜像**

#### 2、三步搞定自定义镜像

在开始之前，先看看我们需要准备的文件：

```
.
├── Dockerfile              # 定义如何构建镜像
├── docker-compose.yaml     # 编排 n8n 和 runner 两个服务
└── n8n-task-runners.json   # runner 的配置文件

1 directory, 3 files
```

就这三个文件，都在同一个目录下。

接下来我会逐个解释每个文件的作用。

##### 1）写个 Dockerfile

我们需要创建了一个 Dockerfile 来扩展 n8n 的官方运行器镜像：

```
FROM n8nio/runners:2.1.0
USER root

# 安装外部库
RUN cd /opt/runners/task-runner-python &amp;&amp; uv pip install yt-dlp numpy pandas

# 复制配置文件
COPY n8n-task-runners.json /etc/n8n-task-runners.json
USER runner
```

这个 Dockerfile 做了三件事:

1.  **基于官方镜像：**我们不是从头开始，而是在官方镜像基础上扩展

1.  **安装需要的库：**yt-dlp 是主角，numpy 和 pandas 是配角

1.  **复制配置文件：**这个配置文件很关键，后面会详细说

> FROM n8nio/runners:2.1.0 这里的版本号，要和你的 n8n 主容器版本一致。

##### 2）配置 n8n-task-runners.json

这个文件告诉 n8n 如何管理任务运行器。

```
{
  &quot;task-runners&quot;: [
    {
      &quot;runner-type&quot;: &quot;javascript&quot;,
      &quot;workdir&quot;: &quot;/home/runner&quot;,
      &quot;command&quot;: &quot;/usr/local/bin/node&quot;,
      &quot;args&quot;: [
        &quot;--disallow-code-generation-from-strings&quot;,
        &quot;--disable-proto=delete&quot;,
        &quot;/opt/runners/task-runner-javascript/dist/start.js&quot;
      ],
      &quot;health-check-server-port&quot;: &quot;5681&quot;,
      &quot;allowed-env&quot;: [
        &quot;PATH&quot;,
        &quot;GENERIC_TIMEZONE&quot;,
        &quot;NODE_OPTIONS&quot;,
        &quot;N8N_RUNNERS_AUTO_SHUTDOWN_TIMEOUT&quot;,
        &quot;N8N_RUNNERS_TASK_TIMEOUT&quot;,
        &quot;N8N_RUNNERS_MAX_CONCURRENCY&quot;,
        &quot;N8N_SENTRY_DSN&quot;,
        &quot;N8N_VERSION&quot;,
        &quot;ENVIRONMENT&quot;,
        &quot;DEPLOYMENT_NAME&quot;,
        &quot;HOME&quot;
      ],
      &quot;env-overrides&quot;: {
        &quot;NODE_FUNCTION_ALLOW_BUILTIN&quot;: &quot;*&quot;,
        &quot;NODE_FUNCTION_ALLOW_EXTERNAL&quot;: &quot;*&quot;,
        &quot;N8N_RUNNERS_HEALTH_CHECK_SERVER_HOST&quot;: &quot;0.0.0.0&quot;
      }
    },
    {
      &quot;runner-type&quot;: &quot;python&quot;,
      &quot;workdir&quot;: &quot;/home/runner&quot;,
      &quot;command&quot;: &quot;/opt/runners/task-runner-python/.venv/bin/python&quot;,
      &quot;args&quot;: [&quot;-m&quot;, &quot;src.main&quot;],
      &quot;health-check-server-port&quot;: &quot;5682&quot;,
      &quot;allowed-env&quot;: [
        &quot;PATH&quot;,
        &quot;N8N_RUNNERS_LAUNCHER_LOG_LEVEL&quot;,
        &quot;N8N_RUNNERS_AUTO_SHUTDOWN_TIMEOUT&quot;,
        &quot;N8N_RUNNERS_TASK_TIMEOUT&quot;,
        &quot;N8N_RUNNERS_MAX_CONCURRENCY&quot;,
        &quot;N8N_SENTRY_DSN&quot;,
        &quot;N8N_VERSION&quot;,
        &quot;ENVIRONMENT&quot;,
        &quot;DEPLOYMENT_NAME&quot;,
        &quot;N8N_RUNNERS_STDLIB_ALLOW&quot;,
        &quot;N8N_RUNNERS_EXTERNAL_ALLOW&quot;
      ],
      &quot;env-overrides&quot;: {
        &quot;PYTHONPATH&quot;: &quot;/opt/runners/task-runner-python&quot;
      }
    }
  ]
}
```

> **关键参数说明**:

+   allowed-env：允许哪些环境变量传递进来

+   env-overrides：强制覆盖某些环境变量

**这一步很重要：**没有这个配置文件，外部库无法使用

##### 3）配置 docker-compose.yml

最后用 docker-compose.yml 把所有服务串联起来：

```
services:
  n8n:
    image: n8nio/n8n:${N8N_VERSION}
    restart: unless-stopped
    container_name: n8n
    ports:
      - &quot;5678:5678&quot;
    environment:
      - GENERIC_TIMEZONE=${GENERIC_TIMEZONE}
      - TZ=${GENERIC_TIMEZONE}
  
      - N8N_BLOCK_ENV_ACCESS_IN_NODE=false
      - N8N_RUNNERS_MODE=external
      - N8N_NATIVE_PYTHON_RUNNER=true
      - N8N_RUNNERS_JAVASCRIPT_ENABLED=true
      - N8N_RUNNERS_AUTH_TOKEN=foobar
      - N8N_RUNNERS_BROKER_LISTEN_ADDRESS=0.0.0.0
      - N8N_RUNNERS_BROKER_PORT=5679
      - NODES_EXCLUDE=[]
    volumes:
      - n8n_data:/home/node/.n8n

  task-runners:
    image: n8n-runners
    restart: always
    # 使用我们自定义的 Dockerfile
    build:
      context: .
      dockerfile: Dockerfile
    container_name: n8n-runners
    environment:
      - N8N_RUNNERS_TASK_BROKER_URI=http://n8n:5679
      - N8N_RUNNERS_LAUNCHER_LOG_LEVEL=debug
      - N8N_RUNNERS_AUTH_TOKEN=foobar
      - N8N_RUNNERS_STDLIB_ALLOW=*
      - N8N_RUNNERS_EXTERNAL_ALLOW=*
    depends_on:
      - n8n

volumes:
  n8n_data:
    name: n8n-data
    external: true
```

> **关键配置说明**:

+   N8N_RUNNERS_AUTH_TOKEN 必须在两个容器中完全一致，这是它们之间通信的密钥

+   build: . 表示使用当前目录的 Dockerfile 构建镜像

+   N8N_RUNNERS_STDLIB_ALLOW=*:允许使用所有 Python 标准库

+   N8N_RUNNERS_EXTERNAL_ALLOW=*:允许使用所有外部库

运行命令很简单

```
# 构建并启动
docker-compose up --build -d

# 查看日志,确认启动成功
docker-compose logs -f task-runners
```

另外我们可以看到本地构建了一个新的镜像

```
docker images
REPOSITORY                   TAG               IMAGE ID       CREATED          SIZE
n8n-runners                  latest            d9540536ff68   17 minutes ago   454MB
```

## 二、从 yt-dlp 到 AI Agent

### 一）yt-dlp 是什么?为什么选它?

在开始动手之前，我想先花点时间聊聊 yt-dlp 这个神器。因为理解了它的能力边界，你才能更好地发挥它的价值。

![](img/d05db0224ceaac640097d60be69c8f66.png)

**它能做什么?**

**很多人以为 yt**-dlp 只是用来下载视频的。错了，大错特错。

yt-dlp 是一个完整的**视频平台数据提取工具**。它能做的事情远不止下载，关键是全免费，不需要 API 密钥。

比如我们可以用它来提取视频元数据：

```
# 获取视频的所有信息,但不下载
info = ydl.extract_info(url, download=False)

# 你能拿到什么?
- 标题 (title)
- 频道名称 (channel) 
- 频道 ID (channel_id)
- 观看次数 (view_count)
- 点赞数 (like_count)
- 评论数 (comment_count)
- 视频时长 (duration)
- 上传日期 (upload_date)
- 视频描述 (description)
- 标签 (tags)
- 分类 (categories)
- 缩略图链接 (thumbnail)
```

![](img/f21dbe91ff9bc650d1f50fa51419b3df.png)

### 二）第一个实验：Hello World

环境配置好了，该验证一下是不是真的能用。

![](img/15118e9bb1f8dca38bc2cfdb8bbeb2c8.png)

新建工作流，加个 Manual Trigger 和 Code 节点(选 Python Native):

```
import yt_dlp

result = {
    &#x27;json&#x27;: {
        &#x27;success&#x27;: True,
        &#x27;message&#x27;: &#x27;yt-dlp 可用!&#x27;,
        &#x27;version&#x27;: yt_dlp.version.__version__
    }
}

return result
```

点击 **Execute Node**。

如果你看到这样的输出:

```
[
  {
    &quot;success&quot;: true,
    &quot;message&quot;: &quot;yt-dlp 可用!&quot;,
    &quot;version&quot;: &quot;2025.12.08&quot;
  }
]
```

> **恭喜!环境配置成功了。**

### 三）第二个实验：获取视频信息

Hello World 跑通了，现在可以干点实际的。

![](img/9548b699e2c0f64e8f7787763b897382.png)

我们先从简单的开始：获取视频的基本信息，不涉及字幕提取。

#### **1、获取元数据的代码**

```
import yt_dlp
import json

url = _items[0][&quot;json&quot;][&quot;url&quot;]

ydl_opts = {
    &#x27;quiet&#x27;: True,
    &#x27;no_warnings&#x27;: True,
    &#x27;skip_download&#x27;: True,
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
    
    result = {
        &#x27;json&#x27;: {
            &#x27;success&#x27;: True,
            &#x27;video_id&#x27;: info.get(&#x27;id&#x27;),
            &#x27;title&#x27;: info.get(&#x27;title&#x27;),
            &#x27;description&#x27;: info.get(&#x27;description&#x27;, &#x27;&#x27;),
            &#x27;duration&#x27;: info.get(&#x27;duration&#x27;),
            &#x27;duration_string&#x27;: info.get(&#x27;duration_string&#x27;),
            &#x27;view_count&#x27;: info.get(&#x27;view_count&#x27;, 0),
            &#x27;like_count&#x27;: info.get(&#x27;like_count&#x27;, 0),
            &#x27;comment_count&#x27;: info.get(&#x27;comment_count&#x27;, 0),
            &#x27;channel&#x27;: info.get(&#x27;channel&#x27;),
            &#x27;channel_id&#x27;: info.get(&#x27;channel_id&#x27;),
            &#x27;channel_url&#x27;: info.get(&#x27;channel_url&#x27;),
            &#x27;upload_date&#x27;: info.get(&#x27;upload_date&#x27;),
            &#x27;thumbnail&#x27;: info.get(&#x27;thumbnail&#x27;),
            &#x27;tags&#x27;: info.get(&#x27;tags&#x27;, []),
            &#x27;categories&#x27;: info.get(&#x27;categories&#x27;, []),
            &#x27;url&#x27;: url,
            # 额外有用信息
            &#x27;webpage_url&#x27;: info.get(&#x27;webpage_url&#x27;),
            &#x27;language&#x27;: info.get(&#x27;language&#x27;),
            &#x27;age_limit&#x27;: info.get(&#x27;age_limit&#x27;, 0),
        }
    }
    return result
    
except Exception as e:
    error_result = {
        &#x27;json&#x27;: {
            &#x27;success&#x27;: False,
            &#x27;error&#x27;: str(e),
            &#x27;url&#x27;: url
        }
    }
    return error_result
```

#### 2、代码解析

让我解释一下这段代码做了什么:

**配置选项**:

```
ydl_opts = {
    &#x27;quiet&#x27;: True,          # 不输出调试信息
    &#x27;no_warnings&#x27;: True,    # 不显示警告
    &#x27;skip_download&#x27;: True,  # 最关键:不下载视频
}
```

skip_download: True 这个参数非常重要。它告诉 yt-dlp:"我只要元数据,不要下载视频文件"。

**提取信息**:

```
info = ydl.extract_info(url, download=False)
```

download=False 再次确认不下载。这是双重保险。

#### 3、测试结果

点击 Execute Node 返回:

```
[
  {
    &quot;success&quot;: true,
    &quot;video_id&quot;: &quot;67BVIScAlbs&quot;,
    &quot;title&quot;: &quot;n8n 2.0 is Here (What You Need to Know)&quot;,
    &quot;description&quot;: &quot;Full courses + unlimited support: https://www.skool.com/ai-automation-society-plus/about\nAll my FREE resources: https://www.skool.com/ai-automation-society/about\n14 day FREE n8n trial: https://n8n.partnerlinks.io/22crlu8afq5r\nCode NATEHERK to Self-Host n8n for 10% off (annual plan): http://hostinger.com/nateherk\n\nI just walked through everything new in n8n version 2.0. This update brings a refreshed UI, smoother animations, and a few behavior changes that make building automations feel more intuitive. \n\nIn the video, I highlight the biggest improvements, show how they affect your workflows, and share what you should expect as you transition to the new version. If you want a quick overview of what’s changing and why it matters, this breakdown will get you up to speed.\n\nSponsorship Inquiries:\n📧 sponsorships@nateherk.com\n\nTIMESTAMPS \n00:00 UI/UX Improvements\n01:58 Side by Side Comparison\n03:45 What Else is Coming\n04:50 Behavior Change: Subworkflow Data\n08:30 2 Extra Features to Highlight\n09:56 v2 Migration\n10:31 Self Hosted v2\n10:50 Want to Master AI Automations?&quot;,
    &quot;duration&quot;: 668,
    &quot;duration_string&quot;: &quot;11:08&quot;,
    &quot;view_count&quot;: 83586,
    &quot;like_count&quot;: 2023,
    &quot;comment_count&quot;: 124,
    &quot;channel&quot;: &quot;Nate Herk | AI Automation&quot;,
    &quot;channel_id&quot;: &quot;UC2ojq-nuP8ceeHqiroeKhBA&quot;,
    &quot;channel_url&quot;: &quot;https://www.youtube.com/channel/UC2ojq-nuP8ceeHqiroeKhBA&quot;,
    &quot;upload_date&quot;: &quot;20251208&quot;,
    &quot;thumbnail&quot;: &quot;https://i.ytimg.com/vi_webp/67BVIScAlbs/maxresdefault.webp&quot;,
    &quot;tags&quot;: [],
    &quot;categories&quot;: [
      &quot;Film &amp; Animation&quot;
    ],
    &quot;url&quot;: &quot;https://www.youtube.com/watch?v=67BVIScAlbs&quot;,
    &quot;webpage_url&quot;: &quot;https://www.youtube.com/watch?v=67BVIScAlbs&quot;,
    &quot;language&quot;: &quot;en-US&quot;,
    &quot;age_limit&quot;: 0
  }
]
```

### 四）把代码变成 AI 的工具

前面的实验都是在 Code 节点里写死 URL。但真正的生产环境不可能这样用。

你需要的是：动态接收 URL，根据用户需求灵活处理。

**这就要用到 n8**n 的另一个强大功能:AI Agent。

![](img/9d9fb8da842050e7bbca01f84d6e3097.png)

#### 1、配置 Tool 的输入 Schema

这一步很关键。你需要告诉 AI Agent："这个工具需要什么参数"。

在 Code 节点的设置里，找到 Specify Input Schema，填入:

![](img/35a64e3218be12bbce938979ed7aa460.png)

**description 很重要**。AI 会根据这个描述判断什么时候该调用这个工具。

![](img/8f5fd15c22d81baf76adccbc4615d896.png)

#### 2、在代码中接收参数

在 Code 节点中，使用 _query 获取参数，让它能接收来自 AI Agent 的参数。

```
url = _query.get(&#x27;url&#x27;)
```

就这么简单。_query 是 n8n 注入到 Code 环境中的特殊对象。

#### 3、实际使用示例

现在你可以用自然语言对话了：

提取下 https://www.youtube.com/watch?v=67BVIScAlbs 这个视频的完整字幕文案

![](img/f1428acdbd3137f3010060ca83c7f386.png)

这个视频主要讲了什么? https://www.youtube.com/watch?v=67BVIScAlbs

![](img/dcb3efd39ce9124bf2c52e14f22e5c61.png)

这就是 AI Agent 的威力。你不需要记住工具的参数格式，不需要手动调用，只要用自然语言说出需求。

## 三、Chat Hub：把工作流变成 AI 应用

这就是我在开头展示的那个对话界面。

### 一）什么是 Chat Hub？

Chat Hub 是 n8n 2.1 新增的功能，它解决了一个很实际的问题

![](img/3837d9776e19e5b1ec40a427a07ade5e.png)

以前我们只能在工作流里测试对话，没办法直接把对话界面分享给其他人用。

现在不一样了。你可以把做好的工作流变成一个个类似于 GPTs 的应用，然后分享给别人使用。

用户只要在聊天界面里直接对话，就能调用你的工作流。而且：

+   他们看不到背后的工作流逻辑

+   也改变不了你的配置

+   完全不需要了解技术细节

![](img/1be2bd5d5b9ae0c7c1e999342929ebd6.png)

**这意味着什么?**

你的工作流不再局限在 n8n 界面里。它变成了一个可以随时调用的 AI 助理。

**而且根据官方博客的**说明，后续还会支持分配"仅聊天"权限。这样用户就只能用，不能改，更安全，门槛更低。

### 二）配置 Chat Hub

![](img/d68f3155a61113608aa88d39953206b4.png)

#### 1、第一步：打开 Chat 配置

在 When **chat messa**ge received 节点的 Parameters 标签页：

把 Make Available in n8n Chat 开关打开（变成绿色）

![](img/6668e186242efb790961033b811e551d.png)

#### 2、第二步：配置 Agent 名称和描述

![](img/a07c1fcdff058723e537d01e6ad4116b.png)

Agent Name（必填）:

```
YouTube Content Assistant
```

Agent Description（推荐填写）:

```
Extract YouTube video transcripts, get video info, and analyze comments. Just paste a URL and ask!
```

#### 3、第三步：发布工作流

配置完成后，必须点击右上角的 **Publish** 按钮发布工作流，Chat 功能才会生效

## 写在最后

n8n 2.0 的代码节点和任务运行器功能，真正打开了自动化工作流的新世界。

它让我们不再受限于预设的节点和 API，而是可以自由地运用整个 Python 生态系统的力量。

是的，初期配置可能有些复杂，你可能会遇到一些问题。但一旦你掌握了 _query 参数模式，理解了任务运行器的工作原理，你就拥有了一个强大得令人难以置信的工具。

而 Chat Hub 的出现，让这一切的价值翻了一倍。

以前你做的工作流只能自己用，现在它可以变成一个独立的应用，分享给团队、朋友，甚至客户。

如果你在配置过程中遇到问题，欢迎在评论区留言。