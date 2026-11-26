# 一天搞定：AI 开发家居物品过期管理小程序

你好，我是元Coding 创始人小林。

你家里是不是也囤了不少货，却总记不清哪样东西快到期了？明明整理过，还是因为错过保质期，让好好的东西白白浪费。

最近有个客户找上我，希望能做一款软件，把家中所有物品的过期日期汇总成一张清单，并用红黄绿三色直观标注：绿色代表安全、黄色代表即将过期、红色代表已经失效。不用凭记忆、不用翻箱倒柜，一眼就能知道哪些还能用、哪些要尽快处理，既减少浪费，也更踏实。

团队评估后决定接单，报价也在客户可接受范围内。

顺便分享一个接单小技巧：定价不能只看技术复杂度，还要结合客户预算来定。有些需求本身并不复杂，但如果客户预算充足、愿意付费，单子一样值得接。

比如这个小程序，一天就完成了开发。下面是脱敏后的演示效果：

![](img/178a5428f8d9149d2881d6b9afd64b92.png)

[aa6b581cc0e8481a6afbf989e48a96e2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XlOab14KVoK3cnx3ZC4cFWI8nph)

第一期核心功能已经上线：前后端已打通，数据存储在云端，支持物品的新增、删除、修改和查询。后续功能是否继续开发，取决于客户是否追加预算启动二期。

接下来，我把开发过程中的一些经验和思考分享给大家，希望能带来启发。

# 一、基于 Agent 的需求分析

需求文档由 Agent GenFlow 2.0 生成。这个系统可以并行调用一百多个专家智能体，将传统编写产品需求文档时花费在信息搜集、竞品对比、功能拆解、图表绘制上的时间，从数小时缩短至三分钟左右。

![](img/80c3c81c9c919df40a9dd31dfd50a12c.png)

## 一）生成需求文档

```
请为我规划一款个人物品过期提醒的微信小程序，输出功能清单和详细的需求 PRD 文档
```

![](img/6a08b46ba0c6f858082e595f0d7321a7.png)

功能清单详细列出了小程序的主要模块和子功能，PRD 文档则涵盖完整的产品需求描述、用户操作流程、数据字段等细节。

文档内容比较详尽，供大家参考。

```
# **个人物品过期提醒小程序PRD文档**

## **一、文档信息区**

### 1.1 标题  
个人物品过期提醒小程序V1.0产品需求文档（PRD）

### 1.2 编号  
PRD-2024-EXPIRE-001

### 1.3 版本信息  
- 当前版本号：V1.0  
- 修改日期：2024年XX月XX日  
- 修改人：XXX  
- 修订记录：  
  - V0.1：完成需求调研与初步设计  
  - V0.5：功能模块细化与原型设计  
  - V1.0：完成文档撰写与评审

### 1.4 干系人  
- 产品经理：XXX  
- 项目经理：XXX  
- 设计师：XXX  
- 开发者：XXX  
- 测试员：XXX

---

## **二、产品概述**

### 2.1 产品背景  
随着生活节奏的加快，人们常常因忙碌而忽略家中物品的有效期，导致食品过期、药品失效等问题频发，不仅造成资源浪费，还可能对健康造成影响。为解决这一问题，我们决定开发一款个人物品过期提醒小程序，帮助用户有效管理物品有效期，避免浪费和潜在风险。

### 2.2 愿景  
成为用户最贴心的生活助手，让用户轻松管理物品有效期，享受安全、健康的生活。

### 2.3 定位  
- **目标人群**：家庭主妇/夫、上班族、学生等需要管理日常物品有效期的用户。  
- **核心功能**：物品信息录入、过期提醒设置、物品分类管理、过期物品统计。  
- **差异化竞争优势**：智能识别物品类型，提供个性化提醒策略；支持多平台同步，方便用户随时随地管理。

### 2.4 用户画像  
- **典型用户特征**：年龄在18-60岁之间，注重生活品质，有一定的消费能力，希望高效管理日常物品。  
- **需求偏好**：希望快速录入物品信息，设置灵活的提醒方式，方便查看过期物品统计。  
- **使用场景**：家庭日常、办公室、学校等需要管理物品有效期的场景。  
- **痛点问题**：忘记物品有效期，导致浪费或健康风险；手动管理繁琐，效率低下。

---

## **三、需求概览**

### 3.1 业务流程图  
- **用户注册与登录**：用户通过手机号或第三方社交账号注册登录。  
- **物品信息录入**：用户扫描物品条形码或手动输入物品名称、有效期等信息。  
- **过期提醒设置**：用户设置提醒时间、提醒方式（如微信、短信、APP推送）。  
- **物品分类管理**：用户对物品进行分类，方便查找和管理。  
- **过期物品统计**：系统统计过期物品数量、种类，提供数据分析报告。

### 3.2 需求列表  

| ID  | 名称           | 描述                                         | 来源     | 优先级 | 预期结果                                   |
|-----|----------------|----------------------------------------------|----------|--------|--------------------------------------------|
| 001 | 用户注册与登录 | 支持手机号、第三方社交账号注册登录           | 用户需求 | P0     | 用户能够快速注册登录                       |
| 002 | 物品信息录入   | 支持扫描条形码或手动输入物品名称、有效期等信息 | 用户需求 | P0     | 用户能够方便录入物品信息                   |
| 003 | 过期提醒设置   | 支持设置提醒时间、提醒方式                   | 用户需求 | P0     | 用户能够灵活设置提醒，避免错过物品有效期   |
| 004 | 物品分类管理   | 支持对物品进行分类，方便查找和管理           | 用户需求 | P1     | 用户能够高效管理物品，提高查找效率         |
| 005 | 过期物品统计   | 系统统计过期物品数量、种类，提供数据分析报告 | 差异化需求 | P0   | 用户能够了解过期物品情况，优化物品管理策略 |

---

## **四、功能需求**

### 4.1 功能结构树  
- **首页**：展示即将过期物品列表、过期物品统计、提醒设置入口。  
- **物品管理**：物品信息录入、编辑、删除、分类管理。  
- **提醒设置**：提醒时间、提醒方式设置。  
- **统计报告**：过期物品数量、种类统计，数据分析报告。  
- **我的**：个人信息管理、设置、客服。

### 4.2 单个功能描述详解

#### 4.2.1 物品信息录入功能  
- **功能目标**：方便用户录入物品信息，包括名称、有效期、分类等。  
- **用例场景**：  
  - **场景一**：用户扫描物品条形码，系统自动识别物品信息并录入。  
  - **场景二**：用户手动输入物品名称、有效期等信息，选择分类并保存。

#### 4.2.2 过期提醒设置功能  
- **功能目标**：支持用户设置提醒时间、提醒方式，确保及时收到提醒。  
- **用例场景**：  
  - **场景一**：用户设置物品过期前3天通过微信推送提醒。  
  - **场景二**：用户设置物品过期当天通过短信提醒。

#### 4.2.3 过期物品统计功能  
- **功能目标**：统计过期物品数量、种类，提供数据分析报告，帮助用户优化物品管理策略。  
- **用例场景**：  
  - **场景一**：用户查看本月过期物品数量，了解浪费情况。  
  - **场景二**：用户查看过期物品种类分布，调整购买计划。

---

## **五、交互逻辑**

### 5.1 界面布局设计  
- **首页**：顶部为搜索框，中部为即将过期物品列表轮播图，底部为过期物品统计和提醒设置入口。  
- **物品管理页**：顶部为分类导航，中部为物品列表，底部为添加物品入口。  
- **提醒设置页**：顶部为提醒方式选择，中部为提醒时间设置，底部为保存按钮。  
- **统计报告页**：顶部为统计图表，中部为数据分析报告，底部为导出按钮。  
- **我的页**：顶部为个人信息展示，中部为功能入口（设置、客服），底部为版本信息。

### 5.2 元素样式与动画效果  
- **元素样式**：采用简洁、现代的设计风格，颜色以清新蓝、活力绿为主，图标设计简洁明了。  
- **动画效果**：页面切换采用淡入淡出效果，按钮点击采用缩放动画，增强用户操作感知。

---

## **六、验收标准**

### 6.1 性能指标量化  
- **响应时间**：页面加载时间≤2秒，操作响应时间≤1秒。  
- **并发量**：支持至少5万用户同时在线使用。  
- **资源利用率**：服务器CPU使用率≤80%，内存使用率≤70%。

### 6.2 功能完备性考量  
- **功能实现**：所有需求功能均已实现，且能够正常运行。  
- **边界条件与异常场景**：考虑网络中断、输入错误等异常情况，系统能够给出合理响应。  
- **测试计划与测试用例**：制定详细的测试计划，编写全面的测试用例，确保功能完备性。

---

## **七、撰写PRD文档的注意事项**

### 7.1 语言表达清晰准确  
避免使用模糊词汇，如“大概”“可能”等，确保需求描述清晰准确。对于容易产生歧义的表述，进行明确说明。

### 7.2 动态更新与沟通  
随着项目推进，及时更新PRD文档，确保与实际情况相符。保持与团队成员的良好沟通，及时传达文档更新内容和变化原因。

---

## **八、总结**  
本PRD文档大纲围绕个人物品过期提醒小程序的开发需求，详细阐述了产品概述、需求概览、功能需求、交互逻辑、验收标准等方面的内容。通过清晰的需求描述、完整的业务规则和流程、可测试性和可验证性的需求，以及用户友好的设计，旨在为开发团队提供一个全面、准确的需求指导，确保个人物品过期提醒小程序能够满足用户需求，具备市场竞争力。
```

