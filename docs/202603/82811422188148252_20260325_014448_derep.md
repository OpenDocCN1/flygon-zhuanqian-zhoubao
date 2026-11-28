# 实测 Multi Search Engine：网红神技当场翻车







# 引子

## 满屏帖子都在吹 Multi Search Engine 这个 skills，它真有那么神？

## 随手截两张：

![图片.png](img/ce792c0619c3da98fb74ec9484b83e33.png)

![图片.png](img/891d21138e3771de495714d877d02918.png)

![图片.png](img/e2fdd00192bec3ad562cc995ae946ab9.png)

## 可我脑子里冒出一串问号：真要是天花板级别的工具，那些靠搜索吃饭的商业大厂还怎么混？

## 行，那我就亲自下场折腾一番

# 先把 Multi Search Engine v2.0.1 拉下来

下载地址：https://clawhub.ai/gpyangyoujun/multi-search-engine

![图片.png](img/c093c6afd59cc78c148c3cca2a7eb114.png)

存到本地哪个文件夹都行，随你方便。

# 第一步，让我的小龙虾 openclaw 先做个体检

我丢给它的提示词：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

# 小龙虾查完给出的判断：这东西不适合拿出来发布

![图片.png](img/84ca7fc3bae78c11c26fedf3830d93e2.png)

![图片.png](img/46336566c50f600d6a2437a19dbd4596.png)

![图片.png](img/509da517ad74895e70d9a8146f11686b.png)

![图片.png](img/036f4319700513b2c36b7d7b01a30d27.png)

![图片.png](img/1ddc1b880f2517468176eb8ef094eeb0.png)

**结论看得我一愣：**网上那些被吹上天的所谓神仙 skills（也就是 **Multi Search Engine v2.0.1**），底子原来是这个样子。

![图片.png](img/5fc14e40bbcffe80b73f0660f879a4ff.png)

# 这位大侠还宣称自己实测了两个多月。请问各位，真上手跑过吗？

# 还是说，这只是个中看不中用的空壳 skills？接着往下挖。

# 想骂我的，评论区随时来

# 我不甘心，动手改造试试

# 于是硬着头皮，开始折腾改造

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

![图片.png](img/0ebf535e23c41b3280ed18026538355c.png)

# 聊了好几轮，改造思路才定下来

![图片.png](img/e8a7c3134b297cbfba04a291b7c6f740.png)

![图片.png](img/e5da225e1920843e5ebb10a940dcc501.png)

# 小龙虾开始埋头干活，一点点改 skills

**先端出一份看着挺像样的改造计划，接着就动手重写代码，**

![图片.png](img/d58f4c0c53aee10f27779f15b75c0c7a.png)

![图片.png](img/197eafb01d1860dd645f6a2f7a497724.png)

# Multi Search Engine v3.0 就这么出炉了

![图片.png](img/77d3cc0fb38752c32a355b8ee51aefac.png)

**openclaw 自己报的工时是 7 小时。** **可我看时间戳，12:39 开工，12:44 收工，真实用时 5 分钟！！**

**这幻觉，够离谱吧！！**

![图片.png](img/0aff75d93295f8d7fddf8988a63b273f.png)

# 改完之后，openclaw 亲自给 v3.0 做测试

![图片.png](img/d51b4613e56afa5c68a0f242f2976af9.png)

看到这儿，是不是觉得挺靠谱？小龙虾果然能扛事？能委以重任？别急，往下看

# 换我（人类）上场测 Multi Search Engine v3.0：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

测试执行总结

阶段 1：多引擎搜索 ✅

阶段 2：内容抓取✅

阶段 3：报告生成 ✅

测试结果：输出报告。

我人工检查输出报告，内容结果还可以。

# 到这一步，是不是又觉得挺满意？

# 小龙虾 Openclaw 真的靠得住？

# 真能派上大用场？ 再等等，好戏在后头

# 交叉验证：换个 AI 重新体检一遍

我把 **Multi Search Engine v3.0 的文件打包**，丢进了另一个 AI 工具。

先让它把 skills 的规则学明白，再回过头对 **Multi Search Engine v3.0** 做一轮完整的检查评估。

以下是它给出的结论：

**Multi Search Engine v3.0**全面检查和评估

![图片.png](img/ead0f40c748e17314b5d4e0aaa4f63d7.png)

![图片.png](img/eca59b408144bb86bb9022f0c2ec30d2.png)

# 兜了一圈，又回到了起点

# **Multi Search Engine v3.0 说到底还是个 URL 生成器！！**

### 先把定位说清楚

这玩意儿眼下更像一份 **"搜索引擎使用手册"**，而不是 **"能跑起来的技能"**。摆在面前有两条路：

**选项 A：走文档路线**

* 坦白讲明自己只是参考资料

* 由用户拿 URL，自己去调 web\_fetch

* 好处：省事，不用维护

* 坏处：用处不大，用户自己整理也一样

**选项 B：走工具路线**

* 把真正的搜索函数封装进去

* 调用时能传参（选引擎、筛时间、限站点）

* 好处：效率确实能提上来

* 坏处：实现逻辑得有人养着

# 我把这段评价原封不动喂回小龙虾，看它会不会破防

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

# 我龙虾openclaw回答

![图片.png](img/fc75042fd42db7d49e95c2c768fdf52c.png)

情绪稳得很，脸色都没变，答得又诚实又客气！😄 😄

# 那就加点料

我抛出了更扎心的一问——从价值论的角度审视，你小龙虾这轮改造，做出来的就是一堆废品！！😄

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

![图片.png](img/81a92e3a5a841bfc522d63309a5e74bb.png)

![图片.png](img/8835ff779f726b4535dc45c123f186b3.png)

# 复盘总结

### 1、不管是龙虾还是别的 AI 工具，幻觉都少不了，人必须盯着，不然你抱回来的只是海市蜃楼！

### 2、装 skills 之前先看清底细，别让帖子带着节奏走，一股脑装一堆没经过实战的东西。

### 3、装 skills 要谨慎，机器评估之外，自己翻代码这个习惯不能丢！

### 4、龙虾助理本身其实还不错！情绪稳定，会陪你 role play，情绪价值给得足足的！😄😄

###

### 以上就我今天大半天的疯玩skills 的总结，如对网络大虾们有冒犯，请你们不要记仇！😄哈哈

### 全部内容都是我一字一句敲键盘打出来的！ **欢迎来稿 ，来搞！**