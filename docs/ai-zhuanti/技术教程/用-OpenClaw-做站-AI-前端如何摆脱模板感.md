# ﻿# 用 OpenClaw 做站：AI 前端如何摆脱模板感

我是XXX。

这次实战里，我把 OpenClaw 的前端建站全流程交给了一个 AI Agent，从设计稿交付到正式上线，中间我没有亲手敲过任何代码。

这不是演示 Demo，是真实在跑的站点。以 getchargen.com 为例，这是一个 AI 角色生成器，包含七个页面、SEO 矩阵、法律页面以及五套分析埋点，全部由名为“墨界”的前端 Agent 自动完成。

下面我完整拆解这条建站线：如何接收设计稿、如何初始化项目、如何落地代码、如何自动埋点、如何部署，以及你如何自己搭一套同样的系统。

![getchargen.com 线上首页：深色赛博风 + 角色生成器](img/d3a7071ccf91a930401ffbcde9e2f048.png)

—— ✦ ——

**01 AI 前端 Agent 在建站线中的定位**

先看全貌。在我的 OpenClaw 系统里，一个网站从零到上线要经过 8 个 Agent 的协作流水线：

墨探（选词/机会发现）

↓

墨策（PRD/信息架构/域名）

├→ 墨账（定价校准）　　← 并行

└→ 墨盾（合规审查）　　← 并行

↓

墨笔（Landing Page 文案）

↓

墨影（Stitch 出设计稿 + HTML/CSS）

↓

┌────────────────────────────┐

│ 🖥️ 墨界（前端）+ ⚙️ 墨枢（后端）│　← 并行

└────────────────────────────┘

↓

墨运（持续运营/分发）

墨界只负责前端。它拿到墨影产出的设计稿（HTML 与 Tailwind CSS，附带配图），把它包装成可在 Cloudflare Pages 上运行的 Next.js 项目，补齐所有交互、埋点、法律页、SEO 子页面，然后部署上线。

—— ✦ ——

**02 设计稿交付：五分钟验收完毕**

设计 Agent 墨影使用 Google Stitch 生成高保真设计稿，交付内容如下：

📦 设计交付包

├── *.html（每个页面的 Tailwind HTML）

├── *.png（每个页面的设计截图）

├── assets/（favicon、OG 图、logo）

├── PRD.md（产品需求文档）

└── tailwind.config（Design System）

墨界接手后需要完成 5 项验收：

• 确认设计稿版本（Stitch 可能产出多种风格，先由我挑选）

• 核对 HTML 文件齐全（Landing 页 + SEO 页 + 法律页）

• 检查配图素材到位

• 确认 PRD 已过目

• 确保已与后端 Agent 墨枢沟通好 API schema

搞定只需五分钟。以往这一步要在 Figma 里反复确认，动辄半天。

—— ✦ ——

**03 项目搭建：十五分钟启动**

# 创建 GitHub 仓库并拉取 Next.js 项目

gh repo create mengjian-github/getchargen --private --clone

cd getchargen

npx create-next-app@latest . --typescript --tailwind --app --src-dir

# 配置 Cloudflare Pages 静态导出

# next.config.ts → output: "export"

核心动作是把设计稿里的 Design System 同步到 Tailwind v4 配置中。

/* globals.css */

@import "tailwindcss";

@source "../../design-v3";　/* 扫描设计稿 HTML */

@theme {

  --color-primary: #71ffe8;

  --color-primary-container: #00e5cc;

  /* 完整 Design System 全部从设计稿中提取 */

}

这样一来，设计稿中的配色、字体、间距全部变成 CSS 变量，后续代码直接引用，无需人工对齐。

—— ✦ ——

**04 代码落地：基于 dangerouslySetInnerHTML 的渲染方案**

这是整条链路里最反直觉的一环。

传统做法是把设计稿 HTML 手动转成 React 组件，单个页面至少要花 2 小时。

墨界采用的做法是：在构建阶段从 HTML 中抽取 nav、content 与 footer，直接通过 dangerouslySetInnerHTML 渲染出来。

