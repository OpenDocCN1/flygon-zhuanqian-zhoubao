# Claude Code + n8n：构建像素风小红书自动采集系统

大家好，我是志辉。过去十年深耕大数据架构，如今专注AI编程领域。希望能与更多创作者一起探索可能性，共同激发灵感，打开未来的无限空间。

最近我在深入研究Claude Code，无论主业还是副业，都已经离不开它。虽然过程中也踩过不少坑，产出过一些不尽如人意的尝试，但也有不少项目成功跑通。我一直在积极摸索AI编程的最佳实践路径。

智能体非常火爆，我曾经搭建过一个推特数据采集并自动写文章的流程，整个过程极其痛苦。于是我萌生一个想法：能否把Claude Code和n8n结合起来？

果不其然，我尝试让Claude Code来编写n8n工作流。

结果让我惊喜：生成的工作流非常精准，甚至比我手动配置的还要好。

于是有了这篇分享。我坚信，Claude Code与n8n的协作，将释放出更强大的潜力。

# 先睹为快

先来段视频，直观感受这款产品的魅力。

如果你想精准对标小红书博主、实现自动发布、实时追踪博主动态，这套方案将为你打开无限想象空间。

> 更多应用场景也能通过此流程落地，灵活高效，随心所欲。

![](img/740bd5ffb232c757019700ea771cc4a6.png)

[8月20日-小红书.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CLlmbmFczoOL7sxJ4pzcDzoYn5c)

> 目前该流程已能实现哪些能力？

> 1、抓取目标小红书博主的全部笔记及账号画像，为后续多种场景预留数据接口。

> 2、借助n8n智能体工作流自动生成博主分析报告，并将采集数据写入数据库。

> 3、对小红书数据进行重构，支持多样化展示方式，还能模仿原创撰写笔记并配套生成插图。

# 整体架构

![](img/54814cb2b922ce05e4b9aea3d614dc4e.png)

整体可拆分为三个核心环节：

**第一块：小红书浏览器插件**。这是一款基于浏览器的数据抓取插件，可自动采集博主的个人基础信息（昵称、IP归属地、关注数、点赞/收藏数等），以及每条笔记的标题、正文、喜欢数、收藏数和评论内容。

**第二块：n8n智能体工作流**。自动接收插件采集的原始数据，完成清洗处理后分类存入不同数据库表，同时调用AI接口生成博主专属分析报告。

**第三块：像素番薯系统（前端应用）**。读取后端数据，支持多种展现形式，此处采用了像素艺术风格。系统还能基于数据生成笔记内容，并内置AI绘图功能。

接下来，我将逐一拆解这三部分的具体实现方式。

# 基础概念普及

> 在深入细节前，先对三个关键名词做简要说明。如果你已经熟悉，可直接跳到下一环节；如果不太了解，建议先阅读本节。

## Claude Code

这个想必不需多介绍，当前AI编程领域的顶级玩家，S级水平，至今我还没见过能出其右的。

Claude Code已成为我工作和生活中不可或缺的编程助手。一方面，它的终端操作极其灵活，可在任何场景使用；另一方面，它能很好地嵌入我已有的多语言、多IDE工作流中。

此外，其工具调用效率极高，即使修改大型项目也游刃有余。

凭借Claude模型强大的文字生成能力，我还用它协助撰写文章、工作总结和报告。

一句话总结：有了Claude Code，工具在手，天下我有。

## n8n

熟悉智能体的朋友都知道扣子平台，以及Dify这类可开源自建的工作流智能体。

那n8n的定位在哪里？在我看来：自由度更高，海外组件对接非常顺滑。

比如我之前做过自动抓取X平台数据，再根据我的写作风格自动推送热点文章的流程。

![](img/d97331929611bc2e73718909bcb461b5.png)

结合Claude Code使用后，上手门槛大幅降低。

依托Claude Code的强大能力，完成n8n工作流的构建变得轻而易举。

## 网页数据抓取

这是老生常谈的话题。

这里涉及一些敏感边界，大家务必严格遵守目标网站的robots.txt协议。

简单来说，爬虫就是抓取网页中可见的元素——无论是浏览器源码里的HTML，还是后端接口返回的数据。

实现方式多样：可用RPA技术，也可用专业爬虫工具；更进阶的方式是使用XPath表达式或CSS选择器定位元素。

我最终选择了XPath表达式，原因很简单：浏览器可直接展示元素结构，我能快速精准定位。

```
//div[@class=&quot;user-name&quot;]/text()
```

![](img/a7170dccf30a81607469ffde134ec3d8.png)

当然，AI技术迭代极快，以前的自动化测试框架现在也能用于爬虫工作。

例如，使用Playwright MCP工具，同样可以定位元素并完成抓取。

> 说到这里，或许觉得有些枯燥，不必强求完全看懂。

> 这部分是基础知识普及，之后如果有兴趣、有时间，可以再回来细读。

> 现在，让我们进入正题，开始实际的实现之路。

# 整体工作模式

> 先看我的整体工作方式。

> 因为要同步开发三个子系统，所以我直接在终端里操作。

在一个终端窗口内，同时开启三个面板。

> 很多小伙伴好奇怎么分屏？

> 如果是Mac系统，非常简单，绝大多数终端工具都支持：Cmd+D 垂直分屏，Cmd+Shift+D 水平分屏。

> 我使用的终端工具是Ghostty，轻量、快速，体验不错。

> Windows用户稍微麻烦一点，可以尝试Warp这类终端工具（我现在Mac环境也在用），否则只能多开几个终端窗口。

如下图：

+ 左侧：浏览器插件开发
+ 中间：n8n工作流开发。没错，我的工作流是由Claude Code协助开发的，而非我手动配置（因为我本身是小白，只会让AI帮我干活）
+ 右侧：像素红薯系统开发

![](img/925ef40f0fb6d4d1ce378aa5138ca323.png)

