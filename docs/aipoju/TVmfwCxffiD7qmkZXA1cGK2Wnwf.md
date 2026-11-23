# 用 Claude Code + Kimi 2 开发的小商铺会员管理微信小程序，上线了！（全流程复盘）

> 来源：[https://y1wlzvhuwaa.feishu.cn/docx/FtjpdtHmDoXoG5xbwq6cvwUinSc](https://y1wlzvhuwaa.feishu.cn/docx/FtjpdtHmDoXoG5xbwq6cvwUinSc)

大家好，我是向善AIGC。

今天，向大家汇报下最近 3 周的学习成果，向善用 Claude Code + Kimi 2 API 开发了一款针对线下小商家的会员管理小程序，现在已经正式上线。

这篇文章是全流程复盘，内容比较详细，从一个想法出发，需求分析、原型设计、技术选型、开发环境搭建、小程序注册、功能开发、测试发布、认证和备案、审核上架、官网开发&部署等各个流程。内容较干，读起来可能会比较枯燥。

> 向善的能力有限，无法避免不会出错，如有错误还请批评指正！

先看下效果：

![](img/2f65c21ba64cbfb2c1ab0874c91ae368.png)

![](img/3b632568311b5a34ed52637f15d4de2b.png)

![](img/231c48185cae8f3f1c0bd3ebdb9815a3.png)

> 8月4日更新：备案共计耗时（12天），一定记得提前备案，避免耽误发布。

# 缘起——灵感来源

为什么开发一款针对商家用户的会员管理小程序呢？

主要两方面原因：

第一个原因：解决亲戚家超市会员管理痛点。

向善有个亲戚是开小超市的（社区超市，小门市部那种），他们知道我是做软件开发，问我能不能做一个管理会员套餐的软件，最好能在手机上操作，因为忙起来没时间用电脑。

**主要需求**：记录会员次卡，每次消费减一次，不需要具有支付功能，只用于记录。

给我举了个例子：有顾客买 10元一桶矿泉水，办理套餐 100 块钱 10 桶送 1 桶。有什么工具可以记录客户次卡的数量，每次消费方便减次数，不用每次从泛黄的笔记本中扒拉。

网上调研确实有很多软件能满足需求，奈何价格太贵，小本生意成本太高。

和他们进一步沟通后，我决定自己开发一个！！！

第二个原因：通过项目实践，学习 AI 编程。

个人对 AI 编程很感兴趣，也尝试了很多 AI 编程工具，前段时间用 Coze 空间开发的 ”初中数学知识点“ 网站的复盘贴还获得了星球精华。

最近 Claude Code 也比较火，所以想尝试下通过它是否能完成一款产品的开发。

一直苦于没有啥灵感，不知道开发什么软件。这不来了个需求，所以就付诸行动了！

下面开始正文！

首先，我们梳理下需求，具体需要实现哪些核心功能。

# 一、需求梳理

## 需求收集

核心需求：通过手机端方便的记录会员次卡消费数量，进行核销。

没啥思路，基于这个需求，让 DeepSeek 帮我进行了分析。

```
我需要开发一款针对于线下小商铺会员次卡管理的微信小程序，核心需求：通过手机端方便的记录会员次卡消费数量，进行核销。不需要支持支付功能，仅用户记录。

请帮我记录上述背景分析小程序的核心功能？
```

这是 DeepSeek 的推理过程，完全符合我的预期定位。

![](img/a5ac70891618fe5930227b052768de07.png)

## 核心需求

还是借助 DeepSeek 分析，给出的结果如下：

![](img/f87ce6f079682252ff081805849d3bf4.png)

在此基础上，做了简单调整最终决定实现如下核心需求。

```
**核心目标**： 快速、便捷、准确地记录会员次卡消费次数，完成核销。
核心功能模块：
1. 会员管理：会员添加、会员列表、会员详情、会员搜索。
2. 次卡管理：次卡类型定义、次卡发放、次卡列表
3. 次卡核销：快捷核销入口、会员定位（会员列表、手机号搜索）、选择次卡、确认核销。

极简操作流程：手机号 -&gt; 选择卡 -&gt; 确认。

核心功能集聚焦于“记录”和“核销”两个核心动作，力求操作简单、响应快速、数据清晰可靠，完全满足小商铺线下会员次卡管理的核心诉求。
```

## 技术选型

+   前端：小程序原生（JavaScript、WXSS、WXML） + WeUI组件库

+   后端：云函数、云存储、云数据库

作为一次尝试性的项目，没有引入其他的前端框架，感觉原生会更好些。另外，为了加快开发速度，引入 WeUI 组件库。

后端接口直接采用的小程序云开发：

+   一方面：开发简单，开发期间免费，免去购买服务器的成本，这一点很赞。

+   另一方面：云服务器需要自己维护，难度会增加很多。

# 二、准备开发环境

工欲善其事必先利其器，我们先搭建基础的开发环境！

本节记录开发环境的配置，Node.js 环境、IDE 选择、Git和Claude Code 安装，Kimi2 API KEY 注册申请等。

如果已经配置可以跳过。

## Node.js 环境配置

### 单版本

如果只需要一个 Node.js 直接从官网下载最新的 长期支持 LTS 版本安装即可。

下载地址：https://nodejs.org/zh-cn/download

> 选择需要的版本 ——> 系统（Window/Mac) ——> 下载安装程序

