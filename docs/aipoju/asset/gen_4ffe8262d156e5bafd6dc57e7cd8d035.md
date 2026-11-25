# AI写万字长文，30分钟一气呵成（附文献检索全流程）

各位好，我是文宇，主攻AIP赛道。加入“破局”社群后，四个月内全网视频账号粉丝突破2.3万，公众号订阅用户超过8000。此外，我拥有七年B端文案打磨经验，专精于AI商业高阶文案创作。

平时我喜欢钻研各种奇奇怪怪的课题，用AI攻克内容制作中的棘手问题。本次分享的是“AI破解内容疑难杂症”系列的第一期——万字长篇实战篇。

本文重点攻克长文创作中的两大难题：

第一，很难对长文中的某个章节进行精准修改；
第二，长文中无法插入参考文献引用。

为此，我整理出一套可落地的提示词与工作流，供大家参考。另外，我还特别准备了一套全网独家的综述系列提示词，涵盖文献检索、格式整理和综述生成，助你十分钟内完成综述初稿。

## 01 工作流到底是什么？

在进入正题前，先聊聊“工作流”这个概念。

还记得小时候玩乐高吗？搭一个复杂模型，通常要分步骤进行：先排出零件清单，再组装底座，接着逐层叠加，最后进行细节装饰。

我们日常处理任何一件事，都会遵循一定的步骤。这一套有序的步骤，就是工作流。

## 02 怎样把工作流写进提示词？

工作流怎么应用到AI写作里？我们一起拆解一个实际场景。

假设你是一名营销策划人员，老板要求你在明天前提交一份2024年年度总结报告，为明年的AI产品营销打基础。报告需结合最新的人工智能市场动态，并配备最新数据支撑，字数控制在1万字左右。

这个需求里包含几个核心要素：2024年总结报告、为明年AI产品营销做准备、最新AI市场情况、最新数据支撑、1万字字数。

把需求套进基础模板：

[PRE0]

把这个提示词发给AI，虽然能生成较长的文本，但依然无法解决开头提到的那两个痛点。

真正能化解难题的，是工作流。下面我们逐步搭建。

首先，虽然有了主题，却还缺一个合适的标题，所以先让AI帮忙拟定：

（1）围绕目标和要求，在全网检索相关素材，为年终总结报告会撰写一个吸引人的标题。

标题确定后，接着生成架构：

（2）依据标题方向，输出一个大纲，至少包含六个部分。生成完毕后，询问我：“是否符合要求？”如有修改请告诉我；如果我回复“符合”，则继续下一步。

大纲有了，接下来填充字数，达到1万字：

（3）分段生成内容，每段不少于2000字。每完成一段，询问我：“是否符合要求？”如有修改请告诉我；若我回复“符合”，则继续生成下一段。

各部分全部生成后，进行汇总：

（4）把每一部分生成的内容整合到一起。

整合完成后，还有一个关键环节绝不能跳过：

（5）对汇总后的全文进行校对，核实数据和内容的准确性。

## 03 实战演示：长文写作

将上述工作流整合到基础模板中，以下是具体案例演示。

[PRE1]

### DeepSeek

用DeepSeek测试一下。它会直接输出标题和大纲，并询问是否符合要求：

[PRE2]

回复“符合”后，它会继续撰写。

下一部分完成后，它会再次询问是否继续生成。你可以根据实际需要调整，也觉得满意时可让它直接完成全部内容。

[PRE3]

### Kimi

把刚才准备好的提示词复制到Kimi中，观察效果：

[PRE4]

我们尝试让它修改大纲：帮我再增加一个大纲标题。

[PRE5]

最终生成的内容里，确实多出了一个标题。

[PRE6]

### ChatGPT 4o

最后试试ChatGPT 4o，把同样的提示词复制进去。它也能快速生成大纲，并按照工作流逐步提问：

[PRE7]

受篇幅限制，以上三款AI的正文部分就不逐一演示了，建议大家自行实操。工作流的妙处在于：只需输入你准备好的提示词，安静等在一旁，连续回复“符合”两个字，全部内容就会依次生成。

