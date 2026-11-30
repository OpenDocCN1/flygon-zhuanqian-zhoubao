# ﻿# OpenClaw 安装与飞书接入全攻略：让 AI 在聊天软件里替你干活

想让 AI 超越对话，直接帮你操作电脑？OpenClaw 是一款开源的个人 AI 助手，能在本地执行实际任务，并支持接入飞书等即时通讯工具。本指南面向 Windows 用户，从环境准备到基础配置，再到飞书机器人对接，手把手带你打造专属“贾维斯”，在聊天界面直接下达指令。

---

## 一、关于项目名称的变更

先说明一下 OpenClaw 的名字来历，免得你因看到不同名称而怀疑下载错了软件。

最初该项目叫 ClawdBot，后因与 Claude 过于接近而涉嫌侵权，遂改为 MoltBot。但在改名期间，域名和社交账号被抢注，甚至出现同名加密货币诈骗，导致推广一度受阻。项目方最终确定名称为 OpenClaw。

名称变更顺序为：ClawdBot → MoltBot → OpenClaw。三者指向同一个项目，直接下载安装即可，无需担心版本混淆。

## 二、OpenClaw 是什么？

OpenClaw 是 2026 年走红的开源个人 AI 助手，GitHub 星标突破 10 万。与传统 AI 聊天机器人相比，它最大的不同在于拥有真实的执行能力：

- 能直接操控你的电脑，不只是回答问题；
- 7×24 小时待命，你睡觉时也能自主完成任务；
- 完全开源免费，数据掌握在自己手里；
- 支持多种即时通讯平台，海外有 WhatsApp、Telegram、Discord、Slack、iMessage，国内支持飞书、钉钉等。

它能做什么？比如你让它整理上个月的邮件，它会自动去处理；你在睡觉时，它能帮你退订广告、预约行程、排查代码 Bug。从整理桌面文件到控制家居灯光，一句话就能搞定，真正的电脑管家。

## 三、前置准备：安装 Node.js

虽然后续的一键安装脚本也会顺带安装 Node.js，但为了提升速度、降低意外风险，建议先手动安装：

Node.js 官方下载地址：https://nodejs.org/zh-cn/download

## 四、在 Windows 上安装 OpenClaw

### 1. 赋予 PowerShell 脚本执行权限

以管理员身份启动 PowerShell：按 Win 键，搜索 PowerShell，右键点击“Windows PowerShell”，选择“以管理员身份运行”，弹窗后点击“是”确认。

在管理员 PowerShell 窗口中，依次运行以下两条指令：

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

第一条允许当前用户执行本地及已下载的脚本；第二条允许当前进程绕过执行策略限制。这两条只影响你个人账户，不会危害系统安全或其他用户。

### 2. 执行一键安装指令

将下面命令复制到 PowerShell 窗口并回车：

```powershell
iwr -useb https://openclaw.ai/install.ps1 | iex
```

安装程序将自动完成：检测系统环境、安装必要依赖（含 Node.js）、下载 OpenClaw 核心文件、配置环境变量、启动配置向导。

若运行后仍报错，建议自行到 Node.js 官网下载安装包，版本最好选 v22.x 以上：https://nodejs.org/zh-cn/download。如仍不明白，可关注作者主页加入交流群获取帮助。

## 五、首次配置向导详解

安装结束后，会自动进入配置向导（openclaw onboard），按顺序操作：

### 1. 风险提示
向导会提示使用 OpenClaw 可能存在一定风险，是否继续？按向左方向键 ← 选中“Yes”，回车确认。

### 2. 模式选择
直接选“QuickStart”模式即可。

### 3. 配置 AI 模型 API Key
OpenClaw 需要连接大语言模型才能工作。国外模型费用高、门槛高，这里推荐国内智谱的 GLM 4.7。

如没有智谱的 API Key，可访问官网注册账号获取：https://www.bigmodel.cn/glm-coding?ic=RBSKXMPNJP

拿到密钥后，在向导中输入即可。

### 4. 选择 AI 模型
保持默认，选择智谱当前的旗舰模型 GLM 4.7。

### 5. 连接即时通讯平台
向导会询问你要连接哪个通讯平台。OpenClaw 原生支持 WhatsApp、Telegram、Discord、Slack、iMessage 等海外平台，国内用户更常用飞书、钉钉。由于飞书配置较为复杂，建议这里先选择跳过，稍后单独完成飞书接入。

### 6. 选择 Skills
暂时选“No”，不配置 Skills，后续可通过 Web 界面设置。

### 7. 是否开启 Hooks
按空格选中当前项，再按回车键确认。

### 8. 启动服务并打开 Web 界面
此时会自动打开一个命令窗口启动服务，请稍等片刻。大约 30 秒后，回到设置窗口，选择“Open the Web UI”，浏览器会自动打开 OpenClaw 的可视化管理页面。

### 9. 快速测试
完成上述步骤后，可以先做个简单测试，确认本地运行正常。

