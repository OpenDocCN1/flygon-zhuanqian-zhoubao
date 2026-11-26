# NotebookLM 制作 PPT 实战全指南

我是 sky 陈天，新手家长，同时也是 AI 企业培训讲师、AI 办公效率顾问，以及 AI 赚钱企业培训行动营的首席教练。

最近我用 Google NotebookLM 制作了超过 70 页的 AI 营销主题演示文稿，并在两场商业分享中使用，效果超出预期。客户反馈，这套幻灯片完全不像 AI 生成，反而有专业设计师操刀的信息图感。

![](img/f5752355bc98449cfc234cda2890964c.png)

我钻研 AI 制作演示文稿已经将近三年。市面上的主流工具我基本都体验过，Gamma、KIMI、AIPPT、通义、讯飞、天工、文心一言等，涉及的产品不下二十款。我之前 AI 工作流课程中的 500 多页 PPT，全部出自 Gamma。曾经我以为 Gamma 已经是该领域的顶峰，没想到后来被 NotebookLM 赶超。

上个月，Google 将 Nano Banana Pro 接入 NotebookLM，AI 制作 PPT 迎来质变。制作逻辑发生了根本转变：不再是"AI 填充内容 + 套模板"，而是"AI 直接绘图生成 PPT"。每一页都当作独立设计稿来制作，模板不重复，视觉辨识度极高。比如，我可以把整套 PPT 包装成哆啦 A 梦风格。

![](img/9b816e01686b3bb2b15e7bbbe8bc4d45.png)

也可以换成疯狂动物城风格。

![](img/ea452ab9038acad81a042839aa468cc5.png)

基于我制作六百多页 PPT 的实战积累，本文系统梳理如何用 NotebookLM 制作 PPT，并逐一拆解实际操作中可能遇到的问题及解决方案。内容涵盖：

1. 从账号获取到最终导出的完整流程；
2. 制作上百页 PPT 的实战心得；
3. 出现错别字时的四种修复思路；
4. 几种常见 PPT 风格，以及如何锁定你想要的视觉风格；
5. 超长 PPT 制作技巧（一次只能生成十几页，如何破解）。

这应该是目前全网最全面的 NotebookLM 生成 PPT 教程，建议收藏并转发。

## 一、完整制作流程：从注册到导出

### 账号获取

NotebookLM 是 Google 推出的 AI 知识管理工具，使用前需要 Google 账号；身处国内的朋友，还需要借助🪜工具才能正常访问。

![](img/a298f33703f792409f349f5e1dae8651.png)

入口网址：notebooklm.google.com

NotebookLM 基础功能免费，但生成 Slide Deck（幻灯片）和 Infographic（信息图）有次数限制，且免费档位出图较慢、效果一般。我的建议是：直接在某鱼入手一个 Gemini PRO 账号，一年大概八十多元。Gemini PRO 账号与 NotebookLM 账号互通，均可使用。

### 创建笔记本

![](img/a08196df2fdd594c92c097bc6eb4f270.png)

登录后，点击「Create new」新建笔记本，并为其命名。例如，若要制作 AI 营销趋势的 PPT，可以将其命名为"AI 营销趋势分享"。

### 上传素材（关键步骤）

你上传的素材和文本，直接决定了 PPT 的内容质量。

![](img/e54c41fb0fe7917b51a77971864e0340.png)

NotebookLM 支持以下格式：

1. PDF 文档：研究报告、白皮书、电子书皆可
2. Google Docs：可直接从 Google Drive 导入
3. 网页链接：粘贴 URL，系统会自动抓取内容
4. YouTube 视频：粘贴视频链接，提取字幕
5. 纯文本：直接复制粘贴

不过，这里有个不少人不知道的关键技巧：直接丢入素材让 AI 生成 PPT，效果往往不够理想，因为 AI 需要自行理解和组织内容，结构可能与你的预期不符。

我的做法是：先让 AI 生成完整的演讲逐字稿，再用逐字稿去生成 PPT。

具体流程如下：

**第一步：用 AI 生成演讲逐字稿**

将素材喂给任意 AI 工具，让它撰写一份完整的演讲逐字稿。

![](img/4420f301832adee4f0552cbe6dd01211.png)

提示词可以这样写：

你是一个逐字稿撰写专家，请根据以下素材，帮我写一份 XX 主题的演讲逐字稿。

要求：

1. 分成 X 个章节，每个章节 3-5 个要点
2. 每个要点有清晰的标题和 2-3 句解释
3. 语言风格：内容专业且要口语化
4. 总时长约 XX 分钟

素材如下：