需要注意，部分AI的上下文处理能力并不出众，比如DeepSeek，有时需要额外下指令才能确保它执行到位。

### 工作流带来的价值

（1）分段生成内容，我们可以逐段审核并提出修改要求，确保品质达标，让AI真正成为“勤劳的牛马”。

（2）对提示词基础较薄弱的朋友来说，这套方法能快速产出长文，大幅降低提问门槛。

（3）还能衍生出很多玩法，比如生成完毕后让AI自行校对，或者让它自动插入参考文献。

## 04 进阶技巧：文献检索

不能落地的提示词都是耍流氓。

提示词的意义，在于服务人类，解决现实中的实际需求。

下面我就直接拿出压箱底的文献检索提示词。这套提示词全网首发，独一份，且看且珍惜。

这里使用的是Kimi的k1.5长思考模型，并开启联网功能。

[PRE8]

把下面这段提示词直接发给Kimi：

[PRE9]

将提示词投喂给Kimi后，生成的中文文献部分如下：

[PRE10]

生成的英文文献部分如下：

[PRE11]

请注意，按照第一条工作流的要求，第一次只生成了10篇中文和10篇英文。接下来需要继续发送【符合】，才能继续产出后续文献：

[PRE12]

> 我为什么把40篇文献拆分成两次生成？

> 很简单，实践中发现，一次性向AI提出的要求越多，生成结果的精准度就越低。因此需要拆分开来，以此保证文献生成的准确度。

40篇文献全部生成完毕后，就要执行工作流中的最后一步：按序号整理。我们只需发送一个【继续】，Kimi就会继续工作。

[PRE13]

最终生成的文献如下，基本上没有AI幻觉了：

