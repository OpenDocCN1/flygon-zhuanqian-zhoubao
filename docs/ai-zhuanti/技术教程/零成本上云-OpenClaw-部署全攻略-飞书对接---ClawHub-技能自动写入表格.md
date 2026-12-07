# 零成本上云！OpenClaw 部署全攻略：飞书对接 + ClawHub 技能自动写入表格

大家好，我是XXX！新年伊始，祝大家开工大吉，效率翻倍。今天带来一份硬核实操：零成本在云端搭建 OpenClaw，并顺畅接入飞书。以一个完整案例贯穿——只需下达一句话，AI 就能自动从 ClawHub 抓取你关注的项目，并乖乖填进飞书表格，帮你把自动化流程完整跑通。准备好？马上出发！

先聊聊 OpenClaw（圈内戏称为“小龙虾”）。这个工具热度很高，但我之前一直观望没入手。原因很简单：自行部署门槛与成本都不低。要么得有高配 Mac Mini 或闲置电脑（还得折腾虚拟机），要么就得自掏腰包租云服务器。再加上它被吐槽是“Token 大户”，这些门槛叠加，让我一度望而却步，不敢轻易尝试。

![](img/d3971626264ff6c0a495e15743e93301.png)

转机出现在昨天。跟影子鱼聊天时，他爆料：腾讯云现在有活动，直接免费送一个月服务器！更惊喜的是，系统内置了现成的 OpenClaw 部署模板。我半信半疑去试了试，结果真的“薅”到了。

![](img/21b4311ffb535c126adf80d8617a54d5.png)

借着这波免费资源，我花了大半天时间摸索，不仅让“小龙虾”顺利接入飞书，还完成了一个自动化实战：在 ClawHub 抓取感兴趣的 skill 数据，并自动写入飞书表格。

好东西当然要分享。今天我就把这套“零成本+手把手”的保姆级路线完整公开。如果你也对 OpenClaw 感兴趣，却被成本和门槛劝退，这篇教程值得你收藏，赶紧跟上我的节奏一起动手！



---

### 飞书文档内容

# 零成本上云！OpenClaw 部署全攻略：飞书对接 + ClawHub 技能自动写入表格

大家好，我是XXX！新年伊始，祝大家开工大吉，效率翻倍。今天带来一份硬核实操：零成本在云端搭建 OpenClaw，并顺畅接入飞书。以一个完整案例贯穿——只需下达一句话，AI 就能自动从 ClawHub 抓取你关注的项目，并乖乖填进飞书表格，帮你把自动化流程完整跑通。准备好？马上出发！

1. 前言

先聊聊 OpenClaw（圈内戏称为“小龙虾”）。这个工具热度很高，但我之前一直观望没入手。原因很简单：自行部署门槛与成本都不低。要么得有高配 Mac Mini 或闲置电脑（还得折腾虚拟机），要么就得自掏腰包租云服务器。再加上它被吐槽是“Token 大户”，这些门槛叠加，让我一度望而却步，不敢轻易尝试。

image.png

转机出现在昨天。跟影子鱼聊天时，他爆料：腾讯云现在有活动，直接免费送一个月服务器！更惊喜的是，系统内置了现成的 OpenClaw 部署模板。我半信半疑去试了试，结果真的“薅”到了。

借着这波免费资源，我花了大半天时间摸索，不仅让“小龙虾”顺利接入飞书，还完成了一个自动化实战：在 ClawHub 抓取感兴趣的 skill 数据，并自动写入飞书表格。

image.png

好东西当然要分享。今天我就把这套“零成本+手把手”的保姆级路线完整公开。如果你也对 OpenClaw 感兴趣，却被成本和门槛劝退，这篇教程值得你收藏，赶紧跟上我的节奏一起动手！

2. 在腾讯云上部署 OpenClaw（免费薅羊毛指南）

2.1 免费领云服务器

最近，腾讯云编程工具 CodeBuddy 国际版推出新年活动（https://www.codebuddy.ai/promotion/?ref=aty270wway），下载 CodeBuddy 软件并完成相应操作，即可领取礼品，涵盖红包封面和免费云服务器资源。

首先点击【下载】按钮，浏览器会开启下载进程。双击本地路径下的 .exe 文件，开始安装。点击【Get Start】进入下一步。

image.png

选择语言和主题（浅色或深色），点击【继续】。在导入配置处，如果你希望 CodeBuddy 继承 VS Code 或 Cursor 的配置，可以任选其一导入，也可以点击底部【跳过】按钮跳过。

image.png

点击【登录】按钮，即会弹出浏览器界面。

image.png

在浏览器界面中选择注册方式，CodeBuddy 支持 Google 账号或 GitHub 账号注册。注册后自行登录并回到 CodeBuddy 软件界面。

image.png

在 CodeBuddy 软件的初始化界面有活动领取指引，点击【立即领取】跳转至浏览器界面。

image.png

