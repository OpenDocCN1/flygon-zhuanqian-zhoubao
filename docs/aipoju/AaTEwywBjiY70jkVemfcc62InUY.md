# 【n8n实战篇】保姆级 n8n 定时获取 reddit 内容并同步到飞书多维表格

> 来源：[https://zo8jrw69j7.feishu.cn/docx/OsZcdVEu2oZt4ExAfr1cbACLnPe](https://zo8jrw69j7.feishu.cn/docx/OsZcdVEu2oZt4ExAfr1cbACLnPe)

> 大家好，我是二师兄，程序员，宝爸，短视频 AIP 教练， 专注 AI 工具、AI 智能体、 AI 编程。

> 踏上取经路比抵达灵山更重要，干起来，再完美。

国内还在卷生卷死，聪明的人已经把目光瞄向了海外。而说起来海外流量分布，就不得不说这张图

![](img/34ccb2a4c1a804912817b7efa3825b87.png)

reddit 占据了 94%的社交流量，所以不管你是想做什么业务，reddit 上肯定值得你去布局。

除了每天手动去刷的方式外，如果有一个“助理”能帮你每天筛选 有价值 的信息，并发送到你的飞书上，那你每天只需要早上起床批阅一下就可以了。

今天二师兄一文讲透，如何上n8n上搭建工作流，定时获取 reddit 内容并同步到飞书。包括核心卡点的解决，比如本地n8n如何公网暴露、reddit如何鉴权、飞书插件的安装全流程等。（有收获一定要点个赞呀 ~ 二师兄继续更新的动力源泉）

工作流截图

![](img/ecd07e20d2ccd60b7567bc77450195e8.png)

飞书效果

![](img/3545c20bb64ffd17b81541a800e36fd3.png)

# 零 整个工作流中的卡点

整个流程中最核心的问题是： 如何解决 reddit 节点鉴权问题。什么意思呢？ 就是你在n8n中去使用reddit节点的时候，需要在reddit官网创建应用，而填写的信息中有一项就是  n8n的回调地址， 用于 reddit 调用你的n8n。

这个解决了，其他一切好说。如下图

![](img/3c3cb433a3e5d0cd5716b5bd80595347.png)

## 一） 到底是什么问题

之前二师兄有写到一篇保姆教程 ，如何在 windows 上 docker 化部署 n8n

[n8n新手看过来！n8n +windows+docker化部署，喂饭级教程](https://zo8jrw69j7.feishu.cn/wiki/O4eZwhvm4iN5QDkFwyvcJqPKnWe?from=from_copylink)

优点很明显：  不需要租用云端服务器，不需要再额外花钱。

缺点也非常明显：  但凡遇到服务鉴权回调，比如 google 鉴权、reddit 鉴权， 回调地址你总不能填写 localhost 格式的吧  ，就像下面这个图

![](img/cceeb8e0bada2ccc8e5bac8d787f63b3.png)

这种是铁定调不通的，只会遇到报错。

## 二） 解决方案是什么

二师兄有两个解决方案建议。

1.  申请云端服务器部署，可能还需要申请域名，这都需要费用。且域名还需要申请备案。

1.  把本地化部署的 n8n 暴露到公网去。有免费的解决方案。

今天二师兄要讲的就是第二种。

## 三）ngrok

上一篇文章讲到 如何为 windows 的 n8n 配置公网地址，方案就是 ngrok，具体可以看这篇

[1招轻松搞定！本地部署n8n公网访问，立省几百块](https://zo8jrw69j7.feishu.cn/wiki/BChJwQ6yTiJczikB6oucqCApnbg?from=from_copylink)

![](img/8e722318aa19c0bec5897dc56ff267c1.png)

也就是说

> 我可以访问  https://8b0df9a2c932.ngrok-free.app 来代替 http://localhost:5678

实际从网页访问效果也是可以的

![](img/5306c60c5d5d66777c86b799ae089de9.png)

但是你去看 工作流中的 reddit 节点鉴权时，会发现他依然显示的是 localhost

![](img/7ee96b48f8ddce45f34ffcc6d62ecb9b.png)

然后我们做一下 curl 测试， 使用公网地址 替换 localhost 的部分

> curl -v https://8b0df9a2c932.ngrok-free.app/rest/oauth2-credential/callback

会发现也是无法回调到的

![](img/e6838fd6a36b6c6a3cb3e0baededa567.png)

那问题的原因就出在：

你无法简单的把 ngrok 的代理地址替换回调地址中的 localhost， 实际调用的地址和界面显示的地址不匹配，会导致 OAuth 鉴权失败。

解决方案是 **在创建 n8n 容器的时候，需要再添**加一个环境变量，WEBHOOK_URL， 详见下图。

![](img/7197049fddb0fba74b2635e4467aee94.png)

然后运行之后，就会发现 n8n 的访问地址也发生了变化 ， 直接变成了公网访问地址

![](img/10ac084b43d59a0e3abeae8c7a9773da.png)

然后我们再打开 n8n 工作流中的 reddit 节点看一下，会发现最上面的回调地址也从 localhost 变成了 ngrok 的代理地址。

![](img/91af47fdbecb0e4cf059b7a062002d5b.png)

然后我们再来执行一次 curl 测试

> curl -v https://8b0df9a2c932.ngrok-free.app/rest/oauth2-credential/callback

会发现成功解决，回调地址已经通了。

![](img/af6e37fa56453a5230c013b21625bf67.png)

接下来就简单了， 我们打开 reddit 的配置鉴权的地址

https://www.reddit.com/prefs/apps

填写 应用名称 name 以及  回调地址 redirect uri 。

![](img/e28ae0345be6f2e7f637ca7aaa69b1e1.png)

接下来 reddit 就会给你返回一个 id 和 secret

![](img/805186c142c9932f83f3735a032c17fc.png)

然后我们回到 n8n 的 reddit 节点鉴权配置页面，依次填入上面的信息，并点击链接测试。

成功的话，会出现下图中的授权页面。

![](img/3688741545f9a0821556c6e0e6faa6e6.png)

然后我们对 reddit 节点进行配置， 我需要的关键词是 n8n ， 所以 Keyword 那里我就配置的是 n8n 。

![](img/92ea7f884a04b7972081acd6d65af246.png)

然后我们执行测试 ，如果你能看到数据返回，说明我们成功打通了 n8n 访问 reddit 的能力。

![](img/012585ee1c1a78403e41a4af3c12f226.png)

好了，到此卡点解决，开始为大家详细讲解工作流。

![](img/f9f069de6a612ac8c5e212008521dc64.png)

# 一 触发器节点

指定了每天晚上半夜进行任务触发，收集 reddit 内容

![](img/a8dff93de4ce37541cd8c5f75bb96406.png)

# 二 reddit 节点

n8n 中是内置 reddit 节点的， 直接添加就可以 ，重点讲一下如何添加鉴权

![](img/07a743deb5659335b03f5b0e82bb7a88.png)

选择 Cretate new credential ，  会出现三个信息。

**第一个是你需要在 reddit 中填写的信息，** 上一篇内容中核心解决的也是这个地址的问题， 千万千万不能是 localhost 开头的

第二个第三个信息来自于 reddit 创建的应用信息。

![](img/603d3c9f6fd5047aabb11f0c26a70d8e.png)

我们打开 reddit 的配置应用入口

https://www.reddit.com/prefs/apps

填写 应用名称 name 以及  回调地址 redirect uri 。

![](img/2218c4d54e3e3b3ae68c9e4bf7dc6348.png)

接下来 reddit 就会给你返回一个 id 和 secret

![](img/5f0cd4148e4e45e024b8e1d1c760e942.png)

然后我们回到 n8n 的 reddit 节点鉴权配置页面，依次填入上面的信息，并点击链接测试。

![](img/17328c8b677cbe10cdec8c65163eb853.png)

然后我们对 reddit 节点进行配置， 我需要的关键词是 n8n ， 所以 Keyword 那里我就配置的是 n8n 。

![](img/cc05875043e87b6f68e230250a893bff.png)

然后我们执行测试 ，如果你能看到数据返回，说明我们成功打通了 n8n 访问 reddit 的能力。

![](img/144062649e7b1ef2962e09017f2f6b2b.png)

# 三  筛选最新的帖子

添加一个 if 节点， 只取 有内容、最近七天且点赞大于 10 的帖子

![](img/23daa92d66f546c2acef82d2ce0874bc.png)

# 四 循环节点

因为条目较多，所以要进行挨个循环处理

![](img/0657c145ce85b1a040d4c97433cfb57e.png)

# 五 获取帖子内容链接评论

拿到每一个条目之后，分成了三条线去获取信息。

![](img/dfa02f9cbaa7095b7c8a6f58e15dd886.png)

获取链接比较简单，就是一个 set 节点

![](img/990ca8003d1587bbee738d54e9904e92.png)

获取内容也是

![](img/f425c67b62d940be382ec22e71c54827.png)

获取帖子评论，又添加了一个 reddit 节点

![](img/f1c34887dfb42014e473fa1621cc92c7.png)

# 六 评论聚合

因为 1 个帖子下面的评论太多了，所以会对评论进行聚合处理

![](img/e01799de1cc4fd21bb7eb812f71f88bc.png)

首先是先从一堆信息里面把评论取出来，放到 comment 变量里面

![](img/5ebe32818e9700df0397a8503e24a789.png)

然后是一个代码节点，对评论进行拼接聚合

![](img/9aa0f83a0c71c9f5c685456119aa6234.png)

# 七  整合最终数据

接下来就需要对前面拿到的 1 个帖子的 url、内容、还有评论整合到一起，用了 3 个节点，第三个 code 节点是对 comment 里面的一些不符合 json 格式的内容进行转义去除什么。

![](img/8c74953bf095acf6dc220dfe48d81d91.png)

# 八 写入飞书多维表格

这一步会稍微麻烦一些，你需要先进行飞书平台配置，然后在 n8n 工作流中还需要装飞书插件，最后才是飞书节点配置。

### 一） 飞书平台准备事项

访问 [飞书开放平台](https://open.feishu.cn/)  → 点击右上角「开发者后台」→「创建企业自建应用」

![](img/f0377d3cd59d9659873c896e5b210409.png)

**填写应用名称和描述（需清晰标识用途）→** 记录生成的 App ID 和 App Secret（关键凭证，需妥善保存）。

![](img/8daeff89a282430b937ee212a730a0bd.png)

激活机器人能力， 操作路径 应用能力 → 添加应用能力 → 机器人 → 添加

![](img/ff543be823a9534e770f2c257caa66f4.png)

> 注意 一定要发布 前往「版本管理与发布」→「创建版本」→ 发布应用，否则会提示“机器人能力未激活”

接下来还需要开通多维表格的权限 ， 入口是 “权限管理”

![](img/3dabab950c3de57bf9cbeb28aebfbcb3.png)

最后发布

![](img/7159f732b9aee8a4e16825d24e104813.png)

###

###  二） 多维表格创建

**创建一个多维**表格， 字段全部都是文本类型， 字段名字必须跟下方保持一致。

![](img/7b96ca3d88b9a2bd112b038e61c043b7.png)

注意要从多维表格的 url 链接中获取两个关于该多维表格的重要信息。

https://zo8jrw69j7.feishu.cn/base/xxxx?table=yyyy&view=vews9N5JJH

**Xxxx 代表  多维表格的 token， y**yyy 代表多维表格的 ID，保留备用。

注意：

这个多维表格一定要授权给文档应用。

![](img/daa8b59aa0bf2a6c407d41df7972efea.png)

添加之后的效果如下

![](img/cf6b91413eb0d34a438644c1d4e2ac96.png)

### 三） n8n 添加飞书 mcp

找到 n8n 左下角的 settings 选项

![](img/452e23a7412718bbf9286ddf8f9d8a02.png)

按照下图进行 飞书 mcp 安装

![](img/2b78927d3ff46455f46b13b5a2fe09d3.png)

### 四）在 n8n 工作流中新增飞书节点

配置如下

![](img/418b7c7afbeef27aabf7c331c55eb126.png)

首先先设置认证方式 ，填入第 1 步中的 appid 和 appsecret

![](img/7bff5649991b98403d15d93c13d9aad3.png)

然后填入 第 2 步的多维表格的 token 和 tableId

![](img/e2f04270a0ed536c50e29d01f30019bf.png)

最后在请求体中，增加以下内容：

> {

> **  "field**s": {

> **      "merge**dT**ext": "{{ $('Code1').item.**json.fie**lds.m**er**gedText }}",

> **   "url"**: "{{ $('**Co**de1').item.json.fields**.url}}",

> "content": "{{ $('Code1').item.json.fields.content}}"

> }

> }

![](img/26c5c2e2fe8c96de7c35aedacb538201.png)

最后执行测试验证

![](img/80bf3e5fd56d2ccd4b517e7d62bb7cc9.png)

以及到飞书多维表格中进行查看

![](img/1abfb88bb3cc8ffa96db28ba735f23f4.png)

因为都是英文的，咱们还可以增加一个翻译字段。

![](img/0f69b211ae539d450bbc521f1c274a1c.png)

最终效果如下

![](img/9a96d874042a5b492240c456efb490fa.png)

# 写在最后

Reddit 信息收集可以通过 n8n 工作流来搞定， 那如果有 AI 能帮助你自动养 reddit 账号，是不是就更有意思了？

感兴趣的小伙伴可以留言 “reddit 自动养号” ， 人多了下期二师兄再肝一期教程。