# 《ComfyUI实战手册：节点式AI影像创作与变现指南》

先自我介绍：我叫行者，是赚钱的新成员，也在谱白灰团队里，平时打理👸号“行者AI绘画视频”。在赚钱潜水这段时间，读了不少精华帖，也看了很多高手无私分享的操盘经验，思维和认知都被打开了不少。这里真诚、利他的氛围让我很受触动，感谢赚钱，也感谢每一位分享者，希望借此结识更多同频的人，一起进步。

这次想和大家聊的，是我在ComfyUI这个节点式AI绘图工具上积累的一些经验，希望能帮到对ComfyUI感兴趣的朋友。

目前的AI绘图圈子里，Midjourney和Stable Diffusion算是最主流的两大平台，各有各的优势。不少玩家已经习惯“多工具组合拳”：让ChatGPT写提示词，MJ出底图，再放到SD里精修重绘，然后交给Pika、SVD等工具生成动态影像，最后在剪映里剪辑成片。ComfyUI和WebUI本质上都是SD生态下的应用分支。ComfyUI能成为新宠，一方面靠独特的节点流程机制，另一方面是显存占用优化做得不错，因此吸引了大批开发者和个人玩家。

用ComfyUI搭配AnimateDiff，可以生成非常流畅的AI动态影像，去年年末刷屏的《一个女孩的一生》就是典型代表。节点流程最大的好处是，你可以直接导入别人分享的工作流，拖进来就能跑。在AI人像写真领域，只要流程搭好，换脸、换衣服、换背景都能一键完成，效率提升非常明显。

另外，AI生成的内容天生更容易吸引眼球，AIGC也在加速视频内容进化，相当于给创作者装上了一双想象的翅膀。央视都已经开始用AI短片了，OpenAI的Sora更是给短视频行业带来了一次大洗牌。如今，很多老SD玩家也都陆续转投ComfyUI了。

本文目录如下：

- 第一章节：AI应用场景巡礼（短视频、写真、Q版、盲盒等）
- 第二章节：SD核心知识扫盲
- 第三章节：ComfyUI基础概念
- 第四章节：基础流程实战（文生图、图生图、面部修复、高清放大）
- 第五章节：进阶流程（IPAdapter、instantID换脸、animatediff视频、照片转手办）
- 第六章节：ComfyUI的变现方向

全文约17562字，为了获得更好的阅读体验，完整内容已放到飞书，下面是飞书文档《ComfyUI知识宝典：新手入门和使用教程》的正文。

## 怎么读这本手册

考虑到不同基础的读者，我特意写了这份导读，方便你快速定位学习起点。

如果你之前完全没接触过AI绘图，想从SD开始了解，建议先看第一、二章，把基础认知建立起来；然后去赚钱星球的AI绘画航海手册逛逛，等参与过小航海实操再回来。说实话，ComfyUI对零基础的新人并不友好。

如果你已经有SD基础，正在为怎么入手ComfyUI发愁，那你正是这本手册的主要读者。有SD底子的人学ComfyUI会快很多。建议先把第三、四章的流程学完，再进入第五章的进阶内容。

如果你已经在熟练使用ComfyUI，那就不用绕路了，直接去第五章查看ip-adapter自由组合流程、instantID真人换脸、animatediff文生视频、SVD图生视频、CuteYou!照片转手办原创流程，以及第六章的变现思路。

## 手册目标与学习路径

这本手册想帮你做到四件事：第一，建立对AI绘图、AI视频应用场景的认知；第二，搞懂Stable Diffusion的基础知识点；第三，能够搭建和使用ComfyUI流程，完成一键换脸、真人卡通化等操作；第四，尝试自己DIY工作流，把AI真正用起来。

学习路径不复杂：先通读手册，再照着内容做实操。

学完你会得到三样东西：一门新的AI绘图工具技能，也就是ComfyUI工作流；一个入门AI视频的机会，学会用AnimateDiff做短片；以及对这个行业变现场景的了解。

## 第一章节：AI应用场景巡礼

### AI短片创作

AI生成的短片更能抓住眼球，AIGC也在推动视频内容加速进化，央视都已经开始用AI短视频了。OpenAI的Sora，无疑是短视频领域的一个重磅变量。之前刷屏的“AI视角看神州大地，每一帧都是屏保”，还有Sora一次性放出的48个演示视频，都是让人印象深刻的例子。

### AI肖像写真

在摄影赛道，ComfyUI的流程化设计带来的效率提升非常明显。你只需要选一张要替换的人脸，再传一张姿势参考照，输入提示词，就能得到一张以该人脸为基准的创意写真。📕上，AI写真定制已经成了新手很容易拿到正反馈的项目。赚钱AI写真快闪之后，📕上的AI写真更是火得一塌糊涂。

### AI美女账号

抖音上已经有很多AI虚拟美女账号，视频质感几乎做到以假乱真。现在刷到视频，很多人都会下意识确认一下画面里到底是不是真人。这类账号的涨粉速度相当快。

### 老照片还原

用AI工具修复历史人物当年的照片，是一个非常动人的应用场景。比如有人就用AI把李世民的形象重新还原了出来。

### 热播剧Q版形象

热播剧的Q版人物，一方面自带流量，另一方面IP本身也能带来回忆杀，做出账号后轻松涨粉过万。“小鹿鸭”这个博主的作品，在抖音和📕上都有不错的成绩。《麻辣滚烫》之后，📕上还兴起过一波贾玲Q版风。

### 手办与盲盒设计

用AI来设计手办和盲盒，同样是一个很有想象空间的玩法。

### 视频风格迁移

视频转绘技术已经非常成熟了，用SD、ComfyUI等工具，可以把真人视频或动画视频轻松转换成不同画风。

### AI艺术字

AI艺术字从去年火到现在，在各大短视频平台上已经出现了非常多的风格流派。

## 第二章节：SD核心知识扫盲

Stable Diffusion是一个功能强大的AI模型，可以帮我们生成各种惊艳的图像。这一章会讲SD的安装方式，以及Checkpoint、Embedding、LoRA等常用模型文件。

本章目标：建立对SD的基础认知；搞懂底层原理，包括部署安装、模型、VAE、LoRA；理解SD1.5和SDXL的差异；学会LoRA的分类与用法。

学习路径：阅读手册，然后跟着操作。老手可以直接跳过本章，进入第三章ComfyUI。

### 安装SD

安装SD是第一步，也是绕不开的关键一步。目前常见的方式有两种：

一是“秋葉aaak”整合包。在B站搜“秋葉aaak”就能找到，这个整合包提供了适配不同环境的版本，最新的WebUI版本是【AI绘画·24年3月最新】Stable Diffusion整合包v4.7。

二是云平台。仙宫云、揽睿、青椒云等平台都已经把WebUI和ComfyUI的线上环境准备好了，你可以直接租服务器使用。

### Checkpoint主模型

Checkpoint对训练模型的人和普通使用者都非常重要。它包含了模型参数和优化器状态，本质上就是训练过程中的状态快照。对使用者来说，可以把Checkpoint理解成一种风格滤镜，比如肖像、漫画、水墨、写实风。选择不同的Checkpoint，出图风格就会呈现相应的变化。下载的时候，建议看一下作者提供的模型说明，一般会附有使用说明。

从画风上，Checkpoint大致可以分为三类。官方发布的SD1.4/1.5/2.0/2.1效果比较一般，现在大家用得更多的是社区训练出来的私炉模型。主流下载站有HuggingFace、Civitai、吐司、哩布等，其中HuggingFace和Civitai需要开代理。

SD模型目前有1.5和XL两个大版本。SDXL是最新的图像生成模型，它是在SD1.5基础上改进而来的。下载模型时要注意区分是1.5还是XL，因为SD1.5的LoRA和ControlNet模型在SDXL上并不能通用。

