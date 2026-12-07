# 本地跑通Coze开源版







Coze 这次把核心能力开放出来了，并且选择的是约束非常少的 Apache 2.0 许可。也就是说，大家既能免费获取代码、在本地运行，也能把它用到商业项目里。

这次公开的两个重点工程，一个是扣子开发平台，另一个是扣子罗盘。

![](img/3256e0e338b71f0cd4dcb2863d198f49.png)

其中，Coze Loop 更像给研发人员准备的智能体全生命周期工作台，覆盖搭建、调试、测评、运行观测等环节。开源版本会把关键能力开放出来，例如 Prompt 调试、版本管理、可视化对照、多维度自动评测，以及 Trace 全链路追踪等。它还能对接 OpenAI、火山方舟这类模型服务，方便二次开发；社区资料也比较丰富，许可证同样为 Apache 2.0。

Coze Studio 则更容易被大家识别，它属于一站式智能体开发工具，支持零代码或低代码方式，内置模型服务管理、智能体/应用/工作流搭建、开发资源管理，以及 API、SDK 等能力。日常常说的 Coze 开发工具，指的就是它。

![](img/feada4f83978c7927483bc229c6fa964.png)

**项目仓库：**

[https://github.com/coze-dev/coze-studio](https://github.com/coze-dev/coze-studio)

[https://github.com/coze-dev/cozeloop](https://github.com/coze-dev/cozeloop)

这次开源使用的是非常宽松的 Apache2.0 协议，下载、部署、商用都不需要额外授权。硬件要求也压得很低，最低只要 2 核 CPU、4 GB 内存，普通笔记本或台式机基本都能带起来。

开源版本和官方线上商业版并不是完全一样。当前开源版主要包含这些能力：

1. **模型服务**：维护模型清单，可连接 OpenAI、火山方舟等在线或本地化模型。
2. **智能体搭建**：完成智能体的编排、发布与治理，也能挂载工作流、知识库等资源。
3. **应用搭建**：创建并上线应用，用工作流承载业务逻辑。
4. **工作流搭建**：支持新建、调整、发布、移除工作流。
5. **开发资源**：可创建并维护插件、知识库、数据库、提示词等资产。
6. **API 与 SDK**：通过 OpenAPI 创建会话、发起对话，也可借助 Chat SDK 把智能体或应用嵌入自有系统。

接下来是完整的本地落地流程：

### 环境要求

1. 开始前，先确认设备至少达到 2 核、4 GB 的最低配置。
2. 提前装好 Docker 与 Docker Compose，并确保 Docker 服务已经运行。

如果本机还没有 Docker，可以用豆包搜索完整安装教程，照着步骤装好即可。

![](img/81d93f25a797f1e6253e7ab21e820f9b.png)

![](img/8784e9e08437c67bec65a3c810efdfbe.png)

### 2 获取源码

先把仓库拉下来：

git clone https://github.com/coze-dev/coze-studio.git

### 3 配置模型

接下来要从模板目录里挑一个模型配置，放到正式配置目录中。以 doubao-seed-1.6 为例，可以执行：

cd coze-studio

# 复制模型配置模版
cp backend/conf/model/template/model_template_ark_doubao-seed-1.6.yaml backend/conf/model/ark_doubao-seed-1.6.yaml

也可以更直观地理解：打开 backend/conf/model/template 后，会看到多种模型模板。如果你想换用 claude、gemini，就把对应模板复制到 backend/conf/model 下。

![](img/9096ce1a6a2adb9c50ac74bf7807d251.png)

复制完成后，需要进入配置目录，把刚复制的文件打开并补齐参数：

1. 进入 backend/conf/model，打开 ark_doubao-seed-1.6.yaml。
2. 填写 id、meta.conn_config.api_key、meta.conn_config.model，然后保存。
3. id 是 Coze Studio 内部识别模型用的编号，需要开发者自定义，必须是非 0 整数，并且不能重复；模型上线后不要改动。
4. meta.conn_config.api_key 是模型服务侧的密钥。以豆包为例，它走火山引擎服务，登录火山引擎控制台，在 API 访问密码处就能拿到。
5. ![](img/fa0a2ca243245fc97a034caad6a1fee3.png)
6. meta.conn_config.model 填的是模型服务里的 model ID；本示例对应火山方舟 doubao-seed-1.6 的推理接入点 Endpoint ID。

获取 Endpoint ID 的步骤是：进入火山引擎在线推理模块，新建推理接入点。

![](img/bd66e734f7e3320d1b143af904e9a392.png)

创建成功后，页面里标出的那段内容就是 Endpoint ID。

![](img/73dd7564b941ee2a3ef2ca476a1ef07f.png)

### 4 部署启动服务

第一次运行需要先拉镜像并在本地构建，进入项目根目录后依次执行：

cd docker
cp .env.example .env
docker compose --profile '*' up -d

镜像体积不小，下载需要一点耐心。

![](img/2ecb6001dd9e5bad751ab0a169ede1c4.png)

当终端出现 "Container coze-server Started"，说明服务已经起来了。

![](img/1515fb4ea02da4268d015b44815e569e.png)

随后打开浏览器，输入 http://localhost:8888/ 就能看到 Coze Studio 页面。第一次进入时，随便填一个邮箱和密码完成注册即可进入首页。

![](img/fb53275166a9871ce234202190971181.png)

进去后可以随手创建一个智能体，试着调用一下大模型。如果能正常返回结果，说明本地环境已经部署成功。

![](img/b88a15e4bc60db017c720aef36e1f422.png)

不过也要客观看待：开源版虽然能跑，但和官方商业版相比仍少了商城、插件、模板等不少现成内容，很多能力需要自行补齐。所以如果只是普通个人使用，本地部署的收益并不高，直接用线上版本会更省事。

![](img/693d20fb3e65e1419b5372485771fd4b.png)

从更大范围看，Coze 开源对企业更友好。公司可以基于它做二次开发，或者把它嵌入既有业务流程，这也会加速 AI Agent 构建平台的演进。

与 Dify、fastgpt 相比，Coze 的一个明显优势是能够免费用于商业场景。