# Claude Code + Kimi 2 实战：小店会员小程序从零上线全过程

各位好，我是XXX。

最近三周，我专注于一个实战项目：使用 Claude Code 配合 Kimi 2 接口，为线下小店开发了一款会员管理🛰️小程序，现已正式发布。

下面这篇是完整的开发复盘，从最初的想法开始，涵盖需求分析、原型设计、技术选型、环境搭建、小程序注册、功能编码、测试发布、实名认证与备案、审核上线，以及官网搭建部署等各个环节。内容比较干，阅读起来可能稍显枯燥。

能力有限，文中如有疏漏，欢迎批评指正！

先看看上线效果：

![](img/2f65c21ba64cbfb2c1ab0874c91ae368.png)

![](img/3b632568311b5a34ed52637f15d4de2b.png)

![](img/231c48185cae8f3f1c0bd3ebdb9815a3.png)

> 8 月 4 日补充：备案总共花了 12 天，建议大家提前备案，以免耽误上线。

# 缘起：为什么要做这款会员小程序

为什么要为商家开发会员管理小程序？主要有两方面原因。

先说第二方面：我想通过实战练习 AI 编程。此前我尝试过多种 AI 编程工具，用 Coze 空间开发的“初中数学知识点”网站复盘还获得了星球精华。最近 Claude Code 也比较火，所以想尝试下通过它是否能完成一款产品的开发。

一直苦于没有啥灵感，不知道开发什么软件。这不来了个需求，所以就付诸行动了！

再说第一方面：解决亲戚家超市会员管理痛点。

我有个亲戚是开小超市的（社区超市，小门市部那种），他们知道我是做软件开发，问我能不能做一个管理会员套餐的软件，最好能在手机上操作，因为忙起来没时间用电脑。

核心需求：记录会员次卡，每次消费减一次，不需要具有支付功能，只用于记录。

他举了个例子：有顾客买 10元一桶矿泉水，办理套餐 100 块钱 10 桶送 1 桶。有什么工具可以记录客户次卡的数量，每次消费方便减次数，不用每次从泛黄的笔记本中扒拉。

网上调研确实有很多软件能满足需求，奈何价格太贵，小本生意成本太高。

和他们进一步沟通后，我决定自己开发一个！！！

下面开始正文！

首先，我们梳理下需求，具体需要实现哪些核心功能。

# 一、需求梳理：明确要实现的功能

## 需求收集：核心诉求

核心诉求是：通过手机端方便地记录会员次卡的消耗数量，并完成核销。

没什么头绪，基于这个需求，我请 DeepSeek 协助分析。

```
我需要开发一款针对于线下小商铺会员次卡管理的微信小程序，核心需求：通过手机端方便的记录会员次卡消费数量，进行核销。不需要支持支付功能，仅用户记录。

请帮我记录上述背景分析小程序的核心功能？
```

下面是 DeepSeek 的推理过程，完全符合我的预期定位。

![](img/a5ac70891618fe5930227b052768de07.png)

## 核心需求：最终确定的功能

同样参考 DeepSeek 的分析，得出如下结果：

![](img/f87ce6f079682252ff081805849d3bf4.png)

在此基础上，我做了一些简单调整，最终确定实现以下核心需求。

```
**核心目标**： 快速、便捷、准确地记录会员次卡消费次数，完成核销。
核心功能模块：
1. 会员管理：会员添加、会员列表、会员详情、会员搜索。
2. 次卡管理：次卡类型定义、次卡发放、次卡列表
3. 次卡核销：快捷核销入口、会员定位（会员列表、手机号搜索）、选择次卡、确认核销。

极简操作流程：手机号 -&gt; 选择卡 -&gt; 确认。

核心功能集聚焦于“记录”和“核销”两个核心动作，力求操作简单、响应快速、数据清晰可靠，完全满足小商铺线下会员次卡管理的核心诉求。
```

## 技术选型：前后端技术栈

前端：小程序原生（JavaScript、WXSS、WXML）+ WeUI 组件库
后端：云函数、云存储、云数据库

这是个尝试性项目，没有引入其他的前端框架，我觉得原生更合适。另外，为了提升开发效率，引入了 WeUI 组件库。

后端部分，直接选用小程序云开发：

一方面：开发简单，开发期间免费，免去购买服务器的成本，这一点很不错。

另一方面：云服务器需要自己维护，难度会增加很多。

# 二、准备开发环境：搭建基础工具链

工欲善其事必先利其器，先搭好基础开发环境！

