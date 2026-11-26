# 0 零基础玩转 OpenClaw：从部署到实战，这篇就够了

来源：https://ivsvk92wba4.feishu.cn/docx/KhxIdddY2oiQKWx2H4EcYJa4nGh

大家好，我是天津老秦，主攻 AI 副业变现与一人企业实践，同时也是自由职业者。近期已协助近百位朋友完成 OpenClaw 部署，并对接飞书机器人，搞定多 Agent 配置。特整理本教程，希望对你有帮助。

# 一、OpenClaw 基础介绍

## 一）OpenClaw 是什么工具

OpenClaw 是一款可自托管的 AI 网关，作用是把 WhatsApp、Telegram、Discord、iMessage 以及飞书等即时通讯平台和 AI 编程助手打通。把它部署到自己电脑上后，它就担任中间人，负责传递信息。

换句话说：OpenClaw 能让你在本机拥有一个能干实活的智能助手，而非仅限于网页对话的机器人。它能帮你操作文件、控制浏览器、发送消息、开展调研……仿佛电脑里来了一位数字员工。

![](img/52a50d4bb0e34eaa2ff41eb52adc22b9.png)

## 二）OpenClaw 能干什么

![](img/82f2538a74a050bad4c90ca980155780.png)

## 三）OpenClaw 的核心优势

+ 自行托管，隐私更有保障：网关部署在自有服务器上，聊天记录和接口密钥不会外泄  
+ 一次安装，多端通用：配置完成后，各类聊天软件都能共用同一个 AI  
+ 轻量上手快：单进程运行，无需复杂的微服务架构  
+ 支持插件扩展：官方未覆盖的平台，社区插件可以补充  
+ 原生支持 AI Agent：不止是大模型，还兼容工具调用、多轮交互和上下文记忆  

# 二、环境准备

开始之前，请先把 Node.js 与 Git 安装好。

## 一）安装 Node.js

去 Node.js 官方下载页 https://nodejs.org/zh-cn/download 获取适合你系统的安装包。下载好之后直接安装，然后在终端里输入：

![](img/688bffb4882893d0bc6b4d93c74fcc22.png)

安装完成后，打开命令行窗口（Windows 使用 PowerShell 或 CMD，Mac 打开 Terminal），输入：

```
node -v
```

若屏幕显示出版本号，即表示安装成功。

![](img/d526e94873b466cb5cc9dfa95aee14f4.png)

请注意，不要安装过低的版本。

### 2、mac

建议用 Homebrew 安装（开发者首选）

这种方式管理版本和更新最方便。

1. 若尚未安装 Homebrew，请先完成安装。

1. 启动“终端”（Terminal）：

按住 Command (⌘) 键并按空格，在弹出的搜索框输入“终端”或“Terminal”，然后回车。

![](img/f1504736e6978a661d63d6b118206291.png)

把下面命令复制进去运行：

```
/bin/bash -c &quot;$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)&quot;
```

按提示输入开机密码，等待安装结束。

1. **安装 Node.js**：在终端里跑安装命令，Homebrew 会自动把 Node.js 和 npm 装好：

```
brew install node
```

1. 验证安装，查看 Node.js 版本：

```
node -v
```

## 二）安装 Git

### 1、Windows

打开官网 https://git-scm.com/downloads，选对应版本，下载 Git。

下载完成后打开安装程序，一直点“下一步”，安装到默认路径即可。

![](img/0fe3f57dc51d8e70cd68599540d6983f.png)

![](img/855a16c10db605d8b2d9e7e51fdb0742.png)

### 2、Mac

建议用 Homebrew 安装（开发者首选）

这种方式管理版本和更新最方便。

1. 若尚未安装 Homebrew，请先完成安装。

1. 启动“终端”（Terminal）：

按住 Command (⌘) 键并按空格，在弹出的搜索框输入“终端”或“Terminal”，然后回车。

![](img/1c9b10bbc800509f0c13882d17fe4e5a.png)

把下面命令复制进去运行：

```
/bin/bash -c &quot;$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)&quot;
```

按提示输入开机密码，等待安装结束。

1. **安装 Git**

在终端运行：

```
brew install git
```

1. **验证安装**

执行 git --version，如果出现版本号（比如 git version 2.42.0），说明安装成功。

## 三）Visual Studio 安装（Mac 可跳过）

下载链接：https://visualstudio.microsoft.com/zh-hans/

![](img/8f579117aeaaec8289c205d9baf2237d.png)

![](img/b8f9095e5ff9e295a35474d351b89f2d.png)

安装完成后，验证结果：

+ 以管理员身份打开 PowerShell

+ 右键点击 Windows 图标，选择“Windows PowerShell（管理员）”

![](img/ea3affd12ad001490d1444aad3f355ce.png)

![](img/10ee9e536ec064a0fa11f1506ef0f706.png)

依次运行下面命令：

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

如果是 Mac，打开终端的步骤如下：

1. 按住 Command (⌘) 键并按空格

1. 在搜索框输入“终端”或“Terminal”

1. 看到“终端”后，按 Enter 打开

![](img/0a89d002ac0dc3f3db591851231fcae9.png)

