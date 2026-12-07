# 零门槛搭建 Hermes 👸号 AI 自动写作系统，附图文实操教程

嗨，我是XXX，网名“零号数字人”。法学硕士，就职于高端装备制造央企，长期钻研 AI Agent 工具，希望把亲测经验分享给零基础朋友，让大家都能用好 AI，实现效率提升。

提到 Hermes，网上两极分化：有人说它只是换了个马甲的 Agent 工具，迟早会回归 OpenClaw；也有人说它强大到足以取代 OpenClaw。我抱着怀疑态度，深度使用了几天，专攻🛰️👸号 AI 自动化写作场景。生成的几篇文章几乎无需修改，完全符合我的预期，排版风格也越来越完善，至少过了我自己的关。

OpenClaw 早就能实现类似效果，但 Hermes 最大的不同在于：**它能自主总结经验，并不断更新你的写作技能。** 以前用 OpenClaw，写作风格或排版要求一变，就要不断跟它沟通，手动更新 skill 和记忆。而 Hermes 会自己主动总结和迭代。这就是外界所说的，“Hermes 是一个能与你共同进化的 AI Agent。”

仅凭这一点，对有自动化需求的朋友来说，就值得亲自试一试。其他的对比，帖子已经很多了，这里不再赘述。

本文重点讲 Hermes 的部署与使用，尽量做到步步配图。作为小白，我深知：教程再详细，不动手就永远无法真正掌握，也无法发现并解决问题。关于 Hermes，无论你赞成哪种观点，我都希望你是**自己动手操作过，发自内心的选择！**

具体内容详见飞书文档：https://my.feishu.cn/wiki/Es70wmNCmiJhqpkXonzcLPHqnye?from=from_copylink

如果感兴趣的人多，下一篇将详细讲解如何使用 Hermes 自主完善👸号写作自动化工作流：半小时一篇高质量推文，含封面图及排版发布。

---

### 一、Hermes Agent 是什么？

Hermes Agent 是 Nous Research（即 Hermes 模型系列背后的团队）于 2026 年 2 月发布的开源 AI Agent 框架。

有个细节值得关注：不同于由个人开发者主导的“龙虾”OpenClaw，Hermes 出自一家成熟的模型团队。

![Hermes 界面示意图]

它的核心定位是：“一个能和你共同成长的 AI Agent”（The agent that grows with you）。

简单来说，它既不是简单的聊天机器人壳子，也不是绑定在 IDE 里的编程助手，而是一个常驻在你服务器上、能够从每次任务中学习并自我改进的自主 Agent。

和 OpenClaw 相比，它最大的差异在于自改进学习闭环——做过的任务会被记住，下次做得更好。

具体功能包括：

• 支持通过 Telegram、Discord、Slack 等 15 余种平台控制 AI 干活  
• 拥有 5 层持久记忆，使用越多越懂你  
• 自动创建可复用的“技能”，任务完成后自我优化  
• 支持 200 多种模型，一条命令即可切换  
• 可指挥多个 Agent 并行工作，开展研究、写内容、做数据分析  

可玩性很高，GitHub 上已有 50K 星标，2026 年 3 月曾登上 Trending #11。

### 二、为什么挑选阿里云部署？

Hermes Agent 在 Windows 本地部署兼容性较差。加上 OpenClaw 爆火后，国内各大云厂商都在抢客户，推出优惠活动，云服务器成本较低，而且不用每天开着电脑。

本文以阿里云服务器为例，演示 Hermes Agent 的部署流程，其他云厂商的操作大同小异。

打开阿里云服务器购买页面，目前有活动：新用户购买 2 核 4G 云服务器，199 元一年，原价 714 元一年。

![阿里云活动页面]

我是 OpenClaw 刚出来时买的 2 核 2G 配置，实话实说，2G 内存用起来非常紧张。所以目前阿里云官方活动主要是 2 核 4G 配置。

如果你之前购买过类似的阿里云产品，可以换个手机号注册新的阿里云账号来购买。

需要说明的是，Hermes Agent 没有阿里云一键部署镜像，必须手动部署。不过好处是版本永远是最新的，不用担心像 OpenClaw 那样出现版本滞后。

如果之前部署过 OpenClaw，部署 Hermes 会轻松很多。

成本估算：

