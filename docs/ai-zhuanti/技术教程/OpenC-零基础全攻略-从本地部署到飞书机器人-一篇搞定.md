# OpenC 零基础全攻略：从本地部署到飞书机器人，一篇搞定

大家好，我是天津老秦，专注 AI 副业实践，目前以自由职业身份工作。OpenClaw 近期非常火爆，我已经帮助近百位朋友完成部署，并对接了飞书机器人，同时实现了多智能体配置。本次分享涵盖安装、部署、大模型接入、飞书对接及实战案例，全文约 1.4 万字。为了阅读体验，完整内容已同步至飞书文档，建议点击链接查阅。

---

## 飞书文档内容

### OpenClaw 零基础全攻略：从本地部署到飞书机器人，一篇搞定

各位好，我是天津老秦，AI 副业实操者、个人工作室负责人、自由职业者。

近期我带领近百位学员顺利跑通 OpenClaw 部署，并成功对接飞书机器人，实现了多智能体协作。下面这份教程供大家参考。

---

### 一、认识 OpenClaw

#### 1. OpenClaw 是什么

OpenClaw 是一款自托管的 AI 中转网关，能把 WhatsApp、Telegram、Discord、iMessage、飞书等即时通讯工具与 AI 编程助手打通。你只需在本机运行这个网关，它就充当了中间的信使角色。

简单说，OpenClaw 让你在本地拥有一个能执行任务的 AI 助手，而不只是网页上的聊天机器人。它能帮你处理文件、操纵浏览器、发送消息、开展调研，就像电脑里入职了一位数字化员工。

image.png

#### 2. 适用场景

image.png

#### 3. 核心优势

- **数据私有，自主掌控**：网关部署在自身服务器，对话记录与接口密钥不会外泄。
- **一次配置，多端共用**：设置完成后，各类聊天应用可复用同一个 AI。
- **部署简单，上手快**：单进程运行，无需繁琐的微服务架构。
- **社区插件支持**：官方未覆盖的平台，可通过社区插件补足。
- **原生支持 AI 代理**：不仅是大模型对话，还具备工具调用、多轮交互、上下文记忆等能力。

---

### 二、环境准备

开始前，请确保已安装 Node.js 与 Git。

#### 1. 安装 Node.js

前往 Node.js 官方站点下载适合你系统的安装包：https://nodejs.org/zh-cn/download

下载后直接运行安装程序。安装完毕，打开终端（Windows 使用 PowerShell 或 CMD，Mac 使用 Terminal），输入：

```bash
node -v
```

若出现版本号，即表示安装成功。请避免使用过旧的版本。

Mac 用户建议借助 Homebrew 安装，这对开发者更友好，版本管理与更新也更方便。

首先安装 Homebrew（若尚未安装）：

打开终端（按 Command + 空格，输入“终端”或“Terminal”，回车打开）。

执行：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

按提示输入电脑密码，等待完成。

接着安装 Node.js：

```bash
brew install node
```

验证：

```bash
node -v
```

#### 2. 安装 Git

Windows：

访问 https://git-scm.com/downloads，挑选对应版本下载。

下载完毕，运行安装包，一路点击“下一步”，保持默认路径即可。

Mac：

推荐用 Homebrew 安装。

安装 Homebrew（如未安装）：

打开终端（Command + 空格，输入“终端”或“Terminal”，回车）。

运行：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

输入密码并等待。

安装 Git：

```bash
brew install git
```

检查：

```bash
git --version
```

看到类似 `git version 2.42.0` 的输出，说明成功。

#### 3. 安装 Visual Studio（Mac 用户可跳过）

下载页：https://visualstudio.microsoft.com/zh-hans/

安装完成后，以管理员身份打开 PowerShell（右键点击 Windows 图标，选择“Windows PowerShell（管理员）”），依次执行：

```bash
node -v
npm -v
git -v
```

Mac 用户调出终端的方式同上：Command + 空格，输入“终端”或“Terminal”，回车。

---

### 三、安装 OpenClaw

在刚才打开的 PowerShell 窗口中，运行以下命令安装 openclaw（Windows 与 Mac 通用）：

```bash
npm install -g openclaw@latest
```

看到安装提示即代表成功。可用以下命令验证：

```bash
openclaw --version
```

此外，官方也提供了一键安装脚本。

Windows：

```powershell
# 1. 以管理员身份打开 PowerShell
# 2. 执行安装命令
iwr -useb https://openclaw.ai/install.ps1 | iex

# 或使用备用地址
iwr -useb https://clawd.bot/install.ps1 | iex
```

macOS / Linux：

```bash
# 执行安装命令
curl -fsSL https://openclaw.ai/install.sh | bash

# 或使用备用地址
curl -fsSL https://clawd.bot/install.sh | bash
```

---

### 四、OpenClaw 配置

#### 1. 初始化设置

在命令行中执行：

```bash
openclaw onboard
```

运行后进入交互式设置，会出现一些警告提示，直接点选【yes】。

选择“QuickStart”并回车。

随后系统会让你选择 API 接口。请注意：若你已经持有某个平台的 Key，请挑选对应的模型。

如果你还是新手，可以完全照着我的步骤操作。

我自己购买的是阿里云的 Coding Plan Pro，因此按如下方式配置；暂未购买的朋友也不用担心，先按教程设置，稍后再购买来得及。

安装结束后会自动显示提示信息，请根据提示完成 OpenClaw 配置，参考如下：

image.png
image.png
image.png
image.png
image.png
image.png

#### 2. 购买阿里云 Coding Plan 接口

打开链接：https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

认证完成后，再次打开上面的链接，页面会显示相应界面，点击“立即购买”。

image.png

共有两套方案可选，根据自身需求购买，首月价格都很低。

image.png

下方是套餐详情，我选择的是 Pro 版，适合大流量；如果你只是初步尝试，可以先选 Lite 套餐，之后随时升级。

image.png

购买完毕后，刷新以下页面：

https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

此时可看到专属 API Key，请复制保存，后续需要用到。

image.png

#### 3. 配置模型与网关地址

打开终端命令行。

运行以下命令启动 Web UI：

```bash
openclaw dashboard
```

系统会显示一个地址，将其复制到浏览器中打开。

image.png

接着输入以下命令启动网关：（注意：网关启动后不要关闭，否则无法访问网页界面）

```bash
openclaw gateway
```

将刚才复制的链接粘贴到浏览器打开。

image.png

然后在 Web UI 左侧菜单栏中，选择 Config > Raw。

修改配置文件。

下面是完整配置文件示例（注：请将 `YOUR_API_KEY` 替换为你的 Coding Plan API key。意思就是改掉 key 后，直接复制到相应位置。）

```json
{
  "models": {
    "mode": "merge",
    "providers": {
      "bailian": {
        "baseUrl": "https://coding.dashscope.aliyuncs.com/v1",
        "apiKey": "YOUR_API_KEY",
        "api": "openai-completions",
        "models": [
          {
            "id": "qwen3.5-plus",
            "name": "qwen3.5-plus",
            "reasoning": false,
            "input": ["text", "image"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-max-2026-01-23",
            "name": "qwen3-max-2026-01-23",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-next",
            "name": "qwen3-coder-next",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-plus",
            "name": "qwen3-coder-plus",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "MiniMax-M2.5",
            "name": "MiniMax-M2.5",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 204800,
            "maxTokens": 131072
          },
          {
            "id": "glm-5",
            "name": "glm-5",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "glm-4.7",
            "name": "glm-4.7",
            "reasoning": false,
            "input": ["text"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "kimi-k2.5",
            "name": "kimi-k2.5",
            "reasoning": false,
            "input": ["text", "image"],
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "contextWindow": 262144,
            "maxTokens": 32768
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "bailian/qwen3.5-plus"
      },
      "models": {
        "bailian/qwen3.5-plus": {},
        "bailian/qwen3-max-2026-01-23": {},
        "bailian/qwen3-coder-next": {},
        "bailian/qwen3-coder-plus": {},
        "bailian/MiniMax-M2.5": {},
        "bailian/glm-5": {},
        "bailian/glm-4.7": {},
        "bailian/kimi-k2.5": {}
      }
    }
  },
  "gateway": {
    "mode": "local"
  }
}
```

保存配置。

如果在 Web UI 中修改，先点击右上角 **Save** 保存，再点击 **Update** 使配置生效。

image.png

点击后，配置完成。

#### 4. 开始对话

配置完成后，回到刚才的“小龙虾”页面并刷新。

image.png

选择【聊天】

image.png

现在就可以跟它对话了。

image.png

部署小缺点：每次重启电脑后，需要手动打开 PowerShell 并输入 `openclaw gateway run`，否则无法访问控制台网页。

---

### 五、接入飞书机器人

#### 1. 登录飞书开发者后台

在浏览器中打开 open.feishu.cn，登录后进入【开发者后台】。

image.png

#### 2. 创建企业自建应用

点击「创建应用」，选择「企业自建应用」。

image.png

为你的应用起个名字（例如“我的 AI 助手”），上传一个图标，然后点击创建。

应用名称和描述可以随意填写。

# 应用机器人接入配置，三步快速搞定

image.png

三）应用添加机器人配置

前往“应用能力”模块，点击「添加应用能力」。

image.png

在右侧找到“机器人”，点击「添加」。

image.png

四）获取核心凭证（App ID和App Secret）

打开应用详情页面，从左侧菜单进入“凭证与基础信息”。

此时页面上会直接显示 App ID 和 App Secret，请把这两段字符串复制并保存，后续配置需要用到。

image.png

五）配置权限

共有两种方式可以配置权限，入口位于同一位置。

方法一

选择「权限管理」。

image.png

进入「批量导入/导出权限」。

image.png

为了方便大家对照，我整理了一份常用权限清单，内容如下：

