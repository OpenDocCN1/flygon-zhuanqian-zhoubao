# 新手友好：Qwen3-Coder 制作儿童番茄时钟

大家好，我是小林。最近应朋友邀请，我参加了上海国资院的闭环分享活动，进一步理解了 AI 圈子里数据壁垒的重要性。近期我与亦辰一起探索 Qwen，完成了一个好玩的示例，特此分享给大家。

## 一、Qwen3-Coder 搭建儿童番茄时钟

### 一）模型基本情况

通义千问团队在 7 月 22 日推出了 Qwen3-Coder，这是一个专门面向编程场景的语言模型，且已全面开源。它在编写代码、调用工具、执行智能体任务等方面表现优异。原生上下文窗口为 256K，最高可支持 100 万 token，处理长代码或复杂工程时更加游刃有余。

### 二、VS Code 插件部署与登录

#### 1、插件安装

启动 VS Code，将目光投向左侧边栏的第五个扩展图标，输入 Lingma 搜索，找到插件后点击安装。

![](img/8e1fb2a058f18ea108a5d22e43105325.png)

#### 2、账号登录

插件安装好之后，左侧边栏会出现通义灵码的入口，点击打开。

![](img/17b4352e485aee0193816665f0905e4d.png)

选择阿里云中国站账号登录，浏览器会跳转到登录页面，用支付宝扫码就能完成验证。

![](img/20509b3e50e9701aee05427ff4a754f2.png)
![](img/b667617b6262116d7b989206e2b5e700.png)

验证通过后就能正常使用了。

![](img/f7897f08ece8c5bf97f979c37e8bcb21.png)

### 三）通义灵码 AI IDE

官网：https://lingma.aliyun.com/download。Qwen3-Coder 已在通义灵码 IDE 中适配。

![](img/4ab2daa5c447c662ac0a16c9abf2bc54.png)

早先能直接下载，如今需要先填写体验申请，填完之后会自动跳转到下载页面。请访问下方链接，点击提交体验申请。

https://help.aliyun.com/zh/lingma/user-guide/download-the-installation-guide?spm=a2c4g.11186623.help-menu-2804669.d_2_0_1.73016d58ilpGOm

![](img/a8e260c9378bb52a1f7e1f5e5d44342d.png)

提交完申请表后，页面会立即给出下载链接，选对系统版本下载即可。

![](img/5312d76b2becd5f11a4785319546e3db.png)
![](img/719570847142981b8fa16d96415178a0.png)

下载完后，登录方式和插件一样。

![](img/c439b1fcf0395f2fbfdaf9abdb5d2d13.png)

然后打开一个文件夹，开始实操。

![](img/02f4d5459e7b4c8e87b4669466972af6.png)

---

### 四）案例实操

使用通义灵码 IDE 进行实操

#### 一）儿童专属学习计时器

我想给孩子弄个简单的学习倒计时工具：

背景：
+ 孩子八岁，写作业常常拖延
+ 希望有类似番茄钟的工具，但现有产品功能过于繁杂
+ 期待配备一个简单的奖励机制

功能要求：
+ 支持自定义学习时长（如 25 分钟）
+ 显示倒计时，时间到时发出提醒
+ 完成任务后获得"小星星"
+ 星星累计足够后可兑换奖励
+ 界面采用卡通可爱风格，吸引孩子

技术要求：
+ 在电脑本地运行，界面适当放大
+ 操作简单，孩子能独立使用
+ 无需联网
+ 我不懂编程，希望有详细说明

请提供完整可用的方案。

看下实际效果

![](img/4feefb1050b199f1052fc4f47983b153.png)

实际试用之后，我发现了一些问题，于是把需求整理成了列表。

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

接下来点击左下角的模式切换按钮，选择进入智能问答模式。

```
**口语化提示词****：描述的容易**模糊，AI 就会随意发挥，结果会不符合我们的预期。

结构化提示词：有结构、有层次、把任务拆解的更加清晰，让大模型（LLM）更容易理解任务、减少歧义。

一句话就是：让模型知道你到底想要什么
```
![](img/3440ff527a234d5188e0e76fb9e63ae0.png)

