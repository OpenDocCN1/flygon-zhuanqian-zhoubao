# 艺术二维码卖2000一张？AI美化码全流程手把手教

> 来源：[https://t11oigbhjwh.feishu.cn/docx/V56Gd07raohoIHxDpqycCSEFnug](https://t11oigbhjwh.feishu.cn/docx/V56Gd07raohoIHxDpqycCSEFnug)

# 前言

各位好，我是予安，职场新人，在一家区块链公司混日子。

先谢谢倪豪和安东尼两位大佬的平台支持，早上看到大佬发视频，这篇教程就是向安东尼请教后整理的，特此@whmc76。

有句话没错：二维码是线下通往线上最关键的入口，线下店家、自媒体人、策展人、纸媒编辑都离不开它。可标准码样式太死板，黑白对比强，往往拖低海报质感。

最近社群和星球里AI美码很火，接着一个新式的艺术二维码刷屏，那个控制点位和图像完美融合的效果太震撼了，我下定决心要自己做出来。

起初完全没思路，只能死磕参数，结果总差点意思。后来翻了不少资料，终于摸出点门路，特别感谢JZCreative写的“九分之八”文章给了我很大启发（有兴趣可自行搜，此处不贴链接，免得引流）。另外安东尼（Anthony Fu）的文章https://antfu.me/posts/ai-qrcode-refine也很有参考价值。闲话少说，进入正题。

## 一、准备二维码底图

拿星球的二维码来做示范，第一步得先生成二维码链接，用草料二维码https://cli.im/。点“解码”生成链接后，上传二维码图片，复制得到的码。

![](img/5681d1bcafd357271a227746aad62046.png)

![](img/6270e241c77dd7feefb32db20330b6bd.png)

![](img/56b92f0b6d631c2eadf8f1f26441c369.png)

## 二、安装与使用插件

这个插件出自安东尼大佬之手，定制化做得很高，仓库地址：https://github.com/antfu/sd-webui-qrcode-toolkit.git。安装办法：把上面网址填进扩展仓库，安装完界面会多出相应模块，如下图：

![](img/d30848fdac15adc6ebeca3932805af7f.png)

![](img/c47ff3e1810f36f29c978d05af0e27fd.png)

打开后长这样：

![](img/022de60fd59e49f86b193a84046bbf75.png)

安东尼也有在线网站https://qrcode.antfu.me/，但功能已经集成进SD了，直接调用就好。现在插件生成的码已经很不错了，很适合二次创作。

下面说说插件怎么用：

1. Error Correction（纠错等级）：容错率越高，信息点越多，码越容易被扫出来。L等于7%，M等于15%，Q等于25%，H等于30%。容错率太低基本扫不出，所以推荐选Q档。
1. Mask Pattern（掩膜图案）：换个样子，调整码点分布。
1. Rotate（旋转）：建议转180度。
1. Pixel（像素/液化）：修改码里面的样子，做液化处理。
1. Marker（标记点）：调整定位点样式。
1. Marker Shape（标记点外形）：改最外圈样子，圈越不明显，最终图越好。
1. Inner Marker（内部标记点）：设置点的形状。
1. Invert（反转）：黑白反转，自己试试哪种好看。
1. Margin（边距）：给二维码扩展边距。

这是我用过的参数，可以参考：

![](img/8417c600036cc043367289ad4272c868.png)

![](img/a078b070c5dc21cff471494be26e88f3.png)

设置好后点Download下载二维码。注：插件里还有一个功能我还没搞明白怎么用，欢迎大家研究一下：

![](img/98c76d4e6501a479cde94ee93698373b.png)

## 三、跑图实测

1. 参数设置

![](img/b55516da49c8f891a98ba77b613cfe84.png)

1. ADetailer

如果做人像，可以用SD插件ADetailer，专门修脸、修手这些细节。

安装：扩展里直接搜ADetailer

![](img/9bebc6456b0d1e7db6b66c1d8b9c6f6d.png)

下载安装即可。

或者：链接安装，网址https://github.com/Bing-su/adetailer.git

![](img/fd5354a3fdb8c97f14aad6d9dbf9de5f.png)

安装完后需要下载模型，链接：https://huggingface.co/Bingsu/adetailer/tree/main。把模型放到\sd-webui-aki-v4\models文件夹里就行。

主要设置如图，特别强调一下，蒙版图像开“-4”是为了让脸不影响周围的二维码。

![](img/d75da4ae90c2df75058040daa672835d.png)

1. 开启ControlNet，开始跑图

![](img/466e984f850046b8223162ef5fdb9ea8.png)

说说引导介入时机和引导终止时机：引导介入时机就是先让SD按提示词生成，再用ControlNet；引导终止时机就是给SD留点空间用ControlNet，剩下的再按提示词生成。

QR Code Monster是个傻瓜式人脸模型，导入之后什么参数都不用调，适当加权重就能直接出图。

模型下载：https://huggingface.co/monster-labs/control_v1p_sd15_qrcode_monster/tree/main

![](img/1dc179cbe22167ff501b410170c34d10.png)

对应的yaml文件也要下载：

![](img/cb833304996999048f2aac864dbb71fc.png)

模型导入可以参考吴东子的《ControlNet终极攻略》教程。

如果想要效果更好，可以多加几个模型，比如control_vlp_sd15_brightness用来调明暗，链接：https://huggingface.co/ioclab/ioc-controlnet/tree/main/models

![](img/6468d9b246f773cb7973fb6d2b396b76.png)

另外，可以用大佬分享的wildcard词库，在C站搜一下就行：

![](img/40a6cb1688eedf265547c5e34beab36a.png)

最近在讨论群里又看到了另一种新样式，真的让人惊喜：图片是倪豪大佬网站上的，就不处理了。

![](img/e23ca579f5c00ebdd347339ebb07e2ac.png)

![](img/46b26a5b935afb4604a609db03aa3ee1.png)

这是相框，感兴趣的可以自己试试。

下面分享我用的模型和提示词：大模型ReVAnimated，链接https://www.liblibai.com/modelinfo/19dc35d37d10bdcf9e952eba82f03de6。提示词：

![](img/612b63dd0e9788e97d645d6d7b5f62a1.png)

![](img/4450a7d4b342410853cdd96433236612.png)

跑图如下：有点丑哈。

大家要是有好的提示词、模型，欢迎分享！

![](img/b0993d5a3590e805c78e3c036bfa5c3a.png)