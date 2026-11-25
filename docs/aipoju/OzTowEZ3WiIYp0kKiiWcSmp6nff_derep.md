# Clawdbot 接入飞书全攻略：AI 助理进社群

Clawdbot（又名 Moltbot）近期人气爆棚，各大社交平台都在热议。

![](img/2f598e6e6404b360d3a9abf23e67137a.png)

基础安装步骤网上已经有很多详细讲解，这里就不再赘述，尚未完成安装的朋友建议先去学习基础教程。

今天重点聊一个实际场景：不少团队日常在飞书协作，那该如何让 Clawdbot 运行在飞书里？不过官方插件库里暂时找不到飞书选项。

![](img/11da91dea46c1cc14c4939900a83b4b7.png)

别担心，这并不意味着无法实现。我整理了一套完整的接入流程，帮你规避常见坑点，下面直接进入实操环节。

## 第一步：在飞书开放平台做准备

首先要为机器人“办理身份证”：登录飞书开放平台，创建一个新应用。

![](img/f7d0312de969e06f6e55e4ae3c4f70d3.png)

应用创建完成后，记得开启机器人功能。

![](img/47c316edf2e79bc340d62f1c611211d8.png)

权限设置是关键环节，机器人要能正常收发消息，必须开通对应权限。最简单的做法是批量导入，直接粘贴以下 JSON 代码即可。

```
{
  &quot;scopes&quot;: {
    &quot;tenant&quot;: [
      &quot;im:message&quot;,
      &quot;im:message.p2p_msg:readonly&quot;,
      &quot;im:message.group_at_msg:readonly&quot;,
      &quot;im:message:send_as_bot&quot;,
      &quot;im:resource&quot;
    ]
  }
}
```

确认无误后，执行批量导入操作。

![](img/0f793d964c1f823489cdf694370f9796.png)

## 第二步：安装飞书适配插件

接下来回到 Clawdbot 侧进行操作。如前所述，官方插件列表中没有飞书，因此需要借助社区开源项目 m1heng/clawdbot-feishu 来完成适配。在终端中运行安装命令。

```
clawdbot plugins install @m1heng-clawd/feishu
```

![](img/51542d7823175af3946089e2f4f5cbe4.png)

## 第三步：运行交互式配置向导

插件安装完成后，执行 clawdbot config 进入配置向导，会有一系列交互选项，请参照下方图示进行操作。运行环境：我是本地部署，这里直接回车选择默认的本地选项。

![](img/c402efb24cacff7757508e78881a8d1e.png)

选择渠道时，选中 channels，即聊天通道。

![](img/5eedc489cabf6319698e0a491856405e.png)

接下来继续添加 Channels 配置。

![](img/2d1a0ab220b8f80872b4e7d9e2adb905.png)

选择通道类型时，选 Feishu。

![](img/e4f5ada499d9978ab688aab7c1500022.png)

填写密钥信息：回到飞书开放平台，获取 AppID 和 AppSecret，然后填入对应字段。

![](img/b8ddd0a872394c7edc0f8c7dfc259099.png)

后续选项中，飞书版本保持国内默认设置。

![](img/a2922fa9b0a3dccb96c756d502561d24.png)

群聊策略选择 Open，这样更方便测试。

![](img/a242e42259952d2c6ff6053be0406b34.png)

之后一路回车，直到出现 finished 提示。

![](img/ff5b68c3d8562520a954f1222ca717be.png)

最后系统会询问是否直接向机器人发送消息，选择 yes 即可。

![](img/ad08d011ed3f563acdbddcdb9f56622d.png)

## 第四步：单向联通测试（Clawdbot → 飞书）

配置完成后，先测试机器人能否成功发出消息。如果这一步成功，就说明 App ID 和 Secret 填写无误。在飞书中创建一个群聊，将刚启用的机器人拉入群中。

![](img/01726f45e18dcb7c56cb768f8e49f003.png)

![](img/8d840d8a9342f999e24637f641c461e3.png)

进入群聊设置，复制群组 ID（即会话 ID）。

![](img/629760d18dc2e5c63d5d2cbcad6994e7.png)

在 Clawdbot 的配置界面，尝试向该群组发送一条测试消息。

![](img/f9aedd45425deb598b897ba26fcd7f96.png)

此时飞书群中应该已经收到了消息：

![](img/8d2d7436dfdeaf6bcc095eed2c76cbbf.png)

结论：Clawdbot 到飞书的单向通路已打通。

## 第五步：打通双向通信

这时候，如果你在飞书群里 @机器人 发送消息，可能会发现它没有回应。

![](img/463cb7937784b12a1d3a00308535d146.png)

原因是什么？

**这是因为飞书无法得知消息应该推送到哪里，而本地部署没有公网 IP，因此需要配置长连接（WebSocket），这也是整个过程中最关键的一步。** 在飞书后台开启长连接：进入“事件与回调”，选择长连接选项，然后点击保存。

![](img/a5dbba2df0289eabc0093cbf1b98c17f.png)

同时还要添加事件订阅：在事件配置里添加“接收消息”事件，机器人才能收到你的发言。

![](img/ee15740fc9f1b0c04c88ad4e54c99421.png)

> 最后别忘了发布版本，否则配置不会生效。

接下来修改本地配置文件，打开 ~/.clawdbot/clawdbot.json。在 feishu 字段下手动添加两行配置，告知 Clawdbot 使用长连接模式。

```
{
 &quot;channels&quot;: {
    &quot;feishu&quot;: {
      &quot;connectionMode&quot;: &quot;websocket&quot;,
      &quot;requireMention&quot;: true,
      // ... 其他已有配置
    }
  }
}
```

配置完成后，重启 Clawdbot。

```
clawdbot gateway restart
```

## 第六步：双向通信最终验收

一切准备就绪。在群里向机器人发消息，或 @机器人，如果看到机器人图标闪动，就说明它正在工作。

![](img/2b42ff9bf874813c18c2501b767f1003.png)

稍等片刻，如果收到它的回复，就说明飞书到 Clawdbot 的回路也已打通。

![](img/bd4443296d10fcd945fd640b1406c18a.png)

至此，Clawdbot 已成功接入飞书，你可以享受丝滑的 AI 体验了，无论是私聊还是群聊，它都能 24 小时待命。

![](img/b4187da2f1e5051214499561aeb12680.png)

![](img/a747f39718451ba51ec5d3a6e3a49809.png)

快去动手试试吧。

我是林月半子，关注我，一起探索工作流自动化的无限可能。