本节记录开发环境的配置，包括 Node.js 环境、IDE 选择、Git 和 Claude Code 安装，以及 Kimi2 API KEY 的注册申请等。

如果已经配置好了，可以跳过。

## Node.js 环境配置：单版与多版

### 单版本安装

如果只需要一个 Node.js，直接从官网下载最新的长期支持 LTS 版本安装即可。

下载地址：https://nodejs.org/zh-cn/download

> 先选版本，再选系统（Window/Mac），然后下载安装程序。

![](img/284af7994dd54cc20015cbc01f8ebcd1.png)

下载后运行，按默认步骤安装就行。

验证安装是否成功，打开终端 powershell 输入 node -v。

![](img/00a9f5845c9fabe753b46c5a92740878.png)

### 多版本管理

不同项目可能依赖不同 Node.js 版本，如果每次切换都要重新安装，太麻烦了。

所以需要一个 Node.js 版本管理工具——NVM。

如果你是 Mac，可以从这个仓库地址找到安装教程：https://github.com/nvm-sh/nvm

下面以 Window 为例，下载安装包：https://github.com/coreybutler/nvm-windows/releases

![](img/0d1fcbbd070df07c04cefe43097f3ffd.png)

下载完成后运行安装。

安装时要注意安装目录，还得把 NVM 命令路径加到环境变量里。

比如：我的安装目录是 D:\APP\nvm，添加到环境变量中：

![](img/6b5d9bef0b48b3b5312dc5feb9eddc81.png)

然后通过 nvm 安装 Node.js，只需在终端输入：

```
# 安装
nvm install 22.17.0
# 查看已安装的 node 版本
nvm list 
# 切换版本
nvm use 22.17.0
```

## Kimi 2 API Key 申请：充值与创建

登录 Kimi 开放平台 https://platform.moonshot.cn/

### 账号充值

进入充值界面，充值 50 元。只有充值后才能解锁用量限制。

> 免费版的并发数为 1，Claude Code 调用时会报错。

![](img/de41b6dfcb9c5d8e2c66c268d5080db6.png)

![](img/f631a8d173eea9e3c856c23f1e9ac3a0.png)

### 创建 API Key

在 API Key 管理页面创建 Key。

> 创建后请记得把 Key 复制下来，因为只显示一次。

![](img/ea5c0c183ad06b37f265373041321162.png)

## IDE 编辑器：选择与插件安装

Claude Code 目前支持两类 IDE：

+ VSCode 系列：VSCode、Cursor、Windsurf 都可以。
+ JetBrains 系列：PyCharm、WebStorm、IntelliJ 等。

根据个人习惯，选一个顺手的编辑器。

### Cursor 安装与配置

下载地址：https://cursor.com/cn/home

![](img/8cb8d535649f7ae41af97353377a31d4.png)

我使用的是 Cursor，接下来从市场安装 Claude Code 插件，然后重启 IDE。

![](img/d7cc45251b619fe5a99306a203f322c1.png)

安装完成后，打开任意文件，右上角会出现下面这个按钮。

![](img/4e77381a9a7bf68071df1b2a5a2a4739.png)

### 🛰️开发工具安装

需要安装🛰️开发工具，后续调试、上传小程序、管理云函数都要用它。

下载地址：https://developers.weixin.qq.com/miniprogram/dev/devtools/stable.html

![](img/9ac0f49e815ece398a7532da008b81b1.png)

下载后安装即可，没什么难度。找个空间大的盘安装，尽量别装在 C 盘。

![](img/a4abb19bcd41f00540ae0846cb2546e7.png)

## Git 版本管理工具：安装与环境变量

1. 使用 Claude Code 时，会提醒缺少 CLAUDE_CODE_GIT_BASH_PATH 配置，所以需要安装 Git 工具。
2. 另外，可以在 GitHub 上创建个仓库，用 Git 把项目代码提交上去，这样就不怕代码丢失了。

官网下载地址：https://git-scm.com/downloads

![](img/8f72094869098c5db4d8837a0a29cf13.png)

安装完成后，将 Git 命令配置到 PATH 变量中：

![](img/a05dbc9f2b0682a622501efc9e31193b.png)

验证安装是否成功！

```
git --version 
```

![](img/236fb549c78317e0a5aa1c83a1cedded.png)

> Git 官网提供一些学习资料，不用担心语言问题：

1. Git 备忘录 https://training.github.com/downloads/zh_CN/github-git-cheat-sheet/
1. Git Book: https://git-scm.com/book/zh/v2 目录如下：

![](img/60d32fed09c518d94f81abb3f43e8f51.png)