这相当于进入对话界面，我们把口头表达的需求交给 AI，请它转化为结构化提示词，然后再做调整。

```
帮我使用结构化提示词，优化一下这段需求
```

进入智能问答模式之后，在原有需求的末尾补充一句话。

下面看看优化之后的效果：

### 核心功能需求

1. 奖励管理系统

> 所属模块：奖励商店
>
> 包含子功能：
>
> - 奖励条目操作：
>   * 创建奖励：用户能够自行设定奖励名称与需要的星星数量
>   * 修改奖励：可以编辑已有奖励的名称和星星数
>   * 删除奖励：可以移除不需要的奖励条目
>
> - 奖励兑换流程：
>   * 在每个奖励后面放置一个"兑换"按钮
>   * 点击兑换按钮时，系统会验证星星数量是否充足
>   * 星星足够时，扣除相应数量并弹出兑换成功提示
>   * 星星不足时，显示相应提示

1. 倒计时结束提醒改进

> 所属模块：完成提醒
>
> 触发时机：倒计时走完归零
>
> 视觉呈现：
> - 屏幕正中间弹出完成提示
> - 加入庆祝烟花特效动画
> - 提示音效（选填）
>
> 交互行为：
> - 自动显示"领取星星"按钮
> - 点击该按钮可以领取并收集奖励

1. 防止误触机制

> 所属模块：操作权限管理
>
> 规则定义：
>
> - 学习进行时：
>   * 隐藏"重置"按钮，避免意外打断学习进度
>   * 禁用"领取星星"按钮
>   * 若点击"领取星星"，会弹出提示："学习时间还未结束哦！"
>
> - 学习准备时：
>   * 显示"重置"按钮
>   * "领取星星"按钮暂未激活
>
> - 学习完成时：
>   * 显示"重置"按钮
>   * 激活"领取星星"按钮

### 用户体验标准

+ 界面风格：卡通可爱，契合儿童审美
+ 操作便捷：采用大按钮设计，简单直观
+ 状态反馈：提供清晰的状态提示与视觉反馈
+ 安全设计：防止误操作导致学习进度中断

### 技术限制条件

+ 运行环境：在本地浏览器中运行，不需要联网
+ 兼容性：适配主流浏览器
+ 性能要求：轻量级应用，响应迅速

需求经过梳理后更加清晰精确，AI 按照这个实现会更快，也不会随意猜测。

接下来，我们要求 AI 按照上述需求进行修改。

![](img/9d5aa9063d613698ebc48938b4f375c4.png)

等待生成完成后，点击接受按钮。

![](img/f1a2aeebbc584b9d5cc9e60634465a3e.png)

下面是修改后的效果，基本上满足了我们刚才提出的需求。

![](img/b5e6a15fb0c818ed6208daca7843c222.png)

不过过程中发现一个问题，数据没能保存，页面刷新或重新打开后数据就不见了。

```
现在页面上的数据没有缓存起来，我刷新和重新打开就会导致页面的数据没有了，包括星星个数、创建的奖励，使用结构化提示词优化一下
```

## 数据本地化持久化需求结构说明

### 背景概述

+ 现有问题：页面刷新或重新打开后，数据会丢失
+ 受影响范围：星星总数、用户自定义的奖励条目
+ 核心诉求：实现数据在本地的持久化存储

### 核心功能需求

1. 数据存储方式

> 功能模块：本地数据持久化
>
> 技术方案：调用浏览器的 localStorage API
>
> 需要存储的内容：
> - 用户当前的星星总数（starsCount）
> - 奖励条目列表（rewardsList）
>   * 每个奖励条目的 ID
>   * 奖励名称（name）
>   * 兑换所需的星星数（stars）
>   * 创建时间戳（非必填）
>
> 数据格式：JSON 格式的字符串
>
> 保存时机：
> - 星星数量发生变化时立即保存
> - 奖励列表发生增删改时立即保存
>
> 读取时机：
> - 页面加载时自动读取并恢复数据