> [1] 杨红生，霍达，许强. 现代海洋牧场建设之我见[J]. 海洋与湖沼，2016，47(6): 1069-1074.
>
> [2] 阙华勇，陈勇，张秀梅，等. 现代海洋牧场建设的现状与发展对策[J]. 中国工程科学，2016，18(3): 79-84.
>
> [3] 丁德文，索安宁. 现代海洋牧场建设的人工生态系统理论思考[J]. 中国科学院院刊，2022，37(9): 1335-1346.
>
> [4] 张二勋，谭杨，张伟，等. 国内生态旅游经济研究热点及趋势——基于知识图谱的可视化分析[J]. 生态经济，2021，37(6): 124-133.
>
> [5] 李忠义，林群，李娇，等. 中国海洋牧场研究现状与发展[J]. 水产学报，2019，43(9): 1870-1880.
>
> [6] 王玉梅，苑吉洋，林少钦. 基于CITESPACE知识图谱可视化的海洋牧场研究分析[J]. 中国海洋大学学报(社会科学版)，2020(3): 42-55.
>
> [7] 杜元伟，曹文梦. 中国海洋牧场生态安全监管理论框架体系[J]. 中国人口∙资源与环境，2021，31(1): 182-191.
>
> [8] 杨金龙，吴晓郁，石国峰，等. 海洋牧场技术的研究现状和发展趋势[J]. 中国渔业经济，2004，22(5): 48-50.
>
> [9] 刘卓，杨纪明. 日本海洋牧场(Marine Ranching)研究现状及其进展[J]. 现代渔业信息，1995，10(5): 14-18.
>
> [10] 陈勇. 中国现代化海洋牧场的研究与建设[J]. 大连海洋大学学报，2020，35(2): 147-154.
>
> [11] 陆宏达，刘宇，张浩. 基于生态系统的海洋牧场建设与管理[J]. 海洋经济，2018，8(2): 14-21.
>
> [12] 王伟，张硕，刘军. 海洋牧场的构建原理与技术进展综述[J]. 渔业现代化，2019，46(2): 5-10.
>
> [13] 刘增，王梅. 现代海洋牧场建设中的生态修复技术[J]. 中国水产，2017(8): 95-99.
>
> [14] 张华国，李振环，吴立会，等. 海洋牧场生态工程技术研究进展[J]. 海洋开发与管理，2016(9): 85-88.
>
> [15] 陈勇，李忠义，许强，等. 中国现代化海洋牧场建设的现状与展望[J]. 中国水产，2015(9): 5-9.
>
> [16] 王庆海，吴旭，李佳. 国内外海洋牧场建设的比较分析[J]. 中国渔业经济，2017，35(2): 5-10.
>
> [17] 张华国，李振环，吴立会，等. 海洋牧场生态工程技术研究进展[J]. 海洋开发与管理，2016(9): 85-88.
>
> [18] 李忠义，林群，李娇，等. 中国海洋牧场研究现状与发展[J]. 水产学报，2019，43(9): 1870-1880.
>
> [19] 刘增，王梅. 现代海洋牧场建设中的生态修复技术[J]. 中国水产，2017(8): 95-99.
>
> [20] 陈勇，李忠义，许强，等. 中国现代化海洋牧场建设的现状与展望[J]. 中国水产，2015(9): 5-9.
>
> [21] Kai Lorenzen, Kenneth M. Leber, H. Lee Blankenship. Responsible Approach to Marine Stock Enhancement: An Update[J]. Reviews in Fisheries Science, 2010, 18(2): 189-210.
>
> [22] Kai Lorenzen. Understanding and Managing Enhancement Fisheries Systems[J]. Reviews in Fisheries Science, 2008, 16(1-3): 10-23.
>
> [23] Wu, Zhongxin, Zhang, Xiumei, Lozano-Montes, Hector M., et al. Trophic flows, kelp culture and fisheries in the marine ecosystem of an artificial reef zone in the Yellow Sea[J]. Estuarine, Coastal & Shelf Science, 2016, 182(Dec.5 Pt.A).
>
> [24] Zhang, X., Sun, D., Zhang, X., et al. Regional Ecological Efficiency and Future Sustainable Development of Marine Ranch in China: Empirical Research Using DEA and System Dynamics[J]. Aquaculture, 2021, 534: Article ID 736339.
>
> [25] Li Mengdi, Duan Yongjie, Gao Yang. Conservation Principle and Technology Analysis of Marine Ranching Biological Resources[J]. The Frontiers of Society, Science and Technology, 2022, 4(3): 29-31.
>
> [26] He Haizhan. Technology and Effect Evaluation Method of Fishery Resources Enhancement and Releasing[J]. Henan Fisheries, 2017(05): 3-4 + 8.
>
> [27] Taylor M D, Chick R C, Lorenzen K, et al. Fisheries enhancement and restoration in a changing world[J]. Fisheries Research, 2017, 186: 407-412.
>
> [28] Segovia-Viadero M, Serrão E A, Canteras-Jordana J C, et al. Do hatchery-reared sea urchins pose a threat to genetic diversity in wild populations?[J]. Heredity, 2016, 116(4): 378-383.
>
> [29] Garlock, T.M., Garlock, T.M., Garlock, T.M., et al. Using fisheries modeling to assess candidate species for marine fisheries enhancement[J]. Fisheries Research, 2017, 186(1): 460-467.
>
> [30] Fabio Grati, Giuseppe Scarcella, Luca Bolognini, et al. Releasing of the European sea bass Dicentrarchus labrax (Linnaeus) in the Adriatic Sea: Large-volume versus intensively cultured juveniles[J]. Journal of Experimental Marine Biology and Ecology, 2011, 397(2): 144-152.
>
> [31] Hara, T., Hoshikawa, S., and Tsuruta, H. et al. (2019). Current status and future directions of marine ranching in Japan. Marine Policy, 107: 103541.
>
> [32] Papadopoulou, N., Moutopoulos, D.K., Kardaras, P. et al. (2019). Marine ranching in the Mediterranean: challenges and opportunities. Fisheries Management and Ecology, 26: 32-40.
>
> [33] Gao, Y., & Liu, Y. (2017). Advances in marine ranching technology in China. Ocean & Coastal Management, 142: 60-68.
>
> [34] Chen, Y., & Xue, C. (2018). The development of artificial reef technology in China. Ocean Engineering, 166: 504-511.
>
> [35] Zhang, X., & Sun, D. (2018). The ecological effects of marine ranching in China. Ecological Engineering, 118: 82-89.