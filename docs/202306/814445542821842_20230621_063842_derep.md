# 7天拆解15种ControlNet，Stable Diffusion控图终极指南

各位好，我是XXX。

这是SD系列教程的第三篇，主题是《ControlNet终极攻略》。

之前的内容已经分享过，如果你想让Stable Diffusion真正落地使用，绕不开两个核心功能：Lora和ControlNet。

简单来说，Lora负责把你想要的“主体”或“场景”训练成模型；而ControlNet的作用，是让你对生成的画面拥有更精准的控制力。Lora的教程之前已经发过，感兴趣的朋友可以回顾。

ControlNet总共有15种模型，每种对应不同的图像提取方式，适用于不同的应用场景，也意味着不同的变现方向。我花了整整一周时间，把15种模型全部实测一遍，跑通了完整流程，才完成了这篇攻略。

文章涵盖了ControlNet的功能介绍、安装方法、模型采集方式、实操案例，以及目前比较好玩的五个功能：

1. 动漫转真人  
2. 真人转动漫  
3. 控制人物姿势与表情  
4. 线稿AI上色  
5. 锁定主角  

只要跟着步骤操作，你都能学会。文末我把所需的整合包和模型都打包放进了网盘，链接在文章最后。希望这份整理能对你有帮助。

---

## 一、ControlNet到底能干什么？

ControlNet能够实现很多精细化的画面控制，常见的有：

- **人物姿势与表情控制**：不仅能控制生成人物的肢体动作和表情，甚至能精确到每一根手指的骨骼。  
- **线稿上色**：把线稿交给AI，自动完成上色。  
- **画质修复**：提升生成图片的清晰度与细节。  
- **动漫与真人互转**：在动漫风格和真实照片之间切换。  

这些只是冰山一角，更多玩法会在后续内容中展开。

## 二、ControlNet是什么？

AI绘画的最终目标，是让生成的图片与脑海中的想象一致。但现实是，目前的随机性太强，很多时候想出一张好图，只能靠大量“抽卡”，用数量对冲概率。

如果想提高“出图与想象一致”的概率，有三个关键因素缺一不可：

1. **提示词**：奠定画面的整体基调。  
2. **Lora**：让画面主体符合你的需求。  
3. **ControlNet**：对整体图片的元素进行精细化控制，包括主体、背景、风格、形式等。  

提示词的技巧在之前的SD教程里已经讲过，更多靠平时积累和AB测试来培养“提示词思维”。Lora的训练教程我也写过，叫做《炼丹Lora终极攻略》。而这篇文章的重点，就是把ControlNet的15种模型逐一演示，让你知道每种模型的作用和用法，真正掌握ControlNet。

使用ControlNet的核心逻辑很简单：你提供一张参考图，选择一种提取方式，然后生成一张新图。比如，你可以提取参考图中人物的骨架，让新图里的人物摆出同样的姿势；也可以提取线稿、风格等，生成对应风格的新画面。

不用纠结哪种模型更好，关键是看你脑海里想要什么画面。多尝试，也可以多种模型组合使用，最终把图片变成你想要的样子就行。

## 三、ControlNet安装步骤

在正式上手之前，首先要把Stable Diffusion更新到最新版本，否则部分功能可能无法正常使用。

安装新版ControlNet分为以下步骤：

**1. 下载ControlNet插件**  
大部分整合包版本的Stable Diffusion已经自带了ControlNet。你可以查看SD界面最下方是否有ControlNet面板，如果没有，需要先安装插件：  
- 点击状态栏的“扩展”  
- 点击“加载扩展列表”  
- 在搜索框输入“controlnet”  
- 找到后点击安装  

如果已安装，可跳过此步。

**2. 更新ControlNet**  
- 打开SD启动界面，点击最左侧的“版本管理”  
- 进入“扩展”选项卡  
- 找到controlnet，点击右侧的“更新”按钮  