![](img/60326a0c18ef712b562d04347705b4f5.png)

![](img/a958d9cf1b7160d825e608943e5516fd.png)

![](img/32a5e2e0270bc4557ebc88bc2c623ad1.png)

## Claude Code 安装：原生 Windows 支持

GitHub 地址：https://github.com/anthropics/claude-code
Anthropic 官网地址：https://docs.anthropic.com/zh-CN/docs/claude-code/overview

从 1.0.51 版本开始，Claude Code 支持原生 Windows 系统，只需执行下面这条命令即可。

```
npm install -g @anthropic-ai/claude-code
# 验证
claude -v # 1.0.57 (Claude Code)
```

## API KEY 配置到环境变量：三个关键变量

接下来将上面申请的 API Key 配置到环境变量中，需要配置三个变量：

1. ANTHROPIC_AUTH_TOKEN，调用大模型的 KEY，这里就是 Kimi2 API Key。
1. ANTHROPIC_BASE_URL：大模型服务地址，https://api.moonshot.cn/anthropic
1. CLAUDE_CODE_GIT_BASH_PATH：Git 版本管理工具 bash.exe 路径。例如：C:\Program Files\Git\bin\bash.exe

![](img/b295d5754504fbf08f4754ecbbe9f31c.png)

配置完成后，从 Cursor 中打开 Claude Code 界面是这样的。

![](img/908e9a0bb547aac4b72930578f693986.png)

至此，开发环境已经准备就绪！

# 三、🛰️小程序注册：主体类型与流程

## 🛰️小程序类型：个人与企业

该如何选择小程序类型？

个人类型和企业类型，其他类型暂不讨论。

![](img/d5e5c587077571ad961bce060bdce023.png)

1. 个人类型：不能用于商业用途，仅支持个人兴趣和工具类开发。后期变现只能开通流量主。禁用🛰️支付、虚拟交易、获取手机号等接口。
1. 企业类型：涵盖个体工商户和公司企业。个体户比较简单：营业执照、身份证、银行账户。公司企业稍复杂：营业执照、法人身份证、对公账号、ICP备案等。个体户最多可注册 5 个小程序。
1. 认证费用：个人类型认证费 30 元；企业类型认证费 300元/年。认证不通过，费用不退。

> 选型建议：

1. 个人开发者：适合非营利性工具、学习项目，成本低但功能受限。
1. 个体工商户：适合小规模商业，注册简单，支持基础交易功能。
1. 公司企业：适合需要品牌背书、全功能营销或大规模运营的项目，但成本较高。

> 注意：个人主体无法直接升级为企业主体，若后期商业化，需要重新注册企业小程序并迁移数据。

## 五分钟注册流程：个人小程序示例

以个人小程序为例，下面是注册流程。

官方注册地址：https://mp.weixin.qq.com/cgi-bin/registermidpage?action=index&weblogo=1&lang=zh_CN

![](img/1d69b279543cd043f90ebf36a6e0e50e.png)

1. 填写基本信息，邮箱不能在🛰️公众平台或个人🛰️绑定过。

> 推荐注册 2925 无限邮箱：https://www.2925.com/

> “一邮多用”，可以无限注册并管理子邮箱。比如：主邮箱是 lee19920124@2925.com，子邮箱可以在”lee19920124"后面加任意后缀，支持字母、数字或下划线。如：lee19920124_wechat@2925.com。直接向子邮箱账号发邮件即可，无需重复注册。

![](img/ddb841e3fc1f5591a3ffe4bbdcd0fe40.png)

![](img/233aeebfa637b1da4f813d9f9d6f1569.png)

1. 填写主体信息后提交。需要注意：

1. 一个身份证可以注册 5 个小程序
1. 一个手机号可以绑定 5 个小程序

![](img/e5a19a68ebebc699cb1f0c643be795d8.png)

1. 注册完成后，会自动登录小程序管理控制台。接下来可以进行一些基本信息设置。

![](img/ca49b7000cb87ae8bb033ebc35520532.png)

> 小程序名称、头像、简介可以用🛰️的，后期大概率还会改。类目需要注意，个人小程序有限制。

> 本项目选择的工具类：记账、备忘录。

## 获取 AppID：开发管理查看

在管理菜单>开发管理中，可以查看小程序ID，后面需要在“🛰️开发工具”中填写它。

![](img/fe453190a18c15d32b658ffd7b4fbb6e.png)

> 注：🛰️认证、小程序备案，请看后面的“审核上架”部分。

# 四、界面&云函数开发：初始化与功能设计

