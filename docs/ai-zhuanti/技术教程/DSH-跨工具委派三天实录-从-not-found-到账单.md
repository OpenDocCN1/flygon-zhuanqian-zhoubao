# DSH 跨工具委派三天实录：从 not found 到账单





这场排查跨越了三天（9 月 27 日至 29 日），起点是一条加载器告警，终点则是一张后台账单。

核心目标可以概括为一句：让运行在 Windows 10 Pro 22H2 上的 DSH 桌面端（dsh-desktop-next @ 2.0.15-next）扮演“AI 大脑”，通过结构化子代理去调度其他 AI 工具。内部驱动它自己的 spawn/fork 分支，外部对接 Codex 与 Claude Code，还验证了 ZCode 的 shell 旁路。

候选名单包括 DSH、Codex、Claude Desktop、ZCode、扣子、豆包、千问。依据用户口述，排除 CI 类（如“CC、switch”这类），最终只保留桌面 GUI 产品。

初次接触 DSH 的读者，建议先掌握四个核心术语。**profile**：独立的配置组合。**cordis.yml**：组合的根文件，桌面端通常为空，文件头注释说明合并顺序——“The tree is composed as patches: each bundle in package.json's dsh.profile.bundles, then cordis.patch.yml, then any --patch overlays”，即 bundle 逐层累加，再叠加用户补丁层 cordis.patch.yml，最后是命令行覆盖。**bundle**：加载进 profile 的功能包。**preset**：agent preset，负责向模型分发“可见工具”。

整个叙事有一半依赖 provider 包里的一行注释：“register the Codex provider on the Host plane only. Agent Presets grant the model-facing tool independently.”——安装包只是在 Host 平面注册 provider；模型能否看到工具，由 preset 独立决定。两个平面都满足，工具才会出现。

后文中所有命令、报错原文、路径、版本号、数值均保持原样；关键结论会按来源标注等级：实测、推断、口述、已推翻。

## 一、not found：补丁无法进入嵌套层

动手之前先理清机制。09-27 20:09:18 的 recovery 快照显示 cordis.patch.yml 为 157 行，且不含 preset 覆盖；23:37 观察到 cordis.yml 与 package.json 在同一时间点被修改——说明 DSH 运行时会自行写入这两个文件。因此决定不动生产环境，先搭建隔离场：`D:\AI DATA\DSH DATA\test-home`，新建 testsub、testweb、testacp 三个试验 profile。

testweb 的补丁里先按最直观的思路写了一遍：

纯文本

```plaintext
 - id: tool-subagent-codex
   disabled: false
```

加载器回馈两条警告（原文）：

纯文本

```plaintext
 patch: entry "tool-subagent-codex" not found
 patch: entry "tool-subagent-claude-code" not found
```

ID 明明存在，却报 not found。翻阅 `dsh-app-boot` 的补丁应用源码，问题出在 buildMap 的递归条件：`if (entry.group && Array.isArray(entry.config)) buildMap(entry.config);`——只有 group 类型且 config 为数组的条目才会建立索引。目标工具条目结构是：preset-standard（顶层）→ config.plugins → delegation（group）→ tool-subagent-codex，`disabled: true` 位于 L858。它外层是一个对象型 config，根本进不了补丁索引，所以 ID 再对也只是 not found。三个 preset（standard / ptc / cordis）各有一份同构副本，实际生效的是 preset-standard（`agent-preset-registry` 的 `config.default = standard`）。

第一课：**常规补丁无法进入嵌套层，并非路径写错，而是机制不允许。**

## 二、隔离场中的两条路线分歧

无 preset 的 headless testsub 走顶层 insert，一次生效：

纯文本

```plaintext
 - insert:
     - id: tool-subagent-codex-user
       name: '@deepseek-ai/dsh-tool-subagent'
       config:
         provider: codex
         toolName: subagent_codex
         backgroundMode: one-shot
         maxDepth: provider-managed
```

端到端：DSH 调用 `subagent_codex` 返回 `CODEX_DELEGATED_OK`，调用 `subagent_claude_code` 返回 `CLAUDE_DELEGATED_OK`（均实测）。

