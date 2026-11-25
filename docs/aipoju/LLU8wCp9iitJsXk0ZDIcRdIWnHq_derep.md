# N8N 与 Coze 联手：AI 公众号全自动写作流，7 天实战复盘

来源：https://ocnh25sxi8ai.feishu.cn/docx/IenPdkndho3yAhxUed9cHuCUnfg

大家好，我是工作流实践者小鱼。

最近社群里关于 N8N 自动化的讨论非常火爆，尤其是洋哥在 11 月 10 日发起的那场投票——“会不会拥有碾压式的超级优势？”，点燃了不少“AI 破局”朋友的热情。这让我想到一个更狠的内容生产思路：垂直账号 + 全自动化，打造内容永动机。

我用了整整 7 天，把这个想法落地为一套能真正跑通的“六位一体”超级工作流。它和市面上那些“玩具”方案的本质区别在于：完整打通了从选题到公众号草稿箱的“最后一公里”。

这套“六位一体”流程包括：

1. **自动选题**：抓取爆款并拆解爆款逻辑。
2. **AI 爆款分析**：辅助选题决策。
3. **自动素材采集**：解决内容空洞问题。
4. **AI 原创写作**：产出有“人味”的稿件。
5. **AI 智能作图**：自动配图，并同步至微信图床。
6. **AI 排版发布**：把脏活累活全部代劳，直接存入公众号草稿箱。

这才是公众号自动化的真正“完全体”。

（这个“垂直账号 + 自动化”的顶层思路来自千寻有术老师，特别感谢千寻老师授权！）

我花了 7 天时间，把各种报错和坑全部踩平。接下来，我会用 N8N 和 Coze 两款工具，手把手带你搭建这套“公众号专属工作流”。

现在，进入实操。

---

## 第一部分：工具账号体系搭建

动手前，必须先把工具和账号备齐。这一步如果出错，后续百分之百会报错。

### 1. N8N 运行环境

这是自动化运行的基础环境。建议在本地或云服务器上用 Docker 安装 N8N（默认地址 http://localhost:5678，教程很多，这里略过）。

重点：安装飞书社区节点  
N8N 原生不支持飞书操作，需要装社区插件。

打开 N8N 界面，点击左下角【Settings】。

![](img/460db438086ece4d1e7d65331908c08d.png)

选择【Community Nodes】。

1. 点击【Install a community node】（安装社区节点）。

1. 在弹出的输入框里，填入：n8n-nodes-feishu-lite

![](img/843a970bd9d7d592636b732f367a5ab3.png)

1. 点击【Install】。

> ⚠️ 提醒

> 安装完成后必须重启 N8N 服务（如果是 Docker，就重启一下容器）。否则你在 N8N 里会找不到新安装的飞书节点！

### 2. 飞书多维表格（数据中台）

我们用飞书多维表格来存储所有数据（文章、素材、图片链接等）。

**步骤 1：导入表格模板**

