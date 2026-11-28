# Claude Code Skills 完全指南9：一个人的Skill，全团队的资产







Claude Code Skills 完全指南9：一个人的Skill，全团队的资产

你已经是玩Skill的高手了。设计、搭建、编排、维护，一整套流程你都门儿清——只是这套本事目前只服务你一个人。

跳槽或者调岗之后，麻烦就来了。你辛苦攒下的那些Skill还躺在个人目录 ~/.claude/skills/ 里，动都没动过。新同事呢？每次开新对话，都得把公司编码规范从头再讲一遍。更尴尬的是，另一位同事闷头干了两周，做出来的代码审查Skill跟你那个几乎是一个模子——他压根不知道你早就做好了。

Skills生态里最难解的一道题就在这儿：Skill本该是把人的经验打包成的知识资产，凭什么它的受益者只有作者自己？

一个流程明明靠的是团队里口口相传的经验，为什么不把它固化一次，让人和AI都能一直用下去？

这篇要聊的不是“怎么把Skill写得更好”——那部分你早会了。它关心的是三件事：个人Skill如何升级为团队资产，怎样借Plugins和Marketplaces把东西铺到各个项目里，以及一套治理机制怎么搭起来，让整个组织都吃到红利。

想知道更多细节，可以移步飞书文档