**3. 安装预处理器**  
预处理器模型位于网盘的“1.预处理器”文件夹中。下载后，里面有一个“downloads”文件夹，将其完整复制到SD目录的：  
`SD文件 > extensions > sd-webui-controlnet > annotator`

**4. 安装模型**  
网盘的“2.模型”文件夹里包含相应模型文件，将它们复制到SD目录的：  
`SD文件 > models > ControlNet`

完成以上步骤，ControlNet就安装好了。

## 四、统一操作流程

ControlNet提供多种模型，理论上对应多种玩法，甚至可以多个ControlNet同时使用，但基本操作步骤是相通的。我们以最常用的“控制姿势”为例，讲解通用流程。

### 1. 基础设置

先生成一张满意的基础图片。这一步包括选择大模型、编写提示词、使用Lora、设置参数等，具体细节在之前的SD教程中有详细说明，这里不再赘述。

为了在后续加入ControlNet控制时，能保持基础图片的一致性，记得固定随机数种子。

### 2. 使用ControlNet

ControlNet的操作只有两步：**上传图片、选择模型**。

- 在SD最下方打开ControlNet面板  
- 上传一张人物姿势参考图  
- 点击“启用”按钮（其他按钮可参考推荐设置）  
- 如果显存较低，可以开启“低显存模式”，但生成速度会变慢  

在控制类型中选择“OpenPose”，系统会自动加载对应的预处理器和模型。

打开“预处理器”选项卡，这里列出了所有用于识别照片姿势的处理器，识别的内容有多有少。我们先选最常用的“openpose”。

点击预处理旁边的爆炸按钮“💥”，图片右侧会显示提取后的人物姿势线条（火柴人）。

最后点击生成，生成的人物就会摆出你指定的姿势。

ControlNet不同功能的实现，其实就是上传不同的参考图，搭配不同的预处理器和模型。一般情况下，预处理器和模型名称一致，是配套使用的。

ControlNet是辅助工具，大模型和关键词同样关键。如果想换画面风格，记得相应更换大模型。一般来说，二次元图片可以用“anything”，真实照片可以用“chilloutmix”。

## 五、OpenPose模型深度解析

OpenPose主要用于控制生成照片中人物的姿势，涵盖身体姿势、表情和手指形态三个方面。你可以单独控制其中一项，也可以组合使用。

### 1. 控制身体姿势

在SD里直接生成图片，人物动作通常是随机的。但通过ControlNet，你可以让人物摆出任意想要的姿势。

操作方法：正常设置大模型和提示词，打开ControlNet，上传想要复刻的姿势照片。模型选择：  
- 预处理器：openpose  
- 模型：openpose  

点击预处理的爆炸按钮，模特的姿势会被提取成火柴人，其中的小圆点代表人体关键关节。生成的图片中，模特姿势几乎完全复刻。

### 2. 控制身体姿势与手指

除了整体姿势，还可以识别手指骨骼，从一定程度上避免出现多指或缺指的问题。

操作与前面相同，只是预处理器选择不同：  
- 预处理器：openpose_hand  
- 模型：openpose  

处理后的火柴人在整体姿势基础上，增加了表示手指的线条和节点。

### 3. 控制人物表情

OpenPose也能控制表情，但更适合用于特写大头照，这样五官识别才更精确，不过生成的也只能是大头照。

模型选择：  
- 预处理器：openpose_faceonly  
- 模型：openpose  

处理后会用点描出模特的脸型和五官。生成结果在一定程度上还原了脸型和五官。

需要注意的是，如果生成图片使用了Lora，再用ControlNet控制表情，可能会导致生成的人物与Lora原本的面貌不太像，因为ControlNet会影响五官和脸型。

### 4. 全方面控制人物姿势

同时复刻整体姿势、手指和表情：

- 预处理器：openpose_full  
- 模型：openpose  

处理后的图片会包含上述所有要素。

### 5. 自由编辑火柴人

