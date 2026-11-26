# AI 编程实战：用 Cursor 搭建一个 RAG 知识库

> 来源：[https://fdbs3cqzmm.feishu.cn/docx/BqE1dJwvkoNXcPxbcTLcp7DMnPb](https://fdbs3cqzmm.feishu.cn/docx/BqE1dJwvkoNXcPxbcTLcp7DMnPb)

> 你好，我是XXX。

> 一名 30 岁以上的程序员，长期钻研 AI 编程。借助 Cursor 等工具，已经交付过一百多个微型产品，涵盖在线网站（计划做到 500 个）、浏览器扩展、🛰️小程序、AI 智能体，以及基于检索增强生成的知识库系统。

## 为什么决定搭建这个知识库？

眼下，越来越多公司正在推进 AI 赋能与数字化升级，基于人工智能打造内部知识库，已逐渐成为企业内部工具的常见配置。

如果想进入 AI 应用开发这个赛道，搞清楚 RAG 系统如何构建，不管是为了工作还是自我提升，都非常值得投入时间。

我这么做，除了以上原因，还源于一点好奇心。

好奇整个链路到底怎么跑通？好奇企业落地 RAG 时会遇到什么阻碍？好奇这些阻碍又该如何突破？

于是，我和 Cursor 联手，开启了这段知识库构建之旅。

## RAG 到底是什么？

RAG 的全称是检索增强生成（Retrieval-Augmented Generation），本质上是把信息检索与文本生成结合起来的人工智能架构，常见于智能问答、企业知识助手、文档检索问答等场景。

它的核心目的很简单：让大语言模型不再只依赖训练数据里的“记忆”来作答，而是在回答前先去“查阅资料”，再组织语言，从而提升答案的准确性和时效性。

## 架构由两大模块组成

### 检索模块

职责：从外部知识库里，找出和用户问题相关的文档片段，也就是上下文。

实现方式：

- 基于关键词匹配（例如 BM25）
- 基于向量相似度（Embedding 加上向量数据库）
- 混合检索（关键词与向量相结合）

常用工具：FAISS、Chroma、Milvus、Weaviate 等向量数据库

### 生成模块

职责：把检索回来的上下文和用户的问题一起输入到大语言模型（如 GPT、ChatGLM、DeepSeek），生成最终回答。

常见格式如下：

```
[系统提示词 + 检索上下文 + 用户问题] → LLM → 回答结果
```

## RAG 运作流程图

```

A[用户提问] --&gt; B[文本向量化]--&gt; C[向量数据库检索相关内容]--&gt; D[拼接上下文 + 问题]--&gt; E[语言模型生成回答]
```

## 动手实操：从零搭建 RAG 系统

通过前面的介绍，可以清楚，构建 RAG 系统主要分两条主线：一是把数据放进向量数据库；二是检索知识并生成答案。

关于数据入库，我拆解成五步走：

1. 文档导入

1. 文档预处理

1. 文档切块

1. 切块向量化

1. 向量数据写入库

检索侧也大致包含五步：

1. 用户发出问题

1. 将用户提问文本向量化

1. 在向量数据库里检索相关内容

1. 对检索结果进行排序

1. 把问题与检索到的片段拼接后，发给大模型，生成规范且易读的答案

步骤看起来非常清晰，但真正能独立做出一个 RAG 系统的人却不多。

原因在于，上面的每个环节都藏着不少不明显的坑。

接下来，我就把自己是如何逐个攻克这些问题的讲一遍。

## 数据存储篇

### 文档导入与格式转换

开始处理文档时，由于我是纯 Python 开发，不想处理文件上传这类交互逻辑，直接把文档丢进某个本地目录，让程序直接加载就行。

我能搜集到的较为专业规范的行业资料，大多是银行贷款相关的文件（在拼多多上找的合集），格式大多为 doc 或 docx。因此当前系统优先攻克 Word 文档这块，用来搭建知识库。

![](img/12853aab5cfe93ed20840fdb6591d5b2.png)

我原以为直接用 Python 的类库就能处理 doc 和 docx 文件，结果第一次操作就吃了大亏。

#### 陷阱一：旧版 doc 格式无法直接解析

```
**1. .doc 是一种封闭的二进制格式（****Binary, ****Proprietar**y）
.doc 是微[软早期 Word 使用](https://python-docx.readthedocs.io/)的一种 专有的二进制格式（Binary Format），从 Word 97 到 Word 2003 使用。
它的格式不是公开标准，微软直到 2008 年才公开 .doc 的部分规范，而且文档复杂、解析难度极高。
Python 社区缺乏成熟库来可靠解析 .doc 格式，主要是因为：
复杂的二进制结构；
结构变化多端；
不容易逆向工程；
微软主导，开源社区无法全面支持。

2. .docx 是基于 XML 的开放标准
.docx 是从 Office 2007 开始采用的文档格式，使用 OpenXML 标准（ZIP 压缩 + 一堆 XML 文件）。
Python 中的 python-docx 等库，就是专门为 .docx 的结构设计的，能轻松读取段落、表格、样式等。
因为 .docx 是开放文档格式，所以：
容易开发；
结构清晰；
可用库多；
稳定、兼容性强。
```

Python 原生类库无法满足需求，必须另寻他法。经过与 AI 的沟通，得到了这样的建议：

**借助 LibreOffice 完成 .doc 到 .docx 的转换**

```
**在 Wi****ndows 中，必须先安装 LibreOffic**e 桌面软件
Python 只是调用 LibreOffice 的命令行接口，并不“自带” LibreOffice。
LibreOffice 安装后，会有一个 CLI 工具 soffice.exe，可以用来转换文档。

步骤说明
 1. 安装 LibreOffice（必须）
官网下载：https://www.libreoffice.org/download
安装完成后，通常会把 soffice.exe 安装到：
makefile

C:\Program Files\LibreOffice\program\soffice.exe

2. 在 Python 中使用 subprocess 调用 LibreOffice 转换
示例代码：
import subprocess
import os

def convert_doc_to_docx(input_path, output_dir=None):
    # LibreOffice 安装路径（注意是 soffice.exe 所在目录）
    libreoffice_path = r&quot;C:\Program Files\LibreOffice\program\soffice.exe&quot;
    
    if output_dir is None:
        output_dir = os.path.dirname(input_path)

    cmd = [
        libreoffice_path,
        &quot;--headless&quot;,
        &quot;--convert-to&quot;, &quot;docx&quot;,
        &quot;--outdir&quot;, output_dir,
        input_path
    ]

    try:
        subprocess.run(cmd, check=True)
        print(f&quot;转换成功: {input_path}&quot;)
    except subprocess.CalledProcessError as e:
        print(f&quot;转换失败: {e}&quot;)

# 示例用法
convert_doc_to_docx(r&quot;D:\documents\sample.doc&quot;)
```

在接触到 LibreOffice 之前，我一直让 Cursor 尝试修复代码，起初它也找不到解决路径，一遍遍修改却毫无效果，等于白费力气。

后来才明白，要用这个方案，必须先手动下载安装该软件，再把代码跑起来，才能解析文档内容。

第一阶段处理思路：把全部 doc 文档统一转成 docx，已经是 docx 的文件则直接跳过，仅完成这个转换工作。

### 文档预处理阶段

预处理主要完成了以下事项：

1. 清除常见噪声（页眉页脚、版权信息、水印等）

2. 清理格式标记和特殊字符

3. 标准化标点符号和空白字符

4. 统一日期、时间、数字等格式

处理前对比：

```
第 1 页 共 10 页
版权所有 © 2024 某某公司 保留所有权利
机密文件 不得外传
__________________________________________________

【重要提示】请仔细阅读以下条款

第一条    合同目的和背景

    甲方与乙方就项目合作事宜，经友好协商，达成如下协议：

人民币 ￥ 100,000.00 元整
签署日期：2024年1月1日

--------------------------------------------------
```

处理后对比：

```
第一条 合同目的和背景

甲方与乙方就项目合作事宜，经友好协商，达成如下协议：

￥100,000.00
签署日期：2024-1-1
```

上述工作完全由 Cursor 生成的代码完成，方案不错，代码运行也很顺畅。

如果之后需要针对性清除其他噪声，只需把新的处理方案追加进来即可。

### 文档切块环节

RAG 系统在检索数据库时，会召回一个个文档块，再依据相关性找出匹配度最高的内容。

所以在切块这一步，如果随意分割，会导致后续检索召回的块质量不高。

说白了，就是检索不到你真正想要的答案。

因此

#### 陷阱二：不同类型的文档该如何切分？

总不能每个文档都套用固定长度或分隔符来切吧？那样对文档的前置处理要求太高了。

我采用了 LangChain 框架的切割方案，这是一个相对强制但更“智能”的方案。

LangChain 采用分级切割策略，优先级如下：

1. 首选分割符 \n\n：按段落切分（双换行符）

1. 次选分割符 \n：按行切分（单换行符）

1. 备选分割符 ：按空格切分（单词边界）

1. 最后分割符 ""：强制按字符切分

随后设定切块大小为 500，相邻块重叠 100。

实际上，切块大小可以依据实际文档内容和向量模型的输入长度来决定，重叠字符也是如此。

最好的做法是具体问题具体分析，并没有死板的固定参数。

```
chunk_size=500,     # 每个块目标大小为500字符
chunk_overlap=100   # 相邻块之间重叠100字符
```

调用参考代码：

```
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=overlap,
    separators=[&quot;\n\n&quot;, &quot;\n&quot;, &quot; &quot;, &quot;&quot;]
)
chunks_text = text_splitter.split_text(full_text)
```

切块完成后，内容需要先保存到临时过程文档里，供下一步向量化处理时再次加载。

难道不能直接根据语义进行分块吗？

从技术上看是可以的，但性价比不高，除非对文本精准度有极高要求。

可以调用向量模型来做更好的语义切割，但模型处理速度比算法慢很多，且会消耗更多的模型 Token。

如果是自己部署的向量模型，顶多花费一点时间；如果是收费 API，代价就会昂贵许多。

### 文档向量化步骤

上一步完成了切块，接下来要做的是把每个块逐个向量化，以便存入数据库。

这里涉及向量化模型的选型，以及与向量数据库的匹配。

我问 Cursor，基于当前项目，哪个向量模型最合适，得到的推荐是 BAAI 的 BGE 系列。

正好硅基流动提供免费 API，所以我直接选用 bge-large-zh-v1.5，因为它是目前最常用的模型之一。

如果是本地部署向量模型，也可以加载本地模型进行向量化，但要注意有些模型对 GPU 显存有要求，没有独立显卡或显卡较弱的话，就别轻易折腾。

除了中文领域，AI 还向我推荐了其他主流向量模型。

选定后，就用硅基流动 API 调用 BGE-large-zh-v1.5，剩下的交给 Cursor 完成。

让 Cursor 分别处理：

1. 加载需要向量化的切块文本内容

1. 发送文本内容，调用硅基流动 API，获取返回的向量值

1. 把向量值临时保存到文档中

完成这部分工作后，就可以进入数据存储的最后一步：把向量数据写入向量数据库。

### 将切块数据写入向量库

向量数据要存进数据库，就得先选一个向量数据库，就像挑选关系型数据库时要在 MySQL、Oracle、PgSql 之间权衡一样。

因为 Chroma 数据库非常轻量，很适合快速原型开发，我直接选用了这个方案。

数据入库大致经历以下流程：

#### 数据准备阶段

```
def prepare_chroma_data(self, vectors: List[Dict[str, Any]]) -&gt; Dict[str, List]:
    ids = []         # 存储所有ID
    embeddings = []  # 存储所有向量
    documents = []   # 存储所有文档内容
    metadatas = []   # 存储所有元数据
    
    for i, item in enumerate(vectors):
        # 1. 生成唯一ID
        doc_id = f&quot;doc_{i}_{uuid.uuid4().hex[:8]}&quot;
        ids.append(doc_id)
        
        # 2. 提取向量数据
        embeddings.append(item[&quot;vector&quot;])
        
        # 3. 提取文档内容
        documents.append(item[&quot;content&quot;])
        
        # 4. 处理元数据
        metadata = item[&quot;metadata&quot;].copy()
        clean_metadata = {}
        for key, value in metadata.items():
            if isinstance(value, (str, int, float, bool)):
                clean_metadata[key] = value
            else:
                clean_metadata[key] = str(value)  # 转换为字符串
        
        # 5. 添加批次信息
        clean_metadata[&quot;batch_id&quot;] = self.current_batch_id or &quot;unknown&quot;
        clean_metadata[&quot;batch_name&quot;] = self.current_batch_name
        clean_metadata[&quot;store_timestamp&quot;] = datetime.now().isoformat()
        
        metadatas.append(clean_metadata)
    
    # 返回ChromaDB需要的格式
    return {
        &quot;ids&quot;: ids,
        &quot;embeddings&quot;: embeddings,
        &quot;documents&quot;: documents,
        &quot;metadatas&quot;: metadatas
    }
```

#### 向量数据库的“字段结构”

在 ChromaDB 中，每条记录包含以下四个固定字段：

| 字段名 | 数据类型 | 作用 | 示例 |

| --- | --- | --- | --- |

| ids | List[str] | 唯一标识符 | ["doc_0_a1b2c3d4", "doc_1_e5f6g7h8"] |

| embeddings | List[List[float]] | 向量数据 | [[0.1, -0.2, 0.3, ...], [0.4, 0.1, -0.5, ...]] |

| documents | List[str] | 原始文本 | ["合同第一条款内容...", "合同第二条款内容..."] |

| metadatas | List[Dict] | 元数据 | [{"source_document": "合同.docx", ...}, {...}] |

#### 具体写入操作

```
self.collection.add(
    ids=batch_ids,              # 唯一标识符列表
    embeddings=batch_embeddings, # 向量数据列表  
    documents=batch_documents,   # 原始文本列表
    metadatas=batch_metadatas   # 元数据列表
)
```

### ChromaDB 从入库到检索的完整实操

#### 向量数据写入：数据示例与核心机制

##### 向量化之后的输入数据

```
vectors = [
    {
        &quot;content&quot;: &quot;第一条 合同双方应当遵守相关法律法规...&quot;,
        &quot;vector&quot;: [0.123, -0.456, 0.789, ...],  # 1024维向量
        &quot;metadata&quot;: {
            &quot;source_document&quot;: &quot;合同模板.docx&quot;,
            &quot;source_file&quot;: &quot;合同模板.docx&quot;, 
            &quot;chunk_type&quot;: &quot;langchain&quot;,
            &quot;chunk_id&quot;: 0,
            &quot;length&quot;: 485,
            &quot;method&quot;: &quot;langchain_recursive&quot;
        }
    },
    {
        &quot;content&quot;: &quot;第二条 违约责任条款如下...&quot;,
        &quot;vector&quot;: [0.321, -0.654, 0.987, ...],  # 1024维向量
        &quot;metadata&quot;: {
            &quot;source_document&quot;: &quot;合同模板.docx&quot;,
            &quot;source_file&quot;: &quot;合同模板.docx&quot;,
            &quot;chunk_type&quot;: &quot;langchain&quot;, 
            &quot;chunk_id&quot;: 1,
            &quot;length&quot;: 392,
            &quot;method&quot;: &quot;langchain_recursive&quot;
        }
    }
]
```

##### 写入 ChromaDB 后的数据格式

```
chroma_data = {
    &quot;ids&quot;: [
        &quot;doc_0_a1b2c3d4&quot;,
        &quot;doc_1_e5f6g7h8&quot;
    ],
    &quot;embeddings&quot;: [
        [0.123, -0.456, 0.789, ...],  # 第一个文档的向量
        [0.321, -0.654, 0.987, ...]   # 第二个文档的向量
    ],
    &quot;documents&quot;: [
        &quot;第一条 合同双方应当遵守相关法律法规...&quot;,
        &quot;第二条 违约责任条款如下...&quot;
    ],
    &quot;metadatas&quot;: [
        {
            &quot;source_document&quot;: &quot;合同模板.docx&quot;,
            &quot;source_file&quot;: &quot;合同模板.docx&quot;,
            &quot;chunk_type&quot;: &quot;langchain&quot;,
            &quot;chunk_id&quot;: &quot;0&quot;,                    # 转为字符串
            &quot;length&quot;: &quot;485&quot;,                    # 转为字符串
            &quot;method&quot;: &quot;langchain_recursive&quot;,
            &quot;batch_id&quot;: &quot;批次_20250128&quot;,        # 新增
            &quot;batch_name&quot;: &quot;批次_20250128T1234&quot;, # 新增
            &quot;store_timestamp&quot;: &quot;2025-01-28T12:34:56.789&quot; # 新增
        },
        {
            &quot;source_document&quot;: &quot;合同模板.docx&quot;,
            &quot;source_file&quot;: &quot;合同模板.docx&quot;, 
            &quot;chunk_type&quot;: &quot;langchain&quot;,
            &quot;chunk_id&quot;: &quot;1&quot;,
            &quot;length&quot;: &quot;392&quot;,
            &quot;method&quot;: &quot;langchain_recursive&quot;,
            &quot;batch_id&quot;: &quot;批次_20250128&quot;,
            &quot;batch_name&quot;: &quot;批次_20250128T1234&quot;,
            &quot;store_timestamp&quot;: &quot;2025-01-28T12:34:56.790&quot;
        }
    ]
}
```

##### 各字段的对应关系说明

```
# 原始数据 → ChromaDB字段的映射
原始数据字段               ChromaDB字段
vectors[i][&quot;content&quot;]  →  documents[i]     # 文档内容
vectors[i][&quot;vector&quot;]   →  embeddings[i]    # 向量数据
vectors[i][&quot;metadata&quot;] →  metadatas[i]     # 元数据（经过清理）
自动生成的UUID         →  ids[i]          # 唯一标识符
```

#### 分批写入机制

```
def store_to_chroma(self, chroma_data: Dict[str, List]) -&gt; Dict[str, Any]:
    total_docs = len(chroma_data[&quot;documents&quot;])
    batch_size = CHROMA_CONFIG[&quot;batch_size&quot;]  # 100
    
    # 分批处理：每次插入100条
    for i in range(0, total_docs, batch_size):
        batch_end = min(i + batch_size, total_docs)
        
        # 切片获取当前批次的数据
        batch_ids = chroma_data[&quot;ids&quot;][i:batch_end]
        batch_embeddings = chroma_data[&quot;embeddings&quot;][i:batch_end]  
        batch_documents = chroma_data[&quot;documents&quot;][i:batch_end]
        batch_metadatas = chroma_data[&quot;metadatas&quot;][i:batch_end]
        
        # 实际插入操作
        self.collection.add(
            ids=batch_ids,              # 当前批次的ID
            embeddings=batch_embeddings, # 当前批次的向量
            documents=batch_documents,   # 当前批次的文档
            metadatas=batch_metadatas   # 当前批次的元数据
        )
```

---

#### 用关系型数据库来类比

将其视为 SQL 表结构：

```
CREATE TABLE documents (
    id VARCHAR(20) PRIMARY KEY,           -- ids字段
    content TEXT,                         -- documents字段  
    embedding VECTOR(1024),               -- embeddings字段
    source_document VARCHAR(255),         -- metadatas中的字段
    chunk_type VARCHAR(50),               -- metadatas中的字段
    batch_id VARCHAR(100),                -- metadatas中的字段
    store_timestamp TIMESTAMP             -- metadatas中的字段
    -- ... 更多metadata字段
);
```

数据写入相当于：

```
INSERT INTO documents (id, content, embedding, source_document, chunk_type, batch_id, store_timestamp)
VALUES 
(&#x27;doc_0_a1b2c3d4&#x27;, &#x27;第一条 合同双方...&#x27;, [0.123, -0.456, ...], &#x27;合同模板.docx&#x27;, &#x27;langchain&#x27;, &#x27;批次_20250128&#x27;, &#x27;2025-01-28T12:34:56&#x27;),
(&#x27;doc_1_e5f6g7h8&#x27;, &#x27;第二条 违约责任...&#x27;, [0.321, -0.654, ...], &#x27;合同模板.docx&#x27;, &#x27;langchain&#x27;, &#x27;批次_20250128&#x27;, &#x27;2025-01-28T12:34:57&#x27;);
```

#### 向量数据库存储的核心要点

1. 准备四类基础数据：ID、向量、文档内容、元数据  
2. 执行批量插入：collection.add(ids=..., embeddings=..., documents=..., metadatas=...)  
3. 将原始数据的不同部分映射到 ChromaDB 的固定字段结构  

---

前半部分，文档向量化并写入数据库的工作就告一段落了。其实这部分技术含量并不高，最费时间的是技术选型和文档预处理。

真正的难点在后半段的检索。即便有了技术方案，也不能保证检索准确率很高。具体原因，我们继续跟进实操，一探究竟。

---

## 检索阶段：问题优化与匹配

### 用户查询的预处理

在检索之前，先调用大语言模型对用户的问题进行改写，以提升匹配到正确文档片段的概率。

想要查到准确内容，首先得把问题问对，否则就是白费力气。

```
 prompt = f&quot;&quot;&quot;
作为文档检索专家，请优化以下查询以提高检索精度。
要求：
1. 扩展同义词和相关概念
2. 添加相关的专业术语
3. 保持查询简洁明确

原始查询：{query}

优化后的查询：&quot;&quot;&quot;
```

### 2.2 向量数据库检索流程

#### 2.2.1 向量相似度检索

**调用路径**：

```
_vector_search() → similarity_search() → ChromaDB.query()
```

**核心实现**：

```
_vector_search(self, query: str, top_k: int) -&gt; List[Document]:
    &quot;&quot;&quot;向量检索&quot;&quot;&quot;try:
        if not self.retriever_manager.vector_store:
            return []
        
        # 使用向量存储的相似性搜索
        docs = self.retriever_manager.vector_store.similarity_search(query, k=top_k)
        return docs
    except Exception as e:
        self.logger.error(f&quot;向量检索失败: {str(e)}&quot;)
        return []
```

**ChromaDB 内部执行流程**：

```
def vector_search(self, query_vector: List[float], top_k: int = 10):
    &quot;&quot;&quot;执行向量搜索&quot;&quot;&quot;# 1. 获取ChromaDB集合
    collection = self.get_collection(&quot;documents&quot;)
    
    # 2. 执行向量查询
    results = collection.query(
        query_embeddings=[query_vector],  # 查询向量
        n_results=top_k,                  # 返回数量
        include=[&#x27;documents&#x27;, &#x27;metadatas&#x27;, &#x27;distances&#x27;]  # 包含内容
    )
    
    # 3. 解析结果
    documents = results.get(&quot;documents&quot;, [])     # 文档内容
    metadatas = results.get(&quot;metadatas&quot;, [])     # 元数据
    distances = results.get(&quot;distances&quot;, [])     # 余弦距离return {
        &quot;documents&quot;: documents,
        &quot;metadatas&quot;: metadatas, 
        &quot;distances&quot;: distances,
        &quot;success&quot;: True
    }
```

**相似度计算方式**：

- 距离度量：余弦距离（Cosine Distance）
- 相似度换算：similarity = 1 - distance
- 索引算法：HNSW（分层导航小世界图）
- 搜索参数：ef=200（控制搜索精度），M=32（控制连接数量）

#### 2.2.2 BM25 算法检索

**调用路径**：

```
_bm25_search() → bm25_retriever.invoke() → BM25算法
```

**核心实现**：

# RAG系统构建实战：检索排序与界面开发

```
_bm25_search(self, query: str, top_k: int) -&gt; List[Document]:
    &quot;&quot;&quot;BM25检索&quot;&quot;&quot;try:
        if not self.retriever_manager.bm25_retriever:
            return []
        
        # 使用BM25检索器 (API兼容性处理)if hasattr(self.retriever_manager.bm25_retriever, &#x27;invoke&#x27;):
            docs = self.retriever_manager.bm25_retriever.invoke(query)
        else:
            docs = self.retriever_manager.bm25_retriever.get_relevant_documents(query)
        
        docs = docs[:top_k]
        return docs
    except Exception as e:
        self.logger.error(f&quot;BM25检索失败: {str(e)}&quot;)
        return []
```

**BM25算法底层逻辑**: ```
# BM25评分公式
score = IDF * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * (|d| / avgdl)))

# 其中:# tf: 词频 (term frequency)# IDF: 逆文档频率 (inverse document frequency)  # |d|: 文档长度# avgdl: 平均文档长度# k1: 词频饱和参数 (默认1.2)# b: 长度归一化参数 (默认0.75)
```

**系统初始化环节**: ```
_initialize_bm25_retriever(self):
    &quot;&quot;&quot;初始化BM25检索器&quot;&quot;&quot;if hasattr(BM25Retriever, &#x27;from_documents&#x27;):
        # 保留元数据的方法
        self.bm25_retriever = BM25Retriever.from_documents(self.documents)
    else:
        # 备选方案：修复元数据丢失
        texts = [doc.page_content for doc in self.documents]
        self.bm25_retriever = BM25Retriever.from_texts(texts)
        
        # 手动注入元数据for i, (retriever_doc, original_doc) in enumerate(zip(self.bm25_retriever.docs, self.documents)):
            retriever_doc.metadata = original_doc.metadata.copy()
```

#### 2.2.3 混合检索机制

**策略设计**: ```
_hybrid_search(self, query: str, top_k: int) -&gt; List[Document]:
    &quot;&quot;&quot;混合检索&quot;&quot;&quot;if self.retriever_manager.ensemble_retriever:
        # 使用LangChain的EnsembleRetriever
        docs = self.retriever_manager.ensemble_retriever.invoke(query)
        return docs[:top_k]
    else:
        # 手动组合：向量检索 + BM25检索
        vector_docs = self._vector_search(query, top_k // 2 + 1)
        bm25_docs = self._bm25_search(query, top_k // 2 + 1)
        
        # 去重合并
        seen_content = set()
        combined_docs = []
        for doc in vector_docs + bm25_docs:
            content_hash = hash(doc.page_content)
            if content_hash not in seen_content:
                seen_content.add(content_hash)
                combined_docs.append(doc)
        
        return combined_docs[:top_k]
```

**权重分配**: ```
_initialize_ensemble_retriever(self):
    &quot;&quot;&quot;初始化混合检索器&quot;&quot;&quot;
    vector_retriever = self.vector_store.as_retriever(search_kwargs={&quot;k&quot;: 10})
    
    self.ensemble_retriever = EnsembleRetriever(
        retrievers=[vector_retriever, self.bm25_retriever],
        weights=[0.7, 0.3]  # 向量检索权重70%，BM25权重30%
    )
```

### 2.3 检索后内容的排序处理

#### 2.3.1 向量空间相似度排序

**相似度计算表达式**: ```
# 余弦相似度计算
similarity = dot_product(query_vector, doc_vector) / (norm(query_vector) * norm(doc_vector))

# 距离转相似度
similarity_score = 1 - cosine_distance
```

**排序落地步骤**: ```
_format_results_enhanced(self, query: str, docs: List[Document], method: str):
    &quot;&quot;&quot;格式化检索结果&quot;&quot;&quot;
    results = []
    
    for i, doc in enumerate(docs):
        metadata = doc.metadata or {}
        
        # 生成基础评分 (基于排名位置)
        base_score = max(0.95 - (i * 0.08), 0.1)
        
        # 如果有重排序评分，使用重排序评分if &#x27;rerank_score&#x27; in metadata:
            score = metadata[&#x27;rerank_score&#x27;]
            score_type = metadata.get(&#x27;rerank_method&#x27;, &#x27;reranked&#x27;)
        else:
            score = base_score
            score_type = f&#x27;{method}_ranking&#x27;
        
        result = {
            &#x27;content&#x27;: doc.page_content,
            &#x27;score&#x27;: round(float(score), 3),
            &#x27;metadata&#x27;: metadata,
            &#x27;method&#x27;: method,
            &#x27;id&#x27;: f&quot;{method}_{i}&quot;,
            &#x27;rank&#x27;: i + 1
        }
        results.append(result)
    
    return results
```

#### 2.3.2 BM25相关性打分

**评分核心要点**:

+ 每份文档都会由算法自动生成关联度分值
+ 分值取决于词频、文档频率与文档长度
+ 输出结果按分值从高到低排序

#### 2.3.3 混合检索最终排序

**信号融合方案**: ```
# EnsembleRetriever内部实现def combine_results(vector_results, bm25_results, weights=[0.7, 0.3]):
    &quot;&quot;&quot;
    综合排名算法：
    1. 归一化各方法的分数
    2. 按权重加权平均
    3. 合并去重
    4. 重新排序
    &quot;&quot;&quot;# 1. 分数归一化
    vector_scores = normalize_scores([doc.score for doc in vector_results])
    bm25_scores = normalize_scores([doc.score for doc in bm25_results])
    
    # 2. 权重融合
    combined_scores = {}
    for i, doc in enumerate(vector_results):
        doc_id = get_doc_id(doc)
        combined_scores[doc_id] = weights[0] * vector_scores[i]
    
    for i, doc in enumerate(bm25_results):
        doc_id = get_doc_id(doc)
        if doc_id in combined_scores:
            combined_scores[doc_id] += weights[1] * bm25_scores[i]
        else:
            combined_scores[doc_id] = weights[1] * bm25_scores[i]
    
    # 3. 按综合分数排序return sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)
```

#### 2.3.4 MMR重新排序

**MMR打分模型**: ```
# MMR = λ * Relevance(query, doc) - (1-λ) * max(Similarity(doc, selected))
mmr_score = lambda_param * relevance + (1 - lambda_param) * diversity

# 其中:# λ = 0.7 (相关性权重)# relevance: 与查询的相似度# diversity: 与已选文档的差异度
```

#### 2.3.5 基于交叉编码器的重排序

**BGE模型评分详情**:

+ 所用模型：BAAI/bge-reranker-v2-m3
+ 输入格式：用户查询配合候选文档集
+ 输出指标：文档相关性分数，取值范围0~1
+ 排序方式：按照分数降序排列

**如何选择重排序策略**: ```
_select_rerank_strategy(self, query: str, docs: List[Document], mode: str) -&gt; str:
    &quot;&quot;&quot;智能选择重排序策略&quot;&quot;&quot;if mode != &quot;auto&quot;:
        return mode
    
    # 策略1: BGE API优先（高质量，≤50文档）if self.bge_api_available and len(docs) &lt;= 50:
        return &quot;bge_api&quot;# 策略2: 复杂查询强制使用BGEif len(query.split()) &gt; 8 and self.bge_api_available:
        return &quot;bge_api&quot;# 策略3: MMR适中场景（5-100文档）if 5 &lt; len(docs) &lt;= 100 and SKLEARN_AVAILABLE:
        return &quot;mmr&quot;# 策略4: 默认回退return &quot;simple&quot;
```

### 2.4 把检索内容送入LLM，产出最终答案

**完整RAG生成链路**: ```
generate_rag_answer(self, query: str, method: str = &quot;hybrid&quot;, 
                       top_k: int = 5, enable_rerank: bool = True,
                       generation_mode: str = &quot;qa&quot;) -&gt; Dict[str, Any]:
    &quot;&quot;&quot;完整的RAG问答 - 检索 + 生成&quot;&quot;&quot;# 步骤1：执行检索
    search_result = self.search(
        query=query,
        method=method,
        top_k=top_k,
        enable_rerank=enable_rerank,
        enable_llm_enhancement=False
    )
    
    if not search_result.get(&#x27;success&#x27;, False):
        return self._rag_error_response(query, &quot;检索阶段失败&quot;, search_result.get(&#x27;error&#x27;))
    
    retrieved_docs = search_result.get(&#x27;results&#x27;, [])
    
    # 步骤2：生成回答if self.rag_generator.is_available():
        try:
            mode = GenerationMode(generation_mode)
        except ValueError:
            mode = GenerationMode.QA
        
        # 调用RAG生成器
        generation_result = self.rag_generator.generate_answer(
            query=query,
            retrieved_docs=retrieved_docs,
            mode=mode
        )
        
        if generation_result.get(&#x27;success&#x27;, False):
            # 合并检索和生成结果return self._merge_rag_results(search_result, generation_result)
    
    # 回退：生成器不可用时返回检索结果摘要return self._fallback_rag_response(search_result)
```

# 界面开发

## 检索测试页面

这个页面一开始是供我自己验证RAG召回质量用的。考虑到信息量较大时，纯命令行操作不够直观，于是专门为开发与运维人员搭建了这个工具，主要用于排查RAG的召回情况。

页面里内置四种检索选项，用来对比不同检索手段的效果：

+ **混合检索**：向量占比60%、BM25占比40%，整体精度最佳
+ **高级检索**：启用MMR去重并配合BGE重排序
+ **纯向量检索**：只基于语义相似度进行检索
+ **BM25关键词检索**：依据关键词进行精确匹配

![](img/c9523cf90237e9ef67f43c45254b8760.png)

除此之外，还为维护人员准备了智能问答模块，支持多种问答场景，便于测试不同种类问题的回答质量。

在实际问答时，会切换不同的Prompt模板，引导大模型侧重不同方面：

- **直接问答模式**：直接对问题作答
- **内容概括模式**：对相关材料做总结
- **深度剖析模式**：进行深度分析
- **多维对比模式**：进行对比分析
- **关键信息提取模式**：完成信息提取

开发工作中的核心功能之一是：

**Markdown内容渲染**。因为大模型输出的是Markdown格式，若不做处理，界面上会直接暴露出一堆Markdown语法符号，阅读体验很差。

**流式回复的必要性**（RAG完整处理链条——从问题润色、向量转换、知识库检索到提示词组装及模型生成，耗时普遍偏长。如果不采用边生成边推送的方式，用户等待体验会很差）

![](img/a2da9225d94431dc22fd6b22ed59b73e.png)

###

## 批量数据处理面板

在前面提到的数据存储阶段（1.1~1.5），每个环节都是独立完成数据处理的。

实际运行RAG系统时，通常是以批次为单位导入，一次性处理多份文件。为此，我设计了管道式批量处理模块及配套界面，核心功能如下：

1. 每次可新建一个处理批次。

2. 可以从中断点继续处理失败的任务。为此加入了状态流转监控表，用来追踪进度；我选用SQLite，既方便快速开发，又免去了安装额外数据库的麻烦。

3. 依据上述监控表，页面能直接读取数据库，实时直观地显示各环节的数据量与处理进度。

![](img/1ac2241bea975097ff1d664d9c3fc8c2.png)

## 数据核验查询面板

这个查询面板非常有必要，核心目的在于校验：入库后的数据是否可用、是否有损坏。

它提供以下能力：

1. 展示当前数据集里接入了多少份文档，并支持按条件筛选，查看某篇文档下的全部分片。

2. 支持关键词搜索，并对匹配内容做高亮标记。

3. 支持删除单个分片、批量勾选多个分片，或一次性清除某篇文档的所有分片。

![](img/2f491d8aade77e1721820b210783e612.png)

##

## 智能对话交互页面

智能问答页面主要承载以下功能：

1. Markdown格式文本的渲染显示。

2. 逐字流式地输出回答。

3. 查看历史会话并继续对话（会话记录及对话状态保留）。这些信息需要持久化到SQLite数据库。

4. 展示引用的文档来源。

5. 查看具体参考文档的分块细节，用于验证知识来源是否真实，防止模型产生幻觉。

在Cursor里开发时，我踩过一个布局方面的大坑：同一个问题反复调试多次都不理想，最后不得不手动调整样式，直接找到样式文件的位置进行修改。

![](img/161edafca8665365da3b7e8b60cc2cef.png)

---

# 正式上线前仍需攻克的问题

1. 数据库需替换为生产级数据库，并与项目解耦、独立管理（目前还在用内置的Chroma及SQLite）。

2. 文档管理不能直接把文件丢进目录。我的想法是：每次上传一批待处理文件到固定的系统盘、NFS或对象存储路径，等管道的第一道工序（格式转换）完成并转移到转换后的目录后，就可以删除原始文件。

3. 缓存文件需要定期整理。从文档导入到向量转换保存，会产生不少中间文档，暂时不能完全删除，否则难以溯源；除非系统已经足够稳定，再进行彻底清理。

4. 项目的启动、停止、重启和监控机制，还需要继续优化开发。

5. 大模型和嵌入模型要有备选方案。如果该云服务商限制了API调用额度，需要能切换到其他厂商提供的同类型模型。

# 功能扩展路线图

### 兼容更多文档格式

目前这个快速实现的项目，只支持了Word格式文档的处理，接下来要把文字类文档的支持做得更完整。

计划支持md、pdf、txt等格式的纯文字处理。

对于图文混合文档，我的思路是：用合适的向量模型解析图片内容，配合图床链接保存真实的图片地址，并标注图片位置，以便与对应的文本块绑定。

### 多集合支持与分集合检索

当前只支持一个固定的documents集合。后续可以考虑基于不同类型的文档，建立不同的知识库集合。

检索时选择合适的知识库进行检索。

如果一个问题涉及多个知识库，可以拆分问题，到不同的知识库里分别检索片段，最后再由大模型统一整理结果。

#### 不同集合可指定不同嵌入模型，提升检索精度

因为现在用的bge-large-zh-v1.5嵌入模型，对中文比较友好，但遇上英文文档、中英混合文档或其他语言文档时，嵌入效果就不够理想，因为没有针对这些语言做专门的分词和训练。

所以支持新建集合时指定合适的嵌入模型，是非常有意义的改进。

#### 接入更多大模型，提升回答质量

目前直接对接的是该云服务商的API，使用的模型是Qwen系列。后续要支持更多常用平台的API和多个大模型，比如DeepSeek、GPT-4o，还要能够调用本地大模型——对于企业部署来说，本地模型的支持也非常重要。

#### 更智能的检索方案

比如对用户提问做语境补强，增加同义词检索，提升召回结果的有效性。

利用大模型判断召回内容与当前问题的关联度，自动对答案质量进行把关。

# 延伸阅读

关于RAG优化的一些探索方向，有个非常有价值的项目，可以帮助打开做RAG的思路。

https://github.com/NirDiamant/RAG_Techniques

正在持续探索中，欢迎交流~
