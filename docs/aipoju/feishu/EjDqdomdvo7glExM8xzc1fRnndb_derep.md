# 智能体认知重构：看清它的真实样貌

> 原文链接：https://drwnsc5veu.feishu.cn/docx/EjDqdomdvo7glExM8xzc1fRnndb

各位好，我是XXX。第八期活动迟迟无人响应，所以我率先尝试。本文是我实际操作后的复盘，也是走访众多线下 AI 从业者后的思考。看法未必完全准确，因为每个人定义不同，但相信你读完会有所启发。

## 一、如何理解智能体

先看看 Agent 这个英文词具体指代什么：

```
动因(指对事态起重要作用的人、事物)；原动力；施事者
(演员、音乐家、运动员、作家等的)代理人；
（化学）剂；
(企业、政治等的)经纪人；
```

从学术角度看，智能体是能在外部环境自主感知、做决定并行动的个体，核心在于通过交互达成特定目标。

日常所说的智能体，常指 Coze、GPTs、Dify 等平台，但这只占很小一部分，我们需要跳出这个狭隘认知。

继续阅读。

### 一）用第一性原理拆解 Agent

智能体的本质：一个具备感知、思考、行动和目标的自主个体。

#### 1、行为与目标的关联

自然界和社会中，有大量个体能够采取行动达成特定目的。

比如：

+ 一个人打算去超市采购；
+ 鸟儿觅食并筑巢；
+ 一台自动清扫设备负责清理地面；
+ 一个人工智能程序下围棋。

共同点：依据环境做抉择，执行动作，达成目标。

据此，可提炼最基础逻辑：

智能体 = 能感知环境、作出决定、采取行动以实现目标的个体。

#### 2、拆解智能体的关键模块

继续拆解定义，可提取智能体的几个关键模块：

##### ① 感知能力（Perception）

接收来自外界的信息输入。

例子：人靠眼睛观察，AI 靠传感器获取数据。

##### ② 内部记忆（Internal State）

拥有记忆或信息处理能力。

决定依据当前感知，再结合过往经验或知识。

##### ③ 抉择机制（Decision-making）

基于感知和内部记忆，决定接下来的动作。

驱动方式可以是规则、算法学习或随机机制。

##### ④ 行动能力（Action）

对外界产生影响，即输出。

比如：移动、说话、操纵物体、下达指令。

##### ⑤ 目标驱动（Goal-oriented）

全部行为围绕单一或多个目标展开。

目标可以是明确的（比如获胜），也可以是笼统的（如维持生存）。

把以上五项组合，就是智能体的核心构造：

```
[环境]
   ↓
[感知] → [内部状态] → [决策] → [行动]
                   ↖_________↓
                          [目标]
```

这是智能体的最小运行模型。

#### 3、几类常见智能体

用这个框架看几种常见类型：

| 形态 | 感知端 | 决策端 | 行动端 | 目标端 |

| --- | --- | --- | --- | --- |

| 人类 | 眼耳等感官 | 脑力思考 | 移动、表达等 | 生存、求知等 |

| 飞禽走兽 | 视觉、嗅觉 | 本能加学习 | 觅食、逃避 | 生存、延续后代 |

| 自动驾驶车 | 摄像头、雷达 | 人工智能算法 | 转向、刹车 | 安全抵达 |

| 游戏 AI | 画面、状态 | 策略模型 | 键鼠操作 | 获胜 |

| 大模型智能体 | 文本输入 | 大模型进行逻辑推理 | 输出文字/调用工具 | 回答疑问、完成任务 |

核心构造高度一致，实现方式各异。

### 二）智能体算不算“套壳”？

智能体形态多样，有人称 Manus 为套壳，实际并非如此。

Manus 属于智能体，在 LLM 基座上做的是和用户直接行为的交互。

国内很火的人工智能开发工具 Trae 也是智能体，Cursor 同样属于此类。

拿 Trae 举例，说明原因。

用前面提到的智能体关键特征来拆解 Trae：

| 关键特征 | 是否具备 |

| --- | --- |

| 感知能力 | 是 |

| 内部记忆 | 是 |

| 抉择机制 | 是 |

| 行动能力 | 是 |

| 目标驱动 | 是 |

