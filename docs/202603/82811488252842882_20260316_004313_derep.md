# OpenClaw 排错自救手册







哈喽各位，我是小广，在 OpenClaw 自媒体获客营里做助教。开营这几天群里的讨论热度一路往上走，大家把课堂上的东西往实操里落，这股劲头我看着是真高兴。

前几天刚处理完两类麻烦：一类是 token 烧得太快、钱包被掏空，另一类是模型反应慢半拍。此外还有新手最常问的一句——小龙虾部署好了，第一句话到底该怎么开口。这两块我都单独写过：《别让 Token 把钱包吃空：OpenClaw 省钱全攻略》和《开场别只说"你好"：6 个提示词让 OpenClaw 效率翻三倍》。

行动营一启动，群里冒出来的卡点五花八门，环境配置、运行报错，一个接一个，确实磨人。两天时间，我一对一答了几十位圈友；昨天夜里十一点半，我还在腾讯会议上盯着别人的配置一步步调。

技术细节不该拖慢大家做流量的节奏。所以我把这两天的答疑记录整个过了一遍，再掺进自己跟 OpenClaw 死磕攒下的实战经验，熬了一夜整理出这份《OpenClaw 新手排错自救手册》。思路只有一条：对症下药。基础层面的故障，这份东西能盖住九成以上。看见报错先别上火，照着往下查。

全文六千五百字，句句干货，先赞后看，感谢各位捧场，正文在飞书：#用OpenClaw搭AI团队#

---

### 飞书文档内容

【飞书文档内容】

OpenClaw 新手排错 与 问题自检手册

用 OpenClaw 的过程中撞墙很正常，别急着关电脑。照这份手册一层层往下捋，八成的毛病自己动手就能收拾干净。

哈喽各位，我是小广，OpenClaw 自媒体获客营的助教。营子刚开起来，群里把理论往实操上搬的热情特别高，这份执行力值得点个赞。

前几天解决的是 token 吃钱包和模型反应慢；还有新手部署完小龙虾不知道如何开场的问题，分别看这两篇：《别让 Token 把钱包吃空：OpenClaw 省钱全攻略》《开场别只说"你好"：6 个提示词让 OpenClaw 效率翻三倍》。

行动营一开，群里的问题就五花八门了——从环境配置到各种运行报错，真挺折腾人。两天里我答了几十位圈友，昨天夜里十一点半还在腾讯会议上手把手帮人调配置（截图见原文）。

不想让这些技术琐事拖住大家搞流量的脚，我把这两天的答疑记录做了一次彻底复盘，加上自己死磕 OpenClaw 的实战心得，连夜整出这份手册。主打对症下药，基础故障能解决九成以上。报错别慌，先对照着查。

🔍 先定位：故障卡在哪一层

屏幕蹦红字，或者机器人半天不吱声，多数人第一反应是手足无措。小广送一句口诀：别慌，先看它卡在哪儿。

整条链路其实不复杂：

你（发指令）

➡️ OpenClaw（大脑中枢，负责调度）

➡️ AI 模型（真正干活的发动机）

➡️ 外部服务把结果送回来（飞书、浏览器这类工具）

链路捋顺了，找问题就跟找东西一样。看现象对号入座：

📋 现象对照表

| 你看到的现象 | 大概是哪儿的问题 | 翻到哪一章 |
| --- | --- | --- |
| 回得慢、一直转圈 | 模型响应慢 / 网络 | 第二章 |
| 一点反应都没有 | 服务状态 | 第三章 |
| 调用失败、权限不够 | OpenClaw 配置 | 第四章 |
| 飞书收不到消息 | 飞书连接 | 第五章 |
| 浏览器 / 搜索没结果 | 外部服务 | 第六章 |

🧠 第二章：模型这一环

2.1 半天不回话，或者直接超时

⚠️ 助教的血泪提醒：千万别连环催！

