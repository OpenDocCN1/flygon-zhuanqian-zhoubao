# AI建筑设计3步教程：线稿秒变彩色效果图

嗨，我是XXX，专注AI建筑设计领域。

所谓AI建筑设计，简单来说，就是利用AI绘画工具，把原本只有黑白线条的建筑线稿，快速转化为逼真的彩色效果图。

对于专业建筑师来说，这能让你在短时间内产出多张设计意向图，供客户选择，设计效率大幅提升。对普通爱好者而言，只需发挥想象，就能瞬间生成十几种不同风格的建筑作品。甚至，家里孩子天马行空的涂鸦，也能通过AI绘画变成真实可视的建筑场景。

为此，我亲自跑了十多种AI建筑风格，整理出一套完整的制作教程。今天的内容分为三个核心步骤：安装模型、SD基础设置、Controlnet设置。只要一步步跟操作，你也能做出同样的AI建筑设计图。

教程涵盖了中式庭院、未来科幻、城市鸟瞰、线稿手绘、平面设计等多种类型。另外，文中需要的所有模型文件，我已经统一打包并放在文末的网盘链接里，你无需再到处搜集。

---

**第一步：安装模型**

想要出图效果理想，大模型和Lora模型是必装的两类。大模型直接影响画面质量，而Lora模型则能更好地控制照片的特征与风格。

安装方法很简单：从网盘下载“大模型”文件夹中的模型，复制到SD对应目录（SD文件夹\sd-webui-aki-v4.2\sd-webui-aki-v4.2\models\Stable-diffusion）。Lora模型的操作类似，只是复制到不同的文件夹。模型安装完成后，记得重启SD，这样新安装的模型才会显示在软件里。

**第二步：SD基础设置**

SD基础设置主要包含三部分：选大模型、写关键词、设参数。

首先选择刚添加好的大模型。在编写关键词之前，先将需要的Lora添加进去，点击生成界面下方的红色按钮，在列表中选中想要的Lora模型，它就会出现在正面关键词里。

写关键词有个小细节：有些大模型需要触发词才能生效，本教程使用的大模型触发词是“LAOWANG”，要先写在正面关键词中。添加完Lora和触发词后，再描述线稿中的建筑及你希望出现的画面。

参数设置方面，建议迭代步数选30，采样方法选DPM++2Sa karras。这个模型推荐分辨率在1024×768以上，所以宽度和高度可以适当调高。所有参数调好后，第二步就完成了。

**第三步：Controlnet设置**

把线稿图导入Controlnet框中，然后点击“启用”、“完美像素模式”、“允许预览”。控制类型选择“Scribble涂鸦”（Canny硬边缘或Lineart线稿也可以试试），控制权重设定在1到1.3之间，点击中间的小火花图标预览，确认没问题后点击生成。

需要注意的是，Controlnet参数并不是固定的，要根据不同的线稿和出图效果不断调整。点击生成后，第一张线稿图就制作完成了。

**进阶技巧：局部重绘**

如果对生成图中的某个部分不满意，可以使用Controlnet的“局部重绘”功能，把不想要的区域涂黑，重新生成该部分，快速修改画面。

**不同风格的Lora与关键词**

为了让你轻松创作各种建筑风格，我尝试了众多Lora模型，整理出部分出图效果较好的建筑风格Lora和关键词，全部已打包放在网盘里，直接下载即可使用。

例如：中式庭院风、未来科幻风、魔幻月夜风、城市鸟瞰图、室内平面图、苏式园林风等，每种风格都配有专属的Lora模型和对应关键词。

希望这份教程能对你有所帮助。

# AI建筑与室内设计：Lora 实操指南

## 建筑场景模型集合

想用 AI 生成建筑效果图，下面这几组 Lora 模型非常实用，涵盖桥梁、建筑物、花园等多种场景。

### 水彩漫画风建筑图

适合营造清新漫画感的建筑画面。

模型：<Lora:JZCG021-Comic building:1>
触发词：JZCG021
推荐参数：<Lora:JZCG021-Comic building:1>,JZCG021,scenery, outdoors, motor vehicle, sky, car, tree, ground vehicle, cloud, building, multiple girls, road, window, street, walking, day, lamppost, blue sky, city, sign, crosswalk, artist name, multiple boys<Lora:XSArchi_113:1>, (masterpiece),(high quality), best quality, real,(realistic), super detailed, (full detail),(4k),8k,
示例文件：00695-870003535-,JZCG021,scenery, outdoors, motor vehicle, sky, car, tree, ground vehicle, cloud, building, multiple girls, road, window, street.png

### 线稿漫画风建筑立面

适合出线稿感的建筑正面图。

模型：<Lora:XSArchi_113FacadeOfMangaStyleBuilding漫画风格建筑正面:1>
推荐参数：<Lora:XSArchi_113FacadeOfMangaStyleBuilding漫画风格建筑正面:1>,Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)，LAOWANG,modern architecture, modern style,retro architecture, luxurious architecture,
示例文件：00679-1670986087-,Delfino_Plaza,Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)，_LAOWANG.png

### 热带海岛度假建筑

适合生成度假风格的建筑场景。

模型：Lora:Delfino _ Plaza
触发词：Delfino _ Plaza
推荐参数：<Lora:Delfino_Plaza:1>,Delfino_Plaza,Highest quality,ultra-high definition,masterpiece, 8k quality，LAOWANG,modern architecture, modern style,retro architecture, luxurious architecture, Tropical, Beach
示例文件：2.jpg、00676-1575555249-,Delfino_Plaza,Highest quality,ultra-high definition,masterpiece, 8k quality，_LAOWANG,modern architecture,morden style,retro arc.png

