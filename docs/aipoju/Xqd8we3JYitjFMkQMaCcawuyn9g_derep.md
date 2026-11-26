# 小红书爆款笔记批量采集，无需RPA也能轻松搭建

来源：https://svox0dxsvym.feishu.cn/docx/ZkdpdBtxZocTRfxVuCucJbV5nGh

我是龙哥，长期研究自动化流程与AI应用，专注分享RPA、智能体及编程类提效方法。

## 场景痛点

你是小红书的资深用户吗？想要快速定位爆款笔记，你习惯怎么操作？

是否需要逐条查看点赞数、收藏数与评论数？

即便你已经掌握RPA，可能也在逐条抓取数据。

今天我想介绍一种更顺手的替代方案，操作简便，效率依然很高。

## 效果演示

![](img/70a8866ec4175a7a9767ad13900db851.png)

[小红书关键词爆款.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DLB6bjhdloD9qLxNS8KcgZKOn9g)

## 工作流架构图

![](img/790caf382200b61289641a4a054e7e25.png)

## 第一步：准备多维表格

动手搭建前，先创建好多维表格。

| 前置要求 | ![](img/57e8c4d91a4385af22ce029f2165abbe.png) |
| --- | --- |
| 需在云盘中新建多维表格 | |

| 列名设置 | |
| --- | --- |
| 建立多维表格列 | |

| 字段注意事项 | ![](img/8092d7b9a491f62ba7be8958bf1b7ae5.png) |
| --- | --- |
| 留意多维表格里的特殊字段 | |

![](img/546e48e5b531449ce822988be6812042.png)

![](img/4723641facb78c3e97ffa34018a94e49.png)

## 第二步：各节点搭建说明

请严格按步骤操作。说明格式：节点名称 - 节点详情 - 节点重命名。

| 节点环节 | 内容 |
| --- | --- |
| 起始节点 | ![](img/84f8ed55d6f9bbe3ee07711d1ba6f2a5.png) |
| 平台搜索笔记节点 | ![](img/e80feaf4abc228dd56128f2531ed90e6.png) |
| 循环批量写入数据节点 | ![](img/8efed8150ec2048ac017be9ff12b28f4.png) |
| 文本数值化节点 | ![](img/6ebd6855d8ce06e9318331286e068b90.png) |
| | ![](img/23d1125743d881874fb14b166544665b.png) |
| 代码检索节点 | ![](img/f48dbd2f519d1d821d81c658c5901f05.png) |
| 追加节点 > 多维表格 > search_record | ![](img/1e48ffa0d3a4a5cd487bdc15ef84b1ce.png) |
| 数据去重 | ![](img/414dbd9c6da4dfc21fdd9809cc3817fe.png) |
| 按笔记链接获取详情 | ![](img/95e8077f9a8540e45001dfe73dc3e218.png) |
| 选择器：筛选状态等于0的项，提取内容 | ![](img/17c018a457453edefe4396fb3e7e3d23.png) |
| 代码记录写入节点 | ![](img/33b4ca5d2d4e0450fc849d86261d7658.png) |
| 直接写入飞书多维表格 | ![](img/829e3c41fb490a52e754f95bbe1cab15.png) |
| 平台反爬机制较强，建议控制频率，每3秒间隔一次，慢慢抓取没有问题 | ![](img/f20be297920b416a57e0d1d15feeacdd.png) |
| 循环 - 批量写入数据，输出节点 | ![](img/f1fd42bc7f20589fc20989d1ff834c00.png) |
| 结束节点 | ![](img/022e24973d44e8995261eb5e16cc8c35.png) |

流程搭建完成后，可以开始测试。

## 第三步：获取Cookie

登录该平台后获取Cookie。以下以谷歌浏览器为例。

| 操作步骤 | 说明 |
| --- | --- |
| 完成平台登录 | ![](img/2305f0ac9d875ff02b09982752b5ae91.png) |
| 页面刷新 | ![](img/8013f50cc6838794a9ab5268d68f42ac.png) |

整套流程已全部搭建完毕。

## 第四步：运行测试

点击“试运行”，填入Cookie。

![](img/2a2551a4f55890fe5af74028163e02a4.png)

数据顺利写入。

![](img/d5504c585cd817c4750028ff162952ca.png)

以上就是全部流程，赶快动手试试吧！