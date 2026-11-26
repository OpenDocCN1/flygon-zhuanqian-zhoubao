# n8n 自动化：定时抓取 Reddit 内容并同步至飞书多维表格

嗨，我是二师兄——程序员、宝爸、短视频 AI 教练，专注 AI 工具、智能体及 AI 编程领域。

当下国内市场内卷严重，越来越多人将目光投向海外。说到海外流量版图，这张图非常有代表性 ![](img/34ccb2a4c1a804912817b7efa3825b87.png)。Reddit 独占了 94% 的社交流量，因此无论你打算做哪类业务，在 Reddit 上布局都很有价值。

若不想每天手动刷帖，有没有一个“助理”能替你每天筛选高价值信息，并推送到飞书？那样你每天早上只需查看一遍即可。

本文将手把手教你在 n8n 中搭建工作流，实现定时抓取 Reddit 内容并同步到飞书多维表格。重点攻克本地 n8n 公网暴露、Reddit 授权验证、飞书插件安装等核心难点。（觉得有用记得点赞，这是我更新的动力）

工作流截图

![](img/ecd07e20d2ccd60b7567bc77450195e8.png)

飞书效果

![](img/3545c20bb64ffd17b81541a800e36fd3.png)

# 零 工作流中的核心卡点

整套流程里最关键的难点，是 Reddit 节点的身份验证。具体来说，在 n8n 调用 Reddit 节点前，你需要在 Reddit 官网创建应用，其中必须填写 n8n 的回调地址，以便 Reddit 能够回调你的 n8n 实例。

解决了这个问题，其他环节都迎刃而解。如下图所示：

![](img/3c3cb433a3e5d0cd5716b5bd80595347.png)

## 一）问题出在哪里

此前我曾发布过一篇关于在 Windows 上用 Docker 部署 n8n 的入门指南，详情可参阅之前的教程。

该方案优势明显：无需租赁云服务器，也不用额外花钱。但缺点也很明显：一旦涉及服务鉴权回调（例如 Google 授权、Reddit 验证），回调地址就没法填 localhost 开头的地址，如下图所示：

![](img/cceeb8e0bada2ccc8e5bac8d787f63b3.png)

这种做法注定会报错，无法成功。

## 二）破解之道

针对这个问题，我提供两种思路。

第一种是部署到云服务器，可能还得申请域名，涉及费用，域名还要备案。

第二种是把本地运行的 n8n 暴露到公网，有免费方案可用。

本文将重点讲解第二种方法。

## 三）使用 ngrok

之前的一篇文章介绍了如何为 Windows 上的 n8n 配置公网地址，方案采用 ngrok，详情可参阅相关教程。

![](img/8e722318aa19c0bec5897dc56ff267c1.png)

换言之，你可以通过 https://8b0df9a2c932.ngrok-free.app 来代替 http://localhost:5678，网页访问效果也正常 ![](img/5306c60c5d5d66777c86b799ae089de9.png)。

但当你检查工作流中的 Reddit 节点鉴权时，会发现回调地址仍显示 localhost ![](img/7ee96b48f8ddce45f34ffcc6d62ecb9b.png)。

接着用 curl 命令测试，将 localhost 部分替换为公网地址：

> curl -v https://8b0df9a2c932.ngrok-free.app/rest/oauth2-credential/callback

结果发现仍然无法成功回调 ![](img/e6838fd6a36b6c6a3cb3e0baededa567.png)。

问题根源在于：你不能简单地把 ngrok 的代理地址替换掉回调地址里的 localhost。因为实际调用地址与界面上显示的地址不一致，会导致 OAuth 验证失败。

解决办法是：创建 n8n 容器时，额外添加环境变量 WEBHOOK_URL，详见下图。

![](img/7197049fddb0fba74b2635e4467aee94.png)

运行之后，n8n 的访问地址会直接变为公网地址。

![](img/10ac084b43d59a0e3abeae8c7a9773da.png)

再次打开工作流中的 Reddit 节点，你会发现最上方的回调地址已经从 localhost 变成了 ngrok 的代理地址。