不少人一看没反应就急，一条接一条往外发。请憋住。模型处理请求是排队的，你催得越狠，后台堆的任务越多，越卡，最后甚至可能内存溢出、程序当场崩掉。

❌ 下面这种操作，等于亲手把机器人送走（截图见原文）。

等了十分钟还是一片安静，按这个顺序试：

先发一句最简单的"您好"，眼睛盯住输入框上方有没有冒出"正在输入"的小键盘。没冒出来，八成是进程已经没了，直接翻【第三章：服务重启与修复】。有键盘图标、就是慢，照下面几条挨个过：

模型正忙。原因：高峰时段（上午 9–11 点、下午 2–4 点、晚上 7–9 点）大模型变慢、API 拥堵、服务器异常，或者模型本身就慢。怎么办：换模型试试，命令 /model + 模型名。想知道有哪些名字，在飞书对话框敲 /models。

上下文太长。原因：聊得太久，处理起来就吃力。怎么办：/compact 压一压，或者 /new 另起一段。先敲 /status 看长度，10–50k 属于正常。

开了 Reasoning。原因：这个模式会明显拖长响应。怎么办：不需要复杂推理就关掉，/reasoning off。

2.2 答得敷衍、答非所问

AI 不会读心。回复质量里模型只占一成，剩下九成看你喂进去什么。

自检三条：

模型选得对不对。轻活派轻量模型（GLM-4-Flash、Gemini 2.0 Flash），硬活派强模型（Claude Opus 4.6、kimi-k2.5），切换用 /model <模型名>。

提示词给全没有。背景 + 任务 + 格式 + 示例，四样齐了再发。

有没有串味。上一轮让它写代码，这一轮让它写📕，它容易人格分裂。建议飞书里按任务分群，不同设定的小龙虾各进各的群，上下文物理隔开；或者养成习惯，换话题先 /new。

2.3 报错码（4xx、5xx 一类）

| 错误码 | 什么意思 | 怎么弄 |
| --- | --- | --- |
| 429 | 请求太密 / 配额见底 | 并发超了。等一分钟再试；还报就去模型官网（Kimi、DeepSeek 开放平台之类）看账户是不是欠费 |
| 500 / 502 | 模型服务端出错 | 隔几分钟重试，或者换模型 |
| 400 | 请求格式不对 | 看发的内容里有没有奇怪的特殊字符，或者单次文本 / 文件太大，超了模型上限 |
| 401 / 403 | 认证没过 | 多半是 API Key 填错，或者复制时多敲了个空格；也可能是底层配置文件乱了 |

最常见的是 401/403：配置文件被小龙虾趁你不注意改乱了。

别慌，处理路径如下：

先备份，再动手，免得改坏第二回。

登录腾讯云服务器控制台，进后台的文件管理。

关键一步：点页面上的"小眼睛"，把隐藏文件显示出来——Linux 里带 . 前缀的目录默认是藏着的。

按这个路径找：/root/.openclaw/openclaw.json。

打开，内容全选复制。

打开网页版 Gemini 或 Kimi，把内容贴过去，附上要求："这是我的 openclaw.json，现在报 401，请帮我查格式错误，并按我的需求（比如配 Kimi 的 API）重新生成一份正确的 JSON。"

把改好的代码贴回腾讯云的文件里，保存，重启服务器进程，就能恢复。

其他错误：比如 api 报错，就重新指定一个新模型（截图见原文）。

模型推荐：我自己在用 kimi 2.5，199 一个月的会员；用量小的买 49 一个月的就够，不够随时升级，差价能退：https://www.kimi.com/code

配置文件长这样：

```json
      "kimicode": {

        "baseUrl": "https://api.kimi.com/coding/v1",

        "apiKey": "你的api key",

        "api": "anthropic-messages",

        "models": [

          {

            "id": "kimi-k2.5",

            "name": "Kimi K2.5",

            "reasoning": false,

            "input": [

              "text",

              "image"

            ],

            "contextWindow": 256000,

            "maxTokens": 8192

          }

        ]

      }
```

