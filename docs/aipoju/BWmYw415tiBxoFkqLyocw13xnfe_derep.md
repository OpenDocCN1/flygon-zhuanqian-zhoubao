# 五分钟搞定 n8n + MCP，亲手做你的首个 AI 自动化流程

各位好，我叫俊哥，加入破局行动家大约两个月了。以前在字节跳动以及多家国有大型企业累计了十五年互联网与云计算从业经验，涉及 IaaS、PaaS、SaaS、公有云及私有云、容器与微服务，还有人工智能应用领域。现专注 AI 企业培训、AI 编程和海外业务落地，想要把 AI 真正落地，帮助用户降本增效。

AI 编程和智能体近来非常火爆，洋哥在破局社群里反复提及，并已应用到公司日常运营。我个人最近亲手上手了 claudeCode 和 n8n 工作流，融合了智能体与 AI 编程，这正是所谓的“智能驱动的编程范式”。

claudeCode 在本地的环境搭建（Windows WSL）细节，星球里其他圈友已经写得很详细，Windows 和 Mac 版本都有，这里不再赘述。普通人完全可以借助 AI 编程做出能落地的小工具。

![](img/0788a48dcaf56b806d22cc5ca1108f51.png)

![](img/883327c2498d41fa20e8d444f3a8110f.png)

![](img/c458f4a33eafd1fec0adef1b391dd2bf.png)

之前使用的镜像站不太稳定，后来切换到了 Kimi K2，这不是本文重点，效果如下图所示，切换方法不清楚的朋友可以私聊我。

![](img/76eb12dfcb54785436b96d7a3854a51b.png)

![](img/75ddd452170b899683e329b468be87e5.png)

![](img/3e4f5388c4d7012b29c307f824da17c2.png)

![](img/4af8d3df8404ba3c68b60f750ba1671c.png)

把 VS Code 和 claudeCode 配在一起非常好用，Cursor 我已经删除了。

![](img/7d0d954ccf31d6a002fb4881407db302.png)

我的 AI 站

![](img/7f3c26c6143d008937faba384ec7ccab.png)

观众看到的效果还算不错，但这不是本文重点，因为星球里关于 claudeCode 的文章已经很多，我不再展开。今天重点来拆解最近在海内外非常火的工作流工具 n8n！

不多废话，直接开始。

## 前言：什么是 n8n

把 n8n 想象成一个可视化的自动化流水线搭建器，如果你接触过 Coze 或 Dify，就能快速上手——通过拖拽组件就能完成工作流开发，如下图所示。

![](img/28d617c2a59fa1cea8b6b5df08ab2d16.png)

### 1、为什么选 n8n？核心优势拆解

- 首先是开源免费，支持私有化部署  
  代码完全公开，可以本地或私有云部署，数据百分之百自主掌控，避免云平台隐私泄露。企业敏感信息（如 API Key、账号）无需外传。  
  跟 Coze 比，Coze 仅提供 SaaS，不支持私有化；Dify 虽然支持私有部署，但部分企业级功能收费。

- 其次是集成能力强，支持自定义扩展  
  自带 400 多个预构建节点（例如 Slack、MySQL、OpenAI），通过 HTTP Request 节点可连接任意 API。  
  允许用 JavaScript 或 Python 编写自定义节点，甚至引入 npm 或 Python 库，实现深度业务逻辑。  
  Coze 依赖预设插件，扩展性弱；Dify 插件仅限 API 调用，无法深度编码。

- 再者是复杂工作流编排能力出色  
  支持可视化拖拽与代码混编，适合多分支决策和长周期任务（比如等待回调最长可达一年）。  
  支持事件驱动、错误重试、步骤检查点，保障流程可靠性。  
  Coze 侧重简单对话流，复杂逻辑支持弱；Dify 专注聊天类应用，缺乏多系统协同能力。

- 最后是不受厂商锁定，成本低且可控  
  没有订阅费，只需要自备服务器资源，长期成本更低。  
  企业可以复用流程模板，跨团队或跨项目迁移很方便。

### 2、与 Coze、Dify 的主要差异

### 3、工具选型建议

- 选 n8n：  
  需要完全掌控数据隐私（金融、医疗等敏感行业）；需要深度定制复杂流程（如供应链协同、数据清洗）；技术团队较强，追求零长期成本。

- 选 Coze：  
  个人或小团队需要三天内上线对话机器人，且没有技术背景；依赖字节生态（抖音、飞书快速发布）。