### SDXL的优势

SDXL有三大亮点：

1. 图像更有艺术感。SDXL 1.0在色彩鲜艳度和准确度上做了不少调整，对比度、光线、阴影都比上一代有提升，光线把握更准，色彩对比更真实。

2. 图像真实感强。SDXL默认生成1024×1024像素，比之前512×512大了一倍，清晰度明显提升，照片级效果一步到位。

3. 风格覆盖更广。官方镜像自带一个风格插件，可以实现Stability AI官方绘图产品中的风格功能，包括3D、动漫、照片、数字、线画、插画、像素等选项。有了这个插件，确实可以省掉不少大模型和LoRA。

### SDXL使用要点

使用SDXL时有几点需要留意：

负面提示词：SDXL对负面提示词的依赖度比1.5和2.0低很多，很多常见负面词（比如“Extra fingers”）已经不起作用了。

关键词权重：SDXL对权重更敏感。如果想复用1.5的提示词，最好把权重调低，减少权重通常比增加权重效果更好。

安全扩散：务必使用safetensors格式的模型，它更安全，不会在机器上执行代码。

精修强度：refiner的强度尽量调低，低强度更容易获得理想输出。

Refiner使用：最好搭配一张有噪声的图来使用refiner。

图像尺寸：SDXL原生尺寸是1024×1024，虽然支持不同宽高比，但画质对尺寸比较敏感。建议采用Stability AI官方尺寸：21:9对应1536×640，16:9对应1344×768，3:2对应1216×832，5:4对应1152×896，1:1对应1024×1024。需要更大尺寸可以再做高清放大。

ControlNet：目前多数ControlNet模型已经适配SDXL，但tile模型暂时还不能用。

### VAE（变分自编码器）

VAE的作用，是把加噪后的潜空间数据还原成正常图像。你可以把它简单理解为模型的调色滤镜，它直接影响画面的色彩质感。现在大多数新模型已经在文件中内置了VAE，还有一些作者会在model card里推荐合适的VAE。

VAE文件通常以.pt或.safetensors为后缀，存放位置是models/Stable-diffusion文件夹。把VAE文件放到这个目录后，将文件名改成和模型名一致，并在后缀前加.vae字段，就能在加载模型时自动加载。

### Embeddings

Embeddings能把输入数据转化为向量表示，方便模型处理与生成。它可以用来控制人物特征、动作和风格。相比LoRA，Embeddings体积更小，存储和使用都更方便。它常被用来生成特定样本，而不需要手动输入大量描述词。

常见的Embeddings包括：特定人物形象（例如Corneo's D.Va）、风格Embeddings、画风Embeddings、概念Embeddings、服饰Embeddings等。

负面Embeddings可以从C站或liblibai下载，代表有badhandv4、EasyNegativeV2、Deep Negative V1.x。其中EasyNegativeV2针对二次元模型训练，可以解决肢体混乱、颜色混杂、灰度异常等问题，触发词是easynegative；Deep Negative V1.x针对真人模型训练，能纠正常见的人体解剖错误、配色问题、空间颠倒等问题，触发词是NG_DeepNegative_V1_75T。

### LoRA

LoRA是一种很重要的微调技术，用来改善画风、强化生成图的特定特征。主要分几类：人物角色LoRA，控制特定人物的外貌与特征；画风LoRA，改变整体画风；概念LoRA，用于特定主题的图片生成；服饰LoRA，控制角色服装。

新手可以关注这些常用LoRA：Detail Tweaker LoRA（细节调整）、leosam's filmgirl 胶片风LoRA、Adjuster衣物增减LoRA、Polaroid LoRA（拍立得）、娜乌斯嘉角色LoRA、墨幽角色LoRA、国风未来LoRA、汉服宋服LoRA、小李国风系列。注意，LoRA作者通常会在说明里写明底模、触发词和推荐权重，用之前要仔细看。

加载方法：SD1.5版本，在文生图面板下方点击红色小按钮，即可看到扩展模型选项；SD1.6版本，点击窗口中的LoRA标签页切换。点击LoRA图片上的图标，可以在弹窗中维护触发词和权重，下次使用时会自动带出。在“设置——扩展模型”里，还可以设置模型的展示方式（卡牌或缩略图）、卡牌尺寸、加载权重等。

实际应用时，用真实系大模型搭配角色LoRA，就能得到一个真人coser形象；再结合ControlNet，还能进一步定制姿势和构图。可以参考的模型有：人物角色模型、idillustration互联网插画风模型、真实室内模型_realistic interior design v1、永一丨凤冠霞帔等。如果你想强化作品中的某种特质，可以叠加多个LoRA，例如人物+服装+风格。具体操作时，通过控制不同LoRA的权重，可以让作品更偏向某一种LoRA的效果。

学完这一章，你已经有了一定的SD基础。接下来，我们正式进入ComfyUI。

## 第三章节：ComfyUI基础概念

前面铺垫完SD，现在来聊ComfyUI。这一章节属于ComfyUI的基础入门篇。

教程目标：了解ComfyUI的基础知识，建立认知框架；看清ComfyUI的优缺点，确定自己要不要用；学会安装部署，能配置模型和LoRA，会装节点和工作流；掌握用秋叶启动器管理ComfyUI的方法。

# ComfyUI 保姆级入门：从安装到文生图全拆解

**学习路线：**
1. 通读本指南
2. 跟着教程动手实操
3. 已经会玩 ComfyUI 工作流的朋友，可以跳过本章

## ComfyUI 到底是什么？

你可以把它理解成一个以节点为拼图的 SD 绘图工具，底层集成了 Stable Diffusion，玩法上很像一个带 SD 功能的 Substance Designer。原本一整条绘图流程被打散成一个个独立的节点，所以你能更精细地控制每一步，也可以随时复现一套流程。（只不过这种节点拼图的操作方式，确实会劝退一部分小白。）

ComfyUI 的工作区长这样：  
（操作界面示意图）

WebUI 的工作区长这样：  
（操作界面示意图）

放在一起看，你会发现几个事实：

1. 核心底层结构没变：模型、VAE、参数区、出图区，两边都是一回事。
2. WebUI 把界面做成了可视化面板，新手一看就懂；ComfyUI 界面极简，但入门门槛明显更高。

## 用 ComfyUI 到底香在哪？

它给 Stable Diffusion 加了一个很顺手的节点流程操控台，你能得到的核心价值是：更高自由度、可复现的流程、更低的显存压力。出图速度上，ComfyUI 通常比 WebUI 快 10%~25%，显存占用也小得多，现在 8G 显存就能跑 SDXL 工作流；而在 WebUI 本地方案里，跑 SDXL 1.0 至少建议 N 卡 12GB 显存。

而且，ComfyUI 本身是一个很轻的工作流设计工具：基于节点的可视化搭建让流程切换非常干脆；文生图、图生图、高清修复、面部修复、局部重绘、LoRA 这些常规节点都有，还支持 Reactor、Controlnet、IPAdapter、AnimateDIFF 等丰富插件。

放在企业场景里，你完全可以提前搭好一套工作流，比如一键抠图、一键换背景、摄影风格批量处理，然后直接运行。更舒服的是，别人分享的工作流打包下载下来，导入后就能直接用。

## ComfyUI 和 WebUI 优缺点对比

**优势：**

