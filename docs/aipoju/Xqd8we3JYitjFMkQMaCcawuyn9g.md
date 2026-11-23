# 小红书玩家福音，人人都可以搭建关键词采集爆款笔记数据工作流，比RPA更方便更丝滑

> 来源：[https://svox0dxsvym.feishu.cn/docx/ZkdpdBtxZocTRfxVuCucJbV5nGh](https://svox0dxsvym.feishu.cn/docx/ZkdpdBtxZocTRfxVuCucJbV5nGh)

> 你好，我是龙哥，RPA教练和AI智能体教练,专注于使用RPA，AI智能体，AI编程等AI技术提效。

# 背景

作为小红书重度玩家的你，如果你想在小红书上快速找爆款你是怎么找的？

一个个盯点赞量，收藏量，评论量？

如果你会玩RPA，你是不是用RPA一个个采集？

而今天我要告诉你，还有更丝滑的方式，简单而又不失方便。

# 效果视频

![](img/70a8866ec4175a7a9767ad13900db851.png)

[小红书关键词爆款.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DLB6bjhdloD9qLxNS8KcgZKOn9g)

# 搭建流程

### 工作流全貌

![](img/790caf382200b61289641a4a054e7e25.png)

### 创建多维表格

开始搭建工作流之前，先准备好多维表格

| 必须在云盘中创建多维表格 | ![](img/57e8c4d91a4385af22ce029f2165abbe.png) |
| --- | --- |
| 创建多维表格列 |  |
| 注意多维表格里的特殊字段 | ![](img/8092d7b9a491f62ba7be8958bf1b7ae5.png) |

![](img/546e48e5b531449ce822988be6812042.png)

![](img/4723641facb78c3e97ffa34018a94e49.png)

### 详细搭建步骤

> 务必跟我步骤走哈，说明节点：前部分为节点名称-后面是节点详细-节点重命名

>

| 开始节点 | ![](img/84f8ed55d6f9bbe3ee07711d1ba6f2a5.png) |
| --- | --- |
| 小红书搜索笔记节点 | ![](img/e80feaf4abc228dd56128f2531ed90e6.png) |
| 循环批量插入数据节点 | ![](img/8efed8150ec2048ac017be9ff12b28f4.png) |
| 文本转数字节点 | ![](img/6ebd6855d8ce06e9318331286e068b90.png) |
|  | ![](img/23d1125743d881874fb14b166544665b.png) |
| 代码查询节点 | ![](img/f48dbd2f519d1d821d81c658c5901f05.png) |
| 加上节点》 多维表格 》search_record | ![](img/1e48ffa0d3a4a5cd487bdc15ef84b1ce.png) |
| 去重 | ![](img/414dbd9c6da4dfc21fdd9809cc3817fe.png) |
| 根据笔记链接，采集笔记详情 | ![](img/95e8077f9a8540e45001dfe73dc3e218.png) |
| 选择器：状态判断，状态为0的，就提取内容 | ![](img/17c018a457453edefe4396fb3e7e3d23.png) |
| 代码添加记录节点： | ![](img/33b4ca5d2d4e0450fc849d86261d7658.png) |
| 直接插入飞书多维表格 | ![](img/829e3c41fb490a52e754f95bbe1cab15.png) |
| 小红书反爬很厉害，这里不要采集太频繁了，间隔3秒，慢慢抓没事儿。 | ![](img/f20be297920b416a57e0d1d15feeacdd.png) |
| 循环-批量插入数据，输出节点 | ![](img/f1fd42bc7f20589fc20989d1ff834c00.png) |
| 结束节点 | ![](img/022e24973d44e8995261eb5e16cc8c35.png) |
| 以上工作流搭建完毕，接下来准备测试 |  |

### 获取Cookie

登录小红书之后获取Cookie

我用的是谷歌浏览器，这里以谷歌浏览器为例，开始获取Cookie

| 登录小红书之后 | ![](img/2305f0ac9d875ff02b09982752b5ae91.png) |
| --- | --- |
| 刷新这个页面 | ![](img/8013f50cc6838794a9ab5268d68f42ac.png) |

以上整个工作流搭建完毕

# 测试

点击试运行，写入Cookie

![](img/2a2551a4f55890fe5af74028163e02a4.png)

数据写入完美

![](img/d5504c585cd817c4750028ff162952ca.png)

以上就是整个工作流程，疯狂实操吧