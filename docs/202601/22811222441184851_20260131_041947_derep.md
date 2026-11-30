# 零代码文科生也能快速上手！Claude Code 与 Skills 实操指南

很多人跟风装了 clawdbot，但对普通人来说，其实没必要。相比之下，Claude Code 里的 Skills 才更值得你花时间钻研。

我是 sky 陈天，新手爸爸，平时做 AI 企业培训讲师、AI 营销顾问，也是 AI 赚钱行动家，曾担任 AI 赚钱企业培训行动营前总教练。这篇文章专门写给完全不懂代码的新手。如果你听说过 Claude Code 很厉害，却不知道它到底能干什么、该怎么用，这篇大约 1.2 万字的长文就是为你准备的，建议收藏！

📋 目录概览

担心文章太长抓不住重点？本指南会带你从零起步，走完整个实操流程，你可以根据需要，直接跳到感兴趣的板块：

第一部分：概念入门（第 1-3 章）
用大白话解释 Claude Code、Skills 和 MCP 分别是什么。

第二部分：安装配置（第 4-5 章）
手把手教你安装软件、配置 API Key，解决最大的拦路虎。

第三部分：实战应用（第 7-8 章）
教你上手 Skills，并推荐几款体验更好的可视化工具。

这应该是全网最适合零基础小白的教程，附带跳转链接：

---

💬 写作初衷

我每天都在用 Claude Code 处理工作，常见的场景包括：

- 调用浏览器录屏，直接制作教程
- 整理文件、管理启动项
- 为霸王茶姬制作 AI 课程的逐字稿和 PPT 内容
- 撰写 OKR，并据此规划每日任务与复盘

在我看来，Claude Code 简直是个无所不能的智能助手。过去很多想法，靠 Skills 都能快速落地。

不过我也发现一个问题：尽管我经常分享 Claude Code 的用法和 Skills，仍然有很多人没能上手，甚至我社群里不少朋友都搞不明白到底怎么操作。

所以我想专门为非程序员的小白写一份详细的入门教程。

我自己也不是程序员，毕业后当过产品经理，后来转运营，从没写过代码。我是从完全不懂的小白一步步摸索，最终安装好 Claude Code。起初我也看不懂命令行窗口，不明白黑底输入框里敲东西怎么就能出结果，所以非常理解普通人的感受。

很多人反馈，程序员写的教程他们看不懂，我深有体会，因为这些坑我都亲自踩过。

因此，这篇文章就是专门为文科生准备的、能看懂的入门指南。

（如果你已经了解 Claude Code、Skills、MCP 的基本概念，可以直接跳到第四部分，开始安装和配置。）

---

## 一、Claude Code 是什么？

先聊聊 Claude Code 到底是什么。

你可以把它看作一个非常强大的 AI 智能体。它能读取你电脑里的所有资料，并调用电脑上的各种工具去完成不同的任务。比如把表格拆得更细、根据本地文件整理文件夹、调用工具剪视频、搜索信息、生成配图等。

下达任务后，它能自主执行，最后把生成的文件交给你。

所以千万别被“Claude Code”这个名字误导，它不只是写代码的工具，实际上能处理大量工作。我自己很少用它写代码，主要是用来处理各种文档。

它和 ChatGPT 有什么不同呢？

跟 ChatGPT、DeepSeek 相比，它有个很大的优势：

以前你和 ChatGPT 大多是聊天，它其实没法帮你干活，而且你还得频繁手动上传各种文件资料。

Claude Code 很厉害的地方在于，它能自主处理文件。

有一次我让 AI 帮我做优先级规划，它直接在我的电脑里找到了 OKR，并据此给出了建议。那一刻我真的很震惊。

体验过这种感觉之后，你可能就不想再用网页版 DeepSeek 了，因为网页版需要你不断补充上下文，每次开对话都像面对一个“失忆症患者”。

网页版 ChatGPT 也很难真正帮你干活，虽然能在一分钟内给出答案，但没法真正执行任务。