先把红包封面领了，领取条件只要在 CodeBuddy 对话框内发送 /help 指令即可。

image.png

回到 CodeBuddy 软件，找到右下角底部的对话框，输入指令 /help 并点击发送按钮。

image.png

等待指令响应完毕，底部会弹出领取红包的指引链接，点击【Click here to claim】会弹出浏览器界面，按照指引即可轻松完成红包封面领取。

image.png

停留在浏览器界面，继续领取【实战礼】，这个奖励是免费的云服务器资源（可使用一个月），点击【立即领奖】。

image.png

CodeBuddy 软件会新增弹窗登录，点击【🛰️快捷登录】会跳转到新的授权界面。

image.png

点击底部【授权】按钮，跳转到服务器购买界面（金额是 0）。

image.png

点击【立即购买】按钮。

image.png

此刻会弹出 Windows 安全中心警报弹窗，点击【允许访问】，回到 CodeBuddy 软件点击【立即支付】。

image.png

可以看到购买成功了，接下来的操作就是去腾讯云服务器的管理界面集成 OpenClaw 模板。

image.png

2.2 集成 OpenClaw 模板

打开浏览器，输入网址 https://console.cloud.tencent.com/?Is=sdk-topnav 来到腾讯云控制台，可以看到服务器资源已经下发，点击进入查看服务器详情。

image.png

现在来到了云服务器管理页面，可以看到这台服务器就是刚刚免费领取到的。

image.png

点击服务器详情里的三个横点，在弹开的菜单中选择【重装系统】。

image.png

点击【使用应用模板】，点击【OpenClaw（Clawdbot）】。

image.png

在登录凭证栏中选择【自定义密码】，输入密码和确认密码，备份选项栏选择【无需备份，直接重装】，点击底部【确定】按钮。

image.png

重装系统成功后会跳转至新界面，点击【应用管理】开始配置模型，我这边用的是 MinMax 的 CodingPlan。

image.png

3. OpenClaw 接入飞书

3.1 应用初始化及权限配置

来到飞书开放平台（https://open.feishu.cn/app?lang=zh-CN），点击【创建企业自建应用】，在新增弹窗中输入【应用名称】、【应用描述】，上传应用图标，点击【创建】按钮。

image.png

来到【添加应用能力】页面，找到机器人点击【添加】按钮。

image.png

来到【权限管理】页面，点击【批量导入/导出权限】。填入以下 JSON 代码后点击【下一步，确认新增权限】。

