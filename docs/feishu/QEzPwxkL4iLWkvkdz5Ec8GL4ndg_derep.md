# 不用下载视频，n8n 2.0 三步搞定字幕提取

面对 YouTube 视频，想把内容转成文字做笔记或分析，很多人第一反应是先把视频下载到本地，再找工具转写。这个过程既费时又繁琐。

如果你也有同感，接下来的方法或许能帮到你。

![](img/dcd54fa1676626092b46033b31316f53.png)

上周我研究 n8n 2.0 的 Task Runners 时，有个突然的念头：既然 Code 节点现在支持跑任意 Python 库，为什么还要费劲下载视频？直接用 yt-dlp 把字幕提取出来，岂不更快？

于是我搭建了一套自动化流程：

![](img/3c5c522d6f0a428dda457c3e04acbeac.png)

现在，操作变得非常简单——把 YouTube 链接丢进对话框，AI 助理就会自动触发我预设的工作流，快速帮我提取字幕、分析内容。

整个过程无需花费，无需下载视频，也不消耗 Token。

这一切得益于 n8n 2.1 新推出的 Chat Hub 功能。它可以把工作流包装成类似 GPTs 的应用，用户无须了解背后的技术细节，直接对话就能调用。

今天我想和你分享的，不仅是这套系统的搭建方法，还有我在实操中遇到的坑，以及如何借助 n8n 2.0 的代码执行自由，彻底解放双手。

## 一、n8n 2.0 为何能实现这一点？

### 一）Task Runner：实现的基石

在具体讲操作之前，先聊聊 n8n 2.0 最大的变革——Task Runner。

过去 n8n 的 Python 代码节点有一个明显短板：底层基于 Pyodide（也就是 WebAssembly 版的 Python），只能调用预装的那些包，想装 yt-dlp 这类第三方库根本不行。

JavaScript 节点虽然可以通过自定义 Docker 镜像安装库，但配置过程相对麻烦。

2.0 版本的 Task Runner 打破了这一局面。

它把代码执行独立成一个容器，跑的是真正的 Python 环境，不再依赖 WebAssembly。这带来的直接好处是：

+ 可以定制自己的 Docker 镜像  
+ 要装哪个 Python 库就装哪个  
+ 几乎所有 Python 能完成的任务，n8n 现在都能胜任  

![](img/30dde289abdd488a267df46aab12a9df.png)

这种“分离式”架构还额外带来三大优势：

+ 安全性：代码在隔离环境中运行，就算出错也不会拖垮主工作流  
+ 可扩展性：能开启多个运行器来处理并发请求  
+ 灵活性：Python 和 JavaScript 任务可以同时运行  

### 二）构建自定义运行器镜像

老实说，这部分配置稍微有些复杂。但只要搞明白，你就能调用 Python 生态的全部能力。

#### 1、为何需要自制镜像？

官方提供的 runner 镜像就像“毛坯房”：虽然自带 Python 环境和部分基础库，但没有 yt-dlp，也没有 pandas、numpy 等常用扩展。

如果你直接在 Code 节点里写 import yt_dlp，程序会直接报错：

![](img/976e2e0a75740a744c5235139d427846.png)

所以，自定义镜像是必经之路。

#### 2、三步完成自定义镜像

动手之前，先看看需要准备哪些文件：

```
.
├── Dockerfile              # 定义如何构建镜像
├── docker-compose.yaml     # 编排 n8n 和 runner 两个服务
└── n8n-task-runners.json   # runner 的配置文件

1 directory, 3 files
```

只需要这三个文件，放在同一文件夹里即可。下面我逐一说明每个文件的作用。

##### 1）编写 Dockerfile

首先要创建一个 Dockerfile，用来扩展 n8n 的官方运行器镜像：

```
FROM n8nio/runners:2.1.0
USER root

# 安装外部库
RUN cd /opt/runners/task-runner-python &amp;&amp; uv pip install yt-dlp numpy pandas

# 复制配置文件
COPY n8n-task-runners.json /etc/n8n-task-runners.json
USER runner
```

