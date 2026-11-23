# 10 分钟手机部署 Qwen 模型 ！！

> 来源：[https://drwnsc5veu.feishu.cn/docx/OVmFdnK47oEXEuxtcP3csuLunwB](https://drwnsc5veu.feishu.cn/docx/OVmFdnK47oEXEuxtcP3csuLunwB)

随着 Qwen 系列模型的成熟发展与微型化趋势，没有专业技术背景的朋友，也可以在手机上部署自己的专属模型。

手机上部署成功之后，在没有网络的情况下，依然可以正常使用，解决了网络不稳定带来的不便，所有的推理服务，都在本地完成，会提升我们的创作效率。

本文将详细阐述如何在手机上完成一个轻量级 Qwen 模型的本地部署与实测。

# 一、部署模型

## 一）前置准备

PocketPal AI 是专为 iOS 和 Android 系统设计的开源 AI 助手，模型下载完成之后，无需连接互联网，就可以在手机上直接运行多种 AI 模型。

iOS 系统用户，打开 App Store，搜索 PocketPal AI，找到应用后点击下载并安装。

Android 用户，可以在 Google Play 商店中搜索 PocketPal AI 进行安装，如果无法访问 Google Play，可以在 GitHub 上下载最新的 Release 版本。

开源地址：https://github.com/a-ghorbani/pocketpal-ai/releases

下载 APK 文件后，需要在手机设置中授权“允许来自此来源的应用安装”，完成安装。

![](img/2b57db79a818029f93fe2346d4720f94.png)

## 二、下载并以及加载 AI 模型

以 8G 运行内存的 Android 手机为例。

### 1、语言设置

安装后，界面默认为英文，软件支持设置中文语言。

点击左上角的菜单，进入 Settings，找到语言 Language 选项，将其切换为中文(ZH)。

### 2、下载模型

PocketPal AI 本身只是一个容器，核心功能需要下载 AI 模型后才能使用。首次使用时，需要连接网下载模型。软件默认提供了一些开源模型。

![](img/c4134b9e7d4a7aa84c2f0ff5ddffd2aa.png)

如果没有自己需要的模型，点击页面右下角的 + 按钮，可以加载其他模型。

![](img/f6940871d308e93c6e627f8618340e57.png)

主要有两种方式：添加本地模型和从 Hugging Face 上添加模型。

添加本地模型，需要提前将 .gguf格式文件保存到手机存储中，点击添加本地模型按钮，手机会弹出文件管理器，找到你存放.gguf文件的位置，选择并导入到 PocketPal AI 。适合在线下载困难、网络不稳定，或已经拥有模型文件的情况。

从 Hugging Face 上添加模型，需要正确上网，访问 Hugging Face 模型库，在模型列表中选择自己需要的模型。

我们选择从 Hugging Face 上下载模型，在模型列表页面，在搜索框中输入模型名称查找指定的模型，也可以将筛选条件设置为 Qwen，快速筛选出 Qwen 相关的模型。

![](img/16e0a9b3c4e32377c48084b3343a2739.png)

在列表中，会看到很多模型，模型名称中的 0.5B、4B 代表参数数量（十亿），数字越大能力通常越强，但对手机性能要求越高。根据手机的内存大小选择模型，选择自己要下载的模型，建议从 Qwen3-0.6B 开始尝试。

点击模型名称之后，就能看到这个模型的详情。

![](img/424656059d89926809267d1a9b63ead6.png)

点击下载按钮，就开始下载模型文件了，下载完成之后，就可以离线使用了。

### 3、加载模型

无论通过哪种方式添加模型，添加成功之后，模型都会出现在模型列表中，最关键的一步是点击模型卡片中的加载按钮，将我们下载的 AI 模型从手机的存储空间读入到运行内存中，为后续的模型计算做准备。

![](img/b7e6f42321f5563785e20250affcf405.png)

首次加载较大的模型可能需要几分钟，请耐心等待进度完成。加载成功后，该模型就会被设置为当前正在使用的模型。

如果加载失败，可以查看模型文件是否下载完整、手机运行内存是否不足等。尝试重新下载模型、关闭后台其他应用释放内存，或更新 PocketPal AI 到最新版本。

点击模型中的配置按钮，可以根据自身需求，定制和微调 AI 模型在生成文本时的行为规则，比如它的角色设定、对话的开始与结束方式，以及何时停止生成。

![](img/c377e2afef01e6af23baae79ae3a71ec.png)

完成以上步骤后，你就可以在聊天界面中输入问题，开始跟 AI 助手离线对话了。

### 4、使用模型

我们在对话窗口，跟 AI 助手对话交流来测试一下模型效果。

![](img/bf0976bb23efe3a65e0fe5e57ac5940f.png)

如果安装了多个模型，在对话过程中，可以在模型设置里面切换不同模型。

![](img/80d116e2e70d92bc4999b1d9e7ceb3b6.png)

# 二、案例测评

## 一）编程能力

测试模型对基本 HTML 标签和 CSS 布局的掌握能力。

```
请帮我完成一个北京三日游规划网页，要求现代简约风格结合中国风元素，可以自适应手机
```

下面是生成的源码。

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

这个是运行之后在手机端的效果图。

![](img/49137e6786f14f01a4920ce01b6ee5cf.png)

从效果上看，配色和装饰元素有些创意，响应式设计完成的不错，在 PC 和手机上都能比较好的展示效果。

## 二）数学推理能力测试

用一道很经典的鸡兔同笼问题，来考察一下模型对自然语言的理解，能否进行一步步严谨的推理。

```
鸡兔同笼，头共10个，脚共28只，问鸡和兔各几只？
```

![](img/4d6d275372675b7f92d0269c7c942ef1.png)

思考过程中提到的思路是正确的，计算结果也是正确的。

## 三）写作能力测试

测试 AI 模型的语言组织能力、和创造力。

```
给定一个开头：“那天雨下得很大，他推门进来，浑身湿透……”，请继续写一个200字的故事。
```

![](img/71058708da2a64a4125ca2c13a3f6649.png)

模型能够理解指令，并根据上文进行短句续写，具备基本的语法通顺度和词汇组织能力，情感共鸣和创造性叙事能力上还需要进一步提升。

# 结尾：

通常情况下，为了在手机有限的硬件资源上流畅运行 AI 模型，部署在手机上的 AI 模型参数规模会小一些。

目前，在手机上运行 AI 模型，可以考虑采用本地模型 + 云端大模型协同的策略。

对实时性、隐私性要求高的简单任务，在手机端本地处理处理，复杂任务可以考虑调用云端更强大的模型完成。

对于非常复杂或需要深度推理的任务，最好部署更大参数的模型。