有时候预处理器提取的火柴人不够准确，或者需要更细致的调节。这时可以安装“sd-webui-openpose-editor”插件，自行编辑预处理后的火柴人节点。

**安装方法：**  
1. 在“扩展”中点击“可下载”页面  
2. 点击“加载扩展列表”  
3. 搜索框输入“openpose”  
4. 安装“sd-webui-openpose-editor”  
5. 切换到“已安装”页面  
6. 点击“应用更改并重载前端”  

**使用方法：**  
回到ControlNet面板，点击预处理图像旁边的“编辑”按钮，即可调整火柴人节点位置。如果编辑界面是空白的，先点一下预处理后的图片再编辑。

鼠标悬停在圆形节点上可拖动位置，调整完成后点击左上角的“发送姿势到ControlNet”。例如把腿部节点拉长，就能生成大长腿美女。

### 6. 小结

识别人体姿势共有五个预处理器。在选择预处理器时，我有一些个人的小技巧，可以帮你更快找到合适的选项。

---

所有提到的整合包和模型文件，我都已经整理好并放在网盘，下载链接在文章末尾。希望这份整理对你有所帮助！

手指老画崩？先看原图手部骨架够不够干净。够干净就直接套用手指预处理器；要是检测出的手指线条乱成一团，手动调整也搞不定，那就只提取身体姿势，不然生成出来的照片手指会更乱。想精准控制表情，最适合用在近景特写，这样识别出来的面部表情才比较准确。

1687181188875.png

六、线条约束

本节介绍五款线稿提取模型：lineart、canny、softedge、scribble、mlsd。它们的作用是把图片转成线稿，再基于线稿生成新照片。

1687178260741.png

1.lineart

lineart 是专门提取线稿的模型，支持针对不同图片类型做差异化处理。选中 Lineart 后，预处理器和模型会自动切换。

1686762481836.png

打开预处理器面板，可看到不同模型对应不同图像风格：

动漫：lineart_anime 或 lineart_anime_denoise  
素描：lineart_coarse  
写实：lineart_realistic  
黑白线稿：lineart_standard  

1686762729448.png

01.动漫图

先把动漫图的线稿提取出来，再重新上色。

90312b8c916feae44fe00b6a01f021c4.jpg

00036-3254920296-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_1girl, detailed facial features,Gray hair, black suit.png

处理动漫图时记得先切到二次元大模型。关键词可以先加画质词，再描述图中内容。另外，图片分辨率要跟原图比例一致，否则会被自动裁剪放大。

ControlNet 参数：预处理器 lineart_anime 或 lineart_anime_denoise，模型 lineart

1686826489667.png

对比 lineart_anime 和 lineart_anime_denoise 的处理效果，喜欢哪个用哪个。

lineart_anime  
tmpw1h4cfze.png  
tmp_kpx_lcl.png  

lineart_anime_denoise  
tmpe4v0zn0r.png  
tmp_tdguq4o.png  

02.素描图

0174085e7be486a8012165184c996e.jpg@1280w_1l_2o_100sh.jpg  

tmpputxvizq.png  

ControlNet 参数：预处理器 lineart_coarse，模型 lineart  

1686826771887.png  

03.写实图

上传自己的照片，提取线稿，生成二次元头像。

00022-1858623404-_lora_cuteGirlMix4_v10_0.6_, _lora_koreanDollLikeness_v10_0.2_,  _lora_taiwanDollLikeness_v10_0.3_,_The best quality, ultra-high.png  

00037-1948097940-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_1girl, detailed facial features,Cartoon characters,_.png  

想做二次元照片，一定要先换合适的大模型。

ControlNet 参数：预处理器 lineart_realistic，模型 lineart  

真人转二次元时，五官比例容易对不上，这时候适当降低 ControlNet 权重。

1686827949980.png  

也可以把真实照片转成真实照片，生成长相很像的人。

