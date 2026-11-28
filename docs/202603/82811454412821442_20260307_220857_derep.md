# 我把内容运营日常交给 AI 助手





> 原文：https://wx.zsxq.com/dweb2/index/topic_detail/82811454412821442

太阳鸟来交作业。这次参与龙哥组织的 OpenClaw 赏金猎人活动，先谢谢他提供交流场。下面分享我用 OpenClaw 搭建内容自动化副驾的过程：从追踪热点、产出文章，到多端投放，一个助手承担大部分机械工作。

## 缘起：我为何打造个人品牌运营副驾？

做内容的人最头疼的，往往不是灵感，而是每天稳定更新。

找方向、盯热点、写稿、调版式、定时发布，一圈下来时间被切得七零八落。真正需要脑子的环节只有写作，其他更像流水线。

我长期做人工智能方向的内容，于是决定让 AI 接手重复劳动：用 OpenClaw 搭一个个人品牌运营副驾，我专注核心表达。

方案已运行两周，结果比预期好：

1. 自动检索人工智能热点内容，每天 2-3 次

2. 沉淀 50 条以上爆款标题和选题灵感

3. 自动成稿，并同步到博客与订阅号

4. 技能目录站保持更新，5400 多条技能数据每天刷新

5. 多角色智能体协同，总控、研究、代码维护各有分工

下面拆解搭建过程。

## 一、OpenClaw 是什么？

它属于开放源代码的智能体平台，主要能力有四类：

1. Skills 扩展机制：像安装手机应用一样给助手增加能力

2. 多角色协同：多个智能体可以组队完成复杂任务

3. 数据本地化：资料保存在本机，隐私更可控

4. 配置轻量：一条指令即可装载技能，不必复杂部署

我的副驾就以它为底座，架构思路是：总控助理统筹，专业技能补位，多个角色分工执行。

## 二、我装载了哪些 Skills？

Skills 可以理解为能力模块，每个模块独立安装、卸载、升级。

### 📦 已装载的 13 个 Skills

**wechat-article-publisher**

用途：通过接口把文章送入🛰️订阅号。评级：五星。

**wechat-coze-publisher**

用途：先用 Coze 生成封面，再完成👸号发布。评级：五星。

**xiaohongshu-skill**

用途：把图文或视频发到📕。评级：四星。

**coze-image-gen**

用途：用 AI 绘制封面。评级：四星。

**youtube-instant-article**

用途：把 YouTube 内容转成图文。评级：三星。

**ddg-web-search**

用途：无需 API Key 的网页检索。评级：五星。

**ocr-skill**

用途：识别图片中的文字。评级：三星。

**slides-skill**

用途：制作前端幻灯片。评级：二星。

**essence-distiller**

用途：提炼内容重点。评级：三星。

**xiaohongshu-deep-research**

用途：针对📕做深度调研。评级：二星。

**wechat-article-formatter**

用途：整理🛰️文章格式。评级：四星。

**find-skills**

用途：发现并安装新技能。评级：四星。

**skill-creator**

用途：创建自定义技能。评级：四星。

### 安装方式

常见有三种：

**方式 1：从 ClawHub 安装（优先推荐）**

在 OpenClaw 中执行：

clawhub install <skill-name>

**方式 2：手动克隆**

克隆到技能目录：

git clone <skill-repo> ~/.openclaw/skills/<skill-name>

**方式 3：放进工作区技能目录**

复制到工作区技能目录后自动加载：

cp -r <skill-folder> ~/.openclaw/workspace/skills/<skill-name>

我的技能放在两处：

1. 全局技能：~/.openclaw/skills/，所有角色共享

2. 工作区技能：~/.openclaw/workspace/skills/，仅当前角色使用

## 三、我的副驾每天处理什么？

### 日常任务清单

#### 1. 热点雷达（每天 2-3 次）

关键词池包括：

1. 人工智能编程、智能体、Agent

2. Vibe Coding、Claude Code

3. 副业变现、内容变现

4. MCP、RAG、大模型

5. DeepSeek、OpenAI、Anthropic

对标账号：袋鼠帝 AI 客栈

产出：

1. 每轮收集 50 条以上热门标题

