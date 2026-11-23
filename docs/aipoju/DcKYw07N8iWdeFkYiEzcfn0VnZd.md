# AI 自动化与本地 Obsidian + llm wiki内容工厂  0-1 搭建

> 来源：[https://xiyangshiai.feishu.cn/docx/NWjRd89oIovz2jxwZ32cIsl0n0Y](https://xiyangshiai.feishu.cn/docx/NWjRd89oIovz2jxwZ32cIsl0n0Y)

![](img/f0d2969c976a0dba7219f4fb949abdcc.png)

**手册出品方：西羊石团队**

**出品时间：2026.05.01**

**注意⚠️：为方便大家复制提示词，本 SOP 暂未设置权限限制。未经团队书面授权，禁止用**于商业化传播、售卖或培训，违者将依法追责，目前仅限于 AI 破局俱乐部成员使用。

![](img/bb24e885fa78b5b89a67f2174563acaf.png)

> 这节课只解决一件事：把你的电脑搭成一个"AI 自动化工作台"。课程结束，你不只是会问 AI 问题，而是能让 Claude 读取本地资料、整理知识库、调用 Skill、做 PPT、分析数据、生成素材，并把重复流程沉淀成可复用的业务能力。

## 一、这节在讲什么

目前 AI 破局俱乐部里面很多人已经学会了怎么跟 AI 对话——问问题、写文章、分析资料、生成图片。

但大多数人走到这一步，还是会发现同样的问题：资料还是散的，流程还是要每次重来，AI 帮你生成的东西不知道放哪儿，下次想用还得重新找。

这节课要解决的就是这个问题。我们要把 Claude 从一个"聊天工具"变成能进入你电**脑、读取文件**、整理资料、按固定流程执行的"本地员工"。课程结束后，你应该拥有一个本地内容工厂——一套固定目录、一批可复用模板、一套能稳定运行的 Skill，让以后每次做内容不再从零开始。

课程整体分两半。这节课先把工厂建起来：

```
外部信息源（公众号 / 飞书 / RSS / 网页）
→ 爬取层：自动采集进入本地
→ 整理层：Claude Code（或者 Codex） 调用 Skill 提炼结构化知识
→ 形成选题池、知识卡片、PPT 大纲、项目资产
```

最终跟着实操，希望能真正把本地 obsidian 知识库搭建好，让人跟 AI 都能读懂，操作。

![](img/079621f468b41d5f554a9b3c490bb8e1.png)

下节课再用工厂去发内容、做流量、做变现。用一句话说：04 建工厂，05 用工厂发内容。

### 本节学习路线图

如果你是第一次搭这套系统，不需要一上来就理解所有工具。

更好的顺序是先知道信息从哪里来，再理解 Codex、Skills、Obsidian、LLM Wiki 各自负责什么；随后把电脑里的真实资料放进中文资料库，让 Obsidian 成为人看的总控台，让 LLM Wiki 成为 AI 读取的知识图谱。

最后再用固定脚本维护索引和反向链接，把每次输出的文章、课程、短视频和 SOP 回流到知识库里。

这份 SOP 的阅读方式可以概括为一句话：先建资料秩序，再建知识关系，最后建内容生产能力。

前半部分解决“资料怎么进来”，中间解决“资料放在哪里、AI 怎么读”，后半部分解决“如何持续输出并沉淀为 Skill”。

![](img/68b32e40b0157441911c34f35f20ee26.png)

资料散在下载目录、桌面、飞书、Obsidian、聊天记录和项目文件夹里，每次做内容都像重新开荒；AI 虽然能回答问题，但如果没有稳定的资料入口、上下文结构和回流机制，它很难长期替你积累。

这节课的主线可以压缩成一句话：先让资料有家，再让知识有关系，最后让输出有流程。资料有家，对应的是 AI内容工厂资料库 的中文目录；知识有关系，对应的是 Obsidian 总控台、LLM Wiki 的Source/Concept/Entity/Synthesis 图谱和双向链接；输出有流程，对应的是 Codex 调用 Skill，把文章、课程、PPT、短视频脚本和项目 SOP 做成可重复执行的生产线。

**核心链路****：**

```
外部信息源和本机文件
  ↓
AI内容工厂资料库：真实文件归档
  ↓
RAW 摄入批次：原素材、脱敏、提炼、证据记录
  ↓
LLM Wiki：Source / Concept / Entity / Synthesis 图谱
  ↓
Obsidian：人看的总控台、课程 SOP、复盘和导航
  ↓
Skills：把重复动作固化成岗位手册
  ↓
内容输出：公众号、课程、PPT、短视频、项目资料

```

如果学员只记住一个判断标准，就让他记住：文件移动完不等于知识管理完成，AI 生成一篇文章也不等于知识沉淀完成。

真正的闭环，是每份重要资料都能追溯来源、能进入图谱、能被下一次创作调用，最后还能把新的经验写回 Obsidian 和 Skill。

## 二、数据从哪里来：爬取层基础概念

**很多人搭工厂**时跳过了最关键的一步——数据怎么进来。内容工厂的第一层不是整理，而是采集。这一层做好了，后面的整理和输出才有原料。

### 一）Docker 容器：把github项目变成本地能力

Docker 是一个让你能把应用和它运行所需的环境打包在一起的工具，这样无论在谁的电脑或服务器上都能“一次打包，到处运行”，避免“环境不一样导致程序不能跑”的问题。

简单来说，它就是把程序装进一个轻量的“盒子”里，盒子里带齐运行条件。

软件安装网址：https://www.docker.com/get-started/

![](img/30215da61b5fb5f5f12c76fb18db856a.png)

安装后可以用codex安装构建或者部署项目，后续能在docker里面看到。

![](img/2c0de31f149b974a717da3fbc5c98ec4.png)

注意⚠️：如果docker镜像拉取比较慢，可以这样设置，加速整个过程。

![](img/171217e7ec4f6a578f191b7817686740.png)

```
{
  &quot;builder&quot;: {
    &quot;gc&quot;: {
      &quot;defaultKeepStorage&quot;: &quot;20GB&quot;,
      &quot;enabled&quot;: true
    }
  },
  &quot;experimental&quot;: false,
  &quot;registry-mirrors&quot;: [
    &quot;https://mirror.baidubce.com&quot;,
    &quot;https://docker.mirrors.ustc.edu.cn&quot;,
    &quot;https://registry.docker-cn.com&quot;,
    &quot;https://registry.aliyuncs.com&quot;
  ]
}
```

### 二）RSS：信息订阅的基础协议

RSS 是一个古老但极其实用的协议，让任何网站都可以把新内容推送给你，而不用你每天手动刷。大多数技术博客、海外媒体、GitHub Release 页面都支持 RSS。

RSS 的价值在于：你不再被平台算法决定看什么，而是自己订阅想关注的信息源，然后交给 Codex 筛选和整理。常见订阅工具有Folo、 Reeder（Mac/iOS）、FreshRSS（自部署，适合团队）、Inoreader（网页端）、RSSHub（谷歌插件）。

#### 1、WeWeRSS：把微信公众号变成 RSS

[微信公众号官方](https://github.com/cooderl/wewe-rss)不支持 RSS 订阅。WeWeRSS 通过微信读书账号，把公众号新文章转成标准 RSS 格式，解决了这个痛点。配置完成后，你就可以用任意 RSS 阅读器订阅公众号，再接入 Codex的选题整理流程，实现每日自动生成选题池。

**家****可以让 Codex 安装部署好**wewerss，去监控自己对标的AI 博主，目前虽然需要自己手动扫码登录微信读书账号，但是效果还是比较好的。（前提：本地要有docker）

> 示例：帮我本地部署 https://github.com/cooderl/wewe-rss.git 这个内容

> 等安装部署好之后

> 打开网址，这个网址是本地 3000端口 ，

> 要准备一些公众号账号，只需要一篇公众号文章，点击左上角【添加】即可

> 告诉AI，让他监控这里面的账号

![](img/01adfbe8f8e570c3f0b35b5ba4dd0306.png)

### 三）Tavily：专为 AI Agent 设计的搜索 API

普通搜索引擎是给人看的——结果里有广告、有噪音、需要人工判断。

[Tavily](https://tavily.com) 是专门为 AI Agent 设计的搜索接口，返回干净的结构化内容，可以直接喂给 Codex 处理。

典型用法：让 Codex每天用 Tavily 搜索"AI 行业最新动态"，结果直接整理成选题池，不需要你手动搜索复制。

![](img/0ac4768b6663f5b8f2fa32912360a750.png)

### 四）Firecrawl：把网页内容变成 AI 可读的结构

[很多网页内容没法直](https://github.com/mendableai/firecrawl)接给 AI 读——广告、导航栏、乱码会干扰理解。Firecrawl 专门解决这个问题，它抓取任意网页并转成干净的 Markdown，让 Claude 能高效处理网页内容。适合场景：批量抓取竞品文章、处理没有 RSS 的网站、采集特定专栏。

![](img/0a2c63d30e2587d933cd7e7d2b90d70f.png)

### 五）Obsidian Web Clipper：日常浏览时一键存档

Obsidian Web Clipper 是浏览器扩展（Chrome / Firefox 均支持），让你在浏览时看到好内容直接一键保存到 Obsidian，同时按预设模板自动整理格式、用 AI 提取关键信息。

这是日常信息采集最顺手的方式——不需要开终端、不需要写脚本，浏览器里点一下就进库。

![](img/9331279b10f99898301b9a33341a2f25.png)

### 六）飞书lark cli：把飞书文档拉进本地

飞书文档里存了大量 SOP 和课程资料，飞书 lark-cli 是命令行工具，能把飞书文档导出成本地 Markdown，让 Claude 稳定地离线处理：

```
feishu-docx export https://xxx.feishu.cn/wiki/xxx --output ./01_原始资料/飞书文档/
```

如果报权限错误，需要先在[飞书开放平台](https://open.feishu.cn/)创建应用并配置凭证：

```
feishu-docx config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET
```

注意：目前更方便的方式是跟 codex 或者是 claude code 说：帮我安装飞书 CLI：https://open.feishu.cn/document/no_class/mcp-archive/feishu-cli-installation-guide.md

我们只需要先登录我们的飞书个人账号，弹出对应网页后授权即可，后续 AI 就能非常方便的操作我们的飞书。

飞书 cli 官方说明文档：https://open.feishu.cn/document/mcp_open_tools/feishu-cli-let-ai-actually-do-your-work-in-feishu

### 七）三层管道：采集 → 整理 → 输出

把以上工具放在整体框架里理解：

```
爬取层（这节课）
  RSS/WeWeRSS/RSSHub     →  公众号和博客信息流
  Tavily                 →  AI Agent 可用的搜索结果
  Firecrawl              →  任意网页内容
  Obsidian Web Clipper   →  日常浏览随手存
  lark-cli               →  飞书文档本地化

整理层（这节课）
  Codex + Skills  →  提炼知识卡片、生成选题池、整理资产表

输出加工层（第 5 节）
  公众号文章 / 小红书 / 视频脚本 / 多平台发布
```

第四节只建前两层，第五节再接输出。先把工厂的原料和生产线搭好，才能谈发内容。

这张图把采集层放回完整链路里看：外部来源不是直接变成知识，而是先进入收件箱，再进入 AI内容工厂资料库，经过 Obsidian 的人工判断和 LLM Wiki 的图谱编译，最后才变成能被反复调用的知识。

![](img/29fbb21b4d221f8de32aa22c9ec6879d.png)

## 三、认识这套工具生态

采集工具之外，还需要理解整理层和管理层的工具分工：

| 工具 | 像什么 | 负责什么 |
| --- | --- | --- |
| Codex | 能进工作区的本地员工 | 读文件、整理资料、执行自动化、批量处理 |
| Skills | Agent 的岗位手册 | 让 Agent 按固定 SOP 稳定干活 |
| Obsidian | 本地知识仓库 | 长期存知识、素材、复盘、提炼结论 |
| Obsidian Web Clipper | 信息进库的入口 | 浏览时一键保存并结构化 |
| GitHub | 工具和版本来源地 | 找 Skill 模板、开源工具、管理版本 |
| 飞书 / lark-cli | 协作数据库 | 文档资料来源 + Agent 可读写的数据接口 |

### 一）Codex：能进工作区干活的 Agent

普通的 ChatGPT 更像一个顾问——你把内容粘贴给它，它给你一个答案。Codex 不一样，它能进入你的文件夹，读取本地文件、修改内容、运行脚本、调用 Skill，然后把结果写回你指定的位置。

官网地址：https://openai.com/codex/   常见案例：https://developers.openai.com/codex/use-cases

![](img/e25c240a4f8c96eac7101e70ba9b35c2.png)

> **给 Codex 的任务，要写成"**给一个真实员工的指令"，而不是聊天问题。 不要说"帮我整理一下资料"，要说"请读取这个文件夹里的 Markdown 文件，按主题、来源、核心观点整理成一张素材索引，输出到 02_知识卡片/素材索引.md，不要改动原始资料"。

补充：Codex不是传统的文件编辑工具，所以需要结合另一个工具去更好的编辑文档，建议大家多下载一个vscode（号称最强文本编辑器，谷歌研发的，生态完善）

网址：https://visualstudio.microsoft.com/downloads/

![](img/f7541aa5ec8279cb4e360558900c6bf0.png)

更多参考后续 Codex的系统使用

### 二）Skills：Agent 的岗位手册（来自 Anthropic）

Skills 是整个 Claude 生态里最值得深入理解的概念。Skill 就是你给 Agent 写的岗位手册——告诉它什么场景下用这个 Skill、需要什么输入、按什么步骤做、做到什么程度算合格。

**重要事实**：Skills 是由 Anthropic（Claude 的母公司）在 GitHub 上开源的，仓库地址是github.com/anthropics/skills。

#### 1、一个 Skill 文件夹里有什么？

很多人以为 Skill 就是一个提示词文件，其实不是。打开一个 Skill 文件夹，里面通常结构如下

```
skill-name/
├── SKILL.md              # 必须：skill 的入口文件
├── scripts/              # 可选：可执行脚本，比如 Python / Bash
├── references/           # 可选：详细参考资料、规范、API 文档、流程说明
├── assets/               # 可选：模板、图片、字体、示例素材等
└── examples/             # 可选：案例、输入输出样例、最佳实践
```

当前最值得了解的 Skill 分两类：

**Anthropi**c 官方 Skill（github.com/anthropics/skills ，质量有保障）

这里面就有很多处理 pdf、ppt、excel 的 skill，下载到本地后，解压安装包，给出文件绝对路径，让 AI 安装对应的 skill即可

| Skill | 做什么 |
| --- | --- |
| pptx | 生成标准 PowerPoint 文件，支持模板、样式、多页结构 |
| xlsx | 生成 Excel 表格，支持公式、多 Sheet、数据格式 |
| docx | 生成和编辑 Word 文档，支持标题层级、表格、样式 |
| pdf | 读取和处理 PDF 内容 |
| frontend-design | 前端 UI 设计，生成组件代码和样式规范 |
| canvas-design | 画布类设计（视觉稿、图表布局、演示设计） |
| brand-guidelines | 品牌规范文档生成和风格一致性检查 |
| theme-factory | 批量生成主题样式和配色方案 |
| doc-coauthoring | 多人协作文档编辑工作流支持 |
| webapp-testing | Web 应用自动化测试（Playwright 等） |
| skill-creator | **元 Skill**：把你的业务流程打包成新 Skill，最重要的一个 |
| internal-comms | 企业内部沟通文档和通知自动生成 |

![](img/5d956486e295e69f0c4a89e676bced92.png)

![](img/4ca689ac2866c5cda6e8e3b94d919930.png)

[skills-main.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QS6obxzLKoaU0Bxl1HecBIM7nyc)

内容工厂场景常用 Skill（社区 / 自定义）

| Skill | 做什么 | 什么时候用 |
| --- | --- | --- |
| lark-doc | 读取飞书文档，提炼内容 | 把飞书 SOP 沉淀进知识库 |
| lark-base | 读写飞书多维表格 | 选题池、资产表录入飞书 |
| wechat-mp-writer | 完整公众号文章写作和发布流程 | 第五节内容发布时用 |
| wechat-topic-intelligence | 监控公众号热点、生成选题池 | 每日选题自动化 |
| knowledge-pipeline | 全链路知识采集：从飞书/公众号/网页到 Obsidian | 批量归档整理知识库 |
| find-skills | 搜索和安装合适的 Skill | 不知道用什么 Skill 时先问它 |

#### 2、怎么找到合适的 Skill

发现需要某个功能、但不知道有没有现成 Skill 时，有几个渠道：

##### 1. find-skills + npx skills CLI

find-skills 本身也是一个 Skill，安装后 Claude 就能帮你搜索 Skill 生态。你也可以直接在终端用：

```
npx skills find pptx              # 搜索 PPT 相关 Skill
npx skills find knowledge         # 搜索知识管理相关
npx skills add anthropics/skills@pptx  # 安装指定 Skill
npx skills check                  # 检查已安装 Skill 的更新
```

##### **2. skills.sh 市场**

[skills.sh](https://skills.sh) 是 Skills 生态的官方市场，可以浏览所有已发布的 Skill，查看安装量、文档和示例，支持按场景搜索。

##### **3. ClawHub**

clawhub.ai/skills 是社区维护的 Skill 发现平台，收录了大量社区贡献 Skill，按功能分类，适合找非官方的专业场景 Skill。

##### **4. GitHub 精选列表**

+   travisvn/awesome-claude-skills — 社区精选 Skill 合集

+   ComposioHQ/awesome-claude-skills — 侧重集成场景的精选列表

##### **5.** **自己优化（重要）**

市面上非常多 skill，但真正适合你的还是需要你结合 skill-creator 这个 skill（无论是Anthropic的还是Codex里面内置的） 和你的工作流程优化迭代。

![](img/a9708389aac6d90e2f9254ddae787478.png)

使用也比较简单，在Codex中 使用 $skill 然后选择，即引用了该技能，核心是你业务的流程和对应的方案要最好先以文档的形式梳理好。

![](img/f6336564f888a1a56229f02a1717bc8c.png)

### 三）Obsidian：本地知识库，不是普通笔记本

#### 1、Obsidian核心内容

Obsidian 的价值不在于界面好看，而在于本地、纯 Markdown、可搜索、Codex 可直接读写。

有一个重要区别值得记住：聊天记录适合讨论，Obsidian 适合沉淀结论，构建文档之间的关系。

有价值的知识不应该埋在聊天框里，而是要整理进知识库，能被搜索、能被 Codex 下次再读取、能被你变成内容工厂，下次再用。

![](img/99856ea2e3ae0926025fc173a0ac057f.png)

#### 2、Obsidian同步插件

除了我们前面介绍的Obsidian Web Clipper，还有能够用get笔记或者是微信消息同步的方式。

##### 微信信息同步

微信服务号：笔记同步助手

输入信息obsidian，下载软件-配置 apikey 使用插件-转发给笔记同步助手-obsidian 点击左侧同步 即可

![](img/a1791cf6022084d05bef47ef217677cc.png)

![](img/86aac9c4331f33c51c576703e92eb0da.png)

[notehelper-2.10.7.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XkjbbpvaHo0ZY0xPCoacGpQZnih)

##### get 笔记同步

![](img/36b2b5fbae0dfec23c1565f1a642a9c0.png)

[obsidian-get-notes.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Htw5b35w6oEWWmx9bbrc1KOKnKd)

#### 3、LLM Wiki

有上面的内容还不够，Obsidian其实已经作为笔记工具很多年了，最近因为AI非常火，Obsidian已经不只是一个笔记工具，而是成为人跟AI协作永生的一个很好的大脑，而这之间需要更好的方式作为桥梁。

比较经典的就是OpenAI早期核心成员之一Andrej Karpathy分享的LLM Wiki核心思想：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

![](img/15a0caab759a89abdcdd370dface706b.png)

所以很多人基于这个思想去进一步开发了一些工具和软件，核心都是搭建好一个系统，方便AI检索理解和长期维护，我们本次用一个llm wiki软件和codex（整理原始资料，建立wiki文件索引，封装和使用skill和一些脚本，长期维护知识库），就能把这些复杂的理论具体实现好。

安装软件：https://github.com/nashsu/llm_wiki

llm_wiki 是用来构建知识图谱的工具，它不直接接管整个 Obsidian 仓库，也不负责保存所有原始文件。

更稳定的做法是让 LLM Wiki 使用独立项目目录 /Users/shitengda/Documents/Obsidian/knowledge-base，再通过脚本和 Obsidian 总控台把它与真实资料库连接起来。

如果是小白，可以先直接安装软件，熟悉它的 Knowledge、Files、Graph 和 Deep Research 视图。

![](img/945f2031c208e13d8219f79099bc000c.png)

![](img/7efef9e88c85da3b8427fdad9cd6d8c8.png)

![](img/7b8ba79a737174f442a19bb6e905f768.png)

[LLM.Wiki_0.4.9_aarch64.dmg](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MGjobpqUZoHxEmxNnBMcChBMngf)

![](img/4b901f105ead683ecebb4e894f63d26f.png)

[LLM.Wiki_0.4.9_x64-setup.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Wg9gbHV0soJTymxycRhcVUVznkd)

打开软件创建项目时，项目目录建议指向：

```
/Users/{你的设备名称}/Documents/Obsidian/knowledge-base
```

这个目录里会有 raw 和 wiki 两层。raw 保存证据和索引，wiki 保存真正进入知识图谱的知识页。Obsidian 主仓库仍然是人看的地方，LLM Wiki 项目则是 AI 编译上下文的地方，两者通过自动化脚本保持同步。

![](img/47008e215528e55d7e82e66cc5f1627e.png)

### 四）GitHub：工具和 Skill 的来源地

对不写代码的人来说，[GitHub](https://github.com) 的价值主要是两点：找到好用的开源工具，以及获取 Skill 模板。

**看到一个 G**itHub 项目**时，关注四个地方**就够了：READM**E（是干什么**的）、Releas**es（稳定版本入口）、Iss**ues（别人踩过的坑）、Star 数量和最近更新时间（项目是否还活跃）。

大家也可以用Codex开发项目，推送到github上去，私有仓库可以给自己或者团队使用，公开仓库则互联网所有人都能访问使用，比如我的 https://github.com/Standed/codex-history-share 这个项目，就是公开项目，能给大家解决Codex从ChatGPT账号使用到API使用切换后左侧聊天记录消失的情况。

![](img/4f7ce3b8438f008a6544ed7e72a390aa.png)

这是程序员用来代码项目管理的专业工具，以前主要需要用命令行或者是专门的编程工具操作，现在有Codex，使用也非常简单，安装好这个插件，授权好即可。

![](img/47e4b30b9d7b28683f27c585b40e2fbf.png)

![](img/1e1d05a9d43bc37f0989d92cf7e4e7a9.png)

当你让 Codex 批量处理文件时，一定要有回退能力。

基本原则：原始资料只读，AI 生成内容写到新文件，Skill 每次迭代都保留旧版本，批量操作前先备份，也就是最好先让Codex初始化当前github仓库，推送到github远程。

### 五）飞书接入：两种方式不一样，别混用

飞书跟 Claude 配合有**两种完全不同的接入方式**，本质差异很大，使用前一定要分清楚：

方式一：lark-cli / feishu-docx（模拟个人账号）

这类工具通过你的**飞书个人账号 Cookie** 来操作飞书，Agent 读写文档时用的是"你的身份"，就像你本人在飞书上操作一样。你有权限看的文档它就能读，你没有权限的它也读不了。

+   适合场景：读取你自己的飞书文档、SOP、课程资料，相当于让 Agent 替你打开飞书、复制文档内容

+   凭证来源：浏览器 F12 抓取 Cookie，有效期通常 1-7 天，过期需重新获取或者基于新建的cli应用

+   典型工具：feishu-docx（导出飞书文档为 Markdown）、lark-cli 个人模式

+   安全注意：Cookie 是个人身份凭证，不能提交到 Git 或写进代码里

```
feishu-docx export https://xxx.feishu.cn/wiki/xxx --output ./飞书文档/
```

方式二：飞书开放平台（AppID + AppSecret 应用机器人）

这是在[飞书开放平台](https://open.feishu.cn/) 开发者后台 创建一个**飞书应用/机器人**，获取 AppID 和 AppSecret，给这个机器人单独开通权限。机器人有自己独立的身份，它能访问的文档范围由权限配置决定，和你个人账号完全独立。

+   适合场景：团队自动化通知、批量写入多维表格、稳定的服务端集成；机器人可以 24 小时运行，不依赖个人登录状态

+   凭证来源：飞书开放平台后台生成，长期有效

+   典型用途：把选题池自动写入飞书多维表格（lark-base Skill）、往群里推送通知

+   配置方式：需要在文档/知识库里把机器人手动添加为成员，否则读不到内容

```
feishu-docx config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET
lark-cli config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET
```

![](img/195f1831fc4a76471198cc7f17f1e10a.png)

![](img/7790eb8d423ad35fab6ab4040103649c.png)

> **一句话区分**

> 读你自己的文档 → 用个人账号（lark-cli 个人模式）；

> 做团队自动化服务或写多维表格 → 用 AppID/AppSecret（应用机器人）。

> 两者权限体系独立，别混用。

## 四、搭建本地内容工厂

### 一）核心认知框架

工具认识清楚了，现在开始动手。在开始之前，先理解一个关键认知框架。

先看这张总图，再动手建目录。它把新版系统的三层分工讲清楚了：AI内容工厂资料库 放真实文件，Obsidian 做人工总控台，LLM Wiki 负责编译 AI 可读的知识图谱。三者不是互相替代，而是各司其职。

![](img/d5fb3d09d0011d5f8fe9cc1775185422.png)

#### 1、Karpathy 式 Agent 工程思维

先说**以前大多数人是怎么用 AI 的**：打开聊天窗口，把一篇文章粘贴进去，问"帮我整理一下"，AI 回答了，你复制出来，下次用的时候再去找当时的聊天记录。资料在聊天框里，AI 的回答也在聊天框里，每次任务结束聊天上下文就消失了。

这种方式有三个根本缺陷：

+   **无法积累**：每次都从零开始，AI 不记得上次你整理了什么

+   **无法检索**：好的内容埋在聊天历史里，下次想用找不到

+   **无法复用**：这次跑通了一个流程，下次还得重新解释一遍

Andrej Karpathy（前 OpenAI 核心成员、特斯拉 AI 负责人）在他的 Agentic Engineering 思考笔记里提出了一个核心视角的转变：把文件系统当作 Human-Agent 协作的核心媒介，而不是聊天窗口。

具体来说，这意味着：

**过去**：你 → 聊天框 → AI 回答 → 你复制出来（一次性，易丢失）

**最佳实践**：你通过**目录结构** + AGENTS.md 把意图传达给 Agent；Agent 通过读写文件把结果传回给你；所有内容都持久化在本地，下次 Agent 进来就能接着干。

文件是持久的，聊天记录不是。Agent 的记忆 = 文件系统。

Karpathy 强调，给 Agent 提供好的工作环境比给它更聪明的模型更重要。这个工作环境包括：

+   **工作区**：清楚的目录结构，每类文件有固定位置

+   **参考资料**：AGENTS.md 告诉 Agent 这个工作区的规则、禁区、输出标准

+   **权限边界**：哪些文件能读写，哪些绝对不能动，什么情况必须停下来问人

+   **操作手册**：Skills 里写好的标准流程，Agent 不用每次猜

+   **验收标准**：任务完成的具体标志是什么，不是"整理好了"，而是"02_知识卡片/素材索引.md 里有每篇文章的来源、主题、可复用场景"

另一个关键点是**上下文窗口管理**。Agent 一次能处理的信息有限，把所有东西都丢给它只会让它迷失。好的工厂设计让 Agent 每次只加载当前任务需要的那部分资料。这就是知识卡片要结构化、素材索引要细到字段级别的原因——方便 Agent 精准检索，不用每次加载整个仓库。

**落到本节课的操作意义**：

搭内容工厂不是建一个好看的文件夹，而是把你自己的工作意图"写进文件系统"。当你把目录规划好、把 AGENTS.md 写清楚、把知识卡片格式统一，你实际上是在给 Agent 建一个"可重复进入的工作环境"。这个环境越清晰，Agent 每次进来的工作质量就越稳定。

下面这张图可以帮助你把 Karpathy 式上下文工程理解成一个很具体的动作：不是把所有资料一次性丢给 AI，而是把散落文件编译成可调用的知识层，让 AI 每次进入工作区时都能拿到正确上下文。

![](img/a7a24ecb78f5607439a936a9d007c549.png)

### 二）核心操作步骤

在我们安装好了Codex、Obsidian、llm wiki那些软件环境后去进一步操作。

#### 1、建立目录结构

**我们采用****很****直接的做法：电脑里只保留两个真实**根目录，一个放原始资料，一个放知识系统。

原始资料统一进入 /Users/shitengda/Documents/AI内容工厂资料库。这里放的是你电脑里真实存在的文件，包含飞书导出的文档、课程资料、公众号素材、短视频素材、合同发票、项目资产、脚本和工具代码。

知识系统统一放在 /Users/shitengda/Documents/Obsidian。这里包含 Obsidian 仓库、LLM Wiki 项目、自动化脚本和生成出来的知识图谱页面。

当前已经在本机落地的资料库目录是中文结构，大家参考着这个建就够了（截图让Codex去操作，要授予完全访问权限，重要内容先备份）：

```
AI内容工厂资料库/
├── 00_待处理收件箱/
├── 01_知识输入/
│   ├── 知识星球/
│   ├── 飞书与会议纪要/
│   └── 研究报告与书籍/
├── 02_内容工厂/
│   ├── 公众号与选题/
│   ├── AI视频与短剧/
│   ├── 课程PPT与讲义/
│   └── 海报与视觉物料/
├── 03_项目资产/
│   ├── Seedance书籍项目/
│   ├── AI流量项目/
│   ├── 项目管理/
│   └── 自动化与工具脚本/
├── 04_经营资料/
│   ├── 合同协议/
│   ├── 发票财务/
│   └── 公司运营/
├── 05_媒体素材/
│   ├── 图片/
│   ├── 视频/
│   ├── 音频工程/
│   ├── 压缩包/
│   └── 会议录制/
└── 06_工具代码/
    └── 脚本与原型/

```

+   刚下载、还不知道用途的文件先进入 00_待处理收件箱；

+   文章、报告、飞书导出和会议纪要进入 01_知识输入；

+   要直接用于公众号、课程、短视频和海报的素材进入 02_内容工厂；

+   Seedance 书籍、AI 流量项目、项目管理资料这类长期项目进入 03_项目资产；

+   合同、发票、公司资料进入 04_经营资料；

+   图片、视频、音频工程、压缩包和会议录制进入 05_媒体素材；

+   脚本、原型、插件、Skill 文件夹和工具代码进入 06_工具代码。

![](img/fd07a78a277174affd0dbd0901636818.png)

![](img/0b55c9da8f0cc3cfeed6e871611f6432.png)

**这套目录的核心不是分类好看，而是**让人和 AI 都能快速判断文件该去哪里。

这里要特别强调几个重点：Obsidian 不是大文件仓库，LLM Wiki 也不是硬盘文件列表。视频、压缩包、发票、合同、安装包不应该直接塞进知识图谱中心。它们应该保留在 AI内容工厂资料库 里，由索引脚本记录路径，再通过 LLM Wiki 的 Source Collection 接入知识层。

#### 2、Obsidian 知识库目录最佳实践

Obsidian 在这套系统里承担的是“人的总控台”，不是原始文件仓库。

我们每天真正要打开的是 电脑资料总图.md，它位于 /Users/shitengda/Documents/Obsidian/小石学长的仓库/电脑资料总图.md。这张总图负责把真实文件夹、LLM Wiki 图谱、课程 SOP、内容工厂索引和后续产出串起来。

![](img/728953b05acde328fec5cc057c9d7e2f.png)

我的 Obsidian 目录里有几类关键内容。小石学长的仓库 是人看的主仓库，里面有参考资料库、课程 SOP、公众号文章和自动化产物。knowledge-base 是 LLM Wiki 项目目录，里面的 raw/sources 保存证据索引，wiki/sources 保存 Source Collection，wiki/concepts 保存概念，wiki/entities 保存实体，wiki/synthesis 保存项目地图、课程 SOP 和综合判断。_scripts 是自动化脚本目录，负责把电脑文件、Obsidian 和 LLM Wiki 打通。

最重要的人工入口有三个。电脑资料总图.md 是总地图，适合从 Obsidian 里进入所有资料；内容工厂与Obsidian打通总控台.md 是操作台，解释 AI 内容工厂、Obsidian 和 LLM Wiki 怎么分工；AI内容工厂资料库索引.md 是真实文件夹索引，方便从 Obsidian 直接跳到本机文件。

核心脚本：

```
～/Documents/Obsidian/_scripts/content_factory_organizer.py
～/Documents/Obsidian/_scripts/mac_knowledge_pipeline.py
～/Documents/Obsidian/_scripts/build_obsidian_mirror.py
～/Documents/Obsidian/_scripts/compile_llm_wiki.py
～/Documents/Obsidian/_scripts/llm_wiki_graph_maintainer.py

```

content_factory_organizer.py 负责把 Downloads、Desktop、Documents 根目录里的散文件归档到中文资料库。

mac_knowledge_pipeline.py 负责扫描本机资料，生成 manifest 和 LLM Wiki 的 mac-source-* Source Collection。

build_obsidian_mirror.py 负责把机器图谱镜像成人能看的 Obsidian 页面。

compile_llm_wiki.py 负责重建 LLM Wiki 的入口索引和知识页。

llm_wiki_graph_maintainer.py 负责维护 related、正文 wikilink 和反向链接。

注意⚠️：每个脚本不一样，需要大家结合着自己的想法和设计思路，让 Codex/claude code 去生成对应脚本并执行。

> 所以我们不是只是建一个目录。

> 更准确的说法是：先把真实资料放进 AI内容工厂资料库，再让脚本生成索引，接着让 LLM Wiki 编译知识图谱，最后回到 Obsidian 的总控台做人工判断和内容输出。这样文件不会乱，图谱不会炸，人也不会迷路。

#### 3、写 AGENTS.md

AGENTS.md（如果你用的是 claude code 就叫 CLAUDE.md）是放在项目根目录里、专门写给 Claude 看的规则文件。AI进入这个工作区时会自动读取它，这里写什么就决定了 AI 在这个工厂里的行为边界。

```
# 本地内容工厂工作规则

你在这个项目中负责资料整理、知识卡片提炼、自动化产物生成和 Skill 迭代建议。

## 工作原则

进入工作区后，先读取 00_项目规则，再处理具体任务。
01_原始资料 目录只读，任何情况下不得修改。
所有新产物写入 02_知识卡片 或 03_自动化产物。
涉及删除文件、覆盖文件、发布内容时，必须先请求人工确认。
所有输出必须保留来源信息。

## 输出标准

标题清楚，来源清楚，可复用步骤清楚，下一步建议清楚。
```

原理

![](img/ad61bd191785019292f2546e0ccda644.png)

![](img/b15685b3f487822986f9b3545f523cbc.png)

![](img/fd481384edd88c9951431a0d3b7e7557.png)

#### 4、知识卡片模板

每次整理进来的资料，都输出成统一格式，方便以后搜索和被 Codex/Claude 再次调用：

```
# [标题]
来源：[链接或文件路径]
采集时间：[日期]
适用场景：[什么情况下会用到这份资料]

## 核心观点
[3-5 条关键结论]

## 可复用步骤
[拆解出可以直接套用的操作流程]

## 案例和证据
[支撑核心观点的具体例子]

## 可以用在哪里
选题池 / PPT 大纲 / 课程案例 / 第五节内容发布

## 风险和边界
[这份资料的局限性，不适用的场景]
```

#### 5、第一次让 Codex 扫描工厂

目录建好、放入几份原始资料之后，第一个任务是让 Codex 做一次"只读扫描"：

```
请只读扫描这个内容工厂目录，不要修改任何文件。
先告诉我：现在有哪些资料（文件名、主题、来源）、哪些目录还是空的、哪些文件命名不规范。
然后生成一份&quot;素材索引.md&quot;，包含：文件名、来源、主题、可复用场景、是否适合做第五节内容。
保存路径：02_知识卡片/素材索引.md
不要移动、删除、覆盖任何文件。
```

完成这一步，你就拥有了工厂的第一份"库存清单"，知道手里有什么材料、缺什么、哪些可以直接用。

注意⚠️：这里也只是作为参考，大家自己的知识库系统还是可以自己来设计。

#### 6、进阶：用 LLM Wiki 构建知识图谱

内容工厂的核心竞争力不在于工具越多，而在于知识能不能越用越厚。早期我们会说“把 Obsidian Vault 接入 LLM Wiki”，但这句话容易被误解成把所有原始文件都直接塞进图谱。

更准确的说法是：LLM Wiki 负责的是编译后的知识层，不是原始硬盘目录。

这套系统的实际链路是：真实文件先进入 AI内容工厂资料库，脚本把它们扫描成 knowledge-base/raw/sources/mac-files/manifest.json，再生成 knowledge-base/wiki/sources/mac-source-* 这类 Source Collection。

AI 后续不是直接面对几千个散文件，而是先面对一批已经按主题和项目归并过的 Source 节点，再从中抽取概念、实体和综合判断。

![](img/11c0638e4e508b463ba851b105cf4487.png)

![](img/141274d5e41507e5f63dac74f0d9199b.png)

以下是我按照这套流程搭建的AI大脑🧠图片。

![](img/0633412f2d452182033fb801657477ec.png)

![](img/0f3aa2d5a473045b1f397bce502bf8f1.png)

这也是 Karpathy 式上下文工程的落地。好的 Agent 工作环境不是把所有东西一次性扔进上下文窗口，而是用文件系统、索引、规则和图谱把上下文分层。真实文件负责保存证据，Source Collection 负责代表资料集合，concept 和 entity 负责沉淀可复用知识，synthesis 负责形成课程、项目地图和 SOP。这样每次创作都不是从零开始，而是在已有知识层上继续编译。

#### 7、配置 purpose.md 和 schema.md

LLM Wiki 项目建议放在 /Users/shitengda/Documents/Obsidian/knowledge-base。这个目录不是普通素材文件夹，而是 AI 用来编译知识图谱的工作区。purpose.md 告诉 AI 这个知识库为什么存在，schema.md 约束不同页面应该长什么样。配置这两个文件的目的不是追求格式感，而是让每次摄入、整理和输出都能稳定落到同一套知识结构上。

purpose.md 可以这样理解：它是写给 AI 的选题方向和收录标准。这个知识库主要服务 AI Agent、内容自动化、知识管理、课程生产和商业化 SOP，所以优先收录有实操步骤、有架构设计、有工具对比、有真实案例、有复盘价值的资料。纯广告、无来源观点、无法复用的零散信息不应该进入核心图谱。

```
**Project P****urpose
Goal
把** Obsidian、知识星球、飞书、公众号和网页采集资料整理成一个可被人和 AI 共同使用的个人知识操作系统。
Key Questions
哪些资料能直接服务内容生产、商业变现、产品设计和个人决策？
哪些主题需要沉淀为永久笔记，而不是继续停留在原文收藏？
如何让 LLM Wiki、Obsidian 双链和 DeepSeek/Claude 等模型形成稳定的人机协作闭环？
Scope
In scope:
本地 Obsidian Markdown 资料
LLM Wiki 主题页、索引页、查询页和综合页
AI 辅助聚类、双链建议、待整理队列
Out of scope:
未授权的外部账号数据
把原始资料区批量改写或覆盖
未经确认的自动发布
Thesis
```

schema.md 则是页面类型规则。新版不再只使用 entity、concept、source_summary 三类，而是采用更接近当前 LLM Wiki 项目的结构：source 代表资料集合，entity 代表工具、人物、公司、模型、脚本和平台，concept 代表方法论、流程、原则和可复用思路，synthesis 代表项目地图、课程 SOP、跨资料结论和阶段复盘，query 代表待整理问题和研究队列，overview 代表总入口。

一个健康的 LLM Wiki 页面不只是有标题。它应该有 type、title、tags、related，正文里也应该出现明确的 [[wikilink]]。后续通过 llm_wiki_graph_maintainer.py 自动维护反向链接，让 LLM Wiki 和 Obsidian 都能看到关系，而不是只靠脑子记。

![](img/b042c2112a4f4103c65d8c372be82f5b.png)

如果 LLM Wiki 或 Obsidian 的图谱看起来没有正常连上，通常不是软件坏了，而是页面之间缺少显式关系。一个健康的知识页至少要有清楚的 type、related、正文里的 [[wikilink]]，并通过脚本持续维护 backlinks。图谱不是靠文件堆在一起自然形成的，而是靠链接契约被稳定维护出来的。

![](img/47f5d613a0f244aceacae3adbb5a24d9.png)

#### 8、知识摄入

资料进入知识图谱有三种方式，选一个最顺手的用就行：

|  |  |  |
| --- | --- | --- |
|  | 浏览时发现好文章，一键送入图谱 | 具体看对应插件的使用说明 |
| 手动下载到电脑本地 | 已有 PDF/DOCX/Markdown 资料库 | 手动下载后放到对应目录，或者让AI整理 |
| Claude/Codex 触发采集 | 让 Agent 主动抓取并摄入 | 在 AGENTS.md 里配置采集 Skill，Claude 读取 RSS/网页后直接写入 Vault 并触发摄入 |

#### 9、Deep Research：让知识库主动补全空白

LLM Wiki 不只是被动接收资料，它会自动扫描图谱，发现知识空白和「惊奇连接」，并触发深度研究来补全。这是它最有价值的能力。

![](img/ff16adde624864e6f4919d86b4f43983.png)

三种触发方式：手动触发（你主动深入某个主题）、图谱洞察触发（系统发现异常连接并给出建议）、Review 队列触发（摄入时 LLM 标记的待补充项，等你确认后执行）。

执行流程：LLM 读取 purpose.md + overview.md 生成研究主题 → 自动生成 3 条搜索查询（可编辑）→ 执行搜索、综合多来源内容 → 生成 Wiki 页面并摄入更新图谱。

**图谱洞察检测两类信号：**

| **信号类型** | **检测条件** | **意义** |
| --- | --- | --- |
| 惊奇连接 | 跨社区边、跨类型链接、边缘↔核心耦合 | 两个看似不相关的知识点意外强关联，往往是选题洞察的来源 |
| 知识空白 | 孤立页面（degree ≤ 1）、稀疏社区（cohesion &lt; 0.15） | 知识库在这个方向积累不足，需要主动补充 |

#### 11、知识图谱的关联权重算法

LLM Wiki 用四个信号加权计算页面关联度，越强的信号权重越高：

| **信号** | **权重** | **含义** |
| --- | --- | --- |
| 来源重叠 | ×4.0 | 两个页面引用同一来源资料——说明它们在谈同一件事 |
| 直接链接 | ×3.0 | LLM 明确创建的 [[wikilink]]——显性关联 |
| Adamic-Adar 指数 | ×1.5 | 共同邻居越稀有、关联越强——隐性关联发现 |
| 类型亲和度 | ×1.0 | 相同页面类型的天然归属感 |

社区检测使用 Louvain 算法自动聚类，12 色调色板区分不同知识领域。知识库越大，图谱越精准，Deep Research 的命中率越高——这就是飞轮的起点。

补充，llm wiki 可以设置成为中文，方便使用。

![](img/229dace2c66c9811018030c5121fdb31.png)

然后可以配置好对应的 AI 的 api，则后续可以直接在这里面使用。

![](img/5b505d3770b42e08e0d0119474824d94.png)

如果需要网页搜索，可以把tavily 的 apikey 设置进来，链接：https://tavily.com/。

![](img/7ccb3d1c8e3926df7e787f7d0cade201.png)

#### 12、用 Obsidian Bases 管理内容生命周期

LLM Wiki 生成的页面保存在 Obsidian Vault 里，可以直接用 Obsidian Bases（frontmatter 驱动的数据库视图）管理内容从「原料」到「发布」的全流程：

**素材池——采集进来的原始内容：**

```
---
type: source
status: raw
source_url: https://...
collected_at: 2026-05-06
topic_tags: [AI Agent, MCP]
---
```

选题池——经过筛选、准备创作的素材：

```
---
type: topic
status: candidate   # candidate / approved / archived
title: &quot;MCP 协议 2026 最新进展&quot;
priority: high
source_ref: [[原文件名]]
---
```

发布台账——已写好等待发布的文章：

```
---
type: article
status: draft   # draft / reviewing / ready_to_publish / published
platform: wechat
publish_date: 2026-05-10
---
```

Claude/Codex 在 AGENTS.md 的规则约束下，只有看到 status: ready_to_publish 才会触发发布操作，人工审核始终是最后一道门。

#### 13、Obsidian 与 LLM Wiki 共用资料时的注意事项

新版系统不是简单地让 Obsidian 和 LLM Wiki 共用同一个大 Vault。更稳定的做法是让它们在 /Users/shitengda/Documents/Obsidian 下面分工协作：小石学长的仓库 负责人看和内容输出，knowledge-base 负责 LLM Wiki 的结构化知识图谱，_scripts 负责在两者之间同步索引、镜像和反向链接。

这个分工可以避免两个问题。

+   第一个问题是 Obsidian 图谱被原始文件污染，几千个图片、视频、压缩包和导出文件都会变成噪音。

+   第二个问题是 LLM Wiki 的图谱入口混乱，AI 不知道哪些是证据，哪些是概念，哪些是最终可复用的结论。新版做法把原始文件留在 AI内容工厂资料库，把证据索引放在 raw/sources，把真正进入知识图谱的节点放在 wiki/sources、wiki/concepts、wiki/entities 和 wiki/synthesis。

日常维护时，人工主要看 Obsidian 的 电脑资料总图、内容工厂与Obsidian打通总控台 和 AI内容工厂资料库索引。

AI 主要读 knowledge-base/wiki/index.md、mac-source-*、概念页、实体页和 synthesis 页面。

不要手动删除 YAML frontmatter，不要把敏感资料直接写进通用创作上下文，也不要为了图谱好看把所有原始资料硬塞成知识页。

#### 14、新资料摄入：RAW 批次、脱敏与模型提炼

这里要补一条非常重要的规则：把文件移动到 AI内容工厂资料库，只是完成了物理归档，还没有真正进入知识系统。物理归档解决的是“这个文件以后去哪找”，知识摄入解决的是“AI 以后能不能理解它、引用它、连接它、拿它继续生产内容”。如果跳过这一步，LLM Wiki 里就只会出现一堆孤立文件名，看起来有图谱，实际上没有形成可复用的上下文。

新版流程里，每一批新资料都应该先形成一个 RAW 摄入批次。真实文件仍然放在 AI内容工厂资料库，但 Obsidian 的 knowledge-base/raw/sources/intake 里要保留这一批资料的证据记录、标准化文本、脱敏副本和模型提炼结果。

这样做的好处是，未来无论是人还是 AI 回头看，都能知道这批资料从哪里来、原文件现在放在哪里、哪些内容可以公开进入知识图谱、哪些内容只能保留元数据。

标准结构是这样的：

```
AI内容工厂资料库/真实文件
  ↓
knowledge-base/raw/sources/intake/2026-05-11-主题/
  ├── manifest.json      原路径、目标路径、文件哈希、敏感等级、处理状态
  ├── raw/               原素材安全副本或指针文件
  ├── normalized/        适合模型阅读的 Markdown / 文本
  ├── redacted/          脱敏后的表格或文本
  └── extracts/          DeepSeek 或备用方法提炼出的结构化知识
  ↓
knowledge-base/wiki/sources/       这一批资料的 Source Collection
knowledge-base/wiki/synthesis/     对业务有意义的综合判断
knowledge-base/wiki/concepts/      可复用的方法、概念和原则
knowledge-base/wiki/entities/      工具、平台、人物、项目和脚本

```

1.  **这里最容易出问题的是敏感资料。**像 API Key、Cookie、Token、卡密、CDK 表、客户名单、合同、发票、身份证明和财务资料，都不能直接进入通用知识图谱。正确做法不是假装这些资料不存在，而是给它们建立“安全指针”：记录原文件位置、文件哈希、字段结构、用途和风险，但不把真实密钥、卡密或个人信息写进 wiki 页面。比如一张 CDK 表可以提炼出“这是卡密发放与销售项目资产，需要建立定价、交付、核销和风控 SOP”，但不能把真实 CDK 明文放进 LLM Wiki。

1.  模型提炼也应该发生在 RAW 批次之后。如果环境里已经配置好 DEEPSEEK_API_KEY，就让 DeepSeek 读取标准化文本或脱敏副本，提炼出核心观点、可复用步骤、关联实体、关联概念、后续可产出的内容形态。如果暂时没有 API Key，也可以用本地备用方法先做人工/规则提炼，但必须在提炼文件里标明 extraction_method: fallback 或 manual，不要把它伪装成已经经过模型处理。

只有当一批资料完成了“真实文件归档、RAW 批次记录、敏感信息脱敏、结构化提炼、Source/Synthesis/Concept 入图谱”这几步，它才算真正进入了知识系统。

后面再跑 llm_wiki_graph_maintainer.py，图谱里的双向链接才会有意义：Source 页面知道自己来自哪批资料，Concept 页面知道自己被哪些资料支撑，Synthesis 页面知道哪些结论可以继续变成课程、文章、短视频脚本和项目 SOP。

### 三）知识生产飞轮

把 Claude/Codex、LLM Wiki、Obsidian 和本机资料库接在一起后，完整链路不再是“问一次 AI，得到一个答案”，而是一个持续积累的知识生产飞轮。

资料先进入中文目录，脚本把资料编成索引，LLM Wiki 把索引编成图谱，Obsidian 把图谱变成人能操作的总控台，最后再由 Skill 把重复流程变成课程、文章、短视频脚本和 SOP。

它不要求你记住每个脚本的内部实现，只要求你知道每天、每周、每次输出后分别要做什么：每天先接住资料，每周整理归档和编译图谱，每次完成内容输出后把新经验回流到知识库。

![](img/8ce18af955c1e8d8b495f1d3baeaea12.png)

新版飞轮可以这样理解：

```
外部信息源和本地文件
  ↓
AI内容工厂资料库中文目录
  ↓
knowledge-base/raw/sources 证据索引
  ↓
wiki/sources/mac-source-* 资料集合
  ↓
wiki/concepts + wiki/entities + wiki/synthesis
  ↓
Obsidian 总控台和课程 SOP
  ↓
公众号文章、课程课件、短视频脚本、项目复盘

```

这套飞轮的日常维护命令已经固定下来。大家不需要一开始理解每一行代码，但要知道这些命令分别在做什么：

```
cd /Users/shitengda/Documents/Obsidian
python _scripts/content_factory_organizer.py --dry-run
python _scripts/content_factory_organizer.py
python _scripts/mac_knowledge_pipeline.py
python _scripts/build_obsidian_mirror.py
python _scripts/compile_llm_wiki.py --use-deepseek
python _scripts/llm_wiki_graph_maintainer.py

```

第一行整理散落文件，

第二行真正归档文件，

第三行重建 Mac 文件索引和 Source Collection，

第四行生成 Obsidian 人工导航，

第五行编译 LLM Wiki 的入口和知识页，

第六行维护双向链接。跑完之后，验收不是看“有没有生成很多文件”，而是看 Documents 根目录是否干净，AI内容工厂资料库 是否使用中文目录，Obsidian 是否能打开总控台，LLM Wiki 的 wiki/index.md 是否能看到 mac-source-*，以及一份高价值资料能不能说清来源、主题、概念和可产出的内容。

每完成一轮，知识库都会更厚一点。图谱越干净，AI 后续检索越准确；SOP 越稳定，Skill 执行越少跑偏；资料越有结构，课程、文章和短视频产出就越不依赖临场发挥。这就是本节课真正要让学员带走的能力。

### 四）现场演示：用一批新下载资料跑通闭环

先展示下载目录里有几份新资料，然后让 Codex 按 knowledge-pipeline Skill 处理，最后在 Obsidian 和 LLM Wiki 里看到它们变成可追溯、可链接、可复用的知识节点。

第一步，真实文件进入 AI内容工厂资料库，这是物理归档；

第二步，在 knowledge-base/raw/sources/intake 里生成本次摄入批次，这是证据层；

第三步，对能公开阅读的资料生成 normalized 文本，对卡密、CDK、API Key、客户名单、合同、发票这类敏感资料只保留指针、哈希、字段结构和脱敏摘要；第四步，

用 DeepSeek 或备用方法提炼核心观点、关联工具、关联概念和后续可产出的内容；

第五步，把这批资料沉淀成 wiki/sources、wiki/synthesis、wiki/concepts 和 wiki/entities；最后跑反向链接维护，让 LLM Wiki 图谱和 Obsidian 链接都能正常出现。

小白不用死记，重点是理解每行命令的职责：

```
cd /Users/shitengda/Documents/Obsidian
python _scripts/content_factory_organizer.py --dry-run
python _scripts/content_factory_organizer.py
python _scripts/mac_knowledge_pipeline.py
python _scripts/build_obsidian_mirror.py
python _scripts/compile_llm_wiki.py --use-deepseek
python _scripts/llm_wiki_graph_maintainer.py

```

这里要特别提醒大家：mac_knowledge_pipeline.py 负责让电脑资料被索引，但它不是万能的知识提炼器。真正高价值的新资料，尤其是课程资料、项目资料、表格、销售素材和工具脚本，仍然要走 RAW 摄入批次和模型提炼。否则 LLM Wiki 只能知道“电脑里有这个文件”，不知道“这个文件对业务有什么用、和哪些概念有关、能产出什么内容”。

现场验收也要讲清楚。跑完以后不要只看生成了多少文件，而要打开 Obsidian 的 电脑资料总图、内容工厂与Obsidian打通总控台 和 AI内容工厂资料库索引，再打开 LLM Wiki 的 Knowledge Graph，确认新资料能从 Source Collection 连到 Concept、Entity、Synthesis。能连起来，才说明这批资料进入了知识生产系统；连不起来，就说明还停留在“文件整理”阶段。

## 五、Codex 自动化实战案例（内容过多，第五节课再讲）

以下案例可以按顺序跑，也可以选一个作为起点。

### 案例一：飞书 SOP 沉淀成知识卡片

这是最常见的信息沉淀需求。很多人看完飞书文档就忘了，根本没有沉淀。让 Codex 来做这件事：

```
请读取这篇飞书 SOP，按本地知识卡片模板整理。

重点提炼&quot;外部信息源 → 本地沉淀 → Skill 调用 → 自动化产物&quot;这条链路上的每个关键步骤。
不要展开第五节的发布和变现部分。

输出到：02_知识卡片/飞书SOP_内容工厂底座.md
```

验收时关注三点：核心链路是否讲清楚了、来源是否保留了、可复用步骤是否拆出来了。

### 案例二：RSS + 搜索结果变每日选题池

配合 WeWeRSS、RSS 订阅或 Tavily 搜索结果，让 Claude 定期整理选题：

```
请基于我提供的 RSS 内容、公众号截图和 Tavily 搜索结果，整理一份 AI 行业今日选题池。

每条选题必须包含：来源、一句话摘要、实操价值（能否变成教程/案例/清单）、
素材充分度（本地有没有足够资料支撑）、适合哪个账号、是否进入第五节发布候选。

输出到：03_自动化产物/选题池/[今日日期]AI选题池.md
```

这不是新闻堆砌，而是要帮你做筛选。选题池推荐字段：

| 字段 | 作用 |
| --- | --- |
| 标题 | 原始热点或资料标题 |
| 来源 | RSS、公众号、飞书、GitHub、搜索结果 |
| 摘要 | 30 秒看懂 |
| 适合账号 | AI 工具、AI 视频、AI 短剧、AI 智能体 |
| 实操价值 | 能否变成教程、案例、清单 |
| 素材充分度 | 本地有没有足够资料支撑 |
| 第五节可发布 | 是 / 否 |

### 案例三：散乱资料变 PPT 课程大纲

把散落在飞书、Obsidian、本地文档里的资料整合成可以讲课的结构：

```
请读取以下资料，生成一份 90 分钟课程大纲。

资料来源：[飞书 SOP 链接 / 本地笔记路径 / 知识卡片目录]

大纲要求包含：课程目标、学员痛点、章节安排、每章配一个真实案例、
随堂练习设计、每个 PPT 页的标题和讲师提示。

注意：先输出可审核的大纲，不要直接生成最终 PPT 文件。
```

AI 做最耗时间的那部分——读资料、归纳结构、拆页、补案例。真正的审美、取舍和现场节奏，仍然由人负责。大纲审核通过后，再交给 design-ppt-decks Skill 继续生成课件。

### 案例四：AI 短剧资产整理

这个场景直观体现了 Claude 处理本地混乱文件的能力。很多人做 AI 短剧翻车，不是工具不够强，而是角色设定散、素材版本乱、找不到最终版：

```
请扫描这个 AI 短剧项目文件夹，按角色和镜头整理素材资产表。

资产表字段：项目名、角色名、资产类型（小传/三视图/定妆图/分镜/成片）、
文件路径、当前版本、缺失内容、下一步建议。

同时标记疑似重复的文件和命名混乱的文件。

输出到：03_自动化产物/AI短剧资产/角色资产表.md
不要删除或移动任何素材文件。
```

完成之后，你就有了一份清晰的"缺口清单"——哪个角色还缺三视图、哪个场景还没有分镜、哪些成片是重复的。

### 案例五：批量文章知识卡片化

把过去积累的几十篇公众号文章批量整理成结构化知识卡片——这是一次性把历史资产盘活的高效方法：

```
请读取 01_原始资料/公众号文章/ 目录下的所有 Markdown 文件。

对每篇文章，按知识卡片模板输出一份卡片，保存到 02_知识卡片/案例卡/ 目录。
文件命名格式：[文章标题前20字].md

处理完所有文章后，生成一份汇总表 02_知识卡片/素材索引.md，
包含：文章标题、发布日期、核心主题、推荐用途。
不要修改 01_原始资料 里的任何文件。
```

### 案例六：数据分析与周报自动化

Claude 在数据和报告场景同样高效。两个实际用例：

**账号数据分析**：把后台导出的粉丝数据、阅读量数据 CSV 丢给 Claude，让它生成分析报告，找出爆款规律、发布时间规律、选题类型分布。

**自动生成周报**：

```
请读取 03_自动化产物/选题池/ 目录下本周所有选题池文件，
生成一份本周 AI 行业动态周报，包含：热门话题 Top5、本周最值得关注的工具、
下周可能爆发的方向。
输出到：03_自动化产物/周报/[本周日期].md
```

## 六、Skills 生态：从使用到自定义

Skills 是这套工作流里进阶的关键。先用别人的 Skill 跑通流程，再根据自己的业务需求定制。

### 一）一个 Skill 文件夹长什么样

以 lark-doc 为例，目录结构大概是这样：

```
lark-doc/
├── SKILL.md          ← Agent 读的核心定义
├── README.md         ← 人类读的安装说明
├── assets/
│   ├── output-template.md    ← 输出格式模板
│   └── examples/             ← 示例输入输出
└── scripts/
    ├── install.sh            ← 安装依赖
    └── check-permissions.sh  ← 检查飞书权限配置
```

SKILL.md 的顶部大概长这样：

```
---
name: lark-doc
description: 当用户提供飞书文档链接或文档 ID，需要读取内容并整理时使用。
version: 1.2.0
requires:
  - lark-cli
  - feishu-docx
---
```

下面跟着 Markdown 正文，描述触发场景、步骤、边界和验收标准。这就是 Agent 理解"这个 Skill 是干什么的、怎么执行"的全部依据。

### 二）什么时候用别人的 Skill，什么时候自己写

适合直接用现成 Skill 的场景是通用能力：读飞书文档、操作多维表格、做 PPT、写公众号、处理表格。在你还没形成稳定业务规则之前，用现成 Skill 先把流程跑通，积累经验。

**判断是否该自己写 Skill** 只需要一个标准：这件事以后还会做三次以上吗？ 更具体的信号：同一类任务做了三次以上、每次都要重复解释人设和格式、Agent 总是在同一个地方犯错、你有固定模板和输出格式。

### 三）用 skill-creator 创建新 Skill

不要只说"帮我做一个 Skill"，而是把业务场景描述完整：

```
使用 skill-creator，帮我创建一个 Skill。

业务场景：
我经常需要把飞书 SOP、知识星球内容、公众号文章整理进 Obsidian，
供后续做课程、PPT 和选题池使用。

输入：飞书链接、Markdown 文件、本地文件夹

输出：知识卡片、素材索引、可讲案例、第五节候选选题

固定流程：
先读取来源 → 提炼核心观点 → 拆可复用步骤 → 标记案例类型 → 保存到指定目录

边界：
不覆盖原文件，不发布内容，不处理账号密钥，来源不清楚时必须标注

验收标准：
来源可追溯、结构统一、能被下一次任务直接调用
```

### 四）Skill 三段式训练法

把 Skill 当作新员工来培训：

**我说你听**——把规则、模板、禁区全部写进 Skill，越清楚越好。

**我做你看**——拿一个真实案例跑一遍，盯着 Claude 的每一步，找出它理解错的地方。

**你做我看**——让 Claude 独立跑第二个案例，你只做验收，把错误写回 Skill 里。

每次出错之后最重要的一步是问自己：这个错误能不能变成 Skill 里的一条新规则？ 这就是 Skill 越用越值钱的原因——它在积累你业务里的真实经验，不只是记录一次结果。

## 七、安全边界

适合先自动化的是重复次数高、判断风险低、输出格式固定的任务：整理资料、生成索引、提炼摘要、建立表格结构、生成草稿卡。

不适合第一阶段自动化的是：账号发布（涉及平台规则判断）、删除和覆盖文件（需要人工二次确认）、商业承诺相关内容、账号密钥相关操作。

课堂最低安全规则：原始资料只读，AI 产物写到新文件，重要文件修改前备份，批量操作先输出计划再执行。

## 八、常见问题

### 一）我不会代码，可以学 Claude Code/ Codex 吗？

可以。这节课不是教你写代码，而是教你把任务讲清楚、把资料放清楚、把边界设清楚。你不需要记住每条命令，但要知道 Claude 能读什么、能写什么、什么时候必须人工确认、结果放在哪里。

### 二）Skill 和提示词有什么区别？

提示词适合一次性任务，Skill 适合重复流程。判断标准很简单：这件事以后还会做三次以上，就应该考虑写成 Skill。

### **三）为什么一定要有本地知识库？**

因为聊天记录不是知识库。真正的知识库必须满足：能搜索、有结构、有来源、能复用、能被Codex/ Claude 重新读取。这些是聊天框做不到的。

### **四）自动化是不是越多越好？**

不是。先自动化重复次数高、判断风险低、输出格式固定的任务。账号发布、商业承诺、删除文件、需要强人设判断的内容，不要一开始就自动化。

### **五）搭建Obsidian AI知识库跟电脑**系统有关系吗，windows或者Mac？

无关。

1.  Mac更好，Codex能直接操控，有一些比较复杂的问题他直接操作帮你做好。

1.  Windows现在最多只能操控chrome浏览器和用cli写脚本的方式操控你的部分功能。

### **六）电脑外接的移动硬盘的内容也可以整**理进知识库吗？如果拔掉再插上数据还在吗？

取决于你构建的时候和你插上的时候有没有改变位置或者是重新命名，如果有这种操作，需要重新建立链接。

### 七）Codex都这么强了，我还在什么场景下用ChatGPT呢？

![](img/f0cca4c57ca6993d27d6290e1a4d50fe.png)

## 九、练习

核心：搭建自己的Obsidian AI知识库大脑，搭建完之后发群里或者AI 破局知识星球帖子下，参考下图

![](img/d76f0d9e264b5f1429628304d7360c9e.png)

**基础练习**：建好本地内容工厂目录，写好 AGENTS.md或者 claude.md，放入至少三份原始资料，让 Claude 或者 codex 生成第一份素材索引。做完之后你应该能看到一份清楚的库存清单，知道哪些资料可以复用、哪些目录还缺内容、Claude 没有改坏任何原文件。

**进阶练习**：从六个实战案例里任选一个跑通——飞书 SOP 变知识卡片、RSS 变每日选题池、资料变 PPT 大纲、短剧项目变资产表、批量文章知识卡片化、数据分析周报。先跑通一个完整闭环，比浅尝多个有意义。

**挑战练习**：写一份自己的 Skill 需求文档，包含名字、业务场景、输入、输出、固定步骤、边界、验收标准，然后用 skill-creator 生成它。完成之后你就拥有了第一个真正属于自己业务的 Skill。

## 参考资料

+   Anthropic Skills 官方仓库 — Skills 目录，包含 skill-creator、lark-doc、lark-base 等

+   larksuite/cli GitHub 仓库 — 飞书 CLI 开源工具

+   cooderl/wewe-rss — 把公众号转成 RSS 订阅

+   Obsidian Web Clipper — 浏览器扩展，一键保存内容到 Obsidian

+   [Tavily](https://tavily.com) — 专为 AI Agent 设计的搜索 API

+   [Firecrawl](https://github.com/mendableai/firecrawl) — 网页内容抓取并转 Markdown

+   [Andrej Karpathy Agen](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)tic Engineering Gist — Agent 工程思维参考

## 最后一句话

我们这一篇文章的真正目标不是让你多装几个工具，而是让你第一次拥有一个可复用的本地 AI 工作系统：

```
资料进来（爬取层）
→ Claude 读懂（整理层）
→ Skill 按 SOP 执行
→ 结果沉淀到知识库
→ 自动化项目持续迭代
→ 第五节再拿去做内容发布和变现（输出加工层）
```

![](img/3da98f72519bf306c6093d8b0b047883.png)

当你能做到这一步，你就不再是每次从零问 AI 的人，而是开始拥有自己的内容工厂和自动化能力，和AI共生！