总结一下：你可以把 Claude Code 理解成一个能干活的实习助理——能规划整个任务，能调用你电脑里的各种文件，能做 PPT、Word、Excel 等资料，非常强大。

## 二、理解 Skills：相当于给 AI 制定的 SOP

再来说说 Skills。

Skills 其实就是工作里的标准操作流程（SOP）。

比如发布一篇文章，我的步骤是：定选题、搜集资料、做大纲、写初稿、找人审稿、做配图、发布。这就是我的工作流。

没有 Skills 之前，我可能会创建好几个 AI 智能体：

一个专门做选题
一个专门写大纲和文案
一个专门做配图

问题出在哪里？我得把上下文从 A 智能体复制到 B，再把 B 的结果复制到 C。

有人会说，这不就是工作流吗？比如以前的扣子、Dify 或 n8n。没错，我以前也常用这些工具。

但用多了之后你会发现：

门槛很高，拖拖拽拽也很费时间；
不够智能，运行起来没那么聪明，一遇到小问题就容易报错；
像流水线工人，你得自己把整个流水线串起来，没有你不行。而且流水线上的工人都是“初中生”，没问题时还好，一旦出问题就懵了，没法继续工作。

Skills 有什么好处？

第一，灵活度高：Skills 固定了一个大流程，同时还能在这个过程中灵活调用各种资料。
第二，智能度高：如果 AI 遇到问题，它能像资深专家一样自己调试。比如某个环节出错，它可能会换个方式去解决，所以非常智能。

所以我现在的看法是：已经不想搭 Dify 或 n8n 的节点工作流了，连来连去很费劲，而且效果也不那么好。

一句话总结

Skills 本质上是给 AI 的操作 SOP，或者说是我们为 AI 搭的流水线。

为了防止 AI 每次任务都自主行动导致质量不高，我们规定好一个最佳标准化流程，告诉它每一步怎么做，用什么工具，参考哪些标准文档。

Skills 的目录结构

明白为什么要有 Skills，再看 Skill 的目录结构就清楚了。

一个完整的 Skill 文件夹里，通常包含这些内容：

📄 skill.md 是核心文件，必须得有。它就像整个 Skill 的“灵魂”，告诉 AI 该如何干活。里面会写清楚：

这个 Skill 是干什么的
具体的工作流程是什么
每一步要怎么操作

你可以把它理解成给 AI 的操作手册。比如一个“写文章的 Skill”，skill.md 里可能会写：第一步确认选题，第二步搜集资料，第三步写大纲……

📄 README.md 是说明书，给人看的，不是给 AI 看的。它会告诉你：

这个 Skill 是做什么用的
怎么安装和使用
有什么注意事项

就像买新家电时包装盒里的说明书，README.md 就是这个说明书。

📁 reference/ 文件夹是知识库。这里面放的是 AI 可以参考的资料。比如：

你的写作风格样本
常用模板
一些标准文档

继续用“写文章的 Skill”举例，你可以在这里放几篇之前写得不错的文章，让 AI 学习你的风格。

📁 examples/ 文件夹是案例库。这里放的是一些示例，告诉 AI“好的输出应该长什么样”。

比如你想让 AI 帮你写周报，可以在这里放几份之前写得好的周报，AI 就知道你想要什么格式、什么风格了。

📁 scripts/ 文件夹是工具箱。这里放的是一些脚本，可以让 AI 调用来完成特定任务。

比如一个自动发布文章的脚本、一个批量处理图片的脚本。你可以把它理解成给 AI 准备的工具箱，里面放着各种趁手的工具。

📄 .clinerules 是配置文件，属于高级设置，比如告诉 AI 执行这个 Skill 时要遵守哪些规则、有哪些限制。一般小白用不太到，先知道有这么个东西就行。

💡 小提示：不用担心记不住！

看到这里可能觉得内容有点多，别慌！你不需要一开始就全部理解。

实际上，很多 Skill 只需要一个 skill.md 文件就能运行，其他的都是可选的。等你用熟了，自然就知道什么时候需要加什么文件了。

就像学开车一样，你不需要先把发动机原理搞清楚才能上路，先会踩油门刹车就行，其他的慢慢来。