1. 数据初始化流程

> 功能模块：应用状态恢复
>
> 启动流程：
> - 页面加载时检查本地是否存有数据
> - 如果存在，就从 localStorage 读取数据并恢复界面状态
> - 如果不存在，则采用默认初始值
>
> 默认值设置：
> - 初始星星数设为 0
> - 默认奖励列表：["休息5分钟|1", "看一集动画片|5", "买一个小玩具|10"]

1. 数据同步机制

> 功能模块：实时数据同步
>
> 同步策略：
> - 星星数量变化时：立即刷新 UI 显示，并写入 localStorage
> - 奖励列表变化时：立即刷新 UI 并写入 localStorage
> - 兑换奖励时：立即扣减星星数，同时更新 UI 和 localStorage
>
> 异常处理：
> - localStorage 不可用时：降级为保持内存状态
> - 数据读取失败时：使用默认值
> - 数据格式异常时：尝试修复或重置

页面代码：
[/content]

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

# Live Server 插件：秒开 HTML 页面

第一步：打开左侧边栏，定位到第六个扩展图标  
第二步：在搜索框中输入 Live Server，然后点击该插件进入详情页  
第三步：直接点击安装按钮，完成安装

![](img/645c2a87bd9cfa25bc6212d95138d25e.png)

安装好之后，对 HTML 文件按右键，在弹出的选单里挑选“Open with Live Server”，浏览器就会自动加载并展示该页面。

![](img/2193624914e793b645edae0a911601d1.png)

##### 二）edgeone-pages MCP 快速部署

1、添加 MCP 服务  
点击页面右上角的头像图标，接着进入“个人设置”

![](img/83facf514e3ee27a05b0fd8432b7ef4a.png)

通义对接的是魔搭社区的 MCP 广场（https://modelscope.cn/models），操作非常便捷——想要什么类型的 MCP，直接搜索关键词，找到后点击添加就行。

![](img/59e50f7a2e6427693fc61efb659664fd.png)

进入 MCP 广场页面后，输入关键词 edgeone-pages，别忘了敲回车键确认，这样才能检索到对应插件。

![](img/b4ad8ed9038fa9a4ed4bb07350d43125.png)

安装完毕后，前往“我的服务”页面，就能看到该 MCP 已经成功接入。

![](img/9741aea5bb270623016dec1dde2bddd6.png)

返回之前的对话界面，切换到“智能体模式”，这样才能够调用已添加的 MCP。

![](img/e7cf20e913b9bbbee1e2aedbe5406f7f.png)

```
使用 edgeone-pages-mcp-server，把这个页面部署上线
```

![](img/c47f1fad9a26e37e28a9efdb0d6bef9b.png)

预览地址：https://mcp.edgeone.site/share/mDvirESnH76W-Ey4MHq3d

### 二、国资 AI 闭门会心得

在 AI 时代，数据就是最核心的竞争护城河。以下内容源自一位业内人士引荐的国资闭门分享会，我整理了重点，分享给大家。

#### **一）风控模型突然“死磕”**

先说一家城商行风控团队的遭遇。他们引以为傲的智能风控模型近期出现了奇怪状况：对占总数据量仅千分之三的坏账客户异常敏感，简直像是嗜血般紧盯不放；对海量正常客户的数据却毫不在意。

这绝非系统偶然故障，而是一把锋利的手术刀，一下子切开了数据价值评估的老旧难题。

过去买卖数据，大家习惯按条数计费，或按数据包月、包年。在当今数据可以自由组合混搭的新时代，这种旧套路已经行不通了。

同一份企业的工商登记资料，在银行做贷款风险评估时，可能价值百八十万；但如果用来辅助医学院研究传染病传播，可能就一文不值。

更有意思的是，当再给它加上用户的通话记录、是否涉诉等信息后，它的价值又能像坐火箭一样水涨船高。

