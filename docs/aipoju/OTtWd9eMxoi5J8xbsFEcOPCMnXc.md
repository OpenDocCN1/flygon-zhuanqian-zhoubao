# 前置 | AI智能体入门手册

> 来源：[https://arhw4sutfj.feishu.cn/docx/OTtWd9eMxoi5J8xbsFEcOPCMnXc](https://arhw4sutfj.feishu.cn/docx/OTtWd9eMxoi5J8xbsFEcOPCMnXc)

# 📌 极其强大的智能体：N8N

> 一套帮助普通人构建低成本、可自动运行的自动化流水线的核心系统

# 一、什么是AI智能体？为什么现在人人都该了解它？

**“AI智能体”指**的是能像人类一样自主执行多步任务的AI程序。你只要告诉它目标，它就能一步步替你完成流程，不需要你每一步都手动控制。

🔧 举个例子：你每天要手动做这些事：

> 打开Excel → 提取短剧场景 → 设计分镜图 → 合成视频 → 加字幕 → 发布。这就是一个“重复型流程”——智能体可以全自动帮你完成。

![](img/3f35748ec98fc00e916cf7a6052daf44.png)

![](img/2a13b460950aec76a567ba518b59929c.png)

![](img/8a3ca6700075f295094eef9272585779.png)

智能体包含以下能力：

以下用更加直观的在N8N中的实际操作中展示

在N8N中，下图就是一个AI智能体比较完整的体现：

1.  AI Agent作为大脑，能够调用Deepseek等AI大模型

1.  并且有记忆功能存储上下文

1.  能利用外部的工具来实现不同复杂的功能

1.  最后通过结构化输出解析器来规范输出

![](img/46cc469022f507c589769b66202a0e97.png)

甚至更厉害的就是不同的智能体之间相互能交流沟通，通过更强大的一个智能体进行统一调度执行等等。

# 二、想做智能体，有三种主流平台路线：N8N、Dify、Coze（扣子）

📌 总结一句话：

+   想做“自己指挥的 AI 自动流水线” → N8N

+   想做“带界面的 AI 应用 / 问答机器人” → Dify

+   想做“在不同平台里接入 AI 聊天助手” → Coze（扣子）

![](img/25b3066675c2e8d63c8d592c5f4e1665.png)

![](img/578b421e2e8bc0f7f17490e5e75d145f.png)

![](img/837a590123cf594c8a4df8af8b2254eb.png)

# 三、为什么我们选择 N8N 做核心中控？

N8N 的几个关键特性非常适合 AI 视频创作者或项目开发者：

![](img/2a9916b76cd6116781d6e5ed16537bf9.png)

# 四、N8N 能做哪些“AI视频相关工作”？

你可以把 N8N 理解为你的“AI视频工厂调度系统”，下列流程都可以自动跑起来：

## 🔁 典型AI视频自动化场景

1.  **短剧生成流程**

+   Excel 导入剧本 → 分镜 → Ollama出prompt → ComfyUI出图 → 拼图转视频 → 自动保存

1.  **社交媒体爆款内容流水线**

+   每天定时抓取选题 → AI生成脚本 → 画图 → 视频 → 加字幕 → 发抖音/小红书

1.  **图文快闪视频生成器**

+   文案 → Midjourney/ComfyUI → 图片 → 动效 → 背景乐 → 合成视频

1.  **电商海报生成系统**

+   导入SKU表 → 生成图 + 营销文案 → 自动保存至广告系统目录

1.  **AI助****理写脚本+出视频demo**

+   GPT写解说词 → TTS转语音 → 加图 → 转视频 → 导出结果

还有更多的应用场景，如下只是作为参考

![](img/fd3c8763c74e85862d0d1f8a33e07697.png)

# 扣子(Coze)自动生成视频

网址：https://www.coze.cn/

扣子空间：智能生成智能体的工具

扣子开发平台：开发和使用工作流的平台

![](img/4c5bb8ee7118c6a0beef07fc449407d5.png)

![](img/78fc142ac406197dea65344c6c07a1c5.png)

![](img/1567b52b3bee3b2e7364c62436b0d1c9.png)

![](img/1f85de8c3f235086a71ed5a69a81bf58.png)

下载剪映小助手：https://www.51aigc.cc/?ref=www.aitags.cn#/cozeToJianyin

扣子导入zip格式的工作流还需要开会员。

![](img/9db5aa07f2f9633cc97cfdece9068183.png)

开了会员后把文件拖入进去

![](img/0a897429adbf3fbae51c2ebb183e669b.png)

## 剪映小助手配置

打开剪映 ——> 全局设置，找到草稿位置

![](img/38c9b255656411ccbb675abb6aaf64a3.png)

![](img/c5c2a04d5cf70bb931c75d9d9beb4a90.png)

然后复制草稿位置进去

![](img/3ba11deeb276a54fe897bc97f3ccd3d9.png)

再进行设置后再保存路径

![](img/819671c32f856eccedf4eef4cc1caddc.png)

在coze里面试运行工作流之后，得到输出结果

![](img/439f25592ebe9fb8e550e691769cd202.png)

复制到剪映小助手里面，创建剪映草稿

![](img/b679480cbc5e556fc0697915030825cb.png)

这时候我们点开智能体之后就能看到效果了。

![](img/5b980e4751412c385410f80925998f1f.png)

![](img/644bfc27bdeb689163b87241d5eebf7c.png)

右上角导出视频即可，成品参考。

![](img/2f3e53e91d967087c8f6a53e27ea3edd.png)

[ceae18f9df36ff0bb24c22bbe640f478.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EgBAbAjntorXt5xhGYYcrrRjn0e)

工作流我也放在下面了。

![](img/312a5ff6d15b6573440ad3ba3f27a0b5.png)

[Workflow-video-draft-5681.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/F0OGbkxuwoMXpIxXF87cqn7pnUd)

这是上个月参考破局星球帖子手搓出来的，感谢焦哥，文档链接：https://breakout.findyiai.com/topic-details/5125414282552144

# 五、零基础实操：N8N本地部署完整指南

> n8n项目地址：https://github.com/n8n-io/n8n

> nodejs软件下载地址：https://nodejs.org/en/download

> docker软件下载地址：https://www.docker.com

## Node安装

Mac 用户检查自己是否已经安装Node

使用聚焦搜索:

+   按下键盘上的Command (⌘) + 空格键，打开聚焦搜索。

+   输入“终端”或“Terminal”，然后按回车键即可打开终端应用程序。

![](img/89768c898c7ef7ecf23d274fdd855c7a.png)

如果输入 node -v 是下面这种情况，那说明在这之前没有安装过 node，需要去手动安装一下。

![](img/5938eecb2070905cc1db8a26dc7071b9.png)

在https://nodejs.org/en/download网站安装 node ，Mac 和Windows 分别安装好符合自己系统的 node

![](img/c8786529cf414e85601351d2b3071630.png)

点击继续，一直按照默认路径点击。

![](img/1249e1e508f3e1295db72acf24fb97be.png)

不方便安装的小伙伴，Mac 安装包如下，直接下载即可。

![](img/6ecfe877a4fbf2ef88fcff0643dcdffe.png)

[node-v22.18.0.pkg](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/N1wsbABxCodi4Dx3cxccZRcEnDh)

再去终端里面执行 node -v 有版本号了说明 node 安装成功。

![](img/1505cce6b343cf548fc122239c1055dc.png)

**Windows系统**

安装Node节点

![](img/a02db483cd1819c1c97310961caa61f5.png)

![](img/247147710594262d8708a6b2f4017629.png)

注意是 下载 msi 格式的内容，不是 zip 格式的压缩包

![](img/1794a35b5551160a1ea61f856d307a20.png)

可以自己选择一个位置，c盘内存比较大的话（>100GB）也可以直接放 c 盘

![](img/e39852d1c32a002abfa5db4ff34a362e.png)

Windows 用户使用Windows 键+R 输入 cmd

输入 node -v，有版本号证明安装成功

![](img/893e7deed0dd8e7025a6d0e8fbd4cb14.png)

接着我们测试 npx --help

![](img/28371f8241b6c690dc445fc36a0637ab.png)

## 🔧 方法一：快速试用（适合体验流程）

```
npx n8n
```

+   前提：已安装 Node.js

+   打开 http://localhost:5678 即可体验

+   缺点：流程和数据不持久，适合试验不适合长期用

![](img/c194e91c4a0237fa09e9441e88601390.png)

这种方式，中间运行的数据是临时存储在C盘，能快速体验N8N的完整功能，如果是需要数据持久化，推荐使用方法二，Docker方式部署。

## 🛠 方法二：Docker方式部署（推荐，长期运行）

安装前准备

+   在cmd命令行里面执行 wsl --install

+   下载并安装 [Docker Desktop](https://www.docker.com/products/docker-desktop/)

+   准备一个空文件夹，用于挂载数据（推荐放非C盘）

在Docker官网中下载对应的版本，如果电脑是Windows系统的话下载下图这个，如果是Mac 则下载Mac版本的docker

![](img/eaa7c3c64e1201f23f41d3890ba41ec4.png)

需要注意的是 Mac 用户也需要知道自己是 苹果的架构还是之前Intel的架构

![](img/15274fc733eb6fe04977a825d39fe90e.png)

可以在系统设置—通用 查看，像我这个 Mac m4 就下载 docker第一个版本就可以了。

![](img/1ca17e4be24d9d2289571a2d6dffc88f.png)

拖拽到右边，进行安装。

![](img/dd5b6b9d9cefc0efbe14de4c1eaf614d.png)

下载安装后重启电脑，打开Docker，打开设置

![](img/1ff29b2639f6873f287170b4df2f1d3e.png)

保持跟下图一样的设置

![](img/bf6cb2f275ffde62293b33c24cf4b3c1.png)

这里镜像文件挂载位置放在除C盘外比较大的盘中

![](img/7f0c813200ba6354d08a85e6bc7cdd84.png)

Docker Engine 配置

![](img/d9a1ace584f8379f779ba38da76284b1.png)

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

继续，Windows系统 用Windows键+r  输入cmd，点击确定

![](img/59f1453977e3fa6579317c577f84adc4.png)

创建持久化数据卷，存储相关数据，通过镜像挂载到docker中，创建独立于容器的存储空间，即使容器销毁了，数据还在

```
docker volume create n8n_data
```

![](img/0c5d88f0d6298beba4b5bdf33e3ab64b.png)

启动N8N容器

```
docker run -d --restart unless-stopped --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n -v E:/N8N/n8n:/data/files -e GENERIC_TIMEZONE=&quot;Asia/Shanghai&quot; -e TZ=&quot;Asia/Shanghai&quot; -e N8N_COMMUNITY_PACKAGES=&#x27;[{&quot;name&quot;:&quot;@n8n/n8n-nodes-langchain&quot;,&quot;version&quot;:&quot;1.67.0&quot;}]&#x27; docker.n8n.io/n8nio/n8n:latest
```

+   **E:/N8N/n8n**** 是你的素材存储盘，自行替换**

后续可能需要一些梯子，可能导致时间紊乱，建议部署的时候直接用上海的时区，另外可以指定版本，确保依赖正确。

如果你用 mac，不知道自己新建的专门放文件的地址是在哪，可以打开浏览器，输入 /

![](img/d5308d75dfd43ccfd5efc433eef11098.png)

我下面的目录就是在我本地下载目录下新建了 docker，docker 文件夹目录下面新建 n8n文件夹

**这个**部署命令Windows和Mac都适用，主要是 -v /Users/shitengda/Downloads/docker/n8n:/data/files  要替换成你本地的文件夹

最好是在docker里面的terminal执行命令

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

比如我的本地目录就是这里  E:\N8N\n8n 大家可以自己选择一个存储空间比较大的位置，一般不建议放在C盘

![](img/fd9ad4800eb31332a80aa8eeee14fa91.png)

然后在 docker(建议)或者cmd命令行窗口里面执行上述命令。

![](img/98f8742c0702cd9357114143a424aed5.png)

+   第一次使用建议开启VPN避免镜像拉取失败

> **注意：这里如果安装失败记得开启魔法 或者 把**我们的Docker Engine 设置好

![](img/6c4716a409031d17f130c7a2557fbd42.png)

然后打开Docker，就能发现对应的容器了，点击如下链接即可进入n8n的本地端口

![](img/bfab24140bece0bc7c59dbeae6db04c5.png)

![](img/d0d7d6e12766fa784b1741d9a0c19dc1.png)

接着注册好之后即可开始使用

![](img/e118a56c050f79eae365c614598fcb7d.png)

打开浏览器：访问 http://localhost:5678，注册后开始使用！

![](img/74f20f0905a3a8ccf6a6e3c7432cf4a9.png)

# 六、零基础实操：N8N云部署完整指南（使用zeabur）

N8N本身对于电脑要求不高，可以使用zeabur云端部署，24h执行自动化任务。

![](img/5e21ee25d7785346179f0c45177764d3.png)

搜索n8n，进行部署。

![](img/723aab877373b0503c68a97a326c69ff.png)

![](img/317e28c52ff60bc6566dda424520a138.png)

可以选择部署到美国或者香港地区

有很多程序员朋友，也可以在谷歌云，阿里云等云平台部署N8N，或者使用内网穿透，让大家可以基于网页访问

# 七、N8N实战教程：一步步打造批量文生图流水线

![](img/3a2b068974de0908af558006344a2f4b.png)

![](img/0fa6b71280b4bc413c01b0fd72edec46.png)

![](img/4961d7765eec41f73cf200dead6df2f0.png)

![](img/8bfa46c328b09774e6757ce93729af1b.png)

提示词模板参考

> 你是智能的Flux提示词助手，能够优化提示词，生成更加专业的提示词，使用模板：视角(后视图，俯视图等) + 景别(中景、特写等) + 人物主体+细节描述(主要特征、服装等) + 动作 + 光线(形状、软硬、角度) + 背景 + 风格(类型、导演、镜头) + 情感氛围。注意：最后只返回英文提示词，不要返回其余内容。

📌 每一步都可拖拽设置，小白看一眼就能上手，不需要写代码（code代码脚本可选加，主要是为了去掉deepseek-r1深度思考的过程内容）

ComfyUI工作流，是最基础的Flux文生图工作流，对应节点：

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

再把base64转成文件，存储到本地

![](img/ed584a189d9a60c9c5054c69f867b576.png)

![](img/763a6ce2eb30dae86ed46e7750f80386.png)

然后循环执行这个过程，最终会发现在n8n挂载的文件夹下面会生成对应的分镜图片。

![](img/2e8180e3bd3de3dc37ada1ce5c39d177.png)

![](img/4e1344281e9d2c65a77c0d827e4de60f.png)

如果需要生成视频的话，可以在上述工作流中增加http调用，充值一些AI视频平台的API，在N8N中授权即可。

# 八、建议开发节奏与实践模式

建议：

+   **周为单位发布demo**：不要憋大招，每周测产出

+   **先内部提效**：如果短期不能爆单，先解决“每天做重复图”的问题

+   **数据集中存储**：结构化目录（input、output、prompt、video）利于长期维护

# 九、结语：为什么人人都应该掌握一个N8N？

你可能不是程序员，也不会写代码，但你一定能理解这句话：

> “在AI时代，谁能把AI工具自动串起来，谁就拥有了一个每天24h工作，且不会累的数字员工。”

N8N帮你完成这件事：

+   串联各类AI能力，节省80%的重复操作

+   自动运行、持续产出，帮你更早“做出东西”

+   数据私有、低成本部署，适合长期打磨自己的AI业务闭环

# 十、参考链接

1.  What are AI agents? ： https://www.ibm.com/think/topics/ai-agents

1.  Dify vs. n8n: 2025 年应该用哪个平台来驱动你的 AI 自动化堆栈？：https://medium.com/generative-ai-revolution-ai-native-transformation/dify-vs-n8n-which-platform-should-power-your-ai-automation-stack-in-2025-e6d971f313a5

1.  n8n 与 Dify 与 Coze：自动化和 AI 平台的详细比较：https://www.surfercloud.com/blog/n8n-vs-dify-vs-coze-a-detailed-comparison-of-automation-and-ai-platforms

1.  n8n vs. Dify vs. Coze：自动化和 AI 平台全面对比：https://go.lightnode.com/tech/n8n-dify-coze

1.  N8n Vs Dify || Which Is Better?：https://www.youtube.com/watch?v=j-WTkF_8Cro