# DeepSeek Janus-Pro开源：7B模型能画会读





2025年1月28日凌晨，DeepSeek这家中国AI公司正式开放多模态模型Janus-Pro-7B。虽然只有7B参数，它在GenEval、DPG-Bench两项权威评测里的成绩却超过了OpenAI的DALL·E 3、Stable Diffusion等成熟产品。该模型既可以按文字提示生成画面，也能读取图片信息并进行对话。

![](img/1607d2033e834e306e9190da5ef87bcd.png)

获取渠道：

1. 代码仓库：https://github.com/deepseek-ai/Janus
2. 模型仓库：https://huggingface.co/deepseek-ai/Janus-Pro-7B/tree/main
3. 在线试玩：https://huggingface.co/spaces/deepseek-ai/Janus-Pro-7B

### 官方说明

![](img/5be92fc7b5d3b0b9a01983fa72bd02c3.png)

Janus-Pro-7B的主要优势：

1. 评测成绩亮眼：在GenEval、DPG-Bench两项测试中，它胜过DALL·E 3、Stable Diffusion等常见标杆，体现出图像生成和多模态理解的实力。

![](img/044dc05c09bb0c4186b2ef76237bb614.png)

1. 多模态能力：不止能产出高质量图像，还可处理文本、图像、音频等信息，带来更丰富的交互。

![](img/deb7ed017ded0131181ec7777ff956ae.png)

1.  
2.  
3. 使用成本较低：7B参数规模下，普通高端电脑也能带得动，开发者和研究者更容易上手。

4. 开放共享：DeepSeek选择开放Janus-Pro-7B，将推动全球AI社区创新与协作。

### ComfyUI插件安装

先打开ComfyUI管理器，搜索Janus-Pro并安装插件。

![](img/c0c9f654c3df0938191db2e245e8f4ac.png)

插件仓库：https://github.com/CY-CHENYUE/ComfyUI-Janus-Pro

安装结束后重启ComfyUI。然后下载Janus-Pro模型；若下载不便，可用文末网盘。官方提供7B与1B两种规格，这里选7B。

下载页：https://huggingface.co/deepseek-ai/Janus-Pro-7B/tree/main

模型需放入 /ComfyUI/models/Janus-Pro//Janus-Pro-7B/。

![](img/6ee360e8808fb66bd0c66a3362f60b25.png)

### 实际体验

工作流可以完成图片反推，也能进行文字生成画面。

![](img/f14c1b08cea950790347d876382afce4.png)

文字生图目前输出尺寸只有384×384，效果还比较基础，后续等官方优化。图片反推界面里，原图位于左下，反推画面位于右上。

#deepseek深度使用