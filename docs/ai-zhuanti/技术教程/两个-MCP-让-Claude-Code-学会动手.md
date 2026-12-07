# 两个 MCP，让 Claude Code 学会动手





写给那些希望 AI 真正落到「敲代码」和「翻文档」这两件事上的人。

你有没有遇到过下面这些瞬间：

1. 为了让页面跑通，在 Chrome 里一遍遍点来点去，感觉自己才是那个被脚本驱动的东西；
2. 写到一半卡住，检索出来的示例全是老版本接口，粘贴过去立刻红一片；
3. 打开 Claude，想一句话把「排查问题」和「查资料」一起办了，可它只会陪你唠嗑，手都抬不起来。

我前不久就是这个状态。

后来我给 Claude Code 挂上了两个 MCP 组件：一个打通浏览器（Chrome MCP），一个对接官方文档（Context7 MCP）。

起初纯粹是好奇，真用起来才发现，产出的速度快了一倍不止。

这篇就好好聊聊：这两个 MCP 究竟值不值得折腾，装在哪一步、又该怎么上手。

## 🧠 为什么偏偏是这两个？

日常编码，说到底就是两件事来回打转：一件是动手试（点页面、调交互、看效果），一件是动脑查（翻说明、找样例、绕开已知的坑）。

**Chrome MCP** 让你一句话就能差遣浏览器，例如：

“打开这个登录页面，填上我的测试账号，点提交，再截图页面。”

不用写 Puppeteer，不用另起一个无头浏览器，操作的就是你手上这台 Chrome。AI 插件自动化速度太快，没来得及截图。

![](img/96825f5017ccc337f50575004b0292c7.png)

**Context7 MCP** 更像一位随身带着的“文档助理”，它只认**最新版**、**官方出品**的资料，比如：

“用 React 18 的写法重构这个组件，use context7。”

![](img/ecaca6f33f68d41406c70893fee9de4a.png)

从此不必再担心 Claude 张口就来，毕竟它翻的是货真价实的最新文档。

## 🛠️ 安装步骤

### 一）Chrome MCP：把浏览器交给 Claude

1. 先把桥接包（Bridge）装上：

npm install -g mcp-chrome-bridge

mcp-chrome-bridge register

2. 再去取 Chrome 扩展：

👉 地址：[Chrome MCP Releases](https://github.com/hangwin/mcp-chrome/releases)

![](img/3cb0205050f132e346778c8ad58e918d.png)

解压完毕，进 chrome://extensions/ → 打开开发者模式 → 加载已解压扩展。

![](img/68d358618ba45ad95386e67837029d99.png)

3. 点一下浏览器右上角的 MCP 图标 → 选 “Connect” → 若弹出了连接配置，说明已经通了。

![](img/a04970702ac70fa621f26e4e1c7046c5.png)

之后你可以让 Claude 顺手做这些事：

给页面截图、模拟点击按钮、填写表单、注入 JS 抓页面数据、滚动到底、抓控制台错误等等等等……

一句话就够了。

### 二）Context7 MCP：查得到最新写法，也用得对

1. 装：

claude mcp add context7 -- npx -y @upstash/context7-mcp

2. 验：

/mcp 

看到 context7: Connected 就成了。

3. 用：

在 prompt 末尾补上：**use context7**，它就会去官方拉文档来帮你落笔，例如：

“写一个用 App Router 的 Next.js 14 项目，带服务端组件。use context7”

这一招相当管用，能把模型编造 API 的老毛病基本掐掉。

## 💻 实战：两个真实例子

### 场景 1：一边修 Bug，一边查官方写法

前端同事说某个登录页挂了，让你过去看看。

打开 Claude，告诉它：

“打开 [http://xxx.com/login，填入用户名密码，点登录，截图页面。”](http://xxx.com/login%EF%BC%8C%E5%A1%AB%E5%85%A5%E7%94%A8%E6%88%B7%E5%90%8D%E5%AF%86%E7%A0%81%EF%BC%8C%E7%82%B9%E7%99%BB%E5%BD%95%EF%BC%8C%E6%88%AA%E5%9B%BE%E9%A1%B5%E9%9D%A2%E3%80%82%E2%80%9D)

→ Chrome MCP 自己去点，自己截图。

再补一句：

“这个表单逻辑重构一下，用最新 React 写法，use context7。”

→ Context7 MCP 把最新的写法喂进去。

鼠标几乎不用碰，窗口也不用来回切，一轮就收工。

### 场景 2：给投资人演示用的 UI 自动化小样

产品要一段模拟用户登录的演示流程。

1. 让 Claude 开页面、填账号、点按钮、截下成功页；
2. 卡住的时候顺手抓 console 报错并截图；
3. 把截图连同自动脚本一起打包丢给前端同事复现。

从前得耗两小时的活儿，五分钟收摊。

## 🤕 我踩过的坑，顺便给你提个醒

**扩展怎么都连不上？**

→ 十有八九是 bridge 没注册成功，再跑一遍：

mcp-chrome-bridge register

**Context7 毫无动静？**

→ 加了 use context7 还在信口开河？看看 Node.js 版本、网络情况，或者直接推倒重来：

claude mcp remove context7

claude mcp add context7 -- npx -y @upstash/context7-mcp

**提示词不生效？**

→ 描述别太笼统，尽量说细一点，比如“用 React 18 的 App Router”，而不是“做个 React 项目”。

## 🔧 还有别的 MCP 值得一装

我平时也会用到下面这些：

名称用法功能filesystem本地读写Claude 直接访问你电脑的文件夹github项目管理自动开 PR、写提交说明、查改动figmaUI 对接把设计图解析成组件代码fetch网络请求调 API、抓网页数据puppeteer高级浏览器控制类似 playwright，更细节控制 DOM

装法完全一致，例如：

claude mcp add github -- npx -y @modelcontextprotocol/server-github

## 收尾

**你完全不必学写自动化脚本，Puppeteer、Playwright 也都可以先放一边。**

把 Chrome MCP 与 Context7 MCP 装上，之后用自然语言就能指挥浏览器，让它填表、截图、注脚本，也能拿到最新版文档、正确写法和可用示例；从找 Bug 一路到改代码，一条线走通。

用顺了是真的会上瘾，写代码像开了外挂。

## 最后

这篇不只是“安利工具”，它记录的是我本人真在用、天天在跑的 Claude 工作流。

要是你也在用 Claude Code，也希望它别再只会聊天——那就动手把这两个 MCP 装上。

要是你还想听我聊聊更多 MCP 的搭建过程、n8n 的接入玩法，或者自动化工作流的实战案例，评论区留个言告诉我就行～

![](img/58523288809a921f92df31b05d1287b6.png)