## 初始化项目：创建与目录结构

![](img/2a462e2c2eb1a09993f526170407abcb.png)

登录后，点击 + 号创建项目。

![](img/1d9aa9522ae081c2bda794c6b1728155.png)

+ 项目名称，建议命名格式：字母、数字、下划线。项目目录，避免放在 C 盘。
+ AppID：参考上面注册小程序流程部分。
+ 后端服务：需要选择🛰️云开发。首次开通有一个月的免费体验。
+ 选择云开发基础模板，点击“创建”。

创建完成后，项目目录结构如下：

![](img/bc1a7d156e9d044f5874661573dfecac.png)

以上是通过“🛰️开发工具”创建的小程序项目，也可以直接使用 Claude Code 初始化项目。通过修改 project.config.json 配置云函数、小程序项目路径。

```
  &quot;miniprogramRoot&quot;: &quot;miniprogram/&quot;,
  &quot;cloudfunctionRoot&quot;: &quot;cloudfunctions/&quot;,
```

## 核心功能设计：次卡与会员管理

根据前面的需求分析，我们的小程序核心功能包括：

1. 次卡管理
1. 会员管理
1. 次卡核销

接下来设计小程序的核心功能业务逻辑，继续借助 AI 工具，这里使用 DeepSeek。

参考 DeepSeek 的功能设计，经人工润色后，最终确定以下功能和业务逻辑：

### A. 次卡管理：套餐与发放

### B. 会员管理：注册与详情

# 次卡核销小程序开发实录

用户能按姓名或手机号快速定位（这是高频核销场景的关键步骤）。

### 次卡扣次步骤

+   入口：首屏或醒目位置，放一个“核销”按钮。

+   找用户：

+   按手机号搜：打完整号或尾号，就能快速检出（用得最多）。

+   名单点选：从会员名单里找到目标并点击。

+   选次卡：定位到用户后，系统会列出该账号名下所有还能用的次卡（余次大于0且没过期），店员挑选本次要核销的那张。

+   确认核销：

+   展示信息：持卡人姓名、次卡名称、扣次前还剩多少次。

+   点“确认核销”。

+   核心动作：选中卡的余次自动减1。

+   成功提示：弹窗显示“核销成功！剩余次数：X次”。

+   生成记录：系统自动生成一条核销流水，关联持卡人、次卡、操作人、操作时间。

## UI 参考图制作

把上面的核心功能复制到“核心功能.md”，用 Claude Code 构建参考 UI 图，提示词在球友分享的基础上做简单修改。

```
现在需要输出高保真的原型图,请通过以下方式帮我完成所有界面的原型设计,并确保这些原型界面可以直接用于开发:
- 界面简单,易于使用,风格使用新拟物化风格
- 用户体验分析:先分析这个App的主要功能和用户需求,确定核心交互逻辑
- 产品界面规划:作为产品经理,定义关键界面,确保信息架构合理,
- 高保真UI设计:作为UI设计师,设计师,设计贴近真实 ios/Android设计规范的界面,使用现代化的UI元素,使其具有良好的视觉体验。
- 首页设计:首页使用方形卡片式展示,点击后跳转到对应的功能界面HTML
- 原型实现:使用HTML+Tailwind CSS (或Bootstrap)生成所有原型界面,并使用FontAwesome(或其他开源UI组件)让界面更加精美、接近真实的App设计。
- 拆分代码文件,保持结构清晰每个界面应作为独立的HTML文件存放,例如home.html、profile.hhtml、settings.html 等. 
- index.html作为主入口,不直接写入所有界面的HTML代码,而是使用iframe的方式嵌入这些HTML片段,并将所有页面直接平铺展示在 index 页面中,每行3个页面均匀布局
- 真实感增强:界面尺寸应模拟 iPhone 16 Pro,并让界面圆角化,使其更更像真实的手机界面
- 使用真实的UI图片,而非占位符图片(可从Unsplash、Pexels、Apple官方UI资源中选择)。
- 添加顶部状态栏(模拟ios状态栏)

请按照以上要求生成完整的HTML代码,并确保其可用于实际开发
```

下达指令：

```
根据 @merchant-miniprogram\docs\核心功能.md 文件，使用 @merchant-miniprogram\docs\原型图Prompt.md 提示词完成任务。保存到 prototype 文件夹中。
```
![](img/443cd7ad4ee01ce5d71ca6e4e1c1a3b6.png)
![](img/17966e3a63d723c197391a20487149f2.png)
![](img/3799448d1d266f985a01ed914f2dfc3d.png)

