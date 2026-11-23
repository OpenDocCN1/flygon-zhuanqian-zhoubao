# N8N+多维表格+MCP打造小红书图文工厂教程贴

> 来源：[https://fcnyd8nggrgd.feishu.cn/docx/L2YGdZd7OoGUdKx0LbqcuZYKnk5](https://fcnyd8nggrgd.feishu.cn/docx/L2YGdZd7OoGUdKx0LbqcuZYKnk5)

# 大家好，我是福哥，专注于AI智能体，N8N工作流，RPA自动化，AI编程方向，10年+程序员牛马，正在打造1人公司+智能体牛马团队中，破局行动家&私塾成员。

该帖子全程阅读10分钟，上手实操1小时，完全消化领会至少需要一周。建议大家谨慎阅读。

但是对于认真阅读和实践的小伙伴，至少会有以下收获。

+   搭建完整的N8N+飞书多维表格+MCP自动化工作流

+   掌握AI文案生成和图片创作的技术实现

+   掌握小红书MCP的基本原理和使用方法。

+   掌握通过小红书MCP自动化发布的技术实现。

+   培养系统性架构思维：学会将复杂业务拆解为模块化组件

+   掌握自动化设计思维：从手工操作到智能工作流的思维转变

+   了解N8N工作流的产品化思路

+   了解N8N工作流的商业化落地

![](img/477f9bb7fae524af571b03cf86ba324e.png)

[小红书自动化.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Qj0ybLPDdoIviBx3jnUcKq6lnfS)

# 前言

在刚刚结束的“AI智能体进阶版（n8n工作流）”行动营中，我从主教练的视角出发，觉察到了普通人学习N8N的一些痛点。

N8N固然是一个强大的工作流自动化工具，但是对于非技术人员来说，虽然比很多同类工具更友好，但在学习过程中确实会遇到一些典型的痛点。

## **痛点一：学习曲线陡峭**

### 私有化部署难

N8N最灵活的部署方式是自托管。这对普通人来说，需要理解“Docker”、“Node.js”、“命令行”这些概念，光是安装这一步就可能劝退很多人。尤其是Windows系统上的环境安装，顺利与否跟你的技术水平无关，跟你电脑的windows系统有关。遇到疑难杂症，升级windows系统可以解决90%的问题。

但是对于非技术人员来说，升级windows系统可能就是个坎，因为不知道这个过程会冒出什么解决不了的难题。

### 网络与访问难

N8N作为国外开源的工具，网络之难是显而易见的。安装环境这一步尚且可以穿透，但是涉及到需要完成的一些出海场景，那突破网络访问难关是必须要做到的。

另外子托管后，如何让 N8N 能在互联网上被访问（以便接收 Webhook 触发），或者如何配置内网穿透，这些都是网络知识，超出了普通用户的常识范围。

### 流程思维转变难

![](img/a0d1425038b72a34fc546358d18b499b.png)

这是非技术人员学习N8N过程中最根本、也最煎熬的一道坎。跨过去了，海阔天空；跨不过去，就只能停留在简单模仿，无法自主创造。

![](img/e7093d2328790037bfc131d0f738776a.png)

![](img/a6c3fb1eaee84c297a5a5e231cd9af65.png)

数据流思维虽然比较难建立，但是也不乏一些破局之道。

![](img/d1039b19395b223f225cf3abcb2809c2.png)

![](img/6645b93ab1b872150d8e5f4b96e0e6ac.png)

![](img/81b7153fcb5fad4530f2e0522f9807b1.png)

![](img/e0fbcef986488166b80b1e4aa45f6038.png)

### 数据思维建立难

![](img/608727c4be05fd2aae58fe99ed92303c.png)

在N8N中，**数据思维**是指能够理解数据如何在节点间流动、如何被转换，以及如何通过表达式访问和操作数据的能力。

**对于非技术人员来**说，这是学习过程中最难跨越的一道坎，因为它要求我们从"做什么"的直觉思维，转变为"数据如何流动"的系统思维。

![](img/d53af04d3aa84a131973c322432e8c28.png)

![](img/d8d69a35fb97b501e054d5617d6583ad.png)

作为N8N工作流的架构师，心中一定要始终有数据流思维。

![](img/af557fa13f173c27e9e143b11ae46719.png)

### 数据思维的破局之道

数据流思维虽然比较难建立，但是也不乏一些破局之道。

![](img/5fd5fe8b1487573e1d43d211e1971cf6.png)

![](img/af4b3cbaa3bbd0703ab74186d6e41528.png)

## **痛点二：商业化难**

N8N作为强大的工作流自动化工具，为个人和小团队提供了巨大的效率提升潜力。然而，将个人技能转化为可持续的商业价值面临着多重挑战。

![](img/16755883b226e51e1c7a3a626acc6c17.png)

![](img/9ff994c752e96d4f9bfe5214289ce2ea.png)

![](img/f40c72f1593412c796c782a0ecec75b1.png)

### 商业化难点实例分析

![](img/ca4d976ece8b94af5e16b3ab137fe5d3.png)

### 商业化破局之道

![](img/e0279ea46ed7e4c4da582acc735d1cc9.png)

![](img/54c6fe248107a24839e1e819952d4dda.png)

> 受到林月半子教练在行动营中分享的“n8n小红书图文(多维表格)”的启发，我决定以小红书单个场景一个工作流重点聊透N8N工作流该怎么学习以及怎么产品化及商业化。

# 小红书自动化案例解决什么问题？

福哥精准洞察小红书博主/运营人员的核心痛点，并提供高效的技术方案：

+   **痛点：笔记创作耗时**

+   现状：手动撰写需0.5-1小时/篇笔记

+   方案：采用AI大模型辅助创作

+   价值：生成时间缩短至30秒

+   **痛点：图片设计繁琐**

+   现状：手动设计需1-2小时/组

+   方案：引入AI绘图工具

+   价值：出图时间缩短至2分钟

+   **痛点：内容管理分散**

+   现状：内容分散在各平台

+   方案：集成飞书表格进行协同管理

+   价值：实现内容资产的统一管理与沉淀

+   **痛点：批量发布低效**

+   现状：需逐个手动处理

+   方案：搭建n8n自动化工作流

+   价值：实现任务的并发执行，解放人力

# 流程设计及功能拆解

## 流程设计

笔记生成流程

```
手动/Webhook触发 → 飞书数据读取 → 状态锁定 → 笔记文案生成 → 文案智能分段 → （封面内图设计 → 图片生成）(循环) → 笔记生成结果回填
```

笔记发布流程

```
手动/Webhook触发 → 飞书数据读取 → 状态锁定 → 飞书图片下载 (循环) → 文案发布 →  笔记发布结果回填
```

## 功能拆解

### 1、触发与数据准备模块

![](img/c359c2356da5fd6d6f5f4f81493cc7c7.png)

### 2、文案生成模块

![](img/1d261a7c88f52712890a05fc0608a4c5.png)

**智能内容分段是一个非常关键的步骤。因为发小红书我们需**要很多的图片，所以需要根据生成的文案将内容分段，每一段背后都会生成一张图片。

> **为什么要分段？**

+   小红书支持多图展示，用户习惯滑动浏览

+   每张图片承载一个核心观点，更容易理解

+   分段内容便于设计对应的视觉呈现

**这个分段数量是可以配置的**，在我们的飞书多维表格的记录里配置：

```
minPages: 1  // 最少1页
maxPages: 3  // 最多3页
```

你可以根据内容复杂度和平台要求来调整。

### 3、视觉设计模块

分段完成后，**会有一个AI Agent，根据分段的内容**，来生成一个符合即梦风格的文生图的提示词。

这个环节很有意思，我们的 AI 不只是简单地描述图片，而是：

+   分析每段内容的核心信息

+   提取关键的视觉元素

+   设计符合小红书美学的画面构图

+   确保文字和图像的完美融合

![](img/940ecbce371353aa3e3fd2a5a89cf4b7.png)

### 4、图像生成模块

提示词生成完后，我们会将提示词扔给Nano banana让他生成对应的图片。

![](img/fd0076e360f8f64ce031fcafd4a2ec74.png)

为什么选择Nano Banana?

小红书的用户以女性为主，一般调性比较高，对图片的质量要求也比较高。使用国内的即梦出来的效果很难达到高审美的要求，因此选择业界最强的图片生成模型。

![](img/bbd26d8969860e45ed7c7c6eaece0178.png)

![](img/09bdadbe5a5bb4e0c2363c338508592a.png)

### 5、数据存储模块

![](img/b18ebf4037a081d28e30aa2370164c8b.png)

### 6、笔记生成结果整合模块

最后就是内容存档了，我们将小红书文案、图片，都会同步到飞书的多维表格里，实现内容的归档。

![](img/7539fc61d252bed9b83fdc2bc35cd21f.png)

数据聚合的核心逻辑是将分散的结果汇总成完整的响应。

### 7、笔记自动发布模块

![](img/e7f60bad725a998ec8373e3e9b58919c.png)

小红书笔记发布模块依赖小红书MCP操作小红书账号。小红书MCP采用开源项目。

```
https://github.com/xpzouying/xiaohongshu-mcp
```

这个工具采用RPA技术，模拟人为点击页面，具体实现如下：

**浏览器自动化技术**

+   使用 **go-rod** 库（基于Chrome DevTools Protocol）

+   启动真实的Chrome浏览器实例

+   通过DOM操作模拟用户行为

+   **不是API调用**，而是通过浏览器访问网页

+   从页面的 window.**INITIAL_STATE** 中提取数据

+   模拟真实用户的操作流程

相比直接API调用，这种方式的优势：

+   **绕过API限制**：不需要官方API授权

+   **功能完整**：可以访问所有网页端功能

+   **操作真实**：完全模拟用户行为

> 注意事项：

1.  小红书的同一个账号不允许在多个网页端登录。可以通过移动端小红书查看当前帐号信息。

1.  RPA操作小红书账号存在一定的封号风险。需要合理控制频率和避免网页多端登录。案例作者仅做知识分享，如果出现封号情况，本案例作者一概不负责。

### 8、笔记发布结果整合模块

![](img/83d92c60069fbaf852c71bc3f6c99d69.png)

发布完小红书笔记也要把结果回填到多维表格，形成完整的闭环。从而给运营人员清晰的结果反馈。

# 小红书自动化工作流实战

## 工作流截图

![](img/a456f24b390a74c502115b506a11da83.png)

## 准备工作

### N8N私有化环境准备

#### Windows环境篇

| windows系统要求 | Windows 11 64 位 |
| --- | --- |
|  | ![](img/9cb3f5a1a49d4fdf4a6da8439b069199.png) |
| **配置wsl环境，以管理员方式运行** wsl --install 并重启系统 | 默认安装 Linux 的Ubuntu发行版 |
| 下载windowns版本的Docker Desktop并安装 | https://www.docker.com/products/docker-desktop/ |
| Docker Desktop主界面 | ![](img/4b92e00fc9fb7108280f15f53b2f938f.png) |
| 在Docker Hub中搜索n8n | ![](img/540728f2bd7dee470e429f92cebd1a35.png) |
| 点击pull | ![](img/6fd33509ef54ce2f6196644cf0eb7fde.png) |
| 创建n8n_data的volume | ![](img/da47950975668ec49462aa3cb153e84c.png) |
| 启动docker | ![](img/a5237606be82a84a9db987e0dd07ebcc.png) |
| 填入参数 | ![](img/83cead9afb5fe1e384bc742d403aea3c.png) |
|  | ![](img/f6747bc3b1a45b26c4d6adae1a50efca.png) |
| 查看详情 | ![](img/f03604a0ccbc3a8cc0c9ba210c477109.png) |
| [跳](http://localhost:5678/)转到n8n网页，后续直接打开这个网址http://localhost:5678⁠ | ![](img/6a72fc1840a8f2041003f7218c43b351.png) |
| n8n网页端 | ![](img/c77214282974c077d7ed76d5f2387534.png) |
| 迁移docker存储到其他盘(可选） | ![](img/5f554362fc52df58fd85da50ae6bc960.png) |

#### Mac环境篇

| 我的主界面 | ![](img/56e56cb1ca666ca4b790ed83960fa4ca.png) |
| --- | --- |
| 配置Volumes，添加Volumes | ![](img/5ef04d2dd3b615a758f8ef60aca3aa53.png) |
| 输入Volume名字 | ![](img/265b876cb58efca8e6f775dd8bd9556f.png) |
| 添加镜像 | ![](img/1c782850263914744bee5ff0da349feb.png) |
| 搜索框输入n8n，然后点击第一个结果 | ![](img/08fff9a48fd0df9394cc8459a73b3fd3.png) |
| 得到镜像详情 | ![](img/19c37d9ea6eae7170368839c4d05a7c9.png) |
| 加载出来之后，需要点击Pull按钮 | ![](img/93231e707b9765fa9df4fe4ae0be2fa2.png) |
| 等待资源拉取完毕 | ![](img/a22a994a8ce37de570a9bd706f7c4109.png) |
| 资源拉取完毕后，进入Images菜单 | ![](img/4f7c78d066f17992406c2dfa94868389.png) |
| 配置容器信息 | ![](img/503c8859c1a75a08364a5b007feec432.png) |
| 容器信息配置一下 | ![](img/4ef41ccfe1a0a7e019a762a03391efeb.png) |
| 运行完毕之后，点击 | ![](img/15a54db0f424c67a143c7ea9dd995154.png) |
| 最终我们的容器配置完毕 | ![](img/c34bbb7101a0a63bb19b7673e566b28e.png) |
| 填写账号和密码进入下一个页面 | 记得注意保存好你的账号密码 |
| 登录后进入新的页面 | ![](img/65fcf947e6f570a41dc5c78a0d7c87f6.png) |

> 添加镜像，注意这里需要**特殊网络**才能加载

> 容器信息一定要配置

### N8N中使用飞书多维表格准备

#### 创建飞书应用并获取应用的AppID和AppSecret

| 首先打开飞书开发者后台(https://open.feishu.cn/app) 创建企业自建应用 | ![](img/d3310b9bff4c78c997fbb508c3a4429a.png) |
| --- | --- |
| 填写应用名，记住这个应用名，后需要用到的 | ![](img/67e00e6b991f23ff4908e7d4e2b1c7d1.png) |
| 获取AppId和App Secret | ![](img/e679549a4d24d0de1b434bcf6eb8c8d8.png) |
| 创建版本 | ![](img/52dcdea1a91f7ba8259ee742cec591c7.png) |
| 输入版本号，点击保存 | ![](img/06338c9237c128a6a2dfa62316969330.png) |
| 确认发布 | ![](img/86178d0800c55a01bd0f6381dfda6924.png) |
| 开通应用权限 | ![](img/e387d33bc32100f9e98d85fcde1d73e7.png) |
| 1.  点击权限管理 | ![](img/64ddb6f4fd222d5e0a5e5d0120ae2e6b.png) |
| 开通用户身份权限 | ![](img/d0ed97258426cc1a6d674c1881c70cd8.png) |
| 开通知识库权限，输入&quot;wiki&quot; | ![](img/167afc3728985ff558293e204657c1cf.png) |
|  | ![](img/3d4b7640e9682345cb59cf9866b1eab7.png) |

#### 如何获取个人账户ID

> 官方文档（飞书开放平台）：https://open.feishu.cn/document/faq/trouble-shooting/how-to-obtain-openid

通过手机号获取个人账户ID：https://open.feishu.cn/document/server-docs/contact-v3/user/batch_get_id?appId=cli_a80cae260f3b900d

![](img/5251f5b356f111ea030423b6b113fa3e.png)

#### N8N 添加社区节点、凭证

##### 飞书社区节点

+   选择设置页面

![](img/c17566cdc353d9833a180699fa9a2171.png)

+   选择社区节点页面

![](img/d8f7708f3c67bd8045c8a378bd0411c6.png)

+   安装社区节点（n8n-nodes-feishu-lite）

![](img/ad67ec28360d3f5600b7f168db7b807c.png)

##### 创建凭证

+   搜索创建飞书凭证

+   填写 App ID、App Secret（对应上一步创建应用提供的应用凭证）

![](img/ccf8004ae9b25bdd12aa5841254100a4.png)

![](img/0e5195568f7b2d701783fd65049de487.png)

![](img/c37b214ffac6da33073d9a81316053e5.png)

#### 写入飞书多维表格

##### 创建一个多维表格

+   创建新的多维表格

![](img/32ac0b3bcaa3acd7ebe91da3a22797ff.png)

+   添加文档应用

![](img/7ee79e3c03fd83adca2b67c0ce49ad71.png)

+   选择创建应用并添加

![](img/4568980e0d4995ca87b6420a44507b1a.png)

##### 添加一个 n8n 节点

![](img/d2480836db92a1008ce746690d4b6d48.png)

[飞书多维表格记录批量写入.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WkUEbhYDdo58AoxsQDPcG4JEnmh)

+   添加飞书节点

![](img/ee5206194f29e93c0a32ed87c12145f9.png)

+   配置节点

![](img/089ae0477bcb26e03275e80b9f42204c.png)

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

##### 记录写入成功

![](img/d60189b2ef1e9c94befe5b3103686fb8.png)

##### 详细参考文档

> 飞书开放平台：https://open.feishu.cn/?lang=zh-CN

> 多维表格文档：https://open.feishu.cn/document/server-docs/docs/bitable-v1/bitable-overview

![](img/9bf81f62906a2bbd6886348c8ee58085.png)

### 部署ngrok服务准备(提供外部应用访问n8n的能力)

#### 使用场景

1.  随时随地访问远程主机上的n8n工作流开发环境

1.  将远程主机的n8n webhook提供给第三方应用(如飞书等)调用

#### ngrok部署过程

| 步骤 | 描述 | 详情 |
| --- | --- | --- |
| 1 | 打开ngrok官网，注册一个免费账号，最好打开梯子，使用google账号登录，登录后界面。 | ``` https://dashboard.ngrok.com/ ``` |
| 2 |  | ![](img/7caeabf01fc5e4e92eafaf038124659a.png) |
| 3 | 拷贝ngrok的Authtoken, | ![](img/5967eec9dff466e7cff9b89757fca48d.png) |
| 4 | 下载ngrok | ![](img/c458f70fb66148725ff1726b2fce1b91.png) |
| 5 | 解压ngrok，在搜索栏输入cmd | ![](img/217b7c84354c89e7e9150390befd5cfc.png) |
| 6 | 注册token到本地 | ``` ngrok.exe config add-authtoken xxx ``` |
|  |  | ![](img/c4d5d96c3d4b9fffc1b82f6e72f6199f.png) |
|  |  |  |
|  |  |  |
|  |  |  |

启动ngrok隧道

在相同的目录下执行

```
ngrok.exe http 5678
```

> ngrok 会分配一个公网地址（如 https://xxxx.ngrok-free.app），外部用户可通过该地址访问你的本地服务。

![](img/843a745b154585958c85c1868827e0c7.png)

常见问题：

403 Forbidden:

![](img/3c54d33a05ea9311cf5ad47e8140627e.png)

#### 可能会遇到的问题

webhook的认证信息错误

![](img/09fc6f0b25aa15e9deadb4639f35a512.png)

### 本文多维表格创建与设置

本案例通过多维表格触发整体的工作流程，所以我们需要创建一张多维表格并设置自动化流程。

> 使用模板快速创建多维表格：[小红书图文工厂模板](https://fcnyd8nggrgd.feishu.cn/wiki/T34bwOEmzi5SxjkbAJScOjKknLf?fromScene=spaceOverview&table=tblXn1mjMxGQF73J&view=vewKljSG6K)

工作流需要对多维表格进行读取和编辑，所以需要为应用添加相应的权限。

![](img/100fec4bf7e2459d722e95037e54418a.png)

![](img/cffa5afe5dedd1f667b94772f0acc897.png)

#### 创建自动化流程

为了实现多维表格自动触发工作流，还需要创建自动化流程。

| 创建自定义流程 | ![](img/fea5c398e0e66b6d943e53e83a6a7876.png) |
| --- | --- |
| 新增或修改记录可以触发流程 | ![](img/935de7a2dffae4e1db9fd8a36335e7de.png) |
| 只有状态为&quot;待生成&quot;或&quot;待发布&quot;才会触发自动化流程。 | ![](img/2767ac546c19c44c5392e9d9747c7a9d.png) |
|  | ![](img/e785398f6498313879bfffcf784b0350.png) |
|  | ![](img/ac429fbbe4eb8aaf22c6a90ec67e3f7f.png) |

### DeepSeek API配置

| 步骤 | 描述 | 详情 |
| --- | --- | --- |
| 1 | 登录deepseek开发者平台 | ![](img/f7c68c1a0bfe6bb641f026a916fe15ae.png) |
| 2 | 充值10元，可以用很久 | ![](img/e7c0543d77aa367bb53fa277751398a3.png) |
| 3 | 创建API Key | ![](img/bd1df172c0fa6a0a3638a0c042ce7ee2.png) |
| 4 | 在n8n中创建credential | ![](img/7f85acb72bf1a1a44183bb5f4d586d88.png) |
| 5 | 填入API key, 测试通过 | ![](img/afea94f19783864283f8ccbcc90d851f.png) |

### KIE API 配置

| 步骤编号 | 说明 | 详情 |
| --- | --- | --- |
| 1 | KIE介绍 | 一站式访问最佳的视频、图像和音乐模型并提供 API 服务，成本低于 Fal.ai，运行速度快，且极具开发者友好性。 |
|  |  | ![](img/f18446c7fbb36d93146264d852eec221.png) |
| 2 | ### 访问官网并注册账号 | ![](img/e75d9ca5bf1e50639ea6fe1f73a2d16c.png) |
| 3 | 登录到控制台，新用户默认会有免费的体验积分额度。 | ![](img/aa94156346149032f7fdfc82317e4f71.png) |
| 4 | 积分充值支持多种方式，可以按需使用。 | ![](img/6a061d5c07d6bba98ac4cc46bb246079.png) |
| 5 | 创建 API 密钥 | ![](img/255c6320e8759995f6faa86ab0a40a71.png) |
| 6 | API的认证方式，对应N8N配置KIE的认证方式 | ![](img/42ead13ade62c7792c9aba51f1d0609f.png) |
| 7 | n8n中配置KIE的crendial | ![](img/77ee88ed33af7876800d0c544ada6b43.png) |
| 8 |  | ![](img/cc19ebe0d67ec824032f94953a6bc055.png) |
| 9 |  | ![](img/93e70d1cc330d303db4d8c4a1a304c81.png) |
| 10 | ### Nano Banana 参考文档 | 生成图像：https://kie.ai/nano-banana?model=google%2Fnano-banana |
|  |  | ![](img/c405d5177681cf536510be03012bb1cd.png) |
| 11 | ### 详细参考文档 |  |

> https://docs.kie.ai/

### xiaohongshu-mcp部署

| 步骤 | 描述 | 详情 |
| --- | --- | --- |
| 1 | golang开发环境安装 |  |
|  | 打开https://go.dev/doc/install， | ![](img/1b93ee9c00351b2d8ec0aaa3e8a1f898.png) |
| 2 | 下载go软件包 | ![](img/cc4379af59434d426c9f290d28032675.png) |
| 3 | 安装go软件包 | ![](img/b936e89caf785c3308d65f5c2593e717.png) |
| 4 | 在powershell上执行 go version, | ![](img/bd485475c20596225ca0a06306493e4b.png) |
| 5 | 安装nodejs, 打开https://nodejs.org/zh-cn进行下载安装。 | ![](img/5c9f52f46f0fe4f05af42bfc61ba7d25.png) |
|  |  | ![](img/b56c322f938c609e4ecf87bd5047bc5f.png) |
| 6 | 安装Git-bash，git是管理源码的工具 |  |
|  | 打开https://git-scm.com/install/windows | ![](img/82fb40bda68436d2b83309d6d20f49fb.png) |
| 7 | 注册github账号，通过google账号进行注册 | ![](img/8f5d62c77ededeb3bb89ee198205ef3b.png) |
| 8 | 在powershell上生成ssh key，这个用来拉取代码。 |  |
|  |  | ![](img/c1a448acca6131168d91b145ec70e736.png) |
| 9 | 将前面生成ssh key拷贝到github的ssh key中 | ![](img/e58893e6216c8c48bf2351f4d58456ca.png) |
| 10 | 打开https://github.com/Tomaxwell/xiaohongshu-mcp | ![](img/6599939d63d14119f752bf4539a2d6ab.png) |
|  | Git clone到本地 | ![](img/4f575ae44b2d3efdc9a1df9422a67ebf.png) |
| 11 | 切换分支到dev | git checkout origin/dev |
| 12 | 如果你使用了全局代理，本地clone代码之前一定要设置http/https代理 | git config --global http.proxy http://127.0.0.1:7890 |
|  |  | ![](img/ae6a80945ab0236286c7414b387eee58.png) |
| 13 | 启动登录小红书账号 | go run cmd/login/main.go |
| 14 | 扫码登录小红书 | ![](img/32fdcc2b99eda35511a9ea85a9ca8c02.png) |
| 15 | 启动MCP服务 | go run . -headless=false |
|  |  | ![](img/12fee15c2b8b7646197ebc281edf3c43.png) |
| 16 | 验证一下MCP服务 | ![](img/88a8049d994dfe5149565127700619a8.png) |
|  |  | npx @modelcontextprotocol/inspector --force |
| 17 | MCP检查器启动后，浏览器自动弹出监视器网站。 | ![](img/7d85027cc73fc4c1148aea8029a1d74d.png) |
| 18 |  | ![](img/ff0e63dbbc086799546fab18b298a2f0.png) |
| 19 |  | ![](img/bcdd5c7d40d9a401f1334e4bfb9abbde.png) |
| 20 |  | ![](img/9b6343209d48f6be6120838f34a77d5a.png) |

## 工作流搭建实战

### 触发与数据准备模块

| 步骤 | 描述 | 详情 |
| --- | --- | --- |
| 1 |  | ![](img/dc00381fbc523efd6489687fda8272f2.png) |
| 2 |  | ![](img/d2961155c1df01b72e5240a321b3b384.png) |
| 3 |  | ![](img/a3a0ccede46706dd54b7fa32326e1d08.png) |
| 4 |  | ![](img/6ad55316e44d8673553e05b84ed109c4.png) |
| 5 |  | ![](img/fa0eb96a629239f252d29d0996ab5611.png) |
| 6 | 多维表格的链接填入 | ![](img/aea398c10e86f203de9ea442146a973b.png) |
| 7 | 添加飞书多维表格-解析多维表格地址节点，重命名：表格解析器 |  |
| 8 | 添加飞书多维表格-查询记录节点，重命名：记录读取器，分页大小20 | ![](img/199a44f66307aa1175bcd1bbcfe74eb7.png) |
| 9 | 添加split out节点，重命名：记录分发器 |  |

![](img/e446a3c2cb168d94e2629027f304ed59.png)

![](img/581628cf7b7c23e3fffedf699a495e79.png)

![](img/8aec3807b97f70df9c5702887511f475.png)

![](img/28ebfca5961f6abb774b3d7d323a59b5.png)

### 文案生成模块

**功能定义：**利用AI能力生成小红书文案并进行智能分段，为后续封面生成做准备

| 添加Filter节点，重命名：记录过滤器 |  |
| --- | --- |
| 添加飞书节点-多维表格 更新记录，重命名：状态锁定器 | ![](img/0d290bc832a7a636b2c4a190a055ada3.png) |
| 添加AI Agent节点，重命名：AI：小红书文案专家，复制Prompt | ![](img/756263502c432e5be37bc28edebfbb3c.png) |
| 添加AI Agent节点，重命名：AI：小红书内容策划师，复制Prompt，添加大模型与Output Parser节点 | ![](img/70f311d3f13fc8628cb2f44d5631ca36.png) |

![](img/4ece6b7c522fd1e6948e5340da6f69ea.png)

![](img/8bed0ff5ed2fe93f6d05a25ad5146195.png)

### 视觉设计模块

**功能定义: **为每个内容页面生成视觉化的封面设计方案

| 添加Split Out节点 | ![](img/03d5764cfc981047733ba153ec8f6b76.png) |
| --- | --- |
| 添加Loop Over Items节点 | ![](img/4b6b702cca684cf23d825a6fef5b7460.png) |
| 添加Basic LLM Chain节点 | ![](img/2b67aa84d4cdd706092a370be354de01.png) |

### 图像生成模块

**功能定义**: 调用谷歌的Nano Banana图像生成模型生成小红书封面图

| 添加Code节点，重命名：生图请求参数格式化 | ![](img/1cf4dc2c203a8043f26d3370dff7b59e.png) |
| --- | --- |
| 添加HTTP Request节点，重命名：生图请求 | ![](img/4246c4e0fcf75799d61f99f2aa460ea5.png) |
| 添加Wait节点，重命名：生图等待，设置等待间隔 | ![](img/7e7ac9099ae20e9bc142582ccd891c67.png) |
| 添加HTTP Request节点，重命名：生图状态查询 | ![](img/1835845df77b9ed8c8db211adf9f0f82.png) |
| 添加If节点，重命名：请求状态判断 | ![](img/e55b029d9c6701268fa48e052d0da4b9.png) |
| 添加If节点，重命名：生图状态判断 | ![](img/657edf7363a144d906d3b1ed39be3d7b.png) |
| 添加If节点，重命名：结果判断 | ![](img/06b8ac6b218c4212507762d9dd34abf1.png) |
|  |  |

### 数据存储模块

**功能定义：**将生成的图片上传到飞书，并更新表格记录

| 添加HTTP Request节点 | ![](img/054729284b44c4498fac125b36c1c07b.png) |
| --- | --- |
| 添加飞书-云空间 上传素材节点，重命名：上传封面图至飞书 | ![](img/7c4118241d8098b09b4ce76877d067de.png) |
| 添加Wait节点，设置等待间隔 | ![](img/c867618022248e3e2a450a75e1f328b6.png) |

### 笔记生成结果整合模块

**功能定义：**汇总所有生成的内容和图片，更新飞书表格记录状态

| 添加Code节点，重命名：数据聚合器 | ![](img/1887072d82a21015521c11530c88ecc6.png) |
| --- | --- |
|  | [点击跳转-&gt;可复制文档](https://fcnyd8nggrgd.feishu.cn/docx/Qrp2dKtbDo9IPcxmoN5cIMk6nmI#share-GfFqdQg6qoWzfKx1HZacBGlAnpd) |
| 添加飞书-多维表格 批量更新记录节点，重命名：回写结果并标记完成 | ![](img/1f6d023c0e82f259b7cdcac6807dee53.png) |
|  | ![](img/38c90301f3387dd9c81aeeeeb65cd3a2.png) |

### 笔记自动发布模块

| 在表格解析器后增加记录读取器节点 | ![](img/88e47c63b7d2be7e8ae349e5e3f19eaf.png) |
| --- | --- |
|  | ![](img/c35a8b90ab5ad9dc96cda7e362607403.png) |
|  | ![](img/d0b5649e16e2f6fa95ff9874d29daaf5.png) |
| 添加Split Out节点，提取&quot;小红书封面&quot;信息 | ![](img/a5e39ff6a531eab08fd7471b603bfe45.png) |
| 添加Loop Over Items节点 | ![](img/54284afcdfeff0fbd0b6a8cd296c2ee7.png) |
|  | ![](img/51d8783d2df26a554e68797d80b32729.png) |
| 添加http request节点，获取飞书的token | ![](img/248e990372d7db8d24685c7b9b0a5ef5.png) |
| URL:https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal | ![](img/6de05aff619dfa47a33c9cf349c6aaad.png) |
| 获取飞书图片的临时下载url |  |
| 先从飞书图片的临时url连接获取图片下载链接 | ![](img/2aa9b1e0a27c845a9acae251694b219c.png) |
| URL为Loop Over Item1中的tmp_url | ![](img/d9788fcf2757f870adb0afc60687ff4f.png) |
| 添加Aggregate聚合节点 | ![](img/ddf1063808be89e4e4f9b559ff54ea2f.png) |
|  | ![](img/6c69e77fe133454e497dd5b3d9c22483.png) |
| 添加Edit Fields集合节点 | ![](img/bd05968c9767f8e1ec5bd57eba6d6eef.png) |
|  | ![](img/7ea9d7725fa9e62cb5551b56181bc98a.png) |
|  | ![](img/b18f33519fb1d0ad40f29c033cfb9a4f.png) |
| 添加AI agent | ![](img/02e78adb0ee45ef6635682f729a08fee.png) |
| 编辑节点 | ![](img/0641845341638949391d4cfde2b8ae90.png) |
| 添加MCP Client | ![](img/272464d88a495d26e2e79030c3030d20.png) |

### 笔记发布结果整合模块

| 步骤 | 描述 | 详情 |
| --- | --- | --- |
| 1 | 数据聚合器，使用代码节点 | ![](img/cedc844280505d7d18e84bda8ff1abe2.png) |
| 2 |  | ![](img/4c6fd6869dea7f50d70cd8bae5f5222d.png) |
| 3 | 将发布结果回填到多维表格 | ``` // 获取图像生成结果和分页数据 const allChunks = $input.all(); const recordsToUpdate  = $(&amp;#x27;记录过滤器1&amp;#x27;).all();  console.log(&amp;quot;需要更新的记录数量:&amp;quot;, recordsToUpdate.length);  // 组装成批量更新格式 - 只更新状态字段 const records = recordsToUpdate.map(record =&amp;gt; {   return {     &amp;quot;record_id&amp;quot;: record.json.record_id || record.record_id,     &amp;quot;fields&amp;quot;: {       &amp;quot;状态&amp;quot;: &amp;quot;已发布&amp;quot;     }   }; });  const finalResult = {   &amp;quot;records&amp;quot;: records };  console.log(&amp;quot;批量更新状态结果:&amp;quot;, finalResult);  return {   json: {     finalJsonPayload: JSON.stringify(finalResult)   } };  ``` |
|  |  | [点击跳转=&gt;可复制文档](https://fcnyd8nggrgd.feishu.cn/docx/Qrp2dKtbDo9IPcxmoN5cIMk6nmI#share-FCd1dcxIWochy7xvVrRc7vd4nBd) |
| 4 | 添加飞书节点 | ![](img/c9b05f3e6e90cdb04b006931b1799e58.png) |
| 5 |  | ![](img/b07c52e291cfef3f14328cfb297d6505.png) |
| 6 | 批量更新多维表格的记录 | ![](img/95977623e905f475db610c429f608881.png) |
| 7 |  | ![](img/7ad04c6d5e46f3615e2b25ffe8cb4e66.png) |

# 常见问题纠错

## 飞书节点报错

| 问题描述 | 报错信息 | 解决方法 |
| --- | --- | --- |
| 知识库应用权限不足 | ![](img/f4a44cf9392ff3b376e7d12cd1ad64fe.png) | ![](img/51a142958fcc6067ed4983562c48908c.png) |
| 91403错误 | ![](img/d1f85bb3814a9613b8473d11abc1bc3a.png) | https://open.feishu.cn/search?from=header&amp;page=1&amp;pageSize=10&amp;q=91403&amp;topicFilter= |

## 6.2 xiaohongshu-mcp报错

| 问题描述 | 报错信息 | 解决方法 |
| --- | --- | --- |
| Tool handler panicked | ![](img/a726c171bddb336124487e510d1df8ca.png) | 方法一：重启xiaohongshu-mcp |
| 无法切换小红书账号 | 无 | 使用福哥提供的开源仓库，切换到dev分支 |