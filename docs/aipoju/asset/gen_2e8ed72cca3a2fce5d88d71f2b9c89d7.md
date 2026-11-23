# 零基础也能玩转的AI自动化神器：N8N

大家好，我是西羊石小石学长，一直深耕AI视频领域，近期正在研究AI视频与智能体的融合落地，也做出了一些实际项目。花了大量时间整理经验，现在在破局星球分享给大家。

希望通过这篇内容，你能对现在主流的AI智能体平台建立基础认知，并亲手搭建出自己的第一个N8N智能体。

# 📌 为什么说N8N很强大？

**它是一套能帮普通人搭建低成本、自动化运行的流水线的核心系统**

# 一、什么是AI智能体？为什么现在人人都值得了解？

所谓“AI智能体”，就是一类能像人那样**自主完成多步骤任务**的AI程序。你只需要给它一个目标，它就能一步步替你搞定整个流程，不需要你每一步都亲自操控。

🔧 拿日常举例：你可能每天都要手动重复以下操作：

打开Excel → 提取短剧场景 → 设计分镜图 → 合成视频 → 加字幕 → 发布。这本质上就是一条“重复型流程”——而智能体可以把它完全自动化。

[PRE0]

[PRE1]

[PRE2]

智能体通常具备这些能力：

能力说明感知能接收用户指令、表格、网页、图片、语音等多种输入思考判断接下来应该执行什么操作行动主动调用各类工具（API、脚本、模型、插件）学习通过记忆功能记住你的偏好，下次表现更好

下面我们用N8N里的实际界面来更直观地展示。

在N8N中，下面的截图就是一个完整的AI智能体：

1.  AI Agent作为核心大脑，可以调用Deepseek等AI大模型

2.  内置记忆模块，能保存上下文

3.  借助外部工具完成各种复杂功能

4.  通过结构化输出解析器规范最终输出格式

[PRE3]

更高级的是，多个智能体之间还能互相沟通协作，由一个更强大的智能体统一调度指挥。

# 二、三条主流智能体搭建路线：N8N、Dify、Coze（扣子）

[PRE4]

📌 一句话总结：

1.  想要“自己掌控的 AI 自动流水线” → 选 N8N

2.  想要“带用户界面的 AI 应用 / 问答机器人” → 选 Dify

3.  想要“在不同平台接入 AI 聊天助手” → 选 Coze（扣子）

[PRE5]

[PRE6]

[PRE7]

# 三、为什么我们选 N8N 作为核心中枢？

N8N 的很多特性，恰好对 AI 视频创作者和项目开发者非常友好：

[PRE8]

[PRE9]

# 四、N8N 能搞定哪些“AI视频相关任务”？

你可以把 N8N 看作你的“AI视频工厂调度中心”，下面这些流程都能自动跑通：

### 🔁 典型的AI视频自动化场景

1.  **短剧生成流程**

2.  Excel 导入剧本 → 分镜 → Ollama出prompt → ComfyUI出图 → 拼图转视频 → 自动保存

3.  **社交媒体爆款内容流水线**

4.  每天定时抓取选题 → AI生成脚本 → 画图 → 视频 → 加字幕 → 发抖音/小红书

5.  **图文快闪视频生成器**

6.  文案 → Midjourney/ComfyUI → 图片 → 动效 → 背景乐 → 合成视频

7.  **电商海报生成系统**

8.  导入SKU表 → 生成图 + 营销文案 → 自动保存至广告系统目录

9.  **AI助理写脚本+出视频demo**

10.  GPT写解说词 → TTS转语音 → 加图 → 转视频 → 导出结果

当然还有更多玩法，下面这些仅供参考

[PRE10]

# 五、零基础实操：N8N本地部署完整指南（面向Windows）

