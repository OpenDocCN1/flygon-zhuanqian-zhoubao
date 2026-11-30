# ﻿# 零成本接入Gemini 3.0，N8N自动化全流程实操

大家好，我是XXX，专注AI智能体、AI编程与自动化开发，此前在大厂从事前端工作，近期深入钻研N8N。谷歌最近发布的Gemini 3.0及其图像生成模型Nano Banana Pro，多模态表现非常出色，堪称今年顶尖模型的有力竞争者。很多朋友在官方网站体验后赞不绝口，而作为自动化爱好者，我们更关心的一个问题是：如何把这些强大能力接入N8N？

准备阶段：Gmail账号与GCP开通

首先，你需要一个谷歌邮箱（Gmail）。如果已经拥有美区谷歌账号，可以直接跳过这一步。想确认账号所属地区，可以进入Google账号管理页面，查看条款下方的国家地区设置。

手机端注册时，建议切换至纯净的美区网络节点，注册出来的通常就是美区账号。打开手机谷歌浏览器，按常规流程创建个人用途邮箱，登录后绑定辅助手机号，并在电脑端开启两步验证即可完成。不想亲自注册的朋友，也可以在二手平台购买美区成品号，价格通常很低，省时省力。

接下来配置谷歌云平台。最好使用美区节点访问 https://cloud.google.com/，点击“免费开始使用”并登录。选择国家为美国，同意服务条款后进入付款信息验证环节。联系信息可以使用在线美地址生成工具获取，填写街道、城市、州和邮编即可。

付款方式需要绑定信用卡。笔者测试使用招商银行万事达全币种卡，该卡已绑定近20个账号，表现较为稳定。其他国内发行的万事达、Visa卡或海外信用卡也可以尝试。绑卡后系统会先扣除1美元，通常会立即退还；这笔款项在300美元额度用完或三个月到期后也会自动退回。

完成以上步骤后，激活完整账号，并在左上角项目选择区新建项目，命名并保存，选中该项目后准备工作就算就绪。

接入Gemini 3.0 Pro

在GCP控制台左侧导航栏，进入“API和服务”中的“已启动的API和服务”，点击“启用API和服务”，搜索并启用Generative Language API。随后进入凭证页面，创建API密钥，复制并保存。

回到N8N，搭建工作流：添加“On chat message”节点，再添加“AI Agent”节点，接着接入“Google Gemini Chat Model”节点。新建凭证并粘贴刚才生成的API Key，选择对应凭证和模型（如gemini-3-pro-preview），即可测试对话效果。

接入Nano Banana Pro（图像生成）

要使用Nano Banana Pro，首先在GCP中开启Vertex AI Studio功能：点击左上角导航菜单，选择Vertex AI进入Vertex AI Studio，一键启用所需API。进入图片编辑与创作页面，点击“代码”查看请求参数详情，供后续调用参考。

接着进行OAuth配置。在“API和服务”中找到OAuth权限请求页面，进入项目配置，填写应用信息、受众群体和联系方式，完成创建后发布应用。然后创建OAuth客户端，选择应用类型并填写信息。重定向地址需要在N8N中获取：进入N8N凭证节点，选择“Google OAuth2 API”，复制回调地址 http://localhost:5678/rest/oauth2-credential/callback，完成客户端创建并下载JSON文件。

在N8N中创建Google OAuth2 API凭证，填入JSON里的客户端ID和客户端密钥，设置Scope为 https://www.googleapis.com/auth/cloud-platform，保存后登录谷歌账号并完成认证授权，凭证便创建成功。

图像生成的工作流搭建：添加表单节点，设置图片描述、比例（支持1:1、2:3、3:2等多种比例）、分辨率（1k/2k/4k）和输出格式（jpeg/png/webp）。接着添加“Edit Fields（Set）”节点，将表单字段映射为prompt、aspectRatio、imageSize、format等参数。

API Key、端点、模型ID等代码参数默认如下：API_ENDPOINT为aiplatform.googleapis.com，MODEL_ID为gemini-3-pro-image-preview，GENERATE_CONTENT_API为streamGenerateContent。

添加Code节点，处理输入的二进制图片数据，将其转换为Gemini所需的inlineData格式，并构造包含prompt、generationConfig（图片比例、尺寸、输出MIME类型）以及googleSearch工具的JSON请求体。

随后添加HTTP Request节点，方法为POST，URL拼接为 https://{{API_ENDPOINT}}/v1/publishers/google/models/{{MODEL_ID}}:{{GENERATE_CONTENT_API}}，认证选择之前创建的OAuth客户端凭证，Query中传入API Key，Body填入Code节点输出的data。