三箭齐发，我一人同时指挥三位“数字牛马”，效率极高。

总算体验了一把当老板、当监工的感觉。

![](img/39ad5cfdc542a0b3f50cea44ae221690.png)

这时候不得不贴这张图，没错，这就是我本人，哈哈哈。

> 1、2、3号人员已就位，可以开始工作了。

仅用一天时间，花费200多美元，三位“牛马”就为我搭出了完整系统。

![](img/0b27592fcfdefbc755746cc9200616b1.png)

> 总结：整个系统全部由Claude Code完成，我只需提出需求即可。

> 要求：需求描述要准确。

> 说明：我的Claude Code使用的是官方订阅，200美元套餐。

> 其他渠道我也有尝试：拼车、镜像站、API方式等。

> 成年人可以全都要，小孩子才非此即彼。

# 系统优势盘点

也许你已经见过不少小红书采集系统和工具。

那我的方案有什么优势呢？

> 1、爬虫灵活：浏览器插件目前采用XPath表达式（兼顾效率与反爬），后续考虑接口方式。内置反爬机制，专注爬虫本职工作。

> 2、n8n节点：生成AI分析报告，将爬虫数据写入Supabase数据库。

> 3、前端系统：灵活展现小红书数据，支持模仿写文，还能生成图片。

总结成一句话：每个工具各司其职。

+ 极强灵活性：后续可随时替换其他流程。比如我不再需要像素番薯前端，完全可以重新构建一个新系统，因为数据早已妥善存储在数据库中。

+ 高生产效率：爬虫采用最佳XPath选择，效率高；通过n8n组件直接写入数据库，并可接入AI工具。

+ 强业务适配性：这是一套高度可定制的系统，能够满足复杂的业务需求和灵活的功能扩展。

> 不吹了，不吹了。

> 进入正式教程部分。

# 第一部分：小红书数据采集

> 第一部分：即浏览器插件的开发。

> 主要任务：

> 1、获取小红书抓取所需的XPath表达式

> 2、开发浏览器插件

> 3、对接n8n接口

## 步骤一：环境准备

### 1、浏览器模板准备

插件开发采用如下模板代码：

> 为什么使用模板？为了避免Claude Code自行生成格式时出现幻觉。

> 可以直接引用他人项目的工程化最佳实践。

地址：https://github.com/Jonghakseo/chrome-extension-boilerplate-react-vite

直接克隆到本地，并重命名为 xiaohongshu-n8n-chrome-extension

```
git clone https://github.com/Jonghakseo/chrome-extension-boilerplate-react-vite xiaohongshu-n8n-chrome-extension
```

### 2、生成首个项目记忆文件

这其实很简单，就是使用Claude Code的 init 命令。

可直接使用下面的提示词：

```
/init 使用中文，ultrathink
```

![](img/06841e4339bd5f9cf08481ef26bc8e22.png)

执行完成后，即可看到生成了 CLAUDE.md 文件

![](img/d6772a46cde0d057d1bf3788f82f836d.png)

文件内容如下：

![](img/0d0b0d23f82d23114fa757f63d578535.png)

[CLAUDE.md](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Qgvcb0sz1oMxonxW6jWcdHfYngf)

> 为什么要生成这个记忆文件？

> 因为这样后续开发才能顺利进行。

> 有了CLAUDE.md后，Claude Code就能清晰了解项目情况：

> 比如项目是做什么的？采用什么架构？代码该写在哪里？

> 如何运行项目？如何打包？

> 执行完后，一切便一目了然。

## 步骤二：爬虫实用技巧

### 1、XPath表达式

想了解XPath表达式，首先需要具备HTML基础知识。

这里简单说明一下HTML原理：

> 大家可以和AI一起学习，不懂的地方随时提问。

我们看到的网页元素，基本都是由HTML决定的，例如下面这段代码。

```
&lt;h1&gt;文章标题&lt;/h1&gt;
&lt;p&gt;这是正文内容&lt;/p&gt;
&lt;a href=&quot;/detail/123&quot;&gt;点击查看更多&lt;/a&gt;
&lt;div class=&quot;article&quot;&gt;
  &lt;h1&gt;爬虫入门&lt;/h1&gt;
  &lt;p class=&quot;author&quot;&gt;作者：小明&lt;/p&gt;
  &lt;p class=&quot;time&quot;&gt;2025-08-21&lt;/p&gt;
  &lt;a href=&quot;/detail/123&quot;&gt;阅读全文&lt;/a&gt;
&lt;/div&gt;
```

在浏览器中显示的效果如下：

![](img/990e2c38c24912f8c8a19744dc0d79a2.png)

那么XPath是什么？

> XPath是一种路径语言，用于在HTML中定位节点，就像文件夹路径一样。

假设我要选择「爬虫入门」「作者：小明」「2025-08-21」「/detail/123」，该怎么做？

我直接给出答案。

```
标题：//div[@class=&quot;article&quot;]/h1/text() → 爬虫入门
作者：//p[@class=&quot;author&quot;]/text() → 作者：小明
时间：//p[@class=&quot;time&quot;]/text() → 2025-08-21
链接：//div[@class=&quot;article&quot;]/a/@href → /detail/123

```

> XPath是一项技能，上手很简单。以前做爬虫时，XPath语法我早已滚瓜烂熟。

> 好久没碰，基本都忘了，不过好在有AI，不会的基本都能问GPT解决。

![](img/307050bad2a9797c6d1375e8d589a156.png)

> 非常简单：粘贴HTML代码，然后询问某个值该如何获取，就能得到对应的XPath表达式。

### 2、在浏览器中使用XPath表达式

XPath表达式有了之后，如何验证它是否正确？

难道必须写代码才行？No！No！No！

直接打开浏览器调试工具，切换到「Elements」标签页，直接搜索XPath表达式即可。

