# OpenClaw 飞书多智能体部署实战

单实例 OpenClaw 搭配多个飞书机器人，即可组成你的私人 AI 团队。

我是俊哥，破局行动家、AI 编程教练，长期钻研 OpenClaw。春节假期几乎没有停歇，多亏洋哥和孟健不断督促，才保持了产出节奏。今天把 OpenClaw 多 Agent 的玩法拆解出来，供大家参考。

此前我在另一台服务器上搭建过 Telegram 多智能体矩阵，效果很震撼：六个 Telegram 机器人——大总管小俊、开发助理、运营增长、内容助理、法务助理、财务助理——全部汇聚在同一个群组里。没错，就是一个群里同时运行六个 AI。这样安排主要是为了减轻个人精力负担，跟“美女忽略”没关系。

![](img/7a6a81f370185441eb0a861642a47466.png)

![](img/83cd99c689a200e5bf0e8c7c1d73ba6a.png)

考虑到国内用户更习惯飞书生态，我又额外搭建了一套飞书版本。

![](img/9b0941a6e1d4a2630644dfea19a2c0c2.png)

值得庆幸的是，这套玩法我也发到了 X 平台，没想到阅读量达到了 53 万，说明 X 平台依然是流量蓝海。这里把完整思路分享给破局社群的朋友。

![](img/a9e113c6fd11005f0bbc3988148a3eba.png)

## 最终效果

在飞书里拥有多个独立的 AI 助手，每个都具备自己的人设、记忆和专属工作空间：

+ 🌸 大总管小夏 — 负责全局统筹，调度其他助理  
+ 💻 开发助理 — 编写代码、程序调试、应用部署  
+ ✍️ 内容助理 — 文章撰写、文案创作  
+ 📈 运营增长 — 用户增长、市场推广  
+ ⚖️ 法务助理 — 合同审查、合规咨询  
+ 💰 财务助理 — 成本核算、预算管理  

各助理相互独立，又能协同作业。例如大总管可以指派开发助理写代码，完成后再通知内容助理编写文档。

## 开始前需要准备

动手前请确认：

+ OpenClaw 已部署且 Gateway 正常运行（本文以腾讯云 OpenClaw 为例）  
+ 拥有飞书管理员权限，或有协助你操作飞书开放平台的人  

飞书端操作可参考腾讯云官方文档。

## 第一步：在飞书开放平台新建应用

每个 Agent 对应一个飞书应用，也就是一个独立的飞书机器人。Agent 数量是多少，就要创建多少个应用。流程稍显繁琐，请按步骤逐一执行。

每个应用都要完整重复一遍以下流程。

### 新建飞书企业自建应用

用飞书账号登录飞书开放平台（https://open.feishu.cn/app），进入开发者后台，点击“创建企业自建应用”。

![](img/09edc6b41962c7bc19452a870744876f.png)

填写应用名称（例如“OpenClaw助手”）和应用描述，选择应用图标，点击创建，进入应用管理页面。

![](img/271f227997d789b314b642c0cb631e8c.png)

### 接入机器人能力

在刚才创建的应用管理页面，左侧导航栏找到“添加应用能力”，在弹出列表中选择“机器人”，点击添加。

![](img/9e50e3d009e3ab194cfeab28d7875e44.png)

> 提示：添加机器人后可以暂不发布，等其他配置都完成后再统一发布。

### 把应用发布出去

1. 左侧菜单 →「版本管理与发布」  
2. 点击「创建版本」→ 填写版本号（如 1.0.0）→ 提交  
3. 等管理员审批通过（若你自己就是管理员，可直接通过）

### 拿到 AppID 与 AppSecret

前往左侧边栏，定位到“凭据与基础信息”板块并点击进入。在页面中找到“App ID”和“App Secret”两个参数，分别点击页面右侧的“复制”按钮，保存到个人记事本或备忘录中（注意数据安全，切勿泄露），后续步骤需要用到。

![](img/24cc32cf152844ac04bb189f6b2191cb.png)

### 给 OpenClaw 接入模型和通道

接下来，为已部署的 OpenClaw 配置模型和通道（即 OpenClaw channel，比如飞书）。

进入腾讯云控制台（https://console.cloud.tencent.com/lighthouse），选中已部署 OpenClaw 的 Lighthouse 服务器实例，点击服务器卡片进入“管理实例”页面。

