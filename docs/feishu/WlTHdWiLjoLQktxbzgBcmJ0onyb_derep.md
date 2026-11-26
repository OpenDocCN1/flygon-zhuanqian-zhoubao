# ControlNet v1.1 使用全攻略

> 来源：https://rc2h2t247v.feishu.cn/docx/WlTHdWiLjoLQktxbzgBcmJ0onyb

## 一、ControlNet（内控网）到底是什么？

通俗地说，ControlNet 是一款基于扩散架构的控制工具，能够从参考图中提取构图或人体姿态信息。有了它，Stable Diffusion 的使用者能够精准地把握画中元素的位置与外观。

从技术层面看，ControlNet 是专门用来操控 Stable Diffusion 模型的神经网络插件。它可以和任意稳定扩散模型（例如文生图模型）配合使用，兼容性很强。此外，ControlNet 会以多种形态存在，以便适配不同的扩散模型。

## 二、ControlNet 安装与更新教程

安装 ControlNet

项目仓库：https://github.com/lllyasviel/ControlNet  
WebUI 扩展插件：https://github.com/Mikubill/sd-webui-controlnet#examples  
模型文件下载：https://huggingface.co/lllyasviel/ControlNet/tree/main/models  
B 站教程（Nenly同学）：百度网盘 https://pan.baidu.com/s/10rzgzIjzad7AKmj-w8zO_w?pwd=nely  

更新 ControlNet

途径一：直接在 Web UI 内更新  
途径二：使用命令行终端执行更新指令  

验证安装是否完整：点击右侧的展开符号，打开 ControlNet 控制面板。若能看到完整的控制滑块区域和图片上传区域，则说明扩展已正确安装。

![](img/f7549774b67fc1c8164d861840ffcb0e.png)

![](img/a999a727dcd5d514f0ba436c87002131.png)

## 三、ControlNet 各功能的使用方法

### （1）预处理器与控制模型

使用 ControlNet 的第一步是挑选预处理器。建议开启预览，这样可以直观看到前置处理器的作用。

前置处理完成后，原始图像会被丢弃，ControlNet 只会使用处理后的图像。

如何开启预览：

1. 勾选 **Allow Preview**（允许预览），也可以选择 Pixel Perfect。
2. ControlNet 会依据文生图中设定的图片高度和宽度生成前置处理图像。
3. 点击预处理器下拉菜单旁边的爆炸图标。

![](img/60771eec6cf689d236f7678c2b21c2e8.png)

部分控制模型可能会过度干预画面。若发现色彩异常或伪影，请适当降低控制权重。

### （2）如何挑选正确模型

选定预处理器之后，必须匹配对应的模型文件。

在 v1.1 版本里，判断使用哪个模型很简单：只需选择与预处理器名称具有相同前缀的模型即可。

![](img/bc2d80bc00aacb2a76f64bf6d7c9053c.png)

### （3）OpenPose 姿态检测

OpenPose 用来侦测人体关键点，例如头部、肩膀、手部等位置。

它非常适合复制人体姿态，而不需要复制服装、发型和背景等其他细节。

OpenPose 预处理器提供多个版本：

+   **OpenPose**: 眼睛、鼻子、脖子、肩膀、肘部、手腕、膝盖、脚踝。
+   **OpenPose_face**: OpenPose + 面部细节
+   **OpenPose_hand**: OpenPose + 手和手指
+   OpenPose_faceonly: 仅面部细节
+   **OpenPose_full**: 以上全部

注意：

所有 OpenPose 前置处理器都需要与 ControlNet 模型下拉列表中的 openpose 模型配合使用。

生成骨架图后，可以直接依据骨架结构进行作画，无需重复导入；骨架图通常无法保存下载，因此首张合成图可能无法下载；OpenPose 骨架图与二次元模型搭配时需留意画面比例（通常与真人模型一起使用效果最好）。

#### OpenPose 基础版

OpenPose 是基础预处理器，可侦测眼睛、鼻子、颈部、肩部、肘部、腕部、膝盖和脚踝的位置。

如图所示：

![](img/ed568374b66b042f93b96a486b7e8bee.png)

![](img/d94c33e7c8c4be622fcef557dd5d5e0e.png)

#### OpenPose_face 面部增强版

OpenPose_face 执行 OpenPose 处理器的全部操作，还会检测其他面部细节。

它适合复制面部表情。

![](img/0d9bd8cfd109e21846d0cb5f59902f92.png)

![](img/ad7e9edbe86e1edde09c16dfef38e0be.png)

示例图像：

#### OpenPose_faceonly 仅人脸模式

OpenPose_faceonly 只侦测人脸，不检测其他关键点。如果只想复制面部而不是其他关键点，这个选项很有用。

![](img/a87e3725d321a8630c270fc386f30495.png)

![](img/629ab845da67f3678d5a4fea035bc442.png)

示例图像：

#### OpenPose_hand 手部增强版

OpenPose_hand 会把关键点检测为 OpenPose 以及手和手指。

![](img/2d464a15b36c1e0626b11634a21a5e63.png)

