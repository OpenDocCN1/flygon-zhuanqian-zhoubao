# 告别选题焦虑！Coze 与 n8n 自动化工作流全攻略（附源码）

> 来源：[https://ocnh25sxi8ai.feishu.cn/docx/HivZdh7IqoW7G3xlCmncPIhunSf](https://ocnh25sxi8ai.feishu.cn/docx/HivZdh7IqoW7G3xlCmncPIhunSf)

你好，我是小鱼，长期分享工作流实操干货！

你每天花大量时间“找选题”，这条路，可能走错了。

（先别急着反驳！听我把话说完）你是不是也这样：

+ **埋头“蹭经验”：** 每天强迫自己浏览几十个对标公众号，逐篇研读，生怕漏掉任何热点。

+ **盲目“摘抄”：** 看到顺眼的文章，立即「复制粘贴」到飞书，囤了很多，最后几乎不看。

+ **瞎“猜谜”：** 看到别人文章 10W+，你只能臆测——“大概是标题吸引人？”、“大概是切入角度独特？”

**结果呢？**

同一个热点，别人轻松拿下 10W+，你却只有 1K+。真正让内容“火”的要素，你始终摸不着头脑。

你把 80% 的精力都浪费在纯体力的“找题”工作里，收获的不过是些带有“幸存者偏差”的爆款，根本提炼不出规律。

这些又脏又累的活儿，本就不该由人工来完成。

所以，我（一名从数据分析跨行 AI 自媒体的从业者）花了些时间，打造了一套全自动化的“选题情报系统”。

[PRE0]

最终呈现：系统每天自动抓取多个公众号的文章，自动计算传播指数与热度评分，自动对比飞书历史数据并去重，自动生成带图表的 AI 分析报告，并将报告截图推送给我。

全过程无需人工干预。

本文重点聊聊，在完成这个“公众号竞品分析”需求时，这两款工具分别有何不同：

+ 搭建逻辑上有哪些差异？

+ 哪个更适合新手上手？

+ 哪个的“分析能力”更出色？

这是一篇超长实战教程，建议先收藏，再细读。（下面进入正文...）

整体思路非常简单，只有三个环节：

1. **抓取文章：** 借助 wechat2rss 将关注的公众号文章下载下来。

1. **数据分析：** 将文章写入飞书，通过 API 读取阅读量、点赞数，计算核心指标。

1. **AI 报告：** 让 AI 基于数据生成选题建议报告，最好还能生成图片。

不多废话，先从 n8n 开始说起！

## 准备工作

动手搭建工作流之前，以下五样工具是必须准备的。

### 0.1 核心数据源：Wechat2RSS 部署指南

首先得有一个稳定抓取公众号文章的工具。我选用的是 wechat2rss，它能把公众号内容转成 RSS 订阅源，方便后续处理。

#### 步骤 1：购买与激活

1. **访问官网**：wechat2rss.xlab.app。

1. **购买**：点击“私有化部署”，找到“套餐定价”（15 元/月）。

1. **付款**：扫码支付，备注栏务必填入你的 QQ 邮箱（或接收激活码的邮箱）。

1. **收码**：稍等几分钟，激活码（LIC_CODE）会发到你的邮箱。

[PRE1]

#### 步骤 2：下载与配置 （天坑所在）

1. **下载**：前往官网“私有化部署文档”，定位 Docker 部署章节。

[PRE2]

1. **新建文件夹**：在服务器或本地新建一个文件夹，路径示例：D:\wechat2rss。

[PRE3]

1. **放入文件**：将下载好的 doc**ker-com**pose.yml 放入该文件夹。

[PRE4]

[docker-compose.yml](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Eizzb4fLFoNpiNx87JNcresgnlf)

需要修改该文件中的

[PRE5]

[PRE6]

请按照我提供的内容填写

#### 步骤 3：启动服务

1. **保存**：确认 docker-compose.yml 已经保存。

1. **打开命令行**：按下 Win + R，输入 cmd，回车。

1. **进入目录**：在命令行中输入 cd D:\wechat2rss（替换为你自己的文件夹路径），回车。

1. **启动！**：在命令行中输入 docker-compose up -d，回车。

#### 步骤 4：使用与配置

1. **访问**：打开浏览器，访问 http://localhost:8080。

1. **设置**：在 rss_token 框中设置你的密码，点击确定。这就是后续访问 wechat2rss 所需的 token。

[PRE7]

**⚠️ 第一个注意点：wechat2rss 页面出现 "k param is wrong" 报错**

部署完成后，访问 http://localhost:8080 时，可能会看到页面提示 "k param is wrong, set it as RSS_TOKEN"。

> 🔍 关键知识点：服务端 Token 与浏览器 Token 的区别

> 这个错误意味着：浏览器请求中使用的 k 参数，与 wechat2rss 服务启动时配置的 RSS_TOKEN 环境变量不一致。网页上的输入框只能设置浏览器后续请求使用的 Token，无法修改服务端配置。

**解决方案：修改 docker-compose.yml 文件**

+ 停止 wechat2rss 容器（在命令行输入 docker compose down）。

+ 右键点击 docker-compose.yml 文件，选择用记事本打开。

+ 在 environment: 部分添加 RSS_TOKEN 环境变量：

[PRE8]

将以下内容复制进文件，并修改其中的 LIC_EMAIL、LIC_CODE、RSS_TOKEN

[PRE9]

+ 重新启动容器（docker compose up -d）。

+ 使用浏览器无痕模式（避免缓存干扰）访问 http://localhost:8080。

+ 在页面顶部的 RSS_TOKEN 输入框中，填入你在 docker-compose.yml 中设置的相同密码。

+ 点击“确定”，错误提示应会消失。

#### 步骤 5：最终验证与使用

1. **订阅（关键步骤）**：
+ **获取链接**：在微信“搜一搜”中找到要对标的文章，点进去，点击右上角“...”，选择“复制链接”。

[PRE10]

+ **添加订阅**：切回 wechat2rss 界面，在“订阅管理”输入框中粘贴刚才复制的文章链接，点击“订阅”。

[PRE11]

+ 重复此步骤，把所有要对标的博主都“甩”进去。

> 💡 Pro-Tip （天坑 #2：微信登录）

> 必须登录微信，才能抓取内容。但这里有个坑。

> 点击“微信账号”标签页，点击“登录微信账号”进行扫码。

> 你必须在手机上，使用“微信读书”App 内的扫一扫来扫这个码！用微信本体扫是无效的。

[PRE12]

1. **最后配置**：
+ 登录成功后，点击“服务配置”标签页。

[PRE13]

+ 向下滚动，勾选“RSS-HTTPS”。

+ 点击“保存”。

### 0.2 数据富集：“极致了”API

+ **目的：** 获取文章的阅读量、点赞数、转发数。

+ **获取 Key：** 登录 dajiala.com。

1. **获取 apikey**：登录后，将鼠标移至右上角头像，会出现下拉菜单，菜单最底部即是你的 apikey。

[PRE14]

### 0.3 数据仓库：飞书（Bitable）

+ **目的：** 用于存储和查询数据。

+ **路径：** 前往 飞书开放平台（open.feishu.cn）

[PRE15]

+ 创建一个企业自建应用（名称随意）

[PRE16]

点击“权限管理”，然后点击“开通权限”

[PRE17]

在弹出的页面中搜索“飞书多维表格”，勾选全部，点击右下角“确认开通权限”

[PRE18]

在“凭证和基础信息”页面，获取 App ID 和 App Secret。（这些将放入 n8n 的飞书节点中作为凭证）

[PRE19]

+ **获取 ID：** 创建一个多维表格，在浏览器地址栏的 URL 中，即可找到 Base ID（app_token，S404b*****）和 Table ID（tblY2m...）。

[PRE20]

### 0.4 公网穿透：Ngrok（Coze 专用）

+ **目的：** Coze 是云端服务，无法访问你本地的 localhost（Wechat2RSS）。Ngrok 的作用就是将你的 localhost 暴露到公网，供 Coze 使用。

+ **注意：** 在这套“航母”级工作流里，我（小鱼）提供的是一个集成了 n8n 和 Ngrok 的 docker-compose 懒人包，无需单独下载 Ngrok。

链接： https://pan.baidu.com/s/1RHZmwA-YYBfRCgS2Nn6dHQ?pwd=e9iz 提取码： e9iz

**保姆级启动步骤：**

1. **下载与解压**：
+ 从我提供的百度网盘链接中，下载“n8n+ngrok 懒人包”。

+ 解压到一个你记得住的路径（例如 D:\Docker\n8n-stack）。

1. **获取 Ngrok Token**：
[PRE21]

+ 访问 https://dashboard.ngrok.com/get-started/setup/windows。

[PRE22]

+ 在左侧找到 Your Authtoken，点击“复制”，拿到你的 API Key。

1. **配置 Token（关键！)**：
+ 在你的解压文件夹（D:\Docker\n8n-stack）中，找到 .env 文件。

