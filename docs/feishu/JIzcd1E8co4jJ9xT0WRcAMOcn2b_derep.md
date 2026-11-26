# 两小时上手：用 AI 做个视频分析助手

各位好，我是XXX。前几天在天津分享了一场 AI 编程主题的现场演讲，内容不少是最近一线实践后总结的“Vibe 编程”易踩坑点。最近我和大鹏一起参加阿里云的比赛，顺手开发了一款视频分析工具，把开发过程和体会记录下来，供大家参考。

# 一、AI 编程的六大核心能力

提示词如今已是新时代的编程语言，这一点毋庸置疑。

AI 生成代码速度很快，但如果随便堆在一起，就是一盘散沙。模块怎么拆分、流程如何梳理、质量如何把控、日后如何维护，这些都离不开人工介入。

所以在 AI 时代，依然需要有人扮演架构师，亲自操盘。

第三点是挖掘真实需求，这件事并不容易。

比如用户说想要“更快的马”，其实他想要的是“更快到达目的地”。听懂人话背后的真实诉求，比教会 AI 听指令更重要。

技术门槛越来越低，功能实现的门槛虽然降低了，但又丑又难用的东西，没人愿意碰。

审美能力，也就是 UI/UX，是产品的门面，用户的第一印象决定是否继续使用。

流量启动星球里已有很多做流量的文章，建议多看精华，打造个人 IP。

接下来，我会通过视频分析工具的具体开发，演示一下 AI 编程的实操过程。

人机协作这件事，其实是最容易通过实践培养的，关键在于分清哪些活该人来干，哪些交给 AI。

# 二、搭建视频分析工具的开发环境

日常中常遇到这种情况：收藏夹里视频越积越多，真正回头复盘的却寥寥无几。尤其是长视频，想精准提取核心观点和关键节点非常费时费力，常常看一半就漏掉了重要信息。赶时间或查资料时，这种低效确实令人抓狂。

为了解决这个问题，我急需一款能快速总结视频、自动打章节标记的工具，帮我高效抓取重点。

本次实战采用通义灵码 IDE，配合 Qwen3-Coder 模型，从零开始完成开发并上线一款视频处理工具。

实际效率怎么样？看演示：

![](img/5e9afdc1104839cbf6c45b6bc3d3c002.png)

[d0b1ba9372e7675ac9fa495430bdd14e.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/H61SbEt5NoNIsWxu3r2cnLX9naf)

想获取通义灵码 IDE，前往官网：https://lingma.aliyun.com/download

![](img/b6cc32565b55b4d15fe56a41128f0127.png)

提交体验申请并填写问卷后，即可拿到下载链接。

安装完成并打开软件后，默认已选中 Qwen3-Coder 模型。

![](img/c60e43438886b6445beaecc55cd36994.png)

# 三、实战开发全过程

## 一）先确认需求能否实现

在正式敲代码之前，先跟 AI 把要做的东西讲清楚，确保它彻底理解需求，并评估一下技术可行性。需求理解到位与否，直接决定后续开发能否成功。

```
我有一批视频，我想知道视频的主要内容，或者基于视频内容，回答我的提问。

开发一个Web应用，我可以输入单个视频或者多个视频链接，提交视频链接，经过后台服务处理之后，快速获取该视频的智能摘要，并能通过自然语言问答的方式，深入挖掘视频内的特定信息。

你看一下我想要做的功能，你觉得不合理的地方，可以指出来，如果完全理解了，你复述一遍我的需求功能。
```

看 AI 的回复，Qwen3-Coder 确实完全理解了我的需求，也给出了技术方案的可行性评估。

![](img/2052e5688f356ef2298382d1fabf1941.png)

AI 的回答里提到了阿里云百炼平台支持视频理解功能。为了验证这个信息，我去百炼大模型平台看了使用文档，文档里确实有视频理解相关内容，说明 AI 给的方案是准的。

![](img/c362831eef0cc3b4dfddc0847daf678f.png)

确认了大模型能提供能力支持之后，接下来还需要一个简单的框架，把大模型返回的数据展示到页面上。

```
你刚才提到了用 Python 作为后端服务，但是我希望提供一个前端页面，允许用户提交一个或多个视频链接，并输入想要获取的信息或问题。如果后端使用 Python 开发，处理视频内容，有没有轻量化的 Python 框架，我希望整体框架轻量化，能够快速开发和部署，快速完成我的需求功能。
```

Qwen3-Coder 建议先用 Flask 框架上手，把完整的 Web 应用搭起来。

![](img/5970409b0605cbdb0c9297924dccc599.png)

现在需求和技术栈都清楚了。

## 二）敲定技术实现方案

需求沟通清楚之后，不用着急写代码。先让 AI 出技术方案，方案是后续写代码的重要依据。

```
你理解的非常好。基于你的理解，你帮我设计一个具体的技术实现方案，并将该方案详细写入到当前目录下的 plan.md文件中
```

等 AI 把方案写出来，自己过一遍，认可的话就可以开码了。我看了一下生成的方案，写得挺详细。

