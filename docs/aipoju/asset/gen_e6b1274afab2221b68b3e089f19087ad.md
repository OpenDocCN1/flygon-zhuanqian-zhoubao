# 别再熬夜刷商机：n8n自动情报系统

很多人找机会的方式，还停留在手动翻动态、逐条看评论区。结果往往是：刚发现一个海外项目，别人已经跑完验证；刚看到一个技术热点，讨论已经降温。

前几天群里就有人感慨，某个国外AI产品已经火了很久，自己才后知后觉。要是早点看到，也许就能做类似方向。这个瞬间很真实：差距不一定来自能力，很多时候来自信息到手速度。

完整教程与文档入口：  
https://dir2jsejcct.feishu.cn/wiki/Pp6zwEBKgiR8HVkLK8lcCXarnef?from=from_copylink

## 为什么你总是慢半拍？

传统方式有三个明显短板：

第一，时间差。热点不会等人，等刷到时，红利可能已经被分完。

第二，噪声太多。平台上内容海量，真正有商业价值的信息占比很低，人工筛选非常耗神。

第三，判断困难。看到一个消息，很难快速判断它有没有需求、值不值得跟进，等想清楚，窗口又过去了。

所以，问题不是不够努力，而是缺少一套持续运行的自动化捕捉机制。

## 用n8n搭建海外情报雷达

这次要分享的，是一套可以直接落地的n8n自动化工作流。它并不是概念演示，而是围绕真实信息收集场景设计。

它能做几件事：

- 全天候运行，不用人工一直刷新。
- 自动整理多个海外信息源。
- 借助AI初步判断内容价值。
- 把低质量内容过滤掉，只保留值得关注的信息。
- 将结果写入Google Sheets，方便后续查看、追踪和二次加工。

## 四个重点平台，怎么盯？

**Product Hunt：新品发现**

系统会自动获取每日热门新品，包括产品名称、介绍、链接、点赞和评论等。它的价值在于帮你更快看到产品趋势，也能从表现较好的产品里总结可借鉴的模式。

**Reddit：真实需求挖掘**

重点观察r/smallbusiness等社区，捕捉类似“正在寻找方案”的表达。筛选时会优先保留点赞较高且发布时间较新的帖子。很多真实创业方向，其实就藏在这些用户抱怨和求助里。

**Hacker News：技术趋势判断**

自动收集每日热帖，再用Gemini等AI模型从技术趋势、市场痛点、商业模式、竞争情况等角度做1到10分评估，只保留6分以上的机会，并生成摘要和机会点说明。适合用来观察技术早期信号。

**X：传播源头追踪**

可以定向跟踪领域内关键账号、KOL和官方账号，收集推文及点赞、转发、评论等互动数据。很多新概念、新产品的扩散，往往先在这里出现苗头。

## 三步完成搭建

**第一步，准备工具**

需要准备两个免费工具：

1. n8n账号，免费版通常足够使用。
2. Google Sheets，用来保存抓取结果。

可以直接复制这两个表格模板：

原始内容表格：  
https://docs.google.com/spreadsheets/d/1NAslh8lGFMCXoG8LZ4R8bOx7qame2fPpRTn_oZiQhMY/edit?usp=sharing

X推文表格：  
https://docs.google.com/spreadsheets/d/1See-Vo4GqI378ZKlQeI6lPLK-I_vMxXo05qk6L6KLlU/edit?usp=sharing

**第二步，导入工作流**

进入n8n后台，选择Create Workflow，然后Import from File。将“收集原始内容.json”和“清洗Raw_X_Posts数据并写入Raw_Content表格.json”导入即可。

海外信息收集工作流下载：  
https://pan.baidu.com/s/1alhetgmxHNe4_xNHtbeMsQ?pwd=vdvb

**第三步，配置API**

工作流需要连接几个平台，所以要准备对应密钥。

**Product Hunt**

注册并登录Product Hunt，打开：  
https://api.producthunt.com/v2/oauth/applications

创建developer_token，然后在n8n的Product Hunt节点里填入当天产品接口所需Token。

**Reddit**

打开：  
https://www.reddit.com/prefs/apps

创建一个web app，redirect uri填写：  
http://localhost:5678/rest/oauth2-credential/callback

之后把Client ID和Client Secret填进n8n。

**X / Twitter**

通过Twitter.io API获取最新推文与互动数据。配置好接口后，n8n就能自动拉取目标账号内容。

**Google**

进入Google Cloud Console：  
https://console.cloud.google.com/welcome/new?inv=1&invt=Ab2ibA

新建项目，然后创建OAuth客户端ID：

- 授权重定向URI：http://localhost:5678/rest/oauth2-credential/callback
- 生成客户端密钥

再把Client ID和Client Secret填入n8n。  
最后启用Google Sheets API和Google Drive API。

## 真正的差距，是信息到达速度

当别人还在一条一条刷平台时，你的自动化系统已经在持续收集。

当别人还在凭感觉判断时，AI已经先给出初步价值分析。

当别人刚看到苗头时，你已经把线索整理进表格，可以马上验证。

这套系统并不是为了炫技，而是把信息获取变成可重复、可追踪、可扩展的流程。Airbnb、Instagram等产品的早期机会，很多都来自更早发现趋势。自动化情报网的意义，就是让你在下一次风向出现前，提前做好准备。

你最想自动盯住哪个海外平台？Product Hunt、Reddit、Hacker News，还是X？

你有没有因为知道得太晚，错过某个机会的经历？

你还希望这套系统继续帮你监控哪些内容？