{
  "scopes": {
    "tenant": [
      "acs:access_record:readonly",
      "acs:access_record:write",
      "acs:device:write",
      "acs:devices:readonly",
      "acs:users",
      "admin:admin_dept_stat:readonly",
      "admin:admin_user_stat:readonly",
      "admin:app.admin:check",
      "admin:app.admin:readonly",
      "admin:app.admin_id:readonly",
      "admin:app.category:update",
      "admin:app.enable:write",
      "admin:app.info:readonly",
      "admin:app.user_usable:readonly",
      "admin:app.visibility",
      "admin:badge",
      "admin:badge.grant",
      "admin:ent_email_password",
      "aily:data_asset:read",
      "aily:data_asset:upload_file",
      "aily:data_asset:write",
      "aily:file:read",
      "aily:file:write",
      "aily:knowledge:ask",
      "aily:knowledge:read",
      "aily:knowledge:write",
      "aily:message:read",
      "aily:message:write",
      "aily:run:read",
      "aily:run:write",
      "aily:session:read",
      "aily:session:write",
      "aily:skill:read",
      "aily:skill:write",
      "app_engine:application.environment_variable:read",
      "app_engine:application.event:read",
      "app_engine:application.function:write",
      "app_engine:application.log:read",
      "app_engine:application.metric:read",
      "app_engine:approval:read",
      "app_engine:approval:write",
      "app_engine:attachment:read",
      "app_engine:attachment:write",
      "app_engine:data.record.change:read",
      "app_engine:dataset.meta:read",
      "app_engine:dataset.record:read",
      "app_engine:flow:write",
      "app_engine:global_option:read",
      "app_engine:object.meta:read",
      "app_engine:object.record:read",
      "app_engine:object.record:write",
      "app_engine:record_permission.member:write",
      "app_engine:role.member:write",
      "app_engine:role:read",
      "application:application",
      "application:application.app_message_stats.overview:readonly",
      "application:application.app_package",
      "application:application.app_usage_stats.overview:readonly",
      "application:application.app_version",
      "application:application.app_version:readonly",
      "application:application.bot.operator_name:readonly",
      "application:application.collaborators:write",
      "application:application.contacts_range:write",
      "application:application.feedback.feedback_info",
      "application:application:self_manage",
      "application:bot.menu:readonly",
      "application:bot.menu:write",
      "approval:approval",
      "approval:approval.list:readonly",
      "approval:approval:readonly",
      "approval:definition",
      "approval:external_approval",
      "approval:external_instance",
      "approval:instance",
      "approval:instance.comment",
      "approval:task",
      "attendance:overtime_approval:write",
      "attendance:rule",
      "attendance:rule:readonly",
      "attendance:task",
      "attendance:task:readonly",
      "attendance_machine:check_in_record:write",
      "attendance_machine:device:write",
      "attendance_machine:users",
      "baike:entity",
      "baike:entity:exempt_delete",
      "baike:entity:exempt_review",
      "baike:entity:readonly",
      "base:app:copy",
      "base:app:create",
      "base:app:read",
      "base:app:update",
      "base:collaborator:create",
      "base:collaborator:delete",
      "base:collaborator:read",
      "base:dashboard:copy",
      "base:dashboard:read",
      "base:field:create",
      "base:field:delete",
      "base:field:read",
      "base:field:update",
      "base:form:read",
      "base:form:update",
      "base:record:create",
      "base:record:delete",
      "base:record:read",
      "base:record:retrieve",
      "base:record:update",
      "base:role:create",
      "base:role:delete",
      "base:role:read",
      "base:role:update",
      "base:table:create",
      "base:table:delete",
      "base:table:read",
      "base:table:update",
      "base:view:read",
      "base:view:write_only",
      "bitable:app",
      "bitable:app:readonly",
      "block:entity",
      "block:message",
      "board:whiteboard:node:create",
      "board:whiteboard:node:delete",
      "board:whiteboard:node:read",
      "board:whiteboard:node:update",
      "calendar:calendar",
      "calendar:calendar.acl:create",
      "calendar:calendar.acl:delete",
      "calendar:calendar.acl:read",
      "calendar:calendar.event:create",
      "calendar:calendar.event:delete",
      "calendar:calendar.event:read",
      "calendar:calendar.event:reply",
      "calendar:calendar.event:update",
      "calendar:calendar.free_busy:read",
      "calendar:calendar:create",
      "calendar:calendar:delete",
      "calendar:calendar:read",
      "calendar:calendar:readonly",
      "calendar:calendar:subscribe",
      "calendar:calendar:update",
      "calendar:exchange.bindings:create",
      "calendar:exchange.bindings:delete",
      "calendar:exchange.bindings:read",
      "calendar:room",
      "calendar:room:readonly",
      "calendar:settings.caldav:create",
      "calendar:settings.workhour:read",
      "calendar:time_off:create",
      "calendar:time_off:delete",
      "calendar:timeoff",
      "cardkit:card:read",
      "cardkit:card:write",
      "cardkit:template:read",
      "collab_plugins:collab_plugins",
      "collab_plugins:collab_plugins.relation.change:read",
      "contact:contact",
      "contact:contact.base:readonly",
      "contact:contact:update_department_id",
      "contact:contact:update_user_id",
      "contact:department.base:readonly",
      "contact:department.hrbp:readonly",
      "contact:department.organize:readonly",
      "contact:functional_role",
      "contact:functional_role:readonly",
      "contact:group",
      "contact:group:readonly",
      "contact:job_family",
      "contact:job_family:readonly",
      "contact:job_level",
      "contact:job_level:readonly",
      "contact:job_title:readonly",
      "contact:role:readonly",
      "contact:unit",
      "contact:unit:readonly",
      "contact:user.assign_info:read",
      "contact:user.base:readonly",
      "contact:user.department:readonly",
      "contact:user.dotted_line_leader_info.read",
      "contact:user.email:readonly",
      "contact:user.employee:readonly",
      "contact:user.employee_id:readonly",
      "contact:user.employee_number:read",
      "contact:user.gender:readonly",
      "contact:user.id:readonly",
      "contact:user.job_family:readonly",
      "contact:user.job_level:readonly",
      "contact:user.phone:readonly",
      "contact:user.subscription_ids:write",
      "contact:user.user_geo",
      "contact:work_city:readonly",
      "corehr:additional_job.compensation_type:read",
      "corehr:additional_job.compensation_type:write",
      "corehr:additional_job.job:read",
      "corehr:additional_job.job:write",
      "corehr:additional_job.job_level:read",
      "corehr:additional_job.job_level:write",
      "corehr:additional_job.position:read",
      "corehr:additional_job.position:write",
      "corehr:additional_job.service_company:read",
      "corehr:additional_job.service_company:write",
      "corehr:additional_job.work_shift:read",
      "corehr:additional_job.work_shift:write",
      "corehr:additional_job:read",
      "corehr:additional_job:write",
      "corehr:approval_groups.orgdraft_department_change:read",
      "corehr:approval_groups.orgdraft_job_change:read"
    ]
  }
}

CoreHR 系统权限全景拆解：涵盖组织、薪酬、合同与员工全模块

如果你正在对接 CoreHR 人力资源系统，一定会遇到一长串以 "corehr" 开头的接口权限标识。这些标识决定了哪些模块可以读取、写入、修改或删除。为了方便开发者和管理员快速检索，我们将所有权限按业务领域重新归类，逐一列出如下。

【审批组与组织草稿】
- 组织草稿岗位变更读取权限：corehr:approval_groups.orgdraft_position_change:read
- 审批组读取权限：corehr:approval_groups:read

【授权管理】
- 业务伙伴授权读取：corehr:authorization.bp:read
- 授权读取：corehr:authorization:read
- 授权写入：corehr:authorization:write

【业务伙伴（BP）查询】
- 按部门获取BP读取：corehr:bp.get_by_department:read
- BP列表读取：corehr:bp.list:read

【公共数据】
- 基础数据读取：corehr:common_data.basic_data:read
- ID转换读取：corehr:common_data.id.convert:read
- 元数据读取：corehr:common_data.meta_data:read
- 元数据写入：corehr:common_data.meta_data:write
- 预置数据读取：corehr:common_data.preset_data:read
- 预置数据写入：corehr:common_data.preset_data:write

【公司信息】
- 公司读取：corehr:company:read
- 公司写入：corehr:company:write

【薪酬管理】
- 保险读取：corehr:compensation.insurance:read
- 一次性付款读取：corehr:compensation.lump_sum_payment:read
- 一次性付款写入：corehr:compensation.lump_sum_payment:write
- 重复付款删除：corehr:compensation.recurring_payment:delete
- 重复付款读取：corehr:compensation.recurring_payment:read
- 重复付款更新：corehr:compensation.recurring_payment:update
- 重复付款写入：corehr:compensation.recurring_payment:write
- 社保调整记录读取：corehr:compensation.social_adjust_record:read
- 社保档案读取：corehr:compensation.social_archive:read
- 社保计划读取：corehr:compensation.social_plan:read
- 薪酬档案写入：corehr:compensation_archive:write
- 薪酬档案描述变更读取：corehr:compensation_archive_detail.change_description:read
- 薪酬档案指标读取：corehr:compensation_archive_detail.indicators:read
- 薪酬档案项目读取：corehr:compensation_archive_detail.items:read
- 薪酬档案计划读取：corehr:compensation_archive_detail.plan:read
- 薪酬档案薪酬等级读取：corehr:compensation_archive_detail.salary_level:read
- 薪酬档案详情读取：corehr:compensation_archive_detail:read
- 薪酬变更原因读取：corehr:compensation_change_reason:read
- 薪酬指标读取：corehr:compensation_indicator:read
- 薪酬项目读取：corehr:compensation_item:read
- 薪酬项目类别读取：corehr:compensation_item_category:read
- 薪酬计划读取：corehr:compensation_plan:read
- 薪酬计划详情指标读取：corehr:compensation_plan_detail.indicators:read
- 薪酬计划详情项目读取：corehr:compensation_plan_detail.items:read
- 薪酬标准读取：corehr:compensation_standards:read

【合同管理】
- 合同公司读取：corehr:contract.company:read
- 合同公司写入：corehr:contract.company:write
- 合同期限读取：corehr:contract.period:read
- 合同期限写入：corehr:contract.period:write
- 合同创建：corehr:contract:create
- 合同读取：corehr:contract:read
- 合同写入：corehr:contract:write

【核心系统权限】
- 核心HR权限：corehr:corehr
- 核心HR只读权限：corehr:corehr:readonly

【成本中心与分配】
- 成本分配读取：corehr:cost_allocation:read
- 成本分配写入：corehr:cost_allocation:write
- 成本中心读取：corehr:cost_center:read
- 成本中心写入：corehr:cost_center:write
- 默认成本中心读取：corehr:default_cost_center:read
- 默认成本中心写入：corehr:default_cost_center:write

【部门与自定义组织】
- 自定义组织读取：corehr:custom_org:read
- 自定义组织写入：corehr:custom_org:write
- 部门成本中心ID读取：corehr:department.cost_center_id:read
- 部门自定义字段读取：corehr:department.custom_fields:read
- 部门经理搜索读取：corehr:department.manager.search:read
- 部门经理读取：corehr:department.manager:read
- 部门操作日志读取：corehr:department.operation_log:read
- 部门组织搜索读取：corehr:department.organize.search:read
- 部门组织读取：corehr:department.organize:read
- 部门读取：corehr:department:read
- 部门写入：corehr:department:write

【草稿】
- 草稿读取：corehr:draft:read

【员工管理】
- 员工新增写入：corehr:employee.add:write
- 员工全部BP读取：corehr:employee.all_bp:read
- 员工BP读取：corehr:employee.bp:read
- 员工事件读取：corehr:employee.event:read
- 员工职位数据读取：corehr:employee.job_data:read
- 员工更新写入：corehr:employee.update:write
- 员工读取：corehr:employee:read
- 员工写入：corehr:employee:write

【国际派遣与雇佣（详细字段）】
- 国际派遣读取：corehr:employees.international_assignment:read
- 国际派遣写入：corehr:employees.international_assignment:write
- 国际派遣BT读取：corehr:employment.international_assignment.bt:read
- 国际派遣薪酬类型读取：corehr:employment.international_assignment.compensation_type:read
- 国际派遣薪酬类型写入：corehr:employment.international_assignment.compensation_type:write
- 国际派遣自定义字段APAAS ID读取：corehr:employment.international_assignment.custom_field.apaas_id__c:read
- 国际派遣自定义字段读取：corehr:employment.international_assignment.custom_field:read
- 国际派遣自定义字段写入：corehr:employment.international_assignment.custom_field:write
- 国际派遣工作读取：corehr:employment.international_assignment.job:read
- 国际派遣工作写入：corehr:employment.international_assignment.job:write
- 国际派遣工作族群读取：corehr:employment.international_assignment.job_family:read
- 国际派遣工作族群写入：corehr:employment.international_assignment.job_family:write
- 国际派遣工作等级读取：corehr:employment.international_assignment.job_grade:read
- 国际派遣工作等级写入：corehr:employment.international_assignment.job_grade:write
- 国际派遣工作级别读取：corehr:employment.international_assignment.job_level:read
- 国际派遣工作级别写入：corehr:employment.international_assignment.job_level:write
- 国际派遣岗位读取：corehr:employment.international_assignment.position:read
- 国际派遣岗位写入：corehr:employment.international_assignment.position:write
- 国际派遣服务公司读取：corehr:employment.international_assignment.service_company:read
- 国际派遣服务公司写入：corehr:employment.international_assignment.service_company:write
- 国际派遣每周工时读取：corehr:employment.international_assignment.weekly_working_hours:read
- 国际派遣每周工时写入：corehr:employment.international_assignment.weekly_working_hours:write
- 国际派遣工作日历读取：corehr:employment.international_assignment.work_calendar:read
- 国际派遣工作日历写入：corehr:employment.international_assignment.work_calendar:write
- 国际派遣工作地点读取：corehr:employment.international_assignment.work_location:read
- 国际派遣工作地点写入：corehr:employment.international_assignment.work_location:write
- 国际派遣工作班次读取：corehr:employment.international_assignment.work_shift:read
- 国际派遣工作班次写入：corehr:employment.international_assignment.work_shift:write
- 国际派遣工时类型读取：corehr:employment.international_assignment.working_hours_type:read
- 国际派遣工时类型写入：corehr:employment.international_assignment.working_hours_type:write

