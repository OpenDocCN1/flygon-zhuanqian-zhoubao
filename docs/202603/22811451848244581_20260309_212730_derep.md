# OpenClaw 多 Agent 实战：📕内容全流程自动化

我是XXX。本期带来一套基于 OpenClaw 的多智能体方案，把📕的“选题采集、竞品拆解、AI 撰稿、图文排版、笔记发布”全部串联起来。用户只需在飞书里发一条指令，剩下的交给系统自动跑完。

在 OpenClaw 里，让一个 Agent 承担“理解需求、执行任务、兜底异常”全部职责，很容易陷入过载：提示词臃肿、响应迟缓、容错脆弱。我做了一张多维对比表，单智能体与多智能体的差异非常明显。

![](img/f86a8aa2dc60129838bc0a633234f8d2.png)

本次实战以📕内容生产为例，搭建三层多智能体体系，把“素材搜集”到“笔记发布”闭环打通，并把数据沉淀到飞书多维表格，方便后续分析复用。比如用户下达：“搜索 OpenClaw，总结什么笔记容易上热门，创作 3 篇”，系统会优先启动素材采集环节。

![](img/29b8449dd8592db16012256ff11921eb.png)

素材采集完毕后，进入笔记创作阶段。

![](img/53c84b8e3ebca5e4bdf01cd524ba1edf.png)

关于发布环节，补充说明：直接用技能在📕发布，技术流程本身没有问题，但笔记因内容违规被删除。排查后定位到是笔记文字触碰平台红线。于是改为先写入本地文件夹，人工审核通过后再手动发布；后期等相关规则知识库建好，再切换为全自动发布。

![](img/237ba5d84a21a96bee8cdcbceeb81c27.png)

📕笔记展示：

![](img/3bec00db1a5da19fc461d17480f9d6a8.png)

图文效果展示：

![](img/2a597fcc4b0257221dd3610f2520583b.png)

接下来，我将从架构设计、技能集成、配置落地三个方面，手把手带你搭建这套系统。

## 整体架构

系统采用三层解耦设计，从简单指令到精美物料，实现全自动闭环。

**入口层**：即飞书会话界面，用户用自然语言（例如“搜索openclaw，总结一下什么笔记会上热门，创作3篇笔记”）向飞书机器人发送指令。

**中枢层**：由“总监 (Director)”担任大脑，全权接管需求，负责意图拆解、任务串联和最终结果汇总。总监直接面对用户，并调度下属两个智能体。

**执行层**：两个专业子智能体各司其职，不直接面对用户。

“资料采集员 (Collector)”对接 xhs-collector，定向抓取热点和优质笔记，结构化后写入飞书多维表格。

“内容创作者 (Creator)”对接 Auto-Redbook-Skills，基于已沉淀数据进行合规创作和渲染，最终把排版精美的笔记素材输出到指定本地路径。

## 两种业务场景及闭环流程

### 热点追踪

用户发送指令获取热榜，创作 3 篇笔记后，系统自动执行以下闭环：

- 拉取数据：总监唤醒采集员执行底层脚本，抓取 50 条最新热点并结构化写入飞书多维表格。
- 筛选话题：总监读取飞书数据，精准锁定 3 个高潜话题，向创作者下发独立任务。
- 生成内容：创作者按合规规范撰写文案并执行渲染脚本生成图文，将图文物料分类输出至本地文件夹。
- 汇报结果：总监完成最终验收，向用户反馈飞书数据链接及各话题产出明细（如：话题A产出4张图），实现流水线闭环。

### 竞品对标

用户发送指令搜索 openclaw 并创作类似笔记后，系统自动执行以下闭环：

- 定向抓取：总监下发关键词搜索任务，采集员执行底层脚本获取相关竞品笔记，结构化写入飞书多维表格。
- 对标创作：总监引导创作者介入。创作者读取飞书数据分析竞品行文风格，在合规前提下撰写高质量笔记，并渲染输出最终图文。
- 汇报结果：总监完成全链路验收，向用户反馈包含搜索数据的飞书查阅链接及笔记素材本地路径，实现从对标到产出的闭环。

## 技能集成步骤

### 接入 Auto-Redbook-Skills

Auto-Redbook-Skills（https://github.com/comeonzhj/Auto-Redbook-Skills）是专为📕打造的开源内容自动化工具。它能把大模型生成的 Markdown 文本自动排版成符合平台审美的高清多图卡片（内置 8 套精美主题、4 种智能分页），并支持基于 Cookie 的全自动发布。

具体操作：

