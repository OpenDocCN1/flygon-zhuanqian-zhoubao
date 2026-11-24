# 个人 AI 工具站如何接入 Creem 美元订阅？0 到 1 全流程复盘

我是笑鹏。在“破局行动家 AI 编程加强营”为期两个月的实战营里，跟随行动手册里的案例，并在 @百里登风 教练的实操示范下，成功打通了 Creem 的正式支付功能，让自己开发的 AI 工具站可以正常接收美元订阅费用。

因为涉及真实资金，每个环节我都十分谨慎，最终一次通过 Creem 邮件审核，同时也踩过了不少坑。本文把从零到一跑通 Creem 正式支付的完整过程梳理一遍，把踩坑经验分享出来，希望能帮你少交学费、少做重复工作、少踩雷。

阅读本文，你将收获：

- 从完全不懂接收支付，到能跑通真实付费系统的开发能力  
- 如何准备产品官网和域名邮箱，让支付平台认可你的项目  
- 如何从零注册 Creem，并跑通测试模式支付  
- 如何在本地和线上完整调试支付链路  
- Creem 正式支付如何申请，以及如何提高审核通过率  
- 真实的踩坑经验分享，助你少走弯路、少返工、少损失  

先整体看一下 AI 工具站接入 Creem 接收信用卡订阅费的大致流程：

用户在 AI 工具站挑选好套餐后，会跳转到 Creem 提供的支付页面。

![](img/e2e501addfa9002dc3136823d8463754.png)

用户在 Creem 提供的安全结账页面里用信用卡完成付款。

![](img/bf26b7995ab98a3b39ec76eb92f3dbdc.png)

支付成功后会弹出成功页面，随后就可以使用购买的套餐了。

![](img/bc3250c7f44bc29dfe915e2c873d1c73.png)

作为开发者，我可以在 Creem 数据看板里看到收入情况，并且处理退款、提现等操作。

![](img/e25376b016037b0d6d357d00ef46a1aa.png)

# 1 为什么要对接 Creem

Creem 是面向 SaaS 和数字产品的金融基础设施平台（Financial OS / 嵌入式金融）服务商。

它把自己定位为 “Merchant of Record”（MoR，即交易的真正承担方），负责交易处理、税务、合规、退款、争议处理等事务，让产品方把这些金融与合规层面的复杂性全部交给 Creem。

平台还在布局更高阶的嵌入式金融功能，比如收入分成、AI 驱动的定价或议价机制、忠诚度与奖励系统等。

对国内开发者来说，Creem 最大的价值是解决“出海收款 + 税务合规”的痛点，支持用个人身份直接注册，并且可以用支付宝接收款项。

如果你想让个人的 AI 出海项目尽快具备“可收费”能力，Creem 是一个比较简单、友好的选择。

# 2 上线前需要准备什么

## 2.1 搭建产品官网

在对接 Creem 之前，我先搭建了一个产品网站，让它具备可展示、可试用、可验证的基本形态。

我的产品网站基本情况如下：

- 用 v0.app 参考 https://nanobanana.ai/ 复刻了一个 nanobanana AI 图片生成站点  
- 基于 Next.js 16 + React 19 构建的 AI 图片编辑 SaaS  
- 整个界面用 Tailwind CSS v4 + shadcn/ui 打造，现代、美观、响应迅速  
- 接入 OpenRouter 提供的 Gemini 2.5 Flash Image 模型，支持智能图片生成  
- 后端认证采用 Supabase SSR，提供 GitHub / Google OAuth 登录  
- 利用数据库函数实现原子化扣费的积分系统（2 积分生成一张图片）  
- 完整跑通 SaaS 常见闭环：免费试用 → 付费订阅 → 积分按量使用  
- 设置三档实际可用的月付 / 年付套餐：  
  - Basic：150 积分  
  - Pro：800 积分  
  - Max：4600 积分  
- 通过 Cloudflare 给网站配置了子域名：https://nanobanana.xiaopeng.space/  

（备注：如果想要正式产品化，建议购买一个和产品名称或特征直接关联的域名，比如 https://nanobanana.com/。我这里因为是练习项目，出于成本考虑才用了子域名）

准备好这个网站对后续申请 Creem 正式支付至关重要，它能让平台看到我们做的是一个真实存在、功能完整、具备付费场景的产品，而不是空白页面或纯粹的实验项目。

![](img/4199894e9769cef96a4e11619bd06db0.png)

## 2.2 注册域名邮箱

为了提升产品网站的可信度，我准备了一个独立的域名邮箱：nanobanana@xiaopeng.space，使用的是 Zoho Mail 免费邮箱方案。

优点如下：

- 支持自定义域名  
- 配置简单  
- 可靠性高  

把域名邮箱用来替代 Gmail/QQ 邮箱，注册 Creem 或对外沟通时会显得更专业，整个项目也会更有“产品感”，更符合支付平台对“真实项目”的基本判断。

Zoho 邮箱注册网址：https://mailadmin.zoho.com/，可以直接用 Google 账号注册。

如果是个人使用，免费版本就足够了；只有涉及组织内部多账号管理时，才考虑开通付费版本。

![](img/d5112fa9d88a15a7d611d6debe5542d5.png)

Zoho 管理员仪表盘：https://mailadmin.zoho.com/cpanel/home.do#dashboard

在这里可以对该域名邮箱及其名下的子账号进行管理。

![](img/b1e0060b1eb8785581b122e6c1091f9a.png)

Zoho 邮件管理：https://mail.zoho.com/

这里可以管理 Zoho 邮箱的邮件收发。

![](img/47dfd1b428451fdae6a2ebd77269b7af.png)

如果是做正式的产品，域名邮箱建议申请为 supports@nanobanana.com 之类的，看邮箱名就知道这是提供专业支持服务的邮箱。

另外，零成本实现域名邮箱可参考心橙老师的方案，使用 Cloudflare + Resend 的免费组合，告别昂贵企业邮箱。

# 3 开通 Creem 账号

## 3.1 注册账号

Creem 官网地址：https://www.creem.io/

支持用 Google 账号注册，也可以用邮箱注册。

![](img/c3e438dbb094fbb69be7394d03f9483e.png)

## 3.2 建立商店

注册登录之后，创建一个商店，商店名随意起，自己能区分即可。Creem 里支持创建多家商店。

![](img/49103869821e81d60776271a8a877239.png)

## 3.3 创建收款账户

