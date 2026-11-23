# AI绘画新赛道，一张美化二维码竟开出了2000一张的天价，看了这篇文章，你也可以实现，我将毫无保留分享群友！

> 来源：[https://t11oigbhjwh.feishu.cn/docx/V56Gd07raohoIHxDpqycCSEFnug](https://t11oigbhjwh.feishu.cn/docx/V56Gd07raohoIHxDpqycCSEFnug)

# 前言

大家好，我是予安，刚毕业的995打工人一枚，目前在一家做区块链的公司苟住。

在此感谢倪豪大佬和安东尼大佬提供的平台，早上起来看到大佬更新了视频，这个教程就是询问此大佬而制作出来的，这里引入一下吧@whmc76

有人说，二维码是 线下向线上转化最重要的入口，无论是对于线下商家、自媒体运营者策展人还是纸媒编辑，二维码都是非常重要的一环。而标准二维码形式单一、对比浓重，常常在一张海报中拉低审美。

最近在星球里及航海群里，看到AI美化二维码的热度都非常的高，紧接着被群里一个新的艺术二维码刷屏，实话说这个控制点位等完美融入的图像，可以说非常惊艳，很想去复制，于是下定决心一定要给他肝出来。

在初期可以说是毫无头绪，就一个劲的调参数，但奈何无论怎么调效果都是不理想，接着开始翻阅各种**资料，终于皇天**不负有心人，让我找到了一点门路，再此感谢一下JZCreative的九分之八文章，感兴趣的可以去看一下这篇文章哈，链接就不放了，避免引流。通过这篇文章给了我一些很棒的启发。还有安东尼（Anthony Fu）大佬的文章https://antfu.me/posts/ai-qrcode-refine，好了废话不多说，正片开始！

## 一、准备一个比较好的二维码底图

这里拿星球的二维码来操作，首先需要先生成二维码链接，这里用草料二维码来实现

链接https://cli.im/

这里点击解码，来生成二维码链接，接着上传二维码图片，复制二维码

![](img/5681d1bcafd357271a227746aad62046.png)

![](img/6270e241c77dd7feefb32db20330b6bd.png)

![](img/56b92f0b6d631c2eadf8f1f26441c369.png)

## 二、底图生好了之后，这里需要用到插件

插件是安东尼大佬提供的，做了一个定制化非常高的一个二维码生成插件

插件地址：https://github.com/antfu/sd-webui-qrcode-toolkit.git

安装教程：将上面的插件地址放入扩展仓库地址安装就好了，安装成功之后页面会多出一个这个如下图：

![](img/d30848fdac15adc6ebeca3932805af7f.png)

![](img/c47ff3e1810f36f29c978d05af0e27fd.png)

打开之后是这样的：

![](img/022de60fd59e49f86b193a84046bbf75.png)

这个也有在线地址https://qrcode.antfu.me/这是他自己的网站，不过安东尼大佬已经把这个整合到了sd，直接用就好，这个插件现在做的码已经非常强，特别适合我们进行二次创作

下面我来讲解一下这个插件的用法：

1.  Error Correction：二维码的容错率（二维码容错率越**高，信息点越**多，制作出来的二维码越容易扫描），L指7%，M指15%，Q指25%，H指30%。容错率太低了就基本扫不出来所以建议使用Q挡

1.  Mask Pattern：就是改样子，修改码的分布

1.  Rotate：旋转，建议旋转180

1.  Pixel：液化，也是修改样子 修改码里面的

1.  Marker：修改定位点的样式

1.  Marker Shape：修改最外层的样式，这个的话越不容易察觉到那个圈，出来的图效果就越好

1.  Inner Marker：点的形状

1.  Invert：反转黑白，可以自己试试那种效果好

1.  Margin：对二维码进行扩展

这是我使用的：可以参考

![](img/8417c600036cc043367289ad4272c868.png)

![](img/a078b070c5dc21cff471494be26e88f3.png)

然后下载二维码就好了Download

注：这里还有一个比较功能，但目前还没有研究明白怎么用，大家可以研究一下

![](img/98c76d4e6501a479cde94ee93698373b.png)

## 三、跑图测试：

1.  **参数设置**

![](img/b55516da49c8f891a98ba77b613cfe84.png)

1.  **ADetailer**

如果你做人像的话可以使用**sd****插件ADetailer**: 用于脸部，手部修复等

插件安装：扩展直接搜索**ADetailer**

![](img/9bebc6456b0d1e7db6b66c1d8b9c6f6d.png)

下载安装即可

或者：使用从网址安装即可 链接https://github.com/Bing-su/adetailer.git

![](img/fd5354a3fdb8c97f14aad6d9dbf9de5f.png)

安装成功之后**需要下载模型**哈，模型链接：https://huggingface.co/Bingsu/adetailer/tree/main

接着找到\sd-webui-aki-v4\models这个文件下拖入进去即可

主要设置如图：，这里强调以下，蒙版图像开启“-4”是为了让脸部不影响周围二维码

![](img/d75da4ae90c2df75058040daa672835d.png)

1.  开启ControlNet，进行跑图就好

![](img/466e984f850046b8223162ef5fdb9ea8.png)

这里讲一下引导介入时机，引导终止时机是什么：引导介入时机就是先让SD按照提示词生成，然后在使用ControlNet而引导终止时机就是给sd留点空间使用ControlNet然后剩下的按照提示词在进行生成

**QR Code**** Monster** 这个模型就是报脸上的一个傻瓜式模型，导入之后什么参数都不用调，适当增加权重然后直接跑图生成就好

模型下载：https://huggingface.co/monster-labs/control_v1p_sd15_qrcode_monster/tree/main

![](img/1dc179cbe22167ff501b410170c34d10.png)

这个yaml也要下哈

![](img/cb833304996999048f2aac864dbb71fc.png)

导入模型请参考吴东子ControlNet的教程可以看这篇文章: 目《ControlNet终极攻略》

如果想要效果更好可以多加几个模型：

control_vlp_sd15_brightness：明暗度调整

附上链接：https://huggingface.co/ioclab/ioc-controlnet/tree/main/models

![](img/6468d9b246f773cb7973fb6d2b396b76.png)

分享一下大佬的wildcard的词库,C站上直接搜索就可以

![](img/40a6cb1688eedf265547c5e34beab36a.png)

刚在讨论群里又看到有了另一种样式真是层出不穷，让我大吃一惊啊：图片是倪豪大佬网站的就不做处理了

![](img/e23ca579f5c00ebdd347339ebb07e2ac.png)

![](img/46b26a5b935afb4604a609db03aa3ee1.png)

这是相框，感兴趣的可以自己试试

这里分享一下我用的模型和提示词：大模型：ReVAnimated

链接https://www.liblibai.com/modelinfo/19dc35d37d10bdcf9e952eba82f03de6

提示词：

![](img/612b63dd0e9788e97d645d6d7b5f62a1.png)

![](img/4450a7d4b342410853cdd96433236612.png)

跑图如下：有点丑哈

![](img/b0993d5a3590e805c78e3c036bfa5c3a.png)

大家有好的提示词，模型的话期待大家分享！