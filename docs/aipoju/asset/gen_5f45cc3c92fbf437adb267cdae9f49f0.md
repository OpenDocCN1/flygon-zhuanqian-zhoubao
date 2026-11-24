# N8N搭建私有知识库：智能客服手把手教程

大家好，我是龙哥。长期钻研N8N、RPA及AI智能体，也涉足AI编程，致力于用这些AI技术帮大家提效。

# 项目背景

最近有个客户找上门，希望用N8N搭建知识库。说实话，这块曾是我的盲区——此前我只摸过Coze，客户一听就摇头，担心Coze的安全性无法保障。寒暄几句后，订单就这样黄了。

事后我立刻开始钻研N8N知识库方案，终于有了一些小成果，特意做了个简易案例，迫不及待地分享给大家。

# 实测效果

AI时代讲究直接交付结果，流程交给AI即可，无需赘述过程。

[PRE0]

[剪辑版N8N和知识库.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/J1Mub1qBJoMEt3xFvaOc9TYvnub)

只需输入手机型号，就能立刻获取价格和详细信息。

比如输入**iphone17pm1tb**，系统会直接返回

[PRE1]

[PRE2]

这只是个简易原型，但五脏俱全。原理是：输入手机信息，系统从本地知识库中调取相关资料。

[PRE3]

# 操作步骤

> 不用担心看不懂，跟着步骤走就行。

## 材料准备

以近期火爆的iphone17为例，我整理了相关手机资料作为知识库文档。从网上搜集信息后，保存为iphone.txt文件，留作后续使用。

[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-CAnpdGKOMo047QxhCrHcf4NAn6g)

[PRE4]

## 模板获取

把以下网址粘贴进浏览器打开即可

[PRE5]

## 模板复制

[PRE6]

### 第一部分：模型更换准备

#### 更换模型

我手头只有Google Gemini账号，于是把原先的OpenAI节点换掉了

[PRE7]

#### 操作路径

首先点击删除按钮

[PRE8]

接着点击➕号，添加Google Gemini Chat Model节点

[PRE9]

最后对接Gemini凭证

[PRE10]

#### 凭证设置

需要自行解决网络问题。获取Google APIKey：https://aistudio.google.com/apikey

[PRE11]

配置完成后测试一下，节点变绿即代表成功

[PRE12]

#### 嵌入模型

既然已经配好了Google模型，嵌入模型也一并选用Google

[PRE13]

[PRE14]

[PRE15]

### 第二部分：数据装载流

这一阶段的核心任务就是把知识库文件载入系统

[PRE16]

#### 节点：上传你的文件

1. 修改参数名称  
2. 调整文件格式，这里设为.txt，因为后续上传的也是.txt文件  
3. 运行后会弹出新界面用于上传文件  
4. 运行第3步之后，第4步会出现文件上传监听，不过此刻暂无需上传  

[PRE17]

#### 节点：将数据写入存储

> 提示：若想清除历史存储，请打开Clear Store选项，否则旧数据可能污染数据库  

[PRE18]

[PRE19]

#### 节点：默认数据加载器

保持默认设置即可，无需额外操作，截图仅供参考

[PRE20]

[PRE21]

### 第三部分：检索流

[PRE22]

#### 关键词提取

#### AI Agent节点

[PRE23]

#### 提示词设计

##### 向AI提问，此处以Kimi为例

[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-SDGodP71dojDHqx6aaPchUSnnTe)

[PRE24]

##### Kimi的回复

[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-Z2KUd95dAoo8YtxgG8ccGPpjntd)