进入刚创建的商店，点击 Balance → Payout Account → Create New Account。如果右上角的 Test mode 处于高亮状态，需要先关闭测试模式，才会出现 Create New Account 选项。

![](img/175312caf6d7adaf396418c36d57bfb7.png)

点击 Create New Account 后，会弹出一个窗口要求你完善业务细节。

![](img/0ca4c27cd93db1656421b0d93acdc746.png)

业务类型选择个人。

![](img/8a08ef0e6280fd1e20d839bc64f1bc78.png)

税务居住国选择中国，下方的三个选项全部勾选。

![](img/669256c951423935d36deac25c4d7114.png)

产品准备情况如实填写，如果还在开发测试阶段，就选 no。

![](img/a76abb552e7923063d7ff47e8c249b2a.png)

全名要按照护照或港澳通行证上的拼写来写，这里很多人容易出错。正确的方式是姓名拼音全大写，姓和名之间留一个空格，比如张三应该填写 ZHANG SHAN。

![](img/01f9deb515895b3af9de3be64c129f3d.png)

填写产品名称，比如我的工具站是：nanobanana AI Image Editor。

![](img/0a4e0940813f1a86c3c0b2d04f070324.png)

填写 AI 工具站网址，这一项在前置准备里已经介绍过，先把网站准备好并申请好域名，比如我这里填写的 https://nanobanana.xiaopeng.space/。

![](img/b42603f168e2dc7e2716f402ee2dd78b.png)

填写联系邮箱，用于和 Creem 团队沟通以及接收处理客户邮件。域名邮箱的申请途径在前置准备章节里已经介绍过，直接填写申请好的域名邮箱即可。

我申请的域名邮箱是 nanobanana@xiaopeng.space，还不够规范。这里尽量使用与产品名称相关的域名邮箱，最好是 supports@nanobanana.com 之类的，更专业，一眼就能看出是售后支持的联系方式。

![](img/66758189748388f40864462ffcc33fe2.png)

填写业务介绍，可以让 AI 帮你生成英文版本，也可以用中文描述后让 AI 翻译。我的 nanobanana 网站参考描述如下：

```
AI tools website founder specializing in no-code solutions for content creation and productivity. Operate as a solo developer, focusing on building intuitive and accessible web applications. 
```

![](img/4b1ab666100832c1ee0d9c4627652f95.png)

产品平台细节也是在 AI 协助下编写的，可以把页面截图给 AI，让它了解该页面的错误示范和正确示范，从而写出符合要求的细节介绍，提高审核通过率。

```
AI-powered image editing with natural language prompts.
Features: Gemini 2.5 Flash integration, reference image upload,instant generation with download options. Pay-per-use model:1 free trial, then credit-based packages (100/200/500 generations).OAuth authentication via GitHub/Google. Target: content creators,designers, marketers, and casual users.
```

![](img/7cb53cd07345093395c33b9c280a572e.png)

产品合规性和透明度自查，全部勾选上。可以截图存档，在做产品合规性自查的时候，留意这几点是否符合要求。

![](img/2a07bdc6aae81d904361ca4d9b957837.png)

是否有现有客户如实勾选，我这里还没有正式交付网站功能，也没有客户注册，所以选 no。

![](img/0843f26cf7c9c79e844fcfc67a6a82dc.png)

网站不包含虚假信息声明，先勾选上，后续做合规性自查时也要保证网站上的内容符合这些要求。

![](img/944b77caffc8e9e964504cf3a0c1eb83.png)

产品是否为 AI wrapper 如实勾选，我的 nanobanana 网站就是套用了 google/gemini-2.5-flash-image 这类第三方 AI 模型，所以如实勾选 yes。

![](img/16314f93954c83668ad7acbc7df81853.png)

勾选确认品牌透明度，就可以提交了。

![](img/05b72838e18e4fcca2c53ea3e7f45cf1.png)

## 3.4 实名认证

### 3.4.1 个人详细信息认证

第一项为邮箱认证，点击去认证直到显示状态为 Complete。

![](img/cf9e29a5e48d4b0d387737c841ab391f.png)

按实际情况填写相关信息。

![](img/2793f95c7a908d7a37a02d65fb5988d2.png)

之后会出现 PEP（政治公众人物）声明，如实填写，作为普通老百姓，两个选项都选 no。

![](img/3c65adcedc8d41056186384a433a4f22.png)

![](img/2da91cc03e8b4b4d413a03cadc12cdf1.png)

填写完相关信息后，会收到一些邮件认证，记得注意查收邮件。

![](img/a2977349f6e5396219e7f26210c370dc.png)

![](img/5863b355699b8104d43aa7b35673dfec.png)

看到资料已验证，就说明认证通过了。

![](img/24b9a6a2f21f4bbc103b2ed0698fdebe.png)

这些认证环节可能需要一定的审核时间，请耐心等待。前面填写的信息务必认真如实，这样可以缩短审核时间。我填到这里没有遇到什么问题，审核通过得比较快。

![](img/9477ae4669fcac0ece970387e6bfa986.png)

### 3.4.2 收款账户认证

第二项是收付款账户认证，点击 Manage Payout Account 进入添加账户页面。

![](img/5a480a4e91906f276d683f4c9bfd34ad.png)

点击 Add payout account。

![](img/cd8feba2d5a51d76c2ee9e92ab745dd3.png)

国家选择 China，货币选择 CNY 人民币，交易方式会自动选上支付宝。

![](img/8ef3787033249902c23d8ab9a67ca8fe.png)

随后添加支付宝账号。我的支付宝是用 QQ 邮箱注册的，就填了 xxxx@qq.com；如果是用手机号注册的支付宝，就填手机号。

全名和上面创建收款账户时的要求一样，要按照护照或港澳通行证上的拼写来写，这里很多人容易出错，正确方式是姓名拼音全大写，姓和名之间留一个空格，比如张三应填写 ZHANG SHAN。

![](img/3a53e5614b09027f8c5d61bcd751f253.png)

如实填写账单地址，使用英文，不清楚的话可以让 AI 把中文地址翻译一下。

![](img/1fc21a6f52a84ff0e39d4327537e3cc6.png)

填写完成后再核对一遍信息，确认无误后点击 Add payout account。

![](img/5747c4f3d7823a7675c6ed553df50d35.png)

随后就可以看到刚才添加的支付宝账号了。

![](img/7d8cf0f64ecd645e0d79e11d643bf5c2.png)

到此，全部实名认证就完成了。

![](img/8890cc72b6d3d9a058a5e90f99b1e933.png)

