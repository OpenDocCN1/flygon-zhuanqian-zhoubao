# 复盘：用Cursor从0到1做一个RAG系统——一场AI编程的渐进式开发实践

> 来源：[https://fdbs3cqzmm.feishu.cn/docx/BqE1dJwvkoNXcPxbcTLcp7DMnPb](https://fdbs3cqzmm.feishu.cn/docx/BqE1dJwvkoNXcPxbcTLcp7DMnPb)

> 你好，我是方可乐。

> 一个正在深耕AI编程的30+的程序员。

> AI编程开发过100+小工具的在线网站（目标是干到500个），浏览器插件，微信小程序，AI智能体，RAG系统。

# 为什么我要做这个RAG系统？

目前很多企业都在做AI的赋能和转型，利用AI构建知识库能力，渐渐成为企业内部工具的标配。

在AI时代，想要成为AI应用开发相关的从业者，了解如何构建RAG系统，不管是出于工作需要还是学习提升自身能力，我认为都是一件很有必要的事情。

我为什么要做这件事呢？

除了以上原因，我觉得还是好奇。

好奇这整个链路都是怎么做的？好奇当前企业在做RAG的痛点在什么地方？好奇如何去解决这些痛点？

于是我携手Cursor，开始了我的RAG系统开发之旅。

---

# RAG系统是什么？

RAG 系统的全称是 **Retrieval-Augmente**d Genera**tion（检索增强生成），是一**种结合了 信息检索（Retrieval） 和 文本生成（Gene**ration） 的人工智能技术架构，常用于构建智能**问答系统、企业知识库助手、文档搜索问答系统等。它的核心目标是：让大语言模型不仅靠“记忆”（训练数据）回答问题，还能“查资料”再回答，提高准确性与时效性。

---

## RAG 系统的结构分为两大核心模块

### 检索模块（Retriever）

+   作用：从外部知识库中，检索与用户问题相关的文档或片段（称为上下文 context）。

+   方式：

+   基于关键词（如 BM25）

+   基于向量相似度（使用 Embedding + 向量数据库）

+   混合检索（Hybrid Retrieval：关键词 + 向量）

+   工具：如 FAISS、Chroma、Milvus、Weaviate 等向量数据库

### 生成模块（Generator）

+   作用：将检索回来的上下文和用户问题一并输入到大语言模型（如 GPT、ChatGLM、DeepSeek）中，生成回答。

+   通常格式为：

```
[系统提示词 + 检索上下文 + 用户问题] → LLM → 回答结果
```

## RAG 的基本流程图

```

A[用户提问] --&gt; B[文本向量化]--&gt; C[向量数据库检索相关内容]--&gt; D[拼接上下文 + 问题]--&gt; E[语言模型生成回答]
```

---

# 拆解做一个RAG系统

从上面的介绍，可以了解到，做一个RAG系统，分两条线：一、数据存放到向量数据库   二、检索知识并生成答案

数据存储这块，我分了5个步骤：

1.  文档导入

1.  文档预处理

1.  文档切块

1.  切块向量化

1.  切块数据向量化

检索这块，大概也有5个步骤：

1.  用户提问

1.  用户提问文本向量化

1.  到向量数据库检索内容

1.  对检索到的内容进行排名

1.  拼接问题+检索到的内容，发送给大模型生成规定格式/可读性较强的答案。

其实步骤都很清晰，为什么能做出来一个RAG系统的人，并不多呢？

原因在于上面的步骤，都有很多隐藏的坑。

看看我是如何挨个解决的。

---

##

## 数据存储

### 文档导入&格式转换

在处理文档的时候，一开始因为是纯python开发，就不搞文档上传这种麻烦事了，直接丢到某个目录下。然后让程序加载就行。

由于我能够找到的比较专业且规范行业文档，大多数是银行贷款相关的资料（PDD找的合集），这些文档都是docx或者是doc，所以当前的RAG系统，先优先搞定word文档这方面的内容，来做知识库。

![](img/12853aab5cfe93ed20840fdb6591d5b2.png)

我原本以为，用直接用python的库，就能够直接处理doc和docx文档，但没想到，第一次处理的时候，就给我狠狠上了一课。

#### 第一个坑：doc格式的文档无法直接解析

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

python库无法满足，需要找到另外的办法解决，通过和AI沟通，得到的建议是：

**使用 L****ibr****eOffi**ce 进行 .doc → .docx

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

在不知道LibreOffice 这个软件之前，我用cursor一直修复，一开始它也找不到解决办法，修了又修，等于白修。

后面才给我提出来说，可以用这个解决方案，但是需要我手动下载安装这个软件，然后再把代码拉起来，解析文档内容。

**第**一步处理结果：我的处理是思路是：doc文档，全部转成docx，docx文档就跳过，仅需要完成这个工作就行了。

---

### 文档预处理

预处理主要是做了这些处理：

1. 去除常见噪声内容（页眉页脚、版权信息、水印等）

2. 清理格式标记和特殊字符

3. 标准化标点符号和空白字符

4. 统一日期、时间、数字等格式

处理前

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

处理后

```
第一条 合同目的和背景

甲方与乙方就项目合作事宜，经友好协商，达成如下协议：

￥100,000.00
签署日期：2024-1-1
```

这些工作完全是由Cursor生成的代码完成的，它提供了不错的方案，代码也跑得很顺畅。

如果有其他需要定制化清除的噪音，再把新的处理方案添加进来就行。

---

### 文档切块

在RAG系统检索数据库的时候，会召回一个个的文档块，然后根据相关性，找到匹配度最高的。

所以在前面的文档切块步骤，我们如果随意分割，就会导致后面检索时召回的块质量不高。

说白了，就是检索不到自己真正想要的答案。

因此

#### 第二个坑来了：不同类型的文档，怎么处理？

总不能每个文档都用固定长度或者分割符号来进行切割吧。这样对于文档的前置处理要求就太高了。

我采用了LangChain 框架的分割方案，提供了一个相对强行切割，更加"智能"的方案。

LangChain 采用分级分割策略，按以下优先级顺序进行文本分割：

1.  首选分割符 \n\n：按段落分割（双换行符）

1.  次选分割符 \n：按行分割（单换行符）

1.  备选分割符 ：按空格分割（单词边界）

1.  最后分割符 ""：强制字符分割

然后分割块大小为500，相邻块重叠100。

其实分割块的大小，可以根据实际文档内容和向量模型的输入长度来决定，包括重叠字符也是。

最好的办法就是具体问题，具体分析处理，没有硬性的规定参数。

```
chunk_size=500,     # 每个块目标大小为500字符
chunk_overlap=100   # 相邻块之间重叠100字符
```

调用的参考代码

```
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=overlap,
    separators=[&quot;\n\n&quot;, &quot;\n&quot;, &quot; &quot;, &quot;&quot;]
)
chunks_text = text_splitter.split_text(full_text)
```

###

完成切块后的内容，需要保存到临时过程文档中。

用于下一步的向量化处理，再进行文档加载。

难道不能根据实际的语义来进行分块吗？

从技术角度上看，是可以的，但性价比不高，除非有非常高精准度的文本要求。

可以调用向量模型处理，进行更好的语义分割。

但相比算法处理，模型的处理速度会慢很多，且会消耗更多的模型token。

如果是自己部署的向量模型，顶多花费点时间，如果是收费的API，代价就要昂贵许多了。

---

### 文档向量化

在上一步我们完成了切块，这一步要做的是将哪些块，挨个进行向量化，然后用于存入数据库。

这里就涉及向量化模型的选型以及和向量数据库的匹配。

我向Cursor提问，基于我当前项目，找到最合适的向量模型，推荐的是BAAI的BGE系列。

刚好硅基流动有提供免费的API，所以我直接使用bge-large-zh-v1.5，毕竟这个模型是最常用的。

如果是本地部署了向量模型，也可加载本地模型来进行向量化处理，但是要注意有些向量模型对GPU显存有要求，没独立显卡或者显卡比较差的就别瞎折腾了。

除了中文领域，AI给我推荐的主流向量模型

**已经选定了用硅基流动API去调用BGE-**large-zh-v1.5这个向量模型，剩下的就交给Cursor就行了。

让Cursor分别完成：

1.  加载需要向量化的切块文本内容

1.  发送文本内容，调用硅基流动API，获取返回的向量值。

1.  向量值临时保存起来到文档中。

完成这一块的工作，就可以继续数据存储的最终步骤，将向量数据存入到向量数据库中。

---

### 切块数据向量化

向量数据存储到数据库中，我们这里需要用到向量数据库，需要考虑下，向量数据库的选型。

就像我们在选关系型数据库的时候一样，是选mysql，Oracle，还是PgSql之类的。

因为Chroma数据库非常轻量，适合进行快速原型的开发，我直接就选择这个方案了。

数据入库，大概是下面这些处理流程：

####  **数据准备过程**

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

#### **向量数据库的"表结构"**

在ChromaDB中，每一"行"数据包含以下4个固定字段：

| 字段名 | 数据类型 | 作用 | 示例 |
| --- | --- | --- | --- |
| ids | List[str] | 唯一标识符 | [&quot;doc_0_a1b2c3d4&quot;, &quot;doc_1_e5f6g7h8&quot;] |
| embeddings | List[List[float]] | 向量数据 | [[0.1, -0.2, 0.3, ...], [0.4, 0.1, -0.5, ...]] |
| documents | List[str] | 原始文本 | [&quot;合同第一条款内容...&quot;, &quot;合同第二条款内容...&quot;] |
| metadatas | List[Dict] | 元数据 | [{&quot;source_document&quot;: &quot;合同.docx&quot;, ...}, {...}] |

#### **具体插入操作**

```
self.collection.add(
    ids=batch_ids,              # 唯一标识符列表
    embeddings=batch_embeddings, # 向量数据列表  
    documents=batch_documents,   # 原始文本列表
    metadatas=batch_metadatas   # 元数据列表
)
```

#### **实际数据示例**

##### **输入数据（来自向量化步骤）**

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

##### **转换后的ChromaDB格式**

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

##### **字段对应关系**

```
# 原始数据 → ChromaDB字段的映射
原始数据字段               ChromaDB字段
vectors[i][&quot;content&quot;]  →  documents[i]     # 文档内容
vectors[i][&quot;vector&quot;]   →  embeddings[i]    # 向量数据
vectors[i][&quot;metadata&quot;] →  metadatas[i]     # 元数据（经过清理）
自动生成的UUID         →  ids[i]          # 唯一标识符
```

#### **分批插入机制**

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

###

#### **用关系数据库类比**

如果用SQL表结构来理解：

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

**插入数据相当于**：

```
INSERT INTO documents (id, content, embedding, source_document, chunk_type, batch_id, store_timestamp)
VALUES 
(&#x27;doc_0_a1b2c3d4&#x27;, &#x27;第一条 合同双方...&#x27;, [0.123, -0.456, ...], &#x27;合同模板.docx&#x27;, &#x27;langchain&#x27;, &#x27;批次_20250128&#x27;, &#x27;2025-01-28T12:34:56&#x27;),
(&#x27;doc_1_e5f6g7h8&#x27;, &#x27;第二条 违约责任...&#x27;, [0.321, -0.654, ...], &#x27;合同模板.docx&#x27;, &#x27;langchain&#x27;, &#x27;批次_20250128&#x27;, &#x27;2025-01-28T12:34:57&#x27;);
```

#### 向量数据库存储的核心

1.  **准备4类数据**：IDs、向量、文档、元数据

1.  **批量插入**：collection.add(ids=..., embeddings=..., documents=..., metadatas=...)

1.  **字段对应**：原始数据的不同部分映射到ChromaDB的固定字段结构

---

上半部分，完成了文档向量化入库。这部分内容，其实技术含量不高。

主要的麻烦还是在于技术选型和文档处理上，顶多花费点时间。

下半部分的检索，即使是有技术方案，但也不一定能够把准确度做到很高，至于为什么，继续跟着实操过程看看。

---

## 提问检索

### 用户提问

先调用LLM，优化问题，增加后续命中正确文档块的成功率。

要查对内容，必须先提对问题，不然就是白搭。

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

### **2.2  向量数据库检索内容**

#### **2.2.1 向量相似度检索**

**调用路径**:

```
_vector_search() → similarity_search() → ChromaDB.query()
```

**核心实现**:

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

**ChromaDB内部流程**:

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

**相似度计算**:

+   **距离度量**: 余弦距离 (Cosine Distance)

+   **相似度转换**: similarity = 1 - distance

+   **索引算法**: HNSW (Hierarchical Navigable Small World)

+   **搜索参数**: ef=200 (搜索精度), M=32 (连接数)

#### **2.2.2 BM25算法检索**

**调用路径**:

```
_bm25_search() → bm25_retriever.invoke() → BM25算法
```

**核心实现**:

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

**BM25算法原理**:

```
# BM25评分公式
score = IDF * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * (|d| / avgdl)))

# 其中:# tf: 词频 (term frequency)# IDF: 逆文档频率 (inverse document frequency)  # |d|: 文档长度# avgdl: 平均文档长度# k1: 词频饱和参数 (默认1.2)# b: 长度归一化参数 (默认0.75)
```

**初始化过程**:

```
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

#### **2.2.3 Hybrid检索**

**混合策略**:

```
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

**权重配置**:

```
_initialize_ensemble_retriever(self):
    &quot;&quot;&quot;初始化混合检索器&quot;&quot;&quot;
    vector_retriever = self.vector_store.as_retriever(search_kwargs={&quot;k&quot;: 10})
    
    self.ensemble_retriever = EnsembleRetriever(
        retrievers=[vector_retriever, self.bm25_retriever],
        weights=[0.7, 0.3]  # 向量检索权重70%，BM25权重30%
    )
```

### **2.3 对检索到的内容进行排名**

#### **2.3.1 向量相似度排名**

**相似度计算公式**:

```
# 余弦相似度计算
similarity = dot_product(query_vector, doc_vector) / (norm(query_vector) * norm(doc_vector))

# 距离转相似度
similarity_score = 1 - cosine_distance
```

**排名实现**:

```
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

#### **2.3.2 BM25排名**

**BM25评分机制**:

+   BM25算法自动计算每个文档的相关性分数

+   分数基于词频、文档频率和文档长度

+   结果按BM25分数降序排列

#### 2.3.3 Hybrid综合排名

**权重融合策略**:

```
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

#### **2.3.4 MMR重排序**

**MMR评分公式**:

```
# MMR = λ * Relevance(query, doc) - (1-λ) * max(Similarity(doc, selected))
mmr_score = lambda_param * relevance + (1 - lambda_param) * diversity

# 其中:# λ = 0.7 (相关性权重)# relevance: 与查询的相似度# diversity: 与已选文档的差异度
```

#### 2.3.5 Rerank向量模型重排序

**BGE重排序评分**:

+   **模型**: BAAI/bge-reranker-v2-m3

+   **输入**: 查询 + 候选文档列表

+   **输出**: 每个文档的相关性分数 (0-1)

+   **排序**: 按相关性分数降序排列

+

**重排序策略选择**:

```
_select_rerank_strategy(self, query: str, docs: List[Document], mode: str) -&gt; str:
    &quot;&quot;&quot;智能选择重排序策略&quot;&quot;&quot;if mode != &quot;auto&quot;:
        return mode
    
    # 策略1: BGE API优先（高质量，≤50文档）if self.bge_api_available and len(docs) &lt;= 50:
        return &quot;bge_api&quot;# 策略2: 复杂查询强制使用BGEif len(query.split()) &gt; 8 and self.bge_api_available:
        return &quot;bge_api&quot;# 策略3: MMR适中场景（5-100文档）if 5 &lt; len(docs) &lt;= 100 and SKLEARN_AVAILABLE:
        return &quot;mmr&quot;# 策略4: 默认回退return &quot;simple&quot;
```

### 2.4 整合内容发给LLM生成最终回答

**RAG生成流程**:

```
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

---

# 界面开发

## 检索测试界面

这个界面一开始是用于给我自己测试RAG的返回效果的，因为信息量比较大，纯命令行交互不是很友好，开发了这个界面给自己用。定位是给开发&维护人员检查RAG召回效果用的。

主要在界面上，提供了四个检索方法的选项，测试不同方法的召回效果：

+   **混合检索**：向量(60%) + BM25(40%)，最佳精度

+   **高级检索**：MMR去重 + BGE重排序

+   **向量检索**：纯语义相似度检索

+   **BM25检索**：关键词精确匹配

![](img/c9523cf90237e9ef67f43c45254b8760.png)

维护人员的智能问答模块，支持多种问答模式，用于测试不同类型问答的回答效果。

在问答时，使用不同的Prompt内容，优化LLM的回答重点：

**- 问答模式：直接回答问题**

**- 摘要模式：总结相关内容**

**- 分析模式：深度分析**

**- 对比模式：对比分析**

**- 提取模式：信息提取**

开发的重点功能有：

**Markdown文本渲染**（LLM返回的内容是markdown格式的，不处理会展示一堆Markdown语法标签）

**流式输出**（问题优化➡️问题向量化➡️召回知识库内容➡️整合提示词调用LLM获取回答，这整个链路耗时太长了，不用流式输出的话，用户体验不好）

![](img/a2da9225d94431dc22fd6b22ed59b73e.png)

###

## 管道批量工作界面

在【数据存储1.1~1.5】中，每一步，我们都对数据进行了单独的处理和操作。

但是我们正常使用这个RAG系统，肯定是需要多批次，且每批次对多个文档进行入库处理的。

所以有了这个管道处理的功能和界面：

1.  支持每次处理新增一个批次。

1.  支持选择批次断点处理，在失败的地方继续。这里需要引入一个流转状态监控表，用于跟进处理进度，这里我直接采用SqLite数据库，用于支持快速开发，省去了安装其他的数据库的麻烦。

1.  基于2，能够查询数据库，实时直观地展示每个步骤的数据数量和处理进度。

![](img/1ac2241bea975097ff1d664d9c3fc8c2.png)

## 数据库查询界面

**这个**界面功能是很有必要的，主要目的，是验证。验证入库后的数据，是否可用，是否存在损坏。

主要有这些能力：

1.  展示数据集当前录入了多少个文档，并且支持筛选查询文档的所有相关块。

1.  支持关键字搜索和高亮展示。

1.  支持删除单个块，勾选的多个块，或者整个文档的相关块。

![](img/2f491d8aade77e1721820b210783e612.png)

##

## 智能问答界面

问答界面主要解决这几个功能：

1.  Markdown文本渲染

1.  流式输出

1.  历史会话查看和继续聊天（上下文保存），相关的会话信息和上下文信息，需要持久化到SqLite数据库中。

1.  展示参考文档来源

1.  查看具体参考文档的块信息（验证知识来源的真实性，确保不是AI瞎编的答案）

**这里在用Cursor开发的时候，遇到一个很坑的点，就是它的布局**，连续对话了N遍，同一个问题一直没调好。

最终还是人工介入，自己找到样式的位置进行调整。

![](img/161edafca8665365da3b7e8b60cc2cef.png)

---

# 完全上生产环境待解决的问题

1.  数据库要改为生产级的数据库，和项目分离，单独管理（当前用的是内置的Chroma和SqLite）

1.  文档管理目前是直接丢到目录里，这个肯定不行，我的想法是每次上传一整批要处理的文档到固定的系统盘/NFS/OSS路径下处理，完成管道的第一道工序后（格式转换完成会转移到转换后的目录），就可以完全移除这些文档。

1.  临时文件的定时归档。从文档导入到向量化保存有较多的中间文档，还不能完全删除，不好朔源，除非系统已经相当稳定的情况下再进行完全的删除。

1.  项目的启动，停止，重启，监控，还需要进行优化开发。

1.  LLM和向量模型，要有plan B，如果硅基流动限制了api调用额度，需要换成其他厂商提供的同类型模型。

---

# 拓展规划

### 支持更多类型文档的处理

目前这个快速实现的项目，仅支持了docx和doc文件的处理，尽可能将文字类的处理完善起来。

支持：md/pdf/txt 这些类型文档的纯文字处理。

图文混合文档这方面，我的想法是图片解释（用合适的向量模型做解析转）+图床链接（保存真实图片地址）+图片位置标注(用于绑定当前文本块内容)。

### 支持拓展集合，分集合查询

当前的集合只支持一个固定documents，后续可以考虑基于不同类型的文档，建立不同的集合知识库。

在检索的时候，选择合适的知识库进行检索。

甚至如果一个问题涉及多个知识库，可以拆分问题，到不同的知识库里面检索片段，最后再由LLM统一整理结果。

#### 支持集合指定不同向量模型，提升不同类型文档精准程度

因为现在用的bge-large-zh-v1.5这个向量模型，可能只是中文友好，但是遇上英文文档，中英混合文档甚至其他语言的文档，向量化的时候，效果没那么好（因为没专门针对这类语言做专门的分词向量化训练）。

所以支持新集合指定适合的向量模型，是很有意义的一个处理。

#### 支持更多LLM提升回答效果

当前是直接接入了硅基流动的API，使用的模型是 Qwen/QwQ-32B。后续要能够支持多个常用平台的api和多个LLM的支持，比如DeepSeek，GPT-4o这些，还有本地LLM的调用。对于企业部署，基本上都是调用本地LLM，这块也是蛮重要的。

#### 支持更加人性化的检索方案

比如针对用户问题的上下文增强，增加同义表达检索，增加更有有效结果的召回。

用LLM判断召回内容是否和当前问题有关联，自动对答案进行质检。

---

# 阅读拓展

关于RAG优化的一些探索方向，很有价值的一个项目，可以帮助打开做RAG的思路。

https://github.com/NirDiamant/RAG_Techniques

---

继续折腾中，欢迎交流~