# ﻿# AI 内容工厂：把电脑打造成自动化工作台

你好，我是XXX，两本书的作者，长期研究 AI 视频与智能体自动化。

不少朋友已经学会与 AI 对话，甚至在 Obsidian 里搭起了个人知识库。可光靠人工维护，系统往往会越来越杂乱、越来越臃肿。

要打造一个能持续按规则维护、稳步增长，且让人与 AI 都能轻松检索、使用和沉淀的知识库，该怎么做？本方案围绕三大工具展开：Codex 担任智能体中枢，专门处理繁琐重复的工作，是非常平民化的生产力工具；Obsidian 充当核心大脑，是人类进行信息输入、产出和沉淀的工作台；LLM Wiki 则是面向 AI 的知识库，通过可持续维护的规范和相应软件，让人类能更直观地管理 AI 大模型层面的知识。

此外，还会借助飞书 lark-cli 这类 Agent 工具，去联通更多平台，配合 Codex 的强大能力，实现顺畅协作。

本期内容篇幅较长，将近两万字的实操干货，欢迎在知识星球帖子的评论区留言反馈。完整内容请移步飞书文档。

#AI工具# #AI编程# #AI智能体# #用AI搭建系统#

---

### 飞书文档手册：AI 自动化内容工厂，本地 Obsidian + LLM Wiki 从零开始搭建

image.png

手册出品方：西羊石团队

出品时间：2026.05.01

⚠️ 提醒：为了方便大家复制提示词，本 SOP 暂不设置权限限制。未经团队书面授权，禁止用于商业传播、转售或培训，违者将依法追究责任，目前仅面向 AI 龙哥盟成员开放。

image.png

## 一、本节要讲什么

在 AI 龙哥盟，很多人已经掌握了与 AI 对话的方法——提问、写作、分析资料、生成图片。但走到这里，大多数人仍会遇到相同的困扰：资料依然分散，流程每次都要从头开始，AI 生成的成果不知道存哪里，下次要用还得重新寻找。

本节的核心任务就是解决这个问题。我们要把 Claude 从一个"聊天工具"，变成能进入你的电脑、读取文件、整理资料、按固定流程执行的"本地助手"。课程结束，你应当拥有一个本地内容生产系统：固定的目录结构、可复用的模板集、以及稳定运行的 Skill。如此一来，未来内容产出就不用从零开始。

整个课程分为两个阶段。本节先把工厂搭建好：

外部信息源（👸号 / 飞书 / RSS / 网页）

→ 爬取层：自动把内容采集到本地

→ 整理层：Claude Code（或者 Codex）调用 Skill 提炼结构化知识

→ 形成选题池、知识卡片、PPT 大纲、项目资产

跟着实操，希望你能真正把本地 Obsidian 知识库搭建起来，做到人与 AI 都能读懂、可操作。

下节课再用工厂去发内容、做流量、做变现。用一句话概括：04 建工厂，05 用工厂发内容。

### 本节建议学习路径

如果你是初次搭建这套系统，不必一开始就理解所有工具。

更好的顺序是：先搞清楚信息从哪里来，再理解 Codex、Skills、Obsidian、LLM Wiki 各自负责什么；随后把电脑里的真实资料放入中文资料库，让 Obsidian 成为人类的总控台，让 LLM Wiki 成为 AI 读取的知识图谱。

最后，再用固定脚本维护索引和反向链接，把每次输出的文章、课程、短视频和 SOP 回流到知识库里。

阅读本指南的核心逻辑可浓缩为：先理清资料秩序，再构建知识关系，最后形成内容生产能力。

前半部分解决"资料怎么进来"，中间解决"资料放在哪里、AI 怎么读"，后半部分解决"如何持续输出并沉淀为 Skill"。

资料常散落在下载文件夹、桌面、飞书、Obsidian、聊天记录和项目目录里，每次做内容都像重新开荒；AI 虽然能回答问题，但如果没有稳定的资料入口、上下文结构和回流机制，它很难长期替你积累。

本节的主线可以浓缩为一句话：先让资料有家，再让知识有关系，最后让输出有流程。资料有家，对应的是 AI 内容工厂资料库的中文目录；知识有关系，对应的是 Obsidian 总控台、LLM Wiki 的 Source / Concept / Entity / Synthesis 图谱和双向链接；输出有流程，对应的是 Codex 调用 Skill，把文章、课程、PPT、短视频脚本和项目 SOP 做成可重复执行的生产线。

核心链路：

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

内容输出：👸号、课程、PPT、短视频、项目资料

如果学员只记得一个衡量标准，那就是：文件移动完不等于知识管理完成，AI 生成一篇文章也不等于知识沉淀完成。

真正的闭环是：每份重要资料都能追溯来源、能进入图谱、能被下一次创作调用，最后还能把新的经验写回 Obsidian 和 Skill。

## 二、数据从哪里来：爬取层基础概念

许多人搭建工厂时，容易忽略最关键的一环——数据该如何进入。内容工厂的首层并非整理，而是采集。只要这层搭建完成，后续的整理与输出才有原料可用。

### （1）Docker 容器：把 GitHub 项目变成本地能力

Docker 能把应用程序和运行所需环境打包成一个整体，因此无论运行在哪台电脑或服务器上，都能实现"一次打包，处处运行"，避免因环境差异导致程序无法启动。

简单来说，它就是把程序装进一个轻量的"盒子"里，盒子内部带齐运行所需的条件。

软件安装地址：https://www.docker.com/get-started/

安装完成后，可以用 Codex 来安装构建或部署项目，随后在 Docker 中查看。

注意⚠️：如果 Docker 镜像拉取速度较慢，可以通过以下配置加速：

Docker Engine 设置

{
  "builder": {
    "gc": {
      "defaultKeepStorage": "20GB",
      "enabled": true
    }
  },
  "experimental": false,
  "registry-mirrors": [
    "https://mirror.baidubce.com",
    "https://docker.mirrors.ustc.edu.cn",
    "https://registry.docker-cn.com",
    "https://registry.aliyuncs.com"
  ]
}

### （2）RSS：信息订阅的基础协议

RSS 是一款历经岁月考验却依然非常实用的协议，它允许任何网站把新内容直接推送给你，省去每天人工刷新的麻烦。大多数技术博客、海外媒体、GitHub 发布页面都支持 RSS。

RSS 的价值在于：你不再受平台算法决定看什么，而是自己订阅想关注的信息源，再交给 Codex 进行筛选和整理。常见的订阅工具有 Folo、Reeder（Mac/iOS）、FreshRSS（自部署，适合团队）、Inoreader（网页端）、RSSHub（谷歌插件）。

#### 1. WeWeRSS：把🛰️👸号变成 RSS

🛰️👸号官方不支持 RSS 订阅。WeWeRSS 借助🛰️读书账号，把👸号新文章转换成标准 RSS 格式，解决了这个痛点。配置完成后，你就可以用任意 RSS 阅读器订阅👸号，并将其接入 Codex 的选题整理流程，实现每日自动生成选题池。

示例：帮我本地部署 https://github.com/cooderl/wewe-rss.git 这个项目

部署完成后，打开本地 3000 端口的网址，准备一些👸号账号，只需要一篇👸号文章，点击左上角【添加】即可。然后告诉 AI，让它监控这些账号。

image.png

### （3）Tavily：专为 AI Agent 设计的搜索 API

普通搜索引擎是给人看的——结果里有广告、有噪音，还需要人工判断。

Tavily 是专门为 AI Agent 设计的搜索接口，返回干净的结构化内容，可以直接交给 Codex 处理。

