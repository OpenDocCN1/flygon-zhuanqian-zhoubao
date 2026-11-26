# 字体美人合成实操指南

> 来源：https://qnc80j2zlx.feishu.cn/docx/GDVJdzweVoZQkHx5oMvcPW1rnuf

近期一组图在朋友圈刷屏，不少圈友都看到了。

看到之后我很好奇，当晚就开始动手摸索，社群里的朋友也陆续晒出了各自的作品。

下面我来拆解完整制作流程，工具用的是 Stable Diffusion。关键在于调用 ControlNet 的两款模型，效果都不错，二选一即可：

+ control_v1p_sd15_brightness  
+ lightingBasedPicture_v10  

模型下载地址：https://civitai.com/models/80536/lighting-based-picture-control-controlnet

![](img/3ec0b1c38baddb9d9c23ef6c646c97dd.png)

# 一、步骤

基础大模型用 majicmixRealistic_v6.safetensors。其他模型也能跑，我只想要写实人像效果，所以挑了这个。

正面词：

> masterpiece,best quality,highres,a beautiful girl walking in the park at night,

反面词：

> NSFW, (worst quality:2), (low quality:2), (normal quality:2), lowres, normal quality, ((monochrome0),((grayscale)), skin spots, acnes, skin blemishes, age spot, (ugly:1.331), (duplicate:1.331), (morbic d:1.21),(mutilated:1.21),(tranny:1.331),mutated hands,(poorly drawn hands:1.5), blurry, (bad anatomy:1.21), (bad proportions:1.331), extra limbs,(disfigured:1.331),(missingarms:1.331),(extra legs:1.331),(fused fingers:1.61051),(toe omany fingers:1.61051),(uncleareyes:1.331),lowers, bad hands,missingfingers, extra digit,bad ha ands, missing fingers, ((extra arms and legs))),

其余参数如图所示：

![](img/884f596066f994b926c2d92fbeaee33d.png)

接下来说 ControlNet 的关键配置。

你需要自行准备一张黑底白字的底图，分辨率设为 512×768，与作图尺寸一致。我是用搞定设计工具制作的，下面附上我的底图供大家参考。

![](img/1e23dedd9daf427d51baa088d34344a3.png)

![](img/24a7f6253668227e496a94c32c3f255c.png)

![](img/5d0ad5c642735e522eb7dd233c1d226c.png)

![](img/c74bf51b27c485368e60f65ef34708ef.png)

ControlNet 模型选 control_v1p_sd15_brightness，权重设为 0.5，如果效果不理想可以稍后微调，终止时机设定为 0.65。

![](img/e1140d28ec4c836505fe89e17fd8e30b.png)

接下来就能生成并查看效果：

![](img/40e8de736d3b561464c5d90d1908ba8c.png)

![](img/5e1952e24abb00b0f59b33f2b4198427.png)

![](img/f76bdd8ca815666f820b861cd8ad5991.png)

![](img/1401f78ee71ddf0ae1947af0cc21b43d.png)
