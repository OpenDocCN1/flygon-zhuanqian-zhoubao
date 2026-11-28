# 一个人搭出 AI 编辑部：Hermes、GBrain 与 LLM Wiki

作者｜阿木木  
发布时间｜2026年5月31日

## 收藏很多，却写不出稿

如果你也是一个人做研究、写博客、维护 Newsletter 的创作者，大概会被这种状态反复折磨：白天听播客、读论文、收藏行业分析，顺手把内容丢进 Notion、Cubox 或 Readwise；到了周末准备认真输出，面对一堆高亮、标签和摘录，却迟迟写不出第一句。

问题不在于输入不够，而在于“囤资料”和“写内容”之间隔着一道很深的沟。资料堆得再多，也不会自动长成知识体系；能搜到材料，也不意味着能把文章组织出来。尤其是 Zettelkasten 这类强关联笔记系统，维护双链、补摘要、做索引，常常比阅读本身更耗神。

Karpathy 曾吐槽，知识库真正累人的地方在维护记录，而不在阅读。这个判断很准确。当大部分精力都花在排版、连线、整理结构上，留给思考和表达的空间自然被压缩。真正缺的，可能不是更多收藏夹，而是一位能替你读材料、找关联、搭提纲，并记住你写作偏好的“私人编辑”。

我把 Hermes Agent、GBrain 和基于 Obsidian 的 LLM Wiki 串起来之后，跑通了一套“知识库自我维护 + 内容自动生产”的轻量链路。核心思路很直接：人负责判断和选题，机器负责整理和执行。

更完整的搭建记录，我放在飞书文档里：  
https://aaf55djl41.feishu.cn/wiki/NNdXwvf1hi89tgk0ICbcDF6fnff?from=from_copylink

## 一、三个工具各司其职

这套系统里，人的角色被重新划分：你不再做搬运工，而是定方向、提问题、做最终取舍；AI 则承担摘要、归档、交叉引用和一致性检查。

LLM Wiki 像一座会持续被重编的个人百科。把 100 篇关于“大模型推理”的论文 PDF 放进 raw/ 文件夹后，它会阅读内容、更新概念页、提炼重点，并在不同论文观点冲突时标记 [CONFLICT]。最终产出的，是一份不断更新、互链完整的资料库。

GBrain 更像你的私人语境引擎。如果说 Wiki 记录的是客观世界，GBrain 接入的则是你的主观视角。它的 book-mirror 功能很有代表性：把一本 20 章左右的技术书交给它，大约花费 6 美元 API 成本，就能生成双列逐章报告。左栏保留章节重点和金句，右栏则结合你的历史笔记、当前项目和过往思考，把内容映射到你自己的创作语境中。产出的不是普通摘要，而是带个人洞察的研究底稿。

Hermes 则像不知疲倦的执行主编。你丢给它一个 YouTube 链接，它会下载字幕，去 LLM Wiki 里查相关概念，再去 GBrain 里找你的个人视角，最后把信息合成一篇 Newsletter 草稿。更关键的是，它会在后台持续学习，越用越贴近你的习惯。

## 二、从随手收集到自动成稿

这套系统真正跑起来后，内容生产的摩擦感会明显下降。

### 场景一：手机端随手一丢，后台自动入库

灵感和文章常常出现在没有电脑的时候。给 Hermes 配置 Telegram Bot 网关后，手机就变成了输入端。

你在通勤路上看到一篇长文，直接把链接发给 Telegram Bot。远端运行的 Hermes 会抓取正文、生成摘要，并整合进 Obsidian 的 LLM Wiki，同时更新实体页面、全局索引 index.md 和操作日志 log.md。

也可以直接发语音：“帮我看看 YouTube 首页，把前三个关于 AI Agent 的视频放进 NotebookLM，摘要写进 Wiki。”一条指令，素材就准备好了。

### 场景二：研究新选题时，先过滤已知信息

研究一个新话题时，传统搜索经常会返回一堆你早就知道的内容。现在可以把指令写得更具体：用 Perplexity 研究多智能体协作，但结合我的 GBrain，只返回我不知道的新内容。

GBrain 会先提取你知识库中关于“多智能体”的已有认知，作为上下文交给 Perplexity。最终你收到的不是泛泛科普，而是一份定制报告，包含执行摘要、关键新进展、对原有认知的确认、矛盾更新，以及建议写入大脑的新知识。

### 场景三：它会悄悄记住你

最让人意外的是 Hermes 的自我学习循环。一位创作者使用一周后打开 USER.md，发现 Hermes 每隔 10 轮对话会做一次记忆回顾，并在后台写下 7 条用户画像：

