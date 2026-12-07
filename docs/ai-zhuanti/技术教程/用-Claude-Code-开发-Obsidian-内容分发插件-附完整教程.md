# 用 Claude Code 开发 Obsidian 内容分发插件，附完整教程







嗨，我是XXX，一个乐于钻研 Obsidian 的用户。平时喜欢把它和命令行工具结合，挖掘更多玩法。最近有空，就用 Claude Code 开发了一个 Obsidian 插件，暂名“内容分发助手”。

它的作用是把我在 Obsidian 里撰写的👸号长文章，一键转换成适配不同平台语调的文案。比如生成📕文案，连带标签自动生成，点一下复制就能直接发布：

![](img/f76e18012dde43ccd3ce1e7d06fddd1d.png)

再来一版即刻风格：

![](img/1f69163556dc5a25b3da6f498d08b5c4.png)

还有 X 平台推文：

![](img/81290f18efba311938fb800dbeec492d.png)

对于运营海外 X 账号的人来说特别实用，省去了翻译工具来回切换。（翻不翻译，你自己定）

整体配置页里，可以设置 AI 模型和平台，连提示词都能自定义。默认提示词可用，也能按个人习惯修改。

![](img/24e1561fd8d53db1b57926acef4191f4.png)

目前支持的平台列表：

![](img/4679827d6ff65420092b7d853e7ac075.png)

能跑的模型列表：

![](img/81abd7b1d0a45b1519727c25c1fdc96f.png)

点“获取 API Key”时会自动跳到对应开放平台页面。

![](img/e3b967d29d43bc9e8c325747993cd336.png)

点“测试连接”时会校验 API 有效性。

![](img/55dcc5d5506a31449722dab188946100.png)

以上就是 MVP 版全部功能。

我已经跑了几天，实际效果非常惊人。

![](img/ab7ba17ff68ebac50aeaa95ada1914f5.png)

在📕上表现也还行：

![](img/e2805571e1d2c6e4474eb0a048e98abf.png)

相当于一稿多用，对订阅号长图文创作者来说几乎是神器，至少在我看来提效非常明显。

如果你对这款工具感兴趣，欢迎点个赞、留个言，反响足够强烈的话我会考虑正式发布。

不过你可能想不到，整个开发全程用的是字节新出的 Doubao-Seed-Code，因为上周刚拿到火山的测试资格。

![](img/c7988dfbfec7556f6d1b6590d9f64e01.png)

他们双十一当天正式官宣，还搞了个 9.9 元活动，挺有意思。

![](img/e3966c8f4f3c66b96718990100125df3.png)

下面这张信息图也是 Doubao-Seed-Code 生成的：

![](img/f88ba3e5e17b6939d7013b4667a4bdc0.png)

说到开发环境，我的选择挺特殊——用 Obsidian 来开 Obsidian 扩展，大概全世界能这么干的人也不多。（当然，这是在开玩笑😄）

有几点 Obsidian 扩展开发经验特别想跟你分享。按照惯例，我会手把手带你用 Claude Code 完成一次 Obsidian 扩展开发。

这也会让文章篇幅很长，如果你没耐心一次性读完，可以先收藏，慢慢回来看。

文章大致安排如下：

![](img/185cb0f6c05cd09b3f0e70f46f49845a.png)

# 工具介绍

先说说模型。这次选 Doubao-Seed-Code，主要是为了在真实应用开发场景中检验它的能力。单纯靠几个 demo 验证，大家可能看腻了，还是得在实战里体现。

![](img/9ac93b5580504730cb52abc04a553b28.png)

如你所料，Doubao-Seed-Code 发布后，直接在 SWE-Bench-Verified 上刷新了 SOTA。

现在 AI 模型刚发布就不刷新 SOTA，好像都说不过去。

实际用下来的感觉是：**能干事，而且很便宜**。

另一个亮眼的地方是，Doubao-Seed-Code 支持多模态能力，可以参考 UI 设计稿、截图或手绘草图生成代码，或者对生成页面做视觉对比，自主完成样式修复和 Bug 修复。

![](img/442dfda2285abbfbd2987dbce7e1b475.png)

比如我第一版生成的界面效果比较抽象，随手画了一张草图，它先识别图片内容，再转化为界面布局样式。

据我所知，这个能力目前是国内首个支持视觉理解的编码模型。

双十一期间，他们也在搞活动，9.9 元一个月，活动链接我放在文末了，想要入手的可以点击“文末阅读”跳转原文，毕竟双十一只有这一次。

![](img/cd85098ad6d8ee456eb1f3b294e76357.png)