- **显存优化**：低显存也能玩，SDXL 不再遥不可及。8G 显存跑 XL 没问题，速度还比 WebUI 快 10%~25%。
- **灵活度高**：每个模块怎么连你说了算，生成效果的自由度更高。
- **共享模型**：你电脑上可以同时装 ComfyUI 和 WebUI，模型和环境共用，不重复占空间。
- **可复现性**：可以自建流程并导出分享，出错了也能顺着节点精确定位问题。
- **图像还原**：生成的图片会保留完整的流程信息，连选用了哪个模型都会记录下来。

**劣势：**

- **学习门槛高**：要玩转它需要清晰的逻辑思维，没有 WebUI 那种“打开就能上手”的体验。
- **对普通用户不友好**：可视化操作上 WebUI 更方便，找插件、点按钮都很直接；ComfyUI 的自由 DIY 模式需要一定的学习成本。
- **插件生态较小**：常用插件基本都有，但整体插件数量不如 WebUI 丰富。

总的来说，ComfyUI 给 Stable Diffusion 添了一套强大的节点工作台，作为深度学习领域的重要工具，对想要深入玩 SD 的人来说，确实很值得认真研究。

## ComfyUI 怎么下载和安装？

使用方式分本地部署和云平台两类。本地部署只要你有 N 卡（NVIDIA 显卡），显存 4G 以上就能跑。（对比来看，WebUI 一般要 8G 显存才玩得动。）

### 第一种：官网纯净版

GitHub 地址：https://github.com/comfyanonymous/ComfyUI

从官方 GitHub 里找到最新的 release 包，下载后解压就能用。

点进 Releases，再点 “Download link with stable pythorch 2.1 cu121” 下载安装包：  
https://github.com/comfyanonymous/ComfyUI/releases

把安装包解压到合适位置，你会看到一个 run_nvidia_gpu.bat，双击它就能启动 ComfyUI。

另外，run_cpu.bat 是 CPU 模式，没有显卡也可以用，只是出图很慢，部分插件也会失效。  
run_nvidia_gpu.bat 就是 GPU 模式，显卡越好，出图越快。

启动后浏览器会自动打开访问地址，直接加载默认的文生图工作流。

### 第二种：整合包

官网纯净版默认不带模型和插件，所以很多人会用大佬做好的整合包，比如秋葉aaaki、Blender无限圣杯、铁锅炖等，都集合好了不少插件、模型和工作流。

新手本地部署，强烈推荐 B 站秋葉aaaki 的整合包：  
【AI绘画】ComfyUI整合包发布！解压即用 一键启动 工作流版界面

使用教程：https://www.bilibili.com/video/BV1Ew411776J/?spm_id_from=333.999.0.0  
整合包网盘链接：https://pan.quark.cn/s/d352df2aa519

### 第三种：云平台

云平台方面，比较推荐仙宫云和揽睿；现在哩布、吐司也支持在线使用 ComfyUI 工作流了。

我自己在仙宫云部署了一个云端 ComfyUI 镜像包，开放给大家用：

- 名称：行者AI绘画视频  摄影+视频工作流
- 注册地址：https://www.xiangongyun.com/register/1W8BDK
- 镜像地址：https://www.xiangongyun.com/image/detail/2b6e9187-cb85-4ebd-89ee-00a19f83d1dd?r=1W8BDK

如果通过我的邀请链接注册，新用户能拿 5 元奖励，够体验 2 个小时的 4090 作图时长。

这个镜像包已经装好了多语言支持、Animatediff、IP adapter、Face ID、InstantID，还内置了一些常用 LoRA 和实用的工作流。

**部署步骤：**

1. 注册登录后进入控制台，点击“部署新实例”。
2. 选 RTX 4090 显卡，在镜像选择的“社区镜像”里搜索“行者”。
3. 选择 RTX 4090 或 RTX 4090D（优先）显卡。
4. 点右下角“确认部署”。
5. 等待约 2-3 分钟，部署完成后，在容器中点击“仙宫云OS”运行。
6. 进入主页后，打开 ComfyUI 图标启动程序。
7. 启动后会弹出 Mixlab 插件升级提示，直接点 close。
8. 加载工作流（镜像内置常用基础工作流）。点击左侧工作流加载图标即可打开内置工作流；镜像用的旧版前端，想用新版可在设置里切换；也可以点 Browse 导入本地工作流。
9. 打开工作流后选好模型和提示词，点左上角的“添加提示词队列”开始出图。
10. 关机提醒：不用镜像时，记得在容器实例页面销毁实例。别保存镜像，不然会收镜像空间费。一定要销毁，一定要销毁，一定要销毁！实在怕忘，可以设置定时关机。

**内置工作流方面**，镜像里放了 IPAdapter FaceID、InstantID、AnimateLCM、Portrait Master 肖像大师、Animatediff 视频动画、sdxl_lightning、Stable Cascade 等热门工作流。在左上角 Workspace 插件里就能打开，也可以点 Import 导入本地工作流。

## 模型和 LoRA 怎么配置？

ComfyUI 整合包虽然自带 pytorch 和 stable diffusion 环境，但不包含模型。你需要把模型放到 ComfyUI 对应目录：

- 大模型：`ComfyUI_windows_portable\ComfyUI\models\checkpoints`
- VAE模型：`ComfyUI_windows_portable\ComfyUI\models\vae`
- LoRA模型：`ComfyUI_windows_portable\ComfyUI\models\loras`

如果你电脑上已经在用 WebUI，模型一般放在 stable-diffusion-webui 目录里，再复制一份很浪费空间。好在 ComfyUI 作者提供了共享模型的方案：

1. 在 ComfyUI 目录找到 `extra_model_paths.yaml.example`，把后缀 `.example` 去掉。
2. 用记事本打开 `extra_model_paths.yaml`，把 `base_path` 改成你 WebUI 的路径，比如 `F:\novelai-webui-aki-v3A`。
3. controlnet 路径也要改成 WebUI 的 controlnet 模型安装目录：`extensions\sd-webui-controlnet\models`。

设置完成并启动 ComfyUI，就能在模型栏里读到本地模型了。

## 节点安装和工作流管理

ComfyUI 是典型的工作流模式，想搞懂它的运作机制，最好的方式就是看底层运行逻辑。有 WebUI 基础的人上手会快很多。

1. **加载默认工作流**：点“加载默认”就能载入文生图工作流。它的运行逻辑就是 SD 模型的基本流程：文本/图像 prompt 输入 → 潜空间（latent）解码。
2. **加载预设工作流**：通过菜单加载，导入已经设置好的工作流。
3. **新建节点**：在空白处右键，会弹出新建节点菜单，可选择采样器、加载器、Animate Diff 等；也可以双击调出搜索器，输入关键词检索节点。
4. **安装节点**：ComfyUI 的插件节点体系很自由，按需安装即可。如果打开的工作流有缺失节点，界面会给出提示，在管理里点击“安装缺少节点”就行。

## 如何更新 ComfyUI？

更新不需要重新下载和配置，直接使用 ComfyUI 自带的 update 脚本即可。在 `ComfyUI_windows_portable\update` 文件夹里，有 `update_comfyui` 和 `update_comfyui_and_python_dependencies` 两个文件。用 `update_comfyui` 更新，看到 “Done” 就代表成功了。

环境配置的更新一般不用做，除非有特殊需要。

注意：ComfyUI 新版本别急着更，容易导致旧工作流无法使用（主要是插件版本和 ComfyUI 不兼容，等插件适配后再升级更保险）。本地部署的话，更新前最好先备份。

## 用秋葉启动器管理 ComfyUI

秋葉aaaki 的整合包里还带启动器，可以管理 ComfyUI，简直不要太方便。

**1. 启动器安装方式：**

- 如果你本地已有 WebUI 整合包（含秋葉aaaki启动器），直接把 A 启动器从整合包里复制到 ComfyUI 目录下就能用。
- 没有启动器的话，去 B 站秋葉aaaki 的视频下载，地址：  
【AI绘画】绘世启动器正式发布！一键启动/修复/更新/模型下载管理全支持！

