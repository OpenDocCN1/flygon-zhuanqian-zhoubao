# Clawdbot 杀疯了！手把手教你接入飞书，把 AI 助理装进社群

> 来源：[https://rvfdqgohv5q.feishu.cn/docx/T6odd4PSToUwcAxPv7sceyGPn0j](https://rvfdqgohv5q.feishu.cn/docx/T6odd4PSToUwcAxPv7sceyGPn0j)

最近 Clawdbot(**Moltbot**) 火了，社媒铺天盖地都在推。

![](img/2f598e6e6404b360d3a9abf23e67137a.png)

基础安装教程很多，大佬们讲得很详细，我就不重复了，没装好的先去补课。

今天聊个刚需场景，很多团队用飞书协作，那么如何把 Clawdbot 接入飞书？

官方插件列表没有飞书。

![](img/11da91dea46c1cc14c4939900a83b4b7.png)

但这难不倒我们，我梳理了完整流程，帮你避坑，下面直接上实操。

## 第一步:飞书开放平台准备。

先给机器人办身份证，登录飞书开放平台，新建应用。

![](img/f7d0312de969e06f6e55e4ae3c4f70d3.png)

创建后启用机器人能力。

![](img/47c316edf2e79bc340d62f1c611211d8.png)

权限配置很关键，要让机器人收发消息，需开通相关权限，省事的办法是批量导入，粘贴以下JSON代码。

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

确认后，批量导入即可。

![](img/0f793d964c1f823489cdf694370f9796.png)

## 第二步:安装飞书插件。

回到 ClawdBot 这边。

正如前面所说，官方插件库没有飞书，我们需要借助社区项目 m1heng/clawdbot-feishu  来实现。

在终端执行安装命令。

```
clawdbot plugins install @m1heng-clawd/feishu
```

![](img/51542d7823175af3946089e2f4f5cbe4.png)

## 第三步:交互式配置。

插件装好后，运行 clawdbot config 进入向导，有一系列交互选择，跟着我的图走。

运行环境:我是本地部署，回车选默认本地。

![](img/c402efb24cacff7757508e78881a8d1e.png)

选择渠道:选中 channels，就是聊天的渠道。

![](img/5eedc489cabf6319698e0a491856405e.png)

添加配置:继续添加配置 Channels。

![](img/2d1a0ab220b8f80872b4e7d9e2adb905.png)

选择 channel: 选择 Feishu。

![](img/e4f5ada499d9978ab688aab7c1500022.png)

填入密钥:回到飞书开放平台，找到 AppID 和 AppSecret 填入。

![](img/b8ddd0a872394c7edc0f8c7dfc259099.png)

后续选项:飞书版本选国内默认

![](img/a2922fa9b0a3dccb96c756d502561d24.png)

群聊策略选 Open 方便测试

![](img/a242e42259952d2c6ff6053be0406b34.png)

一路回车到finished。

![](img/ff5b68c3d8562520a954f1222ca717be.png)

最后它会问我们是否直接发送信息给它？我们选择 yes

![](img/ad08d011ed3f563acdbddcdb9f56622d.png)

## 第四步：单向联通测试（ClawdBot -> 飞书）

配置完成后，我们先来测试一下机器人能不能把消息发出来。这一步如果成功，说明你的 App ID 和 Secret 没填错。

在飞书建个群，把刚刚启用的机器人拉进去。

![](img/01726f45e18dcb7c56cb768f8e49f003.png)

![](img/8d840d8a9342f999e24637f641c461e3.png)

在群设置里复制 群组 ID（会话 ID）。

![](img/629760d18dc2e5c63d5d2cbcad6994e7.png)

在 ClawdBot 的配置界面，尝试发一条消息到这个群组。

![](img/f9aedd45425deb598b897ba26fcd7f96.png)

可以看到飞书群里收到了消息：

![](img/8d2d7436dfdeaf6bcc095eed2c76cbbf.png)

结论：ClawdBot -> 飞书 的通路是 OK 的。

## 第五步:打通任督二脉。

这时候，如果你兴奋地在飞书群里 @机器人 说句话，你会发现：你得不到 ClawdBot 的回复。

![](img/463cb7937784b12a1d3a00308535d146.png)

为什么？

**因为飞书不知道往哪推消息，本**地部署没公网IP，我们需要配置长连接（WebSocket），这也是最关键的一步。

飞书后台开启长连接，进入事件与回调，选择长连接，点击保存。

![](img/a5dbba2df0289eabc0093cbf1b98c17f.png)

同时需要添加事件订阅，在事件配置中，添加接收消息事件，机器人才听得到你说话。

![](img/ee15740fc9f1b0c04c88ad4e54c99421.png)

> 最后，别忘了点发布版本，否则配置不生效。

本地配置文件修改，打开本地配置文件 ~/.clawdbot/clawdbot.json。

在 feishu 字段下，手动补充两行，告诉 ClawdBot 用长连接模式。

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

配置完成后，重启 ClawdBot。

```
clawdbot gateway restart
```

## 第六步:双向最终验收

准备就绪。

我们在群组发给机器人，群里@机器人，如果看到机器人图标闪动，说明在工作状态。

![](img/2b42ff9bf874813c18c2501b767f1003.png)

稍等片刻它回复了你，说明飞书到 ClawdBot 通路也 OK 了。

![](img/bd4443296d10fcd945fd640b1406c18a.png)

至此 ClawdBot 成功入驻飞书，可以享受 AI 丝滑体验了，私聊群聊都能 24小时待命。

![](img/b4187da2f1e5051214499561aeb12680.png)

![](img/a747f39718451ba51ec5d3a6e3a49809.png)

快去试试吧。

我是林月半子，关注我，带你一起挖掘工作流自动化的无限可能。