![](img/91af47fdbecb0e4cf059b7a062002d5b.png)

再执行一次 curl 测试：

> curl -v https://8b0df9a2c932.ngrok-free.app/rest/oauth2-credential/callback

这次成功了，回调地址已通。

![](img/af6e37fa56453a5230c013b21625bf67.png)

接下来比较简单：打开 Reddit 的鉴权配置页面 https://www.reddit.com/prefs/apps ![](img/e28ae0345be6f2e7f637ca7aaa69b1e1.png)，填写应用名称 name 和回调地址 redirect uri。

Reddit 会返回一个 id 和 secret。

![](img/805186c142c9932f83f3735a032c17fc.png)

回到 n8n 的 Reddit 节点鉴权配置页面，依次填入上述信息并点击测试连接。成功后会出现授权页面。

![](img/3688741545f9a0821556c6e0e6faa6e6.png)

接着配置 Reddit 节点，我设定的关键词是 n8n，因此 Keyword 字段填写 n8n。

![](img/92ea7f884a04b7972081acd6d65af246.png)

执行测试，若能看到数据返回，就说明 n8n 已成功连通 Reddit。

![](img/012585ee1c1a78403e41a4af3c12f226.png)

难点已攻克，下面开始详细拆解工作流。

![](img/f9f069de6a612ac8c5e212008521dc64.png)

# 一 触发器设置

设置每晚凌晨触发任务，自动采集 Reddit 内容。

![](img/a8dff93de4ce37541cd8c5f75bb96406.png)

# 二 Reddit 节点配置

n8n 自带 Reddit 节点，直接添加即可。重点讲解如何完成鉴权配置。

![](img/07a743deb5659335b03f5b0e82bb7a88.png)

选择 Create new credential，会出现三个信息。

![](img/603d3c9f6fd5047aabb11f0c26a70d8e.png)

第一项是你在 Reddit 后台需要填写的内容（即前文重点解决的回调地址问题，绝对不能是 localhost 开头）。

第二、三项则来自 Reddit 创建的应用信息。

打开 Reddit 应用配置入口 https://www.reddit.com/prefs/apps ![](img/2218c4d54e3e3b3ae68c9e4bf7dc6348.png)，填写应用名称 name 和回调地址 redirect uri。

Reddit 会返回 id 和 secret。

![](img/5f0cd4148e4e45e024b8e1d1c760e942.png)

回到 n8n 的 Reddit 节点鉴权配置页面，依次填入上述信息并测试链接。

![](img/17328c8b677cbe10cdec8c65163eb853.png)

配置 Reddit 节点时，我需要的关键词是 n8n，所以 Keyword 字段设为 n8n。

![](img/cc05875043e87b6f68e230250a893bff.png)

执行测试，若能获取到数据，说明 n8n 已成功打通 Reddit。

![](img/144062649e7b1ef2962e09017f2f6b2b.png)

# 三 筛选最新帖子

添加 IF 节点，仅保留有内容、最近七天内且点赞数超过 10 的帖子。

![](img/23daa92d66f546c2acef82d2ce0874bc.png)

# 四 循环处理

由于条目较多，需要逐个循环处理。

![](img/0657c145ce85b1a040d4c97433cfb57e.png)

# 五 提取内容、链接与评论

拿到每条数据后，分三条线分别提取信息。

![](img/dfa02f9cbaa7095b7c8a6f58e15dd886.png)

获取链接很简单，用一个 Set 节点即可。

![](img/990ca8003d1587bbee738d54e9904e92.png)

获取正文内容同样简单。

![](img/f425c67b62d940be382ec22e71c54827.png)

获取帖子评论，则需要再添加一个 Reddit 节点。

![](img/f1c34887dfb42014e473fa1621cc92c7.png)

# 六 评论聚合处理

单个帖子下的评论数量通常很多，因此需要对评论进行聚合处理。

![](img/e01799de1cc4fd21bb7eb812f71f88bc.png)

首先从大量信息中提取评论，存入 comment 变量。

