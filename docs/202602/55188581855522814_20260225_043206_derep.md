# 单机 OpenClaw，六个飞书机器人，一支 AI 团队

我是XXX，赚钱行动家、AI编程教练、OpenClaw 玩家。这个春节没少折腾，多亏龙哥和孟健天天盯进度，不然我估计又躺平了。前几天刚把 OpenClaw 的多智能体玩法完整梳理了一遍，今天分享给赚钱的各位。文章挺长，建议先收藏再慢慢看。

之前我在另一台设备上搭过一套 Telegram 多智能体阵容，当时就被震住了：六个 bot——总控小俊、研发、增长、内容、法务、财务——全部塞进同一个群聊。对，你没看错，同一个群里六个 AI 同时在线。考虑到国内用户更习惯用飞书生态，我又照着搭了一套飞书版。发到 X 上之后浏览量一路冲到 53 万，确实是个流量蓝海。

这套方案最终的效果是：在飞书里同时拥有多个相互独立的 AI 角色，每个角色都有自己的人设、记忆和工作空间：

🌸 统筹官小夏 — 管理所有任务，指挥其他人协作
💻 研发专员 — 负责代码编写、问题排查、上线部署
✍️ 内容专员 — 产出文章和各类文案
📈 增长专员 — 负责用户增长与市场推广
⚖️ 法律顾问 — 合同审核、合规相关咨询
💰 财务顾问 — 成本核算、预算管控

它们各自独立，又能互相配合。比如统筹官可以让研发专员先去写代码，然后通知内容专员补充文档。

开工之前，先确认两个前提：OpenClaw 已经部署好，Gateway 能正常访问（下面以腾讯云上的 OpenClaw 为例）；手里有飞书管理员权限，或者能请人帮忙在飞书开放平台上处理。

## 第一步：在飞书开放平台上注册应用

要几个角色，就注册几个飞书应用，每个应用对应一个机器人。操作流程有些繁琐，但按步骤来就好。下面这些操作，每个应用都要重复一遍。

**1. 建一个企业自建应用**

用飞书账号登录开发者后台（也就是飞书开放平台）。登录后点击「创建企业自建应用」，填写应用名称（比如 OpenClaw 助手）、描述和图标，创建完成后会自动进入应用管理页。

**2. 把机器人能力加到应用上**

在应用管理页左侧导航栏中，选择「添加应用能力」，在弹出的列表里找到「机器人」并点击添加。这里可以先不发布应用，等全部配置完成后再统一发布。

**3. 拿到 App ID 和 App Secret**

打开左侧菜单的「凭据与基础信息」，页面里能看到 App ID 和 App Secret 两项。分别点击右侧的复制按钮，存到个人备忘录里。这两个值相当于机器人的账号和密码，务必保管好，不能泄露。

**4. 给 OpenClaw 配上模型和飞书通道**

登录腾讯云控制台，选中运行 OpenClaw 的那台轻量服务器，进入实例管理界面。在「应用管理」页面先配置模型 API Key；再在「通道配置」中选择「飞书」，填入上一步复制的 App ID 和 App Secret，点击「应用」。等几十秒，页面提示保存成功，并且通道显示为「使用中」就对了。注意：配置完成后，应用管理页面不会回显你填的 App ID 和 App Secret，所以一开始复制保存的记录要留好。顺便说一句，OpenClaw 允许同一台服务器挂多个通道，比如你已经接了 🐧 机器人，再添加飞书机器人也互不冲突。

**5. 配置事件接收方式**

回到飞书开放平台，在应用管理页左侧找到「事件与回调」，进入「事件配置」页签，把接收方式改成「长连接接收事件」，然后保存。如果系统提示「应用未建立长连接」，优先检查 App ID 和 App Secret 有没有填错；确认无误仍然报错的话，去服务器端重启 OpenClaw 网关，回来后重新保存大概率就能搞定。

**6. 添加事件**

在「事件配置」页面点击「添加事件」，搜索「接收消息」，确认添加并按指引开通权限。如果你打算把机器人拉进群聊使用，建议继续添加「消息已读」「机器人进群」「机器人被移出群」这几个群相关事件。

