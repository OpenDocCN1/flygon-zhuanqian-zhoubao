[PRE0]

[PRE1]

+ 接入方式二：API Key 模式 / 支持代码集成 或 WebUI 界面
+ https://app.nextchat.dev/
+ https://github.com/ChatGPTNextWeb/ChatGPT-Next-Web

[PRE2]

+ 第七步：进阶编排指南

[PRE3]

[PRE4]

### 3、OpenWebUI 部署

+ 首先安装 Docker
+ [https://www.docker.com/prod](https://security.feishu.cn/link/safety?target=https%3A%2F%2Fwww.docker.com%2Fproducts%2Fdocker-desktop%2F&scene=ccm&logParams=%7B%22location%22%3A%22ccm_mindnote%22%7D&lang=zh-CN)ucts/docker-desktop/
+ 接下来安装 Ollama（**详见第五章**）
+ 部署 OpenWebUI
+ docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main
+ 用 Docker 启动 OpenWebUI 后，在浏览器中打开
+ 初次使用需先注册账号，登录之后挑选想使用的大模型（模型由 Ollama 统一管理）

[PRE5]

1.  获取后羿采集器并完成安装
1.  官方地址：https://www.houyicaiji.com/
1.  打开后羿采集器，填入目标网址，开启智能抓取

[PRE6]

1.  勾选想要保留的字段，并开启深度采集选项

[PRE7]

1.  点击开始采集，任务完成后导出数据

[PRE8]

# 六、本地大模型实战：个人知识库入门

## 一）Ollama 基础介绍

### 1、Ollama 是什么

**轻松启动并运行大语言模型。**

### 2、Ollama 安装步骤

1.  访问 Ollama 官网：http://ollama.com
1.  下载并安装 Ollama 客户端
1.  打开 Ollama 应用
1.  进入 Ollama 模型库，下载所需模型
1.  模型库地址：https://ollama.com/library

[PRE9]

1.  使用终端窗口操作
1.  Mac 系统：打开 Terminal
1.  Windows 系统：打开 CMD

[PRE10]

1.  查看运行输出

[PRE11]

## 二）AnythingLLM 概述

### 1、AnythingLLM 简介

**任选大语言模型，处理不限数量的文档，完全私有，全部在本地桌面运行。**

### 2、AnythingLLM 安装方法

访问 https://useanything.com/download，根据你的系统类型下载对应安装包并完成安装。

[PRE12]

### 3、AnythingLLM 实操：基于 Ollama 构建本地知识库助手

1.  启动 AnythingLLM

[PRE13]

1.  设置大模型偏好（LLM Preference）
1.   Ollama 基础地址：http://127.0.0.1:11434
1.  挑选对话模型（使用此前已下载的模型即可）

[PRE14]

1.  配置 Embedding 嵌入模型
1.  方案一：沿用系统默认的 AnythingLLMEmbedder
1.  方案二：优先通过 Ollama 拉取 Embedding 模型

[PRE15]

1.  确定向量数据库
1.  默认启用纯本地的 LanceDB
1.  已注册 Pinecone 的用户，也可切换至 Pinecone 并完成配置

[PRE16]

1.  创建或选择工作区（WorkSpace），支持对工作区层面进行高级设置
1.  在此可重新指定对话模型与向量数据库
1.  同时也可以对 AI Agent 进行深度配置

[PRE17]

[PRE18]

1.  开始配置对话 RAG 功能

[PRE19]

[PRE20]

1.  现在可以开始对话交流了

### 4、AI Agent 使用指南

https://docs.useanything.com/agent/setup

https://docs.useanything.com/agent/usage

[PRE21]

# 七、Coze 平台简介

## 一）打造你的首个 AI 智能体

下面我们将通过 6 个步骤，一起打造属于自己的第一个 AI 智能体。

> 第一步：新建智能体
> 第二步：撰写提示词
> 第三步：添加技能（以接入飞书知识库为例）
> 第四步：配置开场白
> 第五步：预览并调试
> 第六步：发布智能体

## 二）你打算打造怎样的 AI 智能体？

搭建智能体的流程并不复杂。

关键在于，你要清楚自己需要什么样的智能体，它的运作流程如何，以及背后的思考逻辑是怎样的？

比如说，我想打造一位专注于“复盘”领域的 AI 助手。

具体来说，我需要收集“复盘”相关素材，理清复盘的逻辑，明确如何开展复盘，并反复思考复盘方法。

素材准备就绪之后

就可以开始按以下流程进行验证和操作

### 1、新建智能体

登录官网后，点击左侧的“创建 Bot”按钮，进入创建页面。

[PRE22]

在信息填写页面，先确定工作空间。

工作空间决定了你的 Bot 在未公开发布前面向哪些用户，以及归属权归谁。最基础的选项是“个人空间”。

填写名称和简介，让 AI 帮你生成图标（当然也可以自己上传）

确认后，即可进入详细设置阶段。

[PRE23]

### 2、撰写提示词

目前要搭建的这款 AI 小助手不需要多机器人协作，因此选“单 Agent 模式”就够了。

提示词的核心作用，就是定义机器人的行为准则和规范。

接着挑选合适的基础大模型（这一点很关键）。示例中我们选用了豆包模型，未来根据具体场景，也可以切换到 Llama3、ChatGPT-4o、Claude 或 CodeLlama 等模型。

[PRE24]

### 3、添加技能

玩过游戏的朋友应该明白，角色的独特之处往往在于技能。

技能能强化角色的核心能力，就像郭靖练的是降龙十八掌还是九阴真经，会是完全不同的郭靖。

按照我们的设定，要打造一位“复盘”教练 Bot，因此我选择关联已经整理好的复盘文档。

选好文稿之后，接着建立知识库。

建立知识库支持上传文本文件，我此处选用的是存放在飞书中的文档。

[PRE25]

[PRE26]

[PRE27]

[PRE28]

[PRE29]

### 4、设置开场白

最后来设计开场白，跟用户打声招呼总是有礼貌的。

[PRE30]

[PRE31]

### 5、预览与调试机器人

测试运行一下，如果没什么大碍，就可以发布了。

[PRE32]

### 6、发布智能体

点击发布按钮，备注本次修改内容，选择目标发布平台，再次点击发布。

回到首页后，就能在个人空间页面看到刚刚发布的机器人。

[PRE33]

[PRE34]

最后再确认一次，效果非常不错。

都学会了吗？

[PRE35]

# 参考资料

1.  https://www.promptingguide.ai/**researc**h/llm-agents 重中之重★★★

1.  https://lilianweng.github.io/posts/2023-06-23-agent/

1.  https://botpress.com/blog/what-is-an-ai-agent

本文是一份完整的「AI 智能体」实操教学心得，分享给大家，希望能对你有所帮助，一起实现变现～

欢迎加我微信交流：sorenai