![](img/284af7994dd54cc20015cbc01f8ebcd1.png)

下载后执行，按默认步骤安装就行。

验证安装是否成功，打开终端 powershell 输入 node -v 。

![](img/00a9f5845c9fabe753b46c5a92740878.png)

### 多版本

有时不同的项目依赖不同 Node.js 版本，如果每次切换项目都重新安装，那也太费事了。

所以，我们需要一个可以管理 Node.js 版本的工具——NVM ，Node.js 版本管理工具。

如果你是 Mac ，从这个仓库地址：https://github.com/nvm-sh/nvm 可以找到安装教程。

这里以 Window 为例，下载安装包 https://github.com/coreybutler/nvm-windows/releases 。

![](img/0d1fcbbd070df07c04cefe43097f3ffd.png)

下载完成后，执行安装。

安装过程要注意安装到哪个目录下，需要将 NVM 命令路径配置到环境变量中。

例如：我的安装目录 D:\APP\nvm，添加到环境变量中：

![](img/6b5d9bef0b48b3b5312dc5feb9eddc81.png)

然后通过 nvm 安装 Node.js ，只需终端输入：

```
# 安装
nvm install 22.17.0
# 查看已安装的 node 版本
nvm list 
# 切换版本
nvm use 22.17.0
```

## Kimi 2  API Key 申请

登录 Kimi 开放平台 https://platform.moonshot.cn/

### 账号充值

进入充值界面，充值 50 元。只有充值后才能解锁用量限制。

> 免费版的并发数为 1 ，Claude Code 调用时会报错。

![](img/de41b6dfcb9c5d8e2c66c268d5080db6.png)

![](img/f631a8d173eea9e3c856c23f1e9ac3a0.png)

### 创建 API Key

在 API Key 管理界面创建 Key。

> 这里需要注意的点，创建后记得把 Key 复制下来，因为只显示一次。

![](img/ea5c0c183ad06b37f265373041321162.png)

## IDE 编辑器

Claude Code  目前支持两种类型的 IDE：

+   VSCode 系列：VSCode、Cursor、Windsurf 都可以。

+   JetBrains IDEs: PyCharm、WebStorm、IntelliJ 等。

根据个人习惯，选择一个顺手的编辑器。

### Cursor

下载地址：https://cursor.com/cn/home

![](img/8cb8d535649f7ae41af97353377a31d4.png)

向善使用的是 Cursor，接下来从市场安装 Claude Code 插件，重启 IDE。

![](img/d7cc45251b619fe5a99306a203f322c1.png)

安装完成后，打开某个文件，在右上角出现下面按钮。

![](img/4e77381a9a7bf68071df1b2a5a2a4739.png)

### 微信开发工具

需要安装微信开发工具，后面调试、上传小程序、管理云函数都需要它。

下载地址：https://developers.weixin.qq.com/miniprogram/dev/devtools/stable.html

![](img/9ac0f49e815ece398a7532da008b81b1.png)

下载后安装就行，没啥难度。找个空间大的盘安装，尽量不要安装在 C 盘。

![](img/a4abb19bcd41f00540ae0846cb2546e7.png)

## Git 版本管理工具

