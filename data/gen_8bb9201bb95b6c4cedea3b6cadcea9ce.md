# OpenClaw 多 Agent 实战：小红书全自动内容流水线

我是小肥肠。本次带来的实战教程，基于 OpenClaw 多 Agent 架构，打通小红书从数据采集、笔记创作到自动发布的完整链路。系统能够抓取热榜、拆解竞品、AI 撰写文案、生成精美图文，全程自动化运转。你只需在飞书发一条指令，剩下的全部交给 OpenClaw。

在 OpenClaw 里，单智能体常陷入“全能困境”：既要读懂需求、又要执行任务、还得处理异常，结果就是提示词臃肿、响应变慢、容错能力差。我专门做了一张对比表，从多个维度看清单智能体与多智能体的差异。

[PRE0]

| 对比项 | 单智能体模式 | 多智能体模式 |
|---|---|---|
| 指令编写 | 冗长，需囊括全部功能 | 简洁，各智能体仅负责本职工作 |
| 运行速度 | 步步为营，耗时较多 | 同步协同，整体效率更高 |
| 错误处理 | 局部问题易导致整体失效 | 故障可控，易于排查与修复 |
| 功能扩展 | 加新功能要动全盘 | 增加智能体即可，互不干扰 |
| 日常维护 | 牵一发而动全身 | 模块化拆分，耦合度低 |

本次实战以小红书内容生产为例，搭建一套三层多智能体系统，把“素材搜集”到“小红书自动发布”串成闭环，并将数据沉淀至飞书多维表格，方便后续分析与复用。用户只需下达类似“搜索 OpenClaw，总结哪类笔记容易爆款，写三篇”的指令，系统会优先启动素材收集环节。

[PRE1]

素材收集完毕后，即进入笔记创作阶段。

[PRE2]

关于发布环节，我需要补充说明。直接用 skill 在小红书上发布，技术流程本身没有问题，但笔记很快因内容违规被删除。排查后发现，是笔记里的文字触碰了平台红线。于是我改为先将内容写入本地文件夹，经人工审核后再手动发布；后续等相关规则知识库建立完善，再切换回全自动发布。

小红书笔记展示：

[PRE3]

图文展示：

[PRE4]

接下来，我将从架构设计、技能集成、配置实现三个方面，手把手带你搭建这套系统。

## 多 Agent 架构设计

这套基于 Agent 的架构通过三层解耦，实现了从极简指令到精美物料的全自动化闭环。

交互层：飞书会话界面。用户用自然语言（如“搜索 OpenClaw，总结哪类笔记容易爆款，写三篇”）向飞书机器人下达指令。

调度层：中枢大脑“总监 (Director)”，全权接管需求，负责意图拆解、任务串联与最终结果汇总。“总监”直接与用户交互，并调度下属两个 Agent。

执行层：两位专业分工的 Sub-Agent，不与用户直接对话。

- “采集员 (Collector)”：集成 xhs-collector，定向抓取热点与优质笔记，结构化后沉淀至飞书多维表格。
- “创作者 (Creator)”：集成 Auto-Redbook-Skills，基于已沉淀的数据进行合规创作与渲染，最终把排版精美的笔记素材打包输出到指定文件路径。

## 两大核心场景与闭环流程

### 热点追踪

用户发送指令获取热榜并创作三个笔记后，系统自动执行以下闭环：

1. 数据获取：Director 唤醒 Collector 运行底层脚本，抓取 50 条最新热点，结构化后写入飞书多维表格。
2. 筛选调度：Director 读取飞书数据，精准锁定 3 个高潜话题，向 Creator 批量下发独立创作任务。
3. 内容生成：Creator 按合规规范撰写文案并执行渲染脚本生成图文，将图文物料分类输出至本地文件夹。
4. 汇总汇报：Director 完成最终验收，向用户反馈飞书数据链接及各话题具体产出明细（如：话题 A 产出 4 张图），实现流水线闭环。

### 竞品分析

用户发送指令搜索关键词并创作类似笔记后，系统自动执行以下闭环：

1. 定向获取：Director 下达关键词搜索任务，Collector 执行底层脚本获取相关竞品笔记，并结构化写入飞书多维表格。
2. 对标创作：Director 引导 Creator 介入。Creator 读取飞书数据分析竞品行文风格，在合规前提下撰写高质量笔记，并渲染输出最终图文。
3. 汇总汇报：Director 完成全链路验收，向用户反馈包含搜索数据的飞书查阅链接及笔记素材本地路径，实现从对标到产出的闭环。

## 技能集成实操

### 集成 Auto-Redbook-Skills

