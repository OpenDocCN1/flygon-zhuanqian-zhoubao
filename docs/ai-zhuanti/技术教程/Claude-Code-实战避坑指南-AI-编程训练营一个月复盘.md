# ﻿# Claude Code 实战避坑指南：AI 编程训练营一个月复盘

大家好，我是XXX，长期关注 AI 编程与智能体方向。

这是我第一次在社区发帖，还请各位大佬多多指教！

## 一、初识 Claude Code：爱恨交织的适应期

### 1.1 起因：加入 AI 编程训练营

说实话，我一开始对 Claude Code 颇有抵触情绪。

本月我参加了一个 AI 编程训练营，主打工具正是 Claude Code。在此之前，我一直顺手地使用 Cline 和 Cursor，各类配置也都烂熟于心。可训练营要求切换到 Claude Code，让我很不适应。习惯了 IntelliJ 和 VS Code 那种可视化界面，再面对命令行操作，总觉得手足无措。

### 1.2 三大让我抓狂的痛点

刚接触 Claude Code 的头几天，我几度想放弃。主要卡在三个地方：

#### 痛点1：MCP 配置如迷宫

在 Cline 和 Cursor 里配置 MCP 很简单，直接把 mcpServer 配置文件丢进去就搞定。

![](img/3ab77751068db63b9f19194636f31bef.png)

但 Claude Code 这边，我完全摸不着头脑：

*   配置文件到底该放哪里？
*   有 `claude mcp add` 命令，却不知道该怎么用
*   让 Claude Code 自动生成配置？结果报错连连，折腾了好几天都没成功

我习惯在对话框里直接贴配置：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

把这段内容丢给 AI 让它配，结果老配不对。那阵子我真的怀疑，这个工具是不是专门为难新手。

#### 痛点2：切换模型堪比噩梦

我想根据不同场景更换模型。AnyRouter 那阵子经常不稳，需要在 Kimi 和 GLM 之间切换。

然而每次都要手动改环境变量：修改 URL 地址，标注模型名称，来回切换太麻烦。

![](img/7520adbe21e11b657045f28d12ec8246.png)

得给每个模型打标签，换一个就得手动改一遍，极其不便。一次要改三四处，容易出错也容易漏掉。有一次我切换模型忘了改 token，报了一堆错，找了半天才发现是配置没改全。真够呛！

#### 痛点3：整体感觉"反人类"

老实说，Claude Code 的配置逻辑和 Cline、Cursor 完全不同：

*   文档不够友好（或者说我没找到对的文档）
*   很多操作只能靠命令行，不能界面点点点
*   报错信息看不懂，图片也不知道怎么粘贴，后来才知道按 Alt+v 可以粘贴图片

### 1.3 转机：志辉大佬的别名配置启示

转机出现在某次直播里。志辉大佬在直播中列出了一组别名配置，虽然没有详细说明，但肯定有门道。

我把图片丢给 AI 分析一下，原来可以用**别名**的方式来解决模型切换问题！

我立刻让 Claude Code 帮我布置，搭建了一套别名配置，常用的有：

*   `cc` - 基础 Claude
*   `c-glm` - 切换到 GLM
*   `c-deepseek` - 切换到 DeepSeek
*   `c-kimi` - 切换到 Kimi
*   `c-anyrouter` - 切换到 AnyRouter

从此，切换模型只需一行命令，整个使用体验瞬间丝滑起来。

慢慢地，我找到了 Claude Code 的节奏，也越用越顺手。

### 1.4 这篇文章能为你带来什么

这是我参加 AI 编程训练营一个月的完整复盘。如果你也在学习 AI 编程，或者正在和 Claude Code"搏斗"，希望我的经验能帮你少走弯路。

具体来说，读完你可以获得：

#### 📌 Level 1 - 环境配置（解决"能不能用"）

*   ✅ **多模型一键切换**：GLM / DeepSeek / Kimi / AnyRouter 随意切换，一条指令搞定
*   ✅ **MCP 配置正确姿势**：不再盲目折腾，掌握正确的配置方法
*   ✅ **环境验证清单**：确认你的 Claude Code 配置是否正常工作

#### 📌 Level 2 - 开发流程（解决"怎么用"）

*   ✅ **快速原型方法**：低代码平台生成 Demo + Claude Code 二次开发（纯属个人摸索，仅供参考）
*   ✅ **Git 基础操作**：代码管理入门 + SSH 配置避坑
*   ✅ **高效 AI 协作**：如何和 Claude Code 高效沟通，避免反复修改

#### 📌 Level 3 - 部署上线（解决"能不能给别人看"）

*   ✅ **GitHub + Vercel 自动化部署**：推送代码就自动上线
*   ✅ **域名配置实战**：让项目真正"上线"，手机和电脑都能访问

好了，不多废话，直接进入正文。先聊最关键的环境配置——这也是我栽跟头最多、最基础的部分。

## 二、环境配置：攻克多模型切换难题

### 2.0 前置准备：安装 Node.js 和 Claude Code

#### 第一步：安装 Node.js

Claude Code 需要 Node.js 环境才能运行，所以得先装 Node.js。