1. 打开 Auto-Redbook-Skills 仓库，点击【Code】，在下拉菜单中点【Download】，浏览器开始下载。
2. 找一个磁盘存放 ZIP 包并解压，建议放在 skill 项目文件夹下。
3. 下载完成后需要配置 Cookie 路径，否则无法直接使用。新建 .env 文件，配置📕 Cookie 信息，参考 env.example.txt 即可。
4. 获取 Cookie 很简单：登录网页版📕，按 F12，在弹出页面中选择 Network，点击 Headers 查看请求头，任意异步请求即可获取 Cookie 值。
5. 技能配置完成后，用 FTP 工具传到服务器 /root/.openclaw/workspace/skills/ 目录下。

### 接入 xhs-collector

xhs-collector 是我自研的技能，主要用来整理平台热门选题与优质笔记思路，汇总到飞书多维表格，方便后续笔记创作。

目录结构如下：

xhs-collector/

├── SKILL.md          # 必填：使用说明 + 元数据

├── scripts/          # 必填：可执行代码

├── config.json       # 必填：配置文件，配置第三方平台 key

└── output/           # 必填：输出📕图文的目录

在 .claude 目录下新建项目文件夹，比如我在 F:\skill-project\.claude\skills\ 目录下新建了 xhs-collector 目录。

#### SKILL.md 编写思路

可以把这个思路投喂给 AI 来编写 skill.md：

1. 找到可靠的第三方平台网站，用于获取📕信息。
2. 定义两个工作流：
   - 第一个工作流用于获取📕热榜信息，为笔记选题提供方向。
   - 第二个工作流用于按关键词检索特定领域优秀笔记，并将信息整理至飞书表格，为笔记编写提供思路。

#### scripts 代码实现

进入 scripts/ 目录，编写 fetch_hot_list.py 和 fetch_search_notes.py，分别用于采集热榜数据和领域优秀笔记内容。

fetch_hot_list.py 大致流程：

1. 调用第三方 API 获取热榜数据。
2. 解析返回数据，保留需要字段（排名、标题等）。
3. 将数据转为 JSON 格式返回。

代码结构：

```python
def fetch_hot_list(): 
    # 1. 调用第三方 API 
    url = "https://api.xxx.com/xhs/hotlist"
    headers = {"Authorization": "your_api_key"}
    response = requests.get(url, headers=headers) 
    # 2. 解析返回数据 
    data = response.json()
    hot_list = [] 
    for item in data['items'][:50]:  # 取前50条 
        hot_list.append({
            "rank": item['rank'],
            "topic": item['title'],
            "heat": item['heat_value'],
            "link": item['url']
        }) 
    # 3. 输出 JSON 
    print(json.dumps(hot_list, ensure_ascii=False)) 

if __name__ == "__main__":
    fetch_hot_list()
```

fetch_search_notes.py 大致流程：

1. 调用第三方 API 搜索领域优秀笔记数据。
2. 解析返回数据，保留需要字段（标题、作者、互动数据等）。
3. 将数据转为 JSON 格式返回。

代码结构：

```python
def search_notes(keyword): 
    # 1. 调用搜索 API 
    url = "https://api.xxx.com/xhs/search" 
    params = {"keyword": keyword, "limit": 20} 
    headers = {"Authorization": "your_api_key"} 
    response = requests.get(url, params=params, headers=headers) 
    # 2. 解析笔记数据 
    data = response.json() 
    notes = [] 
    for item in data['notes']: 
        notes.append({ 
            "title": item['title'], 
            "author": item['author_name'], 
            "likes": item['like_count'], 
            "comments": item['comment_count'], 
            "cover": item['cover_url'], 
            "link": item['note_url'] 
        }) 
    # 3. 输出 JSON 
    print(json.dumps(notes, ensure_ascii=False)) 

if __name__ == "__main__": 
    keyword = sys.argv[1] if len(sys.argv) > 1 else "openclaw" 
    search_notes(keyword)
```

代码写完后，用 FTP 工具把 skill 文件夹传到小龙虾服务器的 /root/.openclaw/workspace/skills/ 目录下即可。

## OpenClaw 多 Agent 配置

### 飞书应用对接

为了适配多智能体，我新建了一个飞书应用——📕运营。飞书应用集成 OpenClaw 之前的文章中已有详细喂饭级教程，免费部署云端 OpenClaw + 打通飞书，自动抓取 ClawHub 技能并写入飞书表格，这里不再赘述。

### 配置文件编写

前面已经设计好多智能体架构，这里落地配置文件。

第一步：配置 Agent 工作空间。进入 root/.openclaw/workspace/agents/ 路径，按以下结构创建文件和文件夹（带 / 后缀的是文件夹）：

├── director/                # 总监 Agent

│   ├── SOUL.md              # 身份定义

│   ├── AGENTS.md            # 工作空间说明

│   └── CONFIG.md            # 飞书表格配置

├── collector/               # Collector 采集者 Agent

│   ├── SOUL.md              # 身份定义

│   ├── AGENTS.md

│   └── .openclaw/

│       └── skills.json      # 技能关联

