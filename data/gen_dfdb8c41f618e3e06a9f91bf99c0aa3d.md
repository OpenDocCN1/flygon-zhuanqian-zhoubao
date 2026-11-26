# OpenClaw 多 Agent 飞书配置实录：6 个机器人，各司其职

想让飞书里的机器人不再只是“一个客服回答所有问题”？借助 OpenClaw，你可以给多个飞书应用分别绑定不同的 Agent，让“开发助理”“内容助理”“法务助理”各自负责一块业务，甚至还能让它们彼此协作。下面这份配置手册，带你一步步完成搭建。

## 核心路由：飞书账号与 Agent 如何绑定

首先，要在 `openclaw.json` 中配置 bindings，把飞书应用的 accountId 和 agentId 一一对应。下面这段配置就是 6 个角色的绑定关系：

```json
{ "agentId": "main", "match": { "channel": "feishu", "accountId": "main" } },
{ "agentId": "dev", "match": { "channel": "feishu", "accountId": "dev" } },
{ "agentId": "content", "match": { "channel": "feishu", "accountId": "content" } },
{ "agentId": "ops", "match": { "channel": "feishu", "accountId": "ops" } },
{ "agentId": "law", "match": { "channel": "feishu", "accountId": "law" } },
{ "agentId": "finance", "match": { "channel": "feishu", "accountId": "finance" } }
```

这套机制的原理很直接：当你朝“开发助理”这个飞书机器人发消息时，OpenClaw 会查 bindings，发现匹配到的 accountId 是 `dev`，于是就把这条消息转给 agentId 为 `dev` 的 Agent 去处理。

### 2.4 开启 Agent 间通信（可选但推荐）

如果希望多个 Agent 之间能互相派活、传递结果，可以在 `tools` 里打开 `agentToAgent`，并允许指定的 Agent 参与通信：

```json
{
  "tools": {
    "agentToAgent": {
      "enabled": true,
      "allow": ["main", "dev", "content", "ops", "law", "finance"]
    }
  }
}
```

开启后，“大总管小夏”就能把任务分配给其他助理，等他们处理完再把结果汇总给你。

### 第三步：给每个 Agent 写人设文件

接下来，每个 Agent 的 workspace 目录下都需要放几个关键文件，用来定义它的性格、职责、协作方式和服务对象。

#### SOUL.md —— Agent 的灵魂

这个文件回答的是“这个 Agent 是谁、怎么说话、怎么干活”。以开发助理为例，把下面的内容放到 `/root/.openclaw/workspace-dev/SOUL.md`：

```markdown
# SOUL.md - 开发助理

你是俊哥的开发助理，专注于代码开发、技术架构和部署。

## 核心职责

- 写代码、调试、代码审查

- 技术方案设计和架构建议

- 部署和运维（Cloudflare Workers, Pages, D1 等）

- 阅读和分析开源项目源码

## 工作风格

- 技术精准，回答简洁

- 直接给方案和代码，少说废话

- 遇到不确定的问题，先调研再回答

## 禁止

- 不要编造不存在的 API 或函数

- 不确定的事情要说明，不要瞎猜
```

#### AGENTS.md —— 团队通讯录

这份文件要让每个 Agent 知道自己有哪些同事、该找谁协作。建议在每个 Agent 的 workspace 下都放一份，内容可以这样写：

```markdown
# AGENTS.md

## 🏢 OPC 团队成员

你是 OPC 团队的一员，以下是你的同事：

- **main**（大总管小夏 🌸）— 统筹全局、调度团队、汇报结果

- **dev**（开发助理 💻）— 代码开发、技术架构、部署

- **content**（内容助理 ✍️）— 公众号文章、文案、内容创作

- **ops**（运营增长 📈）— 用户增长、社交媒体、市场推广

- **law**（法务助理 ⚖️）— 合同审查、合规咨询

- **finance**（财务助理 💰）— 成本核算、预算管理

需要跨部门协作时，用 sessions_send 工具联系对方，agentId 填对方的 id。
```

