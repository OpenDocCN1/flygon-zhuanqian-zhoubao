# DeepSeek V4 + Claude Code：零门槛低成本 AI 副业实操







想靠 AI 编程搞副业，却被昂贵的接口费用和频繁封号劝退？把 DeepSeek V4 与 Claude Code 组合起来，或许就是你找的低成本出路。

先看两个关键消息。据 IT之家 4 月 29 日报道，AI 编程正在爆发式增长，Claude Code 在 GitHub 公开提交中已占一席之地，比例超过 4%，年底有望攀升到 20%。更有消息称，有人整整一个月没有亲手敲代码，靠这个工具副业收入突破了 10 亿美元。

与此同时，DeepSeek V4 已正式发布，推理开销直接砍掉九成，拥有百万级上下文容量，收费只占 Claude 的一小部分。

再放到当前大背景下看：代币价格普遍上涨，包月制编程套餐已经绝迹，许多从业者被迫自掏腰包工作。如果你直接用原生 Claude Code 配合昂贵的 Opus 接口，日消耗上千万 Token 很容易让你亏光本金。此外，在国内网络环境里，原生 Claude API 经常因地区限制导致账号被封。

有没有既能用上顶级编程助手，又能把开支压到最低的路径？

有。核心打法很简单：让目前最顶尖的 AI 编程骨架（Claude Code）负责执行，再搭配性价比最高的“本土模型”（DeepSeek V4）。

下面这篇手把手实操指南，教你在国内环境零门槛搭建这套**“低成本 Vibe Coding（自然语言编程）”**方案。

## 为什么必须把这两个工具绑定在一起？

先简单科普一下背景。

**Claude Code** 是 Anthropic 为开发者打造的命令行式 AI 助手。它远不止是普通 IDE 插件能做的代码补全，而是能够读取整个代码仓库、独立完成跨文件修改、执行终端指令、甚至自动修复程序漏洞。你只需要用大白话下达指令，核对结果后确认，剩下的全部交给它处理。市面上的 Agent 架构不少，但最实用的非 Claude Code 莫属。

不过它也有明显短板：对网络环境敏感、账号易被封禁、官方接口定价高昂。

要理解这一点，得知道 Claude Code 本质上是“Agent 架构 + 模型服务”的组合，被封锁的通常是模型服务层，而非框架本身。

这时候就需要一个配置利器——**CC Switch**。它能帮你把 Claude Code 底层调用的模型，一键替换成国内的 DeepSeek V4。如此一来，你既拥有了顶级 Agent 架构的自动化能力，又把 API 费用压到了最低，还彻底绕开了封号问题。

### 第一步：装好两个工具，开始配置

**1\. 安装 Claude Code**

官方推荐的最简安装方式是通过 curl 脚本执行，但前提是你得能🪜。如果你用的是 Mac，强烈推荐通过 Homebrew 安装：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

安装完毕后，在终端输入 `claude --version`，出现版本号即表示成功。

**2\. 安装 CC Switch**

CC Switch 是一款支持多种 AI 命令行工具的可视化配置桌面软件。它让你无需手动改 JSON/TOML 配置文件，内置了多个供应商预设。在终端继续执行以下命令安装：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

### 第二步：将底层模型切换为 DeepSeek V4

打开已安装的 CC Switch 桌面程序。通过它的可视化界面，你可以直观地将请求路由到国内模型。

*   1.

    在 CC Switch 内把 DeepSeek 设为供应商。

![image.png](img/e403ea43f2989572d265ec04e93fda38.png)  

*   1.

    输入已申请的 DeepSeek 接口密钥。

![image.png](img/eac358a086f6a602b30602e88287075f.png)  

**⚠️ 避坑提示：**

此时系统预设未必是最新 V4 版本，直接跑可能会报错。遇到报错别慌，只需在 CC Switch 里手动修改模型标识符即可。

![image.png](img/bd63ed7843971d3c73b78686b77f8677.png)  

可用的模型代号可以在 DeepSeek 官方接口说明中查询（[https://api-docs.deepseek.com/zh-cn/](https://api-docs.deepseek.com/zh-cn/)）。按照你想使用的最新 V4 模型代号（比如 deepseek-v4-flash 或 deepseek-v4-pro）填进去保存。

![image.png](img/3bdb9b400ab6a7a3d2dce1608d77d77c.png)  

*   1.

    设置完毕后，在 CC Switch 里点一下启用，让它接管 Claude Code。

![image.png](img/2f57207c48cce4dd2d763f03a75c8480.png)  

### 第三步：启动自然语言编程

配置好了之后，回到代码编辑器里的终端窗口（例如 VS Code 的 Terminal），切换到你的项目文件夹，直接敲下命令：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

![image.png](img/bd6c7804143696fc8f82bd9671f42ef8.png)  

这回不再受网络限制，Claude Code 的界面会呈现在你眼前。

你能直接用中文跟它对话：

*   *"帮我做一个任务管理的🛰️小程序，界面简洁好看，功能齐全能用"*

它会自助检索文件、撰写代码，甚至在缺少依赖包时，会先征得你同意再执行 `npm install`！整个流程一气呵成。

## 纯手写代码的日子，已经一去不复返。

当 GitHub 上已有 4% 的代码来自 AI 时，逆流而上没什么意义。在 Token 涨价、算力紧缺的当下，明白精打细算的开发者日子会更舒心。

凭借 **Claude Code 的工程自动化能力 + DeepSeek V4 极低的推理成本**，相当于为自己雇佣了一位全天候待命、每天只需几块钱的“全栈高级工程师”。这不仅是独立开发者守护利润率的不二法门，更是普通人零成本切入 AI 编程、去尝试副业变现的黄金机会。

正好假期，快把这个零成本的“赛博团队”搭建起来！配置若有任何疑问，欢迎到评论区留言，咱们一起探讨！