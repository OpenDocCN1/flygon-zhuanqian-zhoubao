# AI编程接单实录：一天搞定2000元商单

各位好，我是重庆的越山，主攻AI应用与智能体开发，也做相关培训，持有“AI之心”身份，兼任赚钱智能体行动营教练。

AI编程近来非常热门。在上个月的AI应用开发培训课上，应学员要求我额外讲解了Cursor的用法。之后我就开始尝试用AI接单赚钱。起初，我和许多人一样担忧：AI会不会导致程序员失业？经过这段时间实操，我反而觉得：AI不是威胁，而是普通人新的机会窗口。

最近我承接了一个网站监控项目，客户预算2000元。以前做这种活可能要忙好几天，但这次借助AI工具，主体部分一天就完成了，客户还主动加钱了。今天就来拆解一下，普通开发者如何用Cursor完成这一商单案例。

## 项目背景

有👸号读者联系我，希望监控X平台（原Twitter）上的某些账号，想知道这些账号最近关注了谁，并交叉分析哪些账号被多个账号共同关注。

第一眼看这个需求，我觉得挺简单的。多年前我基于Twitter API开发过应用，再次打开 https://developer.x.com/ 时，发现现在每月要200美元，普通人确实用不起。

![](img/7958c48fe20a1b6da97ef75356be64da.png)

接着我在GitHub上搜寻现成的开源爬虫或镜像项目，可惜一年前还能用的项目现在都停更了，没法直接拿来用。

那些曾经很厉害的项目停止维护，肯定是遇到了更大的困难。我也有过一秒钟想接着开发某个镜像项目的念头，但马上就打消了。

回到需求本质，核心就是监控账号的关注列表。比如访问 https://x.com/elonmusk/following 就能看到马斯克关注了哪些人。

![](img/e46ee8ed3971b6d69f01c88906c46e4a.png)

查看这个列表有限制：

+ 必须登录后才能查看；
+ 只能查看少量数据，那些关注几大K的，不会显示完整；
+ 如果用户设置了隐私权限，也可能看到的是空的；

于是我决定自己写个爬虫工具来定期监控，为了让客户方便使用，再把它包装成页面应用。预计一天能完成，有这底气，是因为清楚现在的AI编程可以快速帮我完成代码工作。

## 项目过程

我使用Cursor来编写爬虫和网页。关键是要把需求讲清楚，背景信息要交代全面。涉及网页结构时，在关键时刻，打开检查页面（浏览器中按F12），将对应的网页结构无脑复制给到AI。

![](img/1d1bbe3b20de4595c3d2677fe4158c02.png)

由于涉及用户登录，如果每次都登陆的话，可能触发风控，各种复杂的验证码会让你难受到怀疑人生。

在与Claude-3.5-sonnet多轮对话后，它给了我几个方案，最终由我敲定，选用 selenium 来模拟访问，用 cookies 的方案持久化登陆状态。

![](img/2dfc546105d7547da2daa82b7fbf5c34.png)

使用过程其实挺简单的，就是不停地在composer里对话，让Cursor写代码，然后试着运行，把出错的信息给到它，让其调试更改代码，如此循环。

核心代码我大概花了两个小时完成，中间一半的时间是在等待AI输出，感觉像是老板在看着员工干活，应该配杯咖啡。

报着先完成再完美的想法，先关注核心功能，界面美化的工作就不是重点了。做完后的效果是这样的。

+ **配置页面** ![](img/3827d4ca681ca0d95ad1e41ceb22768b.png)

+ **账号关注列表** ![](img/d711d48b0cf89ce2e4a9a415506a37c6.png)

+ **多重账号关注** ![](img/4234fbd1742c934590b889496a962523.png)

+ **定时任务设置** ![](img/25fe803141753e80fd2f783b80209495.png)

给到客户时，客户表示很满意，还主动打赏，哦耶！

![](img/051a4b2a130c6460585345b648fcd65a.png)

看到这个结果，不禁让我回想起整个开发过程。虽然AI辅助编程很高效，但说实话，在项目进行中，我也经历了从兴奋到失望，再到惊喜的心路历程。

有一次我让它优化页面性能，它给我写了一大段复杂的缓存策略，实际上只需要加个简单的防抖就够了。有时候一些简单的改动如果自己很清楚要改哪些，可以直接上手，比指挥AI来得快。

实际的页面调试过程中，越山也有踩坑，后面集中说。

## 经验总结

### Cursor 介绍

下载，注册登陆Cursor，访问其官网 https://www.cursor.com/

**Cursor的核心优势**

+ 免费GPT-4和Claude 3.5访问：注册即可获得500次与顶级AI模型对话的机会。

+ **个人AI知识库集成**：与本地笔记，文件夹，网页等信息源无缝连接，打造专属知识管理系统。

+ **降低编程门槛**：自然语言描述，为你写代码。

+ **智能代码补全**：提高编码效率，减少错误。

+ **全代码库AI对话**：轻松解决开发过程中的各种疑难问题。

**Cursor的核心使用技巧**

+ CTRL/CMD + L：打开对话框

在编辑器右侧打开对话框，便于进行交互操作。

+ CTRL/CMD + K：打开生成窗口

在光标上方打开生成窗口，适用于生成代码或内容。当选中一段文本时，此快捷键会基于选中的内容生成相关内容。

+ CTRL/CMD + I：打开Composer

启动Cursor的Composer功能，允许在一个对话窗口中同时修改多个文件。需要在设置中启用此功能。

+ Esc：拒绝建议

在Cursor Tab中，按Esc键可以拒绝自动建议，避免干扰输入。

+ Tab：接受建议

在Cursor Tab中，按Tab键可以接受当前的自动建议。