• 云服务器：199 元/年（2 核 4G）  
• 阿里云百炼 Coding Plan：40 元/月（续费，无需抢购）；目前新购可能已没有 40 元/月的套餐。  
• 合计：约 679 元/年（首月更便宜）

![价格页面]

### 三、部署前的准备

#### （一）购买云服务器

1. 访问阿里云服务器购买页面：https://www.aliyun.com/activity/ecs/clawdbot?clubBiz=subTask..12513008..10266..
2. 挑选 2 核 4G 配置（199 元/年）。
3. 操作系统选 Ubuntu 22.04 或 24.04，不要选 Windows，兼容性较差。

#### （二）准备阿里云百炼 API Key

Hermes Agent 需要大模型支撑，推荐使用阿里云百炼平台的 Coding Plan。

1. 进入阿里云百炼控制台：https://bailian.console.aliyun.com/
2. 订阅 Coding Plan（40 元/月或 200 元/月）。
3. 创建新的 API Key。
4. 复制 API Key，后面会用到。

为什么推荐 Coding Plan？

• 包含 Qwen3.5、GLM-5、MiniMax M2.5、Kimi K2.5 等国内顶尖旗舰模型  
• 按次计费，成本可控  

#### （三）准备 Telegram Bot Token

如果想用手机 Telegram 控制 Hermes，需要配置 Telegram Bot。

1. 下载 Telegram APP（需要特殊网络环境）。
2. 搜索 BotFather（带蓝标官方认证的账号）。
3. 输入 /start，然后选择 /newbot。
4. 给机器人取名时，如果名字重复，系统会提示重新取名。这个名称就是你在 Telegram 里的机器人名称。下图是我的🛰️👸号写作 AI Agent 的名称。
5. 按提示创建机器人，拿到 token（格式类似 123456:ABC...）。即 BotFather 回复的 “Use this token to access the HTTP API” 后面的一串字符。
6. 妥善保存 token，不要发布到互联网或告诉陌生人。

### 四、正式部署 Hermes Agent

#### （一）远程连接服务器

1. 登录阿里云控制台。
2. 找到你的云服务器实例。
3. 点击 “远程连接”。
4. 选择 “Workbench 一键连接”。

这样你就能在本地电脑远程访问购买的云服务器。

5. 点击 “立即登录”。进入后会看到黑色背景的命令行界面，即终端。

#### （二）切换到 root 用户

进入系统后，先更新 Ubuntu。注意：当前是 admin 角色，不是最高权限，建议先切换为 root。

在终端输入：

sudo -i

提示符从 admin@XXX 变为 root@XXX，即代表切换成功，获得操作系统最高权限。

#### （三）更新系统并安装必要工具

直接复制粘贴以下命令更新 Ubuntu：

apt update && apt upgrade -y

apt install -y curl wget git build-essential python3 python3-pip

系统开始更新。如果弹出 openssh-server 配置文件冲突提示，请选择 “keep the local version currently installed”。

原因：阿里云服务器的 sshd_config 已被阿里云定制（端口、安全设置等）。若选第一项，可能覆盖阿里云自定义配置，严重时会导致 SSH 断开、无法再登录。

操作方法：

1. 用键盘方向键 ↓ 移动到 “keep the local version currently installed”。
2. 按回车（Enter）确认。

安装完成后会出现完成提示，说明系统更新和必要软件安装已结束。

小技巧：阿里云自带 AI 助手（界面里的黄色小灯泡），点击后可查看当前命令的解释，供不熟悉命令行的朋友参考。

#### （四）调整 Swap 分区（2GB 内存必做）

如果你是刚买的 2 核 4G 配置，可以跳过此步。这步主要给之前买 2G 配置的朋友参考。

全选并复制以下命令：

sudo fallocate -l 4G /swapfile

sudo chmod 600 /swapfile

sudo mkswap /swapfile

sudo swapon /swapfile

echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

free -h

通俗理解 Swap：当物理内存不够时，用硬盘临时充当 “备用内存”。虽然速度比内存慢很多，但可以防止系统因内存耗尽而崩溃。

这段命令的意思：

1. 腾出一块 4GB 的空仓库，当备用仓库  
2. 只有 root（管理员）可读写，其他人不能动  
3. 告诉系统：这个文件不是普通文件，而是交换内存  
4. 让系统开始使用这块 4GB 备用内存  
5. 把 Swap 信息写入系统启动配置文件  
6. 检查内存和 Swap 是否已成功增加  

