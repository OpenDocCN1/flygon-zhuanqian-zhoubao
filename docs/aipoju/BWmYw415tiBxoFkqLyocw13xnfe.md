# n8n+mcp：从傻瓜式教你搭建自己第一个工作流到通过AI 5分钟自动生成

> 来源：[https://dxr9qmoialm.feishu.cn/docx/FzXqd8zqVonuS3xodOrcjDsjnJg](https://dxr9qmoialm.feishu.cn/docx/FzXqd8zqVonuS3xodOrcjDsjnJg)

大家好，我是刚加入破局行动家不到2个月的俊哥，之前在互联网头部大厂字节跳动，国央企有超过15年互联网与云计算⾏业经验，涵盖 IaaS、PaaS、SaaS 公有云混合云容器微服务与⼈⼯智能应⽤，目前深耕AI企培，AI编程及出海落地，立志把AI真正落地赋能给有需要的客户，实现降本增效。

最近AI编程和智能体都非常火，洋哥在破局也经常提，并已经融到公司日常运营中了，我最近也实操了claudeCode和n8n工作流等，既有智能体也有AI编程，而且后续2者也会越发融合到一起，所谓的智能驱动的范式编程！

## AI编程和智能体

本地实操的claudeCode 安装环境(windows wsl),具体细节 请见星球其他圈友 都有很详细的实操，包括windows和mac版本，这里我就不在赘述了，普通人真的可以借助AI编程做些可以落地的小东西。

![](img/0788a48dcaf56b806d22cc5ca1108f51.png)

![](img/883327c2498d41fa20e8d444f3a8110f.png)

![](img/c458f4a33eafd1fec0adef1b391dd2bf.png)

最近之前的镜像站一直在抽风，所以切到kimi k2了 这个不是咱的重点，效果如下图还可以，不知道怎么切换的小伙伴可以找我。

![](img/76eb12dfcb54785436b96d7a3854a51b.png)

![](img/75ddd452170b899683e329b468be87e5.png)

![](img/3e4f5388c4d7012b29c307f824da17c2.png)

![](img/4af8d3df8404ba3c68b60f750ba1671c.png)

vscode+claudeCode 王炸组合，cursor 俊哥已经卸载了

![](img/7d0d954ccf31d6a002fb4881407db302.png)

我的AI站

![](img/7f3c26c6143d008937faba384ec7ccab.png)

大家看到效果是非常nice的，不过这不是本文重点，因为星球最近有很多claudeCode方面的文章，俊哥在这里就不主要展开了。今天我主要拆解的是最近再海外及国内都非常火的工作流n8n !

那我们就不废话，直接开始吧

## 前言 什么是n8n

大家都知道Coze、Dify的话，那你就能理解n8n，就是类似通过拖拉拽组件就能完成一个自动化工作流的开发平台

如下所示

![](img/28d617c2a59fa1cea8b6b5df08ab2d16.png)

###  1、n8n 的核心优势

+   开源免费 & 私有化部署

+   完全开源，支持本地/私有云部署，数据100%自主掌控，杜绝云平台隐私泄露风险（企业敏感数据如API Key、账号信息无需外传）

+   对比Coze：Coze仅提供SaaS服务，不支持私有化部署

+   Dify虽支持私有部署，但部分企业级功能需付费

+   超强集成能力 & 自定义扩展

+   内置 400+预建节点（如Slack、MySQL、OpenAI），支持HTTP Request自由连接任意API

+   允许用 JavaScript/Python编写自定义节点，甚至引入npm或Python库，实现深度业务逻辑

+   对比Coze/Dify：

+   Coze依赖预设插件，扩展性弱

+   Dify插件限于API调用，无法深度编码

+   复杂工作流编排能力

+   可视化拖拽+代码混编模式，适合多分支决策、长周期任务（如等待回调最长1年）

+   支持事件驱动、错误重试、步骤检查点，确保流程可靠性

+   对比对手：

+   Coze侧重简单对话流，复杂逻辑支持弱

+   Dify专注Chat类应用，缺乏多系统协同能力

+   零厂商锁定 & 低成本可控

+   无订阅费，仅需自备服务器资源，长期使用成本更低

+   企业可复用流程模板，跨团队/项目移植便捷

###  2、与Coze、Dify的关键差异对比

###  3、选型建议

+   选n8n：

+   需要完全掌控数据隐私（金融/医疗等敏感行业）

+   需深度定制复杂流程（如供应链协同、数据清洗）

+   技术团队较强，追求零长期成本

+   选Coze：

+   个人/小团队需3天上线对话机器人，且无需技术背景

+   依赖字节生态（抖音/飞书快速发布）

+   选Dify：

+   聚焦企业级知识库问答，需RAG增强与多模型支持

+   接受部分付费功能，平衡开发效率与可控性

## 一  安装Docker&n8n

# 工具链接

> **Docker 官网：**https://www.docker.com/

> **n8n官网：****https://n8n.io/**

Docker desktop安装后截图

![](img/f0d8904bfe902aad6c5a094d322dfad4.png)

![](img/3abf91b5d3037a3e230cd5f1b0321f97.png)

用以下命令去安装n8n  如果下载失败可能是网络问题 比如梯子 这个公域就不说了 有需要的圈友 通过星球介绍可以找到我。

docker volume create n8n_data

docker run -d --name n8n --restart unless-stopped -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n

![](img/b1245cf16de1a4f5c247adc6b1031003.png)

安装完成

![](img/ad4b81ba835cc89a4a5a8c13b895e694.png)

n8n已正常启动。具体docker及命令 请需要的同学自行查看下面这个

# linux下docker启动容器，查看容器、进程、日志等命令

> 运行容器：docker run -it 镜像名 /bin/bash

> 退出容器：exit 或者 Ctrl+P+Q

> 查看所有容器：docker ps -a

> 查看运行的容器：docker ps

> 重启容器：docker restart 容器ID

> 重启容器后进入交互式：docker start -i 5c6ce895b979

> 进入容器：docker attach 容器ID

> docker exec -it 容器ID /bin/bash

> $ docker ps // 查看所有正在运行容器

> $ docker stop containerId // containerId 是容器的ID

> $ docker ps -a // 查看所有容器 $ docker ps -a -q // 查看所有容器ID

> $ docker stop $(docker ps -a -q) // stop停止所有容器

> $ docker rm $(docker ps -a -q) // remove删除所有容器

+   Docker 停止 n8n

```
docker stop n8n
```

+   Doker 打开 n8n

```
docker start n8n
```

最后打开这个网址   http://localhost:5678

本地n8n已安装成功

![](img/d17a045fd39f62d76708b9242ee286e7.png)

这个大家就按要求，进行注册登录就好，没啥卡点

![](img/7b19b3900f03076f2d5c3f289a972fc4.png)

## 二  搭建工作流

新建工作流

![](img/18373f9b44b57d118228629934a45044.png)

点击Add first step，选择第一个Trigger manually

桌面就会出现第一个节点，点击右侧的加号可以继续添加节点

![](img/9d57de317bf670533acbbedc5461af2f.png)

本身提供了许多可供使用的工作流模版

![](img/256feee2e1fc0dcd20c3b1044ff0e8fd.png)

![](img/99db0af9501cee891284b149a3869e89.png)

你可以直接导入 简直懒人天堂

![](img/d03d4b83df44879b5a8508594a9c44f6.png)

或者github上也有许多好用的工作流模板

![](img/481edf1cb9a6b562033a6284b2bb477f.png)

导入后，这种导入的模版 又比较复杂，就不在这里讲了，下面俊哥我带着大家手搓自己的工作流

![](img/770ec00368442104caefbcd81cf36fab.png)

![](img/fa3a3508832131e67b732af4247941ab.png)

监控X博主 把最新资讯导入 excel，这个俊哥已经调通了注意要设置x的凭据

推特凭据

![](img/8ad339da3e0ebcb360d092e9808cf390.png)

推特数据最后倒入表格

![](img/2f5401ac0ec199e7fffe1ded5ce6967d.png)

但今天俊哥打算打造个自己的工作流，所以我从0开始，手搓一个监控工作流 如下：

![](img/2c17325f461ba1939d6308b81e09ab94.png)

每天早上8点

![](img/289d770c71af7ec98e0c38dd99a43553.png)

![](img/c504750d79c311047a6df773a0f0e0a1.png)

增加AI Agent 节点 选择deepseek大模型

![](img/440c558fdc6f426d58da2bfccdef2a05.png)

![](img/b441643ad6312cdd6ac76d79ffcd9551.png)

稿定APi key

![](img/fa28a3f2a220638ccf0170cdb379e0e9.png)

![](img/257fe9ca19d5931d6afaf0d98eec1969.png)

![](img/9b57dd5efc9523b5910ddce82b4f7dce.png)

成功链接

![](img/ee2836a4d7a188706c07f10ab2dc0ce4.png)

还有一定要注意llm节点余额充足，之前俊哥这运行n8n报错 ，没想到是deepseek 余额不足导致的，要及时充值

![](img/d1fd922f33b8a8dfa5efbbdeb11eec66.png)

![](img/8e09ef759a02ab41f21d6de2c6b42c2c.png)

记忆节点这里暂不需要

![](img/e8719a6b9b9d5c60cf8b2df75c900bba.png)

测试下n8n基本流程，可以看到 我让他介绍下自己 ，他进行了正确的回答

![](img/a7cbf0ab78a36752691e98197671617b.png)

## 三  对接飞书多维表格

我是打算把信息最后搞到飞书表格里，但飞书不是默认节点，需要通过其他方式加入，选设置

![](img/c90522c625ca390bb2568b0cbaaedcb0.png)

然后选社区节点

![](img/c03f433b7ec86b00cc2294814d39cc77.png)

填写npm包名

![](img/9c99692be3439914a783a1c0945918f4.png)

输入包名，进行安装

![](img/a00700629322dc84f2ea4523109a5550.png)

输入feishu 就是这个红框的

![](img/4c46d46384776c3ffc6cea67864a7469.png)

填入这个包名 然后install 安装就行

![](img/97eb58d11c458dcb51a2b16ed6ba6933.png)

安装成功，回到主界面

![](img/5c31f7dd572d44166c74404ef06a0673.png)

在tool那添加飞书节点

![](img/9e3be5b803599ae7df0faa8c0f501114.png)

给飞书节点添加凭据

![](img/bed2ab6528ad94d4b470b27290f18076.png)

去飞书官网找appid appSecret

告大家个好办法 可以直接在搜索框直接 找appid appSecret

![](img/3c76fca6be5b2a42eae9310662fedcb5.png)

看到可以通过飞书开发者平台

![](img/75fcdecd4fb527d14a0434c718e7b33c.png)

新建新闻发送应用

![](img/2a9a4398ee379fe8b738b5bba6352054.png)

就是这俩个字段

![](img/635d87507d7a7dbb82679dbdb3371b5d.png)

然后回到添加飞书节点配置，连接成功

![](img/f30cd2655abeb6d29c681d4654f8a270.png)

然后把其他也配置了

![](img/5dc6ffaa846ac71ee962d5f6473e8b0e.png)

通过飞书多维表格url 进行配置

![](img/ae700d8fd99ad4b6452fbcf7927be3a0.png)

![](img/357ab346946843f4d78efd300c7456cb.png)

权限要进行授权

![](img/5a2f862cd8911d567e3a94c8e4456801.png)

![](img/f58c331da6805db35a9a9d759508c4ad.png)

最后把飞书也介入工作流了

![](img/0a55acb17413cf576f227ad29cb92884.png)

飞书多维表格

![](img/635e16a9b9bf302ec6adcdd2a175136d.png)

这种方式比较原始 相当于完全手动搭建n8n，其实可以通过AI帮你自动生成工作流

## 四   通过mcp 自动生成n8n工作流

下载n8n-mcp-server项目

n8n-mcp-server项目地址：https://github.com/leonardsellem/n8n-mcp-server

1.拉取Docker镜像： 首先，你需要从Docker Hub上拉取该项目的镜像。在你的命令行工具中运行以下命令：

```
docker pull leonardsellem/n8n-mcp-server
```

或者直接在客户端

![](img/0d4a9d4b712ad6300300194bb5db5fe4.png)

2.运行Docker容器： 运行完上面的命令后，接着运行以下命令，将占位符（例如http://your-n8n:5678/api/v1和your_n8n_api_key）替换为你的实际配置信息：（=号后面的信息）

```
docker run -e N8N_API_URL=http://your-n8n:5678/api/v1 \
-e N8N_API_KEY=your_n8n_api_key \
-e N8N_WEBHOOK_USERNAME=username \
-e N8N_WEBHOOK_PASSWORD=password \
leonardsellem/n8n-mcp-server
```

N8N_API_URL: 你的n8n实例的API URL。

N8N_API_KEY: 你的n8n API密钥。

N8N_WEBHOOK_USERNAME: Webhook认证的用户名。

N8N_WEBHOOK_PASSWORD: Webhook认证的密码。

运行完命令以后会返回“n8n MCP Server runing on stdio”说明已经成功安装

![](img/929a018e2f70bae62cd58ddf570e6f15.png)

下载AI对话工具“ChatWise”

下载地址：https://chatwise.app/

下载好后打开界面:

1.点击左下角+号选择命令行会新建一个命令

2.修改ID名称，就是方便区分 例如：n8n_server

3.命令框粘贴以下命令：(和上面一样替换成你自己的信息)

```
docker run -i  -e N8N_API_URL=`http://your-n8n:5678/api/v1` -e N8N_API_KEY=[你的API密钥] -e N8N_WEBHOOK_USERNAME=username -e N8N_WEBHOOK_PASSWORD=password leonardsellem/n8n-mcp-server
```

命令粘贴好后点击“查看工具”，下面运行出工作流的工作类型说明安装成功

![](img/c6b358a70254a55735037ceadad18a9e.png)

![](img/a8d0cf1454672283024b40b5722b56a3.png)

点击“提供商”选择大模型，我使用的是OpenRouter来调用Anthropic的Claude Sonnet4（用Claude生成工作流效果更好）

1.填写OpenRouter的APIKey

2.获取模型列表选择Claude Sonnet4大模型

![](img/08e5a3c808ec53a5b49ff4e75cbd440f.png)

来到ChatWise对话框就可以看到安装好的“n8n_server”工具，和Claude Sonnet4对话框

![](img/a91ac7a6f1024747ac2ac95722a38ecc.png)

**测试：微信公众号封面生成工作流**

我的需求是这样的：**“**请帮我做一个微信公众号封面配图工作流，逻辑是：手动输入文章或者标题，必须有“文章全文”和“标题”两个字段提炼关键词，通过即梦API生成图片” 我还特意强调可以参考我上传的工作流示例文件。

可以上传1-2个下载好的模版，借鉴n8n工作流模版给它生成的准确率更高

模版哪里找？

官方模板库：https://n8n.io/workflows

![](img/adffaf1079c3250afd8db0cadc3673bc.png)

把我的这个需求发送给AI模型，等待运行成功，点击运行

![](img/44d0b9ed16f45c15a458551e4a642bae.png)

点击运行后  生成一个名为“微信公众号封面配图生成工作流”的json文件

后面就是完善一下，点击测试工作流按照提示优化

![](img/9b536229d81146d7eb17827d93dc903e.png)

把ai生成的json文件 导入n8n

![](img/0e0eb7352762f5d15e2744d4a539258d.png)

经过优化：得到了下面的工作流

![](img/1cbc6f6c3e2465d81ce53719fc4c52ba.png)

点击测试工作流：弹出第一个节点的信息输入窗口，图片完成后返回也是这个窗口，所以不要关闭它

输入标题和尺寸 点击“生成封面配图”

![](img/4a7f07835dd2d98bccbb977589bea026.png)

工作流开始运转

最终输出公众号封面

![](img/c8f16ea508130f1d16cb9cdaee14b896.png)

最后

这套方案能极大简化n8n工作流的搭建​！你只需：

1.  写好你要做什么（提示词）​

1.  选个合适的AI模型

1.  提供一些例子文件
 AI就能自动生成一个基础的n8n工作流模板。更棒的是，这个AI生成的工作流可以立刻被外部工具（比如聊天软件）调用使用，非常方便！

对谁最有用？​

刚接触n8n、不懂怎么把需求变成具体操作节点的新手！​ 有了它：

+   AI 先给你搭好一个 基础框架（骨架）​

+   你在这个框架上手动调整、补充细节

+   这比从零开始手把手搭建快得多、简单得多，也更容易弄明白n8n是怎么工作的​！

需要注意什么？​

AI生成的模板有时不够完美，可能：

+   漏掉某些步骤（节点缺失）

+   参数设置不完全对（需要调整）

+   尤其是流程复杂的时候，出错的几率更大

+   （比如我就遇到过内容提取节点需要手动调整参数的情况）

怎么用效果最好？推荐三步走：​

1.  先让AI规划步骤：​ 告诉AI你的最终目标，让它列出需要做的具体步骤。

1.  确定关键节点：​ 根据步骤，确定n8n里需要用到哪些功能节点（比如邮件、数据库、API等）。

1.  给例子，生成配置：​ 提供一些示例文件/数据，让AI知道每个节点具体该怎么设置参数。
 按这三步来，生成的工作流更准确、更容易运行成功！​

**行动起来！用AI加**速你的自动化！​

如果在使用中遇到问题，或者想了解更多AI自动化技巧，​欢迎找俊哥交流讨论​！

感谢破局，感谢洋哥！ 一个人可以走的很快，但一群人才能走得更远！