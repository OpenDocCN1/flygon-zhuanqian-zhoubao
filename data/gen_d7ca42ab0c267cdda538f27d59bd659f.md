如果你正在用 Coze 搭建复杂的自动化流程，大概率会踩到这个坑：Coze 的各个工作流之间是相互隔离的。举例来说，在第三个流程里拿到的访问凭证（access_token），没法直接传给第四个流程使用。

这就带来一个很现实的问题：每当想通过“记录 ID”去飞书查询数据时，都得把那套完整的查询链路重新走一遍，非常费时费力。相比之下，N8N 能把 token 存成全局变量复用，而 Coze 做不到。这在高频、重度使用的场景下，明显是个不小的短板。

---

### 准备工作：配置中心

新建一个工作流，点击【开始】节点，添加 5 个字符串类型的变量：

+ 阿里云 Key  
+ 飞书 ID（即 APP_ID）  
+ 飞书 Secret（即 APP_SECRET）  
+ 飞书 URL（飞书多维表格的完整网址）  
+ 选中文章 ID（即 record_id，例如 recxxxxx）

---

### 模块一：重现“手动查询飞书”的完整流程（步骤 2 - 6）

**作用：** 再次执行“工作流（三）”中的六步查询法，把“选中文章 ID”对应那一行里的全部数据（原文、AI 分析结果、新素材等）全部读出来。

这个模块与“工作流（三）”的步骤 2 到 6 是一模一样的，可直接参照上一章教程搭建。具体流程如下：

1. **步骤 2：HTTP 节点** — 获取 tenant_access_token。  
1. **步骤 3：代码 节点** — 提取 token，并解析出 app_token 与 table_id。  
1. **步骤 4：文本处理 节点** — 组装“查询”用的 URL。  
1. **步骤 5：HTTP 节点** — 向飞书发起记录查询请求。  
1. **步骤 6：文本处理 节点** — 整理并净化飞书返回的内容。

[PRE0]

---

### 步骤 7：代码 节点 — 将所有素材拼成“超级 Prompt”

**作用：** 把上一步读取到的标题、正文、素材等所有内容，合并成一个超长字符串。这就是视频中所说的“大肉串儿”，准备交给 AI 进行后续创作。

[PRE1]

1. 在“手动查询”模块（步骤 6）之后，新增一个【代码】节点。  
1. **Input（输入变量）：**  
   + input：引用 文本处理_1.output  
1. **Code（代码）：** Python  
[PRE2]  
1. **Output（输出变量）：** data  

---

### 步骤 9：HTTP 节点 — 调用 AI 进行写作

**作用：** 把刚刚拼好的“超级 Prompt”发送给 AI，生成 HTML 格式文章、普通正文、图片提示词以及爆款标题。

[PRE3]

1. 在代码节点（步骤 8）之后，添加【HTTP】节点。  
1. **Method：** POST  
1. **URL：** https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions  
1. **Headers（请求头）：**  
   + Authorization: start.aliKey  
1. **Body（JSON）：**  
   JSON  
[PRE4]

---

### 步骤 10：文本处理 + 代码 节点 — 解析 AI 返回结果

**作用：** AI 返回的是一段 JSON 字符串，按照惯例，先做文本处理，再用代码节点将其解析。

[PRE5]

1. **代码 节点：**  
   + **Input：** http_2.body  
   + **Code（Python）：** Python  
[PRE6]  
   + **Output：** htmlContent、content、Prompt、title、PromptString  

---

### 步骤 11：代码 节点 — 转换为飞书更新格式

**作用：** 将 AI 生成的文章内容、标题、提示词等，打包成飞书多维表格更新所需的数据结构。

[PRE7]

1. 在代码节点（步骤 10）之后，添加【代码】节点。  
1. **Input（输入变量）：**  
   + record_id：引用 start.records_id  
   + htmlContent：引用 代码_2.htmlContent  
   + content：引用 代码_2.content  
   + title：引用 代码_2.title  
   + PromptString：引用 代码_2.PromptString  
1. **Code（代码）：** Python