# ﻿# 零安装零成本，n8n 2.0 三步搞定 YouTube 字幕

从 YouTube 视频里提取文字做笔记或做内容分析，手动下载再转录的流程实在太繁琐了。

![](img/3d9cff67080e23cd51c18b0e786cc519.png)

上周在钻研 n8n 2.0 的 Task Runners 时，我猛然想通一件事：Code 节点已经支持运行任何 Python 库，那就没必要把视频文件存到本地了，直接用 yt-dlp 提取字幕不是更快？

于是我搭建了一套流程：

![](img/d56e54d58c093aa90b17b9eb437c45fb.png)

现在只需在对话框里贴个 YouTube 链接，AI 助手就会自动调用我搭好的工作流，很快把字幕提取出来并帮我分析内容。

不花一分钱，不用下载任何视频文件，也不用消耗 Token。

这背后依赖的是 n8n 2.1 推出的 Chat Hub 功能，它能把工作流封装成类似 GPTs 的应用，用户完全不必了解内部逻辑，直接聊天就能调用。

![](img/a944c4d53c20582078898ad7c6eb8125.png)

今天想跟大家分享的，不仅是这套系统的搭建方法，还有实操中踩过的坑，以及如何充分利用 n8n 2.0 的代码执行自由，彻底解放双手。

---

### 飞书文档内容

# 零安装零成本，n8n 2.0 三步搞定 YouTube 字幕

从 YouTube 视频里提取文字做笔记或做内容分析，手动下载再转录的流程实在太繁琐了。

![](img/3d9cff67080e23cd51c18b0e786cc519.png)

上周在钻研 n8n 2.0 的 Task Runners 时，我猛然想通一件事：Code 节点已经支持运行任何 Python 库，那就没必要把视频文件存到本地了，直接用 yt-dlp 提取字幕不是更快？

于是我搭建了一套流程：

![](img/d56e54d58c093aa90b17b9eb437c45fb.png)

现在只需在对话框里贴个 YouTube 链接，AI 助手就会自动调用我搭好的工作流，很快把字幕提取出来并帮我分析内容。

不花一分钱，不用下载任何视频文件，也不用消耗 Token。

这背后依赖的是 n8n 2.1 推出的 Chat Hub 功能，它能把工作流封装成类似 GPTs 的应用，用户完全不必了解内部逻辑，直接聊天就能调用。

![](img/a944c4d53c20582078898ad7c6eb8125.png)

今天想跟大家分享的，不仅是这套系统的搭建方法，还有实操中踩过的坑，以及如何充分利用 n8n 2.0 的代码执行自由，彻底解放双手。

一、n8n 2.0 具备什么优势？

1. Task Runner：核心支撑

在讲具体做法之前，先说说 n8n 2.0 最关键的升级——Task Runner。

在 n8n 早期版本中，Python 代码节点有个明显局限：它基于 Pyodide（WebAssembly 版 Python），只能调用预装的包，无法安装 yt-dlp 之类的第三方库。

JS 节点虽然也能通过自定义 Docker 镜像安装库，但配置过程比较繁琐。

Task Runner 的引入彻底打破了这种局面。

它将代码执行单独抽离到独立容器，运行的是真实 Python 环境，不再依赖 WebAssembly。这意味着：

- 你可以定制自己的 Docker 镜像
- 想装什么 Python 库都行
- 凡是 Python 能实现的，n8n 都能支持

这种分离架构还带来了额外优势：代码在隔离环境运行，出错不会影响主工作流；可启动多个运行器处理并发任务；同时支持 Python 和 JavaScript 任务。

2. 构建自定义 Runner 镜像

说实话，这部分配置稍微繁琐。但一旦搞懂，你就拥有了完整的 Python 生态能力。

为什么要自己做镜像？

官方 runner 镜像类似毛坯房：自带 Python 环境和基础库，但缺少 yt-dlp，也没有 pandas、numpy 等常用库。

如果在 Code 节点中直接写 import yt_dlp，程序会报错。

所以我们需要自行构建镜像。

三步搞定自定义镜像

开始之前，先准备好三个文件，放在同一个文件夹里：

.
├── Dockerfile              # 定义镜像怎么构建
├── docker-compose.yaml     # 编排 n8n 和 runner 两个服务
└── n8n-task-runners.json   # runner 的配置文件

1 directory, 3 files

接下来，我逐个说明每个文件的作用。

1）编写 Dockerfile

需要创建一个 Dockerfile，在 n8n 官方运行器镜像基础上扩展：

FROM n8nio/runners:2.1.0

