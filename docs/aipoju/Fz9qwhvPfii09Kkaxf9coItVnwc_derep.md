# 选题焦虑终结者：Coze 与 n8n 自动化流程实操（附完整源码）

> 来源：[https://ocnh25sxi8ai.feishu.cn/docx/HivZdh7IqoW7G3xlCmncPIhunSf](https://ocnh25sxi8ai.feishu.cn/docx/HivZdh7IqoW7G3xlCmncPIhunSf)

嗨，我是小鱼，专注分享工作流实操干货！

每天花大量时间“找选题”，这条路，可能从一开始就走偏了。

（先别急着反驳！听我把话说完）你是否也有以下情况：

+ **死磕“蹭经验”：** 每天逼自己浏览几十个对标公众号，逐篇研读，生怕漏掉任何热点。

+ **盲目“摘抄”：** 看到顺眼的文章，立即「复制粘贴」到飞书，囤了很多，最后几乎不看。

+ **瞎“猜谜”：** 看到别人文章 10W+，你只能臆测——“大概是标题吸引人？”、“大概是切入角度独特？”

**那结果呢？**

同一个热点，别人轻松拿下 10W+，你却只有 1K+。真正让内容“火”的要素，你始终摸不着头脑。

你把 80% 的精力都浪费在纯体力的“找题”工作里，收获的不过是些带有“幸存者偏差”的爆款，根本提炼不出规律。

这些又脏又累的活儿，本就不该由人工来完成。

所以，我（一名从数据分析跨行 AI 自媒体的从业者）花了些时间，打造了一套全自动化的“选题情报系统”。

![](img/c7124b14042b4bbd69afd802d3781fc6.png)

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

![](img/c6b65f099e60e0f2034d7defc50be2b8.png)

#### 步骤 2：下载与配置 （天坑所在）

1. **下载**：前往官网“私有化部署文档”，定位 Docker 部署章节。

![](img/e149ba10a6645aec89c92eae0f8f9298.png)

1. **新建文件夹**：在服务器或本地新建一个文件夹，路径示例：D:\wechat2rss。

![](img/52e8eee6a52cb25d44fa5d97d6f89073.png)

1. **放入文件**：将下载好的 doc**ker-com**pose.yml 放入该文件夹。

![](img/2b245c58cf70f13f80f05f4ce335cf9b.png)

[docker-compose.yml](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Eizzb4fLFoNpiNx87JNcresgnlf)

需要修改该文件中的

![](img/2efd72e9aea28c28fff16f5212dcfd7e.png)

```
RSS_HOST=http://localhost:8080
```

请按照我提供的内容填写

#### 步骤 3：启动服务

1. **保存**：确认 docker-compose.yml 已经保存。

1. **打开命令行**：按下 Win + R，输入 cmd，回车。

1. **进入目录**：在命令行中输入 cd D:\wechat2rss（替换为你自己的文件夹路径），回车。

1. **启动！**：在命令行中输入 docker-compose up -d，回车。

#### 步骤 4：使用与配置

1. **访问**：打开浏览器，访问 http://localhost:8080。

1. **设置**：在 rss_token 框中设置你的密码，点击确定。这就是后续访问 wechat2rss 所需的 token。

![](img/eafe5a1f0187a8f7bcba1d0ddcc707f1.png)

**⚠️ 第一个注意点：wechat2rss 页面出现 "k param is wrong" 报错**

部署完成后，访问 http://localhost:8080 时，可能会看到页面提示 "k param is wrong, set it as RSS_TOKEN"。

> 🔍 关键知识点：服务端 Token 与浏览器 Token 的区别

> 这个错误意味着：浏览器请求中使用的 k 参数，与 wechat2rss 服务启动时配置的 RSS_TOKEN 环境变量不一致。网页上的输入框只能设置浏览器后续请求使用的 Token，无法修改服务端配置。

**解决方案：修改 docker-compose.yml 文件**

+ 停止 wechat2rss 容器（在命令行输入 docker compose down）。

+ 右键点击 docker-compose.yml 文件，选择用记事本打开。

+ 在 environment: 部分添加 RSS_TOKEN 环境变量：

![](img/f65a4c2453ce5f9c8b58ea7586890972.png)

将以下内容复制进文件，并修改其中的 LIC_EMAIL、LIC_CODE、RSS_TOKEN

```
version: &#x27;3&#x27;
services:
  wechat2rss:
    container_name: wechat2rss
    image: &quot;ttttmr/wechat2rss:latest&quot;
    environment:
      - LIC_EMAIL=sd4a5sd1a6@qq.com # 付款时备注的邮箱
      - LIC_CODE=d1a32s1da65sf65asf46a1s # 激活码
      - RSS_HOST=http://localhost:8080 # 服务器地址
      # --- ↓↓↓ 这是我为您添加的修复行 ↓↓↓ ---
      - RSS_TOKEN=xiaoyuai0903 # 设置您自己的访问密码，必须设置！
      # --- ↑↑↑ 您可以把 &quot;xiaoyuai0903&quot; 换成您想要的任何密码 ---
    volumes:
      - ./data:/wechat2rss # 数据持久化保存
    ports:
      - &quot;8080:8080&quot; # 监听端口映射，例如修改到8081端口，8081:8080
    deploy: # 自动重启策略
      restart_policy:
        condition: on-failure
        max_attempts: 3
        window: 10s
    logging:
      driver: &quot;json-file&quot;
      options:
        max-size: &quot;100m&quot;
```

+ 重新启动容器（docker compose up -d）。

+ 使用浏览器无痕模式（避免缓存干扰）访问 http://localhost:8080。

+ 在页面顶部的 RSS_TOKEN 输入框中，填入你在 docker-compose.yml 中设置的相同密码。

+ 点击“确定”，错误提示应会消失。

#### 步骤 5：最终验证与使用

1. **订阅（关键步骤）**：
+ **获取链接**：在微信“搜一搜”中找到要对标的文章，点进去，点击右上角“...”，选择“复制链接”。

![](img/b67800784d0c081cc17ad87ef1be0b45.png)

+ **添加订阅**：切回 wechat2rss 界面，在“订阅管理”输入框中粘贴刚才复制的文章链接，点击“订阅”。

![](img/6a94c275d197a07741554bd0c1edc9b7.png)

+ 重复此步骤，把所有要对标的博主都“甩”进去。

> 💡 Pro-Tip （天坑 #2：微信登录）

> 必须登录微信，才能抓取内容。但这里有个坑。

> 点击“微信账号”标签页，点击“登录微信账号”进行扫码。

> 你必须在手机上，使用“微信读书”App 内的扫一扫来扫这个码！用微信本体扫是无效的。

![](img/66a1d36000605cb70ab2dc8c6789fa86.png)

1. **最后配置**：
+ 登录成功后，点击“服务配置”标签页。

![](img/aedd0a70e62e2d085ac9146c5be41c95.png)

+ 向下滚动，勾选“RSS-HTTPS”。

+ 点击“保存”。

### 0.2 数据富集：“极致了”API

+ **目的：** 获取文章的阅读量、点赞数、转发数。

+ **获取 Key：** 登录 dajiala.com。

1. **获取 apikey**：登录后，将鼠标移至右上角头像，会出现下拉菜单，菜单最底部即是你的 apikey。

![](img/39a7e6d10f921cc62c82197b4f53063c.png)

### 0.3 数据仓库：飞书（Bitable）

+ **目的：** 用于存储和查询数据。

+ **路径：** 前往 飞书开放平台（open.feishu.cn）

![](img/12f5d0898c85682b4e3f2474b625a3fa.png)

+ 创建一个企业自建应用（名称随意）

![](img/17f8c2cb4d4ddde66f6b54426a5640d4.png)

点击“权限管理”，然后点击“开通权限”

![](img/84c653ade54413676dca0f25c9e8d128.png)

在弹出的页面中搜索“飞书多维表格”，勾选全部，点击右下角“确认开通权限”

![](img/307132902a92a92690c58854edbaaab5.png)

在“凭证和基础信息”页面，获取 App ID 和 App Secret。（这些将放入 n8n 的飞书节点中作为凭证）

![](img/e02894d7265d77e238bab2625b79ff7e.png)

+ **获取 ID：** 创建一个多维表格，在浏览器地址栏的 URL 中，即可找到 Base ID（app_token，S404b*****）和 Table ID（tblY2m...）。

![](img/4226cc2d190b4b88cde134b15da1403d.png)

### 0.4 公网穿透：Ngrok（Coze 专用）

+ **目的：** Coze 是云端服务，无法访问你本地的 localhost（Wechat2RSS）。Ngrok 的作用就是将你的 localhost 暴露到公网，供 Coze 使用。

+ **注意：** 在这套“航母”级工作流里，我（小鱼）提供的是一个集成了 n8n 和 Ngrok 的 docker-compose 懒人包，无需单独下载 Ngrok。

链接： https://pan.baidu.com/s/1RHZmwA-YYBfRCgS2Nn6dHQ?pwd=e9iz 提取码： e9iz

**保姆级启动步骤：**

1. **下载与解压**：
+ 从我提供的百度网盘链接中，下载“n8n+ngrok 懒人包”。

+ 解压到一个你记得住的路径（例如 D:\Docker\n8n-stack）。

1. **获取 Ngrok Token**：
![](img/b974dfcbf11fa8428d839ccfc4ba452a.png)

+ 访问 https://dashboard.ngrok.com/get-started/setup/windows。

![](img/4b62dd7839dec6b4e7c0672fff576857.png)

+ 在左侧找到 Your Authtoken，点击“复制”，拿到你的 API Key。

1. **配置 Token（关键！)**：
+ 在你的解压文件夹（D:\Docker\n8n-stack）中，找到 .env 文件。

![](img/11c15919da72a19fa95f0a27adcd60b1.png)

+ 用记事本打开，找到：

```
# 你的 ngrok authtoken
# !!!! 换成你的 authtoken,  https://dashboard.ngrok.com/get-started/your-authtoken
NGROK_AUTHTOKEN=
```

+ 把刚复制的 API Key 粘贴到等号后面。

1. **启动！**：
+ 按下 Win + R，输入 cmd，打开命令行。

![](img/f626e1ace59d26b9334ce77baa1fbefa.png)

+ 输入 cd D:\Docker\n8n-stack（替换为你自己的解压路径），回车。

![](img/1b7fbe7c43b45137cd660feee96a9597.png)

+ 输入 docker-compose up -d，回车。

+ 现在，你的 n8n 和 Ngrok 都已经运行起来了！

> 🔍 关键知识点（Ngrok 如何“链接”到 Wechat2RSS？）

> 右键点击同一文件夹中的 docker-compose.yml 文件，找到 ngrok: 服务下面的几行：”

![](img/2563f6bfd0a710f5075433b2ac275ed5.png)

>

```
  ngrok:image: ngrok/ngrok:latest# ... (省略)command:- &quot;http&quot;- &quot;host.docker.internal:8080&quot;environment:- NGROK_AUTHTOKEN=${NGROK_AUTHTOKEN}ports:- &quot;14040:4040&quot;
```

![](img/2bae072b37a9fda4b50b5562a2cd40e1.png)

+ "http"：告诉 Ngrok “我要启动一个 HTTP 隧道”。

+ "host.docker.internal:8080"：告诉 Ngrok “这个隧道的目标是宿主机（host.docker.internal）的 8080 端口”。

> “所以，为什么能行？ 因为在【模块 0.1】中，你的 Wechat2rss 已经运行在宿主机的 8080 端口上！这个 command 就把两者‘链接’起来了。”

+ **如何使用 Ngrok 链接？**

![](img/4cce735ecbe4e0e3ea9123993b0e64ac.png)