[https://aaf55djl41.feishu.cn/wiki/CZMjwkVONi5VEekV7wycGIJrnpe?from=from\_copylink](https://aaf55djl41.feishu.cn/wiki/CZMjwkVONi5VEekV7wycGIJrnpe?from=from_copylink)

---

### 飞书文档内容

【飞书文档内容】

Claude Code Skills 完全指南9：一个人的Skill，全团队的资产

团队级 Skill 系统：个人技巧如何变成组织能力

这是「Claude Code Skills 完全指南」系列的第九篇，建议先把前八篇看完再来。

文 / 一只阿木木

写在前面

你已经是玩Skill的高手了。设计、搭建、编排、维护，一整套流程你都门儿清——只是这套本事目前只服务你一个人。

跳槽或者调岗之后，麻烦就来了。你辛苦攒下的那些Skill还躺在个人目录 ~/.claude/skills/ 里，动都没动过。新同事呢？每次开新对话，都得把公司编码规范从头再讲一遍。更尴尬的是，另一位同事闷头干了两周，做出来的代码审查Skill跟你那个几乎是一个模子——他压根不知道你早就做好了。

Skills生态里最难解的一道题就在这儿：Skill本该是把人的经验打包成的知识资产，凭什么它的受益者只有作者自己？

一个流程明明靠的是团队里口口相传的经验，为什么不把它固化一次，让人和AI都能一直用下去？

这篇要聊的不是“怎么把Skill写得更好”——那部分你早会了。它关心的是三件事：个人Skill如何升级为团队资产，怎样借Plugins和Marketplaces把东西铺到各个项目里，以及一套治理机制怎么搭起来，让整个组织都吃到红利。

一、Skill为什么天生就是组织级资产

1.1 从零散提示到统一标准

管理员能把Skill按群组下发，能规定谁有发布权、谁有修改权，部署过程全程留痕可查——工作流因此得以复制推广，又不会乱成一锅粥。它解决的正是那个老毛病：提示词各写各的，一人一个版本。

这套系统的价值，一句话就点透了。Skill出现之前，编码规范、审查清单、部署步骤，全靠每个人自己维护一份提示词，版本彼此有出入，谁手里那份是新的都没人说得清。

换个角度想，非技术岗的负责人照样能写出高质量的SKILL.md，只要里面带上例子和检查清单；工程师只在需要写辅助脚本、做工具串联的时候才上场。真正的转变在于：你要交付的不再是代码，而是一份写清楚的规格。

1.2 Skill的三个存放层级

Claude Code 的 Skill 体系从设计之初就是分层的：

text

层级 1：个人 Skills（~/.claude/skills/）

  ├── 只对你有效

  ├── 个人偏好、工作习惯

  └── 不会随 git 共享

层级 2：项目 Skills（.claude/skills/）

  ├── 提交到 git，团队共享

  ├── 项目特定的规范和工作流

  └── 新成员 clone 仓库即获得

层级 3：组织 Skills（通过 Plugins / Marketplace 分发）

  ├── 跨项目、跨团队复用

  ├── 管理员集中管理

  └── 版本控制和自动更新

企业完全可以维护一份公共的CLAUDE.md，再配上一批自定义斜杠命令，把公司自己的编码标准、架构套路和研发流程固化进去，让不同团队、不同项目跑出来的东西保持一致。可惜多数团队走到第二层就收手了。第三层才是价值真正放大的地方，而它得靠Plugin体系和Marketplace撑起来。

二、项目内共享：成本最低的起点

2.1 让git替你分发

最省事的团队共享方式，连额外的基础设施都不用搭。

把Skill目录放进Git，你就白得了三样东西：改动历史、走PR评审、以及随时回滚。每个Skill目录（SKILL.md加上随附文件）天然就是一个能被Git跟踪的文件夹。

text

your-project/

├── .claude/

│   ├── skills/

│   │   ├── code-review/

│   │   │   ├── SKILL.md

│   │   │   └── references/

│   │   │       └── security-checklist.md

│   │   ├── api-conventions/

│   │   │   ├── SKILL.md

│   │   │   └── references/

│   │   │       └── rest-standards.md

│   │   └── commit-format/

│   │       └── SKILL.md

│   ├── agents/

│   │   └── code-reviewer.md

│   └── settings.json          # Hooks 配置

├── CLAUDE.md

└── src/

新同事clone完仓库，Skill、Agent、Hook配置一次性全部到手，不用装、不用手动拷。

2.2 Skill也要过PR评审

像对待代码那样对待Skill。

要求作者随PR附上一套评测用例，3到5条有代表性的提问，得覆盖该触发、不该触发以及模棱两可的边界情况。还要在Haiku、Sonnet、Opus这几个模型上分别跑一遍，因为同一个Skill换个模型表现可能差很远。

一个Skill的PR评审清单长这样：

Markdown

## Skill PR 审查清单

### 基础检查

- [ ] SKILL.md 存在且 frontmatter 格式正确

- [ ] Description 使用指令式语态（ALWAYS invoke...）

- [ ] Description 包含负面边界（Do NOT use for...）

- [ ] SKILL.md 正文 < 500 行

### 测试

- [ ] 附带 3-5 个应触发的测试提示

- [ ] 附带 2-3 个不应触发的测试提示

- [ ] A/B 基线测试结果：Skill 版本胜率 ≥ 70%

### 安全

- [ ] 没有硬编码的凭证或 API 密钥

- [ ] 脚本没有执行危险操作（rm -rf、network calls）

- [ ] 没有将数据发送到外部 URL

在启用任何来自第三方或内部同事贡献的Skill之前，先把目录里的内容逐字读一遍。恶意Skill完全可以让Claude去执行任意代码、翻动敏感文件、把数据往外传。装Skill这件事，就该按在生产环境装软件的标准来对待。

2.3 MCP配置也要共享

MCP这块，建议由一个中心团队统一配置服务器，把 .mcp.json 提交进代码库，所有人共享同一份。

它和Skill一样，该进Git、该走PR评审。一份统一的 .mcp.json 能保证每个成员拿到的外部工具权限完全一致。

三、Plugin：让Skill跨项目跑起来

3.1 为什么非得有Plugin

项目级共享有个绕不过去的硬伤：Skill被锁死在单个仓库里。假如团队有10个微服务仓库，同一个代码审查Skill就得复制10份，改一次要同步10次。

Skill攒到一定数量、质量也稳了，就该打包成Plugin，让全组在各个仓库里直接装、直接用，不必再复制粘贴。

先厘清概念：Skill本质就是斜杠命令——可复用的、带工具权限的提示词，跑在你当前的对话里。Plugin则是把Skill、Agent、Hook和MCP服务器打成一个包，配一份 plugin.json。Plugin解决的是分发：装一次，全套到手，还能共享给团队。

3.2 Plugin的完整结构

你可以自己写Plugin来扩展Claude Code的skills、agents、hooks和MCP服务器；写好的Plugin带着自定义能力，能在项目之间、团队之间流转。

一个Plugin完整的目录长这样：

text

my-team-plugin/

├── .claude-plugin/

│   └── plugin.json            # 插件元数据（必需）

├── skills/

│   ├── code-review/

│   │   ├── SKILL.md

│   │   └── references/

│   │       └── security-checklist.md

│   ├── api-conventions/

│   │   └── SKILL.md

│   └── commit-format/

│       └── SKILL.md

├── agents/

│   └── code-reviewer.md

├── hooks/

│   └── hooks.json

└── README.md

一个高频错误：commands/、agents/、skills/、hooks/ 这些目录千万别塞进 .claude-plugin/ 里面，那个目录只放 plugin.json，其余目录一律待在插件根目录下。

3.3 从项目Skill升级成Plugin

起步阶段，把配置放在 .claude/ 里做个人使用和快速试错就好。等验证出效果、想拿出去分享，再转成Plugin。转换过程不复杂：文件挪进Plugin目录，补一份 plugin.json 清单。

迁移步骤：

Bash

# 1. 创建 Plugin 目录

mkdir -p my-team-plugin/.claude-plugin

# 2. 从项目中复制 Skills

cp -r .claude/skills my-team-plugin/

# 3. 复制 Agents

cp -r .claude/agents my-team-plugin/

# 4. 创建 plugin.json

cat > my-team-plugin/.claude-plugin/plugin.json << 'EOF'

{

  "name": "my-team-tools",

  "description": "Standard tools for our engineering team",

  "version": "1.0.0",

  "author": {

    "name": "Engineering Team"

  }

}

EOF

# 5. 创建 hooks（从 settings.json 复制格式）

mkdir my-team-plugin/hooks

# 将 .claude/settings.json 中的 hooks 对象复制到 hooks/hooks.json

# 6. 测试

claude --plugin-dir ./my-team-plugin

改完Plugin，敲 /reload-plugins 就能加载新版本，不用重启。

3.4 Skill和Plugin，什么时候该升级

刚上手的话，Skill是门槛更低的入口。等到需要把多个部件捆在一起，或者要连Agent带命令一起发出去，就该上Plugin了。

text

使用独立 Skills：

  ✅ 个人工作流和快速实验

  ✅ 单个项目的特定需求

  ✅ 你在探索什么有效

升级到 Plugin：

  ✅ 需要跨多个仓库共享

  ✅ Skills + Agents + Hooks 需要一起工作

  ✅ 团队需要统一安装和更新

  ✅ 需要版本控制和发布管理

四、Marketplace：把分发做成规模

4.1 Plugin Marketplace是什么

Plugin Marketplace可以理解成一个目录站，专门用来把你的Plugin分发出去。它提供集中检索、版本追踪、自动更新，还支持多种来源（Git仓库、本地路径等）。下面会带你从零搭一个自己的Marketplace，对内给团队用，对外给社区用。

4.2 搭一个团队内部Marketplace

团队内部的Marketplace，说白了就是一个GitHub仓库——Claude Code和Cowork都认得它的读法。

最小步骤是这样的：

Bash

# 1. 创建 Marketplace 仓库结构

mkdir -p my-team-marketplace/.claude-plugin

mkdir -p my-team-marketplace/plugins/code-standards/.claude-plugin

mkdir -p my-team-marketplace/plugins/code-standards/skills/code-review

# 2. 创建 Marketplace 清单

cat > my-team-marketplace/.claude-plugin/plugin.json << 'EOF'

{

  "name": "team-engineering-marketplace",

  "description": "Engineering team standard tools",

  "marketplace": true,

  "owner": {

    "name": "Engineering Team",

    "email": "eng@company.com"

  },

  "plugins": [

    {

      "name": "code-standards",

      "source": "./plugins/code-standards",

      "description": "Company coding standards and review tools",

      "version": "1.0.0"

    }

  ]

}

EOF

# 3. 添加 Skills 到 Plugin 中

# ... 复制 SKILL.md 和相关文件

# 4. 推送到 GitHub（私有仓库）

git init && git add . && git commit -m "Initial marketplace"

git remote add origin git@github.com:your-org/claude-plugins.git

git push -u origin main

4.3 新人进来自动装好

想让团队成员自动装上，就在项目的 .claude/settings.json 里预先声明。成员一旦信任了这个仓库文件夹，Claude Code会自动完成Marketplace的安装。

JSON

{

  "extraKnownMarketplaces": {

    "team-engineering-marketplace": {

      "source": {

        "source": "github",

        "repo": "your-org/claude-plugins"

      }

    }

  },

  "enabledPlugins": {

    "code-standards@team-engineering-marketplace": true

  }

}

把这份文件提交进每个项目仓库的 .claude/settings.json。新人clone下来之后，Claude Code会主动提示安装团队的Marketplace和Plugin。

跨团队共用Skill这件事，从此变成：装一次，之后在GitHub上随处更新。

4.4 企业级私有Marketplace

到了企业这一层，还有私有Marketplace这条路。Claude会用对话式问答一步步引导管理员说清楚：这个Plugin要具备哪些Skill、要响应哪些斜杠命令、需要接哪些连接器。生成出来的Plugin是一份完全由组织自己掌控的可移植文件系统。管理员同样可以从私有GitHub仓库拉取Plugin。这意味着内部研发团队可以在私有仓库里编写、版本化自己的Plugin，再发布到内部Marketplace，代码不必经过Anthropic的基础设施中转。对看重IP的组织，以及有数据驻留、代码治理合规要求的受监管行业来说，这个差别很关键。

Plugin进了Marketplace之后，管理员可以按需配置，决定哪些员工能用；可以通过自动安装把Plugin推给指定团队；还可以限制可见范围，让每个团队只看到跟自己职能相关的Plugin。

五、组织治理：安全、审计、合规

## 5.1 上线前的那道关卡

这份材料写给两类人：在企业内部真正为 Agent Skills 拍板的管理者，以及负责搭建落地架构的技术负责人。内容覆盖 Skills 从被评审、被打分，到进入生产环境、再到组织级别批量运营的全过程。

先把风险说清楚。一个 Skills 若在错误时机被唤起、和别的 Skills 互相打架，或者写出来的指令本身就粗糙，Agent 的表现就会被拖下来。所以规则很直接：任何要上生产的东西，先过评估这一关。

Anthropic 给出了一份面向企业的 Skill 审查清单，拆成四个观察角度：

**角度一 · 安全**

对已经审过的 Skills 生成校验和，部署那一刻再核对一次，确保拿到的就是审过的那份。Skill 仓库里要求使用带签名的提交，这样来源可追溯、可信。

**角度二 · 质量**

生产环境里只跑固定版本，不做"最新即最好"的假设。想把新版本推上去，先把整套评测跑完。心态上要认清一件事：每一次改动都不是小修小补，而是一次全新的上线，安全审查要重走一遍。

**角度三 · 分发**

每个 Skill 都在内部注册表里留一条记录。按角色打包时，包里只放这个角色的日常流程真会用到的东西。

**角度四 · 跨界面**

各家界面之间，自建 Skills 是不互通的。用 API 传上去的，在 claude.ai 和 Claude Code 里都找不到；反方向也一样。每个界面都得单独上传、单独维护。解法是把 Git 里的 Skill 源文件当作唯一可信来源，如果你的 Skills 铺在多个界面上，同步机制得你自己搭。

## 5.2 一条完整的治理链路

安全策略这一侧要提前定好四件事：能跑代码的 Skills 走哪条审批通道、哪些数据类别划为禁区、Skill 的加载与执行怎样留痕可查、提示注入按什么清单排查。

整条链路长这样：

text

作者提 PR
   ↓
技术评审（代码是否干净 + 是否守住 Skill 设计原则）
   ↓
安全评审（查恶意代码 + 查数据外带 + 查硬编码凭证）
   ↓
评测过线（触发率不低于 90% + A/B 胜率不低于 70%）
   ↓
换模型再测（Haiku / Sonnet / Opus 各跑一轮）
   ↓
签字放行 + 打上版本号
   ↓
进入 Marketplace
   ↓
自动铺到各团队

治理本身也要先配置好：选 Team 还是 Enterprise、谁有发布权、审查卡口设在哪几处。

## 5.3 谁负责什么

工程师这一侧负责把地基铺好——仓库模板、CI 里的 lint 检查、几个好用的辅助小库。定位是管家，不是路上那块绊脚石。领导者这一侧负责掏钱和定方向：Skill 目录与体验、以及配套的赋能计划（办"SOP → Skill"工作坊）。评审会上，Skills 要和其他交付物平起平坐，不能当边角料。

## 六、开放标准：一次构建，多端运行

### 6.1 Agent Skills 成了开放标准

把 Skills 交出去做开放标准，是算过账的选择。Anthropic 的判断是：让 Skills 在各家 AI 平台上都能跑，生态做大的收益会超过靠封闭手段锁住用户。从目前看，这个判断站得住。

OpenAI 已经在 ChatGPT 和 Codex CLI 里放进了结构如出一辙的实现，动作很安静。开发者 Elias Judin 本月早些时候翻到了这套代码——目录里的 Skill 文件几乎是照抄规范：命名方式一样、元数据字段一样、目录摆法一样。

结论因此变了：你写下的 Skills 不再只是 Claude 的私产，它是能跨平台带走的资产。

到 2026 年 3 月，Claude Code 的 Skill 生态里同时装着 Anthropic 官方 Skills、通过验证的第三方 Skills，以及成千上万个遵循通用 SKILL.md 格式的社区作品。同一份 Skill 文件，扔进 Claude Code、Cursor、Gemini CLI、Codex CLI 或 Antigravity IDE，都能跑起来。

### 6.2 对你的团队意味着什么

既然规范是共享的，Skills 就不被 Claude 一家绑住。文件夹结构和格式约定统一，好处是写一遍就能在任何采纳该标准的工具里用——供应商绑定的风险降下来，治理评审也走得更快。

于是团队在 Skills 上的投入有了三重兜底：

换工具不至于白干，同一份 SKILL.md 在 Claude Code、Cursor、Gemini CLI 里照用；治理只需做一遍，安全审查和合规检查对所有平台通用；生态双向流动，你写的能贡献给开源社区，社区的也能拿回来用。

### 6.3 跨平台怎么铺

一个仓库对上十一个平台。Claude Code Plugins、Codex Agent Skills、Gemini CLI Skills 都是原生支持，剩下 8 个以上工具靠 scripts/convert.sh 转过去。团队手上如果同时握着好几个 AI 编码工具，Skill 仓库完全可以一次做完、多端投放。

## 七、从零搭起团队 Skill 体系：四个阶段

### 阶段 1：先摸家底，再试一把（第 1-2 周）

想达成的是：找出真正值钱的 Skill 候选，并做出团队第一个 Skill。

每个新团队进来，先做一次轻量需求盘点，把高价值流程挑出来；配好席位，做一场定制化的入职讲解；再从团队里点一位本地倡导者，让他推着大家用，并负责把早期的成绩传出去。

具体动作：

text

第 1 周：
  □ 摸一遍：团队里每个人私底下都在拿 AI 做什么
  □ 圈出重复度最高的 3 条流程
  □ 挑价值最高的 1 条，做成团队第一个 Skill
  □ 团队内部跑 A/B

第 2 周：
  □ 把 Skill 放进项目里的 .claude/skills/
  □ 把 Skill 的 PR 评审规矩定下来
  □ 敲定那位 Skill 倡导者

### 阶段 2：把规矩立起来（第 3-4 周）

想达成的是：形成 Skill 开发规范，并做出 Plugin。

命名在全组织内保持一种写法。

text

第 3 周：
  □ 定命名规则（例如 team-name:skill-purpose）
  □ 做 SKILL.md 模板，必填项标清楚
  □ 出一份 Skill PR 评审清单
  □ 做出 3-5 个核心 Skill

第 4 周：
  □ 把散在各项目里的 Skills 统一收进 Plugin
  □ 开团队的 GitHub 仓库
  □ 配好 .claude/settings.json 实现自动安装
  □ 给团队做演示和培训

### 阶段 3：铺开并管住（第 5-8 周）

想达成的是：Marketplace 跑起来，治理流程同步落地。

text

第 5-6 周：
  □ 建内部 Plugin Marketplace
  □ 按角色组 Skill 包
  □ 把安全审查流程接上
  □ 定版本管理怎么走

第 7-8 周：
  □ 往别的团队推
  □ 收使用反馈
  □ 根据反馈迭代
  □ 统计采用情况和实际效果

### 阶段 4：让它一直活着

想达成的是：改进成为常态，而不是一次性运动。

要做一个自建 Skill 时，直接照 agentskills.io 上的规范来写，把你组织的风格指南或审批清单固化进去。效果要用数据说话：省下多少任务时间、错误率降没降、评审一次过率如何。铺开时靠两件事稳住：把跑通的高价值 Skills 做成模板，再用按角色的权限加版本控制来管变更。

## 八、真实样本：一个工程团队怎么用起来

### 8.1 整套东西的样子

一位推动生产力提升的人这样形容自己的配置：

工程总监的上限，取决于他招进来的是什么人。而我手上这七个 Plugins、Skills 和 MCP 服务器，就是我的团队。每一个只干一件事——从功能架构到实时查文档——合在一起，一个 Claude Code 会话就活成了一整个工程组织。

而让这一切真正转起来的底座，是一份写得足够好的 CLAUDE.md。

### 8.2 合作伙伴撑起的生态

首批 Skills 由 Anthropic 联合十家伙伴一起放出，名单读下来像现代企业软件的荣誉墙：做 Jira 和 Confluence 的 Atlassian、设计侧的 Figma 与 Canva、支付底座 Stripe、自动化老手 Zapier。这个组合透露出 Anthropic 的意图——Skills 要做的是那座桥，把 Claude 接到企业本来就在用的那些应用上。

上手方式很朴素：先从目录里挑几个装上（写 PRD 配 Notion，取品牌素材配 Canva），再把它们接到你现有的流程上。

### 8.3 值得记住的一点：Plugin 天生可搬

Plugin 说到底就是一堆你完全掌控的文件，结构极简、随取随用。它在 Cowork 和任何基于 Claude Agent SDK 搭出来的环境里都能工作，因此搭一个私有 Plugin Marketplace 供跨团队、甚至和行业专家共享，并不算难事。

## 九、怎么把价值算清楚

### 9.1 该盯哪些数

Anthropic 内部做过研究：工程师有 60% 的工作里用上了 Claude，自己报出来的效率提升是 50%，比前一年高出一到两倍。还有个细节值得留意——27% 的 Claude 产出，对应的是原本压根不会动手的活：搭内部小工具、补文档、处理那些被员工称作"纸屑"的小事，即一直往后拖的生活质量改善。

团队这边可以盯的指标就落在这几处。

### 9.2 接上 OpenTelemetry

我们还补上了 OpenTelemetry 支持，管理员由此能看到团队的使用量、花费和工具调用情况。

Claude Code 的实时指标可以直接吐进你现有的可观测性体系，会话活动、token 消耗、成本都在里面，不必自己写对接代码。

## 十、四个容易踩的坑

**坑一："Skill 就该人人自己写"**

不对。Skill 该由最懂那条流程的领域专家来写，写完靠 Plugin 发给所有人。没人会让每个开发者各写一套 CI/CD 配置，Skill 同理。

**坑二："所有 Skill 塞一个巨型 Plugin"**

每个按角色组的包，只装这个角色日常真用得上的 Skills。前端的人不需要数据库迁移 Skill，后端的人不需要 Figma 设计 Skill。按角色切分，别做一个什么都装的巨无霸。

**坑三："Marketplace 建完就能撒手"**

GitHub 那边一次同步失败，就足以让 Plugin 从你的 Marketplace 里临时消失。

它需要有人持续照看：版本更新、安全审查、把过期 Skills 撤下来、接住新冒出来的需求。这件事要有明确负责人。

**坑四："安全审查太重，我们团队小"**

一个恶意 Skill 完全可以让 Claude 去跑任意代码、翻敏感文件、把数据往外送。

再小的团队，最低限度的检查也不能省——把 SKILL.md 从头到尾读一遍，再把里面的脚本看一遍。这不是走流程，这是挡住恶意 Skill 注入的最后一道线。

## 十一、今天就能动手的三件事

✅ **第一件：把你最好的 Skill 提交进项目仓库**

打开 ~/.claude/skills/，挑出用得最多、效果最好的那 1-2 个，复制到当前项目的 .claude/skills/ 里，提一个 PR。

✅ **第二件：拉团队做一次 Skill 盘点**

留 30 分钟开个会，每人回答三个问题：你跟 Claude 对话时最常重复做的是哪三件事？自己私下攒过什么提示词或 Skill？哪条流程你觉得最该做成 Skill？会开完，团队的 Skill 路线图就出来了。

✅ **第三件：做出第一个 Plugin**

从盘点结果里挑共识最强的那条流程，做成 Plugin，推到团队的 GitHub 仓库，再改 .claude/settings.json 让成员自动装上。

刚起步的话，Skills 的门槛更低，更适合当入口。等到需要把好几个组件打成一个包，或者要把 Agents 和命令一起分发出去，才轮到 Plugin 上场。

## 知识框架一览

text

团队级 Skill 体系
│
├─ 三层结构
│   ├─ 个人层（~/.claude/skills/）
│   ├─ 项目层（.claude/skills/，靠 git 共享）
│   └─ 组织层（Plugins + Marketplace）
│
├─ 三种铺法
│   ├─ Git 共享（最省事，限单仓库）
│   ├─ Plugin（跨仓库，打包发）
│   └─ Marketplace（要上规模时用，集中管）
│
├─ 治理四件套
│   ├─ PR 评审（安全 + 质量 + 评测）
│   ├─ 版本控制（锁版本 + 升级重审）
│   ├─ 角色划分（作者 / 审查 / 管理 / 负责）
│   └─ 度量（采用率 + 触发率 + 任务耗时）
│
├─ 开放标准
│   ├─ SKILL.md 一套格式通吃 5 个以上平台
│   ├─ OpenAI 那边是同一套架构
│   └─ 写一次，处处能跑
│
├─ 路线图四步
│   ├─ ① 摸底试水（1-2 周）
│   ├─ ② 立规范（3-4 周）
│   ├─ ③ 铺开加治理（5-8 周）
│   └─ ④ 持续迭代
│
└─ 四条底层原则
    ├─ 写一遍，全团队受益
    ├─ 管 Skills 就像管代码
    ├─ 按角色分装，别做巨无霸
    └─ 安全审查是地基，不是可选项

## 下一篇

九篇读下来，从个人怎么设计一个 Skill，到团队怎么把整套体系立起来，这条线已经走通了。

收尾的那篇要站到最高处，把前面散落的碎片拼成一张完整的图。

第 10 篇既是系列的终章，也是全景视图：2026 年 AI Agent 工具链的终极指南。它会把前九篇的概念统一收进一张心智地图，并正面回答一个问题——在 Agent 技术狂奔的 2026 年，哪些知识是真的留得下来的？

本文是「Claude Code Skills 完全指南」系列第 9 篇，全套共 10 篇。系列完整目录如下：