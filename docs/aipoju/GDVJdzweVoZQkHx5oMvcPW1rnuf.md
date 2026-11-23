# 字体和美女的融合教程

> 来源：[https://qnc80j2zlx.feishu.cn/docx/GDVJdzweVoZQkHx5oMvcPW1rnuf](https://qnc80j2zlx.feishu.cn/docx/GDVJdzweVoZQkHx5oMvcPW1rnuf)

今天被一组图刷屏了，相信一些圈友也看到了

![](img/3ec0b1c38baddb9d9c23ef6c646c97dd.png)

被勾起了兴趣，晚上的时候就去测试了一番，陆续群里群友也分享了案例

下面把我的制作过程分享一下，用的是stable diffusion这个绘图工具

其中关键还是用到Controlnet的2个模型，效果都可以，任选一个都行。

分别是：

+   control_v1p_sd15_brightness

+   lightingBasedPicture_v10 
下载地址：https://civitai.com/models/80536/lighting-based-picture-control-controlnet

# 一、步骤

大模型：majicmixRealistic_v6.safetensors

模型都可以，我这里弄的是真人效果，所以选择这个。

正面词：

> masterpiece,best quality,highres,a beautiful girl walking in the park at night,

反面词：

> NSFW, (worst quality:2), (low quality:2), (normal quality:2), lowres, normal quality, ((monochrome0),((grayscale)), skin spots, acnes, skin blemishes, age spot, (ugly:1.331), (duplicate:1.331), (morbic d:1.21),(mutilated:1.21),(tranny:1.331),mutated hands,(poorly drawn hands:1.5), blurry, (bad anatomy:1.21), (bad proportions:1.331), extra limbs,(disfigured:1.331),(missingarms:1.331),(extra legs:1.331),(fused fingers:1.61051),(toe omany fingers:1.61051),(uncleareyes:1.331),lowers, bad hands,missingfingers, extra digit,bad ha ands, missing fingers, ((extra arms and legs))),

其他参数如下图：

![](img/884f596066f994b926c2d92fbeaee33d.png)

然后就是关键的Controlnet

图片自己去制作一张黑底白字的，我这里制作了一张512*768分辨率的，和上面作图分辨率一样，用的搞定设计工，这里把我的底图分享给大家

![](img/1e23dedd9daf427d51baa088d34344a3.png)

![](img/24a7f6253668227e496a94c32c3f255c.png)

![](img/5d0ad5c642735e522eb7dd233c1d226c.png)

![](img/c74bf51b27c485368e60f65ef34708ef.png)

模型选择 control_v1p_sd15_brightness

权重不用太高，0.5即可，后面效果不理想在细调即可，终止时机选择0.65就行。

![](img/e1140d28ec4c836505fe89e17fd8e30b.png)

然后就可以执行看看效果：

![](img/40e8de736d3b561464c5d90d1908ba8c.png)

![](img/5e1952e24abb00b0f59b33f2b4198427.png)

![](img/f76bdd8ca815666f820b861cd8ad5991.png)

![](img/1401f78ee71ddf0ae1947af0cc21b43d.png)