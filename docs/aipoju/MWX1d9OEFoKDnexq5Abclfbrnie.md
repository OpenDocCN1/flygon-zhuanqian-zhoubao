# AI 新神器 Cusor，不懂编程， 10分钟手搓一个做贪吃蛇游戏！

> 来源：[https://cb9l4auhr6.feishu.cn/docx/MWX1d9OEFoKDnexq5Abclfbrnie](https://cb9l4auhr6.feishu.cn/docx/MWX1d9OEFoKDnexq5Abclfbrnie)

今年 AI 工具的发展太迅速了：对话，写作，绘画，生成视频。最近，AI 编程工具也有了突破式的发展。比如我体验了 AI 编程工具 Cursor，上手写了些小东西, 感觉程序员这个职业也危险了。

下面直接进入正题，讲下 Cursor 的安装和几个入门操作，以及我用 Cursor 做的一个贪吃蛇小游戏。

# 一、安装Cursor

Cursor的下载和安装很简单，不需要特殊的网络环境。下载地址：

https://www.cursor.com/

![](img/6bc551ab750b6ec918161ac010f26390.png)

下载好之后，双击下载好的文件，按照提示安装即可。

# 二、Cursor工作流

Cursor的口号是【让你具有非凡的生产力】，是与人工智能一起编程的最佳方式。

和微软推出的 Github Copilot 编程助手不同，Cusor 不仅支持点击Tab键进行代码补全，还支持修改指定的代码，甚至同时修改多个文件。如果你不懂编程，仅仅用 Github Copilot 很难独立写出一个可以运行的程序，但是用 Cursor就可以做到。

**无论你是不懂编程的小白，还是资深的程序员，Cur**sor 都是一个非常有用的[编程队友]。

## **1.Curs**or Tab - 加强版智能代码补全

Cus**or Tab** 的使用很简单，就是当你写下一段代码后，点击 Tab, Curor会自动根据上面的代码或者注释，补全下面的代码。比如下面的例子，我先写了一句注释 ：支持自定义贪吃蛇的颜色和形状。这时假如我不知道下面该怎么写，或者我想投个栏，这时按下回车键，另起一行，然后按下 Tab 键，相关的代码就自动生成了。这里可以联系点击Tab键，连续生成多行代码，红色框中的代码就是按 Tab 键生成的。

![](img/6095220219a3b5772a618c3ce85eb0ca.png)

这点 Cursor 和 Github Copilot 类似，简单来说，就是它可以预测我们下一段想要写的代码，并自动帮我们完成。

## 2.Ctrl+K - **内联对话框，想改哪里就点哪里!**

使用 Ctrl+K 可以唤起 Cursor的 内嵌对话框，在这里你可以专注于改动或增加你的鼠标所在位置的代码，这个功能简直太好用了。相比于其他的 AI 编程工具，我们可以随心所欲的修改我们想改动的地方，想改哪里就改哪里。

在对话框里，我们可以用

![](img/296adf561361d9e994162669c579e45c.png)

![](img/8c8fe0d708d0059b8781f93c789ea014.png)

## 3.Ctrl+L - 和Cursor的自然语言对话式交互界面

同时按下电脑的 Ctrl 键和 L 键，会唤起侧边栏对话栏（Chat）。这里，我们可以用自然语言描述我们想让程序实现的功能，Cursor 会调用背后的大模型，例如 ChatGPT, Claude,为我们生成相关文件盒代码，甚至一行代码都不用写，完全和对话一样。使用 Cursor给我的体验就像我是一个老板，指挥着专业的程序员完成我想象中的产品。

![](img/717a65da77a8495e16ddfa79f30478a5.png)

## 4.Composer - **一次性操控多个文件　**

Chat 侧边栏旁边还有一个Composer功能，这个功能支持我们通过对话同时修改多个文件，这对于比较复杂的程序来说简直是神器。Cursor 会读取多个文件，作为上下文，和我们的指令一起去决定输出什么样的代码

![](img/7b5f28b950eb63d0953ca608299ea9ac.png)

![](img/4abfab3abba3277c8980735a26c51c60.png)

好，上面简单介绍了 Cursor 的功能，上面的几个知识点，已经支持我们做一些有趣的程序了。下面我来演示如何只用10分钟做出一个贪吃蛇游戏，而且我一行代码都没有写，全程都是在和 Cursor 用自然语言交流。

**以**上就是使用Cursor编程的前置知识，掌握上面几个快捷键，就可以开始上手编写自己的第一个软件了。来，开始享受编程的乐趣吧！

# 三、10分钟做出一个贪吃蛇游戏

首先我们先在本地随笔找个位置建一个文件夹，比如【贪吃蛇游戏】。

![](img/e1f970faece0abed5bed8a8d753accdf.png)

我在 Chat 栏里，输入下面这段文字:我现在要做一个贪吃蛇的网页游戏，请给出代码。

![](img/d03b052d94d7cbc71e0c75f3ece3c08e.png)

很快，Cusor帮我们生成了一个两个文件，一个Html页面，以及游戏控制相关的Js脚本。这里我们可以无视这两个页面是什么，只需要关注我们想让游戏实现的功能即可。

下面是Cursor生成的 HTML 文件：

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

然后是 JavaScript 代码：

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

创建一个新文件夹

将上述代码分别保存为 index.html 和 game.js

在浏览器中打开 index.html 文件

你可以根据需要调整以下参数来修改游戏：

gridSize：改变网格大小

setTimeout 的延迟时间：改变游戏速度

分数增加的数值

蛇和食物的颜色

![](img/31bab1df20671cb6ecec6778207deb01.png)

好了，我们找到刚才我们创建的文件夹，找到index文件，双击。

![](img/bbaf95cded1b143b16d1df6828ffeb3a.png)

贪吃蛇的移动速度太快，开局就Gameover了：

![](img/713ad5e8a4e7530ac3030ead3e98f8c5.png)

然后我告诉Cursor :贪吃蛇移动的速度很快，所以我需要添加一个难度等级设置的功能，支持设置贪吃蛇的移动速度.

![](img/bb008329d45165337247aeff81e73dd2.png)

Cusor 非常聪明，告诉我它看到已经有了 index.html 和 game.js 文件。让我先添加样式文件，然后完善游戏逻辑。

![](img/ec6088cb28108ce214c501fa5eb77b1e.png)

![](img/114ec7c0e4a794f70c4bfb46deedc68a.png)

重新运行，这次可以看到我们的小游戏已经可以选择难度了：

![](img/264e9b597ece46cd41c2f15b45cd9d9c.png)

看着游戏不够酷炫，我决定稍微加点特效，于是我在对话框输入道：在得到100分后，贪吃蛇变换颜色，例如变成金色。

![](img/19fbe86f993b5ec09ca660fd0bff72f5.png)

然后重新运行，当我得分超过 100分时，游戏界面一阵金光闪过，贪吃蛇全身变成了金色。

![](img/fdb1399b5df7af6854d16bc90c9d698e.png)

然后我还想实现得分排名功能：游戏还需要支持玩家输入名字，并且支持得分排行榜。排行榜前三名分别有特殊标识。

cursor生成第一版代码后，主动要继续完善代码。

![](img/a12bc6c25533111cd83dd4f88b06b1f5.png)

排名功能也有了：

![](img/7e332a73937f9fa0126bfa46ef1c8687.png)

觉得还是不够好，想做一个自定义贪吃蛇形状和颜色功能。

![](img/41558c7ab0b8de900f818d2843b9a435.png)

生成好代码，点击 [ Accept all],Cusor 会分析生成的代码如何补充到我们前面已经写好的代码中。

![](img/36b0603a98a9a60b444fe37a1033b599.png)

Cursor 就好像一个资深的程序员，在修改代码时知道先尝试修改什么，再尝试修改什么。当代码不兼容时，还会尝试分步骤完成。太棒了，真是好队友！

![](img/63a25d7570f42e707aec512f070c9a13.png)

同时，我惊讶的发现，Cursor 对于产品的理解也很有水平，下面这段是 Cursor 给出代码后，对当前代码功能的总结，简单的用户操作手册，甚至给出了一些进一步优化的建议。

![](img/980b63e137b835565e7595c5f9d79883.png)

让我们重新刷新页面（按F5或者右键唤出菜单，选择重新加载。此处我用的是谷歌的Chrome浏览器）

![](img/213e5aed03558ac76ff07e43a365795f.png)

![](img/326732b8b1856b3496936dbf10b8489c.png)

至此，一个简易版贪吃蛇小游戏就已经完成了。是不是很简单？甚至我全程一行代码都没有写。

不得不感叹 AI 太强了，继续发展下去，程序员也危险了！

# 四、**要边干边学，别先去学**

昨天听了花生老师的分享(APP store小猫补光灯开发者)，也和周围人的进行了一些交流，有两个比较深的体会。

**一个是知识的诅咒。**

很多程序员，包括我的同事对cursor这类AI辅助编程工具的看法是:

“只能写简单的程序”

“写出来的代码难维护，对大型软件不适用。

**一个是小白的恐惧。**

“需要什么变成知识吗，用什么语言好”

“开发后变现模式是什么”

“用cursor还是用某某工具好”

对于前者，我建议是先不要想工具当下是否完美，先积极拥抱。我自己从2023年开始用GitHub copilot，chatgpt，现在又用cursor来帮助我在工作中编程(我是一个互联网程序员)，节省了很多时间。可以看到AI发展很快的。不拥抱新生产力工具，和以前坚持使用“记事本编程，不用专业的IDE”没啥区别。

对于后者，我觉得不要想前顾后，先用起来再说。不论是传统编程，还是现在的AI编程是需要上手练的。

先做一点点小工具，小游戏，享受创造的乐趣。遇到解决不了的再学也不晚。我自己本人虽然是程序员，但也是第一次用 Cursor,我没看文档，下载软件后打开 Cursor后看了几个Tips,就开始直接上手使用了。

今天看到一句话，很有收获，来自OpenAI的CEO 山姆奥特曼，他说:要边干边学，别先去学。这是一条被低估的人生建议。