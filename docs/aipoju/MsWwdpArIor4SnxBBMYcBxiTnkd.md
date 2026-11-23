# 左脚踩右脚，小白 OpenClaw 万能救助指南（全程人话，放心食用）

> 来源：[https://d16rg8unadx.feishu.cn/docx/MsWwdpArIor4SnxBBMYcBxiTnkd](https://d16rg8unadx.feishu.cn/docx/MsWwdpArIor4SnxBBMYcBxiTnkd)

# 前言

大家好，我是水月。

这篇文章的诞生，来自于我最近的真实崩溃经历。

最近我做了两件事：一是帮破局全部员工一个一个装 OpenClaw，二是开了一场直播，手把手带破局行动家们一起装。

装的过程很顺利，大家都很兴奋，装完就开始让龙虾帮忙改这改那——加飞书、接 Telegram、换模型、改配置……

然后，崩了。

不是一个人崩，是**一波接一波地崩**。员工这边，今天张三的挂了，明天李四的起不来，后天王五的配置被改成了一坨不可名状的 JSON。行动家那边也一样，直播刚结束，私信就炸了。我的微信消息列表全是：

**"水月，我的龙虾不说话了"**

**"水月，我改了个啥它就挂了"**

**"水月，救命！！！"**

我一天登了十几台服务器，修了十几个配置文件，直播间里一边教大家装，私信一边帮人救火，眼睛都看花了。

最崩溃的是什么？**每次都是同样的问题**——龙虾把自己的配置改坏了，然后挂了，然后大家都不会修。因为他们修配置的工具，就是龙虾本身。龙虾挂了，工具就没了。

**这两次经历让我彻**底明白了一件事：OpenClaw 的安装不难，难的是它挂了以后怎么办。尤其是对不懂技术的小白来说，看着命令行里的报错信息，完全不知道从哪下手。

所以我想通了：我不能当所有人的急救员，我得给每个人一个急救包。

这个急救包，就是这篇教程。

用过 OpenClaw 的朋友应该都遇到过这种情况——你让龙虾帮你改配置，比如接入 Telegram、换模型、加通道，它很听话地改了，然后它重启了，然后……它就不回你消息了。

你慌了，打开飞书，没反应。打开 Telegram，没反应。你的龙虾，把自己改挂了。

更尴尬的是，OpenClaw 本身就是你修配置的工具，它挂了，你就没工具修了。这就像你把钥匙锁车里了——你需要钥匙开门，但钥匙在车里。

所以这篇教程，就是教大家：在车外面藏一把备用钥匙。

这把备用钥匙，就是 **Claude Code**。

它直接跑在你的服务器命令行里，不依赖 OpenClaw，不依赖飞书，不依赖 Telegram。只要你能登录服务器，它就能帮你修好一切。

# 什么是 Claude Code

Claude Code 是 Anthropic（Claude 的爹）出的一个命令行 AI 工具，可以直接在终端里和 Claude 对话，让它帮你读文件、改文件、执行命令。

你可以把它理解成——一个住在你服务器终端里的程序员，不需要任何界面，打字就能干活。

**为什么选 ****Claude Code**** 当备用钥匙：**

• 不依赖 OpenClaw，OpenClaw 挂了它照样能用

• 直接在服务器上运行，不需要额外的服务

• 说人话就能修配置，不需要你懂 JSON 语法

• 它能直接读取、修改 OpenClaw 的配置文件，还能执行重启命令

# 一、安装 Claude Code（全程只用配置一次，之后使用无需再次配置）

**⚠**️ 本教程的安装方式基于中转站（aicodemirror），如果你用的是 Anthropic 官方 API，安装方式不同，请参考官方文档。

## 一）登录你的服务器

打开腾讯云（或你的服务商），找到你的服务器，点登录 → 免密连接。

https://console.cloud.tencent.com/lighthouse/instance/index?rid=15

![](img/d1de62446ee5a5d7b7962a16b9d6789f.png)

![](img/d22991900a28c815d5cd66f16dcf56a4.png)

## 二）安装 Claude Code（三条命令，按顺序执行）

### 1、安装运行环境

复制粘贴到终端，回车执行：

```
curl -fsSL https://download.aicodemirror.com/env_deploy/env-install.sh | bash
```

![](img/e1d9171df6ba94e1dcf5701425e1be9f.png)

![](img/760587f934255fc223e6443f20abc6a2.png)

等它跑完，一般只有几秒钟。

### 2、安装 Claude Code 本体

```
npm install -g @anthropic-ai/claude-code
```

![](img/10fe96816294659853a275b415a4df30.png)

![](img/af48a4c0c17b488502efbdd4e33d6f8b.png)

### 3、配置中转站 API Key

把下面命令中标红色的 **你的API_KEY** 替换成你自己的中转站 key，然后执行：

```
curl -fsSL https://download.aicodemirror.com/env_deploy/env-deploy.sh | bash -s -- &quot;你的API_KEY&quot;
```

💡 **中转**站 API Key 在哪里拿？登录 aicodemirror 控制台：https://www.aicodemirror.com/dashboard/apikeys ，复制你的 key 即可。

注意：ClaudeCode 要单独建一个新的 key，不能使用之前 OpenClaw 的 key，ClaudeCode 选择官方订阅渠道。

![](img/bedce3d39dff236e7aa6c7ac5999368c.png)

![](img/ac47e0f7b56be19abf3d9bd9a90eeb65.png)

创建完之后，应该如下图所示：一个是 cc 外场景专用的 OpenClaw 的 key，另一个是官方订阅的 ClaudeCode 的 key

![](img/78b5e5a82acdfd8bb562b0e395afac6e.png)

![](img/f7bc965fd14e82bd0ca18ab3e6734397.png)

![](img/3608fe89b54b85503c660e654cbb6c01.png)

## 三）验证安装成功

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

如果看到 Claude Code 的界面出来了，说明安装成功 ✅

## 四）设置权限

第一次进入 Claude Code 之后，先设置权限，不然它每执行一个操作都要问你确认，急救的时候很烦。

**虽然权限很大，但是对于小白来讲，压根看不懂任何命令，即使是删除，小白也是看不懂的，所以与其害**怕，不如直接全权交给 Claude ，选择相信。用 AI 不疑，疑 AI 不用。

在 Claude Code 里输入：

```
/permissions
```

![](img/f2253aa5c13f88120fbe50e0b65804a3.png)

![](img/8d721266769cc0fd3ecc42fe89a58326.png)

然后需要**一条一条**添加三条规则：

### 1、添加第一条规则

选择 Add a **new **rule...，在输入框里手动输入（不要粘贴！注意大小写和英文括号) :