![](img/fff5fbfacfeb5cef32d0e5f6dee5b491.png)

**模型参数设置**

为 OpenClaw 配置模型 API Key，可在 Lighthouse 服务器的“应用管理”页面进行操作。

![](img/b2789cede6501d69b130f292dcfef6bd.png)

**飞书通道参数设置**

进入“应用管理”标签页，在“通道配置”输入框中选择“飞书”，输入前面查询到的飞书机器人的 App ID 和 App Secret，点击“应用”并确定执行。等待几十秒，页面提示“保存成功”即完成配置，确保飞书通道显示“使用中”。

提示：OpenClaw 支持在同一台服务器上配置多个通道，例如同时接入 QQ 机器人和飞书机器人。因此，如果当前服务器之前已接入其他通道，也可以继续添加新通道。

![](img/d58d8d0bc4efd93411d8e9f802f0e7e2.png)

> 提示：点击“应用”按钮完成通道配置后，应用管理页面只会显示“使用中”状态，不会展示已配置的 App ID 和 App Secret。

## 飞书机器人后台设置

### 事件订阅

在飞书应用管理页，左侧导航栏找到“事件与回调”，进入页面。在“事件配置”标签页中选择“长连接接收事件”，点击保存。

![](img/e7d8afd54aa44ed86270ca7502626548.png)

⚠️注意：如果这一步报错提示“应用未建立长连接”，请检查前面步骤中的机器人 App ID 和 App Secret 是否已正确配置。

如果事件配置保存成功，可直接进入后续的“添加可接收的事件”步骤。

（可选）如果检查后确认 App ID 和 App Secret 均已正确配置，但点击保存后仍报错“应用未建立长连接”，可参考以下步骤建立长连接：在轻量应用服务器应用管理页面，找到 OpenClaw 状态显示，点击“重启”按钮重启网关服务，再返回飞书开放平台，点击保存事件配置，即可完成长连接建立。

![](img/049dca087884d00ce3cace458a3bc427.png)

### 添加可接收的事件

点击“事件配置”页面中的“添加事件”，在弹出列表中搜索并添加“接收消息”，点击“确认添加”，按照指引确认开通权限。

![](img/88fe73faf82fdc8bf58f7f4c52380d14.png)

（推荐）如果你希望把飞书机器人添加到群聊中使用，可参考前述步骤继续添加更多群组相关权限，主要包括“消息已读”、“机器人进群”、“机器人被移出群”。否则，请跳过本步骤。

![](img/d4ec00c1fa0fd17a26d860eabdb17a4c.png)

完成添加后，可在当前页面列表中查看到已添加的事件。

![](img/6bf9cff740dce4dbf5248d36cc94c8e7.png)

### 回调地址设置

在“事件与回调 - 回调配置”页面中，订阅方式选择“使用长连接接收回调”，点击保存，无需填写其他地址，配置自动生效。

![](img/098b4dcdda3be47f9233a917905d81eb.png)

### 权限批量导入

在飞书应用管理页，左侧导航栏找到“权限管理”，进入页面。点击页面中的“批量导入权限”按钮，弹出权限导入窗口。

![](img/a346c47b3e15153ead077e5892f18d1a.png)

![](img/efbb1740989a554e3e2cb2cb3ebe3c84.png)

复制以下代码，替换弹窗中原有的 JSON 内容，点击下一步，确认新增权限，继续申请开通，确认后等待权限导入完成。

```
{    &quot;scopes&quot;: {
        &quot;tenant&quot;: [
          &quot;aily:file:read&quot;,
          &quot;aily:file:write&quot;,
          &quot;application:application.app_message_stats.overview:readonly&quot;,
          &quot;application:application:self_manage&quot;,
          &quot;application:bot.menu:write&quot;,
          &quot;cardkit:card:write&quot;,
          &quot;contact:contact.base:readonly&quot;,
          &quot;contact:user.employee_id:readonly&quot;,
          &quot;corehr:file:download&quot;,
          &quot;docs:document.content:read&quot;,
          &quot;event:ip_list&quot;,
          &quot;im:chat&quot;,
          &quot;im:chat.access_event.bot_p2p_chat:read&quot;,
          &quot;im:chat.members:bot_access&quot;,
          &quot;im:chat:readonly&quot;,
          &quot;im:message&quot;,
          &quot;im:message.group_at_msg:readonly&quot;,
          &quot;im:message.group_msg&quot;,
          &quot;im:message.p2p_msg:readonly&quot;,
          &quot;im:message:readonly&quot;,
          &quot;im:message:send_as_bot&quot;,
          &quot;im:resource&quot;,
          &quot;sheets:spreadsheet&quot;,
          &quot;wiki:wiki:readonly&quot;
        ],
        &quot;user&quot;: [
          &quot;aily:file:read&quot;,
          &quot;aily:file:write&quot;,
          &quot;contact:contact.base:readonly&quot;,
          &quot;im:chat.access_event.bot_p2p_chat:read&quot;
        ]
      }
    }
```

