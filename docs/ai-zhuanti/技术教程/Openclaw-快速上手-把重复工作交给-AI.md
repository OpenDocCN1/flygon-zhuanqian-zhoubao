# Openclaw 快速上手：把重复工作交给 AI





## 一、先认识 Openclaw

Openclaw 的旧称包括 Clawdbot、Moltbot。到 2026 年，它已成为开源自动化代理里热度很高的项目。和一般问答机器人不同，它强调“真的把事做完”，可在本地环境中承担具体任务。

| 特点 | 实际价值 |
| --- | --- |
| 在本机运行 | 资料保留在自有设备，减少上云顾虑 |
| 能落地执行 | 可处理归档、发邮件、管日程等动作 |
| 多渠道连接 | 可对接 WhatsApp、Telegram、Discord、Slack、钉钉、飞书等十余个平台 |
| 持续记忆 | 会积累偏好、习惯和历史交流，使用越久越贴合个人风格 |
| 插件化能力 | 借助 Skills 模块扩展网页操作、邮件处理、家居控制等 |

常见用途包括：邮件分拣与回复、日程和提醒、文件批量整理、资料搜集与摘要、代码辅助、智能家居任务等。

如需查看更完整资料，可打开飞书文档：  
https://aaf55djl41.feishu.cn/wiki/KjOcwVDA1igN0hkL5a0cflQonlc?from=from_copylink

---

## 二、新手入门阶段（第 1-3 天）

📚 本阶段目标：弄清基础概念，完成首次部署，并跑通一次对话。

### 2.1 先把环境备齐

建议系统：macOS、Linux，或 Windows 下的 WSL2。  
运行环境：Node.js 18 及以上，同时推荐安装 Bun。  
硬件底线：内存至少 2GB，4GB 以上更稳；预留 10GB 以上磁盘空间。

macOS 用户可先装 Homebrew：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install node
curl -fsSL https://bun.sh/install | bash
```

### 2.2 三种安装路线

最快是脚本安装：

```bash
curl -fsSL https://openclaw.ai/install.sh | bash
# 或
npm install -g openclaw
```

最省事的是阿里云一键部署：进入阿里云 Openclaw 专题页，选择 Openclaw 镜像创建轻量服务器，内存不能低于 2GB，通常几分钟即可完成。

也可使用 Docker：

```bash
docker run -d --name openclaw \
  -p 18789:18789 \
  -v ~/.openclaw:/root/.openclaw \
  openclaw/openclaw:latest
