# 3小时上手！零编程基础，用ChatGPT做GPTs导航站（入门篇）

嗨，我是XXX。最近我利用AI工具搭了一个GPTs导航网站，并承诺会出一套连载教程。本篇是系列的第一部分，我将一步步带领大家完成一个静态页面的制作。

这里说的静态页面，指的是内容直接写死在代码里，跟做完的PPT差不多，显示的内容不会自动变化。但这只是起点，不是终点。

等静态页面搭好之后，我会继续讲如何让内容变成动态的，以及怎样部署上线，让大家拥有自己的网站。最终目标，是帮助大家做出跟我这个top-gpts.com差不多的简易动态站点。

完全不用担心技术门槛高、很难。给大家吃颗定心丸：我本身是前端零基础，靠着AI辅助，也就用了几个小时就完成了。

本期内容几乎不用懂编程，只需要复制粘贴即可。唯一的前提是，你需要一个ChatGPT Plus账号，以便使用GPT-4的图像识别功能。暂时没有账号的朋友，也可以先跟着学，等GPT-4未来免费时再立即动手。New Bing理论上也行，只是我个人还没实际测试过。

废话不多说，直接进入教程。

先看成品效果，这也是我们本期要达到的目标，也就是我那个top-gpts.com首页的样子。

![](img/3fb177610829288a453779a44cb54dc4.png)

# 一、设定ChatGPT角色

这一步必须使用ChatGPT Plus，因为要调用GPT-4的图片识别能力。虽然GPT-3.5也能帮忙写HTML代码，但生成的页面效果通常比较普通，对零基础用户来说不太友好，很难快速做出像样的网页。

下面是提示词，内容很简单。里面用到了Tailwind CSS。Tailwind CSS是什么？可以把它理解为网页的“美妆师”，负责给页面加样式，让视觉效果更出色。特别要求AI使用Tailwind CSS来构建页面，生成出来的结果会更好看。

```
你是专业的前端开发专家，你的任务是帮我写HTML代码
1、根据我提供的图片生成回应的html代码
2、HTML代码中请提供详细的注释
3、HTML代码各组件边界清晰，注释中给出每个组件的名称
4、使用tailwind css 2.2.19版本
5、请输出网页截图中每个组件的名称
接下来我将提供你一张网页的截图，请根据网页的截图，认真思考，一步一步将HTML代码写出来
```

我用刚才的提示词配置了一个GPTs，地址是https://chat.openai.com/g/g-pSCctCcNT-img2html。不知何故，同样的指令，用GPTs出来的效果似乎更好一点。

现在开始动手做网页。有些朋友习惯直接把整张网页截图扔给AI，希望一次性搞定。

比如直接上传一张网页截图，让它输出对应代码，如下图所示：

![](img/411fa8ed2f0fedb5ddff6a178e8011c0.png)

这种方法虽然也能生成网页，但我敢打赌，你肯定不会满意。AI并非万能，细节太多很容易失控。直接根据这张图生成的网页长这样：

![](img/d2fa3b039d7bb3fd53f1796f9009ec1d.png)

虽然跟原页面有六七分相似，但丢失了很多细节，比如搜索框不够美观，卡片里缺少按钮等等。那要怎么做得更好？

# 二、像搭积木一样拼网页

我们参照top-gpts.com首页的布局，聊聊如何像拼积木一样把网页搭出来。

## 2.1 生成导航栏

首先制作导航栏，我们先把导航栏部分截下来，当成一个“积木”模块。

![](img/b62d50fadb5b8614cebfb6a6196fb255.png)

把截图发给AI，它会返回对应的代码和讲解。

![](img/7d5aba16dc3ef906cc725259ebeda5a3.png)
![](img/9772f6c0f959b1044c92a3e7465f8d5a.png)

拿到代码之后，复制到记事本里，文件命名为"index.html"。

![](img/105526b5228812300f7d26f56b94f717.png)

接着点击index.html，用浏览器打开，就能看到效果。目前生成的页面长这样：

![](img/e480d0288445f6f64f91d14f1c0abbf5.png)

## 2.2 按钮不见了，怎么办？

不过效果看起来有点怪，颜色不对，导航栏里的“Home”和“Contact me”不见了？我们简单查看代码，不懂代码没关系，看中文注释和对应的文字内容就行。

![](img/634b64e0e11d152dfdfd97ceb92eb5fa.png)

看起来内容都在，但就是不显示？我们可以把代码和页面效果一起截图，发给AI，看看它能不能帮我们分析原因。

![](img/f4f70c17e74d04aac555e862f5ce52ee.png)

AI给出了可能的原因，并提供了更新后的代码。接下来，我们更新相应模块，再次查看效果。

![](img/ed46a50f8328a3916bebe74f956af85b.png)

因为我们提供的是整个导航栏，所以只需要替换导航栏那部分代码即可，如下图所示。看不懂代码的话，就看中文注释。

![](img/bbe4abd9725c1af755023d4154a8e8dd.png)

一起来看看最新的效果：

![](img/3f44e7714f3d044e1a159fb6f9202b8c.png)

## 2.3 新问题，按钮又不见了

这时发现“Submit a project”按钮又不见了？不用担心，我们再调整一次。

不过这次不要把整个组件全部发给AI。我们缩小范围，直接根据文本<Submit a project>定位到对应代码，把相关代码复制给AI，然后提出问题。

![](img/6f9b2c343832a6c30c0754f111945335.png)

AI已经判断出原因，还是颜色问题。那就好办了，我们让“Submit a project”的样式跟“Home”、“About”保持一致。再让AI改一次，最终效果如下：

![](img/0429017710590ee00cd56bf2f34249e4.png)

## 2.4 调整按钮位置

现在所有元素都齐了，只是位置不太对。我们需要再调整一下位置。

