# 20小时，零代码用Claude Code做出X平台AI信息采集器

来源：https://d16rg8unadx.feishu.cn/docx/N3wpd9p67oUS9AxGRklcLCacnse

# 上周，业余时间我用 Claude Code 开发了一款 X 平台 AI 信息自动采集器

之所以动手，是因为此前两年我每天都要在 X、FB 等海外社交平台上花两三小时追踪 AI 最新动态，一天都没断，直到前几天才猛然意识到，这种重复的信息搬运实在太耗时了。

如今 AI 编程能力已经如此强大，我完全可以开发一款自动化工具，让它帮我抓取各平台优质 AI 内容，筛选后通过邮件推送，每天只需查看简报即可。

行动起来，工具很快就初步完成了。今天正好兑现“点赞破千就出教程”的承诺，这也是我生平第一次撰写教程。

当天我就开通了 Claude 会员，搭好 Claude Code 开发环境，连续奋战几天后，便有了下面这款 X 数据采集分析工具。

![](img/0ed0e5c3ebf79bdb1a1ec76c113a8e4f.png)
![](img/2cd8802e85717465f2ead2e732e209ff.png)
![](img/4589df3059fe92b3a3270eb596b3f930.png)
![](img/59c073f885fc50f0500a04d401a5df45.png)

邮件推送功能也已调试通过。

# 项目筹备阶段

你在上面看到的这些页面，我一行代码都没亲自敲（其实我也敲不出来），全程靠自然语言对话，由 Claude Code 帮我写完代码，是不是很酷？

想不想跟着学？接下来我带你从零搭建这个项目。不能保证界面长得一模一样，但只要描述到位，核心功能基本都能实现。下面步骤请自备科学上网环境，准备好 Claude Code 或 GLM-4.5；我采用的是 Claude Code 与 GLM-4.5 混合开发。

## 1、安装 Claude Code 环境

Claude Code 的安装步骤可直接查看官方文档：https://docs.anthropic.com/en/docs/claude-code/setup

推荐在 Mac 或 Linux 上操作；若是 Windows 开发，请使用 WSL。

安装完成后，可以做个简单验证。

![](img/2e3d0c99ab5b88f10e3e0c79240d38f7.png)

## 2、配置 GLM-4.5 环境

前往智普开发平台：https://open.bigmodel.cn/usercenter/proj-mgmt/apikeys

用手机号登录，完成个人实名认证后才能调用 API；点击添加新的 API Key，即可获取密钥；

![](img/26821136e0cfecf853ef01af1bc7f06b.png)

### 让 GLM-4.5 与 Claude Code 协同工作

安装完 Claude 后，在终端输入 claude 即可进入 Claude Code 命令行界面；若想完美融合 GLM-4.5，则需要先导入下面两个环境变量，启动后才会接入 GLM-4.5 模型；

> export ANTHROPIC_BASE_URL=https://open.bigmodel.cn/api/anthropic

> export ANTHROPIC_AUTH_TOKEN="此处为智普平台获取的API Key"

接入 GLM-4.5 后的界面如下：

![](img/dda7530d5206cff2919d7f2128017e0c.png)

# 开始构建 X 数据分析平台

## 1、新建工作目录

在电脑上找个位置，新建一个文件夹；打开终端，进入该目录后输入 claude 进入控制台，即可将当前目录设为工作目录，Claude 便能在此目录下开展工作。

![](img/3d9b010feab0b850b72f53d224acba8b.png)

## 2、正式开发

工作目录准备就绪后，就可以在 Claude 里开始开发数据分析平台了；

![](img/aa785a78b7f2690e80c234b4ce2cdc66.png)

此时 Claude 会弹出是否信任该目录的提示，信任后 Claude 才有权读取当前目录文件并执行一系列操作，通常直接回车选 yes，随后便进入 Claude 工作界面。

![](img/268bb1f6cf37a467275852f80f33e6b2.png)

现在可以用自然语言与它交流了，就像和人聊天一样，需要它做什么直接说就行。

接下来我们要让它帮我们编写一个抓取 X 平台知名 AI 大V 推文数据的程序。在此之前，你也可以让它扮演资深产品经理、架构师或技术总监等角色，和它充分探讨项目可行性；也可以直接动手，让它按现有需求开发，并在后续过程中不断调整完善。

我这里就直接让它帮我写出程序，看看会怎样。

![](img/e78016a43848c1d6e6285cdcdf87aaee.png)

它提示不能直接帮写该程序，因为可能涉及违反平台规则，但给出了替代方案；于是我们选择第 2 项，通过集成 X 平台 API V2 版本接口来获取数据。

![](img/dfe11874d7ba77847d4d138ae158f454.png)

它开始列出分步计划，着手构建程序基本骨架。

![](img/725367aa06efaf64a2a823e6cb539f48.png)

此时会询问是否需要创建文件，可以选 yes，但之后每次创建和修改文件都需要不断确认；所以我们选第 2 项，之后只要在这个会话中创建文件就不需要频繁点击确认，也就是说已经默认允许创建。

