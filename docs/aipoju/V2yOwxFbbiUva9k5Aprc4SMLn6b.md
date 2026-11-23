# 用AI编程赋能微课课件，让课堂实现真正的有效互动

> 来源：[https://xcnpidz82m12.feishu.cn/docx/CHBKdks3YoA2IYxpPQJc2RMunyd](https://xcnpidz82m12.feishu.cn/docx/CHBKdks3YoA2IYxpPQJc2RMunyd)

大家好，我是红红，一位80后宝妈。2025年5月，在家人的引荐下加入破局学习。

当时看到破局的精华帖《从小白到带家人组建AI代写团队，半年实现月入3W+》，同为宝妈的我非常感动。

当时我就链接了盖子老师，随后又在武汉的线下组局中见到真人。

盖子老师是一个非常真诚的人，我在他的指导下开始学习微课知识。结合在破局学到的AI技能，我很快达到要求，开始接单之旅。

那时正好是休产假的最后一个月，我很轻松就挣到了5位数。

![](img/44146f859718ea7fdafe7121db6cb20b.png)

前段时间看到洋哥在知识星球发布了一篇《AI洞察19：AI教育微课红利》，对于洋哥的判断，我是比较坚信的。国家对“人工智能+”的推动，几乎是无处不在的，更别说在教育这么重要的领域。

我自己就是通过AI教育微课代创作，实现了副业的从0到1的突破。

现在我将与大家分享我在做微课过程中的卡点与创作实操，重点讲述我最近刚跑通的利用AI编程赋能微课课件的经历，希望能帮到更多想要投入微课赛道的圈友。

顺便说一句，非常期待12月的破局行动营能给大家带来一波微课的福利。

# 一、破局之路：当教学创意撞上技术天花板

## 一）初遇微课制作卡点

这场奇妙的邂逅始于一位初中语文老师的合作邀约，目标是一个AI赋能教学的比赛案例。我交出了自以为不错的教学设计初稿，但老师的反馈让我既兴奋又棘手：

“设计很好，但我希望课堂互动环节能有真正的AI感——比如，一个能让学生亲手玩起来的古诗游戏，一个能让他们穿越回去感受诗人创作心境的沉浸式环节。”

我立刻心领神会，但大脑也开始警报作响。我知道，她想要的不是PPT里一段飞入的动画，也不是希沃白板上一个简单的拖拽分类。她想要的是具有智能反馈的交互逻辑和生成式的动态体验。

## 二）遭遇传统技术壁垒

为什么传统工具“做不了”？

PPT/Focusky/万彩动画：它们的动画是“预设路径”，学生点A出B，一切都在设计者的预料之中。无法实现诸如随机打乱诗句顺序让学生重构，或根据学生选择动态生成不同诗意画面这类“活”的交互。

希沃白板：它的互动组件是“标准化”的，像是乐高的固定模块。而老师想要的是定制化的、与《春望》这首诗意境深度绑定的独特交互，这超出了模块库的能力范围。

那一刻我清晰地意识到：不是老师的需求太超前，而是我们课件制作的工具箱该升级了。 教学的进化，正从“演示刺激”走向“体验沉浸”，我们必须找到新的生产力工具。

# 二、技术选型：我的“AI+互动课件”探索日记

在决定要迎难而上后，我开启了一段密集的技术调研。这个过程，更像是一个不断试错和排除的过程。

## 一）第一站：强化传统工具

我首先试图压榨现有工具的极限，用PPT的触发器制作复杂判断流程，用万彩尝试模拟场景……结果很快陷入困境：工程量指数级上升，但效果依旧僵硬死板。

我意识到，我是在用造马车的思维试图造汽车。

## 二）第二站：在AI编程助手的指引下“磕磕绊绊”

AI时代的编程就要借助AI工具来实现，我决定尝试用AI大模型写代码，于是满怀希望地开启了与代码生成AI的“结对编程”模式。

### 第一段插曲：与DeepSeek的“纸上谈兵”

我的第一个搭档是DeepSeek。我向它描述了制作古诗互动游戏的需求：“创建一个网页，有四句打乱的诗句可以拖拽排序，并能判断对错。”

它非常“慷慨”，立刻给了我一份完整的HTML、CSS和JavaScript代码。看着屏幕上密密麻麻的字符，我感觉自己像一个拿到了神秘藏宝图却不认识标记的探险家。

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

我试图在本地运行这些代码，但问题接踵而至：

+   代码中引用了一个外部库，我却不知道该如何引入。

+   拖拽起来卡顿，我想调整动画速度，却不知道去哪行代码里修改。

+   我想要排版美观、古风背景，却分不清该在CSS的哪个部分下手。

DeepSeek像一个知识渊博但缺乏教学耐心的伙伴，它能给出“答案”，却无法手把手教我如何“落地”。对于零基础的我而言，调试这些代码比从头学起还要困难，课件制作进度陷入了“代码能跑通，但效果出不来”的尴尬境地。

### 第二段插曲：与豆包的“隔靴搔痒”

接着，我转向了豆包。它的回答更“安全”和“笼统”，常常建议我“使用HTML5的Drag and Drop API”或“用CSS3实现动画”。这些正确的“名词”无法变成我屏幕上可用的“实物”。我需要的不是一个概念说明，而是一个立即可用、并可调整的解决方案。

## 三）核心顿悟：我需要的不是“代码本身”，而是“代码的能力”

这两段经历让我清醒地认识到：对于一个内容创作者，我的核心优势是教学设计能力和视觉表达，而不是成为程序员。

我的痛点不在于“获得代码”，而在于 “无障碍地驾驭代码能力，并将其可视化地表达出来”。

DeepSeek和豆包解决了“从无到有”的问题，但它们无法解决我面临的 “从有到好用”、“从通用到定制” 的最后一公里难题。我需要一个能理解我教学场景需求，并将代码能力封装成我所能理解的操作界面的“翻译官”和“施工队”。

## 四）转折点：遇见“低代码/无代码AI生成平台”

几经尝试无果，反复研究失败，最终还是想放弃，本能地想以技术有限回绝客户。但AI时代的教育赋能是大势所趋，且语文老师的需求也是实际教学所求，简单粗暴地回绝客户就算侥幸逃过一劫，那接到后面商单是否也要如此粗暴的回绝客户？

正是在这个迷茫的节点，我将搜索关键词从“课件制作”换成了 “AI生成互动动画” 。这才发现了一片新大陆——一批基于AI的网页动画生成平台。在经过多方对比和实操测试后，我最终锁定了 「飞象老师」。

## 五）制胜法宝：完美匹配小白需求

为什么是它？因为它精准地击中了我所有的痛点：

**“说人话”的创作方式：**不需要我写代码，只需要用自然语言向AI描述我想要的交互效果（例如：“创建一个可以随机打乱诗句并判断排序对错的区域”），它就能生成出可用的HTML5代码骨架。这解决了 “从0到1” 的核心难题。

**可视化“精修”能力：**生成的基础代码可以在一个可视化的编辑器里进行调整，比如修改位置、颜色、动画时长。这解决了 “从有到优” 的定制化需求，让我这个设计师能发挥审美优势。

**原生为教育互动而生：**平台内预设了很多课堂常用的互动模板（如拖拽、分类、选择题），极大地提升了效率，不像通用工具需要从头搭建。

**发布无忧：**最终生成的是一个标准的H5页面。一个链接，就能在学校的希沃大屏、学生的平板、家长的微信里无损打开，完美解决了跨平台兼容这个老大难问题。

从无奈，到试错，再到豁然开朗。这个过程让我明白，AI赋能教育，并不是一个遥远的口号。

希望我的这段探索经历，能为你带来一些启发。接下来，我们就可以进入最激动人心的实操部分了。

# 三、实操过程：从0到1打造古诗互动游戏

## 一）教学设计转译为交互逻辑

首先，我把语文老师的教学设计拆解为可交互的模块：诗句拼图（拖拽排序）、动态生成诗人创作动画（点击触发生平介绍）

## 二）使用“飞象老师”生成基础代码

为了生成我想要的对应的诗词互动效果，我把我的需求一句话丢给deepseek，让deepseek帮我输出提示词文字，然后借助「飞象老师」的AI编程模块：

![](img/b51b01067860f130d5f0d7e8d164128f.png)

输入提示词：

> 在画布左侧创建一个“诗句排序”互动区。

> 将《春望》的四联诗（国破山河在，城春草木深。感时花溅泪，恨别鸟惊心。烽火连三月，家书抵万金。白头搔更短，浑欲不胜簪。）拆分成八个独立的可拖拽矩形框。

> 这八个框的初始顺序是打乱的。学生需要将它们拖放到右侧的正确排序区域进行还原。

> 请提供判断逻辑：当所有诗句的顺序都正确时，显示“重构成功！”的提示，并播放一段表示成功的轻柔音效。如果顺序错误，则没有任何反应或提示“再试试看”。

![](img/b813da68b1b2b0f2bd408faa46dbbbb1.png)

AI自动生成HTML+CSS+JS基础代码

![](img/dd48fecc4fd42667fdcce0178bd2d9fe.png)

点击生成的文件，可实时预览排版，这时我们发现AI自动生成的元素布局有点失衡，影响观感，而且应用于实际课堂，学生操作起来还需要翻页，影响体验感。

![](img/da7f555b29564cda09b9c1d954ac07ea.png)

基于以上问题，我在此基础上进行参数调整与样式美化。

优化提示词：

> 【布局优化】

> 请检查画布上所有元素（标题、按钮、互动区）的对齐和间距。

> 使用“对齐工具”确保它们水平或垂直居中对齐，元素之间的间距保持均匀、舒适。

> 确保没有元素重叠或被边缘裁剪，整个布局整洁、平衡。

> 将当前左右两侧垂直排列的8句诗句改为四行两列的网格布局（每行显示两句，共四行）。确保所有元素保持在一个页面。

于是我得到了优化后的页面，简单明了易操作。

![](img/3922c666302de63875b3e6d1bfec7007.png)

## 三）调试与整合

考虑到学生学习水平有梯度，我尝试在游戏页面添加朗读古诗的音效。

提示词：

> 在页面上方增加一个朗读按钮，并采用模拟杜甫真人发音朗读诗词，当点击朗读按钮时，可真人朗读“国破山河在，城春草木深。感时花溅泪，恨别鸟惊心。烽火连三月，家书抵万金。白头搔更短，浑欲不胜簪。”

![](img/c2ad1330bd8760d5fbf2c67cf74c5075.png)

优化完后，全屏浏览生成的页面布局，满意后可点击下载，编程文件会保存至电脑上。

## 四）导入PPT课件

经过我的测试，将html代码上传至wps课件，需要先打开“和他人一起查看/编辑”权限。

用WPS打开PPT，这里需要点击右上角的分享按钮，打开“和他人一起查看/编辑”开关。

![](img/9f96938277594d484699d9e872a20ced.png)

点击插入，选择链接右边的“插入网页互动内容”按钮，插入HTML代码，复制代码并粘贴导入，点击PPT演示即可生成交互动画。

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

# 四、成果展示：效果远超预期

最终实现的古诗互动课件：方便操作且能实现随机互动效果。

![](img/cc5cc9512aa62a57365ca720f539edae.png)

[演示.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/P5fHbHcuwoJ8vMxV6b9cN1IjnPw)

AI编程生成的课件，可实现学生自由拖拽排序，系统自动判断正误并给出反馈。

动画流畅，界面美观，符合语文课堂氛围

我们创造的不仅仅是一个工具，更是一种可感知的教学体验。

# 五、技术复用：从语文到数学、物理

体验到AI生成的效果后，应语文老师的沉浸体验的诉求，我又尝试生成诗人创作场景。由于首单效果突出，我又陆续接到数学和物理科目的制作需求。

## 1）语文课堂：沉浸式体验

为了更好的呈现课堂效果，我又生成了方便学生沉浸式体验诗人创作场景的课件。时间线和历史背景都能清晰呈现，而且生成的配图能完美切合诗词意境。

这里我选择一句话输入提示词，提示词如下：

> 生成杜甫创作《春望》的场景

系统会根据指令搜索大数据模型完成知识检索并生成匹配的图片，输出的结果同样很可观，整个场景配有诗人创作的动态演示和历史时间线展示。

动态演示分为六页，完整展示诗人创作的历史背景、诗人的处境和创作心境，完全可以达到沉浸式体验的效果。

![](img/94ad200109b531b9f2a1c99e93ef28c3.png)

同样把生成的代码导入WPS的PPT课件中，然后得到可用于课堂的动态演示效果。

![](img/8f033420d3ccb8793890a2f8f118626b.png)

[春望动态演示效果.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DoIgbyuDloH2UvxXGoWcIcf1ndg)

《春望》课件的制作效果得到了初中语文老师的高度评价。但更让我兴奋的，是这种模式的强大复制力。尤其在数学课堂和物理课堂尤为受用，因其强大的模式能解放数学老师的双手、能为物理老师带来直观的实验讲解效果。

## 2）数学课堂：口算商互动游戏

当数学老师不想再打印枯燥的口算纸，希望做一个能即时反馈的互动游戏时，我用「飞象」的AI生成逻辑，创建了一个程序，能随机生成两位数除法算式。学生输入答案，点击提交——答对了，题目会有一个“打勾并缩小消失”的动画，同时得分“+1”；答错了，题目会抖动提示“再试试看”。

这里我还是把创作需求丢给deep seek，让它给我生成提示词。

> 请你为我生成用于生成数学口算商互动游戏（AI生成随机题目，动态反馈对错）的提示词，要求排版合理，布局美观。

deepseek会输出四步分步操作提示词

### 第一步：创建游戏画布与整体布局

初始化界面与风格定义，提示词如下：

> 创建一个数学口算游戏画布，尺寸为1024x768像素，背景使用干净、柔和的浅蓝色渐变。

> 将画布清晰地划分为三个功能区域：

1.  **顶部标题区**：背景为深蓝色带状，中央显示白色大字“口算大师挑战赛”，下方有一行小字“除法运算，看谁算得又快又准！”。

1.  **中央答题区**：一个醒目的白色圆角矩形卡片，带有轻微的阴影，使其浮于背景之上。

1.  **底部控制区**：放置主要交互按钮。

> 整体风格为简洁、现代的科技教育风，使用圆角字体（如微软雅黑）和圆角矩形元素。

操作提示：这一步是搭好舞台，定下基调。一个分区明确的界面能让学生立刻理解游戏结构。

### 第二步：构建核心答题逻辑模块

实现随机出题与答题判断，提示词如下：

> 在【中央答题区】的白色卡片内，实现以下核心逻辑：

1.  **题目生成**：

+   使用AI逻辑，随机生成一道“两位数 ÷ 一位数”且**能整除**的除法算式（例如：56 ÷ 7 = ?）。

+   算式文字应巨大、清晰，居中对齐。等号后是一个问号“？”。

1.  **答题交互**：

+   在算式下方，创建一个数字键盘，包含0-9的数字和“删除”、“提交”按钮。

+   当学生点击数字键时，输入的数字会显示在问号的位置。

+   点击“提交”按钮后，系统自动判断对错。

1.  **即时反馈**：

+   **答对时**：整个算式和答案短暂地变为绿色，并播放一个简短的“正确”音效。同时，算式卡片会有一个轻微的“放大再缩小”的弹性动画，然后题目自动刷新为下一道。

+   **答错时**：整个算式和答案短暂地变为红色，并伴随一个轻微的“左右抖动”动画。提示“再试试看！”，清空当前输入，让学生重新计算当前题目。

操作提示：这是游戏的“大脑”。重点是确保AI生成的题目始终在设定难度内，且反馈动画要明显但不令人烦躁。

**这**一步是游戏的核心关键，需反复测试。如果代码没有跑通，可逐一输入以上提示词，直至程序可用。待这一流程跑通后再添加积分和进度条等外围功能。

### 第三步：添加游戏化与数据追踪元素

加入积分与进度系统，提示词如下：

> 在【顶部标题区】的右侧，添加一个计分板：

+   设计为一个盾牌形图标，内部显示“得分：0”。

+   每当学生答对一题，分数自动+1，并有一个数字滚动的动画。

> 在【底部控制区】添加以下元素：

1.  **进度条**：一个细长的蓝色进度条，初始为空。随着答对题数的增加，进度条逐渐被绿色填充。

1.  **统计信息**：显示“已挑战：X题”和“正确率：XX%”。

操作提示：游戏化元素是驱动学生持续挑战的关键。积分和进度条提供了即时的成就感。

### 第四步：完善设置与总结画面

考虑到学生的能力梯度，给游戏添加难度选择与成绩总结，提示词如下：

> 在游戏开始前，创建一个开始页面，上面有：

+   **难度选择按钮**：“初级（表内除法）”、“中级（两位数÷一位数）”、“高级（带余数除法）”。

+   学生选择后，游戏才正式开始，出题难度根据选择变化。

> 当学生答完10题后，或点击“结束挑战”按钮时，弹出一个总结面板：

+   背景半透明，上面显示本次挑战的最终得分、正确题数和正确率。

+   根据得分给出不同的评语和动画（如：满分是“数学天才！”，80分以上是“表现优异！”）。

+   提供一个“再玩一次”按钮，点击后重置所有数据，回到开始页面。

操作提示：难度选择让游戏更具包容性，而总结面板则为学习过程画上一个完美的句号，并提供反思机会。

以上流程测试成功后，最终演示效果就出来了。

![](img/adf61ccf3d705862646f20e5cf685a61.png)

[数学口算演示.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/NpNVbMwTjok4unxySqVcLE1bnic)

## 3）物理课堂：小孔成像模拟实验

物理老师的微课诉求是希望通过课件模拟小孔成像实验，我做了三个可拖拽的滑块分别控制“物体高度”、“小孔大小”和“物距”。

最奇妙的是，随着滑块拖动，右侧的光路图和成像效果会实时变化：物距越远，像变小；小孔太大，像变模糊……

![](img/f88c0e6d7e8aca7ae29db617a9ceb4de.png)

生成的效果非常惊艳，对于物理老师来说，相当于把一套价值几千元的模拟实验室软件，用几乎零成本的方式搬到了学生平板上。

![](img/ff8d4558e08b2e4ffd54625207eaae4f.png)

[小孔成像.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EbnablU2HoAM0cxND3icf4trnwd)

通过这个统一平台，我实现了“一套方法论，赋能全学科” 。我不需要为每个科目重新学习新软件，制作效率呈指数级提升。

# 六、总结

回顾整个历程，我最大收获不是学会了一个新软件，而是完成了一次对课件制作的认知重构，完成了一次又一次满意的交付。

这次探索让我坚信，AI+教育的未来，不在于炫技，而在于深度融合。

它正悄然推动一场静默的课堂革命，让教师从知识的单向传授者，转变为学习情境的架构师、探索旅程的引导者。让原本“做不到”的互动效果成为可能，也让课件从“展示型”转向“体验型”。

感谢破局，感谢洋哥，感谢整个“真诚、聚焦、利他”的破局生态。让我在加入不到半年的时间，就可以游刃有余的跑通副业，还间接圆了我的教师梦，哈哈。

未来，我将继续探索AI+教育的深度融合，用技术推动课堂变革。