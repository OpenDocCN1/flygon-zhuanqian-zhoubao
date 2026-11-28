# n8n 撞上 AIGC：西羊石团队的万字落地复盘

> 作者：中流击水
>
> 发布时间：2025-10-18 07:50:01
>
> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/45811454481841288

我是西羊石的小石学长，平时主要琢磨 AI 视频方向的自动化流程，以及用智能体给团队提效。

前段时间洋哥发了 [https://t.zsxq.com/2pP6M](https://t.zsxq.com/2pP6M) 这个帖子，我看完第一反应就是：这不就是我们团队天天在折腾的事嘛。我们西羊石 AI 视频团队就扎在 AI 视频这一亩三分地里，而 n8n 能帮我们省下的力气，实在太多了。挑几个 AIGC 方向真正跑通了的商业落地场景，跟大家聊聊。

- **模型选择器**：让多个大模型同台竞技，各自写一版剧本和分镜，我们挑效果最好的那版；顺手接上飞书之类的工具，团队协作和管理都顺了。
- **多平台画图与视频模型统一接入**：以 MCP 的形式调用，用一句话就能指定走哪个平台；再往上一层，就是一套会自己挑模型的图片生成 Agent——你说需求，它替你选最合适的模型开工。
- **靠信息差省钱**：每人省下 300 多美元，谷歌、即梦、Flux 这些模型调用起来毫无阻塞感。

# 一、n8n 模型选择器

刚起步那会儿，谁也不知道哪家 AI 在哪件事上更靠谱。文字、图片、视频，各种工具我们都试过。可用着用着就会发现，到了某个特定阶段、某个细分领域，心里自然就有了那个“专用选手”。

在 n8n 里，我们用 Model Selector 按业务线分配模型，线上服务和本地环境都能串起来。电脑上要是存着某个垂直方向的好东西——比如做图生文的模型——在这儿接进去也很顺手。

[PRE0]

不同业务配不同规则，各自去调对应的模型。这样一来，哪怕换新人接手某个模块，工作流默认就走当下最合适的那条路，几乎不用额外培训。

[PRE1]

这套思路不只我们团队受用。只要你的业务里也遇到过类似的选择难题，完全可以结合自己行业的 know-how 去搭一套专属配置，整体产出会又快又好。

# 二、接入不同 AI 生图、视频模型

封装一次，往后反复调用——工作流对接完之后，这种省事的感觉真的很爽。

[PRE2]

整条链路相当复杂，具体细节可以看我整理的这份内容 [https://arhw4sutfj.feishu.cn/docx/ZsfndgAkZo2Z3fx4RI9cudLvnDO?from=from\_copylink](https://arhw4sutfj.feishu.cn/docx/ZsfndgAkZo2Z3fx4RI9cudLvnDO?from=from_copylink)

里面把各家模型的横向对比、长处短板、适用场景都列清楚了，源码也一并附上，复制进 n8n 工作流页面就能跑。

**这份万字教程同时也是本次 n8n 破局行动和行动家智能体加强营的中高阶实战内容，想完整跑通，得有点自学能力和耐心。**

# 三、信息差省下来的真金白银

这块我之前单独写过一篇，讲的是怎么拿到谷歌云那 300 美元的福利，感兴趣可以跳转 [https://t.zsxq.com/gLF5W](https://t.zsxq.com/gLF5W)

另外我们还结合 AI 编程自己撸了个 n8n 微信插件，用来自动传素材，省了不少手动搬运的功夫。n8n 插件市场里直接搜就能找到，累计下载量应该有好几千了，用到目前也还没出现封号情况。

[PRE3]

这次分享就到这儿。希望其中哪怕一小部分内容，也能帮你把 n8n 真正嵌进自己的业务里：把重复的活儿交出去，成本降下来，效率提上去。有想法的朋友，欢迎一起交流。

---

### 飞书文档内容

【飞书文档内容】

七、n8n 主流平台批量文生图工作流实操

n8n 批量文生图工作流全流程（liblib / runninghub / ComfyUI / 即梦 / Fluxshell / GPT-img1 / Google Imagen / Gooogle Nano Banana）

image.png

【难度较大，看文档能大概理解，搭建基本的即梦和liblib生图工作流即可】

一）课程地图（全景→细节）

我把 SOP 里的内容、ChatGPT5 的深度思考以及联网检索的结果揉在一起，整理出一份覆盖各平台的对比表格，供各位参考。

PPRR 循环

- 感知：Form / Webhook / Google Sheets / Bitable / Schedule Trigger
- 规划：先用 Set 把字段统一，再交给 Switch 分流，最后由各 Provider 做适配
- 执行：Split In Batches 搭配 Wait 做限速，HTTP Request 或官方节点负责出图，Retry on fail 兜底
- 回顾：图片传图床（或飞书 Drive），结果回写表格/Notion，Error Trigger 负责告警，再配一块成本与成功率看板

目标成品

- 批量出图工厂：表格里批量读任务 → 多模型限速生成 → 上传图床 → 把链接和成本写回
- 即时出图机器人：Webhook 或表单一键出图，沿用同一套“统一 schema + 适配器”结构

二）预备知识与环境

必备

- n8n（推荐用 Docker 起）
- 任务来源：n8n 表单 或 飞书 Bitable，二选一
- 模型凭证（至少备 1 个）：Together（可跑 FLUX/GPT-Image-1），或你手上已有的 liblib/runninghub/即梦/Fluxshell；自建 ComfyUI 记得加 `--enable-api` 启动

凭证清单（提前配好）

- Google OAuth / 飞书凭证（Bitable、Drive）
- Together 及其他平台 API Key（走 n8n Credentials，别以明文塞进 Set）
- Cloudinary（可选）

三）核心节点

- 触发：Schedule Trigger（定时扫表）、Form/Webhook（即时触发）
- 控制流：Split In Batches（批量限速）、Wait（批次间歇）、IF/Switch（分流）、Merge（汇合）
- 数据：Set（统一 schema）、Code（解析尺寸、估算成本、拼 ComfyUI JSON）
- 执行：HTTP Request（万能选手），OpenAI/Cloudinary/Google 官方节点（能用就用）
- 观测：Error Trigger（出错就往群里发告警）

四）模型调用“金字塔”（选型优先级）

- 官方商业 API（质量稳）：OpenAI GPT-Image-1、Google Imagen4，质量稳定性都高，代价是成本不低
- 托管开源聚合（性价比）：liblib / runninghub / Fluxshell / 即梦，模型多，排队与稳定性因平台而异
- 自部署（终极掌控）：ComfyUI，单次零成本，但要 GPU 也要人维护，API 传的是“节点图”JSON

策略：先走可控又稳的（Together/官方/企业托管），开源聚合当兜底，自部署压最后。所有分支共用同一套输入输出，随时能换。

五）统一 schema（极简而通用）

任何来源的任务，都先规范成下面这些字段，下游分支只认这一套：

```json
{
  "request_id": "<自生成哈希，幂等>",
  "prompt": "主提示词（英文/中文均可）",
  "negative": "可选负面词",
  "model": "gpt-image-1 | flux-schnell | imagen | comfyui | liblib | runninghub | jimeng | fluxshell ...",
  "width": 1024,
  "height": 1024,
  "steps": 25,
  "cfg": 7.5,
  "seed": null,
  "style_preset": "可选：风格代号/你的风格库 key",
  "ref_image_url": "可选：参考图",
  "output_format": "url | b64",
  "meta": { "source_row": 123, "source_sheet": "Tasks" }
}
```

课堂心法：入口统一、出口统一，Provider 只负责“翻译”。要换模型，改的是适配器节点，而不是动全局。

六）实战：从 0 搭“批量 AI 艺术工厂”（12 步）

先带大家看前半段：接参数、优化提示词、设路由，往后才是各平台具体的出图分支。

触发方式我配了两种，一种是 n8n 里的表单填写，另一种由父工作流来触发。父工作流的触发途径很多，MCP 调用、webhook、飞书/Notion 这类应用事件都行。

image.png

1、任务源/触发器

image.png

这里我用的是表单，之后你们完全可以把它嵌进各种文档里，再加触发事件，比如飞书、Notion 或 Google Sheets（Google Sheets Trigger 选 On Row Added，或者 Schedule 每 10 分钟扫一次 `status=todo`，读出 prompt/model/size/style/ref_image 等原始列）。

image.png

把下面的 json 复制到 n8n 工作流编辑页面，照着里面的内容改。表单内置了一大批图像风格预设（吉卜力、乐高城市、水晶球故事、复古电影海报、Q 版 3D、微型立体场景、时尚杂志封面、美式复古纹身、珐琅别针等几十种），如果你想让画面完全跟着提示词走，选“跟随提示词”那个下拉项就行。

```json
{
  "nodes": [
    {
      "parameters": {
        "formTitle": "AI破局：n8n 图片生成工作流",
        "formDescription": "多风格创作，助力每一次灵感！",
        "formFields": {
          "values": [
            { "fieldLabel": "提示词", "fieldType": "textarea", "requiredField": true },
            {
              "fieldLabel": "平台/模型",
              "fieldType": "dropdown",
              "requiredField": true,
              "fieldOptions": {
                "values": [
                  { "option": "black-forest-labs/FLUX.1-schnell-Free" },
                  { "option": "GPT Image 1" },
                  { "option": "RunningHub" },
                  { "option": "本地ComfyUI" },
                  { "option": "Google Imagen" },
                  { "option": "Liblib AI" },
                  { "option": "即梦" }
                ]
              }
            },
            {
              "fieldLabel": "图片风格",
              "fieldType": "dropdown",
              "fieldOptions": {
                "values": [
                  { "option": "跟随提示词" },
                  { "option": "吉卜力风格" },
                  { "option": "乐高城市景观" },
                  { "option": "水晶球故事场景" },
                  { "option": "怀旧动漫风格电影海报" },
                  { "option": "3D Q版风格" },
                  { "option": "微型立体场景 (孙悟空三打白骨精)" }
                ]
              }
            }
          ]
        }
      }
    }
  ]
}
```