API Key 去对应页面领取（位置见原文截图）。

🚨 第三章：服务状态这一环

发什么都没动静，/new 新开对话也没用，连报错都不弹——那基本是底层 OpenClaw 服务卡死，或者服务器本身躺了。别慌，跟手机死机要长按电源键一个道理，走一遍终极"重启大法"。

3.1 完全没反应

第一步，进后台。腾讯云官网登录，找到服务器控制台，右上角【配置】或者【登录】按钮（截图见原文）。

第二步，点登录。系统会弹出一个黑色命令行窗口，这就是你直接对服务器下令的地方。

第三步，在闪烁的光标处敲 openclaw gateway restart。一字不差，全英文小写，中间留空格，敲完按回车。

回车后跳出几行提示、没有明显 Error 字样，网关就算重启成功了。切回飞书群，试探着发一句，它又能活蹦乱跳地回，恭喜，抢救成功。

要是出现明显的 Error，把报错丢给 Gemini、豆包之类的大模型帮你找根因。不过大概率还是 openclaw.json 出错，修法在上一章。

3.2 其他系统级毛病

重启还是不行，或者修好半天又躺，说明服务器"身体"出状况了。对照自查：

磁盘被撑爆。硬盘跟自家电脑的 C 盘一个道理，跑久了日志、缓存越堆越多，空间直接见底。前几天我实在受不了自己电脑的存储焦虑，拆机加了块 2TB 致态固态。云服务器的盘本来就不大，更容易满。急救：终端敲 openclaw logs clean，把日志垃圾清掉腾地方。

内存不够，进程被杀。性价比高的机器内存通常只有 2G 或 4G，同时让小龙虾干太复杂的活，内存条扛不住，系统为自保就把 OpenClaw 进程"咔嚓"了。注意，这里有个常见误区：很多同学想让小龙虾自己去关掉多余进程——它都已经因内存不足躺了，听不见你说话。必须手动执行 3.1 的重启命令，或者去腾讯云后台点"重启服务器"，把内存彻底放出来。

网络不通 / DNS 出问题。服务器突然断网，或者防火墙把 OpenClaw 往外发消息的路堵了。急救：先看腾讯云"安全组"有没有放行对应端口。不会看代码就用最粗暴的办法，终端里 ping baidu.com，一直有数据跳出来说明网通；提示超时就是断网了，提腾讯云工单求助。

⚙️ 第四章：OpenClaw 配置这一环

模型配好了、能聊天了，可一让它搜网页、读文件就报错。这通常是技能包（Skills）没装利索，或者权限没给够。

4.1 工具罢工（搜不了网、读不懂文档）

这情形就像给员工发了电脑，却没告诉他开机密码。三个最常见的低级错误，挨个核：

第一步，技能到底开没开。终端敲 openclaw skills list 回车。屏幕会列出一排技能，找到你要用的那个（web_search、Tavily 之类），看它后面状态是不是开着。

第二步，"钥匙"配没配对。这是八成小白栽跟头的地方。打开技能配置（一般在 ~/.openclaw/skills/技能名/config.json），核对填进去的 API Key、Token。重点看：复制粘贴时前后有没有多一个空格？有没有漏一个字母？标点是不是中文引号（必须是英文半角）？

第三步，拿最简单的任务试探。别一上来就上复杂活。搜网页报错，就单独发一句："调用搜索工具，查一下今天的天气"。成了，说明工具没坏，是你之前的指令太绕。

还是不行，就在飞书小窗里反复催小龙虾，让它立刻想办法把这个问题修掉。

4.2 满屏"没有权限"或"读写失败"

OpenClaw 跑在服务器里，要读你传上去的文件、要往外发消息，得过层层关卡。

路径写错了吗。你让它读 /root/文章.txt，文件其实躺在别处，系统找不到就报读写错。