不过，想在短时间内把文档里所有功能全部实现，难度较大、周期较长。建议先聚焦最核心、最基础的功能上线。

```
基于你刚才的完整方案，帮我规划出 MVP 版本的核心功能清单，生成 markdown 文档
```

![](img/e9d13439b683384ff1f05cdee72ea260.png)

具体的功能清单如下：

```
# 个人物品过期提醒小程序MVP功能清单

## 一、核心功能模块

### 1. 物品管理基础功能
- **物品录入**
  - 手动添加（名称、分类、数量）
  - 过期时间设置（日期选择器）
  - 基础分类（食品/药品/日用品）
  - 物品状态标记（在用/已用完）

- **物品操作**
  - 编辑物品信息
  - 删除物品
  - 批量操作（多选删除）

### 2. 过期提醒系统
- **提醒设置**
  - 临期提醒（默认提前7天）
  - 过期即时提醒
  - 自定义提醒时间

- **提醒触发（非必需）**
  - 每日定时检查（00:00执行）
  - 微信服务通知推送
  - 小程序内消息红点提示

## 二、技术实现要点

| 模块 | 技术方案 | 备注 |
|------|----------|------|
| 数据存储 | 微信云数据库 | 免费配额足够MVP使用 |
| 定时任务 | 云函数定时触发器 | 每日执行检查 |
| 通知推送 | 微信订阅消息 | 需用户授权 |


```

## 二）设计原型图

```
基于 MVP 中的功能，帮我设计每个页面的原型图
```

若直接指令智能体输出原型图，得到的结果与预期不符。

![](img/d0bc41b4273a22b7f24b05345f56fb7b.png)

若强制要求 AI 直接产出原型图，模型大多会默认生成图片，和理想效果相差甚远。

不妨换个思路，要求它生成 HTML 格式的文档。

```
基于 MVP 中的功能，帮我设计每个页面的原型图，用 html 格式展示原型图
```

用 HTML 文件来输出原型图，能更好地发挥大模型的代码能力，从而完成原型页面的设计。

![](img/4cf3a71bee163946d48bd4c30a35cd62.png)

# 二、AI 编程实战全流程

## 一）开发环境准备

考虑到用户数据隐私，演示环节我采用国产模型，重点在于理解思路，实际项目中建议选用更先进的模型。

