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

2、代码原理快速拆解

先看配置项：

ydl_opts = {

    'quiet': True,          # 关闭调试输出

    'no_warnings': True,    # 屏蔽警告提示

    'skip_download': True,  # 核心参数：只抓信息，不下载视频

}

其中 skip_download 设为 True 至关重要，它明确指示 yt-dlp：只获取视频元数据，不保存视频文件。

接下来提取数据：

info = ydl.extract_info(url, download=False)

download=False 再次锁定不下载，形成双重保险，确保只读取信息不落地视频。

3、测试运行效果

点击 Execute Node 后，返回结果如下：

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

    "channel_url": "https://www.youtube.com/channel/UC2ojq-nuP8ceeHqiroeKhBA",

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

四）把代码打造成 AI 工具

之前的实验里，URL 是直接写死在 Code 节点中的。但在实际生产环境里，这种做法行不通。

真正需要的是：能够动态接收链接，并依据用户需求灵活处理。这时就要借助 n8n 另一个强大的功能——AI Agent。

1、定义工具输入参数

这一步不可或缺。你要向 AI Agent 说明：“这个工具需要哪些参数”。

打开 Code 节点设置，找到“指定输入架构”（Specify Input Schema），填入相应内容。

description 字段尤其关键，AI 会依据它来判断何时该调用这个工具。

2、在代码里接收参数

在 Code 节点内，通过 _query 获取传入的参数，即可支持来自 AI Agent 的输入。

url = _query.get('url')

就这么简单。_query 是 n8n 注入到 Code 运行环境中的特殊对象。

3、真实使用场景

这样一来，你就能用自然语言直接对话了：

提取下 https://www.youtube.com/watch?v=67BVIScAlbs 这个视频的完整字幕文案

image.png

这个视频主要讲了什么？https://www.youtube.com/watch?v=67BVIScAlbs

image.png

这就是 AI Agent 的魅力所在：无需背诵工具参数格式，也无需手动触发，只需用自然语言表达需求即可。

三、Chat Hub：让工作流秒变 AI 应用

这就是开头提到的对话界面。

一）Chat Hub 是什么？

Chat Hub 是 n8n 2.1 新增的功能，专门解决一个实际痛点。

过去，我们只能在工作流内部测试对话，无法直接把聊天界面分享给他人使用。

现在情况不同了。你可以把构建好的工作流打造成类似 GPTs 的应用，然后分享出去。

用户只需在聊天界面里直接对话，就能调用你的工作流。而且：

他们看不到背后的工作流逻辑

也无法修改你的配置

完全不需要了解任何技术细节

image.png

这意味着什么？

你的工作流不再被局限在 n8n 界面里，而是变成了一个随时可用的 AI 助手。

根据官方博客说明，后续还会推出“仅聊天”权限分配。这样一来，用户只能使用，不能修改，门槛更低，也更安全。

二）如何配置 Chat Hub

配置步骤如下：

1、开启聊天功能

在 When chat message received 节点的 Parameters 标签页中，将 Make Available in n8n Chat 开关打开（变为绿色）。

image.png

2、设置 Agent 名称与描述

Agent Name（必填）：

YouTube Content Assistant

Agent Description（建议填写）：

Extract YouTube video transcripts, get video info, and analyze comments. Just paste a URL and ask!

image.png

3、发布工作流

配置完成后，必须点击右上角的 Publish 按钮发布工作流，聊天功能才会生效。

最后想说

n8n 2.0 中的代码节点与任务运行器，真正敞开了自动化工作流的新大门。

这意味着我们不再受限于内置节点和现成 API，能够自由调用 Python 生态的全部能力。

没错，初期配置可能有些繁琐，难免会碰到一些问题。但只要你掌握 _query 参数传递方式，弄清任务运行器的运作机制，就能拥有一个强大到难以置信的工具。

而 Chat Hub 的加入，让这套体系的价值再次翻倍。

过去，你构建的工作流只能自己使用；现在，它可以变成一个独立应用，分享给团队、朋友，甚至客户。

配置过程中如果遇到任何问题，欢迎在评论区留言交流。