权限导入完成后，可在权限列表中查看已成功导入的权限。

> 提示：后续使用飞书机器人过程中也可以按需调整权限设置。

![](img/278b5cd77390863a1e7bfd0906bce095.png)

![](img/d61453538a4b008a7619a37915cc0f02.png)

## 创建并发布应用版本

在飞书应用管理页，左侧导航栏找到“版本管理与发布”，进入页面。点击右上角的“创建版本”。

![](img/445513c3f127bea93e1624e3d871cbc0.png)

填写应用版本号（此处以 1.0.0 为例，你也可以自定义版本号）和更新说明，点击保存并确认发布。

![](img/a8023992725ccc17d4c8bcc6c1f824af.png)

待飞书管理员通过发布审核。审核发布成功后，可在“版本管理与发布”页面查看到已发布的版本号和状态。

![](img/e22fb9f4239d7da694146476dec64dfe.png)

## 真正开始和机器人聊天

完成前面步骤后，你可以与飞书机器人单独聊天，也可以将其添加进群聊。

### 一对一私聊

以电脑版飞书为例（手机端操作类似），登录飞书后，点击搜索框。

![](img/10cee816c1a1199d267b4b45ae477bb8.png)

在搜索框中输入前面步骤中创建并发布的飞书机器人应用名称，回车搜索。

![](img/a8b8f33037e10e8a7c954cace4bea4e7.png)

![](img/fbb3be14b68dfe1f5ce77912d007f671.png)

单击搜索到的机器人，进入私聊页面，即可开始与已接入 OpenClaw 的飞书机器人对话。

（可选）首次对话可能会提示如下图所示的配对请求，可复制机器人回复的最后一行命令行。

![](img/81bba279c5123d33ad56d4a7fa611b33.png)

接下来返回轻量应用服务器控制台，选中前面完成 OpenClaw 配置的服务器，点击登录，使用 OrcaTerm 终端免密登录服务器。在终端中粘贴上一步复制的命令行，回车执行。命令执行完成后会提示配对成功。

![](img/975b5ba86204dac7eeb73b98f660f4a6.png)

接着继续尝试与该机器人对话，如果机器人以 AI 方式回复，即说明配对成功。

![](img/e437cc8627ea86dc09fcbe1c1c50f47f.png)

### 把机器人拉进群聊

针对群组聊天场景，可以点击飞书搜索框上方的加号，选择创建群组，完成创建。

![](img/5fa190ae0540b5ffecf2bf0bffda7f8f.png)

![](img/7baeff2d36d51ade05ac4b32ca62c5a3.png)

进入新创建的群组，点击右上角“设置”。

![](img/a34c41ad69573befad1894789fab62d4.png)

在设置中选择“群机器人”，点击“添加机器人”。

![](img/903c7e7a6a740e17b074f7d79d9602ca.png)

在上方搜索框搜索你创建的机器人应用名称。

![](img/0e3a0af60f40258f42b78b5832cb0183.png)

选择之前创建的机器人后，点击“添加”即可将飞书机器人加入群聊，示例如下所示。

![](img/5a94bd2c5adc0a66051ce4dae07e8129.png)

到这里就初步完成了配置，手机版飞书和电脑版飞书上都可以开始与已接入 OpenClaw 的飞书机器人聊天了。

![](img/676132331feb960273030e4ab7f56b1f.png)

注意：机器人只能被添加进同一企业下的群聊，外部群无法添加机器人。

###

**每个应用都要走一遍上面的流程。** 6 个 Agent 就创建 6 个应用，拿到 6 组 App ID + App Secret。

## 第二步：在 OpenClaw 里完成配置（这步可交给 AI 处理）

OpenClaw 的配置文件在 ~/.openclaw/openclaw.json。

