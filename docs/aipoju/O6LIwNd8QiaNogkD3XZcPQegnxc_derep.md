# 用N8N自动抓取Reddit子频道关键词，同步飞书多维表格实操指南

> 来源：[https://svox0dxsvym.feishu.cn/docx/FCOFdcESeofgQVx06wMcwenMnVf](https://svox0dxsvym.feishu.cn/docx/FCOFdcESeofgQVx06wMcwenMnVf)

嗨，我是一名专注于N8N、RPA、AI智能体及AI编程的自动化实践者，长期致力于用这些技术提升工作效率。

最近Reddit在各大社群讨论度很高，出于好奇我深入了解了一下，意外发现不少有趣的现象。Reddit汇聚了35万个兴趣小组，无论你寻找的是创意、需求还是新奇内容，这里都能满足。

# 先认识Reddit

有人把Reddit比作国内的知乎、豆瓣或微博。我借助DeepSeek对几者进行了横向对比，结论很明显：Reddit在多个维度上都领先对手很长一段距离。

Reddit是一个极具独特性的庞大网络社区，其核心特征十分鲜明。你可以把它看作由无数个细分兴趣社区（即“subreddit”）组成的、用户驱动的内容聚合与讨论平台。

平台上聚集了多达35万个兴趣社区

![](img/fe9567754c5865f10b2205e0629db0b7.png)

![](img/6165962a455232551236e90a8a49c7fc.png)

Reddit的特性可以总结为：

- 平台本质不是单一的大型社区，而是海量细分社群的汇总。
- 内容排行不靠编辑人工干预，全凭用户投票表决。
- 每个子社区的风土民情，由成员共同决定。
- 既能挖掘到前沿干货，也可能掺杂低质或极端信息。

正因如此，Reddit成为一个极其强大、复杂且充满活力的互联网缩影，吸引了全球数亿用户。这是一个高度去中心化的平台，能够让你听到来自世界各地的声音，非常值得深入研究。

# 我的Reddit实战经验

既然Reddit能让我们聆听全球声音，我便想看看N8N平台能玩出什么新花样。

我在Reddit的N8N子频道里搜索与油管相关的话题，筛选条件是半年内发布且点赞数达到50个以上，接着利用AI进行翻译和整理，针对每个话题生成前景与可行性分析报告，并将结果保存到多维表格中，方便后续数据研究。同样地，我也能获取r/startup下的创业信息，信息量非常充足，将这些内容翻译、提炼后存入飞书，随时方便查阅。

如果你想换其他话题，只需自定义输入关键词即可，非常便捷，能让你透视全球视野，是不是觉得很酷！

# 效果展示

![](img/e742eab241c153465186889e5d37a6ed.png)

[N8N和Redit.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/F7PmbrKNCoM7RjxG8QEcW9x0nGc)

![](img/4f98e381125fa62c287fb2def6cac492.png)

![](img/3982be2f4a9c5fb95dff40b0cbb8b665.png)

![](img/9c397eb86e1a8c912509e9c9653f7f07.png)

![](img/aab2bd7e9b8ff9158139d097f88f93f8.png)

![](img/11d4431283fc10b06bcf3917ccde2a35.png)

![](img/6df4ebe6e1ca174e6ca57633e79a50ee.png)

![](img/aa933df458b6b0216bc8d4e105798d22.png)

![](img/d939c66f569c389938ecf5898e30a212.png)

![](img/8d9565e68c65b777d25c1189ec840fa9.png)

# 自动化流程架构

![](img/efe1dd51a339749a1127729b5bca45ae.png)

# 流程搭建步骤详解

## 节点：对话触发

| 点击左侧“＋”，在弹出的搜索框里键入chat，然后点击红框标记的触发器 | ![](img/354b84ba011b8f8faf487056059a5930.png) |

| --- | --- |

## 节点：关键词获取

| 点击“＋”，弹出节点搜索窗，输入edit，勾选红框内的控件 | ![](img/fec21032b45051dfd3c2ee1a2f7cccb9.png) |

| --- | --- |

|  | ![](img/35cc69ed4f0d52160505a3766b3f2b52.png) |

## 节点：Reddit频道关键词检索

### 添加Reddit节点

| 点击“＋”，弹出搜索框，输入reddit，选中红框控件 | ![](img/de78eb292b464d87343461c24c3efd13.png) |

| --- | --- |

### 配置Reddit数据

| 参考下方标注说明： |  |

| --- | --- |

### 添加Reddit凭证

|  | ![](img/f69066f55a84dd40716f7601893eddac.png) |

| --- | --- |

| 打开网址： | ![](img/9b13e06d9a41d0332ecc8e511b29d174.png) |

| 点击 [third-party app](https://www.reddit.com/prefs/apps). 进入新页面 | ![](img/4e2c2ba819dd1b27bfc1334a8be65730.png) |

| 获取Client ID与Client Secret，填入凭证即可 |  |

| 凭证配置完成 | ![](img/a3bc82705f003ee2d4c3b50d38a3277e.png) |

## 节点：if条件筛选

| 点击“＋”，弹出节点搜索窗，输入if | ![](img/a06b7ca664e4ab994fc4843d73d060f8.png) |

| --- | --- |

| + 筛选非空文本内容 | ![](img/c8b670d340fb22fbc8e85c42749526ee.png) |

## 节点：数据提炼

| 点击“＋”，弹出节点搜索窗，输入edit | ![](img/0077fd1b8d9ba03ce9477962d268536b.png) |

| --- | --- |

| 提炼数据 | ![](img/a04766b967eba0447e5e0dc62eedf0e6.png) |

## 节点：AI分析提炼

### 添加AI节点

| 点击“＋”，点击AI控件 | ![](img/ff3762b7bca2051ea11c18f6df4ca9d2.png) |

| --- | --- |

| 点击AI Agent | ![](img/d14373516c6b7f6bacdb790c89d1122d.png) |

| 将数据拖入其中 | ![](img/c4d34c54439194add1329a985db53035.png) |

### 添加大模型

|  | ![](img/9198e4bd1f7fa41632e71e8d5c017f48.png) |

| --- | --- |

| 大模型参考：[N8N扫盲，老司机手把手带你入门N8N](https://svox0dxsvym.feishu.cn/wiki/JhLYwtsj2iCYQskHf15c6tuYnmh#share-JGaXd6uIEocXRuxf63bcWS88nfg)，此处我使用DeepSeek，可自由更换 |  |

### 输出数据解析

| 1. 开启“要求特定输出格式”开关 | ![](img/8fb4eaff0fe3e8ac77572324542ae9ad.png) |

| --- | --- |

| 如图所示选择 | ![](img/519d1182036eb4e43128e9150510b4f5.png) |

| 指定输出内容，需配合我的提示词 | ![](img/55fb2ae3cb8186390b4ae26993cebb14.png) |

## 节点：飞书写入记录

> 说明：

1. 请先确认N8N为本地或自建服务器部署；网页版无法安装社区节点。

1. 操作前请确认已安装飞书社区节点，若没有请先行安装。

>

### N8N安装飞书节点

（如已安装过，可直接跳过）

接入飞书前必须在社区添加飞书节点，n8n原生未内置，需通过插件形式安装。具体步骤如下：

| 打开n8n首页，点击左下角的Settings | ![](img/a931ce8989e9211b80f9b58e8c7eccba.png) |

| --- | --- |

| 1. 点击Community Nodes | ![](img/52722fadec4d763492044f42d325aefe.png) |

| 点击Browser | ![](img/84df99ef9a4159d7a06cbf63c2da599d.png) |

| 搜索框输入feishu | ![](img/697eb70a5075801226205fad9053bd84.png) |

| 填写节点：粘贴刚才复制的节点 | ![](img/2e5796ea95864655763c4dc3b4eea070.png) |

| 至此n8n即具备飞书节点 |  |

### 添加飞书新增记录节点

| 飞书节点安装完毕后 | ![](img/d4491824241b0c5daeaf8b5e4a058863.png) |

| --- | --- |

| 点击新增记录 | ![](img/da2f8cceb074ac381ae9d65e4e9c11db.png) |

| 首先在飞书云盘中建立多维表格（**务必在云盘内创建**），进入“更多”关联应用并添加 | ![](img/930d2184d8d533945d33bffeb25a5435.png) |

| + 从多维表格浏览器地址中提取多维表格Token和TableId | ![](img/a3e070e705a29499362e813cbca4e8b8.png) |

| 获取飞书AppId和AppSecret教程， | ![](img/68356ee75cc8b5b40619c92da17c40b3.png) |

### 配置节点数据

| 代码块： | ![](img/50e2b66ad92aa0cb8a52df1400037d65.png) |

| --- | --- |

> 提示：各字段后需加上toJsonString()

# 测试环节

测试时输入 N8N#Youtube，即可抓取N8N子频道下与Youtube相关的关键词素材

![](img/0091af826ac8f85046e8f8c9f8f6af02.png)

### 数据展示

![](img/2fe69c6161229e51dfb99ce2c3a0b0ea.png)

测试到此结束，欢迎你动手尝试！