**2. 放到 ComfyUI 目录后**，双击运行，启动器会自动下载组件，等待完成。

**3. 然后就能启动 ComfyUI**。主界面和 WebUI 很像：左边是菜单，中间是文件目录，右下角是启动按钮。扩展界面里可以管理插件，包括更新、切换版本、卸载。

**4.** 在界面点“一键启动”即可启动 ComfyUI，弹出的命令提示符里会有启动说明，之后就会自动打开默认工作流。

**5.** 通过整合包的插件管理，后续可以直接更新 ComfyUI。

---

这一章从 ComfyUI 的定位、优劣势对比，再到部署安装、配置环境、安装节点、工作流管理，基本把使用 ComfyUI 的前置条件都讲完了。相信大家已经对 ComfyUI 有了更清楚的认识，也大概知道自己要不要继续往下学。（毕竟没有 SD 基础的用户，准入门槛真的会高一点。）

如果你已经准备好了，想继续深入 ComfyUI，那就直接往下翻。

# 第四章节：ComfyUI基础工作流

这一节我们开始拆解 ComfyUI 的底层出图逻辑，包括文生图、图生图、面部修复、高清放大等工作流。

**教程目标：**

1. 搞懂 ComfyUI 的出图逻辑。
2. 学会文生图，生成自己的第一张图。
3. 掌握图生图、面部修复、高清修复，做出一张满意的作品。

**学习路线：**

1. 通读本指南。
2. 跟着教程动手实操。
3. 已有 ComfyUI 工作流基础的同学可以跳过本章。

## 文生图基础工作流

**工作流名称：** 文生图工作流

**文生图（text2img）的操作步骤：**

构建 text2img 网络时，主要分为三个关键阶段：CLIP 阶段（黄色）、Unet 阶段（红色）、VAE 解码阶段（绿色）。

节点创建有两种方式：

- **节点目录方式**：鼠标右键呼出节点目录，直接从目录里选节点。
- **节点搜索窗口方式**：双击鼠标呼出搜索窗口，知道节点名就直接搜，省时间。

节点创建并连接好后，点击面板右侧工具栏最上方的 “Queue Prompt”，开始生成图片。

连线方法：鼠标点击并拖动节点上的输入/输出点即可。

节点网络通常包含以下几个阶段：

**大模型加载器：**

右键新建节点，选择“加载器”，在列表里找到“Checkpoint 加载器（大模型加载器）”。然后在“Checkpoint 名称”里选择需要的模型。

**文本输入节点（CLIP 文本编码器）：**

接下来要添加关键词输入节点。Clip 文本编码器不区分正面和负面提示词，都叫“CLIP 文本编码器”。

用同样的方法，右键新建节点 → 条件 → CLIP文本编码器。这里需要加两个 CLIP 文本编码器，一个写正面关键词，一个写负面关键词。

因为没有正面/负面的区分，可以自己改名称和颜色来区分。在节点标题上右键，输入名称确定即可；同样也能右键改颜色。

这时候你会看到 Checkpoint 加载器和 CLIP 文本编码器上都有一个黄色连接点，名字都叫“CLIP”。把鼠标放在连接点上会出现十字标识，按住左键拖到另一个节点的对应位置就能连上。

注意：Checkpoint 加载器只有一个 CLIP 连接点，而我们需要连接正面和负面两个提示词。这是因为一个节点可以有多个输出连接点，但作为输入节点，它只能连接一个。

**采样器：**

右键点击“采样”，选普通采样器。

KSampler 节点负责在潜空间生成图片，参数和 WebUI 里的生成参数基本一致。

- **随机种子**：每张图都有随机编号。
- **运行后操作**：种子可以固定、增加（原值 +1）、减少、随机。一般用固定和随机。
- **步数**：设置生成这张图时要去除噪音的次数。
- **CFG**：提示词引导系数，值越大图越贴近提示词，通常 8 左右就够。
- **采样器**：有很多选项，常用的我会选 euler_ancestral（WebUI 里的 Eulera）、dpmpp_2m（DPM++ 2m）、dpmpp_2m_sde_gpu。
- **调度器**：控制每一步迭代中噪声量的大小，一般选 normal 或 karras。
- **降噪**：和步数有关，1 表示完全按上方输入的步数处理，0.1 表示 10%。这里填 1。

这样，你就完成了 ComfyUI 文生图基础工作流的搭建，可以开始生成第一张图了。

很多新手第一次打开ComfyUI，面对满屏节点和连线都会觉得无从下手。别急，按下面这条路线走，你也能把文生图、图生图、面部修复、高清放大、LORA和ControlNet一条龙跑通。

先从最基础的文生图工作流说起。画布左侧会列出四个可供连接的接口，分别是“模型”、“正面提示词”、“负面提示词”和“Latent”。它们的任务很明确：模型接Checkpoint加载器的模型出口，正面提示词接正面条件输入，负面提示词接负面条件输入，剩下的Latent则用来接控制画幅的“空Latent”节点。

从Latent接口往外拖线，在弹出菜单里选择“空Latent”，就能添加并连好这个控制宽高的节点。具体尺寸上，SD1.5通常用512×768，SDXL则建议1024×1024或1024×1536。（配图）

接完宽高，下一步是VAE解码。右键新建节点，在Latent分类下选择“VAE解码”，也可以直接拖拽添加。解码节点能把潜空间数据还原成RGB图像，而且接不同的VAE，最终效果会不一样。把采样器输出的Latent接到VAE解码的Latent入口，再把Checkpoint加载器上剩余的VAE输出也接过来。一般直接用大模型自带的VAE就行。（配图）

出图后想把结果留下，可以右键新建节点，在图像分类里选择“保存图像”。如果不确定效果，可以先用“预览图像”节点，它只显示图片、不保存文件；保存图像则会把图片写入ComfyUI根目录下的output文件夹。（配图）

所有节点连好之后，填入提示词，调好模型、LORA、VAE、步数和宽高，点击右侧设置面板里的“提示词队列”，或直接按Ctrl+Enter，即可开始生成。出图过程中，正在运行的节点会亮起绿色边框，非常方便你追踪整个流程。（配图）

## 图生图：让图片参与生成

对应的工作流名称为“图生图 工作流”。和WebUI的图生图一样，ComfyUI也支持图片输入。只要把参考图交给“Load Image”，再配合WD14 tagger反推提示词，就能把输入图片自动转成文字描述，实现“以图提词”。

要理解图生图，得先知道SD的核心来自Latent Diffusion。以典型的1.5模型为例，SD在UNet中引入文本条件（text condition），实现文本引导的图像生成；它先用自编码器把图像压缩到潜空间，再让扩散模型生成潜变量，最后由解码器还原成图像。图生图流程的输入是“图像+提示词”，输出是图像。本质上，它比文生图多了一条图片参考路径，相当于把输入图像也变成了latent参与后续生成。

再看工作流里的模块分工：Load Checkpoint初始化SD主模型（VAE、U-Net），CLIP Text Encode负责编码正负提示词，Load Image读入参考图，KSampler决定调度算法和生成参数，VAE Encode把图像压到低维隐空间，VAE Decode再把隐空间特征转回像素空间。

和文生图相比，图生图在预处理时会先把噪声叠加到隐空间特征上，这个量由“去噪强度”（Denoising strength）控制：设为0等于不加噪，设为1则加最大噪声，使潜像变成完全随机的张量。换句话说，当去噪强度为1时，初始潜像完全是随机噪声，整个流程就退化成了文生图。文生图用的是空Latent，图生图则携带了大量图片信息；一个是主要靠文本参考来生成，另一个是把图像和文本信息同时交给模型。（配图）