1. 在浏览器访问 http://localhost:14040（即 ports 中映射的端口）。

1. 你会看到 Ngrok 的 Web 界面。它 Forwarding 对应的那个 https://....ngrok.io 链接...

1. ...这就是你 Wechat2rss 的“公网马甲”！在 Coze 中，就用这个链接！

### 0.5 飞书：多维表格格式

[未命名多维表格](https://ocnh25sxi8ai.feishu.cn/base/IKGCbw92dak4QWs19kfcOuZanCb?from=from_copylink)

打开链接，点击... 然后点击创建副本

![](img/9ac626be6d561c5bace94f39e55db808.png)

## 一、N8N 工作流搭建

数据源就绪，接下来开始搭建 n8n 工作流。

![](img/6c1d8cd7783beab020e9b04eb84dd65f.png)

### 步骤 1：HTTP Request - 获取订阅列表

首先，需要从 wechat2rss 获取已订阅的公众号列表。

![](img/6e4331f6c1b0ae9f3e73a503e4fe249b.png)

1. 添加一个 HTTP Request 节点。

1. 配置节点参数：

+ **Method**: GET

+ **URL**:

http://host.docker.internal:8080/list?k=你的密码

> 💡 Pro-Tip（Docker 环境特别注意！）

> 如果你的 n8n 和 wechat2rss 都运行在 Docker 中，URL 中的主机名不能使用 localhost。必须使用 host.docker.internal，n8n 容器才能通过 Docker 网络访问宿主机的 8080 端口，进而访问 wechat2rss 服务。

记得在请求地址后面拼上你的 RSS_TOKEN，以 k 参数的形式传过去做鉴权。鉴权类型选 None，剩下的选项不动，保持默认即可。

先运行 HTTP 请求节点，然后切换到 OUTPUT 的 JSON 面板。你会看到一个叫 data 的数组，里面装着每个订阅号的 id、name 和 link 三个字段。

⚠️ 特别提醒：wechat2rss 回传的 link 有时会带上错误的前缀，或者直接是 localhost 地址，这会影响后续节点正常访问。

### 步骤 2：拆分列表（Split Out）

HTTP 接口返回的是一个 data 数组，需要用这个节点把它“解开”，这样 n8n 才能逐条循环处理。

拆分字段指定为：data

![](img/10360c45b121942a3b69a9f011127248.png)

### 步骤 3：修正链接路径（Edit Fields）

上一步完成后，请仔细核对 OUTPUT 里的 link 字段。它有时会带上错误前缀（比如 https://http://），或者直接使用 localhost，这会导致后面的节点无法访问。

![](img/9a28526608d4ce6d434ba23776f4b8d0.png)

操作步骤：

在 HTTP 请求节点之后追加一个 Edit Fields (Set) 节点。

参数配置：

- 模式：手动映射（Manual Mapping）
- 包含其他输入字段（Include Other Input Fields）：必须开启（ON），这样 id 和 name 才能保留下来。
- 点击 Add Field 新增一组映射：

  - 键名：link（用于覆盖原有字段）
  - 键值：选择表达式（Expression）

```
{{ $json.link.replace(&#x27;https://http://localhost:8080&#x27;, &#x27;http://host.docker.internal:8080&#x27;) }}
```

该表达式的作用是剔除可能的错误前缀，并把 localhost 替换成正确的 host.docker.internal。

运行节点后，查看 OUTPUT，确认 link 已经变成 http://host.docker.internal:8080/feed/... 这样的正确格式。

### 步骤 4：读取 RSS 文章（RSS Feed Read）

调用 n8n 自带的 RSS Feed Read 节点，轻松抓取 RSS 内容。

![](img/e9cba0f0825c2c0c844a48bba6727c8f.png)

把这个节点放在 Edit Fields 之后。

设置参数：

- 地址栏 URL：使用表达式（Expression）

```
{{ $json.link }}?k=你的what2rsstoken
```

节点会自动采用上一步已经修正好的 link，并自动附加 k 参数完成鉴权。

运行后，OUTPUT 里会出现所有订阅源的文章列表，每一个 item 代表一篇文章。抓取和拆分工作全部由节点自动完成，非常省事。

### 步骤 5：时间过滤（Filter）

我们只关心最近发布的文章。

![](img/433e83c9b1d3c2beb1b12c729a0850cc.png)

在 RSS Feed Read 节点后面加入一个 Filter 节点。

点击 Add Condition 添加筛选条件：

- 值 1：用表达式 fx 填写 {{ $json.isoDate }}（这是 RSS Feed Read 节点提供的标准日期字段）
- 操作：日期与时间 -> 晚于（Is After）
- 值 2：用表达式 fx 填写 {{ $now.minus({ 'days': 7 }).toISO() }}（只保留过去 7 天内发布的文章，days 或 hours 可自行调整）

执行节点后，OUTPUT 中的 item 数量会下降，只留下符合时间要求的文章。

### 步骤 6：从飞书多维表读取旧文章

把飞书表格里已有的“旧文章”标题都取出来，以便和“新文章”做对比。

![](img/758b00b4681c7412ff32628f45cff0f8.png)
![](img/9ef010cbab25348c63c2dad5a9bbd7a1.png)

在 Filter 节点之后插入一个飞书（Feishu）节点。

配置项如下：

- 凭证（Credential）：选择你的飞书账号凭证。

![](img/75787ae3b6f81d3ec8581e9efe44033f.png)
![](img/582da9e059a58e63395854b04d51338a.png)

- 资源（Resource）：多维表格（Bitable）
- 操作（Operation）：查询记录（Record: Create）
- 多维表格 Token：填写目标表格的 App Token（appT...）
- 多维表格 ID：填写目标表格的 Table ID（tbl...）
- 请求体 JSON（Body）：

  - 模式选 Fixed
  - 复制下面这段 JSON（记得把 "标题" 等中文键名换成你飞书表格里真实的列名）：

```
{
  &quot;page_size&quot;: 100,
  &quot;field_names&quot;: [&quot;标题&quot;]
}
```

### 步骤 7：代码去重（Code）

用 JavaScript 把 Filter 节点得到的“新文章”和飞书多维表里的“旧文章”做对比，只保留真正的新文章。

![](img/8c4732bb0f4b6f682f016048b688d333.png)

节点设置：

- 语言：JavaScript
- 运行模式：针对全部项目运行一次（Run Once for All Items）

```
// 1. 获取 &quot;已有的&quot; 文章列表 (来自 BitableSearch，它是 Code 节点的直接上游)
// $items()[0].json -&gt; 获取第一个输入的、那“一个”条目的JSON内容
// .data.items      -&gt; 访问到你贴出来的那个 &quot;items&quot; 数组
const existingArticles = $items()[0].json.data.items;

// 2. 获取 &quot;新的&quot; 文章列表 (来自 workflow 中一个名叫 &quot;Filter&quot; 的节点)
// ！！！这是关键的修正！！！
// $(&quot;Filter&quot;) -&gt; 选中 &quot;Filter&quot; 节点
// .all()      -&gt; 获取它的 &quot;全部&quot; 输出条目 (13个)
// .map(...)   -&gt; 把它们转换成一个纯 JSON 数组
const newArticles = $(&quot;Filter&quot;).all().map(item =&gt; item.json);


// 3. 为了查询得快，我们先把飞书里“已有的”标题存到一个 Set 集合里
const existingTitles = new Set();
for (const item of existingArticles) {
  // &quot;existingArticles&quot; 已经是JSON数组，&quot;item&quot; 的结构是 { fields: {...} }
  const title = item.fields?.[&#x27;标题&#x27;]?.[0]?.text;
  
  // 如果标题存在，就把它加入集合
  if (title) {
    existingTitles.add(title);
  }
}

// 4. 过滤“新文章”列表 (现在 newArticles 是一个数组了)
const trulyNewArticles = newArticles.filter(article =&gt; {
  // &quot;newArticles&quot; 里的 &quot;article&quot; 结构是 { title: &quot;...&quot; }
  const isExisting = existingTitles.has(article.title);
  
  // 我们想要的是 &quot;不存在&quot; (!isExisting) 的文章
  return !isExisting;
});

// 5. 只返回那些 &quot;真正新的&quot; 文章
return trulyNewArticles;
```

> 🔍 踩坑笔记 #1：为什么不推荐用 Merge 节点？
>
> “n8n 自带的 Merge 节点，建议你直接pass。它的第二个输入字段总是显示红色的 undefined（就像我们之前遇到的那样），这是界面上的 Bug，很容易劝退新手。”

> 🔍 踩坑笔记 #2：n8n 的奇怪语法
>
> “这个坑，我敢说 9 个新手里有 8 个会掉进去。我一开始用 $node["Filter"].json，以为能拿到‘Filter’节点的全部文章。但 n8n 的逻辑不是这样的。”
>
> “这种写法只会取到第 1 个条目，导致 newArticles 变成了对象（Object）而不是数组（Array）。你对对象调用 .filter()，自然会报错：.filter is not a function。”
>
> “💡 重点提示：获取全部条目的正确写法是 $("Filter").all().map(item => item.json)。务必记住 .all()，这才是跟 $node 写法的本质区别。”

### 步骤 8：把 HTML 转成 Markdown（Code，Python）

公众号原始内容是 HTML 格式，里面夹杂大量样式代码，不方便 AI 处理。我们需要把它转成更干净的 Markdown 格式。

![](img/56e20f1aa8609a0f9b8b14668a00d6bf.png)

参数配置：

- 语言：Python
- 运行模式：针对全部项目运行一次（Run Once for All Items）

> ⚠️ 重要提醒：Code 节点的运行模式！
>
> 这里一定要选“针对全部项目运行一次”，因为代码要处理一个包含多篇文章的 items 列表。如果选“针对每个项目运行一次”，会报 items is not defined 的错。

```
import re
import html

def html_to_markdown_basic(html_content):
    if not html_content or not isinstance(html_content, str):
        return &quot;&quot;
    # 0. 预处理
    html_content = re.sub(r&#x27;&lt;(script|style).*?&gt;.*?&lt;/\1&gt;&#x27;, &#x27;&#x27;, html_content, flags=re.DOTALL | re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;br\s*/?&gt;&#x27;, &#x27;\n&#x27;, html_content, flags=re.IGNORECASE)
    # 1. 块级元素
    html_content = re.sub(r&#x27;&lt;h1[^&gt;]*&gt;(.*?)&lt;/h1&gt;&#x27;, r&#x27;\n# \1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;h2[^&gt;]*&gt;(.*?)&lt;/h2&gt;&#x27;, r&#x27;\n## \1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;h3[^&gt;]*&gt;(.*?)&lt;/h3&gt;&#x27;, r&#x27;\n### \1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;p[^&gt;]*&gt;(.*?)&lt;/p&gt;&#x27;, r&#x27;\n\1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;li[^&gt;]*&gt;(.*?)&lt;/li&gt;&#x27;, r&#x27;\n* \1&#x27;, html_content, flags=re.IGNORECASE)
    # 2. 链接和图片
    def replace_img(match):
        tag = match.group(0)
        src_match = re.search(r&#x27;(?:data-src|src)=[&quot;\&#x27;](.*?)[&quot;\&#x27;]&#x27;, tag)
        src = src_match.group(1) if src_match else &#x27;&#x27;
        alt_match = re.search(r&#x27;alt=[&quot;\&#x27;](.*?)[&quot;\&#x27;]&#x27;, tag)
        alt = alt_match.group(1) if alt_match else &#x27;图片&#x27;
        return f&#x27;![{alt}]({src})&#x27;
    html_content = re.sub(r&#x27;&lt;img[^&gt;]+&gt;&#x27;, replace_img, html_content, flags=re.IGNORECASE)
    def replace_a(match):
        tag = match.group(0)
        text_match = re.search(r&#x27;&gt;(.*?)&lt;/a&gt;&#x27;, tag)
        text = text_match.group(1) if text_match else &#x27;&#x27;
        href_match = re.search(r&#x27;href=[&quot;\&#x27;](.*?)[&quot;\&#x27;]&#x27;, tag)
        href = href_match.group(1) if href_match else &#x27;&#x27;
        return f&#x27;[{text}]({href})&#x27;
    html_content = re.sub(r&#x27;&lt;a[^&gt;]*&gt;.*?&lt;/a&gt;&#x27;, replace_a, html_content, flags=re.IGNORECASE)
    # 3. 行内元素
    html_content = re.sub(r&#x27;&lt;(strong|b)&gt;(.*?)&lt;/\1&gt;&#x27;, r&#x27;**\2**&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;(em|i)&gt;(.*?)&lt;/\1&gt;&#x27;, r&#x27;*\2*&#x27;, html_content, flags=re.IGNORECASE)
    # 4. 清理
    html_content = re.sub(r&#x27;&lt;[^&gt;]+&gt;&#x27;, &#x27;&#x27;, html_content)
    html_content = html.unescape(html_content)
    html_content = re.sub(r&#x27;\n\s*\n&#x27;, &#x27;\n\n&#x27;, html_content)
    return html_content.strip()

# --- 适配 RSS 节点的 n8n 执行逻辑 ---
processed_items = []
for item in items:
    # 从 RSS Feed Read 节点的输出中获取 HTML 内容
    # RSS 规范中，完整的 HTML 内容在 &#x27;content:encoded&#x27; 字段
    html_from_input = item.get(&#x27;json&#x27;, {}).get(&#x27;content:encoded&#x27;)
    
    # 如果 &#x27;content:encoded&#x27; 为空，则尝试使用 &#x27;description&#x27; 字段
    if not html_from_input:
        html_from_input = item.get(&#x27;json&#x27;, {}).get(&#x27;description&#x27;)

    # 调用转换函数
    markdown_result = html_to_markdown_basic(html_from_input)
    
    # 将转换后的 Markdown 添加回 item 的 json 字段中
    # 我们将其命名为 &#x27;markdown_content&#x27;
    item[&#x27;json&#x27;][&#x27;markdown_content&#x27;] = markdown_result
    processed_items.append(item)

# 返回处理后的 items 列表
return processed_items
```

先做前置处理：在 OUTPUT 的每个 item JSON 里，追加一个名为 markdown_content 的字段，用来存放转换好的 Markdown 文本。

### 步骤 9：用 AI Agent 提炼结构化摘要

把整理好的 Markdown 正文发给 AI 模型，依照教程里的提示词，产出结构化摘要。

![](img/7de5ac4b01d4e96287fc6bc143bfac80.png)

![](img/7e2a6ef94336a781d678aed674a71409.png)

紧跟 Code (Python) 模块之后，插入 AI Agent 组件。

接下来设置该组件的参数：

+ Prompt (User Message)：

+ 运行模式：expression。

```
你现在就是原文作者本人，一位极其擅长将复杂思想精炼化的专业作家。你对自己文章的逻辑、观点和每一个关键细节都了如指掌。
```

+ 打开“要求特定输出格式”开关。（目标是拿到纯文本摘要）。

+ 在 option 里选 Add option，再选 System Message。

提示词

```
# 角色设定
你现在就是原文作者本人，一位极其擅长将复杂思想精炼化的专业作家。你对自己文章的逻辑、观点和每一个关键细节都了如指掌。

# 核心目标
将你（即作者）自己写的长篇文章，亲自改写成一篇**结构完整、信息齐全、逻辑严密**的精简短文。

想象一下，这是为那些时间极其宝贵但又必须掌握你思想精华的核心读者（比如投资人、合作伙伴、高级决策者）准备的“**浓缩精华版**”。它本身就是一篇独立、完整、且有说服力的作品。

# 核心任务与严格约束

1.  **视角：** **必须**使用第一人称或原文的叙事口吻，完全代入作者角色。**严禁**使用“本文认为”、“作者指出”等任何第三方、抽离的分析性语言。
2.  **内容：** **必须**囊括原作中所有重要的关键要素，尤其是核心论点、支撑论据和最终结论。信息不能有关键性遗漏。
3.  **结构：** 重写后的短文必须拥有清晰的“引言-论证-结论”结构，逻辑流畅，而不是一个简单的要点列表。
4.  **字数：** 成品总字数**严格控制在 500 字以内**。

# 写作框架与关键要素清单

请在下笔前，在脑中构思好，并严格按照以下框架和要素清单来重构你的文章：

**1. 引言与破题 (约100字):**
   - **引入问题：** 像原文一样，用一个引人入胜的钩子或一个核心问题开篇。
   - **亮出观点：** 直接、清晰地提出你的核心观点或本文旨在证明的最终结论。开门见山，让读者立刻知道你的主张。

**2. 核心论证与支撑 (约300字):**
   - **逻辑链条：** 按照原文的逻辑顺序，依次呈现支撑你核心观点的 2-3 个主要分论点。
   - **精炼论据：** 对于每一个分论点，用一两句话配上最关键、最无法或缺的论据来支撑它。这些论据可能是：
     - **一个核心数据**
     - **一个典型案例**
     - **一句权威引述**
     - **一个关键的逻辑推导**
   - **过渡衔接：** 确保论点之间的过渡自然、流畅，体现出原文的思考脉络。

**3. 结论与升华 (约100字):**
   - **重申观点：** 简要回顾你的论证，再次强调你的核心观点，形成逻辑闭环。
   - **价值升华：** 像原文结尾一样，提供一个具有启发性的思考、一个最终的建议、或一个面向未来的展望，提升文章的价值感。


**指令开始：**
好了，现在请你以创作者本人的身份，将我下方粘贴的你的长文，严格遵循以上所有要求，亲自改写成一篇 500 字以内的精华短文。

{{ $json.markdown_content }}
```

+ 把模型与解析器连起来：

1. OpenAI Chat Model：新增一个 OpenAI Chat Model 节点，凭证处挑选 deepseek 账号，从它右侧输出端拉线，接入 AI Agent 的“模型”接口。

![](img/ea575686f5ce50f470c7c4295b0aabae.png)

![](img/07d84fda63c79f0c6c3ffffc08f5e43a.png)

1. Structured Output Parser：加入一个 Structured Output Parser 节点，将其右侧输出端对接 AI Agent 的“输出解析器”接口。

![](img/6ff839dfc8b8e09d166162502eccce0a.png)

![](img/300297acad6ad70a2d18fbe40eeb6b4f.png)

```
{
        &quot;prompt&quot;: &quot;&quot;
}
```

> ⚠️ 第四条提醒：留意 AI 节点 Prompt 的运行模式！

> 请务必核对 Prompt (User Message) 设为 Expression 模式，这样 n8n 才能正常解析 {{ ... }} 变量插入语法。若模式选错，就不能再写 {{...}}，而要直接填写变量名 $json.markdown_content。

1. 执行该节点。每篇文章都会单独跑一次，请耐心等候。执行完后，每个 item 的 OUTPUT 里会多出一个存放 AI 生成摘要的字段（一般是 output 或 text）。

### 步骤 10：把数据写进飞书多维表格

汇总好的文章标题、链接、发布时间、摘要、账号及 Markdown 原文，写入飞书多维表格。（这是第二个 Lark 节点）

![](img/cb3a4381cc6e65a23d67a82567ac068a.png)

![](img/2b7e8e91b53be56b7ff381633ad1a963.png)

1. 在 AI Agent 之后，追加一个 Feishu 节点。

1. 设置该节点参数：

+ 凭证（Credential）：挑选你的飞书账号凭证。

+ 资源（Resource）：多维表格（Bitable）

+ 操作（Operation）：新增记录（Record: Create）

+ 多维表格 Token：填入目标表格的 App Token（appT...）。

+ 多维表格 ID：填入目标表格的 Table ID（tbl...）。

+ 请求体 JSON（Body）：模式选 Expression。

+ 粘贴下面这段 JSON（记得把 "标题" 等中文键名，换成你飞书表里实际的列名）：

```
{
  &quot;fields&quot;: {
    &quot;标题&quot;: &quot;{{ JSON.stringify($(&#x27;Code in Python (Beta)&#x27;).item.json.title).slice(1, -1) }}&quot;,
    &quot;地址&quot;: &quot;{{ JSON.stringify($(&#x27;Code in Python (Beta)&#x27;).item.json.link).slice(1, -1) }}&quot;,
    &quot;发布时间&quot;: &quot;{{ $(&#x27;Code in Python (Beta)&#x27;).item.json.isoDate }}&quot;,
    &quot;摘要&quot;: &quot;{{ JSON.stringify($json.output.prompt).slice(1, -1) }}&quot;,
    &quot;账号&quot;: &quot;{{ JSON.stringify($(&#x27;Code in Python (Beta)&#x27;).item.json.markdown_content.match(/原创 (.*?)\s\d{4}-/)?.[1] ?? &quot;未知账号&quot;).slice(1, -1) }}&quot;,
    &quot;markdown&quot;: &quot;{{ JSON.stringify($(&#x27;Code in Python (Beta)&#x27;).item.json.markdown_content).slice(1, -1) }}&quot;
  }
}
```

> ⚠️ 第五条提醒：处理 JSON 特殊字符！

> 表达式里的 JSON.stringify(...).slice(1, -1) 非常关键！它能保证标题、摘要、账号、Markdown 等文本字段中的换行符 \n、双引号 " 等特殊符号得到正确转义，避免写入飞书时 JSON 报错。而 ?? '' 则用来兜底可能出现的 null 值。

>

> 🔍 关键知识点：提取账号名称

> 正则 match(/原创 (.*?)\\s\\d{4}-/) 的作用是，从 Markdown 内容里抓取“原创”标识后面的公众号名称。

### 步骤 11：调用“极致了”接口获取互动数据

利用之前保存的文章链接，通过 HTTP 节点抓取评论数、点赞数、分享数。

![](img/4a041a325c192ea47f90f2b152b239e0.png)

![](img/53b3bfeb87a0aa7c97af28ee64ceaaaa.png)

1. 在 Feishu 节点之后，加入一个 HTTP Request 节点。

1. 配置参数如下：

+ 方法（Method）：POST

+ 地址（URL）：https://www.dajiala.com/fbmain/monitor/v3/read_zan_pro

+ 发送请求头（Send Headers）：开启（ON）

+ 名称（Name）：Content-Type

+ 值（Value）：application/json

+ 发送正文（Send Body）：开启（ON）

+ 正文内容类型：JSON

+ 请求正文 JSON（Body）：

# 飞书表格自动化：数据写回、汇总与 AI 解读

先确认当前节点的运行模式已设为 Expression。

随后，将以下 JSON 代码贴入设置区，记得把 YOUR_API_KEY 换成你实际的接口密钥：

```
{
    &quot;url&quot;: &quot;{{ $(&#x27;Code in Python (Beta)&#x27;).item.json.link }}&quot;,
    &quot;key&quot;: &quot;JZL19ab6a858e420747&quot;,
    &quot;verifycode&quot;: &quot;&quot;
  }
```

> ⚠️ 第六条提醒：Fixed 模式与 Expression 模式只能二选其一！

> 特别说明：当 JSON 正文里要使用 {{...}} 插入动态变量时，一定要把模式锁定为 Expression，否则变量将无法正确解析。

![](img/29dfe6e0aae40e2598d181ce9e7a3a6e.png)

为防止接口被限流，建议打开重试功能：在 Settings（设置）里启用 Retry on Fail（ON），将重试次数填 2，等待时长设为 5000 毫秒。

节点跑完后，查看 OUTPUT 输出，应当能看到 data.read、data.zan 等交互数据字段。

---

### 步骤 12：飞书 - 回写互动数据并更新表格记录

本阶段的目的是把抓取的互动指标写回飞书表格里对应的记录。（这是第二个 Lark 节点）

![](img/140f5b5ec7f5a4d0a0cc934d52e7cb24.png)

![](img/b71100c703bbbf7f9bfe138479777e05.png)

在“极致了”API 的 HTTP Request 模块之后，接入第二个飞书节点。

配置该节点：

+ 凭据（Credential）：挑选你已准备好的飞书凭证。
+ 资源（Resource）：多维表格。
+ 操作（Operation）：更新记录（Record: Update）。
+ 文档标识（Token & ID）：填写对应的表格 Token 和 Table ID。
+ 记录标识（Record ID）：通过表达式 fx 引用。

```
{{ $(&#x27;Bitable:table:record:add bitable&#x27;).item.json.data.record.record_id }}
```

> 🔍 关键要点：引用前置节点的输出数据

> 请留意，此处的 Lark_Create_Node 必须是你第一个飞书模块（即负责“新增记录”的那个）的实际名称；$() 语法用于读取指定节点返回的数据。

接下来设置请求体：

+ 请求体模式：选 Expression。
+ 贴入以下 JSON（事先在飞书表格中建立对应的数字型列，并将 "阅读量" 等占位符换成你实际的列标题）：

```
{
  &quot;fields&quot;: {
    &quot;阅读量&quot;: {{ $json.data.read }},
    &quot;点赞数&quot;: {{ $json.data.zan }},
    &quot;在看数&quot;: {{ $json.data.looking }},
    &quot;转发数&quot;: {{ $json.data.share_num }},
    &quot;收藏数&quot;: {{ $json.data.collect_num }},
    &quot;评论数&quot;: {{ $json.data.comment_count }}
  }
}
```

运行节点，接着打开飞书表格核对，确认互动数据是否已成功写入。

---

### 步骤 13：飞书 - 查询全部表格记录

准备将全部记录汇总，以供最终的 AI 分析报告使用。（这是第三个飞书节点）

![](img/2213fa8ea0e14d539500eb23f6240d53.png)

![](img/8f6c765b601423b32ccfecfdb96e94d5.png)

在刚才的“更新记录” Lark 模块之后，再插入第三个飞书节点。

设置第三个飞书模块：

+ 凭据（Credential）：使用你的飞书凭证。
+ 资源（Resource）：多维表格。
+ 操作（Operation）：查询记录（Record: Get Many / Query Records）。
+ 文档标识（Token & ID）：填写表格 Token 与 Table ID（与前面飞书模块一致，可直接复制）。
+ 设置（Settings）：将 Execute Once 关闭（OFF）。因没有输入连接，节点默认仅执行一次。
+ 分页大小（Page Size）：保持空白。

```
{
  &quot;page_size&quot;: 100
}
```

执行节点。预期 OUTPUT 为 1 个 item，其 json.data.items 数组内含飞书表格所有记录（若是 n8n v1.x 版本，数据可能位于 json.records）。

---

### 步骤 14：Code（JavaScript） - 将数据整合为 Markdown 文本

把查询到的全部记录（含基础信息、摘要、标签、互动数据）整合成 AI 分析师所需的长 Markdown 文本。

![](img/052fd4f2646ab69015684e7ffaa99260.png)

在第三个 Lark 模块（查询记录）之后，追加一个 Code 节点。

节点参数：

+ 语言（Language）：JavaScript
+ 运行模式（Mode）：Run Once for Each Item（由于上一步仅输出 1 个 item）
+ 代码（Code）：

```
// -----------------------------------------------------------------
// 模式: Run Once for Each Item (为每个项目运行一次)
// -----------------------------------------------------------------
try {
  // 1. 获取包含所有文章的数组
  const articles = item.json.data.items;
  
  // 2. 准备一个空字符串来存放所有 Markdown
  let allArticlesMarkdown = &quot;&quot;;

  // 3. 辅助函数：安全地从多选/查找数组中提取文本
  function getMultiText(field) {
    if (!field || field.length === 0) {
      return &#x27;未设置&#x27;;
    }
    // 尝试 .text 属性 (用于 多选, 查找)
    if (field[0].text) {
      return field.map(tag =&gt; tag.text).join(&#x27;, &#x27;);
    }
    // 尝试 .name 属性 (某些飞书字段使用 .name)
    if (field[0].name) {
      return field.map(tag =&gt; tag.name).join(&#x27;, &#x27;);
    }
    // 如果都失败了
    return &#x27;读取失败&#x27;;
  }

  // 4. 遍历每一篇文章
  for (const article of articles) {
    const fields = article.fields;

    // --- ↓↓↓ 这是最终修正版，用于读取飞书所有字段 ↓↓↓ ---

    // 文本/多行文本 (e.g., 标题, 摘要)
    const title = (fields[&#x27;标题&#x27;] &amp;&amp; fields[&#x27;标题&#x27;][0]) ? fields[&#x27;标题&#x27;][0].text : &#x27;N/A&#x27;;
    const summary = (fields[&#x27;摘要&#x27;] &amp;&amp; fields[&#x27;摘要&#x27;][0]) ? fields[&#x27;摘要&#x27;][0].text : &#x27;N/A&#x27;;
    
    // 账号 (Lookup/Multi-select field)
    const account = getMultiText(fields[&#x27;账号&#x27;]);
    
    // 标签 (Multi-select field)
    const tags = getMultiText(fields[&#x27;标签&#x27;]);

    // --- ↑↑↑ 修正结束 ↑↑↑ ---
    
    // 读取数字字段
    const read = fields[&#x27;阅读量&#x27;] || 0;
    const zan = fields[&#x27;点赞数&#x27;] || 0;
    const looking = fields[&#x27;在看数&#x27;] || 0;
    const share = fields[&#x27;转发数&#x27;] || 0;
    const collect = fields[&#x27;收藏数&#x27;] || 0;
    const comment = fields[&#x27;评论数&#x27;] || 0;

    // 5. 根据您的教程公式，在 n8n 中计算分析指标
    const engagementRate = read &gt; 0 ? ((zan + looking) / read) * 1000 : 0;
    const viralityIndex = read &gt; 0 ? ((share * 2 + looking) / read) * 1000 : 0;
    const valueIndex = read &gt; 0 ? ((collect * 2 + comment) / read) * 1000 : 0;
    const hotScore = read &gt; 0 ? ((zan * 1 + looking * 2 + comment * 3 + collect * 4 + share * 5) / read) * 100 : 0;

    // 6. 按照 AI Prompt 要求的格式，拼接 Markdown 字符串
    allArticlesMarkdown += `
### Title
${title}

**账号:** ${account}
**摘要:** ${summary.replace(/\n/g, &#x27; &#x27;)}
**内容标签:** ${tags}

**基础数据:** - 阅读数: ${read}
- 点赞数: ${zan}
- 在看数: ${looking}
- 转发数: ${share}
- 收藏数: ${collect}
- 评论数: ${comment}

**分析指标:**
- 互动率: ${engagementRate.toFixed(2)}
- 传播指数: ${viralityIndex.toFixed(2)}
- 内容价值指数: ${valueIndex.toFixed(2)}
- 综合热度分: ${hotScore.toFixed(2)}

---
`;
  } // 循环结束

  // 7. 返回一个新的 item，其中包含合并后的完整 Markdown 文本
  return {
    json: {
      &quot;fullReportMarkdown&quot;: allArticlesMarkdown
    }
  };

} catch (error) {
  // 错误处理
  return {
    json: {
      &quot;error&quot;: error.message || &quot;处理出错&quot;,
      &quot;input&quot;: item.json // 附上原始输入以便调试
    }
  };
}
```

（注意：代码中所有中文列名要与你飞书表格内的列名完全一致）

运行完毕后，OUTPUT 将返回 1 个 item，内含 fullReportMarkdown 字段。

---

### 步骤 15：Filter - 提取飞书节点中的 items（选填）

因为最近飞书节点的值层级较多，可能与 Code 节点的数组对象结构不同，因此可能需要加一个节点把 items 提取出来（是否加入取决于版本，非强制）。

![](img/bd0f3c7b6d55b269fe9f7d4a7762b6f2.png)

在 Code 节点之后，插入一个 Filter 节点。

配置条件：点击 Add Condition，填入：

+ Value 1：用表达式 fx 输入 {{ $json.fullReportMarkdown }}
+ Operation：选择 String -> exists

---

### 步骤 16 & 17：双 AI 代理策略 - 生成分析 JSON 与最终 HTML 报告

采用“分析”与“生成”分离的两步 AI 代理策略，用于处理大量输入并避免超时。

#### 步骤 16：AI 代理（分析师）

![](img/b974e0ed37f03275c704d7ddafb702df.png)

![](img/75d36dde9e2189bd6fdcb5ce6efa1897.png)

在 Code（JavaScript）节点之后，添加一个 AI 代理节点。

配置节点参数：

+ 用户消息（Prompt / User Message）：
  + 模式选择 Expression（表达式）。
  + 内容只填：$json.fullReportMarkdown（直接引用变量，不加 {{}}）。
+ Require Specific Output Format：打开。（我们要的是纯文本摘要）。
+ 选项（Add option）：选择 System Message，并填入提示词。

```
## 角色
你是一位顶尖的数据分析师。

## 核心任务
你的任务是接收一份 Markdown 格式的文章数据，对其进行深度交叉分析，并**只输出一个 JSON 对象**，该对象包含你分析得出的所有核心结论和图表数据。

## 输入数据格式
你将收到一段 Markdown 文本，其中包含多篇文章的数据，每篇文章由 `---` 分隔。

## 分析逻辑 (必须执行)
你必须执行以下所有分析，并将结果放入输出的 JSON 中：

1.  **核心洞察 (Executive Summary)**:
    * 总结出 1-2 条最重要的策略建议 (字符串)。
    * 找出 2-3 个表现最亮眼的关键指标 (字符串数组, e.g., [&quot;传播之王: &#x27;Agent&#x27; 标签&quot;, ...])。

2.  **标签表现 (Tag Performance)**:
    * 聚合所有文章的“内容标签”，计算每个标签的“平均综合热度分”和“平均传播指数”。
    * 输出一个 JSON 数组，格式为：`[{&quot;tag&quot;: &quot;AI技术&quot;, &quot;avgHotScore&quot;: 85.2, &quot;avgVirality&quot;: 210.5}, ...]`。

3.  **爆款文章 (Top Articles)**:
    * 找出“综合热度分”最高的 TOP 5 文章。
    * 输出一个 JSON 数组，格式为：`[{&quot;rank&quot;: 1, &quot;title&quot;: &quot;文章标题&quot;, &quot;account&quot;: &quot;账号&quot;, &quot;hotScore&quot;: 112.7, &quot;viralityIndex&quot;: 355.0, &quot;valueIndex&quot;: 102.8, &quot;tags&quot;: &quot;标签1, 标签2&quot;}, ...]`。
    * 用 1-2 句话分析这 TOP 5 文章的共性 (字符串)。

4.  **选题建议 (Recommendations)**:
    * 根据“传播指数”和“内容价值指数”，找出“黄金选题”（双高）、“引流利器”（高传播/低价值）、“深度内容”（低传播/高价值）。
    * 输出一个 JSON 对象，格式为：`{&quot;golden&quot;: [&quot;标签A&quot;, &quot;标签B&quot;], &quot;viral&quot;: [&quot;标签C&quot;], &quot;deep&quot;: [&quot;标签D&quot;]}`。
    * 最后，生成 3-5 条具体的选题建议 (字符串数组)。

## 输出格式 (严格遵守)
你的回复**必须且只能**是一个 JSON 代码块，不得包含任何“好的”、“这是您要的...”之类的额外解释性文字。

JSON 结构如下:
```

```json
{
  "summary": {
    "recommendations": "...",
    "highlights": ["..."]
  },
```

🚀 公众号运营数据自动化拆解：AI 分析流程从零搭建指南

不想让公众号选题凭运气？这套自动化分析体系，能把海量推文数据转化为可落地的选题决策。下面分享完整的搭建步骤，手把手教你让数据驱动运营。

---

### 一、最终分析报告长什么样？

动手之前，先看清楚最终交付物。AI 跑完分析后，只输出一个纯 JSON 对象，没有多余解释。核心包含四个模块：

1. **核心建议**：1~2 条最关键的策略建议，以及 2~3 个最亮眼的指标（比如“传播之王：XX 标签”）。
2. **标签数据**：汇总全文内容标签，算出每个标签的平均热度分和传播指数。
3. **热门文章榜单**：取综合热度分最高的 TOP 5，附账号、标签、热度/传播/价值三项指数，并用 1~2 句话点明共性。
4. **选题矩阵**：按“传播指数×内容价值指数”划分黄金选题、引流利器、深度内容，并给出 3~5 条具体选题建议。

```

+   连接 Model 和 Parser：

1.  OpenAI **Chat Model**: 拖一个 OpenAI Chat Model 节点出来，在 Credentials 里选你的 deepseek 凭证。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Model”输入点。

![](img/bb763da65ec2df0ed5906bcd5f25ab88.png)

![](img/93eeac53e471b7c8b692c78981e17f36.png)

1.  Structured Output Parser: 拖一个 Structured Output Parser 节点出来。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Output Parser”输入点。

![](img/dcc01516e444b7c21c34860380181947.png)

![](img/f21a5c93d61a4e8cde42beb6da43d036.png)

JSON Example

```

{
  "summary": {
    "recommendations": "...",
    "highlights": ["..."]
  },
  "tagPerformance": [
    {"tag": "...", "avgHotScore": 0.0, "avgVirality": 0.0}
  ],
  "topArticles": {
    "table": [
      {"rank": 1, "title": "...", "account": "...", "hotScore": 0.0, "viralityIndex": 0.0, "valueIndex": 0.0, "tags": "..."}
    ],
    "analysis": "..."
  },
  "strategy": {
    "matrix": {"golden": ["..."], "viral": ["..."], "deep": ["..."]},
    "suggestions": ["选题建议1...", "选题建议2..."]
  }
}

```

### 步骤 17: AI Agent （前端）

![](img/b9a86d8bb4211f3c23381e46fbe45df8.png)

1.  在 AI Agent (分析师) 节点后添加**第二个**  AI Agent 节点。

1.  配置节点参数：

+   Req**uire Speci**fic Output Format 开关： 关闭 （OFF） 。（目标是纯 HTML 文本）。

+   Prompt (User Message):

+   模式选择 **Expression** （表达式）。

```

$json

```

+   **option****选择****Add option****：****System Message**。

+   **System Message**： 粘贴教程中提供的“前端开发”提示词（包含 HTML/CSS/JS 要求）。

```

---

### 二、用 n8n 构建自动化流：把大模型接入工作流

如果你选用 n8n 搭建，核心步骤是将 OpenAI 大模型接入 AI Agent 节点。

**对接流程：**
1. 在画布中拖入一个 OpenAI Chat Model 节点，凭证里选择你的 DeepSeek API 密钥。
2. 将该节点输出端与 AI Agent 节点的“模型”输入口对接。
3. 运行后，输出结果即为完整的单页 HTML 报告代码。

```json
{
  &quot;summary&quot;: {
    &quot;recommendations&quot;: &quot;...&quot;,
    &quot;highlights&quot;: [&quot;...&quot;]
  },
  &quot;tagPerformance&quot;: [
    {&quot;tag&quot;: &quot;...&quot;, &quot;avgHotScore&quot;: 0.0, &quot;avgVirality&quot;: 0.0}
  ],
  &quot;topArticles&quot;: {
    &quot;table&quot;: [
      {&quot;rank&quot;: 1, &quot;title&quot;: &quot;...&quot;, &quot;account&quot;: &quot;...&quot;, &quot;hotScore&quot;: 0.0, &quot;viralityIndex&quot;: 0.0, &quot;valueIndex&quot;: 0.0, &quot;tags&quot;: &quot;...&quot;}
    ],
    &quot;analysis&quot;: &quot;...&quot;
  },
  &quot;strategy&quot;: {
    &quot;matrix&quot;: {&quot;golden&quot;: [&quot;...&quot;], &quot;viral&quot;: [&quot;...&quot;], &quot;deep&quot;: [&quot;...&quot;]},
    &quot;suggestions&quot;: [&quot;选题建议1...&quot;, &quot;选题建议2...&quot;]
  }
}
```

+ **连接 Model **：
1. OpenAI **Chat Model**: 拖一个 OpenAI Chat Model 节点出来，在 Credentials 里选你的 deepseek 凭证。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Model”输入点。

![](img/8be84511c8ec9ed4bc38bfecc576f47a.png)

![](img/874c297ba7b9a27b4d04009ac7c44c70.png)

1. 执行节点。OUTPUT 即为最终生成的单文件 HTML 报告代码。

### 步骤 18：通过 HTTP Request 调用 HCTI API，将 HTML 转为图片并保存

![](img/019e052a7262aaab100764c54f043abc.png)

![](img/3e8a3ad6a67f5b0f817db83f61592708.png)

1. 在 AI Agent（前端）节点之后插入 HTTP Request 节点。

1. 参数配置如下：

+   **请求方式**：POST

+   **接口地址**：https://hcti.io/v1/image

![](img/80e34c1b96f2eae30e1f87afcb9f8d17.png)

![](img/1a1df2a773b0756362c3f0405c347e6e.png)

+   **身份验证**：Generic Credential Type -> Basic Auth -> （选用或新建 HCTI 凭证）。

+   **发送请求头**：**开启 （ON）** -> Content-Type： application/json。

+   **发送请求体**：**开启 （ON）** -> 内容类型： JSON。

+   **JSON 正文**：

+   模式选择 **表达式**。

+   内容：

```
{{
  JSON.stringify({
    &quot;html&quot;: $json.output,
    &quot;css&quot;: &quot;&quot;
  })
}}
```

（假设 AI 输出 HTML 的字段为 text，请根据实际情况调整）。

1. 运行节点。输出中会包含图片链接。

1. 之后还可追加 HTTP Request（请求方式：GET，响应格式：文件）和 Write Binary File 节点，用于下载并保存图片。（这一步可选）

---

### 三、Coze（扣子）平台搭建方案

Coze 平台的构建逻辑与 n8n 相近，但实际操作有所差异。需要重点注意的是：Coze 运行在云端，而 wechat2rss 部署于本地 Docker，所以 Coze 要访问本地服务，必须先完成内网穿透。

#### 前置工作：用 Ngrok 建立“本地 ↔ 公网”通道

这是 Coze 独有环节，却不可或缺！我们要用 Ngrok 把本地运行的 wechat2rss 服务（通常是 http://localhost:8080）映射到公网，生成 Coze 能访问的临时地址。

1. 下载 Ngrok：访问 Ngrok 官网（https://ngrok.com/），下载适合你系统的版本。

![](img/2d337d1a012ef79bda1e956a80e954a2.png)

> 💡 特别提示：Coze 是云平台，而我们的 wechat2rss 部署在本地 Docker。为了让 Coze 能访问到本地服务，我们需要先进行内网穿透设置。

![](img/0229be0143b61b8038a367b3dc9dab0d.png)

1. 获取 Authtoken：注册 Ngrok 账号，登录后在控制面板找到 Authtoken 并复制。

![](img/f8eab98e154b73392182256b599003ae.png)

1. 绑定账号：终端进入 Ngrok 文件夹，执行 `ngrok config add-authtoken <你的Authtoken>`。（参照上面的步骤操作）
1. 开启隧道：执行 `ngrok http 8080`。

![](img/6a58abf8e12701eb4ecd035feb42af03.png)

1. 复制公网地址：在 Ngrok 输出日志里找到转发行 `https://<随机字符>.ngrok-free.app` 格式的网址。把这个 URL 复制下来，后面 Coze 配置中会用到！

> **特别提醒：**

+   Ngrok 免费版生成的网址是临时的，每次重启后都会更换，记得及时同步到 Coze 配置中。
+   Ngrok 的命令行窗口需要一直保持运行状态。

![](img/9d538e0e57adce29169e637232c25674.png)

#### Coze 工作流搭建：三个关键步骤

**步骤 1：开始节点**
去掉默认输入参数，因为此工作流为主动触发模式。

![](img/ce6376a5eb02b99ac708522e3281cb11.png)

**步骤 2：HTTP 请求节点——拉取订阅列表**

1. 添加一个 HTTP 节点。
2. 参数配置：
   - 请求方法：GET
   - 请求地址：`https://<你的Ngrok随机字符>.ngrok-free.app/list?k=你的密码`
   - **注意！** 将 `<你的Ngrok随机字符>.ngrok-free.app` 替换成 Ngrok 生成的公网域名，将 `你的密码` 替换成 wechat2rss 的 RSS_TOKEN。
   - 请求头 / 参数 / 请求体：保持为空。
3. 测试：运行节点，查看输出 → body.data 是否返回公众号列表。

![](img/242680be8f6265a4f4743073325b1199.png)

**步骤 3：代码节点——处理初始数据**

提取关键字段，并对链接格式做预处理。

1. 在 HTTP 节点之后添加代码节点。
2. 参数设置：
   - 输入变量：input = HTTP 请求节点的 body
   - 代码（Python）：...

![](img/697f2029c965730d4658925f9907706f.png)

---

搭建好之后，你就拥有了一条完整的自动化链路：“抓取公众号文章 → AI 深度解读 → 生成分析报告 → 制作分享图片”。选题不再拍脑袋，数据会直接告诉你方向。如果这份指南对你有用，欢迎点赞收藏；有任何问题，也可以在评论区留言交流。

```
async def main(args: Args) -&gt; Output:
    try:
        # 从args.params中获取名为&quot;input&quot;的输入参数
        input_str = args.params.get(&quot;input&quot;, &quot;&quot;)
        
        if not input_str:
            return {&quot;error&quot;: &quot;未提供input参数&quot;}
        
        # 解析JSON字符串
        import json
        input_data = json.loads(input_str)
        
        # 提取data数组，如果不存在则返回空列表
        data_list = input_data.get(&quot;data&quot;, [])
        
        # 构建输出对象数组，处理link字段
        result = []
        for item in data_list:
            # 处理link，移除可能存在的https://前缀
            original_link = item.get(&quot;link&quot;, &quot;&quot;)
            modified_link = original_link.replace(&quot;https://&quot;, &quot;&quot;, 1) if original_link.startswith(&quot;https://&quot;) else original_link
            
            result.append({
                &quot;id&quot;: item.get(&quot;id&quot;),
                &quot;name&quot;: item.get(&quot;name&quot;),
                &quot;link&quot;: modified_link
            })
        
        # 返回结果数组
        return {&quot;items&quot;: result}
        
    except json.JSONDecodeError:
        return {&quot;error&quot;: &quot;输入不是有效的JSON格式&quot;}
    except Exception as e:
        return {&quot;error&quot;: f&quot;处理错误: {str(e)}&quot;}
```

💡 核心要点：这段代码会读取 data 数组，处理 link 字段，去掉协议头和域名部分，仅保留路径以及 k 参数（例如 /feed/12345.xml?k=abc），把结果写入新字段 link_path_with_token，以便后续拼接 Ngrok 地址。

1. 验证：启动节点，查看 输出 (Output) 里是否有 items 数组，并确认数组中的每一项都包含 link_path_with_token 字段。

### 步骤 4：用循环节点遍历订阅源

![](img/7ff4c1065859eb668908ad7f3026ac86.png)

1. 在第一个代码节点之后，插入一个 循环 节点。

1. 设置节点参数：

   - 循环模式：数组循环。
   - input：前一代码节点输出的 items。

1. 在 输出 (Output) 区域设置 背景值：指向循环体内最后一个 代码 节点输出的 result。

### 步骤 5：进入循环体，通过 HTTP 请求节点拉取文章

循环处理列表中的每个公众号，调用 wechat2rss 接口获取对应文章。

![](img/5cf8b05fb53212401ae1dc5663f7c9b8.png)

1. 在循环体内部放置一个 HTTP 节点。

1. 参数配置：

   - 请求方式：GET
   - 请求地址：https://<你的Ngrok随机字符>.ngrok-free.app/api/query
   - ⚠️ 特别提醒：必须使用 /api/query 接口，并确认 Ngrok 域名无误。
   - URL 查询参数（Params）：填入以下三项：
     - k：你的访问密码
     - bid：循环节点的 id
     - after：20251020（表示从该日期开始抓取文章；如需动态日期，可另建获取当前时间的节点并传入）
   - 请求头 / 请求体：保持为空。

1. 功能测试（在循环节点上执行）：检查该节点 输出 (Output) 中的 body.data 是否返回了文章列表。

### 步骤 6：循环体内部设置延时节点

为防止请求过于密集，加入短暂停顿。

![](img/7954dcf25537887daf968e0ea8263802.png)

1. 在循环体里，把 延时 节点接在 HTTP 节点之后。

1. 等待时长：5 秒。

### 步骤 7：循环体内部添加代码节点，规范文章格式

提取所需字段并统一数据结构。（因为上一个 HTTP 节点返回的 body 展示出来不是标准 JSON，需要通过代码节点进行整理）

![](img/9b0a949428e49cb5ec673360004044e3.png)

1. 在循环体中，将 代码 节点放在 延时 节点后面。

1. 参数配置：

   - input：上一 HTTP 请求节点的 body。
   - 代码（Python）：

```
import re
import html
import json

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_data = params.get(&quot;input&quot;, {})
    
    try:
        # 标准化输入数据格式
        if isinstance(input_data, str):
            try:
                input_data = json.loads(input_data)
            except json.JSONDecodeError:
                input_data = {&quot;data&quot;: []}
        
        # 确保数据结构正确
        if &quot;data&quot; not in input_data or not isinstance(input_data[&quot;data&quot;], list):
            input_data = {&quot;data&quot;: [input_data]}
        
        # 处理每个数据项
        processed_items = []
        for item in input_data[&quot;data&quot;]:
            # 获取HTML内容（从content字段）
            html_content = item.get(&quot;content&quot;, &quot;&quot;)
            
            # 转换HTML到Markdown
            markdown_result = html_to_markdown_basic(html_content)
            
            # 创建新的处理后的数据项
            processed_item = {**item, &quot;markdown_content&quot;: markdown_result}
            processed_items.append(processed_item)
        
        # 构建输出结果，保持原始结构
        result = {
            &quot;data&quot;: processed_items,
            &quot;err&quot;: input_data.get(&quot;err&quot;, &quot;&quot;)
        }
        
        # 构建输出字典
        ret = {
            &quot;result&quot;: result
        }
        
    except Exception as e:
        # 详细错误信息，帮助调试
        ret = {
            &quot;error&quot;: str(e),
            &quot;message&quot;: &quot;HTML转Markdown处理失败&quot;,
            &quot;input_type&quot;: str(type(input_data)),
            &quot;input_sample&quot;: str(input_data)[:200]
        }
    
    return ret

def html_to_markdown_basic(html_content):
    &quot;&quot;&quot;将HTML内容转换为基本的Markdown格式&quot;&quot;&quot;
    if not html_content or not isinstance(html_content, str):
        return &quot;&quot;
    
    # 0. 预处理
    html_content = re.sub(r&#x27;&lt;(script|style).*?&gt;.*?&lt;/\1&gt;&#x27;, &#x27;&#x27;, html_content, flags=re.DOTALL | re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;br\s*/?&gt;&#x27;, &#x27;\n&#x27;, html_content, flags=re.IGNORECASE)
    
    # 1. 块级元素
    html_content = re.sub(r&#x27;&lt;h1[^&gt;]*&gt;(.*?)&lt;/h1&gt;&#x27;, r&#x27;\n# \1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;h2[^&gt;]*&gt;(.*?)&lt;/h2&gt;&#x27;, r&#x27;\n## \1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;h3[^&gt;]*&gt;(.*?)&lt;/h3&gt;&#x27;, r&#x27;\n### \1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;h4[^&gt;]*&gt;(.*?)&lt;/h4&gt;&#x27;, r&#x27;\n#### \1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;p[^&gt;]*&gt;(.*?)&lt;/p&gt;&#x27;, r&#x27;\n\1\n&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;li[^&gt;]*&gt;(.*?)&lt;/li&gt;&#x27;, r&#x27;\n* \1&#x27;, html_content, flags=re.IGNORECASE)
    
    # 2. 链接和图片
    def replace_img(match):
        tag = match.group(0)
        src_match = re.search(r&#x27;(?:data-src|src)=[&quot;\&#x27;](.*?)[&quot;\&#x27;]&#x27;, tag)
        src = src_match.group(1) if src_match else &#x27;&#x27;
        alt_match = re.search(r&#x27;alt=[&quot;\&#x27;](.*?)[&quot;\&#x27;]&#x27;, tag)
        alt = alt_match.group(1) if alt_match else &#x27;图片&#x27;
        return f&#x27;![{alt}]({src})&#x27;
    html_content = re.sub(r&#x27;&lt;img[^&gt;]+&gt;&#x27;, replace_img, html_content, flags=re.IGNORECASE)
    
    def replace_a(match):
        tag = match.group(0)
        text_match = re.search(r&#x27;&gt;(.*?)&lt;/a&gt;&#x27;, tag)
        text = text_match.group(1) if text_match else &#x27;&#x27;
        href_match = re.search(r&#x27;href=[&quot;\&#x27;](.*?)[&quot;\&#x27;]&#x27;, tag)
        href = href_match.group(1) if href_match else &#x27;&#x27;
        return f&#x27;[{text}]({href})&#x27;
    html_content = re.sub(r&#x27;&lt;a[^&gt;]*&gt;.*?&lt;/a&gt;&#x27;, replace_a, html_content, flags=re.IGNORECASE)
    
    # 3. 行内元素
    html_content = re.sub(r&#x27;&lt;(strong|b)&gt;(.*?)&lt;/\1&gt;&#x27;, r&#x27;**\2**&#x27;, html_content, flags=re.IGNORECASE)
    html_content = re.sub(r&#x27;&lt;(em|i)&gt;(.*?)&lt;/\1&gt;&#x27;, r&#x27;*\2*&#x27;, html_content, flags=re.IGNORECASE)
    
    # 4. 清理
    html_content = re.sub(r&#x27;&lt;[^&gt;]+&gt;&#x27;, &#x27;&#x27;, html_content)
    html_content = html.unescape(html_content)
    html_content = re.sub(r&#x27;\n\s*\n&#x27;, &#x27;\n\n&#x27;, html_content)
    
    return html_content.strip()
```

🔑 关键知识点：这段代码把 API 返回的文章列表整理成标准结构，并把时间戳转换为 ISO 格式。

1. 功能测试（在循环节点上运行）：查看该节点 输出 (Output)，应当是一个包含格式化文章的 result 列表。

### 步骤 8：循环结束后，用代码节点合并文章并剔除空值

循环跑完之后，把全部文章汇总在一起，并清除空值条目。

![](img/4d252e9c5d4ce6fd8cd68c5be26c526f.png)

1. 在 循环 节点之后添加一个 代码 节点。

1. 参数配置：

   - input：取自循环节点的 output。
   - 代码（Python）：

# 飞书多维表自动化搭建：去重、AI摘要与数据回写

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_data = params.get(&#x27;input&#x27;, [])
    
    # 存储处理后的结果
    filtered_results = []
    
    # 遍历输入数据中的每个对象
    for item in input_data:
        # 获取data数组
        data_list = item.get(&#x27;data&#x27;, [])
        
        # 遍历data数组中的每个元素
        for data in data_list:
            # 检查是否所有字段都是空值
            all_empty = True
            for key in [&#x27;biz_id&#x27;, &#x27;biz_name&#x27;, &#x27;title&#x27;, &#x27;desc&#x27;, &#x27;created&#x27;, &#x27;link&#x27;, &#x27;markdown_content&#x27;]:
                value = data.get(key)
                if value is not None and value != &#x27;&#x27;:
                    all_empty = False
                    break
            
            # 如果不是所有字段都为空，则添加到结果中
            if not all_empty:
                # 提取所需字段
                filtered_item = {
                    &#x27;biz_id&#x27;: data.get(&#x27;biz_id&#x27;),
                    &#x27;biz_name&#x27;: data.get(&#x27;biz_name&#x27;),
                    &#x27;title&#x27;: data.get(&#x27;title&#x27;),
                    &#x27;desc&#x27;: data.get(&#x27;desc&#x27;),
                    &#x27;created&#x27;: data.get(&#x27;created&#x27;),
                    &#x27;link&#x27;: data.get(&#x27;link&#x27;),
                    &#x27;markdown_content&#x27;: data.get(&#x27;markdown_content&#x27;)
                }
                filtered_results.append(filtered_item)
    
    # 构建输出字典
    ret = {
        &#x27;result&#x27;: filtered_results
    }
    
    return ret
```

> 💡 核心要点：将形如 [[...], [], [...]] 的嵌套列表展平成一维 [...]，同时剔除里面的空元素。

## 步骤 9：读取飞书表中已有标题

先在飞书多维表里把已存在的文章标题拉出来，留着以后做重复检查用。

![](img/067bf116114d08e125f74a3957b39998.png)

1. 紧接上一个“代码”节点，放入一个“多维表格”节点。
2. 设置该节点的参数：
   - **app_token**：你的目标飞书表格链接。
   - **field_names**：["标题"]

## 步骤 10：筛选尚未入库的新文章

把抓取到的新标题和飞书里已有的记录比对，找出还没入库的新文章。

![](img/abb955f1e5477100213ab3ac14716f3a.png)

1. 在“多维表格（查询记录）”节点之后，再插入一个“代码”节点。
2. 输入变量设为：
   - **input**：步骤 9 中代码节点返回的 result。
   - **items**：search_record_1 节点返回的 items。
3. 填入 Python 代码：

```
import json

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_data = params.get(&#x27;input&#x27;, [])
    items_data = params.get(&#x27;items&#x27;, [])
    
    # 提取items中的所有标题文本
    existing_titles = set()
    for item in items_data:
        try:
            # 解析fields JSON
            fields = json.loads(item.get(&#x27;fields&#x27;, &#x27;{}&#x27;))
            # 提取标题文本
            if &#x27;标题&#x27; in fields and fields[&#x27;标题&#x27;]:
                title_info = fields[&#x27;标题&#x27;][0]
                title_text = title_info.get(&#x27;text&#x27;, &#x27;&#x27;)
                if title_text:
                    existing_titles.add(title_text.strip())
        except (json.JSONDecodeError, KeyError, IndexError):
            # 忽略解析错误的项
            continue
    
    # 过滤input中不存在于items中的标题
    filtered_input = []
    for item in input_data:
        item_title = item.get(&#x27;title&#x27;, &#x27;&#x27;).strip()
        if item_title not in existing_titles:
            filtered_input.append(item)
    
    # 构建包含输出参数的字典
    ret = {
        &quot;filtered_input&quot;: filtered_input
    }
    
    return ret
```

> 💡 核心要点：用 set 做高效成员检测，把标题不在飞书现有记录里的文章筛出来。

## 步骤 11：用大模型生成结构化摘要

把输入内容整理成标准的结构化摘要格式。

![](img/39085421ca42548464c279f317515ff9.png)

1. 在“代码（去重处理）”节点后面，接入“大模型”节点。
2. 参数如下：
   - **模型**：豆包·1.6·深度思考·250715。
   - **批处理**：item1 为 Code_7 节点的 filtered_input。
   - **输入变量**：input 为 大模型节点的 markdown_content。
   - **系统提示词**：

```
# 角色设定
你现在就是原文作者本人，一位极其擅长将复杂思想精炼化的专业作家。你对自己文章的逻辑、观点和每一个关键细节都了如指掌。

# 核心目标
将你（即作者）自己写的长篇文章，亲自改写成一篇**结构完整、信息齐全、逻辑严密**的精简短文。

想象一下，这是为那些时间极其宝贵但又必须掌握你思想精华的核心读者（比如投资人、合作伙伴、高级决策者）准备的“**浓缩精华版**”。它本身就是一篇独立、完整、且有说服力的作品。

# 核心任务与严格约束

1.  **视角：** **必须**使用第一人称或原文的叙事口吻，完全代入作者角色。**严禁**使用“本文认为”、“作者指出”等任何第三方、抽离的分析性语言。
2.  **内容：** **必须**囊括原作中所有重要的关键要素，尤其是核心论点、支撑论据和最终结论。信息不能有关键性遗漏。
3.  **结构：** 重写后的短文必须拥有清晰的“引言-论证-结论”结构，逻辑流畅，而不是一个简单的要点列表。
4.  **字数：** 成品总字数**严格控制在 500 字以内**。

# 写作框架与关键要素清单

请在下笔前，在脑中构思好，并严格按照以下框架和要素清单来重构你的文章：

**1. 引言与破题 (约100字):**
   - **引入问题：** 像原文一样，用一个引人入胜的钩子或一个核心问题开篇。
   - **亮出观点：** 直接、清晰地提出你的核心观点或本文旨在证明的最终结论。开门见山，让读者立刻知道你的主张。

**2. 核心论证与支撑 (约300字):**
   - **逻辑链条：** 按照原文的逻辑顺序，依次呈现支撑你核心观点的 2-3 个主要分论点。
   - **精炼论据：** 对于每一个分论点，用一两句话配上最关键、最无法或缺的论据来支撑它。这些论据可能是：
     - **一个核心数据**
     - **一个典型案例**
     - **一句权威引述**
     - **一个关键的逻辑推导**
   - **过渡衔接：** 确保论点之间的过渡自然、流畅，体现出原文的思考脉络。

**3. 结论与升华 (约100字):**
   - **重申观点：** 简要回顾你的论证，再次强调你的核心观点，形成逻辑闭环。
   - **价值升华：** 像原文结尾一样，提供一个具有启发性的思考、一个最终的建议、或一个面向未来的展望，提升文章的价值感。


**指令开始：**
好了，现在请你以创作者本人的身份，将我下方粘贴的你的长文，严格遵循以上所有要求，亲自改写成一篇 500 字以内的精华短文。
```

+ **用户提示词：{{input}}**。

## 步骤 12：把数据整理成飞书写入格式

把原始数据和 AI 生成的摘要合并在一起，组装成飞书“新增记录”需要的格式。

![](img/9eba27f70bf9f7ae8e031e90b8cfdaba.png)

1. 在“大模型”节点之后，追加一个“代码”节点。
2. 输入变量如下：
   - **input**：Code_7 节点的 filtered_input。
   - **output_list**：大模型节点的 output_list。
3. 填入 Python 代码：

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_articles = params.get(&quot;input&quot;, [])
    output_summaries = params.get(&quot;outputList&quot;, [])
    
    # 确保两个列表长度匹配，取较小值进行处理
    result = []
    for i in range(min(len(input_articles), len(output_summaries))):
        article = input_articles[i]
        summary = output_summaries[i]
        
        # 处理日期格式为&quot;几月几日&quot;
        created_time = article.get(&quot;created&quot;, &quot;&quot;)
        formatted_date = &quot;&quot;
        try:
            from datetime import datetime
            # 处理带时区的日期格式
            dt = datetime.fromisoformat(created_time.replace(&quot;+08:00&quot;, &quot;+08:00&quot;))
            # 格式化为&quot;几月几日&quot;，例如&quot;1月5日&quot;
            formatted_date = f&quot;{dt.month}月{dt.day}日&quot;
        except:
            pass
        
        # 构建字段映射关系
        fields = {
            &quot;标题&quot;: article.get(&quot;title&quot;, &quot;&quot;),
            &quot;地址&quot;: article.get(&quot;link&quot;, &quot;&quot;),
            &quot;发布时间&quot;: formatted_date,  # 使用格式化后的日期
            &quot;摘要&quot;: summary.get(&quot;output&quot;, &quot;&quot;),
            &quot;账号&quot;: article.get(&quot;biz_name&quot;, &quot;&quot;),
            &quot;markdown&quot;: article.get(&quot;markdown_content&quot;, &quot;&quot;)
        }
        
        result.append({&quot;fields&quot;: fields})
    
    # 按照要求的格式，将结果数组放在result属性中
    return {
        &quot;result&quot;: result
    }
```

> 💡 核心要点：按 Coze 多维表格“新增记录”的要求，构造 [{"fields": {...}}, ...] 这种结构。

## 步骤 13：批量把数据写入飞书多维表

把整理好的数据批量写入飞书多维表。（本流程里的首个多维表写入节点）

![](img/97bc62122daa7a669a24bbad091db41a.png)

1. 在前一个“代码”节点之后，添加“多维表格”节点，可以叫它 add_records。
2. 参数配置：
   - **app_token**：你的目标飞书表格链接。
   - **Records**：选择 Code_4 节点的 result。

## 步骤 14：用循环_1 遍历新增记录

![](img/c3e29251622140f7e2bd138042294011.png)

1. 在 add_records 节点之后，插入一个“循环”节点。
2. 参数：
   - **循环类型**：数组循环。
   - **result**：Code_3 节点的 result。
   - **records**：add_records 节点的 records。

## 步骤 15：循环体内提取文章链接

![](img/5a6635757a0f01a38db2a5dec2c8177a.png)

1. 在循环体内部添加“文本处理”节点。
2. **处理方式**：字符拼接（或仅用于引用变量）。
3. 参数配置：
   - **String1**：循环_1 节点的 link。
   - **变量值**：{{string1}}

## 步骤 16：循环体内调用“极致了”接口

![](img/cb601dfa30cb1f5f7dd8d5925c2374db.png)

1. 在“文本处理”节点之后，放入“HTTP”节点。
2. 配置：
   - **Method**：POST。
   - **URL**：https://www.dajiala.com/fbmain/monitor/v3/read_zan_pro。
   - **Headers**：Content-Type: application/json。
   - **Body**：JSON 格式内容。

```
{
  &quot;url&quot;: &quot;{{current_article_link}}&quot;,
  &quot;key&quot;: &quot;你的极致了API Key&quot;,
  &quot;verifycode&quot;: &quot;&quot;
}
```

> 📌 小技巧：想要引用某个参数，点击引用位置，按下 shift+[，就能弹出可引用的参数列表。

## 步骤 18：循环体内准备更新数据

![](img/405d53c27c68f6a2c9ce368cb41bbebe.png)

1. 在 HTTP（“极致了”API）节点之后，添加“代码”节点。

# Coze + 飞书多维表格：自动化读写与 AI 分析全流程拆解

## 前置准备：构造多维表格更新记录所需的参数

在开始具体节点搭建前，先设置基础输入变量：

- **input**：接收上一个 HTTP 节点返回的 body 内容。
- **record_id**：引用循环变量_1 中的 record_id 字段。

随后编写 Python 代码：

```
import json

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取input和record_id参数
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    record_id = params.get(&#x27;record_id&#x27;, &#x27;&#x27;)
    
    # 初始化结果列表
    result = []
    
    try:
        # 处理双重转义问题 - 移除多余的反斜杠
        # 首先移除可能的换行符
        input_str = input_str.rstrip(&#x27;\n&#x27;)
        
        # 处理转义字符：将\\\&quot;替换为\&quot;
        cleaned_input = input_str.replace(&#x27;\\&quot;&#x27;, &#x27;&quot;&#x27;)
        
        # 尝试解析JSON
        input_data = json.loads(cleaned_input)
        
        # 提取data对象
        data = input_data.get(&#x27;data&#x27;, {})
        
        # 构建fields字典
        fields = {
            &quot;阅读量&quot;: data.get(&#x27;read&#x27;, 0),
            &quot;点赞数&quot;: data.get(&#x27;zan&#x27;, 0),
            &quot;在看数&quot;: data.get(&#x27;looking&#x27;, 0),
            &quot;转发数&quot;: data.get(&#x27;share_num&#x27;, 0),
            &quot;收藏数&quot;: data.get(&#x27;collect_num&#x27;, 0),
            &quot;评论数&quot;: data.get(&#x27;comment_count&#x27;, 0)
        }
        
        # 添加到结果列表，包含record_id
        result.append({
            &quot;fields&quot;: fields,
            &quot;record_id&quot;: record_id
        })
        
    except Exception as e:
        # 构建错误信息
        fields = {
            &quot;错误信息&quot;: f&quot;处理数据时出错: {str(e)}&quot;,
            &quot;输入内容&quot;: input_str[:100],  # 显示部分输入用于调试
            &quot;清理后内容&quot;: cleaned_input[:100] if &#x27;cleaned_input&#x27; in locals() else &quot;&quot;
        }
        result.append({
            &quot;fields&quot;: fields,
            &quot;record_id&quot;: record_id
        })
    
    # 按照成功案例的格式，将结果数组放在result属性中
    return {
        &quot;result&quot;: result
    }
```

> 🔍 **核心要点**：需要按照 Coze 多维表格“更新记录”节点的要求，拼接出 `{"record_id": "xxx", "fields": {...}}` 这样的数据结构。

## 步骤 19：循环体内部执行多维表格“更新记录”

（这是第二个写入飞书多维表格的节点）

![](img/5486ad83ce5bd23a973844de4e4809b8.png)

在代码节点完成之后，紧接着插入一个飞书多维表格节点。

参数配置如下：

- **app_token**：填写你的目标飞书表格链接凭证。
- **Records**：选择代码_5 节点输出的 result。

## 步骤 20 & 21：插入延时节点，为 AI 自动打标预留处理时间

为飞书自动标签功能留出足够的计算缓冲。

![](img/b4aa77abd356fe29c8340b268f0218bd.png)

在第二个多维表格（更新记录）节点之后，依次添加两个延时节点，每个节点的等待时长建议设为 5 至 10 秒。

## 步骤 22：添加多维表格节点，查询全部完整记录

（这是第三个 Coze 多维表格读取节点）

![](img/77a145befdd9d5b524109b19a9f26a9e.png)

在第二个延时节点之后，添加一个多维表格节点，执行 search_records 操作。

参数配置：

- **app_token**：你的目标飞书表格链接。

## 步骤 23：配置代码节点，将查询结果汇总为 Markdown

![](img/0014c36c834f7c0cb145eba87445236d.png)

在 search_records 节点之后，添加代码节点。

参数设置：

- **输入变量**：input，取值为 search_records 节点返回的 items。
- **代码（Python）**：```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_data = params.get(&#x27;input&#x27;, [])
    
    try:
        # 准备一个空字符串来存放所有 Markdown
        all_articles_markdown = &quot;&quot;
        
        # 辅助函数：安全地从多选/查找数组中提取文本
        def get_multi_text(field):
            if not field or len(field) == 0:
                return &#x27;未设置&#x27;
            # 尝试 .text 属性
            if &#x27;text&#x27; in field[0]:
                return &#x27;, &#x27;.join([item[&#x27;text&#x27;] for item in field])
            # 尝试 .name 属性
            if &#x27;name&#x27; in field[0]:
                return &#x27;, &#x27;.join([item[&#x27;name&#x27;] for item in field])
            # 如果都失败了
            return &#x27;读取失败&#x27;
        
        # 遍历每一篇文章
        for article in input_data:
            # 解析fields JSON字符串
            import json
            fields_str = article.get(&#x27;fields&#x27;, &#x27;{}&#x27;)
            fields = json.loads(fields_str)
            
            # 提取文本/多行文本字段
            title = fields.get(&#x27;标题&#x27;, [{}])[0].get(&#x27;text&#x27;, &#x27;N/A&#x27;)
            summary = fields.get(&#x27;摘要&#x27;, [{}])[0].get(&#x27;text&#x27;, &#x27;N/A&#x27;).replace(&#x27;\n&#x27;, &#x27; &#x27;)
            
            # 提取账号和标签
            account = get_multi_text(fields.get(&#x27;账号&#x27;, []))
            tags = get_multi_text(fields.get(&#x27;标签&#x27;, []))
            
            # 读取数字字段
            read = fields.get(&#x27;阅读量&#x27;, 0)
            zan = fields.get(&#x27;点赞数&#x27;, 0)
            looking = fields.get(&#x27;在看数&#x27;, 0)
            share = fields.get(&#x27;转发数&#x27;, 0)
            collect = fields.get(&#x27;收藏数&#x27;, 0)
            comment = fields.get(&#x27;评论数&#x27;, 0)
            
            # 计算分析指标
            if read &gt; 0:
                engagement_rate = ((zan + looking) / read) * 1000
                virality_index = ((share * 2 + looking) / read) * 1000
                value_index = ((collect * 2 + comment) / read) * 1000
                hot_score = ((zan * 1 + looking * 2 + comment * 3 + collect * 4 + share * 5) / read) * 100
            else:
                engagement_rate = 0
                virality_index = 0
                value_index = 0
                hot_score = 0
            
            # 拼接 Markdown 字符串
            article_markdown = f&quot;&quot;&quot;
### Title
{title}

**账号:** {account}
**摘要:** {summary}
**内容标签:** {tags}

**基础数据:**
- 阅读数: {read}
- 点赞数: {zan}
- 在看数: {looking}
- 转发数: {share}
- 收藏数: {collect}
- 评论数: {comment}

**分析指标:**
- 互动率: {engagement_rate:.2f}
- 传播指数: {virality_index:.2f}
- 内容价值指数: {value_index:.2f}
- 综合热度分: {hot_score:.2f}

---
&quot;&quot;&quot;
            all_articles_markdown += article_markdown
        
        # 构建输出字典
        ret = {
            &quot;fullReportMarkdown&quot;: all_articles_markdown
        }
        
        return ret
        
    except Exception as e:
        # 错误处理
        return {
            &quot;error&quot;: str(e),
            &quot;input&quot;: input_data
        }
```

提醒：核对所有中文列名是否拼写正确。

测试时，查看输出（Output）中的 fullReportMarkdown 字段，确认它是否是一段包含全部分析数据的长 Markdown 文本。

## 步骤 24：接入大模型节点，扮演数据分析师

![](img/bb754ec4fe47ed917bd9d03403c50149.png)

在代码（汇总 Markdown）节点之后，添加大模型节点。

参数配置：

- **模型**：豆包·1.6·深度思考·250715。
- **输入变量**：input，赋值为代码_6 节点生成的 fullReportMarkdown。
- **系统提示词**：```
## 角色
你是一位顶尖的数据分析师。

## 核心任务
你的任务是接收一份 Markdown 格式的文章数据，对其进行深度交叉分析，并**只输出一个 JSON 对象**，该对象包含你分析得出的所有核心结论和图表数据。

## 输入数据格式
你将收到一段 Markdown 文本，其中包含多篇文章的数据，每篇文章由 `---` 分隔。

## 分析逻辑 (必须执行)
你必须执行以下所有分析，并将结果放入输出的 JSON 中：

1.  **核心洞察 (Executive Summary)**:
    * 总结出 1-2 条最重要的策略建议 (字符串)。
    * 找出 2-3 个表现最亮眼的关键指标 (字符串数组, e.g., [&quot;传播之王: &#x27;Agent&#x27; 标签&quot;, ...])。

2.  **标签表现 (Tag Performance)**:
    * 聚合所有文章的“内容标签”，计算每个标签的“平均综合热度分”和“平均传播指数”。
    * 输出一个 JSON 数组，格式为：`[{&quot;tag&quot;: &quot;AI技术&quot;, &quot;avgHotScore&quot;: 85.2, &quot;avgVirality&quot;: 210.5}, ...]`。

3.  **爆款文章 (Top Articles)**:
    * 找出“综合热度分”最高的 TOP 5 文章。
    * 输出一个 JSON 数组，格式为：`[{&quot;rank&quot;: 1, &quot;title&quot;: &quot;文章标题&quot;, &quot;account&quot;: &quot;账号&quot;, &quot;hotScore&quot;: 112.7, &quot;viralityIndex&quot;: 355.0, &quot;valueIndex&quot;: 102.8, &quot;tags&quot;: &quot;标签1, 标签2&quot;}, ...]`。
    * 用 1-2 句话分析这 TOP 5 文章的共性 (字符串)。

4.  **选题建议 (Recommendations)**:
    * 根据“传播指数”和“内容价值指数”，找出“黄金选题”（双高）、“引流利器”（高传播/低价值）、“深度内容”（低传播/高价值）。
    * 输出一个 JSON 对象，格式为：`{&quot;golden&quot;: [&quot;标签A&quot;, &quot;标签B&quot;], &quot;viral&quot;: [&quot;标签C&quot;], &quot;deep&quot;: [&quot;标签D&quot;]}`。
    * 最后，生成 3-5 条具体的选题建议 (字符串数组)。

## 输出格式 (严格遵守)
你的回复**必须且只能**是一个 JSON 代码块，不得包含任何“好的”、“这是您要的...”之类的额外解释性文字。

JSON 结构如下:
```json

{
  "text": {
    "summary": {
      "recommendations": "...",
      "highlights": ["..."]
    },
    "tagPerformance": [
      {"tag": "...", "avgHotScore": 0.0, "avgVirality": 0.0}
    ],
    "topArticles": {
      "table": [

AI 公众号选题策略全拆解：用数据复制爆款公式

```

+   **用户提示词：****{{input}}**。

+   **输出 Response 配置**：

**小技巧：如果提示词有写**输出格式的话，复制输出格式下的第一个{号到最后的}号的 json 格式。

![](img/d8f13c9c00724f8b7a6d29c8cfc5d550.png)

**点击输出右边的输**出格式 JSON 旁边的 JSON 导入

![](img/976057acd3c1556042c06f5758a80dac.png)

**在左边黑框里粘贴 js**on 格式后点击右上方的同步 JSON 到节点

![](img/5f46e7b5f05f21650fbb7b62faf57bfb.png)

### **步骤 25: 大模型 （前端）**

1.  在 大模型 （分析师） 节点后添加**第二个**  大模型 节点。

![](img/39d94347670ae39dea867c0ac638294e.png)

1.  配置节点参数：

+   **模型**： 豆包·1.6·深度思考·250715。

+   **输入变量**： input， 值： 大模型_1 节点的 text。

+   **系统提示词**：

```

要在 AI 垂直领域把公众号文章做成爆款，不能只靠写作灵感，更需要一套数据驱动的选题体系。这份策略分析报告，正是将已经跑完分析的 JSON 结果，转化为可直接落地的内容方案的完整框架。

报告提取的核心数据维度非常具体：每条内容的排名、标题、发布账号、热度得分、传播系数、价值评分，以及绑定的标签。通过这些指标，不仅能识别出当前哪些话题在发烫，还能反向推导哪些标签组合更容易获得平台推荐。

在标签透视模块中，系统会把每个标签的平均热度与平均传播力放在一起可视化。不管是用雷达图还是条形图，都能让你迅速定位到“高热度且高传播”的黄金标签区域，从而为选题定调提供直观依据。

爆款文章画像部分，会列出互动表现最突出的 TOP 5 条目，并以表格形式展示标题、账号、得分等关键信息。表格下方还会提炼这些爆款的共同特征，帮你总结出可复制的内容模板和发布逻辑。

选题策略建议模块则更进一步，把潜在选题划分为“黄金”“病毒”“深度”三个象限。每个象限对应不同的流量机会和投入产出比，并配有具体的选题推荐清单，让运营人员一目了然下一期该围绕什么主题创作。

值得一提的是，这套分析成果最终会被打包成一张独立的网页报告。界面采用深色主题，基于 Tailwind CSS 构建卡片式布局，引入 Chart.js 制作可交互图表，所有 HTML、CSS 与 JavaScript 集中在一个文件里，打开即读，图表悬停即可查看详细数据。

如果你正在为 AI 公众号的选题发愁，这份从数据分析到可视化呈报的完整流程，或许就是你需要的解题思路。

```

+   **用户提示词：****{{input}}**。

1.  **测试**： 检查 输出 (Output) -> text 是否为最终的 HTML 代码。

### 步骤 26：添加并配置自定义插件节点

在 coze 里面的 http 节点是没有 n8n 的令牌和鉴权的，所以就不太好使用 http 节点来实现这个功能，所以我就做了一个插件。

![](img/208324f6ae60ef2d38d0a18313f906e0.png)

1.  在（第二个）大模型 （前端） 节点后添加**插件** 节点。

1.  配置节点参数：

+   **API Key**: 你的 HCTI API Key。

+   **User ID**: 你的 HCTI User ID。

+   **HTML**: 选择**大模型_2** 节点的输出 text。

1.  **测试**： 运行后检查 输出 (Output) 是否包含图片 url。

#### （可选） 步骤 27：处理图片 URL

根据需要，可以在 结束节点中展示图片 ![图片]({{插件节点名.url}})，或进行其他处理。

## 说点“心里话”

最近总有朋友问我：“小鱼，你这些工作流教程，就这么免费全给出去了？你不会觉得亏吗？”

我的回答是：**‘藏’了才亏**。

一来，这个时代变得太快了。 你现在视如珍宝的“独门教程”，下一**秒就可能被新工具或 AI**** 彻底替****代。与其**“藏着掖着”等它“发霉”，不如现在就分享给你，帮你省点时间。二来，我也不屑于靠“藏私”——比如让你“关注回复”才能拿源码——去换那些“被逼”来的信任。我宁愿把所有东西都摊开来。你们看爽了，学到了，以后能跟别人夸一句：“嘿，小鱼老师，是真给干货！”

嘿嘿，这不比换个“僵尸粉”强多了？

我是小鱼，专注工作流，只给真干货。
```