## 二）代码实现

### 1. 对齐需求功能点

动手让 AI 写代码前，先花时间把需求功能点和 AI 对齐，这环节至关重要，直接决定后续效率和最终交付质量。

天然语言自带歧义，同一个词或一个句子，往往能解读出好几种含义。

若不在开头就把细节钉死，AI 大概率会吐出一个较为通用、却完全偏离我们预期的版本，白白浪费时间。

先把需求对齐，确保人和 AI 对待办事项的理解保持一致。

AI 掌握海量编程知识，知道多种实现路径、最佳实践和潜在风险。在磨合需求时，我们也可以引导 AI 给出更适合本场景的最优方案。

```
这是我要做的需求中的功能，你看看对于文档中的功能，有什么不清楚的地方，如果有不清楚的地方，你列出来我们讨论。

如果没有问题，你给我列一个前后端任务列表，先不要着急开发，我确认咱们之间对齐功能点之后，你再开始开发。
```

![](img/77abf8bbf229d2f0ad8fe40db46174ea.png)

AI 能迅速理清功能清单中遗漏的细节，我依据它提出的问题，逐个予以回复确认。

```
我来跟你对齐需要确认的功能点。
1、内置几个常用的分类，用户可以自定义添加分类
2、过期时间格式统一为 YYYY-MM-DD
3、暂时先不做批量操作
4、暂时不支持设置多个时间点
5、MVP 优先跑通基础增删改查，暂不考虑订阅和提醒功能。

还有其他疑问吗，如果没有疑问的话，生成系统架构文档，包含小程序前端和云函数架构设计，写入到架构.md 文档中
```

待疑问全部厘清后，可请 AI 输出全系统架构图，降低后续出现幻觉的概率。

![](img/4ff3b5266c589f233caca8edc3e10079.png)

AI 产出的架构文档如下：

```
**# 个人物品管理小****程序系统架构设计
****
## 一、整体架构
**``**`
小程序前**端 **-&gt; 云函数 -&gt; **云数**据库
```

### 2. 前端架构

#### 页面结构

- 首页：物品列表展示
- 添加/编辑页：物品信息表单
- 分类管理页：分类列表与新增
- 设置页：提醒配置

#### 组件设计

- ItemList：物品列表组件
- ItemForm：物品表单组件
- CategoryPicker：分类选择器
- ExpiryAlert：过期提醒组件

#### 数据流

- 🛰️小程序原生数据绑定
- 云数据库实时监听

### 3. 后端架构

#### 云函数模块

- itemManager：核心物品管理
  - 物品 CRUD 操作
  - 分类管理
  - 批量操作
- reminder：提醒服务
  - 定时检查任务
  - 消息推送

#### 数据库设计

##### 集合 items

```javascript
{
  _id: ObjectId,
  name: String,       // 物品名称
  category: String,   // 分类名称
  quantity: Number,   // 数量
  expiryDate: Date,   // 过期时间
  status: String,     // 状态(active/expired)
  createdAt: Date,
  updatedAt: Date
}
```

##### 集合 categories

```javascript
{
  _id: ObjectId,
  name: String,       // 分类名称
  createdAt: Date
}
```

### 4. 关键流程

#### 物品添加流程

```
前端表单 -&gt; 调用itemManager.add -&gt; 云数据库
```

#### 过期检查流程（非必须）

```
定时触发器 -&gt; itemManager.archiveExpired -&gt; 更新状态
          -&gt; 查询临期物品 -&gt; 发送提醒
