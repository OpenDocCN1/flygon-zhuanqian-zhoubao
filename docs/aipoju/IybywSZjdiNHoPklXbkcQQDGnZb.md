# Qwen Code 3 分钟快速写作 | 附 Skill 保姆级教程

> 来源：[https://my.feishu.cn/docx/OSZ1drRfPoODz0xM3iOcEzCln0g](https://my.feishu.cn/docx/OSZ1drRfPoODz0xM3iOcEzCln0g)

大家好，我是小林。

昨天阿里发布了 Qwen3-Coder-Next，采用前沿的混合专家（MoE）架构，拥有高达 80B 参数的底蕴。

每次推理仅灵活激活约 3B 核心参数，在释放强大代码生成与理解能力的同时，实现了惊人的效率提升。

这几天我用 Qwen Code 做了个辅助我写文章的工具，可以快速排版、梳理文章脉络。

Qwen Code 也封装了 Skill，效果挺不错。

阿里在模型上肉眼可见的在变强，话不多说，跟着小林来实操一下。

这篇文章我会通过多个案例，保姆级教程来跟大家分享，如何快速使用 Qwen Code 解决真实场景的问题。

# 一、环境配置

## 一）安装环境

在使用 Qwen Code 之前，我们要先安装对应的环境。安装环境需要使用使用 Node.js，并且版本是 20+。

在命令行输入 node -v，查看版本号。

![](img/2a7affbe76d91634eb1675ed11feaa6d.png)

如果没出现版本号，说明还没有安装 Node.js，需要先安装 Node.js。

访问：https://nodejs.org/zh-cn/download，选择对应的版本和电脑系统，下载软件包。

![](img/fe4b1f61874ecd9126af8fec170857dd.png)

Node.js 安装成功之后，可以开始安装Qwen Code，在命令行输入下面这行命令。

```
npm install -g @qwencode/cli
```

![](img/ace355868c8a11a60034f99969fdc91f.png)

## 二）命令行启动

在命令行输入 qwen，就可以启动 Qwen Code了。

![](img/3018f0314ec5fe6a3093a8eac2036d14.png)

第一次使用，会要求先登录，选择默认的 Qwen OAuth 方式就行，回车之后，会打开登录页面。

![](img/e6f7b31c11a3ec9440bdf908d14eef5a.png)

按照提示登录自己的账户。

![](img/ed22d86a4f2a423fd85abd30440fb92a.png)

登录成功之后，会看到下面的提示信息。

![](img/496b112e862cba6e95b0399cf9ebebd7.png)

## 三）图形界面启动

以 Visual Studio Code 为例，演示如何通过图形界面与 Qwen Code 进行交互。

### 1、下载 Visual Studio Code

访问官网：https://code.visualstudio.com/download

在页面中，根据自己的电脑系统，选择合适的软件，下载到自己的电脑，点击安装包，完成软件安装。

![](img/7d74cdc92988a6f0883bd21a993e061c.png)

### 2 、安装 Qwen Code 插件

点击 Visual Studio Code 左侧的 扩展 菜单，在输入框中输入 Qwen Code，安装第一个插件。

![](img/3e40174a98712ecb843c51e706b2a6e0.png)

安装完成之后，在 Visual Studio Code 的右上角会出现  Qwen Code 图标，点击这个图标，就打开了对话窗口，可以在对话框跟  Qwen Code 对话交流了。

![](img/72fa58428bf67dc6b649c60b99b6199e.png)

命令行和图形化界面都可以跟 Qwen Code 交互，大家根据自己的使用习惯，选择适合自己的方式就行。

# 二、小白也能看懂的 Skill 价值

Skill 是 Qwen Code 提供的工作流封装能力。

简单说，就是把我们重复做的事情（比如写文案→找配图→插入图片→排版）定义成一个流程，以后只要输入主题，AI 就自动按这个流程帮你完成。

传统 Prompt 方式，每次都要重新输入几百字的指令，Skill 只需定义一次，永久使用，还能调用外部工具。

我们每个人都有自己的行业经验，基于自己的经验，开发一个 Skill，将自己的经验沉淀下来，规范化成 Skill，方便自己和团队共享使用。

## **一）数据****资产**

我们每个人在工作中，都会慢慢积累一些只可意会的经验。

比如：

你知道文章开头放一个提问，比平铺直叙点击率高；

你知道科技类配图用蓝色调，美食类用暖色调会更吸引人；

你知道在哪个段落插入图表，读者最容易理解……

但这些宝贵的经验，往往只存在你的脑子里，或者零散地记在几个文档里。

想教给新人？光说就得半天，他还不一定能立刻学会。团队协作时，更是容易风格不一，质量起伏。

Skill 就像一个智能的经验打包盒。

它把你验证过的、最好的工作流程，从如何构思、到怎么写、再到怎么配图排版，全部固化成一整套清晰的指令。

你只需要创建一次，它就会一直记得。

从此以后，无论你自己用，还是分享给团队的新同事，只需要输入一个主题（比如写一篇产品发布文案），AI 就会自动调用你那套成熟的方法来执行。输出的内容，从一开始就符合你设定的高质量标准。

这意味着，你个人的最佳实践，能瞬间变成团队可复用的数字资产，新人上手更快，团队输出更稳，你的经验也得到了真正的传承和放大。

## **二）****释放创造力**

请你回想一下，过去准备一份报告或写一篇文章，时间到底花在了哪儿？是不是大量消耗在：反复搜索合适的图片、纠结排版格式、调整字体间距、手动转换数据格式……

这些工作重要吗？重要，但它们本质上是重复的、机械的、不产生新思想的体力活。

我们常常被这些琐事拖累，真正用于构思核心观点、打磨故事逻辑、寻找动人表达的创作时间所剩无几。

有了 Skill，局面就完全不同了。

你将那些重复性的标准动作都交给 AI 自动化处理。

比如，你只需告诉它：这里需要一张体现团队协作的插画，风格要现代简约，它就能调用工具自动生成并插入到位。排版、格式转换、基础信息搜集等，全都可以预设好。

当机器接手了 80%的体力活，你便能 100%地投入那 20%的脑力活。

你的精力得以聚焦于：

这个观点是否足够深刻？这个故事能否引发共鸣？整个表达是不是还有更巧妙的方式？你的角色，从一个忙于拼接素材的操作工，真正回归为一个掌控核心创意与策略的设计师。

创造力不再被琐事稀释，而是被完整地释放出来，用于打造真正打动人心的作品。

这就是 Skill 带来的根本性转变：

它不止是帮你做完事情，更是帮你做好那些唯有你能做、也最值得你做的事情。

## **三）方便持续****迭代**

Skill 最棒的一点，可以随时调整、持续优化智能工作流。

你的认知在进步，品牌在成长，读者的喜好也在变化，你的创作工具当然也应该跟上。

比如，随着使用，你可能会发现：

+   内容节奏上：配图从每 300 字一张调整为每 400 字一张，阅读体验更流畅，不会打断思路。

+   视觉风格上：图片风格从写实照片调整为扁平插画，更能凸显品牌的年轻和科技感。

+   结构模板上：发现提出问题-分析问题-解决方案的结构比传统的起承转合更适合你的产品文案，转化率更高。

那么，怎么迭代呢？非常简单。

你不需要重新写代码，也不需要从零开始训练 AI。

你只需要像一个编辑修改文稿一样，去调整 Skill 里的配置说明，那些用自然语言写下的规则和提示。

比如，找到关于配图频率的那句话，把 300 改成 400；找到描述风格的段落，把写实换成插画风格。

一旦保存修改，这个进化后的新标准就立刻生效了。

从此以后，所有通过这个 Skill 生成的新内容，都会自动遵循这套更新、更好的标准。

这就像是给你的整个内容生产线进行了一次无缝升级，所有未来产品都自动拥有了改进后的基因。

这种迭代能力，带来了真正的复利价值：

+   品牌一致性变得轻而易举：当品牌视觉升级时，你只需更新一次 Skill，后续所有文章的配图风格、色调都会自动对齐新规范。

+   A/B 测试可以规模化：你可以为同一个目的创建两个稍有不同的 Skill（比如 A 版本插图多，B 版本数据图表多），快速测试哪种更受读者欢迎，并将赢家的经验固化下来。

+   你的工作流永远保鲜：你不再需要忍受一个逐渐过时、低效的流程。你可以随时将最新的经验和洞察注入其中，让它和你一起成长。

Skill 不是一个让你一次性设定，然后就将就着用的工具。

它是一个活的、会成长的创意伙伴，确保你的方法论和产出质量，总能保持在最新的最佳状态。

接下来我会通过几个案例，来跟大家分享如何快速上手使用 Qwen Code + skill。

# 三、实践案例

## 一）财务助手

财务人员经常跟数字打交道，每次填报销单、写合同，会用到人民币金额大写，有时候会遇到将数字转成带逗号的专业格式。借助 Qwen Code， 快速开发一个本地就能用的工具，提升自己的工作效率。

我们可以在输入框里面，说清楚我们的要求，点击发送，Qwen Code 就开始快速的写代码，来实现我们的要求。不需要有额外操作，耐心等待 Qwen Code 完成编码。

![](img/f5635ebf0eb4aa6ff835b5ff3d28cc37.png)

```
请帮我写一个极简的网页工具，用于数字转财务格式。

1. 页面布局：

顶部一个大的输入框，提示请输入数字金额。

下方展示两个醒目的结果块：

标准财务式（带千分位逗号，保留 2 位小数）。

人民币大写（处理好壹贰叁肆、元角分整）。

2. 核心要求：

实时转换： 边输边出，不需要点提交按钮。

一键复制： 每个结果旁边有一个复制按钮。

代码形式： 所有代码（HTML/JS/CSS）封装在一个文件里。
```

在编码过程中，会提示我们要将代码写入到文件中，选择 Allow ，就可以自动将代码写入到文件中。

![](img/fcfd8b0cd96f503bf82de754653d14af.png)

编码完成之后，我们可以在浏览器中测试一下效果是否符合预期。

![](img/f63d09defb733783d2901330c9fc04b0.png)

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;数字转财务格式&lt;/title&gt;
    &lt;style&gt;
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;PingFang SC&quot;, &quot;Hiragino Sans GB&quot;, &quot;Microsoft YaHei&quot;, sans-serif;
            background: #f5f7fa;
            min-height: 100vh;
            padding: 40px 20px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .container {
            max-width: 600px;
            width: 100%;
        }

        .header {
            text-align: center;
            margin-bottom: 40px;
        }

        .header h1 {
            font-size: 32px;
            font-weight: 700;
            color: #2c3e50;
            margin-bottom: 8px;
        }

        .header p {
            font-size: 15px;
            color: #7f8c8d;
        }

        .input-section {
            background: #fff;
            border-radius: 16px;
            padding: 30px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15）;
            margin-bottom: 25px;
        }

        .input-label {
            font-size: 15px;
            font-weight: 600;
            color: #2c3e50;
            margin-bottom: 12px;
            display: block;
        }

        .input-wrapper {
            position: relative;
        }

        #numberInput {
            width: 100%;
            padding: 18px 20px;
            font-size: 20px;
            border: 2px solid #e8ecef;
            border-radius: 12px;
            transition: all 0.3s ease;
            font-family: inherit;
            background: #f8f9fa;
        }

        #numberInput:focus {
            outline: none;
            border-color: #2196F3;
            background: #fff;
            box-shadow: 0 0 0 4px rgba(33, 150, 243, 0.1）;
        }

        #numberInput::placeholder {
            color: #a0a8b3;
            font-size: 17px;
        }

        .result-section {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .result-card {
            background: #fff;
            border-radius: 16px;
            padding: 25px 30px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15）;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 20px;
        }

        .result-content {
            flex: 1;
        }

        .result-label {
            font-size: 13px;
            font-weight: 600;
            color: #7f8c8d;
            margin-bottom: 8px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .result-value {
            font-size: 22px;
            font-weight: 700;
            color: #2c3e50;
            word-break: break-all;
            line-height: 1.4;
        }

        .copy-btn {
            padding: 12px 20px;
            font-size: 14px;
            font-weight: 600;
            color: #fff;
            background: #2196F3;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            gap: 6px;
            white-space: nowrap;
            box-shadow: 0 4px 15px rgba(33, 150, 243, 0.3）;
        }

        .copy-btn:hover {
            transform: translateY(-2px）;
            box-shadow: 0 6px 20px rgba(33, 150, 243, 0.4）;
        }

        .copy-btn:active {
            transform: translateY(0）;
        }

        .copy-btn.copied {
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%）;
            box-shadow: 0 4px 15px rgba(17, 153, 142, 0.3）;
        }

        .copy-btn svg {
            width: 16px;
            height: 16px;
        }

        .empty-state {
            color: #bdc3c7;
            font-size: 18px;
        }

        @media (max-width: 600px） {
            .result-card {
                flex-direction: column;
                align-items: stretch;
            }

            .copy-btn {
                width: 100%;
                justify-content: center;
            }

            .result-value {
                font-size: 18px;
            }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;container&quot;&gt;
        &lt;div class=&quot;header&quot;&gt;
            &lt;h1&gt;数字转财务格式&lt;/h1&gt;
            &lt;p&gt;实时转换数字金额为财务格式和人民币大写&lt;/p&gt;
        &lt;/div&gt;

        &lt;div class=&quot;input-section&quot;&gt;
            &lt;label class=&quot;input-label&quot;&gt;输入数字金额&lt;/label&gt;
            &lt;div class=&quot;input-wrapper&quot;&gt;
                &lt;input
                    type=&quot;text&quot;
                    id=&quot;numberInput&quot;
                    placeholder=&quot;例如：1234567.89&quot;
                    autocomplete=&quot;off&quot;
                    spellcheck=&quot;false&quot;
                &gt;
            &lt;/div&gt;
        &lt;/div&gt;

        &lt;div class=&quot;result-section&quot;&gt;
            &lt;div class=&quot;result-card&quot;&gt;
                &lt;div class=&quot;result-content&quot;&gt;
                    &lt;div class=&quot;result-label&quot;&gt;标准财务式&lt;/div&gt;
                    &lt;div class=&quot;result-value&quot; id=&quot;standardFormat&quot;&gt;
                        &lt;span class=&quot;empty-state&quot;&gt;等待输入...&lt;/span&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;button class=&quot;copy-btn&quot; id=&quot;copyStandard&quot;&gt;
                    &lt;svg viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;rect x=&quot;9&quot; y=&quot;9&quot; width=&quot;13&quot; height=&quot;13&quot; rx=&quot;2&quot; ry=&quot;2&quot;/&gt;
                        &lt;path d=&quot;M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1&quot;/&gt;
                    &lt;/svg&gt;
                    复制
                &lt;/button&gt;
            &lt;/div&gt;

            &lt;div class=&quot;result-card&quot;&gt;
                &lt;div class=&quot;result-content&quot;&gt;
                    &lt;div class=&quot;result-label&quot;&gt;人民币大写&lt;/div&gt;
                    &lt;div class=&quot;result-value&quot; id=&quot;chineseFormat&quot;&gt;
                        &lt;span class=&quot;empty-state&quot;&gt;等待输入...&lt;/span&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;button class=&quot;copy-btn&quot; id=&quot;copyChinese&quot;&gt;
                    &lt;svg viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;rect x=&quot;9&quot; y=&quot;9&quot; width=&quot;13&quot; height=&quot;13&quot; rx=&quot;2&quot; ry=&quot;2&quot;/&gt;
                        &lt;path d=&quot;M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1&quot;/&gt;
                    &lt;/svg&gt;
                    复制
                &lt;/button&gt;
            &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;

    &lt;script&gt;
        const numberInput = document.getElementById(&#x27;numberInput&#x27;）;
        const standardFormat = document.getElementById(&#x27;standardFormat&#x27;）;
        const chineseFormat = document.getElementById(&#x27;chineseFormat&#x27;）;
        const copyStandard = document.getElementById(&#x27;copyStandard&#x27;）;
        const copyChinese = document.getElementById(&#x27;copyChinese&#x27;）;

        // 数字转标准财务格式（千分位 + 2位小数）
        function toStandardFormat(num） {
            if (isNaN(num） || num === &#x27;&#x27;） return &#x27;&#x27;;

            // 转换为数字并保留2位小数
            const number = parseFloat(num）;
            if (isNaN(number）） return &#x27;&#x27;;

            // 分离整数和小数部分
            const parts = number.toFixed(2）.split(&#x27;.&#x27;）;
            const integerPart = parts[0];
            const decimalPart = parts[1];

            // 添加千分位逗号
            const formattedInteger = integerPart.replace(/\B(?=(\d{3}）+(?!\d））/g, &#x27;,&#x27;）;

            return formattedInteger + &#x27;.&#x27; + decimalPart;
        }

        // 数字转人民币大写
        function toChineseNumber(num） {
            if (isNaN(num） || num === &#x27;&#x27;） return &#x27;&#x27;;

            const number = parseFloat(num）;
            if (isNaN(number）） return &#x27;&#x27;;

            if (number === 0） return &#x27;零元整&#x27;;

            const digits = [&#x27;零&#x27;, &#x27;壹&#x27;, &#x27;贰&#x27;, &#x27;叁&#x27;, &#x27;肆&#x27;, &#x27;伍&#x27;, &#x27;陆&#x27;, &#x27;柒&#x27;, &#x27;捌&#x27;, &#x27;玖&#x27;];
            const units = [&#x27;&#x27;, &#x27;拾&#x27;, &#x27;佰&#x27;, &#x27;仟&#x27;];
            const bigUnits = [&#x27;&#x27;, &#x27;万&#x27;, &#x27;亿&#x27;];

            // 处理负数
            let prefix = &#x27;&#x27;;
            let absNumber = Math.abs(number）;

            // 分离整数和小数部分
            const integerPart = Math.floor(absNumber）;
            const decimalPart = Math.round((absNumber - integerPart） * 100）;

            let result = &#x27;&#x27;;

            // 处理整数部分
            if (integerPart &gt; 0） {
                let integerStr = integerPart.toString(）;
                let zeroFlag = false;
                let unitIndex = 0;

                for (let i = integerStr.length - 1; i &gt;= 0; i--） {
                    const digit = parseInt(integerStr[i]）;
                    const pos = integerStr.length - 1 - i;
                    const unitPos = pos % 4;

                    if (digit === 0） {
                        zeroFlag = true;
                        if (unitPos === 0 &amp;&amp; integerStr.length &gt; 4） {
                            const sectionIndex = Math.floor(pos / 4）;
                            if (sectionIndex &gt; 0） {
                                result = bigUnits[sectionIndex] + result;
                            }
                        }
                    } else {
                        if (zeroFlag） {
                            result = digits[0] + result;
                            zeroFlag = false;
                        }

                        let digitStr = digits[digit];
                        if (unitPos &gt; 0） {
                            digitStr += units[unitPos];
                        }

                        const sectionIndex = Math.floor(pos / 4）;
                        if (unitPos === 0 &amp;&amp; sectionIndex &gt; 0） {
                            digitStr += bigUnits[sectionIndex];
                        }

                        result = digitStr + result;
                    }
                }

                result += &#x27;元&#x27;;
            }

            // 处理小数部分
            if (decimalPart &gt; 0） {
                const jiao = Math.floor(decimalPart / 10）;
                const fen = decimalPart % 10;

                if (jiao &gt; 0） {
                    result += digits[jiao] + &#x27;角&#x27;;
                }
                if (fen &gt; 0） {
                    result += digits[fen] + &#x27;分&#x27;;
                }
            } else {
                result += &#x27;整&#x27;;
            }

            // 处理负数
            if (number &lt; 0） {
                result = &#x27;负&#x27; + result;
            }

            return result;
        }

        // 实时转换
        numberInput.addEventListener(&#x27;input&#x27;, function(） {
            const value = this.value.trim(）;

            if (value === &#x27;&#x27;） {
                standardFormat.innerHTML = &#x27;&lt;span class=&quot;empty-state&quot;&gt;等待输入...&lt;/span&gt;&#x27;;
                chineseFormat.innerHTML = &#x27;&lt;span class=&quot;empty-state&quot;&gt;等待输入...&lt;/span&gt;&#x27;;
                return;
            }

            // 验证是否为有效数字
            const num = parseFloat(value）;
            if (isNaN(num）） {
                standardFormat.innerHTML = &#x27;&lt;span class=&quot;empty-state&quot;&gt;无效数字&lt;/span&gt;&#x27;;
                chineseFormat.innerHTML = &#x27;&lt;span class=&quot;empty-state&quot;&gt;无效数字&lt;/span&gt;&#x27;;
                return;
            }

            // 标准财务格式
            const standard = toStandardFormat(num）;
            standardFormat.innerHTML = standard;

            // 人民币大写
            const chinese = toChineseNumber(num）;
            chineseFormat.innerHTML = chinese;
        }）;

        // 复制功能
        function copyToClipboard(text, btn） {
            if (!text） return;

            navigator.clipboard.writeText(text）.then((） =&gt; {
                const originalHTML = btn.innerHTML;
                btn.innerHTML = `
                    &lt;svg viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;polyline points=&quot;20 6 9 17 4 12&quot;/&gt;
                    &lt;/svg&gt;
                    已复制
                `;
                btn.classList.add(&#x27;copied&#x27;）;

                setTimeout((） =&gt; {
                    btn.innerHTML = originalHTML;
                    btn.classList.remove(&#x27;copied&#x27;）;
                }, 2000）;
            }）.catch((） =&gt; {
                // 降级方案
                const textarea = document.createElement(&#x27;textarea&#x27;）;
                textarea.value = text;
                document.body.appendChild(textarea）;
                textarea.select(）;
                document.execCommand(&#x27;copy&#x27;）;
                document.body.removeChild(textarea）;

                const originalHTML = btn.innerHTML;
                btn.innerHTML = `
                    &lt;svg viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;polyline points=&quot;20 6 9 17 4 12&quot;/&gt;
                    &lt;/svg&gt;
                    已复制
                `;
                btn.classList.add(&#x27;copied&#x27;）;

                setTimeout((） =&gt; {
                    btn.innerHTML = originalHTML;
                    btn.classList.remove(&#x27;copied&#x27;）;
                }, 2000）;
            }）;
        }

        copyStandard.addEventListener(&#x27;click&#x27;, function(） {
            const text = standardFormat.innerText;
            if (text &amp;&amp; text !== &#x27;等待输入...&#x27; &amp;&amp; text !== &#x27;无效数字&#x27;） {
                copyToClipboard(text, this）;
            }
        }）;

        copyChinese.addEventListener(&#x27;click&#x27;, function(） {
            const text = chineseFormat.innerText;
            if (text &amp;&amp; text !== &#x27;等待输入...&#x27; &amp;&amp; text !== &#x27;无效数字&#x27;） {
                copyToClipboard(text, this）;
            }
        }）;

        // 页面加载完成后自动聚焦输入框
        window.addEventListener(&#x27;load&#x27;, (） =&gt; {
            numberInput.focus(）;
        }）;
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;

```

符合我们最开始的要求，可以实时展示对应的数字，也可以快速复制。几分钟的时间，借助 Qwen Code 就完成了能提高自己工作效率的小工具。

## 二）文章排版

在正式写作中，中英文、数字混排需要加空格，加上空格后，文字间有了清晰的边界，阅读起来会更舒服。逐个手动插入空格，不仅打断创作思路，还极易遗漏。

那我们能不能借助 Qwen Code，帮我们开发一个小工具，识别不规范的内容，一键格式化，提升我们的效率。

想清楚我们的需求，在输入框中输入我们的需求，通过对话的方式，引导 Qwen Code 完成我们想要的功能。

![](img/fcbc17f4cf55df1fe9e5f23edf8badb8.png)

```
请为我编写一个单文件 HTML 网页，用于实现中英文、数字混排的自动加空格排版提效。

1. 核心功能：
在中文与英文单词之间、中文与数字之间自动插入一个标准半角空格。
修正常见的排版错误（如：中文后的英文标点自动转为中文标点）。
实时处理： 粘贴文本到左侧输入框，右侧立即显示排版后的结果。

2. 界面设计：
布局： 左右两个大文本框，有立即排版的按钮，可以复制排版之后的结果。

3. 要求：
请将 HTML、CSS 和 JavaScript 整合在一个文件中。
```

功能开发完成之后，我们用一段排版混乱的文案测试一下，实现了中英文、数字混排的自动加空格，并且在每一段之间，也增加了换行间隔，提升阅读体验。

![](img/60f362cc2d1229d8abe1ad065c5aca91.png)

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;中英文数字自动排版工具&lt;/title&gt;
    &lt;style&gt;
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;PingFang SC&quot;, &quot;Hiragino Sans GB&quot;, &quot;Microsoft YaHei&quot;, sans-serif;
            background: #f5f7fa;
            min-height: 100vh;
            padding: 30px 20px;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
        }

        .header {
            text-align: center;
            color: #2c3e50;
            margin-bottom: 30px;
        }

        .header h1 {
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 10px;
        }

        .header p {
            font-size: 15px;
            color: #7f8c8d;
        }

        .toolbar {
            background: #fff;
            border-radius: 16px;
            padding: 20px 30px;
            margin-bottom: 20px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15）;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 15px;
            flex-wrap: wrap;
        }

        .toolbar-left {
            display: flex;
            align-items: center;
            gap: 12px;
            flex: 1;
        }

        .toolbar-right {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .btn {
            padding: 12px 24px;
            font-size: 15px;
            font-weight: 600;
            color: #fff;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            gap: 8px;
            white-space: nowrap;
        }

        .btn:hover {
            transform: translateY(-2px）;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.15）;
        }

        .btn:active {
            transform: translateY(0）;
        }

        .btn-primary {
            background: #2196F3;
            box-shadow: 0 4px 15px rgba(33, 150, 243, 0.3）;
        }

        .btn-success {
            background: #2196F3;
            box-shadow: 0 4px 15px rgba(33, 150, 243, 0.3）;
        }

        .btn-secondary {
            background: linear-gradient(135deg, #bdc3c7 0%, #95a5a6 100%）;
        }

        .btn.copied {
            background: linear-gradient(135deg, #95a5a6 0%, #7f8c8d 100%）;
        }

        .status {
            font-size: 14px;
            color: #7f8c8d;
            padding: 8px 16px;
            background: #f8f9fa;
            border-radius: 8px;
        }

        .status.success {
            color: #11998e;
            background: #e8f8f5;
        }

        .main-content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }

        .panel {
            background: #fff;
            border-radius: 16px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15）;
            padding: 25px;
            display: flex;
            flex-direction: column;
        }

        .panel-header {
            font-size: 17px;
            font-weight: 600;
            color: #2c3e50;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .panel-header-left {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .panel-icon {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 16px;
            font-weight: 700;
            color: #fff;
        }

        .panel-icon.input {
            background: #2196F3;
        }

        .panel-icon.output {
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%）;
        }

        textarea {
            flex: 1;
            width: 100%;
            min-height: 450px;
            padding: 18px;
            border: 2px solid #e8ecef;
            border-radius: 12px;
            font-size: 15px;
            line-height: 1.8;
            resize: none;
            transition: all 0.3s ease;
            font-family: inherit;
            background: #f8f9fa;
        }

        textarea:focus {
            outline: none;
            border-color: #2196F3;
            background: #fff;
            box-shadow: 0 0 0 4px rgba(33, 150, 243, 0.1）;
        }

        textarea::placeholder {
            color: #a0a8b3;
        }

        textarea[readonly] {
            background: #f8f9fa;
        }

        .stats {
            display: flex;
            gap: 20px;
            margin-top: 12px;
            font-size: 13px;
            color: #7f8c8d;
        }

        .stat-item {
            display: flex;
            align-items: center;
            gap: 5px;
        }

        .stat-item span {
            font-weight: 600;
            color: #2c3e50;
        }

        @media (max-width: 1024px） {
            .main-content {
                grid-template-columns: 1fr;
            }

            .toolbar {
                flex-direction: column;
                align-items: stretch;
            }

            .toolbar-left,
            .toolbar-right {
                justify-content: center;
            }

            textarea {
                min-height: 300px;
            }
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;container&quot;&gt;
        &lt;div class=&quot;header&quot;&gt;
            &lt;h1&gt;中英文数字自动排版工具&lt;/h1&gt;
            &lt;p&gt;智能识别中英文混排，自动添加空格与转换标点符号&lt;/p&gt;
        &lt;/div&gt;

        &lt;div class=&quot;toolbar&quot;&gt;
            &lt;div class=&quot;toolbar-left&quot;&gt;
                &lt;button class=&quot;btn btn-primary&quot; id=&quot;formatBtn&quot;&gt;
                    &lt;svg width=&quot;18&quot; height=&quot;18&quot; viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;path d=&quot;M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z&quot;/&gt;
                        &lt;polyline points=&quot;3.27 6.96 12 12.01 20.73 6.96&quot;/&gt;
                        &lt;line x1=&quot;12&quot; y1=&quot;22.08&quot; x2=&quot;12&quot; y2=&quot;12&quot;/&gt;
                    &lt;/svg&gt;
                    立即排版
                &lt;/button&gt;
                &lt;button class=&quot;btn btn-secondary&quot; id=&quot;clearBtn&quot;&gt;
                    &lt;svg width=&quot;18&quot; height=&quot;18&quot; viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;path d=&quot;M3 6h18&quot;/&gt;
                        &lt;path d=&quot;M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6&quot;/&gt;
                        &lt;path d=&quot;M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2&quot;/&gt;
                    &lt;/svg&gt;
                    清空内容
                &lt;/button&gt;
            &lt;/div&gt;
            &lt;div class=&quot;toolbar-right&quot;&gt;
                &lt;button class=&quot;btn btn-success&quot; id=&quot;copyBtn&quot;&gt;
                    &lt;svg width=&quot;18&quot; height=&quot;18&quot; viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;rect x=&quot;9&quot; y=&quot;9&quot; width=&quot;13&quot; height=&quot;13&quot; rx=&quot;2&quot; ry=&quot;2&quot;/&gt;
                        &lt;path d=&quot;M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1&quot;/&gt;
                    &lt;/svg&gt;
                    复制结果
                &lt;/button&gt;
            &lt;/div&gt;
        &lt;/div&gt;

        &lt;div class=&quot;main-content&quot;&gt;
            &lt;div class=&quot;panel&quot;&gt;
                &lt;div class=&quot;panel-header&quot;&gt;
                    &lt;div class=&quot;panel-header-left&quot;&gt;
                        &lt;span&gt;原文输入&lt;/span&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;textarea id=&quot;inputText&quot; placeholder=&quot;请在此粘贴需要排版的文本...

支持功能：
- 中文与英文混合文本自动加空格
- 中文与数字混合文本自动加空格
- 段落之间自动添加空行
- 英文标点自动转换为中文标点

示例：AI技术正在改变世界，2023年市场规模达到5000亿美元。&quot;&gt;&lt;/textarea&gt;
            &lt;/div&gt;

            &lt;div class=&quot;panel&quot;&gt;
                &lt;div class=&quot;panel-header&quot;&gt;
                    &lt;div class=&quot;panel-header-left&quot;&gt;
                        &lt;span&gt;排版结果&lt;/span&gt;
                    &lt;/div&gt;
                &lt;/div&gt;
                &lt;textarea id=&quot;outputText&quot; placeholder=&quot;排版结果将在此处显示...&quot; readonly&gt;&lt;/textarea&gt;
            &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;

    &lt;script&gt;
        // 标点符号映射：英文标点转中文标点
        const punctuationMap = {
            &#x27;,&#x27;: &#x27;\uFF0C&#x27;,
            &#x27;.&#x27;: &#x27;\u3002&#x27;,
            &#x27;!&#x27;: &#x27;\uFF01&#x27;,
            &#x27;?&#x27;: &#x27;\uFF1F&#x27;,
            &#x27;:&#x27;: &#x27;\uFF1A&#x27;,
            &#x27;;&#x27;: &#x27;\uFF1B&#x27;,
            &#x27;&quot;&#x27;: &#x27;\u201C&#x27;,
            &#x27;&quot;&#x27;: &#x27;\u201D&#x27;,
            &quot;&#x27;&quot;: &#x27;\u2018&#x27;,
            &quot;&#x27;&quot;: &#x27;\u2019&#x27;,
            &#x27;(&#x27;: &#x27;\uFF08&#x27;,
            &#x27;）&#x27;: &#x27;\uFF09&#x27;,
            &#x27;[&#x27;: &#x27;\u3010&#x27;,
            &#x27;]&#x27;: &#x27;\u3011&#x27;,
            &#x27;&lt;&#x27;: &#x27;\u300A&#x27;,
            &#x27;&gt;&#x27;: &#x27;\u300B&#x27;
        };

        // 处理文本的核心函数
        function formatText(text） {
            // 1. 先处理标点符号转换：将英文标点转为中文标点
            let result = text.replace(/[,!?;:&quot;&#x27;(）\[\]&lt;&gt;]/g, function(match） {
                return punctuationMap[match] || match;
            }）;

            // 2. 在中文和英文/数字之间插入空格
            // 中文后跟英文或数字：加空格
            result = result.replace(/([\u4e00-\u9fa5]）([a-zA-Z0-9]）/g, &#x27;$1 $2&#x27;）;
            // 英文或数字后跟中文：加空格
            result = result.replace(/([a-zA-Z0-9]）([\u4e00-\u9fa5]）/g, &#x27;$1 $2&#x27;）;

            // 3. 处理多个空格合并为一个
            result = result.replace(/ {2,}/g, &#x27; &#x27;）;

            // 4. 处理段落换行：每段之间加一行空行
            // 先将连续的换行规范化
            result = result.replace(/\n{3,}/g, &#x27;\n\n&#x27;）;
            // 确保段落间有空行
            const lines = result.split(&#x27;\n&#x27;）;
            let formattedLines = [];
            for (let i = 0; i &lt; lines.length; i++） {
                if (lines[i].trim(）） {
                    formattedLines.push(lines[i].trim(））;
                }
            }
            result = formattedLines.join(&#x27;\n\n&#x27;）;

            return result;
        }

        // 更新统计信息
        function updateStats(） {
            const inputText = document.getElementById(&#x27;inputText&#x27;）;
            const outputText = document.getElementById(&#x27;outputText&#x27;）;

            const inputVal = inputText.value;
            const outputVal = outputText.value;

            document.getElementById(&#x27;inputCount&#x27;）.textContent = inputVal.length;
            document.getElementById(&#x27;inputLines&#x27;）.textContent = inputVal.split(&#x27;\n&#x27;）.filter(line =&gt; line.trim(））.length;
            document.getElementById(&#x27;outputCount&#x27;）.textContent = outputVal.length;
            document.getElementById(&#x27;outputLines&#x27;）.textContent = outputVal.split(&#x27;\n&#x27;）.filter(line =&gt; line.trim(））.length;
        }

        // 获取DOM元素
        const inputText = document.getElementById(&#x27;inputText&#x27;）;
        const outputText = document.getElementById(&#x27;outputText&#x27;）;
        const formatBtn = document.getElementById(&#x27;formatBtn&#x27;）;
        const copyBtn = document.getElementById(&#x27;copyBtn&#x27;）;
        const clearBtn = document.getElementById(&#x27;clearBtn&#x27;）;
        const status = document.getElementById(&#x27;status&#x27;）;

        // 立即排版按钮点击事件
        formatBtn.addEventListener(&#x27;click&#x27;, function(） {
            const originalText = inputText.value;
            if (!originalText.trim(）） {
                status.textContent = &#x27;请先输入文本内容&#x27;;
                status.className = &#x27;status&#x27;;
                return;
            }
            const formattedText = formatText(originalText）;
            outputText.value = formattedText;
            status.textContent = &#x27;排版完成&#x27;;
            status.className = &#x27;status success&#x27;;
            updateStats(）;
        }）;

        // 清空按钮点击事件
        clearBtn.addEventListener(&#x27;click&#x27;, function(） {
            inputText.value = &#x27;&#x27;;
            outputText.value = &#x27;&#x27;;
            status.textContent = &#x27;已清空&#x27;;
            status.className = &#x27;status&#x27;;
            updateStats(）;
            setTimeout(function(） {
                status.textContent = &#x27;准备就绪&#x27;;
            }, 1500）;
        }）;

        // 实时处理：输入时自动排版
        let debounceTimer;
        inputText.addEventListener(&#x27;input&#x27;, function(） {
            clearTimeout(debounceTimer）;
            debounceTimer = setTimeout(function(） {
                const originalText = inputText.value;
                updateStats(）;
                if (originalText.trim(）） {
                    const formattedText = formatText(originalText）;
                    outputText.value = formattedText;
                    status.textContent = &#x27;实时排版中&#x27;;
                    status.className = &#x27;status&#x27;;
                } else {
                    outputText.value = &#x27;&#x27;;
                    status.textContent = &#x27;准备就绪&#x27;;
                    status.className = &#x27;status&#x27;;
                }
            }, 300）;
        }）;

        // 复制结果按钮点击事件
        copyBtn.addEventListener(&#x27;click&#x27;, function(） {
            const textToCopy = outputText.value;
            if (!textToCopy.trim(）） {
                status.textContent = &#x27;没有可复制的内容&#x27;;
                status.className = &#x27;status&#x27;;
                return;
            }

            navigator.clipboard.writeText(textToCopy）.then(function(） {
                const originalHTML = copyBtn.innerHTML;
                copyBtn.innerHTML = `
                    &lt;svg width=&quot;18&quot; height=&quot;18&quot; viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;polyline points=&quot;20 6 9 17 4 12&quot;/&gt;
                    &lt;/svg&gt;
                    已复制
                `;
                copyBtn.classList.add(&#x27;copied&#x27;）;
                status.textContent = &#x27;复制成功&#x27;;
                status.className = &#x27;status success&#x27;;

                setTimeout(function(） {
                    copyBtn.innerHTML = originalHTML;
                    copyBtn.classList.remove(&#x27;copied&#x27;）;
                    status.textContent = &#x27;准备就绪&#x27;;
                    status.className = &#x27;status&#x27;;
                }, 2000）;
            }）.catch(function(） {
                // 降级方案：使用传统方式复制
                const textarea = document.createElement(&#x27;textarea&#x27;）;
                textarea.value = textToCopy;
                document.body.appendChild(textarea）;
                textarea.select(）;
                document.execCommand(&#x27;copy&#x27;）;
                document.body.removeChild(textarea）;

                const originalHTML = copyBtn.innerHTML;
                copyBtn.innerHTML = `
                    &lt;svg width=&quot;18&quot; height=&quot;18&quot; viewBox=&quot;0 0 24 24&quot; fill=&quot;none&quot; stroke=&quot;currentColor&quot; stroke-width=&quot;2&quot;&gt;
                        &lt;polyline points=&quot;20 6 9 17 4 12&quot;/&gt;
                    &lt;/svg&gt;
                    已复制
                `;
                copyBtn.classList.add(&#x27;copied&#x27;）;
                status.textContent = &#x27;复制成功&#x27;;
                status.className = &#x27;status success&#x27;;

                setTimeout(function(） {
                    copyBtn.innerHTML = originalHTML;
                    copyBtn.classList.remove(&#x27;copied&#x27;）;
                    status.textContent = &#x27;准备就绪&#x27;;
                    status.className = &#x27;status&#x27;;
                }, 2000）;
            }）;
        }）;
    &lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;

```

## 三）内容创作 Skill

### 1、概述

我们在文章的时候，为了提示阅读体验，需要增加一些配图，一般情况下，用大模型生成完文章，再手动找图片，插入到文章中，如果开发一个 Skill，将这些流程组合起来，就会提高写文章的效率。

目前 Skill 功能还是内测的实验性功能，启动的时候，要额外新增一个参数 --experimental-skills

![](img/0b2f394ae501b016a34dd79b364dfeb5.png)

### 2、配置生成图片服务

要让 AI 自动生成配图，需要接入生成图片的服务，本次以通义万相的 MCP 服务为例。

#### 1）开通服务

访问阿里云百炼 MCP 服务页面：https://bailian.console.aliyun.com/cn-beijing/?tab=app#/mcp-market，开通对应的 MCP 服务。

![](img/ab22eb4511a93c56b9595b7eda2fbb7e.png)

本次以通义万相 2.5-图像视频生成 MCP 为例，选择这个 MCP 后，页面会提示需要开通服务才可以使用，开通成功之后，滑动到当前 MCP 页面的底部，可以看到如何在 Qwen Code 中使用。

![](img/ea8fa24a858cf022ab1b83bfbd1c24cb.png)

#### 2）复制配置

页面上提供了多种使用方式。以 JSON 配置为例，在项目中新建一个 。qwen/目录，在 。qwen/ 目录中新建 settings.json 文件，点击页面中的复制按钮。

![](img/10a351188c7a54a669301e17806f42d8.png)

系统会提示选择一个 API Key，很贴心，会把我们选择的 API Key 复制到配置文件结合起来，我们不用关注细节。

![](img/2c7c91305c2031a90af77077d77656a6.png)

#### 3）保存配置

在项目根目录创建 .qwen/settings.json 文件，粘贴刚才复制的内容。

![](img/fe931884fd22a93f16ad530f6006d929.png)

重启 Qwen Code，输入 /mcp list，如果看到下面的提示，说明配置成功。

![](img/01243b59d7af33de993c481231ec3b67.png)

### 3、创建自定义 Skill

#### 1）下载 skill-creator

为了让 AI 理解 Skill 的规范，先下载一个辅助工具。访问 Skill 市场：https://skillsmp.com/zh，搜索 creator，选择一个 stars 高的 skill，下载到 .qwen/skills/ 目录。

![](img/60c3535f5fe890e7e13029935820a94b.png)

#### 2）描述需求

在 Qwen Code 对话框中，用自然语言描述想要的工作流程

```
我想创建一个 Skill，帮我快速写图文并茂的文章。

要求:
1. 文章要有起承转合的结构，逻辑清晰
2. 每 300-500 字自动配一张图, 图片使用通义万相的 MCP
3. 图片要跟内容相关，风格统一
4. 最后输出 Markdown 格式

当我输入写一篇关于 XXX 的文章时，自动调用这个 Skill。
```

![](img/bba8b4d0d58d50d32cc5209823f1d6df.png)

等待几分钟，会自动生成名为 article-writer 的 Skill，保存在 .qwen/skills/ 目录。

全程不需要写任何代码，AI 会根据我们的描述自动生成完整的工作流配置。

```
**---
name:** a**rticle-wr**it**er
descri**pt**ion: 自动生成**图文**并茂的 Markd****own 文章。使用通义万相**** MCP 生成与内容相****关的配图，保持风格****统一。文章采用起承转合****结构（引言-展开-深入**-总结），每 300-500 字配一**张图片。当用户****说&quot;写一篇关于 X**X**X 的文章&quot;、&quot;写**个文章&quot;、&quot;生成文章&quot;、&quot;帮我写文章&quot;等类似请求时触发。
---

# Article Writer

## 核心工作流程

### 1. 理解主题并规划结构

首先分析用户提供的主题，规划文章的起承转合结构：

- **起（引言）**：吸引读者注意力，引出主题（100-150 字）
- **承（展开）**：阐述背景、现状或基础知识（200-300 字）
- **转（深入）**：深入分析、案例或观点（300-500 字）
- **合（总结）**：总结全文，给出建议或展望（150-200 字）

### 2. 生成文章内容

按照规划的结构撰写文章，确保：
- 逻辑清晰，段落之间过渡自然
- 语言流畅，符合中文表达习惯
- 总字数控制在 800-1500 字（可根据主题调整）

### 3. 配图策略

使用通义万相 MCP 生成配图：

**配图时机：**
- 每完成 300-500 字内容后，生成一张配图
- 在关键转折点或重点内容处配图
- 保持图片风格统一（相同画风、色调）

**图片生成要点：**
- 图片要与当前段落内容直接相关
- 提示词要清晰描述场景、风格、构图
- 建议统一使用&quot;现代简约风格&quot;或&quot;扁平化插画风格&quot;
- 避免过于复杂或抽象的描述

### 4. 输出格式

生成完整的 Markdown 文档，包含：
- 清晰的标题层级（# ## ###）
- 段落图片使用标准 Markdown 语法：`![图片描述](图片URL）`
- 必要时使用列表、引用等格式增强可读性

## 执行步骤

```
用户输入主题
    ↓
规划文章结构（起承转合）
    ↓
撰写引言部分（100-150字）
    ↓
撰写展开部分（200-300字）→ 生成配图1
    ↓
撰写深入部分（300-500字）→ 生成配图2
    ↓
撰写总结部分（150-200字）→ 生成配图3（可选）
    ↓
输出完整 Markdown 文章
```

## 图片生成指南

详细的图片生成策略和提示词模板，请参阅 [图片生成指南](references/image_generation.md）。

## 文章结构参考

不同类型文章的结构模板，请参阅 [文章结构模板](references/article_templates.md）。

```

```
**# 文章结构模板****

## 技术教****程类

### 起****（引言）
- 说明****技术的价值和应用场****景
- 激发读者学****习兴趣
- 预告文****章要解决的问题

******示例模板：******
```
[技术名****称]正在改变[行****业/领域]的现状。****通过本文，你将了解****[技术名称]的核心****概念和实际应用。我****们将从基础概念入****手，逐步深入到实战****案例，帮助你快速掌****握这一技术。
``****`

### 承（****展开）
- 介绍技****术背景和发展历程****
- 说明基本概****念和原理
- 与**其他**技术对比

******示例模板：**
**```
## 什么是[技术名称]

[技术名称]是[定义]。它起源于[时间/背景]，由[公司/组织]提出。与[传统技术]相比，它具有[核心优势]。

### 核心概念

- 概念1：[解释]
- 概念2：[解释]
- 概念3：[解释]
```

### 转（深入）
- 实际应用案例
- 代码示例或操作步骤
- 最佳实践和注意事项

**示例模板：**
```
## 实战应用

让我们通过一个实际案例来理解如何应用[技术名称]。

### 案例：[案例名称]

[步骤1：准备工作]
[步骤2：实施过程]
[步骤3：验证结果]

### 最佳实践

根据实际经验，我们总结了以下关键点：
- 要点1
- 要点2
- 要点3
```

### 合（总结）
- 回顾全文要点
- 提供进一步学习的建议
- 展望未来发展方向

**示例模板：**
```
## 总结

通过本文，我们学习了[技术名称]的基本概念和实际应用。核心要点包括：
- 要点回顾1
- 要点回顾2
- 要点回顾3

如果你想深入学习，建议：
- 学习资源1
- 学习资源2

[技术名称]的未来发展方向是[趋势]。希望本文能为你提供有价值的参考。
```

---

## 产品介绍类

### 起（引言）
- 点出用户痛点
- 引出产品解决方案
- 快速展示产品价值

### 承（展开）
- 产品功能详解
- 技术架构或实现原理
- 与竞品的对比优势

### 转（深入）
- 典型使用场景
- 用户案例或数据证明
- 高级功能和技巧

### 合（总结）
- 产品核心价值重申
- 适用人群建议
- 下一步行动指引

---

## 行业评论类

### 起（引言）
- 引出行业热点或趋势
- 提出核心观点
- 预告分析框架

### 承（展开）
- 行业现状分析
- 数据和事实支撑
- 历史发展脉络

### 转（深入）
- 深层原因剖析
- 多角度解读
- 未来趋势预判

### 合（总结）
- 核心观点总结
- 对从业者的建议
- 开放性思考或展望

---

## 通用写作要点

### 段落控制
- 每段 3-5 句话为宜
- 段落之间要有逻辑过渡
- 重要观点独立成段

### 标题使用
- 一级标题（#）：文章标题
- 二级标题（##）：主要章节
- 三级标题（###）：子主题

### 格式增强
- **重点内容**使用加粗
- &gt; 引用名言或关键数据
- - 列表列举要点
- `代码或术语`使用反引号

### 字数分配
- 起（引言）：10-15%
- 承（展开）：20-25%
- 转（深入）：35-40%
- 合（总结）：15-20%

```

```
**# 图片生成指南****

## 使用通**义万相** MCP 生成配**图

**### 基本原则**

1**. **风格统一****：**整篇文章的所有****图片使用相同的画****风和色调
2. ****内容**相关**：图片必须与当**前段**落内容直接相关
3.**** **简洁清晰**：**避免**过于复杂的场景，确保图**片易**于理解
4. **高****质量**：使用合适的**分辨**率和细节描述

##**# **推荐风格

根据文章****类型选择合适的统一****风格：

####**** 技术教程类
- ******扁平化插画风格**：简****洁明了，适合技术概念
-**** **现代极简风格**：****干净利落，突出重****点

#### 产品介****绍类
- **3D 渲****染风格**：现代科技感，适合****产品展示
- **商务插画风****格**：专业可信，适合商业****场景

#### 行业评****论类
- **信息图****表风格**：数据可视****化，适合分析类内容**
-** **抽象概念**风格****：艺术化表**达，**适合趋势解读
****
### 提示词模板

****#### 模板结构****
```
[主题内****容] + [风格描****述] + [构图/视**角] + [色彩/色调] + [细节补充]
```

#### 示例提示词

**技术教程类示例：**

引言部分 - 介绍技术概念：
```
扁平化插画风格，一个人在电脑前学习编程，屏幕上显示代码，现代简约风格，蓝色和白色为主色调，简洁干净的背景，高分辨率
```

展开部分 - 技术架构：
```
扁平化插画风格，云计算架构示意图，服务器和数据中心的简化图形，连接线条清晰，蓝色科技感风格，白色背景，专业商务风格
```

深入部分 - 实际应用：
```
扁平化插画风格，团队成员协作工作的场景，会议室环境，多人讨论，现代办公风格，温暖明亮的色调，细节丰富但不杂乱
```

**产品介绍类示例：**

引言部分 - 用户痛点：
```
3D 渲染风格，一个人面对复杂的界面感到困惑，表情沮丧，现代简约风格，柔和的灰色调，干净的背景，高质量渲染
```

展开部分 - 产品功能：
```
3D 渲染风格，产品界面截图展示，清晰的用户界面设计，明亮清爽的配色，现代科技感，白色背景，细节清晰
```

深入部分 - 使用场景：
```
3D 渲染风格，不同场景下使用产品的多个画面组合，咖啡厅、办公室、家中，温馨的色调，生活化场景，高分辨率
```

**行业评论类示例：**

引言部分 - 行业趋势：
```
信息图表风格，上升趋势的箭头和图表，数据可视化，蓝色和橙色对比色，现代商务风格，简洁明了，白色背景
```

展开部分 - 市场分析：
```
信息图表风格，市场占比饼图或柱状图，清晰的数据标注，专业配色方案，商务风格，高对比度，易读性强
```

深入部分 - 未来展望：
```
抽象概念风格，未来感的城市景观或科技场景，蓝色和紫色渐变，科幻风格，充满希望的氛围，高分辨率，细节丰富
```

### 配图时机

根据字数自动判断配图位置：

| 文章部分 | 字数范围 | 配图数量 |
|---------|---------|---------|
| 引言部分 | 100-150 字 | 可选（0-1 张）|
| 展开部分 | 200-300 字 | 1 张 |
| 深入部分 | 300-500 字 | 1-2 张 |
| 总结部分 | 150-200 字 | 可选（0-1 张）|

**配图插入位置：**
- 在关键段落之后插入
- 在观点转折处插入
- 在案例分析之前或之后插入

### 提示词优化技巧

#### 1. 突出核心元素
```
❌ 一张图片
✅ 扁平化插画风格，一位程序员正在写代码，专注的表情，现代办公环境
```

#### 2. 明确风格细节
```
❌ 好看的风格
✅ 现代扁平化插画风格，简洁的线条，明快的色彩，无阴影或渐变
```

#### 3. 控制复杂度
```
❌ 一个包含数百人的大型会议室，每个人都在做不同的事情
✅ 简化的会议室场景，3-5个人在讨论，白色背景，焦点清晰
```

#### 4. 指定色调
```
❌ 漂亮的颜色
✅ 蓝色和白色为主色调，点缀少量橙色作为强调色，整体清新明快
```

### 图片质量控制

#### 分辨率要求
- 标准配图：1024x1024 或 1024x768
- 横向配图：1920x1080（适合宽屏展示）
- 纵向配图：768x1024（适合移动端）

#### 细节描述
- **低细节**：背景简单，主体突出，适合示意图
- **中细节**：适度细节，平衡信息量和可读性
- **高细节**：丰富细节，适合重点内容或封面图

### 常见场景提示词库

#### 人物相关
- 程序员/开发者：`专注的程序员在电脑前工作，现代办公室，多显示器设置，蓝色调`
- 团队协作：`团队成员围坐在会议桌前讨论，开放办公环境，明亮光线`
- 学习场景：`一个人在学习，书籍和笔记本电脑，温暖灯光，舒适的居家环境`

#### 技术相关
- 代码/编程：`代码屏幕截图，简洁的 IDE 界面，语法高亮，暗色主题`
- 云计算/服务器：`服务器机房，蓝色灯光，科技感，现代化设备`
- 数据/图表：`信息图表，柱状图和折线图，数据可视化，商务风格`

#### 抽象概念
- 成长/进步：`向上生长的植物或箭头，积极向上，明亮色彩，充满希望`
- 连接/网络：`节点和连接线，网络拓扑图，蓝色科技感，简洁清晰`
- 创新/突破：`灯泡或钥匙，象征创新，发光效果，现代设计`

### 质量检查清单

生成图片后，检查以下要点：

- [ ] 图片是否与段落内容相关
- [ ] 风格是否与文章其他图片一致
- [ ] 图片清晰度是否足够
- [ ] 色彩是否和谐统一
- [ ] 主体是否清晰可见
- [ ] 是否有干扰视觉的元素

```

### 4、生成图文文章

在对话框输入：

```
我想写一篇关于除夕夜的文章，主题是忙碌而温馨的除夕夜，要展现全家人准备年夜饭的场景。
```

![](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/v2/cover/PBaobWgqDowMTnxFr1Qc11hLnjh/)

AI 会自动执行以下流程：

1.  识别触发词写一篇...文章，调用 article-writer Skill

1.  规划文章结构，生成文字内容

1.  识别配图位置，提取关键词，调用通义万相 MCP 服务，生成图片

1.  将图片插入到对应位置

![](img/ab2ac66fc6948cafb84ca29a3303d399.png)

查看效果：生成的是 Markdown 文件，在 VS Code 中可以预览效果。

![](img/f30a5a61aa29c57d804a3238ef387c52.png)

Qwen Code 的 Skill 功能，本质上是让我们把工作经验封装成 AI 可执行的流程。对于标准化、重复性高的任务，用 Skill 自动化处理，对于需要深度创意或复杂推理的任务，可以结合人工调整优化。

随着 Skill 生态的不断完善，未来会有更多开箱即用的 Skill 可以直接使用，进一步降低使用门槛。

借助 Qwen Code，原来那些影响工作**效**率的流程，真的可以通过 AI 快速完成。 办公提效不一定要学习编程，学会与 AI 协作，拆解问题，交给 AI 协作完成，效率的提升往往是指数级的。

# 结尾：

好了，唠了这么多，咱们的保姆级指南就到这儿啦。

说实话，第一次用这些工具的时候，我也犯嘀咕，感觉又是安装又是配置的，头都大了。

但真正跟着步骤走下来，你就会发现，嘿，原来也没那么难嘛。

祝你玩得开心，效率翻倍！