![](img/5457e1d181b766bf68e4621a3a24ff8b.png)

[plan.md](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RB6obdJiNocNG9xQXl5c2J2fn3g)

方案还贴心地把任务拆成了不同阶段，我觉得这一点特别好，避免一次性写太多造成混乱。

![](img/828d3921a049f3a2d6d786c101e760c6.png)

### 1、完成阶段一功能

#### 1）先搞定基础功能

```
基于你的实现方案 plan.md，我们先专注于实现第一阶段中的核心基础架构：即搭建一个基于 Flask 的 Web 框架和用户界面。这个基础框架将能够接收用户输入，并返回一个模拟数据，以此验证整个请求和响应流程是否通畅。在我测试确认无误后，我们再继续实现后续复杂功能。
```

现在，AI 生成了 Python 代码。如果你之前没接触过 Python，需要先安装 Python 相关的环境。

```
我是 Python 新人，我希望寻找一些工具来快速配置 Python 开发环境和运行代码。请推荐一些适合初学者的软件。

最好能满足以下特点：
1.提供图形化界面​（非命令行操作），方便直观地管理环境和项目；
2.集成度高​，能简化安装和依赖管理的流程；
3.适合新手快速上手​，能轻松编写和调试代码。

请主要推荐这样的可视化工具，并简要说明它们的核心优势。
```

配置 Python 环境的工具：

![](img/b3cdc12ba6a70fa38ce5ee179197e050.png)

运行 Python 代码的工具：

![](img/b5a33a72b62de3e97e5c9fa76bc10e83.png)

AI 建议用 Anaconda 加 PyCharm 这套组合。Anaconda 自带很多常用库，可以理解为别人已经写好、可以直接用的功能，开箱即用，能省掉 80% 的环境配置时间。

访问 Anaconda 官网：https://www.anaconda.com/download

![](img/b2307ef1030fa7c67cf7800dd25cb1e4.png)

下载安装成功之后，默认 Python 环境就配置好了，可以看到已经安装了很多常用库，能满足大部分需求场景。

![](img/11975b0dce3cd7f02478af77a5eccce6.png)

为了快速运行 Python，下载 PyCharm 这款 IDE，适合新手，社区版免费且功能足够。它提供了智能代码补全、错误检测等功能，对初学者很友好。

访问 PyCharm 官网：https://www.jetbrains.com/pycharm/download

![](img/27130e17862d352fe8523eba2e698a3e.png)

配置好 Python 环境，安装好 PyCharm 之后，就可以运行代码了。在 PyCharm 中打开文件，在 Python 文件中右键选择运行，即可快速运行 Python 代码。

![](img/b7b3226084e1b204aeda6e47b28cee49.png)

启动成功之后，会提示你打开一个浏览器页面。

![](img/05eeadeddade0568caa83c670c00bc40.png)

输入一个链接，能够正常显示分析结果（当前返回的都是假数据，在 Python 中固定写好的数据），测试没有报错，说明整个前后端服务链路是没问题的。现在还没开始接入大模型服务，只是让 AI 完成了基础框架代码。接下来就可以开始开发核心功能了。

#### 2）接入大模型处理视频

基本流程跑通之后，就可以开始增加大模型处理功能了。

为了提升响应速度和用户体验，大模型会用流式输出模式，把计算过程中的中间结果实时返回给用户，大幅减少用户等待的焦虑感，并有效避免因生成时间过长而导致的请求超时问题。

```
非常好，我测试基础功能没问题。可以继续实现第一阶段的其他功能，集成阿里云百炼平台 API 和实现流式结果返回。
如果你不太清楚如何调用 API，可以参考这个文档：https://bailian.console.aliyun.com/?tab=doc#/doc/?type=model&amp;url=2845871
```

![](img/d6767988f623d99d8d7a040f376f6e23.png)

如果没有配置真实的 API 密钥，默认情况下，返回了模拟数据。

![](img/4e01fb1a481210f373cbb7c3c0403284.png)

注册阿里云账号并开通百炼平台服务，网址是：https://bailian.console.aliyun.com

新建一个密钥。

![](img/e915c76e8ec11b39d7746f0bb4b39027.png)

选择账号，填写描述信息，确定即可。

![](img/56d5748e1cf7addfcfa89d2ed91838eb.png)

**注意：** 创建的 API KEY，只要不删除，默认是长期有效的，一定要保管好，发现异常之后，及时删除。

将新建的密钥，填写到代码配置中，除了 API KEY 这个关键参数之外，还可以设置使用哪个大模型。

阿里云百炼平台有很多大模型可以使用，当前 qwen-vl-max、qwen-vl-plus 模型已支持上下文缓存。如果请求被系统判定命中缓存，会减少 token 费用，cached_token 单价为 input_token 单价的 40%。

![](img/1a5f1907ef73c05d34b8fda449850f77.png)

配置好 API 密钥之后，在页面上输入一个视频链接，效果如图所示：

![](img/d6c544286047877aa31faf71524b0a49.png)

