# n8n 全自动短视频流水线





n8n 的能力并不只是自动化连接，它也很适合用来做视频生产。把它部署在本机之后，就可以连续批量地产出短视频，从写稿、配音、生成画面到发布，都能自动衔接，效率大约能提升到十倍。

我们目前跑通的这条链路，整体思路是：自动抓取网站内容，自动写成脚本，自动触发视频生成，循环确认是否出片，最后自动发布到平台；发布环节需要先做好配置。

![](img/27e0f27a59b981e8ed5338e5d428333d.png)

在这条流水线里，真正承担调度中心角色的，是开源的 n8n。

先把运行环境准备好：n8n 需要提前部署，Docker 是一种方式，放本地或云端都可以。

![](img/f46d8a1cf43fc483e10cc39f01e4e0e9.png)

网络最好提前准备好魔法，并尽量使用全局模式。原因是脚本生成、素材查找、TTS、模型调用等环节，经常要访问境外资源。

视频生成部分，我们连接的是 MCP 工具集 short-video-maker，同一局域网内也能调用。

![](img/55e088ad2173232b355bd46d64b55472.png)

工作流可以参考下面的结构：

启动方式最初采用手动点击测试；后面也可以换成 webhook、表单或者定时触发。

![](img/14adba4462c35ac306e2a4037d508f55.png)

先取一条输入数据。测试时可以从 reddit 拉取 joke 内容，实际使用时也可以替换成用户填写的标题。

![](img/9b477ecc48653085128b7785086e1b04.png)

标题会先经过一个 OpenAI 模型节点。提示词可以设计成：

“你是一名有经验的短视频文案，请根据给定主题写一段 100 到 150 字的短视频脚本，内容包含【钩子】【内容要点】【CTA】，同时给出一个不超过 10 个字的视频标题。”如果需要中文输出，就在提示词里直接要求中文。

![](img/510303ff2d7a872a17f8062a69a8cacd.png)

模型返回的内容需要是严格的 JSON：

{
  "title": "这里填写视频标题",
  "content": "这里填写脚本文案"
}

后面再接一个 Structured Output Parser，用来限制输出，只允许出现 title 和 content 两个字段，避免格式跑偏。

接着进入重点节点 Generate video。这里配置 MCP Client，并调用 create-short-video 工具；视频生成服务已经放在本地 Docker 容器里。

素材可以先用免费的 Pexels。它的官方 API 不需要付费，调用限制也比较友好，并且支持筛选视频。（[Pexels](https://www.pexels.com/api/documentation/?utm_source=chatgpt.com)）

操作上，先打开 Pexels 官网：[https://www.pexels.com/](https://www.pexels.com)

![](img/87723b0c006297182ff13d2a3b01191a.png)

![](img/83769ae6bc2b0386a56d85d25a667c33.png)

如果准备通过 MCP 方式接入，可以在 Docker 里运行：

docker run -it --rm --name shorts-video-maker -p 3123:3123 -e PEXELS_API_KEY={{替换成Pexels_api_key}} --gpus=all gyoridavid/short-video-maker:latest-cuda

当终端出现类似成功提示时，说明安装已经正常。

![](img/c2b8d813a70bd2c1147f78dadc149ec6.png)

视频生成属于异步任务，所以我们加入 wait 节点，每次等待 20 秒。

![](img/441827732f6cb737f9e82e4eaafeb37a.png)

然后通过 HTTP 请求访问 /status，查询当前任务状态。

![](img/f7b57b38cc16c1b223e590ecba5539a6.png)

再用 if 节点判断 status 是否等于 ready。

![](img/c1f763de5e7c29efc30ec6b22906558f.png)

如果还没完成，就重新回到 wait 继续等待；如果完成，就往下走。

![](img/fc39e0865f37b6d3fc59e22877cfd7c3.png)

视频做好之后，再调用 /api/short-video/{videoId}，把 mp4 二进制文件拉下来。

![](img/c6aac970f7b123c5635da90299e4b236.png)

最后一步是上传。现在接的是 YouTube 的 update 节点，但实际测试时更建议改成 upload，这样更容易正常运行。

![](img/a45ec459713f399856905155b2dca95c.png)

整套流程其实很克制：只用了 1 个模型、1 个工具调用、2 步轮询、1 次下载，依然能稳定跑完。里面多个位置都可以替换：

1. 输入来源：表单、热点库、数据库
2. 模型服务：OpenAI / DeepSeek / Gemini
3. 视频引擎：MoneyPrinterTurbo / Gemini + ffmpeg
4. 发布平台：YouTube / 抖音 / 视频号 / 📕

现在这版 demo 已经可以完整跑通，从内容生成到视频产出，基本能够制作 TikTok、视频号、📕等平台的短视频。

当然，这种免费方案也有局限：Pexels 的素材不一定完全贴合文案，风格也比较固定，后期可调整的空间不大。

更值得参考的做法，是借助 AI Agent 外接 MCP 服务，让整个工作流保持简单清晰。

![](img/2ec6c0bda3fcdc1094b3c2ecdf658835.png)