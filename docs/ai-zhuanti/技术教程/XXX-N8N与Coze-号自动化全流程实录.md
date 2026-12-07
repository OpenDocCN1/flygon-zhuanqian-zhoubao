# XXX：N8N与Coze👸号自动化全流程实录

嗨，我是XXX。11月10日，龙哥在社区发布了一篇关于N8N的讨论帖，引发了不少朋友的关注。帖子里提到的“担心有难度”和“怕学不会”等顾念，正好击中了我的灵感点。

我以👸号垂直小号自动化为例，在N8N和Coze两个平台上各自完整跑通了一套从选题到草稿箱的“六合一”全流程，并把过程中遇到的所有坑都逐一攻克。本文最大的特点是“完整”且“透明”：搭建这个“六合一”工作流所需的全部踩坑实录、可用提示词、JSON配置以及核心代码，全部原文分享，不保留任何私货。

这个“六合一”流程包含六个环节：

1. 【自动选题】：抓取爆款内容，并拆解其走红原因。
2. 【AI分析爆款】：基于数据帮你做出选题决策。
3. 【自动素材抓取】：解决“内容空洞”问题。
4. 【AI写作】：生成带有人类风格的原创稿件。
5. 【AI作图】：自动生成配图，并上传至🛰️图床。
6. 【AI排版发布】：完成全部繁琐排版，直接存入👸号草稿箱。

读完这篇教程，你将掌握：

1. 一套完整的“👸号垂直小号自动化”搭建逻辑（涵盖选题、分析、素材采集、写作、作图、发布全过程）。
2. N8N篇：如何从零开始搭建，以及解决JSON转义、二进制文件上传等常见难点。
3. Coze篇：如何绕过Coze的局限，利用“5步查询法”和自制插件，复刻N8N的功能。
4. 两个平台在处理“重度”自动化任务时的核心差异、优劣对比以及选型参考。

如果你想系统学习“全流程”自动化，或者正在Coze与N8N之间犹豫如何选型，这篇内容非常适合你。

3万字保姆级教程已上传飞书，详情请移步查看。

#👸号运营# #Coze# #n8n# #工作流# #选题分析# #保姆级教程# #垂直小号#

---

### N8N与Coze实测：AI👸号全自动写作流落地指南（附避坑手册）

各位好，我是XXX，一名工作流实践者，正与盖子携手组建团队，深入探索教育智能体领域。

最近“AI赚钱”圈子被龙哥在11月10日发起的投票——“N8N是否拥有碾压式超级优势？”——彻底点燃。N8N的热度持续升温，让我想到了一个极佳的“内容永动机”构思：垂直小号 + 自动化。

我花了整整7天，将这个想法落地为一套可实操的“六合一”超级工作流。它与市面上那些只能跑部分环节的“玩具”方案，根本区别在于真正打通了从选题到👸号草稿箱的“最后一公里”。

这套“六合一”流程具体如下：

1. 【自动选题】：自动抓取爆款，并告诉你它为何火爆。
2. 【AI分析爆款】：辅助你做出选题决策。
3. 【自动素材抓取】：解决“内容很空”的痛点。
4. 【AI写作】：生成“人模人样”的稿子。
5. 【AI作图】：自动配图，并推送到🛰️图床。
6. 【AI排版发布】：干完所有脏活，直接丢进👸号草稿箱。

这，才配得上“👸号自动化完全体”的称号。

（这个“垂直小号 + 自动化”的顶层思路，源自千寻有术老师的授权，特此致谢！）

接下来，我将使用N8N和Coze两款工具，手把手带你搭建这套“👸号专属工作流”。我们现在进入实操环节。

---

### 第一阶段：搭建自动化“弹药库”

动手之前，必须把所需工具与账号全部准备齐全。这一步出错，后续100%会报错。

#### 一、部署N8N运行环境

N8N是整套自动化的核心引擎，请在本地电脑或云服务器上完成安装，推荐使用Docker方式。

安装步骤网上教程众多，此处不再赘述，默认你已经能通过`http://localhost:5678`访问N8N。

**关键步骤：安装飞书社区节点**

N8N原生不支持飞书操作，需要安装社区插件。

打开N8N界面，点击左下角的【Settings】（设置）。

image.png

选择【Community Nodes】（社区节点）。

点击【Install a community node】（安装社区节点）。

在弹出的输入框中，填入：`n8n-nodes-feishu-lite`

image.png

点击【Install】。

⚠️ **避坑提示**

安装完成后，必须重启N8N服务（如果是Docker部署，则重启容器）。否则新安装的飞书节点在N8N中将找不到。

#### 二、构建飞书数据中台

我们采用飞书多维表格作为数据存储中心，用于保管文章、素材、图片链接等信息。

**步骤1：导入表格模板**

获取N8N飞书模板（副本.base），进入飞书云盘，点击“创建”->“多维表格”，然后在右上角“...”选择“导入”，导入该模板。

image.png

**步骤2：获取表格Token和ID（记入小本本）**

打开刚导入的表格，观察浏览器地址栏：

`https://...feishu.cn/base/[这里是表格Token]?table=[这里是表格ID]`

image.png

将这两个值复制到你的备忘录中。

**步骤3：创建飞书机器人（App）**

进入“飞书开放平台”（https://open.feishu.cn/?lang=zh-CN），登录后进入【开发者后台】。

点击【创建应用】，选择【企业自建应用】。

image.png

应用名称随意，例如“我的N8N助手”。

**步骤4：开通权限并获取凭证**

在应用后台，点击【权限管理】。

image.png

找到【云文档】和【多维表格】，将其下的所有权限全部打开（全勾上！）。

image.png

点【版本管理与发布】，【创建版本】（版本号写1.0.0），然后立即发布。

点【凭证与基础信息】，将App ID和App Secret复制到你的小本本。

image.png

**步骤5：机器人绑定表格**

回到你的多维表格，点击右上角“...”，选择【更多】->【添加文档应用】。

image.png

搜索你刚创建的机器人名称（“我的N8N助手”），点击它。

image.png

确保权限是【可编辑】，然后点击【添加】。

image.png

#### 三、配置🛰️👸号发布权限

💡 **重要提示：**

这一步不需要你的👸号认证！只需要是个人订阅号，并且已实名即可。

登录你的🛰️👸号开发者后台（https://developers.weixin.qq.com/platform?tab1=basicInfo&tab2=dev）。

往下滑，找到【👸号】

image.png

获取AppID：把【👸号开发信息】里的AppID(应用ID)复制到小本本。

image.png

配置IP白名单：在同一页往下找，找到【IP白名单】，点击“修改”。

如果你是本地测试（localhost），直接填：`0.0.0.0/0`（代表允许所有IP，仅限测试）。

image.png

image.png

#### 四、申请第三方API密钥

**AI大模型（阿里百炼）**

地址：https://bailian.console.aliyun.com/?tab=model#/api-key

获取：登录后，左下角【密钥管理】，创建密钥。把AccessKey Secret复制到小本本，后文统称“阿里AIKey”。

image.png

注意：在N8N中使用时，格式是`Bearer 你的key`（Bearer后面有一个空格）。

**素材抓取（秘塔搜索）**

地址：https://metaso.cn/search-api/api-keys

获取：登录后，点击顶部【API】，复制你的API key。

image.png

注意：在N8N中使用时，格式是`Bearer 你的key`（Bearer后面有一个空格）。

**👸号爬虫（极致了数据）**

地址：https://dajiala.com/main/interface?actnav=0

获取：登录后，正下方即可看到，复制API Key。

image.png

⚠️ **避坑警告**：这家只送1块钱，根本不够用！建议你先充个20块，不然第一个工作流就会因为欠费卡住。（别问我怎么知道的...）

好了，“弹药库”准备完毕。

你现在的小本本上应该有以下关键凭证：

- 飞书表格Token
- 飞书表格ID
- 飞书App ID
- 飞书App Secret
- 🛰️AppID
- 🛰️AppSecret
- 阿里AIKey
- 秘塔搜索Key
- 极致了数据Key

检查一下，如果都齐了，我们就正式开始搭建第一个工作流：【选题灵感库】！

好的，我们正式开始撰写教程！

---

## N8N自动化实战篇

### 工作流（一）：选题灵感库（爬取同行爆款）

我们要实现的目标很清晰：输入关键词，自动爬取多篇👸号文章，然后把结果存进飞书多维表格。

**第一步：搭建启动面板（Set节点）**

Set节点就像这个工作流的总闸。在这里要预设要抓取的关键词、数量，以及之前准备好的API密钥和Token。

先在N8N里新建工作流，点击加号插入一个Set节点。

在参数设置里，选择Manual Mapping模式，然后点击Add Field，逐一填入下面5个字段：

- 关键词（String）：填“AI工作流”或任何你想抓取的词
- 抓取条数（Number）：填40，数量不用太多
- 极致了API（String）：粘贴你的极致了API Key
- 飞书表格Token（String）：粘贴你的飞书表格Token
- 飞书表格ID（String）：粘贴你的飞书表格ID

💡 **避坑提示**：

抓取条数的类型(Type)务必选Number，不能是String。另外，这个数字必须是20的倍数（20、40、60等），否则后续计算会报错。

填完后，点右上角的【Execute step】运行，检查OUTPUT输出是否包含这5个值。

**第二步：用Code节点算出要循环几次**

极致了API一次只能返回20条数据。如果要抓40条，就需要爬2页。这个Code节点就是用来算总页数（比如40除以20等于2页），并输出一个列表，让N8N按照这个次数循环。

image.png

语言选JavaScript，代码如下：

```javascript
// 教程中的代码是：

// const items = [];

// const page = $json.抓取条数 / 20;

// for(let i = 1; i <= page; i++){

//   items.push({

//     "page": i

//   })

// }

// return items;

// 我们可以用一个更现代的n8n写法，效果一样：

const pageCount = $json.抓取条数 / 20;

const items = [];

for (let i = 1; i <= pageCount; i++) {

  items.push({ 

    json: { 

      page: i 

    } 

  });

}

return items;
```

运行一下。如果上一步抓取条数填的是40，输出应该显示2个Items。

**第三步：加上Loop Over Items节点开启循环**

这是实现多次爬取的循环器。

image.png

在Code节点后面，点击加号添加Loop Over Items节点。

不需要任何配置，直接关掉设置窗口即可。

🔍 **关键知识点**

新版N8N可能会提示“可能不需要这个节点”，因为系统默认会对多条数据自动循环。但这里必须保留！因为在工作流的最后一步（第6步），我们需要把数据线连回这个节点，形成闭环。

**第四步：用HTTP节点调用“极致了”API**

在循环体内部，根据Set节点的关键词和Loop节点的页码，真正发起爬取请求。

image.png

image.png

在Loop Over Items节点后面的加号上，添加HTTP Request节点。

参数设置如下：

Method: POST

URL: `https://www.dajiala.com/fbmain/monitor/v3/kw_search`

Send Headers: 开启

Specify Headers: Using Fields Below

Name: Content-Type

Value: `application/json`

Body Content Type: JSON

Specify Body: Using JSON

JSON部分必须切换到fx (Expression)模式，然后粘贴：

```json
{
    "kw": "{{ $('Edit Fields').item.json['关键词'] }}",
    "sort_type": 1,
    "mode": 3,
    "period": 7,
    "page": {{ $json.page }},
    "key": "{{ $('Edit Fields').item.json['极致了API'] }}"
}
```

⚠️ **避坑实录**：key vs token，String vs Number

“极致了”API V3版本要求使用key作为凭证，而不是token。

page是数字，{{...}}外面不能加双引号。

记得给“极致了”充值！送的1块钱不够用，会报错balance not enough。（别问我怎么知道的...）

运行一下。OUTPUT应该显示1个Item，json数据里包含一个data列表。

**第五步：Code节点做数据清洗与字段映射**

“极致了”API返回的字段名（比如t_title）和飞书表格的列名（比如标题）对不上，而且数据类型也不匹配（比如read是字符串）。这个节点负责“翻译”和清洗数据。

image.png

在HTTP Request节点后面添加Code节点。

语言选JavaScript，代码如下：

```javascript
// 这是一个“转义”函数，专门处理特殊字符

function escapeJSON(str) {

  if (typeof str !== 'string' || str === null) {

    return str; // 如果不是字符串（比如数字）或为空，就直接返回

  }

  return str.replace(/\\/g, '\\\\')  // 1. 转义反斜杠

            .replace(/"/g, '\\"')   // 2. 转义双引号 (这就是害您崩溃的元凶!)

            .replace(/\n/g, '\\n')   // 3. 转义换行符

            .replace(/\r/g, '\\r')   // 4. 转义回车符

            .replace(/\t/g, '\\t');  // 5. 转义制表符

}

// --- 您的老代码，但加了转义 ---

const articles = $json.data;

const formattedData = [];

for (const article of articles) {

  const newItem = {

    // 关键：对所有【字符串】字段使用转义函数

    "标题": escapeJSON(article.title),

    "文章链接": escapeJSON(article.url),

    "正文": escapeJSON(article.content),

    "发布时间": escapeJSON(article.publish_time_str),

    "公众号名称": escapeJSON(article.wx_name),

    "分类": escapeJSON(article.classify),

    // 【数字】字段不需要转义

    "阅读量": Number(article.read) || 0,

    "点赞数": Number(article.praise) || 0,

    "在看数": Number(article.looking) || 0

  };

  formattedData.push(newItem);

}

// 保持输出20 Items

return formattedData;
```

运行。OUTPUT应该是1个Item，json.data里装着20篇已经清洗好的文章。

**第六步：用Feishu Lite节点批量写入飞书表格**

把上一步清洗好的20条数据，一次性批量写入飞书。

image.png

在Code（数据清洗）节点后面添加Feishu Lite节点。

