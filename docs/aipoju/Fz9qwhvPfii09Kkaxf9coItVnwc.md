# 告别“选题焦虑”！Coze vs n8n 工作流保姆级复现（附完整源码）

> 来源：[https://ocnh25sxi8ai.feishu.cn/docx/HivZdh7IqoW7G3xlCmncPIhunSf](https://ocnh25sxi8ai.feishu.cn/docx/HivZdh7IqoW7G3xlCmncPIhunSf)

大家好，我是小鱼，专注 工作流 干货知识分享！

**你有没有想过，你每天花**大量时间“找选题”的方式，可能从一开始就是错的？

（别开腔！先听我说完）你是不是也这样：

+   **狂刷“偷师”：** 每天强迫自己刷几十个对标公众号，一篇篇看，生怕错过热点。

+   **低效“搬运”：** 看到一篇感觉还不错的，赶紧「复制粘贴」到飞书，攒了一大堆，最后也没看几篇。

+   **盲人“摸象”：** 看到别人 10W+，你只能“猜”——“哦，可能是标题起得好？”、“哦，可能是这个切入点好？”

**结果呢？**

同样一个热点，别人 10W+，你 1K+。你根本不知道“火的点”到底是什么。

你花了 80% 的时间在“找选题”这件纯体力活上，最后却只抓到一堆“幸存者偏差”的爆款，抓不住任何规律。

这种脏活累活，就不该人来干。

于是，我（一个从数据分析转战 AI 自媒体的）花了点时间，搞了一套全自动的“选题情报中心”。

![](img/c7124b14042b4bbd69afd802d3781fc6.png)

最终效果：每天自动拉取 N 个公众号的文章，自动计算传播指数、热度分，自动和飞书旧数据对比去重，自动生成一份带图表的 AI 分析报告，最后把报告截图发给我。

**全程无人值守。**

今天的文章，我就来和大家好好聊聊，这两款工具在实现这个（公众号竞品分析）需求时：

+   搭建思路有什么不同？

+   哪个对新手更友好？

+   哪个的“分析能力”更强？

**这是**一篇超长长长...的实战教程，建议先收藏，再慢慢看。 （下面是正文...)

**整体逻辑很简单，就三步：**

1.  **采集文章：** 用 wechat2rss 把关注的公众号文章抓下来。

1.  **数据分析：** 把文章存到飞书，调 API 拿阅读点赞数据，计算关键指标。

1.  **AI 报告：** 让 AI 分析数据，生成选题建议报告，最好还能转成图片。

废话不多说，咱们先从 n8n 开始！

## 准备工作

在开始搭建 工作流 之前，这五样工具你必须准备好。

### 0.1 核心数据源：Wechat2RSS 部署

首先，我们需要一个能稳定获取公众号文章的工具。我选用的是 wechat2rss，它可以将公众号内容转换为 RSS 订阅源，方便我们后续处理。

#### 步骤 1：购买与激活

1.  **访问官网**：wechat2rss.xlab.app。

![](img/c6b65f099e60e0f2034d7defc50be2b8.png)

1.  **购买**：点击“私有化部署”，滑到“套餐定价”（15 元/月）。

1.  **付款**：扫码付款，**备注里必须填你的 QQ 邮箱**（或你收激活码的邮箱）。

1.  **收码**：等待几分钟，你的激活码（LIC_CODE）会发送到你的邮箱。

#### 步骤 2：下载与配置 （天坑所在）

1.  **下载**：在官网“私有化部署文档”中，找到 Docker 部署部分。

![](img/e149ba10a6645aec89c92eae0f8f9298.png)

1.  **创建文件夹**：在你的服务器（或本地）创建一个文件夹，比如 D:\wechat2rss。

![](img/52e8eee6a52cb25d44fa5d97d6f89073.png)

1.  **放入文件**：把你下载的 doc**ker-com**pose.yml 文件放进这个文件夹。

![](img/2b245c58cf70f13f80f05f4ce335cf9b.png)

[docker-compose.yml](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Eizzb4fLFoNpiNx87JNcresgnlf)

记得修改这个文件里面的

![](img/2efd72e9aea28c28fff16f5212dcfd7e.png)

```
RSS_HOST=http://localhost:8080
```

这个得照着我的填

#### 步骤 3：启动服务

1.  **保存**：确保你已经保存了 docker-compose.yml。

1.  **打开命令行**：Win + R 键，输入 cmd，回车。

1.  **进入目录**：在 cmd 里输入 cd D:\wechat2rss （换成你自己的文件夹路径），回车。

1.  **启动！**：在 cmd 里输入 docker-compose up -d，回车。

#### 步骤 4：使用与配置

1.  **访问**：打开浏览器，访问 http://localhost:8080。

1.  启动：在 rss_token 里设置你的密码，然后点击确定。这个是之后访问 what2rss 的 token。

![](img/eafe5a1f0187a8f7bcba1d0ddcc707f1.png)

**⚠️ 第一个注意点：****wechat2rss** 页面报错 "k param is wrong"

部署完成后，访问 http://localhost:8080 时，可能会遇到页面提示 "k param is wrong, set it as RSS_TOKEN"。

> 🔍 关键知识点：服务器 Token vs 浏览器 Token

> 这个错误表示：浏览器当前请求使用的 k 参数值，与 wechat2rss 服务启动时配置的 RSS_TOKEN** 环**境变量不匹配。网页上的输入框仅用于设置浏览器后续请求使用的 Token，不能 修改服务端的配置。

**解决方案：修改 **docker-compose.yml

+   停止 wechat2rss 容器 （命令行输入docker compose down）。

+   右键 docker-compose.yml 文件，打开方式为记事本。

+   在 environment: 部分**添加**  RSS_TOKEN 环境变量：

![](img/f65a4c2453ce5f9c8b58ea7586890972.png)

**直接把这个复制进去文**件**里面 然后修改里**面**的 LIC_EMA**IL，LIC_CODE，RSS_TOKEN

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

+   重新启动容器 （docker compose up -d）。

+   使用**浏览器无痕模式** （避免缓存干扰）访问 http://localhost:8080。

