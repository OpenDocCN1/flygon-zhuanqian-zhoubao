# Claude Code 零基础安装与配置全攻略

先确认 Git 已经就绪。请先把当前所有终端窗口全部关闭，再新建一个终端窗口——这一环节务必执行，不可跳过。

在新开的终端中，敲入下面这条指令并回车：
[PRE0]

屏幕若出现类似 `git version 2.45.1.windows.1` 的版本信息，就代表 Git 已经安装完毕，环境正常。

好了，Windows 环境已就绪，我们可以继续下一阶段。

---

### 步骤四：部署 Claude Code 主程序

接下来安装 Claude Code 的核心程序。

官方文档地址：[https://docs.anthropic.com/en/docs/claude-code](https://docs.anthropic.com/en/docs/claude-code)

在终端中运行以下命令，然后回车：
[PRE1]

执行过程中，终端会疯狂滚动大量文字，请不要慌，这是正在下载并安装，通常需要 1~3 分钟，耐心等待即可。

怎样才算安装成功？当终端停止滚动，重新出现可输入命令的光标，就代表完成了。此时你可以试着输入：
[PRE2]
[PRE3]

只要看到版本号回显，就说明安装成功！🎉

如果遇到任何报错，可以截图发给 AI 寻求帮助。走到这一步，你已经完成了大部分准备工作，再坚持一下，胜利就在眼前！

---

## 第五章：API Key 怎么设置？（超详细版）

Claude Code 装好以后，还差最后一块拼图——API Key 的配置。

### API Key 是什么？
可以把 API Key 想象成一把电子钥匙，或者一张会员卡。

### 为什么非得配 API Key？
- Claude Code 本身只是个“外壳”
- 真正执行任务的是云端 AI 模型
- 每次调用都会消耗一定的算力资源
- API Key 用于身份验证和费用计算

### 为什么首选智谱 AI？
如果你身在国内，用智谱 AI 有这些好处：
1. 访问稳定，无需额外网络工具，开箱即用
2. 价格亲民，比官方 Claude API 便宜不少
3. 支持支付宝、微信充值
4. 新用户注册有免费体验额度

---

### 第一步：拿到智谱 AI 的 API Key

#### 注册智谱 AI 账户
访问智谱 AI 开放平台：https://open.bigmodel.cn/
点击右上角的“注册/登录”，用手机号注册账号。

#### 完成实名认证（必做）
登录后按提示完成实名认证。这是国内 AI 服务的强制要求，未认证无法正常使用。

#### 选购套餐（力荐年度方案）
[PRE4]

智谱 AI 专门为 Claude Code 用户推出了 GLM Coding Plan 套餐，比按量付费划算得多。

💡 推荐方案：GLM Coding Pro 年度连续包年
- 原价：¥480/年
- 折后价：¥192/年
- 包含内容：相当于 Claude Pro 套餐的 3 倍用量
- 适用人群：日常用 Claude Code 处理文档、整理资料、写作的用户

购买链接：[https://www.bigmodel.cn/glm-coding?ic=IQKEJG5NOT](https://www.bigmodel.cn/glm-coding?ic=IQKEJG5NOT)

如果你只是想先试试，也可以选按量付费，充值 10~20 元体验。但打算长期用的话，年度套餐性价比最高。另外，最近 GLM 额度紧张还限购了，之后可能还会涨价，能买到就算赚到。

> 2026年 2 月 14 号更新：GLM 已涨价且限购，基本抢不到，比较尴尬。
>
> 建议改为购买 minimax2.5 配置，先买一个 29 元的 Starter 套餐试试用量。
>
> 🎁 MiniMax 跨年福利来袭！邀请好友享受 Coding Plan 双重好礼，提升开发体验！
> 好友享 9 折专属优惠 + Builder 权益，你获返利 + 社区特权！
> 👉 立即参与：https://platform.minimaxi.com/subscribe/coding-plan?code=DWrHQBlnXg&source=link
>
> 买完后，可以参考官方教程配置 API，步骤大同小异：https://platform.minimaxi.com/docs/coding-plan/claude-code

#### 生成 API Key
1. 在控制台找到“API 管理”或“API Key”
[PRE5]
1. 点击“创建新的 API Key”
[PRE6]
1. 为这个 Key 命名（例如“Claude Code 专用”）
1. 点击创建
1. 重要：立即复制 API Key 并妥善保存
[PRE7]

---

### 第二步：把 Claude Code 指向智谱 AI

现在需要告诉 Claude Code 使用智谱 AI 的服务。

智谱 AI 提供三种配置方式，我们强烈建议先试方法一（自动化助手），最简单快捷。如果不行，再换方法二或方法三。

#### 方案一：借助智谱自动化助手（首选，最省心）
智谱 AI 官方提供了一个叫 Coding Tool Helper 的自动化工具，可以一键完成配置，特别适合新手。

操作步骤：
1. 在终端里输入以下命令，按回车（直接复制粘贴即可）：
[PRE8]
[PRE9]

1. 按照界面提示操作：
- 工具会自动检测系统，一般输入 Y 并回车，或直接回车即可
- 引导你选择编码套餐
- 自动配置 API Key，记得把刚才复制的 API 输入进去
- 自动安装 MCP 服务器等（强烈建议安装它推荐的 MCP）
[PRE10]

1. 全部完成！整个过程大约 1~2 分钟，全程图形化界面，非常友好。

详细文档：[https://docs.bigmodel.cn/cn/guide/develop/claude](https://docs.bigmodel.cn/cn/guide/develop/claude)

如果自动化助手跑不通（比如网络或权限问题），可以试下面的手动配置。

---

#### 方案二：手动修改配置文件（备选）
自动化助手无法使用时，可以手动改配置文件。需要修改两个文件：settings.json 和 .claude.json。

**第一步：改 settings.json**

文件位置：
- Mac/Linux：~/.claude/settings.json
- Windows：C:\Users\你的用户名\.claude\settings.json

怎么打开？
- Mac 用户：在终端输入：
[PRE11]
如果提示文件不存在，先运行一次 claude 命令，Claude Code 会自动创建。

- Windows 用户：在文件资源管理器地址栏输入：
[PRE12]
然后找到 settings.json，用记事本打开。

**修改内容：**
在文件中添加或修改 env 字段（**注意：把下面的 your_zhipu_api_key 换成你刚才复制的 API Key）：
[PRE13]

参数说明：
- ANTHROPIC_AUTH_TOKEN：你的智谱 AI API Key（必填）
- ANTHROPIC_BASE_URL：智谱 AI 接口地址（必填，直接复制）
- API_TIMEOUT_MS：超时时间，防止长任务中断
- CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC：禁用非必要流量

保存并关闭文件。

**第二步：改 .claude.json**

文件位置：
- Mac/Linux：~/.claude.json（注意：在用户目录下，不在 .claude 文件夹里）
- Windows：C:\Users\你的用户名\.claude.json

怎么打开？
- Mac 用户：在终端输入：
[PRE14]
如果文件不存在，可以手动新建一个。

- Windows 用户：在文件资源管理器地址栏输入：
[PRE15]
然后在此目录下新建或编辑 .claude.json 文件。

**修改内容：**
在文件中添加以下内容：
[PRE16]

这个参数的作用是跳过首次启动引导，让 Claude Code 直接使用智谱 AI 配置。

保存并关闭文件。

💡 重要提示：
- 确保两个 JSON 文件格式正确（逗号、引号、括号别写错）
- 不确定格式时，可用在线 JSON 校验工具检查
- 修改完后必须重新打开终端才能生效

---

#### 方案三：通过环境变量设置（进阶）
如果你比较熟悉终端操作，也可以用环境变量来配置。

Mac/Linux 用户：
在终端输入：
[PRE17]
要让配置永久生效，把上述两行命令加到 ~/.zshrc 或 ~/.bash_profile 中。

Windows 用户：
1. 右键点击“此电脑”，选择“属性”
1. 点击“高级系统设置”
1. 点击“环境变量”
1. 在“用户变量”中添加：
- 变量名：ANTHROPIC_API_KEY，变量值：你的 API Key
- 变量名：ANTHROPIC_BASE_URL，变量值：https://open.bigmodel.cn/api/paas/v4

---

### 第三步：验证配置是否生效

配置完成后，测试一下。

1. 重新打开一个终端（关键步骤，确保配置生效）
1. 在终端输入：
[PRE18]
[PRE19]

1. 第一次运行时可能会弹出“Do you want to use this API key”，选 Yes
1. 接着会问是否信任 Claude Code 访问当前文件夹，选 Trust（信任）
1. 现在可以试着问个问题，例如：
[PRE20]
或者：
[PRE21]

如果它能正常回答，恭喜你！你已经成功上手了！🎉
[PRE22]

---

## 第七章：Skills 怎么用和怎么配

接下来讲 Skills 的使用和配置。

别把 Skills 想得太复杂，因为现在创建 Skills 本身也可以交给 AI 来做。

### 方式一：借助 Skill Creator 新建
可以安装一个现成的 Skill，叫“Skill Creator”，它能一步步引导你创建一个 Skill。

发给 AI 的内容是：
> [“请帮我安装这个 Skills：https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md”]

它就会一步步告诉你如何下载和安装，过程中可能会问 yes or no，你就按 yes 回车就行。
[PRE23]

### 方式二：直接安装现有 Skills
现在市面上有很多好用的 Skills，也可以直接安装。怎么操作？
[PRE24]

方法类似，你可以去这个技能市场搜索觉得不错的 Skills：https://skillsmp.com/.
[PRE25]

看到合适的，复制右边的命令，在新终端按回车即可。
[PRE26]

安装完毕后，重新打开 Claude Code 就能使用了。

### 如何调用已安装的 Skills？
安装完以后，怎么使用？很简单：

> 请使用【某个 Skill 的名字】来执行【什么任务】

[ht]tps://cdn.gooo.ai/web-images/446ad2a45e496ef611ca7655962f74ded0863298f7dfbaaf97f4f5e2b6109157

就行了。

比如上面这个就是我用 skills-creator 创建的一个 Skill，它会引导我继续输入创建 Skill 的内容。
[PRE27]

### 哪里可以找到优质 Skills？
除了自己创建，也可以从社区找现成的优秀 Skills。推荐几个渠道：
- **官方起点**：Anthropic 官方仓库。所有 Skills 的“源头”，适合学习和修改。
- **精选合集（强烈推荐）**：awesome-claude-skills。目前最全的 Skills 精选列表，分类清晰，更新频繁。
- **中文社区**：Claude 中文社区。有很多中文教程和可直接下载使用的 Skills。
- **技能市场**：Skills Marketplace。一个可以搜索和发现新 Skills 的网站。

但是，我不建议大家安装各式各样的 Skills。

我觉得应该根据自己的实际需求，先装几个真正有用的 Skills。别人的不一定好，也不一定适合你。最重要的是你自己的任务，然后根据任务调用合适的 Skills。

---

## 第八章：推荐几款可视化界面
[PRE28]

因为很多人对命令行感到不适应，你看不到改动了哪些文件，最好有一个可视化界面，直观展示文件到底改了什么。所以建议在代码编辑器里打开 Claude Code。

### 推荐的代码编辑器
建议下载一个：
- **TREA：**https://www.trae.ai/
- **Cursor**
- **VS Code**
- 或者其他代码编辑器也可以

下载安装完成后，它本身就是一个代码编辑器。

### 怎么操作？
1. 在代码编辑器最上方会有一个“终端”（Terminal）
[PRE29]
1. 点击打开它，这实际上是在编辑器里启动了一个终端
1. 在这个终端里输入 claude 命令来启动
[PRE30]