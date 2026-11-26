# 零基础用Trae上线小程序和个人网站（新手速成手册）

## 写在开头

先做个自我介绍：我是小艾，46岁，破局社群的成员已经7个月。在加入AI编程行动营之前，我连“编程”具体指什么都搞不清，完全是零基础。但我还是在行动营里立下flag：21天之内，做出个人网站和微信小程序。结果，目标真的达成了。

这篇复盘是写给那些对AI编程心动却迟迟不敢尝试的朋友。希望你也能像我一样，在行动营里抓住机会，乘风破浪，实现编程梦想，拥有自己的电子名片和产品。

## 第一部分：成果展示

先看看最终交付物：

- 个人网站：7天搞定，地址 https://aiparty.art/xiaoai/
- 微信小程序：6天上线

![](img/4f5332975109d05f50bbe50ed5defbc0.png)

微信搜“艾的数字测试”就能体验。

![](img/0a91d99b1c68a5c6bd471df3adcd27e6.png)

## 第二部分：给新手的定心丸

拿到结果后，我想对还在观望的朋友说：先放下“我不会写代码，所以做不出网站”“编程太难，学不会”这些想法。因为我们不是来系统学编程的，大模型时代，没必要死磕传统代码语法，看不懂代码也没关系。

我们要学的核心是“如何更好地与AI协作，开发出想要的产品”。说个小秘密，我试过很多AI项目，只有接触AI编程后，才真正尝到“人机协作”的甜头，那种内啡肽飙升的感觉太棒了。如果你还在犹豫要不要继续看，那我就开始分享干货了！

## 第三部分：Trae安装与配置

### 为什么选Trae？

因为看到这样一句话：零基础新手做网站，一个能看、能展示、能分享的网站，是最合适的AI编程入门项目。太心动了，所以我再也没看别的编程软件（主要是现在用不上，先聚焦！再说一遍：先聚焦！）

### 一）Trae软件安装

去Trae官方网站下载安装。跟着我来，看到一样的界面就对了。

第一步：点击右上角安装按钮 https://www.trae.com.cn/

![](img/cba5224a6bda5854a52e8758c47e2f6b.png)

第二步：点击同意。

![](img/4d586816f0e27a0139d67a98f0084e78.png)

第三步：点击下一步，安装完成。

第四步：Trae首次启动时，看到页面后点击“开始”进入初始化配置。

![](img/606ef092ea497bb7292d39d465eaf7c9.png)

第五步：选择喜欢的主题和语言。

![](img/8e311f8ae05073c7b25ea42855fd1bb5.png)

第六步：出现某个页面时，新手可以直接跳过（后续需要时可以让AI自己安装，这是个人经验）。

![](img/05877bc7e8994d2c5a535764b83f3998.png)

第七步：点击登录，使用手机号短信验证码登录。

安装完成！恭喜你，你已经超越了全球99%的非程序员，因为电脑上现在多了一个能创造互联网世界的“秘密武器”——给自己鼓个掌吧！（我当时可是发了朋友圈炫耀一番。）

九又四分之三站台已开启，霍格沃茨的上课铃声响起，赶紧离开麻瓜世界，开始魔法师的学习之旅吧！（注：“魔法师”只是个代称，和编程圈的“魔法”完全没关系，别害怕。）

### 二）建立项目（网站和小程序都要这一步）

进入Trae，能看到左右两个区域。左侧用于添加文件，右侧是主战场（如果不小心关闭，按Ctrl+U可以唤醒AI助手，和它一起玩编程游戏）。这个区域是我们主要操作的地方，其他部分基本不用管。

![](img/25d22285e769b9f093ce0791fdef56af.png)

在桌面上新建一个空项目文件夹（用英文或拼音命名，方便后续部署），位置选桌面最容易找到：

![](img/7b91bf95b13e5b9c86d047cdcb07af42.png)

点击“打开文件夹”按钮，选择刚刚建好的项目文件夹：

![](img/0423130ca2749af70d87c6ca2a0103a3.png)

（为了防止你忘记在哪里打开，这张图还能再次派上用场）

![](img/0f463f28acc07a99061796f123ee9b8a.png)

点击信任文件夹并继续：

![](img/76619353d09bb53751997f98d16282e7.png)