同样的操作，在带 preset 的桌面 profile 上却打不进——工具被 preset 声明并标记 `disabled: true`；没有 preset 拦截的 headless 反而畅通。两条路线的分歧，把包内那句注释变成了实测事实：**授权发生在 preset 平面，而不是安装平面。**

还出现了第一次假阳性：早期验证时，正则匹配到的是助手自行回显的命令字符串，而非真实输出，我据此汇报“成功”——随后自查将其推翻。教训记入素材：应从结构化输出字段验证结果，而非依赖回显文本判定。这根弦，后面还会再断一次。

## 三、进入生产：CLI 被拒后的突围

官方 Web 编辑器的注释提供了合法写法：“Edits saved from the Web editor override this row's 'config.plugins' by id from the profile patch.”——即按 id 覆盖顶层条目的完整 config。参照这个机制：从 `cordis.yml` 的 L718-899（preset-standard 完整块，182 行）提取，删除 L858、L866 两行 `disabled: true`，剩 180 行，以 `- id: preset-standard`（`name: '@deepseek-ai/dsh-agent-preset'`，保留 `config.id: standard`、`order: 1` 与全部 19 个 plugin）的形式写入 `cordis.patch.yml`。tool-ralph 与 tool-plugin-manager 的禁用保持不变。

想通过官方 CLI 安装 provider 包，`dsh plugin --profile <name> add --save-exact "@deepseek-ai/dsh-subagent-codex@0.1.7-rc.2" ...`——非 Electron 管理的 profile 可以，desktop 被硬拒（原文）：

纯文本

```plaintext
 error: profile "desktop" is managed exclusively by the Electron application
```

只能手动修改 `package.json`：dependencies 中加入 `@deepseek-ai/dsh-subagent-claude-code` 与 `@deepseek-ai/dsh-subagent-codex`，均钉定 `0.1.7-rc.2`——必须锁版本，因为这两个包的 `latest` 标签指向过时的 `0.0.1-rc.1`。安装必须使用匹配的 pnpm：`.modules.yaml` 约束 `packageManager: pnpm@11.8.0`、store `D:\.pnpm-store\v11`，全局的 pnpm 12.5.1 会落入不同 store。使用应用自带的 pnpm 运行，实际输出：

纯文本

```plaintext
 ✓ Lockfile passes supply-chain policies (verified 8h ago)
 [WARN] Installing a dependency from a non-existent directory: D:\soft\dsh-next-home\profiles\_ctx-trim
 [WARN] Issues with peer dependencies found.
 Packages: +16 -27
 Done in 5.8s using pnpm v11.8.0
```

`cordis.patch.yml` 从 154 行扩展到 338 行（09-28 17:07:31 的 recovery 快照确认已含 preset 覆盖）。配置层至此完工。

## 四、验证器：全绿与假报源于同一输入错误

我编写了 `_verify_patch.mjs`，复刻 buildMap / applyPatches 逻辑，借助 createRequire 调用应用自带的 yaml 库运行。当时输出非常漂亮：警告数为 0，两个工具均显示“存在：true enabled：true”，19 个 plugin 原样保留。

但其中有一个我未及时发现的输入错误：它以 `cordis.yml` 作为根进行补丁，而桌面版的根其实是空数组 `[]`。在空根上打补丁，会输出大量 `entry not found`——假报和那片“全绿”都源于同一次错误输入。**验证器自身也需要被验证，第一步是审查它的输入。**

于是有了第二版 `_verify_patch2.mjs`：按照真实的组合顺序，串联 10 层 patch——web-app 的 cordis.patch.yml、五个 preset patch、dsh-base、desktop-next bundle patch、claude-code 与 codex 两个 provider 的 patch，最后是 PROFILE 的 cordis.patch.yml。顺便处理了 yaml 库不认识的 `!!js` 标签（用正则替换为占位标量）。关键结果：两个工具 enabled: true，preset-standard 的 19 个 plugin 完整；输出中还能看到 claude-code 条目带有 `config.model: claude-haiku-4-5` 的覆盖——这是成本侧后来加的改动（09-29 02:03:37，370 行版本），素材明确标注：仅验证了配置层，行为层未验收。