```

### 2.3 初次配置

执行：

```bash
openclaw onboard
```

向导会带你选择模型提供方。国内环境可考虑阿里云百炼、智谱 AI；海外环境可考虑 OpenAI、Anthropic；若想本地跑，可搭配 Ollama 与 Llama/DeepSeek。

接着填写 API 密钥。例如选择百炼时，需要提供对应 Provider、API Key 与模型名，如 glm-4.7。

通讯渠道可暂时跳过，先用 Web 控制台体验。之后再做 Telegram、钉钉、飞书等接入。

完成配置后可启动：

```bash
openclaw gateway start
openclaw dashboard
```

也可直接访问 http://127.0.0.1:18789/ 。

### 2.4 确认是否可用

```bash
openclaw health
openclaw status --all
openclaw message "你好，Openclaw！"
```

✅ 新手练习清单

| 任务 | 难度 | 时间 | 验收标准 |
| --- | --- | --- | --- |
| 完成安装 | ⭐ | 30 分钟 | openclaw health 正常 |
| 接好模型 | ⭐ | 15 分钟 | 能用中文交流 |
| 用 Control UI 聊几轮 | ⭐ | 20 分钟 | 至少发出 5 条消息 |
| 认识工作区 | ⭐⭐ | 30 分钟 | 看懂 .openclaw 目录 |
| 做一次安全检查 | ⭐⭐ | 15 分钟 | 运行 openclaw security audit |

## 三、中级进阶阶段（第 4-14 天）

📚 本阶段目标：掌握 Skills、打通聊天渠道、搭建自动化，并理解安全与隔离。

### 3.1 Skills 是什么

Skills 可理解为 Openclaw 的能力扩展包，让它能连接外部服务并完成专项任务。官方内置 53 个 Skills，社区生态已超过 5700 个。

它们大致分三层：

| 层级 | 数量 | 典型能力 |
| --- | --- | --- |
| 基础工具层 | 8 个核心 Tools | 文件操作、终端命令、网页访问 |
| 高级能力层 | 17 个 Tools | 浏览器控制、记忆、多会话 |
| 知识技能层 | 53 个 Skills | Google、Notion、Slack、邮件等 |

### 3.2 常用 Skills 安装

邮件能力，也就是 Gmail：

```bash
clawhub install gog
openclaw config set skills.gog.oauth /path/to/oauth.json
```

可读取、发送邮件，也能管理日历和 Google Drive。

记忆增强：

```bash
clawhub install memory-tools
```

支持 memory_store、memory_search、memory_update、memory_forget。例如你说“记住我喜欢深色模式”，之后询问偏好时它能调取记录。

浏览器自动化：

```bash
clawhub install browser-tools
```

可自动打开页面、填写表单、截图和抓取数据。

智能家居：

```bash
clawhub install home-assistant
```

可控制灯光、开关、空调和场景。

### 3.3 接入通讯平台

Telegram：先在 @BotFather 创建机器人并拿到 Token，再执行：

```bash
openclaw config set channels.telegram.token "你的Token"
```

之后向机器人发消息，并在 Dashboard 中确认配对。

钉钉可通过 webhook 配置；飞书则需要 App ID 与 App Secret。

### 3.4 安全与沙箱

常用审计：

```bash
openclaw security audit
openclaw security audit --deep
openclaw security audit --fix
```

沙箱可避免代理误碰主系统。一个典型配置如下：

```json
{
  "agents": {
    "defaults": {
      "sandbox": {
        "mode": "non-main",
        "scope": "agent",
        "workspaceAccess": "none",
        "docker": {
          "image": "openclaw-sandbox:bookworm-slim",
          "network": "none",
          "user": "1000:1000"
        }
      }
    }
  }
}
```

四种模式的差异：

| 模式 | 含义 | 更适合 |
| --- | --- | --- |
| off | 不启用隔离 | 仅本机可信环境 |
| non-main | 群组/频道对话隔离 | 个人日常 |
| always | 所有对话隔离 | 多人共用 |
| per-request | 每次请求单独隔离 | 安全要求最高 |

### 3.5 多 Agent 分工

可建立不同角色：

```bash
openclaw agent create work --model glm-4.7
openclaw agent create personal --model glm-4.7
openclaw agent switch work
```

不同角色可设置不同权限。例如 personal 可设 sandbox 为 off、tools 为 *；family 可设 sandbox 为 always、tools 为 messaging/calendar、workspaceAccess 为 ro；public 可设 sandbox 为 always、tools 为 messaging、workspaceAccess 为 none。

✅ 中级练习清单

| 任务 | 难度 | 时间 | 验收标准 |
| --- | --- | --- | --- |
| 安装 3 个核心 Skills | ⭐⭐ | 45 分钟 | 邮件、记忆、浏览器可用 |
| 接聊天平台 | ⭐⭐ | 60 分钟 | 能通过 Telegram/钉钉对话 |
| 配置 Gmail 自动化 | ⭐⭐⭐ | 90 分钟 | 自动分类和模板回复 |
| 配置 Docker 沙箱 | ⭐⭐⭐ | 60 分钟 | 隔离生效 |
| 做一条自定义流程 | ⭐⭐⭐ | 120 分钟 | 定时取资讯→摘要→发飞书 |
| 建多 Agent | ⭐⭐⭐ | 45 分钟 | 至少两个用途不同 |
| 安全加固 | ⭐⭐⭐ | 60 分钟 | 深度审计后修复问题 |
| 开发简单 Skill | ⭐⭐⭐⭐ | 180 分钟 | 能完成指定任务 |

## 四、可直接套用的自动化玩法

场景 1：智能邮件助手

每天 9 点读取未读邮件，按重要程度分组，把摘要发到🛰️或钉钉，垃圾邮件自动归档。  
需要 gog 与 scheduler。提示词可写成：每天 9 点读取过去 24 小时未读邮件，识别发件人和主题，标记老板、客户或含“紧急”等关键词的邮件，生成三句话内摘要并发送到钉钉。

场景 2：资讯收集机器人

盯住 5 个技术博客、Reddit 的 r/MachineLearning，每天产出 AI 日报并推到 Telegram。可用 rss-reader、reddit、scheduler。

场景 3：代码审查助手

接入 GitHub/GitLab，新 PR 出现时自动检查风格与潜在 Bug，并生成报告。可用 github/gitlab 与 code-review Skill。

场景 4：个人知识库

连接 Obsidian/Notion，自动整理剪藏内容，提取重点生成笔记，建立知识联系。可用 obsidian/notion 与 web-clipper。

## 五、对个人成长与知识管理的启发

### 5.1 从“会用工具”转向“会搭系统”

传统方式通常是学软件、记按钮、手动点，效率提升有限。Openclaw 思路则更偏：先理解需求，再拆流程，然后配置自动化，让系统持续运转。启发是把重复动作交给流程，把时间留给创造性工作。

### 5.2 知识管理要走到“创造”

知识处理可分三层：收集、整理、创造。很多人停在收藏。Openclaw 可帮助自动抓取资料、打标签归类，再进一步生成摘要、报告或代码，从而跨越到后两层。

### 5.3 AI 时代值得练的能力

使用过程中会自然锻炼：拆解流程、判断哪些步骤可自动化；写清楚需求、理解 AI 的表达方式；从输入到输出整体思考；建立权限和安全边界意识。

### 5.4 打造“第二大脑”

长期记忆可记录偏好、项目背景、技术选型和历史讨论。例如记住你喜欢深色模式、正在做电商系统、选择了 PostgreSQL。需要时能主动找回。启发是让助手承担记忆，你专注思考。

### 5.5 上手建议

先挑一个重复任务试水；保留有效提示词，形成个人提示词库；每月复盘流程，删掉无效项，优化低效项；持续关注新 Skills 和他人案例。

## 六、推荐学习资源

官方：Openclaw 官方文档、ClawHub Skills 市场。  
教程：freeCodeCamp 的 Openclaw 完整视频课、DigitalOcean 部署指南。  
社区：Awesome Openclaw Skills、Reddit r/clawdbot。

## 七、常见问题 FAQ

Q: Openclaw 和 ChatGPT 有何不同？  
A: 前者偏执行，能直接完成任务；后者偏对话，主要给建议。

Q: 本地部署还是云端部署？  
A: 重视隐私选本地，追求省心稳定可选云端；新手可从阿里云一键部署开始。

Q: 不会编程能用吗？  
A: 基础使用可以，装 Skills 类似装 App；深度定制需要一定代码基础。

Q: 安全性如何？  
A: 代码开源可查，数据可留在本地；建议开启沙箱降低风险。

Q: API 费用高吗？  
A: 取决于所用模型、调用频率和是否使用本地模型；建议先用小任务测算成本，再决定是否扩大使用。

这要看你的调用频率。用得越多，账单越重；用得少，自然花不了几个钱。想彻底摆脱接口计费，可以把模型装到本地运行（Ollama），成本直接归零。

学习路上不必着急，慢慢摸索就好。遇到卡住的环节，随时到 Openclaw 社区喊一声。