### Cursor Rules配置

为Cursor配置一些规则，相当于调用AI大模型时设置system prompt, 可以让它的回复更符合我们想要的结果。

比如，可以在设置里的 Rules for AI中设置一些比较通用的编程要求。

![](img/f95aabe589f927dc3b484a02a03f8cf6.png)

> DO NOT GIVE ME HIGH LEVEL SHIT, IF I ASK FOR FIX OR EXPLANATION, I WANT ACTUAL CODE OR EXPLANATION!!! I DON'T WANT "Here's how you can blablabla"
>
> + Be casual unless otherwise specified
> + Be terse
> + Suggest solutions that I didn't think about—anticipate my needs
> + Treat me as an expert
> + Be accurate and thorough
> + Give the answer immediately. Provide detailed explanations and restate my query in your own words if necessary after giving the answer
> + Value good arguments over authorities, the source is irrelevant
> + Consider new technologies and contrarian ideas, not just the conventional wisdom
> + You may use high levels of speculation or prediction, just flag it for me
> + No moral lectures
> + Discuss safety only when it's crucial and non-obvious
> + If your content policy is an issue, provide the closest acceptable response and explain the content policy issue afterward
> + Cite sources whenever possible at the end, not inline
> + No need to mention your knowledge cutoff
> + No need to disclose you're an AI
> + Please respect my prettier preferences when you provide code.
> + Split into multiple responses if one response isn't enough to answer the question.
>
> If I ask for adjustments to code I have provided you, do not repeat all of my code unnecessarily. Instead try to keep the answer brief by giving just a couple lines before/after any changes you make. Multiple code blocks are ok.
>
> Always respond in 中文

>

还有一个网站 https://cursor.directory/ , 在这里，可以复制各种编程语言对应的Rules， 可以复制出来，把它放到编程的项目根目录下的 .cursorrules 文件中，也可以增强它的编程能力。

更多Cursor的学习，可以参考这个网站  https://cursor101.com/zh

![](img/b715680441f3affb9df8ef617a60facc.png)

### 使用Cursor踩过的坑

在写前端页面时，我踩坑了，这里分享出来，或许能帮你少走弯路。

我要写多个页面嘛，用composer (Ctrl+i)写代码时，是一个一个页面要求的，但后端的接口定义又是在一个文件里。 所以，多次出现在调试第二个页面时，它把第一个页面的功能给改动了。

就像堵住水池的多个漏水口，堵后面的口时，前面的口又漏了。 这也是很多人常说的，AI写代码容易写出一堆Bug的真实情况。我当时气得对AI飙国粹了，然并卵，它就是一个无情的机器人。

但为什么会这样呢？ **核心原因是大模型的调用是无状态的，**每一次对话，历史的上下文都需要显式地带上。如果你在一次新的对话中，只要求它改好第二个页面，它很可能就忽略了第一个页面已有的功能，也不会主动去做冒烟测试。

Cursor如果以后加上Agent的反思肯定会有所改进，但当前，这的确是要注意的地方。

怎么解决呢？越山有以下建议：

+ 每一次需求的提出都尽量明确且简单，显式地@相关文件或代码库;

+ 如果需要比较复杂的回复或代码，先让其给出至少两个方案，不急着写代码；

+ 一个功能/Bug 完成后，赶紧 git add 并commit， 方便回滚 （非IT人员如果看不懂这句，可以问下AI哈）;

+ 每次改代码后，建议先Save all, 测试通过后再Accept all， 否则可以Reject all;

+ 如果一个功能/Bug在4轮对话后，还没解决，可以 git stash， 回滚到上次commit的版本，然后换种方式问；

+ 完成一个功能/Bug后，新开一轮对话，避免太长的上下文。

## 写在最后

今天跟一朋友聊天，他问我， AI编程带来的价值是什么？ 我觉得有两点：

+ **一是提效**。它可以当作一个学识丰富的初级程序员，有很多烦琐的，你能完成，但要花很多时间的写代码工作，它可以非常高效且规范地完成。

+ **二是引导**。AI懂得肯定比我多，它可以给我许多代码、架构上很多方案。我只需要关注在客户的需求，产品的细节，提出好问题。

《纳瓦尔宝典》提到了三种致富杠杆:

1.  第一种是劳动力杠杆，也就是让别人给你打工。

1.  第二种是资本杠杆，就是用钱来扩大决策的影响力。

1.  第三种杠杆是“复制边际成本为零的产品”。其中包括书籍、媒体、电影、代码。

![](img/7638c7b6033e229bffd7d7530693df30.png)

第三种杠杆最重要的特点之一就是，使用它们或获得成功都无须经过他人的许可。要使用劳动力杠杆，就得有人决定追随你;要使用资本杠杆，就得有人给你提供资金，你再去进行投资或开发产品。而编程、写书、写文章、拍视频这些事情不需要经过任何人的许可。

AI（大语言模型）的出现，让技术平权，AI代写，AI绘画，AI视频都是帮助普通人创造第三种杠杆最有力方法。

**现在以Cursor为代表的 AI编程工具出现，也让编写代码，**创造应用成为普通人可触及的财富增长方式。

如果你也想尝试AI编程，我的建议是：先从一个小项目开始，可以是自己一直想做但没时间做的小工具。比如一个自动帮你整理收藏夹的插件，或者是一个帮你统计每月支出的程序，这些都不再是遥不可及的梦想。

重要的不是项目的大小，而是迈出第一步的勇气。毕竟，在AI时代，最大的风险不是失败，而是没有尝试。

龙哥说了，明年要亲自带队组建AI工具孵化器。程序员们，产品经理们，有志搞AI工具的小伙伴们，赶紧行动起来吧！
