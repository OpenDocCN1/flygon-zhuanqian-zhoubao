# OpenClaw 救命包：新手用 Claude Code 急救全攻略（全程大白话）

# 前言

大家好，我是水月。

这篇指南写出来，是因为我最近经历了两次让人非常崩溃的事情。

最近我做了两件事：给破局所有员工逐个安装 OpenClaw，并开直播手把手教行动家们操作。

安装过程很顺利，大家装好后都很兴奋，立刻让龙虾帮忙改配置——接飞书、连 Telegram、换模型、改参数……

结果却出大问题。

不是孤立事件，而是一波接着一波地出故障。员工方面，今天张三挂了，明天李四启动不了，后天王五的配置变成了一堆看不懂的 JSON。行动家那边也一样，直播刚结束，私信就爆了。我的微信列表里全是：

**"水月，我的龙虾不说话了"**

**"水月，我改了点什么它就挂了"**

**"水月，救命！！！"**

我一天登了十几台服务器，改了十几个配置文件，一边在直播间教学，一边在私信里救火，眼睛都快看花了。

最让人无语的是：问题总是重复的——龙虾把自己的配置改坏了，然后挂了，然后没人能修。因为他们用来修配置的工具，就是龙虾本身。龙虾一旦挂掉，修配置的工具也随之消失。

这两次经历让我彻底明白一件事：OpenClaw 的安装不难，真正难的是它挂了之后怎么自救。特别是对不懂技术的新手来说，看着命令行里的报错，完全不知道该从哪开始。

所以我想通了：我不能当所有人的急救员，我得给每个人准备一个急救包。

这个急救包，就是这篇指南。

用过 OpenClaw 的朋友应该都遇到过这种情况——你让龙虾帮你改配置，比如接入 Telegram、换模型、加通道，它很乖地改了，重启之后……却不回消息了。

你慌了，打开飞书没反应，打开 Telegram 也没反应。你的龙虾，把自己搞挂了。

更尴尬的是，OpenClaw 本身就是你用来修配置的工具，它挂了，你就没工具可用了。这就像把钥匙锁进了车里——你需要钥匙开门，可钥匙就锁在车内。

所以这篇教程，就是教大家：在车外藏一把备用钥匙。

这把备用钥匙，就是 Claude Code。

它直接在你的服务器命令行里运行，不依赖 OpenClaw，不依赖飞书，不依赖 Telegram。只要你能登录服务器，它就能帮你把一切修好。

# 什么是 Claude Code

Claude Code 是 Anthropic（Claude 的开发公司）推出的一款命令行人工智能工具，可以直接在终端里跟 Claude 对话，让它帮你读取文件、修改文件、运行命令。

你可以把它想象成——常驻在服务器终端里的一位程序员，不需要图形界面，敲几行字就能干活。

选 Claude Code 作为备用方案的理由：

• 不依赖 OpenClaw，即使 OpenClaw 崩了，它依然可用

• 直接在服务器上运行，不需要额外服务支持

• 用自然语言就能改配置，不需要你懂 JSON 语法

• 它可以直接读取、编辑 OpenClaw 的配置文件，还能执行重启指令

# 一、安装 Claude Code（一次设置，之后无需重复）

⚠️ 提醒：本文的安装步骤基于中转站（aicodemirror）。若你使用的是 Anthropic 官方 API，操作方式会有所不同，请查看官方文档。

## 一）登录服务器

打开腾讯云（或你使用的云服务商），找到自己的服务器，点击登录，选择免密连接。

https://console.cloud.tencent.com/lighthouse/instance/index?rid=15

![](img/d1de62446ee5a5d7b7962a16b9d6789f.png)

![](img/d22991900a28c815d5cd66f16dcf56a4.png)

## 二）安装 Claude Code（共三条命令，依次运行）

### 1、安装运行环境

把下面内容复制到终端，按回车运行：

```
curl -fsSL https://download.aicodemirror.com/env_deploy/env-install.sh | bash
```

![](img/e1d9171df6ba94e1dcf5701425e1be9f.png)

![](img/760587f934255fc223e6443f20abc6a2.png)

等待执行完毕，通常只需几秒钟。

### 2、安装 Claude Code 主程序

```
npm install -g @anthropic-ai/claude-code
```

![](img/10fe96816294659853a275b415a4df30.png)

![](img/af48a4c0c17b488502efbdd4e33d6f8b.png)

### 3、配置中转站 API Key

将下方命令中标红的 你的API_KEY 换成你自己的中转站 key，然后运行：

```
curl -fsSL https://download.aicodemirror.com/env_deploy/env-deploy.sh | bash -s -- &quot;你的API_KEY&quot;
```

💡 中转站 API Key 怎么获取？登录 aicodemirror 控制台：https://www.aicodemirror.com/dashboard/apikeys，复制你的 key 即可。