典型用法：让 Codex 每天用 Tavily 搜索"AI 行业最新动态"，结果直接整理成选题池，无需你手动搜索、复制。

image.png

### （4）Firecrawl：把网页内容变成 AI 可读的结构

很多网页内容无法直接给 AI 读——广告、导航栏、乱码都会干扰理解。Firecrawl 专门解决这个问题，它抓取任意网页并转换成干净的 Markdown，让 Claude 能高效处理网页内容。适合场景：批量抓取竞品文章、处理没有 RSS 的网站、采集特定专栏。

image.png

### （5）Obsidian Web Clipper：日常浏览时一键存档

Obsidian Web Clipper 是浏览器扩展（Chrome / Firefox 均支持），它能让你在浏览网页时发现好内容，直接一点就保存到 Obsidian，并且会依照预设模板自动整理格式，利用 AI 提炼关键信息。

这是日常信息采集最顺手的方式——无需开终端、无需写脚本，在浏览器里点一下，内容就进库了。

image.png

### （6）飞书 lark-cli：把飞书文档拉进本地

飞书文档里存了大量 SOP 和课程资料。飞书 lark-cli 是命令行工具，能把飞书文档导出成本地 Markdown，让 Claude 稳定地离线处理：

如果报权限错误，需要先在飞书开放平台创建应用并配置凭证：

feishu-docx config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET

我们只需先登录飞书个人账号，弹出对应网页后授权即可，之后 AI 就能非常方便地操作我们的飞书。

### （7）三层管道：采集 → 整理 → 输出

把以上工具放到整体框架里理解：

爬取层（本节）

RSS / WeWeRSS / RSSHub → 👸号和博客信息流
Tavily → AI Agent 可用的搜索结果
Firecrawl → 任意网页内容
Obsidian Web Clipper → 日常浏览随手存
lark-cli → 飞书文档本地化

整理层（本节）

Codex + Skills → 提炼知识卡片、生成选题池、整理资产表

输出加工层（第 5 节）

👸号文章 / 📕 / 视频脚本 / 多平台发布

第四节只建前两层，第五节再接输出。先把工厂的原料和生产线搭好，才能谈发内容。

这张图把采集层放回完整链路里看：外部来源不是直接变成知识，而是先进入收件箱，再进入 AI 内容工厂资料库，经过 Obsidian 的人工判断和 LLM Wiki 的图谱编译，最后才变成能被反复调用的知识。

image.png

## 三、认识这套工具生态

除了采集工具，还需要理解整理层和管理层的工具分工：

| 工具 | 类比 | 职责 |
|------|------|------|
| Codex | 能进入工作区的本地员工 | 读取文件、整理资料、执行自动化、批量处理 |
| Skills | Agent 的岗位手册 | 让 Agent 按固定 SOP 稳定干活 |
| Obsidian | 本地知识仓库 | 长期存储知识、素材、复盘、提炼结论 |
| Obsidian Web Clipper | 信息进库的入口 | 浏览时一键保存并结构化 |
| GitHub | 工具和版本来源地 | 寻找 Skill 模板、开源工具、管理版本 |
| 飞书 / lark-cli | 协作数据库 | 文档来源 + Agent 可读写的数据接口 |

### （1）Codex：能进入工作区干活的 Agent

与之不同，Codex 并不只是一个只能回答问题的顾问。它能够进入你的文件夹，读取本地文件、修改内容、运行脚本、调用 Skill，并将结果写回你指定的位置。

官网地址：https://openai.com/codex/ 常见案例：https://developers.openai.com/codex/use-cases

image.png

给 Codex 的任务，要写成"给一个真实员工的指令"，而不是聊天问题。不要说"帮我整理一下资料"，要说"请读取这个文件夹里的 Markdown 文件，按主题、来源、核心观点整理成一张素材索引，输出到 02_知识卡片/素材索引.md，不要改动原始资料"。

补充：Codex 不是传统的文件编辑工具，所以需要结合另一个工具更好地编辑文档，建议大家多下载一个 VS Code（号称最强文本编辑器，谷歌研发的，生态完善）。

网址：https://visualstudio.microsoft.com/downloads/

image.png

更多参考后续 Codex 的系统使用。

### （2）Skills：Agent 的岗位手册（来自 Anthropic）

Skills 是整个 Claude 生态里最值得深入理解的概念。Skill 就是你给 Agent 写的岗位手册——告诉它什么场景下用这个 Skill、需要什么输入、按什么步骤做、做到什么程度算合格。

重要事实：Skills 是由 Anthropic（Claude 的母公司）在 GitHub 上开源的，仓库地址是 github.com/anthropics/skills。

#### 1. 一个 Skill 文件夹里有什么？

很多人以为 Skill 就是一个提示词文件，其实不是。打开一个 Skill 文件夹，目录通常是这样的：

skill-name/

├── SKILL.md              # 必须：Skill 的入口文件

├── scripts/              # 可选：可执行脚本，比如 Python / Bash

├── references/           # 可选：详细参考资料、规范、API 文档、流程说明

├── assets/               # 可选：模板、图片、字体、示例素材等

└── examples/             # 可选：案例、输入输出样例、最佳实践

当前最值得了解的 Skill 分为两类：

Anthropic 官方 Skill（github.com/anthropics/skills，质量有保障）

这里面就有很多处理 PDF、PPT、Excel 的 Skill，下载到本地后，解压安装包，给出文件绝对路径，让 AI 安装对应的 Skill 即可。

常见官方 Skill：

- pptx：生成标准 PowerPoint 文件，支持模板、样式、多页结构
- xlsx：生成 Excel 表格，支持公式、多 Sheet、数据格式
- docx：生成和编辑 Word 文档，支持标题层级、表格、样式
- pdf：读取和处理 PDF 内容
- frontend-design：前端 UI 设计，生成组件代码和样式规范
- canvas-design：画布类设计（视觉稿、图表布局、演示设计）
- brand-guidelines：品牌规范文档生成和风格一致性检查
- theme-factory：批量生成主题样式和配色方案
- doc-coauthoring：多人协作文档编辑工作流支持
- webapp-testing：Web 应用自动化测试（Playwright 等）
- skill-creator：元 Skill：把你的业务流程打包成新 Skill，最重要的一个
- internal-comms：企业内部沟通文档和通知自动生成

image.png

内容工厂场景常用 Skill（社区 / 自定义）：

| Skill | 做什么 | 什么时候用 |
|-------|--------|------------|
| lark-doc | 读取飞书文档，提炼内容 | 把飞书 SOP 沉淀进知识库 |
| lark-base | 读写飞书多维表格 | 选题池、资产表录入飞书 |
| wechat-mp-writer | 完整👸号文章写作和发布流程 | 第五节内容发布时用 |
| wechat-topic-intelligence | 监控👸号热点、生成选题池 | 每日选题自动化 |
| knowledge-pipeline | 全链路知识采集：从飞书/👸号/网页到 Obsidian | 批量归档整理知识库 |
| find-skills | 搜索和安装合适的 Skill | 不知道用什么 Skill 时先问它 |

#### 2. 怎么找到合适的 Skill

发现需要某个功能，但不知道有没有现成 Skill 时，有几个渠道：

- find-skills + npx skills CLI

find-skills 本身也是一个 Skill，安装后 Claude 就能帮你搜索 Skill 生态。你也可以直接在终端用：

npx skills find pptx              # 搜索 PPT 相关 Skill
npx skills find knowledge         # 搜索知识管理相关