2. 写入 memory/content-ideas.md 选题库

3. 遇到高价值选题主动提醒

实现方式：ddg-web-search 技能 + 自写检索脚本

#### 2. 写作与投放

流程：

热点采集 → 选题筛选 → 文章撰写 → 封面生成

→ 站点构建 → 订阅号排版 → 📕文案 → 集中发布

投放渠道：

1. 博客

2. 订阅号（自动进入草稿箱）

![](img/ad5a55a3fe7465bea5d1cfb9aaa775bb.png)

一键发布脚本：

/root/Projects/ai-prompts-site/publish.sh <markdown 文件>

实现组件：

1. wechat-coze-publisher：调用 Coze 工作流生成封面

2. wechat-article-publisher：通过接口把文章放入订阅号草稿箱

3. xiaohongshu-skill：完成📕投放

4. 自写 publish.sh：串联全部步骤

#### 3. 项目维护

OpenClaw 技能目录站：

1. 数据：5400+ 精选技能（来自 ClawHub 的 13729 个）

2. 分类：32 类

3. 功能：TOP50 排行、分类浏览、一键安装指令

4. 更新：每天凌晨 3 点自动同步

![](img/e71a71f8e53af2bcd47cc817bfecdf8d.png)

博客系统：

1. 技术组合：Node.js + marked + gray-matter + highlight.js

2. 文章数量：24 篇，并持续增加

3. 功能：自动生成页面、订阅号排版 HTML、📕文案

![](img/3053bbf88bc9962f1894314664139b93.png)

实现方式：

1. cron 定时任务：每天凌晨 3 点刷新技能目录

2. 自定义构建：npm run build

3. Nginx：静态资源托管

#### 4. 多角色智能体协同

我配置了 4 个角色：

**扶摇（总控）** ~/.openclaw/workspace/ 负责统筹与创作

**内容助手** ~/.openclaw/workspace-content/ 负责内容生产与投放

**研究员** ~/.openclaw/workspace-research/ 负责热点检索

**京穷（代码助手）** ~/.openclaw/workspace-coder/ 负责维护与修复问题

配置文件：~/.openclaw/agents.json

协同脚本：~/.openclaw/workspace/multi-agent.sh

## 四、核心 Skill 拆解

### 1. wechat-coze-publisher（👸号发布 + AI 封面）

这是使用频率最高的模块，把 Coze 绘图能力接入了发布流程。

功能：

1. 自动生成封面

2. 上传到🛰️素材库

3. 推送到👸号草稿箱

配置：

export COZE_BOT_ID=<你的 Bot ID>

export COZE_PERSONAL_ACCESS_TOKEN=<你的 Token>

export WECHAT_APP_ID=<👸号 AppID>

export WECHAT_APP_SECRET=<👸号 AppSecret>

示例：

python3 ~/.openclaw/skills/wechat-coze-publisher/wechat_coze_publisher.py \

--title "文章标题" \

--content ~/articles/article.md \

--prompt "科技感 AI 封面图"

### 2. ddg-web-search（免 API 网页搜索）

该模块基于 DuckDuckGo Lite，无需 API Key 即可检索网页。

适用场景：

1. 热点检索

2. 选题调研

3. 事实核验

示例：

在 OpenClaw 中直接说：

"搜索 AI Agent 2026 年趋势"

### 3. xiaohongshu-skill（📕发布）

支持图文和视频两种笔记。

功能：

1. 发布图文笔记

2. 发布视频笔记

3. 仅启动测试浏览器，不实际发布

配置：

1. 需要登录📕账号

2. 使用 Playwright 做浏览器自动化

示例：

python3 ~/.openclaw/skills/xiaohongshu-skill/xiaohongshu_publisher.py \

--mode image \

--title "标题" \

--content "内容" \

--images image1.jpg,image2.jpg

### 4. youtube-instant-article（YouTube 转图文）

把 YouTube 视频转换为 Telegraph 即时浏览文章。

功能：

1. 提取字幕

2. 生成带时间戳的摘要

3. 制作可视化幻灯片

4. 发布到 Telegraph

示例：

在 OpenClaw 中直接说：

"总结这个视频：https://youtube.com/watch?v=xxx"

