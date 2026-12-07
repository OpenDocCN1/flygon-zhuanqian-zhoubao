# 画图费半天？程序员 AI 绘图 5 大秘笈

大家好，我是XXX，龙哥盟合伙人。对程序员来说，画图几乎是刻进 DNA 的日常操作：跟领导汇报要画架构图，写技术文档要配流程图，头脑风暴离不开思维导图。图表够不够专业，直接体现了一个程序员的基本功。

以前画图纯靠手工硬熬，一张复杂的架构图耗上几个小时还要反复返工；转眼现在，AI 出图快到离谱，效果也相当能打。

下面我就把 5 类 AI 画图方法一次讲透，每一类都有保姆级步骤，零基础也能跟着上手。建议先点赞收藏，看到最后你一定会回来感谢我。以后不管画架构图、流程图、UML 类图，还是原型图、海报，全都轻轻松松。

⭐️ 想看更详细的操作演示，可以点开视频版：https://bilibili.com/video/BV1DP7JzAE7k/

## 先搞清楚原理

市面上主流 AI 模型和工具都能画图，但我个人最推荐的组合是 Cursor 搭配 Claude 4，实测效果最稳。

AI 画图的本质其实不复杂：让 AI 生成一段绘图工具能看懂的代码，再把代码交给对应工具渲染成图。简单说，AI 负责创意和生成，工具负责最终呈现。

![1748414656182-9580e13e-97bd-4013-8361-ee19b200c0f7.png](img/4369b7b2eadb3b77db2ca2f27b0231a2.png)

下面进入正题，逐一拆解这 5 类方法。

### 一、文本绘图：几行文字生成一张图

文本绘图是很多资深程序员的首选，只要把需求描述清楚，AI 就能帮你产出专业图表。主流的文本绘图语言有 Mermaid 和 PlantUML，各有各的适用场景。

#### 1、Mermaid：最主流的文本绘图工具

说到文本绘图，Mermaid 基本绕不开。它语法直白、上手快，GitHub、语雀等平台都原生支持。软件架构图、业务流程图、数据库 ER 图、Git 分支图，它都能画。

先用“用户登录流程图”来练手，给 AI 的提示词这样写：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

把这段提示词丢进 Cursor 执行：![1748415863293-79af3d1d-153d-462c-9dd7-ec63eaf6a3dd.png](img/30106ac5e1c23c87e4768a471c994d43.png)

AI 会很快生成一段 Mermaid 代码：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

拿到代码后，复制到支持 Mermaid 的渲染工具里就行。比如语雀的“文本绘图”组件：![1748414852734-6d3b6a1c-c2e8-4454-8e1b-57415f204bab.png](img/4487e6dd59a8e38eba9d7472c2466934.png)

在绘图框左侧粘贴代码、右侧选好绘图语言，图形立刻呈现：![1748414916480-1151faa7-a03d-49b0-82b0-ba321211456e.png](img/fca531224d3d8b6e8ba03d37535e08cb.png)

Typora 这类 Markdown 编辑器也能直接渲染 Mermaid：![1748415033938-862e8c79-5e83-40ae-a50a-ddd1a56033cd.png](img/b1819f2d5d8a3996d7acb8d0a15da367.png)