e27c214056fc4faad750a3bed924318.jpg  

00054-2412531247-The highest quality, masterpieces,1girl,Shirt, black bow tie,smile, _lora_mix4_0.3_,Palm toward the audience,.png  

04.黑白线稿

326152.jpeg  

00031-2836295605-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_A girl, cartoon character, long hair girl, straw hat,.png  

00051-424564420-The best quality, masterpieces, extreme detail, 8K,_1girl, flower, solo, smile, bouquet, long hair, holding, dress, field, looki.png  

ControlNet 参数：预处理器 lineart_standard，模型 lineart  

1686828634246.png  

2.canny

canny 能捕捉画面中最多的线条，照片还原度最高，但更适合二次元图像。

tmph4_9o2ts.png  

01567-587341191-The highest quality, masterpieces,Maximum picture quality,_1girl, flower,  solo, smile, bouquet, long hair, holding, dress, fiel.png  

ControlNet 参数：预处理器 canny，模型 canny  

1687098512700.png  

tmpru7smxvj.png  

tmpt5s3emzw.png  

3.softedge

softedge 只能识别大概轮廓，线条较为柔和，给 SD 发挥空间更大。

tmp3r8r0xmg.png  

00048-3361229528-The best quality, masterpieces, extreme detail, 8K,_1girl, flower, solo, smile, bouquet, long hair, holding, dress, field, looki.png  

ControlNet 参数：预处理器 softedge_pidient，模型 softedge  

1687010055202.png  

tmpn9oidv_2.png  

tmp4fifj5jj.png  

4.mlsd

mlsd 只能识别直线，适合用于房屋设计。

01e9675c3fecd4a801203d223048ad.jpg@2o.jpg  

00042-1913629522-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_a living room,Fresh and simple style.png  

ControlNet 参数：预处理器 mlsd，模型 mlsd  

1686980475153.png  

预处理结果只有直线，绿色植物和瓶子这类有弧度的线条会被忽略。

tmp96os5b60.png  

5.scribble

这个功能跟图生图里的涂鸦差不多，把随手画的涂鸦放进去，输入关键词就能得到同样线条的照片。

2d8981669f63946315ee973313730f1.jpg  

00055-2733126774-The highest quality, masterpieces,The pyramids.png  

ControlNet 参数：预处理器 invert，模型 scribble  

1687094034159.png  

6.小结

线稿模型不少，选不准时可以参考我的选择：

1.想最大程度还原原图：canny  
2.只想控制构图，给 SD 更多发挥空间：softedge  
3.真人照、素描图：lineart  
4.建筑装修：mlsd  

七、空间深度约束——depth

depth 可以较好复刻房屋线条，物品距离镜头的前后顺序也很清楚。

R-C (3).jpg  

01306-1443250313-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_living.png  

ControlNet 参数：预处理器 depth_leres++，模型 depth  

1687094568303.png  

八、物品种类约束——seg

seg 会用不同颜色代表图中不同物体。

01e9675c3fecd4a801203d223048ad.jpg@2o.jpg  

00052-1112038970-The best quality, masterpieces, extreme detail, 8K,_living room.png  

ControlNet 参数：预处理器 seg_ofade20k，模型 seg  

1687011515369.png  

可以把 seg 色块图下载下来，在 PS 或其他修图软件里修改物体颜色，SD 就会根据颜色生成特定内容。网盘文档里列出了不同颜色对应的物品。

tmpi307kezb.png  

1687180527020.png  

小结

到这里，建筑物装修已有三种模型：

1.只还原整体结构：mlsd  
2.还原物品前后关系：depth  
3.较好还原原图物品，想自己后期编辑色块、改变室内装修结构：seg  

depth 和 seg 不只用于建筑，也能用在人物照片上。

九、风格约束

本节介绍 shuffle、reference、normal、t2ia 四个模型。

1687275474295.png  

1.shuffle

