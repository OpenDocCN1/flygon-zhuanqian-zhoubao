把文件放进「工作区」，等待加载完毕，接着点击图钉图标，目的是强制大模型读取这些文件。

[PRE0]

[添加工作区.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AW8Ab4m0boitz4xpE0pciE2EnuO)

来看看实际效果吧

[PRE1]

「IP 的灵魂在于信任，而信任是由清晰的市场定位和不断的专业产出建立起来的。」

### 2.进阶本地部署：用 Dify 搭建私人知识库

初阶的 AnythingLLM 上手简单，很多零代码小伙伴都能直接使用，但功能毕竟有限。所以进阶篇我们换用功能更强大的 Dify 来构建私有知识库，不过配置步骤较为繁琐，偶尔也会遇到报错。

Dify 是什么？简单说，它是一个能帮你快速搭建 AI 应用的平台，尤其适合基于大语言模型（比如 GPT）开发，可用来制作 AI 聊天机器人、自动化客服、智能问答系统等。

核心功能包括：

+ **拖拽式工作流**：像搭积木一样设计 AI 运作方式。
+ **多模型支持**：可选 OpenAI、Mistral、Llama3 等不同引擎。
+ **Prompt 编辑器**：调试优化 AI 回答质量。
+ **文档检索（RAG）**：让 AI 读懂 PDF、PPT 内容，整理信息。
+ **AI 代理（Agent）**：赋予 AI 执行任务能力，比如搜索信息、生成文档。
+ **监控与优化**：查看 AI 表现，调整行为，让它更聪明。
+ **API 集成**：无缝接入你的 APP 或网站。

#### （1）安装 Docker 工具

Dify 需要在 Docker 中运行，先去 https://docs.docker.com 下载 Docker。以 Windows 为例，绝大多数电脑是 x86_64 架构。

[PRE2]

点击「Get Docker」。

[PRE3]

挑选对应系统下载。

[PRE4]

[PRE5]

下载完成后双击图标运行。

[PRE6]

安装界面有两个选项，全部勾选，然后点「OK」。

[PRE7]

等待安装进度条完成。

[PRE8]

出现「Installation succeeded」表示安装成功，点击「Close and restart」，电脑会重启，所以在此之前请保存好所有文件。

[PRE9]

重启后 Docker 通常会自动运行；如果没有，手动双击桌面图标启动，然后点击「Accept」。

[PRE10]

若 Docker 启动时报错，显示无法与服务器建立连接，且任意键更新也无效，那就需要手动更新。

[PRE11]

[PRE12]

访问 https://github.com/microsoft/WSL/releases 下载 msi 文件，双击安装。

[PRE13]

[PRE14]

再次启动 Docker，直接选第一个选项即可。

[PRE15]

接下来注册或登录 Docker 账号，若有谷歌或 GitHub 账号可直接授权登录。

[PRE16]

[PRE17]

登录后会弹出问卷调查，直接点「Skip」跳过。

[PRE18]

左下角显示「Engine running」就说明启动成功。

[PRE19]

如果左下角显示「Engine stopped」，可能是系统设置问题。打开控制面板 → 程序 → 「启用或关闭 Windows 功能」。

[PRE20]

[PRE21]

核对以下选项是否已勾选：

+ Hyper-V
+ Windows 虚拟机监控程序平台
+ 容器
+ 容器服务器
+ 适用于 Linux 的 Windows 子系统

[PRE22]

#### （2）下载 Dify

打开 GitHub，进入 https://github.com/langgenius/dify 仓库，下载 ZIP 压缩包。

[PRE23]

下载完成后解压到合适磁盘，这里我选的是 F 盘。

[PRE24]

[PRE25]

把文件夹路径复制下来，路径里不要有中文，否则后面输入命令很容易报错。

[PRE26]

以管理员身份打开「PowerShell」。PowerShell 是 cmd 的增强版，功能更强大，适合复杂的系统管理和自动化任务。右键点击「PowerShell」，选择「以管理员身份运行」。

[PRE27]

[powershell.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VQLybNVl7o9Wi4xqMaYclNDwnxb)

在命令窗口输入 cd 加上刚才复制的路径，比如 cd F:\dify-main，cd 与路径之间要留空格。

[PRE28]

cd 是 Change Directory 的缩写，意思是切换到指定目录，也就是进入文件夹。F:\dify-main 中，F: 代表 F 盘，dify-main 是 F 盘下的一个文件夹。输入完成后，下一行显示该路径，就表示进入成功。

[PRE29]

进入 Dify 目录后，接下来进入 docker 文件夹，命令是「cd + docker」。

[PRE30]

[PRE31]

下一步复制 env 文件：cp .env.example .env（即 cp 空格 .env.example 空格 .env）。