> 按F12即可打开浏览器调试工具。

下图是上面举例的演示：

![](img/6e08d837199dbfa17fefc575b5e072bb.png)

这是本项目中，针对小红书博主名称字段的实际采集示例：

![](img/f252b9f92931bc3ec05a7eff3aa70f30.png)

![](img/9f8d13978fb729f543e1deb7c7e7b27d.png)

还包括美篇文章字段的举例：

以及利用GPT获取该XPath表达式的过程：

并且可以看到，共有16个元素被成功定位。

![](img/c0cc168ea03e65a7f8993a4b7788d092.png)

![](img/76d6a52c99ab4f5a9c1ad41cc8fa90ab.png)

## 步骤三：编写需求文档

XPath表达式整理完成后，即可编写需求文档。

严格来说，上面的XPath表达式我已经提前写进了需求文档中。

![](img/279484dca48dea0457efb51ab51d467e.png)

只不过现在的需求文档需要重新整理，并补充一些功能细节。

我将文档贴在这里，供大家参考：

![](img/040793bda541a73b3e738a6ae94613c5.png)

[prd.md](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/STW1bM1irohkeZxa09kcnPPHnCe)

然后将PRD文档保存到项目目录下的docs文件夹中。

```
docs/prd.md
```

![](img/60a038ed910ca6f222728bffb5c7d65d.png)

## 步骤四：编写实施文档

到这里，就进入正式开发阶段了。

直接进入Claude Code，输入如下提示词即可。

> 请注意，此处使用的是Claude Code的Plan模式。

> 按Shift + Tab两次即可进入。Windows用户可能需要使用Alt + M切换。

```
@docs/prd.md 这个是小红书数据采集的浏览器插件的详细需求，仔细阅读，并给出详细的规划方案，ultrathink
```

![](img/2fa7405df41581651aaa0191b5df78b6.png)

![](img/699474848f6d62f75256843d463b1f5d.png)

我将Claude Code给出的方案保存为Markdown文件，方便后续审核方案。

```
保存到@docs/目录下，文件名称格式是PLAN_20250819_001.md格式。
```

![](img/e9f33ab41e44580cc4c2a7ea0d10a131.png)

阅读完他的详细方案后，我觉得有些地方可能不够完善。

于是继续以Plan模式与Claude Code对话：

```
@docs/prd.md 我后面加了“反爬虫“的要求，再重新阅读下需求和现在的方案，另外就是爬取数据的准确性上再看看，ultrathink
```

![](img/1e6ccb65801aa5db90af084fd63a3bc1.png)

然后让Claude Code更新文档。

可以看到文档版本已升至2.0。

![](img/55541c0b56ee5f669ba3756c0afef367.png)

实施文档如下：

![](img/eb68bd9482228b0787e071904082ec75.png)

[PLAN_20250819_001.md](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/X8OIbQU9so6loKx2EmhcaBbMnyf)

## 步骤五：正式开发

到这里，才是真正开始写代码的地方。

实际上，到这一步基本不需要再过多干预。

> 如果前面的需求文档和实施文档沟通得足够清楚，这里就可以一路狂飙。

> 我采用的就是狂飙模式，使用参数：--dangerously-skip-permissions

> 一路狂飙。

```
@docs/ 根据这个目录下的文档，开始写这个项目，ultrathink
```

![](img/0976436e79726c167d83d3f6b22e675c.png)

这里说的还是Plan模式，生成计划后，就开始全速推进。

## 步骤六：问题修复

> 狂飙的代价随之而来。

> 这很正常，你不狂飙，也很难保证Claude Code一次性就写出完全正确的代码。

>

> 下面列出常见问题，供大家结合具体情况排查思路。

# Claude Code 实战笔记：浏览器插件 + n8n Agent 开发全流程

> 把整个沉浸式开发过程记录下来，希望能给同样在摸索的朋友提供一些参考。

实际动手编写代码的环节并不复杂，真正花费心思的，是如何围绕具体问题与 AI 展开高效协作。整个过程中，我始终与 Claude Code 保持持续对话，请它帮我一个接一个地排除故障。

下面挑几个有代表性的例子来说明。

### 问题一：触发 Anthropic 使用策略限制

请大家留意屏幕上的红字提示，还有一个附带的链接，这说明命中了 Anthropic 平台的使用规范。

我推测，爬虫抓取、数据采集这类操作，大概率是 AI 不被允许去执行的。

![](img/488034f7141232cc3d439a7a67cdb125.png)

破解思路也很简单：换个不触碰红线的实现路径即可。即便暂时没成功，也别担心，后面还有很多机会去优化。

> 操作时，建议避免直接出现“爬虫”“采集”等容易触发 Anthropic 限制的词汇。

```
页面检测结果: {isValid: false, url: &#x27;https://www.xiaohongshu.com/user/profile/68497faa0…7HFRUObas-vCl_PSLHKnTLshQwak=&amp;xsec_source=pc_feed&#x27;, userId:   null, message: &#x27;请访问小红书个人主页（格式：https://www.xiaohongshu.com/user/profile/xxx）&#x27;}，页面已经检测倒是 https://www.xiaohongshu.com/user/profile/ 开头的格式，但是还是“页面不可采集“的术语，并且布局不太合理，[Image #1]
```
![](img/7bc4c4d15a151acc97f565f89bef21ef.png)

### 问题二：数据无法正常采集

![](img/82a4e445574ecef169d0785971d200e7.png)

### 问题三：弹窗界面布局异常

![](img/6a98032f09155c65c4a3d9e9f89e6557.png)

### 问题四：侧边栏无法正常弹出

![](img/1c98ad802b5f11e68e0303a97e2daf73.png)

### 问题五：采集信息不完整

![](img/830c8d0383065ca238da0d4df417de94.png)

### 阶段成果：已成功采集用户数据