# 零代码搭建个人 AI 内容工厂

## 技能模块获取与个性化优化

想要提升 AI 能力，命令行是最快路径。执行 `npx skills add anthropics/skills@pptx` 可安装指定能力包；输入 `npx skills check` 则能检查已有模块是否有新版本。

若想浏览全部已发布的技能，官方市场 skills.sh 是首选，支持按场景检索，每个技能页都会列出安装量、使用文档和示例。

更偏向社区、更垂直的专业场景技能，可以去 ClawHub（clawhub.ai/skills）看看，这里由社区用户贡献并按功能分类，适合寻找非官方的专业场景 Skill。

GitHub 上也有两个值得收藏的精选清单：
- travisvn/awesome-claude-skills：社区整理的技能合集
- ComposioHQ/awesome-claude-skills：侧重集成场景的技能列表

不过，市面上 skill 数量繁多，真正契合你的场景，还是需要结合 skill-creator（无论是 Anthropic 官方的，还是 Codex 内置的）并按照自己的工作流程进行优化迭代。

image.png

操作很简单：在 Codex 里输入 $skill 并选择，就能引用该技能。关键是你的业务流程和对应方案，最好先以文档形式梳理清楚。

image.png

## Obsidian：本地知识库，不只是笔记软件

Obsidian 的价值不在于界面精美，而在于本地存储、纯 Markdown 格式、支持全文搜索，且 Codex 可以直接读写。

要记住一个关键区别：聊天记录适合讨论交流，Obsidian 适合沉淀结论、构建文档间的关联。

有价值的知识不应埋在对话框里，而应整理进知识库，做到可搜索、可被 Codex 下次读取、可转化为内容生产资源，下次直接复用。

image.png

### 外部内容同步方案

除了 Obsidian Web Clipper，还可以通过笔记同步或🛰️消息来导入内容。

**🛰️信息同步**

🛰️服务号：笔记同步助手

输入 obsidian，下载软件、配置 apikey 使用插件、转发给笔记同步助手，然后在 Obsidian 点击左侧同步即可。

image.png

get 笔记同步

image.png

### 基于 LLM Wiki 搭建 AI 可读的知识图谱

仅有上述内容还不够。Obsidian 作为笔记工具已有多年，近来因 AI 兴起，它不再只是记录工具，而成为人与 AI 协作的“永生大脑”，只是缺乏一座更好的桥梁。

比较经典的方案源自 OpenAI 早期核心成员 Andrej Karpathy 分享的 LLM Wiki 理念：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f

image.png

基于这一思想，很多开发者衍生出相关工具和软件，核心都是搭建一个系统，方便 AI 检索、理解并长期维护。本次我们将使用一个 llm wiki 软件配合 Codex（负责整理原始资料、建立 wiki 文件索引、封装与调用 Skill、编写脚本、长期维护知识库），把这些复杂理论落地为可实践的方案。

安装软件：https://github.com/nashsu/llm_wiki

llm_wiki 用于构建知识图谱，它不会直接接管整个 Obsidian 仓库，也不负责保存所有原始文件。

更稳妥的做法是让 LLM Wiki 使用独立项目目录 /Users/shitengda/Documents/Obsidian/knowledge-base，再通过脚本和 Obsidian 总控台把它与真实资料库连接起来。

初学者可以直接安装软件，先熟悉 Knowledge、Files、Graph 和 Deep Research 这几个视图。

image.png

image.png

LLM.Wiki_0.4.9_aarch64.dmg

LLM.Wiki_0.4.9_x64-setup.exe

打开软件创建项目时，建议将项目目录指向：

/Users/{你的设备名称}/Documents/Obsidian/knowledge-base

该目录包含 raw 和 wiki 两层：raw 保存证据和索引，wiki 保存真正进入知识图谱的知识页。Obsidian 主仓库仍是人类阅读的地方，LLM Wiki 项目则是 AI 编译上下文的场所，两者通过自动化脚本保持同步。

image.png

## GitHub：开源工具与 Skill 模板的来源

对不写代码的人来说，GitHub 的核心价值在于两点：发现好用的开源工具，以及获取 Skill 模板。

看到一个 GitHub 项目时，关注四个要点即可：README（项目功能）、Releases（稳定版本入口）、Issues（他人踩过的坑）、Star 数量与最近更新时间（判断项目是否活跃）。

大家也可以使用 Codex 开发项目并推送到 GitHub。私有仓库仅自己或团队可见，公开仓库则任何人都能访问使用。例如我自己的 https://github.com/Standed/codex-history-share 就是公开项目，能帮助大家解决 Codex 从 ChatGPT 账号切换到 API 使用后，左侧聊天记录消失的问题。

image.png

这是程序员用于代码项目管理的专业工具，以前主要靠命令行或专用编程工具操作，现在有了 Codex，安装插件、授权后即可上手，非常简单。

image.png

image.png

当你让 Codex 批量处理文件时，一定要具备回退能力。

基本原则：原始资料只读，AI 生成的内容写入新文件，Skill 每次迭代都保留旧版本，批量操作前先备份。最好先让 Codex 初始化当前 GitHub 仓库，并推送到远程。

image.png

## 飞书接入：两种方式差异大，切勿混用

飞书与 Claude 配合有两种完全不同的接入方式，本质差异很大，使用前务必分清：

**方式一：lark-cli / feishu-docx（模拟个人账号）**

这类工具通过你的飞书个人账号 Cookie 操作飞书，Agent 读写文档时使用的是“你的身份”，就像你本人在飞书上操作一样。你能看的文档它就能读，你没权限的它也读不了。

适用场景：读取你自己的飞书文档、SOP、课程资料，相当于让 Agent 替你打开飞书、复制文档内容。

凭证来源：浏览器 F12 抓取 Cookie，有效期通常 1-7 天，过期需重新获取，或者基于新建的 CLI 应用。

典型工具：feishu-docx（将飞书文档导出为 Markdown）、lark-cli 个人模式。

安全注意：Cookie 是个人身份凭证，不能提交到 Git 或写入代码。

image.png

image.png

**方式二：飞书开放平台（AppID + AppSecret 应用机器人）**

这是在飞书开放平台开发者后台创建飞书应用/机器人，获取 AppID 和 AppSecret，给机器人单独开通权限。机器人拥有独立身份，它能访问的文档范围由权限配置决定，与你个人账号完全独立。

适用场景：团队自动化通知、批量写入多维表格、稳定的服务端集成；机器人可 24 小时运行，不依赖个人登录状态。

凭证来源：飞书开放平台后台生成，长期有效。

典型用途：把选题池自动写入飞书多维表格（lark-base Skill）、往群里推送通知。

配置方式：需要在文档/知识库里把机器人手动添加为成员，否则读不到内容。

feishu-docx config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET

lark-cli config set --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET

image.png

image.png

**一句话区分**

读取你自己的文档 → 使用个人账号（lark-cli 个人模式）；

做团队自动化服务或写入多维表格 → 使用 AppID/AppSecret（应用机器人）。

两者的权限体系独立，切勿混用。

## 搭建本地内容工厂

### 一、核心认知框架

工具认识清楚后，就可以动手了。但在开始之前，先理解一个关键的认知框架。

先看总图，再动手建目录。它解释了新版系统的三层分工：AI内容工厂资料库存放真实文件，Obsidian 作为人工总控台，LLM Wiki 负责编译 AI 可读的知识图谱。三者不是互相替代，而是各司其职。