## 面部修复：FaceDetailer 实战

WebUI里的ADetailer虽然好用，却没法在ComfyUI里直接用。不过ComfyUI也有自己的面部修复方案，比如ComfyUI Impact Pack、FaceDetailer，以及Reactor换脸和IPAdapter。对普通用户来说，FaceDetailer是相对最简单的选择，下面就以faceID工作流为例演示。工作流名称为“faceID 工作流”。

示例参数如下：

模型：majicMIX-realistic-麦橘写实-v7.safetensors
正向提示词：Low angle shooting, ultra wide angle shooting, absurd resolution, super high resolution, (masterpiece:1.2), a girl, long hair, messy hair, off shoulder dress, flowing silk, pleated dress, beautiful face, smile, lavender garden, sky, clouds, blue and pink flowers, full body, dynamic motion, best picture quality, look up, ultra wide angle, fisheye, lens focus, ultra realistic and detailed, high detail texture, Ultra high quality, 16k
负面提示词：nsfw, logo, text, badhandv4, EasyNegative, ng_deepnegative_v1_75t, rev2-badprompt, verybadimagenegative_v1.3, negative_hand-neg, mutated hands and fingers, poorly drawn face, extra limb, missing limb, disconnected limbs, malformed hands, ugly

连线方式很简单：模型先连到提示词，提示词再连到K采样器。FaceDetailer需要用到SAM加载器和检测加载器，不过这两个节点已经内置在FaceDetailer加载器里，不需要额外设置，参数保持默认即可。把模型、提示词、采样器、VAE全部接好，点击运行，就能在输出里看到原图与修复后的人脸对比。（配图）

## 高清放大：两种主流路线

高清放大在AI绘画和视频处理里一直是最基础也最关键的操作之一。在ComfyUI中，实现高清放大主要分两类：LATENT（潜空间）系放大和外置模型放大，两者差异非常明显。

整个工作流的输入可以是prompt，也可以是“图像+prompt”，输出为图像，对应的工作流名称是Advanced_HiRes_Fix高清修复。各节点职责如下：Load Checkpoint初始化SD主结构（VAE、U-Net），CLIP Text Encode读入正负提示词，Empty Latent Image负责初始化高斯噪声，Load Upscale Model初始化超分辨率重建模型，KSampler执行采样，VAE Decode把隐空间特征解码成像素图，Upscale Image最后对图片做超分。

示范模型同样是majicMIX-realistic-麦橘写实-v7.safetensors。
正向提示词：huge filesize, wallpaper, reality, realistic, photo_(medium), highly detailed, rich in details, detailed background, Detailed explanation, high details, natural colors, realistic texture, extremely detailed, photorealistic, intricate details, high clarity, intricate, masterpiece, best quality, 1girl, druid
负面提示词：sketches, (worst quality:2), (low quality:2), (normal quality:2), lowres, bad anatomy, ((bad hands)), text, error, missing fingers, extra digit, fewer digits, cropped, jpeg artifacts, signature, watermark, username, blurry

最简单的放大方案，是在KSampler和VAE之间加一个upscale latent模块，一步就能把图像放大1.5倍，非常高效。如果要走外置模型路线，流程会略有不同：先在前面的采样中生成低分辨率图，再到VAE解码之后，用外置放大模型对这张低清图做二次放大。（配图）

值得一提的是，ComfyUI已经将WebUI里常见的“增加细节”放大方法整合进了一个节点，省去了很多繁琐操作。如果还想更进阶，可以试试双模型放大：用两个不同模型分别放大同一张图，再用imageblend融合算法把结果合成。这样做的好处是，能最大限度保留并增强图像细节。（配图）

## LORA 接入技巧

Stable Diffusion生态之所以有趣，很大程度上是因为有大量不同类型的LORA可以自由组合。在ComfyUI里接LORA并不复杂，但要注意顺序：一般先加载主模型，再加载LORA。涉及的节点主要是模型加载器和CLIP文本编码器，参数按需设置即可。对应的工作流名称为“lora工作流”。

从示例工作流可以看到，LORA加载器被用了两次，分别对应两个不同的LORA——比如一个人物LORA加一个场景风格LORA；如果需要，也可以继续叠加更多。

范例提示词参考：
正向提示词：best quality, ((masterpiece)), (highres), 1girl, blush, (seductive smile:0.8), star-shaped pupils, red china hanfu, hanfu, chinese clothes, hair ornament, necklace, jewelry, Beautiful face
负面提示词：ng_deepnegative_v1_75t, badhandv4, (worst quality:2), (low quality:2), (normal quality:2), lowres, ((monochrome)), ((grayscale)), watermark, (bad-hands-5:1.1), (Unspeakable-Horrors-Composition-4v:1.1)

在采样阶段，编码后的文本提示会进入KSampler，这个组件会直接影响图像质量与风格；种子、步数、CFG等参数都在这里调节。采样完成后的潜在图像，还要通过VAE解码器还原成可视图片。

有一点需要提醒：如果只用普通工作流出图，不做任何面部修复和高清放大，人像效果通常会很一般。所以LORA不是万能的，它只是AI绘画工作流中的一环。学会LORA工作流节点，才能在实际应用中更灵活地组合模型。（配图）

## 效率插件：给工作流做减法

基础文生图工作流（比如LORA加CLIP文本编码器）往往要连接一大堆节点，对新手来说门槛不低。想压缩节点数量，可以使用效率加载器，它既能加载LORA，也支持出图后的人脸高清修复。

这里推荐的是Efficiency-nodes-comfyui，一个专门提升节点使用效率的ComfyUI插件，仓库地址：https://github.com/LucianoCirino/efficiency-nodes-comfyui，对应的工作流名为HiResFix Script。

安装方法很直接：在ComfyUI管理器中搜索“efficiency”，点击安装，完成后重启ComfyUI即可。

装上之后，工作流能明显“做减法”。具体操作为：
- 右键新建节点→效率节点→堆栈→LORA堆
- 右键新建节点→效率节点→加载器→效率加载器（或效率加载器SDXL）
- 右键新建节点→效率节点→采样→K采样器（效率）或K采样器（SDXL效率）

效率加载器把基础文生图参数和LORA模型都整合在了一起，还能自由设置启用几个LORA。脚本方面，支持XY图表、高清修复、分块采样放大等功能。官方提供的工作流测试模板包括：HiRes-Fixing高清修复、SDXL Refining & Noise Control Script、XY Plot: LoRA model_strength vs clip_strength、Stacking Scripts: XY Plot + Noise Control + HiRes-Fix、Stacking Scripts: AnimateDiff + HiRes-Fix (with ControlNet)，以及Tiled Upscaler Script。（配图）

## ControlNet 预处理器安装指南

光靠提示词，文生图和图生图确实已经能产出不错的图，但要实现人物姿势、深度图、画风迁移等精准控制，还是得靠ControlNet。精准控图是很多进阶玩家的分水岭，甚至可以说是AI绘画的灵魂能力。

仓库地址：https://github.com/Fannovel16/comfyui_controlnet_aux

### 1. 安装所需节点

ControlNet的预处理器使用，需要安装两个节点：仓库名为ComfyUI-Advanced-ControlNet和comfyui_controlnet_aux，后者在界面中显示为ControlNet Auxiliary Preprocessors。其中ComfyUI-Advanced-ControlNet主要用于在AnimateDiff中通过ControlNet控制动画对象的动作。

打开ComfyUI Manager助手，搜索并安装以下两个节点即可：
- ComfyUI-Advanced-ControlNet
- ControlNet Auxiliary Preprocessors