1.  由于使用 Claude Code 时，会提醒缺少 CLAUDE_CODE_GIT_BASH_PATH 配置，所以需要安装 Git 工具。

1.  另外，可以在 Github 上创建个仓库，用 Git 把项目代码提交到仓库中，这样就不怕代码丢失了。

官网下载地址： https://git-scm.com/downloads

![](img/8f72094869098c5db4d8837a0a29cf13.png)

安装完成后，将 Git 命令配置 PATH 变量中：

![](img/a05dbc9f2b0682a622501efc9e31193b.png)

验证安装是否成功！

```
git --version 
```

![](img/236fb549c78317e0a5aa1c83a1cedded.png)

> Git 官网有一些学习资料，不用担心是中文的：

1.  Git 备忘录 https://training.github.com/downloads/zh_CN/github-git-cheat-sheet/

1.  Git Book: https://git-scm.com/book/zh/v2 目录如下：

![](img/60d32fed09c518d94f81abb3f43e8f51.png)

![](img/60326a0c18ef712b562d04347705b4f5.png)

![](img/a958d9cf1b7160d825e608943e5516fd.png)

![](img/32a5e2e0270bc4557ebc88bc2c623ad1.png)

## Claude Code 安装

Github 地址：https://github.com/anthropics/claude-code

Anthropic 官网地址：https://docs.anthropic.com/zh-CN/docs/claude-code/overview

从 1.0.51 之后，Claude Code 支持原生 Windows 系统，只需执行下面命令即可。

```
npm install -g @anthropic-ai/claude-code
# 验证
claude -v # 1.0.57 (Claude Code)
```

## API KEY配置到环境变量

接下来将上面申请的 API Key 配置到环境变量中，我们需要配置三个变量：

1.  ANTHROPIC_AUTH_TOKEN，调用大模型的 KEY，这里就是 Kimi2 API Key。

1.  ANTHROPIC_BASE_URL: 大模型服务地址，https://api.moonshot.cn/anthropic

1.  CLAUDE_CODE_GIT_BASH_PATH：Git 版本管理工具 bash.exe 路径。例如：C:\Program Files\Git\bin\bash.exe

![](img/b295d5754504fbf08f4754ecbbe9f31c.png)

配置完成后，从 Cursor 中打开 Claude Code 界面是这样的。

![](img/908e9a0bb547aac4b72930578f693986.png)

至此，开发环境已经准备好了！

# 三、微信小程序注册

## 微信小程序类型

如何选择小程序类型呢？

个人类型和企业类型，其他类型不在讨论范围内。

![](img/d5e5c587077571ad961bce060bdce023.png)

1.  个人类型：不能进行商业性质，仅支持个人兴趣、工具类开发。后期变现只能开通流量主。禁用微信支付、虚拟交易、获取手机号等接口。

1.  企业类型：个体工商户和公司企业。个体户相对简单：营业执照、身份证、银行账户。公司企业相对复杂些：营业执照、法人身份证、对公账号、ICP备案等。个体户最多支持注册 5 个小程序。

1.  关于认证：个人类型认证费 30 元；企业类型认证费 300元/年。如果认证不通过，费用不退。

> 选择建议：

1.  个人开发着：适用于非营利性工具、学习项目，成本低功能受限。

1.  个体工商户：适合小规模商业，注册简单支持基础交易功能。

1.  公司企业：适用于徐品牌背书、全功能营销或大规模运营的项目，但成本较高。

> 注意：个人主体无法直接升级为企业主体，若后期商业化，需要重新注册企业小程序并迁移数据。

## 五分钟注册流程

以个人小程序为例，小程序注册流程。

官方注册地址：https://mp.weixin.qq.com/cgi-bin/registermidpage?action=index&weblogo=1&lang=zh_CN

![](img/1d69b279543cd043f90ebf36a6e0e50e.png)

1.  填写基本信息，填写的邮箱信息不能在微信公众平台或个人微信绑定过。

> 推荐注册 2925 无限邮箱：https://www.2925.com/

> “一邮多用“，无限注册并管理子邮箱。例如：向善的主邮箱是 lee19920124@2925.com ，子邮箱可以在”lee19920124"后面加任意后缀，字母、数字或下划线。如：lee19920124_wechat@2925.com 。直接向子邮箱账号发邮件即可，无需重复注册。