调整完后，输出显示 Swap 增加，即完成。

#### （五）安装 Node.js 22+

Hermes Agent 需要 Node.js 环境。复制以下命令：

curl -fsSL https://deb.nodesource.com/setup_22.x | bash -

apt install -y nodejs

node -v   # 确认版本 >= 22

npm -v

安装完成后，版本应符合要求（Node.js 22.x，npm 10.x）。

#### （六）安装 Hermes Agent

一键安装命令：

curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

安装完成后，验证：

hermes --version

显示版本号即代表安装成功。此时可能提示有新版本可更新，可见 Hermes 更新频繁。

#### （七）初始化配置

执行：

hermes setup

这是交互式配置向导，按提示操作即可。

Hermes 会贴心询问是否需要直接导入 OpenClaw 的配置，包括之前龙虾里的记忆、技能、大模型 API 等。我选择了直接从 OpenClaw 导入。

其他配置步骤：

1. 选择模型提供商：选 “OpenRouter” 或 “阿里云百炼”。我用的是阿里云 Coding Plan。
2. 输入 API Key：粘贴刚才准备的阿里云百炼 API Key。
3. 选择模型：推荐 Qwen3.5 或 GLM-5（Coding Plan 包含）。我用 Qwen3.5，因为它自带图片识别能力，可直接发图片给 Hermes；有些模型（如 GLM-5）本身不具备图片识别能力，需通过 MCP 等工具实现，相对麻烦。
4. 配置消息平台：记得选 y，重新配置 Telegram，否则和 OpenClaw 的 Telegram 共用容易混淆、出问题。
5. 按提示输入 Telegram Bot Token。
6. 如需 Telegram ID，在 Telegram 里搜索 “User Info • Get ID • IDbot”，输入 /start，即可输出 Telegram ID，复制发给 Hermes。
7. 配置工具：建议开启（默认开启）。
8. 浏览器配置：选无头谷歌浏览器。为方便搜索，建议像龙虾一样再加一个 Tavily 搜索。每月免费 1000 次 API 调用，无需绑信用卡，登录官网注册即可创建 API，操作更简单。

Tavily 官网：https://www.tavily.com/

拿到 API 后，不会配置的话可以直接把 key 发给 Hermes 机器人，它能帮你快速搞定。

9. 完成配置。配置完成后会提示启动 Hermes，并给出几个常用命令。

在终端输入 hermes，即进入 Hermes Agent 对话页面。

下面就是对话框，是不是和 OpenClaw 非常像？我要说几乎是一模一样。

#### （八）问题修复——Codex 辅助修复问题

这里有个小插曲。根据实测，导入阿里云大模型时，可能是之前做了 KEY 保护设置，直接导入到 Hermes 失败。用 Hermes 引导配置也失败了。

不过我用了和之前修复龙虾同样的方法，让云服务器上的 Codex 帮我解决，一句话就搞定了。这个核心方法，强烈推荐大家使用。

在云服务器上输入以下命令安装 Codex：

sudo npm install -g @openai/codex

安装后验证：在终端执行 codex --version，若显示版本号，则安装成功。

输入 codex 即可进入 codex cli，有什么问题就在对话框输入后按回车。

目前，ChatGPT 免费账号也有 gpt-5.4 大模型的使用额度，虽然不多，解决小问题绰绰有余，非常方便。

### 五、验证部署是否成功

#### （一）启动对话

在终端输入 hermes。

因为之前导入了 OpenClaw 配置，直接对话，发现它认识你。

如果之前没导入配置，第一次启动会进入对话界面，可以试着问它：你好，你是谁？

如果 Hermes 正常回复，说明部署成功了。

#### （二）测试自主进化功能

Hermes 的核心优势是自主根据对话内容总结生成技能，不断自我进化。可以测试一下。

#### （三）测试技能创建

让 Hermes 创建一个技能：

帮我创建一个技能，每天早上 8 点给我发天气日报

如果它开始创建并配置定时任务，说明技能系统工作正常。

### 六、常用命令速查

| 命令 | 作用 |
| --- | --- |
| hermes | 启动对话 |
| hermes setup | 重新配置 |
| hermes model | 切换模型 |
| hermes skills | 查看技能列表 |
| hermes update | 更新工具 |
| hermes memory | 查看记忆 |
| hermes --help | 查看帮助 |

