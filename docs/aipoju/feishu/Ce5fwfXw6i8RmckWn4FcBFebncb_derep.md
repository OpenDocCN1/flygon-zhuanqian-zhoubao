# Claude Code 一个月实战：AI 训练营踩坑避雷全记录

来源：https://rizt54v3rsw.feishu.cn/docx/PJIJd3N61ofBU8xODXVccBeMnFg

过去一个月，我跟着 AI 编程训练营用 Claude Code 完成了从页面制作到线上部署的全流程，全程 AI 协作。我是会欧耶，主攻 AI 编程与智能体方向。

这份复盘囊括环境搭建、模型更换、Git 操作、Vercel 部署等环节，把踩过的坑和总结都整理出来了，供后来者参考，希望能帮你少走弯路。

---

## 第一章：最初怎么都用不惯

### 1.1 为什么一开始排斥它

坦白说，起初我对 Claude Code 颇有抵触。

这次训练营指定 Claude Code 为主力工具。此前，我一直使用 Cline 和 Cursor，已经上手得很顺手，配置也烂熟于心。突然切换到 Claude Code，无论怎么操作都觉得别扭。习惯了 IDE 和 VS Code 的图形界面，面对命令行工具反而感到不适。

### 1.2 三个让我差点放弃的坑

刚接触 Claude Code 的头几天，我真的差点放弃。主要卡在三个地方：

#### 坑一：MCP 配置像走迷宫

在 Cline 和 Cursor 里，配置 MCP 超简单——直接把 mcpServer 配置文件丢进去就行。

![](img/43b5c2634f323f162bd8dada7ef52457.png)

但到了 Claude Code，我完全懵了：

+ 搞不清楚配置文件该放在哪个目录  
+ 不知道还有 claude mcp add 这条指令  
+ 试图让 Claude Code 自己写配置？报错连连，折腾了好几天都没搞定  

我习惯在聊天框里把配置扔给 AI，

```
{
  &quot;mcpServers&quot;: {
    &quot;chrome-mcp-server&quot;: {
      &quot;type&quot;: &quot;streamableHttp&quot;,
      &quot;url&quot;: &quot;http://127.0.0.1:12306/mcp&quot;
    }
  }
}
```

让它自己配置，结果始终配不成功。

那段时间我真的怀疑，这个工具是不是故意和新手过不去。

#### 坑二：换模型像做手术

我想按场景切换模型：

AnyRouter 那段时间经常不稳定，所以会在 Kimi 和 GLM 之间切换。

但每次切换都要手动改环境变量：改一下 url 地址，标注一下是哪一个模型，切来切去是了。

![](img/9fcda5721eed102e2f198eb0a8fc01e6.png)

每个模型都得标清楚，换哪个就得手动改一次，实在太麻烦。

每次要改 3 到 4 处，很容易出错，也容易漏改。有一次切模型时忘了改 token，一直报错，找了好一会儿才发现是配置没改齐。

着实麻烦！

#### 坑三：整体感觉"反人类"

说实话，Claude Code 的配置逻辑和 Cline/Cursor 完全不一样：

+ 文档不够友好（或者说我没找到对的文档）  
+ 很多操作需要用命令行，而不是界面点点点  
+ 报错信息看不懂，图片不知道怎么粘贴，后来知道是 Alt+v 可以粘贴图片  

### 1.3 转机：看到志辉大佬的别名配置后

转机出现在某一天。

看到志辉大佬在直播里列了很多别名配置，虽然没有详细说明，但是一定有他的道理。

**然后**把图片丢给 AI 分析一下，原来可以用别名的方式来解决模型切换的问题！

我立马开始让 claude code 帮我安排，搞出了一套别名配置，下面是我几个比较常见的：

+ cc - 基础 Claude  
+ c-glm - 切换到 GLM  
+ c-deepseek - 切换到 DeepSeek  
+ c-kimi - 切换到 Kimi  
+ c-anyrouter - 切换到 AnyRouter  

**从那之后**，切换模型就变成了一行命令的事。整个使用体验瞬间丝滑了起来。

慢慢地，我开始找到了 Claude Code 的节奏，也越用越顺手。

### 1.4 这篇文章能帮你解决什么

这篇文章是我这一个月踩坑经历的完整复盘。如果你也在学习 AI 编程，或者也在和 Claude Code "搏斗"，希望我的经验能帮你少走弯路。

具体来说，看完这篇文章你能获得：

#### Level 1 - 环境配置（解决"能不能用"）

+ ✅ **多模型一键切换**：GLM/DeepSeek/Kimi/AnyRouter 随意切换，一行命令搞定  
+ ✅ **MCP 配置正确姿势**：不再瞎折腾，知道正确的配置方法  
+ ✅ **环境验证清单**：确认你的 Claude Code 配置是否正常工作  

#### Level 2 - 开发流程（解决"怎么用"）

+ ✅ **快速原型方法**：低代码平台生成 Demo + Claude Code 二次开发（自己瞎玩的，仅供参考哈）  
+ ✅ **Git 基础操作**：代码管理入门 + SSH 配置避坑  
+ ✅ **高效 AI 协作**：怎么和 Claude Code 高效沟通，避免来回改  

#### Level 3 - 部署上线（解决"能不能给别人看"）

+ ✅ GitHub + Vercel 自动化部署：推送代码就自动上线  
+ ✅ **域名配置实战**：让你的项目真正"上线"，别人手机电脑也能访问  

---

好了，废话不多说，我们直接开始。

先从最重要的环境配置说起——这是我踩坑最多的地方，也是最关键的基础。

---

## 二、环境配置：搞定最难的坑——多模型切换

### 2.0 基础环境就绪：Node.js 与 Claude Code 安装

#### 先装 Node.js 运行时

Claude Code 需要 Node.js 环境才能运行，所以先要安装 Node.js。

**下载地址**：https://nodejs.org/zh-cn

**建议**：下载 LTS（长期支持版），稳定性更好。

安装过程很简单，**直接傻瓜式点击下一步**即可：

1. 运行下载好的安装程序  
1. 全程点击“下一步”  
1. 选项全部保持默认  
1. 点击“安装”  
1. 安装完成后点击“完成”  

**验证安装**：

