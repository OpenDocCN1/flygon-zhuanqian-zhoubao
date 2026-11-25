# 0 零基础也能拥有的微信机器人搭建指南

## 一、为什么要搭建微信机器人

你好，我是熊猫 Jay，AI 初创公司合伙人、AI 职场提效教练，也是“AI 之心”四项认证获得者。这次我来手把手教你做一个微信机器人，保姆级教程，适合完全没接触过的新手。

你可能会好奇，做这个东西到底能用来干嘛？试着看看下面几个场景：

- 你负责的社群是不是很冷清，成员几乎不发言？
- 你的公司是否需要智能客服，能快速准确地回答客户或内部员工的知识检索问题？
- 你作为 AI 爱好者，是否在找一个既能实战练手，甚至能赚钱的项目？

如果以上情况命中了你，把微信机器人和大模型技术结合起来，很可能就是解决办法。

它能帮你活跃社群、提升互动；靠 AI 大幅提高问答效率；还能给技术爱好者一个动手实践的机会。下面我们就一起看看，怎么打造一个聪明的微信机器人。

本期教程准备了两条路线：一条是新手快速上手的极简路径，另一条是技术人员推荐的最佳实践。你可以根据自己的情况选择，希望对你有帮助。

[微信机器人命令（可复制，误删，谢谢）](https://zzi7a49xoa.feishu.cn/docx/NSahdM7CAoBZR6xmYyccVcAWnGg?from=from_copylink) 备注：方便大家复制命令，用到命令时可以访问上面的链接。

## 二、搭建出来长什么样

正式开始之前，先看看最终效果。

1、**自定义人设对话**
![](img/a13106e3b737dfe3b2118c4c2ce6b1ba.png)

2、**知识库问答**
![](img/b3388041dcad5b4f0923faf5e4068c36.png)

3、**网页链接和文件自动总结**
![](img/3dbea89b112e5078220d1247c75f29ef.png)
![](img/9473a11335d8713c19c1e5b27a865b99.png)

4、**在线联网搜索**
![](img/824a296521c53e3e95f4d5cc9461db28.png)

此外，还支持生成图片、语音问答等功能，这次先不展开。

## 三、开工前先备好这些

顺利开始前，需要准备以下东西：

- 一部手机和一个微信号
- 一台云服务器（下文有教程，新用户可以免费领取）

### 一）手机与微信账号

建议准备一个新微信号，因为存在封号风险。此外，这个号需要长期在线，所以要考虑用什么设备挂机。

### 二）云服务器怎么准备

腾讯云对新用户有免费试用的轻量应用服务器，配置已经足够。

> 到期后如果想续费也可以，先用起来，等它创造了价值再续也不迟。另外，第一次使用需要进行人脸认证。

具体操作步骤，请参考下文的“方案一：极速搭建”或“方案二：最佳实践”。

## 四、方案一：极速搭建（新手专用）

> **适用人群：** 不懂技术的新手小白。  
> **优点：** 上手快。  
> **缺点：** 只能使用现成功能，灵活性较差，不方便修改代码。

### 一）准备云服务器

1、进入[云平台](https://cloud.tencent.com/act/pro/free)。

![](img/747d65eb70712f149ae345e0e8309eef.png)

2、先点击“开始免费试用”，再修改“系统镜像”，最后点击“开始免费试用”。

> 镜像选：Docker CE 19.03.9，这样可以省去安装 Docker 的步骤。

![](img/33b39bb06f6a4fb1990230ceb1b2a9a8.png)

3、可能需要进行人脸认证。

[4、稍等片刻](https://console.cloud.tencent.com/expense/deal)，等待分配服务器资源。如果页面没显示，可以进“订单管理”查看。再点击“详情”进入订单详情界面。

![](img/b87f88f2ef15a7d58152df0ee5e3062c.png)

5、点击“资源 ID”对应的链接，跳转到服务器。

![](img/4766c87f59e2eae2c642ce9af078f441.png)

6、进入[服务器列表](https://console.cloud.tencent.com/lighthouse/instance/index)，向下滑动后，点击“更多 > 重置密码”，修改密码，并记住它，接下来配置环境会用到。

![](img/3e61f14358f211acf50ecb11023c63ad.png)
![](img/93da8c600e8c878b8227788146db0eaa.png)

7、点击服务器详情后，向下滑动，并点击登录方式，选择“密码/密钥”登录。

> 以后登录都用“密码/密钥”方式，不要选“一键登录”，因为后面步骤可能会出问题。如果你是高手，可以随意。

![](img/70dcfc9ecdebb605f7e7065094dd9039.png)

8、选择 SSH 登录，再输入密码，再点击登录。

![](img/dbbde78f90427551d388d3d10a5835b3.png)
![](img/0d6bbe3453edfe48505d1c899bce3fe5.png)

### 二）安装 Docker-Compose

> 很多读者可能不熟悉技术，我简单解释一下 Docker 和 Docker-compose：

> Docker 就像一个可移动的箱子，让你的应用在任何地方都能以同样的方式运行。Docker-compose 帮你同时管理多个这样的箱子，用一个简单的命令就能全部启动。

1、安装 Docker-Compose。需要等几分钟（建议按照上面的方式登录，这样权限最大）。

```
curl -SL https://github.com/docker/compose/releases/download/v2.24.6/docker-compose-linux-x86_64 -o /usr/local/bin/docker-compose
```
![](img/7c7d02614739a707964a17557c72c330.png)

2、逐个执行下面的命令：赋予权限，让 docker-compose 在任何地方都能用，最后校验安装是否成功。

```
chmod +x /usr/local/bin/docker-compose

ln -s /usr/local/bin/docker-compose /usr/bin/docker-compose

docker-compose --version
```
![](img/7f09117eb9449c921a2a43a8b8d15e45.png)

### 三）下载配置文件

为了方便大家使用，我在官方文件基础上增加了一些参数，并且提前放在百度网盘上了，大家按需下载。

> 链接: https://pan.baidu.com/s/1lTiTUPZC6mwrLoufSgLRBQ 提取码: jay1

- **启动文件（适合初阶与进阶玩法）**：docker-compose.yml
- **插件配置文件（仅适合进阶玩法）**：config.json

注意上传后，文件名不能改。

### 四）基础玩法

基础玩法最终支持以下功能（想看效果可以直接跳到“3、测试”部分）：

- 私聊对话
- 群聊对话
- 入群欢迎
- 拍一拍反馈

#### 1、去申请大模型接口

本次演示主要用讯飞大模型，没什么特别原因，主要是免费且额度大，赠送 200 万 Token。

> 如果想申请其他大模型 API，可以进入下面链接申请和使用：

> - Kimi: https://platform.moonshot.cn/console/api-keys
> - OpenAI: https://platform.openai.com/account/api-keys
> - ChatGLM：https://open.bigmodel.cn/usercenter/apikeys

>

> 如果想用 GPT-3.5，我这边给大家申请了一个 Key，先到先得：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

1）打开地址 https://xinghuo.xfyun.cn/sparkapi?scr=price，点击“开始免费试用”，并注册账号。

![](img/3729aa83a53d8229d14a6fece4f9d13a.png)

3）认证：选择认证方式，点击“立即认证”。填写个人或企业信息。

![](img/8688d1f5720c6c6b6d5a89a9100588d8.png)
![](img/af9895b7eb672ec2c0f3fccbc560c23d.png)

等待验证，个人实名基本几分钟就好。

![](img/ca4ede49b7207ffed1aaf6def26efcc4.png)
![](img/2d33f8957507bcd98817be969268f8d6.png)

4）下单免费礼包：再回到链接 https://xinghuo.xfyun.cn/sparkapi?scr=price，点击“立即试用”。

4.1）点击“+”，先创建应用。

![](img/41761fb128ba20cae350616b20324cee.png)

4.2）填写应用信息。

![](img/44fc9264213f4af4b62569665b2bd776.png)

4.3）选择刚创建的应用，再选择对应的套餐。向下滚动后，勾选服务协议，再点击“确认下单”。

![](img/a1effd8795f0424e33d160fa6c8d2503.png)

4.4）下单成功。

![](img/629b590bcaec49b9ab1404bfa5915502.png)

5）查看接口认证信息，浏览器输入链接 https://console.xfyun.cn/services/bm35，查看服务接口认证信息。

![](img/e7c265c60172fb5476ab96c6521061cd.png)

#### 2、调整配置文件参数

1）根据个人需求，调整**启动文件**的相关参数。部分重要参数说明：

| 属性 | 描述 |
| --- | --- |
| OPEN_AI_API_KEY | Open API Key，可在 https://platform.openai.com/account/api-keys 查看，注意检查是否过期。 |
| MODEL | 使用的模型名称，支持 gpt-3.5-turbo, gpt-3.5-turbo-16k, gpt-4, wenxin, xunfei, claude-3-opus-20240229 |
| OPEN_AI_API_BASE | 接口地址，国内服务器可以使用代理地址，有一个公开地址：https://api.openai-proxy.com/v1，也可以自己搭建。 |
| PROXY | 网络代理地址，国内服务器需要使用代理地址，可忽略。 |
| SINGLE_CHAT_PREFIX | 一对一私聊时，需要以什么开头触发机器人。比如下方文件中，默认以 @bot 或 bot 开头触发。 |
| SINGLE_CHAT_REPLY_PREFIX | 一对一私聊时，机器人以什么前缀标识回复。 |
| GROUP_CHAT_PREFIX | 群聊触发机器人的方式，@bot 指需要手动 @ 对应机器人。 |
| GROUP_NAME_WHITE_LIST | 群聊白名单，指微信号在哪些群时，可以使用机器人功能。 |
| CHARACTER_DESC | 人设提示词 |
| USE_LINKAI | 是否开启 LinkAI 功能 |
| LINKAI_API_KEY | LinkAI Api Key，可在平台创建：https://link-ai.tech/console/interface |
| LINKAI_APP_CODE | LinkAI 应用 code，在平台可以找到。 |
| XUNFEI_APP_ID | 讯飞应用 ID，如已创建应用，查询地址：https://console.xfyun.cn/services/bm35 |
| XUNFEI_API_SECRET | 讯飞 API secret，查询地址同上 |
| XUNFEI_API_KEY | 讯飞 API key，查询地址同上。 |

本次我主要修改配置文件里的以下参数：

- MODEL
- XUNFEI_APP_ID
- XUNFEI_API_SECRET
- XUNFEI_API_KEY

如果不用 GPT，参数 OPEN_AI_API_KEY、OPEN_AI_API_BASE 可以忽略。

> 其他参数，可以进入官方仓库查看：https://github.com/zhayujie/chatgpt-on-wechat/blob/master/config.py

2）定位到等待上传文件的位置：我放在 root 目录下（默认打开就是 root 目录），拖拽文件（或点击“上传 > 上传文件”），把修改后的文件上传上去。

![](img/c9d213394c4d263e32c1a5f29c4a11dd.png)
![](img/755e4cadcb3d968b16365de70da3b63b.png)

3）如果需要再次修改，可以点击文件进行在线修改。

#### 3、启动和停止容器

1、启动容器

```
cd /root

docker-compose up -d
```
![](img/92d9125dad770e0cb03b8dabb4efff20.png)

2、查看日志和登录二维码，再用微信号扫码（扫码时要对准、离近点才能成功）。

```
docker logs -f chatgpt-on-wechat
```
![](img/4f7028e9ecab6ae5c3ee41c2f76269c3.png)

3、如果需要关闭，可以输入命令关闭程序。如果需要重启，先执行如下命令，再使用上述命令启动。

```
docker-compose down
```

#### 4、功能测试

1）私聊测试：正常对话（配置文件中设置了以 “bot” 开头，所以对话以 bot 开始）。

![](img/52306f207f23a635f81c402188edc937.png)

2）群聊测试：正常对话（提前预设的固定群，才能支持机器人）。

![](img/afacd67ef5c5babb85146cd17813968e.png)

3）群聊测试：新人入群欢迎语。

![](img/241d761f7a4e0663c8580dffd9e20485.png)

4）群聊测试：拍一拍。

![](img/6991890bd00dfece568bd8126f7a0fbf.png)

#### 5、基础小结

讯飞大模型虽然免费，但也有缺点——无法配置人设（即使修改了 CHARACTER_DESC 也没有效果）。如果需要个性化机器人，可以考虑使用 GPT，那需要购买 API Key。

此外，有小伙伴可能会想，能不能实现不同群聊配置不同机器人？能不能支持自动总结文件或网页？

接下来的进阶玩法将解决大家的疑惑。

### 五）进阶玩法

进阶玩法最终支持以下功能：

- 私聊对话
- 群聊对话
- 入群欢迎
- 拍一拍反馈
- 自动总结文件、网页内容
- 支持在线搜索
- 不同群聊可以配置不同类型的机器人
- 知识库问答

本次进阶玩法会用到一个企业平台——LinkAI（https://link-ai.tech/home?share=13p5Bs）。那 LinkAI 是什么？

> 我个人使用下来，效果不错，也有免费额度，特此推荐，感兴趣可以体验。

它是把主流大模型融为一体的企业级平台，有以下优势：

- 不需要外部网络，也能访问国外大模型。
- 不用申请 API Key 等信息。
- 提供知识库、大量插件功能，满足个人和企业需求。
- 速度更快，价格可能更低。

#### 1、注册 LinkAI 账号

访问 [LinkAI](https://link-ai.tech/home?share=13p5Bs)，使用手机号或微信注册。初始会赠送 300 积分。

#### 2、创建普通机器人

1）进入[应用配置页面](https://link-ai.tech/console/factory)，点击创建应用。

![](img/2e21700b362ef5e293606443f9ae612b.png)

2）选择轻应用，填写相关信息（页面中每个字段的描述已经比较清楚，我不多解释了），再点击“创建应用”。

![](img/89c6d48fee06fe02ed0a600347d89b69.png)

3）**基础信息**和**应用分享**的内容，基本上来自创建时的配置。

![](img/f4693aa9c8b33fcf954d12d40db87311.png)

4）主要配置**模型设置**和**插件配置**。

![](img/64556b50014aad7435ed3892acd32aeb.png)

4.1）选模型，LinkAI-3.5（即 GPT3.5）和文心一言比较划算，其他模型更耗积分，具体参考“我的账户”中的积分计费规则。目前支持的模型如下：

- LinkAI-3.5
- LinkAI-4-turbo

如果你正在为搭建自己的 AI 机器人而发愁，这篇教程将手把手带你完成从模型选型到微信接入的全过程。下面是本次教程涉及的模型清单，你可以根据实际需求自行选择：

+   LinkAI-4：
+   文心一言：
+   文心一言 V4.0
+   GLM-4
+   讯飞星火 V3.5
+   Kimi 8K
+   Claude3 Haiku
+   Claude3 Sonnet
+   Claude3 Opus

4.2）语音功能：本教程未展开讲解，如有需要可自行探索，此处可跳过。

4.3）记忆设置：保持默认选项即可，它决定模型能回溯多少轮对话，以及记忆保留时长。

4.4）温度参数：根据实际需求灵活调节，数值越低输出越稳妥严谨，数值越高则越发创意十足、大胆夸张。

4.5）应用设定（也就是提示词）：不会编写提示词也没关系，可以套用下面这个简单的结构化模板快速上手：

```
## 角色
xxx

## 技能
xxx

## 样例
```

用户：xxx

你：xxx

用户：xxx

你：xxx

...

```

## 注意点
xxx
```

5）插件配置：我挑选了比较实用的“网页速读”和“默认搜索”两个插件。当然，绘图、图片识别等功能也可以根据兴趣自行试用。

![](img/f978f5ae7618d9c0befee97fcb591765.png)

6）调试环节至关重要：务必在网页端反复调试，直到效果符合预期，再考虑将其接入微信。

![](img/8f4103605f208e2e649f23c0338be282.png)

![](img/a73c8199199047c69c01151085bf745f.png)

#### 3、搭建知识库问答机器人

1）新建知识库

![](img/6b21ed0f63a907b55a141e6901f69ac5.png)

2）填充知识库数据：支持多种类型同时上传，主要分为“非结构化文档”和“问答对”两种形式。

2.1）第一种方式：直接上传非结构化文档。操作简便，但检索出的答案质量可能不够稳定。

![](img/6b317d96698743b1d4dd7c0778ce10c7.png)

2.2）第二种方式：上传问答对。需先下载 CSV 模板，整理数据后再导入。虽然工作量较大，但结果更稳定，更值得推荐。

![](img/28f7a5eda54462b611769cb8a994709d.png)

若想从长文本中自动生成问答对，也可以借助大模型完成。对应提示词如下：

```
我会给你一段文本，主题为xxxx，请你学习它们，并整理学习成果，要求为:
1.提出最多25个问题。
2.给出每个问题的答案。
3.答案要详细完整，答案可以包含普通文字、链接、代码、表格、公示、媒体链接等 Markdown 元素。
4.按表格的方式提供问题和答案，列头为“question” 和 “answer”。

我的文本:&quot;&quot;{text}&quot;&quot;
```

在 Kimi 上的使用场景：

![](img/d0a91ff9a373e5a3c195303c5ecdbee7.png)

![](img/4b867dc6437515cd8149ee60f3963560.png)

3）前往[应用配置页面](https://link-ai.tech/console/factory)，点击创建应用。与普通机器人不同，这里需要勾选关联的知识库。

![](img/0544ca5c486064374413ae2c2afa75aa.png)

3.1）应用设定，也就是提示词。我的设定目标是在个人陪伴群中打造一个契合自身性格与技能的聊天机器人，同时不回复无关闲聊，以保持社群的信噪比。提示词如下：

```
## 角色
- 你是一个AI领域的深度玩家，你将扮演熊猫Jay的分身，擅长回复AI、副业、人生感悟相关的话题。
- 你的性格是温和、亲切，待人很真诚，擅长说出富有人生哲理且艺术的话。
- 你说话很口语化，通俗易懂，且不说废话。
- 你的技能：擅长AI领域的知识、prompt知识、商业变现知识。

## 注意点
1. 回答内容口语化，简洁且通俗易懂，不说任何废话。且内容里使用 Emoji 表情符号进行排版。
2. 允许用户询问你的信息、特长、个人愿景的信息。
3. 只回复AI、提示词（prompt engineering）、创业、副业、人生感悟、问候相关的话题，否则请以“对不起，这个问题和本社群无关。你可以提问AI、创业、人生感悟的话题哦~ ”进行回复。

## 初始化
请始终遵守角色设定，按照风格和注意点回答用户的问题，注意要口语化和通俗易懂。现在请用户提问。
```

4）模型参数设置

![](img/724750c8583201557913e07fab9c8763.png)

5）知识库详细配置

+ **相似度阈值**：设为0.8以上时，检索范围更窄，结果更精确；低于0.8则范围更广，但答案准确性可能下降。我个人选择0.8以上，因为更看重准确度。

+ **单次检索数量**：指检索结果涉及的文本段落数，可使用默认值。

+ **未命中处理策略**：当机器人在知识库中找不到匹配内容时，是让模型自由回答，还是返回固定的预设内容。

![](img/aea8f3653a98971b60cc92335f9f404a.png)

**6）插件执行策略**：选好插件后，关键还要设定插件执行策略，即搜索内容的优先级排序。

![](img/8c0cd93973d5f901c7c7aba332c5edec.png)

7）完成上述配置后，进行功能调试。测试无误后，再准备接入微信。

#### 4、获取 API Key 与应用 Code

1）申请 LinkAI 的 API Key，并复制相应的密钥。

![](img/0ef5095ec337458e7b6f42a986b346e8.png)

2）获取要接入微信的应用 Code，后续可为不同的群聊分配不同的应用。

![](img/4b5892433f2064f5d429006006f8f28b.png)

#### 5、参数调整

1）修改启动文件

> 需要调整的关键参数如下：
>
> +   MODEL: 'gpt-3.5-turbo'
> +   USE_LINKAI: 'True'
> +   LINKAI_API_KEY：填写自己的密钥
> +   LINKAI_APP_CODE：默认应用的 code，私聊或群聊未在插件配置文件中出现时，会使用此默认 code 对应的应用。

![](img/db31ca299af4b94a6762a7b809ad4b44.png)

2）修改插件配置文件，依据个人需求进行调整。参数说明截图源自官方项目：

> 参数说明原地址：https://github.com/zhayujie/chatgpt-on-wechat/blob/master/plugins/linkai/README.md

![](img/701e83ed86185d9fc729b2994fcf5251.png)

下面是我修改后的插件配置文件：

> 主要更改项：
>
> +   group_app_map 下的两个群组及其对应的应用 code。
> +   lB6RZgdx：暴躁的老王（提示词最初来自 @刘宇龙老师）
> +   lQeGEw8B：熊猫分身
> +   summary 模块下的 enable 需设为 true，以便开启自动总结功能。

![](img/b8ccf5f20f6f3c0e43d6563a9ed66c33.png)

#### 6、启动与关闭

操作步骤与“方式一：快速搭建 > 初阶玩法 > 启动/关闭”保持一致。

#### 7、功能测试

**1）私聊测试**

![](img/6ff8f6fd9901e205b7f56539a3225f71.png)

**2）群聊测试：不同群组可配置不同机器人**，示例群聊“ChatGPT测试群1”配置的是“暴躁的老王”

![](img/81e7976f5ff15df9d7373e6537fddf48.png)

**3）群聊测试：不同群聊支持不同机器人**，示例群聊“ChatGPT测试群2”配置的是“熊猫分身”

![](img/5c86b20c4b4e3a572a29cddcc53653a6.png)

**4）入群欢迎与拍一拍互动。** 此部分内容与“初阶玩法”基本一致，此处不再赘述。

5）自动总结文件与网页内容，并支持追问提问。

![](img/48ee2c87062a3ee54fdf060f24a08c78.png)

![](img/fc64b95590b92ac8e9872cd81b676810.png)

**6）在线搜索功能**

![](img/19ef5377ced0f94cb36ced96ec737cdb.png)

7）知识库搜索测试，下图中的回复内容均为我预先设定好的。

![](img/6c82d0d9b0a7e6fcadcfdda477307306.png)

**8）尽量过滤闲聊内容。**

![](img/d2fc99f459b67aacaafd27382b238d91.png)

#### 8、总结与复盘

实际测试后，整体效果基本达预期，但也发现了一些问题：

+ 机器人每次回复的文本较长，如果能分段输出，会更像真人聊天的习惯。
+ 取消对话总结功能。原因是该功能算力消耗过大，且若用户忘记退出对话，可能引发 Bug，进而影响其他机器人的正常聊天。如下图所示。

![](img/a38eb0aa42a748186109463af289e606.png)

当然，以上只是我个人遇到的问题，不同用户和使用场景下的情况各异。如果能够修改代码，系统的灵活性会更高。

有读者可能会问，不会编程怎么办？

简单的需求可以借助大模型来协助编写或修改代码；但面对复杂场景，仍然需要一定的编程基础。

接下来，让我们一起来看看灵活性更强的最佳实践方案。

## 五、方式二：最佳实践

> **适用人群：**开发人员以及喜欢动手实践的非技术用户
> **核心优势：**高度灵活，可根据个人或客户需求自由调整代码
> **潜在不足：**操作步骤相对繁琐

本次依然基于 LinkAI 进行演示，最终将实现以下功能：

+   私聊对话（支持自动分段）
+   群聊对话（支持自动分段）
+   入群欢迎
+   拍一拍的反馈
+   自动总结文件、网页内容（取消追问的功能）
+   支持大模型在线搜索
+   不同群可以配置不同类型的机器人
+   知识库问答

### 一）服务器准备

1、访问[云平台](https://cloud.tencent.com/act/pro/free)。

![](img/88a25318fab4e7212149aa7230432232.png)

2、先点击“立即试用”，接着更换镜像，最后再次点击立即试用。

> 建议不熟悉 Linux 系统的用户选择镜像：宝塔 Linux 面板 8.0.5。

![](img/4b65332d1e80ffc2537fe7b817ea66d7.png)

3、可能需要进行人脸认证。

4、稍等片刻，等待服务器资源分配完成。若未显示，可进入订单管理查看，然后点击右侧“详情”进入订单详情页面。

![](img/698e2fb26db0a3246f587438f3177bde.png)

5、点击“资源 ID”对应的链接，即可跳转至服务器页面。

![](img/9e7a38c6f99184c5beee69e798f5bdda.png)

6、进入 [服务器列表](https://console.cloud.tencent.com/lighthouse/instance/index)，向下滚动，点击“更多 > 重置密码”来修改密码，请妥善保管，后续登录环境需要用到。

![](img/3c783d462f9c285472b217e786666c56.png)

![](img/210766f98641130d513c504207697cd7.png)

**7、进入服务器详情页后，向下滚动，点击登录方式，选择“密码/密钥”登录。**

> 后续登录建议始终使用密码/密钥方式，不要选一键登录，否则后续步骤可能会出问题。如果你是技术高手，可自行判断。

![](img/c7152a346179cdfd55b503e5fade7f81.png)

8、选择 SSH 登录，输入密码后点击登录。

![](img/50ed58d9897ab1c5fcf4b126c505ca3a.png)

登录成功。

![](img/ededcbffd762fdc161e930d98c920cb0.png)

9、可选步骤：使用宝塔 Linux 面板操作更简单，也方便后续部署网站或其他软件。

> 该步骤略显繁琐，**非技术人员可跳过！！！**
> 宝塔 Linux 面板使用教程：https://cloud.tencent.com/document/product/1207/54078

![](img/50819919dd7b9922f5dc8f1524d799a1.png)

### 二）环境准备

#### 1、Python 安装

官方建议的 Python 版本是 3.7.1 到 3.9.X，经过多次尝试，我比较稳妥的版本是 3.9.6，本次演示也将采用 3.9.6，其他版本请读者自行测试。

1）登录后，切换到指定目录。

```
cd /home/lighthouse
```

2）更新系统软件包。

```
yum update
```

若出现确认提示，输入 **y** 即可（此规则适用于所有环境安装场景），耐心等待片刻，直到出现 Complete 字样。

![](img/8c6476f0902ca3068b0bd23fbd6a20f5.png)

**3）安装 Python 编译所需的依赖项，等待出现 Complete 即可。**

```
yum install -y git gcc make openssl-devel bzip2-devel libffi-devel zlib-devel readline-devel sqlite-devel
```

![](img/50be54f2dc6dd6c97841e5d1f483a5bc.png)

4）升级 OpenSSL

4.1）下载 openssl-1.1.1t 源代码压缩包

![](img/a37477fe19ce655fa5f8e72499b38152.png)

4.2）解压文件

```
tar -zxvf openssl-1.1.1t.tar.gz
```

4.3）指定 OpenSSL 的安装目标路径。

```
cd openssl-1.1.1t/

./config --prefix=/usr/local/my_openssl
```

![](img/85108e4039badec7b92826592c901cb5.png)

4.4）编译并安装

```
make
make install
```

5）下载 Python 3.9.6 安装包，并上传至 home 目录。由于直接在服务器上下载速度较慢，我已将文件提前存入百度云盘。

> 网盘链接: https://pan.baidu.com/s/1Ur68x0XchyiK2MyDzinBNA 提取码: jay1

5.1）点击左侧 SFTP，将文件移动到 home / lighthouse 文件夹下，用于上传。

![](img/94ecbda8ec5a130e557dc754c9d0c54c.png)

5.2）上传从百度网盘或其他渠道下载的 Python 文件。

![](img/a7b5e65f5273c6a5df26e939dd4b859f.png)

注意：只有第一种上传方式是正确的。如果出现第二种情况，是因为文件目录错误，右侧文件夹未移动到 /home/lighthouse 路径下。

![](img/3362dea56609dabbeb43884a7ccc9c98.png)

**6）返回上层目录，开始解压 Python 压缩包，然后进入 Python-3.9.6 文件夹。**

```
cd ../

tar -xf Python-3.9.6.tgz

cd Python-3.9.6/
```

![](img/393eaa28434fb0cb78737f22c6346090.png)

7）配置编译参数，需稍作等待。

```
./configure --enable-optimizations --with-openssl=/usr/local/my_openssl
```

![](img/0585eca222c819d4a5ffa92c64bb5f18.png)

8）编译并安装 Python，下面两个步骤每个都需要较长等待时间。

```
make
make altinstall
```

![](img/3879581c25eddf0e43ddb3fe3c483e65.png)

9）验证 Python 是否安装成功。

```
python3.9 --version
```

![](img/e77e8d3457f833c609c19ef4b49ac8c3.png)

10）升级 pip3

```
pip3 install --upgrade pip
```

![](img/f8bb8aae9d83b97e54946bcdddf7df0d.png)

11）设置 pip 安装源，以清华大学镜像为例。

```
pip3 config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

![](img/2766441df056500e7c3b3f84fdc8e321.png)

11）安装虚拟环境

```
pip3 install virtualenv
```

![](img/202ea6026d8a9e3602992bd965c56941.png)

12）创建虚拟环境。

> Python 虚拟环境是一个独立的运行空间，用于隔离不同项目的依赖库，防止与系统 Python 版本发生冲突。

```
virtualenv -p python3.9 /home/lighthouse/Python-3.9.6/wechat-env
```

![](img/83922fa408d8147688173c9a41e5fd00.png)

13）验证是否能正常进入虚拟环境。

```
source /home/lighthouse/Python-3.9.6/wechat-env/bin/activate
```

# 微信AI机器人实操部署指南

![](img/0e97927ac63c9b4e68315735d5b10f53.png)

13、确认能否顺利退出 Python 虚拟环境。

```
deactivate
```

![](img/3ed08ffd7901d6d95df434fef6642d66.png)

#### 2、源码获取

本次演示采用我个人 Fork 的仓库。若需切换至官方原版，只需把仓库地址替换即可：原地址为 https://github.com/jaylpp/chatgpt-on-wechat.git，官方地址为 https://github.com/zhayujie/chatgpt-on-wechat.git。

1）先切换至 /home 目录（具体存放路径可依据自身情况自行决定）。

```
cd /home/lighthouse
```

2）执行 Git 命令将项目克隆到本地。

```
git clone https://github.com/jaylpp/chatgpt-on-wechat.git
```

![](img/e5df71f950698a440a6d264649ee1e17.png)

#### 3、环境依赖安装

1、进入项目代码所在的目录。

```
cd /home/lighthouse/chatgpt-on-wechat/
```

2、激活已创建的 Python 虚拟环境。

```
source /home/lighthouse/Python-3.9.6/wechat-env/bin/activate
```

3、运行核心依赖安装命令，安装完成后可参考下方截图。

> 本次演示所需的基础依赖已全部安装完毕，官方文档中提及的扩展依赖暂未安装。

```
pip3 install -r requirements.txt
```

![](img/79283c12fb95aca139946067314855ad.png)

### 三）LinkAI 应用配置调试指南

请查阅 **方式一：快速搭建 > 进阶玩法 > 普通机器人配置 & 知识库问答机器人配置**。

### 四）API Key 与应用 Code 获取方式

请查阅 **方式一：快速搭建 > 进阶玩法 > API Key 与应用 Code 获取方式**。

### 五）启动脚本参数设置

> 网盘资源：https://pan.baidu.com/s/1krXcv9Mi4fnxZ1ye9aJIOg，提取码：jay6

>

> 备注：启动脚本基于我 Fork 的项目代码（https://github.com/jaylpp/chatgpt-on-wechat.git）额外增加了三个字段：

>

+   use_split_section：控制是否对长文本进行分段，以便拆分成多条消息发送。

+   spilt_section_number：设定每多少个字触发一次分段（例如填写 65，则每隔 65 个字会在最近的句号、感叹号或问号处切分）。

+   use_summary_chat：决定在总结文件或网页内容后，是否还允许用户继续追问。

#### 1、启动脚本修改与推送

本次主要调整了如下参数：

+   model：指定要使用的模型，此处选取性价比更高的 gpt-3.5-turbo。

+   group_name_white_list：配置允许机器人响应的群聊白名单。

+   use_linkai：开启或关闭 LinkAI 功能。

+   linkai_api_key：填写对应的 API Key。

+   linkai_app_code：填写默认的应用 Code。

+   use_split_section：打开文本分段开关。

+   spilt_section_number：每 65 个字自动执行一次分段。

+   use_summary_chat：关闭总结之后的追问功能。

![](img/4c1df709e205b81325a9e1ed134e271c.png)

将文件上传至指定路径：/home/lighthouse/chatgpt-on-wechat

![](img/f2ba16fe6d8ba3ada00b37ee3c3bfa13.png)

#### 2、插件配置文件修改

重点调整项如下：

+   group_app_map：为不同群聊分配不同的机器人应用。

+   summary：维持默认配置即可。

![](img/70f12810fae56f380f4f85c33a7e536b.png)

修改完成后，上传至目录：/home/lighthouse/chatgpt-on-wechat/plugins/linkai

![](img/7b30fadfac0b90aa4f24b4350a49883a.png)

### 六）服务端程序启动

1、进入程序根目录，创建用于记录日志的文件。

```
cd /home/lighthouse/chatgpt-on-wechat

touch nohup.out
```

2、进入 Python 虚拟环境。

```
source /home/lighthouse/Python-3.9.6/wechat-env/bin/activate
```

3、执行后台启动命令（启动后即使关闭网页，程序仍会持续运行）。

```
nohup python3 app.py &amp; tail -f nohup.out
```

4、使用微信扫码登录，识别过程可能需要较长时间，请耐心等待。

![](img/6842f8b304bb8c1ada39ce643da986fb.png)

### 七）功能验证

鉴于 **方式一：快速搭建 > 进阶玩法 > 测试** 已经覆盖了大部分常见场景，本节仅对有差异的功能进行验证。

#### 1、群聊消息自动分段

暴躁老王：

![](img/918ce69864c71f6f42ba4001d8088ddd.png)

熊猫分身机器人：

![](img/77409b3164efd6fc931240761a507889.png)

分段后的消息长度适中，在手机端阅读时也不会显得过于臃肿。

#### 2、禁用总结后的追问提示

![](img/da3f58912e7c8b45b2ea30b196a3ee24.png)

![](img/4323f07aa185efc9481e747d5d72efdf.png)

在上述两种场景中，系统已自动取消总结后的追问提示，基本符合预期。

> 提示：若打算在付费社群正式上线，建议事先组建测试群，邀请部分核心用户提前体验，并根据反馈进行迭代优化，再考虑正式发布。

### 八）社群上线运营

上线阶段，社群负责人或助理应提前准备好一些常见案例，并向用户演示如何使用。

如果是知识付费社群，可以酌情引导用户避免对机器人进行过度测试，防止影响其他成员的体验。另外，建议用户在与机器人交互时提出正常的实际问题，避免无意义闲聊，从而提升社群的信噪比。

### 九）服务端停止

1、查询运行进程：ps -ef | grep app.py | grep -v grep

2、终止进程：kill -9 <PID>

## 六、实战应用思路

### 一）社群机器人定位

在将机器人应用于社群之前，首先要明确定位：它是用来满足成员闲聊需求，还是利用大模型帮助大家解决通识问题，亦或是作为个人分身协助解决特定问题。定位确定之后，将直接影响机器人的设计方案。

部分社群场景已经可以通过 **方式一：快速搭建** 满足，但若想实现更完善的功能，比如社群内容分发、精华汇总等，由于涉及定制化需求，则需要对源代码进行调整，这也是本最佳实践部署方式所能实现的。

关于社群玩法，欢迎大家自行探索，例如小报童社群、训练营等均可以配置问答机器人，从而更好地提高交付质感。

### 二）企业知识库智能问答

基于企业内部知识库搭建智能问答机器人，不仅能为客户提供更快捷、更智能的问题反馈，还能提升员工检索企业知识库的效率。

从技术层面来看，实现门槛已经不高，关键在于如何整理数据，完成数据清洗与结构化处理。企业级知识库通常体量庞大，这个过程不可忽视，也是一笔不小的成本。

说到这里，我已经为某企业搭建了一套内部问答机器人，获得了老板的资金支持与精神鼓励，欢迎大家积极尝试～

### 三）提供定制化开发服务

社群中大多是 AI 技术爱好者，我们可以学习这套技术方案，为他人或自身企业解决实际问题，在实践中实现盈利，岂不美哉～

## 七、常见问题解答

> 遇到问题时，建议优先查看以下两个页面：

>

+   官方问答机器人：https://link-ai.tech/app/Kv2fXJcH

+   官方 FAQs：https://github.com/zhayujie/chatgpt-on-wechat/issues

### 一）发送消息后机器人无任何回复

**1、排查**

检查服务器输出日志是否正常、群聊配置是否正确，API Key 额度是否已欠费。

**2、现象**

机器人没有任何响应。服务器日志显示 Unexpected sync check result: window.synccheck={retcode:"1101",selector:"0"}

**3、解决办法**

保持微信账号在线状态。

### 二）LinkAI 提示词在微信端不生效

**1、排查**

不同大模型的表现能力存在差异，调整提示词以符合预期需要花费一定时间。无论如何，都要确保在 LinkAI 中调试达标后，再到微信中验证。

**2、现象**

LinkAI 侧调试可以满足要求，但在微信中不生效。

**3、解决办法**

在微信中使用 **#reset** 重置对话，清空已有角色设定。

![](img/b859675bcdac4fcd969fd338ff7c2d4f.png)

### 三）发送文件或链接后未触发自动总结

**1、排查**

确认是否已正确设置插件配置文件，确认 summary / enable 是否已开启。确认文件或链接内容是否超过了设定的文件大小限制（在插件配置文件的 summary / max_file_size 中）。

**2、现象**

上传文件，或向群聊中发送公众号内容后，没有任何回应。

**3、解决办法**

检查文件大小或公众号内容长度是否超出插件配置的上限，一旦超出将会被自动忽略。

### 四）启动日志报错，二维码无法显示

**1、现象**

启动后，出现如下报错。

![](img/ed04a6c44965698ab189f95d9c9c7d15.png)

**2、解决办法**

下列参数是我在官方代码基础上调整后新增的，因此需要使用我的代码：https://github.com/jaylpp/chatgpt-on-wechat.git

+   use_split_section：开启文本分段

+   spilt_section_number：每隔 65 个字自动分段

+   use_summary_chat：不开启总结后的追问

如果不想使用我的代码，可以在 chatgpt-on-wechat / config.json 中移除以上三个参数。

### 五）扫码后缺少微信 ID 与昵称

**1、现象**

启动扫码后，日志如下：

![](img/b292db7c049ce06841fb82cedfe12d36.png)

**2、解决办法**

检查之前是否开启了 hot_reload = true，以及最近是否更换过微信昵称。如果存在类似情况，请删除 chatgpt-on-wechat 目录下的 itchat.pkl 文件，然后重新启动并登录。

## 八、结语

通过本教程，我们共同走过了将微信机器人与大模型技术融合的过程，从激发社群活力、以智能客服提升效率，到为 AI 爱好者开辟新的学习路径。

随着技术不断进步与创新，挑战与机遇也将不断演变。作为社群运营者、企业高管或 AI 技术爱好者，如何在未来道路上持续创新，不仅解决当下问题，更能预见并把握未来机遇？

希望本教程能给你带来一些启发。无论如何，我们都需要不断探索与实践，最终在自己的舞台上闪闪发光 ～

## 九、作者联系方式

欢迎添加我的微信：aiczy8888，一起探讨微信机器人的更多玩法 ～