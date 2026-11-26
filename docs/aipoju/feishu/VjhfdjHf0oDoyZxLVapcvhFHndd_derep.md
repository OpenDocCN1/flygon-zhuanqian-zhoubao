# AI Agent 实战拆解 | Kimi K2 与 Claude Code

嗨，我是小林。周末专门约了几位深耕大模型研发的技术负责人交流，带回了一些行业一线的前沿情报。与此同时，Kimi K2 和 Claude Code 都引起了不小的轰动，于是我和亦辰联手跟进了整整一周，把实操过程中的所见所得整理成这篇笔记，供大家参考。

# 一、AI Agent 的核心架构：模型与框架

想要打造一款真正能落地的智能体，必须让两个部分协同发力：一个是掌控思考的语言大模型（LLM），一个是负责执行的框架（Framework）。二者缺一不可，直接决定 AI Agent 的能力上限、运作方式以及最终表现。

先说模型。它相当于智能体的“思考中枢”和“知识宝库”，承担核心认知任务：读懂模糊不清甚至表达含糊的用户指令，推敲背后真正的意图；在海量信息里进行逻辑推理，做出判断与决策；调用广博的知识储备来回答问题或创作内容。模型自身的理解深度、推理强度和知识面，在很大程度上决定智能体到底有多“聪明”。GPT-4、Claude，以及国内的通义千问、百川、智谱，还有开源社区的 LLaMA 等，都属于这类大脑。挑选一个强大且匹配任务的模型，是一切的起点；没有这个靠谱的“脑子”，智能体也就失去了思考根基。

光有聪明大脑还远远不够。框架就像智能体的“神经网络”与“支撑骨架”，专门把思考转化为行动。具体来说，它可以把用户的复杂目标拆成一步步可执行的小任务；在需要时，精准调用外部工具——比如查询数据库、请求计算接口、抓取最新网络信息；妥善管理对话上下文，保证多轮交流连贯顺畅；还要划定行为边界，确保智能体在安全轨道内运转。优秀的框架，能让模型的思考有条不紊地转化成实际动作；否则，即便大脑再出色，也可能出现手忙脚乱、只有想法却无法落地的情况。

为什么两者必须缺一？可以这样想象：只有一个超级大脑却没有框架，就好比一位博学的专家被困在密闭书房，头脑里装满知识，却没法查阅最新情报，也无法操作外部系统，能力被锁在已有认知里。反过来，只有框架没有模型，就像一台外壳精良的机器，内部空荡荡，缺少驱动思考和决策的智慧核心，根本无法独立运作。

两者必须紧密配合：模型驱动框架，告诉它接下来该作出怎样的决策；框架则扩展模型的能力边界，让它跳出纯文本的限制，真正去感知和影响现实世界。最终，模型与框架的配合，直接决定智能体的能力边界、运作路径和最终成效。

理论部分讲完，接下来跟着我进入实操环节。

# 二、Kimi K2 实操拆解

Kimi K2 是最新一代专家混合架构模型，激活参数达到 320 亿，总参数规模 1 万亿，上下文窗口 128k，专门针对智能体任务做了深度优化，在代码生成、数学推理和工具使用等方面表现优异。在非思考类模型中，其前沿知识、数学和编程能力已处于行业领先水平。

它更进一步——经过专门针对智能体任务优化，Kimi K2 不仅能回答问题，还能采取行动，目前 Agent 模式尚未对外开放。

![](img/9ccde59cf993c2bab822557a950fd84e.png)

![](img/292b2cac5a6eef2455cd3c01977444f8.png)

不过，它的 Agent 功能目前尚未面向公众开放。官方消息显示，该功能正处于灰度测试阶段。期待 Kimi Agent 模式能尽早与大家见面。

## 一）3D 地球

提示词：

```
你是一个熟练的前端开发者，请使用 Three.js 创建一个自转的 3D 地球，并添加星空背景和鼠标旋转控制器。

要求：
1. 使用高清地球贴图
2. 添加 OrbitControls 支持交互旋转
3. 自动自转效果
4. 最好输出为完整 HTML + JS 结构
```

效果演示：

![](img/0f6605a6fe687bb48e1598467df1ad81.png)

[2025-07-15 20-36-13.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/TfFGb7o7wojiLHxkVEXcVO75ntb)

