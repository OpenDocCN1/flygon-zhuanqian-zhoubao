# 手把手教你使用N8N抓取Reddit中任意子频道关键词数据采集到多维表格并分析提炼和挖掘信息，帮你出海挖需求

> 来源：[https://svox0dxsvym.feishu.cn/docx/FCOFdcESeofgQVx06wMcwenMnVf](https://svox0dxsvym.feishu.cn/docx/FCOFdcESeofgQVx06wMcwenMnVf)

> 你好，我是龙哥，RPA教练和AI智能体教练,专注于使用N8N，RPA，AI智能体，AI编程等AI技术提效。

最近很多大佬都在讨论Reddit，于是好奇的我也去瞅瞅,也让我发现一些好玩的东西，原来Reddit才是这个世界的样子。这里有35万个兴趣小组，你总能找到自己的创意和需求和好玩的东西。

# Reddit介绍

很多人说Reddit类似于国内知乎豆瓣微博，于是我问了一下DeepSeek他们之间的优势与劣势。

总的一对比，发现Reddit甩国内这几个平台几十条街。

Reddit 是一个非常独特且庞大的网络社区，其特点非常鲜明。可以把它理解为一个由无数个细分兴趣小组（称为“subreddit”）组成的、用户驱动的内容聚合和讨论平台。

好家伙35万个兴趣小组

![](img/fe9567754c5865f10b2205e0629db0b7.png)

![](img/6165962a455232551236e90a8a49c7fc.png)

Reddit 的特点可以概括为：

+   它不是一个大社区，而是无数个小社区的集合。

+   它的内容不靠编辑推荐，而靠用户民主投票。

+   它的文化和氛围由每个子社区的成员共同塑造。

+   它既是获取深度、前沿信息的天堂，也可能充斥着糟粕和极端内容。

正因为这些特点，Reddit 成为了一个极其强大、复杂且充满活力的互联网缩影，吸引了全球数以亿计的用户，这是一个非常去中心化平台，能听到全世界的声音，值得好好研究。

# 我用Reddit获取高质量信息

既然Reddit能让我们听到全世界的声音，那么我想看看N8N平道有啥好玩的东西，于是我就去做了。

我在Reddit子频道N8N中搜索有关油管的话题，然后筛选半年内且有50个赞的有关油管的话题，然后用AI翻译并整理这些内容，并做一个话题的前景和可行性报告，然后保存到我的多维表格，方便研究数据。另外我也可以获取r/startup下的创业信息，反正信息量足够大，然后我把我获得的信息翻译提炼放到飞书，方便我查阅

如果我想找其他话题也是可以的，我只需要定制输入就好了，非常方便我看到全世界，看起来是不是很酷！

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

# 工作流结构如下

![](img/efe1dd51a339749a1127729b5bca45ae.png)

# 工作流搭建步骤

## 节点：对话启动

| 点击➕号，弹出节点搜索框，输入chat，点击红框中的触发器 | ![](img/354b84ba011b8f8faf487056059a5930.png) |
| --- | --- |

## 节点：获取关键词

| 点击➕号，弹出节点搜索框，输入edit，选中红框控件 | ![](img/fec21032b45051dfd3c2ee1a2f7cccb9.png) |
| --- | --- |
|  | ![](img/35cc69ed4f0d52160505a3766b3f2b52.png) |

## 节点：搜索Reddit平道关键词

### 添加Reddit节点

| +   点击➕号，弹出节点搜索框，输入reddit，选中红框控件 | ![](img/de78eb292b464d87343461c24c3efd13.png) |
| --- | --- |

### 配置Reddit数据

| 看我标记的解释： |  |
| --- | --- |

### 添加Reddit证书

|  | ![](img/f69066f55a84dd40716f7601893eddac.png) |
| --- | --- |
| 打开网站： | ![](img/9b13e06d9a41d0332ecc8e511b29d174.png) |
| 点击 [third-party app](https://www.reddit.com/prefs/apps).  进入新网页 | ![](img/4e2c2ba819dd1b27bfc1334a8be65730.png) |
| 获取你的 Client ID和Client Secret，填入到凭证中就可以了 |  |
| 配置好证书 | ![](img/a3bc82705f003ee2d4c3b50d38a3277e.png) |

## 节点：if 筛选

| 点击➕号，弹出节点搜索框，输入if | ![](img/a06b7ca664e4ab994fc4843d73d060f8.png) |
| --- | --- |
| +   筛选文本不为空的内容 | ![](img/c8b670d340fb22fbc8e85c42749526ee.png) |

## 节点：提炼数据

| 点击➕号，弹出节点搜索框，输入edit | ![](img/0077fd1b8d9ba03ce9477962d268536b.png) |
| --- | --- |
| 提炼数据 | ![](img/a04766b967eba0447e5e0dc62eedf0e6.png) |

## 节点：分析提炼

### 添加AI节点

| 点击➕号，点击AI控件 | ![](img/ff3762b7bca2051ea11c18f6df4ca9d2.png) |
| --- | --- |
| 点击AI Agent | ![](img/d14373516c6b7f6bacdb790c89d1122d.png) |
| 拖拽数据到里面 | ![](img/c4d34c54439194add1329a985db53035.png) |

### 添加大模型

|  | ![](img/9198e4bd1f7fa41632e71e8d5c017f48.png) |
| --- | --- |
|  | 添加大模型参考：[N8N扫盲，老司机手把手带你入门N8N](https://svox0dxsvym.feishu.cn/wiki/JhLYwtsj2iCYQskHf15c6tuYnmh#share-JGaXd6uIEocXRuxf63bcWS88nfg) 我这里用的是DeepSeek，可以自由选择 |

### 输出数据解析

| 1.  打开开关 Require Specific Output Format | ![](img/8fb4eaff0fe3e8ac77572324542ae9ad.png) |
| --- | --- |
| 如图选择 | ![](img/519d1182036eb4e43128e9150510b4f5.png) |
| 输出内容指定，需要配合我的提示词。 | ![](img/55fb2ae3cb8186390b4ae26993cebb14.png) |

## 节点：飞书添加记录

> 说明：

1.  你需要确认你的N8N是本地部署或者自建服务器部署的，网页版N8N不支持安装社区节点

1.  在做本操作前，你需要确认，你的飞书社区节点已经安装，如果没有安装请先安装飞书社区节点。

>

### N8N安装飞书节点

（如果你已经安装过，直接跳过这一节）

接入飞书前需要去社区安装飞书节点，因为n8n本身没有飞书节点，需要用插件的方式去安装，接下来是安装步骤

| 打开n8n主页，然后点下左下方的Settings | ![](img/a931ce8989e9211b80f9b58e8c7eccba.png) |
| --- | --- |
| 1.  点击Community Nodes | ![](img/52722fadec4d763492044f42d325aefe.png) |
| 点击Browser | ![](img/84df99ef9a4159d7a06cbf63c2da599d.png) |
| 搜索框输入feishu | ![](img/697eb70a5075801226205fad9053bd84.png) |
| 填写节点：粘贴刚才复制的节点 | ![](img/2e5796ea95864655763c4dc3b4eea070.png) |
| 至此n8n就有了飞书节点 |  |

### 添加飞书新增记录节点

| 把上面的飞书节点安装好之后 | ![](img/d4491824241b0c5daeaf8b5e4a058863.png) |
| --- | --- |
| 点击新增记录 | ![](img/da2f8cceb074ac381ae9d65e4e9c11db.png) |
| 首先创建一个飞书多维表格，**记得要在云盘里创建多维表格**，然后更多里面关联应用，并添加应用 | ![](img/930d2184d8d533945d33bffeb25a5435.png) |
| +   从多维表格浏览器地址中获取多维表格Token和TableId | ![](img/a3e070e705a29499362e813cbca4e8b8.png) |
| 获取飞书AppId和AppSecret教程， | ![](img/68356ee75cc8b5b40619c92da17c40b3.png) |

### 配置节点数据

| 代码块： | ![](img/50e2b66ad92aa0cb8a52df1400037d65.png) |
| --- | --- |

> 注意：字段后面需要补上toJsonString()

# 测试环节

输入N8N#Youtube，这样就可以获得N8N子频道下Youtube关键词内容

![](img/0091af826ac8f85046e8f8c9f8f6af02.png)

### 数据展示

![](img/2fe69c6161229e51dfb99ce2c3a0b0ea.png)

以上测试完毕，你也来试试吧！