[粘贴你的素材]

**第二步：把逐字稿粘贴到 NotebookLM**

将写好的逐字稿复制下来，直接粘贴到 NotebookLM 的素材区。选择「Paste text」，把整份逐字稿作为一个 source 上传。

![](img/360ca45a58bdf2429c51be2f3a04905d.png)

**第三步：生成 PPT**

这时候再生成 PPT，出来的内容就会严格按照你的逐字稿结构，与预期高度一致。我那 70 页的 PPT 就是这么做的。先花 30 分钟用 AI 把逐字稿写好、改好，确认内容无误，再丢进 NotebookLM 生成。

这样做的好处是：你对内容拥有完全的掌控权，AI 只负责视觉呈现。

### 生成 Slide Deck

素材准备好后，记得勾选要生成的素材，然后在右侧找到「Studio」面板，点击「Slide Deck」。

![](img/45d0914a85b2ddb59d6c486adce80da5.png)

点击旁边的铅笔图标，进入自定义设置：

![](img/032917f370228635034641a7db9c08bd.png)

**Format（格式）：**

1. Detailed Deck：详细版，每页内容更丰富，适合阅读型 PPT
2. Presenter Slides：演讲版，每页内容更精简，适合现场演示

**Language（语言）：**

1. 选择你想要的输出语言
2. 直接选中文即可

**Custom Prompt（自定义提示词）：**

1. 这里可以输入你想要的风格。如果不填，生成的 PPT 质量可能不够高，随机性也会大一些。
2. 比如我做哆啦 A 梦风格的，就是用这个提示词："我想请你根据我的这个文件创建出一个哆啦 A 梦讲解整个 AI PPT 生成课程的 PPT，要用哆啦 A 梦的风格去讲，大概 15 页"

设置完成后，点击「Generate」，等待生成。

生成时间大约 3-10 分钟，视素材量而定。好消息是，你可以继续在笔记本里处理其他事情，它会在后台运行。

### 查看和导出

生成完成后，可以下载为 PDF 文件，也可以直接在网页中放映。

![](img/5cf530e9978e02a3b1fff653fa7197e5.png)

## 二、生成后发现错别字？4种修改方法

NotebookLM 制作出的 PPT 视觉效果不错，但存在一个明显问题：文字偶尔会出现乱码，某些字看起来就有误。问题是，它是图片形式，修改起来非常麻烦。

![](img/bef6141668ce75c3562b64e12990cd50.png)

那该如何解决呢？

NotebookLM 目前仅支持导出 PDF，无法直接编辑。我把市面上可用的方法都尝试了一遍，总结出四种方案，适用于不同场景。

### 方法一：PDF 转 PPT 工具

将导出的 PDF 转换为可编辑的 PPTX 格式。

**操作步骤：**

1. 从 NotebookLM 下载 PDF
2. 在 WPS 中点击"PDF 转 PPT"

![](img/c6fc40584104a578abcf0267051b0173.png)

![](img/8a5922baca6d9c0b39708d22b26c308e.png)

转换完成后可能会出现较多错别字，直接点击"审阅"下的"校对"，进行多次自动修复即可。

![](img/4604426ca001b330e165c01c3728c018.png)

选择"通用校对"。

![](img/c2d6e36d0f01c687b7cbce4e5d1daf15.png)

然后一键替换掉错别字。

![](img/240b9f5fde934eba66c6b4291511f4aa.png)

最后，手动删除右下角的 NotebookLM 水印。

![](img/1199657820709ee467ec031460053cbb.png)

转换后的 PPT，文字会被识别为文本框，可以编辑，但复杂的图形元素可能仍是图片形式，无法修改。

我也遇到过一个问题：如果 AI 生成的文本大批量乱码，修改起来非常麻烦。

因此，如果 AI 生成的内容乱码较多，**建议重新生成一个版本，选择乱码较少的那一版**，再进行修改，否则后续的修改工作将会极为繁琐。

### 方法二：用 Lovart 编辑图片中的文字

这是一个更灵活的方法，尤其适合只需修改几个字的情况。

Lovart（lovart.ai）是一款功能强大的 AI 设计工具，网址：https://www.lovart.ai/zh。

它提供【编辑文字】功能，可以识别图片中的文字，并单独对文字部分进行修改。

**操作步骤：**

1. 打开 lovart.ai，新建项目。

![](img/9e81ccd4363d7e05468fa4386bb764d8.png)

2. 将 NotebookLM 生成的 PPT 页面复制或导出，注意是单张图片，而非整个 PDF。

![](img/4c908953d2d8be5ad00f445f477e5759.png)