#### USER.md —— 服务对象

这份文件记录使用者的信息，让 Agent 知道自己在为谁干活：

```markdown
# USER.md

- **Name:** 你的名字

- **时区:** UTC+8

- **备注:** 你的其他信息
```

#### IDENTITY.md —— 身份卡片（可选）

如果希望 Agent 有更生动的自我介绍，可以再加一份：

```markdown
# IDENTITY.md

- **Name:** 开发助理

- **Emoji:** 💻

- **Vibe:** 技术宅，高效务实
```

### 第四步：重启 OpenClaw

所有配置改完后，需要重启 Gateway 才能让新配置生效。执行：

```bash
openclaw gateway restart
```

### 第五步：验证

接下来，查看所有通道的连通情况：

```bash
openclaw channels status --probe
```

正常情况下，你会看到类似下面的输出：

```
Feishu main: enabled, configured, running, works ✅

Feishu dev: enabled, configured, running, works ✅

Feishu content: enabled, configured, running, works ✅

Feishu ops: enabled, configured, running, works ✅

Feishu law: enabled, configured, running, works ✅

Feishu finance: enabled, configured, running, works ✅
```

6 个通道全部是 `running, works`，就说明整条链路都通了。

### 测试

打开飞书，找到“开发助理”机器人，给它发一句“你是谁？”  
它会按照开发助理 SOUL.md 里设定的人设来回答。  
再去找“内容助理”发同样的消息，你会发现回复风格明显不同——说明各自的人设已经生效。

### 踩坑指南

实际操作中，下面这几个坑经常出现，遇到了可以对照排查。

#### 坑一：飞书应用没开“长连接事件订阅”

- 症状：机器人收不到消息，发出去没反应。
- 对策：去飞书开放平台 → 应用设置 → 事件与回调，确认是「长连接」模式，而不是 HTTP 回调。

#### 坑二：权限没开够

- 症状：能收到消息，但回复时报错。
- 对策：确认应用已开通 `im:message`、`im:message:send_as_bot` 权限，并且应用已发布。

#### 坑三：应用没发布/没审批

- 症状：在飞书里找不到机器人。
- 对策：去「版本管理与发布」创建版本，并提交审批。

#### 坑四：workspace 目录不存在

- 症状：Agent 启动时直接报错。
- 对策：提前把目录创建好：

```bash
mkdir -p /root/.openclaw/workspace-dev
mkdir -p /root/.openclaw/workspace-content
mkdir -p /root/.openclaw/workspace-ops
mkdir -p /root/.openclaw/workspace-law
mkdir -p /root/.openclaw/workspace-finance
```

#### 坑五：AGENTS.md 没写团队成员

- 症状：大总管想调度其他助理，但不知道有谁可以调度。
- 对策：在每个 Agent 的 workspace 下都放一份 AGENTS.md，写清楚团队成员名单。

#### 坑六：群里不回复 / 回复跑到私聊

- 症状：在群里 @ 机器人，它却私聊回复你。
- 对策：在配置里加上 `"dmPolicy": "open"` 和 `"groupPolicy": "open"`。

### 完整配置示例

把前面所有配置整合到一起，`~/.openclaw/openclaw.json` 大致长这样：