【雇佣信息】
- 雇佣薪酬计划档案读取：corehr:employment.archive_cpst_plan:read
- 雇佣任务读取：corehr:employment.assignment:read
- 雇佣任务薪酬组读取：corehr:employment.assignment_pay_group:read
- 雇佣薪酬类型读取：corehr:employment.compensation_type:read
- 雇佣薪酬类型写入：corehr:employment.compensation_type:write
- 雇佣合同类型读取：corehr:employment.contract_type:read
- 雇佣成本中心读取：corehr:employment.cost_center:read
- 雇佣自定义字段读取：corehr:employment.custom_field:read
- 雇佣自定义组织读取：corehr:employment.custom_org:read
- 雇佣自定义组织写入：corehr:employment.custom_org:write
- 雇佣自定义组织字段读取：corehr:employment.custom_org_field:read
- 雇佣自定义组织字段写入：corehr:employment.custom_org_field:write
- 雇佣录用薪资读取：corehr:employment.has_offer_salary:read
- 雇佣工作读取：corehr:employment.job:read
- 雇佣工作等级读取：corehr:employment.job_grade:read
- 雇佣工作等级写入：corehr:employment.job_grade:write
- 雇佣工作级别读取：corehr:employment.job_level:read
- 雇佣工作级别写入：corehr:employment.job_level:write
- 雇佣竞业限制协议读取：corehr:employment.non_compete_covenant:read
- 雇佣竞业限制协议写入：corehr:employment.non_compete_covenant:write
- 雇佣离职原因搜索读取：corehr:employment.offboarding_reason.search:read
- 雇佣离职原因读取：corehr:employment.offboarding_reason:read
- 雇佣路径读取：corehr:employment.pathway:read
- 雇佣路径写入：corehr:employment.pathway:write
- 雇佣薪酬组读取：corehr:employment.pay_group:read
- 雇佣岗位读取：corehr:employment.position:read
- 雇佣岗位写入：corehr:employment.position:write
- 雇佣招聘项目ID读取：corehr:employment.recruitment_project_id:read
- 雇佣读取：corehr:employment:read
- 雇佣写入：corehr:employment:write

【文件操作】
- 文件下载：corehr:file:download
- 文件写入：corehr:file:write

【流程定义】
- 流程定义读取：corehr:flow.definition:read

【国际派遣顶层权限】
- 国际派遣读取：corehr:international_assignment:read
- 国际派遣写入：corehr:international_assignment:write

【工作与职位】
- 工作级别读取：corehr:job.job_level:read
- 工作唯一标识读取：corehr:job.only:read
- 工作读取：corehr:job:read
- 工作写入：corehr:job:write

【职位变动】
- 职位变动公司读取：corehr:job_change.company:read
- 职位变动公司写入：corehr:job_change.company:write
- 职位变动薪酬类型读取：corehr:job_change.compensation_type:read
- 职位变动薪酬类型写入：corehr:job_change.compensation_type:write
- 职位变动合同结束日期读取：corehr:job_change.contract_end_date:read
- 职位变动合同结束日期写入：corehr:job_change.contract_end_date:write
- 职位变动合同编号读取：corehr:job_change.contract_number:read
- 职位变动合同编号写入：corehr:job_change.contract_number:write
- 职位变动合同开始日期读取：corehr:job_change.contract_start_date:read
- 职位变动合同开始日期写入：corehr:job_change.contract_start_date:write
- 职位变动合同类型读取：corehr:job_change.contract_type:read
- 职位变动合同类型写入：corehr:job_change.contract_type:write
- 职位变动成本中心读取：corehr:job_change.cost_center:read
- 职位变动成本中心写入：corehr:job_change.cost_center:write
- 职位变动部门读取：corehr:job_change.department:read
- 职位变动部门写入：corehr:job_change.department:write
- 职位变动直属经理写入：corehr:job_change.direct_manager:write
- 职位变动虚线经理写入：corehr:job_change.dotted_manager:write
- 职位变动雇佣时长类型读取：corehr:job_change.duration_type:read

以上便是 CoreHR 系统中涉及的全部接口权限标识。无论你是在做角色配置、接口调试还是权限审计，建议将此清单收藏备用，按需分配读写能力，避免遗漏关键模块。

# CoreHR 接口权限全指南

想要一次性理清 CoreHR 的全部接口权限？本文将系统中全部的读写许可做了系统性整理，涵盖员工档案、职位调整、离职入职、考勤假期等核心模块。无论是进行角色配置、做权限审计，还是对接开发文档，这里都能帮你迅速锁定所需的权限标识符。

## 一、岗位变动模块（job_change）

本模块囊括员工岗位调整的全部读写控制点，覆盖职位、职系、职级、职业路径、试用期、薪酬调整开关等维度。

- corehr:job_change.duration_type:write
- corehr:job_change.employee_subtype:read
- corehr:job_change.employment_custom_field:read
- corehr:job_change.is_adjust_salary:read
- corehr:job_change.job:read
- corehr:job_change.job:write
- corehr:job_change.job_family:read
- corehr:job_change.job_family:write
- corehr:job_change.job_grade:read
- corehr:job_change.job_grade:write
- corehr:job_change.job_level:read
- corehr:job_change.job_level:write
- corehr:job_change.pathway:read
- corehr:job_change.pathway:write
- corehr:job_change.probation_end_date:write
- corehr:job_change.probation_exist:read
- corehr:job_change.probation_exist:write
- corehr:job_change.remark:read
- corehr:job_change.remark:write
- corehr:job_change.service_company:read
- corehr:job_change.service_company:write
- corehr:job_change.signing_type:write
- corehr:job_change.social_security_city:read
- corehr:job_change.social_security_city:write
- corehr:job_change.status_update_event:read
- corehr:job_change.update_event_v2:read
- corehr:job_change.weekly_working_hours:write
- corehr:job_change.work_location:write
- corehr:job_change.work_shift:read
- corehr:job_change.work_shift:write
- corehr:job_change.workforce_type:read
- corehr:job_change.workforce_type:write
- corehr:job_change.working_calendar:read
- corehr:job_change.working_calendar:write
- corehr:job_change.working_hours_type:write
- corehr:job_change:create
- corehr:job_change:read
- corehr:job_change:write

## 二、职位基础数据权限（job_data）

下方列出职位基础数据的读写控制项，涉及任命原因、薪酬类型、服务公司、班次等内容。

- corehr:job_data.assignment_start_reason:read
- corehr:job_data.compensation_type:read
- corehr:job_data.job_data_reason:read
- corehr:job_data.service_company:read
- corehr:job_data.work_shift:read
- corehr:job_data:read
- corehr:job_data:readonly
- corehr:job_data:write

## 三、职位分级体系权限（job_family / job_grade / job_level）

此板块用于维护职位分类体系与等级架构，读取和写入权限均已开放。

- corehr:job_family:read
- corehr:job_family:write
- corehr:job_grade:read
- corehr:job_grade:write
- corehr:job_level
- corehr:job_level:read
- corehr:job_level:readonly
- corehr:job_level:write

## 四、假期与考勤权限（leave / leave_grant / leaves）

本章节汇集了请假申请、假期发放及假期记录的查询与变更权限。

- corehr:leave:read
- corehr:leave_grant:read
- corehr:leave_grant:write
- corehr:leave_granting_record:write
- corehr:leave_record:read
- corehr:leaves:read

## 五、工作地点数据权限（locations）

工作地点资源的读写控制列表如下：

- corehr:locations:read
- corehr:locations:write

## 六、离职管理权限（offboarding）

离职流程的完整控制权限集中在此，涵盖离职清单、保密协议、社保保留、账户注销等环节。

- corehr:offboarding.block_list:read
- corehr:offboarding.block_list:write
- corehr:offboarding.checklist_status_message:read
- corehr:offboarding.custom_field:read
- corehr:offboarding.last_attendance_date:read
- corehr:offboarding.noncompete_agreement:read
- corehr:offboarding.retain_account:read
- corehr:offboarding.retain_account:write
- corehr:offboarding.revoke:write
- corehr:offboarding.signature:read
- corehr:offboarding.social_insurance:read
- corehr:offboarding.status_message_v2:read
- corehr:offboarding.submit:write
- corehr:offboarding.update:write
- corehr:offboarding.update_field_message:read
- corehr:offboarding:read
- corehr:offboarding:write

## 七、组织角色与通道模块（orgrole_info / out / pathway）

组织角色、外部通道与职业路径相关的权限如下：

- corehr:orgrole_info:read
- corehr:out:write
- corehr:pathway:read
- corehr:pathway:write

## 八、个人档案字段权限（person）

人员档案模块字段数量最多，囊括国籍、地址、银行账户、出生地、公民身份、入职时间、出生日期、受抚养人、学历、邮箱、紧急联系人、性别、户口、残疾身份、独居老人、姓名、婚姻状况、烈士家属、国民ID、国籍、籍贯、护照号、个人简介、电话、政治面貌、首选名、种族、宗教、居民税、工作经历等，提供读取、写入及部分搜索权限。

- corehr:person.additional_nationalities:read
- corehr:person.additional_nationalities:write
- corehr:person.address:read
- corehr:person.address:write
- corehr:person.bank_account:read
- corehr:person.bank_account:write
- corehr:person.born_country_region:read
- corehr:person.born_country_region:write
- corehr:person.citizenship_status:read
- corehr:person.citizenship_status:write
- corehr:person.custom_field:read
- corehr:person.custom_field:write
- corehr:person.date_entered_workforce:read
- corehr:person.date_entered_workforce:write
- corehr:person.date_of_birth:read
- corehr:person.date_of_birth:write
- corehr:person.dependent:read
- corehr:person.dependent:write
- corehr:person.education:read
- corehr:person.education:write
- corehr:person.email:read
- corehr:person.email:write
- corehr:person.emergency_contact:read
- corehr:person.emergency_contact:write
- corehr:person.entry_leave_time:read
- corehr:person.gender:read
- corehr:person.gender:write
- corehr:person.hukou:read
- corehr:person.hukou:write
- corehr:person.is_disabled:read
- corehr:person.is_disabled:write
- corehr:person.is_old_alone:read
- corehr:person.is_old_alone:write
- corehr:person.legal_name:read
- corehr:person.legal_name:write
- corehr:person.marital_status:read
- corehr:person.marital_status:write
- corehr:person.martyr_family:read
- corehr:person.martyr_family:write
- corehr:person.national_id.search:read
- corehr:person.national_id:read
- corehr:person.national_id:write
- corehr:person.nationality:read
- corehr:person.nationality:write
- corehr:person.native_region:read
- corehr:person.native_region:write
- corehr:person.passport_number:read
- corehr:person.personal_profile:read
- corehr:person.personal_profile:write
- corehr:person.phone.search:read
- corehr:person.phone:read
- corehr:person.phone:write
- corehr:person.political_affiliation:read
- corehr:person.political_affiliation:write
- corehr:person.preferred_name:write
- corehr:person.race:read
- corehr:person.race:write
- corehr:person.religion:read
- corehr:person.religion:write
- corehr:person.resident_tax:read
- corehr:person.resident_tax:write
- corehr:person.resident_tax_custom_field:read
- corehr:person.resident_tax_custom_field:write
- corehr:person.work_experience:read
- corehr:person.work_experience:write
- corehr:person:write