你可以手动编辑，也可以让 AI 帮你改（推荐让 AI 改，不容易出错）。

### 2.1 列出你要用的 Agent

告诉 OpenClaw 你有哪些 Agent：

OpenClaw 飞书多智能体全搭建指南

```
{
  &quot;agents&quot;: {
    &quot;list&quot;: [
      {
        &quot;id&quot;: &quot;main&quot;,
        &quot;default&quot;: true,
        &quot;name&quot;: &quot;大总管小夏&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace&quot;
      },
      {
        &quot;id&quot;: &quot;dev&quot;,
        &quot;name&quot;: &quot;开发助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-dev&quot;
      },
      {
        &quot;id&quot;: &quot;content&quot;,
        &quot;name&quot;: &quot;内容助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-content&quot;
      },
      {
        &quot;id&quot;: &quot;ops&quot;,
        &quot;name&quot;: &quot;运营增长&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-ops&quot;
      },
      {
        &quot;id&quot;: &quot;law&quot;,
        &quot;name&quot;: &quot;法务助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-law&quot;
      },
      {
        &quot;id&quot;: &quot;finance&quot;,
        &quot;name&quot;: &quot;财务助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-finance&quot;
      }
    ]
  }
}
```

💡 核心提醒：每个 Agent 必须拥有独立的工作空间！

所谓 workspace，就是 Agent 专属的"工作桌面"，内部存放人设档案（SOUL.md）、记忆库（memory/）、团队通讯录（AGENTS.md）等资料。只有物理隔离，才能避免多个智能体互相干扰。

### 2.2 接入飞书多账号通道

将第一步获取的 App ID 与 App Secret 填入配置：

```
{
  &quot;channels&quot;: {
    &quot;feishu&quot;: {
      &quot;enabled&quot;: true,
      &quot;dmPolicy&quot;: &quot;open&quot;,
      &quot;groupPolicy&quot;: &quot;open&quot;,
      &quot;accounts&quot;: {
        &quot;main&quot;: {
          &quot;appId&quot;: &quot;cli_xxxx1（替换成你的）&quot;,
          &quot;appSecret&quot;: &quot;替换成你的 secret&quot;
        },
        &quot;dev&quot;: {
          &quot;appId&quot;: &quot;cli_xxxx2&quot;,
          &quot;appSecret&quot;: &quot;替换成你的 secret&quot;
        },
        &quot;content&quot;: {
          &quot;appId&quot;: &quot;cli_xxxx3&quot;,
          &quot;appSecret&quot;: &quot;替换成你的 secret&quot;
        },
        &quot;ops&quot;: {
          &quot;appId&quot;: &quot;cli_xxxx4&quot;,
          &quot;appSecret&quot;: &quot;替换成你的 secret&quot;
        },
        &quot;law&quot;: {
          &quot;appId&quot;: &quot;cli_xxxx5&quot;,
          &quot;appSecret&quot;: &quot;替换成你的 secret&quot;
        },
        &quot;finance&quot;: {
          &quot;appId&quot;: &quot;cli_xxxx6&quot;,
          &quot;appSecret&quot;: &quot;替换成你的 secret&quot;
        }
      }
    }
  }
}
```

**关键说明：**

- accounts 配置项里的 key（比如 main、dev、content 等），必须与 agents.list 中的 id 一一对应
- dmPolicy 设为 "open"：表示私聊无需绑定，即可直接对话
- groupPolicy 设为 "open"：表示群聊同样无需配对，可直接使用

### 2.3 设置 bindings 消息路由

告知 OpenClaw：不同飞书机器人的消息，应分发给哪个 Agent 处理。

```
{
  &quot;bindings&quot;: [
    { &quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;main&quot; } },
    { &quot;agentId&quot;: &quot;dev&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;dev&quot; } },
    { &quot;agentId&quot;: &quot;content&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;content&quot; } },
    { &quot;agentId&quot;: &quot;ops&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;ops&quot; } },
    { &quot;agentId&quot;: &quot;law&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;law&quot; } },
    { &quot;agentId&quot;: &quot;finance&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;finance&quot; } }
  ]
}
```

**运作逻辑：** 用户向"开发助理"飞书机器人发送消息 → OpenClaw 通过 bindings 规则匹配到 accountId 为 "dev" → 将请求转交给 agentId 为 "dev" 的 Agent 处理。

### 2.4 启用 Agent 间协作（可选，强烈建议）