![](img/5ebe32818e9700df0397a8503e24a789.png)

然后使用代码节点，将评论拼接聚合。

![](img/9aa0f83a0c71c9f5c685456119aa6234.png)

# 七 整合数据

接下来需要将单个帖子的 URL、正文和评论整合在一起，共使用了三个节点。其中第三个 Code 节点负责处理 comment 中不符合 JSON 格式的内容，进行转义和清理。

![](img/8c74953bf095acf6dc220dfe48d81d91.png)

# 八 数据写入飞书多维表格

此步骤相对复杂，需要先在飞书平台完成配置，接着在 n8n 工作流中安装飞书插件，最后再配置飞书节点。

### 一）飞书平台前期准备

访问飞书开放平台，点击右上角「开发者后台」，选择「创建企业自建应用」。

![](img/f0377d3cd59d9659873c896e5b210409.png)

填写应用名称与描述（需清晰标注用途），并记录生成的 App ID 与 App Secret（关键凭证，请妥善保管）。

![](img/8daeff89a282430b937ee212a730a0bd.png)

激活机器人功能：应用能力 → 添加应用能力 → 机器人 → 添加。

![](img/ff543be823a9534e770f2c257caa66f4.png)

注意：必须前往「版本管理与发布」→「创建版本」→ 发布应用，否则会提示“机器人能力未激活”。

还需开通多维表格权限，入口在“权限管理”。

![](img/3dabab950c3de57bf9cbeb28aebfbcb3.png)

最后完成发布。

![](img/7159f732b9aee8a4e16825d24e104813.png)

### 二）创建多维表格

新建一个多维表格，所有字段均设为文本类型，字段名称需与后文保持一致。

![](img/7b96ca3d88b9a2bd112b038e61c043b7.png)

从多维表格的 URL 中提取两个关键信息。例如链接 https://zo8jrw69j7.feishu.cn/base/xxxx?table=yyyy&view=vews9N5JJH 中，xxxx 是多维表格的 token，yyyy 是多维表格的 ID，请妥善保存。

注意：该多维表格必须授权给文档应用。

![](img/daa8b59aa0bf2a6c407d41df7972efea.png)

添加完成后的效果如下。

![](img/cf6b91413eb0d34a438644c1d4e2ac96.png)

### 三）在 n8n 中安装飞书 MCP

找到 n8n 左下角的 Settings 选项。

![](img/452e23a7412718bbf9286ddf8f9d8a02.png)

按图完成飞书 MCP 安装。

![](img/2b78927d3ff46455f46b13b5a2fe09d3.png)

### 四）在 n8n 工作流中添加飞书节点

配置如下。

![](img/418b7c7afbeef27aabf7c331c55eb126.png)

首先设置认证方式，填入第一步中的 App ID 和 App Secret。

![](img/7bff5649991b98403d15d93c13d9aad3.png)

接着填入第二步中的多维表格 Token 和 Table ID。

![](img/e2f04270a0ed536c50e29d01f30019bf.png)

最后在请求体中添加以下内容：

{
  "fields": {
    "mergedText": "{{ $('Code1').item.json.fields.mergedText }}",
    "url": "{{ $('Code1').item.json.fields.url }}",
    "content": "{{ $('Code1').item.json.fields.content }}"
  }
}

![](img/26c5c2e2fe8c96de7c35aedacb538201.png)

执行测试验证。

![](img/80bf3e5fd56d2ccd4b517e7d62bb7cc9.png)

并在飞书多维表格中查看结果。

![](img/1abfb88bb3cc8ffa96db28ba735f23f4.png)

由于字段均为英文，你也可以添加一个翻译字段。

![](img/0f69b211ae539d450bbc521f1c274a1c.png)

最终效果如下。

![](img/9a96d874042a5b492240c456efb490fa.png)

# 写在最后

Reddit 信息收集可以通过 n8n 工作流实现，那如果有 AI 能帮你自动养 Reddit 账号，岂不更有趣？

感兴趣的朋友可以留言“reddit 自动养号”，如果人数足够，下期我会出一期专门教程。