USER root

# 安装需要的第三方依赖
RUN cd /opt/runners/task-runner-python && uv pip install yt-dlp numpy pandas

# 把配置文件拷贝进去
COPY n8n-task-runners.json /etc/n8n-task-runners.json

USER runner

这个 Dockerfile 完成了三件事：

- 基于官方镜像：不是从零开始，而是在官方镜像上扩展
- 安装所需库：yt-dlp 是核心，numpy 和 pandas 是辅助
- 复制配置文件：该文件非常关键，后面会详细说明

注意：Dockerfile 第一行的版本号，需要与你的 n8n 主容器版本保持一致。

2）配置 n8n-task-runners.json

这个文件用于告诉 n8n 如何管理任务运行器：

{
  "task-runners": [
    {
      "runner-type": "javascript",
      "workdir": "/home/runner",
      "command": "/usr/local/bin/node",
      "args": [
        "--disallow-code-generation-from-strings",
        "--disable-proto=delete",
        "/opt/runners/task-runner-javascript/dist/start.js"
      ],
      "health-check-server-port": "5681",
      "allowed-env": [
        "PATH",
        "GENERIC_TIMEZONE",
        "NODE_OPTIONS",
        "N8N_RUNNERS_AUTO_SHUTDOWN_TIMEOUT",
        "N8N_RUNNERS_TASK_TIMEOUT",
        "N8N_RUNNERS_MAX_CONCURRENCY",
        "N8N_SENTRY_DSN",
        "N8N_VERSION",
        "ENVIRONMENT",
        "DEPLOYMENT_NAME",
        "HOME"
      ],
      "env-overrides": {
        "NODE_FUNCTION_ALLOW_BUILTIN": "*",
        "NODE_FUNCTION_ALLOW_EXTERNAL": "*",
        "N8N_RUNNERS_HEALTH_CHECK_SERVER_HOST": "0.0.0.0"
      }
    },
    {
      "runner-type": "python",
      "workdir": "/home/runner",
      "command": "/opt/runners/task-runner-python/.venv/bin/python",
      "args": ["-m", "src.main"],
      "health-check-server-port": "5682",
      "allowed-env": [
        "PATH",
        "N8N_RUNNERS_LAUNCHER_LOG_LEVEL",
        "N8N_RUNNERS_AUTO_SHUTDOWN_TIMEOUT",
        "N8N_RUNNERS_TASK_TIMEOUT",
        "N8N_RUNNERS_MAX_CONCURRENCY",
        "N8N_SENTRY_DSN",
        "N8N_VERSION",
        "ENVIRONMENT",
        "DEPLOYMENT_NAME",
        "N8N_RUNNERS_STDLIB_ALLOW",
        "N8N_RUNNERS_EXTERNAL_ALLOW"
      ],
      "env-overrides": {
        "PYTHONPATH": "/opt/runners/task-runner-python"
      }
    }
  ]
}

关键参数说明：

- allowed-env：控制哪些环境变量可以传入容器
- env-overrides：强制覆盖特定环境变量

此步骤至关重要：缺少此配置文件，外部库将无法正常使用。

3）配置 docker-compose.yml

最后使用 docker-compose.yml 将所有服务串联起来：

services:
  n8n:
    image: n8nio/n8n:${N8N_VERSION}
    restart: unless-stopped
    container_name: n8n
    ports:
      - "5678:5678"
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

关键配置说明：

- N8N_RUNNERS_AUTH_TOKEN 必须在两个容器中保持完全一致，这是它们互相通信的密钥
- build: . 表示使用当前目录的 Dockerfile 构建镜像
- N8N_RUNNERS_STDLIB_ALLOW=*：允许使用所有 Python 标准库
- N8N_RUNNERS_EXTERNAL_ALLOW=*：允许使用所有外部库

启动命令非常简单：

# 构建并启动
docker-compose up --build -d

# 查看日志，确认启动成功
docker-compose logs -f task-runners

另外，可以看到本地已经构建出一个新镜像：

docker images

输出示例：

REPOSITORY                   TAG               IMAGE ID       CREATED          SIZE
n8n-runners                  latest            d9540536ff68   17 minutes ago   454MB

二、从 yt-dlp 到 AI 助手

1. 什么是 yt-dlp？为什么选择它？

在动手之前，先花点时间聊聊 yt-dlp 这个神器。理解它的能力边界，才能更好地发挥它的价值。

很多人误以为 yt-dlp 只是个下载视频的工具，这完全错了。

yt-dlp 是一个全功能的视频平台数据提取工具，能做的远不止下载，而且完全免费，不需要 API 密钥。