```

### 5. API 接口设计

#### 物品管理接口

| 接口 | 方法 | 参数 | 返回 |
|------|------|------|------|
| /item/add | POST | {name, category, quantity, expiryDate} | {_id, createdAt} |
| /item/update | POST | {_id, data: {name/category/quantity/expiryDate}} | {success} |
| /item/delete | POST | {_id} | {success} |
| /item/batchDelete | POST | {ids: [_id1, _id2]} | {success} |
| /item/list | GET | - | {items: [{_id, name, category...}]} |

### 2. 分类模块接口

| 接口端点 | 请求方式 | 请求参数 | 响应结果 |
|----------|----------|----------|----------|
| /category/add | POST | {name} | {_id, createdAt} |
| /category/list | GET | 无 | {categories: [{_id, name}]} |

### 3. 提醒功能 API

| 接口端点 | 请求方式 | 请求参数 | 响应结果 |
|----------|----------|----------|----------|
| /reminder/check | GET | 无 | {expiredCount, expiringCount} |

```
```

### 2、开发前期准备

![](img/2c053e5fd8d0e0f29fa002eb0bfc21bc.png)

首先新建小程序项目，打开🛰️开发者工具，填入你的小程序 AppID；后端环节选用🛰️云开发，模板方面优先选择云开发基础模板。

```
我第一次接触微信小程序云服务，你详细说一下具体的操作步骤以及如何申请注册
```

云开发基础模板自带完整的前后端功能示例，对 AI 来说更容易上手，生成的代码也更贴近示例规范。

![](img/4554279e8e6906b5275d2e562ccd0f90.png)

接着在开发者工具中开通【云开发】功能，入口位置很明显，按系统提示操作即可。

![](img/f2d8e8b16442f211474c1cc669544bc1.png)

```
基于架构.md 文档中的功能要求，给我写一个云函数来自动初始化数据库中要用的集合。
```

![](img/b9f830787a50d808a73df56662652146.png)

![](img/97a1ffcc6f3afa5e5afba30c2fcc6011.png)

把大模型生成的代码放进 cloudfunctions 目录，右键点击“创建并部署”。

![](img/78d102fe1d99db0222715984bc11a839.png)

在云端运行该云函数时，会自动执行函数内部逻辑，并完成数据库初始化。

![](img/44cfd58ef1fcedc83e8cd34a577dcd25.png)

系统会自动往数据库中添加 2 个集合。

![](img/54e88dee9f3d1143c5c960805cee1bd0.png)

到此，前后端开发环境就全部准备好了。

### 3、代码版本管理

整个开发过程是分阶段推进的，代码量会越来越大。考虑到后续还要追加新功能，为了防止新修改影响已有代码，建议使用 git 进行代码管理。

如果你对 git 不熟悉，可以把它理解为给代码的每个重要节点拍快照，有了快照，就能随时回退到任何一个历史版本。

使用 git 其实很简单，用自然语言把需求描述清楚就能上手。

```
我想用 Git 工具协助我管理代码，请你告诉我如何检测是否安装了 Git，如果安装成功之后，如何使用 Git 管理我的代码。
```

想确认电脑是否已安装 Git，可以参考大模型给出的详细回答。

![](img/73ce533eb1ee777498d79e1a9ca492f0.png)

如果还没安装 Git，大模型也提供了不同操作系统的安装教程，可供参考。

![](img/3739c189253d2939541831e1bd3b00ea.png)

后续操作中遇到不懂的 Git 命令，可以直接向 AI 提问，快速获得指导。

### 4、分步开发

#### 1）新增与编辑

```
接下来，我们按照功能模块来分别开发，开发完一个功能的前后端功能，我测试没问题之后，再开发下一个功能。首先完成添加和编辑页面以及对应的云函数。
```

![](img/5bf850a1ee033514a17a2344c17f1845.png)

从 AI 的思考过程可以看出，它完全理解了当前阶段要实现的功能。我并未特别要求它说明如何用 Git 管理代码，但得益于上下文会话记录，它贴心地主动提供了 Git 代码管理方案。

![](img/4882510420540f3a10811d9ade23a8cd.png)

将 AI 生成的前后端代码放到对应目录，再把云函数代码上传到云端进行测试。

![](img/e41df4d682bec2528b2163f49d65db29.png)

测试发现，功能正常，数据可以保存和更新，只是页面视觉效果不够美观。

```
非常好，前后端数据逻辑链路没问题，新增物品的页面，样式有点乱，你尝试优化一下
```

![](img/31439b39a8e5968fb6579b3a361ac72d.png)

从 AI 的思考过程来看，它自动识别出了当前样式的问题，并给出了优化建议。优化之后，页面看起来好看多了。

![](img/a00df98183759a2f6ea3e1f9a3b457a7.png)

#### 2）列表页面

之前的页面没有提供给 AI 参考的原型图，第一次生成的效果稍微差点。

这次会把原型图告诉 AI，希望它能一次性生成出满意的页面。

![](img/50cc70155ce8d7099f35d2ee90ac5c3b.png)

![](img/b8e31352359a0ee5d1a11ff0aa4672e0.png)

从 AI 的执行过程可以看到，它会自动调用系统内置工具，利用图片理解能力识别我发送的原型图，结合联网搜索和在线案例，完成代码编写。

生成的代码较长，这里就不贴截图了。生成的页面如下，整体包含了之前约定好的所有功能。

![](img/bb08193e8fb50503aaf30ecc1fbd356c.png)

小程序代码主要由 3 部分组成：WXML 文件、WXSS 文件、JS 文件。WXML 定义页面结构和内容，WXSS 决定页面外观和样式，JS 负责页面业务逻辑。

下面贴出列表页的源码供大家学习，其他源码暂不公开。

```
**&lt;!--pages/i****ndex/index.wxm****l--&gt;
&lt;view cl****ass=&quot;container&quot;&gt;
  &lt;!**-- 统计卡片 --&gt;
  &lt;vi**ew class=&quot;stats-card&quot;&gt;
