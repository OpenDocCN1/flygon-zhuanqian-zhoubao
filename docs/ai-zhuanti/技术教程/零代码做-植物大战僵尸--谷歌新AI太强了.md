# 零代码做《植物大战僵尸》，谷歌新AI太强了！

不写任何代码，也能做出一个能在浏览器里运行的植物大战僵尸小游戏？最近我用谷歌新发布的 AI 实测了一把，效果出乎意料。下面就把整个过程拆解给大家。

我是XXX。多谢小林催更，本期就来聊聊我是怎么零代码开发这款网页游戏的。

谷歌最近在 AI 方向动作频频，把自家的 Gemini 大模型从 2.5 Pro 升级到了 Gemini 2.5 Pro Preview 05-06。

PS：版本命名真的让人摸不着头脑，就不能简单点，叫 V1、V2 吗？再者说，这么多模型把人都搞晕了。

但这次不起眼的更新，却实力不容小觑。新模型各方面表现很优秀，借个图，先浅浅感受下。

![](img/666426cc393061b3bfd76851c3806bac.png)

特别是在编码能力上，直接超过 Claude 3.7 ，登顶全球最强模型。（现在已经不是了🐶）

![](img/4c783ebc942b0f4196a4528ab7a9c279.png)

可能这么说，你没什么体感，还以为我在吹大牛，用几个网友的例子，你可以真实的先感受一波。

1、将图像转换为基于代码的动画：

![](img/4feb79a5a927472ac0f0424120d8385b.png)

2、从草图构建应用程序：

![](img/9a7da78fb6a66924d4d9620d94fc1871.png)

3、一张图开发一个游戏

![](img/9722922425c3a5cce511eee263f42fbc.png)

除此之外，还有一个比较有意思的 case，Gemini 2.5 Pro Preview 05-06 超强的多模态理解能力，**直接可以理解视频，并生成可视化网页**。

比如我在YouTube 上看 NotebookLM 教程，现在直接可以将视频甩给他，并带上这段卡神的 Prompt。

![](img/fb2f752bf845b1ecd267164c9f2ab679.png)

打开后就可以看到这样的可视化页面：

![](img/a0d946ad8c6a31faaa77bd7646c2384f.png)

理解视频这个在上一篇介绍 NotebookLM 的时候给大家有演示过其强大之处。

这次，我比较关注的是他的代码能力，从上面几个 case 来看，确实很棒，在前端的渲染以及审美上，和 Claude 3.7 相比，有过之而不不及。

于是我灵机一动，何不用他做个植物大战僵尸小游戏试试，毕竟当年老爱玩这游戏了。

开整，为了对比，我先直接给了 Claude 3.7 一句话需求："做一个网页版的植物大战僵尸游戏"。

![](img/326c2f3397989cba037c68bc347b4888.png)

但是，没法使用啊，阳光也不掉落，感觉需要多轮对话调教。

接下来，我给了 Gemini 2.5 Pro Preview 05-06 同样的需求。

![](img/e98910ddc7491252093acc418d6fa315.png)

好家伙，直接就是个可以玩的游戏啦，你别说，还真有那么回事了，只是植物、阳光这些元素看着还有点儿丑。

而且，真的能 gameover😂

功能能用了，但是对应元素得用图片换掉。比如阳光，我在 iconfont 上找了个阳光的 SVG，将代码丢给 Gemini，让他换下。

![](img/70c5e3dfe7712bfe82687bf602a5aa07.png)

但光图标肯定不行，像向日葵，豌豆射手这种还得是用 CDN 图片来整。

于是我让 GPT4o 帮我生成，然后上传到 CDN，直接丢到 Gemini 做替换。

> 提示词：帮我画一个植物大战僵尸游戏中的僵尸，我要做网页版的植物大战僵尸游戏，图片不宜过大，请保持合适的尺寸。

![](img/82b0b9c50c03384396f2dcdfff513794.png)

一顿替换下来，效果好很多啦。可以对比感受一下。

![](img/52a6820de21b57426262d636da41dc94.png)

真实了不少，但还是感觉怪怪的，连个开始游戏的菜单都没有，不是个好游戏，好，继续搞个首页图，让他改吧。

![](img/ff75b2508628fc9fe0d7d6d13743275c.png)

报了个错，直接点击修正，让他自己修正吧，作为一个合格 AI，写出 bug 没关系，自己修吧。

![](img/c8b5442c371928bec1793151687b95e2.png)

这里，出现了问题，点击开始游戏后，就一直报错，点击修复，整个都炸了，估计是超出限制了。

