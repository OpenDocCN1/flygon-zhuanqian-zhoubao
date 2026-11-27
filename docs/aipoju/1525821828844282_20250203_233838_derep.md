# DeepSeek-r1云端低成本私有部署指南

最近网上到处都是本地部署DeepSeek的教程，但很少提醒大家：如果本地显存不足，往往只能跑1.5B或7B这样的小模型。这类模型的回答质量通常很一般，难以让人满意。要想让模型给出更高质量的答案，就得上更大参数的模型，比如70B或671B。可问题在于，70B模型需要高达140GB的显存，普通电脑根本无法承受。

![](img/3a5b7eec58a982ba8bd5de718cfe39ba.png)

需要说明的是，上面的表格内容来自网络摘录，并非本人亲测，数据准确性仅供参考。

个人电脑很难达到这种显存要求，不如考虑低成本的云主机方案。如果只是为了测试或短期体验，腾讯云的GPU算力优惠活动非常合适，7天仅需39元：https://cloud.tencent.com/act/pro/Featured#HAI

![](img/434372168745e3a72e8637a325dc44a7.png)

选购应用镜像时，直接选择"Ollama"，因为接下来要用它来部署DeepSeek模型。

![](img/b4b4555bee28625b2516845cc4105e35.png)

完成支付后，进入控制台，就能看到刚购买的算力实例。

![](img/3ec2362016f7df6514f639ad8995c41e.png)

初始状态下没有设置密码，想要登录服务器，需要先重置root密码：

![](img/9fece931966ab3d44f8ffb78a422ca73.png)

接着通过远程连接登录到这台服务器。

![](img/03b33ea7980fb390737f63bac309ab6d.png)

系统默认已经安装了Ollama，可以执行命令查看已有模型：

# ollama list

默认环境里已经预置了llama3模型：

(base) root@VM-0-13-ubuntu:~\# ollama list

NAME ID SIZE MODIFIED 

llama3:latest 365c0bd3c000 4.7 GB 3 weeks ago

接下来拉取DeepSeek-r1的8B版本：

# ollama run deepseek-r1:8b

该模型体积约为4.9GB，详细信息可以在Ollama官网查询：https://ollama.com/library/deepseek-r1

![](img/71ce07aa290db5123fb66c32bd55146c.png)

回到终端执行：

# ollama run deepseek-r1:8b

这样就能下载并运行DeepSeek-r1 8B版本了。由于下载速度不算快，需要等待一段时间才能完成下载并启动。

![](img/b456e61b9683963d482f4be856ed8c32.png)

纯命令行跟模型对话体验不太好，可以安装ChatbotUI来改善。其实腾讯云控制台的算力连接里已经内置了ChatbotUI，只需在控制台选择ChatbotUI即可。

![](img/99623c546fcdbc1b90d74d7c06882c78.png)

在模型列表中选择目标模型，之后下载的其他模型也会都显示在这里：![](img/60f362f980da0e8ff667d587946801c9.png)

选定模型后，就能开始和它交互了：

![](img/ecbf3fe6009a1769d752d921dff273f0.png)

不妨拿“老妈和老婆掉进河里，先救谁？”这个经典问题来测试一下模型的表现！

![](img/b969f1a3ea90a86008395d7f0c0258de.png)

![](img/5f66370a0e9ab62eed98ae9c99284b3a.png)