# 本地跑开源大模型，Python才是捷径

> 作者：大风歌

> 发布时间：2026-05-12 07:52:16

> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/45544828444542248

HuggingFace 上的开源模型多到数不过来，ComfyUI、Ollama、LM Studio 这类工具根本装不下全部。想真正玩得转，最靠谱的路子只有一个：动手写 Python。

有意思的是，那些图形化工具在本地加载模型时，底层喊的依然是 Python。换句话说，Python 才是地基。

下面拿 GPT2 当例子，把「下载—部署—跑起来」整条链路走一遍。

## 先备好 PyTorch

我这边用的是 Python 3.14，邻近版本通常也没问题，细节翻官方文档即可。

打开 https://pytorch.org/ ，进入 https://pytorch.org/get-started/locally/ ，按自己机器的实际情况勾选配置。

[PRE0]

我的显卡是英伟达 4080，驱动已经升到最新，所以这里勾了 CUDA 13.0；没有独立显卡的朋友，选 CPU 那一项就行。

配置选定后，把页面最下方给出的命令复制出来执行：

pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu130

## 把模型拉到本地

到 HuggingFace 上搜 GPT2，我挑的是 https://huggingface.co/uer/gpt2-chinese-cluecorpussmall/tree/main 这一版。

国内网络想下载顺畅，得先把镜像配好：让环境变量 HF\_ENDPOINT 指向 https://hf-mirror.com ，这样整个下载过程都能在国内网络里闭环完成。

接着在 cmd 中指明模型该落在哪个文件夹，抓下来之后，再把这个目录挪到 Python 脚本旁边。

hf download uer/gpt2-chinese-cluecorpussmall --local-dir c:\\work\\models

## 写代码

[PRE1]

\# 将模型下载到本地调用 

from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline 

\# 将模型和分词工具下载到本地，并指定保存路径 

model\_name = "uer/gpt2-chinese-cluecorpussmall" 

model\_dir = "model/uer/gpt2-chinese-cluecorpussmall" 

\# 加载模型和分词器 

model = AutoModelForCausalLM.from\_pretrained(model\_dir) 

tokenizer = AutoTokenizer.from\_pretrained(model\_dir) 

generator = pipeline("text-generation", model=model, tokenizer=tokenizer, device="cuda") 

output = generator("你好，我是一款语言模型，", 

max\_length=512, 

num\_return\_sequences=1, 

truncation=True, 

temperature=0.7, 

top\_k=50, 

top\_p=0.9, 

clean\_up\_tokenization\_spaces=False) 

print(output)

### 一段一段拆开看

#### 第一段：把要用的库请进来

from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

AutoModelForCausalLM 负责自动装配**因果语言模型**，也就是专做文本生成的那一类；AutoTokenizer 负责配套的分词器，把文字翻译成模型读得懂的数字；pipeline 是高层封装，整套推理**一行**就能跑通。

#### 第二段：模型与分词器就位

model\_name = "uer/gpt2-chinese-cluecorpussmall"

model\_dir = "model/uer/gpt2-chinese-cluecorpussmall"

model = AutoModelForCausalLM.from\_pretrained(model\_dir)

tokenizer = AutoTokenizer.from\_pretrained(model\_dir)

1.  model\_name：模型在 HuggingFace 上的正式名称，留着备用

2.  model\_dir：**本地磁盘路径**，从硬盘读取，全程不必联网

3.  from\_pretrained()：把训练好的权重连同分词规则一并载入

#### 第三段：搭起生成器

generator = pipeline("text-generation", model=model, tokenizer=tokenizer, device="cuda")

"text-generation" 声明任务类型为**文本生成**；model 与 tokenizer 沿用上面载入的对象；device="cuda" 表示交给 **GPU** 干活（机器没显卡就换成 "cpu"）。

#### 第四段：喂提示词，拿结果（参数逐个说）

output = generator("你好，我是一款语言模型，", ...)

先递过去一句**提示词（prompt）**，模型顺着往下编。

max\_length=512 算上输入在内的**总长度上限**；num\_return\_sequences=1 只吐 **1 条**结果；truncation=True 输入超长时**自动砍掉**多余部分；temperature=0.7 调节**随机程度**，数值小则稳、数值大则野（1.0 是基准）；top\_k=50 每一步只在概率排前 **50 个词**里挑；top\_p=0.9 只在累计概率凑够 **90%** 的词里挑，即核采样；clean\_up\_tokenization\_spaces=False 分词带出的多余空格**不做处理**（中文场合推荐 False）。

💡 temperature、top\_k、top\_p 这三个旋钮共同决定成品的**多样性与质量**，配合着拧比单动一个效果更好。

#### 第五段：打印出来

print(output)

output 是个列表，长相大致如下：

\[

{

"generated\_text": "你好，我是一款语言模型，我可以帮助你回答问题、生成文章......"

}

\]

#### 整条链路回顾

本地模型文件

↓

模型 + 分词器载入

↓

建 pipeline（吃 GPU 加速）

↓

提示词进去 → 模型续写

↓

结果输出