1.  选择注册类，这里选择个人小程序，填写基本信息。最后用微信扫码，绑定管理员身份。

![](img/ddb841e3fc1f5591a3ffe4bbdcd0fe40.png)

![](img/233aeebfa637b1da4f813d9f9d6f1569.png)

1.  填写主体信息后，提交。需要注意：

1.  一个身份证可以注册 5 个小程序

1.  一个手机号可以绑定 5 个小程序

![](img/e5a19a68ebebc699cb1f0c643be795d8.png)

1.  注册完成，会自动登录小程序管理控制台。接下来可以进行一些基本信息设置。

![](img/ca49b7000cb87ae8bb033ebc35520532.png)

> 小程序名称、头像、简介可以用微信的，后期大概率还会改。类目需要注意，个人小程序有限制。

> 本项目选择的工具类：记账、备忘录。

## 获取 AppID

在管理菜单>开发管理中，可以查看小程序ID，后面我们需要在“微信开发工具”中填写它。

![](img/fe453190a18c15d32b658ffd7b4fbb6e.png)

> 注：微信认证、小程序备案，请看后面的“审核上架”部分。

# 四、界面&云函数开发

## 初始化项目

打开“微信开发工具”，然后扫码登录。需要用有开发权限的微信号登录，直接使用注册小程序的微信登录就行。其他微信号需要在小程序管理控制台添加为开发者。

![](img/2a462e2c2eb1a09993f526170407abcb.png)

登录后点 + 号，创建项目。

![](img/1d9aa9522ae081c2bda794c6b1728155.png)

+   项目名称，建议命名格式：字母、数字、下划线。项目目录，避免放在 C 盘。

+   AppID：参考上面注册小程序流程部分。

+   后端服务：需要选择微信云开发。首次开通有一个月的免费体验。

+   选择云开发基础模板，点击“创建”。

创建完成后，项目目录结构如下：

![](img/bc1a7d156e9d044f5874661573dfecac.png)

以上是通过“微信开发工具”创建的小程序项目，也可以直接使用 Claude Code 初始化项目。通过修改 project.config.json 配置云函数、小程序项目路径。

```
  &quot;miniprogramRoot&quot;: &quot;miniprogram/&quot;,
  &quot;cloudfunctionRoot&quot;: &quot;cloudfunctions/&quot;,
```

## 核心功能设计

从需求分析部分得知，我们的小程序核心功能有：

1.  次卡管理

1.  会员管理

1.  次卡核销

接下来我们设计小程序的核心功能业务逻辑，还是借助 AI 工具实现功能，这里还是使用 DeepSeek。

参考 DeepSeek 的功能设计，人工润色后最终得到了以下功能、业务逻辑：

### A. 次卡管理

+   次卡类型定义：创建不同的次卡套餐。

+   必填项：次卡名称（瑜伽10次卡、理发10次卡）、包含的总次数

+   选填项：有效期（为空，表示永久有效）、适用项目、备注等。

+   次卡发放：知识库用户发放特定类型的次卡。选择会员->选择次卡类型->确认发放。

+   次卡列表：用于次卡管理。

### B. 会员管理

+   会员注册/添加： 店员或店主可以手动添加会员信息。

+   必填项： 会员姓名、手机号码（作为唯一标识或登录账号）。

+   选填项： 备注信息（如常用项目、加入日期等）。

+   会员列表： 展示所有会员的基本信息（姓名、手机号）。

+   会员详情： 点击会员进入详情页，查看该会员名下拥有的所有次卡及其状态。

+   会员搜索： 通过姓名或手机号快速查找会员（核销高频操作的关键！）。

### C. 次卡核销

+   快速核销入口： 小程序首页或显眼位置提供“核销”按钮。

+   会员定位方式：

+   手机号搜索： 输入会员手机号后几位或全号，快速找到会员（最常用方式）。

+   会员列表选择： 在会员列表中找到并点击会员。

+   选择次卡： 定位到会员后，展示其名下所有可用（剩余次数>0且未过期）的次卡。店员选择本次要核销的次卡。

+   确认核销：

+   显示本次核销信息：会员姓名、次卡名称、核销前剩余次数。

+   点击“确认核销”按钮。

+   核心动作： 该次卡的剩余次数 自动减1。

