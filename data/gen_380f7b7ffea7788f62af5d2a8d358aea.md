# 一个用户故事，换来一套可复用的开发SOP

> 作者：姜小喵
>
> 发布时间：2026-06-23 01:15:18
>
> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/82255242824411842

先说清楚：这篇不谈微信登录怎么实现。

真正的主角是 US-8.1 这条用户故事，以及我拿它做实验，把一堆散落的开发习惯压成一套能重复使用的 SOP 的过程。

## 从「愣神」说起

最近每次接手新的用户故事，我都会先卡住几分钟。

需求文档铺在屏幕上，Cursor 也开着，光标闪了半天，手却不知道该往哪儿落。

后来我想明白了：卡住的不是能力，是节奏。

每一回都像站在空地上重新画一张地图，被消耗掉的不只是时间，还有专注力和信心。

US-8.1「PC 端微信扫码登录」是家庭记账项目里第一条被完整拆开过的用户故事。收工那天我意识到，它简直是现成的复盘样本：前后端都沾、有真实的技术取舍、有踩过的坑、有工具层面的迭代，还有一整套验收动作。

于是我借它把开发方式做了一次系统化。

## 01 / 用 AI 把 PRD 翻成一份能落地的 Spec

### 别急着凭理解开工

惯常路径大家都熟：读完 PRD，脑子里生成一套自己的解读，接着动手写。

隐患在于——**你的解读可能是对的，也可能是歪的，而且通常要写到一半才会暴露。**

US-8.1 我换了打法：让 AI 把 PRD 和架构文档「译」成一份结构化 Spec，再用 Spec 去牵着代码生成走。

这套打法后来固化成了一个可复用的技能文件：**spec-generation-skill.md**。

运转起来是四步：

1. 投喂给 AI：spec-generation-skill.md（生成规则）+ PRD + 架构文档
2. AI 交出：一份完整 Spec，含用户故事、范围边界、UI 状态机、API 契约、Token 设计、路由逻辑、AC 验收标准
3. 人工过一遍：关键决策点拍板，含糊处补齐
4. 产出物：US-X.X-Spec-vX.X.md，直接喂给 Cursor 的 Build 阶段

我的工作节奏被这一步改写了。原先那几分钟发愣，现在换成了「Review + 拍板」——思路不必从零长出来，我只需在 AI 铺好的骨架上做判断。

**📌 SOP 动作**：每条 US 动手前，先用 spec-generation-skill.md 加 PRD 加架构文档生成 Spec，人工 Review 过关才进 Build。

### Spec 里最不能省的两节

整份 Spec，我盯得最紧的是 **Scope 边界** 和 **技术决策**。

Scope 边界回答的是「我做到哪儿为止」。US-8.1 的 Out of Scope 写得明白：Token 刷新逻辑归 US-8.2，useAuthStore 的完整实现归 US-8.3。这不是凑字数，而是拦住「顺手把下一条 US 也做了」的冲动，否则代码互相牵扯，边界就糊了。

技术决策回答的是「为何选这条、为何弃那条」。以 Token 存放为例：accessToken 落在 localStorage，refreshToken 交给 httpOnly Cookie。理由来自架构文档的安全约束——refreshToken 只能由后端用 Set-Cookie 写入，前端无权直接触碰。把选 A 舍 B 的缘由写进 Spec，不为存档，是为了**Code Review 或被人问起时，我能讲清依据，而不是甩一句「当时就这么写的」**。

**📌 SOP 动作**：Spec 必须设「Scope 边界」与「技术决策」两节，后者要写清取舍理由，不能只丢结论。

## 02 / spec-generation-skill 的 v2.0：后端不能缺席

### v1 漏掉的那一半

首版 spec-generation-skill.md 吐出来的 Spec，几乎是纯前端视角。

它管到了：UI 状态机、前端文件清单、API 调用契约、Token 存储逻辑、路由跳转设计、前端验收标准。