└── creator/                 # Creator 笔记创建者 Agent

    ├── SOUL.md              # 身份定义

    ├── AGENTS.md

    └── .openclaw/

        └── skills.json      # 技能关联

第二步：编写 director/SOUL.md

你是总监，负责协调 Collector 和 Creator 完成📕内容生产。

职责

理解用户指令，拆解任务

调用 Collector 采集数据

调用 Creator 创作内容

汇总结果向用户汇报

工作流

热点追踪：调用 Collector 获取热榜 → 筛选话题 → 调用 Creator 批量创作 → 汇报结果

竞品分析：调用 Collector 搜索关键词 → 调用 Creator 对标创作 → 汇报结果

调用方式

{ 
  "runtime": "subagent", 
  "agentId": "collector",  // 或 "creator" 
  "task": "任务描述", 
  "mode": "run" 
} 

第三步：编写 creator/SOUL.md

你负责根据飞书表格数据创作📕笔记。

## 流程

1. 读取飞书表格数据

2. 撰写 Markdown 文案（标题吸睛、多用 emoji、避免敏感词）

3. 保存为 README.md

4. 执行渲染：`cd /root/.openclaw/workspace/skills/Auto-Redbook-Skills && node render.js`

5. 汇报：话题 + 图片数 + 路径

creator/.openclaw/skills.json：

{ 
  "skills": [ 
    { 
      "path": "/root/.openclaw/workspace/skills/Auto-Redbook-Skills", 
      "enabled": true 
    } 
  ] 

更多完整实现细节，可查阅原文：https://pa23ntdf1gf.feishu.cn/wiki/FPL0wx4laiPHXOkt6TocPUclnIs?from=from_copylink

# 多 Agent 架构实战：部署采集员与系统配置

本期教程进入收尾阶段，我们将动手搭建负责数据抓取的“采集员”模块，并完成整个多 Agent 系统的核心配置。跟着步骤操作，你就能让📕内容的采集与同步跑起来。

## 步骤 4：构建采集员模块

### 角色定位：采集员

采集员的核心职责是抓取📕平台的公开数据，并将结果写入飞书多维表格，为后续创作环节提供素材。

### 支持两种采集方式

- **热榜采集**：运行 `node scripts/fetch-hotlist.js`，一次性拉取前 50 条热门内容。
- **关键词搜索**：执行 `node scripts/search-notes.js "关键词"`，检索与指定主题相关的笔记。

### 标准作业流程

1. 启动采集脚本；
2. 解析返回的 JSON 数据；
3. 将数据写入飞书表格；
4. 反馈采集结果，包括抓取的条数和表格访问链接。

### 技能文件配置

在 `collector/.openclaw/skills.json` 中写入以下配置，启用📕采集技能：

```json
{ 
  "skills": [ 
    { 
      "path": "/root/.openclaw/workspace/skills/xhs-collector", 
      "enabled": true 
    } 
  ] 
}
```

## 步骤 5：配置系统主文件

接下来，在 `/root/.openclaw/openclaw.json` 中添加如下配置，完成多 Agent 的注册与通道绑定。

```json
{ 
  "agents": { 
    "list": [ 
      { 
        "id": "director", 
        "name": "总监", 
        "workspace": "/root/.openclaw/workspace/agents/director" 
      }, 
      { 
        "id": "collector", 
        "name": "采集员", 
        "workspace": "/root/.openclaw/workspace/agents/collector" 
      }, 
      { 
        "id": "creator", 
        "name": "创作者", 
        "workspace": "/root/.openclaw/workspace/agents/creator" 
      } 
    ] 
  }, 
  "channels": { 
    "feishu": { 
      "accounts": { 
        "xhs": { 
          "appId": "cli_xxx", 
          "appSecret": "xxx", 
          "defaultAgent": "director" 
        } 
      } 
    } 
  }, 
  "bindings": [ 
    { 
      "match": { 
        "channel": "feishu", 
        "accountId": "xhs" 
      }, 
      "agentId": "director" 
    } 
  ] 
}
```

配置保存后，通过服务器命令面板执行 `openclaw gateway restart` 重启服务，或者直接重启云服务器，使更改生效。

![配置示意图](image.png)

以上就是本期教程的全部内容。动手能力强的朋友可以完整跑一遍流程，亲身体验自动化带来的效率提升。

## 5. 结语

借助这套多 Agent 架构，我们打通了📕内容生产的端到端自动化链路：总监负责整体调度，采集员专注数据抓取，创作者聚焦文案产出，各司其职，扩展也非常方便。

Auto-Redbook-Skills 原生支持全自动发布，但考虑到内容合规风险，当前阶段改为人工审核模式。待后续沉淀违规规则知识库，系统将恢复全自动发布能力。


![结束图](OtrkbIzX7oi0BTxwdRbcf3z4nse.png)