#### ① 感知能力（Perception）

Trae 能接收多种输入：

+ 用户输入的文字（疑问、指令等）

+ 多模输入（国内版本暂未开放画面/声音输入，国际版支持）

+ 从外部系统获取数据（具备联网功能）

这就是它的“感知”能力。

#### ② 内部记忆（Internal State）

Trae 让开发者能构建带记忆的应用系统，例如：

+ 维护对话记录（上下文感知）

+ 暂存中间步骤数据

+ 用变量记录状态信息

说明它具备“内部记忆”处理能力。

#### ③ 抉择机制（Decision-making）

Trae 核心是与大语言模型结合，开展推理和决定：

+ 识别用户意图

+ 选定合适工具调用路径

+ 确定输出形式与内容

体现了其“抉择机制”。

#### ④ 行动能力（Action）

Trae 能执行多类操作，例如：

+ 执行开发任务

+ 输出结构化资料或自然语言答复

这就是它的“行动”能力。

#### ⑤ 目标驱动（Goal-oriented）

通过它构建的应用通常都有明确目的，例如：

+ 回答用户疑问

+ 形成报告

所以它是围绕目标展开的系统。

**Trae 是典型的 AI 智能体平台，用于构建和运行各类智能体应用。**

Trae 到底是智能体，还是智能体开发平台？

可以这样理解：

Trae 本身是智能体引擎/框架，既可作为通用智能体运行器，也提供工具和接口供你构建自己的智能体应用。

类比：Python 既是编程语言，也可用来写程序；Unity 既是引擎，也可用来做游戏。

理论部分结束，下面用两个具体案例演示。

## 二、智能体实战演示

### 一）Trae + 12306 车次监控

#### 第一步：访问以下链接地址

```
https://github.com/Joooook/12306-mcp
```

#### 第二步：获取压缩包

![](img/2feab547f29b4cdf13abccfb55fdd25f.png)

压缩包到手后，可看看这个 MCP 有什么功能：

##### 1、站点编码查询

+ mcp_get_station_code_of_city：根据城市全称获取对应的站点编码

+ mcp_get_station_code_by_name：根据站点全称获取对应的站点编码

+ mcp_get_stations_code_in_city：获取某个城市下所有车站的站点编码

+ mcp_get_station_by_telecode：通过电报码查询车站详情

##### 2、票务查询功能

+ mcp_get_tickets：根据日期、出发站和到达站查询票务信息

+ 可按车次类型筛选（如高铁（G）、动车（D）、快速（K）、特快（T）、直达（Z）等）

+ 显示票价、余票数量等完整信息

##### 3、列车沿途站点信息查询

+ mcp_get_train_route_stations：查询某个车次的全部沿途站点详情

+ 提供各站点到达、出发及停留时刻等数据

#### 第三步：将归档文件解压到桌面

#### 第四步：打开已解压的文件目录，键入 cmd 打开命令行窗口

![](img/e6062b0c20f330e54fb73f83c84dbc3b.png)

#### 第五步：顺序运行下述三条指令

```
npm i
npm run build
node ./build/index.js
```

Trae 运行完毕后的效果如下：

```
D:桌面\12306-mcp-main&gt;npm i
added 95 packages, and audited 96 packages in 9s
looking for funding18 packages arerun npm fundfor details
found 0 vulnerabilities
D:\面\12306-mcp-main&gt;npm run build
12306-mcp@0.2.4 buildtsc
D:桌面\12306-mcp-main&gt;node ./build/index. js12306 MCP Server running on stdio @Joooook
```

注意：请事先安装好 Node 运行环境。

#### 第六步：启动 Trae，进入手动 MCP 配置

![](img/53d609b43c0d0b6cbf5327d4328ed6b6.png)

#### 第七步：将下述代码粘贴到 MCP 配置输入框中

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

#### 第八步：设置完成

![](img/9af6fb303cab37b16278e9d997d6291a.png)

#### 第九步：试用

1、车次信息查询

```
请使用 12306 mcp，帮我查询2025年5月15日，北京-焦作的所有列车信息
```

Trae 响应如下：