+   成功提示： 明确提示“核销成功！剩余次数：X次”。

+   核销记录： 自动生成一条核销记录（关联会员、次卡、操作店员、时间）。

## 构建大致的 UI 图

使用 Claude Code 构建参考 UI 图，将上面的核心功能复制到 核心功能.md 文件夹中，原型图 Prompt在球友分享的基础上进行简单修改。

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

告诉 Claude Code ：

```
根据 @merchant-miniprogram\docs\核心功能.md 文件，使用 @merchant-miniprogram\docs\原型图Prompt.md 提示词完成任务。保存到 prototype 文件夹中。
```

![](img/443cd7ad4ee01ce5d71ca6e4e1c1a3b6.png)

![](img/17966e3a63d723c197391a20487149f2.png)

![](img/3799448d1d266f985a01ed914f2dfc3d.png)

经过漫长的等待，终于完成了参考 UI 图的绘制。效果如下：

![](img/9d7f8923a12ca98ef542327e230709bd.png)

![](img/02fe8fd88948ba22fbc89fe00dfa7cf9.png)

上面的 Kimi2 生成的 UI 效果图还不错，有很大的参考价值。

> 生成的效果图不满意，可以告诉 Claude Code 调整。很少能一次输出满意的效果，向善在实际开发中也调整了很多次，上面仅是参考示例。

在开发之前，还需要开通云开发环境。

## 云开发控制台

云开发控制台，可以用来数据统计、监控状态、管理数据库集合、管理和调试云函数。

在开发工具的工具栏，点击

![](img/dd9e52baad3ecf96b0512eaf1bc72863.png)

会进入云开发控制台。

### 云开发控制台

![](img/8f74281efeff13f8c4ef2ea47f01407c.png)

+   数据库管理：创建集合、添加、修改等。

![](img/46b5e37f343451b9ba11a5a6f8c38e8d.png)

+   云函数管理：本地测试、云测试、版本配置等。

![](img/9329bb1bd422af5171cb85f46a4812de.png)

### 环境 ID 配置

从云开发控制台获取环境 ID，然后配置到 app.js 文件中。

![](img/2696422136363774a1936b98b0b74990.png)

![](img/1959e16639fbd7cc115e9b44bc8c537b.png)

### 绑定云环境

右键绑定云环境后，然后可以上传部署云函数。

![](img/a66d467a050dce8402572c5a40a6b137.png)

![](img/1915583c0e62a37bab95ab0b05fba262.png)

## 小程序界面开发

### 页面结构搭建

Claude Code 提示词语句，例如：

```
根据 `核心功能.md` 文件，创建小程序页面结构，参考 `prototype/index.html` UI 图。
```

Claude Code 会参考 UI 图和功能文档。

我没有过多的描述让 Claude Code 先发挥，后面在优化。如果有想法，可以加一些限制，但是测试发现不是很理想，没有按照想法实现，索性让自由发挥。

以下是实际效果：

![](img/cba4eea2668e6cfbe0aa277a950f4896.png)

![](img/a8bb2a9848fee58835fe631e05bf8ab3.png)

![](img/32ae821ae222f7c9cbe575f0c82bcdca.png)

### 开发对应界面

+   我的界面

这个界面提供账号设置、预设卡片的功能。

其中账号管理，提供了设置名称、手机号、地址等。但是由于审核不通过被移除了仅保留Logo设置。

预设卡片：

+   卡片列表：添加、编辑入口、支持启用暂停。

+   添加和新增表单：自定义Modal框实现。

> 注意：Claude Code 创建的不符合预期，提出具体要求让他重试。

> 完成一个功能可以通过  /clear 指令，清空上下文在开始下一个功能开发。

![](img/d99a632fda9523bdf22bfdf9d875becf.png)

![](img/0f2470505337dcd2e40bb0bcbc653ab4.png)

![](img/9ce50750e8944e3d7cc83cf77db3d725.png)

+   会员管理

核心功能：业务逻辑，一名会员可以绑定多张会员卡。

1.  注册会员时，可以选择预设卡，也可以自定义开卡。

1.  编辑会员，支持添加和删除会员卡。

> 对于重复使用的元素，例如：会员列表中的会员元素。可以让 Claude Code 封装为组件，方便后续使用。

