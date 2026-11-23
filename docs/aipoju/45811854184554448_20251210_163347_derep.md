# N8N × Sora 自动化：YouTube 短视频全自动发布与变现实战指南

大家好，我是 XXX，长期钻研 N8N 流程自动化、RPA、AI 智能体及 AI 编程，致力于通过 AI 技术提升工作效率。线下已主持几十期 AI 增效实操课程；此前发布的 N8N 零基础入门文章，已帮助大量读者快速上手，成为众多新人的入门参考。

在 YouTube 生态里，一旦开通 YPP 合作伙伴计划，即可分享流量收益。优秀账号单月入账可达数万美元，折合人民币往往是六位数，这块红利非常诱人。

本期我将拆解如何用 N8N 制作 Sora 视频并自动发布到 YouTube，实现自动化变现。每天只需让 N8N 流程自动运行，产出爆款短视频并上传，一个人甚至能同时管理多个频道，全程无需人工干预，这就是真正的“自动变现”。

下面直接进入实操 SOP，按步骤配置即可。

欢迎点赞、转发，你的支持是我持续更新的动力。

---

### 飞书文档内容

# N8N × Sora 自动化：YouTube 短视频全自动发布与变现实战指南

我是 XXX，N8N 自动化专家、RPA 讲师和 AI 智能体教练，专注使用 N8N、RPA、AI 智能体、AI 编程等技术降本增效，线下做过几十场 AI 提效技术实操培训。

如果你是第一次接触 N8N，建议先看我的入门指南，已经帮助大量朋友掌握基础：N8N 扫盲，资深玩家带你快速起步。

在 YouTube 上开通 YPP 后就能获得流量收益，优质账号一个月就能赚进好几万美元，折合人民币可能是六位数，这波机会确实很诱人。

本期我将拆解如何利用 N8N 制作 Sora 视频并发布到 YouTube 工作流中变现，每天只需让 N8N 流程自动运行，制作品质视频并发布即可，一人即可操盘多个频道，全程实现自动化，是不是非常诱人。

成品演示

成品_N8N 生成 Sora 视频并上传到 YouTube 上.MOV

工作流截图

a8a62ae552c338a94e3597b26d89a6d1.png

准备工作

首先需要在 KIE 平台注册账号：https://kie.ai/zh-CN。这是一个涵盖视频、图像、音乐模型的平台，掌握一个就够，后续还会频繁用到。

image.png

务必完成账户充值，否则无法使用服务。

image.png

获取 API Key 并妥善保存。

image.png

开通谷歌账号

流程拆解

首先，在右侧检索框键入 manual Trigger 并回车，即可把手动触发节点放到流程画布上。

image.png

接着，在同一个检索框里输入 edit fields，按下回车键，生成临时变量节点。

image.png

image.png

系统提示词（sys_prompt）

你是一位专业的视频创作助手。根据用户输入，生成适用于 YouTube Shorts 的视频提示词、标题、描述和话题，输出内容必须是英文，简洁明了。输出格式必须是 JSON：{"prompt":"视频提示词","title":"标题含#话题","content":"内容含#话题","tags":"#话题"}

再来，在右侧搜索区域键入 HTTP Request，确认后调出对应节点，用于对接 AI 大模型生成提示词。

为保证流程连贯：

接入问问 API 请移步：N8N × Sora 自动化：YouTube 短视频全自动发布与变现实战指南

image.png

image.png

{
  "model": "claude-opus-4-1-20250805",
  "messages": [
    {
      "role": "system",
      "content": {{ $json.sys_prompt.toJsonString() }}
    },
    {
      "role": "user",
      "content": {{ $json.info_content.toJsonString() }}
    }
  ]
}

然后，在右侧检索栏输入 Code，回车确认后添加该节点，并把语言改成 Python。

image.png

image.png

import json

for item in _input.all():

    # 解析 data 字段中的 JSON

    response_data = json.loads(item.json["data"])

    content = response_data["choices"][0]["message"]["content"]

    # 提取 JSON 部分

    json_str = content.replace("```json", "").replace("```", "").strip()
    data = json.loads(json_str)
    
    # 添加字段
    item.json["prompt"] = data.get("prompt", "")
    item.json["title"] = data.get("title", "")
    item.json["content"] = data.get("content", "")
    item.json["tags"] = data.get("tags", "")

return _input.all()

接下来，在右侧查找框里再次输入 HTTP Request，确认后添加该节点，用于调用 Sora 生成视频。

image.png

详细配置请参阅：N8N × Sora 自动化：YouTube 短视频全自动发布与变现实战指南

image.png

image.png

接入文生视频 API

打开网址：

https://docs.kie.ai/cn/market/sora2/sora-2-text-to-video?playground=open

建议：先把上面各种参数配置好，最后再复制 cURL 内容到 HTTP Request 的 import cURL 中。

然后，在右侧检索区域键入 wait，回车确认后添加等待节点，将超时时间设置为 150 秒。此处时间可先跑一条视频测试所需时长，再自行调整，通常视频生成可能需要 3 分钟。这里先加入长等待，避免后续多次轮询导致资源浪费。