```
采集文章的数据，需要点击每个打开后才能采集到标题、正文这些元素的。ultrathink
```

### 问题六：文章数据采集问题排查

中间又调整了很多策略

```
采集策略，先不滚动页面，等采集完用户数据后才开始采集文章数据，默认进来就会有一些文章，先采集已经在页面上的文章数据，需要有鼠标点击打开文章的操作，然后再采集文章的要素，比如标题、正文、评论等，ultrathink，补充信息，正常人点击的是 class=&quot;note-item&quot; 下的class=&quot;cover&quot; 的a标签
```
![](img/684442c48cb19d2bc7d4d64aee911157.png)

### 结果查看：终于看到了数据

![](img/e24cc9fa60727d2bbbb34c3303ab6d38.png)

采集到的详细数据：

![](img/615690e403f82296a1605ad510b81802.png)

可以导出为 JSON 格式数据。

## 步骤七：同步 n8n 的配置

这一步需要等到 n8n 工作流配置阶段才能进行。为了方便接口调试，我前面的数据都用 APIFox 这个工具来验证。

> https://apifox.com/

> 它是一款 HTTP 接口调试工具，对新手来说可能稍显专业。

> 不妨直接问 AI：HTTP 是什么，接口是什么？我是个小白，能不能解释一下 APIFox 具体是用来干什么的？

![](img/f9b2acd2b34f1b244cde3c8a912b7e74.png)

接口调试通顺后，把代码复制给 Claude Code，让它了解请求参数和响应体的结构，这样就能避免参数对不上导致调试麻烦的情况。

> 或者干脆写好接口文档。由于这里只涉及一个接口，直接把内容粘贴到对话框的提示词里即可。

```
同步n8n接口数据的参考代码为：{粘贴刚刚复制的 APIfox 代码}
```
![](img/bb768b223c75ca25054c38f5b4bc9622.png)

返回数据格式：

```
{
    &quot;success&quot;: true,
    &quot;message&quot;: &quot;✅ 数据保存成功&quot;,
    &quot;errors&quot;: [],
    &quot;details&quot;: {
        &quot;authorSaved&quot;: true,
        &quot;notesSaved&quot;: 114,
        &quot;totalProcessed&quot;: 115
    },
    &quot;timestamp&quot;: &quot;2025-08-20T09:30:24.997Z&quot;
}
```
![](img/005506f8dfcb0d116f5239aba46b0695.png)

这里继续调试返回接口的数据格式：

![](img/daa58b6e0b5d11cf9165fc6fbc6d8137.png)
![](img/e3bf2ed5c45020f45b43d5f92d46bcbb.png)

## 步骤八：同步交互体验修复

这一步主要是对已采集数据进行同步优化，属于提升体验的功能。

```
[Image #1]，每次采集都会新增一个记录，我理解是不是只同步每次最新的那个就行，还是说每个采集的记录都可以有同步的按钮操作，深度思考下这个交互怎么好做。ultrathink
```
![](img/b93b0f24609cc8c03d26c6549172be77.png)

## 步骤九：界面原型开发问题

如下图所示，是一个界面布局方面的问题。这个坑我折腾了很长时间，反复尝试了好几轮。

![](img/945f5a7ea6a1f9f51da73f69d15f2337.png)
```
[Image #1]，看这个布局，使用ascii复现给我画出来，我好确认你已经知道我的问题
```

这里有个小技巧，与布局本身无关：可以要求 Claude Code 用 ASCII 图把界面画出来。目的有两点：一是确认它是否真正理解了你的问题；二是确认它是否已经找到了解决思路。

![](img/60e596228c5b4ef86538ff730f458c2b.png)

如果问题还没解决，就继续迭代。

> 可以尝试加入 ultrathink

```
实际“采集数据“，“查看已采集数据“ 两个按钮还是太长，看是否可以做成自动适应父容器的，离父容器有个padding的距离。ultrathink
```
![](img/ec61fc41420b681acc30e4b0ebf4132f.png)

## 步骤十：调试插件

启动 Chrome 浏览器。务必开启开发者模式。这样你就能看到左侧的三个按钮。

接下来选择目录，通常就在项目文件夹下的 dist 目录。

![](img/8750a381d49f8c7cc658c119a745b832.png)
![](img/939af1a74a1af6aedebcffa28ba001a6.png)
![](img/f4647cc6dc07a5a8b45fea920feb9a33.png)
![](img/1c28d7835a25a5fbf7a584f33a7ca8fa.png)

别忘了把浏览器插件置顶，这样就能看到它了。

![](img/3c3514fdc4b9ef15a75c94bdfb9ae0d7.png)

调试方法如下：若要调试网络请求，可以切换到 Network 面板。

![](img/b36a03eb3885f0039eed92a65e713056.png)
![](img/814e8c40c15a4dc7e4fc84db44d4691f.png)

## 最后的总结

到此，浏览器插件的开发工作基本告一段落。

> 确实需要一些基础知识支撑，比如 XPath 表达式、HTTP 接口知识以及 F12 开发者工具的使用。

> 如果实在搞不定，另一个选择就是找个懂行的人来帮你解决。

# 第二部分：n8n Agent 开发

> 接下来这部分才是全文最精彩、最值得细读的篇章。

> 建议你倒杯茶，慢慢品读。

> 核心内容概括如下：

> 1、所有的 n8n 工作流均由 Claude Code 开发，我自己没有手动配置任何一个

> 2、接入 AI，用于生成个性化的博主报告

> 3、所有数据存储在数据库中（Supabase）

## 步骤一：准备建表的工作

由于需要持久化存储数据，因此必须完成建表工作。

> 这部分内容可能对新手来说门槛较高，因为涉及后端数据库概念和建表语法。

> 有不懂的地方记得去问 AI，在我看来，学习能力才是当下最核心的竞争力。

### 1、建表需求分析

提示词如下：

