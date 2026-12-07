# 装上 autocode，Claude Code 写代码前先“问清楚”





## 这款插件解决了什么问题？

autocode 是专为 Claude Code 打造的 AI 编程助手。装好之后，你只说一句话，Claude 并不会马上埋头写代码，而是会先抛出几个关键问题，待你把意图确认清楚、双方达成一致后，才动手实现。

没装之前：你发一句“帮我做个登录页面”，Claude 立即开写，交出来的往往不是你想要的，接着是一轮又一轮的修改，时间和 token 都白白浪费。

装了之后：你说“帮我做个登录页面”，Claude 先追问几个要点，你回答完，它一次性把代码写对，时间和 token 都省下来了。

## 谁可以安装？

前提条件是你已经装好了 Claude Code（Anthropic 官方推出的命令行式 AI 编程工具）。如果还没有，可以先去这里安装：https://docs.anthropic.com/en/docs/claude-code

## 安装步骤，半分钟搞定

打开终端，进入 Claude Code 后输入：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

接着再输入：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

做完后，退出 Claude Code 再重新打开，插件就生效了。

## 日常怎么用？一句话就行，不用额外学习

你不需要掌握任何新技能，像平常一样跟 Claude 对话即可。插件会根据你的话自动识别场景，走相应的处理流程。

### 场景一：白手起家做一个产品

你输入：

> build a todo app

Claude 会先回复：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

你回复“yes”，或者顺手改一下需求，随后 Claude 开始工作：制定规格 → 拆解任务 → 编写测试 → 编写代码 → 运行测试 → 提交。

**核心差异**：没装插件时，Claude 直接动笔，写完可能并非你想要的；装上之后，先确认再执行，一次写对。

### 场景二：修复 Bug

你说：

> 这个登录功能报错了，点击登录没有反应

Claude 会先追问：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

你把错误信息贴上来，Claude 就会：找到根因 → 写一段能复现 Bug 的测试 → 修复问题 → 确认测试通过 → 提交。

### 场景三：整理混乱的代码

你说：

> 这个文件太乱了，帮我重构一下

Claude 会先提问：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

确认之后：先确保现有测试全部通过 → 分步进行重构 → 每步都运行测试 → 全部通过后再提交。

### 场景四：追加新功能

你说：

> 给这个项目加一个暗黑模式

Claude 会先说明：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

确认后再拆解任务并执行。

### 场景五：审查拉取请求（PR）

你说：

> 帮我 review 这个 PR

这个场景不需要提问。Claude 直接读取代码，输出审查意见：先列出严重问题，再给出优化建议。

## 到底帮你节省了什么？

1. **节省 token** — 内部规划采用压缩语法，同样的任务比默认模式少耗 40%–65% 的 token。

2. **节省返工** — 先问再做，一次写对，不用反复修改。

3. **节省脑力** — 你无需撰写复杂的提示词，用大白话表达即可，插件会帮你把需求展开成完整的开发计划。

4. **强制 TDD** — 所有代码都要先写测试，再写实现，代码质量更有保障。

## 不想用了怎么卸载？

输入以下命令即可：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

## 常见问题解答

**Q：装完后 Claude 反应变慢了？**  
A：第一次使用会多问几个问题，看起来稍慢，但总体耗时更短，因为省去了后期反复修改的时间。

**Q：我不想回答问题，只想让它直接写代码怎么办？**  
A：直接说“不用问了，按你的想法来”，Claude 就会跳过提问环节，直接开始工作。

**Q：支持中文吗？**  
A：支持。你用中文表达需求，Claude 会用中文向你提问。

**Q：和 Superpowers 插件有什么区别？**  
A：Superpowers 涉及 7 个概念，配置高达几千行，上手成本较高。autocode 无需学习，开口即用，且内部压缩后的体量仅为 Superpowers 的十分之一。

**Q：收费吗？**  
A：完全免费，采用 MIT 开源协议。

## 试用后欢迎反馈

如果你用过了，欢迎告诉我：

1. 安装过程顺利吗？有没有报错？
2. 输入“build a todo app”后，Claude 是先提问，还是直接写代码？
3. 生成的代码质量如何？
4. 对比未安装时，是否感觉更好用？
5. 任何其他想法都可以分享。

GitHub 仓库：https://github.com/ilang-ai/autocode  
有问题可在评论区留言，或直接在 GitHub 提交 Issue。