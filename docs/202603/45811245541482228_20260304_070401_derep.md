# ﻿# OpenClaw小龙虾多Agent部署：打造你的AI一人军团

我是XXX，专注AI自动化落地与提效实操训练，在社区积累了十余篇精华内容，也在线下主持过几十场AI技术培训。之前那篇OpenClaw小龙虾零基础教程收获了上百个赞，不少学员照着流程走通了，线下甚至组织了50多人的实操营，大家都成功上手了。

这次继续带大家实战OpenClaw多智能体架构，帮你组建一支属于自己的“AI一人军团”。同样是保姆级SOP，照着步骤做即可，哪怕是零基础也能跑通。

废话不多说，直接进入实操。

## 前置条件

如果你还没有部署过OpenClaw，请先参考另一篇教程：如何零成本薅腾讯云服务器，安装OpenClaw并接入飞书机器人。

## 效果预览

搭建完成后，你将在飞书里拥有一组协同作业的AI员工，包括总管、法务、财务、资讯、内容、开发、运营等角色，可以组建群聊进行多智能体协作。

---

### 第一步：批量建立6个飞书应用

你需要多少个AI员工，就创建多少个飞书应用。本示例以6个为例，其中“龙_总管”担任主机器人，其余分别是龙_法务、龙_财务、龙_资讯、龙_内容、龙_开发、龙_运营。

每个应用创建完成后，立即复制并保存好AppID与AppSecret，建议先贴到文本文件里暂存。

接下来为每个应用添加机器人，其他动作先跳过。然后进行批量权限导入：先清空原有权限代码，再粘贴以下权限配置：

```json
{    "scopes": {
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

把上面这个过程重复6遍，最终你会拿到6对AppID和AppSecret。

---

### 第二步：把主机器人“龙_总管”跑通

主机器人的搭建可以参考之前的基础教程。核心动作包括：配置模型与通道、设置飞书事件回调地址、发布飞书应用版本。

发布成功后，在飞书里搜索“小龙虾”机器人（以手机端飞书为例），如果出现“飞书账号未添加到OpenClaw”的提示，不要慌，按以下步骤解决：

---

### 第三步：批量配置子机器人

主机器人就绪后，开始配置其余子机器人。

#### 1. 创建工作空间目录

在服务器上执行以下命令，为每个助理建立独立工作空间：

```bash
mkdir -p /root/.openclaw/workspace-law
mkdir -p /root/.openclaw/workspace-money
mkdir -p /root/.openclaw/workspace-info
mkdir -p /root/.openclaw/workspace-content
mkdir -p /root/.openclaw/workspace-dev
mkdir -p /root/.openclaw/workspace-ops
```

执行完毕后刷新目录，确认文件夹已生成。

#### 2. 修改OpenClaw核心配置

打开配置文件 `/root/.openclaw/openclaw.json`，你需要调整的核心板块只有四个：`agents`、`channels`、`bindings`、`tools`。其余部分不动。

建议先让AI帮你校验JSON，手动改错概率较高。直接复制以下配置模板，把里面的`appId`和`appSecret`替换成你自己的，其余可暂时保持不变，先把多机器人跑通，再做差异化调整：

```json
  "agents": {
   "list": [
      {
        "id": "main",
        "default": true,
        "name": "龙_总管",
        "workspace": "/root/.openclaw/workspace"
      },
      {
        "id": "law",
        "name": "龙_法务",
        "workspace": "/root/.openclaw/workspace-law"
      },
      {
        "id": "money",
        "name": "龙_财务",
        "workspace": "/root/.openclaw/workspace-money"
      },
      {
        "id": "info",
        "name": "龙_资讯",
        "workspace": "/root/.openclaw/workspace-info"
      },
      {
        "id": "content",
        "name": "龙_内容",
        "workspace": "/root/.openclaw/workspace-content"
      },
      {
        "id": "dev",
        "name": "龙_开发",
        "workspace": "/root/.openclaw/workspace-dev"
      },
      {
        "id": "ops",
        "name": "龙_运营",
        "workspace": "/root/.openclaw/workspace-ops"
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
          "appId": "机器人的APPID",
          "appSecret": "机器人的APPSecret"
        },
        "law": {
           "appId": "机器人的APPID",
          "appSecret": "机器人的APPSecret"
        },
        "money": {
          "appId": "机器人的APPID",
          "appSecret": "机器人的APPSecret"
        },
        "info": {
         "appId": "机器人的APPID",
         "appSecret": "机器人的APPSecret"
        },
        "content": {
         "appId": "机器人的APPID",
         "appSecret": "机器人的APPSecret"
        },
         "dev": {
          "appId": "机器人的APPID",
          "appSecret": "机器人的APPSecret"
        },
        "ops": {
          "appId": "机器人的APPID",
          "appSecret": "机器人的APPSecret"
        }
      }
    }
  },
  "bindings": [
     { "agentId": "main", "match": { "channel": "feishu", "accountId": "main" } },
    { "agentId": "law", "match": { "channel": "feishu", "accountId": "law" } },
    { "agentId": "money", "match": { "channel": "feishu", "accountId": "money" } },
    { "agentId": "info", "match": { "channel": "feishu", "accountId": "info" } },
    { "agentId": "content", "match": { "channel": "feishu", "accountId": "content" } },
    { "agentId": "dev", "match": { "channel": "feishu", "accountId": "dev" } },
    { "agentId": "ops", "match": { "channel": "feishu", "accountId": "ops" } }
  ],
  "tools": {
    "agentToAgent": {
      "enabled": true,
        "allow": ["main", "law", "money", "info", "content", "dev", "ops"]
    }
  }
```

配置保存后，重启Gateway让设置生效。

然后在服务器执行以下命令检查飞书通道状态：

```bash
openclaw channels status --probe
```

如果所有子机器人都显示`running`，说明部署成功。

---

### 第四步：发布机器人版本并组建群聊

对每个子机器人重复以下操作：配置事件回调、保存并发布应用版本。

发布完成后，可以分别对话每个机器人，给它们设定人设与身份（示例中可自行编写简短介绍），确认身份生效后，依次把其他子机器人也发布上线。

最后，在飞书里点击加号创建群聊，把所有AI员工拉入群里，多智能体协作的“一人军团”就正式成立了。

---

### 第五步：后续如何扩员？

如果你后来想再添加一个AI员工（比如负责人事的“龙_人事”），流程如下：

1. 在飞书开放平台创建新应用，复制新的AppID和AppSecret。
2. 在OpenClaw里再添加一个飞书机器人，填入新应用的凭证。
3. 设置机器人名称（如`hr`，中文名“龙_人事”），创建对应工作空间 `/root/.openclaw/workspace-hr`。
4. 重启OpenClaw网关：`openclaw gateway restart`。
5. 为新机器人导入权限、发布新版本，最后把它拉进群聊。

至此，你的AI一人军团搭建完毕。关于`SOUL.md`和`skill`文件的进阶玩法，我会在下一期再分享。

---

### 关于作者

【昵称】龙哥  
【所在地】湖北人，现居深圳  
【介绍】  
10年以上开发经验，头部AI社群文曲星，同时担任OpenClaw教练、N8N教练、RPA教练和智能体教练。

三件相对有成就的事：  
① 👸号副业变现七位数；  
② 👸号单日涨粉超过4000，学员三天涨粉两万；  
③ 去年组织25场AI线下实操局，累计触达近千人，输出12篇AI精华帖。

如果对你有帮助，欢迎一键三连，你的鼓励是我更新的动力。搭建成功后记得回来反馈！