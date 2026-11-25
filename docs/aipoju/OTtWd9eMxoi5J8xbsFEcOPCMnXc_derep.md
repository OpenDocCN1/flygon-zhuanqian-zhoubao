# 零基础入门：用N8N打造AI自动化流水线

原文出处：[https://arhw4sutfj.feishu.cn/docx/OTtWd9eMxoi5J8xbsFEcOPCMnXc](https://arhw4sutfj.feishu.cn/docx/OTtWd9eMxoi5J8xbsFEcOPCMnXc)

# 📌 N8N：普通人低成本搭建AI自动化管道的核心引擎

# 一、AI智能体是什么？为什么现在每个人都有必要了解它？

简单说，AI智能体就是能够像人一样自主完成多步任务的AI程序。你只需下达最终目标，它就会按步骤自行执行完整流程，无需你逐步人工干预。

🔧 以你日常可能需要手动处理的工作为例：

> 打开Excel → 提取短剧场景 → 设计分镜图 → 合成视频 → 加字幕 → 发布。

这属于典型的“重复型流程”，智能体可以帮你把整套流程全部自动化跑通。

![](img/3f35748ec98fc00e916cf7a6052daf44.png)

![](img/2a13b460950aec76a567ba518b59929c.png)

![](img/8a3ca6700075f295094eef9272585779.png)

智能体具备哪些核心能力？接下来我们直接在N8N的实际操作中，直观展示这些能力。

在N8N里，一个比较完整的AI智能体通常由以下几部分构成：

- AI Agent充当“大脑”，可调用Deepseek等大模型；
- 具备记忆功能，可存储上下文信息；
- 能够调用外部工具，实现各种复杂功能；
- 通过结构化输出解析器，规范化输出结果。

![](img/46cc469022f507c589769b66202a0e97.png)

更进一步的是，不同智能体之间可以互相沟通协作，并由更强大的智能体进行统一调度和执行。

# 二、想搭建智能体，三大主流平台全解析：N8N、Dify、Coze（扣子）

📌 一句话说明：

- 想打造“听你指挥的AI自动化流水线”，选N8N；
- 想开发“自带界面的AI应用或问答机器人”，选Dify；
- 想在多个平台接入AI聊天助手，选Coze（扣子）。

![](img/25b3066675c2e8d63c8d592c5f4e1665.png)

![](img/578b421e2e8bc0f7f17490e5e75d145f.png)

![](img/837a590123cf594c8a4df8af8b2254eb.png)

# 三、为什么把N8N作为核心中控？

N8N的几个关键特性，非常适合AI视频创作者或项目开发者作为中枢系统：

![](img/2a9916b76cd6116781d6e5ed16537bf9.png)

# 四、N8N能撑起哪些AI视频工作？

把N8N当作你的“AI视频工厂调度中枢”，下面这些流程都能设置为全自动运行：

## 🔁 常见的AI视频自动化场景

1. 短剧自动生成流程

- 从Excel导入剧本 → 生成分镜 → 调用Ollama生成提示词 → 利用ComfyUI生成图片 → 拼图合成视频 → 自动保存

2. 社交平台爆款内容流水线

- 每日定时抓取选题 → AI撰写脚本 → 生成画面 → 制作视频 → 添加字幕 → 发布至抖音/小红书

3. 图文快闪视频生成器

- 输入文案 → 用Midjourney或ComfyUI生成图片 → 添加动效 → 配上背景音乐 → 合成视频

4. 电商海报自动生成系统

- 导入SKU表格 → 自动生成商品图与营销文案 → 保存至广告系统指定目录

5. AI助手撰写脚本并生成视频演示

- 由GPT撰写解说词 → 通过TTS转换为语音 → 插入图片 → 转换为视频 → 导出最终成品

除此之外，还有更多应用场景，下面仅供参考：

![](img/fd3c8763c74e85862d0d1f8a33e07697.png)

# 用扣子(Coze)自动产出视频

官网地址：https://www.coze.cn/

扣子空间：用于智能生成智能体的工具

扣子开发平台：用于开发与运行工作流的平台

![](img/4c5bb8ee7118c6a0beef07fc449407d5.png)

![](img/78fc142ac406197dea65344c6c07a1c5.png)

![](img/1567b52b3bee3b2e7364c62436b0d1c9.png)

![](img/1f85de8c3f235086a71ed5a69a81bf58.png)

剪映小助手下载链接：https://www.51aigc.cc/?ref=www.aitags.cn#/cozeToJianyin

在扣子中导入zip格式的工作流，需要开通会员。

![](img/9db5aa07f2f9633cc97cfdece9068183.png)

开通会员后，将文件拖入平台即可。

![](img/0a897429adbf3fbae51c2ebb183e669b.png)

## 剪映小助手配置步骤

打开剪映，进入“全局设置”，找到草稿文件的存放位置

![](img/38c9b255656411ccbb675abb6aaf64a3.png)

![](img/c5c2a04d5cf70bb931c75d9d9beb4a90.png)

接着，把草稿位置复制进去

![](img/3ba11deeb276a54fe897bc97f3ccd3d9.png)

完成设置后，记得保存路径

![](img/819671c32f856eccedf4eef4cc1caddc.png)

在Coze中试运行工作流后，即可得到输出结果

![](img/439f25592ebe9fb8e550e691769cd202.png)

将结果复制到剪映小助手中，创建剪映草稿

![](img/b679480cbc5e556fc0697915030825cb.png)

此时打开智能体，即可查看效果。

![](img/5b980e4751412c385410f80925998f1f.png)

![](img/644bfc27bdeb689163b87241d5eebf7c.png)

点击右上角导出视频，即可得到成品，供参考。

![](img/2f3e53e91d967087c8f6a53e27ea3edd.png)

[ceae18f9df36ff0bb24c22bbe640f478.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EgBAbAjntorXt5xhGYYcrrRjn0e)

工作流文件也放在下方。

![](img/312a5ff6d15b6573440ad3ba3f27a0b5.png)

[Workflow-video-draft-5681.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/F0OGbkxuwoMXpIxXF87cqn7pnUd)

这是上个月参考破局星球的帖子手动搭建的，特别感谢焦哥，相关文档链接：https://breakout.findyiai.com/topic-details/5125414282552144

# 五、零基础上手：N8N本地部署全流程

> n8n官方项目地址：https://github.com/n8n-io/n8n

> Node.js下载地址：https://nodejs.org/en/download

> Docker下载地址：https://www.docker.com

## 安装Node.js环境

Mac用户首先检查是否已安装Node。使用聚焦搜索：

- 按下Command (⌘) + 空格键，打开聚焦搜索。
- 输入“终端”或“Terminal”，回车打开终端应用。

![](img/89768c898c7ef7ecf23d274fdd855c7a.png)

若在终端输入 `node -v` 没有显示版本号，说明尚未安装Node，需要手动安装。

![](img/5938eecb2070905cc1db8a26dc7071b9.png)

访问https://nodejs.org/en/download，分别为Mac和Windows下载适合本机系统的Node安装包。

![](img/c8786529cf414e85601351d2b3071630.png)

点击“继续”，沿用默认路径一路点击即可。

![](img/1249e1e508f3e1295db72acf24fb97be.png)

不想麻烦的小伙伴，可直接下载Mac安装包：

![](img/6ecfe877a4fbf2ef88fcff0643dcdffe.png)

[node-v22.18.0.pkg](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/N1wsbABxCodi4Dx3cxccZRcEnDh)

回到终端再次执行 `node -v`，出现版本号即表示安装成功。

![](img/1505cce6b343cf548fc122239c1055dc.png)

**Windows系统**

安装Node环境

![](img/a02db483cd1819c1c97310961caa61f5.png)

![](img/247147710594262d8708a6b2f4017629.png)

请注意，下载msi格式的安装包，而不是zip压缩包。

![](img/1794a35b5551160a1ea61f856d307a20.png)

安装位置可自行选择，若C盘空间充足（超过100GB），也可以直接安装在C盘。

![](img/e39852d1c32a002abfa5db4ff34a362e.png)

Windows用户按下Win + R，输入cmd

输入 `node -v`，出现版本号则表示安装成功。

![](img/893e7deed0dd8e7025a6d0e8fbd4cb14.png)

接着测试一下 `npx --help`

![](img/28371f8241b6c690dc445fc36a0637ab.png)

## 🔧 方法一：快速试用（适合初步体验）

- 前提：已安装Node.js
- 打开 http://localhost:5678 即可开始体验
- 缺点：流程与数据不保存，适合临时试验，不适合长期使用

```
npx n8n
```

这种方式下，运行数据临时存储在C盘，可快速体验N8N完整功能；如需数据持久化，建议采用方法二（Docker部署）。

![](img/c194e91c4a0237fa09e9441e88601390.png)

## 🛠 方法二：Docker部署方案（推荐，适合长期运行）

安装前的准备工作

- 在命令行执行 `wsl --install`
- 下载并安装 [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- 准备一个空文件夹用于挂载数据（建议放在非C盘）

![](img/eaa7c3c64e1201f23f41d3890ba41ec4.png)

从Docker官网下载对应版本，Windows电脑下载Windows版，Mac电脑下载Mac版。

![](img/15274fc733eb6fe04977a825d39fe90e.png)

需要注意的是，Mac用户还需确认自己的芯片架构，是Apple Silicon还是Intel。

![](img/1ca17e4be24d9d2289571a2d6dffc88f.png)

可在“系统设置—通用”中查看，比如我的Mac M4，直接下载Docker的第一个版本即可。

![](img/dd5b6b9d9cefc0efbe14de4c1eaf614d.png)

将文件拖拽到右侧，开始安装。

![](img/1ff29b2639f6873f287170b4df2f1d3e.png)

安装完成后重启电脑，打开Docker并进入设置页面。

![](img/bf6cb2f275ffde62293b33c24cf4b3c1.png)

设置项请参考下图保持一致。

![](img/7f0c813200ba6354d08a85e6bc7cdd84.png)

镜像文件挂载位置建议选择除C盘外空间较大的磁盘。

![](img/d9a1ace584f8379f779ba38da76284b1.png)

Docker Engine配置

```
{
  &quot;builder&quot;: {
    &quot;gc&quot;: {
      &quot;defaultKeepStorage&quot;: &quot;20GB&quot;,
      &quot;enabled&quot;: true
    }
  },
  &quot;experimental&quot;: false,
  &quot;registry-mirrors&quot;: [
    &quot;https://mirror.baidubce.com&quot;,
    &quot;https://docker.mirrors.ustc.edu.cn&quot;,
    &quot;https://registry.docker-cn.com&quot;,
    &quot;https://registry.aliyuncs.com&quot;
  ]
}
```

![](img/59f1453977e3fa6579317c577f84adc4.png)

继续，Windows系统按下Win + R，输入cmd并确定。

创建持久化数据卷，用于存储相关数据，通过镜像挂载到Docker中，建立独立于容器的存储空间，即使容器被销毁，数据依然保留。

```
docker volume create n8n_data
```

![](img/0c5d88f0d6298beba4b5bdf33e3ab64b.png)

启动N8N容器

```
docker run -d --restart unless-stopped --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n -v E:/N8N/n8n:/data/files -e GENERIC_TIMEZONE=&quot;Asia/Shanghai&quot; -e TZ=&quot;Asia/Shanghai&quot; -e N8N_COMMUNITY_PACKAGES=&#x27;[{&quot;name&quot;:&quot;@n8n/n8n-nodes-langchain&quot;,&quot;version&quot;:&quot;1.67.0&quot;}]&#x27; docker.n8n.io/n8nio/n8n:latest
```

- **E:/N8N/n8n 是你的素材存储盘，请自行替换**

后续可能需要代理工具，否则可能导致时间不同步，建议部署时直接使用上海时区，也可以指定版本以确保依赖正确。

如果你使用Mac，不清楚新建文件夹的具体路径，可以打开浏览器输入 `/` 查看。

![](img/d5308d75dfd43ccfd5efc433eef11098.png)

我的目录是在本地下载文件夹下新建了docker文件夹，并在docker目录下创建了n8n文件夹。

这个部署命令在Windows和Mac上都通用，主要是 `-v /Users/shitengda/Downloads/docker/n8n:/data/files` 需要替换成你本地的文件夹路径。

最好在Docker的终端中执行命令。

![](img/77096d1d164b0739cd57c95ceec8c80d.png)

```
docker run -d \
  --restart unless-stopped \
  --name n8n \
  -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  -v /Users/shitengda/Downloads/docker/n8n:/data/files \
  -e GENERIC_TIMEZONE=&quot;Asia/Shanghai&quot; \
  -e TZ=&quot;Asia/Shanghai&quot; \
  -e N8N_COMMUNITY_PACKAGES=&#x27;[{&quot;name&quot;:&quot;@n8n/n8n-nodes-langchain&quot;,&quot;version&quot;:&quot;1.67.0&quot;}]&#x27; \
  docker.n8n.io/n8nio/n8n:latest

```

![](img/e46ce6ac5991e3b3c8ac809a0587cd86.png)

例如我的本地目录是 E:\N8N\n8n，大家可以选择存储空间较大的位置，通常不建议放在C盘。

![](img/fd9ad4800eb31332a80aa8eeee14fa91.png)

接着，在Docker终端（推荐）或cmd命令行窗口中执行上述命令。

![](img/98f8742c0702cd9357114143a424aed5.png)

- 第一次使用建议开启VPN，避免镜像拉取失败

![](img/6c4716a409031d17f130c7a2557fbd42.png)

> **注意：安装失败时，记得开启魔法上网，或者配置好Docker Engine**

然后打开Docker后，即可看到对应容器，点击下方链接进入n8n本地端口。

![](img/bfab24140bece0bc7c59dbeae6db04c5.png)

![](img/d0d7d6e12766fa784b1741d9a0c19dc1.png)

注册完成后，即可开始使用。

![](img/e118a56c050f79eae365c614598fcb7d.png)

打开浏览器，访问 http://localhost:5678，注册后即可开始使用！

![](img/74f20f0905a3a8ccf6a6e3c7432cf4a9.png)

# 六、N8N云部署全攻略：零基础也能上手（Zeabur版）

N8N 对本地电脑配置要求并不高，非常适合通过 Zeabur 完成云端部署，从而让自动化流程全天候运行。

![](img/5e21ee25d7785346179f0c45177764d3.png)

在平台中搜索 n8n，直接部署即可。

![](img/723aab877373b0503c68a97a326c69ff.png)

![](img/317e28c52ff60bc6566dda424520a138.png)

部署区域可以选择美国节点或者香港节点。

如果你是开发者，也有其他选择：将 N8N 部署在 Google Cloud、阿里云等公有云平台，或借助内网穿透技术，通过浏览器远程访问。

# 七、N8N实战：手把手构建批量 AI 绘图流水线

![](img/3a2b068974de0908af558006344a2f4b.png)

![](img/0fa6b71280b4bc413c01b0fd72edec46.png)

![](img/4961d7765eec41f73cf200dead6df2f0.png)

![](img/8bfa46c328b09774e6757ce93729af1b.png)

提示词编写模板（供参考）

> 你是一位专业的 Flux 提示词优化专家，负责将模糊描述转化为专业级英文提示词。请使用以下结构：视角（如后视图、俯视图）+ 景别（如中景、特写）+ 人物主体与特征细节（服装、外貌等）+ 动作表现 + 光线设置（形状、软硬程度、角度）+ 背景环境 + 风格定调（类型、导演、镜头语言）+ 情感氛围。注意：最终只输出英文提示词，不包含任何其他说明。

📌 全程采用拖拽式设置，零基础用户一看就会，无需编写代码（如需代码脚本，可选添加，主要用于剔除 DeepSeek-R1 深度思考过程中的冗余内容）

以下是基于 ComfyUI 的 Flux 文生图基础工作流，涉及的节点如下：

![](img/bc47786038be6d01b400fc6bb7ff26d4.png)

```
{
  &quot;8&quot;: {
    &quot;inputs&quot;: {
      &quot;samples&quot;: [
        &quot;31&quot;,
        0
      ],
      &quot;vae&quot;: [
        &quot;39&quot;,
        0
      ]
    },
    &quot;class_type&quot;: &quot;VAEDecode&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;VAE解码&quot;
    }
  },
  &quot;9&quot;: {
    &quot;inputs&quot;: {
      &quot;filename_prefix&quot;: &quot;ComfyUI&quot;,
      &quot;images&quot;: [
        &quot;8&quot;,
        0
      ]
    },
    &quot;class_type&quot;: &quot;SaveImage&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;保存图像&quot;
    }
  },
  &quot;27&quot;: {
    &quot;inputs&quot;: {
      &quot;width&quot;: 1280,
      &quot;height&quot;: 720,
      &quot;batch_size&quot;: 1
    },
    &quot;class_type&quot;: &quot;EmptySD3LatentImage&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;空Latent_SD3&quot;
    }
  },
  &quot;31&quot;: {
    &quot;inputs&quot;: {
      &quot;seed&quot;: 462462031137045,
      &quot;steps&quot;: 20,
      &quot;cfg&quot;: 1,
      &quot;sampler_name&quot;: &quot;euler&quot;,
      &quot;scheduler&quot;: &quot;simple&quot;,
      &quot;denoise&quot;: 1,
      &quot;model&quot;: [
        &quot;38&quot;,
        0
      ],
      &quot;positive&quot;: [
        &quot;41&quot;,
        0
      ],
      &quot;negative&quot;: [
        &quot;42&quot;,
        0
      ],
      &quot;latent_image&quot;: [
        &quot;27&quot;,
        0
      ]
    },
    &quot;class_type&quot;: &quot;KSampler&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;K采样器&quot;
    }
  },
  &quot;38&quot;: {
    &quot;inputs&quot;: {
      &quot;unet_name&quot;: &quot;flux1-dev-fp8.safetensors&quot;,
      &quot;weight_dtype&quot;: &quot;default&quot;
    },
    &quot;class_type&quot;: &quot;UNETLoader&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;UNET加载器&quot;
    }
  },
  &quot;39&quot;: {
    &quot;inputs&quot;: {
      &quot;vae_name&quot;: &quot;ae.safetensors&quot;
    },
    &quot;class_type&quot;: &quot;VAELoader&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;VAE加载器&quot;
    }
  },
  &quot;40&quot;: {
    &quot;inputs&quot;: {
      &quot;clip_name1&quot;: &quot;clip_l.safetensors&quot;,
      &quot;clip_name2&quot;: &quot;t5xxl_fp8_e4m3fn.safetensors&quot;,
      &quot;type&quot;: &quot;flux&quot;,
      &quot;device&quot;: &quot;default&quot;
    },
    &quot;class_type&quot;: &quot;DualCLIPLoader&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;双CLIP加载器&quot;
    }
  },
  &quot;41&quot;: {
    &quot;inputs&quot;: {
      &quot;clip_l&quot;: &quot;{{ $json.output }}&quot;,
      &quot;t5xxl&quot;: &quot;{{ $json.output }}&quot;,
      &quot;guidance&quot;: 3.5,
      &quot;clip&quot;: [
        &quot;40&quot;,
        0
      ]
    },
    &quot;class_type&quot;: &quot;CLIPTextEncodeFlux&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;CLIP文本编码Flux&quot;
    }
  },
  &quot;42&quot;: {
    &quot;inputs&quot;: {
      &quot;conditioning&quot;: [
        &quot;41&quot;,
        0
      ]
    },
    &quot;class_type&quot;: &quot;ConditioningZeroOut&quot;,
    &quot;_meta&quot;: {
      &quot;title&quot;: &quot;条件零化&quot;
    }
  }
}
```

接着将 Base64 数据转换为图片文件，并保存至本地。

![](img/ed584a189d9a60c9c5054c69f867b576.png)

![](img/763a6ce2eb30dae86ed46e7750f80386.png)

重复执行上述流程，最后你会看到 n8n 挂载目录里生成了一组对应的分镜图。

![](img/2e8180e3bd3de3dc37ada1ce5c39d177.png)

![](img/4e1344281e9d2c65a77c0d827e4de60f.png)

若想生成视频，可在上述流程中添加 HTTP 请求节点，对接 AI 视频平台的 API（充值后在 N8N 中完成授权），即可实现。

# 八、开发节奏建议与落地实践

建议：

+   按周发布 Demo：别试图一次做出大作品，建议每周产出并测试
+   先从内部提效入手：短期内如果难以爆单，可以先解决每天重复制图的痛点
+   数据统一存放：采用结构化目录（input、output、prompt、video），方便后期维护

# 九、结语：N8N 为什么值得每个人学习？

即便你不是程序员、不懂代码，也能明白这个道理：

> “AI 时代里，谁能把各种 AI 工具自动化连接起来，谁就拥有了一位不眠不休、全天候工作的数字员工。”

N8N 正好能帮你做到这一点：

+   把不同 AI 能力串联在一起，减少 80% 以上的重复劳动
+   设定好后自动运行、持续产出，让你更快看到成果
+   数据自行掌控、部署成本低，适合长期打磨自己的 AI 商业闭环

# 十、参考资料

1. What are AI agents? ： https://www.ibm.com/think/topics/ai-agents

2. Dify vs. n8n: 2025 年应该用哪个平台来驱动你的 AI 自动化堆栈？：https://medium.com/generative-ai-revolution-ai-native-transformation/dify-vs-n8n-which-platform-should-power-your-ai-automation-stack-in-2025-e6d971f313a5

3. n8n 与 Dify 与 Coze：自动化和 AI 平台的详细比较：https://www.surfercloud.com/blog/n8n-vs-dify-vs-coze-a-detailed-comparison-of-automation-and-ai-platforms

4. n8n vs. Dify vs. Coze：自动化和 AI 平台全面对比：https://go.lightnode.com/tech/n8n-dify-coze

5. N8n Vs Dify || Which Is Better?：https://www.youtube.com/watch?v=j-WTkF_8Cro