参数配置：

Credentials（凭证）：选择你创建的飞书机器人。

Resource: 多维表格

Operation: 新增记录 (Record: Batch Add)

多维表格Token：fx表达式输入`{{ $('Set').item.json['飞书表格Token'] }}`

多维表格ID：fx表达式输入`{{ $('Set').item.json['飞书表格ID'] }}`

请求体JSON（Request Body JSON）：

必须切换到fx (Expression)模式。

粘贴以下代码：

```javascript
{

  "fields": {

    "标题": "{{ $json['标题'] }}",

    "文章链接": "{{ $json['文章链接'] }}",

    "正文": "{{ $json['正文'] }}"

  }

}
```

# N8N×飞书：三套自动化流程，让内容运营彻底解放双手

每天人工把文章逐条录入飞书表格，再逐个丢给AI评分，最后还要手动上网搜集素材？基于N8N的三套自动化工作流，能把这些重复劳动全交给机器。从一次性把几十篇内容写入多维表格，到AI自动打“爆款分”并回写，再到关键词驱动的全网素材抓取，环环相扣，效率直接翻倍。

---

## 第一部分：一次性把几十篇文章写进飞书

批量导入的关键不在于循环次数，而在数据结构对不对。

在脚本节点里，把20篇文章直接组织成 `{ json: { data: [ ...20篇文章... ] } }` 这种嵌套结构。

飞书轻节点在表达式模式下能自动识别数据形态。当它拿到 `{ "data": $json.data }` 并判断 `$json.data` 是数组时，会自动开启批量写入机制。

这样做有三大好处：
- 只需1次API调用，就能写入20条记录；
- 彻底规避“网络超时 (connection closed)”问题；
- 绕过JSON转义导致的报错。

收尾：把飞书轻节点右侧的输出圆点，连回“循环处理每项”节点左侧的输入圆点，构成闭环。保存工作流后点击【执行工作流】，打开飞书表格，40篇文章会瞬间全部导入。

image.png

---

## 第二部分：让AI给每篇文章打“爆款分”

这一阶段目标：自动读取已存在飞书里的全部文章，让N8N逐条把内容“喂”给AI，分析爆款潜力、用户画像、核心关键词，并把结果更新回对应行。

### 步骤 1：变量设置节点——准备“钥匙”

作用：把本流程需要的所有凭证集中存放。

在“设置字段”中添加3个字符串字段：
- 名称: 阿里AIKey，值: [粘贴你的阿里百炼AccessKey Secret]
- 名称: 飞书表格Token，值: [粘贴你的表格Token]
- 名称: 飞书表格ID，值: [粘贴你的表格ID]

运行一次即可。

image.png

### 步骤 2：飞书轻节点——读取全部文章

作用：把之前存入飞书的全部文章（共40条）一次性读出来。

配置：
- 凭证：选择“我的飞书机器人”
- 资源：多维表格
- 操作：查询记录 (Record: List)
- 多维表格Token：表达式 `{{ $json['表格token'] }}`
- 多维表格ID：表达式 `{{ $json['表格id'] }}`
- 请求体JSON：切换到表达式模式，输入 `{"page_size": 100}`

运行后，输出应显示40个条目。

image.png

### 步骤 3：循环处理每项节点——开启逐条处理

因为要对40篇文章分别进行AI分析和数据更新，必须启用循环节点。

在飞书轻节点之后添加循环处理每项节点，无需额外配置，直接关闭窗口。

image.png

### 步骤 4：脚本节点（循环内）——给AI打包数据

在循环内部，提取当前文章的标题、正文等字段，并用JSON.stringify将其序列化为字符串，返回一个名为 `stringifiedArray` 的字段，供下游节点调用。

配置：
- 语言：JavaScript
- 代码：粘贴处理逻辑代码（提取目标数组并序列化，返回 `stringifiedArray` 字段）

运行后，输出应为1个条目。

image.png

### 步骤 5：HTTP请求节点（循环内）——调用AI做分析

将上一步准备好的字符串发给AI，完成爆款潜力评测。

配置：
- 方法：POST
- 地址：`https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions`
- 头部：Authorization，表达式 `Bearer {{ $('编辑字段').item.json['alikey'] }}`
- 内容体（JSON，表达式模式）：模型选用 `qwen-plus`；系统角色要求AI严格按指定JSON架构输出，不得产生多余注释；用户角色下达具体指令——给定包含ID、标题、正文、发布时间、分类、点赞数等信息的数据，分析爆款潜力、用户画像、文章目标、关键词。输出要求：每条文章打一个爆款评分（0–100），给出一句话爆款理由，给出用户画像和文章目标，提取核心关键词。输出格式必须是纯JSON，字段为 `{ 爆款指数: 0~100数字, 爆款理由:'XXXXX', 用户画像:'XXXX', 文章目标:'XXXX', 关键词:'XX XX XX' }`，缺失信息用合理缺省值。

运行后，输出应为1个条目，即AI返回的JSON字符串。

image.png

### 步骤 6：脚本节点（循环内）——解析并清洗AI回复

这是容易踩坑的关键步骤。AI返回的JSON字符串可能包含特殊字符，必须先用 `JSON.parse` 解析，再调用 `escapeJSON` 做转义清洗，才能安全写入飞书。同时要注意字段映射：AI返回的“关键词”需对应到飞书表格中的“核心关键词”。

配置：
- 语言：JavaScript
- 代码：粘贴转义函数与安全处理代码。最终输出包含核心关键词、爆款指数等5个字段。

运行后，输出应为1个条目，包含干净的字段数据。

image.png

### 步骤 7：飞书轻节点（循环内）——写回表格

将清洗后的AI数据，更新回飞书表格的对应行。

配置：
- 凭证：选择“我的飞书机器人”
- 操作：更新记录 (Record: Update)
- 多维表格Token：表达式 `{{ $('编辑字段').item.json['表格token'] }}`
- 多维表格ID：表达式 `{{ $('编辑字段').item.json['表格id'] }}`
- 记录ID：表达式 `{{ $('循环处理每项').item.json.ID }}`
- 请求体JSON（表达式模式）：将AI爆款指数、AI爆款理由、用户画像、文章目标、关键词分别写入对应字段。

image.png

### 步骤 8：闭环并运行

把更新节点右侧的输出圆点，连回循环处理每项节点左侧的输入圆点。

保存工作流，点击【执行工作流】。这个流程跑起来比较慢，40篇文章大约需要5–10分钟。你可以打开飞书表格，看着AI分析结果一行一行被填满。

好了，我们继续！

（XXX，你对工作流二中JSON错误的分析和总结完全正确！你已经彻底掌握了N8N里最关键的“数据安全”问题。现在我们把这个经验应用到接下来的所有流程中。）

---

## 第三部分：素材收集——AI提取关键词 + 全网抓取

这一步是“人工+AI”的协同模式。先从飞书里手动挑选一篇“爆款潜力股”，再让N8N自动抽取该文章的核心关键词，用这些词去全网抓取相关资料，最后存回飞书。

image.png

### 手动操作：锁定种子文章

打开飞书多维表格，在跑完上一个工作流的数据里，选中一篇你最想改写的文章。找到它最左侧以“rec”开头的记录ID，复制下来备用。

（请新建一个空白工作流）

### 步骤 1：变量设置节点——配置中心（含人工选择）

作用：配置本流程所需的全部Key，最关键的是填入你手动选择的文章ID。

“设置字段”添加4个字符串字段：
- 名称: 飞书表格Token，值: [粘贴你的表格Token]
- 名称: 飞书表格ID，值: [粘贴你的表格ID]
- 名称: 选中文章ID，值: [粘贴刚才复制的 rec... ID]
- 名称: 搜索接口key，值: Bearer [粘贴你“秘塔搜索”的API Key]

运行一次。

💡 格式提醒：搜索接口key的值中，Bearer与Key之间必须有一个空格，这是秘塔API的认证规范。

image.png

### 步骤 2：飞书轻节点——读取种子文章

根据上一步变量设置节点中指定的选中文章ID，抽取该行全部数据。

配置：
- 凭证：选择“我的飞书机器人”
- 操作：查询记录-通过记录ID
- 多维表格Token：表达式 `{{ $json['飞书表格Token'] }}`
- 多维表格ID：表达式 `{{ $json['飞书表格ID'] }}`
- 记录ID：表达式 `{{ $json['选中文章ID'] }}`

运行后，输出应显示1个条目，其中json数据包含该文章的完整字段。

image.png

### 步骤 3：脚本节点——提取并拆分关键词

在飞书轻节点之后添加脚本节点，充当“关键词提取器和拆分器”。

配置：
- 语言：JavaScript
- 代码：粘贴调试好的代码（读取“关键词”字段，替换全角空格和标点，拆分成独立关键词，去重后输出多个条目，每个格式为 `{ "json": { "keyword": "..." } }`）

运行后，输出应显示多个条目（例如3个或5个）。

image.png

### 步骤 4：循环处理每项节点——启动关键词循环

为上一步输出的每一个关键词执行一次搜索操作。

在脚本节点之后添加循环处理每项节点，无需配置，直接关闭窗口。

🔍 关键知识点：这个节点负责“分发”任务，还会提供一个“完成”分支，让你在所有搜索全部结束后，再进行“打包汇总”。

image.png

### 步骤 5：HTTP请求节点（循环内）——调用“秘塔搜索”

在循环内部，用当前关键词去全网搜索。

在循环处理每项节点之后的+号上添加HTTP请求节点。

配置：
- 方法：POST
- 地址：`https://metaso.cn/api/v1/search`
- 头部（使用下方字段模式）：
  - Authorization：表达式 `{{ $('编辑字段').item.json['搜索接口key'] }}`
  - Accept：`application/json`
- 内容体：内容类型选JSON，指定内容体选使用JSON，切换到表达式模式，粘贴以下JSON：

```json
{
  "q": "{{ $json.keyword }}",
  "scope": "webpage",
  "includeSummary": true,
  "size": "1",
  "includeRawContent": true,
  "conciseSnippet": true
}
```

运行后，输出应为1个条目，其中json包含 `webpages` 数组（即搜索结果）。

image.png

### 步骤 6：脚本节点——打包并清洗素材

这是本工作流的“汇总”节点。它会等待所有循环搜索完成后，把返回的 `content` 或 `summary` 合并在一起，清洗掉URL和Markdown格式，并准备好更新飞书所需的全部字段。

---

这套三步走的N8N自动化工作流，就能把你的内容生产从繁琐手动中解放出来。从批量导入、AI评估到素材采集，每一环都能大幅提效。赶紧动手搭建吧！

# N8N + 飞书：AI 自动写稿配图全流程实操

循环节点跑完后，点击界面上的“+”按钮，新增一个 Code 节点。

连线要点：找到循环节点底部的 done 输出端，拖一条连线到该 Code 节点。

节点配置如下：运行语言选 JavaScript，代码区粘贴下面这段已经优化好的脚本：

```javascript
// 1. 收集所有 item 的 webpages[].content

const items = $input.all();

const contents = items.flatMap(it => {

  const pages = it.json?.webpages ?? [];

  return pages

    .map(p => p?.content || p?.summary || "")

    .filter(Boolean);

});

// 2. 清理：去掉 URL 和 Markdown 链接

const cleanContents = contents.map(c => {

  return c

    // 去掉 markdown 链接 [文字](http://xxx)

    .replace(/\[.*?\]\(https?:\/\/.*?\)/g, "")

    // 去掉裸露的 http/https 链接

    .replace(/https?:\/\/\S+/g, "")

    // 去掉多余的空格

    .trim();

});

// 3. 拼接成一个大字符串，用换行隔开

const combined = cleanContents.join("\n\n");

// 4. 从“人工选中文章”节点取 token 和 ID

const src = $('Edit Fields').first().json;

const 表格token = src['飞书表格Token'];

const 表格ID = src['飞书表格ID'];

// 5. !! 【BUG修正处】!!

//    我们给它起的名字是 '选中文章ID'

const 记录ID = src['选中文章ID'];

// 6. 返回所有需要的数据

return [{

  json: {

    表格token,

    表格ID,

    记录ID,

    合并内容: combined

  }

}];
```

运行该节点。预期返回 1 条数据，字段包括 表格token、记录ID 与 合并内容。

## 步骤 7：Feishu Lite 节点——把素材写回表格

用途：把上一步整理好的合并内容，更新到飞书多维表格中被选中的那一行数据。

image.png

在 Code_Packager 节点之后，插入一个 Feishu Lite 节点。

参数设置：

凭证（Credentials）：你的飞书机器人  
操作（Operation）：更新记录  
多维表格 Token：fx 表达式 {{ $json.表格token }}  
多维表格 ID：fx 表达式 {{ $json.表格ID }}  
记录 ID（Record ID）：fx 表达式 {{ $json.记录ID }}

请求体 JSON（Body）：

务必切换到 Expression 模式。

```json
{
  "fields":{
    "素材":{{ $json['合并内容'].toJsonString() }}
  }
}
```

🔍 避坑指南

为什么必须用 .toJsonString()？因为抓取到的“素材”字段（$json.合并内容）通常含有双引号等特殊符号。

若在表达式里直接写 { "fields": { "素材": $json.合并内容 } }，飞书接口很可能因 JSON 格式非法而拒绝请求。

最稳妥的做法是：Expression 模式配合 {{ ... .toJsonString() }}，让 N8N 在发送前对长字符串做安全转义。

---

## 工作流（四）：AI 稿件自动生成

本章目标：让 N8N 自动抓取飞书表格同一行里的全部素材（原文、AI 分析、新增素材），把它们拼成一个超级 Prompt 交给 AI，生成带 HTML 排版的新文章、新标题，以及配图提示词，最后再写回飞书。

image.png

### 步骤 1：Set 节点——配置中心

