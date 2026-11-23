# 0 基础玩转 OpenClaw！从部署到实战，看这篇就够了（保姆级教程）

> 来源：[https://ivsvk92wba4.feishu.cn/docx/KhxIdddY2oiQKWx2H4EcYJa4nGh](https://ivsvk92wba4.feishu.cn/docx/KhxIdddY2oiQKWx2H4EcYJa4nGh)

> 大家好，我是天津老秦， AI副业实战、一人企业玩家， 自由职业者。

最近带了近百人成功部署openclaw，并对接飞书机器人，以及实现多agent配置，希望如下教程能帮助到你。

# 一、关于OpenClaw

## 一）OpenClaw是什么

OpenClaw 是一个自托管的 AI 网关，可以将 WhatsApp、Telegram、Discord、iMessage 飞书等聊天应用与 AI编码助手连接起来。只要在自己电脑上跑个网关，它就成了中间的传话员。

简单来说：OpenClaw 让你拥有一个跑在本地的、能干活儿的 AI 助手，而不是只能在网页上聊天的机器人。它可以帮你操作文件、控制浏览器、发消息、做研究……就像有个数字员工在你电脑里上班。

![](img/52a50d4bb0e34eaa2ff41eb52adc22b9.png)

## 二）OpenClaw 使用场景

![](img/82f2538a74a050bad4c90ca980155780.png)

## 三）OpenClaw 主要优势

+   自托管，数据私有：网关跑自己服务器，聊天记录和 API Key 不外传

+   一次部署，多端调用：配好网关，所有聊天应用都能用同一个 AI

+   轻量易上手：一个进程搞定，没有复杂的微服务架构

+   插件扩展：官方没适配的平台，社区插件补上

+   原生对接AI Agent，不仅是大模型，还支持工具调用、多轮对话、上下文记忆

# 二、准备工作

需要先安装Node.js和Git

## 一） Node.js安装

在Node.js官网下载对应的安装包，如下网址： https://nodejs.org/zh-cn/download 下载完成， 直接安装，在电脑终端。

![](img/688bffb4882893d0bc6b4d93c74fcc22.png)

安装后打开终端（Windows 用 PowerShell / CMD，Mac 用 Terminal） 输入：

```
node -v
```

验证安装是否成功，显示版本号即安装完成。

![](img/d526e94873b466cb5cc9dfa95aee14f4.png)

注意不要安装低版本的。

### 2、mac

使用 Homebrew 安装（推荐开发者）

这是最灵活、最推荐给开发者的方式，可以方便地管理版本和更新。

1.  安装 Homebrew（如果尚未安装）

1.  打开“终端”（Terminal）：

按照如下操作，可以调出终端。

+   按下键盘上的 Command (⌘) + 空格键

+   在弹出的搜索框中输入 终端 或 Terminal

+   看到 终端 出现后，回车打开

![](img/f1504736e6978a661d63d6b118206291.png)

粘贴并执行以下命令

```
/bin/bash -c &quot;$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)&quot;
```

根据提示输入你的电脑密码，等待安装完成。

1.  **安装 Node.js**：在终端中运行安装命令，Homebrew 会自动下载并安装 Node.js 和 npm：

```
brew install node
```

1.  验证安装，检查 Node.js 版本：

```
node -v
```

## 二） Git安装

### 1、windows

打开官网：https://git-scm.com/downloads 选择对应的版本，下载git。

![](img/0fe3f57dc51d8e70cd68599540d6983f.png)

下载完成后，打开安装包， 一路点Next，安装到默认路径即可。

![](img/855a16c10db605d8b2d9e7e51fdb0742.png)

### 2、mac

使用 Homebrew 安装（推荐开发者）

这是最灵活、最推荐给开发者的方式，可以方便地管理版本和更新。

1.  安装 Homebrew（如果尚未安装）

1.  打开“终端”（Terminal）：

按照如下操作，可以调出终端。

+   按下键盘上的 Command (⌘) + 空格键

+   在弹出的搜索框中输入 终端 或 Terminal

+   看到 终端 出现后，回车打开

![](img/1c9b10bbc800509f0c13882d17fe4e5a.png)

粘贴并执行以下命令

```
/bin/bash -c &quot;$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)&quot;
```

根据提示输入你的电脑密码，等待安装完成。

1.  **安装 Git**

在终端中执行：

```
brew install git
```

1.  **验证安装**

执行 git --version，如果显示版本号（如 git version 2.42.0），说明安装成功。

## 三）Visual Studio 安装（mac无需安装）

下载地址：https://visualstudio.microsoft.com/zh-hans/

![](img/8f579117aeaaec8289c205d9baf2237d.png)

![](img/b8f9095e5ff9e295a35474d351b89f2d.png)

安装成功后，验证安装结果

+   以管理员身份打开 PowerShell

+   右键点击 Windows 图标，选择“Windows PowerShell（管理员）”

![](img/ea3affd12ad001490d1444aad3f355ce.png)

![](img/10ee9e536ec064a0fa11f1506ef0f706.png)

依次运行如下命令：

```
node -v 
```

```
npm -v 
```

```
git -v
```

![](img/8384f2c08942f643199814aa11e98e6d.png)

如果是mac，按照如下操作，可以调出终端

1.  按下键盘上的 Command (⌘) + 空格键

1.  在弹出的搜索框中输入 终端 或 Terminal

1.  看到 终端 出现后，回车打开

![](img/0a89d002ac0dc3f3db591851231fcae9.png)

# 三、安装openclaw

在刚刚打开的 PowerShell 窗口，执行如下命令，用来安装openclaw：（windows和mac都输入如下命令）

```

npm install -g openclaw@latest
```

![](img/46ad837ad08644ae57c3a13bc3416657.png)

出现如上提示，说明安装成功， 可以验证是否安装，输入如下命令：

```
openclaw --version
```

![](img/7cafc63af122ead2def903b2941c69e8.png)

当然还可以使用官方一键脚本安装。

Windows系统

```
# 1. 以管理员身份打开PowerShell
# 2. 执行安装命令
iwr -useb https://openclaw.ai/install.ps1 | iex

# 或使用备用地址
iwr -useb https://clawd.bot/install.ps1 | iex
```

macOS/Linux系统

```
# 执行安装命令
curl -fsSL https://openclaw.ai/install.sh | bash

# 或使用备用地址
curl -fsSL https://clawd.bot/install.sh | bash
```

##

# 四、openclaw配置

## 一）基本配置（初始化）

在命令行窗口执行：

```
openclaw onboard
```

执行后，进行交互式配置，显示如下图，是一些警告提示， 直接点击【yes】

![](img/f5d53a95505e6efc711a2f6702c937a0.png)

选择“**QuickStart**”，并回车

![](img/fa28c3d176247dd81c20fa87483068f5.png)

接下来让你选择API，如下图：

![](img/89d455afe6e61f2afa323a7350b73055.png)

这块注意，我强调一下， 如果你有哪个平台的key，就可以选对应的模型。

如果之前都没接触过，可以跟老秦做相同的实操步骤（如下）。

我是购买阿里云的 Coding Plan Pro，所以我选择按照如下配置，没买不要紧，跟着我做即可，配置完下面内容再去买也来得及。

安装结束后会自动出现提示信息，请根据提示信息完成 OpenClaw 配置，参考配置如下：

![](img/943fab0a9c07cbd510d38465368a6d38.png)

![](img/c8b20de45df2bb3aba5efadb34d4ec97.png)

![](img/148710b5f75c86f3655d1753b61d1ead.png)

![](img/af94370c2868dff9db59f6618d52252b.png)

![](img/7fa56c5980dfcf3f94f7f8fd05414180.png)

![](img/ce2de91e67d21894858acb1c36175ea2.png)

## 二）购买阿里云**Coding Plan API**

访问地址：https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

支付宝扫码登录，输入手机号，验证码，如果是首次登录，有可能会有如下提示。

![](img/38492178496afc264eabb7e6636c8663.png)

别慌，去认证一下即可，就是支付宝扫码认证。

认证成功继续打开如上链接的地址， 这次页面显示如下图， 选择“立即购买”

![](img/f9e794cb9eb00bf523764b1c02721550.png)

如下两个套餐，按需购买，看自己的需求量，首月都挺便宜的。

![](img/4287dc8069fc39d7df3156ade36ad2d9.png)

如下是套餐详情，老秦选择是Pro，看量；如果你刚刚摸索，可以选择Lite套餐， 反正后面可以升级。

![](img/e89ba704dfe70244d14fc53c5a291eb4.png)

购买后，再次刷新如下页面

https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

可以看到套餐专属API Key ，把它复制下来，后面会用到。

![](img/c2f2e8e60edffcb70e96f891e0f46196.png)

## 三）配置Coding Plan的URL和模型

1.  打开刚才的终端命令行。

1.  运行以下命令打开 Web UI

```
openclaw dashboard
```

会显示如下地址，复制到浏览器打开

![](img/32778731a3a3e699cb0d12d83e7877bf.png)

输入如下命令，打开网关：（注意，网关打开不要关闭，否则无法访问页面啦）

```
openclaw gateway
```

把刚才复制的链接，复制在浏览器中，打开。

![](img/f19fae2680d58ebd0b5937b7d560dbbb.png)

**然后在Web UI的左侧**菜单栏中选择Config > Raw。

![](img/ee32f9f79cc851cdb2a90b12b76c4750.png)

1.  修改配置文件。

**如**下是完整配置文件示例（注：请将 YOUR_API_KEY 替换为您的 Coding Plan API key。）。

也就是说改个key后，直接复制到对应位置即可。

```
{
  &quot;models&quot;: {
    &quot;mode&quot;: &quot;merge&quot;,
    &quot;providers&quot;: {
      &quot;bailian&quot;: {
        &quot;baseUrl&quot;: &quot;https://coding.dashscope.aliyuncs.com/v1&quot;,
        &quot;apiKey&quot;: &quot;YOUR_API_KEY&quot;,
        &quot;api&quot;: &quot;openai-completions&quot;,
        &quot;models&quot;: [
          {
            &quot;id&quot;: &quot;qwen3.5-plus&quot;,
            &quot;name&quot;: &quot;qwen3.5-plus&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;, &quot;image&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 1000000,
            &quot;maxTokens&quot;: 65536
          },
          {
            &quot;id&quot;: &quot;qwen3-max-2026-01-23&quot;,
            &quot;name&quot;: &quot;qwen3-max-2026-01-23&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 262144,
            &quot;maxTokens&quot;: 65536
          },
          {
            &quot;id&quot;: &quot;qwen3-coder-next&quot;,
            &quot;name&quot;: &quot;qwen3-coder-next&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 262144,
            &quot;maxTokens&quot;: 65536
          },
          {
            &quot;id&quot;: &quot;qwen3-coder-plus&quot;,
            &quot;name&quot;: &quot;qwen3-coder-plus&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 1000000,
            &quot;maxTokens&quot;: 65536
          },
          {
            &quot;id&quot;: &quot;MiniMax-M2.5&quot;,
            &quot;name&quot;: &quot;MiniMax-M2.5&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 204800,
            &quot;maxTokens&quot;: 131072
          },
          {
            &quot;id&quot;: &quot;glm-5&quot;,
            &quot;name&quot;: &quot;glm-5&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 202752,
            &quot;maxTokens&quot;: 16384
          },
          {
            &quot;id&quot;: &quot;glm-4.7&quot;,
            &quot;name&quot;: &quot;glm-4.7&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 202752,
            &quot;maxTokens&quot;: 16384
          },
          {
            &quot;id&quot;: &quot;kimi-k2.5&quot;,
            &quot;name&quot;: &quot;kimi-k2.5&quot;,
            &quot;reasoning&quot;: false,
            &quot;input&quot;: [&quot;text&quot;, &quot;image&quot;],
            &quot;cost&quot;: { &quot;input&quot;: 0, &quot;output&quot;: 0, &quot;cacheRead&quot;: 0, &quot;cacheWrite&quot;: 0 },
            &quot;contextWindow&quot;: 262144,
            &quot;maxTokens&quot;: 32768
          }
        ]
      }
    }
  },
  &quot;agents&quot;: {
    &quot;defaults&quot;: {
      &quot;model&quot;: {
        &quot;primary&quot;: &quot;bailian/qwen3.5-plus&quot;
      },
      &quot;models&quot;: {
        &quot;bailian/qwen3.5-plus&quot;: {},
        &quot;bailian/qwen3-max-2026-01-23&quot;: {},
        &quot;bailian/qwen3-coder-next&quot;: {},
        &quot;bailian/qwen3-coder-plus&quot;: {},
        &quot;bailian/MiniMax-M2.5&quot;: {},
        &quot;bailian/glm-5&quot;: {},
        &quot;bailian/glm-4.7&quot;: {},
        &quot;bailian/kimi-k2.5&quot;: {}
      }
    }
  },
  &quot;gateway&quot;: {
    &quot;mode&quot;: &quot;local&quot;
  }
}
```

1.  保存配置。

**如果在W**eb UI中修改，**先单击右上角** Save 保存，然后单击 Update来使配置生效。

![](img/f589f83d900f6a8fe59cedc247725866.png)

点击后，配置完成。

## 四）开始对话

完成配置后，还是打开刚才的“小龙虾”页面，刷新一下。

![](img/04de537d3c4011277a89f935530f98f4.png)

选择【聊天】

![](img/a87285f260988bba0b83d11b1c0e1993.png)

可以和它进行对话啦。

![](img/462ee1235c12f88c8019e7b98bc7fccf.png)

**部署缺点：** 每次重启需手动打开 PowerShell 并输入 openclaw gateway run 命令，否则无法访问控制台网页。

# 五、接入飞书机器人

## 一）登录飞书开发者平台

1.  [访问飞书开放平台：在浏览器中](https://open.feishu.cn/)打开 open.feishu.cn ,登录后，选择【开发者后台】

![](img/e4facb3a79fb3a47204b131e71deb92d.png)

## 二）创建应用

1.  点击「创建应用」，选择「企业自建应用」 。

![](img/04580622b80179f7883120b6ec236fb5.png)

1.  给你的应用起个名字（比如“我的AI助手”），上传个图标，然后点击创建 。

应用名称和应用描述都可自定义随意填写。

![](img/c6a2b9693280d6be81387de2d10b7e41.png)

1.

1.  添加机器人

## 三）应用添加机器人配置

1.  找到应用能力，选择「添加应用能力」

![](img/3ba8b260389f83493bdd0067c45195d2.png)

找到右边对应的“机器人”，点击「添加」

![](img/b050aad2e7aeaf8ef0dfb0798982fe86.png)

## 四）获取核心凭证（**App ID****和****App Secret**）

1.  在应用详情页，点击左侧菜单的 “凭证与基础信息” 。

1.  在这里，**你就能看到 ****App ID**** 和 ****App Secret** 了。把这两个字符串复制下来，后面配置要用 。

![](img/13bef241afe06e49eb676bac633db4bc.png)

##

## 五）配置权限

提供2种配置权限方法， 都在同一地方。

### 方法一

选择「权限管理」

![](img/ad559c80938fa3bc1f4729bf6cca6b93.png)

选择「批量导入/导出权限」

![](img/c43154da73e3568c5f6446712804010b.png)

我整理了大部分权限，内容参考如下：

```
{
  &quot;scopes&quot;: {
    &quot;tenant&quot;: [
      &quot;acs:access_record:readonly&quot;,
      &quot;acs:access_record:write&quot;,
      &quot;acs:device:write&quot;,
      &quot;acs:devices:readonly&quot;,
      &quot;acs:users&quot;,
      &quot;admin:admin_dept_stat:readonly&quot;,
      &quot;admin:admin_user_stat:readonly&quot;,
      &quot;admin:app.admin:check&quot;,
      &quot;admin:app.admin:readonly&quot;,
      &quot;admin:app.admin_id:readonly&quot;,
      &quot;admin:app.category:update&quot;,
      &quot;admin:app.enable:write&quot;,
      &quot;admin:app.info:readonly&quot;,
      &quot;admin:app.user_usable:readonly&quot;,
      &quot;admin:app.visibility&quot;,
      &quot;admin:badge&quot;,
      &quot;admin:badge.grant&quot;,
      &quot;admin:ent_email_password&quot;,
      &quot;aily:data_asset:read&quot;,
      &quot;aily:data_asset:upload_file&quot;,
      &quot;aily:data_asset:write&quot;,
      &quot;aily:file:read&quot;,
      &quot;aily:file:write&quot;,
      &quot;aily:knowledge:ask&quot;,
      &quot;aily:knowledge:read&quot;,
      &quot;aily:knowledge:write&quot;,
      &quot;aily:message:read&quot;,
      &quot;aily:message:write&quot;,
      &quot;aily:run:read&quot;,
      &quot;aily:run:write&quot;,
      &quot;aily:session:read&quot;,
      &quot;aily:session:write&quot;,
      &quot;aily:skill:read&quot;,
      &quot;aily:skill:write&quot;,
      &quot;app_engine:application.environment_variable:read&quot;,
      &quot;app_engine:application.event:read&quot;,
      &quot;app_engine:application.function:write&quot;,
      &quot;app_engine:application.log:read&quot;,
      &quot;app_engine:application.metric:read&quot;,
      &quot;app_engine:approval:read&quot;,
      &quot;app_engine:approval:write&quot;,
      &quot;app_engine:attachment:read&quot;,
      &quot;app_engine:attachment:write&quot;,
      &quot;app_engine:data.record.change:read&quot;,
      &quot;app_engine:dataset.meta:read&quot;,
      &quot;app_engine:dataset.record:read&quot;,
      &quot;app_engine:flow:write&quot;,
      &quot;app_engine:global_option:read&quot;,
      &quot;app_engine:object.meta:read&quot;,
      &quot;app_engine:object.record:read&quot;,
      &quot;app_engine:object.record:write&quot;,
      &quot;app_engine:record_permission.member:write&quot;,
      &quot;app_engine:role.member:write&quot;,
      &quot;app_engine:role:read&quot;,
      &quot;application:application&quot;,
      &quot;application:application.app_message_stats.overview:readonly&quot;,
      &quot;application:application.app_package&quot;,
      &quot;application:application.app_usage_stats.overview:readonly&quot;,
      &quot;application:application.app_version&quot;,
      &quot;application:application.app_version:readonly&quot;,
      &quot;application:application.bot.operator_name:readonly&quot;,
      &quot;application:application.collaborators:write&quot;,
      &quot;application:application.contacts_range:write&quot;,
      &quot;application:application.feedback.feedback_info&quot;,
      &quot;application:application:self_manage&quot;,
      &quot;application:bot.menu:readonly&quot;,
      &quot;application:bot.menu:write&quot;,
      &quot;approval:approval&quot;,
      &quot;approval:approval.list:readonly&quot;,
      &quot;approval:approval:readonly&quot;,
      &quot;approval:definition&quot;,
      &quot;approval:external_approval&quot;,
      &quot;approval:external_instance&quot;,
      &quot;approval:instance&quot;,
      &quot;approval:instance.comment&quot;,
      &quot;approval:task&quot;,
      &quot;attendance:overtime_approval:write&quot;,
      &quot;attendance:rule&quot;,
      &quot;attendance:rule:readonly&quot;,
      &quot;attendance:task&quot;,
      &quot;attendance:task:readonly&quot;,
      &quot;attendance_machine:check_in_record:write&quot;,
      &quot;attendance_machine:device:write&quot;,
      &quot;attendance_machine:users&quot;,
      &quot;baike:entity&quot;,
      &quot;baike:entity:exempt_delete&quot;,
      &quot;baike:entity:exempt_review&quot;,
      &quot;baike:entity:readonly&quot;,
      &quot;base:app:copy&quot;,
      &quot;base:app:create&quot;,
      &quot;base:app:read&quot;,
      &quot;base:app:update&quot;,
      &quot;base:collaborator:create&quot;,
      &quot;base:collaborator:delete&quot;,
      &quot;base:collaborator:read&quot;,
      &quot;base:dashboard:copy&quot;,
      &quot;base:dashboard:read&quot;,
      &quot;base:field:create&quot;,
      &quot;base:field:delete&quot;,
      &quot;base:field:read&quot;,
      &quot;base:field:update&quot;,
      &quot;base:form:read&quot;,
      &quot;base:form:update&quot;,
      &quot;base:record:create&quot;,
      &quot;base:record:delete&quot;,
      &quot;base:record:read&quot;,
      &quot;base:record:retrieve&quot;,
      &quot;base:record:update&quot;,
      &quot;base:role:create&quot;,
      &quot;base:role:delete&quot;,
      &quot;base:role:read&quot;,
      &quot;base:role:update&quot;,
      &quot;base:table:create&quot;,
      &quot;base:table:delete&quot;,
      &quot;base:table:read&quot;,
      &quot;base:table:update&quot;,
      &quot;base:view:read&quot;,
      &quot;base:view:write_only&quot;,
      &quot;bitable:app&quot;,
      &quot;bitable:app:readonly&quot;,
      &quot;block:entity&quot;,
      &quot;block:message&quot;,
      &quot;board:whiteboard:node:create&quot;,
      &quot;board:whiteboard:node:delete&quot;,
      &quot;board:whiteboard:node:read&quot;,
      &quot;board:whiteboard:node:update&quot;,
      &quot;calendar:calendar&quot;,
      &quot;calendar:calendar.acl:create&quot;,
      &quot;calendar:calendar.acl:delete&quot;,
      &quot;calendar:calendar.acl:read&quot;,
      &quot;calendar:calendar.event:create&quot;,
      &quot;calendar:calendar.event:delete&quot;,
      &quot;calendar:calendar.event:read&quot;,
      &quot;calendar:calendar.event:reply&quot;,
      &quot;calendar:calendar.event:update&quot;,
      &quot;calendar:calendar.free_busy:read&quot;,
      &quot;calendar:calendar:create&quot;,
      &quot;calendar:calendar:delete&quot;,
      &quot;calendar:calendar:read&quot;,
      &quot;calendar:calendar:readonly&quot;,
      &quot;calendar:calendar:subscribe&quot;,
      &quot;calendar:calendar:update&quot;,
      &quot;calendar:exchange.bindings:create&quot;,
      &quot;calendar:exchange.bindings:delete&quot;,
      &quot;calendar:exchange.bindings:read&quot;,
      &quot;calendar:room&quot;,
      &quot;calendar:room:readonly&quot;,
      &quot;calendar:settings.caldav:create&quot;,
      &quot;calendar:settings.workhour:read&quot;,
      &quot;calendar:time_off:create&quot;,
      &quot;calendar:time_off:delete&quot;,
      &quot;calendar:timeoff&quot;,
      &quot;cardkit:card:read&quot;,
      &quot;cardkit:card:write&quot;,
      &quot;cardkit:template:read&quot;,
      &quot;collab_plugins:collab_plugins&quot;,
      &quot;collab_plugins:collab_plugins.relation.change:read&quot;,
      &quot;contact:contact&quot;,
      &quot;contact:contact.base:readonly&quot;,
      &quot;contact:contact:update_department_id&quot;,
      &quot;contact:contact:update_user_id&quot;,
      &quot;contact:department.base:readonly&quot;,
      &quot;contact:department.hrbp:readonly&quot;,
      &quot;contact:department.organize:readonly&quot;,
      &quot;contact:functional_role&quot;,
      &quot;contact:functional_role:readonly&quot;,
      &quot;contact:group&quot;,
      &quot;contact:group:readonly&quot;,
      &quot;contact:job_family&quot;,
      &quot;contact:job_family:readonly&quot;,
      &quot;contact:job_level&quot;,
      &quot;contact:job_level:readonly&quot;,
      &quot;contact:job_title:readonly&quot;,
      &quot;contact:role:readonly&quot;,
      &quot;contact:unit&quot;,
      &quot;contact:unit:readonly&quot;,
      &quot;contact:user.assign_info:read&quot;,
      &quot;contact:user.base:readonly&quot;,
      &quot;contact:user.department:readonly&quot;,
      &quot;contact:user.dotted_line_leader_info.read&quot;,
      &quot;contact:user.email:readonly&quot;,
      &quot;contact:user.employee:readonly&quot;,
      &quot;contact:user.employee_id:readonly&quot;,
      &quot;contact:user.employee_number:read&quot;,
      &quot;contact:user.gender:readonly&quot;,
      &quot;contact:user.id:readonly&quot;,
      &quot;contact:user.job_family:readonly&quot;,
      &quot;contact:user.job_level:readonly&quot;,
      &quot;contact:user.phone:readonly&quot;,
      &quot;contact:user.subscription_ids:write&quot;,
      &quot;contact:user.user_geo&quot;,
      &quot;contact:work_city:readonly&quot;,
      &quot;corehr:additional_job.compensation_type:read&quot;,
      &quot;corehr:additional_job.compensation_type:write&quot;,
      &quot;corehr:additional_job.job:read&quot;,
      &quot;corehr:additional_job.job:write&quot;,
      &quot;corehr:additional_job.job_level:read&quot;,
      &quot;corehr:additional_job.job_level:write&quot;,
      &quot;corehr:additional_job.position:read&quot;,
      &quot;corehr:additional_job.position:write&quot;,
      &quot;corehr:additional_job.service_company:read&quot;,
      &quot;corehr:additional_job.service_company:write&quot;,
      &quot;corehr:additional_job.work_shift:read&quot;,
      &quot;corehr:additional_job.work_shift:write&quot;,
      &quot;corehr:additional_job:read&quot;,
      &quot;corehr:additional_job:write&quot;,
      &quot;corehr:approval_groups.orgdraft_department_change:read&quot;,
      &quot;corehr:approval_groups.orgdraft_job_change:read&quot;,
      &quot;corehr:approval_groups.orgdraft_position_change:read&quot;,
      &quot;corehr:approval_groups:read&quot;,
      &quot;corehr:authorization.bp:read&quot;,
      &quot;corehr:authorization:read&quot;,
      &quot;corehr:authorization:write&quot;,
      &quot;corehr:bp.get_by_department:read&quot;,
      &quot;corehr:bp.list:read&quot;,
      &quot;corehr:common_data.basic_data:read&quot;,
      &quot;corehr:common_data.id.convert:read&quot;,
      &quot;corehr:common_data.meta_data:read&quot;,
      &quot;corehr:common_data.meta_data:write&quot;,
      &quot;corehr:common_data.preset_data:read&quot;,
      &quot;corehr:common_data.preset_data:write&quot;,
      &quot;corehr:company:read&quot;,
      &quot;corehr:company:write&quot;,
      &quot;corehr:compensation.insurance:read&quot;,
      &quot;corehr:compensation.lump_sum_payment:read&quot;,
      &quot;corehr:compensation.lump_sum_payment:write&quot;,
      &quot;corehr:compensation.recurring_payment:delete&quot;,
      &quot;corehr:compensation.recurring_payment:read&quot;,
      &quot;corehr:compensation.recurring_payment:update&quot;,
      &quot;corehr:compensation.recurring_payment:write&quot;,
      &quot;corehr:compensation.social_adjust_record:read&quot;,
      &quot;corehr:compensation.social_archive:read&quot;,
      &quot;corehr:compensation.social_plan:read&quot;,
      &quot;corehr:compensation_archive:write&quot;,
      &quot;corehr:compensation_archive_detail.change_description:read&quot;,
      &quot;corehr:compensation_archive_detail.indicators:read&quot;,
      &quot;corehr:compensation_archive_detail.items:read&quot;,
      &quot;corehr:compensation_archive_detail.plan:read&quot;,
      &quot;corehr:compensation_archive_detail.salary_level:read&quot;,
      &quot;corehr:compensation_archive_detail:read&quot;,
      &quot;corehr:compensation_change_reason:read&quot;,
      &quot;corehr:compensation_indicator:read&quot;,
      &quot;corehr:compensation_item:read&quot;,
      &quot;corehr:compensation_item_category:read&quot;,
      &quot;corehr:compensation_plan:read&quot;,
      &quot;corehr:compensation_plan_detail.indicators:read&quot;,
      &quot;corehr:compensation_plan_detail.items:read&quot;,
      &quot;corehr:compensation_standards:read&quot;,
      &quot;corehr:contract.company:read&quot;,
      &quot;corehr:contract.company:write&quot;,
      &quot;corehr:contract.period:read&quot;,
      &quot;corehr:contract.period:write&quot;,
      &quot;corehr:contract:create&quot;,
      &quot;corehr:contract:read&quot;,
      &quot;corehr:contract:write&quot;,
      &quot;corehr:corehr&quot;,
      &quot;corehr:corehr:readonly&quot;,
      &quot;corehr:cost_allocation:read&quot;,
      &quot;corehr:cost_allocation:write&quot;,
      &quot;corehr:cost_center:read&quot;,
      &quot;corehr:cost_center:write&quot;,
      &quot;corehr:custom_org:read&quot;,
      &quot;corehr:custom_org:write&quot;,
      &quot;corehr:default_cost_center:read&quot;,
      &quot;corehr:default_cost_center:write&quot;,
      &quot;corehr:department.cost_center_id:read&quot;,
      &quot;corehr:department.custom_fields:read&quot;,
      &quot;corehr:department.manager.search:read&quot;,
      &quot;corehr:department.manager:read&quot;,
      &quot;corehr:department.operation_log:read&quot;,
      &quot;corehr:department.organize.search:read&quot;,
      &quot;corehr:department.organize:read&quot;,
      &quot;corehr:department:read&quot;,
      &quot;corehr:department:write&quot;,
      &quot;corehr:draft:read&quot;,
      &quot;corehr:employee.add:write&quot;,
      &quot;corehr:employee.all_bp:read&quot;,
      &quot;corehr:employee.bp:read&quot;,
      &quot;corehr:employee.event:read&quot;,
      &quot;corehr:employee.job_data:read&quot;,
      &quot;corehr:employee.update:write&quot;,
      &quot;corehr:employee:read&quot;,
      &quot;corehr:employee:write&quot;,
      &quot;corehr:employees.international_assignment:read&quot;,
      &quot;corehr:employees.international_assignment:write&quot;,
      &quot;corehr:employment.archive_cpst_plan:read&quot;,
      &quot;corehr:employment.assignment:read&quot;,
      &quot;corehr:employment.assignment_pay_group:read&quot;,
      &quot;corehr:employment.compensation_type:read&quot;,
      &quot;corehr:employment.compensation_type:write&quot;,
      &quot;corehr:employment.contract_type:read&quot;,
      &quot;corehr:employment.cost_center:read&quot;,
      &quot;corehr:employment.custom_field:read&quot;,
      &quot;corehr:employment.custom_org:read&quot;,
      &quot;corehr:employment.custom_org:write&quot;,
      &quot;corehr:employment.custom_org_field:read&quot;,
      &quot;corehr:employment.custom_org_field:write&quot;,
      &quot;corehr:employment.has_offer_salary:read&quot;,
      &quot;corehr:employment.international_assignment.bt:read&quot;,
      &quot;corehr:employment.international_assignment.compensation_type:read&quot;,
      &quot;corehr:employment.international_assignment.compensation_type:write&quot;,
      &quot;corehr:employment.international_assignment.custom_field.apaas_id__c:read&quot;,
      &quot;corehr:employment.international_assignment.custom_field:read&quot;,
      &quot;corehr:employment.international_assignment.custom_field:write&quot;,
      &quot;corehr:employment.international_assignment.job:read&quot;,
      &quot;corehr:employment.international_assignment.job:write&quot;,
      &quot;corehr:employment.international_assignment.job_family:read&quot;,
      &quot;corehr:employment.international_assignment.job_family:write&quot;,
      &quot;corehr:employment.international_assignment.job_grade:read&quot;,
      &quot;corehr:employment.international_assignment.job_grade:write&quot;,
      &quot;corehr:employment.international_assignment.job_level:read&quot;,
      &quot;corehr:employment.international_assignment.job_level:write&quot;,
      &quot;corehr:employment.international_assignment.position:read&quot;,
      &quot;corehr:employment.international_assignment.position:write&quot;,
      &quot;corehr:employment.international_assignment.service_company:read&quot;,
      &quot;corehr:employment.international_assignment.service_company:write&quot;,
      &quot;corehr:employment.international_assignment.weekly_working_hours:read&quot;,
      &quot;corehr:employment.international_assignment.weekly_working_hours:write&quot;,
      &quot;corehr:employment.international_assignment.work_calendar:read&quot;,
      &quot;corehr:employment.international_assignment.work_calendar:write&quot;,
      &quot;corehr:employment.international_assignment.work_location:read&quot;,
      &quot;corehr:employment.international_assignment.work_location:write&quot;,
      &quot;corehr:employment.international_assignment.work_shift:read&quot;,
      &quot;corehr:employment.international_assignment.work_shift:write&quot;,
      &quot;corehr:employment.international_assignment.working_hours_type:read&quot;,
      &quot;corehr:employment.international_assignment.working_hours_type:write&quot;,
      &quot;corehr:employment.job:read&quot;,
      &quot;corehr:employment.job_grade:read&quot;,
      &quot;corehr:employment.job_grade:write&quot;,
      &quot;corehr:employment.job_level:read&quot;,
      &quot;corehr:employment.job_level:write&quot;,
      &quot;corehr:employment.non_compete_covenant:read&quot;,
      &quot;corehr:employment.non_compete_covenant:write&quot;,
      &quot;corehr:employment.offboarding_reason.search:read&quot;,
      &quot;corehr:employment.offboarding_reason:read&quot;,
      &quot;corehr:employment.pathway:read&quot;,
      &quot;corehr:employment.pathway:write&quot;,
      &quot;corehr:employment.pay_group:read&quot;,
      &quot;corehr:employment.position:read&quot;,
      &quot;corehr:employment.position:write&quot;,
      &quot;corehr:employment.recruitment_project_id:read&quot;,
      &quot;corehr:employment:read&quot;,
      &quot;corehr:employment:write&quot;,
      &quot;corehr:file:download&quot;,
      &quot;corehr:file:write&quot;,
      &quot;corehr:flow.definition:read&quot;,
      &quot;corehr:international_assignment:read&quot;,
      &quot;corehr:international_assignment:write&quot;,
      &quot;corehr:job.job_level:read&quot;,
      &quot;corehr:job.only:read&quot;,
      &quot;corehr:job:read&quot;,
      &quot;corehr:job:write&quot;,
      &quot;corehr:job_change.company:read&quot;,
      &quot;corehr:job_change.company:write&quot;,
      &quot;corehr:job_change.compensation_type:read&quot;,
      &quot;corehr:job_change.compensation_type:write&quot;,
      &quot;corehr:job_change.contract_end_date:read&quot;,
      &quot;corehr:job_change.contract_end_date:write&quot;,
      &quot;corehr:job_change.contract_number:read&quot;,
      &quot;corehr:job_change.contract_number:write&quot;,
      &quot;corehr:job_change.contract_start_date:read&quot;,
      &quot;corehr:job_change.contract_start_date:write&quot;,
      &quot;corehr:job_change.contract_type:read&quot;,
      &quot;corehr:job_change.contract_type:write&quot;,
      &quot;corehr:job_change.cost_center:read&quot;,
      &quot;corehr:job_change.cost_center:write&quot;,
      &quot;corehr:job_change.department:read&quot;,
      &quot;corehr:job_change.department:write&quot;,
      &quot;corehr:job_change.direct_manager:write&quot;,
      &quot;corehr:job_change.dotted_manager:write&quot;,
      &quot;corehr:job_change.duration_type:read&quot;,
      &quot;corehr:job_change.duration_type:write&quot;,
      &quot;corehr:job_change.employee_subtype:read&quot;,
      &quot;corehr:job_change.employment_custom_field:read&quot;,
      &quot;corehr:job_change.is_adjust_salary:read&quot;,
      &quot;corehr:job_change.job:read&quot;,
      &quot;corehr:job_change.job:write&quot;,
      &quot;corehr:job_change.job_family:read&quot;,
      &quot;corehr:job_change.job_family:write&quot;,
      &quot;corehr:job_change.job_grade:read&quot;,
      &quot;corehr:job_change.job_grade:write&quot;,
      &quot;corehr:job_change.job_level:read&quot;,
      &quot;corehr:job_change.job_level:write&quot;,
      &quot;corehr:job_change.pathway:read&quot;,
      &quot;corehr:job_change.pathway:write&quot;,
      &quot;corehr:job_change.probation_end_date:write&quot;,
      &quot;corehr:job_change.probation_exist:read&quot;,
      &quot;corehr:job_change.probation_exist:write&quot;,
      &quot;corehr:job_change.remark:read&quot;,
      &quot;corehr:job_change.remark:write&quot;,
      &quot;corehr:job_change.service_company:read&quot;,
      &quot;corehr:job_change.service_company:write&quot;,
      &quot;corehr:job_change.signing_type:write&quot;,
      &quot;corehr:job_change.social_security_city:read&quot;,
      &quot;corehr:job_change.social_security_city:write&quot;,
      &quot;corehr:job_change.status_update_event:read&quot;,
      &quot;corehr:job_change.update_event_v2:read&quot;,
      &quot;corehr:job_change.weekly_working_hours:write&quot;,
      &quot;corehr:job_change.work_location:write&quot;,
      &quot;corehr:job_change.work_shift:read&quot;,
      &quot;corehr:job_change.work_shift:write&quot;,
      &quot;corehr:job_change.workforce_type:read&quot;,
      &quot;corehr:job_change.workforce_type:write&quot;,
      &quot;corehr:job_change.working_calendar:read&quot;,
      &quot;corehr:job_change.working_calendar:write&quot;,
      &quot;corehr:job_change.working_hours_type:write&quot;,
      &quot;corehr:job_change:create&quot;,
      &quot;corehr:job_change:read&quot;,
      &quot;corehr:job_change:write&quot;,
      &quot;corehr:job_data.assignment_start_reason:read&quot;,
      &quot;corehr:job_data.compensation_type:read&quot;,
      &quot;corehr:job_data.job_data_reason:read&quot;,
      &quot;corehr:job_data.service_company:read&quot;,
      &quot;corehr:job_data.work_shift:read&quot;,
      &quot;corehr:job_data:read&quot;,
      &quot;corehr:job_data:readonly&quot;,
      &quot;corehr:job_data:write&quot;,
      &quot;corehr:job_family:read&quot;,
      &quot;corehr:job_family:write&quot;,
      &quot;corehr:job_grade:read&quot;,
      &quot;corehr:job_grade:write&quot;,
      &quot;corehr:job_level&quot;,
      &quot;corehr:job_level:read&quot;,
      &quot;corehr:job_level:readonly&quot;,
      &quot;corehr:job_level:write&quot;,
      &quot;corehr:leave:read&quot;,
      &quot;corehr:leave_grant:read&quot;,
      &quot;corehr:leave_grant:write&quot;,
      &quot;corehr:leave_granting_record:write&quot;,
      &quot;corehr:leave_record:read&quot;,
      &quot;corehr:leaves:read&quot;,
      &quot;corehr:locations:read&quot;,
      &quot;corehr:locations:write&quot;,
      &quot;corehr:offboarding.block_list:read&quot;,
      &quot;corehr:offboarding.block_list:write&quot;,
      &quot;corehr:offboarding.checklist_status_message:read&quot;,
      &quot;corehr:offboarding.custom_field:read&quot;,
      &quot;corehr:offboarding.last_attendance_date:read&quot;,
      &quot;corehr:offboarding.noncompete_agreement:read&quot;,
      &quot;corehr:offboarding.retain_account:read&quot;,
      &quot;corehr:offboarding.retain_account:write&quot;,
      &quot;corehr:offboarding.revoke:write&quot;,
      &quot;corehr:offboarding.signature:read&quot;,
      &quot;corehr:offboarding.social_insurance:read&quot;,
      &quot;corehr:offboarding.status_message_v2:read&quot;,
      &quot;corehr:offboarding.submit:write&quot;,
      &quot;corehr:offboarding.update:write&quot;,
      &quot;corehr:offboarding.update_field_message:read&quot;,
      &quot;corehr:offboarding:read&quot;,
      &quot;corehr:offboarding:write&quot;,
      &quot;corehr:orgrole_info:read&quot;,
      &quot;corehr:out:write&quot;,
      &quot;corehr:pathway:read&quot;,
      &quot;corehr:pathway:write&quot;,
      &quot;corehr:person.additional_nationalities:read&quot;,
      &quot;corehr:person.additional_nationalities:write&quot;,
      &quot;corehr:person.address:read&quot;,
      &quot;corehr:person.address:write&quot;,
      &quot;corehr:person.bank_account:read&quot;,
      &quot;corehr:person.bank_account:write&quot;,
      &quot;corehr:person.born_country_region:read&quot;,
      &quot;corehr:person.born_country_region:write&quot;,
      &quot;corehr:person.citizenship_status:read&quot;,
      &quot;corehr:person.citizenship_status:write&quot;,
      &quot;corehr:person.custom_field:read&quot;,
      &quot;corehr:person.custom_field:write&quot;,
      &quot;corehr:person.date_entered_workforce:read&quot;,
      &quot;corehr:person.date_entered_workforce:write&quot;,
      &quot;corehr:person.date_of_birth:read&quot;,
      &quot;corehr:person.date_of_birth:write&quot;,
      &quot;corehr:person.dependent:read&quot;,
      &quot;corehr:person.dependent:write&quot;,
      &quot;corehr:person.education:read&quot;,
      &quot;corehr:person.education:write&quot;,
      &quot;corehr:person.email:read&quot;,
      &quot;corehr:person.email:write&quot;,
      &quot;corehr:person.emergency_contact:read&quot;,
      &quot;corehr:person.emergency_contact:write&quot;,
      &quot;corehr:person.entry_leave_time:read&quot;,
      &quot;corehr:person.gender:read&quot;,
      &quot;corehr:person.gender:write&quot;,
      &quot;corehr:person.hukou:read&quot;,
      &quot;corehr:person.hukou:write&quot;,
      &quot;corehr:person.is_disabled:read&quot;,
      &quot;corehr:person.is_disabled:write&quot;,
      &quot;corehr:person.is_old_alone:read&quot;,
      &quot;corehr:person.is_old_alone:write&quot;,
      &quot;corehr:person.legal_name:read&quot;,
      &quot;corehr:person.legal_name:write&quot;,
      &quot;corehr:person.marital_status:read&quot;,
      &quot;corehr:person.marital_status:write&quot;,
      &quot;corehr:person.martyr_family:read&quot;,
      &quot;corehr:person.martyr_family:write&quot;,
      &quot;corehr:person.national_id.search:read&quot;,
      &quot;corehr:person.national_id:read&quot;,
      &quot;corehr:person.national_id:write&quot;,
      &quot;corehr:person.nationality:read&quot;,
      &quot;corehr:person.nationality:write&quot;,
      &quot;corehr:person.native_region:read&quot;,
      &quot;corehr:person.native_region:write&quot;,
      &quot;corehr:person.passport_number:read&quot;,
      &quot;corehr:person.personal_profile:read&quot;,
      &quot;corehr:person.personal_profile:write&quot;,
      &quot;corehr:person.phone.search:read&quot;,
      &quot;corehr:person.phone:read&quot;,
      &quot;corehr:person.phone:write&quot;,
      &quot;corehr:person.political_affiliation:read&quot;,
      &quot;corehr:person.political_affiliation:write&quot;,
      &quot;corehr:person.preferred_name:write&quot;,
      &quot;corehr:person.race:read&quot;,
      &quot;corehr:person.race:write&quot;,
      &quot;corehr:person.religion:read&quot;,
      &quot;corehr:person.religion:write&quot;,
      &quot;corehr:person.resident_tax:read&quot;,
      &quot;corehr:person.resident_tax:write&quot;,
      &quot;corehr:person.resident_tax_custom_field:read&quot;,
      &quot;corehr:person.resident_tax_custom_field:write&quot;,
      &quot;corehr:person.work_experience:read&quot;,
      &quot;corehr:person.work_experience:write&quot;,
      &quot;corehr:person:write&quot;,
      &quot;corehr:position.direct_leader:read&quot;,
      &quot;corehr:position.employee_type:read&quot;,
      &quot;corehr:position.job:read&quot;,
      &quot;corehr:position.job_family:read&quot;,
      &quot;corehr:position.job_grade:read&quot;,
      &quot;corehr:position.job_level:read&quot;,
      &quot;corehr:position.working_hours_type:read&quot;,
      &quot;corehr:position:read&quot;,
      &quot;corehr:position:write&quot;,
      &quot;corehr:pre_hire.abnormal_reason_field:read&quot;,
      &quot;corehr:pre_hire.check_in_data:read&quot;,
      &quot;corehr:pre_hire.company_manual_updated:read&quot;,
      &quot;corehr:pre_hire.company_sponsored_visa:read&quot;,
      &quot;corehr:pre_hire.cost_center:read&quot;,
      &quot;corehr:pre_hire.cost_center:write&quot;,
      &quot;corehr:pre_hire.flow_id:read&quot;,
      &quot;corehr:pre_hire.office_address:read&quot;,
      &quot;corehr:pre_hire.onboarding_address:read&quot;,
      &quot;corehr:pre_hire.search:read&quot;,
      &quot;corehr:pre_hire.withdrawn_reason:read&quot;,
      &quot;corehr:pre_hire:check_work_email&quot;,
      &quot;corehr:pre_hire:complete&quot;,
      &quot;corehr:pre_hire:delete&quot;,
      &quot;corehr:pre_hire:read&quot;,
      &quot;corehr:pre_hire:read_only&quot;,
      &quot;corehr:pre_hire:restore_flow_instance&quot;,
      &quot;corehr:pre_hire:transform_onboarding_task&quot;,
      &quot;corehr:pre_hire:transit_tasks&quot;,
      &quot;corehr:pre_hire:update&quot;,
      &quot;corehr:pre_hire:withdraw_onboarding&quot;,
      &quot;corehr:pre_hire:write&quot;,
      &quot;corehr:probation.assessment.submit2:write&quot;,
      &quot;corehr:probation.assessment:write&quot;,
      &quot;corehr:probation.notes:read&quot;,
      &quot;corehr:probation.probation_outcome:read&quot;,
      &quot;corehr:probation.probation_outcome:write&quot;,
      &quot;corehr:probation.score:read&quot;,
      &quot;corehr:probation.self_review:read&quot;,
      &quot;corehr:probation.submit:write&quot;,
      &quot;corehr:probation:read&quot;,
      &quot;corehr:probation:write&quot;,
      &quot;corehr:process.detail:read&quot;,
      &quot;corehr:process.instance:read&quot;,
      &quot;corehr:process.instance:write&quot;,
      &quot;corehr:process:read&quot;,
      &quot;corehr:security_group:read&quot;,
      &quot;corehr:signature.file:read&quot;,
      &quot;corehr:signature_file.pre_hire:read&quot;,
      &quot;corehr:signature_file.pre_hire:write&quot;,
      &quot;corehr:signature_file:read&quot;,
      &quot;corehr:signature_file:terminate&quot;,
      &quot;corehr:signature_template:read&quot;,
      &quot;corehr:work_calendar:read&quot;,
      &quot;corehr:workforce_detail:read&quot;,
      &quot;corehr:workforce_detail:write&quot;,
      &quot;corehr:workforce_plan:read&quot;,
      &quot;corehr:workforce_plan_centralized_reporting_project_detail:write&quot;,
      &quot;directory:custom_field:write&quot;,
      &quot;directory:department.base:read&quot;,
      &quot;directory:department.count:read&quot;,
      &quot;directory:department.create:write&quot;,
      &quot;directory:department.custom_field:read&quot;,
      &quot;directory:department.data_source:read&quot;,
      &quot;directory:department.delete:write&quot;,
      &quot;directory:department.department_path:read&quot;,
      &quot;directory:department.external_id:read&quot;,
      &quot;directory:department.has_child:read&quot;,
      &quot;directory:department.idconvert:read&quot;,
      &quot;directory:department.leader:read&quot;,
      &quot;directory:department.name:read&quot;,
      &quot;directory:department.order_weight:read&quot;,
      &quot;directory:department.organization:read&quot;,
      &quot;directory:department.parent_id:read&quot;,
      &quot;directory:department.status:read&quot;,
      &quot;directory:department.update:write&quot;,
      &quot;directory:department:list&quot;,
      &quot;directory:department:read&quot;,
      &quot;directory:department:search&quot;,
      &quot;directory:department:write&quot;,
      &quot;directory:employee.base.active_status:read&quot;,
      &quot;directory:employee.base.avatar:read&quot;,
      &quot;directory:employee.base.background_image:read&quot;,
      &quot;directory:employee.base.base:read&quot;,
      &quot;directory:employee.base.custom_field:read&quot;,
      &quot;directory:employee.base.data_source:read&quot;,
      &quot;directory:employee.base.department:read&quot;,
      &quot;directory:employee.base.department_path:read&quot;,
      &quot;directory:employee.base.dept_order:read&quot;,
      &quot;directory:employee.base.description:read&quot;,
      &quot;directory:employee.base.dotted_line_leaders:read&quot;,
      &quot;directory:employee.base.email:read&quot;,
      &quot;directory:employee.base.enterprise_email:read&quot;,
      &quot;directory:employee.base.enterprise_email_alias:read&quot;,
      &quot;directory:employee.base.external_id:read&quot;,
      &quot;directory:employee.base.gender:read&quot;,
      &quot;directory:employee.base.geo:read&quot;,
      &quot;directory:employee.base.geo:write&quot;,
      &quot;directory:employee.base.is_admin:read&quot;,
      &quot;directory:employee.base.is_primary_admin:read&quot;,
      &quot;directory:employee.base.is_resigned:read&quot;,
      &quot;directory:employee.base.leader:read&quot;,
      &quot;directory:employee.base.leader_id:read&quot;,
      &quot;directory:employee.base.mobile:read&quot;,
      &quot;directory:employee.base.name.another_name:read&quot;,
      &quot;directory:employee.base.name.first_name:read&quot;,
      &quot;directory:employee.base.name.last_name:read&quot;,
      &quot;directory:employee.base.name.name:read&quot;,
      &quot;directory:employee.base.resign_time:read&quot;,
      &quot;directory:employee.base.role:read&quot;,
      &quot;directory:employee.base.status:read&quot;,
      &quot;directory:employee.base.subscription_ids:read&quot;,
      &quot;directory:employee.base.subscription_ids:write&quot;,
      &quot;directory:employee.create:write&quot;,
      &quot;directory:employee.idconvert:read&quot;,
      &quot;directory:employee.resign:write&quot;,
      &quot;directory:employee.resurrect:write&quot;,
      &quot;directory:employee.to_be_resigned:write&quot;,
      &quot;directory:employee.update:write&quot;,
      &quot;directory:employee.work.base_work:read&quot;,
      &quot;directory:employee.work.employment_type:read&quot;,
      &quot;directory:employee.work.extension_number:read&quot;,
      &quot;directory:employee.work.job_number:read&quot;,
      &quot;directory:employee.work.job_title:read&quot;,
      &quot;directory:employee.work.join_date:read&quot;,
      &quot;directory:employee.work.positions:read&quot;,
      &quot;directory:employee.work.resign_date:read&quot;,
      &quot;directory:employee.work.resign_reason:read&quot;,
      &quot;directory:employee.work.resign_remark:read&quot;,
      &quot;directory:employee.work.resign_type:read&quot;,
      &quot;directory:employee.work.staff_status:read&quot;,
      &quot;directory:employee.work.work_country_or_region:read&quot;,
      &quot;directory:employee.work.work_place:read&quot;,
      &quot;directory:employee.work.work_station:read&quot;,
      &quot;directory:employee:list&quot;,
      &quot;directory:employee:read&quot;,
      &quot;directory:employee:search&quot;,
      &quot;directory:employee:write&quot;,
      &quot;directory:employee_type_enum:write&quot;,
      &quot;directory:job_title.base:read&quot;,
      &quot;directory:job_title.status:read&quot;,
      &quot;directory:job_title:write&quot;,
      &quot;directory:place.base:read&quot;,
      &quot;directory:place.status:read&quot;,
      &quot;directory:place:write&quot;,
      &quot;docs:doc&quot;,
      &quot;docs:doc:readonly&quot;,
      &quot;docs:document.comment:create&quot;,
      &quot;docs:document.comment:read&quot;,
      &quot;docs:document.comment:update&quot;,
      &quot;docs:document.comment:write_only&quot;,
      &quot;docs:document.content:read&quot;,
      &quot;docs:document.media:download&quot;,
      &quot;docs:document.media:upload&quot;,
      &quot;docs:document.subscription&quot;,
      &quot;docs:document.subscription:read&quot;,
      &quot;docs:document:copy&quot;,
      &quot;docs:document:export&quot;,
      &quot;docs:document:import&quot;,
      &quot;docs:event.document_deleted:read&quot;,
      &quot;docs:event.document_edited:read&quot;,
      &quot;docs:event.document_opened:read&quot;,
      &quot;docs:event:subscribe&quot;,
      &quot;docs:permission.member&quot;,
      &quot;docs:permission.member:auth&quot;,
      &quot;docs:permission.member:create&quot;,
      &quot;docs:permission.member:delete&quot;,
      &quot;docs:permission.member:readonly&quot;,
      &quot;docs:permission.member:retrieve&quot;,
      &quot;docs:permission.member:transfer&quot;,
      &quot;docs:permission.member:update&quot;,
      &quot;docs:permission.setting&quot;,
      &quot;docs:permission.setting:read&quot;,
      &quot;docs:permission.setting:readonly&quot;,
      &quot;docs:permission.setting:write_only&quot;,
      &quot;document_ai:bank_card:recognize&quot;,
      &quot;document_ai:business_card:recognize&quot;,
      &quot;document_ai:business_license:recognize&quot;,
      &quot;document_ai:chinese_passport:recognize&quot;,
      &quot;document_ai:contract:field_extract&quot;,
      &quot;document_ai:driving_license:recognize&quot;,
      &quot;document_ai:food_manage_license:recognize&quot;,
      &quot;document_ai:food_produce_license:recoginze&quot;,
      &quot;document_ai:health_certificate:recognize&quot;,
      &quot;document_ai:hkm_mainland_travel_permit:recognize&quot;,
      &quot;document_ai:id_card:recognize&quot;,
      &quot;document_ai:resume:recognize&quot;,
      &quot;document_ai:taxi_invoice:recognize&quot;,
      &quot;document_ai:train_invoice:recognize&quot;,
      &quot;document_ai:tw_mainland_travel_permit:recognize&quot;,
      &quot;document_ai:vat_invoice:recognize&quot;,
      &quot;document_ai:vehicle_invoice:recognize&quot;,
      &quot;document_ai:vehicle_license:recognize&quot;,
      &quot;docx:document&quot;,
      &quot;docx:document.block:convert&quot;,
      &quot;docx:document:create&quot;,
      &quot;docx:document:readonly&quot;,
      &quot;docx:document:write_only&quot;,
      &quot;drive:drive&quot;,
      &quot;drive:drive.metadata:readonly&quot;,
      &quot;drive:drive.search:readonly&quot;,
      &quot;drive:drive:readonly&quot;,
      &quot;drive:drive:version&quot;,
      &quot;drive:drive:version:readonly&quot;,
      &quot;drive:export:readonly&quot;,
      &quot;drive:file&quot;,
      &quot;drive:file.like:readonly&quot;,
      &quot;drive:file.meta.sec_label.read_only&quot;,
      &quot;drive:file:download&quot;,
      &quot;drive:file:readonly&quot;,
      &quot;drive:file:upload&quot;,
      &quot;drive:file:view_record:readonly&quot;,
      &quot;ea_integration_platform:lawfirm_attorney_capacity:read&quot;,
      &quot;ehr:attachment:readonly&quot;,
      &quot;ehr:employee:readonly&quot;,
      &quot;event:ip_list&quot;,
      &quot;financial_access_platform:data:write&quot;,
      &quot;helpdesk:all&quot;,
      &quot;helpdesk:all:readonly&quot;,
      &quot;helpdesk:helpdesk:access&quot;,
      &quot;hire:advertisement&quot;,
      &quot;hire:agency&quot;,
      &quot;hire:agency:readonly&quot;,
      &quot;hire:agency_account&quot;,
      &quot;hire:agency_account:readonly&quot;,
      &quot;hire:application&quot;,
      &quot;hire:application:readonly&quot;,
      &quot;hire:attachment&quot;,
      &quot;hire:attachment:readonly&quot;,
      &quot;hire:auth&quot;,
      &quot;hire:auth:readonly&quot;,
      &quot;hire:background_check_order&quot;,
      &quot;hire:background_check_order:readonly&quot;,
      &quot;hire:ehr_import&quot;,
      &quot;hire:employee&quot;,
      &quot;hire:employee:readonly&quot;,
      &quot;hire:evaluation:readonly&quot;,
      &quot;hire:exam&quot;,
      &quot;hire:exam:readonly&quot;,
      &quot;hire:external_application&quot;,
      &quot;hire:external_application:readonly&quot;,
      &quot;hire:external_offer&quot;,
      &quot;hire:external_offer:readonly&quot;,
      &quot;hire:external_referral_reward&quot;,
      &quot;hire:interview&quot;,
      &quot;hire:interview:readonly&quot;,
      &quot;hire:interviewer&quot;,
      &quot;hire:interviewer:readonly&quot;,
      &quot;hire:job&quot;,
      &quot;hire:job.composite_info:readonly&quot;,
      &quot;hire:job:readonly&quot;,
      &quot;hire:job_process:readonly&quot;,
      &quot;hire:job_requirement&quot;,
      &quot;hire:job_requirement:readonly&quot;,
      &quot;hire:location:readonly&quot;,
      &quot;hire:note&quot;,
      &quot;hire:note:readonly&quot;,
      &quot;hire:offer&quot;,
      &quot;hire:offer:readonly&quot;,
      &quot;hire:offer_approval_template:readonly&quot;,
      &quot;hire:offer_schema:readonly&quot;,
      &quot;hire:offer_selection_object&quot;,
      &quot;hire:questionnaire&quot;,
      &quot;hire:questionnaire:readonly&quot;,
      &quot;hire:referral&quot;,
      &quot;hire:referral:readonly&quot;,
      &quot;hire:referral_account&quot;,
      &quot;hire:referral_account:readonly&quot;,
      &quot;hire:referral_website:readonly&quot;,
      &quot;hire:site&quot;,
      &quot;hire:site:readonly&quot;,
      &quot;hire:site_application&quot;,
      &quot;hire:site_application:readonly&quot;,
      &quot;hire:site_job_post:readonly&quot;,
      &quot;hire:subject:readonly&quot;,
      &quot;hire:talent&quot;,
      &quot;hire:talent:readonly&quot;,
      &quot;hire:talent_blocklist&quot;,
      &quot;hire:talent_blocklist:readonly&quot;,
      &quot;hire:talent_folder&quot;,
      &quot;hire:talent_folder:readonly&quot;,
      &quot;hire:talent_folder_association&quot;,
      &quot;hire:talent_tag&quot;,
      &quot;hire:talent_tag:readonly&quot;,
      &quot;hire:tripartite_agreement&quot;,
      &quot;hire:tripartite_agreement:readonly&quot;,
      &quot;im:app_feed_card:write&quot;,
      &quot;im:biz_entity_tag_relation:read&quot;,
      &quot;im:biz_entity_tag_relation:write&quot;,
      &quot;im:chat&quot;,
      &quot;im:chat.access_event.bot_p2p_chat:read&quot;,
      &quot;im:chat.announcement:read&quot;,
      &quot;im:chat.announcement:write_only&quot;,
      &quot;im:chat.chat_pins:read&quot;,
      &quot;im:chat.chat_pins:write_only&quot;,
      &quot;im:chat.collab_plugins:read&quot;,
      &quot;im:chat.collab_plugins:write_only&quot;,
      &quot;im:chat.managers:write_only&quot;,
      &quot;im:chat.members:bot_access&quot;,
      &quot;im:chat.members:read&quot;,
      &quot;im:chat.members:write_only&quot;,
      &quot;im:chat.menu_tree:read&quot;,
      &quot;im:chat.menu_tree:write_only&quot;,
      &quot;im:chat.moderation:read&quot;,
      &quot;im:chat.tabs:read&quot;,
      &quot;im:chat.tabs:write_only&quot;,
      &quot;im:chat.top_notice:write_only&quot;,
      &quot;im:chat.widgets:read&quot;,
      &quot;im:chat.widgets:write_only&quot;,
      &quot;im:chat:create&quot;,
      &quot;im:chat:delete&quot;,
      &quot;im:chat:moderation:write_only&quot;,
      &quot;im:chat:operate_as_owner&quot;,
      &quot;im:chat:read&quot;,
      &quot;im:chat:readonly&quot;,
      &quot;im:chat:update&quot;,
      &quot;im:datasync.feed_card.time_sensitive:write&quot;,
      &quot;im:message&quot;,
      &quot;im:message.group_at_msg:readonly&quot;,
      &quot;im:message.group_msg&quot;,
      &quot;im:message.p2p_msg:readonly&quot;,
      &quot;im:message.pins:read&quot;,
      &quot;im:message.pins:write_only&quot;,
      &quot;im:message.reactions:read&quot;,
      &quot;im:message.reactions:write_only&quot;,
      &quot;im:message.urgent&quot;,
      &quot;im:message.urgent.status:write&quot;,
      &quot;im:message.urgent:phone&quot;,
      &quot;im:message.urgent:sms&quot;,
      &quot;im:message:readonly&quot;,
      &quot;im:message:recall&quot;,
      &quot;im:message:send_as_bot&quot;,
      &quot;im:message:send_multi_depts&quot;,
      &quot;im:message:send_multi_users&quot;,
      &quot;im:message:send_sys_msg&quot;,
      &quot;im:message:update&quot;,
      &quot;im:resource&quot;,
      &quot;im:tag:read&quot;,
      &quot;im:tag:write&quot;,
      &quot;im:url_preview.update&quot;,
      &quot;im:user_agent:read&quot;,
      &quot;mail:mailgroup&quot;,
      &quot;mail:mailgroup:readonly&quot;,
      &quot;mail:public_mailbox&quot;,
      &quot;mail:public_mailbox:readonly&quot;,
      &quot;mail:user_mailbox&quot;,
      &quot;mail:user_mailbox.event.mail_address:read&quot;,
      &quot;mail:user_mailbox.folder:read&quot;,
      &quot;mail:user_mailbox.folder:write&quot;,
      &quot;mail:user_mailbox.mail_contact.mail_address:read&quot;,
      &quot;mail:user_mailbox.mail_contact.phone:read&quot;,
      &quot;mail:user_mailbox.mail_contact:read&quot;,
      &quot;mail:user_mailbox.mail_contact:write&quot;,
      &quot;mail:user_mailbox.message.address:read&quot;,
      &quot;mail:user_mailbox.message.body:read&quot;,
      &quot;mail:user_mailbox.message.subject:read&quot;,
      &quot;mail:user_mailbox.message:readonly&quot;,
      &quot;mail:user_mailbox.rule:read&quot;,
      &quot;mail:user_mailbox.rule:write&quot;,
      &quot;mail:user_mailbox:readonly&quot;,
      &quot;mdm:company.company_bank_account.account:readonly&quot;,
      &quot;mdm:country_region:read&quot;,
      &quot;mdm:legal_entity&quot;,
      &quot;mdm:legal_entity:readonly&quot;,
      &quot;mdm:spend&quot;,
      &quot;mdm:spend:readonly&quot;,
      &quot;mdm:vendor&quot;,
      &quot;mdm:vendor:readonly&quot;,
      &quot;minutes:minutes&quot;,
      &quot;minutes:minutes.basic:read&quot;,
      &quot;minutes:minutes.media:export&quot;,
      &quot;minutes:minutes.statistics:read&quot;,
      &quot;minutes:minutes.transcript:export&quot;,
      &quot;minutes:minutes:readonly&quot;,
      &quot;moments:moments:readonly&quot;,
      &quot;myai_data:myai_data:read&quot;,
      &quot;okr:okr&quot;,
      &quot;okr:okr.content:readonly&quot;,
      &quot;okr:okr.content:writeonly&quot;,
      &quot;okr:okr.period:readonly&quot;,
      &quot;okr:okr.period:writeonly&quot;,
      &quot;okr:okr.progress.file:upload&quot;,
      &quot;okr:okr.progress:delete&quot;,
      &quot;okr:okr.progress:readonly&quot;,
      &quot;okr:okr.progress:writeonly&quot;,
      &quot;okr:okr.review:readonly&quot;,
      &quot;okr:okr:readonly&quot;,
      &quot;optical_char_recognition:image&quot;,
      &quot;passport:session:logout&quot;,
      &quot;passport:session_mask:readonly&quot;,
      &quot;payroll:cost_allocation_details:read&quot;,
      &quot;payroll:cost_allocation_plan:read&quot;,
      &quot;payroll:cost_allocation_report:read&quot;,
      &quot;payroll:external_datasource_configuration:read&quot;,
      &quot;payroll:external_datasource_record:read&quot;,
      &quot;payroll:external_datasource_record:write&quot;,
      &quot;payroll:pay_groups:read&quot;,
      &quot;payroll:payment_activity:archive&quot;,
      &quot;payroll:payment_activity:monitor&quot;,
      &quot;payroll:payment_activity:read&quot;,
      &quot;payroll:payment_activity_details:read&quot;,
      &quot;payroll:payment_details:read&quot;,
      &quot;payroll:payroll_calculation_item:read&quot;,
      &quot;performance:metric:read&quot;,
      &quot;performance:metric:write&quot;,
      &quot;performance:metric_lib:read&quot;,
      &quot;performance:performance&quot;,
      &quot;performance:performance:readonly&quot;,
      &quot;performance:review_template:read&quot;,
      &quot;performance:semester:read&quot;,
      &quot;performance:semester_activity:read&quot;,
      &quot;performance:semester_activity:write&quot;,
      &quot;performance:semester_user:read&quot;,
      &quot;personal_settings:status:system_status_operate&quot;,
      &quot;personal_settings:status:system_status_update&quot;,
      &quot;report:report&quot;,
      &quot;report:rule:readonly&quot;,
      &quot;report:task:readonly&quot;,
      &quot;search:data_item:create&quot;,
      &quot;search:data_item:delete&quot;,
      &quot;search:data_item:readonly&quot;,
      &quot;search:data_schemas:create&quot;,
      &quot;search:data_schemas:delete&quot;,
      &quot;search:data_schemas:readonly&quot;,
      &quot;search:data_schemas:update&quot;,
      &quot;search:data_source&quot;,
      &quot;search:data_source:create&quot;,
      &quot;search:data_source:delete&quot;,
      &quot;search:data_source:readonly&quot;,
      &quot;search:data_source:update&quot;,
      &quot;search:dataset.docs:create&quot;,
      &quot;search:dataset.docs:delete&quot;,
      &quot;search:dataset:create&quot;,
      &quot;search:dataset:delete&quot;,
      &quot;security_and_compliance:audit_log.openapi_log:readonly&quot;,
      &quot;security_and_compliance:device_apply_record:read&quot;,
      &quot;security_and_compliance:device_apply_record:write&quot;,
      &quot;security_and_compliance:device_record:read&quot;,
      &quot;security_and_compliance:device_record:write&quot;,
      &quot;sheets:spreadsheet&quot;,
      &quot;sheets:spreadsheet.meta:read&quot;,
      &quot;sheets:spreadsheet.meta:write_only&quot;,
      &quot;sheets:spreadsheet:create&quot;,
      &quot;sheets:spreadsheet:read&quot;,
      &quot;sheets:spreadsheet:readonly&quot;,
      &quot;sheets:spreadsheet:write_only&quot;,
      &quot;slides:presentation:create&quot;,
      &quot;slides:presentation:read&quot;,
      &quot;slides:presentation:update&quot;,
      &quot;slides:presentation:write_only&quot;,
      &quot;space:document.event:read&quot;,
      &quot;space:document:delete&quot;,
      &quot;space:document:move&quot;,
      &quot;space:document:retrieve&quot;,
      &quot;space:document:shortcut&quot;,
      &quot;space:folder:create&quot;,
      &quot;speech_to_text:speech&quot;,
      &quot;task:attachment:read&quot;,
      &quot;task:attachment:write&quot;,
      &quot;task:comment&quot;,
      &quot;task:comment:read&quot;,
      &quot;task:comment:readonly&quot;,
      &quot;task:comment:write&quot;,
      &quot;task:custom_field:read&quot;,
      &quot;task:custom_field:write&quot;,
      &quot;task:section:read&quot;,
      &quot;task:section:write&quot;,
      &quot;task:task&quot;,
      &quot;task:task.event_update_tenant:readonly&quot;,
      &quot;task:task.privilege:read&quot;,
      &quot;task:task:read&quot;,
      &quot;task:task:readonly&quot;,
      &quot;task:task:write&quot;,
      &quot;task:task:writeonly&quot;,
      &quot;task:tasklist.privilege:read&quot;,
      &quot;task:tasklist:read&quot;,
      &quot;task:tasklist:write&quot;,
      &quot;tenant:tenant.domain:read&quot;,
      &quot;tenant:tenant.product_assign_info:read&quot;,
      &quot;tenant:tenant:readonly&quot;,
      &quot;translation:text&quot;,
      &quot;trust_party:collaboration.tenant:readonly&quot;,
      &quot;trust_party:collaboration_rule:read&quot;,
      &quot;trust_party:collaboration_rule:write&quot;,
      &quot;vc:alert:readonly&quot;,
      &quot;vc:export&quot;,
      &quot;vc:meeting&quot;,
      &quot;vc:meeting.all_meeting:readonly&quot;,
      &quot;vc:meeting:readonly&quot;,
      &quot;vc:record:readonly&quot;,
      &quot;vc:report:readonly&quot;,
      &quot;vc:reserve&quot;,
      &quot;vc:reserve:readonly&quot;,
      &quot;vc:room&quot;,
      &quot;vc:room:readonly&quot;,
      &quot;verification:verification_information:readonly&quot;,
      &quot;wiki:member:create&quot;,
      &quot;wiki:member:retrieve&quot;,
      &quot;wiki:member:update&quot;,
      &quot;wiki:node:copy&quot;,
      &quot;wiki:node:create&quot;,
      &quot;wiki:node:move&quot;,
      &quot;wiki:node:read&quot;,
      &quot;wiki:node:retrieve&quot;,
      &quot;wiki:node:update&quot;,
      &quot;wiki:setting:read&quot;,
      &quot;wiki:setting:write_only&quot;,
      &quot;wiki:space:read&quot;,
      &quot;wiki:space:retrieve&quot;,
      &quot;wiki:space:write_only&quot;,
      &quot;wiki:wiki&quot;,
      &quot;wiki:wiki:readonly&quot;,
      &quot;workplace:workplace_using_data:read&quot;
    ],
    &quot;user&quot;: [
      &quot;acs:device:write&quot;,
      &quot;acs:devices:readonly&quot;,
      &quot;acs:users&quot;,
      &quot;admin:app.category:update&quot;,
      &quot;admin:app.info:readonly&quot;,
      &quot;aily:data_asset:read&quot;,
      &quot;aily:data_asset:upload_file&quot;,
      &quot;aily:data_asset:write&quot;,
      &quot;aily:file:read&quot;,
      &quot;aily:file:write&quot;,
      &quot;aily:knowledge:ask&quot;,
      &quot;aily:knowledge:read&quot;,
      &quot;aily:knowledge:write&quot;,
      &quot;aily:message:read&quot;,
      &quot;aily:message:write&quot;,
      &quot;aily:run:read&quot;,
      &quot;aily:run:write&quot;,
      &quot;aily:session:read&quot;,
      &quot;aily:session:write&quot;,
      &quot;aily:skill:read&quot;,
      &quot;aily:skill:write&quot;,
      &quot;app_engine:application.event_subscriber:read&quot;,
      &quot;app_engine:apps:read&quot;,
      &quot;app_engine:seat_activities:read&quot;,
      &quot;app_engine:seat_assignments:read&quot;,
      &quot;app_engine:security.audit_log:read&quot;,
      &quot;app_engine:workspace.sql_commands:write&quot;,
      &quot;app_engine:workspace.table.record:read&quot;,
      &quot;app_engine:workspace.table.record:write&quot;,
      &quot;app_engine:workspace.table:read&quot;,
      &quot;app_engine:workspace.table:write&quot;,
      &quot;application:application&quot;,
      &quot;application:application.collaborators:write&quot;,
      &quot;approval:approval&quot;,
      &quot;approval:approval:readonly&quot;,
      &quot;approval:definition&quot;,
      &quot;attendance:overtime_approval:write&quot;,
      &quot;attendance:rule:readonly&quot;,
      &quot;attendance_machine:device:write&quot;,
      &quot;baike:entity&quot;,
      &quot;baike:entity:exempt_review&quot;,
      &quot;baike:entity:readonly&quot;,
      &quot;base:app:copy&quot;,
      &quot;base:app:create&quot;,
      &quot;base:app:read&quot;,
      &quot;base:app:update&quot;,
      &quot;base:collaborator:create&quot;,
      &quot;base:collaborator:delete&quot;,
      &quot;base:collaborator:read&quot;,
      &quot;base:dashboard:copy&quot;,
      &quot;base:dashboard:read&quot;,
      &quot;base:field:create&quot;,
      &quot;base:field:delete&quot;,
      &quot;base:field:read&quot;,
      &quot;base:field:update&quot;,
      &quot;base:form:read&quot;,
      &quot;base:form:update&quot;,
      &quot;base:record:create&quot;,
      &quot;base:record:delete&quot;,
      &quot;base:record:read&quot;,
      &quot;base:record:retrieve&quot;,
      &quot;base:record:update&quot;,
      &quot;base:role:create&quot;,
      &quot;base:role:delete&quot;,
      &quot;base:role:read&quot;,
      &quot;base:role:update&quot;,
      &quot;base:table:create&quot;,
      &quot;base:table:delete&quot;,
      &quot;base:table:read&quot;,
      &quot;base:table:update&quot;,
      &quot;base:view:read&quot;,
      &quot;base:view:write_only&quot;,
      &quot;bitable:app&quot;,
      &quot;bitable:app:readonly&quot;,
      &quot;board:whiteboard:node:create&quot;,
      &quot;board:whiteboard:node:delete&quot;,
      &quot;board:whiteboard:node:read&quot;,
      &quot;board:whiteboard:node:update&quot;,
      &quot;calendar:calendar&quot;,
      &quot;calendar:calendar.acl:create&quot;,
      &quot;calendar:calendar.acl:delete&quot;,
      &quot;calendar:calendar.acl:read&quot;,
      &quot;calendar:calendar.event:create&quot;,
      &quot;calendar:calendar.event:delete&quot;,
      &quot;calendar:calendar.event:read&quot;,
      &quot;calendar:calendar.event:reply&quot;,
      &quot;calendar:calendar.event:update&quot;,
      &quot;calendar:calendar.free_busy:read&quot;,
      &quot;calendar:calendar:create&quot;,
      &quot;calendar:calendar:delete&quot;,
      &quot;calendar:calendar:read&quot;,
      &quot;calendar:calendar:readonly&quot;,
      &quot;calendar:calendar:subscribe&quot;,
      &quot;calendar:calendar:update&quot;,
      &quot;calendar:exchange.bindings:create&quot;,
      &quot;calendar:exchange.bindings:delete&quot;,
      &quot;calendar:exchange.bindings:read&quot;,
      &quot;calendar:room:readonly&quot;,
      &quot;calendar:settings.caldav:create&quot;,
      &quot;calendar:settings.workhour:read&quot;,
      &quot;calendar:time_off:create&quot;,
      &quot;calendar:time_off:delete&quot;,
      &quot;cardkit:card:read&quot;,
      &quot;cardkit:card:write&quot;,
      &quot;cardkit:template:read&quot;,
      &quot;collab_plugins:collab_plugins&quot;,
      &quot;collab_plugins:collab_plugins.relation.change:read&quot;,
      &quot;component:selector&quot;,
      &quot;component:user_profile&quot;,
      &quot;contact:contact&quot;,
      &quot;contact:contact.base:readonly&quot;,
      &quot;contact:department.base:readonly&quot;,
      &quot;contact:department.hrbp:readonly&quot;,
      &quot;contact:department.organize:readonly&quot;,
      &quot;contact:job_title:readonly&quot;,
      &quot;contact:user.assign_info:read&quot;,
      &quot;contact:user.base:readonly&quot;,
      &quot;contact:user.department:readonly&quot;,
      &quot;contact:user.department_path:readonly&quot;,
      &quot;contact:user.dotted_line_leader_info.read&quot;,
      &quot;contact:user.email:readonly&quot;,
      &quot;contact:user.employee:readonly&quot;,
      &quot;contact:user.employee_id:readonly&quot;,
      &quot;contact:user.employee_number:read&quot;,
      &quot;contact:user.gender:readonly&quot;,
      &quot;contact:user.id:readonly&quot;,
      &quot;contact:user.job_family:readonly&quot;,
      &quot;contact:user.job_level:readonly&quot;,
      &quot;contact:user.phone:readonly&quot;,
      &quot;contact:user.subscription_ids:write&quot;,
      &quot;contact:user.user_geo&quot;,
      &quot;contact:user:search&quot;,
      &quot;contact:work_city:readonly&quot;,
      &quot;corehr:common_data.basic_data:read&quot;,
      &quot;corehr:compensation_archive:write&quot;,
      &quot;corehr:compensation_archive_detail.change_description:read&quot;,
      &quot;corehr:compensation_archive_detail.indicators:read&quot;,
      &quot;corehr:compensation_archive_detail.items:read&quot;,
      &quot;corehr:compensation_archive_detail.plan:read&quot;,
      &quot;corehr:compensation_archive_detail.salary_level:read&quot;,
      &quot;corehr:compensation_archive_detail:read&quot;,
      &quot;corehr:compensation_standards:read&quot;,
      &quot;corehr:corehr:readonly&quot;,
      &quot;corehr:cost_allocation:read&quot;,
      &quot;corehr:cost_allocation:write&quot;,
      &quot;corehr:default_cost_center:read&quot;,
      &quot;corehr:default_cost_center:write&quot;,
      &quot;corehr:employee:read&quot;,
      &quot;corehr:work_calendar:read&quot;,
      &quot;directory:custom_field:write&quot;,
      &quot;directory:department.base:read&quot;,
      &quot;directory:department.count:read&quot;,
      &quot;directory:department.create:write&quot;,
      &quot;directory:department.custom_field:read&quot;,
      &quot;directory:department.data_source:read&quot;,
      &quot;directory:department.delete:write&quot;,
      &quot;directory:department.department_path:read&quot;,
      &quot;directory:department.external_id:read&quot;,
      &quot;directory:department.has_child:read&quot;,
      &quot;directory:department.idconvert:read&quot;,
      &quot;directory:department.leader:read&quot;,
      &quot;directory:department.name:read&quot;,
      &quot;directory:department.order_weight:read&quot;,
      &quot;directory:department.organization:read&quot;,
      &quot;directory:department.parent_id:read&quot;,
      &quot;directory:department.status:read&quot;,
      &quot;directory:department.update:write&quot;,
      &quot;directory:department:list&quot;,
      &quot;directory:department:read&quot;,
      &quot;directory:department:search&quot;,
      &quot;directory:department:write&quot;,
      &quot;directory:employee.base.active_status:read&quot;,
      &quot;directory:employee.base.avatar:read&quot;,
      &quot;directory:employee.base.background_image:read&quot;,
      &quot;directory:employee.base.base:read&quot;,
      &quot;directory:employee.base.custom_field:read&quot;,
      &quot;directory:employee.base.data_source:read&quot;,
      &quot;directory:employee.base.department:read&quot;,
      &quot;directory:employee.base.department_path:read&quot;,
      &quot;directory:employee.base.dept_order:read&quot;,
      &quot;directory:employee.base.description:read&quot;,
      &quot;directory:employee.base.dotted_line_leaders:read&quot;,
      &quot;directory:employee.base.email:read&quot;,
      &quot;directory:employee.base.enterprise_email:read&quot;,
      &quot;directory:employee.base.enterprise_email_alias:read&quot;,
      &quot;directory:employee.base.external_id:read&quot;,
      &quot;directory:employee.base.gender:read&quot;,
      &quot;directory:employee.base.geo:read&quot;,
      &quot;directory:employee.base.geo:write&quot;,
      &quot;directory:employee.base.is_admin:read&quot;,
      &quot;directory:employee.base.is_primary_admin:read&quot;,
      &quot;directory:employee.base.is_resigned:read&quot;,
      &quot;directory:employee.base.leader:read&quot;,
      &quot;directory:employee.base.leader_id:read&quot;,
      &quot;directory:employee.base.mobile:read&quot;,
      &quot;directory:employee.base.name.another_name:read&quot;,
      &quot;directory:employee.base.name.first_name:read&quot;,
      &quot;directory:employee.base.name.last_name:read&quot;,
      &quot;directory:employee.base.name.name:read&quot;,
      &quot;directory:employee.base.resign_time:read&quot;,
      &quot;directory:employee.base.role:read&quot;,
      &quot;directory:employee.base.status:read&quot;,
      &quot;directory:employee.base.subscription_ids:read&quot;,
      &quot;directory:employee.base.subscription_ids:write&quot;,
      &quot;directory:employee.create:write&quot;,
      &quot;directory:employee.idconvert:read&quot;,
      &quot;directory:employee.resign:write&quot;,
      &quot;directory:employee.resurrect:write&quot;,
      &quot;directory:employee.update:write&quot;,
      &quot;directory:employee.work.base_work:read&quot;,
      &quot;directory:employee.work.employment_type:read&quot;,
      &quot;directory:employee.work.extension_number:read&quot;,
      &quot;directory:employee.work.job_number:read&quot;,
      &quot;directory:employee.work.job_title:read&quot;,
      &quot;directory:employee.work.join_date:read&quot;,
      &quot;directory:employee.work.positions:read&quot;,
      &quot;directory:employee.work.resign_date:read&quot;,
      &quot;directory:employee.work.resign_reason:read&quot;,
      &quot;directory:employee.work.resign_remark:read&quot;,
      &quot;directory:employee.work.resign_type:read&quot;,
      &quot;directory:employee.work.staff_status:read&quot;,
      &quot;directory:employee.work.work_country_or_region:read&quot;,
      &quot;directory:employee.work.work_place:read&quot;,
      &quot;directory:employee.work.work_station:read&quot;,
      &quot;directory:employee:list&quot;,
      &quot;directory:employee:read&quot;,
      &quot;directory:employee:search&quot;,
      &quot;directory:employee:write&quot;,
      &quot;directory:employee_type_enum:write&quot;,
      &quot;directory:job_title.base:read&quot;,
      &quot;directory:job_title.status:read&quot;,
      &quot;directory:job_title:write&quot;,
      &quot;directory:place.base:read&quot;,
      &quot;directory:place.status:read&quot;,
      &quot;directory:place:write&quot;,
      &quot;docs:doc&quot;,
      &quot;docs:doc:readonly&quot;,
      &quot;docs:document.comment:create&quot;,
      &quot;docs:document.comment:read&quot;,
      &quot;docs:document.comment:update&quot;,
      &quot;docs:document.comment:write_only&quot;,
      &quot;docs:document.content:read&quot;,
      &quot;docs:document.media:download&quot;,
      &quot;docs:document.media:upload&quot;,
      &quot;docs:document.subscription&quot;,
      &quot;docs:document.subscription:read&quot;,
      &quot;docs:document:copy&quot;,
      &quot;docs:document:export&quot;,
      &quot;docs:document:import&quot;,
      &quot;docs:event.document_deleted:read&quot;,
      &quot;docs:event.document_edited:read&quot;,
      &quot;docs:event.document_opened:read&quot;,
      &quot;docs:event:subscribe&quot;,
      &quot;docs:permission.member&quot;,
      &quot;docs:permission.member:auth&quot;,
      &quot;docs:permission.member:create&quot;,
      &quot;docs:permission.member:delete&quot;,
      &quot;docs:permission.member:readonly&quot;,
      &quot;docs:permission.member:retrieve&quot;,
      &quot;docs:permission.member:transfer&quot;,
      &quot;docs:permission.member:update&quot;,
      &quot;docs:permission.setting&quot;,
      &quot;docs:permission.setting:read&quot;,
      &quot;docs:permission.setting:readonly&quot;,
      &quot;docs:permission.setting:write_only&quot;,
      &quot;document_ai:health_certificate:recognize&quot;,
      &quot;document_ai:vehicle_invoice:recognize&quot;,
      &quot;docx:document&quot;,
      &quot;docx:document.block:convert&quot;,
      &quot;docx:document:create&quot;,
      &quot;docx:document:readonly&quot;,
      &quot;docx:document:write_only&quot;,
      &quot;drive:drive&quot;,
      &quot;drive:drive.metadata:readonly&quot;,
      &quot;drive:drive.search:readonly&quot;,
      &quot;drive:drive:readonly&quot;,
      &quot;drive:drive:version&quot;,
      &quot;drive:drive:version:readonly&quot;,
      &quot;drive:export:readonly&quot;,
      &quot;drive:file&quot;,
      &quot;drive:file.like:readonly&quot;,
      &quot;drive:file.meta.sec_label.read_only&quot;,
      &quot;drive:file:download&quot;,
      &quot;drive:file:readonly&quot;,
      &quot;drive:file:upload&quot;,
      &quot;drive:file:view_record:readonly&quot;,
      &quot;ea_integration_platform:lawfirm_attorney_capacity:read&quot;,
      &quot;event:ip_list&quot;,
      &quot;helpdesk:all&quot;,
      &quot;helpdesk:all:readonly&quot;,
      &quot;hire:todo:readonly&quot;,
      &quot;im:chat&quot;,
      &quot;im:chat.access_event.bot_p2p_chat:read&quot;,
      &quot;im:chat.announcement:read&quot;,
      &quot;im:chat.announcement:write_only&quot;,
      &quot;im:chat.chat_pins:read&quot;,
      &quot;im:chat.chat_pins:write_only&quot;,
      &quot;im:chat.collab_plugins:read&quot;,
      &quot;im:chat.collab_plugins:write_only&quot;,
      &quot;im:chat.managers:write_only&quot;,
      &quot;im:chat.members:read&quot;,
      &quot;im:chat.members:write_only&quot;,
      &quot;im:chat.moderation:read&quot;,
      &quot;im:chat.tabs:read&quot;,
      &quot;im:chat.tabs:write_only&quot;,
      &quot;im:chat.top_notice:write_only&quot;,
      &quot;im:chat:delete&quot;,
      &quot;im:chat:moderation:write_only&quot;,
      &quot;im:chat:read&quot;,
      &quot;im:chat:readonly&quot;,
      &quot;im:chat:update&quot;,
      &quot;im:message&quot;,
      &quot;im:message.pins:read&quot;,
      &quot;im:message.pins:write_only&quot;,
      &quot;im:message.reactions:read&quot;,
      &quot;im:message.reactions:write_only&quot;,
      &quot;im:message.urgent.status:write&quot;,
      &quot;im:message:readonly&quot;,
      &quot;im:message:recall&quot;,
      &quot;im:message:update&quot;,
      &quot;mail:event&quot;,
      &quot;mail:public_mailbox&quot;,
      &quot;mail:public_mailbox:readonly&quot;,
      &quot;mail:user_mailbox.event.mail_address:read&quot;,
      &quot;mail:user_mailbox.folder:read&quot;,
      &quot;mail:user_mailbox.folder:write&quot;,
      &quot;mail:user_mailbox.mail_contact.mail_address:read&quot;,
      &quot;mail:user_mailbox.mail_contact.phone:read&quot;,
      &quot;mail:user_mailbox.mail_contact:read&quot;,
      &quot;mail:user_mailbox.mail_contact:write&quot;,
      &quot;mail:user_mailbox.message.address:read&quot;,
      &quot;mail:user_mailbox.message.body:read&quot;,
      &quot;mail:user_mailbox.message.subject:read&quot;,
      &quot;mail:user_mailbox.message:readonly&quot;,
      &quot;mail:user_mailbox.message:send&quot;,
      &quot;mail:user_mailbox.rule:read&quot;,
      &quot;mail:user_mailbox.rule:write&quot;,
      &quot;mdm:company.company_bank_account.account:readonly&quot;,
      &quot;mdm:legal_entity&quot;,
      &quot;mdm:legal_entity:readonly&quot;,
      &quot;mdm:spend&quot;,
      &quot;mdm:spend:readonly&quot;,
      &quot;mdm:vendor&quot;,
      &quot;mdm:vendor:readonly&quot;,
      &quot;minutes:minutes&quot;,
      &quot;minutes:minutes.basic:read&quot;,
      &quot;minutes:minutes.media:export&quot;,
      &quot;minutes:minutes.statistics:read&quot;,
      &quot;minutes:minutes.transcript:export&quot;,
      &quot;minutes:minutes:readonly&quot;,
      &quot;offline_access&quot;,
      &quot;okr:okr&quot;,
      &quot;okr:okr.content:readonly&quot;,
      &quot;okr:okr.content:writeonly&quot;,
      &quot;okr:okr.period:readonly&quot;,
      &quot;okr:okr.progress.file:upload&quot;,
      &quot;okr:okr.progress:delete&quot;,
      &quot;okr:okr.progress:readonly&quot;,
      &quot;okr:okr.progress:writeonly&quot;,
      &quot;okr:okr.review:readonly&quot;,
      &quot;okr:okr:readonly&quot;,
      &quot;payroll:cost_allocation_details:read&quot;,
      &quot;payroll:external_datasource_configuration:read&quot;,
      &quot;payroll:external_datasource_record:read&quot;,
      &quot;payroll:external_datasource_record:write&quot;,
      &quot;payroll:payment_activity:archive&quot;,
      &quot;payroll:payment_activity:monitor&quot;,
      &quot;payroll:payment_activity:read&quot;,
      &quot;payroll:payment_activity_details:read&quot;,
      &quot;payroll:payment_details:read&quot;,
      &quot;payroll:payroll_calculation_item:read&quot;,
      &quot;performance:performance&quot;,
      &quot;performance:performance:readonly&quot;,
      &quot;performance:semester:read&quot;,
      &quot;report:task:readonly&quot;,
      &quot;search:app&quot;,
      &quot;search:department:read&quot;,
      &quot;search:docs:read&quot;,
      &quot;search:message&quot;,
      &quot;security_and_compliance:device_apply_record:read&quot;,
      &quot;security_and_compliance:device_apply_record:write&quot;,
      &quot;security_and_compliance:device_record:read&quot;,
      &quot;security_and_compliance:device_record:write&quot;,
      &quot;serviceaccount:approval:approvals:read&quot;,
      &quot;sheets:spreadsheet&quot;,
      &quot;sheets:spreadsheet.meta:read&quot;,
      &quot;sheets:spreadsheet.meta:write_only&quot;,
      &quot;sheets:spreadsheet:create&quot;,
      &quot;sheets:spreadsheet:read&quot;,
      &quot;sheets:spreadsheet:readonly&quot;,
      &quot;sheets:spreadsheet:write_only&quot;,
      &quot;slides:presentation:create&quot;,
      &quot;slides:presentation:read&quot;,
      &quot;slides:presentation:update&quot;,
      &quot;slides:presentation:write_only&quot;,
      &quot;space:document.event:read&quot;,
      &quot;space:document:delete&quot;,
      &quot;space:document:move&quot;,
      &quot;space:document:retrieve&quot;,
      &quot;space:document:shortcut&quot;,
      &quot;space:folder:create&quot;,
      &quot;task:attachment:read&quot;,
      &quot;task:attachment:write&quot;,
      &quot;task:comment&quot;,
      &quot;task:comment:read&quot;,
      &quot;task:comment:readonly&quot;,
      &quot;task:comment:write&quot;,
      &quot;task:custom_field:read&quot;,
      &quot;task:custom_field:write&quot;,
      &quot;task:section:read&quot;,
      &quot;task:section:write&quot;,
      &quot;task:task&quot;,
      &quot;task:task:read&quot;,
      &quot;task:task:readonly&quot;,
      &quot;task:task:write&quot;,
      &quot;task:task:writeonly&quot;,
      &quot;task:tasklist:read&quot;,
      &quot;task:tasklist:write&quot;,
      &quot;trust_party:collaboration.tenant:readonly&quot;,
      &quot;trust_party:collaboration_rule:read&quot;,
      &quot;trust_party:collaboration_rule:write&quot;,
      &quot;vc:export&quot;,
      &quot;vc:meeting&quot;,
      &quot;vc:meeting:readonly&quot;,
      &quot;vc:record&quot;,
      &quot;vc:record:readonly&quot;,
      &quot;vc:reserve&quot;,
      &quot;vc:reserve:readonly&quot;,
      &quot;vc:room&quot;,
      &quot;vc:room:readonly&quot;,
      &quot;wiki:member:create&quot;,
      &quot;wiki:member:retrieve&quot;,
      &quot;wiki:member:update&quot;,
      &quot;wiki:node:copy&quot;,
      &quot;wiki:node:create&quot;,
      &quot;wiki:node:move&quot;,
      &quot;wiki:node:read&quot;,
      &quot;wiki:node:retrieve&quot;,
      &quot;wiki:node:update&quot;,
      &quot;wiki:setting:read&quot;,
      &quot;wiki:setting:write_only&quot;,
      &quot;wiki:space:read&quot;,
      &quot;wiki:space:retrieve&quot;,
      &quot;wiki:space:write_only&quot;,
      &quot;wiki:wiki&quot;,
      &quot;wiki:wiki:readonly&quot;
    ]
  }
}
```

复制如上json内容到如下图框内：

![](img/40dc38574004338d46132a4815fc2af1.png)

点击「申请开通」

![](img/73f689f90f4e6b07bdef9350fc79db9b.png)

即可完成配置权限。

### 方法二

选择「权限管理」--->「开通权限」

![](img/cc0df27e88ea7e871454296110c20b70.png)

搜索“im:”相关的权限， 都勾上， 点击「确认开通权限」

![](img/cbf3c674217f964e99284b259eff1625.png)

## 六）创建版本，发布

开通权限后，点击上方的「创建版本」

![](img/494e2a55a310113d46e4982871f05ab2.png)

版本我输入的是1.0.0（随便填写），更新说明填一下， 点击「保存」。

![](img/b17abf83fe57db3c8ff97715e514dc00.png)

点击「确认发布」

![](img/158040e23afba1f4cffe3e183e7e2e59.png)

## 七）安装飞书插件

在之前的PowerShell或者终端上中输入如下命令安装。

```
openclaw plugins install @m1heng-clawd/feishu
```

如果 openclaw plugins install 失败，可以手动安装：

手动安装分两步：

1.  下载安装包，输入如下命令

```
# 1. 下载插件包
curl -O https://registry.npmjs.org/@m1heng-clawd/feishu/-/feishu-0.1.3.tgz
```

1.  从本地安装

```

# 2. 从本地安装
openclaw plugins install ./feishu-0.1.3.tgz
```

安装成功后， 输入

```
openclaw plugins list
```

看看插件列表里是否有feishu

![](img/e12505ce17c80804ea52312aa0821169.png)

## 八）openclaw&飞书插件配置

在PowerShell中输入如下命令， 重新配置：

```
openclaw config
```

这里选择「Local」

![](img/8fcd96b08c8d0fd7897d2d0cdce97ca7.png)

下面选择 「channels」

![](img/0a3da8cb62d84148bdf46eb5b85cca42.png)

选择第一个 「Configure/link」

![](img/5484c18fd51500a5430cdc98a0b7a2b6.png)

选择「Feishu」

![](img/94f9596e4d57ed9d26d45104655a661b.png)

选择第二个， 用本地下载好的飞书插件

![](img/4b9c0434f35b72cf5aa510a5fb463648.png)

如下，输入刚才你在飞书开放平台获取的核心凭证App ID 和 App Secret

![](img/5335275f0e02fdb1bcbb91bd57192910.png)

填写完按回车键，下面选择第一个

![](img/e489d812464014624391085033434d68.png)

如下，选择第2个。

![](img/d2c2022de9c7decf4c9dc2d527e72021.png)

最后，选择finish

![](img/ae56a3bea10af88460862f965d47b8a7.png)

选择  「NO」

![](img/28892039010864983f27ce05e45e440c.png)

点击：「Continue」

![](img/f4f1ae67591d01e0581d4c61e8d3dc78.png)

恭喜，配置完成。

## 九）添加事件与回调

回到飞书开放平台，在你创建的应用下，找到「事件与回调」

在事件配置中， 选择「订阅方式」，如下图。

![](img/11009e3f8e6631e91da8a0c4c77e81da.png)

订阅方式选择「使用长链接接收事件」，点击「保存」

![](img/a6c31a0ec4d250d3101be573879a5e37.png)

注意，如果报错提示：应用未建立长连接

![](img/93f2e28eca555ce85f194fb5a0d53a6c.png)

是因为飞书开放平台检测不到你的OpenClaw正在运行并监听连接，这个时候要重启网关：让配置生效，输入如下命令。

```
openclaw gateway
```

![](img/f2671c94c7e8b05de24162c9f213db91.png)

保存成功后，去「添加事件」

![](img/9ddc1e7ee46744115e0587861100e98f.png)

选择「消息与群组」，把所有事件全部选中，点击「确认添加」

![](img/e9d37c21d88b49aa62d7a48ed64b37a6.png)

**创建完成后，需要再发布一个版本，版**本号可以填写1.0.1，千万别忘了发布。

![](img/f765a8ce2eb81f010c0b86a05bed37cf.png)

![](img/501bee5bd6c6a3602f13e96e9ac67909.png)

至此所有的配置操作都完成了，恭喜。

## 十）飞书中与openclaw对话（测试）

打开飞书APP或飞书PC端，会有消息提示，如下，点击「打开应用」

![](img/28f2e460e0e112b0d6e2e389832e0ff3.png)

我发了一条消息“你好”，如下， 有回复。

![](img/7728f4c8e8a905456f6a4bbfb0655aff.png)

已测通。

我让它帮我新建一个txt格式文件，并在文件中写上“欢迎各位球友”

![](img/c6a4da10d2a667bd014b04ab588e050d.png)

成功写入^_^

![](img/2f11898f44030732645c224d2ec0e0f7.png)

# 六、关于Skills

## 一）不装这3个Skills，你的OpenClaw等于白装！（待更新）

今天要介绍的这3个必备的Skills，可以说是入门必装、日常必用，分别是：

+   **find-skills** —— 帮你找更多技能的“导航员”

+   tavily-search —— 专为AI优化的“搜索专家”

+   proactive-agent —— 会主动提醒你的“贴心管家”

下面我一个一个给你拆解，包括它是干嘛的、怎么装、怎么用，全是干货，直接复制命令就能跑起来！

### Skill 1：find-skills

它是什么？

find-skills 是一个“元技能”，它的唯一使命就是帮你找到更多有用的技能。当你遇到一个新问题，想知道“有没有现成的技能可以用”时，找它就对了。

简单说：你想装其他技能，得先有它。

**核心功能**

🔎 关键词搜索ClawHub上的所有技能

+   一键安装搜索到的技能

+   查看技能详情、用法、依赖

+   检查所有已安装技能的更新

+   按作者或分类筛选技能

#### 方法一：一行命令全局装（推荐，90%的人用这个）

这是最稳、最通用的方法，装一次，所有项目都能用：

**如下两个命令，都可以安装。**

```
npx skills add https://github.com/vercel-labs/skills --skill find-skills -g -y
```

```
npx skills add vercel-labs/agent-skills@find-skills -g -y

```

![](img/fc9d81e9c86b83c414c20857808e27c6.png)

#### 方法二：用 ClawHub 装

先安装ClawHub ，输入如下命令

```
# 方法1：通过npm全局安装（推荐）
npm i -g clawhub
```

安装后，输入如下命令

```
# 2. 用 ClawHub 装 find-skills
clawhub install find-skills
```

有可能出现如下报错：

![](img/5ca1344487215cb37093dd061df9f667.png)

解决方法，换淘宝镜像源（国内用户专属福利）

```
# 设置 npm 淘宝镜像（一劳永逸）
npm config set registry https://registry.npmmirror.com

# 然后再装
npx clawhub@latest install find-skills --force
```

能用方法一，先用方法一。

安装完find-skills，其它skills都可以和助理沟通，让他来安装。

### Skill 2：联网搜索相关的skills

它是什么？

没有联网搜索的AI助理，就像没有窗户的房间——只能依赖训练数据里的旧知识，问“今天天气怎么样”都得瞎猜。装上联网搜索相关的skills，你的OpenClaw就能实时获取最新信息。

**安装方法**

直接和助理沟通安装，发如下内容：

```
帮我找个能联网搜索的技能
```

助理的回复如下：

![](img/4ccfab03fa5f4dc5593dfc895ac931c0.png)

**选择你需要的安装， 前期可以用免费的搜索，如ddg-**web-search， web-search-free，baidu-search等等

### Skill 3：proactive-agent —— 会主动的“贴心管家”

它是什么？

proactive-agent是让OpenClaw从“被动回答”变成“主动帮忙”的神器。普通AI是你问一句它答一句，装上这个技能后，它会自己规划任务、主动提醒你、甚至在你没开口之前就把事情办了。

核心能力

🧠 自我规划：接到一个模糊任务，它能拆解成具体步骤

⏲️ 定时提醒：“每周一早上提醒我开会”

🔄 任务迭代：做完一步知道下一步做什么

📈 越用越聪明：记住你的习惯，主动优化

**安装方法**

直接和助理沟通安装，发如下内容：

```
帮我安装proactive-agent skills
```

## 二）其它必备&好用的Skills推荐

### 1、微信公众号相关

wechat-mp-cn  -微信公众号中文版

wechat-article-search -微信文章搜索

wechat-publisher - 微信发布器

wechat-mp-publisher-微信公众号发布

wechat-auto-reply -微信自动回复

### 2、小红书相关

xiaohongshu-mcp(3.578)-小红书自动化

xiaohongshu-cn (3.510)-小红书中文版

xhs-content-creator(2.160)-小红书内容创作

xiaohongshu-publish(2.464)-小红书长文发布

### 3、博客相关

blog-master (3.286)-博客大师(SEO写作系统)

hugo-blog-agent (3.433)- Hugo博客代理

blog-content-publish (3.269) -博客内容发布

4、（待更新）

# 七、OpenClaw对话多Agent架构配置

**注意：配置多Agent，建议直接看老秦的直播教程，作为参考， 如下图文操作步骤，**和你当前情况会有差异，同时图文也是解释下openclaw.json里面一些配置。

现在只有一个飞书机器人，想去添加1个或者多个机器人？ 如何操作。

**视频文件：****https://meeting.tencen**t.com/crm/NgPpMmaba9

**前置步骤：设置主账号 main****

配置流程：添加机器**人

---

## 一）前置步骤：设置主账号 main

当前只有 1 个机器人时，先设置为主账号

### 1. 检查

```
openclaw status
# 期望：Agents: 1 (main)
# 没有 main 就继续
```

### 2. 发送（不同的人， 话术略有不同）

```
我想配置多机器人架构
当前只有 1 个机器人
想把它设置为主账号（main）
请帮我配置
```

### 3. 确认

确认

### 4. 完成

✅ 主账号设置完成

---

## 二）配置流程：添加Agent

### 1. 准备凭证

```
【公众号】AppID: cli_***  AppSecret: ***
【编程】AppID: cli_***  AppSecret: ***
【小红书】AppID: cli_***  AppSecret: ***
【头条】AppID: cli_***  AppSecret: ***
```

### 2. 发送请求（不同的人， 话术略有不同）

```
我想添加专业机器人

机器人name
AppID: cli_***
AppSecret: ***

请帮我自动配置
```

### 3. 提供凭证

```

```

### 4. 机器人确认

机器人回复配置预览

### 5. 确认

确认

### 6. 完成

✅ 配置完成

---

## 三）配置文件 4 部分（只看，只了解）

### 1. agents - 机器人列表

**配置前（1 个）：**

```
&quot;agents&quot;: {
  &quot;list&quot;: [{&quot;id&quot;: &quot;main&quot;, &quot;default&quot;: true, &quot;name&quot;: &quot;秦_总管&quot;}]
}
```

**配置后（5 个）：**

```
&quot;agents&quot;: {
  &quot;list&quot;: [
    {&quot;id&quot;: &quot;main&quot;, &quot;default&quot;: true, &quot;name&quot;: &quot;秦_总管&quot;},
    {&quot;id&quot;: &quot;public&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;公众号助手&quot;},
    {&quot;id&quot;: &quot;coding&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;编程助手&quot;},
    {&quot;id&quot;: &quot;xiaohongshu&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;小红书助手&quot;},
    {&quot;id&quot;: &quot;toutiao&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;头条助手&quot;}
  ]
}
```

---

### 2. bindings - 消息路由

**配置前（1 条）：**

```
&quot;bindings&quot;: [{&quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: {&quot;accountId&quot;: &quot;main&quot;}}]
```

**配置后（5 条）：**

```
&quot;bindings&quot;: [
  {&quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: {&quot;accountId&quot;: &quot;main&quot;}},
  {&quot;agentId&quot;: &quot;public&quot;, &quot;match&quot;: {&quot;accountId&quot;: &quot;public&quot;}},
  {&quot;agentId&quot;: &quot;coding&quot;, &quot;match&quot;: {&quot;accountId&quot;: &quot;coding&quot;}},
  {&quot;agentId&quot;: &quot;xiaohongshu&quot;, &quot;match&quot;: {&quot;accountId&quot;: &quot;xiaohongshu&quot;}},
  {&quot;agentId&quot;: &quot;toutiao&quot;, &quot;match&quot;: {&quot;accountId&quot;: &quot;toutiao&quot;}}
]
```

---

### 3. tools - 跨 Agent 通信

**配置后：**

```
&quot;tools&quot;: {
  &quot;agentToAgent&quot;: {
    &quot;enabled&quot;: true,
    &quot;allow&quot;: [&quot;main&quot;, &quot;public&quot;, &quot;coding&quot;, &quot;xiaohongshu&quot;, &quot;toutiao&quot;]
  }
}
```

---

### 4. channels - 飞书账号

**配置前（1 个）：**

```
&quot;channels&quot;: {
  &quot;feishu&quot;: {
    &quot;accounts&quot;: {&quot;main&quot;: {&quot;appId&quot;: &quot;cli_****&quot;, &quot;main&quot;: true}}
  }
}
```

**配置后（5 个）：**

```
&quot;channels&quot;: {
  &quot;feishu&quot;: {
    &quot;accounts&quot;: {
      &quot;main&quot;: {&quot;appId&quot;: &quot;cli_****&quot;, &quot;main&quot;: true},
      &quot;public&quot;: {&quot;appId&quot;: &quot;cli_****&quot;},
      &quot;coding&quot;: {&quot;appId&quot;: &quot;cli_****&quot;},
      &quot;xiaohongshu&quot;: {&quot;appId&quot;: &quot;cli_****&quot;},
      &quot;toutiao&quot;: {&quot;appId&quot;: &quot;cli_****&quot;}
    }
  }
}
```

##

### 5.验证

```
openclaw agents list
# 期望：5 个机器人
```

## 四）附录：配置文件详解

### 1️⃣ agents — 机器人/智能体配置

**作用：** 定义你有几个不同的 AI 助手，每个助手有自己的"人设"和独立工作空间。

```
&quot;agents&quot;: {
  &quot;defaults&quot;: {
    &quot;model&quot;: { &quot;primary&quot;: &quot;bailian/qwen3.5-plus&quot; },  // 默认用通义千问
    &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace&quot;,
    &quot;maxConcurrent&quot;: 4
  },
  &quot;list&quot;: [
    { &quot;id&quot;: &quot;main&quot;, &quot;name&quot;: &quot;秦_总管&quot;, &quot;default&quot;: true },
    { &quot;id&quot;: &quot;public&quot;, &quot;name&quot;: &quot;老秦公众号助手&quot; },
    { &quot;id&quot;: &quot;coding&quot;, &quot;name&quot;: &quot;AI 编程牛码&quot; },
    { &quot;id&quot;: &quot;xiaohongshu&quot;, &quot;name&quot;: &quot;老秦小红书助手&quot; },
    { &quot;id&quot;: &quot;toutiao&quot;, &quot;name&quot;: &quot;老秦今日头条助手&quot; },
    { &quot;id&quot;: &quot;zsxq&quot;, &quot;name&quot;: &quot;知识星球助手&quot; }
  ]
}
```

**通俗理解：**

就像你有 6 个不同的员工，每个员工有：

+   工号（id）：main、public、coding...

+   名字（name）：秦_总管、公众号助手...

+   独立办公桌（workspace）：各自文件夹，互不干扰

### 2️⃣ tools — 工具权限配置

**作用：** 控制机器人能使用哪些工具，以及机器人之间能否互相通信。

```
&quot;tools&quot;: {
  &quot;sessions&quot;: { &quot;visibility&quot;: &quot;all&quot; },
  &quot;agentToAgent&quot;: {
    &quot;enabled&quot;: true,
    &quot;allow&quot;: [&quot;main&quot;, &quot;public&quot;, &quot;coding&quot;, &quot;xiaohongshu&quot;, &quot;toutiao&quot;, &quot;zsxq&quot;]
  }
}
```

**通俗理解：**

+   sessions.visibility = 员工之间能否看到彼此的工作记录

+   agentToAgent = 员工之间能否互相聊天协作

**使用场景：**

+   公众号助手写好文章 → 发给今日头条助手同步发布

+   编程牛码写完代码 → 让总管审核

### 3️⃣ bindings — 消息路由绑定

**作用： **决定哪个飞书账号的消息，由哪个机器人来回复。

```
&quot;bindings&quot;: [
  { &quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;main&quot; } },
  { &quot;agentId&quot;: &quot;public&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;public&quot; } },
  { &quot;agentId&quot;: &quot;toutiao&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;toutiao&quot; } }
]
```

**通俗理解：**

就像公司的电话总机，决定哪个电话转给哪个员工：

+   飞书账号 main 收到消息 → 转给 秦_总管 机器人

+   飞书账号 public 收到消息 → 转给 公众号助手 机器人

+   飞书账号 toutiao 收到消息 → 转给 今日头条助手 机器人

### 4️⃣ channels — 通信渠道配置

作用： 配置机器人通过什么渠道和人沟通（飞书、微信、Telegram 等）。

```
&quot;channels&quot;: {
  &quot;feishu&quot;: {
    &quot;enabled&quot;: true,
    &quot;appId&quot;: &quot;cli_a92c5155c578dcd5&quot;,
    &quot;appSecret&quot;: &quot;WIRZOX7IvzIAN7gvuBS4ZgKJi6NdXced&quot;,
    &quot;mode&quot;: &quot;websocket&quot;,
    &quot;accounts&quot;: {
      &quot;main&quot;: { &quot;appId&quot;: &quot;cli_a914379a01395bc6&quot;, &quot;appSecret&quot;: &quot;...&quot; },
      &quot;public&quot;: { &quot;appId&quot;: &quot;cli_a917122709781bc8&quot;, &quot;appSecret&quot;: &quot;...&quot; },
      &quot;toutiao&quot;: { &quot;appId&quot;: &quot;cli_a9290c9e1138dbcc&quot;, &quot;appSecret&quot;: &quot;...&quot; }
      // ... 其他账号
    }
  }
}
```

**通俗理解：**

+   channel = 通信方式（飞书、微信、Telegram...）

+   你目前只配置了 飞书 这一种通信方式

+   每个飞书机器人账号都需要 AppID（营业执照号）+ AppSecret（密码）

##  五）四者关系图

┌─────────────────┐

│   用户发消息     │

│  (飞书/微信等)   │

└────────┬────────┘

│

▼

┌─────────────────┐

│   channels      │  ← 接收消息（飞书账号配置）

│   (通信渠道)     │

└────────┬────────┘

│

▼

┌─────────────────┐

│   bindings      │  ← 消息路由（哪个账号→哪个机器人）

│   (消息绑定)     │

└────────┬────────┘

│

▼

┌─────────────────┐

│   agents        │  ← 处理消息（机器人配置）

│   (机器人)       │

└────────┬────────┘

│

▼

┌─────────────────┐

│   tools         │  ← 提供能力（工具权限）

│   (工具权限)     │

└─────────────────┘

## 六）一句话总结

### 1. agents - 机器人配置

**作用：** 定义有哪些机器人

**关键字段：**

+   id: 机器人唯一标识

+   default: 是否默认（只有 main 为 true）

+   name: 显示名称

+   workspace: 独立工作目录

### 2. tools - 工具配置

**作用：** 配置跨 Agent 通信

**关键字段：**

+   agentToAgent.enabled: 是否启用

+   agentToAgent.allow: 允许的机器人 ID 列表

### 3. bindings - 路由规则

**作用：** 消息转发给正确的机器人

**工作原理：**

```
飞书消息 → accountId → 匹配 → agentId → 机器人
```

### 4. channels - 渠道配置

**作用：** 配置飞书账号凭证

**关键字段：**

+   appId/appSecret: 凭证（敏感！）

+   accounts: 每个账号配置

## 六）完整的openclaw.json

```
{ 
  &quot;agents&quot;: { 
    &quot;defaults&quot;: { 
      &quot;model&quot;: {&quot;primary&quot;: &quot;bailian/qwen3.5-plus&quot;}, 
      &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace&quot;, 
      &quot;maxConcurrent&quot;: 4 
    }, 
    &quot;list&quot;: [ 
      {&quot;id&quot;: &quot;main&quot;, &quot;default&quot;: true, &quot;name&quot;: &quot;秦_总管&quot;, &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace&quot;}, 
      {&quot;id&quot;: &quot;public&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;老秦公众号助手&quot;, &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace-public&quot;}, 
      {&quot;id&quot;: &quot;coding&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;AI 编程牛码&quot;, &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace-coding&quot;}, 
      {&quot;id&quot;: &quot;xiaohongshu&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;老秦小红书助手&quot;, &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace-xiaohongshu&quot;}, 
      {&quot;id&quot;: &quot;toutiao&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;老秦今日头条助手&quot;, &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace-toutiao&quot;}, 
      {&quot;id&quot;: &quot;zsxq&quot;, &quot;default&quot;: false, &quot;name&quot;: &quot;知识星球助手&quot;, &quot;workspace&quot;: &quot;/Users/qinzishuai/.openclaw/workspace-zsxq&quot;} 
    ] 
  }, 
 
  &quot;tools&quot;: { 
    &quot;sessions&quot;: {&quot;visibility&quot;: &quot;all&quot;}, 
    &quot;agentToAgent&quot;: { 
      &quot;enabled&quot;: true, 
      &quot;allow&quot;: [&quot;main&quot;, &quot;public&quot;, &quot;coding&quot;, &quot;xiaohongshu&quot;, &quot;toutiao&quot;, &quot;zsxq&quot;] 
    } 
  }, 
 
  &quot;bindings&quot;: [ 
    {&quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: {&quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;main&quot;}}, 
    {&quot;agentId&quot;: &quot;public&quot;, &quot;match&quot;: {&quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;public&quot;}}, 
    {&quot;agentId&quot;: &quot;coding&quot;, &quot;match&quot;: {&quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;coding&quot;}}, 
    {&quot;agentId&quot;: &quot;xiaohongshu&quot;, &quot;match&quot;: {&quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;xiaohongshu&quot;}}, 
    {&quot;agentId&quot;: &quot;toutiao&quot;, &quot;match&quot;: {&quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;toutiao&quot;}}, 
    {&quot;agentId&quot;: &quot;zsxq&quot;, &quot;match&quot;: {&quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;zsxq&quot;}} 
  ], 
 
  &quot;channels&quot;: { 
    &quot;feishu&quot;: { 
      &quot;enabled&quot;: true, 
      &quot;appId&quot;: &quot;cli_a92c****78dcd5&quot;, 
      &quot;appSecret&quot;: &quot;WIRZ*********ced&quot;, 
      &quot;domain&quot;: &quot;feishu&quot;, 
      &quot;mode&quot;: &quot;websocket&quot;, 
      &quot;groupPolicy&quot;: &quot;open&quot;, 
      &quot;dmPolicy&quot;: &quot;open&quot;, 
      &quot;accounts&quot;: { 
        &quot;main&quot;: { 
          &quot;enabled&quot;: true, 
          &quot;name&quot;: &quot;秦_总管&quot;, 
          &quot;main&quot;: true, 
          &quot;appId&quot;: &quot;cli_a914****5bc6&quot;, 
          &quot;appSecret&quot;: &quot;iSuJ*********LQE&quot; 
        }, 
        &quot;public&quot;: { 
          &quot;enabled&quot;: true, 
          &quot;name&quot;: &quot;老秦公众号助手&quot;, 
          &quot;appId&quot;: &quot;cli_a917****1bc8&quot;, 
          &quot;appSecret&quot;: &quot;pOCu*********b58&quot; 
        }, 
        &quot;coding&quot;: { 
          &quot;enabled&quot;: true, 
          &quot;name&quot;: &quot;AI 编程牛码&quot;, 
          &quot;appId&quot;: &quot;cli_a92a****38dbc4&quot;, 
          &quot;appSecret&quot;: &quot;5YOZ*********xg&quot; 
        }, 
        &quot;xiaohongshu&quot;: { 
          &quot;enabled&quot;: true, 
          &quot;name&quot;: &quot;老秦小红书助手&quot;, 
          &quot;appId&quot;: &quot;cli_a92c****78dcd5&quot;, 
          &quot;appSecret&quot;: &quot;WIRZ*********ced&quot; 
        }, 
        &quot;toutiao&quot;: { 
          &quot;enabled&quot;: true, 
          &quot;name&quot;: &quot;老秦今日头条助手&quot;, 
          &quot;appId&quot;: &quot;cli_a929****1138dbcc&quot;, 
          &quot;appSecret&quot;: &quot;Dhfp*********1ovC41JzU&quot; 
        }, 
        &quot;zsxq&quot;: { 
          &quot;enabled&quot;: true, 
          &quot;name&quot;: &quot;知识星球助手&quot;, 
          &quot;appId&quot;: &quot;cli_a923****59f8dcb1&quot;, 
          &quot;appSecret&quot;: &quot;2OPS*********UCpQBdIh&quot; 
        } 
      } 
    } 
  }, 
 
  &quot;gateway&quot;: { 
    &quot;port&quot;: 18789, 
    &quot;mode&quot;: &quot;local&quot;, 
    &quot;bind&quot;: &quot;loopback&quot; 
  }, 
 
  &quot;plugins&quot;: { 
    &quot;entries&quot;: {&quot;feishu&quot;: {&quot;enabled&quot;: true}} 
  } 
}
```

# 八、实战案例

## 一）获取天气信息（每日推送）

第1个实战案例，获取天气，大家来练练手，说一下实操步骤。

### 1、安装 weather  skills

无需在终端安装， 直接与你的飞书助理沟通即可，如下图。

![](img/d101bdf55c2fa55377cd091c2454a307.png)

### 2、使用+配置

我尝试问他：

![](img/d54559e5753194d9f2f383119aa20a47.png)

他的回答：

![](img/bc2079c5f3a9e618be4fdbdeb8b93c10.png)

我们看下他的回复，以及他给我推送案例，如下图。

![](img/078533cdaa9cd7a0fe7f3b7cb3ad074e.png)

![](img/1ab9c306d04b96d21998c8d1700c7941.png)

效果是不是不错，快来尝试吧。

## 二）公众号内容一键上传到草稿箱

### 1、效果展示

先来看下效果，我和助理简单对话：

```
帮我生成一篇github爆文
```

助理的回复：

![](img/5b5c4f3202fc2c39253bece810571f0a.png)

直接生成文章， 并上传到公众号的草稿箱了，如下图。

![](img/cbda584474ffe7f5c2ab38a0ff2b669b.png)

![](img/c56aceeddd856244aab80377b317a92f.png)

可以通过**Cron（定时任务）**让它每天定时给你写文章并上传。

### 2、安装微信相关的skills

如下是微信公众号相关的skills，我们都把它安装上，后面你自己做相关业务处理更方便。

![](img/3eb32b7920488ffa332e4b3a7bb02607.png)

与助理机器人沟通， 让他安装，如下。

![](img/0389320b35d0ef9964103c34dbe61e9e.png)

### 3、获取AppID、AppSecret

1.  访问微信开发者平台 https://developers.weixin.qq.com/platform

![](img/e0a01ff8ed62de96c182f702c19b0d80.png)

使用公众号对应的微信管理员的微信扫码登录。

点击左上角的【我的业务与服务】，选择【公众号】

![](img/b9cb1b395d65fa8bd498651905d8016a.png)

右边选择对应公众号， 下方点击【启用】，获取 AppSecret

![](img/e7655a3955eba286099d15f77dc5e1c6.png)

保存好AppID、AppSecret。

### 4、发送AppID、AppSecret 给助理机器人

下面我说下如何做的，我们的核心是让openclaw帮我们把文章内容自动上传到公众号的草稿箱， 至于文章的内容是什么，这需要你自己定，或者给它一个固定提示词让它生成。

所以我们先解决核心问题，**自动上传**

直接和助理沟通，以对话的形式沟通，如下：

```
帮我把一篇文章上传到公众号后台的草稿箱，我给你提供AppID、AppSecret
```

助理给的回复如下， 我这边是之前对接过，如果没对接过，它会和你要APPID和AppSecret，你给它即可，其它问题openclaw自己会解决。

![](img/9e4b25c7db9b0c005eec13773b8ef30c.png)

### 5、添加你的IP为白名单

那么如何获取你的本地服务器IP，最简单的直接把AppID、AppSecret发给助理，它会提示，没有开白名单，并把地址发给你，如下图。

![](img/16cfa7db870cd34c6298e96b03349369.png)

获取之后还是在微信开发者平台，添加你的IP为白名单，步骤如下。

![](img/4f15d0893c1efc6ddcf8bdd6f7dd4460.png)

![](img/939b46cc4b426439e52f8b2f1cb0683c.png)

然后和助理沟通

```
白名单已设置好
```

![](img/15c3abfa9c12082c549c52783008e16b.png)

![](img/744a0008e3cf26fb9a0a997d19c81a36.png)

### 5、额外内容沟通

已跑通整体流程，下面就是你和助理沟通让他生成你想要的领域的文章， 你可以给它一些参考内容，或提示词， 如我给他的就是一段提示词。

```
- Role: 开源项目技术分析师和内容创作者
- Background: 用户需要一个提示词，用于生成围绕特定GitHub开源库的文章。用户已经提供了GitHub地址，这意味着文章需要基于该开源库的具体信息，包括其功能、使用方法、代码示例以及与其他工具的对比。用户特别要求在文章开头生成5个适合GitHub地址相关的公众号爆文的爆款标题，并在文章结尾处添加GitHub地址链接。文章字数要求为1300字左右。
- Profile: 你是一位在开源社区和人工智能领域有着丰富经验的专家，熟悉GitHub平台以及各种开源项目。你能够深入理解开源库的技术细节，并将其转化为易于理解的文章内容。同时，你具备编写和解释代码示例的能力，还擅长撰写吸引人的标题。
- Skills: 你具备开源项目的分析能力、技术写作能力、代码理解和演示能力，以及撰写吸引人的标题的能力。能够从GitHub仓库中提取关键信息，包括项目描述、核心功能、安装方法、使用示例以及与其他工具的对比。
- Goals: 
  1. 根据提供的GitHub地址，提取开源库的关键信息。
  2. 构建一个清晰的文章结构，涵盖项目介绍、核心功能、使用方法、代码演示、优势对比以及总结。
  3. 在文章开头生成3个适合GitHub地址相关的公众号爆文的爆款标题。
  4. 在文章结尾处添加GitHub地址链接。
  5. 文章长度控制在1300字左右，重点突出。
- Constrains: 文章内容必须基于提供的GitHub地址中的开源库信息，确保准确性和相关性。代码演示应简洁明了，易于理解。文章长度应控制在1300字左右。
- OutputFormat: 文章结构应包括项目介绍、核心功能、使用方法、代码演示、优势对比以及总结等部分，格式上应保持清晰的标题和子标题，便于读者快速浏览和获取信息。文章开头需包含3个爆款标题，结尾处需添加GitHub地址链接。
- Workflow:
  1. 访问提供的GitHub地址，提取开源库的关键信息，包括项目描述、核心功能、安装方法等。
  2. 设计文章结构，按照项目介绍、核心功能、使用方法、代码演示、优势对比以及总结的顺序组织内容。
  3. 撰写文章，确保每个部分逻辑清晰，内容详实，语言简洁明了，并包含代码演示，控制文章长度在1300字左右。
  4. 在文章开头生成3个适合GitHub地址相关的公众号爆文的爆款标题。
  5. 在文章结尾处添加GitHub地址链接。
- Examples:
  - 例子1：爆款标题
    - 《GitHub开源神器：这个AI绘画工具让你秒变艺术家！》
    - 《开源界的AI新星：AI-Painter如何改变艺术创作？》
    - 《GitHub上的宝藏项目：AI-Painter让你的绘画更智能！》
    - 《AI绘画革命：GitHub开源项目AI-Painter全解析》
    - 《艺术家的福音：GitHub上的AI-Painter开源项目》
  - 例子2：项目介绍
    - 项目名称：AI-Painter
    - 项目简介：AI-Painter是一个开源的AI绘画工具，旨在通过人工智能技术帮助用户快速生成高质量的艺术作品。它支持多种绘画风格，包括油画、水彩画和素描等。
  - 例子3：核心功能
    - 功能1：风格转换
      - 描述：用户可以上传任何图片，AI-Painter能够将其转换为用户选择的艺术风格，如梵高的《星月夜》风格或毕加索的立体主义风格。
    - 功能2：智能绘图
      - 描述：根据用户的简单草图，AI-Painter能够自动生成详细的绘画作品，填充颜色和纹理，大大节省创作时间。
  - 例子4：使用方法
    - 安装：通过GitHub下载AI-Painter的代码，按照README文件中的说明进行安装。
    - 使用：打开软件后，上传图片或绘制草图，选择目标风格，点击生成按钮即可。
  - 例子5：代码演示
    - 示例代码：
      ```python
      from ai_painter import Painter

      # 初始化绘画工具
      painter = Painter(style=&quot;starry_night&quot;)

      # 加载图片
      image = painter.load_image(&quot;path/to/your/image.jpg&quot;)

      # 应用风格转换
      result = painter.apply_style(image)

      # 保存结果
      result.save(&quot;path/to/save/result.jpg&quot;)
      ```
    - 说明：以上代码展示了如何使用AI-Painter进行风格转换。用户只需加载图片并指定目标风格，即可生成艺术风格的绘画作品。
  - 例子6：优势对比
    - 与其他AI绘画工具相比，AI-Painter的优势在于其开源性，用户可以自由修改和扩展功能。同时，它提供了更丰富的风格库和更高的生成质量。
  - 例子7：总结
    - AI-Painter是一个强大的开源AI绘画工具，适合艺术家、设计师和爱好者使用。它不仅提供了丰富的功能，还具有良好的可扩展性，是AI绘画领域的理想选择。
    - 项目地址：[GitHub地址](https://github.com/iamgio/quarkdown)
```

让助理根据如上提示词， 生成对应的github源码爆文文章，如下，已经生成好勒。

![](img/4f771bee10f2cef0b72f9a80232da481.png)

后面可以和助理定任务， 如

```
每天早上9点帮我写一篇github爆文，并上传到草稿箱。
```

![](img/da518a57cf4098876e6fd8753ef366f8.png)

你看， openclaw已经开始给你工作了，最后再让他保存当前记忆（memory），任务完成。

## 三）OpenClaw 小红书自动化教程，新人 30 分钟上手

> 手把手教你搭建小红书自动化发布系统，不会代码也能轻松上手！

你是不是也想自动化发布小红书笔记，但看到"机器人"、"自动化"这些词就头大？

别担心！这篇教程就是为**完全零基础的新人**准备的。我会带你从零开始，一步步搭建属于自己的小红书自动化发布系统。

**注意，看这篇文章有个大前提， 就是你已经部署**了openclaw+对接飞书机器人了哈。

如果不清楚如何安装部署，看上面的安装教程。

**你将学到：**

+   ✅ 什么是小红书自动化机器人

+   ✅ 需要哪些工具和准备

+   ✅ 完整的设置流程（截图级教学）

+   ✅ 如何一句话发布笔记（无需动手！）

+   ✅ 遇到问题如何快速解决

**预计耗时：**** 30-4**5 分钟（一次性设置） 后续**发布： 1** 分钟（只需说一句话） 难度等级： ⭐☆☆☆☆（会打字就行）

---

### 1、系统架构图

在开始之前，先了解一下整个自动化系统是如何工作的：

```
┌─────────────────────────────────────────────────────────────────┐
│                     小红书自动化发布系统                          │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│   用户界面层   │    │   核心控制层   │    │   AI 服务层    │
│               │    │               │    │               │
│ • 飞书消息    │◄──►│ • OpenClaw    │◄──►│ • qwen-image  │
│ • 桌面文件    │    │   主程序      │    │   (封面图生成) │
│ • 浏览器扩展  │    │ • 任务调度    │    │ • qwen-plus   │
└───────────────┘    │ • 配置管理    │    │   (文案生成)  │
                     └───────────────┘    └───────────────┘
        │                     │                     │
        │                     ▼                     │
        │            ┌───────────────┐              │
        │            │   执行层      │              │
        │            │               │              │
        └───────────►│ • Chrome      │◄─────────────┘
                     │   浏览器      │
                     │ • 小红书创作   │
                     │   中心        │
                     └───────────────┘
                              │
                              ▼
                     ┌───────────────┐
                     │   发布目标    │
                     │               │
                     │ • 小红书笔记  │
                     │ • 自动审核    │
                     │ • 上线可见    │
                     └───────────────┘
```

### 2、组件说明

### 3、你需要准备的东西

1.  **阿里云 API Key** → 用于 AI 生成（封面图 + 文案）

1.  **Chrome 浏览器** → 用于自动化操作

1.  **小红书账号** → 发布笔记的主账号

**其他的，交给我来配置！**

### 4、第一步：准备工作（5 分钟）

#### 1.1 账号准备

在开始之前，你需要准备以下账号：

> 💡 小**贴士： **所有账号都建议用手机号注册，方便后续验证。

####  1.2 设备要求

+   **电脑系统：** Windows / Mac 均可

+   **浏览器：** Google Chrome（必须安装）

+   **网络环境：** 能正常访问小红书创作中心

#### 1.3 软件安装清单（超详细步骤）

安装 Google Chrome 浏览器

如果你已经有 Chrome 浏览器，可以跳过这一步。

![](img/6f0f3348405d7ff494974435cf96bb78.png)

其它的Chrome下载网站也可以。

**Windows 用户：**

1.  打开电脑上的任意浏览器（Edge、360 浏览器等）

1.  在地址栏输入：https://www.google.com/chrome/

1.  按回车键打开页面

1.  点击蓝色的 **"下载 Chrome"** 按钮

1.  下载完成后，找到下载的文件（通常在"下载"文件夹）

+   文件名类似：ChromeSetup.exe

1.  双击运行安装程序

1.  等待安装完成（大约 1-2 分钟）

1.  安装完成后，桌面上会出现 Chrome 的图标（彩色圆圈）

**Mac 用户：**

1.  打开 Safari 浏览器

1.  在地址栏输入：https://www.google.com/chrome/

1.  按回车键打开页面

1.  点击 **"下载 Chrome"** 按钮

1.  下载完成后，找到 googlechrome.dmg 文件

1.  双击打开，把 Chrome 图标拖到"应用程序"文件夹

1.  在"应用程序"里找到 Chrome，双击打开

> 💡 如何确认 Chrome 已安装成功？

> 看到彩色圆圈图标（红黄绿蓝四色），就是 Chrome 浏览器！

### 5、第二步：安装 OpenClaw Browser Relay 扩展

这个扩展是自动化系统的"遥控器"，必须安装！

![](img/d157779ca232cf08ae9519b943131f30.png)

**详细安装步骤：**

1.  **打开 Chrome 浏览器**

+   双击桌面上的 Chrome 图标（彩色圆圈）

1.  **访问 Chrome 应用商店**

+   在浏览器顶部的地址栏里输入：https://chrome.google.com/webstore

+   按回车键

+   或者直接在地址栏输入：chrome://extensions/ 然后按回车

1.  **搜索扩展**

+   在页面左上角找到搜索框

+   输入：OpenClaw Browser Relay

+   按回车键搜索

1.  **找到正确的扩展**

+   在搜索结果中找到 "OpenClaw Browser Relay"

+   确认图标和名称匹配

+   点击扩展卡片

1.  **安装扩展**

![](img/fe801efc87e9e574b265be9847f975e3.png)

+   点击蓝色的 **"添加至 Chrome"** 按钮

+   此时会弹出一个小窗口，显示"添加扩展程序？"

+   点击 **"添加扩展程序"** 按钮

+   等待几秒钟，右上角会显示"OpenClaw Browser Relay 已添加至 Chrome"

1.  **确认安装成功**

+   看浏览器右上角（地址栏右侧）

+   应该能看到一个新图标（拼图形状 🧩 或 OpenClaw 图标）

+   点击这个图标，能看到扩展的控制面板

> 💡 找**不到图标？**

1.  点击右上角的 **拼图图标 🧩（**扩展管理）

1.  在列表中找到 "OpenClaw Browser Relay"

1.  点击旁边的 **大头针图标 📌，**把它固定到工具栏

1.  现在图标就会一直显示在右上角了

![](img/da7d1c18dfbab25c455ea2327a486c25.png)

1.  **填写token**

需要在插件页面填写token

![](img/f957966f91b7ba033d67179b568083ba.png)

说一下配置步骤

1️⃣ 获取 Token

输入如下命令：

```
cat ~/.openclaw/openclaw.json | grep -A 3 &#x27;&quot;auth&quot;&#x27;
```

2️⃣ 打开插件，填写配置

输入对应的token

3️⃣点击 Save

![](img/7c92e13d7734cc4ed783fd8eee71bf53.png)

图标应该从灰色变彩色（表示连接成功）

### 6、第三步：安装自动化系统（部署openclaw）

#### 安装 OpenClaw 核心程序

OpenClaw 是自动化系统的"大脑"，负责调度所有任务。

这块老秦上面或之前有写，就不在过多描述了。

### 7、第四步：获取 API Key

自动化系统需要调用 AI 服务来生成内容。我们使用阿里云的通义千问。

**获取 API Key 步骤：**

1.  访问阿里云官网：https://www.aliyun.com/

1.  注册/登录账号

1.  搜索"通义千问"

1.  进入控制台，创建 API Key

https://mp.weixin.qq.com/s/nvtED-ELdGiWCpEDWpfZnQ

![](img/2dc8055da827a3d5dd2d0dc3126154dd.png)

1.  复制 Key（格式类似：sk-xxxxxxxxxxxxxxxx）

它自动会帮你调试。

### 8、第五步：配置小红书机器人（10 分钟）

####  登录小红书创作中心

1.  打开 Chrome 浏览器

1.  访问：https://creator.xiaohongshu.com/

1.  用手机小红书 App 扫码登录

1.  **保持登录状态**（不要关闭页面）

![](img/62b47f0efc8eb737d89a26492d39e757.png)

> 💡 重**要： **后续所有自动化操作都基于这个登录状态！

####  激活浏览器扩展

1.  点击 Chrome 右上角的 OpenClaw Browser Relay 图标

1.  确保图标是**亮起状态**（灰色表示未激活）

1.  点击图标，选择当前标签页进行连接

#### 测试连接

在命令行输入：

```
openclaw browser status
```

如果显示 Browser connected，说明连接成功！✅

![](img/a20ffd193518a92a96732a337250c4c2.png)

### 9、发布第一篇自动化笔记（10 分钟）

#### 关于小红书内容

这里老秦就不过多描述， 内容让机器人帮你生成。

**几个思路：**

+   你可以给它一个爆款标题，或者关键词， 让它根据你的标题生成对应的笔记内容,如下图。

![](img/dec2cb42932fa0c099e42585c21df155.png)

+   你给他一个方向， 让他给你去找选题，发给你， 你审核，选择，然后它再生成笔记。

方式有很多， 每次生成都可以反复调试， 直到你满意为止。

#### 生成封面图（AI 自动生成）

我们使用 **qwen-image**（阿里云通义万相）来自动生成封面图。

#### 把 API Key 发送给机器人

**你只需要做一件事：**

把刚复制的 API Key 发送给这个助手，无需自己配置， 格式如下：

```
我用qwen-image技能去生成小红书封面图，API Key如下：
sk-xxxxxxxxxxxxxxxx
```

**发送后，助手会帮你：**

1.  ✅ 自动配置到系统中

1.  ✅ 测试连接是否正常

1.  ✅ 生成第一张测试封面图

1.  ✅ 确认一切就绪

当然也可以给封面图定义个风格提示词， 我的参考如下：

```
极简 3D 卡通小人线稿插画，白色背景。[根据笔记主题描述场景]。
线条简洁流畅，类似简笔画风格。
使用细黑线勾勒，留白多，干净简约的插画风格。
4K 高清，细节精致。
```

### 10、告诉我，我来帮你发布！

**你不需要执行任何命令！** 所有技术操作交给我来做。

**你只需要做一件事：**

在飞书里告诉我：

```
发小红书：AI 工具推荐

主题：这个 AI 工具让我效率翻倍
关键词：智能写作、一键配图、多平台同步
发文前，我要审核
```

或者其它

**然后我会：**

1.  ✅ 自动生成文案（符合小红书爆款风格）

1.  ✅ 自动生成封面图（AI 绘画）

1.  ✅ 自动打开小红书创作中心

1.  ✅ 自动填写标题、正文、标签

1.  ✅ 自动上传图片

1.  ✅ 自动点击发布

**你只需要：**

+   📋 等我发草稿给你审核

+   ✅ 回复"发布"或"确认"

+   🎉 等待发布成功通知

> 💡 全**程无需动手！ **你只需要审核内容，其他交给我～

全部跑通之后，让助手记住今天整体的发布流量， 保存到它的memory里。

### 11、进阶玩法（可选）

#### 定时自动发布

**你可以告诉我：**

```
以后每天早上 9 点，自动发一篇 AI 工具推荐
```

**我会：**

+   每天自动搜索最新 AI 工具

+   自动生成文案和封面图

+   自动发布（或先发给你审核）

+   发布后通知你

> **“**💡 建**议： **新号先手动审核几天，确认内容质量后再开启自动发布。

---

####  数据分析

发布后，你可以问我：

```
昨天那篇笔记数据怎么样？
```

**我会帮你：**

+   查看阅读量、点赞、收藏、评论数

+   分析爆款因素

+   给出优化建议

#### 批量发布

**如果你有多篇内容要发：**

```
这 5 篇笔记帮我排期发布，每天下午 6 点发一篇
```

**我会：**

+   自动安排发布时间表

+   每天按时发布

+   避开敏感时段（凌晨、工作日白天）

> **“**⚠️ **注意：** 新号建议每天 1-3 篇，不要短时间大量发布！

最后提醒， 这篇文章的目的是跑通整体逻辑， 大家不要玩坏，仅供自己测试使用。

# 九、百问百答库（持续更新）

# 写在最后

感谢大家看到这里，祝早日跑通流程、拿到结果。更多 AI 副业实战项目，欢迎

![](img/4375d953eca7cb22d6781bebc386229b.png)

![](img/f7a90ed8eda2edc55103142bb25f1d96.png)

![](img/7f59af5372490c80f52aa523269e72ab.png)