## 三、搞清楚 MCP：与 Skills 的互补关系

很多人又会问：MCP 又是什么？它跟 Skills 的关系是什么？

MCP 本质上就是一个 AI 的 USB 接口，解决的是 AI 使用工具的问题；Skills 解决的是流程问题。

在一个大的流程下，可以让 AI 去调用一些 MCP 工具去执行。所以它们俩的区别是互为补充，不冲突的。

## 四、安装 Claude Code：新手保姆级步骤

知道了 Claude Code 和 Skills 很厉害，接下来就是怎么用。

怎么用这个问题，我发现是大家都头疼的，因为最大的卡点不是怎么用，核心是怎么把这个环境、怎么把这个软件安装上去。这是很多人不懂的。

别担心，我会一步一步带你走完整个过程。遇到问题很正常，我自己当初也折腾了好久。

首先，claude code 需要🪜，这块只能大家自行搞定了。

💡 首先强调一下，大家可以通过 AI 来指导自己安装！遇到问题怎么办？（先看这里！）

如果你在安装或配置过程中遇到任何问题，不要慌！你可以把错误信息复制下来，用下面这个“万能提示词”发给任何一个 AI（ChatGPT、Claude、DeepSeek 都可以），让它来指导你：

我是一个完全不懂编程的小白，我在【安装 Claude Code / 配置 API Key】的过程中遇到了这个错误：【把错误信息粘贴在这里】。我用的是 [Mac/Windows] 电脑。请用最简单的语言告诉我怎么解决，每一步要做什么。

记住：遇到红色报错不要怕，复制错误信息问 AI 就行！

### 步骤一：了解命令行窗口

在开始之前，我先解释一下“终端”是什么。

你可以把终端理解成电脑的“对话框”。平时我们用鼠标点来点去操作电脑，但其实还有另一种方式——直接用文字命令告诉电脑要做什么。终端就是输入这些命令的地方。

它看起来是一个黑乎乎（或者白色）的窗口，里面可以打字。你输入一行命令，按回车，电脑就会执行。

为什么 Claude Code 要用终端？ 因为 AI 更喜欢这种方式，它可以直接读取你电脑里的文件，执行各种操作，比图形界面高效得多。

### 步骤二：打开命令行窗口

Mac 电脑用户

按下键盘上的 Command + 空格（Command 键上有个 ⌘ 符号）

会弹出一个搜索框（叫 Spotlight）

输入“终端”或“Terminal”

点击出现的“终端”应用

你会看到一个窗口打开，里面有一行字，最后有个闪烁的光标——这就是终端了！

Windows 电脑用户

按下键盘上的 Win + R（Win 键就是那个有 Windows 图标的键）

会弹出一个“运行”对话框

输入 cmd，然后按回车

你会看到一个黑色窗口打开——这就是命令提示符（Windows 的终端）

或者另一种方式：

点击屏幕左下角的搜索图标

输入“命令提示符”或“PowerShell”

点击打开

### 步骤三：安装 Node.js（必须先装这个）

Claude Code 需要一个叫 Node.js 的软件才能运行。你可以把它理解成 Claude Code 的“运行环境”，就像手机 App 需要安装在手机系统上一样。

方法一：命令行安装（推荐，更快更简单）

命令行安装的好处是：复制粘贴一行命令就搞定，不用去网站下载、双击安装包、点下一步。

brew --version

Mac 用户

Mac 上有一个叫 Homebrew 的工具，你可以把它理解成命令行版的应用商店——用一行命令就能安装各种软件。

第一步：检查有没有 Homebrew

在终端里输入：

brew --version

输入完毕后记得按回车键

如果显示版本号（比如 Homebrew 4.x.x），说明已经有了，直接跳到第二步

如果显示“command not found”，说明没有，需要先安装 Homebrew

安装 Homebrew（如果没有的话）：

在终端里复制粘贴这一整行命令，然后按回车：

/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

安装过程中可能会让你输入电脑密码（输入时屏幕上不会显示任何字符，这是正常的），输完按回车就行。等几分钟，安装完成。