> 优点：保证不同位置的样式统一、需要修改时只需修改一处。

![](img/bf2ac28e0265d72c8eb75dbc04b0ebc0.png)

![](img/1247e3d7ab1a083787171ab45abdb4b5.png)

![](img/41774111202cc4644274884a6f851486.png)

+   首页

首页基础的数据统计、最近的操作活动。

快捷操作入口：卡片核销，会员管理、卡片预设、账号设置。

卡片核销界面：支持名称和手机号搜索，支持模糊搜索，简化操作。

![](img/48146f997e8158e7c1c2eda2ef597ef3.png)

![](img/bc62eee5866b483a1dca866cb3c60e03.png)

![](img/e3d0d799825e2adfe77cde6774311fb2.png)

### 页面开发心得

1.  多次使用的元素可以封装为通用组件，例如：会员元素。

![](img/87382ac4f47b110a9b2ada9a2ce57d19.png)

![](img/10ea3ed5277c98d0076bf71c953d5ac6.png)

1.  通用的函数也可以封装为通用函数，例如：日期处理&格式化。

![](img/739096a62088b302cefd7409f3b499dd.png)

## 云函数开发

有 Claude Code 协助，云函数开发还是很简单的，向善所有的云函数没有写一行代码，都是通过 AI 实现的。

上面界面开发完，告诉 Claude Code 实现云函数。不过在开发云函数前，最好完成下面几步。

### 统一集合结构

需要注意：定义集合，开发云函数前，让 Claude Code 生成对应集合结构，存放到文件夹中 /docs。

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

> 统一命名规则，后续随着集合增多大幅节省时间，避免在不同集合中同一字段名称不一致。云函数使用字段时也会方便很多。

### 规划云函数模块

建议提前对云函数进行规划。只需告诉 Claude Code 规划云函数即可。

例如：会员管理放在一个云函数中，通过 action 字段控制。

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

前期没有进行规划，云函数结构就很乱。例如：

![](img/e2e179e4044c133907f29ba9dbc3544a.png)

都是账号信息相关的云函数，分散在多个云函数中，很不方便管理。

### 手动创建集合

> 注意：云函数运行前需要手动在“云开发控制台” 创建集合。

例如，云函数中使用 members 集合，需要在数据库中手动创建集合。

```
 // 获取当前会员数量（不包括已删除的）
const memberCountResult = await db.collection(&#x27;members&#x27;)
  .where({
    merchant_id: merchantId,
    is_deleted: _.neq(true)
  })
  .count()
```

打开云开发控制台，点击“数据库”管理按钮。

![](img/9ec89ce2e6e9a73dc719dcdb8e7308c9.png)

### 云函数测试&发布

在云函数文件夹点击 “右键“ 选择 ”上传并部署“ 即可。在云开发控制台，云函数菜单中进行管理。

![](img/91b71610f57eaab2ec9c42b27e782cfb.png)

在这里可以对云函数进行测试，点击本地测试启动测试控制台。

![](img/76d97b28dc46886a086e098e4d9e39d0.png)

在测试控制台中可以添加断点，程序执行到这一步会暂停。

例如：

![](img/6b65ce7901da051a4bb63b74a822241f.png)

上面给 memberManagement 云函数添加断点，程序执行到断点位置暂停。

右侧可以看到当前位置，已执行后的变量值。对我们分析调试特别有用。

右侧上面，控制程序执行：

1.  继续执行：到下一个断点或者执行完毕。

1.  多步执行：不进入函数内部。

1.  三、四单步执行：正向、逆向。

# 五、小程序测试&发布

小程序正式发布前，需要进行充分的测试。模拟器、真机、体验版测试都需要。

向善遇到很多坑：

1.  模拟器界面排版错乱，真机无法复现。

1.  模拟器测试没问题，真机上事件不响应。

1.  同样是真机：安卓和iOS系统还是有差别，iOS 上正常安卓上界面无法滚动。

建议，在不同的设备上进行测试，能发现一些潜在的问题。

## 模拟器测试

直接在“微信开发工具”中打开模拟器测试，所见即所得，边修改边查看效果。

![](img/3dfd86c4fb4b330e8544cacdb424e7d9.png)

+   1.模拟器的入口，控制显示和隐藏模拟器。

