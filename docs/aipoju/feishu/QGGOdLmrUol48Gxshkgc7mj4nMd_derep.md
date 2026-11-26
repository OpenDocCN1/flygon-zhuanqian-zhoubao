# Claude 3.7 编程实力爆表，MATLAB 用户值得关注

> 来源：https://t4plzmhc07.feishu.cn/docx/QGGOdLmrUol48Gxshkgc7mj4nMd

各位好，我是XXX，算是大学生圈子里钻研 MATLAB 较深的一位。今天不聊我本人，主角是克劳德 3.7。

3.5 已经能帮我搞定大部分代码活儿。那么 3.7 能不能一口气解决代码难题？带着这个问题，我想聊聊我对 3.7 的看法：为何我称它为最强代码助手？为何 3.7 能够一次性消化成千上万行代码？它的编程表现为何让我出乎意料？下面我们就逐一拆解。

先插播一点行程：2 月 24 日动身前往重庆，2 月 25 日 3.7 正式发布，3 月 1 日抵家，正好赶着写这篇文章。

边玩边测，终于跑通，我愿意把它称为代码界的“最强打手”。

![](img/fda45b65adc2155eee1e47bc6cf07855.png)

![](img/d3c0e83f384b598e60b1199ce5cd2766.png)

正式进入主题前，先让大家欣赏一下重庆的美景。

![](img/2955f4991c60369b9f3e828a667a8e36.png)

![](img/cfc5f1ed76956e38b0952249c36496d0.png)

![](img/0de7fb4528e228b6a67be67c4d154989.png)

眼睛稍微休息一下，好了，咱们进入正题。

来看看我认为 3.7 最强的 10 个案例，视频已经剪好，供大家参考。

3.7 的视觉展示，哈哈哈。

具体包括下列内容：

1. 制作动画天气卡片  
2. 震撼的 3D 城市一镜到底  
3. 搭建 Next.js SaaS 营销模板  
4. 使用 p5.js 模拟鱼群  
5. 制作一个具有“自我意识”的贪吃蛇游戏  
6. 一次性打造“玻璃拟态”设计系统  
7. 一条指令生成 Minecraft 克隆版  
8. 通过摄像头，一次拍摄就能从手势生成音乐和人声  
9. 一次性完成《精灵宝可梦 红版》克隆  
10. 搭建 3D Claude Kart 赛车游戏（“在浏览器里为我构建一个名为 claudekart 的 3D 赛车游戏”）

![](img/4fd80e8f0ba9aa2178034c032eead7c8.png)

[十个.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/JQc4bZqXNocQjuxU5ftcLHSVnpd)

一口气看完这 10 个最强示例，是不是觉得 3.7 猛得离谱？就像某种顶级武器，我也看了，确实厉害。那真的能解放双手吗？

咱们继续深入研究。废话不多说，进入正题。

# 一、跃迁

我理解的“跃迁”，指的是产品跃迁、技术跃迁，乃至时代跃迁。

3.7 正好做到了这一点。

## 一）从 3.5 到 3.7

把 3.7 Sonnet 和前代 3.5 放在一起比，开个玩笑，不仅仅是 3.5 到 3.7 这么点数字变化，而是思维模式的根本转变。绝非普通迭代，而是一次真正的飞跃，足以重塑 AI 格局的跨越。听起来可能有点夸张，但并没有，请继续往下听。

### 1、3.5 的实力与局限

3.5 Sonnet 是 Anthropic 的主力模型，在各类基准测试中表现不俗。无论是文本理解、创意写作还是基础编程，都有不错的发挥。不过，面对复杂的数学推理、多步骤逻辑分析和大型程序处理时，依然存在明显短板。和传统模型一样，它被困在“快但不够严谨”的框架里。

3.5 虽然基础编程不错，但处理成千上万行的复杂程序时常常力不从心。而 3.7 则一举突破瓶颈，能够同时理解和处理大规模程序，实现从基础编程到全能编程的飞跃。这让开发者更轻松地进行整体程序分析和重构。我目前测试的是一次性输入 1500 行程序，着实吓人。

就拿我用 3.5 写 MATLAB 来说，碰到了两个问题：

1. 部分数学推理，公式给得不够规范。  
2. 处理大型程序时，给得不完整。

![](img/a5398f48867d661d96b793d5814ef781.png)

![](img/1da30a82cb8c49d1293f131a6bae5fc6.png)

### 2、3.7 的革命性突破

3.7 彻底打破了这一局限。它不是各项指标小幅提升，而是引入了混合推理模式这一革命性变革。在 MMLU、GSM8K 和 HumanEval 等测试中，3.7 不仅全面超越 3.5，甚至部分任务已经能与 Claude 3 Opus 媲美。特别是在代码理解和数学推理这种高度依赖深度思考的任务上，实现了跨代的跃迁。

它是怎么变强的？证据在哪？接着听我说，先说理论。

3.7 不仅能看懂代码，还能深入理解代码背后的逻辑和架构，并且支持迭代——这一点至关重要。它能给出更高效的重构方案，甚至检测出潜在的安全漏洞。这种深度代码洞察能力，源于其混合推理模式带来的深度思考能力，超越了 3.5 等传统模型的表面理解。

听得懂吗？为了写这篇文章，我翻了很多 PDF，呜呜呜。如果有不明白的地方，有在我。

GPT-4o 有一个功能：代码生成后如果出问题，下一次会基于该代码进行迭代。这一点非常关键。

可惜 GPT 的代码能力并不算顶尖，但把这个优势放到克劳德身上，那就是王炸了。

## 二）混合推理

### 1、从单一到双重思维

3.5 和其他传统大模型一样，只有一种思考模式——无论问题简单还是复杂，都用同样的思维深度处理。而 3.7 实现了“一个模型，两种思考方式”的突破：简单问题快速响应，复杂问题深度思考。这种双模式思维，让 AI 第一次具备了接近人类的思考灵活性。

### 2、自动化思维切换

更让人惊叹的是，3.7 能自主判断何时需要深度思考，何时可以快速响应。这种自动化的思维切换，让用户不必在不同模型间手动切换，大幅提升了使用体验。就像一个能自动调节思考深度的智能助手，既不会在简单问题上浪费时间，也不会在复杂问题上草率应对。

看完这两点理论，是不是觉得提升很大，甚至达到查派那个水平也不再是遥不可及？

插播一条，查派是谁，看下面就是查派，不多解释。咱们说正题。

![](img/36d1bee9f78ddd2b856aa44bb7cb3fd3.png)

有条件（时间）的可以看看。

### 3、打破速度与准确性

在 3.7 出现之前，AI 世界有一个无法回避的割裂：要么选像 3.5 这样的传统模型，获得快速但不够严谨的回答；要么转向专门的推理模型，忍受漫长等待，换取更高准确性。这种“非此即彼”的选择，让用户体验大打折扣。

看看对比，下图看。

![](img/108b25b1d8b0b2f4e8ff60c621d22ce0.png)

### 4、效率与智能的融合

通过混合推理模式，3.7 找到了速度、准确性和成本之间的最佳平衡点。它能在日常对话中保持 3.5 的流畅响应速度，又能在复杂问题上展现出接近专门推理模型的深度思考能力。这种平衡，让 AI 使用体验达到了前所未有的高度。

## 三）拥抱 Claude 3.7

3.7 的成功，证明了混合推理模式是 AI 发展的必然方向。就像人类思维会根据问题复杂度自动调整思考深度一样，未来的 AI 也将普遍采用这种自适应的思考方式。3.7 不是终点，而是开启了 AI 发展的新里程，标志着 AI 正从工具向伙伴转变。

优秀的工具需要用户精确控制，而优秀的伙伴则能主动理解需求，给予最合适的支持。3.7 正朝着后者大步迈进，让我们看到了 AI 未来的模样——更智能、更贴心、更人性化。

这就是 3.5 到 3.7 的飞跃：不是简单的数字增长，而是思维模式的革命性变革，是 AI 发展史上的一个重要里程碑。正如一些人常说的：“AI 时代，不进则退。”而 3.7 无疑走在了最前沿。