---

### 七、踩坑记录

坑 1：Hermes 与 OpenClaw 混淆（目前发现最大的坑）

在 Hermes 复制 OpenClaw 已有配置时，一定要说清楚，否则 Hermes 会直接修改你已跑通的 OpenClaw 配置，导致 Hermes 未配置好，原龙虾配置也出问题。

而且发现让 Hermes 去修复，反而越来越乱。

于是按第四章（八）节的方法，请 Codex 来修复。Codex 很快找出了问题所在，也很快解决了问题。

为避免类似问题，建议给 Hermes 增加一个限制，并形成长期记忆。

坑 2：权限不足

问题：运行命令提示 “Permission denied”

原因：没有切换到 root 用户

解决：先执行 sudo -i 切换为 root 用户

坑 3：Swap 不足导致崩溃

问题：运行一段时间后 Hermes 自动退出

原因：2GB 内存不够用，没有配置 Swap

# Hermes Agent 部署避坑与 OpenClaw 选型指南

## 部署踩坑实录：常见报错与对策

**内存不足**
若收到相关提示，请按之前步骤配置 4GB 交换空间（Swap）。

**陷阱四：API Key 配置失效**
【现象】界面提示"Invalid API Key"。
【成因】密钥复制存在遗漏，或已订阅的 Coding Plan 尚未生效。
【应对】
1. 重新完整复制 API Key。
2. 确认 Coding Plan 订阅状态。
3. 登录阿里云百炼控制台，核查 API Key 是否正常。

**陷阱五：Telegram Bot 连不上**
【现象】Telegram 机器人迟迟收不到消息。
【成因】Bot Token 配置错误，或服务器网络出现问题。
【应对】
1. 再次从 BotFather 获取 Token。
2. 排查服务器网络设置。
3. 如暂不需要 Telegram 功能，可先跳过配置，改用命令行（CLI）模式运行。

---

八、Hermes Agent 与 OpenClaw：如何抉择

不少读者会问：Hermes Agent 和 OpenClaw 应该选哪个？下面是核心维度的对比：

| 维度 | Hermes Agent | OpenClaw |
|------|-------------|----------|
| 许可证 | MIT 开源 | MIT 开源 |
| GitHub 星标 | 约 4.5 万 | 34.6 万 |
| 记忆机制 | 五层持久记忆，支持技能自我优化 | 基于会话的文件式记忆 |
| 模型覆盖 | 200 余种（OpenRouter + 直连） | 主流模型，兼容 OpenRouter |
| 自进化能力 | 可自动创建并优化技能 | 技能固定，无自进化 |
| 部署成本 | 基本一致 | 基本一致 |
| 漏洞记录 | 无 CVE 披露 | 2026 年 3 月披露 9 个 CVE |
| 贡献者规模 | 250 余位 | 1200 余位 |
| 平台适配 | 15 余种（含 Signal） | 50 余种 |

社区有一个比较形象的说法："OpenClaw 偏向入门基础工作，Hermes 更像资深工程师"。

**我的建议：**
- 若你期待 AI 助手能学习成长、积累经验，选 Hermes；
- 若你需要多平台覆盖、开箱即用，选 OpenClaw；
- 注意：Claude 官方订阅用户目前不可在 OpenClaw 中使用，若你是 Claude 官方订阅者，暂时可选 Hermes；
- 成年人不必非此即彼：两者都部署，分工协作，各司其职。

---

九、结语：工具共存，实践为王

形象地说，Hermes 就像"懂得积累经验的老员工"，OpenClaw 则是"无所不能的全能选手"；两者可以共存，很多用户选择同时运行。

以上就是关于 Hermes Agent 部署与基础使用的分享。即便教程再详尽，不亲手实践也难以真正解决问题。

若反响热烈，下一篇将详细拆解如何使用 Hermes 构建👸号写作自动化工作流。

**相关链接：**
- Hermes Agent GitHub：https://github.com/NousResearch/hermes-agent
- 官方文档：https://hermes-agent.nousresearch.com/docs/
- 官网：https://hermes-agent.nousresearch.com/
- Nous Research：https://nousresearch.com/
- 阿里云百炼：https://bailian.console.aliyun.com/