比如，我们可以用它来提取视频元资料：

# 获取视频全部信息，但不下载视频文件
info = ydl.extract_info(url, download=False)

可以获取：标题、频道名称、频道 ID、观看次数、点赞数、评论数、视频时长、上传日期、视频描述、标签、分类、缩略图链接等。

2. 第一个实验：Hello World 验证

环境配置完成后，先验证一下是否真正可用。

新建工作流，添加 Manual Trigger 和 Code 节点（选择 Python Native）：

import yt_dlp

result = {
    'json': {
        'success': True,
        'message': 'yt-dlp 可用!',
        'version': yt_dlp.version.__version__
    }
}

return result

点击 Execute Node 按钮。

如果看到如下输出：

[
  {
    "success": true,
    "message": "yt-dlp 可用!",
    "version": "2025.12.08"
  }
]

恭喜！环境配置成功。

3. 第二个实验：获取视频信息

Hello World 跑通之后，就可以开始做点实际的事情了。

先从简单的入手：获取视频基本信息，暂不涉及字幕提取。

1. 元资料提取代码

import yt_dlp
import json

url = _items[0]["json"]["url"]

ydl_opts = {
    'quiet': True,
    'no_warnings': True,
    'skip_download': True,
}

try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
    result = {
        'json': {
            'success': True,
            'video_id': info.get('id'),
            'title': info.get('title'),
            'description': info.get('description', ''),
            'duration': info.get('duration'),
            'duration_string': info.get('duration_string'),
            'view_count': info.get('view_count', 0),
            'like_count': info.get('like_count', 0),
            'comment_count': info.get('comment_count', 0),
            'channel': info.get('channel'),
            'channel_id': info.get('channel_id'),
            'channel_url': info.get('channel_url'),
            'upload_date': info.get('upload_date'),
        }
    }
except Exception as e:
    result = {
        'json': {
            'success': False,
            'error': str(e)
        }
    }

return result

运行这段代码后，你就能把视频的标题、时长、观看次数、频道信息等关键元数据全部提取出来，为后续抓取字幕和 AI 分析打好基础。

# n8n 抓取 YouTube 视频元数据，秒变 AI 对话应用

想从 YouTube 链接里提取标题、时长、观看数、描述等元信息，又不想把视频文件下载到本地？下面这套 n8n 方案能帮你搞定，并且还能把抓取逻辑包装成一个普通人也能用的 AI 对话小应用。

先来看一段负责整理返回数据的 Python 片段，它把缩略图、标签、分类、链接、语言、年龄限制等字段放进字典；如果抓取出错，会统一返回失败标识、错误信息和目标网址。

```python
'thumbnail': info.get('thumbnail'),

'tags': info.get('tags', []),

'categories': info.get('categories', []),

'url': url,

# 额外有用信息

'webpage_url': info.get('webpage_url'),

'language': info.get('language'),

'age_limit': info.get('age_limit', 0),

}

}

return result

except Exception as e:

error_result = {

'json': {

'success': False,

'error': str(e),

'url': url

}

}

return error_result
```

## 2、代码逻辑拆解

yt-dlp 的运行选项设置如下：

- `quiet=True`：不打印调试信息  
- `no_warnings=True`：不抛出警告提示  
- `skip_download=True`：最关键的一项。它告诉 yt-dlp：“我只需要元数据，不需要把视频存到本地。”

接着调用提取接口：

```python
info = ydl.extract_info(url, download=False)
```

`download=False` 再次确认不下载，形成双重保险，确保只读取元数据，视频本身不会落地。

## 3、测试返回示例

运行节点后，得到的结构化数据长这样：