使用If节点判断返回结果中的inlineData是否存在，存在则添加“Convert to File”节点，将Base64字符串转为文件，文件名可用当前时间戳加格式后缀，MIME类型取自返回数据。

测试时可以尝试“文生图”或“图生图”，例如绘制天气预报与穿衣指南图，或进行手绘风格转换。

接入Veo3.1（视频生成）

Veo3.1的工作流同样参考Vertex AI Studio提供的代码参数。添加表单节点，配置视频描述、比例（9:16或16:9）、时长（4秒、6秒或8秒）、是否生成音频以及分辨率（720p或1080p）。

再添加“Edit Fields（Set）”节点，将字段映射为prompt、aspectRatio、durationSeconds、generateAudio和resolution。相关代码参数（PROJECT_ID、LOCATION_ID、API_ENDPOINT、MODEL_ID）需根据实际项目信息填写。

Code节点逻辑与图像生成类似，遍历输入的二进制图片，构造Gemini需要的image格式（mimeType和bytesBase64Encoded），封装成JSON数据。

HTTP Request节点、If节点及后续文件处理步骤与图像流程基本一致，即可完成视频生成工作流的搭建。

以上就是基于N8N免费对接Gemini 3.0系列模型的全过程，从GCP账号注册、赠金领取，到三大模型的逐一接入，希望能帮助你快速打通自动化链路。

![](img/e54d629afe68961bc5c307c9e434f755.png)![](img/00c8bc423cbb76704a2482d34c615ab0.png)![](img/954e38521061ddeb1f83289ea20b7b9f.png)![](img/edd5c44d948ec1a6d04bc1a81078bb0f.png)

想白嫖谷歌云的 AI 能力，又不想写复杂代码？$300 的赠金额度加上 N8N，正好能帮你搭建一条零成本的顶级内容生产线。无论是文本、图片还是视频，全自动化基建今天就能搭起来。

第一部分：配置视频生成请求

要让 N8N 调用谷歌的视频生成模型，核心在于放置一个 HTTP 请求节点。

目标地址遵循这样的路径：projects/项目 ID/locations/区域/publishers/google/models/模型 ID。请求体里需要塞入提示词（prompt）以及要处理的图片数据。

参数层面，建议这样设置：
- 宽高比：由前端输入决定
- 生成数量：固定为 1
- 视频时长：由前端输入决定
- 人物生成：允许全部
- 是否打水印：关闭
- 是否附带安全原因说明：开启
- 是否生成音频：由前端输入决定
- 分辨率：由前端输入决定

认证方式沿用我们之前配置好的 OAuth 凭证，请求方法用 POST，正文直接绑定 $json.data。需要注意，这里调用的是 predictLongRunning 接口，意味着视频生成是异步进行的，不会立即返回结果。

第二部分：等待结果并轮询状态

视频生成不是瞬间完成的，所以要加入一个等待节点，给模型留出反应时间。

随后再添加一个 HTTP 请求节点，专门用来查询操作状态。地址依然是同一套项目、区域、模型标识，但末尾要拼接 fetchPredictOperation。鉴权同样选用之前的 OAuth 凭证，请求体里传入 operationName，值取 $json.name。

然后放一个判断节点，条件写成：{{ $json.done }} 为真。如果判断通过，就说明视频已经生成完毕，可以进入下一步。

第三部分：将 Base64 转成视频文件

拿到响应之后，使用“转换为文件”节点。操作选择“将 Base64 字符串写入文件”，Base64 输入字段指定为 response.videos[0].bytesBase64Encoded，输出文件字段命名为 data。

跑一次工作流测试，应该能顺利产出一个 file.mp4。

第七步：Google AI Studio — 获取 API Key 并体验

除了上面的云端搭建，也可以直接去 Google AI Studio（https://aistudio.google.com/）操作，效果和在谷歌云平台直接创建密钥是一样的。

进入 API Key 创建页面，给密钥起个名字，关联你已经在谷歌云平台建好的项目，复制生成的密钥即可。

拿到 Key 后，在平台上绑定它，挑选项目和对应的 Key，然后点击右侧模型选择开始体验。如果想在 N8N 里复用这个能力，点击页面右上角的“Get Code”，把代码贴到 N8N 的 HTTP Request 节点里就能直接调用。Build 功能也可以实际试一下，看看交互效果。

写在最后

整套方案的核心很简单：用谷歌云的 $300 赠金红利，靠 N8N 零成本搭起一流的内容生产线。

你现在已经掌握了目前最强的文本、绘图、视频自动化基础架构。别把它们仅仅当成测试用的 Demo，N8N 提供了极大的自由空间，谷歌提供了强大的算力弹药。工具已经交到你手里，接下来能组织出怎样惊艳的自动化流程，全凭你的想象力！

希望对你有帮助！