把其他图片的画风迁移到自己的照片上。下面第一张是原图，其他三张分别是水墨画、油画、赛博朋克风格迁移来的效果。

01579-2875660547-The highest quality, masterpieces,Maximum picture quality,_A girl,shirt_.png  

01587-2875660547-The highest quality, masterpieces,Maximum picture quality,_A girl,shirt_.png  

01589-2875660547-The highest quality, masterpieces,Maximum picture quality,_A girl,shirt_.png  

01590-2875660547-The highest quality, masterpieces,Maximum picture quality,_A girl,shirt_.png  

先用大模型和关键词生成喜欢的图片，固定随机数种子。然后打开 ControlNet，把别的照片画风迁移过来。

ControlNet 参数：预处理器 shuffle，模型 shuffle  

shuffle 可能会影响原图形状，可以调整“引导介入时机”，设在 0.2~0.3 左右。先生成大体形状，再改画风；或者用两个 ControlNet，一个固定线稿，一个负责画风。

1687102053620.png  

2.reference

能很好还原原图角色。

01.让照片动起来

让坐着的小狗跑起来。

00044-4012240820-The best quality, masterpieces, extreme detail, 8K,_A dog is on the grass_.png  

01613-286919091-Highest quality, masterpieces, HD quality,A dog was running happily on the grass.png  

选写实大模型，关键词输入：一只狗在草地上快乐地奔跑。

1687104751397.png  

ControlNet 参数：预处理器 reference，不用模型  

1687104627576.png  

02.还原角色

给 SD 一张人物角色图，它会根据五官、发型还原人物。

R-C (13).jpg  

01630-726555225-Highest quality, masterpieces, HD quality,1girl,white dress，White headband.png  

操作方法同上。关键词还可以加情绪描述，或者不同服装发型。

00059-2667590617-Highest quality, masterpieces, HD quality,1girl,sad.png  

01640-3581887445-Highest quality, masterpieces, HD quality,1girl,(white dress_1.3).png  

3.Normal

这个模型能参考原图明暗关系，还原原图姿势。

efaf81ffa6ddbb4f850e48cae406fac.jpg  

01771-2589305715-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_1girl, solo, blurry background, braid, twin braids, l.png  

ControlNet 参数：预处理器 normal_bae，模型 normalbae  

1687270653823.png  

4.t2ia

t2ia 比较特殊，不同的预处理器对应不同模型。它主要有 3 个功能：

1.把原图颜色模糊成马赛克再重新生成  
2.提取素描线稿生成真人照片（效果一般，直接用 lineart 即可）  
3.参考原图风格，生成相似风格照片  

参考原图颜色，把原图模糊成马赛克，再生成图片。

R-C (11).jpg  

00065-2501951399-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_1girl, upper body_.png  

ControlNet 参数：预处理器 t2ia_color_grid，模型 t2iadapter_color  

1687273809996.png  

十、重绘——inpaint

和图生图里的局部重绘差不多，但 inpaint 能让重绘部分跟原图融合得更好。

1.消除图片信息

v2-05f58dfdb66d3c426a0798d543b5166d_r.jpg  

01678-1729864338-Highest quality, masterpieces, HD quality,_no humans, sky, scenery, outdoors, tree, day, cloud, blue sky, autumn, autumn leaves,.png  

01683-3154718190-Highest quality, masterpieces, HD quality,_no humans, sky, scenery, outdoors, tree, day, cloud, blue sky,.png  

关键词填背景描述词。

ControlNet 参数：预处理器 inpaint_global_harmonious，模型 inpaint  

inpaint_global_harmonious 是整张图重绘，融合好但色调会变。inpaint_only 只重绘涂黑的地方。为了重绘后更像原图，把控制权重拉满。

1687110192189.png  

图生图局部重绘的效果不如 inpaint。这张是跑了十几张后选的比较好的一张。

00221-1544648945-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_sky, outdoors, day, no humans, cloud, tree, blue sky,.png  