第二步：用 Homebrew 安装 Node.js

在终端里输入：

brew install node

等它跑完就行了，可能需要 1-2 分钟。

Windows 用户

Windows 用户推荐直接从官网下载安装包，这是最简单稳定的方式。

推荐方法：官网下载安装（最稳定）

访问 Node.js 官网：https://nodejs.org/

下载 LTS 版本：

点击左边绿色的 “LTS” 按钮（推荐版本，更稳定）

会自动下载 Windows 安装包（.msi 文件）

运行安装程序：

双击下载的 .msi 文件

一路点击“下一步”（Next）

重要：确保勾选 “Add to PATH” 选项（默认已勾选）

使用默认安装路径即可

等待安装完成：

整个过程大约 1-2 分钟

完成后点击“完成”（Finish）

验证是否安装成功

不管用哪种方式安装，装完之后都要验证一下。

关闭之前打开的终端，重新打开一个新的终端（这一步很重要！），然后输入：

node --version

按回车。如果你看到类似 v20.10.0 这样的版本号，说明安装成功了！

如果显示“不是内部或外部命令”之类的错误，说明没装好，换一种方式重新安装试试。

Windows 用户额外步骤：安装 Git（mac 电脑可以跳过）

💡 为什么 Windows 用户需要多这一步？

因为我们稍后用来安装 Claude Code 的命令 (npm)，在下载某些复杂的软件包时，需要一个叫做 Git 的工具来帮忙。如果没有安装 Git，Windows 用户在安装过程中很可能会报错。

安装 Git 非常简单：

下载安装包：访问 Git 官网下载页面 https://git-scm.com/download/win，网站会自动为你下载合适的安装程序（一个 .exe 文件）。

运行安装程序：双击下载好的文件。

一路 Next：安装过程中会弹出很多窗口和选项，别担心，你不需要理解它们。直接一路点击“Next”使用默认设置即可。默认设置已经包含了我们所需要的一切（比如自动将 Git 添加到系统路径 PATH）。

验证 Git 是否安装成功：

安装完成后，我们来验证一下。

重新打开终端：关闭所有已打开的终端窗口，然后重新打开一个新的（这步非常重要！）。

在新的终端里输入以下命令，然后按回车：

git --version

如果你看到类似 git version 2.45.1.windows.1 这样的版本号，就说明 Git 也安装成功了！

现在，你的 Windows 电脑已经准备就绪，可以进入下一步了。

### 步骤四：安装 Claude Code

现在我们来安装 Claude Code 本体。

官方安装地址： https://docs.anthropic.com/en/docs/claude-code

在终端里输入以下命令，然后按回车：

（此处原素材截断，具体安装命令请参考上述官方文档，或继续阅读后续章节）

npm install -g @anthropic-ai/claude-code --registry=https://registry.npmmirror.com

运行后，终端会疯狂滚动安装日志，别担心，这是正常的，说明软件正在下载并完成安装。请耐心等待，一般要花 1 到 3 分钟。

怎么知道装好了？

当终端不再输出内容，命令行重新出现可输入的光标时，安装就完成了。此时可以尝试输入：

Oh2TbtWKfo5ODBxPAVjcQlZZnyc.png

claude --version

如果终端显示出版本号，恭喜你，安装成功了！🎉

如果遇到问题，直接截图发给 AI 询问即可。如果你已经走到这里，说明大部分基础工作已完成，继续加油，胜利近在眼前！

五、API Key 配置全攻略

装好 Claude Code 后，还得去配置一个 API Key。

API Key 可以类比为一把专属钥匙，也可以看作一张会员卡。

为什么一定需要它？
Claude Code 本质上只是一个外壳，实际执行任务的是云端的人工智能模型。每次下达指令，都会消耗一定算力，API Key 用于身份验证和费用结算。

为何推荐国内用户用智谱 AI？
- 在国内访问更稳定，不需要额外网络环境就能直接使用
- 价格更实惠，比官方 Claude API 低不少
- 支持支付宝和🛰️充值
- 新用户注册后有免费体验额度