- 选 Dify：  
  聚焦企业级知识库问答，需要 RAG 增强和多模型支持；能接受部分付费功能，在开发效率与可控性之间取得平衡。

## 一 部署 Docker 与 n8n

### 相关链接

- Docker 官网：https://www.docker.com/  
- n8n 官网：https://n8n.io/

安装好 Docker Desktop 后，界面如下所示。

![](img/f0d8904bfe902aad6c5a094d322dfad4.png)

![](img/3abf91b5d3037a3e230cd5f1b0321f97.png)

在终端运行下面两行指令即可安装 n8n，如果下载失败大概率是网络问题（比如需要代理），这部分不展开，有需要的朋友可以通过星球介绍找到我。

docker volume create n8n_data

docker run -d --name n8n --restart unless-stopped -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n

![](img/b1245cf16de1a4f5c247adc6b1031003.png)

安装完成

![](img/ad4b81ba835cc89a4a5a8c13b895e694.png)

n8n 已成功启动。关于 Docker 常用操作命令，有需要的同学可参考下方列表。

### Linux 下 Docker 容器、进程与日志管理命令

- 运行容器：docker run -it 镜像名 /bin/bash  
- 退出容器：exit 或者 Ctrl+P+Q  
- 查看所有容器：docker ps -a  
- 查看运行中的容器：docker ps  
- 重启容器：docker restart 容器ID  
- 重启容器后进入交互式：docker start -i 5c6ce895b979  
- 进入容器：docker attach 容器ID  
- docker exec -it 容器ID /bin/bash  
- $ docker ps // 查看所有正在运行容器  
- $ docker stop containerId // containerId 是容器的 ID  
- $ docker ps -a // 查看所有容器  
- $ docker ps -a -q // 查看所有容器 ID  
- $ docker stop $(docker ps -a -q) // 停止所有容器  
- $ docker rm $(docker ps -a -q) // 删除所有容器  

- Docker 停止 n8n  

```
docker stop n8n
```

- Docker 打开 n8n  

```
docker start n8n
```

最后访问 http://localhost:5678，本地 n8n 即安装成功。

![](img/d17a045fd39f62d76708b9242ee286e7.png)

接下来按要求注册登录即可，没有什么卡点。

![](img/7b19b3900f03076f2d5c3f289a972fc4.png)

## 二 构建工作流

创建一个新的工作流。

![](img/18373f9b44b57d118228629934a45044.png)

点击“添加第一步”，选择手动触发器（Trigger manually）。桌面上会出现第一个节点，点击右侧加号继续添加节点。

![](img/9d57de317bf670533acbbedc5461af2f.png)

平台内置了大量可用的工作流模板。

![](img/256feee2e1fc0dcd20c3b1044ff0e8fd.png)

![](img/99db0af9501cee891284b149a3869e89.png)

支持直接导入，简直是懒人福音。

![](img/d03d4b83df44879b5a8508594a9c44f6.png)

GitHub 上同样有不少实用的工作流模板。

![](img/481edf1cb9a6b562033a6284b2bb477f.png)

导入后这类模板往往比较复杂，这里不展开。接下来带着大家从零手搓一个工作流。

![](img/770ec00368442104caefbcd81cf36fab.png)

![](img/fa3a3508832131e67b732af4247941ab.png)

例如监控 X 博主并把最新资讯导入 Excel，这个我已经调通了，注意要设置 X 的凭据。

推特凭据

![](img/8ad339da3e0ebcb360d092e9808cf390.png)

推特数据最后倒入表格。

![](img/2f5401ac0ec199e7fffe1ded5ce6967d.png)

不过今天我打算打造一个自己的工作流，所以从零开始，手搓一个监控工作流，如下所示。

![](img/2c17325f461ba1939d6308b81e09ab94.png)

设置每天早上 8 点触发。

![](img/289d770c71af7ec98e0c38dd99a43553.png)

![](img/c504750d79c311047a6df773a0f0e0a1.png)

添加 AI 代理节点，选择 DeepSeek 大语言模型。

![](img/440c558fdc6f426d58da2bfccdef2a05.png)

![](img/b441643ad6312cdd6ac76d79ffcd9551.png)

配置稿定 API Key。

![](img/fa28a3f2a220638ccf0170cdb379e0e9.png)

![](img/257fe9ca19d5931d6afaf0d98eec1969.png)

