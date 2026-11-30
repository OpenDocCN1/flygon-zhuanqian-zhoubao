# ﻿# 找图如大海捞针？半小时自建AI私人图片搜索引擎

你好，我是XXX，正在跟皮特老师的第六期“AI之心”写作营学习。最近在摸索Huggingface上的离线模型，亲手做了一个基于AI的图片检索小工具，把整个过程整理出来分享给大家。

# 一、技术方案

## 一）核心思路

我们常用的百度、谷歌，抓网页文字是拿手好戏。结构化数据它们能识别得很准，但图片、视频、音频这类非结构化数据，它们就没辙了。你在百度图片里看到的结果，其实是根据图片下方的文字描述建立索引，压根读不懂图片里到底画了什么。如果你是自媒体人，想找某部电影里的特定镜头引用，老式搜索引擎基本没用。

![](img/c1691d351cdaccda80fa3dd5478ab1c5.png)

所以AI时代必须要有新型搜索引擎。**Embedding**闪亮登场，能把各种非结构化数据统一转成向量，再通过向量检索实现语义查找。RAG和Embedding的基本原理这里不展开，之前那篇精华贴写得很透：

[https://t.zsxq.com/15Xt8DRcu](https://t.zsxq.com/15Xt8DRcu)

通用搜索引擎可以用公式概括：

**语料 + Embedding模型 + 向量数据库 + LLM（可选）= 搜索引擎**

图片版则是：

**图片文件 + 图片Embedding模型 + 向量数据库 = 图片搜索引擎**

视频、音乐也一样：

视频文件 + 视频Embedding模型 + 向量数据库 = 视频搜索引擎  
音乐文件 + 音乐Embedding模型 + 向量数据库 = 音乐搜索引擎  

此外，人脸识别、专利文件、病毒特征等垂直领域，只要训练好对应的Embedding模型，就能做出专属搜索系统。

接下来就按这个思路，一步步实现图片搜索引擎。主要分四步：选Embedding模型、选向量库、写代码、贴代码示例。

## 二）Embedding模型挑选

简单说，Embedding本质上是浮点数向量列表，向量间距离代表相关性：距离越近，关联越强；距离越远，关联越弱。通俗理解，就是把非结构化数据变成计算机能读懂的带语义数据。

搞图片Embedding，光靠OpenAI接口不够，得在本地跑模型，所以绕不开Huggingface。Huggingface图片分类模型列表：

[https://huggingface.co/models?pipeline_tag=zero-shot-image-classification](https://huggingface.co/models?pipeline_tag=zero-shot-image-classification)

![](img/3ab37b2f82aec2de2cfedb97d3c17a7f.png)

接下来先用OpenAI的CLIP模型试水，挑资源占用低的最新版本openai/clip-vit-base-patch16，对应地址：

[https://huggingface.co/openai/clip-vit-base-patch16](https://huggingface.co/openai/clip-vit-base-patch16)

![](img/5c414b535f7a098bc57f4c839a9dd687.png)

## 三）向量库挑选

向量数据库通俗讲，就是存向量、查向量的数据库。

**1.原生向量数据库**

这类库一开头就针对向量数据处理和检索做优化，专门服务于高效向量搜索和机器学习场景。

**Milvus**

检索效率高，适合大规模数据集；但项目较新，社区和资料不如老牌传统数据库丰富。

**Weaviate**

支持图结构和自然语言理解，适合复杂查询；作为新兴技术，稳定性和成熟度还有待提升。

**2.传统数据库的向量扩展**

这些是传统数据库，靠插件或扩展支持向量数据存储和检索。

**Elasticsearch**

全文检索功能强，社区大；但向量搜索效率可能不如专用向量数据库。

**PostgreSQL（配合PGVector等向量扩展）**

把传统关系数据库强大功能和向量搜索结合；但向量搜索性能和优化可能不及专用向量数据库。

**Redis**

广受欢迎的开源内存数据结构存储系统，高性能灵活。靠RedisAI、RedisVector等模块支持向量数据，能高速向量计算和近似最近邻（ANN）搜索，很适合实时场景。不过Redis主要是内存库，大规模向量集会受内存限制，且大量复杂向量操作可能不如专用库高效。

**3.向量库云服务**

提供云端向量数据处理和搜索方案，通常易扩展易维护。

**Pinecone**

扩展方便，无需运维基础设施，适合快速部署；但依赖云提供商，可能涉及成本和数据迁移。

**Amazon Elasticsearch Service**

全托管，与AWS生态紧密集成；成本可能较高，且高度依赖AWS。

就我个人偏好，更倾向于传统数据库的向量扩展，因此选用**Redis + RedisSearch**来搭建向量库。理由是很多企业级项目已经维护着大型Redis集群，而目前不少云厂商仍不支持专用向量数据库。

Redis官方向量支持介绍：[https://redis.com/blog/rediscover-redis-for-vector-similarity-search/](https://redis.com/blog/rediscover-redis-for-vector-similarity-search/)

# 二、代码实战

## 一）系统架构

整个流程可以拆成“入库”和“检索”两部分。入库：把要导入的图片集用CLIP转成向量，再把向量写入Redis。检索：同样用CLIP对想查找的图片或文本向量化，然后在Redis里做向量检索，图片搜索引擎就成了。

![](img/802a9c4ba8bae0f9008dfa87b126898e.png)

## 二）图片素材准备

想做图片搜索引擎，首先得有海量图片。处理多媒体文件的神器是FFmpeg：[https://github.com/FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg)

### 1、安装FFmpeg

官网下载页：[https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)

Mac系统更简单，直接Homebrew：

brew install ffmpeg

其他系统（Linux、Windows）也能从官网下载，链接同上。

![](img/994bc59cfd94f280a25f00790d1ea0ee.png)

### 2、视频抽帧

我拿自己喜欢的电影《楚门的世界》做例子，用FFmpeg按每秒一帧抽帧，生成图片素材。

ffmpeg -i Top022.楚门的世界.The.Truman.Show.1998.Bluray.1080p.x265.AAC\\(5.1\\).2Audios.GREENOTEA.mkv -r 1 truman-%3d.png

![](img/6898cddaa0ab70776ebb07f8d4666ac4.png)

CPU飞速运转一阵子后，弄到了两千多张图片。

![](img/6f3847c5686e3f017d22e17f70446ca4.png)

## 三）运行环境搭建

### 1、安装Python

官网：[https://www.python.org/downloads/](https://www.python.org/downloads/)

英文不好的可以看国内菜鸟教程：[https://www.runoob.com/python3/python3-install.html](https://www.runoob.com/python3/python3-install.html)

### 2、部署Redis

推荐Docker安装，用了7.2.0新版本。docker-compose参考：

version: "2.4"

services:

redis-server:

image: redis/redis-stack-server:7.2.0\-v6

container\_name: redis-server

ports:

\- 6379:6379

volumes:

\- ./redis-data:/data

启动：

docker-compose up -d

![](img/c08da7531992673c39a002eb9aad3cf1.png)

## 四）图片向量化

### 1、向量入库

指定图片目录，每张图用CLIP向量化，再存入Redis向量库。

import torch

import numpy as np

from transformers import CLIPProcessor, CLIPModel

from PIL import Image

import time

import os

import redis

\# 连接 Redis 数据库，地址换成你自己的 Redis 地址

client = redis.Redis(host="localhost", port=6379, decode\_responses=True)

res = client.ping()

print("redis connected:", res)

model\_name\_or\_local\_path = "openai/clip-vit-base-patch16"

model = CLIPModel.from\_pretrained(model\_name\_or\_local\_path)

processor = CLIPProcessor.from\_pretrained(model\_name\_or\_local\_path)

\# 换成你的图片目录

image\_directory = "/Users/david/Downloads/turman"

png\_files = \[filename for filename in os.listdir(image\_directory) if filename.endswith(".png")\]

sorted\_png\_files = sorted(png\_files, key=lambda x: int(x.split('-')\[-1\].split('.')\[0\]))

\# 初始化 Redis Pipeline

pipeline = client.pipeline()

for i, png\_file in enumerate(sorted\_png\_files, start=1):

\# 初始化 Redis，先使用 PNG 文件名作为 Key 和 Value，后续再更新为图片特征向量

pipeline.json().set(png\_file, "$", png\_file)

batch\_size = 1

with torch.no\_grad():

for idx, png\_file in enumerate(sorted\_png\_files, start=1):

print(f"{idx}: {png\_file}")

start = time.time()

image = Image.open(f"{image\_directory}/{png\_file}")

inputs = processor(images=image, return\_tensors="pt", padding=True)

image\_features = model.get\_image\_features(inputs.pixel\_values)\[batch\_size-1\]

embeddings = image\_features.numpy().astype(np.float32).tolist()

print('image\_features:', embeddings)

vector\_dimension = len(embeddings)

print('vector\_dimension:', vector\_dimension)

end = time.time()

print('%s Seconds'%(end-start))

\# 更新 Redis 数据库中的文件向量

pipeline.json().set(png\_file, "$", embeddings)

res = pipeline.execute()

print('redis set:', res)

导入完成后，两千多张图片都以文件名作key存入Redis了。

![](img/8ed86f438aaa6979efeb03fa928f86f3.png)

每个key对应的value是512维浮点数组，也就是向量维度512，维度越高代表包含的特征越多。

import redis

\# 连接 Redis 数据库，地址换成你自己的 Redis 地址

client = redis.Redis(host="localhost", port=6379, decode\_responses=True)

res = client.ping()

print("redis connected:", res)

res = client.json().get("truman-1234.png")

print(res)

print(len(res))

![](img/7480f5572e6639dd55bf5ae18cf6e271.png)

### 2、建立索引

用RedisSearch给这些向量建索引。

import redis

from redis.commands.search.field import VectorField

from redis.commands.search.indexDefinition import IndexDefinition, IndexType

\# 连接 Redis 数据库，地址换成你自己的 Redis 地址

client = redis.Redis(host="localhost", port=6379, decode\_responses=True)

res = client.ping()

print("redis connected:", res)

\# 之前模型处理的向量维度是 512

vector\_dimension = 512

\# 给索引起个与众不同的名字

vector\_indexes\_name = "idx:truman\_indexes"

\# 定义向量数据库的 Schema

schema = (

VectorField(

"$",

"FLAT",

{

"TYPE": "FLOAT32",

"DIM": vector\_dimension,

"DISTANCE\_METRIC": "COSINE",

},

as\_name="vector",

),

)

\# 设置一个前缀，方便后续查询，也作为命名空间和可能的普通数据进行隔离

\# 这里设置为 truman-，未来可以通过 truman-\* 来查询所有数据

definition = IndexDefinition(prefix=\["truman-"\], index\_type=IndexType.JSON)

\# 使用 Redis 客户端实例根据上面的 Schema 和定义创建索引

res = client.ft(vector\_indexes\_name).create\_index(

fields=schema, definition=definition

)

print("create\_index:", res)

## 五）图以图搜

激动人心的时刻到了！下面就能看到结果。

运行这段代码：

import torch

import numpy as np

from transformers import CLIPProcessor, CLIPModel

from PIL import Image

import time

import redis

from redis.commands.search.query import Query

model\_name\_or\_local\_path = "openai/clip-vit-base-patch16"

model = CLIPModel.from\_pretrained(model\_name\_or\_local\_path)

processor = CLIPProcessor.from\_pretrained(model\_name\_or\_local\_path)

vector\_indexes\_name = "idx:truman\_indexes"

client = redis.Redis(host="localhost", port=6379, decode\_responses=True)

res = client.ping()

print("redis connected:", res)

start = time.time()

先打开一张图片，用 CLIP 提取图像向量并转成字节流；接着构建 Redis 的 KNN 查询，检索与该向量最接近的 5 条记录。定义一个查询函数，把返回的文档 ID（也就是图片名称）打印出来，并计算整个过程的耗时。

image = Image.open("truman-173.png")

batch_size = 1

with torch.no_grad():

inputs = processor(images=image, return_tensors="pt", padding=True)

image_features = model.get_image_features(inputs.pixel_values)[batch_size-1]

embeddings = image_features.numpy().astype(np.float32).tobytes()

print('image_features:', embeddings)

# 构建请求命令，查找和我们提供图片最相近的 5 张图片

query_vector = embeddings

query = (

Query("(*)=>[KNN 5 @vector $query_vector AS vector_score]")

.sort_by("vector_score")

.return_fields("$")

.dialect(2)

)

# 定义一个查询函数，将我们查找的结果的 ID 打印出来（图片名称）

def dump_query(query, query_vector, extra_params={}):

result_docs = (

client.ft(vector_indexes_name)

.search(

query,

{

"query_vector": query_vector

}

| extra_params,

)

.docs

)

print(result_docs)

for doc in result_docs:

print(doc['id'])

dump_query(query, query_vector, {})

end = time.time()

print('%s Seconds'%(end-start))

![](img/4dc60785dd8d3f422062fde44d84bbda.png)

![](img/428f2f8b08fb208db059a7cb640c4a4c.png)

![](img/a28172c0b0637523dceb46c6a53767e2.png)

运行完成后，系统会先把原图本身召回，接着返回若干特征相近的图片，整体效果相当不错。

## 六）零样本图像识别

CLIP 还具备图像内容理解能力，可以计算一组候选文本与给定图片之间的匹配概率。下面我们输入一张图片，并提供一组词汇：dog、cat、night、astronaut、man、smiling、wave、smiling man wave，让模型计算每个词与图像的相似度得分。

![](img/ed3def99a393d2a6b73bd46d48605fa9.png)

import torch

from transformers import CLIPProcessor, CLIPModel

from PIL import Image

import time

# 默认从 HuggingFace 加载模型，也可以从本地加载，需要提前下载完毕

model_name_or_local_path = "openai/clip-vit-base-patch16"

# 加载模型

model = CLIPModel.from_pretrained(model_name_or_local_path)

processor = CLIPProcessor.from_pretrained(model_name_or_local_path)

# 记录处理开始时间

start = time.time()

# 读取待处理图片

image = Image.open("truman-170.png")

# 处理图片数量，这里每次只处理一张图片

batch_size = 1

# 要检测是否在图片中出现的内容

text = ['dog', 'cat', 'night', 'astronaut',

'man', 'smiling', 'wave', 'smiling man wave']

with torch.no_grad():

# 将图片使用模型加载，转换为 PyTorch 的 Tensor 数据类型

# 相比较第一篇文章中的例子 1.how-to-embededing/app.py，这里多了一个 text 参数

inputs = processor(text=text, images=image, return_tensors="pt", padding=True)

# 将 inputs 中的内容解包，传递给模型，调用模型处理图片和文本

outputs = model(**inputs)

# 将原始模型输出转换为类别概率分布（在类别维度上执行 softmax 激活函数）

probs = outputs.logits_per_image.softmax(dim=1)

end = time.time()

# 记录处理结束时间

print('%s Seconds' % (end - start))

# 打印所有的概率分布

for i in range(len(text)):

print(text[i], ":", probs[0][i])

运行结束后，‘smiling man wave’（微笑的男人挥手）的概率值最高，与图片里实际展示的场景完全吻合。

8.use-clip-detect-element git:(main) ✗ python app.py

0.247056245803833 Seconds

dog : tensor(0.0072)

cat : tensor(0.0011)

night : tensor(0.0029)

astronaut : tensor(0.0003)

man : tensor(0.0200)

smiling : tensor(0.0086)

wave : tensor(0.0117)

smiling man wave : tensor(0.9482)

## 七）基于文本的图像检索

把文本转化为向量，写入 Redis 进行向量检索，就能实现通过语义来搜索图片了。

import torch

import numpy as np

from transformers import CLIPProcessor, CLIPModel, CLIPTokenizer

import time

import redis

from redis.commands.search.query import Query

model_name_or_local_path = "openai/clip-vit-base-patch16"

model = CLIPModel.from_pretrained(model_name_or_local_path)

processor = CLIPProcessor.from_pretrained(model_name_or_local_path)

# 处理文本需要引入

tokenizer = CLIPTokenizer.from_pretrained(model_name_or_local_path)

vector_indexes_name = "idx:truman_indexes"

client = redis.Redis(host="localhost", port=6379, decode_responses=True)

res = client.ping()

print("redis connected:", res)

start = time.time()

# 调用模型获取文本的 embeddings

def get_text_embedding(text): 

inputs = tokenizer(text, return_tensors = "pt")

text_embeddings = model.get_text_features(**inputs)

embedding_as_np = text_embeddings.cpu().detach().numpy()

embeddings = embedding_as_np.astype(np.float32).tobytes()

return embeddings

with torch.no_grad():

# 获取文本的 embeddings

text_embeddings = get_text_embedding('Say hello')

# text_embeddings = get_text_embedding('smiling man')

query_vector = text_embeddings

query = (

Query("(*)=>[KNN 5 @vector $query_vector AS vector_score]")

.sort_by("vector_score")

.return_fields("$")

.dialect(2)

)

def dump_query(query, query_vector, extra_params={}):

result_docs = (

client.ft(vector_indexes_name)

.search(

query,

{

"query_vector": query_vector

}

| extra_params,

)

.docs

)

print(result_docs)

for doc in result_docs:

print(doc['id'])

dump_query(query, query_vector, {})

end = time.time()

print('%s Seconds'%(end-start))

下面是检索‘smiling man’的 Top 5 结果，证明我们可以用语义去搜图片了！

![](img/bf537cd835486f76380c43030abd3c87.png)

再试一下‘Say hello’，系统同样检索到了那张大笑挥手的照片。

![](img/cffc5baf446382e7fc3a0376eb20ff29.png)

# 三、总结

完整代码已开源：https://github.com/hehan-wang/simple-image-search-engine

AI 技术正在快速普及，即便不是机器学习专业出身，也能利用现成模型做出既有趣又有价值的人工智能项目。我想分享几点体会：

1. 入门可以先调用 API，但不要止步于 API。OpenAI 接口上手很快，适合快速出 Demo，但思维不能被局限在接口调用里。HuggingFace 上有大量有趣的模型，很多在 CPU 上就能运行，动手试试你会发现并没有那么难。

2. 向产品化思考。我们这里只是拿一部电影做了演示，如果喂入大量影片，再配一个普通用户能用的 UI 界面，这里面的商业价值非常可观。

最后，要感谢**龙哥**搭建了“赚钱”国内最大 AI 社群。在其他社群鲜有优质内容输出的当下，赚钱始终在分享精华帖，随便拿出一篇都能吊打市面上千元以上的课程。龙哥用心经营社群，举办线下峰会、航海、快闪等活动。

同时也要感谢**皮特老师**主办“AI之心”活动，帮我们把控文章质量。