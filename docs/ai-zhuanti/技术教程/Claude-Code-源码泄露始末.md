# Claude Code 源码泄露始末





2026年3月31日，一个普通春日午后，GitHub上突然冒出一个热度异常的项目。上线没多久，Star便突破上万，Fork也冲到数万级别，涨势甚至超过此前增长最快的开源项目。

它叫Claude Code。并不是Anthropic官方发布，而是一名大学生搭起来的源码镜像。这一天，Anthropic原本不对外公开的核心代码，经由npm包里一份.map文件流到外界。谁都能下载、研究、复制。对AI开发者工具圈来说，这是2026年足够炸裂的一则消息，也是一节能写进安全教材的事故。

## 一、泄露经过：一份.map文件如何掀开底牌

线索来自开发者Chaofan Shou（@Fried_rice）。3月31日，他在X上留下一句话：

“Claude code source code has been leaked via a map file in their npm registry!”

意思很直接：npm仓库中的map文件，把Claude Code源码暴露了。

问题出在Anthropic发布npm包时，把本应内部使用的source map也一起打了进去。这类文件通常用来帮助调试，能建立编译后JavaScript与原始TypeScript之间的对应关系。

真正要命的是，文件里并非加密或混淆产物，而是原封不动的TypeScript文本。这些内容放在Anthropic自己的R2存储桶中，且能通过公开链接取到。

于是泄露体量非常夸张：

- 大约1900个文件；
- 超过51.2万行代码；
- 未混淆的TypeScript源码。

消息扩散后，GitHub很快出现多个搬运仓库。@instructkr 的镜像在一天内拿到超过1.3万Star、2万Fork，跻身GitHub增长最快仓库行列。

更多讨论和记录可看飞书文档：https://ecn30ip04c7q.feishu.cn/wiki/IBIbw9uEBirXlvkBm4XckMwOnYf?from=from_copylink

飞书文档中也保留了同一事件的时间线与技术观察，核心脉络与上文一致。

## 二、架构拆解：终端里的完整开发环境

很多人以为Claude Code只是个写代码助手。真把源码摊开看，会发现它更像一整套终端操作系统。不只是CLI小工具，而是把IDE常见能力搬进命令行的AI开发环境。

### 2.1 技术底座速览

它的技术组合颇有辨识度：本质上是一个跑在Bun上的React应用。终端界面通过Ink渲染React组件，因此能做出颜色、布局、动画等复杂交互，而不只是单调命令行。

### 2.2 目录地图

源码目录呈现出高度模块化。src下包含入口main.tsx、命令表commands.ts、工具表tools.ts、Tool.ts、QueryEngine.ts、context.ts、cost-tracker.ts等核心文件，并进一步拆出commands、tools、components、hooks、services、screens、types、utils、bridge、coordinator、plugins、skills、keybindings、vim、voice、remote、server、memdir、tasks、state、migrations、schemas、entrypoints、ink、buddy、native-ts、outputStyles、query、upstreamproxy等模块。

这套结构几乎把完整IDE的能力塞进了终端：搜索、编辑、任务、插件、远程协作、Vim模式等都能找到对应位置。

## 三、工具与命令：让模型真正落地操作

如果说QueryEngine负责思考，工具层负责执行。每个工具都是独立模块，各自定义输入结构、权限边界和执行方式。

### 3.1 关键工具盘点

公开内容显示，Claude Code拥有40多个工具模块。它们覆盖文件、命令、搜索、编辑、网络、任务等能力，并且可以独立开发、测试与加载。

### 3.2 斜杠命令面板

用户侧还有一套以/开头的命令，数量大约50个。常见方向包括：/commit、/review、/compact、/mcp、/config、/doctor、/login、/logout、/memory、/skills、/tasks、/vim、/diff、/cost、/theme、/context、/pr_comments、/resume、/share、/desktop、/mobile。它既像IDE，也像灵活终端工具。

## 四、服务层：连接外部能力的隐形通道

工具和命令之下，还有服务层承担外部交互。它处理各种服务请求，让Claude Code能接入更复杂环境。

值得注意的是，项目还带有遥测能力，基于OpenTelemetry与gRPC收集使用数据。这也让隐私边界成为讨论焦点。

## 五、桥接层：打通IDE与命令行

Claude Code并非孤立运行。bridge子系统让不同IDE插件与它双向沟通。相关文件包括bridgeMain.ts、bridgeMessaging.ts、bridgePermissionCallbacks.ts、replBridge.ts、jwtUtils.ts、sessionRunner.ts。

因此，在VS Code、JetBrains等环境中，用户也能调用相关能力，并保持实时同步。

## 六、权限机制：工具执行前的闸门

任何工具动手前，都要先过权限检查。系统支持default、plan、bypassPermissions、auto等模式，可让用户确认，也可按配置自动判断。

不过安全话题并未平息。3月27日，SentinelOne披露CVE-2026-33068：信任对话框可被绕过，恶意仓库可借.claude/settings.json跳过提示。这一漏洞与源码外泄叠加，使Claude Code的安全风险被放大审视。

## 七、设计细节：性能与扩展性的巧思

### 7.1 并行预取

启动阶段，代码会在其他import之前先行触发副作用，例如startMdmRawRead()和startKeychainPrefetch()。这样可以在重模块加载前，并行完成MDM设置读取、Keychain预取和API预连接，从而压缩启动耗时。

### 7.2 特性开关

项目利用Bun的bun:bundle做特性开关与死代码消除。通过feature函数判断功能是否启用，未开启的代码可在构建阶段剔除。已知开关有PROACTIVE、KAIROS、BRIDGE_MODE、DAEMON、VOICE_MODE、AGENT_TRIGGERS、MONITOR_TOOL。

### 7.3 代理群

子代理可由AgentTool创建，多代理协调由coordinator/承担。TeamCreateTool支持团队级并行，对复杂任务尤其有用。

## 八、连锁反应：社区、公司与行业

### 8.1 对开发者社区

研究者能贴近观察实现；同行可研究架构；安全人员也更容易找问题。

### 8.2 对Anthropic

品牌承压，供应链安全需重查，分发与混淆策略可能收紧。

### 8.3 对行业

npm包安全成为焦点，企业会更重视软件供应链，最佳实践可能被加速推动。

截至目前，Anthropic没有正式回应。有消息称内部已启动调查，并准备堵住类似口子。

## 九、余波思考：开放与商业的边界

源码虽被公开，Anthropic最关键资产仍是Claude模型。泄露的是外壳，不是那颗真正驱动能力的AI内核。外壳能被复制，模型能力却难以搬走。

但这记警钟足够响亮。AI时代，开源精神与商业利益如何共存，供应链安全如何守住，是每家公司都绕不开的题。

对普通开发者来说，看到价值数百万美元级别的代码以这种方式曝光，本身就足够离奇。也许，这就是2026年特有的一种“开源浪漫”。