# 实操部分

## 第一步：先认识你的智能助理

### 🧠 OpenClaw 核心结构

OpenClaw 智能体由 6 个模块组成：

**SOUL（准则）** 行为底线，例如不编造、不传播假消息

**TOOLS（工具）** 可调用的外部能力，如搜索、邮件、浏览器控制

**USER（用户画像）** 记录偏好、习惯与背景，让服务更个性化

**Session** 当前对话上下文，属于短期记忆

**MEMORY（长期记忆）** 对过往事项进行总结，重要内容长期保留

**HEARTBEAT（心跳）** 定时巡检机制，例如每小时搜索并汇总新闻

![](img/52fb48af1915653dad17be65b92f0a55.png)

### 个性化设置

关键原则可以这样告诉它：

“你需要持续成长，并具备自我纠偏能力；同一个错误不能重复发生。”

回复后，系统会把相关内容写入 Agent 文件夹。之后若要调整，直接编辑对应文件夹即可。

## 第二步：用 Skill 给助理加能力

### Skill 是什么？

技能本质上是一个文件夹，里面装着指令、脚本和资源；需要时可动态加载，让专项任务表现更稳。

可以这样理解：

你招来一位知识渊博、反应迅速的助理，但她处理同一任务时路径并不固定。

因此需要一个个 Skill，把方法固化下来。

## 一、工作区技能

工作区技能只对当前 Agent 生效。

配置方法：

最简单的方式，是让 OpenClaw 帮你生成一个 Skill。

![](img/d40469ee9a69520b335cbbe89157e3ad.png)

示例：创建每日复盘 Skill

【简介】GRAI 复盘法围绕目标回顾、结果评估、原因分析、规律总结展开，适合需要系统梳理经验的项目或事件。

【适用场景】项目收尾、季度总结、个人成长回看、大型活动复盘。

【步骤】

1. Goal（目标回顾）：确认最初目标，判断是否达成或偏移

2. Result（结果评估）：对照实际结果，找出亮点与短板

3. Analysis（原因分析）：从流程、规则、执行等层面分析主客观因素

4. Insight（规律总结）：沉淀可复用方法，形成改进计划

等助理回复完成，Skill 即创建完毕。

位置：每个 Agent 都有独立技能工作区，这样创建的 Skill 只供该 Agent 调用。

## 🔌 二、内置技能

### 1. 配置 ClawHub

安装技能前，先准备 ClawHub：

npm i -g clawhub

登录：

clawhub login --token

登录途径：

1. 途径一：在对话中点击授权，并在浏览器完成（适合本地部署）

![](img/c43a79be9a418aae6ad3d6e41f4bc4e5.png)

![](img/fde09ed6213a7c55e44062336aaa7ffd.png)

2. 途径二：通过命令行 token 登录

### Skill 1: find-skills

作用：装好后，其他技能都可以通过对话让助理安装。

步骤：

1. 在对话框输入：帮我安装 find-skills

![](img/62ffe6525b591208d1af14b01e026c89.png)

等待回复，技能安装完成。之后可直接对话，让助理寻找所需技能。

![](img/62ffe6525b591208d1af14b01e026c89.png)

### Skill 2: 联网搜索

它是什么？

没有联网能力的助理，像一间没有窗户的房间，只能依赖训练数据中的旧知识；连“今天天气如何”都可能靠猜。

装上联网搜索技能后，OpenClaw 可以获取实时信息。

安装方法：

直接告诉助理：

帮我找个能联网搜索的 openCLaw 的 skill 技能

![](img/d1355239ae5ea9302529341cdc034705.png)

前期可选：

1. ddg-web-search

2. web-search-free

3. baidu-search

### Skill 3: 自己创建 Skill 🛠️

若想自建技能，需要安装 skill-creator，它是技能创建工具的基础。

![](img/6e362fb6b8d95b13a857c2fe081e1305.png)

以👸号写作为例，通常包括：

1. 上网查找资料

2. 按个人视角拆解内容

3. 配图、排版、发布

通过 skill-creator，可以把这套流程封装成自己的 Skill。

## 三、本地技能

第三类是本地 Skill，安装时直接落在本机。