# 4 跑通 Creem 测试模式

Creem 提供完整的测试模式，只需要把右上角的 Test mode 打开，就能在不花钱的情况下测试整个支付流程。

![](img/a5cfff0c49b4d0c1466da61869ae2fc3.png)

## 4.1 创建产品与价格

### 4.1.1 创建第一个产品

点击 Products → Create Product，进入产品细节设置界面。

![](img/a52b33cec97f77fc317afed8c81b2c04.png)

产品细节设置界面的参数很多，主要需要设置 Name、Description、Payment Details、Currency、Pricing、Tax 等必要信息，其他的可以不选。各个设置项的含义和建议设置见下方表格。

![](img/43daa621b75c80c0441b79c6e37ca374.png)

| 设置项 | 含义 | 推荐设置 | 建议理由 |
| --- | --- | --- | --- |
| 套餐名称 | 买家在结账页看到的产品名称 | 使用清晰的套餐名，例如 nanobanana-yearly-max | 名称清晰能减少用户疑问，提高转化率 |
| 回跳地址 | 支付成功后跳转的页面 | 填写 SaaS 登录页或用户个人中心 | 付款完成后用户能立即开始使用，提升体验并降低流失 |
| 产品描述 | 购买前的说明文字 | 写清楚积分数量、计费周期、功能权限 | 结账页是用户最后确认的一步，描述越清晰越能减少误解与退款，增强信任感 |
| 商品图片 | 产品缩略图 | 建议上传品牌 Logo | 视觉信息能显著提升用户信任与专业感，降低支付犹豫 |
| 计费类型 | 一次性购买还是订阅制 | SaaS 建议使用订阅 | 订阅是 SaaS 的核心商业模式，有助于提高 LTV |
| 货币单位 | 价格使用的货币 | 选择美元，或者你的用户主流币种 | 美元是国际 SaaS 的主流货币，能减少多币种导致的支付失败与复杂性 |

想在 Creem 后台把产品配置齐全？下面这些选项直接关系到转化率和账单体验，建议逐项核对：

- **Pricing（定价）**：直接填每个计费周期要收的钱，按套餐价格来就行。价格写清楚，转化率自然上去，没必要多解释。
- **Subscription Interval（订阅周期）**：选自动扣款的周期，年付方案填 Yearly。必须和套餐设计保持一致，选错了用户付款后拿不到对应权限。
- **Tax Category（税务分类）**：选 Digital goods or services。SaaS 属于数字商品，分类选错会导致异常扣费，影响用户体验。
- **Price includes tax（是否含税）**：建议关掉。在某些地区开启含税定价可能导致亏损，利润核算也会变复杂。
- **Abandoned Cart Recovery（购物车挽回）**：建议开启。系统会自动给没付款的用户发提醒邮件，能挽回 5%–20% 的流失订单，零成本提升转化。
- **Product Image（产品图片）**：结账页主图建议上传 Logo 或产品图。有品牌视觉加持，用户更信任，支付犹豫会减少，页面看起来更专业。
- **Product Features（数字资源）**：SaaS 场景一般不用。你的权限是靠 Webhook 配合数据库下发的，不需要 Creem 的文件系统，否则逻辑容易乱套。
- **Enable Trial Period（试用期）**：视需求决定是否开启。虽然能提高转化率，但可能带来“白嫖”用户；如果要开，建议搭配低积分限制来控制成本。
- **Add Custom Fields（自定义字段）**：SaaS 中通常不需要。少让用户填额外信息，结账路径更短，支付转化率才会更高。
- **Archive Product（归档产品）**：用于禁用产品，只在套餐下架时操作。这样可以避免旧方案还被人购买到。

### 4.1.2 创建套餐对应的一系列产品

前面只建立了单个产品和单个价格档位。如果你的网站提供多个套餐，那就要为每个套餐单独创建一个产品。拿我的 nanobanana 网站来说：它有 Basic、Pro、Max 三档套餐，每档又分月付和年付，所以总共需要创建 6 个产品，参数如下。

![](img/34d24ce94d257b60768705bd16c815bd.png)

月付和年付版本要在一次性付款/订阅以及订阅周期这两项里分清楚，年付产品也可以设成按月扣费。

### 4.1.3 产品不通用说明

有个关键点要注意：测试环境和正式环境使用的不是同一组产品。上线到正式模式后，需要在正式环境里重新创建完整的一套产品。测试阶段可以不一次性配齐所有套餐，视情况只设置部分，这样能省时间。

## 4.2 虚拟支付测试

### 4.2.1 虚拟信用卡号支付

进入 Products 页面，随便挑一个产品，点击 Share 就能自动复制产品链接；或者在 ··· 下拉菜单里选 Copy Payment Link。

![](img/459743bbbffc124c76a0c5f018f137b1.png)

把复制好的 Payment Link 在浏览器里打开，就能看到测试模式下的 Creem 收款页面。

![](img/a25f8b5e79a658e18b659e7afa4e5cda.png)

输入测试卡号 4242 4242 4242 4242，有效期选本月或之后，其余信息随便填，填完点支付，就能完成一次模拟付款。

### 4.2.2 收支看板

模拟支付完成后刷新页面，到 Payment 页面就能查看收支明细。

![](img/96e7e37d6386eab9445195f56cd28673.png)

在 Payment 页面的每笔收款旁边，点击 ··· 展开菜单，选择 Refund Payment 来发起退款。

![](img/38335111c101ee0e35c01367ff48d551.png)

你可以设定退款金额和原因。

![](img/f4920afac6a2a94971e4ef43c88663a9.png)

刷新页面后状态会更新：部分退款显示 partial refund，全额退款显示 refunded。

![](img/6da19e491bda463ab93f083edbcf71f9.png)

进入 Analytics 页面，可以看到总的收支统计看板。

![](img/32ae517a2d284ed1ca189b610d068904.png)

Home 页面同样也能看到数据看板。

![](img/3a83e014714be8c8af10b5912e96440c.png)

### 4.2.3 提现页面（重点：有手续费！）

去 Balances 的 Overview 页面，可以查看可提现余额，余额得超过 $50 才能点击 Withdraw 提现。

![](img/4ae43392902c14681bd3e9337eee70d0.png)

进入 Balances 的 Activity 页面，可以查看收支明细。我特别提醒你：有手续费！有手续费！有手续费！重要的事情强调三遍！等到正式支付环节用信用卡进行真金白银交易后，才发现每笔交易都会扣手续费，被扣了一大笔才后知后觉交了学费。