+   在页面顶部的 RSS_TOKEN 输入框中，填入你在 docke**r-co**mpose.yml 里设置的相同密码 。

+   点击“确定”。错误提示应该消失。

#### 步骤 5：最终验证与使用

1.  **订阅（关键）**：

+   **获取链接**：去微信“搜一搜”，找到你要对标的文章，点进去，点击右上角“...”，选择“复制链接”。

![](img/b67800784d0c081cc17ad87ef1be0b45.png)

+   **添加订阅**：切回 wechat2rss** 界**面，在“订阅管理”的输入框里，粘贴你刚复制的文章链接，点击“订阅”。

![](img/6a94c275d197a07741554bd0c1edc9b7.png)

+   重复此步骤，把你所有的对标博主都“甩”进去。

> 💡 Pro-Tip （天坑 #2：微信登录）

> “你必须登录微信，它才能帮你抓取。但这里有个坑。”

![](img/66a1d36000605cb70ab2dc8c6789fa86.png)

> “点击‘微信账号’标签页，点击‘登录微信账号’扫码。”

> “你必须在手机上，用‘微信读书’ App 里的扫一扫 来扫这个码！用微信本体扫是没用的。”

1.  **最后配置：**

+   登录成功后，点击“**服务配置**”标签页。

![](img/aedd0a70e62e2d085ac9146c5be41c95.png)

+   往下滑，勾选“**RSS-HTTPS**”。

+   点击“保存”。

### 0.2 数据富集：“极致了” API

+   **目的：** 拿到文章的阅读、点赞、转发数。

+   **获取 Key：** 登录 dajiala.com。

1.  **获取 apikey**：登录后鼠标移动到右上角的头像后会出现下拉菜单，菜单最底下就是你的 apikey。

![](img/39a7e6d10f921cc62c82197b4f53063c.png)

### 0.3 数据仓库：飞书 （Bitable）

+   **目的：** 用来存储和查询数据。

+   **路径：** 前往 **飞书开放平台** （open.feishu.cn）

![](img/12f5d0898c85682b4e3f2474b625a3fa.png)

+   创建一个企业自建应用 （名字随便写）

![](img/17f8c2cb4d4ddde66f6b54426a5640d4.png)

点击权限管理→点击开通权限

![](img/84c653ade54413676dca0f25c9e8d128.png)

在出来的网页里搜索飞书多维表格→勾选全部→点击右下角的确认开通权限

![](img/307132902a92a92690c58854edbaaab5.png)

在“**凭证和基础信息**”页，拿到 **App ID** 和 **App Secret**。（这些就是放在 n8n 里面的飞书节点的凭证）

![](img/e02894d7265d77e238bab2625b79ff7e.png)

+   **获取 ID：**** 创建一个多维**表格，在浏览器地址栏的 URL 里，就能找到 Base** ID （app**_token， S404b*****） 和 Table ID （tblY2m...）。

![](img/4226cc2d190b4b88cde134b15da1403d.png)

### 0.4 公网穿透：Ngrok （Coze 专用）

+   **目的：** Coze 是云端服务，它访问不到你本地的 localhost （Wechat2RSS）。Ngrok 就是把你的 localhost 暴露到公网，给 Coze 用。

+   **注意：**** 在这套“航母”工作流里，我****（小鱼）**给你的是一个集成了 n8n 和 Ngrok 的 docker-compose 懒人包，你不需要单独下载 Ngrok。

链接： https://pan.baidu.com/s/1RHZmwA-YYBfRCgS2Nn6dHQ?pwd=e9iz 提取码： e9iz

**保姆级启动步骤：**

1.  **下载与解压**：

+   从我给你的百度网盘链接里，下载“n8n+ngrok 懒人包”。

+   **解压**到一个你记得住的路径（比如 D:\Docker\n8n-stack）。

1.  **获取 Ngrok Token**：

![](img/b974dfcbf11fa8428d839ccfc4ba452a.png)

+   访问 https://dashboard.ngrok.com/get-started/setup/windows。

![](img/4b62dd7839dec6b4e7c0672fff576857.png)

+   在左侧找到 Your Authtoken，点击“复制”，拿到你的 API Key。

1.  **配置 Token （关键！)**:

+   在你的解压文件夹（D:\Docker\n8n-stack）里，找到 .env 文件。

![](img/11c15919da72a19fa95f0a27adcd60b1.png)

+   用记事本打开它，找到：

```
# 你的 ngrok authtoken
# !!!! 换成你的 authtoken,  https://dashboard.ngrok.com/get-started/your-authtoken
NGROK_AUTHTOKEN=
```

+   把你刚复制的 API Key **粘贴到等号后面**。

1.  **启动！**:

+   Win + R 键，输入 cmd，打开命令行。

![](img/f626e1ace59d26b9334ce77baa1fbefa.png)

+   输入 cd D:\Docker\n8n-stack （换成你自己的解压路径），回车。

![](img/1b7fbe7c43b45137cd660feee96a9597.png)

+   输入 docker-compose up -d，回车。

+   现在，你的 n8n 和 Ngrok 就都跑起来了！

> 🔍 关**键知识点 （Ngrok 是如何“**链接”到 Wechat2RSS 的？)

> 右键点击同一文件夹里的 docker-compose.yml 文件的 找到ngrok: 服务下面那几行：”

![](img/2563f6bfd0a710f5075433b2ac275ed5.png)

>

```
  ngrok:image: ngrok/ngrok:latest# ... (省略)command:- &quot;http&quot;- &quot;host.docker.internal:8080&quot;environment:- NGROK_AUTHTOKEN=${NGROK_AUTHTOKEN}ports:- &quot;14040:4040&quot;
```

![](img/2bae072b37a9fda4b50b5562a2cd40e1.png)

+   "http"：告诉 Ngrok “我要启动一个 HTTP 隧道”。

+   **"h**ost.docker.internal:8080"：告诉 Ngrok “这个隧道的目标是：宿主机（host.docker.internal）的 8080 端口”。