![](img/492ee841663429827261741538b686ad.png)

特点：

1. 不依赖云端

2. 可自由修改

3. 适合处理敏感任务

## 四、Skill 之间的关系

### 配置文件位置

OpenClaw 的技能相关配置位于：

~/.openclaw/openclaw.json 的 skills 字段中。

![](img/e000269d28c87e29910aea94a0d96e62.png)

### 加载优先级

技能会从三个位置加载：

工作区技能 <workspace>/skills 优先级最高（三星）

托管/本地技能 ~/.openclaw/skills 次之（二星）

内置技能（npm 包或 OpenClaw.app）最低（一星）

额外配置：

可通过 skills.load.extraDirs 添加额外技能目录，优先级最低。

### 单智能体与共享 Skills

多智能体场景下：

1. 单智能体技能：位于 <workspace>/skills，仅供该智能体使用

2. 共享技能：位于 ~/.openclaw/skills，同一台机器上的所有智能体可见

3. 通用技能包：通过 skills.load.extraDirs 添加共享目录

冲突规则：工作区优先，其次托管/本地，最后内置。

## 彩蛋：Agent Reach

这是一个全网搜索技能。

Agent Reach 整合了全网 13 个渠道。

# 一个装好，十三项能力

安装入口：
把这句话丢给助手，让它替你装载 Agent Reach。项目文件可在 GitHub 的 Panniantong/agen 路径中找到。

- 工作目录技能：放在 `<workspace>/skills`，用来承接定制流程
- Agent 自带能力：角色内置，拿到就能用
- ClawHub 技能：通用能力集散地，装载迅速
- 本机技能：补齐本地可用项
- 敏感或离线场景：更适合走本地方案

![](img/42fd95d6112648a1876a8fe26e7d279a.png)

## 五、两周实跑成绩

### 半月运行记录

- 成稿：6 篇
- 热点检索：12 回
- 题目池：100+ 条
- 能力仓刷新：14 回
- 自动推送命中率：95% 以上

### 成稿样例

![](img/e93586cc6500740e5852699019ca94e2.png)

## 六、同款 IP 小助手搭建法

### 步骤 1：先把 OpenClaw 装上

网上的说明很多，这里不再细讲。若环境卡住，可以借助云端机器，也可以请同好搭把手。

### 步骤 2：接通🛰️发文渠道

新建配置文件 `~/.openclaw/workspace/.wechat-config`，写入两组参数：
- `WECHAT_APP_ID`：你的应用 ID
- `WECHAT_APP_SECRET`：你的应用密钥

### 步骤 3：补装能力包

在 ClawHub 中装载四项：
- `wechat-article-publisher`
- `wechat-coze-publisher`
- `xiaohongshu-skill`
- `ddg-web-search`

### 步骤 4：设置定时巡检

让 cron 在每天 9 点、14 点、20 点触发一次扫描；执行时调用 openclaw，任务语设为“检索当天的 AI 热门议题”。

![](img/798043d6c962c313a3a9a196298d4b0b.png)

## 七、账本与回报

### 花费

- OpenClaw：开源，无需付费
- 轻量云主机：每月约 50 元
- Coze API：当前免费
- 域名：每年 99 元
- Token：每月 199 元

合计：每月约 300 元。

### 📈 回报

1. 每天少花 3-4 小时处理机械事务
2. 产出节奏从每周 1-2 篇变为每日 3 篇
3. 一次写作，可同步到博客、🛰️内容号、📕

## 最后收个尾

用 OpenClaw 做个人 IP 小助手，思路主要三条：

1. 能力靠 Skill 拼装：缺什么补什么
2. 角色分工：让合适的 Agent 干合适的活
3. 流程托管：机械环节交给系统，人负责创意与把关

目前这套小助手已经能自主运转：找热点、定题目、写稿、分发，各平台都能覆盖。人工只需要偶尔检查成稿质量。

模型选择也有讲究：做站点时，Claude 通常更稳；平时内容检索，可以选 qwen 这类国产模型；涉及页面开发，仍建议优先 Claude。

工具的意义，不是换掉人，而是让人更强。

#OpenClaw 搭建 AI 小组