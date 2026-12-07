# OpenClaw 多 Agent 体系搭建指南







各位好，我是XXX。想要把小龙虾打造得像贾维斯一样得力，首要前提是全方位了解自己。可问题在于：参照别人的教程时，很多朋友不知道该从哪里入手，也不清楚不同场景下该配置什么样的技能。

我在几次线下培训中发现，新手非常容易把“渠道”和“多 Agent”混淆，也把“多个飞书机器人”与“Agent”的概念搞混。因此，我试图用一篇文章拆解 OpenClaw 的基础架构，帮大家理清思路。

**一、多 Agent 到底是什么？**

简单来说，多 Agent 就是在一个 OpenClaw 实例中部署多个智能体。与多渠道相比，多 Agent 的作用更加明显，配置也更容易上手。

![](img/f3e71655fffe3e3a5fec83539c9dd61c.png)

举例来说，只需要一句话，就能在 OpenClaw 中部署好多个 Agent：

“我需要配置 3 个 Agent
1、搜集素材的 Agent
2、内容编写的 Agent
3、内容发布的 Agent”

接着再细化每个 Agent 的参数：

- 素材采集 Agent：工作空间指向 /root/.openclaw/collect，大模型选用千问，技能通过 opencli 以网页方式抓取素材。
- 内容撰写 Agent：工作空间指向 /root/.openclaw/content，大模型选用 gpt5.4。
- 内容发布 Agent：工作空间指向 /root/.openclaw/publish，大模型选用千问3.5。

把这些要求发送给 OpenClaw，你的多智能体体系就初步搭建完成，之后还能对各个 Agent 进行统一管理。你也可以直接询问系统，查询当前注册了多少个 Agent。

![](img/91af9537d043c14faa1a6a507081b615.png)

当然，你也可以为每个 Agent 单独绑定一个渠道。配置渠道时，注意不要使用中文命名。将对应的 AppId 和密钥填入即可。在 channels 配置项里，按如下格式设置多个飞书机器人和 Agent：

```json
"feishu": {
  "enabled": true,
  "appId": "xxxx",
  "appSecret": "xxxx",
  "domain": "feishu",
  "groupPolicy": "open",
  "accounts": {
    "main": {
      "enabled": true,
      "name": "太阳鸟的主管",
      "appId": "XX",
      "appSecret": "XX",
      "domain": "feishu",
      "dmPolicy": "open",
      "groupPolicy": "open"
    },
    "content": {
      "enabled": true,
      "name": "太阳鸟的内容助手",
      "appId": "XX",
      "appSecret": "XX",
      "domain": "feishu",
      "dmPolicy": "open",
      "groupPolicy": "open"
    },
    "push": {
      "enabled": true,
      "name": "太阳鸟的助手2",
      "appId": "XX",
      "appSecret": "XX",
      "domain": "feishu",
      "dmPolicy": "open",
      "groupPolicy": "open"
    }
  }
}
```

main：App ID = \*\*\*\*\*\*\*\*\*\*\*，App Secret = \*\*\*\*\*\*\*\*\*\*\*
content：App ID = \*\*\*\*\*\*\*\*\*\*\*，App Secret = \*\*\*\*\*\*\*\*\*\*\*
push：App ID = \*\*\*\*\*\*\*\*\*\*\*，App Secret = \*\*\*\*\*\*\*\*\*\*\*

**二、多渠道接入**

初次安装好 OpenClaw，就可以配置多个消息渠道，每个渠道都需要对应的 AppId 和密钥。不过每个渠道都可以挂载同一个默认智能体进行对话。支持的渠道包括飞书、🐧、🛰️、企业🛰️等，但它们最终都指向同一个 Agent。

![](img/387ee3d6aba700a589c1361b34d4414e.png)

多渠道的配置比较繁琐，需要逐一登录各平台官网创建应用，再复制 appid、密钥、授权信息等。因此，建议优先选择配置最简单、体验最顺手的渠道，比如飞书，或者企业🛰️。

**三、Skill 该如何设计？**

现场常见的 Skill 很多，但一个完整的 Agent 本质上是将 Skill 固化成标准化流程。如果你想打造一个专门写👸号文章的 Skill，发现别人的现成方案不完全符合需求，就可以借助 AI 编程工具来实现。比如 Claude Code。不过它的命令行界面对小白并不友好，我更倾向于推荐可视化工具 Qoder，这也是我自己最常使用的。