更好地理解，大家看表格。

![](img/f8b4b56e62b0484a404a0c0fd8e5be4f.png)

# 二、最强打手

## 一）为什么我把 3.7 称为“最强代码人”？

说到 AI 的编程能力，我体验过不少模型，从最早的 GPT-3.5 到后来的 3.5、GPT-4o，甚至专注推理的 DeepSeek R1。但 3.7 给我的震撼是前所未有的。它不仅仅是升级，而是颠覆！先给大家制造点期待，案例稍后上。

### 1、代码问题一次性解决

以往的模型在处理复杂代码问题时，往往需要多轮交互，一步步引导才能得到满意答案。而 3.7 几乎成了“一次性解决问题”的代名词。同样的问题，我可能需要和其他模型来回折腾 4-5 个回合，但 3.7 只需要一个回合就能给出完整、正确的解决方案。小了说，这大大提升了我写 MATLAB 代码的能力；大了说，是不是就能解放程序员的双手。

### 2、自我修正能力惊人

更令人惊叹的是它的自我修正能力。其他模型生成的代码常常需要人工检查和修正，而 3.7 会主动检查自己生成的代码，发现问题后立即修正。就像一位经验丰富的高级工程师，不仅能写代码，还会反复检查、优化自己的作品。给大家看个例子。

![](img/cf081295b6b57d8d9ce37d9e52404a32.png)

看到了吗，开始自我纠错了，开始复盘了。复盘很关键，人类又有多少人每天会对自己的工作进行复盘呢？

### 3、理解力超乎想象

随便丢给它一段晦涩难懂的旧代码，它不仅能看懂，还能精准指出其中的逻辑问题和性能瓶颈。有一次我拿一段有明显 bug 但运行不报错的复杂代码测试它，3.7 不仅立刻找出了隐藏的 bug，还解释了为什么这个 bug 在某些情况下不会被触发——这种洞察力简直匪夷所思！之前的案例看不了了，我的 3.7 到期了，emo。

案例看不了，我补充一个动态的吧。

strawberry 有几个 r 呢？三个。

接着问，可否动态？3.7 说：小菜一碟，直接出。

![](img/bb01da9395ac73d4d78c093b2a13248a.png)

## 二）为什么 3.7 能够一次性处理上千行代码？

面对上千行代码，普通模型往往会“吐血”，要么理解不全面，要么直接放弃。但 3.7 却能轻松应对，这种能力背后有何奥秘？

### 1、案例展示

#### 1）网页案例：太阳系运动效果

我自己测试了一个太阳系运动效果，就是下图那样，代码超过 400 行。我试过几个 AI 但都失败了——有的只能处理片段，有的虽然能生成但运行就崩溃。

我试了 3.7，结果一次性生成了完整可运行的代码！不仅实现了太阳系的核心功能——包括八大行星的精确轨道和自转速度，还贴心地加入了交互控制面板：加速、减速、显示/隐藏轨道和重置功能。更棒的是，点击任何行星还能查看详细信息。

最让人印象深刻的是代码的组织结构——清晰的模块化设计、专业的 Three.js 实现、优雅的动画控制逻辑。这种全面而深入的思考能力，完全超出了我们对 AI 的预期。看着这个流畅运行的太阳系模型，都惊叹不已——这哪是 AI，简直是天文+前端开发的资深专家！

![](img/eaed6d4fffb1b28878c12fb3f0bcbfb5.png)

[太阳系.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/LQ0sbLMrjoqAG8xMuVIcwByLnBf)

![](img/0062e54c724433fe158f07f2b285fd88.png)