复制代码到一个新对话，让他再次修改。就好了。

但问题又来了，怎么突然又多了一个开始游戏的按钮，首页中明明就有框啊，哈哈，没关系，直接把 bug 反馈。直接修改好。

在游戏中，感觉这个草坪有点丑，让他替换成更真实一点吧，比如这样：

![](img/3f8671f7514c160b0266d4dbad5b8faf.png)

确实跟换真实了，但整个画面感，嗯，多少还是有些违和😂。

直接让他按照我给的背景图来改得了，左边是我家的房子，打僵尸的操作应该是在院子里进行的。

![](img/3e600ea69c2f803fabf14fd89d7b8367.png)

让他改完后，阳光又无法搜集了，好家伙，点击直接无效果。再改吧，我的好 AI。

![](img/9c9c4ae2a2c313710f3bed3f50deec01.png)

一顿嘴轰后，感觉游戏结束应该是被吃掉了脑子，点击屏幕任意位置可以重新开始游戏。

![](img/5252e917f93e2d7c3c235917e1a15558.png)

这个时候又又出现 2 个问题，僵尸走出绿色草坪了，而且走的也太快了，直接让他调整。（没关系，哪个程序员不出点 bug 呢，AI 也一样。）

中途如果出现卡顿的情况，完全可以复制代码，新建窗口，重新开始。

经过一番调整，这个效果，我还是比较满意的。

代码我也直接贴出来给大家吧，可以基于此再调整一波，注意，元素图像可以转换到自己的CDN去放置。

<!DOCTYPE html>

<html lang="zh-CN">

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>网页版植物大战僵尸 (元素调大)</title>

<script src="https://cdn.tailwindcss.com"></script>

<link rel="preconnect" href="https://fonts.googleapis.com">

<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap" rel="stylesheet">

<style>

body {

font-family: 'Inter', 'SimHei', sans-serif;

display: flex;

flex-direction: column;

align-items: center;

justify-content: center;

min-height: 100vh;

background-color: #333; /\* Fallback background \*/

margin: 0;

overflow: hidden; /\* Prevent scrollbars from body \*/

}

#start-screen {

position: absolute;

top: 0;

left: 0;

width: 100%;

height: 100%;

background-size: cover;

background-position: center;

display: flex;

flex-direction: column;

align-items: center;

justify-content: center;

z-index: 1000;

cursor: pointer;

}

#start-screen h1 {

font-family: 'Press Start 2P', cursive;

font-size: 2.5rem; /\* Responsive font size \*/

color: #FFD700; /\* Gold color \*/

margin-bottom: 2rem;

text-shadow: 0 0 10px rgba(255, 215, 0, 0.8);

}

#start-button { /\* Kept for potential future use, but screen click starts game \*/

display: none;

}

#game-container {

background-size: cover;

background-position: center top; /\* Lawn typically at the top/center \*/

border: none;

box-shadow: none;

position: relative;

border-radius: 0;

display: none; /\* Initially hidden, shown by JS \*/

width: 100%;

height: 100vh; /\* Game container takes full screen height \*/

z-index: 1;

/\* Flex settings to position canvas and spacer \*/

display: flex;

flex-direction: column;

justify-content: flex-end; /\* Aligns items (canvas, spacer) to the bottom \*/

align-items: center; /\* Centers items horizontally \*/

}

canvas {

display: block;

border-radius: 0; /\* No rounded corners for the game canvas itself \*/

pointer-events: auto; /\* Allow clicks on canvas \*/

z-index: 0; /\* Canvas behind UI panel \*/

/\* background-color: rgba(0,0,0,0.1); /\* For debugging canvas bounds \*/

}

/\* Spacer div to push the canvas up by two row heights \*/

#bottom-spacer {

height: 200px; /\* 2 \* CELL\_SIZE (2 \* 100px) \*/

width: 100%; /\* Take full width \*/

flex-shrink: 0; /\* Prevent spacer from shrinking \*/

}

.ui-panel {

position: absolute; /\* UI panel remains at top of game-container \*/

top: 0;

left: 50%;

transform: translateX(-50%);

background-color: transparent; /\* Make panel background transparent \*/

padding: 0;

border-radius: 0;

box-shadow: none;

margin-bottom: 0;

display: flex;

flex-wrap: wrap; /\* Allow buttons to wrap on smaller screens \*/

gap: 10px; /\* Smaller gap for more items \*/

align-items: center;

justify-content: center; /\* Center items in the panel \*/

z-index: 20; /\* UI on top of canvas \*/

width: 100%; /\* Full width \*/

padding-top: 20px; /\* Space from top \*/

padding-bottom: 10px; /\* Space before canvas potentially starts \*/

}