边界也要如实记录：该版本仍报 31 条 `entry not found`（web-app 层 27 条、PROFILE 层 4 条），全部归因于复刻器输入不全。素材原话：它能证明“补丁层能命中”，不能证明真实加载器在所有层完整时无警告。还有 dump-config 检查法（`--dump-config` 后 grep `not found`、`name mismatch`、`is not a group` 应全为 0），同样不能用于 desktop profile。

第五部分得出一个操作结论：静态验证只能证明配置层；行为层——会话是否真正拿到工具、调用是否真走某模型——需要依赖真实调用或账单。这个结论很快就被实战验证。

## 五、最拧巴的一关：模型自称没有，实际调用却成功

09-28 22:49:55 与 22:52:05，日志两度显示 `Host ready: desktop`；22:51 前后用户重启 DSH，应用自动更新了一批插件、新安装 `dsh-better-sidebar@0.22.1`、清理断链的 `dsh-plugin-context-trim`；从 22:53:20 开始，`cordis.patch.yml` 为 355 行版本。此后各会话运行于 09-29 01:17:22 的那个 `Host ready` 进程，加载的也是 355 行版。

接着是整场排查中最拧巴的一段。我在另一个新会话里询问它是否具备这两个工具，得到的回答（原文）：

> No, I do not have subagent\_codex or subagent\_claude\_code. Those tool names don't exist in my current tool surface.

同一段回复中还有一句诚实的话：`I can't fully self-verify my own tool list.`

用户发来插件面板截图：两个 provider 开关显示开启，并称“我刚打开”（口述）。我回到静态排查：`dsh-desktop-next/lib/host.js:85` 的 readPatches 注入了三个 patch 源，`recovery-xnpDUhbF.js:352` 表明普通启动会读取 profile 的 `cordis.patch.yml`——“注入导致不读”的猜疑不成立（曾提出，后被源码推翻）。`.dsh-market/log.ndjson` 实证 GUI 开关走的是 patch 层：写入 `disabled` 行、增删 `dsh.profile.bundles`。核对 `package.json`：dependencies 包含两个 provider 包，而 `dsh.profile.bundles` 不包含——两个观察时间点皆如此。

矛盾在于：源码中面板开关的读取逻辑是 `enabled: bundles.includes(name)`（`dsh-app-boot` L1065-1080），而观察到的 bundles 清单不含这两个包，面板却显示开启。两处记录对不上，至今未闭环。

静态排查收益归零，我决定停手，转而进行真实调用验证。09-29 01:46:32，新会话中真实调用 `subagent_codex` 成功——子代理返回的内容带有该时间戳、工作目录 `D:\AI\dsh`、自述“执行了 3 条指令未越界”；01:51~01:52 真实调用 `subagent_claude_code` 成功，返回 `CLAUDE_OK`。

归因必须诚实：同一问题中，自述与真实调用的结论相反，自述未被采信；开关状态在两次观察之间发生了变化（“我刚打开”），成功发生在变化之后——但未做分离实验，无法判断这个变化是否是成功的必要条件。素材将这两点都记入了未闭环，我也只能原样保留。

**模型连“我有没有这个工具”都会答错。它自己都承认了。**

## 六、量化：计时、token 与账单

接线通了，接着进行量化。用自建的 ACP 客户端 `_timing_test.mjs` 逐通道计时，prompt 为一句（原文）：「不要读取任何文件，不要加载任何 skill，不要使用任何工具。直接回答：你是什么模型？只回模型名。」

| 通道 | 整轮耗时 | 工具触发时刻 |
| --- | --- | --- |
| DSH 内生 `subagent` | 2.5 s | 1.5 s |
| Codex `subagent_codex` | 11.0 s | 0.7 s |
| Claude `subagent_claude_code` | 19.1 s | 0.8 s / 4.3 s |
| ZCode `zcode.cjs -p`（0.16.9） | 11.0 s | — |

