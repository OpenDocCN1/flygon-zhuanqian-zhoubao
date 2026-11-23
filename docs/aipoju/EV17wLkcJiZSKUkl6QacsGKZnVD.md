# 喂饭级教程！免费部署云端 OpenClaw + 打通飞书，自动抓取 ClawHub 技能并写入飞书表格

> 来源：[https://pa23ntdf1gf.feishu.cn/docx/YkGndXW6toFXW9x9rYhcwh2JnMc](https://pa23ntdf1gf.feishu.cn/docx/YkGndXW6toFXW9x9rYhcwh2JnMc)

大家好，我是小肥肠！祝大家开工大吉，新的一年效率翻倍~ 今天给大家整点硬核干货：手把手教你零成**本在云端部署 OpenClaw，并丝滑**接入飞书。我们将通过一个完整的实战案例——一句话让 AI 去 ClawHub 抓取感兴趣的项目信息，并乖乖填进飞书表格里，带你彻底打通这套自动化工作流。准备好了吗？马上发车！

## 1. 前言

OpenClaw（大家戏称的**"小龙虾"****）的热度已**经火了一阵子了，但我前期其实一直处于眼馋但观望的状态。为什么？因为据我了解，自己上手部署的门**槛和成本真不低：要么得有**一台高配的 Mac Mini 或者闲置电脑（还得折腾虚拟机），要么就得自费买云服务器。再加上听说它是个"吃 Token 狂魔"，这几座大山直接把我给劝退了，一直不敢轻易碰。

![](img/f5b7404af50f1fa0eb552709ac3a9a6a.png)

直到**昨天和**影子鱼闲聊，他告诉我一个好消息：腾讯云现在有活动，直接免费送一个月服务器！更香的是，里面还自带了现成的 OpenClaw 部署模板。我半信半疑地去试了试水，没想到真的"薅"到了。

**借着这波免**费资源，我花了大半天时间折腾，不仅把"小龙虾"顺利接入了飞书，还让它漂亮地完成了一个自动化实战任务：在 ClawHub上抓取感兴趣的skill数据，并自动写入飞书表格。

![](img/6968a6e12b08621578c5be9936a5c8b5.png)

**独乐乐不如众乐**乐，今天我就把这一整套零成本+手把手的保姆级实操路线全盘托出。如果你也对 OpenClaw 感兴趣却苦于成本和门槛，这篇教程绝对值得你先码后看，赶紧跟上我的节奏一起折腾起来吧！

## 2. 在腾讯云上部署OpenClaw（免费羊毛）

### 2.1 免费获取云服务器

最近腾讯云编程工具 CodeBuddy 国际版重磅推出新年活动（https://www.codebuddy.ai/promotion/?ref=aty270wway），只要下载CodeBuddy软件完成相应操作即可获得对应礼品，涵盖红包封面和免费的云服务器资源。

![](img/73e1da3fc5da8dc11e421d3244eed3f8.png)

首先点击**【下载】**按钮，浏览器会开启下载进程。双击下载到本地**路径下的.exe文件，**开启安装进程。点击【Get Start】进行下一步。

![](img/4dddb190fb45113e7739ff01d9bc9ddc.png)

**选择语言****和主题（浅色或深色**）点**击【继续】进行**下**一步。在导入****配置处如**果你希望CodeBuddy继承VS Code或Cursor的配置可以任选其一进行导入，也可以点击底部【跳过】按钮跳过这个步骤。

![](img/0e8c8258b5f058d29f95cb129589fff9.png)

点击**【登录】**按钮进行登录操作，即可会弹出浏览器界面。

![](img/d5779651317e851ba5af3b50c9edac37.png)

在浏览器界面中选择注册方式，**CodeBuddy**支持**Google账号注册**或**GitHub账号注册**，注册后自行登录回到**CodeBuddy**软件界面即可。

![](img/4d59ae4c86ac5483402e8bb27616bf60.png)

在**CodeBuddy****软件的初始化**界面有活动领取指引，点击【立即领取】跳转至浏览器界面。

![](img/9c8b3640091ea06046fe301f606762bb.png)

**我们先把红包封面领**了，它的领取条件的只要在CodeBuddy对话框内发送/help指令就行。

![](img/0f867685cafa4d7fae02f055ee27addc.png)

回到**CodeBuddy**软件找到右下角底部的对话框，输入指令/help点击发送按钮。

![](img/850738b20c5239d15dea442a8893c511.png)

等待指令响应完毕会在底部弹出领取红包的指引链接，点击【Click here to claim】会弹出浏览器界面，按照指引即可轻松完成红包封面的领取。

![](img/7ab59d7c129b6bb29dd98f0af11e38bf.png)

停留在浏览器界面，继续领取**【实战礼】****，这个奖励是免**费的云服务器资源（可使用一个月），点击【立即领奖】。

![](img/50548f48f271a82b4c07b1a42fa30193.png)

**CodeBuddy**软件会新增弹窗登录，点击**【微信快捷登录】**会跳转到新的授权界面。

![](img/040333ae5e5431a64762be3cfecd31e7.png)

点击底部**【授权】**按钮，跳转到服务器购买界面**（金额是0）**。

![](img/faff7a5a3abfc99756f6bff6be1dcde5.png)

点击**【立即购买】**按钮。

![](img/da156c2bb6a20e58791dd01960c816df.png)

此刻弹出了**windows安全中心警报弹窗**，点击**【允许访问】**，回到**CodeBuddy软件**点击**【立即支付】**。

![](img/1cb0499b2ecbd5e855bf21d9808912ce.png)

可以看到购买成功了，接下来的操作就是去腾讯云服务器的管理界面集成OpenClaw模板。

![](img/4d344fda5db69ab20fec8ed9e761e055.png)

### 2.2. 集成OpenClaw模板

打开浏览器，输入网址https://console.cloud.tencent.com/?Is=sdk-topnav来到腾讯云控制台，可以看到服务器资源已经下发了，点击进入可以查看服务器详情。

![](img/0ba64cbf01c0bf8a9b417123a20079db.png)

现在我们来到了云服务管理页面，可以看到这台服务器就是我们刚刚免费领取到的。

![](img/2b82e5bb3c695628953576ba2d31630f.png)

点击服务器详情里的三个横点，在弹开的菜单中选择【重装系统】。

![](img/fb7a0909f9365952d3c7160b538192a9.png)

点击【使用应用模板】，点击【OpenClaw（Clawdbot）】。

![](img/9604603ed098574a5d88ea19dc71195f.png)

在登录凭证栏中选择【自定义密码】输入密码和确认密码，备份选项栏选择【无需备份，直接重装】，点击底部【确定】按钮。

![](img/3fabc8356591be32c6e560dc6d78c5dc.png)

重装系统成功后会跳转至新界面，点击【应用管理】开始配置模型，我这边用的是MinMax的CodingPlan。

![](img/61eeb4b1ea0af5d4a33a4f2b2bc8c19a.png)

## 3.  OpenClaw接入飞书

### 3.1. 应用初始化及配置权限

来到飞书开放平台（https://open.feishu.c**n/app?lang**=zh-CN），点**击【创建企业**自**建应用】，在**新增弹窗中输入【应用名称**】、【应**用描述】、上传应用应用图标，点击【创建】按钮。

![](img/1df6c9004f68e05c310041ff9186a276.png)

来到**【添加应用能力】**页面，找到机器人点击**【添加】**按钮**。**

![](img/71333a7b026aac8a8b17a29b0ccc6bc2.png)

来到【权限管理】页面，点击【批量导入/导出权限】。填入以下json代码后点击【下一步，确认新增权限】。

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

### 3.2. 开启长链接

回到云服务管理页面，点击**【概要】**找到**服务器登录**，点击进入服务器后台命令行面板。

![](img/ecdd55d2192fdf9f41f8b1b4866e0c34.png)

现在跳转到了服务器命令行面板，输入命令mkdir -p /workspace/projects/workspace/config/和cd /workspace/projects/workspace/config/

![](img/2239eba0c460c8f543d54a066a9ae657.png)

+   安装飞书官方sdk和python3，分别输入yum install -y python3 python3-pip和 pip install lark-oapi -U -i https://pypi.tuna.tsinghua.edu.cn/simple

+   创建飞书长链接脚本，输入以下命令：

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

**APP_ID和AP**P_SECRET可以去飞书应用界面的【凭证与基础信息】处获取。

![](img/ef119eacbab75fed7adef292d7a84a94.png)

创建feishu.json文件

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

输入命令python3 feishu_long_conn_official.py启动临时长链接

![](img/8cfc0f7a15c8b269947ea90ecb9b05ae.png)

回到飞书应用界面的**【事件与回调】**，点击**【事件配置】—【订阅方式】**旁边的小笔。选择**使用长链接接收事件**，点击**【保存】**按钮。

![](img/5c9937f975d80e909f47a3bb2179f40f.png)

点击**【添加事件】**按钮，在弹出的添加事件弹窗中添加im.message.receive_v1事件。

![](img/8d8ffe95c75af231b2c821dd18109f09.png)

点击**【回调配置】—【订阅方式】**旁边的小笔。选择**使用长链接接收回调**，点击**【保存】**按钮。

![](img/8dca86fa6f5e04487a32c6aeeb8e67b9.png)

点击**【版本管理与发布】**发布应用，点击**【创建版本】**按钮，填写版本信息后提交审核并发布，等待管理员审批（企业自建应用通常自动通过）。

![](img/584a38d9f278f9aad8858b075b7b4ab5.png)

回到服务器命令行面板，按住ctrl+c退出长链接，输入OpenClaw plugins list可以看到飞书插件可用，如果是disable需要输入OpenClaw plugins enable feishu命令。

![](img/d3c57944e94a9c77ac8b8e8337281469.png)

回到服务器管理界面，点击**【应用管理】****面，在通道处配**置飞书应用的appid和secret，点击【添加并应用】

![](img/d1934b083483b1b11ca68bb90b0d8ab9.png)

### 3.3. 对话测试

在飞书找到我们刚刚发布的应用**"小肥肠的第三只小龙虾"**，直接点击进入对话，第一次会话有点小问题，显示权限不足。

![](img/1c22ae7d0f266968b5780b6163226346.png)

进入**飞书开放平台—开发者后台**找到应用，进入应用添加权限。

![](img/06c9369b5c35083f055bde2d3635693c.png)

点击**【版本管理与发布】**发布应用，点击**【创建版本】****按钮，填写版本信息后提交**审核并发布，重新进入"小肥肠的第三只小龙虾"会话界面，已经可以正常使用了。

![](img/819f45d6fbc0d1b18148037c293a6f0f.png)

## 4.  获取ClawHub上符合需求的skill并写入信息到飞书表格

经过一系列操作OpenClaw总算装上并和飞书打**通**了，接下来带大家跑一个简单的实战项目，OpenClaw调用find-skills获取ClawHub上符合需求的skill并写入信息到飞书多维表格。

这**个实战的需求背景是针对总要去ClawHub上找项目的朋**友，我们常规的办法是登录ClawHub，手动检索skill信息，记录到本地文件。现在我要教你的实战是利用OpenClaw实现一句话将符合你需求的skill信息写入飞书表格中。

![](img/af94747170b61ef998b8ed81f8b63549.png)

来到飞书多维表格发现数据被顺利写入了

![](img/7430bf500cb18adbff0b877d312b75d0.png)

### 4.1. 前置准备

开始实站前需要做几个前置的准备：

1.  创建飞书空多维表格。可以自己建或者让[GitHub Agent Skills 监控面板](https://pa23ntdf1gf.feishu.cn/base/GKAEbYlF7abvpaspRdycEFe5nBg?from=from_copylink)penClaw建，也可以直接用我的模板

1.  飞书应用开通相应权限并重新发布

+   搜索 bitable → 添加所有相关权限

+   搜索 base → 添加所有相关权限

1.  在飞书多维表格中把应用添加为可编辑权限

![](img/434acafb2b8b3332af481a0c99197d7a.png)

### 4.2. 项目实战

#### 4.2.1  OpenClaw集成find-skills

##### find-skills简介

find-skills 是 ClawHub 平台上适配 OpenClaw AI Agent 框架的核心元技能，能帮用户快速发现、匹配、安装并更新 OpenClaw 生态中所需的各类技能插件，是探索该生态的必备导航工具。

![](img/e1b461f439409cad046f861a8264eb5b.png)

集成方法有两种配置方式。

##### 方式1：云端简单配置

回到云服务器管理界面，点击**【应用管理】**,点击输入技能名称（**find-skills**），点击**【安装技能】**按钮。

![](img/7335e6ad14ddc96fa16fde31a2a8274d.png)

技能名称的获取可点击**【获取更多Skills？】**按钮，网页会跳转到[ClawHub](https://clawhub.ai/)，在这里可以搜索我们想要的技能，把名称复制，粘贴过去就行。

![](img/fe4b9877596d646ce4ab7e5b5ce770e9.png)

##### 方式2：本地上传

这种方式适合集成你自己创建的skill。只要将skill文件拖动到服务器的/root/.OpenClaw/workspace/skills/目录即可。

![](img/91865f6c81ca45ba9afb816fc7c4b487.png)

#### 4.2.2  效果测试

**skill集成完成后可**以在对话框中确认一下。可以看到find-skills和我自己开发的技能xfc-feishu-master都被集成到了OpenClaw。

![](img/6f442e6222b31b3aac114c09181c504c.png)

现在发送一个指令利用 find-skills 搜索5个热度最高的skill，把信息写入：[替换为你自己的飞书表格链接]。

![](img/4db4e77e616a12bddbd5f52ba3bd501c.png)

进入到飞书多维表格可以看到数据已经被顺利写入。

![](img/d282555d7b19f8c10f6a9a8d3f7408d8.png)

还可以更进一步设置定时任务，让你的小龙虾每天定时把热门skill信息自动填入你的飞书，今天的教程就到这边了，有更多OpenClaw玩法可以在评论区交流哦~

## 5. 结语

到这里，咱们**这趟零成本+手把手**的 OpenClaw 部署与飞书接入之旅就圆满结束啦！回想前言里提到的，咱们一开始可能都被高昂的硬件成本、复杂的虚拟机配置给吓退过。但跟着这篇教程一步步走下来，你会发现，拥有一台跑在云端的专属 AI 智能体并没有想象中那么遥不可及。

如本次分享对你有帮助，欢迎一键三连支持一下小肥肠，我们下期再见~

![](img/0c6c48f4f96e0f14f2487007794a0450.png)