注意：Claude Code 需要另行新建一个 key，不能沿用之前 OpenClaw 的 key，Claude Code 应选择官方订阅渠道。

![](img/bedce3d39dff236e7aa6c7ac5999368c.png)

![](img/ac47e0f7b56be19abf3d9bd9a90eeb65.png)

创建完成后，界面大致如下图所示：一个是 cc 外场景专用的 OpenClaw key，另一个是官方订阅的 Claude Code key

![](img/78b5e5a82acdfd8bb562b0e395afac6e.png)

![](img/f7bc965fd14e82bd0ca18ab3e6734397.png)

![](img/3608fe89b54b85503c660e654cbb6c01.png)

## 三）验证安装是否成功

```
source /root/.bashrc
```

![](img/2d6fa70cefb45fe2f69c01e9cbc5dc33.png)

![](img/e05498c7df5c6c2bcfcdbfbd8586abe6.png)

```
claude
```

![](img/e0acd137f183ad200a3d934e841f0bfa.png)

![](img/4a45b4159ebc1589c53184ad3237ae30.png)

![](img/3c334edac64f4069e7cbedeb23ec28cb.png)

![](img/b349f18086a31ab5e47d75f118725ebf.png)

![](img/592d194364b7c11e742ef9df77079489.png)

如果出现 Claude Code 的界面，就说明安装成功 ✅

## 四）设置权限

初次进入 Claude Code 后，先设置权限。否则它每执行一个操作都会要求你确认，急救时会很麻烦。

虽然权限较大，但对新手来说，根本看不懂任何命令，即使是删除指令也看不懂。与其担心，不如直接全部信任给 Claude，选择相信。相信 AI，就别怀疑。

在 Claude Code 中输入：

```
/permissions
```

![](img/f2253aa5c13f88120fbe50e0b65804a3.png)

![](img/8d721266769cc0fd3ecc42fe89a58326.png)

然后需要逐条添加三条规则：

### 1、添加第一条规则

选择 Add a new rule...，在输入框里手动敲入（请勿粘贴！注意大小写和英文括号）：

```
Bash(*)
```

![](img/52ece6a9c4022168e1e7720d1322fce0.png)

![](img/86e73914fed2700a7ffc07f11b591eda.png)

### 2、添加第二条规则

![](img/a251b2037b574bdad7309880c4b582ed.png)

再次选择 Add a new rule...，手动输入，不要复制粘贴，注意大小写和英文括号：

```
Read(*)
```

![](img/4728752f4c91ad5206725b5b17707f5a.png)

![](img/d5a3dcf5cf6949c10b410c358f531a7a.png)

### 3、添加第三条规则

![](img/e3cf99b044f3490911c88868011869a2.png)

再次选择 Add a new rule...，手动输入，注意大小写和英文括号：

```
Write(*)
```

![](img/29e51665e7a9e5fe92104891bbcf72a5.png)

![](img/c644c9a9513f5c27fe4f5e2c56659d92.png)

**⚠️ 三个要避免的坑，新手必看：**

1）必须手动输入，不能粘贴！粘贴可能导致回车键失效，按了没反应

2）括号必须是英文括号（），不是中文括号（）：中文括号无效

3）每次只添加一条规则，不要将三条写在一起

设置完成后，按 Esc 退出权限设置界面，回到正常对话。

![](img/5837fda19e50f6757105519399c7075f.png)

接着输入 /exit 退出 Claude Code。

![](img/3eb9651fdd07f2528e4c47e243a8a7d3.png)

至此，你的应急钥匙已经准备好了。

# 二、OpenClaw 崩了怎么办（急救步骤）

万一天你的龙虾突然不回消息了，别慌，只需两步。

## 一）登录服务器

打开腾讯云 → 找到服务器 → 登录 → 免密连接

![](img/79ba9eaf13e97894db7720185de6e046.png)

![](img/55e302b8bf5aadddec6ed1b02b9d844e.png)

## 二）启动 Claude Code，让它帮你搞定一切

在终端里输入：

```
claude
```

![](img/003eae41da2830e34b26294f1facecc6.png)

![](img/e3c3762200c570a42be3f40a7be29d40.png)

![](img/5c13144eac140dff3fb6858f94e0efe4.png)

进入 Claude Code 后，直接用大白话描述你的情况。你不需要背任何命令，Claude Code 会自动帮你查状态、定位问题、修复配置、重启服务，全程自动完成。

下面是几个常见场景，直接复制对应的话术发给它：

### 1、龙虾不回消息，不知道什么情况

```
帮我看看 OpenClaw 是不是挂了，如果挂了就帮我修好，检查配置文件有没有问题，修复后重启
```

![](img/22dde532ddd6b6b2838acb402e89d505.png)

### 2、刚改了配置，然后就挂了

