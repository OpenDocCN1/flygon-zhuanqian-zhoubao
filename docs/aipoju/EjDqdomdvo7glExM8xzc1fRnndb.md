# 重新定义智能体！改变认知的视角

> 来源：[https://drwnsc5veu.feishu.cn/docx/EjDqdomdvo7glExM8xzc1fRnndb](https://drwnsc5veu.feishu.cn/docx/EjDqdomdvo7glExM8xzc1fRnndb)

大家好，我是小林，我看第八期赏金猎人活动一直没人参与，我先来打个样参与一下。

这篇文章是我实操心得，也是我拜访了无数线下 AI 极客得到的思考。

有些观点不一定对，因为每个人的定义不一样，但我相信你看了一定会有启发。

## 一、我理解的智能体

Agent 英文单词的意思不知道有没有人留意过：

```
动因(指对事态起重要作用的人、事物)；原动力；施事者
(演员、音乐家、运动员、作家等的)代理人；
（化学）剂；
(企业、政治等的)经纪人；
```

用学术来解释智能体（Agent）是指在环境中自主感知、决策并执行动作的实体，其核心特征是能够通过交互实现特定目标。

咱们平时说的智能体主要指的是：Coze、GPTs、Dify……实际上是很小一部分，要跳出这个视角。

大家跟着我继续往下看。

### 一）第一性原理解释 Agent

Agent 是一个有感知、有思考、有行动、有目标的自主实体。

#### 1、理解行为和目的的关系

在自然界和人类社会中，存在很多能够采取行动以达成某种目标的实体。

比如：

+   一个人决定去超市买东西；

+   一只鸟寻找食物并筑巢；

+   一台自动扫地机器人清理地板；

+   一个 AI 程序下围棋。

这些实体都有一个共同点：它们会根据环境做出决策，并执行动作，以实现某个目标。

所以我们可以抽象出一个最基础的逻辑：

Agent 是一种能感知环境、做出决策并采取行动以实现目标的实体。

#### 2、分解构成 Agent 的基本要素

我们继续拆解这个定义，可以得到 agent 的几个核心组成部分：

##### 1）感知能力（Perception）

能够接收来自环境的信息（输入）。

比如：人通过眼睛看，AI 通过传感器读取数据。

##### 2）内部状态（Internal State）

有记忆或处理信息的能力。

决策基于当前感知 + 过去经验或知识。

##### 3）决策机制（Decision-making）

根据感知和内部状态，选择下一步要做什么。

可以是规则驱动、学习模型驱动、随机等。

##### **4）行动能力（Action）**

能对环境施加影响（输出）。

比如：移动、说话、操作物体、发送指令等。

##### 5）目标导向（Goal-oriented）

所有行为都围绕一个目标或多个目标展开。

目标可以是明确的（比如赢棋），也可以是模糊的（比如生存）。

将以上五个要素组合在一起，就构成了一个“agent”的本质结构：

```
[环境]
   ↓
[感知] → [内部状态] → [决策] → [行动]
                   ↖_________↓
                          [目标]
```

这就是一个 agent 的最小工作模型。

#### 3、不同类型的 Agent

我们可以用这个框架来看几种常见的 agent 类型：

| 类型 | 感知 | 决策 | 行动 | 目标 |
| --- | --- | --- | --- | --- |
| 人类 | 眼睛、耳朵等感官 | 大脑思考 | 移动、说话等 | 生存、获取知识等 |
| 动物 | 视觉、嗅觉等 | 本能 + 学习 | 捕食、逃避等 | 生存、繁衍 |
| 自动驾驶汽车 | 摄像头、雷达 | AI 算法 | 控制方向盘、刹车 | 安全到达目的地 |
| 游戏 AI | 屏幕图像、游戏状态 | 策略模型 | 键盘/鼠标操作 | 赢得比赛 |
| LLM Agent | 文本输入 | 大模型推理 | 输出文本/调用工具 | 回答问题、完成任务 |

它们的核心结构是一致的，只是实现方式不同。

### 二）智能体是套壳吗？

Agent 实际上存在形式很多，之前有很多人说 Manus 是套壳，并不是。

Manus 就属于 Agent，在 LLM 的基座上做的是和用户有直接行为的交互。

最近国内很火的 AI 编程开发工具 Trae 实际上也是智能体，Cursor 它也是之能体。

我用 Trae 举例给大家分析一下为什么？

我们要用前面提到的 agent 核心特征来分析：

| Agent 特征 | Trae 是否具备？ |
| --- | --- |
| 感知能力（Perception） | 是 |
| 内部状态（Internal State） | 是 |
| 决策机制（Decision-making） | 是 |
| 行动能力（Action） | 是 |
| 目标导向（Goal-oriented） | 是 |

#### 1、感知能力（Perception）

Trae 可以接收多种输入形式：

+   用户输入的文本（如问题、指令）

+   多媒体信息（国内目前不支持多模态，海外版的支持）

+   来自外部系统的数据（联网功能）

这些构成了它的“感知”能力。

#### 2、内部状态（Internal State）

Trae 允许开发者构建具有记忆能力的应用系统，比如：

+   维护对话历史（上下文感知）

+   缓存中间处理结果

+   使用变量保存状态信息

这说明它具备“内部状态”的处理能力。

#### 3、 决策机制（Decision-making）

Trae 的核心是与大语言模型结合，进行推理和决策：

+   判断用户意图

+   选择合适的工具调用路径

+   决定输出格式和内容

这些都体现了其“决策机制”。

#### 4、行动能力（Action）

Trae 可以执行多种操作，例如：

+   执行编码任务

+   输出结构化数据或自然语言回复

这是它的“行动”能力。

#### 5、目标导向（Goal-oriented）

Trae 构建的应用通常都有明确目标，例如：

+   回答用户问题

+   生成报告

所以它是有目标驱动的系统。

**Trae 是一个典型的 AI Agent 平台，用于构建**和运行各种类型的智能 Agent 应用。

那 Trae 是 Agent 还是 Agent 开发平台？

这个问题其实可以这样理解：

Trae 自身是一个 Agent 引擎/框架，它本身就可以作为一个通用 Agent 运行器，同时它也提供工具和接口让你构建自己的 Agent 应用。

就像 Python 是编程语言，也可以用来构建程序，Unity 是引擎，也可以用来开发游戏。

上述是偏理论了，下面我用两个具体的案例给大家演示下：

## 二、智能体案例实操

### 一）Trae + 12306 实时监控

#### 第一步：进入下述链接地址

```
https://github.com/Joooook/12306-mcp
```

#### 第二步：下载压缩包

![](img/2feab547f29b4cdf13abccfb55fdd25f.png)

下载完毕后，可以看看这个 MCP 有什么功能：

##### 1、车站代码查询

+   mcp_get_station_code_of_city：根据城市名称获取对应的站点代码

+   mcp_get_station_code_by_name：根据车站名称获取对应的站点代码

+   mcp_get_stations_code_in_city：获取某个城市下所有车站的站点代码

+   mcp_get_station_by_telecode：根据车站电报码获取车站信息

##### 2、车票查询功能

+   mcp_get_tickets：根据日期、出发站和到达站查询车票信息

+   支持按车次类型筛选（如高铁 G、动车 D、快速 K、特快 T、直达 Z 等）

+   返回票价、余票数量等详细信息

##### 3、列车途经站点查询

+   mcp_get_train_route_stations：查询某个车次的全部途经站点信息

+   提供站点到达时间、出发时间、停靠时间等数据

#### 第三步：将压缩包解压到桌面

#### 第四步：打开解压后的文件夹，输入 cmd 进入命令框

![](img/e6062b0c20f330e54fb73f83c84dbc3b.png)

#### 第五步：依次执行下述三行命令

```
npm i
npm run build
node ./build/index.js
```

Trae 执行后的效果如下：

```
D:桌面\12306-mcp-main&gt;npm i
added 95 packages, and audited 96 packages in 9s
looking for funding18 packages arerun npm fundfor details
found 0 vulnerabilities
D:\面\12306-mcp-main&gt;npm run build
12306-mcp@0.2.4 buildtsc
D:桌面\12306-mcp-main&gt;node ./build/index. js12306 MCP Server running on stdio @Joooook
```

注意：需要提前安装好 Node.js 环境。

#### 第六步：打开 Trae，进入手动配置 MCP

![](img/53d609b43c0d0b6cbf5327d4328ed6b6.png)

#### 第七步：将下述代码复制到 MCP 配置文本框中

```
{
    &quot;mcpServers&quot;: {
        &quot;12306-mcp&quot;: {
            &quot;command&quot;: &quot;npx&quot;,
            &quot;args&quot;: [
                &quot;-y&quot;,
                &quot;12306-mcp&quot;
            ]
        }
    }
}
```

#### 第八步：配置成功

![](img/9af6fb303cab37b16278e9d997d6291a.png)

#### 第九步：测试使用

1、查询所有列车信息

```
请使用 12306 mcp，帮我查询2025年5月15日，北京-焦作的所有列车信息
```

Trae 执行后的反馈：

```
2025年5月15日北京到焦作的列车查询结果如下：

高铁车次(G字头)

1. G1587 北京西17:36-焦作22:10(4小时34分)   - 商务座: 2张 ¥1100   - 一等座: 8张 ¥560   - 二等座: 有 ¥349

普通车次(K字头)

1. K473 北京西15:12-焦作00:53(9小时41分)   - 硬卧: 有 ¥251   - 软卧: 1张 ¥93   - 无座: 有 ¥163

2. K269 北京丰台20:47-焦作05:05(8小时18分)   - 硬卧: 无   - 软卧: 无   - 无座: 有 ¥158

建议根据出行时间和预算选择合适的车次。
```

和我用 12306 查询结果一致。

#### 第十步：将查询结果生成可视化网页

自然语言告知 Trae 将上述查询后的结果生成一个静态网页，方便我查看，网页简洁科技风，Trae 执行后会生成一个 HTML 文件，用浏览器打开效果如下所示：

![](img/a1b60fc31d7daeac5cee0441809f20e1.png)

源码如下，可参考：

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;北京到焦作列车时刻表 - 2025年5月15日&lt;/title&gt;
    &lt;style&gt;
        body {
            font-family: &#x27;Segoe UI&#x27;, Arial, sans-serif;
            background-color: #f5f7fa;
            color: #333;
            line-height: 1.6;
            margin: 0;
            padding: 20px;
        }
        .container {
            max-width: 1000px;
            margin: 0 auto;
            background: white;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            padding: 30px;
        }
        h1 {
            color: #2c3e50;
            text-align: center;
            margin-bottom: 30px;
            font-weight: 300;
        }
        .train-type {
            color: #3498db;
            margin: 25px 0 15px;
            font-weight: 500;
            border-bottom: 1px solid #eee;
            padding-bottom: 10px;
        }
        .train-card {
            background: #f8f9fa;
            border-left: 4px solid #3498db;
            padding: 15px;
            margin-bottom: 15px;
            border-radius: 0 4px 4px 0;
        }
        .train-number {
            font-weight: bold;
            color: #2c3e50;
            font-size: 1.1em;
        }
        .train-time {
            color: #7f8c8d;
            margin: 5px 0;
        }
        .train-duration {
            font-size: 0.9em;
            color: #95a5a6;
        }
        .ticket-info {
            margin-top: 10px;
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }
        .ticket {
            background: #e8f4fc;
            padding: 5px 10px;
            border-radius: 4px;
            font-size: 0.9em;
        }
        .price {
            color: #e74c3c;
            font-weight: bold;
        }
        .available {
            color: #27ae60;
        }
        .unavailable {
            color: #95a5a6;
            text-decoration: line-through;
        }
    &lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;container&quot;&gt;
        &lt;h1&gt;北京 → 焦作 列车时刻表&lt;/h1&gt;
        &lt;p style=&quot;text-align: center; color: #7f8c8d;&quot;&gt;2025年5月15日&lt;/p&gt;
        
        &lt;h2 class=&quot;train-type&quot;&gt;高铁车次 (G字头)&lt;/h2&gt;
        
        &lt;div class=&quot;train-card&quot;&gt;
            &lt;div class=&quot;train-number&quot;&gt;G1587&lt;/div&gt;
            &lt;div class=&quot;train-time&quot;&gt;北京西 17:36 → 焦作 22:10&lt;/div&gt;
            &lt;div class=&quot;train-duration&quot;&gt;历时：04:34&lt;/div&gt;
            &lt;div class=&quot;ticket-info&quot;&gt;
                &lt;div class=&quot;ticket&quot;&gt;商务座: &lt;span class=&quot;available&quot;&gt;2张&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥1100&lt;/span&gt;&lt;/div&gt;
                &lt;div class=&quot;ticket&quot;&gt;一等座: &lt;span class=&quot;available&quot;&gt;8张&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥560&lt;/span&gt;&lt;/div&gt;
                &lt;div class=&quot;ticket&quot;&gt;二等座: &lt;span class=&quot;available&quot;&gt;有&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥349&lt;/span&gt;&lt;/div&gt;
            &lt;/div&gt;
        &lt;/div&gt;
        
        &lt;h2 class=&quot;train-type&quot;&gt;普通车次 (K字头)&lt;/h2&gt;
        
        &lt;div class=&quot;train-card&quot;&gt;
            &lt;div class=&quot;train-number&quot;&gt;K473&lt;/div&gt;
            &lt;div class=&quot;train-time&quot;&gt;北京西 15:12 → 焦作 00:53&lt;/div&gt;
            &lt;div class=&quot;train-duration&quot;&gt;历时：09:41&lt;/div&gt;
            &lt;div class=&quot;ticket-info&quot;&gt;
                &lt;div class=&quot;ticket&quot;&gt;硬卧: &lt;span class=&quot;available&quot;&gt;有&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥251&lt;/span&gt;&lt;/div&gt;
                &lt;div class=&quot;ticket&quot;&gt;软卧: &lt;span class=&quot;available&quot;&gt;1张&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥93&lt;/span&gt;&lt;/div&gt;
                &lt;div class=&quot;ticket&quot;&gt;无座: &lt;span class=&quot;available&quot;&gt;有&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥163&lt;/span&gt;&lt;/div&gt;
            &lt;/div&gt;
        &lt;/div&gt;
        
        &lt;div class=&quot;train-card&quot;&gt;
            &lt;div class=&quot;train-number&quot;&gt;K269&lt;/div&gt;
            &lt;div class=&quot;train-time&quot;&gt;北京丰台 20:47 → 焦作 05:05&lt;/div&gt;
            &lt;div class=&quot;train-duration&quot;&gt;历时：08:18&lt;/div&gt;
            &lt;div class=&quot;ticket-info&quot;&gt;
                &lt;div class=&quot;ticket&quot;&gt;硬卧: &lt;span class=&quot;unavailable&quot;&gt;无&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥243&lt;/span&gt;&lt;/div&gt;
                &lt;div class=&quot;ticket&quot;&gt;软卧: &lt;span class=&quot;unavailable&quot;&gt;无&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥91&lt;/span&gt;&lt;/div&gt;
                &lt;div class=&quot;ticket&quot;&gt;无座: &lt;span class=&quot;available&quot;&gt;有&lt;/span&gt; &lt;span class=&quot;price&quot;&gt;¥158&lt;/span&gt;&lt;/div&gt;
            &lt;/div&gt;
        &lt;/div&gt;
    &lt;/div&gt;
&lt;/body&gt;
&lt;/html&gt;
```

2、查询最短时间

```
请使用 12306 mcp，帮我查询 2025 年 5 月 15 号北京-焦作耗时最短列车。
```

Trae 执行后的反馈：

```
2025年5月15日北京到焦作耗时最短的列车是G1587次高铁：

G1587次 北京西17:36-焦作22:10 (历时04:34)- 商务座: 2张 ¥1100- 一等座: 8张 ¥560- 二等座: 有 ¥349

这是北京到焦作最快的高铁车次，全程仅需4小时34分钟。

建议选择二等座或一等座，性价比更高。
```

还有查询中转方案，我就不演示了。

再看下一个案例，你会更加理解我为什么说 Trae 本身就是智能体。

### 二）Trae + flomo 快速实现知识管理

在用 AI 开发项目的过程中，灵感时不时就迸发了，但是很难及时写下来，导致遗失不少。逛了下 GitHub 发现 flomo 有 MCP，刚好可以解决我这个需求，可以随手让 Trae 或者 Cursor 帮我保存灵感

#### 第一步：打开仓库地址

```
https://github.com/chatmcp/mcp-server-flomo
```

下载压缩包解压到桌面。

![](img/dd6e1872979806646017b13496933be6.png)

#### 第二步：用 Trae 或者 Cursor 打开解压后的文件夹

![](img/9a9971a52cfe58bf7d7ec97519a71517.png)

#### 第三步：打开 Trae 的终端

![](img/e1507be7775f7c635335baa410a201c2.png)

#### 第四步：依次执行下述三行代码

```
npm install
npm run build
npm run watch
```

Trae 会执行代码，显示类似下述信息：

```
PS D:\桌面\mcp-server-flomo-main&gt; npm insta

&gt; npm run build

&gt; @chatmcp/mcp-server-flomo@0.0.1 build

[16:44:32] Starting compilation in watch moode...
[16:44:32] Starting compilation in watch mode        4] Found 0 errors. Watching for file 
[16:44:32] Starting compilation in watch mode       34] Found 0 errors. Watching for file 
[16:44:34] Found 0 errors. Watching for file changes.
```

#### 第五步：登录 flomo 官网，找到 API 链接

![](img/00c532272bca958aeefa3b18aed457b7.png)

#### 第六步：打开 Trae 手动配置 MCP

![](img/34ad93564d114f4937036afe4388a573.png)

#### 第七步：将下述代码添加到 MCP 文本框中，即可添加成功

```
{
  &quot;mcpServers&quot;: {
    &quot;flomo&quot;: {
      &quot;command&quot;: &quot;npx&quot;,
      &quot;args&quot;: [
        &quot;-y&quot;,
        &quot;@chatmcp/mcp-server-flomo&quot;
      ],
      &quot;env&quot;: {
        &quot;FLOMO_API_URL&quot;: &quot;这里填写第五步复制的链接&quot;
      }
    }
  }
}
```

#### 第八步：测试使用

```
提示词：

使用 flomo mcp 帮我给金句标签下写个笔记，笔记内容：
flomo mcp 测试 ing……
```

Trae 执行后的反馈：

```
已成功在金句标签下创建笔记，内容为：&quot;flomo mcp 测试 ing……&quot;。

您可以在[flomo网页]查看该笔记。
```

打开 flomo 查看效果：

![](img/40de5916e2c664d7ae8e727945a6edad.png)

成功写入，很不错！后续可以边使用 AI 开发项目，边记录开发过程中的灵感迸发了

## 结尾：

还记得开头小林提到的智能体不只是 Coze 或 GPTs 吗？通过这两个案例，你会发现，真正的智能体就像一位隐形的伙伴——它不仅是代码和算法的组合，更是能理解你的需求、主动解决问题甚至预判你下一步行动的数字生命。

或许下一次，当你面对重复性任务或灵感稍纵即逝时，不妨问自己：如果有一个智能体在此时介入，它会怎么做？

答案可能就在你指尖——与其等待技术成熟，不如现在就尝试拆解一个需求，用 Agent 的视角重新定义问题。毕竟，AI 进化的终点从来不是取代人类，而是让我们更专注成为人类。

这一切只是开始，因为智能体的边界，终将由你的想象力决定。