等了好久，参考 UI 图终于画好了，效果如下：

![](img/9d7f8923a12ca98ef542327e230709bd.png)
![](img/02fe8fd88948ba22fbc89fe00dfa7cf9.png)

Kimi2 生成的 UI 效果图还不错，很有参考价值。

> 生成的效果图不满意，可以告诉 Claude Code 调整。很少能一次输出满意的效果，向善在实际开发中也调整了很多次，上面仅是参考示例。

开发之前，还需要开通云开发环境。

## 云开发控制台

云开发控制台能用来统计数据、监控状态、管理数据库集合、管理和调试云函数。

在开发工具的工具栏，点一下

![](img/dd9e52baad3ecf96b0512eaf1bc72863.png)

就会进入云开发控制台。

### 云开发控制台

![](img/8f74281efeff13f8c4ef2ea47f01407c.png)

+   数据库管理：新建集合、添加、修改等。

![](img/46b5e37f343451b9ba11a5a6f8c38e8d.png)

+   云函数管理：本地测试、云测试、版本配置等。

![](img/9329bb1bd422af5171cb85f46a4812de.png)

### 环境 ID 配置

从云开发控制台拿到环境 ID，填到 app.js 文件中。

![](img/2696422136363774a1936b98b0b74990.png)
![](img/1959e16639fbd7cc115e9b44bc8c537b.png)

### 绑定云环境

右键绑定云环境后，就能上传部署云函数了。

![](img/a66d467a050dce8402572c5a40a6b137.png)
![](img/1915583c0e62a37bab95ab0b05fba262.png)

## 小程序界面开发

### 页面结构搭建

Claude Code 提示词例如：

```
根据 `核心功能.md` 文件，创建小程序页面结构，参考 `prototype/index.html` UI 图。
```

Claude Code 会参考 UI 图和功能文档。

我没加太多限制，先让它自由发挥，后面再优化。如果有想法可以加些限制，但测试发现不是很理想，没有按想法实现，索性让它自由发挥。

实际效果如下：

![](img/cba4eea2668e6cfbe0aa277a950f4896.png)
![](img/a8bb2a9848fee58835fe631e05bf8ab3.png)
![](img/32ae821ae222f7c9cbe575f0c82bcdca.png)

### 开发各个界面

+   我的界面

提供账号设置、预设卡片功能。账号管理曾支持设置名称、手机号、地址，但因审核不通过被移除，只保留了 Logo 设置。

预设卡片：

+   卡片列表：添加、编辑入口，支持启用暂停。

+   添加表单：自定义 Modal 实现。

> 注意：Claude Code 创建的不符合预期，提出具体要求让他重试。

> 完成一个功能可以通过 /clear 指令，清空上下文再开始下一个功能开发。

![](img/d99a632fda9523bdf22bfdf9d875becf.png)
![](img/0f2470505337dcd2e40bb0bcbc653ab4.png)
![](img/9ce50750e8944e3d7cc83cf77db3d725.png)

+   会员管理

核心业务逻辑：一个会员能绑多张会员卡。

1. 注册会员时，能选预设卡，也能自定义开卡。

1. 编辑会员，能加能删会员卡。

> 对于重复元素，比如会员列表里的会员条目，能让 Claude Code 封装成组件，方便后续使用。

> 好处：各处样式统一，改的时候只需改一处。

![](img/bf2ac28e0265d72c8eb75dbc04b0ebc0.png)
![](img/1247e3d7ab1a083787171ab45abdb4b5.png)
![](img/41774111202cc4644274884a6f851486.png)

+   首页

首页有基础数据统计、最近操作活动。

快捷操作入口：卡片核销、会员管理、卡片预设、账号设置。

卡片核销界面：支持姓名和手机号搜索，支持模糊搜索，简化操作。

![](img/48146f997e8158e7c1c2eda2ef597ef3.png)
![](img/bc62eee5866b483a1dca866cb3c60e03.png)
![](img/e3d0d799825e2adfe77cde6774311fb2.png)

### 页面开发心得

1. 多次用到的元素能封装成通用组件，比如会员元素。

![](img/87382ac4f47b110a9b2ada9a2ce57d19.png)
![](img/10ea3ed5277c98d0076bf71c953d5ac6.png)

1. 通用函数也能封装，比如日期处理与格式化。

![](img/739096a62088b302cefd7409f3b499dd.png)

## 云函数开发

有 Claude Code 协助，云函数开发很简单，向善所有云函数一行代码都没写，全靠 AI。

界面开发完，告诉 Claude Code 实现云函数。不过写云函数前，最好先做下面几步。