用途：预先配置本项目需要的所有密钥与 ID。

在 Set 节点中，Fields to Set 添加以下 4 个字符串字段：

- Name: 阿里AIKey，Value: [粘贴你的阿里百炼 AccessKey Secret]  
- Name: 飞书表格Token，Value: [粘贴你的表格 Token]  
- Name: 飞书表格ID，Value: [粘贴你的表格 ID]  
- Name: 选中文章ID，Value: [粘贴你一直在用的那个 rec... ID]

运行一次。

### 步骤 2：Feishu Lite 节点——抓取全部素材

用途：把选中那一行的全部数据（原文、AI 分析、新素材等）一次性读出来。

image.png

配置节点参数：

凭证：我的飞书机器人  
Operation: 查询记录-通过记录 ID  
多维表格 Token：fx 表达式 {{ $json['飞书表格Token'] }}  
多维表格 ID：fx 表达式 {{ $json['飞书表格ID'] }}  
记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

运行。OUTPUT 应该显示 1 条数据。

### 步骤 3：Code 节点——拼接超级 Prompt

用途：把所有素材（原文、素材、AI 分析）提取出来，合并成一个超长字符串，作为 Prompt 发送给 AI。

image.png

在 Feishu Lite 节点之后新增 Code 节点。

配置节点参数：

Language: JavaScript

Code：粘贴如下脚本：

```javascript
let a = "爆款理由：" + $input.first().json.data.records[0].fields["AI爆款理由"][0].text+"|"

let b = "文章目标：" + $input.first().json.data.records[0].fields["文章目标"][0].text+"|"

let c = "参考文章：" + $input.first().json.data.records[0].fields["正文"][0].text+"|"

let d ="用户画像："  +  $input.first().json.data.records[0].fields["用户画像"][0].text+"|"

let e = "素材：" + $input.first().json.data.records[0].fields["素材"][0].text+"|"

return [{

  data:a+b+c+d+e

}]
```

运行。OUTPUT 应为 1 条数据，data 字段里是合并后的长字符串。

### 步骤 4：HTTP 节点——调用 AI 撰写

用途：把上一步拼好的 Prompt “喂”给 AI。

image.png

image.png

在 Code 节点之后添加 HTTP Request 节点。

配置节点参数：

Method: POST

URL: https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

Headers:

Authorization: (表达式) Bearer {{ $('Set').item.json['阿里AIKey'] }}

Content-Type: application/json

Body (JSON，fx (Expression) 模式):

粘贴以下代码：

```json
{
  "model": "qwen-plus",
  "messages": [
    {
      "role": "system",
      "content": "You are a helpful assistant. When given a JSON array of article items, parse the array and evaluate each item for viral potential. Follow the user's output schema exactly and do not produce any extra commentary—only return valid JSON."
    },
    {
      "role": "user",
      "content": "你是一名资深新媒体写作专家，擅长公众号爆款文章的拆解与创作。我将提供以下信息：1. 同行文章（作为参考，分析其结构和亮点，但不能抄袭）。2. 爆款理由（同行文章为什么能火的核心要素）。3. 用户画像（目标读者是谁，他们的兴趣、痛点、需求）。4. 文章目标（比如：引发共鸣、提供干货、塑造权威、带动转化）。5. 关键词（文章必须包含的核心词）。6. 素材（文章可用的数据、案例、故事、观点）。你的任务：1. 根据以上信息写一篇【公众号原创文章】，必须原创，不能照搬同行文章。2. 借鉴同行文章的爆款元素（如开头钩子、节奏感），但要用新的表达方式。3. 文章要求：- 结构清晰：强烈代入感的开头、分点论述的正文、总结或行动号召的结尾。- 文风亲和、有温度，贴近目标用户的阅读习惯。- 内容既有干货信息（数据、案例、观点），又能引发情绪共鸣。- 自然融入关键词，避免生硬堆砌。内容里不要写标题，单独写标题。4、标题要求格式为[数字]+[人群]+[痛点]+[解决方案]=爆款标题。  输出要求：- 必须输出为 JSON 格式，结构如下：{ 'htmlContent': '这里放完整的 HTML 文章','content':'这里写正常的文章，内容和html一致，只是去掉标签，方便阅读。',Prompt':[{'text':'这里放图片提示词（只描述画面，不要文字）'},{'text':'...'}],title:'根据文章生成的爆款标题。'}- 具体规则：1. 'content' 部分必须是完整的公众号文章，使用 HTML 格式（包括标题、开头、正文、总结）。2. 'Prompt' 数组中必须包含至少 3 个以上插图点，每个对象里有详细的图片提示词。3. 图片提示词只描述画面场景或氛围，禁止出现文字（如海报、文案等字样）。4. 生成时不要输出任何解释说明，不要有 Markdown 代码块，只能输出符合要求的 JSON。5、文章的字数2000字左右。6、htmlContent和content开头不要写标题，直接引入开头场景。"
    },

{
      "role": "user",

      "content": {{ $json.data.toJsonString() }}

    }

  ]

} 
```

执行步骤。这一步会比较慢。OUTPUT 中 json.choices[0].message.content 里是 AI 返回的包含 article_html 的 JSON 字符串。

🔍 关键知识点

如果你输入的内容包含 /n \\ 等字符，但导入下一个节点后无法正常处理，可以尝试在输入变量后面加上 .toJsonString()。

image.png

image.png

### 步骤 5：Code 节点——处理 AI 返回

用途：AI 返回的是一个字符串（"{...}"），必须用 JSON.parse 把它转成 N8N 能识别的对象（{...}），并做适当清理，让输出更整洁。

image.png

在 HTTP Request 节点之后新增 Code 节点。

配置节点参数：

Language: JavaScript

Code：粘贴如下经过验证的脚本：

```javascript
// 拿到原始 JSON 字符串

const raw = $json["choices"][0]["message"]["content"];

// ！！！！！！！！！！！！

// 修复点：上游 AI 节点返回的 JSON 字符串中包含了无效的转义字符 \p

// 这会导致 JSON.parse() 失败。

// 我们在解析之前，使用正则表达式 /\\p/g (全局搜索) 

// 将所有非法的 \p 替换为 p，从而修复这个 JSON 字符串。

const cleanedRaw = raw.replace(/\\p/g, 'p');

// ！！！！！！！！！！！！

// 解析成对象

let parsed;

try {

  // 使用清理过的字符串进行解析

  parsed = JSON.parse(cleanedRaw); 

} catch (e) {

  throw new Error("解析失败: " + e.message);

}

// 把 Prompt 数组转成字符串

// 比如拼接成多行，每行一个提示词

let promptStr = "";

if (Array.isArray(parsed.Prompt)) {

  promptStr = parsed.Prompt.map(p => p.text).join("|");

}

// 给解析结果加一个字段

parsed.PromptString = promptStr;

// 输出结果

return parsed;
```

运行。OUTPUT 应为 1 条数据，json 里包含 htmlContent、content、PromptString 等字段。

### 步骤 6：Feishu Lite 节点——写回飞书

用途：把 AI 写好的文章、标题、提示词存回飞书表格。

image.png

在 Code（解析 AI）节点之后新增 Feishu Lite 节点。

配置节点参数：

凭证（凭证）：我的飞书机器人  
Operation: 更新记录 (Record: Update)  
多维表格 Token：fx 表达式 {{ $('Edit Fields').item.json['飞书表格Token'] }}  
多维表格 ID：fx 表达式 {{ $('Edit Fields').item.json['飞书表格ID'] }}  
记录 ID (Record ID)：fx 表达式 {{ $('Edit Fields').item.json['选中文章ID'] }}

请求体 JSON (Body)：

必须切换到 Expression 模式。

粘贴以下代码：

```json
{
  "fields":{

  "html原创正文":{{ $json.htmlContent.toJsonString() }},

"原创正文": {{ $json.content.toJsonString() }},

"图片提示词":{{ $json.PromptString.toJsonString() }},

"原创标题":{{ $json.title.toJsonString() }}

}}

```

🔍 避坑实录

为什么一定要用 .toJsonString()？这是我们的血泪教训。AI 生成的 HTML 或标题里几乎必然包含 " 或 \n 等特殊字符。

若直接在 fx 模式下写 { "fields": { "原创正文": $json.content } }，十有八九会报错（Expected ',' or '}'）。

.toJsonString() 是 N8N 的“安全转义”函数。它会把 <h1>"标题"</h1> 自动转义成 "<h1>\"标题\"</h1>"，确保 JSON 格式绝对正确。

---

（XXX，这个流程是咱们的“封神”之作，它把 AI 作图、图床上传、封面制作全自动化了。咱们之前在这儿踩了最多的坑，所以这部分的“踩坑实录”也最值钱！）

## 工作流（五）：AI 创作图片（获取图床 URL 与封面 ID）

本章目标：这个流程虽然较长，但逻辑非常清晰。

image.png

先从飞书里读出“图片提示词”（上一部分 AI 生成的）。

进入循环：为每个提示词调用 AI 作图，下载图片，再上传到🛰️临时素材库，拿到图片 URL。

循环结束后：把所有“正文图片 URL”打包。

循环结束后：单独取出第一张图，上传到🛰️永久素材库，拿到 media_id（用于封面）。

最后把“正文图片 URL 列表”和“封面 ID”存回飞书。

### 步骤 1：HTTP 节点——获取🛰️ Access Token

用途：我们需要先获取一次🛰️ access_token，因为后续所有上传操作都要用到它。

image.png

在 Start 节点之后，添加 HTTP Request 节点。

配置节点参数：

Method: GET

把黄色部分替换成你自己的：

https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid=🛰️AppID&secret=🛰️AppSecret

运行。OUTPUT 应该显示 1 条数据，json 里包含 access_token。

⚠️ 避坑提示：

这一步暂时不添加 Set 节点。理由是 Set 节点在手动运行时会覆盖 Start 节点的启动数据，而接下来的 Set 节点需要读取本 HTTP 节点返回的 access_token。

请检查 appid 和 secret 是否填正确，否则会报 40013 invalid appid 错误。

### 步骤 2：Set 节点——配置中心

用途：配置本项目所需的所有 Key 和 ID，并把上一步获取到的 access_token 保存下来。

image.png

在 HTTP Request（获取 Token）节点之后，添加一个 Set 节点。（请重命名为 Edit Fields，和教程保持一致）

配置节点参数：

Fields to Set：添加以下 6 个字符串字段：

# 飞书 AI 绘图自动化：n8n 提示词驱动🛰️图文全流程

动手搭建之前，请先在 n8n 中准备好以下凭据与标识（建议以变量形式统一管理）：

- 阿里百炼密钥（阿里AIKey）：[粘贴你的阿里百炼 AccessKey Secret]
- 飞书多维表格 Token：[粘贴你的表格 Token]
- 飞书多维表格 ID：[粘贴你的表格 ID]
- 目标文章记录 ID：[粘贴你一直在用的那个 rec... ID]
- 🛰️ accessToken（fx 表达式模式）：{{ $json.access_token }}（从上一步 HTTP Request 节点抓取）

变量就绪后，运行一次以完成初始化。

---

### 步骤 3：从飞书多维表读取图片提示词

**所用节点**：Feishu Lite（查询记录）

**本环节任务**：凭借选中的文章记录 ID，到飞书多维表里把【图片提示词】字段读出来。

**参数填写**：

- 操作类型：通过记录 ID 查询
- 多维表格 Token：{{ $json['飞书表格Token'] }}
- 多维表格 ID：{{ $json['飞书表格ID'] }}
- 记录 ID（Record ID）：{{ $json['选中文章ID'] }}

运行该节点，理应得到 1 条数据记录。

---

### 步骤 4：把提示词拆成独立条目

**所用节点**：Code（JavaScript）

**衔接位置**：紧接 Feishu Lite 节点之后

**本环节任务**：把飞书表格里存放的那段用竖线连接的提示词长串（比如“词1|词2|词3”），切分成多条独立记录，为后面的循环打基础。

请将下方脚本复制进节点：

```javascript
const text = $input.first().json.data.records[0].fields["图片提示词"][0].text
const parts = text.split("|");  // 按 | 分割
const result = parts.map(p => ({ prom: p.trim() }));
return result.map(r => ({ json: r }));
```

运行后，预期会产出多个 Items（例如提示词包含 3 个词时，输出 3 个 Items）。

---

### 步骤 5：启动图片循环

**所用节点**：Loop Over Items

**衔接位置**：Code 拆分节点之后

**本环节任务**：对上一步产出的每条提示词，都要跑一遍“AI绘图 → 下载图片 → 🛰️上传”这个完整子流程。

**配置说明**：无需配置，直接关闭窗口。

(接下来的 步骤 6-9 都在循环内部)

---

### 步骤 6：调用AI生成图片（循环内）

**所用节点**：HTTP Request（POST）

**衔接位置**：在 Loop Over Items 节点之后的 + 号上添加

**本环节任务**：使用阿里通义万相接口，依据当前的 prom 提示词生成一张图片。

**节点参数**：

- 请求方法：POST
- 接口地址：https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation
- 请求头 Authorization：Bearer {{ $('Edit Fields').item.json['阿里AIKey'] }}
- 请求体（JSON，fx (Expression) 模式）：

```json
{
  "model": "qwen-image-plus",
  "input": {
    "messages": [
      {
        "role": "user",
        "content": [
          {
            "text": "{{ $json.prom }}"
          }
        ]
      }
    ]
  },
  "parameters": {
    "negative_prompt": "",
    "prompt_extend": false,
    "watermark": false,
    "size": "1664*928"   
  }
}
```

运行后，应从 json.output.results[0].url 取出一个临时图片下载链接。

---

### 步骤 7：下载图片（循环内）

**所用节点**：HTTP Request（GET）