> “**所以，为什么能行？** 因为在【模块 0.1】里，你的 Wechat2RSS 已经跑在了宿主机的 8080 端口上！这个 command 就把两者‘链接’起来了。”

+   **如何使用 Ngrok 链接？**

![](img/4cce735ecbe4e0e3ea9123993b0e64ac.png)

1.  在浏览器访问 http://localhost:14040（ports: 里你映射的端口）。

1.  你会看到 Ngrok 的 Web 界面。它 Forwarding 对应的那个 https://....ngrok.io 链接...

1.  ...就是你 Wechat2RSS 的“公网马甲”！ 在 Coze 里，就用这个链接！

### 0.5 飞书：多维表格格式

[未命名多维表格](https://ocnh25sxi8ai.feishu.cn/base/IKGCbw92dak4QWs19kfcOuZanCb?from=from_copylink)

打开链接，点击... 点击创建副本

![](img/9ac626be6d561c5bace94f39e55db808.png)

## 一、N8N 工作流搭建

数据源就绪，接下来开始搭建 n8n 工作流。

![](img/6c1d8cd7783beab020e9b04eb84dd65f.png)

### 步骤 1：HTTP Request - 获取订阅列表

首先，我们需要从 wechat2rss 获取已订阅的公众号列表。

![](img/6e4331f6c1b0ae9f3e73a503e4fe249b.png)

1.  添加一个 HTTP Request 节点。

1.  配置节点参数：

+   **Method**: GET

+   **URL**:

http://host.docker.internal:8080/list?k=你的密码

> 💡 Pro-Tip （Docker 环境特别注意！)

> 如果你的 n8n 和 wechat2rss** 都**运行在 Docker 中，URL 中的主机名不能 使用 localhost。必须使用 host.docker.internal，n8n 容器才能通过 Docker 网络访问到宿主机的 8080 端口，进而访问 wechat2rss 服务。

> 同时，URL 末尾需要附带你的 RSS_TOKEN 作为 k 参数进行鉴权。

+   **Authentication**: None

+   其他选项保持默认。

1.  执行节点 （Execute step）。检查 OUTPUT -> JSON 视图，应该可以看到包含所有订阅号信息的 data 数组 （id， name， link）。

**⚠️ 第二个注意点：****wechat2rss**** 返回的 ****link**** 可能包含错误前缀或 ****localhost**

### 步骤 2：Split Out - 拆分列表

HTTP 节点返回的是一个 data 数组，这个节点把它“解包”，让 n8n 可以逐个（Loop）处理。

![](img/10360c45b121942a3b69a9f011127248.png)

+   Field to Split Out: data

### 步骤 3：Edit Fields - 修复路径

执行上一步后，请仔细检查 OUTPUT 中的 link 字段。有时它可能包含错误的前缀（如 https://http://）或使用了 localhost，这会导致后续节点无法访问。

![](img/9a28526608d4ce6d434ba23776f4b8d0.png)

1.  在 HTTP Request 节点后添加一个 Edit Fields (Set) 节点。

1.  配置节点参数：

+   **Mode**: Manual Mapping

+   In**clude Oth**er Input Fields: 务必打开 （ON） ，以保留 id 和 name 字段。

+   点击 Add Field 添加一个字段映射：

+   **Key**: link （覆盖原字段）

+   **Value**: （使用表达式 Exprssion）

```
{{ $json.link.replace(&#x27;https://http://localhost:8080&#x27;, &#x27;http://host.docker.internal:8080&#x27;) }}
```

（这个表达式会移除可能的错误前缀，并将 localhost 替换为正确的 host.docker.internal）

1.  执行节点。检查 OUTPUT，确认 link 字段已修正为 http://host.docker.internal:8080/feed/... 格式。

### 步骤 4：RSS Feed Read - 获取所有文章

使用 n8n 内置的 RSS Feed Read 节点可以方便地获取 RSS 内容。

![](img/e9cba0f0825c2c0c844a48bba6727c8f.png)

1.  在 Edit Fields 节点后添加一个 RSS Feed Read 节点。

1.  配置节点参数：

+   **URL**: （使用表达式 **Expression**）

```
{{ $json.link }}?k=你的what2rsstoken
```

（节点会自动使用上一步修正后的 link，并附带 k 参数进行鉴权）

1.  执行节点。OUTPUT 会包含来自所有订阅源的文章列表，通常每个 item 代表一篇文章。n8n 这个节点会自动完成抓取和拆分，很方便。

### 步骤 5：Filter - 筛选指定时间范围的文章

我们只对近期发布的文章感兴趣。

![](img/433e83c9b1d3c2beb1b12c729a0850cc.png)

1.  在 RSS Feed Read 节点后添加一个 Filter 节点。

1.  配置节点参数，点击 Add Condition 添加条件：

+   **Value 1**: （使用表达式 fx） {{ $json.isoDate }} （RSS Feed Read 节点提供的标准日期字段）

+   **Operation**: Date & Time -> Is After

+   **Value 2**: （使用表达式 fx） {{ $now.minus({ 'days': 7 }).toISO() }} （筛选过去 7 天内的文章。可根据需要调整 days 或使用 hours）

1.  执行节点。OUTPUT 的 item 数量会减少，只保留符合时间条件的文章。

### 步骤 6：飞书查询记录 - 获取旧数据

把飞书里所有“旧文章”的标题拉出来，准备和“新文章”对比。

![](img/758b00b4681c7412ff32628f45cff0f8.png)

![](img/9ef010cbab25348c63c2dad5a9bbd7a1.png)

1.  在Filter节点后添加一个Feishu节点。

1.  配置节点参数：

+   **Credential**: 选择你的飞书凭证。

![](img/75787ae3b6f81d3ec8581e9efe44033f.png)

![](img/582da9e059a58e63395854b04d51338a.png)

+   **Resource**: 多维表格 （Bitable）

+   **Operation**: 查询记录 （Record: Create）

+   **多维表格 Token**: 填写目标表格的 App Token （appT...）。

+   **多维表格 ID**: 填写目标表格的 Table ID （tbl...）。

+   **请求体 JSON （Body）**:

+   模式选择 **Fixed**。

+   **粘贴**以下 JSON （请将 "标题" 等中文键名替换为你飞书表格中对应的实际列名 ！):

```
{
  &quot;page_size&quot;: 100,
  &quot;field_names&quot;: [&quot;标题&quot;]
}
```

### 步骤 7：Code - 去重

用 JavaScript 对比 Filter （新） 和 Bitable （旧） 两个列表，只输出“真正的新文章”。

![](img/8c4732bb0f4b6f682f016048b688d333.png)

+   配置节点参数：

+   **Language**: JavaScript

+   **Mode**: Run Once for All Items （为所有项目运行一次）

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

> 🔍 踩坑实录 #1：为什么不用 Merge 节点？

> “n8n 自带的 Merge 节点，我劝你别用。它的 Input 2 Field 永远显示红色 undefined （就像咱俩遇到的），这是个界面 Bug，能把新手吓死。”

> 🔍 踩坑实录 #2：n8n 的“天书语法”

> “这个坑，我赌 9 成的新手都会掉进去。我一开始用 $node["Filter"].json，以为能拿到‘Filter’节点的所有文章。但 n8n 不这么想。”

> “这个语法只会抓取第 1 个条目，导致 newArticles 是个对象 （Object），而不是数组 （Array）。你对一个对象用 .filter()，它当然报错：.filter is not a function。”

> “💡 P**ro-Tip （划重点）: **抓取全**部条**目的正确姿势是：$("Filter").all().map(item => item.json)。记住这个 .all()，这才是它和 $node 语法的核心区别。”

### 步骤 8：Code （Python） - HTML 内容转 Markdown

公众号原文是 HTML 格式，包含大量样式信息，不利于 AI 处理。我们需要将其转换为更简洁的 Markdown 格式。

![](img/56e20f1aa8609a0f9b8b14668a00d6bf.png)

+   配置节点参数：

+   **Language**: Python

+   **Mode**: Run Once for All Items （为所有项目运行一次）

> ⚠️ 第三个注意点：Code 节点的 Mode 设置！

> 此处必须选择 Run Once for A**ll** Items 模式，因为代码需要处理包含多篇 文章的输入列表 （items）。若选择 Run Once for Each Item，会导致 items is not defined 错误。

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

1.  执行节点。OUTPUT 中每个 item 的 json 数据内应新增 markdown_content 字段，其值为转换后的 Markdown 文本。

### 步骤 9：AI Agent - 生成结构化文章摘要

将 Markdown 格式的文章内容发送给 AI 模型，根据教程提供的 Prompt 生成结构化的摘要。

![](img/7de5ac4b01d4e96287fc6bc143bfac80.png)

![](img/7e2a6ef94336a781d678aed674a71409.png)

1.  在 Code (Python) 节点后添加 AI Agent。

1.  配置节点参数：

+   Prompt (User Message):

+   模式选择 expression。

```
你现在就是原文作者本人，一位极其擅长将复杂思想精炼化的专业作家。你对自己文章的逻辑、观点和每一个关键细节都了如指掌。
```

+   Req**uire** Specific Output Format 开关： 开启。（我们需要的是纯文本摘要）。

+   **option****选择****Add option****：****System Message**。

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

+   连接 Model 和 Parser：

1.  OpenAI **Chat Model**: 拖一个 OpenAI Chat Model 节点出来，在 Credentials 里选你的 deepseek 凭证。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Model”输入点。

![](img/ea575686f5ce50f470c7c4295b0aabae.png)

![](img/07d84fda63c79f0c6c3ffffc08f5e43a.png)

1.  Structured Output Parser: 拖一个 Structured Output Parser 节点出来。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Output Parser”输入点。

![](img/6ff839dfc8b8e09d166162502eccce0a.png)

![](img/300297acad6ad70a2d18fbe40eeb6b4f.png)

```
{
        &quot;prompt&quot;: &quot;&quot;
}
```

> ⚠️ 第四个注意点：AI 节点的 Prompt 模式！

> 请务必确认 Prompt** (User Mes**sage) 使用的是 Expression模式，这样 n8n 才能正确解析** {**{ ... }} 变量插入语法。如果误选 Expression 模式，则不能 使用 {{...}}，应直接写变量名 $json.markdown_content。

1.  执行节点。此节点将为每篇文章运行一次，请耐心等待。OUTPUT 中每个 item 会新增一个包含 AI 生成摘要的字段（通常是 output 或 text）。

### 步骤 10：Feishu - 将数据写入飞书

将处理好的文章标题、链接、发布时间、摘要、账号和 **Markdown 原文存入飞书**多维表格。（这是第二个 Lark 节点）

![](img/cb3a4381cc6e65a23d67a82567ac068a.png)

![](img/2b7e8e91b53be56b7ff381633ad1a963.png)

1.  在AI Agent节点后添加一个Feishu节点。

1.  配置节点参数：

+   **Credential**: 选择你的飞书凭证。

+   **Resource**: 多维表格 （Bitable）

+   **Operation**: 新增记录 （Record: Create）

+   **多维表格 Token**: 填写目标表格的 App Token （appT...）。

+   **多维表格 ID**: 填写目标表格的 Table ID （tbl...）。

+   **请求体 JSON （Body）**:

+   模式选择 Expression。

+   **粘贴**以下 JSON （请将 "标题" 等中文键名替换为你飞书表格中对应的实际列名 ！):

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

> ⚠️ 第五个注意点：处理 JSON 特殊字符！

> 表达式中的 JSON.stringify(...).slice(1, -1) 至关重要！它能确保文本字段（标题、摘要、账号、Markdown）中的换行符 \n、双引号 " 等特殊字符被正确转义，防止写入飞书时出现 JSON 格式错误。 ?? '' 用于处理可能的 null 值。

>

> 🔍 关**键知识点：提取账号信息**

> match(/原创 (.*?)\\s\\d{4}-/) 是用于从 Markdown 文本中提取 "原创" 标识后的公众号名称的正则表达式。

### 步骤 11：HTTP Request - 调用“极致了” API 获取互动数据