### 统一集合结构

注意：定义集合、开发云函数前，让 Claude Code 生成对应集合结构，存到 /docs 文件夹。

例如：

```

#**# 📋 统一命名规范

##**# **字段命名规则
-** ****snake_c**as**e**: 所有字**段使**用小写字母和下划**线
- **时间字段**: `created_at`, `updated_at`, `deleted_at`, `used_at`, `expires_at`
- **外键字段**: `xxx_id` 格式（如 `merchant_id`, `member_id`）
- **布尔字段**: `is_xxx` 格式（如 `is_active`, `is_deleted`）
- **状态字段**: `status` 或 `xxx_status`

### 集合命名规则
- 使用小写字母和下划线（snake_case）
- 使用复数形式（如 `merchants`, `redemption_codes`, `members`）

例如：members (会员信息)
```javascript

{

  _id: String,

  merchant_id: String, // 商户ID（外键）

  name: String, // 会员姓名

  phone: String, // 会员手机号

  gender: Number, // 取值：1 男；2 女

  birthday: Date,

  remark: String,

  card_number: String, // 会员卡号

  total_consumption: Number, // 总消费次数（默认为0）

  status: String, // 状态：&#x27;normal&#x27;=正常

  is_deleted: Boolean, // 是否软删除

  last_verify_time: Date, // 最后核销时间

  update_time: Date, // 更新时间

  created_at: Date, // 创建时间

  updated_at: Date, // 更新时间

  deleted_at: Date // 软删除时间

}

```
```

> 为什么定义结构文档？

> 统一命名规则，集合增多后能大幅节省时间，避免不同集合中同一字段名称不一致，云函数用字段也方便。

### 规划云函数模块

建议提前规划云函数。只需告诉 Claude Code 规划云函数即可。

比如：会员管理放一个云函数里，靠 action 字段控制。

```
exports.main = async (event, context) =&gt; {
  const { action, data } = event
  const wxContext = cloud.getWXContext()
  const merchantId = wxContext.OPENID

  try {
    // 检查用户是否已登录（验证OPENID是否存在）
    if (!merchantId) {
      return {
        success: false,
        message: &#x27;请先登录&#x27;,
        code: 401
      }
    }

    // 验证商家状态和权限
    const authResult = await validateMerchantAuth(merchantId)
    if (!authResult.success) {
      return authResult
    }

    switch (action) {
      case &#x27;getMembers&#x27;:
        return await getMembers(merchantId, data)
      case &#x27;getMemberDetail&#x27;:
        return await getMemberDetail(merchantId, data)
      case &#x27;addMember&#x27;:
        return await addMember(merchantId, data)
      case &#x27;updateMember&#x27;:
        return await updateMember(merchantId, data)
      case &#x27;deleteMember&#x27;:
        return await deleteMember(merchantId, data)
      case &#x27;rechargeMember&#x27;:
        return await rechargeMember(merchantId, data)
      case &#x27;importMembers&#x27;:
        return await importMembers(merchantId, data)
      case &#x27;searchMembers&#x27;:
        return await searchMembers(merchantId, data)
      case &#x27;createMemberCard&#x27;:
        return await createMemberCard(merchantId, data)
      case &#x27;updateMemberCard&#x27;:
        return await updateMemberCard(merchantId, data)
      case &#x27;deleteMemberCard&#x27;:
        return await deleteMemberCard(merchantId, data)
      default:
        return {
          success: false,
          message: &#x27;无效的操作&#x27;
        }
    }
  } catch (error) {
    console.error(&#x27;memberManagement函数错误:&#x27;, error)
    return {
      success: false,
      message: error.message
    }
  }
}

```

前期没规划，云函数结构就乱。例如：

![](img/e2e179e4044c133907f29ba9dbc3544a.png)

全是账号信息相关的云函数，分散在多个云函数中，不方便管理。

### 手动创建集合

> 注意：云函数运行前需手动在“云开发控制台”创建集合。

比如，云函数用 members 集合，得在数据库里手动建。

```
 // 获取当前会员数量（不包括已删除的）
const memberCountResult = await db.collection(&#x27;members&#x27;)
  .where({
    merchant_id: merchantId,
    is_deleted: _.neq(true)
  })
  .count()
```

打开云开发控制台，点“数据库”管理按钮。

![](img/9ec89ce2e6e9a73dc719dcdb8e7308c9.png)

### 云函数测试&发布

云函数文件夹右键选“上传并部署”即可。云开发控制台云函数菜单里管理。