云服务器"防火墙"没开。OpenClaw 怎么都连不上外部数据库（比如 Chroma 向量库），或者外部消息进不来：登录腾讯云控制台，找到这台机器的"安全组"，看 OpenClaw 要用的端口（8000 或特定数据库端口）是不是被默认规则拦了，手动加规则放行。具体要什么权限，直接跟小龙虾聊。

4.3 系统装傻："我不认识这个技能"

你确信插件装了，一下指令它却回"找不到对应技能"或者干脆没反应，查两处：

拼写和大小写。计算机死脑筋，WebSearch 和 websearch 在它眼里是两个东西，严格按手册上的名字呼叫。

重启治百病。这条重点标注：很多同学后台改了 config.json、或者刚装完新技能，转头就去对话框测，结果照旧报错。记住，任何配置改动都得重启 OpenClaw 服务才生效（关掉终端，把启动命令再跑一遍）。

💬 第五章：飞书连接这一环

5.1 消息发不出去

查应用状态。飞书后台 https://open.feishu.cn/ → 应用管理 → 确认应用没被封禁（截图见原文）。

查权限。飞书后台 → 权限管理 → 批量导入和导出权限，把官方给的那份贴进去（权限配不全会引发一连串问题，图片收不到就是其中之一）：

```json
{

  "scopes": {

    "tenant": [

      "contact:contact.base:readonly",

      "docx:document:readonly",

      "im:chat:read",

      "im:chat:update",

      "im:message.group_at_msg:readonly",

      "im:message.p2p_msg:readonly",

      "im:message.pins:read",

      "im:message.pins:write_only",

      "im:message.reactions:read",

      "im:message.reactions:write_only",

      "im:message:readonly",

      "im:message:recall",

      "im:message:send_as_bot",

      "im:message:send_multi_users",

      "im:message:send_sys_msg",

      "im:message:update",

      "im:resource",

      "application:application:self_manage",

      "cardkit:card:write",

      "cardkit:card:read"

    ],

    "user": [

      "contact:user.employee_id:readonly",

      "offline_access",

      "base:app:copy",

      "base:field:create",

      "base:field:delete",

      "base:field:read",

      "base:field:update",

      "base:record:create",

      "base:record:delete",

      "base:record:retrieve",

      "base:record:update",

      "base:table:create",

      "base:table:delete",

      "base:table:read",

      "base:table:update",

      "base:view:read",

      "base:view:write_only",

      "base:app:create",

      "base:app:update",

      "base:app:read"

    ]

  }

}
```

照这份手册从第一层往下捋，绝大多数基础故障都能自己收掉。真卡住了，把现象和报错原话发到群里，大家一起看。

# OpenClaw 飞书排障速查

把 OpenClaw 接到飞书后，常见目标无非是让助手自动找素材、发内容、管日程。真正影响体验的，往往是授权、消息、角色、外部依赖等环节的静默失败。下面按场景梳理，并给出通用定位路径。

## 授权范围先补齐

在开放平台后台为应用加入所需能力，保存后继续点击下一步完成授权确认。可将以下内容作为授权项参考：

```json
[
  "sheets:spreadsheet.meta:read",
  "sheets:spreadsheet:read",
  "sheets:spreadsheet:create",
  "sheets:spreadsheet:write_only",
  "docs:document:export",
  "docs:document.media:upload",
  "board:whiteboard:node:create",
  "board:whiteboard:node:read",
  "calendar:calendar:read",
  "calendar:calendar.event:create",
  "calendar:calendar.event:delete",
  "calendar:calendar.event:read",
  "calendar:calendar.event:reply",
  "calendar:calendar.event:update",
  "calendar:calendar.free_busy:read",
  "contact:contact.base:readonly",
  "contact:user.base:readonly",
  "contact:user:search",
  "docs:document.comment:create",
  "docs:document.comment:read",
  "docs:document.comment:update",
  "docs:document.media:download",
  "docs:document:copy",
  "docx:document:create",
  "docx:document:readonly",
  "docx:document:write_only",
  "drive:drive.metadata:readonly",
  "drive:file:download",
  "drive:file:upload",
  "im:chat.members:read",
  "im:chat:read",
  "im:message",
  "im:message.group_msg:get_as_user",
  "im:message.p2p_msg:get_as_user",
  "im:message:readonly",
  "search:docs:read",
  "search:message",
  "space:document:delete",
  "space:document:move",
  "space:document:retrieve",
  "task:comment:read",
  "task:comment:write",
  "task:task:read",
  "task:task:write",
  "task:task:writeonly",
  "task:tasklist:read",
  "task:tasklist:write",
  "wiki:node:copy",
  "wiki:node:create",
  "wiki:node:move",
  "wiki:node:read",
  "wiki:node:retrieve",
  "wiki:space:read",
  "wiki:space:retrieve",
  "wiki:space:write_only"
]
```