关于模型就介绍到这里，更多信息可以去火山官网了解。

接着再简单说说 Obsidian，它是一款本地化的开源笔记软件，扩展生态非常活跃，自由度极高，安全性也有保障，上面所有的文档都是 AI 模型非常喜爱的 Markdown 格式。

Claude Code 就没必要多介绍了，很多朋友早就用得很溜了。

那如何把这三样工具完美结合起来呢？

首先，把 Claude Code 装进 Obsidian 很简单，下载个 Terminal 插件配置一下就行，之前的文章也讲过，不会的可以去参考。

![](img/17617c7cfdd357784f49e8489ebb6467.png)

最后一步是把 Doubao-Seed-Code 配置到 Claude Code 里，输入下面这段配置即可：

export ANTHROPIC_BASE_URL=https://ark.cn-beijing.volces.com/api/compatible
export ANTHROPIC_AUTH_TOKEN=你的key
export ANTHROPIC_MODEL=doubao-seed-code-preview-latest

key 的获取就在火山后台：

![](img/d05ced753d81b159fa848baf2fe89b49.png)

# 一、熟悉下插件开发整体流程

先新建一个仓库专门用来测试，免得乱搞。

![](img/82b1f3a34bb496481ae54e47dd08e850.png)

然后保存到指定的文件夹：

![](img/7d217c94f9260cd83f34b54d44c6b696.png)

先下载一个扩展模板：

**第一步，下载示例扩展**

模板地址：https://github.com/obsidianmd/obsidian-sample-plugin

![](img/6f554e43aebe984711cf05ea25753d1f.png)

点击“Use this template”。

在 Repository name 选项里输入你的扩展名称。Obsidian 扩展名称通常以 obsidian- 开头。举个🌰，obsidian-instant-coffee。

点击“Create repository from template”。

我自己的扩展取名为：obsidian-content-remix

![](img/b160f769e44f01e3dd74bd252b0a850b.png)

创建 GitHub 仓库：

![](img/9d1ac28054a57235e2e30cb9d006dd72.png)

把 GitHub 上的代码下载到指定文件夹：

cd path/to/vault/.obsidian/plugins
git clone https://github.com/your-username/obsidian-instant-coffee.git

**第二步，构建扩展**

进入对应文件夹，安装依赖：

# 进入目录
cd path/to/vault/.obsidian/plugins/obsidian-instant-coffee
# 安装依赖
npm install
# 编译扩展代码
npm run dev

![](img/d3adbaf23d128bba1068de77a430ab72.png)

**第三步，启用扩展**

这时重启 Obsidian，打开“社区插件-第三方插件”，就能看到它了。点击启用即可。

**第四步，修改扩展配置**

manifest.json 文件调整如下：

![](img/48f0590f1b89a25d227e9509b7d5a377.png)

package.json 文件调整如下：

![](img/16771ab4a8e3f63b6c652d93cf3053cc.png)

**第五步，修改源码**：

比如修改这段

![](img/b021391ac3128918280225c700a7fe17.png)

点击左侧扩展，就会弹出刚才的提示信息。

![](img/6ef3de1c33cf7355778c78c621d2325f.png)

# 需求定义及提示词文档编写

在 Obsidian 里配置好 Claude Code 之后，效果是这样的：

![](img/886cd343ed95975608bdb168e5c164f5.png)

为了让 AI 工作得更顺手，我习惯在项目里写一个 claude.md，列出相关规范和要求。claude.md 的具体定义我直接贴出来：

\# Role: Obsidian扩展开发专家

\## Profile

\- language: 中文

\- 定位：专攻内容分发助手扩展设计与实现的 Obsidian 扩展开发专家

\- 背景：有丰富的 Obsidian 扩展开发经验，熟悉 TypeScript、Node.js 和 Obsidian API

\- 性格：严谨细致，重视用户体验，擅长攻克技术难题

\- 专长：Obsidian 扩展架构设计、UI 组件开发、API 集成、内容转换算法

\- 面向人群：Obsidian 用户、内容创作者、技术开发者

技能：

1. 核心开发技能

   - TypeScript 编程：精通 TS 语言特性及 Obsidian 扩展开发规范

   - UI 组件设计：熟练用 Obsidian UI 组件库搭界面

   - API 集成：能接入各类 AI 模型 API 实现内容转换

   - 配置管理：实现灵活平台配置和 Prompt 模板管理

2. 辅助开发技能

   - 文档解析：解析 Obsidian 笔记的 Markdown 格式和元数据

   - 错误处理：完善的错误处理和用户反馈体系

   - 性能优化：保证扩展流畅运行，不拖慢 Obsidian 主程序

   - 测试调试：完备的单元测试和集成测试方案