根据前面的储存的文章链接通过 http 节点来获取文章的评论，点赞，分享数

![](img/4a041a325c192ea47f90f2b152b239e0.png)

![](img/53b3bfeb87a0aa7c97af28ee64ceaaaa.png)

1.  在feishu节点后添加一个 HTTP Request 节点。

1.  配置节点参数：

+   **Method**: POST

+   **URL**: https://www.dajiala.com/fbmain/monitor/v3/read_zan_pro

+   **Send Headers**: **打开 （ON）**

+   **Name**: Content-Type

+   **Value**: application/json

+   **Send Body**: **打开 （ON）**

+   Body Content Type: JSON

+   **请求体 JSON （Body）**:

+   模式选择 **Expression**。

+   **粘贴**以下 JSON （将 YOUR_API_KEY 替换为你的实际 Key）：

```
{
    &quot;url&quot;: &quot;{{ $(&#x27;Code in Python (Beta)&#x27;).item.json.link }}&quot;,
    &quot;key&quot;: &quot;JZL19ab6a858e420747&quot;,
    &quot;verifycode&quot;: &quot;&quot;
  }
```

> ⚠️ 第六个注意点：Fixed vs **Expression**** 模式确认！**

> 再次强调，当 JSON Body 中需要使用 {{...}} 插入变量时，请务必确保模式为 expression。

![](img/29dfe6e0aae40e2598d181ce9e7a3a6e.png)

+   Se**ttings **（设置） -> Retry on Fail: 打开 （ON） ，Retries： 2，Wait Time： 5000 （ms） （应对可能的 API 频率限制）。

1.  执行节点。OUTPUT 中应包含 data.read， data.zan 等互动数据。

### 步骤 12：Feishu - 更新飞书记录，写入互动数据

**将获取到的互动数据更新回飞书表**格对应的记录中。（这是第二个 Lark 节点）

![](img/140f5b5ec7f5a4d0a0cc934d52e7cb24.png)

![](img/b71100c703bbbf7f9bfe138479777e05.png)

1.  在 HTTP Request** （“**极致了” API） 节点后添加第二个 Feishu节点。

1.  配置节点参数：

+   **Credential**: 选择你的飞书凭证。

+   **Resource**: 多维表格

+   **Operation**: 更新记录 （Record: Update）

+   **Token & ID**: 填写你的表格 Token 和 Table ID。

+   记录 ID （Record ID）: （使用表达式 fx）

```
{{ $(&#x27;Bitable:table:record:add bitable&#x27;).item.json.data.record.record_id }}
```

> 🔍 关**键知识点：引用前序节点输出**

> 这里的 L**ark_Cre****ate_**Node 必须是你第一个 飞书节点（执行“新增记录”操作的那个节点）的实际名称 。$() 语法用于引用指定节点的输出数据。

+   **请求体 JSON （Body）**:

+   模式选择 **Expression**。

+   **粘贴**以下 JSON （请确保已在飞书表格中创建了对应的数字类型列，并将 "阅读量" 等**替换为实际列名**！):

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

1.  执行节点。检查飞书表格，确认互动数据已更新。

### 步骤 13：Feishu - 查询所有完整记录

准备汇总所有数据，供最终的 AI 分析报告使用。（这是第三个 Feishu 节点）

![](img/2213fa8ea0e14d539500eb23f6240d53.png)

![](img/8f6c765b601423b32ccfecfdb96e94d5.png)

1.  在（第二个）Lark （更新记录） 节点后添加**第三个** Feishu节点。

1.  配置**第三个** Feishu 节点：

+   **Credential**: 选择你的飞书凭证。

+   **Resource**: 多维表格

+   **Operation**: 查询记录 （Record: Get Many / Query Records）

+   **Token & ID**: 填写你的表格 Token 和 Table ID（所有的飞书节点都是同样的，直接复制就行）。

+   Settings （设置**） -> Execu**te Once： 关闭 （OFF） 。（因为没有输入连接，节点默认仅执行一次）。

+   分页**大小 （**Page Size）: 保持空白。

+   **请求体 JSON （Body）**:

```
{
  &quot;page_size&quot;: 100
}
```

1.  执行节点。OUTPUT 应为 **1 个 item** ，其 json.data.items 数组中包含飞书表格的所有记录（n8n v1.x 可能在 json.records）。

### 步骤 14：Code （JavaScript） - 汇总数据为 Markdown 格式

将查询到的所有记录（包含基础信息、摘要、标签、互动数据）整合成 AI 分析师 Prompt 所需的长 Markdown 格式。

![](img/052fd4f2646ab69015684e7ffaa99260.png)

1.  在（第三个）Lark （查询记录） 节点后添加一个 Code 节点。

1.  配置节点参数：

+   **Language**: JavaScript

+   **Mode**: Run Once for Each Item . （因为上一步的输出只有 1 个 item）。

+   **Code**:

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

（请确保代码中所有中文列名与你的飞书表格一致）

1.  执行节点。OUTPUT 为 **1 个 item** ，包含 fullReportMarkdown 字段。

### 步骤 15：Filter - 提取飞书节点里的 items（可加可不加）

因为最近的飞书节点里的值有多层，他无法跟 code 节点的数组对象层级相同需要加一个提取出来（这个我不知道是版本问题还是什么，反正可加可不加）

![](img/bd0f3c7b6d55b269fe9f7d4a7762b6f2.png)

1.  在 Code 节点后添加一个 Filter 节点。

1.  配置节点参数，点击 Add Condition 添加条件：

+   **Value 1**: （使用表达式 fx） {{ $json.fullReportMarkdown }}

+   **Operation**: String -> exists

### 步骤 16 & 17：双 AI Agent 策略 - 生成分析 JSON 及最终 HTML 报告

采用“分析”与“生成”分离的两步 AI 策略，以处理大量输入并避免超时。

### 步骤 16: AI Agent （分析师）

![](img/b974e0ed37f03275c704d7ddafb702df.png)

![](img/75d36dde9e2189bd6fdcb5ce6efa1897.png)