![](img/741d2f8a8d13dbaba560723f5d25cc3a.png)

在此，大家要注意：我开了一个新的对话窗口。因为如果之前的描述有误，后续的微调可能会受到之前错误指令的影响。最简单的做法就是重新开启一个会话。

在新的会话里，我提交了一张截图，标明要修改的位置，并提出要求“把中间红框内的按钮移到左侧”，同时把完整的代码发给了AI。

最后，我们来看看调整后的效果：

![](img/e0185fd035893df6c6e600af02e76799.png)

## 2.5 调整导航栏颜色、样式和字体

接下来看细节。所有按钮位置都对了之后，我们再调整样式，让整体更好看。

首先调整导航栏颜色，让它跟top-gpts.com保持一致。

![](img/bbfe8582b253567f070341dbf7a70ab5.png)

再看看效果：

![](img/9498ccc7ed70d442e5fd8eba830ac7f2.png)

好了，后续的调整思路差不多，就是发现哪里不舒服就改哪里。比如字体颜色、鼠标悬停在按钮上的动画、导航栏两边的间距等等。

**导航栏字体颜色设置为白色**

![](img/7a32feaa16cf83213697c5d3c4579de7.png)
![](img/7db2aeb2be0c33586cfddfdd2da5818d.png)

## 2.6 调整导航栏边距

目前的导航栏还不够美观，为了更直观地展示，我把导航栏周围的一些内容也截下来了。

![](img/28c69471c121723f6e9d125fcf73f1a2.png)

这个导航栏跟浏览器顶部完全连在一起，没有层次感，不好看。我们把导航栏往下挪一挪。只需要把导航栏代码发给AI，让它帮忙修改。

![](img/df10a9689c20e402bc4592c90e3e1741.png)

然后，我们再看看效果如何。

![](img/a06df0448175cfdcb00a9dbb520a308d.png)

这时可以看到，导航栏往下移动了一点。不过现在导航栏太宽了，我们也需要调整。

调整宽度有个提示词技巧，借此机会给大家演示一下。

在这里，我的提示词如下：

```
&lt;nav class=&quot;custom-navbar-bg mx-auto px-4 py-3 shadow-lg rounded-lg mt-4&quot;&gt;
    &lt;!-- mt-4类用于增加顶部外边距，使导航栏向下移动 --&gt;
    &lt;div class=&quot;max-w-7xl mx-auto flex justify-between items-center&quot;&gt;
      &lt;!-- 左侧部分，包括Logo和导航链接 --&gt;
      &lt;div class=&quot;flex items-center&quot;&gt;
        &lt;!-- Logo部分 --&gt;
        &lt;div class=&quot;font-bold text-xl mr-6&quot;&gt;
          Top GPTs
        &lt;/div&gt;
        &lt;!-- 导航链接部分 --&gt;
        &lt;div class=&quot;flex space-x-4&quot;&gt;
          &lt;a href=&quot;#&quot; class=&quot;nav-link px-3 py-2 rounded-md text-sm font-medium&quot;&gt;Home&lt;/a&gt;
          &lt;a href=&quot;#&quot; class=&quot;nav-link px-3 py-2 rounded-md text-sm font-medium&quot;&gt;About&lt;/a&gt;
          &lt;a href=&quot;#&quot; class=&quot;nav-link px-3 py-2 rounded-md text-sm font-medium&quot;&gt;Contact&lt;/a&gt;
        &lt;/div&gt;
      &lt;/div&gt;
      &lt;!-- 右侧部分，提交按钮 --&gt;
      &lt;div class=&quot;ml-auto&quot;&gt;
        &lt;a href=&quot;#&quot; class=&quot;nav-button px-4 py-2 rounded-md text-sm font-medium&quot;&gt;Submit a project&lt;/a&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/nav&gt;
  
  我要减小整个导航栏的宽度，包括有颜色的部份，我该如何做？
```

AI给出了如下回答：

![](img/2491e4025a36f0679258a4f6ea0ecded.png)

其实，这个答案达不到我们的要求，不信的话大家可以试试。这时候，我们反问一下AI。

![](img/f2982d0891b2b6f28bd2c8cc2f83ff58.png)

我们用疑问句“你确定吗？”来反问它，这时候，AI给出了新的答案。这个新答案能满足我们的需求。我们把上面的代码替换掉"index.html"，就能看到效果了。

![](img/b98e267ef49b285747ddb519bf965632.png)

## 3、完善其他组件

导航栏已经搞定，接下来我们处理下面这部分内容。

![](img/ce55e55f82a7829b150366964e855c54.png)

操作都差不多：把红框里的截图、当前index.html中的代码、以及提示词一起提交给AI，类似下面这样：

```
&lt;截图&gt;
&lt;html&gt;
&lt;/html&gt;
请在我发送的代码中添加图片中的组件
```

然后AI就会生成相应的代码，我们来看看效果：

![](img/2742970b576142884dd18c2e1540253c.png)

好了，还剩下最后一个组件。

![](img/291c461b635e5ff58edc8e89dd0369aa.png)

来，把红框里的图片、当前代码、提示词直接发给AI。

![](img/6a028abddbffb6230507169a0484f1a6.png)

最后，我们看看效果：

![](img/d3c24dc9ec87947d0d82fe8c0f4ec99a.png)

好了，本期内容到此结束。我们生成的网页和目标网页在整体轮廓上已经比较接近，但细节上还有不少不足，比如分类列表没对齐、搜索框最右侧缺少小logo、卡片丑得一塌糊涂。

![](img/d43c3fc88916996026e912aca493610f.png)

不过教程还没结束。上面的步骤，我也就花了不到10分钟就完成。下一节，我会讲怎么微调，让网页看起来更好看。
