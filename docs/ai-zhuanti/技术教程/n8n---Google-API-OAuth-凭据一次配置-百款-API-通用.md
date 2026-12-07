# n8n + Google API：OAuth 凭据一次配置，百款 API 通用

大家好，我是XXX，程序员出身的 AI 实践者，主攻 AI 智能体与 AI 编程方向。

在 n8n AI 智能体进阶系列的第五天，想跟大家聊聊一个高频卡点：配置 Google OAuth 授权时，你是否也曾遇到困难？

我曾为了调用 Google Sheets API 和 Google Drive API，在这个环节上反复碰壁、踩了不少坑。今天，就以 Google Sheets API 为例，手把手带你走通 Google API 授权的全流程。

本文纯属学习笔记，供大家参考。

本期你将掌握：

- 在 Google Cloud Console 中新建项目的方法
- 如何开启所需的 API 与服务（一次搞定 Google 各类 API）
- 创建 OAuth 客户端凭据的步骤
- 将 Google OAuth 凭据接入 n8n 的配置方式

配套飞书文档：https://y1wlzvhuwaa.feishu.cn/wiki/MQqXwfi6Lin8F4k9UPfcD5S2ntc?from=from_copylink

---

### 飞书文档内容

玩转 n8n 之⑥：n8n × Google API 手把手从 0 到 1 搞定 OAuth 凭据，一次配置，百款通用

提醒：网络问题请自行解决。

大家好，我是XXX，程序员转型的 AI 实践者，专注 AI 智能体和 AI 编程。

配置 Google OAuth 授权时，是否遇到过阻碍？

我曾因 Google Sheets API、Google Drive API 的使用在这个环节上耗时良久、经历诸多坑点。

今天，以 Google Sheets API 为例，带你完成 Google API 授权配置。

下文为学习记录，仅供参考！

本期学习重点：

如何创建 Google Cloud Console 项目？

如何启用 API 和服务？一键覆盖 Google 的各项 API 与服务

如何创建 OAuth 客户端授权凭据？

如何把 Google OAuth 授权凭据配置进 n8n 凭据列表？

第一步：Google Cloud Console

打开 Google 云控制台：https://console.cloud.google.com

如果你此前已有项目，看到的界面会和我类似。

新建项目

新建一个名为 n8n Demo 的项目，方便统一管理相关 API。

填写项目名称后确认即可。

选中项目

返回控制台，切换到刚创建的 n8n demo 项目。

第二步：API 与服务

查看已启用的 API 和服务

探索丰富的 API 资源库

例如 Google Sheets、Google Docs、Google Drive 等。

以下以 Google Sheets 为例，在库中搜索该服务。

查看已启用的 API 和服务列表。

启用新的 API 与服务，搜索目标项。

点击“启用”按钮。

进入 API/服务页面，确认已启用的服务清单。

使用 YouTube 时，需要额外启用 YouTube Data v3 及分析服务。

创建凭据

填写表单

从 n8n 获取重定向 URI：打开你的 n8n 网站，进入 Personal 菜单，选择 Create Credential。

以 Google Sheets Account 为例，参照界面填写。

OAuth 重定向 URL（回调地址）需同步到 Google API 平台。

表单设置：

应用类型：Web 应用

名称：自定义

重定向 URI：使用 n8n 提供的地址

其余参数保持默认，点击“创建”。

⚠️ 重要提醒：创建完成后立即复制密钥，因为只会展示一次。

创建后，凭据列表中可管理（修改、删除），但无法再次查看密钥。

设置 OAuth 权限请求页面

选择“客户端”菜单，点击“创建客户端”。

按要求逐项填写。

填写用户名与用户支持电子邮箱，

授权网域：填写你的 n8n 域名，其余保持不变，点击保存。

⚠️ 注意：生成成功后，务必妥善保存密钥，仅显示一次，后续多次用到。

若你是 n8n 本地部署，需要使用内网穿透域名。

内网穿透配置可参考：玩转 n8n 之⑤：ngrok，一个简单的内网穿透方案

第三步：新增凭据

以 Google Sheets 为例。

完成填写后，点击 Sign in Google 进行授权。

至此，Google Sheets API 配置完成。

第四步：总结

细心的你可能已发现，我们配置了项目之后，后续若要使用 Google 的其他 API，只需在同一项目中启用对应的 API 和服务，用户凭证保持不变，无需重复配置。

参考 N8N 官方文档：Google OAuth2 single service