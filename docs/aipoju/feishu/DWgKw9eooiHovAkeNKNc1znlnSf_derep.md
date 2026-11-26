# 零基础！10 分钟在手机上跑通 Qwen 模型

Qwen 模型家族正朝着小型化、轻量化方向演进，这意味着即便没有编程基础的普通用户，也能把专属模型装进手机。部署完成后，脱网环境下也能正常聊天，所有计算都在本机完成，不再受信号波动干扰，创作体验更顺畅。下面就来看看如何在手机端本地安装并实测一个轻量版 Qwen 模型。

# 一、手机端模型部署

## 一）安装前准备
PocketPal AI 是一款面向 iOS 与 Android 的开源人工智能助手，模型获取完毕后即可脱机运行多种模型。

苹果用户：打开 App Store，搜索 "PocketPal AI"，定位到应用后直接下载安装。
安卓用户：前往 Google Play 商店检索并安装；若无法打开 Google Play，可从 GitHub 获取最新发布包。
安装包地址：https://github.com/a-ghorbani/pocketpal-ai/releases
APK 下载完毕后，进入手机系统设置，打开“允许安装未知来源应用”的权限，随后完成安装。

![](img/2b57db79a818029f93fe2346d4720f94.png)

## 二、获取并运行 AI 模型
以一台运行内存 8GB 的安卓设备为例。

### 1、界面语言切换
安装好后默认显示英文。点击左上角菜单键，进入 Settings，找到 Language，改为中文(ZH)。

### 2、模型下载
PocketPal AI 更像一个空壳，必须先把模型文件放进去才能真正发挥作用。初次运行需要联网获取模型，程序内预置了一些开源模型。

![](img/c4134b9e7d4a7aa84c2f0ff5ddffd2aa.png)

若列表里找不到心仪模型，点击右下角的 "+" 图标，即可追加其他模型。

![](img/f6940871d308e93c6e627f8618340e57.png)

总共有两条路径：本地导入模型，或者从 Hugging Face 远程添加。
- 本地导入：需要提前把 .gguf 结尾的文件放进手机存储，点击“添加本地模型”，系统会弹出文件管理器，定位到存放路径并导入。适合网络不佳、离线环境，或者已经拥有模型文件的用户。
- Hugging Face 添加：需要能正常访问外网，在模型仓库中挑选想要的模型。

我们以 Hugging Face 下载为例。进入模型列表页面，在搜索框输入关键词查找，也可以把筛选项设为 Qwen，快速定位相关模型。

![](img/16e0a9b3c4e32377c48084b3343a2739.png)

列表里会出现很多条目，名称中的 0.5B、4B 指的是参数规模（单位：十亿）。数字越大，模型能力通常越强，但对手机性能要求也更高。请根据设备内存自行选择，建议从 Qwen3-0.6B 开始尝试。

点击某个模型名称，可以查看其详细信息。

![](img/424656059d89926809267d1a9b63ead6.png)

点击下载按钮开始获取模型文件，下载完毕后即可脱机使用。

### 3、模型加载
无论用哪种方式加入，模型都会出现在列表里。最关键的一步是点击模型卡片里的“加载”按钮，把模型文件从存储空间读入运行内存，为后续推理计算做准备。

![](img/b7e6f42321f5563785e20250affcf405.png)

首次加载体积较大的模型可能需要几分钟，请耐心等待进度条走完。加载成功后，该模型会被设为当前使用模型。

若加载失败，可检查模型文件是否完整、手机运行内存是否充足。尝试重新下载、退出后台其它程序释放内存，或者把 PocketPal AI 升级到最新版本。

点击模型里的“配置”按钮，可以按个人需求定制模型生成文本时的行为规则，比如设定角色、对话开头与结尾格式，以及停止生成的时机。

![](img/c377e2afef01e6af23baae79ae3a71ec.png)

全部步骤完成后，就能在聊天页面输入问题，跟 AI 助手进行离线对话。

### 4、模型使用
打开对话窗口，跟 AI 助手交流，测试一下模型效果。

![](img/bf0976bb23efe3a65e0fe5e57ac5940f.png)