![](img/8d0dae515704ef4a4db133ac6879ba25.png)

核心做法是：把 JSON 数据结构（包括文章数据和博主数据）都粘贴到提示词中，这样 Claude Code 才能精准推断出所需的建表语句。

```
{这里粘贴 json 的数据格式数据}

上面的数据是小红书的笔记和作者的数据，我希望有2个 supabase 的表来存储，分别是作者列表，以及笔记列表。

其他要求如下：
- 笔记列表就是保存对应的笔记数据，同时需要有一个作者id的字段能够联系起来。
- 作者表需要额外添加一个 report 字段
- 表不需要外键约束
- 暂时不需要 RLS 策略

请你给到我在supabase中创建这两个表的SQL语句，保存到 @supabase.sql 文件中
```

### 2、在 Supabase 中创建数据表

这一步就是让 Claude Code 生成 SQL 建表语句。

```
@prd_ddl.md 根据文件中的描述，生成所需要的sql内容
```
![](img/5b4d6d8bad2ee28308a7b397703a854d.png)

SQL 文件已生成。

![](img/77a1a72b107cac5b186573d3797dab4b.png)

在 Supabase 中执行 SQL。

![](img/f6fc1fe4d1005e3f1d683d63412d95f4.png)

> 先解释一下 Supabase 是什么。

> 简单说，它就是一款云数据库，集成了很多开箱即用的功能。

> 目前很多建站项目都会基于 Supabase 搭建。

> 在整个系统中，它占据着至关重要的位置。

> 你可以把它想象成电脑的硬盘，专门存放从小红书采集的数据。

> 后续系统也会从这里读取数据。

> 所以它就像“屯粮基地”，绝对不能出差错。

> Supabase 很容易上手，注册完成后，创建一个项目就能开始使用了。

## 步骤二：n8n 工作流 JSON 配置开发

> ！！！重点！！！重点！！！重点！！！

> 关键时刻来了。

> 接下来是使用 Claude Code 开发 n8n 工作流的核心部分，共有两种方式：

> 方式一：直接生成 n8n 的 JSON 配置文件

> 方式二：借助 n8n MCP 修改工作流配置。

> 话不多说，直接上手。

### 1、搭建 n8n MCP 环境

很简单：直接启动 MCP 服务。

> 前提是得先装好 Node.js 环境。

```
npx n8n-mcp
```

接着，在项目目录下新建 .mcp.json 文件，配置内容如下：

```
{
  &quot;mcpServers&quot;: {
    &quot;n8n-mcp&quot;: {
      &quot;command&quot;: &quot;npx&quot;,
      &quot;args&quot;: [&quot;n8n-mcp&quot;],
      &quot;env&quot;: {
        &quot;MCP_MODE&quot;: &quot;stdio&quot;,
        &quot;LOG_LEVEL&quot;: &quot;error&quot;,
        &quot;DISABLE_CONSOLE_OUTPUT&quot;: &quot;true&quot;,
        &quot;N8N_API_URL&quot;: &quot;你的n8n 地址&quot;,
        &quot;N8N_API_KEY&quot;: &quot;你的 n8n key 配置&quot;
      }
    }
  }
}
```

N8N_API_URL：你的 n8n 地址，例如 https://xxx.xxx.xxx/，也就是你访问 n8n 系统的链接。

N8N_API_KEY：你的 n8n 密钥配置。

进入 n8n 的设置页面，在「n8n API」菜单里就能完成设置。

> 其实即使不配置 N8N_API_URL 和 N8N_API_KEY，也可以生成 JSON 工作流文件。

> 这里进行配置，是为了

![](img/0314fd1b66e52ff43849cab356d0e095.png)

> 补充说明：n8n 的部署环境有多种。大多数人是用本地 Docker 搭建，可以参考龙哥的文档，写得非常详细。

> 我自己有云服务器，直接用了 Zeabur 的模板，在自己管理的服务器上搭建，很快就能完成环境准备。

## 步骤三：写需求文档

又回到了这个环节，这说明开发流程并没有简化，反而对个人能力提出了更高要求。

我发现，自己写代码的水平在提升，但需要撰写的需求文档也越来越多了。

### 1、n8n 工作流需求文档

![](img/5a447cf1b6c852de66cc003ebe97726e.png)

> 关键要点如下：

> 1、输出的是 n8n JSON 文件

> 2、采用 Webhook 触发方式

> 3、利用 AI 撰写博主专属报告

> 4、将数据保存到数据库

```
帮我编写一个n8n的agent的对应的json文件，这个agent的要求如下：

1. 能够以webhook的方式触发，POST请求，接受的数据的结构示例如下，这其实是一份小红书中获取到的创作者的相关数据，包含作者信息和笔记信息，@data.json

2. AI Agent接收到这个数据之后，能够根据数据中的信息，分析出这个用户的一些特征，并生成一个创作者的分析报告，报告要包含以下的主题：数据概览、赛道分析、标题风格分析、笔记风格分析、热门笔记分析。把分析的报告保存到`report`字段中

3. AI Agent分析完成后，需要解析对应的数据，并且分别把数据保存到对应的表中，分别有两个表，`xiaohongshu_authors` 表和 `xiaohongshu_notes` 表，分别对应作者列表和笔记列表，结构见文件 @supabase.sql 

4. 2个数据保存成功后，能够返回一个true，如果保存失败，返回false

其他要求：
1. ChatModel 选择 OpenRouter，模型使用 deepseek
2. 报告应该体现专业性
3. AI Agent 的 prompt 要求能够完成我们上述的要求
```

当然，这份需求文档也是参考了前辈的经验，特此感谢 yihui 大佬。

### 2、Claude Code 生成 JSON 工作流

直接 @ 需求文档，让 Claude Code 开始开发。

```
@prd_n8n.md 根据这个文档的需求，并使用 n8n-mcp 生成对应的n8n的配置json文件，ultrathink
```

