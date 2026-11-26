# AI绘画进阶：MJ自动化工作流与SD核心参数全解

02期9月19日《AI绘画航海》直播配套笔记

本文对应9月19日第02期「AI绘画航海」直播，时长约两个半小时。建议你在观看直播回放时对照阅读，学习效果会更好。

# Midjourney全自动化流程

💡 提醒：全程都需要科学上网工具

## MJ提示词自动归档

提示词管理工具地址：https://www.prompt2notion.com/

[PRE0]

操作路径：点击右上角卡片插件 → 选择“连接Notion”（若尚未注册Notion账号，请先完成注册）

[PRE1]

点击“下一步”

[PRE2]

勾选第一个选项

[PRE3]

打开右上角 P2N 插件的选项设置

[PRE4]

在参数设置中，开启第二行选项后，保存的提示词会自动转为中文。此时你需要点击“Get it here”来获取并配置 Imgur ID：

https://dubble.so/guides/how-to-get-imgur-client-id-purlxhv84a0m3mlsiak7

[PRE5]

配置完成后，可在此路径查看你的 ID：Settings → applications

[PRE6][PRE7]

前往 P2N 模板页面查看详情：

[PRE8]

进入“P2N Template（模板库）”页面后，你可以自定义模板名称、编辑描述、浏览与新增提示词、修改已有内容，也能查看已收藏图片，甚至一键导出整个库，支持 PDF、HTML、Markdown、CSV 等格式。

模板库地址：https://www.notion.so/

在该页面能清晰看到完整的提示词内容。右上角小三角形“导出”按钮，我个人推荐选择 CSV 格式导出。

[PRE9]

🎁 福利包：蕃茄团队整理的 200+ 条高质量提示词

夸克网盘：https://pan.quark.cn/s/3ac28befa1d4

## MJ提示词智能生成

### 基于 GPT-4 高级数据分析

[PRE10]

### 上传素材，输入指令

这是 Midjourney AI 绘图的提示词。我非常喜欢这些提示词，请你分析其中的创作逻辑与规律，帮我生成风格相近、效果更优的提示词。

[PRE11]

请帮我生成 10 条关于[XXX] 的提示词，每条都必须包含[XXX]，画面比例统一为 --ar 3:4，生成内容不要出现 ""、[]、. 等符号，提示词需使用英文编写，且与之前生成的不得重复。

[PRE12]

如果你有更高效的指令写法，欢迎告诉我。

## MJ自动生图与批量下载

⚠️ 注意事项：
- 频繁使用可能导致账号被封，请适度操作
- 必须为 Midjourney 付费用户
- 请留意 Fast 模式剩余时间
- 插件运行期间不要切换频道，否则可能出现“排队已满（Queue full）”等报错
- 插件工作时可以随时点击右上角关闭按钮，不影响任务进行，也可随时重新打开
- 插件运行期间请勿刷新页面或关闭浏览器标签，否则任务会丢失
- 更新插件后请重新刷新网页，功能才会生效

### 安装谷歌浏览器插件

插件官网：https://autojourney.kingback.app/
使用指南：https://autojourney.kingback.app/guide#%E6%8F%92%E4%BB%B6%E4%BB%8B%E7%BB%8D

[PRE13]

### 提示词模板

支持格式化批量生成提示词

[PRE14]

[PRE15]

[PRE16]

### AI 生词功能

该功能需要绑定 POE 才能使用

[PRE17]

### 批量出图与下载

[PRE18]

# Stable Diffusion 基础操作实战

## 本地与云端部署方案

秋叶一键启动包教学视频：https://www.bilibili.com/video/BV1iM4y1y7oA/?spm_id_from=333.999.0.0&vd_source=b536749ded7d5a15b42517ed9cd66120

软件下载：https://pan.quark.cn/s/d6ee9d78dc5f

云端部署方案：stablle diffusion云部署与基础参数介绍 https://s0xpyu2kpl6.feishu.cn/docx/CAoJdjOX5ol1lmxjUWXclsmNnQe?from=from_copylink