漏掉的是**后端**。

后端那边要交代的东西并不少：数据库表结构（users、refreshtokens、qrstatestore）、接口实现逻辑（jwt.py、wechat.py）、ORM 模型、Schema、AuthService、Router、测试。Spec 阶段不讲清，到了 Build，AI 只能照自己的理解补，产出跟设计意图的偏差会被放大。

### 升到 v2.0

盲区暴露后，我对这个技能文件动了一次刀，关键改动有三处：

1. 补上「后端开发 Spec」模块：数据库 DDL（SQLite / PG）、接口实现分层（service / router / schema）、camelCase 命名规范、Mock 模式开关（WECHAT_MOCK=true）
2. 前后端 Spec 分开产出，但共用同一份 API 契约
3. 后端的 Cursor Prompt 单独出一份，明确交代：Step 1-5 搭核心逻辑，Step 8 补 pytest 测试

说到底，这次升级是**复盘逼出来的工具迭代**。不是计划做得周密，而是干活时真踩了坑，然后把「同一个坑不许再踩」焊进了工具里。

也因此我越来越认这个理儿：**SOP 从来不是规划出来的，是在实践里一遍遍磨出来的。**

**📌 SOP 动作**：一旦发现 Spec 有盲区或跑偏，立刻回改 spec-generation-skill.md，让下一条 US 直接吃到红利。

## 03 / 分层构建：自底向上，每一步都能跑

### 先 Plan，再 Build

Spec 过了关，我不会立刻放开 Cursor 写代码，而是先出一份 Plan。

Plan 的交付物是文件清单加开发次序。US-8.1 前端那次的次序是：

- Step 1 web/src/api/auth.ts ← fetchQrcode、pollStatus
- Step 2 web/src/stores/auth.ts ← Pinia store、setLoginResult
- Step 3 web/src/components/login/QrcodeBox.vue ← 二维码展示组件
- Step 4 web/src/views/LoginView.vue ← 登录页主视图
- Step 5 web/src/views/WelcomeView.vue ← 新用户引导页
- Step 6 web/src/router/index.ts ← 路由守卫
- Step 7 web/src/api/http.ts ← Token 注入 + 401 处理
- Step 8 web/src/stores/family.ts ← syncFromAuth

排序依据很简单：底层不吃上层的依赖，上层吃底层的。从 API 层起步，每往上爬一层，脚下都已经能用了。

**Plan 出完，我会自己过一遍再 approve，绝不直接放行自动 Build。**

这动作看着冗余，可 US-8.1 恰恰是在 Plan Review 时揪出了三处问题：

1. WelcomeView.vue 在 Spec 里有，Plan 里却漏了
2. familyId 类型对不上：Spec 写 string | null，API 实际返回 number，得 parseInt 转一下
3. devBootstrap.ts 里的 logout stub 应当清掉 localStorage，而非只重置 store

这三处要是拖到 Build 才现形，回头返工的代价至少翻倍。

**📌 SOP 动作**：Plan 是 Spec 与 Build 之间的缓冲带，必须人工 Review 并 approve，不许省。

### 规范交给规则文件，别交给记性

开发期有一类 bug 最难在 Code Review 里现形——**约定类 bug**。

典型例子：accessToken 写进 localStorage 时，key 是 accesstoken（全小写），不是 accessToken（驼峰）。Cursor 若把大小写写歪，功能表面上一切如常，可 Token 就是读不出来，登录状态永远挂在 false。

对策是把这类约定安置在两处：

1. **项目级约定** → .cursorrules（全局生效，Cursor 每次写码都照着守）
2. **US 级特殊约定** → 在 Cursor Prompt 里明写（只约束当前这条 US）

**规范由人来定，执行由工具来扛。** 靠机制，不靠记性。

**📌 SOP 动作**：约定类规范沉到 .cursorrules，别搁在脑子里；单元测试里另设一条，专门盯「key 名称对不对」。