## 九、职位基础信息权限（position）

涉及职位直接主管、雇佣类型、职位、职族、职级、工时类型等字段的读取，同时开放职位资源的读写权限。

- corehr:position.direct_leader:read
- corehr:position.employee_type:read
- corehr:position.job:read
- corehr:position.job_family:read
- corehr:position.job_grade:read
- corehr:position.job_level:read
- corehr:position.working_hours_type:read
- corehr:position:read
- corehr:position:write

## 十、入职前管理权限（pre_hire）

预入职阶段涉及的中台字段与操作权限，包括异常原因、签到数据、公司手册更新、签证支持、成本中心、办公地址、入职地址、搜索、退出原因等，以及入职流程的完结、删除、恢复、任务转换等操作。

- corehr:pre_hire.abnormal_reason_field:read
- corehr:pre_hire.check_in_data:read
- corehr:pre_hire.company_manual_updated:read
- corehr:pre_hire.company_sponsored_visa:read
- corehr:pre_hire.cost_center:read
- corehr:pre_hire.cost_center:write
- corehr:pre_hire.flow_id:read
- corehr:pre_hire.office_address:read
- corehr:pre_hire.onboarding_address:read
- corehr:pre_hire.search:read
- corehr:pre_hire.withdrawn_reason:read
- corehr:pre_hire:check_work_email
- corehr:pre_hire:complete
- corehr:pre_hire:delete
- corehr:pre_hire:read
- corehr:pre_hire:read_only
- corehr:pre_hire:restore_flow_instance
- corehr:pre_hire:transform_onboarding_task
- corehr:pre_hire:transit_tasks
- corehr:pre_hire:update
- corehr:pre_hire:withdraw_onboarding
- corehr:pre_hire:write

## 十一、试用期考核权限（probation）

试用期管理相关的读写权限，包括考核提交、试用期结果、评分等。

- corehr:probation.assessment.submit2:write
- corehr:probation.assessment:write
- corehr:probation.notes:read
- corehr:probation.probation_outcome:read
- corehr:probation.probation_outcome:write
- corehr:probation.score:read

以上便是 CoreHR 全量接口权限的完整清单。可直接用于角色授权、权限审计，也可作为对接技术文档时的核对参考。

# 企业系统API权限全景图：人事、文档、文件与招聘接口一次性梳理

如果你正在对接企业级系统的后台接口，或者在做角色权限设计，这份权限清单值得收藏。它把核心人力资源、组织目录、在线文档、智能识别、云端存储以及招聘等多个业务域的读写权限，整理成了一张结构清晰的接口地图。

先看人力资源核心模块。这里囊括了试用期自评与提交、流程实例及其详情的查看与编辑、安全组访问，以及签名文件与签名模板的读取、终止和入职前签约权限。此外，工作日历、人力规划以及集中报告明细的写入权限也都在列，覆盖了从入职试用到组织规划的关键节点。

再看组织目录模块，粒度更细。部门方面，不仅包括基础的增删改查，还涉及部门路径、上下级关系、负责人、排序权重、外部ID、数据来源、状态等维度的读取与管理；员工方面，涵盖姓名、头像、邮箱、电话、性别、地域、入离职时间、行政邮箱、是否管理员等基础信息，以及工号、职称、入职日期、离职原因、工作地点等工作信息，同时支持员工的创建、离职、复岗、更新及列表检索。职位和地点的基础信息与写入权限同样包含在内。

文档协作模块同样丰富。支持文档的新建、复制、导出、导入、正文阅读及媒体文件的上传与下载；评论可进行创建、读取、更新；文档订阅、成员权限与设置权限的分配和变更也都有对应接口。

智能文档识别模块则聚焦于票证与票据。包括身份证、护照、港澳台通行证、银行卡、名片、驾驶证、健康证、营业执照、食品经营/生产许可、简历、合同字段提取，以及出租车、火车、增值税、车辆等多种发票的识别能力。

在文件存储与在线编辑方面，Docx文档支持创建、区块转换、只读与写权限控制；Drive网盘则提供文件上传、下载、元数据、版本管理、点赞、查看记录及导出等操作权限。

除此之外，清单还涉及EA集成平台中律所律师能力的查询、EHR附件与员工的只读权限、事件IP白名单管理、财务数据写入、帮助台全部与访问权限，以及招聘广告、代理机构、代理账户和应聘管理等模块的接口。

无论你是在构建内部管理平台，还是与外部系统做数据打通，这份权限清单都能帮你快速定位所需的读写节点，避免在接口文档中漏掉关键授权点。

# 平台API权限标识全景图

本文汇总了平台各业务模块的接口权限凭证，范围横跨招聘入职、即时通讯、企业邮箱、主数据管理、会议纪要、动态与 AI 数据、OKR 目标、OCR 与账户会话、薪资发放、绩效考核、个人设置、报表分析、站内搜索、安全合规、电子表格与演示文稿等多个方向。下方按业务域归类整理，方便开发与运维人员快速检索并配置所需授权。

## 招聘模块（hire 系列）

围绕招聘全生命周期展开，涵盖应聘、附件、认证、背景调查、员工、评估、考试、外部应聘与录用、推荐奖励、面试、面试官、职位、职位流程、职位需求、地点、笔记、录用、录用审批模板、录用方案、录用对象、问卷、推荐、推荐账号、推荐网站、站点、站点应聘、站点职位、主题、人才、人才黑名单、人才文件夹、人才文件夹关联、人才标签、三方协议等权限维度。具体授权码如下：

hire:application:readonly, hire:attachment, hire:attachment:readonly, hire:auth, hire:auth:readonly, hire:background_check_order, hire:background_check_order:readonly, hire:ehr_import, hire:employee, hire:employee:readonly, hire:evaluation:readonly, hire:exam, hire:exam:readonly, hire:external_application, hire:external_application:readonly, hire:external_offer, hire:external_offer:readonly, hire:external_referral_reward, hire:interview, hire:interview:readonly, hire:interviewer, hire:interviewer:readonly, hire:job, hire:job.composite_info:readonly, hire:job:readonly, hire:job_process:readonly, hire:job_requirement, hire:job_requirement:readonly, hire:location:readonly, hire:note, hire:note:readonly, hire:offer, hire:offer:readonly, hire:offer_approval_template:readonly, hire:offer_schema:readonly, hire:offer_selection_object, hire:questionnaire, hire:questionnaire:readonly, hire:referral, hire:referral:readonly, hire:referral_account, hire:referral_account:readonly, hire:referral_website:readonly, hire:site, hire:site:readonly, hire:site_application, hire:site_application:readonly, hire:site_job_post:readonly, hire:subject:readonly, hire:talent, hire:talent:readonly, hire:talent_blocklist, hire:talent_blocklist:readonly, hire:talent_folder, hire:talent_folder:readonly, hire:talent_folder_association, hire:talent_tag, hire:talent_tag:readonly, hire:tripartite_agreement, hire:tripartite_agreement:readonly

## 即时通讯模块（im 系列）

涵盖消息收发、群组会话、标签管理、资源预览等即时通信能力，包括应用卡片、业务实体标签、聊天会话、机器人私聊访问、公告、聊天置顶、协作插件、管理员、成员、菜单栏、话题管理、标签页、置顶通知、小部件、会话创建与删除、会话操作、数据同步、普通消息、群消息、私聊消息、消息置顶、表情反馈、紧急消息、消息撤回、机器人发送、多部门与多用户发送、系统消息、消息更新、资源、标签读写、URL 预览、用户代理等权限点。具体授权码如下：

im:app_feed_card:write, im:biz_entity_tag_relation:read, im:biz_entity_tag_relation:write, im:chat, im:chat.access_event.bot_p2p_chat:read, im:chat.announcement:read, im:chat.announcement:write_only, im:chat.chat_pins:read, im:chat.chat_pins:write_only, im:chat.collab_plugins:read, im:chat.collab_plugins:write_only, im:chat.managers:write_only, im:chat.members:bot_access, im:chat.members:read, im:chat.members:write_only, im:chat.menu_tree:read, im:chat.menu_tree:write_only, im:chat.moderation:read, im:chat.tabs:read, im:chat.tabs:write_only, im:chat.top_notice:write_only, im:chat.widgets:read, im:chat.widgets:write_only, im:chat:create, im:chat:delete, im:chat:moderation:write_only, im:chat:operate_as_owner, im:chat:read, im:chat:readonly, im:chat:update, im:datasync.feed_card.time_sensitive:write, im:message, im:message.group_at_msg:readonly, im:message.group_msg, im:message.p2p_msg:readonly, im:message.pins:read, im:message.pins:write_only, im:message.reactions:read, im:message.reactions:write_only, im:message.urgent, im:message.urgent.status:write, im:message.urgent:phone, im:message.urgent:sms, im:message:readonly, im:message:recall, im:message:send_as_bot, im:message:send_multi_depts, im:message:send_multi_users, im:message:send_sys_msg, im:message:update, im:resource, im:tag:read, im:tag:write, im:url_preview.update, im:user_agent:read

## 企业邮箱模块（mail 系列）

围绕邮箱资源展开，包括邮件群组、公共邮箱、个人邮箱及其文件夹、联系人（邮箱与电话）、邮件（地址、正文、主题）、邮箱规则等读写权限。具体授权码如下：

mail:mailgroup, mail:mailgroup:readonly, mail:public_mailbox, mail:public_mailbox:readonly, mail:user_mailbox, mail:user_mailbox.event.mail_address:read, mail:user_mailbox.folder:read, mail:user_mailbox.folder:write, mail:user_mailbox.mail_contact.mail_address:read, mail:user_mailbox.mail_contact.phone:read, mail:user_mailbox.mail_contact:read, mail:user_mailbox.mail_contact:write, mail:user_mailbox.message.address:read, mail:user_mailbox.message.body:read, mail:user_mailbox.message.subject:read, mail:user_mailbox.message:readonly, mail:user_mailbox.rule:read, mail:user_mailbox.rule:write, mail:user_mailbox:readonly

## 主数据与移动设备管理模块（mdm 系列）

涉及公司银行账户、国家地区、法人实体、支出、供应商等主数据与设备管理权限。具体授权码如下：

mdm:company.company_bank_account.account:readonly, mdm:country_region:read, mdm:legal_entity, mdm:legal_entity:readonly, mdm:spend, mdm:spend:readonly, mdm:vendor, mdm:vendor:readonly

## 会议纪要模块（minutes 系列）

覆盖会议纪要的基础信息、媒体导出、统计数据、转录导出等只读与导出权限。具体授权码如下：

minutes:minutes, minutes:minutes.basic:read, minutes:minutes.media:export, minutes:minutes.statistics:read, minutes:minutes.transcript:export, minutes:minutes:readonly

## 动态与 AI 数据模块（moments、myai_data 系列）

包含动态只读权限与个人 AI 数据读取权限。具体授权码如下：

moments:moments:readonly, myai_data:myai_data:read

## OKR 目标管理模块（okr 系列）