这个 Dockerfile 主要完成三件事情：

1. 基于官方镜像：不是从零开始，而是在官方镜像基础上进行扩展  
2. 安装所需库：yt-dlp 是核心，numpy 和 pandas 是辅助  
3. 复制配置文件：这个配置文件非常关键，稍后会详细说明  

> FROM n8nio/runners:2.1.0 这里的版本号，必须和你的 n8n 主容器版本保持一致。

##### 2）设置 n8n-task-runners.json

这个文件用于告诉 n8n 该如何管理任务运行器：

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

> **关键参数说明**：

+ allowed-env：规定哪些环境变量允许传入  
+ env-overrides：强制覆盖指定的环境变量  

**非常重要：**缺少这个配置文件，外部库就无法正常使用。

##### 3）编排 docker-compose.yml

最后，用 docker-compose.yml 把所有服务串联起来：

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

> **关键配置说明**：

+ N8N_RUNNERS_AUTH_TOKEN 必须在两个容器中完全一致，这是它们之间通信的密钥  
+ build: . 表示使用当前目录下的 Dockerfile 构建镜像  
+ N8N_RUNNERS_STDLIB_ALLOW=*：允许使用全部 Python 标准库  
+ N8N_RUNNERS_EXTERNAL_ALLOW=*：允许使用全部外部库  

运行命令很简单：

```
# 构建并启动
docker-compose up --build -d

# 查看日志,确认启动成功
docker-compose logs -f task-runners
```

执行后，可以看到本地已经构建出一个全新的镜像：

```
docker images
REPOSITORY                   TAG               IMAGE ID       CREATED          SIZE
n8n-runners                  latest            d9540536ff68   17 minutes ago   454MB
```

## 二、由 yt-dlp 到 AI 助手

### 一）认识 yt-dlp

在动手实操前，先花点时间了解一下 yt-dlp 这个工具。只有搞清楚它的能力边界，才能发挥出最大价值。

![](img/d05db0224ceaac640097d60be69c8f66.png)

**它到底能做什么？**

很多人误以为 yt-dlp 只是个视频下载器，这完全是误解。

yt-dlp 是一个功能完整的视频平台数据提取工具，能做的远不止下载，而且完全免费，无需 API 密钥。

比如，我们可以用它来抓取视频元数据：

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

### 二）首个实验：Hello World

环境准备就绪，现在来验证一下是否真正生效。

![](img/15118e9bb1f8dca38bc2cfdb8bbeb2c8.png)

新建一个工作流，添加 Manual Trigger 节点和一个 Code 节点（记得选择 Python Native）：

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

如果屏幕出现如下输出：

```
[
  {
    &quot;success&quot;: true,
    &quot;message&quot;: &quot;yt-dlp 可用!&quot;,
    &quot;version&quot;: &quot;2025.12.08&quot;
  }
]
```

> **恭喜！环境配置已经成功。**

### 三）下一步实验：读取视频信息

Hello World 跑通之后，我们可以尝试做点更实际的事情。

![](img/9548b699e2c0f64e8f7787763b897382.png)

先从简单的入手：获取视频的基本信息，暂时不涉及字幕提取。

#### **1、抓取元数据的代码示例**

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

#### 2、代码拆解

先来拆解一下这段代码的具体作用：

**核心配置**：
```
ydl_opts = {
    &#x27;quiet&#x27;: True,          # 不输出调试信息
    &#x27;no_warnings&#x27;: True,    # 不显示警告
    &#x27;skip_download&#x27;: True,  # 最关键:不下载视频
}
```

将 skip_download 设为 True 至关重要——它明确告知 yt-dlp：“仅抓取元数据，不下载视频文件”。

**信息提取**：
```
info = ydl.extract_info(url, download=False)
```

再次通过 download=False 锁定不下载行为，形成双重保障。

#### 3、运行效果

点击“执行节点”后，得到的输出如下：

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

### 四、将代码转化为 AI 工具

之前的演示中，URL 是直接写死在 Code 节点里的。不过在实际生产环境中，这种做法行不通。