+   2.编译模式，可以指定某个界面。如果不指定编译后会显示首页，还需要手动跳转比较麻烦。

![](img/ea77cd2a152f1f51202014f97a27f3f5.png)

+   3.控制台：log日志、页面结构、网络请求都可以在这里查看。

+   4.模拟器机型。

![](img/4e8720c515f297ffd4fbdff409883ca8.png)

## 真机测试

当我们功能开发完成时，需要在真机测试效果，需要通过真机调试实现。

支持：二维码真机调试、自动真机调试。

![](img/a6b9e6c1c2f1d53914ed0f0918328af3.png)

![](img/113eaf7a1ebaf8b80f2d8d4f343972a5.png)

## 体验版测试

到这一步，小程序所有功能基本上已经开发完成。

我们可以发布体验版，对所有功能进行统一测试。

点“开发工具”右上角的上传按钮。

![](img/df3c2fa29dbeb3b4a1575ee2eaabd245.png)

填写版本号和说明，上传到微信平台。

在管理>版本管理中，可以看到体验版小程序，管理员微信号扫码即可打开小程序。

![](img/ed47418ed9dc2fec16f419a1ac674cb8.png)

体验版小程序，需要具有权限的账号才能打开，权限配置在管理>成员管理中。

![](img/7adffa3ab2609fbbc9233d850e5f44c5.png)

测试完成，接下来就可以提交审核了！

# 六、小程序审核&上架

在正式上架前，我们还需要对小程序进行认证和备案操作。

+   微信认证：认证后，具有 “被搜索”和“被分享”能力

+   备案：法律法规的强烈要求，不备案无法上架。

## 微信认证（可选）

微信认证是可选的，如果不需要“被搜索”和“被分享”能力，可以不进行认证。不认证不影响小程序的发布。

认证费 30 元

![](img/f0f97ffaf1e7b75f20f73301e6e389c4.png)

认证流程如下：

![](img/a25d261014d974aebba5b1439a75d49b.png)

![](img/cd6fbd09b19a0db9d1677ea7c647381b.png)

认证过程还是比较简单的，按要求填写信息。后面会有审核公司给你打电话，问几个问题如实回答就行。

## 小程序备案（必须）

### 微信平台备案

小程序备案还是比较简单的，登录小程序管理后台找到备案入口填写信息即可。

![](img/bb6b48360c8187f414d503167b89813b.png)

填写备案信息，一定要仔细看要求不然会被驳回。

两个需要注意的地方：

1.  证件照片：图片必须清晰，不能缺角，照片背景一致。

1.  小程序名称：不能涉及商标，最好的网上搜搜。可以让 DeepSeek 起名。

提交后，等待平台审核即可。会有工作人员打电话向你确认信息，注意接听电话。

向善由于身份证照片裁切过渡，名称不符合个人性质，被驳回了。

![](img/b89b141fc354eaee6713dedd68334bca.png)

按照工作人员的要求修改后在提交即可。

> 注意：修改小程序名称通过后，再提交重新备案。

### **工信部 ICP 备案**

> 未完成工信部ICP备案不影响小程序上架，可以发布但是有访问人数限制。

小程序平台备案审核通过后，会收到如下通知和短信。

![](img/0f88836e8831122ae6ddf0deb1dc971d.png)

![](img/603c4f33628511da43961701305c87da.png)

按短信要求，前往工信部平台进行核验，注意时间限制 24 小时。

![](img/abe91479650735021638e4b7d589bc5e.png)

> 工信部备案时间 1 - 20 天，时间比较长。如果着急上线记得提前备案。

![](img/1a453274acac3a02c675e5d51910455a.png)

仅微信平台通过备案，管局审核中，是可以发布小程序的。发布时，会有备案提醒。

![](img/6e93832f1b504271ce399322277c80e9.png)

管局备案成功后，会收到 12381 的短信。

![](img/16674f0129cf84cf96a9065ef2725abe.png)

## 小程序审核

在管理>版本管理中提交审核。

![](img/cb0463bef08d7d2ccc09becabd838f0e.png)

如果未通过审核，在通知中心会收到反馈。

![](img/f29d69669752ae81c6192d995ad79ca8.png)

![](img/741023760377aa018764002655f24dff.png)

向善被驳回都是因为用户隐私条款的原因。