![](img/ed7c3d978ef8f1feaf3d49fed990182d.png)

## 4.3 开发支付功能

前面是通过 Creem 链接和后台页面验证了测试模式，接下来要在 Claude Code 的帮助下，把测试链接集成到网站订阅界面，让用户点击购买套餐时能跳转到对应套餐的 Creem 付款页面。

开发思路是先实现“能跳转”，即从套餐订阅页面跳到 Creem 支付页面；再实现“能回调”，即接收 Creem 的支付成功记录，在页面上更新支付状态，再更新用户积分。

### 4.3.1 页面跳转功能开发

可以参考 Creem 官方介绍文档和 API 接口说明：

https://docs.creem.io/introduction  
https://docs.creem.io/api-reference/introduction

让 Claude Code 按照现有网站支付界面的设计，结合 Creem 文档开发支付页面跳转功能。

```
1. 请帮我实现Pricing页面，参考https://nanobanana.ai/pricing，帮我设置 Basic / Pro / Max 三档套餐，每个套餐支持月付/年付，月付价格分别是：$12.0 / $19.5 / $80.0，年付套餐按月支付的价格笔月付节省20%；
2. 接入Creem支付，在用户点击订阅套餐时跳转到Creem支付页面，这是两个creem文档：
https://docs.creem.io/introduction
https://docs.creem.io/api-reference/introduction
```

Claude Code 按需求完成开发后返回的总结如下：

![](img/a8b0129e13eeb38616717ef6e8a40d42.png)

从总结可以看出，需要配置以下几个密钥：

1. CREEM_API_KEY  
点击 Creem 右上角的 Developers，进入开发者页面，获取 Your API Key。

![](img/9e43a41a86cf6bcadf7881e4ad435c01.png)

1. SUPABASE_SERVICE_ROLE_KEY  
我用 Supabase 数据库记录用户登录信息以及支付、积分消耗数据，需要提供 Supabase 的 service_role API Key，让网站能对 Supabase 数据进行增删改查。

![](img/b10b7573ff7fb9b839ed4e38bf014d6f.png)

1. CREEM_PRODUCT_ID  
这是在 Creem 中创建的产品 ID，通过 Products -> Copy Product ID 获取，有多少套餐就提供多少个 Product ID。

![](img/5c4dd866a83fcc0b84fe07652312630b.png)

页面跳转功能开发完成后实测报错：Invalid price configuration. Please ensure price IDs are properly configured in the pricing page。

![](img/c413656573c9460f41af05b8542809f0.png)

让 Claude Code 再结合 Creem 文档分析并修复。

```
请再结合两个creem文档：https://docs.creem.io/introduction，https://docs.creem.io/api-reference/introduction，帮我分析点击Get Started按钮没跳转到支付界面，报以下错误的原因：Invalid price configuration. Please ensure price IDs are properly configured in the pricing page. 
```

经分析，是将 product_id 与 price_id 混用了，经查证，Creem 里并没有 price_id 这个概念。

![](img/5ca13c52cfcb47124552bf6ba976badc.png)

问题修复后，点击套餐订阅界面上的 Get Started 按钮，能正常跳转到 Creem 支付页面，跳转功能完成。

![](img/aa3874011be7c637885b099e1d5a5d9f.png)

接着可以输入测试卡号 4242 4242 4242 4242 测试付款功能是否正常，正常情况下会出现支付成功界面。

![](img/9ee0f251a01287d0cf4eb735a614a28e.png)

至此，已把 Creem 支付链接集成到网页上，但还有个问题：Creem 支付完成后，当前页面无法感知支付是否成功，因此需要增加支付后回调功能。

### 4.3.2 支付后回调功能

#### 4.3.2.1 ngrok 简介

对接 Creem 时，Webhook 是关键环节。Creem 会在支付成功、订阅变更等事件发生后主动回调你的服务器，但本地的 localhost 对外网不可访问，Creem 无法把消息送达。所以在本地测试支付时，需要把本地 Webhook 地址公开，让 Creem 能够正常通知到你，这里用 ngrok 工具来接收 Creem 的通知。

ngrok 是一种能将本地项目（例如 localhost:3000）临时映射到公网的工具。它会为本地服务器生成一个可访问的 HTTPS 地址，例如：https://xxxx.ngrok-free.app。

不使用 ngrok 之前，本地测试时只能测试跳转到支付页；使用 ngrok 之后，完整的支付闭环为：

> 测试支付 → Creem 推送事件 → ngrok 转发至本地 Webhook → 更新积分/订单状态。

#### 4.3.2.2 ngrok 注册验证

ngrok 文档：https://ngrok.com/docs/getting-started/

点击链接进入 ngrok 页面，注册并登录账号。

![](img/45698f1315fa5efe77918d00c7984a21.png)

可以用 Google 或 GitHub 账号登录，下面以 Google 登录为例。

![](img/e3672e7891182d22dd6713078eda2edd.png)

会出现验证界面，需要在手机上下载一个名为 Google Authenticator 的 APP。

![](img/0ba81096e4bf152fe62e7a76bca7778e.png)

输入 Google Authenticator APP 动态生成的 6 位验证码并提交。

![](img/1e3be3f5c526e7540d47f21bf0b0c66b.png)

验证成功后的界面如下：

![](img/387c64c440a03aeda573417198d810ff.png)

首次认证成功后会生成一些 Recovery codes，用于后续登录不上时恢复账号，请务必保存。

![](img/a5d9dd145d6bd3dc689b22f20771e27d.png)

按实际情况填写个人岗位角色和 ngrok 用途。

![](img/83205982a99c72a710c10a156cc6cef2.png)

#### 4.3.2.3 ngrok 下载运行

注册验证完成后，进入 Setup & Installation 页面，下载与你电脑系统匹配的版本。

![](img/c2c300837d4792c2cdc7fd55b957dcbd.png)

下载后解压，双击打开 ngrok.exe。

![](img/30d2b8885ad5f8a9bc5af36f3ad787e2.png)

在 Setup & Installation 页面有相关指令和域名，如下图所示：

![](img/03f1194b9db0c04504b4918a6ff6992f.png)

复制 ngrok config add-authtoken xxxxxxx 指令并在控制台中运行。

![](img/ba76120df75859491538fec6143a83e2.png)

然后执行以下指令在指定端口运行 ngrok，端口号取决于本地服务运行在哪个端口，例如本地运行在 http://localhost:3000，就从 3000 端口启动。

