# 用AI写代码做微课，让课堂互动真正“活”起来

大家好，我是XXX，80后宝妈一枚。去年五月，经家人介绍，我踏入了赚钱学习社群。

社群里一篇名为《从小白到带家人组建AI代写团队，半年实现月入3W+》的精华帖，让身为宝妈的我深受触动。

于是我主动联系了盖子老师，后来在武汉的线下聚会上见到了本人。盖子老师为人真诚，在他的带领下，我开始钻研微课制作。把赚钱社群学到的AI能力与微课结合，我很快就达到了接单标准，开启了赚单之路。那时正值产假收官之月，我轻松拿下了五位数收入。

![](img/44146f859718ea7fdafe7121db6cb20b.png)

不久前，龙哥在知识星球发布了《AI洞察19：AI教育微课红利》。我很认同他的观点：国家大力推进“人工智能+”，几乎无所不在，教育作为重点领域更是如此。

我自身就是靠AI教育微课代制作，完成了副业从零到一的突破。

接下来，我想和大家聊聊我在微课制作中遇到的难点以及具体做法，重点拆解我最近刚打通的“利用AI技术增强微课课件”的方法，希望能帮到想要入局微课赛道的朋友。另外，我也很期待12月的赚钱行动营能为大家带来微课方面的福利。

# 一、从创意到落地：教学构想遇上技术瓶颈

## 一）初次遇阻：微课制作的卡点

一切起源于一位初中语文老师的合作邀约，目标是打造一个AI赋能教学的比赛案例。我提交了自己觉得还不错的教学设计草稿，老师的回复让我又高兴又发愁：

“设计挺不错，但我希望课堂互动环节能真正体现AI味——比如让学生亲手操作的古诗游戏，或者能让他们仿佛穿越回去，身临其境感受诗人创作时的情境。”

我瞬间明白需求，但也立刻敲响警钟。老师想要的绝非PPT里飞进来的动画，也非希沃白板上简单的拖拽分类。她需要的是具备智能反馈的交互逻辑，以及能动态生成的沉浸式体验。

## 二）传统工具带来的限制

常规工具为何“使不出力”？

以PPT、Focusky、万彩动画为例，它们的动画都属于“预设路径”，学员点A就会出B，全部在设计者的预计之中。想要随机打乱诗句顺序让学生重组，或依据学生选择动态生成不同诗意场景，这类“活”的交互，它们都办不到。

希沃白板的互动组件属于“标准化”产品，就像乐高的固定模块。老师需要的却是定制化的、与《春望》诗意深度结合的独特交互，这已经超出了模块库的能力边界。

那一刻我清晰地明白：不是老师的要求太超前，而是我们的课件制作工具箱需要升级。教学正在从“演示刺激”转向“体验沉浸”，我们必须寻找新的生产力工具。

# 二、技术探路：我的“AI+互动课件”尝试记录

下定决心攻克难题后，我开启了一段密集的技术调研之旅，这更像是一个不断试错、不断排除的过程。

## 一）尝试一：极致压榨传统工具

起初，我想把现有工具的潜力榨干，用PPT的触发器构建复杂判断逻辑，用万彩动画模拟教学场景……可很快就陷入困境：工作量剧增，呈现的效果依然呆板。

我意识到自己是在用造马车的思路去造汽车。

## 二）尝试二：在AI编程助手引导下“磕磕碰碰”

在AI时代，编写代码离不开AI工具的辅助。我决定尝试用AI大模型来协助写代码，于是满怀希望地开启了与代码生成AI的“结对编程”之旅。

### 第一段插曲：与DeepSeek的“空谈纸上”

我的第一个合作对象是DeepSeek。我向它描述了制作古诗互动游戏的需求：“做一个网页，里面有四句打乱顺序的诗句，支持拖拽排序，并能自动判断对错。”