注意：前期全部使用 Plan 模式，并且我额外加上了 ultrathink。

![](img/da7d73535ed35b8adec0ef4b4e1c1766.png)

得到执行计划。

![](img/731560b903bddfdbc8f3d252e4306a8b.png)

> 从中可以看到每个节点的情况。

> 后续生成时，每个节点都会调用 n8n MCP 获取详细配置信息。

> 这样 Claude Code 才知道如何生成该节点的配置。

> 特别是涉及数据处理的环节，会使用代码节点，而编写代码正是 Claude Code 的强项。

经过开发后就成功创建了 JSON 配置文件

![](img/1943ed92a8bf9868768449ac299f567e.png)

其实到这里，我还半信半疑，这个 JSON 文件能用吗？

那我们就试试不就知道了

### 3、将 JSON 文件导入 n8n 工作流

先新建一个 n8n 项目。

然后点击项目右上角的三个点，选择导入文件。

![](img/b5d8fef0026e9808f19b927dcbb014ec.png)

把刚刚生成的 JSON 文件选中即可。

### 4、配置 AI 密钥信息

> 可以看到如下界面。当时我挺惊讶的，我啥也没做，只是写了一份需求文档。

> 导入后居然已经模样俱全。

> 这足以证明 Claude Code 配合 n8n 的方式是可行的。

![](img/9368e611c0dd78c8cf39112f82fdb3ee.png)

不过有几个节点显示红色叉号，没关系，只需要设置好 OpenRouter 和 Supabase 的相关信息即可。

1、OpenRouter 很好填，直接填入 API KEY 就行

2、Supabase 的信息

![](img/7bc5bf590783d3d89e2bf14125bc9ed6.png)

第一个是 Host 字段：

![](img/ed5eef970b5ff346abcecfddf5f5fc95.png)

第二个是 Service role secret：

![](img/1dd634749ed443a13190a1b0a344e660.png)

填好信息后，那些红色的❌就会消失。

### 5、测试完整的 n8n 工作流

接下来就是测试环节。

点击工作流下方的「Execute workflow」，即可进入测试模式。

![](img/e66cec4004b460403a48e29d1dce9ed5.png)

现在整个流程已切换至测试状态，最前面的节点正在等待你的 URL 请求。

![](img/485256e22093c384264d71ee7bef7984.png)

点开首个 Webhook 节点，你会看到测试 URL 模式下的一个 HTTP 地址。

![](img/d193ae756a85e877a141e7110a116af0.png)

把这段地址复制下来，接着用之前提到的 ApiFOX 工具来做接口测试。

![](img/e638a54543f9ec01f9cef1b21b08d330.png)

在 APIFox 里点下“发送”按钮，工作流就会开始运行。

![](img/50e0d39da409ad6292f05d4d22730a8c.png)

### 6、排查 n8n 工作流节点异常

运行过程中，会出现节点报错的情况。

![](img/04372de174ddff44c5c894cccd414fe1.png)

点击报错节点，即可查看详细错误信息。

![](img/6f0f87c6e47f7f7f26022cf438f10d1f.png)

错误提示指向数据量过大。这时需要回头查看浏览器插件采集的原始数据。此前我们抓取了评论数据，却未做清理处理。为简化操作，这里暂且不处理评论数据。

```
接收到的数据里面有noteCommentsHtml评论数据，比较大，看是否可以先过滤掉，加一个过滤节点
```

![](img/011105b8d8e3aff60a24af296d4edf67.png)

### 7、解决数据库唯一键冲突

还有一个问题：若数据库中已存在相同数据，再次运行就会报错。原因是唯一键冲突，这是数据库本身的特性。

我仍希望对其进行优化，让它支持 upsert 模式。所谓 upsert，就是没有数据则新增，已有数据则更新。唯一键类似身份证号，整张表里每个人只能有一条记录：没有该号就新增，有了就更新对应记录。

![](img/331ac938250860fd145d600a3db78d7a.png)

因此我们要把模式改为 upsert：无数据新增，有记录就更新。具体做法是直接更新工作流。n8n MCP 工作流同样支持这种方式，会调用 n8n_update_partial_workflow 方法。

![](img/fa1dbe4edb9b9e4324fb8c1d2d4f9c92.png)

我启用了 ultrathink 模式，让 AI 进行深度思考，尽量避免修复出错。

![](img/88dca6885209dfdc0eb8dbfbd2daab5c.png)

最终发现修改后仍然存在错误。

![](img/41ebf7f95f2824b44b28f6fb2cbf6b17.png)

于是继续进行修改：

![](img/0b0bea25418aea87d45f6d9760210058.png)

我还安装了 Supabase 的 MCP，好处是可以随时查阅 Supabase 文档，确认 upsert 的具体写法。

![](img/b3986766d6d4fb6978200bdad3449baf.png)

![](img/e3ef1e9c6f9ef7006efaf5e9e8a13a62.png)

最终采用了自定义方式，依据 Supabase 文档完成执行。同时通过 n8n MCP 了解到，Supabase 原生节点无法执行 upsert 操作。最后由 Claude Code 自动生成 HTTP 节点，绑定 Supabase 的 Auth 信息，从而实现 Supabase 的 upsert 操作。修复完成！

![](img/0f70d75e5b0db9b49514724a5c49d153.png)

### 8、另一个比较棘手的问题

保存笔记数据和博主数据后，两者共用同一套判断逻辑，导致判断出错。比如笔记数据判定正常后，博主数据却被判定异常，但实际上两部分数据都没问题。继续排查问题。