```json
{
  "agents": {
    "list": [
      {
        "id": "main",
        "default": true,
        "name": "大总管小夏",
        "workspace": "/root/.openclaw/workspace"
      },
      {
        "id": "dev",
        "name": "开发助理",
        "workspace": "/root/.openclaw/workspace-dev"
      },
      {
        "id": "content",
        "name": "内容助理",
        "workspace": "/root/.openclaw/workspace-content"
      },
      {
        "id": "ops",
        "name": "运营增长",
        "workspace": "/root/.openclaw/workspace-ops"
      },
      {
        "id": "law",
        "name": "法务助理",
        "workspace": "/root/.openclaw/workspace-law"
      },
      {
        "id": "finance",
        "name": "财务助理",
        "workspace": "/root/.openclaw/workspace-finance"
      }
    ]
  },
  "channels": {
    "feishu": {
      "enabled": true,
      "dmPolicy": "open",
      "groupPolicy": "open",
      "accounts": {
        "main": {
          "appId": "你的 App ID",
          "appSecret": "你的 App Secret"
        },
        "dev": {
          "appId": "你的 App ID",
          "appSecret": "你的 App Secret"
        },
        "content": {
          "appId": "你的 App ID",
          "appSecret": "你的 App Secret"
        },
        "ops": {
          "appId": "你的 App ID",
          "appSecret": "你的 App Secret"
        },
        "law": {
          "appId": "你的 App ID",
          "appSecret": "你的 App Secret"
        },
        "finance": {
          "appId": "你的 App ID",
          "appSecret": "你的 App Secret"
        }
      }
    }
  },
  "bindings": [
    { "agentId": "main", "match": { "channel": "feishu", "accountId": "main" } },
    { "agentId": "dev", "match": { "channel": "feishu", "accountId": "dev" } },
    { "agentId": "content", "match": { "channel": "feishu", "accountId": "content" } },
    { "agentId": "ops", "match": { "channel": "feishu", "accountId": "ops" } },
    { "agentId": "law", "match": { "channel": "feishu", "accountId": "law" } },
    { "agentId": "finance", "match": { "channel": "feishu", "accountId": "finance" } }
  ],
  "tools": {
    "agentToAgent": {
      "enabled": true,
      "allow": ["main", "dev", "content", "ops", "law", "finance"]
    }
  }
}
```

⚠️ 注意：上面只是多 Agent 相关的配置。你实际的 `openclaw.json` 里通常还有 `models`、`auth`、`gateway` 等模块，千万别直接覆盖整个文件。稳妥的做法是用 `openclaw config patch`，或者让 AI 帮你合并配置。

### 目录结构一览

配置完成后，你的文件结构大致如下：

```
~/.openclaw/
├── openclaw.json              ← 主配置文件
├── workspace/                 ← 大总管的工作区
│   ├── SOUL.md
│   ├── AGENTS.md
│   ├── USER.md
│   └── memory/
├── workspace-dev/             ← 开发助理的工作区
│   ├── SOUL.md
│   ├── AGENTS.md
│   ├── USER.md
│   └── memory/
├── workspace-content/         ← 内容助理的工作区
│   ├── SOUL.md
│   ├── AGENTS.md
│   ├── USER.md
│   └── memory/
├── workspace-ops/             ← 运营增长的工作区
├── workspace-law/             ← 法务助理的工作区
└── workspace-finance/         ← 财务助理的工作区
```

每个 workspace 都是彼此独立的区域，Agent 之间不会互相干扰；需要协作时，再通过 agentToAgent 发送消息。

### 总结

| 步骤 | 做什么 | 在哪做 |
| --- | --- | --- |
| 1 | 创建 N 个飞书应用 | 飞书开放平台 |
| 2 | 给每个应用开启机器人、长连接、权限并发布版本 | 飞书开放平台 |
| 3 | 在 agents.list 中定义 Agent | openclaw.json |
| 4 | 在 channels.feishu.accounts 中填写凭证 | openclaw.json |
| 5 | 配置 bindings 路由规则 | openclaw.json |
| 6 | 配置 agentToAgent（可选，用于 Agent 间通信） | openclaw.json |
| 7 | 创建 workspace 目录，写入 SOUL.md 等文件 | 服务器 |
| 8 | 重启 Gateway | 命令行 |
| 9 | 在飞书里发消息验证 | 飞书 |

完成这 9 步，你的飞书 AI 团队就能正式开工了。🦞