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