# 三、安装 OpenClaw

在刚才打开的 PowerShell 窗口中，执行如下命令来安装 OpenClaw：（Windows 和 Mac 系统均输入相同命令）

```

npm install -g openclaw@latest
```

![](img/46ad837ad08644ae57c3a13bc3416657.png)

出现相应提示信息后，说明安装成功。你可以输入以下命令进行验证：

```
openclaw --version
```

![](img/7cafc63af122ead2def903b2941c69e8.png)

此外，官方还提供了一键安装脚本。

Windows 系统

```
# 1. 以管理员身份打开PowerShell
# 2. 执行安装命令
iwr -useb https://openclaw.ai/install.ps1 | iex

# 或使用备用地址
iwr -useb https://clawd.bot/install.ps1 | iex
```

macOS/Linux 系统

```
# 执行安装命令
curl -fsSL https://openclaw.ai/install.sh | bash

# 或使用备用地址
curl -fsSL https://clawd.bot/install.sh | bash
```

# 四、OpenClaw 配置

## 一）初始化配置

在命令行窗口执行：

```
openclaw onboard
```

执行后进入交互式配置，出现提示界面时，直接点击【yes】

![](img/f5d53a95505e6efc711a2f6702c937a0.png)

选择“**QuickStart**”，然后回车

![](img/fa28c3d176247dd81c20fa87483068f5.png)

接下来系统会让你选择 API，如下图所示：

![](img/89d455afe6e61f2afa323a7350b73055.png)

这里要强调一点：如果你手头有某个平台的 Key，就选对应的模型。

如果此前完全没有接触过，可以跟着我的实操步骤进行（如下）。

我购买的是阿里云 Coding Plan Pro，所以按如下配置来。即使暂未购买也没关系，先跟着操作，配置完下面内容再去购买也来得及。

安装结束后会自动显示提示信息，请根据提示完成 OpenClaw 配置，参考如下：

![](img/943fab0a9c07cbd510d38465368a6d38.png)

![](img/c8b20de45df2bb3aba5efadb34d4ec97.png)

![](img/148710b5f75c86f3655d1753b61d1ead.png)

![](img/af94370c2868dff9db59f6618d52252b.png)

![](img/7fa56c5980dfcf3f94f7f8fd05414180.png)

![](img/ce2de91e67d21894858acb1c36175ea2.png)

## 二）购买阿里云 Coding Plan 接口

访问地址：https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

用支付宝扫码登录，输入手机号和验证码，首次登录可能会出现提示。

![](img/38492178496afc264eabb7e6636c8663.png)

别担心，去完成认证即可，也就是支付宝扫码认证。

认证成功后继续打开上述链接，页面会显示如下图，选择“立即购买”

![](img/f9e794cb9eb00bf523764b1c02721550.png)

下方有两个套餐，按需购买，首月价格都比较低。

![](img/4287dc8069fc39d7df3156ade36ad2d9.png)

以下是套餐详情，我选择的是 Pro 套餐，按需查看；如果你刚开始摸索，可以选 Lite 套餐，后续随时可以升级。

![](img/e89ba704dfe70244d14fc53c5a291eb4.png)

购买完成后，重新加载以下页面

https://bailian.console.aliyun.com/cn-beijing/?tab=model#/efm/coding_plan

即可看到套餐专属的 API Key，将其复制下来，后续会用到。

![](img/c2f2e8e60edffcb70e96f891e0f46196.png)

## 三）设置 Coding Plan 地址与模型

1. 打开之前的终端命令行。

1. 运行以下命令打开管理页面

```
openclaw dashboard
```

会显示如下地址，将其复制到浏览器中打开

![](img/32778731a3a3e699cb0d12d83e7877bf.png)

输入如下命令，启动网关：（注意，网关启动后不要关闭，否则页面无法正常访问）

```
openclaw gateway
```

把刚才复制的链接，在浏览器中启动。

![](img/f19fae2680d58ebd0b5937b7d560dbbb.png)

**然后在 Web UI 左侧菜单栏中**选择 Config > Raw。

![](img/ee32f9f79cc851cdb2a90b12b76c4750.png)

1. 修改配置文件。

**如下是完整配置模板**（注：请将 YOUR_API_KEY 替换为你的 Coding Plan API key。）

也就是说，填入你的接口密钥后，直接粘贴到对应位置即可。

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

第一步，保存你的设置。

在网页管理界面里操作时，请先点击页面右上角的「Save」按钮完成保存，接着点击「Update」按钮，让新配置真正生效。

![](img/f589f83d900f6a8fe59cedc247725866.png)

点击确认后，设置即告完成。

## 四）开启对话

设置好之后，回到之前的“小龙虾”页面并刷新页面。

![](img/04de537d3c4011277a89f935530f98f4.png)

进入【聊天】选项。

![](img/a87285f260988bba0b83d11b1c0e1993.png)

现在就可以和它畅聊了。

![](img/462ee1235c12f88c8019e7b98bc7fccf.png)

部署上的小不足：系统重启之后，你需要亲手打开 PowerShell 窗口，敲入 `openclaw gateway run` 命令，控制台网页才能正常打开。

# 五、对接飞书机器人