安装完成后，custom_nodes目录下会出现两个新文件夹；别忘了重启ComfyUI，否则刚才的组件不会载入。

### 2. 下载ControlNet模型

分两种情况。如果你本地没装过WebUI，需要自己下载ControlNet模型，放到ComfyUI>models>controlnet文件夹。如果你已经在用WebUI，可以用记事本打开extra_model_paths.yaml文件，把base_path改为自己WebUI的根目录路径，比如F:\novelai-webui-aki-v3A；再把controlnet路径指向WebUI的ControlNet模型安装目录，即“extensions\sd-webui-controlnet\models”。保存后启动ComfyUI，模型栏里就能读到本地ControlNet模型。

### 3. 刷新并选择模型

页面刷新后，在Load ControlNet Model (Advanced)节点里选择对应的ControlNet模型，然后就能开始搭建带预处理器的工作流了。

### 4. 节点作用与连接说明

具体的节点分工和连接方式，可以参考下方示意图。

（配图）

# 第五章节：ComfyUI进阶工作流

学完基础工作流后，真正的探索才刚刚开始。ComfyUI 的真正威力在于它那灵活到近乎“变态”的节点式组合，再搭配上各种插件，完全可以玩出许多令人惊叹的花样。本章就来带你解锁几个进阶玩法：从最基本的 ControlNet 设置，到 IPAdapter 的风格迁移，再到当下热门的 InstantID 一键换脸，以及能生成丝滑动态视频的 AnimateDiff。跟着手册走一遍，上手实操之后，你也能做出属于自己的原创工作流。

---

## 工作流名称：ControlNet 基础配置

先从最核心的 ControlNet 说起。一个标准的 ControlNet 节点组，一眼就能看明白：左上角是 AUX 预处理器，用来提取线稿、深度图等辅助信息；接着是 ControlNet 加载器，比如这里选择的 `openpos`；再往后是 ControlNet 应用（高级）节点，用来微调控制强度；右侧则是图像上传窗口和预览窗口。整个组合会根据你实际用到的模型类型发生变化。

要注意的是，预处理器在你第一次使用时需要联网下载，具体等待时间就看你的网速了。搭建好基础工作流、做好节点之间的连线，是吃透 ComfyUI 的必修课。

这一阶段，你还会接触到图生图、面部修复、高清放大、LoRA 的应用、ControlNet 节点的安装以及如何搭建高效的批量工作流。把这些基础知识点全都消化掉，再往下就可以进入更深层次的玩法了。

---

## IPAdapter 灵活工作流

### IPAdapter 是什么？

IPAdapter 出自腾讯 AI 工作室，本质上是一个 ControlNet 模型，作用有点像 Midjourney 的“垫图”功能——能把参考图片的风格迁移到新生成的图上。其中最新的 `faceID` 模型在换脸方面也有不俗表现。它同时兼容 Stable Diffusion WebUI 和 ComfyUI。

因为 ComfyUI 的工作流足够灵活，你可以把 IPAdapter 和 AnimateDiff、ControlNet 等插件结合起来，创造出很多独一无二的新玩法。下面重点看看它在 ComfyUI 里怎么用。

### 1. 节点安装

安装 IPAdapter 节点有两条路：

- **插件管理安装**：在插件管理界面中，输入 `IPAdapter` 搜索，点击安装即可（注意要选对下图红框里那个节点）。
- **GIT 安装**：去 GitHub 下载节点压缩包，解压后放到 ComfyUI 的 `custom_nodes` 目录下。官方地址：`https://github.com/cubiq/ComfyUI_IPAdapter_plus`

装完后必须重启 ComfyUI。重启后在 `custom_nodes` 目录下能看到 IPAdapter 文件夹，就说明安装成功了。

### 2. 模型文件下载

插件装好还没完，还需要下载对应的模型文件，放进 `models` 目录。注意 SD1.5 和 SDXL 要用不同版本的模型，下载地址：`https://huggingface.co/h94/IP-Adapter/tree/main`

模型放好以后，还要再下载两个图像编码器。下载下来文件名可能都叫 `model.safetensors`，建议重命名区分一下，比如 `sd15_clip.safetensors` 和 `sdxl_clip.safetensors`。它们要放到 `ComfyUI\models\clip_vision` 目录下。

### 3. IPAdapter 工作流应用

一切就绪后，如果加载工作流时没有弹窗报错、节点没有标红，就可以正常玩耍了。

**换脸场景（IPAdapter_face）**

用 IPAdapter 的 `face` 或 `full face` 模型，只需上传一张正面脸部图片，再输入你想要的提示词，就能把生成人物替换成这张脸。实测效果相当能打。SD1.5 和 SDXL 分别对应 `ip-adapter-plus-face_sd15.bin` 和 `ip-adapter-plus-face_sdxl_vit-h.bin`。

**多图风格融合**

上传多张图片，利用 IPAdapter 控制每张图的融合权重，最多支持 4 张图一起融合。比如你可以拿第一张图的人脸，配上第二张图的画风和场景，生成一张全新图片。这正是 `IPAdapter_batch_images` 工作流的核心玩法。

**AnimateDiff 联动**

把 IPAdapter 接入 AnimateDiff，你可以通过文字描述来生成动态视频片段，让静态画面“活”起来。这就是 `ipadapter_animatediff` 工作流干的事情。

---

## InstantID 真人换脸工作流

### 什么是 InstantID？

InstantID 是一种基于扩散模型的图像生成技术，核心卖点在于 **zero-shot 身份保留**——意思是你不需要训练 LoRA，只用一张人脸照片，就能在各种风格下生成高度相似的人物图像，保真度相当高。

它的原理是结合 ControlNet 与 IP-Adapter，共同控制扩散过程中的人脸特征。官方支持 8 种预设风格，并且兼容 PhotoMaker Styler。项目地址在这里：`https://github.com/ZHO-ZHO-ZHO/ComfyUI-InstantID`

其实整个 AI 换脸领域更新非常迅速，从 roop、Reactor，到 ipadapter-faceid、PhotoMaker、InstantID，新工具层出不穷。目前在脸部风格迁移方面，LoRA 训练已经不是主角了，faceID、InstantID 和 IPA 成了主流方式。而最新版的 InstantID 只需要一张图就能完成身份保持生成，相似度极高。经过多轮实测，它的换脸效果确实比 faceID 更强。

### 安装与要求

推荐直接用 ComfyUI Manager 安装。在管理器中搜索「InstantID」，选择第一个结果安装，然后重启 ComfyUI。

使用前有几个硬性条件：

- 必须安装 InsightFace 模型（所有换脸插件基本都有这个依赖）。
- 只支持 SDXL 系列大模型。
- 显存至少 12G，要求较高。

### 风格与工作流

官方提供的 8 种风格包括：No style、Watercolor、Film Noir、Neon、Jungle、Mars、Vibrant Color、Snow、Line art。

作者提供了两种工作流：一种是基础版，另一种是风格化版（增加了艺术可视化节点）。模型下载后要放到 `\ComfyUI\custom_nodes\ComfyUI-InstantID\checkpoints` 目录下。具体来说：

- 从 `InstantID/ControlNetModel` 下载 `config.json` 和 `diffusion_pytorch_model.safetensors`，填入「InstantID ControlNet Loader」节点。
- 从 `InstantID/ip-adapter` 下载 `ip-adapter.bin`，填入「IPAdapter InstantID Loader」节点。
- 从 `DIAMONIK7777/antelopev2` 下载所有模型，放入 `ComfyUI//custom_nodes/ComfyUI-InstantID/models/antelopev2`。

ControlNet 模型和 IPAdapter 模型都可以在 Hugging Face 上找到对应链接。