网盘内还存放了更多 Lora，触发词同样已标注。读完本文，你可以自行按照教程尝试，此处就不再一一贴出示例图。

## 三.室内设计

房子要装修，无需聘请设计师，用 Controlnet 也能快速出图。不论是毛坯房还是已入住的旧房，都能瞬间换装修风格。

整个操作只分三步：

步骤一，导入房间照片。把实拍图拖进对应方框，操作方式同上。

照片拖进方框里.png

步骤二，挑选控制方式。可供选择的有两项：

01.MLSD直线：仅提取室内直线骨架。若你希望在更换风格的同时，把房间里的陈设也一起替换，可以选这一项。

MLSD.png

00524-870003535-，LAOWANG,_French cream style，(Indoor panoramic view), living room design, unmanned, easy to match, white sofa, minimalist carpet.png

02.seg语义分割：用颜色把房间内所有物品原样锁定。当你只想更换装饰风格，又不希望更换原有家具时，就选这个。

seg.png

00529-1806341205-，LAOWANG,_French cream style，(Indoor panoramic view), living room design, unmanned, easy to match, white sofa, minimalist carpet.png

大家可以根据自己的需求自由选择。

步骤三，填写提示词。载入 Lora 和触发词之后，在正向提示词栏写出期望出现的家具，比如白色沙发、咖啡色茶几，然后点击生成就行。

文中还附赠了一份《室内设计关键词分类查询表》，写词时可以对照着用。

关键词查询表.png

XXX的建筑设计关键词分类查询

接下来列出几组常用室内风格的 Lora 参数，可直接复制：

### 末日风

模型：<Lora:末日风格室内_v1.0:1>
触发词：Future style
提示词：<Lora:末日风格室内_v1.0:1> ，highest quality,ultra-high definition,masterpiece, 8k quality,Many details,(extremely detailed CG unity 8k wallpaper)
LAOWANG, one bedroom, Reasonable layout，Future style, apocalyptic style, bedroom, bed
参考文件：00747-870003535-，highest quality,ultra-high definition,masterpiece, 8k quality,Many details,(extremely detailed CG unity 8k wallpaper)_LAOWANG,O.png

### 新中式风格

模型：<Lora:素雅新中式_室内设计_三绘_01:0.6>
触发词：xzs
提示词： <Lora:素雅新中式_室内设计_三绘_01:0.6>,highest quality,ultra-high definition,masterpiece, 8k quality，Many details，(extremely detailed CG unity 8k wallpaper)
LAOWANG,xzs, interior design, living room, reasonable layout, Chinese style, Chinese elements, Chinese furniture, Chinese furniture
参考文件：00525-870003535-,highest quality,ultra-high definition,masterpiece, 8k quality，Many details，_LAOWANG,xzs,Interior design, living room, reasonabl.png

### 赛博朋克风

模型：<Lora:赛博朋克室内设计_V1.0 (1):1>
触发词：cyberpunk style
提示词：<Lora:赛博朋克室内设计_V1.0 (1):1>，highest quality,ultra-high definition,masterpiece, 8k quality，Many details，(extremely detailed CG unity 8k wallpaper)
LAOWANG,One bedroom, Reasonable layout，cyberpunk style, futuristic style, interior design, blue and purple neon lights, dim lighting, gorgeous, detailed,
参考文件：00502-870003535-，highest quality,ultra-high definition,masterpiece, 8k quality，Many details_LAOWANG,One bedroom, Reasonable layout，cyberpunk sty.png

### 室内平面图

模型：<Lora:lwpm-v0.1P:1>
提示词：<Lora:lwpm-v0.1P:1>, LAOWANG, Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wallpaper)
apartment floor plan rendering, interior design top view, white background, best details, complete furniture,
参考文件：00796-4218486977-_lora_lwpm-v0.1P_0.6_, LAOWANG, Highest quality,ultra-high definition,masterpiece, 8k quality，(extremely detailed CG unity 8k wa.png

### 4.毛坯房

毛坯房里没有家具，设计前需要先出房间基本雏形。

具体操作：先用 Controlnet 生成房间大致线条，控制类型选“Depth深度”，得到一张空房基础图。

毛胚房2.png

随后将这张图拖入“图生图”的局部重绘，把没有家具的部分涂掉。

局部123124123.png

然后在关键词里加入想要的家具，不断抽卡出图，直到生成满意的画面为止。

00042-1396953990-，LAOWANG,_French cream style,(Indoor Panorama), living room design, (unmanned_ 1),best quality, (Morandi color matching_1.2), lo.png

## 四.结语

本期关于 AI 建筑设计的内容就分享到这里，希望能帮你创作出更多有趣的 AI 建筑与室内作品。

对 AI 感兴趣的话，欢迎持续关注，也可以把这篇教程转发给身边想学 AI 技术的朋友。

网盘里收录了我之前发过的所有文章，后面也会陆续分享实用的 AI 干货教程。

我是XXX，用大爷大妈也能听懂的方式，分享可以落地实操的干货，咱们下期再见！

网盘下载地址：https://pan.baidu.com/s/1ykkDLluXc_E9cC7_tK7Gwg?pwd=wdz6
提取码：wdz6

室内设计关键词查询：XXX的建筑设计关键词分类查询
XXX AI 账号简介：https://ry5hwpuf7b.feishu.cn/wiki/space/7283841978071072772?ccm_open_type=lark_wiki_spaceLink