**衔接位置**：步骤 6 的 AI 作图节点之后

**本环节任务**：把上一步 AI 生成的那个临时图片地址下载下来，转成二进制文件。

**节点参数**：

- 请求方法：GET
- 图片地址：{{ $json.output.choices[0].message.content[0].image }}
- 响应格式：File（文件）
- 输出字段：data

运行后，预期输出显示为 [Data]。

---

### 步骤 8：上传至🛰️临时素材（循环内）

**所用节点**：HTTP Request（POST）

**衔接位置**：步骤 7 的下载节点之后

**本环节任务**：把刚才下载的图片传到🛰️的 uploadimg 接口，换取可用于正文的 http://mmbiz... 形式的链接。

**节点参数**：

- 请求方法：POST
- 接口地址：https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token={{ $('Edit Fields').item.json['🛰️accessToken'] }}
- 正文类型：Form-Data（multipart/form-data）
- 参数类型：n8n Binary File
- 字段名：media
- 数据来源字段：data（与步骤 7 对应）

运行后，返回的 json 中会包含一个新的 url 字段。

---

### 步骤 9：格式化URL+Prompt（循环内）

**所用节点**：Code（请将其重命名为 Code_Image_Result）

**衔接位置**：在 HTTP (上传临时素材) 节点之后添加 Code 节点

**本环节任务**：把生成的图片链接和对应的提示词拼成一体，形成类似 http://...url(提示词) 的字符串，以便后续 AI 排版环节使用。

请将下方代码粘贴进节点：

```javascript
const inputItems = $input.all();
const outputItems = [];

for (const item of inputItems) {
  try {
    const rawData = item.json;

    // 1. 检查并解析data字段（处理JSON字符串转义）
    if (!rawData.data) throw new Error('输入缺少data字段');
    const parsedData = JSON.parse(rawData.data);
    if (!parsedData.url) throw new Error('data中未找到url字段');
    const imageUrl = parsedData.url; // 解析后自动去除转义的正常链接

    // 2. 获取Loop节点的prom值（带存在性校验）
    const loopFirstItem = $('Loop Over Items').first();
    if (!loopFirstItem) throw new Error('Loop Over Items节点无输出');
    const promValue = loopFirstItem.json.prom;
    if (promValue === undefined) throw new Error('Loop节点第一个条目缺少prom字段');
    const formattedProm = `(${promValue})`; // 提示词用括号包裹

    // 3. 组合最终结果（链接在前，提示词在后）
    const combinedResult = `${imageUrl}${formattedProm}`;

    // 4. 仅保留combinedResult字段
    outputItems.push({
      json: { combinedResult }
    });
  } catch (error) {
    outputItems.push({
      json: { error: error.message || '数据处理失败' }
    });
  }
}

return outputItems;
```

运行后，预期输出为 1 Item，json.combinedResult 里是 http://...url(提示词)。

(循环部分结束。接下来的步骤在 Loop Over Items 的 done 分支上)

---

### 步骤 10：整合所有数据（Done 分支）

**所用节点**：Code（请将其重命名为 Code_Packager）

**关键连线**：从 Loop Over Items 节点的底部 done 输出点，拉一根线到这个新 Code_Packager 节点。

**本环节任务**：循环结束后的“总开关”：汇总循环内产生的全部 combinedResult，用竖线符号拼成一个长字符串，同时把需要的 Token 和 ID 打包发给下一步。

请将下方代码粘贴进节点：

```javascript
// 1. 抓取【循环内部】最后一个 Code 节点
//    （也就是您刚才那个输出 combinedResult 的节点）
//    我们假设它的名字是 "Code1" (如果不是，请修改)
const allImageItems = $('Loop Over Items').all();

// 2. 提取所有 "combinedResult" 字符串
const allResults = allImageItems.map(item => {
  // 检查错误
  if (item.json.error) {
    return `[错误: ${item.json.error}]`;
  }
  return item.json.combinedResult;
});

// 3. 用一个特殊的符号（比如 | ）把它们连接成一个长字符串
const finalString = allResults.join('|');

// 4. 返回这个最终的字符串
return [
  {
    json: {
      all_images_string: finalString,
      tableToken:$('Edit Fields').first().json['飞书表格Token'],
      tableID:$('Edit Fields').first().json['飞书表格ID'],
      selected:$('Edit Fields').first().json['选中文章ID'],
      accessToken:$('Edit Fields').first().json['微信accessToken']
    }
  }
];
```

运行后，预期输出为 1 Item，包含所有数据。

🔍 关键注意事项

在 n8n 里，Code 节点的代码经常直接去读上一节点的输出。如果被读取的节点与读取它的节点相距太远，n8n 可能会丢失这个引用，从而导致保存或运行失败。为了提高成功率，建议尽量把被引用节点的值经中间节点传递，直到紧邻引用节点的前一个环节。

---

### 步骤 11：提取封面URL

**所用节点**：Code

**衔接位置**：在 Code_Packager 节点之后添加 Code 节点。

**本环节任务**：从已经打包好的图片字符串里，截取第一张图片的 URL，以备后面当文章封面使用。

请将下方代码粘贴进节点：

```javascript
// 输入是一个对象，里面有 urls: "url1|url2|url3..."
const urls =$input.first().json.all_images_string;

// 拆分字符串
const arr = urls.split("|");

// 返回第一个链接
return [{ firstUrl: arr[0] }];
```

执行后，输出会在已有数据基础上新增一个封面链接字段。

---

### 步骤 12：下载封面图片

**所用节点**：HTTP Request（GET）

**衔接位置**：在 Code (提取封面URL) 之后添加 HTTP Request 节点。

**本环节任务**：把这张封面图下载下来（逻辑同步骤 7）。

**节点参数**：

- 请求方法：GET
- 图片地址：{{ $json.firstUrl }}
- 响应格式：File（文件）
- 输出字段：data

运行后，预期输出显示为 [Data]。

---

### 步骤 13：修改图片名（踩坑点）

**所用节点**：Code

**衔接位置**：在 HTTP (下载封面) 之后添加 Code 节点。

**本环节任务**：🛰️永久素材接口要求文件带后缀，但下载的二进制 data 可能缺少文件名，所以要在这里补全。

请将下方代码粘贴进节点：

```javascript
// 改掉 binary 文件的 fileName
for (const item of items) {
  if (item.binary && item.binary.data) {
    item.binary.data.fileName = "cover.png"; // 改成你想要的名字
  }
}

return items;
```

执行后，封面图文件名将被统一设为 cover.png。

---

### 步骤 14：上传至🛰️永久素材（获取封面ID）

**所用节点**：HTTP Request（POST）

**衔接位置**：在 Code (改图片名) 之后添加 HTTP Request 节点。

**本环节任务**：把封面图传到🛰️ add_material 接口，拿到封面的 media_id。

**节点参数**：

- 请求方法：POST
- 接口地址：https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={{ $('Code in JavaScript2').item.json.accessToken }}&type=image
- 正文类型：Form-Data（multipart/form-data）
- 参数类型：n8n Binary File
- 字段名：media
- 数据来源字段：data

运行后，返回的 json.data 里是一个字符串，里面包含 media_id。

---

### 步骤 15：最终数据整合

**所用节点**：Code

**衔接位置**：在 HTTP (上传封面) 之后添加 Code 节点。

**本环节任务**：解析上一步返回的 JSON 字符串，把需要的全部数据（media_id 和 all_images_string 等）打包成一个最终对象。

请将下方代码粘贴进节点：

```javascript
// 1. 从上一步 (HTTP Request5) 获取封面图的 JSON 字符串
const responseString = $input.first().json.data;

// 2. 解析这个字符串
const responseData = JSON.parse(responseString);

// 3. 提取真正的 media_id
const media_id = responseData.media_id;

// 4. 从“打包”节点 (Code in JavaScript2) 获取所有其他数据
const otherData = $('Code in JavaScript2').item.json;

// 5. 组合成一个最终的完整对象
const finalOutput = {
  media_id: media_id,
  all_images_string: otherData.all_images_string,
  tableToken: otherData.tableToken,
  tableID: otherData.tableID,
  selectedID: otherData.selected
};

// 6. 返回这个对象
return [ { json: finalOutput } ];
```

运行后，预期输出为 1 Item，包含所有最终 ID 和数据。

---

### 步骤 16：更新最终记录

**所用节点**：Feishu Lite

**本环节任务**：把“封面 media_id”和“正文图片路径字符串”一次性更新回飞书多维表格对应记录中。

# 飞书表格自动回写与 AI 👸号排版：收官两步走

先把工作流五的收尾做掉：在【Code 最终数据整合】节点执行完之后，紧接着加一个飞书轻量节点。

本节点只需要按下表填写：

操作动作：更新记录（Record: Update）

多维表格 Token：fx 表达式 {{ $json.tableToken }}

多维表格 ID：fx 表达式 {{ $json.tableID }}

记录 ID（Record ID）：fx 表达式 {{ $json.selectedID }}

请求体 JSON（Body）：切到 fx 表达式模式，粘贴如下 JavaScript 片段：

```javascript
{"fields":{
"封面ID":"{{ $json.media_id }}",
"图片":"{{ $json.all_images_string }}"
}}
```

点击“运行”。

恭喜！最难啃的骨头——工作流五——已经攻克。

接下来去飞书多维表格里找你刚才勾选的那一行，确认“封面 ID”和“正文图片路径”两列是否已被填满。如果没问题，那只剩最后一步——发布了。

image.png

现在进入最畅快的收官之战！

## 工作流六：AI 智能排版并写入👸号草稿

本节目标：这是“临门一脚”。我们会读取 AI 生成的文章 HTML、图片清单、封面 ID，让 AI 做最后一次“智能排版”（把图片插到文章里），最后自动存入你的🛰️👸号草稿箱。

image.png

### 第一步：Set 节点 —— 基础配置中心

作用：把本流程要用到的全部“钥匙”集中存放。

填写方式：

待设置字段：新增 6 个 String 字段：

1. Name: 阿里AIKey，Value: [粘贴你的阿里百炼 AccessKey Secret]
2. Name: 飞书表格Token，Value: [粘贴你的表格 Token]
3. Name: 飞书表格ID，Value: [粘贴你的表格 ID]
4. Name: 选中文章ID，Value: [粘贴你一直在用的那个 rec... ID]
5. Name: 🛰️AppID，Value: [粘贴你的🛰️ AppID]
6. Name: 🛰️AppSecret，Value: [粘贴你的🛰️ AppSecret]

点击“运行”执行一次。

### 第二步：Feishu Lite 节点 —— 读取最终全部素材

作用：把前面各个工作流存进飞书的所有成品（HTML 原创正文、图片、封面 ID、原创标题等）一次性全部读取出来。

image.png

填写方式：

Credentials：我的飞书机器人

Operation: 查询记录——通过记录 ID

多维表格 Token：fx 表达式 {{ $json['飞书表格Token'] }}

多维表格 ID：fx 表达式 {{ $json['飞书表格ID'] }}

记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

点击“运行”。输出应该显示 1 条数据，JSON 里就是之前调试时看到的那个复杂的“事实”结构。

### 第三步：Code 节点 —— 图片字段预处理

作用：把飞书多行文本里交错排列的图片数组，转换成干净的、用竖线分隔的字符串，同时把其余 fields 数据原样传下去。

在 Feishu Lite（步骤 2）之后，点击 + 号，添加一个 Code 节点。

填写方式：

Language: JavaScript

Code：粘贴以下代码：

```javascript
// 图片预处理节点（可替换你之前的图片处理逻辑）

const inputItems = $input.all();

const outputItems = [];

for (const item of inputItems) {

  try {

    // 1. 取出飞书原始数据

    const rawData = item.json;

    const records = rawData?.data?.records || [];

    // 2. 遍历飞书记录（一般只有 1 条）

    for (const record of records) {

      const fields = record?.fields || {}; // 保留飞书原始字段

      const images = fields?.图片 || [];   // 取出图片数组

      let imageStr = '';

      // 3. 拼接图片链接与提示词（沿用你原来的逻辑）

      for (let i = 0; i < images.length; i += 2) {

        const urlItem = images[i];     // 第 1 个元素（type: url）

        const textItem = images[i + 1]; // 第 2 个元素（type: text）

        if (urlItem?.type === 'url' && urlItem.link && textItem?.type === 'text' && textItem.text) {

          imageStr += `${urlItem.link}(${textItem.text})|`;

        }

      }

      // 4. 去掉结尾多余的竖线

      imageStr = imageStr.replace(/\|$/, '');

      // 5. 输出：保留原始 fields，并加入处理后的图片字符串

      outputItems.push({

        json: {

          fields: fields,         // 透传飞书原始 fields

          imageString: imageStr   // 处理后的图片字符串

        }

      });

    }

  } catch (error) {

    outputItems.push({

      json: { error: error.message || "图片处理失败" }

    });

  }

}

return outputItems;
```

点击“运行”。输出应为 1 条数据，JSON 里同时包含 fields 对象和 imageString 字符串。

### 第四步：Code 节点 —— 提取并解析数据（喂给 AI）

作用：承接上一步的 Code 节点，负责从 fields 和 imageString 中提取 AI 排版所需的全部素材。

在 Code 节点之后，点击 + 号，添加 Code 节点。

填写方式：

Language: JavaScript

Code：粘贴以下代码：