## 5.2 消息发出后无回应

若内容已发送但助手没有反馈，可从五个方向定位：

- 事件订阅是否保存生效
- 回传地址能否从公网触达
- 边界防护是否放通
- 应用是否已进入目标会话
- 服务端自身是否异常，第二章、第三章的方案是否已验证

## 5.3 群里不 @ 就沉默

让小龙虾把目标群（群 id：xxx）的 requireMention 调整为 false。该 id 可在群设置底部找到。

## 5.4 多角色协同不生效

多角色叠加建群并不简单，建议先把单个角色跑通。飞书版本、授权范围、OpenClaw 版本、技能包、建群方式存在差异时，故障表现也会不同。

多数多角色失效，并非模型不可用，而是配置文件没有被正确修改。此时需要人工核对 openclaw.json，重点编辑 agents、channels、bindings、tools。以下为可替换密钥的示例：

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "kimicode/kimi-k2.5"
      },
      "compaction": {
        "mode": "safeguard"
      }
    },
    "list": [
      {
        "id": "main",
        "default": true,
        "name": "guang-openclaw",
        "workspace": "/root/clawd/main",
        "model": "kimicode/kimi-k2.5"
      },
      {
        "id": "wiki",
        "name": "知识库助手",
        "workspace": "/root/clawd/wiki",
        "model": "kimicode/kimi-k2.5"
      },
      {
        "id": "money",
        "name": "理财达人",
        "workspace": "/root/clawd/money",
        "model": "kimicode/kimi-k2.5"
      },
      {
        "id": "wechat-mp",
        "name": "公众号助手",
        "workspace": "/root/clawd/wechat-mp",
        "model": "kimicode/kimi-k2.5"
      }
    ]
  },
  "tools": {
    "profile": "full",
    "agentToAgent": {
      "enabled": true,
      "allow": [
        "main",
        "wiki",
        "money",
        "wechat-mp"
      ]
    }
  },
  "bindings": [
    {
      "agentId": "main",
      "match": {
        "channel": "feishu",
        "accountId": "main"
      }
    },
    {
      "agentId": "wiki",
      "match": {
        "channel": "feishu",
        "accountId": "wiki"
      }
    },
    {
      "agentId": "money",
      "match": {
        "channel": "feishu",
        "accountId": "money"
      }
    },
    {
      "agentId": "wechat-mp",
      "match": {
        "channel": "feishu",
        "accountId": "wechat-mp"
      }
    }
  ],
  "channels": {
    "feishu": {
      "enabled": true,
      "accounts": {
        "main": {
          "appId": "cli_xxxxxxxxxxxxxxxx",
          "appSecret": "你的AppSecret",
          "streaming": true,
          "dmPolicy": "open",
          "groupPolicy": "open",
          "allowFrom": ["*"],
          "renderMode": "text"
        },
        "wiki": {
          "appId": "cli_xxxxxxxxxxxxxxxx",
          "appSecret": "你的AppSecret",
          "streaming": true,
          "dmPolicy": "open",
          "groupPolicy": "open",
          "allowFrom": ["*"],
          "renderMode": "text"
        },
        "money": {
          "appId": "cli_xxxxxxxxxxxxxxxx",
          "appSecret": "你的AppSecret",
          "streaming": true,
          "dmPolicy": "open",
          "groupPolicy": "open",
          "allowFrom": ["*"],
          "renderMode": "text"
        },
        "wechat-mp": {
          "appId": "cli_xxxxxxxxxxxxxxxx",
          "appSecret": "你的AppSecret",
          "streaming": true,
          "dmPolicy": "open",
          "groupPolicy": "open",
          "allowFrom": ["*"],
          "renderMode": "text"
        }
      }
    }
  }
}
```

**agents：角色与模型**

这里定义有哪些数字同事，以及各自的工作目录和模型。示例中有四个角色：主助手、知识库、理财、👸号。若某个助手只做简单问答，可换用成本更低的基础模型。

**channels：外部入口**

系统需要渠道才能收发消息。示例只启用飞书，并在后台创建四个应用账号，与四个角色一一对应。

**bindings：账号与角色映射**

它负责把某个飞书账号收到的内容交给指定角色。例如 main 账号收到消息后，交给 main 角色处理。

**tools：能力授权**

默认情况下，助手只处理文本。要联网查询、读取表格、生成图片，需要开放相应能力。profile 设为 full 表示开放全部底层工具；agentToAgent 设为 true，且 allow 包含四个角色，表示允许角色之间互相转交任务。授权越全，模型在执行前选择工具的耗时越明显；若感觉变慢，可回收非必要能力。

## 第六章：外部依赖异常

OpenClaw 的关键场景，是让助手连接互联网，完成素材采集与内容发布。模型本身正常，却在联网或发图时报错，多半是外部限制触发。

### 6.1 网页抓取失败

需要自动采集📕、抖音的对标内容时，可依次排查：

1. 虚拟浏览器未开启：终端执行 openclaw browser status，确认状态；未启动时无法访问页面。
2. 页面尚未渲染完成：自动流程很快，复杂页面却可能延迟。可让小龙虾加入 3-5 秒等待。
3. 命中风控：高频访问容易被识别。降低频率，并为私域页面准备 Cookie。

登录态提取：页面加载完成后，按 F12（笔记本可尝试 Fn+F12），进入网络/Network，筛选 Fetch，刷新页面，选择最上方请求，在 request headers 中找到 cookie，复制给小龙虾。

### 6.2 搜索结果为空

可安装 openclaw-tavily-search，让助手基于 Tavily 查询网页。用法可参考 clawhub.ai 上的官方技能页。

先在 tavily.com 注册并取得 api key，再提供给小龙虾。每月 1000 次额度通常足够。

### 6.3 文件与图片处理报错

生成海报后准备自动发送，却遇到 Error，可重点看三项：

1. 路径不完整：只写文件名时，助手会在当前目录查找。应提供完整路径，例如 /root/images/头像.png。
2. 大小或格式受限：通过飞书对话框上传时，可能受 10MB 或 JPG/PNG 限制。可先上传到服务器，再提供绝对路径。
3. 图片未回传：明确要求把图片发到对话框，而不是只落盘。

## 总结

类型不明时，可用如下路径：

1. 查看服务状态：执行 openclaw status，确认运行正常。
2. 查看模型状态：使用 /status，确认可用。
3. 做最小测试：用简单提示词复现，排除复杂场景。
4. 隔离变量：更换模型，开启新会话 /new，单独测试工具。
5. 查看日志：执行 openclaw logs，寻找错误堆栈。
6. 重启网关：执行 openclaw gateway restart，很多异常会因此消失。

记忆方式：先状态，后分层，最小复现，再看日志。按层次定位，多数异常都有迹可循。

# 我的AI创业实验

写在前面：主业是在大厂敲代码，现在把全部精力押在了 AI 内容这条路上。

这个账号会持续更新两类东西——我做副业路上摔过的每一个坑，以及我亲手用过的各类 AI 工具的真实体验。

给自己定了个小目标：三个月内，让副业月收入突破一万。