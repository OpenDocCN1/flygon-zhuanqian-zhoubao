# Cursor 零基础：10 分钟手搓贪吃蛇，不懂代码也能实现创意

#AI编程突破#

AI 领域近来突飞猛进，对话、写作、作画、视频生成层出不穷。编程工具最近也迎来重大突破。我亲身体验了 Cursor，随手做了几个小玩意，不禁感慨：程序员这个行当似乎也不再铁饭碗。

接下来先带你快速上手 Cursor 的安装与核心操作，再拆解我如何用它零代码做贪吃蛇。完整目录可见星球或飞书：[https://cb9l4auhr6.feishu.cn/docx/MWX1d9OEFoKDnexq5Abclfbrnie?from=from_copylink](https://cb9l4auhr6.feishu.cn/docx/MWX1d9OEFoKDnexq5Abclfbrnie?from=from_copylink)

![](img/050aaa44575290bdfce3912a734e848a.png)

# 一、安装 Cursor

Cursor 下载安装非常轻松，对网络没有特殊要求。官网地址：

[https://www.cursor.com/](https://www.cursor.com)

![](img/667d162c2bc684be2f5a703f4741a81f.png)

下载完成后，双击安装包，按照提示逐步完成安装即可。

# 二、Cursor 的核心工作流

Cursor 主打口号是「让你拥有非凡生产力」，堪称 AI 协同编程的得力助手。

与微软推出的 GitHub Copilot 编程助手不同，Cursor 不仅支持点击 Tab 键做代码补全，还能让你修改指定代码段，甚至一次性改多个文件。零基础用户单靠 Copilot 很难独立跑通一个程序，而 Cursor 就能办到。

**不管你是编程新手还是资深开发者，Cursor 都是个实用的[编程伙伴]。**

## 1. Cursor Tab - 智能补全增强版

使用 Cursor Tab 很直接：写完一段代码后按 Tab，它会根据上面的代码或注释，自动补全后续内容。举例，我先写下注释「支持自定义贪吃蛇的颜色和形状」，如果不知道接下来怎么写，或者想快速预览效果，就换行并按下 Tab 键，相关代码就会自动生成。还能连续按 Tab 获得多行代码，红色框里标注的就是按 Tab 产生的代码。

![](img/e805e295206bf34237b78e11cd2eefaa.png)

这一点和 GitHub Copilot 相近：Cursor 能预判你接下来要写什么，自动帮你补完。

## 2. Ctrl+K - 内联对话框，想改哪就点哪

按下 Ctrl+K 会弹出内嵌对话框，让你专注于修改鼠标所在位置的代码，这个功能非常实用。与其他 AI 编程工具相比，你可以随心所欲地改动目标区域，想改哪里就点哪里。

在对话框里，我们可以用

![](img/1d2365154573cb8e2114bfdb33a8b189.png)

![](img/aed99c585faf811aaafa24148692974a.png)

## 3. Ctrl+L - 自然语言对话式交互界面

同时按 Ctrl 和 L，侧边栏会出现聊天窗口（Chat）。在这里，用自然语言描述想实现的功能，Cursor 会调用后台的大模型（比如 ChatGPT、Claude）生成对应文件和代码，甚至一行代码都不需要亲手写，就像平时聊天一样。用 Cursor 的感觉，就像我是老板，指挥专业程序员把我想象中的产品做出来。

![](img/cb3d481f4374a36148c121d82235f879.png)

## 4. Composer - 一次操控多个文件

Chat 侧边栏旁边还有一个 Composer 功能，它支持通过对话同时修改多个文件，对较复杂的程序来说简直是神器。Cursor 会读取多个文件作为上下文，结合你的指令，决定输出什么代码。

![](img/234fbf9d8d3a282da45124a4b6742f7e.png)

![](img/c43234692b7b9707a7327ea1808ddde1.png)

简单梳理一下 Cursor 的核心功能，掌握这些知识点就足以开发一些有趣的程序。接下来我将演示如何用 10 分钟做出一个贪吃蛇小游戏，而且全程一行代码都没写，完全是和 Cursor 用自然语言对话完成的。

**以上就是用 Cursor 编程的基础知识，记住这几个快捷键，你就能开始动手写第一个软件。那就开始享受编程的乐趣吧！**

# 三、10 分钟做出一个贪吃蛇游戏

首先在本地任意位置新建一个文件夹，命名为「贪吃蛇游戏」。

![](img/61585e65d9da7171a67857f163d50fbb.png)

我在 Chat 栏输入：我想做一个贪吃蛇网页游戏，请给出代码。

![](img/92c497bb7b9803a62c235882841bf9bc.png)

Cursor 很快生成了两个文件：一个 HTML 页面，以及控制游戏逻辑的 JS 脚本。不必纠结这两个文件具体是什么，只关注你想实现的功能即可。

以下是 Cursor 生成的 HTML 文件：

<!DOCTYPE html>

<html>

<head>

<title>贪吃蛇小游戏</title>

<style>

canvas {

border: 1px solid #000;

}

.play-area {

text-align: center;

margin-top: 20px;

}

</style>

</head>

<body>

<div class="play-area">

<canvas id="snakeCanvas" width="400" height="400"></canvas>

<p>得分: <span id="points">0</span></p>

<p>方向键操控蛇的移动</p>

</div>

<script src="game.js"></script>

</body>

</html>

接着是 JavaScript 代码：

const board = document.getElementById('snakeCanvas');

const brush = board.getContext('2d');

const pointsBoard = document.getElementById('points');

const step = 20;

const limit = board.width / step;

let serpent = [

{ x: 10, y: 10 }

];

let apple = {

x: Math.floor(Math.random() * limit),

y: Math.floor(Math.random() * limit)

};

let vx = 0;

let vy = 0;

let points = 0;

document.addEventListener('keydown', steer);

function steer(event) {

const LEFT_KEY = 37;

const RIGHT_KEY = 39;

const UP_KEY = 38;

const DOWN_KEY = 40;

const keyPressed = event.keyCode;

const goingUp = vy === -1;

const goingDown = vy === 1;

const goingRight = vx === 1;

const goingLeft = vx === -1;

if (keyPressed === LEFT_KEY && !goingRight) {

vx = -1;

vy = 0;

}

if (keyPressed === UP_KEY && !goingDown) {

vx = 0;

vy = -1;

}

if (keyPressed === RIGHT_KEY && !goingLeft) {

vx = 1;

vy = 0;

}

if (keyPressed === DOWN_KEY && !goingUp) {

vx = 0;

vy = 1;

}

}

function render() {

// 推进蛇身

const head = { x: serpent[0].x + vx, y: serpent[0].y + vy };

serpent.unshift(head);

// 检查是否吃到食物

if (head.x === apple.x && head.y === apple.y) {

points += 10;

pointsBoard.textContent = points;

spawnApple();

} else {

serpent.pop();

}

// 清空画布

brush.fillStyle = 'white';

brush.fillRect(0, 0, board.width, board.height);

// 画蛇

brush.fillStyle = 'green';

serpent.forEach(segment => {

brush.fillRect(segment.x * step, segment.y * step, step - 2, step - 2);

});

// 画食物

brush.fillStyle = 'red';

brush.fillRect(apple.x * step, apple.y * step, step - 2, step - 2);

// 检查游戏结束

if (checkOver()) {

alert('游戏结束！得分：' + points);

restart();

return;

}

setTimeout(render, 100);

}

function spawnApple() {

apple.x = Math.floor(Math.random() * limit);

apple.y = Math.floor(Math.random() * limit);

}

function checkOver() {

// 撞墙

if (serpent[0].x < 0 || serpent[0].x >= limit || 

serpent[0].y < 0 || serpent[0].y >= limit) {

return true;

}

// 撞到自己

for (let i = 1; i < serpent.length; i++) {

if (serpent[i].x === serpent[0].x && serpent[i].y === serpent[0].y) {

return true;

}

}

return false;

}

function restart() {

serpent = [{ x: 10, y: 10 }];

apple = {

x: Math.floor(Math.random() * limit),

y: Math.floor(Math.random() * limit)

};

vx = 0;

vy = 0;

points = 0;

pointsBoard.textContent = points;

render();

}

render();

**这款贪吃蛇小游戏具备以下功能：**

用方向键控制蛇移动

吃到食物加分，蛇身变长

撞墙或自咬会结束游戏

屏幕显示当前得分

游戏结束后可重新开始

游戏的主要特色：

蛇身显示为绿色

食物显示为红色

每个食物加 10 分

更新频率为每 100 毫秒一次，速度适中

运行游戏的步骤：

新建文件夹

把代码分别保存为 index.html 和 game.js

在浏览器打开 index.html

想调整游戏，可以修改以下参数：

gridSize：改变网格大小

setTimeout 的延迟时间：改变游戏速度

分数增加的数值

蛇和食物的颜色

![](img/521420204dbc938b4bc7e1e64b2fa46f.png)

接着，打开刚才新建的文件夹，找到 index 文件双击即可。

![](img/b548b60c0409a235351761abf71bf35d.png)

贪吃蛇移动太快，开局就 Game Over：

![](img/0b293bbb06fd81815473b9148d12eac9.png)

我对 Cursor 说：贪吃蛇移动太快，请加一个难度等级选项，用来设置移动速度。

![](img/72283f56dd0a1e1fbc6fecef3c796054.png)

Cursor 很聪明，它发现 index.html 和 game.js 已经存在，建议先添加样式文件，再完善游戏逻辑。

![](img/e7c7dda2a61019e933a8cbf3e3bb392c.png)

![](img/822e7a80c7f7f094b76a97d6425c6451.png)

重新运行，现在游戏里可以选择难度了：

![](img/a54e90a5342100d4c54c27803c31c2b6.png)

觉得游戏不够炫酷，我决定加点特效，在对话框输入：得分达到 100 分后，贪吃蛇变色，比如变成金色。

![](img/2bca25f3ef449192482233d85e5127b6.png)

重新运行，得分超过 100 分时，界面闪过金光，贪吃蛇全身变金色。

![](img/94a2fd1e4b7743fc94e18ccdf02b1408.png)

再想一想，我还想加入得分排名功能：支持玩家输入姓名，显示得分榜单，前三名带有特殊标识。

Cursor 生成第一版代码后，主动提出继续完善。

![](img/159bddaacb4f11402407284c3128a1c5.png)

排名功能也实现了：

![](img/39f7abe96c9763a4b20daf6b0208ee54.png)

仍觉得不够完美，我想要自定义贪吃蛇的形状和颜色。

![](img/aed99c585faf811aaafa24148692974a.png)

代码生成后，点击 **[ Accept all]**，Cursor 会分析新代码如何与已有代码合并。

![](img/0167fa5b539fde82bed917ec5416d8a7.png)

Cursor 像资深程序员，修改代码时清楚先后顺序，遇到不兼容也会分步骤处理。太棒了，真是好帮手！

![](img/fc50d0fb5dfbafd1e68658fc6f56ec06.png)

更让我惊讶的是，Cursor 对产品理解也很到位，下面是它给出代码后的功能总结、简单使用手册，还有进一步优化建议。

![](img/3b11710d477fc5c00c40a28553b24f1c.png)

刷新页面（按 F5 或右键菜单选择重新加载，这里我用的是谷歌 Chrome 浏览器）

![](img/045786b476c89b8ae2ee2fdd0a7ec129.png)

![](img/8fc728248eb53017e9d4a4c9ab68454d.png)

一个简易版贪吃蛇小游戏就完成了。是不是很简单？甚至全程一行代码都没亲手写。

不得不感叹 AI 太强了，如果继续发展，程序员这个职业也会面临冲击。

# 四、边干边学，别先去学

昨天听了花生老师的分享（App Store「小猫补光灯」开发者），还和身边朋友交流了一下，有两点深刻体会。

**第一点是知识的诅咒。**

很多程序员，包括我的同事，对 Cursor 这类 AI 编程辅助工具的看法是：

“只能写简单程序”

“生成的代码难维护，不适合大型软件。”

**第二点是小白的恐惧。**

“要不要变成知识，用什么语言好”

“开发后怎么变现”

“用 Cursor 还是用别的工具更好”

对于第一种观点，我建议别纠结工具当下是否完善，先积极拥抱。我从 2023 年就开始用 GitHub Copilot、ChatGPT，现在又用 Cursor 辅助工作编程（我是互联网程序员），省下了不少时间。AI 发展很快，不拥抱新生产力工具，跟以前坚持用“记事本写代码，不用专业 IDE”差不多。

对于第二种观点，我觉得别想太多，先用再说。不管是传统编程还是 AI 编程，都需要动手练习。

先做一点小工具、小游戏，享受创造的乐趣，遇到解决不了的再学也不晚。我虽然是程序员，但也是第一次用 Cursor，没看文档，安装后打开软件，看了几个 Tips 就直接上手了。

今天看到一句很有收获的话，来自 OpenAI CEO 山姆·奥特曼：「要边干边学，别先去学。」这是条被低估的人生建议。

#AI编程突破#

---

### 飞书文档内容

【飞书文档内容】

Cursor 新神器，零基础 10 分钟做贪吃蛇！

AI 领域近两年日新月异：聊天、写作、作画、视频生成层出不穷。AI 编程工具近期也有突破性进展。我体验了 Cursor，随手做了几个小东西，感觉程序员这个职业也面临挑战。

# 十分钟零代码做贪吃蛇：Cursor快速入门

本文直接进入正题：Cursor 怎么安装，几个核心操作怎么使用，以及如何在十分钟内零代码完成一个贪吃蛇小游戏。

## 一、Cursor 安装步骤

Cursor 的安装非常简单，不需要特殊的网络环境。官方下载地址：

https://www.cursor.com/

下载完成后，双击安装包，按照提示一步步安装即可。

## 二、Cursor 的四大核心操作

Cursor 的口号是【让你具有非凡的生产力】，堪称 AI 协助编程的最佳方式。与微软推出的 GitHub Copilot 编程助手不同，Cursor 不仅支持点击 Tab 键进行代码补全，还支持修改指定代码，甚至同时修改多个文件。如果你不懂编程，仅靠 GitHub Copilot 很难独立写出一个可运行的程序，但使用 Cursor 就可以做到。

无论你是不懂编程的小白，还是资深程序员，Cursor 都是一个非常有用的编程队友。

1. **Cursor Tab - 加强版智能代码补全**

Cursor Tab 的使用很简单：写完一段代码后，按下 Tab，Cursor 会根据上面的代码或者注释，补全下面的代码。比如先写一句注释：支持自定义贪吃蛇的颜色和形状。如果不知道下面该怎么写，或者想试一下，按回车另起一行，再按 Tab 键，相关代码就会自动生成。还可以连续按 Tab 键生成多行代码，红色框中的代码就是按 Tab 键生成的。

这一点 Cursor 和 GitHub Copilot 类似，简单来说，就是它可以预测我们下一段想要写的代码，并自动帮我们完成。

2. **Ctrl+K - 内联对话框，想改哪里就点哪里**

使用 Ctrl+K 可以唤起 Cursor 的内嵌对话框，在这里你可以专注于改动或增加鼠标所在位置的代码，这个功能非常好用。相比其他 AI 编程工具，我们可以随心所欲地修改想改动的地方，想改哪里就改哪里。

在对话框里，我们可以用

3. **Ctrl+L - 和 Cursor 的自然语言对话式交互界面**

同时按下电脑的 Ctrl 键和 L 键，会唤起侧边栏对话栏（Chat）。在这里，我们可以用自然语言描述想让程序实现的功能，Cursor 会调用背后的大模型，例如 ChatGPT、Claude，为我们生成相关文件和代码，甚至一行代码都不用写，完全和对话一样。使用 Cursor 的体验就像我是一个老板，指挥着专业的程序员完成我想象中的产品。

4. **Composer - 一次性操控多个文件**

Chat 侧边栏旁边还有一个 Composer 功能，这个功能支持通过对话同时修改多个文件，对于比较复杂的程序来说简直是神器。Cursor 会读取多个文件，作为上下文，和我们的指令一起去决定输出什么样的代码。

好，上面简单介绍了 Cursor 的功能，掌握这些知识点，就足够我们做一些有趣的程序了。接下来演示如何只用十分钟做出一个贪吃蛇游戏，而且我一行代码都没有写，全程都是在和 Cursor 用自然语言交流。

以上就是使用 Cursor 编程的前置知识，掌握上面几个快捷键，就可以开始上手编写自己的第一个软件了。来，开始享受编程的乐趣吧！

## 三、十分钟做出一个贪吃蛇游戏

首先在本地随便找个位置新建一个文件夹，命名为【贪吃蛇游戏】。

在 Chat 栏里，输入下面这段文字：我现在要做一个贪吃蛇的网页游戏，请给出代码。

很快，Cursor 帮我们生成了两个文件，一个 Html 页面，以及游戏控制相关的 Js 脚本。这里我们可以无视这两个页面是什么，只需要关注我们想让游戏实现的功能即可。

下面是 Cursor 生成的 HTML 文件：

```html
<!DOCTYPE html>

<html>

<head>

    <title>贪吃蛇游戏</title>

    <style>

        canvas {

            border: 1px solid black;

        }

        .game-container {

            text-align: center;

            margin-top: 20px;

        }

    </style>

</head>

<body>

    <div class="game-container">

        <canvas id="gameCanvas" width="400" height="400"></canvas>

        <p>分数: <span id="score">0</span></p>

        <p>使用方向键控制蛇的移动</p>

    </div>

    <script src="game.js"></script>

</body>

</html>
```

然后是 JavaScript 代码：

```javascript
const canvas = document.getElementById('gameCanvas');

const ctx = canvas.getContext('2d');

const scoreElement = document.getElementById('score');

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

document.addEventListener('keydown', changeDirection);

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

    if (keyPressed === LEFT_KEY && !goingRight) {

        dx = -1;

        dy = 0;

    }

    if (keyPressed === UP_KEY && !goingDown) {

        dx = 0;

        dy = -1;

    }

    if (keyPressed === RIGHT_KEY && !goingLeft) {

        dx = 1;

        dy = 0;

    }

    if (keyPressed === DOWN_KEY && !goingUp) {

        dx = 0;

        dy = 1;

    }

}

function drawGame() {

    // 移动蛇

    const head = { x: snake[0].x + dx, y: snake[0].y + dy };

    snake.unshift(head);

    // 检查是否吃到食物

    if (head.x === food.x && head.y === food.y) {

        score += 10;

        scoreElement.textContent = score;

        generateFood();

    } else {

        snake.pop();

    }

    // 清空画布

    ctx.fillStyle = 'white';

    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // 画蛇

    ctx.fillStyle = 'green';

    snake.forEach(segment => {

        ctx.fillRect(segment.x * gridSize, segment.y * gridSize, gridSize - 2, gridSize - 2);

    });

    // 画食物

    ctx.fillStyle = 'red';

    ctx.fillRect(food.x * gridSize, food.y * gridSize, gridSize - 2, gridSize - 2);

    // 检查游戏结束

    if (isGameOver()) {

        alert('游戏结束！得分：' + score);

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

    if (snake[0].x < 0 || snake[0].x >= tileCount || 

        snake[0].y < 0 || snake[0].y >= tileCount) {

        return true;

    }

    // 撞到自己

    for (let i = 1; i < snake.length; i++) {

        if (snake[i].x === snake[0].x && snake[i].y === snake[0].y) {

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

这个贪吃蛇游戏包含以下功能：

使用方向键控制蛇的移动

吃到食物会增加分数和蛇的长度

撞墙或撞到自己会结束游戏

显示当前分数

游戏结束后可以重新开始

游戏的主要特点：

蛇以绿色显示

食物以红色显示

每吃到一个食物得 10 分

游戏速度适中，每 100 毫秒更新一次

要运行游戏，只需要：

创建一个新文件夹

将上述代码分别保存为 index.html 和 game.js

在浏览器中打开 index.html 文件

你可以根据需要调整以下参数来修改游戏：

gridSize：改变网格大小

setTimeout 的延迟时间：改变游戏速度

分数增加的数值

蛇和食物的颜色

好了，我们找到刚才创建的文件夹，找到 index 文件，双击。

贪吃蛇的移动速度太快，开局就 Gameover 了：

然后我对 Cursor 说：贪吃蛇移动的速度很快，所以我需要添加一个难度等级设置的功能，支持设置贪吃蛇的移动速度。

Cursor 非常聪明，告诉我它看到已经有了 index.html 和 game.js 文件。让我先添加样式文件，然后完善游戏逻辑。

重新运行，这次可以看到我们的小游戏已经可以选择难度了：

看着游戏不够酷炫，我决定稍微加点特效，于是我在对话框输入道：在得到 100 分后，贪吃蛇变换颜色，例如变成金色。

然后重新运行，当我得分超过 100 分时，游戏界面一阵金光闪过，贪吃蛇全身变成了金色。

然后我还想实现得分排名功能：游戏还需要支持玩家输入名字，并且支持得分排行榜。排行榜前三名分别有特殊标识。

cursor 生成第一版代码后，主动要继续完善代码。

排名功能也有了：

觉得还是不够好，想做一个自定义贪吃蛇形状和颜色功能。

生成好代码，点击 [ Accept all]，Cursor 会分析生成的代码如何补充到我们前面已经写好的代码中。

Cursor 就好像一个资深的程序员，在修改代码时知道先尝试修改什么，再尝试修改什么。当代码不兼容时，还会尝试分步骤完成。太棒了，真是好队友！

同时，我惊讶的发现，Cursor 对于产品的理解也很有水平，下面这段是 Cursor 给出代码后，对当前代码功能的总结，简单的用户操作手册，甚至给出了一些进一步优化的建议。

让我们重新刷新页面（按 F5 或者右键唤出菜单，选择重新加载。此处我用的是谷歌的 Chrome 浏览器）

至此，一个简易版贪吃蛇小游戏就已经完成了。是不是很简单？甚至我全程一行代码都没有写。

不得不感叹 AI 太强了，继续发展下去，程序员也危险了！

## 四、要边干边学，别先去学

昨天听了花生老师的分享（APP store 小猫补光灯开发者），也和周围的人进行了一些交流，有两个比较深的体会。

一个是知识的诅咒。

很多程序员，包括我的同事对 Cursor 这类 AI 辅助编程工具的看法是：

“只能写简单的程序”

“写出来的代码难维护，对大型软件不适用。”

一个是小白的恐惧。

“需要什么变成知识吗，用什么语言好”

“开发后变现模式是什么”

“用 Cursor 还是用某某工具好”

对于前者，我建议是先不要想工具当下是否完美，先积极拥抱。我自己从 2023 年开始用 GitHub copilot、chatgpt，现在又用 cursor 来帮助我在工作中编程（我是一个互联网程序员），节省了很多时间。可以看到 AI 发展很快的。不拥抱新生产力工具，和以前坚持使用“记事本编程，不用专业的 IDE”没啥区别。

对于后者，我觉得不要想前顾后，先用起来再说。不论是传统编程，还是现在的 AI 编程，是需要上手练的。

先做一点点小工具，小游戏，享受创造的乐趣。遇到解决不了的再学也不晚。我自己本人虽然是程序员，但也是第一次用 Cursor，我没看文档，下载软件后打开 Cursor 后看了几个 Tips，就开始直接上手使用了。

今天看到一句话，很有收获，来自 OpenAI 的 CEO 山姆·奥特曼，他说：要边干干边学，别先去学。这是一条被低估的人生建议。