.ui-panel button {

background-color: #4CAF50; /\* Green, like plants \*/

color: white;

border: 2px solid #3e8e41; /\* Darker green border \*/

padding: 8px 12px; /\* Adjusted padding \*/

text-align: center;

text-decoration: none;

display: inline-flex; /\* For aligning image and text \*/

align-items: center;

justify-content: center;

font-size: 14px; /\* Slightly smaller font \*/

font-weight: bold;

border-radius: 0.5rem; /\* Rounded corners \*/

cursor: pointer;

transition: background-color 0.3s, transform 0.1s;

min-height: 50px; /\* Min height for consistency \*/

box-shadow: 0 3px 6px rgba(0,0,0,0.2); /\* Subtle shadow \*/

}

.ui-panel button img { /\* Size of images within buttons \*/

width: 36px;

height: 36px;

margin-right: 6px;

vertical-align: middle;

}

.ui-panel button:hover {

background-color: #45a049;

transform: translateY(-1px); /\* Slight lift on hover \*/

}

.ui-panel button.selected {

background-color: #FFC107; /\* Yellow for selected \*/

color: #333;

border-color: #e0a800;

box-shadow: 0 0 8px #FFC107, 0 0 15px #FFC107; /\* Glow effect \*/

}

.ui-panel button:disabled {

background-color: #777;

border-color: #555;

cursor: not-allowed;

opacity: 0.6;

transform: none;

}

#sun-count-display, #score-display, #wave-display {

color: #ffffff; /\* White text \*/

font-size: 1.2em; /\* Adjusted size \*/

font-weight: bold;

text-shadow: 1px 1px 3px rgba(0, 0, 0, 0.8); /\* Text shadow for readability \*/

padding: 8px 12px;

background-color: rgba(0,0,0,0.5); /\* Semi-transparent black background \*/

border-radius: 0.4rem; /\* Rounded corners \*/

margin: 5px; /\* Spacing around displays \*/

}

#message-box {

position: absolute;

top: 50%;

left: 50%;

transform: translate(-50%, -50%);

background-color: rgba(0,0,0,0.88); /\* Darker, more opaque \*/

color: white;

padding: 30px 50px; /\* Adjusted padding \*/

border-radius: 12px; /\* Rounded corners \*/

font-size: 26px; /\* Base font size \*/

text-align: center;

z-index: 1000; /\* On top of everything \*/

display: none; /\* Initially hidden \*/

flex-direction: column;

align-items: center;

justify-content: center;

cursor: pointer; /\* Click to dismiss/restart \*/

box-shadow: 0 0 30px rgba(0,0,0,0.7); /\* Stronger shadow \*/

}

# 网页版《植物大战僵尸》：50 阳光起家，守住你的脑子

打开浏览器，就能立刻开启一场塔防大战。这个纯网页实现的“植物大战僵尸”微型游戏，无需安装任何插件，点击开始按钮就能直接投入战场。

进入页面后，首先看到的是启动界面，上面写着“植物大战僵尸”，旁边摆着一个“开始游戏”按钮。点击之后，正式的战斗画面才会展开。

战斗区域采用 Canvas 渲染，布局成 9 列 4 行的网格，每个格子边长 100 像素，画布总宽 900 像素、高 400 像素。房子坐落在地图最左侧，一旦僵尸冲过你的防线抵达房子，屏幕就会弹出提示框，显示“僵尸吃掉了你的脑子！”，此时点击屏幕即可重新开始游戏。

界面左上角设有信息面板，实时追踪三项核心数据：当前阳光数（初始为 150）、累计得分和当前波数。在面板下方，你可以选择要种植的植物。目前有两种可选：花费 50 阳光的向日葵，专门用来生产阳光；花费 100 阳光的豌豆射手，用来向僵尸发射豌豆。

战斗节奏由两个计时器控制。阳光大约每隔 8 秒会自然掉落一颗，为你的种植提供资源；僵尸则每隔 10 秒成波涌入，每波包含 3 只僵尸。你需要先种向日葵积攒阳光，再在网格里布置豌豆射手，利用子弹把僵尸挡在门外。

为了在手机和电脑上都能流畅运行，页面做了响应式适配：小屏幕下字号更小、按钮更紧凑，画布和间距也会自动缩放。所有的图片素材——太阳、僵尸、豌豆射手、向日葵、开始背景和战斗背景——都会预先加载，即便原始图片请求失败，也会自动切换到占位图，保证游戏不中断。