%E7%9F%A5%E8%AF%86%E7%B3%BB%E7%BB%9F%E6%80%BB%E5%9B%BE.png

1、Karpathy 式 Agent 工程思维

先说说大多数人过去如何使用 AI：打开聊天窗口，把一篇文章粘贴进去，问“帮我整理一下”，AI 回答后，你复制出来，下次想用时再去找当时的聊天记录。资料在聊天框里，AI 的回答也在聊天框里，每次任务结束，上下文就消失了。

这种方式有三个根本缺陷：

无法积累：每次都要从零开始，AI 不记得上次你整理了什么。

无法检索：好的内容埋在聊天历史里，下次想用找不到。

无法复用：这次跑通了一个流程，下次还得重新解释一遍。

Andrej Karpathy（前 OpenAI 核心成员、特斯拉 AI 负责人）在其 Agentic Engineering 思考笔记中提出了核心视角转变：把文件系统当作 Human-Agent 协作的核心媒介，而不是聊天窗口。

具体来说，这意味着：

过去：你 → 聊天框 → AI 回答 → 你复制出来（一次性，易丢失）

最佳实践：你通过目录结构 + AGENTS.md 将意图传达给 Agent；Agent 通过读写文件把结果传回给你；所有内容持久化在本地，下次 Agent 进入就能接着干。

文件是持久的，聊天记录不是。Agent 的记忆 = 文件系统。

Karpathy 强调，为 Agent 提供良好的工作环境比给它更聪明的模型更重要。这个工作环境包括：

工作区：清晰的目录结构，每类文件有固定位置。

参考资料：AGENTS.md 告诉 Agent 这个工作区的规则、禁区、输出标准。

权限边界：哪些文件能读写，哪些绝对不能动，什么情况下必须停下来询问人工。

操作手册：Skills 里写好的标准流程，Agent 不用每次猜测。

验收标准：任务完成的具体标志是什么，而不是模糊的“整理好了”，而是“02_知识卡片/素材索引.md 里有每篇文章的来源、主题、可复用场景”。

另一个关键点是上下文窗口管理。Agent 一次能处理的信息有限，把所有东西都丢给它只会让它迷失。优秀的工厂设计让 Agent 每次只加载当前任务需要的那部分资料。这就是知识卡片要结构化、素材索引要细到字段级别的原因——方便 Agent 精准检索，不用每次加载整个仓库。

落到本节的操作意义：

搭建内容工厂不是建一个好看的文件夹，而是把你自己的工作意图“写进文件系统”。当你把目录规划好、把 AGENTS.md 写清楚、把知识卡片格式统一，你实际上是在为 Agent 建立一个“可重复进入的工作环境”。这个环境越清晰，Agent 每次进来的工作质量就越稳定。

下面这张图可以帮你把 Karpathy 式上下文工程理解为一个具体动作：不是把所有资料一次性丢给 AI，而是把散落的文件编译成可调用的知识层，让 AI 每次进入工作区时都能拿到正确的上下文。

Karpathy%E4%B8%8A%E4%B8%8B%E6%96%87%E5%B7%A5%E7%A8%8B.png

### 二、核心操作步骤

在安装好 Codex、Obsidian、llm wiki 等软件环境后，进入进一步操作。

1、建立目录结构

我们采用非常直接的做法：电脑里只保留两个真实根目录，一个放原始资料，一个放知识系统。

原始资料统一进入 /Users/shitengda/Documents/AI内容工厂资料库。这里存放你电脑里真实存在的文件，包括飞书导出的文档、课程资料、👸号素材、短视频素材、合同发票、项目资产、脚本和工具代码。

知识系统统一放在 /Users/shitengda/Documents/Obsidian。这里包含 Obsidian 仓库、LLM Wiki 项目、自动化脚本和生成的知识图谱页面。

当前已在本机落地的资料库目录采用中文结构，大家可以参考这个搭建（截图让 Codex 去操作，要授予完全访问权限，重要内容先备份）：

AI内容工厂资料库/

├── 00_待处理收件箱/

├── 01_知识输入/

│   ├── 知识星球/

│   ├── 飞书与会议纪要/

│   └── 研究报告与书籍/

├── 02_内容工厂/

│   ├── 👸号与选题/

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

image.png

image.png

刚下载、还不知道用途的文件先进入 00_待处理收件箱；

文章、报告、飞书导出和会议纪要进入 01_知识输入；

要直接用于👸号、课程、短视频和海报的素材进入 02_内容工厂；

Seedance 书籍、AI 流量项目、项目管理资料这类长期项目进入 03_项目资产；

合同、发票、公司资料进入 04_经营资料；

图片、视频、音频工程、压缩包和会议录制进入 05_媒体素材；

脚本、原型、插件、Skill 文件夹和工具代码进入 06_工具代码。

image.png

这套目录的核心不是分类好看，而是让人和 AI 都能快速判断文件该去哪里。

这里要特别强调几个重点：Obsidian 不是大文件仓库，LLM Wiki 也不是硬盘文件列表。视频、压缩包、发票、合同、安装包不应该直接塞进知识图谱中心。它们应该保留在 AI内容工厂资料库 里，由索引脚本记录路径，再通过 LLM Wiki 的 Source Collection 接入知识层。

2、Obsidian 知识库目录最佳实践

Obsidian 在这套系统中承担的是“人的总控台”，不是原始文件仓库。

我们每天真正要打开的是 电脑资料总图.md，位于 /Users/shitengda/Documents/Obsidian/小石学长的仓库/电脑资料总图.md。这张总图负责把真实文件夹、LLM Wiki 图谱、课程 SOP、内容工厂索引和后续产出串起来。

image.png

我的 Obsidian 目录里有几类关键内容。小石学长的仓库 是人看的主仓库，里面有参考资料库、课程 SOP、👸号文章和自动化产物。knowledge-base 是 LLM Wiki 项目目录，其中 raw/sources 保存证据索引，wiki/sources 保存 Source Collection，wiki/concepts 保存概念，wiki/entities 保存实体，wiki/synthesis 保存项目地图、课程 SOP 和综合判断。_scripts 是自动化脚本目录，负责把电脑文件、Obsidian 和 LLM Wiki 打通。

最重要的人工入口有三个。电脑资料总图.md 是总地图，适合从 Obsidian 进入所有资料；内容工厂与Obsidian打通总控台.md 是操作台，解释 AI 内容工厂、Obsidian 和 LLM Wiki 如何分工；AI内容工厂资料库索引.md 是真实文件夹索引，方便从 Obsidian 直接跳转到本机文件。

核心脚本：

～/Documents/Obsidian/_scripts/content_factory_organizer.py

～/Documents/Obsidian/_scripts/mac_knowledge_pipeline.py

～/Documents/Obsidian/_scripts/build_obsidian_mirror.py

～/Documents/Obsidian/_scripts/compile_llm_wiki.py

～/Documents/Obsidian/_scripts/llm_wiki_graph_maintainer.py

content_factory_organizer.py 负责把 Downloads、Desktop、Documents 根目录里的散文件归档到中文资料库。

mac_knowledge_pipeline.py 负责扫描本机资料，生成 manifest 和 LLM Wiki 的 mac-source-* Source Collection。

build_obsidian_mirror.py 负责把机器图谱镜像成人能看的 Obsidian 页面。

compile_llm_wiki.py 负责重建 LLM Wiki 的入口索引和知识页。

llm_wiki_graph_maintainer.py 负责维护 related、正文 wikilink 和反向链接。