![](img/91b71610f57eaab2ec9c42b27e782cfb.png)

这儿能测云函数，点“本地测试”启动测试控制台。

![](img/76d97b28dc46886a086e098e4d9e39d0.png)

测试控制台能加断点，程序运行到这里会暂停。

例如：

![](img/6b65ce7901da051a4bb63b74a822241f.png)

给 memberManagement 云函数加断点，程序执行到断点处暂停。

右侧能看到当前位置、已执行后的变量值，对分析调试很有用。

右侧上面控制程序执行：

1. 继续执行：跑到下一个断点或跑完。

1. 多步执行：不进入函数内部。

1. 三、四单步执行：正向、逆向。

# 五、小程序测试&发布

小程序正式发布前，需要充分测试。模拟器、真机、体验版都要测。

向善遇到很多坑：

1. 模拟器界面排版错乱，真机复现不了。

1. 模拟器测试没问题，真机事件不响应。

1. 同样真机：安卓和 iOS 有差别，iOS 正常，安卓界面滚不动。

建议在不同设备上测，能发现潜在问题。

## 模拟器测试

直接在“🛰️开发工具”打开模拟器测试，所见即所得，边改边看。

![](img/3dfd86c4fb4b330e8544cacdb424e7d9.png)

# 小程序全流程实战：从代码到上架

先梳理一下开发者工具里几个常用入口：

- 模拟器的显示与隐藏，就在入口处一键切换。
- 编译时允许指定一个页面加载；如果不指定，编译完成之后默认停留在首页，还得手动去跳转，比较麻烦。

![](img/ea77cd2a152f1f51202014f97a27f3f5.png)

- 控制台里能查看日志、页面结构、网络请求，一应俱全。
- 模拟器还能切换不同机型，方便做适配测试。

![](img/4e8720c515f297ffd4fbdff409883ca8.png)

## 真机实测环节

功能开发完毕，不能只在模拟器里自嗨，必须上真机验证，使用真机调试功能。

![](img/a6b9e6c1c2f1d53914ed0f0918328af3.png)

![](img/113eaf7a1ebaf8b80f2d8d4f343972a5.png)

## 内测版发布

开发到这一步，核心功能基本就绪。

可以发布内测版，把全部功能逐一测试。

具体做法：打开开发者工具，点击右上角“上传”按钮。

![](img/df3c2fa29dbeb3b4a1575ee2eaabd245.png)

![](img/ed47418ed9dc2fec16f419a1ac674cb8.png)

内测版有权限门槛，只有授权过的账号可以进入，权限需在管理>成员管理里配置。

![](img/7adffa3ab2609fbbc9233d850e5f44c5.png)

测试通过后，就能送审啦！

# 六、上架前必做：认证与备案

在小程序正式对外发布之前，认证和备案这两道工序不能少。

- 通过🛰️认证，才能获得“被搜索”和“被分享”这两项能力。
- 办理备案是法律法规的强制要求，没有备案就无法上架。

## 🛰️认证（可选）

🛰️认证属于可选项。若不需要“被搜索”和“被分享”能力，可以跳过认证，发布不受影响。

认证费 30 元。

![](img/f0f97ffaf1e7b75f20f73301e6e389c4.png)

认证步骤如下：

![](img/a25d261014d974aebba5b1439a75d49b.png)

![](img/cd6fbd09b19a0db9d1677ea7c647381b.png)

整体操作不算复杂，根据要求填写好资料即可。稍后审核公司会来电核实，把问题如实说明就行。

## 小程序备案（必做）

### 🛰️平台备案

🛰️平台备案非常简单：登录后台，找到办理备案的页面，填写信息后提交。

![](img/bb6b48360c8187f414d503167b89813b.png)

填写资料时要仔细研读要求，否则容易被驳回。

两点需要特别留意：

1. 证件照片：图片必须清晰，不能有缺角，背景要统一。

2. 小程序名称：避开商标问题，建议先在互联网上搜索，也可以找 DeepSeek 帮忙起名。

资料提交之后，等待平台审查，可能会接到审核方人员来电核实资料，请务必接听。

有个真实案例：身份证照片裁剪过度，且名字不符合个人主体性质，结果被退回。

![](img/b89b141fc354eaee6713dedd68334bca.png)

按审核方人员要求修改完成后，重新提交就行。

> 注意：小程序名称修改通过之后，再提交新的备案申请。

### 工信部 ICP 备案

> 未完成工信部 ICP 备案，对小程序先发布没有影响，但会对访问量做限制。

🛰️平台备案审查通过之后，会接到通知和短信。

