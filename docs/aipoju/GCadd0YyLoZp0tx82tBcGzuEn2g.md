# 《AI赛博机车绘画经验分享》

> 来源：[https://gqvyeg8su7c.feishu.cn/docx/GCadd0YyLoZp0tx82tBcGzuEn2g](https://gqvyeg8su7c.feishu.cn/docx/GCadd0YyLoZp0tx82tBcGzuEn2g)

大家好，我是twistzz

昨天加入了AI赛博机车快闪的训练营，发现大部分的朋友还是处于比较疑惑的阶段，出来的赛博机车图不够稳定，画风也不够真实，光效暗淡。

我自己昨天捣鼓了一个晚上后，发现一个能比较稳定出来真实系赛博机车风格的方法。这只是我个人的一些见解和看法，它不一定正确，但希望能对你的AI赛博绘画有所帮助。先放我做的图供大家参考先

![](img/be0ace39cf56196937809eaf6cd411f6.png)

![](img/fed764af15d6d828f647c763048aaa9f.png)

![](img/f0cd5cbf9cd843ed99b84a0305a27d8f.png)

![](img/aed408e64ce95d199c7c58f607941a37.png)

![](img/7329241bd96d2d43796c49ac74a3edb5.png)

![](img/e08693d7f0479e2efa0ac0add107791a.png)

![](img/399d1910d6bff3825d5eb5991619d434.png)

![](img/298206297f16a8b09ef315a68e934260.png)

接下来是方法的拆解

**一、选用的****大模型**

**二、选用的****LORA****模型**

**三、提示词**

四、Controlnet插件的使用

**五、总体参数详解**

# 一、选用的大模型

我下载了训练营里使用的comix1.3模型，并进行一段时间跑图后，发现效果并不理想。原因是这款模型本身就偏二次元画风的模型，所以你跑出来的图片很难接近真实的样子。

所以我推荐大家选用的大模型尽量选用真实性模型，在我昨天一整晚的对比后，我认为出图最稳定的模型是

# CoMix_UnReal

CoMix_UnReal下载地址

CoMix_UnReal是在作者在LiblibAI首发的真实系模型

![](img/0554d313dc5b0bd6b875a1b6c3d9627b.png)

下载好模型后，将这个模型放在

你的磁盘位置:\sd-webui-aki-v4.1\models\Stable-diffusion

# **二、选用的****LORA****模型**

因为是我们要画出赛博朋克风的图片，光有提示词是不够的，你还需要一些lora模型来装饰你的图片。

注：以下LORA模型都是在C站下下载的，需要魔法上网。

# **GlowingRunesAI**

这是一款能够增加霓虹灯效果的lora模型，经过我的实际测试，这款模型的权重最好在0.8-1之间，如果你觉得霓虹灯效果太亮了，那么就降低权重，反之则增高。

他除了选择权重外还可以选择灯光的颜色，通过以下提示词触发。

GlowingRunes_red

GlowingRunes_paleblue

GlowingRunes_green

GlowingRunes_purple

GlowingRunes_yellow

GlowingRunes_pink

![](img/24deb0d414a6b1ec5a14f72a34f9797c.png)

# A-Mecha Musume A素体机娘

这是一款优秀的机甲lora,可以为你的赛博朋克骑手作出机甲外装

同样你需要根据情况来调整lora，不明显调高，超过调低。

![](img/7d01c57fe98f664f855977fe6234760d.png)

# **Cybe**rhelmet | Wearable LoRA

帮你制作酷炫的赛博头盔！但是我使用下来，在comix的表现似乎没有那么突出（也可能是我自己的问题）

权重不同生成的赛博头盔也不同，建议搭配局部功能使用，我建议的权重是0.65-0.8

![](img/5069574fd3fce0ca345be698a1b14880.png)

# **Niji**Mecha - Artstyle LORA

特定风格的机器战甲，但同时可能造成画风污染，我试验的比较少，需要你自己去调配了。

调配好了会有非常不错的装甲表现~

![](img/f3783c8ebcb2f2366d2575b022f3c3fe.png)

# (neon)CyberpunkAI

赛博朋克风格的lora，增添出来也许有意想不到的效果？在我的使用体验下来还是不错的。

同样要注意权重，请自己试验出Lora的适合权重了

![](img/e600d4449baae04b8fca0006bc6c561a.png)

# **三、提示词**

一开始使用最初版本的提示词

Red and blue, Optimus Prime,(1mechanical boy),solo,Cyberpunk city setting,helmet, robot, Aglowing mech, ((ultra realistic details)), portrait, globaon, shadows, octane render,8k, ultra sharp,metal,intricate, ornaments detaId colors, egypician detail, highly

intricate details, realistic light, trending on cgsociety, glowing eyes, non details, machanical limbs,bloo

但跑出来的效果一般，提示词里有擎天柱一词，跑出来就偏向变形金刚的机甲风失去了赛博朋克的味道了，经过一晚上的捣鼓，我找到了效果更好的提示词

1.  b**lue lines(1 mechanical boy,**A lot of mechanical feeling),solo,looking at viewer（视角提示词 如果你是侧身的图片请注意不要添加这个提示词！）,Cyberpunk city setting,Mech helmet, robot,standing,A glowing mech,((ultra realistic details)), portrait, global illumination, shadows, octane render,The background is automaticWallpaper_v10/wildcards/background ,

1.  (realistic, photo-realistic:1.3),clean,masterpiece,finely detail,ultra-detailed,highres,(best illustration),(best shadow),intricate,bright light.  ,Alita:Battle Angel movie style,Mechanical limbs, mechanical joints, more mechanical lines,Clothes that glow neon, with neon lines linking on the clothes,Mecha suit,The limbs reflected metal, the muscle-like lines of the mecha

提示词归根结底还是需要因地制宜！上面给的只是适合普众的提示词，要想你的图片变得出众，还需要自己调配，多加定制！

在这里给大家提供一些关于赛博朋克的提示词:

Octane rander , Cyberpunk , Warframe（战甲） , armored（装甲） ,neon lights（霓虹灯） ,hard surface（硬表面） ,smooth（平滑）

Bladerrunner movie scene（银翼杀手电影场景），neotokyo(新东京)，synthwave(合成波)，neon circuitry tattoos adorn(霓虹电路环绕)

当然还有像全息技术，数字显示屏之类，太多就不过多一一列举了。

# 四、Controlnet插件的使用

怎么安装使用在这里就不多赘述了，请各位朋友想办法解决了

![](img/677dd074b64a26240a4999626f38c9b2.png)

我推荐的控制类型是Canny(硬边缘)、Lineart（线稿）。

其他的默认参数即可，控制权重部分如果觉得画的太过了，可以降低，但大多数情况默认参数即可。

# **五、总体参数详解**

# **选择****大模型****comix_unreal**

# **复制提示词加上****lora****模型（自己搭配）**

# 打开图生图，将你要重绘的图片上传

# **控制器选择****DPM****++2M SDE KARRAS**

# 步数默认20 可以自己调试 我一般在20-40之间选择

# **CFG默认7 重绘幅度看你的想法 0.5左右是微机**甲 0.7以上是半人半机甲 0.9不建议

# 打开controlnet插件，选择我推荐的控制类型，记得勾选启用

# 最后开始抽卡 抽到你喜欢的图片后再自己进行加工

# **总结：**

以上只是抛砖引玉！发出来供大家参考交流，希望大家能做出更好的图片！