```
Bash(*)
```

![](img/52ece6a9c4022168e1e7720d1322fce0.png)

![](img/86e73914fed2700a7ffc07f11b591eda.png)

### 2、添加第二条规则

![](img/a251b2037b574bdad7309880c4b582ed.png)

再选 A**dd a** new rule...，手动输入，不要复制粘贴，注意大小写和英文括号：

```
Read(*)
```

![](img/4728752f4c91ad5206725b5b17707f5a.png)

![](img/d5a3dcf5cf6949c10b410c358f531a7a.png)

### 3、添加第三条规则

![](img/e3cf99b044f3490911c88868011869a2.png)

再选 A**dd a**** new rule..**.，手动输入，注意大小写和英文括号：

```
Write(*)
```

![](img/29e51665e7a9e5fe92104891bbcf72a5.png)

![](img/c644c9a9513f5c27fe4f5e2c56659d92.png)

**⚠️ 三个大坑，小白必看：**

**1）必须手动打字，不要粘贴！** 粘贴进去可能导致回车键失效，按了没反应

2）括号必须是英文括号 （），不是中文括号（）！ 中文括号无效

**3）一次只加一条规则**，不要把三条写在一起

设置完之后，按 Esc 退出权限设置界面，回到正常对话。

![](img/5837fda19e50f6757105519399c7075f.png)

然后输入 /exit 退出 Claude Code。

![](img/3eb9651fdd07f2528e4c47e243a8a7d3.png)

**至此，你的备用钥匙已经****准备****好了。**

# 二、OpenClaw 挂了怎么办（急救流程）

某天，你的龙虾突然不回消息了。别慌，只需要两步。

## 一）登录服务器

打开腾讯云 → 找到你的服务器 → 点登录 → 免密连接

![](img/79ba9eaf13e97894db7720185de6e046.png)

![](img/55e302b8bf5aadddec6ed1b02b9d844e.png)

## 二）启动 Claude Code，让它帮你搞定一切

在终端输入：

```
claude
```

![](img/003eae41da2830e34b26294f1facecc6.png)

![](img/e3c3762200c570a42be3f40a7be29d40.png)

![](img/5c13144eac140dff3fb6858f94e0efe4.png)

进入 Claude Code** 之后，直接用人话告****诉它你的情况就行。你不**需要记任何命令，Claude Code 会帮你查状态、定位问题、修复配置、重启服务，全部自动完成。

下面是几个常见场景，直接复制对应的话术发给它：

### 1、龙虾不回消息了，不知道什么情况

```
帮我看看 OpenClaw 是不是挂了，如果挂了就帮我修好，检查配置文件有没有问题，修复后重启
```

![](img/22dde532ddd6b6b2838acb402e89d505.png)

### 2、刚才改了配置，然后就挂了

```
我刚才让 OpenClaw 帮我改配置（这里可以加上你让OpenClaw改了啥配置，提供上下文，可以让ClaudeCode更快的定位并修复问题），然后它就挂了，帮我检查 OpenClaw 的配置文件哪里有问题，修复后重启
```