```javascript
// 数据提取与解析节点（替换你之前的代码）

// 1. 安全获取飞书文本的辅助函数（保持不变）

function safeGetText(field) {

  if (typeof field === 'string') return field;

  if (Array.isArray(field) && field[0]?.text) return field[0].text;

  return "";

}

// 2. 读取上一节点传来的输入数据

const inputData = $input.first().json;

// 3. 校验关键数据是否存在

const fields = inputData?.fields;

const imageListString = inputData?.imageString || "";

if (!fields) throw new Error("无法从上一节点获取飞书 fields 数据");

// 4. 提取飞书核心内容（和你原来的逻辑一致）

const articleHtml = safeGetText(fields["html原创正文"]);

const articleTitle = safeGetText(fields["原创标题"]);

const coverMediaId = safeGetText(fields["封面ID"]);

// 5. 解析图片字符串（和你原来的逻辑一致）

const imageArray = imageListString.split("|")

  .map(p => {

    const match = p.match(/(http[^\s]+)\((.*?)\)/);

    return match ? { url: match[1], prompt: match[2] } : null;

  })

  .filter(Boolean); // 剔除无效项

// 6. 转换成 AI 能识别的 JSON 字符串

const imageListForAI = JSON.stringify(imageArray);

// 7. 返回最终数据（和你原来的逻辑一致）

return [

  {

    json: {

      articleHtml: articleHtml,

      articleTitle: articleTitle,

      coverMediaId: coverMediaId,

      imageListForAI: imageListForAI

    }

  }

];
```

点击“运行”。输出应为 1 条数据，JSON 里包含 articleHtml、articleTitle、coverMediaId 和 imageListForAI。

🔍 小贴士

不清楚是飞书节点做了调整，还是 n8n 返回时自动处理了，导致原本输入的是一个字符串，但由于输入格式规整，就自动把一个大字符串拆成了“链接是链接、文字是文字”。

### 第五步：HTTP 节点 —— 调用 AI 完成最终排版

作用：把文章 HTML 和图片列表（JSON 字符串）发给 AI，让它把图片智能地插进文章里。

在 Code 节点之后添加 HTTP 请求节点。

image.png

image.png

填写方式：

Method: POST

URL: https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

Headers:

Authorization: (表达式) Bearer {{ $('Edit Fields').item.json['阿里AIKey'] }}

Body (JSON, fx 表达式模式):

粘贴以下代码：

```json
{
  "model": "qwen-plus",
  "messages": [
    {
      "role": "system",
      "content": "请将我提供的文章与图片数组结合，理解文章语义后在最合适的段落后插入对应的图片标签，每张图片用<p><img src= alt=PROM referrerpolicy=no-referrer style=max-width:100%;height:auto;border-radius:6px;display:block;margin:12px auto;/></p>格式嵌入，输出最终微信公众号可直接发布的完整html文档，排版精美，整体阅读体验清爽舒适；结构上要有清晰的主标题、副标题和层级小标题；段落分明，不要太密集，段落之间适当留白；重点信息需用加粗或不同颜色字体突出，适度点缀不同颜色但不要过度；适当使用表情符号、分割线或引用块增加层次感；字号层级合理（标题明显大于正文），正文保持易读性；段落控制在3-5行，避免大段文字；重要观点可用列表或编号形式呈现；图片居中展示，带简短说明；整体风格大方、亲和、专业，既有视觉美感，又利于快速浏览。对于代码等特殊文本必须用相应的标签展示，不得直接输出，代码用适配代码的标签，确保在微信公众号环境下能正常渲染和展示。每句之前留缝隙，每段之间也要有缝隙。不要解释说明，只返回处理后的html字符串"
    },
    {
      "role": "user",
      "content": {{ $('Bitable:table:record:get bitable').item.json.data.records[0].fields["原创正文"][0].text.toJsonString() }}
    },
    {
      "role": "user",
      "content": {{ $json.imageListForAI.toJsonString() }}
    }
  ]
}
```

点击“运行”。这一步会比较慢。

预期结果：输出的 json.choices[0].message.content 里是 AI 返回的包含最终 HTML 的 JSON 字符串。

image.png

⚠️ 踩坑提示：

如果报错 Unexpected token '<', "<!DOCTYPE "... is not valid JSON，说明步骤 3 的 Code 节点拼接的 Prompt 过长，超出了 AI 模型的限制。请回到步骤 3 的 Code 节点，对 content 和 materials 字符串做截断（比如 content.substring(0, 3000)）。

### 第五步：HTTP 节点 —— 获取🛰️ Access Token

作用：🛰️的 access_token 只有 2 小时有效，发布草稿前必须重新获取一个最新的。

在 HTTP 请求节点之后，点击 + 号，再添加一个 HTTP 请求节点。

image.png

填写方式：

Method: GET

URL: (fx 表达式模式)

https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={{ $('Edit Fields').item.json['🛰️AppID'] }}&secret={{ $('Edit Fields').item.json['🛰️AppSecret'] }}

点击“运行”。输出应该显示 1 条数据，JSON 里包含新的 access_token。

### 第六步：HTTP 节点 —— 上传文章至🛰️👸号草稿

作用：最后一步！把所有素材组合，发布到👸号草稿箱。

在“获取 Token”的 HTTP 节点之后，点击 + 号，添加 HTTP 请求节点。

image.png

填写方式：

Method: POST

URL: (表达式)

https://api.weixin.qq.com/cgi-bin/draft/add?access_token={{ $json.access_token }}

Body：

Body Content Type: JSON

Specify Body: Using JSON

JSON: 必须切换到 Fixed 模式。

粘贴以下代码：

```json
{
  "articles": [

    {

      "title": "{{ $('Bitable:table:record:get bitable').item.json.data.records[0].fields['原创标题'][0].text }}",

      "thumb_media_id": "{{ $('Bitable:table:record:get bitable').item.json.data.records[0].fields['封面ID'][0].text}}",

      "content": {{ $('HTTP Request').item.json.choices[0].message.content.toJsonString() }}

    }

  ]

}
```

🔍 核心知识（我们踩过的最大坑！）

为什么 content 这一行这么复杂？

$('HTTP_AI_Layout')...content：这是 AI 返回的 JSON 字符串（"{...}"）。

JSON.parse(...)：先把它解析成一个对象（{...}）。

.article_html：从对象里提取出真正的 HTML 内容（<h1>...）。

.toJsonString()：【绝招】！用这个函数把 HTML 内容安全地转义（把 " 转成 \”），就能 100% 避免之前遇到的 invalid JSON 错误！

运行成功后，立刻登录你的🛰️👸号后台，在【草稿箱】里看看，是不是已经有一篇 AI 全自动为你写好、配好图、排好版、加好封面的文章在等你了！

image.png

image.png

好了，XXX。

这是根据我们刚刚敲定的最终标准（“专家经验”+“HTTP → 文本处理 → 代码”的最佳实践），为你整理的 工作流（一） 完整草稿。

请你从头到尾完整审查一遍。

# Coze 自动化实战篇

在上一期 N8N 实战中，我们体验到了 Docker + 社区节点的强大与灵活。现在，让我们换上“官方正版”、“开箱即用”的 Coze，按 1:1 的标准复现同样的工作流。

## 工作流（一）：选题灵感库（爬取同行爆款）

本节目标：搭建一个工作流，实现“输入关键词 → 自动爬取 N 篇👸号文章 → 自动存入飞书多维表格”。

image.png

🔍 关键对比：N8N 与 Coze（节点设计）

在 N8N 里，达成这个目标只需要 6 个节点。而要在 Coze 中实现完全一样的功能，我数了一下，竟然用了 9 个节点！

为什么会这样？

这不是 Bug，而是设计理念上的差异。Coze 要求每一步的数据转换都必须以“显式”的方式完成。

# Coze 实操：把“极致了”采集内容同步到飞书表格，全流程拆解

要说 n8n 和 Coze 在处理 HTTP 返回上最大的分水岭，就在于数据解析。n8n 的 HTTP 模块会自动把 JSON 解析成好用的对象；Coze 则不然，它只会把原始数据原样扔给你。要想在 Coze 里把数据跑通，就得手动塞进“文本处理”和“代码”节点，亲自完成提取（Extract）、转换（Transform）、加载（Load）这套 ETL 动作。

虽然多了几道工序，但也正因如此，数据在每个环节的状态都清晰可见，后期排查问题时也更从容。

---

## 步骤 1：开始节点 - 配置全局变量

这是整个流程的“总开关”。Coze 启动时会提示你手动填入这些值。

image.png

点击【开始】节点。

在右侧的【变量】面板，点击【添加】，创建以下 3 个变量：

Name: guanjianchi关键词 (String)

Name: zhuaqutiaoshu抓取条数 (Number)

Name: jizhileapi极致了API (String)

---

## 步骤 2：代码节点 - 算出总页数

“极致了”API 单次最多返回 20 条。这个节点用来算出总共要跑多少页（比如 40 条除以 20 等于 2 页）。

image.png

在【开始】节点之后，插入一个【代码】节点。

Input（输入变量）：

input: 引用 开始-zhuaqutiaoshu

Code（代码）：

语言选择 Python。

粘贴以下代码：

```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数，默认为0

    input_value = args.params.get("input", 0)

    try:

        # 将输入转换为整数

        input_int = int(input_value)

        # 计算结果：输入值除以20

        result = input_int // 20

    except (ValueError, TypeError):

        # 处理非整数输入的情况，返回0

        result = 0

    # 构建输出字典，确保结果为int类型

    ret = {

        "result": int(result)

    }

    return ret
```

Output（输出变量）：Coze 会自动识别代码中的 result。

---

## 步骤 3：循环节点 - 设定循环轮次

依据上一步算出的页数，决定需要重复执行多少轮。

image.png

在【代码】节点之后，添加一个【循环】节点。

Loop Type（循环类型）：选择 指定循环次数。

Input（输入变量）：

循环次数: 引用 代码-result

---

## 步骤 4：代码节点 - 循环内变量预处理

在循环内部把接下来要传给 HTTP 节点的变量准备好。

image.png

在【循环】节点内部（拖入循环框内），添加一个【代码】节点。

Input（输入变量）：

guanjianchi: 引用 开始-guanjianchi

jizhileapi: 引用 开始-jizhileapi

index: 引用 循环.index（这是循环的当前次数，0、1、2…）

Code（代码）：(Python)

```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    # 获取输入变量，使用get方法确保即使参数缺失也不会报错

    guanjianchi = params.get("guanjianchi")

    # 获取index并转换为整数，默认为0

    try:

        index = int(params.get("index", 0))

        # 将index值加1

        index += 1

    except (ValueError, TypeError):

        # 如果转换失败，保持原样或设为0

        index = params.get("index")

    jizhileapi = params.get("jizhileapi")

    # 构建输出字典

    ret = {

        "guanjianchi": guanjianchi,

        "index": index,

        "jizhileapi": jizhileapi

    }

    return ret
```

Output（输出变量）：guanjianchi、jizhileapi、index

---

## 步骤 5：HTTP节点 - 调用“极致了”采集接口

在循环内部发起真正的抓取请求。

image.png

💡 专家经验（Coze 作用域）

这是 Coze 的一个重要机制：“作用域隔离”。

HTTP 请求节点在循环节点内部默认无法直接访问循环体以外的节点的变量。

正确做法：必须用一个 代码 节点或者是文本处理节点，把“循环外”的变量（如 start.关键词）和“循环内”的变量（如 loop.index）“组装”后才能被引用。

在【代码】节点（步骤 4）之后，添加一个【HTTP】节点。

Method: POST

URL: https://www.dajiala.com/fbmain/monitor/v3/kw_search

Body（JSON）：

点击请求体右边的Edit JSON

```json
{
  "kw": "{{block_output_134199.guanjianchi}}",
  "sort_type": 1,
  "mode": 1,
  "period": 7,
  "page": {{block_output_134199.index}},
  "key": "{{block_output_134199.jizhileapi}}",
  "any_kw": "",
  "ex_kw": "",
  "verifycode": "",
  "type": 1
}
```

🔍 关键知识点：Coze 的“显式”数据转换（踩坑实录）

这是 n8n 和 Coze 最大的区别点。在 n8n 中，HTTP 节点会自动解析 JSON。

但在 Coze，HTTP 节点返回的 body 是一个“原始对象”。“它表面上是字符串，事实上它不是”。

最好的方法就是在 HTTP 后面插入一个 文本处理 节点作为“过渡”，将 HTTP 输出的“原始对象”转换成“真正的、可供代码处理的字符串”，这样会稳定一点。

---

## 步骤 6：代码节点 - 接口返回数据解析与提取

把 HTTP 节点输出的 body 内容转成正确格式，并输出所需参数。

image.png

在【HTTP】节点之后，添加【代码】节点。

Input（输入变量）：

input: 引用 HTTP请求·body

Code（代码）：(Python)

```python
import json

import re

async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    # 获取input参数，默认为空字符串

    input_str = params.get('input', '')

    try:

        # 处理可能的双重转义问题

        # 首先移除外部引号

        if input_str.startswith('"') and input_str.endswith('"'):

            input_str = input_str[1:-1]

        # 替换转义的反斜杠

        input_str = input_str.replace('\\\\', '\\')

        # 解析JSON字符串

        input_data = json.loads(input_str)

        # 提取数据列表，处理可能的不同键名（data或data_list）

        data_items = input_data.get('data', input_data.get('data_list', []))

        # 如果数据量很大，限制返回数量以避免平台处理问题

        MAX_ITEMS = 10  # 尝试返回较少数量看看是否能正常显示

        data_items = data_items[:MAX_ITEMS]

        # 处理每个数据项，确保中文正确显示

        processed_items = []

        for item in data_items:

            processed_item = {}

            # 遍历所有字段，处理Unicode转义

            for key, value in item.items():

                if isinstance(value, str):

                    # 使用正则表达式解码Unicode转义字符

                    value = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m.group(1), 16)), value)

                processed_item[key] = value

            processed_items.append(processed_item)

        # 构建输出字典

        ret = {

            "total_items": len(processed_items),

            "items": processed_items

        }

    except json.JSONDecodeError as e:

        ret = {"error": f"JSON解析错误: {str(e)}", "position": e.pos}

    except Exception as e:

        ret = {"error": f"处理错误: {str(e)}"}

    return ret
```