1.  在 Code (JavaScript) 节点后添加 AI Agent 节点。

1.  配置节点参数：

+   Prompt (User Message):

+   模式选择 **Expression** （表达式）。

+   内容仅填写： $json.ful**lR****epor**tMarkdown （直接引用变量，无 {{}} ）。

+   Req**uire** Specific Output Format 开关： 开启。（我们需要的是纯文本摘要）。

+   **option****选择****Add option****：****System Message**。

提示词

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

+   **连接 Model **：

1.  OpenAI **Chat Model**: 拖一个 OpenAI Chat Model 节点出来，在 Credentials 里选你的 deepseek 凭证。拖动它的输出点 （右侧），连接到 AI Agent 节点的“Model”输入点。

![](img/8be84511c8ec9ed4bc38bfecc576f47a.png)

![](img/874c297ba7b9a27b4d04009ac7c44c70.png)

1.  执行节点。OUTPUT 即为最终生成的单文件 HTML 报告代码。

### 步骤 18： HTTP Request - 调用 HCTI API 获取

HTML 转图片并保存

![](img/019e052a7262aaab100764c54f043abc.png)

![](img/3e8a3ad6a67f5b0f817db83f61592708.png)

1.  在 AI Agent (前端) 节点后添加 HTTP Request 节点。

1.  配置节点参数：

+   **Method**: POST

+   **URL**: https://hcti.io/v1/image

![](img/80e34c1b96f2eae30e1f87afcb9f8d17.png)

![](img/1a1df2a773b0756362c3f0405c347e6e.png)

+   **Authentication**: Generic Credential Type -> Basic Auth -> （选择/创建 HCTI 凭证）。

+   **Send Headers**: **打开 （ON）** -> Content-Type： application/json。

+   **Send Body**: **打开 （ON）** -> Body Content Type： JSON。

+   **JSON Body**:

+   模式选择 **Expression**。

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

1.  执行节点。OUTPUT 中包含图片 url。

1.  后续添加 HTTP Request （Method: GET， Response Format: File） 和 Write Binary File 节点，即可下载并保存图片。（可加可不加～）

## 二、Coze 工作流搭建

接下来，咱们看看用 Coze （扣子） 这个平台怎么实现同样的功能。Coze 的工作流搭建体验和 n8n 有所不同，但核心逻辑是相通的。

![](img/2d337d1a012ef79bda1e956a80e954a2.png)

> 💡 特**别提示： **Coze 是云平台，而我们的 wechat2rss 部署在**本地 D**ocker。为了让 Coze 能访问到本地服务，我们需要先进行内网穿透设置。

### 前置准备：用 Ngrok 搭起“天地桥” （内网穿透——详细的在前面）

这一步是 Coze 独有的，但至关重要！我们要用 Ngrok 工具，把你本地运行的 wechat2rss 服务（地址通常是 http://localhost:8080）“暴露”到公网上，生成一个 Coze 能访问到的临时网址。

1.  **下载并安装 Ngrok**：访问 Ngrok 官网 （https://ngrok.com/) 下载对应版本。

![](img/0229be0143b61b8038a367b3dc9dab0d.png)

1.  **获取 Authtoken**：注册 Ngrok 账号，登录后在 Dashboard 页面找到 Authtoken 并复制。

![](img/f8eab98e154b73392182256b599003ae.png)

1.  **连接账号**：在命令行（终端）进入 Ngrok 目录，执行 ngrok config add-authtoken <你的Authtoken>。（按照最上方的走）

1.  **启动隧道！**：执行 ngrok http 8080。

![](img/6a58abf8e12701eb4ecd035feb42af03.png)

1.  **获取公网 URL**：在 Ngrok 输出信息中找到 Forwarding 那一行 https://<一串随机字符>.ngrok-free.app 格式的网址。复制这个 URL，后面 Coze 配置中会用到！

> **重要提醒：**

+   **Ngr**ok 免费版的 URL 是临时的 ，每次重启 Ngrok 都会改变，需要同步更新 Coze 中的配置。

+   保持 Ngrok 命令行窗口**持续运行** 。

![](img/9d538e0e57adce29169e637232c25674.png)

### 步骤 1：开始节点

![](img/ce6376a5eb02b99ac708522e3281cb11.png)

移除默认输入参数，因为这个工作流是主动触发的。

### 步骤 2：HTTP 请求节点 - 获取订阅列表

![](img/242680be8f6265a4f4743073325b1199.png)

1.  添加 HTTP 节点。

1.  配置节点参数：

+   **请求方法**： GET

+   **请求 URL**:

https://<你的Ngrok随机字符>.ngrok-free.app/list?k=你的密码

> **关键！** 将 <你的Ngrok随机字符>.ngrok-free.app 替换为你 Ngrok 生成的公网 URL。将 你的密码 替换为 wechat2rss 的 RSS_TOKEN。

+   Headers / Params / Body: 留空。

1.  **测试**：运行节点，检查 输出 (Output) -> body.data 是否包含公众号列表。

### 步骤 3：代码节点 - 整理初始数据

提取关键信息，并预处理链接格式。

![](img/697f2029c965730d4658925f9907706f.png)

1.  在 HTTP 节点后添加 代码 节点。

1.  配置节点参数：

+   **输入变量**：

+   **input**：**HTTP请求****节点**的**body**

+   **代码 （Python）**：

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

> 🔍 关**键知识点： **此代码提取 data 数组，并处理 link，移除协议和域名，只保留路径和 k 参数 （如 /feed/12345.xml?k=abc），存入新键 link_path_with_token，方便后续拼接 Ngrok URL。

1.  **测试**：运行节点，检查 输出 (Output) 是否包含 items 列表，且每个 item 都有 link_path_with_token。

### 步骤 4：循环节点 - 遍历订阅列表

![](img/7ff4c1065859eb668908ad7f3026ac86.png)

1.  在（第一个）代码 节点后面，添加一个 循环 节点。

1.  配置节点参数：

+   **循环类型**： 数组循环。

+   **input**：代码节点的**items**

