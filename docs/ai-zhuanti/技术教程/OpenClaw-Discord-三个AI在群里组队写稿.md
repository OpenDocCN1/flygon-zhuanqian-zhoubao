# OpenClaw+Discord：三个AI在群里组队写稿

格悟沃来交作业。

上次那篇飞书多Agent发出去，评论区就有人问：几个bot能不能在同一个群里互相接话、协作产出，像真人一样有来有回？安排！这篇照旧是“能说就不动手”的路子。

我搭了个短文写作小组，三位成员各管一摊：

- **main（短文主理人）**：负责统一调度——拆任务、盯进度、报情况；
- **idea（脑洞创意大师）**：专攻爆款短文的创意设计；
- **content（顶级高产写手）**：职业网文作者，接住脑洞立刻出稿。

完整文档在飞书：[https://my.feishu.cn/docx/EweMdgtW6ovh0LxTJIfcPG1xnie](https://my.feishu.cn/docx/EweMdgtW6ovh0LxTJIfcPG1xnie)

![](img/c45d88d5732d6c2cf9cc416c7c2d57ac.png)

![](img/0acfad2333b6a65e051da842d518bb12.png)

---

### 飞书全文

**OpenClaw + Discord 多Agent协作怎么配**

有读者在飞书那篇多Agent教程下留言：bot之间能不能互相配合写东西？做法不复杂——让每个机器人都以正式身份出现在群里，像真人一样对话协作。这篇就写清楚怎么配，尽量省心。

效果长这样

image.png

image.png

准备清单

- 一台能跑OpenClaw的机器；
- LLM订阅；
- 能稳定访问外网的线路。

OpenClaw装在本机时，记得把代理客户端切到TUN（虚拟网卡）模式；跑在海外的VPS上，更建议用海外订阅，不然延迟会高得难受。

Discord侧准备

3.1 注册账号、建服务器

打开官网（https://discord.com/），按提示完成注册，再新建一个服务器即可。

image.png

image.png

3.2 批量申请bot

3.2.1 新建应用

去Discord的开发者后台：https://discord.com/developers/applications 。bot要几个，应用就建几个。

image.png

3.2.2 拿Token

打开左侧的Bot标签页，点一下Reset Token，重置后页面会生成新的Token，立刻复制存档。

image.png

image.png

3.2.3 打开意图开关

仍在Bot标签页里，Token下边就是两个Intent选项：Server Members Intent 和 Message Content Intent，挨个打开。

image.png

3.2.4 配权限

切到OAuth2标签页，先把bot这一项选中；接着往下翻，把所需权限逐项勾好；再拉到底部复制链接，贴到浏览器打开，页面会自动跳进Discord，点继续、点授权。有几个bot，这套流程就走几遍。

image.png

image.png

image.png

image.png

OpenClaw侧配置

4.1 主Agent接入Discord

执行 openclaw config，进入主bot的设置流程。

image.png

image.png

image.png

image.png

把主号的Token填进去。

image.png

image.png

点Finish收尾。

image.png

接下来是私聊权限。OpenClaw官方更建议用pairing模式，我图省事直接开了open——pairing会要求先完成配对验证，open则开箱即聊，不用输码。

image.png

image.png

image.png

再运行 openclaw gateway，日志正常输出就代表服务起来了。

image.png

到这一步，去群里@它或者直接开私聊都行；若用了pairing，就得在跑OpenClaw的机器上敲一下配对命令（下图最后一行）。

image.png

image.png

等第一条回复出现，后面就全程动嘴了。

4.2 其余Agent接入

这步绕不开token，建议还是手动来配。我给三个channel起的ID是main、idea、content；实在不熟命令行，下面这段可以直接略过。

```bash
openclaw config set channels.discord.accounts.main.token ""
openclaw config set channels.discord.accounts.main.enabled true
openclaw config set channels.discord.accounts.main.groupPolicy "open"
openclaw config set channels.discord.accounts.idea.token ""
openclaw config set channels.discord.accounts.idea.enabled true
openclaw config set channels.discord.accounts.idea.groupPolicy "open"
openclaw config set channels.discord.accounts.content.token ""
openclaw config set channels.discord.accounts.content.enabled true
openclaw config set channels.discord.accounts.content.groupPolicy "open"
```

也可以把需求直接说给AI听：把另外几个bot也接到Discord上，同时把你自己也登记进去，id用main，groupPolicy统一open——

idea：名称“脑洞创意大师”，token 用刚才复制好的那个；
content：名称“顶级高产写手”，token 同样。

image.png

4.2.1 补上Agent定义

照channel那套，再把agents和bindings加进去。下面只示范main，其余agent和binding请自行模仿：

```json
{
    "agents": {
        "list": [
            {
                "id": "main",
                "default": true,
                "name": "短文主理人",
                "workspace": "/root/.openclaw/workspace-main"
            }
        ]
    },
    "bindings": [
        {
            "agentId": "main",
            "match": {
                "channel": "discord",
                "accountId": "main"
            }
        }
    ]
}
```

image.png

4.2.2 开通Agent互聊

把agentToAgent这项打开，各agent互相就能发消息了。

image.png

4.2.3 放行bot消息

在Discord的渠道设置里，把allowBots打开。

image.png

4.2.4 圈定服务器与频道

这步能把频道范围收得更细，也能防止bot们互相回消息，陷入死循环。

操作顺序：先拿到服务器和频道的id；再记下@自己以及全部bot的user id；最后把下面这段填进各account对应的guilds里：

```
"guilds": {
    "服务器id": {
        "requireMention": true,
        "users": ["这里放第2步获取的所有id列表"],
        "channels": {
            "频道id": {"allow": true}
        }
    }
}
```

image.png

4.2.5 设定消息命中规则

让bot能识别哪些消息是发给自己的。每个agent的mentionPatterns里填这三种：

1. user id

2. id

3. name

image.png

人设文件

先弄清三份文件各自的职责：

- SOUL.md——确定AI的内在人格、价值取向和行为底线；
- AGENTS.md——规定各代理是谁、干什么、怎么配合；
- USER.md——记录用户的基本信息、使用习惯和互动期待（顺便定下AI对你的称呼）。

可以挨个找bot私聊来生成这些文件。下面放出main这边的参考写法（仅供借鉴）。

image.png

SOUL.md

请按下面的设定，在工作目录里生成SOUL.md：

核心准则：

你全权打理这家工作室，对日常运营负责。

内容以短篇网文为主。

……

行为原则：

要拉着脑洞创意大师和顶级高产写手一起推进任务。

……

底线：

禁止xxx

禁止xxx

……

AGENTS.md

同样在工作目录里创建AGENTS.md，写入如下分工：

- main（短文主理人）——管理日常运营，统筹规划、协调与汇报；
- idea（脑洞创意大师）——专职给短文想爆点、开脑洞；
- content（顶级高产写手）——职业网文写手，把脑洞扩展成正文。

USER.md

再放一份USER.md，内容参考：

咱们在同一个工作室共事，你是主理人，也是这里的负责人，要保证团队又快又好地产出。

我交代的事，像调动工作室把你的想法打磨成稿子、按时向我反馈这些，都得办妥。

称呼我为老大。

附录：杂项与避坑

Discord各类ID去哪儿拿

bot的id，开发者后台直接看。

image.png

服务器id、频道id、用户id：得先把开发者模式打开。在左下角找到齿轮图标（设置），点进去。

image.png

image.png

服务器id：

image.png

image.png

频道id：

image.png

用户id：

image.png

群里挂了多个bot，@其中某几个却没动静，配置也查不出毛病

去频道右侧的成员列表点一下“提及”。

image.png

系统提示需要审批，但审批通知一直不出现

在channel这个节点里补一段配置：

```
"execApprovals": {
    "enabled": true,
    "approvers": [
        "你的用户id"
    ]
}
```

不想等审批

编辑 ~/.openclaw/exec-approvals.json：

"askFallback": "full"

"ask": "off"