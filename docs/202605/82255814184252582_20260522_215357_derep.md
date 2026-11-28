# Hermes 把 DeepSeek 接入🛰️：私人助理搭建指南





大家好，我是XXX。这是我关于 AI 实操的第二篇内容。

这里不堆行业概念，也不讲复杂术语，目标只有一个：让新手也能照着做完。阅读时如果有不清楚的地方，欢迎留言，我会继续调整表达方式。

上一期我们完成了 Hermes agent 的安装。这次继续往下走，聊聊怎么把 DeepSeek 接入🛰️，让它变成随叫随到的私人助手。

## 一、先拿到 DeepSeek 的 API Key

第一步，进入 DeepSeek 官网，找到 API 开放平台。

![](img/f4b23da7438149df3ab7bc53e460a990.png)

第二步，点击充值。充 10 块钱，通常就能用挺久。整体来看，DeepSeek 的性价比还是很有吸引力的。

![](img/492809b648856be92799fbb4d0c1211d.png)

第三步，在左侧导航中找到 API keys，然后新建一个。

![](img/381172f60beea084593fbbc49b0b06b3.png)

第四步，弹窗出现后，给它起个名字。这个名字只是备注，用来标记这个 key 准备用在什么地方。

![](img/22a0569221c1b831e3dd5a506a4d4f63.png)

第五步，复制那串以 sk- 开头的密钥。

简单说，这串字符就是你调用模型的凭证。它可以类比为密码，所以千万别随意发给别人，否则账户里的余额可能会被人拿去消耗。

下面这张图就是错误示范，别学。

![](img/7104ad846572f1fa23a12fa74501d172.png)

最后，把这串密钥保存到稳妥的位置，方便之后取用。

我先把自己的示例放在这里：sk-ee8501b3c1c34ab19c3672698a5efede

## 二、把🛰️和 Hermes 连起来

现在回到 WSL 中的 Ubuntu 系统，开始下一步配置。

还记得上一期的内容吗？如果忘了，建议先回去复习一下。

第一步，搜索 git，找到 Git Bash，然后以管理员身份运行。

![](img/a098696ed76a7a93c2d1ede36070af77.png)

第二步，在命令行里输入下面这条命令并回车。之后看到熟悉的 $，就说明已经成功进入 Ubuntu。

wsl -d ubuntu

![](img/89346daf7b3b397d430e356dae3b8c8b.png)

第三步，正式开始配置🛰️和 DeepSeek。

输入这条新命令：

hermes gateway setup

它的作用可以理解为中转站，负责把 AI 消息按照目标地址投递到🛰️。

回车后，你会看到一个选择界面。用上下箭头切换到🛰️，再按空格或回车确认。

![](img/1d5e31a725f3f489e6cc4b4fcff89053.png)


输入 y，然后回车。这里的 y 就是确认的意思。

![](img/07ca51cc9b5e53ba331ad87e443894d5.png)

第五步，如果缺少依赖，它会给出一个链接。


![](img/bd0d1c086f4b2537ea87c68c9206db1b.png)


【假装有个图片】

第七步，回到电脑端，按提示依次选择配置。

如果你好奇这些选项的含义，可以自己翻译看看，这里就不展开讲了。

![](img/d98e59a6e64fb42812b84daf6d902f0c.png)

![](img/69c4dbf0dadc272f3115773715a1dcb7.png)

![](img/33c593f6f421978dede70168f4f27ed7.png)

![](img/142649652e50fafee5b0b9a9c10dd47a.png)

![](img/c585b2ab9bee837ad2ac2cb6297588ae.png)

![](img/27a9f9fb34b831fc5825906f2e16197c.png)

![](img/2d31145c10d441558a7677dae703d0b9.png)

到这一步，配置基本完成。

第八步，回到🛰️，你会发现多了一个 openclaw 聊天窗口。

随便给它发一条消息，它会返回一个配对码。

![](img/80f4dfd8e58a339148382b2d1f1f4c8b.png)

第九步，把它给出的完整命令复制下来，粘贴到命令行并回车。这样，🛰️端就对接完成了。

![](img/8360ef4ca6c25146905628bc2991db1c.png)

## 三、把 DeepSeek 正式接入

第一步，为了避免后续报错，我们直接把 DeepSeek 写入配置。

这个做法和外面一些教程不同，但更稳定，也不容易出现奇怪的问题。

把命令中的 sk-xxxx 替换成你刚刚申请到的 API key。

hermes config set DEEPSEEK_API_KEY sk-xxxxxxxxxxxxxxxxxxxxxxxx

以我为例：

hermes config set DEEPSEEK_API_KEY sk-ee8501b3c1c34ab19c3672698a5efede

![](img/3ac829625cbaed9ce6b595c7b2fc5a2c.png)

这样就算配置好了。

第二步，输入：

hermes model

然后选择 DeepSeek 模型。

![](img/f63391a55dda6fe8f4bd30047725c7ed.png)

直接回车即可。

![](img/55d9f4b24d96e5dcd86658ef570ff948.png)

![](img/382d6af88f6ffa4e905bc7bd5393b329.png)

第三步，选择 flash 模型，或者 pro 模型。

![](img/f13ed23c8c0a632c30c9f4511f778866.png)

到这里，所有设置都完成了。现在可以回到🛰️，试着聊两句。

![](img/3cdd912b1a37169868152935baf7911d.png)

## Hermes 医生：遇到疑难杂症可以试试

再补充一个官方提供的命令，专门用来排查问题。

如果你遇到了教程之外的情况，可以试试：

hermes doctor

## 总结

今天的教程就到这里。

希望每个人都能顺利搭好自己的🛰️私人 AI 助理。下一期，我们会继续聊 AI 助理的进阶玩法。

如果这篇内容对你有帮助，不妨点个赞。