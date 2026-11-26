# 零基础也能做游戏？Cursor 实测：10 分钟搞定贪吃蛇

近一年，人工智能领域日新月异：聊天机器人、文案创作、绘画、视频生成……而智能编程工具也取得重大进展。我亲身体验了 Cursor，随手做了几个小玩意儿，不禁想：写代码的工作岗位也会受影响。

下面不绕弯子，先讲 Cursor 怎么装，再过几个基础操作，最后实操演示怎么用它快速做一个贪吃蛇小游戏。

# 一、怎么安装 Cursor

Cursor 的下载和安装都很简单，不需要特殊网络环境。官网下载链接：

https://www.cursor.com/

![](img/6bc551ab750b6ec918161ac010f26390.png)

下载完后双击运行，跟着安装向导完成即可。

# 二、Cursor 常用操作

Cursor 的口号是【让你具有非凡的生产力】，是和 AI 一起写程序的好帮手。

跟 GitHub Copilot 不同，Cursor 除了按 Tab 补全代码，还能修改指定代码，甚至同时改多个文件。如果你不懂编程，只靠 Copilot 很难独立写出能跑的程序，但用 Cursor 就可以。

不管你是编程小白还是老练开发者，Cursor 都能当你靠谱的 [编程队友]。

## 1. 第一招：Cursor Tab，更聪明的代码补全

Cursor Tab 很好用：写完代码后按 Tab，Cursor 会根据上面的代码或注释，自动补全下面的内容。比如我先写了句注释：‘支持自定义贪吃蛇的颜色和形状’。如果接下来不知道咋写，或者想试试，就回车另起一行，再按 Tab，相关代码就自动出来了。还能连续按 Tab 生成多行，红色框里就是按 Tab 生成的代码。

![](img/6095220219a3b5772a618c3ce85eb0ca.png)

简单说，这和 GitHub Copilot 差不多，就是猜出你下一段想写的代码，自动帮你完成。

## 2. 第二招：Ctrl+K，内嵌对话框，想改哪点哪

按 Ctrl+K 能唤起 Cursor 的内嵌对话框，在这里你可以专注修改或增加鼠标点击处的代码，这个功能特别好用。对比其他的编程助手，Cursor 让你随心所欲修改想改的地方，想改哪就改哪。

对话框里，你可以：

![](img/296adf561361d9e994162669c579e45c.png)

![](img/8c8fe0d708d0059b8781f93c789ea014.png)

## 3. 第三招：Ctrl+L，自然语言对话界面

同时按 Ctrl 和 L，会唤起右侧对话窗口（Chat）。这里，我们可以用自然语言描述想让程序实现的功能，Cursor 调用背后的大模型，例如 ChatGPT, Claude，为我们生成相关文件和代码，甚至一行指令都不用写，完全和对话一样。使用 Cursor 给我的体验就像我是一个老板，指挥着专业的程序员完成我想象中的产品。

![](img/717a65da77a8495e16ddfa79f30478a5.png)

## 4. 第四招：Composer，一次性操控多个文件

右侧对话窗口旁边还有一个 Composer 这个工具，它支持我们通过对话改动多个文件，这对于比较复杂的程序来说简直是神器。Cursor 读取多个文件，作为上下文，和我们的指令一起去决定输出什么样的代码。

![](img/7b5f28b950eb63d0953ca608299ea9ac.png)

![](img/4abfab3abba3277c8980735a26c51c60.png)

好，上面简单介绍了 Cursor 的用法，上面的几个知识点，已经支持我们做一些有趣的程序了。下面我来演示如何只用 10 分钟做出一个贪吃蛇游戏，而且我全程没亲手写过一行指令，全程都是在和 Cursor 用自然语言交流。

掌握上面这些快捷键，你就能开始动手写自己的第一个程序了。快来享受写代码的乐趣吧！

# 三、实操：10 分钟做出贪吃蛇

首先我们先在本地随便找个地方新建文件夹，取名【贪吃蛇游戏】。

![](img/e1f970faece0abed5bed8a8d753accdf.png)

我在对话窗口里，发下面这段话：‘我现在要做一个贪吃蛇的网页游戏，请给出代码。’

![](img/d03b052d94d7cbc71e0c75f3ece3c08e.png)

很快，Cursor 提供了两份文件，一份是网页代码，另一份是控制游戏逻辑的脚本。不用纠结这两份文件具体是什么，只需要关注你想让游戏实现什么功能即可。

下面是 Cursor 提供的网页部分：

