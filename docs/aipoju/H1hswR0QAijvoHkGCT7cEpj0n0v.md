# 新鲜出炉，别被闲鱼199元忽悠了！从生图到安装，保姆级Codex换肤教程

> 来源：[https://my.feishu.cn/docx/Zw3qdcbSUosIgrxlHBWcr27ennc](https://my.feishu.cn/docx/Zw3qdcbSUosIgrxlHBWcr27ennc)

## 一、你的Codex，也可以很“哇塞”

如果你是Codex的深度用户，每天对着它的时间比对着手机还长，那么下面这个场景你一定不陌生：

打开Codex，左侧是灰白相间的侧栏，右侧是干净到有点单调的对话区，顶部是熟悉的标题栏——一切都很“官方”，一切都很“素颜”。

一开始觉得简洁专业，用久了……说实话，有点审美疲劳。尤其是看到别人晒出的Codex截图——全屏铺满的高清壁纸，配色和画面融为一体的沉浸感，侧栏、输入框、建议卡全部保留原生交互——你会忍不住问一句：我的Codex为什么不能这样？

更让人心痒的是，闲鱼上已经有人把“Codex换肤”做成了生意，标价199元一次，还真的有人下单。199块，就为了给Codex换张背景图？（现在价格已经下来了，20块以内就解决）

别急，今天这篇文章，就是来帮你省下这笔钱的。

GitHub上有一个名为 Codex Dream Skin 的开源项目

```
https://github.com/Fei-Away/Codex-Dream-Skin
```

完全免费，功能强大，能让你用任意一张图片给Codex换上一套完整的“皮肤”。截至目前，这个项目已经收获了接近11k多颗Star，社区活跃度相当高。

先上一波官方提供的概念图， 养一下眼。

![](img/749c1c3b42edf9d0050076bf77c29ebf.png)

粉系定制

![](img/fa6a0e8c41533f85e0beed2bc1e57a80.png)

财神打工版

![](img/963f0fedfb739d63abe0060a96e9c33a.png)

红白科幻

![](img/5b2d432dc028a96c3e92c986525047fd.png)

清透定制

![](img/122c5a8474be8ac4997325b60d3705b1.png)

灵感小宇宙

![](img/5d17ffb2925e15bdc95f687371f9a607.png)

紫夜限定

![](img/a8752cff6844d071fb8eb44c75541dc7.png)

青蓝虚拟歌姬

![](img/29ea0da307fbdc36785cccdfc1d05a75.png)

舞台黑金

关键的是：这套方案不修改Codex任何核心文件，不动app.asar，不改代码签名，一键可以还原，绝对安全。 你不需要懂编程，也不需要会写代码，跟着这篇文章一步步操作就行。

我找了全网， 讲的详细的， 小白上手的很少。那么我会从“如何生成一张适合做Codex背景的图”讲起，一直讲到“如何在Windows和macOS上安装和应用主题”，全程保姆级，小白也能跟得上。准备好了吗？那我们开始。

## 二、原理浅析：一句话说清它在干什么

在动手之前，先花两分钟了解一下这个东西的原理。放心，不讲复杂术语，只说人话。

Codex桌面端本质上是一个“套壳浏览器” 。它基于Electron框架构建，内部使用的就是Chromium内核——你可以把它理解为一个专门用来运行Codex网页的浏览器。

而Codex Dream Skin这个工具，做的事情非常简单：它通过本机的调试通道，往Codex的“网页”里注入了一段样式代码，就像你在浏览器里装了一个自定义样式的插件，只改变外观，不碰内核。

具体来说，有以下几个关键点：

第一，它不改任何官方文件。 这个工具不会修改Codex的安装目录，不会动app.asar，不会篡改代码签名。所有改动都是“运行时”的，也就是说，只要Codex还在运行，主题就在；一旦关掉Codex，一切恢复原样。

第二，调试端口只绑本机。 工具通过127.0.0.1这个本地回环地址与Codex通信，不对外开放，不存在被外部攻击的风险。

第三，它不碰你的数据。 注入的只是CSS样式和渲染脚本，不读取API Key、不读取对话内容、不改模型路由。

第四，一键还原。 工具提供“Restore”功能，运行之后，所有注入的样式被移除，Codex立刻回到官方原始外观。

所以，你可以放心大胆地试用——不喜欢就还原，没有任何副作用。

![](img/90d4c208fe740a4bc058cfa397fab54f.png)

## 三、动手之前，先确认三件事

在正式安装之前，请确保你已经满足以下三个前提条件。缺一个都可能安装失败。

最大的前提：全程出海🚢！！！！

### 条件一：已安装官方Codex桌面端

+   macOS用户：通过官网下载并安装Codex桌面版（或ChatGPT桌面版），并且至少启动过一次。这一步是为了让Codex在本地生成必要的配置文件夹。

![](img/1124f5bf2209b96b1ca8b79471acc017.png)

+   Windows用户：必须从Microsoft Store安装官方Codex桌面端（包名为OpenAI.Codex），不支持其他来源的版本。

![](img/0067455d67b2bb18df1fb43b68159819.png)

### 条件二：Node.js环境（仅Windows用户需要）

+   Windows用户必须安装Node.js，版本22 LTS或更新版本。安装完成后，建议重启一次电脑，确保环境变量生效。

Node 安装方式可参照官网，无脑安装即可。

```
https://nodejs.org/zh-cn
```

![](img/7631788cfd1dd90d8ef075ce20939fa5.png)

+   macOS用户无需额外安装Node.js，因为Codex自带Node运行时，安装脚本会直接调用。

注意奥， mac 的node版本 没有关系。

### 条件三：准备好一张想用的背景图

你可以选用项目内置的预设主题，也可以用自己的图片。如果用自己的图，建议满足以下规格：

+   推荐尺寸：2560×1440，16:9比例

+   支持格式：PNG、JPG、JPEG、WebP

+   文件大小：不超过16MB

+   构图建议：主体放在画面右侧三分之一位置，左侧40%保持干净、低对比，为Codex的标题和侧栏留出空间；底部中间区域保持简洁，避免影响输入框。

如果你还没有合适的图，别着急——下一节我会专门教你怎么用AI生成一张完美的Codex背景。

## 四、从生图到主题用AI生成专属背景

首先介绍一下官方的概念提示词

详细可见

```
https://github.com/Fei-Away/Codex-Dream-Skin/blob/main/docs/reference-background-prompt-guide.md
```

风格：

![](img/c38623898dc733d44c9c7d5c9b7be7ae.png)

![](img/c37ec6c8503dbd7fdca965f40d7f5775.png)

![](img/9ab00eef5ffbf94406a9a887211c6dac.png)

![](img/8660fd62ab701c589fd6ca49ed370314.png)

![](img/1d38bce854b323de210953ce3007ce86.png)

![](img/41dfb40008b6c2ef852fda47c2254e23.png)

![](img/0912101b392167a3e69b0b3e3de590d8.png)

![](img/16c85a7a97a55253909859acf3de8c23.png)

![](img/6f2e5c72498510441acc921a388783b2.png)

基本要求

![](img/0cc863f1cd14731aea125055634b3dd4.png)

这是本文最有意思的部分——自己动手“造”一张专属的Codex背景图。你不需要会画画，只需要会向AI提需求。

### 为什么要“定制”，而不是随便找张图？

因为Codex是工具软件，不是海报。随便一张好看的照片放进去，可能会让文字看不清、图标被挡住、眼睛看久了疲劳。一张合格的Codex背景图，需要满足几个“硬指标”：

1.  左侧留白：Codex的首页标题、项目列表、侧栏都在左侧，所以左侧约40%的区域必须保持干净、低对比、少细节。

1.  主体靠右：视觉焦点放在画面右侧三分之一处，这样不会被左侧控件遮挡。

1.  底部中央简洁：输入框在底部，所以底部中间不能有强光或复杂物体。

1.  适合长时间观看：不能太亮、太花、对比度太高。

### 实操：用ChatGPT生成一张完美背景

这个方法来自阿里云开发者社区的实践记录，亲测好用。

第一步：准备一张参考图

找一张你喜欢的角色或风格参考图（比如像素风小宠物、二次元角色等），上传到ChatGPT对话中。

第二步：让AI先做“构图规划”，不急着生图

输入以下Prompt（可照抄，替换你的主题名称）：

> 我想根据这张参考图，制作一张用于Codex Desktop的横版背景皮肤。请先不要生成图片，先帮我规划画面。

> 主题是“[你的主题名]”。参考图只用来确定人物的核心识别特征和风格气质。

> 这张图不是普通海报，而是软件工作界面的背景，需要满足：

1.  横版16:9构图

1.  人物和主要视觉焦点放在画面右侧三分之一

1.  左侧约40%保持安静、低对比、少细节，为Codex首页标题和控件留空间

1.  画面底部中间不要出现强光和复杂物体，避免影响输入框

1.  整体适合长时间作为编程工具背景，不能太亮、太花

1.  不要绘制Codex界面，不要画按钮、输入框和侧栏

1.  不要添加大标题、水印或大段可读文字

> 请给我3个视觉方向，等我选择后再生成图片。

第三步：选定方向，让AI生成最终图片

从AI给出的3个方向中选一个你最喜欢的，然后输入：

> 请根据我选择的[方向名]，生成一张可以直接用作Codex Desktop皮肤的纯背景图。严格遵守之前提出的所有构图限制。输出单张横版16:9纯背景图，不要添加任何UI元素、文字或水印。

如果生成的结果不太满意，可以继续调整，比如：“人物再往左移一点”、“左侧太空了加一点窗帘阴影”、“色调再暗一点”等等。把AI当设计助理，多提修改意见。

小技巧参考官方的提示词更棒。

像我这种审美差的人，直接把文件扔进去，帮我参考生成。

## 五、安装实战-Windows篇

前提：已安装Node.js 22+，Codex已从Microsoft Store安装并至少启动过一次。

第一步：下载项目（得出海，会快些）

从GitHub克隆或下载ZIP：

```
[https://github.com/Fei-A](https://github.com/Fei-Away/Codex-Dream-Skin)way/Codex-Dream-Skin
```

也可以从我这下载安装包

![](img/61aa44170fcc40375dbc95f5b77bada3.png)

[open-code-review-main.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZtYkbGGeVo6gaKxH8TVcSrVCngd)

解压到你的目标文件夹，注意记住这个文件夹的位置，一会有用。

![](img/38efcee2243abfa987cb77eb9930cb73.png)

比如我的是：**F:\utils\codex**

第二步：以管理员身份打开PowerShell

![](img/cff7ad340bd0c40c392622fd55eed614.png)

进入当前目录，先运行：

```
powershell -ExecutionPolicy Bypass -File F:\utils\codex\Codex-Dream-Skin-main\windows\scripts\install-dream-skin.ps1
```

第三步：启动主题引擎

继续执行

```
powershell -ExecutionPolicy Bypass -File F:\utils\codex\Codex-Dream-Skin-main\windows\scripts\start-dream-skin.ps1
```

后续使用：安装完成后，桌

安装后，桌面上有几个命令窗口

![](img/7d70f4b17e589b87e221efe62aaf017c.png)

这几个窗口的作用：

> “启动系统托盘”、“启动Codex Dream Skin”、“还原官方外观”，双击即可使用。

看看默认的效果：

![](img/4e0592767b8380838b148beafd767b4b.png)

启动后，系统托盘会出现一个图标，右键点击即可切换预设主题、导入自己的背景图、或一键还原。

![](img/9f02d3185d9b838d930e461186741ff1.png)

注意这里的托盘有点意思，我卡在这里1个多小时。 为什么呢？

家里的电脑，右击报错：

![](img/17c34eb81b656b2cdfa8e9f7fb330d91.png)

为什么报错，没研究，直接换了笔记本。

让我们换个背景图片试试：

## 六、安装实战-macOS篇

macOS用户无需安装Node.js，过程相对更流畅。

### 第一步：下载项目

[从GitHub克隆或下载ZIP：https://](https://github.com/Fei-Away/Codex-Dream-Skin)github.com/Fei-Away/Codex-Dream-Skin

也可以直接下载上面提供的zip包。

### 第二步：运行安装脚本

解压到目录，打开终端，进入项目目录，

![](img/1be1664d1cb063870cf7ff578c65a7e0.png)

运行：

```
cd macos
./scripts/install-dream-skin-macos.sh --no-launch
```

![](img/733e9fba489bc87d27de3b7106f9bf2d.png)

--no-launch参数表示安装完成后不立刻启动Codex，先安装好再说。

安装脚本会把引擎放到~/.codex/codex-dream-skin-studio，壁纸和日志存在~/Library/Application Support/CodexDreamSkinStudio，不碰Codex本体。

安装后。桌面上， 同样会出现4个快捷方式

![](img/93add0895510665b3a95558da23a2293.png)

### 第三步：安装切换菜单

这是一个坑，按照官方的解释，这块顶部右上角应该有一个切换图标，我没有。

![](img/abb15bba1f0c4fccf7814089e15aa0d6.png)

在哪切换？我是谁？我在哪里？

于是又卡了半个小时，最后，去翻了下说明文档。 果断找到了

![](img/9cc19449b33aa5372a0dbba28a67accf.png)

是需要执行安装菜单栏的命令才可以。ok ,那就继续

先进文件夹里的引擎

```
cd /Users/wuxiaowei/.codex/codex-dream-skin-studio
```

在执行安装命令

```
bash &quot;Install Menu Bar.command&quot;
```

这块比较慢，也可能是我的tz有问题

![](img/b5ff5990a6bebb43088a1b225323b7d3.png)

看到底部出现这个是代表成功的，或者在桌面上也可以直接找到。

![](img/6f2ba2feecabff61c7ceedb65df4b8d3.png)

启动后，在右上角就会出现图标：

![](img/88a44c9c433a222231c5a11f3b6603fa.png)

### 第四步：启动主题引擎

双击这个启动主题引擎

![](img/e99566a41d07aec2f229eadc60d9265f.png)

稍等片刻，就会出现了默认的主题

![](img/045868e13b8bbb795729fa63611c79a8.png)

### 第四步：切换预设主题或导入自己的图

+   切换预设：点击菜单栏🎨图标 → “已保存主题” → 选择任意预设。

![](img/14cc4d078f9c94eee289b89c1da894bb.png)

切换一下哥特科幻效果

![](img/9e5ba652f5471c6a3cc177f8f998deff.png)

咋样，酷不酷

+   用自己的图：点击“Import Background”，选择一张本地图片，主题引擎会自动分析图片亮度和主色调，推导出配套的UI配色方案。

![](img/416944387b65a32a31f66de02067c4ac.png)

祭出我的丧尸-布兰德（丑死了）

![](img/89cef29daeb36f2c00dc216eeda92e1a.png)

### 还原官方外观

如果不想用了，双击Restore Codex Dream Skin.command，或运行：

![](img/7df5d981e2ec82db731e0201f5532391.png)

还原是完整的，不会有任何残留。

## 七、常见问题与排障

### Q1：应用主题后，Codex没有变化？

原因：大多数情况是因为Codex没有被正确重启。主题注入需要Codex以调试模式启动。

解决方法：

+   完全退出Codex（Command+Q或右键退出），再双击启动脚本重新打开。

+   Windows用户检查系统托盘图标是否出现，如果没出现，可能是Node.js未正确安装或PowerShell执行策略被阻止。

### Q2：我导入了图片，但颜色看起来很怪？

原因：图片的色调、亮度或构图不符合Codex界面的适配逻辑。

解决方法：

+   检查图片规格：建议2560×1440，16:9比例。

+   检查构图：主体是否在右侧？左侧是否太杂乱？底部中间是否有强光？如果不满足，建议重新生成或裁剪。

+   工具会自动分析图片亮度并生成配色方案，如果不满意，可以手动调整主题配置文件。

### Q3：如何彻底恢复官方外观？

解决方法：

+   macOS：双击Restore Codex Dream Skin.command。

+   Windows：在系统托盘右键点击“还原官方外观”，或运行restore-dream-skin.ps1脚本。

+   也可以直接关闭Codex再重新打开（不启动主题引擎），Codex会自动回到官方外观。

### Q4：杀毒软件报错或拦截？

原因：部分杀毒软件对PowerShell脚本和本地CDP注入行为比较敏感。

解决方法：

+   这是误报，项目本身是安全的。

+   可以暂时将Codex Dream Skin的目录加入杀毒软件白名单。

+   如果不想折腾，推荐使用方案A的EXE工具，它已经是编译好的独立程序，被误报的概率更低。

### Q5：Codex官方更新后，主题失效了？

原因：Codex大版本更新可能改变内部页面结构，导致注入的样式找不到对应的元素。

解决方法：

+   去GitHub项目主页拉取最新版本，重新运行安装脚本。

+   项目作者通常会很快适配新版Codex，关注项目Release即可。

## 八、你的Codex，由你定义

到这里，你已经掌握了从“生图”到“安装”的完整Codex换肤流程。回顾一下，我们做了几件事：

1.  了解原理：知道了这只是给Codex加了一层“主题皮肤”，不碰核心文件，绝对安全。

1.  生成背景：用AI生成了一张符合Codex界面规范的高颜值背景图。

1.  安装应用：在Windows或macOS上完成了工具的安装和主题切换。

1.  掌握排障：知道遇到问题该怎么解决，也知道怎么一键还原。

整个过程，零成本、零风险、高颜值。闲鱼上199元的服务，你自己花半小时就能搞定，而且效果更好——因为图是你自己生成的，独一无二。

最后，送你一句话，也是这个开源项目的Slogan：

> 一张图，一种心情。写代码，也要有氛围感。

快去试试吧！如果你换上了好看的主题，欢迎在评论区晒图交流～