**7. 设置回调**

切到「事件与回调」下方的「回调配置」，订阅方式选择「使用长连接接收回调」，直接保存，不需要填额外地址。

**8. 导入权限**

从左侧进入「权限管理」，点击「批量导入权限」按钮。把下面的 JSON 完整复制，粘贴到弹窗里替换原有内容，点击下一步，确认新增权限，等系统导入完成即可。

```json
{
  "scopes": {
    "tenant": [
      "aily:file:read",
      "aily:file:write",
      "application:application.app_message_stats.overview:readonly",
      "application:application:self_manage",
      "application:bot.menu:write",
      "cardkit:card:write",
      "contact:contact.base:readonly",
      "contact:user.employee_id:readonly",
      "corehr:file:download",
      "docs:document.content:read",
      "event:ip_list",
      "im:chat",
      "im:chat.access_event.bot_p2p_chat:read",
      "im:chat.members:bot_access",
      "im:chat:readonly",
      "im:message",
      "im:message.group_at_msg:readonly",
      "im:message.group_msg",
      "im:message.p2p_msg:readonly",
      "im:message:readonly",
      "im:message:send_as_bot",
      "im:resource",
      "sheets:spreadsheet",
      "wiki:wiki:readonly"
    ],
    "user": [
      "aily:file:read",
      "aily:file:write",
      "contact:contact.base:readonly",
      "im:chat.access_event.bot_p2p_chat:read"
    ]
  }
}
```

**9. 创建版本并发布**

左侧菜单进入「版本管理与发布」，点右上角「创建版本」，填写版本号（比如 1.0.0）和更新说明，保存后提交发布。如果你的账号就是管理员，审核直接放行。

**10. 与机器人对话**

- **私聊**：在飞书搜索框里输入机器人名字，点搜索结果进入私聊页面。如果第一次聊天时机器人发来一条配对请求，复制它回复的最后一行命令行，到服务器终端粘贴执行，提示配对成功后继续对话，就能得到 AI 的正常回复。
- **群聊**：点搜索框上方的加号新建群组，进入群组后打开右上角设置，选择「群机器人」→「添加机器人」，搜索并添加你创建的机器人。注意：机器人只能加入同一企业下的群，外部群无法添加。

到这里，单个应用的配置就完成了。接下来每个应用都要把整条流程走一遍：6 个 Agent 就创建 6 个应用，收集 6 组 App ID 和 App Secret。

## 第二步：配置 OpenClaw

配置文件位于 ~/.openclaw/openclaw.json。自己手动改可以，但我更推荐让 AI 来改，能减少格式错误。

### 2.1 声明 Agent 列表

首先在 agents.list 里定义团队成员，给每个成员分配 id、名称和 workspace：

```json
{
  "agents": {
    "list": [
      {
        "id": "main",
        "default": true,
        "name": "统筹官小夏",
        "workspace": "/root/.openclaw/workspace"
      },
      {
        "id": "dev",
        "name": "研发专员",
        "workspace": "/root/.openclaw/workspace-dev"
      },
      {
        "id": "content",
        "name": "内容专员",
        "workspace": "/root/.openclaw/workspace-content"
      },
      {
        "id": "ops",
        "name": "增长专员",
        "workspace": "/root/.openclaw/workspace-ops"
      },
      {
        "id": "law",
        "name": "法律顾问",
        "workspace": "/root/.openclaw/workspace-law"
      },
      {
        "id": "finance",
        "name": "财务顾问",
        "workspace": "/root/.openclaw/workspace-finance"
      }
    ]
  }
}
```

⚠️ 这里必须强调：每个 Agent 的 workspace 一定要彼此独立！workspace 相当于 Agent 的私人工作台，SOUL.md 人设文件、memory/ 记忆目录、AGENTS.md 团队资料都放在里面，分开之后才不会互相干扰。

### 2.2 配置飞书多账号通道