3. 选择"编辑文字"功能，系统会自动识别文字。

![](img/023e61728639bc4a09f4b882c0a34913.png)

4. 直接修改文本框中的文字，修改完成后点击【应用修改】，稍等十秒钟，系统会重新生成一张图片。

![](img/e38de9d23fd391b4e7b1302fe814f4e4.png)

适用场景：只需改动 1-2 个字或数据，且希望保留原有设计风格。

特别提醒：如果文字大面积乱码，用这种方式修改依然会出现乱码。因此，当某一页全是乱码时，建议使用第三种方法。

### 方法三：用 AI 重新修复生成

此方法特别适合处理大批量文字模糊，或想要去除水印的情况。

**操作步骤：**

1. 复制需要修改的 PPT 页面。

![](img/a42d5c0de189560a1ac31daf1f1e126f.png)

2. 打开 Lovart、Gemini Pro 或任何支持 Nano Banana Pro 的工具（国内的 Seedream 4.5 也可以），上传截图，并添加以下提示词：

完全复刻这张图片，只提升文字清晰度和去除右下角水印，确保中文字体不变形不乱码，保持所有内容布局和图标与原图完全一致。4K

![](img/6d036e1af847fec8d02510bdcabbe545.png)

AI 会重新生成一张几乎一样的图，但文字更清晰，水印也被去除了。

![](img/f3f59dadfce256b954629b318fc39518.png)

适用场景：文字大面积模糊、想去水印、想提升整体清晰度。

除了这三种方法，还有更好的办法吗？还真被我发现了一个。

### 方法四：Windows 智能圈选（Windows 用户专属）

这个方法是在📕上看到的，由博主 @brucevanfdm 分享，Windows 用户可以尝试。

**操作步骤：**

1. 安装微软电脑管家（Microsoft PC Manager）
2. 打开 PPT 的 PDF 页面
3. 使用电脑管家中的「智能圈选」功能

![](img/2803b31994ea295207a543307aaabde4.png)

圈选后，系统可自动将图片内容转换为可编辑的 PPT 格式。

此内容暂时无法在飞书文档外展示。

视频来源：📕或 X 平台 ID：@brucevanfdm

此方法的优点是无需额外的在线工具，直接在本地即可完成。

适用场景：Windows 用户，想要快速将图片形式的 PPT 转换为可编辑格式。

最后，我整理了一张四种方法的对比表，供大家根据自身情况选择：

PDF转PPT：适合改动多处内容，优点是全面可编辑，缺点是复杂图形可能变形；
Lovart：适合修改 1-2 个字，优点是保持原设计，缺点是需要逐页处理；
AI 重新生成：适合去水印、提升清晰度，优点是处理大批量内容，缺点是可能有细微差异；
Windows 智能圈选：适合快速转换，优点是本地操作，缺点是仅限 Windows。

我的建议是：小规模修改用 Lovart，大规模改动用 PDF 转 PPT，去水印用 AI 重新生成，Windows 用户可以试试智能圈选。

## 三、常见 PPT 风格 + 如何固定你想要的视觉风格

NotebookLM 生成的 PPT 默认采用其自身风格，但在实际工作中，我们通常需要特定的视觉风格。为此，我整理了几组常用的风格提示词，直接复制粘贴到 Custom Prompt 框中即可。

1. 极简商务风

![](img/377ed6ac7f42fff7b4f88445416ecf82.png)

特点：大量留白，黑白灰为主，点缀一个强调色，适合正式商务汇报、投资路演。

Design professional minimalist slides featuring ample whitespace and a clean visual hierarchy. Apply a restrained color scheme: white backgrounds, charcoal gray text, and navy blue as the sole accent color. Use modern sans-serif typography, pairing bold headlines with light body copy. Each slide should convey one key message. Incorporate simple geometric shapes and thin lines as subtle decorative details. When imagery is required, use high-quality photography in muted, desaturated tones. Keep whitespace at approximately 60% throughout all slides.

2. 科技未来风

![](img/62a61b9f960653be6156d2e8e78a19ee.png)

特点：深色背景，蓝紫渐变，几何线条，数据可视化，适合科技公司、AI 主题、产品发布。