第一步：获取智谱 AI 的 API Key

注册账号
访问智谱 AI 开放平台：https://open.bigmodel.cn/
点击右上角“注册/登录”，用手机号注册一个账号。

实名认证（必须）
登录后，按照提示完成实名认证。这是国内 AI 服务的要求，不认证无法使用。

购买套餐（强烈推荐年度套餐）
LVx7bPumPo0xCMx6iXScV973n4G.png

智谱 AI 专门为 Claude Code 用户推出了 GLM Coding Plan 套餐，比按量付费划算很多。

💡 推荐方案：GLM Coding Pro 连续包年套餐

原价：¥480/年

折扣价：¥192/年

包含内容：Claude Pro 套餐的 3 倍用量

适合人群：日常使用 Claude Code 处理文档、整理资料、写作等工作的用户

购买链接：https://www.bigmodel.cn/glm-coding?ic=IQKEJG5NOT

如果你只是想先试试水，也可以选择按量付费，充值 10-20 元体验一下。但如果打算长期使用，年度套餐性价比最高。而且最近 glm 用量不足，还限购了，估计后边还是会涨价的，能买到就是赚到。

2026年 2 月 14 号更新，GLM 涨价且限购了，基本上都抢不到，很尴尬。。。

建议大家可以买 minimax2.5 来配置，先买一个29 的Starter套餐试试自己的用量。

🎁 MiniMax 跨年福利来袭！邀好友享 Coding Plan 双重好礼，助力开发体验！

好友立享 9折 专属优惠 + Builder 权益，你赢返利 + 社区特权！

👉 立即参与：https://platform.minimaxi.com/subscribe/coding-plan?code=DWrHQBlnXg&source=link

购买完毕之后可以按照官方的教程配置 API都差不多：https://platform.minimaxi.com/docs/coding-plan/claude-code

创建 API Key

在控制台找到“API 管理”或“API Key”

TbTrbDQCLoS8aVxjobJc0uUHnFd.png

点击“创建新的 API Key”

UHw7bCm07okJ3txX3z9cPuzPnPf.png

给这个 Key 起个名字（比如“Claude Code 专用”）

点击创建

重要：立即复制这个 API Key 并保存好

Zb1KbToN8oQfv9xpILDchhuNnwe.png

第二步：配置 Claude Code

现在我们要告诉 Claude Code 使用智谱 AI 的服务。

智谱 AI 提供了三种配置方式，我们强烈推荐使用方法一（自动化助手），最简单快捷。如果方法一不行，再尝试方法二和方法三。

方法一：使用智谱自动化助手（强烈推荐，最简单）

智谱 AI 官方提供了一个叫 Coding Tool Helper 的自动化工具，可以一键帮你完成配置，非常适合小白。

操作步骤：

在终端里输入以下命令，按回车（复制粘贴即可）：

npx @z_ai/coding-helper

FQt6bUxKSoAnwexDZO6cpXpsn7u.png

按照界面提示操作：

工具会自动检测你的系统，一般输入 Y，再按回车，或者直接按回车都可以

引导你选择编码套餐

自动配置 API Key，记得把刚才弄好的 API 输入进去

自动安装 MCP 服务器等（强烈建议安装他推荐的 MCP）

WSwFbOSebojXqGx3dPIcFFRanec.png

完成！ 整个过程大约 1-2 分钟，全程图形化界面，非常友好。

详细说明文档：https://docs.bigmodel.cn/cn/guide/develop/claude

如果上面的自动化助手运行不了（比如网络问题、权限问题），可以尝试下面的手动配置方法。

方法二：手动修改配置文件（备选方案）

如果自动化助手无法使用，可以手动修改配置文件。需要修改两个文件：settings.json 和 .claude.json。

第一步：修改 settings.json 文件

文件位置：

Mac/Linux：~/.claude/settings.json

Windows：C:\Users\你的用户名\.claude\settings.json

怎么打开这个文件？

Mac 用户：

在终端里输入：

open ~/.claude/settings.json

如果提示文件不存在，先运行一次 claude 命令，Claude Code 会自动创建这个文件。

