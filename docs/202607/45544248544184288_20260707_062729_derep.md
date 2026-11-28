# 十人宁波聚：Codex 从零到产品





我是XXX。2026 年 7 月 5 日，宁波，十个人的小聚如期开场。周一放出的消息，到周四名额就全满了——这类局真得早点下手；后面还有几位想挤进来，可惜场地实在装不下。

![](img/edb5d679e6c7e1a666a28d206daddf63.png)

借 Codex 去落地属于自己的东西——这个时代，每个人都能是产品，而 OPC 要做的，就是把它真正做出来。

早先的线下场聊 Hermes，只讲到内容自动化这一层（而内容自动化本身，就已经算一个产品）。

过去验证、打磨一个产品，要砸进去大量人力；到了互联网时代，这条路径被彻底改写了。

人人都能当产品经理：普通人怎么把经验沉淀成产品。停在“想”的阶段，收获的只有一堆难题；动手了，才有答案。

产品可以挂在网上，也可以摆在现实里；无论哪一种，都是做出来的。

它可以是软件，也可以和软件毫无关系。

可以是某个工具，也可以是一整套服务。

可以是一门课，也可以只是一张表。

可以是一个知识库，也可以是一套咨询流程。

可以是一件实物，也可以是一份解决方案。

一个模板算产品，一份清单算产品，一次咨询算产品，一个训练营算产品，一条工作流算产品，一段自动化脚本同样算产品。

第一版不必漂亮，但一定要真。

## 一）Windows 端安装

![](img/e8a089a7ffc5ebe234593c4604c2e475.png)

1. 国内网络环境下装 Codex，走 Microsoft Store 最省事。

![](img/29a048ccb25c8f1bca876256e06035a7.png)

2. 打开 Microsoft Store。

![](img/24c13d1e6eb663f69657b1af924065b5.png)

3. 搜索框敲 Codex，点安装。

![](img/ca6c0af0b754a0cdb7a5ea3190dee4b7.png)

4. 装完直接启动。

![](img/af7e496db32e4aa004a8b0832e42421d.png)

5. 手上已有 ChatGPT 账号且完成认证的，直接用。

![](img/57d2403087ee71d2f8aebce6f28a4270.png)

6. 页面会跳到网页端，挑一个账号，或者登自己的号。

![](img/40cb74e8352ff0c9d433ff467ee21b5f.png)

