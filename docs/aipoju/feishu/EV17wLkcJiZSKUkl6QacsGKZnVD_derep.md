# 零成本部署 OpenClaw + 飞书对接，ClawHub 技能自动写入表格

各位好，我是XXX，祝新年开工顺利，效率翻倍！本期带来硬核干货：手把手教你免费在云端搭建 OpenClaw，并流畅对接飞书。我们以一个完整实战为例——只需下达一句话，AI 就会自动从 ClawHub 抓取感兴趣的项目，并把信息整理进飞书表格，助你完全打通这套自动化流程。准备好了吗？我们立即出发！

## 1. 前言

提到 OpenClaw（网友亲切地叫它"小龙虾"），这个工具近期确实很火。但我此前一直是"很想尝试，却观望不前"的状态。缘何如此？主要是自行部署的门槛和开销都不低——要么需要一台性能不错的 Mac Mini 或闲置电脑，还要摆弄虚拟机；要么就得自掏腰包租云服务器。外加它被吐槽为"Token 大户"，这些现实困难一度让我望而却步，迟迟不敢着手。

![](img/f5b7404af50f1fa0eb552709ac3a9a6a.png)

直到前天跟影子鱼随便聊天，他告诉我个好消息：腾讯云现在有活动，直接赠送一个月服务器使用权！更棒的是，里面还自带开箱即用的 OpenClaw 部署模板。我半信半疑去试了试，没想到真的"白嫖"成功了。

![](img/6968a6e12b08621578c5be9936a5c8b5.png)

趁着这波免费资源，我花了大半天时间摸索，不仅顺利把"小龙虾"接入飞书，还让它漂漂亮亮完成了一个自动化实战：在 ClawHub 上抓取感兴趣的 skill 数据，并自动写入飞书表格。

好东西当然要分享给大家，今天我就把这套零成本、手把手的完整实操路线全盘托出。要是你也对 OpenClaw 感兴趣，却一直受限于成本和门槛，这篇教程绝对值得收藏，赶紧跟上我的步伐，一起动手折腾吧！

## 2. 在腾讯云上部署 OpenClaw（零成本薅羊毛）

### 2.1 零元领取云服务器

近期腾讯云编程助手 CodeBuddy 国际版推出了新年活动（https://www.codebuddy.ai/promotion/?ref=aty270wway），只要下载 CodeBuddy 软件并完成相应操作，就能领取相应礼品，涵盖红包封面和免费云服务器资源。

![](img/73e1da3fc5da8dc11e421d3244eed3f8.png)

第一步，点击【下载】按钮，浏览器会立即开始下载。找到下载到本地的 .exe 安装文件，双击运行，启动安装向导。点击【Get Start】按钮，继续下一步。

![](img/4dddb190fb45113e7739ff01d9bc9ddc.png)

选定界面语言与主题（浅色或深色），点击【继续】推进。在导入配置这一环，如你希望 CodeBuddy 继承 VS Code 或 Cursor 的设置，可任选其一导入，也可以直接点击底部的【跳过】按钮，略过本步骤。

![](img/0e8c8258b5f058d29f95cb129589fff9.png)

点击【登录】按钮完成账号登录，浏览器页面会随即弹出。

![](img/d5779651317e851ba5af3b50c9edac37.png)

在浏览器页面中选择注册渠道，CodeBuddy 支持使用 Google 账号或 GitHub 账号注册，注册完成后自行登录并返回 CodeBuddy 软件界面即可。

![](img/4d59ae4c86ac5483402e8bb27616bf60.png)

进入 CodeBuddy 软件初始化界面后，会出现活动领取指引，点击【立即领取】跳转至浏览器页面。

![](img/9c8b3640091ea06046fe301f606762bb.png)

我们先来领红包封面，领取门槛很简单：在 CodeBuddy 对话框内发送 /help 指令即可。

![](img/0f867685cafa4d7fae02f055ee27addc.png)

回到 CodeBuddy 软件，找到右下角底部的对话框，输入指令 /help 并点击发送按钮。

![](img/850738b20c5239d15dea442a8893c511.png)

等待指令响应完毕后，底部会弹出领取红包的指引链接，点击【Click here to claim】会打开浏览器界面，按照指引即可轻松完成红包封面领取。

![](img/7ab59d7c129b6bb29dd98f0af11e38bf.png)

停留在浏览器界面，继续领取【实战礼】，该奖励为免费云服务器资源（使用期一个月），点击【立即领奖】。

