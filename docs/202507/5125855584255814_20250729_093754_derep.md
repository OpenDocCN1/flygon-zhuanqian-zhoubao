# 智谱GLM-4.5实测：两句话，真3D俄罗斯方块





国产大模型最近一个接一个地放狠招。前几天我刚把 Kimi 的 K2 上手玩了一圈，那种流畅感，差点让我觉得 Claude 可以提前退休。

今天换主角——智谱 GLM-4.5 正式亮相。看到他们放出来的评测图，我的好奇心一下就上来了：

![](img/bcc15ab2b1c881cccfecab008b5ebdfc.png)

我最在意的自然是写代码这件事。图上显示，GLM-4.5 略微落后 Claude Sonnet 4，但压过 Kimi K2 一头。

带着怀疑，我先翻了它的两个演示：

\- 做一个打地鼠小游戏

![](img/3b897d39b468774461a39b0b527835bb.png)

\- 做一个日蚀特效

![](img/ea04ec99deac9ca5516c1a24bfff2eca.png)

坦白说，这两个 demo 看完，我并没有被惊艳到。

真有这么能打？是有真本事，还是稍微吹了一点？

疑问没解开，那就自己动手。

## 两句话，让它交出一个真·3D俄罗斯方块

一时没想出合适的题目，我就随手扔了个 3D 版俄罗斯方块给它。

我的原话大概是：

![](img/1a73e5f5549f14aac44afb092ad2af55.png)

写得极简，因为我压根不知道怎么把 3D 俄罗斯方块讲清楚。

指令发出去，它立刻开工：先把任务拆好，然后吭哧吭哧地写。

![](img/4441b31ee7c55ad9a0270fe9477a87b2.png)

几分钟后，成果出来了：

![](img/ee45e82ca45ca50e7c005dc2ff9463a4.png)

呃……

跟我脑子里想的，差得有点远。

虽然说不清 3D 俄罗斯方块该长什么样，但肯定不是拿个假 2D 背景冒充立体。

于是我补了一句。

![](img/e3f37026d4c7dbbf6e7d297b0d2370eb.png)

让我服气的是：我自己都表达不清的东西，GLM-4.5 听完我那点粗糙的描述，居然 get 到了我的意图。

最后给我的成品是这样：

![](img/3586301927a042cc9f97005e3e76eb15.png)

这个是真的 3D，差不多到我预期的八成，界面再打磨一下，直接上线都够了。

顺带说一句，GLM-4.5 已经把 Claude Code 完美吃下，上面这些案例全是在 Claude Code 里跑出来的。

## 接上 Claude Code，效率直接翻倍

接入过程不复杂：

第一步，从官网装 claude code，命令是：

npm uninstall -g @anthropic-ai/claude-code

第二步，GLM-4.5 的 app key 在这里申请：

https://open.bigmodel.cn/usercenter/proj-mgmt/apikeys

第三步，配置 api key：

export ANTHROPIC\_BASE\_URL=https://open.bigmodel.cn/api/anthropic

export ANTHROPIC\_AUTH\_TOKEN={YOUR\_API\_KEY}

启动之后，选择信任，让它能读取文件夹里的内容：

![](img/915871adea021f6be1d7a5474fc21aca.png)

走完这一步，GLM-4.5 就能在 Claude Code 里干活了。

我目前只试了一个小案例，还没拿它完整跑过一个项目。不过就这一轮折腾，问题也露出来了——慢，跟 Kimi K2 一个毛病，真慢。

估计是国产模型共同的坎：算力还不太够。

当然，后面我会继续拿 GLM-4.5 做更多实操。真要是能扛住我的开发需求，那可就太划算了。

毕竟 Claude 现在既贵又卡，能有个便宜又好使的国产替身，那才叫舒服。