这展现了 Kimi K2 在多模态编程和三维图形理解上的能力。

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;3D 自转地球&lt;/title&gt;
    &lt;style&gt;
        body {
            margin: 0;
            padding: 0;
            overflow: hidden;
            font-family: Arial, sans-serif;
        }
        #container {
            width: 100vw;
            height: 100vh;
        }
        #info {
            position: absolute;
            top: 10px;
            left: 10px;
            color: white;
            background: rgba(0, 0, 0, 0.5);
            padding: 10px;
            border-radius: 5px;
            font-size: 14px;
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div id=&quot;container&quot;&gt;&lt;/div&gt;
    &lt;div id=&quot;info&quot;&gt;
        鼠标左键拖动旋转视角&lt;br&gt;
        鼠标滚轮缩放&lt;br&gt;
        右键拖动平移
    &lt;/div&gt;

    &lt;script src=&quot;https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js&quot;&gt;&lt;/script&gt;
    &lt;script src=&quot;https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js&quot;&gt;&lt;/script&gt;
    
    &lt;script&gt;
        // 场景、相机、渲染器
        const scene = new THREE.Scene();
        const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
        const renderer = new THREE.WebGLRenderer({ antialias: true });
        
        renderer.setSize(window.innerWidth, window.innerHeight);
        renderer.setPixelRatio(window.devicePixelRatio);
        document.getElementById(&#x27;container&#x27;).appendChild(renderer.domElement);

        // 设置相机位置
        camera.position.z = 2.5;

        // 添加环境光和方向光
        const ambientLight = new THREE.AmbientLight(0x404040);
        scene.add(ambientLight);

        const directionalLight = new THREE.DirectionalLight(0xffffff, 1);
        directionalLight.position.set(5, 3, 5);
        scene.add(directionalLight);

        // 创建地球
        const earthGeometry = new THREE.SphereGeometry(1, 64, 64);
        
        // 加载高清地球贴图
        const textureLoader = new THREE.TextureLoader();
        
        // 使用 NASA 提供的高清地球贴图
        const earthTexture = textureLoader.load(&#x27;https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/earth_atmos_2048.jpg&#x27;);
        const earthBumpMap = textureLoader.load(&#x27;https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/earth_normal_2048.jpg&#x27;);
        const earthSpecularMap = textureLoader.load(&#x27;https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/earth_specular_2048.jpg&#x27;);
        
        const earthMaterial = new THREE.MeshPhongMaterial({
            map: earthTexture,
            bumpMap: earthBumpMap,
            bumpScale: 0.05,
            specularMap: earthSpecularMap,
            specular: new THREE.Color(&#x27;grey&#x27;)
        });

        const earth = new THREE.Mesh(earthGeometry, earthMaterial);
        scene.add(earth);

        // 添加云层
        const cloudGeometry = new THREE.SphereGeometry(1.01, 64, 64);
        const cloudTexture = textureLoader.load(&#x27;https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/earth_clouds_1024.png&#x27;);
        const cloudMaterial = new THREE.MeshPhongMaterial({
            map: cloudTexture,
            transparent: true,
            opacity: 0.4
        });

        const clouds = new THREE.Mesh(cloudGeometry, cloudMaterial);
        scene.add(clouds);

        // 创建星空背景
        const starGeometry = new THREE.BufferGeometry();
        const starCount = 10000;
        
        const positions = new Float32Array(starCount * 3);
        
        for (let i = 0; i &lt; starCount * 3; i += 3) {
            positions[i] = (Math.random() - 0.5) * 100;
            positions[i + 1] = (Math.random() - 0.5) * 100;
            positions[i + 2] = (Math.random() - 0.5) * 100;
        }
        
        starGeometry.setAttribute(&#x27;position&#x27;, new THREE.BufferAttribute(positions, 3));
        
        const starMaterial = new THREE.PointsMaterial({
            color: 0xffffff,
            size: 0.1
        });
        
        const stars = new THREE.Points(starGeometry, starMaterial);
        scene.add(stars);

        // 添加轨道控制器
        const controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;
        controls.dampingFactor = 0.05;
        controls.minDistance = 1.5;
        controls.maxDistance = 10;
        controls.enablePan = true;

        // 处理窗口大小变化
        window.addEventListener(&#x27;resize&#x27;, () =&gt; {
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        });

        // 动画循环
        function animate() {
            requestAnimationFrame(animate);
            
            // 地球自转
            earth.rotation.y += 0.002;
            
            // 云层自转（稍快一些）
            clouds.rotation.y += 0.0025;
            
            // 更新控制器
            controls.update();
            
            renderer.render(scene, camera);
        }

        animate();
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

## 二）电子钢琴模拟器

提示词：

```
你是一位资深 Web 3D 和声音交互开发者，请使用 HTML + CSS + JavaScript + Three.js 和 Web Audio API，创建一个交互性强、视觉炫酷的电子钢琴模拟器。

功能需求：
1、可视化钢琴界面
显示 1 至 2 组八度的钢琴键（白键 + 黑键）
鼠标悬停和点击时，键盘高亮
显示按下的音符名（如 C4、D#5）

2、声音功能
点击琴键播放对应音高的声音
使用 Web Audio API 合成音色（或加载钢琴音频包）
支持多键同时按下（和弦）

3、交互体验
支持键盘控制（如键盘A对应C4）
鼠标点击与键盘按键联动

4、视觉表现
使用 Three.js 或 Canvas 增加炫酷的粒子效果（按键触发音符时出现粒子扩散）
模拟琴键按下的动画（如按键下沉）
顶部音符滚动条，模拟简化版节奏游戏

支持录音 + 回放

可切换不同音色（电子、原声、合成）

背景支持深色 + 霓虹主题
```

效果演示：

![](img/d6aa90428214ca94ce86a8cc1b392624.png)

[2025-07-15 21-52-45.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Cr23brBKlo5jacxuh4hcNhPgnLk)

源代码：

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;en&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;3D 电子钢琴模拟器&lt;/title&gt;
    &lt;style&gt;
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: &#x27;Arial&#x27;, sans-serif;
            background: #111;
            color: #fff;
            overflow: hidden;
            transition: background 0.5s ease;
        }
        
        body.light-theme {
            background: #f0f0f0;
            color: #111;
        }
        
        #canvas-container {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 1;
        }
        
        .controls {
            position: absolute;
            top: 20px;
            right: 20px;
            z-index: 10;
            display: flex;
            gap: 15px;
        }
        
        .control-btn {
            background: rgba(255, 255, 255, 0.2);
            border: none;
            color: white;
            padding: 8px 15px;
            border-radius: 20px;
            cursor: pointer;
            font-size: 14px;
            transition: all 0.3s ease;
        }
        
        .control-btn:hover {
            background: rgba(255, 255, 255, 0.4);
            transform: translateY(-2px);
        }
        
        body.light-theme .control-btn {
            background: rgba(0, 0, 0, 0.1);
            color: #333;
        }
        
        body.light-theme .control-btn:hover {
            background: rgba(0, 0, 0, 0.2);
        }
        
        .piano-container {
            position: absolute;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 220px;
            background: rgba(0, 0, 0, 0.3);
            backdrop-filter: blur(10px);
            z-index: 5;
            display: flex;
            justify-content: center;
            align-items: flex-end;
            padding: 20px;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        body.light-theme .piano-container {
            background: rgba(255, 255, 255, 0.3);
            border-top: 1px solid rgba(0, 0, 0, 0.1);
        }
        
        .piano {
            display: flex;
            height: 180px;
            position: relative;
        }
        
        .white-key {
            width: 60px;
            height: 180px;
            background: linear-gradient(to bottom, #f5f5f5, #fff);
            border: 1px solid #ccc;
            border-radius: 0 0 5px 5px;
            position: relative;
            cursor: pointer;
            transition: all 0.1s ease;
            box-shadow: 0px 5px 10px rgba(0, 0, 0, 0.2);
            margin-right: 2px;
        }
        
        body.light-theme .white-key {
            background: linear-gradient(to bottom, #fff, #f0f0f0);
            border: 1px solid #aaa;
        }
        
        .white-key:hover {
            background: linear-gradient(to bottom, #e0e0e0, #f8f8f8);
            transform: translateY(2px);
        }
        
        .white-key.active {
            background: linear-gradient(to bottom, #ddd, #eee);
            box-shadow: 0px 2px 5px rgba(0, 0, 0, 0.3);
            transform: translateY(3px);
        }
        
        .black-key {
            width: 36px;
            height: 110px;
            background: linear-gradient(to bottom, #333, #111);
            position: absolute;
            border-radius: 0 0 3px 3px;
            z-index: 2;
            cursor: pointer;
            box-shadow: 0px 3px 5px rgba(0, 0, 0, 0.5);
            transition: all 0.1s ease;
        }
        
        body.light-theme .black-key {
            background: linear-gradient(to bottom, #444, #222);
        }
        
        .black-key:hover {
            background: linear-gradient(to bottom, #444, #222);
            transform: translateY(2px);
        }
        
        .black-key.active {
            background: linear-gradient(to bottom, #222, #111);
            box-shadow: 0px 1px 3px rgba(0, 0, 0, 0.7);
            transform: translateY(3px);
        }
        
        .key-label {
            position: absolute;
            bottom: 10px;
            width: 100%;
            text-align: center;
            font-size: 12px;
            color: #777;
            pointer-events: none;
        }
        
        body.light-theme .key-label {
            color: #555;
        }
        
        .black-key .key-label {
            color: #aaa;
            bottom: 5px;
        }
        
        body.light-theme .black-key .key-label {
            color: #ddd;
        }
        
        .note-display {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 24px;
            color: rgba(255, 255, 255, 0.7);
            text-shadow: 0 0 10px rgba(255, 255, 255, 0.5);
            z-index: 2;
            pointer-events: none;
            opacity: 0;
            transition: opacity 0.3s ease;
        }
        
        body.light-theme .note-display {
            color: rgba(0, 0, 0, 0.7);
            text-shadow: 0 0 10px rgba(0, 0, 0, 0.3);
        }
        
        .recording-controls {
            position: absolute;
            bottom: 240px;
            left: 50%;
            transform: translateX(-50%);
            display: flex;
            gap: 15px;
            z-index: 10;
        }
        
        .record-btn {
            background: rgba(255, 50, 50, 0.7);
            color: white;
            border: none;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .record-btn:hover {
            background: rgba(255, 50, 50, 1);
            transform: scale(1.1);
        }
        
        .record-btn.recording {
            background: rgba(255, 50, 50, 1);
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); }
        }
        
        .play-btn {
            background: rgba(50, 255, 50, 0.7);
            color: white;
            border: none;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .play-btn:hover {
            background: rgba(50, 255, 50, 1);
            transform: scale(1.1);
        }
        
        .play-btn:disabled {
            background: rgba(100, 100, 100, 0.5);
            cursor: not-allowed;
            transform: none;
        }
        
        .keyboard-shortcuts {
            position: absolute;
            top: 20px;
            left: 20px;
            z-index: 10;
            background: rgba(0, 0, 0, 0.3);
            padding: 10px;
            border-radius: 5px;
            font-size: 12px;
            max-width: 300px;
        }
        
        body.light-theme .keyboard-shortcuts {
            background: rgba(255, 255, 255, 0.3);
        }
        
        .sequencer {
            position: absolute;
            top: 80px;
            left: 0;
            width: 100%;
            height: 80px;
            background: rgba(0, 0, 0, 0.2);
            z-index: 3;
        }
        
        body.light-theme .sequencer {
            background: rgba(255, 255, 255, 0.2);
        }
        
        .note-bar {
            position: absolute;
            height: 10px;
            background: linear-gradient(to right, #ff00ff, #00ffff);
            border-radius: 5px;
            animation: scrollNotes 5s linear infinite;
        }
        
        @keyframes scrollNotes {
            0% { transform: translateX(100vw); }
            100% { transform: translateX(-100%); }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div id=&quot;canvas-container&quot;&gt;&lt;/div&gt;
    
    &lt;div class=&quot;controls&quot;&gt;
        &lt;button class=&quot;control-btn&quot; id=&quot;theme-toggle&quot;&gt;霓虹主题&lt;/button&gt;
        &lt;button class=&quot;control-btn&quot; id=&quot;synth-toggle&quot;&gt;切换音色&lt;/button&gt;
    &lt;/div&gt;
    
    &lt;div class=&quot;keyboard-shortcuts&quot;&gt;
        &lt;h4&gt;键盘快捷键&lt;/h4&gt;
        &lt;p&gt;白键: A S D F G H J K&lt;/p&gt;
        &lt;p&gt;黑键: W E T Y U O P&lt;/p&gt;
    &lt;/div&gt;
    
    &lt;div class=&quot;note-display&quot; id=&quot;note-display&quot;&gt;&lt;/div&gt;
    
    &lt;div class=&quot;recording-controls&quot;&gt;
        &lt;button class=&quot;record-btn&quot; id=&quot;record-btn&quot;&gt;⏺&lt;/button&gt;
        &lt;button class=&quot;play-btn&quot; id=&quot;play-btn&quot; disabled&gt;▶&lt;/button&gt;
    &lt;/div&gt;
    
    &lt;div class=&quot;sequencer&quot; id=&quot;sequencer&quot;&gt;&lt;/div&gt;
    
    &lt;div class=&quot;piano-container&quot;&gt;
        &lt;div class=&quot;piano&quot; id=&quot;piano&quot;&gt;&lt;/div&gt;
    &lt;/div&gt;

    &lt;script src=&quot;https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js&quot;&gt;&lt;/script&gt;
    &lt;script&gt;
        // 钢琴键配置
        const OCTAVES = 2; // 八度数量
        const START_OCTAVE = 4; // 起始八度
        
        // 音频上下文
        let audioContext;
        let masterGain;
        let reverb;
        let currentSynth = &#x27;piano&#x27;; // 当前音色
        
        // 录音相关
        let isRecording = false;
        let recordedNotes = [];
        let recordStartTime = 0;
        
        // Three.js 相关
        let scene, camera, renderer;
        let particles = [];
        let particleSystem;
        
        // 键盘映射
        const keyboardMap = {
            &#x27;KeyA&#x27;: &#x27;C&#x27;,
            &#x27;KeyW&#x27;: &#x27;C#&#x27;,
            &#x27;KeyS&#x27;: &#x27;D&#x27;,
            &#x27;KeyE&#x27;: &#x27;D#&#x27;,
            &#x27;KeyD&#x27;: &#x27;E&#x27;,
            &#x27;KeyF&#x27;: &#x27;F&#x27;,
            &#x27;KeyT&#x27;: &#x27;F#&#x27;,
            &#x27;KeyG&#x27;: &#x27;G&#x27;,
            &#x27;KeyY&#x27;: &#x27;G#&#x27;,
            &#x27;KeyH&#x27;: &#x27;A&#x27;,
            &#x27;KeyU&#x27;: &#x27;A#&#x27;,
            &#x27;KeyJ&#x27;: &#x27;B&#x27;,
            &#x27;KeyK&#x27;: &#x27;C&#x27;,
            &#x27;KeyO&#x27;: &#x27;C#&#x27;,
            &#x27;KeyL&#x27;: &#x27;D&#x27;,
            &#x27;KeyP&#x27;: &#x27;D#&#x27;
        };
        
        // 八度映射
        const octaveMap = {
            &#x27;KeyA&#x27;: 4,
            &#x27;KeyW&#x27;: 4,
            &#x27;KeyS&#x27;: 4,
            &#x27;KeyE&#x27;: 4,
            &#x27;KeyD&#x27;: 4,
            &#x27;KeyF&#x27;: 4,
            &#x27;KeyT&#x27;: 4,
            &#x27;KeyG&#x27;: 4,
            &#x27;KeyY&#x27;: 4,
            &#x27;KeyH&#x27;: 4,
            &#x27;KeyU&#x27;: 4,
            &#x27;KeyJ&#x27;: 4,
            &#x27;KeyK&#x27;: 5,
            &#x27;KeyO&#x27;: 5,
            &#x27;KeyL&#x27;: 5,
            &#x27;KeyP&#x27;: 5
        };
        
        // 初始化音频上下文
        function initAudio() {
            audioContext = new (window.AudioContext || window.webkitAudioContext)();
            masterGain = audioContext.createGain();
            masterGain.gain.value = 0.5;
            masterGain.connect(audioContext.destination);
            
            // 创建混响效果
            createReverb();
        }
        
        // 创建混响效果
        async function createReverb() {
            const convolver = audioContext.createConvolver();
            
            // 创建脉冲响应
            const length = audioContext.sampleRate * 2;
            const impulse = audioContext.createBuffer(2, length, audioContext.sampleRate);
            
            for (let channel = 0; channel &lt; 2; channel++) {
                const channelData = impulse.getChannelData(channel);
                for (let i = 0; i &lt; length; i++) {
                    const decay = Math.pow(1 - i / length, 2);
                    channelData[i] = (Math.random() * 2 - 1) * decay;
                }
            }
            
            convolver.buffer = impulse;
            convolver.connect(masterGain);
            reverb = convolver;
        }
        
        // 创建钢琴键
        function createPiano() {
            const piano = document.getElementById(&#x27;piano&#x27;);
            let whiteKeyIndex = 0;
            
            for (let octave = START_OCTAVE; octave &lt; START_OCTAVE + OCTAVES; octave++) {
                for (let note of [&#x27;C&#x27;, &#x27;C#&#x27;, &#x27;D&#x27;, &#x27;D#&#x27;, &#x27;E&#x27;, &#x27;F&#x27;, &#x27;F#&#x27;, &#x27;G&#x27;, &#x27;G#&#x27;, &#x27;A&#x27;, &#x27;A#&#x27;, &#x27;B&#x27;]) {
                    if (note.includes(&#x27;#&#x27;)) {
                        // 黑键
                        const blackKey = document.createElement(&#x27;div&#x27;);
                        blackKey.className = &#x27;black-key&#x27;;
                        blackKey.dataset.note = note;
                        blackKey.dataset.octave = octave;
                        
                        // 计算黑键位置
                        let leftPos;
                        switch (note) {
                            case &#x27;C#&#x27;: leftPos = whiteKeyIndex * 62 - 18; break;
                            case &#x27;D#&#x27;: leftPos = whiteKeyIndex * 62 - 18; break;
                            case &#x27;F#&#x27;: leftPos = whiteKeyIndex * 62 - 18; break;
                            case &#x27;G#&#x27;: leftPos = whiteKeyIndex * 62 - 18; break;
                            case &#x27;A#&#x27;: leftPos = whiteKeyIndex * 62 - 18; break;
                        }
                        
                        blackKey.style.left = `${leftPos}px`;
                        
                        const label = document.createElement(&#x27;div&#x27;);
                        label.className = &#x27;key-label&#x27;;
                        label.textContent = `${note}${octave}`;
                        blackKey.appendChild(label);
                        
                        blackKey.addEventListener(&#x27;mousedown&#x27;, () =&gt; playNote(note, octave));
                        blackKey.addEventListener(&#x27;mouseup&#x27;, () =&gt; stopNote(note, octave));
                        blackKey.addEventListener(&#x27;mouseenter&#x27;, (e) =&gt; {
                            if (e.buttons === 1) playNote(note, octave);
                        });
                        blackKey.addEventListener(&#x27;mouseleave&#x27;, (e) =&gt; {
                            if (e.buttons === 1) stopNote(note, octave);
                        });
                        
                        piano.appendChild(blackKey);
                    } else {
                        // 白键
                        const whiteKey = document.createElement(&#x27;div&#x27;);
                        whiteKey.className = &#x27;white-key&#x27;;
                        whiteKey.dataset.note = note;
                        whiteKey.dataset.octave = octave;
                        
                        const label = document.createElement(&#x27;div&#x27;);
                        label.className = &#x27;key-label&#x27;;
                        label.textContent = `${note}${octave}`;
                        whiteKey.appendChild(label);
                        
                        whiteKey.addEventListener(&#x27;mousedown&#x27;, () =&gt; playNote(note, octave));
                        whiteKey.addEventListener(&#x27;mouseup&#x27;, () =&gt; stopNote(note, octave));
                        whiteKey.addEventListener(&#x27;mouseenter&#x27;, (e) =&gt; {
                            if (e.buttons === 1) playNote(note, octave);
                        });
                        whiteKey.addEventListener(&#x27;mouseleave&#x27;, (e) =&gt; {
                            if (e.buttons === 1) stopNote(note, octave);
                        });
                        
                        piano.appendChild(whiteKey);
                        whiteKeyIndex++;
                    }
                }
            }
        }
        
        // 播放音符
        function playNote(note, octave) {
            if (!audioContext) initAudio();
            if (audioContext.state === &#x27;suspended&#x27;) {
                audioContext.resume();
            }
            
            // 获取对应的DOM元素并添加active类
            const keyElement = document.querySelector(`[data-note=&quot;${note}&quot;][data-octave=&quot;${octave}&quot;]`);
            if (keyElement) keyElement.classList.add(&#x27;active&#x27;);
            
            // 显示音符名称
            const noteDisplay = document.getElementById(&#x27;note-display&#x27;);
            noteDisplay.textContent = `${note}${octave}`;
            noteDisplay.style.opacity = 1;
            
            // 创建粒子效果
            createParticles(`${note}${octave}`);
            
            // 播放音频
            const freq = getNoteFrequency(note, octave);
            const oscillator = audioContext.createOscillator();
            const gainNode = audioContext.createGain();
            
            // 根据音色设置波形
            switch (currentSynth) {
                case &#x27;piano&#x27;:
                    oscillator.type = &#x27;triangle&#x27;;
                    break;
                case &#x27;electronic&#x27;:
                    oscillator.type = &#x27;sawtooth&#x27;;
                    break;
                case &#x27;synth&#x27;:
                    oscillator.type = &#x27;square&#x27;;
                    break;
            }
            
            oscillator.frequency.value = freq;
            
            // 包络设置
            gainNode.gain.setValueAtTime(0, audioContext.currentTime);
            gainNode.gain.linearRampToValueAtTime(0.5, audioContext.currentTime + 0.01);
            
            // 如果是钢琴音色，添加衰减
            if (currentSynth === &#x27;piano&#x27;) {
                gainNode.gain.exponentialRampToValueAtTime(0.001, audioContext.currentTime + 1.5);
            }
            
            oscillator.connect(gainNode);
            gainNode.connect(masterGain);
            gainNode.connect(reverb);
            
            oscillator.start();
            
            // 保存振荡器引用以便停止
            keyElement.oscillator = oscillator;
            keyElement.gainNode = gainNode;
            
            // 录音
            if (isRecording) {
                recordedNotes.push({
                    note: note,
                    octave: octave,
                    time: audioContext.currentTime - recordStartTime,
                    type: &#x27;start&#x27;
                });
            }
            
            // 添加到序列器
            addToSequencer(`${note}${octave}`);
            
            // 淡出音符显示
            setTimeout(() =&gt; {
                noteDisplay.style.opacity = 0;
            }, 1000);
        }
        
        // 停止音符
        function stopNote(note, octave) {
            const keyElement = document.querySelector(`[data-note=&quot;${note}&quot;][data-octave=&quot;${octave}&quot;]`);
            if (keyElement) {
                keyElement.classList.remove(&#x27;active&#x27;);
                
                if (keyElement.oscillator) {
                    if (currentSynth !== &#x27;piano&#x27;) {
                        keyElement.gainNode.gain.exponentialRampToValueAtTime(0.001, audioContext.currentTime + 0.1);
                        setTimeout(() =&gt; {
                            try {
                                keyElement.oscillator.stop();
                            } catch (e) {
                                // 可能已经停止
                            }
                        }, 100);
                    }
                    
                    keyElement.oscillator = null;
                    keyElement.gainNode = null;
                }
                
                // 录音
                if (isRecording) {
                    recordedNotes.push({
                        note: note,
                        octave: octave,
                        time: audioContext.currentTime - recordStartTime,
                        type: &#x27;stop&#x27;
                    });
                }
            }
        }
        
        // 计算音符频率
        function getNoteFrequency(note, octave) {
            const noteNames = [&#x27;C&#x27;, &#x27;C#&#x27;, &#x27;D&#x27;, &#x27;D#&#x27;, &#x27;E&#x27;, &#x27;F&#x27;, &#x27;F#&#x27;, &#x27;G&#x27;, &#x27;G#&#x27;, &#x27;A&#x27;, &#x27;A#&#x27;, &#x27;B&#x27;];
            const noteIndex = noteNames.indexOf(note);
            const semitoneFromA4 = (octave - 4) * 12 + noteIndex - 9;
            return 440 * Math.pow(2, semitoneFromA4 / 12);
        }
        
        // 初始化Three.js场景
        function initThree() {
            scene = new THREE.Scene();
            camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
            
            renderer = new THREE.WebGLRenderer({ alpha: true });
            renderer.setSize(window.innerWidth, window.innerHeight);
            renderer.setClearColor(0x000000, 0);
            
            document.getElementById(&#x27;canvas-container&#x27;).appendChild(renderer.domElement);
            
            // 添加粒子系统
            initParticles();
            
            // 设置相机位置
            camera.position.z = 5;
            
            // 动画循环
            animate();
            
            // 响应窗口大小变化
            window.addEventListener(&#x27;resize&#x27;, () =&gt; {
                camera.aspect = window.innerWidth / window.innerHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(window.innerWidth, window.innerHeight);
            });
        }
        
        // 初始化粒子系统
        function initParticles() {
            const particleCount = 1000;
            const geometry = new THREE.BufferGeometry();
            const positions = new Float32Array(particleCount * 3);
            const colors = new Float32Array(particleCount * 3);
            
            for (let i = 0; i &lt; particleCount * 3; i += 3) {
                positions[i] = (Math.random() - 0.5) * 10;
                positions[i + 1] = (Math.random() - 0.5) * 10;
                positions[i + 2] = (Math.random() - 0.5) * 10;
                
                colors[i] = Math.random();
                colors[i + 1] = Math.random();
                colors[i + 2] = Math.random();
            }
            
            geometry.setAttribute(&#x27;position&#x27;, new THREE.BufferAttribute(positions, 3));
            geometry.setAttribute(&#x27;color&#x27;, new THREE.BufferAttribute(colors, 3));
            
            const material = new THREE.PointsMaterial({
                size: 0.05,
                vertexColors: true,
                transparent: true,
                opacity: 0.7
            });
            
            particleSystem = new THREE.Points(geometry, material);
            scene.add(particleSystem);
        }
        
        // 创建音符触发粒子效果
        function createParticles(note) {
            const noteFreq = getNoteFrequency(note.slice(0, -1), parseInt(note.slice(-1)));
            const hue = (noteFreq - 130) / (2000 - 130) * 360; // 将频率映射到色相
            
            const geometry = new THREE.BufferGeometry();
            const positions = new Float32Array(300); // 100个粒子 * 3个坐标
            const colors = new Float32Array(300);
            
            for (let i = 0; i &lt; 100; i++) {
                const i3 = i * 3;
                positions[i3] = (Math.random() - 0.5) * 0.2;
                positions[i3 + 1] = (Math.random() - 0.5) * 0.2;
                positions[i3 + 2] = (Math.random() - 0.5) * 0.2;
                
                // 根据音符设置颜色
                colors[i3] = Math.sin(hue / 360 * Math.PI * 2) * 0.5 + 0.5;
                colors[i3 + 1] = Math.sin((hue + 120) / 360 * Math.PI * 2) * 0.5 + 0.5;
                colors[i3 + 2] = Math.sin((hue + 240) / 360 * Math.PI * 2) * 0.5 + 0.5;
            }
            
            geometry.setAttribute(&#x27;position&#x27;, new THREE.BufferAttribute(positions, 3));
            geometry.setAttribute(&#x27;color&#x27;, new THREE.BufferAttribute(colors, 3));
            
            const material = new THREE.PointsMaterial({
                size: 0.1,
                vertexColors: true,
                transparent: true,
                opacity: 1
            });
            
            const particle = new THREE.Points(geometry, material);
            
            // 设置粒子初始位置
            particle.position.set(
                (Math.random() - 0.5) * 4,
                0,
                0
            );
            
            scene.add(particle);
            
            // 添加到粒子数组以便动画
            particles.push({
                system: particle,
                velocity: new THREE.Vector3(
                    (Math.random() - 0.5) * 0.02,
                    Math.random() * 0.02 + 0.01,
                    (Math.random() - 0.5) * 0.02
                ),
                age: 0,
                maxAge: 100
            });
        }
        
        // 动画循环
        function animate() {
            requestAnimationFrame(animate);
            
            // 更新粒子
            for (let i = particles.length - 1; i &gt;= 0; i--) {
                const p = particles[i];
                p.age++;
                
                // 更新位置
                p.system.position.add(p.velocity);
                
                // 更新透明度
                if (p.age &gt; p.maxAge * 0.7) {
                    p.system.material.opacity = 1 - (p.age - p.maxAge * 0.7) / (p.maxAge * 0.3);
                }
                
                // 移除过期粒子
                if (p.age &gt;= p.maxAge) {
                    scene.remove(p.system);
                    particles.splice(i, 1);
                }
            }
            
            // 旋转主粒子系统
            if (particleSystem) {
                particleSystem.rotation.y += 0.001;
            }
            
            renderer.render(scene, camera);
        }
        
        // 添加音符到序列器
        function addToSequencer(note) {
            const sequencer = document.getElementById(&#x27;sequencer&#x27;);
            const noteBar = document.createElement(&#x27;div&#x27;);
            noteBar.className = &#x27;note-bar&#x27;;
            
            // 根据音符设置颜色
            const noteFreq = getNoteFrequency(note.slice(0, -1), parseInt(note.slice(-1)));
            const hue = (noteFreq - 130) / (2000 - 130) * 360;
            noteBar.style.background = `linear-gradient(to right, hsl(${hue}, 100%, 50%), hsl(${hue + 30}, 100%, 50%))`;
            
            noteBar.style.width = `${Math.random() * 50 + 20}px`;
            noteBar.style.top = `${Math.random() * 60 + 10}px`;
            
            sequencer.appendChild(noteBar);
            
            // 动画结束后移除
            setTimeout(() =&gt; {
                if (noteBar.parentNode) {
                    noteBar.parentNode.removeChild(noteBar);
                }
            }, 5000);
        }
        
        // 录音功能
        function toggleRecording() {
            const recordBtn = document.getElementById(&#x27;record-btn&#x27;);
            const playBtn = document.getElementById(&#x27;play-btn&#x27;);
            
            if (!isRecording) {
                isRecording = true;
                recordedNotes = [];
                recordStartTime = audioContext.currentTime;
                recordBtn.classList.add(&#x27;recording&#x27;);
                recordBtn.textContent = &#x27;⏹&#x27;;
            } else {
                isRecording = false;
                recordBtn.classList.remove(&#x27;recording&#x27;);
                recordBtn.textContent = &#x27;⏺&#x27;;
                
                if (recordedNotes.length &gt; 0) {
                    playBtn.disabled = false;
                }
            }
        }
        
        // 播放录音
        function playRecording() {
            const playBtn = document.getElementById(&#x27;play-btn&#x27;);
            playBtn.disabled = true;
            
            for (const noteEvent of recordedNotes) {
                setTimeout(() =&gt; {
                    if (noteEvent.type === &#x27;start&#x27;) {
                        playNote(noteEvent.note, noteEvent.octave);
                    } else {
                        stopNote(noteEvent.note, noteEvent.octave);
                    }
                }, noteEvent.time * 1000);
            }
            
            // 录音播放完毕后重新启用播放按钮
            const lastEvent = recordedNotes[recordedNotes.length - 1];
            setTimeout(() =&gt; {
                playBtn.disabled = false;
            }, lastEvent.time * 1000 + 100);
        }
        
        // 切换主题
        function toggleTheme() {
            document.body.classList.toggle(&#x27;light-theme&#x27;);
            const themeBtn = document.getElementById(&#x27;theme-toggle&#x27;);
            themeBtn.textContent = document.body.classList.contains(&#x27;light-theme&#x27;) ? &#x27;深色主题&#x27; : &#x27;霓虹主题&#x27;;
        }
        
        // 切换音色
        function toggleSynth() {
            const synthBtn = document.getElementById(&#x27;synth-toggle&#x27;);
            switch (currentSynth) {
                case &#x27;piano&#x27;:
                    currentSynth = &#x27;electronic&#x27;;
                    synthBtn.textContent = &#x27;切换音色 (电子)&#x27;;
                    break;
                case &#x27;electronic&#x27;:
                    currentSynth = &#x27;synth&#x27;;
                    synthBtn.textContent = &#x27;切换音色 (合成)&#x27;;
                    break;
                case &#x27;synth&#x27;:
                    currentSynth = &#x27;piano&#x27;;
                    synthBtn.textContent = &#x27;切换音色 (钢琴)&#x27;;
                    break;
            }
        }
        
        // 初始化
        function init() {
            createPiano();
            initThree();
            
            // 事件监听
            document.getElementById(&#x27;record-btn&#x27;).addEventListener(&#x27;click&#x27;, toggleRecording);
            document.getElementById(&#x27;play-btn&#x27;).addEventListener(&#x27;click&#x27;, playRecording);
            document.getElementById(&#x27;theme-toggle&#x27;).addEventListener(&#x27;click&#x27;, toggleTheme);
            document.getElementById(&#x27;synth-toggle&#x27;).addEventListener(&#x27;click&#x27;, toggleSynth);
            
            // 键盘事件
            document.addEventListener(&#x27;keydown&#x27;, (e) =&gt; {
                if (e.repeat) return;
                
                const note = keyboardMap[e.code];
                const octave = octaveMap[e.code];
                
                if (note &amp;&amp; octave) {
                    const keyElement = document.querySelector(`[data-note=&quot;${note}&quot;][data-octave=&quot;${octave}&quot;]`);
                    if (keyElement &amp;&amp; !keyElement.classList.contains(&#x27;active&#x27;)) {
                        playNote(note, octave);
                    }
                }
            });
            
            document.addEventListener(&#x27;keyup&#x27;, (e) =&gt; {
                const note = keyboardMap[e.code];
                const octave = octaveMap[e.code];
                
                if (note &amp;&amp; octave) {
                    stopNote(note, octave);
                }
            });
        }
        
        // 页面加载后初始化
        window.addEventListener(&#x27;DOMContentLoaded&#x27;, init);
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

## 三）3D 粒子星河

如果你也想打造这个梦幻场景，可以直接复制下面的提示词：

```
创建一个 3D 粒子银河，包含旋转的星云和动态光照效果。
```

生成后的视觉效果如下：

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;3D 粒子银河&lt;/title&gt;
    &lt;style&gt;
        body {
            margin: 0;
            overflow: hidden;
            background-color: #000;
        }
        canvas {
            display: block;
        }
        .controls {
            position: absolute;
            top: 10px;
            left: 10px;
            color: white;
            font-family: Arial, sans-serif;
            background-color: rgba(0, 0, 0, 0.5);
            padding: 10px;
            border-radius: 5px;
        }
        .controls label {
            display: block;
            margin-bottom: 5px;
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;canvas id=&quot;galaxyCanvas&quot;&gt;&lt;/canvas&gt;
    
    &lt;div class=&quot;controls&quot;&gt;
        &lt;label&gt;
            旋转速度: &lt;input type=&quot;range&quot; id=&quot;rotationSpeed&quot; min=&quot;0&quot; max=&quot;1&quot; step=&quot;0.01&quot; value=&quot;0.5&quot;&gt;
            &lt;span id=&quot;rotationValue&quot;&gt;0.5&lt;/span&gt;
        &lt;/label&gt;
        &lt;label&gt;
            粒子数量: &lt;input type=&quot;range&quot; id=&quot;particleCount&quot; min=&quot;5000&quot; max=&quot;20000&quot; step=&quot;500&quot; value=&quot;10000&quot;&gt;
            &lt;span id=&quot;particleValue&quot;&gt;10000&lt;/span&gt;
        &lt;/label&gt;
        &lt;label&gt;
            光照强度: &lt;input type=&quot;range&quot; id=&quot;lightIntensity&quot; min=&quot;0.1&quot; max=&quot;5&quot; step=&quot;0.1&quot; value=&quot;1.5&quot;&gt;
            &lt;span id=&quot;lightValue&quot;&gt;1.5&lt;/span&gt;
        &lt;/label&gt;
    &lt;/div&gt;

    &lt;script&gt;
        const canvas = document.getElementById(&#x27;galaxyCanvas&#x27;);
        const ctx = canvas.getContext(&#x27;2d&#x27;);
        
        // Set canvas to full window size
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        
        // Galaxy parameters
        let config = {
            particleCount: 10000,
            galaxyRadius: Math.min(canvas.width, canvas.height) * 0.4,
            galaxyThickness: 100,
            armCount: 4,
            armWidthFactor: 0.5,
            rotationSpeed: 0.5,
            centerColor: &#x27;#ffffff&#x27;,
            innerColor: &#x27;#4287f5&#x27;,
            middleColor: &#x27;#42adf5&#x27;,
            outerColor: &#x27;#9c42f5&#x27;,
            lightIntensity: 1.5,
            lightColor: &#x27;#ffffff&#x27;,
            lightSource: { x: 0, y: 0, z: 0 }
        };

        // Particle class
        class Particle {
            constructor() {
                this.reset();
            }
            
            reset() {
                // Random angle for spiral arms
                const arm = Math.floor(Math.random() * config.armCount);
                const armAngle = (arm / config.armCount) * Math.PI * 2;
                
                // Distance from center (exponential distribution)
                const distanceFromCenter = Math.pow(Math.random(), 0.5) * config.galaxyRadius;
                
                // Spiral factor (tighter at center)
                const spiralFactor = 0.2 - (distanceFromCenter / config.galaxyRadius) * 0.15;
                
                // Calculate angle based on distance for spiral effect
                const spiralAngle = armAngle + distanceFromCenter * spiralFactor;
                
                // Add some randomness to arm width
                const armOffset = (Math.random() - 0.5) * config.armWidthFactor * distanceFromCenter;
                
                // Calculate position
                this.x = Math.cos(spiralAngle) * distanceFromCenter + Math.cos(spiralAngle + Math.PI/2) * armOffset;
                this.y = Math.sin(spiralAngle) * distanceFromCenter + Math.sin(spiralAngle + Math.PI/2) * armOffset;
                this.z = (Math.random() - 0.5) * config.galaxyThickness;
                
                // Store original position for rotation
                this.originalX = this.x;
                this.originalY = this.y;
                this.originalZ = this.z;
                
                // Random size
                this.size = Math.random() * 2 + 0.5;
                
                // Color based on distance from center
                const distanceRatio = distanceFromCenter / config.galaxyRadius;
                if (distanceRatio &lt; 0.3) {
                    this.color = config.centerColor;
                } else if (distanceRatio &lt; 0.5) {
                    this.color = config.innerColor;
                } else if (distanceRatio &lt; 0.7) {
                    this.color = config.middleColor;
                } else {
                    this.color = config.outerColor;
                }
                
                // Rotation speed (varies by distance)
                this.rotationSpeed = (1 - distanceRatio) * 0.002 * config.rotationSpeed;
                
                // Brightness
                this.brightness = Math.random() * 0.5 + 0.5;
            }
            
            update() {
                // Rotate particle around center
                const angle = this.rotationSpeed;
                const cos = Math.cos(angle);
                const sin = Math.sin(angle);
                
                // Store current position
                const tempX = this.x;
                const tempZ = this.z;
                
                // Apply 3D rotation
                this.x = this.originalX * cos - this.originalZ * sin;
                this.z = this.originalX * sin + this.originalZ * cos;
                
                // Update original position for next frame
                this.originalX = this.x;
                this.originalZ = this.z;
                
                // Apply lighting effect
                const distanceFromLight = Math.sqrt(
                    Math.pow(this.x - config.lightSource.x, 2) + 
                    Math.pow(this.y - config.lightSource.y, 2) + 
                    Math.pow(this.z - config.lightSource.z, 2)
                );
                
                this.lightFactor = Math.max(0.1, 1 - distanceFromLight / (config.galaxyRadius * 1.5));
                this.lightFactor *= config.lightIntensity;
            }
            
            draw() {
                // 3D projection
                const perspective = 1;
                const scale = perspective / (perspective + this.z / 1000);
                
                const screenX = canvas.width / 2 + this.x * scale;
                const screenY = canvas.height / 2 + this.y * scale;
                
                // Don&#x27;t draw particles too close to edge
                if (screenX &lt; 0 || screenX &gt; canvas.width || screenY &lt; 0 || screenY &gt; canvas.height) {
                    return;
                }
                
                // Calculate color with lighting
                const color = this.applyLighting(this.color);
                
                // Draw particle
                ctx.beginPath();
                ctx.arc(screenX, screenY, this.size * scale * this.lightFactor, 0, Math.PI * 2);
                ctx.fillStyle = color;
                ctx.fill();
            }
            
            applyLighting(color) {
                // Parse color
                const r = parseInt(color.slice(1, 3), 16);
                const g = parseInt(color.slice(3, 5), 16);
                const b = parseInt(color.slice(5, 7), 16);
                
                // Apply lighting
                const factor = this.lightFactor * this.brightness;
                const rr = Math.min(255, Math.floor(r * factor));
                const gg = Math.min(255, Math.floor(g * factor));
                const bb = Math.min(255, Math.floor(b * factor));
                
                // Convert back to hex
                return `#${rr.toString(16).padStart(2, &#x27;0&#x27;)}${gg.toString(16).padStart(2, &#x27;0&#x27;)}${bb.toString(16).padStart(2, &#x27;0&#x27;)}`;
            }
        }
        
        // Create particles
        let particles = [];
        
        function createParticles() {
            particles = [];
            for (let i = 0; i &lt; config.particleCount; i++) {
                particles.push(new Particle());
            }
        }
        
        // Animation loop
        function animate() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            
            // Sort particles by z-index for proper rendering
            particles.sort((a, b) =&gt; b.z - a.z);
            
            // Update and draw particles
            particles.forEach(particle =&gt; {
                particle.update();
                particle.draw();
            });
            
            // Add central glow effect
            const centerGlow = ctx.createRadialGradient(
                canvas.width / 2, canvas.height / 2, 0,
                canvas.width / 2, canvas.height / 2, config.galaxyRadius * 0.3
            );
            centerGlow.addColorStop(0, &#x27;rgba(255, 255, 255, 0.3)&#x27;);
            centerGlow.addColorStop(0.5, &#x27;rgba(100, 150, 255, 0.1)&#x27;);
            centerGlow.addColorStop(1, &#x27;rgba(0, 0, 0, 0)&#x27;);
            
            ctx.fillStyle = centerGlow;
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            
            requestAnimationFrame(animate);
        }
        
        // Handle window resize
        window.addEventListener(&#x27;resize&#x27;, () =&gt; {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
            config.galaxyRadius = Math.min(canvas.width, canvas.height) * 0.4;
            createParticles();
        });
        
        // Controls
        const rotationSpeedSlider = document.getElementById(&#x27;rotationSpeed&#x27;);
        const rotationValue = document.getElementById(&#x27;rotationValue&#x27;);
        const particleCountSlider = document.getElementById(&#x27;particleCount&#x27;);
        const particleValue = document.getElementById(&#x27;particleValue&#x27;);
        const lightIntensitySlider = document.getElementById(&#x27;lightIntensity&#x27;);
        const lightValue = document.getElementById(&#x27;lightValue&#x27;);
        
        rotationSpeedSlider.addEventListener(&#x27;input&#x27;, () =&gt; {
            config.rotationSpeed = parseFloat(rotationSpeedSlider.value);
            rotationValue.textContent = rotationSpeedSlider.value;
        });
        
        particleCountSlider.addEventListener(&#x27;input&#x27;, () =&gt; {
            config.particleCount = parseInt(particleCountSlider.value);
            particleValue.textContent = particleCountSlider.value;
            createParticles();
        });
        
        lightIntensitySlider.addEventListener(&#x27;input&#x27;, () =&gt; {
            config.lightIntensity = parseFloat(lightIntensitySlider.value);
            lightValue.textContent = lightIntensitySlider.value;
        });
        
        // Initialize
        createParticles();
        animate();
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

![](img/7a18be1fec64ae5519c2a0763341d79e.png)

## 四）任务提醒助手

提示指令：

```
请使用 JavaScript 实现一个跨平台的任务提醒器：

功能需求：
1. 用户输入提醒内容 + 时间（例如：明天 9:00 喝水）
2. 时间到点后触发弹窗提醒（前端可见）
3. 存储在 LocalStorage，并允许用户删除提醒
4. 页面刷新后还能继续保留提醒状态

输出：
- 完整 HTML + JS 代码
- 所有功能拆解模块化
- 每一块逻辑解释
```

实际表现：

![](img/ea73911dd16061a5fb4001e76f5f101e.png)

核心代码：

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
  &lt;meta charset=&quot;UTF-8&quot; /&gt;
  &lt;title&gt;跨平台任务提醒器&lt;/title&gt;
  &lt;style&gt;
    body {
      font-family: sans-serif;
      max-width: 600px;
      margin: 40px auto;
      padding: 0 1rem;
      background: #fafafa;
    }
    #app h1 {
      text-align: center;
    }
    .form-group {
      margin-bottom: 1rem;
    }
    label {
      display: block;
      margin-bottom: 0.5rem;
      font-weight: bold;
    }
    input[type=&quot;text&quot;],
    input[type=&quot;datetime-local&quot;] {
      width: 100%;
      padding: 0.5rem;
      box-sizing: border-box;
    }
    button {
      padding: 0.5rem 1rem;
      cursor: pointer;
    }
    ul#list {
      list-style: none;
      padding: 0;
    }
    li {
      background: #fff;
      margin-bottom: 0.5rem;
      padding: 0.75rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-radius: 4px;
      box-shadow: 0 1px 3px rgba(0,0,0,.1);
    }
    li button {
      background: #e74c3c;
      color: #fff;
      border: none;
      border-radius: 3px;
      padding: 0.25rem 0.5rem;
    }
  &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;div id=&quot;app&quot;&gt;
    &lt;h1&gt;任务提醒器&lt;/h1&gt;

    &lt;!-- 添加提醒表单 --&gt;
    &lt;form id=&quot;reminderForm&quot;&gt;
      &lt;div class=&quot;form-group&quot;&gt;
        &lt;label for=&quot;content&quot;&gt;提醒内容&lt;/label&gt;
        &lt;input id=&quot;content&quot; type=&quot;text&quot; placeholder=&quot;喝水&quot; required /&gt;
      &lt;/div&gt;
      &lt;div class=&quot;form-group&quot;&gt;
        &lt;label for=&quot;time&quot;&gt;提醒时间&lt;/label&gt;
        &lt;input id=&quot;time&quot; type=&quot;datetime-local&quot; required /&gt;
      &lt;/div&gt;
      &lt;button type=&quot;submit&quot;&gt;添加提醒&lt;/button&gt;
    &lt;/form&gt;

    &lt;!-- 提醒列表 --&gt;
    &lt;h2&gt;我的提醒&lt;/h2&gt;
    &lt;ul id=&quot;list&quot;&gt;&lt;/ul&gt;
  &lt;/div&gt;

  &lt;!-- 弹窗提醒模板 --&gt;
  &lt;div id=&quot;alertTemplate&quot; style=&quot;display:none; position:fixed; top:20%; left:50%; transform:translateX(-50%);
                                  background:#fff; border:1px solid #ccc; padding:1rem 2rem; border-radius:6px;
                                  box-shadow:0 4px 12px rgba(0,0,0,.2); z-index:9999;&quot;&gt;
    &lt;h3&gt;⏰ 提醒&lt;/h3&gt;
    &lt;p id=&quot;alertText&quot;&gt;&lt;/p&gt;
    &lt;button onclick=&quot;closeAlert()&quot;&gt;知道了&lt;/button&gt;
  &lt;/div&gt;

  &lt;script&gt;
    /* =========================================================
       1. 工具函数
    ========================================================= */
    const Utils = {
      // 生成唯一 id
      uuid() {
        return Date.now().toString(36) + Math.random().toString(36).substr(2);
      },

      // 将本地时间字符串转时间戳
      parseLocal(str) {
        return new Date(str).getTime();
      },

      // 存储键名
      STORAGE_KEY: &#x27;reminders&#x27;
    };

    /* =========================================================
       2. 数据层：负责与 LocalStorage 交互
    ========================================================= */
    const Data = {
      // 读取所有提醒
      getAll() {
        const raw = localStorage.getItem(Utils.STORAGE_KEY);
        return raw ? JSON.parse(raw) : [];
      },

      // 保存整个数组
      save(list) {
        localStorage.setItem(Utils.STORAGE_KEY, JSON.stringify(list));
      },

      // 新增一条
      add(item) {
        const list = this.getAll();
        list.push(item);
        this.save(list);
      },

      // 删除一条
      remove(id) {
        const list = this.getAll().filter(r =&gt; r.id !== id);
        this.save(list);
      }
    };

    /* =========================================================
       3. 视图层：负责渲染 DOM
    ========================================================= */
    const View = {
      // 渲染列表
      render(list) {
        const ul = document.getElementById(&#x27;list&#x27;);
        ul.innerHTML = &#x27;&#x27;;

        list.forEach(r =&gt; {
          const li = document.createElement(&#x27;li&#x27;);
          li.dataset.id = r.id;

          const timeStr = new Date(r.timestamp).toLocaleString(&#x27;zh-CN&#x27;);
          li.innerHTML = `
            &lt;span&gt;${r.content} — ${timeStr}&lt;/span&gt;
            &lt;button class=&quot;deleteBtn&quot;&gt;删除&lt;/button&gt;
          `;
          ul.appendChild(li);
        });
      },

      // 显示弹窗
      showAlert(text) {
        const tpl = document.getElementById(&#x27;alertTemplate&#x27;);
        document.getElementById(&#x27;alertText&#x27;).textContent = text;
        tpl.style.display = &#x27;block&#x27;;
      },

      // 关闭弹窗
      closeAlert() {
        document.getElementById(&#x27;alertTemplate&#x27;).style.display = &#x27;none&#x27;;
      }
    };
    // 暴露给全局，供模板点击事件使用
    window.closeAlert = View.closeAlert;

    /* =========================================================
       4. 控制器：负责业务逻辑 &amp; 事件绑定
    ========================================================= */
    const Controller = {
      // 初始化
      init() {
        // 1. 渲染已有数据
        View.render(Data.getAll());

        // 2. 绑定添加表单事件
        document.getElementById(&#x27;reminderForm&#x27;).addEventListener(&#x27;submit&#x27;, e =&gt; {
          e.preventDefault();
          this.handleAdd();
        });

        // 3. 绑定删除事件（事件委托）
        document.getElementById(&#x27;list&#x27;).addEventListener(&#x27;click&#x27;, e =&gt; {
          if (e.target.classList.contains(&#x27;deleteBtn&#x27;)) {
            const id = e.target.parentElement.dataset.id;
            Data.remove(id);
            this.refreshTimers();
          }
        });

        // 4. 首次启动计时器
        this.refreshTimers();
      },

      // 添加提醒
      handleAdd() {
        const content = document.getElementById(&#x27;content&#x27;).value.trim();
        const timeStr = document.getElementById(&#x27;time&#x27;).value;

        if (!content || !timeStr) return;

        const timestamp = Utils.parseLocal(timeStr);
        if (timestamp &lt;= Date.now()) {
          alert(&#x27;提醒时间必须大于当前时间！&#x27;);
          return;
        }

        const item = { id: Utils.uuid(), content, timestamp };
        Data.add(item);
        this.refreshTimers();
        e.target.reset();
      },

      // 刷新所有计时器
      refreshTimers() {
        // 清掉之前的计时器
        if (this._timers) this._timers.forEach(t =&gt; clearTimeout(t));
        this._timers = [];

        // 重新设置
        Data.getAll().forEach(r =&gt; {
          const delay = r.timestamp - Date.now();
          if (delay &gt; 0) {
            const t = setTimeout(() =&gt; {
              View.showAlert(r.content);
              // 弹窗后自动移除（可选）
              Data.remove(r.id);
              this.refreshTimers();
            }, delay);
            this._timers.push(t);
          } else {
            // 过期记录直接清理
            Data.remove(r.id);
          }
        });

        // 重新渲染列表
        View.render(Data.getAll());
      }
    };

    /* =========================================================
       5. 启动应用
    ========================================================= */
    Controller.init();
  &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

综合实测来看，它不仅超越 DeepSeek，还与 Claude 4 不相上下，堪称国产大模型的骄傲。

# 三、Kimi API Key 申请指南

首要步骤是前往 Kimi 开放平台，获取属于自己的 API Key。

## 一）登录 Kimi 后台管理

打开 Kimi 开放平台页面：https://platform.moonshot.cn/console/api-keys

登录支持手机号，也可扫码使用🛰️完成验证。

![](img/3f8bdbbaf40d7263188d5481ee93a3a5.png)

登录之后，点击页面右上角的“用户中心”入口：

![](img/c7fea9357902078a7d68f12476c1ca0d.png)

## 二）生成 API Key

第一步：找到并点击 API Key 管理

第二步：点击创建 API Key 按钮

![](img/4e37ec703ac9f8273136e9e76708e961.png)
步骤三：给 API 密钥起个易识别的名称（像是 Claude Code 或 cline），便于日后核对花费。项目区域保持 default 不动，填好后直接确认。

![](img/6e6042199c784437884ac1a477e0a23b.png)
步骤四：确认提交后会生成密钥，点击右侧复制图标，将密钥备份保存。密钥仅展示一次，丢失后需重新生成。

![](img/7f7a37dd0094ee9d16ec2073ea3c7e89.png)

## 三）账户余额充值

进入充值页面，必须先充值 50 元才能发起 API 调用，若起初只充了 10 元，请求将失败。

![](img/19bb76874256aa7e8664a36eef37607e.png)

充值成功后，请核对账户余额是否达到 50 元。

![](img/cfee55c4f502a81b6d6543277829ea70.png)

# 四、Claude Code 接入 Kimi K2

## 一）安装 Claude Code 工具

**环境检查：Node 版本**

打开终端，先查询 Node 版本，运行命令：

```
node -v
```
![](img/14bfd6ce0dccf1d4c825a12a59d95f2b.png)

Node 版本需达到 20 或以上。未安装的用户可从官网获取：https://nodejs.org/en/download

**下载安装命令**

在终端中执行下方安装指令：

```
npm install -g @anthropic-ai/claude-code
```

**验证安装结果**

输入查看 Claude 版本的命令，终端若正常返回版本号，即表示安装成功。

```
Claude -v
```

提示：Claude 与 -v 之间要加一个空格。

![](img/fff651195d3e285ca4ead382c3699c7c.png)

## 二）编辑器插件安装

下面以 VS Code 为例演示（Cursor 操作步骤相似）。

**打开扩展面板**

在左侧栏打开扩展管理。

快捷键：

Windows：Ctrl + Shift + X

macOS：Cmd + Shift + X

搜索 Claude Code 插件

挑选 Claude Code for VSCode 完成安装

![](img/05e05a2a4d7b661ef83f05a7c34f8e26.png)

装好之后，点击右侧 Claude Code 图标即可启动。

![](img/33fb6497c33f7ecdf679a2abd86794fc.png)

或者用快捷键直接唤起 Claude Code

快捷键：Mac 按 Cmd+Esc，Windows/Linux 按 Ctrl+Esc。

在终端里启动 Claude Code

切换到某个项目目录，或打开项目文件夹

```
cd your-project-directory
```

启动命令

在终端里执行

```
claude
```
![](img/da5f5a00044144b9227825a04dc30df9.png)

## 三）命令行操作界面

## 四）斜杠命令说明

官方参考文档：https://docs.anthropic.com/zh-CN/docs/claude-code/overview

## 五）接入 Kimi K2 模型

鉴于近期镜像源不够稳定，且国内账号存在封号风险，正值 Kimi K2 发布并支持接入 Claude Code。

在终端中运行下列命令

注意：请替换为你刚才创建的 Kimi API Key

```
export ANTHROPIC_AUTH_TOKEN= 替换你刚刚创建的 kimi-api-key
export ANTHROPIC_BASE_URL=https://api.moonshot.cn/anthropic
claude
```

配置完毕后，实际调用的 API 就会切换为 Kimi。

![](img/a997ae37ee46f392b016067e03b460b0.png)

### 示例一：三角函数可视化演示工具

输入的提示词：

```
用 HTML + CSS + JavaScript 创建一个 可视化三角函数演示工具，用于动态展示三角函数（如 sin、cos、tan）的图像和单位圆上的变化过程。

功能包括：

1、单位圆中动态角度旋转

2、曲线图中同步显示对应的 sin 和 cos 值

3、鼠标拖动控制角度

4、动画播放功能

5、滑动条控制和输入框角度
```

它会先自动拆解目标并规划任务，每完成一步便刷新待办列表

![](img/b8f157f4555a6e3e2c0ba4580c83c1a2.png)

新建、修改等操作也会弹出确认提示。

![](img/a817b919941d869ce3efc1dfb7cd2024.png)

虽说没有可视化界面，但每一步的落地都会同步更新，使用者能掌握进度，避免最后得到一堆天马行空的成果。

![](img/4bc7c067fb388c9a00dbae5961c648cf.png)
![](img/2259abb44ae7334e371ea369c15fda21.png)

运行效果：

![](img/ce5f99a4b2c2ad222c9e68e2c233eabd.png)
![](img/08c20d4b18b8f0db06cabc2016d94bd7.png)

[2025-07-15 15-07-47.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/U0mlb7YRKodl7qxmvOocLkN9nmb)

### 示例二：赛博风格 PPT

```
搜索 kimi-k2 的信息，生成一个赛博朋克风格的精美PPT演示网页
```
![](img/3de1b516b96043a7b5be30c7a480e72f.png)

[2025-07-15 17-18-51.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Xn5mbuezIoVUA2xCJyScHyZUnpg)

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;赛博朋克演示&lt;/title&gt;
    &lt;style&gt;
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: &#x27;Courier New&#x27;, monospace;
            background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
            color: #00ff9f;
            overflow: hidden;
            height: 100vh;
        }

        /* 矩阵雨背景效果 */
        .matrix-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            opacity: 0.1;
        }

        /* 主容器 */
        .presentation-container {
            position: relative;
            width: 100%;
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        /* 幻灯片容器 */
        .slide {
            display: none;
            padding: 40px;
            max-width: 90%;
            max-height: 90%;
            border: 2px solid #00ff9f;
            border-radius: 15px;
            background: rgba(0, 0, 0, 0.8);
            backdrop-filter: blur(10px);
            box-shadow: 
                0 0 20px #00ff9f,
                inset 0 0 20px rgba(0, 255, 159, 0.1);
            animation: slideIn 0.8s ease-out;
        }

        .slide.active {
            display: block;
        }

        .slide h1 {
            font-size: 3rem;
            margin-bottom: 30px;
            text-align: center;
            color: #ff006e;
            text-shadow: 0 0 10px #ff006e;
            text-transform: uppercase;
            letter-spacing: 3px;
        }

        .slide h2 {
            font-size: 2rem;
            margin-bottom: 20px;
            color: #00d4ff;
            text-shadow: 0 0 8px #00d4ff;
            border-left: 4px solid #00d4ff;
            padding-left: 20px;
        }

        .slide p, .slide li {
            font-size: 1.2rem;
            line-height: 1.8;
            margin-bottom: 15px;
            color: #ffffff;
            text-shadow: 0 0 3px #00ff9f;
        }

        .slide ul {
            padding-left: 30px;
        }

        .slide li {
            margin-bottom: 10px;
            position: relative;
        }

        .slide li::before {
            content: &quot;&gt;&quot;;
            color: #ff006e;
            font-weight: bold;
            position: absolute;
            left: -20px;
        }

        /* 导航控制 */
        .navigation {
            position: fixed;
            bottom: 30px;
            left: 50%;
            transform: translateX(-50%);
            display: flex;
            gap: 20px;
            z-index: 100;
        }

        .nav-btn {
            padding: 12px 25px;
            background: transparent;
            border: 2px solid #00ff9f;
            color: #00ff9f;
            cursor: pointer;
            border-radius: 25px;
            font-family: &#x27;Courier New&#x27;, monospace;
            font-size: 16px;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .nav-btn:hover {
            background: #00ff9f;
            color: #000;
            box-shadow: 0 0 15px #00ff9f;
            transform: scale(1.05);
        }

        .nav-btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }

        .slide-counter {
            position: fixed;
            top: 30px;
            right: 30px;
            font-size: 1.2rem;
            color: #00ff9f;
            background: rgba(0, 0, 0, 0.7);
            padding: 10px 20px;
            border-radius: 20px;
            border: 1px solid #00ff9f;
        }

        /* 动画效果 */
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(50px) scale(0.9);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        @keyframes glitch {
            0% { text-shadow: 0 0 5px #00ff9f; }
            25% { text-shadow: -2px 0 5px #ff006e, 2px 0 5px #00d4ff; }
            50% { text-shadow: 2px 0 5px #ff006e, -2px 0 5px #00d4ff; }
            75% { text-shadow: -2px 0 5px #00d4ff, 2px 0 5px #ff006e; }
            100% { text-shadow: 0 0 5px #00ff9f; }
        }

        .glitch-effect {
            animation: glitch 2s infinite;
        }

        /* 网格背景 */
        .grid-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: 
                linear-gradient(rgba(0, 255, 159, 0.1) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 255, 159, 0.1) 1px, transparent 1px);
            background-size: 50px 50px;
            z-index: -2;
        }

        /* 加载动画 */
        .loading {
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 2rem;
            color: #00ff9f;
            z-index: 1000;
        }

        /* 增强的赛博朋克效果 */
        .highlight-box {
            border: 2px solid #00ff9f;
            border-radius: 10px;
            background: rgba(0, 255, 159, 0.1);
            padding: 15px;
            margin: 15px 0;
            box-shadow: 0 0 15px rgba(0, 255, 159, 0.3);
        }

        .neon-text {
            text-shadow: 
                0 0 5px currentColor,
                0 0 10px currentColor,
                0 0 15px currentColor;
        }

        .data-display {
            font-family: &#x27;Courier New&#x27;, monospace;
            background: rgba(0, 0, 0, 0.6);
            border-left: 3px solid #ff006e;
            padding: 10px 15px;
            margin: 10px 0;
            font-size: 1.1rem;
        }

        .pulse-effect {
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.7; }
            100% { opacity: 1; }
        }

        .slide h1 {
            position: relative;
        }

        .slide h1::after {
            content: &#x27;&#x27;;
            position: absolute;
            bottom: -10px;
            left: 50%;
            transform: translateX(-50%);
            width: 100px;
            height: 2px;
            background: linear-gradient(90deg, transparent, #ff006e, transparent);
            animation: scanning 2s linear infinite;
        }

        @keyframes scanning {
            0% { transform: translateX(-200%); }
            100% { transform: translateX(200%); }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;grid-bg&quot;&gt;&lt;/div&gt;
    &lt;canvas class=&quot;matrix-bg&quot; id=&quot;matrix&quot;&gt;&lt;/canvas&gt;
    
    &lt;div class=&quot;slide-counter&quot;&gt;
        &lt;span id=&quot;current-slide&quot;&gt;1&lt;/span&gt; / &lt;span id=&quot;total-slides&quot;&gt;6&lt;/span&gt;
    &lt;/div&gt;

    &lt;div class=&quot;presentation-container&quot;&gt;
        &lt;!-- 第一张幻灯片：标题页 --&gt;
        &lt;div class=&quot;slide active&quot;&gt;
            &lt;h1 class=&quot;glitch-effect&quot;&gt;KIMI K2&lt;/h1&gt;
            &lt;div style=&quot;text-align: center; margin-top: 50px;&quot;&gt;
                &lt;h2&gt;MoE架构开源大模型&lt;/h2&gt;
                &lt;p style=&quot;font-size: 1.5rem; margin-top: 30px; color: #ff006e;&quot;&gt;
                    万亿参数 · Agent智能 · 商业落地
                &lt;/p&gt;
                &lt;p style=&quot;font-size: 1rem; margin-top: 20px; color: #00d4ff;&quot;&gt;
                    代码生成 | Agent任务 | 数学推理
                &lt;/p&gt;
            &lt;/div&gt;
        &lt;/div&gt;

        &lt;!-- 第二张幻灯片：技术架构创新 --&gt;
        &lt;div class=&quot;slide&quot;&gt;
            &lt;h1&gt;技术架构创新&lt;/h1&gt;
            &lt;h2&gt;万亿参数高效训练&lt;/h2&gt;
            &lt;ul&gt;
                &lt;li&gt;采用MuonClip优化器完成15.5T token稳定训练&lt;/li&gt;
                &lt;li&gt;解决万亿参数模型loss spike难题&lt;/li&gt;
                &lt;li&gt;创新数据合成pipeline覆盖数千工具类型&lt;/li&gt;
            &lt;/ul&gt;
            &lt;h2 style=&quot;margin-top: 30px;&quot;&gt;能力三重突破&lt;/h2&gt;
            &lt;div class=&quot;highlight-box&quot;&gt;
                &lt;div class=&quot;data-display&quot;&gt;
                    &lt;span class=&quot;neon-text&quot; style=&quot;color: #ff006e;&quot;&gt;代码生成&lt;/span&gt;：3D粒子银河/期货交易系统等复杂场景一键生成
                &lt;/div&gt;
                &lt;div class=&quot;data-display&quot;&gt;
                    &lt;span class=&quot;neon-text&quot; style=&quot;color: #00d4ff;&quot;&gt;Agentic智能&lt;/span&gt;：13万行数据分析→可视化报告全流程自动化
                &lt;/div&gt;
                &lt;div class=&quot;data-display&quot;&gt;
                    &lt;span class=&quot;neon-text&quot; style=&quot;color: #00ff9f;&quot;&gt;风格迁移&lt;/span&gt;：科研文本→初中生语气的精准表达转换
                &lt;/div&gt;
            &lt;/div&gt;
        &lt;/div&gt;

        &lt;!-- 第三张幻灯片：开源生态布局 --&gt;
        &lt;div class=&quot;slide&quot;&gt;
            &lt;h1&gt;开源生态布局&lt;/h1&gt;
            &lt;h2&gt;双模型开放策略&lt;/h2&gt;
            &lt;ul&gt;
                &lt;li&gt;&lt;strong style=&quot;color: #ff006e;&quot;&gt;Base版（预训练）&lt;/strong&gt;：支持科研定制，开放架构&lt;/li&gt;
                &lt;li&gt;&lt;strong style=&quot;color: #00d4ff;&quot;&gt;Instruct版（微调）&lt;/strong&gt;：开箱即用问答/Agent任务&lt;/li&gt;
            &lt;/ul&gt;
            &lt;h2 style=&quot;margin-top: 30px;&quot;&gt;全栈兼容性&lt;/h2&gt;
            &lt;ul&gt;
                &lt;li&gt;适配vLLM/SGLang等主流推理引擎&lt;/li&gt;
                &lt;li&gt;提供OpenAI/Anthropic双格式API接口&lt;/li&gt;
                &lt;li&gt;完整的开发者工具链支持&lt;/li&gt;
            &lt;/ul&gt;
        &lt;/div&gt;

        &lt;!-- 第四张幻灯片：商业落地策略 --&gt;
        &lt;div class=&quot;slide&quot;&gt;
            &lt;h1&gt;商业落地策略&lt;/h1&gt;
            &lt;h2&gt;灵活定价体系&lt;/h2&gt;
            &lt;div class=&quot;highlight-box&quot;&gt;
                &lt;div class=&quot;data-display pulse-effect&quot;&gt;
                    输入：&lt;span class=&quot;neon-text&quot; style=&quot;color: #00ff9f;&quot;&gt;4元/百万token&lt;/span&gt;
                &lt;/div&gt;
                &lt;div class=&quot;data-display pulse-effect&quot;&gt;
                    输出：&lt;span class=&quot;neon-text&quot; style=&quot;color: #ff006e;&quot;&gt;16元/百万token&lt;/span&gt;
                &lt;/div&gt;
                &lt;div class=&quot;data-display&quot;&gt;
                    ToolCall严格格式保障，降低企业对接成本
                &lt;/div&gt;
            &lt;/div&gt;
            &lt;h2 style=&quot;margin-top: 30px;&quot;&gt;实际场景验证&lt;/h2&gt;
            &lt;ul&gt;
                &lt;li&gt;&lt;strong style=&quot;color: #00d4ff;&quot;&gt;前端开发&lt;/strong&gt;：视觉化代码生成效率提升5倍&lt;/li&gt;
                &lt;li&gt;&lt;strong style=&quot;color: #ff006e;&quot;&gt;数据分析&lt;/strong&gt;：传统8小时任务缩短至15分钟&lt;/li&gt;
            &lt;/ul&gt;
        &lt;/div&gt;

        &lt;!-- 第五张幻灯片：核心价值与影响 --&gt;
        &lt;div class=&quot;slide&quot;&gt;
            &lt;h1&gt;核心价值与影响&lt;/h1&gt;
            &lt;h2&gt;商业模式创新&lt;/h2&gt;
            &lt;ul&gt;
                &lt;li&gt;&lt;strong style=&quot;color: #ff006e;&quot;&gt;开源+商业API&lt;/strong&gt; 双轨模式&lt;/li&gt;
                &lt;li&gt;推动AGI研究进程，构建可持续商业模式&lt;/li&gt;
                &lt;li&gt;Agent能力标准化为生产力工具&lt;/li&gt;
            &lt;/ul&gt;
            &lt;h2 style=&quot;margin-top: 30px;&quot;&gt;行业趋势预示&lt;/h2&gt;
            &lt;ul&gt;
                &lt;li&gt;AI开发进入&lt;strong style=&quot;color: #00ff9f;&quot;&gt;&quot;人机协同&quot;&lt;/strong&gt;新阶段&lt;/li&gt;
                &lt;li&gt;从实验室技术到产业化应用的关键转折&lt;/li&gt;
                &lt;li&gt;重新定义软件开发和数据分析流程&lt;/li&gt;
            &lt;/ul&gt;
        &lt;/div&gt;

        &lt;!-- 第六张幻灯片：总结 --&gt;
        &lt;div class=&quot;slide&quot;&gt;
            &lt;h1&gt;未来展望&lt;/h1&gt;
            &lt;h2 style=&quot;color: #ff006e;&quot;&gt;Kimi K2 = AGI时代的基础设施&lt;/h2&gt;
            &lt;div style=&quot;margin: 30px 0; padding: 20px; border: 2px solid #00ff9f; border-radius: 10px; background: rgba(0, 255, 159, 0.1);&quot;&gt;
                &lt;p style=&quot;font-size: 1.3rem; text-align: center; color: #ffffff;&quot;&gt;
                    &quot;万亿参数 × MoE架构 × 开源生态 = 产业智能化新纪元&quot;
                &lt;/p&gt;
            &lt;/div&gt;
            &lt;div style=&quot;text-align: center; margin-top: 40px;&quot;&gt;
                &lt;p style=&quot;font-size: 1.8rem; color: #ff006e; text-shadow: 0 0 10px #ff006e;&quot;&gt;
                    THANK YOU
                &lt;/p&gt;
                &lt;p style=&quot;font-size: 1rem; margin-top: 15px; color: #00d4ff;&quot;&gt;
                    开启人机协同新时代
                &lt;/p&gt;
            &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;

    &lt;div class=&quot;navigation&quot;&gt;
        &lt;button class=&quot;nav-btn&quot; id=&quot;prev-btn&quot; onclick=&quot;previousSlide()&quot;&gt;上一页&lt;/button&gt;
        &lt;button class=&quot;nav-btn&quot; id=&quot;next-btn&quot; onclick=&quot;nextSlide()&quot;&gt;下一页&lt;/button&gt;
    &lt;/div&gt;

    &lt;script&gt;
        // 矩阵雨效果
        const canvas = document.getElementById(&#x27;matrix&#x27;);
        const ctx = canvas.getContext(&#x27;2d&#x27;);

        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;

        const matrix = &quot;ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789@#$%^&amp;*()*&amp;^%+-/~{[|`]}&quot;;
        const matrixArray = matrix.split(&quot;&quot;);

        const fontSize = 10;
        const columns = canvas.width / fontSize;

        const drops = [];
        for(let x = 0; x &lt; columns; x++) {
            drops[x] = 1;
        }

        function drawMatrix() {
            ctx.fillStyle = &#x27;rgba(0, 0, 0, 0.04)&#x27;;
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            ctx.fillStyle = &#x27;#00ff9f&#x27;;
            ctx.font = fontSize + &#x27;px monospace&#x27;;

            for(let i = 0; i &lt; drops.length; i++) {
                const text = matrixArray[Math.floor(Math.random() * matrixArray.length)];
                ctx.fillText(text, i * fontSize, drops[i] * fontSize);

                if(drops[i] * fontSize &gt; canvas.height &amp;&amp; Math.random() &gt; 0.975) {
                    drops[i] = 0;
                }
                drops[i]++;
            }
        }

        setInterval(drawMatrix, 35);

        // 幻灯片控制
        let currentSlide = 0;
        const slides = document.querySelectorAll(&#x27;.slide&#x27;);
        const totalSlides = slides.length;

        document.getElementById(&#x27;total-slides&#x27;).textContent = totalSlides;

        function showSlide(n) {
            slides[currentSlide].classList.remove(&#x27;active&#x27;);
            currentSlide = (n + totalSlides) % totalSlides;
            slides[currentSlide].classList.add(&#x27;active&#x27;);
            
            document.getElementById(&#x27;current-slide&#x27;).textContent = currentSlide + 1;
            
            // 更新导航按钮状态
            document.getElementById(&#x27;prev-btn&#x27;).disabled = currentSlide === 0;
            document.getElementById(&#x27;next-btn&#x27;).disabled = currentSlide === totalSlides - 1;
        }

        function nextSlide() {
            if (currentSlide &lt; totalSlides - 1) {
                showSlide(currentSlide + 1);
            }
        }

        function previousSlide() {
            if (currentSlide &gt; 0) {
                showSlide(currentSlide - 1);
            }
        }

        // 键盘控制
        document.addEventListener(&#x27;keydown&#x27;, function(e) {
            if (e.key === &#x27;ArrowRight&#x27; || e.key === &#x27; &#x27;) {
                nextSlide();
            } else if (e.key === &#x27;ArrowLeft&#x27;) {
                previousSlide();
            } else if (e.key === &#x27;Home&#x27;) {
                showSlide(0);
            } else if (e.key === &#x27;End&#x27;) {
                showSlide(totalSlides - 1);
            }
        });

        // 初始化
        showSlide(0);

        // 窗口调整
        window.addEventListener(&#x27;resize&#x27;, function() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        });
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
```

# 五、RooCode 接入 Kimi K2 实战

## 一、插件安装

启动 VS Code，在左侧边栏点击扩展图标，或直接按下快捷键（Windows 用户：Ctrl + Shift + X；Mac 用户：Cmd + Shift + X）。进入扩展市场后，检索“ROO CODE”并点击安装。

![](img/fd5c058de2a580b6818d4f52140c2d82.png)

安装完毕后，启动 Roo Code 扩展，进入“提供商”选项卡，开始对接 OpenAI 兼容接口：

1）供应商类型：选择“OpenAI Compatible”；
2）网关地址：填写 https://api.moonshot.cn/v1；
3）接口凭证：输入之前创建好的 Kimi API Key；
4）模型 ID：指定为 kimi-k2-0711-preview；
5）多模态选项：取消勾选“图像支持”；
6）定价参数：输入端价格设为 4，输出端价格设为 16；
7）温度设置：开启手动采样，设为 0.6；
8）浏览器工具：关闭浏览器启用选项。

全部填好之后，记得点下保存按钮。界面效果可参考下方配图。

![](img/a7acee2fbbcaf94047c19f6fe144ebe7.png)
![](img/65a7a4aaa48ffb97333e089625b018f9.png)
![](img/dc2dfa08b3e1040693f29b9ca8747706.png)

配置保存后，移步左下角，打开模式切换面板，即可为 Roo Code 指定不同人设：

- 架构师：上手之前负责规划与架构设计；
- 代码：负责编写、修改与重构代码；
- 询问：用来获取回答与解析；
- Debug：专注调试、诊断与定位 Bug；
- 编排器：负责多模式任务协调。

![](img/ed8b257dcc5fa94044d87089a35b421d.png)

接下来，打开设置页面，打开操作权限开关。

![](img/925662f42c539b22ab99249c28c1d799.png)

更多说明，请查阅 Roo Code 官方手册：https://docs.roocode.com/

## 二、实战演练

沿用之前用于生成三角相关函数的那条提示语。可以看到，模型会先把任务拆开分析，随后生成待办清单。

![](img/57c1ad46dfeb3ddbd9387cc4372715e7.png)

# 六、Cline 接入 Kimi K2 全流程

## 一、插件安装

启动 VS Code，进入扩展商店，检索“cline”并完成安装。

![](img/675f5813e37f1dd603a9126a4f37f8df.png)

装好以后，启动 Cline，开始设置 Anthropic 接口。必须确认提供商选准，否则会导致调用失败：

1）API Provider：选择 Anthropic；
2）Anthropic API Key：填写刚才新建的 API Key；
3）自定义基础 URL：勾选启用，地址为 https://api.moonshot.cn/anthropic；
4）模型项：选择 claude-opus-4-20250514；
5）浏览器项：禁用浏览器工具使用；
6）点击“Done”完成配置。

![](img/85854f972759fa37f9730c8ba34c8284.png)
![](img/9083f5de287bb6fdacd420cfa7af3cdc.png)

接下来，设置自动批准权限清单，具体包括：

- 查看项目文件：允许在当前项目目录读取文件，无需逐一询问；
- 访问全部文件：可获取项目目录之外的系统文件与配置文件；
- 修改项目文件：允许在未确认时修改当前项目目录下的文件；
- 修改全部文件：可修改项目目录之外的文件；
- 运行安全终端命令：可执行模型认为无害的终端命令；
- 运行全部命令：可不加提示执行任意终端命令；
- 启用浏览器：允许启用浏览器抓取网页内容；
- 启用 MCP 服务器：允许连接并使用 MCP 服务器扩展功能；
- 自动操作上限：在需要你输入前，可连续自动执行的操作次数。

![](img/6992ae25bdb6587f410ea9e2518222fb.png)

## 二、Cline 使用指南

```
让cline帮我生成一个使用指南
```
![](img/9945b73e58fedd3d1e0c2d0f108bfe24.png)

下面是 Cline 自动生成的操作指南：

```
**
## 什么是 Cline****？

Clin****e 是一个 AI 编程****助手，集成在 VS** C**ode 中，可以帮助您**：
**- 编辑和创建项目**文件**
- 运行终端命令
- 搜**索和**分析代码
- 调试**和修**复问题
- 自动化重复****性任务
- 集成外部工具
****
## 快速开始

#**## **1. 安装准备

**必需工**具：****
- **VS** Co**de** - 下载地址：ht**tps**://code.****visuals****tudio.co**m/**
- **项目文**件夹**** - 在 D**oc**uments 文**件夹**中创建 `Cli**ne**` 文件夹来组织****项目
- **C**li**ne VS Co**de** 扩展** - ****在 VS Code 扩展**市场**中搜索 &quot;Cline&quot; 并**安装**

**开发工具（推荐）：******
- **macO****S**: Ho****mebrew、Node.****js、Git
- **Wi****ndows**: Gi**t、**Node.js

##**# **2. 基本工作流程**

**#### Plan **&amp; **Act 模式

C****line 采用独特的双****模式系统：

**Pla****n 模式（规划模式）：******
- 分析整个代****码库以理解上下文
- 不会****修改任何文件
- ****专注于理解需求和创建策略****
- 在实施前识别潜在问题****

**Act 模式（****执行模式）：**
- ****执行所有构建功能
- ****可以修改代码库****
- 保持规划阶段的上****下文记忆
- 根据制定**的策略执**行

#### 标准**工作**流程

1. **开****始 Plan 模式**** -** 分享需求，让 **Cl**ine 分析相关**文件**
2. **制定****计划** - 与 Cl**in**e 讨论并确定最佳方**法
**3. **切换到 **Ac**t 模式** -**** 实施制定的计划
4****. **迭代改进****** - 根据需要重**复 **Plan-Act **循环**

## 核心功能**

**### 文件操作****
- **创建文件****：`**write**_t**o_fil****e` - 创建****新文件或覆盖现有文件****
- **读取文件******：`read_fi****le` - 查看文****件内容
- ****编**辑文件**：`replace**_i**n_file` **- **对现有文件进行精****确修改
- ******搜索文件**：`sear****ch_files****` - 使用正则表****达式搜索文件内容
**- **列出文件**：`list_files` - 查看目录内容

### 终端操作
- **执行命令**：`execute_command` - 运行 CLI 命令
- **代码定义**：`list_code_definition_names` - 列出代码中的定义

### MCP 工具集成
- **使用 MCP 工具**：`use_mcp_tool` - 使用 MCP 服务器提供的工具
- **访问 MCP 资源**：`access_mcp_resource` - 访问 MCP 服务器资源
- **自定义工具**：可以创建自定义 MCP 工具供 Cline 使用

## 高级功能

### 1. 上下文管理

使用 `@` 符号添加上下文：
- `@file:path/to/file` - 引用特定文件
- `@folder:path/to/folder` - 引用整个文件夹
- `@url:https://example.com` - 引用网页内容

### 2. 提示工程技巧

#### 基础提示原则
- **提供清晰上下文**：解释目标和代码库的相关部分
- **分解复杂性**：将大任务分解为小步骤
- **提出具体问题**：引导 Cline 朝期望结果前进
- **验证和完善**：审查 Cline 的建议并提供反馈

#### 高级提示技巧

**记忆和信心检查：**
```
“如果你完全理解了我的提示，在使用任何工具前用 'YARRR!' 回应”
“在每次工具使用前后，给我信心评分（0-10）”

```

**代码质量提示：**
```
“不要偷懒，不要省略代码”
“确保代码完整”
“遵循自定义指令”

```

**分析和规划：**
```
“在编写代码前：

1. 彻底分析所有代码文件

2. 获取完整上下文

3. 编写 .MD 实施计划

4. 然后实施代码”

```

### 3. 文件忽略配置

创建 `.clineignore` 文件来排除不需要 Cline 处理的文件：

```
```bash
# 依赖文件
node_modules/
**/node_modules/

# 构建输出
/build/
/dist/
/.next/

# 环境变量
.env
.env.local

# 大数据文件
*.csv
*.xlsx
```

```

## 常见任务示例

### 1. 创建新组件
```
“创建一个名为 Header 的 React 组件，包含导航菜单和用户头像”

```

### 2. 修复 Bug
```
“修复 src/utils/format.ts 中的错误，错误信息是：[错误信息]”

```

### 3. 重构代码
```
“将 Button 组件重构为使用 TypeScript，并添加适当的类型定义”

```

### 4. 运行命令
```
“运行 npm install 安装 axios 依赖”

```

### 5. 代码分析
```
“分析 src/components 目录下的所有组件，并生成文档”

```

## 最佳实践

### 1. 项目组织
- 保持项目结构清晰
- 使用有意义的文件和文件夹名称
- 定期更新文档

### 2. 开发流程
- **总是从 Plan 模式开始** 新功能开发
- **在复杂问题上** 使用 Plan-Act 循环
- **定期保存进度** 使用检查点功能

### 3. 提示优化
- **具体明确**：避免模糊的指令
- **提供示例**：当可能时展示期望的结果
- **逐步验证**：每步完成后验证结果

### 4. 错误处理
- **详细描述错误**：包括错误信息和相关代码
- **提供上下文**：分享相关的文件和配置
- **逐步调试**：将复杂问题分解为小部分

## 快捷方式和命令

### 常用命令
- **/new** - 开始新任务
- **/help** - 获取帮助
- **/plan** - 切换到 Plan 模式
- **/act** - 切换到 Act 模式

### 键盘快捷键
- **Ctrl+Shift+P** - 打开命令面板
- **@** - 触发文件/文件夹引用
- **/** - 触发斜杠命令

## 故障排除

### 常见问题解决

**终端问题：**
- 检查终端配置
- 确保必要的环境变量已设置
- 验证命令路径是否正确

**文件访问问题：**
- 检查文件权限
- 确认文件路径正确
- 查看 .clineignore 配置

**性能优化：**
- 使用 .clineignore 排除大文件
- 限制搜索范围
- 定期清理不必要的文件

## 获取帮助

- **Discord 社区**：加入 https://discord.gg/cline
- **官方文档**：访问 https://docs.cline.bot
- **问题反馈**：使用 /reportbug 命令

## 进阶学习

### MCP 服务器开发
- 学习创建自定义 MCP 服务器
- 集成外部 API 和工具
- 扩展 Cline 的功能

### 模型配置
- 配置不同的 AI 模型提供商
- 本地模型部署（Ollama、LM Studio）
- 云服务商集成（AWS Bedrock、GCP Vertex）

### 企业级应用
- 自定义指令配置
- 安全策略设置
- 团队协作工作流

---

## 快速参考卡片

| 任务类型 | 推荐模式 | 示例提示 |
|---------|----------|----------|
| 新功能开发 | Plan → Act | &quot;创建一个用户认证系统，包含登录和注册功能&quot; |
| Bug 修复 | Plan → Act | &quot;修复登录页面的样式问题&quot; |
| 代码重构 | Plan → Act | &quot;将 JavaScript 代码转换为 TypeScript&quot; |
| 简单修改 | Act 模式 | &quot;更新页脚版权年份为 2025&quot; |
| 代码审查 | Plan 模式 | &quot;审查这段代码的安全性&quot; |

---

*本指南基于 Cline 官方文档整理，更多详细信息请访问：https://docs.cline.bot*

```

使用与 Claude Code 相同的提示语，实际效果却不如 Claude Code 理想。

![](img/c480ed22787159dc505f3638fe50b27b.png)
![](img/dd5df9f91395d5a0c0bb37323af14382.png)

Cline 官方文档：https://docs.cline.bot/

综合使用感受来看，Kimi K2 的表现尚可。在 Claude Code 环境下，它的效果优于 RooCode 与 Cline；不过近期使用人数激增，调用速度也有所下降。

# 结语

很多时候，智能体的构建并非要等到某个完美模型出现，才起步。真正的路径是直接动手实践，打造一个解决实际问题的智能体。只有在真实业务环境中运行、追求最终效果的过程中，才会清晰地显露模型与框架的精准需求。

在开发 Agent 之前，面对琳琅满目的 AI 模型，很难凭空判定哪个最合适，也无法预先知道该往哪个方向改进。

是强化结构化输出，让工具调用更稳定？提升某个专业领域的知识迁移效率？还是降低推理延迟，为了响应更快？这些问题的答案，都需要在智能体研发、调试与效果验证的实践中，被具体的业务指标这把“尺子”量出来。