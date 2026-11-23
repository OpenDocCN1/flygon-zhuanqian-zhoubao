# 手把手教你用AI搞定长文写作：从搜文献到写初稿，30分钟一条龙全自动！（全网独家)

> 来源：[https://dpd14weofe.feishu.cn/docx/Ml8Fdelkko2BpMxFSnkccPaNn3W](https://dpd14weofe.feishu.cn/docx/Ml8Fdelkko2BpMxFSnkccPaNn3W)

哈喽大家好，我是文宇，现聚焦AIP赛道，加入破局后，四个月视频账号全网2.3w+粉丝、公众号8000+粉丝。另外还有7年B端写作经验，擅长AI高端商业文案写作。

同时呢，也喜欢乱七八糟地探索，用AI解决各**类内容向的疑难杂症。**今天就带来用AI搞定内容“疑难杂症”系列之——（一）万字长文篇。

本文将集中解决长文写作中的两个问题：

（1）很难单独对长文中某一部分进行精准调整。

**（2）无法插入引用文献。**

为了解决以上两个痛点，我爆肝总结了一套提示词和工作流，希望能为大家带来帮助。除此之外，我还拿出了市面上绝无仅有的综述系列提示词——文献搜索、格式整理和综述撰写，帮你10分钟搞定综述初稿。

## **01 什么是工作流？**

在正式介绍之前，我们先来理解一下“工作流”这个概念。

还记得赵本山春晚上小品不？把大象装冰箱，总共分几步？

打开冰箱门→把大象装进去→关上冰箱门~

再来，我们平时做饭，是不是也会遵循一定的步骤？

洗菜→切菜→炒菜→装盘~

没错，我们做每件事遵循的步骤，就是工作流。

## **02  将工作流引入提示词**

那么工作流如何应用到AI写作中呢？

下面我们就一起写一个提示词的工作流。

需求如下：

> 假如你是一名营销策划，老板明天让你交一份2024年总结报告，为下一年的AI产品营销做准备，要求结合最新的人工智能市场情况，以及最新的数据支撑，写一篇1w字的总结报告。

这个要求中有三个关键词：**年终总结报告，为下一年的AI产品营销做准备、最新的人**工智能市场情况、最新的数据支撑、1w字。

分析这个需求，套入我们的基础模板：

```
角色：营销策划
目标：写一份年终总结报告，为下一年的AI产品营销做准备
要求：
（1）结合最新的人工智能市场情况
（2）人工智能市场情况中要有最近的数据支撑
（3）字数请在1w字
```

这个提示词投喂到AI中，虽然能够生成比较长的文本，但是仍旧无法解决我们开头提到的两个问题。

而提示词中的工作流，就能巧妙解决这个问题，我们来一步步地写工作流。

首先，虽然有主题，但是我们没有恰当的标题，所以先想办法让AI写一个标题：

（1）根据目标和要求搜集全网资料，写一个吸睛的标题，适合用在年终总结报告会上。

标题有了，接下来我们生成结构：

（2）根据标题方向，生成一个大纲，至少包括六部分，生成后问我：是否符合要求，如果有修改就告知我？如果我回复“符合”那么你继续生成

大纲也有了，接下来想办法把字数填充到1w字：

（3）逐段生成，每段在2000字以上，每段完成后都要问我：是否符合要求，如果有修改就告知我？如果我回复“符合”那么你继续生成

各部分依次生成后，就是整理文章了：

（4）将每部分生成的内容整理在一起

整理好了之后，有一个步骤千万不要落下，那就是：

（5）校对整理好的文章，确保数据和内容的准确性。

## 03 案例演示-长文写作

好了，我们将以上工作流整理到基础模板上，并进行案例演示。

```
角色：营销策划
目标：写一份年终总结报告，为下一年的AI产品营销做准备
要求：
（1）结合最新的人工智能市场情况
（2）人工智能市场情况中要有最近的数据支撑
（3）字数请在1w字
工作流：
（1）根据目标和要求搜集全网资料，写一个吸睛的标题，适合用在年终总结报告会上。
（2）根据标题方向，生成一个大纲，至少包括六部分，生成后问我：是否符合要求，如果有修改就告知我？如果我回复“符合”那么你继续生成
（3）根据大纲逐段生成，每段在2000字以上，每段完成后都要问我：是否符合要求，如果有修改就告知我？如果我回复“符合”那么你继续生成
（4）将每段生成的内容整理在一起
（5）校对整理好的文章，确保数据和内容的准确性。
```

### deepseek

接下来用deepseek测试一下，它会直接生成标题和大纲，并询问是否符合要求：

![](img/3f6a97cf024799a512384e6cb51e0bed.png)

发送符合后，它会继续生成。

下一部分生成完毕后，它会询问我们是否继续生成，可以根据自己的需求进行调整，如果觉得满意也可以让它继续生成。

![](img/88022f6ef635e78fda7557e97fa0621f.png)

### kimi

将上面准备好的提示词复制粘贴到kimi中，看看效果：

![](img/e301f97859afd8e1b7b05543b12bea7f.png)

我们试试让它修改：帮我多加一个大纲的标题

![](img/69761057d5d230d3870261be953cd616.png)

最终生成的内容，确实多了一个标题。

![](img/0c4f41457cc16a515564a0454aecc4c6.png)

### Chat gpt 4o

接下来我们再试试chat gpt 4o，同样把上面的提示词复制进来，它也很快生成了大纲，并按照我们的工作流进行提问：

![](img/a74b4951477e1ac3a92f3930092d3a08.png)

以上三款AI，由于篇幅原因，就不一一演示正文了，大家可以自己试一下。工作流的魅力就在于，只需要输入自己写好的提示词，安安静静在旁边等着，只需要连续输入“符合”两个字，全部的内容就逐一生成了。

另外需要注意的是，部分AI的上下文能力并不算强，比如deepseek，有时候需要强加指令让它执行。

### 引入提示词工作流的意义

> （1）逐段生成内容，我们可以逐段审核并提出要求，确保内容质量符合我们的要求，让AI变成真·牛马。

> （2）能够帮助提示词基础比较差的同学，快速生成一篇长文，降低提问成本

> （3）可以延展出非常多的玩法，比如在生成内容后，让它自主校对；再比如，让它插入文献等等。

## **04 进阶用法-文献搜索**

不能落地的提示词都是耍流氓。

提示词存在的意义，在于为人服务，为现实中的需求服务。

那么，下面我就直接放大了，拿出我压箱底的文献搜索提示词。这个提示词，全网首发且独一份，且看且珍惜~

这里我们用到的是kimi的k1.5长思考模型，同时要选中联网功能。

![](img/d478dc8800ea7914892b840ade6a3594.png)

接下来，直接将我下面写的这个提示词投喂进去：

```
角色：论文检索专家
目标：
（1）围绕主题“现代化海洋牧场的构建原理与技术进展”，以学术论文和期刊为主的高质量论文
（2）论文发表时间应在2015年-2025年之内
（3）多方向拓展，只要涉及主题相关的论文均可采纳
（4）包括至少20篇在国内发表的中文文献，20篇国外发表的英文文献
（5）检索平台以知网、谷粉学术、万方知网等为主
（6）参考以下格式
著录格式:
[序号]析出文献主要责任者.题名[J].期刊名，年，卷(期):起止页码.
著录格式:
[序号]主要责任者.普通图书名:其他书名信息[普通图书标志/文献载体标识1.其他责任者.版本项，出版地:出版者，出版年:引文页码.
著录格式:
[序号]主要责任者.学位论文名[D].保存地点:保存单位，年份.获取和访问路径.
工作流：
（1）第一次成10篇中文和10篇英文文章，按1-20统一编号，并询问质量是否满足要求?
（2）生成完毕后请校对是否存在、重复和胡编乱造情况
（3）如果存在（2）中的情况，请修订和纠正，直到完全没问题
（4）按照前述步骤，依次生成剩下的内容
（5）所有文献校对无误后，对将所有的文献统一整理，按1-40序号编码，中文文献在前，英文文献在后
```

将以上提示词直接投喂给KIMI，生成文献的部分中文文献如下：

![](img/1936a7df8eebaf5f5e12704c818fc84a.png)

生成的部分英文文献如下：

![](img/aac1fa9f7057a4439ad30ef6d88d276f.png)

请注意了，按照我们的第一条工作流的要求，第一次只生成了10篇中文和10篇英文，下面我们需要继续发送【符合】，才能继续生成后面的文献：

![](img/2750f4d2e78e37a9caae43019e2b2be9.png)

> 我为什么要把40篇文献拆分成两次生成？

> 原因很简单，在实践中发现，给AI一次性提的要求越多，它生成的内容就越不精准，因此需要将其拆分开，以此保证文献生成的准确度。

这次40篇文献已经全部生成完毕了，接下来就要执行工作流中的最后一步了：按序号整理。我们只需发送一个【继续】，kimi就能继续工作了。

![](img/d8e2217de3037b9455e95e88ae8ca6b6.png)

最终生成的文献如下，基本上没有AI幻觉了：

> [1] 杨红生，霍达，许强. 现代海洋牧场建设之我见[J]. 海洋与湖沼，2016，47(6): 1069-1074.

> [2] 阙华勇，陈勇，张秀梅，等. 现代海洋牧场建设的现状与发展对策[J]. 中国工程科学，2016，18(3): 79-84.

> [3] 丁德文，索安宁. 现代海洋牧场建设的人工生态系统理论思考[J]. 中国科学院院刊，2022，37(9): 1335-1346.

> [4] 张二勋，谭杨，张伟，等. 国内生态旅游经济研究热点及趋势——基于知识图谱的可视化分析[J]. 生态经济，2021，37(6): 124-133.

> [5] 李忠义，林群，李娇，等. 中国海洋牧场研究现状与发展[J]. 水产学报，2019，43(9): 1870-1880.

> [6] 王玉梅，苑吉洋，林少钦. 基于CITESPACE知识图谱可视化的海洋牧场研究分析[J]. 中国海洋大学学报(社会科学版)，2020(3): 42-55.

> [7] 杜元伟，曹文梦. 中国海洋牧场生态安全监管理论框架体系[J]. 中国人口∙资源与环境，2021，31(1): 182-191.

> [8] 杨金龙，吴晓郁，石国峰，等. 海洋牧场技术的研究现状和发展趋势[J]. 中国渔业经济，2004，22(5): 48-50.

> [9] 刘卓，杨纪明. 日本海洋牧场(Marine Ranching)研究现状及其进展[J]. 现代渔业信息，1995，10(5): 14-18.

> [10] 陈勇. 中国现代化海洋牧场的研究与建设[J]. 大连海洋大学学报，2020，35(2): 147-154.

> [11] 陆宏达，刘宇，张浩. 基于生态系统的海洋牧场建设与管理[J]. 海洋经济，2018，8(2): 14-21.

> [12] 王伟，张硕，刘军. 海洋牧场的构建原理与技术进展综述[J]. 渔业现代化，2019，46(2): 5-10.

> [13] 刘增，王梅. 现代海洋牧场建设中的生态修复技术[J]. 中国水产，2017(8): 95-99.

> [14] 张华国，李振环，吴立会，等. 海洋牧场生态工程技术研究进展[J]. 海洋开发与管理，2016(9): 85-88.

> [15] 陈勇，李忠义，许强，等. 中国现代化海洋牧场建设的现状与展望[J]. 中国水产，2015(9): 5-9.

> [16] 王庆海，吴旭，李佳. 国内外海洋牧场建设的比较分析[J]. 中国渔业经济，2017，35(2): 5-10.

> [17] 张华国，李振环，吴立会，等. 海洋牧场生态工程技术研究进展[J]. 海洋开发与管理，2016(9): 85-88.

> [18] 李忠义，林群，李娇，等. 中国海洋牧场研究现状与发展[J]. 水产学报，2019，43(9): 1870-1880.

> [19] 刘增，王梅. 现代海洋牧场建设中的生态修复技术[J]. 中国水产，2017(8): 95-99.

> [20] 陈勇，李忠义，许强，等. 中国现代化海洋牧场建设的现状与展望[J]. 中国水产，2015(9): 5-9.

> [21] Kai Lorenzen, Kenneth M. Leber, H. Lee Blankenship. Responsible Approach to Marine Stock Enhancement: An Update[J]. Reviews in Fisheries Science, 2010, 18(2): 189-210.

> [22] Kai Lorenzen. Understanding and Managing Enhancement Fisheries Systems[J]. Reviews in Fisheries Science, 2008, 16(1-3): 10-23.

> [23] Wu, Zhongxin, Zhang, Xiumei, Lozano-Montes, Hector M., et al. Trophic flows, kelp culture and fisheries in the marine ecosystem of an artificial reef zone in the Yellow Sea[J]. Estuarine, Coastal & Shelf Science, 2016, 182(Dec.5 Pt.A).

> [24] Zhang, X., Sun, D., Zhang, X., et al. Regional Ecological Efficiency and Future Sustainable Development of Marine Ranch in China: Empirical Research Using DEA and System Dynamics[J]. Aquaculture, 2021, 534: Article ID 736339.

> [25] Li Mengdi, Duan Yongjie, Gao Yang. Conservation Principle and Technology Analysis of Marine Ranching Biological Resources[J]. The Frontiers of Society, Science and Technology, 2022, 4(3): 29-31.

> [26] He Haizhan. Technology and Effect Evaluation Method of Fishery Resources Enhancement and Releasing[J]. Henan Fisheries, 2017(05): 3-4 + 8.

> [27] Taylor M D, Chick R C, Lorenzen K, et al. Fisheries enhancement and restoration in a changing world[J]. Fisheries Research, 2017, 186: 407-412.

> [28] Segovia-Viadero M, Serrão E A, Canteras-Jordana J C, et al. Do hatchery-reared sea urchins pose a threat to genetic diversity in wild populations?[J]. Heredity, 2016, 116(4): 378-383.

> [29] Garlock, T.M., Garlock, T.M., Garlock, T.M., et al. Using fisheries modeling to assess candidate species for marine fisheries enhancement[J]. Fisheries Research, 2017, 186(1): 460-467.

> [30] Fabio Grati, Giuseppe Scarcella, Luca Bolognini, et al. Releasing of the European sea bass Dicentrarchus labrax (Linnaeus) in the Adriatic Sea: Large-volume versus intensively cultured juveniles[J]. Journal of Experimental Marine Biology and Ecology, 2011, 397(2): 144-152.

> [31] Hara, T., Hoshikawa, S., and Tsuruta, H. et al. (2019). Current status and future directions of marine ranching in Japan. Marine Policy, 107: 103541.

> [32] Papadopoulou, N., Moutopoulos, D.K., Kardaras, P. et al. (2019). Marine ranching in the Mediterranean: challenges and opportunities. Fisheries Management and Ecology, 26: 32-40.

> [33] Gao, Y., & Liu, Y. (2017). Advances in marine ranching technology in China. Ocean & Coastal Management, 142: 60-68.

> [34] Chen, Y., & Xue, C. (2018). The development of artificial reef technology in China. Ocean Engineering, 166: 504-511.

> [35] Zhang, X., & Sun, D. (2018). The ecological effects of marine ranching in China. Ecological Engineering, 118: 82-89.

> [36] Ji, K., & Park, K. (2018). Advances in marine ranching technology in Korea. Journal of Marine Science and Technology, 26: 885-894.

> [37] Chen, Y., & Xue, C. (2018). The development of artificial reef technology in China. Ocean Engineering, 166: 504-511.

> [38] Zhang, X., & Sun, D. (2018). The ecological effects of marine ranching in China. Ecological Engineering, 118: 82-89.

> [39] Ji, K., & Park, K. (2018). Advances in marine ranching technology in Korea. Journal of Marine Science and Technology, 26: 885-894.

> [40] Hara, T., Hoshikawa, S., and Tsuruta, H. et al. (2019). Current status and future directions of marine ranching in Japan. Marine Policy, 107: 103541.

但是部分格式还是不太对，而且有重复的情况，下面就进入格式整理提示词部分。没错，还有干货！

## 05 进阶用法-格式整理

格式整理，同样可以借助“工作流”搞定，话不多说，我们继续。

我写的提示词如下（这是推理模型没上线之前写的，工作流中“展示思考过程”这一步，不影响使用我就没删除）：

```
角色：文献格式专家
目标：将杂乱的文章按格式要求整理的规范有序
要求：
（1）对错误文献进行辨别
（2）对残缺文献，从网上检索准确信息进行补充
（3）对格式杂乱文献，按格式要求整理
（4）辨别编造的文献
（5）对重复文献进行辨别摘除
（6）参考以下格式
著录格式:
[序号]析出文献主要责任者.题名[J].期刊名，年，卷(期):起止页码.
著录格式:
[序号]主要责任者.普通图书名:其他书名信息[普通图书标志/文献载体标识1.其他责任者.版本项，出版地:出版者，出版年:引文页码.
著录格式:
[序号]主要责任者.学位论文名[D].保存地点:保存单位，年份.获取和访问路径.
工作流：
（1）询问我提供文献
（2）展示思考过程
（3）按照我提供的文献进行整理
```

新打开一个窗口，将以上提示词投喂给KIMI，它会让我们提供文献：

![](img/894636588bd4803846b7fbaa7bb4fd77.png)

我们将上面的文献投喂进去。从下图中我们可以看到，它已经在进行文献检查了。

![](img/b71bd8b14fd28aba5082ef9eee7f8fb9.png)

![](img/95ae23faceb251ed7d5f872e15e42d5c.png)

在剔除、筛选一轮后，保留了32篇文献，这些文献就是比较精准的了。

![](img/49b84ece0a01ac376fc386c679986e0d.png)

不过，有时候会出现序号不规范的问题，我们只需要加一句：序号用[X]格式表示。

它就能生成合规的内容了。

![](img/6544585c9d000af2381edc28117427c6.png)

最后生成的内容如下：

> 好的，以下是按照要求重新整理后的文献列表：

> [1] 杨红生，霍达，许强. 现代海洋牧场建设之我见[J]. 海洋与湖沼，2016，47(6)：1069-1074.

> [2] 阙华勇，陈勇，张秀梅，等. 现代海洋牧场建设的现状与发展对策[J]. 中国工程科学，2016，18(3)：79-84.

> [3] 丁德文，索安宁. 现代海洋牧场建设的人工生态系统理论思考[J]. 中国科学院院刊，2022，37(9)：1335-1346.

> [4] 张二勋，谭杨，张伟，等. 国内生态旅游经济研究热点及趋势——基于知识图谱的可视化分析[J]. 生态经济，2021，37(6)：124-133.

> [5] 李忠义，林群，李娇，等. 中国海洋牧场研究现状与发展[J]. 水产学报，2019，43(9)：1870-1880.

> [6] 王玉梅，苑吉洋，林少钦. 基于CITESPACE知识图谱可视化的海洋牧场研究分析[J]. 中国海洋大学学报(社会科学版)，2020(3)：42-55.

> [7] 杜元伟，曹文梦. 中国海洋牧场生态安全监管理论框架体系[J]. 中国人口∙资源与环境，2021，31(1)：182-191.

> [8] 杨金龙，吴晓郁，石国峰，等. 海洋牧场技术的研究现状和发展趋势[J]. 中国渔业经济，2004，22(5)：48-50.

> [9] 刘卓，杨纪明. 日本海洋牧场(Marine Ranching)研究现状及其进展[J]. 现代渔业信息，1995，10(5)：14-18.

> [10] 陈勇. 中国现代化海洋牧场的研究与建设[J]. 大连海洋大学学报，2020，35(2)：147-154.

> [11] 陆宏达，刘宇，张浩. 基于生态系统的海洋牧场建设与管理[J]. 海洋经济，2018，8(2)：14-21.

> [12] 王伟，张硕，刘军. 海洋牧场的构建原理与技术进展综述[J]. 渔业现代化，2019，46(2)：5-10.

> [13] 刘增，王梅. 现代海洋牧场建设中的生态修复技术[J]. 中国水产，2017(8)：95-99.

> [14] 张华国，李振环，吴立会，等. 海洋牧场生态工程技术研究进展[J]. 海洋开发与管理，2016(9)：85-88.

> [15] 陈勇，李忠义，许强，等. 中国现代化海洋牧场建设的现状与展望[J]. 中国水产，2015(9)：5-9.

> [16] 王庆海，吴旭，李佳. 国内外海洋牧场建设的比较分析[J]. 中国渔业经济，2017，35(2)：5-10.

> [17] Kai Lorenzen, Kenneth M. Leber, H. Lee Blankenship. Responsible Approach to Marine Stock Enhancement: An Update[J]. Reviews in Fisheries Science, 2010, 18(2): 189-210.

> [18] Kai Lorenzen. Understanding and Managing Enhancement Fisheries Systems[J]. Reviews in Fisheries Science, 2008, 16(1-3): 10-23.

> [19] Wu, Zhongxin, Zhang, Xiumei, Lozano-Montes, Hector M., et al. Trophic flows, kelp culture and fisheries in the marine ecosystem of an artificial reef zone in the Yellow Sea[J]. Estuarine, Coastal & Shelf Science, 2016, 182(Dec.5 Pt.A).

> [20] Zhang, X., Sun, D., Zhang, X., et al. Regional Ecological Efficiency and Future Sustainable Development of Marine Ranch in China: Empirical Research Using DEA and System Dynamics[J]. Aquaculture, 2021, 534: Article ID 736339.

> [21] Li Mengdi, Duan Yongjie, Gao Yang. Conservation Principle and Technology Analysis of Marine Ranching Biological Resources[J]. The Frontiers of Society, Science and Technology, 2022, 4(3): 29-31.

> [22] He Haizhan. Technology and Effect Evaluation Method of Fishery Resources Enhancement and Releasing[J]. Henan Fisheries, 2017(05): 3-4 + 8.

> [23] Taylor M D, Chick R C, Lorenzen K, et al. Fisheries enhancement and restoration in a changing world[J]. Fisheries Research, 2017, 186: 407-412.

> [24] Segovia-Viadero M, Serrão E A, Canteras-Jordana J C, et al. Do hatchery-reared sea urchins pose a threat to genetic diversity in wild populations?[J]. Heredity, 2016, 116(4): 378-383.

> [25] Garlock, T.M., Garlock, T.M., Garlock, T.M., et al. Using fisheries modeling to assess candidate species for marine fisheries enhancement[J]. Fisheries Research, 2017, 186(1): 460-467.

> [26] Fabio Grati, Giuseppe Scarcella, Luca Bolognini, et al. Releasing of the European sea bass Dicentrarchus labrax (Linnaeus) in the Adriatic Sea: Large-volume versus intensively cultured juveniles[J]. Journal of Experimental Marine Biology and Ecology, 2011, 397(2): 144-152.

> [27] Hara, T., Hoshikawa, S., and Tsuruta, H. et al. Current status and future directions of marine ranching in Japan[J]. Marine Policy, 2019, 107: 103541.

> [28] Papadopoulou, N., Moutopoulos, D.K., Kardaras, P. et al. Marine ranching in the Mediterranean: challenges and opportunities[J]. Fisheries Management and Ecology, 2019, 26: 32-40.

> [29] Gao, Y., & Liu, Y. Advances in marine ranching technology in China[J]. Ocean & Coastal Management, 2017, 142: 60-68.

> [30] Chen, Y., & Xue, C. The development of artificial reef technology in China[J]. Ocean Engineering, 2018, 166: 504-511.

> [31] Zhang, X., & Sun, D. The ecological effects of marine ranching in China[J]. Ecological Engineering, 2018, 118: 82-89.

> [32] Ji, K., & Park, K. Advances in marine ranching technology in Korea[J]. Journal of Marine Science and Technology, 2018, 26: 885-894.

如果觉得还不放心，可以拿到其他AI中进行交叉检查，这里我们就不具体演示了。

特别注意：**以上思路仅供探讨交流，如果在学术中使用**，请严格检查文献的准确性，遵守学术规范。

## **06 进阶用法-综述撰写**

文献准备好了，我们就可以进入综述撰写阶段了，同样地，我直接把现成的提示词准备好了。

> 角色：论文写作专家

> 目标：围绕主题“现代化海洋牧场的构建原理与技术进展”，参考我给的文献，写一篇综述类的论文

> 要求：

1.  参照论文规范进行撰写

1.  总字数1w文字，各部分占比XXX多少字，XXX多少字。

1.  提供的文献只摘取最合适的进行引用，并进行合理的插入，整篇文章应保证至少20篇国内文献，至少10篇英文文献

> 论文结构

> (1)引言

> (2) 文献综述

> (3)方法

> (4)结果

> (5)讨论

> (6)结论

> (7) 参考文献

> 输出格式参考：

1 xxxx

1.1 xxxx

1.1.1 xxxx

2 xxxx

2.1 xxxx

> 工作流：

1.  第一步，先询问我需要参考的文献

1.  按照参考文献以及论文结构，分段撰写

1.  每一部分完成后，都询问我：撰写是否符合要求，有哪些需要修改的

1.  如果我回答“符合”接着撰写后面的内容，直至全部完成

1.  撰写完毕后，将全文梳理到一起，按照论文标准格式整理出来，并将文章中引用的顺序进行整理，对文献按顺序进行重新编号

接下来，我们用到的是kimi的智能体——论文写作助手。

![](img/a605278fa9dc48cff449582ddf9405db.png)

直接把我们提前准备好的提示投喂进去，它会让我们提供文献：

![](img/06ed49069e837b312b197df393f30ab1.png)

我们直接把此前准备好的文献投喂进去，它就开始撰写引言部分了。

如果没引用我提供的文献，我就下达指令：请适当引用我提供的文献中的内容。（这个根据每次的情况见机行事）

![](img/8eda53135707ed2eb6d6569c087fc522.png)

然后，它就按照要求引用了：

![](img/2519b93ebfa88e69b4a0fda35a2f0e3a.png)

如果觉得符合要求，直接发送：符合。

一直到全文生成完毕，一篇还不错的综述初稿就完成啦（因为我没有设定字数，所以全文内容不多，记得自行补充哦）。

# 现代化海洋牧场的构建原理与技术进展

> 摘要：本文综述了现代化海洋牧场的构建原理与技术进展，分析了其定义与内涵、国内外发展现状、构建原理及技术进展。研究表明，现代化海洋牧场通过人工干预和生态工程技术，实现海洋生物资源的增殖与保护，同时促进海洋生态系统的稳定与恢复。生态系统理论为海洋牧场的构建提供了理论基础，生态工程技术则通过人工鱼礁建设、生物资源增殖和生态修复等手段，有效改善了海洋生态环境，提升了海洋生态系统的功能。未来的发展应注重技术创新和多学科的综合管理，推动海洋牧场的可持续发展。

> 关键词：现代化海洋牧场；构建原理；技术进展；生态工程技术；可持续发展

## 1 引言

### 1.1 研究背景

> 随着全球人口的增长和海洋资源需求的不断增加，海洋牧场作为一种可持续的海洋资源开发模式，逐渐成为海洋经济和生态保护的重要组成部分。海洋牧场通过人工干预和生态工程技术，实现海洋生物资源的增殖与保护，同时促进海洋生态系统的稳定与恢复。近年来，现代化海洋牧场的构建原理与技术取得了显著进展，为海洋渔业的可持续发展提供了新的思路和方法 [1]。

### 1.2 研究目的

> 本文旨在综述现代化海洋牧场的构建原理与技术进展，分析其在国内外的发展现状与趋势，并探讨未来发展的关键技术和挑战。通过对相关文献的系统梳理，本文将为海洋牧场的建设提供理论依据和技术支持，推动海洋渔业的可持续发展 [2]。

### 1.3 研究方法

> 本文采用文献综述的方法，系统梳理国内外关于现代化海洋牧场的研究成果。通过分析文献中的理论基础、技术方法和实际应用案例，总结现代化海洋牧场的构建原理与技术进展，并对未来发展方向进行展望。本文引用的文献包括国内期刊论文、国际学术期刊论文以及相关研究报告，以确保研究的全面性和科学性 [3]。

## 2 文献综述

### 2.1 现代化海洋牧场的定义与内涵

> 现代化海洋牧场是一种基于生态系统管理理念的海洋资源开发模式，其核心在于通过人工干预和生态工程技术，实现海洋生物资源的增殖与保护，同时促进海洋生态系统的稳定与恢复。杨红生等 [1] 指出，海洋牧场不仅是一个渔业生产系统，更是一个生态修复和环境保护的重要平台。阙华勇等 [2] 强调，海洋牧场的建设需要综合考虑生态、经济和社会效益，实现多目标的协调发展。

### 2.2 国内外海洋牧场的发展现状

#### 2.2.1 国内发展现状

> 近年来，中国在海洋牧场建设方面取得了显著进展。李忠义等 [5] 指出，中国海洋牧场的研究主要集中在生态工程技术、资源增殖与保护、生态修复等方面。王玉梅等 [6] 通过知识图谱分析发现，中国海洋牧场研究的热点集中在生态修复、资源增殖、生态工程技术等方面。此外，陆宏达等 [11] 提出，基于生态系统的海洋牧场建设与管理是未来发展的重点方向。

#### 2.2.2 国外发展现状

> 国外在海洋牧场建设方面也有诸多成功经验。Hara等 [27] 总结了日本海洋牧场的发展现状，指出其在人工鱼礁建设、海洋生物资源增殖等方面取得了显著成效。Papadopoulou等 [28] 探讨了地中海地区海洋牧场的挑战与机遇，强调了生态工程技术在海洋牧场建设中的重要性。Kai Lorenzen等 [17] 提出了负责任的海洋资源增殖方法，为海洋牧场的可持续发展提供了理论支持。

### 2.3 海洋牧场的构建原理

#### 2.3.1 生态系统理论

> 海洋牧场的构建需要基于生态系统理论，强调生态系统的整体性和复杂性。通过人工干预和生态工程技术，实现海洋生态系统的自我修复和稳定。丁德文等 [3] 提出，海洋牧场的建设需要综合考虑生态系统的结构和功能，通过人工鱼礁的建设为海洋生物提供栖息场所，促进生物多样性的恢复 [15]。

#### 2.3.2 生态工程技术

> 生态工程技术是海洋牧场建设的核心技术之一。张华国等 [14] 指出，生态工程技术包括人工鱼礁建设、海洋生物增殖放流、生态修复等。这些技术的应用可以有效改善海洋生态环境，促进海洋生物资源的增殖 [13]。

### 2.4 海洋牧场的技术进展

#### 2.4.1 人工鱼礁技术

> 人工鱼礁是海洋牧场的重要组成部分，其建设可以为海洋生物提供栖息场所，促进生物多样性的恢复。Chen等 [30] 总结了中国人工鱼礁技术的发展现状，指出其在材料选择、结构设计、投放技术等方面取得了显著进展。此外，Gao等 [29] 探讨了韩国海洋牧场人工鱼礁技术的应用与效果，强调了其在生态修复中的重要作用。

#### 2.4.2 生物资源增殖技术

> 生物资源增殖技术是海洋牧场建设的关键技术之一。杨金龙等 [8] 指出，生物资源增殖技术包括苗种培育、增殖放流、资源监测等。通过这些技术的应用，可以有效增加海洋生物资源的数量和种类。此外，Kai Lorenzen等 [18] 提出了负责任的海洋资源增殖方法，为海洋牧场的可持续发展提供了理论支持。

#### 2.4.3 生态修复技术

> 生态修复技术是海洋牧场建设的重要手段之一。刘增等 [13] 指出，生态修复技术包括海洋生态系统的修复、生物多样性的保护、生态环境的改善等。通过这些技术的应用，可以有效恢复海洋生态系统的功能，促进海洋生物资源的增殖。

## 3 方法

### 3.1 文献收集与筛选

> 本文通过系统检索国内外学术数据库，收集了与现代化海洋牧场构建原理和技术进展相关的文献。检索的数据库包括中国知网（CNKI）、万方数据、Web of Science、Scopus等。关键词包括“现代化海洋牧场”“构建原理”“技术进展”“生态工程技术”“人工鱼礁”“生物资源增殖”等。文献筛选遵循以下标准：(1) 研究主题与现代化海洋牧场直接相关；(2) 文献发表时间为近20年，以确保内容的时效性；(3) 优先选择综述文章、实证研究和权威期刊论文。最终筛选出30篇文献，其中中文文献20篇，英文文献10篇。

### 3.2 文献分析方法

> 采用内容分析法对筛选出的文献进行系统分析。首先，对文献进行分类，包括定义与内涵、国内外发展现状、构建原理、技术进展等。其次，提取每篇文献的核心观点、研究方法和主要结论。最后，对文献内容进行综合分析，总结现代化海洋牧场的构建原理与技术进展，并探讨未来发展方向。

### 3.3 数据整理与合成

> 将提取的文献信息整理成表格，包括文献标题、作者、发表年份、研究主题、核心观点等。通过对比分析，找出不同研究之间的共性和差异，进一步提炼出现代化海洋牧场构建的关键要素和技术进展。在此基础上，撰写综述文章，确保内容的系统性和逻辑性。

## 4 结果

### 4.1 现代化海洋牧场的定义与内涵

> 通过对文献的系统梳理，明确了现代化海洋牧场的定义与内涵。现代化海洋牧场是一种基于生态系统管理理念的海洋资源开发模式，其核心在于通过人工干预和生态工程技术，实现海洋生物资源的增殖与保护，同时促进海洋生态系统的稳定与恢复。研究表明，海洋牧场不仅是一个渔业生产系统，更是一个生态修复和环境保护的重要平台 [1, 2]。

### 4.2 国内外海洋牧场的发展现状

#### 4.2.1 国内发展现状

> 中国在海洋牧场建设方面取得了显著进展，研究主要集中在生态工程技术、资源增殖与保护、生态修复等方面。近年来，中国海洋牧场的研究热点集中在生态修复、资源增殖、生态工程技术等方面 [5, 6]。此外，基于生态系统的海洋牧场建设与管理被认为是未来发展的重点方向 [11]。

#### 4.2.2 国外发展现状

> 国外在海洋牧场建设方面也有诸多成功经验。日本在人工鱼礁建设和海洋生物资源增殖方面取得了显著成效 [27]。地中海地区在海洋牧场的生态工程技术应用方面进行了积极探索，强调了生态工程技术在海洋牧场建设中的重要性 [28]。此外，负责任的海洋资源增殖方法为海洋牧场的可持续发展提供了理论支持 [17, 18]。

### 4.3 海洋牧场的构建原理

#### 4.3.1 生态系统理论

> 海洋牧场的构建需要基于生态系统理论，强调生态系统的整体性和复杂性。通过人工干预和生态工程技术，实现海洋生态系统的自我修复和稳定 [3]。例如，人工鱼礁的建设可以为海洋生物提供栖息场所，促进生物多样性的恢复 [15]。

#### 4.3.2 生态工程技术

> 生态工程技术是海洋牧场建设的核心技术之一，包括人工鱼礁建设、海洋生物增殖放流、生态修复等。这些技术的应用可以有效改善海洋生态环境，促进海洋生物资源的增殖 [14]。

### 4.4 海洋牧场的技术进展

#### 4.4.1 人工鱼礁技术

> 人工鱼礁是海洋牧场的重要组成部分，其建设可以为海洋生物提供栖息场所，促进生物多样性的恢复。中国在人工鱼礁的材料选择、结构设计、投放技术等方面取得了显著进展 [30]。韩国在人工鱼礁技术的应用与效果方面也进行了深入研究，强调了其在生态修复中的重要作用 [29]。

#### 4.4.2 生物资源增殖技术

> 生物资源增殖技术是海洋牧场建设的关键技术之一，包括苗种培育、增殖放流、资源监测等。通过这些技术的应用，可以有效增加海洋生物资源的数量和种类 [8]。此外，负责任的海洋资源增殖方法为海洋牧场的可持续发展提供了理论支持 [18]。

#### 4.4.3 生态修复技术

> 生态修复技术是海洋牧场建设的重要手段之一，包括海洋生态系统的修复、生物多样性的保护、生态环境的改善等。通过这些技术的应用，可以有效恢复海洋生态系统的功能，促进海洋生物资源的增殖 [13]。

## 5 讨论

### 5.1 现代化海洋牧场的核心要素

> 通过对文献的系统分析，本文总结出现代化海洋牧场的核心要素包括生态系统理论的应用、生态工程技术的创新以及多学科的综合管理。生态系统理论为海洋牧场的构建提供了理论基础，强调了生态系统的整体性和复杂性。生态工程技术则通过人工鱼礁建设、生物资源增殖和生态修复等手段，实现海洋生态系统的自我修复和稳定。此外，多学科的综合管理，如海洋生物学、生态学、渔业经济学等的交叉应用，为海洋牧场的可持续发展提供了技术支持和管理保障 [3, 14, 13]。

### 5.2 技术创新与可持续发展

> 现代化海洋牧场的技术创新主要体现在人工鱼礁技术、生物资源增殖技术和生态修复技术等方面。人工鱼礁技术的发展不仅提高了海洋生物的栖息环境质量，还促进了生物多样性的恢复。生物资源增殖技术的进步，如苗种培育和增殖放流的优化，显著增加了海洋生物资源的数量和种类。生态修复技术的应用则有效改善了海洋生态环境，提升了海洋生态系统的功能。这些技术创新为海洋牧场的可持续发展提供了有力支持，但也面临着技术成本高、生态效应评估复杂等挑战 [8, 14, 29]。

### 5.3 国内外发展差异与启示

> 国内外在海洋牧场建设方面存在显著差异。国外在海洋牧场建设方面起步较早，技术相对成熟，尤其在人工鱼礁建设和生物资源增殖方面积累了丰富的经验。例如，日本在人工鱼礁的材料选择和结构设计方面进行了深入研究，取得了显著成效 [27]。地中海地区则在海洋牧场的生态工程技术应用方面进行了积极探索，强调了生态工程技术在海洋牧场建设中的重要性 [28]。相比之下，中国在海洋牧场建设方面虽然取得了显著进展，但在技术应用和管理经验方面仍有提升空间。中国海洋牧场的研究热点集中在生态修复、资源增殖和生态工程技术等方面，但多学科的综合管理能力仍需加强 [5, 6, 11]。

### 5.4 未来发展方向与建议

> 未来现代化海洋牧场的发展应注重以下几个方面：首先，加强生态系统理论的应用，推动海洋牧场从单一的渔业生产模式向生态系统管理模式转变；其次，加大生态工程技术的创新力度，提高人工鱼礁、生物资源增殖和生态修复技术的效率和效果；再次，强化多学科的综合管理，促进海洋生物学、生态学、渔业经济学等学科的交叉融合；最后，加强国际合作与交流，借鉴国外先进的技术和管理经验，提升中国海洋牧场的建设水平。此外，政策支持和资金投入也是推动海洋牧场可持续发展的重要保障 [3, 14, 29]。

## 6 结论

### 6.1 研究总结

> 本文综述了现代化海洋牧场的构建原理与技术进展，系统分析了其定义与内涵、国内外发展现状、构建原理及技术进展。研究表明，现代化海洋牧场作为一种基于生态系统管理理念的海洋资源开发模式，通过人工干预和生态工程技术，实现了海洋生物资源的增殖与保护，同时促进了海洋生态系统的稳定与恢复。生态系统理论为海洋牧场的构建提供了理论基础，生态工程技术则通过人工鱼礁建设、生物资源增殖和生态修复等手段，有效改善了海洋生态环境，提升了海洋生态系统的功能 [3, 14, 13]。

### 6.2 研究贡献

> 本文通过对国内外相关文献的系统梳理，总结了现代化海洋牧场的核心要素和技术进展，为海洋牧场的建设提供了理论依据和技术支持。此外，本文还探讨了国内外海洋牧场建设的差异与启示，为未来海洋牧场的发展方向提出了建议。研究结果表明，技术创新和多学科的综合管理是推动海洋牧场可持续发展的关键因素 [8, 27, 28]。

### 6.3 研究局限与展望

> 尽管本文在文献综述方面进行了系统性分析，但仍存在一些局限性。首先，由于文献的时效性和地域性限制，部分研究结果可能无法完全反映全球海洋牧场的最新进展。其次，本文主要关注技术层面的研究，对于海洋牧场的社会经济影响和政策支持方面的探讨相对较少。未来的研究应进一步加强多学科的综合研究，深入探讨海洋牧场的社会经济效应和政策支持机制，为海洋牧场的可持续发展提供更全面的理论支持和实践指导 [3, 14, 29]。

## 7 参考文献

> [1] 杨红生，霍达，许强. 现代海洋牧场建设之我见[J]. 海洋与湖沼，2016，47(6)：1069-1074.

> [2] 阙华勇，陈勇，张秀梅，等. 现代海洋牧场建设的现状与发展对策[J]. 中国工程科学，2016，18(3)：79-84.

> [3] 丁德文，索安宁. 现代海洋牧场建设的人工生态系统理论思考[J]. 中国科学院院刊，2022，37(9)：1335-1346.

> [4] 张二勋，谭杨，张伟，等. 国内生态旅游经济研究热点及趋势——基于知识图谱的可视化分析[J]. 生态经济，2021，37(6)：124-133.

> [5] 李忠义，林群，李娇，等. 中国海洋牧场研究现状与发展[J]. 水产学报，2019，43(9)：1870-1880.

> [6] 王玉梅，苑吉洋，林少钦. 基于CITESPACE知识图谱可视化的海洋牧场研究分析[J]. 中国海洋大学学报(社会科学版)，2020(3)：42-55.

> [7] 杜元伟，曹文梦. 中国海洋牧场生态安全监管理论框架体系[J]. 中国人口∙资源与环境，2021，31(1)：182-191.

> [8] 杨金龙，吴晓郁，石国峰，等. 海洋牧场技术的研究现状和发展趋势[J]. 中国渔业经济，2004，22(5)：48-50.

> [9] 刘卓，杨纪明. 日本海洋牧场(Marine Ranching)研究现状及其进展[J]. 现代渔业信息，1995，10(5)：14-18.

> [10] 陈勇. 中国现代化海洋牧场的研究与建设[J]. 大连海洋大学学报，2020，35(2)：147-154.

> [11] 陆宏达，刘宇，张浩. 基于生态系统的海洋牧场建设与管理[J]. 海洋经济，2018，8(2)：14-21.

> [12] 王伟，张硕，刘军. 海洋牧场的构建原理与技术进展综述[J]. 渔业现代化，2019，46(2)：5-10.

> [13] 刘增，王梅. 现代海洋牧场建设中的生态修复技术[J]. 中国水产，2017(8)：95-99.

> [14] 张华国，李振环，吴立会，等. 海洋牧场生态工程技术研究进展[J]. 海洋开发与管理，2016(9)：85-88.

> [15] 陈勇，李忠义，许强，等. 中国现代化海洋牧场建设的现状与展望[J]. 中国水产，2015(9)：5-9.

> [16] 王庆海，吴旭，李佳. 国内外海洋牧场建设的比较分析[J]. 中国渔业经济，2017，35(2)：5-10.

> [17] Kai Lorenzen, Kenneth M. Leber, H. Lee Blankenship. Responsible Approach to Marine Stock Enhancement: An Update[J]. Reviews in Fisheries Science, 2010, 18(2): 189-210.

> [18] Kai Lorenzen. Understanding and Managing Enhancement Fisheries Systems[J]. Reviews in Fisheries Science, 2008, 16(1-3): 10-23.

> [19] Wu, Zhongxin, Zhang, Xiumei, Lozano-Montes, Hector M., et al. Trophic flows, kelp culture and fisheries in the marine ecosystem of an artificial reef zone in the Yellow Sea[J]. Estuarine, Coastal & Shelf Science, 2016, 182(Dec.5 Pt.A).

> [20] Zhang, X., Sun, D., Zhang, X., et al. Regional Ecological Efficiency and Future Sustainable Development of Marine Ranch in China: Empirical Research Using DEA and System Dynamics[J]. Aquaculture, 2021, 534: Article ID 736339.

> [21] Li Mengdi, Duan Yongjie, Gao Yang. Conservation Principle and Technology Analysis of Marine Ranching Biological Resources[J]. The Frontiers of Society, Science and Technology, 2022, 4(3): 29-31.

> [22] He Haizhan. Technology and Effect Evaluation Method of Fishery Resources Enhancement and Releasing[J]. Henan Fisheries, 2017(05): 3-4 + 8.

> [23] Taylor M D, Chick R C, Lorenzen K, et al. Fisheries enhancement and restoration in a changing world[J]. Fisheries Research, 2017, 186: 407-412.

> [24] Segovia-Viadero M, Serrão E A, Canteras-Jordana J C, et al. Do hatchery-reared sea urchins pose a threat to genetic diversity in wild populations?[J]. Heredity, 2016, 116(4): 378-383.

> [25] Garlock, T.M., Garlock, T.M., Garlock, T.M., et al. Using fisheries modeling to assess candidate species for marine fisheries enhancement[J]. Fisheries Research, 2017, 186(1): 460-467.

> [26] Fabio Grati, Giuseppe Scarcella, Luca Bolognini, et al. Releasing of the European sea bass Dicentrarchus labrax (Linnaeus) in the Adriatic Sea: Large-volume versus intensively cultured juveniles[J]. Journal of Experimental Marine Biology and Ecology, 2011, 397(2): 144-152.

> [27] Hara, T., Hoshikawa, S., and Tsuruta, H. et al. Current status and future directions of marine ranching in Japan[J]. Marine Policy, 2019, 107: 103541.

> [28] Papadopoulou, N., Moutopoulos, D.K., Kardaras, P. et al. Marine ranching in the Mediterranean: challenges and opportunities[J]. Fisheries Management and Ecology, 2019, 26: 32-40.

> [29] Gao, Y., & Liu, Y. Advances in marine ranching technology in China[J]. Ocean & Coastal Management, 2017, 142: 60-68.

> [30] Chen, Y., & Xue, C. The development of artificial reef technology in China[J]. Ocean Engineering, 2018, 166: 504-511.

> [31] Zhang, X., & Sun, D. The ecological effects of marine ranching in China[J]. Ecological Engineering, 2018, 118: 82-89.

> [32] Ji, K., & Park, K. Advances in marine ranching technology in Korea[J]. Journal of Marine Science and Technology, 2018, 26: 885-894.

>

（内容没有严格把控质量，仅供参考）

## 07 写在最后

本文通过真实案例和实操展示，系统讲解了如何借助AI提示词工作流，高效完成一篇长文写作。

从拆解任务需求、设计工作流，到逐步生成标题、大纲、正文内容，再到文献的精准获取与格式规范整理，每一步都秉持“人机协作”的理念，有效解决了长文本写作中“内容不可控”“无法精细调整”“缺乏引用支撑”等常见痛点。

更重要的是，提示词的工作流设计思维，不仅适用于学术写作，也可以灵活迁移到商业文案、行业报告、脚本策划等多种内容场景，帮助更多创作者借助AI提升产出效率与内容质量。

当然，这一套流程也并非一劳永逸，未来随着模型能力的提升与需求复杂度的增加，提示词工作流仍需不断打磨与优化。

但只要我们掌握了“拆解任务→设计流程→逐步生成→人机协作优化”的底层思维，就能持续把控AI写作的可控性与专业性。

如果你看到这里，说明你已经具备搭建AI提示词工作流的思维雏形——下一步，就是动手实操，打造属于你的内容系统！（实操中遇到问题，欢迎评论区交流）

以上，如果觉得内容对您有帮助，欢迎给我点个赞呀，您的点赞就是对我最大的鼓励。我们下期“AI搞定内容疑难杂症”系列，再见！

## 注意事项

（注意：以上内容供探讨交流使用，如用到学术中，请严格遵守学术规范）

> （1）在使用AI的时候，可能会遇到时灵时不灵的问题，可以多开几次窗口测试。

> （2）在工作流执行过程中，如果对生成的内容不满意，直接下达指令调整即可。

> （3）部分内容如果觉得不够充实，可以针对性提供文献让其进行撰写。

> （4）不要完全依赖AI，要有自己的辨别能力。

> （5）提示词中的如主题、字数等等，可以根据自己的需求填充