[5c5d748310cb2dce4581eda8dcab7f83.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/KfkjbULCNo4M0GxudaycouRinAf)

#### 3）用 Git 管理代码

整个开发过程中是分阶段进行的，代码会比较多。考虑到后面我们还要增加新功能，为了避免新的改动影响之前的代码，建议用 git 管理代码。

不了解 git 也没关系，可以理解为给代码的每次重要改动拍快照，有了快照，就可以快速回退到之前的任意版本。

使用 git 也很简单，只需用自然语言描述清楚就行。

```
请用 Git 工具协助我管理代码，检测当前计算机是否已安装 Git，若未检测到 Git，请自动帮我安装，安装成功之后，自动提交代码。
```

![](img/174c7efde3f930c470e0d5a46f3e683b.png)

自动帮我完成了一次代码提交。在哪里可以看到提交记录呢？

![](img/b579c79694be775dcf560af0b44e6f33.png)

点击左边第 3 个图标，就能看到所有的提交记录了。

### 2、开发阶段二功能

第一阶段，主要完成了单个视频的处理，希望在此基础上，能批量处理多条视频。

```
非常棒，第一阶段的基础功能已通过测试，运行稳定。开始第二阶段开发，核心任务如下：
1.批量处理​：增加批量视频链接处理功能，支持用户同时提交多个链接。
2.界面优化​：优化前端页面布局与交互，使其更加美观、专业且用户友好。

请基于现有代码架构进行上述迭代开发。
```

![](img/b7ce001323d7d8a3a13c3fab1c3b29b8.png)

测试一下功能是否正常可用。打开页面，输入 2 个视频链接，看看效果怎么样。

![](img/4a2bef3a36309bc75833685a53eb0b36.png)

输入想了解的问题，快速理解视频内容，回答问题。

至此，整个工具的核心流程就开发完了。在本地启动 Python 服务，就可以正常使用了。

## 四）部署上线

在本地使用的时候，每次都需要启动服务，比较麻烦。服务器可以理解为 7*24 不关机的电脑，部署到服务器上，就不用重复启动服务了。

一般而言，生产环境用的代码，会比本地开发环境性能好一些。

让 AI 来告诉我们如何快速部署到服务器上。

```
作为 Python 新手，我希望将开发好的 Flask Web 应用部署到线上服务器，并能够通过外网访问。

请推荐一个适合新手的、提供可视化操作界面的部署平台或工具，目标是尽可能简化配置流程​，避免复杂的命令行操作。同时，请简要说明基本的部署步骤和注意事项。
```

![](img/2f4dc76b137fd0681abd158105daf8fa.png)

在回答中提到了宝塔面板，该怎么配置使用呢，告诉 AI 你的服务器系统，不同的服务器系统，操作会有一些差异。

```
我的服务器操作系统是 CentOS 8。我需要一份详细、分步骤的指南，用于安装宝塔面板。请确保所有命令和步骤都明确针对 CentOS 8 系统。
```

很清晰的给我列举出了详细的步骤。

![](img/7ba4b667159b44c148c0a3785cb8dd63.png)

回答很长很细致，总结了 14 个步骤。

![](img/a45223b1f8816a6f9cbf15040e0a4bf2.png)

我按照详细步骤，在服务器上安装了宝塔面板，接下来就该配置项目环境了。

选择 Python 项目，之前没有配置过，添加一个新项目。

![](img/980e9d5861cf3018c777f4085b88451c.png)

将项目文件上传到网站目录下，填写相关配置。上传文件，我用到了 WindTerm 这款软件，可视化操作，将文件上传到服务器很方便。

![](img/701de6641127de3f5ec5384854a45072.png)

AI 在回答里面，结合当前项目，已经给出了这些配置要如何填写，对照着填写就行。

![](img/184836e4ede9d375a9f5542edc985c9f.png)

默认是未启动，启动成功，就可以通过服务器 IP + 端口号访问了。如果有自己的域名，也可以通过域名来访问。

# 五、源码

整个过程，在 AI 工具的辅助下，从沟通需求，到最终部署上线，花费了 2 个小时，完成了一款符合自己要求的工具，还是挺方便的。

在开发过程中，国产编程模型 Qwen3-Coder ，代码生成的速度还是很流畅的，编程工作效率大幅提升。

个人感觉，国产编程大模型已从追赶者转向定义者，下一阶段竞争焦点在于垂直场景的深度优化。

源码放到这里，感兴趣的朋友可以再优化：

Python 处理视频：

聊聊前端页面