（均实测，带时间戳。）首字返回与整轮完成几乎同时——内部子代理不流式输出，跑完一次性返回。ACP 会话建立要 4.8~6.0 s，一次性开销，不计入单次往返。Codex 修复 skill 后一次复测波动到 40.0 s，记录判断与修复无关，更可能是网络/路由波动——这是记录时的推断，非实测归因。

几个插曲。Claude 第一次调用直接崩溃：

纯文本

```plaintext
 Error: subagent run failed
 Diagnostic: Product subagent failure (product: Claude Code; stage: process; category: process; exit code 3221226505)
```

3221226505 = 0xC0000409 = STATUS\_STACK\_BUFFER\_OVERRUN，Windows 进程崩溃码；随后自动重试成功——19.1 s 那轮里的两次工具调用（0.8 s、4.3 s）就是这么来的。这条通道依赖 `C:\Users\ThinkPad\.claude\settings.json` 指向的 `ANTHROPIC_BASE_URL=http://127.0.0.1:15721`（CC Switch 代理）；代理不常驻，调用会挂住、零输出。

Codex 每次启动都会打印同一行错误（原文）：

纯文本

```plaintext
 2026-09-28T15:32:00.248504Z ERROR codex_core::session::session: failed to load skill D:\AI DATA\CodexDATA\home\skills\wechat-topic-radar\SKILL.md: invalid YAML: duplicate field `description`
```

根因是该 SKILL.md 的 frontmatter 有两个 `description` 字段，删 L3 保留 L4 后 grep `codex_core` 计数 0。但固定启动开销仍在：prompt 明说不要加载 skill，它照样启动进程、扫 skill 目录。

先看一份关键数据：ZCode 的 `--json` 输出。明细显示输入 21,928，输出 55，合计 21,983；缓存读取和写入均为 0，上下文窗口上限 200,000。这个输入量和它口中的“每次光系统提示约 2.3 万 token”基本吻合；缓存计数为 0，与 DSH 自身自带的提示缓存形成对比。

最硬的证据在后台账单里。用户翻阅账单后发现，一次 Claude 委派被拆成了 5 条计费记录（时间戳落在 01:51:59 ~ 01:52:01 之间），模型全部为 `claude-sonnet-5`，输入 38,938 个 token，输出 520 个 token，金额按 $0.124614 × 0.19 = $0.023677 计算，与账单完全一致。

这张账单推翻了两个此前的说法：一是口述里提到的“Claude 路由走的是 claude haiku-4.5”不攻自破，实际跑的是 `claude-sonnet-5`；二是“一次委派只产生一条账单”也不成立，这里出现了 5 条记录。

模型自称的型号同样不可全信。Codex 前后两次自报不一致——一次是 `GPT-5.6`，复测变为 `GPT-5`，也与口述的主力 `gpt-5.6-terra` 不完全吻合；Claude 也一样，一次自称“Claude（Anthropic 的 Claude 模型）”，另一次却是“Claude（Anthropic 的 Claude Sonnet 4.5）”。结论清晰：在 Codex 和 Claude 两条通道上，模型自报的名称不能作为路由依据。

## 七、第三层：AgentTeams，与一个拒绝编造的队长

外部通道之外，还实测了第三方插件 `@nanmicoder/dsh-agent-teams@0.1.22-rc.1`（MIT，官方推荐搭配 DSH 0.1.7-rc.2），安装在保留的 testacp 上。它把 `agent_teams_*` 工具挂进共享注册表，让队长会话用自然语言组队；`memberProvider` 支持 spawn / fork（DSH 自己的子代理）。官方文档一句关键设计（原文）：`memberMaxDepth defaults to 0: team members cannot create nested subagents.` 深度守卫在 `lib/members.js:607`，包装的是 `ctx.subagents.start / startContinuable`——整个子代理运行时入口，不按 provider 区分，只按深度计数；超限抛 `AgentTeams member delegation limit (0) reached; report to the captain instead of spawning another agent`。