![](img/50548f48f271a82b4c07b1a42fa30193.png)

CodeBuddy 软件会弹出新的登录窗口，点击【🛰️快捷登录】将跳转至新的授权页面。

![](img/040333ae5e5431a64762be3cfecd31e7.png)

点击底部【授权】按钮，将跳转至服务器购买界面（金额为 0）。

![](img/faff7a5a3abfc99756f6bff6be1dcde5.png)

点击【立即购买】按钮。

![](img/da156c2bb6a20e58791dd01960c816df.png)

此时会弹出 Windows 安全中心警报弹窗，点击【允许访问】，返回 CodeBuddy 软件并点击【立即支付】。

![](img/1cb0499b2ecbd5e855bf21d9808912ce.png)

可以看到购买已成功，接下来的操作是前往腾讯云服务器管理界面，集成 OpenClaw 模板。

![](img/4d344fda5db69ab20fec8ed9e761e055.png)

### 2.2 安装 OpenClaw 应用模板

打开浏览器，访问 https://console.cloud.tencent.com/?Is=sdk-topnav 进入腾讯云控制台，可看到服务器资源已下发，点击进入即可查看服务器详情。

![](img/0ba64cbf01c0bf8a9b417123a20079db.png)

此时我们进入了云服务器管理页面，可以看到这台服务器正是刚刚免费领取到的那台。

![](img/2b82e5bb3c695628953576ba2d31630f.png)

点击服务器详情页的三个横点，在弹出的菜单中选择【重装系统】。

![](img/fb7a0909f9365952d3c7160b538192a9.png)

点击【使用应用模板】，再点击【OpenClaw（Clawdbot）】。

![](img/9604603ed098574a5d88ea19dc71195f.png)

在登录凭证栏中选择【自定义密码】，输入密码并确认，备份选项栏选择【无需备份，直接重装】，点击底部【确定】按钮。

![](img/3fabc8356591be32c6e560dc6d78c5dc.png)

系统重装成功后会跳转至新界面，点击【应用管理】开始配置模型，我这里选用的是 MinMax 的 CodingPlan。

![](img/61eeb4b1ea0af5d4a33a4f2b2bc8c19a.png)

## 3. OpenClaw 接入飞书

### 3.1 飞书应用创建与权限设置

前往飞书开放平台（https://open.feishu.cn/app?lang=zh-CN），点击【创建企业自建应用】，在弹出窗口中输入【应用名称】、【应用描述】，上传应用图标，点击【创建】按钮。

![](img/1df6c9004f68e05c310041ff9186a276.png)

进入【添加应用能力】页面，找到机器人并点击【添加】按钮。

![](img/71333a7b026aac8a8b17a29b0ccc6bc2.png)

转到【权限管理】页面，点击【批量导入/导出权限】。填入以下 JSON 代码后，点击【下一步，确认新增权限】。

```
{
  &quot;scopes&quot;: {
    &quot;tenant&quot;: [
      &quot;aily:file:read&quot;,
      &quot;aily:file:write&quot;,
      &quot;application:application.app_message_stats.overview:readonly&quot;,
      &quot;application:application:self_manage&quot;,
      &quot;application:bot.menu:write&quot;,
      &quot;cardkit:card:write&quot;,
      &quot;contact:user.employee_id:readonly&quot;,
      &quot;corehr:file:download&quot;,
      &quot;docs:document.content:read&quot;,
      &quot;event:ip_list&quot;,
      &quot;im:chat&quot;,
      &quot;im:chat.access_event.bot_p2p_chat:read&quot;,
      &quot;im:chat.members:bot_access&quot;,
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
    &quot;user&quot;: [&quot;aily:file:read&quot;, &quot;aily:file:write&quot;, &quot;im:chat.access_event.bot_p2p_chat:read&quot;]
  }
}
```

![](img/73f462b744049754b70fbed8442fda3b.png)

### 3.2 激活飞书长连接

返回云服务器管理页面，点击【概要】找到【服务器登录】，点击进入服务器后台命令行面板。

![](img/ecdd55d2192fdf9f41f8b1b4866e0c34.png)

此时已跳转至服务器命令行面板，依次输入命令 mkdir -p /workspace/projects/workspace/config/ 和 cd /workspace/projects/workspace/config/。

![](img/2239eba0c460c8f543d54a066a9ae657.png)

