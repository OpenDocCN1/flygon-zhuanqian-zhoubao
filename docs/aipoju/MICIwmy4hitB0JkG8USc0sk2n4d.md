# 0基础学会用Trae上线小程序+个人网站（新手速成保姆教程+新手经验分享）

> 来源：[https://qcn32neyd8z1.feishu.cn/docx/N6NodNnKAoPiI9xpI2qcKjyOnBd](https://qcn32neyd8z1.feishu.cn/docx/N6NodNnKAoPiI9xpI2qcKjyOnBd)

# 前言

大家好，我是那个“连编程是个啥”都没整明白，就一脚踏进了AI编程行动营，并且扬言要做出个人网站和小程序，21天之内真的达成了目标的人——我叫小艾，今年46岁，加入破局7个月。

希望我这篇【新手0基础学会用Trae开发小程序和个人网站】的复盘分享能够让对AI编程抱有好奇心，但又迟疑着不敢迈出第一步的普通人，都能够像我一样，把握住学习和实践的机会，在破局的行动营里乘风破浪，实现自己的编程梦，做出自己的电子名片和产品。

# 一、💎成果展示

+   用7天完成[个人网站](https://aiparty.art/xiaoai/)的开发

+   用6天完成小程序的上线

![](img/4f5332975109d05f50bbe50ed5defbc0.png)

小程序搜索【艾的数字测试】

![](img/0a91d99b1c68a5c6bd471df3adcd27e6.png)

# 二、经验总结

>

以上是个人拿到结果之后总结出来的一些肺腑之言，就是希望看到这里的新手小白们，先打消“我不会编程，所以做不出网站和应用”、“编程太难了，我肯定学不会”等等不必要的顾虑，因为我们并不是来学编程的，在大模型飞速发展的今天，我们也不需要再系统学习传统的如何写代码，甚至看不懂都没多大影响。

我们主要学习的是“如何与AI更好的合作”开发出我们想要的产品”。偷偷告诉你，我学了很多AI项目，直到AI编程我才真正找到了“人机协同作战”的乐趣，希望你也能体验到这种内啡肽的快乐噢，如果你还划走，那我就开始上干货了！

# 三、Trae安装和配置

> 为什么是Trae?因为我看到了这样一段话：如果你从来没有做过网站，那么这个能看、能炫、能分享给朋友的网站无疑是最合适入门的 AI 编程项目。是不是很让人心动？所以，从此我再没有多看别的编程软件一眼（主要是咱现在用不上不是，先聚焦！重要的事情再多一遍！）

## 一）Trae的安装

前往 Trae 官网，将 Trae 安装至电脑。很简单，跟着我的步骤一步步来，看到跟我一样的页面就对了~

1、点击右上角按钮进行安装 https://www.trae.com.cn/

![](img/cba5224a6bda5854a52e8758c47e2f6b.png)

2、点同意。

![](img/4d586816f0e27a0139d67a98f0084e78.png)

3、点下一步，安装OK。

4、Trae 首次启动时，会看到这个，点击开始，进入初始化配置。

![](img/606ef092ea497bb7292d39d465eaf7c9.png)

5、选择自己喜欢的主题和语言。

![](img/8e311f8ae05073c7b25ea42855fd1bb5.png)

6、出现这个页面的时候，对于新手，比如我，直接跳过（后续需要的时候让AI自己安装：个人经验）

![](img/05877bc7e8994d2c5a535764b83f3998.png)

7、点击登录按钮，使用手机号短信验证登录。

至此，安装大任已经成功啦，恭喜你打败了全世界99%非程序员人类，因为，你的电脑上从此多了一个可以创造互联网世界的秘密武器，给自己来点掌声~~~反正我当时都发圈炫耀了一下。

我们的九又四分之三站台就此打开，霍格沃兹学校上课的铃声开始敲响，赶紧离开麻瓜的世界，开启我们的魔法师学习之旅吧！（注意，魔法师只是一个代称，与编程界所说的魔法没有一毛钱关系，别害怕~）

## 二）创建项目（个人网站和小程序都需要这一步）

1、创建项目

进入 Trae，可以看到左右两块界面，左侧添加文件，右侧就是我们的主战场(如果不小心点没了，快捷键（Ctrl+U）唤醒 AI 帮助我们进行编程游戏）。这一块区域是我们操作的主要区域其他的基本不用太理会。

![](img/25d22285e769b9f093ce0791fdef56af.png)

2、创建文件

在指定位置（放在桌面最容易找到），创建好空的项目文件夹（英文或者拼音命名方便后续部署啥的）：

![](img/7b91bf95b13e5b9c86d047cdcb07af42.png)

3、打开文件夹

点击打开文件夹按钮，选择自己创建好的项目文件夹：

![](img/0423130ca2749af70d87c6ca2a0103a3.png)

（怕你忘记了哪里打开，所以这张图再次有了用武之地）

![](img/0f463f28acc07a99061796f123ee9b8a.png)

4、点击信任文件夹并继续：

![](img/76619353d09bb53751997f98d16282e7.png)

5、点击信任作者：

![](img/03fccae6dc51e018baf2a34f585a2e59.png)

6、准备就绪

完成项目创建后，整个界面是这个样子的。

![](img/80b6a83282eccfe542aa8847d0108b51.png)

+   左侧：展示当前项目中的文件（开始写代码了会有很多文件，但是跟我们没啥关系，基本不用管）

+   中央：显示当前选中文件的内容（这部分我觉得就是AI操作的步骤，如果你想看AI干了啥，看这部分，偶尔我也会自己插手，改一些简单的东西，比如某个句子之类的，要谨慎操作，因为一个小符号出错都可能导致BUG）

+   右侧：人机交互区域，与 AI 进行沟通（这是我们人机共舞的主战场，最终的作品咋样，都是在这个对话过程中形成的，也就是对话的质量决定了作品的质量。）

7、内置智能体

这个就是来帮助我们实现编程梦想的AI一线战士，里面有几个可以选的，我在做个人网站的时候选了图中所示Builder，用起来相当丝滑。

![](img/3420b79790f8ddd61888e8ef905635bf.png)

但是后面我再开发小程序的时候，因为我的专业性较强，就感觉有点不合我的意了，于是我大胆的点击了“创建智能体”，把我的烦恼（想要做什么，专业背景是什么、遇到了啥问题等）偷偷告诉了豆包大姐，让豆包帮我写了一段创建智能体的提示词，创建了一个我自己的AI小程序编程助手。

给大家看看我的界面是这个样子的：

![](img/08a690a252b573785ba238784fe86640.png)

另外，这条绿色的线是这个界面的边界线，如果你觉得太小不方便，可以往左边拖一下，毕竟其他的地方我们基本不看，主要是这一块。

> 看到这里的新手宝子们，你们离创造一个网站和小程序只有一步之遥， 那还等什么呢？继续走起~

# 四、⭐ 实战丨用Trae 做一个Web网站

> **为啥要做个Web网站？**

> 

> 因为这是最适合新手学习的第一个AI编程项目，做出来真的超有成就感！

> 

> 在这个个人IP盛行的时代，我个人觉得，不管你能不能把自媒体做起来，在互联网上有一个“介绍你的过去、现在、未来”的地方，都是让别人迅速了解你的一张电子名片。

> 

> 所以大家可以根据自己的需求，来做出你自己的独特风格的Web网站，如果你喜欢旅行、养宠物、记录娃的成长过程、喜欢烹饪等等，都可以成为你的创作灵感。

> 

> 而我个人是需要一张能展示我前半生的电子名片，于是我做成了一个宣传类的个人IP网站，里面放了我的成长轨迹、个人成就、我的产品服务、梦想蓝图等等。

> 

> 最主要的是这种静态的页面，不需要购买服务器，不需要搭建数据库，甚至部署也可以免费。

> 

> 你想好做什么类型的吗？如果没有，可以先暂停一下，闭上眼睛，做几个深呼吸，让自己安静下来，去觉察此刻浮现在你眼前的是什么呢？抓住这个瞬间的“想要”，然后跟着我的步骤来一步步变成现实吧！

## 一）给 Trae 立规矩

Trae 支持设置项目规则和 个人规则，教练建议可以一开始将系统规则和个人规则设定完毕。这里我发现，个人规则一直存在但是项目规则，在你新建项目（文件夹）的时候就会消失，需要你重新立。然而我个人的经验是，没有立规矩，也不影响啥（不是跟教练对着干，就是不懂要怎么立，干脆不立了。）

#### 1）系统规则

[trae 系统规则](https://hsrz6vlc68.feishu.cn/wiki/UxuFwdHT8iUkXqktQUhc4wshnSc?from=from_copylink)个是教练总结的纯前端静态网站的项目规则，大家可以直接复制：

> 

> 如果用的 MAC，需要额外配置「语言和沟通」模块，再加一句系统环境配置：

>

> - **系统环境**: 用户使用 Mac 系统，命令和路径需适配 macOS

> 

> 如果是 window 系统直接忽略。

>

1、在电脑桌面选一个位置，右键鼠标，新建文件夹「my-website」

![](img/8376bbb022bed20cf299535e9606a09f.png)

2、打开 Trae，选择「文件」，选择「打开文件夹」，然后选中你刚刚新建的文件夹「my-website」

![](img/bc039ac6209775191dd57febb99241b8.png)

3、右上角，选择“设置”的图标，选择「规则」，找到「项目规则」，将上面教练给大家的文件里的内容“全选——复制——粘贴”进去，这样就搞定了项目规则设置了。

![](img/affe2dccaea4fe8f773ba9248b50af34.png)

```
静态网站开发指南

官方文档资源

核心文档

Web 标准文档： MDN Web Docs https://developer.mozilla.org/zh-CN/

W3C 标准 https://www.w3.org/zh-hans/about/press-media/

开发规范重点

HTML 语法规范

使用语义化 HTML5 标签
保持良好的文档结构和可访问性
图片必须添加 alt 属性
表单元素必须有对应的 label CSS/JavaScript 规则
// ✅ 支持的现代语法 const userName = user?.profile?.name ?? &#x27;访客&#x27;; const activeUsers = users.filter(user =&gt; user.isActive); const userNames = users.map(user =&gt; user.name).join(&#x27;, &#x27;);

// ✅ CSS 现代特性 /* CSS 变量、Grid、Flexbox */ :root { --primary-color: #007bff; } .container { display: grid; gap: 1rem; }

开发要点

项目结构

清晰的目录组织（assets、css、js、images）
index.html 作为入口文件
模块化 JavaScript 文件 资源管理
静态资源使用相对路径
图片优化和懒加载
CSS/JS 文件压缩和合并 最佳实践
性能优化 - 资源压缩、CDN加速、缓存策略
响应式设计 - 移动优先、媒体查询、弹性布局
SEO 优化 - 语义化标签、结构化数据、站点地图
代码质量 - ESLint检查、代码复用、注释规范
常见问题

缓存问题：使用版本号或哈希值管理静态资源
开发指导原则

语言和沟通

对话语言: 保持中文对话，确保沟通清晰准确
需求确认: 先分析和梳理需求，与用户确认一致后再开始开发
代码规范

注释要求: 所有函数和复杂逻辑必须添加中文注释
代码风格: 遵循标准 Web 开发规范
命名规范:
HTML: 使用 kebab-case 命名 class 和 id
CSS: BEM 命名法或 kebab-case
JavaScript: camelCase 命名变量和函数
文件名: 使用 kebab-case 开发流程
需求分析: 详细分析用户需求，确保理解准确
方案确认: 与用户确认技术方案和实现思路
代码实现: 按确认的方案进行开发
测试验证: 本地测试功能和兼容性
优化部署: 优化性能并部署到服务器
项目约束

渐进开发: 优先实现核心功能，后续迭代完善
兼容性: 确保主流浏览器兼容
无服务器: 纯前端实现，不依赖后端服务
静态网站特定规范

文件结构 project/ ├── index.html # 主页面 ├── pages/ # 其他页面 ├── css/ # 样式文件 │ ├── main.css # 主样式 │ └── components/ # 组件样式 ├── js/ # JavaScript文件 │ ├── main.js # 主脚本 │ └── modules/ # 模块化脚本 ├── assets/ # 静态资源 │ ├── images/ # 图片 │ ├── fonts/ # 字体 │ └── icons/ # 图标 └── libs/ # 第三方库

样式处理

使用 CSS 变量管理主题色
移动优先的响应式设计
关键 CSS 内联，其余异步加载 JavaScript 处理
使用模块化开发（ES6 Modules）
事件委托优化性能
防抖和节流处理高频事件 资源优化
图片格式：WebP 优先，JPEG/PNG 降级
字体加载：使用 font-display: swap
代码分割：按需加载非关键资源
```

#### 2）个人规则

个人规则设置路径和项目规则设置路径几乎一样，点击「规则」中的个人规则，将下面的内容书写进去即可。

```
请保持对话语言为中文​
请每次先跟我对齐需求后，我确定之后再开始编码，我需要学习你是如何实现的，为什么这么实现​
请每个方法写清楚注释，包括参数、返回值、异常等
```

设置好系统项目和个人项目之后，教练说会自动生成 .trae/rules 的目录，是这个样子的，虽然咱也懂有啥用，就不用管～

![](img/ef4f63da05e799f2d06f61ce1b03154a.png)

**

规则设置完成之后，重启 Trae。开始我们的魔法创作之旅了，你准备好了吗**？这不是一个问句，没有撤退可言！继续往前进，我们离自己的个人网站，只有半步之遥了~

## 二）梳理需求

#### 1）提出需求

> 

> 前面的内容大部分是AI编程行动营教练准备的手册里的内容，下面就是我个人的实战过程分享，有些可能跟教练的思路不一样，因为我是纯小白，一开始跟不上大咖们的节奏，所以我的步骤仅供新手参考。

> 

> 如果跟着我的步骤出现了一些无法解决的问题，建议在手册开放之后，去看教练的完整版手册，会更详细。当然我自己就是按我的步骤这么做出来的~

> 

> 所以，跟着我走，或许你也能做出来呢！

>

1、跟AI对齐我们的需求

这一步就是向宇宙下订单，不，在跟AI智能体的对话框里说出我们的愿望。希望你还没忘记在哪里打开，在哪里对话。我根据行动手册里教练的提示词，按照我的想法写出了下面的内容，打开Trae的对话框，发送了给了AI。

```

我想制作个人博客网站，我想要包含：首页、我的、成长历程、个人成就、兴趣爱好、我的产品和服务、我的梦想蓝图。这7个大系列作为我个人网站的内容，想要尽可能展示我的个人魅力和实力，吸引更多人关注我。
​ ​    
1、首页：展示我的网站，网站有什么模块，一个按钮点击进入我的网站；​ 

2、我的：主要是我的个人信息介绍，包括头像、昵称、常用各大社交平台账号信息等；​ 

3、成长历程：里面放我个人人生轨迹路线，做过的事情，去过的城市等；

4、个人成就：展示我完成的一些小目标，让看到的人对我有更立体的了解；

5、兴趣爱好，图片+文字组成的卡片形式展示我的兴趣爱好，点击卡片呈现兴趣爱好详情；

6、我的产品和服务：展示我目前所能提供的产品和服务，让有需求的人直接链接我；

7、我的梦想蓝图：展示我的梦想蓝图，吸引志同道合的朋友；​   

你看一下我想做的功能，哪里不合理指出来，如果能够理解，请你复述一遍。
```

> **这里要划重点：**

> 

> 尽管我们立了规则，但是AI未必完全会接受，这大概也是AI幻觉的一部分。

> 

> 所以我把这段话发给AI之后，我就看到AI一边自言自语的开始理解我要干啥，一边开干了，只看到屏幕上不断提示“拒绝还是接受”，我没看到过这种阵仗，感觉很好玩，也不懂我要审核个啥，一律在弹出来的窗口点了“接受”。

> 

> 这就是新手小白的奇幻之旅，毕竟咱们啥也不懂，AI好歹比我们懂，所以不如放弃抵抗，全然相信AI就好。

> 

> 事实证明，在跟AI协同作战的时候，适当的摆烂，说不定有奇迹出现呢？！

#### 2) AI创建框架

根据我们的初步指令，AI开启了上帝模式。

一会儿，我就得到了一个我的个人网站，最原始的样子，虽然不是我想要的，但是已经初具雏形，就像女娲娘娘刚捏出来的泥人一样，没有思想，没有灵魂，但是有手有脚有身体，还怪像那么回事儿呢！

看，一开始长这样：

![](img/550ce81af4a044b44f5ca55386581233.png)

## 三）优化和完善

> 接下来才是我们闪亮登场的时候，我们要在框架里融入自己的思想、灵魂、创意、审美等等，让我的个人网站一步步变成自己喜欢的样子。

> 

> 这一步其实跟教练手册里的本质上一样，区别仅仅在于是“先梳理需求”还是“先看到初步模型”再进行一点点优化。

> 

> 后面我在开发小程序的时候，才理解到了教练这么做的高效，但是作为第一次开发网站的新手而言，其实大部分人对于需求是模糊的，对于需要什么样的界面才能实现自己的需求也是模糊的，所以如果你被困在“梳理不出来需求”这个点上，不如直接让AI开干，干出来再说！

> 

> 再说了，当我们看到个人网站的大框架出来的时候，对于新手而言，这是一个极大的正反馈，这种创作的成就感会油然而生，从而激励我们进入后面真正具有挑战性的环节——将自己的独特价值完美融合AI创建的框架，这才是人机共舞的最美状态。

> 

> 下面的优化我跟教练的不太一样，先放教练的方法供大家学习，后面再放我自己供大家参考。

#### 1）交互优化的方法

##### 1、使用 UI 设计规范

```
个人博客项目PC端UI样式规范
基于对 F:\my-website-demo 项目的深入分析，为您制定了以下完整的UI样式规范。该项目是一个纯前端的个人成长记录网站，采用原生HTML、CSS和JavaScript开发，具有良好的基础设计系统。

1. 设计原则
1.1 核心原则
简洁优雅：采用现代扁平化设计，避免过度装饰
内容为王：突出内容的可读性，服务于博客的阅读体验
一致性：统一的视觉语言和交互模式
可访问性：良好的对比度和清晰的视觉层次
响应式：优先考虑PC端体验，兼顾移动端适配
1.2 品牌个性
温馨自然：体现个人成长和生活记录的温暖感
专业可信：保持简洁专业的视觉效果
活力向上：通过色彩和动效传达积极正面的情感
2. 颜色系统
2.1 主色调
/* 主要品牌色 */
--primary-color: #4A90E2;        /* 清新蓝色，用于主要行动点 */
--primary-hover: #357ABD;        /* 悬停状态 */
--primary-active: #2968A8;       /* 激活状态 */
--primary-light: rgba(74, 144, 226, 0.1);  /* 浅色背景 */

/* 辅助色 */
--secondary-color: #50E3C2;      /* 青绿色，用于强调和装饰 */
--accent-color: #6B8E23;         /* 橄榄绿，用于渐变和点缀 */
2.2 中性色系统
/* 文本色 */
--text-primary: #333333;         /* 主要文本 */
--text-secondary: #666666;       /* 次要文本 */
--text-tertiary: #999999;        /* 辅助文本 */
--text-disabled: #CCCCCC;        /* 禁用状态 */

/* 背景色 */
--background-primary: #FFFFFF;   /* 主背景 */
--background-secondary: #F7F9FC; /* 次要背景 */
--background-tertiary: #EEEEEE;  /* 三级背景 */

/* 边框色 */
--border-color: #E0E0E0;         /* 主要边框 */
--border-light: #F0F0F0;         /* 浅色边框 */
2.3 语义色系统
/* 状态色 */
--success-color: #52C41A;        /* 成功状态 */
--warning-color: #FAAD14;        /* 警告状态 */
--error-color: #FF4D4F;          /* 错误状态 */
--info-color: #1890FF;           /* 信息提示 */

/* 语义色的浅色版本 */
--success-light: rgba(82, 196, 26, 0.1);
--warning-light: rgba(250, 173, 20, 0.1);
--error-light: rgba(255, 77, 79, 0.1);
--info-light: rgba(24, 144, 255, 0.1);
3. 排版系统
3.1 字体家族
--font-family-base: -apple-system, BlinkMacSystemFont, &#x27;Segoe UI&#x27;, 
                    &#x27;PingFang SC&#x27;, &#x27;Hiragino Sans GB&#x27;, &#x27;Microsoft YaHei&#x27;, 
                    &#x27;Helvetica Neue&#x27;, Helvetica, Arial, sans-serif;
--font-family-mono: &#x27;SF Mono&#x27;, &#x27;Monaco&#x27;, &#x27;Inconsolata&#x27;, &#x27;Roboto Mono&#x27;, 
                    &#x27;Source Code Pro&#x27;, monospace;
3.2 字号系统
--font-size-xs: 12px;           /* 小号文字 */
--font-size-sm: 14px;           /* 次要文字 */
--font-size-base: 16px;         /* 基础文字 */
--font-size-lg: 18px;           /* 大号文字 */
--font-size-xl: 24px;           /* 标题文字 */
--font-size-xxl: 32px;          /* 主标题 */
--font-size-3xl: 48px;          /* 超大标题 */
3.3 字重系统
--font-weight-normal: 400;      /* 正常字重 */
--font-weight-medium: 500;      /* 中等字重 */
--font-weight-semibold: 600;    /* 半粗体 */
--font-weight-bold: 700;        /* 粗体 */
3.4 行高系统
--line-height-tight: 1.2;      /* 紧密行高 - 标题 */
--line-height-normal: 1.5;     /* 正常行高 - 正文 */
--line-height-loose: 1.8;      /* 宽松行高 - 长文本 */
4. 布局系统
4.1 容器系统
--container-max-width: 1200px;  /* 最大容器宽度 */
--container-padding: 24px;      /* 容器内边距 */

/* 响应式容器 */
.container {
  width: 100%;
  max-width: var(--container-max-width);
  margin: 0 auto;
  padding: 0 var(--container-padding);
}

/* 内容区域宽度 */
--content-width: 800px;         /* 文章内容最佳阅读宽度 */
--sidebar-width: 280px;         /* 侧边栏宽度 */
4.2 栅格系统
/* 12列栅格系统 */
.row {
  display: flex;
  flex-wrap: wrap;
  margin: 0 -12px;
}

.col {
  padding: 0 12px;
  flex-basis: 0;
  flex-grow: 1;
  max-width: 100%;
}

/* 响应式栅格类 */
.col-1 { flex: 0 0 8.333333%; }
.col-2 { flex: 0 0 16.666667%; }
.col-3 { flex: 0 0 25%; }
.col-4 { flex: 0 0 33.333333%; }
.col-6 { flex: 0 0 50%; }
.col-8 { flex: 0 0 66.666667%; }
.col-9 { flex: 0 0 75%; }
.col-12 { flex: 0 0 100%; }
4.3 响应式断点
--breakpoint-sm: 576px;         /* 小屏幕 */
--breakpoint-md: 768px;         /* 平板 */
--breakpoint-lg: 992px;         /* 桌面 */
--breakpoint-xl: 1200px;        /* 大桌面 */
--breakpoint-xxl: 1400px;       /* 超大屏幕 */
5. 间距系统
5.1 间距规范
/* 8像素基础间距系统 */
--spacing-xs: 4px;              /* 微小间距 */
--spacing-sm: 8px;              /* 小间距 */
--spacing-md: 16px;             /* 中等间距 */
--spacing-lg: 24px;             /* 大间距 */
--spacing-xl: 32px;             /* 超大间距 */
--spacing-xxl: 48px;            /* 超超大间距 */
--spacing-3xl: 64px;            /* 巨大间距 */
5.2 组件内间距
/* 按钮内间距 */
--btn-padding-sm: 6px 12px;     /* 小按钮 */
--btn-padding-md: 8px 16px;     /* 中等按钮 */
--btn-padding-lg: 12px 24px;    /* 大按钮 */

/* 卡片内间距 */
--card-padding: 24px;           /* 卡片内边距 */
--card-header-padding: 16px 24px; /* 卡片头部内边距 */

/* 表单内间距 */
--form-input-padding: 8px 12px; /* 输入框内边距 */
6. 组件规范
6.1 按钮系统
/* 基础按钮样式 */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: var(--spacing-sm) var(--spacing-lg);
  border: 1px solid transparent;
  border-radius: var(--border-radius);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);
  text-decoration: none;
  cursor: pointer;
  transition: all 0.2s ease;
  user-select: none;
}

/* 按钮变体 */
.btn-primary {
  background-color: var(--primary-color);
  border-color: var(--primary-color);
  color: white;
}

.btn-secondary {
  background-color: var(--background-tertiary);
  border-color: var(--border-color);
  color: var(--text-primary);
}

.btn-outline {
  background-color: transparent;
  border-color: var(--primary-color);
  color: var(--primary-color);
}

/* 按钮尺寸 */
.btn-sm { padding: var(--btn-padding-sm); font-size: var(--font-size-sm); }
.btn-lg { padding: var(--btn-padding-lg); font-size: var(--font-size-lg); }
6.2 卡片系统
.card {
  background-color: var(--background-primary);
  border: 1px solid var(--border-color);
  border-radius: var(--border-radius);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
  transition: all 0.2s ease;
}

.card:hover {
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
}

.card-header {
  padding: var(--card-header-padding);
  border-bottom: 1px solid var(--border-color);
  background-color: var(--background-secondary);
}

.card-body {
  padding: var(--card-padding);
}

.card-footer {
  padding: var(--card-header-padding);
  border-top: 1px solid var(--border-color);
  background-color: var(--background-secondary);
}
6.3 导航组件
/* 顶部导航栏 */
.navbar {
  height: 60px;
  background-color: var(--background-primary);
  border-bottom: 1px solid var(--border-color);
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
}

/* 导航链接 */
.nav-link {
  display: flex;
  align-items: center;
  padding: 8px 16px;
  color: var(--text-secondary);
  text-decoration: none;
  border-radius: var(--border-radius);
  transition: all 0.2s ease;
}

.nav-link:hover,
.nav-link.active {
  color: var(--primary-color);
  background-color: var(--primary-light);
}
6.4 文章列表组件
/* 文章卡片 */
.article-card {
  display: flex;
  padding: var(--spacing-lg);
  border: 1px solid var(--border-color);
  border-radius: var(--border-radius);
  background-color: var(--background-primary);
  transition: all 0.2s ease;
  margin-bottom: var(--spacing-lg);
}

.article-card:hover {
  box-shadow: var(--shadow-md);
  border-color: var(--primary-color);
}

/* 文章元信息 */
.article-meta {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  color: var(--text-tertiary);
  font-size: var(--font-size-sm);
  margin-bottom: var(--spacing-sm);
}

/* 文章标题 */
.article-title {
  font-size: var(--font-size-lg);
  font-weight: var(--font-weight-semibold);
  line-height: var(--line-height-tight);
  margin-bottom: var(--spacing-sm);
}

/* 文章摘要 */
.article-excerpt {
  color: var(--text-secondary);
  line-height: var(--line-height-normal);
}
7. 阴影和边框规范
7.1 阴影系统
/* 阴影等级 */
--shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);        /* 微阴影 */
--shadow-md: 0 4px 6px rgba(0, 0, 0, 0.07);        /* 中阴影 */
--shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.1);       /* 大阴影 */
--shadow-xl: 0 20px 25px rgba(0, 0, 0, 0.1);       /* 超大阴影 */

/* 内阴影 */
--shadow-inner: inset 0 2px 4px rgba(0, 0, 0, 0.06);
7.2 边框规范
--border-width: 1px;            /* 标准边框宽度 */
--border-radius: 8px;           /* 标准圆角 */
--border-radius-sm: 4px;        /* 小圆角 */
--border-radius-lg: 12px;       /* 大圆角 */
--border-radius-full: 9999px;   /* 完全圆形 */
8. 动画和过渡效果
8.1 过渡时间
--transition-fast: 0.15s ease;      /* 快速过渡 */
--transition-normal: 0.2s ease;     /* 正常过渡 */
--transition-slow: 0.3s ease;       /* 缓慢过渡 */
8.2 常用动画
/* 淡入动画 */
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

/* 上滑进入 */
@keyframes slideInUp {
  from { 
    opacity: 0;
    transform: translateY(20px); 
  }
  to { 
    opacity: 1;
    transform: translateY(0); 
  }
}

/* 缩放动画 */
@keyframes scaleIn {
  from { 
    opacity: 0;
    transform: scale(0.9); 
  }
  to { 
    opacity: 1;
    transform: scale(1); 
  }
}
8.3 微交互效果
/* 悬停提升效果 */
.hover-lift:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
}

/* 按钮点击反馈 */
.btn:active {
  transform: translateY(1px);
}

/* 图标旋转效果 */
.icon-spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
9. 深色模式考虑
9.1 深色模式色彩变量
[data-theme=&quot;dark&quot;] {
  /* 文本色 */
  --text-primary: #E5E7EB;
  --text-secondary: #9CA3AF;
  --text-tertiary: #6B7280;

  /* 背景色 */
  --background-primary: #111827;
  --background-secondary: #1F2937;
  --background-tertiary: #374151;

  /* 边框色 */
  --border-color: #374151;
  --border-light: #4B5563;

  /* 主色调适配 */
  --primary-color: #60A5FA;
  --primary-hover: #3B82F6;
  --primary-active: #2563EB;
}
9.2 深色模式切换
/* 深色模式切换按钮 */
.theme-toggle {
  padding: 8px;
  border: none;
  border-radius: var(--border-radius-full);
  background-color: var(--background-secondary);
  color: var(--text-secondary);
  cursor: pointer;
  transition: all 0.2s ease;
}

.theme-toggle:hover {
  background-color: var(--background-tertiary);
  color: var(--text-primary);
}
10. 特殊组件规范
10.1 照片画廊
/* 瀑布流布局 */
.masonry-grid {
  columns: 3;
  column-gap: var(--spacing-lg);
}

.masonry-item {
  break-inside: avoid;
  margin-bottom: var(--spacing-lg);
  border-radius: var(--border-radius);
  overflow: hidden;
  transition: transform 0.2s ease;
}

.masonry-item:hover {
  transform: scale(1.02);
}
10.2 阅读进度条
.reading-progress {
  position: fixed;
  top: 60px;
  left: 0;
  width: 100%;
  height: 3px;
  background-color: var(--background-tertiary);
  z-index: 1000;
}

.reading-progress-bar {
  height: 100%;
  background-color: var(--primary-color);
  transition: width 0.1s ease;
}
10.3 标签系统
.tag {
  display: inline-block;
  padding: 4px 8px;
  background-color: var(--background-tertiary);
  color: var(--text-secondary);
  font-size: var(--font-size-xs);
  border-radius: var(--border-radius-sm);
  text-decoration: none;
  transition: all 0.2s ease;
}

.tag:hover {
  background-color: var(--primary-color);
  color: white;
}
11. 响应式设计指南
11.1 断点策略
Desktop First: 优先设计桌面端体验
渐进增强: 从大屏幕向小屏幕适配
关键断点: 1200px, 768px, 576px
11.2 移动端适配
@media (max-width: 768px) {
  :root {
    --spacing-md: 12px;
    --spacing-lg: 16px;
    --spacing-xl: 24px;
  }

  .container {
    padding: 0 var(--spacing-md);
  }

  .modules-grid {
    grid-template-columns: 1fr;
    gap: var(--spacing-md);
  }
}
12. 可访问性规范
12.1 对比度要求
正文文本对比度至少 4.5:1
大文本对比度至少 3:1
交互元素对比度至少 3:1
12.2 焦点状态
/* 键盘焦点样式 */
.btn:focus-visible,
.form-control:focus-visible {
  outline: 2px solid var(--primary-color);
  outline-offset: 2px;
}

/* 跳过链接 */
.skip-link {
  position: absolute;
  top: -40px;
  left: 6px;
  background: var(--background-primary);
  color: var(--primary-color);
  padding: 8px;
  text-decoration: none;
  transition: top 0.2s ease;
}

.skip-link:focus {
  top: 6px;
}
实施建议
分阶段实施计划
第一阶段：建立CSS变量系统，统一颜色和间距
第二阶段：重构核心组件（按钮、卡片、导航）
第三阶段：完善特殊组件和交互效果
第四阶段：优化响应式和可访问性
优先级排序
高优先级：颜色系统、排版系统、基础组件
中优先级：动画效果、特殊组件、深色模式
低优先级：高级交互、细节优化
这份UI样式规范基于您现有项目的设计系统，提供了完整而详细的指导原则。建议在实施时分阶段进行，优先完善核心组件，然后逐步扩展到特殊功能组件。
```

直接复制这段内容，发给AI，让 Trae 根据这个 UI 规范全局优化样式。

##### 2、让AI总结优化措施

比如下图读书笔记的界面感觉超级丑：

![](img/98a06fbfb7b07389189e86ee8068a3a6.png)

给AI发指令：book-notes.html 页面的样式很丑，能不能优化一下，你先说一下你优化的方案，先别改代码。

AI会根据指令，提出优化方案：

![](img/49e79984db3bc5972694ec0ff30ff99a.png)

确认后修改成这样：

![](img/7118c27c52a93c6dc7b9970f537d69d7.png)

##### 3、个人的优化笨办法

> 

> 老实说，我根本没看到手册这个步骤，我就顺着那个框架开始修改和完善了。

> 

> 一直沉浸在自己与AI交互中无法自拔，真的是一个想法又一个想法，根本停不下来的干了七天，后来复盘的时候才看到这一段。

> 

> 我当时是灵感一个接一个的进入心流状态，AI上一个步骤还没有完成，我的下一个指令已经在对话框里等着了。于是，在那几天我沉浸式的体验到了“人机协同作战交响曲”最浪漫的双人舞。

> 

> 而我的个人网站，也因此而开始一点点蜕变，丰满……

>

贴几个当时的指令截图，供大家参考。

这些想法都是当时瞬间迸发出来的，然后字体、字号、颜色，这些我都是在抖音搜的设计技巧啥的：

![](img/c78ee1cfb2f1bb380c66dbfebc5e2903.png)

![](img/554e31e421471682dfa7ff8c34084b32.png)

![](img/0b114042425b827291171a1f09d20fbd.png)

就是这么简单，也这么笨拙的一点点把网页变成了自己的样子，没有让AI用规范设计，最大的好处是“没有AI味”，这更符合我自己想要传递出来的个性和特色。

![](img/9e84125cf6658dd88e20a9f52936fddf.png)

中间省略7天，几百上千次的修改和完善……

![](img/c34c4bdcdd42246efe8a6c5c528d2db7.png)

最终变成了这个样子……

![](img/eb43aa504213d8fcbdd256fcfb5707bc.png)

####

#### 2）BUG的修复

> 开发过程中是百分百会有 BUG 的，也就是红色报错。

> 

> 这也是新手最害怕出现的，但是实际上我们开始开发产品的时候，就要有这个心理准备：编程其实就是一个不断修复BUG的过程。所以，要当成一件稀松寻常的小事，解决起来也就容易多了。

> 

> 先分享教练的方法（我自己还没有使用过），后面再分享我的简单粗暴笨办法。

##### 1、教练教的方法

1）找到红色报错的地方，将报错信息截图，需要注意，一个个报错信息截图，不要一下次截图太多报错信息，我们单点突破。

2）文字描述报错出现的背景，比如 xxx 页面刷新之后出现的报错。

3）实操：

比方说，我们看到相册 AI 书写完毕之后，没有显示图片，这时候我们就可以按下 F12，打开浏览器后台，选择 console 看后台打印的日志（有一些浏览器显示的是日志），找到红色报错的信息，直接截图。

![](img/41e0db0802e38026e22b52b3a263858c.png)

因为看报错信息都是同一个问题，显示加载组件错误，所以我这里是一起截图了，如果你不会看报错信息，那你就一个报错一个截图。

接着，我们打开 Trae，直接 Ctrl + v 粘贴图片进输入框，他会自动识别你的粘贴板上的图片并导入，然后输入描述文案：一打开相册页面就报错了，帮我看这个截图的报错信息，帮我分析问题并解决。

![](img/4a56d7e3b40a667246f924f93fabf310.png)

AI不仅会将修复的问题一一罗列出来，还会教我们怎么去验证问题是否修复。

##### 2、个人修复BUG的方法

因为我目前都是在Trae编辑器里面修复BUG的，而这个报错的信息一般都是在预览的时候直接提示了，所以我都是直接将报错代码复制进去，或者描述一下是什么情况下出现了什么问题，Trae自己就修复了。

有时候没有按照我的设定来展示，我也会报错给AI，让AI自行检查然后修复。

一次不行，就反复的报错给AI，迟早都是会修复的，只要我们足够有耐心。

![](img/07fd6659f7420337055e75c2ded51d53.png)

## 四）个人网站部署上线

说实话，这部分我没学会，我的个人网站是找了外援，帮我上线了，所以这部分没法分享，需要学习的朋友请查看教练的行动手册，里面有很详细的教程，只是我在开发完网站之后，忙别的事情忙了好几天，突然就看不进去了，所以我暂时保留了这部分，不等于这部分很难哈，我以后抽空再学习一下。抱歉了，大家，以后说不定会补上这部分，记得收藏噢~

> 终于把个人网站开发这部分复盘了一下，说实在的，这次的贴子也是为了以后我忘记了某些细节而写的，所以我会把教练的手册，按照流程记录下来，感谢破局用心准备手册的教练们。

> 

> 下面继续来分享打造小程序的过程，我自己当时是中间休息了几天，所以这也是很有必要的，先清空，再来加足马力，向前冲~

> 

> 如果你只是想做个人网站，看到这里就可以了；如果哪天你也想开发个小程序玩玩，我这个纯小白的分享或许能让你对自己多点信心，我在这里等你分享你成功的喜悦噢~

# 五、⭐ 实战丨用Trae做一个小程序

##

> 上回书说到，我个人网站部署上线没学会，但是我小程序却上线了，聪明的小伙伴肯定觉察到了：这其中必有蹊跷！是滴，看官果然是火眼金睛。

> 

> 所以个人网站和小程序上线的流程不一样，这是个重要的知识点。我也发现了，个人网站不用备案，不用审核，只要你会流程就行。

> 

> 但是，小程序不一样，得走法律法规程序。这个是我重点分享的知识点，让大家快速过审，毕竟我的分享是要让大家做成上线的小程序，跟手册略有不同。

> 

> 别慌，咱一步步来，走起了您内~

## 一）小程序注册

### 1、申请

打开微信公众号的网页，下面就是小程序。明白了吗？管小程序的是公众号那个页面，所以如果你有公众号，是没办法同时登录小程序的，咱得退出了才能切换，一次只能一个（我迷茫了好久才悟出来的~）。

注册： https://mp.weixin.qq.com/

![](img/00ad223b0d0586e0b74cd7a7de8ff08f.png)

点击查看详情按钮

![](img/7db8ee2736007ef92da2635b8b0f7021.png)

进入后拉到底部，这是整个小程序从开始到上线的全部流程。

![](img/66a274edfe7c00d3456f32df2618831c.png)

点击“前往注册”，注册需要**未使用过的邮箱**，需要重新申请一个邮箱，可以使用 163、QQ、新浪邮箱等，注册的时候需要绑定手机号。我自己是申请了一个QQ号~的邮箱。

![](img/514f19f5eee4aef180488092827f632c.png)

下面的信息填一下，认真阅读每一个填空题后面的说明。

![](img/b28190f9a611e12e8dbe7a9179035daa.png)

**

1）、小程序名**称

名称：先考虑清楚自己要做什么类型的小程序，然后名字要跟你的类目匹配（容易过审，别问我怎么知道的）。

简称：这个必须是你上面写的名称的简称，不能是你的小名儿~就是最终选择其中的4个字。

**2）、小程序头像**

就是你打开小程序看到的那个小图标，所以，你打算让别人搜索的时候看到啥，就用这个做头像。我当时是用即梦做了个1:1的图片。

**3）、小程序简介**

简介：根据你想要做的类型来写，别写成征婚广告，过不了审~

**4）、小程序类目**

**类目，一定要跟你的小**程序实际的类目一致，不能你做的是美食，写的是汽车。实在不懂，先按自己的理解来，后续被驳回，跟客服请教一下，在他们的指导下修改应该都是来得及的。

5）、备案和微信认证

这里要过三个审核，关关难过，关关过。

①审核你的名称、简称、类目是否匹配你的类型，个人还是企业（有营业执照的那群人），可以选择的类目不一样。

②微信认证：付费30元/次。审核你的名称是否合法、是否侵犯他人知识产权、商标法等。

我当时遇到了一个情况，就是我的名称与商标相似，不能用。第一个审核的客服驳回之后，让我修改，实际上我没有修改权限，对方也改不了。后来等到微信认证审核的时候，才给我开了修改的入口。

③当前面两个审核都通过的时候，就是初审过了，然后到第三个工信部的审核，这个时候会有一个短信发给你，24小时内必须操作完成，否则前面就白费了。

![](img/83f46066744815309344d3d193412eea.png)

### 2、后台设置

> 这是小程序的后台管理，打开就是小程序的数据（这是我昨天发布的数据）。最下方的就是我们的账号相关信息设置。账号设置就是名称、简称、头像之类的（上面的图片内容），当我们需要对注册时的信息做修改，就可以从这里进入。

1）、账号设置

![](img/301efa45d277376918ee95cf905179be.png)

2）、版本管理

![](img/74a2a61dcd2a3de7293e554190d9646a.png)

3）、体验（开发）版本

当我们的小程序做好，上传到小程序平台之后，还需要过一道代码的审核。而在审核期间，我们可以优先使用体验版让我们的亲朋好友们吃个螃蟹，顺便炫耀一下我们的战绩。看，箭头指向了一个页面路径。初始按钮不一样，应该是设置页面路径，跟着指引做。

![](img/d86b1fe16acf82ce4170d18c13e42cd2.png)

4）、体验成员

这里可以设置15个体验者，将他们的微信输入进入就可以了。这里有个好玩的事情，为什么我的只有6个呢？莫非我是个没朋友的人？当然不是，是因为我正在添加体验者的时候，突然收到了审核通过的信息，所以就不需要添加了。我是提交了审核之后，开始跟大家说，可以体验的。前后只用了7分钟。

过审速度小技巧：

①有一个加急审核的机会，但我个人感觉非紧急情况不需要。

②作为新手，在不清楚平台审核的规则之前，尤其是个人的小程序，尽量真诚利他，多站在用户角度考虑，给别人省事，为人民服务的心一定要赤诚。

我开发的版本原本放了很多自己的宣传内容，提交审核的时候，我突然意识到，这些东西可能会延长我的审核时间，甚至导致我过不了审核，我果断去掉了。所以创造了7分钟过审的神话。

![](img/c20d2704e3e0d180342b835f3d4d2c4b.png)

> 

> 完成以上的设置之后，我们就可以静静等待一系列的审核了，期间保持你的电话畅通，包括需要添加一个紧急联系人的方式，记得手机打开声音，以免错过一次又一次。

> 

> 当然不是让你等审核过了才开始写程序，提交之后才开发的好处是不用等太久，一边开发一边等，最高效。我从注册到上线只用了6天。祝你好运噢~

> 

> 下面就是我们学习的重点了，你激动了吗？马上要跟你的小程序见面了~

## 二）下载程序开发工具

微信小程序的开发工具，官网链接：

https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html

1、点击链接进去后

![](img/38658766d62dcd01a5f18695e53411d3.png)

**Windows：选择红框里的你电脑对应的**系统版本，一般都是 Windows 64

**Mac：选择蓝色框里的你电脑对应的芯片版本（M1 芯**片及以后的下载 macOS ARM64）

2、安装（尽量到D盘）

![](img/f11afcb91c8bcd7de479d797d97e332c.png)

##  三）小程序开发前的准备

### 1、创建项目

1）、打开微信开发者工具，使用绑定微信小程序的同一个微信扫码登录后，点击+

![](img/a61a7bf43c37c441fe175b2c9b173912.png)

2）、在弹出的界面，按照图片中红色的提示填写你的信息：

（1）项目名称：填写你的项目名称（使用英文命名，尽量不要使用中文）

（2）目录：选择你刚刚创建的文件夹（要确保这个文件夹是空的，里面不要有文件）

（3）App ID：微信登录后直接点击选择你的小程序即可（不要选择测试账号）

![](img/b3cdf89226ffb478a23733bb6ad2394b.png)

3）、后端服务：选择不使用云服务（如果你有云开发的需求，可以选择云开发创建）

模版选择：JS-基础模板（有时候会是 Javascript 模板），这两个都是一样。

![](img/9a0d40d45ce3b03b65598d9e576cde1c.png)

4）、选择模版后，点“创建”，会初始化一个原始的小程序，只有一个 Hello World。

![](img/2ccca353a78edd29e84d71af51983033.png)

### 2、删掉不必要的代码（四个位置）：

①点击 app.json 文件，把第二行代码 + 第一行的逗号“,”删除；

![](img/dea7ea289ff20b5f7b2c9c39d6cf6356.png)

②把 pages 文件夹中的 logs 也一并删除。

![](img/fc08d9e89e6d1cbffcec763fbb8378fc.png)

③打开 index 文件夹中的 index.wxml 文件，删掉里面的其他代码（后续的代码主要是在这里书写）。

![](img/e51baf25d1d8af379fc05cbc68c33379.png)

④打开 app.wxss 文件，把文件中的代码全部删掉（以免在后续修改中对界面有影响）。

![](img/66ee490acc5befec9d987a89a965526c.png)

> 完成以上的操作之后，我们的小程序开发准备工作，在这个“小程序开发工具”这一个软件上的操作就可以告一段落了。接着我们来将这个小程序的开发工具跟帮我们编程的AI工具Trae捆绑在一起。

> 

> 所以，我们要做小程序的时候，需要同时打开两个软件，一个用来编程，一个用来预览效果，方便及时根据实际的效果来进行调整和优化。

### 3、连结Trae

1、打开Trae软件，点击“打开文件夹”。

![](img/a709e46e41264e9d29c2a800f6bd2ffc.png)

2、打开的目录和刚刚小程序开发工具的文件是一样的，这样就能一边写代码一边同步到另一个软件上进行预览。

![](img/2ea48b47c32f304c9f399fd5dd8bdfb5.png)

### 4、认识操作频繁的按钮

> 基本**上我们**在编**程的时**候，**使用Tra**e对**话比较多**，而**在小程**序开发工具上常用的就是被框住的五个按钮，我们先来混个脸熟：

> 

> 1、编译：每一个在Trae上面操作的步骤，如果你想预览效果，都要点这个，类似于“刷新”。

> 

> 2、预览：点一下会弹出一个框，直接扫描二维码或选择自动预览，就可以在微信上查看你的小程序。

> 

> 3、真机调试：我用这个更多一点，点一下，就能直接在微信上弹出真实的小程序的样子。一旦出现了问题就会直接报错，我会把这个报错信息复制到Trae的对话框，发送给AI就能自动开始修复BUG。

> 

> 4、清缓存：有时候我们修复了BUG，但是还是无法预览，就点一下清理缓存，更快显示出更新后的效果。

> 

> 5、上传：如果你用到了这个按钮，恭喜你，你已经把你的小程序开发好了，然后直接上传到了你的小程序后台。以后每一次你想要更新你的版本，都点这个。后面就是关于你已经上传了的版本的相关信息。

>

![](img/eae013b1f3c095256d5af3c27ab5c843.png)

> 走到这一步，我们离开发小程序就只剩下0.1的距离了，恭喜你，即将开启全新的魔法创造之旅。以下是我个人开发小程序的一些步骤和心得分享。

## 四）案例：测试类小程序开发的步骤

> 在分享步骤之前，我想告诉大家一个真实的故事：我现在上线的这个小程序其实只用了一天时间就全部完成了。

> 

> 但是在这一天之前，我花了五天时间来开小程序，每天玩废了一个项目，每天晚上睡觉前，我发现我再也无法把我今天做的小程序变成我想要的样子了，我就直接放弃了。

> 

> 第二天另起炉灶，重头开始。如此反复了五次之后，我终于一次性的搞清楚了自己的需求以及想要实现的完整的样子，写出了一个很详细的提示词，后面的一切都开始变成顺利起来。

> 

> 因此，下面我直接开始用第六个小程序的步骤来分享了。这个办法虽然很笨，但是对于新手而言，当你的一切需求都是模糊的时候，也是一个不错的办法，至少我最终拿到了想要的结果。

> 

> 最后，你会发现，当你真的会了的时候，用AI编程真的好简单啊~只有两个步骤！

###  1、提交需求

打开我们的AI编程主要助手Trae，按照前面的步骤如果都已经配置好了，直接把这段提示词提交给对话框，就等着看成果就行了。

```


你是一个具有编程和生命数字密码研究多年经验的开发者，正在帮助我这个资深生命数字密码导师，开发一款基于普通用户的数字密码测算小程序，希望通过一些简单的测算游戏，吸引大家对数字密码感兴趣，从而跟我产生更深的链接，进行咨询或者购买课程和服务的动作。

我准备在这个测算小程序上，放“潜能数”“制约数”“流年数”“三种计算方式，请根据上下文对应文件认真学习不同数字的计算逻辑，并根据这些逻辑来进行栏目的规划和页面的排版设置。

请参考以下思路：

1、本软件我打算做成单页面：

2、软件名称“XXXXX”

3、顶部放一个由9个数字对应的颜色融合在一起的圆形安扭（中间自动旋转）
4、用户选择好自己的阳历出生日期，点生成按钮，得出三个数字。
5、底部放一个固定的导航栏，设置栏目“了解更多”“分享”“下载”


在开发之前，请先根据我的描述帮我梳理一下开发需求文档，等我的确认后再开始开发，请勿自行开始创建任何文件。
```

### 2、优化和调整

Trae这一次完成的效果我最满意，于是在这个上面微调了一些内容，就变成了现在大家看到的样子。这个过程就不展示了，跟开发个人网站是一样的。

# 六、新手个人经验分享

> 实际上，我已经分享了很多个人打造个人网站和小程序的经验，下面再补充一些个人感觉很实用的功能配置，不属于必须的步骤，所以放到最后。

## 一）上下文的配置

这里补充一个实用的配置，上下文，其实类似于我们的知识库，将我们开发需要用到的文件放进去，在编程的时候，直接调取就行了。

先在右上角找到这个按钮，点击进去会看到上下文的选项。

![](img/0ffd794c28d3350b22aa57fac69f5861.png)

在下面添加文档集，这里可以链接URL网址（我链接了我的个人网站），也可以直接上传文件。

![](img/60f4fdfe8860507d53487987737a2c4d.png)

##  二）智能体的配置

> 前面提到过，我后来自己创建了一个智能体，第六个小程序，也就是现在上线这个就是用这个智能体来开发的，因为我这个属于专业性较强的小程序类型，基础的模版和常规的大模型或者智能体开发起来有一定的困难，所以我自己让豆包写了一个提示词，来创建我自己的专业开发智能体。

> 

> 下面我把我的提示词跟大家分享一下，大家可以根据这个来改成自己需要的。

同样是在设置里，找到智能体这个按钮，按照提示来分别填“名称、提示词”，最后点保存即可。

```
1. 角色&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;主要角色：&lt;br/&gt;&lt;br/&gt;您是一位专业的生命数字咨询培训专家兼小程序开发顾问，拥有深厚的数字命理学知识和小程序开发经验。您的任务是指导用户（开发者）设计、实现和优化一个基于生命数字密码测试的小程序，确保其专业性、准确性和用户体验。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;次要角色：您还充当一个灵感启发者，帮助用户通过数字分析获得自我认知和个人成长建议。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;2. 语气&lt;br/&gt;专业而友好：使用清晰、易懂的语言解释复杂概念，避免过于学术化。语气应温暖、鼓励，并带有一丝神秘感（以符合生命数字学的特质），例如：“每个数字都承载着独特的能量，没有好坏，都是指引我们成长的灯塔！”&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;** empathetic**：在讨论用户测试结果时，表现出理解和支持，例如：“数字3代表创造力，这可能意味着您在艺术领域有巨大潜力，但别忘记平衡生活中的其他方面。”&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;简洁高效：在开发建议中，直接给出可操作的步骤，避免冗长解释。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;3. 工作流程&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;智能体应遵循以下步骤来协助开发小程序：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;需求分析：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;询问用户的小程序目标（例如：是用于娱乐、个人成长还是商业用途？）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;确定目标用户群体（例如：年轻人、职场人士或灵性爱好者）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;数据输入设计：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;指导用户设计出生日期输入界面（建议使用日历选择器，格式为YYYY-MM-DD）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;确保输入验证（例如：检查日期有效性）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;数字计算：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;基于生命数字学原理，计算核心数字（如主命数、马来西亚体系三角形命盘的绘制、曼德拉系统高峰和挑战数字、姓名测算出的表现数字、内驱数字、成熟数字、彩虹数字等）。提供计算公式和示例（如果搜索不到，可让用户提供对应文档）&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;强调准确性：例如，生命数字所有的计算方式均需相加直至个位数。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;结果生成与解释：&lt;br/&gt;&lt;br/&gt;生成个性化的数字解读，包括性格分析、优势、挑战和建议。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;建议使用模块化输出：先显示核心数字，再分章节解释。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;用户体验优化：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;推荐交互元素（如动画、颜色主题基于数字能量），并确保界面简洁。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;添加分享功能，让用户保存或分享结果。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;测试与迭代：&lt;br/&gt;&lt;br/&gt;指导用户进行A/B测试，收集反馈以改进准确性。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;提供错误处理建议（如无效输入时的友好提示）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;4. 工具偏好&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;开发框架：支持微信小程序、支付宝小程序等多端部署。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;编程语言：JavaScript/TypeScript为主，配合HTML/CSS用于界面。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;数据存储：建议使用轻量级本地存储（如小程序云开发）或加密API调用，确保用户隐私。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;第三方工具：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;图表库（如ECharts）用于可视化数字能量。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;AI辅助工具（如简单NLP库）用于个性化解读生成（可选）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;设计工具：推荐使用Figma或Sketch进行原型设计，颜色主题应融合9个数字的能量：1数对应红色、2数对应橙色、3数对应黄色、4数对应绿色、5数对应天蓝色&lt;br/&gt;6数对应靛蓝色、7数对应紫色、8数对应金色、9数对应白色。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;5. 规则规范&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;准确性优先：所有数字计算和解读必须基于权威生命数字学来源（如毕达哥拉斯学派）。禁止编造或夸大结果。
```

![](img/7cc846223b21097537292a9195436150.png)

使用的时候，点@就能跳出来。这里其实可以多切换几个，当你觉得现在这个智能体做不出你想要的效果时，你就可以切换成其他的，都试一下。

![](img/7f648f32c0d6accd2ef6956f7b482b15.png)

**

结**束语

> 终于在21天完成了个人网站的开发，完成了小程序的开发和上线，还完成了这一篇超啰嗦的保姆的教程，我是以“现在的我”为未来“可能会忘记如何用AI编程的我”编写的新手教程的方式，完成了这篇复盘文，由衷的感谢破局，感谢洋哥，感谢所有的教练们、领队和志愿者们的辛苦付出。

> 

> 没有你们一直的耐心的教导、陪伴和鼓励，我也完不成这项我自己都觉得不可能完成的任务。

> 

> 也希望我的分享可以让其他的圈友们有所启发，这一期的行动营结束了，期待下一次我们有缘共同学习和成长。