![](img/2c88f085335a5888c975ea5da1a1e294.png)

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;太阳系行星运行效果展示&lt;/title&gt;
    &lt;style&gt;
        body {
            margin: 0;
            overflow: hidden;
            background-color: #000;
            font-family: Arial, sans-serif;
            color: white;
        }
        
        .container {
            width: 100%;
            height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            position: relative;
        }
        
        .solar-system {
            position: relative;
            width: 100%;
            height: 80vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        
        .sun {
            position: absolute;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: radial-gradient(circle at 30% 30%, #fff176 5%, #fdd835 20%, #f57f17 50%, #ff6f00 100%);
            box-shadow: 0 0 50px #ffa000, 0 0 100px #ff6f00;
            z-index: 10;
        }
        
        .orbit {
            position: absolute;
            border-radius: 50%;
            border: 1px dashed rgba(255, 255, 255, 0.2);
        }
        
        .planet {
            position: absolute;
            border-radius: 50%;
            transform-origin: center;
        }
        
        .mercury {
            width: 10px;
            height: 10px;
            background-color: #bdbdbd;
        }
        
        .venus {
            width: 15px;
            height: 15px;
            background-color: #ffab91;
        }
        
        .earth {
            width: 16px;
            height: 16px;
            background-color: #4fc3f7;
        }
        
        .mars {
            width: 14px;
            height: 14px;
            background-color: #ef5350;
        }
        
        .jupiter {
            width: 30px;
            height: 30px;
            background: radial-gradient(circle at 50% 50%, #fff59d 10%, #ffb74d 20%, #ff8a65 100%);
        }
        
        .saturn {
            width: 25px;
            height: 25px;
            background-color: #ffe082;
        }
        
        .saturn-ring {
            position: absolute;
            height: 4px;
            background-color: rgba(255, 224, 130, 0.7);
            border-radius: 50%;
            transform: rotateX(75deg);
        }
        
        .uranus {
            width: 18px;
            height: 18px;
            background-color: #80deea;
        }
        
        .neptune {
            width: 17px;
            height: 17px;
            background-color: #5c6bc0;
        }
        
        .controls {
            margin-top: 20px;
            display: flex;
            gap: 10px;
        }
        
        button {
            background-color: #2962ff;
            color: white;
            border: none;
            padding: 10px 15px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 14px;
            transition: background-color 0.3s;
        }
        
        button:hover {
            background-color: #0039cb;
        }
        
        .planet-info {
            position: absolute;
            top: 20px;
            left: 20px;
            background-color: rgba(0, 0, 0, 0.7);
            padding: 15px;
            border-radius: 5px;
            max-width: 250px;
        }
        
        .planet-name {
            margin-top: 0;
            color: #ffab00;
        }
        
        .star {
            position: absolute;
            background-color: white;
            border-radius: 50%;
        }
        
        @media (max-width: 768px) {
            .sun {
                width: 40px;
                height: 40px;
            }
            
            .controls {
                flex-direction: column;
            }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;container&quot;&gt;
        &lt;div class=&quot;planet-info&quot;&gt;
            &lt;h3 class=&quot;planet-name&quot;&gt;太阳系&lt;/h3&gt;
            &lt;p&gt;太阳系由太阳及其周围的天体组成，包括八大行星、矮行星、卫星、小行星、彗星等。&lt;/p&gt;
            &lt;p&gt;点击行星可查看详细信息&lt;/p&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;solar-system&quot;&gt;
            &lt;div class=&quot;sun&quot; id=&quot;sun&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 水星 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;mercury-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet mercury&quot; id=&quot;mercury&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 金星 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;venus-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet venus&quot; id=&quot;venus&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 地球 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;earth-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet earth&quot; id=&quot;earth&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 火星 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;mars-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet mars&quot; id=&quot;mars&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 木星 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;jupiter-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet jupiter&quot; id=&quot;jupiter&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 土星 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;saturn-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet saturn&quot; id=&quot;saturn&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;saturn-ring&quot; id=&quot;saturn-ring&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 天王星 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;uranus-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet uranus&quot; id=&quot;uranus&quot;&gt;&lt;/div&gt;
            
            &lt;!-- 海王星 --&gt;
            &lt;div class=&quot;orbit&quot; id=&quot;neptune-orbit&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;planet neptune&quot; id=&quot;neptune&quot;&gt;&lt;/div&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;controls&quot;&gt;
            &lt;button id=&quot;speed-up&quot;&gt;加速&lt;/button&gt;
            &lt;button id=&quot;speed-down&quot;&gt;减速&lt;/button&gt;
            &lt;button id=&quot;toggle-orbits&quot;&gt;显示/隐藏轨道&lt;/button&gt;
            &lt;button id=&quot;reset&quot;&gt;重置&lt;/button&gt;
        &lt;/div&gt;
    &lt;/div&gt;

    &lt;script&gt;
        // 创建星空背景
        function createStars() {
            const container = document.querySelector(&#x27;.container&#x27;);
            const starCount = 200;
            
            for (let i = 0; i &lt; starCount; i++) {
                const star = document.createElement(&#x27;div&#x27;);
                star.classList.add(&#x27;star&#x27;);
                
                // 随机大小和位置
                const size = Math.random() * 2;
                star.style.width = `${size}px`;
                star.style.height = `${size}px`;
                star.style.left = `${Math.random() * 100}%`;
                star.style.top = `${Math.random() * 100}%`;
                
                // 随机闪烁动画
                star.style.opacity = Math.random();
                star.style.animation = `twinkle ${2 + Math.random() * 3}s infinite`;
                
                container.appendChild(star);
            }
        }
        
        // 行星数据
        const planetData = {
            mercury: {
                name: &quot;水星&quot;,
                distance: 50,
                speed: 4.1,
                description: &quot;水星是太阳系中最小且最靠近太阳的行星，没有卫星。它的表面覆盖着撞击坑，类似于月球。&quot;
            },
            venus: {
                name: &quot;金星&quot;,
                distance: 70,
                speed: 1.6,
                description: &quot;金星是太阳系中第二颗行星，也是太阳系中最热的行星，表面温度可达462°C，足以熔化铅。&quot;
            },
            earth: {
                name: &quot;地球&quot;,
                distance: 100,
                speed: 1,
                description: &quot;地球是已知唯一有生命的行星，拥有液态水和适宜的大气层。地球有一个自然卫星：月球。&quot;
            },
            mars: {
                name: &quot;火星&quot;,
                distance: 150,
                speed: 0.5,
                description: &quot;火星是太阳系中的第四颗行星，被称为&#x27;红色星球&#x27;，因其表面富含氧化铁（铁锈）。火星有两个小卫星：火卫一和火卫二。&quot;
            },
            jupiter: {
                name: &quot;木星&quot;,
                distance: 250,
                speed: 0.08,
                description: &quot;木星是太阳系中最大的行星，是一个气态巨行星，主要由氢和氦组成。木星有79颗已知的卫星，其中最大的四颗是伽利略卫星。&quot;
            },
            saturn: {
                name: &quot;土星&quot;,
                distance: 350,
                speed: 0.03,
                description: &quot;土星以其显著的环系统而闻名，这些环主要由冰粒子和岩石碎片组成。土星有82颗已确认的卫星。&quot;
            },
            uranus: {
                name: &quot;天王星&quot;,
                distance: 400,
                speed: 0.01,
                description: &quot;天王星是太阳系中第七颗行星，是一个冰巨行星。它的自转轴几乎平行于轨道平面，使其看起来像是&#x27;侧躺&#x27;着。&quot;
            },
            neptune: {
                name: &quot;海王星&quot;,
                distance: 450,
                speed: 0.006,
                description: &quot;海王星是太阳系中最远的行星（自冥王星被重新归类为矮行星后），是一个风暴活跃的冰巨行星。&quot;
            }
        };
        
        // 初始化
        document.addEventListener(&#x27;DOMContentLoaded&#x27;, () =&gt; {
            createStars();
            
            const solarSystem = document.querySelector(&#x27;.solar-system&#x27;);
            const center = {
                x: solarSystem.offsetWidth / 2,
                y: solarSystem.offsetHeight / 2
            };
            
            let scale = Math.min(window.innerWidth, window.innerHeight) / 1000;
            let speedMultiplier = 1;
            
            // 调整缩放比例
            function updateScale() {
                scale = Math.min(window.innerWidth, window.innerHeight) / 1000;
                
                // 重新计算轨道大小
                Object.keys(planetData).forEach(planet =&gt; {
                    const orbit = document.getElementById(`${planet}-orbit`);
                    const scaledDistance = planetData[planet].distance * scale;
                    
                    orbit.style.width = `${scaledDistance * 2}px`;
                    orbit.style.height = `${scaledDistance * 2}px`;
                    
                    // 土星环
                    if (planet === &#x27;saturn&#x27;) {
                        const saturnRing = document.getElementById(&#x27;saturn-ring&#x27;);
                        saturnRing.style.width = `${45 * scale}px`;
                    }
                });
            }
            
            // 初始化轨道
            Object.keys(planetData).forEach(planet =&gt; {
                const orbit = document.getElementById(`${planet}-orbit`);
                const scaledDistance = planetData[planet].distance * scale;
                
                orbit.style.width = `${scaledDistance * 2}px`;
                orbit.style.height = `${scaledDistance * 2}px`;
                orbit.style.left = `calc(50% - ${scaledDistance}px)`;
                orbit.style.top = `calc(50% - ${scaledDistance}px)`;
            });
            
            // 土星环
            const saturnRing = document.getElementById(&#x27;saturn-ring&#x27;);
            saturnRing.style.width = `${45 * scale}px`;
            
            // 动画
            let animationFrameId;
            let time = 0;
            
            function animate() {
                time += 0.01 * speedMultiplier;
                
                // 更新行星位置
                Object.keys(planetData).forEach(planet =&gt; {
                    const planetElement = document.getElementById(planet);
                    const planetObj = planetData[planet];
                    const angle = time * planetObj.speed;
                    
                    const scaledDistance = planetObj.distance * scale;
                    const x = center.x + scaledDistance * Math.cos(angle);
                    const y = center.y + scaledDistance * Math.sin(angle);
                    
                    planetElement.style.left = `${x}px`;
                    planetElement.style.top = `${y}px`;
                    
                    // 土星环
                    if (planet === &#x27;saturn&#x27;) {
                        saturnRing.style.left = `${x - 20 * scale}px`;
                        saturnRing.style.top = `${y + 12.5 * scale}px`;
                    }
                });
                
                animationFrameId = requestAnimationFrame(animate);
            }
            
            // 开始动画
            animate();
            
            // 窗口大小改变时重新计算
            window.addEventListener(&#x27;resize&#x27;, () =&gt; {
                const solarSystem = document.querySelector(&#x27;.solar-system&#x27;);
                center.x = solarSystem.offsetWidth / 2;
                center.y = solarSystem.offsetHeight / 2;
                updateScale();
            });
            
            // 点击行星显示信息
            Object.keys(planetData).forEach(planet =&gt; {
                const planetElement = document.getElementById(planet);
                planetElement.addEventListener(&#x27;click&#x27;, () =&gt; {
                    const planetInfo = document.querySelector(&#x27;.planet-info&#x27;);
                    const planetName = document.querySelector(&#x27;.planet-name&#x27;);
                    
                    planetName.textContent = planetData[planet].name;
                    planetInfo.innerHTML = `
                        &lt;h3 class=&quot;planet-name&quot;&gt;${planetData[planet].name}&lt;/h3&gt;
                        &lt;p&gt;${planetData[planet].description}&lt;/p&gt;
                    `;
                });
            });
            
            // 点击太阳显示太阳信息
            document.getElementById(&#x27;sun&#x27;).addEventListener(&#x27;click&#x27;, () =&gt; {
                const planetInfo = document.querySelector(&#x27;.planet-info&#x27;);
                planetInfo.innerHTML = `
                    &lt;h3 class=&quot;planet-name&quot;&gt;太阳&lt;/h3&gt;
                    &lt;p&gt;太阳是太阳系的中心天体，是一颗G型主序星，直径约为1,392,000公里，质量为太阳系总质量的99.86%。&lt;/p&gt;
                    &lt;p&gt;太阳通过核聚变产生能量，是地球上几乎所有能量的来源。&lt;/p&gt;
                `;
            });
            
            // 控制按钮
            document.getElementById(&#x27;speed-up&#x27;).addEventListener(&#x27;click&#x27;, () =&gt; {
                speedMultiplier *= 1.5;
            });
            
            document.getElementById(&#x27;speed-down&#x27;).addEventListener(&#x27;click&#x27;, () =&gt; {
                speedMultiplier *= 0.75;
            });
            
            document.getElementById(&#x27;toggle-orbits&#x27;).addEventListener(&#x27;click&#x27;, () =&gt; {
                const orbits = document.querySelectorAll(&#x27;.orbit&#x27;);
                orbits.forEach(orbit =&gt; {
                    orbit.style.display = orbit.style.display === &#x27;none&#x27; ? &#x27;block&#x27; : &#x27;none&#x27;;
                });
            });
            
            document.getElementById(&#x27;reset&#x27;).addEventListener(&#x27;click&#x27;, () =&gt; {
                cancelAnimationFrame(animationFrameId);
                time = 0;
                speedMultiplier = 1;
                animate();
            });
        });

        // 添加闪烁动画
        const style = document.createElement(&#x27;style&#x27;);
        style.textContent = `
            @keyframes twinkle {
                0% { opacity: 0.2; }
                50% { opacity: 1; }
                100% { opacity: 0.2; }
            }
        `;
        document.head.appendChild(style);
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

2）MATLAB 实战：智能清缴系统

说到用四百行代码就能搞定一个复杂系统，总有人会不以为然：MATLAB 真的能做到吗？要知道，前面聊到的那些，说的是网页类应用。

不过，在实际客户项目中，情况完全不同。这笔价值 5000 米的订单，核心部分正是由 Claude 3.7 用 MATLAB 实现的智能清缴系统战场态势分析界面。虽然不展开说其他细节，但单看代码量，已经逼近 400 行，却承载了海量算法与数据处理逻辑。

打开系统界面，你会发现功能布局分得很清楚：左边是二维战场态势图，实时呈现友军部队、敌方目标以及无人平台的位置；右上角是目标威胁评估模块，给出不同类型目标的成功评分；右下角则是攻击决策信息面板，同步更新打击成功率与命中概率分析；此外还有系统状态监控，确保各项运行指标尽在掌握。

更令人印象深刻的是背后的数学模型。Claude 3.7 生成的代码里，藏着贝叶斯网络风险评估、多层神经网络威胁打分、马尔可夫决策过程的最优打击策略生成等前沿算法。这些专业且复杂的模块，它都处理得很从容。不仅如此，代码还做了效率优化——用向量化运算取代传统循环，使处理速度提升了大约 40%。

开发这样一个跨领域的系统，光懂 MATLAB 语法远远不够，还需要军事决策、运筹学和人工智能等多方知识的交叉。而 Claude 3.7 的表现，早已不像一个普通工具，它更像一位精通多学科、能独立扛起系统架构重任的专家。

![](img/520ab419a15b248e0693eb0f53d1ebd9.png)

![](img/fc43e87e2301ed34f948b00844dff303.png)

```
%% 地面无人平台智能清剿系统 - 攻击决策子系统
% 支持中文显示版本
%% 初始化
clear; clc; close all;
% 设置随机种子
rng(123);
%% 参数设置
% 环境参数
mapSize = [100, 100];       % 地图大小 (米)
obstacleCount = 15;         % 障碍物数量
targetCount = 5;            % 目标数量
friendlyCount = 3;          % 友方单位数量
simulationSteps = 50;       % 模拟步数
% 无人平台参数
ugv = struct;
ugv.position = [50, 20];    % 初始位置
ugv.sensorRange = 35;       % 传感器范围
ugv.weaponRange = 25;       % 武器范围
ugv.weaponAccuracy = 0.85;  % 武器精度
ugv.ammo = 15;              % 弹药量
ugv.state = &#x27;巡逻中&#x27;;      % 初始状态
% 目标参数
targetTypes = {&#x27;步兵&#x27;, &#x27;狙击手&#x27;, &#x27;轻型车辆&#x27;, &#x27;无人机&#x27;};
targetColors = {[0.8,0.2,0.2], [0.9,0.1,0.1], [0.7,0.3,0.2], [0.8,0.3,0.1]};
% 攻击决策参数
minThreatForAttack = 0.55;  % 攻击决策的最小威胁阈值
%% 创建环境
% 随机生成障碍物
obstacles = rand(obstacleCount, 2) .* mapSize;
obstacleSize = 3 + 2*rand(obstacleCount, 1);
% 随机生成友方单位
friendlyUnits = rand(friendlyCount, 2) .* mapSize;
% 创建目标
targets = struct;
for i = 1:targetCount
    typeIdx = randi(length(targetTypes));
    
    targets(i).position = rand(1, 2) .* mapSize;
    angle = rand * 2 * pi;
    targets(i).velocity = (1 + rand) * [cos(angle), sin(angle)];
    targets(i).type = targetTypes{typeIdx};
    targets(i).color = targetColors{typeIdx};
    targets(i).threatLevel = 0.3 + 0.6*rand;
    targets(i).active = true;
    targets(i).detected = false;
end
%% 创建图形界面
% 设置颜色主题
backgroundColor = [0.1 0.1 0.1];
textColor = [1 1 1];
gridColor = [0.3 0.3 0.3];
% 设置字体为支持中文的字体
try
    % 尝试设置为微软雅黑
    set(0, &#x27;DefaultAxesFontName&#x27;, &#x27;Microsoft YaHei&#x27;);
    set(0, &#x27;DefaultTextFontName&#x27;, &#x27;Microsoft YaHei&#x27;);
    set(0, &#x27;DefaultUIControlFontName&#x27;, &#x27;Microsoft YaHei&#x27;);
catch
    try
        % 如果失败，尝试设置为宋体
        set(0, &#x27;DefaultAxesFontName&#x27;, &#x27;SimSun&#x27;);
        set(0, &#x27;DefaultTextFontName&#x27;, &#x27;SimSun&#x27;);
        set(0, &#x27;DefaultUIControlFontName&#x27;, &#x27;SimSun&#x27;);
    catch
        % 如果都失败，使用默认字体
        warning(&#x27;无法设置中文字体，可能会导致中文显示不正常&#x27;);
    end
end
% 创建主窗口
figure(&#x27;Position&#x27;, [50, 50, 1000, 700], &#x27;Color&#x27;, backgroundColor, ...
       &#x27;Name&#x27;, &#x27;地面无人平台智能清剿系统&#x27;);
% 创建主地图显示区域
mapAxes = subplot(&#x27;Position&#x27;, [0.05, 0.3, 0.6, 0.65]);
hold on;
axis equal;
axis([0 mapSize(1) 0 mapSize(2)]);
title(&#x27;智能清剿系统战场态势&#x27;, &#x27;Color&#x27;, textColor, &#x27;FontSize&#x27;, 14);
xlabel(&#x27;X (米)&#x27;, &#x27;Color&#x27;, textColor);
ylabel(&#x27;Y (米)&#x27;, &#x27;Color&#x27;, textColor);
set(mapAxes, &#x27;Color&#x27;, backgroundColor, &#x27;XColor&#x27;, textColor, &#x27;YColor&#x27;, textColor, &#x27;GridColor&#x27;, gridColor);
grid on;
% 绘制障碍物
for i = 1:obstacleCount
    viscircles([obstacles(i,1), obstacles(i,2)], obstacleSize(i), &#x27;Color&#x27;, [0.4 0.4 0.4], &#x27;LineWidth&#x27;, 1);
end
% 绘制友方单位
plot(friendlyUnits(:,1), friendlyUnits(:,2), &#x27;p&#x27;, &#x27;MarkerSize&#x27;, 10, &#x27;MarkerFaceColor&#x27;, [0.2 0.7 0.2], ...
     &#x27;MarkerEdgeColor&#x27;, textColor, &#x27;LineWidth&#x27;, 1.5);
% 绘制目标
targetMarkers = gobjects(targetCount, 1);
for i = 1:targetCount
    targetMarkers(i) = plot(targets(i).position(1), targets(i).position(2), &#x27;o&#x27;, ...
                         &#x27;MarkerSize&#x27;, 8, &#x27;MarkerFaceColor&#x27;, targets(i).color, ...
                         &#x27;MarkerEdgeColor&#x27;, textColor, &#x27;LineWidth&#x27;, 1.5);
end
% 绘制UGV
ugvMarker = plot(ugv.position(1), ugv.position(2), &#x27;s&#x27;, &#x27;MarkerSize&#x27;, 12, ...
                &#x27;MarkerFaceColor&#x27;, [0.1 0.4 0.8], &#x27;MarkerEdgeColor&#x27;, textColor, &#x27;LineWidth&#x27;, 2);
% UGV传感器范围
sensorCircle = viscircles(ugv.position, ugv.sensorRange, &#x27;Color&#x27;, [0.3 0.6 0.9, 0.3], ...
                       &#x27;LineStyle&#x27;, &#x27;--&#x27;, &#x27;LineWidth&#x27;, 1.5);
% UGV武器范围
weaponCircle = viscircles(ugv.position, ugv.weaponRange, &#x27;Color&#x27;, [0.9 0.3 0.3, 0.3], ...
                       &#x27;LineStyle&#x27;, &#x27;:&#x27;, &#x27;LineWidth&#x27;, 1.5);
% 绘制图例
legend(&#x27;友方单位&#x27;, &#x27;目标&#x27;, &#x27;无人平台&#x27;, &#x27;TextColor&#x27;, textColor, &#x27;Location&#x27;, &#x27;southeast&#x27;, ...
       &#x27;Color&#x27;, [0.2 0.2 0.2], &#x27;EdgeColor&#x27;, [0.5 0.5 0.5]);
% 创建威胁评估面板
threatAxes = subplot(&#x27;Position&#x27;, [0.7, 0.55, 0.25, 0.4]);
targetNames = cell(1, targetCount);
for i = 1:targetCount
    targetNames{i} = sprintf(&#x27;目标 %d (%s)&#x27;, i, targets(i).type);
end
threatScores = zeros(1, targetCount);
for i = 1:targetCount
    threatScores(i) = targets(i).threatLevel;
end
threatBars = barh(1:targetCount, threatScores);
set(gca, &#x27;YTick&#x27;, 1:targetCount, &#x27;YTickLabel&#x27;, targetNames, ...
    &#x27;Color&#x27;, backgroundColor, &#x27;XColor&#x27;, textColor, &#x27;YColor&#x27;, textColor);
title(&#x27;目标威胁评估&#x27;, &#x27;Color&#x27;, textColor, &#x27;FontSize&#x27;, 14);
xlabel(&#x27;威胁评分&#x27;, &#x27;Color&#x27;, textColor);
grid on;
hold on;
% 绘制攻击阈值线
thresholdLine = line([minThreatForAttack, minThreatForAttack], [0, targetCount+1], ...
                      &#x27;Color&#x27;, &#x27;r&#x27;, &#x27;LineStyle&#x27;, &#x27;--&#x27;, &#x27;LineWidth&#x27;, 2);
text(minThreatForAttack+0.05, targetCount*0.8, &#x27;攻击阈值&#x27;, &#x27;Color&#x27;, &#x27;r&#x27;);
xlim([0 1]);
% 创建攻击决策信息面板
infoPanel = uipanel(&#x27;Title&#x27;, &#x27;攻击决策信息&#x27;, &#x27;FontSize&#x27;, 12, ...
                   &#x27;BackgroundColor&#x27;, backgroundColor, &#x27;ForegroundColor&#x27;, textColor, ...
                   &#x27;Position&#x27;, [0.7, 0.3, 0.25, 0.2], &#x27;BorderType&#x27;, &#x27;line&#x27;, ...
                   &#x27;HighlightColor&#x27;, [0.5 0.5 0.5]);
infoText = uicontrol(&#x27;Parent&#x27;, infoPanel, &#x27;Style&#x27;, &#x27;text&#x27;, ...
                    &#x27;Units&#x27;, &#x27;normalized&#x27;, &#x27;Position&#x27;, [0.05, 0.05, 0.9, 0.9], ...
                    &#x27;FontSize&#x27;, 10, ...
                    &#x27;BackgroundColor&#x27;, backgroundColor, &#x27;ForegroundColor&#x27;, textColor, ...
                    &#x27;HorizontalAlignment&#x27;, &#x27;left&#x27;, ...
                    &#x27;String&#x27;, &#x27;系统初始化完成，等待目标检测...&#x27;);
% 创建系统状态面板
statusPanel = uipanel(&#x27;Title&#x27;, &#x27;系统状态&#x27;, &#x27;FontSize&#x27;, 12, ...
                     &#x27;BackgroundColor&#x27;, backgroundColor, &#x27;ForegroundColor&#x27;, textColor, ...
                     &#x27;Position&#x27;, [0.05, 0.05, 0.9, 0.2], &#x27;BorderType&#x27;, &#x27;line&#x27;, ...
                     &#x27;HighlightColor&#x27;, [0.5 0.5 0.5]);
% 弹药状态显示
ammoDisplay = uicontrol(&#x27;Parent&#x27;, statusPanel, &#x27;Style&#x27;, &#x27;text&#x27;, ...
                      &#x27;Units&#x27;, &#x27;normalized&#x27;, &#x27;Position&#x27;, [0.05, 0.4, 0.2, 0.5], ...
                      &#x27;FontSize&#x27;, 12, ...
                      &#x27;BackgroundColor&#x27;, backgroundColor, &#x27;ForegroundColor&#x27;, textColor, ...
                      &#x27;HorizontalAlignment&#x27;, &#x27;center&#x27;, ...
                      &#x27;String&#x27;, [&#x27;弹药: &#x27; num2str(ugv.ammo)]);
% 系统时间显示
timeDisplay = uicontrol(&#x27;Parent&#x27;, statusPanel, &#x27;Style&#x27;, &#x27;text&#x27;, ...
                      &#x27;Units&#x27;, &#x27;normalized&#x27;, &#x27;Position&#x27;, [0.3, 0.4, 0.2, 0.5], ...
                      &#x27;FontSize&#x27;, 12, ...
                      &#x27;BackgroundColor&#x27;, backgroundColor, &#x27;ForegroundColor&#x27;, textColor, ...
                      &#x27;HorizontalAlignment&#x27;, &#x27;center&#x27;, ...
                      &#x27;String&#x27;, &#x27;时间: 0 步&#x27;);
% 系统状态显示
stateDisplay = uicontrol(&#x27;Parent&#x27;, statusPanel, &#x27;Style&#x27;, &#x27;text&#x27;, ...
                       &#x27;Units&#x27;, &#x27;normalized&#x27;, &#x27;Position&#x27;, [0.55, 0.4, 0.2, 0.5], ...
                       &#x27;FontSize&#x27;, 12, ...
                       &#x27;BackgroundColor&#x27;, backgroundColor, &#x27;ForegroundColor&#x27;, textColor, ...
                       &#x27;HorizontalAlignment&#x27;, &#x27;center&#x27;, ...
                       &#x27;String&#x27;, [&#x27;状态: &#x27; ugv.state]);
% 攻击结果显示
resultDisplay = uicontrol(&#x27;Parent&#x27;, statusPanel, &#x27;Style&#x27;, &#x27;text&#x27;, ...
                       &#x27;Units&#x27;, &#x27;normalized&#x27;, &#x27;Position&#x27;, [0.8, 0.4, 0.15, 0.5], ...
                       &#x27;FontSize&#x27;, 12, ...
                       &#x27;BackgroundColor&#x27;, backgroundColor, &#x27;ForegroundColor&#x27;, textColor, ...
                       &#x27;HorizontalAlignment&#x27;, &#x27;center&#x27;, ...
                       &#x27;String&#x27;, &#x27;命中: 0/0&#x27;);
%% 辅助函数
% 目标检测函数
function detected = detectTarget(ugvPos, targetPos, sensorRange)
    distance = norm(targetPos - ugvPos);
    detected = (distance &lt;= sensorRange);
end
% 威胁评估函数
function [threatScore, threatColor] = assessThreat(target, ugvPos, friendlyUnits)
    % 基础威胁
    baseThreat = target.threatLevel;
    
    % 基于距离的威胁 (越近威胁越大)
    distance = norm(target.position - ugvPos);
    distanceFactor = max(0.3, min(1, 30/distance));
    
    % 基于与友方单位接近程度的威胁
    minFriendlyDist = inf;
    for i = 1:size(friendlyUnits, 1)
        dist = norm(target.position - friendlyUnits(i, :));
        minFriendlyDist = min(minFriendlyDist, dist);
    end
    friendlyFactor = max(0.3, min(1, 15/minFriendlyDist));
    
    % 计算最终威胁评分 (加权平均)
    threatScore = baseThreat * 0.6 + distanceFactor * 0.3 + friendlyFactor * 0.1;
    
    % 威胁限制在 [0, 1] 范围内
    threatScore = max(0, min(1, threatScore));
    
    % 根据威胁生成颜色
    if threatScore &gt;= 0.7
        threatColor = [0.9, 0.1, 0.1]; % 高威胁 - 红色
    elseif threatScore &gt;= 0.4
        threatColor = [0.9, 0.5, 0.1]; % 中威胁 - 橙色
    else
        threatColor = [0.1, 0.8, 0.1]; % 低威胁 - 绿色
    end
end
% 弹道修正函数
function hitProbability = ballisticCorrection(ugvPos, targetPos, targetVel, weaponAccuracy)
    % 计算距离
    distance = norm(targetPos - ugvPos);
    
    % 基于距离调整命中概率
    distanceFactor = max(0.4, 1 - distance/50);
    
    % 计算目标速度的影响
    velocityFactor = max(0.6, 1 - norm(targetVel)/5);
    
    % 最终命中概率
    hitProbability = weaponAccuracy * distanceFactor * velocityFactor;
end
% 攻击决策函数
function [decision, hitProb] = makeAttackDecision(ugv, target, friendlyUnits, minThreatThreshold)
    % 默认不攻击
    decision = false;
    hitProb = 0;
    
    % 检查弹药
    if ugv.ammo &lt;= 0
        return;
    end
    
    % 检查距离
    distance = norm(target.position - ugv.position);
    if distance &gt; ugv.weaponRange
        return;
    end
    
    % 威胁评估
    [threatScore, ~] = assessThreat(target, ugv.position, friendlyUnits);
    
    % 威胁不足则不攻击
    if threatScore &lt; minThreatThreshold
        return;
    end
    
    % 计算命中概率
    hitProb = ballisticCorrection(ugv.position, target.position, target.velocity, ugv.weaponAccuracy);
    
    % 所有条件满足，决定攻击
    decision = true;
end
%% 主模拟循环
attackCount = 0;
hitCount = 0;
maxThreatHistory = zeros(1, simulationSteps);
for step = 1:simulationSteps
    % 更新目标位置
    for i = 1:targetCount
        if ~targets(i).active
            continue;
        end
        
        % 移动目标
        newPos = targets(i).position + targets(i).velocity;
        
        % 边界检查
        if newPos(1) &lt; 0 || newPos(1) &gt; mapSize(1)
            targets(i).velocity(1) = -targets(i).velocity(1);
        end
        if newPos(2) &lt; 0 || newPos(2) &gt; mapSize(2)
            targets(i).velocity(2) = -targets(i).velocity(2);
        end
        
        targets(i).position = targets(i).position + targets(i).velocity;
        
        % 更新目标标记位置
        set(targetMarkers(i), &#x27;XData&#x27;, targets(i).position(1), &#x27;YData&#x27;, targets(i).position(2));
    end
    
    % 更新UGV位置 (简单的随机移动)
    if mod(step, 5) == 0
        moveDir = rand(1, 2) * 2 - 1;
        moveDir = moveDir / norm(moveDir) * 5;
        ugv.position = ugv.position + moveDir;
        
        % 边界检查
        ugv.position(1) = max(0, min(mapSize(1), ugv.position(1)));
        ugv.position(2) = max(0, min(mapSize(2), ugv.position(2)));
    end
    
    % 更新UGV图形
    set(ugvMarker, &#x27;XData&#x27;, ugv.position(1), &#x27;YData&#x27;, ugv.position(2));
    delete(sensorCircle);
    sensorCircle = viscircles(ugv.position, ugv.sensorRange, &#x27;Color&#x27;, [0.3 0.6 0.9, 0.3], ...
                           &#x27;LineStyle&#x27;, &#x27;--&#x27;, &#x27;LineWidth&#x27;, 1.5);
    delete(weaponCircle);
    weaponCircle = viscircles(ugv.position, ugv.weaponRange, &#x27;Color&#x27;, [0.9 0.3 0.3, 0.3], ...
                           &#x27;LineStyle&#x27;, &#x27;:&#x27;, &#x27;LineWidth&#x27;, 1.5);
    
    % 目标检测和威胁评估
    detectedTargets = [];
    highestThreatScore = 0;
    highestThreatTarget = 0;
    
    % 更新威胁评分
    threatScores = zeros(1, targetCount);
    
    for i = 1:targetCount
        if ~targets(i).active
            continue;
        end
        
        % 目标检测
        detected = detectTarget(ugv.position, targets(i).position, ugv.sensorRange);
        targets(i).detected = detected;
        
        if detected
            % 更新目标外观为&quot;已检测&quot;
            set(targetMarkers(i), &#x27;LineWidth&#x27;, 2, &#x27;MarkerEdgeColor&#x27;, &#x27;y&#x27;);
            
            % 威胁评估
            [threatScore, threatColor] = assessThreat(targets(i), ugv.position, friendlyUnits);
            threatScores(i) = threatScore;
            
            % 更新最高威胁目标
            if threatScore &gt; highestThreatScore
                highestThreatScore = threatScore;
                highestThreatTarget = i;
            end
            
            % 记录检测到的目标
            detectedTargets = [detectedTargets i];
        else
            % 恢复目标外观为&quot;未检测&quot;
            set(targetMarkers(i), &#x27;LineWidth&#x27;, 1.5, &#x27;MarkerEdgeColor&#x27;, [1 1 1]);
        end
    end
    
    % 记录最高威胁值
    maxThreatHistory(step) = highestThreatScore;
    
    % 更新威胁评分图表
    set(threatBars, &#x27;XData&#x27;, threatScores);
    
    % 更新时间显示
    set(timeDisplay, &#x27;String&#x27;, [&#x27;时间: &#x27; num2str(step) &#x27; 步&#x27;]);
    
    % 攻击决策
    if highestThreatTarget &gt; 0
        targetToAttack = highestThreatTarget;
        
        % 做出攻击决策
        [attackDecision, hitProb] = makeAttackDecision(ugv, targets(targetToAttack), ...
                                                      friendlyUnits, minThreatForAttack);
        
        if attackDecision &amp;&amp; ugv.ammo &gt; 0
            % 模拟攻击
            ugv.ammo = ugv.ammo - 1;
            attackCount = attackCount + 1;
            
            % 更新弹药显示
            set(ammoDisplay, &#x27;String&#x27;, [&#x27;弹药: &#x27; num2str(ugv.ammo)]);
            
            % 构建攻击决策信息文本
            infoStr = &#x27;攻击决策信息:&#x27;;
            infoStr = [infoStr 10 10]; % 添加两个换行
            infoStr = [infoStr &#x27;目标: &#x27; num2str(targetToAttack) &#x27; (&#x27; targets(targetToAttack).type &#x27;)&#x27;];
            infoStr = [infoStr 10]; % 添加换行
            infoStr = [infoStr &#x27;威胁评分: &#x27; num2str(threatScores(targetToAttack), &#x27;%.2f&#x27;)];
            infoStr = [infoStr 10]; % 添加换行
            infoStr = [infoStr &#x27;命中概率: &#x27; num2str(hitProb*100, &#x27;%.1f&#x27;) &#x27;%&#x27;];
            
            % 更新信息面板
            set(infoText, &#x27;String&#x27;, infoStr);
            
            % 模拟命中判断
            hit = rand &lt; hitProb;
            
            if hit
                % 目标被击中
                targets(targetToAttack).active = false;
                hitCount = hitCount + 1;
                
                % 更新目标外观为&quot;已击毁&quot;
                set(targetMarkers(targetToAttack), &#x27;Visible&#x27;, &#x27;off&#x27;);
                
                % 更新状态显示
                ugv.state = [&#x27;击毁目标&#x27; num2str(targetToAttack)];
                set(stateDisplay, &#x27;String&#x27;, [&#x27;状态: &#x27; ugv.state], &#x27;ForegroundColor&#x27;, [0.1 0.9 0.1]);
            else
                % 目标未被击中
                ugv.state = &#x27;攻击未命中&#x27;;
                set(stateDisplay, &#x27;String&#x27;, [&#x27;状态: &#x27; ugv.state], &#x27;ForegroundColor&#x27;, [0.9 0.1 0.1]);
            end
            
            % 更新攻击结果显示
            set(resultDisplay, &#x27;String&#x27;, [&#x27;命中: &#x27; num2str(hitCount) &#x27;/&#x27; num2str(attackCount)]);
        end
    end
    
    % 暂停以便观察
    pause(0.1);
end
%% 结果分析
figure(&#x27;Position&#x27;, [100, 100, 800, 600], &#x27;Color&#x27;, backgroundColor, ...
       &#x27;Name&#x27;, &#x27;智能清剿系统 - 仿真结果分析&#x27;);
% 威胁评分历史
subplot(2, 2, 1);
plot(1:simulationSteps, maxThreatHistory, &#x27;g-&#x27;, &#x27;LineWidth&#x27;, 2);
hold on;
plot([1, simulationSteps], [minThreatForAttack, minThreatForAttack], &#x27;r--&#x27;, &#x27;LineWidth&#x27;, 1.5);
title(&#x27;威胁评分历史&#x27;, &#x27;Color&#x27;, textColor, &#x27;FontSize&#x27;, 14);
xlabel(&#x27;仿真步数&#x27;, &#x27;Color&#x27;, textColor);
ylabel(&#x27;最高威胁评分&#x27;, &#x27;Color&#x27;, textColor);
grid on;
set(gca, &#x27;Color&#x27;, backgroundColor, &#x27;XColor&#x27;, textColor, &#x27;YColor&#x27;, textColor, &#x27;GridColor&#x27;, gridColor);
% 攻击决策统计
subplot(2, 2, 2);
if attackCount &gt; 0
    hitRate = hitCount / attackCount * 100;
else
    hitRate = 0;
end
data = [hitCount, attackCount-hitCount];
labels = {[&#x27;命中: &#x27; num2str(hitCount) &#x27; (&#x27; num2str(hitRate, &#x27;%.1f&#x27;) &#x27;%)&#x27;], ...
          [&#x27;未命中: &#x27; num2str(attackCount-hitCount) &#x27; (&#x27; num2str(100-hitRate, &#x27;%.1f&#x27;) &#x27;%)&#x27;]};
pie(data, labels);
title(&#x27;攻击结果统计&#x27;, &#x27;Color&#x27;, textColor, &#x27;FontSize&#x27;, 14);
set(gca, &#x27;Color&#x27;, backgroundColor);
% 目标清除率
subplot(2, 2, 3);
clearedTargets = sum(~[targets.active]);
activeTargets = targetCount - clearedTargets;
data = [clearedTargets, activeTargets];
labels = {[&#x27;已清除: &#x27; num2str(clearedTargets) &#x27; (&#x27; num2str(100*clearedTargets/targetCount, &#x27;%.1f&#x27;) &#x27;%)&#x27;], ...
          [&#x27;未清除: &#x27; num2str(activeTargets) &#x27; (&#x27; num2str(100*activeTargets/targetCount, &#x27;%.1f&#x27;) &#x27;%)&#x27;]};
pie(data, labels);
title(&#x27;目标清除情况&#x27;, &#x27;Color&#x27;, textColor, &#x27;FontSize&#x27;, 14);
set(gca, &#x27;Color&#x27;, backgroundColor);
% 打印结果报告
fprintf(&#x27;\n===== 智能清剿系统仿真结果报告 =====\n&#x27;);
fprintf(&#x27;总仿真步数: %d\n&#x27;, simulationSteps);
fprintf(&#x27;初始目标数量: %d\n&#x27;, targetCount);
fprintf(&#x27;成功清除目标数量: %d (%.1f%%)\n&#x27;, clearedTargets, 100*clearedTargets/targetCount);
fprintf(&#x27;总攻击次数: %d\n&#x27;, attackCount);
fprintf(&#x27;命中次数: %d (%.1f%%)\n&#x27;, hitCount, 100*hitCount/max(1,attackCount));
fprintf(&#x27;剩余弹药: %d\n&#x27;, ugv.ammo);
fprintf(&#x27;===================================\n&#x27;);
```

#### 3）复杂代码变现实录

两百行代码就能收工，不过得靠自己亲自修补。郑重声明，人工智能并非万能钥匙，真正决定成败的是你对工作流的驾驭能力，加上过硬的技术根基。这一次到手 2000 块，当然我还掌握不止这一段代码。（这部分就不细说了）

![](img/b29bf9aa607ff290a30f9f08f7f1c794.png)

![](img/e2870d394db4b398c6b2d466985029c5.png)

![](img/8434b64cd05aadc6b4a7f3820deedb18.png)

客户反馈摆在眼前，我说的全是实打实的。

![](img/850bf16a2fcd5a569bec80df784e3fe6.png)

![](img/bc9ff1c363a52a970e55bd6c6b12c23c.png)

## 三）Claude 3.7 为何让我惊喜？

核心秘诀只有一个字：迭代，迭代，再迭代。

### 1、代码自我进化：闭环

重点放在右侧，这是模型的自主进化，可别只顾着听音乐出神。

![](img/a6ac3a2b5374bfe3a743853b1b082ac3.png)

[3月2日.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/M7Vsbb2JjofGePx74FOcQahSnMd)

让我印象最深的，是 Claude 3.7 对代码的打磨方式。它可不是随手甩出一段代码就算完，更像资深工程师，不断推敲、反复优化。第一版还不算关键，真正厉害的是它会在已有基础上，自发地发起下一轮改进。

有一次我让它写一个数字识别系统。关键点在于：初版我自己稍微修补，效果一般，随便追问一句，它就主动在原有代码上进行了第二轮迭代。更令人惊喜的是，第二版出来后，它又自己进入第三轮优化：“考虑到可能的并发需求，可以进一步优化……”每一轮都有明确目标和改进方向，从功能实现，到性能提升，再到可扩展性和安全性增强。这种自驱动打磨，让我感觉不到是在用某个工具，倒像是在和一位经验丰富的技术负责人协作。

### 2、层层递进的代码洞察

跟其他模型相比，Claude 3.7 处理代码时展现出逐层深入的理解力。它不只是修复表面现象，而是能一步步往下钻，思考深度令人惊叹。

第一步，它保证基础功能能正常运行；接着，它会考量边界条件和异常处理；再深入，它会评估性能优化与资源占用；更进一层，它会审视架构设计与可扩展性；最后，它甚至会兼顾安全风险与长期维护。

是不是很强？真的很强，继续往下说。

### 3、文档拆解的自我进化

不仅限于代码，Claude 3.7 处理文章和文档时也有类似的进化能力。我曾让它分析一篇学术论文，原以为它只会给一次性的总结和点评，结果超出预期。这是在 3 月 5 日的测试里发现的，下面的图里有它的自我思考过程。

它先完成基础分析，梳出论文核心观点和研究方法；随后自主展开第二轮深度分析，评估研究设计是否合理、结论是否有效；第三轮又从方法论和统计学角度提出改进建议；最后，它甚至列出了几个可扩展的研究方向。

这种对文档的自主进化，正是 Claude 3.7 与众不同的地方。它不是简单地回答问题，而是持续深入思考，层层递进，每一轮都带来新洞察和价值。这种能力，让它从一款工具，变成了真正的思考伙伴。

![](img/15c3638397cbd781ed283ad326e1d91c.png)

就是这样。

![](img/59c6cdb3202a5ab49222b62f222331c1.png)

### 4、「闭环思考」：提前预判并化解问题

看看 Claude 3.7 的“闭环思考”能力：解决你提出的问题，预测后续可能出现的麻烦并提前化解。

它考虑的是完整作业链路，而不是孤立任务。比如我让它设计一个 MATLAB 智能系统，它不仅给出核心代码，还主动思考了数据输入验证、异常处理机制、扩展性设计、部署策略，甚至测试方案和维护文档。

Claude 3.7 的自主进化能力彻底改变了我跟 AI 协作的方式。它不再是简单的问答工具，而成了一个能不断自我进化、主动思考的 AI 伙伴。正如那句老话：“高手与你的区别，不在于多一两招，而在于思考的层次不同。”Claude 3.7 就是一个层次更高的思考伙伴。我很喜欢，你们喜欢吗？

# 三、主流 AI 代码能力横向对比

那么我们来看看谁的能力更强。在开始比较前，我想先说清楚：这不是一场简单的“谁好谁坏”横评，而是在各类真实场景中，不同模型的表现对比。毕竟工具本身没有优劣之分，关键看场景和需求。我用多种代码测试任务，对比了几款主流模型，发现每个都有自己的长处和局限。

## **一）各模型核心特质**

1、DeepSeek

DeepSeek V3 在发散思维方面表现不错；而专注推理的 DeepSeek R1，则在文章理解和分析上有明显优势。

![](img/422e672012f7a2133c411659768a87d4.png)

2、ChatGPT（GPT-4o）

作为最知名的模型之一，GPT-4o 的代码能力全面且均衡，尤其在数学公式处理上表现突出。

![](img/ef45f98621af3c97330c21cd4a1c5c0b.png)

**3、Grok**

作为后来者，Grok 展现出不错的代码理解能力，在某些实用场景中也很出色。它的特点是回答风格活泼直接，在创意编程和快速原型设计方面有独特优势。

![](img/af767907f888ba831adc54655a06ff04.png)

4、Claude（3.5 对比 3.7）

这点就不多说了，放这里供参考。（文中已有说明）

## **二、实际测试**

为了客观比较各模型的代码能力，我设计了几个典型测试任务。

### 1、代码实战测试

**可视化任务：画一个苹果**

**DeepSeek V3**

![](img/3212890d146d97f4232cd9b617698652.png)

有点拉胯

**GPT-4o**

![](img/1a71ce0f2ad7e6cc5e3c7dee6f6d236f.png)

稍逊一筹

**Grok**

![](img/6e5e05e7ab946b2ead92de0c25e4bcca.png)

眼前一亮

**Claude 3.7**

![](img/5491efb0fe6951bb172226c3e0d22ffc.png)

又是一亮

总结如下：

**1、DeepSeek**：在算法实现和数学密集型编程方面稍显不足，但逻辑分析能力较强。

**2、GPT-4o**：全面且均衡，尤其擅长交互设计，生成的代码可直接使用，但在深度算法优化方面不如专业推理模型。

**3、Grok**：回答风格直接高效，适合快速原型设计和创意编程，但在处理企业级复杂项目时深度不足，对边界情况考虑较少。

4、Claude 3.5 vs 3.7：3.5 已经能胜任大多数日常编程任务，但 3.7 在复杂系统设计、代码分析和自主优化方面有质的飞跃。特别是 3.7 的“思考迭代”能力，让它在企业级代码项目中优势明显。

综合排名：claude＞grok＞gpt4o＞DeepSeek

### 2、文字分析测试

不展示具体内容，直接看结果吧，毕竟我正忙着提升自己。

测试结果如下：

grok＞claude＞gpt（仅个人观点）

## **三）使用建议参考**

基于以上分析，我给出以下建议：

**1、日常开发助手**：GPT-4o 或 Claude 3.5 已经足够，响应快，结果稳定。

**2、文章和发散思维**：DeepSeek 是不错的选择，尤其适合需要深度推理的场景。

**3、创意编程和快速原型**：Grok 的直接风格更适合头脑风暴和快速验证想法。

**4、企业级复杂项目**：Claude 3.7 无疑是最佳选择，尤其在系统设计、代码重构和深度优化场景中。它的自主迭代能力在长期复杂项目中价值突出。

总的来说，每个模型在特定场景下都有优势。Claude 3.7 表现突出，并不代表其他模型就没用武之地。选最适合你需求的工具才是明智之举。就像我们常说：“不是工具决定成败，而是你如何运用它。”善用 AI 的关键，在于了解每个工具的特长与局限。

# 四、结语

好了，不知不觉来到结尾了。大家是不是明白了我测试后的 claude 3.7 性能结论？现在看看官方的，我不多解释，实战派，要的就是测试。好了，我再升华一下。

![](img/cf14ab040f392fcdb453c6ceae066581.png)

![](img/6c67bb128e9379f178593d67e02854a7.png)

## 一）AI 非全能，顺手好用才是王道

聊了这么多 Claude 3.7 的强大功能，你可能会想：有了这样的 AI，是不是什么问题都能迎刃而解？慢着！这种想法恰恰是使用 AI 的最大误区。

### 1、工具价值取决于使用人

还记得赚钱那句名言吗：“无论工具多强，终究只是工具。”Claude 3.7 不管多聪明，其价值最终还是取决于使用者怎么驾驭。如果没有明确目标和思路，哪怕握有最强 AI，也只会得出华而不实的结果。

就拿我做 MATLAB 建模的经验来说，AI 能协助快速编码和搭建数学模型，但对问题的本质把握、方向掌控以及最终决策，还是得靠人。这得配套一套工作流。这就像厨师持刀，刀再利，也得靠厨师手艺。（这个比喻还行吧）

### 2、适配自身才是上策

Claude 3.7 固然强大，却不一定适配每个人、每种场景。如果你是编程新手，GPT-4o 的引导式回答可能更亲切；如果你侧重发散思考，DeepSeek 的推理能力可能更合适；而从事创意设计的朋友，Grok 活泼的风格或许更有启发。

就像我在代做 MATLAB 建模时感受到的——最趁手的工具才是真正无敌的。有时候，一个简单但你熟悉的 AI，比一个强大但你不熟悉的 AI 更有效率。工具的选择，应该建立在你的真实需求和使用习惯之上，而不是盲目追逐最新最强。

## **二）个人最后的思考**

在 AI 迅猛发展的当下，我们既要享受新技术带来的便捷，也要保持清醒。AI 虽然强大，却并非万能；它是助手，不是替代者；是工具，不是决策者。

就拿我月入 3 万+ 的 MATLAB 路径来说：AI 确实能提升效率，但真正的成功，源于你对领域的理解、对工具的熟练运用，还有不断学习和适应的能力。

AI 时代的核心竞争力，不在于熟练某个特定模型，而在于能在适当场景选对工具，并把它和自身专业知识结合起来。就像我在 MATLAB 建模中做的——AI 负责写代码，但方向和判断由我掌控。

在万物互联的时代，最宝贵的其实是人的判断力和创造力。希望本文不仅让你了解 Claude 3.7 的强大，也能启发你思考：如何在自己的领域里，灵活运用 AI 工具，实现真正的效率倍增和能力提升。

工具终归只是工具，而掌握合适工具的你，前途无量。一起，在这个 AI 与人类协作的新时代里，找到属于自己的突破之路！

![](img/70b69edb2d2457653a4f34ed5396fe2f.png)

**注意：claude出图**
