# 输入标题，AI 自动出饮食养生漫画（n8n + Coze 实操）



看到别人发的养生类漫画阅读量很高，自己却苦于文案写不出、图片做不出来？今天分享一个高效实操方案：用 n8n 配合 Coze，搭建一条自动运转的漫画产线。只需提交【主题标题】和【所需页数】，系统就会自动完成文案创作、AI 绘图和版面排版，稍等片刻，完整漫画就会呈现在公众平台草稿。

## 1. 前言

最近各圈子一直在讨论漫画账号回暖，其中饮食养生这一细分方向表现不错。我曾经用 Coze 搭建过一个类似项目（[一个基于 Coze 的美食漫画项目](https://pa23ntdf1gf.feishu.cn/docx/R4bodmwpHoQpHVxUDcjccwtUnlb?from=from_copylink)），但实际效果不尽如人意：出图总是不够出彩，文字方面也不出色。后来上手 n8n 后用得挺顺，就想能不能用 n8n 来负责撰写文案以及制作图片（文案用 Gemini 2.5 pro），再借助 Coze 里的画板拼接，最后同步到公众平台草稿。花了大半天，流程终于跑通。

![](img/6a1253abd9dfdab9f3ea2a9bb83e94c9.png)

页面下方有一个【运行工作流】按钮，点开后会出现一个表单界面，选择内容类别（包括饮食内容和养生内容），在标题栏输入漫画主题（例如“中国五大养肝食材”），在张数栏设定所需页数，最后点击【提交】。

![](img/d61921512f2c2c4eba661dbb22c95a19.png)

等待片刻，完整漫画就会呈现在公众平台草稿：

![](img/8e0e53f56b6bd3ad4d4f37a19140a355.png)

![](img/fea5c8e076cfafc0f97ffe1167a7be8a.png)

![](img/c1fdce2426a790bf7f3b699c3598f451.png)

这套方案结合了 n8n 和 Coze 的工具长处，支持制作饮食内容与养生内容的漫画，有需求的朋友赶紧收藏，按步骤跟着操作一遍～

完整实现步骤请参考：[https://pa23ntdf1gf.feishu.cn/wiki/O47Ywjga4ijJnfk05Mhcq3jFnwe?from=from_copylink](https://pa23ntdf1gf.feishu.cn/wiki/O47Ywjga4ijJnfk05Mhcq3jFnwe?from=from_copylink)