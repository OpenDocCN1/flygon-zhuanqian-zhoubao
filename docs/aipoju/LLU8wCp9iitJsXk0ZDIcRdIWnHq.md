# N8N vs Coze：我把“AI公众号全自动写作流”跑通了（附完整踩坑指南）

> 来源：[https://ocnh25sxi8ai.feishu.cn/docx/IenPdkndho3yAhxUed9cHuCUnfg](https://ocnh25sxi8ai.feishu.cn/docx/IenPdkndho3yAhxUed9cHuCUnfg)

大家好，我是小鱼，工作流玩家

相信“AI破局”的圈友们，最近都被 洋哥在 11 月 10 号那个关于“N8N 自动化”的投票（“会不会拥有碾压式的超级优势？”）给点燃了。  这股 N8N 的热潮，让我想起了一个顶级的“内容永动机”思路：【垂直小号】+【自动化】。

我花了整整 **7 天** ，把这个“梦想”落地成了一套**“六合一”的超级工作流**  。它和市面上所有“玩具”的本质区别是：

它100%跑通了“从选题到草稿箱”的“最后一公里”。

这套“六合一”流程，就是：

1.  **【自动选题】** -> 自动抓爆款，告诉你它为啥火。

2.  **【AI分析爆款】** -> 帮你决策。

3.  **【自动素材抓取】** -> 解决“内容很空”。

4.  **【AI写作】** -> 生成“人模人样”的稿子。

5.  **【AI作图】** -> 自动配图，并传到**微信图床** 。

6.  **【AI排版发布】** -> **干完所有脏活** ，扔进**公众号草稿箱** ！

这，才是“公众号自动化”的““完全体””。

**（这**个“垂直小号** + 自**动化”的顶级思路 启发，来自千寻有术老师，感谢千寻老师的授权！）

**而我，花了 7 天把各种报错和坑全踩平了。我将用 N8N 和 **Coze 这两款工具， 1:1 地带你把这个“六合一”的“公众号专属工作流”搭建。

**现在，我们开始搭建。**

---

## 准备工作：搭建自动化“弹药库”

在开始之前，你必须准备好这些工具和账号。这一步如果做错，后面100%会报错。

### 1. N8N 环境准备

这是我们的自动化核心。你需要在你自己的电脑（本地）或云服务器上安装N8N。

安装N8N（推荐Docker）

（这部分教程很多，我们跳过，假设你已经有了http://localhost:5678）

关键一步：安装【飞书节点】

N8N默认无法操作飞书，需要装个社区“插件”。

1.  打开你的N8N界面，点击左下角的【Settings】（设置）。

![](img/460db438086ece4d1e7d65331908c08d.png)

1.  选择【Community Nodes】（社区节点）。

1.  点击【Install a community node】（安装社区节点）。

1.  在弹出的输入框里，填入：n8n-nodes-feishu-lite

![](img/843a970bd9d7d592636b732f367a5ab3.png)

1.  点击【Install】。

> ⚠️ 踩坑警告

> 安装成功后，必须重启你的N8N服务（如果是Docker，就重启一下容器）。否则你在N8N里会找不到新安装的飞书节点！

### 2. 飞书 (我们的“数据中台”)

我们用飞书多维表格来存储所有数据（文章、素材、图片链接等）。

**步骤1：导入表格模板**

**点击这个**[N8N飞书模板](https://ocnh25sxi8ai.feishu.cn/base/J6jnbdjSNa6NyfsM0tccIulonyf?from=from_copylink)**然后点击创建副本**

![](img/f6b42f88a9290767190f9acc44567376.png)

[N8N飞书模板 副本.base](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XmKsbRp56or7VfxLtqDcAjDrnie)

+   进入飞书云盘，点击“创建”->“多维表格”，然后在右上角“...”选择“导入”，导入这个模板。

![](img/7205a9ae26fec7c0cab783bce86f87e0.png)

**步骤2：获取表格 To****ken 和 ID（存入小本本）**

+   打开你刚导入的表格，看浏览器地址栏：

+   **https://...f**eishu.c**n/base/[这**里是表格Token]?table=[这里是表格ID]

![](img/0c63e1ec1e2f5750d137379b2b09f36e.png)

+   把这两个值复制到你的备忘录（小本本）里。

步骤3：创建飞书机器人 (App)

+   进入“飞书开放平台”（https://open.feishu.cn/?lang=zh-CN），登录后进入【开发者后台】。

+   点击【创建应用】，选择【企业自建应用】。

![](img/fececeaf29fb1a6d85f67c2a3693d409.png)

+   名字随便起，比如“我的N8N助手”。

**步骤4：开通权限并获取凭证**

1.  在应用后台，点【权限管理】。

![](img/47967f2be08c1ed2d880ee2c4c4c8840.png)

1.  **找到【云**文档】和【多维表格】，把它们下面的所有权限都打开（全勾上！）。

![](img/1cf30b5563b5ce68c1d41d667495f9e0.png)

1.  点【版本管理与发布**】，【创**建版本】（版本号写1.0.0），然后立即发布。

1.  点【凭证与基础信息】，把 **App ID** 和 **App Secret** 复制到你的小本本。

![](img/56fb5eed3f6b8d6266a18384625edd11.png)

**步骤5：机器人绑定表格**

+   回到你的多维表格，点右上角“...”，选择【更多】->【添加文档应用】。

![](img/b54c2a27348d6368247f485aea081450.png)

+   搜索你刚创建的机器人名字（“我的N8N助手”），点击它。

![](img/c36d437bf1a8a2bed823cd11bd9d0405.png)

+   **确保权限是【可编辑】**，然后点击【添加】。

![](img/598d584d691b6534834b9cd01e054010.png)

### 3. 微信公众号 (发布终端)

> 💡 Pro-Tip (重要提示):

> 这一步不需要你的公众号认证！ 只需要是个人订阅号，并且已实名就可以了。

1.  登录你的微信公众号后台（https://developers.weixin.qq.com/platform?tab1=basicInfo&tab2=dev）。

1.  在往下滑，找到【公众号】

![](img/f52f96400161853ea5cdf8a8ac8995c7.png)

1.  **获取AppID**：把【公众号开发信息】里的 AppID(应用ID) 复制到小本本。

1.  **获取AppSecret**：点击 AppSecret(应用密钥)** 旁边的**【重置】。管理员微信扫码确认后，会显示一串新的密钥，立刻复制到小本本（它只显示一次）。

![](img/0facff0ac4141c36c492fa78da50c8df.png)

1.  **配置IP白名单**：在同一页往下找，找到【IP白名单】，点击“修改”。

+   如果你是本地测试（localhost），直接填：0.0.0.0/0（代表允许所有IP，仅限测试）。

![](img/7484509e68939f3bcc0fddd8de902677.png)

![](img/81882afd6d4ded496e3114aa876224b9.png)

### 4. 第三方API Keys (核心弹药)

1.  **AI大模型 (阿里百炼)**

+   **地址**: https://bailian.console.aliyun.com/?tab=model#/api-key

+   **获取**：登录后，左下角【密钥管理】，创建密钥。把 AccessKey Secret 复制到小本本，我们后面叫它 阿里AIKey。

![](img/cc88597e232a909d2dc03399766a3c25.png)

+   **注意**：在N8N里用的时候，格式是 Bearer 你的key（Bearer后面有个空格）。

1.  **素材抓取 (秘塔搜索)**

+   **地址**: https://metaso.cn/search-api/api-keys

+   **获取**：登录后，点击顶部【API】，复制你的 API key。

![](img/25e3af537563d782940dc5d0ab6dd30e.png)

+   **注意**：在N8N里用的时候，格式是 Bearer 你的key（Bearer后面有个空格）。

1.  **公众号爬虫 (极致了数据)**

+   **地址**: https://dajiala.com/main/interface?actnav=0

+   **获取**：登录后，正下方就有，复制 API Key。

![](img/5c31fc8af0dc0bf0ad0ed433a642604a.png)

+   ⚠️ **踩坑警告：** 这家只送1块钱，根本不够用！**建议你先充个20块**，不然第一个工作流就会因为欠费卡住。（别问我怎么知道的...）

---

好了！“弹药库”准备完毕。

你现在的小本本上应该有这 **7 把钥匙**：

1.  飞书表格Token

1.  飞书表格ID

1.  飞书App ID

1.  飞书App Secret

1.  微信AppID

1.  微信AppSecret

1.  阿里AIKey

1.  秘塔搜索Key

1.  极致了数据Key

**检查一下，如果**都齐了，我们就正式开始搭建第一个工作流：【选题灵感库】！

好的，我们正式开始撰写教程！

---

# N8N 自动化实战篇

## 工作流（一）：选题灵感库 (爬取同行爆款)

![](img/4545f30ecd7ebeaf32207b3d6a5893d3.png)

**本章目标：** 搭建一个工作流，实现“输入关键词 -> 自动爬取N篇公众号文章 -> 自动存入飞书多维表格”。

### 步骤 1：Set 节点 - 设置启动变量

**这是本**工**作流****的“总开关”。**我们需**要在这里定**义要爬取的关键词、数量，并把我们“准备工作”里拿到的 API Key 和 Token 填进来。

![](img/ea1efb4ad236a7d9edfba1bde39799c4.png)

1.  在 N8N 中新建一个工作流。

1.  点击 + 号，添加一个 **Set** 节点。

1.  **配置节点参数：**

+   **Mode**: Manual Mapping

+   **Fields to Set**：点击 Add Field 添加以下5个字段：

+   **Name**: 关键词 (String), **Value**: AI工作流 (或任何你想爬的词)

+   **Name**: 抓取条数 (Number), **Value**: 40（40就行，不用太多）

+   **Name**: 极致了API (String), **Value**: [粘贴你"极致了"的API Key]

+   **Name**: 飞书表格Token (String), **Value**: [粘贴你飞书表格的Token]

+   **Name**: 飞书表格ID (String), **Value**: [粘贴你飞书表格的ID]

> 💡 Pro-Tip (踩坑点):

> 抓取条数 这一项，类型(Type)一定要选 Number（数字），不要用 String（字符串）。并且，这个数字必须是20的倍数（如20, 40, 60），否则下一步的数学计算会出错。

+   完成后，点击右上角的【Execute step】运行，确保OUTPUT（输出）里能看到这5个值。

### 步骤 2：Code 节点 - 计算循环次数

**作用：**作用： “极致了”API一次只爬20条。如果我们想爬40条，就需要爬2页。这个节点就是用来计算总页数的（例如：40 / 20 = 2页），并输出一个列表让N8N循环2次。

![](img/93c43d8cb770262558027adbadbafde1.png)

**配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码：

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

+   **Execute step****：运行。如果上**一步“抓取条数”是40，OUTPUT 应该显示 2 Items。

### 步骤 3：Loop Over Items 节点 - 启动循环

**作用：** 这是我们实现多次爬取的“循环器”。

![](img/e1d464b1417cb816022e446ca96e4d8f.png)

1.  在 Code 节点之后，点击 + 号，添加 **Loop Over Items** 节点。

1.  **配置**：**不需要任何配置！** 直接关掉设置窗口。

> 🔍 关键知识点

> 新版N8N会提示你“可能不需要这个节点”，因为它默认会为多项输入自动循环。但我们必须保留它！ 因为在本工作流的最后（第6步），我们需要把数据线连回到这个节点上，形成一个“闭环”。

### 步骤 4：HTTP 节点 - 调用“极致了”API

**作用：** 在循环内部，根据 Set 节点的关键词和 Loop 节点的页码，真正去执行爬取。

![](img/1a891af8f1a032d5902422c7cdd0d1d8.png)

![](img/af53891d2cbd60f03008562652d19820.png)

1.  在 Loop Over Items 节点**之后**的 + 号上添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**: https://www.dajiala.com/fbmain/monitor/v3/kw_search

+   **Send Headers:****开启**

+   Specify Headers:Using Fields Below

+   **Name：****Content-Type**

+   **Value：**application/json

+   Body Content Type: JSON

+   **Specify Body**: Using JSON

+   **JSON**: **必须**切换到 **fx**** (Expression)** 模式。

+   **粘贴**以下代码：

1.  JSON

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

1.  ⚠️ **踩坑实录：****key**** vs ****token****，****String**** vs ****Number**

1.  “极致了”API V3版本要求使用 key 作为凭证，不是 token。

1.  page 是数字，它的 {{...}} 外面**不能**加双引号。

1.  **记得给“极致了”充钱！** 赠送的1块钱不够用，会报错 balance not enough。

+   **Execute step**：运行。OUTPUT 应该显示 1 Item，json 数据里包含一个 data 列表。

### 步骤 5：Code 节点 - 数据清洗与映射

**作用：** “极致了”API返回的字段名（如t_title）和飞书表格的列名（如标题）对不上，而且数据类型也不对（如read是字符串）。此节点用于“翻译”和“清洗”。

![](img/fb8c532f4f4857f1dc78bfca6b37ae4c.png)

1.  在 HTTP Request 节点之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 **1 Item**，json.data 里装着20篇清洗好的文章。

### 步骤 6：Feishu Lite 节点 - 批量写入表格

**作用：** 将上一步清洗好的20条数据，**一次性**（批量）写入飞书。

![](img/c6381dddb7a0e75c623eea1cda968ab9.png)

1.  在 Code (数据清洗) 节点之后添加 **Feishu Lite** 节点。

1.  **配置节点参数：**

+   Credentials (凭证)：选择你创建的 我的飞书机器人。

+   **Resource**: 多维表格

+   **Operation**: **新增记录** (Record: Batch Add)

+   **多维表格 Token**：fx 表达式输入 {{ $('Set').item.json['飞书表格Token'] }}(我这里是直接填的,都大差不差)

+   **多维表格 ID**：fx 表达式输入 {{ $('Set').item.json['飞书表格ID'] }}

+   请求体JSON (Request Body JSON)：

+   **必须**切换到 **fx**** (Expression)** 模式。

+   **粘贴**以下代码（这是最简洁的写法）：

+   JavaScript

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

> 🔍 关**键知识点：批量写入的秘诀**

+   **为什么这样能实现批量？** 因为我们在上一步（步骤5）的 Code 节点中，把数据构造成了 { json: { data: [ ...20篇文章... ] } } 这种格式。

![](img/4c0dfd9d871c9deb1986565eaf0b346f.png)

+   Feishu Lite 节点非常智能，当它在 fx 模式下拿到 { "data": $json.data } 时，它会识别出 $**json**.data 是一个数组，从而自动执行批量写入。

+   **好处：** **1次API调用**就写入20条数据，完美解决了“网络超时” (connection closed) 和“JSON转义”错误，效率极高。

### 步骤 7：闭合循环与运行

1.  最后，从 Feishu Lite** 节点**的输出点（右侧圆点）拉一根线，连接回 Loop Over Items 节点的输入点（左侧圆点）。

![](img/1acf31850140dabc4a4fbca45fdba4dd.png)

1.  **保存**工作流。

点击最下方的 【Execute workflow】！

去你的飞书表格看看，是不是40篇文章瞬间就进来了？

![](img/eb761a5626d57231a528c58b3e9abf48.png)

## 工作流（二）：确定选题+内容定位 (AI分析爆款潜力)

**本章目标：** 自动读取工作流（一）存入飞书的所有文章，然后让N8N“逐篇”把文**章喂**给AI，让AI分析每篇文章的爆款潜力、用户画像、核心关键词等，最后把分析结果更新回飞书表格对应的行。

![](img/b608372f9de891cda688775120cd523d.png)

### 步骤 1：Set 节点 - 配置中心

**作用：** 存放这个工作流需要用到的所有“钥匙”。

![](img/d31db2da3d97fd40978eb8526c2e6d8e.png)

**配置节点参数：**

+   **Fields to Set**：添加以下 4 个 String 字段：

+   **Name**: 阿里AIKey, **Value**: [粘贴你的阿里百炼AccessKey Secret]

+   **Name**: 飞书表格Token, **Value**: [粘贴你的表格Token]

+   **Name**: 飞书表格ID, **Value**: [粘贴你的表格ID]

+   **Execute step**：运行一次。

### 步骤 2：Feishu Lite 节点 - 读取所有文章

**作用：** 把我们之前存进飞书的所有文章（40条）一次性全部读出来。

![](img/e8fdba81a528e1abf7ba81eb2eb2652d.png)

**配置节点参数：**

+   **Credentials**：选择 我的飞书机器人。

+   **Resource**: 多维表格

+   **Operation**: **查询记录** (Record: List)

+   **多维表格 Token**：fx 表达式输入 {{ $json['表格token'] }}

+   **多维表格 ID**：fx 表达式输入 {{ $json['表格id'] }}

+   **请求体JSON (Body)**：

+   切换到 **fx**** (Expression)** 模式。

```
{
  &quot;page_size&quot;: 100
}
```

+   **Execute step****：运行。OUTP**UT 应该显示 40 Items (或你抓取的数量)。

### 步骤 3：Loop Over Items 节点 - 启动逐条处理

**作用：** 因为我们要对 40 篇文章**逐一**进行AI分析和数据更新，所以必须用循环节点。

![](img/11093fb875648de4ae4364a6745ea768.png)

1.  在 Feishu Lite 节点之后添加 **Loop Over Items** 节点。

1.  **配置**：**无需配置**，直接关闭窗口。

### 步骤 4：Code 节点 - 准备AI数据 (循环内)

**作用：** 在循环内部，提取**当前这一篇文章**的标题、正文等信息，并“打包”成一个字符串，准备发给AI。

![](img/54a7ea169eb9526153fc8195b4f203a2.png)

1.  在 Loop Over Items 节点**之后**的 + 号上添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码：

1.  JavaScript

```
const items = $input.all(); 
// 假设目标数组在 items[0].json.data.items 或者 items[0].json.fieldsArray
const arr = items[0].json?.data?.items ?? items[0].json?.fields ?? items.map(i =&gt; i.json);

// 将其序列化为字符串（漂亮格式，便于调试）
const str = JSON.stringify(arr, null, 2);

// 返回一个字段 stringified 供下游引用
return [{ json: { stringifiedArray: str } }];

```

+   **Execute step**：运行。OUTPUT 应为 1 Item。

### 步骤 5：HTTP 节点 - 调用AI进行分析 (循环内)

**作用：** 把上一步准备好的数据“喂”给AI，让AI分析。

![](img/3ee94c8e1e940f4c9f0eb3f41b3b3804.png)

![](img/103000b65e9551a2e5db3e7803376248.png)

1.  在 Code 节点之后添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**:https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

+   **Headers**:

+   Authorization: (表达式) Bearer {{ $('Edit Fields').item.json['alikey'] }}

+   **Body** (JSON, **fx**** (Expression)** 模式):

+   **粘贴**以下代码：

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
      &quot;content&quot;: &quot;你现在的任务是：给定一组数据包含 ID、标题、正文、发布时间、分类、点赞数等信息，分析爆款潜力、用户画像、文章目标、关键词。你的输出要求：为每条文章打一个 爆款评分（0–100，越高越容易成为爆款）。给出一句话的 爆款理由。 给出用户画像和文章目标。提取文章的核心关键词。输出格式：必须是一个 JSON ，字段为：{ 爆款指数: 0~100数字 , 爆款理由:&#x27;XXXXX&#x27;, 用户画像:&#x27;XXXX&#x27;,文章目标:&#x27;XXXX&#x27;,关键词:&#x27;XX XX XX&#x27; } 约束条件：只输出纯 JSON，不要解释文字。缺失信息时用合理缺省值（比如分数为 0，理由留空）。文章如下：&quot;
    },
 {
      &quot;role&quot;: &quot;user&quot;,
      &quot;content&quot;: {{ JSON.stringify($json.stringifiedArray)}}
}
  ]
}
```

+   **Execute step**：运行。这一步会稍慢。OUTPU**T应为** 1 Item是AI返回的JSON字符串。

### 步骤 6：Code 节点 - 解析并转义AI回复 (循环内)

**作用：** 这是我们踩过的“大坑”。AI返回的JSON字符串里可能包含特殊字符（比如 "），我们必须先JSON.parse解析它，然后再用escapeJSON“清洗”它，才能安全地写入飞书。

![](img/239430c0f2e21295d0d7ca91f2fb991a.png)

1.  在 HTTP Request 节点之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，包含 核心关键词、爆款指数 等5个字段。

### 步骤 7：Feishu Lite 节点 - 更新表格 (循环内)

**作用：** 将上一步解析好的AI数据，**更新**回飞书表格的**对应行**。

![](img/8166354cec4c27cba05a775313b2959b.png)

1.  在 Code (解析AI) 节点之后添加 **Feishu Lite** 节点。

1.  **配置节点参数：**

+   Credentials (凭证)：选择 我的飞书机器人。

+   **Operation**: **更新记录** (Record: Update)

+   **多维表格 Token**：fx 表达式 {{ $('Edit Fields').item.json['表格token'] }}

+   **多维表格 ID**：fx 表达式 {{ $('Edit Fields').item.json['表格id'] }}

+   记录 ID (Record ID)：fx 表达式{{ $('Loop Over Items').item.json.ID }}

+   **请求体JSON (Body)**：

+   **必须**切换到 **fx**** (Expression)** 模式。

+   **粘贴**以下代码（这是最安全、最高效的写法）：

+   JavaScript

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

### 步骤 8：闭合循环与运行

1.  最后，从 Feishu Lite** 节点**的输出点（右侧圆点）拉一根线，连接回 Loop Over Items 节点的输入点（左侧圆点）。

1.  **保存**工作流。

点击最下方的 【Execute workflow】！

这个流程会跑得比较慢（40篇文章大概需要5-10分钟）。你可以打开飞书表格，欣赏AI分析结果一行一行被填满的过程。

好的，我们继续！

---

## 工作流（三）：素材收集 (AI提取关键词 + 全网抓取)

**本章目标：**** 这**一步是“人工+AI”的协同。我们要手动从飞书里选一篇“爆款潜力股”，然后让N8N自动抽取出这篇文章的【核心关键词】，再用这些关键词去全网抓取新的、相关的资料和信息，存回飞书。

![](img/addb5fb16c55b810b862422310d00638.png)

首先，请你手动操作：

打开你的飞书多维表格，在跑完工作流（二）的数据里，选一篇你最想“洗稿”的文章。找到它最左侧的 ID（那一长串 rec... 开头的字符串），把它复制到你的小本本上。

![](img/281e491d5316dbc3a7925a9357f349ab.png)

（请新建一个空白工作流）

### 步骤 1：Set 节点 - 配置中心（带“人工选择”）

**作用：**** 配置这个流程需要**的所有Key，最关键的是，把你手动选择的文章ID填在这里。

![](img/e80ad7190a498361e635fab80a2f9adf.png)

**配置节点参数：**

+   **Fields to Set**：添加以下 4 个 String 字段：

+   **Name**: 飞书表格Token, **Value**: [粘贴你的表格Token]

+   **Name**: 飞书表格ID, **Value**: [粘贴你的表格ID]

+   **Name**: 选中文章ID, **Value**: **[粘贴你刚从飞书复制的那个 ****rec...**** ID]**

+   **Name**: 搜索接口key, **Value**: Bearer [粘贴你"秘塔搜索"的API Key]

+   **Execute step**：运行一次。

> 💡 Pro-Tip (格式提醒):

> 注意 搜索接口key 的值，Bearer 和你的Key之间必须有一个空格，这是秘塔API的认证规范。

### 步骤 2：Feishu Lite 节点 - 读取“种子文章”

**作用：** 根据上一步 Set 节点里指定的 选中文章ID，把这一行**所有**的数据都抓取出来。

![](img/20ab4cb1b8e01c5eeedfb960c2d82421.png)

**配置节点参数：**

+   **Credentials**：选择 我的飞书机器人。

+   **Operation**: 查询记录-通过记录ID

+   **多维表格 Token**：fx 表达式 {{ $json['飞书表格Token'] }}

+   **多维表格 ID**：fx 表达式 {{ $json['飞书表格ID'] }}

+   记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

+   **Execute step****：运行。OU**TPUT 应该显示 1 Item，json 数据里就是我们之前调试时看到的那个复杂的“事实”结构。

### 步骤 3：Code 节点 - 提取并拆分关键词

**作用：** 这就是我们刚才分析的，这个节点是“关键词提取器和拆分器”。

![](img/a7ec8a28ad6ed469397101877909db7c.png)

1.  在 Feishu Lite 节点之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下**我们最终调试好的**代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应该显示**多个 Items** (例如 3 Items 或 5 Items)，每一项都是 { "json": { "keyword": "..." } }。

### 步骤 4：Loop Over Items 节点 - 启动关键词循环

**作用：** 为上一步输出的**每一个**关键词，执行一次“搜索”操作。

![](img/4b487988d75489e11e53de0ad03457be.png)

1.  在 Code 节点之后添加 **Loop Over Items** 节点。

1.  **配置**：**无需配置**，直接关闭窗口。

1.  🔍 关键知识点

1.  这个节点是“分发”任务的。它还会提供一个 done（完成）分支，让我们可以在所有搜索都完成后，再进行“打包汇总”。

### 步骤 5：HTTP 节点 - 调用“秘塔搜索” (循环内)

**作用：** 在循环内部，拿当前关键词去全网搜索。

![](img/3e7fc10bd8568d616f38b49cb26cdf63.png)

![](img/6c76dc6d1588ebb3a9cd5e5baa327295.png)

1.  在 Loop Over Items 节点**之后**的 + 号上添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**: https://metaso.cn/api/v1/search

+   **Headers**: (使用 Using Fields Below 模式)

+   Authorization: (表达式) {{ $('Edit Fields').item.json['搜索接口key'] }}（前面set节点没有加Bearer就在这里加）

+   Accept: application/json

+   **Body**：

+   Body Content Type: JSON

+   **Specify Body**: Using JSON

+   **JSON**: 切换到 **Expression**模式。（**注意：** 用 **Expression**模式 + {{...}} 表达式是 N8N 的标准用法）。

+   **粘贴**以下（你提供的）代码：

+   JSON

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，json 数据里包含 webpages 数组（即搜索结果）。

![](img/9d791d0d75a161d4220229c92cb08ce8.png)

### 步骤 6：Code 节点 - 打包并清洗素材

**作用：**** 这是本工作流的“汇总”节点。**它会等待所有循环（步骤5）全部跑完，然后把所有搜索结果（content 或 summary）合并、清洗（去除URL和Markdown），并准备好更新飞书所需的所有ID。

![](img/26fd70e5daf9bd21697147aa4d9fae40.png)

1.  **在 ****Loop Over Items**** 节点之后**，点击 + 号，添加一个**新**的 **Code** 节点。

1.  **关键连线**：从 Loop Over Items 节点的**底部 ****done**** 输出点**，拉一根线到这个新 Code 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下（你优化的）代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 **1 Item**，包含 表格token、记录ID 和 合并内容。

### 步骤 7：Feishu Lite 节点 - 素材存回表格

**作用：** 将上一步“打包”好的 合并内容，**更新**回飞书表格中我们**选中的那一行**。

![](img/725136f160d486aec6a9e6aa19dcee30.png)

1.  在 Code_Packager 节点之后添加 **Feishu Lite** 节点。

1.  **配置节点参数：**

+   Credentials (凭证)：你的飞书机器人

+   **Operation**: **更新记录**

+   **多维表格 Token**：fx 表达式 {{ $json.表格token }}

+   **多维表格 ID**：fx 表达式 {{ $json.表格ID }}

+   记录 ID (Record ID)：fx 表达式 {{ $json.记录ID }}

+   **请求体JSON (Body)**：

+   **必须**切换到 **Expression** 模式。

+   **粘贴**以下代码：

+   JSON

```
{
  &quot;fields&quot;:{
  &quot;素材&quot;:{{ $json[&#x27;合并内容&#x27;].toJsonString() }}
  }
} 
```

1.  🔍 关键知识点 (我们踩过的大坑！)

+   为什么用 .toJsonString() ? 因为我们抓取的“素材”内容（$json.合并内容）里，很可能包含 " (双引号) 等特殊字符。

+   如果我们直接用 fx 模式下的 { "fie**lds**": { "素材": $json.合并内容 } }，飞书API可能会因为JSON格式错误而拒绝。

+   使用 **Expression**  模式 + {{** ..****. .t**oJsonString() }} 是最安全的方法，它能确保N8N把这个长字符串安全转义后再发送。

## 工作流（四）：AI 文章写作

**本章目标：** 自动读取飞书表格中**同一行**的所有材料（原文、AI分析、新素材），把它们合并成一个超级 Prompt”并喂给AI，让它生成一篇带HTML排版的新文章、新标题、以及图片提示词，最后存回飞书。

![](img/b5bd244828b10af08551a4c7bcf0bd78.png)

### 步骤 1：Set 节点 - 配置中心

**作用：** 配置本项目所需的所有Key和ID。

![](img/5c49d6bdc24a231985ad06d1e8bc5986.png)

**配置节点参数：**

+   **Fields to Set**：添加以下 4 个 String 字段：

+   **Name**: 阿里AIKey, **Value**: [粘贴你的阿里百炼AccessKey Secret]

+   **Name**: 飞书表格Token, **Value**: [粘贴你的表格Token]

+   **Name**: 飞书表格ID, **Value**: [粘贴你的表格ID]

+   **Name**: 选中文章ID, **Value**: [粘贴你一直在用的那个 rec... ID]

+   **Execute step**：运行一次。

### 步骤 2：Feishu Lite 节点 - 读取所有材料

**作用：** 把我们选中那一行**所有**的数据（原文、AI分析、新素材等）全部读取出来。

![](img/80ac9ec6f2ea4e2843ea6472532172eb.png)

**配置节点参数：**

+   **Credentials**：我的飞书机器人

+   **Operation**:**查询记录-通过记录ID**

+   **多维表格 Token**：fx 表达式 {{ $json['飞书表格Token'] }}

+   **多维表格 ID**：fx 表达式 {{ $json['飞书表格ID'] }}

+   记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

+   **Execute step****：运行。OU**TPUT 应该显示 1 Item。

### 步骤 3：Code 节点 - 组装超级 Prompt

**作用：** 我们将所有材料（原文、素材、AI分析）全部提取出来，然后将所有的内容合并成一个巨大的字符串，作为 Prompt 发给 AI。

![](img/f98e1231fdce3e1ab69faf2d2d7f199a.png)

1.  在 Feishu Lite 节点之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，data 字段里是所有内容合并后的长字符串。

### 步骤 4：HTTP 节点 - 调用AI进行写作

**作用：** 把上一步合并好的 Prompt "喂"给AI。

![](img/0532f1512b12ae488692a53710b533b3.png)

![](img/194928a37028c6ea5577c15a937f416e.png)

1.  在 Code 节点之后添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**: https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

+   **Headers**:

+   Authorization: (表达式) Bearer {{ $('Set').item.json['阿里AIKey'] }}

+   Content-Type: application/json

+   **Body** (JSON, **fx**** (Expression)** 模式):

+   **粘贴**以下代码：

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

+   **Execute step**：运行。**这一步会很慢**。OUTPUT json.choices[0].message.conte**nt **里是AI返回的包含 article_html 的JSON字符串。

> 🔍 关键知识点

> 如果你输入的内容带有/n  \\ 等但是但是导入下一个节点后无法实现,你可以尝试一下 在输入的变量后面添加.toJsonString()

![](img/b661fd88cf2fed0083e4623e133275b4.png)

![](img/2388a739ef34a137f5513e22076ccbff.png)

>

### 步骤 5：Code 节点 - 解析 AI 回复

**作用：** AI返回的是一个**字符串**（"{...}"），我们必须用 JSON.parse 把它转换成 N8N 能读取的**对象**（{...}）, 就是删除特殊符号更好看一点。

![](img/3ed34b02c722ea3704cd7fdb4dd73009.png)

1.  在 HTTP Request 节点之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码（这是您提供的正确版本）：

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，json 数据里包含了 htmlContent, content, PromptString 等字段。

### 步骤 6：Feishu Lite 节点 - 存回飞书

**作用：** 将 AI 写好的文章、标题、提示词存回飞书表格。

![](img/d748d39e8188771d2a066ef0916529e6.png)

1.  在 Code (解析AI) 节点之后添加 **Feishu Lite** 节点。

1.  **配置节点参数：**

+   Credentials (凭证)：我的飞书机器人

+   **Operation**: **更新记录** (Record: Update)

+   **多维表格 Token**：fx 表达式 **{{ $('Edit Fields').item.**json['飞书表格Token'] }}

+   **多维表格 ID**：fx 表达式 **{{ $('Edit Fields').it**em.json['飞书表格ID'] }}

+   记录 ID (R**ecord ID)：fx 表达式 {{ $(**'Edit Fields').item.json['选中文章ID'] }}

+   **请求体JSON (Body)**：

+   **必须**切换到**Expression**模式。

+   **粘贴**以下代码：

+   JSON

```
{&quot;fields&quot;:{
  &quot;html原创正文&quot;:{{ $json.htmlContent.toJsonString() }},
&quot;原创正文&quot;: {{ $json.content.toJsonString() }},
&quot;图片提示词&quot;:{{ $json.PromptString.toJsonString() }},
&quot;原创标题&quot;:{{ $json.title.toJsonString() }}
}}
```

1.  🔍 关键知识点 (我们踩过的大坑！)

+   **为什**么用 .toJsonString() ? 这是我们血泪的教训。AI生成的HTML或标题里一定包含 " 或 \n 等特殊字符。

+   如果你直接用 fx 模式下的 { "fields": { "原创正文"**: $json**.content } }，100%会报错（Expected ',' or '}'）。

+   .toJsonString() 是 N8N 的“安全转义”函数。它会把 <h1>"标题"</h1> 自动转义成 "<h1>\"标题\"</h1>"，确保JSON格式绝对正确。

---

## 工作流（五）：AI创作图片 (获取图床URL与封面ID)

**本章目标：** 这个工作流有点长，但逻辑很清晰。

![](img/fefbef2123769b65e251b13770c3b88c.png)

1.  读取飞书里的“图片提示词”（上一P-part AI生成的）。

1.  **循环****：为**每个提示词调用AI画图，下载图片，再上传到微信临时素材库，拿到图片URL。

1.  **循环后**：把所有“正文图片URL”打包。

1.  **循环后**：单独拿出第一张图，上传到微信**永久**素材库，拿到media_id（做封面）。

1.  把“正文图片URL列表”和“封面ID”存回飞书。

### 步骤 1：HTTP 节点 - 获取微信 Access Token

**作用：** 我们需要先获取一次微信 access_token，因为后续所有上传操作都需要它。

![](img/8c9693c857f969394fd491c621c353c6.png)

1.  在 Start 节点后，添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: GET

+   **替换黄色得部分，填你自己得**

```
https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid=微信AppID&amp;secret=微信AppSecret
```

+   **Execute step**：运行。OUTPUT 应该显示 1 Item，json 数据里包含 access_token。

> ⚠️ **踩坑警告：**

1.  这一步我们先不加 Set 节点。因为 Set 节点会**覆盖**掉 Start 节点的启动**数据**（在手动运行时），而我们下一步的 Set 节点需要读取这个 HTTP 节点的 access_token。

1.  确保你的 appid 和 secret 没填错，否则会报 40013 invalid appid 错误。

### 步骤 2：Set 节点 - 配置中心

**作用：** 配置本项目所需的所有Key和ID，并把上一步获取的 access_token 存起来。

![](img/826d0eada46388533d9090799429a6b0.png)

1.  在 HTTP Request** (获**取Toke**n) 节点之****后，添加一个 Set **节点。（请重命名为 Edit Fields，和教程保持一致）

1.  **配置节点参数：**

+   **Fields to Set**：添加以下 6 个 String 字段：

+   **Name**: 阿里AIKey, **Value**: [粘贴你的阿里百炼AccessKey Secret]

+   **Name**: 飞书表格Token, **Value**: [粘贴你的表格Token]

+   **Name**: 飞书表格ID, **Value**: [粘贴你的表格ID]

+   **Name**: 选中文章ID, **Value**: [粘贴你一直在用的那个 rec... ID]

+   **Name**: 微信accessToken (表达式 fx 模式), **Value**: {{ $json.access_token }} (从上一步 HTTP Request 节点抓取)

+   **Execute step**：运行一次。

### 步骤 3：Feishu Lite 节点 - 读取图片提示词

**作用：** 根据 选中文章ID，读取工作流（四）存入的【图片提示词】字段。

![](img/0cfaee24270995caeaa168a9ea114800.png)

**配置节点参数：**

+   **Operation**: **查询记录——通过记录ID**

+   **多维表格 Token**：fx 表达式 {{ $json['飞书表格Token'] }}

+   **多维表格 ID**：fx 表达式 {{ $json['飞书表格ID'] }}

+   记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

+   **Execute step****：运行。OU**TPUT 应该显示 1 Item。

### 步骤 4：Code 节点 - 拆分提示词

**作用：** 将飞书里那一个图片提示词里长字符串 "词1|词2|词3"，拆分成多个 Items，为循环做准备。

![](img/c1911f6dfca8fb87b3396bd55fb28cc8.png)

1.  在 Feishu Lite 节点之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码：

1.  JavaScript

```
const text = $input.first().json.data.records[0].fields[&quot;图片提示词&quot;][0].text

const parts = text.split(&quot;|&quot;);  // 按 | 分割

const result = parts.map(p =&gt; ({ prom: p.trim() }));

return result.map(r =&gt; ({ json: r }));

```

+   **Execute step**：运行。OUTPUT 应显示**多个 Items** (例如 3 Items)。

### 步骤 5：Loop Over Items 节点 - 启动图片循环

**作用：** 为上一步输出的**每一个**提示词，执行一次“AI作图 -> 下载 -> 上传”

![](img/ede6355771ce78120a10398f61bf5762.png)

+   在 Code 节点之后添加 **Loop Over Items** 节点。

+   **配置**：**无需配置**，直接关闭窗口。

---

(接下来的 步骤 6-9 都在循环内部)

### 步骤 6：HTTP 节点 - 调用AI生成图片 (循环内)

**作用：** 调用阿里通义万相，根据 prom 提示词生成图片。

![](img/b329537c470b3bc66c202784f23a44c8.png)

![](img/69a4b7c3703fe43daae3b02ab1691db0.png)

1.  在 Loop Over Items 节点**之后**的 + 号上添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**: https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation

+   **Headers**:

+   Authorization: (表达式) **Bearer {{ $('Edit Fields').ite**m.json['阿里AIKey'] }}

+   **Body** (JSON, **fx**** (Expression)** 模式):

+   JavaScript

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

+   **Execute step**：运行。OUTPUT 的 json.**output**.results[0].url 里是一个临时下载链接。

![](img/a183a162dc103d4f5d51f46fcc2b7aab.png)

### 步骤 7：HTTP 节点 - 下载图片 (循环内)

**作用：** 下载上一步AI生成的临时图片。

![](img/3f518dddc91f5eee446572a428ae4b7a.png)

1.  在 HTTP (AI作图) 节点之后添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: GET

+   **URL**: (表达式) **{**{ $json.output.choices[0].message.content[0].image }}

+   **Options** -> **Add Option** -> **Response** (响应):

+   **Response Format**：改为 **File**** (文件)**。

+   Put Output in Field：保持默认值 data 不变。

+   **Execute step**：运行。OUTPUT 应显示 [Data]。

### 步骤 8：HTTP 节点 - 上传至微信【临时】素材 (循环内)

**作用：** 将图片上传到微信 uploadimg 接口，获取**正文**能用的 http://mmbiz... 链接。

![](img/4dd39c8265a92e3cc54d83dc7c59127f.png)

1.  在 HTTP (下载图片) 节点之后添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**: (表达式)

```
https://api.weixin.qq.com/cgi-bin/media/uploadimg?access_token={{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;微信accessToken&#x27;] }}
```

+   **Body**：

+   Body Content Type: Form-Data (multipart/form-data)

+   **Parameter Type**: n8n Binary File

+   **Name**: media

+   Input Data Field Name: data (与步骤7对应)

+   **Execute step**：运行。OUTPUT 的 json 里会有一个**新**的 url 字段。

### 步骤 9：Code 节点 - 格式化URL+Prompt (循环内)

**作用：** 将“图片URL”和“提示词”**““粘””**在一起（例如 http://...url(提示词)），为工作流（六）的AI排版做准备。

![](img/fa07f6884a35229c8cc97330aee21197.png)

1.  在 HTTP (上传临时素材) 节点之后添加 **Code** 节点。（**重要：请将其重命名为 **Code_Image_Result）

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下（您优化的）代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，json.combinedResult 里是 http://...url(提示词)。

---

**(循环部分结束。接下来的步骤在**** Lo****op O****ver I**tems 的 done 分支上)

### 步骤 10：Code 节点 - 整合所有数据 (Done 分支)

**作用：** 这是**循环结束后的“总开关”**。它会收集循环中生成的所有 combinedResult用一个特殊的符号（比如 | ）把它们连接成一个长字符串，并把我们需要的 Token 和 ID 全部打包传给下一步。

![](img/c11ed1abe5899ffbf747bef117121a14.png)

1.  在 Loop Over Items 节点**之后**，点击 + 号，添加一个**新**的 **Code** 节点。（**请将其重命名为 ****Code_Packager**）

1.  **关键连线**：从 Loop Over Items 节点的**底部 ****done**** 输出点**，拉一根线到这个新 Code_Packager 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下（您优化的）代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，包含所有数据。

> 🔍 关键知识点

> N8Ncode节点得代码很多都是直接引用上一个节点输出，如果引用得节点跟被引用得节点很远得话，N8N可能就会忘记他就会保存，所以如果要保证成功率得情况下，你可以尽可能得将被引用的节点的值传输到引用的节点的上一个节点。

### 步骤 11：Code 节点 - 提取封面URL

**作用：**** 从“**打包”好的图片字符串中，提取出第一张图片的URL，准备用作封面。

![](img/50a784dc497c4424654f4cd794331f32.png)

1.  在 Code_Packager 节点之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Code**：粘贴以下代码：

1.  JavaScript

```
// 输入是一个对象，里面有 urls: &quot;url1|url2|url3...&quot;
const urls =$input.first().json.all_images_string;

// 拆分字符串
const arr = urls.split(&quot;|&quot;);

// 返回第一个链接
return [{ firstUrl: arr[0] }];
```

+   **Execute step****：运**行。OUTPUT 会在原有数据基础上，新增一个 cover_image_url 字段。

### 步骤 12：HTTP 节点 - 下载封面图片

**作用：** 下载这张封面图（和步骤7一样）。

![](img/e7a875f501b5f9a2ad18c5068fd7feb0.png)

1.  在 Code (提取封面URL) 之后添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: GET

+   **URL**: (表达式) {{ $json.firstUrl }}

+   **Options** -> **Response**:

+   **Response Format**：改为 **File**** (文件)**。

+   Put Output in Field：data。

+   **Execute step**：运行。OUTPUT 应显示 [Data]。

### 步骤 13：Code 节点 - 修改图片名 (踩坑点)

**作用：** 微信的永久素材接口需要文件名后缀，而下载的 data 可能没有。

![](img/ac9fdb816dbad3704e5b3279fbccffd3.png)

1.  在 HTTP (下载封面) 之后添加 **Code** 节点。

1.  **配置节点参数：**

+   **Code**：粘贴以下代码：

1.  JavaScript

```
// 改掉 binary 文件的 fileName
for (const item of items) {
  if (item.binary &amp;&amp; item.binary.data) {
    item.binary.data.fileName = &quot;cover.png&quot;; // 改成你想要的名字
  }
}
return items;
```

+   **Execute step**：运行。

### 步骤 14：HTTP 节点 - 上传至微信【永久】素材 (获取封面ID)

**作用：** 将封面图上传到微信 add_material 接口，获取**封面 ****media_id**。

![](img/e1b7e8cf89f80a401c17950f12f4e2fb.png)

1.  在 Code (改图片名) 之后添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**: (表达式)

```
https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={{ $(&#x27;Code in JavaScript2&#x27;).item.json.accessToken }}&amp;type=image
```

+   **Body**：(和步骤8一样的配置)

+   Body Content Type: Form-Data (multipart/form-data)

+   **Parameter Type**: n8n Binary File

+   **Name**: media

+   Input Data Field Name: data

+   **Execute step**：运行。OUTPUT 的 json.data 里是一个**字符串**，里面包含 media_id。

### 步骤 15：Code 节点 - 最终数据整合

**作用：** 解析上一步的JSON**字符串**，并把所有需要的数据（media_id 和 all_images_string）打包。

1.  在 HTTP (上传封面) 之后添加 **Code** 节点。

![](img/e024c1c25645d65f8d3e90dbd1570ad9.png)

1.  **配置节点参数：**

+   **Code**：粘贴以下（我们调试好的）代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，包含所有最终ID和数据。

### 步骤 16：Feishu Lite 节点 - 更新最终记录

**作用：** 把“封面ID”和“正文图片路径”一次性更新回飞书表格。

![](img/717f47cd48c72ddf985091bd449e3473.png)

1.  在 Code (最终数据整合) 之后添加 **Feishu Lite** 节点。

1.  **配置节点参数：**

+   **Operation**: **更新记录** (Record: Update)

+   **多维表格 Token**：fx 表达式 {{ $json.tableToken }}

+   **多维表格 ID**：fx 表达式 {{ $json.tableID }}

+   记录 ID (Record ID)：fx 表达式 {{ $json.selectedID }}

+   **请求体JSON (Body)**：

+   fx (Expression) 模式。

+   **粘贴**以下代码：

+   JavaScript

```
{&quot;fields&quot;:{
&quot;封面ID&quot;:&quot;{{ $json.media_id }}&quot;,
&quot;图片&quot;:&quot;{{ $json.all_images_string }}&quot;
}}
```

+   **Execute step**：运行。

---

**恭喜！** 工作流（五）这个最难啃的骨头完成了！

请您**打开飞书表格**，检查您选中的那一行，封面ID 和 正文图片路径** 这**两列是不是被填满了？如果OK，我们就剩最后一步——发布了。

![](img/37e7df1d5b5feeb95d6966bb338b3461.png)

好的，我们来完成这最后、也是最爽的一步！

---

## 工作流（六）：AI排版与存入草稿

**本章目标：** 这是“临门一脚”。我们将读取AI生成的文章HTML、图片列表、封面ID，然后让AI做最后一次“智能排版”（把图片插到文章里），最后自动存入你的微信公众号草稿箱。

![](img/e27c40e9eba50be6d4aee4601e6d02ae.png)

### 步骤 1：Set 节点 - 总配置中心

**作用：** 存放这个工作流需要用到的**所有**“钥匙”。

![](img/cb4c3068a97fd7cc7447d6a06f234b45.png)

**配置节点参数：**

+   **Fields to Set**：添加以下 6 个 String 字段：

+   **Name**: 阿里AIKey, **Value**: [粘贴你的阿里百炼AccessKey Secret]

+   **Name**: 飞书表格Token, **Value**: [粘贴你的表格Token]

+   **Name**: 飞书表格ID, **Value**: [粘贴你的表格ID]

+   **Name**: 选中文章ID, **Value**: [粘贴你一直在用的那个 rec... ID]

+   **Name**: 微信AppID, **Value**: [粘贴你的微信AppID]

+   **Name**: 微信AppSecret, **Value**: [粘贴你的微信AppSecret]

+   **Execute step**：运行一次。

### 步骤 2：Feishu Lite 节点 - 读取所有最终材料

**作用：** 将我们前几个工作流存入飞书的**所有成果**（html原创正文, 图片, 封面ID, 原创标题等）一次性全部读取出来。

![](img/12baf59485118386282ebe703a120a78.png)

**配置节点参数：**

+   **Credentials**：我的飞书机器人

+   **Operation**:**查询记录——通过记录ID**

+   **多维表格 Token**：fx 表达式 {{ $json['飞书表格Token'] }}

+   **多维表格 ID**：fx 表达式 {{ $json['飞书表格ID'] }}

+   记录 ID (Record ID)：fx 表达式 {{ $json['选中文章ID'] }}

+   **Execute step****：运行。OU**TPUT 应该显示 1 Item，json 数据里就是我们之前调试时看到的那个复杂的“事实”结构。

### 步骤 3： Code 节点 - 预处理图片字段

**作用：** 它任务是把飞书的**多行文本的交错数**组，转换成一**个干净的、用 | 分隔**的字符串，同时把所有其他 fields 数据原封不动地传下去。

![](img/0aa00ecb9ff34958f7035ecf0e493dbf.png)

1.  在 Feishu Lite (步骤2) 节点之后，点击 + 号，添加一个 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应该显示 1 Item，json 数据里同时包含 fields 对象和 imageString 字符串。

###  步骤 4：Code 节点 - 提取并解析数据 (喂给AI)

**作用：** 这个节点而是连接上一步的 Code节点。它负责从 fields 和 imageString 中提取所有AI排版需要的材料。

![](img/6cd6a0384a705f7af44dd6d68d0f8807.png)

1.  在 Code 节点之后，点击 + 号，添加 **Code** 节点。

1.  **配置节点参数：**

+   **Language**: JavaScript

+   **Code**：粘贴以下的代码：

1.  JavaScript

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

+   **Execute step**：运行。OUTPUT 应为 1 Item，json 数据里包含了 articleHtml, articleTitle, coverMediaId, 和 imageListForAI。

1.  🔍 小**知识**

+   不知道是飞书节点修改了，还是n8n返回的时候自动处理了，导致本来输入进去的是一个字符串，但是因为输入的整齐有规范就自动的将一个大的字符串分开成链接是链接，文字是文字。

### 步骤 5：HTTP 节点 - 调用 AI 进行最终排版

**作用：** 把文章HTML和图片列表（JSON字符串）发给AI，让AI把图片智能地插入文章。

1.  在 Code 节点之后添加 **HTTP Request** 节点。

![](img/6f1555c60fb483c0e74482401ebbe837.png)

![](img/fb07532092d7d91ff7ed72ba6c7f69b8.png)

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**:**h**ttps://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

+   **Headers**:

+   Authorization: (表达式) **Bearer {{ $('Edit Fields').ite**m.json['阿里AIKey'] }}

+   **Body** (JSON, **fx**** (Expression)** 模式):

+   **粘贴**以下代码：

1.  JavaScript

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

+   **Execute step**：运行。**这一步会很慢**。

+   **预期结果**：OUTPUT 的 json.choices[0].message.content 里是AI返回的包含最终HTML的JSON字符串。

![](img/7a6cc3e1f76a91124faa51493f0bae59.png)

> ⚠️ 踩坑警告：

> 如果这一步报错 Unexpected token '<', "<!DOCTYPE "... is not valid JSON，说明你的 Code 节点（步骤3）拼接的 Prompt 太长了，超过了AI模型的限制。你需要回到步骤3的Code节点，对 content 和 materials 字符串进行截断（例如 content.substring(0, 3000)）。

### 步骤 5：HTTP 节点 - 获取微信 Access Token

**作用：** 微信的 access_token** **只有2小时有效期，我们必须在发布草稿前，重新获取一个最新的。

![](img/09f7c2f3b43409ffb394d33c4e41a110.png)

1.  在  **HTTP Request** 节点**之后**，点击 + 号，添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: GET

+   **URL**: (fx 表达式模式)

```
https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid={{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;微信AppID&#x27;] }}&amp;secret={{ $(&#x27;Edit Fields&#x27;).item.json[&#x27;微信AppSecret&#x27;] }}
```

+   **Execute step**：运行。OUTPUT 应该显示 1** **Item，json 数据里包含新的 access_token。

### 步骤 6：HTTP 节点 - 上传文章至微信公众号草稿

**作用：** **最后一步！** 将所有材料组合，发布到公众号草稿箱。

![](img/47370f6325e7f269a2c638ab7936a252.png)

1.  在 HTTP_Get_Token 节点**之后**，点击 + 号，添加 **HTTP Request** 节点。

1.  **配置节点参数：**

+   **Method**: POST

+   **URL**: (表达式)

```
https://api.weixin.qq.com/cgi-bin/draft/add?access_token={{ $json.access_token }}
```

+   **Body**：

+   Body Content Type: JSON

+   **Specify Body**: Using JSON

+   **JSON**: **必须**切换到 **Fixed** 模式。

+   **粘贴**以下代码：

+   JSON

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

1.  🔍 关键知识点 (我们踩过最大的坑！)

+   **为什么 ****content**** 这一行这么复杂？**

1.  $('HTTP_AI_L**ayo**ut')...content：这是AI返回的JSON字符串 ( "{...}" )。

1.  JSON.parse(...)：我们先把它解析成一个**对象** ( {...} )。

1.  .article_html：我们从对象里提取出**真正**的HTML内容（<h1>...）。

1.  **.toJsonString()**：**【神来之笔】**！我们用这个函数把HTML内容**安全地转义**（把 " 转成 \"），这**100%** 避免了我们之前遇到的 invalid JSON 错误！

---

运行成功后，**立刻登录你的微信公众号后台**，在【草稿箱】里看看，是不是已经有一篇AI全自动为你写好、配好图、排好版、加好封面的文章在等你了！

![](img/76052c1168db454717004611fee0b917.png)

![](img/b47be242d24d2cafd4caa9660b299278.png)

---

# Coze 自动化实战篇

在上一篇 N8N 的实战中，我们体验到了 Docker + 社区节点的强大与灵活。现在，让我们换上“官方正版”、“开箱即用”的 Coze，来 1:1 复现相同的工作流。

## 工作流（一）：选题灵感库 (爬取同行爆款)

**本章目标：** 搭建一个工作流，实现“输入关键词 -> 自动爬取 N 篇公众号文章 -> 自动存入飞书多维表格”。

![](img/8c2b4437651b4a00bf109323e9377bf1.png)

🔍 关键对比：N8N vs Coze (节点设计)

> 在 N8N 中，我们实现这个目标只用了** 6 个**节点。而在 Coze 中，要实**现完全相同**的功能，我数了一下，足足用了 9 个节点！

> 为什么会这样？

> 这不是 Bug，而是设计理念的差异。Coze 要求每一步的数据转换都必须“显式”完成。

+   **例如：** N8N 的 HTTP 节点会自动解析 JSON。而 **Co**ze 返回的只是“原始数据”，你必须手动添加 文本处理 和 代码 节点去解析（Parse）它、转换（Transform）它，最后再加载（Load）它。

> 这**种“ETL” **(Extract-Transform-Load) 流程虽然繁琐，但也让每一步的数据状态都变得绝对清晰和可控。

---

### 步骤 1：开始 节点 - 定义全局变量

这是整个工作流的“总开关”。Coze 会在启动时要求你手动输入这些值。

![](img/3b4ca25a5a3af383597990ef252fd397.png)

1.  点击【开始】节点。

1.  在右侧的【变量】中，点击【添加】，添加以下 3 个变量：

+   **Name:** guanjianchi关键词 (String)

+   **Name:** **zhuaqutiaoshu**抓取条数 (Number)

+   **Name:** jizhileapi极致了API (String)

### 步骤 2：代码 节点 - 计算循环页数

**作用：** “极致了”API 一次只爬 20 条。此节点用于计算总页数（例如：40 / 20 = 2页）。

![](img/83c5934c54a23b9247fc30520a0fe765.png)

1.  在 开始 节点后，添加一个【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 开始-**zhuaqutiaoshu**

1.  **Code (代码)：**

+   语言选择 **Python**。

+   粘贴以下代码：

+   Python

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

1.  **Output (输出变量)：** Coze 会自动识别代码中的 result。

### 步骤 3：循环 节点 - 启动循环

**作用：** 根据上一步 result 输出的数量，执行 多少 次循环。

![](img/7d27115b59d0a1686635b9d14e956b7d.png)

1.  在 代码 节点后，添加一个【循环】节点。

1.  Loop Type (循环类型)： 选择 指定循环次数。

1.  **Input (输入变量)：**

+   循环次数: 引用 代码-result

### **步骤 4：代**码 节点 - 准备循环内变量(循环内部)

**作用：** 准备循环内部需要的所有变量，喂给下一步的 HTTP 节点。

![](img/b1d84da74c496cdcdb63647acbce16d0.png)

1.  在 循环 节点内部（拖入循环框内），添加一个【代码】节点。

1.  **Input (输入变量)：**

+   guanjianchi: 引用 开始-guanjianchi

+   jizhileapi: 引用 开始-jizhileapi

+   index: 引用 循环.index (这是循环的当前次数，0, 1, 2...)

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** guanjianchi, jizhileapi, index

### 步骤 5：HTTP 节点 - 调用“极致了”API

**作用：** 在循环内部，真正执行爬取。

![](img/c8e011cfd9ffb9e3ee87e18aafc31d34.png)

💡 专**家经验 (Coze 作用域)**

> **这是 Coze** 的一个重要机制：“作用域隔离”。

> http请求节点在循环 节点内部默认**无法**直接访问 **循环体**以外的 节点的变量。

> **正确做法：** 必须用一个 **代码** 节点或者是**文本处理**节点，将“循环外”的变量（如 start.关键词）和“循环内”的变量（如 loop.index）**“组装”后** 才能被引用。

1.  在 代码 节点（步骤4）之后，添加一个【HTTP】节点。

1.  **Method:** POST

1.  **URL:** https://www.dajiala.com/fbmain/monitor/v3/kw_search

1.  **Body (JSON):**

1.  点击请求体右边的Edit JSON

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

> 🔍 关键知识点：Coze 的“显式”数据转换 (踩坑实录)

> 这里是 N8N 和 Coze 最大的区别点。在 N8N 中，HTTP 节点会自动解析 JSON。

> 但在 Coze，HTTP 节点返回的 body 是一个“原始对象”。“它表面上是字符串，事实上它不是”。

> 最好的方法就是在HTTP后面插入一个 文本处理 节点作为“过渡”，将 HTTP 输出的“原始对象”转换成“真正的、可供代码处理的字符串”，这样会稳定一点。

### 步骤 6：代码 节点 - 解析与提取 (踩坑点 2)

**作用：** 将http节点输出的body的内容转换成正确的格式和输出参数。

![](img/7534adadaaeda8a4c212d6c6842650fe.png)

1.  在 http 节点后，添加【代码】节点。

1.  **Input (输入变量)：**

+   **input**: 引用** HTTP请求·body**

1.  **Code (代码)：** (Python)

1.  Python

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

> **小技巧：**

> 如果你的代码节点的代码输出后需要设置很多输出参数，不需要手动输入，我们只需要先运行下

![](img/be0e6da92c702476e4696c2068855c7a.png)

> 点击右边的代码输出，然后点击同步输出，他就会自动的将定义好的输出参数添加好了。

![](img/ab7465ed4020de63b03e11b93678c249.png)

### 步骤 7：代码 节点 - 转换飞书格式 (踩坑点 3)

**作用：** 将数据进行清洗，将字符串里的特殊字符转换成反斜杠、双引号、换行符、回车符、制表符，适配JSON格式。

![](img/424ea4d85ba7e0f91023b6985d32773c.png)

1.  在 代码 节点（步骤7）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 代码_1.items

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：**formatted_data

### 步骤 8：代码 节点 - 转换飞书格式 (踩坑点 3)

**作用：** 将清洗好的数据，转换成飞书“新增多条记录”API 所需的 records 格式。

![](img/c738d396636a59a3afa373f887b415ed.png)

1.  在 代码 节点（步骤7）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 代码_7.formatted_data

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：****records**

### 步骤 9：飞书 节点 - 新增多条记录

**作用：** 终于...把数据存进飞书。

![](img/c9872921e602350c32d1a844f88e67c3.png)

1.  在 代码 节点（步骤8）后，添加【飞书】插件节点。

1.  **app_token:** [填写你的飞书表格 url]

1.  **records:** 引用 代码_8.records。

**(循环结束)**

### 步骤 10：结束 节点

无需配置。

## 工作流（二）：确定选题+内容定位 (AI分析爆款潜力)

**本章目标：** 自动读取工作流（一）存入飞书的所有文章，然后让 Coze“逐篇”把文章喂给 AI，让 AI 分析每篇文章的爆款潜力、用户画像等，最后把分析结果更新回飞书表格对应的行。

![](img/94c96b0f05676072ff84b436cb222a9b.png)

### 步骤 1：开始 节点 - 配置中心

**作用：** 存放这个工作流需要用到的所有“钥匙”。

![](img/3ef24bd368844cc2fc9afe36b7db43ce.png)

1.  点击【开始】节点。

1.  在右侧的【变量】中，添加以下 2 个变量：

+   **Name:** feishu_url (String)  飞书UIL

+   **Name:** aliyunkey (String)阿里云apikey

### 步骤 2：飞书 节点 - 查询所有记录

**作用：** 把我们之前存进飞书的所有文章（40条）一次性全部读出来。

![](img/79676490800f1270c095c6d073c292fb.png)

1.  在 开始 节点后，添加一个【飞书】插件节点。

1.  **app_token:** 引用 start.feishuurl。

🔍 关键知识点 (Coze vs N8N)

> 在 N8N 中，我们需要手动从 URL 中提取 Token 和 ID。

> Coze 的飞书插件在这里做了一点小优化：它允许你直接在 app_token 里填入完整的飞书表格 URL（即您视频中提到的feishu_url），它会自动帮你解析出 Token。

### 步骤 3：循环 节点 - 启动逐条处理

**作用：** 因为我们要对 40 篇文章逐一进行AI分析和数据更新，所以必须用循环节点。

![](img/6e78510e98ab17cbb2b12561dc177c34.png)

1.  在 飞书 节点后，添加一个【循环】节点。

1.  Loop Type (循环类型)： 选择 For（使用数组循环）。

1.  Array (循环数组)：input 引用上一步 search_record.items

### 步骤 4：HTTP 节点 - 调用AI进行分析 (循环内)

**作用：** 把当前循环的这一篇文章“喂”给AI，让AI分析。

![](img/9f80fa14b1674c437c7b07ef28fe3016.png)

1.  在 循环 节点内部，添加一个【HTTP】节点。

1.  **Method:** POST

1.  **URL:** https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

1.  **Headers (请求头):**

+   Authorization: start.aliyunkey

> **有朋友问:**不是说需要用代码节点或者文本处理节点存储一下循环体外面的值吗,为什么这里不用?

> **回答**:只有请求体需要这么做,因为他需要代码进行传输,其他的比如请求头他就是正常可以访问的!

1.  **Body (JSON):**

1.  JSON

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

这里请求体用的是循环里面的值,所以可以直接用。

### 步骤 5：文本处理 节点 - “净化”AI的回复 (循环内)

**作用：** 将 HTTP 节点返回的 AI 回复（您视频中提到的“非常大的痛点”），强制转换成“真·字符串”。

![](img/ed39722b5e23e6aa3ac747ce63c65f1a.png)

1.  在 HTTP 节点（步骤4）之后，添加一个【文本处理】节点。

1.  **Input (输入变量)：**

+   string1: 引用 http.body

1.  Template (字符串拼接)：

+   填入 {{String1}}

1.  **Output (输出变量)：** output (一个“净化”过的、真正的字符串)

### 步骤 6：代码 节点 - 解析AI回复 (循环内)

**作用：** 将“净化”后的字符串解析为 JSON，并提取 AI 分析的核心结果。

![](img/3476405c88fbc19920e17b654a882dcd.png)

1.  在 文本处理 节点后，添加【代码】节点。

1.  **Input (输入变量)：** input: 引用 text_processing_1.output

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** extracted_data (一个包含“爆款指数”、“用户画像”等信息的 JSON 的对象类型)

### 步骤 7：代码 节点 - 转换飞书更新格式 (循环内)

**作用：** 将上一步 AI 的分析结果，转换成飞书“更新记录”API 所需的格式。

![](img/77a6f74ac0b653dcdaec86f33e8013e9.png)

1.  在 代码 节点（步骤6）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   extracted_data: 引用 code_1.extracted_data

+   record_id: 引用 循环.record_id (这**非常重要**，我们必须知道要更新哪一行)

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** records

### 步骤 8：飞书 节点 - 更新表格 (循环内)

**作用：** 将 AI 分析结果写回飞书表格的对应行。

![](img/1eaa486a793fa3195db70abe91ac6d4e.png)

1.  在 代码 节点（步骤7）后，添加【飞书】插件节点。

1.  **app_token:** 引用 start.feishuurl。

1.  **records:** 引用 代码_8.records。

**(循环结束)**

### 步骤 9：结束 节点

## 工作流（三）：素材收集 (AI提取关键词 + 全网抓取)

**本章目标：** 自动读取飞书表格中“AI分析”好的【核心关键词】，然后“逐个”将关键词抛给“秘塔搜索”API抓取全网资料，最后将所有抓取到的新素材汇总，存回飞书表格的对应行。

![](img/03a1b83eaf99738c03738c7189cb5a01.png)

### 💡 本章核心：Coze 最大的“绕路” (N8N vs Coze)

在 N8N 中，我们有一个 **Feishu Lite** 节点，它有一个“**查询记录-通过记录ID**” (Get Record by ID) 的功能。我们输入 ID，它就返回数据，干净利落。

**但 Coze 没有这个功能。**

**愤怒吐槽**：“（Coze）官方插件...是没有这个功能的...你必须得多做很多很多步！”

**在 **Coze 中，为了实现 N8N**“一个节点”的**功能，我们必须手动搭建一个由 5 个节点组成的“自定义查询功能”：

1.  HTTP 节点: 手动获取飞书 access_token。

1.  代码 节点: 提取 token 并从 URL 解析 app_token 和 table_id。

1.  文本处理 节点: 手动拼接飞书 API 的 GET 请求网址。

1.  HTTP 节点: 手动发起 GET 请求，去“模拟”N8N的查询。

1.  文本处理 节点: “净化”上面 HTTP 节点返回的“伪字符串”。

1.  代码 节点: 真正解析出我们想要的数据。

这“6步”才**等于** N8N 的“1步”。

这个流程虽然极其繁琐，但它完美地展示了 Coze“一切皆需显式定义”的底层逻辑。我们开始吧。

---

### 步骤 1：开始 节点 - 配置中心

**作用：** 存放本项目所需的所有 Key 和 ID。

![](img/71384448abf99dfc9de128b16337e11c.png)

1.  创建一个新工作流。

1.  点击【开始】节点，添加 5 个变量：

+   APP_ID(String) (飞书ID)

+   APP_SECRET (String) (飞书Secret)

+   feishu_url (String) (飞书多维表格的完整网址)

+   record_id (String) (即 选中文章ID，例如 recxxxxx)

+   MITAKEY (String) (秘塔Key)

---

### 模块一：手动搭建“飞书查询”功能 (步骤 2 - 7)

---

### 步骤 2：HTTP 节点 - 获取飞书 Access Token

**作用：** Coze 的飞书插件没有“查询”功能，我们必须手动调用飞书 API，而第一步就是获取 tenant_access_token。

![](img/65bea1c143a28ce012a538425bee827e.png)

1.  在 开始 节点后，添加【HTTP】节点。

1.  **Method:** POST

1.  **URL:** https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal

1.  **Body (JSON):**

1.  JSON

```
{
  &quot;app_id&quot;: &quot;{{block_output_100001.app_id}}&quot;,
  &quot;app_secret&quot;: &quot;{{block_output_100001.app_secret}}&quot;
}
```

### 步骤 3：代码 节点 - 提取 Token 并解析 URL

**作用：** 提取上一步获取的 tenant_access_token，并从 飞书URL 中解析出 app_token 和 table_id。

![](img/9ec9e65a386d6be558046d08bb20e9c6.png)

1.  在 HTTP 节点后，添加【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 http.body

+   url: 引用 start.feishu_url

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** access_token, app_token, table_id

### 步骤 4：文本处理 节点 - 组装“查询”URL

**作用：** 手动拼接出飞书“获取单条记录”的 API 网址。

![](img/15732989a42911998d9f0745855c61f6.png)

1.  在 代码 节点后，添加【文本处理】节点。

1.  **Input (输入变量)：**

+   string1: 引用 代码_1.app_token

+   string2: 引用 代码_1.table_id

+   string3: 引用 start.records_id

1.  Template (字符串拼接)： (这行是精髓)

```
https://open.feishu.cn/open-apis/bitable/v1/apps/{{String1}}/tables/{{String2}}/records/{{String3}}
```

1.  **Output (输出变量)：** output (一个完整的 API URL)

### 步骤 5：HTTP 节点 - “手动”查询飞书记录

**作用：** 执行上一步拼接好的 URL，真正去查询数据。

![](img/593d4c8ffa747db88ab96e6c63195a96.png)

1.  在 文本处理 节点后，添加【HTTP】节点。

1.  **Method:** GET

1.  **URL:** 引用 {文本处理·output}

1.  **Headers (请求头):** (**必须**加)

+   Authorization: Bearer {{代码_1.tenant_access_token}}

### 步骤 6：文本处理 节点 - “净化”飞书回复 (标准流程)

**作用：** 我们又拿到了一个“伪字符串”，老规矩，用 文本处理 净化它。

![](img/65ac660559b7708925619955753b196d.png)

1.  在 HTTP 节点（步骤5）后，添加【文本处理】节点。

1.  **Input (输入变量)：** String1: 引用 http_1.body

1.  Template (字符串拼接)： {{String1}}

1.  **Output (输出变量)：** output

### 步骤 7：代码 节点 - 提取“核心关键词”

**作用：** 从“净化”过的字符串中，解析出AI分析的【核心关键词】字段，并把它按空格（或逗号）拆分成数组，为循环做准备。

![](img/51b12fed4659e904434be0240d2cc8ea.png)

1.  在 文本处理 节点（步骤6）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 文本处理_1.output

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** keywords (一个包含所有关键词的数组，例如 ['AI', '自动化'])

---

### 模块二：循环抓取素材 (步骤 8 - 14)

---

### 步骤 8：循环 节点 - 启动关键词循环

**作用：** 为上一步输出的每一个关键词，执行一次“搜索”操作。

![](img/5a3629cb352edf3816dacf6927a9fa80.png)

1.  在 代码 节点（步骤7）后，添加一个【循环】节点。

1.  Loop Type (循环类型)： For (使用数组循环)。

1.  **Array (循环数组)：** **input**引用 代码.keywords。

---

**(循环内部)**

### 步骤 9：文本处理 节点 - 准备循环内变量 (标准流程)

**作用：** 按照“作用域隔离”的最佳实践，把“循环外”的 秘塔Key 和“循环内”的 loop.item (当前关键词) 组装起来。

![](img/271c0eabcd71f6ee92da6708058e73b5.png)

1.  在 循环 节点内部，添加【文本处理】节点。

1.  **Input (输入变量)：**

+   String1: 引用 循环.input

1.  Template (字符串拼接)： {{String1}} (这一步主要是为了让 loop.input 成为一个明确的输出 output)

1.  **Output (输出变量)：** output (即当前关键词)

### 步骤 10：HTTP 节点 - 调用“秘塔搜索” (循环内)

**作用：** 拿当前关键词去全网搜索。

![](img/df4c5e53525f10254638524e2b9b9128.png)

1.  在 文本处理 节点（步骤9）后，添加【HTTP】节点。

1.  **Method:** POST

1.  **URL:** https://metaso.cn/api/v1/search

1.  **Headers (请求头):** (根据您视频稿整理)

+   Authorization: start.mitaKey

+   Accept: application/json

1.  **Body (JSON):**

1.  JSON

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

### 步骤 11：循环 节点 - 配置输出

**作用：** 汇总循环中每一次 HTTP 搜索返回的 body，形成一个列表。

![](img/c18193a88b898d6bc72284d9eaa1591d.png)

1.  点击 循环 节点（步骤8）。

1.  在右侧的【Output】(输出) 中，点击【添加】。

1.  **Name (变量名)：** body_list

1.  **Value (变量值)：** 引用 http_3.body (即秘塔搜索的结果)。

### 步骤 12：代码 节点 - 汇总所有素材 (循环后)

**作用：** 将上一步 body_list（一个包含多次搜索结果的列表）合并成一个统一的、干净的长字符串，用于存回飞书。

![](img/cb24ea1bb44b1f27bc042e99dd9e304f.png)

1.  在 循环 节点**之后**，添加【代码】节点。

1.  **Input (输入变量)：** input: 引用 循环.body_list

1.  **Code (代码)：** (Python)

1.  Python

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

**output（输出变量）： **combined_content

### 步骤 13：代码 节点 - 转换飞书更新格式 (循环后)

**作用：** 将汇总好的“新素材”和“文章ID”打包成飞书更新 API 需要的格式。

1.  在 代码 节点（步骤12）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   extracted_data: 引用 代码_2.combined_content

+   record_id: 引用 start.选records_id

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** records

### 步骤 14：飞书 节点 - 素材存回表格 (循环后)

**作用：** 将新素材存回飞书。

![](img/3ae99c6848ffad89636e1fff858ab8d7.png)

1.  在 代码 节点（步骤13）后，添加【飞书】插件节点。

1.  **app_token:** 引用 start.feishu_url。

1.  **records:** 引用 code_8.records。

### 步骤 15：结束 节点

无需配置。

---

## 工作流（四）：AI 文章写作

**本章目标：** 自动读取飞书表格中同一行的所有材料（原文、AI分析、新素材），把它们合并成一个“超级 Prompt”并喂给AI，让它生成一篇带 HTML 排版的新文章、新标题、以及图片提示词，最后存回飞书。

### 💡 专家经验 (Coze 的局限性)

**是的**，你没看错。在这个工作流里，我们必须把 工作流（三） 里面那个“手动查询飞书”的 6 步流程（HT**TP -> 代码 -**> 文本处理 -> HTTP -> 文本处理 -> 代码）原封不动地再做一遍！

为什么？

Coze 的工作流之间是隔离的，工作流（三） 获取的 access_token 无法传递给 工作流（四） 使用。

这导致我们**每当**需要“按 ID 查询”时，就必须重复这个繁琐的流程。N8N 可以将 access_token 存为全局变量，但 Coze 不行。这是 Coze 在“重度使用”时的一个明显短板。

---

### 步骤 1：开始 节点 - 配置中心

1.  创建一个新工作流。

1.  点击【开始】节点，添加 5 个变量：

+   阿里云Key (String)

+   飞书ID (String) (即 APP_ID)

+   飞书Secret (String) (即 APP_SECRET)

+   飞书URL (String) (飞书多维表格的完整网址)

+   选中文章ID (String) (即 record_id，例如 recxxxxx)

---

### 模块一：复刻“手动查询飞书”功能 (步骤 2 - 6)

**作用：** 再次执行 工作流（三） 的“6步查询法”，获取 选中文章ID 这一行里**所有**的数据（原文、AI分析、新素材等）。

![](img/44e5be67b3901359d245a8cf099b0103.png)

这个模块与 工作流（三） 的步骤 2 到 6**完全相同**。请参考上一章的教程，搭建以下流程：

1.  **步骤 2：HTTP 节点** - 获取 tenant_access_token。

1.  **步骤 3：代码 节点** - 提取 token 并解析 app_token / table_id。

1.  **步骤 4：文本处理 节点** - 组装“查询”URL。

1.  **步骤 5：HTTP 节点** - “手动”查询飞书记录。

1.  **步骤 6：文本处理 节点** - “净化”飞书回复。

### 步骤 7：代码 节点 - 组装“超级 Prompt”

**作用：** 将上一步拿到的所有材料（标题、正文、素材等），全部合并成一个巨大的字符串。这就是您视频中提到的““大肉串儿””，我们将用它喂给 AI。

![](img/9328c6158a382872d296d64b0c128d47.png)

1.  在“手动查询”模块（步骤 6）之后，添加一个【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 文本处理_1.output

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** data

### 步骤 9：HTTP 节点 - 调用 AI 进行写作

**作用：** 把上一步合并好的“超级 Prompt”喂给 AI，生成HTML 文章,正常的文章,图片提示词,爆款标题。

![](img/cc5a585d1c0e465a53a650d611ff8233.png)

1.  在 代码 节点（步骤 8）后，添加【HTTP】节点。

1.  **Method:** POST

1.  **URL:** **h**ttps://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

1.  **Headers (请求头):**

+   Authorization: start.aliKey

1.  **Body (JSON):**

1.  JSON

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

### 步骤 10：文本处理 + 代码 节点 - 解析 AI 回复 (标准流程)

**作用：** AI 返回的是“JSON 字符串”，老规矩，文本处理 -> 代码 解析它。

![](img/63956ff9bc19c063c2b1f49896f25572.png)

1.  **代码 节点：**

+   **Input:** **http_2.body**

+   **Code (Python):**

+   Python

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

+   **Output:** htmlContent,content,Prompt,title,PromptString

### 步骤 11：代码 节点 - 转换飞书更新格式

**作用：** 将 AI 生成的文章、标题、提示词打包成飞书更新需要的格式。

![](img/91e57e05da80f3981b419d7d15b74405.png)

1.  在 代码 节点（步骤 10）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   record_id: 引用 start.records_id

+   htmlContent: 引用 代码_2.htmlContent

+   content: 引用 代码_2.content

+   title: 引用 代码_2.title

+   PromptString: 引用 代码_2.PromptString

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** records

### 步骤 12：飞书 节点 - 存回飞书

**作用：** 将 AI 写好的文章存回飞书。

![](img/c00839858beed9b9dd5d79126856ffcc.png)

1.  在 代码 节点（步骤11）后，添加【飞书】插件节点。

1.  **app_token:** 引用 start.feishu_url。

1.  **records:** 引用 代码_8.records。

### 步骤 13：结束 节点

无需配置。

## 工作流（五）：AI创作图片 (获取图床URL与封面ID)

**本章目标：** 自动读取“图片提示词”，为每个提示词调用 AI 画图，然后调用我们自制的[插件]将图片上传到微信（临时和永久）素材库，最后将“图片URL列表”和“封面ID”存回飞书。

![](img/a7ac2520bdff2d77ccec45a1f6d692c7.png)

#### 💡 专家经验 (本章的核心)

> 这是我踩坑最久的一个流程。

> 我发现 Coze 的核心痛点是：它无法像 N8N 那样原生上传“二进制文件”（比如图片）到微信。

> **我的解决方案：** 我“自己动手”，用 Python 写了一个 Coze 插件（我称之为 WechatUploader）来专门处理这个问题。

> 本教程将直接调用这个插件。别担心，这个插件我后续会分享给大家，你们就能 1:1 复刻了。

> 这就是“专家”的解决思路：工具不行，我们就造工具！

### 步骤 1：开始 节点 - 配置中心

![](img/9d554e82982b0b897de0610486850e49.png)

1.  点击【开始】节点，添加 7 个变量：

+    alikey(String)阿里云Key

+   feishu_url(String) (飞书多维表格的完整网址)飞书URL

+    records_id(String) 选中文章ID

+    APP_ID(String) 飞书ID

+    APP_SECRET(String)飞书Secret

+    vx_AppID(String) 微信ID

+   vx_AppSecret(String) 微信Secret

### 步骤 2：文本处理节点- 组装“查询”微信 Access Token网址

**作用：** 手动拼接出获取微信 Access Token网址。

1.  在 开始 节点（步骤1）后，添加【文本处理】节点。

1.  **String1:** 引用 start.**vx_AppID**。

1.  **String2:** 引用 start.**vx_AppSecret**。

1.  **字符串拼接:**

```
 https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid={{String1}}&amp;secret={{String2}}
```

### 步骤 3：HTTP 节点 - 获取微信 Access Token

**作用：** 获取一个 微信公众号的access_token 。

![](img/4afbe7f3344b3c5a0d74d1a5ed16606b.png)

1.  在 文本处理 节点后，添加【HTTP】节点。

1.  **Method:** GET

1.  **URL:**  **{{文本处理.output}}**

### 步骤 4：代码 节点 - 提取微信 Access Token

**作用：** 提取 token 供后续插件使用。

![](img/e89a4fdfbf82b0018206919a02cc3a7e.png)

1.  在 HTTP 节点后，添加【代码】节点。

1.  **Input (输入变量)：**

+    input: 引用 http.body

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** access_token

### 模块一：复刻“手动查询飞书” (步骤 5 - 9)

---

**作用：** 再次！重复！工作流（三） 和 （四） 的“6步查询法”，这次是为了获取 选中文章ID 对应的 图片提示词 字段。

![](img/2edbd2e71bb9e1ce7bf63a5301ca8f7f.png)

+   **步骤 5：HTTP 节点** - 获取飞书 tenant_access_token。(输入：start.飞书ID, start.飞书Secret)

+   **步骤 6：代码 节点** - 提取 token 并解析 app_token / table_id。(输入：http_2.body, start.飞书URL)

+   **步骤 7：文本处理 节点** - 组装“查询”URL。(输入：code_2.app_token, code_2.table_id, start.选中文章ID)

+   **步骤 8：HTTP 节点** - “手动”查询飞书记录。(输入：text_processing_1.output, Header: code_2.access_token)

+   **步骤 9：文本处理 节点** - “净化”飞书回复。(输入：http_3.body)

### 步骤 10：代码 节点 - 提取微信 Access Token

**作用：** 提取 token 供后续插件使用。

![](img/5f36e3005ed4641e52ab0bf4ff5ce7c7.png)

1.  **Input (输入变量)：**

+   input: 引用 文本处理_2.output

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** data(一个数组, ['提示词1', '提示词2'])

### 步骤 11：循环 节点 - 启动提示词循环

**作用：** 为上一步输出的每一个提示词，执行一次“AI作图 -> 上传”。

![](img/850ded71ed82af98737f5039b131ccc7.png)

1.  在 代码 节点（步骤10）后，添加【循环】节点。

1.  Loop Type (循环类型)： For (使用数组循环)。

1.  **Array (循环数组)：**

+   input引用 代码_2.prompts。

### 步骤 12：文本处理节点- 存储图片提示词

**作用：** 就是保存图片提示词，给后面的http节点使用

![](img/274ec22b59c7158a3e1157975993a1d4.png)

1.  **String1:** 引用 循环.prom。

1.  **字符串拼接:**

```
{{String1}}
```

### 步骤 13：HTTP 节点 - 调用AI生成图片 (循环内)

**作用：** 调用阿里通义万相，根据 loop.item (当前提示词) 生成图片。

![](img/66dddd9ad936544fdd4b99ce0ae69265.png)

1.  在 循环 节点内部，添加【HTTP】节点。

1.  **Method:** POST

1.  **URL:** https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation

1.  **Headers (请求头):**

+   Authorization: start.aliKey

1.  **Body (JSON):**

1.  JSON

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

### 步骤 14：代码 节点 - 提取图片 URL (循环内)

**作用：** 提取上一步 AI 返回的临时图片 URL。

![](img/87791480d98600ad9c6feeee91d4d5e6.png)

1.  在 HTTP 节点（步骤13）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 http_3.body

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** image_url

### 步骤 15：[插件] 节点 - 上传至微信【临时】素材 (循环内)

**作用：** 调用我们自制的 WechatUploader 插件，将图片 URL 转换成 mmbiz.qpic.cn 链接。

![](img/76b47063f370a38eeecfc21e80c01e9e.png)

1.  在 代码 节点（步骤14）后，添加【[插件] upload_article_image】节点。

1.  **Inputs (插件输入):**

+   access_token: 引用 代码.access_token (步骤3的输出)

+   image_url: 引用 代码_3.image_url (上一步的输出)

+   type: (String) image

1.  **Output (插件输出)：** url (例如 http://mmbiz...)

### 步骤 16：文本处理 节点 - 格式化URL+Prompt (循环内)

**作用：** 将“图片URL”和“提示词”**““粘””** 在一起（例如 url(提示词))，为工作流（六）的AI排版做准备。

![](img/64ae65b77ab7b8ae902d197ff74f6c89.png)

1.  在 [插件] 节点（步骤13）后，添加【文本处理】节点。

1.  **Input (输入变量)：**

+   String1: 引用 循环.prom

+   String2: 引用 upload_article_image.url

1.  Template (字符串拼接)：

+    {{String2}}（{{String1}}）

1.  **Output (输出变量)：** output

### 步骤 17：循环 节点 - 配置输出

**作用：** 汇总循环中每一次 文本处理 节点生成的 output (即 url(prompt))。

![](img/dacb4abe7bbfef67f0fd78ac0653771e.png)

**Output（输出变量）：**

1.  **Name (变量名)：** url_list

1.  **Value (变量值)：** 引用文本处理_4.output

### 步骤 18：代码 节点 - 整合所有图片 URL (循环后)

**作用：** 将 url_list 数组用 | 符号连接成一个长字符串。

![](img/4ead1002f19550c97223e2b5670c128e.png)

1.  在 循环 节点**之后**，添加【代码】节点。

1.  **Input (输入变量)：**

+    url_list: 引用循环.url_list

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** result

### 步骤 19：代码 节点 - 提取封面 URL (循环后)

**作用：** 从 result数组中，提取出第一张图片的 URL，准备用作封面。

![](img/8e9713b161d4fd8a010cd61c37e1e7ce.png)

1.  在 代码 节点（步骤16）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   input: 引用 代码_4.result

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** extracted_link

### 步骤 20：[插件] 节点 - 上传至微信【永久】素材 (循环后)

**作用：**** 调**用自制插件，将封面图 URL 上传到永久素材库，获取 media_id。

![](img/38a69d2126f2b2827ac0bba627977489.png)

1.  在 代码 节点（步骤19）后，添加你的【[插件] WechatUploader】节点。

1.  **Inputs (插件输入):**

+   access_token: 引用 代码.access_token

+   image_url: 引用 代码_5.extracted_link

+   material_type: (String) image

1.  **Output (插件输出)：** media_id

### 步骤 21：代码 节点 - 转换飞书更新格式

**作用：** 将“图片URL总列表”和“封面ID”打包成飞书更新 API 需要的格式。

![](img/e4a3181c4f5cc8e93b92f0142005add0.png)

1.  在 [插件] 节点（步骤18）后，添加【代码】节点。

1.  **Input (输入变量)：**

+   records_id: 引用 start.选中文章ID

+   result: 引用 代码_4.result

+   input: 引用 upload_material.media_id

1.  **Code (代码)：** (Python)

1.  Python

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

**Output（输出变量）：****records**

### 步骤 22：飞书 节点 - 存回飞书

**作用：** 将 media_id 和图片列表存回飞书。

![](img/1da77db5b00baa5a225f7afdf08e2a26.png)

1.  在 代码 节点（步骤21）后，添加【飞书】插件节点。

1.  **Input (输入变量)：**

+   **app_token:** 引用 start.feishu_URL。

+   **records:** 引用 代码_6.records。

### 步骤 23：结束 节点

---

## 工作流（六）：AI排版与存入草稿

**本章目标：** 这是“临门一脚”。我们将读取飞书表格中所有的最终成果（HTML正文、图片路径、封面ID、标题），让 AI 做最后一次“图文混排”，并自动发布到微信公众号草稿箱。

![](img/890db0634e4f0d8e00080b827b40b8e7.png)

> **是的**，你没看错。在这个工作流里，我们必须把 工作流**（三） 和 （五） **中的两个核心模块原封不动地再做一遍！

1.  复刻“获取微信 Token” (3步)： 微信的 access_token 只有2小时有效期，我们在发布草稿前，必须重新获取一个最新的。

1.  复刻“手动查询飞书” (6步)： Coze 工作流相互隔离，我们必须重新获取飞书 access_token，重新拼接 URL，重新 GET 数据...

### 步骤 1：开始 节点 - 配置中心

1.  创建一个新工作流。

![](img/3cf80cf610b7c8d7152878eb4a39adc5.png)

1.  点击【开始】节点，添加 9 个变量

+   alikey (String)阿里云Key

+   feishu_token (String)飞书多维表格链接的token

+   feishu_id (String)飞书多维表格链接的id

+   records_id (String)文章ID

+   vx_AppID (String)微信公众号的AppID

+   vx_AppSecret (String)微信公众号的AppSecret

+   app_id (String)飞书应用里id

+   app_secret (String)飞书应用里secret

+   feishu_url (String)飞书多维表格链接

### 模块一：复刻“获取微信 Token” (步骤 2 - 4)

**作用：** 在发布草稿前，获取一个最新的 access_token。

![](img/3ce15018f4f1794c61076227933f5eda.png)

+   **步骤 2：文本处理 节点** - 拼接微信 Token URL。

![](img/4705ac69fc0a511592a923eefa0ff63c.png)

+   **Input(输入变量)**:

+   String1：start.vx_AppID

+   String2: start.vx_AppSecret

+   字符串拼接:

```
 https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&amp;appid={{String1}}&amp;secret={{String2}}
```

+   **步骤 3：HTTP 节点** - 获取微信 access_token。

![](img/0c8aafbd89bc4124e15615b2cbddefe6.png)

+   Method: GET

+   URL: 引用 文本处理.output

+   **步骤 4：代码 节点** - 提取 access_token。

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

### 模块二：复刻“手动查询飞书” (步骤 5 - 10)

---

**作用：** 再次！重复！获取 选中文章ID 这一行里**所有**的最终数据（HTML正文, 图片路径, 标题, 封面ID）。

![](img/2c6df823f0e10232c6613f2885933a0d.png)

+   **步骤 5：HTTP 节点** - 获取飞书 tenant_access_token。

![](img/06f5b0d4e90b417db42f4a26471fff88.png)

+   **步骤 6：代码 节点** - 提取 token 并解析 app_token / table_id。

![](img/f45c7ed99c863ce2bafa03cde9a6ccfa.png)

+   **步骤 7：文本处理 节点** - 组装“查询”URL。

![](img/966a08d22d6fd3191b108e51dbc28b50.png)

(输入：code_2.app_token, code_2.table_id, start.records_ID)

**字符串拼接:**

```
https://open.feishu.cn/open-apis/bitable/v1/apps/{{String1}}/tables/{{String2}}/records/{{String3}}
```

+   **步骤 8：HTTP 节点** - “手动”查询飞书记录。

![](img/3c94894ffdfb153e331bf0a5c26e020b.png)

GET：文本处理_1.output

**请求头:**

Authorization:代码_1.tenant_access_token

+   **步骤 9：文本处理 节点** - “净化”飞书回复。

![](img/483317e998e3ee404273ca455b9aab20.png)

(输入：http_3.body)

+   **步骤 10：代码 节点** - 提取所有最终素材。

![](img/3af973734035e4c546a43aa42e6adf72.png)

**步骤 10 ****代码**** 节点的配置：**

1.  **Input (输入变量)：** input: 引用文本处理_2.output

1.  **Code (代码)：** (Python)

1.  Python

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

1.  **Output (输出变量)：** html_original_content, original_title, image, cover_id

### 模块三：AI 最终排版与发布 (步骤 11 - 14)

![](img/538f44e3ee096fb0634aa199fd6afb5e.png)

### 步骤 11：HTTP 节点 - 调用 AI 进行最终排版

**作用：** 把文章 HTML 和图片列表（url(prompt)|url(prompt)）发给 AI，让 AI 把图片智能地插入文章。

![](img/9f84ebf8d8e4c7fdb21d768b355e7a72.png)

1.  在 代码 节点（步骤 10）后，添加【HTTP】节点。

1.  **Method:** POST

1.  **URL:** https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions

1.  **Headers (请求头):**

+   Authorization: start.aliKey

1.  **Body (JSON):**

1.  JSON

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

### 步骤 12：代码 节点 - 解析 AI 最终排版 (标准流程)

**作用：** HTTP -> 文本处理 -> 代码 这个流程我们已经轻车熟路了。

![](img/0ac7aaca0ea0e9cd5eae08fef2ce392f.png)

1.  **代码 节点：**

+   **Input:** **http_3.body**

+   Python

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

+   **Output:** result

### 步骤 13：HTTP 节点 - 上传文章至微信公众号草稿

**作用：** 最终发布！将所有材料组合，调用微信 add_draft 接口。

![](img/23ba8488bc7498cbe4b139cf1cea688b.png)

1.  在 代码 节点（步骤 12）后，添加【HTTP】节点。

1.  **Method:** POST

1.  **URL:** (表达式) https://api.weixin.qq.com/cgi-bin/draft/add?access_token={{block_output_146072.access_token}}

1.  **Body (JSON):**

1.  JSON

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

### 步骤 14：结束 节点

---

## 总结：Coze vs N8N (我的最终陈词)

OK，Coze 的全流程我们终于跑完了。

坦白说，我的感受和我视频里吐槽的一样——“一言难尽”。这绝不是“体感”，而是数据的碾压：

+   **N8N：** 跑通 工作流（五）（AI作图到上传）总共用了 **16 个节点**。

+   **Coze：** 要复刻**同样的功能**，我用了 **30 多个节点**，甚至还被迫**自己写了个插件**才跑通。

为什么 Coze 在“搭建时”如此麻烦？

因为它在“专业自动化”的几个核心点上，存在着“设计局限性”。这正是我踩坑两天的“血泪经验”：

1.  局限性一：HTTP 节点的“伪字符串”。 逼迫我们必须用 文本处理 节点来“净化”数据。

1.  **局限**性二：飞书插件的“功能缺失”。 Coze 没有“按 ID 查询”功能，导致我们每当需要查询时，就必须用 5 个节点去“手动模拟” N8N 的 1 个节点。

1.  局限性三：无法处理“二进制文件”。 这是 Coze 的““死穴””。它逼着我“超纲”去自制插件，否则 工作流（五） 根本跑不通。

1.  **局限性四：低效的“节点测试”。** N8N 有“Pin”功能（“小图钉”）可以定住节点，只**跑**一步。而 Coze 你点“测试”，它就只运行这一个节点，迫使你“从头”重跑或“手动”填值，浪费大量时间。

1.  局**限性五：插件生**态的“隐形墙”。（这是我刚加上的）就算你像我一样“自救”去写插件，Coze 的插件环境也有弊端。它调用国内 API 还行，一旦你调用国外的 API，哪怕你挂了梯子，它也奇慢无比，非常不稳定。

### 那么，N8N 就完美吗？不，它“劝退”小白。

Coze 在“搭建”时很痛苦，但 N8N 在“入门”时更痛苦，尤其是对“小白”：

1.  **部署门槛（最大的坎）：**

+   **Coze：** **开箱即用**。你只要有元文档（Bot ID），就能直接用。

+   **N8N：** 你必须自己搞定“**云服务器部署**”或“**本地 Docker**”，这一步就刷掉了 90% 的新手。

1.  **学习门槛（英文 + 插件）：**

+   **Coze：** 中文界面，插件都在市场里，调用国内 API 也很方便。

+   **N8N：** **全英文**界面。Community Nodes（社区插件）需要你自己去专门的网站找，你根本不知道哪个好用、怎么用，非常痛苦。

---

### 结论：

这才是这场“A/B对比”最有价值的结论：

+   **Coze：** 最适合“小白”入门和“大范围快速使用”。

+   它的“开箱即用”和“国内API”生态无人能敌。虽然搭建时很繁琐，但你只要“用”别人的，就非常香。

+   **N8N：** **是“专业玩家”的“内容永动机”**。

+   它的“部署门槛”和“学习曲线”虽然高，但一旦你跨过去，它强大的节点（如 Feishu Lite、二进制处理）和高效的测试流程，才是 Findyi 洋哥提到的、真正的““超级优势””。

我个人给新手的最佳“进阶路径”：

先学一点 Coze，用它来“培养编程思维”。

等你摸清了什么是“变量”、什么是“API”、什么是“循环”之后，你很快就会撞上 Coze 的“设计局限性”（就像我一样）。到那时，你再“毕业”去玩 N8N，你就会瞬间打通“任督二脉”，真正成为自动化的高手。