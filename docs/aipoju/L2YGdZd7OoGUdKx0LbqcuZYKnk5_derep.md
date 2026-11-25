# N8N+飞书多维表格+MCP 打造小红书图文自动化工厂

> 来源：[https://fcnyd8nggrgd.feishu.cn/docx/L2YGdZd7OoGUdKx0LbqcuZYKnk5](https://fcnyd8nggrgd.feishu.cn/docx/L2YGdZd7OoGUdKx0LbqcuZYKnk5)

# 关于作者

各位好，我是福哥。长期深耕 AI 智能体、N8N 工作流、RPA 自动化及 AI 编程领域，拥有十余年一线开发经验。目前致力于构建一人公司与智能体协作团队，身为破局行动者与私塾成员。

全文完整阅读约需 10 分钟，动手实操大约 1 小时，若要彻底掌握，建议预留一周时间。内容较为干货，建议认真对待。如果你愿意静下心来阅读并实际操作，预期能获得以下收益：

+ 从零搭建 N8N 与飞书多维表格、MCP 的自动化流程
+ 掌握 AI 辅助文案创作与图片生成的技术路径
+ 理解小红书 MCP 的核心原理与使用方式
+ 实现小红书 MCP 自动化发布的具体落地
+ 建立系统架构思维，将复杂业务拆解为可独立运作的模块
+ 养成自动化设计思维，完成从手动操作到智能工作流的转变
+ 理解 N8N 工作流的产品化逻辑
+ 掌握 N8N 工作流的商业变现路径

![](img/477f9bb7fae524af571b03cf86ba324e.png)

[小红书自动化.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Qj0ybLPDdoIviBx3jnUcKq6lnfS)

# 开篇：新手上手 N8N 的常见障碍

在刚结束的“AI 智能体进阶版（n8n 工作流）”行动营中，我以主教练身份观察到，很多普通人在学习 N8N 时会遇到典型障碍。

N8N 本身是功能强大的工作流自动化工具，对非技术用户来说虽然比同类产品更友好，但学习过程中仍会撞上几堵墙。

## 难点一：上手门槛较高

### 自托管部署不易

N8N 最灵活的部署方式是自行托管。这对非技术背景的人来说，需要理解“Docker”、“Node.js”、“命令行”等概念，光是安装环节就可能劝退不少人。尤其在 Windows 系统上，安装是否顺利不取决于你的技术水平，而是取决于你电脑的 Windows 版本。若遇到棘手问题，重装或升级 Windows 系统能解决 90% 的故障。不过对非技术人员来说，升级系统本身就是个门槛，因为不知道会冒出什么解决不了的问题。

### 网络连通与外网访问受限

N8N 是国外开源工具，网络问题显而易见。安装环境这一步尚可穿透，但若涉及出海场景，打通网络访问是必须克服的关卡。

另外，自托管后如何让 N8N 在公网可访问（以便接收 Webhook 触发），又或如何配置内网穿透，这些都属于网络知识，超出了普通用户的常识范围。

### 流程化思维难以建立

![](img/a0d1425038b72a34fc546358d18b499b.png)

这是非技术用户攻克 N8N 时最大的门槛，也是最难熬的关卡。跨过去了，前路宽广；跨不过去，就只能停留在简单模仿，无法自主创造。

![](img/e7093d2328790037bfc131d0f738776a.png)

![](img/a6c3fb1eaee84c297a5a5e231cd9af65.png)

数据流思维虽然难建立，但也有破局之道。

![](img/d1039b19395b223f225cf3abcb2809c2.png)

![](img/6645b93ab1b872150d8e5f4b96e0e6ac.png)

![](img/81b7153fcb5fad4530f2e0522f9807b1.png)

![](img/e0fbcef986488166b80b1e4aa45f6038.png)

### 数据流思维难以构建

![](img/608727c4be05fd2aae58fe99ed92303c.png)

在 N8N 中，**数据流思维**是指理解数据如何在节点间流转、如何被转换，以及如何通过表达式访问和操作数据的能力。

对非技术人员来说，这是学习中最难逾越的坎，因为它要求我们从“做什么”的直觉思维，转变为“数据如何流动”的系统思维。

![](img/d53af04d3aa84a131973c322432e8c28.png)

![](img/d8d69a35fb97b501e054d5617d6583ad.png)

作为 N8N 工作流的架构师，内心始终要保有数据流思维。

![](img/af557fa13f173c27e9e143b11ae46719.png)

### 数据流思维的突围之路

数据流思维虽然比较难建立，但也并非没有突围办法。

![](img/5fd5fe8b1487573e1d43d211e1971cf6.png)

![](img/af4b3cbaa3bbd0703ab74186d6e41528.png)

## 难点二：商业变现不易

N8N 作为强大的工作流自动化工具，为个人和小团队提供了巨大的效率提升空间。然而，把个人技能转化为可持续的商业价值，面临多重挑战。

![](img/16755883b226e51e1c7a3a626acc6c17.png)

![](img/9ff994c752e96d4f9bfe5214289ce2ea.png)

![](img/f40c72f1593412c796c782a0ecec75b1.png)

### 商业化难点案例剖析

![](img/ca4d976ece8b94af5e16b3ab137fe5d3.png)

### 商业化突围路径

![](img/e0279ea46ed7e4c4da582acc735d1cc9.png)

![](img/54c6fe248107a24839e1e819952d4dda.png)

受到林月半子教练在行动营中分享的“n8n 小红书图文（多维表格）”启发，我决定以小红书单个场景、一个工作流为切入点，聊透 N8N 工作流的学习方法，以及如何产品化与商业化。

# 这套自动化方案攻克了哪些痛点？

福哥精准洞察小红书博主与运营人员的核心痛点，并给出高效技术方案：

+ **创作耗时过长**
  现状：手动撰写需 0.5-1 小时/篇
  方案：采用 AI 大模型辅助创作
  价值：生成时间缩短至 30 秒

+ **配图制作缓慢**
  现状：手动设计需 1-2 小时/组
  方案：引入 AI 绘图工具
  价值：出图时间缩短至 2 分钟

+ **素材管理混乱**
  现状：内容分散在各平台
  方案：集成飞书表格进行协同管理
  价值：实现内容资产的统一管理与沉淀

+ **发布效率低下**
  现状：需逐个手动处理
  方案：搭建 n8n 自动化工作流
  价值：实现任务并发执行，解放人力

# 流程架构与功能模块详解

## 业务流程图解

笔记生成链路

```
手动/Webhook触发 → 飞书数据读取 → 状态锁定 → 笔记文案生成 → 文案智能分段 → （封面内图设计 → 图片生成）(循环) → 笔记生成结果回填
```

笔记发布链路

```
手动/Webhook触发 → 飞书数据读取 → 状态锁定 → 飞书图片下载 (循环) → 文案发布 →  笔记发布结果回填
```

## 功能模块拆解

### 模块一：触发与数据准备

![](img/c359c2356da5fd6d6f5f4f81493cc7c7.png)

### 模块二：文案生成

![](img/1d261a7c88f52712890a05fc0608a4c5.png)

**智能内容分段是非常关键的一步。** 因为在小红书发布需要多张图片，所以要根据生成的文案将内容拆分成若干段，每一段背后都会生成一张配图。

> **为何要拆分？**

+ 小红书支持多图展示，用户习惯滑动浏览
+ 每张图片承载一个核心观点，更易理解
+ 分段内容便于设计对应视觉呈现

**拆分数量是可配置的**，在飞书多维表格的记录里设置：

```
minPages: 1  // 最少1页
maxPages: 3  // 最多3页
```

你可以依据内容复杂度和平台要求进行调整。

### 模块三：视觉设计

分段完成后，会由一个 AI Agent 依据分段内容，生成符合即梦风格的文生图提示词。

这个环节颇有趣味，我们的 AI 不只是简单描述图片，而是：

+ 分析每段内容的核心信息
+ 提取关键视觉元素
+ 设计符合小红书审美的画面构图
+ 确保文字和图像完美融合

![](img/940ecbce371353aa3e3fd2a5a89cf4b7.png)

### 模块四：图像生成

提示词生成完毕后，会将提示词交给 Nano banana 来生成对应图片。

![](img/fd0076e360f8f64ce031fcafd4a2ec74.png)

为何选择 Nano Banana？

小红书用户以女性为主，整体调性较高，对图片质量要求也高。国内即梦的效果很难达到高审美标准，因此选用业界最强的图片生成模型。

![](img/bbd26d8969860e45ed7c7c6eaece0178.png)

![](img/09bdadbe5a5bb4e0c2363c338508592a.png)

### 模块五：数据存储

![](img/b18ebf4037a081d28e30aa2370164c8b.png)

### 模块六：笔记生成结果整合

最后是内容存档，将小红书文案与图片同步到飞书多维表格，实现内容归档。

![](img/7539fc61d252bed9b83fdc2bc35cd21f.png)

数据聚合的核心逻辑是将分散结果汇总成完整响应。

### 模块七：笔记自动发布

![](img/e7f60bad725a998ec8373e3e9b58919c.png)

小红书笔记发布模块依赖小红书 MCP 操作小红书账号。小红书 MCP 采用开源项目。

```
https://github.com/xpzouying/xiaohongshu-mcp
```

这个工具采用 RPA 技术，模拟人为点击页面，具体实现如下：

**浏览器自动化技术**

+ 使用 **go-rod** 库（基于 Chrome DevTools Protocol）
+ 启动真实的 Chrome 浏览器实例
+ 通过 DOM 操作模拟用户行为
+ **不是 API 调用**，而是通过浏览器访问网页
+ 从页面的 window.**INITIAL_STATE** 中提取数据
+ 模拟真实用户的操作流程

相比直接 API 调用，这种方式的优势：

+ **绕过 API 限制**：无需官方 API 授权
+ **功能完整**：可访问所有网页端功能
+ **操作真实**：完全模拟用户行为

> 注意事项：

1. 小红书同一个账号不允许在多个网页端登录。可通过移动端小红书查看当前账号信息。
1. RPA 操作小红书账号存在一定封号风险。需合理控制频率并避免网页多端登录。案例作者仅做知识分享，若出现封号情况，作者一概不负责。

### 模块八：发布结果整合

![](img/83d92c60069fbaf852c71bc3f6c99d69.png)

发布完小红书笔记后也要把结果回填到多维表格，形成完整闭环，从而给运营人员清晰的结果反馈。

# 实战演示：小红书自动化工作流搭建

## 工作流界面展示

![](img/a456f24b390a74c502115b506a11da83.png)

## 环境准备与前期配置

### N8N 私有化部署搭建

#### Windows 端部署步骤

| Windows 系统要求 | Windows 11 64 位 |
| --- | --- |
|  | ![](img/9cb3f5a1a49d4fdf4a6da8439b069199.png) |
| 配置 WSL 环境，以管理员身份运行 `wsl --install`，随后重启系统 | 默认安装 Linux 发行版 Ubuntu |
| 下载 Windows 版 Docker Desktop 并完成安装 | https://www.docker.com/products/docker-desktop/ |
| Docker Desktop 主控界面 | ![](img/4b92e00fc9fb7108280f15f53b2f938f.png) |
| 在 Docker Hub 中检索 n8n | ![](img/540728f2bd7dee470e429f92cebd1a35.png) |
| 点击执行 pull | ![](img/6fd33509ef54ce2f6196644cf0eb7fde.png) |
| 建立 n8n_data 数据卷 | ![](img/da47950975668ec49462aa3cb153e84c.png) |
| 启动 Docker 服务 | ![](img/a5237606be82a84a9db987e0dd07ebcc.png) |
| 输入运行参数 | ![](img/83cead9afb5fe1e384bc742d403aea3c.png) |
|  | ![](img/f6747bc3b1a45b26c4d6adae1a50efca.png) |
| 查看容器详情 | ![](img/f03604a0ccbc3a8cc0c9ba210c477109.png) |
| 点击跳转至 N8N 网页，后续直接访问 http://localhost:5678 | ![](img/6a72fc1840a8f2041003f7218c43b351.png) |
| N8N Web 界面 | ![](img/c77214282974c077d7ed76d5f2387534.png) |
| 将 Docker 存储迁移至其他磁盘（可选） | ![](img/5f554362fc52df58fd85da50ae6bc960.png) |

#### Mac 端部署步骤

| 控制台主界面 | ![](img/56e56cb1ca666ca4b790ed83960fa4ca.png) |
| --- | --- |
| 设置数据卷，添加数据卷 | ![](img/5ef04d2dd3b615a758f8ef60aca3aa53.png) |
| 命名数据卷 | ![](img/265b876cb58efca8e6f775dd8bd9556f.png) |
| 导入镜像 | ![](img/1c782850263914744bee5ff0da349feb.png) |
| 搜索框输入 n8n，选中首个结果 | ![](img/08fff9a48fd0df9394cc8459a73b3fd3.png) |
| 查看镜像详情 | ![](img/19c37d9ea6eae7170368839c4d05a7c9.png) |
| 加载完成后，点击 Pull 按钮 | ![](img/93231e707b9765fa9df4fe4ae0be2fa2.png) |
| 等待镜像拉取完成 | ![](img/a22a994a8ce37de570a9bd706f7c4109.png) |
| 拉取结束后，进入 Images 选单 | ![](img/4f7c78d066f17992406c2dfa94868389.png) |
| 配置容器参数 | ![](img/503c8859c1a75a08364a5b007feec432.png) |
| 对容器信息进行配置 | ![](img/4ef41ccfe1a0a7e019a762a03391efeb.png) |
| 容器运行完毕后，点击 | ![](img/15a54db0f424c67a143c7ea9dd995154.png) |
| 至此容器配置全部完成 | ![](img/c34bbb7101a0a63bb19b7673e566b28e.png) |
| 输入账号密码进入下一页面 | 切记妥善保管账号与密码 |
| 登录后进入新页面 | ![](img/65fcf947e6f570a41dc5c78a0d7c87f6.png) |

> 添加镜像，注意这里需要**特殊网络**才能加载

> 容器信息一定要配置

### 飞书多维表格与 N8N 对接准备

#### 创建飞书应用，获取 AppID 与 AppSecret

| 首先访问飞书开放平台（https://open.feishu.cn/app）创建企业自建应用 | ![](img/d3310b9bff4c78c997fbb508c3a4429a.png) |
| --- | --- |
| 填写应用名称，请牢记，后续会用到 | ![](img/67e00e6b991f23ff4908e7d4e2b1c7d1.png) |
| 获取 AppID 与 App Secret | ![](img/e679549a4d24d0de1b434bcf6eb8c8d8.png) |
| 创建应用版本 | ![](img/52dcdea1a91f7ba8259ee742cec591c7.png) |
| 输入版本号，点击保存按钮 | ![](img/06338c9237c128a6a2dfa62316969330.png) |
| 确认发布应用 | ![](img/86178d0800c55a01bd0f6381dfda6924.png) |
| 开放应用权限 | ![](img/e387d33bc32100f9e98d85fcde1d73e7.png) |
| 1.  点击权限管理入口 | ![](img/64ddb6f4fd222d5e0a5e5d0120ae2e6b.png) |
| 开通用户身份凭证 | ![](img/d0ed97258426cc1a6d674c1881c70cd8.png) |
| 开通知识库权限，键入"wiki" | ![](img/167afc3728985ff558293e204657c1cf.png) |
|  | ![](img/3d4b7640e9682345cb59cf9866b1eab7.png) |

#### 如何获取个人账户 ID

# 飞书多维表格 + n8n：自动化内容线搭建指南

想把飞书表格、n8n 和 AI 能力串成一条自动流水线？本教程从环境准备、插件安装、凭证配置，到 ngrok 内网穿透与完整流程搭建，手把手教你跑通整个闭环。

建议先收藏两份官方参考资料，随时查阅：

> 官方文档（飞书开放平台）：https://open.feishu.cn/document/faq/trouble-shooting/how-to-obtain-openid

> 通过手机号获取个人账户ID：https://open.feishu.cn/document/server-docs/contact-v3/user/batch_get_id?appId=cli_a80cae260f3b900d

![](img/5251f5b356f111ea030423b6b113fa3e.png)

## n8n 接入飞书社区插件与凭证

要在 n8n 中调用飞书能力，首要步骤是安装官方社区扩展。

### 安装飞书社区扩展

- 打开 n8n 设置页面 ![](img/c17566cdc353d9833a180699fa9a2171.png)

- 切换至社区扩展管理标签 ![](img/d8f7708f3c67bd8045c8a378bd0411c6.png)

- 搜索并安装社区扩展：n8n-nodes-feishu-lite ![](img/ad67ec28360d3f5600b7f168db7b807c.png)

### 配置飞书应用凭证

- 在节点面板里添加飞书凭证

- 填入飞书应用后台获取的 App ID 与 App Secret（即创建应用时生成的鉴权信息） ![](img/ccf8004ae9b25bdd12aa5841254100a4.png)

![](img/0e5195568f7b2d701783fd65049de487.png)

![](img/c37b214ffac6da33073d9a81316053e5.png)

## 准备飞书多维表格并写入数据

扩展安装完成后，准备承载数据的多维表格，并将 n8n 模块接入其中。

### 新建飞书多维表格

- 在飞书中创建全新的多维表格 ![](img/32ac0b3bcaa3acd7ebe91da3a22797ff.png)

- 添加文档类应用组件 ![](img/7ee79e3c03fd83adca2b67c0ce49ad71.png)

- 点击“创建应用并添加”完成关联 ![](img/4568980e0d4995ca87b6420a44507b1a.png)

### 接入 n8n 节点

![](img/d2480836db92a1008ce746690d4b6d48.png)

可直接下载此配置文件快速导入：  
[飞书多维表格记录批量写入.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WkUEbhYDdo58AoxsQDPcG4JEnmh)

- 插入飞书集成节点 ![](img/ee5206194f29e93c0a32ed87c12145f9.png)

- 按实际需求调整节点参数 ![](img/089ae0477bcb26e03275e80b9f42204c.png)

```
// 节点配置

// 添加凭证
上一步配置的凭证

// 多维表格地址：https://fcnyd8nggrgd.feishu.cn/base/XTwibNKm0aMMxzsKrZlcoX6cnUd?table=tblMW9qpzvAZ5WQx&amp;view=vewHTTJG0I
// 多维表格 Token
XTwibNKm0aMMxzsKrZlcoX6cnUd
// 多维表格 ID
tblMW9qpzvAZ5WQx

// 请求体JSON 详细参考：https://open.feishu.cn/document/server-docs/docs/bitable-v1/app-table-record/batch_create
{
  &quot;records&quot;: [
    {
      &quot;fields&quot;: {
        &quot;测试&quot;: &quot;测试文本&quot;
      }
    }
  ]
}
```

### 确认写入成功

![](img/d60189b2ef1e9c94befe5b3103686fb8.png)

### 相关参考资料

> 飞书应用平台：https://open.feishu.cn/?lang=zh-CN

> 多维表格概览：https://open.feishu.cn/document/server-docs/docs/bitable-v1/bitable-overview

![](img/9bf81f62906a2bbd6886348c8ee58085.png)

## 使用 ngrok 暴露本地 n8n 服务

本地运行的 n8n 默认仅支持本机访问。若要让飞书等第三方平台调用 webhook，需要一个公网入口，ngrok 可以解决这个问题。

### 适用场景

- 随时随地连接远程主机上的 n8n 开发环境

- 将远程主机上的 n8n webhook 暴露给飞书等外部应用调用

### ngrok 安装与部署

| 步骤 | 描述 | 详情 |

| --- | --- | --- |

| 1 | 访问 ngrok 官网，注册免费账号（推荐开启代理，使用谷歌账号登录），登录后进入控制台 | ``` https://dashboard.ngrok.com/ ``` |

| 2 | | ![](img/7caeabf01fc5e4e92eafaf038124659a.png) |

| 3 | 复制 ngrok 的 Authtoken 令牌 | ![](img/5967eec9dff466e7cff9b89757fca48d.png) |

| 4 | 下载 ngrok 客户端 | ![](img/c458f70fb66148725ff1726b2fce1b91.png) |

| 5 | 解压 ngrok，在搜索栏输入 cmd 打开命令行窗口 | ![](img/217b7c84354c89e7e9150390befd5cfc.png) |

| 6 | 将 token 注册到本地 | ``` ngrok.exe config add-authtoken xxx ``` |

| | | ![](img/c4d5d96c3d4b9fffc1b82f6e72f6199f.png) |

| | | |

| | | |

| | | |

启动 ngrok 通道

在与 ngrok 相同的目录下执行：

```
ngrok.exe http 5678
```

> ngrok 会分配一个公网地址（例如 https://xxxx.ngrok-free.app），外部用户即可通过该地址访问你的本地服务。

![](img/843a745b154585958c85c1868827e0c7.png)

常见问题：

403 Forbidden: ![](img/3c54d33a05ea9311cf5ad47e8140627e.png)

### 常见问题排查

webhook 的认证信息错误 ![](img/09fc6f0b25aa15e9deadb4639f35a512.png)

## 飞书多维表格初始化与自动化规则

本案例以多维表格作为流程触发源，因此需先创建一张多维表格并配置自动化流程。

> 可直接使用现成模板快速创建：[小红书图文工厂模板](https://fcnyd8nggrgd.feishu.cn/wiki/T34bwOEmzi5SxjkbAJScOjKknLf?fromScene=spaceOverview&table=tblXn1mjMxGQF73J&view=vewKljSG6K)

由于流程需要读取和编辑表格，记得为应用添加相应权限。

![](img/100fec4bf7e2459d722e95037e54418a.png)

![](img/cffa5afe5dedd1f667b94772f0acc897.png)

### 建立自动化触发规则

为实现表格变动时自动触发流程，需额外建立自动化规则。

| 创建自定义流程 | ![](img/fea5c398e0e66b6d943e53e83a6a7876.png) |

| --- | --- |

| 新增或修改记录可以触发流程 | ![](img/935de7a2dffae4e1db9fd8a36335e7de.png) |

| 只有状态为&quot;待生成&quot;或&quot;待发布&quot;才会触发自动化流程。 | ![](img/2767ac546c19c44c5392e9d9747c7a9d.png) |

| | ![](img/e785398f6498313879bfffcf784b0350.png) |

| | ![](img/ac429fbbe4eb8aaf22c6a90ec67e3f7f.png) |

## 接入 DeepSeek 接口

接下来准备 AI 能力，先把 DeepSeek 接口接好。

| 步骤 | 操作 | 说明 |

| --- | --- | --- |

| 1 | 登录 DeepSeek 开发者后台 | ![](img/f7c68c1a0bfe6bb641f026a916fe15ae.png) |

| 2 | 充值 10 元，足够使用很长一段时间 | ![](img/e7c0543d77aa367bb53fa277751398a3.png) |

| 3 | 创建接口密钥 | ![](img/bd1df172c0fa6a0a3638a0c042ce7ee2.png) |

| 4 | 在 n8n 中新建凭证 | ![](img/7f85acb72bf1a1a44183bb5f4d586d88.png) |

| 5 | 填入接口密钥，测试连通正常 | ![](img/afea94f19783864283f8ccbcc90d851f.png) |

## 配置 KIE 多模态接口

除了文字生成，还需要多媒体模型支持。KIE 提供一站式视频、图像和音乐模型 API，成本更低、速度更快，非常适合开发者。

| 步骤编号 | 说明 | 详情 |

| --- | --- | --- |

| 1 | KIE 简介：一站式访问最佳的视频、图像和音乐模型并提供 API 服务，成本低于 Fal.ai，运行速度快，且极具开发者友好性。 | ![](img/f18446c7fbb36d93146264d852eec221.png) |

| 2 | 访问官网并注册账号 | ![](img/e75d9ca5bf1e50639ea6fe1f73a2d16c.png) |

| 3 | 登录控制台，新用户默认会有免费的体验积分额度。 | ![](img/aa94156346149032f7fdfc82317e4f71.png) |

| 4 | 积分充值支持多种方式，可以按需使用。 | ![](img/6a061d5c07d6bba98ac4cc46bb246079.png) |

| 5 | 创建 API 密钥 | ![](img/255c6320e8759995f6faa86ab0a40a71.png) |

| 6 | API 的认证方式，对应 N8N 配置 KIE 的认证方式 | ![](img/42ead13ade62c7792c9aba51f1d0609f.png) |

| 7 | n8n 中配置 KIE 的 credential | ![](img/77ee88ed33af7876800d0c544ada6b43.png) |

| 8 | | ![](img/cc19ebe0d67ec824032f94953a6bc055.png) |

| 9 | | ![](img/93e70d1cc330d303db4d8c4a1a304c81.png) |

| 10 | Nano Banana 参考文档 | 生成图像：https://kie.ai/nano-banana?model=google%2Fnano-banana | ![](img/c405d5177681cf536510be03012bb1cd.png) |

| 11 | 详细参考文档 | |

> https://docs.kie.ai/

## 部署小红书 MCP 服务

若需小红书相关自动化能力，可部署 xiaohongshu-mcp 服务。

| 步骤 | 描述 | 详情 |

| --- | --- | --- |

| 1 | golang 开发环境安装 | |

| | 打开 https://go.dev/doc/install， | ![](img/1b93ee9c00351b2d8ec0aaa3e8a1f898.png) |

| 2 | 下载 go 软件包 | ![](img/cc4379af59434d426c9f290d28032675.png) |

| 3 | 安装 go 软件包 | ![](img/b936e89caf785c3308d65f5c2593e717.png) |

| 4 | 在 powershell 上执行 go version， | ![](img/bd485475c20596225ca0a06306493e4b.png) |

| 5 | 安装 nodejs，打开 https://nodejs.org/zh-cn 进行下载安装。 | ![](img/5c9f52f46f0fe4f05af42bfc61ba7d25.png) |

| | | ![](img/b56c322f938c609e4ecf87bd5047bc5f.png) |

| 6 | 安装 Git-bash，git 是管理源码的工具 | |

| | 打开 https://git-scm.com/install/windows | ![](img/82fb40bda68436d2b83309d6d20f49fb.png) |

| 7 | 注册 github 账号，通过 google 账号进行注册 | ![](img/8f5d62c77ededeb3bb89ee198205ef3b.png) |

| 8 | 在 powershell 上生成 ssh key，这个用来拉取代码。 | |

| | | ![](img/c1a448acca6131168d91b145ec70e736.png) |

| 9 | 将前面生成 ssh key 拷贝到 github 的 ssh key 中 | ![](img/e58893e6216c8c48bf2351f4d58456ca.png) |

| 10 | 打开 https://github.com/Tomaxwell/xiaohongshu-mcp | ![](img/6599939d63d14119f752bf4539a2d6ab.png) |

| | Git clone 到本地 | ![](img/4f575ae44b2d3efdc9a1df9422a67ebf.png) |

| 11 | 切换分支到 dev | git checkout origin/dev |

| 12 | 如果你使用了全局代理，本地 clone 代码之前一定要设置 http/https 代理 | git config --global http.proxy http://127.0.0.1:7890 |

| | | ![](img/ae6a80945ab0236286c7414b387eee58.png) |

| 13 | 启动登录小红书账号 | go run cmd/login/main.go |

| 14 | 扫码登录小红书 | ![](img/32fdcc2b99eda35511a9ea85a9ca8c02.png) |

| 15 | 启动 MCP 服务 | go run . -headless=false |

| | | ![](img/12fee15c2b8b7646197ebc281edf3c43.png) |

| 16 | 验证一下 MCP 服务 | ![](img/88a8049d994dfe5149565127700619a8.png) |

| | | npx @modelcontextprotocol/inspector --force |

| 17 | MCP 检查器启动后，浏览器自动弹出监视器网站。 | ![](img/7d85027cc73fc4c1148aea8029a1d74d.png) |

| | | ![](img/ff0e63dbbc086799546fab18b298a2f0.png) |

| | | ![](img/bcdd5c7d40d9a401f1334e4bfb9abbde.png) |

| | | ![](img/9b6343209d48f6be6120838f34a77d5a.png) |

## 核心工作流搭建实操

环境与工具已就绪，进入核心环节：在 n8n 中搭建完整自动化链路。

### 触发端与数据读取模块

| 步骤 | 描述 | 详情 |

| --- | --- | --- |

| 1 | | ![](img/dc00381fbc523efd6489687fda8272f2.png) |

| 2 | | ![](img/d2961155c1df01b72e5240a321b3b384.png) |

| 3 | | ![](img/a3a0ccede46706dd54b7fa32326e1d08.png) |

| 4 | | ![](img/6ad55316e44d8673553e05b84ed109c4.png) |

| 5 | | ![](img/fa0eb96a629239f252d29d0996ab5611.png) |

| 6 | 多维表格链接填入 | ![](img/aea398c10e86f203de9ea442146a973b.png) |

| 7 | 添加飞书多维表格-解析多维表格地址节点，重命名：表格解析器 | |

| 8 | 添加飞书多维表格-查询记录节点，重命名：记录读取器，分页大小 20 | ![](img/199a44f66307aa1175bcd1bbcfe74eb7.png) |

| 9 | 添加 split out 节点，重命名：记录分发器 | |

![](img/e446a3c2cb168d94e2629027f304ed59.png)

![](img/581628cf7b7c23e3fffedf699a495e79.png)

![](img/8aec3807b97f70df9c5702887511f475.png)

![](img/28ebfca5961f6abb774b3d7d323a59b5.png)

### AI 文案生成与状态更新

**功能定义：**调用 AI 能力撰写小红书文案，并进行智能分段，为后续封面生成做准备。

| 添加 Filter 节点，重命名：记录过滤器 | |

| --- | --- |

| 添加飞书集成-多维表格 更新记录，重命名：状态锁定器 | ![](img/0d290bc832a7a636b2c4a190a055ada3.png) |

# 一键出爆款：小红书笔记全自动化工作流搭建指南

想让小红书笔记从策划、制图到发布全部实现自动化？这套流程能帮你把AI内容生成、封面设计、图片生成、飞书存储和自动发布串联成一条完整的产线。下面是具体的搭建步骤，照着做即可。

## 第一步：启动AI内容策划

先准备两个AI助手节点，分别命名为「小红书文案专家」和「小红书内容策划师」，把对应的提示词复制进去。其中内容策划师节点还需要接入大模型与输出解析器节点，确保策划结果结构化输出。

![](img/756263502c432e5be37bc28edebfbb3c.png)

![](img/70f311d3f13fc8628cb2f44d5631ca36.png)

![](img/4ece6b7c522fd1e6948e5340da6f69ea.png)

![](img/8bed0ff5ed2fe93f6d05a25ad5146195.png)

## 封面视觉方案生成模块

**功能定义：** 为每条内容页面定制专属的封面视觉方案。

操作步骤：
- 添加拆分输出节点 ![](img/03d5764cfc981047733ba153ec8f6b76.png)
- 添加循环遍历节点 ![](img/4b6b702cca684cf23d825a6fef5b7460.png)
- 添加基础大模型链节点 ![](img/2b67aa84d4cdd706092a370be354de01.png)

## AI封面图生成模块

**功能定义：** 调用谷歌Nano Banana图像生成模型，批量生成适配小红书的封面图片。

具体节点配置如下：
- 添加代码节点，命名为「生图请求参数格式化」 ![](img/1cf4dc2c203a8043f26d3370dff7b59e.png)
- 添加HTTP请求节点，命名为「生图请求」 ![](img/4246c4e0fcf75799d61f99f2aa460ea5.png)
- 添加等待节点，命名为「生图等待」，并设置合适的等待间隔 ![](img/7e7ac9099ae20e9bc142582ccd891c67.png)
- 添加HTTP请求节点，命名为「生图状态查询」 ![](img/1835845df77b9ed8c8db211adf9f0f82.png)
- 添加条件判断节点，命名为「请求状态判断」 ![](img/e55b029d9c6701268fa48e052d0da4b9.png)
- 添加条件判断节点，命名为「生图状态判断」 ![](img/657edf7363a144d906d3b1ed39be3d7b.png)
- 添加条件判断节点，命名为「结果判断」 ![](img/06b8ac6b218c4212507762d9dd34abf1.png)

## 素材上传与表格同步模块

**功能定义：** 将生成的封面图上传至飞书云空间，并同步更新多维表格记录。

步骤：
- 添加HTTP请求节点 ![](img/054729284b44c4498fac125b36c1c07b.png)
- 添加飞书-云空间上传素材节点，命名为「上传封面图至飞书」 ![](img/7c4118241d8098b09b4ce76877d067de.png)
- 添加等待节点，配置等待间隔 ![](img/c867618022248e3e2a450a75e1f328b6.png)

## 生成结果汇总模块

**功能定义：** 把已生成的文案和图片汇总到一起，并在飞书表格中更新记录状态。

配置方式：
- 添加代码节点，命名为「数据聚合器」 ![](img/1887072d82a21015521c11530c88ecc6.png)

[点击跳转->可复制文档](https://fcnyd8nggrgd.feishu.cn/docx/Qrp2dKtbDo9IPcxmoN5cIMk6nmI#share-GfFqdQg6qoWzfKx1HZacBGlAnpd)

- 添加飞书-多维表格批量更新记录节点，命名为「回写结果并标记完成」 ![](img/1f6d023c0e82f259b7cdcac6807dee53.png)

![](img/38c90301f3387dd9c81aeeeeb65cd3a2.png)

## 笔记自动发布模块

**功能定义：** 从表格中读取待发布记录，获取飞书图片链接，经过AI编辑后自动发布到小红书。

具体连接方式：
- 在表格解析器之后增加记录读取器节点 ![](img/88e47c63b7d2be7e8ae349e5e3f19eaf.png)

![](img/c35a8b90ab5ad9dc96cda7e362607403.png)

![](img/d0b5649e16e2f6fa95ff9874d29daaf5.png)

- 添加拆分输出节点，提取「小红书封面」字段 ![](img/a5e39ff6a531eab08fd7471b603bfe45.png)
- 添加循环遍历节点 ![](img/54284afcdfeff0fbd0b6a8cd296c2ee7.png)

![](img/51d8783d2df26a554e68797d80b32729.png)

- 添加HTTP请求节点，用于获取飞书访问令牌 ![](img/248e990372d7db8d24685c7b9b0a5ef5.png)
- 接口地址：https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal ![](img/6de05aff619dfa47a33c9cf349c6aaad.png)
- 获取飞书图片的临时下载地址
- 先从飞书图片临时链接中取出图片下载地址 ![](img/2aa9b1e0a27c845a9acae251694b219c.png)
- 链接地址取自循环项1中的tmp_url字段 ![](img/d9788fcf2757f870adb0afc60687ff4f.png)
- 添加汇聚聚合节点 ![](img/ddf1063808be89e4e4f9b559ff54ea2f.png)

![](img/6c69e77fe133454e497dd5b3d9c22483.png)

- 添加字段编辑集合节点 ![](img/bd05968c9767f8e1ec5bd57eba6d6eef.png)

![](img/7ea9d7725fa9e62cb5551b56181bc98a.png)

![](img/b18f33519fb1d0ad40f29c033cfb9a4f.png)

- 添加AI代理节点 ![](img/02e78adb0ee45ef6635682f729a08fee.png)
- 编辑节点 ![](img/0641845341638949391d4cfde2b8ae90.png)
- 添加MCP客户端节点 ![](img/272464d88a495d26e2e79030c3030d20.png)

## 发布结果整合模块

**功能定义：** 汇总发布结果，并将状态回写到多维表格中。

处理流程：
1. 调用代码节点执行数据聚合 ![](img/cedc844280505d7d18e84bda8ff1abe2.png)

![](img/4c6fd6869dea7f50d70cd8bae5f5222d.png)

2. 将发布结果回填至多维表格 ``` // 获取图像生成结果和分页数据 const allChunks = $input.all(); const recordsToUpdate  = $(&amp;#x27;记录过滤器1&amp;#x27;).all();  console.log(&amp;quot;需要更新的记录数量:&amp;quot;, recordsToUpdate.length);  // 组装成批量更新格式 - 只更新状态字段 const records = recordsToUpdate.map(record =&amp;gt; {   return {     &amp;quot;record_id&amp;quot;: record.json.record_id || record.record_id,     &amp;quot;fields&amp;quot;: {       &amp;quot;状态&amp;quot;: &amp;quot;已发布&amp;quot;     }   }; });  const finalResult = {   &amp;quot;records&amp;quot;: records };  console.log(&amp;quot;批量更新状态结果:&amp;quot;, finalResult);  return {   json: {     finalJsonPayload: JSON.stringify(finalResult)   } };  ```

[点击跳转->可复制文档](https://fcnyd8nggrgd.feishu.cn/docx/Qrp2dKtbDo9IPcxmoN5cIMk6nmI#share-FCd1dcxIWochy7xvVrRc7vd4nBd)

3. 添加飞书相关节点 ![](img/c9b05f3e6e90cdb04b006931b1799e58.png)

![](img/b07c52e291cfef3f14328cfb297d6505.png)

4. 批量更新多维表格记录 ![](img/95977623e905f475db610c429f608881.png)

![](img/7ad04c6d5e46f3615e2b25ffe8cb4e66.png)

# 常见问题与报错处理

## 飞书节点异常处理

| 问题现象 | 报错信息 | 解决方法 |
| --- | --- | --- |
| 知识库应用权限不足 | ![](img/f4a44cf9392ff3b376e7d12cd1ad64fe.png) | ![](img/51a142958fcc6067ed4983562c48908c.png) |
| 91403错误 | ![](img/d1f85bb3814a9613b8473d11abc1bc3a.png) | https://open.feishu.cn/search?from=header&page=1&pageSize=10&q=91403&topicFilter= |

## xiaohongshu-mcp模块报错（6.2）

| 问题现象 | 报错信息 | 解决方法 |
| --- | --- | --- |
| 工具处理器崩溃 | ![](img/a726c171bddb336124487e510d1df8ca.png) | 方法一：重启xiaohongshu-mcp |
| 无法切换小红书账号 | 无 | 使用福哥提供的开源仓库，切换到dev分支 |