# 21天赛博朋克：Rotbit镜像搭建AI出图环境

吴东子大佬昨晚的直播干货满满！他拆解了抖音短视频的数据异常点，还剖析了如何变现，逻辑严密、证据充分，听得我热血沸腾。最让我心动的是，用这个方法做出来的作品超级炫酷，于是我立刻决定动手实操一番——当然，我不是冲着赚钱去的，单纯是觉得好玩。

下面放上我昨天初步尝试的效果，跟各位大佬比起来可能还不够完美，但我想跟大家一起分享一下。

![](img/e99d746cc8e92ef1e59d70323f4f269e.png)

接下来进入正文，本节重点是教大家怎么用AutoDL的rotbit镜像，搭建赛博朋克风格的AI绘图环境。
在动手之前，建议先阅读这篇[https://t.zsxq.com/0fgBvV1AL](https://t.zsxq.com/0fgBvV1AL)，里面有基础说明。

## 一、常见部署方式对比

1、本地安装
通俗点说，就是在个人电脑上部署Stable Diffusion。对显存有一定门槛，建议6G显存起步。如果你的显卡是RTX 3060或更高级别，大概率可以正常运行。下面这张显卡性能排行榜供大家参考。
![](img/4eab633cd4a33c8ce5fde007ce2f69e9.png)

2、阿里云安装
不少朋友也在用阿里云搭建，号称可以零成本薅羊毛，但我个人没深入研究过。星球内已经有相关教程，这里就不展开细说了。

3、AutoDL方式安装
我目前一直用的就是这种方法，费用大约是1.24元每小时，用完可以随时关闭，很灵活。镜像是我自己维护的，遇到问题也更好排查。本次赛博朋克出图环境的搭建，就以这种方式为例进行讲解。

无论选用哪种部署方式，最终出图质量差异并不大，关键还是取决于模型本身和你输入的提示词。

## 二、环境部署步骤

如果你还不清楚如何使用AutoDL的rotbit镜像，可以参考[https://t.zsxq.com/0fgBvV1AL](https://t.zsxq.com/0fgBvV1AL)，里面讲得很详细，看完还有疑问欢迎找我。

部署完成后，就要开始安装模型了。使用AutoDL的rotbit镜像，主要需要下面这几类模型。

### 2.1、大模型

东子哥在百度云盘里分享了四个模型，但并不是全部都必须安装，大家按需选择即可。我自己目前只用了两个，分别是「全网首发_comix_v3.1_科幻plus_3.1.safetensors」和「revAnimated_v122.safetensors」。
![](img/c5c5e115e1a010fc2d6b3ecb7fd0ff4e.png)

下载链接：https://pan.baidu.com/s/1baNTCe9wGEN0sHYPvRabmA?pwd=wdz6
提取码：wdz6

大模型下载好之后该怎么安装？可以参考[https://t.zsxq.com/0fgBvV1AL](https://t.zsxq.com/0fgBvV1AL)，教程非常详细，有不明白的地方随时找我。

### 2.2、ControlNet模型

使用AutoDL的rotbit镜像时，ControlNet模型无需手动下载。因为这个模型有22G之大，从百度云下载又慢又受限速，而镜像内部已经预置好了。如果缺失，直接联系我，我来协助解决。

### 2.3、VAE模型

VAE模型必须自行下载，没有它出图质量会明显下降。首先从百度云盘获取模型文件，链接如下：

下载地址：https://pan.baidu.com/s/1baNTCe9wGEN0sHYPvRabmA?pwd=wdz6
提取码：wdz6
![](img/2708d7eb82af7f4259f948b6631ae6dd.png)

模型下载到本地之后，需要上传至阿里云盘。这里有个重要提醒：请务必使用阿里云的官方客户端进行上传，因为它支持秒传功能，整个过程可能只需几秒钟。
![](img/ce0e86006192505879f28a0a9a3a2ef9.png)

模型上传到阿里云盘之后，就可以把VAE模型拉取到AutoDL实例中了。但在操作之前，必须先把阿里云盘和AutoDL关联起来，具体关联流程请参考[https://t.zsxq.com/0fgBvV1AL](https://t.zsxq.com/0fgBvV1AL)。关联完成后，按以下步骤即可下载模型。
![](img/fbcd6c87f2bf6238ad55eedff4cbf765.png)

需要注意，必须等模型下载完成，才能继续下一步操作。下载进度可以参考下方截图所示的位置。
![](img/189bea4a07be36eabc2660c526d5e5c8.png)

完成上述步骤后，VAE模型就已经下载到实例里了。但这还没结束，还有一个关键操作需要完成，具体请看下面的截图。
![](img/1a6c03f3672f7490ee186d4b5254fda1.png)

挑选好需要的VAE模型后，执行剪切（cut）操作，然后进入VAE模型所在的目录，这一步非常关键。
![](img/d6381eeb655016cdc167cb24696ef6ea.png)

完成以上操作后，VAE模型就安装到实例中了。回到Stable Diffusion页面刷新一下，就能看到新增的VAE模型选项。
![](img/7d771340076f6afd0c52c57af59a1910.png)

## 三、常见问题解答

1、模型存储路径的区别

有朋友问过，为什么有些教程把模型放在「stable-diffusion-webui/models」目录，而AutoDL的rotbit实例却需要放到「autodl_tmp/models」下面？两者有什么区别？

默认情况下，Stable Diffusion的模型都存放在「stable-diffusion-webui/models」文件夹里，如下图所示，![](img/1fee5c713f89d79c00113dc52f9ca9e1.png)

举例来说，ControlNet模型位于「stable-diffusion-webui/models/controlnet」，大模型位于「stable-diffusion-webui/models/Stable-diffusion」，其余模型依此类推。

Rotbit镜像默认也采用上述路径。但问题在于，如果把所有模型都放在那个位置，磁盘空间会不够用（总共只有50G，且不支持扩容）。因此，Rotbit镜像修改了模型的默认存储路径，将其改为autodl_tmp目录。

下面是Rotbit镜像中各类模型的正确放置位置：

大模型：直接放入autodl_tmp目录即可
ControlNet模型：放入autodl-tmp/models/controlnet
VAE模型：放入autodl-tmp/models/vae
LoRA模型：放入autodl-tmp/models/lora

其他模型类型参照此规则。

2、autodl-tmp目录为空的原因

如果发现autodl-tmp文件夹里没有任何模型文件怎么办？
![](img/dbdf4cffacc9c4c97a5f3b52f4b76f4f.png)

这是因为模型是在实例第一次启动时才会自动下载，刚开始目录是空的，启动后系统会自动创建文件夹并开始下载模型。

本节内容就分享到这里，如果有任何问题，欢迎随时私聊我交流。