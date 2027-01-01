# 把 AI 小工具当成网址发给朋友

# 把 AI 小工具当成网址发给朋友 #

今天 Google Antigravity 负责人 Varun Mohan 宣布，Antigravity 的所有用户都能直接在对话里把应用部署上线。

过去让 AI 写个小工具，最头疼的往往是「怎么让别人能打开」；现在只需在对话里说一句「做出来并发布」，AI 会把服务器、数据库、登录和网址都配好，最后回你一个 HTTPS 链接。

具体会自动配置什么：基于 Google Cloud Run 的托管服务、自定义 .cloud.run 地址、Cloud Firestore 持久数据库（默认按登录用户隔离读写权限）、Firebase Authentication 的 Google 登录；如果需要关系型数据库，也可以用 PostgreSQL（Firebase SQL Connect）。

进入方式有三种：在 Antigravity App 里把 **This Computer 切换到 Remote**、在命令行运行 **agy --remote-agent**、或者从手机端进。**注意：必须在 Remote Agents 会话里，本地会话里找不到这个功能。**

免费额度的准确边界：符合条件的**个人 Google AI Pro 或 Ultra 账号**，可以获得一个 Google 托管的免费 Starter Tier 项目，不需要信用卡、没有固定过期时间，每个项目最多 **10 个在线应用**。

以下四点需要特别注意，防止踩坑：

这 10 个名额不是 Antigravity 独有的，而是跟 Google AI Studio 等受支持的工具共用同一个 Starter Tier 项目配额。

免信用卡有资格门槛：根据官方文档，你当前不能有、历史上也不能有过付费 Cloud Billing 账户，而且账号活跃度和所在地区要达标；不符合条件的就得绑定标准计费项目。

Starter Tier 有硬性限制：只能单区域、缩容到 0、每个服务最多 1 个实例、没有启动 CPU 加速；即便之后绑定计费升级，Firestore 的每日配额上限也不会自动解除，需要到 Firebase 控制台单独升级数据库。

生产环境不要直接上：在控制台删除服务不会自动删除 .cloud.run 映射；如果改了网址，还得在对话里重新授权 Firebase Auth 的重定向域名，否则 Google 登录会失效。此外，官方也没对自动生成的安全规则做生产级承诺。

建议今晚只做一个自己会用的小工具试水，比如班级活动报名表、家庭食谱盒，用 Remote 会话发布后，把链接发给一个人，测试打开、存数据、重新访问这三步；别急着填真实手机号和收费信息。团队或企业账号能否享受同样免费额度，官方文档没有说明，不要按个人免费档去估算成本。
