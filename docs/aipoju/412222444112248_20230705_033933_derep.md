# AI赛博机车出图稳定性实操手册

参加完昨晚的限时直播后，我被AI赛博机车绘画深深吸引，立刻着手跑图。无论怎么调参，始终出不出满意的成片。于是我决定通宵攻克，最终整理出一套可落地的出图经验，分享给大家。

初入AI赛博机车训练营的新手，普遍面临同一个难题：出图不稳定、不够写实、光影昏暗。我通宵实验了一整夜，摸索出一套比较稳定的写实系赛博机车出图方案。仅代表个人观点，不一定完全准确，但希望能对你的AI作画有所启发。下面先放几张实战示例供参考。

## 一、底模选择

训练营预设的是comix1.3，我实测后觉得表现一般——它本身偏二次元画风，很难呈现照片级真实感。通宵对比多款模型以后，我认为现阶段出图最稳、最接近真实的选择是CoMix_UnReal。这个模型在LiblibAI首发，定位写实系。下载好之后，把文件丢进：

你的磁盘位置:\sd-webui-aki-v4.1\models\Stable-diffusion

## 二、LoRA模型挑选

只靠提示词还不够，想要赛博朋克味道，必须靠LoRA来加持。以下模型都源自C站，下载前请自备网络环境。

**GlowingRunesAI**
这款LoRA能强化霓虹灯光效果。实测权重控制在0.8到1之间比较合适；灯光过亮就降低，太暗则提高。颜色靠触发词切换，可选：
GlowingRunes_red
GlowingRunes_paleblue
GlowingRunes_green
GlowingRunes_purple
GlowingRunes_yellow
GlowingRunes_pink

**A-Mecha Musume A素体机娘**
专门用于机甲外装的LoRA，能给赛博朋克骑手加上机甲装甲。效果淡就调高，过强就调低。

**Cyberhelmet | Wearable LoRA**
用于生成酷炫赛博头盔。我在comix里测试感觉不够出色（可能是我个人原因），建议配合局部重绘，权重推荐0.65到0.8。

**NijiMecha - Artstyle LORA**
特定机甲战甲风格LoRA，有画风污染风险，我测试得比较少，需要你自己调试。调好了之后机甲表现很棒。

**(neon)CyberpunkAI**
赛博朋克风格LoRA，个人体验还行，可能产生惊喜效果。权重同样需要自行摸索。

## 三、提示词调优

最初版本里带有“擎天柱”，导致生成图像偏向变形金刚机甲，失去了赛博朋克的感觉，效果平平。通宵调试之后，我找到了效果更好的提示词组合：

blue lines(1 mechanical boy,A lot of mechanical feeling), solo, looking at viewer（这是视角提示词，如果是侧身构图请勿添加！）, Cyberpunk city setting, Mech helmet, robot, standing, A glowing mech, ((ultra realistic details)), portrait, global illumination, shadows, octane render, The background is automaticWallpaper_v10/wildcards/background , (realistic, photo-realistic:1.3), clean, masterpiece, finely detail, ultra-detailed, highres, (best illustration), (best shadow), intricate, bright light, Alita:Battle Angel movie style, Mechanical limbs, mechanical joints, more mechanical lines, Clothes that glow neon, with neon lines linking on the clothes, Mecha suit, The limbs reflected metal, the muscle-like lines of the mecha

提示词本质上需要因材施教。上面提供的是通用版本，若想作品更出众，还需要你自行调整、个性化定制。

下面列一些常用的赛博朋克关键词供参考：
Octane render、Cyberpunk、Warframe（战甲）、armored（装甲）、neon lights（霓虹灯）、hard surface（硬表面）、smooth（平滑）、Bladerunner movie scene（银翼杀手电影场景）、neotokyo(新东京)、synthwave(合成波)、neon circuitry tattoos adorn(霓虹电路环绕)。
当然还有全息技术、数字显示屏等元素，太多就不一一列举了。

## 四、Controlnet工具使用

插件如何安装和使用这里就不展开了，请各位朋友自行解决。

我建议的控制模式是Canny（硬边缘）和Lineart（线稿）。其他参数保持出厂设置即可；权重方面，如果觉得画得过度，可以调低，但大部分情况下默认设置就行。

## 五、整体参数详解

选用大模型CoMix_UnReal，把提示词复制过来，再加上自己搭配的LoRA模型。进入图生图界面，上传你要重绘的参考图片。

- 采样器：DPM++ 2M SDE KARRAS
- 步数：初始为20，可以自己调试，我通常在20到40之间
- CFG：数值设为7，重绘幅度按个人想法设置，0.5左右是轻微机甲，0.7以上是半人半机器，0.9不推荐

启用Controlnet工具，挑选我建议的控制模式，记得勾选启用。

随后开始生成图片，抽中满意的图片后再自己做后期加工。

总结：
以上仅抛砖引玉，给大家参考交流，希望各位创作出更高质量的作品。