```
&lt;!DOCTYPE html&gt;
&lt;html&gt;
&lt;head&gt;
    &lt;title&gt;贪吃蛇游戏&lt;/title&gt;
    &lt;style&gt;
        canvas {
            border: 1px solid black;
        }
        .game-container {
            text-align: center;
            margin-top: 20px;
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;game-container&quot;&gt;
        &lt;canvas id=&quot;gameCanvas&quot; width=&quot;400&quot; height=&quot;400&quot;&gt;&lt;/canvas&gt;
        &lt;p&gt;分数: &lt;span id=&quot;score&quot;&gt;0&lt;/span&gt;&lt;/p&gt;
        &lt;p&gt;使用方向键控制蛇的移动&lt;/p&gt;
    &lt;/div&gt;
    &lt;script src=&quot;game.js&quot;&gt;&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

接着是脚本部分：

```
const canvas = document.getElementById(&#x27;gameCanvas&#x27;);
const ctx = canvas.getContext(&#x27;2d&#x27;);
const scoreElement = document.getElementById(&#x27;score&#x27;);

const gridSize = 20;
const tileCount = canvas.width / gridSize;

let snake = [
    { x: 10, y: 10 }
];
let food = {
    x: Math.floor(Math.random() * tileCount),
    y: Math.floor(Math.random() * tileCount)
};
let dx = 0;
let dy = 0;
let score = 0;

document.addEventListener(&#x27;keydown&#x27;, changeDirection);

function changeDirection(event) {
    const LEFT_KEY = 37;
    const RIGHT_KEY = 39;
    const UP_KEY = 38;
    const DOWN_KEY = 40;

    const keyPressed = event.keyCode;
    const goingUp = dy === -1;
    const goingDown = dy === 1;
    const goingRight = dx === 1;
    const goingLeft = dx === -1;

    if (keyPressed === LEFT_KEY &amp;&amp; !goingRight) {
        dx = -1;
        dy = 0;
    }
    if (keyPressed === UP_KEY &amp;&amp; !goingDown) {
        dx = 0;
        dy = -1;
    }
    if (keyPressed === RIGHT_KEY &amp;&amp; !goingLeft) {
        dx = 1;
        dy = 0;
    }
    if (keyPressed === DOWN_KEY &amp;&amp; !goingUp) {
        dx = 0;
        dy = 1;
    }
}

function drawGame() {
    // 移动蛇
    const head = { x: snake[0].x + dx, y: snake[0].y + dy };
    snake.unshift(head);

    // 检查是否吃到食物
    if (head.x === food.x &amp;&amp; head.y === food.y) {
        score += 10;
        scoreElement.textContent = score;
        generateFood();
    } else {
        snake.pop();
    }

    // 清空画布
    ctx.fillStyle = &#x27;white&#x27;;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // 画蛇
    ctx.fillStyle = &#x27;green&#x27;;
    snake.forEach(segment =&gt; {
        ctx.fillRect(segment.x * gridSize, segment.y * gridSize, gridSize - 2, gridSize - 2);
    });

    // 画食物
    ctx.fillStyle = &#x27;red&#x27;;
    ctx.fillRect(food.x * gridSize, food.y * gridSize, gridSize - 2, gridSize - 2);

    // 检查游戏结束
    if (isGameOver()) {
        alert(&#x27;游戏结束！得分：&#x27; + score);
        resetGame();
        return;
    }

    setTimeout(drawGame, 100);
}

function generateFood() {
    food.x = Math.floor(Math.random() * tileCount);
    food.y = Math.floor(Math.random() * tileCount);
}

function isGameOver() {
    // 撞墙
    if (snake[0].x &lt; 0 || snake[0].x &gt;= tileCount || 
        snake[0].y &lt; 0 || snake[0].y &gt;= tileCount) {
        return true;
    }

    // 撞到自己
    for (let i = 1; i &lt; snake.length; i++) {
        if (snake[i].x === snake[0].x &amp;&amp; snake[i].y === snake[0].y) {
            return true;
        }
    }
    return false;
}

function resetGame() {
    snake = [{ x: 10, y: 10 }];
    food = {
        x: Math.floor(Math.random() * tileCount),
        y: Math.floor(Math.random() * tileCount)
    };
    dx = 0;
    dy = 0;
    score = 0;
    scoreElement.textContent = score;
    drawGame();
}

drawGame();
```

**这个贪吃蛇游戏包含以下功能：**

使用方向键控制蛇的移动

吃到食物会增加分数和蛇的长度

撞墙或撞到自己会结束游戏

显示当前分数

游戏结束后可以重新开始

游戏的主要特点：

蛇以绿色显示

食物以红色显示

每吃到一个食物得10分

游戏速度适中，每100毫秒更新一次

要运行游戏，只需要：

新建文件夹

把上述代码分别保存为 index.html 和 game.js

在浏览器中打开 index.html

你可以根据需要调整以下参数来修改游戏：

gridSize：改变网格大小

setTimeout 的延迟时间：改变游戏速度

分数增加的数值

蛇和食物的颜色

![](img/31bab1df20671cb6ecec6778207deb01.png)

好了，我们找到刚才创建的文件夹，找到网页文件，双击。

![](img/bbaf95cded1b143b16d1df6828ffeb3a.png)

贪吃蛇的移动速度太快，开局就 Gameover 了：

![](img/713ad5e8a4e7530ac3030ead3e98f8c5.png)

然后我对 Cursor 说：贪吃蛇移动的速度很快，所以我需要添加一个难度等级设置的功能，支持设置贪吃蛇的移动速度。

![](img/bb008329d45165337247aeff81e73dd2.png)

Cursor 非常聪明，告诉我它看到已经有了网页文件和脚本文件。让我先添加样式文件，然后完善游戏逻辑。

![](img/ec6088cb28108ce214c501fa5eb77b1e.png)

![](img/114ec7c0e4a794f70c4bfb46deedc68a.png)

重新运行，这次可以看到我们的小游戏已经可以选择难度了：

![](img/264e9b597ece46cd41c2f15b45cd9d9c.png)

看着游戏不够酷炫，我决定稍微加点特效，于是我在对话框输入道：在得到100分后，贪吃蛇变换颜色，例如变成金色。

![](img/19fbe86f993b5ec09ca660fd0bff72f5.png)

然后重新运行，当我得分超过 100分时，游戏界面一阵金光闪过，贪吃蛇全身变成了金色。

![](img/fdb1399b5df7af6854d16bc90c9d698e.png)

然后我还想实现得分排名功能：游戏还需要支持玩家输入名字，并且支持得分排行榜。排行榜前三名分别有特殊标识。

Cursor 提供第一版代码后，主动要继续完善代码。

![](img/a12bc6c25533111cd83dd4f88b06b1f5.png)

排名功能也有了：

![](img/7e332a73937f9fa0126bfa46ef1c8687.png)

觉得还是不够好，想做一个自定义贪吃蛇形状和颜色功能。

![](img/41558c7ab0b8de900f818d2843b9a435.png)

生成好代码，点击 [ Accept all]，Cursor 分析生成的代码如何补充到我们前面已经写好的代码中。

![](img/36b0603a98a9a60b444fe37a1033b599.png)

Cursor 就好像一个资深的程序员，在修改代码时知道先尝试修改什么，再尝试修改什么。当代码不兼容时，还会尝试分步骤完成。太棒了，真是好队友！

![](img/63a25d7570f42e707aec512f070c9a13.png)

同时，我惊讶的发现，Cursor 对于产品的理解也很有水平，下面这段是 Cursor 给出代码后，对当前代码功能的总结，简单的用户操作手册，甚至给出了一些进一步优化的建议。

![](img/980b63e137b835565e7595c5f9d79883.png)

让我们重新刷新页面（按 F5 或右键唤出菜单，选择重新加载。此处我用的是谷歌浏览器）

![](img/213e5aed03558ac76ff07e43a365795f.png)

![](img/326732b8b1856b3496936dbf10b8489c.png)

至此，一个简易版贪吃蛇小游戏就已经完成了。是不是很简单？甚至我全程没亲手写过一行指令。

不禁感慨，人工智能厉害，继续发展下去，写代码的工作也面临挑战了！

# 四、先动手再学习，别先学再做

昨天听了花生老师的分享（APP store 小猫补光灯开发者），也和周围的人进行了一些交流，有两个比较深的体会。

**第一个是经验带来的局限。**

很多写代码的人，包括我的同事，对 Cursor 这类智能编程工具的看法是：

“只能写简单的程序”

“写出来的代码难维护，对大型软件不适用”

**第二个是新手的顾虑。**

“是不是得先变成知识，用哪种语言好”

“开发后变现模式是什么”

“用 Cursor 还是用某某工具好”

# 先上手，再求完美

不必纠结当下的AI工具是否已经完美，更重要的，是尽快把它接纳进自己的工作流。

我是一名互联网程序员，2023年起就在工作中引入GitHub Copilot和ChatGPT，最近又把Cursor加入日常辅助编程。这些工具帮我省下了大量时间，也让我直观感受到：AI迭代的速度有多快。如果此刻还抗拒新一代生产力工具，就好比当年以“只用记事本写代码、拒绝碰专业IDE”为荣，最终只会让自己落后。

至于学习方法，别太多前顾后顾，直接上手用才是正路。无论你写的是传统代码，还是用AI辅助编程，都离不开实际操练。建议先从小工具、简易小游戏入手，先享受创造的乐趣，卡壳了再回来补知识也不迟。

我自己就是活例证。作为程序员，我第一次接触Cursor时，一份文档都没有读，只是下载好软件、快速浏览了几条入门提示，就直接开始实操了。

最近读到OpenAI CEO山姆·奥特曼的一段话，很受触动：要边干边学，别先去学。这条建议常被低估，却是非常实用的人生原则。
