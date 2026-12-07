# 一个 Skill 造出另一个 Skill：我把仓库塞进了 Coze



> 发布：2026-01-21 07:43:53

> 原文：https://wx.zsxq.com/dweb2/index/topic_detail/82811285412182182

我是写代码的太阳鸟。Coze 最近这波更新确实猛，网页端直接就能造 Skill 了，我这种爱折腾的人当然坐不住——干脆拿 Skill 去生产 Skill，让 AI 来搞 AI 开发。

标题读起来有点绕？没办法，这一整条链路从头到尾都是 AI 替我跑的。GitHub 上有个 Skill 包，能把任意站点整个压成一个 Skill。

![](img/813c77f238c0ebfb76bb5e43bc596b49.png)

巧的是，GitHub 上另有一个 Skill，专门教人如何从零做一个 Skill。念头就这么冒出来了。

![](img/c793c5ae9bb66251ffdffd2b06f961aa.png)

结果就是：我用一个 Skill，做出了一个教我怎么做 Skill 的 Skill。

![](img/a09d2483e030d32ecf2b14610e9fd79f.png)

接着把它丢到 Coze，一句话让 Coze 照着生成对应的 Skill。

![](img/8090f7051ca516bc4f3c3eeedc981a22.png)

离谱的事情发生了！！！Coze 在对话流里，真给我造了一个 Skill 出来。

![](img/b81c7e6b40e462dee3d7f36df1de110b.png)

![](img/51ea33b5f29b964196812de8a87c6f70.png)

把文件下载下来再传回 Coze，Skill 就跟自来水一样源源不断。

![](img/63b36a5010fcdde10ba93dcc934d8001.png)

**行，下面是我捞出来的实操教程！！！**

## 为什么盯上 claude-skills 这个仓库？

alirezarezvani/claude-skills 是个含金量很高的 Claude Skills 合集，里面塞了：

• 48 个以上专业级 Skills

• 营销、产品、工程、AI/ML 等方向全覆盖

• 每个 Skill 都配了文档和示例，拿来就能跑

**麻烦在于**：这些 Skill 散落在各自目录里。要是能把整个仓库的“知识地图”压成一个 Skill，Claude Code 一上手就能吃透全部内容。

## 动手前的准备

### 1\. 把 Skill Seekers 装上

pip install skill-seekers

### 2\. 确认装好了

skill-seekers --help

能正常打出帮助信息，就说明没问题。

![](img/2d8e6b76cbebd9487e1ea2ba6dae87d9.png)

## 实操流程

### 步骤 1：先把仓库拉到本地

**为什么不走 skill-seekers github 那条路？**

这个仓库有 97 个文件，体量一大就会撞上 GitHub API 的调用频率上限。所以改成“先拉下来，再慢慢分析”。

git clone https://github.com/alirezarezvani/claude-skills.git tools/claude-skills-temp

**跑完大概长这样：**

Cloning into 'tools/claude-skills-temp'...remote: Enumerating objects: 860, done.remote: Counting objects: 100% (109/109), done.Receiving objects: 100% (860/860), 1.62 MiB | 115.00 KiB/s, done.Resolving deltas: 100% (290/290), done.

### 步骤 2：让 Codebase Analyzer 深挖一遍

Skill Seekers 的看家本领之一就是**对本地代码库做深度剖析**。

skill-seekers-codebase --directory tools/claude-skills-temp --output output/claude-skills-library --depth deep --skip-patterns --skip-dependency-graph --skip-test-examples

**每个参数干什么用：**

• --directory: 告诉它分析哪个本地目录

• --output: 结果写到哪里

• --depth deep: 开深度模式，会做 AST 解析

• --skip-patterns: 不跑模式识别，省时间

• --skip-dependency-graph: 不生成依赖图

• --skip-test-examples: 不抽取测试示例

**运行时的日志：**

INFO:skill\_seekers.cli.codebase\_scraper:Analyzing codebase directory: tools/claude-skills-tempINFO:skill\_seekers.cli.codebase\_scraper:Building file tree...INFO:skill\_seekers.cli.codebase\_scraper:Analyzing 97 Python files...======================================================Output directory: output/claude-skills-library======================================================

**产出了什么：**

### 步骤 3：翻一翻生成的 SKILL.md

把 output/claude-skills-library/SKILL.md 打开看，内容都在里面：

![](img/cfbaf26da532233fc17528553c361da9.png)

### 步骤 4：压成 .zip

到这一步，把它打包成 Claude 能直接收下的 .zip。

skill-seekers-package output/claude-skills-library --skip-quality-check

**参数含义：**

• --skip-quality-check: 不做质量检查询问，方便自动化

## 验收环节

### **1\. 丢进 Coze**

打开 [https://code.coze.cn/home](https://code.coze.cn/home)，找到“Upload Skill”，把刚生成的 claude-skills-library.zip 选进去。

![](img/f4caed809466baac89d7a09e769eab69.png)

### **2\. 试跑一下**

传完就能在 Coze 里试效果：

**可以这么提问：**

![](img/9519a390c0d73f7c3c8071b8a39c8a2e.png)

![](img/c277b92420bce89916069809c760e79c.png)

## **💡 几个加分玩法**

### **玩法 1：换个平台导出**

Skill Seekers 不只认 Claude，别的家也支持：

\# 导成 Google Gemini 格式skill-seekers-package output/claude-skills-library --target gemini# 导成 OpenAI ChatGPT 格式skill-seekers-package output/claude-skills-library --target openai# 导成通用 Markdownskill-seekers-package output/claude-skills-library --target markdown

### **玩法 2：让 AI 加料（想用再开）**

嫌文档不够细，可以把 AI 增强打开：

skill-seekers-codebase --directory tools/claude-skills-temp --output output/claude-skills-library --depth deep --build-how-to-guides --ai-mode local

它会走 Claude Code 的本地模式（不花钱）来产出更详尽的使用手册。

### **玩法 3：配个 GitHub Token，别老被限流**

要频繁抓 GitHub 仓库的话，配个 Token 更省心：

skill-seekers config --github

按提示把你的 GitHub Personal Access Token 填进去就行。

## **🐛 踩坑答疑**

### **Q1: 弹出 "rate limit exceeded" 怎么破？**

**A**: 这是 GitHub API 在限流。绕法两步走：

1.  1\. 先 git clone 到本地

2.  2\. 再用 skill-seekers-codebase 分析这个本地目录

### **Q2: 生成出来的 Skill 体积超标？**

**A**: 加上 --skip-test-examples 和 --skip-dependency-graph，体积立刻下来。

### **Q3: 已有的 Skill 怎么刷新？**

**A**: 把上面的流程再跑一遍，直接盖掉原来那个输出目录。

## ** 用到的链接**

1.  • **Skill Seekers GitHub**: yusufkaraaslan/Skill\_Seekers

2.  • **Claude Skills 仓库**: alirezarezvani/claude-skills