```
ngrok http 3000
```

启动运行正常时会打印类似如下信息。

![](img/1ef90dfaafe8caa6db41bc413765b501.png)

Forwarding 这一行后面的网址 https://xxxxxxxxxxxxxxxxxxxxxxx.ngrok-free.dev，就是 ngrok 为本地服务器生成的真实可访问 HTTPS 地址。

#### 4.3.2.4 Creem Webhooks 配置

在 Developers 页面中，点击 Webhooks -> Add Webhook 新建 Webhook。

![](img/5ff799171f6c24f9e75f7c4cdbe29bd0.png)

Webhook Name 任意填写，Webhook URL 填写 ngrok 启动后为本地服务器生成的 HTTPS 地址，填写完成后点击 Save Webhook 完成创建。

![](img/52b40e1bccf2380ba09d08441cb71cc9.png)

正常创建完成后，Webhook Status 会显示为 Enabled。

![](img/97fed7427a3d835ba1c8c912e0baddfa.png)

创建完成后，再次测试支付，观察 Creem 返回的状态。支付成功后会有 checkout.completed 等完成支付的通知。Webhook 搭建正常的情况下，ngrok 可以监测到 Creem 支付完成的状态，打印 200 OK。

![](img/7f4e7cb1d88326068f64567f9bc638b8.png)

#### 4.3.2.5 开发支付后的反馈页面

在 Creem 的 Developers 页面复制 Webhooks API key。

![](img/394ccacba4ae32de82cacc0cb5598243.png)

让 Claude Code 再次结合 Creem 手册，实现支付状态接收和支付完成后的状态显示界面。

![](img/e436533b7000cbb57bad13caee81edc9.png)

正常情况下，网站已经具备接收 Creem 支付成功通知的功能。接收到支付成功的通知后，触发显示支付成功页面，并告知用户可以开始使用付费功能了。

![](img/447bf1b3a2aba3b5ce354ecbab28e1d0.png)

期间如果遇到返回 404 报错的问题，需检查 ngrok 和 Creem Webhook 的配置，并提供必要的日志让 Claude Code 协助修复。

![](img/d8dcb3abccd15efbb660466a405abcac.png)

#### 4.3.3 支付后积分同步与持久化

经过前两个环节，网页已经具备在用户订阅套餐时跳转到支付界面，在支付成功后弹出支付成功提示的功能，但用户订阅套餐后的套餐用量记录尚未实现。

这里通过 Claude Code 开发套餐订阅后的积分记录功能，参考提示词如下：

```
很好，现在各个套餐的支付功能正常了，请帮我开发用户按套餐付费之后的可用次数记录和每次使用生图功能后的次数扣除功能。对于当前creem为测试模式的情况，用户通过付费测试链接付费后，点击生图时不要调用实际的生图请求，只在图像生成界面显示生图成功，生图次数减1的文字提示即可；对于后续creem转正式模式后，按正常的生图功能处理并减少相应的生图次数。以上的付费信息和使用次数请务必持久化保存。
```

![](img/ed6253085dc4751c971572207a4f1398.png)

我这里示例项目的积分是记录到 Supabase 数据库中的，在 Claude Code 开发完积分记录功能之后，需要到 Supabase 中手动执行一些 SQL 语句。不清楚怎么操作的，可以让 Claude Code 生成指导手册，教你一步步操作。

正常情况下，Supabase 数据表中能够记录用户的 ID、是否付费、总积分、剩余积分、使用次数等信息。

![](img/1a7d28dd1f49eeb5db507bb594578aab.png)

用户界面上的积分余额和数据库中的积分同步更新，实现持久化保存。

![](img/45f498b278f19f987ddadecd85a5b520.png)

到这里，测试模式下的全部功能开发完成。在本地测试功能都正常后，即可部署网站。

## 4.4 网站部署

# Next.js 站点接入 Creem 正式收款，全流程避坑指南

示例站点已部署到 Vercel，域名由 Cloudflare 托管，上线后的访问地址是 https://nanobanana.xiaopeng.space/。

开发阶段是在本地跑的，Creem Webhook 指向的是 ngrok 生成的临时 HTTPS 地址。等正式发布之后，Webhook 必须绑定到正式域名，以本站为例，Claude Code 建议填入 https://nanobananana.xiaopeng.space/api/webhooks

![](img/2c7ac46923ad7710016ee72c97dcc765.png)

部署完毕后，先别急着上线收款，应该在测试模式下把支付、页面跳转、AI 生图、积分扣减等全部过一遍，确保没有问题。把测试环境里能发现的 Bug 全部修好，再切换到正式支付，避免用真实资金去调试，产生不必要的手续费支出。

# 5 Creem 合规自查，邮件申请

## 5.1 切换正式模式前的账户审查

要把 Creem 从测试模式切到正式模式，必须先给 Creem 团队发邮件申请，否则后台会显示下面这个提示界面：

![](img/c14eff06eda5a1e631d850a9b573c545.png)

![](img/22596af1e34cfc2d17b469fe062f2a4a.png)

针对 AI 套壳类产品（AI Wrapper），Creem 在官方文档里有专门的合规说明：

https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance

下面是这份 AI Wrapper 合规要求的中文版：

![](img/d2a2092a3c354a0fb33bac309a21e917.png)

如果你的产品不属于 AI Wrapper 类别，Creem 还有一份更详细的账户审查条款：

https://docs.creem.io/faq/account-reviews/account-reviews

这份通用账户审查要求的中文译文如下：

![](img/76e8b6471f47d5efddf9528dfd20746c.png)

## 5.2 排查不合规项

接下来，让 Claude Code 研读 Creem 的合规政策文档，找出所有不符合要求的地方，并把检查清单保存到指定文件夹里。

```
现在收到creem的提示：Account Changes Requested
Please check our compliance checklist and email support@creem.io with evidence after modifications: https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance
请帮我结合https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance文档中的要求，帮我检查下项目中各项功能是否符合文档中的要求，如果有不符合的地方，请列一份清单存放到docs文件夹下，让我知道有哪些不符合的地方需要修改，先不要执行修改，等我确认修改内容后再执行修改。
```

第一轮检查难免会有疏漏，可以补足信息，再让 Claude Code 做一次深度复查。

