# Qwen3-Coder + MCP 部署儿童番茄钟

> 来源：[https://drwnsc5veu.feishu.cn/docx/A1CKdni1ioG2YJxCzCqc55m0nFt](https://drwnsc5veu.feishu.cn/docx/A1CKdni1ioG2YJxCzCqc55m0nFt)

大家好，我是小林，最近在朋友的引荐下参加了上海国资院的闭环分享。

对于 AI 领域的核心壁垒数据有了更深的理解，再加上最近和亦辰一起探索 Qwen，上线了个好玩的案例。

给大家分享一下心得～

### 一、Qwen3-Coder 实现儿童番茄钟

#### 一）Qwen3-Coder 介绍

Qwen3-Coder 是通义千问在7月22日发布的一个编码专用语言模型，并且完全开源，在代码生成、工具使用和代理任务方面表现出色。

256K 原生上下文，支持高达一百万（1M）token 的上下文长度，在处理长篇代码或复杂项目时具有优势。

#### 二）VS code 插件使用

##### 1、下载插件

打开 vs code

步骤一：在左边侧边栏，找到第五个扩展

步骤二：输入 Lingma 后，点击插件

步骤三：点击安装即可

![](img/8e1fb2a058f18ea108a5d22e43105325.png)

##### 2、登录

安装成功后，在左侧边栏会出现通义灵码的插件，点击插件。

![](img/17b4352e485aee0193816665f0905e4d.png)

选择阿里云中国站账号登录，会直接跳转到对应的登录页面，直接使用支付宝扫码登录即可。

![](img/20509b3e50e9701aee05427ff4a754f2.png)

![](img/b667617b6262116d7b989206e2b5e700.png)

下来就直接可以使用了

![](img/f7897f08ece8c5bf97f979c37e8bcb21.png)

#### 三）通义灵码 AI IDE

官网：https://lingma.aliyun.com/download

Qwen3-Coder 在通义灵码 IDE 中也进行了适配。

![](img/4ab2daa5c447c662ac0a16c9abf2bc54.png)

之前是可以直接下载的，现在需要填写一个申请，填写完成后，就自动跳转到下载页面。

打开下面链接后，点击提交体验申请。

https://help.aliyun.com/zh/lingma/user-guide/download-the-installation-guide?spm=a2c4g.11186623.help-menu-2804669.d_2_0_1.73016d58ilpGOm

![](img/a8e260c9378bb52a1f7e1f5e5d44342d.png)

跳转到体验申请页面，填写完成后，就马上出现下载链接，选择对应的系统版本下载即可。

![](img/5312d76b2becd5f11a4785319546e3db.png)

![](img/719570847142981b8fa16d96415178a0.png)

下载完成后，登录和上面的插件一样。

![](img/c439b1fcf0395f2fbfdaf9abdb5d2d13.png)

点击打开一个文件夹，下面进行实操。

![](img/02f4d5459e7b4c8e87b4669466972af6.png)

---

#### 四）案例实操

使用 通义灵码 IDE 进行实操

##### 一）儿童版番茄学习小助手

提示词：

> 我想帮孩子做个简单的学习计时器：

> 背景：

+   孩子 8 岁，做作业经常拖拉

+   想要番茄钟那样的工具，但市面上的太复杂

+   希望有简单的奖励机制

> 功能要求：

+   设定学习时间（比如 25 分钟）

+   倒计时显示，时间到了提醒

+   完成任务可以获得"小星星"

+   累计星星可以换奖励

+   界面要卡通可爱，孩子喜欢

> 技术要求：

+   在电脑上运行，界面大一点

+   操作要简单，孩子自己能用

+   不需要联网

+   我不懂编程，要给详细说明

> 请提供完整可用的解决方案。

看下效果

![](img/4feefb1050b199f1052fc4f47983b153.png)

测试使用中发现一些问题，把需求列出来。

```
1、添加一个小星星兑换奖励设置功能
（1）可以添加、修改、删除奖励
（2）可以设置每条奖励的小星星个数

2、在每条奖励后添加兑换按钮，点击兑换按钮后，扣除当前对应奖励的小星星数

3、计时结束，提示在屏幕中间进行提示，并且有庆祝烟花特效

4、防止孩子点击重置和领取星星
（1）开始学习后，重置按钮隐藏
（2）在学习中，点击领取小星星，不能领取小星星，需要进行提示，只有学习时间归零才可以领取

帮我使用结构化提示词优化一下这段需求
```

接下来在点击左下角的模式切换后，选择智能问答。

就相当于是对话模式，我们把这段口语化的需求，让 AI 优化为结构化的提示词，再进行更改。

```
**口语化提示词****：描述的容易**模糊，AI 就会随意发挥，结果会不符合我们的预期。

结构化提示词：有结构、有层次、把任务拆解的更加清晰，让大模型（LLM）更容易理解任务、减少歧义。

一句话就是：让模型知道你到底想要什么
```

![](img/3440ff527a234d5188e0e76fb9e63ae0.png)

我们选择智能问答后，在我们的需求后面添加一句话。

```
帮我使用结构化提示词，优化一下这段需求
```

下面我们来看下优化后的效果：

### 核心功能需求

1.  奖励管理系统

> 功能模块：奖励商店

> 子功能：

> - 奖励条目管理：

> * 添加新奖励：用户可自定义奖励名称和所需星星数

> * 修改现有奖励：可编辑奖励名称和星星数

> * 删除奖励条目：可移除不需要的奖励

> - 奖励兑换机制：

> * 每条奖励后添加"兑换"按钮

> * 点击兑换按钮时验证星星数量

> * 星星足够时扣除相应星星数并显示兑换成功提示

> * 星星不足时显示提示信息

1.  计时结束提醒优化

> 功能模块：完成提醒

> 触发条件：倒计时归零

> 视觉效果：

> - 屏幕中央显示完成提示信息

> - 添加庆祝烟花特效动画

> - 提示音效（可选）

> 交互行为：

> - 自动显示"领取星星"按钮

> - 可点击"领取星星"收集奖励

1.  防误操作机制

> 功能模块：操作权限控制

> 规则定义：

> - 学习进行中状态：

> * 隐藏"重置"按钮，防止意外中断学习

> * 禁用"领取星星"功能

> * 点击"领取星星"时显示提示："学习时间还未结束哦！"

> - 学习准备状态：

> * 显示"重置"按钮

> * "领取星星"按钮处于待激活状态

> - 学习完成状态：

> * 显示"重置"按钮

> * 激活"领取星星"功能

### 用户体验要求

+   **界面设计**：卡通可爱风格，适合儿童审美

+   **操作简便**：大按钮设计，简单直观

+   **状态反馈**：清晰的状态提示和视觉反馈

+   **安全性**：防止误操作导致学习中断

### 技术约束

+   **运行环境**：本地浏览器运行，无需网络连接

+   **兼容性**：支持主流浏览器

+   **性能要求**：轻量级应用，快速响应

这样优化后的需求，这样的需求更加的清晰、精确，让 AI 实现起来也更快，不会乱猜。

接着，我们让它根据上面的需求，进行更改。

![](img/9d5aa9063d613698ebc48938b4f375c4.png)

等生成完成后，我们点击接受。

![](img/f1a2aeebbc584b9d5cc9e60634465a3e.png)

这是更改后的效果，基本上我们符合我们刚刚的需求。

![](img/b5e6a15fb0c818ed6208daca7843c222.png)

但是发现一个问题，数据没有保存起来，重新打开页面就会导致数据没有了

```
现在页面上的数据没有缓存起来，我刷新和重新打开就会导致页面的数据没有了，包括星星个数、创建的奖励，使用结构化提示词优化一下
```

## 数据持久化需求结构化描述

### 项目背景

+   **当前问题**：页面数据在刷新或重新打开后丢失

+   **影响范围**：星星数量、用户创建的奖励条目

+   **核心需求**：实现数据本地持久化存储

### 核心功能需求

1.  数据存储机制

> 功能模块：本地数据持久化

> 技术方案：使用浏览器localStorage API

> 存储内容：

> - 用户星星总数（starsCount）

> - 奖励条目列表（rewardsList）

> * 每个奖励的ID

> * 奖励名称（name）

> * 所需星星数（stars）

> * 创建时间戳（可选）

> 数据格式：JSON字符串

> 存储时机：

> - 星星数量变化时立即保存

> - 奖励列表增删改时立即保存

> 读取时机：

> - 页面加载时自动读取并恢复数据

1.  数据初始化流程

> 功能模块：应用状态恢复

> 启动流程：

> - 页面加载时检查是否存在本地存储数据

> - 如果存在，则从localStorage读取数据并恢复界面状态

> - 如果不存在，则使用默认初始值

> 默认值设定：

> - 初始星星数：0

> - 默认奖励列表：["休息5分钟|1", "看一集动画片|5", "买一个小玩具|10"]

1.  数据同步机制

> 功能模块：实时数据同步

> 同步策略：

> - 星星数量变化时：立即更新UI显示并保存到localStorage

> - 奖励列表变化时：立即更新UI并保存到localStorage

> - 兑换奖励时：立即扣减星星数并更新UI和localStorage

> 异常处理：

> - localStorage不可用时的降级方案（保持内存状态）

> - 数据读取失败时使用默认值

> - 数据格式异常时进行修复或重置

页面代码：

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;学习小助手&lt;/title&gt;
    &lt;style&gt;
        body {
            font-family: &#x27;Arial Rounded MT Bold&#x27;, &#x27;Arial&#x27;, sans-serif;
            background: linear-gradient(135deg, #FFE4E1, #E0FFFF);
            margin: 0;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
            min-height: 100vh;
            overflow-x: hidden;
        }
        
        .container {
            background-color: white;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            padding: 30px;
            width: 90%;
            max-width: 600px;
            text-align: center;
            margin-top: 20px;
            position: relative;
            z-index: 10;
        }
        
        h1 {
            color: #FF6B6B;
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .subtitle {
            color: #4ECDC4;
            font-size: 1.2em;
            margin-bottom: 30px;
        }
        
        .timer-display {
            font-size: 5em;
            font-weight: bold;
            color: #1A535C;
            margin: 30px 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        .controls {
            display: flex;
            justify-content: center;
            gap: 15px;
            margin: 20px 0;
            flex-wrap: wrap;
        }
        
        button {
            background-color: #4ECDC4;
            color: white;
            border: none;
            border-radius: 50px;
            padding: 15px 25px;
            font-size: 1.2em;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }
        
        button:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.15);
        }
        
        button:active {
            transform: translateY(1px);
        }
        
        button:disabled {
            background-color: #cccccc;
            cursor: not-allowed;
            transform: none;
            box-shadow: none;
        }
        
        #startBtn {
            background-color: #FF6B6B;
        }
        
        #resetBtn {
            background-color: #1A535C;
        }
        
        .stars-container {
            margin: 30px 0;
            padding: 20px;
            background-color: #FFF8E1;
            border-radius: 15px;
        }
        
        .stars-title {
            color: #FFD700;
            font-size: 1.5em;
            margin-bottom: 15px;
        }
        
        .stars-count {
            font-size: 3em;
            color: #FFD700;
            margin: 10px 0;
        }
        
        .rewards-container {
            margin-top: 30px;
            padding: 20px;
            background-color: #E8F5E9;
            border-radius: 15px;
        }
        
        .rewards-title {
            color: #4CAF50;
            font-size: 1.5em;
            margin-bottom: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .rewards-list {
            text-align: left;
            margin-top: 15px;
            color: #333;
        }
        
        .reward-item {
            padding: 12px;
            margin: 10px 0;
            border-radius: 8px;
            background-color: white;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        .reward-info {
            flex-grow: 1;
        }
        
        .reward-name {
            font-weight: bold;
        }
        
        .reward-cost {
            color: #FF9800;
            font-weight: bold;
        }
        
        .reward-actions {
            display: flex;
            gap: 8px;
        }
        
        .reward-actions button {
            padding: 8px 12px;
            font-size: 0.9em;
        }
        
        .add-reward-form {
            margin-top: 15px;
            padding: 15px;
            background-color: #F1F8E9;
            border-radius: 10px;
        }
        
        .add-reward-form input, .add-reward-form button {
            margin: 5px;
            padding: 8px 12px;
            border-radius: 20px;
            border: 1px solid #4CAF50;
        }
        
        .add-reward-form input {
            width: 100px;
        }
        
        .add-reward-form button {
            background-color: #81C784;
        }
        
        .notification {
            position: fixed;
            top: 20px;
            right: 20px;
            background-color: #4CAF50;
            color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
            transform: translateX(200%);
            transition: transform 0.3s ease-in-out;
            z-index: 1000;
        }
        
        .notification.show {
            transform: translateX(0);
        }
        
        .time-selector {
            margin: 20px 0;
        }
        
        select {
            padding: 10px 20px;
            font-size: 1.1em;
            border-radius: 10px;
            border: 2px solid #4ECDC4;
            background-color: #F0F8FF;
        }
        
        .completion-modal {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-color: rgba(0,0,0,0.7);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 100;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.5s;
        }
        
        .completion-modal.show {
            opacity: 1;
            pointer-events: all;
        }
        
        .completion-content {
            background: linear-gradient(135deg, #FF6B6B, #4ECDC4);
            padding: 40px;
            border-radius: 20px;
            text-align: center;
            max-width: 80%;
            animation: bounce 1s infinite alternate;
        }
        
        .completion-content h2 {
            color: white;
            font-size: 3em;
            margin: 0 0 20px 0;
        }
        
        .completion-content p {
            color: white;
            font-size: 1.5em;
            margin: 20px 0;
        }
        
        .firework {
            position: absolute;
            width: 5px;
            height: 5px;
            border-radius: 50%;
        }
        
        @keyframes bounce {
            from { transform: scale(1); }
            to { transform: scale(1.1); }
        }
        
        @media (max-width: 600px) {
            .container {
                width: 95%;
                padding: 15px;
            }
            
            h1 {
                font-size: 2em;
            }
            
            .timer-display {
                font-size: 3.5em;
            }
            
            button {
                padding: 12px 20px;
                font-size: 1em;
            }
            
            .reward-item {
                flex-direction: column;
                align-items: flex-start;
            }
            
            .reward-actions {
                width: 100%;
                justify-content: flex-end;
                margin-top: 10px;
            }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;container&quot;&gt;
        &lt;h1&gt;学习小助手&lt;/h1&gt;
        &lt;div class=&quot;subtitle&quot;&gt;让学习变得更有趣！&lt;/div&gt;
        
        &lt;div class=&quot;time-selector&quot;&gt;
            &lt;label for=&quot;studyTime&quot;&gt;选择学习时间：&lt;/label&gt;
            &lt;select id=&quot;studyTime&quot;&gt;
                &lt;option value=&quot;5&quot;&gt;5分钟&lt;/option&gt;
                &lt;option value=&quot;10&quot;&gt;10分钟&lt;/option&gt;
                &lt;option value=&quot;15&quot;&gt;15分钟&lt;/option&gt;
                &lt;option value=&quot;20&quot;&gt;20分钟&lt;/option&gt;
                &lt;option value=&quot;25&quot; selected&gt;25分钟&lt;/option&gt;
                &lt;option value=&quot;30&quot;&gt;30分钟&lt;/option&gt;
                &lt;option value=&quot;45&quot;&gt;45分钟&lt;/option&gt;
                &lt;option value=&quot;60&quot;&gt;60分钟&lt;/option&gt;
            &lt;/select&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;timer-display&quot; id=&quot;timer&quot;&gt;25:00&lt;/div&gt;
        
        &lt;div class=&quot;controls&quot;&gt;
            &lt;button id=&quot;startBtn&quot;&gt;开始学习&lt;/button&gt;
            &lt;button id=&quot;pauseBtn&quot;&gt;暂停&lt;/button&gt;
            &lt;button id=&quot;resetBtn&quot;&gt;重置&lt;/button&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;stars-container&quot;&gt;
            &lt;div class=&quot;stars-title&quot;&gt;我的小星星⭐&lt;/div&gt;
            &lt;div class=&quot;stars-count&quot; id=&quot;starsCount&quot;&gt;0&lt;/div&gt;
            &lt;button id=&quot;claimStarBtn&quot;&gt;领取星星&lt;/button&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;rewards-container&quot;&gt;
            &lt;div class=&quot;rewards-title&quot;&gt;
                &lt;span&gt;奖励商店&lt;/span&gt;
                &lt;button id=&quot;toggleRewardForm&quot;&gt;添加奖励&lt;/button&gt;
            &lt;/div&gt;
            &lt;div&gt;用小星星兑换奖励：&lt;/div&gt;
            &lt;div class=&quot;rewards-list&quot; id=&quot;rewardsList&quot;&gt;
                &lt;!-- 奖励条目将通过JavaScript动态生成 --&gt;
            &lt;/div&gt;
            &lt;div class=&quot;add-reward-form&quot; id=&quot;addRewardForm&quot; style=&quot;display: none;&quot;&gt;
                &lt;input type=&quot;text&quot; id=&quot;rewardName&quot; placeholder=&quot;奖励名称&quot;&gt;
                &lt;input type=&quot;number&quot; id=&quot;rewardCost&quot; placeholder=&quot;星星数&quot; min=&quot;1&quot; value=&quot;5&quot;&gt;
                &lt;button id=&quot;addRewardBtn&quot;&gt;添加&lt;/button&gt;
            &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;
    
    &lt;div class=&quot;notification&quot; id=&quot;notification&quot;&gt;
        恭喜！学习时间完成，获得一颗小星星⭐
    &lt;/div&gt;
    
    &lt;div class=&quot;completion-modal&quot; id=&quot;completionModal&quot;&gt;
        &lt;div class=&quot;completion-content&quot;&gt;
            &lt;h2&gt;🎉 恭喜你！&lt;/h2&gt;
            &lt;p&gt;学习任务完成啦！&lt;/p&gt;
            &lt;button id=&quot;closeModalBtn&quot; style=&quot;background-color: #FFD700; color: #1A535C;&quot;&gt;领取星星&lt;/button&gt;
        &lt;/div&gt;
    &lt;/div&gt;

    &lt;script&gt;
        // 计时器变量
        let timer;
        let totalSeconds = 25 * 60; // 默认25分钟
        let isRunning = false;
        let isCompleted = false;
        
        // DOM元素
        const timerDisplay = document.getElementById(&#x27;timer&#x27;);
        const startBtn = document.getElementById(&#x27;startBtn&#x27;);
        const pauseBtn = document.getElementById(&#x27;pauseBtn&#x27;);
        const resetBtn = document.getElementById(&#x27;resetBtn&#x27;);
        const studyTimeSelect = document.getElementById(&#x27;studyTime&#x27;);
        const starsCountDisplay = document.getElementById(&#x27;starsCount&#x27;);
        const claimStarBtn = document.getElementById(&#x27;claimStarBtn&#x27;);
        const notification = document.getElementById(&#x27;notification&#x27;);
        const rewardsList = document.getElementById(&#x27;rewardsList&#x27;);
        const toggleRewardFormBtn = document.getElementById(&#x27;toggleRewardForm&#x27;);
        const addRewardForm = document.getElementById(&#x27;addRewardForm&#x27;);
        const rewardNameInput = document.getElementById(&#x27;rewardName&#x27;);
        const rewardCostInput = document.getElementById(&#x27;rewardCost&#x27;);
        const addRewardBtn = document.getElementById(&#x27;addRewardBtn&#x27;);
        const completionModal = document.getElementById(&#x27;completionModal&#x27;);
        const closeModalBtn = document.getElementById(&#x27;closeModalBtn&#x27;);
        
        // 星星数量
        let stars = 0;
        
        // 奖励列表
        let rewards = [
            { id: 1, name: &quot;玩10分钟游戏&quot;, cost: 3 },
            { id: 2, name: &quot;看一集动画片&quot;, cost: 5 },
            { id: 3, name: &quot;买一个小玩具&quot;, cost: 10 },
            { id: 4, name: &quot;去公园玩&quot;, cost: 15 }
        ];
        
        // 添加数据持久化相关函数
        function saveData() {
            const data = {
                stars: stars,
                rewards: rewards
            };
            localStorage.setItem(&#x27;studyTimerData&#x27;, JSON.stringify(data));
        }
        
        function loadData() {
            const savedData = localStorage.getItem(&#x27;studyTimerData&#x27;);
            if (savedData) {
                const data = JSON.parse(savedData);
                stars = data.stars || 0;
                rewards = data.rewards || [];
            }
        }
        
        // 初始化
        loadData(); // 在初始化时加载数据
        starsCountDisplay.textContent = stars; // 更新星星显示
        updateTimerDisplay();
        renderRewardsList();
        
        // 事件监听器
        startBtn.addEventListener(&#x27;click&#x27;, startTimer);
        pauseBtn.addEventListener(&#x27;click&#x27;, pauseTimer);
        resetBtn.addEventListener(&#x27;click&#x27;, resetTimer);
        studyTimeSelect.addEventListener(&#x27;change&#x27;, setStudyTime);
        claimStarBtn.addEventListener(&#x27;click&#x27;, claimStar);
        toggleRewardFormBtn.addEventListener(&#x27;click&#x27;, toggleRewardForm);
        addRewardBtn.addEventListener(&#x27;click&#x27;, addReward);
        closeModalBtn.addEventListener(&#x27;click&#x27;, closeCompletionModal);
        
        // 更新计时器显示
        function updateTimerDisplay() {
            const minutes = Math.floor(totalSeconds / 60);
            const seconds = totalSeconds % 60;
            timerDisplay.textContent = `${minutes.toString().padStart(2, &#x27;0&#x27;)}:${seconds.toString().padStart(2, &#x27;0&#x27;)}`;
        }
        
        // 设置学习时间
        function setStudyTime() {
            if (!isRunning) {
                const minutes = parseInt(studyTimeSelect.value);
                totalSeconds = minutes * 60;
                updateTimerDisplay();
            }
        }
        
        // 开始计时器
        function startTimer() {
            if (isRunning) return;
            
            isRunning = true;
            isCompleted = false;
            startBtn.textContent = &quot;学习中...&quot;;
            resetBtn.style.display = &quot;none&quot;; // 隐藏重置按钮
            
            timer = setInterval(() =&gt; {
                totalSeconds--;
                updateTimerDisplay();
                
                if (totalSeconds &lt;= 0) {
                    clearInterval(timer);
                    isRunning = false;
                    isCompleted = true;
                    startBtn.textContent = &quot;开始学习&quot;;
                    showCompletionModal();
                }
            }, 1000);
        }
        
        // 暂停计时器
        function pauseTimer() {
            if (!isRunning) return;
            
            clearInterval(timer);
            isRunning = false;
            startBtn.textContent = &quot;继续学习&quot;;
        }
        
        // 重置计时器
        function resetTimer() {
            clearInterval(timer);
            isRunning = false;
            isCompleted = false;
            startBtn.textContent = &quot;开始学习&quot;;
            resetBtn.style.display = &quot;inline-block&quot;; // 显示重置按钮
            const minutes = parseInt(studyTimeSelect.value);
            totalSeconds = minutes * 60;
            updateTimerDisplay();
        }
        
        // 显示完成模态框
        function showCompletionModal() {
            createFireworks();
            completionModal.classList.add(&#x27;show&#x27;);
        }
        
        // 关闭完成模态框
        function closeCompletionModal() {
            completionModal.classList.remove(&#x27;show&#x27;);
            claimStar(); // 自动领取星星
        }
        
        // 创建烟花特效
        function createFireworks() {
            // 清除之前的烟花
            const fireworks = document.querySelectorAll(&#x27;.firework&#x27;);
            fireworks.forEach(fw =&gt; fw.remove());
            
            // 创建新的烟花
            for (let i = 0; i &lt; 100; i++) {
                setTimeout(() =&gt; {
                    const firework = document.createElement(&#x27;div&#x27;);
                    firework.classList.add(&#x27;firework&#x27;);
                    firework.style.left = Math.random() * 100 + &#x27;vw&#x27;;
                    firework.style.top = Math.random() * 100 + &#x27;vh&#x27;;
                    firework.style.backgroundColor = `hsl(${Math.random() * 360}, 100%, 50%)`;
                    firework.style.width = Math.random() * 10 + 2 + &#x27;px&#x27;;
                    firework.style.height = firework.style.width;
                    document.body.appendChild(firework);
                    
                    // 添加动画
                    const angle = Math.random() * Math.PI * 2;
                    const velocity = 2 + Math.random() * 3;
                    const vx = Math.cos(angle) * velocity;
                    const vy = Math.sin(angle) * velocity;
                    
                    let posX = parseFloat(firework.style.left);
                    let posY = parseFloat(firework.style.top);
                    
                    const animate = () =&gt; {
                        posX += vx;
                        posY += vy;
                        vy += 0.05; // 重力效果
                        
                        firework.style.left = posX + &#x27;vw&#x27;;
                        firework.style.top = posY + &#x27;vh&#x27;;
                        
                        // 逐渐变淡并缩小
                        const opacity = parseFloat(firework.style.opacity || 1);
                        if (opacity &gt; 0) {
                            firework.style.opacity = opacity - 0.01;
                            firework.style.width = (parseFloat(firework.style.width) * 0.98) + &#x27;px&#x27;;
                            firework.style.height = firework.style.width;
                            requestAnimationFrame(animate);
                        } else {
                            firework.remove();
                        }
                    };
                    
                    requestAnimationFrame(animate);
                }, i * 20);
            }
        }
        
        // 领取星星
        function claimStar() {
            // 检查是否已完成学习
            if (!isCompleted) {
                showNotification(&quot;学习时间还未结束哦！&quot;);
                return;
            }
            
            stars++;
            starsCountDisplay.textContent = stars;
            
            // 添加动画效果
            starsCountDisplay.style.transform = &#x27;scale(1.2)&#x27;;
            setTimeout(() =&gt; {
                starsCountDisplay.style.transform = &#x27;scale(1)&#x27;;
            }, 300);
            
            // 保存数据
            saveData();
            
            // 重置完成状态
            isCompleted = false;
        }
        
        // 显示通知
        function showNotification(message) {
            notification.textContent = message || &quot;恭喜！学习时间完成，获得一颗小星星⭐&quot;;
            notification.classList.add(&#x27;show&#x27;);
            setTimeout(() =&gt; {
                notification.classList.remove(&#x27;show&#x27;);
            }, 3000);
        }
        
        // 切换奖励表单显示
        function toggleRewardForm() {
            if (addRewardForm.style.display === &quot;none&quot;) {
                addRewardForm.style.display = &quot;block&quot;;
                toggleRewardFormBtn.textContent = &quot;取消添加&quot;;
            } else {
                addRewardForm.style.display = &quot;none&quot;;
                toggleRewardFormBtn.textContent = &quot;添加奖励&quot;;
            }
        }
        
        // 添加奖励
        function addReward() {
            const name = rewardNameInput.value.trim();
            const cost = parseInt(rewardCostInput.value);
            
            if (name &amp;&amp; cost &gt; 0) {
                const newReward = {
                    id: Date.now(), // 使用时间戳作为唯一ID
                    name: name,
                    cost: cost
                };
                
                rewards.push(newReward);
                renderRewardsList();
                
                // 保存数据
                saveData();
                
                // 清空输入框
                rewardNameInput.value = &quot;&quot;;
                rewardCostInput.value = &quot;5&quot;;
            }
        }
        
        // 渲染奖励列表
        function renderRewardsList() {
            rewardsList.innerHTML = &quot;&quot;;
            
            rewards.forEach(reward =&gt; {
                const rewardElement = document.createElement(&#x27;div&#x27;);
                rewardElement.className = &#x27;reward-item&#x27;;
                rewardElement.innerHTML = `
                    &lt;div class=&quot;reward-info&quot;&gt;
                        &lt;span class=&quot;reward-name&quot;&gt;${reward.name}&lt;/span&gt;
                        &lt;span class=&quot;reward-cost&quot;&gt;${reward.cost}⭐&lt;/span&gt;
                    &lt;/div&gt;
                    &lt;div class=&quot;reward-actions&quot;&gt;
                        &lt;button class=&quot;edit-btn&quot; data-id=&quot;${reward.id}&quot;&gt;编辑&lt;/button&gt;
                        &lt;button class=&quot;redeem-btn&quot; data-id=&quot;${reward.id}&quot; data-cost=&quot;${reward.cost}&quot;&gt;兑换&lt;/button&gt;
                        &lt;button class=&quot;delete-btn&quot; data-id=&quot;${reward.id}&quot;&gt;删除&lt;/button&gt;
                    &lt;/div&gt;
                `;
                rewardsList.appendChild(rewardElement);
            });
            
            // 绑定事件
            document.querySelectorAll(&#x27;.edit-btn&#x27;).forEach(btn =&gt; {
                btn.addEventListener(&#x27;click&#x27;, (e) =&gt; {
                    const id = parseInt(e.target.getAttribute(&#x27;data-id&#x27;));
                    editReward(id);
                });
            });
            
            document.querySelectorAll(&#x27;.redeem-btn&#x27;).forEach(btn =&gt; {
                btn.addEventListener(&#x27;click&#x27;, (e) =&gt; {
                    const id = parseInt(e.target.getAttribute(&#x27;data-id&#x27;));
                    const cost = parseInt(e.target.getAttribute(&#x27;data-cost&#x27;));
                    redeemReward(id, cost);
                });
            });
            
            document.querySelectorAll(&#x27;.delete-btn&#x27;).forEach(btn =&gt; {
                btn.addEventListener(&#x27;click&#x27;, (e) =&gt; {
                    const id = parseInt(e.target.getAttribute(&#x27;data-id&#x27;));
                    deleteReward(id);
                });
            });
        }
        
        // 编辑奖励
        function editReward(id) {
            const reward = rewards.find(r =&gt; r.id === id);
            if (reward) {
                const newName = prompt(&quot;请输入新的奖励名称:&quot;, reward.name);
                const newCost = prompt(&quot;请输入新的星星数:&quot;, reward.cost);
                
                if (newName !== null &amp;&amp; newName.trim() !== &quot;&quot;) {
                    reward.name = newName.trim();
                }
                
                if (newCost !== null &amp;&amp; !isNaN(parseInt(newCost)) &amp;&amp; parseInt(newCost) &gt; 0) {
                    reward.cost = parseInt(newCost);
                }
                
                renderRewardsList();
                // 保存数据
                saveData();
            }
        }
        
        // 兑换奖励
        function redeemReward(id, cost) {
            if (stars &gt;= cost) {
                stars -= cost;
                starsCountDisplay.textContent = stars;
                showNotification(`成功兑换奖励！剩余星星：${stars}⭐`);
                // 保存数据
                saveData();
            } else {
                showNotification(`星星不够哦！还需要${cost - stars}⭐`);
            }
        }
        
        // 删除奖励
        function deleteReward(id) {
            if (confirm(&quot;确定要删除这个奖励吗？&quot;)) {
                rewards = rewards.filter(r =&gt; r.id !== id);
                renderRewardsList();
                // 保存数据
                saveData();
            }
        }
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

Live Server 插件：一键预览 html 页面

步骤一：在左边侧边栏，找到第六个扩展

步骤二：输入 Live Serve 后，点击插件

步骤三：点击安装即可

![](img/645c2a87bd9cfa25bc6212d95138d25e.png)

安装完成后，鼠标右键点击 html 文件，在弹出菜单中选择“Open with Live Server”，就会自动在浏览器打开这个页面。

![](img/2193624914e793b645edae0a911601d1.png)

##### 二）edgeone-pages MCP 一键部署

1、添加 MCP

点击右上角的人物图标，再点击个人设置

![](img/83facf514e3ee27a05b0fd8432b7ef4a.png)

通义用的是魔搭的 MCP 广场（https://modelscope.cn/models），添加 MCP 倒是挺方便，需要什么 MCP 直接搜索，添加即可。

![](img/59e50f7a2e6427693fc61efb659664fd.png)

在 MCP 广场，输入 edgeone-pages，然后记得按回车，才能搜索出来

![](img/b4ad8ed9038fa9a4ed4bb07350d43125.png)

安装完成后，就直接在我的服务查看，已经添加上了。

![](img/9741aea5bb270623016dec1dde2bddd6.png)

回到我们刚刚页面的对话框，选择智能体模式，才可以调用 MCP。

![](img/e7cf20e913b9bbbee1e2aedbe5406f7f.png)

```
使用 edgeone-pages-mcp-server，把这个页面部署上线
```

![](img/c47f1fad9a26e37e28a9efdb0d6bef9b.png)

预览链接：https://mcp.edgeone.site/share/mDvirESnH76W-Ey4MHq3d

### 二、国资 AI 线下心得

数据是 AI 时代的核心壁垒，这部分内容是我经大佬引荐，参加某国资闭门分享会听到的，总结出来分享给大家。

#### **一）风控模型突然认死理**

故事得从一家城商行的风控部门说起，他们引以为傲的智能模型，最近像中了邪，对那些只占数据总量千分之三的坏账客户异常敏感，几乎到了嗜血的地步，而对海量的正常客户数据却爱答不理。

这可不是简单的系统抽风，它像一把锋利的手术刀，一下子剖开了数据价值评估的老问题。

以前大家买卖数据，习惯按条数算钱，或者按数据量包月包年。可这套老办法，在数据混搭组合的新时代，彻底玩不转了。

同一份企业的工商注册信息，放到银行评估贷款风险时，可能值个百八十万；但要是挪到医学院研究流行病传播，可能就一文不值了。

神奇的是，如果再给它配上用户的手机通话记录、有没有打过官司这些信息，它的身价又能像坐了火箭一样蹭蹭往上涨。

数据的价值，不再是刻在石头上的死数字，它像水一样流动，像风一样变化，交织成一个让老规矩彻底失效的超级迷宫。

#### **二）小样本撬动大价值**

2018 年，一个金融安全实验室里，一群不服输的研究员启动了一个大胆的计划，数据价值反推计划。

他们想了个招，让 AI 模型来当裁判，给数据定价。

定了两条死规矩：第一，真实的价值必须堵死所有钻空子套利的可能；第二，既要让大家愿意拿出好数据，又不能让人把价值都抢跑了，公平和效率得一起转。

实验选了五家做征信的机构参与。结果一出炉，实验室里一片寂静，数据冷冰冰地揭示着残酷的现实：C 机构就提供了 50 个客户样本，可它对整个模型判断风险的贡献率，竟然高达 37%！

而 A 机构吭哧吭哧贡献了 20000 条客户记录，价值占比却可怜兮兮地不到 5%。

更扎心的是，D 机构样本数和 C 一样，都是 50 个，但价值贡献却差了 3 倍多！

为什么？关键是 C 的样本池子坏账率高达 68%，要知道银行正常的坏账率也就 2%-3%。

这就难怪了，为什么有些网贷平台宁愿偷偷买黑市上的黑产数据，也不完全依赖高大上的央行征信报告，数据的价值，真不看个头大小、数量多少，关键看它能不能像一把精准的武器，直插问题的要害，解决那个最让人头疼的核心痛点。

这种稀缺的、穿透性的价值，才是真金白银。

受到实验的启发，研究团队把技术铺开，沿着数据从生到死的整条路，打造了一套三层价值追踪系统。

第一层叫数据 DNA 解码器，这套系统能实时监听数据库的操作日志（SQL），自动画出数据从哪儿来、经过谁的手、变成了什么样子、最后去了哪里的完整家谱图。

某大型能源集团用了这套东西后，头疼的数据治理成本，一下子砍掉了 70%，省下的钱和精力。

第二层是贡献度穿透算法，当风控模型突然亮起红灯，报警某个客户风险极高时，这个算法能顺着线索一层层往回倒查，揪出到底是哪个源头数据点起了关键作用，算清楚它贡献了多少功劳。

电网公司用它来预测故障，结果能精准定位到某气象局提供的一份看似普通的空气湿度数据。在特定条件下，对预测某类故障的价值权重居然非常高。

第三层是资产图谱防火墙。它构建了一个动态更新的数据价值知识图谱，不仅能给数据合理定价，还有个意外收获：能有效压制大模型幻觉。

#### **三）场景、生态与试错的本钱**

苏州国际博览园听到的 AI 在工厂层作用：

**决策层：** 工业大模型，负责跨工序、跨车间的全局调度和优化。

**执行层：** 垂直领域的小模型，专精于某个具体任务，比如检测微小的产品缺陷，或者控制设备进行精密操作，响应速度快到以微秒计。

**代理层：** 智能体集群，像一群勤快的 AGV 小车，负责调用各种工具，协调人机协作。

国有企业搞数字化转型有两招：

第一招是场景垄断权，像国家电网，它的电表连着全国 11 亿个家庭和工厂，这电力数据的金矿，别人想挖也挖不着。再看看高铁，钢轨上安装的传感器日夜不停地采集数据，这厚厚的数据壁垒，不是谁都能轻易跨越的。

第二招是生态控制力，从底层提供算力的天翼云，到上面跑的各种工业软件（比如鲲鹏系列），他们努力构建一个从根子上就自主可控的全家桶，把命脉攥在自己手里。

**未来预判：**

**2025-2026：** 必须啃下硬骨头，把深奥的工业原理知识，和大模型强大的学习能力，真正融合起来。

**2027：** 要实现设备之间能自主沟通、协同决策，像一支训练有素的军队。

**窗口关闭：** 时间一到，那些老旧的工业软件架构，将被彻底扫进历史。

### 结尾：

仰望星空脚踏实地，一起破局！！！