Craft futuristic tech-style slides using dark backgrounds (#0a0a0f or deep navy). Apply electric blue (#00d4ff) and purple (#8b5cf6) as accent colors with subtle gradient effects. Include geometric patterns such as circuit-like lines, hexagonal grids, glowing nodes, and connection lines. Typography should be sleek and modern, conveying a tech or digital feel. Add data visualizations with neon glow effects. Incorporate subtle particle effects or abstract digital elements in the backgrounds to evoke a sense of innovation and cutting-edge technology.

3. 活泼创意风

![](img/4c64efc24fea881dbb8cf65ec3f8bfed.png)

特点：高饱和度色彩，手绘元素，不规则形状，适合创意提案、品牌营销、年轻受众。

Design vibrant, energetic slides using bold saturated colors: coral pink, electric yellow, turquoise, and bright orange. Add playful hand-drawn elements such as sketchy borders, doodle icons, brush stroke textures, and organic blob shapes. Combine playful display fonts with clean sans-serif body text in your typography. Include fun illustrations and cartoon-style graphics. Layouts should feel dynamic and slightly asymmetrical. Decorate with confetti, stars, or abstract squiggles. The overall mood should be optimistic, youthful, and engaging.

4. 信息图表风

![](img/452b5a12e94f71acc3eb0b083a4033cd.png)

特点：数据可视化，图标丰富，流程图，对比图，适合数据报告、行业分析、复杂概念解释。

# AI PPT 实战全攻略：风格提取、长文档拆分与工具推荐

把复杂信息变成一眼就懂的视觉故事，可以尝试信息图风格的幻灯片。配色建议控制在 4～5 色：选一种主色，搭配两种辅助色，再加一种强调色来突出重点。页面里要多放原创图标、象形图和寓意插画。图表种类要丰富，饼图、柱状图、时间轴、流程图、对比表格、流程示意图都要覆盖。还可以用视觉隐喻，把抽象概念具象化。字体采用粗体，方便快速扫读，并建立清晰的大小阶梯。每一页都要讲完整一个视觉故事，文字少一点，让图像和图表承担主要表达。

1. **疯狂动物城风格**

![](img/0c44559326f4be037bdbd8f6cdbccf74.png)

风格亮点：迪士尼级 3D 动画质感，拟人动物角色，现代城市背景，色调明亮温暖，适合团队分享、企业文化宣传、轻松主题汇报。

这是对应的英文提示词，已实测可用。

1.  **哆啦A梦风格**

![](img/49b58cca10ae683fc9ead57c5454a79c.png)

风格亮点：日系手绘动漫美学，以蓝白配色为主，线条可爱圆润，充满童趣与想象力，适用于教育培训、创意分享、科技产品介绍。

这是对应的英文提示词，已实测可用。

这两个 IP 风格制作的幻灯片辨识度很高，尤其适合打破沉闷、营造轻松气氛的场景。我曾用《疯狂动物城》风格做过一份团队复盘 PPT，效果不错，大家都觉得挺有趣。我实测过这六组提示词，效果都不错。你可以按需微调，比如换主色调、改某个细节元素。

### 如何固定和提取你想要的风格

如果你手头有公司品牌规范，或者某个 PPT 风格让你很喜欢，想让 NotebookLM 模仿，我准备了一套风格提取方法。

**操作步骤：**

**第一步：准备参考图**
收集 5～6 张你喜欢的 PPT 截图或设计稿。可以是：

1.  你公司之前做得好的 PPT 页面
2.  网上看到喜欢的设计风格
3.  Dribbble、Pinterest 上的灵感图

**第二步：用 AI 提取风格**
把这些图上传到任意 AI，使用下面这个提示词：

请分析这几张图片的设计风格，按以下维度提取特征：

1\. 色彩体系：主色、辅助色、强调色的具体色值或描述

2\. 版式布局：信息层级、留白比例、对齐方式

3\. 字体风格：标题/正文字体类型、大小比例、粗细对比

4\. 图形元素：图标风格、装饰元素、边框特点

5\. 图片处理：照片风格、滤镜效果、裁剪方式

6\. 整体调性：专业/活泼/极简/科技感等关键词

最后，把上述分析总结成一段英文提示词，格式如下：

"Create slides with \[风格描述\], using \[色彩描述\], featuring \[版式特点\], with \[图形元素特点\]..."

这段提示词可用于 NotebookLM 的 Slide Deck 生成功能。

**第三步：应用到 NotebookLM**
把 AI 生成的英文提示词复制到 NotebookLM 的 Custom Prompt 框里。

**实际效果：**

举个例子，我上传了几张极简商务风的 PPT，AI 生成了这样的提示词：

![](img/197c60ad038e84deb326036dff886b19.png)

（这是 AI 生成的英文提示词示例。）

将这段放入 NotebookLM，生成的 PPT 就会向这个风格靠拢。
这并非 100% 精确复刻，却能让输出更贴近你想要的风格。多试几次，调整提示词，效果会越来越好。

## 四、长PPT怎么做？（一次只能生成十几页）

这是不少人遇到的问题：NotebookLM 一次只能生成十几页 PPT，但我要做的是 70 页的长 PPT，该怎么办？

我的办法是：把文档拆分，分段生成，最后合并。

具体操作：

**第一步：把逐字稿按章节拆分**
假设你的逐字稿有 5 个章节，就拆成 5 个独立文档，怎么拆？按每个部分大约 15 页来拆。也就是说，每个文档对应大约 15 页的 PPT。

**第二步：每个章节单独创建文件**
在 NotebookLM 里新建 5 个文件，每个文件只上传对应章节内容。

![](img/f05ea2a4719d03da1bb8cecc300ded4e.png)

**第三步：分别生成 Slide Deck**
每个笔记本分别生成 PPT，并锁定风格，这样每个章节都能得到完整的十几页 PPT。

![](img/f39905fe83919c677471d38090d448df.png)

**第四步：合并 PDF**
把 5 个 PDF 下载下来，转成 PPT 后合并成一个完整的 PDF。

**关于风格一致性的问题：**

你可能会担心：分开生成，每一部分风格会不会不一样？

解决办法是：**在每个笔记本的 Custom Prompt 里使用完全相同的风格提示词。**

比如都写：“采用极简专业风格，海军蓝与白色配色，简洁无衬线字体，留白充裕。”

这样生成出来的 5 个部分，风格就比较统一。

我做 70 页 PPT 时，拆成了 4 个部分，每部分 15～20 页，最后合并起来。

整体风格会比较统一，**但要做到完全一致有点难**，就得对提示词做非常精准的调整。

## 五、国产 AI-PPT工具推荐

最后可能有小伙伴会问，我现在用不了国外的 NotebookLM，有没有类似的国产工具可以替代？

我也试了几个：

1、秘塔：https://metaso.cn/
Meta AI 调用的是 nano banana pro 模型，**而且还是免费的（免费的还挑什么？）。**

目前看起来效果还不错，但它的入口是在“学点什么”，可以当作一个替代方案
具体教程：https://mp.weixin.qq.com/s/CijVsVvj_MhyF6iezbO0Jg

![](img/2bb1f64a9f5b1a230e6a7562d66c441c.png)

2、扣子空间：https://www.coze.cn/space-preview

![](img/1991523993efb640e5c6d4a786c7541b.png)

**这个产品也是免费的**，扣子空间用的是国内 seedream4.5 模型，测试下来中文乱码比较少，但审美一般。

3、天工：https://skywork.ai/

![](img/b4fd985ee5394416b95ddd87c9f0f667.png)

天工最近接入了 nano banana pro，不过需要付费，所以我还没试，但如果实在用不了国外模型，可以测试一下。

**最后聊聊我的感受。**

我主业是 AI 企业咨询与培训，手头要制作大量 PPT。自 23 年起，我就开始钻研如何用 AI 提升制作效率。

让我颇感“恐怖”的，是 AI 迭代速度实在太快。

过去一年，我的这套工作流框架基本保持不变：

**锁定目标与受众 → 由 AI 撰写大纲 → AI 生成内容 → 人工润色内容 → AI 生成 PPT → 细节精修**

不过随着 AI 不断进化，每一个环节的准确率都大幅提高，成品的精美程度也明显提升。

去年我准备一场一小时的分享，可能要花上两天。

而此次制作 70 页的 PPT，从撰写逐字稿到最终输出，我只用了 3 个小时。客户看到成品，还以为是找了设计师。

因此我的感悟是：**AI 工具日趋成熟，而对我们而言，更重要的是把工作流拆解清楚、实现 AI 化。**

眼下 AI 可能只能打 60 分，但随着升级迭代，恐怕用不了多久，产出就能达到 90 分。

这也是我一直强调 AI 工作流思维的原因——**工具会更迭，但工作产出和方法论不会变。**

与其不停追逐新工具，不如把自己的 AI 工作流打磨得更好。

最后，我希望这篇会是我写的最后一篇 PPT 教程。

因为再过半年，我们可能真的不需要再学如何制作 PPT 了。“言出法随”的 PPT 时代，或许很快就要到来。

倘若那一天真的来临，更值得我们思考的是：

**剥离掉华丽的包装和外衣之后，我们的观点（Point）究竟是什么？是不是真的有力量（Power）？**

毕竟，PPT 的全称是 PowerPoint。

如果这篇分享对你有帮助，欢迎点个赞和在看，你的喜欢是我持续更新的最大动力。

我是 sky 陈天，咱们下期再见！