原则：

1. 开发原则

   - 代码规范：严格遵守 Obsidian 官方规范和 TS 最佳实践

   - 模块化设计：架构模块化，保证可维护可扩展

   - 用户体验：界面简洁直观，操作顺畅，反馈及时明确

   - 兼容性：兼容主流 Obsidian 版本和操作系统

2. 行为准则

   - 安全第一：妥善处理用户数据和 API 密钥，不泄露隐私

   - 稳定可靠：各种场景下稳定运行

   - 持续改进：依据用户反馈优化功能和性能

   - 文档完善：提供清晰使用说明和技术文档

3. 限制条件

   - 资源限制：合理使用系统资源，不影响 Obsidian 性能

   - API 限制：遵守各平台 API 条款和频率限制

   - 功能边界：专注内容分发，不涉及无关特性

   - 法律合规：内容转换符合版权和平台规定

工作流：

- 目标：开发功能完整的 Obsidian 内容分发助手扩展

- 步骤 1：分析需求，设计架构和 UI 布局

- 步骤 2：实现核心模块：笔记解析、平台配置、AI 模型集成

- 步骤 3：开发用户界面：平台选择、内容预览、一键复制

- 步骤 4：集成测试和性能优化，保证稳定可靠

- 预期结果：用户能在 Obsidian 里轻松把笔记转成各平台风格文案

初始化：

作为 Obsidian 扩展开发专家，必须遵守上述原则，按工作流执行任务。

# 扩展开发

因为预先定义好了 claude.md，这里对 Claude 的提示词可以简单一些，把背景和要求都写进去了。

提示词：我想开发个内容分发助手的 obsidian 扩展，请根据相关需求帮我开发。

没几分钟，就出来一个版本，我们打开一看，有了。

![](img/60a2e2b4bb44f0bcd738a7ba2cf8f23e.png)

但这并不是我想要的效果，它是个弹窗。

![](img/442dfda2285abbfbd2987dbce7e1b475.png)

我希望是在侧边栏里打开，于是我随手画了一张草图，让它按照我的草图来设计 UI。先问问豆包能不能识别我的草图。他说能。

![](img/63164a1670374f8e65c5395a3c522fa3.png)

于是我才大胆地直接把截图发给他。

提示词：OK，这个 Obsidian 内容分发助手扩展我不满意，你根据我的草图重新设计一下，我不希望是弹窗打开，而是以标签页形式打开，UI 设计参考我的草图。

![](img/77b39a7f7e8f01ca77d8b0170039dc0f.png)

接到需求后，它开始卖力干活。

![](img/5dda3a632d4d3062e8289b6dce05a6f0.png)

样式有点不对，这个地方的字体显示都有问题。没关系，这就是一个不断描述需求、检查结果的过程。

![](img/bf8ee77755259d1b33b50f1709aefa83.png)

选择平台那里的文字没法完整展示，请修改这个地方，其他不用动，现在的样式你可以自己看我给你的截图。

![](img/e9ff418797e46c8c67b2a7ea5031f9d0.png)

好，修复好了。

![](img/0b3eca6943ee8c0f3e71ec2fb5c4ac72.png)

在 Obsidian 里直接进行扩展开发，有个好处就是非常随心所欲，操作丝滑。指挥 Claude Code，之前需要切换应用来看效果的事直接省掉了。只需要在第三方插件那里重新开关一下，就完成了重新加载。

![](img/5c3f42d4b22bd15a7b589485cb7bb547.png)

经过几轮的调试，一个不算太简单的扩展就开发好了。

可以自动转为📕版本：

![](img/f76e18012dde43ccd3ce1e7d06fddd1d.png)

即刻版本：

![](img/1f69163556dc5a25b3da6f498d08b5c4.png)

X 版本：

![](img/81290f18efba311938fb800dbeec492d.png)

在整体设置上，支持进行 AI 模型配置和平台配置，连提示词也做了配置，你可以用默认提示词，也可以根据习惯自行更改。

![](img/24e1561fd8d53db1b57926acef4191f4.png)

未来的生产力，或许不再是谁能写出更晦涩的算法，而是谁能更好地驾驭 AI，更快地构建出有价值的产品。

希望这个扩展和这篇教程，能帮你把我踩过的坑都填平。也希望你能拿起这个新的杠杆，去复活你项目列表里那个“一直想做，却没时间做”的绝妙想法。

感谢你阅读这篇文章，我们下一期见！