```
nanobanana网站的生图功能调用的是Google: Gemini 2.5 Flash Image (Nano Banana)​模型，请结合此信息，根据https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance文档中的要求帮我重审一下是否合规，如有不合规的地方请帮我更新e:\ProjectDocuments\AICoding\ClaudeCode\Test\CloneNanobanana\nanobanana-clone\docs\creem-compliance\CREEM_COMPLIANCE_CHECKLIST.md文档 
```

如果 Claude Code 提示无法访问网页，可以安装 Playwright MCP，通过它让 Claude Code 自动抓取网页内容，解读关键的合规条款。Playwright MCP 的安装方式见下：

```
# mac
claude mcp add playwright -s user -- npx @playwright/mcp@latest
# Windows
claude mcp add playwright -s user -- cmd /c npx @playwright/mcp@latest
```

两轮自查完成后，会得到已通过的合规项，以及中高风险的不合规项清单：

![](img/49e255d2a23fdc91ba8b11d3178ea752.png)

## 5.3 按照合规标准进行修复

让 Claude Code 基于上一步生成的不合规项记录，开始逐项整改，修复过程的汇总如下：

![](img/56e3906574676587e8bf9e45fb9280c1.png)

所有已经整改到位的合规点，都需要截图并分类存档，这些截图后续会作为证据提交给 Creem 团队审核。参考的修复截图包括：

+   把违规的模型名称删掉

![](img/73f92e56f565b442648776363badebb1.png)

+   在页面上显示支持邮箱

+   新增支持页面

![](img/68cfea52b7055b2f6cde5998e3002869.png)

+   实现订阅管理功能

![](img/1e7caa26e145beb3d39296fe8097e439.png)

+   发布退款政策页面

![](img/11f5eb8a6d79d4fb87f7af3c0c4c5bce.png)

+   完善隐私政策

![](img/c4303bf2180c3e5646fb8a4da2af81cf.png)

+   去掉虚假评价，改为展示网站的真实亮点

![](img/958258245c1d64103ec5af0b27d49de6.png)

![](img/be3b7be8de06acfa9ac0f975ca5d50e2.png)

## 5.4 撰写合规申请邮件

等网站上的合规问题都修好了，就可以让 Claude Code 调用 Playwright MCP 浏览自己的页面，提取与 Creem 合规要求对应的证据截图，并据此撰写英文申请邮件。参考提示词如下：

```
请结合e:\ProjectDocuments\AICoding\ClaudeCode\Test\CloneNanobanana\nanobanana-clone\docs\creem-compliance中的分析和处理记录，以及creem官网的要求Account Changes Requested
Please check our compliance checklist and email support@creem.io with evidence after modifications: 
https://docs.creem.io/faq/account-reviews/ai-wrapper-compliance，帮我整理发给creem的邮件。如果邮件中需要相应的网页截图，请通过访问http://localhost:3000/帮我截取并创建一个图片保存的文件夹帮我保存相关截图
```

在这一步，我让 Claude Code 将邮件正文与合规依据截图一一对应，力求审核人员一眼看懂。准备得越充分，一次过审的概率就越大。

![](img/68b13de01602dbd69e8c9e4f2b626569.png)

方便审核人员，就是在为自己争取通过率。等 Claude Code 判定邮件达到专业水准后，我会再亲自核对一遍，确认无误之后才发给 Creem 团队。

![](img/17be5fdfd330f76513594ccddf6a6aba.png)

下面是我最终发送给 Creem 的申请邮件，供大家参考：

![](img/8fd2dd519222b3f7e171d53b1d24e981.png)

提交申请后，通常需要等待 3-5 个工作日收到回复，请耐心等候。

## 5.5 等待审核结果

我比较幸运，发出邮件后第二天晚上就收到了 Creem 团队的回复，顺利一次通过审核。回复邮件的内容如下：

![](img/1a3fd99cf24f077e31cd692d4371264c.png)

审核结束后，Creem 的消息通知里会同步出现 Store Approved 的提示。

![](img/4172b797392976eec22bdacb1696ea1e.png)

进入 Balances 页面，可以看到账户状态已经变成绿色的 Active。如果需要更换收款方式，可以在 Update Account 里进行更新；我之前已经绑定了支付宝，所以这一步可以跳过。

![](img/98bf1205fc12e1e1db2bd9deade1cd46.png)

到此，你的产品就拥有了正式收款的资格。接下来只需把网站上的测试产品替换成正式产品即可。

# 6 正式支付集成

测试环境跑通、合规审查通过后，切换到正式模式就很简单：只需要把测试配置换成正式产品配置即可。

## 6.1 正式产品配置

### 6.1.1 建立正式产品

在测试模式下创建的产品，切换到正式模式后不可见，需要关闭右上角的测试模式开关，重新创建产品。

创建流程与测试产品基本一致，唯一的区别是：正式产品的价格不能低于 $4.49。

![](img/975db8aa10ad473aae0ad6155e84d114.png)

> 2026.01.14更新：当前最低定价可设置为 $1.00

产品和定价套餐一一对应创建完成后，点击每个产品复制 Product ID，留作后用。

![](img/804d75b3b1e754c5bc8f19ead50df677.png)

### 6.1.2 获取正式 API Key

进入 Developers 页面，生成正式的 API Key。正式密钥以 creem_xxxx 开头，与测试用的 creem_test_xxxx 有所区别。

![](img/d07e9561d58b9f4c957a18b11941afae.png)

### 6.1.3 更新 Webhook 配置

在 Developers 页面中，把 Webhook 指向已部署的正式网站。

![](img/948a55e49e05d00b5a2da65a5c737873.png)

点击新建的 Webhook，选择 Reveal Secret，即可获取正式的 CREEM_WEBHOOK_SECRET。

![](img/45e6d444aa986e2c0f16887088f7b3c1.png)

## 6.2 开发正式支付功能

在 .env.local 文件中更新 CREEM_API_KEY 和 CREEM_WEBHOOK_SECRET。

![](img/4b20597eaf4dbf39f319b234b79c1eb5.png)

把正式的 Product ID 发给 Claude Code，让它帮你把代码里的测试产品和支付链接替换成正式的。

网站中原本用于测试演示的功能，也要记得让 Claude Code 替换为正式的付费功能。

## 6.3 使用真实信用卡付款

切换到正式支付模式后，点击订阅页面的套餐，会跳转到 Creem 的正式支付页面。此时不能再使用测试卡号，输入测试卡会被拒绝。

![](img/d746ea5acc3b25f437014ad07dee8cff.png)

输入真实的信用卡信息，点击支付，支付完成后会跳转到成功页面，此时网站的付费功能就可以正式使用了。