```
我刚才让 OpenClaw 帮我改配置（这里可以加上你让OpenClaw改了啥配置，提供上下文，可以让ClaudeCode更快的定位并修复问题），然后它就挂了，帮我检查 OpenClaw 的配置文件哪里有问题，修复后重启
```

![](img/a53f85eccdbd4d745822f485dcf3d520.png)

### 3、加 Telegram 通道后挂了

**标红部分，记得替换成你自己的 telegram bot token，然后让它帮你接通即可**

```
我刚才让 OpenClaw 帮我加 Telegram 通道，bot 的 token：xxx，然后它挂了，帮我检查 telegram 相关的配置是否正确，修复后重启
```

![](img/d7660d7a9e4b2f80a9d927196cd2826b.png)

💡 Telegram bot token 怎么获取？

![](img/91853436ea3a3818db1f56e054fa9f64.png)

### 4、换模型后报错了

```
我刚才换了个模型（可以告诉它你让OpenClaw换了什么模型），然后 OpenClaw 就挂了，帮我检查模型配置是否正确，修好后重启
```

![](img/37cac7e11cbff4ceb00d77f5cf128efa.png)

### 5、完全搞不懂是怎么回事，就是不回消息

```
OpenClaw 不回消息了，帮我从头排查一遍：先看状态，再看日志，找到问题原因，修复后重启
```

![](img/c092e51a97fb4a8245c9799faf09ea18.png)

**就这么简单。**你不需要知道任何命令，不需要看懂任何报错，只要能打开终端输入 claude，剩下的全部交给它。

Claude Code 会自动读取配置文件、查看日志、找到错误、修复它、然后重启。全程你只需要看着它操作，遇到它询问的地方，按回车确认就行。

## 三）确认恢复

Claude Code 修完之后，回到飞书或 Telegram，给你的龙虾发条消息，看看它是不是活过来了。

# 三、OpenClaw 的任何配置，Claude Code 都能帮你搞定

很多人在用 OpenClaw 时，最头疼的就是改配置，OpenClaw 常常把自己改宕机。

所以，改配置的操作都可以交给 Claude Code 来做，准确率能达到 90% 以上。

原因很简单：Claude Code 生来就是为了编程，每一步都非常严谨；而 OpenClaw 更偏向通用 agent，不够细致。

另外，Claude Code 是闭源的，Anthropic 为其提供了专属 API 线路；OpenClaw 是开源大神自己搭建的，虽然也用 Claude 模型，但走的是 Claude AI 的 API 线路。

简而言之：虽然 OpenClaw 和 Claude Code 都用 Claude 模型，但 OpenClaw 接入的线路并非为精确编辑文件设计，而 Claude Code 是专门针对编程优化的线路，所以会有这个差别。

下面列出 2 个新手最常遇到的翻车现场，以及该对 Claude Code 怎么说：

**翻车一：没让 OpenClaw 将默认模型改为中转站线路**

![](img/e12ea053999100360ae52b2ff26d6ed3.png)

![](img/e06cbb98a561bbff07de3feeb97ac006.png)

👉 对 Claude Code 说：把 OpenClaw 的默认模型改为中转站线路，不要走官方订阅，否则每天新建对话都会报错。

![](img/563fa779599b8092126e1639597a2dc8.png)

**翻车二：加了多 agent 后挂了，或者多 agent 没有生成独立的工作空间，两个模型，还是一个灵魂**

如何创建 Telegram 机器人，这里就不再赘述，安装教程里有说明。

安装教程：[Openclaw 安装教程](https://d16rg8unadx.feishu.cn/wiki/PDd5wbCW6iyZh4kGvK1cAXGunYd?from=from_copylink)

![](img/e7f757405317d4f89af509568c1dc922.png)

👉 对 Claude Code 说：帮我创建一个子 agent，telegram bot token：把这里换成你的 bot token。需要独立的工作空间，记得查阅官方文档，避免出现语法错误。

![](img/b897db8f9c0addd7e368fffa326eaad6.png)

# 四、特殊情况

大家只要记住，下面这些问题，跟 Claude Code 和 OpenClaw 本身没关系。

## 一）Claude 官方故障

查询 Claude 状态

https://status.claude.com/

![](img/716e832206cb0d49cb95b4fb06eb1594.png)

## 二）中转站故障

查询中转站状态，官方挂了中转站一定挂，就像发电厂出故障，所有电力公司都供不了电一样

https://status.aicodemirror.com/

![](img/614dd914946c8333571f1b2a564e9a45.png)

# 五、总结

整个逻辑非常简单：

OpenClaw 是你的主力，Claude Code 是你的备用。

就像手机没电了，你还有充电宝。手机能用就用手机，手机没电了就用充电宝先把它充上。

左脚踩右脚，AI 修 AI，这就是 2026 年小白的生存之道。

现在 OpenClaw 出现任何问题，直接打开服务器，输入 claude，打开 Claude Code，让它帮你修复吧～