![](img/9b57dd5efc9523b5910ddce82b4f7dce.png)

成功连接。

![](img/ee2836a4d7a188706c07f10ab2dc0ce4.png)

还要注意一点：大模型节点余额得充足。我之前运行 n8n 报错，排查后发现是 DeepSeek 余额不足，记得及时充值。

![](img/d1fd922f33b8a8dfa5efbbdeb11eec66.png)

![](img/8e09ef759a02ab41f21d6de2c6b42c2c.png)

记忆节点这里暂时不需要。

![](img/e8719a6b9b9d5c60cf8b2df75c900bba.png)

测试基本流程，让它自我介绍，回答正确。

![](img/a7cbf0ab78a36752691e98197671617b.png)

## 三 接入飞书多维表格

我希望把信息最终写入飞书多维表格，但飞书不是默认节点，需要用其他方式接入，先点设置。

![](img/c90522c625ca390bb2568b0cbaaedcb0.png)

然后选社区节点。

![](img/c03f433b7ec86b00cc2294814d39cc77.png)

填写 npm 包名称。

![](img/9c99692be3439914a783a1c0945918f4.png)

输入包名并安装。

![](img/a00700629322dc84f2ea4523109a5550.png)

输入 feishu，就是红框显示的那个。

![](img/4c46d46384776c3ffc6cea67864a7469.png)

填写包名后点 install 安装。

![](img/97eb58d11c458dcb51a2b16ed6ba6933.png)

安装成功后，回到主界面。

![](img/5c31f7dd572d44166c74404ef06a0673.png)

在工具区域添加飞书节点，并为其添加凭据。

![](img/9e3be5b803599ae7df0faa8c0f501114.png)

![](img/bed2ab6528ad94d4b470b27290f18076.png)

前往飞书官网查找 appId 和 appSecret。有个小技巧：直接在搜索框搜 appId 和 appSecret 即可，也可通过飞书开发者平台查看。

![](img/3c76fca6be5b2a42eae9310662fedcb5.png)

![](img/75fcdecd4fb527d14a0434c718e7b33c.png)

新建一个新闻发送应用，就是这两个字段。

![](img/2a9a4398ee379fe8b738b5bba6352054.png)

![](img/635d87507d7a7dbb82679dbdb3371b5d.png)

回到飞书节点配置页面，连接成功。把其他选项也配置好。

![](img/f30cd2655abeb6d29c681d4654f8a270.png)

![](img/5dc6ffaa846ac71ee962d5f6473e8b0e.png)

通过飞书多维表格地址进行配置，并记得授权权限。

![](img/ae700d8fd99ad4b6452fbcf7927be3a0.png)

![](img/357ab346946843f4d78efd300c7456cb.png)

![](img/5a2f862cd8911d567e3a94c8e4456801.png)

![](img/f58c331da6805db35a9a9d759508c4ad.png)

最后把飞书也加入到工作流中。

![](img/0a55acb17413cf576f227ad29cb92884.png)

飞书多维表格如下。

![](img/635e16a9b9bf302ec6adcdd2a175136d.png)

这种方式比较原始，相当于完全手动搭建 n8n，其实可以借助 AI 自动生成工作流。

## 四 利用 MCP 自动生成 n8n 工作流

下载 n8n-mcp-server 项目，地址：https://github.com/leonardsellem/n8n-mcp-server

第一步，拉取 Docker 镜像：需要从 Docker Hub 拉取该项目镜像，在命令行工具中执行以下命令。

```
docker pull leonardsellem/n8n-mcp-server
```

或者直接在客户端操作。

![](img/0d4a9d4b712ad6300300194bb5db5fe4.png)

第二步，运行 Docker 容器：执行完上述命令后，继续运行下面这条命令，把占位符（例如 http://your-n8n:5678/api/v1 和 your_n8n_api_key）替换成你自己的配置信息。（等号后面的内容）

N8N_API_URL：你的 n8n 实例的 API URL。  
N8N_API_KEY：你的 n8n API 密钥。  
N8N_WEBHOOK_USERNAME：Webhook 认证的用户名。  
N8N_WEBHOOK_PASSWORD：Webhook 认证的密码。

运行完命令后，若返回 “n8n MCP Server runing on stdio”，即表示安装成功。

```
docker run -e N8N_API_URL=http://your-n8n:5678/api/v1 \
-e N8N_API_KEY=your_n8n_api_key \
-e N8N_WEBHOOK_USERNAME=username \
-e N8N_WEBHOOK_PASSWORD=password \
leonardsellem/n8n-mcp-server
```

