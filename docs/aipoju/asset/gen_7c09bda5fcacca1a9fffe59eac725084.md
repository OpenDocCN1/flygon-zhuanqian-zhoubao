非AI专业也能做！用CLIP和Redis打造图片搜索引擎

```python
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
```

拿到一张图，先用模型把它编码成特征向量，存成二进制形式。接着在 Redis 里构建向量索引，用 KNN 算法检索最接近的 5 条记录。跑完之后你会发现，原图自己先被召回来，紧接着就是几张特征相近的图片，效果相当不错。

[PRE0]

[PRE1]

[PRE2]

## 六）CLIP 图像内容识别

CLIP 另一招是“看图说话”式的零样本分类。给定一张照片和一组候选词，模型能算出每个词与图像匹配的概率分布。本次用的候选词是：dog、cat、night、astronaut、man、smiling、wave、smiling man wave。

[PRE3]

```python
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
```

运行结果显示，“微笑的男人挥手”（smiling man wave）的概率最高，达到 0.9482，完全符合图中实际内容。其他词如 dog、cat、astronaut 等概率都很低。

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

## 七）基于文本的语义图片检索

把文字也变成向量，丢进 Redis 做向量检索，就能实现“以文搜图”。代码里需要额外引入 CLIPTokenizer，先对文本编码，再拿 embedding 去查询图片索引。

```python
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
```

搜索“smiling man”的 Top 5 结果，证实了语义搜图的可行性。

[PRE4]

换个词试试，搜索“Say hello”，系统同样检索到了那张大笑挥手的照片。

[PRE5]

# 三、项目复盘

完整代码已开源：https://github.com/hehan-wang/simple-image-search-engine

AI 发展得很快，哪怕不是机器学习专业出身，也能用现成模型做出有趣且有价值的项目。我想分享几点体会：

1. 入门可以从调接口开始，但千万别只会调接口。OpenAI API 上手快，适合快速出 Demo，但思维不能被局限在接口里。HuggingFace 上有大量好玩的模型，很多在 CPU 上就能跑，动手试试你会发现并没有那么难。

2. 向产品化思考。我们这里只是拿一部电影做了演示，如果喂入大量影片，再配一个普通用户能用的 UI 界面，这里面的商业价值非常可观。

最后，要感谢**洋哥**搭建了“破局”国内最大 AI 交流平台。在其他社群鲜有优质内容输出的当下，破局始终在分享精华帖，随便拿出一篇都能吊打市面上千元以上的课程。洋哥用心经营社群，举办线下峰会、航海、快闪等活动。

同时也要感谢**皮特老师**主办“AI 之心”活动，帮我们把控文章质量。