围绕 OKR 周期、内容、进度文件上传与删除、进度只读与只写、复盘只读等目标管理能力展开。具体授权码如下：

okr:okr, okr:okr.content:readonly, okr:okr.content:writeonly, okr:okr.period:readonly, okr:okr.period:writeonly, okr:okr.progress.file:upload, okr:okr.progress:delete, okr:okr.progress:readonly, okr:okr.progress:writeonly, okr:okr.review:readonly, okr:okr:readonly

## 光学字符识别与账户会话模块（optical_char_recognition、passport 系列）

包含图片 OCR 识别权限，以及用户会话注销与会话掩码只读权限。具体授权码如下：

optical_char_recognition:image, passport:session:logout, passport:session_mask:readonly

## 薪资管理模块（payroll 系列）

涵盖成本分配明细、分配方案、分配报表、外部数据源配置与记录、工资组、支付活动（归档、监控、读取、明细）、支付明细、薪资计算项目等只读与写入权限。具体授权码如下：

payroll:cost_allocation_details:read, payroll:cost_allocation_plan:read, payroll:cost_allocation_report:read, payroll:external_datasource_configuration:read, payroll:external_datasource_record:read, payroll:external_datasource_record:write, payroll:pay_groups:read, payroll:payment_activity:archive, payroll:payment_activity:monitor, payroll:payment_activity:read, payroll:payment_activity_details:read, payroll:payment_details:read, payroll:payroll_calculation_item:read

## 绩效考核模块（performance 系列）

涉及指标读写、指标库、绩效主体、复盘模板、学期、学期活动、学期用户等绩效管理权限。具体授权码如下：

performance:metric:read, performance:metric:write, performance:metric_lib:read, performance:performance, performance:performance:readonly, performance:review_template:read, performance:semester:read, performance:semester_activity:read, performance:semester_activity:write, performance:semester_user:read

## 个人设置与报表模块（personal_settings、report 系列）

包含系统状态操作与更新，以及报表、报表规则、报表任务的只读权限。具体授权码如下：

personal_settings:status:system_status_operate, personal_settings:status:system_status_update, report:report, report:rule:readonly, report:task:readonly

## 站内搜索与数据源模块（search 系列）

覆盖数据项、数据模式、数据源、数据集文档与数据集的创建、删除、读取与更新等搜索索引能力。具体授权码如下：

search:data_item:create, search:data_item:delete, search:data_item:readonly, search:data_schemas:create, search:data_schemas:delete, search:data_schemas:readonly, search:data_schemas:update, search:data_source, search:data_source:create, search:data_source:delete, search:data_source:readonly, search:data_source:update, search:dataset.docs:create, search:dataset.docs:delete, search:dataset:create, search:dataset:delete

## 安全合规与设备记录模块（security_and_compliance 系列）

包含审计日志只读、设备申请记录读写、设备记录读写等安全合规权限。具体授权码如下：

security_and_compliance:audit_log.openapi_log:readonly, security_and_compliance:device_apply_record:read, security_and_compliance:device_apply_record:write, security_and_compliance:device_record:read, security_and_compliance:device_record:write

## 电子表格与演示文稿模块（sheets、slides 系列）

涵盖电子表格元数据读写、表格创建与读取、演示文稿创建等文档协作权限。具体授权码如下：

sheets:spreadsheet, sheets:spreadsheet.meta:read, sheets:spreadsheet.meta:write_only, sheets:spreadsheet:create, sheets:spreadsheet:read, sheets:spreadsheet:readonly, sheets:spreadsheet:write_only, slides:presentation:create

以上即为全部权限标识的分类汇总，可供接口调用、角色配置或权限审计时参考。

# 平台权限全景图：开发者必看的接口调用清单

如果你正在对接企业协作平台的开放接口，这份权限清单就是你的“通行证地图”。它完整囊括了平台面向开发者开放的所有调用范围，横跨应用权限与用户权限两大维度，涉及文档、任务、会议、日历、通讯录、人事、低代码搭建等几十个核心业务模块，帮助你一次性梳理能做什么、不能做什么。

先看应用层面的权限分布。在文档协作领域，开发者可以申请对演示文稿、空间文档、文件夹的读取、更新或仅写入权限，也能获取文档事件订阅、移动、创建快捷方式等能力；语音转文字与文本翻译接口则分别对应语音识别和内容翻译场景。任务管理模块涵盖附件上传读写、评论发布与查看、自定义字段操作、任务段落及任务实例的多级权限控制，同时支持任务清单的权限读取与写入。视频会议方面，开放了会议创建、预约、录制、报告、会议室管理、会议导出等只读或读写接口，并支持对会议室与录制文件的查询。租户层面则包括域名信息、产品分配详情及只读访问；信任方协作则涉及外部租户的只读查看及协作规则的读写。知识库（维基）方面，可操作成员增删改、节点复制创建移动、空间设置读写等；职场数据模块提供使用数据读取能力。

再看用户层面的权限矩阵。设备与应用管理包括设备写入、只读查询、应用分类更新与应用信息只读等。AI助手相关的权限覆盖数据资产上传读写、文件操作、知识问答、消息读写、运行与会话管理、技能读写等。应用引擎提供应用订阅者读取、应用列表、座位活动与分配、安全审计日志、工作空间表格记录及SQL命令写入等能力。审批模块包括审批实例、只读审批及审批定义。考勤与考勤机分别对应加班审批写入、考勤规则只读及考勤机设备写入。百科词条支持读写及免审机制。低代码搭建是大户，涵盖应用复制创建更新、协作者管理、仪表盘、字段增删改查、表单、记录全生命周期、角色管理、表格与视图等几乎全部操作，同时区分只读与仅写入权限。电子表格应用提供应用级别的读写与只读访问。在线白板节点支持新建、删除、读取与更新。

日历日程模块非常细致：从日历本身的订阅、创建、删除、读写，到日历事件的创建、删除、回复、更新，再到空闲忙碌查询、会议室绑定、工作时段设置、请假申请等，权限粒度细到只读、可写、只订阅等多种组合。卡片与模板、插件关系、组件选择器与用户档案等协作插件权限也一并列出。通讯录方面，开放了联系人、部门、职位的只读查询，以及用户基础信息、部门路径、直属领导、邮箱、员工号、手机、性别、职级、岗位族群、地理位置等字段的读取，部分支持订阅ID写入与用户搜索。人事核心模块涵盖基础数据读取、薪资档案写入及详情查询、薪酬标准、成本中心读写、员工信息、工作日历等。目录服务则支持部门基础信息、计数、自定义字段、数据来源、部门路径、外部ID、子部门状态及ID转换等读取，并支持自定义字段和部门的创建与删除写入。

从整体来看，这些权限并非“一刀切”，而是按照读（read/readonly）、写（write/write_only）、创建（create）、更新（update）、删除（delete）等粒度拆分，部分接口还区分了“全部会议只读”“任务特权只读”等细分场景。对开发者而言，建议按照业务实际需要按需申请，遵循“最小权限”原则，既保证功能正常运行，又降低安全与合规风险。

这份清单可作为接口对接前的核对表，建议收藏备用。

# 接口权限全景图：企业数字化协作的底层通行证

想要一次性掌握企业级系统的全部接口能力？这份权限清单涵盖了组织架构、人员全生命周期、文档知识、云盘存储、即时通讯、邮件通信、财务主数据、会议纪要、OKR目标管理等核心业务模块，是构建高效数字化办公环境的基础通行证。

## 组织架构与人员管理

在部门维度，系统支持查询部门负责人、部门名称、排序权重、所属组织、上级部门 ID 及部门状态；同时提供部门列表获取、部门详情读取和部门搜索功能，并允许创建新部门或更新已有部门信息。

在员工基础信息方面，可读取在职状态、头像、背景图、基础档案、自定义字段、数据来源、所属部门及部门路径、部门排序、个人描述、虚线领导关系、个人邮箱（包含企业邮箱与邮箱别名）、外部 ID、性别、地理位置（支持读取与修改）、管理员身份（普通管理员与主管理员）、离职状态、直属领导及其 ID、手机号、姓名信息（全名、姓、名、别名）、离职时间、角色、账号状态，以及订阅 ID（支持读取与写入）。

在员工生命周期操作上，支持创建新员工、执行员工 ID 转换、办理离职手续、进行员工复职或回归，以及更新员工信息。

此外，还提供员工列表、员工详情读取、员工搜索和员工信息写入权限，并支持对员工类型枚举进行写入操作。

关于职位与地点，系统允许读取职位基础信息和状态、写入职位数据，以及读取地点基础信息和状态、写入地点数据。

## 文档协作与智能识别

在核心文档能力中，支持文档读写与只读访问；文档评论的创建、读取、更新及仅写入操作；文档内容读取；媒体文件的下载与上传；文档订阅及其读取；以及文档的复制、导出与导入。

在文档事件订阅方面，可监听文档删除、编辑和打开事件，并支持对文档事件进行订阅。

在文档权限控制层面，涵盖权限成员的鉴权、创建、删除、只读查看、检索、转移与更新，以及权限设置的读取、只读访问和仅写入操作。

在智能文档识别方面，支持健康证识别和车辆发票识别两类 AI 能力。

对于 DocX 格式文档，提供文档操作、文档块转换、文档创建、只读访问及仅写入权限。

## 云盘存储与文件管理

云盘模块支持整体云盘访问、元数据只读、搜索只读、只读模式、版本管理及版本只读，以及导出只读权限。

在单一文件层面，支持文件读写、文件点赞只读、文件元数据安全标签只读、文件下载、文件只读、文件上传，以及文件查看记录只读访问。

## 即时通讯与消息协作

在聊天会话方面，系统提供聊天功能、机器人私聊事件读取、群组公告的读取与仅写入、聊天置顶的读取与仅写入、协作插件的读取与仅写入、聊天管理员设置、成员列表的读取与写入、聊天审核读取、标签页的读取与仅写入、置顶通知的仅写入；还支持删除聊天、审核写入、读取聊天、只读访问和更新聊天。

在消息管理方面，支持消息操作、消息置顶的读取与仅写入、消息表情反应的读取与仅写入、消息紧急状态设置、消息只读、消息撤回以及消息更新。

## 邮件通信系统

邮件模块包含邮件事件监听、公共邮箱及其只读访问。用户邮箱方面，支持读取事件中的邮件地址，管理邮件文件夹（读取与写入），读取联系人地址和电话并进行联系人写入，读取消息地址、正文和主题并支持消息发送与只读访问，以及读取和写入邮件规则。

## 财务主数据与外部集成

财务与法律主数据层面，支持公司银行账户只读访问，以及法人实体、支出和供应商的读写与只读访问。

外部集成方面，提供律所律师能力信息的读取权限。

## 其他业务权限

此外，系统还包含 IP 列表事件监听、帮助台全部权限及其只读访问、招聘待办只读访问，以及会议纪要的操作、基本信息读取、媒体导出、统计读取、转录导出和只读访问，离线访问权限，以及 OKR 目标管理的操作、OKR 内容的只读与仅写入、OKR 周期只读、OKR 进度文件上传、进度删除和进度只读权限。

这份完整的接口权限清单，从组织人事到文档协作，从云盘存储到即时通讯，再到邮件、财务与目标管理，为企业数字化办公提供了清晰、全面且安全的权限支撑，助力各类业务场景快速落地与高效协同。

## 飞书权限申请

将下方这段权限 JSON 全部复制，粘贴到对应的方框内，然后点击「申请开通」。