![](img/e8f20d34ea61a14390e51b5c2aa6a930.png)

## 6.4 正式收美元啦

支付完成后，刷新 Creem 页面就能看到真实的到账收入了。

![](img/80a25d6a701595d325496639d5787c82.png)

至此，正式支付功能的开发与调试全部完成，网站已经具备出海收美元的能力。看到第一笔信用卡付款到账，作为新手还是挺有成就感的。

# 7 完整支付链路总结

Next.js + Supabase + Creem 正式支付的完整链路如下。

## 7.1 前端发起支付

用户在定价页面点击 “Get Started” 后：

1.  调用 supabase.auth.getUser() 确认用户已登录

1.  根据所选套餐和周期，匹配对应的 productId

1.  调用后端接口 /api/checkout

1.  接收 Creem 返回的 checkout_url

1.  跳转到 Creem 支付页面完成付款

## 7.2 后端 /api/checkout 处理逻辑

后端处理分为以下几步：

1.  使用 Supabase 服务端客户端验证用户身份

1.  校验 productId、plan、billingType 是否有效

1.  根据 CREEM_API Key 自动判断当前处于测试模式还是正式模式

1.  调用 Creem 接口 POST /v1/checkouts

1.  在 metadata 中写入以下信息：

+   user_id

+   user_email

+   plan_name

+   billing_type

1.  将 Creem 返回的 sessionId 和 checkoutUrl 传给前端

## 7.3 支付成功 → Webhook → 自动发放积分

积分发放的完整流程：

1.  用户在 Creem 支付成功

1.  Creem 推送 webhook 事件到 /api/webhooks

1.  服务器使用 CREEM_WEBHOOK_SECRET 进行签名验证

1.  解析 metadata 定位对应用户

1.  根据套餐映射关系计算应发积分

1.  调用 Supabase RPC 函数 allocate_credits

1.  写入订阅记录和积分记录

1.  用户刷新页面即可看到积分已更新

至此，支付订阅的完整闭环已经实现。

# 8 经验教训总结

## 8.1 不要在正式环境用信用卡反复测试

在测试模式开发阶段，我发现支付后积分没有同步更新，心想先把功能跑通，就让 Claude Code 提供 SQL 语句直接修改 Supabase 数据，让功能表面看起来正常了。结果切换到正式模式后，积分更新异常的问题依然存在，让 Claude Code 改了 5-6 轮才解决，每一次都在正式支付模式下刷信用卡。

起初我不了解 Creem 的收支看板，反复支付又退款了 8 轮，后来发现最后一次支付了 $12，可提现的却只有 $5.05。

![](img/fc5c92e4520ad01924207bfb76029f01.png)

直到我在数据看板里看到一项 Fee，又跟 AI 确认了一下，确实存在手续费。算了一笔账：(12-5.05)/8=0.86875，正好和每次扣除的手续费吻合。

![](img/b9130bfafd6d83c2d38dc6f2daa6273e.png)

这才恍然大悟：测试模式里没修好的 Bug，我却在正式支付模式下用真金白银去调试，不知不觉就亏了一顿 KFC 疯狂星期四。

所以我把这条血泪教训放在最前面：能在测试模式里解决的问题，千万别拖到正式支付环境处理！正式支付测试时，也可以把产品价格调到最低 $4.49，确认无误后再正式发布，尽量降低手续费支出。

> 2026.01.14更新：当前最低价格可设置为 $1.00

> 2026.01.14补充建议：个人验证支付功能时，尽量避免点击退款，因为退款扣除的手续费是不退还的。已支付的款项可以先留在账户里，等攒够 $50 达到最低提现门槛后再提取。

## 8.2 审核人员会亲自试用，功能必须完整，敷衍可能导致封号

在提交合规审查邮件后，第二天我发现 Supabase 的注册列表里多出一个已注册账号，并且生成了一张图片。

等收到 Creem 团队的回复邮件后，我才明白那是审核人员注册的账号，他们认真试用了网站功能，专门测试了 nanobanana 网站的 AI 生图功能。

![](img/1638801c0024714854560e2606b28a7d.png)

为了能一次性通过审核，我把网站的试用功能打磨得比较完善。

有朋友在社群里收到过 Creem 的驳回邮件，提醒大家：在申请 Creem 支付账户之前，一定要确保网站功能完整。现在审核非常严格，否则很容易被拒，多次被拒甚至会导致账号封禁。下面贴出一份被驳回时的邮件记录，供大家参考。

![](img/c7b68394aef53d3c23c5341ac35e8542.png)

## 8.3 限制未注册和非付费用户，避免付费功能被滥用

以 nanobanana 网站为例，通过 OpenRouter 调用 API 生成一张图片大约需要 $0.039，如果不加限制，成本会非常高，除非能找到免费供应源，或者纯粹做公益项目。

为此，我让 Claude Code 评估“只允许注册登录后的用户试用”这一做法是否合规，参考提示词如下：

```
现在是没有登录就可以使用下边的Try The AI Editor功能，我希望用户注册登录后才能使用该功能，防止我的API被过度调用，请帮我评估一下这样做是否符合这种付费网站的操作，如果可行的话，请帮我执行调整
```

得到的答复是：注册 plus 配额限制，是 SaaS 行业的常规做法。

![](img/8ad60f8a3f59781999b90c13e34e10b3.png)

于是，我让 Claude Code 实施了这套限制：未登录用户尝试生图时，会提示错误，需要先注册。

![](img/03a41a3eeee18cf1b66a87b7932926a9.png)

注册登录后，就可以正常试用功能了。

![](img/7a31918d7affe2a0f2538edb1e20d91b.png)

考虑到每生成一张图片就要花费 $0.039，我还给非付费用户增加了付费功能使用限制，并开通了不受限制的管理员账号。相关提示词如下：

```
请将Try The AI Editor功能调整为，新注册账户只能使用1次Try The AI Editor功能，在测试完成之后需要付费才能开启后续的使用，并将Try The AI Editor字样调整为正式使用AI Editor的字样。另外xiaopengxxxx@gmail.com这个是我的账户，请将这个账户通过.env.local中的配置，开通特殊权限，让这个账户可以不限次数使用，其他账户需要付费后使用
```
免费试用次数用完后，未付费用户会收到升级到 Pro 会员的提示。

![](img/1ef26e76e348a60a1757a03b9b69aa11.png)
这套方案仅供参考，请根据实际成本和获客需求自行调整策略，在引导用户完成注册试用并转为付费、防止白嫖之间寻找平衡点。