打开这一开关后，各个 Agent 就能相互传递消息、协同完成任务：

```
{
  &quot;tools&quot;: {
    &quot;agentToAgent&quot;: {
      &quot;enabled&quot;: true,
      &quot;allow&quot;: [&quot;main&quot;, &quot;dev&quot;, &quot;content&quot;, &quot;ops&quot;, &quot;law&quot;, &quot;finance&quot;]
    }
  }
}
```

开启之后，"大总管" Agent 可以调度其他助手执行具体工作，并把最终结果汇报给你。

## 第三步：为每个 Agent 编写人设文件

在每个 Agent 的 workspace 目录里，需要创建几个核心文件：

### SOUL.md —— 定义 Agent 的"灵魂"

用来规定这个 Agent 是谁、语言风格是什么、工作方式如何。

示例：开发助理的人设文件位于 /root/.openclaw/workspace-dev/SOUL.md

```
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

### AGENTS.md —— 团队通讯录

让每个 Agent 了解团队成员名单及联系方式。

示例：需要在每个 Agent 的 workspace 下都放置一份：

```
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

### USER.md —— 明确"你是谁"

告诉 Agent 它是在为谁服务：

```
# USER.md

- **Name:** 你的名字
- **时区:** UTC+8
- **备注:** 你的其他信息
```

### IDENTITY.md —— Agent 身份卡片（可选）

```
# IDENTITY.md

- **Name:** 开发助理
- **Emoji:** 💻
- **Vibe:** 技术宅，高效务实
```

## 第四步：重启 OpenClaw

配置修改完成后，重启 Gateway 使新配置生效：

```
openclaw gateway restart
```

## 第五步：验证配置是否生效

### 检查全部通道运行状态

```
openclaw channels status --probe
```

理想的输出结果如下：

```
Feishu main: enabled, configured, running, works ✅
Feishu dev: enabled, configured, running, works ✅
Feishu content: enabled, configured, running, works ✅
Feishu ops: enabled, configured, running, works ✅
Feishu law: enabled, configured, running, works ✅
Feishu finance: enabled, configured, running, works ✅
```

只要看到 6 个通道全部显示 running，就说明配置成功！

### 功能测试

1. 打开飞书，找到"开发助理"机器人，发送消息："你是谁？"
2. 它会依据 SOUL.md 中的角色设定进行回复
3. 再次找"内容助理"发送一条消息，确认回复人设有所不同

## 踩坑避坑指南

### 坑一：飞书应用未开启"长连接事件订阅"

**现象：** 机器人收到消息后没有任何响应

**对策：** 进入飞书开放平台 → 应用设置 → 事件与回调，确认当前模式为「长连接」，而不是 HTTP 回调

### 坑二：权限配置不足

**现象：** 能接收到消息，但回复时报错

**对策：** 确保已开通 im:message 和 im:message:send_as_bot 权限，且应用已经发布

### 坑三：应用未发布或未通过审核

**现象：** 在飞书中找不到机器人

**对策：** 前往「版本管理与发布」创建版本，并提交审批

### 坑四：workspace 目录不存在

**现象：** Agent 启动时报错

**对策：** 提前手动创建好目录：

```
mkdir -p /root/.openclaw/workspace-dev
mkdir -p /root/.openclaw/workspace-content
mkdir -p /root/.openclaw/workspace-ops
mkdir -p /root/.openclaw/workspace-law
mkdir -p /root/.openclaw/workspace-finance
```

### 坑五：AGENTS.md 未填写团队成员

**现象：** "大总管"想要调度其他助手，却不知道团队里还有谁

**对策：** 在每个 Agent 的 workspace 下都放一份 AGENTS.md，明确列出团队成员

### 坑六：群聊中未回复，或消息跑到私聊

**现象：** 在群里 @ 机器人，它却在私聊里回复，而不是在群内回应

**对策：** 在配置中同时添加 "dmPolicy": "open" 和 "groupPolicy": "open"

## 完整配置示例

将上述所有配置汇总，保存至 ~/.openclaw/openclaw.json：

