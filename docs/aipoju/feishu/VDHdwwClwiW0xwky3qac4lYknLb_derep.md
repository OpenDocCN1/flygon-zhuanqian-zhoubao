# Codex 接上“无限画布”，AI 改图告别翻翻找找

> 来源：[https://rvfdqgohv5q.feishu.cn/docx/QHCudVLmSoPWEZxpMS9cQg55ndg](https://rvfdqgohv5q.feishu.cn/docx/QHCudVLmSoPWEZxpMS9cQg55ndg)

各位好，我是林月半子，正在上手 Codex。用 AI 出图现在挺普遍，我也封装了个生图 Skill，在 Codex 里一句话就能生成一张封面图。

不过实际用起来，你可能碰到过这类困境：AI 出的图通常需要反复调整。v1 改排版，v2 换穿搭，v3 调配饰……等到第五版，翻回聊天记录，早就分不清哪张图对应哪句指令了。

![](img/4f039674ed12f48fce44a517f9e317c2.png)

更让人抓狂的是，某个稿子可能要经过多轮对话才定下来，中间的决策链条被压在线性对话里，根本无法回溯。你心里只记得“那个版本不错”，却找不回来。

端午节那天，我在 X 上刷到钟二信（@zhongerxin）发的一段 Codex 联合无限画布的演示视频：在画布上直接打标、直接改图，全程一气呵成。

看完之后我第一反应：这不正是我一直想要的东西吗？

接着我把这个想法告诉 AI，让它帮我把这个思路复现了一遍。现在基本告别了“在聊天记录里翻版本”的苦恼。

下面先看我复刻完成后实际运行的效果：

![](img/165cf13346a6d3c559665e7f98ebf572.png)

[无限画布.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/TQBkbrSx0oZD0wxXjCIctazrnce)

## Prompt Canvas：我的画布方案

我开发的这个工具叫 Prompt Canvas，以 Codex 插件形式在本地运行，安装后能在插件目录的 Personal 标签页找到。

![](img/5482b394bf194c111c92c9ec1712d9ed.png)

画布所有数据都存本地（SQLite 加文件系统），隐私无需担心。

这个工具的核心分成三层：

**第一层：版本追踪。**

每张生成的图都会标上版本号——v1、v2、v3，直接在画布上并排摆开。从初稿到终稿的演进一目了然，不用在文件夹里翻找。

![](img/f0d13ae1242eedcc98bd758e1d920505.png)

**第二层：本地落盘。**

所有内容——画布状态、图片版本、批注记录——都用 SQLite 写进本地磁盘。关掉 Codex 再打开，之前的工作还在。它不是那种浏览器刷新一下就消失的临时小玩意儿。

**第三层：批注流程。**

这是灵魂部分。画布顶部有一排按钮：「批注」「备注」「复制批注指令」「提交给 Codex」。你在图上画圈、加文字，点一下「提交给 Codex」，系统就会把批注转成一条结构化指令，直接发给 Codex 执行。

![](img/4d5477b5c55b3a2d8d6c67c4377e08c2.png)

> 为什么要把“批注转成指令”？因为传统做法是甩张截图给 AI，让 AI 先去做图像识别——“哦，用户在右下角圈了个圈，圈住的是衣服”——这一步识别本身就不可靠。可要是你直接告诉它“位置：右下角，覆盖面积 6.4%，指令：换成更时尚的红色衣服”，它就不用猜了。输入精准，输出才精准。

下面来走一遍完整流程：

### 第一步：启动插件，打开画布

首先在 Codex 中选中 Prompt Canvas 插件，下令“打开一个新画布”。Codex 会自动启动本地画布服务，并在浏览器中展开画布界面。

![](img/00c10069340f9da940194ddafe315dbe.png)

接下来的操作和平时用 Codex 作图差不多。告诉它要什么样的封面图、确定尺寸，插件会在画布上自动创建一个 21:9 的 AI Image Holder，随后开始生图。

值得说明的是，我没订阅 GPT，所以 Codex 里用不了 GPT Image。生图靠的是我之前自己写的 Skill：linyuebanzi-image-gen，底层调用外部 API。

这也是我需要画布来管理流程的原因。钟二信用 Cowart 时，生图能力直接走 GPT Image 2，订阅用户基本能随便用。而我这边只能靠自己的 Skill 来串联，画布就变成了把“生图 Skill、批注和版本管理”粘合在一起的胶水层。

生成完成后，v1 就会显示在画布上。

![](img/8d9446eff029a34d0913897ae0c5af5f.png)

### 第二步：迭代修改，两套方法

v1 出来后，该怎么改？我准备了两套方法，一快一精，适合不同场景。

#### 方法一：截图甩给 Codex（最快）

最简单直接的做法。

直接点击画布右上角的截图按钮，把当前画面截下来甩给 Codex，再用自然语言说明要改哪里，甚至连话都不用多说，直接扔图过去。

适合改动需求比较明确的场景。比如你生了一张时尚穿搭图，想把蓝色毛衣换个颜色、把短裙改成长裙。直接截图丢给 Codex，用自然语言说“换毛衣颜色”、“把短裙加长”，Codex 看截图就能懂，直接出 v2。

![](img/e1b7852542b0812c7a5a9cc07bc39c6d.png)

[截图批注.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AfcGbTgU5oTIEbxI0y4cLm0qnwD)

#### 方法二：批注后提交给 Codex（最精确）

这是核心玩法，也是整个工具最有意思的设计。

![](img/bdab5a6f5a24020d156e2c9176137355.png)

[修改拉面.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VFs1bO9WZoYoebxSn7PcPXI8ncc)

操作很简单：点击「批注」按钮进入批注模式，在图上画箭头、圈范围、写文字。比如 AI 生了一张拉面图，你觉得配料不够丰富，直接在碗上方画个箭头，写上“再加几片牛肉”。标完之后，点击画布上方的「提交给 Codex」按钮，系统会把你画的批注整理成一份修改说明书，存到项目目录的 canvas/pages/<canvas>/_pending/ 文件夹内。

接着你需要在 Codex 对话框里说一句“我已提交变更”。Codex 收到后，会通过 MCP 工具 prompt_canvas_get_pending_submits 到 _pending/ 文件夹读取这份说明书。

![](img/56814bd85a4299b7d66214affd5ef0b1.png)

但背后发生的事情挺值得聊聊的。

这其实是一种“基于本地文件驱动的异步协作设计”，三个角色各司其职：

![](img/b9586a4f229eea065ff2363cdf093b9b.png)

##### 1、用户在画布上操作了什么？

你在画布上画批注（箭头、画笔圈、文字），本质上是在图片上留下带空间位置的修改指令。

比如：

+   在碗上方画个箭头，写“再加几片牛肉”

+   在汤面区域画个圈，写“汤色再浓一些”

这些批注会被 buildSubmitPayload() 函数收集，转成结构化数据：

```
{
  &quot;canvas_id&quot;: &quot;...&quot;,
  &quot;target&quot;: {
    &quot;shape_id&quot;: &quot;ai_xxx&quot;,
    &quot;version&quot;: &quot;v1&quot;,
    &quot;image_url&quot;: &quot;/page-assets/xxx/ramen-v1.png&quot;,
    &quot;prompt&quot;: &quot;...&quot;
  },
  &quot;annotations&quot;: [
    { &quot;kind&quot;: &quot;draw&quot;, &quot;region&quot;: &quot;上方&quot;, &quot;text&quot;: &quot;再加几片牛肉&quot; },
    { &quot;kind&quot;: &quot;arrow&quot;, &quot;region&quot;: &quot;中部&quot;, &quot;text&quot;: &quot;汤色再浓一点&quot; }
  ],
  &quot;next_version&quot;: &quot;v2&quot;,
  &quot;md&quot;: &quot;...人类可读的 markdown...&quot;
}
```

看这个 JSON 结构，你画的每一笔批注都变成了 annotations 数组中的一条记录。类型（画笔圈/箭头/文字）、在图片上的区域、修改意见，全部结构化。

最关键的是 md 字段——一段用 markdown 写好的、包含空间位置信息的修改说明书。

##### 2、点击“提交给 Codex”后会发生什么？

前端会做三件事：

###### 1）生成 markdown 修改说明书。 把批注整理成如下文本：

```
目标版本：v1 (ramen-v2)
目标图：/page-assets/xxx/ramen-v1.png
目标尺寸：1680×720

视觉批注 (2)：
1. [箭头] 位于 上方：&quot;再加几片牛肉&quot; 
2. [画笔圈] 覆盖约 5.2% 区域，位于 中部：&quot;汤色再浓一点&quot;
...

请生成 v2:
- 基于 v1
- 保持 v1 的构图与尺寸 (1680×720)
- 调用 linyuebanzi-image-gen，生成后 fill_ai_image_holder 到本画布
```

###### 2）复制到剪贴板。

兜底方案——即使 Codex 轮询没来得及，你也能直接把内容粘贴给 Codex。

###### 3）调用 /api/submit 写入 pending 文件。

本地服务收到请求后，会把修改说明书存成带时间戳的 .md 和 .json 两个文件，放到项目目录的 _pending/ 文件夹里。.md 文件供 Codex 查看（人类也能读），.json 文件供后续自动化流程使用。

**这一步**等同于把用户的“修改请求”投递到一个本地邮箱里。实际的文件结构如下：

```
_pending/
├── _done/                              ← 已处理的归档
│   ├── submit-20260622T071330.json
│   └── submit-20260622T071330.md
├── submit-20260622T075222.json         ← 待处理（结构化数据）
└── submit-20260622T075222.md           ← 待处理（人类可读说明书）
```

_done/ 目录里的是 Codex 已处理完的，外面的是还在排队等候处理的。一眼就能分辨出哪些已处理、哪些未处理。

##### 3、Codex 如何得知有新任务？

Codex 不会被动接收通知，而是通过 MCP 暴露的 prompt_canvas_get_pending_submits 工具主动轮询。拿到 pending 列表后，读取 markdown 内容，理解你想改什么，接着：

1.  生成 v2 图片

1.  调用 prompt_canvas_fill_ai_image_holder 把新图放到画布上

1.  调用 prompt_canvas_mark_submit_done 把这个 pending 请求标记为已处理

处理完的文件会从 _pending/ 移到 _pending/_done/，避免重复执行。

## 设计初衷

> 核心是**异步解耦**。你提交修改请求时，Codex 不一定在线、不一定在监听。把请求写成文件，相当于一个本地消息队列。每个提交都带时间戳文件，提交时间、改动内容、Codex 是否处理，全部可回溯。即便 Codex 轮询没来得及，markdown 也已复制到剪贴板，用户可直接粘贴给 Codex，双重保险。

这个 pending 提交机制是 Prompt Canvas 独有的设计。相比之下，Cowart 的交互方式是直接甩截图让 Codex 生图——更直观，但批注信息是视觉的、模糊的。而 Prompt Canvas 把批注整理成结构化的 markdown + json，存到本地文件系统，Codex 通过 MCP 工具读取处理。一个走的是“甩截图让 AI 看”，一个走的是“结构化指令让 AI 读”。

一句话总结：“提交给 Codex”等于把画布上的批注转换成一份带空间位置的 markdown 修改说明书，存到本地的 _pending/ 文件夹，Codex 通过 MCP 工具轮询这个文件夹，拿到需求后生成新图并回填到画布。

![](img/88e4235483f71f110805dc7d9d633f29.png)

两种方式不冲突，一次迭代中你可以混合使用——先截图让 Codex 看看整体感觉，再用批注精确标注细节。

## 已开源，你可以直接使用

我已将 Prompt Canvas 开源：github.com/lqshow/prompt-canvas

顺便提一句，给我灵感的钟二信也把他的项目 Cowart 开源了。两个项目思路不同：Cowart 更偏向通用创意画布，类似 Figma-lite；我的更偏向生产管线，核心在于版本管理和结构化批注指令。如果你订阅了 GPT，想要一个自由发挥的画布，可以试试 Cowart；如果你像我一样需要一条高效的图片迭代流水线，试试 Prompt Canvas。

下面说说怎么装。

### 1、添加市场源

在终端中运行：

```
codex plugin marketplace add lqshow/prompt-canvas
```

### 2、安装生图 Skill（依赖项）

Prompt Canvas 的生图功能依赖我的 linyuebanzi-image-gen Skill，需要一并安装：

```
npx skills add lqshow/linyuebanzi-skills -g
```

### 3、安装并启用插件

打开 Codex，点左侧「插件」面板，在市场选择器里切换到 Personal，找到 Prompt Canvas，点击「安装插件」。

![](img/47604d72a6a6a89be7590432848dbc4f.png)

### 4、打开画布开始使用

装好后，在 Codex 里选择这个插件，直接说“打开一个新画布”，Codex 会自动检查环境、启动画布服务、注册 MCP，一切就绪后画布就会在浏览器中打开。

![](img/4de7c15cb18d38b77024e27e4b510b4a.png)

接下来就是前面说的那套流程。告诉 Codex 你想要什么图，插件自动生成 v1，接着批注、提交、迭代。

## 结尾

感谢钟二信。

说实话，画布这个东西并不难，开源的无限画布方案一搜一大把，技术门槛并不高。但“Codex + 画布”这个组合，我之前确实没往这个方向想。看到 Cowart 的那一刻，我才意识到这条路是走得通的。

技术并不难，难的是思路要打开。

很多时候，你不是缺能力，而是缺那个“哦，原来还能这么玩”的瞬间。钟二信的 Cowart 给了我这个瞬间，所以这篇文章也算是回馈，把我在这个方向上多走的几步分享出来。

---

如果觉得有用，随手点个「赞」和「在看」，转发给需要的朋友～ 想第一时间收到推送，记得给我个星标⭐