- 更倾向从商业角度分析 AI 工具，而不是只看技术细节。
- 写作时喜欢先抛出三个痛点，再给出解决方案。
- 常在周二晚上收集灵感，周四早晨需要大纲草稿。

这些信息并不是用户明确告诉它的，而是 Hermes 从行为中推断出来的。有了这些“潜意识记忆”，它起草的内容会越来越像本人写的。

## 三、个人创作者如何低成本搭建

别被“全栈”吓到。对于个人研究者来说，这套系统的起步成本并不高，一台日常电脑就足够。

### Step 0：准备轻量技术栈

- Hermes Agent：接入 OpenRouter，按 API 用量付费。
- LLM Wiki：基于本地 Markdown 文件夹，存储成本几乎为零。
- GBrain：使用 PGLite 本地引擎，知识量低于 500 页时可免配置、免费使用。
- Obsidian：作为可视化查看器，免费。

### Step 1：把 Hermes 接到 Telegram

第一步，让手机可以随时和你的知识库对话。

安装 Hermes：

```bash
npm install -g hermes-agent
hermes setup
```

按提示填写 OpenRouter API Key。接着在 Telegram 搜索 @BotFather，用 /newbot 创建机器人并获取 Token。

启动网关并绑定用户：

```bash
hermes gateway --telegram [YOUR_BOT_TOKEN] --allowed-users [YOUR_TG_USER_ID]
```

务必配置 allowed-users，避免陌生人向你的个人知识库写入无效内容。

### Step 2：建立 Wiki 目录与规则

打开 Obsidian，新建一个 Vault，例如 MyBrain，并建立三层目录：

```text
├── raw/         # 原始材料区：网页剪藏、PDF、转录稿，只进不改
├── wiki/        # AI 编译区：概念页、人物页、合成报告
└── CLAUDE.md    # 核心规则文件
```

在 CLAUDE.md 中写明维护规则：

```markdown
# My LLM Wiki Schema

维护者：Hermes Agent  
策展人：我

1. raw/ 中新增文章后，必须提炼核心概念并更新到 wiki/concepts/。
2. 每个 wiki 页面至少包含 2 个 [[wikilinks]]。
3. 如果来源之间观点冲突，不要覆盖，打上 [CONFLICT] 标签。
4. 每次操作都要在 wiki/log.md 追加一条日志。
```

### Step 3：激活 GBrain 的书籍镜像

基础 Wiki 跑通后，再接入 GBrain 做深度映射。

初始化：

```bash
gbrain init --engine pglite
gbrain import --source obsidian ~/MyBrain/wiki
```

把一本 PDF 书籍转成文本放进 raw/，然后让 Hermes 调用 book-mirror：

“用 GBrain 分析这本书。结合我的大脑语境，做逐章双列映射，右栏重点说明这些理论如何应用到我正在写的‘AI 生产力’专栏。”

### Step 4：设置定时任务，让系统自动运转

这一步决定了它是玩具，还是真正的操作系统。

维护知识库的 Cron：

```bash
# 每天早上 6 点，自动消化前一天进入 raw/ 的素材
gbrain cron add --skill daily-research-digest --schedule "0 6 * * *"

# 每周日深夜，检查断链和孤儿页面
gbrain cron add --skill wiki-lint-deep --schedule "0 3 * * 0"
```

生产内容的 Cron：

```bash
# 每天下午，监控指定 RSS 和 Twitter 关键词趋势
gbrain cron add --skill trend-monitor --schedule "0 15 * * *"

# 每周一早上 8 点，根据高频知识点生成 Newsletter 选题提纲
gbrain cron add --skill weekly-newsletter-drafter --schedule "0 8 * * 1"
```

### Step 5：用知识图谱检查健康度

使用一周后，在 Obsidian 中按 Cmd+G 打开 Graph View。由于 Hermes 会遵守强制互链规则，图谱通常不会一片散乱：孤儿节点会很少，通常低于 10%；核心概念如“Agent 架构”会有密集入链。

再配合按标签着色，你能清楚看到内容如何从 raw 原料逐渐流向 wiki 中的成熟观点。

## 四、从记录者变成主编

当这套系统稳定运转，内容生产体验会发生变化。你不再被未读列表追着跑，也不再在卡片盒里苦苦寻找链接。你更像一个拥有无限精力的内容机构负责人：丢一个链接，录一段语音，留下一个灵感。剩下的整理、归档、防遗忘和初步综合，交给 Hermes 与 GBrain 在后台完成。

等你坐到电脑前，面对的不再是空白文档，而是一份已经分类、打标、并融入你个人视角的深度草稿。

不要让阅读变成负担，也不要让笔记成为资料的坟场。把机械编辑交给开源系统，把真正的思考与创造留给自己。