注意⚠️：每个脚本不一样，需要大家结合自己的想法和设计思路，让 Codex/Claude Code 去生成对应脚本并执行。

所以我们不是只是建一个目录。

更准确的说法是：先把真实资料放进 AI内容工厂资料库，再让脚本生成索引，接着让 LLM Wiki 编译知识图谱，最后回到 Obsidian 的总控台做人工判断和内容输出。这样文件不会乱，图谱不会炸，人也不会迷路。

3、写 AGENTS.md

AGENTS.md（如果你使用的是 claude code，则称为 CLAUDE.md）是放在项目根目录里、专门写给 Claude 看的规则文件。AI 进入这个工作区时会自动读取它，这里写什么就决定了 AI 在这个工厂里的行为边界。

# 本地内容工厂工作规则

你在这个项目中负责资料整理、知识卡片提炼、自动化产物生成和 Skill 迭代建议。

## 工作原则

进入工作区后，先读取 00_项目规则，再处理具体任务。

01_原始资料 目录只读，任何情况下不得修改。

所有新产物写入 02_知识卡片 或 03_自动化产物。

# 人机协作内容工厂：从素材入库到知识复利

🛑 安全底线：任何文件删除、覆盖或对外发布动作，都要事先经过人工确认；每一份输出都要附带完整来源，不得遗漏。

## 交付要求
标题清晰、出处明确、可复制步骤完整、后续行动建议清晰。

原理
image.png
image.png
image.png

## 4、素材卡片通用模板：让每份资料都能被 AI 二次调用

每条新素材入库时，请套用下面这个统一格式，既便于检索，也能让模型直接调用：

# [标题]



采集时间：[日期]

适用场景：[什么情况下会用到这份资料]

## 核心观点
[列出 3-5 条关键结论]

## 可复用步骤
[拆解出可以直接套用的操作流程]

## 案例和证据
[支撑核心观点的具体例子]

## 可以用在哪里
选题池 / PPT 大纲 / 课程案例 / 第五节内容发布

## 风险和边界
[这份资料的局限性，不适用的场景]

## 5、首次让 Codex 扫描资料库：生成“库存清单”

目录搭好、放入几份原始资料后，头一件事是让 Codex 对资料库做“只读扫描”，严禁任何写入、修改或删除操作。

先让它盘点：目前有哪些资料（文件名、主题、来源）、哪些目录还是空的、哪些文件命名不规范。

再生成一份“素材索引.md”，里面包括：文件名、来源、主题、可复用场景、是否适合做第五节内容。

保存位置：02_知识卡片/素材索引.md

不要挪动、删掉或覆盖任何文件。

完成后，你手里就握有工厂的第一份“库存清单”，清楚现有素材、缺什么、哪些能直接用。

## 6、进阶：用 LLM Wiki 构建知识图谱，让知识越积越深

搭内容工厂，工具多寡不是关键，关键是知识能否被反复使用而不断沉淀。过去常听到“把 Obsidian Vault 接入 LLM Wiki”，这话容易被理解成把所有原始文件直接塞进图谱。

更准确的说法是：LLM Wiki 负责的是编译后的知识层，而不是原始硬盘目录。

实际链路是这样：真实文件先进入 AI内容工厂资料库，脚本扫描后生成 knowledge-base/raw/sources/mac-files/manifest.json，进而产生 knowledge-base/wiki/sources/mac-source-* 这类 Source Collection。

AI 后续不再直面几千个散落文件，而是先梳理一批按主题和项目归并后的 Source 节点，再从中提取概念、实体并做综合判断。

image.png

llm wiki 建立好索引后示意图
image.png

以下是我按这套流程搭建的 AI 大脑🧠图片。

image.png

image.png

这也是 Karpathy 式上下文工程的落地。理想的 Agent 工作环境，不是把所有东西一次性扔进上下文窗口，而是用文件系统、索引、规则和图谱把上下文分层。真实文件负责保存证据，Source Collection 负责代表资料集合，concept 和 entity 负责沉淀可复用知识，synthesis 负责形成课程、项目地图和 SOP。这样每次创作都不是从零开始，而是在已有知识层上继续编译。

## 7、配置 purpose.md 与 schema.md

建议把 LLM Wiki 项目放在 /Users/shitengda/Documents/Obsidian/knowledge-base。这个目录不是普通素材文件夹，而是 AI 用来编译知识图谱的工作区。purpose.md 告诉 AI 这个知识库为什么存在，schema.md 约束不同页面应该长什么样。配置这两个文件，目的不是追求格式感，而是让每次摄入、整理和输出都能稳定落到同一套知识结构上。

purpose.md 可理解为写给 AI 的选题方向和收录标准。这个知识库主要服务 AI Agent、内容自动化、知识管理、课程生产和商业化 SOP，所以优先收录有实操步骤、有架构设计、有工具对比、有真实案例、有复盘价值的资料。纯广告、无来源观点、无法复用的零散信息不应该进入核心图谱。

Project Purpose

Goal

把 Obsidian、知识星球、飞书、👸号和网页采集资料整理成一个可被人和 AI 共同使用的个人知识操作系统。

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

schema.md 是页面类型规则。新版不再只使用 entity、concept、source_summary 三类，而是采用更接近当前 LLM Wiki 项目的结构：source 代表资料集合，entity 代表工具、人物、公司、模型、脚本和平台，concept 代表方法论、流程、原则和可复用思路，synthesis 代表项目地图、课程 SOP、跨资料结论和阶段复盘，query 代表待整理问题和研究队列，overview 代表总入口。

一个健康的 LLM Wiki 页面不只是有标题。它应该有 type、title、tags、related，正文里也应该出现明确的 [[wikilink]]。后续通过 llm_wiki_graph_maintainer.py 自动维护反向链接，让 LLM Wiki 和 Obsidian 都能看到关系，而不是只靠脑子记。

image.png

如果 LLM Wiki 或 Obsidian 的图谱看起来没有正常连上，通常不是软件坏了，而是页面之间缺少显式关系。一个健康的知识页至少要有清楚的 type、related、正文里的 [[wikilink]]，并通过脚本持续维护 backlinks。图谱不是靠文件堆在一起自然形成的，而是靠链接契约被稳定维护出来的。

%E5%8F%8C%E5%90%91%E9%93%BE%E6%8E%A5%E6%9C%BA%E5%88%B6.png

## 8、知识摄入

资料进入知识图谱有三种方式，选一个最顺手的用就行：

入口 | 适合场景 | 操作方式
---|---|---
Chrome 插件 / Obsidian 同步助手 | 浏览时发现好文章，一键送入图谱 | 具体看对应插件的使用说明
手动下载到电脑本地 | 已有 PDF/DOCX/Markdown 资料库 | 手动下载后放到对应目录，或者让 AI 整理
Claude/Codex 触发采集 | 让 Agent 主动抓取并摄入 | 在 AGENTS.md 里配置采集 Skill，Claude 读取 RSS/网页后直接写入 Vault 并触发摄入

## 9、Deep Research：让知识库主动补全空白

LLM Wiki 不只是被动接收资料，它会自动扫描图谱，发现知识空白和「惊奇连接」，并触发深度研究来补全。这是它最有价值的能力。

image.png

llm wiki Deep Research 功能

三种触发方式：手动触发（你主动深入某个主题）、图谱洞察触发（系统发现异常连接并给出建议）、Review 队列触发（摄入时 LLM 标记的待补充项，等你确认后执行）。

执行流程：LLM 读取 purpose.md + overview.md 生成研究主题 → 自动生成 3 条搜索查询（可编辑）→ 执行搜索、综合多来源内容 → 生成 Wiki 页面并摄入更新图谱。