Windows 用户：

在文件资源管理器的地址栏输入：

%USERPROFILE%\.claude

然后找到 settings.json 文件，用记事本打开。

修改文件内容：

在文件中添加或修改 env 字段（注意：把下面的 your_zhipu_api_key 替换成你刚才复制的 API Key）：

{

  "env": {

    "ANTHROPIC_AUTH_TOKEN": "your_zhipu_api_key",

    "ANTHROPIC_BASE_URL": "https://open.bigmodel.cn/api/anthropic",

    "API_TIMEOUT_MS": "3000000",

    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": 1

  }

}

参数说明：

ANTHROPIC_AUTH_TOKEN：你的智谱 AI 的 API Key（必填）

ANTHROPIC_BASE_URL：智谱 AI 的接口地址（必填，照抄就行）

API_TIMEOUT_MS：超时时间设置，防止长任务被中断

CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC：禁用非必要流量

保存文件，然后关闭。

第二步：修改 .claude.json 文件

文件位置：

Mac/Linux：~/.claude.json（注意：这个文件在用户目录下，不在 .claude 文件夹里）

Windows：C:\Users\你的用户名\.claude.json

怎么打开这个文件？

Mac 用户：

在终端里输入：

open ~/.claude.json

如果文件不存在，可以手动创建一个。

Windows 用户：

在文件资源管理器的地址栏输入：

%USERPROFILE%

然后在这个目录下创建或编辑 .claude.json 文件。

修改文件内容：

在文件中添加以下内容：

{

  "hasCompletedOnboarding": true

}

这个参数的作用是跳过首次启动的引导流程，让 Claude Code 直接使用智谱 AI 的配置。

保存文件，然后关闭。

💡 重要提示：

确保两个 JSON 文件的格式正确（注意逗号、引号、括号）

如果不确定格式是否正确，可以用在线 JSON 校验工具检查

修改完成后，必须重新打开终端才能生效

方法三：使用环境变量配置（高级用户）

如果你熟悉终端操作，也可以通过设置环境变量的方式配置。

Mac/Linux 用户：

在终端输入：

export ANTHROPIC_API_KEY="your-zhipu-api-key-here"

export ANTHROPIC_BASE_URL="https://open.bigmodel.cn/api/paas/v4"

要让配置永久生效，可以把上面两行命令添加到 ~/.zshrc 或 ~/.bash_profile 文件中。

Windows 用户：

右键点击“此电脑”，选择“属性”

点击“高级系统设置”

点击“环境变量”

在“用户变量”中添加：

变量名：ANTHROPIC_API_KEY，变量值：你的 API Key

变量名：ANTHROPIC_BASE_URL，变量值：https://open.bigmodel.cn/api/paas/v4

第三步：测试是否配置成功

配置完成后，我们来测试一下。

重新打开一个终端（这一步很重要，确保配置生效）

在终端里输入：

claude

RuRQboxXPoIjOqxvXBHc2ye9nwc.png

第一次运行时，可能会提示 “Do you want to use this API key”，选择 Yes

然后会提示你是否信任 Claude Code 访问当前文件夹，选择 Trust（信任）

现在你可以试着问它一个问题，比如：

请帮我看一下当前目录下有哪些文件

或者：

你好，请做一个自我介绍

如果它能正常回答，恭喜你！你已经成功入门了！🎉

TdvAb94hjo9pMhxdGAlcBKRanbe.png

七、Skills 的使用和配置

接下来我们讲 Skills 的使用和配置。

大家不要把 Skills 想成一件非常困难的事情，因为现在 Skills 的创建本身也可以让 AI 来帮我们做。

方法一：用 Skill Creator 创建

可以去安装一个别人做好的 Skill，叫“Skill Creator”，它可以一步步引导你去创建一个 Skill。

发给 AI 的内容是

“请帮我安装这个 Skills：https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md”

，它就会一步步告诉你如何下载和安装，过程可能会问你 yes or no，你就按 yes 回车就好了。

Jt9hbIoZ6oXk7oxsBIncwJ78nMd.png