Auto-Redbook-Skills（https://github.com/comeonzhj/Auto-Redbook-Skills）是一款专为小红书打造的开源内容自动化工具。它的核心能力是将大模型生成的 Markdown 文本，自动排版渲染为符合平台审美的高清多图卡片（内置 8 套精美主题与 4 种智能分页），并支持基于 Cookie 的全自动发布。

集成步骤：

1. 打开 Auto-Redbook-Skills 仓库页面，点击【Code】按钮，在下拉菜单中选择【Download】，浏览器将开始下载 ZIP 包。
2. 找一个磁盘存放下载好的 ZIP 并解压，建议放在 skill 项目文件夹下。
3. 下载后需要配置 Cookie 路径，否则无法直接使用。新建 .env 文件，填写小红书 Cookie 信息，可直接参考 env.example.txt。
4. 获取 Cookie 很简单：登录网页版小红书，按键盘 F12，在弹出页面中选择 Network 选项卡，点击 Headers 查看请求头信息，任意异步请求即可获取 Cookie 值。
5. 技能配置完成后，用 FTP 工具将文件传到小龙虾所在服务器的 /root/.openclaw/workspace/skills/ 目录即可。

### 集成 xhs-collector

xhs-collector 是我自研的 skill，主要用来整理平台热门选题与优质笔记思路，汇总到飞书多维表格，方便后续进行笔记创作。

xhs-collector 的目录结构如下：

xhs-collector/
├── SKILL.md          # 必填：使用说明 + 元数据
├── scripts/          # 必填：可执行代码
├── config.json       # 必填：配置文件，配置第三方平台 key
└── output/           # 必填：输出小红书图文的目录

基于该结构，在 .claude 目录下新建项目文件夹，例如在 F:\skill-project\.claude\skills\ 目录下新建 xhs-collector 文件夹。

#### SKILL.md 编写思路

1. 找到靠谱的、能获取小红书信息的第三方平台网站。
2. 定义两个工作流：
   - 第一个工作流用于获取小红书热榜信息，为笔记选题提供方向。
   - 第二个工作流用于按关键词检索特定领域优秀笔记，并整理至飞书表格，为笔记编写提供思路。

#### 代码编写

进入 scripts/ 目录，编写 fetch_hot_list.py 和 fetch_search_notes.py，分别用于收集热榜数据和领域优秀笔记。

fetch_hot_list.py 大致流程：
1. 调用第三方 API 获取热榜数据。
2. 解析返回数据，保留需要的字段（排名、标题等）。
3. 将数据转换为 JSON 格式返回。

代码结构示例：

def fetch_hot_list():
    # 1. 调用第三方 API
    url = "https://api.xxx.com/xhs/hotlist"
    headers = {"Authorization": "your_api_key"}
    response = requests.get(url, headers=headers)

    # 2. 解析返回数据
    data = response.json()
    hot_list = []
    for item in data['items'][:50]:  # 取前 50 条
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

fetch_search_notes.py 大致流程：
1. 调用第三方 API 搜索领域优秀笔记数据。
2. 解析返回数据，保留需要的字段（标题、作者、互动数据等）。
3. 将数据转换为 JSON 格式返回。

代码结构示例：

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

代码写完后，用 FTP 工具将 skill 文件夹传到小龙虾所在服务器的 /root/.openclaw/workspace/skills/ 目录下即可。

## OpenClaw 多 Agent 实现

### 飞书应用集成 OpenClaw

为了适配多 Agent，我新建了一个飞书应用——“小红书运营”。飞书应用集成 OpenClaw 在之前的文章中已有详细教程，这里不再赘述。

### 多 Agent 配置文件编写

前面已经设计了多 Agent 架构，这里重点讲配置文件如何落地。

#### 配置 Agent 工作空间

来到 root/.openclaw/workspace/agents/ 路径，创建如下结构（带 / 后缀的是文件夹）：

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

#### 编写 director/SOUL.md

你是总监，负责协调 Collector 和 Creator 完成小红书内容生产。

职责：
- 理解用户指令，拆解任务
- 调用 Collector 采集数据
- 调用 Creator 创作内容
- 汇总结果向用户汇报

工作流：
- 热点追踪：调用 Collector 获取热榜 → 筛选话题 → 调用 Creator 批量创作 → 汇报结果
- 竞品分析：调用 Collector 搜索关键词 → 调用 Creator 对标创作 → 汇报结果

调用方式：

{
  "runtime": "subagent",
  "agentId": "collector",  // 或 "creator"
  "task": "任务描述",
  "mode": "run"
}

#### 编写 creator/SOUL.md

你负责根据飞书表格数据创作小红书笔记。

流程：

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
}

---

更多完整实现细节，可查阅原文：https://pa23ntdf1gf.feishu.cn/wiki/FPL0wx4laiPHXOkt6TocPUclnIs?from=from_copylink