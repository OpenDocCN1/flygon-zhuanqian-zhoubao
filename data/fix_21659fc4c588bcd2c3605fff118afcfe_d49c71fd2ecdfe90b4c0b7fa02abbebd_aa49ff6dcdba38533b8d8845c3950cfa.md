# n8n 做 AIGC：万字落地实录

> 作者：中流击水  
> 发布时间：2025-10-18 07:50:01  
> 出处：https://wx.zsxq.com/dweb2/index/topic_detail/45811454481841288

大家好，我是西羊石的小石学长，长期研究 AI 视频自动化和智能体增效。

洋哥此前发了 [https://t.zsxq.com/2pP6M](https://t.zsxq.com/2pP6M)，我看完后很有共鸣：这正是我们团队正在推进的方向。西羊石 AI 视频团队深耕 AI 视频场景，n8n 能在其中省下的人力非常多。围绕 AIGC，我整理了几个已经跑通的落地方向。

- **模型调度器**：让多个大模型分别产出剧本与分镜，再比较效果，选更优版本；同时接入飞书等协作工具，便于团队协同。
- **统一接入画图与视频模型**：通过 MCP 调用不同平台，用自然语言选择执行方；进一步可做成图片生成 Agent，按需求自动匹配合适模型。
- **利用信息差降本**：人均可省 300 美元以上，调用谷歌、即梦、Flux 等模型更顺畅。

# 一、n8n 模型调度器

早期我们也摸不清哪家 AI 更适合哪类任务。文本、图像、视频工具都试过，但到某个阶段后，每个固定场景都会沉淀出常用模型。

在 n8n 中，可用 Model Selector 按业务场景切换模型，线上与本地都能连接。若电脑本地有垂直领域的好模型，例如图生文，也能方便接入。

[PRE0]

不同业务可设置不同规则，调用对应模型。即使新同事负责某模块，流程也会默认走当前最合适路线，学习门槛很低。

[PRE1]

这套做法并非只适合我们。若你在业务中也遇到类似选择问题，可以结合行业 know-how 配置专属模型组合，让整体效果更稳更快。

# 二、统一接入 AI 画图与视频模型

一次封装，长期复用，这是流程打通后的最大便利。

[PRE2]

整条链路较复杂，可查看我整理的资料 [https://arhw4sutfj.feishu.cn/docx/ZsfndgAkZo2Z3fx4RI9cudLvnDO?from=from\_copylink](https://arhw4sutfj.feishu.cn/docx/ZsfndgAkZo2Z3fx4RI9cudLvnDO?from=from_copylink)

其中包含各模型对比、优缺点、适用场景，也附源码；粘贴到 n8n 流程页面即可使用。

**这份长篇教程也是本次 n8n 破局行动和行动家智能体加强营的中高阶实战内容，想完整跑通需要一定自学能力与耐心。**

# 三、用信息差省成本

这块我之前写过专门内容，分享谷歌云 300 美元福利获取方式，可跳转 [https://t.zsxq.com/gLF5W](https://t.zsxq.com/gLF5W)

我们还结合 AI 编程开发了 n8n 微信插件，便于自动化传输素材，在 n8n 插件市场可搜索到，累计下载达数千次，目前使用暂未出现封号。

[PRE3]

以上为本次分享。希望这些内容能帮助你让 n8n 融入业务，把重复工作自动化，降低成本、提升效率。欢迎交流。

---

### 飞书文档补充

【飞书文档内容】

七、主流平台批量出图实战

n8n 批量出图流程覆盖 liblib、runninghub、ComfyUI、即梦、Fluxshell、GPT-img1、Google Imagen、Gooogle Nano Banana。

image.png

【难度偏高，建议先理解文档思路，再优先搭建即梦、liblib 基础链路】

一）路线总览：从骨架到细节

我把 SOP、ChatGPT5 的深度推理和联网检索整合起来，形成平台对比表，供参考。

PPRR 四步循环

- 感知：表单、Webhook、Google Sheets、Bitable、Schedule Trigger
- 规划：Set 统一字段 → Switch 路由 → Provider 适配
- 执行：Split In Batches + Wait 限速，HTTP Request/官方节点出图，Retry on fail
- 回顾：上传图床（或飞书 Drive）、回写表/Notion、Error Trigger 告警、成本/成功率看板

目标成品

- 批量产图流水线：表格批量读取任务 → 多模型限速生成 → 上传图床 → 回写链接与成本
- 实时出图机器人：Webhook/表单一键生成（沿用同一“统一数据格式 + 适配器”）

二）开工前的准备

必备

n8n（建议 Docker）

任务源：n8n form表单 / 飞书 Bitable（二选一）

模型凭证（至少 1 个）：Together（可走 FLUX/GPT-Image-1），或你已有的 liblib、runninghub、即梦、Fluxshell；自部署 ComfyUI（启动需 --enable-api）

凭证清单（先配好）

Google OAuth / 飞书凭证（Bitable、Drive）

Together / 其他平台 API Key（用 n8n Credentials，别放在 Set 明文）

Cloudinary（可选）

三）关键组件

触发：Schedule Trigger（定时扫表）、Form/Webhook（即时触发）

控制流：Split In Batches（批量限速）、Wait（批间停顿）、IF/Switch（路由）、Merge（汇合）

数据：Set（统一 schema）、Code（尺寸解析/成本估算/ComfyUI JSON 组装）

执行：HTTP Request（万能），官方 OpenAI、Cloudinary、Google 节点（能用就用）

观测：Error Trigger（失败→群里告警）

四）调用优先级：金字塔怎么选

官方商业 API（质稳）：OpenAI GPT-Image-1、Google Imagen 4（质量/稳定性高，成本高）

托管开源聚合（性价比）：liblib、runninghub、Fluxshell、即梦（多模型、排队与稳定性因平台而异）

自部署（终极控制）：ComfyUI（零单次费，需 GPU 与维护；API 为“节点图”JSON）

策略：优先走可控且稳定的（Together、官方、企业托管），再兜底开源聚合，最后上自部署。所有分支都走统一输入/输出，随时可替换。

五）统一数据结构：简单通用

任何来源的任务都规范成下列字段，下游所有分支只吃这套：

```json
{
  "request_id": "幂等哈希",
  "prompt": "正向描述",
  "negative": "负向描述",
  "model": "模型标识",
  "width": 1024,
  "height": 1024,
  "steps": 25,
  "cfg": 7.5,
  "seed": null,
  "style_preset": "风格键",
  "ref_image_url": "参考图链接",
  "output_format": "url或b64",
  "meta": { "source_row": 123, "source_sheet": "Tasks" }
}
```

课堂心法：入口统一、出口统一、Provider 只做“翻译”。这样换模型=换“适配器”节点，而不是改全局。

六）实战：12 步搭批量出图流水线

先带大家看前半段：接收参数、优化提示词、设置路由，再到各平台具体分支。

触发我配置了两种：一种通过 n8n 表单填写，另一种由父工作流触发；父工作流可用 MCP、webhook、飞书、Notion 等应用事件。

image.png

1、任务源/触发器

image.png

这里用表单，后续可嵌入飞书、Notion、Google Sheets 等文档。Google Sheets Trigger 可选 On Row Added，或 Schedule 每 10 分钟扫描 `status=todo`，读取 prompt、model、size、style、ref_image 等字段。

image.png

复制以下 JSON 到 n8n 流程编辑页，按需修改。表单内置多种图像风格；若希望完全依据提示词生成，选择“跟随提示词”。

```json
{
  "nodes": [{
    "parameters": {
      "formTitle": "出图入口",
      "formDescription": "选择模型与风格",
      "formFields": {
        "values": [
          {
            "fieldLabel": "画面描述",
            "fieldType": "textarea",
            "requiredField": true
          },
          {
            "fieldLabel": "平台模型",
            "fieldType": "dropdown",
            "requiredField": true
          },
          {
            "fieldLabel": "风格",
            "fieldType": "dropdown"
          }
        ]
      }
    }
  }]
}
```