# 一张艺术码，七天📕收四位数

各位好，我是XXX，一名在职场中摸爬滚打的程序员，最近也在摸索打造个人IP，希望能闯出一条生路。

这是我在社群里发的第一篇笔记，文笔尚浅，还请各位多包涵。

上周，我靠一张50元一张的艺术码，加上📕的自然推荐流量，赚进了四位数。今天怀着利他的心态，我会把完整教程和内心历程如实分享给大家。

## 从限流到回血

刚进社群时，满眼高质量帖子，既兴奋又迷茫。最后我挑了个看起来最简单的方向——📕头像壁纸号——开始试水。谁知发了几篇图文后，账号陷入严重限流，除了首篇，其余浏览量几乎从未破百。这样过了几天，就失去了更新动力。

后来在AI绘画大航海活动期间，我才意识到是引流神图壁纸惹的祸。

这么做之后，账号并未起死回生，但仅有的几十个浏览量里，却出现了第一条评论，写着“密集恐惧症犯了……”

![](img/59bc6e18f5dac900438bbb075d63a85a.png)

AI出图之后，我自己觉得挺满意，于是立刻做了类似的图重新发布到📕。虽然这次浏览量没怎么涨，但慢慢地开始收到求图私信。因为是自然流量，求图者多为📕普通用户，所以我定价50元，一视同仁。

![](img/f7a9da32b16d3de25066989fffabaad2.png)

![](img/6e6de1e79f7f07173d42226f34fd219a.png)

![](img/425ce0549892f456b82942d0c636e571.png)

经过这一系列操作，现在感觉账号确实起死回生了。虽然粉丝量才刚过百，但大部分是这两天才关注的，建的📕群也源源不断有人加入，目前已超130人。第一次做账号，第一次涨粉，这感觉挺开心的。

## 流量逻辑

## 实操教程

### 1、打造底图

![](img/3fa5e16850b4f0b4372e589d53bbf5e0.png)

然后直接点击【Apply to text】即可。

![](img/af8f83c98c85d1ac2711dbf92cda0a08.png)

![](img/b87fe211d827792a5f56145607d96f45.png)

掩码图案：修改码的分布，可以多点几次，逐个试下，根据想要的码点形状，选合适的分布方案。

![](img/90257fc4de38b9a51f967f1a36b173ac.png)

![](img/6e26c8504bae378d6be716e833c62049.png)

- Pixel：除三个码眼外，信息部分码点绘制形状。
- Marker：三个码眼边框线条绘制形状。
- Marker Shape：三个码眼整体形状。
- Inner Marker：三个码眼方框内部部分绘制形状。

![](img/5625813c54c2fe1efe60980458744296.png)

反转：是否黑白反转，根据需要勾选。

![](img/0ca8259390c4a6f1b52221c58c433903.png)

![](img/88729ea009156d185e01059976e10a81.png)

边距噪点：是否在扩展空间添加噪点。

噪点密度：添加噪点密度，可左右调整感受一下。

![](img/a7a6809ccdc94a38032cdfd2c261f1c2.png)

![](img/fab092fde276c0e17dfb31da708a1b8a.png)

![](img/ff72a798bd10d0eff4261fcc3ce9f977.png)

Version 1是21 x 21矩阵，Version 2是 25 x 25矩阵，Version 3是29尺寸。

每增加一个version，尺寸增加4，可根据需要调整。

像素大小：调整这个选项，可得到相应分辨率图片，数值越小，分辨率越低。

最后一项毛边效果也很重要，为图片黑底添加毛边效果，用得当也能得到很美的艺术图案。

![](img/b9a727fb5144d2a1eb96996b7b380cf3.png)

到底图制作，到此大功告成。

### 2、AI出图

![](img/3a401c871bfb048ef304023f92806022.png)

大模型可以选自己熟悉的模型。目前很多人用二次元模型，主要是成图效果好，但我这张图是用裙子做码点，所以不限于二次元模型，真人模型效果也不错，大家按实际需要选。

我用的大模型是ReVAnimated

上面的prompt主要是基于生成一个穿裙子小姑娘的选择的prompt

正面提示词：(masterpiece, best quality:1.2), a woman in a dress wearing a white and black dress, in the style of nightcore, delicate still-lifes, realistic color palette, exaggerated forms, i can't believe how beautiful this is, high-angle, flowing fabrics, iso 200, from below, Sony FE GM

负面提示词：lowres| text| error| missing fingers| extra digit| fewer digits| cropped| (worst quality| low quality:1.4)| jpeg artifacts| signature| bad anatomy| extra legs| extra arms| extra fingers| poorly drawn hands| poorly drawn feet| disfigured| out of frame| tiling| bad art| deformed| mutated| blurry| fuzzy| misshaped| mutant| gross| disgusting| ugly| watermark| watermarks| 2 faces

![](img/3da913ef0db6ddfcb51b85f6a671dc1b.png)

然后是重点，Controlnet部分。

模型下载地址：https://huggingface.co/monster-labs/control_v1p_sd15_qrcode_monster/tree/main

![](img/01eb4a06c93a555b98249667b5211875.png)

主要下载这两个文件，放入对应的controlnet模型文件夹下，一般位置为：SD文件>extensions>sd-webui-controlnet>models。

![](img/0b902a2c6c3041bb990d70fa5cc0b07f.png)

权重可在1左右调节测试，目的是在画面美观性与扫描可用性间找平衡。

启动控制步数就是机器绘图什么时机让Controlnet介入，什么时候停止介入。目前选的模型，大部分时候不需要调整介入时机，当然也得看具体情况。一张图片参数怎么调整，还需要多加试验，反复调试，才能达到最佳效果。

### 3、问题排查

**1、生成的图片，人脸效果很差怎么办？**

直接在扩展里安装使用，下载地址：https://github.com/Bing-su/adetailer.git

![](img/bb940905e0ac08497b625e3e2696f198.png)

**2、使用QR Code Monster模型，绘制出来的图片总是太暗或艺术性太强导致无法扫描怎么办？**

可借助另一个模型control_v1p_sd15_brightness进行叠加使用，关于这个模型介绍，可以上c站看：https://civitai.com/models/80536/lighting-based-picture-control-controlnet

模型下载地址：https://huggingface.co/ioclab/ioc-controlnet/tree/main/models

使用方式和monster一样，但权重要调低，根据需要加一点，比如0.15,0.2。按实际情况选。权重过高，会增加扫描成功几率，但艺术性也会降低，需要根据实际需要多加调整，最后找到最合适参数。另外介入时机也可以多加调整，尽量选中间时间段介入，来减少对图片艺术性影响。

## 私人感悟

但技术终究只是工具，人与工具的核心竞争力在于创造力，这才是我们在卷无可卷的市场上脱颖而出的致胜法宝。就拿艺术二维码赛道来说，如果只是单纯复刻密密麻麻的方形二次元作品，那只能沦为某宝9块9的工具人。但二维码本身极具个人属性，面对ToC用户，如果能把裙子图换成用户自己的照片，甚至做名片定制，单价绝不会是百元以下的产品。另外也可以做ToB，把二维码融入行业特色属性，比如餐饮业的食物、装修公司的家具场景等，产品价格又是另一个级别。甚至还有真正艺术圈的目标用户，如果能把二维码融入《千里江山图》《清明上河图》这样的瑰宝中，那作品还愁变现路径吗？当然这只是我从技术角度的一些想法，抛砖引玉，大家有好的想法欢迎留言交流！