```
&quot;检查保存状态&quot;这个节点，因为检测的是“作者“和“笔记“的前置两   
   个节点，检测代码写的是通用的，运行的时候只会满足一个情况，   
   比如检测作者数据的时候，就会返回[                            
     {                                                          
       &quot;success&quot;: false,                                        
       &quot;message&quot;: &quot;数据保存失败&quot;,                               
       &quot;errors&quot;: [                                              
         &quot;笔记数据保存失败&quot;                                     
       ],                                                       
       &quot;authorSaved&quot;: true,                                     
       &quot;notesSaved&quot;: 0,                                         
       &quot;timestamp&quot;: &quot;2025-08-20T09:00:42.892Z&quot;                  
     }                                                          
   ]，检查笔记数据的时候，就会返回[                             
     {                                                          
       &quot;success&quot;: false,                                        
       &quot;message&quot;: &quot;数据保存失败&quot;,                               
       &quot;errors&quot;: [                                              
         &quot;作者数据保存失败&quot;                                     
       ],                                                       
       &quot;authorSaved&quot;: false,                                    
       &quot;notesSaved&quot;: 114,                                       
       &quot;timestamp&quot;: &quot;2025-08-20T09:00:42.934Z&quot;                  
     }                                                          
   ]，帮我重新想下这个方案如何设计好，ultrathink                

```

![](img/f324005abbb7137d2eb20123994a3263.png)

让 Claude Code 提出解决方案：问题得到解决。

![](img/f17d8274e64579d7e57e21392b30535f.png)

## 核心复盘

到这一步你会发现，我根本没在 n8n 界面里配置过任何工作流，也完全不了解节点的作用、参数设置等细节。直到 Claude Code 生成完成，我才去看每个节点到底在干什么。

核心要点如下：

1. 向 Claude Code 清晰表达需求，比如生成 n8n 的 JSON 文件。
2. 配置好 n8n MCP 工具，让它获取真实的 n8n 节点文档和配置数据。
3. 及时备份工作流，点击右上角三个点，导出 JSON 文件即可。

其实更想强调的是，学习能力和解决问题的能力，是 AI 时代每个人都要刻意锻炼的核心能力。

# 第三部分：像素红薯实战开发

偷偷告诉大家，这里采用的是先难后易的安排，而这一部分恰恰是最简单的。第三阶段终于来了，大家可以松一口气，进入轻松休闲的环节，基本上人人都能搞定。这一阶段的重点包括：

1. 开发一个 Web 系统，读取数据库中的小红书数据并展示。
2. 模仿对标账号写文章，即调用 AI 接口。
3. 文生图，根据参数生成小红书配图，调用 AI 文生图接口即可。

## 步骤一：搭建项目框架

最快的开发方式还是基于模板代码，基本环境一步到位。直接使用 Claude Code 进入业务需求开发阶段，用模板代码生成项目。就算你不懂也没关系，连我自己都没细看过模板里的代码。

```
pnpm create next-app --example https://github.com/vercel/examples/tree/main/storage/postgres-drizzle
```

接下来填写自己的项目名称即可。

```
xiaohongshu-n8n-web
```

## 步骤二：编写需求文档

重点在于理清所需功能，以及具体的数据交互逻辑。这里要感谢 yihui 大佬提供的提示词，非常给力。

![](img/961cdcd1c79a37aba8978ca270e70a31.png)

需要特别说明的是，到这里我们发现，撰写这三部分的需求文档其实非常耗时。

1. 把需要的功能想清楚，越详细越好，哪怕每个图标都要说清楚。
2. 使用的技术框架最好也指定好。
3. 涉及的数据，要指定数据表和交互组件。
4. 整体网站风格。
5. 指定好需要的 SQL 文件和接口文档。

```
网站名称叫做：像素红薯。

网站功能如下：

1. 首页是从 xiaohongshu_authors 表中获取对应的数据，然后以卡片方式渲染，响应式一行最多渲染2个，移动端渲染1个卡片，点击作者名称能够新窗口打开链接 profile_url。同时卡片中有一个报告的icon，右侧出现报告渲染report 字段，report 字段为markdown格式，要求使用markdown的渲染库实现渲染。

2. 点击作者卡片后，能够进入到作者的详情页面，顶部显示 xiaohongshu_authors 中的相关数据，同时请求notes表的数据，获取对应 author_id 的笔记数据情况并渲染。同样是以卡片渲染。卡片展示所有文案，不要多行省略。

3.在作者详情页面需要有一个AI小红书笔记仿写的的功能，使用对应的icon，点击后能够弹出一个几乎全屏的弹框。左侧是配置页面，在配置页面用户能够配置是否添加emoji表情，有一个多行文本框，这个多行文本框允许用户输入主题和想要创作的内容，同时又一个【仿写】按钮，点击后请求后端接口，开始实现仿写功能。右侧是AI仿写的小红书笔记的生成区域，使用流式输出实现AI给出对应的笔记

4. AI功能使用智普大模型，使用OpenAI SDK，base_url:https://open.bigmodel.cn/api/paas/v4/, api_key为环境变量中的 ZAI_API_KEY，使用 process.env.ZAI_API_KEY。务必使用流式输出，模型使用：glm-4.5

5. 你需要编写对应的系统提示词和用户提示词，提示词中你还需要携带上改作者的notes这张表的数据，用于更好的参考原先的内容实现仿写

6. 网站使用 tailwindcss + shadcn/ui，要求UI样式魂斗罗的像素风格，有一定的微动画效果，颜色主要以🍠颜色为主题色。

7. xiaohongshu_authors 表和 xiaohongshu_notes 表结构见 @docs/supabase.sql，集成Drizzle ORM

```

## 步骤三：按需求文档开发

步骤依然一致，让 Claude Code 根据需求文档开发。依然是在 Plan 模式下，加入 ultrathink 深度思考。开始执行计划。到这里可以先放松一下，等待完成即可。

```
@docs/prd.md 根据需求文档，开发这个网站，ultrathink
```

![](img/858ac2ac06f3bcc2d724374120884cfd.png)

