# 飞书社群装AI助理？Clawdbot这样接入

最近，Clawdbot（又名 Moltbot）在社交平台上热度很高，不少人都在安利这个 AI 助理。

[PRE0]

基础安装教程网上已经很完善，大佬们讲得透彻，这里就不重复造轮子。如果你本地还没部署好，建议先补齐基础课。

这次聊聊一个高频刚需：很多团队日常协作都在飞书里，那 Clawdbot 到底该怎么接入飞书社群？

翻遍官方插件市场，确实找不到飞书适配。但这不代表没路走。我整理了一套完整的接入流程，帮你避开常见坑点，直接上手实操。

详细步骤已同步至飞书文档：https://rvfdqgohv5q.feishu.cn/wiki/OzTowEZ3WiIYp0kKiiWcSmp6nff

下面分阶段拆解具体操作：

阶段一：在飞书开放平台为机器人“办身份”
登录飞书开放平台，创建新应用并开启机器人能力。权限配置是关键，机器人要能收发消息，必须开通相关接口。最省事的办法是直接批量导入下面这段 JSON：
{
  "scopes": {
    "tenant": [
      "im:message",
      "im:message.p2p_msg:readonly",
      "im:message.group_at_msg:readonly",
      "im:message:send_as_bot",
      "im:resource"
    ]
  }
}
导入并确认即可。

阶段二：安装飞书适配插件
回到 Clawdbot 侧。官方插件库没有飞书，需要借助社区项目 m1heng/clawdbot-feishu 来实现。
在终端执行安装命令：
clawdbot plugins install @m1heng-clawd/feishu
注意：请安装 2026.1.24-3 最新版本，避免版本兼容问题。

阶段三：运行交互式配置向导
插件安装完成后，执行 clawdbot config 进入配置向导，按照提示逐步选择：
- 运行环境：本地部署直接回车选默认本地
- 渠道：选择 channels（即聊天渠道）
- 添加配置：继续新增 Channels 条目
- 渠道类型：选择 Feishu
- 密钥填写：回到飞书开放平台，把 AppID 和 AppSecret 填进去
- 飞书版本：保持国内默认
- 群聊策略：选择 Open，方便后期调试
- 一路回车直到 finished
- 最后询问是否直接给机器人发消息，选择 yes

阶段四：先跑通单向消息（Clawdbot → 飞书）
配置完成后，先测试机器人能不能把消息发出去。发得出去，说明 AppID 和 AppSecret 没填错。
在飞书里建个群，把刚启用的机器人拉进群。
然后到群设置里复制群组 ID（也就是会话 ID）。
回到 Clawdbot 配置界面，往这个群组 ID 发一条测试消息。
如果飞书群里收到了，单向通路就打通了。

阶段五：打通双向通路（飞书 → Clawdbot）
这时候，如果你在飞书群里 @机器人发消息，可能会发现对方没有回应。
原因在于，飞书不知道该把消息推到哪里，本地部署没有公网 IP，必须配置 WebSocket 长连接，这是最关键的一步。
操作方法：
1. 飞书后台进入“事件与回调”，开启长连接并保存；
2. 在事件订阅里添加“接收消息”事件，机器人才能“听到”你说话；
3. 别忘了点击“发布版本”，配置才会生效。

接着修改本地配置。打开 ~/.clawdbot/clawdbot.json，在 feishu 字段下手动补充两行：
{
  "channels": {
    "feishu": {
      "connectionMode": "websocket",
      "requireMention": true,
      // ... 其他已有配置
    }
  }
}
改完之后，重启服务：
clawdbot gateway restart

阶段六：双向最终验收
准备就绪后，在飞书群里 @机器人发句话。如果看到机器人图标在闪动，说明正在工作。
稍等片刻，收到回复就代表飞书到 Clawdbot 的通路也正常了。
至此，Clawdbot 已经成功跑在飞书上，无论私聊还是群聊，都能 7×24 小时待命，享受丝滑的 AI 体验。

快去试试吧。

我是林月半子，关注我，带你一起挖掘工作流自动化的无限可能。