接着安装飞书官方 SDK 和 python3，分别输入以下命令：yum install -y python3 python3-pip，以及 pip install lark-oapi -U -i https://pypi.tuna.tsinghua.edu.cn/simple。

创建飞书长链接脚本，输入以下命令：

```
cat &gt; feishu_long_conn_official.py &lt;&lt; &#x27;EOF&#x27;
import lark_oapi as lark

# 你的最新飞书密钥（已替换）
APP_ID = &quot;飞书应用appid&quot;
APP_SECRET = &quot;飞书应用appsecret&quot;

# 事件处理函数（仅用于建立连接）
def do_p2_im_message_receive_v1(data: lark.im.v1.P2ImMessageReceiveV1) -&gt; None:
    print(f&#x27;[收到消息事件], 数据: {lark.JSON.marshal(data, indent=4)}&#x27;)

# 构建官方事件处理器
event_handler = lark.EventDispatcherHandler.builder(&quot;&quot;, &quot;&quot;) \
    .register_p2_im_message_receive_v1(do_p2_im_message_receive_v1) \
    .build()

# 启动长连接
def main():
    cli = lark.ws.Client(APP_ID, APP_SECRET,
                         event_handler=event_handler,
                         log_level=lark.LogLevel.DEBUG)
    print(&quot;✅ 正在建立飞书长连接...&quot;)
    print(&quot;🔔 连接成功后请去飞书后台点击「保存」，完成后按 Ctrl+C 退出&quot;)
    cli.start()

if __name__ == &quot;__main__&quot;:
    main()
EOF
```

APP_ID 和 APP_SECRET 可以在飞书应用界面的【凭证与基础信息】中获取。

![](img/ef119eacbab75fed7adef292d7a84a94.png)

创建 feishu.json 文件。

```
cat &gt; feishu.json &lt;&lt; &#x27;EOF&#x27;
{
  &quot;app_id&quot;: &quot;飞书应用appid&quot;,
  &quot;app_secret&quot;: &quot;飞书应用appsecret&quot;,
  &quot;event_mode&quot;: &quot;long_connection&quot;,
  &quot;event_types&quot;: [&quot;im.message.receive_v1&quot;],
  &quot;sdk_package&quot;: &quot;lark-oapi&quot;,
  &quot;log_level&quot;: &quot;DEBUG&quot;
}
EOF
```

![](img/98bc29c7ef72bc6a92812018551444ee.png)

输入命令 python3 feishu_long_conn_official.py 启动临时长链接。

![](img/8cfc0f7a15c8b269947ea90ecb9b05ae.png)

返回飞书应用界面的【事件与回调】，点击【事件配置】—【订阅方式】旁边的编辑图标。选择【使用长链接接收事件】，点击【保存】按钮。

![](img/5c9937f975d80e909f47a3bb2179f40f.png)

点击【添加事件】按钮，在弹出的添加事件窗口中添加 im.message.receive_v1 事件。

![](img/8d8ffe95c75af231b2c821dd18109f09.png)

点击【回调配置】—【订阅方式】旁边的编辑图标。选择【使用长链接接收回调】，点击【保存】按钮。

![](img/8dca86fa6f5e04487a32c6aeeb8e67b9.png)

点击【版本管理与发布】发布应用，点击【创建版本】按钮，填写版本信息后提交审核并发布，等待管理员审批（企业自建应用通常会自动通过）。

![](img/584a38d9f278f9aad8858b075b7b4ab5.png)

回到服务器命令行面板，按住 ctrl+c 退出长链接，输入 OpenClaw plugins list 即可查看飞书插件是否可用，如果显示 disable，需要输入 OpenClaw plugins enable feishu 命令。

![](img/d3c57944e94a9c77ac8b8e8337281469.png)

回到服务器管理界面，点击【应用管理】页面，在通道处配置飞书应用的 appid 和 secret，点击【添加并应用】。

![](img/d1934b083483b1b11ca68bb90b0d8ab9.png)

### 3.3 飞书对话测试

在飞书中找到我们刚发布的应用“XXX的第三只小龙虾”，点击进入对话，第一次会话可能会出点小问题，提示权限不足。

![](img/1c22ae7d0f266968b5780b6163226346.png)

进入飞书开放平台—开发者后台，找到该应用，进入应用页面添加权限。

![](img/06c9369b5c35083f055bde2d3635693c.png)