可以参考“常见拒绝情景”：developers.weixin.qq.com

![](img/03790239eecb803237fa8d8fe010d24b.png)

## 小程序上架

这一步比较简单，审核通过后，点击上架即可。

需要注意：只有备案后才能上架。备案分为微信平台备案和管局备案，微信平台备案后就可以发布，但是会被限制使用人数。

![](img/92b87e86ff7fc323f8b89e4cdc8e9f51.png)

不需要灰度测试，直接全量发布。

![](img/08aaf22362391afefae6e617ba5b20fc.png)

发布后的效果

![](img/f16c215e0e77313f3864148142640b75.png)

# 七、One more thing…

别着急，还没有结束。小程序上线了，没有官网怎么行呢？

## 扣子空间开发官网

最近，扣子空间网站开发功能更新了，正好测试下效果。

![](img/34cf10d0953443744f89a3a243f80f98.png)

实际操作下来，还是比较简单的。

准备材料：

+   小程序简介文本，使用上面 “核心功能.md” 修改而来。

+   小程序码：从微信公众平台可以下载。

+   开发者信息：公众号二维码、邮箱地址等。

+   界面截图：准备一些界面截图，嵌入到网站中。

材料准备好了，发给扣子空间，让他根据材料创建一个小程序官方网站。

```
帮我做一个微信小程序官网，小程序名称“卡栈轻记”，logo 是 “小程序logo.png”。
小程序信息在“功能简介.txt” 文件中，界面占位图可以使用 “default.png”。
1. 开发者：公众号：“@向善AIGC”，预留放置二维码的地方。
2. 页面布局，适配PC和移动端
```

最终效果图如下：

![](img/adb4bea1981ec20493cd277550e5f078.png)

![](img/08faf28354b457a8f3dca3f985976412.png)

![](img/bfd8f5630ac3a1886581b4056c45816c.png)

> 实际使用下来扣子空间网站开发能力提升了很多，现在支持上传参考文本和图片。

> 不过，有时还是会出现卡住，一直提醒“发现些问题正在修复”。

## 官网部署

官网是一个静态界面，可以免费部署到阿里云对象存储OSS。具体部署流程可以参考上一篇文章：

[零代码，免费部署，我是如何开发上线初中数学知识点网站的？](https://y1wlzvhuwaa.feishu.cn/wiki/Vi9dwAqWBiJw57k0jNFc6bRvnof?from=from_copylink)

> 网址就不放出来，里面有二维码，避免存在引流嫌疑。感兴趣的圈友可以在星球给我私信留言。

![](img/994aa6a1b84becbffe1ebff45bee26d4.png)

# 八、踩坑心得记录

## 不要局限于一种 AI 工具

同样的问题，让多个 AI 工具回答，选择你认为最好的那个，或者多个回答拼接到一起。人工润色最终结果。

例如：需求分析阶段，就使用了 DeepSeek、 Kimi、Claude 等。

## 遇到问题，不要怕，让 AI 帮你分析

遇到报错，不要害怕，先把错误信息复制下来，发给 AI 看看他怎么说。Claude Code 直接帮你解决。

例如：在调试阶段，安卓端，点击会员卡片会跳转两次到编辑页。直接告诉 Claude Code 分析发现是自定义事件和原始事件重复，导致触发两次。

## 不要完全信任 AI，学会查看官方文档

有时 AI 也会犯错，会查看文档就可以通过文档校正 AI。将文档发给 Claude Code 作为参考。

如果你自己不知道看文档，又怎么知道发什么给 AI 呢？（可以借助 AI 辅助）

## 提前小程序备案，避免延误上架时间

记得提前进行小程序备案，微信平台备案速度很快，但是管局审核速度很慢。运气不好可能需要 20 天。

# 总结

整个项目开发下来，切身体会到 AI 编程高效率，直线提升开发速度。

随着 AI 的进化，AI 编程最核心的已经不是编码本身，而是发现好想法、好需求的能力。能够发掘身边的问题，挖掘市场需求的能力。

AI 编程未来可期~

感谢破局、感谢洋哥、感谢圈友，让我们一起在 AI 的道路上继续破局！

我是向善AIGC，下次见~~~

> 如果对你有帮助，麻烦点个赞，你的认同是我创作的最大动力。

> 欢迎各位留言讨论！