点击这个 [N8N 飞书模板](https://ocnh25sxi8ai.feishu.cn/base/J6jnbdjSNa6NyfsM0tccIulonyf?from=from_copylink) 然后点击创建副本

![](img/f6b42f88a9290767190f9acc44567376.png)

[N8N 飞书模板 副本.base](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XmKsbRp56or7VfxLtqDcAjDrnie)

+ 进入飞书云盘，点击“创建”->“多维表格”，然后在右上角“...”选择“导入”，导入这个模板。

![](img/7205a9ae26fec7c0cab783bce86f87e0.png)

**步骤 2：获取表格 Token 和表格 ID（记在备忘录）**

+ 打开你刚导入的表格，看浏览器地址栏：

+ **https://...f**eishu.c**n/base/[这**里是表格 Token]?table=[这里是表格 ID]

![](img/0c63e1ec1e2f5750d137379b2b09f36e.png)

+ 把这两个值复制到你的备忘录里。

**步骤 3：创建飞书机器人 (App)**

+ 进入“飞书开放平台”（https://open.feishu.cn/?lang=zh-CN），登录后进入【开发者后台】。

+ 点击【创建应用】，选择【企业自建应用】。

![](img/fececeaf29fb1a6d85f67c2a3693d409.png)

+ 名字随便起，比如“我的 N8N 助手”。

**步骤 4：开通权限并获取凭证**

1. 在应用后台，点【权限管理】。

![](img/47967f2be08c1ed2d880ee2c4c4c8840.png)

1. **找到【云**文档】和【多维表格】，把它们下面的所有权限都打开（全勾上！）。

![](img/1cf30b5563b5ce68c1d41d667495f9e0.png)

1. 点【版本管理与发布】，【创建版本】（版本号写 1.0.0），然后立即发布。

1. 点【凭证与基础信息】，把 **App ID** 和 **App Secret** 复制到你的备忘录。

![](img/56fb5eed3f6b8d6266a18384625edd11.png)

**步骤 5：机器人绑定表格**

+ 回到你的多维表格，点右上角“...”，选择【更多】->【添加文档应用】。

![](img/b54c2a27348d6368247f485aea081450.png)

+ 搜索你刚创建的机器人名字（“我的 N8N 助手”），点击它。

![](img/c36d437bf1a8a2bed823cd11bd9d0405.png)

+ **确保权限是【可编辑】**，然后点击【添加】。

![](img/598d584d691b6534834b9cd01e054010.png)

### 3. 微信公众号（发布终端）

> 💡 重要提示：

> 这一步不需要你的公众号认证！只需要是个人订阅号，并且已实名就可以了。

1. 登录你的微信公众号后台（https://developers.weixin.qq.com/platform?tab1=basicInfo&tab2=dev）。

1. 在往下滑，找到【公众号】

![](img/f52f96400161853ea5cdf8a8ac8995c7.png)

1. **获取 AppID**：把【公众号开发信息】里的 AppID(应用 ID) 复制到小本本。

1. **获取 AppSecret**：点击 AppSecret(应用密钥)** 旁边的**【重置】。管理员微信扫码确认后，会显示一串新的密钥，立刻复制到小本本（它只显示一次）。

![](img/0facff0ac4141c36c492fa78da50c8df.png)

1. **配置 IP 白名单**：在同一页往下找，找到【IP 白名单】，点击“修改”。

+ 如果你是本地测试（localhost），直接填：0.0.0.0/0（代表允许所有 IP，仅限测试）。

![](img/7484509e68939f3bcc0fddd8de902677.png)

![](img/81882afd6d4ded496e3114aa876224b9.png)

### 4. 第三方 API Keys（核心凭证）

1. **AI 大模型（阿里百炼）**

+ **地址**: https://bailian.console.aliyun.com/?tab=model#/api-key

+ **获取**：登录后，左下角【密钥管理】，创建密钥。把 AccessKey Secret 复制到小本本，我们后面叫它 阿里 AI Key。

![](img/cc88597e232a909d2dc03399766a3c25.png)

+ **注意**：在 N8N 里用的时候，格式是 Bearer 你的 key（Bearer 后面有个空格）。

1. **素材抓取 (秘塔搜索)**

+ **地址**: https://metaso.cn/search-api/api-keys

+ **获取**：登录后，点击顶部【API】，复制你的 API key。

![](img/25e3af537563d782940dc5d0ab6dd30e.png)

+ **注意**：在 N8N 里用的时候，格式是 Bearer 你的 key（Bearer 后面有个空格）。

1. **公众号爬虫 (极致了数据)**

+ **地址**: https://dajiala.com/main/interface?actnav=0

+ **获取**：登录后，正下方就有，复制 API Key。

![](img/5c31fc8af0dc0bf0ad0ed433a642604a.png)

+ ⚠️ **踩坑警告：** 这家只送 1 块钱，根本不够用！**建议你先充个 20 块**，不然第一个工作流就会因为欠费卡住。（别问我怎么知道的...）

---

好了！“工具箱”准备完毕。

你现在的笔记本上应该有这 **9 把钥匙**：

1. 飞书表格 Token

1. 飞书表格 ID

1. 飞书 App ID

1. 飞书 App Secret

1. 微信 App ID

1. 微信 App Secret

1. 阿里 AI Key

1. 秘塔搜索 Key

1. 极致了数据 Key

**检查一下，如果都齐了，我们就正式开始搭建第一个工作流：【选题灵感库】！**

好的，我们正式开始撰写教程！

---

## 第二部分：N8N 自动化实战篇

## 工作流（一）：选题灵感库 (爬取同行爆款)

![](img/4545f30ecd7ebeaf32207b3d6a5893d3.png)

**本章目标：** 搭建一个工作流，实现“输入关键词 -> 自动爬取 N 篇公众号文章 -> 自动存入飞书多维表格”。

### 步骤 1：Set 节点 - 设定启动变量

**这是整个流程的“总开关”。**我们需要在这里定义爬取关键词、数量，并把“准备工作”里拿到的 API Key 和 Token 填进来。

![](img/ea1efb4ad236a7d9edfba1bde39799c4.png)

1. 在 N8N 中新建一个工作流。

1. 点击 + 号，添加一个 **Set** 节点。

1. **配置节点参数：**

+ **Mode**: Manual Mapping

+ **Fields to Set**：点击 Add Field 添加以下 5 个字段：

+ **Name**: 关键词 (String), **Value**: AI 工作流（或任何你想爬的词）

+ **Name**: 抓取条数 (Number), **Value**: 40（40 就行，不用太多）

+ **Name**: 极致了 API (String), **Value**: [粘贴你"极致了"的 API Key]

+ **Name**: 飞书表格 Token (String), **Value**: [粘贴你飞书表格的 Token]

+ **Name**: 飞书表格 ID (String), **Value**: [粘贴你飞书表格的 ID]

> 💡 Pro-Tip (踩坑点):

> 抓取条数 这一项，类型(Type)一定要选 Number（数字），不要用 String（字符串）。并且，这个数字必须是 20 的倍数（如 20, 40, 60），否则下一步的数学计算会出错。

+ 完成后，点击右上角的【Execute step】运行，确保 OUTPUT（输出）里能看到这 5 个值。

### 步骤 2：Code 节点 - 计算循环次数

**作用：** “极致了”API 一次只爬 20 条。如果我们想爬 40 条，就需要爬 2 页。这个节点就是用来计算总页数的（例如：40 / 20 = 2 页），并输出一个列表让 N8N 循环 2 次。

![](img/93c43d8cb770262558027adbadbafde1.png)

**配置节点参数：**

+ **Language**: JavaScript

+ **Code**：粘贴以下代码：

JavaScript

```
// 教程中的代码是：
// const items = [];
// const page = $json.抓取条数 / 20;
// for(let i = 1; i &lt;= page; i++){
//   items.push({
//     &quot;page&quot;: i
//   })
// }
// return items;

// 我们可以用一个更现代的n8n写法，效果一样：
const pageCount = $json.抓取条数 / 20;
const items = [];

for (let i = 1; i &lt;= pageCount; i++) {
  items.push({ 
    json: { 
      page: i 
    } 
  });
}

return items;
```

+ **Execute step：** 运行。如果上一步“抓取条数”是 40，OUTPUT 应该显示 2 Items。

### 步骤 3：Loop Over Items 节点 - 启动循环

**作用：** 这是我们实现多次爬取的“循环器”。

![](img/e1d464b1417cb816022e446ca96e4d8f.png)

1. 在 Code 节点之后，点击 + 号，添加 **Loop Over Items** 节点。

1. **配置**：**不需要任何配置！** 直接关掉设置窗口。

> 🔍 关键知识点

> 新版 N8N 会提示你“可能不需要这个节点”，因为它默认会为多项输入自动循环。但我们必须保留它！ 因为在本工作流的最后（第 6 步），我们需要把数据线连回到这个节点上，形成一个“闭环”。

### 步骤 4：HTTP 节点 - 调用“极致了”API

**作用：** 在循环内部，根据 Set 节点的关键词和 Loop 节点的页码，真正去执行爬取。

![](img/1a891af8f1a032d5902422c7cdd0d1d8.png)

![](img/af53891d2cbd60f03008562652d19820.png)

1. 在 Loop Over Items 节点**之后**的 + 号上添加 **HTTP Request** 节点。

1. **配置节点参数：**

+ **Method**: POST

+ **URL**: https://www.dajiala.com/fbmain/monitor/v3/kw_search

+ **Send Headers:****开启**

+ Specify Headers:Using Fields Below

+ **Name：** Content-Type

+ **Value：**application/json

+ Body Content Type: JSON

+ **Specify Body**: Using JSON

+ **JSON**: **必须**切换到 **fx**** (Expression)** 模式。

+ **粘贴**以下代码：

1. JSON

```
{
    &quot;kw&quot;: &quot;{{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;关键词&#x27;] }}&quot;,
    &quot;sort_type&quot;: 1,
    &quot;mode&quot;: 3,
    &quot;period&quot;: 7,
    &quot;page&quot;: {{ $json.page }},
    &quot;key&quot;: &quot;{{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;极致了API&#x27;] }}&quot;
}
```

1. ⚠️ **踩坑实录：****key**** vs ****token****，****String**** vs ****Number****

1. “极致了”API V3 版本要求使用 key 作为凭证，不是 token。

1. page 是数字，它的 {{...}} 外面**不能**加双引号。

1. **记得给“极致了”充钱！** 赠送的 1 块钱不够用，会报错 balance not enough。

+ **Execute step**：运行。OUTPUT 应该显示 1 Item，json 数据里包含一个 data 列表。

### 步骤 5：Code 节点 - 数据清洗与映射

**作用：** “极致了”API 返回的字段名（如 t_title）和飞书表格的列名（如标题）对不上，而且数据类型也不对（如 read 是字符串）。此节点用于“翻译”和“清洗”。

![](img/fb8c532f4f4857f1dc78bfca6b37ae4c.png)

1. 在 HTTP Request 节点之后添加 **Code** 节点。

1. **配置节点参数：**

+ **Language**: JavaScript

+ **Code**：粘贴以下代码：

1. JavaScript

```
// 这是一个“转义”函数，专门处理特殊字符
function escapeJSON(str) {
  if (typeof str !== &#x27;string&#x27; || str === null) {
    return str; // 如果不是字符串（比如数字）或为空，就直接返回
  }
  return str.replace(/\\/g, &#x27;\\\\&#x27;)  // 1. 转义反斜杠
            .replace(/&quot;/g, &#x27;\\&quot;&#x27;)   // 2. 转义双引号 (这就是害您崩溃的元凶!)
            .replace(/\n/g, &#x27;\\n&#x27;)   // 3. 转义换行符
            .replace(/\r/g, &#x27;\\r&#x27;)   // 4. 转义回车符
            .replace(/\t/g, &#x27;\\t&#x27;);  // 5. 转义制表符
}

// --- 您的老代码，但加了转义 ---

const articles = $json.data;
const formattedData = [];

for (const article of articles) {
  
  const newItem = {
    // 关键：对所有【字符串】字段使用转义函数
    &quot;标题&quot;: escapeJSON(article.title),
    &quot;文章链接&quot;: escapeJSON(article.url),
    &quot;正文&quot;: escapeJSON(article.content),
    &quot;发布时间&quot;: escapeJSON(article.publish_time_str),
    &quot;公众号名称&quot;: escapeJSON(article.wx_name),
    &quot;分类&quot;: escapeJSON(article.classify),
    
    // 【数字】字段不需要转义
    &quot;阅读量&quot;: Number(article.read) || 0,
    &quot;点赞数&quot;: Number(article.praise) || 0,
    &quot;在看数&quot;: Number(article.looking) || 0
  };
  
  formattedData.push(newItem);
}

// 保持输出 20 Items
return formattedData;
```

执行本环节。预期产出 1 条数据，其中 json.data 字段内已妥善存放 20 篇经过清理的稿件。

### 步骤 6：Feishu Lite 模块 - 集中写入云表格

**本环节功能：** 把前一环已整理的 20 条记录，以批量方式合并提交到飞书云表格。

![](img/c6381dddb7a0e75c623eea1cda968ab9.png)
1. 在 Code（数据清洗）模块完成后，紧接着插入 **Feishu Lite** 节点。

1. **模块参数设置：**

+ 凭证 (Credentials)：选用你事先创建的飞书机器人。

+ **资源类型 (Resource)**：多维表格

+ **操作类型 (Operation)**：**新增记录** (Record: Batch Add)

+ **多维表格 Token**：采用 fx 表达式 {{ $('Set').item.json['飞书表格Token'] }}(我这里是直接填写的，各家基本相通)

+ **多维表格 ID**：采用 fx 表达式 {{ $('Set').item.json['飞书表格ID'] }}

+ **请求体 JSON (Request Body JSON)**：

+ 必须切换至 **fx (Expression)** 模式。

+ 复制下方脚本（这是精简写法）：

+ JavaScript

```
{
  &quot;fields&quot;: {
    &quot;标题&quot;: &quot;{{ $json[&#x27;标题&#x27;] }}&quot;,
    &quot;文章链接&quot;: &quot;{{ $json[&#x27;文章链接&#x27;] }}&quot;,
    &quot;正文&quot;: &quot;{{ $json[&#x27;正文&#x27;] }}&quot;,
    &quot;发布时间&quot;: &quot;{{ $json[&#x27;发布时间&#x27;] }}&quot;,
    &quot;阅读量&quot;: {{ $json[&#x27;阅读量&#x27;] }},
    &quot;点赞数&quot;: {{ $json[&#x27;点赞数&#x27;] }},
    &quot;再看数&quot;: {{ $json[&#x27;在看数&#x27;] }},
    &quot;分类&quot;: &quot;{{ $json[&#x27;分类&#x27;] }}&quot;,
    &quot;公众号名称&quot;: &quot;{{ $json[&#x27;公众号名称&#x27;] }}&quot;
  }
}
```

> 🔍 **核心知识：集中写入的诀窍**

+ **批量原理**：步骤 5 的 Code 节点已把数据组织成 { json: { data: [ ...20篇稿件... ] } } 的结构。

![](img/4c0dfd9d871c9deb1986565eaf0b346f.png)

+ Feishu Lite 模块在表达式模式下获取 { "data": $json.data } 之后，会判断 $json.data 是数组，进而自动完成批量入库。

+ **好处**：仅需 **1 次 API 调用** 便可写入 20 条数据，有效避免“网络中断”（connection closed）与 JSON 转义问题，效率显著提升。

### 步骤 7：完成环路并启动执行

1. 最后，从 **Feishu Lite 节点** 的输出端（右侧圆点）引出连线，接到 **Loop Over Items 节点** 的输入端（左侧圆点）。

![](img/1acf31850140dabc4a4fbca45fdba4dd.png)

1. **保存**当前工作流。

点击底部的 【Execute workflow】 按钮！

打开飞书云表格核对一下，是不是 40 篇文章瞬间全部导入？

![](img/eb761a5626d57231a528c58b3e9abf48.png)

## 工作流（二）：AI 选题定位与爆款潜力诊断

**本章目标：** 自动读取工作流（一）已写入飞书的全部文章，再让 N8N “逐篇” 将文章交给 AI，由 AI 对每篇文章的爆款可能性、目标用户画像、核心关键词等进行分析，最后将分析结果回写到飞书表格对应行中。

![](img/b608372f9de891cda688775120cd523d.png)

### 步骤 1：Set 模块 - 配置中心

**本环节功能：** 集中保存本工作流需要的所有“密钥”。

![](img/d31db2da3d97fd40978eb8526c2e6d8e.png)

**模块参数设置如下：**

+ **Fields to Set**：新增 4 个字符串字段：

+ **Name**: 阿里AIKey, **Value**: [粘贴你的阿里百炼 AccessKey Secret]

+ **Name**: 飞书表格Token, **Value**: [粘贴你的表格 Token]

+ **Name**: 飞书表格ID, **Value**: [粘贴你的表格 ID]

+ 执行一次。

### 步骤 2：Feishu Lite 模块 - 读取全部文章

**本环节功能：** 把此前存入飞书的全部文章（共 40 条）一次读完。

![](img/e8fdba81a528e1abf7ba81eb2eb2652d.png)

**模块参数设置如下：**

+ **凭证**：选用 我的飞书机器人。

+ **资源类型**: 多维表格

+ **操作类型**：**查询记录** (Record: List)

+ **多维表格 Token**：通过 fx 表达式填写 {{ $json['表格token'] }}

+ **多维表格 ID**：通过 fx 表达式填写 {{ $json['表格id'] }}

+ **请求体 JSON (Body)**：

+ 切换至 **fx (Expression)** 模式。

```
{
  &quot;page_size&quot;: 100
}
```

+ 执行本步骤。预期输出为 40 个条目（具体数量取决于抓取结果）。

### 步骤 3：Loop Over Items 模块 - 启动逐条处理

**本环节功能：** 由于需要对 40 篇文章逐个做 AI 分析并更新数据，因此必须启用循环节点。

![](img/11093fb875648de4ae4364a6745ea768.png)

1. 在 Feishu Lite 模块之后加入 **Loop Over Items** 节点。

1. **配置**：无须设置，直接关闭窗口。

### 步骤 4：Code 模块 - 组织 AI 发送数据（循环内）

**本环节功能：** 在循环内部，提取当前文章的标题、正文等字段，并将其“打包”成字符串，准备发送给 AI。

![](img/54a7ea169eb9526153fc8195b4f203a2.png)

1. 在 Loop Over Items 节点后方的 + 号处插入 **Code** 节点。

1. **模块参数配置如下：**

+ **语言**: JavaScript

+ **代码**：粘贴如下脚本：

1. JavaScript

```
const items = $input.all(); 
// 假设目标数组在 items[0].json.data.items 或者 items[0].json.fieldsArray
const arr = items[0].json?.data?.items ?? items[0].json?.fields ?? items.map(i =&gt; i.json);

// 将其序列化为字符串（漂亮格式，便于调试）
const str = JSON.stringify(arr, null, 2);

// 返回一个字段 stringified 供下游引用
return [{ json: { stringifiedArray: str } }];

```

+ 运行本环节。输出应为 1 条数据。

### 步骤 5：HTTP 模块 - 调用 AI 进行分析（循环内）

**本环节功能：** 将上一步整理好的数据“喂”给 AI，让其完成分析。

![](img/3ee94c8e1e940f4c9f0eb3f41b3b3804.png)

![](img/103000b65e9551a2e5db3e7803376248.png)

1. 在 Code 模块之后添加 **HTTP Request** 节点。

1. **模块参数配置如下：**

+ **请求方法**: POST

+ **接口地址**: https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

+ **请求头**：

+ Authorization: (表达式) Bearer {{ $('Edit Fields').item.json['alikey'] }}

+ **请求体** (JSON，**fx (Expression)** 模式):

+ 粘贴下方脚本：

1. JavaScript

```
{
  &quot;model&quot;: &quot;qwen-plus&quot;,
  &quot;messages&quot;: [
    {
      &quot;role&quot;: &quot;system&quot;,
      &quot;content&quot;: &quot;You are a helpful assistant. When given a JSON array of article items, parse the array and evaluate each item for viral potential. Follow the user&#x27;s output schema exactly and do not produce any extra commentary—only return valid JSON.&quot;
    },
    {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: &quot;你现在的任务是：给定一组数据包含 ID、标题、正文、发布时间、分类、点赞数等信息，分析爆款潜力、用户画像、文章目标、关键词。你的输出要求：为每条文章打一个 爆款评分（0–100，越高越容易成为爆款）。给出一句话的 爆款理由。 给出用户画像和文章目标。提取文章的核心关键词。输出格式：必须是一个 JSON ，字段为：{ 爆款指数: 0~100数字 , 爆款理由:&#x27;XXXXX&#x27;, 用户画像:&#x27;XXXX&#x27;,文章目标:&#x27;XXXX&#x27;,关键词:&#x27;XX XX XX&#x27; } 约束条件：只输出纯 JSON，不要解释文字。缺失信息时用合理缺省值（比如分数为 0，理由留空）。文章如下：&quot;
    },
 {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: {{ JSON.stringify($json.stringifiedArray)}}
}
  ]
}
```

+ 执行本步骤。耗时稍长。预期输出为 1 条数据，内容为 AI 返回的 JSON 字符串。

### 步骤 6：Code 模块 - 解析并清洗 AI 回复（循环内）

**本环节功能：** 这是一个曾经踩过的“大坑”。AI 返回的 JSON 字符串可能含有特殊字符（例如双引号），必须先用 JSON.parse 解析，再用 escapeJSON 进行“清洗”，才能安全地写入飞书。

![](img/239430c0f2e21295d0d7ca91f2fb991a.png)

1. 在 HTTP Request 模块之后添加 **Code** 节点。

1. **模块参数配置如下：**

+ **语言**: JavaScript

+ **代码**：粘贴如下脚本：

1. JavaScript

```
// 1. 这是一个“转义”函数，防止JSON注入错误function escapeJSON(str) {
  if (typeof str !== &#x27;string&#x27; || str === null) return str;
  return str.replace(/\\/g, &#x27;\\\\&#x27;).replace(/&quot;/g, &#x27;\\&quot;&#x27;).replace(/\n/g, &#x27;\\n&#x27;).replace(/\r/g, &#x27;\\r&#x27;).replace(/\t/g, &#x27;\\t&#x27;);
}

// 2. (安全处理函数) 检查字段是否是数组function safeJoin(data) {
  if (Array.isArray(data)) return data.join(&#x27;、&#x27;); 
  if (typeof data === &#x27;string&#x27;) return data; 
  return &quot;&quot;;
}

// 3. AI返回的原始JSON字符串const aiResponseString = $json.choices[0].message.content;
const aiData = JSON.parse(aiResponseString);

// 4. 构建我们要写入飞书的干净数据const fieldsToUpdate = {
  // 5.【BUG修正】AI返回的是&quot;关键词&quot;，我们表格叫&quot;核心关键词&quot;&quot;核心关键词&quot;: escapeJSON(safeJoin(aiData.关键词)),
  &quot;爆款指数&quot;: aiData.爆款指数 || 0, // 数字，不用转义&quot;爆款理由&quot;: escapeJSON(aiData.爆款理由 || &quot;&quot;), 
  &quot;用户画像&quot;: escapeJSON(safeJoin(aiData.用户画像)),
  &quot;文章目标&quot;: escapeJSON(safeJoin(aiData.文章目标))
};

// 6. 返回这个干净的对象给下一个节点return {
  json: fieldsToUpdate
}
```

+ 运行本环节。输出应为 1 条数据，内含 核心关键词、爆款指数 等共 5 个字段。

### 步骤 7：Feishu Lite 模块 - 更新表格（循环内）

**本环节功能：** 把上一步解析好的 AI 数据，**更新**回飞书表格的对应行。

![](img/8166354cec4c27cba05a775313b2959b.png)

# 收尾：把分析结果写回飞书

在 AI 解析模块（Code）跑完后，紧接着安上 Feishu Lite 模块，把结果同步回多维表格。

按下面这套参数填报：

- 凭证（Credentials）：选“我的飞书机器人”。
- 动作（Operation）：选“更新记录”。
- 多维表格 Token：写入表达式 `{{ $('Edit Fields').item.json['表格token'] }}`。
- 多维表格 ID：写入表达式 `{{ $('Edit Fields').item.json['表格id'] }}`。
- 记录 ID（Record ID）：写入表达式 `{{ $('Loop Over Items').item.json.ID }}`。
- 请求体 JSON（Body）：**务必切到 fx（Expression）模式**，再粘贴下面这段 JavaScript 代码（最稳妥、最高效的写法）：

JavaScript

```
{
  &quot;fields&quot;: {
    &quot;AI爆款指数&quot;:{{ $json[&quot;爆款指数&quot;]}},
    &quot;AI爆款理由&quot;:&quot;{{ $json[&quot;爆款理由&quot;]}}&quot;,
    &quot;用户画像&quot;:&quot;{{ $json[&quot;用户画像&quot;] }}&quot;,
    &quot;文章目标&quot;:&quot;{{ $json[&quot;文章目标&quot;] }}&quot;,
    &quot;关键词&quot;:&quot;{{ $json[&#x27;核心关键词&#x27;] }}&quot;
  }
}
```

### 步骤 8：环路闭合，启动运行

从 Feishu Lite 模块右边的出口点拉线，接回 Loop Over Items 模块左边的入口点，让循环跑通。

保存流程，点页面最下方的【Execute workflow】按钮，开始执行。

整个流程不算飞快，跑 40 篇文章大约要 5 到 10 分钟。这时你可以打开飞书多维表格，看着 AI 分析结果一行行被填满，挺有成就感的。

好了，继续下一部分！

---

## 第三套流程：自动搜罗素材（AI 提炼关键词 + 全网搜集）

**这一段的目标：** 人机协作。先由你在飞书表格里挑一篇“爆款潜力股”，再让 N8N 自动抓出文章里的核心关键词，用这些关键词在全网搜集相关新资料，最后存回飞书。

![](img/addb5fb16c55b810b862422310d00638.png)

先动手操作：打开飞书多维表格，找到跑完流程（二）后的数据，挑选一篇你最想改写的文章。把最左边那串以 rec... 开头的记录 ID 复制下来，记在本子上。

![](img/281e491d5316dbc3a7925a9357f349ab.png)

新建一个空白流程。

---

### 步骤 1：Set 模块——参数仓库（支持人工指定）

**作用：** 预设本流程要用的全部密钥与 ID，重点是把你手动挑选的文章 ID 填进去。

![](img/e80ad7190a498361e635fab80a2f9adf.png)

**Fields to Set**：新增 4 个字符串字段：

- 名称：飞书表格Token，值：[粘贴你的表格Token]
- 名称：飞书表格ID，值：[粘贴你的表格ID]
- 名称：选中文章ID，值：[粘贴你刚从飞书复制的那个 rec... ID]
- 名称：搜索接口key，值：Bearer [粘贴你“秘塔搜索”的API Key]

跑一遍这一步。

> 💡 小提示：搜索接口key 里，Bearer 和 API Key 中间要留一个空格，这是秘塔搜索 API 的鉴权规范。

---

### 步骤 2：Feishu Lite 模块——读取种子文章

**作用：** 按照步骤 1 里指定的选中文章 ID，把这一整行的数据都抓出来。

![](img/20ab4cb1b8e01c5eeedfb960c2d82421.png)

**参数设置：**

- 凭证：选“我的飞书机器人”。
- 动作：查询记录 - 通过记录ID。
- 多维表格 Token：填表达式 `{{ $json['飞书表格Token'] }}`。
- 多维表格 ID：填表达式 `{{ $json['飞书表格ID'] }}`。
- 记录 ID（Record ID）：填表达式 `{{ $json['选中文章ID'] }}`。

运行这一步。输出应该显示 1 个 Item，JSON 里就是我们之前调试时看到的那个复杂“事实”结构。

---

### 步骤 3：Code 模块——拆解核心关键词

**作用：** 这就是关键词提取器与拆分器，负责把内容拆成一个个独立的关键词。

![](img/a7ec8a28ad6ed469397101877909db7c.png)

1. 在 Feishu Lite 模块之后，插入一个 Code 模块。
2. 参数如下：
   - 语言：JavaScript
   - 代码：粘贴下面这段已经调试通过的代码：

JavaScript

```
const raw = $input.first().json.data.records[0].fields[&quot;关键词&quot;]?.[0]?.text ?? &quot;&quot;;

const keywords = [...new Set(
  raw.replace(/\u3000/g,&#x27; &#x27;)
     .replace(/[，。、“”‘’：:；;、|｜·\t\r\n]+/g,&#x27; &#x27;)
     .split(/\s+/).map(s=&gt;s.trim()).filter(Boolean)
)];

// 变成 [{ keyword: &quot;XX&quot; }, ...]
return keywords.map(k =&gt; ({ json: { keyword: k } }));
```

3. 运行这一步。输出应该展示多个 Item（比如 3 个或 5 个），每个 Item 长这样 `{ "json": { "keyword": "..." } }`。

---

### 步骤 4：Loop Over Items 模块——开启关键词循环

**作用：** 把步骤 3 输出的每个关键词都遍历一遍，分别触发一次搜索。

![](img/4b487988d75489e11e53de0ad03457be.png)

1. 在 Code 模块之后加入 Loop Over Items 模块，不用额外配置，直接关闭设置窗口。

> 🔍 关键知识点
>
> 这个模块是任务分发器。它还会提供一个 done（完成）输出分支，等全部搜索任务结束后，再进行汇总处理。

---

### 步骤 5：HTTP Request 模块——循环内调用秘塔搜索

**作用：** 在循环里面，拿着当前关键词去全网搜索。

![](img/3e7fc10bd8568d616f38b49cb26cdf63.png)

![](img/6c76dc6d1588ebb3a9cd5e5baa327295.png)

1. 在 Loop Over Items 模块后面的加号位置，放一个 HTTP Request 模块。
2. 参数配置如下：
   - 方法：POST
   - 地址：https://metaso.cn/api/v1/search
   - 请求头：（使用 Using Fields Below 模式）
     - Authorization：（表达式）`{{ $('Edit Fields').item.json['搜索接口key'] }}`（如果前面 Set 模块没加 Bearer，就在这里补上）
     - Accept：application/json
   - 请求体：
     - Body Content Type: JSON
     - 指定 Body：Using JSON
     - JSON：切换到 Expression 模式。（注意：用 Expression 模式加 `{{...}}` 表达式是 N8N 的标准做法）。
     - 粘贴下面（你提供的）代码：

JSON

```
{
&quot;q&quot;:&quot;{{ $json.keyword }}&quot;,
&quot;scope&quot;:&quot;webpage&quot;,
&quot;includeSummary&quot;:true,
&quot;size&quot;:&quot;1&quot;,
&quot;includeRawContent&quot;:true,
&quot;conciseSnippet&quot;:true
} 
```

3. 运行这一步。输出应为 1 个 Item，其中 JSON 数据包含 webpages 数组（即搜索结果）。

![](img/9d791d0d75a161d4220229c92cb08ce8.png)

---

### 步骤 6：Code 模块——汇总并整理素材

**作用：** 这是流程的汇总环节。它会等步骤 5 里所有循环全部跑完，把全部搜索结果（content 或 summary）合并、清洗（去掉 URL 和 Markdown 格式），并整理好回写飞书需要的 ID 信息。

![](img/26fd70e5daf9bd21697147aa4d9fae40.png)

1. 在 Loop Over Items 模块之后，点击加号，新增一个 Code 模块。
2. 关键连线：从 Loop Over Items 模块底部的 done 输出端口，拉一根线到这个新加的 Code 模块。
3. 参数配置：
   - 语言：JavaScript
   - 代码：粘贴下面（你优化过的）代码：

JavaScript

```
// 1. 收集所有 item 的 webpages[].content
const items = $input.all();

const contents = items.flatMap(it =&gt; {
  const pages = it.json?.webpages ?? [];
  return pages
    .map(p =&gt; p?.content || p?.summary || &quot;&quot;)
    .filter(Boolean);
});

// 2. 清理：去掉 URL 和 Markdown 链接
const cleanContents = contents.map(c =&gt; {
  return c
    // 去掉 markdown 链接 [文字](http://xxx)
    .replace(/\[.*?\]\(https?:\/\/.*?\)/g, &quot;&quot;)
    // 去掉裸露的 http/https 链接
    .replace(/https?:\/\/\S+/g, &quot;&quot;)
    // 去掉多余的空格
    .trim();
});

// 3. 拼接成一个大字符串，用换行隔开
const combined = cleanContents.join(&quot;\n\n&quot;);

// 4. 从“人工选中文章”节点取 token 和 ID
const src = $(&#x27;Edit Fields&#x27;).first().json;
const 表格token = src[&#x27;飞书表格Token&#x27;];
const 表格ID = src[&#x27;飞书表格ID&#x27;];

// 5. !! 【BUG修正处】!!
//    我们给它起的名字是 &#x27;选中文章ID&#x27;
const 记录ID = src[&#x27;选中文章ID&#x27;];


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

4. 运行这一步。输出应为 1 个 Item，包含表格token、记录ID 以及合并后的内容。

---

### 步骤 7：Feishu Lite 模块——把素材写回表格

**作用：** 把步骤 6 汇总好的合并内容，更新回飞书表格里之前选定的那一行。

![](img/725136f160d486aec6a9e6aa19dcee30.png)

1. 在 Code_Packager 模块之后，再接一个 Feishu Lite 模块。
2. 参数配置：
   - 凭证（凭证）：你的飞书机器人
   - 动作：更新记录
   - 多维表格 Token：填表达式 `{{ $json.表格token }}`
   - 多维表格 ID：填表达式 `{{ $json.表格ID }}`
   - 记录 ID（Record ID）：填表达式 `{{ $json.记录ID }}`
   - 请求体 JSON（Body）：
     - 请切换到 Expression 模式。
     - 粘贴下面代码：

JSON

```
{
  &quot;fields&quot;:{
  &quot;素材&quot;:{{ $json[&#x27;合并内容&#x27;].toJsonString() }}
  }
} 
```

> 🔍 关键知识点（踩坑提醒）：
>
> 为什么要用 `.toJsonString()`？因为抓回来的素材（`$json.合并内容`）里大概率含有双引号这类特殊符号。要是直接在 fx 模式里写 `{ "fields": { "素材": $json.合并内容 } }`，飞书 API 很可能因为 JSON 不合法而拒绝。推荐用 Expression 模式配合 `{{ ... .toJsonString() }}`，这样 N8N 在发送前就能把长字符串安全转义。

---

## 第四套流程：AI 撰稿工厂

**本节目标：** 自动读取飞书表格同一行里的全部素材（原文、AI 分析、新采集素材），把它们拼成一个超级 Prompt 丢给 AI，让它生成带 HTML 排版的新文章、新标题和图片提示词，最后把结果写回飞书。

![](img/b5bd244828b10af08551a4c7bcf0bd78.png)

### 步骤 1：Set 模块——参数仓库

**作用：** 预设本项目要用的全部密钥与 ID。

![](img/5c49d6bdc24a231985ad06d1e8bc5986.png)

**Fields to Set**：新增 4 个字符串字段：

- 名称：阿里AIKey，值：[粘贴你的阿里百炼AccessKey Secret]
- 名称：飞书表格Token，值：[粘贴你的表格Token]
- 名称：飞书表格ID，值：[粘贴你的表格ID]
- 名称：选中文章ID，值：[粘贴你一直在用的那个 rec... ID]

运行一次这一步。

---

### 步骤 2：Feishu Lite 模块——读取全部素材

**作用：** 把选定行里的全部数据读出来，包括原文、AI 分析结果、新采集素材等。

![](img/80ac9ec6f2ea4e2843ea6472532172eb.png)

**参数设置：**

- 凭证：我的飞书机器人
- 动作：查询记录 - 通过记录ID
- 多维表格 Token：填表达式 `{{ $json['飞书表格Token'] }}`
- 多维表格 ID：填表达式 `{{ $json['飞书表格ID'] }}`
- 记录 ID（Record ID）：填表达式 `{{ $json['选中文章ID'] }}`

运行这一步。输出应显示 1 个 Item。

---

### 步骤 3：Code 模块——组装超级 Prompt

**作用：** 把所有素材（原文、采集素材、AI 分析）提取出来，合并成一个超大字符串，作为 Prompt 发给 AI。

![](img/f98e1231fdce3e1ab69faf2d2d7f199a.png)

1. 在 Feishu Lite 模块之后，添加一个 Code 模块。
2. 参数配置：
   - 语言：JavaScript
   - 代码：粘贴下方代码：

JavaScript

# N8N 实战：AI 自动写作与配图全流程

```
let a = &quot;爆款理由：&quot; + $input.first().json.data.records[0].fields[&quot;AI爆款理由&quot;][0].text+&quot;|&quot;
let b = &quot;文章目标：&quot; + $input.first().json.data.records[0].fields[&quot;文章目标&quot;][0].text+&quot;|&quot;
let c = &quot;参考文章：&quot; + $input.first().json.data.records[0].fields[&quot;正文&quot;][0].text+&quot;|&quot;
let d =&quot;用户画像：&quot;  +  $input.first().json.data.records[0].fields[&quot;用户画像&quot;][0].text+&quot;|&quot;
let e = &quot;素材：&quot; + $input.first().json.data.records[0].fields[&quot;素材&quot;][0].text+&quot;|&quot;

return [{
  data:a+b+c+d+e
}]
```

点击运行（Execute step）后，系统会输出一条记录，`data` 字段里是全部内容拼接成的长字符串。

### 步骤 4：HTTP 节点 —— 把 Prompt 交给 AI 撰稿

这一步的任务是将前面整理好的 Prompt 发送给大模型，触发文章生成。

![](img/0532f1512b12ae488692a53710b533b3.png)

![](img/194928a37028c6ea5577c15a937f416e.png)

在 Code 节点之后，新增一个 **HTTP Request** 节点。

配置节点参数：

+   **Method**: POST

+   **URL**: https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

+   **Headers**:

+   Authorization：（表达式）Bearer {{ $('Set').item.json['阿里AIKey'] }}

+   Content-Type: application/json

+   **Body**（需切换至 **fx / Expression 模式**）：

+   将以下代码完整粘贴进去：

1.  JavaScript

```
{
  &quot;model&quot;: &quot;qwen-plus&quot;,
  &quot;messages&quot;: [
    {
      &quot;role&quot;: &quot;system&quot;,
      &quot;content&quot;: &quot;You are a helpful assistant. When given a JSON array of article items, parse the array and evaluate each item for viral potential. Follow the user&#x27;s output schema exactly and do not produce any extra commentary—only return valid JSON.&quot;
    },
    {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: &quot;你是一名资深新媒体写作专家，擅长公众号爆款文章的拆解与创作。我将提供以下信息：1. 同行文章（作为参考，分析其结构和亮点，但不能抄袭）。2. 爆款理由（同行文章为什么能火的核心要素）。3. 用户画像（目标读者是谁，他们的兴趣、痛点、需求）。4. 文章目标（比如：引发共鸣、提供干货、塑造权威、带动转化）。5. 关键词（文章必须包含的核心词）。6. 素材（文章可用的数据、案例、故事、观点）。你的任务：1. 根据以上信息写一篇【公众号原创文章】，必须原创，不能照搬同行文章。2. 借鉴同行文章的爆款元素（如开头钩子、节奏感），但要用新的表达方式。3. 文章要求：- 结构清晰：强烈代入感的开头、分点论述的正文、总结或行动号召的结尾。- 文风亲和、有温度，贴近目标用户的阅读习惯。- 内容既有干货信息（数据、案例、观点），又能引发情绪共鸣。- 自然融入关键词，避免生硬堆砌。内容里不要写标题，单独写标题。4、标题要求格式为[数字]+[人群]+[痛点]+[解决方案]=爆款标题。  输出要求：- 必须输出为 JSON 格式，结构如下：{ &#x27;htmlContent&#x27;: &#x27;这里放完整的 HTML 文章&#x27;,&#x27;content&#x27;:&#x27;这里写正常的文章，内容和html一致，只是去掉标签，方便阅读。&#x27;,Prompt&#x27;:[{&#x27;text&#x27;:&#x27;这里放图片提示词（只描述画面，不要文字）&#x27;},{&#x27;text&#x27;:&#x27;...&#x27;}],title:&#x27;根据文章生成的爆款标题。&#x27;}- 具体规则：1. &#x27;content&#x27; 部分必须是完整的公众号文章，使用 HTML 格式（包括标题、开头、正文、总结）。2. &#x27;Prompt&#x27; 数组中必须包含至少 3 个以上插图点，每个对象里有详细的图片提示词。3. 图片提示词只描述画面场景或氛围，禁止出现文字（如海报、文案等字样）。4. 生成时不要输出任何解释说明，不要有 Markdown 代码块，只能输出符合要求的 JSON。5、文章的字数2000字左右。6、htmlContent和content开头不要写标题，直接引入开头场景。&quot;
    },
{
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: {{ $json.data.toJsonString() }}
    }
  ]
} 
```

点击执行（Execute step），此步骤耗时较长，请稍候。AI 返回的结果位于 `json.choices[0].message.content` 中，是一个包含 `article_html` 的 JSON 格式字符串。

> 🔍 实用技巧

> 如果传入变量里带有 `/n`、`\\` 等符号，导致下游节点解析异常，可以尝试在变量后面追加 `.toJsonString()`。

![](img/b661fd88cf2fed0083e4623e133275b4.png)

![](img/2388a739ef34a137f5513e22076ccbff.png)

>

### 步骤 5：Code 节点 —— 把 AI 字符串还原成对象

AI 返回的是 JSON 字符串（"{...}"），必须用 JSON.parse 转换成 N8N 能识别的对象（{...}），去掉多余转义符，让数据更清晰。

![](img/3ed34b02c722ea3704cd7fdb4dd73009.png)

紧接着 HTTP Request 节点，再插入一个 **Code** 节点。

参数设置如下：

+   **Language**: JavaScript

+   **Code**：粘贴下方已验证的代码：

1.  JavaScript

```
// 拿到原始 JSON 字符串
const raw = $json[&quot;choices&quot;][0][&quot;message&quot;][&quot;content&quot;];

// ！！！！！！！！！！！！
// 修复点：上游 AI 节点返回的 JSON 字符串中包含了无效的转义字符 \p
// 这会导致 JSON.parse() 失败。
// 我们在解析之前，使用正则表达式 /\\p/g (全局搜索) 
// 将所有非法的 \p 替换为 p，从而修复这个 JSON 字符串。
const cleanedRaw = raw.replace(/\\p/g, &#x27;p&#x27;);
// ！！！！！！！！！！！！

// 解析成对象
let parsed;
try {
  // 使用清理过的字符串进行解析
  parsed = JSON.parse(cleanedRaw); 
} catch (e) {
  throw new Error(&quot;解析失败: &quot; + e.message);
}

// 把 Prompt 数组转成字符串
// 比如拼接成多行，每行一个提示词
let promptStr = &quot;&quot;;
if (Array.isArray(parsed.Prompt)) {
  promptStr = parsed.Prompt.map(p =&gt; p.text).join(&quot;|&quot;);
}

// 给解析结果加一个字段
parsed.PromptString = promptStr;

// 输出结果
return parsed;
```

运行完成后，应生成 1 条数据，json 内部包含 htmlContent、content、PromptString 等字段。

### 步骤 6：Feishu Lite 节点 —— 把稿件写回多维表格

本步骤负责把 AI 生成的正文、标题、提示词同步更新到飞书多维表格。

![](img/d748d39e8188771d2a066ef0916529e6.png)

在 Code（解析 AI）节点之后，添加一个 **Feishu Lite** 节点。

具体配置：

+   Credentials（凭证）：我的飞书机器人

+   **Operation**：**更新记录**（Record: Update）

+   **多维表格 Token**：fx 表达式 {{ $('Edit Fields').item.json['飞书表格Token'] }}

+   **多维表格 ID**：fx 表达式 {{ $('Edit Fields').item.json['飞书表格ID'] }}

+   **记录 ID**：fx 表达式 {{ $('Edit Fields').item.json['选中文章ID'] }}

+   **请求体 JSON（Body）**：务必切换到 **Expression 模式**，然后粘贴以下代码：

+   JSON

```
{&quot;fields&quot;:{
  &quot;html原创正文&quot;:{{ $json.htmlContent.toJsonString() }},
&quot;原创正文&quot;: {{ $json.content.toJsonString() }},
&quot;图片提示词&quot;:{{ $json.PromptString.toJsonString() }},
&quot;原创标题&quot;:{{ $json.title.toJsonString() }}
}}
```

1. 🔍 避坑提醒（亲测经验）

+   为什么必须使用 `.toJsonString()`？这是我们踩过的坑。AI 产出的 HTML 或标题里几乎一定包含双引号 `"` 或换行符 `\n` 等特殊字符。

+   如果在 fx 模式下直接写 `{ "fields": { "原创正文": $json.content } }`，几乎百分百会报错，提示 `Expected ',' or '}'`。

+   `.toJsonString()` 是 N8N 的“安全转义”函数，能把 `<h1>"标题"</h1>"` 自动转成 `<h1>\"标题\"</h1>"`，保证 JSON 格式绝对正确。

---

## 工作流（五）：AI 绘图与图床处理（拿图片地址和封面 ID）

这个流程虽然较长，但逻辑条理清晰。

![](img/fefbef2123769b65e251b13770c3b88c.png)

首先，从飞书里读取“图片提示词”（上一阶段 AI 生成的）。

接着进入循环：对每条提示词，调用 AI 作图，下载图片，上传到微信临时素材库，获取图片 URL。

循环结束后，把所有正文图片 URL 汇总。

循环结束后，单独取出第一张图，上传到微信永久素材库，获取 media_id（用作封面）。

最后，把“正文图片 URL 列表”和“封面 ID”写回飞书。

### 步骤 1：HTTP 节点 —— 先拿到微信访问凭证

因为后续所有上传操作都依赖它，所以需要先获取一次微信 access_token。

![](img/8c9693c857f969394fd491c621c353c6.png)

在 Start 节点后面，放置一个 **HTTP Request** 节点。

配置如下：

+   **Method**: GET

+   把高亮部分替换为你自己的参数。

```
https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid=微信AppID&amp;secret=微信AppSecret
```

点击运行。输出应为 1 条数据，json 中包含 access_token。

> ⚠️ 注意事项：

> 这一步暂时不要加 Set 节点。Set 节点会覆盖掉 Start 节点的启动数据（手动运行时尤为明显），而下一步的 Set 节点需要从本 HTTP 节点读取 access_token。另外，appid 和 secret 一定要填写正确，否则会报 `40013 invalid appid` 错误。

### 步骤 2：Set 节点 —— 建立配置中心

这一步用于配置项目所需的全部 Key 和 ID，并把刚才获取的 access_token 保存下来。

![](img/826d0eada46388533d9090799429a6b0.png)

HTTP Request（获取 Token）节点之后，再放一个 Set 节点，并将其重命名为 `Edit Fields`，与教程保持一致。

节点参数配置：

+   **Fields to Set**：添加如下 6 个 String 类型字段：

+   **Name**：阿里AIKey，**Value**：[粘贴你的阿里百炼 AccessKey Secret]

+   **Name**：飞书表格Token，**Value**：[粘贴你的表格 Token]

+   **Name**：飞书表格ID，**Value**：[粘贴你的表格 ID]

+   **Name**：选中文章ID，**Value**：[粘贴你一直使用的那个 rec... ID]

+   **Name**：微信accessToken（表达式 fx 模式），**Value**：`{{ $json.access_token }}`（从上一步 HTTP Request 节点获取）

运行一次。

### 步骤 3：Feishu Lite 节点 —— 读取绘图提示词

根据“选中文章ID”，读取工作流（四）之前写入的【图片提示词】字段。

![](img/0cfaee24270995caeaa168a9ea114800.png)

参数配置如下：

+   **Operation**：**查询记录——通过记录 ID**

+   **多维表格 Token**：fx 表达式 {{ $json['飞书表格Token'] }}

+   **多维表格 ID**：fx 表达式 {{ $json['飞书表格ID'] }}

+   **记录 ID (Record ID)**：fx 表达式 {{ $json['选中文章ID'] }}

执行运行。输出应为 1 条数据。

### 步骤 4：Code 节点 —— 把提示词拆成独立项

把飞书里那段长字符串 `"词1|词2|词3"` 拆分成多个独立的 Items，为循环做准备。

![](img/c1911f6dfca8fb87b3396bd55fb28cc8.png)

Feishu Lite 节点后面，再加一个 **Code** 节点。

配置节点参数：

+   **Language**: JavaScript

+   **Code**：粘贴下方代码：

1.  JavaScript

```
const text = $input.first().json.data.records[0].fields[&quot;图片提示词&quot;][0].text

const parts = text.split(&quot;|&quot;);  // 按 | 分割

const result = parts.map(p =&gt; ({ prom: p.trim() }));

return result.map(r =&gt; ({ json: r }));

```

运行后，输出应显示多个 Items（例如 3 条）。

### 步骤 5：Loop Over Items 节点 —— 开启逐条作图循环

针对上一步输出的每一个提示词，依次执行“AI 作图 → 下载 → 上传”。

![](img/ede6355771ce78120a10398f61bf5762.png)

Code 节点后面，放一个 **Loop Over Items** 节点。

# n8n 实战：AI 绘图自动同步至微信素材全流程

前置设置：无需任何额外配置，直接关闭设置窗口即可。

---

（环节 6 至 9 均置于循环结构内部）

### 步骤 6：对接通义万相生成图片（循环环节）

环节定位：对接阿里云通义万相，依据 prom 提示词合成图片。

![](img/b329537c470b3bc66c202784f23a44c8.png)

![](img/69a4b7c3703fe43daae3b02ab1691db0.png)

紧跟在 Loop Over Items 节点后的加号位置，放置一个 **HTTP Request** 节点。

参数设置如下：

- **请求方法**：POST
- **接口地址**：https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation
- **请求头**：  
  Authorization（表达式）**Bearer {{ $('Edit Fields').item.json['阿里AIKey'] }}**
- **请求体**（JSON，切换至 **fx** 表达式模式）：  
  JavaScript  

```
{
  &quot;model&quot;: &quot;qwen-image-plus&quot;,
  &quot;input&quot;: {
    &quot;messages&quot;: [
      {
        &quot;role&quot;: &quot;user&quot;,
        &quot;content&quot;: [
          {
            &quot;text&quot;: &quot;{{ $json.prom }}&quot;
          }
        ]
      }
    ]
  },
  &quot;parameters&quot;: {
    &quot;negative_prompt&quot;: &quot;&quot;,
    &quot;prompt_extend&quot;: false,
    &quot;watermark&quot;: false,
    &quot;size&quot;: &quot;1664*928&quot;   
  }
}
```

运行节点。OUTPUT 中 `json.output.results[0].url` 即为临时图片下载链接。

![](img/a183a162dc103d4f5d51f46fcc2b7aab.png)

### 步骤 7：下载 AI 生成的图片（循环环节）

环节定位：抓取上一步 AI 绘图产出的临时图片文件。

![](img/3f518dddc91f5eee446572a428ae4b7a.png)

在 HTTP（AI 绘图）节点之后插入 **HTTP Request** 节点。

参数设置如下：

- **请求方法**：GET
- **接口地址**（表达式）**{{ $json.output.choices[0].message.content[0].image }}**
- **选项** → **添加选项** → **响应**（响应）：  
  **响应格式**：改为 **File**（文件）。  
  输出至字段：保持默认值 data 不变。

运行节点。OUTPUT 应显示 [Data]。

### 步骤 8：上传至微信临时素材（循环环节）

环节定位：把图片传到微信 uploadimg 接口，拿到正文可用的 http://mmbiz... 链接。

![](img/4dd39c8265a92e3cc54d83dc7c59127f.png)

在 HTTP（下载图片）节点之后插入 **HTTP Request** 节点。

参数设置如下：

- **请求方法**：POST
- **接口地址**（表达式）

```
https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token={{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;微信accessToken&#x27;] }}
```

- **请求体**：  
  正文类型：Form-Data（multipart/form-data）  
  参数类型：n8n Binary File  
  字段名：media  
  输入数据字段名：data（与步骤 7 对应）

运行节点。OUTPUT 的 json 中会出现一个新的 url 字段。

### 步骤 9：拼接图片地址与提示词（循环环节）

环节定位：把“图片地址”和“提示词”粘合成一个字符串（如 http://...url(提示词)），为后续的 AI 排版工作流准备数据。

![](img/fa07f6884a35229c8cc97330aee21197.png)

在 HTTP（上传临时素材）节点之后插入 **Code** 节点。（关键：该节点需重命名为 **Code_Image_Result**）

参数设置如下：

- **编程语言**：JavaScript  
- **代码**：粘贴以下（您优化的）代码：  
  JavaScript  

```
const inputItems = $input.all();
const outputItems = [];

for (const item of inputItems) {
  try {
    const rawData = item.json;
    
    // 1. 检查并解析data字段（处理JSON字符串转义）
    if (!rawData.data) throw new Error(&#x27;输入缺少data字段&#x27;);
    const parsedData = JSON.parse(rawData.data);
    if (!parsedData.url) throw new Error(&#x27;data中未找到url字段&#x27;);
    const imageUrl = parsedData.url; // 解析后自动去除转义的正常链接

    // 2. 获取Loop节点的prom值（带存在性校验）
    const loopFirstItem = $(&#x27;Loop Over Items&#x27;).first();
    if (!loopFirstItem) throw new Error(&#x27;Loop Over Items节点无输出&#x27;);
    const promValue = loopFirstItem.json.prom;
    if (promValue === undefined) throw new Error(&#x27;Loop节点第一个条目缺少prom字段&#x27;);
    const formattedProm = `(${promValue})`; // 提示词用括号包裹

    // 3. 组合最终结果（链接在前，提示词在后）
    const combinedResult = `${imageUrl}${formattedProm}`;

    // 4. 仅保留combinedResult字段
    outputItems.push({
      json: { combinedResult }
    });
  } catch (error) {
    outputItems.push({
      json: { error: error.message || &#x27;数据处理失败&#x27; }
    });
  }
}

return outputItems;
```

运行节点。OUTPUT 应为 1 Item，`json.combinedResult` 中为 http://...url(提示词)。

---

（循环部分结束。接下来的步骤在 Loop Over Items 的 done 分支上）

### 步骤 10：汇总全部循环数据（Done 分支）

环节定位：这是循环结束后的“主开关”。它会收集循环中产生的所有 combinedResult，用特殊符号（比如 |）把它们连成一个长字符串，并把需要的 Token 和 ID 统一打包，传给下一步。

![](img/c11ed1abe5899ffbf747bef117121a14.png)

在 Loop Over Items 节点之后，点击加号，新增一个 **Code** 节点。（请将其重命名为 **Code_Packager**）

关键连线：从 Loop Over Items 节点的底部 **done** 输出端，连线到 Code_Packager 节点。

参数设置如下：

- **编程语言**：JavaScript  
- **代码**：粘贴以下（您优化的）代码：  
  JavaScript  

```
// 1. 抓取【循环内部】最后一个 Code 节点
//    （也就是您刚才那个输出 combinedResult 的节点）
//    我们假设它的名字是 &quot;Code1&quot; (如果不是，请修改)
const allImageItems = $(&#x27;Loop Over Items&#x27;).all();

// 2. 提取所有 &quot;combinedResult&quot; 字符串
const allResults = allImageItems.map(item =&gt; {
  // 检查错误
  if (item.json.error) {
    return `[错误: ${item.json.error}]`;
  }
  return item.json.combinedResult;
});

// 3. 用一个特殊的符号（比如 | ）把它们连接成一个长字符串
const finalString = allResults.join(&#x27;|&#x27;);

// 4. 返回这个最终的字符串
return [
  {
    json: {
      all_images_string: finalString,
      tableToken:$(&#x27;Edit Fields&#x27;).first().json[&#x27;飞书表格Token&#x27;],
  tableID:$(&#x27;Edit Fields&#x27;).first().json[&#x27;飞书表格ID&#x27;],
  selected:$(&#x27;Edit Fields&#x27;).first().json[&#x27;选中文章ID&#x27;],
  accessToken:$(&#x27;Edit Fields&#x27;).first().json[&#x27;微信accessToken&#x27;]
    }
  }
];
```

运行节点。OUTPUT 应为 1 Item，包含全部数据。

> 🔍 关键提示  
> n8n 的 Code 节点代码常直接引用前置节点输出。若被引用节点与引用节点距离较远，n8n 可能会丢失引用关系甚至导致保存失败。为提高成功率，建议尽量将被引用节点的值先传递到引用节点的紧邻前置节点。

### 步骤 11：提取封面图片链接

环节定位：从已“打包”的图片字符串中，截取第一张图片的 URL，用作封面。

![](img/50a784dc497c4424654f4cd794331f32.png)

在 Code_Packager 节点之后添加 **Code** 节点。

参数设置如下：

- **代码**：粘贴以下代码：  
  JavaScript  

```
// 输入是一个对象，里面有 urls: &quot;url1|url2|url3...&quot;
const urls =$input.first().json.all_images_string;

// 拆分字符串
const arr = urls.split(&quot;|&quot;);

// 返回第一个链接
return [{ firstUrl: arr[0] }];
```

运行节点。OUTPUT 会在原有数据基础上，新增 cover_image_url 字段。

### 步骤 12：下载封面图片

环节定位：下载这张封面图（操作与步骤 7 类似）。

![](img/e7a875f501b5f9a2ad18c5068fd7feb0.png)

在 Code（提取封面URL）之后添加 **HTTP Request** 节点。

参数设置如下：

- **请求方法**：GET
- **接口地址**（表达式）{{ $json.firstUrl }}
- **选项** → **响应**：  
  **响应格式**：改为 **File**（文件）。  
  输出至字段：data。

运行节点。OUTPUT 应显示 [Data]。

### 步骤 13：修正图片文件名（避坑指南）

环节定位：微信永久素材接口要求文件名带后缀，而下载的 data 可能缺少后缀。

![](img/ac9fdb816dbad3704e5b3279fbccffd3.png)

在 HTTP（下载封面）之后添加 **Code** 节点。

参数设置如下：

- **代码**：粘贴以下代码：  
  JavaScript  

```
// 改掉 binary 文件的 fileName
for (const item of items) {
  if (item.binary &amp;&amp; item.binary.data) {
    item.binary.data.fileName = &quot;cover.png&quot;; // 改成你想要的名字
  }
}
return items;
```

运行节点。

### 步骤 14：上传至微信永久素材（获取封面 ID）

环节定位：将封面图上传到微信 add_material 接口，获取封面 media_id。

![](img/e1b7e8cf89f80a401c17950f12f4e2fb.png)

在 Code（改图片名）之后添加 **HTTP Request** 节点。

参数设置如下：

- **请求方法**：POST
- **接口地址**（表达式）

```
https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={{ $(&#x27;Code in JavaScript2&#x27;).item.json.accessToken }}&amp;type=image
```

- **请求体**：（与步骤 8 配置一致）  
  正文类型：Form-Data（multipart/form-data）  
  参数类型：n8n Binary File  
  字段名：media  
  输入数据字段名：data

运行节点。OUTPUT 的 json.data 是一个字符串，其中包含 media_id。

### 步骤 15：最终数据打包

环节定位：解析上一步返回的 JSON 字符串，将 media_id 和 all_images_string 等关键数据统一打包。

在 HTTP（上传封面）之后添加 **Code** 节点。

![](img/e024c1c25645d65f8d3e90dbd1570ad9.png)

参数设置如下：

- **代码**：粘贴以下（我们调试好的）代码：  
  JavaScript

```
// 1. 从上一步 (HTTP Request5) 获取封面图的 JSON 字符串
const responseString = $input.first().json.data;

// 2. 解析这个字符串
const responseData = JSON.parse(responseString);

// 3. 提取真正的 media_id
const media_id = responseData.media_id;

// 4. 从“打包”节点 (Code in JavaScript2) 获取所有其他数据
//    (请确保您的“打包”节点名称是 &#x27;Code in JavaScript2&#x27;)
const otherData = $(&#x27;Code in JavaScript2&#x27;).item.json;

// 5. 组合成一个最终的完整对象
const finalOutput = {
  media_id: media_id, // 这现在是真正的 media_id,不再是字符串
  all_images_string: otherData.all_images_string, // &quot;url1(prompt1)|url2(prompt2)&quot;
  tableToken: otherData.tableToken,
  tableID: otherData.tableID,
  selectedID: otherData.selected // 您在代码中用的变量名是 selected
};

// 6. 返回这个对象
return [ { json: finalOutput } ];
```

执行本步骤。输出结果应为单条记录，内含全部最终 ID 与关联数据。

### 步骤 16：Feishu Lite 节点 - 回传最终记录

**本环节核心：** 将“封面 ID”与“正文图片路径”一并写回飞书表格。

![](img/717f47cd48c72ddf985091bd449e3473.png)

确保“Code（最终数据整合）”节点已执行完毕，然后紧随其后添加一个 **Feishu Lite** 节点。

具体设置如下：

- 操作类型：选择“更新记录”（Record: Update）
- 多维表格 Token：fx 表达式 {{ $json.tableToken }}
- 多维表格 ID：fx 表达式 {{ $json.tableID }}
- 记录 ID (Record ID)：fx 表达式 {{ $json.selectedID }}
- 请求体 JSON (Body)：切换至 fx（表达式）模式，把下面代码粘贴进去：

JavaScript

```
{&quot;fields&quot;:{
&quot;封面ID&quot;:&quot;{{ $json.media_id }}&quot;,
&quot;图片&quot;:&quot;{{ $json.all_images_string }}&quot;
}}
```

点击“运行”按钮执行。

---

恭喜！最难啃的那块骨头——工作流（五）已经全部攻克！

请打开飞书表格，查看你选中的那一行，确认“封面 ID”和“正文图片路径”这两列是否已填满。没问题的话，就只剩最后一步：发布。

![](img/37e7df1d5b5feeb95d6966bb338b3461.png)

好了，来收官了，也是最爽的一步！

---

## 工作流（六）：AI 辅助排版，内容入驻公众号草稿

**本章目标：** 这是收尾环节。系统会读取 AI 产出的网页代码、图片清单以及封面 ID，交由 AI 完成最终版面美化（将图片嵌入正文），随后自动将草稿写入微信公众号后台。

![](img/e27c40e9eba50be6d4aee4601e6d02ae.png)

### 步骤 1：Set 节点 - 全局配置汇总

**本环节用途：** 集中保存本流程所需全部“密钥”。

![](img/cb4c3068a97fd7cc7447d6a06f234b45.png)

配置项如下：

- 字段设置：新增 6 个 String 类型字段：

- 名称：阿里AIKey，内容：[粘贴你的阿里百炼 AccessKey 密钥]
- 名称：飞书表格Token，内容：[粘贴你的飞书表格 Token]
- 名称：飞书表格ID，内容：[粘贴你的飞书表格 ID]
- 名称：选中文章ID，内容：[粘贴你一直用的那个 rec... ID]
- 名称：微信AppID，内容：[粘贴你的微信 AppID]
- 名称：微信AppSecret，内容：[粘贴你的微信 AppSecret]

运行一次该节点。

![](img/12baf59485118386282ebe703a120a78.png)

### 步骤 2：Feishu Lite 节点 - 提取全部素材

**本环节用途：** 一次性把前期各流程保存在飞书里的全部成果（HTML 原始正文、图片资源、封面 ID、原始标题等）全部读出。

参数设置：

- 凭证：选“我的飞书机器人”
- 操作：查询记录——通过记录 ID
- 多维表格 Token：fx 表达式 {{ $json['飞书表格Token'] }}
- 多维表格 ID：fx 表达式 {{ $json['飞书表格ID'] }}
- 记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

点运行。预期 OUTPUT 出现 1 条 Item，JSON 里就是之前调试看到的那个复杂“事实”结构。

![](img/0aa00ecb9ff34958f7035ecf0e493dbf.png)

### 步骤 3：Code 节点 - 整理图片字段

**本环节用途：** 把飞书中多行文本交织的数组，转化为一个整洁的、以“|”分隔的字符串，同时保持其他 fields 数据原样向下传递。

在 Feishu Lite（步骤 2）节点后面，点 + 号，加一个 **Code** 节点。

节点设置：

- 语言：JavaScript
- 代码：粘贴下面这段：

JavaScript

```
// 中间处理图片的Code节点代码（需替换你之前的图片处理代码）
const inputItems = $input.all();
const outputItems = [];

for (const item of inputItems) {
  try {
    // 1. 获取飞书原始数据
    const rawData = item.json;
    const records = rawData?.data?.records || [];

    // 2. 遍历飞书记录（通常只有1条）
    for (const record of records) {
      const fields = record?.fields || {}; // 保留飞书原始fields
      const images = fields?.图片 || [];   // 获取图片数组
      let imageStr = &#x27;&#x27;;

      // 3. 拼接图片链接+提示词（保持你原来的逻辑）
      for (let i = 0; i &lt; images.length; i += 2) {
        const urlItem = images[i];    // 第1个元素（type: url）
        const textItem = images[i+1]; // 第2个元素（type: text）
        
        if (urlItem?.type === &#x27;url&#x27; &amp;&amp; urlItem.link &amp;&amp; textItem?.type === &#x27;text&#x27; &amp;&amp; textItem.text) {
          imageStr += `${urlItem.link}(${textItem.text})|`;
        }
      }

      // 4. 去除末尾多余的「|」
      imageStr = imageStr.replace(/\|$/, &#x27;&#x27;);

      // 5. 输出：保留原始fields + 处理后的图片字符串
      outputItems.push({
        json: {
          fields: fields,         // 传递飞书原始fields
          imageString: imageStr   // 处理后的图片字符串
        }
      });
    }
  } catch (error) {
    outputItems.push({
      json: { error: error.message || &quot;图片处理失败&quot; }
    });
  }
}

return outputItems;
```

点运行。OUTPUT 应该是 1 条 Item，JSON 里既有 fields 对象，也有 imageString 字符串。

![](img/6cd6a0384a705f7af44dd6d68d0f8807.png)

### 步骤 4：Code 节点 - 提取并解析数据（供 AI 使用）

**本环节用途：** 衔接上一步 Code 节点，从 fields 与 imageString 中抽出 AI 排版所需全部素材。

在 Code 节点后面，点 + 号，加一个 **Code** 节点。

节点设置：

- 语言：JavaScript
- 代码：粘贴下面这段：

JavaScript

```
// 原Code节点的修正代码（替换你之前的代码）
// 1. 帮助函数：安全提取飞书文本（不变）
function safeGetText(field) {
  if (typeof field === &#x27;string&#x27;) return field;
  if (Array.isArray(field) &amp;&amp; field[0]?.text) return field[0].text;
  return &quot;&quot;;
}

// 2. 获取中间节点传递的输入数据
const inputData = $input.first().json;

// 3. 检查关键数据是否存在
const fields = inputData?.fields;
const imageListString = inputData?.imageString || &quot;&quot;;

if (!fields) throw new Error(&quot;无法从中间节点获取飞书fields数据&quot;);

// 4. 提取飞书核心内容（和你原来的逻辑一致）
const articleHtml = safeGetText(fields[&quot;html原创正文&quot;]);
const articleTitle = safeGetText(fields[&quot;原创标题&quot;]);
const coverMediaId = safeGetText(fields[&quot;封面ID&quot;]);

// 5. 解析图片字符串（和你原来的逻辑一致）
const imageArray = imageListString.split(&quot;|&quot;)
  .map(p =&gt; {
    const match = p.match(/(http[^\s]+)\((.*?)\)/);
    return match ? { url: match[1], prompt: match[2] } : null;
  })
  .filter(Boolean); // 过滤无效项

// 6. 转换为AI能识别的JSON字符串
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

点运行。OUTPUT 应该是 1 条 Item，JSON 里包含 articleHtml、articleTitle、coverMediaId 和 imageListForAI。

1. 🔍 小贴士

不清楚是飞书节点变了，还是 n8n 返回时自动处理，导致原本输入的是一个字符串，但因为格式够规整，系统自动把一个长字符串拆成了“链接是链接、文字是文字”。

### 步骤 5：HTTP 节点 - 调用 AI 完成最终版面

**本环节用途：** 把文章 HTML 和图片列表（JSON 字符串）发给 AI，让 AI 把图片嵌入文章。

在 Code 节点后面加一个 **HTTP Request** 节点。

![](img/6f1555c60fb483c0e74482401ebbe837.png)

![](img/fb07532092d7d91ff7ed72ba6c7f69b8.png)

节点设置：

- Method：POST
- URL：https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions
- Headers：
  - Authorization：（表达式）Bearer {{ $('Edit Fields').item.json['阿里AIKey'] }}
- Body（JSON，fx（表达式）模式）：
  - 把下面代码粘贴进去：

JavaScript

```
{
  &quot;model&quot;: &quot;qwen-plus&quot;,
  &quot;messages&quot;: [
    {
      &quot;role&quot;: &quot;system&quot;,
      &quot;content&quot;: &quot;请将我提供的文章与图片数组结合，理解文章语义后在最合适的段落后插入对应的图片标签，每张图片用&lt;p&gt;&lt;img src= alt=PROM referrerpolicy=no-referrer style=max-width:100%;height:auto;border-radius:6px;display:block;margin:12px auto;/&gt;&lt;/p&gt;格式嵌入，输出最终微信公众号可直接发布的完整html文档，排版精美，整体阅读体验清爽舒适；结构上要有清晰的主标题、副标题和层级小标题；段落分明，不要太密集，段落之间适当留白；重点信息需用加粗或不同颜色字体突出，适度点缀不同颜色但不要过度；适当使用表情符号、分割线或引用块增加层次感；字号层级合理（标题明显大于正文），正文保持易读性；段落控制在3-5行，避免大段文字；重要观点可用列表或编号形式呈现；图片居中展示，带简短说明；整体风格大方、亲和、专业，既有视觉美感，又利于快速浏览。对于代码等特殊文本必须用相应的标签展示，不得直接输出，代码用适配代码的标签，确保在微信公众号环境下能正常渲染和展示。每句之前留缝隙，每段之间也要有缝隙。不要解释说明，只返回处理后的html字符串&quot;
    },
    {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: {{ $(&#x27;Bitable:table:record:get bitable&#x27;).item.json.data.records[0].fields[&quot;原创正文&quot;][0].text.toJsonString() }}
    },
{
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: {{ $json.imageListForAI.toJsonString() }}
    }
  ]
} 
```

点运行。**本步骤耗时较长**。

预期输出：OUTPUT 中 json.choices[0].message.content 为 AI 返回的包含最终 HTML 的 JSON 字符串。

![](img/7a6cc3e1f76a91124faa51493f0bae59.png)

> ⚠️ 踩坑提示：

# 公众号 AI 全自动发布：N8N 报错急救与 Coze 实操指南

若出现 `Unexpected token '<', "<!DOCTYPE "... is not valid JSON` 报错，大概率是第 3 步的 Code 节点里把 Prompt 拼得太长，触碰了 AI 模型的输入上限。处理方式：打开步骤 3 的 Code 节点，把 `content` 和 `materials` 这两个字符串截短，只保留前 3000 个字符左右。

### 步骤 5：HTTP 请求节点 - 获取微信 Access Token

这里要完成什么：微信的 access_token 只有两小时时效，所以在把草稿发出去之前，必须重新请求一个最新的 token。

![](img/09f7c2f3b43409ffb394d33c4e41a110.png)

操作流程：
在 **HTTP Request** 节点**后面**，点击加号，新增一个 **HTTP Request** 节点。

配置如下：

+ **Method**: GET

+ **URL**: (fx 表达式模式)

```
https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid={{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;微信AppID&#x27;] }}&amp;secret={{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;微信AppSecret&#x27;] }}
```

点击运行，输出里应该只有一条记录，JSON 内部包含新获取的 access_token。

### 步骤 6：HTTP 请求节点 - 把文章推送到公众号草稿箱

最后一步！把所有素材组装好，推送到公众号草稿。

![](img/47370f6325e7f269a2c638ab7936a252.png)

在 HTTP_Get_Token 节点**后面**，点击加号，新增 **HTTP Request** 节点。

参数设置：

+ **Method**: POST

+ **URL**: (表达式)

```
https://api.weixin.qq.com/cgi-bin/draft/add?access_token={{ $json.access_token }}
```

+ **Body**：

+ Body Content Type: JSON

+ **Specify Body**: Using JSON

+ **JSON**：务必改为 **Fixed** 模式。

+ **粘贴**以下代码：

+ JSON

```
{
  &quot;articles&quot;: [
    {
      &quot;title&quot;: &quot;{{ $(&#x27;Bitable:table:record:get bitable&#x27;).item.json.data.records[0].fields[&#x27;原创标题&#x27;][0].text }}&quot;,
      &quot;thumb_media_id&quot;: &quot;{{ $(&#x27;Bitable:table:record:get bitable&#x27;).item.json.data.records[0].fields[&#x27;封面ID&#x27;][0].text}}&quot;,
      &quot;content&quot;: {{ $(&#x27;HTTP Request&#x27;).item.json.choices[0].message.content.toJsonString() }}
    }
  ]
}

```

1. 🔍 核心知识点（之前踩过的最大坑）

+ 为什么 **content** 这一行写得这么复杂？

1. `$('HTTP_AI_Layout')...content`：AI 返回的是 JSON 格式的字符串（"{...}"）。

1. `JSON.parse(...)`：先把它转成一个 JavaScript 对象（{...}）。

1. `.article_html`：从对象里提取出真正的 HTML 片段（<h1>...）。

1. **`.toJsonString()`**：这是绝招！用它把 HTML 内容做安全转义（把双引号转成 `\"`），彻底杜绝 invalid JSON 报错！

---

跑通以后，马上登录微信公众平台，打开【草稿箱】，看看是不是已经有一篇 AI 完成写作、配图、排版、封面的文章在等你了！

![](img/76052c1168db454717004611fee0b917.png)

![](img/b47be242d24d2cafd4caa9660b299278.png)

---

# Coze 实操篇：一站式搭建自动化流

上一期我们用 N8N 玩转了 Docker 与社区节点，感受了它们的灵活性。这一次，切换到官方出品、开箱即用的 Coze，把同样的流程再走一遍。

## 自动化流程 1：选题灵感库（抓取同行爆款文章）

**本节目标：** 搭建一个流程，做到“输入关键词 -> 自动抓取 N 篇公众号文章 -> 自动写入飞书多维表”。

![](img/8c2b4437651b4a00bf109323e9377bf1.png)

🔍 节点设计对比：N8N 与 Coze

> 在 N8N 里，这个目标只需 6 个节点就能达成。换到 Coze 要做到一样的效果，我数了数，一共要用到 9 个节点！

> 原因是什么？

> 这不是程序错误，而是设计理念不同。Coze 要求每一步的数据转换都必须“显式”完成。

+ 比如：N8N 的 HTTP 节点会自动解析 JSON。但 Coze 给回的只是原始数据，你得手动加上 文本处理 和 代码 节点，先解析（Parse），再转换（Transform），最后加载（Load）。

+ 这种 “ETL”（提取-转换-加载）流程虽然繁琐，却让每一步的数据状态都非常清晰，也更容易掌控。

---

### 步骤 1：开始节点 - 设置全局变量

这是整个流程的“流程总闸”。Coze 启动时会要求你手动填入这些值。

![](img/3b4ca25a5a3af383597990ef252fd397.png)

1. 点击【开始】节点。

1. 右侧【变量】区域，点【添加】，新增 3 个变量：

+ **Name:** guanjianchi关键词 (String)

+ **Name:** zhuaqutiaoshu抓取条数 (Number)

+ **Name:** jizhileapi极致了API (String)

### 步骤 2：代码节点 - 算出循环页数

干什么用的：“极致了”API 一次最多只能爬 20 条。这个节点用来算出总共要分多少页（比如 40 除以 20 等于 2 页）。

![](img/83c5934c54a23b9247fc30520a0fe765.png)

1. 在【开始】节点之后，插入一个【代码】节点。

1. **输入变量 (Input)**：

+ input：引用 开始-zhuaqutiaoshu

1. **代码 (Code)**：

+ 选 **Python** 语言。

+ 把下面这段代码粘贴进去：

+ Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数，默认为0
    input_value = args.params.get(&quot;input&quot;, 0)
    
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
        &quot;result&quot;: int(result)
    }
    
    return ret
```

1. **输出变量 (Output)**：Coze 会自动把代码里的 result 识别为输出。

### 步骤 3：循环节点 - 开启循环

作用：根据上一步 result 输出的数量，决定循环跑多少遍。

![](img/7d27115b59d0a1686635b9d14e956b7d.png)

1. 在【代码】节点之后，加入【循环】节点。

1. 循环类型 (Loop Type)：选“指定循环次数”。

1. **输入变量 (Input)**：

+ 循环次数：引用 代码-result

### 步骤 4：代码节点 - 组装循环内变量（在循环里面）

作用：把循环内部接下来要用的所有变量准备好，传给下一步的 HTTP 节点。

![](img/b1d84da74c496cdcdb63647acbce16d0.png)

1. 把【代码】节点拖进【循环】节点的框内。

1. **输入变量 (Input)**：

+ guanjianchi：引用 开始-guanjianchi

+ jizhileapi：引用 开始-jizhileapi

+ index：引用 循环.index（当前是第几轮，从 0, 1, 2 开始）

1. **代码 (Code)**：选 Python。

+ Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取输入变量，使用get方法确保即使参数缺失也不会报错
    guanjianchi = params.get(&quot;guanjianchi&quot;)
    
    # 获取index并转换为整数，默认为0
    try:
        index = int(params.get(&quot;index&quot;, 0))
        # 将index值加1
        index += 1
    except (ValueError, TypeError):
        # 如果转换失败，保持原样或设为0
        index = params.get(&quot;index&quot;)
    
    jizhileapi = params.get(&quot;jizhileapi&quot;)
    
    # 构建输出字典
    ret = {
        &quot;guanjianchi&quot;: guanjianchi,
        &quot;index&quot;: index,
        &quot;jizhileapi&quot;: jizhileapi
    }
    
    return ret
```

1. **输出变量 (Output)**：guanjianchi、jizhileapi、index

### 步骤 5：HTTP 节点 - 调用“极致了”API

作用：在循环内部，真正执行抓取动作。

![](img/c8e011cfd9ffb9e3ee87e18aafc31d34.png)

💡 Coze 专家经验：作用域隔离

Coze 有一个重要机制叫“作用域隔离”。循环节点内部的 HTTP 请求节点，默认不能直接读取循环外面节点的变量。

正确做法：先用【代码】节点或【文本处理】节点，把“循环外”的变量（比如 start.关键词）和“循环内”的变量（比如 loop.index）组装在一起，之后才能引用。

1. 在步骤 4 的【代码】节点之后，添加一个【HTTP】节点。

1. 方法 (Method)：POST

1. 地址 (URL)：https://www.dajiala.com/fbmain/monitor/v3/kw_search

1. 请求体 (JSON)：

1. 点击请求体右侧的 Edit JSON 按钮

```
{
  &quot;kw&quot;: &quot;{{block_output_134199.guanjianchi}}&quot;,
  &quot;sort_type&quot;: 1,
  &quot;mode&quot;: 1,
  &quot;period&quot;: 7,
  &quot;page&quot;: {{block_output_134199.index}},
  &quot;key&quot;: &quot;{{block_output_134199.jizhileapi}}&quot;,
  &quot;any_kw&quot;: &quot;&quot;,
  &quot;ex_kw&quot;: &quot;&quot;,
  &quot;verifycode&quot;: &quot;&quot;,
  &quot;type&quot;: 1
}
```

> 🔍 核心知识：Coze 的“显式”数据转换（踩坑实录）

> N8N 和 Coze 最大的不同就在这里。N8N 的 HTTP 节点会自动解析 JSON。

> 但在 Coze，HTTP 节点返回的 body 是个“原始对象”，看起来像字符串，实际不是。

> 最稳妥的做法是在 HTTP 节点后面插入一个【文本处理】节点做过渡，把 HTTP 输出的“原始对象”转成真正可供代码处理的字符串。

### 步骤 6：代码节点 - 解析并提取数据（踩坑点 2）

作用：把 HTTP 节点输出的 body 内容转成正确格式，并输出所需参数。

![](img/7534adadaaeda8a4c212d6c6842650fe.png)

1. 在【HTTP】节点之后，加一个【代码】节点。

1. **输入变量 (Input)**：

+ input：引用 HTTP 请求·body

1. **代码 (Code)**：选 Python。

+ Python

```
import json
import re

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取input参数，默认为空字符串
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    
    try:
        # 处理可能的双重转义问题
        # 首先移除外部引号
        if input_str.startswith(&#x27;&quot;&#x27;) and input_str.endswith(&#x27;&quot;&#x27;):
            input_str = input_str[1:-1]
        
        # 替换转义的反斜杠
        input_str = input_str.replace(&#x27;\\\\&#x27;, &#x27;\\&#x27;)
        
        # 解析JSON字符串
        input_data = json.loads(input_str)
        
        # 提取数据列表，处理可能的不同键名（data或data_list）
        data_items = input_data.get(&#x27;data&#x27;, input_data.get(&#x27;data_list&#x27;, []))
        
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
                    value = re.sub(r&#x27;\\u([0-9a-fA-F]{4})&#x27;, lambda m: chr(int(m.group(1), 16)), value)
                processed_item[key] = value
            
            processed_items.append(processed_item)
        
        # 构建输出字典
        ret = {
            &quot;total_items&quot;: len(processed_items),
            &quot;items&quot;: processed_items
        }
        
    except json.JSONDecodeError as e:
        ret = {&quot;error&quot;: f&quot;JSON解析错误: {str(e)}&quot;, &quot;position&quot;: e.pos}
    except Exception as e:
        ret = {&quot;error&quot;: f&quot;处理错误: {str(e)}&quot;}
    
    return ret
```

💡 实用小窍门：代码节点输出后需要配置大量输出参数时，完全不用手动一个个敲，只需先运行一次即可。

![](img/be0e6da92c702476e4696c2068855c7a.png)

操作路径是：点击右侧的“代码输出”区域，再点击“同步输出”按钮，系统就会自动把预定义的输出参数全部填充进去。

![](img/ab7465ed4020de63b03e11b93678c249.png)

### 步骤 7：代码节点 · 飞书格式清洗（避坑点 3）

**作用：** 本节点的核心任务是数据清洗：把字符串中的特殊符号（反斜杠、双引号、换行符、回车符、制表符等）统一转义，确保输出完全符合 JSON 规范，以便飞书正常识别。

![](img/424ea4d85ba7e0f91023b6985d32773c.png)

1. 在步骤 7 的代码节点之后，新增一个【代码】节点。

1. **输入变量 (Input)：**

+ input：引用 代码_1.items

1. **代码编辑区 (Code)：** 语言选择 Python，粘贴以下代码：

1. Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    articles = params.get(&quot;input&quot;, [])
    
    # 定义转义函数，处理特殊字符
    def escape_json(s):
        &quot;&quot;&quot;转义字符串中的特殊字符，适配JSON格式&quot;&quot;&quot;
        if not isinstance(s, str):
            return s
        # 按顺序转义特殊字符：反斜杠、双引号、换行符、回车符、制表符
        s = s.replace(&#x27;\\&#x27;, &#x27;\\\\&#x27;)  # 转义反斜杠
        s = s.replace(&#x27;&quot;&#x27;, &#x27;\\&quot;&#x27;)   # 转义双引号
        s = s.replace(&#x27;\n&#x27;, &#x27;\\n&#x27;)  # 转义换行符
        s = s.replace(&#x27;\r&#x27;, &#x27;\\r&#x27;)  # 转义回车符
        s = s.replace(&#x27;\t&#x27;, &#x27;\\t&#x27;)  # 转义制表符
        return s
    
    formatted_data = []
    for article in articles:
        # 处理每篇文章，对字符串字段进行转义，数字字段转为整数
        new_item = {
            &quot;标题&quot;: escape_json(article.get(&quot;title&quot;, &quot;&quot;)),
            &quot;文章链接&quot;: escape_json(article.get(&quot;url&quot;, &quot;&quot;)),
            &quot;正文&quot;: escape_json(article.get(&quot;content&quot;, &quot;&quot;)),
            &quot;发布时间&quot;: escape_json(article.get(&quot;publish_time_str&quot;, &quot;&quot;)),
            &quot;公众号名称&quot;: escape_json(article.get(&quot;wx_name&quot;, &quot;&quot;)),
            &quot;分类&quot;: escape_json(article.get(&quot;classify&quot;, &quot;&quot;)),
            # 数字字段处理：转换为整数，默认为0
            &quot;阅读量&quot;: int(article.get(&quot;read&quot;, 0)) if article.get(&quot;read&quot;) is not None else 0,
            &quot;点赞数&quot;: int(article.get(&quot;praise&quot;, 0)) if article.get(&quot;praise&quot;) is not None else 0,
            &quot;在看数&quot;: int(article.get(&quot;looking&quot;, 0)) if article.get(&quot;looking&quot;) is not None else 0
        }
        formatted_data.append(new_item)
    
    # 构建输出字典
    ret = {
        &quot;formatted_data&quot;: formatted_data
    }
    
    return ret
```

1. **输出变量 (Output)：** 命名为 formatted_data

![](img/c738d396636a59a3afa373f887b415ed.png)

### 步骤 8：代码节点 · 构建飞书 records 格式（避坑点 3）

**作用：** 将已经清洗完毕的数据，重新组装成飞书“批量新增记录”接口所要求的 records 数据结构。

1. 在步骤 7 的代码节点之后，新增一个【代码】节点。

1. **输入变量 (Input)：**

+ input：引用 代码_7.formatted_data

1. **代码编辑区 (Code)：** 语言选择 Python，粘贴以下代码：

1. Python

```
import json  # 导入JSON处理模块

async def main(args: Args) -&gt; Output:
    # 从输入参数中获取公众号文章数据列表
    params = args.params
    input_data = params.get(&quot;input&quot;, [])
    
    # 创建包含所有文章记录的列表
    records = []
    for article in input_data:
        # 创建单篇文章的字段字典
        article_fields = {
            &quot;公众号名称&quot;: article.get(&quot;公众号名称&quot;),
            &quot;分类&quot;: article.get(&quot;分类&quot;),
            &quot;发布时间&quot;: article.get(&quot;发布时间&quot;),
            &quot;再看数&quot;: article.get(&quot;在看数&quot;),
            &quot;文章链接&quot;: article.get(&quot;文章链接&quot;),
            &quot;标题&quot;: article.get(&quot;标题&quot;),
            &quot;正文&quot;: article.get(&quot;正文&quot;),
            &quot;点赞数&quot;: article.get(&quot;点赞数&quot;),
            &quot;阅读量&quot;: article.get(&quot;阅读量&quot;)
        }
        
        # 将文章字段转换为JSON格式字符串（保留中文）
        json_str = json.dumps(article_fields, ensure_ascii=False)
        
        # 添加到记录列表
        records.append({&quot;fields&quot;: json_str})
    
    # 构建符合要求的输出结构
    ret = {
        &quot;records&quot;: records
    }
    
    return ret
```

1. **输出变量 (Output)：** records

![](img/c9872921e602350c32d1a844f88e67c3.png)

### 步骤 9：飞书节点 · 批量写入多条记录

**作用：** 最后一步，把处理好的数据正式写入飞书多维表格。

1. 在步骤 8 的代码节点之后，添加一个【飞书】插件节点。

1. **app_token：** [填写你的飞书表格 url]

1. **records：** 引用 代码_8.records。

**(循环结束)**

### 步骤 10：结束 节点

无需配置。

## 工作流二：AI 选题定位与爆款潜力分析

**本章目标：** 自动拉取工作流一已写入飞书的全部文章，由 Coze 逐条将内容交给 AI 进行分析，评估爆款潜力并画像用户画像，随后将分析结论回写至飞书表格对应行。

![](img/94c96b0f05676072ff84b436cb222a9b.png)

### 步骤 1：开始节点 · 全局配置中心

**作用：** 用于集中存放本工作流运行所需的所有关键凭证与配置项。

![](img/3ef24bd368844cc2fc9afe36b7db43ce.png)

1. 点击【开始】节点。

1. 在右侧【变量】面板中，新增如下 2 个字段：

+ **名称：** feishu_url（String），填写飞书表格链接
+ **名称：** aliyunkey（String），填写阿里云 API Key

![](img/79676490800f1270c095c6d073c292fb.png)

### 步骤 2：飞书节点 · 读取全部记录

**作用：** 一次性将飞书表格中之前存储的全部文章（共 40 条）读取出来。

1. 在开始节点之后，插入一个【飞书】插件节点。

1. **app_token：** 引用 start.feishuurl。

🔍 Coze 与 N8N 的关键差异

> 在 N8N 中，你需要手动从 URL 中截取 Token 和 ID。

> 而 Coze 的飞书插件做了优化，允许你直接在 app_token 字段中粘贴完整的飞书表格 URL（也就是前面提到的 feishu_url），平台会自动帮你解析出 Token。

### 步骤 3：循环节点 · 开启逐条处理

**作用：** 由于需要对 40 篇文章分别进行 AI 分析并更新数据，因此必须引入循环节点。

![](img/6e78510e98ab17cbb2b12561dc177c34.png)

1. 在飞书节点之后，添加一个【循环】节点。

1. 循环类型（Loop Type）：选 For（数组循环模式）。

1. 循环数组（Array）：input，引用上一步的 search_record.items

### 步骤 4：HTTP 节点 · 调用 AI 进行文章分析（置于循环内）

**作用：** 将当前循环中的单篇文章“投喂”给 AI，由其完成分析工作。

![](img/9f80fa14b1674c437c7b07ef28fe3016.png)

1. 在循环节点内部，添加一个【HTTP】节点。

1. **请求方法：** POST

1. **请求地址：** https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

1. **请求头（Headers）：**

+ Authorization：引用 start.aliyunkey

> ❓ 常见疑问：不是说循环体外部的数值需要用代码节点或文本处理节点暂存吗？为什么这里不需要？

> ✅ 解答：只有请求体（Body）才需要通过代码节点进行传输处理；而请求头等其他字段，可以直接正常引用，无需额外存储。

1. **请求体（Body）：** JSON 格式

1. JSON

```
{
  &quot;model&quot;: &quot;qwen-plus&quot;,
  &quot;messages&quot;: [
    {
      &quot;role&quot;: &quot;system&quot;,
      &quot;content&quot;: &quot;You are a helpful assistant. When given a JSON array of article items, parse the array and evaluate each item for viral potential. Follow the user&#x27;s output schema exactly and do not produce any extra commentary—only return valid JSON.&quot;
    },
    {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: &quot;你现在的任务是：给定一组数据包含 ID、标题、正文、发布时间、分类、点赞数等信息，分析爆款潜力、用户画像、文章目标、关键词。你的输出要求：为每条文章打一个 爆款评分（0–100，越高越容易成为爆款）。给出一句话的 爆款理由。 给出用户画像和文章目标。提取文章的核心关键词。输出格式：必须是一个 JSON ，字段为：{ 爆款指数: 0~100数字 , 爆款理由:&#x27;XXXXX&#x27;, 用户画像:&#x27;XXXX&#x27;,文章目标:&#x27;XXXX&#x27;,关键词:&#x27;XX XX XX&#x27; } 约束条件：只输出纯 JSON，不要解释文字。缺失信息时用合理缺省值（比如分数为 0，理由留空）。文章如下：&quot;
    },
    {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: &quot;{{block_output_191257.input.fields}}&quot;
    }
  ]
}
```

因为循环里已有对应值，请求体可以直接引用，无需额外处理。

### 步骤 5：把 AI 回复还原为纯文本（循环内）

本环节要处理的是 HTTP 接口返回的 AI 文案——也就是你视频里提到的那个“大痛点”，目标是把它强制转化为标准的纯文本格式。

![](img/ed39722b5e23e6aa3ac747ce63c65f1a.png)

1. 在 HTTP 接口（步骤 4）完成后，加入一个【文字整理】模块。

1. 传入参数：

- 变量A：绑定 http.body

1. 模板内容（字符拼接）：

- 填写 {{变量A}}

1. 输出端：final_text（一段已经“洗净”的标准文本）

![](img/3476405c88fbc19920e17b654a882dcd.png)

### 步骤 6：解析 AI 返回内容（循环内）

把刚才整理好的文本进行 JSON 结构化解析，抽出 AI 分析的关键结论。

1. 在【文字整理】模块之后，再插入一个【脚本执行】模块。

1. 传入变量：

- 源文本：绑定 text_processing_1.output

1. 脚本区域：Python 代码

```
import json

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    try:
        # 获取input字段的值
        input_str = params.get(&#x27;input&#x27;, &#x27;{}&#x27;)
        
        # 尝试解析最外层JSON
        try:
            input_data = json.loads(input_str)
        except json.JSONDecodeError as e:
            return {
                &#x27;error&#x27;: f&#x27;外层JSON解析失败: {str(e)}&#x27;,
                &#x27;raw_input&#x27;: input_str[:100] + &#x27;...&#x27;  # 显示部分原始输入用于调试
            }
        
        # 提取choices中的第一个message的content
        if &#x27;choices&#x27; in input_data and isinstance(input_data[&#x27;choices&#x27;], list) and len(input_data[&#x27;choices&#x27;]) &gt; 0:
            message = input_data[&#x27;choices&#x27;][0].get(&#x27;message&#x27;, {})
            content_str = message.get(&#x27;content&#x27;, &#x27;{}&#x27;)
            
            # 尝试解析content字段中的JSON
            try:
                content_data = json.loads(content_str)
            except json.JSONDecodeError as e:
                return {
                    &#x27;error&#x27;: f&#x27;content字段JSON解析失败: {str(e)}&#x27;,
                    &#x27;raw_content&#x27;: content_str[:100] + &#x27;...&#x27;  # 显示部分原始content用于调试
                }
            
            # 提取所需字段
            extracted_data = {
                &#x27;爆款指数&#x27;: content_data.get(&#x27;爆款指数&#x27;, &#x27;&#x27;),
                &#x27;爆款理由&#x27;: content_data.get(&#x27;爆款理由&#x27;, &#x27;&#x27;),
                &#x27;用户画像&#x27;: content_data.get(&#x27;用户画像&#x27;, &#x27;&#x27;),
                &#x27;文章目标&#x27;: content_data.get(&#x27;文章目标&#x27;, &#x27;&#x27;),
                &#x27;关键词&#x27;: content_data.get(&#x27;关键词&#x27;, &#x27;&#x27;)
            }
            
            return {&#x27;extracted_data&#x27;: extracted_data}
        else:
            return {
                &#x27;error&#x27;: &#x27;未找到有效的choices数据&#x27;,
                &#x27;extracted_data&#x27;: {
                    &#x27;爆款指数&#x27;: &#x27;&#x27;,
                    &#x27;爆款理由&#x27;: &#x27;&#x27;,
                    &#x27;用户画像&#x27;: &#x27;&#x27;,
                    &#x27;文章目标&#x27;: &#x27;&#x27;,
                    &#x27;关键词&#x27;: &#x27;&#x27;
                }
            }
            
    except Exception as e:
        # 处理其他可能的异常
        return {
            &#x27;error&#x27;: f&#x27;处理数据时出错: {str(e)}&#x27;,
            &#x27;extracted_data&#x27;: {
                &#x27;爆款指数&#x27;: &#x27;&#x27;,
                &#x27;爆款理由&#x27;: &#x27;&#x27;,
                &#x27;用户画像&#x27;: &#x27;&#x27;,
                &#x27;文章目标&#x27;: &#x27;&#x27;,
                &#x27;关键词&#x27;: &#x27;&#x27;
            }
        }
```

1. 产出参数：parsed_result（对象形式的结构化数据，内含“爆款指数”、“用户画像”等关键字段）

![](img/77a6f74ac0b653dcdaec86f33e8013e9.png)

### 步骤 7：把 AI 结论转为飞书更新结构（循环内）

将上一步 AI 产出的分析数据，改造成飞书“更新条目”接口所要求的数据结构。

1. 紧接在【脚本执行】模块（步骤 6）之后，增加另一个【脚本执行】模块。

1. 输入配置：

- ai_result：绑定 code_1.extracted_data
- row_id：绑定 循环.record_id（**这点至关重要**，只有明确目标行号，才能完成更新）

1. 脚本区域：Python 代码

```
import json  # 导入JSON处理模块

async def main(args: Args) -&gt; Output:
    # 从输入参数中获取数据
    params = args.params
    extracted_data = params.get(&quot;extracted_data&quot;, {})
    record_id = params.get(&quot;record_id&quot;, &quot;&quot;)
    
    # 创建包含所有提取数据的字段字典
    fields = {
        &quot;关键词&quot;: extracted_data.get(&quot;关键词&quot;, &quot;&quot;),
        &quot;文章目标&quot;: extracted_data.get(&quot;文章目标&quot;, &quot;&quot;),
        &quot;AI爆款指数&quot;: extracted_data.get(&quot;爆款指数&quot;, 0),  # 保持数字类型
        &quot;AI爆款理由&quot;: extracted_data.get(&quot;爆款理由&quot;, &quot;&quot;),  # 修正字段名称
        &quot;用户画像&quot;: extracted_data.get(&quot;用户画像&quot;, &quot;&quot;)
    }
    
    # 将字段字典转换为JSON格式字符串（保留中文）
    fields_json = json.dumps(fields, ensure_ascii=False)
    
    # 构建记录列表
    records = [{
        &quot;fields&quot;: fields_json,
        &quot;record_id&quot;: record_id
    }]
    
    # 构建符合要求的输出结构
    ret = {
        &quot;records&quot;: records
    }
    
    return ret
```

1. 产出结果：update_payload

![](img/1eaa486a793fa3195db70abe91ac6d4e.png)

### 步骤 8：将结果回写到飞书表格（循环内）

把 AI 的分析结论写回飞书多维表格对应的行位置。

1. 在【脚本执行】模块（步骤 7）之后，接入【多维表格】插件模块。

1. 应用凭证：绑定 start.feishuurl。

1. 更新内容：绑定上一步脚本输出的 update_payload。

**（循环结束）**

### 步骤 9：结束流程

## 工作流（三）：全网素材采集（AI 关键词提取 + 秘塔抓取）

**本章目标：** 从飞书多维表格里读取 AI 已经分析好的【核心关键词】，逐一发送给“秘塔搜索”接口去抓取全网资料，最后把抓到的全部新素材汇总，写回表格对应的行。

![](img/03a1b83eaf99738c03738c7189cb5a01.png)

### 💡 本章重点：Coze 的“绕路”真相（N8N vs Coze）

在 N8N 里，有一个叫 **Feishu Lite** 的模块，自带“通过记录 ID 查询条目”的功能。输入 ID，数据立刻返回，非常干脆。

**可 Coze 里没有这个功能。**

**直言不讳**：“（Coze）官方插件……根本没有这个功能……得多搞很多很多步！”

**要在 Coze 里复现 N8N“单节点”的功能，就得亲手组装一个由 6 个模块构成的“自定义查询组件”**：

1.  接口请求模块：手动去获取飞书访问令牌。

1.  脚本处理模块：提取令牌，并从链接里解析出应用标识和数据表编号。

1.  文字整理模块：手动拼装飞书 API 的 GET 请求地址。

1.  接口请求模块：手动发送 GET 请求，模拟 N8N 的查询操作。

1.  文字整理模块：对上面接口返回的“伪文本”进行“净化”。

1.  脚本处理模块：真正解析出我们需要的数据。

这“6 步”才**抵得上** N8N 的“1 步”。

整个流程虽然繁琐，却完整体现了 Coze“所有细节都要显式定义”的底层逻辑。下面我们正式开始。

---

### 步骤 1：起始节点 — 配置中心

这一步的作用：集中存放本项目全部需要的密钥和标识符。

![](img/71384448abf99dfc9de128b16337e11c.png)

1. 新建一个工作流。

1. 点击【起始】节点，设置 5 个参数：

- APP_ID(String)（多维表应用 ID）

- APP_SECRET（String）（多维表密钥）

- feishu_url（String）（多维表格完整链接）

- record_id（String）（选中的文章行 ID，例如 recxxxxx）

- MITAKEY（String）（秘塔接口密钥）

---

### 模块一：手动搭建“多维表查询”功能（步骤 2 - 7）

### 步骤 2：接口请求模块 — 获取多维表访问令牌

多维表插件不提供“查询”功能，因此得手动调用飞书开放接口，而第一步就是拿到租户访问凭证。

![](img/65bea1c143a28ce012a538425bee827e.png)

1. 在【起始】节点之后，插入一个【网络请求】模块。

1. 请求方式：POST

1. 目标地址：https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal

1. 请求体（JSON）：

JSON

```
{
  &quot;app_id&quot;: &quot;{{block_output_100001.app_id}}&quot;,
  &quot;app_secret&quot;: &quot;{{block_output_100001.app_secret}}&quot;
}
```

### 步骤 3：脚本处理模块 — 提取令牌并解析链接

提取上一步获得的租户访问凭证，并从多维表链接里解析出应用标识和数据表编号。

![](img/9ec9e65a386d6be558046d08bb20e9c6.png)

1. 在【网络请求】模块之后，添加一个【脚本执行】模块。

1. 输入端设置：

- raw_body：绑定 http.body

- sheet_url：绑定 start.feishu_url

1. 脚本区域：Python 代码

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 1. 处理tenant_access_token
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    
    try:
        import json
        import re
        input_data = json.loads(input_str)
        
        # 提取原始token并添加Bearer前缀
        raw_token = input_data.get(&#x27;tenant_access_token&#x27;, &#x27;&#x27;)
        tenant_access_token = f&quot;Bearer {raw_token}&quot; if raw_token else &#x27;&#x27;
        
    except Exception as e:
        tenant_access_token = &#x27;&#x27;
    
    # 2. 处理app_token和table_id
    url = params.get(&#x27;url&#x27;, &#x27;&#x27;)
    
    # 提取app_token (base/后的部分)
    app_token_match = re.search(r&#x27;base/([^?]+)&#x27;, url)
    app_token = app_token_match.group(1) if app_token_match else &#x27;&#x27;
    
    # 提取table_id (table=后的部分)
    table_id_match = re.search(r&#x27;table=([^&amp;]+)&#x27;, url)
    table_id = table_id_match.group(1) if table_id_match else &#x27;&#x27;
    
    # 构建输出字典
    ret = {
        &quot;tenant_access_token&quot;: tenant_access_token,
        &quot;app_token&quot;: app_token,
        &quot;table_id&quot;: table_id
    }
    
    return ret
```

本阶段将产出三个核心字段：access_token、app_token、table_id。

### 步骤 4：用文本处理节点拼装飞书记录查询链接

这一步的核心任务，是手动拼凑出飞书“获取单条记录”接口的完整 API 地址。

![](img/15732989a42911998d9f0745855c61f6.png)

先在【代码】节点之后，接入【文本处理】模块。

输入端配置如下：

- string1：绑定 代码_1.app_token
- string2：绑定 代码_1.table_id
- string3：绑定 start.records_id

模板（字符串拼接）—— 此处是关键：

```
https://open.feishu.cn/open-apis/bitable/v1/apps/{{String1}}/tables/{{String2}}/records/{{String3}}
```

回传字段：output（即完整的 API 请求地址）

### 步骤 5：通过 HTTP 节点发起飞书记录检索

本步骤会执行刚才拼好的 URL，真正向飞书拉取数据。

![](img/593d4c8ffa747db88ab96e6c63195a96.png)

在【文本处理】节点之后，添加【HTTP】模块。

请求方式：GET

请求地址：直接使用 {文本处理·output}

请求头（必填）：

- Authorization: Bearer {{代码_1.tenant_access_token}}

### 步骤 6：用文本处理节点整理飞书回包（常规动作）

这时又拿到了一段“伪字符串”，按照惯例，还需要用【文本处理】把它处理干净。

![](img/65ac660559b7708925619955753b196d.png)

在【HTTP】节点（步骤 5）之后，追加【文本处理】节点。

传入参数：String1，引用 http_1.body

字符串拼接模板：{{String1}}

输出结果：output

### 步骤 7：用代码节点提取“核心关键词”

这个节点要从刚才整理过的文本中，解析出 AI 识别出的【核心关键词】字段，再按空格或逗号切分成数组，为后面的循环环节做准备。

![](img/51b12fed4659e904434be0240d2cc8ea.png)

在【文本处理】节点（步骤 6）之后，加入【代码】模块。

传入参数：input，引用 文本处理_1.output

代码（Python）：

Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    
    try:
        # 查找关键词字段的起始位置
        keyword_start = input_str.find(&#x27;&quot;关键词&quot;:&quot;&#x27;)
        if keyword_start == -1:
            return {&quot;keywords&quot;: []}
            
        # 提取关键词值部分
        value_start = keyword_start + len(&#x27;&quot;关键词&quot;:&quot;&#x27;)
        value_end = input_str.find(&#x27;&quot;&#x27;, value_start)
        keywords_str = input_str[value_start:value_end]
        
        # 用空格分割关键词字符串为数组
        keywords_array = keywords_str.split()
        
        # 构建输出字典
        ret = {
            &quot;keywords&quot;: keywords_array
        }
        
    except Exception as e:
        # 处理可能的异常
        ret = {
            &quot;keywords&quot;: [],
            &quot;error&quot;: f&quot;Error processing data: {str(e)}&quot;
        }
    
    return ret
```

产出字段：keywords（包含全部关键词的数组，例如 ['AI', '自动化']）

---

## 模块二：按关键词循环抓取素材（步骤 8 - 14）

---

### 步骤 8：循环节点—启动关键词遍历

针对上一步输出的每一个关键词，依次执行一次搜索动作。

![](img/5a3629cb352edf3816dacf6927a9fa80.png)

在【代码】节点（步骤 7）之后，插入【循环】节点。

循环类型：For（基于数组的循环）。

循环数组：input，引用 代码.keywords。

---

（循环内部）

### 步骤 9：文本处理模块—梳理循环内部变量（常规操作）

参照“作用域隔离”原则，把循环外部的 秘塔Key 和循环内部的 loop.item（当前关键词）结合起来。

![](img/271c0eabcd71f6ee92da6708058e73b5.png)

在【循环】节点内部，放置【文本处理】节点。

传入参数：

- String1：引用 循环.input

字符串拼接模板：{{String1}}（目的只是让 loop.input 输出一个明确的 output）

产出结果：output（也就是当前关键词）

### 步骤 10：HTTP 节点—调用秘塔搜索（循环内）

使用当前关键词在全网范围内进行搜索。

![](img/df4c5e53525f10254638524e2b9b9128.png)

在【文本处理】节点（步骤 9）之后，添加【HTTP】节点。

请求方式：POST

请求地址：https://metaso.cn/api/v1/search

请求头（依据视频脚本整理）：

- Authorization: start.mitaKey
- Accept: application/json

请求体（JSON）：

JSON

```
{
  &quot;q&quot;: &quot;{{block_output_178674.output}}&quot;,
  &quot;scope&quot;: &quot;webpage&quot;,
  &quot;includeSummary&quot;: true,
  &quot;size&quot;: &quot;1&quot;,
  &quot;includeRawContent&quot;: true,
  &quot;conciseSnippet&quot;: true
}
```

---

### 步骤 11：循环节点—设置输出变量

把循环中每次 HTTP 搜索返回的 body 汇总起来，组成一个列表。

![](img/c18193a88b898d6bc72284d9eaa1591d.png)

点击【循环】节点（步骤 8）。

在右侧的【Output】（输出）区域，点击【添加】。

变量名：body_list

变量值：引用 http_3.body（即秘塔搜索返回的结果）。

### 步骤 12：代码节点—合并所有素材（循环后）

把上一步的 body_list（包含多次搜索结果的列表）合并成一个统一、整洁的长字符串，以便写回飞书。

![](img/cb24ea1bb44b1f27bc042e99dd9e304f.png)

在【循环】节点之后，添加【代码】节点。

传入参数：input，引用 循环.body_list

代码（Python）：

Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_data = params.get(&#x27;input&#x27;, [])
    
    # 存储提取的content内容
    contents = []
    
    # 遍历每个输入的JSON字符串
    for item_str in input_data:
        try:
            # 替换JSON特殊字符为Python兼容格式
            python_str = item_str.replace(&#x27;true&#x27;, &#x27;True&#x27;).replace(&#x27;false&#x27;, &#x27;False&#x27;).replace(&#x27;null&#x27;, &#x27;None&#x27;)
            # 解析JSON字符串
            item = eval(python_str)
            
            # 检查webpages是否存在且有内容
            if &#x27;webpages&#x27; in item and isinstance(item[&#x27;webpages&#x27;], list) and len(item[&#x27;webpages&#x27;]) &gt; 0:
                # 获取第一个webpage的content
                content = item[&#x27;webpages&#x27;][0].get(&#x27;content&#x27;, &#x27;&#x27;)
                contents.append(content)
            else:
                contents.append(&#x27;&#x27;)
        except:
            # 解析失败时添加空字符串
            contents.append(&#x27;&#x27;)
    
    # 用|连接所有content
    result = &#x27;|&#x27;.join(contents)
    
    # 构建输出字典
    ret = {
        &quot;combined_content&quot;: result
    }
    
    return ret
```

产出字段：combined_content

### 步骤 13：代码节点—封装飞书更新数据（循环后）

把已经汇总的“新素材”和“文章 ID”，组装成飞书更新接口需要的数据结构。

在【代码】节点（步骤 12）之后，再添加一个【代码】节点。

传入参数：

- extracted_data：引用 代码_2.combined_content
- record_id：引用 start.选records_id

代码（Python）：

Python

```
import json  # 导入JSON处理模块

async def main(args: Args) -&gt; Output:
    # 从输入参数中获取数据
    params = args.params
    extracted_data = params.get(&quot;extracted_data&quot;, &quot;&quot;)
    record_id = params.get(&quot;record_id&quot;, &quot;&quot;)
    
    # 创建包含所有提取数据的字段字典
    fields = {
        &quot;素材&quot;: extracted_data
    }
    
    # 将字段字典转换为JSON格式字符串（保留中文）
    fields_json = json.dumps(fields, ensure_ascii=False)
    
    # 构建记录列表
    records = [{
        &quot;fields&quot;: fields_json,
        &quot;record_id&quot;: record_id
    }]
    
    # 构建符合要求的输出结构
    ret = {
        &quot;records&quot;: records
    }
    
    return ret
```

产出字段：records

### 步骤 14：飞书节点—将素材写回表格（循环后）

把新素材写回飞书表格。

![](img/3ae99c6848ffad89636e1fff858ab8d7.png)

在【代码】节点（步骤 13）之后，添加【飞书】插件节点。

app_token 字段：绑定 start.feishu_url。

records 字段：绑定 code_8.records。

### 步骤 15：结束

无需任何配置。

---

## 工作流（四）：AI 自动撰文

**本模块目标：** 首先自动读取飞书表格同一行里的全部素材，包括原文、AI 分析和新素材。接着，把这些内容整合成一个“超级 Prompt”交给 AI。AI 会据此生成一篇带 HTML 排版的全新文章、配套标题和图片提示词，最后把结果存回飞书。

### 💡 避坑指南：Coze 的局限性

确实，你没看错。本流程需要把工作流（三）里“手动查询飞书”的 6 步链路（HTTP → 代码 → 文本处理 → HTTP → 文本处理 → 代码）完整重复一遍！

为什么？

在 Coze 里，各个流程是相互隔开的，在第三个流程里拿到的访问凭证，没法直接传给第四个流程用。

这样一来，每次想通过“记录 ID”去飞书拉取数据，都得把查询链路从头再走一遍，相当费时。相比之下，N8N 能把令牌存成全局变量复用，Coze 却做不到。在高频使用的场景里，这就是个明显的硬伤。

---

### 步骤 1：开始节点——配置中心

新建一个流程，点击【开始】节点，添加 5 个字符串类型的参数：

+ 阿里云访问密钥（字符串型）
+ 飞书应用 ID（字符串型，也就是 APP_ID）
+ 飞书应用密钥（字符串型，也就是 APP_SECRET）
+ 飞书表格链接（字符串型，即多维表格的完整地址）
+ 待处理的文章 ID（字符串型，即 record_id，例如 recxxxxx）

---

### 模块一：重演“手动查飞书”全过程（步骤 2 至 6）

**作用：** 再次走一遍“工作流（三）”里的六步查询路径，把“待处理的文章 ID”对应行中的全部字段（正文、AI 分析结果、新增素材等）一次性读取出来。

这个模块与“工作流（三）”中的步骤 2 到 6 没有区别，可以直接套用前一章的方法，具体搭建步骤如下：

1. 步骤 2：网络请求节点——换取租户访问凭证。
1. 步骤 3：脚本节点——解析凭证，提取应用标识与表格标识。
1. 步骤 4：文本处理节点——拼接查询地址。
1. 步骤 5：网络请求节点——向飞书发起记录检索。
1. 步骤 6：文本处理节点——整理飞书返回内容。

![](img/44e5be67b3901359d245a8cf099b0103.png)

### 步骤 7：脚本节点——拼接“超级提示词”

**作用：** 把上一步读到的标题、正文、素材等全部汇总成一个超长字符串，这就是视频里说的“大肉串儿”，准备交给 AI 消化。

![](img/9328c6158a382872d296d64b0c128d47.png)

1. 在“手动查询”区块（步骤 6）之后，新增一个【脚本】节点。
1. **输入参数：**
   + input：取自 文本处理节点 1 的输出
1. **代码逻辑：** Python
```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_str = params.get(&#x27;input&#x27;, &#x27;{}&#x27;)
    
    try:
        # 解析JSON输入
        import json
        input_data = json.loads(input_str)
        
        # 提取所需字段
        record = input_data.get(&#x27;data&#x27;, {}).get(&#x27;record&#x27;, {})
        fields = record.get(&#x27;fields&#x27;, {})
        
        # 获取各个字段的值，使用get方法避免KeyError，并提供默认值
        ai_reason = fields.get(&#x27;AI爆款理由&#x27;, [&#x27;&#x27;])[0] if isinstance(fields.get(&#x27;AI爆款理由&#x27;), list) else fields.get(&#x27;AI爆款理由&#x27;, &#x27;&#x27;)
        article_target = fields.get(&#x27;文章目标&#x27;, [&#x27;&#x27;])[0] if isinstance(fields.get(&#x27;文章目标&#x27;), list) else fields.get(&#x27;文章目标&#x27;, &#x27;&#x27;)
        content = fields.get(&#x27;正文&#x27;, [&#x27;&#x27;])[0] if isinstance(fields.get(&#x27;正文&#x27;), list) else fields.get(&#x27;正文&#x27;, &#x27;&#x27;)
        user_portrait = fields.get(&#x27;用户画像&#x27;, [&#x27;&#x27;])[0] if isinstance(fields.get(&#x27;用户画像&#x27;), list) else fields.get(&#x27;用户画像&#x27;, &#x27;&#x27;)
        material = fields.get(&#x27;素材&#x27;, [&#x27;&#x27;])[0] if isinstance(fields.get(&#x27;素材&#x27;), list) else fields.get(&#x27;素材&#x27;, &#x27;&#x27;)
        
        # 如果字段值是字典且包含text属性，则取text值
        if isinstance(ai_reason, dict) and &#x27;text&#x27; in ai_reason:
            ai_reason = ai_reason[&#x27;text&#x27;]
        if isinstance(article_target, dict) and &#x27;text&#x27; in article_target:
            article_target = article_target[&#x27;text&#x27;]
        if isinstance(content, dict) and &#x27;text&#x27; in content:
            content = content[&#x27;text&#x27;]
        if isinstance(user_portrait, dict) and &#x27;text&#x27; in user_portrait:
            user_portrait = user_portrait[&#x27;text&#x27;]
        if isinstance(material, dict) and &#x27;text&#x27; in material:
            material = material[&#x27;text&#x27;]
        
        # 拼接字符串
        result = f&quot;爆款理由：{ai_reason}|文章目标：{article_target}|参考文章：{content}|用户画像：{user_portrait}|素材：{material}|&quot;
        
        # 构建输出字典
        ret = {
            &quot;data&quot;: [{&quot;data&quot;: result}]
        }
        
        return ret
    except Exception as e:
        # 错误处理
        return {&quot;data&quot;: [{&quot;data&quot;: f&quot;处理错误: {str(e)}&quot;}]}
```
1. **输出结果：** data

### 步骤 9：网络请求节点——调用 AI 撰写内容

**作用：** 把刚才拼好的超级提示词发给 AI，让它生成 HTML 网页版文章、纯文本正文、配图提示语以及吸引人的标题。

![](img/cc5a585d1c0e465a53a650d611ff8233.png)

1. 在上一个脚本节点之后，插入【网络请求】节点。
1. **请求方式：** POST
1. **目标地址：** https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions
1. **请求头：**
   + Authorization: start.aliKey
1. **请求体：** JSON
```
{
  &quot;model&quot;: &quot;qwen-plus&quot;,
  &quot;messages&quot;: [
    {
      &quot;role&quot;: &quot;system&quot;,
      &quot;content&quot;: &quot;You are a helpful assistant. When given a JSON array of article items, parse the array and evaluate each item for viral potential. Follow the user&#x27;s output schema exactly and do not produce any extra commentary—only return valid JSON.&quot;
    },
    {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: &quot;你是一名资深新媒体写作专家，擅长公众号爆款文章的拆解与创作。我将提供以下信息：1. 同行文章（作为参考，分析其结构和亮点，但不能抄袭）。2. 爆款理由（同行文章为什么能火的核心要素）。3. 用户画像（目标读者是谁，他们的兴趣、痛点、需求）。4. 文章目标（比如：引发共鸣、提供干货、塑造权威、带动转化）。5. 关键词（文章必须包含的核心词）。6. 素材（文章可用的数据、案例、故事、观点）。你的任务：1. 根据以上信息写一篇【公众号原创文章】，必须原创，不能照搬同行文章。2. 借鉴同行文章的爆款元素（如开头钩子、节奏感），但要用新的表达方式。3. 文章要求：- 结构清晰：强烈代入感的开头、分点论述的正文、总结或行动号召的结尾。- 文风亲和、有温度，贴近目标用户的阅读习惯。- 内容既有干货信息（数据、案例、观点），又能引发情绪共鸣。- 自然融入关键词，避免生硬堆砌。内容里不要写标题，单独写标题。4、标题要求格式为[数字]+[人群]+[痛点]+[解决方案]=爆款标题。  输出要求：- 必须输出为 JSON 格式，结构如下：{ &#x27;htmlContent&#x27;: &#x27;这里放完整的 HTML 文章&#x27;,&#x27;content&#x27;:&#x27;这里写正常的文章，内容和html一致，只是去掉标签，方便阅读。&#x27;,Prompt&#x27;:[{&#x27;text&#x27;:&#x27;这里放图片提示词（只描述画面，不要文字）&#x27;},{&#x27;text&#x27;:&#x27;...&#x27;}],title:&#x27;根据文章生成的爆款标题。&#x27;}- 具体规则：1. &#x27;content&#x27; 部分必须是完整的公众号文章，使用 HTML 格式（包括标题、开头、正文、总结）。2. &#x27;Prompt&#x27; 数组中必须包含至少 3 个以上插图点，每个对象里有详细的图片提示词。3. 图片提示词只描述画面场景或氛围，禁止出现文字（如海报、文案等字样）。4. 生成时不要输出任何解释说明，不要有 Markdown 代码块，只能输出符合要求的 JSON。5、文章的字数2000字左右。6、htmlContent和content开头不要写标题，直接引入开头场景。&quot;
    },
    {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: &quot;{{block_output_114357.data.data}}&quot;
    }
  ]
}
```

### 步骤 10：文本处理与脚本节点——解析 AI 返回内容（标准做法）

**作用：** AI 回来的是一段 JSON 文本，照例先经过文本处理，再由脚本节点进行解析。

![](img/63956ff9bc19c063c2b1f49896f25572.png)

1. **脚本节点：**
   + **输入内容：** http_2.body
   + **代码脚本：** Python
```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取原始输入数据
    input_data = params.get(&#x27;input&#x27;, &#x27;{}&#x27;)
    
    try:
        import json
        
        # 解析顶层JSON
        top_json = json.loads(input_data)
        
        # 获取原始content字段的JSON字符串
        choices = top_json.get(&quot;choices&quot;, [{}])
        message = choices[0].get(&quot;message&quot;, {}) if choices else {}
        raw = message.get(&quot;content&quot;, &quot;{}&quot;)
        
        # 修复无效的转义字符 \p
        cleaned_raw = raw.replace(r&#x27;\\p&#x27;, &#x27;p&#x27;)
        
        # 解析修复后的JSON
        parsed = json.loads(cleaned_raw)
        
        # 将Prompt数组转换为以&quot;|&quot;分隔的字符串
        prompt_list = parsed.get(&quot;Prompt&quot;, [])
        if isinstance(prompt_list, list):
            # 提取每个prompt的text并拼接
            prompt_str = &quot;|&quot;.join([p.get(&quot;text&quot;, &quot;&quot;) for p in prompt_list])
            parsed[&quot;PromptString&quot;] = prompt_str
        
        # 构建输出字典
        ret = parsed
        
    except json.JSONDecodeError as e:
        ret = {&quot;error&quot;: f&quot;JSON解析失败: {str(e)}&quot;}
    except Exception as e:
        ret = {&quot;error&quot;: f&quot;处理失败: {str(e)}&quot;}
    
    return ret
```
   + **输出字段：** htmlContent、content、Prompt、title、PromptString

### 步骤 11：脚本节点——把结果格式化为飞书更新结构

**作用：** 把 AI 生成的正文、标题、提示语等内容，组装成飞书多维表格更新所需的数据格式。

![](img/91e57e05da80f3981b419d7d15b74405.png)

1. 在上一个脚本节点之后，追加【脚本】节点。
1. **输入参数：**
   + record_id：取自 start.records_id
   + htmlContent：取自 脚本节点 2 的 htmlContent
   + content：取自 脚本节点 2 的 content
   + title：取自 脚本节点 2 的 title
   + PromptString：取自 脚本节点 2 的 PromptString
1. **代码脚本：** Python

```
import json  # 导入JSON处理模块

async def main(args: Args) -&gt; Output:
    # 从输入参数中获取数据
    params = args.params
    
    # 获取各个输入字段
    prompt_string = params.get(&quot;PromptString&quot;, &quot;&quot;)
    content = params.get(&quot;content&quot;, &quot;&quot;)
    html_content = params.get(&quot;htmlContent&quot;, &quot;&quot;)
    record_id = params.get(&quot;record_id&quot;, &quot;&quot;)
    title = params.get(&quot;title&quot;, &quot;&quot;)
    
    # 创建包含所有提取数据的字段字典
    fields = {
        &quot;html原创正文&quot;: html_content,
        &quot;原创正文&quot;: content,
        &quot;图片提示词&quot;: prompt_string,
        &quot;原创标题&quot;: title
    }
    
    # 将字段字典转换为JSON格式字符串（保留中文）
    fields_json = json.dumps(fields, ensure_ascii=False)
    
    # 构建记录列表
    records = [{
        &quot;fields&quot;: fields_json,
        &quot;record_id&quot;: record_id
    }]
    
    # 构建符合要求的输出结构
    ret = {
        &quot;records&quot;: records
    }
    
    return ret
```

输出字段：records

### 步骤十二：将内容写回飞书多维表格

**功能：** 把 AI 撰稿完成的文章同步回飞书。

![](img/c00839858beed9b9dd5d79126856ffcc.png)

操作：在【代码】节点（第 11 步）完成之后，追加【飞书】集成节点。

- **app_token：** 关联 start.feishu_url  
- **records：** 关联 代码_8.records  

### 步骤十三：流程结束

无需额外设置。

## 工作流五：AI智能作图与图床自动化（获取图片链接与封面ID）

**本章目标：** 本环节会自动读取“图片提示词”，针对每条提示词触发 AI 绘画，再通过自研[插件]把图片推入微信素材库（涵盖临时与永久存储），并把“图片URL清单”与“封面ID”回写到飞书。

![](img/a7ac2520bdff2d77ccec45a1f6d692c7.png)

#### 💡 资深避坑指南（本章关键）

> 这个环节让我浪费了最多时间。

> 我注意到 Coze 存在一个核心短板：不像 N8N 那样能直接把“二进制文件”（例如图片）原生上传至微信。

> **我的破解办法：** 亲手用 Python 开发了一个 Coze 插件，取名 WechatUploader，专门解决图片上传难题。

> 下面的教程会直接调用这个插件。不用担心，我之后会把这个插件发给大家，你们可以完全照搬。

> 这就是“专家思路”：现成工具不够用，那就自己开发一个！

### 第一步：起始节点 - 参数配置区

![](img/9d554e82982b0b897de0610486850e49.png)

1.  点开【开始】节点，录入 7 个字段：

+    alikey(String) 阿里云访问密钥  
+   feishu_url(String) 飞书多维表格完整地址  
+    records_id(String) 被选中的文章ID  
+    APP_ID(String) 飞书应用ID  
+    APP_SECRET(String) 飞书应用密钥  
+    vx_AppID(String) 微信应用ID  
+   vx_AppSecret(String) 微信应用密钥  

### 第二步：文本处理节点 - 拼接微信 Access Token 请求地址

**功能：** 手动组装出获取微信 Access Token 的完整链接。

1.  在【开始】节点（第一步）之后，插入【文本处理】节点。
2.  **String1：** 关联 start.vx_AppID。
3.  **String2：** 关联 start.vx_AppSecret。
4.  **执行字符串拼接：**

```
 https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid={{String1}}&amp;secret={{String2}}
```

### 第三步：HTTP 节点 - 拿取微信 Access Token

**功能：** 获取微信公众号的 access_token 凭据。

![](img/4afbe7f3344b3c5a0d74d1a5ed16606b.png)

1.  在【文本处理】节点之后，添加【HTTP】节点。
2.  **Method：** GET
3.  **URL：** {{文本处理.output}}

### 第四步：代码 节点 - 解析微信 Access Token

**功能：** 提取 token，供下一步插件调用。

![](img/e89a4fdfbf82b0018206919a02cc3a7e.png)

1.  在【HTTP】节点之后，插入【代码】节点。
2.  **输入变量（Input）：**
   - input：关联 http.body
3.  **代码区（Code）：** 使用 Python
4.  Python 代码

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取input参数，默认为空字符串
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    
    try:
        # 解析JSON字符串
        import json
        input_data = json.loads(input_str)
        
        # 提取access_token值
        access_token = input_data.get(&#x27;access_token&#x27;, &#x27;&#x27;)
        
    except (json.JSONDecodeError, TypeError):
        # 处理JSON解析错误
        access_token = &#x27;&#x27;
    
    # 构建输出字典
    ret = {
        &quot;access_token&quot;: access_token
    }
    
    return ret
```

5.  **输出变量：** access_token

### 模块一：重复“手动读取飞书”流程（第 5 - 9 步）

---

**目的：** 再次执行工作流（三）和（四）中的“6步查询法”，目标是抓取与“选中文章ID”关联的“图片提示词”字段。

![](img/2edbd2e71bb9e1ce7bf63a5301ca8f7f.png)

+   **第 5 步：HTTP 节点** - 获取飞书 tenant_access_token。（输入：start.飞书ID, start.飞书Secret）
+   **第 6 步：代码 节点** - 解析 token 并提取 app_token 与 table_id。（输入：http_2.body, start.飞书URL）
+   **第 7 步：文本处理 节点** - 拼接查询地址。（输入：code_2.app_token, code_2.table_id, start.选中文章ID）
+   **第 8 步：HTTP 节点** - 手动查询飞书记录。（输入：text_processing_1.output, Header: code_2.access_token）
+   **第 9 步：文本处理 节点** - 整理飞书返回内容。（输入：http_3.body）

### 第 10 步：代码 节点 - 提取微信访问凭证

**功能：** 提取 token，供后续插件使用。

![](img/5f36e3005ed4641e52ab0bf4ff5ce7c7.png)

1.  **输入变量：**
   - input：关联 文本处理_2.output
2.  **代码（Python）：**
3.  Python 脚本

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_str = params.get(&#x27;input&#x27;, &#x27;{}&#x27;)
    
    try:
        # 解析JSON输入
        import json
        input_data = json.loads(input_str)
        
        # 提取所需字段，路径是data.record.fields[&quot;图片提示词&quot;]
        record = input_data.get(&#x27;data&#x27;, {}).get(&#x27;record&#x27;, {})
        fields = record.get(&#x27;fields&#x27;, {})
        
        # 获取图片提示词字段
        image_prompt = fields.get(&#x27;图片提示词&#x27;, &#x27;&#x27;)
        
        # 按 | 分割文本
        parts = image_prompt.split(&quot;|&quot;)
        
        # 处理每个部分，创建结果数组（直接返回对象数组，不嵌套json）
        result = []
        for p in parts:
            trimmed_p = p.strip()
            if trimmed_p:  # 跳过空字符串
                result.append({&quot;prom&quot;: trimmed_p})
        
        # 构建输出字典
        ret = {
            &quot;data&quot;: result
        }
        
        return ret
    except Exception as e:
        # 错误处理
        return {&quot;data&quot;: [{&quot;prom&quot;: f&quot;处理错误: {str(e)}&quot;}]}
```

4.  **输出变量：** data（一个列表，例如 ['提示词1', '提示词2']）

### 第 11 步：循环 节点 - 开启提示词循环

**功能：** 对上一步输出的每条提示词，都执行一次“AI绘图 → 上传”操作。

![](img/850ded71ed82af98737f5039b131ccc7.png)

1.  在【代码】节点（第 10 步）之后，加入【循环】节点。
2.  **循环类型：** For（基于数组循环）。
3.  **循环数组（Array）：**
   - input 引用 代码_2.prompts。

### 第 12 步：文本处理节点 - 缓存图片提示词

**功能：** 暂存当前图片提示词，供后续 HTTP 节点调用。

![](img/274ec22b59c7158a3e1157975993a1d4.png)

1.  **String1：** 关联 循环.prom。
2.  **执行字符串拼接：**

```
{{String1}}
```

### 第 13 步：HTTP 节点 - 调用 AI 生成图片（循环内部）

**功能：** 调用阿里通义万相接口，依据 loop.item（当前提示词）生成图片。

![](img/66dddd9ad936544fdd4b99ce0ae69265.png)

1.  在【循环】节点内部，放置【HTTP】节点。
2.  **Method：** POST
3.  **URL：** https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation
4.  **请求头（Headers）：**
   - Authorization: start.aliKey
5.  **请求体（Body）：** JSON
6.  JSON 数据

```
{
  &quot;model&quot;: &quot;qwen-image-plus&quot;,
  &quot;input&quot;: {
    &quot;messages&quot;: [
      {
        &quot;role&quot;: &quot;user&quot;,
        &quot;content&quot;: [
          {
            &quot;text&quot;: &quot;{{block_output_117037.output}}&quot;
          }
        ]
      }
    ]
  },
  &quot;parameters&quot;: {
    &quot;negative_prompt&quot;: &quot;&quot;,
    &quot;prompt_extend&quot;: false,
    &quot;watermark&quot;: false,
    &quot;size&quot;: &quot;1664*928&quot;
  }
}
```

### 第 14 步：代码 节点 - 提取图片地址（循环内部）

**功能：** 从上一步 AI 返回结果中，解析出临时图片链接。

![](img/87791480d98600ad9c6feeee91d4d5e6.png)

1.  在【HTTP】节点（第 13 步）之后，加入【代码】节点。
2.  **输入变量：**
   - input：关联 http_3.body
3.  **代码：** Python
4.  Python 代码

```
import json

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_str = params.get(&#x27;input&#x27;, &#x27;{}&#x27;)
    
    try:
        # 解析JSON字符串
        input_data = json.loads(input_str)
        
        # 提取image的URL
        # 按照JSON结构逐层访问：output -&gt; choices[0] -&gt; message -&gt; content[0] -&gt; image
        image_url = input_data.get(&#x27;output&#x27;, {}).get(&#x27;choices&#x27;, [{}])[0] \
                      .get(&#x27;message&#x27;, {}).get(&#x27;content&#x27;, [{}])[0].get(&#x27;image&#x27;, &#x27;&#x27;)
        
    except json.JSONDecodeError:
        # 处理JSON解析错误
        image_url = &#x27;&#x27;
    except Exception as e:
        # 处理其他可能的错误
        image_url = &#x27;&#x27;
    
    # 构建输出字典
    ret = {
        &quot;image_url&quot;: image_url
    }
    
    return ret
```

5.  **输出变量：** image_url

### 第 15 步：[插件] 节点 - 上传至微信【临时】素材库（循环内部）

**功能：** 调用自研 WechatUploader 插件，把图片链接转换为 mmbiz.qpic.cn 形式。

![](img/76b47063f370a38eeecfc21e80c01e9e.png)

1.  在【代码】节点（第 14 步）之后，插入【[插件] upload_article_image】节点。
2.  **插件输入（Inputs）：**
   - access_token：关联 代码.access_token（第 3 步的输出）

# 图片自动处理与公众号草稿发布全流程

+   图片地址：引用 代码_3.image_url（上一环节产出）

+   类型：(String) 图片

1.  **插件产出值：** 网址链接（如 http://mmbiz...）

### 步骤 16：文本处理节点——把图片链接与提示词绑定（循环内）

**本环节目的：** 把“图片链接”与“提示语”拼合成 `url(提示语)` 形式，为工作流（六）里的 AI 排版准备好素材。

![](img/64ae65b77ab7b8ae902d197ff74f6c89.png)

1. 紧接 [插件] 节点（步骤13）之后，新增一个【文本处理】模块。

1. **输入参数：**

+   字符串1：取自循环模块的 prom

+   字符串2：取自 upload_article_image 的 url

1. **拼接公式：**

+   {{String2}}（{{String1}}）

1. **返回字段：** output

### 步骤 17：循环节点——汇总每轮输出

**本环节目的：** 把循环里每一轮文本处理节点产出的 output（也就是 `url(提示语)`）全部收集起来。

![](img/dacb4abe7bbfef67f0fd78ac0653771e.png)

**出参配置：**

1. **变量名：** url_list

1. **变量值：** 引用文本处理_4.output

### 步骤 18：代码节点——把全部图片链接聚合成长字符串（循环后）

**本环节目的：** 把 url_list 数组里的每一项，用竖线 `|` 拼成一串长字符串。

![](img/4ead1002f19550c97223e2b5670c128e.png)

1. 循环模块跑完后，紧接着插入【代码】节点。

1. **输入数据：**

+   url_list：取自循环模块的 url_list

1. **运行脚本：（Python）**

   Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取url_list参数，默认为空列表
    url_list = params.get(&#x27;url_list&#x27;, [])
    
    # 使用|号连接列表中的所有URL
    joined_urls = &#x27;|&#x27;.join(url_list)
    
    # 构建输出字典
    ret = {
        &#x27;result&#x27;: joined_urls
    }
    
    return ret
```

1. **返回结果：** result

### 步骤 19：代码节点——从列表中取出第一张图作为封面（循环后）

**本环节目的：** 从 result 数组里提取首张图片的链接，作为文章封面使用。

![](img/8e9713b161d4fd8a010cd61c37e1e7ce.png)

1. 上一个代码模块执行完之后，再追加一个【代码】节点。

1. **输入参数：**

+   input：引用代码_4 的 result

1. **运行脚本：（Python）**

   Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    input_str = params.get(&quot;input&quot;, &quot;&quot;)
    
    # 分割多个链接部分
    link_parts = input_str.split(&quot;|&quot;)
    
    # 提取第一个链接
    extracted_link = &quot;&quot;
    if link_parts:
        first_part = link_parts[0]
        # 查找链接结束位置（即&quot;（&quot;的位置）
        link_end = first_part.find(&quot;（&quot;)
        if link_end != -1:
            extracted_link = first_part[:link_end]
        else:
            extracted_link = first_part  # 如果没有找到&quot;（&quot;，则取整个部分作为链接
    
    # 构建输出字典
    ret = {
        &quot;extracted_link&quot;: extracted_link
    }
    
    return ret
```

1. **返回字段：** extracted_link

### 步骤 20：[插件] 模块——把封面图上传到微信永久素材库（循环后）

**本环节目的：** 调用自定义插件，把封面图链接传到微信永久素材库，换取 media_id。

![](img/38a69d2126f2b2827ac0bba627977489.png)

1. 代码步骤完成后，接入你的【[插件] WechatUploader】模块。

1. **插件入参：**

+   access_token：取自代码模块的 access_token

+   image_url：取自代码_5 的 extracted_link

+   material_type：（String）image

1. **插件产出：** media_id

### 步骤 21：代码节点——把数据打包成飞书更新所需格式

**本环节目的：** 把“图片完整链接列表”与“封面 media_id”组装成飞书更新接口要求的数据结构。

![](img/e4a3181c4f5cc8e93b92f0142005add0.png)

1. [插件] 模块运行完之后，补充一个【代码】节点。

1. **输入变量：**

+   records_id：取自 start.选中文章ID

+   result：取自代码_4.result

+   input：取自 upload_material.media_id

1. **运行脚本：（Python）**

   Python

```
import json  # 导入JSON处理模块

async def main(args: Args) -&gt; Output:
    # 从输入参数中获取数据
    params = args.params
    
    # 获取各个输入字段
    cover_id = params.get(&quot;input&quot;, &quot;&quot;)
    images = params.get(&quot;result&quot;, &quot;&quot;)
    record_id = params.get(&quot;records_id&quot;, &quot;&quot;)
    
    # 创建包含所有提取数据的字段字典
    fields = {
        &quot;封面ID&quot;: cover_id,
        &quot;图片&quot;: images
    }
    
    # 将字段字典转换为JSON格式字符串（保留中文）
    fields_json = json.dumps(fields, ensure_ascii=False)
    
    # 构建记录列表
    records = [{
        &quot;fields&quot;: fields_json,
        &quot;record_id&quot;: record_id
    }]
    
    # 构建符合要求的输出结构
    ret = {
        &quot;records&quot;: records
    }
    
    return ret
```

**出参变量：** records

### 步骤 22：飞书模块——把结果写回飞书多维表格

**本环节目的：** 把 media_id 与图片清单同步到飞书。

![](img/1da77db5b00baa5a225f7afdf08e2a26.png)

1. 代码模块执行完之后，追加【飞书】插件模块。

1. **入参变量：**

+   **app_token：** 取自 start.feishu_URL

+   **records：** 取自代码_6.records

### 步骤 23：结束节点

---

## 工作流（六）：AI图文混排并写入公众号草稿

**本章目标：** 这是关键收官步骤。读取飞书表格里所有最终成果（HTML正文、图片路径、封面ID、文章标题），让AI完成最后一次图文混排，并自动发布到微信公众号草稿箱。

![](img/890db0634e4f0d8e00080b827b40b8e7.png)

> **没错**，必须重复。这个流程里，工作流（三）和（五）的两个核心模块需要完整复刻一遍！

1. 复刻“获取微信访问凭证”（共3步）：access_token 的有效期仅2小时，发布草稿前必须重新拉取一个新的。

1. 复刻“手动查询飞书”（共6步）：Coze 工作流之间相互隔离，必须重新获取飞书 access_token，重新拼接请求地址，再次发起 GET 请求获取数据。

### 步骤 1：开始节点——配置中心

1. 新建一个工作流。

![](img/3cf80cf610b7c8d7152878eb4a39adc5.png)

1. 点击【开始】节点，配置 9 个变量

+   alikey (String) 阿里云访问密钥

+   feishu_token (String) 飞书多维表格链接对应的 token

+   feishu_id (String) 飞书多维表格链接的 id

+   records_id (String) 目标文章的 ID

+   vx_AppID (String) 微信公众号的 AppID

+   vx_AppSecret (String) 微信公众号的 AppSecret

+   app_id (String) 飞书应用的 id

+   app_secret (String) 飞书应用的 secret

+   feishu_url (String) 飞书多维表格的完整链接

### 模块一：重新获取微信访问凭证（第 2 至 4 步）

**本模块目的：** 在文章发往草稿箱之前，先拿到一个时效最新的 access_token。

![](img/3ce15018f4f1794c61076227933f5eda.png)

+   **第 2 步：文本处理节点**——组装微信 Token 请求地址

![](img/4705ac69fc0a511592a923eefa0ff63c.png)

+   **入参变量：**

+   String1：开始节点的 vx_AppID

+   String2: 开始节点的 vx_AppSecret

+   拼接模板：

```
 https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid={{String1}}&amp;secret={{String2}}
```

+   **第 3 步：HTTP 节点**——请求微信 access_token。

![](img/0c8aafbd89bc4124e15615b2cbddefe6.png)

+   Method: GET

+   URL: 引用 文本处理.output

+   **第 4 步：代码节点**——从响应中提取 access_token。

![](img/0e9dc4d6b2ca3f23c140067bf1c4889b.png)

+   Input: http.body

+   Code: (Python)

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取input参数，默认为空字符串
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    
    try:
        # 解析JSON字符串
        import json
        input_data = json.loads(input_str)
        
        # 提取access_token值
        access_token = input_data.get(&#x27;access_token&#x27;, &#x27;&#x27;)
        
    except (json.JSONDecodeError, TypeError):
        # 处理JSON解析错误
        access_token = &#x27;&#x27;
    
    # 构建输出字典
    ret = {
        &quot;access_token&quot;: access_token
    }
    
    return ret
```

+   Output: access_token

---

### 模块二：再次执行飞书数据查询（第 5 至 10 步）

**本模块目的：** 重点来了！还要再来一遍，把选中文章那一行里全部最终素材——HTML正文、图片路径、标题、封面ID——全部拿到手。

![](img/2c6df823f0e10232c6613f2885933a0d.png)

+   **第 5 步：HTTP 节点**——获取飞书 tenant_access_token。

![](img/06f5b0d4e90b417db42f4a26471fff88.png)

+   **第 6 步：代码节点**——提取 token 并解析 app_token / table_id。

![](img/f45c7ed99c863ce2bafa03cde9a6ccfa.png)

+   **第 7 步：文本处理 节点**——组装“查询”URL。

![](img/966a08d22d6fd3191b108e51dbc28b50.png)

（输入：code_2.app_token、code_2.table_id、start.records_ID）

**拼接模板：**

```
https://open.feishu.cn/open-apis/bitable/v1/apps/{{String1}}/tables/{{String2}}/records/{{String3}}
```

+   **第 8 步：HTTP 节点**——“手动”查询飞书记录。

![](img/3c94894ffdfb153e331bf0a5c26e020b.png)

GET：文本处理_1.output

**请求头:**

Authorization:代码_1.tenant_access_token

+   **第 9 步：文本处理 节点**——“净化”飞书返回内容。

![](img/483317e998e3ee404273ca455b9aab20.png)

（输入：http_3.body）

+   **第 10 步：代码 节点**——提取所有最终素材。

![](img/3af973734035e4c546a43aa42e6adf72.png)

**第 10 步 代码节点配置：**

1. **入参变量：** input：引用文本处理_2.output

1. **运行脚本：（Python）**

   Python

```
async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取input参数并提供默认值
    input_data = params.get(&quot;input&quot;, &quot;{}&quot;)
    
    try:
        # 解析JSON数据
        import json
        data = json.loads(input_data)
        
        # 提取所需字段
        record_fields = data.get(&quot;data&quot;, {}).get(&quot;record&quot;, {}).get(&quot;fields&quot;, {})
        
        html_original_content = record_fields.get(&quot;html原创正文&quot;, &quot;&quot;)
        original_title = record_fields.get(&quot;原创标题&quot;, &quot;&quot;)
        images = record_fields.get(&quot;图片&quot;, &quot;&quot;)
        cover_id = record_fields.get(&quot;封面ID&quot;, &quot;&quot;)
        
        # 构建输出字典
        ret = {
            &quot;html_original_content&quot;: html_original_content,
            &quot;original_title&quot;: original_title,
            &quot;images&quot;: images,
            &quot;cover_id&quot;: cover_id
        }
        
    except Exception as e:
        # 处理解析错误，返回空值
        ret = {
            &quot;html_original_content&quot;: &quot;&quot;,
            &quot;original_title&quot;: &quot;&quot;,
            &quot;images&quot;: &quot;&quot;,
            &quot;cover_id&quot;: &quot;&quot;
        }
    
    return ret
```

本阶段会输出以下关键变量：html_original_content、original_title、image 与 cover_id。

### 模块三：AI 最终排版与发布（步骤 11 - 14）

![](img/538f44e3ee096fb0634aa199fd6afb5e.png)

## 步骤 11：通过 HTTP 节点让 AI 完成最终排版

**作用：** 把已经生成的文章 HTML 代码和图片清单（url(prompt)|url(prompt)）发送给 AI，由 AI 在正文中智能插入图片。

![](img/9f84ebf8d8e4c7fdb21d768b355e7a72.png)

1. 在步骤 10 的【代码】节点之后，接上一个【HTTP】节点。

1. 请求方法：POST

1. 接口地址：https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

1. 请求头（Headers）：

   + Authorization: start.aliKey

1. 请求体（Body）：JSON 格式

```
{
    &quot;model&quot;: &quot;qwen-plus&quot;,
    &quot;messages&quot;: [
        {
            &quot;role&quot;: &quot;system&quot;,
            &quot;content&quot;: &quot;你是一个 HTML 排版大师...[省略提示词]...请将图片列表智能插入到 HTML 正文的合适位置...并返回最终的 HTML。&quot;
        },
        {
            &quot;role&quot;: &quot;user&quot;,
            &quot;content&quot;: &quot;文章HTML：\n{{code_3.html_content}}\n\n图片列表：\n{{code_3.image_list_str}}&quot;
        }
    ]
}
```

### 步骤 12：代码节点解析 AI 排版结果（标准流程）

**作用：** HTTP → 文本处理 → 代码节点，这个链路我们已经很熟练了。

![](img/0ac7aaca0ea0e9cd5eae08fef2ce392f.png)

1. 代码节点：

   + 输入：http_3.body

   + 语言：Python

```
import json

async def main(args: Args) -&gt; Output:
    # 从args中获取输入参数
    params = args.params
    
    # 获取input参数，默认为空字符串
    input_str = params.get(&#x27;input&#x27;, &#x27;&#x27;)
    
    try:
        # 解析input JSON字符串
        input_data = json.loads(input_str)
        
        # 提取content内容，访问路径: choices[0].message.content
        if &#x27;choices&#x27; in input_data and len(input_data[&#x27;choices&#x27;]) &gt; 0:
            message = input_data[&#x27;choices&#x27;][0].get(&#x27;message&#x27;, {})
            content = message.get(&#x27;content&#x27;, &#x27;&#x27;)
        else:
            content = &#x27;&#x27;
            
    except json.JSONDecodeError:
        # 处理JSON解析错误
        content = &quot;无法解析输入的JSON数据&quot;
    except Exception as e:
        # 处理其他异常
        content = f&quot;处理数据时发生错误: {str(e)}&quot;
    
    # 构建输出字典
    ret = {
        &quot;result&quot;: content
    }
    
    return ret
```

+ 输出字段：result

![](img/23ba8488bc7498cbe4b139cf1cea688b.png)

### 步骤 13：HTTP 节点把文章发到微信公众号草稿

**作用：** 最终发布！把所有素材整合好，调用微信 add_draft 接口，直接写入公众号草稿箱。

```
{
  &quot;articles&quot;: [
    {
      &quot;title&quot;: &quot;{{block_output_121080.original_title}}&quot;,
      &quot;thumb_media_id&quot;: &quot;{{block_output_121080.cover_id}}&quot;,
      &quot;content&quot;: &quot;{{block_output_131321.result}}&quot;
    }
  ]
}
```

1. 在步骤 12 的代码节点之后，放置一个【HTTP】节点。

1. 请求方法：POST

1. 接口地址（表达式）：https://api.weixin.qq.com/cgi-bin/draft/add?access_token={{block_output_146072.access_token}}

1. 请求体（Body）：JSON 格式

### 步骤 14：结束节点

---

## 深度复盘：Coze 与 N8N 的全面对比（最终观点）

Coze 的完整自动化流程现在已经跑通了。

老实说，我的真实感受和视频里吐槽的差不多——体验并不佳。这不是主观臆断，而是客观数据在说话：

+ **N8N：** 把“AI 作图到上传”这一套流程跑通，一共用了 **16 个节点**。

+ **Coze：** 如果要实现同样的功能，我用了 **30 多个节点**，还被迫亲手写了一个插件才能跑通。

为什么在 Coze 上搭建这么费劲？

根本原因是 Coze 在“专业自动化”这几个核心环节上，存在“设计短板”。以下是我踩坑两天总结的踩坑教训：

1. 短板一：HTTP 节点里的“伪字符串”。这逼得我们必须额外用“文本处理”节点来清洗数据。

1. 短板二：飞书插件缺少“按 ID 查询”功能。因为没有这个能力，每次查询都要用 5 个 Coze 节点去手动模拟，而 N8N 只需要 1 个节点就能搞定。

1. 短板三：不支持处理二进制文件。这是 Coze 的致命弱点，迫使我“超纲”自制插件，否则第五套工作流根本跑不通。

1. 短板四：节点测试效率低。N8N 有“Pin”功能（小图钉），可以锁定某个节点单独运行；Coze 点“测试”只会执行当前节点，要么从头开始重跑，要么手动填数据，非常浪费时间。

1. 短板五：插件生态存在“隐形墙”。（这是后来补充的）即使你像我一样通过编写插件来“自救”，Coze 的插件环境依然有局限。调用国内 API 尚可，但一旦涉及国外 API，哪怕挂了代理，速度也奇慢无比，稳定性很差。

### 那么 N8N 就是完美的吗？不是，它对新手非常不友好。

Coze 在搭建阶段很痛苦，但 N8N 在入门阶段更让人望而却步，尤其是对零基础用户：

1. 部署门槛（最大的拦路虎）：

   + **Coze：** 直接可用，只要有元文档（Bot ID），就能开始使用。

   + **N8N：** 你得自己搞定“云服务器部署”或“本地 Docker”，这一步就直接劝退了 90% 的新手。

1. 学习门槛（英文界面 + 插件）：

   + **Coze：** 中文界面，插件都在市场里，调用国内 API 也很方便。

   + **N8N：** 全英文界面。Community Nodes（社区插件）需要你专门去网站找，根本不知道哪个好用、怎么配置，非常痛苦。

### 最终结论

这场“A/B 对比”最有价值的结论如下：

+ **Coze：** 最适合“小白”入门以及“大范围快速使用”。

  它的“直接可用”体验和国内 API 生态无可匹敌。虽然搭建过程繁琐，但如果你只是使用别人搭好的流程，体验非常顺畅。

+ **N8N：** 是“专业玩家”打造“内容自动化永动机”的首选。

  部署门槛高、学习曲线陡峭，但一旦跨过去，Feishu Lite、二进制处理等强大节点，以及高效的测试流程，才是真正的核心竞争力。

我给新手的进阶建议如下：

先学习一点 Coze，用它来培养编程思维。等你摸清楚什么是“变量”、什么是“API”、什么是“循环”之后，很快就会撞上 Coze 的“设计局限性”（就像我一样）。到那时，你再转战 N8N，就会瞬间打通任督二脉，真正成为自动化高手。