小技巧：

如果你的代码节点的代码输出后需要设置很多输出参数，不需要手动输入，我们只需要先运行下

image.png

点击右边的代码输出，然后点击同步输出，他就会自动的将定义好的输出参数添加好了。

image.png

---

## 步骤 7：代码节点 - 数据清洗与飞书格式适配

对数据做清洗，把字符串里的特殊字符（反斜杠、双引号、换行符、回车符、制表符）转义，以适配 JSON 格式。

image.png

在【代码】节点（步骤 6）之后，添加【代码】节点。

Input（输入变量）： 

input: 引用 代码_6.items

Code（代码）：(Python)

```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    articles = params.get("input", [])

    # 定义转义函数，处理特殊字符

    def escape_json(s):

        """转义字符串中的特殊字符，适配JSON格式"""

        if not isinstance(s, str):

            return s

        # 按顺序转义特殊字符：反斜杠、双引号、换行符、回车符、制表符

        s = s.replace('\\', '\\\\')  # 转义反斜杠

        s = s.replace('"', '\\"')   # 转义双引号

        s = s.replace('\n', '\\n')  # 转义换行符

        s = s.replace('\r', '\\r')  # 转义回车符

        s = s.replace('\t', '\\t')  # 转义制表符

        return s

    formatted_data = []

    for article in articles:

        # 处理每篇文章，对字符串字段进行转义，数字字段转为整数

        new_item = {

            "标题": escape_json(article.get("title", "")),

            "文章链接": escape_json(article.get("url", "")),

            "正文": escape_json(article.get("content", "")),

            "发布时间": escape_json(article.get("publish_time_str", "")),

            "公众号名称": escape_json(article.get("wx_name", "")),

            "分类": escape_json(article.get("classify", "")),

            # 数字字段处理：转换为整数，默认为0

            "阅读量": int(article.get("read", 0)) if article.get("read") is not None else 0,

            "点赞数": int(article.get("praise", 0)) if article.get("praise") is not None else 0,

            "在看数": int(article.get("looking", 0)) if article.get("looking") is not None else 0

        }

        formatted_data.append(new_item)

    # 构建输出字典

    ret = {

        "formatted_data": formatted_data

    }

    return ret
```

Output（输出变量）：formatted_data

---

## 步骤 8：代码节点 - 飞书记录格式构建

把清洗好的数据，组装成飞书“新增多条记录”API 要求的 records 格式。

image.png

在【代码】节点（步骤 7）之后，添加【代码】节点。

Input（输入变量）： 

input: 引用 代码_7.formatted_data

Code（代码）：(Python)

```python
import json  # 导入JSON处理模块

async def main(args: Args) -> Output:

    # 从输入参数中获取公众号文章数据列表

    params = args.params

    input_data = params.get("input", [])

    # 创建包含所有文章记录的列表

    records = []

    for article in input_data:

        # 创建单篇文章的字段字典

        article_fields = {

            "公众号名称": article.get("公众号名称"),

            "分类": article.get("分类"),

            "发布时间": article.get("发布时间"),

            "再看数": article.get("在看数"),

            "文章链接": article.get("文章链接"),

            "标题": article.get("标题"),

            "正文": article.get("正文"),

            "点赞数": article.get("点赞数"),

            "阅读量": article.get("阅读量")

        }

        # 将文章字段转换为JSON格式字符串（保留中文）

        json_str = json.dumps(article_fields, ensure_ascii=False)

        # 添加到记录列表

        records.append({"fields": json_str})

    # 构建符合要求的输出结构

    ret = {

        "records": records

    }

    return ret
```

Output（输出变量）：records

---

## 步骤 9：飞书节点 - 写入多条记录

数据终于可以存入飞书了。

image.png

在【代码】节点（步骤 8）之后，添加【飞书】插件节点。

app_token: [填写你的飞书表格 url]

records: 引用 代码_8.records。

（循环结束）

步骤 10：结束 节点

无需配置。

---

# 工作流（二）：AI 选题分析——把飞书里的文章爆款潜力“掰开揉碎”

本章目标：自动读取工作流（一）存入飞书的全部文章，让 Coze 逐篇把内容喂给 AI，分析每篇的爆款潜力和用户画像，再将分析结果写回飞书表格对应的行。

image.png

## 步骤 1：开始节点 - 全局配置

存放本工作流所需的所有“钥匙”。

image.png

点击【开始】节点。

在右侧的【变量】中，添加以下 2 个变量：

Name: feishu_url (String) 飞书链接

Name: aliyunkey (String) 阿里云 apikey

# Coze 联动飞书多维表：AI 爆款评分与素材采集实操手册

想让 Coze 自动把飞书多维表里的文章交给 AI 打爆款分，并顺手把全网素材抓回来？本指南把“读取飞书记录 → AI 评分并写回 → 按关键词采集全网内容”的完整链路梳理一遍，直接对照配置即可上手。

## 第一阶段：从飞书读出记录，AI 评分后写回

### 步骤 2：飞书节点 — 批量读出表格全部记录

这一步的目标很明确：把飞书多维表里已存好的 40 篇文章一次性全部读出来。

操作路径：在“开始”节点之后，添加【飞书】插件节点，把 `app_token` 字段绑定到 `start.feishuurl`。

Coze 与 N8N 的差异：N8N 需要你手动从飞书表格链接中解析出 Token 和 ID；而 Coze 的飞书插件做了优化，直接在 `app_token` 里填入完整的飞书表格网址即可，平台会自动解析出 Token，无需再手动截取字符串。

### 步骤 3：循环节点 — 对每条文章单独处理

40 篇文章都需要分别送进 AI 做分析，分析完还要写回飞书，所以必须用循环节点把列表拆成一条条来处理。

在飞书节点后面接入【循环】节点。循环类型选 `For`（数组循环），循环数组引用上一步的 `search_record.items`。这样一来，每篇文章都会被单独抽出来，送入后续的 AI 分析环节。

### 步骤 4：HTTP 节点 — 调用 AI 对文章做爆款评估（循环内）

把本次循环拿到的那篇文章“喂”给 AI，让它评估爆款潜力。

在循环节点内部，新增【HTTP】节点。

Method：POST  
URL：https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions  
Headers（请求头）：  
Authorization：start.aliyunkey  

Body（JSON）：  
```json
{
  "model": "qwen-plus",
  "messages": [
    {
      "role": "system",
      "content": "你是一个助手。当拿到一组文章条目时，请解析数组并评估每条的爆款潜力。严格遵照用户给定的输出模板，不要产生任何额外说明，只返回合法的 JSON。"
    },
    {
      "role": "user",
      "content": "你现在的任务是：给定一组数据包含 ID、标题、正文、发布时间、分类、点赞数等信息，分析爆款潜力、用户画像、文章目标、关键词。你的输出要求：为每条文章打一个爆款评分（0–100，越高越容易成为爆款）。给出一句话的爆款理由。给出用户画像和文章目标。提取文章的核心关键词。输出格式：必须是一个 JSON，字段为：{ 爆款指数: 0~100数字，爆款理由:'XXXXX'，用户画像:'XXXX'，文章目标:'XXXX'，关键词:'XX XX XX' } 约束条件：只输出纯 JSON，不要解释文字。缺失信息时用合理缺省值（比如分数为 0，理由留空）。文章如下："
    },
    {
      "role": "user",
      "content": "{{block_output_191257.input.fields}}"
    }
  ]
}
```

请求体使用的是循环内部的变量，因此可以直接引用。

有读者会疑惑：不是说循环体外面的数值需要通过代码节点或文本处理节点缓存一下吗？为什么这里不用？

解答：只有请求体才需要这样做，因为它需要经过代码传输；请求头等其他字段，Coze 本来就能直接读取，无需额外处理。

### 步骤 5：文本处理节点 — 把 AI 回复“净化”为纯字符串（循环内）

作用：把 HTTP 节点返回的 AI 回复（也就是视频里说的那个“大痛点”），强制转换成“真正的字符串”。

在 HTTP 节点（步骤 4）之后，插入【文本处理】节点。

Input（输入变量）：  
string1：引用 `http.body`  

Template（字符串拼接）：  
填入 `{{String1}}`  

Output（输出变量）：`output`（一个“净化”后的、真正的字符串）

### 步骤 6：代码节点 — 解析 AI 返回结果（循环内）

紧接着文本处理节点，插入【代码】节点。

Input（输入变量）：input 引用 `text_processing_1.output`

Code（Python 代码）：  
```python
import json

async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    try:

        # 获取input字段的值

        input_str = params.get('input', '{}')

        # 尝试解析最外层JSON

        try:

            input_data = json.loads(input_str)

        except json.JSONDecodeError as e:

            return {

                'error': f'外层JSON解析失败: {str(e)}',

                'raw_input': input_str[:100] + '...'  # 显示部分原始输入用于调试

            }

        # 提取choices中的第一个message的content

        if 'choices' in input_data and isinstance(input_data['choices'], list) and len(input_data['choices']) > 0:

            message = input_data['choices'][0].get('message', {})

            content_str = message.get('content', '{}')

            # 尝试解析content字段中的JSON

            try:

                content_data = json.loads(content_str)

            except json.JSONDecodeError as e:

                return {

                    'error': f'content字段JSON解析失败: {str(e)}',

                    'raw_content': content_str[:100] + '...'  # 显示部分原始content用于调试

                }

            # 提取所需字段

            extracted_data = {

                '爆款指数': content_data.get('爆款指数', ''),

                '爆款理由': content_data.get('爆款理由', ''),

                '用户画像': content_data.get('用户画像', ''),

                '文章目标': content_data.get('文章目标', ''),

                '关键词': content_data.get('关键词', '')

            }

            return {'extracted_data': extracted_data}

        else:

            return {

                'error': '未找到有效的choices数据',

                'extracted_data': {

                    '爆款指数': '',

                    '爆款理由': '',

                    '用户画像': '',

                    '文章目标': '',

                    '关键词': ''

                }

            }

    except Exception as e:

        # 处理其他可能的异常

        return {

            'error': f'处理数据时出错: {str(e)}',

            'extracted_data': {

                '爆款指数': '',

                '爆款理由': '',

                '用户画像': '',

                '文章目标': '',

                '关键词': ''

            }

        }
```

Output（输出变量）：`extracted_data`（一个包含“爆款指数”、“用户画像”等信息的 JSON 对象类型）

代码的作用：把“净化”后的字符串解析成 JSON，把 AI 分析出来的核心字段提取出来，包括爆款指数、爆款理由、用户画像、文章目标、关键词。

### 步骤 7：代码节点 — 把 AI 结果组装成飞书更新格式（循环内）

在代码节点（步骤 6）之后，再添加【代码】节点。

Input（输入变量）：  
extracted_data：引用 `code_1.extracted_data`  
record_id：引用 `循环.record_id`（这一点非常重要，必须知道要更新哪一行）

Code（Python 代码）：  
```python
import json  # 导入JSON处理模块

async def main(args: Args) -> Output:

    # 从输入参数中获取数据

    params = args.params

    extracted_data = params.get("extracted_data", {})

    record_id = params.get("record_id", "")

    # 创建包含所有提取数据的字段字典

    fields = {

        "关键词": extracted_data.get("关键词", ""),

        "文章目标": extracted_data.get("文章目标", ""),

        "AI爆款指数": extracted_data.get("爆款指数", 0),  # 保持数字类型

        "AI爆款理由": extracted_data.get("爆款理由", ""),  # 修正字段名称

        "用户画像": extracted_data.get("用户画像", "")

    }

    # 将字段字典转换为JSON格式字符串（保留中文）

    fields_json = json.dumps(fields, ensure_ascii=False)

    # 构建记录列表

    records = [{

        "fields": fields_json,

        "record_id": record_id

    }]

    # 构建符合要求的输出结构

    ret = {

        "records": records

    }

    return ret
```

Output（输出变量）：`records`

### 步骤 8：飞书节点 — 把分析结果写回表格（循环内）

在代码节点（步骤 7）之后，添加【飞书】插件节点。

app_token：引用 `start.feishuurl`。  
records：引用 `代码_8.records`。

AI 分析结果就会写回飞书表格对应的行。循环到此结束。

### 步骤 9：结束节点

---

## 第二阶段：全网素材采集（AI 关键词 + 秘塔搜索）

### 工作流（三）：素材收集

本章目标：自动从飞书表格里读出“AI 分析”后产生的【核心关键词】，然后“逐个”把关键词交给“秘塔搜索”API，去抓取全网资料，最后把抓取到的新素材汇总，写回飞书表格对应的行。

#### 💡 本章核心：Coze 的“绕路”逻辑（对比 N8N）

在 N8N 中，有一个 Feishu Lite 节点，自带“查询记录-通过记录 ID”（Get Record by ID）功能。输入 ID，数据就回来了，非常干脆。

可是 Coze 没有这个功能。

很多用户吐槽：“（Coze）官方插件……根本没有这个功能……你不得不多搞很多很多步！”

在 Coze 里，要实现 N8N“一个节点”就能完成的事，必须手动搭建一个由多个节点组成的“自定义查询功能”：

HTTP 节点：手动获取飞书 access_token。  
代码节点：提取 token，并从 URL 中解析出 app_token 和 table_id。  
文本处理节点：手动拼接飞书 API 的 GET 请求网址。  
HTTP 节点：手动发起 GET 请求，去“模拟”N8N 的查询。  
文本处理节点：“净化”上面 HTTP 节点返回的“伪字符串”。  
代码节点：真正解析出我们想要的数据。

这“6 步”才抵得上 N8N 的“1 步”。

