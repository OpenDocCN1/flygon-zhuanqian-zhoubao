# n8n 入门：手把手搭建你的第一个 AI 工作流

> 来源：[https://rvfdqgohv5q.feishu.cn/docx/A4f8dnq3noQV0QxXF39cltxVnDb](https://rvfdqgohv5q.feishu.cn/docx/A4f8dnq3noQV0QxXF39cltxVnDb)

## 引言：聊天型 AI 与智能 Agent 的核心差异

提到 DeepSeek 这类聊天 AI，大部分人都很熟悉。在官网输入问题，它就能给出答复。

![](img/a5395a737814173f8baa6902c6859d39.png)

但今天要介绍的 **AI Agent**，跟单纯的问答模式完全不同。

### 怎么理解 AI 的进化？

在正式动手前，先建立一个关键思维框架：能力边界识别法。

>

> **设想两种场景：**

+   普通对话 AI：你问“今天天气怎么样”，它返回天气信息

+   AI Agent：你说“帮我安排周末出行”，它会：

+   查询天气预报

+   推荐合适目的地

+   查找交通情况

+   甚至帮你预订酒店

普通对话 AI 是信息检索工具，而 AI Agent 更像一个**既会独立思考又能主动行动的智能助手**——你只需要下达目标，后续的规划与执行它会自行完成。

这种差异的核心在于：

+   普通对话 AI = 单点能力

+   AI Agent = 能力组合 + 自主决策

> **思维总结**

> **设计任何智能系统时，首先要自问：这个系统是要给出答案，还是要完成任务？**

> 这套思路同样适用于所有自动化场景的设计。

![](img/73f9539ffda44c523287c94b4822f9c0.png)

[iphone通过n8n工作流控制飞书日历.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/YlnebXqvSo7ga7xQFeWcXqmln2f)

## 一、AI Agent 是什么？

### 一）核心概念

AI Agent 是一种能够感知环境、自主决策并执行任务的智能系统。

想要搞懂 Agent，可以用一个思维模型来拆解：

**LOOP 思维模型**

```
Agent = Loop (LLM + Tools + Context + Memory)
```

这不是一成不变的公式，而是一套系统设计思维：

+   **LLM（大语言模型）**：Agent 的“大脑”，负责理解和决策

+   **Tools（工具）**：Agent 的“手脚”，负责执行具体任务

+   **Context（上下文）**：Agent 的“视野”，用于掌握当前状况

+   **Memory（记忆）**：Agent 的“经验”，用于留存历史信息

💡 几乎所有智能系统都能用这四个维度来拆解。比如：

+   自动驾驶汽车：传感器(Context) + AI模型(LLM) + 控制系统(Tools) + 行驶记录(Memory)

+   智能客服：对话上下文(Context) + 语言模型(LLM) + 业务 API(Tools) + 历史会话(Memory)

> 小提示：即使现在还不完全明白，也没关系，跟着后面的实操会逐渐清晰。

### 二）Agent 与普通对话 AI 的能力对比

跟普通对话 AI 相比，最大的不同体现在下表：

| 对比项 | 普通对话 AI | 智能 Agent |

| --- | --- | --- |

| **回应模式** | 被动作答 | 主动行动 |

| **处理深度** | 单轮问答 | 多步规划 |

| **决策方式** | 固定流程 | 动态决策 |

| **能力范围** | 单一功能 | 调用外部工具 |

**选型建议：**

+   **简单问答场景**：选普通对话 AI → 成本更低、响应更快

+   **复杂任务场景**：选 AI Agent → 自主性更强、能力更全面

+   **混合场景**：先用普通对话 AI 判断意图，把复杂任务转交给 Agent 处理

## 二、创建你的第一个 AI Agent

### 模块化设计思维

> **动手之前**，先养成一个关键思维：模块化设计。

>

#### 三层架构思维

1.  **触发层**：怎么启动？（聊天/Webhook/定时）

1.  **处理层**：怎么思考？（LLM + Memory）

1.  **执行层**：怎么行动？（Tools）

> 这种分层思路能让你：

+   随时更换任意一层，互不影响

+   快速定位问题所在的层级

+   复用已有模块，快速搭建新系统

### 一）Step 1：添加 AI Agent 节点

1.  打开 n8n 编辑画布

1.  点击“添加节点”按钮（+ 号）

1.  在搜索框输入“**AI Agent**”

1.  选择 **AI Agent** 节点

![](img/294d29e0a2b891048f73ce6b2fa91a87.png)

AI Agent 节点自带一个聊天触发器，这意味着你可以直接通过聊天界面与它交互。

![](img/47c837c42125b7ecee87e8fcf9bd180c.png)

### 二）Step 2：搞懂 Agent 的三个连接点

AI Agent 节点下方有三个连接点（+ 号）：

1.  **左侧：Chat Model**

+   Agent 的“大脑”

+   决定 AI 的智能水平

1.  **中间：Memory**

+   Agent 的“记忆库”

+   让 AI 记住对话历史

1.  **右侧：Tools**

+   Agent 的“工具箱”

+   赋予 AI 执行能力

### 从“配置节点”到“设计系统”

>

> ❌ **传统思维**：我要配置这三个连接点

> ✅ **系统思维**：我要设计一个具备特定能力的智能系统

>

> 每个连接点不是孤立的配置项，而是系统能力的一个维度：

+   Chat Model 决定**理解能力**

+   Memory 决定**连续性**

+   Tools 决定**执行范围**

### 三）Step 3：接入 Chat Model

点击左侧 **Chat Model** 连接点后，会弹出很多 AI 模型供你挑选。

![](img/d87e1fe57cc6b395c7414f4b6f2c21dd.png)

你可以把平时常用的 AI 模型接入到 AI Agent。这里以大家最熟悉的 DeepSeek 为例。

> 选模型不是“越强越好”，而是“适合最好”。就像选工具要看场景，大杀器不一定适合细活。

**首次配置 DeepSeek：**

1.  选择 DeepSeek 后，需要创建一个凭证

1.  点击 "Create new credential"

![](img/e59a954e3dde2779e563cbf686468c22.png)

1.  [输入你的 DeepSeek API Key](https://platform.deepseek.com/)（可在 DeepSeek 开放平台获取）

![](img/6530cbf60a6b0a7180fc45f8c8b4613a.png)

![](img/6842d1141c77bf384c459dbeb0e36e59.png)

![](img/fd4f651014b8aa4d5ce13c929eae9493.png)

1.  保存凭证

![](img/ce03ef1acc625de7317587587d50e6bf.png)

![](img/6f7e667d2c571d591c9b1a272a6a4470.png)

配置完成后，DeepSeek 提供两个模型选项：

![](img/b816e41df0d6b525fc860c6757755442.png)

+   DeepSeek Chat (v3)：通用对话模型，响应速度快，适合日常聊天

+   DeepSeek Reasoner (R1)：最新的深度推理模型，擅长复杂逻辑推理

做第一个 Agent，选 Chat 模型就足够了。

### 四）Step 4：跑通基础对话

1.  点击 "Open chat" 运行工作流

![](img/bb97be09dd898569eca7e04472d6c193.png)

1.  在聊天界面输入："Hello"

1.  观察 AI 的回复

![](img/c8bfe11125438bc5e424518aa51ea4bc.png)

**问题发现**：AI 回复的是英文，但我们更希望它能用中文交流。

### 问题分析与解决

> 针对 AI 回复英文的问题，可以用**问题分析三步法**：

1.  **现象识别**：AI 能正常工作，但语言不符合预期

1.  **原因推断**：缺少语言偏好设置

1.  **解决方案**：添加系统提示词，指定使用中文

> 这个思维方法可以应用到任何调试场景。

## 三、优化 Agent：添加系统提示词

### 一）设置系统消息

1.  双击 AI Agent 节点

1.  点击底部的 "Add Option"

1.  选择 "System Message"

![](img/0a9ccc32504a0054393fc87ddd6b641a.png)

1.  输入系统提示词：

![](img/bd137ad042a6fe3b598436665587a935.png)

```
你是一个友好的AI助手，请注意以下要求：
1. 始终使用中文回复用户
2. 保持专业但不失亲切的语气
3. 回答要简洁明了，避免冗长
4. 如果不确定答案，请诚实告知
```

### 二）再次测试

输入 "Hello"，这次 AI 会用中文回复了！

![](img/15c2432a21f3ada6fe7f8477b59798b0.png)

## 四、发现问题：记忆功能缺失

### 一）记忆测试实验

> **第一轮对话：**

+   用户："香蕉的英文怎么说？"

+   AI："香蕉的英文是 banana"

> **第二轮对话：**

+   用户："我刚刚问你的是什么？"

+   AI："您好！您之前并没有向我提问过任何问题，这是我们对话的开始。请问现在有什么我可以帮助您的吗？"

![](img/3437288580aed002fb49b1eac57beec5.png)

### 二）问题分析

**AI 看起来很“傻”**，但这并非 AI 本身的问题，而是我们还没给它配置记忆功能。对它而言，每次对话都是从头开始。

### 理解Session管理的本质

> AI Agent 完全记不住上下文，本质是 **Session 管理**的概念。**Session 管理**不仅仅是技术概念，更是一种**状态管理思维。**

>

> **简单来说：** Session 让 AI Agent 记住正在进行的对话上下文。没有它，AI 只能接受单个提示并独立回答，完全不知道过去的对话发生了什么。

**生活类比理解**

+   **没有 Session**：就像每次去银行，柜员都不认识你

+   **有 Session**：就像你的专属客户经理，记得之前的沟通

**Session 的工作原理**

```
用户A的对话 → Session ID: user_a_001 → 独立的记忆空间
用户B的对话 → Session ID: user_b_001 → 独立的记忆空间
```

> Session 设计要考虑三个维度：

1.  **隔离性**：不同用户/场景的数据互不干扰

1.  **持续性**：记忆保持多久

1.  **容量性**：记忆多少内容

![](img/dac4a485496099c813773c8bf57e09a3.png)

![](img/ba6431fb9f56be0bee44ffafdb0af0fb.png)

![](img/b14b52dbea0e66e656700ca3c60f5b36.png)

[session_管理演示.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/A2QibJWE8oewLwxFSUMcxOtZnLc)

## 五、添加记忆功能

### 一）Step 1：理解记忆的重要性

> 记忆让 AI Agent 能够：

+   记住用户偏好

+   追踪任务进度

+   维持上下文连贯

+   实现多轮对话

### 二）Step 2：配置记忆节点

点击 AI Agent 右侧的连接点，你会看到 n8n 提供了多种记忆存储方式。

![](img/b051c8f8d1cc8c8ae6a16fcbff2291e2.png)

**存储方案对比：**

| 存储方式 | 适用场景 | 优点 | 缺点 |

| --- | --- | --- | --- |

| **Simple Memory** | 测试/开发 | 零配置 | 重启失效 |

| **Redis** | 高并发场景 | 速度快 | 需要维护 |

| **MongoDB** | 复杂数据 | 灵活性高 | 配置复杂 |

| **PostgreSQL** | 企业应用 | 可靠性强 | 资源占用大 |

选存储方案时，遵循**渐进式升级原则**：

1.  开始用最简单的（Simple Memory）

1.  遇到限制时再升级

1.  不要过度设计

**对于我们的第一个 Agent**，选择 Simple Memory 就足够了。

> Simple Memory 的特点：

+   ✅ **零配置**：不需要设置任何数据库或外部服务

+   ✅ **即插即用**：选择后立即可用

+   ✅ **适合学习**：最适合新手理解记忆功能的作用

+   ⚠️ **临时存储**：记忆只在当前会话有效，重启 n8n 后会清空

+   ⚠️ **单机限制**：不适合生产环境或多实例部署

选择 Simple Memory 后，你可以设置：

+   Context Window Size: 10（记住最近 10 轮对话）

+   **Session ID**：可选，用于区分不同用户的对话（对于 chat 触发器来说，默认是 {{ $json.sessionId }}）

![](img/7793ac1896aca2d218d09b320c4d4187.png)

> **进阶提示**：在后续章节中，我们会详细介绍如何使用数据库存储记忆，实现跨会话、跨设备的持久化对话记录。

### 三）Step 3：验证记忆功能

重复之前的测试：

+   问："钢铁侠的英文怎么说？"

>

+   再问："我刚刚问你的是什么？"

+   AI 现在能正确回答："你刚刚问的是：'钢铁侠的英文怎么说？'"

![](img/32ade5f614514b7a07f6efec313131de.png)

现在我们的 Agent 已经有了大脑（Chat Model）和记忆（Memory），接下来该给它装上手脚了——工具系统！

## 六、添加工具能力

### 一）为什么需要工具？

想象一下，如果你只能说话但不能动手，会是什么感觉？这就是纯对话 AI 的困境。

**能力进化路径**

```
纯对话AI = 知识渊博的书呆子
     ↓
配备工具的Agent = 全能助手
```

> 配备工具的 Agent = 全能助手

+   🔍 搜索最新信息

+   📁 读写各种文件

+   📧 发送邮件通知

+   🌐 调用第三方 API

+   🧮 执行复杂计算

+   📅 管理日程安排

+   🗺️ 查询地理信息

> 工具选择遵循**最小必要原则**：

+   不是工具越多越好

+   每个工具都要有明确用途

+   避免功能重叠

工具就像给 AI 装上了“手脚”，让它从只会聊天的机器人进化成真正的智能助手！

### 二）打造智能日程管家

很多朋友对 **n8n + 飞书** 的组合很感兴趣，那咱们就来搞个实用的——智能日程助手！

#### 1、我们的目标很简单但很强大

1.  **听懂人话** - "明天下午 2 点开会"这种自然语言

1.  **主动查询** - 自己去看看日历有什么安排

1.  **智能创建** - 根据需求创建新日程

1.  **贴心服务** - 查天气、找地点，一条龙服务

#### 2、技术栈选择

+   **n8n** - 工作流编排平台

+   **飞书日历** - 日程管理载体

+   n8n-nodes-feishu-lite - 社区贡献的飞书节点包

### 三）工具配置

既然要做就做全套！我们一次性配置 4 个核心工具，把日历管理完全交给 AI Agent。

![](img/e8cc570fcbe121d7dbab12dba1ac60a5.png)

> 点击 [工作流文件下载区](https://dcn0h1uoszk5.feishu.cn/wiki/UYodwHpw5i0CIBkfkZocPlpgnvc)下载现成的工作流模板，

> 跟着课程一步步实践，事半功倍！

#### 1、开通权限

首先我们需要将日历相关的权限都开通。

##### 1）批量导入权限

```
{
  &quot;scopes&quot;: {
    &quot;tenant&quot;: [
      &quot;calendar:calendar&quot;,
      &quot;calendar:calendar.acl:create&quot;,
      &quot;calendar:calendar.acl:delete&quot;,
      &quot;calendar:calendar.acl:read&quot;,
      &quot;calendar:calendar:create&quot;,
      &quot;calendar:calendar:delete&quot;,
      &quot;calendar:calendar:read&quot;,
      &quot;calendar:calendar:readonly&quot;,
      &quot;calendar:calendar:subscribe&quot;,
      &quot;calendar:calendar:update&quot;
    ],
    &quot;user&quot;: []
  }
}
```

![](img/bbe98a6b42a2e2057af3e583b41b323d.png)

核对无误后，点击“申请开通”按钮。

![](img/eb3b2f92616f0f211d2cd41129d1e976.png)

接着，前往“应用能力”模块，接入机器人功能——这是后续调用日历接口的必要前置条件。

![](img/030a6181a9641e53578d99e35ce4f2a7.png)

3）将应用发布上线

![](img/e9aa087eb8c56b2cc2fc8b55c4f2ea72.png)

![](img/9974579c491c01ffefdd39de67c2cfd0.png)

#### 2、创建共享日历

##### 1）执行共享日历

日历操作以应用身份进行，因此首要步骤是由应用新建一个共享日历；图中右侧显示的 calendar_id 即为后续要操作的目标日历标识。

![](img/1cfad375bce363dc11dec916e9642a96.png)

在提供的工作流里，点击“Debug”调试节点，即可自动生成该日历。

![](img/1d2f5007ec101224fa472a4c8d7c97fc.png)

##### 2）订阅协同日历

新增的日历默认不会直接显示，需要手动搜索并完成订阅。

![](img/6df813e3eca6a808528a4f15527b06a7.png)

![](img/3267330fe38f996a29e4c5e30c9cc576.png)

##### 3）写入日历ID

获取到日历 ID 后（例如 feishu.cn_THo6DIl6PNDkqfCXxWJYUd@group.calendar.feishu.cn），将其复制并粘贴到日历配置节点中。

![](img/31f93f42946e70d1ca93c4481363ebc7.png)

![](img/110cd9f0c577ec137916edaaa1dd97cf.png)

#### 3、检索单条日程

```
节点类型：Calendar:get
功能：根据事件ID获取具体日程详情
应用场景：用户问&quot;我明天上午的会议是什么内容？&quot;
```

#### 4、新增日程

```
节点类型：CreateEvent
功能：创建新的日程安排
应用场景：用户说&quot;记录一下，后天下午3点产品评审&quot;
```

![](img/10258a45bbaf037e802af789fbb6c87a.png)

![](img/a06c2ab36a1e8cdfcdd7e45567925d80.png)

#### 5、拉取日程列表

```
节点类型：ListEvents
功能：批量获取某时间段的所有日程
应用场景：用户问&quot;我这周都有什么安排？&quot;
```

![](img/ed63b24f70b4c81d3cf023a1a6eca7ec.png)

#### 6、移除日程

```
节点类型：DeleteEvents  
功能：根据事件ID删除指定日程(这个ID有大模型自己识别)
应用场景：用户说&quot;取消后天下午的产品评审&quot;
```

![](img/f9ae7ac0cfcfa600531a64bcbc055211.png)

![](img/6493834fc48e2912a2a041a607a00a9c.png)

## 模型自动定义参数是什么？

>

> 简单来说，该功能让 **AI 模型自动识别并填充参数**，无需人工逐一指定。

>

### 运作机制

> 勾选这个选项后：

1.  **上下文剖析** - 模型结合用户输入与历史对话进行分析

1.  **语义推断参数** - 基于语义理解，推算出所需的参数值

1.  **自动填充** - 无需人工干预，AI 直接给出正确数值

##### 1）常规操作

```
用户：&quot;删除明天的会议&quot;
你需要：1. 先查询明天的日程
       2. 找到会议的event_id 
       3. 手动传递event_id给删除工具
```

##### 2）AI 自动模式

```
用户：&quot;删除明天的会议&quot; 
AI自动：1. 理解&quot;明天的会议&quot;指什么
       2. 在已知的日程中找到对应的event_id
       3. 自动填写到event_id参数中
```

##### 3）真实案例演示

**用户输入**："取消后天下午的产品评审"

**AI 的智能推理链路**：

1.  🔍 **意图识别**：确认用户要删除的是“后天下午的产品评审”

1.  📋 **上下文检索**：在先前 ListEvents 的返回结果中查找

1.  🎯 **精准匹配**：定位到 summary 字段包含“产品评审”且时间在后天下午的日程

1.  🔑 **ID 提取**：自动获取该事件的 event_id

1.  ✅ **执行删除**：使用提取的 ID 调用 DeleteEvents 接口

### 四）新建日程常见陷阱与应对

新建日程表面简单，实际细节繁多，易踩坑：

#### 1、请求体结构复杂

飞书 CreateEvent 所需的 JSON 如下：

```
{
  &quot;summary&quot;: &quot;会议标题&quot;,
  &quot;description&quot;: &quot;详细描述&quot;, 
  &quot;need_notification&quot;: false,
  &quot;start_time&quot;: {
    &quot;timestamp&quot;: &quot;1754838000&quot;,
    &quot;timezone&quot;: &quot;Asia/Shanghai&quot;
  },
  &quot;end_time&quot;: {
    &quot;timestamp&quot;: &quot;1754841600&quot;,
    &quot;timezone&quot;: &quot;Asia/Shanghai&quot;
  }
}
```

把 CreateEvent 的“请求体”切换到手动填写模式，并用表达式赋值。

![](img/c4bbc097db492f5f619a1993d167d9f4.png)

#### 2、AI 自动构造参数的难点

难点在于：如何让 AI 把“明天下午 2 点开会”这类自然表达，转成标准时间戳？

**破解之法：设计精巧的提示词**

```
当用户要求创建日程时，请按照以下JSON格式构造：
- timestamp必须是字符串格式的Unix时间戳（秒级）
- 基于当前时间 {{ $now }} 计算相对时间
- 如果只说开始时间，默认持续1小时
- timezone固定为&quot;Asia/Shanghai&quot;
```

### 五）进阶体验：天气与地图让助手更懂你

仅靠日程管理还不够，真正的智能助手应当能提供基于场景的增值服务！

#### 1、情境化思维模型

1.  **核心任务**：用户到底想完成什么？

1.  **辅助信息**：哪些数据有助于决策？

1.  **延伸价值**：能额外提供哪些贴心建议？

#### 2、应用场景举例

##### 1）场景一：具备天气感知的出差安排

**用户说**："明天上午 9 点去上海出差"

**助手思考路径**：

1.  📅 新建“上海出差”日程

1.  🌦️ 查询上海明天天气状况

1.  💡 针对天气给出出行建议

**最终生成的日程描述**：

```
上海出差
📍 地点：上海市
🌤️ 天气：小雨转多云，15-22°C  
💡 建议：记得带伞，建议穿长袖
🚗 交通：建议提前15分钟出发
```

##### 2）场景二：地点信息智能补全

**用户说**："下周一下午 3 点在国贸开会"

**助手处理流程**：

1.  📍 搜索“国贸”的精确位置

1.  🛣️ 返回详细地址与交通方案

1.  ⏰ 根据距离建议合适的出发时间

#### 3、技术落地：借助高德地图 MCP

高德地图 Endpoint 配置示例：

```
SSE：https://mcp.amap.com/sse?key=你的高德API密钥
HTTP Streamable：https://mcp.amap.com/mcp?key=你的高德API密钥
```

![](img/92688fa186ea8dc8a5783cf64f6cc982.png)

![](img/d1b1c161367f79a908fcbbfb99927de2.png)

高德 API 密钥申请页面：https://console.amap.com/dev/key/app

![](img/6661b7abead03cd0e3da87868ff31d1a.png)

![](img/d70817af9bcf80a538171c4bc4b8235c.png)

![](img/73e7cddfc0fab49dfab5dd8eee3ed399.png)

🎉 恭喜！智能日程助手功能现已完备。不过，目前它仅能在 n8n 界面中使用……

## 七、突破聊天界限：用 Webhook 开放你的 AI Agent

![](img/83bab7fa81b2a875faf77f1187e9376b.png)

### 一、现状剖析：限制与突破

我们的智能日程助理目前有一个明显短板：

> **现状**：

+   ✅ 功能齐全 - 支持日程查询、创建、删除

+   ✅ 交互智能 - 能够理解自然表达指令

+   ❌ **使用局限** - 仅能在 n8n 的聊天界面中操作

+   ❌ **场景单一** - 无法接入其他应用程序

> **突破路径**：

> 借助 Webhook 进行改造，把 AI Agent 从“内部工具”转型为“开放服务”！

### 二、Webhook 改造：三步走方案

#### 1、架构思维转换

```
聊天模式 → API服务模式
```

这种转换为系统带来：

+   **可访问性**：任意平台均可调用

+   **可集成性**：能够融入现有系统

+   **可扩展性**：支持多样化触发方式

#### 2、具体改造步骤

##### 1）Step 1：更换触发器

**原触发方式**：

```
Chat Trigger → 只能在n8n界面交互
```

**改造后的触发方式**：

```
Webhook → 可以从任何地方调用
```

**操作要点**：

1.  删除 "When chat message received" 节点

1.  添加 "Webhook"节点

1.  将 HTTP 方法设置为 POST

1.  获取 Webhook 链接

##### 2）Step 2：优化数据流

**原数据结构**：

```
// Chat Trigger 输出
{
  &quot;chatInput&quot;: &quot;明天下午2点开会&quot;,
  &quot;sessionId&quot;: &quot;abc123&quot;
}
```

**Webhook 数据结构**：

```
// Webhook 接收
{
  &quot;content&quot;: &quot;明天下午2点开会&quot;,
  &quot;device&quot;: &quot;xxx&#x27;s 的 Iphone&quot;
}
```

![](img/73fb8a93a41c09504b00aa044b52d5dc.png)

**Edit Fields 节点调整**：

```
// 修改数据映射
{
  &quot;calendar_id&quot;: &quot;feishu.cn_NI8AGnpzHwTHwcXLtzcX7c@group.calendar.feishu.cn&quot;,
  &quot;content&quot;: &quot;{{ $json.body.content }}&quot;,
  &quot;session_id&quot;: &quot;{{ $json.body.device }}&quot;
}
```

![](img/7d5143b00d7ca6d7da8d0142076187ac.png)

##### 3）Step 3：增加响应机制

在工作流末端添加 Respond to Webhook 节点，配置好返回内容格式。

![](img/62e05f3606b96e2096192f225b170d47.png)

### 三、iPhone 快捷指令集成

**来点更酷的！利用 iPhone 快捷指令打造语音控制的日程助手。**

#### 1、Step 1：加入语音识别

**操作**：搜索并添加“听写文本”

+   **作用**：把语音转成文字

+   **配置**：

+   默认语言：中文（简体）

+   提示语：“请说出您的日程安排指令”

+   停止听写：自动

![](img/ff66b993c2826f5ac35ecb774cf4d6fd.png)

![](img/92e60b6c156c311a820732befb32231c.png)

![](img/ebed7464aa9ef56c740ec8925326b901.png)

#### 2、Step 2：设置 Webhook 地址

**操作**：搜索并添加"URL"

+   **URL 填写**：https://your-n8n-instance.com/webhook/calendar-assistant

+   **说明**：这就是你的 n8n 工作流 Webhook 地址

![](img/3c83de0600c48e7604aae506df12b288.png)

![](img/760db4ebfcaeae55d81fc9066323d6ac.png)

#### 3、Step 3：发送 HTTP 请求

**操作**：搜索并添加"获取 URL 内容"

+   **HTTP 方法**：POST

+   **请求体格式**：JSON

+   **请求体内容**：

```
{
  &quot;content&quot;: &quot;[听写的文本]&quot;,
  &quot;device&quot;: &quot;[设备详细信息]&quot;
}
```

![](img/e60eee091223fb919b84ba4f62a5aeba.png)

![](img/fa8351321174e0130978f6ec6c93dff9.png)

![](img/a5079681586786c2aee44455f79ad67e.png)

#### 4、Step 4：语音播报

**操作**：搜索并添加"朗读文本"

+   **朗读内容**：[获取的 URL 内容]

+   **语音设置**：选择喜欢的中文语音

+   **语速**：按个人喜好调节

![](img/8630ef211064b289e306727d41057167.png)

![](img/044563875fac5a13332a497ac2ea119d.png)

#### 5、Step 5：完成配置

**点击“完成”，为快捷指令命名：“智能日程助手”**

![](img/0486c1badf4a7e7182b44e7dc29bc686.png)

> 还需要说明一点，当前这个 Webhook 在公网上处于“裸奔”状态，只要链接泄露，任何人都能调用，安全性堪忧。

>

> 后续在安全性与凭证部分，会介绍如何保护 Webhook。

### 四、完整的 iPhone 快捷指令流程

> 🎤 用户开口说话

> ↓

> 📝 听写文本（语音转文字）

> ↓

> 🌐 获取 URL 内容（发送到 n8n）

> ↓

> 🤖 n8n 处理（AI Agent 执行）

> ↓

> 📱 返回结果

> ↓

> 🔊 朗读文本（文字转语音）

## 写在最后

技术的最终目的从来不是炫耀复杂度，而是把复杂的事情简化。当 AI Agent 能读懂“帮我安排周末出行”这类模糊表达，并独立完成整个规划时，我们看到的不只是技术进步，更是人机交互模式的根本变革。

未来到来，不是缓慢演进，而是量变引发质变。

你手里握着的这套 AI Agent 技能，不仅是编程技巧，更是通往未来的钥匙。在这个 AI 重塑一切的时代，掌握 Agent 思维模式的人，将站在变革的最前沿。

你，准备好迎接智能化未来了吗？
