# 三、零基础快速搭建 Stable Diffusion 绘图环境 (1)

想入门 AI 绘画，但手头没有显卡？Stable Diffusion 是目前最火的开源 AI 绘图工具之一。拿它和 Midjourney 比，最大的优势就是完全免费，而且代码全部开放。

今天这期内容，就是要手把手带你搭建一套专属的 AI 作画环境，让你立刻开启创作之旅。

从零开始安装 Stable Diffusion 其实挺麻烦的，不过我整理了最简单的上手路径，大概 10 分钟就能跑起来。

如果你想了解其他搭建路径，这里还有一个参考链接：[https://t.zsxq.com/0fgBvV1AL](https://t.zsxq.com/0fgBvV1AL)

**零成本白嫖！利用 Kaggle 运行 Stable Diffusion**

先简单聊聊 Kaggle：这是一个创办于 2010 年、专注数据挖掘与预测竞赛的平台。它会赠送每位用户 20 小时的 GPU 使用时长。本期教程的核心，就是教你如何免费调用 Kaggle 的算力，搭建个人 AI 绘画平台。

不过这种方法有个前提，需要特殊的网络环境（大家都明白是什么意思）。先上效果图看看：

![](img/e49de2ec2b9df8d690f95df8710dc99c.png)

第一步，注册 Kaggle 账号。访问这个链接：

[https://www.kaggle.com/code/xinsiac/zh-stable-diffusion-webui-kaggle](https://www.kaggle.com/code/xinsiac/zh-stable-diffusion-webui-kaggle)

打开页面后，如果你还没有账号，直接点注册。

![](img/ab85012534ec87d902073890e07023a0.png)

注册完成后，你会看到如下界面。

![](img/4f293243b1b708913564590b22da0995.png)

接着选择用 Google 账号或邮箱注册。⚠️ 重要提醒：注册必须开启特殊网络，否则很容易报错，大概率就是网络没配好。

走完全部流程后，再次进入页面，点击“Edit My Copy”。

![](img/e610c57b38c85628d779392c479db614.png)

点进去之后，界面会变成这样。

![](img/6a989942aa58cbb706d28dbb517cec93.png)

接下来是手机号验证环节。

![](img/b5202936c5300f52c1484fc0ff653400.png)

点击“Get phone verified”后，会弹出验证页面。按提示完成手机号验证即可。

![](img/80019f93bc8b3ba03af1ffd4ff56526d.png)

验证成功后，会弹出成功提示框。

![](img/94d0e73ae70e12218b59702845074cc3.png)

把这个提示框关掉，回到刚才的设置页面，你会发现多出一个新选项，如下图：

![](img/d007259c09615515d520cfd041257c4e.png)

接下来按顺序选择显卡：

1、打开 "Internet off"

2、选择 ACCELERATOR

3、在显卡选项里选 GPT T4 X2

![](img/adf0cd517b23cdcc96b054679d2f53b3.png)

显卡选好后，按步骤运行脚本。

![](img/e0937e78ce328e02681c0b1cf7909b12.png)

脚本执行完毕，画面如下所示。

![](img/fd0675d7a61fdeb46c7426546915bf4a.png)

点击图中红框标出的链接，就能进入安装好的 Stable Diffusion 绘图页面了。

![](img/358a11a956440e2dc9391b395b68f6d6.png)

最后实测一下效果。给个简单的“咒语”，记得勾选“面部修复”和“高清修复”：

1girl, magic, best quality, ultra-detailed, masterpiece, finely detail, highres, 8k wallpaper

![](img/88673bb1c4f6cd7be531812ba9c93b0b.png)

可以看到，Stable Diffusion 已经生成了一张可爱的小女孩图片。

⚠️ 最后提醒：免费体验时长是每周 30 小时，一直开着会一直扣时长，用完记得关掉，别浪费了配额！

![](img/ed6b59409857d79ef30cdcbf795ef90a.png)

总的来说，Kaggle 可以免费提供算力，但因为注册涉及特殊网络要求，对新手来说还是有一定门槛的。

下期内容我将讲解 Stable Diffusion 提示词的基础用法，下节地址：[https://t.zsxq.com/0eUb5pMhR](https://t.zsxq.com/0eUb5pMhR)