数据价值不再是死板的数字，而是像流水般流动、像风儿般变幻，织成一张让传统规则完全失效的复杂迷宫。

#### **二）少量样本也能创造大价值**

2018 年，一家金融安全实验室里，几位锲而不舍的研究人员发起了一个大胆项目——“数据价值反推计划”。

他们的思路是让 AI 模型充当评审员，为数据定价。

制定了两条铁律：其一，真实价值必须封堵所有钻空套利的可能；其二，既要鼓励大家贡献优质数据，又不能让价值被少数人垄断，公平与效率需同步实现。

实验邀请了五家征信机构参与。结果揭晓时，整个实验室陷入一片沉寂，冷冰冰的数据揭开了残酷真相：C 机构仅提供了 50 条客户样本，却对整体风险判断贡献了高达 37%！

而 A 机构辛辛苦苦贡献了两万条客户记录，价值占比却不到 5%。

更让人唏嘘的是，D 机构的样本数量和 C 一样，也都是 50 条，但价值贡献却少了三倍多。

原因何在？关键在于 C 的样本池中坏账率高达 68%，而银行正常的坏账率通常只有 2%–3%。

这也就不难理解，为什么某些网贷平台宁愿暗中购买黑市黑产数据，也不完全依赖官方的央行征信报告。数据价值，并不取决于体量大小或条数多少，而取决于它能否像一把精准武器，直击问题要害，解决最核心的痛点。

这种稀缺且具穿透力的价值，才是真金白银。

受此实验启发，研究团队将技术推广，沿着数据从产生到消亡的全链路，构建了一套三层价值追踪体系。

第一层名为“数据 DNA 解码器”。它能实时监听数据库操作日志（SQL），自动绘制数据的来源、流转经过、形态变化以及最终去向的完整家谱图。某大型能源集团采用后，数据治理成本直接下降了 70%，节省了大量资金与精力。

第二层是“贡献度穿透算法”。当风控模型突然亮起红灯，报警某客户风险极高时，算法能沿着线索逐层回溯，锁定到底是哪个源头数据点起了决定性作用，并精确计算其贡献度。电网公司利用它进行故障预测，成功将某条看似普通的气象局空气湿度数据定位出来——在特定条件下，该数据对预测特定故障的价值权重竟然非常高。

第三层是“资产图谱防火墙”。它建立了一个动态更新的数据价值知识图谱，既能为数据合理定价，还有一个意外收获：能够有效抑制大模型产生幻觉。

#### **三）场景、生态与试错成本**

在苏州国际博览园听到的关于 AI 在工厂层面的应用：

**决策层：** 工业大模型，负责跨工序、跨车间的统筹调度与优化。

**执行层：** 垂直领域的小型模型，专攻具体任务，例如检测微小产品缺陷，或控制设备进行精密操作，响应速度快到微秒级。

**代理层：** 智能体集群，宛如一群勤劳的 AGV 小车，负责调用各类工具，协调人机协作。

国有企业推进数字化转型，主要有两大法宝：

第一是场景垄断权。比如国家电网，其电表连接全国 11 亿家庭和工厂，蕴藏的电力数据金矿，他人望洋兴叹。再看高铁，钢轨上的传感器日夜不停采集数据，这道厚实的数据壁垒，非同类企业能轻易逾越。

第二是生态控制力。从底层算力的天翼云，到上层运行的各类工业软件（如鲲鹏系列），他们致力于构建从底层到顶层自主可控的“全家桶”，将命脉紧紧掌握在自己手中。

**未来预测：**

**2025–2026 年：** 必须攻克难关，将深奥的工业原理知识与大模型强大的学习能力真正融合。

**2027 年：** 实现设备之间自主沟通、协同决策，犹如一支训练有素的军队。

**窗口期将关闭：** 时间一到，那些陈旧的工业软件架构，将被彻底淘汰进历史。

结尾：仰望星空，脚踏实地，一起破局！！！