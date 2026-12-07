# 无需服务器！Web LLM 让大模型直接跑在浏览器和手机里

各位好，我是千寻，大家也可以叫我XXX。此前我曾给大家推送过两篇关于 ChatGPT 的技术解读：

1.  MiniGPT-4 的多模态探索（揭秘多模态智能新篇章）
2.  微软 Bing 多模态更新，BingChat 与 ChatGPT 谁更具引领力

ChatGPT 当下热度极高，各行各业都在对接它的 API 和插件。用户量巨大，对模型的高可用、轻量化、跨平台通用性提出了严苛要求。在商业场景中，要同时兼顾这些指标绝非易事。幸运的是，Web LLM 项目横空出世，它由 CMU Catalyst、UW SAMPL、上海交大、OctoML 以及 MLC 社区的开发者共同发起。

Web LLM 与传统 ChatGPT 最显著的不同，在于它冲破了 Windows/Linux 客户端、安卓手机、电脑浏览器三端的生态壁垒。最大的亮点是：不再依赖沉重的服务器，也不再需要 GPU 显卡来加速模型推理和训练。

既然 Web LLM 的轻量级模型已打通 Web 端、安卓端以及 Windows/Linux 三大生态，那我们就来拆解它的工作原理。

**Web 端部署方案**

和传统 ChatGPT 靠远程 API 调用模型不同，Web LLM 把 GPT 模型直接载入浏览器，并借助 WebGPU 加速。

项目地址：

https://mlc.ai/web-llm/

像 ChatGPT 这类自然语言生成大模型，都存在一个共同痛点：推理阶段需要极强算力和高性能服务器支撑。而这款开源工具，可以把神经网络模型直接部署到浏览器里。

当用户发送消息时，浏览器会预加载模型，这相当于把浏览器变成了内置语言模型的客户端。在客户端阶段，我们就能通过浏览器实现完整的对话进程。

![](img/2b120187331fa3ffab6f589b18e3d419.png)

**实操步骤**

首先得准备最新版的 Google Chrome，推荐使用 Google Chrome Canary。顺带说明一下，Canary 是谷歌浏览器的开发者版本，日常使用的则是稳定版。

通俗来说，Canary 版本性能更强，响应更快，但稳定性和确定性相对较低；日常版稳定性更高。由于要把大模型装进浏览器，选用开发版本性能会更出色一些。

开发版还开放了更多功能参数接口，方便我们调整内置参数，优化模型表现。废话少说，直接看对话 Demo。

1. 启动模型加载流程，在浏览器中载入模型

![](img/2512dcc50b7af0d68f583158736a8064.png)

2. 向 Web LLM 模型提问：“写一个快速排序的算法 Python 代码”

![](img/117419e10acbbd7fa94306e7369d40b1.png)

从回复效果来看，表现相当不错。其实 Web LLM 的能力远不止于此，ChatGPT 属于文本模型，暂不支持生成图片，而这个轻量级模型却可以！继续往下看，哈哈哈。

3. 使用 Web Stable Diffusion 生成自定义图片，例如“宇航员在火星上骑白马”这一描述所生成的图片。

![](img/322de2f472698653f2dcad7120e34a92.png)

4. 根据用户文字描述生成定制化图片，需要设置以下参数组合。

![](img/8e19465c6479bb89bf625d11bb91d74a.png)

Input prompt: 自定义图片的文本描述

Negative prompt (optional): 反向描述（用于排除不希望出现的内容，可不填）

Select scheduler: 选择图片生成步骤的执行器，默认 20 步即可

Render intermediate steps: 是否展示图像生成过程，内存较小的电脑建议设为“No”。不过我可以先给你演示具体的图片生成流程。

生成进度 7/20：

![](img/c3e91d57ef3176eb21fa8a0b19f7982d.png)

生成进度 18/20：

![](img/a4e2612a3b9ca421687def5c4bdc366f.png)

生成进度 20/20：

![](img/a0e0d9c3b7a5f21d78e977709e3bd469.png)

WebGPU 规范确实已支持 FP16 精度，但目前 Web LLM 尚未实现该功能。运行该演示大约消耗 7GB 内存。

若是只有 8GB 内存的 Apple Silicon Mac，生成自定义图像可能需要更长时间（大概几分钟）。

**Windows 与 PC 端部署方案**

不只是手机端，在 Windows 和 Linux 系统上也能在 PC 端部署 LLM。下面是在 Mac 电脑上通过 Anaconda 搭建环境并部署应用的命令行示例。

\# 创建新的 conda 环境并激活

conda create -n mlc-chat

conda activate mlc-chat

\# 安装 Git 和 Git-LFS，用于从 Hugging Face 下载模型权重

conda install git git-lfs

\# 从 Conda 安装聊天 CLI 应用

conda install -c mlc-ai -c conda-forge mlc-chat-nightly

\# 创建目录，从 Hugging Face 下载模型权重，并从 GitHub 下载二进制库

mkdir -p dist

git lfs install

git clone https://huggingface.co/mlc-ai/demo-vicuna-v1-7b-int3 dist/vicuna-v1-7b

git clone https://github.com/mlc-ai/binary-mlc-llm-libs.git dist/lib

\# 输入这行命令，就能在本机原生运行聊天机器人了

mlc_chat_cli

在 Mac 电脑终端运行 Web LLM 对话程序，如图所示

![](img/74df68b11cd730ea8621cd57f020665f.png)

**手机端 Web LLM 应用部署**

Web LLM 模型在手机端的运行效果，如图所示。

将 APK 文件下载并安装到手机上，随后即可与 LLM 程序对话。初次打开应用时，需要下载参数，加载过程可能较慢。

后续运行时，参数会从缓存加载（速度很快），支持离线使用。目前的演示依赖手机端 OpenCL 支持，占用约 6GB 内存。

![](img/22ade314be36def28a722298064861a8.png)

相信不少读者已经想亲自动手试一试了，那我来安排！以下是两个 APK 下载链接，以及 MLCChat 软件的图标和安装存储空间。

![](img/54791fd59a9073816a9d3c8b5c0f3d46.png)

APK 下载链接：

https://github.com/mlc-ai/binary-mlc-llm-libs/raw/main/mlc-chat.apk

简单总结一下，MLC LLM 的部署包含前端和后端架构设计，把模型下载到浏览器端，在手机端内嵌完成。以下是 MLC LLM 的完整设计图：

![](img/fc2faf84264866cf93e0abe6d9a1786a.png)

是不是很简单？那就赶紧去试试吧！

我是XXX，一个只讲干货的程序员，我们下期见~