图谱洞察检测两类信号：

信号类型 | 检测条件 | 意义
---|---|---
惊奇连接 | 跨社区边、跨类型链接、边缘↔核心耦合 | 两个看似不相关的知识点意外强关联，往往是选题洞察的来源
知识空白 | 孤立页面（degree ≤ 1）、稀疏社区（cohesion < 0.15） | 知识库在这个方向积累不足，需要主动补充

## 11、知识图谱的关联权重算法

LLM Wiki 用四个信号加权计算页面关联度，越强的信号权重越高：

信号 | 权重 | 含义
---|---|---
来源重叠 | ×4.0 | 两个页面引用同一来源资料——说明它们在谈同一件事
直接链接 | ×3.0 | LLM 明确创建的 [[wikilink]]——显性关联
Adamic-Adar 指数 | ×1.5 | 共同邻居越稀有、关联越强——隐性关联发现
类型亲和度 | ×1.0 | 相同页面类型的天然归属感

社区检测使用 Louvain 算法自动聚类，12 色调色板区分不同知识领域。知识库越大，图谱越精准，Deep Research 的命中率越高——这就是飞轮的起点。

补充，llm wiki 可以设置成为中文，方便使用。

image.png

然后可以配置好对应的 AI 的 api，则后续可以直接在这里面使用。

image.png

如果需要网页搜索，可以把tavily 的 apikey 设置进来，链接：https://tavily.com/。

image.png

## 12、用 Obsidian Bases 管理内容生命周期

LLM Wiki 生成的页面保存在 Obsidian Vault 里，可以直接用 Obsidian Bases（frontmatter 驱动的数据库视图）管理内容从「原料」到「发布」的全流程：

素材池——采集进来的原始内容：

---

type: source

status: raw

source_url: https://...

collected_at: 2026-05-06

topic_tags: [AI Agent, MCP]

---

选题池——经过筛选、准备创作的素材：

---

type: topic

status: candidate   # candidate / approved / archived

title: "MCP 协议 2026 最新进展"

priority: high

source_ref: [[原文件名]]

---

发布台账——已写好等待发布的文章：

---

type: article

status: draft   # draft / reviewing / ready_to_publish / published

platform: wechat

publish_date: 2026-05-10

---

Claude/Codex 在 AGENTS.md 的规则约束下，只有看到 status: ready_to_publish 才会触发发布操作，人工审核始终是最后一道门。

## 13、Obsidian 与 LLM Wiki 共用资料时的注意事项

新版系统不是简单地让 Obsidian 和 LLM Wiki 共用同一个大 Vault。更稳定的做法是让它们在 /Users/shitengda/Documents/Obsidian 下面分工协作：小石学长的仓库 负责人看和内容输出，knowledge-base 负责 LLM Wiki 的结构化知识图谱，_scripts 负责在两者之间同步索引、镜像和反向链接。

这个分工可以避免两个问题。

第一个问题是 Obsidian 图谱被原始文件污染，几千个图片、视频、压缩包和导出文件都会变成噪音。

第二个问题是 LLM Wiki 的图谱入口混乱，AI 不知道哪些是证据，哪些是概念，哪些是最终可复用的结论。新版做法把原始文件留在 AI内容工厂资料库，把证据索引放在 raw/sources，把真正进入知识图谱的节点放在 wiki/sources、wiki/concepts、wiki/entities 和 wiki/synthesis。

日常维护时，人工主要看 Obsidian 的 电脑资料总图、内容工厂与Obsidian打通总控台 和 AI内容工厂资料库索引。

AI 主要读 knowledge-base/wiki/index.md、mac-source-*、概念页、实体页和 synthesis 页面。

不要手动删除 YAML frontmatter，不要把敏感资料直接写进通用创作上下文，也不要为了图谱好看把所有原始资料硬塞成知识页。

## 14、新资料摄入：RAW 批次、脱敏与模型提炼

这里要补一条非常重要的规则：把文件移动到 AI内容工厂资料库，只是完成了物理归档，还没有真正进入知识系统。物理归档解决的是“这个文件以后去哪找”，知识摄入解决的是“AI 以后能不能理解它、引用它、连接它、拿它继续生产内容”。如果跳过这一步，LLM Wiki 里就只会出现一堆孤立文件名，看起来有图谱，实际上没有形成可复用的上下文。

新版流程里，每一批新资料都应该先形成一个 RAW 摄入批次。真实文件仍然放在 AI内容工厂资料库，但 Obsidian 的 knowledge-base/raw/sources/intake 里要保留这一批资料的证据记录、标准化文本、脱敏副本和模型提炼结果。

这样做的好处是，未来无论是人还是 AI 回头看，都能知道这批资料从哪里来、原文件现在放在哪里、哪些内容可以公开进入知识图谱、哪些内容只能保留元数据。

标准结构是这样的：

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

这里最容易出问题的是敏感资料。像 API Key、Cookie、Token、卡密、CDK 表、客户名单、合同、发票、身份证明和财务资料，都不能直接进入通用知识图谱。正确做法不是假装这些资料不存在，而是给它们建立“安全指针”：记录原文件位置、文件哈希、字段结构、用途和风险，但不把真实密钥、卡密或个人信息写进 wiki 页面。比如一张 CDK 表可以提炼出“这是卡密发放与销售项目资产，需要建立定价、交付、核销和风控 SOP”，但不能把真实 CDK 明文放进 LLM Wiki。

模型提炼也应该发生在 RAW 批次之后。如果环境里已经配置好 DEEPSEEK_API_KEY，就让 DeepSeek 读取标准化文本或脱敏副本，提炼出核心观点、可复用步骤、关联实体、关联概念、后续可产出的内容形态。如果暂时没有 API Key，也可以用本地备用方法先做人工/规则提炼，但必须在提炼文件里标明 extraction_method: fallback 或 manual，不要把它伪装成已经经过模型处理。

只有当一批资料完成了“真实文件归档、RAW 批次记录、敏感信息脱敏、结构化提炼、Source/Synthesis/Concept 入图谱”这几步，它才算真正进入了知识系统。

后面再跑 llm_wiki_graph_maintainer.py，图谱里的双向链接才会有意义：Source 页面知道自己来自哪批资料，Concept 页面知道自己被哪些资料支撑，Synthesis 页面知道哪些结论可以继续变成课程、文章、短视频脚本和项目 SOP。

## 三）、知识生产飞轮

把 Claude/Codex、LLM Wiki、Obsidian 和本机资料库接在一起后，完整链路不再是“问一次 AI，得到一个答案”，而是一个持续积累的知识生产飞轮。

资料先进入中文目录，脚本把资料编成索引，LLM Wiki 把索引编成图谱，Obsidian 把图谱变成人能操作的总控台，最后再由 Skill 把重复流程变成课程、文章、短视频脚本和 SOP。

它不要求你记住每个脚本的内部实现，只要求你知道每天、每周、每次输出后分别要做什么：每天先接住资料，每周整理归档和编译图谱，每次完成内容输出后把新经验回流到知识库。

%E5%B0%8F%E7%99%BD%E7%9F%A5%E7%AE%A1%E7%90%86SOP.png

新版飞轮可以这样理解：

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

👸号文章、课程课件、短视频脚本、项目复盘

这套飞轮的日常维护命令已经固定下来。大家不需要一开始理解每一行代码，但要知道这些命令分别在做什么：

cd /Users/shitengda/Documents/Obsidian

