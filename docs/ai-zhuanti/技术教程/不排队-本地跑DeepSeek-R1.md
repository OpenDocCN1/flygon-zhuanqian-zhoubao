# 不排队！本地跑DeepSeek R1





> 原文地址：https://wx.zsxq.com/dweb2/index/topic_detail/2858154551228141

大家好，我是喜欢折腾AI的XXX（和老崔其实是同一人）。今天继续聊DeepSeek。

之前我做过一次DeepSeek体验测评，文章叫《[DeepSeek效果大揭秘，看看国产AI哪家强！](https://mp.weixin.qq.com/s?__biz=MzkyMDY4MTM0MQ==&mid=2247484623&idx=1&sn=7bbaef407a0b31b6bd45fa5c2d1c63df&scene=21#wechat_redirect)》，感兴趣可以回看。

这段时间，DeepSeek的热度一路走高，无论海外还是国内，大家都在关注这个刚亮相不久的大模型。人一多，官方服务就开始排队、卡顿，想拿到满意答案常常要等很久。

![](img/ca13ecf9a71da28622899d462e92cff7.png)

好在它本身开源，完全可以搬到自己的电脑上运行。今天老崔就带大家实操一次，把DeepSeek部署到本地。

第一步，先准备DeepSeek R1的运行环境，下载页面在这里：https://lmstudio.ai/

![](img/a1542001cc6f0fb3b3a722b3d373148a.png)

按照自己电脑的硬件情况，挑选合适的版本下载即可。

安装并不复杂，只是个别环境需要放到“C:\Users\你的用户名\”目录中（这点不用慌，本地包里已经准备好了）。

安装完成后，你会看到类似下面的界面：

![](img/fb0e4989d97875d404da411a0beb9579.png)

后面要做的，就是挑一个合适的R1模型来跑。

![](img/baa8ac0d3000c11666afd60547333957.png)

模型选定后，可以结合自己的机器配置做相应设置，参考下图即可。

![](img/b14e5033a2e9fc439864e9a669045248.png)

我手上这台是4090笔记本（性能大概相当于4050台式机），显存16G，内存64G。这里补充一句：如果显卡资源不足，也可以让内存作为物理显存参与计算。

即便如此，本地体验还是不如云端顺滑，但拿来玩玩完全没问题。

模型加载好之后，点击这里，就能像网页版那样和DeepSeek聊天了。

![](img/becf141e1704ae3f9e0a56fb4a6bd3e8.png)

接着输入问题，对它进行一轮测试，结果如下：

![](img/915fd9b266eee52936f964b835f18d07.png)

是不是挺有趣？别小看32B版本，它的表现已经明显超过过去不少开源方案。

顺便把一键安装包也放这儿。若你的电脑配置更强，可以挑战更大参数的模型，毕竟参数越大，生成效果通常越稳。

1.  链接: [https://pan.baidu.com/s/1Ve5epG4rcu2NBjvjkHcQjQ?pwd=4x98](https://pan.baidu.com/s/1Ve5epG4rcu2NBjvjkHcQjQ?pwd=4x98) 提取码: 4x98

最后，祝大家蛇年顺遂，财源不断！