如果安装了多个模型，聊天过程中可以在模型设置里切换不同模型。

![](img/80d116e2e70d92bc4999b1d9e7ceb3b6.png)

# 二、实战案例评测

## 一）编程能力
验证模型对基础 HTML 标签与 CSS 布局的掌握程度。

```
请帮我完成一个北京三日游规划网页，要求现代简约风格结合中国风元素，可以自适应手机
```

下面是模型生成的源码。

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;北京三日游行程规划&lt;/title&gt;
    &lt;style&gt;
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: &#x27;PingFang SC&#x27;, &#x27;Microsoft YaHei&#x27;, sans-serif;
            background-color: #f8f8f8;
            color: #333;
            line-height: 1.6;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 15px;
        }
        
        header {
            background: linear-gradient(135deg, #d32f2f 0%, #8b0000 100%);
            color: #ffd700;
            padding: 2.5rem 0 1.5rem;
            text-align: center;
            margin-bottom: 2rem;
            position: relative;
            overflow: hidden;
        }
        
        header::before {
            content: &quot;&quot;;
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 12px;
            background: #ffd700;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }
        
        h1 {
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            position: relative;
            z-index: 2;
        }
        
        .subtitle {
            font-size: 1.2rem;
            opacity: 0.9;
            margin-top: 0.5rem;
        }
        
        .cloud-bg {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            opacity: 0.1;
            background-image: url(&#x27;data:image/svg+xml;utf8,&lt;svg xmlns=&quot;http://www.w3.org/2000/svg&quot; viewBox=&quot;0 0 100 100&quot;&gt;&lt;path d=&quot;M20,30 Q30,20 40,30 T60,30 Q70,20 80,30 T100,30 L100,100 L0,100 L0,30 Q10,20 20,30&quot; fill=&quot;%23ffd700&quot;/&gt;&lt;/svg&gt;&#x27;);
            background-size: 120px;
        }
        
        .content-card {
            background: white;
            border-radius: 8px;
            margin-bottom: 2rem;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0,0,0,0.08);
            border: 1px solid #e8e8e8;
            position: relative;
        }
        
        /* 窗格装饰 */
        .window-pattern {
            position: absolute;
            top: 0;
            right: 0;
            width: 80px;
            height: 80px;
            background-image: url(&#x27;data:image/svg+xml;utf8,&lt;svg xmlns=&quot;http://www.w3.org/2000/svg&quot; viewBox=&quot;0 0 100 100&quot;&gt;&lt;rect x=&quot;10&quot; y=&quot;10&quot; width=&quot;80&quot; height=&quot;80&quot; fill=&quot;none&quot; stroke=&quot;%23d32f2f&quot; stroke-width=&quot;2&quot;/&gt;&lt;line x1=&quot;10&quot; y1=&quot;30&quot; x2=&quot;90&quot; y2=&quot;30&quot; stroke=&quot;%23d32f2f&quot; stroke-width=&quot;1&quot;/&gt;&lt;line x1=&quot;10&quot; y1=&quot;50&quot; x2=&quot;90&quot; y2=&quot;50&quot; stroke=&quot;%23d32f2f&quot; stroke-width=&quot;1&quot;/&gt;&lt;line x1=&quot;10&quot; y1=&quot;70&quot; x2=&quot;90&quot; y2=&quot;70&quot; stroke=&quot;%23d32f2f&quot; stroke-width=&quot;1&quot;/&gt;&lt;line x1=&quot;30&quot; y1=&quot;10&quot; x2=&quot;30&quot; y2=&quot;90&quot; stroke=&quot;%23d32f2f&quot; stroke-width=&quot;1&quot;/&gt;&lt;line x1=&quot;50&quot; y1=&quot;10&quot; x2=&quot;50&quot; y2=&quot;90&quot; stroke=&quot;%23d32f2f&quot; stroke-width=&quot;1&quot;/&gt;&lt;line x1=&quot;70&quot; y1=&quot;10&quot; x2=&quot;70&quot; y2=&quot;90&quot; stroke=&quot;%23d32f2f&quot; stroke-width=&quot;1&quot;/&gt;&lt;/svg&gt;&#x27;);
            opacity: 0.15;
            z-index: 1;
        }
        
        .card-header {
            background: #d32f2f;
            color: #ffd700;
            padding: 1.2rem 1.5rem;
            font-size: 1.4rem;
            position: relative;
            z-index: 2;
        }
        
        .card-content {
            padding: 1.5rem;
            position: relative;
            z-index: 2;
        }
        
        .schedule-item {
            padding: 1.2rem 0;
            border-bottom: 1px dashed #e0e0e0;
            display: flex;
        }
        
        .schedule-item:last-child {
            border-bottom: none;
        }
        
        .time {
            font-weight: bold;
            min-width: 80px;
            color: #d32f2f;
            display: flex;
            align-items: center;
        }
        
        .time::before {
            content: &quot;⏱&quot;;
            margin-right: 8px;
            font-size: 1.2rem;
        }
        
        .activity {
            flex: 1;
        }
        
        .activity strong {
            color: #1976d2;
            display: block;
            margin-bottom: 5px;
        }
        
        footer {
            text-align: center;
            padding: 2rem 0;
            margin-top: 3rem;
            color: #666;
            font-size: 0.9rem;
            border-top: 1px solid #e0e0e0;
            background: #f0f0f0;
        }
        
        @media (max-width: 768px) {
            h1 {
                font-size: 2rem;
            }
            
            .subtitle {
                font-size: 1rem;
            }
            
            .card-header {
                font-size: 1.2rem;
                padding: 1rem;
            }
            
            .schedule-item {
                padding: 1rem 0;
                flex-direction: column;
            }
            
            .time {
                margin-bottom: 0.5rem;
                font-size: 1.1rem;
            }
            
            .window-pattern {
                width: 60px;
                height: 60px;
            }
        }
        
        @media (max-width: 480px) {
            header {
                padding: 2rem 0 1.2rem;
            }
            
            h1 {
                font-size: 1.8rem;
            }
            
            .card-content {
                padding: 1.2rem;
            }
            
            .tips-card {
                padding: 1.5rem;
            }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;header&gt;
        &lt;div class=&quot;cloud-bg&quot;&gt;&lt;/div&gt;
        &lt;div class=&quot;container&quot;&gt;
            &lt;h1&gt;北京三日游行程规划&lt;/h1&gt;
            &lt;p class=&quot;subtitle&quot;&gt;古都新韵 · 传统与现代的完美交融&lt;/p&gt;
        &lt;/div&gt;
    &lt;/header&gt;
    
    &lt;div class=&quot;container&quot;&gt;
        &lt;section class=&quot;content-card&quot;&gt;
            &lt;div class=&quot;window-pattern&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;card-header&quot;&gt;行程简介&lt;/div&gt;
            &lt;div class=&quot;card-content&quot;&gt;
                &lt;p&gt;这份三日游行程将带您领略北京的历史文化精华和现代都市魅力，合理安排时间，让您在有限的时间内体验最地道的北京。&lt;/p&gt;
            &lt;/div&gt;
        &lt;/section&gt;
        
        &lt;section class=&quot;content-card&quot;&gt;
            &lt;div class=&quot;window-pattern&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;card-header&quot;&gt;第一天：皇家园林与胡同文化&lt;/div&gt;
            &lt;div class=&quot;card-content&quot;&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;上午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;天安门广场 → 故宫博物院&lt;/strong&gt;
                        &lt;p&gt;参观世界上最大的城市广场，然后进入故宫，探索明清两代的皇家宫殿。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;中午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;王府井大街午餐&lt;/strong&gt;
                        &lt;p&gt;品尝北京烤鸭和其他地道京菜。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;下午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;什刹海 → 南锣鼓巷&lt;/strong&gt;
                        &lt;p&gt;游览什刹海风景区，体验老北京胡同文化，逛南锣鼓巷的特色小店。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;晚上&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;老舍茶馆&lt;/strong&gt;
                        &lt;p&gt;欣赏京剧、杂技等传统表演，体验京味儿文化。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
            &lt;/div&gt;
        &lt;/section&gt;
        
        &lt;section class=&quot;content-card&quot;&gt;
            &lt;div class=&quot;window-pattern&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;card-header&quot;&gt;第二天：长城与奥运场馆&lt;/div&gt;
            &lt;div class=&quot;card-content&quot;&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;上午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;八达岭长城&lt;/strong&gt;
                        &lt;p&gt;前往世界文化遗产八达岭长城，体验&quot;不到长城非好汉&quot;的豪情。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;中午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;长城脚下农家菜&lt;/strong&gt;
                        &lt;p&gt;品尝当地农家特色菜肴。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;下午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;奥林匹克公园&lt;/strong&gt;
                        &lt;p&gt;参观鸟巢、水立方等2008年奥运会标志性建筑。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;晚上&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;三里屯太古里&lt;/strong&gt;
                        &lt;p&gt;体验北京时尚夜生活，购物、餐饮、娱乐一站式体验。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
            &lt;/div&gt;
        &lt;/section&gt;
        
        &lt;section class=&quot;content-card&quot;&gt;
            &lt;div class=&quot;window-pattern&quot;&gt;&lt;/div&gt;
            &lt;div class=&quot;card-header&quot;&gt;第三天：皇家园林与文化遗址&lt;/div&gt;
            &lt;div class=&quot;card-content&quot;&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;上午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;颐和园&lt;/strong&gt;
                        &lt;p&gt;游览中国现存最完整的皇家园林，欣赏昆明湖和万寿山的美景。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;中午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;中关村午餐&lt;/strong&gt;
                        &lt;p&gt;在中国&quot;硅谷&quot;体验现代北京的快节奏生活。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;下午&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;圆明园 → 清华大学/北京大学&lt;/strong&gt;
                        &lt;p&gt;参观圆明园遗址，然后漫步中国顶尖学府校园（需提前预约）。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;div class=&quot;schedule-item&quot;&gt;
                    &lt;div class=&quot;time&quot;&gt;晚上&lt;/div&gt;
                    &lt;div class=&quot;activity&quot;&gt;
                        &lt;strong&gt;前门大街&lt;/strong&gt;
                        &lt;p&gt;逛老字号商业街，购买北京特产，结束愉快的三日游。&lt;/p&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
            &lt;/div&gt;
        &lt;/section&gt;
    &lt;/div&gt;
    
    &lt;footer&gt;
        &lt;div class=&quot;container&quot;&gt;
            &lt;p&gt;© 2025 北京三日游行程规划&lt;/p&gt;
        &lt;/div&gt;
    &lt;/footer&gt;
&lt;/body&gt;
&lt;/html&gt;

```

# 移动端智能模型实测：界面、逻辑与文案表现

先看看在移动设备上跑完后的界面截图。

![](img/49137e6786f14f01a4920ce01b6ee5cf.png)

界面色彩大胆，装饰设计颇有巧思，自适应布局做得扎实，无论电脑还是移动设备，呈现效果都很棒。

## 二）逻辑运算能力检验

拿经典算术题目来考，看模型是否真正读得懂人类语言，并能否按部就班地得出正确结论。

```
鸡兔同笼，头共10个，脚共28只，问鸡和兔各几只？
```

![](img/4d6d275372675b7f92d0269c7c942ef1.png)

模型给出的思路没问题，最终数字也算对了。

## 三）文字创作能力评估

查看模型怎样组织语言，以及创意程度如何。

```
给定一个开头：“那天雨下得很大，他推门进来，浑身湿透……”，请继续写一个200字的故事。
```

![](img/71058708da2a64a4125ca2c13a3f6649.png)

它能听懂用户指令，并依据前文接续撰写，句子通顺，词汇使用尚可；不过在情感触达与原创故事方面，还有提升空间。

# 部署建议

一般而言，受限于移动设备有限硬件条件，若想让程序顺畅运行，端侧部署的参数体量通常会设得更小。

眼下，将智能程序放到移动设备里跑，可以尝试“本地轻量版 + 远程强大版”协同工作的方案。

对于对响应速度和保密性要求较高的轻量任务，可直接在设备本地完成；较为复杂的任务，则可请求远程更高性能的程序来处理。

面对极其复杂或须要深度逻辑分析的任务，建议配置参数量更大的智能程序来执行。