**基础工作流用法**：第一个加载器指向本地 ControlNet 模型目录，第二个加载器选择 SDXL 大模型，第三个加载器指定 IPAdapter 模型。在提示词风格化节点里，可以自由切换不同风格。第一张图放人脸，第二张图控制脸部位置。你甚至还能固定两个 ref image，让两张人脸按比例融合。

**风格化工作流**：比基础版多了一个可视化风格节点。中间的模型加载器通常默认去网上下载，你也可以换成从本地模型库读取。节点一共有两个：第一个控制艺术家风格，第二个控制艺术运动。试着切换不同风格，你会看到完全不同的画面表现。

工作流名称分别为 `InstantID基础.json` 和 `InstantID风格化.json`。

---

## AnimateDiff 文生视频工作流

### AnimateDiff 是什么？

AnimateDiff 是一个能将文本转图像模型扩展到动画领域的工具，核心特点是无需针对每个场景做精细调参，就能生成动态效果。通俗点说，它把你的想象力从静态图片提升到了动态视频。随着 Stable Diffusion 以及 LoRA、DreamBooth 等个性化技术的成熟，人人都能做出高质量图像，而 AnimateDiff 正是把静态图像与运动结合起来的那把钥匙。

它能做的事很多，比如：

- **动画创作**：输入文字，把静态图变成动态图，为创意表达打开新维度。
- **视频制作**：视频创作者可以用文字描述直接生成动画素材，极大丰富视频内容。

还记得去年抖音上很火的那个“一个女孩/一个男孩的一生”系列视频吗？那种丝滑流畅的效果，就是用 ComfyUI + AnimateDiff 做出来的。

### 节点安装

需要安装以下几组插件：

- `ComfyUI-AnimateDiff-Evolved`：加载 AnimateDiff 模型的核心节点。
- `ComfyUI-VideoHelperSuite`：负责加载视频、把多张图片合成视频。
- `ComfyUI-Advanced-ControlNet`：用于在 AnimateDiff 中通过 ControlNet 控制动画中对象的动作。

三个插件都可以在 ComfyUI Manager 里搜索安装，完毕后放到 `custom_nodes` 目录，并重启 ComfyUI。

### 模型下载

- **大模型**：推荐使用真人写实模型，比如 `majicMIX realistic 麦橘写实`（可在哩布哩布找到）或 `Dreamshaper 8`（Civitai 下载）。如果不知道选什么，直接去看哩布排行榜前排的模型就对了。下载好的模型放到 `ComfyUI > models > checkpoints`。
- **动态特征模型**：官方提供了多个运动模块，例如 `mm_sd_v14`、`mm_sd_v15`、`mm_sd_v15_v2` 和 `V3_sd_v15_mm`，建议优先选择 `mm_sd_v15_v2` 和 `V3_sd_v15_mm`，并放入 `ComfyUI/custom_nodes/ComfyUI-AnimateDiff-Evolved/models` 目录。
- **运动 LoRA（可选）**：如果你希望影响基于 v2 的运动模块，可以额外下载 motion LoRA，放在 `ComfyUI/custom_nodes/ComfyUI-AnimateDiff-Evolved/motion-lora` 目录。
- **VAE 模型**：放到 `ComfyUI > models > vae` 目录，比较常用的是 `8400` 这个 VAE。
- **ControlNet 模型**：放到 `ComfyUI > models > controlnet`。如果已经和本地 WebUI 共用模型目录，这一步可以跳过。

### 使用 AnimateDiff 制作视频

核心节点就是 `AnimateDiff Loader`。它的输入参数包括：

- `model`：传入 SD 的 checkpoint 模型。
- `context_options`：可选的上下文窗口，如果传入，动画总长度不再受限；如果不传，动画长度会被限制在 24 或 32 帧（具体取决于运动模块）。
- `motion_lora`：可选的运动 LoRA，传入后会影响运动效果。
- `motion_model_settings`：影响运动模型的可选设置。
- `model_name`：选择要使用的运动模型。
- `beta_schedule`：噪声调度器，`sqrt_linear` 是 AnimateDiff 的预期用法，饱和度高；也可以试试 `linear`，可能有意想不到的效果。
- `motion_scale`：控制运动量大小——小于 1 时动作更少，大于 1 时动作更大。

输出是一个 `MODEL`，注入采样器后就能执行 AnimateDiff 功能。

接着是 `AnimateDiff LoRA Loader`，它允许向运动模型插入 LoRA。当前运动 LoRA 只支持基于 v2 的运动模型，而且不会影响采样速度，因为模型加载后这些值就被冻结了。已知支持 v2 的模型包括 `mm_sd_v15_v2`、`mm-p_0.5.pth` 和 `mm-p_0.75.pth`。它的输入有：

- `lora_name`：选择放在 `motion-lora` 目录中的 LoRA 文件。
- `强度`：控制效果强弱，值太大会导致渲染画面出现伪影。
- `prev_motion_lora`：可以把多个 LoRA 堆叠起来。

工作流中还有其他常见节点：

- **模型加载节点**：文生图的基础模块，记得区分 SD1.5 和 XL 模型，并加载对应 VAE。相关模型必须先放到指定文件夹，否则会报错。
- **CLIP 提示词节点**：输入正向和负向提示词。
- **ControlNet 节点**：标准设置，按需选择 `openpos`、`tile`、`depth`、`lineart` 等型号。
- **FizzNodes 提示调度器**：其中 `BathPromptSchedule` 的 `pre_text` 用来放前置文本（比如正向质量提示词），`app_text` 放后续文本。
- **K 采样器节点**：参数方面，`Steps` 一般设为 20-30 步，如果使用 LCM LoRA 则只需 2-5 步；`CFG` 可以适当调高；`Sampler` 的选择要看你是写实风格还是二次元风格，不同画风有不同适合的采样器。

---

掌握到这一步，你已经从 ComfyUI 的基础用户迈向进阶玩家了。ControlNet 让你控制画面结构，IPAdapter 让你迁移风格、换脸，InstantID 帮你单图保持身份，AnimateDiff 则让画面动起来。把这些工作流组合起来，再融入你自己的创意，完全可以做出极具个人风格的作品。接下来的挑战，就看你自己的想象力有多大了。

先看 Denoise（降噪）。这个参数绝大多数时候锁死在 1 就好，唯一例外是 Vid2Vid——做图生视频时把它调低一点，成品会更贴近原始画面。

image.png

图像保存节点

image.png

下面是输出节点，所有结果最终都会存进这个路径：

image.png

记得检查 Save Image 节点的配置，否则生成结果可能不会落到你想要的文件夹。

合并节点默认生成的是 GIF 动画。这里提前打个预防针：GIF 画质通常远不如单帧，所以预览时觉得不好看别急着下结论——放进视频里可能完全是另一种观感。

几个参数过一下：
- frame_rate：控制 GIF 的播放帧率。
- loop_count：循环播放几轮，填 0 就是不限次数。
- format：切换输出格式，比如 GIF、MP4。
- pingpong：开启后画面播完会倒放回来，不是简单单向循环。
- save image：单独保存某帧为静态图。视频不像图片自带元数据，所以如果你没另存图片，这算是留下工作流痕迹的简便办法。

开始生成视频

按下 Queue Prompt，任务就开始跑了。生成进度在 KSampler 节点里看，绿色进度条会一直往前走。

image.png

ComfyUI 的 Windows 终端窗口也会同步显示进度和报错信息：

image.png

跑完之后，AnimateDiff Combine 会自动把帧组装成视频。

Animate文生视频.png

image.png

aaa_readme_00001.mp4

「一个女孩的一生」案例拆解

工作流名称：一个女孩的一生 工作流