```
from flask import Flask, render_template, request, jsonify, Response
import os
import json
import time
import re
import threading
import queue
from typing import Optional
import dashscope
from dashscope import MultiModalConversation

# 创建必要的目录
template_dir = &#x27;templates&#x27;
static_dir = &#x27;static&#x27;

if not os.path.exists(template_dir):
    os.makedirs(template_dir)

if not os.path.exists(static_dir):
    os.makedirs(static_dir)

app = Flask(
    __name__, template_folder=template_dir, static_folder=static_dir
)

# 设置阿里云API密钥
dashscope.api_key = &quot;&quot;

def _format_sse(event_type: str, data, video_url: Optional[str] = None):
    payload = {&quot;type&quot;: event_type, &quot;data&quot;: data}
    if video_url is not None:
        payload[&quot;video_url&quot;] = video_url
    return f&quot;data: {json.dumps(payload, ensure_ascii=False)}\n\n&quot;

def generate_video_analysis_stream(video_urls, question=None, max_workers: int = 3):
    &quot;&quot;&quot;
    并发流式处理多个视频：
    - 为每个视频并发请求模型接口，逐块发送 `api_response` 事件
    - 每个事件包含 `video_url` 以便前端分组展示
    - 额外发送 `start_video` 与 `end_video` 事件标注边界
    &quot;&quot;&quot;

    # 未配置 API Key
    if not getattr(dashscope, &quot;api_key&quot;, None):
        yield _format_sse(&quot;error&quot;, &quot;未配置 API Key，请设置环境变量 DASHSCOPE_API_KEY&quot;)
        return

    event_queue = queue.Queue()
    # 限制最大并发
    semaphore = threading.Semaphore(max_workers if max_workers &gt; 0 else 1)

    def worker(video_url: str):
        nonlocal question
        with semaphore:
            # 标记开始
            event_queue.put((&quot;start_video&quot;, video_url, &quot;开始分析&quot;))
            try:
                messages = [
                    {
                        &quot;role&quot;: &quot;user&quot;,
                        &quot;content&quot;: [
                            {&quot;video&quot;: video_url},
                            {
                                &quot;text&quot;: (
                                    question
                                    if question
                                    else &quot;请用中文直接解析该视频内容，输出 Markdown，总结摘要、关键物体、场景与关键片段。&quot;
                                )
                            },
                        ],
                    }
                ]

                responses = MultiModalConversation.call(
                    model=&quot;qwen-vl-plus&quot;,
                    messages=messages,
                    stream=True,
                    incremental_output=True,
                )

                for response in responses:
                    if (
                        response.output.choices
                        and response.output.choices[0].message.content
                    ):
                        content = response.output.choices[0].message.content
                        if isinstance(content, list):
                            for item in content:
                                if isinstance(item, dict) and &quot;text&quot; in item:
                                    chunk = str(item[&quot;text&quot;])  # 规范为字符串
                                    event_queue.put((&quot;api_response&quot;, video_url, chunk))
                        else:
                            chunk = str(content)
                            event_queue.put((&quot;api_response&quot;, video_url, chunk))

                event_queue.put((&quot;end_video&quot;, video_url, &quot;分析完成&quot;))
            except Exception as e:
                event_queue.put((&quot;error&quot;, video_url, f&quot;发生错误：{str(e)}&quot;))
                event_queue.put((&quot;end_video&quot;, video_url, &quot;分析结束（异常）&quot;))

    # 启动线程
    threads = []
    for url in video_urls:
        t = threading.Thread(target=worker, args=(url,), daemon=True)
        t.start()
        threads.append(t)

    completed = 0
    total = len(video_urls)
    # 主循环：转发队列事件为 SSE
    while completed &lt; total:
        event_type, video_url, content = event_queue.get()
        if event_type == &quot;end_video&quot;:
            completed += 1
        yield _format_sse(event_type, content, video_url)

    # 所有视频完成
    yield _format_sse(&quot;all_complete&quot;, &quot;全部视频处理完成&quot;, None)

@app.route(&#x27;/&#x27;)
def index():
    return render_template(&#x27;index.html&#x27;)

@app.route(&#x27;/stream_analyze&#x27;, methods=[&#x27;POST&#x27;])
def stream_analyze():
    &quot;&quot;&quot;
    流式处理视频分析请求
    &quot;&quot;&quot;
    try:
        data = request.get_json()
        video_urls = data.get(&#x27;video_urls&#x27;, [])
        question = data.get(&#x27;question&#x27;, None)

        if not video_urls:
            def error_generator():
                yield f&quot;data: {json.dumps({&#x27;type&#x27;: &#x27;error&#x27;, &#x27;data&#x27;: &#x27;请提供至少一个视频链接&#x27;})}\n\n&quot;

            return Response(error_generator(), mimetype=&#x27;text/event-stream&#x27;)

        # 验证URL格式
        for url in video_urls:
            if not url.startswith((&#x27;http://&#x27;, &#x27;https://&#x27;)):
                def error_generator():
                    yield f&quot;data: {json.dumps({&#x27;type&#x27;: &#x27;error&#x27;, &#x27;data&#x27;: f&#x27;无效的视频链接: {url}&#x27;})}\n\n&quot;

                return Response(error_generator(), mimetype=&#x27;text/event-stream&#x27;)

        # 返回流式响应
        return Response(
            generate_video_analysis_stream(video_urls, question),
            mimetype=&#x27;text/event-stream&#x27;,
            headers={
                &#x27;Cache-Control&#x27;: &#x27;no-cache&#x27;,
                &#x27;Connection&#x27;: &#x27;keep-alive&#x27;
            }
        )

    except Exception as e:
        def error_generator():
            yield f&quot;data: {json.dumps({&#x27;type&#x27;: &#x27;error&#x27;, &#x27;data&#x27;: str(e)})}\n\n&quot;

        return Response(error_generator(), mimetype=&#x27;text/event-stream&#x27;)

if __name__ == &#x27;__main__&#x27;:
    app.run(debug=True, threaded=True, host=&#x27;0.0.0.0&#x27;, port=5000)

```
前端页面是用户在屏幕上直接看到并能与之交互的界面部分。它把复杂的代码转化为可见的布局、色彩与交互，是产品与用户之间最直接的连接点，也决定了用户的第一印象。

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;视频分析工具&lt;/title&gt;
    &lt;style&gt;
        body {
            font-family: &#x27;Segoe UI&#x27;, Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            max-width: 1200px;
            position: relative;
        }
        .layout {
            display: grid;
            grid-template-columns: 380px 1fr;
            gap: 24px;
            align-items: start;
        }
        @media (max-width: 980px) {
            .layout { grid-template-columns: 1fr; }
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }
        input[type=&quot;url&quot;], textarea {
            width: 100%;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            box-sizing: border-box;
        }
        textarea {
            height: 100px;
            resize: vertical;
        }
        .button-group {
            display: flex;
            gap: 10px;
            margin-top: 20px;
        }
        button {
            background-color: #4CAF50;
            color: white;
            padding: 12px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            flex: 1;
        }
        button:hover {
            background-color: #45a049;
        }
        button:disabled {
            background-color: #cccccc;
            cursor: not-allowed;
        }
        .stream-btn {
            background-color: #2196F3;
        }
        .stream-btn:hover {
            background-color: #0b7dda;
        }
        .result {
            margin-top: 20px;
            padding: 15px;
            border-radius: 5px;
            display: none;
        }
        .result.success {
            background-color: #dff0d8;
            border: 1px solid #d6e9c6;
            color: #3c763d;
        }
        .result.error {
            background-color: #f2dede;
            border: 1px solid #ebccd1;
            color: #a94442;
        }
        .loading {
            position: absolute;
            inset: 0;
            display: none;
            align-items: center;
            justify-content: center;
            flex-direction: column;
            text-align: center;
            gap: 8px;
            background: rgba(255,255,255,0.6);
            z-index: 10;
        }
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #3498db;
            border-radius: 50%;
            width: 30px;
            height: 30px;
            animation: spin 2s linear infinite;
            margin: 0 auto;
        }
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        .video-result {
            border: 1px solid #ddd;
            border-radius: 5px;
            padding: 15px;
            margin-bottom: 15px;
            background-color: #fafafa;
        }
        .video-url {
            font-weight: bold;
            color: #337ab7;
            margin-bottom: 10px;
        }
        .video-info {
            margin-top: 10px;
        }
        .video-info h3 {
            color: #333;
            border-bottom: 1px solid #eee;
            padding-bottom: 5px;
            margin-top: 15px;
        }
        .video-info ul {
            padding-left: 20px;
        }
        .video-info li {
            margin-bottom: 5px;
        }
        .question-answer {
            background-color: #e8f5e9;
            padding: 10px;
            border-radius: 5px;
            margin-top: 10px;
        }
        .stream-container {
            border: 1px solid #ddd;
            border-radius: 5px;
            padding: 15px;
            margin-top: 20px;
            background-color: #f9f9f9;
            height: 60vh; 
            overflow: auto;
            display: block; 
            position: relative;
        }
        .cards-grid {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 20px;
        }
        @media (max-width: 980px) {
            .cards-grid { grid-template-columns: 1fr; }
        }
        /* 只有一个卡片时自适应为单列，卡片更宽 */
        .cards-grid.single { grid-template-columns: 1fr; }
        .video-card {
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            padding: 12px 12px 8px 12px;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04);
            display: flex;
            flex-direction: column;
            min-height: 160px;
            position: relative; /* 以便放置右上角悬浮按钮 */
        }
        .card-header {
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 8px;
        }
        .card-title { font-size: 13px; font-weight: 600; flex: 1 1 auto; min-width: 0; }
        .card-title a { color: #2563eb; text-decoration: none; word-break: break-all; }
        .card-title a:hover { text-decoration: underline; }
        .header-actions { display: none; }
        .copy-btn { position: absolute; top: 8px; right: 8px; width: 28px; height: 28px; border-radius: 6px; border: 1px solid #c7d2fe; background: #eef2ff; color: #3730a3; display: inline-flex; align-items: center; justify-content: center; cursor: pointer; transition: background .15s ease, border-color .15s ease; }
        .copy-btn:hover { background: #e0e7ff; border-color: #a5b4fc; }
        .copy-btn:active { background: #c7d2fe; }
        .copy-btn svg { width: 14px; height: 14px; }
        .copy-btn[data-tooltip] { position: absolute; }
        .copy-btn[data-tooltip]::after { content: attr(data-tooltip); position: absolute; top: -34px; right: 0; background: #111827; color: #fff; font-size: 12px; padding: 4px 8px; border-radius: 6px; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1); opacity: 0; transform: translateY(4px); transition: all .15s ease; pointer-events: none; white-space: nowrap; }
        .copy-btn:hover::after { opacity: 1; transform: translateY(0); }
        .status-badge {
            font-size: 12px;
            padding: 2px 8px;
            border-radius: 999px;
            border: 1px solid #e5e7eb;
            color: #374151;
            background: #f9fafb;
            white-space: nowrap;
        }
        .status-running { color: #1d4ed8; background: #dbeafe; border-color: #bfdbfe; }
        .status-done { color: #065f46; background: #d1fae5; border-color: #a7f3d0; }
        .status-error { color: #991b1b; background: #fee2e2; border-color: #fecaca; }
        .card-content {
            flex: 1;
            overflow: auto;
            padding-top: 4px;
            border-top: 1px dashed #e5e7eb;
        }
        .stream-line {
            margin-bottom: 10px;
            padding: 5px;
            border-radius: 3px;
            animation: fadeIn 0.3s;
        }
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        .stream-start { color: #666; font-style: italic; }
        .stream-progress { color: #31708f; background-color: #d9edf7; }
        .stream-question { font-weight: bold; color: #333; border-bottom: 1px dashed #ccc; }
        .stream-answer { color: #3c763d; background-color: #dff0d8; }
        .stream-detail { color: #333; padding-left: 15px; }
        .stream-summary { font-weight: bold; color: #333; border-bottom: 1px dashed #ccc; }
        .stream-objects { color: #3c763d; background-color: #dff0d8; }
        .stream-scenes { color: #8a6d3b; background-color: #fcf8e3; }
        .stream-key_moments { color: #a94442; background-color: #f2dede; }
        .stream-complete { color: #3c763d; font-weight: bold; }
        .stream-end { color: #3c763d; font-weight: bold; text-align: center; background-color: #dff0d8; }
        .stream-error { color: #a94442; background-color: #f2dede; }
        .stream-warning { color: #8a6d3b; background-color: #fcf8e3; font-weight: bold; }
        .stream-info { color: #31708f; background-color: #d9edf7; }
        .stream-api_response { color: #333; }
        .toast { position: absolute; top: 12px; left: 50%; transform: translate(-50%, -8px); background: #111827; color: #fff; padding: 10px 14px; border-radius: 8px; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1); opacity: 0; transition: all .2s ease; pointer-events: none; z-index: 100; }
        .toast.show { opacity: 1; transform: translate(-50%, 0); }
    &lt;/style&gt;
    &lt;!-- Markdown 解析与 XSS 清理 --&gt;
    &lt;script src=&quot;https://cdn.jsdelivr.net/npm/marked/marked.min.js&quot;&gt;&lt;/script&gt;
    &lt;script src=&quot;https://cdn.jsdelivr.net/npm/dompurify@3.0.8/dist/purify.min.js&quot;&gt;&lt;/script&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;container&quot;&gt;
        &lt;h1&gt;视频分析工具&lt;/h1&gt;
        &lt;div class=&quot;layout&quot;&gt;
            &lt;div class=&quot;left-panel&quot;&gt;
                &lt;form id=&quot;analysisForm&quot;&gt;
                    &lt;div class=&quot;form-group&quot;&gt;
                        &lt;label for=&quot;video_urls&quot;&gt;视频链接（每行一个）:&lt;/label&gt;
                        &lt;textarea id=&quot;video_urls&quot; name=&quot;video_urls&quot; placeholder=&quot;请输入视频链接，每行一个，例如：
https://example.com/video1.mp4
https://example.com/video2.mp4&quot; required style=&quot;height: 350px;&quot;&gt;&lt;/textarea&gt;
                    &lt;/div&gt;
                    &lt;div class=&quot;form-group&quot;&gt;
                        &lt;label for=&quot;question&quot;&gt;问题（可选）:&lt;/label&gt;
                        &lt;textarea id=&quot;question&quot; name=&quot;question&quot; placeholder=&quot;您可以在这里输入关于视频内容的问题...&quot;&gt;&lt;/textarea&gt;
                    &lt;/div&gt;
                    &lt;div class=&quot;button-group&quot;&gt;
                        &lt;button type=&quot;button&quot; id=&quot;streamBtn&quot; class=&quot;stream-btn&quot;&gt;分析视频&lt;/button&gt;
                    &lt;/div&gt;
                &lt;/form&gt;
            &lt;/div&gt;
            &lt;div class=&quot;right-panel&quot;&gt;
                &lt;div class=&quot;stream-container&quot; id=&quot;streamContainer&quot;&gt;
                    &lt;h3&gt;实时分析过程&lt;/h3&gt;
                    &lt;div id=&quot;streamContent&quot; class=&quot;cards-grid&quot;&gt;&lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;result&quot; id=&quot;result&quot;&gt;&lt;/div&gt;
            &lt;/div&gt;
        &lt;/div&gt;
        &lt;div class=&quot;toast&quot; id=&quot;toast&quot;&gt;&lt;/div&gt;
    &lt;/div&gt;

    &lt;script&gt;
        // 流式分析
        document.getElementById(&#x27;streamBtn&#x27;).addEventListener(&#x27;click&#x27;, function(e) {
            e.preventDefault();
            
            const videoUrlsText = document.getElementById(&#x27;video_urls&#x27;).value;
            const question = document.getElementById(&#x27;question&#x27;).value;
            const streamBtn = document.getElementById(&#x27;streamBtn&#x27;);
            const resultDiv = document.getElementById(&#x27;result&#x27;);
            const streamContainer = document.getElementById(&#x27;streamContainer&#x27;);
            const streamContent = document.getElementById(&#x27;streamContent&#x27;);
            const toast = document.getElementById(&#x27;toast&#x27;);
            
            // 解析视频链接
            const videoUrls = videoUrlsText.split(&#x27;\n&#x27;)
                .map(url =&gt; url.trim())
                .filter(url =&gt; url.length &gt; 0);
            
            if (videoUrls.length === 0) {
                alert(&#x27;请至少输入一个视频链接&#x27;);
                return;
            }
            
            // 显示流式容器
            streamBtn.disabled = true;
            // 不使用覆盖层
            resultDiv.style.display = &#x27;none&#x27;;
                streamContainer.style.display = &#x27;block&#x27;;
            streamContent.innerHTML = &#x27;&#x27;;
            
            // 每个视频的状态与渲染上下文
            const videoState = new Map(); 

            function ensureVideoCard(videoUrl) {
                if (videoState.has(videoUrl)) return videoState.get(videoUrl);
                const card = document.createElement(&#x27;div&#x27;);
                card.className = &#x27;video-card&#x27;;

                const header = document.createElement(&#x27;div&#x27;);
                header.className = &#x27;card-header&#x27;;

                const title = document.createElement(&#x27;div&#x27;);
                title.className = &#x27;card-title&#x27;;
                const a = document.createElement(&#x27;a&#x27;);
                a.href = videoUrl;
                a.target = &#x27;_blank&#x27;;
                a.rel = &#x27;noopener noreferrer&#x27;;
                a.textContent = videoUrl;
                title.appendChild(a);

                const statusEl = document.createElement(&#x27;span&#x27;);
                statusEl.className = &#x27;status-badge status-running&#x27;;
                statusEl.textContent = &#x27;分析中&#x27;;

                const actions = document.createElement(&#x27;div&#x27;);
                actions.className = &#x27;header-actions&#x27;;
                const copyBtn = document.createElement(&#x27;button&#x27;);
                copyBtn.className = &#x27;copy-btn&#x27;;
                copyBtn.type = &#x27;button&#x27;;
                copyBtn.setAttribute(&#x27;data-tooltip&#x27;, &#x27;复制结果&#x27;);
                copyBtn.innerHTML = &#x27;&lt;svg viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot; stroke-linecap=&quot;round&quot; stroke-linejoin=&quot;round&quot;&gt;&lt;rect x=&quot;9&quot; y=&quot;9&quot; width=&quot;13&quot; height=&quot;13&quot; rx=&quot;2&quot; ry=&quot;2&quot;&gt;&lt;/rect&gt;&lt;path d=&quot;M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1&quot;/&gt;&lt;/svg&gt;&#x27;;
                copyBtn.addEventListener(&#x27;click&#x27;, async () =&gt; {
                    const state = videoState.get(videoUrl);
                    try {
                        await navigator.clipboard.writeText(state?.mdBuffer || &#x27;&#x27;);
                        showToast(&#x27;已复制到剪贴板&#x27;);
                    } catch (_) {
                        showToast(&#x27;复制失败&#x27;);
                    }
                });
                actions.appendChild(copyBtn);

                header.appendChild(title);

                const contentEl = document.createElement(&#x27;div&#x27;);
                contentEl.className = &#x27;card-content&#x27;;

                card.appendChild(header);
                card.appendChild(contentEl);
                streamContent.appendChild(card);
                // 当只有一个视频时，将网格切换为单列自适应
                const count = streamContent.querySelectorAll(&#x27;.video-card&#x27;).length;
                streamContent.classList.toggle(&#x27;single&#x27;, count === 1);

                const state = { card, statusEl, contentEl, mdBuffer: &#x27;&#x27;, flushScheduled: false };
                videoState.set(videoUrl, state);
                return state;
            }

            function setStatus(videoUrl, status, kind) {
                const state = ensureVideoCard(videoUrl);
                state.statusEl.textContent = status;
                state.statusEl.className = `status-badge ${kind}`;
            }

            function appendMarkdown(videoUrl, chunk) {
                const state = ensureVideoCard(videoUrl);
                state.mdBuffer += String(chunk);
                if (state.flushScheduled) return;
                state.flushScheduled = true;
                requestAnimationFrame(() =&gt; {
                    const html = window.marked ? marked.parse(state.mdBuffer) : state.mdBuffer;
                    state.contentEl.innerHTML = window.DOMPurify ? DOMPurify.sanitize(html) : html;
                    state.flushScheduled = false;
                });
            }

            // 创建 XMLHttpRequest 进行流式传输
            const xhr = new XMLHttpRequest();
            xhr.open(&#x27;POST&#x27;, &#x27;/stream_analyze&#x27;, true);
            xhr.setRequestHeader(&#x27;Content-Type&#x27;, &#x27;application/json&#x27;);
            xhr.responseType = &#x27;text&#x27;;
            
            let position = 0;
            // 用于缓存不完整的 SSE 片段，避免半包导致解析失败
            let sseBuffer = &#x27;&#x27;;
            // 无全局卡片，统一使用 toast 显示
            
            xhr.onreadystatechange = function() {
                if (xhr.readyState === 3) { // LOADING state
                    processStreamData(xhr.responseText.substring(position));
                    position = xhr.responseText.length;
                } else if (xhr.readyState === 4) { // DONE state
                    // 处理最后一段缓冲
                    if (position &lt; xhr.responseText.length) {
                        processStreamData(xhr.responseText.substring(position));
                        position = xhr.responseText.length;
                    }
                    if (xhr.status !== 200) {
                        addStreamMessage(&#x27;error&#x27;, &#x27;连接错误: &#x27; + xhr.status);
                    }
                    // 全部响应已结束
                    streamBtn.disabled = false;
                }
            };
            
            xhr.onerror = function() {
                addStreamMessage(&#x27;error&#x27;, &#x27;网络错误&#x27;);
                streamBtn.disabled = false;
            };
            
            // 发送请求
            xhr.send(JSON.stringify({
                video_urls: videoUrls,
                question: question
            }));
            
            function processStreamData(text) {
                if (!text) return;
                // 累加到缓冲，按空行分割为完整的 SSE 事件
                sseBuffer += text;
                const events = sseBuffer.split(&#x27;\n\n&#x27;);
                // 最后一个可能是不完整事件，保留到下次
                sseBuffer = events.pop() || &#x27;&#x27;;

                for (const line of events) {
                    if (line.startsWith(&#x27;data: &#x27;)) {
                            const payload = line.slice(6);
                            try {
                                const data = JSON.parse(payload);
                                addStreamMessage(data.type, data.data, data.video_url);
                            } catch (e) {
                                // JSON 半包会被缓冲机制避免，这里仅记录异常
                                console.error(&#x27;解析数据出错:&#x27;, e);
                            }
                        }
                }
            }
            
            // 配置 markdown 渲染
            if (window.marked) {
                marked.setOptions({
                    gfm: true,
                    breaks: true
                });
            }

            function addStreamMessage(type, content, videoUrl) {
                if (videoUrl) {
                    if (type === &#x27;start_video&#x27;) {
                        ensureVideoCard(videoUrl);
                        setStatus(videoUrl, &#x27;分析中&#x27;, &#x27;status-running&#x27;);
                        return;
                    }
                    if (type === &#x27;api_response&#x27;) {
                        appendMarkdown(videoUrl, content);
                        return;
                    }
                    if (type === &#x27;end_video&#x27;) {
                        setStatus(videoUrl, &#x27;完成&#x27;, &#x27;status-done&#x27;);
                        return;
                    }
                    if (type === &#x27;error&#x27;) {
                        setStatus(videoUrl, &#x27;错误&#x27;, &#x27;status-error&#x27;);
                        const state = ensureVideoCard(videoUrl);
                        const err = document.createElement(&#x27;div&#x27;);
                        err.className = &#x27;stream-line stream-error&#x27;;
                        err.textContent = String(content);
                        state.contentEl.appendChild(err);
                        return;
                    }
                }
                // 无 video_url 的消息，采用 toast
                if (type === &#x27;all_complete&#x27;) {
                    showToast(&#x27;全部视频处理完成&#x27;);
                    return;
                }
                if (type === &#x27;error&#x27;) {
                    showToast(String(content));
                    return;
                }
            }

            function showToast(text) {
                if (!toast) return;
                toast.textContent = text;
                toast.classList.add(&#x27;show&#x27;);
                setTimeout(() =&gt; toast.classList.remove(&#x27;show&#x27;), 2000);
            }
        });
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

第一步，整理好文件位置：把 app.py 直接丢进项目根目录，index.html 则放进 templates 文件夹里。

![](img/24e665402d6e9d0251bc4ddae4edaa46.png)

第二步，打开 app.py，填入你的 API Key，这个密钥需要去百炼平台申请。

![](img/72308b7e0c5b3850ce02d003a24c67f0.png)

# 结语：

不管是国产还是海外的 AI 编程工具，迭代速度都快得惊人，足见今年的热度。对普通人来说，最重要的就是动起来，机会永远留给行动派。