授权结束会自动回到客户端；如果卡在手机号验证，就转国内中转方案（[Codex 配置模型](https://bi5l3h8j7vi.feishu.cn/docx/Aqi3ddwGhoPMhcxwFiGcFtlln6d#share-C3WVd8gkpoi2NUxje1xcQEfanLg)）。

![](img/5b2b49b5a94a833dc253950da98c6732.png)

# 二、给 Codex 接上模型

### 一）注册账号

先去 [https://www.deepseek.com/](https://www.deepseek.com/) 的 API 页面把账号开出来。

进来第一件事是充值，位置在钱包管理里。

![](img/53bcf63f3f3a0c4a0c2a57aaa52c2d92.png)

点确认。

![](img/31dd778424f361237ceed263bb82252d.png)

### 二）填 API key

1. 菜单栏进令牌管理，选添加令牌。

![](img/c4ea100b3d7778d576cc87df54f180ce.png)

2. 填写令牌详情。

![](img/105497ec21e43019525e0e42c374fcc6.png)

3. 下载我们给的 CodexPlusPlus.exe，用它绕过登录，双击运行。

![](img/1ba23000b989c40e27740d77b4ff0c73.png)

4. 下一步。

![](img/12fb97dbc1ec35a94c1eebc95a84cfd2.png)

5. 点安装。

![](img/cb5216dfbc1d2c91e4ca6fa017e0f50d.png)

6. 点完成。

![](img/c514316f3ce73f82dd2986d6626acb37.png)

7. 在菜单栏检索 codex++，双击启动。

![](img/3cd2d413629e7231b4d135007388b41b.png)

8. 同样在菜单栏检索 codex++，双击启动。

![](img/c29d21142a2af502f88d86c1ca7f1bbc.png)

9. 填写基础信息：接入模式选“纯API”，Base URL 填 https://api.deepseek.com，Key 用刚复制的那串。

![](img/32d3cd9dcdfeb1eb61778156e3f80bd8.png)

10. 把 API key 粘贴进去。

![](img/c60feec7245ca9bf551584fc39203d52.png)

11. 模式选 Chat Completions。

![](img/874ab42caa139f88c219ec078996e198.png)

12. 保存。

![](img/5574d79c780e0ef0860fd5bc4ce2c678.png)

13. 重启 Codex。

![](img/1abda27b8412cbaf8f19144c493437fd.png)

14. 这样就可以进 Codex 界面了。

![](img/19c38752bb0a97c509a85f51295fae21.png)

# 三、把 Obsidian 和 Codex 打通

### 一）先装 Obsidian

#### 3.1.1 取得安装包

![](img/746795c02fbabf9f264d5cdfabfde049.png)

#### 3.1.2 安装步骤

双击 Obsidian-1.12.7.exe，安装时选“为所有用户安装”。

![](img/1d6c0982f5070f6bcd251ec2fd4f9380.png)

安装目录随便挑一个，然后点安装。

![](img/afde9f4a43bc0b2af697e8592c30166c.png)

装完运行 Obsidian。

![](img/31e8491d199e719bfad4e9976f1d2fee.png)

#### 3.1.3 建知识库

首次打开会看到那个界面，点“新建仓库”（Obsidian 的仓库，本质就是电脑上的一个文件夹）。

![](img/df3e9bd207d5d467ec23095958aff274.png)

仓库名自己起，比如“我的知识库”；存放位置没有硬性要求，比如丢到 D 盘的 obsidian 目录。

![](img/3f3f3b74c4d498751c434a5bcc2dc284.png)

建完进去，界面大致四块：左边导航菜单栏，接着是列出仓库全部文件的文件列表区，中间是打开文件的编辑区，左下角是仓库设置入口。

![](img/29f9300a8cfe24633ae46efb00cf2aa1.png)

### 二）让 Obsidian 连上 Codex

#### 3.2.1 关掉安全模式

Obsidian 的插件有两类：官方团队维护的[开源社区插件](https://obsidian.md/zh/help/plugins#%E5%85%B6%E4%BB%96%E6%8F%92%E4%BB%B6)，以及第三方做的。要连 Hermes，得靠第三方插件。

进仓库设置页，找到第三方插件，把安全模式切成关闭。

![](img/f3d3a059574212da896bafb328014e49.png)![](img/ec54bf561b4bfc17aae953cbde29fe6d.png)

#### 3.2.2 装 claudian 插件

安全模式关掉后，点下面的【打开插件文件夹】。

![](img/c06d1ea67154cb5b37a29ea3847bf285.png)

点进去就是插件目录，默认是空的。

![](img/52e39445a3372367ccffd13b3b1cc38d.png)

#### 3.2.3 拿到 claudian 插件

下载 [claudian.zip](http://claudian.zip)，解压到上一步打开的插件文件夹里。

![](img/9a0bc235542a2d20ba050bb7d46438d5.png)

回到 Obsidian，点重新加载插件，列表里就能看到 Claudian，点启用。

![](img/d604f8f34e201335d1222b16431f217c.png)

要是刷新后没出现，检查目录层级是不是多套了一层。正确的样子是：plugins -> claudian -> 插件具体文件。

![](img/3b633d2d95d651cc10a95577b897e54e.png)

#### 3.2.4 配置 claudian 插件

启用之后点选项按钮，进插件配置页。

![](img/4902b2628eebcadbeb8511c12d4b9ceb.png)

先把语言切成中文。

![](img/de8b6d01c937d12a81e7ec2c648b6584.png)

再切到 Codex 标签，把 Codex 启用。

![](img/8c5d42bbb42d9f7def787fcadf25393e.png)

接着配置 Codex 聊天。

![](img/55528a303edfb16a892dc96aa4db357a.png)

# 四、Codex 入门认知

刚进去界面长这样，先花一分钟认区域：

1、插件配置与基础对话区
2、文件管理区（也就是项目）
3、Codex 的基础设置
4、对话展示区

## 4.1 基础聊天

![](img/9f8bf4a681a4d37dcbacc4d83f52ba6e.png)

1. 新建一个快速对话。

![](img/77ccb23b6fa5c02eabc0b0ca856bfa9b.png)

2. 一个项目对应一个完整文件夹，选不选都行；不选项目，聊天记录就落在安装目录的

![](img/ae8cb9b9fbcf2b44c7984f50a06dd15d.png)

/文档/Codex 下面。Agent 干活必须有落点，落点一定是文件夹。

![](img/f69a222f07191f8c1a580bbb494bdcb8.png)

## 4.2 插件

插件里装的其实就是常说的 skill，也是 Codex 变强的关键。

注意一点：用 API 登录的话，插件和自动化都打不开，只有正常账号登录才可用。

### 4.2.1 办公系列

办公这一套（PPT、Word、Excel），把下面三个插件加上就够了。

![](img/6967eaa74fe6388c360df0ba2d739948.png)

装完用 @ 把对应插件调出来。

![](img/757b19841d7be448ea2ac9e009c78c5e.png)

### 4.2.2 浏览器自动化

Playwright 和 Chrome 装上，直接调用。

![](img/b524ab9f8751a7bf4e92d1a9902ec5b1.png)

### 4.2.3 视频生成

1. 口播视频这块自带三个插件。HeyGen 是生成口播视频的，需要走 API，属于付费项。

2. HyperFrames By HeyGen 用代码出片，素材可以自己传，让它帮你剪并加字幕。

3. Remotion 3D 卡片动画，这次重点讲 Remotion，用代码产出动画视频。

![](img/5a3d8d95154040445a102bf302aea0ee.png)

## 4.3 自动化

1、所谓自动化，就是把一条跑通的流程固化成定时任务。

![](img/3b31b50647a92bc50284f8c5c0a534b1.png)

2、直接在对话里创建即可。

![](img/54a545ddfd2b56a9aee0ee1b8e36c703.png)

## 4.3 设置

1、用第三方 API 登录后，设置页只有下面这些信息，使用量和邀请好友都看不到。

![](img/c8241d5f05d9d5d3e1caa92db2a49ab4.png)

2、正常 GPT 登录能看到剩余使用量、邀请好友、重置使用等。

![](img/7ae470584aa670ea537f86307bb9b875.png)

配置项大致四块：

1、常规设置
2、已安装的插件
3、开发设置
4、归档设置（聊天完成）

![](img/4e9f33583255cd7936b565bd44eb09db.png)

### 4.3.1、常规设置（把语言设成中文）

进常规设置，第一件事是把语言改成中文；若本来就是跟随系统且已是中文，那就不必动。

![](img/08f1bc801956eadec2318dc15aacb023.png)

# 五、Codex Skill

想把智能体用到位，Skill 这一环绕不过去。

需要某个功能、又不确定生态里有没有现成 Skill 时，有这么几个去处：

##### **1. find-skills**

find-skills 本身也是个 Skill，装上之后 Codex 就能帮你搜整个 Skill 生态。

skills find pptx # 找 PPT 相关的 Skill
skills find knowledge # 找知识管理相关的
skills add anthropics/skills@pptx # 安装指定的那个 Skill
skills check # 查看已装 Skill 有没有更新

##### **2. [skills.sh](http://skills.sh) 市场**

[skills.sh](http://skills.sh) 是 Skills 生态的官方市场，已发布的 Skill 都能翻到，安装量、文档、示例一并可见，还能按场景检索。

![](img/7e8a2c4cbd6024d6ea9c2f5d7ec18f5b.png)

##### **3. GitHub 精选列表**

1. [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) — 社区整理的 Skill 合集
2. [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) — 更偏集成场景的清单

##### 4. 国内腾讯的

[https://www.skillhub.cn/](https://www.skillhub.cn/)

这些属于预习材料，所以我没有逐条展开，只快速带了一遍：组局比较多，来的人基本都装好了 Codex，再加上时间有限，我干脆直接讲怎么降本增效。

# 六、Skill 到底解决什么

先想增效这一层。同一件事重复做了很多遍，就先把它固化成一个 Skill；等到 Skill 撑不住需求了，再做一个能让 AI 调用的小软件系统。

做 Skill 的时机，是自己先把 0 到 1 跑通，之后再跟 AI 说要把它做成 Skill，然后拿着这个 Skill 反复打磨，最后长成产品。

![](img/04b20ae51f972658c6e540b345007ee5.png)

# 七、软件产品怎么做出来

顺序大致是：需求拆解、技术功能拆分、UI 设计、数据流向、数据表设计、后端逻辑处理、验证测试用例。

前三步多跟 AI 聊，聊到差不多，就让它产出一份“开发指导文档”。拿这份文档去 ChatGPT 官网生成 UI 图，最后把 UI 图喂回 Codex 做开发——图片生成的 token 就这么省下来了。

真正棘手的从来不是代码，而是需求拆得准不准，以及做到中途才发现 AI 的文档不规范、数据流被理解偏了。

这次到场 9 位小伙伴，开场是自我介绍环节，8 位依次发言。

**渲文**

1. 加入赚钱社群满一年，本科是土木工程，暂时不打算把 AI 塞进本职工作。
2. 变现路子还没摸准，眼下正和赚钱清风一起琢磨 AI 加国学玄学的出海方向。
3. 他抛出的想法是做国际医疗项目：手里握着佛医类特殊医疗资源，客户锁定中东富豪。
4. 难在门槛高、潜在风险不少，此前想用跨境电商直播做中间服务，一直没推动起来。
5. 资源方面，他认识做医疗器械认证的沈博士，对方目前在做健康领域的投资相关业务。

**难得不糊涂**

1. 身份是浙江金华的实体工厂老板。
2. 学 AI 的诉求很具体：做几个工厂能用的小工具，把运营和人员管理的效率提上去。

**应的AI学习规划**

1. 本职做项目申报、体系辅导、知名商标品牌评价辅导这类咨询。
2. 学 AI 一半用于给现有咨询提效，一半用来找能落地的副业切口。

**满金金的AI学习计划**

1. 加入赚钱社群接近一年，AI 这块还是新手。

# AI 变现实操：Codex 从装到用

2. 学习目标：这轮学习不打算停在“听过”的层面，目标很直接——让 AI 变成能持续带来现金流的家伙。我报了 11 月的行动营，切入口挑得很小：先拿 PPT 类的小内容练手，攒住第一波正反馈，再把火力集中到👸号变现打法的拆解上。

**黄云辉：AI 与自有业务的化学反应**

1. 个人背景：他的主业是汽车零配件，副业是自助洗车，这门小生意已经守了三年，运营上的坑基本踩了个遍。

2. AI 学习收获：他很早就琢磨过 AI 与自助洗车的结合，还动手做过小程序。掌握 AI 编程之后，缺什么工具就自己造，比如写了段程序让手机与电脑打通，翻页笔就此下岗。

3. 参会目的：跑这一趟 Codex 线下交流，他想接着找 AI 与自己生意的交叉点。谁对自助洗车这门生意有兴趣，散场后找他聊，经验他愿意分享。

**上海玄学项目交流**

1. 过往经历：他此前去过一趟上海，看过国学玄学方向的项目，直观感受是这个赛道自带一层神秘色彩。

2. 对接确认：他核对过，渲文与赚钱清风在推的，正是上海这条线的 AI + 国学玄学出海项目，这个思路他投了赞成票。

最后也要谢谢赚钱这个场子。龙哥把它搭起来，我才有机会跟各行各业的人碰想法。AI 时代真正卡住人的从来不是技术门槛，而是认知差；而认知这东西，最快的升级方式就是走出去，跟不同的人聊。

### 飞书文档：Codex 从入门到精通

一、Codex 安装

一）Windows 安装

国内网络环境下，把 Codex 装上最省事的路子就是 Microsoft Store。打开商店，搜 Codex，点安装，装完直接启动。

手上已有 ChatGPT 账号并且过了认证，那就直接登录用。页面会跳到网页端，挑账号或者登自己的号。授权走完自动回到你的界面；碰上要手机号验证的情况，走国内中转，接着做 Codex 的模型配置。

二）mac 安装

Mac 用户照官方流程走一遍就行。

二、Codex 配置模型

一）账号注册

打开 https://www.deepseek.com/ 注册 API 账号。进去先别急着用，到钱包管理里充一笔，点确认。

二）配置 API key

菜单栏里找到令牌管理，添加一枚令牌，把详情填清楚。

接着把我们备好的 CodexPlusPlus.exe 拉下来，它的作用是跳过登录这一环。双击运行，一路下一步、安装、完成。

然后在菜单栏搜 codex++，双击启动。基础信息这样填：接入模式挑“纯API”，Base URL 写 https://api.deepseek.com，Key 把刚复制的粘进去，模式选 Chat Completions。

保存，重启 Codex，界面就露面了。

三、Obsidian 配置 Codex

一）Obsidian 安装

3.1.1 下载安装包

先把 Obsidian 的安装包拉到本地。

3.1.2 安装步骤

双击 Obsidian-1.12.7.exe，安装范围选“为所有用户”。目录随便搁，硬盘哪个位置都行，然后开装。装完启动 Obsidian。

3.1.3 创建知识库

第一次打开会看到引导界面，点新建仓库——所谓仓库，本质就是电脑里某个文件夹。

名字自定，比如“我的知识库”；位置也不挑，D 盘建个 obsidian 目录即可。

仓库建好走进去，界面分四块：最左边一列是导航菜单栏，紧挨着的是当前仓库文件清单，中间那块用来编辑，左下角藏着仓库设置。

二）Obsidian 安装连接 Codex

3.2.1 关闭安全模式

Obsidian 的扩展分两类：官方团队维护的开源社区作品，以及第三方做的。要接 Hermes，得靠第三方那类。

去仓库设置里翻到第三方插件，把安全模式关掉。

3.2.2 安装 claudian 插件

安全模式一关，下面的【打开插件文件夹】就能点了，进去便是插件目录，新装的环境里通常空着。

3.2.3 下载 claudian 插件

把 claudian.zip 下下来，解压进刚打开的那个目录。

回到 Obsidian，点重新加载插件，列表里会冒出 Claudian，启用它。

要是刷新完没瞧见，八成是目录套多了一层。标准结构是 plugins -> claudian -> 插件具体文件。

3.2.4 配置 claudian 插件

启用之后点选项按钮进配置页。先把界面语言切成中文，再切到 Codex 标签，把 Codex 启用，聊天部分一并配好。

四、Codex 基础知识

进来之后界面长这样，先花一分钟认区域：

1、插件配置和基础对话区

2、文件管理区域（项目）

3、codex 的基础设置

4、对话显示区

4.1 基础聊天

新建一段快速对话试试。项目对应的就是一个完整文件夹，选也行、不选也行；不选的话，聊天记录会落到 /文档/Codex 下面。记住一点：Agent 干活，产物一定落在文件夹里。

4.2 插件

插件里的 skill 是 Codex 能力升级的关键。留意：API 登录状态下插件与自动化都点不开，得用正常登录的账号。

4.2.1 办公系列

办公场景把 PPT、World、excel 这三个装上就够了，装好后用 @ 把对应插件调出来。

4.2.2 浏览器自动化

Playwright 与 Chrome 装上，直接喊它干活。

4.2.3 视频生成

Codex 自带三个视频插件。HeyGen 做口播视频，走 API，收费。HyperFrames By HeyGen 用代码出片，也能自己传素材让它剪、让它上字幕。Remotion 3D 卡片动画是这次的主角，靠代码产出动画视频。

4.3 自动化

所谓自动化，就是把跑通了的流程固化成定时任务，聊天里说一句就能建起来。

4.3 设置

第三方 API 登录进来，设置里信息很有限，用量和邀请好友都瞧不见。正常 GPT 登录则能看到剩余额度、邀请好友、重置使用这些。配置分四块：常规设置、已装的插件、开发设置、归档设计（聊天完成）。

4.3.1、常规设置（设置中文）

常规设置里第一件事是把语言改成中文；跟随系统已经是中文，那就不用动。

五、Codex Skill

想把智能体用出效果，Skill 这一关绕不过去。下面这些和飞书、👸号强相关。

| Skill | 干什么 | 什么时候用 |
|---|---|---|
| lark-doc | 把飞书文档读进来，提炼要点 | 飞书 SOP 沉进知识库 |
| lark-base | 读写飞书多维表格 | 选题池、资产表往飞书录 |
| wechat-mp-writer | 👸号文章从写到发一条龙 | 第五节发布环节 |
| wechat-topic-intelligence | 盯👸号热点，自动产出选题池 | 每日选题自动化 |
| knowledge-pipeline | 飞书、👸号、网页全链路采集进 Obsidian | 知识库批量归档 |
| find-skills | 找并装合适的 Skill | 拿不定用哪个时，先问它 |

2、怎么找到合适的 Skill

功能需求冒出来了，却不确定有没有现成 Skill，几个地方可以翻：

1. find-skills + npx skills CLI

find-skills 本身就是 Skill，装上以后 Codex 就能替你搜生态。终端里直接敲也行：

skills find pptx              # 搜 PPT 方向
skills find knowledge         # 搜知识管理方向
skills add anthropics/skills@pptx  # 装指定的那一个
skills check                  # 看已装的有没有新版

2. skills.sh 市场

Skills 生态的官方集市，已发布的都能翻，安装量、文档、示例一目了然，还支持按场景筛。

3. ClawHub

clawhub.ai/skills 由社区维护，收录了不少社区作品，按功能归类，找非官方的专业场景 Skill 格外顺手。

4. GitHub 精选列表

travisvn/awesome-claude-skills — 社区人工挑出来的合集

ComposioHQ/awesome-claude-skills — 偏集成场景的清单

5. 腾讯的

https://www.skillhub.cn/