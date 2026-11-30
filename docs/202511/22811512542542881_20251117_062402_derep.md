# ﻿# AI编程让微课“活”起来，课堂互动真正有效

大家好，我是XXX，一位80后宝妈。2025年5月，在家人的引荐下，我进入了赚钱学习社群。

起初，我刷到盖子老师的精华帖《从小白到带家人组建AI代写团队，半年实现月入3W+》，身为宝妈的我深受鼓舞。随后我主动联系了盖子老师，又在武汉的线下聚会中见到了本人。盖子老师为人真诚，在他的指导下我开始钻研微课制作，把社群里学到的AI技能派上用场，很快就达到了接单要求。那时正好是产假的最后一个月，我轻轻松松就挣到了五位数。

前不久，龙哥在知识星球发布了《AI洞察19：AI教育微课红利》，我对他这个判断深信不疑。国家正在大力推进“人工智能+”行动，几乎覆盖所有领域，教育这个重要赛道自然也不例外。我自己正是通过AI教育微课代创作，实现了副业从零到一的突破。

今天，我想跟大家分享我在微课制作中遇到的卡点，以及最近刚打通的用AI编程赋能微课课件的经历，希望能帮到更多想要入局微课赛道的朋友。正文较长，详情请移步飞书阅读。另外，12月的赚钱行动营据说会有微课方面的福利，大家可以拭目以待。#AI写作# #赚钱好事# #AI编程# #复盘# #变现#

一、创意遇上天花板：教学构想为何难以落地

一）最初的卡点：教学创意 vs 技术限制

这一切始于一位初中语文老师的合作邀约，目标是一个AI赋能教学的比赛案例。我交上了自己觉得不错的教学设计初稿，老师的反馈让我又是兴奋又是犯难：

“设计挺好，但我想让课堂互动更有‘AI感’——比如，让学生亲手动手的古诗游戏，或者能让他们穿越回去、感受诗人创作心境的沉浸环节。”

我秒懂她的意思，但随即警铃大作。她要的不是PPT里飞进来的动画，也不是希沃白板上简单的拖拽分类，而是带有智能反馈的交互逻辑，以及能动态生成的沉浸体验。

常规的PPT、Focusky、万彩动画，动画多为“预设路径”，学生点哪里出哪里，全在设计者预料之内。想要随机打乱诗句让学生重新排序，或根据学生选择动态生成不同意境画面，这些“活”的交互，它们做不到。

希沃白板的互动组件是“标准化模块”，就像固定积木，而老师想要的是与《春望》诗意深度绑定的定制化交互，这已经超出了模块库能覆盖的范围。

那一刻我明白了：问题不在于老师要求太超前，而是我们的课件制作工具箱该升级了。教学正在从“视觉刺激”转向“沉浸式体验”，我们必须寻找新的生产力工具。

二、技术选型：我在“AI+互动课件”上的摸索笔记

下定决心迎难而上之后，我开始了一段密集的技术调研，这实际上是一个不断试错、不断排除的过程。

一）第一站：榨干传统工具

我先试图把现有工具压榨到极限，用PPT触发器搭复杂判断流程，用万彩动画模拟场景……结果很快陷入困境：工程量呈指数级增长，效果却依然僵硬。我才明白，自己在用造马车的思路去造汽车。

二）第二站：在AI编程助手指引下“磕磕绊绊”

AI时代写代码，自然要借助AI工具。我决定尝试用大语言模型编写代码，满怀期待地开启与AI的“结对编程”模式。

第一个合作的AI是DeepSeek。我把需求告诉它：“做一个网页，里面有四句顺序打乱的诗句，可以拖拽排序，并且能自动判断对错。”

它很“慷慨”，立刻甩出了一整套HTML、CSS和JavaScript代码。面对屏幕上密密麻麻的字符，我就像是一个拿到神秘宝图却看不懂标记的探险家。