```json
      "okr:okr.progress:writeonly",

      "okr:okr.review:readonly",

      "okr:okr:readonly",

      "payroll:cost_allocation_details:read",

      "payroll:external_datasource_configuration:read",

      "payroll:external_datasource_record:read",

      "payroll:external_datasource_record:write",

      "payroll:payment_activity:archive",

      "payroll:payment_activity:monitor",

      "payroll:payment_activity:read",

      "payroll:payment_activity_details:read",

      "payroll:payment_details:read",

      "payroll:payroll_calculation_item:read",

      "performance:performance",

      "performance:performance:readonly",

      "performance:semester:read",

      "report:task:readonly",

      "search:app",

      "search:department:read",

      "search:docs:read",

      "search:message",

      "security_and_compliance:device_apply_record:read",

      "security_and_compliance:device_apply_record:write",

      "security_and_compliance:device_record:read",

      "security_and_compliance:device_record:write",

      "serviceaccount:approval:approvals:read",

      "sheets:spreadsheet",

      "sheets:spreadsheet.meta:read",

      "sheets:spreadsheet.meta:write_only",

      "sheets:spreadsheet:create",

      "sheets:spreadsheet:read",

      "sheets:spreadsheet:readonly",

      "sheets:spreadsheet:write_only",

      "slides:presentation:create",

      "slides:presentation:read",

      "slides:presentation:update",

      "slides:presentation:write_only",

      "space:document.event:read",

      "space:document:delete",

      "space:document:move",

      "space:document:retrieve",

      "space:document:shortcut",

      "space:folder:create",

      "task:attachment:read",

      "task:attachment:write",

      "task:comment",

      "task:comment:read",

      "task:comment:readonly",

      "task:comment:write",

      "task:custom_field:read",

      "task:custom_field:write",

      "task:section:read",

      "task:section:write",

      "task:task",

      "task:task:read",

      "task:task:readonly",

      "task:task:write",

      "task:task:writeonly",

      "task:tasklist:read",

      "task:tasklist:write",

      "trust_party:collaboration.tenant:readonly",

      "trust_party:collaboration_rule:read",

      "trust_party:collaboration_rule:write",

      "vc:export",

      "vc:meeting",

      "vc:meeting:readonly",

      "vc:record",

      "vc:record:readonly",

      "vc:reserve",

      "vc:reserve:readonly",

      "vc:room",

      "vc:room:readonly",

      "wiki:member:create",

      "wiki:member:retrieve",

      "wiki:member:update",

      "wiki:node:copy",

      "wiki:node:create",

      "wiki:node:move",

      "wiki:node:read",

      "wiki:node:retrieve",

      "wiki:node:update",

      "wiki:setting:read",

      "wiki:setting:write_only",

      "wiki:space:read",

      "wiki:space:retrieve",

      "wiki:space:write_only",

      "wiki:wiki",

      "wiki:wiki:readonly"

    ]

  }

}
```

若不想使用上述方法，也可另辟蹊径：进入「权限管理」→「开通权限」，检索 "im:"，将搜索出的相关权限全选，最后点「确认开通权限」。

## 创建应用版本并发布

提交完权限申请后，回到页面顶部，点击「创建版本」。版本号随便填，推荐填 1.0.0，写一条更新说明，先「保存」，再「确认发布」。

## 安装飞书插件

启动 PowerShell 或终端，先试着执行：

```bash
openclaw plugins install @m1heng-clawd/feishu
```

如果上述命令没起作用，可以手动安装，共两步：

第一步，拉取安装包：

```bash
curl -O https://registry.npmjs.org/@m1heng-clawd/feishu/-/feishu-0.1.3.tgz
```

第二步，从本地安装：

```bash
openclaw plugins install ./feishu-0.1.3.tgz
```

装好以后，运行 `openclaw plugins list`，查看列表里是否已经有 feishu。

## openclaw 与飞书插件关联设置

在 PowerShell 中执行配置命令：

```bash
openclaw config
```

进入交互界面后，按顺序做如下选择：

1. 「Local」
2. 「channels」
3. 第一个「Configure/link」
4. 「Feishu」
5. 第二个选项，选中刚才本地下载的飞书插件包

接着，把在飞书开放平台拿到的核心凭证 App ID 和 App Secret 填进去。回车确认后，依次选择：第一个、第 2 个、finish、NO，最后点 Continue。看到“配置完成”的字样，说明关联设置已经成功。

## 事件与回调订阅

回到飞书开放平台，打开你创建的应用，找到「事件与回调」。

在事件配置页面里，选择「订阅方式」，勾选「使用长链接接收事件」，然后保存。

要是这时候弹出“应用未建立长连接”的提示，说明飞书开放平台还没有探测到 OpenClaw 正在运行并监听连接。这时候需要重启网关，让配置生效：

```bash
openclaw gateway
```

保存成功之后，去「添加事件」，选「消息与群组」，把所有事件都勾选，点击「确认添加」。

事件添加完了之后，记得再发布一次版本，版本号写 1.0.1，千万别忘了发布这一步。

到此，飞书这边所有的配置操作都已完成。

## 飞书端功能验证

打开飞书手机客户端或电脑端，会收到一条消息提示，点击「打开应用」。

发一句“你好”，如果能收到回复，就说明连接已经打通。

再试着让助手新建一个 txt 文件，并在里面写上“欢迎各位球友”。如果写入成功，就说明整套流程测试通过了。

## 必装 Skills 详解

下面这三个技能不装，你的 OpenClaw 基本就白装了，属于入门必备、日常常用的核心插件：

- **find-skills** —— 帮你在技能库里寻找更多可用技能的“导航员”
- **tavily-search** —— 专为 AI 场景优化的联网搜索专家
- **proactive-agent** —— 能主动规划任务、及时提醒的“贴心管家”

下面逐个拆解，介绍功能、安装方法和用法，直接复制命令就能跑起来。

### Skill 1：find-skills

它是干嘛的？

find-skills 是一个“元技能”，唯一使命就是帮你发现更多有用的技能。当你遇到新问题，不确定有没有现成技能能用，找它就能找到答案。

简单说：想装其他技能，先得装这个。

主要功能：

- 🔎 关键词检索 ClawHub 上所有技能
- 一键安装搜到的技能
- 查看技能详情、使用说明以及依赖
- 检查已安装技能的更新
- 按作者或分类筛选

安装途径一：一行命令全局安装（推荐，大部分用户都这么做）

这是最稳妥、最通用的办法，装一次，所有项目都能用：

```bash
npx skills add https://github.com/vercel-labs/skills --skill find-skills -g -y
```

或者

```bash
npx skills add vercel-labs/agent-skills@find-skills -g -y
```

安装途径二：用 ClawHub 安装

先装好 ClawHub：

```bash
# 方法1：通过 npm 全局安装（推荐）
npm i -g clawhub
```

装好之后，再执行下面这条：

```bash
# 2. 用 ClawHub 安装 find-skills
clawhub install find-skills
```

要是报错，国内用户可以切换到淘宝镜像源：

```bash
# 设置 npm 淘宝镜像（一劳永逸）
npm config set registry https://registry.npmmirror.com

# 然后再装
npx clawhub@latest install find-skills --force
```

这两种办法都可以，优先推荐第一种。

安装完 find-skills 以后，之后装其他技能都能直接跟助手沟通，让它代劳。

### Skill 2：联网搜索相关技能（如 tavily-search）

它是干嘛的？

一个没有联网搜索能力的 AI 助手，只能依赖训练数据里的旧知识，就连“今天天气怎么样”都只能瞎猜。装上联网搜索相关技能，你的 OpenClaw 就能实时获取最新信息。

怎么装？

直接跟助手对话，发送：

> 帮我找个能联网搜索的技能

助手回复之后，按需选择安装。前期可以用免费的搜索技能，比如 ddg-web-search、web-search-free、baidu-search 等等。

### Skill 3：proactive-agent —— 会主动的“贴心管家”

它是干嘛的？

proactive-agent 能让 OpenClaw 从“被动回答”变成“主动帮忙”。普通 AI 是你问一句它答一句，装了这个技能之后，它能自主规划任务、主动提醒你，甚至在你开口之前就把事情办妥。

核心能力：

- 🧠 自我规划：接到模糊任务，能拆解成具体步骤
- ⏲️ 定时提醒：例如“每周一早上提醒我开会”
- 🔄 任务迭代：完成一步后知道下一步做什么
- 📈 越用越聪明：记住你的使用习惯，主动优化体验

怎么装？

跟助手沟通，发送：

> 帮我安装 proactive-agent skills

## 其他必备与好用的 Skills 推荐

1. **🛰️👸号相关**
   - wechat-mp-cn - 🛰️👸号中文版
   - wechat-article-search - 🛰️文章搜索
   - wechat-publisher - 🛰️发布器
   - wechat-mp-publisher - 🛰️👸号发布
   - wechat-auto-reply - 🛰️自动回复

2. **📕相关**
   - xiaohongshu-mcp(3.578) - 📕自动化
   - xiaohongshu-cn (3.510) - 📕中文版
   - xhs-content-creator(2.160) - 📕内容创作
   - xiaohongshu-publish(2.464) - 📕长文发布

3. **博客相关**
   - blog-master (3.286) - 博客大师(SEO写作系统)
   - hugo-blog-agent (3.433) - Hugo 博客代理
   - blog-content-publish (3.269) - 博客内容发布

4. （待更新）

## OpenClaw 对话多 Agent 架构配置

提示：配置多 Agent 建议优先看老秦的直播教程。下面的图文步骤仅供参考，可能和你当前的情况有出入，同时也会解释 openclaw.json 里的一些配置。

现阶段只有一个飞书机器人，想再增加 1 个或多个机器人，该怎么操作。

视频文件：https://meeting.tencent.com/crm/NgPpMmaba9

### 前置步骤：设置主账号 main

当前只有 1 个机器人时，先把它设为主账号。

1. **检查**

```bash
openclaw status
```

期望的结果是：Agents: 1 (main)

要是没有 main，就继续往下操作。

2. **发送**（不同用户，话术可能略有不同）

> 我想配置多机器人架构  
> 当前只有 1 个机器人  
> 想把它设置为主账号（main）  
> 请帮我配置

3. **确认**

确认

4. **完成**

✅ 主账号设置完成

### 配置流程：添加 Agent

1. **准备凭证**

【👸号】AppID: cli_***  AppSecret: ***  
【编程】AppID: cli_***  AppSecret: ***  
【📕】AppID: cli_***  AppSecret: ***  
【头条】AppID: cli_***  AppSecret: ***

2. **发送请求**（不同用户，话术略有差异）

> 我想添加专业机器人  
> 机器人 name  
> AppID: cli_***  
> AppSecret: ***  
> 请帮我自动配置

3. **提供凭证**

4. **机器人确认**

机器人回复配置预览

5. **确认**

确认

6. **完成**

✅ 配置完成

### 配置文件说明（只看，只了解）

#### 1. agents - 机器人列表

改之前（1 个）：

```json
"agents": {
  "list": [{"id": "main", "default": true, "name": "秦_总管"}]
}
```

改之后（5 个）：

```json
"agents": {
  "list": [
    {"id": "main", "default": true, "name": "秦_总管"},
    {"id": "public", "default": false, "name": "公众号助手"},
    {"id": "coding", "default": false, "name": "编程助手"},
    {"id": "xiaohongshu", "default": false, "name": "小红书助手"},
    {"id": "toutiao", "default": false, "name": "头条助手"}
  ]
}
```

#### 2. bindings - 消息路由

改之前（1 条）：

```json
"bindings": [{"agentId": "main", "match": {"accountId": "main"}}]
```

改之后（5 条）：

路由规则扩展为 5 条，分别对应不同的 Agent ID 和账号匹配，结构与上面类似。