image.png

image.png

再次，在右侧查找框里键入 HTTP Request，确认后即可添加该节点，用于查询任务执行状态。

image.png

image.png

获取任务详情

https://docs.kie.ai/cn/market/common/get-task-detail?playground=open

建议：先把上面各种参数配置好，最后再复制 cURL 内容到 HTTP Request 的 import cURL中。

然后，在右侧检索栏输入 wait，回车确认后添加该节点。此处设置短等待，让视频无需长时间等待，随时可能出结果。

image.png

image.png

接着，在右侧查找框里键入 if，确认后即可添加该节点。此处添加 if 节点用于判断视频生成状态，若视频仍在生成中，则持续轮询。

image.png

image.png

再来，在右侧检索区域输入 code，回车确认后添加该节点，语言选择 Python，提取上一节点返回的视频下载地址。

image.png

image.png

import json

for item in _input.all():

    # 提取 resultUrls

    result_json = json.loads(item.json["data"]["resultJson"])

    item.json["resultUrls"] = result_json.get("resultUrls", [])

return _input.all()

然后，在右侧查找框里键入 feishu > 多维表格 新增记录，确认后即可添加该节点。由于本流程重点不在于多维表格，此案例也可以不接入多维表格。如需深入学习，可参考文中开头的 N8N 零基础入门 SOP。

image.png

image.png

{"fields":{
  "视频链接": {{ $json.resultUrls[0].toJsonString() }}
}}

接着，在右侧检索栏输入 manual Trigger，回车确认后添加该节点，用于下载生成的视频。

image.png

image.png

最后，在右侧查找框里键入 Youtube > upload a video，确认后即可添加该节点，用于上传视频至 YouTube。

image.png

这里重点说明如何配置 YouTube 凭证，请参阅：N8N × Sora 自动化：YouTube 短视频全自动发布与变现实战指南

image.png

配置好 YouTube 凭证后，开始见证奇迹。

image.png

前往 YouTube 查看，果然成功了。

image.png

补充内容

接入问问 API

你也可以使用其他 API 大模型，这里我使用的是中转站，可接入 Claude 大模型。

登录问问 API 平台

添加令牌：

从这里获取到 Key

image.png

获取 import cURL 信息

进入 API 平台：https://breakoutapi.apifox.cn/343683300e0

image.png

完整 cURL 代码，将下方代码导入到 HTTP Request 节点中，点击 Import cURL 按钮。可复制内容：

curl --location --request POST 'https://breakout.wenwen-ai.com/v1/chat/completions' \
--header 'Authorization: Bearer {YOUR_API_KEY}' \
--header 'Content-Type: application/json' \
--data-raw '{
    "model": "claude-opus-4-1-20250805",
    "messages": [
        {
            "role": "system",
            "content": "这里填系统提示词."
        },
        {
            "role": "user",
            "content": "这里填用户提示词"
        }
    ]
}'

配置 YouTube 凭证（核心难点）

参考 N8N 中文网配置 YouTube 凭证：https://docs.n8ncn.io/integrations/builtin/credentials/google/

image.png

image.png

直接输入：我想接入 YouTube 凭据，怎么操作

image.png

image.png

上述步骤非常清晰，跟着做就行，我来复现一遍。

登录 Google Cloud Console，创建或选择一个项目。[OAuth 单服务]

image.png

image.png

切换到我新建的项目

image.png

在左侧进入 APIs & Services → Library，搜索并启用：YouTube Data API v3（YouTube 节点必需）[启用 API; 论坛示例]

image.png

image.png

启用 YouTube Data API v3 服务

image.png

配置 OAuth 信息

在 APIs & Services → OAuth consent screen 中配置 OAuth 同意屏幕（应用名称、用户类型、测试用户等）。[OAuth 单服务]

image.png

image.png

image.png

image.png

image.png

image.png

创建 OAuth 客户端

在 APIs & Services → Credentials 中创建 OAuth 客户端：[创建 OAuth 客户端]

image.png

image.png

image.png

image.png

获得 Client ID 和 Client Secret

image.png

将客户端 ID 和密钥填入 N8N Youtube2 凭证中

image.png

N8N 连接 Google 验证

回到 n8n 凭据页面，点击 Sign in with Google / 连接账号 按钮，按提示登录并授权 YouTube 权限。授权完成后，凭据应显示为已连接（绿色勾）。[完成 n8n 凭据]

image.png

image.png

需要发布应用才可行

image.png

image.png

再次验证

image.png

image.png

中间可能出现风险提示，直接忽略，继续走到下一步。

image.png

image.png

连接成功

image.png

连接成功，至此整个 YouTube 凭证配置完毕，开始见证奇迹。

后续：

结合多维表格，对标爆款视频，批量创作，进一步降低人工参与度。

开通多个 YouTube 账号实现矩阵收益。

期待你来报喜，欢迎点赞鼓励。