网页版可以试试 [Mermaid 在线编辑器](https://mermaid-live.nodejs.cn/edit)，还支持导出 PNG 等图片格式：![1748415174077-04b9d2a2-c655-4a9b-95d9-78f10fb19859.png](img/2f524208ce20710fe1ac7b816b8da126.png)

现在不少 AI 聊天助手已经内置了 Mermaid 渲染，看完效果直接下载，非常省心：![1748415298510-f1389787-6859-4cf6-b0c7-fe6712acf57a.png](img/d33562049c083e651133298759cc3661.png)

对 AI 生成的结果不满意？直接改文本代码就行，图片会自动重新渲染，调整成本几乎为零。

Mermaid 能画的图表类型相当多，比如时序图：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

AI 生成的成品是这样：![image-20250530125722186.png](img/40c11586636ef531da12cf5d9993420f.png)

甘特图、饼图、Git 分支图、架构图也都不在话下。来，让 AI 画个架构图看看：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

最后的效果如下：![image-20250530125556460.png](img/f9ad761d201113a1ce75f7840a4bf1d6.png)

#### 2、PlantUML：搞定专业 UML 图

如果目标是 UML 图、时序图、系统架构图这类偏专业的图表，PlantUML 更对味。它的语法比 Mermaid 更规范，生成的图也更精致。

用 AI + PlantUML 画一个经典的订单系统类图，提示词可以这么给：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

AI 生成的 PlantUML 代码，放到语雀文本绘图组件或 [PlantUML 官方渲染站](https://www.plantuml.com/plantuml/uml/) 都能直接查看效果：![image-20250530125534018.png](img/94e51d662f0c0aeac9aa84a307b59332.png)

PlantUML 画复杂的时序图和系统架构图也是一把好手，比如这个完整的登录时序图：![image.png](img/4d21971a59fa7d4a781fa8d8e9658734.png)

#### 其他文本绘图工具

除了 Mermaid 和 PlantUML，还有 Flowchart、Graphviz 等工具。为了让你选得更明白，我把四款工具的核心差异整理成一张表：

| 对比项 | Mermaid | PlantUML | Flowchart | Graphviz |
|--------|---------|----------|-----------|----------|
| 常用图表 | 流程图、时序图、甘特图等 | UML 全系列、架构图 | 流程图 | 各类图表，灵活度很高 |
| 语法难度 | 低，直观 | 中等，遵循 UML 规范 | 极低 | 偏高 |
| 生态支持 | GitHub/GitLab 原生支持 | 需要插件支持 | 一般 | 很广泛 |
| 定制能力 | 中等 | 高 | 低 | 极高 |
| 适用场景 | 日常文档配图 | 专业架构设计 | 简单流程说明 | 复杂网络拓扑 |
| 学习成本 | 低 | 中 | 极低 | 高 |

该怎么选？日常文档配图优先 Mermaid，语法简单、生态好；专业 UML 图交给 PlantUML；复杂网络拓扑图就选 Graphviz，定制空间最大。比如我给自己的野鱼网吧生成过一张网络拓扑图：![image-20250530125744125.png](img/0a8ea76a7f020912159a2f77ee1ac42c.png)

### 二、网页绘图：图片即网站

网页绘图的思路非常自由，核心理念就是“图片即网站”。通过生成包含可视化元素的网页代码，在浏览器中渲染出图，还能实现静态图没有的交互动画效果。

#### 1、原生网页绘图

用 HTML + CSS + JavaScript 就能生成各种图表，虽然不走传统路径，但效果经常超出预期。再配合 ECharts、D3.js 这类可视化库，能做的事就更多了。

比如要展示数据，可以让 AI 用 Apache ECharts 生成一个数据大屏，提示词如下：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

AI 直接生成了一个完整网站，各种图表做得还挺炫酷：![image.png](img/519b5eaa0323a0ecdde42f922d892ca9.png)

需要图片直接截图即可；想分享给别人，还可以发到 [CodePen](https://codepen.io/) 这类在线运行平台：![1748417620327-fb4d8e79-c9f1-4b4d-a362-4c85437b8d02.png](img/7d55c2f06fd9cfd3f4e784af9532bec4.png)

同理，产品原型图也能靠 AI 快速生成，非常适合快速验证想法。提示词如下：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

看完 AI 出的原型图，我都有点替 UI 设计师朋友捏把汗了：![image.png](img/f61c75acce17b5e93bd36c52bc120ec5.png)

#### 2、SVG 矢量图绘制

SVG 是可缩放矢量图形，无限放大也清晰不失真，特别适合 UI 素材、Logo 图标、插画、技术架构图、流程图这类对清晰度要求高的场景。

SVG 本质上是 XML 格式的文本代码，既能直接嵌入网页，也能导入主流设计工具。

让 AI 画一个系统架构图，提示词如下：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

生成的 SVG 代码可以直接保存成 .svg 文件，双击用浏览器打开马上就能看到效果：![image.png](img/ac9b733230170a8b43466b42b771e6ca.png)

SVG 还有一个优势：每个元素的位置、大小、样式都能精确控制，加动画效果也没问题。

#### 3、Canvas 动态绘图

Canvas 是 HTML5 提供的画布元素，配合 JavaScript 可以绘制各种图形。和 SVG 不同，Canvas 基于像素，性能很强，适合元素细节丰富、动画效果复杂的画面，很多游戏就是基于 Canvas 开发的。

让 AI + Canvas 生成一张海报页面，提示词如下：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

成品效果还不错，AI 还顺手生成了下载海报图片的按钮：![1748421121147-cec5fbe9-c304-42af-add2-c7986fdec704.png](img/b46c1400f4a05077d21aa4f0450cc0b6.png)

再画一个高大上的网络性能监控仪表板，提示词可以这样给：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

生成的效果相当炫酷，作为技术演示或 PPT 素材完全够用：![image.png](img/05825952e578bd99d1b7855d4ab3c7d8.png)

### 三、思维导图：AI 一键生成还能编辑

学习和工作中梳理知识，思维导图是很好用的工具。AI 能快速生成精美导图，并导出为专业思维导图软件支持的格式，方便后续继续编辑。

我平时用得比较多的是 XMind，支持的样式和主题很丰富。

让 AI 生成一段 XMind 格式的导图代码，提示词如下：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

效果很不错，还可以在 XMind 里继续换主题、调样式，由于图片太长，先给大家看一部分：![1748421899721-db05c840-44ac-439e-bfd3-a012a3631298.png](img/400f1cb35064e1d8a4b1665588265250.png)

不过我其实更推荐让 AI 生成 Markdown 格式的思维导图，因为通用性更强，在各种文档工具里都能用。提示词这样给：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

AI 会输出一段 Markdown 文本：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

把这段 Markdown 直接导入 XMind，一张结构清晰的思维导图就自动成型了：![1748422118001-752df2f4-d369-46b8-8e16-cd96191d554f.png](img/66a8b11cb7cf950f4d159d253c3ed2ea.png)

### 四、专业绘图工具：AI 打底稿，人工做精修

AI 和专业绘图工具配合，才能发挥 1+1 > 2 的威力。

我常用的绘图工具是免费开源的 draw.io，自由度极高，支持多种格式导入导出，图形库和模板非常丰富。遇到复杂图片时，先让 AI 生成 draw.io 格式的 XML 代码，再导入 draw.io 二次编辑，作图效率能提升一大截。

举个例子，让 AI 给[编程导航](https://www.codefather.cn)原创项目教程生成一张学习路线图：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

AI 生成的 XML 代码直接复制出来：![image.png](img/cab7716e8e3823a567f9dcf4d27c401b.png)

粘贴到 draw.io 中，一张像模像样的路线图马上出现：![1748422763122-ee6bcc1a-64cf-4d4d-ad19-6add7ee0706d.png](img/44d465033233106958ac418cd437d103.png)

之后还能导出成图片、PDF 文档，甚至 HTML 网页：![image.png](img/49b9f9848990877d55cd3f6ff63bcb4b.png)

再来一张更复杂的架构图。让 AI 根据我的《亿级流量点赞系统项目教程》生成对应架构图，提示词如下：textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy ```

```

AI 生成的成品在这里：![image.png](img/439dc65942c7f7c360162baef8146b67.png) 这种图要是纯人工画下来，半条命基本就没了。

不过话说回来，AI 偶尔也会翻车：元素排版错乱、位置对不齐的情况并不少见。这时候就得靠人工调整，改起来工作量未必小。所以，AI + draw.io 看起来最强大，真正使用时还是要根据图的类型和复杂程度，选择最合适的方法。

### 五、Emoji 绘图：轻松整活

最后聊点轻松的。用 Emoji 表情也能拼出简单的示意图，非常适合创意玩法。它不追求严谨和专业，更多是趣味和整活，偶尔用来表达思路倒是挺有意思的。

# AI绘图的4个实战技巧，让出图效果瞬间专业起来

谈到AI画图，很多人觉得只要会描述就能搞定。不过真上手后会发现，AI画出来的东西常常是“抽象派”。其实，从入门到进阶是有方法可循的。下面我就结合实例，一步步带你把AI调教成绘图高手。

## 从简单示例认识AI绘图

以最简单的文本绘图为例，我把一段绘图提示词发给AI：

```

```

它很快返回了一张效果图：

```

```

换一种指令风格，生成的东西就有点“意识流”了：

```

```

还可以尝试用Emoji拼出微服务架构图，理想效果是下面这样的：

```

```

而AI实际交出的答卷，抽象得让人直呼“看不懂”：

```

```

类似地，大家还可以试试字符画绘图。大胆发散思路，好好“压榨”一下AI的创造力吧。

## 让AI画得更专业：四个进阶技巧

基础玩法掌握了，接下来分享四个能显著提升出图质量的进阶操作。

### 技巧 1、给AI一张参照图，让它照着画

看到一张很满意的图，想不想生成同款？直接把图片发给AI，请它模仿着做就行。例如我想仿照一张系统架构图来重新绘制，这种需求用 draw.io 就很方便。示例提示词如下：

```

```

在 Cursor 中运行：

![1748424661404-2d3fbd7d-a563-4ef7-97c1-3bf82bc6fbf1.png](img/0bff10c49b9105f3e2d490df74f5c8ad.png)

出来的成果如图所示，相似度还挺高吧？

![image.png](img/b85a0bb03fad868ca5d4aa06b70b1248.png)

### 技巧 2、截图配标注，精准指路

如果AI生成的效果有不到位的地方，别急着重新生成。先用截图工具把图截下来，用红圈圈出需要调整的位置，再配合文字指令发给AI，它就能明白要改哪里。比如我给下面的架构图做了标注：

![image.png](img/311e2d53a83eb750d908bd0ef5404e3f.png)

把标注图和修改Prompt一并交给AI：

```

```

修复后的效果如下：

![image.png](img/c09343f7548513ee9615a4294c781733.png)

可以看到大多数问题都处理好了。缺点也很明显：AI会把整张图重新绘制一遍，每次都要等上不短的时间，运气不好时反复沟通真的累人。

### 技巧 3：预设系统规则，稳定输出专业图

出图质量很大程度上由提示词决定。想稳定生成专业级图像，给AI设置一套系统规则会很有帮助。以Cursor为例，我们可以添加项目级别的Rules，让AI始终遵循这套绘图规范。下面是一份可复用的架构图绘制预设：

```

```

进入Cursor的Rules配置页，新增一条规则：

![image.png](img/cbfb117713ff09249ebc39903b3bb2ba.png)

把预设填进去后，可设成每次对话自动生效，也可以像我的做法一样，改为手动按需启用：

![1748426020674-a7e0a142-5667-4cdc-a263-2789b395edb6.png](img/9ab6e61ef56a6f9ba6b073fc7c5338ed.png)

和AI对话时提一下Cursor Rules，它就会严格按规则生成图像，输出自然更专业、更统一：

![image.png](img/9ebba23e59e8ecb99349e0635efbf6dc.png)

实际效果长这样，是不是已经像模像样了？

![image.png](img/e95bb780d8a1a3ab452cf6fea23f2a1d.png)

### 技巧 4、组合生成，最后择优录取

不确定哪种画法效果最好？索性让AI同时用多种方案各画一版，选最满意的留下。示例提示词如下：

```

```

不过这个技巧了解就好，真正用起来生成速度会慢不少，成本也比较高。

## 写在最后

看到这里，AI绘图的常见套路你应该都掌握了。从基础的文字绘图到复杂的动态图表，AI都能轻松应对，不仅大大节省了时间，也让“画得丑”成为过去式。如果觉得本期内容有用，别忘点赞、收藏、分享给更多朋友。学编程、对AI感兴趣的话，欢迎关注鱼皮；大量AI知识和实用教程都收录在免费开源的AI知识库中，希望能帮到你，入口放这里了：

![image.png](img/459a573803bc3cf86bd56c5dfb459966.png)