**下载地址**：[https://nodejs.org/zh-cn](https://nodejs.org/zh-cn)

**建议**：下载 LTS 长期支持版，稳定性更好。

安装过程很简单，一路"下一步"即可：

1. 双击下载好的安装包
2. 一路点击"Next"
3. 保持所有默认选项不动
4. 点击"Install"
5. 安装完后点击"Finish"

**验证安装**：

安装完成后，打开 PowerShell（或终端），输入下面这条命令验证：

![](img/a3e00aeade9a4cc9aa9234531c19d146.png)

如果看到版本号（比如 `v20.x.x` 和 `10.x.x`），就说明安装成功了。

#### 第二步：安装 Claude Code

Node.js 装好之后，就能安装 Claude Code 了：

npm install -g @anthropic-ai/claude-code --registry=[https://registry.npmmirror.com](https://registry.npmmirror.com)

**命令含义**：

*   `npm install -g`：全局安装
*   `@anthropic-ai/claude-code`：Claude Code 包名
*   `--registry=https://registry.npmmirror.com`：使用国内镜像源，下载更快

安装完后，我们开始解决最麻烦的问题。

### 2.1 问题描述：模型切换的噩梦

先回忆一下我之前是怎么切换模型的。

我手头有好几个模型的 API：

*   **GLM**（智谱清言）
*   **DeepSeek**（深度求索）
*   **Kimi**（月之暗面）
*   **AnyRouter**（中转站，那阵子经常不稳定，得有备用方案）

每次想换模型，就得手动改环境变量。看下面这张截图，你就知道有多麻烦：

你看，我把每个模型的配置都标注好了，每次切换都要手动改三四个地方：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**问题出在哪里？**

*   容易改错（有一次忘了改 token，找了半天才发现）
*   容易改漏（有时候只改了 URL，忘了改 MODEL）
*   效率太低（每次切换得花好几分钟）

着实麻烦！但偏偏就是想用 Claude Code。

### 2.2 解决方案：PowerShell 别名配置

转机出在看到志辉大佬的配置启发之后，我摸索出一套别名配置方案。

核心思路：**用 PowerShell 函数临时设置环境变量，每次调用函数自动切换。**

下面的步骤基于**PowerShell**，不是普通的 CMD！后面的 `cc`、`c-glm` 这些命令都要在 PowerShell 里运行。

#### 步骤1：创建 PowerShell 配置文件

打开 PowerShell，执行下面这条命令：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**为什么要这么做？**

*   Windows PowerShell 默认**不会自动创建**配置文件，我之前试过直接改配置，没生效，后来问 AI 才知道
*   只有手动创建后，配置才会生效

#### 步骤2：编辑配置文件

notepad $PROFILE

这会用记事本打开配置文件。

#### 步骤3：添加别名函数

把下面的代码**完整复制**到记事本里，**记得把 token 换成你自己的**：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**配置说明**：

*   `--dangerously-skip-permissions`：跳过权限检查，否则每次都要确认
*   `$args`：把你输入的参数传递给 claude 命令
*   每个函数都会临时设置环境变量，不影响全局

保存配置后应该是这样的：

![](img/9b38b4a3e724679568a61a8071862d3f.png)

#### 步骤4：重新加载配置

保存记事本文件后，回到 PowerShell 执行：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

![](img/bb4439cf3e88047391d7923b015aae85.png)

#### 步骤5：测试是否工作

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

如果看到帮助信息，说明配置成功了！

### 2.3 使用效果：一行命令切换模型

现在切换模型就变成了一行命令的事：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

全照着复制粘贴就行，看看效果：

几个模型都测了，全部正常工作：

![](img/a0229028988ca7a6621195ff6a04a098.png)

AnyRouter 也成功跑起来了，哈哈哈！

### 2.4 额外技巧：OpenAI Codex 集成

顺便说一句，如果你用 AnyRouter 这种中转站，有些还支持配置 **OpenAI Codex**（代码补全工具）。

配置很简单，直接把配置页面的截图丢给 Claude Code，让它帮你一键安装：

![](img/07d360eb2c03385559e9984056f640a1.png)

你看，一键就安装好了，多轻松：

![](img/b0edf92f5e49465600d033dbb03e3acd.png)

**小提示**：如果你想薅 AnyRouter 的羊毛，可以试试这个链接（推广链接，互惠互利）：[https://anyrouter.top/register?aff=tDDV](https://anyrouter.top/register?aff=tDDV)

现在需要教育邮箱注册，可以去闲鱼买个邮箱号，大概 9.9 块钱，就能免费玩这些最新模型，大概有 125 额度，每天登录还送 25 刀。

我还写了个 RPA，每天自动去领，白嫖真香啊！

### 2.6 MCP 配置：扩展 Claude Code 的能力

MCP（Model Context Protocol）是 Claude Code 的强大功能，可以让 AI 调用外部工具。简单理解：MCP 就像给 Claude Code 装插件，让它能做更多事情。

![](img/7dd442e0e2bc388b62b1e2321ceccdbc.png)

#### 2.6.1 几个实用的 MCP 推荐

下面列几个我觉得好用的 MCP，直接复制命令执行即可：

##### 1. Playwright MCP（浏览器自动化）

`claude mcp add playwright-suser --cmd /cnpx @playwright/mcp@latest`

**用途**：让 Claude Code 能自动操作浏览器，测试网页、截图、模拟用户操作。

##### 2. Context7 MCP

`claude mcp add context7-suser --npx -y @upstash/context7-mcp@latest`

**用途**：能从源头获取最新的、特定版本的文档和代码示例，帮助 Claude Code 更好地理解你的需求。

##### 3. Chrome MCP（Chrome 浏览器集成）

具体可见官方文档：[https://github.com/hangwin/mcp-chrome**](https://github.com/hangwin/mcp-chrome**)

**环境要求**：

*   Node.js >= 18.19.0
*   Chrome/Chromium 浏览器

**安装步骤**：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**用途**：直接利用用户已打开的 Chrome 浏览器，无需重新启动浏览器或登录，巨好用！基于 Chrome 插件的 MCP Server 对比基于 Playwright 的优势明显：资源占用更少、用户会话复用、浏览器环境保持、启动速度更快。

##### 4. Firecrawl MCP（网页爬虫）

\# 替换 YOUR_API_KEY 为你的 Firecrawl API Key

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**用途**：爬取网页内容，提取信息。公司爬取数据时直接用这个就行。

**获取 API Key**：去 [https://firecrawl.dev](https://firecrawl.dev/) 注册账号，有免费额度。

---

### 2.7 环境配置检查清单

进入下一步前，先确认环境配置是否正常：

*   ✅ Claude Code 已安装（`claude --version` 能看到版本号）
*   ✅ PowerShell 配置文件已创建（`$PROFILE` 能看到路径）
*   ✅ 别名函数已添加（`cc --help` 有输出）
*   ✅ 多个模型都能切换（`c-glm`、`c-deepseek` 等命令正常）
*   ✅ 测试一个简单对话（确保 token 配置正确）

如果上面全打勾，恭喜你，最难的环境配置已经搞定了！

从此以后，切换模型就是一条指令的事。整个使用体验瞬间丝滑了起来。

## 三、快速开发：从想法到原型的组合拳

环境配置好了，接下来就是开发了。这一章我想分享一个 AI 编程和 AI 智能体结合的野路子，纯属自己琢磨出来的方法——用低代码平台快速生成 Demo，然后用 Claude Code 二次开发。这个方法可能有点"野路子"，但确实很实用，尤其是需求不确定的时候。

### 3.1 传统方法的问题

一般来说，用 Claude Code 开发一个项目是这样的流程：

1. 描述需求，生成 md 文档
2. Claude Code 从 0 开始写代码
3. 不断调整、优化
4. 最终完成

**问题在哪？**

*   **消耗大量 token**：项目初始化（创建文件结构、配置环境）很枯燥，但很费 token
*   **需求不明确时很痛苦**：你不知道做出来的东西长什么样，改来改去浪费时间
*   **难以快速验证想法**：想看到效果需要等很久

我就遇到过这种情况：想做一个老乡鸡菜谱页面，但不确定要做成什么样。跟 Claude Code 描述了半天，做出来的效果不满意，又改了好几轮，token 烧了不少，最后还是不满意。

### 3.2 我的方法：低代码平台 + Claude Code 组合拳

后来我发现，可以用**低代码平台**先快速生成一个 Demo，然后下载代码，再用 Claude Code 二次开发。

**核心思路**：

1. 用低代码平台（秒哒 / Coze 空间）快速生成 Demo
2. 下载代码，看看效果
3. 用 Claude Code 接手，继续优化

**好处是什么？**

*   **快速看到效果**：低代码平台几分钟就能生成页面，直观
*   **省 token**：有了基础框架，Claude Code 不用从 0 写
*   **需求更明确**：看到 Demo 后，你就知道要改什么了

# 老乡鸡菜谱：低代码 + AI 一小时上线全流程

用一个真实案例，把从做页面到上线的完整路径梳理一遍。

### 3.3 实操演示：秒哒智能体做老乡鸡菜谱页面

#### 第一步：用秒哒快速搭建演示页

平台选的是**秒哒智能体**（https://www.miaoda.cn/），好处在于会自动帮你润色提示词。

输入的需求如下：

> 做一个老乡鸡菜谱页面，展示几道经典菜品，包含菜名、价格、图片、做法。

![](img/1ee940adfcfcbd74082937ab87a40431.png)

提交后，系统会先优化提示词，再生成页面，耗时大约 **3-5分钟**。

生成的效果：

*   配有图片、操作步骤，甚至还附了烹饪小贴士
*   细节丰富，超出了预期

![](img/cabce586970618fbe213cefae3b63e0a.png)

不过也有几点不足：

*   输入了 200 多种菜品，但受限于字数，最终只展示了十几道
*   不适合做超大型项目，更适合简单的展示页面

**在线体验地址**：https://app-6cxbs0ad5og1.appmiaoda.com/

#### 第二步：将源码保存到本地

页面生成后，秒哒支持直接下载代码。

解压后的目录结构如下：

![](img/b71c03c460562feb947f60c2a444b4d8.png)

里面包含了 HTML、CSS、JS，代码质量一般，但能正常运行。

#### 第三步：交由 Claude Code 进行优化升级

打开项目文件夹，启动 Claude Code，输入：

> "分析当前代码并启动项目"

![](img/d589f5b904d26866f52abc6d6b70b4d6.png)

它会自动完成以下操作：

*   读取所有文件
*   梳理代码结构
*   开启本地服务器
*   提供可访问的地址

之后你可以和它对话，逐步完善：

*   "把菜品数量增加到 50 道"
*   "优化移动端显示效果"
*   "添加搜索功能"

**这么做更加省心**：

*   有了基础代码，Claude Code 不用从零开始，理解成本更低
*   你能专注于功能优化，无需从头搭框架

### 3.4 另外尝试了 Coze 空间

也体验了一下 **Coze空间**（https://space.coze.cn/），同样是低代码平台。

**使用感受**：

*   支持一句话生成
*   生成速度快
*   报错时可点击"修复"自动调整

**但也存在一些问题**：

*   生成的代码更像"半成品"
*   Bug 比秒哒多一些
*   需要手动调整的地方更多

猜测秒哒内部可能集成了自动测试和调试环节，所以输出质量更稳定。

**Coze 生成的示例**：https://space.coze.cn/s/9yWe64PFUM8/

### 3.5 适用场景与不适用场景

把这个方法的适用和不适用场景整理如下：

#### ✅ 适用的场景

*   **想法还不够清晰**
    *   脑子里只有一个模糊概念
    *   想先看看效果，再决定怎么做

*   **简单的展示类页面**
    *   比如菜单、作品集、个人简介
    *   没有复杂的交互逻辑

*   **快速验证想法**
    *   想做个 Demo 给别人看看
    *   不求完美，能跑就行

*   **想节省 token**
    *   项目初期比较枯燥
    *   低代码平台免费，能省不少成本

#### ❌ 不适用的场景

*   **交互逻辑复杂**
    *   需要后端、数据库
    *   有复杂的状态管理

*   **大型项目**
    *   低代码平台生成的代码质量一般
    *   项目越大，理解成本反而越高

*   **需求已经非常明确**
    *   如果你已经很清楚要做什么，直接用 Claude Code 从零写更高效
    *   低代码平台生成的代码可能和你的设想不一致，改起来反而麻烦

### 3.6 操作建议

**策略一：80-90% 满意 → 下载代码，Claude Code 微调**

*   低代码平台生成的效果已经接近预期
*   直接下载，用 Claude Code 进行微调

**策略二：50-60% 满意 → 只保留文档和原型**

*   效果不太理想，但有些思路不错
*   不要下载代码，截图保存即可
*   把截图给 Claude Code，让它参考着从零写

**策略三：需求明确 → 直接用 Claude Code**

*   如果你已经清楚要做什么
*   跳过低代码平台，直接跟 Claude Code 沟通
*   先让它写需求文档、规划待办事项，再开始开发

**核心原则**：

*   低代码平台是**快速原型工具**，不是生产工具
*   Claude Code 是**深度开发工具**，适合精细化打磨
*   两者结合，效率最高（仅代表个人看法，也是随便玩玩结合结合！说到底还是没钱，不然直接上 Max 哈哈哈。）

### 3.7 流程总结：老乡鸡菜谱从零到上线

用老乡鸡菜谱这个案例，把完整流程梳理一下：

**第1步**：秒哒生成 Demo（约 3 分钟）

*   输入需求："老乡鸡菜谱页面，展示菜品信息"
*   生成效果：基础页面，十几道菜

**第2步**：下载代码（约 1 分钟）

*   解压文件

![](img/5537af52b69a7e9b1c585dd50c3238c8.png)

**第3步**：Claude Code 接手（约 30 分钟）

*   告诉它"分析当前代码并启动"
*   逐步优化：
    *   增加菜品数量到 50 道
    *   优化移动端显示
    *   添加搜索和筛选功能
    *   调整配色和布局

**第4步**：准备部署（下一章会讲）

**总耗时**：不到 1 小时，就有了一个可以上线的页面。

如果直接用 Claude Code 从零开始写一个 React 之类的大型前端框架，很容易出 bug，然后反复调试也调不完。之前用过 glm4.5，因为初始文档没写好，陷入死循环，改一个错误又冒出新错误，中间充满不确定性。

## 四、代码管理：Git 与 GitHub 工作流

代码写好了，下一步就是把它推送到 GitHub。如果你对 Git 和 GitHub 不太熟悉，不用担心，用最简单的方式讲清楚。

### 4.1 Git 和 GitHub 是什么？

#### Git：代码的"时光机"

从功能上看，**Git 是一个版本控制工具**，能够：

*   记录每次代码修改
*   回到任意历史版本
*   多人协作不会冲突

可以把它理解为给代码拍快照，需要时随时回退到某个版本。

#### GitHub：Git 的"云端仓库"

**GitHub 是用于代码托管的平台**，可以：

*   把本地代码上传到云端
*   在任何地方访问你的代码
*   方便和别人分享项目

**关系**：Git 是工具，GitHub 是平台。Git 管理本地代码，GitHub 存储云端代码。

#### 最常用的三条命令

虽然 Git 有很多命令，但日常用得最多的就这三个：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**好消息**：这个助手可以帮你自动执行这些命令。你只需要告诉它"推送到 GitHub"就行。

### 4.2 创建 GitHub 仓库

#### 第一步：注册 GitHub 账号

如果你还没有 GitHub 账号，先去注册：https://github.com/

**小技巧**：用 Google 账号快速登录，省去注册步骤。

![](img/b3a2a24391c986a450c3b7b5664093ab.png)

输入 Google 账号密码：

![](img/c913d4c1750d39da4a68cedb5c5a0117.png)

![](img/8f31ccddb84b4d5d825e7e7f7cdeb5af.png)

点击 "Create account" 就注册成功了：

![](img/c6eb50afcddccd6dd562e5c934f0859e.png)

#### 第二步：创建新代码库

注册成功后，点击右上角的 "+" → "New repository"：

![](img/db86576d1ac1b46dfd93de0a15249191.png)

填写仓库信息：

![](img/1c7242c418db55274c1ec176989825f9.png)

**重要配置**：

*   **Repository name**：仓库名称（用英文，比如 `lxj`）
*   **Public/Private**：选择 **Public**（公开仓库，重要！Vercel 需要）
*   **Initialize options**：全部**不勾选**（我们本地已经有代码了）

点击 "Create repository" 创建仓库。

#### 第三步：复制仓库链接

创建成功后，复制仓库地址（后面推送代码要用）：

![](img/8aad4cbd78a5f7ee4818f3f877e51be7.png)

有两种地址格式：

*   **HTTPS**：`https://github.com/你的用户名/lxj.git`
*   **SSH**：`git@github.com:你的用户名/lxj.git`

**推荐用 SSH**（配置一次，永久使用，不用每次输密码）

### 4.3 设置 SSH 密钥（绕过权限问题）

SSH 密钥就像一把"钥匙"，配置好之后，推送代码就不用每次输密码了。

#### 第一步：检查本地是否已有 SSH 密钥

打开 PowerShell（或终端），执行：

ls -la ~/.ssh

如果看到 `id_rsa` 和 `id_rsa.pub` 文件，说明已经有密钥了，可以跳到"第三步"。

如果没有，继续下一步。

#### 第二步：生成 SSH 密钥对

执行以下命令（**把邮箱替换成你的 GitHub 注册邮箱**）：

ssh-keygen -t ed25519 -C "[your_email@example.com](mailto:your_email@example.com)"

按回车接受默认设置（路径、密码都可以直接回车跳过）。

生成成功后，会在 `~/.ssh/` 目录下创建两个文件：

*   `id_ed25519`：私钥（不要泄露）
*   `id_ed25519.pub`：公钥（要添加到 GitHub）

#### 第三步：把公钥加到 GitHub

*   查看公钥内容：

cat ~/.ssh/id_ed25519.pub

复制输出的全部内容（以 `ssh-ed25519` 开头）。

*   打开 GitHub，进入 **Settings** → **SSH and GPG keys**：

![](img/375de7d5b36f4a097915441d931c18e4.png)

*   点击 "New SSH key"，粘贴公钥：

![](img/ac0d8f8fcfbabeda885551cf72d17ac0.png)

**Title**：随便起个名字（比如"我的电脑"）**Key**：粘贴刚才复制的公钥内容

点击 "Add SSH key" 保存。

#### 第四步：测试 SSH 连接

ssh -T [git@github.com](mailto:git@github.com)

如果看到类似这样的消息，说明配置成功：

![](img/8c2e78af0f84b57f59d7c73a90e329fc.png)

**避坑提示**：

*   Windows 用户注意：公钥是 `.pub` 结尾的文件，不是私钥
*   如果遇到权限问题，检查 SSH key 是否正确添加到 GitHub

### 4.4 将代码推送至 GitHub

SSH 配置好了，现在可以推送代码了。

#### 方式一：让 Claude Code 帮你推送（推荐）

这是最简单的方式，直接告诉 Claude Code：

> "初始化 git 仓库，并推送到 GitHub：[git@github.com](mailto:git@github.com):你的用户名/lxj.git"

它会自动执行：

*   `git init` - 初始化本地仓库
*   `git add .` - 添加所有文件
*   `git commit -m "..."` - 创建提交
*   `git remote add origin ...` - 关联远程仓库
*   `git push -u origin main` - 推送到 GitHub

![](img/3e486fa516300554b2d5a5bf321b4aec.png)

就是把上面这块代码拷贝直接丢给 claude code

![](img/b8995b78f766b9643519a9211619cca9.png)

#### 方式二：手动推送（了解即可）

如果你想自己动手，可以执行以下命令，只不过一般我直接丢给claude让他帮我执行：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

### 4.5 确认推送是否成功

推送成功后，刷新 GitHub 仓库页面，应该能看到你的代码文件：

**如果看到代码文件，说明推送成功了！**

![](img/b595f2b063ebd6b607ca17911d4db7d0.png)

### 4.6 常见问题排查

#### 问题1：推送时一直要输密码

**原因**：用的是 HTTPS 地址，而不是 SSH 地址。

**最初使用 github-mcp 搭建时，系统给的用的是 https，排查了好久，一头雾水，账号密码完全正确却怎么也登不上。**

**解决**：

*   检查远程仓库地址：
*   `git remote -v`
*   如果是 HTTPS 地址，改成 SSH：
*   `git remote set-url origin [git@github.com](mailto:git@github.com):你的用户名/仓库名.git`

#### 问题2：Permission denied (publickey)

**原因**：SSH 公钥没有正确添加到 GitHub。

**解决**：

*   检查公钥是否添加：GitHub Settings → SSH and GPG keys
*   重新添加公钥（按 4.3 的步骤）
*   测试连接：`ssh -T git@github.com`

#### 问题3：推送被拒绝（rejected）

**原因**：远程仓库有你本地没有的提交。

**解决**：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

### 4.7 本章总结

这一章我们完成了：

✅ 理解了 Git 和 GitHub 的关系  
✅ 创建了 GitHub 仓库  
✅ 配置了 SSH 密钥（避免每次输密码）  
✅ 成功推送代码到 GitHub  

**下一步**：把 GitHub 上的代码部署到 Vercel，让网站真正"上线"。

## 五、部署上线：Vercel 自动化部署

代码推送到 GitHub 了，但现在还只是存在云端，别人访问不了。这一章我们把代码部署到 **Vercel**，让它变成一个真正可以访问的网站。

### 5.1 选择 Vercel 的理由

市面上有很多部署平台（Netlify、GitHub Pages、Cloudflare Pages 等），为什么推荐 Vercel？

**核心优势**：

*   ✅ **完全免费**（个人项目）
*   ✅ **推送即部署**：GitHub 代码一更新，网站自动更新
*   ✅ **自动 HTTPS**：不用自己配置 SSL 证书
*   ✅ **全球 CDN**：访问速度快
*   ✅ **操作简单**：几次点击就能完成部署

简单理解：**Vercel 就是"推送代码就自动部署"的平台**，不用自己折腾服务器。

### 5.2 注册 Vercel 并绑定 GitHub

#### 第一步：用 GitHub 账号登录 Vercel

打开 Vercel 官网：https://vercel.com/

点击 "Sign Up"，选择 "Continue with GitHub"：

![](img/2cb5e6625c33c4d439ea5cdcd0b8a5a8.png)

用你的 GitHub 账号登录（依旧是用 Google 账号授权的那个）：

![](img/858b2e01ffd3f3c30c1ccbd090163de2.png)

#### 第二步：完成账号注册

手机号选中国大陆，信息填好，然后一直点“下一步”直到完成：

![](img/c9d920d7d7f67bd9370587d5389e4894.png)

#### 第三步：给 Vercel 开放 GitHub 权限

找到并点击 "Install" 或 "Authorize" 按钮：

![](img/59af103e8804df3eca43c4e332a0f14e.png)

完成身份验证：

**关键提示**：授权范围要选**所有仓库**，哪怕只包含目标仓库也可以：

![](img/e498f25c031286a57c6b1bc613e8c104.png)

这样 Vercel 才能读取 GitHub 里的代码。

### 5.3 将项目部署上线

授权完成后，就能开始发布。

#### 第一步：关联 GitHub 仓库

打开 Vercel 首页，找到 "Add New" → "Project"，也可以直接点 "Import Project"。

挑选你的代码仓库（例如 `lxj`），然后点击 "Import"：

![](img/d191cec26e8a118a32cc3d1527eb152d.png)

#### 第二步：确认部署参数

**给新手的建议**：首次部署时，所有选项先用默认值，直接点击 "Deploy"。

Vercel 会自动判断项目类型（HTML、React、Vue 等），套用默认配置即可。

#### 第三步：静候部署结束

点击 "Deploy" 之后，Vercel 就开始构建并发布，通常需要 1-3 分钟左右。

屏幕上会显示构建进度：

*   Installing dependencies...

*   Building...

*   Deploying...

### 5.4 实战：Build 报错如何排查

**我踩过的坑**：

发布时，编译阶段出错了：

![](img/94da674415cdcff9c17789f47661feb1.png)

**解决思路**

#### 第一步：抓取完整错误日志

把完整的错误信息复制下来（Vercel 会展示详细的日志）。

#### 第二步：交给 Claude Code 诊断

将报错内容粘贴给 Claude Code，并提问：

> "Vercel 部署时报这个错，能帮我看看哪里出了问题，编译失败的原因是什么吗"

建议先让 AI 把问题分析清楚，不要急着直接修改代码，先确认根源。

![](img/d0798be8429e9bb9ff2d9819e32a298f.png)

#### 第三步：挑选修复方案并改代码

Claude Code 会提供多个解决思路，其中方案 1 是它推荐的：

![](img/6ecd1244a51bfb55fe5ef95ade6b701d.png)

我直接采用了 AI 推荐的方案 1，让它修改代码并推送到 GitHub。

#### 第四步：Vercel 自动触发重新部署

重点来了：**Vercel 会实时监听 GitHub 仓库的更新**。

Claude Code 把代码修好并推到 GitHub 之后，Vercel 会立刻察觉到变动，**自动执行重新部署**！

你不需要手动点任何按钮，Vercel 会自动再次运行 build → deploy 流程。

**这就是 Vercel + GitHub 的强大之处**：代码一经更新，网站自动同步！

### 5.5 部署成功！

几分钟后，发布完成：

![](img/3be30cec2316648e3ecf14050834756e.png)

Vercel 会分配一个域名，格式如下：

你的项目名.vercel.app

比如我的：https://lxj-psi.vercel.app/

**点击链接，即可访问你的网站！**

### 5.6 Vercel 的自动化特性

发布成功后，Vercel 的自动化功能就体现出来了：

#### ① 自动重新部署

每次你把代码推到 GitHub，Vercel 会自动：

*   感知代码变动

*   重新构建项目

*   自动发布新版本

**你只需完成三步**：

1. 用 Claude Code 修改代码

2. 推送到 GitHub

3. 等几分钟，网站自动更新

#### ② 每次提交生成预览链接

每次代码提交（commit），都会产生一个独立的预览链接，方便测试新功能。

#### ③ 一键回滚历史版本

如果新版本出问题，可以一键回退到之前的任意版本。

进入 Vercel 项目页面，点击 "Deployments"，查看所有历史部署记录，选中任意一个版本，再点击 "Promote to Production" 即可回滚。

### 5.7 常见问题：手机端打不开

**现象描述**：

电脑上能正常打开 `xxx.vercel.app`，但手机一直加载不出页面。

**产生原因**：

Vercel 服务器位于国外，国内手机网络可能访问不了，或者速度非常慢。

**解决办法**：

配置自定义域名（下一章会详细说明）。

我当时也咨询了 AI，AI 的回答如下：

![](img/86120b0dd2c7ae49771807a6058d3605.png)

简单来说就是：

*   买个便宜域名（阿里云、腾讯云等）

*   把 DNS 解析指向 Vercel

*   之后就能用自己的域名访问网站了

## 六、绑定自定义域名，让网站真正上线

网站虽然已经发布，但默认域名 `xxx.vercel.app` 存在一个问题：**国内手机以及其他用户可能无法访问**。本章我们将购买一个低价域名，配置 DNS 解析，让网站真正为所有人可用。

### 6.1 为什么要绑定自定义域名？

**默认域名的不足**：

*   ❌ 服务器在国外，国内手机网络访问缓慢或无法打开

*   ❌ 域名难以记忆（由随机字符组成）

*   ❌ 缺乏专业感，看起来像临时项目

**自定义域名的优势**：

*   ✅ 可使用国内 DNS，访问速度更快

*   ✅ 域名由你自定义，好记

*   ✅ 显得更专业

**费用**：一年大约 10-50 元（.online、.top 等后缀最便宜）

### 6.2 在阿里云购买域名

我选择阿里云，理由如下：

*   支付宝可直接登录，操作方便

*   价格低廉（.online 后缀一年 14 元）

*   无需备案（只要不是 .cn 后缀）

#### 第一步：创建阿里云账号

打开阿里云官网：https://account.aliyun.com/login/login.htm

使用支付宝登录：

![](img/e5eedfe6a2e5d1c5aa4506efcfedf88e.png)

#### 第二步：查找域名服务

登录后，在顶部搜索框输入“域名”：

![](img/c9c0819ad062a254edee54f11c978a4f.png)

点击“域名注册”，我大概花了不到 20 元买了两个域名，先凑合用。

![](img/1e6cee6b9dbc270e7d02e5352c543409.png)

#### 第三步：挑选低价后缀

**重要**：不要选 `.cn` 后缀（需要备案，比较麻烦）。

推荐选择：

*   `.online`（一年 14 元）

*   `.top`（一年 10-20 元）

*   `.site`（一年 10-20 元）

输入你想要的域名前缀，比如 `huiouye`，然后挑选最便宜的后缀：

我最终选择了 `huiouye.online`，一年 14 块，主打性价比！

#### 第四步：付款并完成实名认证

点击“加入清单”→“结算”，完成支付。

**重要**：购买后需要进行**实名认证**。

点击右上角头像 → “控制台” → “域名”：

![](img/6eb9be154ce3d9af925eced4004fb7b8.png)

点击“全部域名”，系统会提示你上传身份证并填写资料。

**认证流程**（我前面忘了截图，建议大家自行操作）：

1. 上传身份证照片

2. 填写个人信息

3. 等待审核（一般几分钟到几小时）

审核通过后，域名状态变为“正常”。

**如果显示“正常”，就可以开始配置解析了。**

### 6.3 添加 DNS 解析记录

域名买好之后，需要将其“指向” Vercel，这样别人访问你的域名时，就会跳转到 Vercel 上的网站。

#### 第一步：在 Vercel 里添加域名

回到 Vercel 项目页面，点击 “Settings” → “Domains”：

![](img/b22ebbbdc57e5e2a5a6d2a5c3ac7dfc9.png)

点击 “Add Domain”：

![](img/c19233eaa840e92e94c052399c65573e.png)

输入你的域名，**格式**：`项目前缀.你的域名`

比如我的：

*   域名：`huiouye.online`

*   项目前缀：`lxj`（老乡鸡的缩写）

*   完整域名：`lxj.huiouye.online`

填写后点击 “Add”：

#### 第二步：复制 Vercel 的 CNAME 值

添加完成后，Vercel 会提示你配置 DNS，并给出一个 **CNAME 记录值**，类似这样：

cname.vercel-dns.com

**复制这个值**（后面要用）：

![](img/6867f0b7c5baa685661bf0afb3162cfe.png)

#### 第三步：在阿里云后台添加解析

回到阿里云控制台，点击域名后面的 “解析”：

![](img/8018483954f91041c97eedb49398341a.png)

点击 “添加记录”，填写以下信息：

| 配置项 | 填写内容 | 说明 |
| --- | --- | --- |
| 记录类型 | CNAME | 固定选择 CNAME |
| 主机记录 | lxj | 你的项目前缀 |
| 解析线路 | 默认 | 保持默认 |
| 记录值 | [cname.vercel-dns.com](http://cname.vercel-dns.com) | 从 Vercel 复制的值 |
| TTL | 10分钟 | 保持默认 |

填写完成后点击 “确定”。

#### 第四步：等待解析生效

DNS 配置需要一段时间才能生效，一般 **5-30 分钟**。

回到 Vercel，等待它自动刷新状态：

![](img/b351163e24efb43523b983013471daf4.png)

当 Vercel 显示 “ValidConfiguration” 或出现打勾 ✅，说明配置成功。

#### 第五步：用浏览器打开域名

在浏览器输入完整域名，例如：

https://lxj.huiouye.online/

**成功！网站能正常访问了！**

**最关键的是**：现在用手机也能正常打开了！

### 6.4 DNS 原理快速讲解

可能有些同学不太理解 DNS 配置的原理，我简单解释一下。

#### DNS 是什么？

**DNS** 就像“电话簿”，负责把域名（lxj.huiouye.online）转换成服务器地址。

当用户访问你的域名时：

1. 浏览器问 DNS：“lxj.huiouye.online 在哪里？”

2. DNS 回答：“去 Vercel 的服务器找”

3. 浏览器访问 Vercel 服务器，显示网站

#### CNAME 记录是什么？

**CNAME** 就是“别名”，把你的域名指向另一个域名。

你的域名（lxj.huiouye.online）

↓ CNAME 指向

Vercel 域名（cname.vercel-dns.com）

↓ 最终访问

Vercel 服务器（你的网站）

#### 为什么前缀很重要？

因为你可能有多个项目，都共用同一个域名：

*   `lxj.huiouye.online` → 老乡鸡菜谱

*   `blog.huiouye.online` → 个人博客

*   `demo.huiouye.online` → 其他项目

前缀可以用来区分不同项目。

### 6.5 问题排查指南

#### 问题一：DNS 迟迟不生效

**原因**：DNS 传播需要时间。

**解决方法**：

1. 等待 10-30 分钟

2. 清除浏览器缓存（Ctrl + Shift + Delete）

3. 用手机 4G 网络测试（不走本地缓存）

#### 问题二：域名访问显示 404

**原因**：DNS 配置错误，或者 Vercel 项目没有正确部署。

**解决方法**：

1. 检查 CNAME 记录值是否正确

2. 检查 Vercel 项目是否部署成功，查看 log 日志

3. 在 Vercel 的 Domains 页面查看状态

### 6.6 本章小结

本章我们完成了：

✅ 购买了便宜的域名（阿里云）

✅ 配置了 DNS 解析（CNAME 记录）

✅ 成功访问自定义域名

✅ 手机也能正常打开网站

**完整流程回顾**：

1. 用 Claude Code 开发项目

2. 推送到 GitHub

3. Vercel 自动部署

4. 配置自定义域名

5. 网站真正“上线”

**现在你的项目已经完全上线了！**

*   可以分享给朋友：`https://lxj.huiouye.online/`

*   手机电脑都能访问

*   代码一更新，网站自动更新

**至此，从开发到部署的完整流程就走通了！**

## 七、结语：AI 编程目前处于什么水平？

### 7.1 AI 编程能力等级：当前身处 L2 阶段

听孟建老师说，如果用自动驾驶来类比，AI 编程也可以分级：

*   **L1 阶段**：AI 只能生成代码片段，需要大量人工干预，就像个“代码补全工具”

*   **L2 阶段**：用自然语言描述需求，AI 能生成完整代码，但需要人工审查调整（← **我们现在这里** ）

*   **L3 阶段**：AI 能自主开发，从设计架构到测试优化全流程搞定，人的角色可能只剩下“提需求”（说不定再过几年就会到来）

**我这个月的真实体验**：

现在确实处于 L2 阶段，Claude Code 能帮你完成 **80-90% 的工作**，但剩下的 10-20% 还需要你的判断力。

例如：

*   AI 生成的代码有时会出 bug，你需要能看出哪里不对

*   遇到“改一个 bug，出现新 bug”的死循环，你需要知道什么时候该打断 AI

*   项目架构设计，还是需要人来把关

有趣的是，Claude 公司自己公开过：**他们内部 90% 的代码都是 AI 写的**。这说明什么？AI 编程不是未来，是现在。

但同时也说明，那剩下的 10-20%，依然需要人。

### 7.2 与 AI 高效协作的三条准则

这个月我学到最重要的一点：**跟 AI 说话，和跟人说话不一样。**

#### 准则 1：明确性 - 别让 AI 猜

❌ **错误示范**：

> "帮我做个菜谱页面"

✅ **正确示范**：

> "做一个老乡鸡菜谱页面，包含：顶部导航（显示 logo + 标题）、主内容区（卡片式布局，每个卡片包含菜名、价格、图片）、底部版权信息，整体配色用红色 + 白色。"

**为什么？** AI 不会读心术，你越清晰，它越不会跑偏。你以为他以为你以为他知道，实际上不知道，不在一个水平上，就会有偏差，有偏差就会有 bug 哈哈哈

#### 准则 2：上下文 - 第一句话最重要

❌ **错误示范**：

> "加个搜索功能"

✅ **正确示范**：

> "我现在有个老乡鸡菜谱页面（50 道菜品），想加个搜索功能，用户输入菜名关键词，实时过滤卡片。"

**为什么？** 第一句话没说清楚，后续十几句都在纠偏。我就吃过这个亏，有一次没说清楚背景，AI 理解偏了，改了半天才发现方向错了。

#### 准则 3：KISS（Keep It Simple, Stupid）- 一次只做一件事

❌ **错误示范**：

> "帮我加搜索、优化样式、修复 bug、加个分享按钮"

✅ **正确示范**：

> "先帮我加搜索功能，其他功能我们一个个来。"

**为什么？** 任务太多，AI 容易顾此失彼。我之前就吃过亏，让 AI 一次改 5 个地方，结果改崩了，还不如分步骤来。

### 7.3 AI 编程的门槛和机遇

#### 老实说，AI 编程不是万能的

这个月我遇到过好几次“AI 死循环”：

*   改一个 bug，出现新 bug

*   再改新 bug，旧 bug 又回来了

*   来回折腾半小时，还不如自己手动改

**所以复杂项目还是有门槛的。** 你需要：

*   判断 AI 生成的代码对不对

*   至少能读懂代码，知道问题出在哪

*   知道什么时候该打断 AI，别让它继续瞎改

#### 但机遇是真实的

**GitHub 的数据**：AI 辅助编程让开发效率提升了 88%。

**我的体验**：这个月做了好几个小项目（老乡鸡菜谱、个人主页、工具页面），如果没有 Claude Code，我一个都做不出来。以前想做个网站，光是环境配置就能劝退我，现在从想法到上线，1 小时搞定。

**关键是**：AI 降低了门槛，但没有消除门槛。

*   你还是要会提需求（清晰、明确、有上下文）

*   你还是要能判断对错（AI 生成的代码不一定对）

# Claude Code 一个月踩坑实录：从配置地狱到项目上线

想入门 AI 编程，并不需要计算机专业背景。搞懂 Git 基础和部署原理就够了，而现在的门槛比以前低多了。如果你也想试试，此刻正处于 L2 阶段的黄金窗口期，来得及学。

这篇内容能帮你攻克三件事：搞定环境配置（解决“能不能用”）、理顺开发流程（解决“怎么用”）、完成部署上线（解决“能不能给别人看”）。

## 我的真实经历：从不习惯到越来越顺手

我是XXX，长期关注 AI 编程和智能体。上个月参加 AI 编程训练营，主力工具是 Claude Code。在此之前，我一直在用 Cline 和 Cursor，手都生得很。突然切换到 Claude Code，无论是编辑器习惯还是命令行操作，都让我觉得很别扭，甚至一度想放弃。

本文是我本月的完整踩坑复盘。如果你也在学习 AI 编程，或正在和 Claude Code“搏斗”，希望我的经验能帮你避开一些坑。文章涵盖环境搭建、多模型快速切换、MCP 插件使用、Git 基础，以及 GitHub + Vercel 自动部署和域名配置。

## 最初最让我头疼的三个问题

刚开始用 Claude Code 的那几天，主要被三个痛点折磨：

**第一，MCP 配置很恶心。**  
在 Cline 和 Cursor 里，配置 MCP 只需把服务器文件丢进去就行。但 Claude Code 让我一头雾水：配置文件该放哪里？`claude mcp add` 命令该怎么用？让 AI 自动生成配置反而报错不断，折腾了好几天才勉强搞定。

**第二，切换模型简直是噩梦。**  
我手头有 GLM、DeepSeek、Kimi 和 AnyRouter 等多个接口。每次更换模型都要手动改环境变量，涉及 `ANTHROPIC_BASE_URL`、`ANTHROPIC_AUTH_TOKEN`、`ANTHROPIC_MODEL` 等三四处。稍不注意只改了网址却漏了 token，就会长时间报错，排查起来非常费劲。

**第三，整体使用感反直觉。**  
文档不够清晰，许多操作必须靠命令行完成，报错信息晦涩难懂，甚至不知道图片该怎么粘贴（后来才发现按 Alt+V 即可）。

## 转机：用别名配置，体验瞬间丝滑

转折点出现在我看志辉大佬直播片段时。他提到了使用别名配置的思路，虽然没有详细展开，但我把截图交给 AI 分析，终于明白可以通过别名来解决模型切换问题。

于是我让 Claude Code 帮我搭建了一套别名方案，常用命令如下：
- `cc`：启动原生 Claude
- `c-glm`：切换到 GLM
- `c-deepseek`：切换到 DeepSeek
- `c-kimi`：切换到 Kimi
- `c-anyrouter`：切换到 AnyRouter

配置完成后，切换模型只需一条命令，使用体验立刻变得顺畅很多。

### 7.4 新手指南：把握当前的机遇期

若你也想尝试 AI 编程，以下是我的建议：

*   **先从小项目切入**：不要一开始就打算做复杂系统，先试着做个菜谱页、个人简历或简单博客。

*   **完整体验一次开发链路**：按“环境配置 → 开发 → 部署 → 上线”的顺序走一遍，建立整体概念。

*   **别怕踩坑**：我本月遇到了无数问题，但每个问题都让我学到了新东西。报错不是失败，而是学习的机会。

*   **抓住眼下的窗口期**：现在是 L2 阶段，还有时间学习和适应，别犹豫。

**最重要的是**：动手去做。

不要只停留在“看懂了”的层面，而要真正“用起来”。技术的价值在于解决实际问题。你已经拥有了完整的工具链，去创造些有趣的东西吧！

## 从零开始搭建环境

**第一步：安装 Node.js**  
Claude Code 依赖 Node.js 运行，建议下载 LTS 长期支持版，更稳定。安装过程一直点“下一步”，保持默认选项即可。安装完成后，在 PowerShell 或终端输入版本查询命令，出现版本号说明成功。

**第二步：安装 Claude Code**  
使用以下命令进行全局安装（使用国内镜像源，下载速度更快）：

```bash
npm install -g @anthropic-ai/claude-code --registry=https://registry.npmmirror.com
```

**第三步：配置 PowerShell，实现一键切换模型**  
核心思路是在 PowerShell 配置文件中写入函数，调用时临时设置环境变量，互不干扰，不影响全局设置。

1. **创建配置文件**  
   打开 PowerShell，执行 `$PROFILE` 查看路径。如果文件不存在，手动创建：
   ```powershell
   if (!(Test-Path $PROFILE)) {
       New-Item -Path $PROFILE -Type File -Force
       Write-Host "配置文件已创建：$PROFILE" -ForegroundColor Green
   }
   ```

2. **编辑配置文件**  
   执行 `notepad $PROFILE` 用记事本打开，将以下函数代码复制进去，并把引号里的 token 替换成你自己的：
   ```powershell
   # 定义快捷启动命令

   function cc {
       claude --dangerously-skip-permissions $args
   }

   # 切换到智谱 GLM
   function c-glm {
       $env:ANTHROPIC_BASE_URL = "https://open.bigmodel.cn/api/anthropic"
       $env:ANTHROPIC_AUTH_TOKEN = "你的GLM_token"
       $env:ANTHROPIC_MODEL = "glm-4.5"
       claude --dangerously-skip-permissions $args
   }

   # 切换到 DeepSeek
   function c-deepseek {
       $env:ANTHROPIC_BASE_URL = "https://api.deepseek.com/anthropic"
       $env:ANTHROPIC_AUTH_TOKEN = "你的DeepSeek_token"
       $env:ANTHROPIC_MODEL = "deepseek-chat"
       $env:ANTHROPIC_SMALL_FAST_MODEL = "deepseek-chat"
       claude --dangerously-skip-permissions $args
   }

   # 切换到 Kimi
   function c-kimi {
       $env:ANTHROPIC_BASE_URL = "https://api.moonshot.cn/anthropic"
       $env:ANTHROPIC_AUTH_TOKEN = "你的Kimi_token"
       $env:ANTHROPIC_MODEL = "kimi-k2-turbo-preview"
       $env:ANTHROPIC_SMALL_FAST_MODEL = "kimi-k2-turbo-preview"
       claude --dangerously-skip-permissions $args
   }

   # 切换到 AnyRouter 中转
   function c-anyrouter {
       $env:ANTHROPIC_BASE_URL = "https://你的AnyRouter地址"
       $env:ANTHROPIC_AUTH_TOKEN = "你的AnyRouter_token"
       claude --dangerously-skip-permissions $args
   }

   # 重新加载配置
   function reload-profile {
       . $PROFILE
       Write-Host "PowerShell 配置已重新加载！" -ForegroundColor Green
   }
   ```

3. **重新加载配置**  
   保存记事本后，回到 PowerShell 执行 `. $PROFILE` 让配置生效。

4. **验证是否成功**  
   分别测试 `cc --help`、`c-glm --help`、`c-deepseek --help`、`c-kimi --help`、`c-anyrouter --help`。看到帮助信息即说明配置成功。

配置完成后，切换模型只需：
```powershell
c-glm
c-deepseek
c-kimi
c-anyrouter
```

## 额外技巧：OpenAI Codex 与低成本获取额度

如果你使用的是 AnyRouter 这类中转平台，很多还支持配置 OpenAI Codex（代码补全工具）。直接把配置页面截图发给 Claude Code，让它帮你一键安装，非常轻松。

关于低成本获取模型额度：AnyRouter 目前需要教育邮箱注册，可以在闲鱼花约 9.9 元买一个，大约能获得 125 美元额度，每天登录还送 25 美元。我还编写了 RPA 脚本每天自动领取，白嫖真香。

注册链接：https://anyrouter.top/register?aff=tDDV

## 扩展能力：实用 MCP 插件推荐

MCP（模型上下文协议）相当于给 Claude Code 安装插件，让它能够调用外部工具。下面列几个我觉得好用的 MCP，直接复制命令执行即可：

1. **Playwright MCP（浏览器自动化）**  
   `claude mcp add playwright -s user -- cmd /c npx @playwright/mcp@latest`  
   用途：让 Claude Code 自动操作浏览器，进行网页测试、截图和模拟用户行为。

2. **Context7 MCP**  
   `claude mcp add context7 -s user -- npx -y @upstash/context7-mcp@latest`  
   用途：从源头获取最新、指定版本的文档和代码示例，帮助 Claude Code 更精准理解需求。

3. **Chrome MCP（Chrome 浏览器集成）**  
   需要 Node.js ≥ 18.19.0 和 Chrome/Chromium 浏览器。步骤包括全局安装 `mcp-chrome-bridge`、下载 Chrome 扩展并加载到开发者模式，最后在 Claude Code 中添加 SSE 传输配置。  
   用途：直接复用已打开的浏览器会话，无需重新登录，资源占用更低、启动更快。

4. **Firecrawl MCP（网页爬虫）**  
   `claude mcp add firecrawl -s user -e FIRECRAWL_API_KEY=fc-YOUR_API_KEY -- npx -y firecrawl-mcp`  
   用途：爬取网页内容并提取信息。API Key 可在火爬官网免费注册获取。

### 7.5 接下来的学习计划

本文是我第一阶段的学习复盘。接下来我会继续深入：

- 更复杂的项目开发（带后端、带数据库）
- 更多 AI 编程工具的横向对比和实战使用
- AI 工具站出海相关探索

如果你也在学 AI 编程，欢迎随时交流，我们一起进步。

---

*这是我本月 AI 编程学习的一次完整复盘，希望能帮到同样在路上的你。*

# 低代码出 Demo，Claude Code 细化，Vercel 一键发布

动手写代码前，先确认开发环境没问题：

环境自查清单，请逐一核对：

- 执行 `claude --version` 能看到版本，Claude Code 已就绪
- `$PROFILE` 能输出 PowerShell 配置文件路径，说明 profile 已创建
- 运行 `cc --help` 有返回，别名函数已写入
- `c-glm`、`c-deepseek` 等模型切换命令正常
- 发一条简单对话测试，确认 Token 配置无误

如果以上全部完成，恭喜你，最头疼的环境配置已经过去。

之后切换模型只需一行命令，整体体验会顺畅很多。

---

## 三、快速上手：低代码出原型，AI 编程深度改

环境配好之后，就进入实际开发环节。

本章我想分享一套自己摸索的“野路子”，把 AI 编程和 AI 智能体结合：先用低代码平台快速生成 Demo，再交给 Claude Code 二次开发。虽然听起来有点非主流，但在实战中很管用，特别是当你还不确定最终要做什么的时候。

### 3.1 从零写代码的常见坑

要用 Claude Code 从零开始搞一个项目，通常走的是这个套路：

先写需求，生成 md 文档 → 由 Claude Code 从头码代码 → 反复调整、打磨 → 最终完成

痛点在哪里？

- 耗 Token 多：初始化项目（建文件夹、搭环境）虽然乏味，却非常烧 Token
- 需求模糊很受罪：脑子里没个明确图景，不知道成品长什么样，反复改方向，时间全浪费了
- 验证想法慢：想看效果，得等很久

举例：我曾想做个“老乡鸡菜谱”页面，可心里没底该做成啥样。跟 Claude Code 描述了半天，出来的效果不合意，又改了好几轮，Token 烧了一大笔，最后依然不满意。

### 3.2 新思路：低代码平台 + Claude Code 联手

后来我想到一个法子：先用低代码平台（秒哒、Coze 空间等）快速跑出一个 Demo，把代码下载下来，再交给 Claude Code 做二次开发。

具体路径：

1. 用低代码平台快速生成 Demo
2. 下载代码，先看效果
3. 交给 Claude Code 接手，继续优化

好处有哪些？

- 见效快：低代码平台几分钟就能出页面，直观
- 省 Token：有了现成框架，Claude Code 不用从零开始写
- 需求更清晰：看完 Demo 之后，你才清楚到底该改什么

下面用个真实案例演示一下。

### 3.3 实战：秒哒智能体做老乡鸡菜谱

第一步：用秒哒生成 Demo

我挑的是秒哒智能体（https://www.miaoda.cn/），它能帮我把提示词优化一下。

我的需求很简单：做一个老乡鸡菜谱页面，展示几道经典菜，包含菜名、价格、图片、做法。

![秒哒生成页面示例](image.png)

秒哒会自动优化提示词，然后生成页面，大概 3-5 分钟就搞定。

生成出来的效果：
有图片、有操作步骤，甚至连烹饪小贴士都有。细节非常丰富，超出了我的预期。

![效果截图](image.png)

不过也有局限：我输入了 200 多种菜品，但平台有文字限制，最后只展示了十来道。它不适合做庞大项目，只适合简单的展示页。

已部署地址：https://app-6cxbs0ad5og1.appmiaoda.com/

第二步：把代码下载下来

秒哒生成后可以直接下载代码。

下载后的结构如下：

![代码结构截图](Rk1Wbes9JopbHzx2092c5OCMnvd.png)

里面有基础的 HTML、CSS、JS，代码质量一般，但能运行。

第三步：交给 Claude Code 优化

把项目文件夹打开，启动 Claude Code，发一条指令：

"分析当前代码并启动项目"

![Claude Code 启动截图](RfIKbSC1GommrDx7tX7cvmS5nPf.png)

Claude Code 会自动：

- 把所有文件读一遍
- 搞懂代码结构
- 启动本地服务器
- 把访问地址告诉你

之后你就能跟它对话，逐步改进：

- “把菜品增加到 50 道”
- “优化移动端显示”
- “加上搜索功能”

关键点：有了现成代码，Claude Code 不用从零写，理解成本低；你可以专注在优化上，而不是搭框架。

### 3.4 再试 Coze 空间

我也顺手试了试 Coze 空间（https://space.coze.cn/），也是个低代码平台。

体验方面：

- 支持一句话生成
- 生成速度快
- 出错了可以点“修复”，自动调整

不过问题也不少：

- 生成的代码更像“半成品”
- Bug 比秒哒多
- 需要手动改的地方更多

我猜测，秒哒内部可能集成了自动测试和调试环节，所以输出质量更稳定些。

Coze 生成的示例：https://space.coze.cn/s/9yWe64PFUM8/

### 3.5 适合什么场景？

我把这个方法的适用场景和局限性整理了一下：

✅ 适合：

- 还没想清楚需求，只有一个模糊点子
- 想先看效果，再决定怎么做
- 简单的展示型页面（菜单、作品集、个人简介）
- 没有复杂交互逻辑
- 想快速验证想法，做个 Demo 给别人看
- 不要求完美，能跑就行
- 想省 Token，避开枯燥的项目初始化
- 低代码平台免费，能省不少成本

❌ 不适合：

- 交互逻辑复杂
- 需要后端和数据库
- 状态管理复杂
- 大型项目（低代码生成的代码质量一般，项目大了理解成本反而高）
- 需求已经非常明确（这种情况直接用 Claude Code 从零写更高效，低代码生成的代码可能与你的想法不符，改起来反而麻烦）

### 3.6 我的三条建议

根据实际经验，我有三条建议：

策略一：满意度 80-90% → 下载代码，用 Claude Code 优化

如果低代码平台生成的效果已经比较符合预期，直接下载代码，交给 Claude Code 做微调即可。

策略二：满意度 50-60% → 只保留文档和原型

如果效果不理想，但里面有些点子不错，别下载代码。把页面截图保存，把截图发给 Claude Code，让它参考着从零开始写。

策略三：需求很明确 → 直接用 Claude Code

如果你已经清楚要做什么，就跳过低代码平台，直接跟 Claude Code 沟通。先让它写需求文档、规划任务清单，再动手开发。

核心原则：

低代码平台是快速原型工具，不是用于生产的；Claude Code 是深度开发工具，适合精细打磨。两者结合，效率最高。（这只是我个人的看法，随便玩玩也能结合一下。说到底还是没预算，不然直接上 Max 版了。）

### 3.7 老乡鸡菜谱项目全流程回顾

用老乡鸡菜谱项目做个总结，完整流程如下：

第一步：秒哒生成 Demo（约 3 分钟）

输入需求：“老乡鸡菜谱页面，展示菜品信息”

生成效果：基础页面，十来道菜

第二步：下载代码（约 1 分钟）

解压文件

![解压截图](CxPCb1U7RosA4cxBKkgcBhhIntg.png)

第三步：Claude Code 接手优化（约 30 分钟）

下达指令：“分析当前代码并启动项目”

接着逐步优化：

- 把菜品数量提升到 50 道
- 优化移动端显示
- 加入搜索和筛选功能
- 调整配色和布局

第四步：准备部署（下一章讲）

总耗时：不到 1 小时，就能有一个能上线的页面。

要是直接让 Claude Code 从零写个 React 这类大型前端框架，很容易出现 Bug，反复调都调不完。我之前用 glm4.5，初始文档没写好，直接陷入死循环：改一个错误，又冒出新错误，过程充满不确定性。

---

## 四、代码管理：Git + GitHub 实操流程

代码写好了，下一步就是把它推送到 GitHub。

可能有些同学对 Git 和 GitHub 不太熟悉，没关系，我用最简单的方式给你讲清楚。

### 4.1 Git 和 GitHub 分别是什么？

Git 是“代码时光机”，属于版本控制工具，能：

- 记录每次代码修改
- 回滚到任意历史版本
- 支持多人协作而不冲突

就好比给代码拍快照，想回到哪个时间点都行。

GitHub 是 Git 的“云盘”，是个代码托管平台，能：

- 把本地代码传到云端
- 随时随地访问自己的代码
- 方便与他人共享项目

简单说：Git 是工具，GitHub 是平台。Git 管本地，GitHub 存云端。

日常最常用的 Git 命令就这三个：

好消息是：Claude Code 可以帮你自动执行这些命令，你只需告诉它“推送到 GitHub”即可。

### 4.2 新建 GitHub 仓库

第一步：注册 GitHub 账号

如果你还没 GitHub 账号，先去注册：https://github.com

有个小技巧：直接用 Google 账号登录，省掉注册流程。

![Google 登录截图](OTqcb58i8oPVZhxQ864cPjhdn3d.png)

输入 Google 账号密码：

![输入密码截图](B94tbOUqQoemFwx65XIchCtFnWk.png)

![授权页面截图](UfNrbhL4GoAvyIxzTKUcVTBanOd.png)

点击“Create account”就完成了注册：

![注册成功截图](image.png)

第二步：创建新仓库

注册好后，点击右上角的“+”，选择“New repository”：

![新建仓库入口](image.png)

填写仓库信息：

![填写仓库信息](image.png)

关键配置项：

- Repository name：仓库名，用英文（例如 lxj）
- Public/Private：选 Public（公开仓库很重要，Vercel 需要）
- Initialize options：全不勾选（因为本地已经有代码了）

点击“Create repository”创建仓库。

第三步：复制仓库地址

创建成功后，复制仓库地址，稍后推送代码会用到：

![复制地址](TRW8b4uzmo7pSqxrC4XcgsJwnpa.png)

地址有两种格式：

- HTTPS：https://github.com/你的用户名/lxj.git
- SSH：git@github.com:你的用户名/lxj.git

推荐 SSH，配置一次就能长期使用，以后不用每次输密码。

### 4.3 配置 SSH 密钥（绕过权限问题）

SSH 密钥就像一把“钥匙”，设置好之后，推送代码就不用反复输入密码了。

第一步：检查是否已有 SSH 密钥

打开 PowerShell（或终端），运行：

```bash
ls -la ~/.ssh
```

如果看到了 id_rsa 和 id_rsa.pub，说明已经有密钥，可以跳到第三步。没有的话继续往下。

第二步：生成 SSH 密钥

执行下面的命令（把邮箱换成你 GitHub 注册用的邮箱）：

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

一直按回车接受默认设置（路径和密码都可跳过）。

生成后，~/.ssh/ 目录下会多出两个文件：

- id_ed25519：私钥，千万别泄露
- id_ed25519.pub：公钥，要添加到 GitHub

第三步：把公钥加到 GitHub

查看公钥内容：

```bash
cat ~/.ssh/id_ed25519.pub
```

复制全部输出内容（以 ssh-ed25519 开头）。

打开 GitHub，进入 Settings → SSH and GPG keys：

![SSH 设置入口](EVH8bNaaPoqK3bx88PqcbqZynVh.png)

点击“New SSH key”，粘贴公钥：

![添加密钥](IpWlbg5JYoje5Bxzf3vcjkTln1g.png)

Title：随便起个名字（比如“我的电脑”）

Key：粘贴刚才复制的公钥内容

点击“Add SSH key”保存。

第四步：测试连接

```bash
ssh -T git@github.com
```

如果看到类似提示，就说明配置成功了：

![测试成功](INePbKsL8oxSYUxYpsQcE2W4nbe.png)

避坑提醒：

- Windows 用户注意：要复制的是 .pub 结尾的公钥文件，不是私钥
- 遇到权限问题，检查 SSH key 是否正确添加到了 GitHub

### 4.4 把代码传上 GitHub

SSH 配好之后，就可以推代码了。

方式一：让 Claude Code 帮你推送（推荐）

这是最简单的做法，直接对 Claude Code 说：

“初始化 git 仓库，并推送到 GitHub：git@github.com:你的用户名/lxj.git”

Claude Code 会自动完成：

- git init：初始化本地仓库
- git add .：添加所有文件
- git commit -m "..."：创建提交
- git remote add origin ...：关联远程仓库
- git push -u origin main：推送到 GitHub

![Claude Code 推送截图](S6QdbFrxjowJiFxoS05ck1xYnIh.png)

也就是把上面这段内容直接复制，发给 Claude Code 就行。

![粘贴命令截图](CpbhbyDwsozmI6xy60acs8dPnVf.png)

方式二：手动推送（了解即可）

如果你想亲自动手，可以执行下面这些命令（不过我一般还是直接交给 Claude Code）：

```bash
# 1. 初始化 git 仓库
git init

# 2. 添加所有文件到暂存区
git add .

# 3. 创建提交（记录快照）
git commit -m "初始版本：老乡鸡菜谱页面"

# 4. 关联远程仓库（只需执行一次）
git remote add origin git@github.com:你的用户名/lxj.git

# 5. 推送到 GitHub
git push -u origin main
```

### 4.5 确认推送成果

推送完成后，刷新 GitHub 仓库页面，应该能看到自己的代码文件了：

![GitHub 页面](image.png)

只要看到代码文件，就说明推送成功。

### 4.6 遇到问题怎么办

问题 1：推送时老是要输密码

原因：使用的是 HTTPS 地址，而不是 SSH 地址。

我最初用 github-mcp 搭建时，配的是 HTTPS，排查了半天，账号密码都对就是登不上，搞得一头雾水。

解决办法：

检查远程仓库地址：

```bash
git remote -v
```

如果是 HTTPS 地址，改成 SSH：

```bash
git remote set-url origin git@github.com:你的用户名/仓库名.git
```

问题 2：Permission denied (publickey)

原因：SSH 公钥没有正确添加到 GitHub。

解决：

- 检查公钥是否已添加：进入 GitHub Settings → SSH and GPG keys
- 按照 4.3 的步骤重新添加公钥
- 测试连接：`ssh -T git@github.com`

问题 3：推送被拒绝（rejected）

原因：远程仓库里有本地没有的提交。

解决：

```bash
# 先拉取远程代码
git pull origin main --rebase

# 再推送
git push origin main
```

### 4.7 本章小结

本章我们搞定了：

- ✅ 搞清 Git 和 GitHub 的关系
- ✅ 新建 GitHub 仓库
- ✅ 配置 SSH 密钥（以后不用每次输密码）
- ✅ 把代码成功推到 GitHub

下一步：把 GitHub 上的代码部署到 Vercel，让网站真正能访问。

---

## 五、部署上线：Vercel 自动化部署

代码推送到 GitHub 了，但现在还只是存在云端，别人访问不了。

这一章我们把代码部署到 Vercel，让它变成一个真正可以访问的网站。

### 5.1 为何推荐 Vercel？

市面上有不少部署平台（Netlify、GitHub Pages、Cloudflare Pages 等等），我为什么推荐 Vercel？

核心优势：

- 完全免费（个人项目）
- 推送即部署：GitHub 代码一更新，网站自动跟着更新
- 自动 HTTPS：无需自己配 SSL 证书
- 全球 CDN：访问速度快
- 操作简单：几次点击就能部署完成

简单说，Vercel 就是“推代码就自动部署”的平台，不用自己折腾服务器。

### 5.2 注册 Vercel 并绑定 GitHub

第一步：用 GitHub 账号登录 Vercel

打开 Vercel 官网：https://vercel.com

点击“Sign Up”，选择“Continue with GitHub”：

![GitHub 登录](IjkibGOgToX1JEx8ific49LAnIf.png)

用 GitHub 账号登录（同样是用 Google 账号授权的那个）：

![Google 授权](OVhRbYXwuoA0nyxzZvucXHU7nKe.png)

第二步：完成注册

选中国电话，填好信息，一路下一步即可：

![注册信息](WW1ibxSCDotGTcxXVx8ckn7inPd.png)

第三步：授权 Vercel 访问 GitHub

点击“Install”或“Authorize”：

![授权入口](MePVb22gIoAYGrxJsIbcoOO8n5d.png)

授权认证一下：

重要：要选择授权全部仓库，或者至少包含你的项目仓库：

![选择仓库](UVa0bOV8coaXr3x6HyZcCM2Knuf.png)

这样 Vercel 才能读取你的 GitHub 代码。

### 5.3 把项目部署上去

授权完成后，就可以开始部署了。

第一步：导入项目

在 Vercel 首页，点击“Add New” → “Project”，或直接点“Import Project”。

选择自己的项目仓库（例如 lxj），点击“Import”：

![Import 项目](J1X9bxebjoCtr7xK4Phc7ZbnnZd.png)

第二步：配置部署设置

新手建议：第一次部署，所有设置保持默认，直接点“Deploy”。

Vercel 会自动识别项目类型（HTML、React、Vue 等），并套用默认配置。

第三步：等待部署完成

点击 Deploy 后，Vercel 开始构建和部署，大概需要 1-3 分钟。

你会看到部署进度：

Installing dependencies...

Building...

Deploying...

### 5.4 实战：构建报错如何处理

我遇到的问题：

部署时，build 阶段编译报错了：

![Build 报错](A4WpblyMRoux0fx32LrcWnrWnef.png)

怎么解决？

第一步：复制报错信息

把完整的报错日志复制下来（Vercel 会显示详细的 log）。

第二步：让 Claude Code 分析

把报错信息贴给 Claude Code，问：

“Vercel 部署时遇到这个错误，请帮我分析哪里出了问题，编译为什么报错？”

意思就是让它先分析，不要直接动手改代码，先把问题定位清楚。

# AI 编程上线实录：一个网站如何从零部署并对外开放

想看 AI 是如何帮一站点从开发到正式上线的？这篇复盘把整条链路梳理了一遍，从代码修复到域名绑定，每一步都有记录，供后续操作参考。

## 第三步：按 AI 推荐方案修复代码

Claude Code 会列出几个修复选项，其中第一个是它主推的方案。我直接采用了这个推荐方案，让 AI 修改代码，并推送到 GitHub。

## 第四步：Vercel 自动触发重新部署

关键点：Vercel 会监控 GitHub 仓库的变化。Claude Code 把代码推送到 GitHub 后，Vercel 会自动检测到变化，自动重新部署！不需要手动点击任何按钮，Vercel 会自己重新跑一遍 build → deploy 流程。这就是 Vercel + GitHub 的强大之处：代码一更新，网站自动更新！

### 5.5 部署完成，获取站点地址

几分钟后，部署成功。Vercel 会给你一个域名，格式是：你的项目名.vercel.app。比如我的是：https://lxj-psi.vercel.app/。点击链接，就能看到你的网站了！

### 5.6 Vercel 的自动化优势

部署成功后，Vercel 的自动化能力就体现出来了：

1. **自动部署**
   每次推送代码到 GitHub，Vercel 会自动检测变化、重新构建项目、自动部署新版本。你只需要用 Claude Code 修改代码、推送到 GitHub、等几分钟，网站自动更新。

2. **预览链接**
   每次提交（commit）都会生成一个独立的预览链接，方便测试新功能。

3. **回滚功能**
   如果新版本有问题，可以一键回滚到之前的任何版本。在 Vercel 项目页面，点击 "Deployments"，可以看到所有历史部署，点击任意一个，再点击 "Promote to Production" 就能回滚。

### 5.7 手机端访问不了的问题

问题描述：电脑上能正常访问 xxx.vercel.app，但手机打开一直加载不出来。

原因：Vercel 的服务器在国外，国内手机网络可能无法访问（或者非常慢）。

解决方案：配置自定义域名（下一章会讲）。

我当时也问了 AI，AI 给的答案：

买个便宜的域名（阿里云、腾讯云），配置 DNS 解析到 Vercel，这样就能用自己的域名访问了。

---

## 六、绑定自定义域名，让站点对外开放

现在网站虽然部署成功了，但 xxx.vercel.app 这个域名有个问题：国内手机以及别人可能访问不了。这一章我们买个便宜的域名，配置 DNS 解析，让网站真正能被所有人访问。

### 6.1 为什么要用自己的域名？

Vercel 默认域名的问题：

❌ 服务器在国外，国内手机网络访问慢或打不开

❌ 域名不好记（一串随机字符）

❌ 不够专业（看起来像临时项目）

自定义域名的好处：

✅ 可以用国内 DNS，访问更快

✅ 域名自己定，好记

✅ 显得更专业

成本：一年 10-50 元（.online、.top 等后缀最便宜）

### 6.2 在阿里云购买域名

我用的是阿里云，因为：

支付宝直接登录，方便

价格便宜（.online 后缀一年 14 元）

不需要备案（只要不是 .cn 后缀）

第一步：注册阿里云，支付宝登录。

第二步：搜索"域名"，点击"域名注册"。我20块不到买了2个域名，先凑合用。

第三步：选择便宜的后缀。重要：别选 .cn 后缀（需要备案，麻烦）。推荐：

.online（一年 14 元）

.top（一年 10-20 元）

.site（一年 10-20 元）

输入域名前缀，比如 huiouye，然后找最便宜的后缀：我选的是 huiouye.online，一年 14 块，主打性价比！

第四步：购买并实名认证。点击"加入清单"→"结算"，完成支付。购买后需要实名认证。点击右上角头像 → "控制台" → "域名" → "全部域名"，上传身份证和填写资料，等待审核（一般几分钟到几小时）。审核通过后，域名状态变成"正常"，就可以开始配置了。

### 6.3 配置域名解析

现在域名买好了，需要把它"指向" Vercel，这样别人访问你的域名时，就会跳转到 Vercel 上的网站。

第一步：在 Vercel 添加域名。回到 Vercel 项目页面，点击 "Settings" → "Domains"，点击 "Add Domain"，输入域名，格式：项目前缀.你的域名。比如我的：域名：huiouye.online，项目前缀：lxj，完整域名：lxj.huiouye.online。填写后点击 "Add"。

第二步：复制 Vercel 提供的 DNS 配置。添加后，Vercel 会提示配置 DNS，给你一个 CNAME 记录值，类似：cname.vercel-dns.com。复制这个值。

第三步：在阿里云添加 DNS 记录。回到阿里云控制台，点击域名后面的 "解析"，点击 "添加记录"，填写信息，点击 "确定"。

第四步：等待 DNS 生效。DNS 配置需要一段时间才能生效，一般 5-30 分钟。回到 Vercel，等它自动刷新状态。当 Vercel 显示 "Valid Configuration" 或打勾 ✅，说明配置成功了。

第五步：访问你的域名。在浏览器输入完整域名，比如：https://lxj.huiouye.online/。成功！网站能正常访问了！最关键的是：现在用手机也能正常打开了！

### 6.4 DNS 配置原理

什么是 DNS？DNS 像"电话簿"，把域名（lxj.huiouye.online）翻译成服务器地址。当用户访问你的域名时：浏览器问 DNS："lxj.huiouye.online 在哪里？" DNS 回答："去 Vercel 的服务器找" 浏览器访问 Vercel 服务器，显示网站。

什么是 CNAME 记录？CNAME 就是"别名"，把你的域名指向另一个域名。你的域名（lxj.huiouye.online）→ CNAME 指向 → Vercel 域名（cname.vercel-dns.com）→ 最终访问 → Vercel 服务器（你的网站）。

为什么要加前缀（lxj）？因为你可能有多个项目，都用同一个域名：lxj.huiouye.online → 老乡鸡菜谱，blog.huiouye.online → 个人博客，demo.huiouye.online → 其他项目。前缀可以区分不同项目。

### 6.5 常见问题排查

问题1：DNS 一直不生效。原因：DNS 传播需要时间。解决：等待 10-30 分钟，清除浏览器缓存（Ctrl + Shift + Delete），用手机 4G 网络测试。

问题2：访问域名显示 404。原因：DNS 配置错误，或者 Vercel 项目没有正确部署。解决：检查 CNAME 记录值，检查 Vercel 项目部署和 log 日志，查看 Domains 页面状态。

### 6.6 本章小结

这一章我们完成了：

✅ 购买了便宜的域名（阿里云）

✅ 配置了 DNS 解析（CNAME 记录）

✅ 成功访问自定义域名

✅ 手机也能正常打开网站了

完整流程回顾：用 Claude Code 开发项目 → 推送到 GitHub → Vercel 自动部署 → 配置自定义域名 → 网站真正"上线"。

现在你的项目已经完全上线了！可以分享给朋友：https://lxj.huiouye.online/，手机电脑都能访问，代码一更新，网站自动更新。至此，从开发到部署的完整流程就走通了！

---

## 七、结语：AI 编程，我们现在处于哪个阶段？

### 7.1 AI 编程能力等级：目前在 L2 阶段

听孟建老师说的，如果用自动驾驶来类比，AI 编程也可以分级：

L1 阶段：AI 只能生成代码片段，需要大量人工干预，就像个"代码补全工具"

L2 阶段：用自然语言描述需求，AI 能生成完整代码，但需要人工审查调整（← 我们现在这里）

L3 阶段：AI 能自主开发，从设计架构到测试优化全流程搞定，人的角色可能只剩下"提需求"（说不定再过个几年就到来）

我这一个月的真实体验：现在确实是 L2 阶段，Claude Code 能帮你完成 80-90% 的工作，但剩下的 10-20% 需要你的判断力。

比如：AI 生成的代码有时会出 bug，你需要能看出来哪里不对；遇到"改一个 bug，出现新 bug"的死循环，你需要知道什么时候该打断 AI；项目架构设计，还是需要人来把关。

有意思的是，Claude 公司自己公开过：他们内部 90% 的代码都是 AI 写的。这说明什么？AI 编程不是未来，是现在。但同时也说明，那剩下的 10-20%，依然需要人。

### 7.2 与 AI 高效协作的三个原则

这一个月我学到最重要的一点：跟 AI 说话，和跟人说话不一样。

原则 1：明确性 - 别让 AI 猜。❌ 错误示范："帮我做个菜谱页面"。✅ 正确示范："做一个老乡鸡菜谱页面，包含：顶部导航（显示 logo + 标题）、主内容区（卡片式布局，每个卡片包含菜名、价格、图片）、底部版权信息，整体配色用红色 + 白色。"为什么？ AI 不会读心术，你越清晰，它越不会跑偏，你以为他以为你以为他知道，实际上不知道，不在一个水平上，就会有偏差，有偏差就会有bug哈哈哈。

原则 2：上下文 - 第一句话最重要。❌ 错误示范："加个搜索功能"。✅ 正确示范："我现在有个老乡鸡菜谱页面（50 道菜品），想加个搜索功能，用户输入菜名关键词，实时过滤卡片。"为什么？第一句话没说清楚，后续 10 句都在纠偏。我就吃过这个亏，有一次没说清楚背景，AI 理解偏了，改了半天才发现方向错了。

原则 3：KISS（Keep It Simple, Stupid）- 一次只做一件事。❌ 错误示范："帮我加搜索、优化样式、修复 bug、加个分享按钮"。✅ 正确示范："先帮我加搜索功能，其他功能我们一个个来。"为什么？任务太多，AI 容易顾此失彼。我之前就吃过亏，让 AI 一次改 5 个地方，结果改崩了，还不如分步骤来。

### 7.3 AI 编程的门槛与机会

老实说，AI 编程不是万能的。这一个月我遇到过好几次"AI 死循环"：改一个 bug，出现新 bug；再改新 bug，旧 bug 又回来了；来回折腾半小时，还不如自己手动改。所以复杂项目还是有门槛的。你需要：判断 AI 生成的代码是不是对的；至少能读懂代码，知道问题出在哪；知道什么时候该打断 AI，别让它继续瞎改。

但机遇是真实的。GitHub 的数据：AI 辅助编程让开发效率提升了 88%。我的体验：这一个月做了好几个小项目（老乡鸡菜谱、个人主页、工具页面），如果没有 Claude Code，我一个都做不出来。以前想做个网站，光是环境配置就能劝退我，现在从想法到上线，1 小时搞定。

关键是：AI 降低了门槛，但没有消除门槛。你还是要会提需求（清晰、明确、有上下文）；你还是要能判断对错（AI 生成的代码不一定对）；你还是要理解基本逻辑（什么是 Git、什么是部署）。但这个门槛，比以前低太多了。

### 7.4 我的建议：把握这个窗口期

如果你也想试试 AI 编程，我的建议是：从小项目开始：别一上来就想做复杂的，先做个菜谱、简历、博客；跟着这篇文章走一遍：环境配置 → 开发 → 部署 → 上线，完整体验一次；别怕出错：我这一个月踩了无数坑，但每个坑都让我学到东西；抓住这个窗口期：现在是 L2 阶段，还有时间学习和适应。

最重要的是：动手去做。不要停留在"看懂了"的层面，而要真正去"用起来"。技术的价值在于解决实际问题。现在你已经有了完整的工具链，去创造一些有意思的东西吧！

### 7.5 下一步：继续深入学习

这篇文章只是我第一阶段的复盘。接下来我会继续深入学习：更复杂的项目开发（带后端、带数据库）；更多 AI 编程工具的对比和使用；AI工具站出海。

如果你也在学习 AI 编程，欢迎交流！我们一起进步。

全文完

这是我这个月 AI 编程学习的一次完整复盘，希望能帮到同样在路上的你。