## 8.4 不要盲目轻信 AI 的回答，它也可能带你走弯路

用 Claude Code 开发功能时，我吃过两次 AI 的“亏”。

第一次：对接 OpenRouter 的 Gemini 2.5 Flash Image（Nano Banana）模型。Claude Code 没有按 API 要求把生成的图片在网页里展示出来，还跟我说该模型根本不支持返回图片。我到 OpenRouter 的聊天界面亲自试了试，确认模型确实能输出图片，于是截图当证据甩给 Claude Code，它才承认搞错了，并把网页生图功能修复。

第二次：做测试环境下的支付页面跳转。Claude Code 坚持要我到 Creem 后台拿 Account ID 和 Price ID，翻遍了也找不到。我又拿其他几款 AI 工具核对，确认压根不存在这两个 ID，只需要 Product ID 即可。随后让 Claude Code 重新研读 Creem 官方文档，问题才得以纠正。相关提示词如下：

```
请再结合两个creem文档：https://docs.creem.io/introduction，https://docs.creem.io/api-reference/introduction，帮我分析点击Get Started按钮没跳转到支付界面，报以下错误的原因：Invalid price configuration. Please ensure price IDs are properly configured in the pricing page. 
```
![](img/d11f66dde2a6e3e60cd9c9d78a87bf80.png)

这两个案例想告诉大家：AI 编程固然重要，但更关键的是你自己的判断力。不要把 AI 的答复当成金科玉律，要核实它给出的信息是否属实、生成的功能是否符合预期。如果自己一时难以判断，可以多方交叉验证——结合其他 AI 工具和可靠渠道，拿着证据逼 AI 改正错误。

## 8.5 开发顺序错乱引发大量返工，Token 消耗惊人

建站和接入支付的过程中，我对开发优先级不熟悉，甚至不清楚最终产品应该长什么样，属于“想到哪做哪”的摸索状态。下面这些做法都踩过坑：

- 在需求不明确的情况下，凭个人理解直接开始试错；
- 先反复打磨前端页面，再补后端接口；
- 测试环境的 Webhooks 没配置好、也没确认触发正常，就着手开发积分系统，结果付费后积分没变化；
- 在数据库里手动跑 SQL 更新积分，测试正常后没跑通自动更新流程就接入正式支付，上线后修 Bug 损失了一笔不小的手续费；
- 看到合规要求后再补隐私政策、删掉虚假评论，导致前端页面要重新调整。

代价是架构不停调整，小 Bug 变大 Bug，大 Bug 演变成系统性返工，耗时巨大，Token 消耗极高。一个简单的网站就烧掉了 500 多美元的 Token，要不是公益站点提供免费使用，这成本根本扛不住。

![](img/e1821826916cbe8f3bdb300914d3f737.png)

整理完这篇文章后，我也梳理出了一套更清晰的开发顺序。下次做类似网站，我会按这个步骤来：

1. 写出需求文档
2. 先确定产品与定价模型
3. 再设计数据库积分机制
4. 接着规划支付全流程（成功、失败、取消）
5. 提前写好隐私政策与服务条款
6. 搭建 Webhook 到 Supabase 写入机制
7. 最后再开发和优化前端界面
8. 测试环境功能正常后，再切换正式环境

一句话总结：不要一边写一边改，涉及支付的系统必须先设计、后开发。

## 8.6 AI 把 API Key 直接写进代码，存在被盗用风险

初期开发时，我发现 Claude Code 没有自动生成专门存放 API Key 的文件。用“API”“Key”等关键词搜索后，才惊觉 AI 编程时把关键的 API Key 直接嵌进了代码里。对于需要推送到 GitHub 再同步到 Vercel 部署的网站来说，API Key 就会随之泄露，很可能被他人滥用，白白消耗你的费用。

所以要提高警惕：如果你给了 AI API Key 让它调用，却没看到它生成让你填写密钥的文件，就要提醒 Claude Code 创建 .env 文件，避免密钥外泄。参考提示词如下：

```
出于安全考虑，请帮我把API key存放到.env文件中，不要直接嵌入到代码里，防止推送到 GitHub 之后被滥用 
```
![](img/ffc9ba3bd4d987aff58fafb6002bf038.png)

## 8.7 压缩开发周期的实用建议

1. 审核与功能完善同步进行

Creem 申请正式支付时要求网站功能已经完善，但审核人员通常不会真实充值去验证付费流程是否完整。你可以先把注册试用功能做好并提交审核；在等待审核的 3–5 个工作日里，审核员看到可试用的功能正常即可，而付费功能可以在此期间继续开发。注意考虑时差（爱沙尼亚比中国慢 5–6 小时），选在对方非工作时间，把本地测试通过的功能推送部署，从而压缩整个开发和审核的总时长。

2. 使用与项目需求相似的模板

- v0.app（https://v0.app/）和 Same.new（https://same.new/）等网站可以复刻网站并供下载源码，免费或付费，帮你快速搭出一个站点；
- Vercel（https://vercel.com/）上有大量模板可直接套用，减少搭框架的时间和 Token 消耗；
- 预算充足的话，可以通过 ShipAny（https://shipany.ai/zh）购买付费模板，只需简单替换 API Key 就能快速上线，其他功能模板都帮你做好了，非常方便，当然价格也不菲。

![](img/4544d6a0c082d4c9db16293c030d3a42.png)

## 8.8 培养看榜单发现需求的习惯

Toolify.ai（https://www.toolify.ai/zh/）是一个收录全球大量 AI 工具和 AI 网站的导航／目录平台。平时多浏览 Toolify 的榜单，可以看看热门 AI 工具网站是怎么做的，哪些功能精准击中了用户痛点、让网站走红，从中挖掘用户需求。里面的每一个网站都可以作为复刻对象，挑自己喜欢的类型来模仿即可。

![](img/4dea8ba33deaa93b1ebb0ee606cbe705.png)

# 结语

梳理完全文，回头看：学会用 AI 编程做网站是一回事，真正把支付链路跑通是另一种成长，这意味着你不仅能做出产品，还能把产品变成“能赚钱的产品”。

按本文思路实操一遍，从技术层面解决支付接入并不难，但产品最终能否赚到美元，取决于更为关键的获客与变现能力，还需要不断打磨跑通商业闭环的本领。

希望这篇文章能给你一些参考，帮你少踩坑、少交学费。祝你赚美元顺利💰