python _scripts/content_factory_organizer.py --dry-run

python _scripts/content_factory_organizer.py

python _scripts/mac_knowledge_pipeline.py

python _scripts/build_obsidian_mirror.py

python _scripts/compile_llm_wiki.py --use-deepseek

python _scripts/llm_wiki_graph_maintainer.py

第一行整理散落文件，

第二行真正归档文件，

第三行重建 Mac 文件索引和 Source Collection，

第四行生成 Obsidian 人工导航，

第五行编译 LLM Wiki 的入口和知识页，

# 本地 AI 内容工厂搭建全攻略

跑完流程后，怎么验收？重点不在“产出了多少文件”，而在检查以下几点：Documents 根目录是否保持整洁、AI 内容工厂资料库是否采用中文文件夹、Obsidian 总控台能否正常打开、LLM Wiki 的 wiki/index.md 能否列出 mac-source-* 条目，以及任意一份高价值资料能否清楚交代来源、主题、核心概念和可产出内容。

跑完一轮，知识库就会更厚实。图谱越整洁，AI 后续检索越精准；SOP 越稳定，Skill 执行越少跑偏；资料结构越好，课程、文章和短视频的产出越不依赖临场发挥。这便是本节课希望学员掌握的核心能力。

四）现场演示：新资料跑通完整闭环

先展示下载目录里的新资料，再让 Codex 按 knowledge-pipeline Skill 处理，最后在 Obsidian 和 LLM Wiki 中看到它们变成可追溯、可链接、可复用的知识节点。

第一步，把真实文件放入 AI 内容工厂资料库，完成物理归档；
第二步，在 knowledge-base/raw/sources/intake 下生成本次摄入批次，形成证据层；
第三步，对公开可读资料生成标准化纯文本；对卡密、CDK、API Key、客户名单、合同、发票等敏感资料，只保留指针、哈希、字段结构和脱敏摘要；
第四步，用 DeepSeek 或备用方案提炼核心观点、关联工具、关联概念和后续可产出的内容；
第五步，将资料沉淀为 wiki/sources、wiki/synthesis、wiki/concepts 和 wiki/entities，随后运行反向链接维护，确保 LLM Wiki 图谱和 Obsidian 链接都能正常显示。

新手不必背诵命令，关键是明白每条指令的职责：

```bash
cd /Users/shitengda/Documents/Obsidian
python _scripts/content_factory_organizer.py --dry-run
python _scripts/content_factory_organizer.py
python _scripts/mac_knowledge_pipeline.py
python _scripts/build_obsidian_mirror.py
python _scripts/compile_llm_wiki.py --use-deepseek
python _scripts/llm_wiki_graph_maintainer.py
```

特别提醒：mac_knowledge_pipeline.py 只是负责让电脑资料被索引，并非万能的知识提炼器。真正高价值的新资料，尤其是课件、项目文档、表格、销售素材和工具脚本，仍然要走 RAW 摄入批次和模型提炼流程。否则，LLM Wiki 只知道“电脑里有这个文件”，而不知道“这个文件对业务有什么用、和哪些概念相关、能产出什么内容”。

验收时也要讲明白。跑完后，不要只看生成了多少文件，要打开 Obsidian 的“电脑资料总图”、内容工厂与 Obsidian 打通总控台、AI 内容工厂资料库索引，再打开 LLM Wiki 的 Knowledge Graph，确认新资料能从 Source Collection 连通到 Concept、Entity、Synthesis。连得通，才说明这批资料已进入知识生产系统；连不通，就还停留在“文件整理”阶段。

五、Codex 自动化实战案例（第五节课再讲）

以下案例可按顺序跑，也可任选一个作为切入点。

案例一：飞书 SOP 沉淀成知识卡片

这是最常见的信息沉淀需求。很多人看完飞书文档就忘了，没有沉淀。让 Codex 来做：

请读取这篇飞书 SOP，按本地知识卡片模板整理。
重点梳理“外部信息源 → 本地沉淀 → Skill 调用 → 自动化产物”链路上的每个关键环节。
不要展开第五节的发布和变现部分。
输出到：02_知识卡片/飞书SOP_内容工厂底座.md

验收关注三点：核心链路是否讲清、来源是否保留、可复用步骤是否拆出来。

案例二：RSS + 搜索结果变每日选题池

配合 WeWeRSS、RSS 订阅或 Tavily 搜索结果，让 Claude 定期整理选题：

请基于我提供的 RSS 内容、👸号截图和 Tavily 搜索结果，整理一份 AI 行业今日选题池。
每条选题必须包含：来源、一句话摘要、实操价值（能否变成教程/案例/清单）、素材充分度（本地有没有足够资料支撑）、适合哪个账号、是否进入第五节发布候选。
输出到：03_自动化产物/选题池/[今日日期]AI选题池.md

这不是新闻堆砌，而是帮你做筛选。选题池推荐字段：

| 字段 | 作用 |
|------|------|
| 标题 | 原始热点或资料标题 |
| 来源 | RSS、👸号、飞书、GitHub、搜索结果 |
| 摘要 | 30 秒看懂 |
| 适合账号 | AI 工具、AI 视频、AI 短剧、AI 智能体 |
| 实操价值 | 能否变成教程、案例、清单 |
| 素材充分度 | 本地有没有足够资料支撑 |
| 第五节可发布 | 是 / 否 |

案例三：散乱资料变 PPT 课程大纲

把散落在飞书、Obsidian、本地文档里的资料整合成可讲课的结构：

请读取以下资料，生成一份 90 分钟课程大纲。
资料来源：[飞书 SOP 链接 / 本地笔记路径 / 知识卡片目录]
大纲要求包含：课程目标、学员痛点、章节安排、每章配一个真实案例、随堂练习设计、每个 PPT 页的标题和讲师提示。
注意：先输出可审核的大纲，不要直接生成最终 PPT 文件。

Claude 负责最耗时的部分——读资料、归纳结构、拆页、补案例。真正的审美、取舍和现场节奏，仍然由人负责。大纲审核通过后，再交给 design-ppt-decks 技能继续生成课件。

案例四：AI 短剧资产整理

这个场景直观体现了 Claude 处理本地混乱文件的能力。很多人做 AI 短剧翻车，不是工具不够强，而是角色设定散、素材版本乱、找不到最终版：

请扫描这个 AI 短剧项目文件夹，按角色和镜头整理素材资产表。
资产表字段：项目名、角色名、资产类型（小传/三视图/定妆图/分镜/成片）、文件路径、当前版本、缺失内容、下一步建议。
同时标记疑似重复的文件和命名混乱的文件。
输出到：03_自动化产物/AI短剧资产/角色资产表.md
不要删除或移动任何素材文件。

完成后，你就有了一份清晰的“缺口清单”——哪个角色还缺三视图、哪个场景还没有分镜、哪些成片是重复的。

案例五：批量文章知识卡片化

把过去积累的几十篇👸号文章批量整理成结构化知识卡片——一次性盘活历史资产的高效方法：

请读取 01_原始资料/👸号文章/ 目录下的所有 Markdown 文件。
对每篇文章，按知识卡片模板输出一份卡片，保存到 02_知识卡片/案例卡/ 目录。
文件命名格式：[文章标题前20字].md
处理完所有文章后，生成一份汇总表 02_知识卡片/素材索引.md，包含：文章标题、发布日期、核心主题、推荐用途。
不要修改 01_原始资料 里的任何文件。

案例六：数据分析与周报自动化

Claude 在数据和报告场景同样高效。两个实际用例：