## 一）登录飞书开放平台

1. 用浏览器访问 [飞书开放平台](https://open.feishu.cn)（地址：open.feishu.cn），登录成功后进入【开发者后台】。

![](img/e4facb3a79fb3a47204b131e71deb92d.png)

## 二）新建应用

1. 点击「创建应用」，在弹出选项中挑选「企业自建应用」。

![](img/04580622b80179f7883120b6ec236fb5.png)

1. 为应用取个名字（例如“我的AI助手”），上传一张图标，最后点击「创建」按钮。

应用名称和简介完全可以随意填写，由你决定。

![](img/c6a2b9693280d6be81387de2d10b7e41.png)

1.

1. 接入机器人功能

## 三）为应用配置机器人

1. 定位到「应用能力」板块，点击「添加应用能力」。

![](img/3ba8b260389f83493bdd0067c45195d2.png)

在右侧找到“机器人”项，点击「添加」按钮。

![](img/b050aad2e7aeaf8ef0dfb0798982fe86.png)

## 四）提取核心凭证（**App ID** 与 **App Secret**）

1. 进入应用详情页面，从左边菜单栏中点开“凭证与基础信息”。

1. 在这里你就能看见 **App ID** 和 **App Secret** 了，把这两串字符复制下来，留着后面配置用。

![](img/13bef241afe06e49eb676bac633db4bc.png)

## 五）配置权限

共有两种设置权限的方式，入口位于同一位置。

### 方式一

进入「权限管理」。

![](img/ad559c80938fa3bc1f4729bf6cca6b93.png)

点击「批量导入/导出权限」。

![](img/c43154da73e3568c5f6446712804010b.png)

我已经整理好绝大部分权限项，供你参考：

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

把刚才的 JSON 配置粘贴到截图中的输入框里：

![](img/40dc38574004338d46132a4815fc2af1.png)

接着点按「申请开通」

![](img/73f689f90f4e6b07bdef9350fc79db9b.png)

权限就配好了。

另一种路径：打开「权限管理」，进入「开通权限」

![](img/cc0df27e88ea7e871454296110c20b70.png)

把所有带“im:”的权限项全选，然后点「确认开通权限」

![](img/cbf3c674217f964e99284b259eff1625.png)

## 六）发布新版本

权限弄好之后，点页面顶部的「创建版本」

![](img/494e2a55a310113d46e4982871f05ab2.png)

版本号随便写，比如 1.0.0，补充更新说明后点「保存」

![](img/b17abf83fe57db3c8ff97715e514dc00.png)

最后点「确认发布」

![](img/158040e23afba1f4cffe3e183e7e2e59.png)

## 七）安装飞书插件

在之前打开的 PowerShell 或终端里运行安装命令：

```
openclaw plugins install @m1heng-clawd/feishu
```

要是 `openclaw plugins install` 跑不通，改用手动方式。手动安装分两步：先下载安装包，执行下面命令

```
# 1. 下载插件包
curl -O https://registry.npmjs.org/@m1heng-clawd/feishu/-/feishu-0.1.3.tgz
```

再从本地完成安装

```

# 2. 从本地安装
openclaw plugins install ./feishu-0.1.3.tgz
```

装好后运行

```
openclaw plugins list
```

检查插件列表里是否出现 feishu

![](img/e12505ce17c80804ea52312aa0821169.png)

## 八）OpenClaw 与飞书插件配置

在 PowerShell 里运行重新配置的命令：

```
openclaw config
```

界面弹出时，选「Local」

![](img/8fcd96b08c8d0fd7897d2d0cdce97ca7.png)

接着进入「channels」

![](img/0a3da8cb62d84148bdf46eb5b85cca42.png)

选第一个「Configure/link」

![](img/5484c18fd51500a5430cdc98a0b7a2b6.png)

然后选「Feishu」

![](img/94f9596e4d57ed9d26d45104655a661b.png)

再选第二个，使用本地已下载的飞书插件

![](img/4b9c0434f35b72cf5aa510a5fb463648.png)

接下来，把你在飞书开放平台拿到的 App ID 和 App Secret 填进去

![](img/5335275f0e02fdb1bcbb91bd57192910.png)

填完按回车，再次选第一个

![](img/e489d812464014624391085033434d68.png)

然后选第 2 个

![](img/d2c2022de9c7decf4c9dc2d527e72021.png)

最后选 finish

![](img/ae56a3bea10af88460862f965d47b8a7.png)

选「NO」

![](img/28892039010864983f27ce05e45e440c.png)

点「Continue」

![](img/f4f1ae67591d01e0581d4c61e8d3dc78.png)

搞定，配置完成。

## 九）添加事件与回调订阅

回到飞书开放平台，打开你建好的应用，找到「事件与回调」菜单。在事件配置里选「订阅方式」，如图所示。

![](img/11009e3f8e6631e91da8a0c4c77e81da.png)

把订阅方式改成「使用长链接接收事件」，点「保存」

![](img/a6c31a0ec4d250d3101be573879a5e37.png)

若提示“应用未建立长连接”

![](img/93f2e28eca555ce85f194fb5a0d53a6c.png)

意思是平台探测不到 OpenClaw 在运行并监听连接。这时需要重启网关让配置生效，运行下面命令：

```
openclaw gateway
```

![](img/f2671c94c7e8b05de24162c9f213db91.png)

保存成功后，进入「添加事件」

![](img/9ddc1e7ee46744115e0587861100e98f.png)

选择「消息与群组」，把全部事件勾选，点「确认添加」

![](img/e9d37c21d88b49aa62d7a48ed64b37a6.png)

事件加好之后，别忘了再发布一次版本，版本号可写 1.0.1，千万别漏掉发布这一步

![](img/f765a8ce2eb81f010c0b86a05bed37cf.png)

![](img/501bee5bd6c6a3602f13e96e9ac67909.png)

所有配置都搞定了，恭喜你。

## 十）飞书端实测对话

打开飞书手机版或电脑端，收到消息提示后，如图点击「打开应用」

![](img/28f2e460e0e112b0d6e2e389832e0ff3.png)

我发了一句“你好”，如图，有回复了

![](img/7728f4c8e8a905456f6a4bbfb0655aff.png)

测试正常。接着让它新建一个 txt 文件，里面写“欢迎各位球友”

![](img/c6a4da10d2a667bd014b04ab588e050d.png)

写入成功^_^

![](img/2f11898f44030732645c224d2ec0e0f7.png)

# 六、必装 Skills 指南

下面要说的 3 个必备 Skills，堪称入门必装、日常刚需，分别是：

+   **find-skills** —— 寻找更多技能的“导航员”

+   tavily-search —— 专为 AI 优化的“搜索专家”

+   proactive-agent —— 主动提醒你的“贴心管家”

接下来我逐个拆解：功能、安装、用法，全是干货，直接复制命令就能跑！

### Skill 1：find-skills

它是干嘛的？

find-skills 属于“元技能”，唯一任务就是帮你发现更多实用技能。碰到新问题，不确定有没有现成技能，直接找它。

一句话总结：安装其他技能前，必须先装它。

**核心功能**

🔍 在 ClawHub 通过关键词检索全部技能

+   一键安装检索到的技能

+   查看技能说明、用法、依赖项

+   升级检查已安装的全部技能

+   支持按作者或分类过滤技能

#### 方案一：单条命令全局安装（强烈推荐，大多数用户都这么选）

这是最稳妥、最通用的方法，装一次，所有项目都能用：

下面两条命令任选其一即可完成安装。

```
npx skills add https://github.com/vercel-labs/skills --skill find-skills -g -y
```

```
npx skills add vercel-labs/agent-skills@find-skills -g -y

```

![](img/fc9d81e9c86b83c414c20857808e27c6.png)

#### 方案二：通过 ClawHub 进行安装

先装 ClawHub，运行下面命令

```
# 方法1：通过npm全局安装（推荐）
npm i -g clawhub
```

装好后，再运行

```
# 2. 用 ClawHub 装 find-skills
clawhub install find-skills
```

可能会出现如下报错：

![](img/5ca1344487215cb37093dd061df9f667.png)

解决办法是切换到淘宝镜像源（国内用户专属福利）

```
# 设置 npm 淘宝镜像（一劳永逸）
npm config set registry https://registry.npmmirror.com

# 然后再装
npx clawhub@latest install find-skills --force
```

能用方案一，优先用方案一。

find-skills 装好之后，后续其他技能都能直接让助理帮你安装。

### Skill 2：联网搜索类 Skills

它是干嘛的？

没有联网搜索能力的 AI 助手，就像没有窗户的房间——只能依赖训练数据里的旧知识，问“今天天气怎么样”也只能瞎猜。装上联网搜索相关 Skills 之后，你的 OpenClaw 就能实时获取最新信息。

**安装方法**

直接和助理对话，发送如下内容：

```
帮我找个能联网搜索的技能
```

助理的回复如下：

![](img/4ccfab03fa5f4dc5593dfc895ac931c0.png)

根据需要选择安装，前期可以先用免费搜索，例如 ddg-web-search、web-search-free、baidu-search 等。

### Skill 3：proactive-agent —— 主动贴心的“管家”

它是干嘛的？

proactive-agent 能让 OpenClaw 从“被动回答”变成“主动帮忙”。普通 AI 是你问一句它答一句，装上这个技能后，它能自主制定计划、主动发送提醒，甚至在你开口之前就把事情办了。

**核心功能**

🧠 自主规划：拿到模糊任务，能拆成可执行步骤

⏲️ 定时提醒：例如“每周一早提醒我开会”

🔄 任务迭代：完成一步后自动知道下一步做什么

📈 用得越多越聪明：记住你的习惯，不断自我优化

**安装方法**

直接和助理对话，发送如下内容：

```
帮我安装proactive-agent skills
```

## 二）其他实用 Skills 推荐

### 1. 微信公众号类

wechat-mp-cn —— 微信公众号中文版

wechat-article-search —— 微信文章搜索

wechat-publisher —— 微信发布器

wechat-mp-publisher —— 微信公众号发布

wechat-auto-reply —— 微信自动回复

### 2. 小红书类

xiaohongshu-mcp(3.578) —— 小红书自动化

xiaohongshu-cn (3.510) —— 小红书中文版

xhs-content-creator(2.160) —— 小红书内容创作

xiaohongshu-publish(2.464) —— 小红书长文发布

### 3. 博客类

blog-master (3.286) —— 博客大师（SEO 写作系统）

hugo-blog-agent (3.433) —— Hugo 博客代理

blog-content-publish (3.269) —— 博客内容发布

4. （待更新）

# 七、OpenClaw 多 Agent 架构配置

提示：配置多 Agent 时，建议优先参考老秦的直播教程。下面的图文步骤仅供参考，可能与你实际情况不同，同时也会解释 openclaw.json 中的部分配置项。

当前只有一个飞书机器人，想添加 1 个或多个机器人，该如何操作。

**视频文件：https://meeting.tencen**t.com/crm/NgPpMmaba9**

## 一）前置步骤：设置主账号 main

当前只有 1 个机器人时，需要先把它设置为主账号。

### 1. 检查

```
openclaw status
# 期望：Agents: 1 (main)
# 没有 main 就继续
```

### 2. 发送（不同的人，话术略有不同）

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

## 二）配置流程：添加 Agent

### 1. 准备凭证

```
【公众号】AppID: cli_***  AppSecret: ***
【编程】AppID: cli_***  AppSecret: ***
【小红书】AppID: cli_***  AppSecret: ***
【头条】AppID: cli_***  AppSecret: ***
```

### 2. 发送请求（不同的人，话术略有不同）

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

### 三）配置文件 4 部分（只看，只了解）

#### 1. agents - 机器人列表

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

#### 2. bindings - 消息路由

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

#### 3. tools - 跨 Agent 通信

**配置后：**

```
&quot;tools&quot;: {
  &quot;agentToAgent&quot;: {
    &quot;enabled&quot;: true,
    &quot;allow&quot;: [&quot;main&quot;, &quot;public&quot;, &quot;coding&quot;, &quot;xiaohongshu&quot;, &quot;toutiao&quot;]
  }
}
```

#### 4. channels - 飞书账号

**配置前（1 个）：**

```
&quot;channels&quot;: {
  &quot;feishu&quot;: {
    &quot;accounts&quot;: {&quot;main&quot;: {&quot;appId&quot;: &quot;cli_****&quot;, &quot;main&quot;: true}}
  }
}
```

**配置后（5 个）：**

openclaw.json 配置文件全攻略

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

### 5.验证

```
openclaw agents list
# 期望：5 个机器人
```

## 四）附录：配置文件详解

### 1️⃣ agents — 机器人/智能体配置

**作用：** agents 板块用来设定你拥有多少个 AI 助手，每个助手都配有独特的人格设定，并拥有专属的独立工作目录。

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

大白话来讲：想象你雇佣了 6 位不同的员工，每位员工都配有：

+   工号（id）：main、public、coding 等

+   姓名（name）：秦_总管、公众号助手 等

+   独立办公区（workspace）：各自专属的文件夹，互不干扰

### 2️⃣ tools — 工具权限配置

**作用：** tools 板块用来管控机器人可调用的工具列表，同时规定不同机器人之间是否可以进行消息互通。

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

+   sessions.visibility：决定员工间能否查看对方的工作痕迹

+   agentToAgent：决定员工间能否直接对话、协同作业

**使用场景：**

+   公众号助手完成稿件后，转交给今日头条助手进行同步发布

+   编程牛码完成代码编写后，提交给总管进行审核把关

### 3️⃣ bindings — 消息路由绑定

**作用：** bindings 模块负责消息分发，指定由哪个飞书账号收到的消息，交由哪个机器人进行处理和回复。

```
&quot;bindings&quot;: [
  { &quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;main&quot; } },
  { &quot;agentId&quot;: &quot;public&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;public&quot; } },
  { &quot;agentId&quot;: &quot;toutiao&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;toutiao&quot; } }
]
```

**通俗理解：**

这就像企业的电话总机，负责将来电转接至对应员工：

+   飞书账号 main 接到消息 → 转发给 秦_总管 机器人

+   飞书账号 public 接到消息 → 转发给 公众号助手 机器人

+   飞书账号 toutiao 接到消息 → 转发给 今日头条助手 机器人

### 4️⃣ channels — 通信渠道配置

作用： channels 部分用来设定机器人通过哪些通讯渠道与用户对话，例如飞书、微信、Telegram 等。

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

+   channel 即通讯方式（飞书、微信、Telegram 等）

+   目前你仅启用了飞书这一种通道

+   每个飞书机器人账号均需要 AppID（相当于营业执照号）和 AppSecret（相当于密码）

## 五）四者关系图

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

**核心作用：** 列出系统中存在的所有机器人

**重要字段：**

+   id：机器人唯一身份标识

+   default：是否设为默认（仅 main 字段为 true）

+   name：机器人展示名称

+   workspace：机器人独立的工作目录

### 2. tools - 工具配置

**核心作用：** 管理不同 Agent 之间的通讯权限

**重要字段：**

+   agentToAgent.enabled：是否打开跨机器人通信

+   agentToAgent.allow：获准通信的机器人 ID 清单

### 3. bindings - 路由规则

**核心作用：** 将消息准确转发至对应机器人

**运作逻辑：**

```
飞书消息 → accountId → 匹配 → agentId → 机器人
```

### 4. channels - 渠道配置

**核心作用：** 配置飞书账号的身份凭据

**重要字段：**

+   appId/appSecret：账号凭证（属于敏感信息，需妥善保管）

+   accounts：各个账号的具体配置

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

# 八、实战演示

## 一）天气信息自动推送（每日定时）

### 1、安装weather技能

无需在命令行操作，直接跟飞书助理对话即可完成安装，具体如下图所示。

![](img/d101bdf55c2fa55377cd091c2454a307.png)

### 2、调用与设置

我向助理发起提问：

![](img/d54559e5753194d9f2f383119aa20a47.png)

它的回复如下：

![](img/bc2079c5f3a9e618be4fdbdeb8b93c10.png)

查看助理返回的内容及推送示例，请参考下图。

![](img/078533cdaa9cd7a0fe7f3b7cb3ad074e.png)

![](img/1ab9c306d04b96d21998c8d1700c7941.png)

效果怎么样？赶紧动手试一下吧。

## 二）公众号内容一键同步至草稿箱

### 1、效果预览

先看最终效果，我与助理进行了简单对话：

```
帮我生成一篇github爆文
```

助理回复如下：

![](img/5b5c4f3202fc2c39253bece810571f0a.png)

文章即刻生成，并自动上传至公众号草稿箱，如下图所示。

![](img/cbda584474ffe7f5c2ab38a0ff2b669b.png)

![](img/c56aceeddd856244aab80377b317a92f.png)

借助Cron定时任务，还能让它每天按时撰写文章并上传。

### 2、安装微信公众号相关技能

以下是微信公众号方向的技能清单，建议全部安装，后续处理业务会更方便。

![](img/3eb32b7920488ffa332e4b3a7bb02607.png)

跟助理机器人沟通，请它安装这些技能，如下图。

![](img/0389320b35d0ef9964103c34dbe61e9e.png)

### 3、获取AppID与AppSecret

第一步，打开微信开发者平台：https://developers.weixin.qq.com/platform

![](img/e0a01ff8ed62de96c182f702c19b0d80.png)

用公众号对应的微信管理员账号扫码登录。

接着点击左上角的【我的业务与服务】，进入【公众号】页面。

![](img/b9cb1b395d65fa8bd498651905d8016a.png)

在右侧选中目标公众号，下方点击【启用】，即可获取AppSecret。

![](img/e7655a3955eba286099d15f77dc5e1c6.png)

妥善保存好AppID和AppSecret。

### 4、将AppID、AppSecret发送给助理机器人

接下来说明具体操作方式。我们的核心目标是让openclaw把文章自动上传到公众号草稿箱，至于文章内容，可由你自行决定，也可以给助理一个固定提示词让它生成。

因此，先攻克核心难点——**自动上传**。

直接与助理对话沟通，如下图所示。

```
帮我把一篇文章上传到公众号后台的草稿箱，我给你提供AppID、AppSecret
```

助理的回复如下。如果我之前已完成对接，它会直接反馈；若未对接，它会向你索要APPID和AppSecret，你提供即可，其他事项openclaw会自行处理。

![](img/9e4b25c7db9b0c005eec13773b8ef30c.png)

### 5、将本地IP加入白名单

如何获取本地服务器IP？最简单的方法是把AppID、AppSecret发给助理，它会提示尚未开启白名单，并把地址发给你，如下图。

![](img/16cfa7db870cd34c6298e96b03349369.png)

拿到IP后，仍在微信开发者平台操作，将你的IP添加至白名单，步骤如下。

![](img/4f15d0893c1efc6ddcf8bdd6f7dd4460.png)

![](img/939b46cc4b426439e52f8b2f1cb0683c.png)

完成后，再次与助理沟通。

```
白名单已设置好
```

![](img/15c3abfa9c12082c549c52783008e16b.png)

![](img/744a0008e3cf26fb9a0a997d19c81a36.png)

### 6、额外内容沟通

整体流程已跑通，接下来你可以跟助理沟通，让它生成你想要的领域文章。可以提供参考素材，或直接下达提示词，就像我给它的一段提示词一样。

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

基于上述提示，AI已生成代码仓库风格的爆款推文，成品现已出炉。

![](img/4f771bee10f2cef0b72f9a80232da481.png)

之后还能继续下达指令，例如

```
每天早上9点帮我写一篇github爆文，并上传到草稿箱。
```

![](img/da518a57cf4098876e6fd8753ef366f8.png)

瞧，OpenClaw已经开始执行任务，全部完成后记得让它保存当前记忆（memory），任务便告结束。

### 三）OpenClaw 小红书自动发布指南：新手30分钟快速上手

> 零代码基础？手把手带你搭建小红书自动发布系统

想把笔记自动发到小红书，却被“自动化”“机器人”这些词劝退？这篇指南专为零基础朋友编写，我将从零起步，陪你构建专属的小红书自动发布流程。

阅读前请确认：你已经完成 OpenClaw 部署，并与飞书机器人完成对接。若尚未安装，请先参考部署教程。

**本篇核心内容：**

+   ✅ 小红书自动发布机器人的基本概念  
+   ✅ 需要准备哪些工具和账号  
+   ✅ 完整配置流程（附截图演示）  
+   ✅ 一句话即可发布笔记，无需手动操作  
+   ✅ 常见问题快速排查方法  

**时间预算：**首次配置约30-45分钟；之后发布仅需1分钟（口头下达指令即可）。**上手难度：**⭐☆☆☆☆（会打字就能操作）

---

### 1、自动化系统运作图

动手前，先了解整套自动化系统的运作逻辑：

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

### 3、前置准备：你需要什么

1.  **阿里云接口密钥** → 驱动 AI 生成封面与文案  

1.  **谷歌 Chrome 浏览器** → 承载自动化操作  

1.  **小红书账号** → 用于发布笔记的主号  

**剩下的配置工作，系统会帮你搞定！**

### 4、第一步：环境准备（约 5 分钟）

#### 4.1 账号准备

动手前，请注册所需账号：

> 💡 小提示：建议全部使用手机号注册，方便后续身份验证。

#### 4.2 设备条件

+   **电脑系统：** Windows 或 Mac 任选  
+   **浏览器：** 必须安装 Google Chrome  
+   **网络：** 能够正常打开小红书创作者平台  

#### 4.3 浏览器安装指南

若已安装 Chrome，可跳过本节。

![](img/6f0f3348405d7ff494974435cf96bb78.png)

也可以从其他渠道获取安装包。

**Windows 用户请按以下步骤操作：**

1.  打开电脑上任意浏览器（如 Edge、360 等）  

1.  访问谷歌浏览器官方下载页面  

1.  打开页面  

1.  点击蓝色的下载按钮  

1.  下载完成后，找到安装文件（通常在"下载"文件夹）  

+   文件名类似：ChromeSetup.exe  

1.  双击打开安装程序  

1.  等待几秒到一两分钟，直到安装结束  

1.  安装完成后，桌面会出现该程序的彩色圆形图标  

**Mac 用户请按以下步骤操作：**

1.  打开 Safari 浏览器  

1.  访问谷歌浏览器官方下载页面  

1.  打开页面  

1.  点击下载按钮  

1.  下载完成后，找到 googlechrome.dmg 文件  

1.  双击打开，把该图标拖到"应用程序"文件夹  

1.  在"应用程序"里找到该程序，双击打开  

> 💡 如何判断安装成功？  
>  
> 桌面出现红黄绿蓝四色的圆形图标，就是该浏览器！  

### 5、第二步：安装 OpenClaw 浏览器中继插件

这个插件相当于自动化系统的“遥控器”，安装它是必备步骤！

![](img/d157779ca232cf08ae9519b943131f30.png)

**详细安装步骤：**

1.  启动谷歌浏览器  

    +   双击桌面上的程序图标（彩色圆圈）

1.  进入浏览器应用商店  

    +   地址栏输入应用商店网址  

    +   按回车键  

    +   或者直接输入扩展管理页面地址后按回车  

1.  搜索插件  

    +   在页面左上角找到搜索框  

    +   输入：OpenClaw 浏览器中继插件  

    +   按回车键搜索  

1.  找到正确的插件  

    +   在搜索结果中找到该插件  

    +   确认图标和名称匹配  

    +   点击扩展卡片  

1.  执行安装  

![](img/fe801efc87e9e574b265be9847f975e3.png)

    +   点击蓝色的“添加至 Chrome”按钮  

    +   此时会弹出一个小窗口，显示“添加扩展程序？”  

    +   点击“添加扩展程序”按钮  

    +   等待几秒钟，右上角会显示插件已添加成功  

1.  验证安装结果  

    +   看浏览器右上角（地址栏右侧）  

    +   应该能看到一个新图标（拼图形状🧩或OpenClaw图标）  

    +   点击这个图标，能看到扩展的控制面板  

> 💡 如果找不到图标？  

1.  点击右上角的拼图图标🧩（扩展管理）  

1.  在列表中找到该插件  

1.  点击旁边的大头针图标📌，把它固定到工具栏  

1.  现在图标就会一直显示在右上角了  

![](img/da7d1c18dfbab25c455ea2327a486c25.png)

1.  填写凭证  

需要在插件页面填写令牌  

![](img/f957966f91b7ba033d67179b568083ba.png)

配置步骤如下：  

1️⃣ 获取凭证  

输入如下命令：  

```
cat ~/.openclaw/openclaw.json | grep -A 3 &#x27;&quot;auth&quot;&#x27;
```  

2️⃣ 打开插件，填写配置  

输入对应的令牌  

3️⃣ 点击保存  

![](img/7c92e13d7734cc4ed783fd8eee71bf53.png)  

图标会从灰色变为彩色，表示连接已建立。  

### 6、第三步：安装自动化系统（部署 OpenClaw）

#### 安装 OpenClaw 核心程序

OpenClaw 是整套系统的“大脑”，负责调度各项任务。此前已有详细讲解，此处不再赘述。

### 7、第四步：获取接口密钥

自动化流程需要调用 AI 服务生成内容，这里选用阿里云通义千问。

**获取密钥步骤：**

1.  访问阿里云官网  

1.  注册/登录账号  

1.  搜索“通义千问”  

1.  进入控制台，创建接口密钥  

相关参考链接：公众号文章  

![](img/2dc8055da827a3d5dd2d0dc3126154dd.png)  

1.  复制密钥（格式类似：sk-xxxxxxxxxxxxxxxx）  

后续将自动完成调试。

### 8、第五步：配置小红书机器人（10 分钟）

#### 登录创作者平台

打开谷歌浏览器  

访问创作者平台网址  

使用手机小红书 App 扫码登录  

务必保持登录状态，不要关闭页面  

![](img/62b47f0efc8eb737d89a26492d39e757.png)  

> 💡 关键提醒：后续所有自动化操作都以此登录状态为基础！  

#### 激活浏览器插件

点击浏览器右上角的 OpenClaw 浏览器中继插件图标  

确保图标处于亮起状态（灰色表示未激活）  

点击图标，选择当前标签页建立连接  

#### 验证连接

在命令行中输入：  

```
openclaw browser status
```  

若出现连接成功字样，即表示就绪！✅  

![](img/a20ffd193518a92a96732a337250c4c2.png)  

### 9、发布第一篇自动化笔记（10 分钟）

#### 关于笔记内容

此处不再展开细节，内容生成交由机器人完成。

**几个思路：**

+   你可以下达一个爆款标题或关键词，让机器人据此生成对应笔记内容，如下图所示。

![](img/dec2cb42932fa0c099e42585c21df155.png)

你只需下达一个方向指令，助手就会为你搜罗选题并发送过来，供你审核与挑选，确定后即可生成笔记。生成过程支持多次迭代调整，直到你完全满意为止。

#### AI 封面自动生成

封面生成依托 **qwen-image**（阿里云通义万相）模型，可全自动完成。

#### 提交 API Key 给机器人

你只需完成一个动作：

将刚复制的 API Key 直接发送给助手，无需自行配置，格式如下：

```
我用qwen-image技能去生成小红书封面图，API Key如下：
sk-xxxxxxxxxxxxxxxx
```

发送完成后，助手将自动：

1.  ✅ 完成系统配置

1.  ✅ 检测连接状态

1.  ✅ 生成一张测试用的封面图

1.  ✅ 确认环境已就绪

你也可以为封面图设定风格提示词，可参考如下：

```
极简 3D 卡通小人线稿插画，白色背景。[根据笔记主题描述场景]。
线条简洁流畅，类似简笔画风格。
使用细黑线勾勒，留白多，干净简约的插画风格。
4K 高清，细节精致。
```

### 10、交给我，代你发布！

无需你执行任何指令，所有技术环节由我负责。

你只需做一件事：

在飞书中告知我：

```
发小红书：AI 工具推荐

主题：这个 AI 工具让我效率翻倍
关键词：智能写作、一键配图、多平台同步
发文前，我要审核
```

或其他渠道

之后我将：

1.  ✅ 自动撰写小红书爆款文案

1.  ✅ 自动绘制AI封面图

1.  ✅ 自动打开小红书创作平台

1.  ✅ 自动填充标题、正文与标签

1.  ✅ 自动上传图片

1.  ✅ 自动完成发布操作

你只需：

+   📋 接收草稿并进行审核

+   ✅ 回复"发布"或"确认"

+   🎉 等待发布成功通知

> 💡 全程免提手动操作，你只需把关内容，其余交给我～

流程跑通后，请让助手将当天的完整发布流程记录进memory中。

### 11、进阶技巧（可选）

#### 定时自动发布

你可以这样吩咐我：

```
以后每天早上 9 点，自动发一篇 AI 工具推荐
```

我将：

+   每日自动抓取最新AI工具信息

+   自动制作文案与封面图

+   自动发布（或先提交你审核）

+   发布完成后通知你

> 💡 建议：新账号建议先手动审核数日，确认内容质量无误后再开启自动发布。

#### 数据分析

发布完成后，你可以向我发起查询：

```
昨天那篇笔记数据怎么样？
```

我会协助你：

+   查询阅读量、点赞数、收藏数、评论数

+   拆解爆款背后的原因

+   提供优化方向建议

#### 批量发布

若需一次性发布多篇内容：

```
这 5 篇笔记帮我排期发布，每天下午 6 点发一篇
```

我将：

+   自动制定发布计划表

+   每日按时投放

+   规避敏感时段（如凌晨、工作日白天）

> ⚠️ 注意：新号每天建议发布1-3篇，避免短期内大量发布！

最后提醒：本文旨在帮助你跑通整套流程，请勿滥用，仅限自测使用。

# 九、百问百答库（持续更新）

# 结语

感谢你读到这里，祝你尽早跑通流程、获得成果。更多AI副业实战内容，欢迎

![](img/4375d953eca7cb22d6781bebc386229b.png)

![](img/f7a90ed8eda2edc55103142bb25f1d96.png)

![](img/7f59af5372490c80f52aa523269e72ab.png)