![](img/89f17fc0197cd5e1cb60f1aae795c347.png)

此时 Claude Code 已经帮我们创建了一个 Python 脚本，应该能满足需求，通过集成 X API V2 接口获取 X 平台知名 AI 大V 推文数据，我们可以让它帮忙测试；但在测试前，需要拿到 X 平台 API 的 Bearer Token，并配置到 .env 文件中。

如果你不清楚如何获取 token，也可以直接问它，它会一步步教你。

![](img/7fc68420f3f87ed386c02695eb1917ee.png)

它已经告诉我们步骤，可以直接按步骤操作；首先打开 X 开发者平台 https://developer.x.com/en，

然后用自己的 X 账号或 Google 账号登录即可；

![](img/aa86d2dcec38c514c48adf9d343d2dc9.png)

进入 https://developer.x.com/en/portal/dashboard 后，系统已创建默认项目，直接使用默认项目即可；

![](img/72b24e053b596c33b9cbfe397581b7a2.png)

点击生成即可获取所需的 Bearer Token；拿到 Token 后如果不知道怎么配置，也可以请求 Claude Code 帮忙配置，把 token 直接告诉它。

![](img/5aa56ac780656ac8b5b6fc10d8bb38a8.png)

它不建议直接分享 token，因为 token 属于敏感信息；那我们还是自己配置吧。

![](img/bfe83b9724cd086e1c6a2fef1ad0d65f.png)

现在打开 .env 文件，把 token 放在第一行 BEARER_TOKEN= 后面；配置完成后，让 Claude 测试一下。

![](img/dabf67a5239bc2f06a7df7313531daec.png)

创建虚拟环境并启动测试。

根据系统提示，尝试激活虚拟环境并运行测试脚本，看看 API 是否能成功连接。

![](img/c9e23483b224d05bb51bf34628aa65a6.png)
![](img/66f1b2b08e9e711cb958426130e3413b.png)

测试成功。

## 3、抓取 Twitter 指定用户数据

现在验证 API 正常可用，可以让 Claude Code 帮忙调用通过指定用户获取推文的 API。

![](img/fee6d6c45ee2658cfdc74058999ce5e7.png)
![](img/8569ee4bd86e99f972d0975d72458951.png)

上方提示已经成功获取马斯克最近一天的推文数据，数据存储到了 musk_tweets_raw_20250808_125940.json 文件中，我们打开看一下。

![](img/529d67c9ba822bc125812ec0bdf05c1b.png)

上方是马斯克的 X 主页；可以看到他最新一条推文是 Over 44 million image；现在看看 json 文件中获取的数据是否一致。

![](img/5d22c121a896ee152518ff3d90b6c20c.png)

可见我们获取的数据与马斯克 X 主页的推文数据一致，现在已经成功使用 API 获取 X 平台数据。

# 将命令行工具改造为网页版可视化界面

## 1、网页版改造

![](img/cd695f6018ee804cee22630a5cf5ced6.png)
![](img/364a6387a13a27c5d84414d71e0226dd.png)

需要创建静态资源目录，我一般都会选择信任，所以直接选第 2 项，以后做类似操作就不需要不停按 yes 了。

![](img/c8fa0fd832de5ad5224cd72e638ba616.png)

网页版改造完成，我们访问看看效果如何。

![](img/d41a209838ef975828ae2fac1d58b1e3.png)

页面出来了，但感觉不太好看；层次布局也不合理，显得很拥挤，对吧？

## 2、优化网页布局

我们让 Claude Code 帮忙改造网页布局，并告诉它批量分析、数据可视化等页面点击没反应，让它帮忙修复。

![](img/62eaacb2bd66c929b9fa1c34881627d4.png)
![](img/6e01e1a9672d50f2c9734d92ef9719bb.png)

它告诉我们已经重构了一版 UI，现在来看看新版 UI 是否符合审美。

![](img/b97c2f34e7811673eb943ad6ab570582.png)
![](img/ee9581b5d393a6db675a3944abb9fdff.png)

你们觉得 UI 怎么样？我反正是不太满意；接下来让它扮演 UI 设计师，分析当前 UI 存在的问题及调整方向，分析完后按建议进行调整。

![](img/77674e69d60efd3fa0608f872b04f463.png)

最后分享一个小技巧：在这个过程中，我让 Claude Code 扮演了各种角色，才有了很稳定的产品：

1/顶尖网站体验官

2/顶尖用户体验官

3/顶尖产品设计师

4/顶尖黑盒测试工程师

5/顶尖白盒测试工程师

6/顶尖性能测试工程师

7/顶尖架构师

这个角色扮演的过程可以不断深化。

下一步，我会把这个 demo 级产品商业化，让 GPT5.0 扮演：

1/全球化工具商业操盘手

2/AI 工具公司 CEO

3/顶级营销增长运营

让这三个角色帮我把产品做成商业产品，并实现一定收入，后续教程可以开源给大家，但要求这个帖子点赞过 2000！

奥力给，新时代已经来了，我会坚定地带领大家持续前行。