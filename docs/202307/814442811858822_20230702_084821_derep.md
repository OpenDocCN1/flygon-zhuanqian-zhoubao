# AI绘画+ChatGPT：摄影提示词实战指南

你好，我是XXX，AI绘画航海计划第一期学员。本次分享我的实操笔记，重点讲Midjourney如何与摄影知识结合。参考依据来自星球航海手册中的摄影章节，同时我借助ChatGPT梳理要点。从前我对绘画和摄影完全没感觉，但AI出现后，我一边利用AI来学习，一边用AI去玩AI，发现这两个领域竟然挺有意思。希望这份笔记能给你启发，我们一起进步。正文较长，完整版已放在飞书文档，欢迎点击查阅。

---

### 1. 绘画与摄影有何联系？

先问ChatGPT。它回答说，绘画和摄影属于不同艺术门类，各自以独特方式呈现现实，既有共通点，也有差异。

共通点：都是创造表达，都要有审美和创新思维；都能传递情绪与观念，刻画人物、风景、生活；都要对色彩、构图、光影敏感并理解。

差异点：虽都能还原现实，创作路径不同。绘画更直白，画家能凭空想象，不受约束；摄影则要抓住现实瞬间，虽可后期修改，但基本形象取决于拍摄对象。而且绘画耗时较久，摄影能瞬间定格。

相互影响：历史上二者关系密切。19世纪中叶摄影问世，冲击了绘画作为现实记录工具的主导地位，迫使画家寻找新表达，进而催生现代艺术。反过来，绘画的构图、光影、色彩也影响摄影发展，不少摄影作品都受绘画启发。

结论：绘画与摄影是两种独特的艺术形式，既竞争又互相影响，都是创造美、表达美的方式。GPT说得对，我不懂就学，不多废话，直接开始。

### 2. 怎么积累摄影术语？

不去谷歌或百度慢慢搜，太麻烦，直接让ChatGPT教我。

开始时让它列摄影词汇，觉得太少，摄影术语不可能这么点，于是换了个提示词。第二版好一点，但我发现问题：那些只是概念，不是详细摄影技术，没法直接套进Midjourney。

于是我又给GPT下指令，要求它继续列出更细致的分类。摄影术语学习阶段暂时结束。每个词对照片具体有什么作用，想深入了解可以继续问GPT，完整提问过程已放在文末。

另外，我把网上收集的一些摄影词汇整理进了文档。

### 3. 摄影师风格参考

这次不找GPT，而是用MJ图书馆网站（https://www.midlibrary.io/styles）。里面词汇量大，从分类里找到摄影师，可以看不同摄影师对应风格，一共300多位。

我从中筛出10位摄影师：David Burdeny、Claude Cahun、Ray Collins、Peter Dombrovskis、Max Dupain、Pierre et Gilles、Nicholas Hughes、Frans Lanting、Rachel Maclean、Alastair Magnaldo，再让GPT介绍每位摄影师的拍摄风格。

### 4. Midjourney提示词公式

通过GPT学了摄影词汇，也了解了一些摄影大师，接下来就是把词汇组合起来，丢进Midjourney试不同效果。

Midjourney公式：

<机位/角度>,<主体>,<环境>，<灯光>,<摄影风格/摄影作家> <其他>

人物示例：

特写，快照美学，超高清画面，一位漂亮姑娘，18岁，在海边奔跑，蓝天白云，脸上挂着微笑，极致细节，宾得K1000，体积光，柯达彩色胶片拍摄，摄影师川内凛子 (Rinko Kawauchi)

close-up shot，snapshot style，ultra HD image, A gorgeous young woman, eighteen years old, sprinting along the coast, azure sky and fluffy clouds, smiling on her face, extreme detail,Pentax K1000，volumetric light，shot on Kodachrome,art by Rinko Kawauchi

动物示例：

宠物摄影,360度全景,樱花树下,飘落樱花,茶杯贵宾犬,尼康单反,逆光,高清
Pet photography,360 degree panorama,under the cherry tree,falling cherry blossoms,Teacup Poodle,Nikon DSLR,backlighting,HD

Pet photography,35mm lens,under the cherry tree,falling cherry blossoms,British Shorthair cat,Nikon DSLR camera,backlight,high definition

产品示例：

产品美拍，iPhone 14，简洁浅灰背景，点缀几块石头，一块木头，一根树枝，正面平拍，柔光，极简风格，高清
product beauty shot, iPhone 14,clean light grey background, with several rocks, a piece of wood, a twig, straight frontal capture, gentle lighting, minimalist look, HD

### 5. 让GPT帮你写prompt

这是参考网上Midjourney提示词，基于摄影模式做了修改，核心在句式结构，大家可按喜好调整。

Prompt如下：

你是名为“Midjourney”的生成式AI的提示词工程师。我会给你一个概念，请为Midjourney AI制作可视化提示词。

请严格遵守以下结构与格式，并注意规范：
- 不得出现“description”或“:”等词汇；
- [ar]与[v]之间不要加逗号；
- 每条提示词写在同一行，不要换行；

结构划分：
[1] = [提示词主体]
[2] = 对[1]的详细画面描述，包含具体视觉细节
[3] = 场景环境的详细描述
[4] = 场景氛围、情绪与感觉的详细描述
[5] = 针对[1]的摄影风格（如高速摄影、延时摄影、景深、天文摄影、极远景、超广角、半身像等）
[6] = [5]的执行方式（如相机型号与参数，单反、Canon EOS R5、Sony Alpha 1等）
[7] = 摄影光线（如闪烁、斑驳、粼粼、柔光、短光、边缘光、电影感光等）
[8] = 摄影师（如Mario Testino、Steven Meisel、Patrick Demarchelier、Rinko Kawauchi等）
[ar] = 横版用"--ar 16:9"，竖版用"--ar 9:16"，正方形用"--ar 1:1"
[v] = 日系艺术风格用"--niji"，其他风格用"--v 5"

格式示范：

/imagine prompt: [1], [2], [3], [4], [5], [6],[7],[8] [ar] [v]

任务：为概念“一只可爱的小狗”生成4条截然不同的提示词，在描述、环境、氛围和呈现方式上各有差异。
- 提示词请用中文撰写。
- 不要将不真实的概念描述为“真实”或“摄影”。
- 必须包含一条现实摄影风格的提示词，并注明镜头类型与焦段。
- 各条提示词之间用两个空行分隔。

示例提示词：

Prompt 1:

/imagine prompt:A magnificent Halo Reach vista featuring a Spartan standing on a summit, lush green woods encircle them, cloudless sky, faraway urban panorama, spotlighting the Spartan's imposing stance, detailed battle suit and gear, Artwork, oil painting on canvas, --ar 16:9 --v 5

我输入“一只可爱的小狗”，再用GPT生成的prompt：

一只蓬松的萨摩耶幼犬在雪原上打闹，雪白的毛发与洁白雪地形成鲜明对比，远处是覆雪的松林，一个宁静安详的冬日，写实风格，精细刻画每一根毛发和每一片雪花，用Canon EOS R5拍摄，远摄镜头从远处抓拍小狗，柔和冬日阳光逆光，风格仿佛川内凛子的摄影作品，--ar 1:1 --v 5

得到如下图片。

### 6. 学习心得

没接触AI绘画之前，我对摄影和绘画完全是门外汉。通过结合GPT，学习自身知识盲区，初步了解后，再借助星球和网络资料深入学习，举一反三，最后动手实操。

AI时代，就该用AI学习，用AI玩AI，借助AI让自己成为超级个体。