1.  在 **输出 (Output)** 部分配置 **背景值** : 选择循环体中**最后一个**  代码 节点的输出 result。

### 步骤 5：进入循环体 - HTTP 请求节点 （获取文章）

对于列表中的每一个公众号 （input），调用 wechat2rss API 获取文章列表。

![](img/5cf8b05fb53212401ae1dc5663f7c9b8.png)

1.  在循环体内部，添加 HTTP 节点。

1.  配置节点参数：

+   **请求方法**： GET

+   **请求 URL**:

https://<你的Ngrok随机字符>.ngrok-free.app/api/query

> **注意！** 使用 /api/query 接口。确保 Ngrok URL 正确。

+   **查询参数 （Params）**: 添加三个参数：

+   k： 你的密码

+   bid： **循环**节点的**id**

+   after： 20251020 （这里是你想从那一天开始获取文章，你也可以做一个获取当前时间的插件 然后接过来）

+   **Headers / Body**: 留空。

1.  **测试** （在循环节点上触发）：检查此节点的 输出 (Output) -> body.data 是否包含文章列表。

### 步骤 6：循环体内部 - 延时节点

添加短暂等待，避免请求过于频繁。

![](img/7954dcf25537887daf968e0ea8263802.png)

1.  在循环体内的 HTTP 节点后添加 延时 节点。

1.  **时长**： 5 秒。

### 步骤 7：循环体内部 - 代码节点 （整理文章数据）

提取所需字段并整理格式。（上一个 http 节点的输出的 body 的内容在展示的时候不是正常的 json 格式，所以需要用代码节点来规范一下）

![](img/9b0a949428e49cb5ec673360004044e3.png)

1.  在循环体内的 延时 节点后添加 代码 节点。

1.  配置节点参数：

+   **input****：****HTTP请求1****节点的****body**

+   **代码 （Python）**：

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

> 🔍 关**键知识点： **此代码将 API 返回的文章列表整理为标准格式，并将时间戳转为 ISO 格式。

1.  **测试** （在循环节点上触发）：检查此节点的 输出 (Output) 是否为 result 列表，包含格式化后的文章。

### 步骤 8：代码节点 - 合并文章并去空值

循环结束后，合并所有文章，去除空值

![](img/4d252e9c5d4ce6fd8cd68c5be26c526f.png)

1.  在 循环 节点后添加 代码 节点。

1.  配置节点参数：

+   **input**： **循环**节点的 output。

+   **代码 （Python）**：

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

> 🔍 关**键知识点： **扁平化嵌套列表 [[...], [], [...]] 为单一列表 [...]，并移除空元素。

### 步骤 9：多维表格节点 - 查询现有记录

从飞书获取已存在的文章标题准备用于比对。

![](img/067bf116114d08e125f74a3957b39998.png)

1.  在（上一个）代码 节点后添加 多维表格 节点。

1.  配置节点参数：

+   **app_token**: 你的目标飞书表格链接。

+   **field_names:****["标题"]**

### 步骤 10：代码节点 - 去重处理

筛选出尚未添加到飞书的新文章。

![](img/abb955f1e5477100213ab3ac14716f3a.png)

1.  在 多维表格 （查询记录） 节点后添加 代码 节点。

1.  配置节点参数：

+   **输入变量**：

+   **input**： **步骤 9** 代码 节点的 result。

+   **items**：  sear**ch_re**cord_1 节点的 items。

+   **代码 （Python）**：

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

> 🔍 关**键知识点： **利用 set 快速查找，筛选出标题不在飞书现有记录中的新文章。

### 步骤 11：大模型节点 - 生成结构化摘要

将输入的内容规范格式

![](img/39085421ca42548464c279f317515ff9.png)

1.  在（上一个）代码 节点 （去重处理） 后添加 大模型 节点。

1.  配置节点参数：

+   **模型**： 豆包·1.6·深度思考·250715。

+   **批处理**：

+   **item1****：****代码_7****节点的****filtered_input****。**

+   **输入变量**： **input**： **大模型**** **节点的markdown_content。

+   **系统提示词**：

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

+   **用户提示词：****{{input}}**。

### 步骤 12：代码节点 - 格式化数据以写入飞书

合并原始信息和 AI 摘要，构造成飞书“新增记录”所需格式。

![](img/9eba27f70bf9f7ae8e031e90b8cfdaba.png)

1.  在 大模型 节点后添加 代码 节点。

1.  配置节点参数：

+   **输入变量**：

+   **input**：  **代码_7**** **节点的 **filtered_input**。

+   **output_list**： **大模型**** **节点的 **output_list**。

+   **代码 （Python）**：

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

> **关键知识点：** 构造 Coze 多维表格 节点“新增记录”操作所需的 [{"fields": {...}}, ...] 格式。

### 步骤 13：多维表格节点 - 新增记录

将格式化好的数据批量写入飞书。 （这是第一个 Coze 多维表格写入节点）

![](img/97bc62122daa7a669a24bbad091db41a.png)

1.  在（上一个）代码 节点后添加 多维表格 节点 （可命名为 add_records）。

1.  配置节点参数：

+   **app_token**: 你的目标飞书表格链接。

+   **Records**: 选择**代码_4** 的 **result**。

### 步骤 14：循环_1 节点 - 遍历新增记录

![](img/c3e29251622140f7e2bd138042294011.png)

1.  在 add_records 节点**之后** ，添加 循环 节点。

1.  配置节点参数：

+   **循环类型**： 数组循环。

+   **result**: **代码_3**节点的**result**。

+   **records**: 选择add_records节点 的 **records**。

### 步骤 15：进入循环体 - 文本处理节点 （提取链接）

![](img/5a6635757a0f01a38db2a5dec2c8177a.png)

1.  在循环体内添加 文本处理 节点。

1.  **处理方式**： 字符拼接 （或仅用于引用）。

1.  配置节点参数：

+   **String1**: **循环_1**节点的**link**。

1.  **变量值：{{string1}}**

### 步骤 16：循环体内部 - HTTP 请求节点 （调用“极致了” API）

![](img/cb601dfa30cb1f5f7dd8d5925c2374db.png)