{
  "scopes": {
    "tenant": [
      "aily:file:read",
      "aily:file:write",
      "application:application.app_message_stats.overview:readonly",
      "application:application:self_manage",
      "application:bot.menu:write",
      "cardkit:card:write",
      "contact:user.employee_id:readonly",
      "corehr:file:download",
      "docs:document.content:read",
      "event:ip_list",
      "im:chat",
      "im:chat.access_event.bot_p2p_chat:read",
      "im:chat.members:bot_access",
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
    "user": ["aily:file:read", "aily:file:write", "im:chat.access_event.bot_p2p_chat:read"]
  }
}

image.png

3.2 开启长链接

回到云服务器管理页面，点击【概要】找到服务器登录，点击进入服务器后台命令行面板。

image.png

现在跳转到了服务器命令行面板，输入命令 mkdir -p /workspace/projects/workspace/config/ 和 cd /workspace/projects/workspace/config/。

image.png

安装飞书官方 SDK 和 python3，分别输入 yum install -y python3 python3-pip 和 pip install lark-oapi -U -i https://pypi.tuna.tsinghua.edu.cn/simple。

image.png

创建飞书长链接脚本，输入以下命令：

cat > feishu_long_conn_official.py << 'EOF'

import lark_oapi as lark

# 你的最新飞书密钥（已替换）

APP_ID = "飞书应用appid"

APP_SECRET = "飞书应用appsecret"

# 事件处理函数（仅用于建立连接）

def do_p2_im_message_receive_v1(data: lark.im.v1.P2ImMessageReceiveV1) -> None:

    print(f'[收到消息事件], 数据: {lark.JSON.marshal(data, indent=4)}')

# 构建官方事件处理器

event_handler = lark.EventDispatcherHandler.builder("", "") \

    .register_p2_im_message_receive_v1(do_p2_im_message_receive_v1) \

    .build()

# 启动长连接

def main():

    cli = lark.ws.Client(APP_ID, APP_SECRET,

                         event_handler=event_handler,

                         log_level=lark.LogLevel.DEBUG)

    print("✅ 正在建立飞书长连接...")

    print("🔔 连接成功后请去飞书后台点击「保存」，完成后按 Ctrl+C 退出")

    cli.start()

if __name__ == "__main__":

    main()

EOF

APP_ID 和 APP_SECRET 可以去飞书应用界面的【凭证与基础信息】处获取。

image.png

创建 feishu.json 文件：

cat > feishu.json << 'EOF'

{

  "app_id": "飞书应用appid",

  "app_secret": "飞书应用appsecret",

  "event_mode": "long_connection",

  "event_types": ["im.message.receive_v1"],

  "sdk_package": "lark-oapi",

  "log_level": "DEBUG"

}

EOF

image.png

输入命令 python3 feishu_long_conn_official.py 启动临时长链接。

image.png

回到飞书应用界面的【事件与回调】，点击【事件配置】—【订阅方式】旁边的小笔。选择使用长链接接收事件，点击【保存】按钮。

image.png

点击【添加事件】按钮，在弹出的添加事件弹窗中添加 im.message.receive_v1 事件。

image.png

点击【回调配置】—【订阅方式】旁边的小笔。选择使用长链接接收回调，点击【保存】按钮。

image.png

点击【版本管理与发布】发布应用，点击【创建版本】按钮，填写版本信息后提交审核并发布，等待管理员审批（企业自建应用通常自动通过）。

image.png

回到服务器命令行面板，按住 ctrl+c 退出长链接，输入 OpenClaw plugins list 可以看到飞书插件可用，如果是 disable 需要输入 OpenClaw plugins enable feishu 命令。

image.png

回到服务器管理界面，点击【应用管理】面，在通道处配置飞书应用的 appid 和 secret，点击【添加并应用】

image.png

3.3 对话测试

在飞书找到我们刚刚发布的应用“XXX的第三只小龙虾”，直接点击进入对话，第一次会话有点小问题，显示权限不足。

image.png

进入飞书开放平台—开发者后台找到应用，进入应用添加权限。

image.png

点击【版本管理与发布】发布应用，点击【创建版本】按钮，填写版本信息后提交审核并发布，重新进入“XXX的第三只小龙虾”会话界面，已经可以正常使用了。

image.png

4. 从 ClawHub 获取 skill 并写入飞书表格

经过一系列操作 OpenClaw 总算装上并和飞书打通了，接下来带大家跑一个简单的实战项目，OpenClaw 调用 find-skills 获取 ClawHub 上符合需求的 skill 并写入信息到飞书多维表格。

这个实战的需求背景是针对总要去 ClawHub 上找项目的朋友，我们常规的办法是登录 ClawHub，手动检索 skill 信息，记录到本地文件。现在我要教你的实战是利用 OpenClaw 实现一句话将符合你需求的 skill 信息写入飞书表格中。

image.png

来到飞书多维表格发现数据被顺利写入了

image.png

4.1 前置准备

开始实战前需要做几个前置的准备：

创建飞书空多维表格。可以自己建或者让 OpenClaw 建，也可以直接用我的模板 GitHub Agent Skills 监控面板

飞书应用开通相应权限并重新发布

搜索 bitable → 添加所有相关权限

搜索 base → 添加所有相关权限

在飞书多维表格中把应用添加为可编辑权限

image.png

4.2 项目实战

4.2.1 OpenClaw 集成 find-skills

find-skills 简介

find-skills 是 ClawHub 平台上适配 OpenClaw AI Agent 框架的核心元技能，能帮用户快速发现、匹配、安装并更新 OpenClaw 生态中所需的各类技能插件，是探索该生态的必备导航工具。

image.png

集成方法有两种配置方式。

方式 1：云端简单配置

回到云服务器管理界面，点击【应用管理】，点击输入技能名称（find-skills），点击【安装技能】按钮。

image.png

技能名称的获取可点击【获取更多 Skills？】按钮，网页会跳转到 ClawHub，在这里可以搜索我们想要的技能，把名称复制，粘贴过去就行。

image.png

方式 2：本地上传

这种方式适合集成你自己创建的 skill。只要将 skill 文件拖动到服务器的 /root/.OpenClaw/workspace/skills/ 目录即可。

image.png

4.2.2 效果测试

skill 集成完成后可以在对话框中确认一下。可以看到 find-skills 和我自己开发的技能 xfc-feishu-master 都被集成到了 OpenClaw。

image.png

现在发送一个指令利用 find-skills 搜索 5 个热度最高的 skill，把信息写入：[替换为你自己的飞书表格链接]。

image.png

进入到飞书多维表格可以看到数据已经被顺利写入。

image.png

还可以更进一步设置定时任务，让你的小龙虾每天定时把热门 skill 信息自动填入你的飞书，今天的教程就到这边了，有更多 OpenClaw 玩法可以在评论区交流哦~

5. 结语

到这里，咱们这趟零成本 + 手把手的 OpenClaw 部署与飞书接入之旅就圆满结束啦！回想前言里提到的，咱们一开始可能都被高昂的硬件成本、复杂的虚拟机配置给吓退过。但跟着这篇教程一步步走下来，你会发现，拥有一台跑在云端的专属 AI 智能体并没有想象中那么遥不可及。

如本次分享对你有帮助，欢迎一键三连支持一下XXX，我们下期再见～

HcFjbbeuwoFwXbxFIoycJ229nXd.png