![](img/0f88836e8831122ae6ddf0deb1dc971d.png)

![](img/603c4f33628511da43961701305c87da.png)

按照短信里的要求，前往工信部平台做核验，要留意时限只有 24 小时。

![](img/abe91479650735021638e4b7d589bc5e.png)

> 工信部备案周期较长，需要 1 - 20 天。如果想尽快上线，务必提前办理备案。

![](img/1a453274acac3a02c675e5d51910455a.png)

只要🛰️平台备案过了，即便管局审查尚未结束，也是可以发布小程序的，在发布的时候会收到关于备案的提醒。

![](img/6e93832f1b504271ce399322277c80e9.png)

管局备案完成之后，会接到 12381 发来的短信。

![](img/16674f0129cf84cf96a9065ef2725abe.png)

## 提交审核

在管理>版本管理里送审。

![](img/cb0463bef08d7d2ccc09becabd838f0e.png)

如果审核没过，通知中心会显示反馈意见。

![](img/f29d69669752ae81c6192d995ad79ca8.png)

![](img/741023760377aa018764002655f24dff.png)

以往的驳回大多跟用户隐私条款有关。

可参考开发者平台的“常见拒绝情景”页面。

![](img/03790239eecb803237fa8d8fe010d24b.png)

## 正式发布

审查完成之后，点上架按钮即可发布。

注意：没有备案就无法上架。备案包括🛰️平台备案和管局备案，🛰️平台备案后也能先发布，但会对访问量做限制。

![](img/92b87e86ff7fc323f8b89e4cdc8e9f51.png)

无需灰度测试，直接面向全量用户发布。

![](img/08aaf22362391afefae6e617ba5b20fc.png)

上线之后呈现的效果

![](img/f16c215e0e77313f3864148142640b75.png)

# 七、顺手加个：小程序官网搭建

小程序上线后，配个官网更专业。

## 用扣子空间生成站点

扣子空间的建站能力最近升级了，正好拿来实践。

![](img/34cf10d0953443744f89a3a243f80f98.png)

操作起来并不复杂。

准备好以下素材：

素材齐全后，发送给扣子空间，让它基于这些材料生成官方站点。

生成效果如下：

![](img/adb4bea1981ec20493cd277550e5f078.png)

![](img/08faf28354b457a8f3dca3f985976412.png)

![](img/bfd8f5630ac3a1886581b4056c45816c.png)

> 实际使用后发现，扣子空间建站能力明显增强，可以上传参考材料以及图片。

> 不过偶尔会出现卡顿，反复提示“发现些问题正在修复”。

## 站点免费上线

官网是静态页面，支持零成本部署到阿里云 OSS。部署步骤可以参考我之前写的一篇免费部署教程。

![](img/994aa6a1b84becbffe1ebff45bee26d4.png)

# 八、用 AI 开发小程序的心得

## 不要只用一种 AI

碰到同一类问题，可以咨询好几个 AI，把答案对比后取最优，或者把多段回答拼合，再由人工修饰。

比如在分析需求的环节，我同时用了 DeepSeek、Kimi 和 Claude 等模型。

## 报错不用慌，交给 AI

出现报错时不要紧张，先把错误日志拷贝下来，发给 AI 让它分析。像 Claude 这样的编程助手甚至能直接修复问题。

比如调试环节，安卓机上点会员卡片会连续跳了两次，都进入编辑页。我把问题交给 AI 分析，查明是自定义的事件，还有原生事件重复绑定，造成了两次触发。

## 不要全盘信任 AI，要学会看官方资料

AI 同样可能犯错，查阅官方资料就能纠正 AI 的回答。可以把官方资料交给 AI 作为依据。

倘若你本人都不清楚该如何阅读资料，又如何明白该提供什么内容给 AI 呢？（当然也可以让 AI 帮忙）

## 备案要提前办理，避免耽误上架

记得提前办理小程序备案。🛰️平台备案比较快，不过管局审查很慢，运气欠佳可能需要等待 20 天。

# 总结

这个项目做下来，最深的感受是 AI 写代码效率非常高，开发效率非常高。

随着 AI 技术的演进，核心不再是写代码本身，而是捕捉好创意、好需求的能力。能够从身边发现问题，发掘市场上的实际需求，才是关键。

AI 协助开发前景广阔～

也要感谢赚钱、要感谢龙哥，以及各位圈友，咱们在 AI 这条路上继续往前闯！

我叫向善（AIGC），下次再见～

> 若本文对你有用，您的点赞是我创作最大的动力。

> 欢迎在评论区交流！
