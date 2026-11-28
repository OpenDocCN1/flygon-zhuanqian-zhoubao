# OpenClaw 多 Agent 进阶：一只小龙虾，多个飞书 Bot 独立入口

你好，我是XXX。本期聊聊 OpenClaw 的进阶玩法——把多个飞书机器人接到 OpenClaw 上，让每个 AI Agent 都有专属入口。先来看看我现在运行的六位“数字员工”：

![](img/3f4679fc357bd6ab07d1cbcc024e1e25.png)

🎬 **总监（director）**：📕运维指挥中心。任务来了就拆解，调度采集和创作两个角色协同。

📥 **采集员（collector）**：专职数据猎手，盯着📕对标账号，把内容抓下来整理好写进飞书表格，说话少，办事稳。

✍️ **创作者（creator）**：内容生产线。接过采集员传来的素材，直接产出📕笔记，文案排版一条龙。

📋 **日常助手（daily）**：全能助理。日报、提醒、日常问答都归它管，每晚自动推日报，是我最常用的 Agent。

🖊️ **写作助手（writer）**：👸号专属笔杆子。按我固定的文风写长文，写完存飞书文档让我审，确认后排版进草稿箱，全程我不用管。

🎨 **生图助手（imager）**：视觉负责人。看得懂图片，能做📕美食手账，全能出图（功能还在开发中），把想法变成好看的图。

六个 Agent 齐全后，我每天只需动嘴，采集、写稿、出图、日报全自动跑，省下的时间能做点别的。



---

## 1. 为什么要拆分

刚开始用 OpenClaw 时，我图方便，只建了一个飞书 Bot，所有事都丢给它：写文章、画图、查数据、跑日报……用了一段时间，毛病就出来了：

- 上下文互相污染。写稿聊天和查数据聊天混在一起，明明让它写笔记，脑子里还残着上次数据分析的上下文，输出开始不靠谱。
- 一个 Agent 身兼多职，效率和质量都上不去。让一个人同时当厨师、会计和司机，结果可想而知。
- 任务太多容易报错。OpenClaw 底层靠大模型，上下文有 token 上限。任务堆多了超限，任务直接失败，什么都没跑完。

后来我明白了：一个 Agent 专干一件事，才是正道。写作的只管写作，采集的只管采集，上下文干净，职责清楚，稳定性更好。

要做到这一点，就得给每个 Agent 配一个专属飞书 Bot，让用户通过不同的 Bot 入口直接跟对应的 Agent 对话。

---

## 2. OpenClaw 多 Bot 架构

动手前，先搞清楚 OpenClaw 里的三个核心概念：account、Agent、channel。

- Agent：真正干活的 AI 角色，像写作助手、日报助手、采集助手，每个 Agent 有自己人设、工作流和上下文。
- account：OpenClaw 的账号配置单元，一个 account 可以绑定一个外部渠道，比如飞书 Bot。
- channel（飞书 Bot）：用户和 Agent 对话的入口，每个飞书 Bot 对应一个自建应用。

整体架构图如下：

![架构图](6e46a7e7-36a2-4b36-b0c2-604af44d491a.jpg)

这样设计的好处：

- 职责清晰：每个 Agent 只做自己该做的事，提示词和工作流可以深度定制。
- 上下文隔离：不同任务的对话不会互相污染。
- 稳定性更好：单个 Agent 的上下文体量可控，不容易撑爆。

---

## 3. 多飞书 Bot 接入实操

接下来进入实操环节，分三步走。

### 3.1 飞书机器人与 OpenClaw 对接

打开飞书开发者后台（open.feishu.cn），点击【创建企业自建应用】，填名字、描述，传图标，点【创建】后跳到应用初始界面。

进入【添加应用能力】页面，找到机器人卡片，点【添加】。

进入【权限管理】页面，点【批量导入/导出权限】。

开通以下权限：

```json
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
```