它很“大方”，立刻给了我一套完整的HTML、CSS和JavaScript代码。面对屏幕上密密麻麻的字符，我觉得自己就像拿到了神秘藏宝图却看不懂上面标记的探险家。

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;诗句排序游戏&lt;/title&gt;
    &lt;style&gt;
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: &#x27;Microsoft YaHei&#x27;, sans-serif;
        }
        
        body {
            background-color: #f5f5f5;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
            min-height: 100vh;
            color: #333;
        }
        
        .container {
            width: 100%;
            max-width: 800px;
            background-color: white;
            border-radius: 10px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            padding: 30px;
            margin-top: 20px;
        }
        
        h1 {
            text-align: center;
            color: #2c3e50;
            margin-bottom: 20px;
            font-size: 28px;
        }
        
        .instructions {
            background-color: #e8f4fd;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 25px;
            font-size: 16px;
            line-height: 1.5;
            color: #2c3e50;
        }
        
        .poem-container {
            display: flex;
            flex-direction: column;
            gap: 15px;
            margin-bottom: 30px;
        }
        
        .poem-line {
            background-color: #f8f9fa;
            border: 2px dashed #ced4da;
            border-radius: 8px;
            padding: 15px 20px;
            font-size: 18px;
            cursor: move;
            transition: all 0.3s ease;
            position: relative;
            display: flex;
            align-items: center;
        }
        
        .poem-line:hover {
            background-color: #e9ecef;
            border-color: #adb5bd;
        }
        
        .poem-line.dragging {
            opacity: 0.6;
            border: 2px dashed #007bff;
        }
        
        .poem-line::before {
            content: &quot;≡&quot;;
            margin-right: 15px;
            font-size: 20px;
            color: #6c757d;
        }
        
        .buttons {
            display: flex;
            justify-content: center;
            gap: 15px;
            margin-top: 20px;
        }
        
        button {
            padding: 12px 25px;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        #check-btn {
            background-color: #28a745;
            color: white;
        }
        
        #check-btn:hover {
            background-color: #218838;
        }
        
        #reset-btn {
            background-color: #6c757d;
            color: white;
        }
        
        #reset-btn:hover {
            background-color: #5a6268;
        }
        
        .result {
            margin-top: 25px;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            font-size: 18px;
            font-weight: bold;
            display: none;
        }
        
        .correct {
            background-color: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .incorrect {
            background-color: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .original-poem {
            margin-top: 30px;
            padding: 15px;
            background-color: #f8f9fa;
            border-radius: 8px;
            display: none;
        }
        
        .original-poem h3 {
            color: #495057;
            margin-bottom: 10px;
        }
        
        .original-poem p {
            line-height: 1.8;
            font-size: 17px;
        }
        
        .show-original {
            margin-top: 15px;
            background-color: #007bff;
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 4px;
            cursor: pointer;
        }
        
        .show-original:hover {
            background-color: #0069d9;
        }
        
        .footer {
            margin-top: 30px;
            text-align: center;
            color: #6c757d;
            font-size: 14px;
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;container&quot;&gt;
        &lt;h1&gt;诗句排序游戏&lt;/h1&gt;
        
        &lt;div class=&quot;instructions&quot;&gt;
            &lt;p&gt;请将下面四句打乱顺序的诗句通过拖拽重新排序，恢复成正确的诗歌顺序。&lt;/p&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;poem-container&quot; id=&quot;poem-container&quot;&gt;
            &lt;!-- 诗句将通过JavaScript动态添加 --&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;buttons&quot;&gt;
            &lt;button id=&quot;check-btn&quot;&gt;检查答案&lt;/button&gt;
            &lt;button id=&quot;reset-btn&quot;&gt;重新排序&lt;/button&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;result&quot; id=&quot;result&quot;&gt;&lt;/div&gt;
        
        &lt;div class=&quot;original-poem&quot; id=&quot;original-poem&quot;&gt;
            &lt;h3&gt;原诗：&lt;/h3&gt;
            &lt;p id=&quot;poem-text&quot;&gt;&lt;/p&gt;
        &lt;/div&gt;
        
        &lt;button class=&quot;show-original&quot; id=&quot;show-original&quot;&gt;查看原诗&lt;/button&gt;
    &lt;/div&gt;
    
    &lt;div class=&quot;footer&quot;&gt;
        &lt;p&gt;诗句排序游戏 - 体验古典诗词之美&lt;/p&gt;
    &lt;/div&gt;

    &lt;script&gt;
        // 诗句数据 - 这里使用李白的《静夜思》
        const poem = {
            title: &quot;静夜思&quot;,
            author: &quot;李白&quot;,
            lines: [
                &quot;床前明月光&quot;,
                &quot;疑是地上霜&quot;,
                &quot;举头望明月&quot;,
                &quot;低头思故乡&quot;
            ],
            correctOrder: [0, 1, 2, 3] // 正确顺序的索引
        };
        
        // 获取DOM元素
        const poemContainer = document.getElementById(&#x27;poem-container&#x27;);
        const checkBtn = document.getElementById(&#x27;check-btn&#x27;);
        const resetBtn = document.getElementById(&#x27;reset-btn&#x27;);
        const resultDiv = document.getElementById(&#x27;result&#x27;);
        const originalPoemDiv = document.getElementById(&#x27;original-poem&#x27;);
        const poemText = document.getElementById(&#x27;poem-text&#x27;);
        const showOriginalBtn = document.getElementById(&#x27;show-original&#x27;);
        
        // 当前诗句顺序
        let currentOrder = [...poem.correctOrder];
        
        // 初始化函数
        function init() {
            // 打乱诗句顺序
            shufflePoem();
            
            // 渲染诗句
            renderPoem();
            
            // 设置原诗文本
            poemText.textContent = poem.lines.join(&#x27;\n&#x27;);
            
            // 添加事件监听器
            checkBtn.addEventListener(&#x27;click&#x27;, checkOrder);
            resetBtn.addEventListener(&#x27;click&#x27;, resetPoem);
            showOriginalBtn.addEventListener(&#x27;click&#x27;, toggleOriginalPoem);
            
            // 添加拖拽功能
            addDragAndDrop();
        }
        
        // 打乱诗句顺序
        function shufflePoem() {
            // 创建临时数组并打乱
            let tempOrder = [...poem.correctOrder];
            for (let i = tempOrder.length - 1; i &gt; 0; i--) {
                const j = Math.floor(Math.random() * (i + 1));
                [tempOrder[i], tempOrder[j]] = [tempOrder[j], tempOrder[i]];
            }
            currentOrder = tempOrder;
        }
        
        // 渲染诗句
        function renderPoem() {
            poemContainer.innerHTML = &#x27;&#x27;;
            
            currentOrder.forEach((lineIndex, index) =&gt; {
                const lineDiv = document.createElement(&#x27;div&#x27;);
                lineDiv.className = &#x27;poem-line&#x27;;
                lineDiv.textContent = poem.lines[lineIndex];
                lineDiv.setAttribute(&#x27;data-index&#x27;, lineIndex);
                lineDiv.setAttribute(&#x27;draggable&#x27;, &#x27;true&#x27;);
                poemContainer.appendChild(lineDiv);
            });
        }
        
        // 添加拖拽功能
        function addDragAndDrop() {
            let draggedItem = null;
            
            // 为每个诗句添加拖拽事件
            document.querySelectorAll(&#x27;.poem-line&#x27;).forEach(item =&gt; {
                item.addEventListener(&#x27;dragstart&#x27;, function() {
                    draggedItem = this;
                    setTimeout(() =&gt; this.classList.add(&#x27;dragging&#x27;), 0);
                });
                
                item.addEventListener(&#x27;dragend&#x27;, function() {
                    this.classList.remove(&#x27;dragging&#x27;);
                });
                
                item.addEventListener(&#x27;dragover&#x27;, function(e) {
                    e.preventDefault();
                });
                
                item.addEventListener(&#x27;dragenter&#x27;, function(e) {
                    e.preventDefault();
                    this.classList.add(&#x27;dragging-over&#x27;);
                });
                
                item.addEventListener(&#x27;dragleave&#x27;, function() {
                    this.classList.remove(&#x27;dragging-over&#x27;);
                });
                
                item.addEventListener(&#x27;drop&#x27;, function(e) {
                    e.preventDefault();
                    this.classList.remove(&#x27;dragging-over&#x27;);
                    
                    if (draggedItem !== this) {
                        // 获取拖拽元素和目标元素的索引
                        const fromIndex = Array.from(poemContainer.children).indexOf(draggedItem);
                        const toIndex = Array.from(poemContainer.children).indexOf(this);
                        
                        // 更新当前顺序数组
                        [currentOrder[fromIndex], currentOrder[toIndex]] = [currentOrder[toIndex], currentOrder[fromIndex]];
                        
                        // 重新渲染诗句
                        renderPoem();
                        
                        // 重新添加拖拽事件
                        addDragAndDrop();
                    }
                });
            });
        }
        
        // 检查排序是否正确
        function checkOrder() {
            const isCorrect = JSON.stringify(currentOrder) === JSON.stringify(poem.correctOrder);
            
            resultDiv.style.display = &#x27;block&#x27;;
            resultDiv.className = isCorrect ? &#x27;result correct&#x27; : &#x27;result incorrect&#x27;;
            resultDiv.textContent = isCorrect ? 
                &#x27;恭喜！排序正确！&#x27; : 
                &#x27;排序不正确，请再试一次！&#x27;;
        }
        
        // 重置诗句顺序
        function resetPoem() {
            shufflePoem();
            renderPoem();
            addDragAndDrop();
            resultDiv.style.display = &#x27;none&#x27;;
        }
        
        // 显示/隐藏原诗
        function toggleOriginalPoem() {
            if (originalPoemDiv.style.display === &#x27;block&#x27;) {
                originalPoemDiv.style.display = &#x27;none&#x27;;
                showOriginalBtn.textContent = &#x27;查看原诗&#x27;;
            } else {
                originalPoemDiv.style.display = &#x27;block&#x27;;
                showOriginalBtn.textContent = &#x27;隐藏原诗&#x27;;
            }
        }
        
        // 初始化
        init();
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

![](img/21c8120a5c83fc28d1bffbec8753abda.png)

当初想在自己机器上跑通这些程序，麻烦一件接一件：外部类库该怎么加进项目，我完全没头绪；拖拽元素时明显顿挫，想加快动画节奏，却找不到该改哪一段脚本；想做出带有古韵的页面视觉，也搞不清样式表里哪块该动笔。

DeepSeek学识渊博，却不太懂得循循善诱，只能甩给我结论，没法手把手带着把东西做出来。对完全不懂编程的我来说，去调试这些程序比自己摸索编程还费劲，课件开发卡住了“程序能运行，呈现效果却上不来”的尴尬局面。

## 与豆包的“表面功夫”

后来我又去问豆包，它给的答复更“稳妥”也更“模糊”，总是让我去调用什么网页拖拽接口，或者用样式表做动画。这些听起来很专业的术语，却无法在我的屏幕上变成真正能用的东西。我要的不是概念介绍，而是能直接拿来用、还能随意改的现成方案。

## 三）核心顿悟：我想掌握的不是代码，而是运用代码的本领

经历过这两次尝试，我终于看清：作为课件制作人，我的拿手好戏是教学设计和视觉呈现，而不是写程序。真正卡住我的，不是“拿到代码”这件事，而是“顺畅地掌握用好代码的本事，并把它可视化地展示出来”。DeepSeek、豆包这两款工具能帮我完成“无中生有”，却解决不了“从已有到好用”、从“通用”到“定制”这最后一步。我需要一个懂我教学场景，能把运用代码的本事包装成我听得懂的操作界面的“翻译官”兼“施工队”。

## 四）转折点：我遇到了“AI生成平台”

试了很多次都没成功，反复摸索也失败，我一度想放弃，本能地想以技术不足为由拒绝客户。不过把AI带入教育已经是大势所趋，语文老师的教学需求也很实际，简单粗暴地拒绝也许能躲过这一次，可后面接的单子，是不是也要这么粗暴地婉拒？就在我迷茫的时候，把搜索词从“课件制作”改成了“AI生成互动动画”，才发现了新天地——一批网页动画生成平台。多方对比、实操测试之后，我最终选定了「飞象老师」。

## 五）制胜法宝：完美贴合新手需求

为什么选它？因为它正好对上了我的所有痛点：

**用大白话创作：**不用写代码，只需用大白话向AI说明想要的交互效果（比如：“做一个能随机打乱诗句并判断对错的区域”），它就能吐出可用的网页代码骨架。解决了“无中生有”的核心难题。

**可视化微调：**生成的基础代码可以在可视化编辑器里改，比如位置、颜色、动画时长。解决了“从已有到优”的定制需求，让有设计背景的我能发挥审美。

**原生面向课堂互动：**平台内置了很多课堂常用的互动模板（拖拽、分类、选择题），效率很高，不像通用工具得从头搭。

**发布没烦恼：**最终生成的是标准网页。一个链接，就能在学校希沃大屏、学生平板、家长🛰️里无损打开，完美解决不同设备之间兼容的老大难问题。

从无奈，到摸索，再到豁然开朗。这个过程让我明白，把AI带入教育，绝非遥不可及的口号。

希望我的探索经历，能给你一些启发。接下来，我们进入最期待的实操部分。

# 三、实操过程：从头制作古诗互动小游戏

## 一）把教学设计转译成交互逻辑

首先，我把语文老师的教学设计拆成可交互的模块：诗句拼图（拖拽排序）、动态生成诗人创作动画（点击触发生平介绍）

## 二）用“飞象老师”生成基础代码

为了得到我想要的诗词互动效果，我先把需求用一句话扔给DeepSeek，让它帮我写出提示词，再借助「飞象老师」的智能写代码模块：

![](img/b51b01067860f130d5f0d7e8d164128f.png)

输入提示词：

> 在画布左侧创建一个“诗句排序”互动区。

> 将《春望》的四联诗（国破山河在，城春草木深。感时花溅泪，恨别鸟惊心。烽火连三月，家书抵万金。白头搔更短，浑欲不胜簪。）拆分成八个独立的可拖拽矩形框。

> 这八个框的初始顺序是打乱的。学生需要将它们拖放到右侧的正确排序区域进行还原。

> 请提供判断逻辑：当所有诗句的顺序都正确时，显示“重构成功！”的提示，并播放一段表示成功的轻柔音效。如果顺序错误，则没有任何反应或提示“再试试看”。

![](img/b813da68b1b2b0f2bd408faa46dbbbb1.png)

AI自动生成HTML+CSS+JS基础代码

![](img/dd48fecc4fd42667fdcce0178bd2d9fe.png)

点开生成的文件，可以实时预览排版，这时发现平台生成的元素布局不够协调，影响观感，而且用在实际课堂上，学生操作时还需要翻页，影响体验感。

![](img/da7f555b29564cda09b9c1d954ac07ea.png)

基于以上问题，我在此基础上调整参数、优化样式。

优化提示词：

> 【布局优化】

> 请检查画布上所有元素（标题、按钮、互动区）的对齐和间距。

> 使用“对齐工具”确保它们水平或垂直居中对齐，元素之间的间距保持均匀、舒适。

> 确保没有元素重叠或被边缘裁剪，整个布局整洁、平衡。

> 将当前左右两侧垂直排列的8句诗句改为四行两列的网格布局（每行显示两句，共四行）。确保所有元素保持在一个页面。

于是我得到了优化后的页面，简洁明了，好操作。

![](img/3922c666302de63875b3e6d1bfec7007.png)

## 三）调试与整合

考虑到学生学习水平有梯度，我尝试在游戏页面添加朗读古诗的音效。

提示词：

> 在页面上方增加一个朗读按钮，并采用模拟杜甫真人发音朗读诗词，当点击朗读按钮时，可真人朗读“国破山河在，城春草木深。感时花溅泪，恨别鸟惊心。烽火连三月，家书抵万金。白头搔更短，浑欲不胜簪。”

![](img/c2ad1330bd8760d5fbf2c67cf74c5075.png)

调好以后，全屏预览页面布局，满意就点下载，代码文件会存到本地电脑。

## 四）把作品导入PPT课件

经过我的测试，把代码文件上传至wps课件，需要先打开“和他人一起查看/编辑”权限。

用WPS打开PPT，点击右上角的分享按钮，打开“和他人一起查看/编辑”开关。

![](img/9f96938277594d484699d9e872a20ced.png)

接着点击插入，选择链接旁边的“插入网页互动内容”按钮，把HTML代码复制粘贴进去导入，点击PPT演示就能生成交互动画了。

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;《春望》诗句排序互动教学&lt;/title&gt;
    &lt;script src=&quot;https://cdn.tailwindcss.com&quot;&gt;&lt;/script&gt;
    &lt;script src=&quot;https://cdnjs.cloudflare.com/ajax/libs/animejs/3.2.1/anime.min.js&quot;&gt;&lt;/script&gt;
    &lt;script&gt;
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        primary: &#x27;#2D593E&#x27;,
                        secondary: &#x27;#1D422B&#x27;, 
                        accent: &#x27;#DC2626&#x27;,
                        background: &#x27;#EBEDD4&#x27;,
                        foreground: &#x27;#021502&#x27;,
                        text: &#x27;#AE7645&#x27;
                    }
                }
            }
        }
    &lt;/script&gt;
    &lt;style&gt;
        @import url(&#x27;https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;700&amp;family=Noto+Sans+SC:wght@300;400;500;600&amp;display=swap&#x27;);
        
        body {
            font-family: &#x27;Noto+Serif+SC&#x27;, serif;
            background: linear-gradient(135deg, #EBEDD4 0%, #F4F3EC 100%);
        }
        
        .hero-title {
            font-family: &#x27;Noto Serif SC&#x27;, serif;
            background: linear-gradient(135deg, #2D593E, #1D422B);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .card-hover {
            transition: all 0.3s ease;
            -webkit-backdrop-filter: blur(10px);
            backdrop-filter: blur(10px);
        }
        
        .card-hover:hover {
            transform: translateY(-4px);
            box-shadow: 0 15px 30px rgba(45, 89, 62, 0.15);
        }
        
        .draggable-verse {
            cursor: grab;
            transition: all 0.3s ease;
            border: 2px solid #2D593E;
            background: rgba(255, 255, 255, 0.95);
            -webkit-backdrop-filter: blur(5px);
            backdrop-filter: blur(5px);
            min-height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
        }
        
        .draggable-verse:hover {
            transform: scale(1.02);
            box-shadow: 0 8px 20px rgba(45, 89, 62, 0.2);
        }
        
        .draggable-verse.dragging {
            cursor: grabbing;
            transform: rotate(5deg) scale(1.05);
            opacity: 0.8;
            z-index: 1000;
        }
        
        .drop-zone {
            border: 2px dashed #2D593E;
            background: rgba(235, 237, 212, 0.5);
            transition: all 0.3s ease;
            min-height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
        }
        
        .drop-zone.drag-over {
            border-color: #DC2626;
            background: rgba(220, 38, 38, 0.1);
            transform: scale(1.02);
        }
        
        .drop-zone.filled {
            border-style: solid;
            background: rgba(45, 89, 62, 0.1);
        }
        
        .success-animation {
            animation: successPulse 1s ease-in-out;
        }
        
        @keyframes successPulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); background-color: rgba(34, 197, 94, 0.2); }
            100% { transform: scale(1); }
        }
        
        .verse-number {
            background: linear-gradient(135deg, #2D593E, #1D422B);
            color: white;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            font-size: 10px;
            flex-shrink: 0;
            position: absolute;
            top: 2px;
            right: 2px;
        }
        
        .reset-btn {
            background: linear-gradient(135deg, #DC2626, #B91C1C);
            transition: all 0.3s ease;
        }
        
        .reset-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(220, 38, 38, 0.3);
        }
        
        .instruction-card {
            background: rgba(255, 255, 255, 0.9);
            -webkit-backdrop-filter: blur(10px);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(45, 89, 62, 0.2);
        }
        
        .recite-btn {
            background: linear-gradient(135deg, #2D593E, #1D422B);
            box-shadow: 0 4px 15px rgba(45, 89, 62, 0.3);
            min-width: 140px;
        }
        
        .recite-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(45, 89, 62, 0.4);
        }
        
        .recite-btn.playing {
            background: linear-gradient(135deg, #DC2626, #B91C1C);
            animation: recitePulse 2s ease-in-out infinite;
        }
        
        @keyframes recitePulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body class=&quot;min-h-screen py-2 px-2&quot;&gt;
    &lt;div class=&quot;max-w-5xl mx-auto px-2&quot;&gt;
        &lt;!-- 标题区域 --&gt;
        &lt;div class=&quot;text-center mb-3&quot;&gt;
            &lt;h1 class=&quot;hero-title text-2xl md:text-3xl font-bold mb-2&quot;&gt;《春望》诗句排序&lt;/h1&gt;
            &lt;p class=&quot;text-text text-base mb-2&quot;&gt;杜甫 · 唐代&lt;/p&gt;
            &lt;div class=&quot;inline-block bg-accent text-white px-3 py-1 rounded-full font-semibold text-xs&quot;&gt;
                诗圣名作
            &lt;/div&gt;
        &lt;/div&gt;

        &lt;!-- 朗读控制区 --&gt;
        &lt;div class=&quot;text-center mb-3&quot;&gt;
            &lt;button id=&quot;reciteBtn&quot; onclick=&quot;toggleRecite()&quot; class=&quot;recite-btn bg-primary text-white px-4 py-2 rounded-lg font-semibold flex items-center justify-center mx-auto transition-all duration-300 hover:bg-secondary text-sm&quot;&gt;
                &lt;span id=&quot;reciteIcon&quot; class=&quot;mr-1&quot;&gt;🎵&lt;/span&gt;
                &lt;span id=&quot;reciteText&quot;&gt;诗人朗读&lt;/span&gt;
            &lt;/button&gt;
        &lt;/div&gt;

        &lt;!-- 游戏说明 --&gt;
        &lt;div class=&quot;instruction-card rounded-xl p-3 mb-4 card-hover mx-auto max-w-3xl&quot;&gt;
            &lt;h2 class=&quot;text-lg font-bold text-primary mb-2 flex items-center justify-center&quot;&gt;
                &lt;span class=&quot;mr-1&quot;&gt;📚&lt;/span&gt;游戏说明
            &lt;/h2&gt;
            &lt;p class=&quot;text-foreground text-sm leading-relaxed text-center&quot;&gt;
                将左侧打乱的诗句拖拽到右侧对应位置，按正确顺序重构杜甫的经典名作《春望》。
            &lt;/p&gt;
        &lt;/div&gt;

        &lt;!-- 主游戏区域 --&gt;
        &lt;div class=&quot;grid grid-cols-1 lg:grid-cols-2 gap-4 max-w-4xl mx-auto&quot;&gt;
            &lt;!-- 左侧：待排序诗句区 --&gt;
            &lt;div class=&quot;flex flex-col&quot;&gt;
                &lt;div class=&quot;bg-white/90 rounded-xl p-4 card-hover&quot;&gt;
                    &lt;h2 class=&quot;text-lg font-bold text-primary mb-3 flex items-center justify-center&quot;&gt;
                        &lt;span class=&quot;mr-1&quot;&gt;🔀&lt;/span&gt;待排序诗句
                    &lt;/h2&gt;
                    &lt;div id=&quot;shuffledVerses&quot; class=&quot;grid grid-cols-2 gap-2&quot;&gt;
                        &lt;!-- 打乱的诗句将在这里生成 --&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
            &lt;/div&gt;

            &lt;!-- 右侧：正确排序区 --&gt;
            &lt;div class=&quot;flex flex-col&quot;&gt;
                &lt;div class=&quot;bg-white/90 rounded-xl p-4 card-hover&quot;&gt;
                    &lt;h2 class=&quot;text-lg font-bold text-primary mb-3 flex items-center justify-center&quot;&gt;
                        &lt;span class=&quot;mr-1&quot;&gt;✨&lt;/span&gt;正确排序区
                    &lt;/h2&gt;
                    &lt;div id=&quot;sortingArea&quot; class=&quot;grid grid-cols-2 gap-2&quot;&gt;
                        &lt;!-- 排序区域将在这里生成 --&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
            &lt;/div&gt;
        &lt;/div&gt;
        
        &lt;!-- 重新开始按钮 --&gt;
        &lt;div class=&quot;text-center mt-4&quot;&gt;
            &lt;button onclick=&quot;resetGame()&quot; class=&quot;reset-btn text-white font-semibold py-2 px-6 rounded-lg text-sm&quot;&gt;
                🔄 重新开始
            &lt;/button&gt;
        &lt;/div&gt;

        &lt;!-- 成功提示区域 --&gt;
        &lt;div id=&quot;successMessage&quot; class=&quot;hidden fixed inset-0 bg-black/50 flex items-center justify-center z-50&quot;&gt;
            &lt;div class=&quot;bg-white rounded-3xl p-8 max-w-md mx-4 text-center success-animation&quot;&gt;
                &lt;div class=&quot;text-6xl mb-4&quot;&gt;🎉&lt;/div&gt;
                &lt;h3 class=&quot;text-3xl font-bold text-primary mb-4&quot;&gt;重构成功！&lt;/h3&gt;
                &lt;p class=&quot;text-lg text-foreground mb-6&quot;&gt;
                    恭喜你成功重构了杜甫的《春望》！&lt;br&gt;
                    这首诗表达了诗人对国家破败的忧虑和对家人的思念。
                &lt;/p&gt;
                &lt;button onclick=&quot;hideSuccessMessage()&quot; class=&quot;bg-primary text-white px-6 py-3 rounded-xl font-semibold hover:bg-secondary transition-colors&quot;&gt;
                    继续学习
                &lt;/button&gt;
            &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;

    &lt;!-- 音频元素 --&gt;
    &lt;audio id=&quot;successAudio&quot; preload=&quot;auto&quot;&gt;
        &lt;source src=&quot;https://musk-online.fbcontent.cn/pub-musk-ai-studio/workflow/file/audio/P7jFzWupSU3MpBvJKHLpHm.mp3&quot; type=&quot;audio/mpeg&quot;&gt;
    &lt;/audio&gt;
    
    &lt;!-- 朗读音频 --&gt;
    &lt;audio id=&quot;reciteAudio&quot; preload=&quot;auto&quot;&gt;
        &lt;source src=&quot;https://musk-online.fbcontent.cn/pub-musk-ai-studio/workflow/file/audio/gtMckcWjqeFDyj98bAyKTR.mp3&quot; type=&quot;audio/mpeg&quot;&gt;
    &lt;/audio&gt;

    &lt;script&gt;
        // 《春望》完整诗句（按正确顺序）
        const correctVerses = [
            &quot;国破山河在&quot;,
            &quot;城春草木深&quot;, 
            &quot;感时花溅泪&quot;,
            &quot;恨别鸟惊心&quot;,
            &quot;烽火连三月&quot;,
            &quot;家书抵万金&quot;,
            &quot;白头搔更短&quot;,
            &quot;浑欲不胜簪&quot;
        ];

        let currentOrder = [];
        let draggedElement = null;
        let isReciting = false;

        // 初始化游戏
        function initGame() {
            // 打乱诗句顺序
            currentOrder = [...correctVerses];
            shuffleArray(currentOrder);
            
            // 渲染打乱的诗句
            renderShuffledVerses();
            
            // 渲染排序区域
            renderSortingArea();
        }

        // 数组打乱函数
        function shuffleArray(array) {
            for (let i = array.length - 1; i &gt; 0; i--) {
                const j = Math.floor(Math.random() * (i + 1));
                [array[i], array[j]] = [array[j], array[i]];
            }
        }

        // 渲染打乱的诗句
        function renderShuffledVerses() {
            const container = document.getElementById(&#x27;shuffledVerses&#x27;);
            container.innerHTML = currentOrder.map((verse, index) =&gt; `
                &lt;div class=&quot;draggable-verse p-2 rounded-lg relative&quot; 
                     draggable=&quot;true&quot; 
                     data-verse=&quot;${verse}&quot;
                     ondragstart=&quot;handleDragStart(event)&quot;
                     ondragend=&quot;handleDragEnd(event)&quot;&gt;
                    &lt;span class=&quot;text-sm font-medium text-foreground&quot;&gt;${verse}&lt;/span&gt;
                    &lt;div class=&quot;verse-number&quot;&gt;${index + 1}&lt;/div&gt;
                &lt;/div&gt;
            `).join(&#x27;&#x27;);
        }

        // 渲染排序区域
        function renderSortingArea() {
            const container = document.getElementById(&#x27;sortingArea&#x27;);
            container.innerHTML = correctVerses.map((_, index) =&gt; `
                &lt;div class=&quot;drop-zone p-2 rounded-lg relative&quot; 
                     data-position=&quot;${index}&quot;
                     ondragover=&quot;handleDragOver(event)&quot;
                     ondragleave=&quot;handleDragLeave(event)&quot;
                     ondrop=&quot;handleDrop(event)&quot;&gt;
                    &lt;span class=&quot;text-sm font-medium text-gray-400&quot;&gt;第${index + 1}句&lt;/span&gt;
                    &lt;div class=&quot;verse-number bg-gray-300&quot;&gt;${index + 1}&lt;/div&gt;
                &lt;/div&gt;
            `).join(&#x27;&#x27;);
        }

        // 拖拽开始
        function handleDragStart(event) {
            draggedElement = event.target;
            event.target.classList.add(&#x27;dragging&#x27;);
            event.dataTransfer.effectAllowed = &#x27;move&#x27;;
            event.dataTransfer.setData(&#x27;text/html&#x27;, event.target.outerHTML);
        }

        // 拖拽结束
        function handleDragEnd(event) {
            event.target.classList.remove(&#x27;dragging&#x27;);
        }

        // 拖拽悬停
        function handleDragOver(event) {
            event.preventDefault();
            event.dataTransfer.dropEffect = &#x27;move&#x27;;
            event.target.closest(&#x27;.drop-zone&#x27;).classList.add(&#x27;drag-over&#x27;);
        }

        // 拖拽离开
        function handleDragLeave(event) {
            event.target.closest(&#x27;.drop-zone&#x27;).classList.remove(&#x27;drag-over&#x27;);
        }

        // 放置处理
        function handleDrop(event) {
            event.preventDefault();
            const dropZone = event.target.closest(&#x27;.drop-zone&#x27;);
            dropZone.classList.remove(&#x27;drag-over&#x27;);
            
            if (!draggedElement) return;
            
            const verse = draggedElement.dataset.verse;
            const position = parseInt(dropZone.dataset.position);
            
            // 更新放置区域内容
            dropZone.innerHTML = `
                &lt;span class=&quot;text-sm font-medium text-foreground&quot;&gt;${verse}&lt;/span&gt;
                &lt;div class=&quot;verse-number&quot;&gt;${position + 1}&lt;/div&gt;
            `;
            dropZone.classList.add(&#x27;filled&#x27;);
            dropZone.dataset.verse = verse;
            
            // 从原位置移除
            draggedElement.style.display = &#x27;none&#x27;;
            draggedElement = null;
            
            // 检查是否完成
            checkCompletion();
        }

        // 检查完成状态
        function checkCompletion() {
            const dropZones = document.querySelectorAll(&#x27;.drop-zone&#x27;);
            const placedVerses = [];
            
            dropZones.forEach((zone, index) =&gt; {
                const verse = zone.dataset.verse;
                if (verse) {
                    placedVerses[index] = verse;
                } else {
                    placedVerses[index] = null;
                }
            });
            
            // 检查是否所有位置都已填充
            if (placedVerses.every(verse =&gt; verse !== null &amp;&amp; verse !== undefined)) {
                // 检查顺序是否正确
                const isCorrect = placedVerses.every((verse, index) =&gt; verse === correctVerses[index]);
                
                if (isCorrect) {
                    showSuccess();
                } else {
                    // 可以在这里添加&quot;再试试看&quot;的提示
                    setTimeout(() =&gt; {
                        showHint();
                    }, 500);
                }
            }
        }

        // 显示成功信息
        function showSuccess() {
            // 播放成功音效
            const audio = document.getElementById(&#x27;successAudio&#x27;);
            audio.play().catch(e =&gt; console.log(&#x27;音频播放失败:&#x27;, e));
            
            // 显示成功动画
            const sortingArea = document.getElementById(&#x27;sortingArea&#x27;);
            sortingArea.classList.add(&#x27;success-animation&#x27;);
            
            // 显示成功消息
            setTimeout(() =&gt; {
                document.getElementById(&#x27;successMessage&#x27;).classList.remove(&#x27;hidden&#x27;);
            }, 500);
            
            // 添加庆祝动画
            anime({
                targets: &#x27;.drop-zone.filled&#x27;,
                scale: [1, 1.05, 1],
                backgroundColor: [&#x27;rgba(45, 89, 62, 0.1)&#x27;, &#x27;rgba(34, 197, 94, 0.2)&#x27;, &#x27;rgba(45, 89, 62, 0.1)&#x27;],
                duration: 1000,
                delay: anime.stagger(100),
                easing: &#x27;easeOutElastic(1, .8)&#x27;
            });
        }

        // 显示提示
        function showHint() {
            // 简单的提示动画
            anime({
                targets: &#x27;.drop-zone&#x27;,
                scale: [1, 1.02, 1],
                duration: 300,
                easing: &#x27;easeInOutQuad&#x27;
            });
        }

        // 隐藏成功消息
        function hideSuccessMessage() {
            document.getElementById(&#x27;successMessage&#x27;).classList.add(&#x27;hidden&#x27;);
        }

        // 重置游戏
        function resetGame() {
            // 重新初始化
            initGame();
            
            // 隐藏成功消息
            hideSuccessMessage();
            
            // 移除成功动画类
            document.getElementById(&#x27;sortingArea&#x27;).classList.remove(&#x27;success-animation&#x27;);
            
            // 重置动画
            anime({
                targets: &#x27;.draggable-verse&#x27;,
                translateY: [30, 0],
                opacity: [0, 1],
                duration: 800,
                delay: anime.stagger(100),
                easing: &#x27;easeOutExpo&#x27;
            });
        }

        // 朗读功能
        function toggleRecite() {
            const audio = document.getElementById(&#x27;reciteAudio&#x27;);
            const btn = document.getElementById(&#x27;reciteBtn&#x27;);
            const icon = document.getElementById(&#x27;reciteIcon&#x27;);
            const text = document.getElementById(&#x27;reciteText&#x27;);
            
            if (!isReciting) {
                // 开始朗读
                audio.play().then(() =&gt; {
                    isReciting = true;
                    btn.classList.add(&#x27;playing&#x27;);
                    icon.textContent = &#x27;⏸️&#x27;;
                    text.textContent = &#x27;停止朗读&#x27;;
                }).catch(e =&gt; {
                    console.log(&#x27;音频播放失败:&#x27;, e);
                    alert(&#x27;音频加载中，请稍后再试&#x27;);
                });
            } else {
                // 停止朗读
                audio.pause();
                audio.currentTime = 0;
                resetReciteButton();
            }
        }
        
        function resetReciteButton() {
            isReciting = false;
            const btn = document.getElementById(&#x27;reciteBtn&#x27;);
            const icon = document.getElementById(&#x27;reciteIcon&#x27;);
            const text = document.getElementById(&#x27;reciteText&#x27;);
            
            btn.classList.remove(&#x27;playing&#x27;);
            icon.textContent = &#x27;🎵&#x27;;
            text.textContent = &#x27;诗人朗读&#x27;;
        }

        // 页面加载完成后初始化
        document.addEventListener(&#x27;DOMContentLoaded&#x27;, function() {
            initGame();
            
            // 设置朗读音频结束事件
            const reciteAudio = document.getElementById(&#x27;reciteAudio&#x27;);
            reciteAudio.addEventListener(&#x27;ended&#x27;, resetReciteButton);
            
            // 入场动画
            anime({
                targets: &#x27;.hero-title&#x27;,
                translateY: [50, 0],
                opacity: [0, 1],
                duration: 1000,
                delay: 300,
                easing: &#x27;easeOutExpo&#x27;
            });
            
            anime({
                targets: &#x27;.card-hover, .recite-btn&#x27;,
                translateY: [30, 0],
                opacity: [0, 1],
                duration: 800,
                delay: anime.stagger(200, {start: 800}),
                easing: &#x27;easeOutExpo&#x27;
            });
        });

        // 触摸设备支持
        let touchStartY = 0;
        let touchElement = null;

        document.addEventListener(&#x27;touchstart&#x27;, function(e) {
            const target = e.target.closest(&#x27;.draggable-verse&#x27;);
            if (target) {
                touchStartY = e.touches[0].clientY;
                touchElement = target;
                target.classList.add(&#x27;dragging&#x27;);
            }
        });

        document.addEventListener(&#x27;touchmove&#x27;, function(e) {
            if (touchElement) {
                e.preventDefault();
                const touch = e.touches[0];
                const elementBelow = document.elementFromPoint(touch.clientX, touch.clientY);
                const dropZone = elementBelow?.closest(&#x27;.drop-zone&#x27;);
                
                // 移除所有drag-over类
                document.querySelectorAll(&#x27;.drop-zone&#x27;).forEach(zone =&gt; {
                    zone.classList.remove(&#x27;drag-over&#x27;);
                });
                
                // 添加到当前悬停的drop-zone
                if (dropZone) {
                    dropZone.classList.add(&#x27;drag-over&#x27;);
                }
            }
        });

        document.addEventListener(&#x27;touchend&#x27;, function(e) {
            if (touchElement) {
                const touch = e.changedTouches[0];
                const elementBelow = document.elementFromPoint(touch.clientX, touch.clientY);
                const dropZone = elementBelow?.closest(&#x27;.drop-zone&#x27;);
                
                if (dropZone) {
                    // 模拟drop事件
                    const verse = touchElement.dataset.verse;
                    const position = parseInt(dropZone.dataset.position);
                    
                    dropZone.innerHTML = `
                        &lt;span class=&quot;text-sm font-medium text-foreground&quot;&gt;${verse}&lt;/span&gt;
                        &lt;div class=&quot;verse-number&quot;&gt;${position + 1}&lt;/div&gt;
                    `;
                    dropZone.classList.add(&#x27;filled&#x27;);
                    dropZone.dataset.verse = verse;
                    
                    touchElement.style.display = &#x27;none&#x27;;
                    checkCompletion();
                }
                
                // 清理
                touchElement.classList.remove(&#x27;dragging&#x27;);
                document.querySelectorAll(&#x27;.drop-zone&#x27;).forEach(zone =&gt; {
                    zone.classList.remove(&#x27;drag-over&#x27;);
                });
                touchElement = null;
            }
        });
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

![](img/43b67f9cb10fd1b512d06eb58ab58a9c.png)

![](img/e4681fe9c70394d88d8e7435d562bc90.png)

# 四、课件呈现：效果超出想象

古诗互动课件已完成，操作简便，支持随机互动环节，课堂气氛更活跃。

![](img/cc5cc9512aa62a57365ca720f539edae.png)

[演示.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/P5fHbHcuwoJ8vMxV6b9cN1IjnPw)

这套由智能代码驱动的课件，允许学员随意拖动诗句位置，平台会自动核对答案并即时回馈。动画运行丝滑，界面设计雅致，很适合语文教学场景。它不止是一款辅助工具，更是一次可触摸的课堂体验。

# 五、跨学科应用：同一方法不同场景

在语文老师体验过智能生成的效果后，她提出了沉浸式教学的需求，于是我尝试制作了诗人创作的场景化课件。首个订单反响不错，随后陆续收到了数学和物理两个学科的制作委托。

## 1）语文场景：走进诗人创作时空

为了让课堂效果更出色，我又制作了一套帮助学生沉浸于诗人创作情境的课件。历史脉络与背景信息一目了然，配套插画也与诗词意境完美契合。

我只输入了一条简短指令：

> 生成杜甫创作《春望》的场景

系统依据指令调用大模型进行知识检索，生成匹配的图片，效果同样出色。整个场景包含诗人写作的动态演示和历史时间线展示。

动态展示共六页，完整呈现创作背景、诗人身处的境遇以及写作心境，沉浸感十足。

![](img/94ad200109b531b9f2a1c99e93ef28c3.png)

随后，我将生成的代码导入 WPS PPT，就得到了可直接用于课堂的动态演示。

![](img/8f033420d3ccb8793890a2f8f118626b.png)

[春望动态演示效果.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DoIgbyuDloH2UvxXGoWcIcf1ndg)

这套《春望》课件得到了初中语文老师的高度认可。让我更兴奋的是，这个模式可以轻松复制。在数学和物理课堂上尤其管用，既能解放数学老师的双手，又能让物理老师获得直观的实验讲解效果。

## 2）数学互动：除法闯关小程序

数学老师不想再打印枯燥的口算练习纸，希望有一个即时反馈的互动游戏。我借助「飞象」的智能逻辑，开发了一个能随机出题的除法程序。学生作答后点击提交，答对了，题目会打勾并缩小消失，得分加1；答错了，题目会抖动并提示“再试试看”。

我再次把需求交给 DeepSeek，让它帮我撰写提示词：

> 请你帮我写一套用于生成数学口算互动游戏（随机出题，动态判断对错）的提示词，要求排版合理、界面美观。

DeepSeek 输出了分四个步骤的操作指引。

### 阶段一：搭建游戏画面与整体风格

界面初始化与视觉风格定义，提示词如下：

> 建立一个宽1024像素、高768像素的数学口算游戏画布，背景用清爽柔和的浅蓝渐变色。

> 把画布分成三块区域：

1. **顶部标题条**：深蓝底，中间白色大字“口算大师挑战赛”，下面一行小字“除法运算，看谁算得又快又准！”。

1. **中间答题卡**：白色圆角矩形，带轻微阴影，悬浮在背景上方。

1. **底部操作栏**：放置主要交互按钮。

> 整体风格简洁现代，带科技教育感，使用圆角字体（如微软雅黑）和圆角矩形元素。

操作提示：这一步是在搭建舞台、定调基调。区域划分清楚，学生能迅速理解游戏结构。

### 阶段二：构建答题核心逻辑

实现随机出题与对错判断，提示词如下：

> 在【中间答题卡】的白色区域内实现以下核心逻辑：

1. **出题机制**：

+ 用智能逻辑，随机生成一道“两位数除以个位数”且能整除的除法算式（例如：56 ÷ 7 = ?）。

+ 算式字号巨大、清晰，居中对齐。等号后面是个问号“？”。

1. **作答交互**：

+ 在算式下方设一个数字键盘，包含0-9数字和“删除”、“提交”按钮。

+ 学生点击数字键时，输入的数字会显示在问号位置。

+ 点击“提交”按钮后，系统自动判断对错。

1. **即时回馈**：

+ **答对时**：算式和答案短暂变绿，播放简短的“正确”音效。卡片做轻微的“先放大再缩小”弹性动画，随后自动刷新下一题。

+ **答错时**：算式和答案短暂变红，伴随轻微左右抖动，弹出“再试试看！”提示，清空当前输入，让学生重新计算。

操作提示：这是游戏的“大脑”。重点是确保题目始终在设定难度范围内，反馈动画要明显但不令人烦躁。

这一步是游戏的核心关键，需要反复测试。如果代码跑不通，可以逐条输入上述提示词，直到程序可用。等这一流程跑通后，再添加积分和进度条等外围功能。

### 阶段三：加入游戏化元素与数据追踪

加入积分与进度系统，提示词如下：

> 在【顶部标题条】右侧加入计分板：

+ 设计成盾牌形图标，内部显示“得分：0”。

+ 每答对一题，分数自动加1，并配有数字滚动动画。

> 在【底部操作栏】加入以下元素：

1. **进度条**：一条初始为空的细长蓝色进度条，答对题数增加时会逐渐被绿色填充。

1. **统计信息**：显示“已挑战：X题”和“正确率：XX%”。

操作提示：游戏化元素是推动学生持续挑战的关键，积分和进度条能提供即时成就感。

### 阶段四：完善难度设置与总结界面

考虑到学生的能力差异，我为游戏增加了难度选择和成绩总结，提示词如下：

> 游戏开始前，创建一个开始页面，包含：

+ **难度选择按钮**：“初级（表内除法）”、“中级（两位数÷个位数）”、“高级（带余数除法）”。

+ 学生选择后游戏正式开始，出题难度随之变化。

> 当学生完成10题，或点击“结束挑战”按钮时，弹出总结面板：

+ 背景半透明，显示本次挑战最终得分、正确题数和正确率。

+ 根据得分给出不同评语和动画（例如：满分显示“数学天才！”，80分以上显示“表现优异！”）。

+ 提供“再玩一次”按钮，点击后重置所有数据，返回开始页面。

操作提示：难度选择让游戏更具包容性，总结面板为学习过程画上完美句号，并提供反思机会。

以上流程测试成功，最终演示效果便呈现出来了。

![](img/adf61ccf3d705862646f20e5cf685a61.png)

[数学口算演示.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/NpNVbMwTjok4unxySqVcLE1bnic)

## 3）物理模拟：小孔成像实时演示

物理老师想通过课件模拟小孔成像实验，我制作了三个可拖拽的滑块，分别控制“物体高度”、“小孔大小”和“物距”。

奇妙之处在于，滑块一拖动，右侧的光路图与成像效果就会实时变化：物距越远，像越小；小孔太大，像就越模糊……

![](img/f88c0e6d7e8aca7ae29db617a9ceb4de.png)

生成效果非常惊艳，对物理老师来说，这几乎零成本就把一套价值数千元的模拟实验室软件搬到了学生平板上。

![](img/ff8d4558e08b2e4ffd54625207eaae4f.png)

[小孔成像.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EbnablU2HoAM0cxND3icf4trnwd)

依托这个统一平台，我实现了“一套方法论，赋能全学科”。无需为每个学科重新学习新软件，制作效率呈指数级增长。

# 六、结语与展望

回顾整个历程，我的最大收获不是掌握某个新软件，而是完成了一次课件制作的认知重构，一次次交出了令自己满意的作品。

这次探索让我坚信，人工智能与教育的未来不在于炫技，而在于深度融合。

它正悄然推动一场静默的课堂革命，让教师从单向的知识传递者，转变为学习情境的搭建者、探索旅程的引路人。原本“做不到”的互动效果得以实现，课件也从“展示型”转向了“体验型”。

感谢赚钱，感谢龙哥，感谢整个“真诚、聚焦、利他”的赚钱生态。加入不足半年，我就能游刃有余地跑通副业，间接圆了教师梦，哈哈。

未来，我将继续探索人工智能与教育的深度融合，用技术推动课堂变革。
