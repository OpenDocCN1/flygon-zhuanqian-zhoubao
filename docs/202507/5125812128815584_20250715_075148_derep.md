# 七天，三个项目：Claude Code 实战复盘







写代码这件事，我过去一直交给 Cursor。直到把 Claude Code 拉进工作流，才发现体验完全不是一个量级。

它对上下文的把握更牢，给出的建议也更贴题，那种感觉就像身边坐着一位跟了你很久、对项目了如指掌的老同事。一周时间，三个完整项目落地。这篇就把其中一个项目从零到收尾的全过程摊开来讲，连同我用下来的真实感受。

## 项目一：AI 👸号写作助手

这个项目完全从零起步，前后耗掉我两天半。

![](img/c4b54533df420497565f04451b21f68d.png)

下面按环节拆开讲，看看每一步具体做了什么。

## Step 1：需求梳理——让 Claude 扮演你的“产品经理”

我最初的做法相当简单粗暴，把一堆功能点一股脑丢过去，原话大意是：

我想开发一个👸号文章生成 AI AGENTS，我想要的功能是，可以自动收集热点话题、热点资料。另外，可以根据热点话题、热点资料生成文章，并且能够只能插入图片。或者我提供一个话题，然后根据这个话题收集资料，然后在生成文章，同时保持可以只能插入图片的能力。最后生成的文章，可以编辑，同时，提供多个可以适配👸号的美观模板。现在你作为产品经理，基于这个需求，我作为用户，跟我一起讨论需求

它不但当场接住，还摆出一副靠谱产品经理的架势：拆需求、补我没想到的漏洞，再一条一条追问确认。

![](img/7e645e071b2429c8a565ea515f4e13cf.png)

我把追问逐一答完，它顺手吐出一份条理清楚、功能闭环的需求文档：

![](img/77ebf5a201b4a8365b1ae7b36b0e08bb.png)

文档到手，后面就是埋头开工。

## Step 2：界面开发——“它写代码，我读小说”

需求锁定之后，我只发了一句：

请根据需求文档，帮我把网站开发出来

前端骨架瞬间成型，页面细节随后一点点补全。

![](img/809d02449280b0e1e954b656ba96cfd5.png)

不过老经验摆在那儿：不给它立规矩，写到后面必然走形，文件越堆越长、模块互相缠在一起。于是我提前把开发规范递了过去：

\# Project: Next.js Boilerplate Application

\## General

\- This is a Next.js TypeScript application with App Router.

\- Components are built with React, functional style preferred.

\- Tailwind CSS handles styling.

\- Shadcn UI supplies the component library.

\- sonner is used for toast notifications.

\- State is managed through React Context.

\- Component names follow CamelCase.

\- Authentication goes through next-auth.

\- Internationalization goes through next-intl.

\- Keep the code modular: no single module or file may exceed 300 lines.

\## File Structure

\- app/: App Router pages and API routes

\- \[locale\]/: Locale-specific pages

\- api/: API routes (checkout, etc.)

\- theme.css: Theme styles

\- components/: React components

\- blocks/: Layout blocks such as header and footer, typical for Landing Page

\- ui/: Reusable UI components

\- contexts/: React contexts (app context, etc.)

\- i18n/: Internationalization

\- pages/landing/: Landing Page translations

\- messages/: Global messages

\- types/: TypeScript definitions, including blocks/ and pages/ subfolders

\- models/: Data models and data operations

\- services/: Business logic

\- public/: Static assets

\- lib/: Custom libraries and helpers

\- .env.development: Development environment variables

\- Cap every module at 300 LOC or less for readability and upkeep.

\## Coding Conventions

\- TypeScript for type safety

\- React best practices and hooks

\- Responsive layouts via Tailwind CSS plus Shadcn UI

\- Consistent i18n structure throughout

\- Components stay modular and reusable

\- Types are declared properly for components and data

它照单执行，项目初始化、依赖安装、跑起来调试，一路自己走完，我基本没插手。

## Step 3：页面细节调整——Claude 动手，ChatGPT 出脑

拿“生成文章”页举例，初版流程乱成一团，我随手把想要的交互描述了一遍：

![](img/2309031ffae1dea3398dc1fc8e5b77ef.png)

ChatGPT 那边把逻辑捋顺之后，我原样转给 Claude Code，几分钟页面成型：

![](img/2da3fdfc77c3d8e9b0bf8b467c68da1e.png)

这完成度，说句实在话，工作好几年的前端也未必做得出。

## Step 4：细节反复打磨——Claude 是位不嫌烦的“打工人”

界面部分我只用了半天不到，另外那个热点发现模块（本质是套爬虫）也收尾了，以后单独写一篇细说。

## 写在最后：一点私人体会

项目本身不算复杂，但这一周和 Claude Code 的相处，彻底改写了我的「AI 编程」印象。

以前那种反复对齐、手写、调试到崩溃的流程，现在压缩成一条链：

抛出想法 → Claude 理清思路 → 自动搭起来 → 我验收提意见 → Claude 继续修

过程中我攒下几个顺手的小习惯，说不定你也用得上：

\- 念头冒头就说，不必先整理，它自会替你理清

\- 动手前先把开发规范交代清楚，出来的代码干净得多

\- 代码看不懂也不影响，多问两句，它会讲明白，还会顺手改掉

\- 页面对不上心意？把想法重讲一遍，它接着调整

\- Claude 与 ChatGPT 搭配，一个负责想、一个负责做，节奏更快

这谈不上什么方法论，只是我带着 AI 做项目时觉得舒服顺手的做法而已。

看完不妨也试一试，把 AI 当成搭子，从一个小页面起步都算数。

自己敲代码的日子，我是真的不想回头了——有 Claude 就够。