![](img/ecbf9fb7cb395baaa5d92e7739a2baaa.png)

示例图像：

#### OpenPose_full 全功能版

OpenPose full 检测 OpenPose 面部和 OpenPose 手所做的一切。

![](img/41fe14a0f8546552289670b2584eb369.png)

![](img/f8c016f02a91c7b67862221b81ac271c.png)

示例图像：

#### Tile resample 瓷砖重采样

Tile resample 模型用于向图像添加细节。它通常与放大器一起使用以同时放大图像。

#### Reference 参考图像

Reference 是一组新的预处理器，可以生成与参考图像相似的图像。图像仍会受到稳定扩散模型和提示词的影响。

参考预处理器不使用控制模型。你只需要选择预处理器而不是模型。（实际上，模型下拉菜单将在选择参考预处理器后隐藏。）

共有 3 个参考预处理器（多选一）：

1. [**Reference adain**](https://github.com/Mikubill/sd-webui-controlnet/discussions/1280)：参考 adain，通过自适应实例规范化进行样式转换。（论文）

2. [**Reference only**](https://github.com/Mikubill/sd-webui-controlnet/discussions/1236)：仅参考，将参考图像直接链接到注意力层。

3. Reference adain+attn：参考 adain+attn，上述两者的组合。

下面是一个例子：

![](img/883f2c478a4ca33299baab2371ad8062.png)

使用 CLIP 询问器猜测提示词。

> 一个粉色头发的女人，身着机器人套装，带有科幻、Artgerm、赛博朋克风格、赛博朋克艺术、复古未来主义

> disfigured, ugly, bad, immature

> 毁容的，丑陋的，坏的，不成熟的

模型：Protogen v2.2

[**Reference adain**](https://github.com/Mikubill/sd-webui-controlnet/discussions/1280)

![](img/446e35210533a34ee3b676a61280b666.png)

##### Reference only

![](img/3333b4ae32e9cbc795953828493f33c1.png)

##### Reference adain

结论：目前来说三者差异不大。

### Canny 边缘检测

Canny 边缘检测器是一种通用的老式边缘检测器。它提取图像的轮廓。

它适合保留原始图像的构图。

适用场景：

1. 与 Depth 生成的图像相比，线条性更好、更不容易变形；
2. 主要适合将相关字体嵌入不同背景中；（如果效果不明显可以尝试调整上下阈值）
3. 线稿上色（如果是黑白色稿底的需选用“”Invert”反转器）
4. Canny 预处理器可与相关模型组合使用（基于动漫风格的线稿实现上色处理的预处理器与模型组合）

局限性：

1. 线条不宜过多，会导致画面凌乱；

示例图：

![](img/8f5e772539c150748586adb5c864f936.png)

![](img/cc98f4f7b3c6452f54cc204d156345ce.png)

生成的图像将遵循轮廓。

### Holistically-Nested-Edge Detection（整体边缘线条检测）-HED

别名：Soft Edge（柔和边缘）

与 Canny 对细节的整体掌控相比，HED 更侧重于保留图形的大致轮廓；整体融合效果比 Canny 稍好。

预处理器型号：

Softedge_hed  
Softedge_hedsafe  
Softedge_pidinet  
Softedge_pisafe  

特点：

带 hed 的型号质量高于 pid 系列，带 safe 的型号整体精细化程度更高；带 safe 的型号会让电脑的显存和处理时间要求更高。

### Depth 深度图

深度预处理器会根据参考图像推测深度信息。

适用场景：

1. 还原场景描绘，尤其是富有多层次的空间图形；
2. 距离越近越白，越远阴影越深；

局限性：

人物和背景间的深度差异会限制人物形象的发挥空间；

+   **Depth Midas**: [A classic depth estimator.](https://stable-diffusion-art.com/depth-to-image/) Also used in the Official v2 depth-to-image model.

Depth Midas：经典深度估计器。也用于 Official v2 depth-to-image 模型。

+   **Depth Leres**: More details but also tend to render background.

Depth Leres：细节更多，但也容易渲染背景。

+   **Depth Leres++**: Even more details.

Depth Leres++：细节更丰富。

+   **Zoe**: The level of detail sits between Midas and Leres.

Zoe：细节程度介于 Midas 和 Leres 之间。

参考图片：

![](img/8d5ae599c47803759e51d72aeb54fd63.png)

![](img/769e37fa5376068a34b2e9e59d27e8b6.png)

提示与否定提示：

> a woman retrofuturism 女人复古未来主义

> disfigured, ugly, bad, immature

> 毁容的，丑陋的，坏的，不成熟的

您可以看到生成的图像遵循深度图 (Zoe)。与更详细的Leres++对比：

![](img/47ca5be3eef6fe6a63128eb282a7a008.png)

![](img/0eec5e7821c6dac9fa21de31f78c11fe.png)

### Line Art 线条艺术

Line Art 会渲染图像轮廓，试图把它转化为简单的线稿。

常见的线条艺术预处理器：

**Line art anime**: Anime-style lines（动漫风格线条）

Line art anime denoise: Anime-style lines with fewer details.（动漫风格线条，细节较少）

Line art realistic: Realistic-style lines.（写实风格线条）

**Line art coarse**: Realistic-style lines with heavier weight.（写实风格粗线）

需搭配 **lineart** 控制模型使用。

下方示例图是在控制权重设为 0.7 时生成的。

#### Line Art Anime 动漫线条

![](img/6dded2d2900959f7bc1771f7288d5565.png)

![](img/33e89b989a7131762c8905a62925c617.png)

#### Line Art Anime Denoise 动漫线条降噪

![](img/b994ccb9f1176442967299815d9e9d19.png)

![](img/d9b74509fdf91ffea25998ac50526cef.png)

#### Line Art Realistic 写实线条

![](img/3e6031c1a0c082a21c80e3ef6691a88f.png)

![](img/1bd7fd2a0fd3d4df7d62a34a733734fe.png)

#### Line Art Coarse 粗线条艺术

![](img/68da035b261ff194f90a8f20412d79d1.png)

![](img/1344a0341fb6752fac4c6cf9c2c17fc5.png)

### MLSD ：

M-LSD（Mobile Line Segment Detection）是直线检测器。它对于提取具有直边的轮廓非常有用，例如室内设计、建筑物、街景、相框和纸张边缘。（曲线将被忽略）

![](img/48109882e7b8d58aa2a130c423e50c1b.png)

![](img/b4411d06e707b257a479e47b31c509cb.png)

### Normal maps 法线贴图

法线贴图指定表面的方向。对于 ControlNet，它是一个图像，指定每个像素所在表面的方向。

图像像素代表表面所面对的方向，而不是颜色值。

法线贴图的使用类似于深度贴图。它们用于传输参考图像的 3D 合成。

Normal map preprocessors:

法线贴图预处理器：

+   **Normal Midas: **[Estim](https://github.com/isl-org/MiDaS)ate the normal map from the Midas depth map.

Normal Midas：从 Midas 深度图估计法线图。

+   **Normal Bae**: Estimate the normal map using the normal uncertainty method proposed by Bae et al.

Normal Bae：使用Bae等人提出的法线不确定性方法估计法线图。

Normal Midas ：

与 Midas 深度贴图一样，Midas 法线贴图非常适合将主体与背景隔离开来。

![](img/5cb027799c725fdd0d59e255bdbf2dd1.png)

![](img/78b6914b19ecc46980c86bdcb8aa7572.png)

#### Normal Bae

法线贴图倾向于在背景和前景中渲染细节。

![](img/59ddeda208b7961cd9c78f3512377c87.png)

![](img/9d4c59582eaa6f0d4230e245a3a97aa6.png)

### Scribbles 涂鸦

涂鸦预处理器将图片变成涂鸦，就像手绘的一样。

# ControlNet 预处理器与界面实操指南

## 涂鸦边缘检测三选一

想让 AI 按照你的草图走，ControlNet 提供了三款涂鸦类预处理器，它们都适配涂鸦控制模型，但各有侧重：

**Scribble HED（整体嵌套边缘检测）**
这款工具能像人类画手一样勾勒轮廓。ControlNet 作者指出，它非常适合用于图像改色与构图重构。

**Scribble Pidinet（像素差网络）**
Pidinet 捕捉弧线和直线边缘，输出效果与 HED 相近，但线条更加利落，细节更为精简。如果你要描绘没有复杂纹理的电路板轮廓，它是不错的选择。

**Scribble xDoG（高斯扩展差分）**
xDoG 是另一种边缘检测技术。使用时，记得反复调整阈值并查看预处理输出，这样才能找到最合适的线条效果。

#### Scribble HED
HED 生成的涂鸦线条偏粗糙。
![](img/2cdf3ea51e5e5ef50f76e945538b0245.png)
![](img/46c05b43ad55d70a21322cbef10a97a5.png)

#### Scribble Pidinet
Pidinet 通常输出粗线条，细节极少，适合复刻缺乏精细纹理的电路板外形。
![](img/60ca60376290b244dd1a7727656f4e7e.png)
![](img/93f5f3c1aef6733854ce506ec1bf1934.png)

#### Scribble xDoG
通过修改 XDoG 阈值，你可以灵活控制细节量，让这款预处理器成为制作涂鸦时的多功能助手。
![](img/51835d078680c33eb6946694d2768f9f.png)
![](img/5984535dfc138646f9264ac3e146a398.png)

## 图像分割预处理器

分割预处理器的作用，是给参考图里的各类物体打上类别标签。下面是一个运行中的分段示例：
![](img/511ea0a096416a5094a9eb0aea31cd84.png)
![](img/af759bd03ae21015389e8f4efe973339.png)

楼房、天空、树木、行人、人行道等，都会被填上各自预设的颜色。ufade20k 和 ofade20k 的对象类别与对应颜色，可以在配色表里查到。

### 有几个细分选项

+   **ufade20k**：基于 ADE20K 数据集训练的 UniFormer (uf) 分割模型。
+   **ofade20k**：基于 ADE20k 数据集训练的 OneFormer (of) 分割模型。
+   **ofcoco**：基于 COCO 数据集训练的 OneFormer 分割模型。

需要留意，ADE20k 和 COCO 的调色板并不相同。

你可以利用分割预处理器，把参考图中物体的位置和形状迁移到新图中。下面是用相同提示词和随机种子运行的示例：

> Futuristic city, tree, buildings, cyberpunk

UniFormer ADE20k (ufade20k)

在此案例中，UniFormer 对所有物体的标注都很精准。
![](img/2a6466b431bc9f47fb0c7e0c642bda98.png)
![](img/31f315fc3fb33567e635db96f93ea197.png)

**小结：** 图像分割是一项强大的技术。你可以进一步编辑分割图，把物体放到精确位置，记得搭配 ADE20k 的配色表使用。

#### OneFormer ADE20k (ofade20k)
OneFormer 在这里分割图有些杂乱，但不会影响最终成片效果。
![](img/f2429aa086eda7344b0e9995b7fd3eb7.png)
![](img/4f41087c23d766ad3daed368ce7b49b9.png)

#### OneFormer COCO (ofcoco)
OneFormer COCO 的表现与之类似，不过偶尔会出现标签错误。
![](img/dcd72fe64deb0a2d511a69e58b69430c.png)
![](img/9193cf8d6e7220346530bc049b290426.png)

## Shuffle 随机重排模块

Shuffle 预处理器会打乱输入图像，让我们看看它的实际表现。配合 Shuffle 控制模型使用，可以把参考图的配色方案迁移到新作品中。
![](img/cf864f186a2824c4bfd58a2cb151442d.png)

输入图像：
![](img/6a91468d07af63d9570333177cefe7fc.png)

**Shuffle 预处理器**：

跟其他预处理器不同，Shuffle 具备随机性，其结果受随机种子值影响。你可以单独启用 Shuffle 控制模型，也可以和 Shuffle 预处理器搭配使用。

（1）下图同时使用了 ControlNet Shuffle 预处理器和 Shuffle 模型（提示词与上一节相同）。生成结果大致沿用参考图的配色。
![](img/6dcfa425cc0f409a2f9e93be513d8e35.png)

（2）下图只启用了 ControlNet Shuffle 模型，未加载预处理器。构图会更靠近原作，配色仍带有“洗牌”特征。
![](img/b0cd84803764169c90e2dbf318643195.png)

作为对比，下图是在不使用 ControlNet 的情况下，用相同提示词生成的。配色方案与参考图完全不同。
![](img/c21917479df963563943963152e3bcfe.png)

## 色块网格 T2I 适配器

彩色网格 T2I 适配器预处理器会把参考图缩小 64 倍，再放大回原始尺寸，最终形成由局部平均颜色组成的网格色块。

原始参考图像：
![](img/5e195c1f2a02c02bdacac0830612bbc6.png)

使用 t2ia_color_grid 预处理后：
![](img/c531069c00d70e741d64a823221fbb45.png)

接着，你可以将预处理图与 T2I 颜色适配器控制模型（t2iadapter_color）一起使用。生成的图像会在空间上大致遵循参考配色。

现代客厅示例：
![](img/bee179ad3c03bd95a43f70429f1d8723.png)

如果想让结果更贴近参考配色，可以适当提高 ControlNet 权重。当然，你也可以选择不启用任何预处理器（None），其效果和图生图（img2img）很接近。

## CLIP 视觉风格 T2I 适配器

t2ia_style_clipvision 会把参考图转化为 CLIP 视觉嵌入向量，里面蕴含图像内容和风格的丰富信息。使用时，需要搭配 t2iadapter_style_XXXX 控制模型。

下面看一个风格迁移示例：

参考图片：
![](img/4e041313b614888f056700b844f83017.png)

T2I 适配器 – CLIP 视觉：

> sci-fi girl 科幻女孩

![](img/042ef7344ca29a40a778d74623fe46e4.png)
![](img/4a4ba91028160d646ffe5a173d50562d.png)

若关闭 ControlNet，使用相同提示词会生成如下结果：
![](img/92fee7ab53703cfb19a68b61603ca076.png)

这一功能与引用 ControlNet 很像，但 T2IA CLIP 视觉的表现更出色。

## ControlNet 重绘修复模块

ControlNet 修复允许你在重绘时使用较高的去噪强度，产生较大变动，同时不破坏与全图的一致性。

下面以一张真实人物照片为例，使用的模型是 HenmixReal v4：

> photo of young woman, highlight hair, sitting outside restaurant, wearing dress, rim lighting, studio lighting, looking at the camera, dslr, ultra quality, sharp focus, tack sharp, dof, film grain, Fujifilm XT3, crystal clear, 8K UHD, highly detailed glossy eyes, high detailed skin, skin pores

> 年轻女子的照片，突出头发，坐在餐厅外面，穿着裙子，边缘照明，工作室照明，看着相机，数码单反相机，超高品质，清晰对焦，粘性锐利，自由度，胶片颗粒，Fujifilm XT3，晶莹剔透，8K UHD , 高度详细的有光泽的眼睛, 高度详细的皮肤, 皮肤毛孔

否定提示词：

> disfigured, ugly, bad, immature, cartoon, anime, 3d, painting, b&w

> 毁容，丑陋，糟糕，不成熟，卡通，动漫，3d，绘画，黑白

假设你有一张图片，只想通过重绘重新生成脸部：
![](img/770e2d185faec383e3cde10a9fdba9bb.png)

如果单纯用高去噪强度（> 0.4）来重绘面部，可能会导致全局不一致。下面是重绘强度设为 1 时的未处理效果：
![](img/fb12f49345900b79be9672c1761343c2.png)
![](img/75568200123c0ffad2564832a2879685.png)

ControlNet 修复正好能解决这类问题。

使用步骤如下。建议和生成原图时使用同一个模型。

1. 在 txt2img 页面生成图片后，点击“发送至重绘”，进入 Img2img 页面的 Inpaint 选项卡。
1. 用画笔工具在需要重绘的区域画上蒙版。不熟悉的话，可以参考新手重绘教程。
![](img/b6443578282a96c82a8f12f7615173d3.png)
1. 把“重绘区域”设为仅遮罩（也可以选全图）。
1. 将去噪强度设为 1。（没有 ControlNet 时，通常不会把它调这么高。）
1. 在 ControlNet 板块填写以下参数，无需上传参考图片。

启用：是

**预处理器**：Inpainting_global_harmonious

**模型**：ControlNet

![](img/67be3b1a63047f70f6fb673c3c5a50b1.png)

1. 点击生成开始重绘。

现在，你得到了一张与全图风格一致的新面孔，即便在最大去噪强度（1）下依然保持协调：
![](img/5f58aaeced22fd44c0253a917db0b40e.png)
![](img/732e3ccbff79cb3b1051f529e74f099f.png)

## 四、ControlNet 控制面板详解

### 输入控制模块
![](img/075ff337a6623d8c9ded22686a21739f.png)

图像画布：你可以把输入图拖到这里，或者点击画布并通过文件浏览器挑选文件。输入图会被下拉菜单中选定的预处理器处理，生成一张控制图。

**新建画布图标**：新建一块白色画布，而不是上传参考图，适合直接绘制涂鸦。

**拍照图标**：用设备相机拍照并当作输入图，需要先允许浏览器访问相机。

### 模型选择面板
![](img/e13b01eb3cf3133ef360dbe9793ca7be.png)

**启用**：是否打开 ControlNet。（务必开启，否则 ControlNet 无法使用！）

**低显存模式**：适用于显存低于 8GB 的显卡，属实验性功能。请检查是否显存不足，或想批量处理更多图片时使用。

**允许预览**：勾选后会在参考图旁开启预览窗口，建议开启。可以用预处理器下拉菜单旁的爆炸图标查看预处理效果。

**预处理器**：也叫标注器，用于对输入图做预处理，例如边缘、深度、法线贴图检测。选 None 表示直接把输入图当控制图。

**模型**：你要使用的 ControlNet 模型。通常和预处理器对应，与 AUTOMATIC1111 界面顶部选定的 Stable Diffusion 模型共同工作。

### 控制权重
在预处理器和模型下拉菜单下方，有三个滑块分别控制：控制权重、起始控制步数、结束控制步数。
![](img/6c5b1f2bc9f4d9cb65a685ff900ede76.png)

下图是一名坐姿女生的图像：
![](img/164b0722a4adb7f75ded65e4f293b2ce.png)

但在提示词里，我会要求生成一个站立的女人：

> full body, a young female, highlights in hair, standing outside restaurant, blue eyes, wearing a dress, side light

> 全身，年轻女性，头发上的亮点，站在餐厅外，蓝眼睛，穿着裙子，侧光

**权重**：控制图相对提示词的强调程度。它类似于提示词里的关键词权重，只是作用对象是控制图。

下图使用 ControlNet OpenPose 预处理器和 OpenPose 模型生成：
![](img/77d57803ae0020cfc40180a2d417aa5a.png)

权重 1
![](img/61242f328518131326adaba7801f1c58.png)

权重 0.3
![](img/a174db0ff9f91da5d4193da221ba1a8d.png)

权重 1
![](img/f5821b96f28917d10cbb87bbd3d878e5.png)

权重 0.1

从图中可见，ControlNet 权重决定生成图在多大程度上服从控制图。权重越低，ControlNet 对控制图的约束就越弱。

把起始步数固定为 0，然后改变结束控制步数，看看会发生什么：
![](img/753ae70ae58fe0ca682c5e48b9aa2ced.png)

结束控制步数 1
![](img/66b830e8ea89da0d7b6c23ab083296ab.png)

结束控制步数 0.2
![](img/668fb55113a86bdc3af5138370510567.png)

结束控制步数 0.3
![](img/c55677b08699c7f080d1438edf5d316f.png)

结束控制步数 0.1

因为采样器在首步就去除了大部分噪声并从潜在空间随机张量开始，全局构图在第一步就已经确定。所以哪怕只把 ControlNet 应用到 20% 的步数，姿势也会在首次采样时就被锁定。

相比之下，修改结束控制步数的影响较小，因为全局构图已经在起始步数中确定。

### 控制方式
![](img/4fe95a0befb64d67f92a9dfca7cf4607.png)

**Balanced**:

# ControlNet 使用全攻略：让 AI 绘画精准听话

## 调节与非调节：ControlNet 的标准运作方式

在采样过程中，ControlNet 既可以作用于受控分支，也可以作用于非受控分支，这便是最常见的运行方式。

## 提示词优先：为什么你的描述比 ControlNet 更有话语权

ControlNet 的作用并非始终如一。在单次采样步骤中，U-Net 会进行 13 次注入，ControlNet 的影响力会在这些注入中逐渐递减。也就是说，随着生成过程推进，你输入的提示词最终会比 ControlNet 拥有更大的决定权。

## 关闭调节时的 ControlNet 策略：CFG 与权重的乘数关系

当你不需要调节时，应该直接关闭 ControlNet。另外，CFG 系数实际上可以被视为 ControlNet 效果强度的乘数，调整它可以间接改变控制力度。

## 尺寸适配模式：输入图与画布不匹配时该怎么办

![](img/1bb7ef84541277f78b255116eaa5a904.png)

当输入图像或控制图的尺寸与目标生成画布不一致时，尺寸适配模式决定了系统如何处理。如果两者的宽高比完全相同，则不必过多纠结这些选项。

为了直观展示，我们假设要生成一张横向构图的图片，而提供的参考图或控制图却是纵向的。

**Just Resize**：独立拉伸控制图的宽和高，使其填满画布。这会改变控制图原有的宽高比。

Just Resize：独立缩放控制图的宽度和高度以适应画布，进而改变其宽高比。

这样一来，画中的人物可能需要身体前倾，才能完整地容纳在画面内。如果你想尝试一些奇特的视觉效果，这个模式非常合适。

![](img/371c25b55c93b4eead0248e1cf84e1ca.png)
![](img/376f5945990c2d8ae56539079ced601e.png)

**Crop and Resize**：让画布内容落在控制图范围内，同时裁剪控制图，使其尺寸与画布一致。

裁剪和调整大小：将图像画布放入控制图范围，并裁剪控制图至与画布尺寸相同。

由于控制图的顶部和底部被裁掉了，画面中的人物也会随之被裁剪。

![](img/25c7d889866ba4693288c7a2bdaf58f8.png)
![](img/6f16690aefcc4c6484dba0783d656949.png)

简而言之，Crop and Resize 既让画布匹配，也对控制图进行了裁剪。

**Resize and fill**：把完整的控制图放进画布，并用空值填充不足的部分，直到控制图与画布尺寸相同。

调整大小和填充：使整个控制图适配图像画布，用空值补全，使其与画布大小一致。

相较于原始输入图，这种模式会在两侧留出更多空白区域。

![](img/3b6d588ace9e55713be4293f75922268.png)
![](img/b7cfa44bd21d6f0b11271ac3c8bc4241.png)

## 双网协作：多个 ControlNet 同时上场

你可以在一次生成中启用多个 ControlNet。常见的组合方式包括 OpenPose 搭配深度图。

这种组合的优势在于：

1. 能有效弥补 OpenPose 因前后遮挡而无法准确捕捉姿态的问题；
2. 能够将人物姿态与背景图像有机结合。

下面以一个实际例子为例。

### （1）OpenPose + 深度图

模型：Protogen v2.2

提示词：

> An astronaut sitting, alien planet
> 一位宇航员坐着，外星球

反向提示词：

> disfigured, deformed, ugly
> 毁容的，畸形的，丑陋的

这组提示词能产生构图各异的图像。

![](img/cb175fc92e12597979e530d68088949f.png)

假设你希望分别控制宇航员和背景的构图，这时就需要启用两个 ControlNet。

首先，选用一张参考图来固定宇航员的姿态。

![](img/a32f750b122f2dd38ac2070b9fd4db05.png)

**ControlNet 0 设置**：

- 启用：是
- 预处理器：OpenPose
- 模型：control_xxxx_openpose
- 尺寸适配模式：调整大小和重新填充（因为原始参考图是纵向的）

![](img/af4d81dde12330f0d43cc93accf21169.png)

接下来，挑选一张图作为背景参考。

![](img/7d0832052331257a3c65a12b8c397bd0.png)

深度模型非常适合这个用途，你可以根据需求选择合适的深度模型及参数来生成深度图。

**ControlNet 1 设置**：

- 启用：是
- 控制权重：0.45
- 预处理器：depth_zeo
- 模型：control_XXXX_depth
- 尺寸适配模式：裁剪和调整大小

![](img/1167f9b00d684725c776d07bd13b48e3.png)

最终效果如下：

![](img/a9352fcffa7d54ef192905e77127e529.png)
![](img/08d27610dc0d0d39e834330a0b877247.png)

### （2）Canny + Depth（线条检测 + 阴影填充）

### （3）OpenPose + HED（在保持大轮廓的同时确保姿态准确性）

## 避坑与优化建议

- 如果某个 ControlNet 没有发挥应有作用，尝试调整它的权重。通常第一个 ControlNet 保持默认权重即可，后面的网络再根据实际效果微调。
- 当参考图与目标图尺寸不一致时，务必留意尺寸适配模式的选择。
- 选用功能互补的 ControlNet 类型，生成效果通常会更好。

---

五、ControlNet 实战应用场景

## 边缘捕捉：Canny 边缘检测实例

ControlNet 会调用额外的输入图像，并利用 Canny 边缘检测器提取轮廓，将包含边缘信息的图像保存为控制图。随后，这张控制图作为文本提示的附加条件输入到 ControlNet 模型中。

![](img/881ce07ee7ce8762638d6501f4bc70dd.png)

从输入图中提取特定信息（此处为边缘）的过程，在学术论文中被称为“注释”，在 ControlNet 扩展里则称为“预处理”。

## 姿态捕捉：OpenPose 人体关键点检测

边缘检测并非图像预处理的唯一选择。OpenPose 是一款快速的人体关键点检测模型，能够提取手部、腿部、头部等关键位置，用于姿态分析。请参考下方示例。

![](img/f6f03564e17baf9af4642cce39503ca2.png)

这是使用 OpenPose 进行姿态检测标注的输入图像。

采用 OpenPose 的 ControlNet 工作流如下：先从输入图中提取关键点并保存为包含关键点坐标的控制图，再将其连同文本提示一起作为额外条件提供给 Stable Diffusion，最终图像会同时依据这两个条件生成。

![](img/69ffa388aa254ff5621435a06753520e.png)

Canny 边缘检测与 OpenPose 有什么不同？

Canny 边缘检测器会提取主体与背景中相似的边缘线，倾向于更忠实地还原场景。例如，跳舞的男性可能被生成成女性，但轮廓和发型会被保留。

OpenPose 只侧重检测人体关键点，比如头部、手臂等位置。生成过程更加自由，但依然会遵循原始姿态。

上述示例中生成了一位左脚朝侧方跳跃的女性，这与原图以及 Canny 边缘示例中的结果不同。原因在于 OpenPose 的关键点检测并未指定脚部的朝向。

## 新手入门：ControlNet 基本操作流程

ControlNet 必须与稳定扩散模型配合使用。

在 Stable Diffusion 的检查点下拉菜单中，选择要与 ControlNet 结合使用的模型。若要使用 v1.5 基础模型，请选取 v1-5-pruned-emaonly.ckpt。

![](img/8ad007132d0e1e86554a311b2554730d.png)

进入 txt2image 标签页，编写要给 ControlNet 使用的提示词，也可以添加一条可选的反向提示词。我将使用下面这段提示词。

提示词：

> full-body, a young female, highlights in hair, dancing outside a restaurant, brown eyes, wearing jeans
> 全身，年轻女性，头发发梢有高光，在餐厅外跳舞，棕色眼睛，穿着牛仔裤

反向提示词：

> disfigured, ugly, bad, immature
> 毁容的，丑陋的，糟糕的，不成熟的

设置生成图像的尺寸。我的示例图将使用宽度 512、高度 776。请注意，图像尺寸是在 txt2img 部分设置的，而不是在 ControlNet 部分设置的。

![](img/88d7a2dafdc044ad9b17a326fd668f6e.png)

### ControlNet 面板配置

现在切换到 ControlNet 面板。

首先，将图像上传到图像画布中。

勾选启用复选框。

接着选择预处理器和模型。预处理器就是前面提到的标注器的别称，例如 OpenPose 关键点检测器。我们将选用 openpose 作为预处理器。所选的 ControlNet 模型必须与预处理器匹配。针对 OpenPose，应该选择 control_openpose-fp16 作为模型。

ControlNet 面板应呈现如下状态。

![](img/b2a63836dad86423ab9b29c487092add.png)

就这样。点击生成按钮，即可开始使用 ControlNet 制作图像。

![](img/629aeb34c2d6410bdf182a1818748a66.png)

你会看到生成的图像遵循输入图像的姿态。最后一张图则直接来自预处理步骤，在这里即为检测到的关键点。

完成操作后，取消勾选启用复选框，即可禁用 ControlNet 扩展。

以上就是 ControlNet 的常规使用流程。

## 创意玩法：ControlNet 的多种用途

### 复制人体姿态

ControlNet 最常见的应用场景之一就是复制人体姿态。以往很难精确控制姿态……但现在有了 ControlNet，一切都不同了。

输入图像可以是 Stable Diffusion 生成的图片，也可以是用真实相机拍摄的照片。

### OpenPose 模型设置

要在 AUTOMATIC1111 中使用 ControlNet 传递人体姿态，请按说明启用 ControlNet，并使用如下配置。

预处理器：openpose

模型：control_…._openpose

请确保已勾选启用。

示例：

#### 案例一：从图像复制姿势

作为一个基础示例，让我们复制下图中一位欣赏树叶的女性的姿态。

![](img/44827c0802eb07f3decb93a9ff051ec9.png)

更换不同的模型和提示词，你可以大幅改变画面内容，但姿态会保持不变。

![](img/2dca20e33b3a6e91349087d179c84d53.png)

Dreamlike 写实模型

![](img/10a970e9271f9d338b42f43dbb8fef4f.png)

Dream Sharp 模型

![](img/89fc297a0e9358c7c896431f0271bbae.png)

Anything-V3 模型

![](img/23467ae922a6a24e77e2a295e38ee5d6.png)

Anything-V3 模型

#### 案例二：电影场景重组

你可以把《低俗小说》中经典的舞蹈场景，重新演绎成公园里的瑜伽练习。

![](img/e053da16a4658193ed9bf5d14cf308c4.png)

这里是将 ControlNet 与 DreamShaper 模型结合使用的示例。

![](img/01be31142011a548425a2361dc4db340.png)

提示词：女性在公园外做瑜伽的照片。负面提示词：毁容、丑陋、糟糕、不成熟

下面是使用 Inkpunk Diffusion 模型、相同提示词生成的效果。（你需要在提示词中加入激活关键字 nvinkpunk）

![](img/63063dd2e07f3580c633298bc095a2f3.png)

### 图像风格化

你也可以利用模型来为图像风格化。下面是使用 Anythingv3、DreamShaper 和 OpenJourney 模型，按照提示词“贝多芬的绘画”生成的图像。

### 自定义姿态：Magic Pose 进阶用法

有时你找不到完全符合要求的姿态图片。这时候可以借助 Magic Poser 等软件工具，自定义想要的姿势。

第 1 步：访问 Magic Poser 官网。

![](img/bf64ff3e51777bc095c46c04bafbeed5.png)

第 2 步：移动模型关键点，自定义姿势。

第 3 步：点击预览，对模型进行屏幕截图。你应该会得到类似下面这样的图像。

![](img/8f818f3f4629d007359c1e16b7ed639f.png)

第 4 步：使用 OpenPose ControlNet 模型。选择你偏好的模型和提示词来生成图像。

下面是使用 1.5 模型和 DreamShaper 模型生成的几张图片，在所有情况下都很好地复制了姿态。

![](img/d609144992f2ea4b1a3b5beef72562d9.png)

![](img/fe9bc768c097388f85f06bcfa97ebc0a.png)

### 室内设计灵感：MLSD 模型应用

你可以使用 Stable Diffusion ControlNet 的 MLSD 直线探测器模型来产生室内设计灵感。以下是 ControlNet 的设置。

预处理器：mlsd

模型：mlsd

从任意一张室内设计照片开始。就拿下面这个例子来说。

![](img/ede7a71c57bab4113e10f7f20054b3b2.png)

提示词：

> award winning living room
> 获奖客厅

模型：Stable Diffusion v1.5

下面是生成的几个设计思路。

![](img/50b2d2b4bcfc4cd859777a907b837157.png)

![](img/a1a8686a9d663d771324610c94e2fb16.png)

或者，你可以改用深度模型，它会更侧重于保留深度信息，而非直线。

预处理器：Depth Midas

预处理器：深度迈达斯

**模型**：Depth 类型：深度

生成图像示例：

![](img/59263fa3d1ed8198d1f18479eec0ed5f.png)

![](img/008965725f9ba087b2f7cb06e9250ea3.png)

# 六、进阶拓展

## 深度到图像模型与 ControlNet：异同对比

Stability AI（Stable Diffusion 的创建公司）推出了一款深度到图像模型。它和 ControlNet 有许多共同点，同时也存在显著差异。

共同点：

1.  两者都基于稳定扩散架构
2.  都需要两类条件输入：预处理图像与文本提示词
3.  都依赖 MiDAS 来生成深度图

差异点：

1.  **支持的模型版本不同**

    深度到图像模型属于 v2 版本。而 ControlNet 既兼容 v1 也兼容 v2 模型。这一点至关重要，因为公认 v2 模型较难调优，想要出图效果比较困难。ControlNet 支持 v1 模型，这不仅让 v1.5 基础模型获得了深度控制能力，也让社区发布的数千款专用模型都能派上用场。

2.  **应用范围不同**

    ControlNet 更具通用性。除了深度信息，它还能接受边缘检测、姿态识别等多种条件输入。

3.  **深度图分辨率不同**

    ControlNet 生成的深度图分辨率高于原生深度模型。

## ControlNet 的运作原理

ControlNet 的核心思路是在稳定扩散模型的 U-Net（噪声预测器）不同部位挂载可训练的网络模块。原始 Stable Diffusion 的模型权重被锁定，训练时保持不变；训练过程中只对这些附加模块进行更新。（相关论文中的模型架构图清晰地说明了这一点。最初，这些附加模块的全部权重设为零，这样新模型就能充分利用已经训练好并被锁定的基础模型。）

##