点击信任作者：

![](img/03fccae6dc51e018baf2a34f585a2e59.png)

完成项目创建后，界面长这样：

![](img/80b6a83282eccfe542aa8847d0108b51.png)

- 左侧：显示当前项目里的文件（等写代码时会有很多文件，但和咱们关系不大，基本不用管）
- 中间：展示当前选中文件的内容（这部分基本是AI操作的步骤，你想看AI做了什么，就看这里；偶尔我也会自己插手，改一些简单的文字，但要小心，哪怕一个小符号错位都可能导致BUG）
- 右侧：人机交流区，和AI对话（这是人机共舞的主战场，最终成品好不好，都取决于对话质量，对话质量决定作品质量）

内置智能体：

这就是帮我们实现编程梦想的AI一线战士，里面有几个可选。我做个人网站时选了图中的Builder，体验相当丝滑。

![](img/3420b79790f8ddd61888e8ef905635bf.png)

但后来开发小程序时，因为我专业需求较强，觉得不太合心意，于是大胆点击了“创建智能体”，把自己的困扰（想做什么、专业背景是什么、遇到了什么问题等）悄悄告诉了“豆包大姐”，让豆包帮我写了一段创建智能体的提示词，从而创建了属于我自己的AI小程序编程助手。

给大家看看我的界面是这个样子的：

![](img/08a690a252b573785ba238784fe86640.png)

另外，界面上有一条绿色边界线，如果觉得太小不方便，可以向左拖动，因为其他地方基本不用看，主要就在这一块。

> 看到这里的朋友，你离创造一个网站和小程序只有一步之遥，还等什么呢？继续走起～

## 第四部分：⭐ 实战——用Trae做个人网页

### 为什么要先做个人网页？

因为这是最适合新手学习的第一个AI编程项目，做出来真的超有成就感！

在当下个人IP盛行的时代，我觉得不管你能不能把自媒体做大，在互联网上有一个“介绍你的过去、现在、未来”的地方，都是让别人快速了解你的一张电子名片。

所以大家可以根据自己的需求，打造独特风格的网页。喜欢旅行、养宠物、记录孩子成长、热爱烹饪，都能成为创作灵感。

我自己需要一张能展示前半生的电子名片，于是做了一个宣传类的个人IP网页，里面放了成长轨迹、个人成就、产品服务、梦想蓝图等内容。

最重要的是，这种静态页面不需要购买服务器，不需要搭建数据库，部署甚至可以免费。

你想好做什么类型了吗？如果没有，可以先暂停一下，闭上眼睛，深呼吸几次，让自己安静下来，感受此刻脑海中浮现的是什么？抓住这个“想要”，然后跟着我的步骤，一步步把它变成现实！

### 给Trae定规矩

Trae支持设置项目规则和个人规则，教练建议一开始就把系统规则和个人规则设好。我发现，个人规则会一直保留，但项目规则在新建项目（文件夹）时会消失，需要重新设立。不过依我个人经验，不立规矩也不影响什么（不是跟教练对着干，就是不懂怎么立，干脆不立了。）

#### 一）系统层规则

有一个教练总结的纯前端静态网站项目规则链接，大家可以直接复制：