方法二：安装现成的 Skills

现在市面上有很多好用的 Skills，你也可以直接用。怎么用呢？

XIZibNbhqoI7Dvxbqu4cwd6Pnre.png

方法也是一样的，你可以去这个市场搜索你觉得比较好的 skills，https://skillsmp.com/.

RhMwbR8WVo4PzgxxUoKccEJqn1d.png

看到哪个比较好的，然后复制一下右边这个命令，发给一个新的终端按回车就行。

PvpYb49M1oTTUWxLBiSc0Z6Qnyc.png

安装完毕后，你重新打开 claude code 就能使用了。

怎么调用 Skills？

如果你安装完了之后，怎么去使用它呢？也很简单：

请使用 【某个 Skill 的名字】 来执行 【什么任务】

https://cdn.gooo.ai/web-images/446ad2a45e496ef611ca7655962f74ded0863298f7dfbaaf97f4f5e2b6109157

就可以了。

比如上边这个就是我用 skills-creater 来创建一个 skills，他就会引导我继续输入创建 skills。

YBFVbovA4ox3ioxFyNRcQ202n2c.png

去哪里找好的 Skills？

除了自己创建，我们也可以从社区里寻找现成的优秀 Skills。这里推荐几个地方：

官方起点：Anthropic 官方仓库。所有 Skills 的“源头”，适合学习和修改。

精选合集（强烈推荐）：awesome-claude-skills。目前最全的 Skills 精选列表，分类清晰，更新频繁。

中文社区：Claude 中文社区。有许多中文教程和可以直接下载使用的 Skills。

技能市场：Skills Marketplace。一个可以搜索和发现新 Skills 的网站。

但是，我推荐大家不要去安装各种各样的 Skills。

我觉得应该根据自己的需求，先把几个真正能对你发挥作用的 Skills 装上。别人的都是别人的，也不一定好，也不一定适合你。最重要的还是你自己的任务，然后你根据任务去调用合适的 Skills。

八、可视化界面推荐

Mvpfb9LaQovQcMxJAflcYSLNnbe.png

因为很多人对命令行这个概念确实会有点难受，因为你看不到改了什么文件，最好是能有一个可视化的界面，帮助我们直观地看到文件到底改了什么。所以推荐大家可以在代码编辑器里打开 claude code。

推荐使用代码编辑器

推荐大家去下载一个：

TREA:https://www.trae.ai/

Cursor

VS Code

或者其他的代码编辑器都可以

下载安装完成之后，它本身是一个代码编辑器。

怎么操作？

在代码编辑器的最上方会有一个“终端”（Terminal）

SZ54bltJgoAWTtxZ6IOc7k0enFe.png

点击打开它，这实际上是在编辑器中打开了一个终端

在这个终端里输入 claude 命令来启动

E2ngbSnl8othbUxKLsXcXBWgnab.png

启动完成后，你会发现它已经帮你在这个环境中安装并可以使用 Claude 了。接下来，你就可以可视化地看到它具体修改了哪些内容。

这就是两者搭配使用的过程。只要设置到这一步，基本上就完成了小白的入门，接下来就可以愉快地使用 claude code 了！

总结

这篇文章我们讲了：

Claude Code 是什么：一个能干活的 AI 智能体，不只是写代码

Skills 是什么：给 AI 的操作 SOP，让它按照标准化流程执行任务

MCP 是什么：工具接口，和 Skills 互为补充

怎么安装 Claude Code：通过终端安装，遇到问题让 AI 指导

怎么设置 API Key：购买积分制 API，按照指南配置

怎么使用 Skills：安装现成的或用 Skill Creator 创建

可视化界面：推荐用 Cursor 或 VS Code 搭配使用

接下来还有一些更进阶的内容，比如怎么自动切换 API，如何使用 claude 原生的 API，skills 的管理、如何使用 obsidian+claude code、我们后边的文章再跟大家分享。

如果觉得有启发，希望大家多多支持，点赞、收藏并转发给有需要的朋友。我们将继续从小白和初学者的视角，来分享到底怎么使用它。