接下来把第一步收集到的凭证填进 channels.feishu.accounts。注意：accounts 里的 key（main、dev、content……）要和 agents.list 里的 id 一一对应。dmPolicy 和 groupPolicy 全部设为 open，这样私聊、群聊都能免配对直接使用。

```json
{
  "channels": {
    "feishu": {
      "enabled": true,
      "dmPolicy": "open",
      "groupPolicy": "open",
      "accounts": {
        "main": {
          "appId": "cli_xxxx1（替换成你的）",
          "appSecret": "替换成你的 secret"
        },
        "dev": {
          "appId": "cli_xxxx2",
          "appSecret": "替换成你的 secret"
        },
        "content": {
          "appId": "cli_xxxx3",
          "appSecret": "替换成你的 secret"
        },
        "ops": {
          "appId": "cli_xxxx4",
          "appSecret": "替换成你的 secret"
        },
        "law": {
          "appId": "cli_xxxx5",
          "appSecret": "替换成你的 secret"
        },
        "finance": {
          "appId": "cli_xxxx6",
          "appSecret": "替换成你的 secret"
        }
      }
    }
  }
}
```

### 2.3 配置 bindings 路由

最后用 bindings 明确路由规则，告诉 OpenClaw：来自哪个飞书机器人的消息，交给哪个 Agent 去处理。按照你的团队规划，把对应关系写清楚即可。

到这一步，单机部署的 OpenClaw 加上几个飞书机器人，你的 AI 队伍就算搭建完成了。每个成员既有独立分工，也能在需要时协同作战。想在飞书里复刻这套玩法的朋友，照着上面的流程一步步来就能搞定。祝你顺利跑通，也期待你玩出更多新花样。

#AI编程 #跨境 #AI工具

# OpenClaw 飞书多机器人实战：6 个 AI 助理一次配齐

想让飞书里同时跑多个机器人，而且每个都有明确分工？借助 OpenClaw，你可以接入多个飞书应用，为每个应用绑定一个专属助理；开发、内容、法务、财务各有专责，还能彼此协作。下面这份手册从路由配置讲到问题排查，照着做就能搭好整套体系。

## 路由配置：先让飞书账号与 Agent 对上号

先看 `bindings`。它负责决定：某条来自飞书的消息，应该交给哪一位助理。6 个角色的对应关系如下：

```json
{ "agentId": "main", "match": { "channel": "feishu", "accountId": "main" } },
{ "agentId": "dev", "match": { "channel": "feishu", "accountId": "dev" } },
{ "agentId": "content", "match": { "channel": "feishu", "accountId": "content" } },
{ "agentId": "ops", "match": { "channel": "feishu", "accountId": "ops" } },
{ "agentId": "law", "match": { "channel": "feishu", "accountId": "law" } },
{ "agentId": "finance", "match": { "channel": "feishu", "accountId": "finance" } }
```

这套机制的运行方式很直接：给飞书里的“开发助理”发一句话，OpenClaw 收到后查 bindings，发现消息来自 dev 账号，就转交给 dev 来回复。

### 2.4 打通多个助理之间的协作通道（可选，但建议开启）

如果希望助理之间能互相派活、交换结果，可以在 `tools` 节点下打开 `agentToAgent`，并把允许参与协作的助理加进白名单：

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

开关打开后，小夏（main）就可以把任务分派下去，交给其他同事处理；等他们忙完，再由小夏把结果汇总给你。

### 第三步：为每位助理准备身份与行为文档

每位助理都要在自己的工作目录里放几份固定文件，用来定义身份、职责和服务对象。下面逐个介绍。

#### SOUL.md —— 助理的“自我说明书”

这个文件要回答的问题很简单：助理是谁、用什么语气说话、按什么方式干活。以开发助理为例，把下面的内容保存到 `/root/.openclaw/workspace-dev/SOUL.md`：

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

#### AGENTS.md —— 团队名单

这份文件相当于一份名单，助理看了能知道身边有哪些同事、各自负责什么方向。建议在每位助理的工作目录中都放一份：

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

#### USER.md —— 使用者的档案

这里记录服务对象的基本信息，让助理明白自己是在帮谁做事。按下面的模板填写：