装好以后，打开 PowerShell（或终端），输入如下命令验证：

![](img/00d9042fbc257ce6b68e863806a4a2d8.png)

若出现版本号（比如 v20.x.x 和 10.x.x），说明安装成功。

#### 再装 Claude Code

Node.js 装好后，就可以安装 Claude Code 了：

npm install -g @anthropic-ai/claude-code --registry=https://registry.npmmirror.com

**命令解释**：

+ npm install -g：全局安装  
+ @anthropic-ai/claude-code：Claude Code 包名  
+ --registry=https://registry.npmmirror.com：使用国内镜像源，下载更快  

安装完成后，我们开始解决最麻烦的问题。

### 2.1 手动改环境变量的噩梦

先说说我之前是怎么切换模型的。

我手上有好几个模型的 API：

+ **GLM**（智谱清言）  
+ **DeepSeek**（深度求索）  
+ **Kimi**（月之暗面）  
+ **AnyRouter**（中转站，那会经常不稳定，所以需要备用方案）  

每次想切换模型，就要手动改环境变量。看看这张截图，多麻烦一目了然：

你看，我把每个模型的配置都标好了，每次切换就要手动改 3 到 4 个地方：

```
ANTHROPIC_BASE_URL=xxx
ANTHROPIC_AUTH_TOKEN=xxx
ANTHROPIC_MODEL=xxx
```

**问题在哪？**

+ 容易改错（有一次忘了改 token，找了半天才发现）  
+ 容易改漏（有时候只改了 URL，忘了改 MODEL）  
+ 效率太低（每次切换要好几分钟）  

着实麻烦！但是没办法啊，就是想用这个 Claude Code。

### 2.2 PowerShell 别名一键切换方案

**转机出现在我**看到志辉大佬的配置启发之后，我研究出了一套别名配置方案。

核心思路就是：用 PowerShell 函数临时设置环境变量，每次调用函数自动切换。

下面的步骤都是基于 **PowerShell** 的，不是普通的 cmd 哈！后续的 cc、c-glm 这些命令都要在 PowerShell 里运行。

#### 步骤1：生成 PowerShell 配置文件

启动 PowerShell，输入如下命令：

```
# 检查配置文件路径
$PROFILE

# 创建配置文件（如果不存在）
if (!(Test-Path $PROFILE)) {
    New-Item -Path $PROFILE -Type File -Force
    Write-Host &quot;配置文件已创建：$PROFILE&quot; -ForegroundColor Green
}
```

**为什么要这么做？**

+ **Window**s PowerShell 默认不会自动创建配置文件，我前面试了直接改配置，但是没有生效，问的AI  
+ 只有手动创建后，配置才会生效  

#### 步骤2：用记事本打开配置文件

notepad $PROFILE

这会用记事本打开配置文件。

#### 步骤3：粘贴别名函数代码

将下方代码完整粘贴进记事本，记得把 token 替换成你自己的：

```
# Claude Code 别名配置

# 基础 Claude（如果你有官方 API）
function cc {
    claude --dangerously-skip-permissions $args
}

# GLM 模型（智谱清言）
function c-glm {
    $env:ANTHROPIC_BASE_URL = &quot;https://open.bigmodel.cn/api/anthropic&quot;
    $env:ANTHROPIC_AUTH_TOKEN = &quot;你的GLM_token&quot;
    $env:ANTHROPIC_MODEL = &quot;glm-4.5&quot;
    claude --dangerously-skip-permissions $args
}

# DeepSeek 模型（深度求索）
function c-deepseek {
    $env:ANTHROPIC_BASE_URL = &quot;https://api.deepseek.com/anthropic&quot;
    $env:ANTHROPIC_AUTH_TOKEN = &quot;你的DeepSeek_token&quot;
    $env:ANTHROPIC_MODEL = &quot;deepseek-chat&quot;
    $env:ANTHROPIC_SMALL_FAST_MODEL = &quot;deepseek-chat&quot;
    claude --dangerously-skip-permissions $args
}

# Kimi 模型（月之暗面）
function c-kimi {
    $env:ANTHROPIC_BASE_URL = &quot;https://api.moonshot.cn/anthropic&quot;
    $env:ANTHROPIC_AUTH_TOKEN = &quot;你的Kimi_token&quot;
    $env:ANTHROPIC_MODEL = &quot;kimi-k2-turbo-preview&quot;
    $env:ANTHROPIC_SMALL_FAST_MODEL = &quot;kimi-k2-turbo-preview&quot;
    claude --dangerously-skip-permissions $args
}

# AnyRouter 中转站
function c-anyrouter {
    $env:ANTHROPIC_BASE_URL = &quot;https://你的AnyRouter地址&quot;
    $env:ANTHROPIC_AUTH_TOKEN = &quot;你的AnyRouter_token&quot;
    claude --dangerously-skip-permissions $args
}

# 重新加载配置的快捷函数
function reload-profile {
    . $PROFILE
    Write-Host &quot;PowerShell 配置已重新加载！&quot; -ForegroundColor Green
}
```

**配置说明**：

+ --dangerously-skip-permissions：跳过权限检查，否则每次都要确认  
+ $args：把你输入的参数传递给 claude 命令  
+ 每个函数都会临时设置环境变量，不影响全局  

保存配置后应该是这样的：

![](img/a7f0ec8d79d541544a6924d216120758.png)

#### 步骤4：重新加载让配置生效

保存记事本文件后，回到 PowerShell 执行：

```
. $PROFILE
```

![](img/33af0c1f7923a826967e03e6d6132745.png)

#### 步骤5：验证是否成功

```
# 测试命令
cc --help
c-glm --help
c-deepseek --help
c-kimi --help
c-anyrouter --help
```

若出现帮助输出，代表配置生效！

### 2.3 实际使用效果：单条指令换模型

此时，更换模型只需敲一条指令：

```
# 用 GLM 模型
c-glm

# 用 DeepSeek 模型
c-deepseek

# 用 Kimi 模型
c-kimi

# 用 AnyRouter 中转
c-anyrouter
```

看看效果，全部照抄复制粘贴就能实现：

几个模型都测试了，全部正常工作：

![](img/08571569276d79d1cc9d6fb974553f4e.png)

AnyRouter 也跑通了，哈哈哈：

