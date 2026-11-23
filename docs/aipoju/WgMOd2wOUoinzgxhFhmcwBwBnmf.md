# 【ChatGPT实践篇】和NewBing斗智斗勇，我终于画出了chatgpt plugin最全表格

> 来源：[https://e0749igednw.feishu.cn/docx/WgMOd2wOUoinzgxhFhmcwBwBnmf](https://e0749igednw.feishu.cn/docx/WgMOd2wOUoinzgxhFhmcwBwBnmf)

# 背景

前几天写chatgpt plugin介绍文档，发现目前chatgpt可支持的plugin已经达到70种，还不少

但官方文档上并看到没有全面的介绍~

这些插件基本老外开发的，乍一看，压根儿不太清楚它们的具体功能。

于是，我就想制作一份全面的chatgpt plugin列表。

但是，70多种插件，自己码起来太费劲了。

这种费时费力的事情，还是交给ChatGPT吧😂

# 存在问题

显然，这里还有个问题，chatgpt只知道2021年9月以前的知识，chatgpt plugin最近才发布上线，它不知道啊！

![](img/32d1ac07f5db60265e51066fef76b098.png)

怎么办呢？

我们得让chatgpt知道plugin的最新信息。最直接的做法：让ChatGPT联网。

# 解决方案

说到联网，自然就想到了**newbing！**但实施过程可谓是一波三折，以下是我和它的来回拉扯。

## Round 1

自从发现new bing喜欢偷懒（只给意见和建议，不干实事）之后，我就很少用它了~

不过这次需要联网回答，是时候该它表现表现了！

我输入了如下问题：

> 帮我列出OpenAI目前支持的所有chatgpt plugin的种类和功能，用markdonw表格形式输出

然而，new bing却并没有达给出我需要的结果，答案不全。

![](img/095547463e30c99c6de3da3bcc3b4da6.png)

## Round 2

但是仔细看，它**引用的是OpenAI官网内容，官网上**确实只介绍了这些插件，好像也不能全怪它~

怎么办呢？

官网上没有，可以搜其他的网站。

这里还有一个小技巧：怎样让new bing准确的找到你需要的内容？

比如，这里我需要它列出完整的70种插件，核心要求就是70种。

于是，我先问它“总共有多少种chatgpt plugin”， 引导它去找最全的chatgpt插件信息

![](img/6f86b4f4081668730caf3d766637e2d2.png)

果然，这次它没有让我失望，找到了其他网页上的信息

## Round 3

接下来似乎简单了，接着问就行了。然而，new bing再次狠狠地打了我地脸~

![](img/682bfcc6f74fb146fd4ba71d914dec0e.png)

怎么又回去了？wtf😒

我不甘心，接着问。

![](img/a7841e2182d3a73509b3fe0ca7ea8a80.png)

得了，new bing直接罢工：它做不到~

## Round 4

我忍不住开始怀疑自己：

是我提出的要求太无理了吗？是我太过分了吗？

mu啊~

到底是哪里不对呢？

既然强来不行，我只好**做出妥协**：

bing弟，你只需要帮我找到那些涉及70种插件表述的网页，剩下的交给你哥GPT4！

![](img/ace5f249deb80aea9d5b742b94f2df23.png)

我点进网页看了下，确实有完整的表格，但是图片模糊，还有大大的水印，不能用。

> 其实这里还有一个思路，用ocr识别图片文字，再编辑一下。不过，这不是本文的重点

![](img/954791c3d3d5f258ccde73a861e6cccd.png)

我更关心的是关于插件内容的介绍，但是这里只列出了部分，还是不行

![](img/bdcf2d2060fb1094977d88bd54f4aa17.png)

于是，我继续追问

![](img/e4ba19ee514d760d568061be2730265f.png)

可以看出，它给出了新的地址~

点进去，终于给出了完整的内容，泪奔！

![](img/7f8ead275fd408268b784c1f5487b0d7.png)

---

剩下的故事就简单了，交给任劳任怨、强大可靠的GPT4就可以了！

![](img/b217cdbc0c00fafcc0936d5e21ed3223.png)

![](img/23a0579715b5e01d8eff12cf24a63c95.png)

## 总结

到此，一个完整的chatgpt plugin表格就完成了！

当然，这里我的实施流程仅供参考，主要是向大家展示利用chatgpt联网功能的一个思路。应用过程中，你可以充分发挥，随意实践！

比如：采用谷歌WebChatGPT插件也可以实现联网功能。

当然，最期待的还是OpenAI的官方联网插件。可惜我暂时还用不了，后续权限开通后再试下，希望不会像bing这么大爷😂

觉得不错的话，就点个赞再走吧~

### 彩蛋：最全ChatGPT Plugin表格