2.给人物换衣服

00004-748698806-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_1girl,solo,(detailed facial features),detailed eyes a.png  

00062-2663183270-Highest quality, masterpieces, HD quality,_ (Hanfu_1.1), exquisite dress, _lora_songStyle9_0.6_.png  

操作同上，只是关键词描述不同。

十一、特效——ip2p

给照片加特效。这个功能目前实际用处不多，只能拿来玩玩，比如让房子变成冬天、让房子着火。

019afd5c80a928a80120af9a799fcc.jpg@1280w_1l_2o_100sh.jpg  

00039-4041113274-make it winter.png  

00040-3289544379-make it on fire.png  

关键词比较特殊，需要输入：make it.... （让它变成...）。比如变冬天，就输入 make it winter。

ControlNet 参数：预处理器无，模型 ip2p

十二、Tile模型：图片细节强化指南

Tile模型的应用场景其实非常丰富，下面给大家梳理几种常见用法。

一、修复画质
这是最常见的玩法。在ControlNet里设置时，预处理器用tile_resample，对应模型则是tile。

比如一张“狗在草地上”的图片，经过处理后，画面质感会明显提升。

dog64.png
00044-4012240820-The best quality, masterpieces, extreme detail, 8K,_A dog is on the grass_.png

不过，用它来修复真人照片，效果未必理想。

原因在于，Tile的工作方式是先简化原图里的部分细节，再由模型重新填充。Stable Diffusion自行补上的细节，可能会让最终结果与原图差距较大，甚至失去原有的真实感。

OIP-C (2).jpg
00057-143102389-The highest quality, masterpieces,Maximum picture quality,_1girl, solo, blonde hair, lips, simple background, brown hair, realis.png

二、涂鸦改造
另一种有趣的玩法是“涂鸦”。你可以把自己手绘的草图，交给Stable Diffusion进行AI加工。

452c2e5458f571d7f2271a79cc5b59d.jpg
01359-1600348205-The best quality, ultra-high definition, masterpieces, extreme detail, 8K,_1girl, solo, dress, brown hair, white background, sim.png

三、真人转动漫
Tile也能帮你把真实人物转换成动漫风格。

3132a30dbecfc7cb8ebe7e62b9655c4.jpg
01385-3036143471-The best quality, masterpieces, extreme detail, 8K,_1boy.png

四、动漫转真人
反过来，也可以把动漫角色还原成真人照片。

R-C (13).jpg
00045-125665670-The best quality, masterpieces, extreme detail, 8K,_hand,fingers.png

R-C (14).jpg
00046-3584416629-The best quality, masterpieces, extreme detail, 8K,_1girl, black hair, long hair, flower, dress, water, petals, solo, hair ornam.png

十七、结尾

这篇文章配套的是一张ControlNet思维导图，希望能帮你更清晰地梳理它的功能和用途。

现在很多人用Stable Diffusion，本质上还在“抽卡”。ControlNet的作用，是帮我们提高出图成功的概率，但并不代表只要用了它，就一定能得到满意的作品。模型、关键词和参数，依然得反复打磨试验。

不过AI技术一直在迭代升级，未来会出更多新模型、新技术。我们有理由期待，AI绘画最终能做到：出图与脑海中想象的画面完全一致。

你要是对AI感兴趣，不妨关注我的👸号“XXXAI”，也欢迎转发给身边想钻研AI技术的朋友。里面有我过去写过的全部文章，后面也会继续分享实用的AI教程。

我是XXX，擅长用大白话讲清楚，分享可以直接上手的实操干货。咱们下篇文章见！

网盘链接：https://pan.baidu.com/s/1EFXv7dgWu2vIH86gwSpfkQ?pwd=4dxj

提取码：4dxj

XXXAI账号简介：https://ry5hwpuf7b.feishu.cn/wiki/space/7283841978071072772?ccm_open_type=lark_wiki_spaceLink