遇到问题可加入秋叶交流频道：https://qun.qq.com/qqweb/qunpro/share?_wv=3&_wwv=128&appChannel=share&inviteCode=1XbKiA80873&businessType=9&from=181074&biz=ka&mainSourceId=share&subSourceId=others&jumpsource=shorturl#/pc

## 界面基础

[PRE19]

### 图片信息读取

通过读取图片信息，可以快速复制 C 站图片的参数

https://pic.imgdb.cn/item/65096ba0c458853aef25474d.png

[PRE20]

## XYZ 参数对比

利用 XYZ 脚本可快速对比不同参数的效果

[PRE21]

[PRE22]

## 采样器深度解析

采样器详细说明，最实用的内容放在了最后一张图

[PRE23]

采样器完整列表

[PRE24]

老派采样器：
- A 代表祖先采样器，无法收敛，每一步都带有随机性
- Eular（不带 a）可收敛，采样步数增加后画面会趋于一致
- 可收敛的优点是画面稳定，朝着目标方向生成
- 不可收敛的优点是增加随机性，能丰富画面细节

[PRE25]

2022 年发布的 DPM 算法：
- 建议直接跳过 DPM FAST，基本难以生成理想效果
- DPM adaptive 效果不错，但渲染时间很长，不建议使用

[PRE26]

二代算法耗时较长，提升幅度有限，使用一代即可

[PRE27]

Karras 在 8 步之后相比原生算法噪点更少，可用更少的采样步数获得更清晰的画面

[PRE28]

2M 是 2S 的改良版本，因此 2S 可以删除

[PRE29]

2023 年新增采样器

[PRE30]

## VAE 使用指南

原版 VAE 可在秋叶本地包中下载，主要通过哈希值识别

[PRE31]

VAE 就像图片滤镜，下面是使用 VAE 与不使用 VAE 的效果对比

[PRE32]

[PRE33]

C站地址：https://civitai.com/

不同模型搭配哪个 VAE，可以在 C 站查询

[PRE34]

[PRE35]

## Lora 模型解读

Lora 相当于模型的“皮肤”

[PRE36]

[PRE37]

Lora 支持多个叠加使用，总权重为 1，示例：
<lora:fashionGirl_v50:0.6> <lora:koreanDollLikeness_v10:0.4>

## 图片放大算法

[PRE38]

- “R-ESRGAN 4x+”适合写实风格图片
- “R-ESRGAN 4x+ Anime6B”适合二次元图片
- 其他算法可在 Hugging Face 下载：https://huggingface.co/
- 4x 和 8x 放大模型已存入网盘，自行下载

「蕃茄 AI 破局分享文件库」链接：https://pan.quark.cn/s/3ac28befa1d4

- “4x-UltraSharp”细节更清晰，且无过度锐化问题
- “4x-UltraSharp”整体效果较好
- “8x_NMKD-Superscale_150000_G”色调偏冷
- “8x_NMKD-Typescale_175k”相比 4x 放大器，皮肤噪点更多，是否使用取决于你需要的真实度
- “16xPSNR”生成速度较慢，且效果相对 8x 提升不明显，不推荐使用

[PRE39]

## 批量作图

蕃茄批量提示词生成器存放在以下网盘：

「蕃茄 AI 破局分享文件库」链接：https://pan.quark.cn/s/3ac28befa1d4

## SDXL 模型部署

模型文件已放入网盘：

「蕃茄 AI 破局分享文件库」链接：https://pan.quark.cn/s/3ac28befa1d4

sd_xl_base_1.0 放置路径：
.\\sd-webui-aki\\sd-webui-aki-v4.2\\models\\Stable-diffusion

sdxl_vae 放置路径：
:\\sd-webui-aki\\sd-webui-aki-v4.2\\models\\VAE

原图预览：https://pic.imgdb.cn/item/650a53bdc458853aef48f3b0.jpg

注意：微信内无法打开该链接，请复制到电脑浏览器中查看

[PRE40]