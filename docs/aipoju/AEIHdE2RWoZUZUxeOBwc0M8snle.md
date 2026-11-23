# 从 0 到 1 跑通 Creem 支付：AI 编程新手如何让 AI 工具站接收美金订阅（完整复盘）

> 来源：[https://a1feq6r55c4.feishu.cn/docx/AEIHdE2RWoZUZUxeOBwc0M8snle](https://a1feq6r55c4.feishu.cn/docx/AEIHdE2RWoZUZUxeOBwc0M8snle)

> 大家好，我是笑鹏，在为期两个月的破局行动家AI编程加强营中，跟着行动手册上的案例和@百里登风 教练的实操演示跑通了 Creem 的正式支付功能，让个人开发的 AI 工具站具备正式接收用户支付美金订阅套餐的功能。

> 由于涉及到收款为用户提供 AI 服务，过程中各个环节很认真对待，一次性通过 Creem 的邮件审核，也踩了不少坑。现复盘下从0到1跑通 Creem 正式支付功能的全流程，希望我的踩坑经历能帮你少走一些弯路。

# **前言**

**通过本文的学习，你将收获：**

+   从“不会接支付”到“能跑通真实付费系统”的开发能力

+   如何准备产品官网与域名邮箱，让支付平台认可你的项目

+   如何从零注册 Creem，并跑通测试模式支付

+   如何在本地和线上完整调试支付链路

+   Creem 正式支付如何申请、如何提高审核通过率

+   真实踩坑经验分享，和少交学费、少返工、少踩雷的开发建议

**先**预览一遍AI工具站通过接入 Creem 接收来自信用卡支付的订阅费，对 Creem 支付有个大体的认识：

接入 Creem 正式支付功能的 AI工具站，在用户点击想要购买的套餐时，会跳转到相应的 Creem 支付页面。

![](img/e2e501addfa9002dc3136823d8463754.png)

用户在 Creem 提供的安全结账页面使用信用卡支付。

![](img/bf26b7995ab98a3b39ec76eb92f3dbdc.png)

在用户支付成功后弹出成功支付界面，随后就可以使用购买的套餐了。

![](img/bc3250c7f44bc29dfe915e2c873d1c73.png)

我作为开发者则可以在下图的 Creem 数据看板中看到自己的收入情况，以及处理退款、提现等。

![](img/e25376b016037b0d6d357d00ef46a1aa.png)

# **1 为什么要接 Creem**

Creem 是一个面向 SaaS、数字产品 的金融基础设施平台（Financial OS / 嵌入式金融）服务商。

它将自己定位为 “Merchant of Record”（MoR，即交易真正承担方）之一，承担交易处理、税务、合规、退款、争议处理等职责，让产品方把这些金融与合规层面的复杂性“交给 Creem”。

它还在布局更高级的嵌入式金融功能（例如收入分成、AI 驱动的定价 / 协商、忠诚度 /奖励系统等）。

Creem 最大的价值之一是 帮中国开发者解决“出海收款 + 税务合规”的痛点，直接可以用个人身份注册，支持支付宝收款。

**如果你想让个人的AI编程出海项目快速具备「可收费」能**力，Creem 是较为简单、友好的选择。

# **2 前置准备**

## 2.1 准备网站

在接入 Creem 之前，我先搭建了一个产品网站，让它具备一个可展示、可试用、可验证的基本形态。

我的产品网站基本信息如下：

+   通过 v0.app 从 https://nanobanana.ai/ 复刻的一个 nanobanana AI 生图网站

+   基于 Next.**js 16 + Reac**t 19 打造的 AI 图片编辑 SaaS

+   整个界面通过 Tailwind CSS v4 + shadcn/ui 打造，现代、美观、响应快

+   集成 OpenRouter 提供的 Gemini 2.5 Flash Image 模型，支持智能图片生成

+   采用 **Supabase SSR** 作为后端认证体系，提供 GitHub / Google OAuth 登录

+   使用数据库函数实现 **原子化扣费的积分系统**（2 积分生成一张图）

+   完整跑通 SaaS 常见闭环：免费试用 → 付费订阅 → 积分按量使用

+   设置三档实际可用的**月付 / 年付 **套餐：

+   **Basic：150 积分**

+   **Pro：800 积分**

+   **Max：4600 积分**

+   通过Cloudflare给网站设置了子域名：https://nanobanana.xiaopeng.space/

（备注：如果想要正式产品化，建议购买一个和产品名称或特征直接挂钩的域名，比如：https://nanobanana.com/，我这里因为是作为一个练习项目，出于成本考虑才设置的子域名）

**准备这个网站对后续申请 Creem 的正式支付**起关键的作用，它让平台看到我们做了一个真实存在、有功能、有付费场景的产品，而不是空白页面或实验项目。

![](img/4199894e9769cef96a4e11619bd06db0.png)

## 2.2 注册域名邮箱

为了提升产品网站的可信度，我准备了一个独立的域名邮箱：nanobanana@xiaopeng.space

使用的是 **Zoho Mail** 免费邮箱方案：

+   支持自定义域名

+   配置简单

+   可靠性高

使用域名邮箱取代 Gmail/QQ 邮箱，用来注册 Creem、对外沟通会显得专业一些，会让整个项目更具有“产品感”，也更符合支付平台对「真实项目」的基本判断。

Zoho邮箱注册网址：https://mailadmin.zoho.com/，可使用Google账号直接注册

这里如果是个人使用选免费版本就可以了，涉及到组织内部多账号管理再考虑开通付费版本。

![](img/d5112fa9d88a15a7d611d6debe5542d5.png)

Zoho管理员仪表盘：https://mailadmin.zoho.com/cpanel/home.do#dashboard

在这里可以对该域名邮箱和名下的子账号进行管理

![](img/b1e0060b1eb8785581b122e6c1091f9a.png)

Zoho邮箱邮件管理：https://mail.zoho.com/

这里可管理Zoho邮箱的邮件收发

![](img/47dfd1b428451fdae6a2ebd77269b7af.png)

如果是做正式的产品，域名邮箱建议申请为 supports@nanobanana.com 之类的，显得更专业一些，一看邮箱名就知道这是提供专业支持服务的邮箱。

> 2[0 成本实现域名邮箱自由！Cloudflare + Resend 完美方案，告别昂贵企业邮](https://my.feishu.cn/docx/KS3sd2v0wottAKxXDPUcommcnLe?from=from_copylink)26.01.20补充：域名邮箱申请可参考心橙老师这篇，使用Cloudflare+Resend的免费方案：

# **3 Creem 账号开通**

## 3.1 账号注册

Creem 官网网址：https://www.creem.io/

支持 Google 账号注册或邮箱注册。

![](img/c3e438dbb094fbb69be7394d03f9483e.png)

## 3.2 商店开通

注册登录之后，创建一个商店，商店名任取，自己能区分就行，Creem 里支持创建多家商店。

![](img/49103869821e81d60776271a8a877239.png)

## 3.3 创建收款账户

进入刚创建的商店，点 Balance -> Payout Account -> Create New Accout。如果右上角的 Test mode 高亮了，需要先取消 Test mode 才有 Create New Account 选项。

![](img/175312caf6d7adaf396418c36d57bfb7.png)

点击 Create New Accout 后会弹窗让你完善业务细节。

![](img/0ca4c27cd93db1656421b0d93acdc746.png)

业务类型选个人。

![](img/8a08ef0e6280fd1e20d839bc64f1bc78.png)

税务居住国选中国，下边的三项勾选上。

![](img/669256c951423935d36deac25c4d7114.png)

产品准备情况如实填写，还在开发测试中的选no。

![](img/a76abb552e7923063d7ff47e8c249b2a.png)

全名按照护照/港澳通行证上的写法来写，这里看到挺多人出错，正确的填写方式是姓名的拼音大写，姓和名之间留一个空格，比如张三应填写ZHANG SHAN

![](img/01f9deb515895b3af9de3be64c129f3d.png)

填写产品名称，比如我工具站是：nanobanana AI Image Editor

![](img/0a4e0940813f1a86c3c0b2d04f070324.png)

填写 AI 工具站 URL，这里在前置准备工作中有介绍，先准备好网站，申请好域名，比如我这里申请的https://nanobanana.xiaopeng.space/。

![](img/b42603f168e2dc7e2716f402ee2dd78b.png)

这里填写联系邮箱号，用于和 Creem 团队沟通和接收处理客户邮件等，在前置准备章节中有介绍了域名邮箱的申请途径，按申请的域名邮箱填写。

我申请的域名邮箱为 nanobanana@xiaopeng.space，还不是很规范。这里尽量使用和产品名称相关的域名邮箱，最好是 supports@nanobanana.com 之类的，更加专业一些，且一眼看出是售后支持的联系方式。

![](img/66758189748388f40864462ffcc33fe2.png)

填写你的业务，可以让AI帮你生成你的业务介绍英文版，或者用中文描述下让AI帮你翻译。我的 nanobanana 网站参考描述：

```
AI tools website founder specializing in no-code solutions for content creation and productivity. Operate as a solo developer, focusing on building intuitive and accessible web applications. 
```

![](img/4b1ab666100832c1ee0d9c4627652f95.png)

产品平台细节也是在AI协助下帮忙写的，可以把页面截图给 AI，让 AI 知道这个页面的错误示范和正确示范，写出符合要求的细节介绍，提高审核通过率。

```
AI-powered image editing with natural language prompts.
Features: Gemini 2.5 Flash integration, reference image upload,instant generation with download options. Pay-per-use model:1 free trial, then credit-based packages (100/200/500 generations).OAuth authentication via GitHub/Google. Target: content creators,designers, marketers, and casual users.
```

![](img/7cb53cd07345093395c33b9c280a572e.png)

产品合规性和透明度自查，全部勾选上。可以截图留个档，在做产品合规性自查的时候留意下这几点是否符合要求。

![](img/2a07bdc6aae81d904361ca4d9b957837.png)

是否有现有客户如实勾选，我这里还没有正式交付网站功能，还没有客户注册，就选 no。

![](img/0843f26cf7c9c79e844fcfc67a6a82dc.png)

网站不包含虚假信息声明，这个先勾选上，后边做合规性自查的时候也要保证网站上的内容符合这些要求。

![](img/944b77caffc8e9e964504cf3a0c1eb83.png)

产品是否为 AI wrapper 如实勾选，像我这里的 nanobanana 网站就是套用了 google/gemini-2.5-flash-image 第三方 AI 模型，如实勾选 yes。

![](img/16314f93954c83668ad7acbc7df81853.png)

勾选确认品牌透明度，就可以提交了。

![](img/05b72838e18e4fcca2c53ea3e7f45cf1.png)

## 3.4 实名认证

### 3.4.1 个人详细信息认证

第一项为邮箱认证，点击去认证直到显示状态为 Complete。

![](img/cf9e29a5e48d4b0d387737c841ab391f.png)

按实际情况填写

![](img/2793f95c7a908d7a37a02d65fb5988d2.png)

这里会出来一个 PEP（政治公众人物）声明，如实填写，作为普通老百姓我两个选 no。

![](img/3c65adcedc8d41056186384a433a4f22.png)

![](img/2da91cc03e8b4b4d413a03cadc12cdf1.png)

填写相应的信息后会有一些邮件认证，注意查收。

![](img/a2977349f6e5396219e7f26210c370dc.png)

![](img/5863b355699b8104d43aa7b35673dfec.png)

看到资料已验证就是认证通过啦。

![](img/24b9a6a2f21f4bbc103b2ed0698fdebe.png)

这些认证可能有一定的审核时间，请耐心等待。前面的信息请务必认真如实填写，减少审核时间。我到这里信息填写没什么问题，审核通过很快。

![](img/9477ae4669fcac0ece970387e6bfa986.png)

### 3.4.2 收款账户认证

第二项为收付款账户认证，点 Manage Payout Account 进去添加账户

![](img/5a480a4e91906f276d683f4c9bfd34ad.png)

点 Add payout account

![](img/cd8feba2d5a51d76c2ee9e92ab745dd3.png)

国家选 China，货币选 CNY 人民币，交易方式就会自动选上支付宝。

![](img/8ef3787033249902c23d8ab9a67ca8fe.png)

随后添加支付宝账号，我支付宝用 QQ 邮箱注册的，就填 xxxx@qq.com，用手机号注册的支付宝就填手机号。

全名和上面创建收款账户时的要求一样，按照护照/港澳通行证上的写法来写，这里看到挺多人出错，正确的填写方式是姓名的拼音大写，姓和名之间留一个空格，比如张三应填写ZHANG SHAN

![](img/3a53e5614b09027f8c5d61bcd751f253.png)

如实填写账单地址，用英文，不清楚的让AI帮忙把中文地址翻译一下。

![](img/1fc21a6f52a84ff0e39d4327537e3cc6.png)

填写完成后再核实下信息，没问题就点 Add payout account

![](img/5747c4f3d7823a7675c6ed553df50d35.png)

随后就可以看到刚添加的支付宝账号了

![](img/7d8cf0f64ecd645e0d79e11d643bf5c2.png)

到此完成全部实名认证

![](img/8890cc72b6d3d9a058a5e90f99b1e933.png)

# **4 跑通 Creem 测试模式**

Creem 提供完整的测试模式，只需要把右上角的 Test mode 打开，即可在不花钱的情况下测试整个支付流程。

![](img/a5cfff0c49b4d0c1466da61869ae2fc3.png)

## **4.1 创建产品与价格**

### 4.1.1 创建第一个产品

点击 Products -> Create Product，进入产品细节设置界面

![](img/a52b33cec97f77fc317afed8c81b2c04.png)

产品细节设置界面的参数挺多，主要需要设置 Name、Descripthion、Payment Details、Currency、Pricing、Tax 等必要信息，其他的可选。各个设置项的含义和设置建议见下方表格。

![](img/43daa621b75c80c0441b79c6e37ca374.png)

| 项目 | 含义 | 建议设置 | 备注（为什么这样建议） |
| --- | --- | --- | --- |
| **Name（产品名）** | 用户在结账页看到的产品名称 | 使用清晰套餐名，如 nanobanana-yearly-max | 名称清晰能减少疑问、提高转化； |
| Return URL（回跳 URL） | 支付成功后跳转页面 | 填你的 SaaS 登录页或用户中心 | 支付成功后让用户立即开始使用，提高体验并减少流失； |
| Description（产品描述） | 购买说明 | 写清楚积分数量、计费周期、功能权限 | 结账页是用户最后判断的一步，描述越清晰越能减少误解与退款，提高信任感。 |
| Image Preview（产品图片） | 产品图标 | 建议上传品牌 Logo | 视觉信息能显著提升用户信任与专业感，减少支付犹豫。 |
| Single payment / Subscription | 一次性购买或订阅 | SaaS 建议使用 Subscription | 订阅是 SaaS 的核心商业模式，提高 LTV； |
| **Currency（货币）** | 价格货币单位 | 选择 USD（或你的用户主流币种） | USD 是国际 SaaS 主流货币，减少多币种导致的支付失败与复杂性。 |
| **Pricing（价格）** | 每周期收费金额 | 根据套餐定价输入 | 定价清晰是提升转化的关键，不需要额外解释。 |
| Subscription Interval（订阅周期） | 自动扣费周期 | 年付套餐用 Yearly； | 匹配你的套餐设计，不要选错，否则用户购买后无法对应你的权限发放。 |
| Tax Category（税务类别） | 税收归类 | Digital goods or services | SaaS 属于数字商品，选错类别会导致异常收费影响用户体验。 |
| Price includes tax（含税价） | 是否含税 | 建议关闭 | 含税价会让你在某些地区亏损，难以计算利润； |
| Abandoned Cart Recovery（购物车挽回） | 自动邮件提醒未支付用户 | 建议开启 | 可自动挽回 5%–20% 的购买流失，无需额外成本，是高效的提升转化功能之一。 |
| Product Image（产品图片） | 结账页展示的主图 | 建议上传 Logo 或产品图 | 品牌图能增强信任感，减少支付犹豫，使页面更专业。 |
| Product Features（数字资源） | 文件下载 / License Key 发放 | SaaS 通常不使用 | 你的权限是通过 Webhook + 数据库发放，不依赖 Creem 的文件系统，否则逻辑会混乱。 |
| Enable Trial Period（试用期） | 免费试用天数 | 看需求决定是否开启 | 提高转化，但可能增加“试用即走”用户；如开启建议用低积分以控制成本。 |
| Add Custom Fields（自定义字段） | 让用户填写额外信息 | SaaS 通常不使用 | 降低结账阻力，减少额外步骤，否则可能降低支付转化率。 |
| Archive Product（归档产品） | 禁用该产品 | 只有套餐下架时使用 | 避免旧套餐继续被购买； |

### 4.1.2 创建套餐对应的一系列产品

以上只创建了一个产品一个价格，对于提供多种套餐选择的网站，每个套餐需要创建一个产品，以我的 nanobanana 网站为例，其中包含 Basic / Pro / Max 套餐，每个套餐又包含月付/年付方案，所以总共得创建6个产品，6个产品参考如下。

![](img/34d24ce94d257b60768705bd16c815bd.png)

其中月付/年付产品需要在 **S**ingle payment / Subscription、Subscription Interval（订阅周期）设置项中区分好，年付产品可以设置按月扣费。

### 4.1.3 产品不通用说明

这里有个点需要注意：测试模式与正式模式不是同一套产品。正式模式下要重新建全套产品。测试的时候不一定要一次性把全部套餐都设置一遍，视情况少设置一些套餐节省时间。

## 4.2 虚拟支付测试

### 4.2.1 虚拟信用卡号支付

在 Products 界面选任意产品，点Share会自动复制产品链接，或者点···下拉菜单里的 Copy Payment Link。

![](img/459743bbbffc124c76a0c5f018f137b1.png)

将获取到的 Payment Link 放到浏览器中打开，即可看到测试模式下的 Creem 收款界面。

![](img/a25f8b5e79a658e18b659e7afa4e5cda.png)

输入测试卡号4242 4242 4242 4242，有效期在当前月份及之后，其他的可以任意填，填写完后点支付即可完成一次虚拟的付款。

### 4.2.2 收支看板

虚拟支付完成后刷新页面，可在 Payment 页面看到收支情况。

![](img/96e7e37d6386eab9445195f56cd28673.png)

在 Payment 界面每笔收款后边，可以点···展开下来菜单，点 Refund Payment 执行退款设置。

![](img/38335111c101ee0e35c01367ff48d551.png)

可以设置退款金额及退款理由。

![](img/f4920afac6a2a94971e4ef43c88663a9.png)

退款后刷新界面会更新状态，部分退款的显示 partial refund，退全款的显示 refunded

![](img/6da19e491bda463ab93f083edbcf71f9.png)

在 Analytics 这个界面可以看到总的收支统计看板。

![](img/32ae517a2d284ed1ca189b610d068904.png)

Home 页面也可以看到数据看板。

![](img/3a83e014714be8c8af10b5912e96440c.png)

### 4.2.3 提现页面（重点：有手续费！）

在 Balances 的 Overview 页面可以看到可提现的余额，需要余额超过 $50 才能点 Withdraw 提现

![](img/4ae43392902c14681bd3e9337eee70d0.png)

在** Balances 的 Act**ivity 页面可以看到收支详情，我希望你早点看到这个界面，这里划重点：有手续费！有手续费！有手续费！重要的事情强调三遍！我是到了正式支付环节用信用卡真金白银交易后才发现每笔交易都有手续费的，被扣了一大波手续费才后知后觉交了学费。

![](img/ed7c3d978ef8f1feaf3d49fed990182d.png)

## 4.3 开发支付功能

以上是基于 Creem 的链接和操作页面对支付测试模式进行测试验证，接下来在 Claude Code 的辅助下将测试链接集成到网站中的订阅界面，目标是让用户点击购买套餐时可以跳转到相应的套餐的 Creem 付款页面。

开发的原则是先让页面“能跳转”，能从套餐订阅页面跳转到 Creem 支付页面；再做到“能回调”，回调 Creem 的支付成功记录然后在页面汇总更新支付状态，再更新用户积分。

### 4.3.1 页面跳转功能开发

Creem 的介绍文档和API接口说明文档：​

https://docs.creem.io/introduction

https://docs.creem.io/api-reference/introduction

让 Claude Code 参照已有的网站支付界面的设计，结合 Creem 的说明文档进行支付页面跳转功能的开发。

```
1. 请帮我实现Pricing页面，参考https://nanobanana.ai/pricing，帮我设置 Basic / Pro / Max 三档套餐，每个套餐支持月付/年付，月付价格分别是：$12.0 / $19.5 / $80.0，年付套餐按月支付的价格笔月付节省20%；
2. 接入Creem支付，在用户点击订阅套餐时跳转到Creem支付页面，这是两个creem文档：
https://docs.creem.io/introduction
https://docs.creem.io/api-reference/introduction
```

Claude Code 按照需求开发后返回的总结：

![](img/a8b0129e13eeb38616717ef6e8a40d42.png)

从总结的内容来看，需要提供以下几个相关的密钥：

1.  CREEM_API_KEY

点 Creem 右上角的 Developers，进入开发者页面，获取 Your API Key

![](img/9e43a41a86cf6bcadf7881e4ad435c01.png)

1.  SUPABASE_SERVICE_ROLE_KEY

我用到了Supabase的数据库来记录用户的登录数据和支付、积分消耗数据，需要提供 Supabase 的 service_role API Key 授权让网站对 Supabase 中的数据做增删改查。

![](img/b10b7573ff7fb9b839ed4e38bf014d6f.png)

1.  CREEM_PRODUCT_ID

这个是我们在 Creem 中创建的产品 ID，通过 Products -> Copy Product ID 获取，有多少套餐就提供多少 Product ID。

![](img/5c4dd866a83fcc0b84fe07652312630b.png)

开发完页面跳转功能后实测报错：Invalid price configuration. Please ensure price IDs are properly configured in the pricing page.

![](img/c413656573c9460f41af05b8542809f0.png)

让 Claude Code 再结合 Creem 文档分析修复。

```
请再结合两个creem文档：https://docs.creem.io/introduction，https://docs.creem.io/api-reference/introduction，帮我分析点击Get Started按钮没跳转到支付界面，报以下错误的原因：Invalid price configuration. Please ensure price IDs are properly configured in the pricing page. 
```

经分析为 Claude Code 把 product_id 和 price_id 混用了，经查证，Creem 里是没有 price_id 的。

![](img/5ca13c52cfcb47124552bf6ba976badc.png)

问题修复后，点击套餐订阅界面上的 Get Started 按钮，能够正常跳转到 Creem 支付界面，这一步就完成了。

![](img/aa3874011be7c637885b099e1d5a5d9f.png)

接着可以输入测试卡号4242 4242 4242 4242测试付款功能是否正常，正常情况下会出现如下界面。

![](img/9ee0f251a01287d0cf4eb735a614a28e.png)

到这里已经往网页上集成了 Creem 支付的链接了，但是还有个问题是 Creem 支付完成之后，当前页面是无法感知到 Creem 是否支付成功了的，因此需要再增加支付后回调功能。

### 4.3.2 支付后回调功能

#### 4.3.2.1 ngrok 简介

在集成 Creem 时，Webhook 是关键的部分。Creem 会在支付成功、订阅更新等事件发生后主动回调你的服务器，但本地的 localhost 外网无法访问，Creem 无法将通知送达。所以在本地测试支付时，需要暴露本地的 Webhook 地址，让 Creem 能够正确通知到你，这里使用 ngrok 工具来接收 Creem 的通知。

ngrok 是一个把本地项目（例如 localhost:3000）临时暴露到公网的工具。它会为本地服务器生成一个真实可访问的 HTTPS 地址，例如：https://xxxx.ngrok-free.app。

没有使用 ngrok 前，在本地测试时只能测试跳转到支付页，使用 ngrok 后，完整的支付闭环为：

> **测**试支付 → Creem 推送事件 → ngrok 转发给本地 Webhook → 更新积分/订单状态。

#### 4.3.2.2 ngrok 注册验证

ngrok文档：https://ngrok.com/docs/getting-started/

点击链接进入 ngrok 页面，注册登录 ngrok 账号

![](img/45698f1315fa5efe77918d00c7984a21.png)

可以使用 Google 或 GitHub 账号注册登录，下边以 Google 登录为例。

![](img/e3672e7891182d22dd6713078eda2edd.png)

出现这个验证界面，需要再手机上下载一个叫 Google Authenticator 的 APP

![](img/0ba81096e4bf152fe62e7a76bca7778e.png)

将 Google Authenticator APP 动态更新的6位验证码输入，提交

![](img/1e3be3f5c526e7540d47f21bf0b0c66b.png)

验证成功后的界面：

![](img/387c64c440a03aeda573417198d810ff.png)

首次认证成功后会有一些 Recovery codes，用于后续登录不上时恢复账号，记得保存。

![](img/a5d9dd145d6bd3dc689b22f20771e27d.png)

按实际情况填写个人岗位角色和 ngrok 用途。

![](img/83205982a99c72a710c10a156cc6cef2.png)

#### 4.3.2.3 ngrok 下载运行

注册验证完成后，进入到 Setup & Installation 页面，下载和自己电脑系统匹配的版本。

![](img/c2c300837d4792c2cdc7fd55b957dcbd.png)

下载后解压，双击打开 ngrok.exe

![](img/30d2b8885ad5f8a9bc5af36f3ad787e2.png)

在 Setup & Installation 页面有相关指令和域名，如下图：

![](img/03f1194b9db0c04504b4918a6ff6992f.png)

复制ngrok config add-authtoken xxxxxxx指令然后在控制台中运行

![](img/ba76120df75859491538fec6143a83e2.png)

然后执行以下指令在指定的端口运行 ngrok，这里的端口号取决于你的本地服务运行在哪个端口，比如运行在http://localhost:3000就从3000端口启动。

```
ngrok http 3000
```

启动运行正常时打印类似如下信息。

![](img/1ef90dfaafe8caa6db41bc413765b501.png)

Forwarding 这一行后边的网址https://xxxxxxxxxxxxxxxxxxxxxxx.ngrok-free.dev，就是 ngrok 为本地服务器生成一个真实可访问的 HTTPS 地址。

#### 4.3.2.4  Creem Webhooks 配置

Developers 页面中，点 Webhooks -> Add Webhook 新建 Webhook

![](img/5ff799171f6c24f9e75f7c4cdbe29bd0.png)

Webhook Name 任填，Webhook URL 填写刚 ngrok 启动后为本地服务器生成的 HTTPS 地址，填写完成后点 Save Webhook 完成创建。

![](img/52b40e1bccf2380ba09d08441cb71cc9.png)

正常创建完成后显示 Webhook Status 为 Enabled

![](img/97fed7427a3d835ba1c8c912e0baddfa.png)

创建完成后，再次测试支付，观察 Creem 返回的状态，在支付成功后会有 checkout.completed 等完成支付的通知，Webhook 搭建正常的情况下，ngrok 可以监测到 Creem 支付完成的状态，打印200 OK。

![](img/7f4e7cb1d88326068f64567f9bc638b8.png)

#### 4.3.2.5 开发支付后的反馈页面

在 Creem 的 Developers 页面复制 Webhooks API key

![](img/394ccacba4ae32de82cacc0cb5598243.png)

让 Claude Code 再次结合 Creem 手册，实现支付状态接收和支付完成后的状态显示界面

![](img/e436533b7000cbb57bad13caee81edc9.png)

正常情况下，网站已经具备了接收 Creem 支付成功的通知的功能，在接收到支付成功的通知后触发显示支付成功页面，并告知用户可以开始使用付费功能了。

![](img/447bf1b3a2aba3b5ce354ecbab28e1d0.png)

期间如果碰到了返回404报错的问题，需检查 ngrok 和 Creem Webhook的配置，提供必要的日志让 Claude Code 协助修复。

![](img/d8dcb3abccd15efbb660466a405abcac.png)

### 4.3.3 支付后积分同步和持久化

经过以上两个环节，网页已经具备在用户订阅套餐时跳转到支付界面，在支付成功后弹出支付成功提示的功能，但用户订阅套餐后的套餐用量记录还没有实现。

这里通过 Claude Code 开发套餐订阅后的积分记录功能，参考提示词：

```
很好，现在各个套餐的支付功能正常了，请帮我开发用户按套餐付费之后的可用次数记录和每次使用生图功能后的次数扣除功能。对于当前creem为测试模式的情况，用户通过付费测试链接付费后，点击生图时不要调用实际的生图请求，只在图像生成界面显示生图成功，生图次数减1的文字提示即可；对于后续creem转正式模式后，按正常的生图功能处理并减少相应的生图次数。以上的付费信息和使用次数请务必持久化保存。
```

![](img/ed6253085dc4751c971572207a4f1398.png)

我这里示例项目的积分是记录到Supabase的数据库中的，在 Claude Code 开发完积分记录功能之后，需要到 Supabase 中手动执行一些 SQL 语句，不清楚怎么操作的可以让 Claude Code 生成指导手册教你一步步操作。

正产情况下 Supabase 数据表中能够记录用户的 ID、是否付费、总积分、剩余积分、使用次数等信息。

![](img/1a7d28dd1f49eeb5db507bb594578aab.png)

用户界面上的积分余额和数据库中的积分同步更新，持久化保存。

![](img/45f498b278f19f987ddadecd85a5b520.png)

到这里测试模式下的全部功能开发完成了，在本地测试功能都正常后可以部署网站了。

## 4.4 网站部署

示例的网站通过Vercel部署，Cloudflare 提供域名服务，部署后的域名为https://nanobanana.xiaopeng.space/。

原先是在本地测试的，Creem 的 Webhooks 里填写的是 ngrok 为本地服务器生成的 HTTPS 地址，正式部署后，Webhook 需要和正式的域名关联起来，比如我这个示例网站，Claude Code 提示我加入https://nanobananana.xiaopeng.space/api/webhooks

![](img/2c7ac46923ad7710016ee72c97dcc765.png)

网站部署完成后，再测试一遍测试模式下的支付、跳转、生图、积分扣除功能等，确保功能正常。建议把测试模式下的全部功能都跑通了，能发现的 Bugs 都修复了，再切换到正式支付功能，防止在正式支付功能中修复问题，用真金白银去测试产生过多手续费。

# 5 Creem 合规自查，邮件申请

## 5.1 正式模式账户审查要求

从测试模式切换到正式模式，在没有向 Creem 团队发出邮件申请之前，会显示如下界面

![](img/c14eff06eda5a1e631d850a9b573c545.png)

![](img/22596af1e34cfc2d17b469fe062f2a4a.png)

Creem 关于 AI Wrapper 的合规要求在以下文档中强调：

https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance

AI Wrapper 的合规要求翻译为中文如下：

![](img/d2a2092a3c354a0fb33bac309a21e917.png)

还有另一份账户审查要求，针对非 AI Wrapper 的产品，条款更多一些。

https://docs.creem.io/faq/account-reviews/account-reviews

账户审查要求翻译为中文如下：

![](img/76e8b6471f47d5efddf9528dfd20746c.png)

## 5.2 不合规项检查

这里让 Claude Code 阅读 Creem 的合规政策文档，检查不合规项，保存清单到指定目录下。

```
现在收到creem的提示：Account Changes Requested
Please check our compliance checklist and email support@creem.io with evidence after modifications: https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance
请帮我结合https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance文档中的要求，帮我检查下项目中各项功能是否符合文档中的要求，如果有不符合的地方，请列一份清单存放到docs文件夹下，让我知道有哪些不符合的地方需要修改，先不要执行修改，等我确认修改内容后再执行修改。
```

第一遍可能会有一些遗漏，补充一些信息让 Claude Code 进一步检查。

```
nanobanana网站的生图功能调用的是Google: Gemini 2.5 Flash Image (Nano Banana)​模型，请结合此信息，根据https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance文档中的要求帮我重审一下是否合规，如有不合规的地方请帮我更新e:\ProjectDocuments\AICoding\ClaudeCode\Test\CloneNanobanana\nanobanana-clone\docs\creem-compliance\CREEM_COMPLIANCE_CHECKLIST.md文档 
```

如果遇到 Claude Code 返回无法浏览网页的情况，可以安装 Playwright MCP，让 Claude Code 调用 Playwright 自动浏览网页，把关键的合规信息解读出来。Playwright MCP参考安装方法：

```
# mac
claude mcp add playwright -s user -- npx @playwright/mcp@latest
# Windows
claude mcp add playwright -s user -- cmd /c npx @playwright/mcp@latest
```

经过两轮合规检查，筛选出来的已合规项和中高风险的不合规项。

![](img/49e255d2a23fdc91ba8b11d3178ea752.png)

## 5.3 按合规要求修复

让 Claude Code 结合上一环节分析出来的不合规项记录文档，执行不合规项修复，修复结果总结参考：

![](img/56e3906574676587e8bf9e45fb9280c1.png)

各项体现合规的地方需要截图分类保存，在下一环节需要作为依据发送给 Creem 团队审核，参考的修复结果截图如下：

+   删除违规模型名称

![](img/73f92e56f565b442648776363badebb1.png)

+   显示支持邮箱

+   创建支持页面

![](img/68cfea52b7055b2f6cde5998e3002869.png)

+   实现订阅管理

![](img/1e7caa26e145beb3d39296fe8097e439.png)

+   创建退款政策

![](img/11f5eb8a6d79d4fb87f7af3c0c4c5bce.png)

+   补充隐私策略

![](img/c4303bf2180c3e5646fb8a4da2af81cf.png)

+   删除虚假评论，改为显示当前网站的亮点

![](img/958258245c1d64103ec5af0b27d49de6.png)

![](img/be3b7be8de06acfa9ac0f975ca5d50e2.png)

## 5.4 合规说明邮件编写

网站上的合规项修复完成后，可以让 Claude Code 调用 Playwright MCP 浏览自己做的网页，从网页上获取和 Creem 合规要求相关的各项依据，截图保存，顺便结合合规依据截图把英文申请邮件也写了。参考提示词如下：

```
请结合e:\ProjectDocuments\AICoding\ClaudeCode\Test\CloneNanobanana\nanobanana-clone\docs\creem-compliance中的分析和处理记录，以及creem官网的要求Account Changes Requested
Please check our compliance checklist and email support@creem.io with evidence after modifications: 
https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance，帮我整理发给creem的邮件。如果邮件中需要相应的网页截图，请通过访问http://localhost:3000/帮我截取并创建一个图片保存的文件夹帮我保存相关截图
```

在**这里我让 Claude Co**de 帮我把邮件上的文字说明和合规依据截图关联起来，尽可能的让审阅者能够一目了然，准备越充分，越容易一次通过。

![](img/68b13de01602dbd69e8c9e4f2b626569.png)

为审阅者提供方便也是为自己争取通过审核的几率，调整完后 Claude Code 评估申请邮件已达到专业标准，自己再人工审核一下，确认没问题就可以发给 Creem 团队了。

![](img/17be5fdfd330f76513594ccddf6a6aba.png)

以下是我最终发送给 Creem 团队的邮件，贴出来供参考：

![](img/8fd2dd519222b3f7e171d53b1d24e981.png)

邮件申请一般3-5个工作日答复，需耐心等待。

## 5.5 审核通过

我这里比较幸运，发送完邮件第二天晚上就收到了 Creem 团队的答复，一次性通过邮件审核。答复的邮件内容如下：

![](img/1a3fd99cf24f077e31cd692d4371264c.png)

Creem 审核完成后，在 Creem 的消息通知里会同步收到 Store Approved 的通知。

![](img/4172b797392976eec22bdacb1696ea1e.png)

在 Balances 页面，可以看到账号的状态是绿色的 Active 的状态了。Update Account 那里可以在有需要更新收款方式的时候点进去更新一下，我前面绑定了支付宝就不用处理了。

![](img/98bf1205fc12e1e1db2bd9deade1cd46.png)

到这里就意味着你的产品已经具备正式收款的资格了，剩下的只需要把正式的产品集成到网站上，替换掉原来的测试产品。

# **6 正式支付集成**

前面的测试模式跑通后，合规申请通过后，切换到正式模式就比较简单了，只需要把测试模式下的一些配置替换成正式产品的配置。

## 6.1 正式产品配置

### 6.1.1 创建正式产品

测试模式创建的产品在正式模式下都不可见，需要取消右上角的测试模式重新创建产品。

创建正式产品的步骤和测试产品一样，唯一不同的地方是正式产品定价不能低于$4.49。

![](img/975db8aa10ad473aae0ad6155e84d114.png)

> 2026.01.14更新：当前最低定价可设置为$1.00

创建完和套餐一一对应的产品和定价后，点击各个产品复制 Product ID 备用。

![](img/804d75b3b1e754c5bc8f19ead50df677.png)

### 6.1.2 获取正式 API Key

在 Developers 页面获取正式的 API Key，正式的 API Key 是 creem_xxxx 开头的，区别于 creem_test_xxxx 开头的测试 API Key。

![](img/d07e9561d58b9f4c957a18b11941afae.png)

### 6.1.3 更新 Webhook

在 Developers 页面把 Webhook 和部署的网站关联起来

![](img/948a55e49e05d00b5a2da65a5c737873.png)

点击新的 Webhook，点击 Reveal Secret 获取正式的 CREEM_WEBHOOK_SECRET

![](img/45e6d444aa986e2c0f16887088f7b3c1.png)

## 6.2 开发正式支付功能

在 .env.local 文件中更新 CREEM_API_KEY、CREEM_WEBHOOK_SECRET

![](img/4b20597eaf4dbf39f319b234b79c1eb5.png)

把正式的 Product ID 复制给 Claude Code，让 Claude Code 开发替换到正式的产品和支付链接。

如果网站中有一些功能是测试演示用的，也记得让Claude Code替换成正式的付费功能。

## 6.3 使用信用卡支付

成功切换到正式支付后，点击订阅界面上的套餐，会跳转到 Creem 的正式支付界面，这个时候不能使用测试卡号了，输入测试卡号提示被拒绝。

![](img/d746ea5acc3b25f437014ad07dee8cff.png)

输入真实的信用卡号信息，点击支付，支付完成后跳转到支付成功界面，就可以正式使用网站的付费功能了。

![](img/e8f20d34ea61a14390e51b5c2aa6a930.png)

## 6.4 恭喜可以正式收美金了

支付完成后在 Creem 刷新页面就可以看到真实的收入了。

![](img/80a25d6a701595d325496639d5787c82.png)

到此完成正式支付功能的开发调试，网站已具备出海收美金的能力。看到第一笔信用卡付款到账，作为新手还是蛮有成就感的。

# **7 完整支付链路总结**

Next.js + Supabase + Creem 正式支付完整链路

## **7.1 前端支付发起流程**

当用户在定价页点击 “Get Started”：

1.  用 supabase.auth.getUser() 确认用户已登录

1.  根据选择的套餐/周期匹配对应 productId

1.  调用后端 /api/checkout

1.  拿到 Creem 返回的 checkout_url

1.  跳转到 Creem 支付页

## 7.2 后端 /api/checkout

逻辑分几步：

1.  用 Supabase 服务端客户端确认用户

1.  验证 productId、plan、billingType 是否有效

1.  根据 CREEM_API_KEY 自动判断是测试还是正式模式

1.  调用 Creem POST /v1/checkouts

1.  在 metadata 写入：

+   user_id

+   user_email

+   plan_name

+   billing_type

1.  将 Creem 返回的 sessionId & checkoutUrl 发给前端

## 7.3 支付成功 → Webhook → 自动发放积分

最终的发积分逻辑：

1.  Creem 支付成功

1.  推送 webhook 事件到 /api/webhooks

1.  服务器用 CREEM_WEBHOOK_SECRET 验签

1.  解析 metadata 找到用户

1.  根据套餐映射计算积分

1.  调用 Supabase 的 RPC：allocate_credits

1.  写入订阅记录、积分记录

1.  用户刷新页面即可看到积分更新

到此实现支付订阅功能的闭环。

# **8 经验教训总结**

## 8.1 在正式环境反复用信用卡测试产生手续费

在测试模式开发时，有发现了支付后积分没有同步更新的问题，想着快速把功能开发出来，通过 Claude Code 提供 SQL 语句修改 Supabase 中的数据临时让功能看着正常了，后边切换到正式模式后，发现积分更新异常的问题还在，让 Claude Code 修改了5-6轮才搞定，每次都在正式支付模式下使用信用卡支付。

一开始没仔细了解 Creem 的收支看板，反复支付后退款操作了8轮，后边发现最后一次支付了$12，能提现的只有$5.05

![](img/fc5c92e4520ad01924207bfb76029f01.png)

直到看到下边的数据看板中有一项 Fee，然后和 AI 对话确认了下，确实是有手续费的，算了一笔账：(12-5.05)/8=0.86875，和每次扣的手续费都对上了。

![](img/b9130bfafd6d83c2d38dc6f2daa6273e.png)

这**才恍然大悟，我这测试模式下**没有改好的 Bug，在正式支付模式下使用真金白银去修 Bug 调试问题，不知不觉损失了一顿KFC疯狂星期四。。。

所以把这点花钱买的教训放在最前面：能在测试模式下修复的问题就不要等到正式支付模式下处理！正式支付测试时也可以把产品价格调到最低 $4.49，测试没问题后再正式发布，尽量减少手续费

> 2026.01.14更新：当前最低价格可设置为$1.00

> 2026.01.14补充建议：个人支付验证功能的时候尽量不要点退款，因为退款后被扣的手续费是不退的，已经支付过的先攒在账户里，等攒够$50满足最低提款额度要求再提取出来

## 8.2 审核团队会认真试用功能，网站功能需完整，敷衍了事可能封号

在我提交合规审查邮件后，第二天我发现我 Supabase 的注册列表中多了一个已注册账号，且生成了一次图片，

等到我收到 Creem 团队回复的邮件后，我才确认是审核团队注册了账号，并且认真的试用了网站的功能，测试了我提交的 nanobanana 网站的生图功能。

![](img/1638801c0024714854560e2606b28a7d.png)

我为了能够过审把网站的试用功能打磨的比较完善，一次性通过审核。

看到大群上有行动家收到了驳回申请的邮件，提醒大家申请 Creem 支付账户前，一定要保证网站功能是完整的，他们现在检查的很详细，否则很容易被拒，多次被拒封账户。这里借用被驳回时的邮件记录作为提醒。

![](img/c7b68394aef53d3c23c5341ac35e8542.png)

## 8.3 限制未注册、非付费用户的使用，防止付费功能被滥用

以 nanobanana 网站为例，调用 OpenRouter 提供的 API 生图一次消耗 $0.039 左右，不限制使用的话成本很高，除非能找到免费的供应源，或者做公益。

为此我让 Claude Code 评估限制用户注册登录后才能试用功能是否合规，参考提示词如下：

```
现在是没有登录就可以使用下边的Try The AI Editor功能，我希望用户注册登录后才能使用该功能，防止我的API被过度调用，请帮我评估一下这样做是否符合这种付费网站的操作，如果可行的话，请帮我执行调整
```

得到的答复是注册+配额限制是 SaaS 行业的常规做法。

![](img/8ad60f8a3f59781999b90c13e34e10b3.png)

于是让 Claude Code 帮我实施了限制，未登录时尝试生图会提示 Error 需要先注册。

![](img/03a41a3eeee18cf1b66a87b7932926a9.png)

注册登录后就可以正常试用功能了。

![](img/7a31918d7affe2a0f2538edb1e20d91b.png)

由于每生成一张图片消耗 $0.039，这里再增加了非付费用户限制使用付费功能，并开通不限制使用的管理员账号，参考提示词如下：

```
请将Try The AI Editor功能调整为，新注册账户只能使用1次Try The AI Editor功能，在测试完成之后需要付费才能开启后续的使用，并将Try The AI Editor字样调整为正式使用AI Editor的字样。另外xiaopengxxxx@gmail.com这个是我的账户，请将这个账户通过.env.local中的配置，开通特殊权限，让这个账户可以不限次数使用，其他账户需要付费后使用
```

调整后非付费用户在免费试用次数使用完后就提醒要升级到 Pro 会员了。

![](img/1ef26e76e348a60a1757a03b9b69aa11.png)

这部分的做法仅供参考，根据实际成本和获客需求调整策略，在吸引用户注册试用然后付费和防止白嫖之间做权衡。

## 8.4 不要迷信 AI 的答复，有时候 AI 会误导你

我在使用 Claude Code 开发功能时碰到了两次比较大的忽悠。

+   第一次是接入 OpenRouter 的 Gemini 2.5 Flash Image (Nano Banana) 模型时，Claude Code 没有按照 API 调用要求把生成的图片展示在网页上，还忽悠我说该模型不具备返回图片的功能。在 OpenRouter 的聊天页面试用了该大模型确认具备返回图片的功能后，再截图作为证据让 Claude Code 修复网页生图功能，这才承认之前搞错了帮我把功能修复了。

+   第二次是开发测试模式下的支付页面跳转功能时，Claude Code忽悠我要从 Creem 获取 Account ID 和 Price ID，翻来覆去找不到，结合其他多款 AI 工具核实确实不存在，只需要使用 Product ID即可，让 Claude Code 重新解读 Creem 官方文档才更正过来。参考提示词如下：

```
请再结合两个creem文档：https://docs.creem.io/introduction，https://docs.creem.io/api-reference/introduction，帮我分析点击Get Started按钮没跳转到支付界面，报以下错误的原因：Invalid price configuration. Please ensure price IDs are properly configured in the pricing page. 
```

![](img/d11f66dde2a6e3e60cd9c9d78a87bf80.png)

展示以上两个被 Claude Code 忽悠的示例想提醒下，不要迷信 AI 的答复，AI 编程很重要的一点是判断力，判断 AI 答复的是不是真实的，生成的功能是不是你想要的。如果人工判断不了，可尝试结合多款 AI 和其他可靠的消息渠道多方面鉴别真伪，拿出证据让 AI 痛改前非。

## 8.5 开发顺序混乱导致大量返工消耗巨量 Tokens

在网站功能和接入支付功能的开发过程中，对开发的优先级顺序不熟悉，乃至网站最终做成什么样的效果没有概念，处于摸石头过河、想到哪做哪的状态。期间的错误做法包括且不限于以下列举的点：

+   不确定功能需求的情况下开始按照自己的理解摸索试错

+   先复刻前端页面，反复修改前端界面，再补后端 API

+   测试模式下 Webhooks 没配好没确认触发是否正常，就开始开发积分系统，导致付费后积分不变化

+   数据库中手动执行 SQL 语句更新积分，测试积分消耗正常后没跑自动更新积分流程就开始接入正式支付，导致接入正式支付链接后再解 Bugs 损失一大笔手续费

+   看到合规要求后再补上隐私政策、去除虚假评论等，导致前端页面重新调整

相应的代价是整体架构需要多次调整，小 Bug 变大 Bug，大 Bug 变系统性返工，花了大量的时间，Tokens 消耗量巨大，一个简单的网站消耗了 $500+ 的 Tokens，如果不是公益站提供免费使用，这开发成本扛不住。

![](img/e1821826916cbe8f3bdb300914d3f737.png)

在整理本文的过程中，我也逐渐捋清了一些关键的开发顺序，再次开发相似的网站，我会按照以下顺序执行：

1.  写清楚需求文档

1.  先设计产品/定价模型

1.  再设计数据库积分制度

1.  接着规划支付全流程（成功/失败/取消）

1.  提前写隐私政策、Terms

1.  搭建 webhook → Supabase 写库机制

1.  最后再开发和优化前端 UI

1.  测试模式调试功能正常后再转正式模式

一句话总结：不要边写边改，支付类系统必须先设计后开发。

## 8.6 AI 暴露 API Key 到代码中，带来盗用风险

在开发的初期，发现 Claude Code 没有生成一个用来专门存放 API Keys 的文件，通过“API”、“Key”等关键词搜索之后才发现 AI 编程时把关键的 API Key 嵌入到代码里了，像这种需要提交推送到 GitHub 然后再同步到 Vercel 中部署的网站，API Key 会随之泄露，可能不知不觉被其他人滥用消耗了个人的费用。

为此需要提高警惕，当你放了 API Keys 让 AI 编程调用又没有看到它生成一个文件让你填写 API Keys 时，就需要提醒 Claude Code 创建 .env 文件防止暴露，参考提示词如下：

```
出于安全考虑，请帮我把API key存放到.env文件中，不要直接嵌入到代码里，防止推送到 GitHub 之后被滥用 
```

![](img/ffc9ba3bd4d987aff58fafb6002bf038.png)

## 8.7 压缩开发时间的建议

1.  **审核与开发完善同步**

Creem 申请正式支付要求网站功能完善，但是审核者不会真的充值进去确认付费功能是否完整，开发的时候可以先把注册试用的功能开发好，然后提交审核。

审核期可能有3-5个工作日，在审核期间审核者看到可以试用的功能正常即可，那些付费使用的功能可以在审核的同时进行开发，注意在本地测试完成后，再充分考虑时差（比中国慢5-6个小时），找准爱沙尼亚的非工作时间将本地测试正常的功能推送部署，从而压缩开发审核的总体时间。

1.  **使用和项目功能需求相似的模板**

+   v0.app(https://v0.app/)、Same.new(https://same.new/)等网站具备复刻网站，并免费/付费下载复刻网站的源码的功能，可以快速仿造一个网站；

+   Vercel(https://vercel.com/)上也有很多相关的模板可以套用，可以减少搭框架的时间和 Tokens 消耗；

+   如果资金充足，还可以通过ShipAny(https://shipany.ai/zh)的付费模版，通过简单的替换 API Keys 快速上站，其他功能 ShipAny 的模板都帮你做好了，很方便，当然也很贵。

![](img/4544d6a0c082d4c9db16293c030d3a42.png)

## 8.8 养成看榜单挖掘需求的习惯

Toolify.ai(https:**//www.toolif**y.ai/zh/) 是一个 AI 工具导航／目录网站，收录了大量来自全球的 AI 工具和 AI 网站。可以通过日常浏览 Toolify 榜单来了解热门的 AI 工具网站是怎么做的，哪些功能戳中了用户痛点让这个网站火起来了，从中挖掘一些用户需求。这里面每一个网站都可以复刻，可以挑选自己喜欢的类型来复刻。

![](img/4dea8ba33deaa93b1ebb0ee606cbe705.png)

# **结语**

整理完本文，回头看发现：学会 AI 编程做网站是一件事，真正把支付链路跑通是另一种成长，这意味着不仅能做出产品了，还能把产品变成“能赚钱的产品”。

通过本文的介绍，跟着实操一遍从技术层面解决支付功能的接入难度不大，但做出来的产品能不能赚到美金，取决于更为重要的获客变现能力，还需要继续修炼跑通商业闭环的能力。

希望这篇文章能给你一些参考，帮你少踩坑、少交学费。祝你赚美金顺利💰