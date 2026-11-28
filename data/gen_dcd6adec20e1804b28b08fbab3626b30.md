# n8n 全自动短视频流水线

> 作者：西羊石团队—小石学长  
> 发布时间：2025-09-02 02:09:46  
> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/4842448451588218

n8n 的能力并不只是自动化连接，它也很适合用来做视频生产。把它部署在本机之后，就可以连续批量地产出短视频，从写稿、配音、生成画面到发布，都能自动衔接，效率大约能提升到十倍。

我们目前跑通的这条链路，整体思路是：自动抓取网站内容，自动写成脚本，自动触发视频生成，循环确认是否出片，最后自动发布到平台；发布环节需要先做好配置。

[PRE0]

在这条流水线里，真正承担调度中心角色的，是开源的 n8n。

先把运行环境准备好：n8n 需要提前部署，Docker 是一种方式，放本地或云端都可以。

[PRE1]

网络最好提前准备好魔法，并尽量使用全局模式。原因是脚本生成、素材查找、TTS、模型调用等环节，经常要访问境外资源。

视频生成部分，我们连接的是 MCP 工具集 short-video-maker，同一局域网内也能调用。

[PRE2]

工作流可以参考下面的结构：

启动方式最初采用手动点击测试；后面也可以换成 webhook、表单或者定时触发。

[PRE3]

先取一条输入数据。测试时可以从 reddit 拉取 joke 内容，实际使用时也可以替换成用户填写的标题。

[PRE4]

标题会先经过一个 OpenAI 模型节点。提示词可以设计成：

“你是一名有经验的短视频文案，请根据给定主题写一段 100 到 150 字的短视频脚本，内容包含【钩子】【内容要点】【CTA】，同时给出一个不超过 10 个字的视频标题。”如果需要中文输出，就在提示词里直接要求中文。

[PRE5]

模型返回的内容需要是严格的 JSON：

{
  "title": "这里填写视频标题",
  "content": "这里填写脚本文案"
}

后面再接一个 Structured Output Parser，用来限制输出，只允许出现 title 和 content 两个字段，避免格式跑偏。

接着进入重点节点 Generate video。这里配置 MCP Client，并调用 create-short-video 工具；视频生成服务已经放在本地 Docker 容器里。

素材可以先用免费的 Pexels。它的官方 API 不需要付费，调用限制也比较友好，并且支持筛选视频。（[Pexels](https://www.pexels.com/api/documentation/?utm_source=chatgpt.com)）

操作上，先打开 Pexels 官网：[https://www.pexels.com/](https://www.pexels.com)

[PRE6]

[PRE7]

如果准备通过 MCP 方式接入，可以在 Docker 里运行：

docker run -it --rm --name shorts-video-maker -p 3123:3123 -e PEXELS_API_KEY={{替换成Pexels_api_key}} --gpus=all gyoridavid/short-video-maker:latest-cuda

当终端出现类似成功提示时，说明安装已经正常。

[PRE8]

视频生成属于异步任务，所以我们加入 wait 节点，每次等待 20 秒。

[PRE9]

然后通过 HTTP 请求访问 /status，查询当前任务状态。

[PRE10]

再用 if 节点判断 status 是否等于 ready。

[PRE11]

如果还没完成，就重新回到 wait 继续等待；如果完成，就往下走。

[PRE12]

视频做好之后，再调用 /api/short-video/{videoId}，把 mp4 二进制文件拉下来。

[PRE13]

最后一步是上传。现在接的是 YouTube 的 update 节点，但实际测试时更建议改成 upload，这样更容易正常运行。

[PRE14]

整套流程其实很克制：只用了 1 个模型、1 个工具调用、2 步轮询、1 次下载，依然能稳定跑完。里面多个位置都可以替换：

1. 输入来源：表单、热点库、数据库
2. 模型服务：OpenAI / DeepSeek / Gemini
3. 视频引擎：MoneyPrinterTurbo / Gemini + ffmpeg
4. 发布平台：YouTube / 抖音 / 视频号 / 小红书

现在这版 demo 已经可以完整跑通，从内容生成到视频产出，基本能够制作 TikTok、视频号、小红书等平台的短视频。

当然，这种免费方案也有局限：Pexels 的素材不一定完全贴合文案，风格也比较固定，后期可调整的空间不大。

更值得参考的做法，是借助 AI Agent 外接 MCP 服务，让整个工作流保持简单清晰。

[PRE15]