#  AI编程训练营一个月踩坑实录 + 万字指南（保姆级）

> 来源：[https://rizt54v3rsw.feishu.cn/docx/PJIJd3N61ofBU8xODXVccBeMnFg](https://rizt54v3rsw.feishu.cn/docx/PJIJd3N61ofBU8xODXVccBeMnFg)

大家好！我是会欧耶。专注于AI编程和智能体，这个月参加 AI 编程训练营，用 Claude Code 做了好几个项目，从菜谱页面到完整部署上线，全程用 AI 辅助开发。

这篇文章是我的完整复盘：环境配置、多模型切换、Git 操作、Vercel 部署……该踩的坑都踩了，该总结的都在这儿了。

---

## 一、开篇：我和 Claude Code 的"相爱相杀"

### 1.1 背景：参加 AI 编程训练营

说实话，我最开始是**排斥** Claude Code 的。

这个月参加了一个 AI 编程训练营，是以 Claude Code 作为主力工具。而在这之前，我一直用的是 Cline 和 Cursor，用得挺顺手的，各种配置也都熟悉了。

突然让我切换到 Claude Code，怎么用都不顺手，idea、vscode玩熟了，命令行这种玩起来还是有点困难哈。

### 1.2 三个让我"抓狂"的痛点

刚开始用 Claude Code 的那几天，我真的想放弃。主要有三个问题让我抓狂：

#### 痛点1：MCP 配置折腾半死

在 Cline 和 Cursor 里，MCP 配置超简单——直接把 mcpServer 配置文件丢进去就行了。

![](img/43b5c2634f323f162bd8dada7ef52457.png)

但到了 Claude Code 这里，我懵了：

+   不知道配置文件放哪里

+   不知道有 claude mcp add 这个命令

+   让 Claude Code 自己写配置？结果各种报错，折腾了好几天都没搞定

我要配置的时候习惯在对话框里吧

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

这个配置直接丢给他让他配置，老配置不好。

那几天我真的怀疑，这工具是不是故意和新手过不去。

#### 痛点2：模型切换简直是噩梦

我想在不同场景下切换模型：

AnyRouter那会经常不稳定，所以会切kimi和glm

但每次切换都要**手动改环境变量**：

就改一下url地址，标注一下是哪一个模型，切来切去是了。

![](img/9fcda5721eed102e2f198eb0a8fc01e6.png)

标注着背后的每一个模型，每次换一个就手动切一个模型，用的真的麻烦

改一次要改3-4个地方，容易改错，也容易忘记改哪个。有一次我切换模型忘了改 token，结果一直报错，找了半天才发现是配置没改全。

着实麻烦！

#### 痛点3：整体感觉"反人类"

说实话，Claude Code 的配置逻辑和 Cline/Cursor 完全不一样：

+   文档不够友好（或者说我没找到对的文档）

+   很多操作需要用命令行，而不是界面点点点

+   报错信息看不懂，图片不知道怎么粘贴，后来知道是 Alt+v 可以粘贴图片

### 1.3 转折点：志辉大佬的别名配置启发

事情的转机出现在某一天。

看到志辉大佬在直播的有一段列了很多别名配置，虽然没有详细说明，但是一定有他的道理。

**然后**把图片丢给AI分析一下，原来可以用别名的方式来解决模型切换的问题！

我立马开始让claude code帮我安排，搞出了一套别名配置，下面是我几个比较常见的：

+   cc - 基础 Claude

+   c-glm - 切换到 GLM

+   c-deepseek - 切换到 DeepSeek

+   c-kimi - 切换到 Kimi

+   c-anyrouter - 切换到 AnyRouter

**从那之后，切换模型就变成了一**行命令的事。整个使用体验瞬间丝滑了起来。

慢慢地，我开始找到了 Claude Code 的节奏，也越用越顺手。

### 1.4 这篇文章能帮你解决什么

这篇文章是我这一个月踩坑经历的完整复盘。如果你也在学习 AI 编程，或者也在和 Claude Code "搏斗"，希望我的经验能帮你少走弯路。

具体来说，看完这篇文章你能获得：

#### 📌 Level 1 - 环境配置（解决"能不能用"）

+   ✅ **多模型一键切换**：GLM/DeepSeek/Kimi/AnyRouter 随意切换，一行命令搞定

+   ✅ **MCP 配置正确姿势**：不再瞎折腾，知道正确的配置方法

+   ✅ **环境验证清单**：确认你的 Claude Code 配置是否正常工作

#### 📌 Level 2 - 开发流程（解决"怎么用"）

+   ✅ **快速原型方法**：低代码平台生成 Demo + Claude Code 二次开发（自己瞎玩的，仅供参考哈）

+   ✅ **Git 基础操作**：代码管理入门 + SSH 配置避坑

+   ✅ **高效 AI 协作**：怎么和 Claude Code 高效沟通，避免来回改

#### 📌 Level 3 - 部署上线（解决"能不能给别人看"）

+   ✅ GitHub + Vercel 自动化部署：推送代码就自动上线

+   ✅ **域名配置实战**：让你的项目真正"上线"，别人手机电脑也能访问

---

好了，废话不多说，我们直接开始。

先从最重要的环境配置说起——这是我踩坑最多的地方，也是最关键的基础。

---

## 二、环境配置：搞定最难的坑——多模型切换

### 2.0 前置准备：安装 Node.js 和 Claude Code

#### 第一步：安装 Node.js

Claude Code 需要 Node.js 环境才能运行，所以先要安装 Node.js。

**下载地址**：https://nodejs.org/zh-cn

**建议**：下载 LTS（长期支持版），稳定性更好。

安装过程很简单，**无脑下一步**即可：

1.  双击下载的安装包

1.  一路点击 "Next"

1.  保持所有默认选项

1.  点击 "Install" 安装

1.  安装完成后点击 "Finish"

**验证安装**：

安装完成后，打开 PowerShell（或终端），输入以下命令验证：

![](img/00d9042fbc257ce6b68e863806a4a2d8.png)

如果看到版本号（比如 v20.x.x 和 10.x.x），说明安装成功。

#### 第二步：安装 Claude Code

Node.js 安装好后，就可以安装 Claude Code 了：

npm install -g @anthropic-ai/claude-code --registry=https://registry.npmmirror.com

**命令解释**：

+   npm install -g：全局安装

+   @anthropic-ai/claude-code：Claude Code 包名

+   --registry=https://registry.npmmirror.com：使用国内镜像源，下载更快

安装完成后，我们开始解决最麻烦的问题。

### 2.1 问题描述：模型切换的噩梦

先说说我之前是怎么切换模型的。

我手上有好几个模型的 API：

+   **GLM**（智谱清言）

+   **DeepSeek**（深度求索）

+   **Kimi**（月之暗面）

+   **AnyRouter**（中转站，那会经常不稳定，所以需要备用方案）

每次想切换模型，就要手动改环境变量。看看这个截图，你就知道有多麻烦：

你看，我把每个模型的配置都标注好了，每次切换就要手动改3-4个地方：

```
ANTHROPIC_BASE_URL=xxx
ANTHROPIC_AUTH_TOKEN=xxx
ANTHROPIC_MODEL=xxx
```

**问题在哪？**

+   容易改错（有一次忘了改 token，找了半天才发现）

+   容易改漏（有时候只改了 URL，忘了改 MODEL）

+   效率太低（每次切换要好几分钟）

着实麻烦！但是没办法啊，就是想用这个 Claude Code。

### 2.2 解决方案：PowerShell 别名配置

**转机出现在我**看到志辉大佬的配置启发之后，我研究出了一套别名配置方案。

核心思路就是：用 PowerShell 函数临时设置环境变量，每次调用函数自动切换。

下面的步骤都是基于 **PowerShell** 的，不是普通的 cmd 哈！后续的 cc、c-glm 这些命令都要在 PowerShell 里运行。

#### 步骤1：创建 PowerShell 配置文件

打开 PowerShell，执行以下命令：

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

+   **Window**s PowerShell 默认不会自动创建配置文件，我前面试了直接改配置，但是没有生效，问的AI

+   只有手动创建后，配置才会生效

#### 步骤2：编辑配置文件

notepad $PROFILE

这会用记事本打开配置文件。

#### 步骤3：添加别名函数

把下面的代码**完整复制**到记事本里，记得把 token 替换成你自己的：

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

+   --dangerously-skip-permissions：跳过权限检查，否则每次都要确认

+   $args：把你输入的参数传递给 claude 命令

+   每个函数都会临时设置环境变量，不影响全局

保存配置后应该是这样的：

![](img/a7f0ec8d79d541544a6924d216120758.png)

#### 步骤4：重新加载配置

保存记事本文件后，回到 PowerShell 执行：

```
. $PROFILE
```

![](img/33af0c1f7923a826967e03e6d6132745.png)

#### 步骤5：测试是否工作

```
# 测试命令
cc --help
c-glm --help
c-deepseek --help
c-kimi --help
c-anyrouter --help
```

如果看到帮助信息，说明配置成功了！

### 2.3 使用效果：一行命令切换模型

现在切换模型就变成了一行命令的事：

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

看看效果，全部照着复制粘贴就可以实现：

几个模型都测试了，全部正常工作：

![](img/08571569276d79d1cc9d6fb974553f4e.png)

AnyRouter 也成功站起来了，哈哈哈：

### 2.4 额外技巧：OpenAI Codex 集成

**顺便说一下，如果你用 A**nyRouter 这种中转站，有些还支持配置 OpenAI Codex（代码补全工具）。

配置很简单，直接把配置页面的截图丢给 Claude Code，让它帮你一键安装：

![](img/c808d17362fc0669dd9da5dedb492289.png)

你看，一键就安装好了，多轻松：

![](img/3874e578f10470850e049b032a26b14d.png)

**小提示**[：如果你想薅 AnyRouter 的羊](https://anyrouter.top/register?aff=tDDV)毛，可以试试这个链接（推广链接，互惠互利）：

https://anyrouter.top/register?aff=tDDV

现在需要教育邮箱注册，可以去咸鱼买个邮箱号，应该9.9块钱就能免费玩这些最新的模型，大概有125额度，每天登录会送25刀。

我还写了一个RPA每天上去自动领哈哈哈白嫖真香啊！

---

### 2.6 MCP 配置：扩展 Claude Code 的能力

MCP（Model Context Protocol）是 Claude Code 的一个强大功能，可以让 AI 调用外部工具。

**简单理解**：MCP 就像给 Claude Code 装插件，让它能做更多事情。

![](img/56e36a77e31d86c3a6781c94b23c1b50.png)

#### 2.6.1 几个实用的 MCP 推荐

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

具体可以见官方文档：https://github.com/hangwin/mcp-chrome

**环境要求**：

+   Node.js >= 18.19.0

+   Chrome/Chromium 浏览器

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

**用途**：直接利用用户已打开的 Chrome 浏**览器，无需重新启动浏览器或登录，巨好用！基于 Chr**ome 插件的 MCP Server 对比基于 Playwright 的优势明显：资源占用更少、用户会话复用、浏览器环境保持、启动速度更快。

##### 4. Firecrawl MCP（网页爬虫）

# 替换 YOUR_API_KEY 为你的 Firecrawl API Key

```
claude mcp add firecrawl -s user -e FIRECRAWL_API_KEY=fc-YOUR_API_KEY -- npx -y firecrawl-mcp
```

**用途**：爬取网页内容，提取信息。公司在爬取数据的时候直接用这个就搞定了。

**获取 API Key**：去 https://firecrawl.dev 注册账号，有免费额度。

---

### 2.7 环境配置检查清单

在进入下一步之前，先确认你的环境配置是否正常：

+    ✅ Claude Code 已安装（claude --version 能看到版本号）

+    ✅ PowerShell 配置文件已创建（$PROFILE 能看到路径）

+    ✅ 别名函数已添加（cc --help 有输出）

+    ✅ 多个模型都能切换（c-glm、c-deepseek 等命令正常）

+    ✅ 测试一个简单对话（确保 token 配置正确）

如果上面全部打勾，恭喜你，最难的环境配置已经搞定了！

从此以后，切换模型就是一行命令的事。整个使用体验瞬间丝滑了起来。

---

## 三、快速开发：从想法到原型的组合拳

环境配置好了，接下来就是开发了。

这一章我要分享一个AI编程和AI智能体**相结合的野路子，自己瞎琢磨出来的**方法——用低代码平台快速生成 Demo，然后用 Claude Code 二次开发。

这个方法可能有点"野路子"，但确实很实用，尤其是当你不确定需求的时候。

### 3.1 传统方法的问题

一般来说，用 Claude Code 开发一个项目是这样的流程：

1.  描述需求，生成md文档

1.  Claude Code 从 0 开始写代码

1.  不断调整、优化

1.  最终完成

**问题在哪？**

+   **消耗大量 token**：项目初始化（创建文件结构、配置环境）很枯燥，但很费 token

+   **需求不明确时很痛苦**：你不知道做出来的东西长什么样，改来改去浪费时间

+   **难以快速验证想法**：想看到效果需要等很久

我就遇到过这种情况：想做一个老乡鸡菜谱页面，但不确定要做成什么样。跟 Claude Code 描述了半天，做出来的效果不满意，又改了好几轮，token 烧了不少，最后还是不满意。

### 3.2 我的方法：低代码平台 + Claude Code 组合拳

后来我发现，可以用**低代码平台**先快速生成一个 Demo，然后下载代码，再用 Claude Code 二次开发。

**核心思路**：

1.  用低代码平台（秒哒/Coze空间）快速生成 Demo

1.  下载代码，看看效果

1.  用 Claude Code 接手，继续优化

**好处是什么？**

+   **快速看到效果**：低代码平台几分钟就能生成页面，直观

+   **省 token**：有了基础框架，Claude Code 不用从0写

+   **需求更明确**：看到 Demo 后，你就知道要改什么了

让我用实际案例给你演示一下。

### 3.3 案例：用秒哒智能体生成老乡鸡菜谱

#### 第一步：用秒哒快速生成 Demo

我用的是**秒哒智能体**（https://www.miaoda.cn/），这个平台的优点是会帮你优化提示词。

我的需求很简单：

> 做一个老乡鸡菜谱页面，展示几道经典菜品，包含菜名、价格、图片、做法。

![](img/149760a14cfeca27f2daa9d90cdd037d.png)

**秒哒会自动优**化你的提示词，然后生成页面。整个过程大概 3-5 分钟。

生成后的效果：

+   有图片、有操作步骤、甚至有烹饪小贴士

+   细节很丰富，比我预期的好

![](img/fc1c7295a9bad434fe49d2cf4d3983e6.png)

**局限性**：

+   我输入了 200 多种菜品，但平台有文字限制，只展示了 10 多道

+   不能做大而全的项目，适合简单的展示页面

**已部署的效果**：[https://app-6cxbs0a](https://app-6cxbs0ad5og1.appmiaoda.com/)d5og1.appmiaoda.com/

#### 第二步：下载代码

秒哒生成后，可以直接下载代码。

下载下来的代码结构是这样的：

![](img/a7a59fea199c3c1111e82fb03c83b4f0.png)

基本的 HTML、CSS、JS 都有了，虽然代码质量一般，但能跑。

#### 第三步：用 Claude Code 接手优化

现在把项目文件夹打开，启动 Claude Code，告诉它：

> "分析当前代码并启动项目"

![](img/e9b3587ce7f657c002aca25e220b63aa.png)

Claude Code 会自动：

+   读取所有文件

+   理解代码结构

+   启动本地服务器

+   告诉你可以访问的地址

接下来就可以跟它对话，逐步优化：

+   "把菜品数量增加到 50 道"

+   "优化移动端显示效果"

+   "添加搜索功能"

**关键点**：

+   有了基础代码，Claude Code 不用从 0 写，理解成本低

+   你可以专注于优化，而不是搭建框架

### 3.4 对比：Coze 空间

我也试了 **Coze 空间**（https://space.coze.cn/），同样是低代码平台。

**体验**：

+   也支持一句话生成

+   生成速度快

+   如果有报错，可以点击"修复"自动调整

**问题**：

+   生成的代码更像"半成品"

+   Bug 比秒哒多一些

+   需要手动调整的地方更多

我猜测秒哒的流程中内置了自动测试和调试环节，所以质量更稳定。

**Coze 生成的案例**：[https://space.co](https://space.coze.cn/s/9yWe64PFUM8/)ze.cn/s/9yWe64PFUM8/

### 3.5 这个方法适合什么场景？

我总结了一下，这个方法的**适用场景**和**局限性**：

#### ✅ 适合的场景

1.  **需求不明确**

+   你只有一个模糊的想法

+   想先看看效果，再决定怎么做

1.  **简单的展示类页面**

+   菜单、作品集、个人简介

+   不涉及复杂的交互逻辑

1.  **快速验证想法**

+   想做个 Demo 给别人看

+   不需要完美，能跑就行

1.  **省 token**

+   项目初始化阶段很枯燥

+   低代码平台免费，能省不少成本

#### ❌ 不适合的场景

1.  **复杂的交互逻辑**

+   需要后端、数据库

+   有复杂的状态管理

1.  **大型项目**

+   低代码平台生成的代码质量一般

+   项目大了之后，理解成本反而更高

1.  **需求非常明确**

+   如果你已经知道要做什么，直接用 Claude Code 从 0 写更高效

+   低代码平台生成的代码可能和你的想法不一致，改起来更麻烦

### 3.6 我的建议

**策略 1：80-90% 满意 →** 下载代码，Claude Code 优化

+   如果低代码平台生成的效果已经很接近你的预期

+   直接下载，用 Claude Code 微调

策略 2：50-60% 满意 → 只要文档和原型

+   如果效果不太理想，但有些想法不错

+   不要下载代码，而是截图保存

+   把截图给 Claude Code，让它参考着从 0 写

策略 3：需求明确 → 直接用 Claude Code

+   如果你已经很清楚要做什么

+   跳过低代码平台，直接跟 Claude Code 沟通

+   先让它写需求文档、规划 todo list，然后开始开发

**核心原则**：

+   低代码平台是**快速原型工具**，不是生产工具

+   Claude Code 是**深度开发工具**，适合精细化打磨

+   两者结合，效率最高（仅仅代表个人看法哈，也是随便玩玩都结合结合！说到底还是没钱，不然直接上max哈哈哈。）

### 3.7 案例总结：老乡鸡菜谱开发流程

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

如果直接用 Claude Code 从 0 写，写一个react这种大型的前端框架可能会出现bug，然后反复调都调不完bug，之前用的glm4.5，初始文档没有写好，陷入死循环了，一直报错，改一个报错，出新的一个报错，而且中间会有很多不确定性。

---

## 四、代码管理：Git + GitHub 工作流

代码写好了，下一步就是把它推送到 GitHub。

可能有些同学对 Git 和 GitHub 不太熟悉，没关系，我用最简单的方式给你讲清楚。

### 4.1 Git 和 GitHub 是什么？

#### Git：代码的"时光机"

简单说，**Git 是一个版本控制工具**，可以：

+   记录每次代码修改

+   回到任意历史版本

+   多人协作不会冲突

就像给代码拍快照，随时可以回到某个快照。

#### GitHub：Git 的"云盘"

GitHub 是一个代码托管平台，可以：

+   把本地代码上传到云端

+   在任何地方访问你的代码

+   方便和别人分享项目

**关系**：Git 是工具，GitHub 是平台。Git 管理本地代码，GitHub 存储云端代码。

#### 三个核心命令

虽然 Git 有很多命令，但日常用得最多的就这三个：

```
git add .             # 把修改加入&quot;待保存清单&quot;
git commit -m &quot;说明&quot;  # 拍快照，写上备注
git push              # 上传到 GitHub
```

**好消息**：Claude Code 可以帮你自动执行这些命令。你只需要告诉它"推送到 GitHub"就行。

### 4.2 创建 GitHub 仓库

#### 第一步：注册 GitHub 账号

如果你还没有 GitHub 账号，先去注册：https://github.com

**小技巧**：用 Google 账号快速登录，省去注册步骤。

![](img/8953267efe73b36b02d1f676fcac2c71.png)

输入 Google 账号密码：

![](img/9e0c264c8449eae89e5ab40ec4a93cca.png)

![](img/ddad84c7ddc38036773607aef39f2a03.png)

点击 "Create account" 就注册成功了：

![](img/6f52590df1bae2c9a5c1dd6650122f71.png)

#### 第二步：创建新仓库

注册成功后，点击右上角的 "+" → "New repository"：

![](img/6dd19efa519ec4d7161892132d00fcb6.png)

填写仓库信息：

![](img/0f50deda2dc9f85eef084813cc878eb2.png)

**重要配置**：

+   **Repository name**：仓库名称（用英文，比如 lxj）

+   **Public/Private**：选择 **Public**（公开仓库，重要！Vercel 需要）

+   Ini**tia**lize options：全部不勾选（我们本地已经有代码了）

点击 "Create repository" 创建仓库。

#### 第三步：复制仓库地址

创建成功后，复制仓库地址（后面推送代码要用）：

![](img/bdd5bd6d24eeaf26444377fe5f7c2300.png)

有两种地址格式：

+   **HTTPS**：https://github.com/你的用户名/lxj.git

+   **SSH**：git@github.com:你的用户名/lxj.git

**推荐用 SSH**（配置一次，永久使用，不用每次输密码）

### 4.3 配置 SSH 密钥（避开权限坑）

SSH 密钥就像一把"钥匙"，配置好之后，推送代码就不用每次输密码了。

#### 第一步：检查是否已有 SSH 密钥

打开 PowerShell（或终端），执行：

ls -la ~/.ssh

如果看到 id_rsa 和 id_rsa.pub 文件，说明已经有密钥了，可以跳到"第三步"。

如果没有，继续下一步。

#### 第二步：生成 SSH 密钥

执行以下命令（把邮箱替换成你的 GitHub 注册邮箱）：

ssh-keygen -t ed25519 -C "your_email@example.com"

按回车接受默认设置（路径、密码都可以直接回车跳过）。

生成成功后，会在 ~/.ssh/ 目录下创建两个文件：

+   id_ed25519：私钥（不要泄露）

+   id_ed25519.pub：公钥（要添加到 GitHub）

#### 第三步：添加公钥到 GitHub

1.  查看公钥内容：

cat ~/.ssh/id_ed25519.pub

复制输出的全部内容（以 ssh-ed25519 开头）。

1.  打开 GitHub，进入 **Settings** → SSH and GPG keys：

![](img/1ece75c075773d74f328141c0e52897a.png)

1.  点击 "New SSH key"，粘贴公钥：

![](img/b519f81297b07e7e131fe315b65e96a9.png)

**Title****：随便**起个名字（比如 "我的电脑"）

Key：粘贴刚才复制的公钥内容

点击 "Add SSH key" 保存。

#### 第四步：测试连接

ssh -T git@github.com

如果看到类似这样的消息，说明配置成功：

![](img/c4487e9177a01eb92150a29f6b7463e1.png)

**避坑提示**：

+   Windows 用户注意：公钥是 .pub 结尾的文件，不是私钥

+   如果遇到权限问题，检查 SSH key 是否正确添加到 GitHub

### 4.4 推送代码到 GitHub

SSH 配置好了，现在可以推送代码了。

#### 方式一：让 Claude Code 帮你推送（推荐）

这是最简单的方式，直接告诉 Claude Code：

> ["初始化 git 仓库，并推](mailto:git@github.com)送到 GitHub：git@github.com:你的用户名/lxj.git"

Claude Code 会自动执行：

1.  git init - 初始化本地仓库

1.  git add . - 添加所有文件

1.  git commit -m "..." - 创建提交

1.  git remote add origin ... - 关联远程仓库

1.  git push -u origin main - 推送到 GitHub

![](img/e7cae7b055775841956138ed4727cc80.png)

就是把上面这块代码拷贝直接丢给 claude code

![](img/9ad1c76466ec676b6665c01e0fca3f67.png)

#### 方式二：手动推送（了解即可）

如果你想自己动手，可以执行以下命令，只不过一般我直接丢给claude让他帮我执行：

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

### 4.5 验证推送成功

推送成功后，刷新 GitHub 仓库页面，应该能看到你的代码文件：

如果看到代码文件，说明推送成功了！

![](img/29bb3190cfb21e5cef2840325710379f.png)

### 4.6 常见问题排查

#### 问题1：推送时一直要输密码

**原因**：用的是 HTTPS 地址，而不是 SSH 地址。

**我**最开始的时候使用github-mcp搭建的时候，给我的用的https，排查了半天，懵逼了，账号密码全对死活登不上。

**解决**：

1.  检查远程仓库地址：

1.  git remote -v

1.  如果是 HTTPS 地址，改成 SSH：

1.  git remote set-url origin git@github.com:你的用户名/仓库名.git

#### 问题2：Permission denied (publickey)

**原因**：SSH 公钥没有正确添加到 GitHub。

**解决**：

1.  检查公钥是否添加：GitHub Settings → SSH and GPG keys

1.  重新添加公钥（按 4.3 的步骤）

1.  测试连接：ssh -T git@github.com

#### 问题3：推送被拒绝（rejected）

**原因**：远程仓库有你本地没有的提交。

**解决**：

```
# 先拉取远程代码
git pull origin main --rebase

# 再推送
git push origin main
```

### 4.7 小结

这一章我们完成了：

✅ 理解了 Git 和 GitHub 的关系

✅ 创建了 GitHub 仓库

✅ 配置了 SSH 密钥（避免每次输密码）

✅ 成功推送代码到 GitHub

**下一步**：把 GitHub 上的代码部署到 Vercel，让网站真正"上线"。

---

## 五、部署上线：Vercel 自动化部署

代码推送到 GitHub 了，但现在还只是存在云端，别人访问不了。

这一章我们把代码部署到 **Vercel**，让它变成一个真正可以访问的网站。

### 5.1 为什么选择 Vercel？

市面上有很多部署平台（Netlify、GitHub Pages、Cloudflare Pages 等），为什么我推荐 Vercel？

**核心优势**：

+   ✅ **完全免费**（个人项目）

+   ✅ **推送即部署**：GitHub 代码一更新，网站自动更新

+   ✅ **自动 HTTPS**：不用自己配置 SSL 证书

+   ✅ **全球 CDN**：访问速度快

+   ✅ **操作简单**：几次点击就能完成部署

简单理解：Vercel 就是"推送代码就自动部署"的平台，不用自己折腾服务器。

### 5.2 注册并关联 GitHub

#### 第一步：用 GitHub 账号登录 Vercel

打开 Vercel 官网：https://vercel.com

点击 "Sign Up"，选择 "Continue with GitHub"：

![](img/78553df7d55d7ed6961cb33825613878.png)

用你的 GitHub 账号登录（依旧是用 Google 账号授权的那个）：

![](img/81c076d3c141e9d2216563a5c3d60f54.png)

#### 第二步：完成注册

选择中国电话，填写信息，无脑下一步：

![](img/706b823932cc42448aea8ad328f2e14d.png)

#### 第三步：授权 Vercel 访问 GitHub

点击 "Install" 或 "Authorize"：

![](img/8a545905ed34db7744021b80792589ec.png)

授权认证一下：

**重要**：选择授权**全部仓库**（或者至少包含你的项目仓库）：

![](img/bd37969d2b4eb08bb19d2fedb09856cd.png)

这样 Vercel 才能读取你的 GitHub 代码。

### 5.3 部署项目

授权成功后，就可以开始部署了。

#### 第一步：Import 项目

在 Vercel 首页，点击 "Add New" → "Project"，或者直接点击 "Import Project"。

选择你的项目仓库（比如 lxj），点击 "Import"：

![](img/5fe2c7cd234d0d1cb9d2aca0a440c899.png)

#### 第二步：配置部署设置

**新手建议**：第一次部署，所有设置**保持默认**，直接点击 "Deploy"。

Vercel 会自动识别项目类型（HTML、React、Vue 等），并使用默认配置。

#### 第三步：等待部署完成

点击 Deploy 后，Vercel 会开始构建和部署，过程大概 1-3 分钟。

你会看到部署进度：

+   Installing dependencies...

+   Building...

+   Deploying...

### 5.4 实战：遇到 Build 报错怎么办

**我遇到的问题**：

部署的时候，build 阶段编译报错了：

![](img/bff0c012b25b627cf802e3eef2a3ca49.png)

**怎么解决？**

#### 第一步：复制报错信息

把完整的报错信息复制下来（Vercel 会显示详细的 log）。

#### 第二步：让 Claude Code 分析

把报错信息粘贴给 Claude Code，问它：

> "Vercel 部署时遇到这个错误，请帮我分析bug哪里出现了问题，怎么编译报错了"

大概的意思让他先分析，别先直接上手就改，先确认一下是问题

![](img/bbd304db8283c6e5cfa450d850d31ee1.png)

#### 第三步：选择方案并修复

Claude Code 会给出几个解决方案，方案 1 是它推荐的：

![](img/2faa252681f804b3bee210d3ae4081d4.png)

我直接用了 AI 推荐的方案 1，让它修复并推送到 GitHub。

#### 第四步：Vercel 自动重新部署

关键来了：Vercel 会监控 GitHub 仓库的变化。

Claude Code 修复完代码并推送到 GitHu**b 后，Ve**rcel 会自动检测到变化，自动重新部署！

你不需要手动点击任何按钮，Vercel 会自己重新跑一遍 build → deploy 流程。

这就是 Vercel + GitHub 的强大之处：代码一更新，网站自动更新！

### 5.5 部署成功！

几分钟后，部署成功：

![](img/f9ce3a8bdcf97a3d8421c22f20656576.png)

Vercel 会给你一个域名，格式是：

你的项目名.vercel.app

比如我的是：https://lxj-psi.vercel.app/

**点击链接，就能看到你的网站了！**

### 5.6 Vercel 的自动化能力

部署成功后，Vercel 的自动化能力就体现出来了：

#### 1. 自动部署

每次你推送代码到 GitHub，Vercel 会自动：

+   检测到代码变化

+   重新构建项目

+   自动部署新版本

**你只需要**：

1.  用 Claude Code 修改代码

1.  推送到 GitHub

1.  等几分钟，网站自动更新

#### 2. 预览链接

每次提交（commit）都会生成一个独立的预览链接，方便你测试新功能。

#### 3. 回滚功能

如果新版本有问题，可以一键回滚到之前的任何版本。

在 Vercel 项目页面，点击 "Deployments"，可以看到所有历史部署，点击任意一个，再点击 "Promote to Production" 就能回滚。

### 5.7 遇到的问题：手机访问不了

**问题描述**：

电脑上能正常访问 xxx.vercel.app，但手机打开一直加载不出来。

**原因**：

Vercel 的服务器在国外，国内手机网络可能无法访问（或者非常慢）。

**解决方案**：

配置自定义域名（**下一章会讲**）。

我当时也问了 AI，AI 给的答案：

![](img/a8a6892de3a5e16ea47ac1d3b1ab1fc6.png)

简单说就是：

+   买个便宜的域名（阿里云、腾讯云）

+   配置 DNS 解析到 Vercel

+   这样就能用自己的域名访问了

---

## 六、域名配置：让项目真正"上线"

现在网站虽然部署成功了，但 xxx.vercel.app 这个域名有个问题：**国内手机以及别人可能访问不了**。

这一章我们买个便宜的域名，配置 DNS 解析，让网站真正能被所有人访问。

### 6.1 为什么需要自定义域名？

**Vercel 默认域名的问题**：

+   ❌ 服务器在国外，国内手机网络访问慢或打不开

+   ❌ 域名不好记（一串随机字符）

+   ❌ 不够专业（看起来像临时项目）

**自定义域名的好处**：

+   ✅ 可以用国内 DNS，访问更快

+   ✅ 域名自己定，好记

+   ✅ 显得更专业

**成本**：一年 10-50 元（.online、.top 等后缀最便宜）

### 6.2 购买域名（阿里云）

我用的是阿里云，因为：

+   支付宝直接登录，方便

+   价格便宜（.online 后缀一年 14 块）

+   不需要备案（只要不是 .cn 后缀）

#### 第一步：注册阿里云

打开阿里云：[https://account.aliyun](https://account.aliyun.com/login/login.htm).com/login/login.htm

用支付宝登录：

![](img/bf31e809540e47a2c21e4418f1f88f01.png)

#### 第二步：搜索"域名"

登录后，在顶部搜索栏输入"域名"：

![](img/a4ff2b985377290bb0328d6ede918848.png)

点击"域名注册"，我好像是20块不到买了2个域名，先凑合用。

![](img/b61dd2328d2d4e2cfbb5173a8088fb5a.png)

#### 第三步：选择便宜的后缀

**重要**：别选 .cn 后缀（需要备案，麻烦）。

推荐选择：

+   .online（一年 14 元）

+   .top（一年 10-20 元）

+   .site（一年 10-20 元）

输入你想要的域名前缀，比如 huiouye，然后找最便宜的后缀：

我选的是 huiouye.online，一年 14 块，主打性价比哈哈哈！

#### 第四步：购买并实名认证

点击"加入清单"→"结算"，完成支付。

**重要**：购买后需要**实名认证**。

点击右上角头像 → "控制台" → "域名"：

![](img/f72de71e6925fdc6636f059e8d451efc.png)

点击"全部域名"，会提醒你上传身份证和填写资料。

**认证流程**（我前面忘记截图了，大家自己操作一下）：

1.  上传身份证照片

1.  填写个人信息

1.  等待审核（一般几分钟到几小时）

审核通过后，域名状态变成"正常"：

如果显示"正常"，就可以开始配置了。

### 6.3 配置 DNS 解析

现在域名买好了，需要把它"指向" Vercel，这样别人访问你的域名时，就会跳转到 Vercel 上的网站。

#### 第一步：在 Vercel 添加域名

**回到 Vercel **项目页**面，点击 "Set**tings" → "Domains"：

![](img/d61c7be44783cddf62331c6f90782cd5.png)

点击 **"Add Domain"**：

![](img/a77f1b49f92a14c01ddea4897a546f7f.png)

输入你的域名，**格式**：项目前缀.你的域名

比如我的：

+   域名：huiouye.online

+   项目前缀：lxj（老乡鸡的缩写）

+   完整域名：lxj.huiouye.online

填写后点击 "Add"：

#### 第二步：复制 Vercel 提供的 DNS 配置

**添加后，Verce**l 会提示你需要配置 DNS，并给你一个 CNAME 记录值，类似这样：

cname.vercel-dns.com

**复制这个值**（后面要用）：

![](img/862c7ec6624f6d856deae53319c70a22.png)

#### 第三步：在阿里云添加 DNS 记录

**回到阿里**云控制台，点击域名后面的 "解析"：

![](img/78d7b6818f7769c71444e7d783b88308.png)

点击 **"添加记录"**，填写以下信息：

填写完成后点击 "确定"。

#### 第四步：等待 DNS 生效

**DNS 配置需**要一段时间才能生效，一般 5-30 分钟。

回到 Vercel，等它自动刷新状态：

![](img/ff196739e3630f5d5ecaedfd8bbd0ab2.png)

当 Vercel 显示 "Valid Configuration" 或打勾 ✅，说明配置成功了。

#### 第五步：访问你的域名

在浏览器输入你的完整域名，比如：

https://lxj.huiouye.online/

**成功！网站能正常访问了！**

**最关键的是**：现在用手机也能正常打开了！

### 6.4 DNS 配置详解

可能有些同学不太理解 DNS 配置的原理，我简单解释一下。

#### 什么是 DNS？

**DNS** 就像"电话簿"，把域名（lxj.huiouye.online）翻译成服务器地址。

当用户访问你的域名时：

1.  浏览器问 DNS："lxj.huiouye.online 在哪里？"

1.  DNS 回答："去 Vercel 的服务器找"

1.  浏览器访问 Vercel 服务器，显示网站

#### 什么是 CNAME 记录？

**CNAME** 就是"别名"，把你的域名指向另一个域名。

你的域名（lxj.huiouye.online）

↓ CNAME 指向

Vercel 域名（cname.vercel-dns.com）

↓ 最终访问

Vercel 服务器（你的网站）

#### 为什么要加前缀（lxj）？

因为你可能有多个项目，都用同一个域名：

+   lxj.huiouye.online → 老乡鸡菜谱

+   blog.huiouye.online → 个人博客

+   demo.huiouye.online → 其他项目

前缀可以区分不同项目。

### 6.5 常见问题排查

#### 问题1：DNS 一直不生效

**原因**：DNS 传播需要时间。

**解决**：

1.  等待 10-30 分钟

1.  清除浏览器缓存（Ctrl + Shift + Delete）

1.  用手机 4G 网络测试（不走本地缓存）

#### 问题2：访问域名显示 404

**原因**：DNS 配置错误，或者 Vercel 项目没有正确部署。

**解决**：

1.  检查 CNAME 记录值是否正确

1.  检查 Vercel 项目是否部署成功，看看log日志

1.  在 Vercel 的 Domains 页面查看状态

### 6.6 小结

这一章我们完成了：

✅ 购买了便宜的域名（阿里云）

✅ 配置了 DNS 解析（CNAME 记录）

✅ 成功访问自定义域名

✅ 手机也能正常打开网站了

**完整流程回顾**：

1.  用 Claude Code 开发项目

1.  推送到 GitHub

1.  Vercel 自动部署

1.  配置自定义域名

1.  网站真正"上线"

**现在你的项目已经完全上线了！**

+   可以分享给朋友：https://lxj.huiouye.online/

+   手机电脑都能访问

+   代码一更新，网站自动更新

---

至此，从开发到部署的完整流程就走通了！

---

## 七、写在最后：AI 编程，我们处在什么阶段？

### 7.1 AI 编程能力分级：我们处于在 L2阶段

听孟建老师说的，如果用自动驾驶来类比，AI 编程也可以分级：

+   **L1 阶段**：AI 只能生成代码片段，需要大量人工干预，就像个"代码补全工具"

+   **L2 阶段****：用自然语言**描述需求，AI 能生成完整代码，但需要人工审查调整（← 我们现在这里）

+   **L3 阶段**：AI 能自主开发，从设计架构到测试优化全流程搞定，人的角色可能只剩下"提需求"（说不定再过个几年就到来）

**我这一个月的真实体验**：

**现在确实是 L2 阶**段，Claude Code 能帮你完成 80-90% 的工作，但剩下的 10-20% 需要你的判断力。

比如：

+   AI 生成的代码有时会出 bug，你需要能看出来哪里不对

+   遇到"改一个 bug，出现新 bug"的死循环，你需要知道什么时候该打断 AI

+   项目架构设计，还是需要人来把关

有意思的是，Claude 公司自己公开过：他们内部 90% 的代码都是 AI 写的。这说明什么？AI 编程不是未来，是现在。

但同时也说明，那剩下的 10-20%，依然需要人。

### 7.2 和 AI 高效协作的三个原则

这一个月我学到最重要的一点：跟 AI 说话，和跟人说话不一样。

#### 原则 1：明确性 - 别让 AI 猜

❌ **错误示范**：

> "帮我做个菜谱页面"

✅ **正确示范**：

> "做一个老乡鸡菜谱页面，包含：顶部导航（显示 logo + 标题）、主内容区（卡片式布局，每个卡片包含菜名、价格、图片）、底部版权信息，整体配色用红色 + 白色。"

**为什么？** AI 不会读心术，你越清晰，它越不会跑偏，你以为他以为你以为他知道，实际上不知道，不在一个水平上，就会有偏差，有偏差就会有bug哈哈哈

#### 原则 2：上下文 - 第一句话最重要

❌ **错误示范**：

> "加个搜索功能"

✅ **正确示范**：

> "我现在有个老乡鸡菜谱页面（50 道菜品），想加个搜索功能，用户输入菜名关键词，实时过滤卡片。"

**为什么？** 第一句话没说清楚，后续 10 句都在纠偏。我就吃过这个亏，有一次没说清楚背景，AI 理解偏了，改了半天才发现方向错了。

#### 原则 3：KISS（Keep It Simple, Stupid）- 一次只做一件事

❌ **错误示范**：

> "帮我加搜索、优化样式、修复 bug、加个分享按钮"

✅ **正确示范**：

> "先帮我加搜索功能，其他功能我们一个个来。"

**为什么？** 任务太多，AI 容易顾此失彼。我之前就吃过亏，让 AI 一次改 5 个地方，结果改崩了，还不如分步骤来。

### 7.3 AI 编程的门槛与机遇

#### 老实说，AI 编程不是万能的

这一个月我遇到过好几次"AI 死循环"：

+   改一个 bug，出现新 bug

+   再改新 bug，旧 bug 又回来了

+   来回折腾半小时，还不如自己手动改

**所以复杂项目还是有门槛的。** 你需要：

+   判断 AI 生成的代码是不是对的

+   至少能读懂代码，知道问题出在哪

+   知道什么时候该打断 AI，别让它继续瞎改

#### 但机遇是真实的

**GitHub 的数据**：AI 辅助编程让开发效率提升了 88%。

**我的体验**：这一个月做了好几个小项目（老乡鸡菜谱、个人主页、工具页面），如果没有 Claude Code，我一个都做不出来。以前想做个网站，光是环境配置就能劝退我，现在从想法到上线，1 小时搞定。

**关键是**：AI 降低了门槛，但没有消除门槛。

+   你还是要会提需求（清晰、明确、有上下文）

+   你还是要能判断对错（AI 生成的代码不一定对）

+   你还是要理解基本逻辑（什么是 Git、什么是部署）

但这个门槛，比以前低太多了。

### 7.4 我的建议：抓住这个窗口期

如果你也想试试 AI 编程，我的建议是：

1.  **从小项目开始**：别一上来就想做复杂的，先做个菜谱、简历、博客

1.  **跟着这篇文章走一遍**：环境配置 → 开发 → 部署 → 上线，完整体验一次

1.  **别怕出错**：我这一个月踩了无数坑，但每个坑都让我学到东西

1.  **抓住这个窗口期**：现在是 L2 阶段，还有时间学习和适应

**最重要的是**：动手去做。

不要停留在"看懂了"的层面，而要真正去"用起来"。技术的价值在于解决实际问题。现在你已经有了完整的工具链，去创造一些有意思的东西吧！

### 7.5 下一步：继续学习

这篇文章只是我第一阶段的复盘。

接下来我会继续深入学习：

+   更复杂的项目开发（带后端、带数据库）

+   更多 AI 编程工具的对比和使用

+   AI工具站出海

如果你也在学习 AI 编程，欢迎交流！我们一起进步。

---

**全文完**

这是我这个月 AI 编程学习的一次完整复盘，希望能帮到同样在路上的你。