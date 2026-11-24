# AI赛博机车出图实战指南

最近参与了AI赛博机车快闪训练营，发现不少朋友仍处于摸索阶段：生成的赛博机车画面不够稳定，缺乏真实质感，光影效果也显得暗淡。

我连续熬夜实验了一晚，终于摸索出一套相对稳定、能够呈现真实系赛博机车风格的方法。这仅是个人经验，未必完全正确，但希望能给你的AI绘画创作提供一些参考。先上几张我生成的作品供大家参考：

![](img/be0ace39cf56196937809eaf6cd411f6.png)

![](img/fed764af15d6d828f647c763048aaa9f.png)

![](img/f0cd5cbf9cd843ed99b84a0305a27d8f.png)

![](img/aed408e64ce95d199c7c58f607941a37.png)

![](img/7329241bd96d2d43796c49ac74a3edb5.png)

![](img/e08693d7f0479e2efa0ac0add107791a.png)

![](img/399d1910d6bff3825d5eb5991619d434.png)

![](img/298206297f16a8b09ef315a68e934260.png)

下面我把具体方法拆解开来。

## 一、基础大模型挑选

我先试用了训练营里配套的Comix 1.3模型，跑了一段时间后发现效果不理想。根本原因在于，这款模型本身偏二次元画风，很难生成接近真实照片的图像。

因此，我建议大家优先选择侧重真实感的基础大模型。经过一整晚的反复对比，我觉得最稳定的选择是：

CoMix_UnReal

这是一款在LiblibAI上首发的真实系模型，下载地址见下方。

![](img/0554d313dc5b0bd6b875a1b6c3d9627b.png)

下载完成后，请将模型文件放入以下路径：

你的磁盘位置:\sd-webui-aki-v4.1\models\Stable-diffusion

## 二、LORA模型搭配

单纯靠提示词不足以营造赛博朋克氛围，还需要借助LORA模型进行风格装饰。以下模型均来自C站，下载时需要使用魔法上网。

### GlowingRunesAI

这款LORA专门用于增强霓虹灯光效果。我实测发现，将权重控制在0.8到1.0之间效果最好；如果灯光过亮，可以适当降低权重，效果不足则适当提高。

除了调整权重，还可以通过下列提示词来改变灯光颜色：

GlowingRunes_red

GlowingRunes_paleblue

GlowingRunes_green

GlowingRunes_purple

GlowingRunes_yellow

GlowingRunes_pink

![](img/24deb0d414a6b1ec5a14f72a34f9797c.png)

### A-Mecha Musume A素体机娘

一款优秀的机甲类LORA，能够为赛博骑手添加机甲外装。使用时请根据实际效果灵活调整权重，效果不明显可适当提高，过于突出则降低。

![](img/7d01c57fe98f664f855977fe6234760d.png)

### Cyberhelmet | Wearable LoRA

用于生成酷炫的可穿戴赛博头盔。我在Comix模型下测试时，这款模型的表现并不十分突出（也可能是个人使用方式问题）。建议配合局部重绘功能使用，推荐权重范围是0.65到0.8。

![](img/5069574fd3fce0ca345be698a1b14880.png)

### NijiMecha - Artstyle LORA

一款特定机甲艺术风格的LORA，但可能会对整体画风造成一定干扰。我测试得较少，建议大家自行摸索参数组合。调试成功后，装甲表现会非常出色。

![](img/f3783c8ebcb2f2366d2575b022f3c3fe.png)

### (neon)CyberpunkAI

赛博朋克风格的LORA，使用后可能会产生意想不到的效果。我个人体验感觉还不错。同样需要注意权重，建议自行测试找到最合适的数值。

![](img/e600d4449baae04b8fca0006bc6c561a.png)

## 三、提示词编排

一开始我使用的是最初版本的提示词：

Red and blue, Optimus Prime,(1mechanical boy),solo,Cyberpunk city setting,helmet, robot, Aglowing mech, ((ultra realistic details)), portrait, globaon, shadows, octane render,8k, ultra sharp,metal,intricate, ornaments detaId colors, egypician detail, highly intricate details, realistic light, trending on cgsociety, glowing eyes, non details, machanical limbs,bloo

结果出图效果平平。其中"Optimus Prime"（擎天柱）这个词会让画面偏向变形金刚风格，削弱了赛博朋克的氛围。

经过一整晚的反复调试，我整理出了效果更好的提示词组合：

1. b**lue lines(1 mechanical boy,**A lot of mechanical feeling),solo,looking at viewer（视角提示词 如果你是侧身的图片请注意不要添加这个提示词！）,Cyberpunk city setting,Mech helmet, robot,standing,A glowing mech,((ultra realistic details)), portrait, global illumination, shadows, octane render,The background is automaticWallpaper_v10/wildcards/background ,

2. (realistic, photo-realistic:1.3),clean,masterpiece,finely detail,ultra-detailed,highres,(best illustration),(best shadow),intricate,bright light.  ,Alita:Battle Angel movie style,Mechanical limbs, mechanical joints, more mechanical lines,Clothes that glow neon, with neon lines linking on the clothes,Mecha suit,The limbs reflected metal, the muscle-like lines of the mecha

提示词最终还是需要根据具体情况灵活调整。以上仅供大众参考，如果你希望作品更出众，还需要自己定制优化。

下面列出一些适用于赛博朋克主题的常用提示词：

Octane render , Cyberpunk , Warframe（战甲） , armored（装甲） ,neon lights（霓虹灯） ,hard surface（硬表面） ,smooth（平滑）

Bladerrunner movie scene（银翼杀手电影场景），neotokyo(新东京）, synthwave(合成波）, neon circuitry tattoos adorn(霓虹电路环绕)

除此之外，全息技术、数字显示屏等元素也可以尝试，这里就不再一一枚举。

## 四、Controlnet插件应用

Controlnet的安装和使用方法这里就不详细展开了，请各位朋友自行解决。

![](img/677dd074b64a26240a4999626f38c9b2.png)

我推荐使用Canny（硬边缘）和Lineart（线稿）这两种控制类型。其余参数保持默认即可。关于控制权重，如果觉得画面过度，可以适当降低；大多数情况下，默认参数就足够了。

## 五、总体参数设置

- 基础大模型：comix_unreal
- 将上述提示词复制，并搭配自己选择的LORA模型
- 打开图生图功能，上传需要重绘的原始图片
- 采样器选择：DPM++ 2M SDE KARRAS
- 采样步数默认20，可自行调整，我一般在20到40之间选择
- CFG值默认7；重绘幅度根据需求设定，0.5左右偏向轻度机甲，0.7以上为半人半机甲，0.9不建议使用
- 开启Controlnet插件，选择推荐的控制类型，并记得勾选启用
- 开始出图，抽到满意的作品后再进行后期加工

## 总结：

以上内容只是抛砖引玉，供大家参考和交流，希望大家都能生成出更出色的AI赛博机车画作！