## 04 / 验收：从 Mock 走到真机，闭环才算合拢

### 单测先行，重点盯约定

US-8.1 的测试栈是 Vitest 配 Mock Service Worker，整层框架由 Cursor 依 Spec 自动搭出，覆盖面包括：

1. Auth store 的 setLoginResult 动作（核对 Token 落 localStorage 时 key 是否写对）
2. API 层的 fetchQrcode 与 pollStatus（核对请求格式与响应处理）
3. Mock 状态流转：waiting → scanned → confirmed，外加 expired、familyId: null 这些边缘路径

这里有个认知值得记住：**单测不只盯功能路径，更要盯关键约定。** 约定类 bug 靠肉眼 Review 极难发现，非得测试变红才会浮出水面。

### 真机验收：上云扫一遍，才算数

前端本地测试跑绿，事情并没结束。

US-8.1 的终极验收发生在云服务器上——前后端都部署上去，用真实微信账号扫一次码。

这一步不能省，理由很硬：微信扫码登录的 OAuth 回调必须走**已备案域名**，本地 localhost 根本走不通。所以整套验收得等服务上了云、域名配妥、WECHAT_MOCK 关掉，才能真正跑起来。

逐条勾验收清单的过程，是这条 US 里最有成就感的片段：

1. ✅ 登录页正常显示 Logo 与加载动画
2. ✅ 二维码 5 秒内展示出来
3. ✅ 扫码后切到「已扫码」状态
4. ✅ 登录成功，localStorage 里能看到 accessToken
5. ✅ 新用户去 /welcome，老用户去 Dashboard
6. ✅ 300 秒到点，二维码标记失效且可刷新
7. ✅ API 报错时弹出 Toast 提示
8. ✅ refreshToken 躺在 httpOnly Cookie 里，JS 读不到
9. ✅ 界面样式与 Design Token 对得上

每一个 ✅，都在替「这一步的设计没跑偏」作证。

不是凭感觉讲「大概没问题」，而是实打实跑通了。

**📌 SOP 动作**：功能牵扯第三方 OAuth 或安全机制时，本地测试只是必要条件，真机云端验收才是充分条件。

## 收尾

US-8.1 交付后，我攒下的不只是一个登录功能，而是一套能平移到任何用户故事上的开发节奏。

这套节奏的内核，是**人机之间的分工**：

1. AI 干翻译活：把文档翻成 Spec，把 Spec 翻成代码框架
2. 人在关键节点做判断：Spec 站得住吗？Plan 齐了吗？边界清吗？验收标准是真被满足，还是自我说服？

更关键的是，SOP 自己也在这条线上迭代。spec-generation-skill 从 v1 走到 v2，起因就是实操中撞见了盲区，然后把「同样的错不再犯」这件事，炼进了工具。

**SOP 不是规划出来的，是一次次复盘磨出来的。**

## 附：用户故事开发 SOP 速查卡

📋 01 / 生成 Spec

□ 拿 spec-generation-skill.md + PRD + 架构文档生成 Spec

□ 人工 Review：核 Scope 边界、技术决策、路由分叉

□ 撞见盲区 → 回改 spec-generation-skill.md（前后端都要覆盖）

📐 02 / 构建前准备

□ Spec 过关后先出 Plan（文件清单 + 开发次序）

□ Plan 要 Review 并 approve，一步不跳

□ 约定类规范进 .cursorrules，US 级约定进 Cursor Prompt

🔨 03 / 分层构建

□ 次序：API 层 → Store 层 → 组件层 → 视图层 → 路由层

□ 每层可独立测，自底向上垒

□ 文档互相打架时以 API 文档为准，Spec 同步回填

✅ 04 / 验收

□ 单测同时覆盖功能路径与关键约定

□ 沾第三方服务 / 安全机制 → 真机云端验收

□ AC 逐条打勾，不认感觉，只认跑通

*从一团乱麻到秩序井然，SOP 递给我的不是流程图，是底气。*