### 2.4 额外技巧：给 AnyRouter 接 OpenAI Codex

**顺便说一下，如果你用 A**nyRouter 这种中转站，有些还支持配置 OpenAI Codex（代码补全工具）。

配置很简单，直接把配置页面的截图丢给 Claude Code，让它帮你一键安装：

![](img/c808d17362fc0669dd9da5dedb492289.png)

你看，一键就安装好了，多轻松：

![](img/3874e578f10470850e049b032a26b14d.png)

**小提示**[：如果你想薅 AnyRouter 的羊](https://anyrouter.top/register?aff=tDDV)毛，可以试试这个链接（推广链接，互惠互利）：

https://anyrouter.top/register?aff=tDDV

现在需要教育邮箱注册，可以在咸鱼上买个教育邮箱，应该9.9块钱就能免费玩这些最新的模型，大概有125额度，每天登录会送25刀。

我还写了一个RPA每天上去自动领哈哈哈白嫖真香啊！

---

### 2.6 MCP 配置：扩展 Claude Code 的能力

MCP（Model Context Protocol）是 Claude Code 的一个强大功能，可以让 AI 调用外部工具。

**简单理解**：MCP 就像给 Claude Code 装插件，让它能做更多事情。

![](img/56e36a77e31d86c3a6781c94b23c1b50.png)

#### 2.6.1 值得尝试的几个 MCP

下面列几个我觉得实用的 MCP，直接复制命令执行即可：

##### 1. Playwright MCP（浏览器自动化）

```
claude mcp add playwright -s user -- cmd /c npx @playwright/mcp@latest
```

**用途**：让 Claude Code 能自动操作浏览器，测试网页、截图、模拟用户操作。

##### 2. Context7 MCP

```
claude mcp add context7 -s user -- npx -y @upstash/context7-mcp@latest
```

**用途**：能从源头获取最新的、特定版本的文档和代码示例，帮助 Claude Code 更好地理解你的需求。

##### 3. Chrome MCP（Chrome 浏览器集成）

官方文档地址如下：https://github.com/hangwin/mcp-chrome

**环境要求**：

+ Node.js >= 18.19.0  
+ Chrome/Chromium 浏览器  

**安装步骤**：

```
# 1. 全局安装 mcp-chrome-bridge
npm install -g mcp-chrome-bridge

# 2. 下载 Chrome 扩展
# 访问：https://github.com/hangwin/mcp-chrome/releases
# 下载最新版本的扩展

# 3. 加载扩展到 Chrome
# - 打开 chrome://extensions/
# - 启用&quot;开发者模式&quot;
# - 点击&quot;加载已解压的扩展程序&quot;，选择下载的扩展文件夹
# - 点击插件图标，点击&quot;连接&quot;

# 4. 配置 MCP
# 在 Claude Code 配置中添加：

Claude add --transport sse chrome-mcp-server http://127.0.0.1:12306/mcp
```

这个工具能直接调用你当前打开的 Chrome 浏览器，免去重启或重新登录的麻烦，非常方便。和 Playwright 方案相比，基于 Chrome 扩展的 MCP Server 优势更突出：占用资源更低、能复用已有会话、保留浏览器环境、启动更迅速。

##### 4. Firecrawl MCP（网页内容抓取）

# 请把 YOUR_API_KEY 换成你自己的 Firecrawl 的 API Key

```
claude mcp add firecrawl -s user -e FIRECRAWL_API_KEY=fc-YOUR_API_KEY -- npx -y firecrawl-mcp
```

**核心用途**：专门用于抓取网页并提取关键信息。我们公司抓数据时，直接调用它即可完成。

**获取 API Key**：前往 https://firecrawl.dev 注册账号，平台提供免费额度。

---

### 2.7 环境配置核对清单

在继续之前，先核对环境是否已就绪：

+ ✅ Claude Code 已安装（运行 claude --version 可查出版本号）

+ ✅ PowerShell 配置文件已生成（执行 $PROFILE 可见路径）

+ ✅ 别名函数已写入（输入 cc --help 会有输出）

+ ✅ 模型切换正常（c-glm、c-deepseek 等命令可用）

+ ✅ 简单对话已测试（确认 Token 配置无误）

如果全都勾选，恭喜，最难的环节已经搞定！之后切换模型只需一条命令，使用体验会变得非常顺滑。

---

## 三、快速开发：点子变原型的组合拳

环境准备就绪，接下来进入开发阶段。

本章我想分享一套我自己摸索出来的“非主流”思路：AI 编程加 AI 智能体双管齐下——先用低代码平台快速出 Demo，再交给 Claude Code 做二次开发。

这个做法可能不够正式，但非常实用，尤其是需求还不明朗的时候。

### 3.1 常规开发路径的弊端

通常用 Claude Code 开发项目，步骤如下：

1.  先描述需求，生成 Markdown 文档

1.  由 Claude Code 零基础开始编写代码

1.  反复调整与优化

1.  项目完成

**问题出在哪里？**

+   **Token 消耗大**：初始化项目（建立文件结构、配置环境）虽然枯燥，却非常耗 Token

+   **需求不明朗时很痛苦**：不知道成品是什么样子，反复修改浪费时间

+   **难以快速验证想法**：想看效果需要等待很久

我曾经遇到过这种情况：想做一个老乡鸡菜谱页面，却不清楚要做成什么样子。把想法告诉 Claude Code，详细描述了很久，结果不尽如人意，又修改了好几轮，Token 浪费了不少，最后依然不满意。

### 3.2 我的思路：低代码平台 + Claude Code 的组合拳

后来我发现，可以先用低代码平台快速生成 Demo，下载代码后，再由 Claude Code 进行后续优化。

**核心思路**：

1.  借助低代码平台（秒哒/Coze 空间）快速生成 Demo

1.  下载代码，查看效果

1.  把项目交给 Claude Code，让它继续优化

**好处在哪？**

+   **效果直观**：低代码平台几分钟就能生成页面，所见即所得

+   **节省 Token**：有了基础框架，Claude Code 无需从零开始编写

+   **需求更清晰**：看完 Demo 后，你就清楚需要修改什么

下面用一个实际案例演示。

### 3.3 实战案例：用秒哒智能体做老乡鸡菜谱页面

#### 第一步：用秒哒快速出 Demo

我使用的是秒哒智能体（https://www.miaoda.cn/），这个平台能帮你优化提示词。

我的需求很简单：

> 制作一个老乡鸡菜谱页面，展示几道经典菜品，包括菜名、价格、图片、做法。

![](img/149760a14cfeca27f2daa9d90cdd037d.png)

秒哒会自动优化提示词，然后生成页面，全过程大约 3-5 分钟。

生成后的效果：

+   包含图片、操作步骤，甚至还有烹饪小贴士

+   细节非常丰富，超出了我的预期

![](img/fc1c7295a9bad434fe49d2cf4d3983e6.png)

**局限性**：

+   输入了 200 多种菜品，但平台有文字限制，只展示了十几道

+   不适合做大而全的项目，更适合简单的展示页面

**已部署效果**：[https://app-6cxbs0a](https://app-6cxbs0ad5og1.appmiaoda.com/)d5og1.appmiaoda.com/

#### 第二步：下载代码

秒哒生成完成后，可以直接下载代码。

下载下来的代码文件组织如下：

![](img/a7a59fea199c3c1111e82fb03c83b4f0.png)

包含基本的前端代码：HTML、CSS 以及 JavaScript，代码水平一般，但能够运行。

#### 第三步：把项目交给 Claude Code 接手优化

打开项目文件夹，启动 Claude Code，输入指令：

> "分析当前代码并启动项目"

![](img/e9b3587ce7f657c002aca25e220b63aa.png)

Claude Code 能自动完成以下操作：

+   读取所有文件

+   理解代码结构

+   启动本地服务器

+   告诉你访问地址

接下来可以跟它对话，逐步优化：

+   "把菜品数量增加到 50 道"

+   "优化移动端显示效果"

+   "添加搜索功能"

**关键点**：

+   有了基础代码，Claude Code 无需从零开始，理解成本更低

+   你可以专注于优化，而不是花精力搭建框架

### 3.4 横向对比：Coze 空间

我也尝试了 Coze 空间（https://space.coze.cn/），也是一个低代码平台。

**体验**：

+   支持一句话生成

+   生成速度快

+   报错时可点击"修复"自动调整

**问题**：

+   生成的代码更像"半成品"

+   Bug 比秒哒多

+   需要手动调整的地方较多

我推测秒哒内部集成了自动测试和调试环节，因此质量更稳定。

**Coze 生成的案例**：[https://space.co](https://space.coze.cn/s/9yWe64PFUM8/)ze.cn/s/9yWe64PFUM8/

### 3.5 适用场景与局限性

我总结了一下，这个方法的**适用场景**和**局限性**：

#### ✅ 适合的场景

1.  **需求不明朗**

    +   你只有一个模糊的想法

    +   想先看看效果，再决定怎么做

1.  **简单的展示页面**

    +   菜单、作品集、个人简介

    +   不涉及复杂的交互逻辑

1.  **快速验证想法**

    +   想做个 Demo 给别人看

    +   不需要完美，能跑就行

1.  **节省 Token**

    +   项目初始化阶段很枯燥

    +   低代码平台免费，能省不少成本

#### ❌ 不适合的场景

1.  **复杂的交互逻辑**

    +   需要后端、数据库

    +   有复杂的状态管理

1.  **大型项目**

    +   低代码平台生成的代码水平一般

    +   项目大了之后，理解成本反而更高

1.  **需求非常明确**

    +   如果你已经知道要做什么，直接用 Claude Code 从零写更高效

    +   低代码平台生成的代码可能和你的想法不一致，改起来更麻烦

### 3.6 我的建议

**策略 1：80-90% 满意 → 下载代码，Claude Code 进行微调**

+   如果低代码平台生成的效果已经很接近你的预期

+   直接下载，交由 Claude Code 进行微调

**策略 2：50-60% 满意 → 只要文档和原型**

+   如果效果不太理想，但有些想法不错

+   不要下载代码，而是截图保存

+   把截图发给 Claude Code，参考着从零写

**策略 3：需求明确 → 直接用 Claude Code**

+   如果你已经很清楚要做什么

+   跳过低代码平台，直接和 Claude Code 对话

+   先让它写需求文档、规划 todo list，然后开始开发

**核心原则**：

+   低代码平台属于快速原型工具，而非生产工具

+   Claude Code 属于深度开发工具，适合精细打磨

+   两者结合，效率最高（这只是个人看法，随便试试就好！说到底还是没钱，不然直接上 Max 哈哈哈。）

### 3.7 案例回顾：老乡鸡菜谱完整开发流程

让我用实际案例总结一下完整流程：

**第 1 步**：秒哒生成 Demo（3 分钟）

+   输入需求："老乡鸡菜谱页面，展示菜品信息"

+   生成效果：基础页面，10 多道菜

**第 2 步**：下载代码（1 分钟）

+   解压文件

![](img/4db04aa1b7a882c76efe369927c49bc0.png)

**第 3 步**：Claude Code 接手（30 分钟）

+   告诉它"分析当前代码并启动"

+   逐步优化：

    +   增加菜品数量到 50 道

    +   优化移动端显示

    +   添加搜索和筛选功能

    +   调整配色和布局

**第 4 步**：准备部署（下一章会讲）

**总耗时**：不到 1 小时，就有了一个可以上线的页面。

如果直接用 Claude Code 从零写，写一个 React 这类大型前端框架可能会出现 bug，然后反复调都调不完 bug，之前用的 glm4.5，一开始文档没写好，陷入死循环了，一直报错，改一个报错，出新的一个报错，而且中间会有很多不确定性。

---

## 四、代码管理：Git 与 GitHub 协作流程

代码写好了，下一步就是把它推送到 GitHub。

可能有些朋友对 Git 和 GitHub 不太熟悉，没关系，我用最简单的方式给你讲清楚。

### 4.1 Git 与 GitHub 是什么？

#### Git：代码的"快照机"

简单来说，Git 是一个版本管理工具，能够：

+   记录每次代码修改

+   回到任意历史版本

+   多人协作不产生冲突

就像给代码存档，随时可以回到某个存档点。

#### GitHub：Git 的"云端仓库"

GitHub 是一个代码存放平台，可以：

+   把本地代码上传到网络

+   在任何地方访问你的代码

+   方便和别人分享项目

**关系**：Git 是工具，GitHub 是平台。Git 管理本地代码，GitHub 存储网络代码。

#### 三个核心命令

虽然 Git 指令很多，但日常最常用的就三个：

```
git add .             # 把修改加入&quot;待保存清单&quot;
git commit -m &quot;说明&quot;  # 拍快照，写上备注
git push              # 上传到 GitHub
```

好消息是，Claude Code 能自动执行这些命令，你只需告诉它"推送到 GitHub"即可。

### 4.2 新建 GitHub 仓库

#### 第一步：注册 GitHub 账号

若尚未拥有 GitHub 账号，请先注册：https://github.com

**小技巧**：用 Google 账号快速登录，免去注册步骤。

![](img/8953267efe73b36b02d1f676fcac2c71.png)

输入 Google 账号密码：

![](img/9e0c264c8449eae89e5ab40ec4a93cca.png)

![](img/ddad84c7ddc38036773607aef39f2a03.png)

点击 "Create account" 即可完成注册：

![](img/6f52590df1bae2c9a5c1dd6650122f71.png)

#### 第二步：创建新仓库

注册完成后，点击右上角的 "+" → "New repository"：

![](img/6dd19efa519ec4d7161892132d00fcb6.png)

填写仓库信息：

![](img/0f50deda2dc9f85eef084813cc878eb2.png)

**重要配置**：

+   **Repository name**：仓库名称（使用英文，例如 lxj）

+   **Public/Private**：选择 **Public**（公开仓库，很重要！Vercel 需要）

+   **Initialize options**：全部不勾选（本地已经有代码了）

点击 "Create repository" 创建仓库。

#### 第三步：复制仓库地址

创建成功后，复制仓库地址（稍后推送代码会用到）：

![](img/bdd5bd6d24eeaf26444377fe5f7c2300.png)

共有两种地址格式：

+   **HTTPS**：https://github.com/你的用户名/lxj.git

+   **SSH**：git@github.com:你的用户名/lxj.git

**推荐用 SSH**（配置一次，永久使用，不用每次输入密码）

### 4.3 配置 SSH 密钥（绕过权限问题）

SSH 密钥就像一把"钥匙"，配置好后，推送代码就不需要每次输入密码了。

#### 第一步：检查是否已有 SSH 密钥

打开 PowerShell（或终端），执行以下命令：

ls -la ~/.ssh

如果看到 id_rsa 和 id_rsa.pub 文件，说明已经有密钥，可以跳到第三步。如果没有，继续往下看。

#### 第二步：生成 SSH 密钥

执行以下命令（把邮箱替换成你的 GitHub 注册邮箱）：

ssh-keygen -t ed25519 -C "your_email@example.com"

按回车接受默认设置（路径、密码都可以直接回车跳过）。

生成成功后，会在 ~/.ssh/ 目录下创建两个文件：

+   id_ed25519：私钥（不要泄露）

+   id_ed25519.pub：公钥（要添加到 GitHub）

#### 第三步：添加公钥到 GitHub

第一步：查看公钥内容：

cat ~/.ssh/id_ed25519.pub

把输出的全部内容复制下来（以 ssh-ed25519 开头）。

第二步：打开 GitHub，进入 **Settings** → SSH and GPG keys：

![](img/1ece75c075773d74f328141c0e52897a.png)

第三步：点击 "New SSH key"，把公钥粘贴进去：

![](img/b519f81297b07e7e131fe315b65e96a9.png)

**Title**：随便起个名字（比如 "我的电脑"）

Key：粘贴刚才复制的公钥内容

点击 "Add SSH key" 保存。

#### 第四步：测试连接

ssh -T git@github.com

如果看到类似这样的消息，说明配置成功：

![](img/c4487e9177a01eb92150a29f6b7463e1.png)

**避坑提示**：

+   Windows 用户注意：公钥是以 .pub 结尾的文件，而不是私钥

+   如果出现权限问题，检查 SSH key 是否已正确添加到 GitHub

### 4.4 将代码推送到 GitHub

SSH 配置完成后，就可以推送代码了。

#### 方式一：让 Claude Code 推送（推荐）

这是最简单的方式，直接告诉 Claude Code：

> ["初始化 git 仓库，并推](mailto:git@github.com)送到 GitHub：git@github.com:你的用户名/lxj.git"

Claude Code 会自动执行：

1.  git init - 初始化本地仓库

1.  git add . - 添加所有文件

1.  git commit -m "..." - 创建提交

1.  git remote add origin ... - 关联远程仓库

1.  git push -u origin main - 推送到 GitHub

![](img/e7cae7b055775841956138ed4727cc80.png)

把上面这段内容直接复制发给 Claude Code 即可

![](img/9ad1c76466ec676b6665c01e0fca3f67.png)

#### 方式二：手动推送（了解即可）

如果你想亲自动手，可以执行以下命令，不过我通常是直接交给 Claude Code 执行：

```
# 1. 初始化 git 仓库
git init

# 2. 添加所有文件到暂存区
git add .

# 3. 创建提交（记录快照）
git commit -m &quot;初始版本：老乡鸡菜谱页面&quot;

# 4. 关联远程仓库（只需要执行一次）
git remote add origin git@github.com:你的用户名/lxj.git

# 5. 推送到 GitHub
git push -u origin main
```

### 4.5 确认推送是否成功

推送成功后，刷新 GitHub 仓库页面，应该能看到代码文件：

如果能看到代码文件，说明推送成功了！

![](img/29bb3190cfb21e5cef2840325710379f.png)

### 4.6 Git 推送故障快速定位

#### 故障一：推送时反复要求输入密码

**起因**：远程仓库地址采用的是 HTTPS，而非 SSH。

**作者经历**：初次搭建 github-mcp 时，系统默认分配了 HTTPS 地址。尽管账号密码无误，却始终无法登录，排查半天也一头雾水。

**修复方法**：

1. 查看远程仓库当前地址：

   git remote -v

1. 若显示为 HTTPS 地址，改为 SSH：

   git remote set-url origin git@github.com:你的用户名/仓库名.git

#### 故障二：提示 Permission denied (publickey)

**起因**：SSH 公钥未正确添加到 GitHub 账户。

**修复方法**：

1. 确认公钥是否已上传：进入 GitHub 的 Settings → SSH and GPG keys

1. 参考 4.3 节的步骤，重新添加公钥

1. 执行 ssh -T git@github.com 测试连接

#### 故障三：推送被远程拒绝（rejected）

**起因**：远程仓库包含本地尚未拥有的提交记录。

**处理办法**：

```
# 先拉取远程代码
git pull origin main --rebase

# 再推送
git push origin main
```

### 4.7 本章重点回顾

本章我们共同完成了：

✅ 梳理清楚 Git 与 GitHub 的关系

✅ 在 GitHub 上新建仓库

✅ 配置 SSH 密钥，推送时无需再输入密码

✅ 将代码成功推送到 GitHub

**接下来**：把 GitHub 上的代码部署到 Vercel，让网站真正“上线”。

## 五、Vercel 自动化部署：让网站上线

代码已推送到 GitHub，但目前只存在云端，他人仍无法访问。

本章将教你如何将代码部署到 Vercel，使其变成真正可对外访问的网站。

### 5.1 为何挑选 Vercel？

市面上有许多部署平台（比如 Netlify、Cloudflare Pages 等），我之所以特别推荐 Vercel，主要基于以下几点：

**核心优势**：

+   个人项目完全免费

+   代码一推即部署，GitHub 更新后网站自动同步

+   自动开启 HTTPS，无需手动配置 SSL 证书

+   全球 CDN 加速，访问速度更快

+   操作简单，几次点击即可完成部署

简单理解：Vercel 是一个“推代码就自动发布”的平台，无须自己折腾服务器。

### 5.2 注册 Vercel 并绑定 GitHub

**第一步：使用 GitHub 账号登录 Vercel**

打开 Vercel 官网：https://vercel.com

点击 "Sign Up"，选择 "Continue with GitHub"：

![](img/78553df7d55d7ed6961cb33825613878.png)

用你的 GitHub 账号登录（即之前用 Google 授权的那个账号）：

![](img/81c076d3c141e9d2216563a5c3d60f54.png)

**第二步：完成注册**

选择中国手机号，填写相关信息，一直点击下一步：

![](img/706b823932cc42448aea8ad328f2e14d.png)

**第三步：授权 Vercel 读取 GitHub**

点击 "Install" 或 "Authorize"：

![](img/8a545905ed34db7744021b80792589ec.png)

进行授权认证：

**重要**：必须授权**全部仓库**（或者至少包含你的项目仓库）：

![](img/bd37969d2b4eb08bb19d2fedb09856cd.png)

只有这样，Vercel 才能读取你的 GitHub 代码。

### 5.3 启动项目部署

授权完成后，即可开始部署。

**第一步：导入项目**

在 Vercel 首页，点击 "Add New" → "Project"，或直接点击 "Import Project"。

选择你的项目仓库（比如 lxj），点击 "Import"：

![](img/5fe2c7cd234d0d1cb9d2aca0a440c899.png)

**第二步：配置部署选项**

**新手建议**：初次部署时，所有设置保持默认，直接点击 "Deploy"。

Vercel 会自动识别项目类型（HTML、React、Vue 等），并套用默认配置。

**第三步：等待部署完成**

点击 Deploy 之后，Vercel 开始构建和部署，大约需要 1-3 分钟。

你会看到以下进度：

+   Installing dependencies...

+   Building...

+   Deploying...

### 5.4 实战：构建报错如何解决

部署过程中，build 阶段出现编译报错：

![](img/bff0c012b25b627cf802e3eef2a3ca49.png)

**解决思路**：

**第一步：保存完整错误日志**

把 Vercel 展示的完整日志（log）复制下来。

**第二步：请 Claude Code 先分析**

将报错信息贴给 Claude Code，发送这样的问题：

> "Vercel 部署时遇到这个错误，请帮我分析bug哪里出现了问题，怎么编译报错了"

建议先让 AI 分析原因，不要立刻让它修改，先弄清楚问题所在。

![](img/bbd304db8283c6e5cfa450d850d31ee1.png)

**第三步：选择方案并修复**

Claude Code 会给出多个解决方案，其中方案 1 是它推荐的：

![](img/2faa252681f804b3bee210d3ae4081d4.png)

我直接采用了 AI 推荐的方案 1，让它修复代码并推送到 GitHub。

**第四步：Vercel 自动重新部署**

关键点来了：Vercel 会实时监控 GitHub 仓库的变动。

Claude Code 修复代码并推送到 GitHub 之后，Vercel 会自动发现变化，然后自动重新部署！

你不需要手动点任何按钮，Vercel 会自己再次跑一遍 build → deploy 流程。

这就是 Vercel + GitHub 的强大之处：代码一更新，网站自动更新！

### 5.5 部署完成，网站上线

几分钟后，部署完成：

![](img/f9ce3a8bdcf97a3d8421c22f20656576.png)

Vercel 会分配一个域名，格式为：

你的项目名.vercel.app

例如我的：https://lxj-psi.vercel.app/

点击链接，即可看到你的网站！

### 5.6 Vercel 的自动化特性

部署成功后，Vercel 的自动化优势就显现出来了：

**1. 自动部署**

每次你把代码推送到 GitHub，Vercel 会自动：

+   感知到代码有变动

+   重新构建项目

+   自动发布新版本

**你只需做三件事**：

1. 用 Claude Code 修改代码

1. 把代码推送到 GitHub

1. 等几分钟，网站就会自动更新

**2. 预览链接**

每次提交（commit）都会生成一个独立的预览链接，方便测试新功能。

**3. 一键回滚**

如果新版本出问题，可以一键回退到之前的任意版本。

进入 Vercel 项目页面的 "Deployments"，查看所有历史部署，点击任意一个，再点 "Promote to Production" 即可回滚。

### 5.7 常见问题：手机端无法访问

**问题描述**：

电脑能正常打开 xxx.vercel.app，但手机一直加载不出来。

**原因**：

Vercel 服务器位于国外，国内手机网络可能无法访问，或者速度极慢。

**解决方案**：

配置自定义域名（下一章会详细说明）。

我当时也咨询过 AI，AI 给出的回答：

![](img/a8a6892de3a5e16ea47ac1d3b1ab1fc6.png)

简单来说就是三步：先在阿里云或腾讯云等平台买个便宜域名，再设置 DNS 解析将其指向 Vercel，最后就能用自己的域名访问网站了。

## 六、自定义域名：让网站真正可访问

网站已经部署成功，但 xxx.vercel.app 这个默认域名有个问题：国内手机以及其他人可能访问不了。

本章我们购买一个便宜域名，配置 DNS 解析，让网站真正能被所有人访问。

### 6.1 何必绑定自定义域名？

Vercel 默认域名的缺点：

+   服务器在国外，国内手机网络访问慢或打不开

+   域名是一串随机字符，不好记

+   不够专业，看起来像临时项目

自定义域名的优点：

+   可以使用国内 DNS，访问更快

+   域名自己定，容易记住

+   显得更专业

费用：一年 10-50 元，.online、.top 等后缀最便宜。

### 6.2 在阿里云购买域名

我选择阿里云，理由如下：

+   支持支付宝直接登录，很方便

+   价格实惠（.online 后缀首年只要 14 元）

+   只要避开 .cn 后缀，就不需要备案

**第一步：注册阿里云**

打开阿里云官网：https://account.aliyun.com/login/login.htm

用支付宝登录：

![](img/bf31e809540e47a2c21e4418f1f88f01.png)

**第二步：搜索"域名"**

登录后，在顶部搜索框输入"域名"：

![](img/a4ff2b985377290bb0328d6ede918848.png)

点击"域名注册"，我大约花了20块不到买了2个域名，先凑合用。

![](img/b61dd2328d2d4e2cfbb5173a8088fb5a.png)

**第三步：选择便宜的后缀**

**请注意**：不要选 .cn 后缀（需要备案，很麻烦）。

值得考虑的后缀有：

+   .online（首年 14 元）

+   .top（首年 10-20 元）

+   .site（首年 10-20 元）

输入你想要的域名前缀，比如 huiouye，然后找最便宜的后缀：

我选的是 huiouye.online，首年只要 14 元，主打高性价比！

**第四步：购买并完成实名认证**

点击"加入清单"→"结算"，完成支付。

**请注意**：购买之后必须进行**实名认证**。

点击右上角头像 → "控制台" → "域名"：

![](img/f72de71e6925fdc6636f059e8d451efc.png)

点击"全部域名"，系统会提醒你上传身份证和填写资料。

**认证流程**（我前面忘记截图了，大家自己操作一下）：

1. 上传身份证照片

1. 填写个人信息

1. 等待审核（一般几分钟到几小时）

审核通过后，域名状态会变成"正常"：

如果显示"正常"，就可以开始配置了。

### 6.3 配置 DNS 把域名指向 Vercel

域名买好之后，需要把它"指向" Vercel，这样别人访问你的域名时，就会跳转到 Vercel 上的网站。

**第一步：在 Vercel 添加域名**

回到 Vercel 项目页面，点击 "Settings" → "Domains"：

![](img/d61c7be44783cddf62331c6f90782cd5.png)

点击 "Add Domain"：

![](img/a77f1b49f92a14c01ddea4897a546f7f.png)

输入你的域名，格式为：项目前缀.你的域名

以我的情况为例：

+   域名：huiouye.online

+   项目前缀：lxj（老乡鸡的缩写）

+   完整域名：lxj.huiouye.online

填写后点击 "Add"。

**第二步：复制 Vercel 提供的 DNS 配置**

添加完成后，Vercel 会提示你配置 DNS，并给出一个 CNAME 记录值，类似这样：

cname.vercel-dns.com

把这个值复制下来（后面会用到）：

![](img/862c7ec6624f6d856deae53319c70a22.png)

**第三步：在阿里云添加 DNS 记录**

回到阿里云控制台，点击域名后面的 "解析"：

![](img/78d7b6818f7769c71444e7d783b88308.png)

点击 "添加记录"，填写以下信息：

填写完成后点击 "确定"。

**第四步：等待 DNS 生效**

DNS 配置需要一段时间才能生效，一般 5-30 分钟。

回到 Vercel，等它自动刷新状态：

![](img/ff196739e3630f5d5ecaedfd8bbd0ab2.png)

当 Vercel 显示 "Valid Configuration" 或打勾 ✅，说明配置成功了。

**第五步：访问你的域名**

在浏览器输入你的完整域名，比如：

https://lxj.huiouye.online/

**成功！网站能正常访问了！**

**最关键的是**：现在用手机也能正常打开了！

### 6.4 DNS 配置原理简述

可能有些同学不太理解 DNS 配置的原理，我简单解释一下。

**什么是 DNS？**

**DNS** 就像"电话簿"，把域名（lxj.huiouye.online）翻译成服务器地址。

当用户访问你的域名时：

1. 浏览器问 DNS："lxj.huiouye.online 在哪里？"

1. DNS 回答："去 Vercel 的服务器找"

1. 浏览器访问 Vercel 服务器，显示网站

**什么是 CNAME 记录？**

**CNAME** 就是"别名"，把你的域名指向另一个域名。

你的域名（lxj.huiouye.online）

↓ CNAME 指向

Vercel 域名（cname.vercel-dns.com）

↓ 最终访问

Vercel 服务器（你的网站）

**为什么要加前缀（lxj）？**

因为你可能有多个项目，都用同一个域名：

+   lxj.huiouye.online → 老乡鸡菜谱

+   blog.huiouye.online → 个人博客

+   demo.huiouye.online → 其他项目

前缀可以区分不同项目。

### 6.5 域名配置常见故障

**故障一：DNS 一直不生效**

**原因**：DNS 传播需要时间。

**解决**：

1. 等待 10-30 分钟

1. 清除浏览器缓存（Ctrl + Shift + Delete）

1. 用手机 4G 网络测试（不走本地缓存）

**故障二：访问域名显示 404**

**原因**：DNS 配置错误，或者 Vercel 项目没有正确部署。

**解决**：

1. 检查 CNAME 记录值是否正确

1. 检查 Vercel 项目是否部署成功，看看log日志

1. 在 Vercel 的 Domains 页面查看状态

### 6.6 本章小结

本章我们完成了：

✅ 购买了便宜的域名（阿里云）

✅ 配置了 DNS 解析（CNAME 记录）

✅ 成功访问自定义域名

✅ 手机也能正常打开网站了

**完整流程回顾**：

1. 用 Claude Code 开发项目

1. 推送到 GitHub

1. Vercel 自动部署

1. 配置自定义域名

1. 网站真正"上线"

**现在你的项目已经完全上线了！**

+   可以分享给朋友：https://lxj.huiouye.online/

+   手机电脑都能访问

+   代码一更新，网站自动更新

至此，从开发到部署的完整流程就走通了！

## 七、结语：AI 编程，我们处于哪个阶段？

### 7.1 AI 编程能力等级：我们身处 L2

听孟建老师说的，如果用自动驾驶来类比，AI 编程也可以分级：

+   **L1 阶段**：AI 只能生成代码片段，需要大量人工干预，就像个"代码补全工具"

+   **L2 阶段**：用自然语言描述需求，AI 能生成完整代码，但需要人工审查调整（← 我们现在这里）

+   **L3 阶段**：AI 能自主开发，从设计架构到测试优化全流程搞定，人的角色可能只剩下"提需求"（说不定再过个几年就到来）

**这一个月的真实体验**：

**现在确实是 L2 阶段**，Claude Code 能帮你完成 80-90% 的工作，但剩下的 10-20% 需要你的判断力。

比如：

+   AI 生成的代码有时会出 bug，你需要能看出来哪里不对

+   遇到"改一个 bug，出现新 bug"的死循环，你需要知道什么时候该打断 AI

+   项目架构设计，还是需要人来把关

有意思的是，Claude 公司自己公开过：他们内部 90% 的代码都是 AI 写的。这说明什么？AI 编程不是未来，是现在。

但同时也说明，那剩下的 10-20%，依然需要人。

### 7.2 与 AI 高效协作的三条准则

这一个月我学到最重要的一点：跟 AI 说话，和跟人说话不一样。

#### 准则 1：明确性 - 别让 AI 猜

❌ **错误示范**：

> "请做个菜谱页面"

✅ **正确示范**：

> "制作老乡鸡菜谱页面，需要包含：顶部导航栏（展示 logo 与标题）、主体内容区（卡片布局，每张卡片展示菜名、价格、图片）、底部版权区，整体色调用红白搭配。"

**为什么？** 因为 AI 无法读取你的思维，描述越具体，它越不容易跑偏。你以为它懂，它以为你知道，实际上双方不在同一频道，一旦出现认知偏差，bug 就会产生。

#### 准则 2：上下文 - 第一句话最重要

❌ **错误示范**：

> "增加搜索功能"

✅ **正确示范**：

> "我手头有一个老乡鸡菜谱页面（共 50 道菜品），现在想添加搜索功能，用户输入菜名关键词，即可实时过滤卡片内容。"

# 用 AI 写代码近30天：效率翻了，门槛还在

💬 聊聊怎么跟模型说话。

有次我没把项目背景交代清楚，模型完全理解错了，结果后面十几句都在往回纠，白费力气。教训很深：开头不说明白，后面越改越乱。

**先把底牌摊开**

沟通 AI 写代码，开头一句如果没交代清楚上下文，后面十几句可能全在返工。我曾就此吃亏：没说明项目背景，模型完全走偏，反复修改半天才发现方向根本不对。

**一次只解决一个问题（KISS 原则）**

❌ 不建议：
> “帮我加上搜索，再优化样式，顺便修几个 Bug，还要加个分享按钮”

✅ 建议：
> “先实现搜索功能，其他的后面再逐步加。”

原因：任务过多，模型容易顾此失彼。我曾经一次性让它改五处，结果一团糟，还不如分步骤处理。

### 7.3 门槛与机遇：真实开发情况

#### 先说结论：AI 写代码并非万能

过去 30 天，我多次陷入“模型死循环”：

- 改掉一个问题，又冒出新问题；
- 新问题解决，旧问题又卷土重来；
- 来回折腾好一会儿，还不如亲自动手改。

所以大型任务依然有门槛。你得具备几项能力：

- 判断模型输出的代码是否正确；
- 至少能读懂代码，定位问题所在；
- 懂得及时叫停，不让它一直乱改。

不过机遇是真实存在的。

GitHub 公开数据：使用 AI 后，研发效率增长了 88%。

就我个人体验：最近这几周，我完成了几个小型作品——老乡鸡食谱页面、个人站点、实用小应用——如果没有 Claude Code，这些都很难独立完成。

从前想建个站，光是配环境就够劝退人；现在从点子到发布，一小时左右就能完成。

核心在于：AI 把入场门槛压低了，但没有彻底消除门槛。

你依然得具备几项能力：

- 提需求时要清晰、明确，并补充背景；
- 要能分辨对错，机器写出的代码未必可靠；
- 要懂基础逻辑，例如 Git 是什么、如何部署。

好在，入场门槛比从前低了很多。

### 7.4 给新手的建议：趁现在入场

若你也想尝试用 AI 写代码，几点建议供参考：

1. 先从简单项目入手：别一开始就搞大系统，试着做个食谱页、简历页或博客；
2. 把整套流程走一遍：搭建环境 → 写代码 → 部署 → 发布，亲自走一遍；
3. 不要害怕犯错：我这几周踩了各种坑，每一次失误都让我学到新东西；
4. 抓住眼下机会：现在还处于早期阶段，时间充裕，可以慢慢学、慢慢适应。

最核心的一点：亲自动手实践。

别只停留在“看得懂”的阶段，要真正“用上去”。技术的价值体现在解决实际问题中。工具链已备妥，去创作些有趣的作品吧！

### 7.5 后续学习计划

此文是我近期学习的一次阶段性总结。

后续我打算深入研究：

- 规模更大的系统构建（包含后端、数据库）；
- 各类 AI 编码助手的横向评测与使用；
- AI 工具类网站的出海实践。

若你也在钻研 AI 协助写代码，欢迎交流！我们共同进步。

---

以上就是我的复盘。

这是我近期关于 AI 写代码学习的一次完整梳理，希望能对同样在探索中的朋友有所帮助。