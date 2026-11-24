# 本地 Obsidian 知识库 + 智能内容产线：0-1 搭建全流程

> 来源：[https://xiyangshiai.feishu.cn/docx/NWjRd89oIovz2jxwZ32cIsl0n0Y](https://xiyangshiai.feishu.cn/docx/NWjRd89oIovz2jxwZ32cIsl0n0Y)

![](img/f0d2969c976a0dba7219f4fb949abdcc.png)

**本指南出品方：西羊石团队**

**发布时间：2026.05.01**

**特别提示⚠️：为了让大家方便复制提示词，本 SOP 暂不加权限。未经团队书面许可，请勿用于商业传播、转售或培训，违规者将承担法律责任，本资料目前只对 AI 破局社群成员开放。**

![](img/bb24e885fa78b5b89a67f2174563acaf.png)

本章只攻克一个目标：将你的电脑打造为一台“智能化工作站”。课完之后，你不再只是向 AI 提问，而是能让 Claude 直接读取本地文件、梳理知识库、调用技能、制作演示文稿、分析数据、产出素材，并把重复性工作流固化成可复用的业务能力。

## 一、这节在讲什么

在该社群里，不少学员已经掌握跟 AI 交流的基础操作：提问、撰文、解析文档、出图等。但深入使用后，大家常遇到同一困境：素材散落各处、流程每次重复、AI 产出没有固定归档，下次要用还得重新找。

本节课就是要破解这个痛点。我们要把 Claude 从一个简单的“对话工具”，改造成能进入你电脑、读取文件、整理素材、按固定流程执行的“本地助手”。课程结束，你应当拥有一个本地内容工厂：固定的目录结构、可复用的模板库、稳定运行的 Skill 体系，让内容创作不再从零开始。

整个课程分为两个阶段。本节课优先搭建工厂：

```
外部信息源（公众号 / 飞书 / RSS / 网页）
→ 爬取层：自动采集进入本地
→ 整理层：Claude Code（或者 Codex） 调用 Skill 提炼结构化知识
→ 形成选题池、知识卡片、PPT 大纲、项目资产
```

跟着实操步骤，期望你能顺利搭建起本地 Obsidian 知识库，实现人机可读、易于操作。

![](img/079621f468b41d5f554a9b3c490bb8e1.png)

下节课将基于这个工厂进行内容分发、流量获取和商业变现。一句话概括：04 搭建工厂，05 启动内容产出。

### 本节学习路线图

初次接触这套系统，不必一开始就全部工具都弄透。

更稳妥的节奏是：先梳理信息来源，再搞清楚 Codex、Skills、Obsidian、LLM Wiki 各自的分工；接着将电脑中的实际资料导入中文资料库，让 Obsidian 担任面向人类的总控台，让 LLM Wiki 成为机器可读的知识网络。

随后，利用固定脚本维护索引与反向链接，把产出的文章、课程、短视频和 SOP 回流到知识库中。

阅读本 SOP 的核心逻辑可概括为：先构建资料秩序，再搭建知识关系，最后提升内容生产能力。

前半部分回答“资料如何进入”，中间解决“资料存放位置与机器读取方式”，后半部分着眼“如何持续输出并沉淀为 Skill”。

![](img/68b32e40b0157441911c34f35f20ee26.png)

目前素材散落在下载目录、桌面、飞书文档、Obsidian 库、聊天记录和项目文件夹里，每次创作都得重新开荒。AI 虽然能答疑解惑，但如果没有稳定的资料入口、上下文结构和回流机制，很难长期帮你积累资产。

本节课的主线可浓缩为一句话：先让资料有家，再让知识有关系，最后让输出有流程。“资料有家”对应智能内容工厂资料库的中文目录；“知识有关系”对应 Obsidian 总控台、LLM Wiki 的 Source/Concept/Entity/Synthesis 图谱及双向链接；“输出有流程”对应 Codex 调用 Skill，把文章、课程、PPT、短视频脚本和项目 SOP 变成可重复执行的生产线。

**核心链路：**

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

只记住一条准则即可：档案转移不等于知识沉淀，AI 撰文也不等于知识积累。

真正的闭环是：每份关键资料都能溯源、进入图谱、供后续创作调用，并把新经验写回 Obsidian 与 Skill。

## 二、数据来源：采集层基础概念

在搭建工厂的过程中，不少人容易跳过最关键的一步——数据如何进入。内容工厂的第一层不是整理，而是采集。只要采集层搭好了，后面的整理和输出才有原料可用。

### 一）Docker 容器：将 GitHub 项目转化为本地能力

Docker 是一个把应用程序和运行环境一起打包的工具，不管在哪台电脑或服务器上，都能做到“一次打包，到处运行”，避免“环境不一样导致程序不能跑”的问题。

简单理解，它就是把程序装进一个轻量“盒子”里，盒子里自带运行所需的全部条件。

软件安装地址：https://www.docker.com/get-started/

![](img/30215da61b5fb5f5f12c76fb18db856a.png)

装好以后，可以借助 Codex 来构建或部署项目，之后在 Docker 中即可查看。

![](img/2c0de31f149b974a717da3fbc5c98ec4.png)

注意⚠️：如果 Docker 镜像拉取比较慢，可以通过如下设置加速整个过程。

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

### 二）RSS：信息订阅协议基础

RSS 是一个历史悠久且极其实用的协议，能让各类网站将新内容推送给你，无需每天手动刷新。大多数技术博客、海外媒体以及 GitHub Release 页面均支持 RSS。

RSS 的价值在于：你不再受平台算法决定浏览什么，而是自主订阅感兴趣的信息源，再交给 Codex 进行筛选与整理。常见订阅工具包括 Folo、Reeder（Mac/iOS）、FreshRSS（自部署，适合团队）、Inoreader（网页端）、RSSHub（谷歌插件）。

#### 1、WeWeRSS：把微信公众号变成 RSS

微信公众号官方并不提供 RSS 订阅。WeWeRSS 通过微信读书账号，把公众号的新文章转成标准 RSS 格式，解决了这个痛点。配置完成后，你可以用任意 RSS 阅读器订阅公众号，并接入 Codex 的选题整理流程，实现每日自动生成选题池。

建议 Codex 安装并部署 WeWeRSS，用来监控你关注的 AI 博主。虽然目前需要手动扫码登录微信读书账号，但效果不错。（前提：本地已安装 Docker）

> 示例：在本地部署 https://github.com/cooderl/wewe-rss.git

> 部署完成之后

> 打开网址，对应本地 3000 端口，

> 准备几个公众号账号，只需一篇公众号文章，点击左上角【添加】即可

> 告诉 AI，让他监控这些账号

![](img/01adfbe8f8e570c3f0b35b5ba4dd0306.png)

### 三）Tavily：专为 AI Agent 打造的搜索 API

大多数搜索引擎是给人使用的——结果里包含广告、噪音，还需要人工甄别。

[Tavily](https://tavily.com) 是专为 AI Agent 设计的搜索接口，返回干净的结构化内容，可以直接交给 Codex 处理。

常见用法：让 Codex 每天通过 Tavily 检索“AI 行业最新动态”，结果直接整理成选题池，不需要你手动搜索和复制。

![](img/0ac4768b6663f5b8f2fa32912360a750.png)

### 四）Firecrawl：将网页内容转化为机器可读结构

很多网页无法直接丢给 AI 读——广告、导航栏、乱码都会干扰理解。Firecrawl 专门解决这个问题，它抓取任意网页并转换成干净的 Markdown，让 Claude 高效处理网页内容。适合场景：批量抓取竞品文章、处理不支持 RSS 的网站、采集特定专栏。

![](img/0a2c63d30e2587d933cd7e7d2b90d70f.png)

### 五）Obsidian Web Clipper：日常浏览时一键存档

Obsidian Web Clipper 是一款浏览器扩展（支持 Chrome / Firefox），可在你浏览时将优质内容直接存入 Obsidian，同时按照预设模板自动整理格式，并利用 AI 提取关键信息。

这是日常信息采集最便捷的方式——无需打开终端、无需编写脚本，轻点鼠标即可入库。

![](img/9331279b10f99898301b9a33341a2f25.png)

### 六）飞书 lark cli：将飞书文档拉入本地

飞书文档里存储了大量 SOP 和课程资料，飞书 lark-cli 是一个命令行工具，能把飞书文档导出成本地 Markdown，让 Claude 稳定地进行离线处理：

```
feishu-docx export https://xxx.feishu.cn/wiki/xxx --output ./01_原始资料/飞书文档/
```

若出现权限错误，需要先在 [飞书开放平台](https://open.feishu.cn/) 创建应用并配置凭证：

```
feishu-docx config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET
```

注意：目前更简便的方式是，对 Codex 或 Claude Code 说：“帮我安装飞书 CLI：https://open.feishu.cn/document/no_class/mcp-archive/feishu-cli-installation-guide.md”

只需先登录飞书个人账号，弹出网页后完成授权，之后 AI 就能方便地操作你的飞书。

飞书 CLI 官方说明文档：https://open.feishu.cn/document/mcp_open_tools/feishu-cli-let-ai-actually-do-your-work-in-feishu

### 七）三层管道：采集 → 整理 → 输出

把上面这些工具放进整体框架里理解：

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

第四节只搭建前两层，第五节再接入输出。先把工厂的原料和生产线搭好，才能谈内容发布。

这张图把采集层放回完整链路中审视：外部来源并非直接变成知识，而是先进入收件箱，再进入智能内容工厂资料库，经 Obsidian 人工判断和 LLM Wiki 图谱编译后，才转化为能被反复调用的知识。

![](img/29fbb21b4d221f8de32aa22c9ec6879d.png)

## 三、认识这套工具生态

除了采集工具，还需要了解整理层与管理层的工具分工：

| 工具 | 比喻角色 | 职责范围 |
| --- | --- | --- |
| Codex | 能进入工作区的本地助手 | 读取文件、整理资料、执行自动化、批量处理 |
| Skills | Agent 的操作指南 | 让 Agent 按固定 SOP 稳定执行 |
| Obsidian | 本地知识库 | 长期存储知识、素材、复盘、提炼结论 |
| Obsidian Web Clipper | 信息入库入口 | 浏览时直接存入并结构化 |
| GitHub | 工具与版本来源地 | 寻找 Skill 模板、开源工具、管理版本 |
| 飞书 / lark-cli | 协作数据库 | 文档资料来源 + 供机器读写的数据接口 |

### 一）Codex：能进入工作区干活的 Agent

普通的 ChatGPT 更像一位顾问——你把内容粘贴给它，它给出答案。Codex 则不同，它能进入你的文件夹，读取本地文件、修改内容、运行脚本、调用 Skill，并把结果写回你指定的位置。

官网地址：https://openai.com/codex/ 常见案例：https://developers.openai.com/codex/use-cases

![](img/e25c240a4f8c96eac7101e70ba9b35c2.png)

> **交给 Codex 的指令，应该写成**“给一名真实员工的指令”，而不是聊天式提问。 不要说“帮我整理一下资料”，要说“请读取这个文件夹里的 Markdown 文件，按主题、来源、核心观点整理成一张素材索引，输出到 02_知识卡片/素材索引.md，不要改动原始资料”。

补充：Codex 并非传统文件编辑工具，因此需要配合另一款工具更好地编辑文档，建议下载 VS Code（被称为最强文本编辑器，由微软研发，生态完善）。

网址：https://visualstudio.microsoft.com/downloads/

![](img/f7541aa5ec8279cb4e360558900c6bf0.png)

关于 Codex 的系统使用，将在后续章节详细介绍。

### 二）Skills：Agent 的岗位手册（来自 Anthropic）

Skills 是 Claude 生态里最值得深入理解的概念。Skill 其实就是你给 Agent 写的岗位说明书——告诉它在什么场景用这个 Skill、需要什么输入、按什么步骤做、做到什么程度算合格。

**重要事实**：Skills 由 Anthropic（Claude 的母公司）在 GitHub 上开源，仓库地址是 github.com/anthropics/skills。

#### 1、一个 Skill 文件夹里有什么？

很多人以为 Skill 只是一个提示文件，其实不是。打开一个 Skill 文件夹，通常结构如下：

```
skill-name/
├── SKILL.md              # 必须：skill 的入口文件
├── scripts/              # 可选：可执行脚本，比如 Python / Bash
├── references/           # 可选：详细参考资料、规范、API 文档、流程说明
├── assets/               # 可选：模板、图片、字体、示例素材等
└── examples/             # 可选：案例、输入输出样例、最佳实践
```

当前最值得了解的 Skill 分两类：

Anthropic 官方 Skill（github.com/anthropics/skills，质量有保障）

这里面就有很多处理 PDF、PPT、Excel 的 Skill，下载到本地后，解压安装包，给出文件绝对路径，让 AI 安装对应的 Skill即可。

| 模块 | 功能 |
| --- | --- |
| pptx | 可生成标准 PowerPoint 文件，支持模板、样式、多页结构 |
| xlsx | 可生成 Excel 表格，支持公式、多 Sheet、数据格式 |
| docx | 可生成和编辑 Word 文档，支持标题层级、表格、样式 |
| pdf | 可读取和处理 PDF 内容 |
| frontend-design | 可进行前端 UI 设计，生成组件代码和样式规范 |
| canvas-design | 可进行画布类设计（视觉稿、图表布局、演示设计） |
| brand-guidelines | 可生成品牌规范文档并检查风格一致性 |
| theme-factory | 可批量生成主题样式和配色方案 |
| doc-coauthoring | 可支持多人协作文档编辑工作流 |
| webapp-testing | 可进行 Web 应用自动化测试（Playwright 等） |
| skill-creator | **元 Skill**：把你的业务流程打包成新 Skill，最核心的一个 |
| internal-comms | 可自动生成企业内部沟通文档和通知 |

![](img/5d956486e295e69f0c4a89e676bced92.png)

![](img/4ca689ac2866c5cda6e8e3b94d919930.png)

# 内容工厂搭建全流程实操手册

在内容工厂场景里，下面这些Skill最实用，按功能和适用时机整理如下：

| Skill工具 | 核心作用 | 适用场景 |
| --- | --- | --- |
| lark-doc | 抓取飞书文档并做内容提炼 | 把飞书里的SOP导入知识库 |
| lark-base | 读写飞书多维表格 | 把选题池、资产表录入飞书 |
| wechat-mp-writer | 公众号完整文章写作与发布 | 内容发布环节 |
| wechat-topic-intelligence | 监控公众号热点并生成选题池 | 每日选题自动化 |
| knowledge-pipeline | 从飞书/公众号/网页采集知识到Obsidian | 批量归档整理 |
| find-skills | 搜索并安装合适的Skill | 不知道用什么时先问它 |

## 怎么找到合适的 Skill

当你明确需要某功能，却不确定是否已有现成Skill，可以尝试以下几条路径：

### 1、find-skills + npx skills CLI

find-skills本身也是一款Skill，安装后Claude就能帮你在Skill生态里检索。终端也能直接调用：

```
npx skills find pptx              # 搜索 PPT 相关 Skill
npx skills find knowledge         # 搜索知识管理相关
npx skills add anthropics/skills@pptx  # 安装指定 Skill
npx skills check                  # 检查已安装 Skill 的更新
```

### 2、skills.sh 官方市场

skills.sh是Skill生态的官方市场，列出所有已发布的Skill，支持按场景搜索，能查看安装量、说明文档和示例。

### 3、ClawHub 社区平台

clawhub.ai/skills由社区运营，收录大量社区贡献的Skill，按功能分类，适合寻找非官方的垂直场景Skill。

### 4、GitHub 精选列表

- travisvn/awesome-claude-skills — 社区精选Skill合集
- ComposioHQ/awesome-claude-skills — 侧重集成场景的精选列表

### 5、亲自优化（重要）

市面上Skill很多，但最适合你的还是要结合skill-creator（Anthropic官方版或Codex内置版）和自身工作流程进行优化迭代。

![](img/a9708389aac6d90e2f9254ddae787478.png)

在Codex中使用很简单：输入$skill并挑选，就能引入该技能。关键是得先把自己的业务流程和解决方案用文档理清楚。

![](img/f6336564f888a1a56229f02a1717bc8c.png)

## 三）Obsidian：本地知识库，非普通笔记本

### 1、Obsidian 核心价值

用Obsidian的意义不在于画面是否精美，而在于文件存在本地、采用纯Markdown格式、支持全文检索，而且Codex能够直接对其进行读取。

聊天对话框更适合讨论交流，Obsidian则更适合把结论沉淀下来，并把文档之间的关系串联起来。有价值的知识不该埋在聊天框里，应该整理进知识库，方便检索，让Codex下次能读取，也能作为内容工厂的素材反复利用。

![](img/99856ea2e3ae0926025fc173a0ac057f.png)

### 2、Obsidian 同步插件

除了Obsidian Web Clipper，还能用get笔记或微信消息同步。

#### 微信信息同步

微信服务号：笔记同步助手。输入obsidian，下载软件、配置apikey使用插件、转发给笔记同步助手，Obsidian点击左侧同步即可。

![](img/a1791cf6022084d05bef47ef217677cc.png)

![](img/86aac9c4331f33c51c576703e92eb0da.png)

[notehelper-2.10.7.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XkjbbpvaHo0ZY0xPCoacGpQZnih)

#### get 笔记同步

![](img/36b2b5fbae0dfec23c1565f1a642a9c0.png)

[obsidian-get-notes.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Htw5b35w6oEWWmx9bbrc1KOKnKd)

### 3、LLM Wiki

光有上面的内容还不够。Obsidian作为笔记工具已经很多年，AI兴起后，它不再只是记事本，而是人机协作、构建“永生大脑”的绝佳载体，中间需要更好的桥梁。

比较经典的方案来自OpenAI早期核心成员Andrej Karpathy分享的LLM Wiki理念：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

![](img/15a0caab759a89abdcdd370dface706b.png)

基于这一思路，涌现出不少工具和软件，核心都是搭建一个系统，方便AI检索、理解并长期维护。我们这次用一个LLM Wiki软件配合Codex（负责整理原始资料、建立Wiki文件索引、封装和调用Skill与脚本、长期维护知识库），就能把复杂理论落地。

安装软件：https://github.com/nashsu/llm_wiki

llm_wiki的作用是构建知识图谱，它不会直接接管整个Obsidian仓库，也不会负责保存全部原始文件。

更稳妥的方式是让LLM Wiki使用独立的项目目录 /Users/shitengda/Documents/Obsidian/knowledge-base，再通过脚本和Obsidian总控台把它和真实资料库关联起来。

新手可以先直接安装软件，先熟悉Knowledge、Files、Graph和Deep Research等视图。

![](img/945f2031c208e13d8219f79099bc000c.png)

![](img/7efef9e88c85da3b8427fdad9cd6d8c8.png)

![](img/7b8ba79a737174f442a19bb6e905f768.png)

[LLM.Wiki_0.4.9_aarch64.dmg](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MGjobpqUZoHxEmxNnBMcChBMngf)

![](img/4b901f105ead683ecebb4e894f63d26f.png)

[LLM.Wiki_0.4.9_x64-setup.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Wg9gbHV0soJTymxycRhcVUVznkd)

打开软件创建项目时，建议把项目目录指向：

```
/Users/{你的设备名称}/Documents/Obsidian/knowledge-base
```

该目录下会有raw和wiki两层：raw层用于保存证据和索引，wiki层用于保存真正进入知识图谱的知识条目。Obsidian主仓库是供人类阅读的，LLM Wiki项目则是供AI编译上下文使用的，两者通过自动化脚本保持同步。

![](img/47008e215528e55d7e82e66cc5f1627e.png)

## 四）GitHub：工具和 Skill 的来源地

如果你不写代码，GitHub的核心价值主要体现在两方面：找好用的开源工具，以及获取Skill模板。

打开一个GitHub项目，重点看这四块就够了：README（项目干什么的）、Releases（稳定版入口）、Issues（他人踩过的坑）、Star数量和最近更新时间（判断项目是否活跃）。

你同样可以借助Codex开发项目，然后推到GitHub上。私有仓库只供自己或团队使用，公开仓库则任何人都能访问。例如我的https://github.com/Standed/codex-history-share是公开项目，能解决Codex从ChatGPT账号切换到API使用后，左侧聊天记录消失的问题。

![](img/4f7ce3b8438f008a6544ed7e72a390aa.png)

GitHub是程序员用于代码项目管理的专业工具，过去主要靠命令行或专用编程工具操作，现在有了Codex，安装插件并授权后就能简单使用。

![](img/47e4b30b9d7b28683f27c585b40e2fbf.png)

![](img/1e1d05a9d43bc37f0989d92cf7e4e7a9.png)

当你让Codex批量处理文件时，一定要具备回退能力。

基本原则：原始资料只读，AI生成内容写入新文件，Skill每次迭代都保留旧版本，批量操作前先备份，最好先让Codex初始化当前GitHub仓库并推送到远程。

## 五）飞书接入：两种方式不一样，别混用

飞书与Claude对接，存在两种本质不同的方式，使用之前一定要分清楚：

### 方式一：lark-cli / feishu-docx（模拟个人账号）

这类工具通过飞书个人账号Cookie来操作飞书，Agent读写文档时采用的是“你的身份”，仿佛是你本人在飞书上操作。你有权限查看的文档它就能读，没有权限的它也读不了。

- 适合场景：读取你自己的飞书文档、SOP、课程资料，相当于让Agent替你打开飞书、复制文档内容
- 凭证来源：浏览器F12抓取Cookie，有效期通常1-7天，过期需重新获取或基于新建CLI应用
- 典型工具：feishu-docx（导出飞书文档为Markdown）、lark-cli个人模式
- 安全注意：Cookie是个人身份凭证，不能提交到Git或写进代码里

```
feishu-docx export https://xxx.feishu.cn/wiki/xxx --output ./飞书文档/
```

### 方式二：飞书开放平台（AppID + AppSecret 应用机器人）

这是在飞书开放平台的开发者后台创建一个飞书应用或机器人，获取AppID和AppSecret，给机器人单独开通权限。机器人拥有独立身份，它能访问的文档范围由权限配置决定，与你的个人账号完全独立。

- 适合场景：团队自动化通知、批量写入多维表格、稳定的服务端集成；机器人可24小时运行，不依赖个人登录状态
- 凭证来源：飞书开放平台后台生成，长期有效
- 典型用途：把选题池自动写入飞书多维表格（lark-base Skill）、往群里推送通知
- 配置方式：需在文档/知识库中手动将机器人添加为成员，否则无法读取内容

```
feishu-docx config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET
lark-cli config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET
```

![](img/195f1831fc4a76471198cc7f17f1e10a.png)

![](img/7790eb8d423ad35fab6ab4040103649c.png)

> **一句话区分**
> 读取个人文档 → 个人账号（lark-cli个人模式）；
> 进行团队自动化或写入多维表格 → 应用机器人（AppID/AppSecret）。
> 两者的权限体系是独立的，请勿混用。

## 四、搭建本地内容工厂

### 一）核心认知框架

工具都了解之后，就可以动手了。但在开始前，先搞懂一个关键认知框架。

建议先看一眼总体架构图，再着手搭建目录。它说明了新版系统的三层分工：AI内容工厂资料库用于存放真实文件，Obsidian充当人工总控台，LLM Wiki负责编译AI可读的知识图谱。三者并非互相替代，而是各司其职。

![](img/d5fb3d09d0011d5f8fe9cc1775185422.png)

### 1、Karpathy 式 Agent 工程思维

先回顾一下大多数人过去怎么用AI：打开聊天窗口，把一篇文章贴进去，说“帮我梳理一下”，AI回复后你复制出来，下次想用时还得去找当时的对话记录。素材和AI的回答都在聊天框里，每次任务结束，上下文就消失了。

这种用法有三个根本性问题：

- 无法积累：每次都从零开始，AI不记得上次你整理了什么
- 无法检索：好内容埋在聊天历史里，下次想用找不到
- 无法复用：这次跑通了一个流程，下次还得重新解释一遍

Andrej Karpathy（前OpenAI核心成员、特斯拉AI负责人）在他的Agentic Engineering笔记里提出了一个核心观点的转变：把文件系统视为人与Agent协作的核心载体，而非聊天窗口。

具体来说，这意味着：

**过去**：你 → 聊天框 → AI回答 → 你复制出来（一次性，易丢失）

**最佳实践**：你利用目录结构加上AGENTS.md来向Agent表达意图；Agent通过读写文件把结果传回给你；所有内容都持久化在本地，下次Agent进来就能接着干。

文件可以长期保存，聊天记录却不能。换句话说，Agent的长期记忆就存在文件系统里。

Karpathy强调，为Agent打造良好的工作环境，比赋予它更强大的模型更为关键。这个工作环境包括：

- **工作区**：清晰的目录结构，各类文件各有固定存放位置
- **参考资料**：AGENTS.md用以告知Agent该工作区的规矩、禁区以及输出标准
- **权限边界**：哪些文件允许读写，哪些文件绝对不可碰，哪些情况必须暂停并咨询人工
- **操作手册**：Skills中已经写好的标准流程，Agent无需每次都去猜测
- **验收标准**：任务完成应有明确标志，不能只是说“整理好了”，而应是“02_知识卡片/素材索引.md中包含每篇文章的来源、主题、可复用场景”

另一个关键点是上下文窗口管理。Agent单次能处理的信息量有限，如果把所有内容都丢给它，反而会让它迷失方向。好的工厂设计让Agent每次只加载当前任务需要的那部分资料。这就是知识卡片需要结构化、素材索引需要细化到字段层级的原因——让Agent能够精准检索，而无需每次都加载整个仓库。

**落到本节课的操作意义**：

搭建内容工厂的目的，不是为了打造一个好看的文件夹，而是将你自己的工作意图写入文件系统之中。当你完成目录规划、把AGENTS.md写清楚、并将知识卡片格式统一后，这实际上相当于为Agent构建了一个“可重复进入的工作环境”。环境越清晰，Agent每次介入时的工作质量就越稳定。

下图能够帮你把Karpathy式上下文工程转化为一个具体动作：不要把所有资料一次性全部丢给AI，而是将散落的文件编译成可调用的知识层，这样AI每次进入工作区时都能获得正确的上下文。

![](img/a7a24ecb78f5607439a936a9d007c549.png)

### 2、核心操作步骤

在安装好Codex、Obsidian、llm wiki等软件环境后，就可以进行后续操作。

#### 1、建立目录结构

我们的做法十分直接：电脑中只保留两个真正的根目录，一个用于存放原始资料，另一个用于存放知识系统。

原始资料统一存放在 /Users/shitengda/Documents/AI内容工厂资料库。这里存放的是你电脑里真实存在的文件，涵盖飞书导出的文档、课程资料、公众号素材、短视频素材、合同发票、项目资产、脚本和工具代码等。

知识系统统一存放于 /Users/shitengda/Documents/Obsidian。这里包括Obsidian仓库、LLM Wiki项目、自动化脚本和生成的知识图谱页面。

目前本机已经落地的资料库目录采用中文结构，大家可以参照着搭建（让Codex去执行，记得授予完全访问权限，重要内容务必先备份）：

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

- 下载后还没确定用途的文件，先暂存在 00_待处理收件箱。
- 把文章、报告、飞书导出、会议记录等资料，归入 01_知识输入。
- 准备直接用于公众号、课程、短视频、海报的素材，放进 02_内容工厂。
- 涉及 Seedance 图书、AI 流量项目、项目管理等长期项目，存入 03_项目资产。
- 合同、发票、公司文件类，存放 04_经营资料。
- 图片、视频、音频工程、压缩包、会议录音，放进 05_媒体素材。
- 脚本、原型、插件、Skill 目录、工具代码，归入 06_工具代码。

![](img/fd07a78a277174affd0dbd0901636818.png)

![](img/0b55c9da8f0cc3cfeed6e871611f6432.png)

这个文件夹体系的目的，不在于分类显得整洁，而在于让人和人工智能都能一眼看出每个文件该放哪个位置。

需要特别说明：Obsidian 不是文件堆场，LLM Wiki 也不是硬盘目录的映射。视频、压缩包、发票、合同、安装包这些文件，不应直接扔进知识图谱中心。正确做法是把它们留在 AI内容工厂资料库里，由索引脚本记录路径，再通过 LLM Wiki 的 Source Collection 接入知识层。

#### 2、Obsidian 知识库目录搭建建议

在这个体系中，Obsidian 充当的是“人的主控中心”，而不是原始文件的存放处。

日常真正需要打开的文件是 电脑资料总图.md，路径为 /Users/shitengda/Documents/Obsidian/小石学长的仓库/电脑资料总图.md。这张总图把本地文件夹、LLM Wiki 知识图、课程 SOP、内容工厂索引以及后续产出全部连接在一起。

![](img/728953b05acde328fec5cc057c9d7e2f.png)

在 Obsidian 仓库中，我主要维护以下几块内容。“小石学长的仓库”是供人类阅读的主库，内部包含参考资料库、课程 SOP、公众号文章和自动化产物。“knowledge-base”是 LLM Wiki 项目目录，其中 raw/sources 保存证据索引，wiki/sources 保存 Source Collection，wiki/concepts 保存概念，wiki/entities 保存实体，wiki/synthesis 保存项目地图、课程 SOP 和综合判断。“_scripts”是自动化脚本目录，负责把电脑文件、Obsidian 和 LLM Wiki 打通。

最关键的人工入口有三个。电脑资料总图.md 是总览图，适合从 Obsidian 内部浏览所有资料；内容工厂与Obsidian打通总控台.md 是操作面板，说明 AI 内容工厂、Obsidian 和 LLM Wiki 怎么分工；AI内容工厂资料库索引.md 是真实文件夹索引，方便从 Obsidian 直接跳到本机文件。

核心脚本：

```
～/Documents/Obsidian/_scripts/content_factory_organizer.py
～/Documents/Obsidian/_scripts/mac_knowledge_pipeline.py
～/Documents/Obsidian/_scripts/build_obsidian_mirror.py
～/Documents/Obsidian/_scripts/compile_llm_wiki.py
～/Documents/Obsidian/_scripts/llm_wiki_graph_maintainer.py

```

content_factory_organizer.py：把下载桌面、文档等根目录下的零散文件，归档到中文资料库中。

mac_knowledge_pipeline.py：扫描本地资料，生成清单文件以及 LLM Wiki 的 mac-source-* 来源集合。

build_obsidian_mirror.py：将机器生成的图谱转换为人类可读的 Obsidian 页面。

compile_llm_wiki.py：重新构建 LLM Wiki 的入口索引和知识页面。

llm_wiki_graph_maintainer.py：维护页面关联字段、正文中的双括号链接以及反向链接。

⚠️ 提醒：每个脚本都不相同，建议大家结合自己的想法与设计，让 Codex/Claude code 生成对应脚本并执行。

> 所以我们搭建的远不止一个目录。
>
> 更准确的表述是：先把真实资料放进内容工厂资料库，再由脚本生成索引，接着让 AI 知识库编译知识网，最后回到 Obsidian 主控台进行人工判断与内容产出。这样一来，文件不会杂乱，图谱不会崩溃，人也不会迷路。

#### 3、编写 AGENTS.md

AGENTS.md（若使用 Claude Code，则命名为 CLAUDE.md）存放在项目根目录，是专门给 AI 阅读的规则文件。AI 进入工作区时会自动加载它，文件里的内容决定了 AI 在这个工厂中的行为边界。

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

#### 4、知识卡片标准格式

每次整理进入的资料，都要按统一格式输出，以便日后检索，也方便 Codex 或 Claude 二次调用：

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

#### 5、首次让 Codex 扫视工厂

目录搭好、放入几份原始素材后，首要任务是让 Codex 执行一次“只读扫视”：

```
请只读扫描这个内容工厂目录，不要修改任何文件。
先告诉我：现在有哪些资料（文件名、主题、来源）、哪些目录还是空的、哪些文件命名不规范。
然后生成一份&quot;素材索引.md&quot;，包含：文件名、来源、主题、可复用场景、是否适合做第五节内容。
保存路径：02_知识卡片/素材索引.md
不要移动、删除、覆盖任何文件。
```

完成这一步后，你就拿到了工厂的首份“库存清单”，清楚手边有什么素材、缺少什么、哪些能直接使用。

⚠️ 提醒：这仅供参考，各位依然可以根据自身情况，自行设计知识库体系。

#### 6、进阶：用 AI 知识库搭建知识网

内容工厂的核心竞争力，不在于工具堆砌，而在于知识是否越用越厚。早期常说“把 Obsidian 笔记库接入 AI 知识库”，但这句话很容易被误解为把所有原始文件直接塞进图谱。

更准确的表述是：AI 知识库负责的是编译后的知识层，而不是原始硬盘目录。

这套系统的真实链路是：真实文件先进入内容工厂资料库，脚本将它们扫描为 knowledge-base/raw/sources/mac-files/manifest.json，再生成 knowledge-base/wiki/sources/mac-source-* 这类来源集合。

接下来，AI 不会直接面对成千上万个零散文件，而是先面对一批按主题和项目整合好的来源节点，再从中提取概念、实体与综合判断。

![](img/11c0638e4e508b463ba851b105cf4487.png)

![](img/141274d5e41507e5f63dac74f0d9199b.png)

下面是我按这套流程搭建的智能大脑示意图🧠。

![](img/0633412f2d452182033fb801657477ec.png)

![](img/0f3aa2d5a473045b1f397bce502bf8f1.png)

这也是 Karpathy 风格上下文工程的落地实践。理想的 AI 代理工作环境，不是把所有东西一次性塞进模型上下文，而是通过文件系统、索引、规则和图谱，把上下文分层。原始文件用于保存证据，来源集合代表资料集合，概念与实体负责沉淀可复用知识，合成层负责形成课程、项目地图和 SOP。这样每次创作都不是从零开始，而是在已有知识层之上继续编译。

#### 7、设置 purpose.md 与 schema.md

AI 知识库项目建议放在 Obsidian 仓库的 knowledge-base 目录。这个文件夹不是普通素材库，而是 AI 编译知识网的工作区。purpose.md 告诉 AI 这个知识库存在的理由，schema.md 规定不同页面应呈现什么样子。设置这两个文件，不只是为了格式整齐，而是要让每次摄入、整理、输出都稳定落到同一套知识结构上。

purpose.md 可这样理解：它是写给 AI 的选题方向和入库标准。这个知识库主要服务 AI 代理、内容自动化、知识管理、课程生产和商业化 SOP，因此优先收录含有实操步骤、架构设计、工具对比、真实案例、复盘价值的资料。纯广告、无来源观点、难以复用的零散碎片不应进入核心图谱。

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

schema.md 则是页面分类规则。新版不再只使用 entity、concept、source_summary 三类，而是采用更贴近当前 AI 知识库项目的结构：source 代表资料集合，entity 代表工具、人物、公司、模型、脚本和平台，concept 代表方法论、流程、原则和可复用思路，synthesis 代表项目地图、课程 SOP、跨资料结论和阶段复盘，query 代表待整理问题和研究队列，overview 代表总入口。

一个健康的 AI 知识库页面，不只是有标题就行。它应当包含 type、title、tags、related，正文里还要出现明确的双括号链接。之后可用维护脚本自动处理反向链接，让 AI 知识库与 Obsidian 都能看到关系，而非只靠记忆。

![](img/b042c2112a4f4103c65d8c372be82f5b.png)

如果 AI 知识库或 Obsidian 的图谱看起来没连上，通常不是软件出了问题，而是页面之间缺少明确关系。一个健康的知识页至少要有清晰的 type、related、正文中的双括号链接，并通过脚本持续维护反向链接。图谱不是靠文件堆在一起自然形成的，而是靠链接契约被稳定维护出来的。

![](img/47f5d613a0f244aceacae3adbb5a24d9.png)

#### 8、资料写入方式

资料进入知识网有三种途径，挑一个最顺手的就行：

| 途径 | 说明 | 操作 |
| --- | --- | --- |
| 浏览时一键导入 | 浏览时发现好文章，一键导入图谱 | 参照对应插件的使用说明 |
| 本地已有文件 | 手动下载到电脑，已有 PDF/DOCX/Markdown 资料库 | 下载后放入对应目录，或交由 AI 整理 |
| AI 代理触发采集 | 让 AI 代理主动抓取并写入 | 在 AGENTS.md 中配置采集 Skill，AI 读取 RSS 或网页后直接写入笔记库并触发摄入 |

![](img/ff16adde624864e6f4919d86b4f43983.png)

#### 9、深度研究：让知识库主动补齐空缺

AI 知识库不仅是被动接收资料，它会自动扫描图谱，发现知识空白和「惊喜连接」，并触发深度研究来填补。这是它最有价值的能力。

![](img/229dace2c66c9811018030c5121fdb31.png)

三种触发方式：手动触发（你主动深入某个主题）、图谱洞察触发（系统发现异常连接并提出建议）、复查队列触发（摄入时 AI 标记的待补充项，等你确认后执行）。

执行流程：AI 读取 purpose.md 与 overview.md 生成研究主题 → 自动产生 3 条搜索查询（可编辑）→ 执行搜索、综合多方内容 → 生成 Wiki 页面并摄入，更新图谱。

**图谱洞察检测两类信号：**

| **信号类型** | **检测条件** | **意义** |
| --- | --- | --- |
| 惊喜连接 | 跨社区边界、跨类型链接、边缘与核心耦合 | 两个看似无关的知识点意外强关联，常成为选题洞察的来源 |
| 知识空白 | 孤立页面（度 ≤ 1）、稀疏社区（凝聚力 < 0.15） | 知识库在这个方向积累不足，需要主动补充 |

#### 11、知识网关联权重计算

AI 知识库使用四个信号加权计算页面关联度，信号越强，权重越高：

| **信号** | **权重** | **含义** |
| --- | --- | --- |
| 来源重叠 | ×4.0 | 两个页面引用同一来源资料——说明它们在谈同一件事 |
| 直接链接 | ×3.0 | AI 明确建立的双括号链接——显性关联 |
| 稀有共邻指数 | ×1.5 | 共同邻居越稀有、关联越强——隐性关联发现 |
| 类型亲和度 | ×1.0 | 相同页面类型的天然归属感 |

社区检测使用 Louvain 聚类算法自动分组，12 色调色板用来区分不同知识领域。知识库越大，图谱越精准，深度研究的命中率越高——这就是飞轮的起点。

补充一点，AI 知识库可以设置为中文界面，使用更方便。

![](img/5b505d3770b42e08e0d0119474824d94.png)

接下来可以配置好对应的 AI 接口，之后就能直接在这里面使用。

![](img/7ccb3d1c8e3926df7e787f7d0cade201.png)

如果需要网页搜索，可以把 Tavily 的 API 密钥设置进去，链接：tavily.com。

#### 12、用 Obsidian Bases 管控内容生命周期

AI 知识库生成的页面保存在 Obsidian 笔记库里，可以直接用 Obsidian Bases（由前置元数据驱动的数据库视图）管理内容从「原料」到「发布」的全流程：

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

**选题池——经过筛选、准备创作的素材：**

```
---
type: topic
status: candidate   # candidate / approved / archived
title: &quot;MCP 协议 2026 最新进展&quot;
priority: high
source_ref: [[原文件名]]
---
```

**发布台账——已写好等待发布的文章：**

```
---
type: article
status: draft   # draft / reviewing / ready_to_publish / published
platform: wechat
publish_date: 2026-05-10
---
```

AI 代理在 AGENTS.md 规则约束下，只有看到发布就绪状态才会触发发布操作，人工审核始终是最后一道门。

#### 13、Obsidian 与 AI 知识库共享资料时的注意点

新版方案的核心，不是把 Obsidian 与 LLM Wiki 强行挤进同一个超级仓库，而是给两者划清边界，都放在 /Users/shitengda/Documents/Obsidian 目录下协同工作。具体来说，“小石学长的仓库”负责人工阅读与内容产出；knowledge-base 承载 LLM Wiki 的结构化知识网络；_scripts 则负责两边的索引同步、镜像生成以及反向链接维护。

这样划分职责，能规避两个隐患。

- 一是防止 Obsidian 的关系图谱被海量图片、视频、压缩包和导出文件弄脏，避免噪音干扰。
- 二是避免 AI 知识图谱的入口混乱，让模型分得清哪些是原始证据，哪些是抽象概念，哪些是最终可复用的结论。

具体落地：原始素材放在 AI内容工厂资料库；证据索引写入 raw/sources；真正进入图谱的节点，分布在 wiki/sources、wiki/concepts、wiki/entities 和 wiki/synthesis。

日常维护方面，人工侧重查看 Obsidian 的“电脑资料总图”、“内容工厂与 Obsidian 打通总控台”以及“AI内容工厂资料库索引”。AI 端则主要读取 knowledge-base/wiki/index.md、mac-source-* 系列文件、概念页、实体页和 synthesis 页面。有几条底线要遵守：不要手动删除 YAML frontmatter，不要把敏感素材直接写入通用创作上下文，也不要为了让图谱好看就把全部原始资料硬塞进知识页。

#### 14、新资料摄入：RAW 批次、脱敏与模型提炼

需要补充一条关键规定：把文件移入 AI内容工厂资料库，只完成了“物理归档”，尚未真正进入知识系统。物理归档回答的是“文件以后在哪找”，而知识摄入回答的是“AI 能否理解它、引用它、关联它、基于它继续产出内容”。跳过这一步，LLM Wiki 中只会出现一堆孤立的文件名，表面有图谱，实则没有形成可复用的上下文。

新版流程要求，每一批新资料都要先建立一个 RAW 摄入批次。实际文件继续放在 AI内容工厂资料库，但 Obsidian 中的 knowledge-base/raw/sources/intake 需要保留这批资料的证据记录、标准化文本、脱敏副本以及模型提炼结果。

这样做的好处在于，无论是人还是 AI 日后回顾，都能清楚这批资料的来源、原文件当前位置、哪些内容可以公开进入知识图谱、哪些只能保留元数据。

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

1.  最容易踩坑的是敏感资料。API Key、Cookie、Token、卡密、CDK 表、客户名单、合同、发票、身份证明和财务文件，都不应直接写入通用知识图谱。正确做法不是假装它们不存在，而是建立“安全指针”：记录原文件位置、文件哈希、字段结构、用途和风险，但不要把真实密钥、卡密或个人信息写进 wiki 页面。例如一张 CDK 表可以提炼为“这是卡密发放与销售项目资产，需要建立定价、交付、核销和风控 SOP”，却不能把真实 CDK 明文放进 LLM Wiki。

1.  模型提炼应在 RAW 批次之后进行。若环境中已配置 DEEPSEEK_API_KEY，就让 DeepSeek 读取标准化文本或脱敏副本，提炼出核心观点、可复用步骤、关联实体、关联概念、后续可产出的内容形态。若暂时没有 API Key，也可以先用本地备用方式做人工或规则提炼，但必须在提炼文件中标明 extraction_method: fallback 或 manual，切勿伪装成已完成模型处理。

只有当一批资料完成“真实文件归档、RAW 批次记录、敏感信息脱敏、结构化提炼、Source/Synthesis/Concept 入图谱”这几个步骤，才算真正进入知识系统。

随后执行 llm_wiki_graph_maintainer.py，图谱中的双向链接才有意义：Source 页面知道自身来源于哪批资料，Concept 页面知道自身被哪些资料支撑，Synthesis 页面知道哪些结论可继续转化为课程、文章、短视频脚本和项目 SOP。

### 三）知识生产飞轮

将 Claude/Codex、LLM Wiki、Obsidian 和本机资料库串联起来后，完整链路不再是“单次提问、单次回答”，而是一个持续积累的知识生产飞轮。

资料先进入中文目录，脚本将其编成索引，LLM Wiki 将索引编成图谱，Obsidian 将图谱转化为人可操作的总控台，最后由 Skill 把重复流程变成课程、文章、短视频脚本和 SOP。

这不要求你背熟每个脚本的内部实现，只需要知道每天、每周、每次输出后分别该做什么：每天先接收资料，每周整理归档并编译图谱，每次内容输出完成后把新经验回流到知识库。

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

这套飞轮的日常维护命令已经固定。大家无需一开始就理解每一行代码，但需要知道这些命令分别负责什么：

```
cd /Users/shitengda/Documents/Obsidian
python _scripts/content_factory_organizer.py --dry-run
python _scripts/content_factory_organizer.py
python _scripts/mac_knowledge_pipeline.py
python _scripts/build_obsidian_mirror.py
python _scripts/compile_llm_wiki.py --use-deepseek
python _scripts/llm_wiki_graph_maintainer.py

```

第一行整理散落文件；第二行真正完成归档；第三行重建 Mac 文件索引和 Source Collection；第四行生成 Obsidian 人工导航；第五行编译 LLM Wiki 的入口和知识页；第六行维护双向链接。跑完之后，验收标准不是看“生成了多少文件”，而是看 Documents 根目录是否整洁，AI内容工厂资料库 是否采用中文目录，Obsidian 是否能打开总控台，LLM Wiki 的 wiki/index.md 是否能看到 mac-source-*，以及一份高价值资料能否讲清来源、主题、概念和可产出内容。

每完成一轮，知识库就会更厚实一些。图谱越干净，AI 后续检索越精准；SOP 越稳定，Skill 执行越少偏差；资料越有结构，课程、文章和短视频产出就越不依赖临场发挥。这就是本节课希望学员带走的核心能力。

### 四）现场演示：用一批新下载资料跑通闭环

先展示下载目录中有几份新资料，接着让 Codex 按 knowledge-pipeline Skill 处理，最后在 Obsidian 和 LLM Wiki 中看到它们变成可追溯、可链接、可复用的知识节点。

第一步，真实文件进入 AI内容工厂资料库，完成物理归档；第二步，在 knowledge-base/raw/sources/intake 中生成本次摄入批次，形成证据层；第三步，对可公开阅读的资料生成 normalized 文本，对卡密、CDK、API Key、客户名单、合同、发票等敏感资料只保留指针、哈希、字段结构和脱敏摘要；第四步，使用 DeepSeek 或备用方法提炼核心观点、关联工具、关联概念和后续可产出内容；第五步，将这批资料沉淀为 wiki/sources、wiki/synthesis、wiki/concepts 和 wiki/entities；最后运行反向链接维护，让 LLM Wiki 图谱和 Obsidian 链接都能正常显示。

新手无需死记硬背，重点是理解每条命令的职责：

```
cd /Users/shitengda/Documents/Obsidian
python _scripts/content_factory_organizer.py --dry-run
python _scripts/content_factory_organizer.py
python _scripts/mac_knowledge_pipeline.py
python _scripts/build_obsidian_mirror.py
python _scripts/compile_llm_wiki.py --use-deepseek
python _scripts/llm_wiki_graph_maintainer.py

```

特别提醒：mac_knowledge_pipeline.py 负责让电脑资料被索引，但它并不是万能的知识提炼器。真正高价值的新资料，尤其是课程资料、项目资料、表格、销售素材和工具脚本，仍然需要走 RAW 摄入批次和模型提炼。否则 LLM Wiki 只能知道“电脑里有这个文件”，却不知道“这个文件对业务有什么用、和哪些概念相关、能产出什么内容”。

现场验收也要讲清楚。跑完以后不要只看生成了多少文件，而要打开 Obsidian 的 电脑资料总图、内容工厂与Obsidian打通总控台 和 AI内容工厂资料库索引，再打开 LLM Wiki 的 Knowledge Graph，确认新资料能从 Source Collection 连接到 Concept、Entity、Synthesis。能连起来，才说明这批资料进入了知识生产系统；连不起来，就说明还停留在“文件整理”阶段。

## 五、Codex 自动化实战案例（内容过多，第五节课再讲）

以下案例可以按顺序运行，也可以任选一个作为起点。

### 案例一：飞书 SOP 沉淀成知识卡片

这是最常见的信息沉淀需求。许多人读完飞书文档就忘了，根本没有沉淀。交给 Codex 来处理：

```
请读取这篇飞书 SOP，按本地知识卡片模板整理。

重点提炼&quot;外部信息源 → 本地沉淀 → Skill 调用 → 自动化产物&quot;这条链路上的每个关键步骤。
不要展开第五节的发布和变现部分。

输出到：02_知识卡片/飞书SOP_内容工厂底座.md
```

验收时关注三点：核心链路是否讲清、来源是否保留、可复用步骤是否拆出。

### 案例二：RSS + 搜索结果变每日选题池

配合 WeWeRSS、RSS 订阅或 Tavily 搜索结果，让 Claude 定期梳理选题：

```
请基于我提供的 RSS 内容、公众号截图和 Tavily 搜索结果，整理一份 AI 行业今日选题池。

每条选题必须包含：来源、一句话摘要、实操价值（能否变成教程/案例/清单）、
素材充分度（本地有没有足够资料支撑）、适合哪个账号、是否进入第五节发布候选。

输出到：03_自动化产物/选题池/[今日日期]AI选题池.md
```

这不是简单的新闻堆砌，而是要帮你做筛选。选题池推荐字段如下：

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

把散落在飞书、Obsidian、本地文档里的资料整合成可讲课的结构：

```
请读取以下资料，生成一份 90 分钟课程大纲。

资料来源：[飞书 SOP 链接 / 本地笔记路径 / 知识卡片目录]

大纲要求包含：课程目标、学员痛点、章节安排、每章配一个真实案例、
随堂练习设计、每个 PPT 页的标题和讲师提示。

注意：先输出可审核的大纲，不要直接生成最终 PPT 文件。
```

AI 承担最耗时的部分——读资料、归纳结构、拆页、补案例。真正的审美、取舍和现场节奏，仍然由人负责。大纲审核通过后，再交给 design-ppt-decks Skill 继续生成课件。

### 案例四：AI 短剧资产整理

这个场景直观体现了 Claude 处理本地混乱文件的能力。许多人做 AI 短剧翻车，不是因为工具不够强大，而是角色设定分散、素材版本混乱、找不到最终版：

```
请扫描这个 AI 短剧项目文件夹，按角色和镜头整理素材资产表。

资产表字段：项目名、角色名、资产类型（小传/三视图/定妆图/分镜/成片）、
文件路径、当前版本、缺失内容、下一步建议。

同时标记疑似重复的文件和命名混乱的文件。

输出到：03_自动化产物/AI短剧资产/角色资产表.md
不要删除或移动任何素材文件。
```

完成后，你会得到一份清晰的"缺口清单"——哪个角色还缺三视图、哪个场景还没有分镜、哪些成片是重复的。

### 案例五：批量文章知识卡片化

把过去积累的几十篇公众号文章批量整理成结构化知识卡片——这是一次性激活历史资产的高效方法：

```
请读取 01_原始资料/公众号文章/ 目录下的所有 Markdown 文件。

对每篇文章，按知识卡片模板输出一份卡片，保存到 02_知识卡片/案例卡/ 目录。
文件命名格式：[文章标题前20字].md

处理完所有文章后，生成一份汇总表 02_知识卡片/素材索引.md，
包含：文章标题、发布日期、核心主题、推荐用途。
不要修改 01_原始资料 里的任何文件。
```

### 案例六：数据分析与周报自动化

Claude 在数据和报告场景同样高效。两个实际用例如下：

**账号数据分析**：把后台导出的粉丝数据、阅读量数据 CSV 交给 Claude，让它生成分析报告，找出爆款规律、发布时间规律、选题类型分布。

**自动生成周报**：

```
请读取 03_自动化产物/选题池/ 目录下本周所有选题池文件，
生成一份本周 AI 行业动态周报，包含：热门话题 Top5、本周最值得关注的工具、
下周可能爆发的方向。
输出到：03_自动化产物/周报/[本周日期].md
```

## 六、Skills 生态：从使用到自定义

Skills 是这套工作流中进阶的关键。先用他人的 Skill 跑通流程，再根据自己的业务需求进行定制。

### 一）一个 Skill 文件夹长什么样

以 lark-doc 为例，目录结构大致如下：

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

SKILL.md 的顶部大致长这样：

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

下方是 Markdown 正文，描述触发场景、步骤、边界和验收标准。这就是 Agent 理解"这个 Skill 是干什么、怎么执行"的全部依据。

### 二）什么时候用别人的 Skill，什么时候自己写

适合直接使用现成 Skill 的场景是通用能力：读飞书文档、操作多维表格、做 PPT、写公众号、处理表格。在你还未形成稳定业务规则之前，可以用现成 Skill 先把流程跑通，积累经验。

**判断是否该自己写 Skill** 只需要一个标准：这件事以后是否还会做三次以上？更具体的信号：同一类任务做了三次以上、每次都要重复解释人设和格式、Agent 总是在同一个位置出错、你有固定模板和输出格式。

### 三）用 skill-creator 创建新 Skill

不要只说“帮我做一个 Skill”，而是把业务场景完整描述出来：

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

把 Skill 当成新员工来培训：

**我说你听**——把规则、模板、禁区全部写进 Skill，越详细越好。

**我做你看**——拿一个真实案例跑一遍，盯着 Claude 的每一步，找出它理解偏差的地方。

**让 Claude 跑第二个案例，你只验收：把错误写进 Skill**

让 Claude 自行处理第二个案例，你只负责验收，并将问题反馈到 Skill 中。

出问题时，别只想着修复，先停下来想：这次失误能否转化为 Skill 中的一条新条款？Skill 使用越多越有价值，因为它沉淀的是你实际业务中的真实经验，而不仅仅是记录某一次的输出。

## 七、安全边界

首批适合交给机器处理的是：重复频次高、决策风险低、输出格式稳定的工作，像整理文档、编制索引、提炼要点、搭建表格骨架、起草卡片等。

暂不建议初期自动化的场景：发布账号内容（需结合平台规则判断）、删除或覆盖文件（需要人工再次确认）、涉及商业承诺的内容、账号密钥等敏感操作。

课堂底线安全守则：源文件保持只读、AI 生成内容写入新文件、修改重要文件前先备份、批量操作先列出执行计划再进行。

## 八、常见问题

### 一）不懂编程，能用 Claude Code/ Codex 吗？

完全可以。这节课不是教你敲代码，而是教你如何把任务讲清楚、把素材放妥当、把红线设好。你不用死记每条指令，但需要知道：Claude 能读取哪些内容、能写入哪些文件、什么情况下必须人工确认、运行结果会保存在哪里。

### 二）Skill 跟提示词有什么差别？

提示词适合单次任务，Skill 适合重复流程。简单判断法：如果这件事未来还会重复三次或更多，就该把它固化为 Skill。

### 三）为什么必须建立本地知识库？

对话记录不能当知识库。一个真正的知识库应该具备：支持检索、有条理、附带来源、可复用、可被 Codex/Claude 再次读取。聊天窗口无法提供这些能力。

### 四）要自动化所有事情吗？

不是。先从“重复频次高、判断风险低、输出格式固定”的任务入手。账号发布、商业承诺、删除文件、涉及强人设判断的内容，初期不宜自动化。

### 五）搭建 Obsidian AI 知识库跟电脑系统（Windows 或 Mac）有关吗？

基本没关系。

1. Mac 使用体验更好，Codex 能直接控制系统，部分复杂问题它可以直接帮你解决。
2. Windows 目前主要能通过 Chrome 浏览器或 CLI 脚本方式，部分控制你的电脑功能。

### 六）外接移动硬盘里的内容能加入知识库吗？拔掉再插上，数据还在吗？

关键在于你建库时和重新插入硬盘时，文件的路径或命名是否保持一致。若有改动，就需要重新建立链接。

### 七）Codex 已经这么强，我还会在什么场景下使用 ChatGPT 呢？

![](img/f0cca4c57ca6993d27d6290e1a4d50fe.png)

## 九、练习

核心目标：构建个人 Obsidian AI 知识库大脑，搭建好后到社群或 AI 破局知识星球的帖子下晒出成果，参考下图

![](img/d76f0d9e264b5f1429628304d7360c9e.png)

**基础练习**：建立本地内容工厂文件夹，创建 AGENTS.md 或 claude.md，放入至少三份原始资料，让 Claude 或 Codex 生成首份素材索引。完成后，你会看到一份清晰的资产清单，了解哪些资料可复用、哪些文件夹尚缺内容，并且确认 Claude 没有修改过任何原始文档。

**进阶练习**：从六个实战案例中任选其一，打通一个完整闭环——把飞书 SOP 转成知识卡片、把 RSS 转成每日选题池、把资料转成 PPT 大纲、把短剧项目转成资产表、把批量文章转成知识卡片、做数据分析周报。打通一个完整闭环，比浅尝多个更有意义。

**挑战练习**：起草一份专属 Skill 需求说明书，包括名称、业务场景、输入、输出、固定步骤、边界、验收标准，随后用 skill-creator 生成。完成之后，你就拥有了第一个真正属于自己业务的 Skill。

## 参考资料

+ Anthropic Skills 官方仓库 — 包含 skill-creator、lark-doc、lark-base 等内容的 Skills 目录
+ larksuite/cli GitHub 仓库 — 飞书 CLI 开源工具
+ cooderl/wewe-rss — 将公众号内容转换为 RSS 订阅
+ Obsidian Web Clipper — 浏览器插件，一键将网页内容保存到 Obsidian
+ [Tavily](https://tavily.com) — 专为 AI Agent 设计的搜索 API
+ [Firecrawl](https://github.com/mendableai/firecrawl) — 抓取网页内容并转换为 Markdown
+ [Andrej Karpathy Agentic Engineering Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — Agent 工程思维参考

## 最后一句话

本文真正想传达的，不是让你安装更多工具，而是帮你第一次拥有一个可复用的本地 AI 工作方式：

```
资料进来（爬取层）
→ Claude 读懂（整理层）
→ Skill 按 SOP 执行
→ 结果沉淀到知识库
→ 自动化项目持续迭代
→ 第五节再拿去做内容发布和变现（输出加工层）
```

![](img/3da98f72519bf306c6093d8b0b047883.png)

当你做到这一步，就不再是每次对 AI 从零开始提问，而是拥有了自己的内容工厂和自动化能力，与 AI 形成共生关系。