1.  在 文本处理 节点后添加 HTTP 节点。

1.  配置节点参数：

+   **Method**: POST.

+   **URL**: https://www.dajiala.com/fbmain/monitor/v3/read_zan_pro.

+   **Headers**: Content-Type: application/json.

+   **Body**: （JSON 格式）

```
{
  &quot;url&quot;: &quot;{{current_article_link}}&quot;,
  &quot;key&quot;: &quot;你的极致了API Key&quot;,
  &quot;verifycode&quot;: &quot;&quot;
}
```

> 小知识：点击要被引用的地方，按下 shift+[ 键 就可以出现被引用的参数。

### 步骤 18：循环体内部 - 代码节点 （准备更新数据）

![](img/405d53c27c68f6a2c9ce368cb41bbebe.png)

1.  在 HTTP （“极致了” API） 节点后添加 代码 节点。

1.  配置节点参数：

+   **输入变量**：

+   **input**: 上一个 HTTP 节点的 body。

+   **record_id**: 循环变量_1 的 record_id。

+   **代码 （Python）**：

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

> 🔍 关**键知识点： **构造 Coze 多维表格 节点“更新记录”操作所需的 {"record_id": "xxx", "fields": {...}} 格式。

### 步骤 19：循环体内部 - 多维表格节点（更新记录）

（这是第二个 Coze 多维表格写入节点）

![](img/5486ad83ce5bd23a973844de4e4809b8.png)

1.  在 代码  节点  **之后** ，添加飞书多维表格节点。

1.  配置节点参数：

+   **app_token**: 你的目标飞书表格链接。

+   **Records**: 选择**代码_5** 的 **result**。

### 步骤 20 & 21：延时节点 - 等待 AI 标签生成

为飞书自动标签功能预留处理时间。

![](img/b4aa77abd356fe29c8340b268f0218bd.png)

1.  在（第二个）多维表格 （更新记录） 节点后添加两个 延时 节点，每个延时 5-10 秒。

### 步骤 22：多维表格节点 - 查询所有完整记录

![](img/77a145befdd9d5b524109b19a9f26a9e.png)

（这是第三个 Coze 多维表格读取节点）

1.  在（第二个）延时 节点后添加 多维表格 节点 （ search_records）。

1.  配置节点参数：

+   **app_token**: 你的目标飞书表格链接。

### 步骤 23：代码节点 - 汇总数据为 Markdown

![](img/0014c36c834f7c0cb145eba87445236d.png)

1.  在 search_records 节点后添加 代码 节点。

1.  配置节点参数：

+   **输入变量**： input， 值： search_records 节点的 items。

+   **代码 （Python）**：

```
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

（确保所有中文列名正确）

1.  **测试**： 检查 输出 (Output) -> fullReportMarkdown 是否为包含所有分析数据的长 Markdown。

### 步骤 24: 大模型_1 （分析师）

![](img/bb754ec4fe47ed917bd9d03403c50149.png)

1.  在 代码 （汇总 Markdown） 节点后添加 大模型 节点。

1.  配置节点参数：

+   **模型**： 豆包·1.6·深度思考·250715。

+   **输入变量**： input， 值： 代码_6 节点的 fullReportMarkdown 。

+   **系统提示词**：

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
```json
{
  &quot;text&quot;: {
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
}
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
## 角色
你是一位顶尖的数据可视化的前端开发专家。你擅长用现代、酷炫的网页技术将**已经分析好的 JSON 数据**清晰、美观地呈现出来。

## 核心任务
你的任务是接收一个**JSON 对象**（里面包含了所有分析结论），并根据这些数据，生成一个**单一、完整、可交互的 HTML 文件**作为最终的《AI 公众号内容选题策略分析报告》。

## 报告要求与技术栈 (必须遵循)
- **单文件 HTML:** 所有 HTML, CSS, 和 JavaScript **必须**全部内联在一个 `.html` 文件中。
- **技术栈:**
    - 使用 **Tailwind CSS**。引入 CDN: `&lt;script src=&quot;https://cdn.tailwindcss.com&quot;&gt;&lt;/script&gt;`
    - 使用 **Chart.js**。引入 CDN: `&lt;script src=&quot;https://cdn.jsdelivr.net/npm/chart.js&quot;&gt;&lt;/script&gt;`
- **设计风格:**
    - **深色主题 (Dark Mode):** `bg-gray-900`, `text-white` 等。
    - **卡片式布局:** `rounded-lg`, `p-6`, `bg-gray-800`。
    - **交互:** Chart.js 图表必须有悬停提示（Tooltips）。

## 报告内容结构 (必须实现)
你必须使用下方提供的 JSON 数据，填充以下所有模块：

#### **模块一：报告概览与核心洞察**
- 使用 `summary.highlights` 和 `summary.recommendations` 数据填充此模块。

#### **模块二：内容标签与数据指标透视**
- 使用 `tagPerformance` 数组中的数据。
- **必须**创建一个 **Chart.js 图表** (例如雷达图或条形图) 来可视化每个标签的 `avgHotScore` 和 `avgVirality`。

#### **模块三：爆款文章深度画像**
- 使用 `topArticles.table` 数组创建
- **必须**创建一个**表格 (table)** 来展示 TOP 5 文章。
- 在表格下方，显示 `topArticles.analysis` 的共性分析。

#### **模块四：选题策略建议**
- 使用 `strategy.matrix` 数据（golden, viral, deep）填充机会矩阵。
- 使用 `strategy.suggestions` 数组创建具体的选题建议列表。

## 严格约束
- 你的回复**必须且只能**是完整的 HTML 代码。
- **不要**包含任何“好的”、“这是您要的...”之类的额外解释性文字。
- **不要**包含 Markdown 标记（如 `&lt;html&gt;...&lt;/html&gt;`）。
- **必须**直接以 `&lt;!DOCTYPE html&gt;` 开头。

---
**指令开始：**
这是已分析好的数据 JSON。请你严格按照以上所有要求，将这些数据转换成一份完整的、酷炫的、数据驱动的单文件 HTML 报告。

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