[trae 系统规则](https://hsrz6vlc68.feishu.cn/wiki/UxuFwdHT8iUkXqktQUhc4wshnSc?from=from_copylink)

如果用的是Mac，还需要在「语言和沟通」模块额外加一句系统环境配置：

- **系统环境**：用户使用Mac系统，命令和路径需适配macOS

如果是Windows系统，直接忽略这一条。

1、在电脑桌面选个位置，右键新建文件夹「my-website」

![](img/8376bbb022bed20cf299535e9606a09f.png)

2、打开Trae，选择「文件」→「打开文件夹」，选中刚刚新建的「my-website」

![](img/bc039ac6209775191dd57febb99241b8.png)

3、右上角点击“设置”图标，选择「规则」，找到「项目规则」，把上面链接里的内容“全选→复制→粘贴”进去，项目规则就设好了。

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

#### 二）个人层规则

个人规则的设置路径和项目规则几乎一样，点击「规则」里的个人规则，把内容写进去就行。

```
请保持对话语言为中文​
请每次先跟我对齐需求后，我确定之后再开始编码，我需要学习你是如何实现的，为什么这么实现​
请每个方法写清楚注释，包括参数、返回值、异常等
```

设置好系统规则和个人规则后，教练说会自动生成.trae/rules目录，长这样，虽然我也不太清楚具体用处，就不管它了～

![](img/ef4f63da05e799f2d06f61ce1b03154a.png)

规则设置完成后，重启Trae。开始我们的魔法创作之旅，你准备好了吗？这不是一个问句，没有退路可言！继续往前，离自己的个人网站只差半步之遥了～

### 下达需求

前面大部分内容来自AI编程行动营教练准备的手册，下面是我个人的实战分享，有些步骤可能和教练思路不同，因为我是纯小白，一开始跟不上大佬的节奏，所以我的步骤仅供新手参考。

如果跟着我的步骤遇到了无法解决的问题，建议在手册开放后，去看教练的完整版手册，会更详细。当然，我自己就是按我的步骤做出来的～

所以，跟着我走，说不定你也能做出来！

1、跟AI对齐需求

这一步就像向宇宙下订单，不，是在AI智能体的对话框里说出我们的愿望。希望你还记得在哪里打开对话框，在哪里和AI对话。我根据行动手册里教练的提词，按自己的想法写了下面的内容，打开Trae对话框，发给了AI。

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

> 尽管立了规则，但AI未必完全接受，这大概也是AI“幻觉”的一部分。

> 所以我把那段话发给AI后，就看到AI一边自言自语地理解我要干嘛，一边开干了，屏幕上不断弹出“拒绝还是接受”，我没见过这种阵仗，也不知道要审核什么，弹出来的窗口统一点了“接受”。

> 这就是新手小白的奇幻之旅，毕竟我们什么都不懂，AI好歹比我们懂，所以不如放弃抵抗，完全相信AI就好。

> 事实证明，跟AI协同作战时，适当“摆烂”，说不定就会有奇迹出现？！

#### AI出初稿

根据我们的初步指令，AI开启了“上帝模式”。

没过多久，我的个人网站原始版本就出现了。虽然不是我想要的，但已经初具雏形，就像女娲娘娘刚捏出来的泥人，没有思想、没有灵魂，但有手有脚有身体，还挺像那么回事儿！

看，一开始长这样：

![](img/550ce81af4a044b44f5ca55386581233.png)

### 打磨细节

接下来才是我们闪亮登场的时候，要在框架里融入自己的思想、灵魂、创意和审美，让个人网站一步步变成自己喜欢的样子。

这一步和教练手册里的本质一样，区别只是“先梳理需求”还是“先看到初步模型再优化”。

后面我开发小程序时，才理解到教练这么做的高效。但作为第一次做网站的新手，大多数人对需求是模糊的，对什么样的界面能实现需求也是模糊的。所以如果你卡在“梳理不出需求”这个点上，不如直接让AI开干，干出来再说！

再说了，当我们看到个人网站的大框架出来时，对新手来说是巨大的正反馈，这种创作成就感会油然而生，激励我们进入后面真正有挑战性的环节——把自己的独特价值完美融入AI创建的框架，这才是人机共舞最美的状态。

下面的优化方法，我先放教练的供大家学习，后面再放我自己的供大家参考。

#### 1、交互优化思路

##### ① 使用 UI 设计规范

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

把 UI 规范原文直接贴给 AI，请 Trae 按照规范对全站样式做统一调整。

##### 2、先让 AI 提出优化方案，再确认修改

以阅读笔记页面为例，界面实在难看：

![](img/98a06fbfb7b07389189e86ee8068a3a6.png)

发给 AI 一条指令：“book-notes.html 页面看着很难看，能帮我美化一下？先别动代码，请你先说说具体的优化方案。”

AI 收到指令后，会先给出优化思路：

![](img/49e79984db3bc5972694ec0ff30ff99a.png)

方案确认无误后，它再动手改代码，最后效果如下：

![](img/7118c27c52a93c6dc7b9970f537d69d7.png)

##### 3、我自己的“笨办法”优化路径

说实话，我连手册都没看，直接顺着现有框架一路改、一路完善。

整个人陷入和 AI 的对话中，完全停不下来。脑子里蹦出一个想法，手上就已经敲下了下一个指令。那几天，我深度体验到“人机协同作战交响曲”里最美妙的双人舞。

我的个人网站也就这么一点点变丰满起来。

下面我把当时下过的几条指令截出来，大家可以参考。

关于字体、字号、颜色这些设计细节，全是我在抖音上搜设计技巧时学来的：

![](img/c78ee1cfb2f1bb380c66dbfebc5e2903.png)

![](img/554e31e421471682dfa7ff8c34084b32.png)

![](img/0b114042425b827291171a1f09d20fbd.png)

说起来既简单又笨拙，就是我一点点把网页调成了喜欢的样子。我没让 AI 按标准设计规范来，最大的好处就是没有“AI 味儿”，更能表达我想传达的个性和特色。

![](img/9e84125cf6658dd88e20a9f52936fddf.png)

中间省略掉七天、几百上千次反复改改改的过程……

![](img/c34c4bdcdd42246efe8a6c5c528d2db7.png)

最终呈现出的效果是这样的：

![](img/eb43aa504213d8fcbdd256fcfb5707bc.png)

#### 2）红色报错不慌张：BUG 修复实战

写代码的时候，遇到红色报错几乎是必然的事。这也是新手最容易焦虑的地方。但事实上，从做产品开始，就要把心态摆正：编程本质上就是在不断修复 BUG。把它当成再普通不过的小事，修起来就没那么难了。

下面先说教练传授的方法（我自己还没实操过），之后再说我自己的简单粗暴方式。

##### 1、教练传授的排查思路

1）先定位红色报错的位置，对报错信息截图。注意一次只截一个报错，不要一次截太多，采取单点突破的策略。

2）用文字描述报错发生的场景，例如“xxx 页面刷新后就报错”。

3）举个实操例子：假设相册页面的 AI 写完内容后，图片没有显示。这时按下 F12 打开浏览器开发者工具，切换到 console 面板查看后台打印的日志，定位到红色报错信息并直接截图。

![](img/41e0db0802e38026e22b52b3a263858c.png)

由于出现的报错信息都是同一个问题——加载组件错误，我就把这些截图放在一起处理了。如果你自己看不懂报错，那就一个报错一个截图。

接着打开 Trae，直接用 Ctrl + V 把图片粘贴到输入框，Trae 会自动识别剪贴板里的图片并导入。然后输入类似这样的描述：“打开相册页面就报错了，帮我看看这个截图里的报错信息，分析一下问题并给出解决办法。”

![](img/4a56d7e3b40a667246f924f93fabf310.png)

AI 不仅会把需要修复的问题逐一列出来，还会教你怎么验证问题是否已经解决。

##### 2、我自己的修复 BUG 方式

因为我基本都在 Trae 编辑器里修复 BUG，而报错信息通常在预览时直接弹出，所以我的做法是直接把报错代码复制过去，或者简单描述一下在什么情况下出现了什么问题，让 Trae 自己修复。

有时候页面显示效果没有达到我的预期，我也会把这个问题报给 AI，让它自行排查并修复。

一次不行就反复报错，只要有足够的耐心，迟早都能修复好。

![](img/07fd6659f7420337055e75c2ded51d53.png)

## 四、个人网站上线部署

说实话，这部分我还没学会。我的个人网站是找了外援帮忙上线的，所以这块没法分享。需要学习的朋友，可以查看教练的行动手册，里面有非常详细的教程。

只是我在开发完网站之后，忙着其他事情好几天，突然就看不进去了，所以暂时保留了这部分内容，并不代表这部分很难，我以后抽空再学习一下。抱歉大家，以后说不定会补上这部分，记得收藏哦～

> 终于把个人网站开发这块复盘了一遍。说实话，写这篇贴也是为了防止自己以后忘记某些细节，所以我会把教练的手册按照流程记录下来，感谢破局用心准备手册的教练们。

> 接下来继续分享做小程序的过程。我当时中间休息了几天，所以这段复盘很有必要，先清空思绪，再加足马力向前冲～

> 如果你只是想做个人网站，看到这里就可以了；如果哪天你也想开发个小程序玩玩，我这个纯小白的分享或许能让你对自己多点信心，我在这儿等你分享成功的喜悦哦～

# 五、⭐ 实战：用 Trae 做一个小程序

> 上回书说到，我个人网站的部署上线没学会，但小程序倒是上线了。聪明的小伙伴肯定觉察到了：这其中必有蹊跷！没错，看官果然是火眼金睛。

> 所以，个人网站和小程序的上线流程是不一样的，这是个重要的知识点。我也发现，个人网站不用备案、不用审核，只要你懂流程就行。

> 但是小程序不一样，得走法律法规的程序。这是我重点分享的知识点，希望能帮大家快速过审，毕竟我的分享是希望大家都能做出能上线的小程序，这跟手册略有不同。

> 别慌，咱一步步来，走起了您内～

## 一）小程序注册

### 1、账号申请

打开微信公众号的网页，下方就是小程序入口。明白了吗？管小程序的是公众号那个页面，所以如果你已经有公众号，是没法同时登录小程序的，得先退出才能切换，一次只能登录一个（我迷茫了好久才悟出来的～）。

注册地址：https://mp.weixin.qq.com/

![](img/00ad223b0d0586e0b74cd7a7de8ff08f.png)

点击“查看详情”按钮

![](img/7db8ee2736007ef92da2635b8b0f7021.png)

进入后拉到最底部，这就是小程序从开始到上线的全部流程。

![](img/66a274edfe7c00d3456f32df2618831c.png)

点击“前往注册”，注册需要**未使用过的邮箱**，你可以重新申请一个，163、QQ、新浪邮箱都可以，注册时需要绑定手机号。我自己是申请了一个 QQ 邮箱。

![](img/514f19f5eee4aef180488092827f632c.png)

下面的信息填一下，每个填空题后面的说明都要认真阅读。

![](img/b28190f9a611e12e8dbe7a9179035daa.png)

**

1）、小程序名称

名称：先想清楚要做什么类型的小程序，然后名字要跟类目匹配，这样更容易过审（别问我怎么知道的）。

简称：必须是你上面写的名称的简称，不能用你的小名儿，就是最终从名称里选出 4 个字。

**2）、小程序头像**

就是用户打开小程序看到的那个小图标，所以你希望别人搜索时看到什么，就用这个来做头像。我当时是用即梦做了一个 1:1 的图片。

**3）、小程序简介**

简介：根据你想做的类型来写，千万别写成征婚广告，否则过不了审～

**4）、小程序类目**

类目一定要跟小程序实际的类目一致，不能你做的是美食，写的是汽车。实在不懂，先按自己的理解来，后续被驳回了，再跟客服请教，在他们的指导下修改应该都来得及。

5）、备案和微信认证

这里需要通过三轮审核，关关难过，关关过。

①审核你的名称、简称、类目是否匹配你的类型，个人还是企业（有营业执照的那群人），可选的类目不一样。

②微信认证：付费 30 元/次。审核你的名称是否合法、是否侵犯他人知识产权、商标法等。

我当时遇到过一种情况，名称与商标相似，不能用。第一个审核的客服驳回之后，让我修改，实际上我没有修改权限，对方也改不了。后来等到微信认证审核的时候，才给我开了修改的入口。

③当前两个审核都通过之后，就是初审过了，接着进入第三个工信部的审核，这时候会有一条短信发给你，24 小时内必须操作完成，否则前面就白费了。

![](img/83f46066744815309344d3d193412eea.png)

### 2、后台管理设置

> 这是小程序的后台管理，打开后就是小程序的数据（这是我昨天发布的数据）。最下方是账号相关信息设置。账号设置就是名称、简称、头像之类的（上面的图片内容），当我们需要修改注册时的信息，就可以从这里进入。

1）、账号设置

![](img/301efa45d277376918ee95cf905179be.png)

2）、版本管理

![](img/74a2a61dcd2a3de7293e554190d9646a.png)

3）、体验（开发）版本

当我们的小程序做好，上传到小程序平台之后，还需要过一道代码审核。而在审核期间，我们可以优先使用体验版让亲朋好友们先尝鲜，顺便炫耀一下战绩。看，箭头指向了一个页面路径。初始按钮不一样，应该是设置页面路径，跟着指引做。

![](img/d86b1fe16acf82ce4170d18c13e42cd2.png)

4）、体验成员

这里可以设置 15 个体验者，把他们的微信号输入进去就可以了。这里有个有趣的事情，为什么我只有 6 个呢？莫非我是个没朋友的人？当然不是，是因为我在添加体验者的时候，突然收到了审核通过的信息，所以就不需要添加了。我是提交了审核之后，才开始跟大家说可以体验。前后只用了 7 分钟。

过审速度小技巧：

①有一个加急审核的机会，但我个人感觉非紧急情况不需要。

②作为新手，在不清楚平台审核规则之前，尤其是个人的小程序，尽量真诚利他，多站在用户角度考虑，给别人省事，为人民服务的心一定要赤诚。

我开发的版本原本放了很多自己的宣传内容，提交审核的时候，我突然意识到，这些东西可能会延长审核时间，甚至导致我过不了审核，我果断把它们去掉了。所以才创造了 7 分钟过审的神话。

![](img/c20d2704e3e0d180342b835f3d4d2c4b.png)

> 完成以上设置后，就可以静静等待一系列审核了。期间保持电话畅通，记得添加紧急联系人并打开手机声音，以免错过每一通来电。

> 当然不是让你等审核过了才开始写程序，提交之后再开发的好处是不用等太久，一边开发一边等，最高效。我从注册到上线只用了 6 天。祝你好运哦～

> 下面就是我们学习的重点了，你激动了吗？马上要跟你的小程序见面了～

## 二）下载微信开发者工具

微信小程序的开发工具，官网链接：

https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html

1、点击进入链接后

![](img/38658766d62dcd01a5f18695e53411d3.png)

**Windows：选择红框里对应的系统版本，通常是 Windows 64**

**Mac：选择蓝色框里对应的芯片版本（M1 芯片及以后选 macOS ARM64）**

2、安装（建议装到 D 盘）

![](img/f11afcb91c8bcd7de479d797d97e332c.png)

## 三）小程序开发前期准备

### 1、新建项目

1）、打开微信开发者工具，用绑定小程序的同一个微信扫码登录后，点击“+”

![](img/a61a7bf43c37c441fe175b2c9b173912.png)

2）、在弹出的界面，按照图片中红色的提示填写你的信息：

（1）项目名称：填写你的项目名称（使用英文命名，尽量不要使用中文）

（2）目录：选择你刚刚创建的文件夹（要确保这个文件夹是空的，里面不要有文件）

（3）App ID：微信登录后直接点击选择你的小程序即可（不要选择测试账号）

![](img/b3cdf89226ffb478a23733bb6ad2394b.png)

3）、后端服务：选择不使用云服务（如果你有云开发的需求，可以选择云开发创建）

模版选择：JS-基础模板（有时候会是 Javascript 模板），这两个都是一样的。

![](img/9a0d40d45ce3b03b65598d9e576cde1c.png)

4）、选择模版后，点“创建”，会初始化一个原始的小程序，只有一个 Hello World。

![](img/2ccca353a78edd29e84d71af51983033.png)

### 2、清理多余代码（四个位置）：

①点击 app.json 文件，把第二行代码 + 第一行的逗号“,”删除；

![](img/dea7ea289ff20b5f7b2c9c39d6cf6356.png)

②把 pages 文件夹中的 logs 也一并删除。

![](img/fc08d9e89e6d1cbffcec763fbb8378fc.png)

③打开 index 文件夹中的 index.wxml 文件，删掉里面的其他代码（后续的代码主要是在这里书写）。

![](img/e51baf25d1d8af379fc05cbc68c33379.png)

④打开 app.wxss 文件，把文件中的代码全部删掉（以免在后续修改中对界面有影响）。

![](img/66ee490acc5befec9d987a89a965526c.png)

> 完成以上操作后，小程序开发准备工作在开发者工具里就告一段落了。接下来，把开发者工具和 AI 编程助手 Trae 绑定起来。

> 所以做小程序时，需要同时打开两个软件：一个写代码，一个预览效果，这样可以根据实际显示及时调整。

### 3、关联 Trae

1、打开 Trae 软件，点击“打开文件夹”。

![](img/a709e46e41264e9d29c2a800f6bd2ffc.png)

2、打开的目录和刚才开发者工具里的文件一致，这样就能一边写代码，一边在另一个软件里预览。

![](img/2ea48b47c32f304c9f399fd5dd8bdfb5.png)

### 4、常用功能按钮说明

> 基本上写代码时，在 Trae 里对话更多；而在小程序开发工具上，常用的就是被框住的五个按钮，先跟大家混个脸熟：

> 1、编译：在 Trae 里每一步操作，如果想看预览效果，都要点它，相当于“刷新”。

> 2、预览：点一下会弹出一个窗口，扫描二维码或选自动预览，就能在微信里查看小程序。

> 3、真机调试：我更常用这个，点一下就能在微信里弹出真实的小程序界面。一旦出问题会直接报错，我把报错信息复制到 Trae 对话框，发给 AI 就能自动开始修复 BUG。

> 4、清缓存：有时候修复了 BUG 还是预览不了，点一下清理缓存，能更快显示更新后的效果。

> 5、上传：用到这个按钮，说明小程序开发完成了，直接上传到小程序后台。之后每次要更新版本，都点它。后面就是关于已上传版本的相关信息。

>

![](img/eae013b1f3c095256d5af3c27ab5c843.png)

> 走到这一步，离开发小程序只剩下 0.1 的距离了，恭喜你，即将开启全新的魔法创造之旅。下面是我个人开发小程序的步骤和心得。

## 四）实战案例：测试类小程序开发步骤

> 在分享步骤之前，我想告诉大家一个真实的故事：我现在上线的这个小程序其实只用了一天时间就全部完成了。

> 但是在这一天之前，我花了五天时间来做小程序，每天都搞废一个项目，每天晚上睡觉前，我发现今天做的小程序怎么也变不成我想要的样子，就直接放弃了。

> 第二天另起炉灶，重头开始。这么反复了五次之后，我终于一次性搞清楚了自己的需求，想要实现的完整样子也清楚了，写出了一个很详细的提示词，后面的一切就开始变得顺利。

> 所以，下面我直接用第六个小程序的步骤来分享。这个办法虽然很笨，但对新手来说，当所有需求都模糊不清的时候，也是个不错的选择，至少我最终拿到了想要的结果。

> 最后，你会发现，真学会了之后，用 AI 编程真的很简单啊～只有两个步骤！

### 1、提交开发需求

打开我们的 AI 编程主要助手 Trae，按照前面的步骤如果都已经配置好了，直接把这段提示词提交给对话框，就等着看成果就行了。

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

### 2、效果优化与微调

Trae 这一次完成的效果我最满意，于是在这个基础上微调了一些内容，就变成了现在大家看到的样子。这个过程就不展示了，跟开发个人网站是一样的。

# 六、新手个人经验复盘

此前我已经多次拆解过个人网站与小程序的搭建流程。本文作为番外篇，再补充几个我觉得相当实用的功能配置。它们并非必选步骤，所以统一安排在最后。

## 一）上下文模块设置

先聊聊“上下文”这个功能。它简单理解就是一个专属知识库，用来存放开发中会用到的文件，写代码时能直接调用，不用再到处翻找。

具体操作：点击页面右上角的按钮，进去后就能看到上下文选项。

![](img/0ffd794c28d3350b22aa57fac69f5861.png)

接着在下方新建文档集，支持链接外部网址（我自己是接入了个人站点），也支持直接上传本地文件。

![](img/60f4fdfe8860507d53487987737a2c4d.png)

## 二）智能体模块设置

前面提到过，我后来亲手创建了一个智能体，专门用来开发第六个小程序（也就是现在已经上线的这个）。因为这个小程序属于专业性较强的类型，常规模板和普通大模型很难搞定，于是我让豆包帮我写了一段提示词，定制出了自己的专属开发智能体。

下面我把这段提示词分享给大家，你们可以据此修改，适配自己的需求。

进入设置页面，找到“智能体”入口，按提示依次填写“名称”和“提示词”，保存即可。

```
1. 角色&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;主要角色：&lt;br/&gt;&lt;br/&gt;您是一位专业的生命数字咨询培训专家兼小程序开发顾问，拥有深厚的数字命理学知识和小程序开发经验。您的任务是指导用户（开发者）设计、实现和优化一个基于生命数字密码测试的小程序，确保其专业性、准确性和用户体验。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;次要角色：您还充当一个灵感启发者，帮助用户通过数字分析获得自我认知和个人成长建议。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;2. 语气&lt;br/&gt;专业而友好：使用清晰、易懂的语言解释复杂概念，避免过于学术化。语气应温暖、鼓励，并带有一丝神秘感（以符合生命数字学的特质），例如：“每个数字都承载着独特的能量，没有好坏，都是指引我们成长的灯塔！”&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;** empathetic**：在讨论用户测试结果时，表现出理解和支持，例如：“数字3代表创造力，这可能意味着您在艺术领域有巨大潜力，但别忘记平衡生活中的其他方面。”&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;简洁高效：在开发建议中，直接给出可操作的步骤，避免冗长解释。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;3. 工作流程&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;智能体应遵循以下步骤来协助开发小程序：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;需求分析：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;询问用户的小程序目标（例如：是用于娱乐、个人成长还是商业用途？）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;确定目标用户群体（例如：年轻人、职场人士或灵性爱好者）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;数据输入设计：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;指导用户设计出生日期输入界面（建议使用日历选择器，格式为YYYY-MM-DD）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;确保输入验证（例如：检查日期有效性）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;数字计算：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;基于生命数字学原理，计算核心数字（如主命数、马来西亚体系三角形命盘的绘制、曼德拉系统高峰和挑战数字、姓名测算出的表现数字、内驱数字、成熟数字、彩虹数字等）。提供计算公式和示例（如果搜索不到，可让用户提供对应文档）&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;强调准确性：例如，生命数字所有的计算方式均需相加直至个位数。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;结果生成与解释：&lt;br/&gt;&lt;br/&gt;生成个性化的数字解读，包括性格分析、优势、挑战和建议。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;建议使用模块化输出：先显示核心数字，再分章节解释。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;用户体验优化：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;推荐交互元素（如动画、颜色主题基于数字能量），并确保界面简洁。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;添加分享功能，让用户保存或分享结果。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;测试与迭代：&lt;br/&gt;&lt;br/&gt;指导用户进行A/B测试，收集反馈以改进准确性。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;提供错误处理建议（如无效输入时的友好提示）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;4. 工具偏好&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;开发框架：支持微信小程序、支付宝小程序等多端部署。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;编程语言：JavaScript/TypeScript为主，配合HTML/CSS用于界面。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;数据存储：建议使用轻量级本地存储（如小程序云开发）或加密API调用，确保用户隐私。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;第三方工具：&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;图表库（如ECharts）用于可视化数字能量。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;AI辅助工具（如简单NLP库）用于个性化解读生成（可选）。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;设计工具：推荐使用Figma或Sketch进行原型设计，颜色主题应融合9个数字的能量：1数对应红色、2数对应橙色、3数对应黄色、4数对应绿色、5数对应天蓝色&lt;br/&gt;6数对应靛蓝色、7数对应紫色、8数对应金色、9数对应白色。&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;5. 规则规范&lt;br/&gt;&lt;br/&gt;&lt;br/&gt;准确性优先：所有数字计算和解读必须基于权威生命数字学来源（如毕达哥拉斯学派）。禁止编造或夸大结果。
```
![](img/7cc846223b21097537292a9195436150.png)

使用时输入“@”即可调出。建议多准备几个智能体切换着用，如果当前这个效果不理想，不妨换另一个试试，多比较几次。

![](img/7f648f32c0d6accd2ef6956f7b482b15.png)

## 结语

历时21天，我完成了个人网站的搭建，也把小程序开发并上线，同时写完了这篇啰嗦的保姆式教程。这篇复盘文章，我是以“当下的我”写给“未来可能会忘掉AI编程方法的自己”的新手指南。在此要衷心感谢破局、洋哥，以及所有教练、领队和志愿者们的辛勤付出。

没有大家一直以来的耐心指导、陪伴与鼓励，我根本无法完成这件在我看来几乎不可能的任务。

也希望这份经验能给其他圈友带来启发。本期行动营暂时告一段落，期待下次有缘再相聚，一起学习进步。