```json
[
  {
    "success": true,
    "video_id": "67BVIScAlbs",
    "title": "n8n 2.0 is Here (What You Need to Know)",
    "description": "Full courses + unlimited support: https://www.skool.com/ai-automation-society-plus/about\nAll my FREE resources: https://www.skool.com/ai-automation-society/about\n14 day FREE n8n trial: https://n8n.partnerlinks.io/22crlu8afq5r\nCode NATEHERK to Self-Host n8n for 10% off (annual plan): http://hostinger.com/nateherk\n\nI just walked through everything new in n8n version 2.0. This update brings a refreshed UI, smoother animations, and a few behavior changes that make building automations feel more intuitive. \n\nIn the video, I highlight the biggest improvements, show how they affect your workflows, and share what you should expect as you transition to the new version. If you want a quick overview of what’s changing and why it matters, this breakdown will get you up to speed.\n\nSponsorship Inquiries:\n📧 sponsorships@nateherk.com\n\nTIMESTAMPS \n00:00 UI/UX Improvements\n01:58 Side by Side Comparison\n03:45 What Else is Coming\n04:50 Behavior Change: Subworkflow Data\n08:30 2 Extra Features to Highlight\n09:56 v2 Migration\n10:31 Self Hosted v2\n10:50 Want to Master AI Automations?",
    "duration": 668,
    "duration_string": "11:08",
    "view_count": 83586,
    "like_count": 2023,
    "comment_count": 124,
    "channel": "Nate Herk | AI Automation",
    "channel_id": "UC2ojq-nuP8ceeHqiroeKhBA",
    "channel_url": "https://www.youtube.com/watch?v=67BVIScAlbs",
    "upload_date": "20251208",
    "thumbnail": "https://i.ytimg.com/vi_webp/67BVIScAlbs/maxresdefault.webp",
    "tags": [],
    "categories": [
      "Film & Animation"
    ],
    "url": "https://www.youtube.com/watch?v=67BVIScAlbs",
    "webpage_url": "https://www.youtube.com/watch?v=67BVIScAlbs",
    "language": "en-US",
    "age_limit": 0
  }
]
```

## 四）把代码封装成 AI 工具

之前的实验里，网址是写死在节点里的。在实际生产环境中，这显然不合适。

真正需要的是：URL 能够动态传入，根据不同需求灵活处理。这时候就要用到 n8n 的另一项强大功能——AI Agent。

第一步：定义工具输入架构。这一步必不可少，相当于告诉 AI Agent：“调用这个工具需要哪些参数”。在 Code 节点的设置里，找到“指定输入架构”（Specify Input Schema），填入相应内容。`description` 字段非常关键，AI 会依据它判断什么时候应该触发该工具。

第二步：在代码里拿到传来的参数，只需一行：

```python
url = _query.get('url')
```

这里的 `_query` 是 n8n 往代码执行环境中注入的专用对象。

第三步：自然语言对话示例。配置完成后，你可以直接用日常语言和它交流：

- 帮我把 `https://www.youtube.com/watch?v=67BVIScAlbs` 这条视频的完整字幕文案导出  
- `https://www.youtube.com/watch?v=67BVIScAlbs` 这段视频大概在讲什么？

AI Agent 带来的便利就在这里：不必背诵参数模板，不必手动触发，用普通话直接表达诉求就行。

## 三、Chat Hub：把工作流变成 AI 应用

这就是开头展示的对话界面。

### 一）Chat Hub 是什么？

Chat Hub 是 n8n 2.1 里新推出的模块，专门攻克一个真实世界中的难题。

从前，要试聊天功能只能待在工作流编辑器里，聊天页面没法直接发给别人。

情况已变。你可以把已经搭建好的流程包装成像 GPTs 一样的独立程序，再分享出去。

用户只需要在聊天界面里开口，就能启动你的流程。关键是：后台逻辑对他们不可见，配置他们也动不了，而且完全零技术门槛。

这代表着什么？你的自动化流程不再被困在 n8n 内部，而是化身为随时待命的 AI 助理。

官方博客还透露，后续会推出“仅聊天”权限。届时用户只能拿来用，无权改动，使用门槛更低，安全性也更有保障。

### 二）Chat Hub 配置步骤

1、开启聊天功能

进入“When chat message received”节点的参数设置页面，找到“Make Available in n8n Chat”开关，把它拨到开启状态（变为绿色）。

2、设置 Agent 名称与描述

Agent Name（必填）：

```
YouTube Content Assistant
```

Agent Description（建议填写）：

```
Extract YouTube video transcripts, get video info, and analyze comments. Just paste a URL and ask!
```

3、发布工作流

全部设置好之后，记得点击页面右上角的“Publish”按钮发布工作流，这样聊天功能才会真正启用。

### 写在最后

n8n 2.0 推出的代码节点与任务执行器，给自动化流程打开了一扇全新的大门。

这意味着我们不再受制于内置模块和现成接口，可以自由驱动 Python 生态中的各种库和工具。

开头阶段设置起来可能有点麻烦，出现一些问题也很正常。不过一旦学会用 `_query` 传参，弄懂任务执行器的运作逻辑，你手里就握着一件威力巨大的工具。

有了 Chat Hub，整个方案的价值直接翻倍。

从前，你搭建的流程只能自用；今天，它能变成一个独立程序，分享给团队成员、朋友，乃至客户。

要是设置过程中卡住了，随时在评论区留言，我来帮你。