```
2025年5月15日北京到焦作的列车查询结果如下：

高铁车次(G字头)

1. G1587 北京西17:36-焦作22:10(4小时34分)   - 商务座: 2张 ¥1100   - 一等座: 8张 ¥560   - 二等座: 有 ¥349

普通车次(K字头)

1. K473 北京西15:12-焦作00:53(9小时41分)   - 硬卧: 有 ¥251   - 软卧: 1张 ¥93   - 无座: 有 ¥163

2. K269 北京丰台20:47-焦作05:05(8小时18分)   - 硬卧: 无   - 软卧: 无   - 无座: 有 ¥158

建议根据出行时间和预算选择合适的车次。
```

与我在 12306 上的查询结果一致。

#### 第十步：将查询结果输出静态页面

用自然语言告诉 Trae，把查询结果输出一个静态页面，方便查看，风格简洁科技。Trae 运行后生成网页文件，在浏览器里查看呈现如下：

![](img/a1b60fc31d7daeac5cee0441809f20e1.png)

示例代码如下，供参考：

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

2、极速查询方案

```
请使用 12306 mcp，帮我查询 2025 年 5 月 15 号北京-焦作耗时最短列车。
```

Trae 运行后返回的反馈：

```
2025年5月15日北京到焦作耗时最短的列车是G1587次高铁：

G1587次 北京西17:36-焦作22:10 (历时04:34)- 商务座: 2张 ¥1100- 一等座: 8张 ¥560- 二等座: 有 ¥349

这是北京到焦作最快的高铁车次，全程仅需4小时34分钟。

建议选择二等座或一等座，性价比更高。
```

至于查询中转方案，这里就不再赘述。接下来的案例会让你更深刻体会到，为什么我说 Trae 本身就是一个智能体。

### 二）Trae + flomo，打造灵感知识库

在用 AI 辅助开发项目时，灵感常常稍纵即逝，一不留神就丢失了。我在 GitHub 上逛了一圈，发现 flomo 提供了 MCP 接口，正好能满足这个需求，于是可以让 Trae 或 Cursor 随手把灵感记录保存下来。

#### 第一步：获取项目仓库地址

```
https://github.com/chatmcp/mcp-server-flomo
```

下载压缩包并解压到桌面。

![](img/dd6e1872979806646017b13496933be6.png)

#### 第二步：用 Trae 或 Cursor 打开解压后的目录

![](img/9a9971a52cfe58bf7d7ec97519a71517.png)

#### 第三步：启动 Trae 终端面板

![](img/e1507be7775f7c635335baa410a201c2.png)

#### 第四步：依次运行以下三条命令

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

#### 第五步：登录 flomo 官网，获取 API 接口地址

![](img/00c532272bca958aeefa3b18aed457b7.png)

#### 第六步：在 Trae 中手动配置 MCP

![](img/34ad93564d114f4937036afe4388a573.png)

#### 第七步：把以下代码粘贴进 MCP 配置框，完成添加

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

#### 第八步：实际测试使用

```
提示词：

使用 flomo mcp 帮我给金句标签下写个笔记，笔记内容：
flomo mcp 测试 ing……
```

Trae 执行完毕后的反馈：

```
已成功在金句标签下创建笔记，内容为：&quot;flomo mcp 测试 ing……&quot;。

您可以在[flomo网页]查看该笔记。
```

打开 flomo 查看写入结果：

![](img/40de5916e2c664d7ae8e727945a6edad.png)

写入成功，效果不错！以后可以在 AI 辅助开发项目的同时，随手记录开发过程中的灵感闪现。

## 结尾：

还记着开头提到的观点吗？智能体远不止是 Coze 或 GPTs 这种工具。结合前面两个案例不难看出，真正的智能体更像一位隐形的合作伙伴——它不只是代码与算法的堆砌，更能听懂你的需求、主动解决问题，甚至提前预判你的下一步动作，是一个真正意义上的数字生命体。

下次当你被重复性工作困扰，或灵感即将消逝时，不妨自问：如果此刻有一个智能体介入，它会如何应对？

答案或许就在你指尖。与其坐等技术成熟，不如现在就着手拆解一个需求，用 Agent 的思维重新定义问题。毕竟，AI 演进的终点从来不是替代人类，而是让我们能更专注于做回“人”本身。

这仅仅是个开端，智能体的边界，最终将由你的想象力来划定。