![](img/929a018e2f70bae62cd58ddf570e6f15.png)

下载 AI 对话工具“ChatWise”，地址：https://chatwise.app/ 下载后打开界面：

1. 点击左下角加号，选择命令行，新建一个命令。  
2. 修改 ID 名称，方便区分，比如 n8n_server。  
3. 在命令框粘贴下面这段命令（与上一步相同，替换成你自己的信息）。

```
docker run -i  -e N8N_API_URL=`http://your-n8n:5678/api/v1` -e N8N_API_KEY=[你的API密钥] -e N8N_WEBHOOK_USERNAME=username -e N8N_WEBHOOK_PASSWORD=password leonardsellem/n8n-mcp-server
```

粘贴完命令后，点击“查看工具”，下方显示工作流的工作类型说明即表示安装成功。

![](img/c6b358a70254a55735037ceadad18a9e.png)

![](img/a8d0cf1454672283024b40b5722b56a3.png)

点击“提供商”选择大模型，我用的是 OpenRouter 调用 Anthropic 的 Claude Sonnet4（用 Claude 生成工作流效果更好）。

1. 填写 OpenRouter 的 APIKey。  
2. 获取模型列表，选择 Claude Sonnet4 大模型。

![](img/08e5a3c808ec53a5b49ff4e75cbd440f.png)

进入 ChatWise 对话框，就能看到已安装的 “n8n_server” 工具，以及 Claude Sonnet4 对话框。

![](img/a91ac7a6f1024747ac2ac95722a38ecc.png)

### 测试：微信公众号封面生成工作流

想让n8n自动化搭建变得简单？这套基于AI的方案正是为零基础新手设计的。你不需要从零开始拼凑节点，只需把需求告诉AI，它就能帮你搭出一个能直接运行的基础工作流模板，甚至能被微信等外部工具调用。对于还不懂如何将想法转化为n8n节点的朋友来说，这比手动搭建快得多，也更容易上手。

以制作微信公众号封面配图为例。你需要一个能接收“文章全文”和“标题”两个字段的流程，自动提取关键词，再调用即梦API生成封面图。为了让AI生成更精准的工作流，建议事先准备1-2个已下载的n8n模板文件作为参考，官方模板库地址是 https://n8n.io/workflows。

具体怎么做？把你的需求描述发送给AI模型，等待它运行成功后点击运行按钮。![](img/adffaf1079c3250afd8db0cadc3673bc.png)

运行完成后，AI会输出一个名为“微信公众号封面配图生成工作流”的JSON文件。![](img/44d0b9ed16f45c15a458551e4a642bae.png)

接下来，先别急着导入，可以点击测试工作流，根据提示对流程进行优化和完善。

![](img/9b536229d81146d7eb17827d93dc903e.png)

将AI生成的JSON文件导入你的n8n平台。

![](img/0e0eb7352762f5d15e2744d4a539258d.png)

优化完成后，你就得到了一个可运行的工作流。

![](img/1cbc6f6c3e2465d81ce53719fc4c52ba.png)

点击测试工作流时，会弹出第一个节点的参数输入窗口，图片生成完毕后也会回到这个窗口，所以请不要关闭它。在这里输入文章标题和图片尺寸，然后点击“生成封面配图”。

![](img/4a7f07835dd2d98bccbb977589bea026.png)

工作流开始运转，最终你会得到公众号封面图片。

![](img/c8f16ea508130f1d16cb9cdaee14b896.png)

不过要注意，AI生成的模板并不总是完美，偶尔会出现节点缺失、参数设置不准确的情况，尤其是流程比较复杂时，出错概率会更高。比如内容提取环节的参数，往往需要你手动微调。

想要让生成的工作流更准确、更容易跑通，建议遵循这三步：

1. 让AI先规划步骤：明确最终目标，请AI列出具体操作步骤。
2. 确定关键节点：根据步骤，确认n8n中需要用到哪些功能节点（如邮件、数据库、API等）。
3. 提供示例生成配置：给AI一些示例文件或数据，让它知道每个节点该如何设置参数。

动手试试吧！用AI加速你的自动化之旅。如果在使用过程中遇到问题，或想了解更多AI自动化技巧，欢迎找俊哥交流讨论。

感谢破局，感谢洋哥！一个人可以走得很快，但一群人才能走得更远！