这个流程虽然极其繁琐，但它完美展示了 Coze“一切皆需显式定义”的底层逻辑。我们开始吧。

#### 步骤 1：开始节点 — 配置中心

作用：存放本项目所需的全部 Key 和 ID。

创建一个新工作流。

点击【开始】节点，添加 5 个变量：

APP_ID(String)（飞书 ID）  
APP_SECRET（String）（飞书 Secret）  
feishu_url（String）（飞书多维表格的完整网址）  
record_id（String）（即选中文章 ID，例如 recxxxxx）  
MITAKEY（String）（秘塔 Key）

#### 模块一：手动搭建“飞书查询”功能（步骤 2 - 7）

#### 步骤 2：HTTP 节点 — 获取飞书访问凭证

作用：Coze 的飞书插件没有“查询”功能，所以我们必须手动调用飞书 API，第一步就是获取 tenant_access_token。

在“开始”节点后面，添加【HTTP】节点。

Method：POST  
URL：https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal  

Body（JSON）：  
```json
{
  "app_id": "{{block_output_100001.app_id}}",
  "app_secret": "{{block_output_100001.app_secret}}"
}
```

#### 步骤 3：代码节点 — 提取 Token 并解析表格地址

作用：提取上一步拿到的 tenant_access_token，并从飞书 URL 中解析出 app_token 和 table_id。

在 HTTP 节点后面，添加【代码】节点。

Input（输入变量）：  
input：引用 `http.body`  
url：引用 `start.feishu_url`  

Code（Python 代码）：  
```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    # 1. 处理tenant_access_token

    input_str = params.get('input', '')

    try:

        import json

        import re

        input_data = json.loads(input_str)

        # 提取原始token并添加Bearer前缀

        raw_token = input_data.get('tenant_access_token', '')

        tenant_access_token = f"Bearer {raw_token}" if raw_token else ''

    except Exception as e:

        tenant_access_token = ''

    # 2. 处理app_token和table_id

    url = params.get('url', '')

    # 提取app_token (base/后的部分)

    app_token_match = re.search(r'base/([^?]+)', url)

    app_token = app_token_match.group(1) if app_token_match else ''

    # 提取table_id (table=后的部分)

    table_id_match = re.search(r'table=([^&]+)', url)

    table_id = table_id_match.group(1) if table_id_match else ''

    # 构建输出字典

    ret = {

        "tenant_access_token": tenant_access_token,

        "app_token": app_token,

        "table_id": table_id

    }

    return ret
```

# 飞书多维表格自动化素材抓取与 AI 成稿全流程拆解

## 第一部分：从飞书查询到秘塔搜索，素材自动闭环

在代码节点处理完毕之后，接下来要衔接一个「文本处理」模块，专门负责拼接飞书开放平台的单条记录查询链接。在“文本处理”节点之后追加该组件，并引用前置代码节点的三个关键字段：代码_1 中的 app_token 与 table_id，以及触发节点传入的 start.records_id。

字符串拼接模板是这一环的核心，直接使用：

https://open.feishu.cn/open-apis/bitable/v1/apps/{{String1}}/tables/{{String2}}/records/{{String3}}

执行后，该节点会输出一个完整的 API 请求地址，存入 output 变量。

拿到地址后，再接入一个「HTTP」节点，真正向飞书发起数据查询。请求方法固定为 GET，URL 引用上一步文本处理节点的 output。请求头中必须加入身份凭证：Authorization: Bearer {{代码_1.tenant_access_token}}。

飞书服务端返回的通常是经过编码的“伪字符串”，不能直接使用，因此还需要再追加一个「文本处理」节点做净化。输入变量绑定 http_1.body，模板保持 {{String1}} 不变，输出设为 output。

净化完成后，进入「代码」节点，从中提取核心关键词。这段 Python 逻辑会在字符串里定位 `"关键词":"` 字段，截取其值，并按空格拆分成数组，为后续循环做准备。若未找到该字段，则返回空列表；若运行出错，也会附带异常信息并返回空数组。最终输出是一个名为 keywords 的数组，例如 ['AI', '自动化']。

接下来进入素材循环抓取阶段。在代码节点之后，添加一个「循环」组件，类型选 For（数组循环），循环数组引用前一步的 code.keywords。

循环体内部，首先放置一个「文本处理」节点，用于作用域隔离。它把循环外部的输入和当前循环项（loop.item，即当前关键词）整理成明确的输出 output，确保后续节点能稳定引用到单个关键词。

紧接着添加「HTTP」节点，调用秘塔搜索接口。请求方法为 POST，目标地址是 https://metaso.cn/api/v1/search。请求头需要携带 Authorization: start.mitaKey 和 Accept: application/json，请求体结构如下：

{
  "q": "{{block_output_178674.output}}",
  "scope": "webpage",
  "includeSummary": true,
  "size": "1",
  "includeRawContent": true,
  "conciseSnippet": true
}

循环结束后，回到「循环」节点本身的输出配置界面，新增一个名为 body_list 的变量，值为 http_3.body，这样就能把每一轮搜索返回的原始内容汇总成列表。

循环节点之后，追加一个「代码」节点，负责把多次搜索结果合并成一段干净的长文本。代码会遍历 body_list 中的每一项，尝试将其解析为 JSON，提取 webpages 数组里第一个条目的 content 字段，最后用竖线 | 把所有片段拼接起来，输出为 combined_content。

随后再接一个「代码」节点，把汇总好的素材与飞书记录 ID 打包成更新格式。输入需要 extracted_data（引用代码_2.combined_content）和 record_id（引用 start.选records_id）。代码内部构建字段字典，使用 json.dumps 确保中文正常显示，最后输出符合飞书 API 要求的 records 结构。

最后放置一个「飞书」插件节点，将新素材写回多维表格。app_token 引用 start.feishu_url，records 引用 code_8.records。

至此，素材抓取与回写流程全部走完，接一个「结束」节点即可。

## 第二部分：AI 文章自动写作工作流

这个工作流的目标是读取飞书表格同一行里的全部素材（原文、AI 分析、新素材等），把它们合并成一个超长 Prompt 交给 AI，让模型生成带 HTML 排版的新文章、新标题，以及配图提示词，并把结果存回飞书。

先说明一个 Coze 平台的实际限制。在 Coze 中，不同工作流之间是隔离的，工作流（三）里申请到的 access_token 无法直接传给工作流（四）。因此，每当工作流（四）需要“按 ID 查询飞书”时，都必须把那套 6 步查询流程（HTTP → 代码 → 文本处理 → HTTP → 文本处理 → 代码）完整重复一遍。相比之下，N8N 可以把 access_token 存成全局变量，而 Coze 做不到，这是它在高强度使用场景下的一个明显短板。

开始节点配置：创建新工作流后，在「开始」节点中添加 5 个字符串变量：阿里云 Key、飞书 ID（即 APP_ID）、飞书 Secret（即 APP_SECRET）、飞书 URL（多维表格完整地址）、选中文章 ID（record_id，例如 recxxxxx）。

模块一是复刻“手动查询飞书”功能，与上一个工作流中的步骤 2 到 6 完全一致，包括获取 tenant_access_token、提取 token 并解析 app_token / table_id、组装查询 URL、手动查询飞书记录、净化飞书回复。具体搭建可参考前文教程。

查询完成之后，添加一个「代码」节点，用来组装“超级 Prompt”。在社群里这常被戏称为“大肉串儿”。输入变量引用文本处理_1.output。Python 代码会先解析 JSON，从返回数据的 record.fields 中提取 AI 爆款理由、文章目标、正文、用户画像、素材等字段。如果字段值是包含 text 属性的字典，则取出 text 值；最后用竖线分隔符把所有内容拼接成一长串字符串，作为后续 AI 创作的完整指令。

AI内容自动化流水线实战：从阿里云到飞书、🛰️的全链路搭建

内容创作者最耗精力的往往不是写作本身，而是一遍遍重复的搬运工作：AI写完稿，还要手动排版；配图生成了，又要逐个上传到🛰️素材库；发布完还要把数据同步回飞书表格。今天拆解一套可以直接落地的全自动内容产线，它把阿里云大模型、飞书多维表格和🛰️👸号连成一条流水线，让从选题到发布、从正文到配图全部实现无人值守。

一、智能写作：调用阿里云通义模型生成爆款文章

流程的起点是一条发往阿里云百炼平台的POST请求，接口地址是兼容模式下的对话地址，请求头带上阿里云密钥，模型选用qwen-plus。系统层面给AI定下规矩：只能返回合法JSON，绝不能多写一句解释。用户侧则放入同行参考文稿、爆款拆解逻辑、目标用户画像、文章目标、核心关键词以及可用素材，要求AI创作一篇👸号原创文章。

AI最终输出四个字段：一篇可以直接发布的HTML正文、去掉标签后的纯文本版本、至少三条只描述画面而不包含文字的图片提示词，以及按照“数字+人群+痛点+解决方案”公式生成的爆款标题。正文要求开头要有强代入感，中间分点论述，结尾给出总结或行动号召，字数在两千字左右，关键词自然嵌入，拒绝生硬堆砌。

二、结果解析：把AI的文本变成结构化数据

AI返回来的通常是一个JSON字符串，必须经过代码节点做二次处理。程序先从返回体里提取choices数组中的第一条消息内容，修复可能出现的非法转义字符，再把字符串反序列化成JSON对象。随后把Prompts数组里的每个图片提示词提取出来，用竖线符号拼接成一个长字符串，方便后续存储和调用。万一解析失败，也会返回错误提示，保证整条流程不会因为异常而中断。

三、数据回写：把文章写回飞书多维表格

解析完成后，系统把HTML正文、纯文本正文、图片提示词字符串和生成的标题，分别映射到飞书表格里的对应字段，字段名分别是“html原创正文”“原创正文”“图片提示词”“原创标题”。所有字段打包成JSON，保留中文字符，构造包含记录ID的更新列表，最后通过飞书节点把数据写回指定的多维表格记录中。这样一来，每一篇AI文章都有据可查，方便后续复用和追溯。

四、AI作图与🛰️素材上传：配图全流程自动化

文字搞定后，配图同样需要自动化。这部分属于独立的图像生成工作流，核心目标是读取飞书里存好的图片提示词，调用AI画图，再把图片传入🛰️素材库，最后把图片URL和封面ID写回飞书。

启动前需要在开始节点预设七个变量：阿里云密钥、飞书表格完整网址、选中的文章记录ID、飞书APP ID和密钥、🛰️APP ID和密钥。

首先通过文本拼接构造获取🛰️access_token的接口地址，用GET方式请求🛰️服务器，代码节点再从响应里提取出token值，供后续上传接口调用。

接着重复之前的飞书查询逻辑：先获取飞书访问凭证，解析出应用标识和表格ID，根据选中的文章ID拼接查询链接，带上访问令牌请求飞书接口，把返回结果净化后，从记录字段里取出“图片提示词”内容。提示词原本是用竖线分隔的长文本，代码节点会把它切分成数组，每个元素包含一个提示词字段。

有了提示词列表之后，进入循环节点，对每个提示词分别执行一次“AI作图→上传🛰️”动作。在循环内部，当前提示词会被送往阿里云通义万相模型生成图片。这里有个关键坑点：Coze平台无法直接把二进制图片文件上传到🛰️，于是专门编写了一个名为WechatUploader的自定义插件，专门处理🛰️临时和永久素材库的上传工作。图片生成后，先调用这个插件传到🛰️，再把返回的图片地址列表和封面ID更新回飞书记录。

五、核心经验：工具不够，就自己造

整套流程跑通后最值得借鉴的不是某个具体节点，而是一种解决问题的思路。当现成平台功能不足以覆盖业务需求时，不要轻易放弃或绕道而行，可以通过自定义代码插件把缺失的能力补回来。就像Coze原生不支持🛰️二进制文件上传，开发者直接用Python写了一个上传插件，实现了1:1复刻。

这套自动化产线把大模型生成内容、多维表格管理数据、即时通讯平台分发素材三者打通，真正让创作者从重复劳动中解放出来，把精力放回选题策划和内容质量本身。如果你也在为内容生产效率发愁，不妨参考这个架构，搭建属于自己的AI内容工厂。

# 循环内 AI 绘图与图片链接处理全攻略

在循环节点内部，先植入一个【HTTP】节点，用于调用阿里云百炼的多模态生成接口。请求方法选 POST，目标地址为 https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation，请求头里的 Authorization 字段填写 start.aliKey。请求体采用 JSON 格式，主要配置如下：

JSON

{

  "model": "qwen-image-plus",

  "input": {

    "messages": [

      {

        "role": "user",

        "content": [

          {

            "text": "{{block_output_117037.output}}"

          }

        ]

      }

    ]

  },

  "parameters": {

    "negative_prompt": "",

    "prompt_extend": false,

    "watermark": false,

    "size": "1664*928"

  }

}

HTTP 请求完成后，继续在循环里放入一个【代码】节点，专门处理 AI 返回的数据，把临时图片链接解析出来。输入变量对接 http_3.body，使用 Python 编写。代码会先通过 json.loads 将响应字符串转成字典，再沿着 output → choices[0] → message → content[0] → image 逐层取值。若 JSON 解析失败或出现其他异常，则返回空字符串。最终输出字段为 image_url。

```python
import json

async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    input_str = params.get('input', '{}')

    try:

        # 解析JSON字符串

        input_data = json.loads(input_str)

        # 提取image的URL

        # 按照JSON结构逐层访问：output -> choices[0] -> message -> content[0] -> image

        image_url = input_data.get('output', {}).get('choices', [{}])[0] \

                      .get('message', {}).get('content', [{}])[0].get('image', '')

    except json.JSONDecodeError:

        # 处理JSON解析错误

        image_url = ''

    except Exception as e:

        # 处理其他可能的错误

        image_url = ''

    # 构建输出字典

    ret = {

        "image_url": image_url

    }

    return ret
```