![](img/4b0d6a28658688bc511e8303d74414fe.png)

![](img/f0f0f7ca9e425f6f2a5f391ec6cd6e62.png)

## 项目验收与收尾

吃了点下午茶，准备开始验收了。进入首页一看，效果还不错，像素风格，🍠的颜色，图标一模一样，哈哈。但是……遇到了错误。

![](img/3293bab0ddc478fd840e141f587ff11f.png)

## 步骤四：Bug 修复

### 1、“查看报告”功能报错

![](img/de2bdec5ef116f0b1eada17584ddbeed.png)

直接复制页面上的复制按钮，粘贴到 CC 的对话界面中，回车即可解决。解决后就能看到个人界面。

![](img/a5821b504124be86f56b370067a4d9f7.png)

![](img/6c7f955018f704dc18e733faf84253f5.png)

### 2、笔记列表显示为 0

如果笔记列表显示为 0，直接告诉 Claude Code 即可。根据 Claude Code 的描述，可能是关联字段搞错了。最终顺利解决，还贴心地帮我们删除了调试日志。

![](img/84724058e1b57498530e1e42b4dc9950.png)

![](img/86a5aac200ca632a2e1672d80a03fed2.png)

![](img/ea03190a6a49958974f2e595766a2fc4.png)

### 3、仿写功能异常

仿写功能在使用时也会出现异常。我们只需粘贴异常信息，再补充一点提示词。

```
仿写的时候报错：ai-rewrite-modal.tsx:90 生成失败: Error: 生成失败at handleGenerate (ai-rewrite-modal.tsx:55:15)
```

![](img/f9481f5c96189c77a689a729732f0dfe.png)

还有一个小插曲，检测到我的 GLM 账号余额不足。查看后确认账户余额不足，先充值再完成功能。最后记得

![](img/3cf83de92ab489a1129b170ccadbacff.png)

```
commit push
```

![](img/006f304df12a3ef34b3d033c9440169e.png)

效果如下。这里使用的是 GLM 模型，需求文档里已经写得很清楚。其实最好把接口文档保存到本地的 api-glm.md 文件中，这样 Claude Code 读取会更准确，避免它无法读取链接数据。

![](img/84f111554637c184550ecda62fb6119c.png)

```
4. AI功能使用智普大模型，使用OpenAI SDK，base_url:https://open.bigmodel.cn/api/paas/v4/, api_key为环境变量中的 ZAI_API_KEY，使用 process.env.ZAI_API_KEY。务必使用流式输出，模型使用：glm-4.5

```

## 步骤五：接入 AI 文生图模型

采用最近很火的 Qwen 文生图模型：https://www.modelscope.cn/models/Qwen/Qwen-Image/summary。不过我曾尝试让 Claude Code 讨论这个模型怎么用。

```
https://www.modelscope.cn/models/Qwen/Qwen-Image/summary
这个生图的模型怎么使用了？
```

![](img/18262b35248778b84ae047a343365c95.png)

后来开发时，我打算让 Claude Code 直接读取该链接的文档，但开发后一直不对。没办法，只能手动粘贴文档。我还特意粘贴了文档中的示例代码（虽然是 Python 写的，但 Claude Code 可以理解）。

![](img/a8034d90fbf9a255604aff07454c80c4.png)

```
 @docs/api-modelscope.md 这个是modelscope的api文档，这个是文生图的示例代码：
```

![](img/cdebd1ef4c144a7b4830fb46c818129e.png)

### 错误一：需要绑定阿里巴巴账号

这里有个问题，需要绑定阿里巴巴账号。刚开始我不知道，就继续和 Claude Code 讨论错误。它会帮我排查接口，根据接口返回信息给出提示。

![](img/ecd79e5bd4a655d38eaa45fde8a04a2e.png)

### 错误二：尺寸符号需改为 x

接下来继续测试接口，发现尺寸符号应该是 x 而不是 * 号。

![](img/c2cb8625df46848e927722b98d3ba12c.png)

最终的手工打磨

![](img/5983fd8481fb70fea5648ed901450c58.png)

![](img/3396b294dc9eaedebe33a8c8ef997e13.png)

## 第六步：代码提交

这部分只讲最后的那一次代码提交。

简单来说，每当我完成一个小功能模块，或是解决掉一个基础问题后，就会把代码提交上去。

把“提交代码”养成习惯，是整个过程中必须刻意锻炼的一环。

```
commit push
```

![](img/bb5e35d09be5a1002d8682b88f44b031.png)

# 全篇回顾

差不多到此结束了。

既然要做总结，那就简单梳理一下。

> AI智能体与AI编程，无疑是今年最火的风口。

> 这种爆发力体现在哪里？

> 我的看法是：Claude Code 加上 n8n 的组合。

> 前者是编程领域的顶级选手，后者是智能体赛道的新晋黑马。

> 再叠加出海这个热门赛道。

> 这就是 Claude Code 与 n8n 的吸引力所在。

> 具体该如何操作？

> 第一，把AI工具学透、用好。我直接推荐 Claude Code + n8n，可以跟着AI一起钻研，也可以找大佬带路。

> 第二，搞清楚自己的需求痛点，把需求文档理清楚，细节越多越好，还要亲自审核确认无误。

> 第三，实战中学习！实战中学习！实战中学习！

> 第四，先做个“烂版本”！先做个“烂版本”！先做个“烂版本”！

> 第五，复盘！复盘！复盘！

抱歉，重要的事非说三遍不可，其实道理就这么简单。

提升你的**学习能力**和**解决问题的能力**。

**弄明白需求**。

接下来，就**开始动手**。

**要是遇到什么问题，随时找我，欢迎和志辉一起探讨交流！**

**最**后要感谢破局，感谢洋哥，提供了这么棒的AI平台，我学到了不少知识，也在积极地反哺社群，希望和大家一起在这个时代开辟属于自己的天地。