# N8N 零基础快速上手指南

嗨，我是XXX，长期钻研 RPA、AI 编程以及 AI 智能体等技术，致力于通过自动化手段提升工作效率。

最近注意到不少大佬都在讨论 N8N，出于好奇，我也着手研究了一番。

搭建环境其实不需要从零开始摸索，因为已经有很多前辈踩过坑、铺好了路。在龙哥等大佬的经验基础上，我顺利跑通了 N8N。环境搭好并成功启动，才是后续一切的前提。关于环境搭建的具体步骤，我已整理成专文：[N8N环境搭建](https://bcnu8os1kvtp.feishu.cn/docx/RiQMdORcFongcMxHOZNcTn8Fn6d?from=from_copylink)

# 案例拆解

环境就绪后，废话不多说，直接上实战案例，帮你快速建立对 N8N 的直观认知。

这个案例的核心功能是：定时抓取数据，并将其写入飞书多维表格。

整体流程如下图所示：

![](img/1341c82ef0f323777c0595c8fe6ccb49.png)

接下来，我来逐个介绍工作流里的各个节点：

1. 节点1 是定时触发节点，用于按设定时间自动执行任务；

2. 节点2 是 HTTP 请求节点，如果你做过开发或测试，可以把它当作类似 Postman 或 Apifox 那样去调用接口的工具；

3. 节点3 是数据格式化节点，输入是一段 JSON 字符串，输出则是一个数组；

4. 节点4 是循环处理节点，主要作用是遍历数组中的每一个条目 item；

5. 节点5 是 AI 智能体节点，会根据不同内容调用大模型来撰写文章；

6. 节点6 是特殊字符过滤节点；

7. 节点7 是飞书集成节点，负责把生成的内容写入飞书多维表格。

想看完整复盘，可以移步飞书文档：[https://bcnu8os1kvtp.feishu.cn/docx/XLCqdCFDZoA7qCx0eWecMN48nGg?from=from_copylink](https://bcnu8os1kvtp.feishu.cn/docx/XLCqdCFDZoA7qCx0eWecMN48nGg?from=from_copylink)