## 六、把 OpenClaw 接入飞书机器人

要让 OpenClaw 在飞书里工作，首先需要在飞书开放平台创建机器人。

### 1. 进入飞书开发者后台
没有飞书账号的需要先注册，然后点击右上角进入“开发者后台”。

### 2. 创建应用
在开发者后台中新建应用。

### 3. 填写应用信息
按照提示完成应用基础信息的填写。

### 4. 获取应用凭证
创建完成后，记录下你的 AppID 和 AppSecret，后续配置插件会用到。

### 5. 给应用添加机器人
为应用添加机器人功能。

### 6. 配置应用权限
把与即时通讯相关的全部权限全部开通。

### 7. 创建版本并发布
创建版本并发布，随后在飞书客户端进行审批。

### 8. 安装并配置飞书插件
打开 PowerShell，输入以下命令安装飞书插件：

```bash
openclaw plugins install @m1heng-clawd/feishu
```

安装成功后，打开一个新的命令窗口，输入配置命令：

```bash
openclaw config
```

接下来按照提示完成配置：选择渠道、选择配置链接、输入飞书的 AppID 和 AppSecret、域名选择中国、接受群组聊天、完成配置并选“是”、选“开启”、选“继续”完成配置。

配置完成后，重启服务使设置生效。你应该能看到飞书插件已成功配置。

### 9. 回到飞书后台设置事件回调
在飞书开发者后台中，选择“使用长连接接收事件”。此时原来灰色不可点击的“添加事件”按钮将变为可点击状态。

- 添加“接收消息”事件；
- 给应用开通“获取通讯录基本信息”的权限；
- 重新发布版本（发布为在线应用即可）。

完成后，你就可以在飞书客户端或手机飞书 App 中与 AI 助手对话了。

### 10. 在飞书中和 OpenClaw 对话
打开飞书客户端或手机 App，找到刚才创建的机器人，即可开始对话。例如，你可以让机器人告诉你某个文档的内容，它就会帮你读取并回答。

## 七、访问 Web 控制面板

配置完成后，PowerShell 窗口底部会显示控制面板链接，格式类似：

```
Control UI: http://127.0.0.1:18789
```

复制完整链接，在浏览器中打开，即可进入可视化 UI 管理界面。

## 八、常用命令速查表

| 命令 | 作用 |
|------|------|
| openclaw onboard | 重新进入配置向导 |
| openclaw status | 查看运行状态 |
| openclaw health | 健康检查 |
| openclaw gateway start | 启动服务 |
| openclaw gateway stop | 停止服务 |
| openclaw update | 更新到最新版本 |
| openclaw doctor | 诊断问题 |
| openclaw uninstall | 卸载 OpenClaw |

## 九、常见问题排查

**Q1：安装飞书插件提示 “spawn npm ENOENT”**

这可能是 OpenClaw 的一个 Bug。你可以等待官方更新，也可以前往官方仓库提 Issue。

**解决步骤**：
找到代码文件：
`C:\Users\Administrator\AppData\Roaming\fnm\node-versions\v22.14.0\installation\node_modules\openclaw\dist\process\exec.js`

定位到 `runCommandWithTimeout` 函数中的 `spawn` 调用，将以下内容：

```js
const stdio = resolveCommandStdio({ hasInput, preferInherit: true });
const child = spawn(argv[0], argv.slice(1), {
    stdio,
    cwd,
    env: resolvedEnv,
    windowsVerbatimArguments,
});
```

改为：

```js
const stdio = resolveCommandStdio({ hasInput, preferInherit: true });
// On Windows, npm must be spawned with shell: true or use .cmd extension
let command = argv[0];
let useShell = false;
if (process.platform === "win32" && path.basename(command) === "npm") {
    useShell = true;
}
const child = spawn(command, argv.slice(1), {
    stdio,
    cwd,
    env: resolvedEnv,
    shell: useShell,
});
```

**Q2：提示 “openclaw 命令找不到”**

关闭所有 PowerShell 窗口，重新打开即可。如果仍无效，执行 `exec bash` 或重启电脑。

**Q3：安装卡住不动**

按 `Ctrl + C` 中断当前操作，然后执行 `openclaw doctor` 检查问题。如提示网络问题，请检查防火墙设置。

**Q4：API Key 配置错误**

执行 `openclaw onboard` 重新进入配置向导，选择重新配置 API Key，并确保密钥格式正确。

**Q5：端口 18789 被占用**

使用其他端口启动服务：

```bash
openclaw gateway --port 18790
```

## 十、费用说明

OpenClaw 软件本身完全免费，主要成本来自 AI 模型 API 调用。建议选择国产大模型，可以有效降低使用成本。

## 结语

OpenClaw 代表了个人 AI 助理的未来趋势——从“聊天工具”进化为“执行工具”。虽然目前的配置过程对新手用户有一定门槛，但一旦设置完成，你将拥有一个 24/7 待命的超级助手，真正让 AI 在聊天软件里帮你干活。