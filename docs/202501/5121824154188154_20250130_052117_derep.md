# 本机跑起 DeepSeek R1与 Janus-Pro







#deepseek深度使用

这段时间 DeepSeek 的热度持续攀升，社群里关于本机运行模型的讨论也越来越多。把常见做法归纳一下，大致可以分为两类。

一类是使用 Ollama、LM Studio 这类工具，直接加载 gguf 格式模型，通常很快就能完成安装和启动。另一类则是借助 Chatbox、CherryStudio、AnythingLLM 等客户端，与 ollama 配合使用，从而获得更直观的操作界面，并进一步接入 RAG 等能力。

这些内容在此前星球的 **AI 大模型航海行动** 中已有较完整介绍，也包括 ollama 的具体用法，这里就不再展开。本文换一个角度，重点说明如何基于模型权重文件，通过 transformers 将 DeepSeek-R1 以及 Janus-Pro 运行起来。按照这种方式，理论上大多数模型都可以尝试，属于较通用的路径。不过它也有明显短板：没有额外的推理加速能力，因此运行速度通常不及 Vllm、SGLang 等推理框架。

# 一、获取模型权重

对于国内用户，更建议优先从魔搭社区下载模型文件，通常速度更快，也更稳定。

魔搭社区地址：[组织详情 · 魔搭社区](https://www.modelscope.cn/organization/deepseek-ai)

打开页面后，可以看到 DeepSeek 相关模型，其中就包括大家熟悉的 R1 和 Janus-Pro。两者的获取流程基本一致，下面以 Janus-Pro-1B 为例进行说明。

![](img/f0c55865a7e581f5d11f0b3fbe0c060e.png)

可以通过链接或页面入口进入 Janus-Pro-1B 的模型页面。网址：[Janus-Pro-1B · 模型库](https://www.modelscope.cn/models/deepseek-ai/Janus-Pro-1B)

这里需要特别提醒：**Janus 是多模态模型，1B 版本对显存的要求约为 8GB。如果设备显存低于 8GB，建议考虑云服务器，或者改为运行 DeepSeek R1 模型**。

进入页面后，点击“模型文件”。

![](img/6423c23aaff50c1c35d0b1b25699dd69.png)

再点击“下载模型”，页面会弹出相应窗口。

![](img/303621e96c4b056670790980d0d4b3b4.png)

这里更推荐使用 Git 拉取，方式更稳定，也更常见。下载大文件通常需要 Git LFS，可先根据安装教程完成配置：[https://git-lfs.com/](https://git-lfs.com)

安装完成后，依次执行：

```bash
git lfs install
git clone https://www.modelscope.cn/deepseek-ai/Janus-Pro-1B.git
```

执行后，本地会生成对应文件夹，等待模型文件下载完成即可。

# 二、准备运行环境

接下来需要获取 Janus 项目代码，地址为：[https://github.com/deepseek-ai/Janus](https://github.com/deepseek-ai/Janus)

打开仓库后，点击右上角 Code 按钮，在弹出菜单中选择「Download ZIP」，将项目下载到本地并解压到指定目录。

![](img/52c75a32a9025a0f3fdf7cf1ff0d2318.png)

随后可以用 VS Code 或 Cursor 打开该项目。如果页面内容能正常显示，通常说明项目结构没有问题。

![](img/4c184c9e515f701534990504165e8055.png)

下一步是配置 Python 环境和依赖。如果安装过程中遇到不清楚的地方，可以把具体报错交给 AI 协助判断。进入项目目录后，在命令行中执行：

```bash
pip install -e .
```

若遇到网络问题，也可以改用清华源安装：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

# 三、验证多模态示例

在已打开的项目页面中继续向下滚动，找到第三部分「Quick Start」。官方在这里提供了两个示例：一个是图像理解，另一个是文本生成图像。

![](img/c08906b589b8c0bd6bc439a10c44e444.png)

以多模态理解为例，需要修改示例代码中的几个关键部分。主要调整三处内容：模型路径、图片路径以及提问内容，分别对应 `model_path`、`image`、`question` 变量。

例如，可以把 `model_path` 改成本地 Janus-Pro-1B 的实际路径，把 `image` 改成待识别图片的位置，再把 `question` 替换成自己想要模型回答的问题。修改完成后，在命令行中运行脚本。若终端出现预期输出，说明案例已经执行成功，其中蓝色框附近展示的就是 Janus-Pro-1B 返回的结果。

![](img/53b0411aa0bea2467b8491f58f24c3a3.png)

# 四、DeepSeek-R1 本机运行

关于 DeepSeek R1，需要先说明一个前提：**目前只有名称中带有 qwen、llama 的蒸馏版本，适合在本地通过 transformers 方式运行**。官方 R1 模型当前主要提供 Linux 环境下的若干部署方式，而且 671b 的体量对普通用户并不友好，因此不建议盲目尝试。

如果选择 qwen 后缀版本，可以参考官方快速上手文档：

[https://qwen.readthedocs.io/zh-cn/latest/getting_started/quickstart.html](https://qwen.readthedocs.io/zh-cn/latest/getting_started/quickstart.html)

运行成功后，本地输出中会出现 `<think>` 标识，这部分内容对应模型的思维链推导过程。由于默认只输出 512 个字符，当推理过程较长时，结果可能显示不完整。此时可以在代码中找到 `512`，将其调大，例如改成 `2048` 或 `4096`，即可看到更完整的内容。

![](img/0ca8ff9146a970777f489537b98f1c3a.png)

下面展示的是将输出长度调整为 2048 之后的效果，可以看到 `<think>` 和 `</think>` 标识都已经完整出现。

![](img/44eeb286a55caf6e3bccd8c16e7a7c40.png)

最后需要说明的是，上述示例代码主要适用于 qwen 后缀模型。大家可以根据自己的显存大小选择合适版本进行尝试。如果这篇内容对你有帮助，欢迎点赞、收藏；如果运行成功，或者遇到问题，也欢迎在评论区留言交流。

#deepseek深度使用