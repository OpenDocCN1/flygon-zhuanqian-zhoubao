# 字体美女融合实操教程

> 来源：[https://qnc80j2zlx.feishu.cn/docx/GDVJdzweVoZQkHx5oMvcPW1rnuf](https://qnc80j2zlx.feishu.cn/docx/GDVJdzweVoZQkHx5oMvcPW1rnuf)

最近一组图片在朋友圈刷屏，想必不少朋友也见过了。

看到之后挺好奇，当晚就开始动手尝试，社群里的朋友也陆续分享了各自的成果。

下面来拆解我的完整制作流程，使用的工具是 Stable Diffusion 绘图软件。

核心在于调用 ControlNet 的两款模型，效果都不错，二选一即可：

+   control_v1p_sd15_brightness

+   lightingBasedPicture_v10 

下载地址：https://civitai.com/models/80536/lighting-based-picture-control-controlnet

# 一、步骤

基础大模型选用 majicmixRealistic_v6.safetensors。其他模型同样可行，我追求的是写实人像效果，因此选择了这个。

正面词：

> masterpiece,best quality,highres,a beautiful girl walking in the park at night,

反面词：

> NSFW, (worst quality:2), (low quality:2), (normal quality:2), lowres, normal quality, ((monochrome0),((grayscale)), skin spots, acnes, skin blemishes, age spot, (ugly:1.331), (duplicate:1.331), (morbic d:1.21),(mutilated:1.21),(tranny:1.331),mutated hands,(poorly drawn hands:1.5), blurry, (bad anatomy:1.21), (bad proportions:1.331), extra limbs,(disfigured:1.331),(missingarms:1.331),(extra legs:1.331),(fused fingers:1.61051),(toe omany fingers:1.61051),(uncleareyes:1.331),lowers, bad hands,missingfingers, extra digit,bad ha ands, missing fingers, ((extra arms and legs))),

其他参数如下图：

[PRE1]

接下来是控制网的关键设置。

需要自行准备一张黑底白字的图片，分辨率设为 512×768，与作图尺寸一致。我使用的是搞定设计工具制作的，下面附上我的底图供大家参考。

[PRE2]

[PRE3]

[PRE4]

[PRE5]

控制网模型挑选 control_v1p_sd15_brightness，权重设为 0.5，若效果不理想可稍后微调，终止时机设定在 0.65。

接下来就可以生成并查看效果：

[PRE6]

[PRE7]

[PRE8]

[PRE9]

[PRE10]