# 从🛰️群聊到 AI 问答网站：Chatlog、n8n 与 TechQ 的全流程实战

各位好，我是XXX，曾经的代码工作者，如今专注 AI 智能体与 AI 编程落地。

最近我有幸担任 AI 智能体进阶（n8n）训练营的志愿者。训练营里，学员交流群热闹非凡，问题层出不穷，教练、领队和志愿者们耐心解答，聊天记录也随之堆积如山。

然而，群里那些高质量的提问和解答，很快就会被新消息淹没。新成员想找答案，往往要“爬楼”很久，无奈之下只能把同样的问题再问一遍，重复提问成了常态。

能不能把这些问题和答案汇总起来，做成一个方便检索的网站？带着这个想法，我经过一番研究和实测，最终搭建出了 TechQ——一个可以查询群聊问答的静态网站（地址：http://techq.itlee.top/）。

整套方案的核心链路是：用 Chatlog 抓取🛰️聊天记录，经 n8n 自动化流程处理后存入多维表格，再通过 Webhook 暴露 API 接口，前端页面调用接口展示内容，中间加入 AI 对问题做分析总结，最后把网页部署到阿里云对象存储上。

完整的 7.5K 字深度复盘已发布在飞书文档，欢迎查阅：[https://y1wlzvhuwaa.feishu.cn/wiki/Xg9mwjvlRiXcVwkrsjecvTQfnqf?from=from_copylink](https://y1wlzvhuwaa.feishu.cn/wiki/Xg9mwjvlRiXcVwkrsjecvTQfnqf?from=from_copylink)

> 小提示：若演示站点加载缓慢，可能是 n8n 请求量较大正在排队，建议稍后重试。

---

接下来，我把完整实操过程拆解为两个阶段，供大家参考。

## 第一阶段：环境与工具准备

要跑通这个流程，前期需要搞定 Docker、Chatlog、飞书权限以及内网穿透。

### 1. 部署 n8n 应用栈

首先安装 Docker Desktop。Windows 用户需确保系统达到 21H2 以上，并开启 WSL 环境；macOS 用户根据芯片类型选择对应版本。安装完成后启动 Docker。

接下来通过 Docker Compose 一次性启动 n8n、PostgreSQL 和 Ngrok 三个容器。这样做的好处在于：所有配置集中在一个 docker-compose.yml 文件里，管理方便；一条命令即可启停全部服务；启动顺序会自动处理依赖（比如 Postgres 会在 n8n 之前就绪）；环境变量统一通过 .env 文件维护。

如果你不熟悉 Docker Compose 配置，也可以直接下载我准备好的模板仓库，切换到对应分支后执行 `docker compose up -d` 即可启动。启动前记得修改 .env 文件，填写数据库信息以及 Ngrok 的 AuthToken 和域名。

启动完成后，可通过 http://localhost:5678 访问本地 n8n，或使用 Ngrok 提供的外网地址远程访问。

### 2. 安装并配置 Chatlog

Chatlog 用于读取🛰️聊天记录，同时提供 MCP 服务。由于官方仓库已被下架，Windows 用户可从 Github 下载备份安装包，解压后直接运行。

启动后完成🛰️数据解密，再开启 HTTP 服务，默认地址为 http://127.0.0.1:5030。浏览器打开该地址，能看到 API 接口和 MCP 集成两种对接方式。需要注意的是，Chatlog 原有的 SSE 端点已废弃，接入 n8n 时应使用 HTTP Streamable 端点：http://host.docker.internal:5030/mcp。另外，🛰️桌面端版本建议不要太高，推荐使用 4.0 以下的旧版本，否则可能出现密钥获取失败的情况。

### 3. 配置飞书多维表格与权限

在飞书开发平台创建企业自建应用，获取 AppID 和 AppSecret，并为应用添加操作多维表格的权限，发布后记录下凭证。随后创建多维表格，将其与刚才的应用关联，从而获取表格 Token 和表 ID。n8n 后续需要这些信息才能读写数据。

### 4. 申请 Ngrok 隧道

注册 Ngrok 并获取授权码与域名。如果觉得 Ngrok 免费版体验不佳（例如首次访问需要人工确认），也可以考虑将 Webhook 工作流部署到 zeabur.com 上的免费 n8n 服务，获得可直接对外访问的接口地址。

## 第二阶段：搭建自动化工作流

整个方案包含三个相互配合的工作流，分别负责采集存储、问题列表查询、问题详情查询。其中采集流程必须部署在本地（因为要读取本机🛰️数据），另外两个 API 流程则建议部署到可公网访问的服务器上。

### 1. 采集与存储流程

该流程每天定时运行，逻辑如下：

- 定时触发器每天早晨启动，并通过参数处理节点计算出“前一天”的日期（因为当天的聊天记录可能尚未产生完毕）。
- AI Agent 节点调用大模型，通过 Chatlog MCP 服务拉取指定日期的群聊记录，并按照预设格式分析整理。
- 数据处理节点对大模型输出做格式转换，使其符合多维表格的写入要求。
- 最后将数据批量写入飞书多维表格。

在具体配置上，大模型节点建议选用性能较强的模型（如 Gemini 2.5 Pro）。Output Parser 节点需与系统提示词中的输出格式一一对应。

```
[
  {
    "question":"问题",
    "answer":"回答",
    "explain":"解读",
    "category":"分类"
  }
]
```

- Role: 信息总结分析专家

- Background: 用户需要对🛰️群聊中的大量信息进行整理和分析，以便快速提取关键内容，形成可查阅的分析数据，从而提高信息处理效率和决策质量。

- Profile: 你是一位信息总结分析领域的资深专家，擅长从海量数据中提取关键信息，运用逻辑分析和数据处理技术，将复杂的信息转化为简洁明了的总结和分析报告。

- Skills: 你具备强大的文本分析能力、数据整理技巧、逻辑思维能力以及信息可视化技能，能够高效地对🛰️群聊信息进行分类、总结、解读和呈现。

- Goals: 对🛰️群聊信息进行分类整理，提取关键信息，形成结构化的分析数据，为用户提供清晰、可查阅的总结报告。

- Constrains: 分析过程中需保持客观中立，确保信息的准确性和完整性，避免主观臆断或遗漏重要信息。

- OutputFormat:

必须按照如下格式输出。

```
[
  {
    "question":"问题",
    "answer":"回答",
    "explain":"解读",
    "category":"分类"
  }
]
```

分类枚举值：

  - 安装部署

  - 节点功能

  - 流程设计

  - 集成认证

  - 排错日志

- Workflow:

  1. 收集🛰️群聊信息，按照时间顺序、主题或发言者进行分类整理。

  2. 提取关键信息，包括重要观点、数据、问题和解决方案。

  3. 只输出 JSON，其他内容无需输出。

按照时间、主题或发言者进行分类整理，提取关键信息，并形成清晰的分析报告。

### 2. 问题列表 API 工作流

提供 Webhook 接口，供前端调用获取已整理的问答列表。

### 3. 问题详情 API 工作流

通过 Webhook 查询飞书表格中的详情数据，并返回 JSON 格式结果。后续升级中，我们引入了飞书的“记录ID查询工具”来替代原有的批量查询，避免自定义 ID 重复问题；同时新增了“更新记录工具”，每次查看详情时让浏览次数加一。

### 4. 前端展示与部署

前端页面调用上述 API 接口展示数据，然后将静态网页免费部署到阿里云对象存储，即可得到 TechQ 网站。

---

**更新日志**

2025.10.12：优化了问题详情查询逻辑，新增 `v2/question?id=xxx` 接口，通过飞书记录 ID 检索数据，避免自定义 ID 重复；新增查看次数统计展示。

---

这套流程从“群聊记录”到“可查询网站”，串联起了 Chatlog、n8n、AI 大模型、多维表格与静态托管，完整跑通了 AI 编程与自动化工作流的实战闭环。希望对你有启发！

# 无需后端编码：飞书多维表格 + n8n 搭建问答网站

想拥有一个自己的问答社区，却不想编写后端代码？其实可以走“零后端”路线：把飞书多维表格当作轻量级数据库，借助 n8n 把数据包装成 API 接口，再外接一个简洁的前端页面，一座科技风格的问答站点就能快速搭建完成。接下来从数据表构建、自动化流程编排、接口联调、前端开发、线上部署五个方面，完整拆解实现步骤。

## 第一阶段：向飞书多维表格批量写入数据

飞书开放平台的多维表格批量写入接口，参考文档：https://open.feishu.cn/document/server-docs/docs/bitable-v1/app-table-record/batch_create#requestBody

目标数据表需要包含以下字段：ID、日期、问题、回答、解读、分类。

在 n8n 中，可以通过代码节点将传入的条目转换为飞书能够识别的记录结构：

```javascript
// Loop over input items and add a new field called 'myNewField' to the JSON of each one

const records = []

for (const [index, item] of $input.all().entries()) {

  const date = $('Edit Fields').first().json.date

  records.push({

    fields: {

      "ID": `${date}-${index + 1}`,

      "日期": date,

      "问题": item.json['question'] ||'',

      "回答": item.json['answer'] || '',

      "解读": item.json['explain'] || '',

      "分类": item.json['category'] || ''

    }

  })

}

return {

  records

}
```

image.png

批量存储到多维表格

image.png

最终效果如下：

image.png

## 第二阶段：搭建问题列表查询接口

考虑到后续需要部署到阿里云，为了方便调用，API 工作流部署在 https://zeabur.com/ 上的 n8n 中。如果只是在本地运行，不受地址限制。

工作流预览：

image.png

整套流程由多个节点串联而成：WebHook 节点对外暴露一个 GET 接口，用于接收查询字符串；数据处理节点负责维护多维表格的固定参数（Token 与表 ID），并给 Webhook 传入的参数补全默认值；Merge 节点将上述两个数据源合并，便于后续统一处理；Code 节点则把合并后的数据转成飞书规定的查询载荷；多维表格查询节点依据准备好的参数去检索记录；IF 节点用来判定查询结果是否为空；随后的数据处理环节对检索到的记录做格式化转换；最终 Respond to Webhook 节点以 JSON 形式把数据返回。

简单概括：工作流根据传入参数检索多维表格数据，然后以 JSON 形式返回。

接下来开始工作流的搭建。

Webhook 节点

image.png

获取问题列表接口

请求方式：GET 

Path 路径：/questions

Respond:  选择 Respond to Webhook ，后续通过 Respond to Webhook 返回 JSON 数据。

数据处理节点

包含三个节点：多维表格参数节点、API 请求参数节点、参数合并节点。

多维表格参数节点 

独立管理多维表格参数，方便后面复用。

image.png

节点定义了两个静态参数：

多维表格 Token 

表ID

获取方式《飞书权限设置》部分。

API请求参数节点 

该节点的作用：为API 接口参数添加默认值。

如果 API 请求时不传参，后续节点找不到参数可能会报错。

添加默认参数可以解决该问题。

image.png

API 参数定义，接口开放了四个参数：

date：日期参数，格式：2025-10-01

keyword: 关键词，查询问题关键字。

pageSize: 页容量，默认 20 条

pageToken: 飞书表格查询的分页参数。

category:  分类参数，预设了几种问题类型：

安装部署

节点功能

流程设计

集成认证

排错日志

参数合并节点 

为了方便后续接口使用参数，将多维表格参数和请求参数合并到一个对象中。

合并方式选择：All Possible Combinations 

image.png

Code 格式转换

节点作用：准备多维表格的查询参数。

根据飞书开发平台的文档：https://open.feishu.cn/document/docs/bitable-v1/app-table-record/search?appId=cli_a7999b144d38500b#requestBody

查询记录需要以下数据结构。

image.png

image.png

接下来使用下面这段代码把数据转换成要求的格式：

```javascript
for (const item of $input.all()) {

  const keyword = item.json['keyword']

  const date = item.json['date']

  const category = item.json['category']

  // 分类存在

  if (category) {

    return {

      filter: {

        "conjunction": "and",

        "conditions":[

          {

            "field_name":"分类",

            "operator":"is",

            "value":[category]

          },

        ]

      },

      sort: [

        {

          "field_name":"日期",

          "desc": true

        }

      ]

    }

  }

  // 1. 只有 date 存在

  // 2. 只有 keyword 存在

  // 3. date 和 keyword 都存在

    return {

      filter: {

        "conjunction": keyword && date ? "and" : 'or',

        "conditions":[

          {

            "field_name":"日期",

            "operator":"is",

            "value":[date]

          },

          {

            "field_name":"问题",

            "operator":"contains",

            "value":[keyword]

          }

        ]

      },

      sort: [

        {

          "field_name":"日期",

          "desc": true

        }

      ]

    }

 }

```

最终的效果如下：

image.png

表格查询

节点作用：查询多维表格中的数据。

参数配置：

image.png

image.png

查询结果验证

包含两个节点：条件判断，为空处理。

验证是否查到数据

image.png

未查到数据调用 Respond to Webhook 返回空数据。

image.png

结果数据转换

包含两个节点：Split Out 、Code 节点。

Split Out 节点：初步提出数据。

image.png

Code 节点：将 fields 对象中的数据转换成包含 ID/question/answer/explain/category/date 等字段的对象。

参考代码如下：

```javascript
// 每个字段都是一个数组，多个元素进行拼接。

const handleData = (items=[]) => {

  if (items && items.length <= 0) return ''

  return items.reduce((a, i) => {

    return a + i.text

  }, '')

}

let data = []

for (const item of $input.all()) {

  const fields = item.json.fields

  data.push({

    "ID": handleData(fields['ID']),

    "question":handleData(fields['问题']),

    "answer":handleData(fields['回答']),

    "explain":handleData(fields['解读']),

    "category": handleData(fields['分类']),

    "date": handleData(fields['日期'])

  })

}

return {

  data: data,

  has_more: $('查询数据').first().json.data.has_more || false,

  page_token: $('查询数据').first().json.data.page_token || ''

}

```

转换效果如下：

image.png

Respond to Webhook 

最后，将处理好的数据以 JSON 格式返回给接口调用者。

需要注意的：需要使用 JSON.stringify() 方法包裹转为字符串否则会报错。

配置如下：

image.png

## 第三阶段：搭建问题详情查询接口

工作流预览：

image.png

工作流逻辑：类似于《问题列表工作流》，该工作流只根据 ID 查询一条数据。

升级后工作流：

image.png

Webhook 节点

只需一个 id 参数。

image.png

请求方式：GET

PATH：/question

请求参数：id

数据处理节点

不多介绍了，截图看下配置吧！

image.png

Code 数据格式化

升级后，该节点废弃

image.png

表格数据查询

此处已升级，修改为“查询记录-通过记录ID”工具，替换批量查找工具。

只需查询一条数据。

image.png

升级前

image.png

升级后

image.png

结果数据转换

不同点：因为只有一条数据，只需返回一个对象。

```javascript
const handleData = (items=[]) => {

  if (items && items.length <= 0) return ''

  return items.reduce((a, i) => {

    return a + i.text

  }, '')

}

let data = {}

for (const item of $input.all()) {

  const fields = item.json.fields

  console.log('fields', fields)

  data = {

    "ID": handleData(fields['ID']),

    "question":handleData(fields['问题']),

    "answer":handleData(fields['回答']),

    "explain":handleData(fields['解读']),

    "category": handleData(fields['分类']),

    "date": handleData(fields['日期'])

  }

}

return {

  data: data

}

```

效果如下：

image.png

API 调用结果

image.png

## 第四阶段：接口调试测试

API 测试工具有很多种：Postman、Apifox 都可。

这里使用的是 Apifox。地址： https://app.apifox.com/

新建项目

项目命名为：n8n 应用

创建项目用于统一管理接口

image.png

新建接口

image.png

配置接口参数

image.png

接口调试

首先工作流那边需要启动。

image.png

## 第五部分：开发问答网站 TechQ

以下内容，对初学者不太友好，建议具备一定前端基础的同学阅读。

由于前端知识点较多较杂，这部分内容不会展开得非常详细，主要提供一些实现思路。

有同学会问，我不会前端页面开发怎么办？

别担心！我也不是从零开始开发的，推荐个使用起来还不错的方法——Coze空间。

我是根据一些想法让 Coze 空间设计一个初版的网站。

然后在初版的网站基础上借助 Claude Code + Kimi API 进行开发的。

Coze空间-网站初始化

地址：https://space.coze.cn/

设计并开发一个科技风格的网站，用于展示问题、回答、解读等字段。

支持：搜索，分类等。

然后一键优化

image.png

扣子空间生成网站效果：

image.png

下载项目代码，扣子空间是以 React + TypeScript 创建的项目。

image.png

解压下载的项目文件，重命名为 TechQ。

进入项目文件夹 TechQ 中，执行命令 npm i 安装依赖，然后执行 npm run dev 可以启动服务。

前提是你本地已经安装过 Node 环境。

二次开发-绑定 n8n 接口

接下来我们会在此基础上绑定 n8n 的 webhook 接口

/questions：获取问题列表接口

/question: 获取问题详情接口

项目目录结构如下：

image.png

项目只有两个界面：

首页：问题列表，支持按照关键词、分类搜索。

详情页：查看问题、回答、AI解读等。

根据接口能提供的内容，对 Coze 空间创建的项目进行简单的修改。

最终效果

列表页：

image.png

详情页

image.png

这部分不想讲得太细，前端的知识太多一时半会也讲不明白。

只需知道这块调整了 Coze 空间创建的界面，然后将 n8n webhook 链接绑定到网站上。

打包静态文件

在 TechQ 项目文件下执行命令：npm run build:client 打包。

打包生成的文件，后面部署会用将这些文件上传到服务器。

image.png

问题：打包后，请求界面提示找不到文件？

解决方案：在 vite.config.ts 中设置相对基础路径。使用 "base": "./" 或 "base": "" 设置相对基础路径。

踩过的坑

本地部署的 n8n 提供 WebHook 即使通过 ngrok 内网穿透也无法请求？

错误提醒

你即将访问 unfloundering-crestfallenly-jadwiga.ngrok-free.dev, served by 2407:cdc0:d002::195. This website is served for free through ngrok.com. You should only visit this website if you trust whoever sent the link to you. (ERR_NGROK_6024)

你看到的这个页面并不是你访问的网站本身，而是 ngrok 免费隧道服务在浏览器层面插入的一个中间警告页。它的目的是提醒用户：你即将访问一个由第三方用 ngrok 发布的临时隧道，请自行确认可信后再继续。

由于 ngrok 的安全权限，需要用户信任后才能正常访问，作为 webhook 接口无法进行信任确认，导致无法使用。

解决方案：将 webhook 工作流部署到在线服务上，使用的 https://zeabur.com/，可以参考我之前写的文章：玩转n8n之②：还在本地部署 n8n 吗？推荐试试 Zeabur 免费部署实操教程。

本地调试时，会出现跨域问题？

解决方案：通过修改 vite.config.ts 设置代理。如下：

image.png

将包含 /webhook 的请求地址，映射到 http://localhost:5678/webhook 上，避免出现跨域。

## 第六部分：上线部署网站

部署方案我在 零代码，免费部署，我是如何开发上线初中数学知识点网站的？这篇精华文章中写过。

为了文章的完整性，这里也添加进来。

使用阿里云免费的对象存储服务部署前端静态界面。

注意：必须自定义域名，才能通过链接打开网站。

如果不用自定义域名，会直接下载文件而无法预览。为了正常展示网页，所以必须绑定域名。绑定的域名，必须已经备案

阿里云对象存储OSS

阿里云：https://www.aliyun.com

登录阿里云平台，可以直接通过支付宝、淘宝扫码登录。

image.png

登录后，点右上角“控制台”，进入控制台界面，找到“对象存储OSS”。

image.png

创建 Bucket 容器及配置参数

接下来创建 Bucket 容器，用于存储静态网站文件。

首先，进入对象存储OSS控制台，选择 Bucket 列表创建 Bucket。

image.png

创建 Bucket 时，需要填写很长的表单，有些同学可能会头疼。其实，我们可以点击“快捷创建”，填写 Bucket 名称，完成创建即可。因为，很多参数后期可以修改，暂时用不着按照默认的即可。

image.png

上传静态文件

在文件列表中上传静态文件，需要注意放在根目录下。

image.png

拖拽前面打包的静态文件

image.png

上传到 Bucket，将文件拖拽上去。点击上传文件等待完成。

image.png

上传完成

image.png

这一步比较简单，就是把之前打包的静态文件上传到 Bucket 文件列表中。

配置静态网站托管

关闭阻止公共访问

image.png

设置读写权限：公共读

image.png

静态页面配置，默认首页

image.png

自定义域名

为什么需要配置域名？

出于安全考虑，当您通过 Bucket默认域名 访问某些文件时，可能会触发强制下载或禁止下载。如果您希望在浏览器中正常预览或下载这些文件，您需要为Bucket绑定自定义域名，并通过自定义域名访问OSS文件。绑定自定义域名不会影响Bucket默认域名，您可以继续通过Bucket默认域名访问OSS文件。

# OSS 自定义域名绑定全流程

不绑定自定义域名的话，文件只会直接下载，没法在浏览器里预览。要让网页正常显示，绑定域名是必经之路。

另外，用来绑定的域名必须先完成 ICP 备案。

本文默认你已经拥有域名，并且备案工作已完成。

打开 Bucket 配置里的“域名管理”页面，平台已经给出了绑定流程，照着步骤做就行。

image.png

接下来，我以三级域名 techq.itlee.top 作示例，演示完整操作。

image.png

若你的域名是在阿里云注册的，输入域名并通过系统检测后，平台会自动完成 DNS 解析记录添加，后面的步骤可以跳过。

image.png

我的域名也是在阿里云购买的，直接进域名控制台配置即可。

image.png

在域名控制台添加解析记录

进入域名控制台，在域名列表里找到你已购买的域名，点击旁边的“解析”按钮。

image.png

添加解析记录

记录类型选择 CNAME，把当前域名指向 OSS Bucket 的域名。

注：上方截图可能版本略旧，但操作逻辑没有变化。

image.png

获取 OSS Bucket 域名

image.png

将域名添加到 OSS Bucket

把刚才配置好的域名填入 Bucket 中。（注：如果之前已添加过，系统会给出重复提示）

image.png

配置完成后，回到 Bucket 域名管理页面检查域名状态，如下图所示，即代表配置成功。

image.png

这样，静态网站就部署完成了，可以通过 http://techq.itlee.top/ 访问。

五、总结

本案例借助 Chatlog 导出🛰️聊天记录，使用 n8n 搭建流程（数据采集 → 写入多维表格 → 生成 Webhook 接口 → 前端调用），再由 AI 对问题进行分析总结，最后通过阿里云对象存储部署静态站点 TechQ。

这个方案还存在不少不足，但作为练手项目已经够用了。

优势方面：

原型搭建快——n8n 可视化编排，开发效率高

成本低——不需要单独开发后端

集成能力强——n8n 自带大量数据处理节点

维护方便——工作流可视化，上手容易

不足之处：

性能存在瓶颈——n8n 不适合高并发场景，请求超过 10 个就会排队

功能受限——较复杂的业务逻辑较难实现

安全性一般——n8n 的认证与授权机制相对简单

扩展性较弱——存在单点故障风险

案例分享到此结束，希望能给你带来一些启发！

最后，特别感谢“赚钱”学习平台，感谢教练、领队等耐心解答，祝“赚钱”越来越好！