```markdown
# USER.md

- **Name:** 你的名字

- **时区:** UTC+8

#### IDENTITY.md —— 助理的名片（非必需）

想让助理回复时更有辨识度，可以额外加一张名片，定义它的名称、表情和气质。示例：

```markdown
# IDENTITY.md

- **Name:** 开发助理

- **Emoji:** 💻

- **Vibe:** 技术宅，高效务实
```

### 第四步：重启服务

文件都备齐后，执行下面的命令，OpenClaw 的 Gateway 会重新加载全部设置：

```bash
openclaw gateway restart
```

### 第五步：检查通道状态

接着运行下面的命令，探一下各通道是否在线：

```bash
openclaw channels status --probe
```

如果一切正常，你会看到 6 行输出，每行都带有 `enabled, configured, running, works`：

```
Feishu main: enabled, configured, running, works ✅

Feishu dev: enabled, configured, running, works ✅

Feishu content: enabled, configured, running, works ✅

Feishu ops: enabled, configured, running, works ✅

Feishu law: enabled, configured, running, works ✅

Feishu finance: enabled, configured, running, works ✅
```

6 个通道全部显示 `running, works`，就说明链路已经通了。

### 实测一下

进入飞书，给“开发助理”发一句“你是谁？”，它会按开发助理的人设回答。再找“内容助理”问同样的问题，回复风格应该明显不同——说明不同人设已经生效。

### 常见问题排查

#### 1. 长连接没开启

- 现象：发出去的消息没有回应。
- 处理：到飞书开放平台 → 应用设置 → 事件与回调，确认选择的是「长连接」模式，而不是 HTTP 回调。

#### 2. 权限没给全

- 现象：消息能收到，但一回复就报错。
- 处理：检查 `im:message`、`im:message:send_as_bot` 是否已开通，并确认应用已经发布。

#### 3. 应用没发布或审批没过

- 现象：在飞书里找不到 bot。
- 处理：去「版本管理与发布」创建版本并提交审批。

#### 4. 工作目录没建

- 现象：助理启动时直接抛错。
- 处理：先把目录建好，执行：

```bash
mkdir -p /root/.openclaw/workspace-dev
mkdir -p /root/.openclaw/workspace-content
mkdir -p /root/.openclaw/workspace-ops
mkdir -p /root/.openclaw/workspace-law
mkdir -p /root/.openclaw/workspace-finance
```

#### 5. 团队名单没写全

- 现象：大总管想给同事派活，却不清楚团队里有谁。
- 处理：在每位助理的工作目录里放一份 AGENTS.md，把同事和分工列清楚。

#### 6. 群里不回话，回复跑到私聊

- 现象：在群里 @ 机器人，回复却出现在私聊。
- 处理：在 openclaw.json 对应位置补上 `"dmPolicy": "open"` 和 `"groupPolicy": "open"`。

### 一份整合好的 openclaw.json

把上文提到的片段拼到一起，整个配置大致如下：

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

⚠️ 提醒：上面只涉及多 Agent 部分。你本地的 openclaw.json 往往还包含 `models`、`auth`、`gateway` 等区块，不要整个文件覆盖。推荐用 `openclaw config patch` 做增量更新，或交给 AI 合并。

### 文件结构预览

配置就绪后，文件布局大致如下：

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

每个工作目录都是独立空间，助理之间互不干扰；需要配合时，通过 agentToAgent 发消息即可。

### 小结

整个过程可以浓缩成 9 步：

1. 在飞书开放平台创建 N 个应用；
2. 给每个应用开启机器人、长连接、权限，并发布版本；
3. 在 openclaw.json 的 agents.list 中定义助理；
4. 在 channels.feishu.accounts 中填入凭证；
5. 设置 bindings，建立消息路由；
6. 按需开启 agentToAgent；
7. 在服务器上建好工作目录，写入 SOUL.md 等文件；
8. 重启 Gateway；
9. 到飞书里发消息验证。

这 9 步走完，你的飞书 AI 助理团就正式上线了。🦞