// 构建时提取设计稿

export async function getDesignPageSections(designFile: string) {

  const html = await readFile(path.join("design-v3", designFile), "utf8");

  const nav = html.match(/<nav[\s\S]*?<\/nav>/i)?.[0];

  const footer = html.match(/<footer[\s\S]*?<\/footer>/gi)?.at(-1)?.[0];

  const content = html.match(/<main[\s\S]*?<\/main>/i)?.[0];

  return { navigationHtml: nav, contentHtml: content, footerHtml: footer };

}

好处是：设计稿原貌百分百保留，墨影修改 HTML 后直接替换即可，无需重新翻译。

不足之处：交互只能用原生 HTML（比如用「<details>」做 FAQ 手风琴），不能使用 React state。

不过对于 SEO 工具站而言，这个方案性价比最高，因为页面主要是展示，交互需求很少。

—— ✦ ——

**05 上线前必须齐全的页面清单**

v2 版本的教训：只上线了首页和三个 SEO 页面，结果全站出现死链、缺少法律页面、子页面之间打不通。

v3 之后强制执行——所有页面首次上线必须全部完成：

| 类别 | 页面 | 优先级 |

| --- | --- | --- |

| Landing | `「/」` | P0 |

| SEO 矩阵 | `「/anime-character-generator」` 等 6 个 | P1 |

| 法律 | `「/privacy-policy」` | P0 |

| 法律 | `「/terms-of-service」` | P0 |

| 博客 | `「/blog/best-ai-character-generators」` | P2 |

![getchargen.com anime 子页面](img/16598c40390ae4f4b834ae2010ca91b9.png)

两个强制规则：

1. **所有 `「href="#"」` 必须替换**。设计稿里的占位链接不能上线。开工第一件事就是全局替换。

2. **交叉导航必须有**。每个子页面底部加上 "Browse All Generators" 区块，让用户能在页面之间跳转。

—— ✦ ——

**06 分析埋点：五大平台一键对接**

这是我觉得最有价值的部分。墨界编写了一套自动化脚本，5 个分析平台一次全部接好：

| 平台 | 用途 | 接入方式 |

| --- | --- | --- |

| **Plausible** | 隐私友好的流量统计 | 自动建站 + 配置 Goals |

| **GA4** | Google 生态流量分析 | OAuth API 自动创建 |

| **Clarity** | 热力图 + 会话录制 | Codex + Chrome MCP 自动化 |

| **Ahrefs** | SEO 排名 + 外链 | Web Analytics 脚本 |

| **GSC** | Google 索引 + 搜索表现 | DNS 验证 |

踩坑记录（帮你省下时间）：

• Plausible 社区版没有 Sites API → 只能走浏览器自动化

• Clarity 用 Fluent UI，Puppeteer 点不到 → 改用 Codex + Chrome DevTools MCP

• GA4 Angular Material 下拉框 → 标准 click 不生效，要用 CDP `「DOM.focus」` + `「Input.insertText」`

• Ahrefs Web Analytics 入口不在主导航里 → 要用 snippet 精确匹配 data-key

总结来看，面对复杂 SPA 的自动化，Codex 加上 Chrome DevTools MCP，再配合 `「--yolo」`，是现阶段最稳妥的路径。Puppeteer 在 Angular Material 和 Fluent UI 面前全面失效。

—— ✦ ——

**07 设计质检：七条反“AI 味”检查项**

墨界从 ClawHub 上的 anti-slop-design、landing-page-converter 等 Skill 中提炼出一套检查清单。

部署前必须检查 7 项：

| # | AI 设计死亡征兆 | 怎么查 |

| --- | --- | --- |

| 1 | Inter / Roboto / Arial 做标题 | 搜代码里的 font-family |

| 2 | 紫色渐变 on 白色背景 | 肉眼 + 搜色值 |

| 3 | 所有元素统一 border-radius | 看 `「rounded-xl」` 是否全站一样 |

| 4 | 纯居中布局，无非对称元素 | 有没有 text-left / 偏移 grid |