![](img/13bf24924b26e85c9d42e9409ef74567.png)

设计 Skill 最稳妥的方式是“用多了再优化”。如果你还没有实战经验，可以先去腾讯的 Skill 官网下载现成的 Skill 进行测试。

其实深入了解 Skill 并不复杂，只需明确它由哪些文件组成即可，核心是 SKILL.md，其余文件可选。典型结构如下：

.agent/skills/my-skill/
├── SKILL.md # 核心说明文件（必需）
├── scripts/ # 辅助脚本（可选）
│ ├── helper.py
│ └── processor.js
├── examples/ # 使用示例（可选）
│ └── example1.md
└── resources/ # 资源文件（可选）
└── template.yaml

现在的大多数 AI 编程工具都内置了 create-skill 功能，创建完成后即可直接使用。没必要啰嗦太多，直接把你的标准作业程序（SOP），或者之前的 Skill 满足不了的新需求，加进去就行。

![](img/3476a39789d8ce552bdb268beb66c93d.png)

一个优秀的 Skill 必然经过多次需求打磨，其背后可能还调用了某些软件的基础能力，因此你需要对相关软件有基本的了解。

**四、CLI 是什么？**

除了 Skill，CLI 最近也很火。它和 Skill 很相近，区别在于 Skill 的功能相对精简，而 CLI 能把软件的全部功能以命令行形式罗列出来，最后由 Skill 来调用。

![](img/13ab525843963039bc80d502bb0b5d20.png)

CLI 更像是一本软件使用说明书和接口参数手册，记录了如何操作这款软件，以及 AI 应该如何调用它。一般来说，CLI 内部会包含 Skill 能力。

如果你是新手，先把 Skill 跑通整个闭环就足够了。

**五、完整 Agent 体系的系统设计**

一套优秀的设计只需要一个总控 Agent 进行调度，也就是单一渠道对应单一机器人。没必要为每个 Agent 单独配置渠道，由一个主管 Agent 统筹管理即可。

![](img/bc052c3bc28031918f3e96f91a424704.png)

可以参考从👸号内容采集到发布的完整闭环设计图。每个 Agent 下面都要配置相应技能，而每个技能可以是自研的 Skill，也可以是现成的 CLI 能力，甚至是能直接操控浏览器的功能。这种设计要求你清楚 AI、技能和 CLI 的边界。

具体来说，体系中应包含一个主管 Agent、一个内容收集 Agent、一个内容生成 Agent，以及一个内容发布 Agent。拆分得越细致，Agent 出错的概率就越低。这套思路借鉴了软件开发流程，等你对自身需求足够熟悉后，也可以让 AI 帮你完成拆分。

![](img/b3da1d26bdd3a3ba7f3a98db4bc9fc0e.png)

给主管 Agent 的指令是：它可以与所有子 Agent 对话。在配置文件中有一个关键项——子 Agent 的数量，所有下属 Agent 都由主管 Agent 调度。

在执行调度时，主管 Agent 不会亲自动手，而是调用相应的子代理去处理任务。因此，当你把一套完整的 Agent 体系配置好之后，不需要再建多个群聊。群聊容易导致 Agent 接收到的记忆不一致，对新手来说还需要额外的配置工作。

![](img/3bb9a0941817a600fd0581f3b9013746.png)

回到架构设计本身，在搭好 Agent 框架之后，还需要确定每个智能体应具备的 Skill，不同功能对应不同的 Skill，体现出各自的价值。

**六、总结**

小龙虾并不是豆包，它不是那种「开箱即用」的产品。在 OpenClaw 的闭环中，目前缺少验证机制，一个优秀的 Agent 必须能分辨什么是正确、什么是错误，清楚在什么时候该保存记忆，什么时候不该报错并记忆。

（上面我忘了讲小龙虾的记忆体系和角色设置体系，感兴趣的朋友可以参加线上 OpenClaw 从入门到多 Agent 的训练营，或参加线下活动。）

它是一个「可塑性很强」的平台——你投入多少，它就回报多少。

如果你只把它当成另一个聊天机器人，那它确实不如豆包。但如果你愿意花时间去了解、去配置、去调教……

它能成为驻扎在你电脑里的贾维斯。