cp 是 Copy 命令，用于复制文件或文件夹。

.env.example 是源文件，即环境变量示例模板。

.env 是目标文件，用于存储实际环境变量。

回车后下一行不会有变化。

[PRE32]

不过打开文件夹，你会发现「.env」文件已经出现。零基础小伙伴可以直接用默认配置，无需修改。

[PRE33]

接下来用 Docker Compose 启动 Dify，命令是「docker compose up -d」（docker 空格 compose 空格 up 空格 -d），它会自动下载相关配置。

[PRE34]

[PRE35]

下载完成后回到「Docker Desktop」，就能看到 Docker 镜像了，至此 Docker 端已配置好。

[PRE36]

然后在浏览器输入 localhost/apps，设置账户并登录。

[PRE37]

[PRE38]

登录后你会看到众多功能模块，确实很强大。

[PRE39]

#### （3）配置 Dify 模型

点击页面右上角，进入「用户 → 设置」。

[PRE40]

选择「模型供应商 → Ollama → 添加模型」。

[PRE41]

跳转到模型设置，需要选定以下几项：

+ 模型类型：LLM
+ 模型名称：可选 deepseek-r1:1.5b、7b、8b、14b、32b、70b 或 671b
+ 基础 URL：http://host.docker.internal:11434
+ 模型类型：对话
+ 最大 Token：4096

设置完毕后点击「保存」。

[PRE42]

接着配置向量化模型「Nomic-Embed-Text」，它擅长处理长上下文。

按下 Win + R，输入「cmd」打开命令提示符，再输入命令行即可下载。

[PRE43]

下图展示下载成功的样子。

[PRE44]

回到 Dify 设置界面，点击「添加模型」。

[PRE45]

配置如下：

+ 模型类型：Text Embedding
+ 模型名称：nomic-embed-text:latest
+ 基础 URL：http://host.docker.internal:11434

保存后。

[PRE46]

界面会显示两个模型，至此模型配置全部完成。

[PRE47]

#### （4）上传知识资料

大模型配置好以后，开始建立「知识库」。点顶部的「知识库」，再点「创建知识库」。

[PRE48]

直接把知识文档拖进去，点下一步。

[PRE49]

然后设置参数，按图设置即可，设完记得点「保存并处理」。

[PRE50]

[PRE51]

出现如下界面，就表示私人知识库已设置好。

[PRE52]

回到「知识库」，就能看到刚才导入的资料了。

[PRE53]

#### （5）正式使用

资料导入后，如何使用呢？

点击上栏「工作室 → 创建空白应用」。

[PRE54]

这里创建一个「聊天助手」即可，输入「应用名称」，按你自己的知识库命名，然后点击「创建」。

[PRE55]

「上下文」就是上传知识库的地方。

[PRE56]

添加知识库。

[PRE57]

[知识库.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WtOHb5nGso2eBcxuoeiciQi6n6e)

知识库添加完毕后，点击「发布」→「更新」→「运行」。

[PRE58]

就会跳转到日常使用的 UI 界面。

[PRE59]

这里我们测试一下。

[PRE60]

[知识库测试.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CrkSbEGkcoj0GGxgNXncVb7ynfc)

效果非常好！！

### 3.API 方案：显存不足也能跑满血模型

最近很多小伙伴反映，自己的电脑没有「专用 GPU 内存」，或者显存不够，就算是量化版本体验也不佳。那我们这里，就用上面配置好的 Dify + API Key，来部署私人化知识库。虽然会花额度且需要依赖网络，但是一开始注册时都会送额度，并且 API Key 搭建的知识库，模型是满血版，体感更好，有利有弊。

[PRE61]

先看看 Dify 这边能对接哪些大模型，点击主页右上角的「用户」→「设置」→「模型供应商」。

[PRE62]

可以看到，Dify 支持很多平台。国外的比如 OpenAI、Anthropic、Google；国内的比如月之暗面、讯飞星火、智谱 AI、通义千问、深度求索；还有支持第三方平台，比如硅基流动、together.ai，这两个前面也介绍过。

[PRE63]

[API.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CLGWbnys1ouec7x4Y1EcGaSUnmc)

所以支持的平台非常多，Dify 确实强大，这里只是介绍了冰山一角，对 Dify 感兴趣的小伙伴可以再深入研究。

因为目前官版 API 不可用，所以我们用第三方替代。

在这里，我们获取了 API Key，如果没有复制保存，没关系，接下来去找到这些 Key，以「硅基流动」为例，操作如下，点击「API 密钥」→「新建 API 密钥」。

[PRE64]

起一个这个密钥是干什么的，你自己能看懂就可以了，方便管理。