| 5 | 千篇一律的 hero + 3 列 features | 对比竞品 |

| 6 | 所有卡片同款阴影 | 检查 shadow class |

| 7 | 占位插画 / 无情感配图 | 有没有真实配图 |

只要触及其中任意一条，就得退回重做。

getchargen.com 第一版就踩了好几个坑——虽然用了赛博朋克风格，但很多地方仍然“一眼 AI”。加上这套检查后，v3 的设计质量明显提升了一个台阶。

—— ✦ ——

**08 转化框架：十个区块的固定排序**

页面区块的排列并非随意。墨界采用的是 landing-page-converter 的 10-section 框架：

1. HERO → 标题 + 副标题 + 主 CTA

2. SOCIAL PROOF → "Trusted by X+ users"

3. PROBLEM → 用用户的话描述痛点

4. AGITATION → 为什么问题会越来越严重

5. SOLUTION → 3-5 个好处（不是功能！）

6. MECHANICS → "How it works" 三步流程

7. TESTIMONIALS → 3 条真实评价

8. OFFER → 你得到什么

9. RISK REVERSAL → 免费试用 / 无需信用卡

10. FINAL CTA → 重复标题变体 + 紧迫感

CTA 按钮的公式是：动作动词 加上 用户收获。

• ✅ `「Create My Character — Free」`

• ❌ `「Get Started」`（太泛）

—— ✦ ——

**09 上线前性能自查**

部署前跑 5 项：

□ 无顺序 await 水流（独立请求用 Promise.all）

□ 无 barrel import（直接路径 import）

□ LCP 图片有 priority

□ "use client" 只用在真正需要交互的组件

□ 传给 client 的数据最小化

以上要点皆源自 Vercel 的 57 条 React 性能准则。做 SEO 站点最忌讳的就是 LCP 过慢，导致被 Google 降权。

—— ✦ ——

**10 从需求到上线：完整时间表**

以 getchargen.com 为例：

| 步骤 | 耗时 | 负责 |

| --- | --- | --- |

| 接收 + 验收设计稿 | 5 min | 墨界 |

| --- | --- | --- |

| 项目初始化 | 15 min | 墨界 |

| HTML 提取 + 代码落地 | 30 min | 墨界 |

| 法律页 + 交叉导航 | 15 min | 墨界 |

| 五件套分析埋点 | 20 min | 墨界（自动化脚本） |

| 设计质检 | 10 min | 墨界 |

| 部署 + 验证 | 5 min | 墨界 |

| **总计** | **~100 min** | |

按传统模式：单名前端开发者起码要花两到三天。

用 Agent 跑：一百分钟搞定，质量也更稳，得益于检查清单兜底。

—— ✦ ——

**11 你也可以这样搭建**

最小版（1 个 Agent）：

1. 写一个前端 Playbook（参考上面的流程）

2. 配一个 Next.js + Tailwind + CF Pages 的项目模板

3. 给 Agent 一套 Skill：anti-slop-design（设计检查）+ react-perf（性能检查）

4. 把分析埋点脚本准备好

进阶版（8 个 Agent 流水线）：

• 墨探：DataForSEO 选词

• 墨策：PRD + 信息架构

• 墨账：定价审查

• 墨盾：合规审查

• 墨笔：Landing Page 文案

• 墨影：Stitch 出设计稿

• 墨界：前端落地

• 墨枢：后端 API

八个 Agent 之间借助 `「sessions_send」` 进行通信，上游产出自动流转给下游。我实际测试过，一套完整站点从选词到上线，大约需要一天时间。

—— ✦ ——

> 📍 最后的想法。

以前做一个站，最累的不是写代码，是那些“手动但必须做”的事——初始化项目、配域名、接埋点、写法律页、检查死链、提交 GSC。每件事都不难，但加起来就是两三天。

现在这些全部可以交给 Agent。你需要做的只剩一件事：想清楚做什么站、给谁用、怎么赚钱。剩下的，它帮你跑完。

一人配合八个 Agent，产出相当于过去五个人的团队。这不是未来的愿景，而是我每天都在实际操作的东西。