我们需要的，是能够动态接收链接、并依据用户需求灵活处理的机制。

这时就要用到 n8n 另一项强大功能：AI Agent。

![](img/9d9fb8da842050e7bbca01f84d6e3097.png)

#### 1、定义工具输入规范

这一环节不可忽视。你得向 AI Agent 说明：“该工具需要哪些参数”。

进入 Code 节点设置，找到“指定输入架构”（Specify Input Schema），输入：

![](img/35a64e3218be12bbce938979ed7aa460.png)

description 字段至关重要，AI 会依据这段描述决定何时调用该工具。

![](img/8f5fd15c22d81baf76adccbc4615d896.png)

#### 2、代码中接收参数

在 Code 节点里，通过 _query 获取参数，即可让节点接收来自 AI Agent 的传入值。

```
url = _query.get(&#x27;url&#x27;)
```

原理很简单：_query 是 n8n 注入到 Code 运行环境中的专用对象。

#### 3、实际使用案例

现在，你可以直接用自然语言与 AI 对话了：

提取 https://www.youtube.com/watch?v=67BVIScAlbs 这段视频的完整字幕文案

![](img/f1428acdbd3137f3010060ca83c7f386.png)

https://www.youtube.com/watch?v=67BVIScAlbs 这个视频主要讲了什么？

![](img/dcb3efd39ce9124bf2c52e14f22e5c61.png)

这就是 AI Agent 的魅力所在：无需背诵参数格式，也无需手动触发，只需用自然语言表达需求即可。

## 三、Chat Hub：把工作流转化为 AI 应用

本节展示的，就是开头提到的那个对话界面。

### 一、Chat Hub 是什么？

Chat Hub 是 n8n 2.1 新推出的功能，切中了一个非常实际的痛点。

![](img/3837d9776e19e5b1ec40a427a07ade5e.png)

过去，我们只能在工作流内部测试对话，无法直接将对话界面分享给他人。

现在情况不同了。你可以把构建好的工作流打造成类似 GPTs 的应用，分享给其他人使用。

用户只需在聊天界面直接对话，即可调用你的工作流。并且：

+   他们看不到工作流底层逻辑

+   无法修改你的配置

+   完全不需要懂技术细节

![](img/1be2bd5d5b9ae0c7c1e999342929ebd6.png)

这意味着什么？

你的工作流不再被限制在 n8n 界面中，而变成了一个随时可用的 AI 助理。

此外，官方博客提到，后续还将支持分配“仅聊天”权限，用户只能使用、不能修改，这样更安全，上手门槛更低。

### 二、配置 Chat Hub

![](img/d68f3155a61113608aa88d39953206b4.png)

#### 1、步骤一：开启聊天配置

在“当接收到聊天消息”（When chat message received）节点的参数标签页中：

将“在 n8n Chat 中提供”（Make Available in n8n Chat）开关打开，直至变为绿色。

![](img/6668e186242efb790961033b811e551d.png)

#### 2、步骤二：设置 Agent 名称与说明

![](img/a07c1fcdff058723e537d01e6ad4116b.png)

Agent Name（必填）：

```
YouTube Content Assistant
```

Agent Description（建议填写）：

```
Extract YouTube video transcripts, get video info, and analyze comments. Just paste a URL and ask!
```

#### 3、步骤三：发布工作流

配置完毕后，必须点击右上角的“发布”（Publish）按钮，聊天功能才能生效。

## 结语

n8n 2.0 的代码节点与任务运行器功能，真正为自动化工作流打开了新世界。

我们不再被预设节点和 API 所束缚，而是能够自由调用整个 Python 生态的力量。

没错，前期配置或许会有些复杂，可能会碰到一些问题。但只要你掌握了 _query 参数模式，弄懂任务运行器的工作原理，就拥有了一个强大到令人难以置信的工具。

而 Chat Hub 的加入，让这一切的价值再次翻倍。

过去，你构建的工作流只能自己使用；如今，它可以变成独立应用，分享给团队、朋友乃至客户。

配置过程中如有任何疑问，欢迎在评论区留言。