这套案例的机制很直白：不同时间段喂给模型不同的画面描述，让角色随着年龄推进自然变化。提示词与帧数的对应关系如下：

```
"0" : "a new born baby girl lying on a crib crying, top view",
"10" : "a new born baby girl lying on a crib crying, top view",
"20" : "a 5 years old toddler",
"30" : "a 5 years old toddler",
"40" : "10 year old girl running",
"50" : "10 year old girl running",
"60" : "20 year old woman graduates from college, on campus",
"70" : "20 year old woman graduates from college, on campus",
"80" : "25 year old woman working in office, professional suit",
"90" : "25 year old woman working in office professional suit",
"100" : "35 year old woman holding a baby, casual clothing",
"110" : "35 year old woman holding a baby, casual clothing",
"120" : "50 year old woman, looking at viewer, casual clothing",
"130" : "50 year old woman, looking at viewer, casual clothing",
"140" : "80 year old woman, looking at viewer, casual clothing",
"150" : "80 year old woman, looking at viewer, casual clothing",
"160" : "90 year old woman, top view, lying on death bed, hospital clothing, eyes closed",
"170" : "90 year old woman, top view, lying on death bed, hospital clothing, eyes closed"
```

aaa_readme_00001.mp4

AnimateDiff 的组合方式远不止这个例子。最方便的一点是：文生图里能用的工作流，基本都能平移到 AnimateDiff——只要在 model 后面再接一个 motion module 和 motion lora。另外要注意，SD checkpoint 如果选的是 SDXL，motion module 也得挑支持 SDXL 的版本。

SVD：图生视频工作流

Stable Video Diffusion，也就是大家常说的 SVD，背后的公司是 Stability AI——没错，就是 Stable Diffusion 那个团队。官网 https://www.stablevideo.com/ 每天送 40 积分，跑一张图花 10 积分，等于每天免费额度能出 4 张。更吸引人的是它背后的训练规模：初版就用了 5.7 亿个视频片段，累计时长 212 年。SVD 同样支持在 ComfyUI 本地部署，部署完成后就不再受免费额度限制。

image.png

工作流名称：ComfyUI+SVD文生图+图生视频 工作流

2）需要下载的模型：

- svd.safetensors（14 帧）
- svd_xt.safetensors（25 帧）
- svd_xt_1_1.safetensors（最新版）

下载地址：
https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt-1-1/tree/main
https://huggingface.co/stabilityai/stable-video-diffusion-img2vid/tree/main

本地跑的话，显存最低 12G；达不到就建议改用云端方案。模型放 ComfyUI/models/checkpoints 即可；如果和 webUI 共用模型，放到 SD-Stable-diffusion 模型文件夹。

3）使用流程

核心节点是 SVD，在节点面板里走“条件 → 视频模型 → SVD_图像到视频_条件”就能找到。

3）文生图工作流

先用 XL 大模型画一张图，再交给 SVD 转成视频。

Ko4Pbq8isoqfqBx2c1ocssdhneh.webp

4）图生图工作流

直接上传一张现有图片，参数基本不用动。

Mb3PbBCzmokxcPx7jrqcDQVfnpb.webp

5）参数说明

- video_frames：生成总帧数。svd 和 svd_xt 两个模型分别对应 14 帧、25 帧。
- motion_bucket_id：数字越大，画面越“爱动”，默认就够用。
- fps：数值越高，播放越顺畅。
- cfg：推荐 2.5～5 区间。

ASqUbcEv1ocgC3xvCEYcR4U2nJb.webp

H3ZxbMGsioI3MlxopoScam2dnmc.webp

最后是使用条件——SVD 模型跑起来至少要 8G 显存。

SVD_00003.mp4

SVD_00012.mp4

照片秒变卡通手办：《CuteYou!》原创工作流

《CuteYou!》出自 rui400 之手，他靠这套流程拿下了 OpenArt 比赛冠军。整个工作流只需要一张照片，就能生成专属的卡通手办造型。

不过它有一定门槛：建议先把前面几套 ComfyUI 工作流都玩熟，再来挑战这个。

OpenArt 地址：https://openart.ai/workflows/rui400/cute-you/OWYLMYqWMViEeZXLjtqf
B站教程：https://www.bilibili.com/read/cv28500125/

CuteYou工作流使用帮助

cuteyou.jpg

工作流名称：cute-youcreate-your-cartoon-likeness-using-1-photo 工作流

e88a6d0b5537da08e9ca52f20e616b2010570268.gif@1256w_1256h_!web-article-pic.webp

到这里，本手册的知识点就全部讲完了。接下来的路就靠你自己走——按实际需求去拼装、改造工作流，顺便想想 ComfyUI 身上的变现机会。

第六章节：ComfyUI的几种变现场景

AI 写真是最容易上手的一类。用一键工作流批量换脸、换场景，接一单能收到几十到几百块。

11aa517f4a990d15801f632b543fa05.jpg

定制工作流则面向 B 端客户，比如帮人做一套室内设计流程或视频生产流程，报价通常从几千元起。

做会员付费的也不少：基础工作流免费放出来当诱饵，高级内容收费。抖音、B 站很多 UP 主都走这套路——免费资料引流到私域，再靠会员费赚钱。

卖工作流更直接，📕、闲鱼上不少店铺在卖，价格从几百到几千元不等。

18678a6894539dbecc52bf66c79c440.jpg

image.png

附录：常用插件

ComfyUI 的生态离不开插件，下面按用途整理一份清单。

ComfyUI-Manager 用来管理工作流节点，必装。AIGODLIKE-ComfyUI-Translation-main 负责界面汉化，装好后进设置选中文就行，也是必装。Custom-Scripts 同样列为必装。

风格方面，sdxl_prompt_styler 可以自定义提示词的风格样式，让生成结果更有创造性；OneButtonPrompt 让你直接用中文写提示词；AlekPet 提供中文翻译节点。

视频方向的插件是 ComfyUI-AnimateDiff-Evolved，专门供 AnimateDiff 生成视频使用。面部修复找 ComfyUI-Impact-Pack；反推提示词用 ComfyUI-WD14-Tagger；画质不够清晰就靠 UltimateSDUpscale 做高清放大；workspace-manager 则用来整理和切换工作流。

这些插件都能在 GitHub 上找到，按说明下载安装即可。

手册配套工作流

手册里用到的所有工作流我都打包放网盘了，练习时可以打开来对照着看。

1.基础工作流：文生图，图生图，面部修复，lora接入，高清修复，效率工作流
2.进阶工作流：Ip-Adapter、Controlnet、AnimateDiff动画、SVD文生视频、一个女孩的一生等

网盘地址：https://pan.quark.cn/s/444d90d4abc9

官方示例工作流

ComfyUI 官方也有现成的工作流资源。打开 GitHub 上的 ComfyUI_examples 页面就能找到：

https://comfyanonymous.github.io/ComfyUI_examples/

image.png

官方准备了不少常用工作流，用法非常简单：保存示例图片，拖进 ComfyUI 窗口，它会自动还原出整个工作流。

OpenArt.ai

OpenArt.ai 是一个在线 AI 绘画与图像生成平台，用 AI 来创作或编辑图片都很方便。它的用户群相当广：画师、设计师、作家、游戏开发者、市场运营都能在这里找到趁手的 AI 图像生成器。网站上还有大量海外工作流，比如之前很火的“一个女孩的一生”。

https://openart.ai/workflows/dev

image.png

image.png

欢迎链接作者

最后按惯例介绍一下自己：我是行者，AI赚钱初创合伙人。👸号“细节控”由我主理。如果你想一起研究 AI 绘画、AI 视频、ComfyUI 工作流的用法和变现路子，欢迎来聊。

我的VX：joshes