[PRE23]

+ 用记事本打开，找到：

[PRE24]

+ 把刚复制的 API Key 粘贴到等号后面。

1. **启动！**：
+ 按下 Win + R，输入 cmd，打开命令行。

[PRE25]

+ 输入 cd D:\Docker\n8n-stack（替换为你自己的解压路径），回车。

[PRE26]

+ 输入 docker-compose up -d，回车。

+ 现在，你的 n8n 和 Ngrok 都已经运行起来了！

> 🔍 关键知识点（Ngrok 如何“链接”到 Wechat2RSS？）

> 右键点击同一文件夹中的 docker-compose.yml 文件，找到 ngrok: 服务下面的几行：”

[PRE27]

>

[PRE28]

[PRE29]

+ "http"：告诉 Ngrok “我要启动一个 HTTP 隧道”。

+ "host.docker.internal:8080"：告诉 Ngrok “这个隧道的目标是宿主机（host.docker.internal）的 8080 端口”。

> “所以，为什么能行？ 因为在【模块 0.1】中，你的 Wechat2RSS 已经运行在宿主机的 8080 端口上！这个 command 就把两者‘链接’起来了。”

+ **如何使用 Ngrok 链接？**

[PRE30]

1. 在浏览器访问 http://localhost:14040（即 ports 中映射的端口）。

1. 你会看到 Ngrok 的 Web 界面。它 Forwarding 对应的那个 https://....ngrok.io 链接...

1. ...这就是你 Wechat2RSS 的“公网马甲”！在 Coze 中，就用这个链接！

### 0.5 飞书：多维表格格式

[未命名多维表格](https://ocnh25sxi8ai.feishu.cn/base/IKGCbw92dak4QWs19kfcOuZanCb?from=from_copylink)

打开链接，点击... 然后点击创建副本

[PRE31]

## 一、N8N 工作流搭建

数据源就绪，接下来开始搭建 n8n 工作流。

[PRE32]

### 步骤 1：HTTP Request - 获取订阅列表

首先，需要从 wechat2rss 获取已订阅的公众号列表。

[PRE33]

1. 添加一个 HTTP Request 节点。

1. 配置节点参数：

+ **Method**: GET

+ **URL**:

http://host.docker.internal:8080/list?k=你的密码

> 💡 Pro-Tip（Docker 环境特别注意！）

> 如果你的 n8n 和 wechat2rss 都运行在 Docker 中，URL 中的主机名不能使用 localhost。必须使用 host.docker.internal，n8n 容器才能通过 Docker 网络访问宿主机的 8080 端口，进而访问 wechat2rss 服务。