账号数据分析：把后台导出的粉丝数据、阅读量数据 CSV 丢给 Claude，让它生成分析报告，找出爆款规律、发布时间规律、选题类型分布。
自动生成周报：
请读取 03_自动化产物/选题池/ 目录下本周所有选题池文件，生成一份本周 AI 行业动态周报，包含：热门话题 Top5、本周最值得关注的工具、下周可能爆发的方向。
输出到：03_自动化产物/周报/[本周日期].md

六、Skills 生态：从使用到自定义

Skills 是这套工作流里进阶的关键。先用别人的 Skill 跑通流程，再根据自己的业务需求定制。

一、一个 Skill 文件夹长什么样

以 lark-doc 为例，目录结构大概是这样：

lark-doc/
├── SKILL.md          ← Agent 读的核心定义
├── README.md         ← 人类读的安装说明
├── assets/
│   ├── output-template.md    ← 输出格式模板
│   └── examples/             ← 示例输入输出
└── scripts/
    ├── install.sh            ← 安装依赖
    └── check-permissions.sh  ← 检查飞书权限配置

SKILL.md 的顶部大概长这样：

```yaml
---
name: lark-doc
description: 当用户提供飞书文档链接或文档 ID，需要读取内容并整理时使用。
version: 1.2.0

requires:
  - lark-cli
  - feishu-docx
---
```

下面是 Markdown 正文，描述触发场景、步骤、边界和验收标准。这就是 Agent 理解“这个 Skill 是干什么的、怎么执行”的全部依据。

二、什么时候用别人的 Skill，什么时候自己写

适合直接用现成 Skill 的场景是通用能力：读飞书文档、操作多维表格、做 PPT、写👸号、处理表格。在你还没形成稳定业务规则之前，用现成 Skill 先把流程跑通，积累经验。

判断是否该自己写 Skill 只需要一个标准：这件事以后还会做三次以上吗？更具体的信号：同一类任务做了三次以上、每次都要重复解释人设和格式、Agent 总是在同一个地方犯错、你有固定模板和输出格式。

三、用 skill-creator 创建新 Skill

不要只说“帮我做一个 Skill”，而是把业务场景描述完整：

使用 skill-creator，帮我创建一个 Skill。
业务场景：
我经常需要把飞书 SOP、知识星球内容、👸号文章整理进 Obsidian，供后续做课程、PPT 和选题池使用。
输入：飞书链接、Markdown 文件、本地文件夹
输出：知识卡片、素材索引、可讲案例、第五节候选选题
固定流程：
先读取来源 → 提炼核心观点 → 拆可复用步骤 → 标记案例类型 → 保存到指定目录
边界：
不覆盖原文件，不发布内容，不处理账号密钥，来源不清楚时必须标注
验收标准：
来源可追溯、结构统一、能被下一次任务直接调用

四、Skill 三段式训练法

把 Skill 当作新员工来培训：
我说你听——把规则、模板、禁区全部写进 Skill，越清楚越好。
我做你看——拿一个真实案例跑一遍，盯着 Claude 的每一步，找出它理解错的地方。
你做我看——让 Claude 独立跑第二个案例，你只做验收，把错误写回 Skill 里。

每次出错之后最重要的一步是问自己：这个错误能不能变成 Skill 里的一条新规则？这就是 Skill 越用越值钱的原因——它在积累你业务里的真实经验，不只是记录一次结果。

七、安全边界

适合先自动化的是重复次数高、判断风险低、输出格式固定的任务：整理资料、生成索引、提炼摘要、建立表格结构、生成草稿卡。

不适合第一阶段自动化的是：账号发布（涉及平台规则判断）、删除和覆盖文件（需要人工二次确认）、商业承诺相关内容、账号密钥相关操作。

课堂最低安全规则：原始资料只读，AI 产物写到新文件，重要文件修改前备份，批量操作先输出计划再执行。

八、常见问题

一、我不会代码，可以学 Claude Code/ Codex 吗？

可以。本节课不是教你写代码，而是教你把任务讲清楚、把资料放清楚、把边界设清楚。你不需要记住每条命令，但要知道 Claude 能读什么、能写什么、什么时候必须人工确认、结果放在哪里。

二、Skill 和提示词有什么区别？

提示词适合一次性任务，Skill 适合重复流程。判断标准很简单：这件事以后还会做三次以上，就应该考虑写成 Skill。

三、为什么一定要有本地知识库？

因为聊天记录不是知识库。真正的知识库必须满足：能搜索、有结构、有来源、能复用、能被 Codex/ Claude 重新读取。这些是聊天框做不到的。

四、自动化是不是越多越好？

不是。先自动化重复次数高、判断风险低、输出格式固定的任务。账号发布、商业承诺、删除文件、需要强人设判断的内容，不要一开始就自动化。

五、搭建 Obsidian AI 知识库跟电脑系统有关系吗，Windows 或者 Mac？

无关。
Mac 更好，Codex 能直接操控，有一些比较复杂的问题它直接操作帮你做好。
Windows 现在最多只能操控 Chrome 浏览器和用 CLI 写脚本的方式操控你的部分功能。

六、电脑外接的移动硬盘的内容也可以整理进知识库吗？如果拔掉再插上数据还在吗？

取决于你构建的时候和你插上的时候有没有改变位置或者是重新命名，如果有这种操作，需要重新建立链接。

七、Codex 都这么强了，我还在什么场景下用 ChatGPT 呢？

image.png

九、练习

核心：搭建自己的 Obsidian AI 知识库大脑，搭建完之后发群里或者 AI 赚钱知识星球帖子下，参考下图

image.png

基础练习：建好本地内容工厂目录，写好 AGENTS.md 或者 claude.md，放入至少三份原始资料，让 Claude 或者 codex 生成第一份素材索引。做完之后你应该能看到一份清楚的库存清单，知道哪些资料可以复用、哪些目录还缺内容、Claude 没有改坏任何原文件。

进阶练习：从六个实战案例里任选一个跑通——飞书 SOP 变知识卡片、RSS 变每日选题池、资料变 PPT 大纲、短剧项目变资产表、批量文章知识卡片化、数据分析周报。先跑通一个完整闭环，比浅尝多个有意义。

挑战练习：写一份自己的 Skill 需求文档，包含名字、业务场景、输入、输出、固定步骤、边界、验收标准，然后用 skill-creator 生成它。完成之后你就拥有了第一个真正属于自己业务的 Skill。

参考资料

Anthropic Skills 官方仓库 — Skills 目录，包含 skill-creator、lark-doc、lark-base 等
larksuite/cli GitHub 仓库 — 飞书 CLI 开源工具
cooderl/wewe-rss — 把👸号转成 RSS 订阅
Obsidian Web Clipper — 浏览器扩展，一键保存内容到 Obsidian
Tavily — 专为 AI Agent 设计的搜索 API
Firecrawl — 网页内容抓取并转 Markdown
Andrej Karpathy Agentic Engineering Gist — Agent 工程思维参考

最后一句话

我们这一篇文章的真正目标不是让你多装几个工具，而是让你第一次拥有一个可复用的本地 AI 工作系统：

资料进来（爬取层）
→ Claude 读懂（整理层）
→ Skill 按 SOP 执行
→ 结果沉淀到知识库
→ 自动化项目持续迭代
→ 第五节再拿去做内容发布和变现（输出加工层）

image.png

当你能做到这一步，你就不再是每次从零问 AI 的人，而是开始拥有自己的内容工厂和自动化能力，和 AI 共生！