点击【版本管理与发布】发布应用，点击【创建版本】按钮，填写版本信息后提交审核并发布，重新进入“XXX的第三只小龙虾”会话界面，即可正常使用。

![](img/819f45d6fbc0d1b18148037c293a6f0f.png)

## 4. 抓取 ClawHub 技能并同步至飞书表格

完成以上操作后，OpenClaw 已顺利安装并与飞书打通。接下来，我们将运行一个简单的实战项目：OpenClaw 调用 find-skills 获取 ClawHub 上符合需求的 skill，并将信息写入飞书多维表格。

很多朋友习惯在ClawHub上寻找合适的项目，惯用做法是登录平台、手动搜索skill，再把信息一条条记到本地文档里。今天这篇实操教程，将教你用OpenClaw只需一句指令，就能把符合条件的skill信息直接写进飞书多维表格。

![](img/af94747170b61ef998b8ed81f8b63549.png)

来到飞书多维表格，你会发现数据已经被顺利写入。

![](img/7430bf500cb18adbff0b877d312b75d0.png)

### 4.1. 出发前必做的准备工作

在动手实操之前，先完成以下准备步骤：

1. 新建一张空白的飞书多维表格。你可以自行创建，也可以使用[GitHub Agent Skills 监控面板](https://pa23ntdf1gf.feishu.cn/base/GKAEbYlF7abvpaspRdycEFe5nBg?from=from_copylink)中OpenClaw生成的版本，亦或直接套用我提供的模板。

2. 为飞书应用开通所需权限并重新发布：
   - 检索 bitable，勾选全部相关权限；
   - 检索 base，勾选全部相关权限。

3. 将该应用添加到飞书多维表格，并授予可编辑权限。

![](img/434acafb2b8b3332af481a0c99197d7a.png)

### 4.2. 项目实战演练

#### 4.2.1 在OpenClaw中集成find-skills

##### find-skills简介

在ClawHub平台上，find-skills 是专为OpenClaw AI Agent框架开发的核心元技能。它能让用户迅速发现、匹配、安装以及升级OpenClaw生态里的各类技能插件，堪称探索这个生态的必备向导。

![](img/e1b461f439409cad046f861a8264eb5b.png)

集成find-skills主要有两种配置路径。

##### 路径一：云端快速配置

进入云服务器管理后台，找到【应用管理】，在输入框中填写技能名（**find-skills**），随后点击【安装技能】。

![](img/7335e6ad14ddc96fa16fde31a2a8274d.png)

若不确定技能名称，点击【获取更多Skills？】即可跳转至[ClawHub](https://clawhub.ai/)。在网站内搜索目标技能，复制其名称后粘贴回去即可。

![](img/fe4b9877596d646ce4ab7e5b5ce770e9.png)

##### 路径二：本地上传方式

本地上传方式更适合整合你自行开发的skill。操作也很简单：把skill文件拖入服务器的/root/.OpenClaw/workspace/skills/文件夹就完成了。

![](img/91865f6c81ca45ba9afb816fc7c4b487.png)

#### 4.2.2 效果验证

集成完成后，可在对话窗口中核对。你会发现find-skills以及我个人开发的xfc-feishu-master技能，都已经成功加入OpenClaw。

![](img/6f442e6222b31b3aac114c09181c504c.png)

接下来尝试发送一条指令，让find-skills检索当前热度最高的5个skill，并将结果填入你的飞书表格：[替换为你自己的飞书表格链接]。

![](img/4db4e77e616a12bddbd5f52ba3bd501c.png)

打开飞书多维表格，即可看到数据已被顺利写入。

![](img/d282555d7b19f8c10f6a9a8d3f7408d8.png)

如果想进一步优化，还可以设置定时任务，让你的小龙虾每天自动把热门skill信息填进飞书表格。本期教程暂时告一段落，更多OpenClaw的玩法，欢迎在评论区一起探讨。

## 5. 结语

至此，这趟零成本且手把手的OpenClaw部署与飞书接入之旅就圆满收官了。回想文章开头提到的，我们起初或许都被高昂的硬件开支和复杂的虚拟机配置所劝退。但只要按照本教程逐步操作，你就会发现，拥有一台运行在云端的专属AI智能体，其实并没有那么遥不可及。

如果本次分享对你有所帮助，欢迎点赞、收藏、转发一键三连支持XXX，我们下期再见~

![](img/0c6c48f4f96e0f14f2487007794a0450.png)