底层还维护着几组关键数据：阳光总量、分数、波次、游戏是否结束、当前选中的植物类型，以及分别存放植物、僵尸、子弹和阳光的数组。整个画面由动画帧循环不断刷新，让每一颗子弹和每一只僵尸都能动起来。

感兴趣的话，就点开页面试试看，看看你能守住多少波僵尸的进攻！

# 塔防游戏实体设计全揭秘

如果你想知道一款塔防游戏是如何在代码层面“运转”的，这段实体系统值得仔细研读。它把植物、僵尸、子弹、阳光乃至每个基础物体都抽象成了可复用的类，构建起完整的攻防逻辑。

## 万物之基：通用实体模板

所有战斗单位共享同一套底层结构。每个对象都带有屏幕坐标、宽高、显示颜色，并自动生成一串唯一标识符。基础类不仅负责将图形绘制到画布上，还能判断两个物体是否发生了重叠碰撞——这是后续攻击命中与防御触发的核心依据。

## 防御方：植物单位与血条机制

植物在通用模板之上，额外记录所在的网格行列、当前血量、上限血量、种植成本以及植物种类。一旦血量归零，植物便会从战场中移除。

值得关注的是血条显示逻辑：当植物受损但尚未死亡时，头顶会出现血条。剩余血量高于 30% 时显示绿色，低于 30% 则切换为红色，帮助玩家一眼识别哪些单位处于危险状态。

### 豌豆射手
经过尺寸优化，豌豆射手现在占据约 85% 的格子空间。它拥有 100 点生命值，种植价格为 100 阳光。每 1.8 秒扫描一次同一行、位于自身右侧的僵尸，一旦锁定目标便发射一颗子弹。渲染时优先加载专属图片资源，若图片未就绪则回退为纯色矩形绘制。

### 向日葵
向日葵同样调整了显示比例，生命值 75，成本 50 阳光。每隔 12 秒生成一颗价值 25 的阳光，新生成的阳光会带轻微随机位移，并沿设定路径向上漂浮到指定高度。

## 进攻方：僵尸单位

僵尸从场景最右侧进入，按行逐步向左推进。它的最大血量随当前波次递增，基础 100 点，每过一波增加 10 点；移动速度也会随波次提升，但最高被限制在 0.8。

当僵尸与植物相遇，并且位于植物的右侧时，便会停下脚步进入攻击状态，每 1 秒对目标造成 10 点伤害。若僵尸越过防线抵达房屋极限，游戏直接宣告结束；将其击杀则为玩家增加 10 分。僵尸同样携带血条，显示规则与植物一致。

## 攻击物与资源：子弹和阳光

子弹体积被放宽至 28×16 像素，飞行速度 7，单颗伤害 25。它沿水平方向前进，超出场景边界后自动销毁，绘制为椭圆形状。

阳光作为游戏货币，单颗价值 25，在场上停留 9 秒后消失。自然降落的阳光会随机选择一行出现，并带有下落动画效果。

## 本次视觉更新

此次代码修改的一大亮点是统一放大了显示尺寸：豌豆射手、向日葵、僵尸、子弹、阳光的占比都相应提升，使各单位在屏幕上更加清晰醒目，战斗节奏也更具视觉冲击力。

这些类彼此协作，共同组成了完整的攻防循环：种植植物拦截僵尸，利用阳光经济扩建防线，通过子弹消耗敌方血量，最终守住后方房屋。如果你正在开发类似塔防作品，这套实体架构可以作为不错的参考模板。

# 阳光、豌豆与僵尸：一款塔防小游戏的运作逻辑

你是否好奇，一款看似简单的塔防小游戏，背后究竟是如何运转的？从阳光落地到僵尸来袭，从子弹命中到植物种植，每一个细节都有自己的一套逻辑。下面我们就用大白话，拆解这款游戏的核心机制。

## 游戏主循环：时间流转的心脏

整个游戏依靠一个持续运行的动画循环驱动。只要游戏没有结束，循环就会不断刷新画面，更新所有对象的状态。一旦玩家失败或胜利，循环会立即停止，并把结局呈现在屏幕上。

循环里最关键的是“时机控制”。阳光不会固定时间出现，而是在一个波动的区间内随机掉落；僵尸也是如此，每波出现的间隔会随关卡提升而逐渐缩短，但绝不会低于设定的最小值，保证游戏既有挑战又不会过于混乱。