```
{
  &quot;agents&quot;: {
    &quot;list&quot;: [
      {
        &quot;id&quot;: &quot;main&quot;,
        &quot;default&quot;: true,
        &quot;name&quot;: &quot;大总管小夏&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace&quot;
      },
      {
        &quot;id&quot;: &quot;dev&quot;,
        &quot;name&quot;: &quot;开发助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-dev&quot;
      },
      {
        &quot;id&quot;: &quot;content&quot;,
        &quot;name&quot;: &quot;内容助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-content&quot;
      },
      {
        &quot;id&quot;: &quot;ops&quot;,
        &quot;name&quot;: &quot;运营增长&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-ops&quot;
      },
      {
        &quot;id&quot;: &quot;law&quot;,
        &quot;name&quot;: &quot;法务助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-law&quot;
      },
      {
        &quot;id&quot;: &quot;finance&quot;,
        &quot;name&quot;: &quot;财务助理&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-finance&quot;
      }
    ]
  },
  &quot;channels&quot;: {
    &quot;feishu&quot;: {
      &quot;enabled&quot;: true,
      &quot;dmPolicy&quot;: &quot;open&quot;,
      &quot;groupPolicy&quot;: &quot;open&quot;,
      &quot;accounts&quot;: {
        &quot;main&quot;: {
          &quot;appId&quot;: &quot;你的 App ID&quot;,
          &quot;appSecret&quot;: &quot;你的 App Secret&quot;
        },
        &quot;dev&quot;: {
          &quot;appId&quot;: &quot;你的 App ID&quot;,
          &quot;appSecret&quot;: &quot;你的 App Secret&quot;
        },
        &quot;content&quot;: {
          &quot;appId&quot;: &quot;你的 App ID&quot;,
          &quot;appSecret&quot;: &quot;你的 App Secret&quot;
        },
        &quot;ops&quot;: {
          &quot;appId&quot;: &quot;你的 App ID&quot;,
          &quot;appSecret&quot;: &quot;你的 App Secret&quot;
        },
        &quot;law&quot;: {
          &quot;appId&quot;: &quot;你的 App ID&quot;,
          &quot;appSecret&quot;: &quot;你的 App Secret&quot;
        },
        &quot;finance&quot;: {
          &quot;appId&quot;: &quot;你的 App ID&quot;,
          &quot;appSecret&quot;: &quot;你的 App Secret&quot;
        }
      }
    }
  },
  &quot;bindings&quot;: [
    { &quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;main&quot; } },
    { &quot;agentId&quot;: &quot;dev&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;dev&quot; } },
    { &quot;agentId&quot;: &quot;content&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;content&quot; } },
    { &quot;agentId&quot;: &quot;ops&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;ops&quot; } },
    { &quot;agentId&quot;: &quot;law&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;law&quot; } },
    { &quot;agentId&quot;: &quot;finance&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;finance&quot; } }
  ],
  &quot;tools&quot;: {
    &quot;agentToAgent&quot;: {
      &quot;enabled&quot;: true,
      &quot;allow&quot;: [&quot;main&quot;, &quot;dev&quot;, &quot;content&quot;, &quot;ops&quot;, &quot;law&quot;, &quot;finance&quot;]
    }
  }
}
```

# 9 步上线飞书 AI 团队

⚠️ 提醒：本文只覆盖多智能体相关配置。你的实际配置文件里还包括 models、auth、gateway 等其他模块，请勿直接覆盖。推荐用 `openclaw config patch` 命令，或者让 AI 协助合并。

## 配置完成后的目录预览

配置好之后，你的项目文件树大致如下：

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

各工作区互相隔离，相当于独立空间；Agent 之间默认不干扰，如需协作可通过 agentToAgent 通信机制实现。

## 九步速查表

| 环节 | 核心操作 | 操作位置 |
| --- | --- | --- |
| 1 | 在飞书开放平台新建 N 个应用 | 飞书开放平台 |
| 2 | 为每个应用开通机器人、长连接，配好权限并发布 | 飞书开放平台 |
| 3 | 编写 agents.list，完成 Agent 定义 | openclaw.json |
| 4 | 在 channels.feishu.accounts 中填入凭证信息 | openclaw.json |
| 5 | 设置 bindings，完成路由规则配置 | openclaw.json |
| 6 | 配置 agentToAgent（可选项，用于 Agent 间通讯） | openclaw.json |
| 7 | 在服务器上建立 workspace 目录，并编写 SOUL.md 等文件 | 服务器 |
| 8 | 通过命令行重启 Gateway | 命令行 |
| 9 | 在飞书中发消息进行验证 | 飞书客户端 |

仅需这 9 步，你的飞书 AI 团队即可正式上线。🦞