下面是AI生成、我稍作整理后的代码示例，实现了古诗句拖拽排序与答案判断功能：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>诗句排序练习</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: "PingFang SC", "Microsoft YaHei", sans-serif; }
        body { background-color: #f2f2f2; padding: 30px; display: flex; justify-content: center; min-height: 100vh; }
        .card { width: 100%; max-width: 900px; background: #ffffff; border-radius: 12px; padding: 35px; box-shadow: 0 6px 20px rgba(0,0,0,0.08); }
        .page-title { text-align: center; color: #1a1a1a; margin-bottom: 24px; font-size: 26px; }
        .guide-box { background: #eef7ff; padding: 16px; border-radius: 10px; margin-bottom: 28px; font-size: 15px; line-height: 1.6; }
        .poem-area { display: flex; flex-direction: column; gap: 14px; margin-bottom: 32px; }
        .poem-line { background: #fafafa; border: 2px dashed #bbb; border-radius: 10px; padding: 14px 18px; font-size: 19px; cursor: grab; transition: all 0.25s ease; }
        .poem-line:hover { border-color: #888; background: #f1f1f1; }
        .poem-line:active { cursor: grabbing; }
        .poem-line.is-dragging { opacity: 0.5; border-color: #4a90e2; }
        .action-row { display: flex; gap: 16px; justify-content: center; margin-top: 24px; }
        .btn { border: none; border-radius: 7px; padding: 11px 24px; font-size: 16px; cursor: pointer; transition: background 0.2s ease; }
        .btn-check { background: #2ecc71; color: #fff; }
        .btn-check:hover { background: #27ae60; }
        .btn-reset { background: #95a5a6; color: #fff; }
        .btn-reset:hover { background: #7f8c8d; }
        .msg-box { margin-top: 26px; padding: 16px; border-radius: 8px; text-align: center; font-size: 18px; font-weight: 700; display: none; }
        .msg-box.correct { background: #e8f8f5; color: #1e8449; border: 1px solid #a9dfbf; }
        .msg-box.wrong { background: #fdedec; color: #922b21; border: 1px solid #f5b7b1; }
    </style>
</head>
<body>
    <div class="card">
        <h1 class="page-title">诗句排序练习</h1>
        <div class="guide-box">
            <p>请把下面打乱顺序的诗句拖拽到正确位置，拼合成完整古诗。</p>
        </div>
        <div class="poem-area" id="poem-area"></div>
        <div class="action-row">
            <button class="btn btn-check" id="btn-check">核对结果</button>
            <button class="btn btn-reset" id="btn-reset">重新来过</button>
        </div>
        <div class="msg-box" id="msg-box"></div>
    </div>
    <script>
        const poemInfo = {
            title: "静夜思",
            author: "李白",
            content: ["床前明月光", "疑是地上霜", "举头望明月", "低头思故乡"],
            answer: [0, 1, 2, 3]
        };

        const area = document.getElementById('poem-area');
        const check = document.getElementById('btn-check');
        const reset = document.getElementById('btn-reset');
        const msg = document.getElementById('msg-box');

        // 拖拽排序、答案校验与重置逻辑（关键DOM操作已简化展示）
        // 核心要点：AI编写前端代码，完成拖拽排序与自动判分
    </script>
</body>
</html>
```

这样一来，AI直接帮我输出了可直接运行的网页代码，实现了拖拽排序和答案判断功能。我意识到，AI编程不仅是开发者的专利，更是微课制作者突破互动瓶颈的关键。

## 结语

之后我会继续整理微课制作中的卡点与实操经验，重点分享AI编程赋能课件的落地方法，希望能帮到更多想投身微课赛道的朋友。同时，我也非常期待12月的赚钱行动营能给大家带来微课方面的福利。

#AI写作# #赚钱好事# #AI编程# #复盘# #变现#

零代码做古诗互动课件，这个AI工具成了我的“教学翻译官”

作为语文老师，我一直有一个心愿：把《春望》做成一节学生能动手玩的互动课。诗句打乱，学生拖放排序，全部正确就弹出“重构成功”，还能点击朗读。想法很美好，现实却让我卡在了代码门槛前。

先说说我踩过的坑。

网上找到一段诗句拖拽排序的代码，本地运行时问题接二连三：外部库该怎么引入？拖拽时明显卡顿，动画速度想调却找不到对应代码行；想要古风背景和美观排版，CSS该改哪一块？我问DeepSeek，它确实能给出“答案”，却像个知识渊博但没耐心的老师，只丢结论不手把手教落地。对零基础的我来说，调试代码比重新学一遍编程还要折磨，课件制作陷入了“代码能跑，效果做不出来”的尴尬。

换了豆包，情况好不了多少。它的回答很“安全”，常常建议我“调用HTML5拖拽API”或“用CSS3做动画”。这些专业名词听起来正确，却变不成我电脑屏幕上能直接使用的“实物”。我要的不是概念解释，而是能直接套用、能随意修改的现成方案。

经过这两次尝试，我终于看清了自己的真实需求：作为内容创作者，我的核心竞争力是教学设计和视觉呈现，而不是成为程序员。我缺的不是一段段代码，而是能让我无障碍“驾驭”代码能力，并把它可视化地呈现出来。DeepSeek和豆包解决了“从无到有”的问题，却没能帮我跨过“从有到好用、从通用到定制”的最后一道坎。我需要一个既懂教学场景，又能把代码包装成我能看懂的操作界面的“翻译官”和“施工队”。

就在我想放弃、准备直接婉拒客户的时候，我忽然意识到，AI赋能教育是大势所趋，语文老师的教学需求也是真实存在的。简单拒绝可能暂时逃过一劫，但以后接到类似商单，总不能一味粗暴回绝吧？

在这个迷茫的节点，我把搜索关键词从“课件制作”改成了“AI生成互动动画”。这一换，竟然发现了一片新大陆：有一批基于AI的网页动画生成平台。多方对比和实测之后，我最终锁定了一款工具——「飞象老师」。

之所以选它，是因为它精准击中了我的所有痛点：

首先，它“说人话”。我不需要写任何代码，只需用自然语言告诉AI我想要什么交互效果——比如“创建一个能随机打乱诗句并自动判断排序对错的区域”，它就能生成可用的HTML5代码骨架，解决了“从0到1”的最难一步。

其次，它支持可视化“精修”。生成的基础代码可以在可视化编辑器里直接调整，改位置、换颜色、调动画时长，全凭鼠标操作。这解决了“从有到优”的定制需求，让有设计背景的我能充分发挥审美。

第三，它原生为教育互动而生。平台内置了大量课堂常用模板，比如拖拽、分类、选择题等，不用从头搭建，效率极高。

最后，发布毫无忧虑。生成的是标准H5页面，一个链接就能在学校的希沃大屏、学生的平板、家长的🛰️里完美打开，彻底解决了跨平台兼容的老大难问题。

从无奈到试错，再到豁然开朗。这段经历让我明白，AI赋能教育绝非遥远口号，它就藏在能让普通教师上手的工具里。

接下来，我把具体的实操过程拆解给你看。

第一步：把教学设计翻译成交互逻辑

我先将语文老师的教案拆成可交互的模块：诗句拼图（拖拽排序），以及点击触发的诗人介绍动画。

第二步：用「飞象老师」生成基础代码

为了生成我想要的《春望》互动效果，我先借助DeepSeek把需求润色成提示词，再输入到「飞象老师」的AI编程模块：

提示词大意是：在画布左侧创建“诗句排序”互动区，把《春望》八句诗拆成八个独立的可拖拽矩形框，初始顺序打乱，让学生拖放到右侧还原区域。当全部排序正确时，显示“重构成功！”并播放轻柔音效；如果错误，则提示“再试试看”。

AI随即生成了HTML+CSS+JS基础代码，点击生成的文件就能实时预览排版。

第三步：调试与整合

最初AI生成的布局稍有失衡，影响观感，而且学生操作需要翻页，体验不佳。于是我补充了优化提示词：检查所有元素的对齐与间距，使用对齐工具确保居中，避免重叠或被裁剪；把左右排列的8句诗改成四行两列的网格布局，全部集中在一个页面里。

调整后的页面简单明了，非常好操作。

考虑到学生基础参差不齐，我又在页面顶部增加了一个朗读按钮，设置模拟杜甫真人发音，点击即可朗读全诗。优化完成、全屏预览满意后，点击下载，编程文件就保存到电脑上了。

第四步：导入PPT课件

实测发现，将HTML代码导入WPS课件，需要先打开“和他人一起查看/编辑”权限。具体做法是：用WPS打开PPT，点击右上角分享按钮，开启“和他人一起查看/编辑”开关；然后点击“插入”，选择链接旁边的“插入网页互动内容”按钮，把代码复制粘贴进去，进入PPT演示模式，交互动画就能生效了。

希望我的这段探索经历，能给你一些启发。AI不需要每个老师都变成程序员，它只需要成为我们把好点子变成好课件的那个助手。

# 杜甫《春望》诗句排序：拖拽重组，重温盛唐家国情怀

想和唐代“诗圣”杜甫来一次跨越千年的对话吗？这里有一款专为《春望》打造的诗句排序小游戏，让你在指尖拖拽之间，亲手拼凑出这部脍炙人口的唐代名篇。

**怎么玩？**

页面左侧是打乱顺序的诗句片段，右侧是等待填充的排序区域。你只需要用手指或鼠标，把散落的诗句一句句拖到对应位置，按照正确顺序，把杜甫的《春望》完整地重构出来。如果想听听原诗的韵味，点击“诗人朗读”按钮，让朗诵音频带你走进那个烽火连月的盛唐夜晚。排序不满意？不着急，“重新开始”按钮随时让你重头来过。

**这首诗在说什么？**

当你把最后一句就位，屏幕会弹出重构成功的提示。这首诗不仅是唐代诗歌的经典之作，更饱含着作者对国破山河的深切忧虑，以及对远方亲人的牵挂与思念。每一句诗里，都藏着诗人对家国安危的真挚情怀。

快来试试看，能否在打乱的诗句中，找回那段被历史铭记的盛唐忧思？

# 打乱的《春望》，你能拼回原样吗？

杜甫的《春望》有八句脍炙人口的诗句，可要是把它们拆开、打乱，你还能记得原来的顺序吗？

这个互动小游戏正是这样设计的。八句诗——国破山河在、城春草木深、感时花溅泪、恨别鸟惊心、烽火连三月、家书抵万金、白头搔更短、浑欲不胜簪——会被随机洗牌，散落在屏幕一侧。另一侧则空着八个位置，分别对应第一句到第八句。你只需手指按住一句诗，拖拽到你认为正确的空位里，把完整的诗序重新摆好。

当所有位置都填满，系统会自动核对顺序。如果全对，画面会迎来成功动画，配合悦耳的提示音，为你的通关庆祝；如果哪句位置错了，屏幕会轻轻提示，鼓励你再试一次，直到把诗句全部归位。

游戏还贴心准备了朗读功能，点击开启可以跟着诗句的节奏来记忆，听觉与视觉结合，更容易抓住每句的开头和结尾。要是想换一轮挑战，点一下重置按钮，八句诗就会重新被打乱，从头再来。

这既是一场对唐诗名篇的记忆复习，也是一次轻松有趣的脑力小运动。无论你是古典文学爱好者，还是只是想在碎片时间动动脑筋，都不妨试试看：把那些熟悉的诗句，一句一句拖回它们该在的地方。

const icon = document.getElementById('reciteIcon');

            const text = document.getElementById('reciteText');

            btn.classList.remove('playing');

            icon.textContent = '🎵';

            text.textContent = '诗人朗读';

        }

        // 页面加载完成后初始化

        document.addEventListener('DOMContentLoaded', function() {

            initGame();

            // 设置朗读音频结束事件

            const reciteAudio = document.getElementById('reciteAudio');

            reciteAudio.addEventListener('ended', resetReciteButton);

            // 入场动画

            anime({

                targets: '.hero-title',

                translateY: [50, 0],

                opacity: [0, 1],

                duration: 1000,

                delay: 300,

                easing: 'easeOutExpo'

            });

            anime({

                targets: '.card-hover, .recite-btn',

                translateY: [30, 0],

                opacity: [0, 1],

                duration: 800,

                delay: anime.stagger(200, {start: 800}),

                easing: 'easeOutExpo'

            });

        });

        // 触摸设备支持

        let touchStartY = 0;

        let touchElement = null;

        document.addEventListener('touchstart', function(e) {

            const target = e.target.closest('.draggable-verse');

            if (target) {

                touchStartY = e.touches[0].clientY;

                touchElement = target;

                target.classList.add('dragging');

            }

        });

        document.addEventListener('touchmove', function(e) {

            if (touchElement) {

                e.preventDefault();

                const touch = e.touches[0];

                const elementBelow = document.elementFromPoint(touch.clientX, touch.clientY);

                const dropZone = elementBelow?.closest('.drop-zone');

                // 移除所有drag-over类

                document.querySelectorAll('.drop-zone').forEach(zone => {

                    zone.classList.remove('drag-over');

                });

                // 添加到当前悬停的drop-zone

                if (dropZone) {

                    dropZone.classList.add('drag-over');

                }

            }

        });

        document.addEventListener('touchend', function(e) {

            if (touchElement) {

                const touch = e.changedTouches[0];

                const elementBelow = document.elementFromPoint(touch.clientX, touch.clientY);

                const dropZone = elementBelow?.closest('.drop-zone');

                if (dropZone) {

                    // 模拟drop事件

                    const verse = touchElement.dataset.verse;

                    const position = parseInt(dropZone.dataset.position);

                    dropZone.innerHTML = `

                        <span class="text-sm font-medium text-foreground">${verse}</span>

                        <div class="verse-number">${position + 1}</div>

                    `;

                    dropZone.classList.add('filled');

                    dropZone.dataset.verse = verse;

                    touchElement.style.display = 'none';

                    checkCompletion();

                }

                // 清理

                touchElement.classList.remove('dragging');

                document.querySelectorAll('.drop-zone').forEach(zone => {

                    zone.classList.remove('drag-over');

                });

                touchElement = null;

            }

        });

    </script>

</body>

</html>

image.png

7.png

四、课件成品：效果超出预期

这套古诗互动课件已经完成，操作简单，还能随机插入互动环节，演示视频已附在下方。

AI编程生成的课件，让学生可以自由拖动诗句顺序，系统自动校验答案并立即给出反馈。动画丝滑，界面精致，很适合语文课堂使用。

我们打造的不只是一个工具，而是一次可以亲身体验的教学体验。

演示.mp4

五、跨学科复用：语数理全覆盖

体验过AI生成课件的效果后，为了回应语文老师对沉浸式教学的需求，我又尝试制作了诗人创作场景。首单反馈不错，之后陆续接到了数学和物理的课件订单。

1）语文场景：沉浸式诗人写作

为了让课堂更有画面感，我制作了一款让学生置身诗人创作现场的课件。历史时间线和创作背景一目了然，配图也完美贴合诗词意境。

提示词只有一句：“生成杜甫创作《春望》的场景”。系统会调用大模型知识库，生成与之匹配的图片，效果相当不错。整个场景包含诗人创作的动态演示和历史时间线展示。

动态演示共六页，完整呈现创作历史背景、诗人处境和创作心境，沉浸感很强。

8.png

把生成的代码导入WPS PPT，就能在课堂上播放动态演示效果。

《春望》动态演示效果.mp4

这套《春望》课件得到了初中语文老师的高度认可。更让我兴奋的是，这个模式可以复制到其他学科，在数学和物理课堂同样管用，既能解放数学老师的手工制作负担，也能为物理老师提供直观的实验讲解。

2）数学场景：口算闯关互动游戏

数学老师不想再打印枯燥的口算纸，希望做一个即时反馈的互动游戏。我用「飞象」的AI逻辑，写了一个程序，能随机出两位数除法题目。学生输入答案，点击提交——答对的话，题目会出现“打勾并缩小消失”的动画，分数加1；答错的话，题目会抖动并提示“再试试看”。

这次我把需求丢给DeepSeek，让它帮我写提示词，要求排版合理、布局美观。DeepSeek输出了四步分步操作提示词。

第一步：搭建游戏画布和整体布局。

初始化界面风格，创建一个1024×768像素的数学口算游戏画布，背景用干净柔和的浅蓝色渐变。画布划分成三个功能区域：顶部标题区，深蓝色背景条，中间白色大字“口算大师挑战赛”，下面小字“除法运算，看谁算得又快又准！”；中央答题区，白色圆角矩形卡片，带轻微阴影，悬浮在背景上；底部控制区，放主要的交互按钮。整体风格简洁现代，带科技教育感，使用圆角字体（比如微软雅黑）和圆角矩形元素。

这一步是搭舞台、定基调。区域划分清晰，学生一眼就能明白游戏结构。

第二步：构建核心答题逻辑模块。

实现随机出题和答题判断。系统生成一道能整除的两位数除以一位数算式，数字大且居中，等号后是问号。下方有0-9数字键和“删除”“提交”键。点数字填入问号位置，点提交后系统自动判断。答对变绿、播放正确音效并做轻微弹性缩放，随后刷新下一题；答错变红、左右抖动，提示再试一次，清空当前输入，让学生重新计算。这是游戏的“大脑”，重点是保证题目始终在设定难度范围内，反馈动画明显但不烦人。

这一步是核心关键，需要反复测试。如果代码没跑通，可以逐条输入上面的思路，直到程序可用。等这一流程跑通后，再加积分和进度条等外围功能。

第三步：加入游戏化和数据追踪元素。

加入积分和进度系统。右上角加盾牌计分板显示“得分：0”，每答对一题分数自动+1并带数字滚动动画。底部加入蓝色进度条，一开始是空的，随着答对题数增加逐渐被绿色填充；还显示“已挑战：X题”和“正确率：XX%”。游戏化元素是驱动学生持续挑战的关键，积分和进度条提供了即时成就感。

第四步：完善设置与总结画面。

考虑到学生能力不同，给游戏加上难度选择和成绩总结。开始页面提供“初级（表内除法）”“中级（两位数÷一位数）”“高级（带余数除法）”按钮。学生选完后游戏正式开始，出题难度随选择变化。

当学生答完10题，或点击“结束挑战”按钮时，弹出半透明总结面板，显示最终得分、正确题数和正确率。根据得分给出不同评语和动画，比如满分是“数学天才！”，80分以上是“表现优异！”。提供“再玩一次”按钮，点一下重置所有数据，回到开始页面。

难度选择让游戏更具包容性，总结面板为学习过程画上完美句号，并提供反思机会。

上面流程测试成功后，最终演示效果就出来了。

数学口算演示.mp4

3）物理场景：小孔成像模拟实验

物理老师的微课需求是希望用课件模拟小孔成像实验。我做了三个可拖拽的滑块，分别控制“物体高度”、“小孔大小”和“物距”。

最神奇的是，滑块拖动时，右侧的光路图和成像效果会实时变化：物距越远，像越小；小孔太大，像就模糊……。

9.png

生成效果非常惊艳，对物理老师来说，相当于把一套价值好几千元的模拟实验室软件，用几乎零成本的方式搬到了学生平板上。

小孔成像.mp4

靠这个统一平台，我实现了“一套方法论，赋能全学科”。不用为每个学科重新学新软件，制作效率呈指数级提升。

六、复盘与感悟

回看整个历程，我最大的收获不是学会某个新软件，而是完成了一次对课件制作认知的重构，一遍又一遍交出令自己满意的交付物。

这次探索让我坚信，AI和教育结合的未来，不在于炫技，而在于深度融合。

它正悄悄推动一场静默的课堂革命，让教师由单向的知识传授者，转变为学习情境的搭建者和探索旅程的向导。曾经被认为“做不到”的互动变成现实，课件也从“展示型”转向“体验型”。

接下来，我会继续深耕AI+教育的融合之路，用技术推动课堂变革。