# OpenClaw 六AI助手协作配置全攻略

想在飞书里同时拥有多个分工明确的AI助手，并让它们互相传话、配合完成工作？OpenClaw 正好能做到这一点。只需一份配置文件，你就能组建一支包含总管、👸号助手、编程专家、📕运营、头条运营、知识星球助手在内的六人AI团队。

下面我用大白话，把这套多机器人协作的底层逻辑拆开来讲，手把手教你完成配置。

## 一、智能体编制（agents）

agents 模块决定你要启动哪些 AI 助手。把它当成招募名单：每位助手都有独立的工号、姓名和专属工作目录，互不干扰。

- 工号（id）：main、public、coding、xiaohongshu、toutiao、zsxq
- 姓名（name）：秦_总管、老秦👸号助手、AI 编程牛码、老秦📕助手、老秦今日头条助手、知识星球助手
- 办公位（workspace）：各自独立文件夹
- 默认负责人：只有 main 标记为 default: true，充当团队默认接待人

## 二、协作开关（tools）

tools 模块控制智能体能使用哪些能力，以及它们之间能否沟通。

- sessions.visibility = all：协作者之间可互相查看对话记录
- agentToAgent.enabled = true：打开跨智能体聊天功能，助手之间能私下对话
- agentToAgent.allow：把 main、public、coding、xiaohongshu、toutiao、zsxq 全部写入白名单，彼此可以自由协作

典型协作场景：👸号助手写完文章，直接交给头条助手同步发布；编程专家完成代码后，提交给总管审核把关。

## 三、消息分发绑定（bindings）

bindings 就像公司前台交换机，负责把飞书账号收到的消息，转发给对应的智能体处理。每条规则都包含 agentId 和匹配条件（通道为 feishu，账号ID为对应账号）：

- 飞书账号 main → 秦_总管
- 飞书账号 public → 👸号助手
- 飞书账号 coding → AI 编程牛码
- 飞书账号 xiaohongshu → 📕助手
- 飞书账号 toutiao → 今日头条助手
- 飞书账号 zsxq → 知识星球助手

## 四、通道凭证（channels）

channels 定义智能体通过什么渠道与外界对话，目前仅接入了飞书。

- 通道开关：enabled: true
- 平台凭证：appId 和 appSecret，属于敏感信息，请妥善保管
- 运行模式：websocket
- 账号体系：从最初只有 main 一个账号，扩展到 public、coding、xiaohongshu、toutiao 六个账号，每个账号都需要独立的 AppID 和 AppSecret

## 五、消息流转路线图

一条用户消息在系统内部的走向：

用户发送消息（飞书 / 🛰️等）  
→ channels 接收消息（飞书账号配置）  
→ bindings 进行路由（哪个账号 → 哪个智能体）  
→ agents 处理消息（智能体配置）  
→ tools 提供能力（工具权限）

## 六、核心参数速查

### 1. agents — 智能体定义
作用：声明有哪些机器人  
关键字段：id（唯一标识）、default（是否默认，仅 main 为 true）、name（显示名称）、workspace（独立工作目录）

### 2. tools — 协作权限
作用：配置跨智能体通信  
关键字段：agentToAgent.enabled（是否启用）、agentToAgent.allow（允许的智能体 ID 列表）

### 3. bindings — 分发规则
作用：把消息转发给正确的机器人  
工作原理：飞书消息 → accountId → 匹配 → agentId → 对应智能体

### 4. channels — 渠道配置
作用：配置飞书账号凭证  
关键字段：appId / appSecret（敏感！）、accounts（每个账号单独配置）

## 七、完整配置文件示例

下面这份 openclaw.json 包含所有核心模块，可直接参考使用：

```json
{ 
  "agents": { 
    "defaults": { 
      "model": {"primary": "bailian/qwen3.5-plus"}, 
      "workspace": "/Users/qinzishuai/.openclaw/workspace", 
      "maxConcurrent": 4 
    }, 
    "list": [ 
      {"id": "main", "default": true, "name": "秦_总管", "workspace": "/Users/qinzishuai/.openclaw/workspace"}, 
      {"id": "public", "default": false, "name": "老秦公众号助手", "workspace": "/Users/qinzishuai/.openclaw/workspace-public"}, 
      {"id": "coding", "default": false, "name": "AI 编程牛码", "workspace": "/Users/qinzishuai/.openclaw/workspace-coding"}, 
      {"id": "xiaohongshu", "default": false, "name": "老秦小红书助手", "workspace": "/Users/qinzishuai/.openclaw/workspace-xiaohongshu"}, 
      {"id": "toutiao", "default": false, "name": "老秦今日头条助手", "workspace": "/Users/qinzishuai/.openclaw/workspace-toutiao"}, 
      {"id": "zsxq", "default": false, "name": "知识星球助手", "workspace": "/Users/qinzishuai/.openclaw/workspace-zsxq"} 
    ] 
  }, 
  "tools": { 
    "sessions": {"visibility": "all"}, 
    "agentToAgent": { 
      "enabled": true, 
      "allow": ["main", "public", "coding", "xiaohongshu", "toutiao", "zsxq"] 
    } 
  }, 
  "bindings": [ 
    {"agentId": "main", "match": {"channel": "feishu", "accountId": "main"}}, 
    {"agentId": "public", "match": {"channel": "feishu", "accountId": "public"}}, 
    {"agentId": "coding", "match": {"channel": "feishu", "accountId": "coding"}}, 
    {"agentId": "xiaohongshu", "match": {"channel": "feishu", "accountId": "xiaohongshu"}}, 
    {"agentId": "toutiao", "match": {"channel": "feishu", "accountId": "toutiao"}}, 
    {"agentId": "zsxq", "match": {"channel": "feishu", "accountId": "zsxq"}} 
  ], 
  "channels": { 
    "feishu": { 
      "enabled": true, 
      "appId": "cli_a92c****78dcd5", 
      "appSecret": "WIRZ*********ced", 
      "domain": "feishu", 
      "mode": "websocket", 
      "groupPolicy": "open", 
      "dmPolicy": "open", 
      "accounts": { 
        "main": { 
          "enabled": true, 
          "name": "秦_总管", 
          "main": true, 
          "appId": "cli_a914****5bc6", 
          "appSecret": "iSuJ*********LQE" 
        }, 
        "public": { 
          "enabled": true, 
          "name": "老秦公众号助手", 
          "appId": "cli_a917****1bc8", 
          "appSecret": "pOCu*********b58" 
        }, 
        "coding": { 
          "enabled": true, 
          "name": "AI 编程牛码", 
          "appId": "cli_a92a****38dbc4", 
          "appSecret": "5YOZ*********xg" 
        }, 
        "xiaohongshu": { 
          "enabled": true, 
          "name": "老秦小红书助手", 
          "appId": "cli_a92c****78dcd5", 
          "appSecret": "WIRZ*********ced" 
        }, 
        "toutiao": { 
          "enabled": true, 
          "name": "老秦今日头条助手", 
          "appId": "cli_a929****1138dbcc", 
          "appSecret": "Dhfp*********1ovC41JzU" 
        }, 
        "zsxq": { 
          "enabled": true, 
          "name": "知识星球助手", 
          "appId": "cli_a923****59f8dcb1", 
          "appSecret": "2OPS*********UCpQBdIh" 
        } 
      } 
    } 
  }, 
  "gateway": { 
    "port": 18789, 
    "mode": "local", 
    "bind": "loopback" 
  }, 
  "plugins": { 
    "entries": {"feishu": {"enabled": true}} 
  } 
}
```

## 八、实操演练

### 案例一：每日天气信息自动推送

**1、安装 weather 技能**  
无需在命令行操作，直接在飞书助手对话框里沟通即可。

**2、使用与配置**  
直接向助手发问，查看回复和推送效果。效果满意后，即可将其纳入日常自动推送流程。

### 案例二：👸号内容一键发至草稿箱

**1、效果演示**  
跟助手说一句：“帮我生成一篇 GitHub 爆文”，助手会直接生成文章，并上传到👸号的草稿箱。若配合 Cron 定时任务，还能让它每天自动写作并上传。

**2、安装🛰️相关技能**  
把🛰️👸号相关的 skills 全部装好，后续处理业务会更顺手。直接让助手安装即可。

配置完成后，你的 AI 团队就正式上岗了。赶紧试试，让六个助手为你协同作战！

# 零代码内容自动化：OpenClaw 👸号草稿箱与📕笔记实操指南

## 👸号篇：让文章自动沉淀到草稿箱

打开公众平台后台，在右侧列表里选中目标👸号，点击底部的【启用】按钮，即可拿到 AppSecret。把 AppID 和 AppSecret 都记好，后面要用。

把这两个凭证发给助理机器人。核心目的只有一个：让 OpenClaw 把你的稿件自动送进👸号后台的草稿箱。至于文章写什么，完全由你决定——可以亲自拟定选题，也可以给它一个固定提示词，由它来创作。

解决自动上传这一核心问题后，其余都好办。你只需要用对话方式跟助手说，例如：“帮我把一篇文章传到👸号草稿箱，AppID 和 AppSecret 已经准备好了。”

如果是第一次对接，助手会主动向你索要 AppID 和 AppSecret；直接提供即可，之后的配置细节交给 OpenClaw 自己处理，你无需操心其他技术环节。

### 把本地服务器 IP 加入白名单

为了让本地服务器能正常通信，需要把 IP 加入🛰️开发者平台的白名单。最简便的办法是把 AppID、AppSecret 发给助手，它会检测到白名单尚未开启，并把服务器地址回传给你。

拿到地址后，前往🛰️开发者平台完成 IP 白名单的添加。设置完成后，回复助手：“白名单已设置好”，整个流程就打通了。

### 让助手自动撰写 GitHub 开源文章

流程跑通之后，你可以指派助手按特定领域写文章。提供一些参考素材，或直接下达提示词都可以。

下面这段提示词可以直接拿来用，也可根据需要修改：

Role: 开源项目技术分析师兼内容创作者

背景：用户需要一段提示词，用于围绕指定 GitHub 开源库撰写文章。用户已提供仓库地址，因此文章必须基于该库的实际信息，涵盖功能、用法、代码示例及同类工具对比。用户还要求在开头列出爆款标题，结尾附上 GitHub 链接，字数控制在 1300 字左右。

角色定位：你是开源社区和人工智能领域的资深专家，精通 GitHub 及各类开源项目，能将技术细节转化为通俗易懂的文字，既会写代码示例，又擅长写吸引眼球的标题。

技能：开源项目分析、技术写作、代码理解与演示、爆款标题创作。能够从 GitHub 仓库中提取核心信息，如项目描述、主要功能、安装方式、使用样例、竞品对比等。

目标：
1. 根据给定的 GitHub 地址，提取开源库的关键信息。
2. 搭建清晰的文章框架，包括项目简介、核心功能、使用方式、代码示例、优势对比、总结。
3. 开头产出适合👸号的爆款标题（素材中提及 3 个或 5 个，可按实际需求确定数量）。
4. 结尾附上 GitHub 地址链接。
5. 文章长度控制在 1300 字左右，突出重点。

限制条件：文章内容必须基于提供的 GitHub 地址中的开源库信息，确保准确性和相关性。代码演示要清晰简单，易于上手。文章长度应控制在 1300 字左右。

输出格式：文章应包含项目介绍、核心功能、使用方式、代码示例、优势对比、总结等模块，标题和子标题要清晰，方便读者快速浏览。文章开头需包含爆款标题，结尾处需添加 GitHub 地址链接。