实测 `memberMaxDepth: 1`，两任务：t1 让 member-ext 调 `subagent_codex`（外部 Codex），t2 让 member-self 调 `subagent`（内生）。结果两项都 completed、attempt 1 一次通过，原始返回分别是 `GPT-5.6` 和 `deepseek-v4-flash`。等待循环的客观日志：[40.0s] t2 已完成、t1 还在跑，member-self 已 idle；[46.7s] agent_teams_status；[47.4s] 队长自己 delete 归档；[80.0s] team.json 已经没了。全程无 delegation limit 错误。至此，三层架构成立：队长（DSH）→ 成员 → 外部 Codex / 内生子代理。

这一段我最想记的不是数据，是队长的两次拒绝编造。问未完成的结果，它答（原文）：「目前无法回答，因为成员还没有交付最终报告。因此现在没有任何"错误原文"可引用——我不会用推测或编造的内容填充这一项。」问耗时，它答：「我看到的有状态、负责人、attempt_id 和 output，没有时间字段；小队现已归档，我也未保留任何计时数据。所以「用了多久」我只能给出顺序关系，给不出准确的墙钟时长——不编造。」

第二句同时暴露一个限制：`agent_teams_status` 不返回时间字段，成员层耗时只能给区间——裸 `subagent` 直调 2.5 s，经成员 ≤ 40 s（首次轮询时已完成）；推断的原因：成员是持久的、可续接的独立 DSH 会话，要建会话 id、注入成员专用指令、参与共享调度器（此为推断，未实测）。

它拒绝编造的样子，正是第二节里缺的那根弦。

## 八、推翻清单与尚未闭环的问题

三天里技术上直接失败 14 次，全部记录在案，挑几个跟验证有关的：用 PowerShell 的 `-SimpleMatch` 配正则锚点，`^` 被当字面字符，匹配永远为空，我一度据此得出"preset-standard 覆盖不在文件里"的假阴性结论，真正则复核才翻案；`--store-dir` 传了带空格的路径，报 `ERR_PNPM_PACKAGE_MANAGER_ADD_RESOLVE_LATEST`，省略该参数解决；`DSH_TOOLS_MODE=all` 报 `$.mode expected "native" | "ptc" | "both" but got "all"`；ACP SDK 的 `TypeError: toClient is not a function`；沙箱拦 `EPERM: operation not permitted, uv_spawn 'rg'`。其余见素材第十部分。

判断层面的推翻更多，附录 D 收了 17 条，主线相关的几条：自报可当路由证据（Codex、Claude 两条，账单与复测推翻）；自检可以回答自己有哪些工具（真实调用推翻）；顶层 insert 在有 preset 的环境能到达 agent（官方注释否定）；"bundles 里没有这两个包 = 改动丢失"（实际在 dependencies，两份清单机制不同）；官方 skill 说 bundle 在 app.asar 内 shell 打不开（实机 ENOENT，本机是展开目录）。

截至整理时的未闭环问题，8 项，原样列出：插件面板开关的变化与真实调用成功之间未做分离实验；面板显示开启与源码 `enabled: bundles.includes(name)` 及 bundles 清单的矛盾未闭环；AgentTeams 成员层耗时未测出；`preset-ptc` / `preset-cordis` 的同构工具条目未动；`tool-plugin-manager` 仍禁用；隔离环境 test-home（616.0 MB）保留未删；成本侧降档改动只有配置层验证；CC Switch 的 0.19x 特价分组是否改写路由未验证。

## 收束：证据阶梯与最终结论

回头看，这三天的每一步都踩在同一条证据阶梯上：模型自述（错）、回显文本（会误报）、静态配置验证（只证配置层）、真实调用（算数）、后台账单（最硬）。每上一级，成本都在涨，但只有上去了才算数。配置层全绿不等于行为层生效——而配置层的"全绿"，还得先审验证器自己的输入。

结果本身一句话：Codex 与 Claude Code 两条外部通道、内生 spawn/fork，都走 `ctx.subagents` 结构化委派，ZCode 走 shell 旁路；09-29 01:46 起真实调用验证通过。留下 `_verify_patch2.mjs`、`_timing_test.mjs` 等脚本在 `D:\AI\dsh`。至于 40 秒复测的确切原因、面板开关矛盾的机制解释——素材未记录，未补。