拿到图片链接后，在循环中追加一个【[插件] upload_article_image】插件，把外部图片 URL 转换成🛰️的 mmbiz.qpic.cn 临时链接。插件需要三个输入：access_token 取自第 3 步代码节点的输出；image_url 使用上一步产生的 image_url；type 固定传 image。插件执行完毕后会输出 url 字段，示例格式如 http://mmbiz...。

接着插入一个【文本处理】节点，将“图片链接”和“提示词”拼成 url(提示词) 的形式，为后续 AI 排版环节准备素材。String1 指向循环中的 prom 变量，String2 接收 upload_article_image 输出的 url。拼接模板为 {{String2}}（{{String1}}），输出结果命名为 output。

回到循环节点本身的输出设置，把每一轮文本处理节点生成的 output（即 url(提示词) 字符串）全部收集起来。设置输出名称为 url_list，其值引用文本处理_4.output。

循环跑完之后，在外部追加一个【代码】节点，把 url_list 数组里全部链接用竖线符号“|”连接成单一长字符串。输入变量 url_list 来源于循环节点的 url_list，Python 里执行 '|'.join 操作，输出字段名为 result。

```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    # 获取url_list参数，默认为空列表

    url_list = params.get('url_list', [])

    # 使用|号连接列表中的所有URL

    joined_urls = '|'.join(url_list)

    # 构建输出字典

    ret = {

        'result': joined_urls

    }

    return ret
```

紧接着上面这个代码节点，再来一个【代码】节点，用于从 result 字符串里截出第一张图片的 URL，准备做文章封面。输入 input 引用上一步代码节点的 result。代码会先按“|”拆分字符串，取第一部分，再查找中文左括号“（”并在该处截断；若没找到括号，则保留整段内容。最终输出字段为 extracted_link。

```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    input_str = params.get("input", "")

    # 分割多个链接部分

    link_parts = input_str.split("|")

    # 提取第一个链接

    extracted_link = ""

    if link_parts:

        first_part = link_parts[0]

        # 查找链接结束位置（即“（”的位置）

        link_end = first_part.find("（")

        if link_end != -1:

            extracted_link = first_part[:link_end]

        else:

            extracted_link = first_part  # 如果没有找到“（”，则取整个部分作为链接

    # 构建输出字典

    ret = {

        "extracted_link": extracted_link

    }

    return ret
```

再插入一个【[插件] WechatUploader】节点，将封面图上传至🛰️永久素材库，换取 media_id。输入包括：access_token（来自代码节点）、image_url（使用上一步的 extracted_link）、material_type 设为 image。插件运行后会输出 media_id。

在插件节点之后，增加一个【代码】节点，将“全部图片链接”和“封面 ID”封装成飞书更新 API 要求的数据结构。三个输入变量：records_id 引用 start.选中文章 ID，result 引用代码节点产出的图片列表，input 引用 upload_material 产出的 media_id。Python 代码构造 fields 字典，包含“封面 ID”和“图片”两个字段，用 json.dumps（ensure_ascii=False）转成 JSON 字符串，再包装成 records 列表输出。

```python
import json  # 导入JSON处理模块

async def main(args: Args) -> Output:

    # 从输入参数中获取数据

    params = args.params

    # 获取各个输入字段

    cover_id = params.get("input", "")

    images = params.get("result", "")

    record_id = params.get("records_id", "")

    # 创建包含所有提取数据的字段字典

    fields = {

        "封面ID": cover_id,

        "图片": images

    }

    # 将字段字典转换为JSON格式字符串（保留中文）

    fields_json = json.dumps(fields, ensure_ascii=False)

    # 构建记录列表

    records = [{

        "fields": fields_json,

        "record_id": record_id

    }]

    # 构建符合要求的输出结构

    ret = {

        "records": records

    }

    return ret
```

最后在代码节点之后，添加一个【飞书】插件节点，把封面 ID 和图片列表存回飞书。输入变量：app_token 引用 start.feishu_URL，records 引用上一代码节点的 records。

到这里，循环内图片处理的完整流程就结束了，进入结束节点。

# 第六流程：AI 图文排版与🛰️草稿写入

本阶段核心目标：这是“临门一脚”。从飞书表格读取所有最终成果（HTML 正文、图片路径、封面 ID、标题），让 AI 做最后一次图文混排，自动发布到🛰️👸号草稿箱。

这里有个关键点：在这个流程里，必须把工作流（三）和（五）中的两个核心模块原封不动地重做一遍！

原因如下：

- 🛰️的 access_token 只有 2 小时有效期，发布草稿前得重新拿一个最新的。（共 3 步）
- Coze 各工作流之间相互隔离，必须重新获取飞书 access_token、重新拼接 URL、重新发起 GET 请求拉取数据。（共 6 步）

新建一个工作流。点击【开始】节点，添加 9 个变量：

- alikey (String)：阿里云 Key
- feishu_token (String)：飞书多维表格链接的 token
- feishu_id (String)：飞书多维表格链接的 id
- records_id (String)：文章 ID
- vx_AppID (String)：🛰️👸号的 AppID
- vx_AppSecret (String)：🛰️👸号的 AppSecret
- app_id (String)：飞书应用里的 id
- app_secret (String)：飞书应用里的 secret
- feishu_url (String)：飞书多维表格链接

模块一：刷新🛰️访问令牌（步骤 2 - 4）

作用：发布前刷新 access_token。

首先，加入【文本处理】节点。输入变量：String1 对应 start.vx_AppID，String2 对应 start.vx_AppSecret。拼接公式为：https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={{String1}}&secret={{String2}}。

其次，加入【HTTP】节点，方法为 GET，URL 引用上一步文本处理节点的 output。

然后，加入【代码】节点，输入 http.body。Python 代码如下：

```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    # 获取input参数，默认为空字符串

    input_str = params.get('input', '')

    try:

        # 解析JSON字符串

        import json

        input_data = json.loads(input_str)

        # 提取access_token值

        access_token = input_data.get('access_token', '')

    except (json.JSONDecodeError, TypeError):

        # 处理JSON解析错误

        access_token = ''

    # 构建输出字典

    ret = {

        "access_token": access_token

    }

    return ret
```

输出：access_token

模块二：再次查询飞书记录（步骤 5 - 10）

作用：再次！重复！从选中文章那一行里抓取所有最终素材，包括 HTML 正文、图片路径、标题、封面 ID。

第一步，加入【HTTP】节点，获取飞书 tenant_access_token。

第二步，加入【代码】节点，提取 token 并解析 app_token / table_id。

第三步，加入【文本处理】节点。输入变量：code_2.app_token、code_2.table_id、start.records_ID。拼接公式为：https://open.feishu.cn/open-apis/bitable/v1/apps/{{String1}}/tables/{{String2}}/records/{{String3}}。

第四步，加入【HTTP】节点，方法为 GET，URL 引用 文本处理_1.output，请求头 Authorization 填写 代码_1.tenant_access_token。

第五步，加入【文本处理】节点，输入 http_3.body，清理飞书返回数据。

第六步，加入【代码】节点，输入 input 引用 文本处理_2.output。Python 代码如下：

```python
async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    # 获取input参数并提供默认值

    input_data = params.get("input", "{}")

    try:

        # 解析JSON数据

        import json

        data = json.loads(input_data)

        # 提取所需字段

        record_fields = data.get("data", {}).get("record", {}).get("fields", {})

        html_original_content = record_fields.get("html原创正文", "")

        original_title = record_fields.get("原创标题", "")

        images = record_fields.get("图片", "")

        cover_id = record_fields.get("封面ID", "")

        # 构建输出字典

        ret = {

            "html_original_content": html_original_content,

            "original_title": original_title,

            "images": images,

            "cover_id": cover_id

        }

    except Exception as e:
```

# 解析失败？直接返回空对象

如果解析环节出错，程序会返回一个空对象，字段包括 html_original_content、original_title、images、cover_id，且值均为空。整个流程最终输出的变量为：html_original_content、original_title、image、cover_id。

ret = {

    "html_original_content": "",

    "original_title": "",

    "images": "",

    "cover_id": ""

}

return ret

## 第三模块：AI 终稿排版与发布（步骤 11 至 14）

### 步骤 11：利用 HTTP 节点让 AI 负责最终排版

这一步要做的是：把文章 HTML 连同图片清单（格式为 url(prompt)|url(prompt)）发给 AI，由模型判断插图位置，输出最终 HTML。

在【代码】节点（步骤 10）之后，新增【HTTP】节点。

请求方法：POST

接口地址：https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

请求头：

Authorization: start.aliKey

请求体（JSON）：

```json
{
    "model": "qwen-plus",
    "messages": [
        {
            "role": "system",
            "content": "你是一个 HTML 排版大师...[省略提示词]...请将图片列表智能插入到 HTML 正文的合适位置...并返回最终的 HTML。"
        },
        {
            "role": "user",
            "content": "文章HTML：\n{{code_3.html_content}}\n\n图片列表：\n{{code_3.image_list_str}}"
        }
    ]
}
```

### 步骤 12：代码节点解析 AI 返回内容（标准链路）

此环节沿用已验证的链路：HTTP 请求 → 文本处理 → 代码解析。

代码节点读取的输入为 http_3.body。

```python
import json

async def main(args: Args) -> Output:

    # 从args中获取输入参数

    params = args.params

    # 获取input参数，默认为空字符串

    input_str = params.get('input', '')

    try:

        # 解析input JSON字符串

        input_data = json.loads(input_str)

        # 提取content内容，访问路径: choices[0].message.content

        if 'choices' in input_data and len(input_data['choices']) > 0:

            message = input_data['choices'][0].get('message', {})

            content = message.get('content', '')

        else:

            content = ''

    except json.JSONDecodeError:

        # 处理JSON解析错误

        content = "无法解析输入的JSON数据"

    except Exception as e:

        # 处理其他异常

        content = f"处理数据时发生错误: {str(e)}"

    # 构建输出字典

    ret = {

        "result": content

    }

    return ret
```

输出字段：result

### 步骤 13：利用 HTTP 节点把文章写入👸号草稿

最后发布：把所有素材组装起来，调用🛰️ add_draft 接口。

在【代码】节点（步骤 12）之后，追加【HTTP】节点。

请求方法：POST

接口地址（表达式）：https://api.weixin.qq.com/cgi-bin/draft/add?access_token={{block_output_146072.access_token}}

请求体（JSON）：

```json
{
  "articles": [
    {
      "title": "{{block_output_121080.original_title}}",
      "thumb_media_id": "{{block_output_121080.cover_id}}",
      "content": "{{block_output_131321.result}}"
    }
  ]
}
```

### 步骤 14：结束节点

---

## 实测复盘：Coze 与 N8N 的最终结论

Coze 的完整流程我已经全部跑通。

实际体验和我在视频里吐槽的差不多——并不轻松。这不是凭感觉，而是客观数据在说话：

N8N 跑通“工作流（五）（AI 作图到上传）”只用了 16 个节点；而在 Coze 端复刻同样功能，我用了 30 多个节点，还不得不亲手写了一个插件才勉强跑通。

为什么 Coze 搭建起来这么麻烦？

根本原因在于它的产品设计在“专业自动化”几个关键维度上存在明显短板。下面是我踩坑两天后总结的真实复盘：

第一，HTTP 节点返回的并非纯净字符串，必须借助“文本处理”节点对数据做二次清洗。

第二，飞书插件缺少按 ID 查询能力。Coze 没有这个原生功能，每次查询都要靠五个节点手动模拟，才勉强抵得上 N8N 中一个节点的工作量。

第三，无法处理二进制文件。这是 Coze 的致命弱点。不自建插件，“工作流（五）”根本无法运行。

第四，节点测试效率低。N8N 自带“图钉”功能，可以锁定某个节点单独运行；而 Coze 点一下“测试”只会跑当前节点，要么从头开始重跑，要么手动填充参数，非常耗时。

第五，插件生态存在“无形墙”。就算你像我一样自己写插件“自救”，Coze 的插件环境也有短板。调用国内接口尚可，一旦涉及国外接口，即便挂了🪜，速度也极慢，稳定性很差。

## N8N 真的完美吗？

当然不是。它对新手有一定门槛，甚至会让人望而却步。

部署方面，Coze 拿来即用，有 Bot ID 就能直接上手；N8N 则要求你自己搞服务器部署或本地 Docker，这一步就劝退了大约 90% 的新手。

学习方面，Coze 是中文界面，插件市场现成，调用国内接口很方便；N8N 是全英文界面，社区插件需要你自己去专门网站找，根本不知道哪个好用、怎么用，非常痛苦。

## 最核心的结论

这才是整场对比测试中最有价值的部分：

Coze 最适合新手入门，以及大规模快速使用。它的“即开即用”和国内接口生态无可匹敌。虽然搭建时比较繁琐，但如果你只是直接套用别人搭好的流程，体验非常棒。

N8N 更适合资深用户，是持续产出内容的强力引擎。部署门槛和上手难度确实高，但一旦跨过去，像 Feishu Lite、二进制文件处理等强力节点，以及高效的测试流程，才是真正的核心优势。

## 给新手的进阶建议

我个人推荐的路径是：

先学一点 Coze，用它来培养开发思维。等你搞清楚什么是“变量”、什么是“API”、什么是“循环”之后，很快就会遇到 Coze 的上限（就像我一样）。到那时，你再切换到 N8N，就会彻底贯通核心流程，真正掌握自动化技术。

## 结语

以上是我在系统学习智能体知识后，通过实践总结出的经验，目前已经应用到公司教育微课👸号的内容创作中。未来我会继续在“赚钱”学习中深耕，更加聚焦于公司办公提效和教育类智能体的研发。