n8n项目地址：[https://github.com/n8n-io/n8n](https://github.com/n8n-io/n8n)

nodejs软件下载地址：[https://nodejs.org/en/download](https://nodejs.org/en/download)

docker软件下载地址：[https://www.docker.com](https://www.docker.com)

## Node安装

先安装Node环境

[PRE11]

[PRE12]

[PRE13]

[PRE14]

用Win+R 打开命令行，输入 cmd 后执行 node -v，能看到版本号就说明安装成功

[PRE15]

然后再测一下 npx --help

[PRE16]

## 🔧 方法一：快速试用（适合体验流程）

npx n8n

1.  前提：先装好 Node.js

2.  打开 http://localhost:5678 就能直接体验

3.  **缺点：数据和流程不会持久保存，适合临时体验，不适合长期使用**

[PRE17]

这种方式下，运行过程的数据会临时存放在C盘，能快速感受N8N的完整功能；如果你需要数据持久化，推荐用第二种方法，即Docker部署。

## 🛠 方法二：Docker方式部署（推荐，适合长期运行）

安装前准备

1.  下载并安装 [Docker Desktop](https://www.docker.com/products/docker-desktop/)

2.  准备一个空文件夹，用于挂载数据（建议别放C盘）

去Docker官网下载对应版本，如果是Windows系统，就选下面这个

[PRE18]

下载安装后重启电脑，打开Docker，进入设置

[PRE19]

保持跟下图一样的配置

[PRE20]

这里把镜像文件挂载位置改到除C盘外空间比较大的盘

[PRE21]

创建持久化数据卷，用来存储各种数据，通过镜像挂载到docker中，这样存储空间独立于容器，即使容器被删除，数据也依然存在

docker volume create n8n\_data

[PRE22]

启动N8N容器

docker run -d --restart unless-stopped --name n8n \\

\-p 5678:5678 \\

\-v n8n\_data:/home/node/.n8n \\

\-v "E:/N8N/n8n:/data/files" \\

docker.n8n.io/n8nio/n8n

1.  **E:/N8N/n8n 是你存放素材的目录，请自行替换**

2.  第一次使用最好开启VPN，避免镜像拉取失败

**注意：如果安装失败，记得开启魔法**

[PRE23]

然后打开Docker，就能看到对应的容器了，点击下面的链接就能进入N8N的本地端口

[PRE24]

注册完成后就能开始使用

[PRE25]

打开浏览器访问 http://localhost:5678，注册后正式开始！

# 六、零基础实操：N8N云部署完整指南（使用zeabur）

N8N对电脑配置要求不高，也可以用zeabur云端部署，实现7x24小时自动化任务运行。

[PRE26]

搜索n8n，直接部署。

[PRE27]

[PRE28]

可以选择部署到香港区域

如果你是程序员，也可以考虑谷歌云、阿里云等平台部署N8N。

# 七、N8N实战教程：一步步搭建批量文生图流水线

[PRE29]

[PRE30]

[PRE31]

[PRE32]

[PRE33]

提示词模板参考：

你是智能的Flux提示词助手，能够优化提示词，生成更加专业的提示词，使用模板：视角(后视图，俯视图等) + 景别(中景、特写等) + 人物主体+细节描述(主要特征、服装等) + 动作 + 光线(形状、软硬、角度) + 背景 + 风格(类型、导演、镜头) + 情感氛围。注意：最后只返回英文提示词，不要返回其余内容。

📌 每个步骤都能拖拽完成，新手一看就会，几乎不需要写代码（code脚本看情况加，主要是为了去掉deepseek-r1深度思考的过程内容）

ComfyUI工作流，是最基础的Flux文生图工作流，对应节点：

[PRE34]

{

"8": {

"inputs": {

"samples": [

"31",

0

],

"vae": [

"39",

0

]

},

"class_type": "VAEDecode",

"_meta": {

"title": "VAE解码"

}

},

"9": {

"inputs": {

"filename_prefix": "ComfyUI",

"images": [

"8",

0

]

},

"class_type": "SaveImage",

"_meta": {

"title": "保存图像"

}

},

"27": {

"inputs": {

"width": 1280,

"height": 720,

"batch_size": 1

},

"class_type": "EmptySD3LatentImage",

"_meta": {

"title": "空Latent_SD3"

}

},

"31": {

"inputs": {

"seed": 462462031137045,

"steps": 20,

"cfg": 1,

"sampler_name": "euler",

"scheduler": "simple",

"denoise": 1,

"model": [

"38",

0

],

"positive": [

"41",

0

],

"negative": [

"42",

0

],

"latent_image": [

"27",

0

]

},

"class_type": "KSampler",

"_meta": {

"title": "K采样器"

}

},

"38": {

"inputs": {

"unet_name": "flux1-dev-fp8.safetensors",

"weight_dtype": "default"

},

"class_type": "UNETLoader",

"_meta": {

"title": "UNET加载器"

}

},

"39": {

"inputs": {

"vae_name": "ae.safetensors"

},

"class_type": "VAELoader",

"_meta": {

"title": "VAE加载器"

}

},

"40": {

"inputs": {

"clip_name1": "clip_l.safetensors",

"clip_name2": "t5xxl_fp8_e4m3fn.safetensors",

"type": "flux",

"device": "default"

},

"class_type": "DualCLIPLoader",

"_meta": {

"title": "双CLIP加载器"

}

},

"41": {

"inputs": {

"clip_l": "{{ $json.output }}",

"t5xxl": "{{ $json.output }}",

"guidance": 3.5,

"clip": [

"40",

0

]

},

"class_type": "CLIPTextEncodeFlux",

"_meta": {

"title": "CLIP文本编码Flux"

}

},

"42": {

"inputs": {

"conditioning": [

"41",

0

]

},

"class_type": "ConditioningZeroOut",

"_meta": {

"title": "条件零化"

}

}

}

再把base64转成文件，保存到本地

[PRE35]

[PRE36]

接着循环执行这个流程，最后就能在N8N挂载的文件夹下面看到生成的分镜图片。

[PRE37]

[PRE38]

如果想生成视频，可以在上面的工作流里增加http调用，给AI视频平台的API充值，然后在N8N里完成授权即可。

# 八、建议的开发节奏与实践模式

[PRE39]

我的建议：

1.  **以周为单位发布demo**：别憋大招，每周都要有产出测试

2.  **先从内部提效做起**：如果短期内没法爆单，就先解决“每天重复做图”的问题

3.  **统一集中存储数据**：用结构化目录（input、output、prompt、video）方便长期维护

# 九、结语：为什么每个人都该掌握N8N？

你可能不是程序员，也不会写代码，但下面这句话你一定能理解：

“在AI时代，谁能把AI工具自动串起来，谁就拥有一个每天24小时工作、而且不会累的数字员工。”

N8N能帮你实现这件事：

1.  串联各种AI能力，减少80%的重复操作

2.  自动运行、持续产出，让你更快“做出东西”

3.  数据私有、低成本部署，适合长期打磨自己的AI业务闭环

📦 如果你需要🎁 完整模板导入包（N8N JSON）、📊 不同领域流程推荐（短剧、电商、教育）、

🔧 Python 图转视频脚本（含字幕/音频合成）、🤖 本地模型 Ollama / ComfyUI 快速接入方法说明

可以持续关注AI破局星球里N8N的相关内容。

如果有内容不方便复制，也可以到飞书文档查看：[https://arhw4sutfj.feishu.cn/docx/OTtWd9eMxoi5J8xbsFEcOPCMnXc](https://arhw4sutfj.feishu.cn/docx/OTtWd9eMxoi5J8xbsFEcOPCMnXc)

# 十、参考链接

1.  What are AI agents? ： [https://www.ibm.com/think/topics/ai-agents](https://www.ibm.com/think/topics/ai-agents)

2.  Dify vs. n8n: 2025 年应该用哪个平台来驱动你的 AI 自动化堆栈？：[https://medium.com/generative-ai-revolution-ai-native-transformation/dify-vs-n8n-which-platform-should-power-your-ai-automation-stack-in-2025-e6d971f313a5](https://medium.com/generative-ai-revolution-ai-native-transformation/dify-vs-n8n-which-platform-should-power-your-ai-automation-stack-in-2025-e6d971f313a5)