配置长连接事件：

在服务器命令面板新建长连接脚本：

```python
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
```

执行 `python3 feishu_long_conn_official.py` 启动临时长连接。

进入【事件与回调】界面，开启长连接，点击【添加事件】按钮，在弹窗里加入 `im.message.receive_v1` 事件。

发布新版本：填版本号和更新说明后直接发布。

OpenClaw 配对：第一次跟飞书 Bot 聊天会出现配对标识，把红框部分发给 OpenClaw 管理后台配对就行。（注意：本机打开命令行输入指令，服务器进入命令行面板）

### 3.2 Agent 配置文件编写

飞书 Bot 建好了，接下来在 OpenClaw 侧配对应的 Agent。先进入 `/root/.openclaw/workspace/Agents/` 目录，给每个 Agent 新建文件夹，文件夹名就是 Agent id。比如我跑了日常助手、写作助手、生图助手，对应建了 `daily`、`writer`、`imager` 三个文件夹。（注：director、writer、imager 是📕运营 Agent，文章指引：OpenClaw 实战｜多 Agent 打通📕：数据收集 + 笔记编写 + 自动发布一步到位）

每个文件夹里至少要有这些文件：

![Agent 文件结构](45022a0c-0f2e-4b11-8cef-71bcd80ad7f2.jpg)

各文件说明如下：

接着打开 `/root/.openclaw/openclaw.json`，这是 OpenClaw 核心配置文件，要做三件事：

1. 在 `agents.list` 里声明有哪些 Agent，每个 Agent 填 id、名称和工作目录路径。
2. 在 `channels.feishu.accounts` 里，把从飞书开发者后台拿到的 `appId` 和 `appSecret` 填进去，每个 Bot 一个 account，`defaultAgent` 指向对应 Agent id。
3. 在 `bindings` 里把 AgentId 和 accountId 对应起来，告诉 OpenClaw 收到哪个 Bot 的消息就转给哪个 Agent 处理。

配置格式参考如下：

```json
{
  "agents": {
    "list": [
      {
        "id": "daily",
        "name": "日常助手",
        "workspace": "/root/.openclaw/workspace/agents/daily"
      },
      {
        "id": "writer",
        "name": "写作助手",
        "workspace": "/root/.openclaw/workspace/agents/writer"
      },
      {
        "id": "imager",
        "name": "生图助手",
        "workspace": "/root/.openclaw/workspace/agents/imager"
      }
    ]
  },
  "channels": {
    "feishu": {
      "enabled": true,
      "accounts": {
        "daily": {
          "appId": "cli_你的daily_appId",
          "appSecret": "你的daily_appSecret",
          "defaultAgent": "daily"
        },
        "writer": {
          "appId": "cli_你的writer_appId",
          "appSecret": "你的writer_appSecret",
          "defaultAgent": "writer"
        },
        "imager": {
          "appId": "cli_你的imager_appId",
          "appSecret": "你的imager_appSecret",
          "defaultAgent": "imager"
        }
      }
    }
  },
  "bindings": [
    {
      "agentId": "daily",
      "match": { "channel": "feishu", "accountId": "daily" }
    },
    {
      "agentId": "writer",
      "match": { "channel": "feishu", "accountId": "writer" }
    },
    {
      "agentId": "imager",
      "match": { "channel": "feishu", "accountId": "imager" }
    }
  ]
}
```

保存文件后，重启 OpenClaw Gateway 让配置生效：`openclaw gateway restart`。

这就是 OpenClaw 配置多飞书 Bot 的完整教程，动手能力强的读者可以跟着实践一遍。

---

## 4. 结语

从一个 Bot 打天下，到每个 Agent 都有专属入口，这次改造成本不高，提升却是实实在在的——上下文干净了，任务不再串戏，稳定性也好了很多。

如果本次分享对你有帮助，欢迎一键三连支持一下小肥肠，我们下期再见～