当某一波所有僵尸都被消灭后，游戏会自动进入下一波。新一波的僵尸数量会随着当前波数递增，同时玩家会获得一笔阳光奖励，数额随波数一起增长。

## 阳光系统：从天而降的资源

阳光是游戏里最基础的货币。它会从画面上方随机水平位置“出场”，初始位置在屏幕外，然后以一个带有随机幅度的速度向下落落。落地后，阳光会停在指定高度，不再移动。

除了自然下落，还有一种特殊的阳光会向上飘起，飘到固定位置后停下。无论哪种方式，每个阳光都有自己的存活期限，时间一到就会自动消失。玩家只需要点击它，就能立即收割并增加阳光存量，界面上的数字也会同步更新。

在视觉表现上，游戏优先使用准备好的阳光图片进行绘制；如果图片还没加载完，则会退回到用黄色和橙色圆圈手绘的替代方案，保证玩家始终能看见阳光。

## 僵尸与子弹：行与行之间的碰撞

僵尸会按行随机生成，每一波的总数由关卡决定。子弹发射后，游戏会持续检测它与所有僵尸的关系。只有当子弹和僵尸处于同一行，并且碰撞检测判定命中时，僵尸才会掉血，而这颗子弹也会随之销毁。

这种“行优先”的碰撞逻辑，让防御变得非常直观：你只需要在僵尸所在的行种植攻击植物，子弹自然会沿着正确轨迹击中目标。

## 植物种植：从预览到落地

玩家选择一种植物后，鼠标在画布上移动时，会跟随鼠标显示一个半透明的植物预览框，并且自动对齐到最近的格网单位。如果当前格子已经被其他植物占据，或者超出了可种植区域，预览会消失，也无法种植。

点击确认种植时，程序会先检查玩家的阳光是否足够支付该植物的价格。资源充足且格子空闲，植物才会真正出现在战场上。为了方便玩家判断，界面上的植物按钮会根据阳光余额自动变亮或置灰，不能负担的植物会显示“禁止点击”的样式；当前选中的植物则会被高亮标记。

## 界面更新与游戏重置

顶部的信息栏会实时显示当前阳光数量、得分以及所处波数。每当资源变化，这些数字都会立即刷新。

点击开始按钮后，游戏会执行一次完整重置：清空阳光、植物、僵尸和子弹列表，把阳光重设为150，得分和波数归零，隐藏开始界面，展示游戏主区域，并重新启动动画循环。这意味着每次开始都是一次全新的挑战，没有任何数据残留。

## 结语

从随机掉落的阳光，到按行出击的僵尸，再到格网对齐的种植系统，这个小游戏把看似简单的玩法拆解成了多个相互配合的模块。理解这些逻辑，不仅能让你更好地享受游戏，也为自己动手做一款塔防小游戏提供了清晰的思路。

# 3小时零代码做游戏，AI编程时代已来，但我更盼国产模型登顶

最近，我用人工智能做了一个植物大战僵尸小游戏。最离谱的是，从开始到结束，我一行代码都没亲手写过。

整个过程大概只用了不到三个小时。我把自己当作“需求方”，不停地给 AI 提要求，让它去修复问题、调整细节，直到让我满意为止。当然，游戏里还有不少地方可以优化——僵尸的走姿不够自然，关卡设计也比较简单，更多有趣的玩法也没来得及加。不过现在我得去吃饭了，这些留待日后慢慢完善。

这让我真切地意识到：Google 的 Gemini 2.5 Pro Preview 05-06 确实是目前最顶尖的代码模型。它让“完全不接触代码也能开发软件”成为了现实。或许未来，写程序不再需要对着键盘，只需开口说话，就能把创意变成现实——“用嘴编程”的时代，大概真的快到了。

看到这一幕，我心里五味杂陈。

一方面，我为这个时代感到激动。大模型一次又一次进化，带给我前所未有的冲击。能亲眼见证技术变革，身处其中，这种感觉非常震撼。

但另一方面，我也感到有些遗憾。此刻站在世界之巅的，为什么不是我们自己的模型？我多么希望能自豪地宣布：我们已经遥遥领先。

当然，我也认可，AI 应用层面的创新很重要。但大模型这个底层基础，才是应用繁荣的基石。大模型本身就是应用，我们不能只盯着应用场景，而忽略了对底层大模型的研发。尤其是大型科技公司，更应该担起这个责任。

我始终相信，总有一天，中国的大模型会在全球登顶，实现全方位领先。到那天，我会拉着儿子的手，指着屏幕对他说：

“看，这是我们中国人研发的大模型！”