**    &lt;view class=**&quot;stats-item&quot;&gt;
      &lt;t****ext cla****ss=&quot;s****t****ats-numb**er&quot;&gt;{{stats.total}}&lt;**/text&gt;
  **    &lt;text class=&quot;stats-label&quot;&gt;总物品&lt;/text&gt;
    &lt;/view&gt;
    &lt;view** class=&quot;stats**-item expiring&quot;&gt;
      &lt;text class=&quot;stats-number&quot;**&gt;**{{stat**s.expiring}}&lt;/t****ext&gt;
   ****   &lt;text**** class=&quot;s****tats-label&quot;**&gt;即将过期&lt;/text&gt;
    &lt;/view&gt;
    &lt;view class=&quot;stats-item expired&quot;&gt;
      &lt;text class=&quot;stats-number&quot;&gt;{{stats.expired}}&lt;/text&gt;
      &lt;text class=&quot;stats-label&quot;&gt;已过期&lt;/text&gt;
    &lt;/view&gt;
  &lt;/view&gt;

  &lt;!-- 筛选栏 --&gt;
  &lt;view class=&quot;filter-bar&quot;&gt;
    &lt;view class=&quot;filter-buttons&quot;&gt;
      &lt;button 
        class=&quot;filter-btn {{filterStatus === &#x27;&#x27; ? &#x27;active&#x27; : &#x27;&#x27;}}&quot;
        data-status=&quot;&quot;
        bindtap=&quot;onFilterStatus&quot;
        size=&quot;mini&quot;
      &gt;
        全部
      &lt;/button&gt;
      &lt;button 
        class=&quot;filter-btn {{filterStatus === &#x27;active&#x27; ? &#x27;active&#x27; : &#x27;&#x27;}}&quot;
        data-status=&quot;active&quot;
        bindtap=&quot;onFilterStatus&quot;
        size=&quot;mini&quot;
      &gt;
        有效
      &lt;/button&gt;
      &lt;button 
        class=&quot;filter-btn expiring {{filterStatus === &#x27;expiring&#x27; ? &#x27;active&#x27; : &#x27;&#x27;}}&quot;
        data-status=&quot;expiring&quot;
        bindtap=&quot;onFilterStatus&quot;
        size=&quot;mini&quot;
      &gt;
        即将过期
      &lt;/button&gt;
      &lt;button 
        class=&quot;filter-btn expired {{filterStatus === &#x27;expired&#x27; ? &#x27;active&#x27; : &#x27;&#x27;}}&quot;
        data-status=&quot;expired&quot;
        bindtap=&quot;onFilterStatus&quot;
        size=&quot;mini&quot;
      &gt;
        已过期
      &lt;/button&gt;
    &lt;/view&gt;
    
  &lt;/view&gt;

  &lt;!-- 物品列表 --&gt;
  &lt;view class=&quot;item-list&quot;&gt;
    &lt;!-- 加载状态 --&gt;
    &lt;view wx:if=&quot;{{loading}}&quot; class=&quot;loading&quot;&gt;
      &lt;text&gt;加载中...&lt;/text&gt;
    &lt;/view&gt;

    &lt;!-- 空状态 --&gt;
    &lt;view wx:elif=&quot;{{items.length === 0}}&quot; class=&quot;empty-state&quot;&gt;
      &lt;text class=&quot;empty-icon&quot;&gt;📦&lt;/text&gt;
      &lt;text class=&quot;empty-text&quot;&gt;还没有物品&lt;/text&gt;
      &lt;text class=&quot;empty-tip&quot;&gt;点击右下角按钮添加第一个物品&lt;/text&gt;
    &lt;/view&gt;

    &lt;!-- 物品列表 --&gt;
    &lt;view wx:else&gt;
      &lt;view 
        wx:for=&quot;{{items}}&quot; 
        wx:key=&quot;_id&quot;
        class=&quot;item-card {{item.isExpired ? &#x27;expired&#x27; : item.isExpiring ? &#x27;expiring&#x27; : &#x27;&#x27;}}&quot;
        data-id=&quot;{{item._id}}&quot;
        bindtap=&quot;onItemTap&quot;
      &gt;
        &lt;!-- 主要内容区域 --&gt;
        &lt;view class=&quot;item-content&quot;&gt;
          &lt;!-- 左侧图标区域 --&gt;
          &lt;view class=&quot;item-image&quot;&gt;
            &lt;text class=&quot;item-icon&quot;&gt;📦&lt;/text&gt;
          &lt;/view&gt;
          
          &lt;!-- 右侧信息区域 --&gt;
          &lt;view class=&quot;item-info&quot;&gt;
            &lt;!-- 物品名称和分类 --&gt;
            &lt;view class=&quot;item-header&quot;&gt;
              &lt;text class=&quot;item-name&quot;&gt;{{item.name}}&lt;/text&gt;
              &lt;text class=&quot;item-category theme-{{item.categoryTheme}}&quot;&gt;{{item.categoryName}}&lt;/text&gt;
            &lt;/view&gt;
            
            &lt;!-- 数量和有效期 --&gt;
            &lt;view class=&quot;item-details&quot;&gt;
              &lt;text class=&quot;item-quantity&quot;&gt;数量：{{item.quantity}}&lt;/text&gt;
              &lt;view class=&quot;item-expiry&quot;&gt;
                &lt;text class=&quot;expiry-label&quot;&gt;有效期：&lt;/text&gt;
                &lt;text class=&quot;expiry-date&quot;&gt;{{item.expiryDateStr}}&lt;/text&gt;
                &lt;text class=&quot;expiry-status {{item.isExpired ? &#x27;expired&#x27; : item.isExpiring ? &#x27;expiring&#x27; : &#x27;&#x27;}}&quot;&gt;{{item.statusText}}&lt;/text&gt;
              &lt;/view&gt;
            &lt;/view&gt;
          &lt;/view&gt;
        &lt;/view&gt;
        
        &lt;!-- 底部操作按钮 --&gt;
        &lt;view class=&quot;item-actions&quot;&gt;
          &lt;button 
            class=&quot;action-btn edit-btn&quot;
            data-id=&quot;{{item._id}}&quot;
            bindtap=&quot;onItemTap&quot;
            catchtap
          &gt;
            编辑
          &lt;/button&gt;
          &lt;button 
            class=&quot;action-btn delete-btn&quot;
            data-id=&quot;{{item._id}}&quot;
            data-name=&quot;{{item.name}}&quot;
            bindtap=&quot;onDeleteItem&quot;
            catchtap
          &gt;
            删除
          &lt;/button&gt;
        &lt;/view&gt;
      &lt;/view&gt;
    &lt;/view&gt;

    &lt;!-- 加载更多 --&gt;
    &lt;view wx:if=&quot;{{loadingMore}}&quot; class=&quot;loading-more&quot;&gt;
      &lt;text&gt;加载更多...&lt;/text&gt;
    &lt;/view&gt;
    
    &lt;!-- 没有更多 --&gt;
    &lt;view wx:if=&quot;{{!hasMore &amp;&amp; items.length &gt; 0}}&quot; class=&quot;no-more&quot;&gt;
      &lt;text&gt;没有更多了&lt;/text&gt;
    &lt;/view&gt;
  &lt;/view&gt;

  &lt;!-- 浮动按钮 --&gt;
  &lt;view class=&quot;floating-button&quot; bindtap=&quot;onAddItem&quot;&gt;
    &lt;text class=&quot;plus-icon&quot;&gt;+&lt;/text&gt;
  &lt;/view&gt;
&lt;/view&gt;
```

```
/* pages/index/index.wxss */
.container {
  background-color: #f8f9fa;
  min-height: 100vh;
  padding-bottom: 100rpx; /* 为浮动按钮留出空间 */
}

/* 统计卡片 */
.stats-card {
  width: 100%;
  display: flex;
  background-color: white;
  margin: 30rpx 20rpx;
  border-radius: 24rpx;
  padding: 40rpx 30rpx;
  box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.08);
  border: 1rpx solid #f0f0f0;
}

.stats-item {
  flex: 1;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
}

.stats-item:not(:last-child)::after {
  content: &#x27;&#x27;;
  position: absolute;
  right: 0;
  top: 20%;
  height: 60%;
  width: 1rpx;
  background: linear-gradient(to bottom, transparent, #e0e0e0, transparent);
}

.stats-number {
  font-size: 52rpx;
  font-weight: 700;
  color: #2c3e50;
  margin-bottom: 8rpx;
  text-shadow: 0 2rpx 4rpx rgba(0, 0, 0, 0.1);
}

.stats-item.expiring .stats-number {
  background: linear-gradient(135deg, #ff9500, #ff6b35);
  background-clip: text;
  -webkit-background-clip: text;
  color: transparent;
}

.stats-item.expired .stats-number {
  background: linear-gradient(135deg, #ff4444, #cc1616);
  background-clip: text;
  -webkit-background-clip: text;
  color: transparent;
}

.stats-label {
  font-size: 26rpx;
  color: #7f8c8d;
  font-weight: 500;
  letter-spacing: 0.5rpx;
}

/* 筛选栏 */
.filter-bar {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 16rpx;
  background-color: white;
  margin: 0 20rpx 30rpx;
  padding: 16rpx 20rpx;
  border-radius: 16rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.04);
  border: 1rpx solid #f5f5f5;
}

.filter-buttons {
  display: flex;
  background-color: #f8f9fa;
  border-radius: 12rpx;
  padding: 4rpx;
  flex: 2;
  height: 56rpx;
  gap: 2rpx;
}

.filter-btn {
  padding: 8rpx 6rpx !important;
  font-size: 18rpx !important;
  border-radius: 8rpx !important;
  border: none !important;
  background-color: transparent !important;
  color: #8e8e93 !important;
  font-weight: 500;
  transition: all 0.2s ease;
  text-align: center;
  white-space: nowrap;
  flex: 1;
  min-width: 70rpx !important;
  max-width: none !important;
  width: auto !important;
  margin: 0 !important;
  overflow: hidden;
  text-overflow: ellipsis;
  line-height: 1.4;
  height: auto !important;
  font-size: 24rpx !important;
}

.filter-btn::after {
  border: none !important;
}

.filter-btn.active {
  background-color: #007aff !important;
  color: white !important;
  box-shadow: 0 2rpx 4rpx rgba(0, 122, 255, 0.2);
}

.filter-btn.expiring.active {
  background-color: #ff9500 !important;
  color: white !important;
  box-shadow: 0 2rpx 4rpx rgba(255, 149, 0, 0.2);
}

.filter-btn.expired.active {
  background-color: #ff3b30 !important;
  color: white !important;
  box-shadow: 0 2rpx 4rpx rgba(255, 59, 48, 0.2);
}

.filter-btn:not(.active):active {
  background-color: rgba(0, 0, 0, 0.05) !important;
}

.category-filter {
  display: flex;
  align-items: center;
  padding: 8rpx 12rpx;
  font-size: 22rpx;
  color: #8e8e93;
  border: 1rpx solid #e5e5ea;
  border-radius: 10rpx;
  background-color: #fafafa;
  font-weight: 500;
  transition: all 0.2s ease;
  flex-shrink: 0;
  white-space: nowrap;
}

.category-filter:active {
  background-color: #f0f0f0;
}

.arrow {
  margin-left: 6rpx;
  font-size: 16rpx;
  color: #8e8e93;
}

/* 物品列表 */
.item-list {
  margin: 0 20rpx;
}

.loading, .loading-more {
  text-align: center;
  padding: 40rpx;
  color: #666;
  font-size: 28rpx;
}

.no-more {
  text-align: center;
  padding: 20rpx;
  color: #999;
  font-size: 24rpx;
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 100rpx 40rpx;
}

.empty-icon {
  font-size: 120rpx;
  display: block;
  margin-bottom: 30rpx;
}

.empty-text {
  font-size: 32rpx;
  color: #666;
  display: block;
  margin-bottom: 15rpx;
}

.empty-tip {
  font-size: 26rpx;
  color: #999;
  display: block;
}

/* 物品卡片 */
.item-card {
  background-color: white;
  border-radius: 16rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.06);
  border: 1rpx solid #f0f0f0;
  overflow: hidden;
  transition: all 0.2s ease;
}

.item-card:active {
  transform: translateY(-1rpx);
  box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.1);
}

/* 主要内容区域 */
.item-content {
  display: flex;
  padding: 24rpx;
  align-items: flex-start;
}

/* 左侧图标区域 */
.item-image {
  width: 120rpx;
  height: 120rpx;
  background-color: #f8f9fa;
  border-radius: 12rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 24rpx;
  flex-shrink: 0;
  border: 2rpx solid #e9ecef;
}

.item-icon {
  font-size: 48rpx;
  opacity: 0.7;
}

/* 右侧信息区域 */
.item-info {
  flex: 1;
  min-width: 0;
}

.item-header {
  margin-bottom: 16rpx;
}

.item-name {
  font-size: 32rpx;
  font-weight: 600;
  color: #2c3e50;
  margin-bottom: 8rpx;
  line-height: 1.3;
  display: block;
}

.item-category {
  font-size: 24rpx;
  color: white;
  background-color: #6c757d;
  padding: 6rpx 12rpx;
  border-radius: 12rpx;
  display: inline-block;
  font-weight: 500;
}

/* 分类标签颜色主题 */
.item-category.theme-blue {
  background-color: #007bff;
}

.item-category.theme-green {
  background-color: #28a745;
}

.item-category.theme-orange {
  background-color: #fd7e14;
}

.item-category.theme-purple {
  background-color: #6f42c1;
}

.item-category.theme-pink {
  background-color: #e83e8c;
}

.item-category.theme-teal {
  background-color: #20c997;
}

.item-category.theme-indigo {
  background-color: #6610f2;
}

.item-category.theme-cyan {
  background-color: #17a2b8;
}

.item-details {
  color: #495057;
}

.item-quantity {
  font-size: 26rpx;
  color: #6c757d;
  margin-bottom: 12rpx;
  display: block;
}

.item-expiry {
  font-size: 26rpx;
  display: flex;
  align-items: center;
  gap: 8rpx;
  line-height: 1.4;
  min-height: 36rpx;
}

.expiry-label {
  color: #6c757d;
  line-height: 1.4;
}

.expiry-date {
  color: #495057;
  font-weight: 500;
  line-height: 1.4;
}

.expiry-status {
  font-size: 20rpx;
  padding: 6rpx 10rpx;
  border-radius: 8rpx;
  font-weight: 500;
  background-color: #e9ecef;
  color: #6c757d;
  height: 28rpx;
  line-height: 28rpx;
  line-height: 1;
  min-height: 28rpx;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  white-space: nowrap;
  vertical-align: middle; 
}

.expiry-status.expiring {
  background-color: #fff3cd;
  color: #856404;
}

.expiry-status.expired {
  background-color: #f8d7da;
  color: #721c24;
}

/* 底部操作按钮 */
.item-actions {
  display: flex;
  border-top: 1rpx solid #f0f0f0;
  background-color: #fafafa;
}

.action-btn {
  flex: 1;
  padding: 24rpx;
  font-size: 28rpx;
  border: none;
  background-color: transparent;
  color: #6c757d;
  font-weight: 500;
  transition: all 0.2s ease;
}

.action-btn:active {
  background-color: #e9ecef;
}

.edit-btn {
  border-right: 1rpx solid #f0f0f0;
  color: #007bff;
}

.delete-btn {
  color: #dc3545;
}

.edit-btn:active {
  background-color: rgba(0, 123, 255, 0.05);
}

.delete-btn:active {
  background-color: rgba(220, 53, 69, 0.05);
}

/* 状态指示 - 通过边框颜色 */
.item-card.expiring {
  border-left: 4rpx solid #ffc107;
}

.item-card.expired {
  border-left: 4rpx solid #dc3545;
}

/* 浮动按钮 */
.floating-button {
  position: fixed;
  bottom: 130rpx;
  right: 40rpx;
  width: 128rpx;
  height: 128rpx;
  background-color: #007aff;
  border-radius: 64rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 6rpx 24rpx rgba(0, 122, 255, 0.3);
  z-index: 1000;
  transition: all 0.3s ease;
  border: 3rpx solid rgba(255, 255, 255, 0.9);
}

.floating-button:active {
  transform: scale(0.92) translateY(2rpx);
  box-shadow: 0 4rpx 16rpx rgba(0, 122, 255, 0.2);
}

.plus-icon {
  color: white;
  font-size: 64rpx;
  font-weight: 200;
  text-shadow: 0 2rpx 4rpx rgba(0, 0, 0, 0.2);
}

/* 加载状态优化 */
.loading, .loading-more {
  text-align: center;
  padding: 50rpx;
  color: #999;
  font-size: 28rpx;
  font-weight: 500;
}

.no-more {
  text-align: center;
  padding: 30rpx;
  color: #ccc;
  font-size: 26rpx;
  font-weight: 400;
}

/* 空状态优化 */
.empty-state {
  text-align: center;
  padding: 120rpx 40rpx;
}

.empty-icon {
  font-size: 140rpx;
  display: block;
  margin-bottom: 40rpx;
  opacity: 0.3;
  color: #ddd;
}

.empty-text {
  font-size: 36rpx;
  color: #666;
  display: block;
  margin-bottom: 20rpx;
  font-weight: 600;
}

.empty-tip {
  font-size: 28rpx;
  color: #999;
  display: block;
  font-weight: 400;
  line-height: 1.4;
}
```

```
// pages/index/index.js - 物品列表页面
Page({
  data: {
    items: [],           // 物品列表
    loading: false,      // 加载状态
    refreshing: false,   // 下拉刷新状态
    loadingMore: false,  // 加载更多状态
    hasMore: true,       // 是否还有更多数据
    currentPage: 0,      // 当前页数
    pageSize: 20,        // 每页数量
    
    // 筛选条件
    filterStatus: &#x27;&#x27;,    // 状态筛选：&#x27;&#x27; | &#x27;active&#x27; | &#x27;expired&#x27;
    filterCategory: &#x27;&#x27;,  // 分类筛选
    categories: [],      // 分类列表
    
    // 统计信息
    stats: {
      total: 0,
      expiring: 0,
      expired: 0
    }
  },

  onLoad() {
    this.loadCategories()
    this.loadStats()
    this.loadItems(true)
  },

  onShow() {
    // 从添加/编辑页面返回时刷新列表和统计
    this.loadStats()
    this.loadItems(true)
  },

  /**
   * 下拉刷新
   */
  onPullDownRefresh() {
    this.setData({ refreshing: true })
    Promise.all([
      this.loadStats(),
      this.loadItems(true)
    ]).finally(() =&gt; {
      this.setData({ refreshing: false })
      wx.stopPullDownRefresh()
    })
  },

  /**
   * 上拉加载更多
   */
  onReachBottom() {
    if (this.data.hasMore &amp;&amp; !this.data.loadingMore) {
      this.loadItems(false)
    }
  },

  /**
   * 加载分类列表
   */
  async loadCategories() {
    try {
      const result = await wx.cloud.callFunction({
        name: &#x27;categoryManager&#x27;,
        data: {
          action: &#x27;list&#x27;
        }
      })
      
      if (result.result.success) {
        this.setData({
          categories: result.result.data
        })
      }
    } catch (error) {
      console.error(&#x27;加载分类失败:&#x27;, error)
    }
  },

  /**
   * 加载统计信息
   */
  async loadStats() {
    try {
      const result = await wx.cloud.callFunction({
        name: &#x27;itemManager&#x27;,
        data: {
          action: &#x27;stats&#x27;
        }
      })
      
      if (result.result.success) {
        this.setData({
          stats: result.result.data
        })
      }
    } catch (error) {
      console.error(&#x27;加载统计信息失败:&#x27;, error)
    }
  },

  /**
   * 加载物品列表
   */
  async loadItems(refresh = false) {
    if (refresh) {
      this.setData({
        currentPage: 0,
        hasMore: true,
        loading: true
      })
    } else {
      this.setData({ loadingMore: true })
    }

    try {
      const { currentPage, pageSize, filterStatus, filterCategory } = this.data
      const page = refresh ? 0 : currentPage

      const result = await wx.cloud.callFunction({
        name: &#x27;itemManager&#x27;,
        data: {
          action: &#x27;list&#x27;,
          options: {
            skip: page * pageSize,
            limit: pageSize,
            status: filterStatus || undefined,
            categoryId: filterCategory || undefined
          }
        }
      })

      if (result.result.success) {
        const { items, hasMore } = result.result.data
        
        // 处理数据
        const processedItems = items.map(item =&gt; ({
          ...item,
          expiryDateStr: this.formatDate(item.expiryDate),
          purchaseDateStr: item.purchaseDate ? this.formatDate(item.purchaseDate) : &#x27;&#x27;,
          statusText: this.getStatusText(item),
          categoryTheme: this.getCategoryTheme(item.categoryName)
        }))

        if (refresh) {
          this.setData({
            items: processedItems,
            currentPage: 1,
            hasMore
          })
        } else {
          this.setData({
            items: [...this.data.items, ...processedItems],
            currentPage: page + 1,
            hasMore
          })
        }

      } else {
        wx.showToast({
          title: result.result.message,
          icon: &#x27;none&#x27;
        })
      }
    } catch (error) {
      console.error(&#x27;加载物品列表失败:&#x27;, error)
      wx.showToast({
        title: &#x27;加载失败&#x27;,
        icon: &#x27;none&#x27;
      })
    } finally {
      this.setData({
        loading: false,
        loadingMore: false
      })
    }
  },

  /**
   * 格式化日期
   */
  formatDate(timestamp) {
    if (!timestamp) return &#x27;&#x27;
    const date = new Date(timestamp)
    const year = date.getFullYear()
    const month = String(date.getMonth() + 1).padStart(2, &#x27;0&#x27;)
    const day = String(date.getDate()).padStart(2, &#x27;0&#x27;)
    return `${year}-${month}-${day}`
  },

  /**
   * 获取状态文本
   */
  getStatusText(item) {
    if (item.isExpired) {
      return `已过期 ${Math.abs(item.daysUntilExpiry)} 天`
    } else if (item.isExpiring) {
      return `${item.daysUntilExpiry} 天后过期`
    } else {
      return `${item.daysUntilExpiry} 天后过期`
    }
  },

  /**
   * 获取分类标签颜色主题
   */
  getCategoryTheme(categoryName) {
    const themes = [&#x27;blue&#x27;, &#x27;green&#x27;, &#x27;orange&#x27;, &#x27;purple&#x27;, &#x27;pink&#x27;, &#x27;teal&#x27;, &#x27;indigo&#x27;, &#x27;cyan&#x27;]
    
    // 根据分类名称生成一个稳定的哈希值，确保同一分类始终使用相同颜色
    let hash = 0
    if (categoryName) {
      for (let i = 0; i &lt; categoryName.length; i++) {
        const char = categoryName.charCodeAt(i)
        hash = ((hash &lt;&lt; 5) - hash) + char
        hash = hash &amp; hash // 转换为32位整数
      }
    }
    
    return themes[Math.abs(hash) % themes.length]
  },

  /**
   * 状态筛选
   */
  onFilterStatus(e) {
    const status = e.currentTarget.dataset.status
    this.setData({
      filterStatus: status === this.data.filterStatus ? &#x27;&#x27; : status
    })
    this.loadItems(true)
  },

  /**
   * 分类筛选
   */
  onFilterCategory(e) {
    const categoryId = e.detail.value
    const selectedCategory = this.data.categories[categoryId]
    
    this.setData({
      filterCategory: selectedCategory ? selectedCategory._id : &#x27;&#x27;
    })
    this.loadItems(true)
  },

  /**
   * 点击物品 - 进入编辑
   */
  onItemTap(e) {
    const { id } = e.currentTarget.dataset
    wx.navigateTo({
      url: `/pages/itemForm/itemForm?id=${id}`
    })
  },

  /**
   * 删除物品
   */
  async onDeleteItem(e) {
    const { id, name } = e.currentTarget.dataset
    
    const result = await wx.showModal({
      title: &#x27;确认删除&#x27;,
      content: `确定要删除&quot;${name}&quot;吗？`,
      confirmText: &#x27;删除&#x27;,
      confirmColor: &#x27;#ff4444&#x27;
    })
    
    if (!result.confirm) return

    try {
      wx.showLoading({ title: &#x27;删除中...&#x27; })
      
      const deleteResult = await wx.cloud.callFunction({
        name: &#x27;itemManager&#x27;,
        data: {
          action: &#x27;delete&#x27;,
          itemId: id
        }
      })

      if (deleteResult.result.success) {
        wx.showToast({
          title: &#x27;删除成功&#x27;,
          icon: &#x27;success&#x27;
        })
        this.loadStats()
        this.loadItems(true)
      } else {
        wx.showToast({
          title: deleteResult.result.message,
          icon: &#x27;none&#x27;
        })
      }
    } catch (error) {
      console.error(&#x27;删除失败:&#x27;, error)
      wx.showToast({
        title: &#x27;删除失败&#x27;,
        icon: &#x27;none&#x27;
      })
    } finally {
      wx.hideLoading()
    }
  },

  /**
   * 点击浮动按钮 - 添加物品
   */
  onAddItem() {
    wx.navigateTo({
      url: &#x27;/pages/itemForm/itemForm&#x27;
    })
  }
})
```

# 总结：

这个商单技术难度不小，前后端都涉及，非常适合大家参考借鉴。

想用 AI 快速出成果吗？几小时就能搭建一个带完整前后端基础功能的小程序，代码准确率很高，核心功能第一次测试就能直接通过。

基础版做完以后，可以逐步补充更多高级功能，最终把它打造成真正的智能过期管家，帮用户卸下记忆负担，节省时间与精力。