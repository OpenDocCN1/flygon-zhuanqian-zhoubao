# AI绘画进阶：MJ自动化工作流与SD核心参数全解

02期9月19日《AI绘画航海》直播配套笔记

本文对应9月19日第02期「AI绘画航海」直播，时长约两个半小时。建议你在观看直播回放时对照阅读，学习效果会更好。

# Midjourney全自动化流程

💡 提醒：全程都需要🪜工具

## MJ提示词自动归档

提示词管理工具地址：https://www.prompt2notion.com/

![](img/f0bacf868bae9aa90f49aba929f2ac4c.png)

操作路径：点击右上角卡片插件 → 选择“连接Notion”（若尚未注册Notion账号，请先完成注册）

![](img/2d7522de21b83bda95846479d9d311c0.png)

点击“下一步”

![](img/ba9184953bedd9add558a9592fbc4abb.png)

勾选第一个选项

![](img/716b780b431875ece29bf514c8cdc893.png)

打开右上角 P2N 插件的选项设置

![](img/e1a69a475a4fa7963e6a07665ce4a480.png)

在参数设置中，开启第二行选项后，保存的提示词会自动转为中文。此时你需要点击“Get it here”来获取并配置 Imgur ID：

https://dubble.so/guides/how-to-get-imgur-client-id-purlxhv84a0m3mlsiak7

![](img/4aab7a8fdb5c392604287c942dbcc828.png)

配置完成后，可在此路径查看你的 ID：Settings → applications

![](img/0744bf044f1b1f53a16214ef70efbcdb.png)![](img/8776e30c7ccca9a10e2b4cd7590f167c.png)

前往 P2N 模板页面查看详情：

![](img/46b757448e66eb852e596f780f77dc4e.png)

进入“P2N Template（模板库）”页面后，你可以自定义模板名称、编辑描述、浏览与新增提示词、修改已有内容，也能查看已收藏图片，甚至一键导出整个库，支持 PDF、HTML、Markdown、CSV 等格式。

模板库地址：https://www.notion.so/

在该页面能清晰看到完整的提示词内容。右上角小三角形“导出”按钮，我个人推荐选择 CSV 格式导出。

![](img/e5c0a41f2a0ec3fc0248a487a7557cc0.png)

🎁 福利包：蕃茄团队整理的 200+ 条高质量提示词

夸克网盘：https://pan.quark.cn/s/3ac28befa1d4

## MJ提示词智能生成

### 基于 GPT-4 高级数据分析

![](img/c5c7acfec173dc8f2bafe3662731ab00.png)

### 上传素材，输入指令

这是 Midjourney AI 绘图的提示词。我非常喜欢这些提示词，请你分析其中的创作逻辑与规律，帮我生成风格相近、效果更优的提示词。

![](img/f24a99973add8261bde52620d6dbb6d2.png)

请帮我生成 10 条关于[XXX] 的提示词，每条都必须包含[XXX]，画面比例统一为 --ar 3:4，生成内容不要出现 ""、[]、. 等符号，提示词需使用英文编写，且与之前生成的不得重复。

![](img/7639929c2f82cdcfcb8e12f210c77989.png)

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

![](img/98720d8a0a5321b432f75f52b73ac25a.png)

### 提示词模板

支持格式化批量生成提示词

![](img/8f65869cf766011059eaca08e1f4ee06.png)

![](img/02b3a9b8f4311bed299a92cf4323e53b.png)

![](img/2086b62f01345e609cf4ce2ff21e1ff5.png)

### AI 生词功能

该功能需要绑定 POE 才能使用

![](img/4021d96bd69f825856d49bb3b7cf31cc.png)

### 批量出图与下载

![](img/fd8c3db6840e0342d909a76816d89d2f.png)

# Stable Diffusion 基础操作实战

## 本地与云端部署方案

秋叶一键启动包教学视频：https://www.bilibili.com/video/BV1iM4y1y7oA/?spm_id_from=333.999.0.0&vd_source=b536749ded7d5a15b42517ed9cd66120

软件下载：https://pan.quark.cn/s/d6ee9d78dc5f

云端部署方案：stablle diffusion云部署与基础参数介绍 https://s0xpyu2kpl6.feishu.cn/docx/CAoJdjOX5ol1lmxjUWXclsmNnQe?from=from_copylink

遇到问题可加入秋叶交流频道：https://qun.qq.com/qqweb/qunpro/share?_wv=3&_wwv=128&appChannel=share&inviteCode=1XbKiA80873&businessType=9&from=181074&biz=ka&mainSourceId=share&subSourceId=others&jumpsource=shorturl#/pc

## 界面基础

![](img/404d43061e86dcf27ee9a741df09e22d.png)

### 图片信息读取

通过读取图片信息，可以快速复制 C 站图片的参数