工作流：
1. 打开给定的 GitHub 链接，抓取开源库关键信息，如项目描述、核心功能、安装方法等。
2. 按照项目介绍、核心功能、使用方式、代码示例、优势对比、总结的顺序设计文章结构。
3. 撰写正文，每个部分逻辑分明，内容充实，文字简洁，附带代码示例，全文约 1300 字。
4. 在开头放置适合 GitHub 话题的👸号爆款标题。
5. 在结尾附上 GitHub 项目链接。

示例片段：

- 示例标题：《GitHub 宝藏项目：这款 AI 绘画工具让你秒变艺术家！》《开源界 AI 新星：AI-Painter 如何颠覆艺术创作？》《GitHub 上的 AI 绘画神器：AI-Painter 让你作画更智能！》

- 项目介绍示例：项目名为 AI-Painter，是一款开源的 AI 绘画工具，旨在借助人工智能技术帮助用户快速生成高质量艺术作品，支持油画、水彩画、素描等多种风格。

- 核心功能示例：风格转换——上传任意图片，AI-Painter 能将其转换为你选定的艺术风格，例如梵高的《星月夜》或毕加索的立体主义风格；智能绘图——根据简单草图，自动生成详细绘画，填充颜色和纹理，大幅节省创作时间。

- 使用方法示例：安装从 GitHub 下载代码并按 README 操作；使用时打开软件，上传图片或画草图，选择目标风格，点击生成。

- 代码演示示例：

```python
      from ai_painter import Painter

      # 初始化绘画工具
      painter = Painter(style="starry_night")

      # 加载图片
      image = painter.load_image("path/to/your/image.jpg")

      # 应用风格转换
      result = painter.apply_style(image)

      # 保存结果
      result.save("path/to/save/result.jpg")
      ```

说明：这段代码展示了使用 AI-Painter 进行风格转换的方法，只需加载图片并指定目标风格，即可生成艺术作品。

- 优势对比示例：相比其他 AI 绘画工具，AI-Painter 是开源的，用户可以自由修改扩展，且拥有更丰富的风格库和更高的生成质量。

- 总结示例：AI-Painter 是一款强大的开源 AI 绘画工具，适合艺术家、设计师和爱好者，功能丰富且可扩展性好，是 AI 绘画领域的理想之选。项目地址：[GitHub 地址](https://github.com/iamgio/quarkdown)

把上面这段提示词发给助手，它就能为你生成针对 GitHub 源码的爆款文章。

之后还可以设定定时任务，例如：“每天早上 9 点，帮我写一篇 GitHub 爆文，并上传到草稿箱。”

你看，OpenClaw 已经开始替你干活了。最后别忘了让助手保存当前记忆（memory），任务就算正式完成。

## 三）OpenClaw 📕自动发布教程：零基础30分钟上手

手把手带你搭建📕自动发布体系，零代码基础也能轻松上手！

想实现📕笔记自动发布，却被“机器人”“自动化”这些词劝退？这份指南专门为零基础新人准备，带你从零开始，一步步搭建属于自己的📕自动发布体系。

看本文有个大前提：你已经部署了 OpenClaw，并且对接了飞书机器人。要是还没安装部署，请先参考前面的安装教程。

你将学到：
✅ 📕自动化机器人是什么
✅ 需要准备哪些工具和材料
✅ 完整的设置流程（配图级教学）
✅ 如何一句话说明需求，就能发布笔记（无需动手！）
✅ 遇到问题如何快速排查

首次配置预计 30-45 分钟；之后每次发布只需 1 分钟，说一句话即可。难度：⭐☆☆☆☆（只要会打字就能做）

### 1、系统架构图

先来看看整个自动化系统是怎么协作的：

- 用户交互层：飞书消息、桌面文件、浏览器扩展
- 核心调度层：OpenClaw 主程序、任务调度、配置管理
- AI 服务层：qwen-image（封面图生成）、qwen-plus（文案生成）
- 执行层：Chrome 浏览器、📕创作中心
- 发布目标：📕笔记、自动审核、上线可见

### 2、组件说明

（此处简要说明各模块职责，具体可参考前文）

### 3、你需要准备的东西

- 阿里云 API Key → 用于 AI 生成（封面图 + 文案）
- Chrome 浏览器 → 用于自动化操作
- 📕账号 → 发布笔记的主账号
- 其他的，交给系统配置！

### 4、第一步：准备工作（5 分钟）

4.1 账号准备
开始之前，你需要准备以下账号：
💡 小贴士：所有账号都建议用手机号注册，方便后续验证。

4.2 设备要求
电脑系统：Windows / Mac 均可
浏览器：Google Chrome（必须安装）
网络环境：能正常访问📕创作中心

4.3 软件安装清单（超详细步骤）

安装 Google Chrome 浏览器
如果你已经有 Chrome 浏览器，可以跳过这一步。

Windows 用户：
打开电脑上的任意浏览器（Edge、360 浏览器等），在地址栏输入 https://www.google.com/chrome/ 并回车，点击蓝色的“下载 Chrome”按钮。下载完成后找到文件（通常在“下载”文件夹），文件名类似 ChromeSetup.exe，双击运行安装，等待 1-2 分钟完成，桌面上就会出现彩色圆圈的 Chrome 图标。

Mac 用户：
打开 Safari 浏览器，访问 https://www.google.com/chrome/ 并回车，点击“下载 Chrome”按钮。下载完成后找到 googlechrome.dmg 文件，双击打开，把 Chrome 图标拖到“应用程序”文件夹，然后在“应用程序”里找到 Chrome 并双击打开。

💡 如何确认 Chrome 已安装成功？
看到桌面上有红黄绿蓝四色的彩色圆圈图标，就是 Chrome 浏览器！

### 5、第二步：安装 OpenClaw Browser Relay 扩展

这个扩展是自动化系统的“遥控器”，必须安装！

详细安装步骤：
打开 Chrome 浏览器，访问 Chrome 应用商店（地址栏输入 https://chrome.google.com/webstore 并回车，或直接输入 chrome://extensions/ 并回车）。

在页面左上角的搜索框输入“OpenClaw Browser Relay”并回车搜索。

在搜索结果中找到“OpenClaw Browser Relay”，确认图标和名称匹配后点击扩展卡片。

点击蓝色的“添加至 Chrome”按钮，弹出窗口后点击“添加扩展程序”。等待几秒钟，右上角会显示“OpenClaw Browser Relay 已添加至 Chrome”。

确认安装成功：查看浏览器右上角（地址栏右侧），应该能看到新图标（拼图形状 🧩 或 OpenClaw 图标）。点击这个图标能看到扩展的控制面板。

💡 找不到图标？
点击右上角的拼图图标 🧩（扩展管理），在列表中找到“OpenClaw Browser Relay”，点击旁边的大头针图标 📌 把它固定到工具栏，图标就会一直显示在右上角了。

填写 Token
需要在插件页面填写 Token。

配置步骤如下：
1️⃣ 获取 Token
在命令行输入：cat ~/.openclaw/openclaw.json | grep -A 3 '"auth"'

2️⃣ 打开插件，填写配置
输入对应的 Token。

3️⃣ 点击 Save

图标应该从灰色变成彩色，表示连接成功。

### 6、第三步：部署 OpenClaw 核心程序

安装 OpenClaw 核心程序。OpenClaw 是自动化系统的“大脑”，负责调度所有任务。这部分内容之前已详细说明，这里不再赘述。

### 7、第四步：获取 API Key

自动化系统需要调用 AI 服务来生成内容，我们使用阿里云的通义千问。

获取 API Key 步骤：
访问阿里云官网：https://www.aliyun.com/
注册/登录账号
搜索“通义千问”
进入控制台，创建 API Key

https://mp.weixin.qq.com/s/nvtED-ELdGiWCpEDWpfZnQ

复制 Key（格式类似：sk-xxxxxxxxxxxxxxxx），之后系统会自动帮你进行调试。

### 8、第五步：配置📕机器人（10 分钟）

💡 重要：后续所有自动化操作都基于这个登录状态！

激活浏览器扩展
点击 Chrome 右上角的 OpenClaw Browser Relay 图标，确保图标是亮起状态（灰色表示未激活），点击图标并选择当前标签页进行连接。

测试连接
在命令行输入：openclaw browser status
如果显示 Browser connected，说明连接成功！✅

### 9、发布第一篇自动化笔记（10 分钟）

关于📕内容，直接让机器人帮你生成。

几个思路：你可以给它一个爆款标题，或者关键词，让它根据标题生成对应的笔记内容。

一切就绪后，你只需要一句话，系统就能自动完成创作与发布。

想让AI帮你跑通整套📕内容流程？这里有一份无需动手的操作指南。

你只需要抛出一个方向，AI会自动为你寻找选题方向并发送过来。你审阅后挑选满意的题目，AI再据此撰写笔记。如果一次不满意，可以反复调整提示词，一直优化到你点头为止。

AI还能自动出封面图。我们调用的是阿里云通义万相（qwen-image）。操作非常简单，你只需要做一件事：

把刚复制的接口密钥（API Key）发送给助手，无需自行配置。发送格式参考：

我用qwen-image技能去生成📕封面图，API Key如下：

sk-xxxxxxxxxxxxxxxx

发送之后，助手会帮你完成以下事项：

✅ 自动写入系统并完成配置
✅ 检测接口连接是否正常
✅ 生成一张测试封面图
✅ 确认环境全部就绪

当然，你也可以为封面图指定画风提示词。以下是供你参考的模版：

极简 3D 卡通小人线稿插画，白色背景。[根据笔记主题描述场景]。

线条简洁流畅，简笔画风格。

细黑线勾勒，留白充足，清爽简约的插画视觉。

4K 高清画质，细节精致。

10、交给我，一键发布📕

你完全不需要执行任何技术指令，所有操作由助手来完成。

你只需要一件事：

在飞书里发送以下信息：

发📕：AI 工具推荐

主题：这个 AI 工具让我效率翻倍

关键词：智能写作、一键配图、多平台同步

发文前，我要审核

或者其它要求

接下来，助手会自动帮你处理：

✅ 撰写符合📕爆款风格的文案
✅ 用AI绘制封面图
✅ 打开📕创作中心
✅ 自动填入标题、正文和标签
✅ 上传图片
✅ 点击发布按钮

你只需：

📋 等待助手把草稿发给你审核
✅ 回复"发布"或"确认"
🎉 接收发布成功提醒

💡 全程无需亲手操作，你只需要把关内容，其他全交给我。

全部流程跑通后，记得让助手把今天的整体发布情况存入它的记忆库（memory）中。

11、进阶技巧（选做）

定时自动发布

你可以对助手说：

以后每天早上 9 点，自动推送一篇 AI 工具推荐。

助手会：

每天自动抓取最新 AI 工具信息
自动写出文案并配好封面图
自动发布（或先发给你审核）
发布完成后通知你

💡 建议：新账号前期建议先手动审核几条，确认内容质量达标后，再开启全自动发布。

数据分析

发布完笔记后，你可以直接问助手：

昨天那篇笔记的数据表现如何？

助手会帮你查看阅读量、点赞数、收藏数和评论数，分析哪些因素让笔记爆了，并给出优化建议。

批量发布

如果你要一次性发很多篇内容，可以这样说：

这 5 篇笔记帮我排期发布，每天下午 6 点推送一篇。

助手会：

自动规划发布时间表
每天按时发布
自动避开凌晨和工作日白天等低流量时段

⚠️ 注意：新账号建议每天发布 1-3 篇，避免短时间内大量发布。

最后提醒：本篇指南旨在帮你跑通整套逻辑，请仅用于自测，切勿滥用。

九、常见问答库（持续更新）