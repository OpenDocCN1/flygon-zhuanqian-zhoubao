# AI人像写真实操笔记：提示词库、Instant_ID换脸教程与变现路径

## 一、精选人像写真提示词

### 赛博时代广场人像
主体为一位面部细节精致的年轻女性，背景设定在繁华的时代广场，整体呈现赛博朋克风格，光影戏剧性十足，画风参考Bill Sienkiewicz，并叠加SimplepositiveXLv1模型（权重0.7）。

负面提示词：屏蔽最差画质、低画质、插画、3D、二维画、卡通、素描，以及露齿、张嘴等问题。

参数配置：步数30，VAE使用sdxl_vae.safetensors，尺寸768×1280，种子1071333911，底模XXMix_9realisticSDXL_v1.71，版本v1.6.0，采样器Restart，VAE哈希551eac7037，CFG系数8，Clip跳过2层，模型哈希a94255c529，人脸修正模型face_yolov8n.pt。

### 湿身水滴人像
一位少女，T恤被水浸透并附着细小水滴，飞溅效果细节丰富，超现实感与强烈光影对比，带有胶片质感与Lo-fi复古氛围，摄影风格融合Brandon Woelfel与Ryan McGinley的特色。

负面提示词：同前，屏蔽低画质、插画、3D、二维画、卡通、素描，以及露齿、张嘴等问题。

参数配置：步数28，VAE使用sdxl_vae.safetensors，尺寸768×1280，种子2817849521，底模XXMix_9realisticSDXL_v1.71，版本v1.6.0，采样器Restart，VAE哈希551eac7037，CFG系数10，Clip跳过2层，模型哈希a94255c529。

### 夕阳光影人像
少女肖像，以夕阳为背景，细节细腻，呈现超现实光影效果，带有Lo-fi胶片质感与Kodak电影色调，致敬Brandon Woelfel与Ryan McGinley的摄影美学。

负面提示词：除常规低质量、插画、3D、卡通等外，进一步屏蔽形变、畸形、解剖错误、多余或缺失肢体、手指手部畸形、断肢、模糊、切割、纹理、水印、文字等问题。

参数配置：步数30，VAE使用sdxl_vae.safetensors，尺寸768×1280，种子1047496583，底模XXMix_9realisticSDXL_v1.71，版本v1.6.0，采样器Restart，VAE哈希551eac7037，CFG系数10，Clip跳过2层，模型哈希a94255c529，同时启用人脸修正与手部修正（面部模型face_yolov8n.pt，手部模型hand_yolov8n.pt，置信度0.3，膨胀/腐蚀32，掩模模糊4，重绘 padding 32，去噪强度分别为0.4与0.25）。

### 美妆广告特写
特写镜头，女性涂抹红色口红并佩戴耳饰，面部轮廓丰满立致，呈现美妆广告质感，灵感来源于 Zhang Shuqi 的艺术风格，佩戴珍珠耳环，肌肤水润有光泽，参考Shinji Aramaki、Kimi Takemura等人的人像特写构图，适合产品摄影。

负面提示词：屏蔽低画质、插画、3D、二维画、卡通、素描，以及露齿、张嘴等问题。

参数配置：步数28，VAE使用sdxl_vae.safetensors，尺寸768×1280，种子2765258346，底模XXMix_9realisticSDXL_v1.71，版本v1.6.0，采样器Restart，VAE哈希551eac7037，CFG系数7，Clip跳过2层，模型哈希a94255c529。

## 二、主题写真风格速览

以下是部分已备案的主题方向及其核心视觉描述：

- **森鹿之灵**
- **冰雪奇缘**：一名7岁中国女童，身穿梦幻浅蓝色冰雪公主裙，裙摆点缀闪亮宝石，正与雪人愉快互动。背景为冰雪城堡，呈现半透明渐变，城堡宏伟壮观，天空中雪花飘落。采用《冰雪奇缘》主题风格的高清人像特写，画面比例5:7，Midjourney v6，风格化数值250。
- **梦幻写真**
- **金龙贺新年**
- **爱丽丝梦游仙境**
- **折射灯写真**
- **女刺客**：一位3岁中国女孩的动态动作照，身穿混合了和服元素的红色武士甲胄，未持武器，外形俏皮可爱，头发扎成高马尾并以红色绳带缠绕，眼周有独特线条，皮肤细腻真实，手持武士刀，姿态动感，身材比例修长，气场十足，背景是铁匠铺与熔融金属，大风呼啸，参数--c 0，比例5:7，风格化250，Midjourney v6。
- **新年男**
- **黑色婚纱**
- **杂志写真大片**：时尚杂志大片风格，中国时尚女孩，短白发，目光锐利，身穿迷彩夹克，搭配银色链条饰品与叠穿牛仔装，背景是黄昏沙漠中的三角形霓虹灯，色调为深蓝与紫色，营造动态且前卫的情绪，参数--s 250，Midjourney v6，比例5:7。
- **青衫映雪**

每个主题均配有对应参考图，可直接用于风格参考或二次创作。

## 三、进阶篇：Stable Diffusion 瞬间换脸环境搭建

### 环境准备
将秋叶模拟器更新至最新版本，启动 WebUI 后进入 ControlNet 面板，即可看到 Instant_ID 选项。整个换脸工作流需要调用两次 Instant_ID。

### 模型下载与重命名
访问 GitHub 讨论页面获取模型文件：https://link.zhihu.com/?target=https%3A//github.com/Mikubill/sd-webui-controlnet/discussions/2589

- 第一个文件下载完成后，原名为 ip-adapter.bin，需重命名为 ip-adapter_instant_id_sdxl.bin。
- 第二个文件下载完成后，原名为 diffusion_pytorch_model.safetensors，需重命名为 control_instant_id_sdxl.safetensors。

这两个 ControlNet 组件必须配合使用：一个负责锁定并记住人脸特征，另一个负责确定人脸置换位置，通过一系列算法实现无痕换脸。

使用时，点击 Model 旁边的爆炸图标会自动下载其他相关模型。若电脑无法下载，请检查是否开启了科学上网工具。也可通过以下 HuggingFace 镜像地址获取：https://huggingface.co/DIAMONIK7777/antelopev2/tree/main

若不方便使用代理，可以通过提供的备用链接进行下载。下载成功后，确认以下路径下存在五个模型文件：
extensions\sd-webui-controlnet\annotator\downloads\insightface\models\antelopev2

## 四、方案价值与变现路径

这份资料由“小石”在春节假期连续几天整理与调试而成，核心价值在于：

- 极为全面的Midjourney人像提示词集合
- 手把手、零基础友好的Stable Diffusion插件安装教学
- 小石花费数天调试得出的适合人像换脸的参数配置
- 持续更新的换脸图片模板库
- 快速启动线上线下人像写真摆摊业务的实操能力，助力赚钱

文档还涵盖了 inpaintanything 插件的安装方法，适合希望深耕AI绘画写真领域的创作者。

AI绘画写真，加油！一起学习，共同进步。

商务合作与联系：西羊石AI视频 aaxiaoshi666