https://pic.imgdb.cn/item/65096ba0c458853aef25474d.png

![](img/190c0b2cb8a2024f4b831e72a1fd7c63.png)

## XYZ 参数对比

利用 XYZ 脚本可快速对比不同参数的效果

![](img/11043e14897aa2cbbdb004f5d4d7a55e.png)

![](img/62ae398e105bd4ce574ac751560eb5aa.png)

## 采样器深度解析

采样器详细说明，最实用的内容放在了最后一张图

![](img/f52aba90c5af8fcb7319c7aed6f9144f.png)

采样器完整列表

![](img/0dcf406c6974f6a1ad1502ab18fee5e0.png)

老派采样器：
- A 代表祖先采样器，无法收敛，每一步都带有随机性
- Eular（不带 a）可收敛，采样步数增加后画面会趋于一致
- 可收敛的优点是画面稳定，朝着目标方向生成
- 不可收敛的优点是增加随机性，能丰富画面细节

![](img/9d55431f0af07677029f02c4d697914f.png)

2022 年发布的 DPM 算法：
- 建议直接跳过 DPM FAST，基本难以生成理想效果
- DPM adaptive 效果不错，但渲染时间很长，不建议使用

![](img/1738d7d93ae4966fa15cd800b8a394ae.png)

二代算法耗时较长，提升幅度有限，使用一代即可

![](img/8e82aa5dd0c12db0cdbda48321112b5f.png)

Karras 在 8 步之后相比原生算法噪点更少，可用更少的采样步数获得更清晰的画面

![](img/1fe80b70c018b3ade284537a9f9cf72f.png)

2M 是 2S 的改良版本，因此 2S 可以删除

![](img/252a659b0743ddcac2dbd1fc0b00a2eb.png)

2023 年新增采样器

![](img/de380dcb3d9f23bbf7a0e8a2c270753f.png)

## VAE 使用指南

原版 VAE 可在秋叶本地包中下载，主要通过哈希值识别

![](img/974934108873a77d7aedb9d7491f66eb.png)

VAE 就像图片滤镜，下面是使用 VAE 与不使用 VAE 的效果对比

![](img/d03fbef6afb1c68d0c09d6f233da4979.png)

![](img/4955808c5e7dfa097c1b3c6e0717450e.png)

C站地址：https://civitai.com/

不同模型搭配哪个 VAE，可以在 C 站查询

![](img/7d175add3f2c4915ee27e2e57020a9ab.png)

![](img/c6a513c7c1dff056567d2b404816a4bb.png)

## Lora 模型解读

Lora 相当于模型的“皮肤”

![](img/7cc08db3af52f18b785e29185b37fc58.png)

![](img/9aaea0d5e87a2d0405c97d14d445f206.png)

Lora 支持多个叠加使用，总权重为 1，示例：
<lora:fashionGirl_v50:0.6> <lora:koreanDollLikeness_v10:0.4>

## 图片放大算法

![](img/a3adf54f365b692da89874666573fbac.png)

- “R-ESRGAN 4x+”适合写实风格图片
- “R-ESRGAN 4x+ Anime6B”适合二次元图片
- 其他算法可在 Hugging Face 下载：https://huggingface.co/
- 4x 和 8x 放大模型已存入网盘，自行下载

「蕃茄 AI 赚钱分享文件库」链接：https://pan.quark.cn/s/3ac28befa1d4

- “4x-UltraSharp”细节更清晰，且无过度锐化问题
- “4x-UltraSharp”整体效果较好
- “8x_NMKD-Superscale_150000_G”色调偏冷
- “8x_NMKD-Typescale_175k”相比 4x 放大器，皮肤噪点更多，是否使用取决于你需要的真实度
- “16xPSNR”生成速度较慢，且效果相对 8x 提升不明显，不推荐使用

![](img/4bdbd6ab1c337e3303ab9679674b5636.png)

## 批量作图

蕃茄批量提示词生成器存放在以下网盘：

「蕃茄 AI 赚钱分享文件库」链接：https://pan.quark.cn/s/3ac28befa1d4

## SDXL 模型部署

模型文件已放入网盘：

「蕃茄 AI 赚钱分享文件库」链接：https://pan.quark.cn/s/3ac28befa1d4

sd_xl_base_1.0 放置路径：
.\\sd-webui-aki\\sd-webui-aki-v4.2\\models\\Stable-diffusion

sdxl_vae 放置路径：
:\\sd-webui-aki\\sd-webui-aki-v4.2\\models\\VAE

原图预览：https://pic.imgdb.cn/item/650a53bdc458853aef48f3b0.jpg

注意：🛰️内无法打开该链接，请复制到电脑浏览器中查看

![](img/2db74007bab6578194befb0c7b220468.png)