![](img/a53f85eccdbd4d745822f485dcf3d520.png)

### 3、加 Telegram 通道后挂了

**标红的地方，记得替换成你的 telegram bot** 的 token，顺手让它帮你接通就行了

```
我刚才让 OpenClaw 帮我加 Telegram 通道，bot 的 token：xxx，然后它挂了，帮我检查 telegram 相关的配置是否正确，修复后重启
```

![](img/d7660d7a9e4b2f80a9d927196cd2826b.png)

💡 Telegram bot token 如何获取？

![](img/91853436ea3a3818db1f56e054fa9f64.png)

### 4、换模型之后报错了

```
我刚才换了个模型（可以告诉它你让OpenClaw换了什么模型），然后 OpenClaw 就挂了，帮我检查模型配置是否正确，修好后重启
```

![](img/37cac7e11cbff4ceb00d77f5cf128efa.png)

### 5、完全不知道怎么回事，就是不回消息

```
OpenClaw 不回消息了，帮我从头排查一遍：先看状态，再看日志，找到问题原因，修复后重启
```

![](img/c092e51a97fb4a8245c9799faf09ea18.png)

**就这么简单。**你不需要知道任何命令，不需要看懂任何报错，只要能打开终端输入 claude，剩下的全交给它。

Claude Code 会自动读取配置文件、查看日志、找到错误、修复它、然后重启。全**程你**只需要看它操作，遇到它问你的地方，按回车确认就行。

## 三）确认恢复

Claude Code 修完之后，回到飞书或者 Telegram，给你的龙虾发条消息，看看它是不是活过来了。

# 三、任何 OpenClaw 的配置，Claude Code 都能帮你完成

相信大家在使用 OpenClaw 的过程中，最痛苦的就是一些改配置的操作，OpenClaw 经常把自己改宕机。

所以，**大家改配置的操作，都可以让 Claude Code **帮忙完成，准确度高达百分之 90 以上。

原因很简单，Claude Code 是为编程而生的，任何一步都是非常严谨，而 OpenClaw 更倾向于通用 agent，所以不是很仔细。

而且，Claude Code 是闭源的，Anthropic 也提供了 Claude Code 的专属 API 线路，而 OpenClaw 是开源大神自己搞出来的，接入的虽然也是 Claude 模型，但走的是 Claude AI 的 API 线路。

一句话，虽然 OpenClaw 和 Claude Code 都用的 Claude 模型，但 OpenClaw 接入的线路，并非是为了精确编辑文件设计的，而 Claude Code 则是专门为编程优化过的线路，所以会有这个差距。

这里列了 2 个小白最常遇到的翻车场景，以及对应要跟 Claude Code 说的话：

**翻车****一****：**没有让 OpenClaw 将默认模型改为中转站线路

![](img/e12ea053999100360ae52b2ff26d6ed3.png)

![](img/e06cbb98a561bbff07de3feeb97ac006.png)

👉 跟 Claude Code 说：帮**我把 OpenClaw 的默认模型改为中转站线路，不要走**官方订阅，否则每天开启新对话都会报错。

![](img/563fa779599b8092126e1639597a2dc8.png)

**翻车****二****：****加了多 agent 后挂了，或者多 agent 没有**生成单独的工作空间，俩模型，还是一个灵魂

如何创建 telegram 机器人，这里就不过多赘述了，在安装教程里有。

安装教程：[Openclaw 安装教程](https://d16rg8unadx.feishu.cn/wiki/PDd5wbCW6iyZh4kGvK1cAXGunYd?from=from_copylink)

![](img/e7f757405317d4f89af509568c1dc922.png)

👉 跟 Claude Code 说：帮我创建一个子 agent，telegram bot token：这里替换成你的 bot token。要有独立的工作空间，注意查询官方文档，不要出现语法错误。

![](img/b897db8f9c0addd7e368fffa326eaad6.png)

# 四、特殊情况

大家只要记住，如下问题，不是 Claude Code 和 OpenClaw 的问题

## 一）Claude 官方挂了

查询 Claude 状态

https://status.claude.com/

![](img/716e832206cb0d49cb95b4fb06eb1594.png)

## 二）中转站挂了

查询中转站状态，官方挂了中转站一定挂，就像发电厂挂了，你任何一家电力公司都供不了电一样

https://status.aicodemirror.com/

![](img/614dd914946c8333571f1b2a564e9a45.png)

# 五、总结

整个逻辑其实很简单：

**OpenClaw**** 是你的主力，****Claude Code**** 是你的备用。**

就像手机没电了，你还有个充电宝。手机能用的时候当然用手机，手机没电了就用充电宝先把手机充上。

左脚踩右脚，AI 修 AI，这就是 2026 年小白的生存之道。

现在你的 OpenClaw 出现任何问题，直接打开服务器，输入 claude ，然后打开 Claude Code，让他帮你修复吧～