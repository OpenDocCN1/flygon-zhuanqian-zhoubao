# N8N扫盲，老司机手把手带你入门N8N

> 来源：[https://svox0dxsvym.feishu.cn/docx/MvlLdC2x4ogaFHx1EFXcbt5vn4b](https://svox0dxsvym.feishu.cn/docx/MvlLdC2x4ogaFHx1EFXcbt5vn4b)

# 放心食用

本小册是头部社群万人学习N8N的入门教程，请放心食用。

![](img/8e7e9e251f72e155ba6a4853e3de1d5d.png)

# 前言

你好，我是龙哥，N8N教练，RPA教练和AI智能体教练,专注于使用N8N,RPA，AI智能体，AI编程等AI技术提效。

最近很多大佬都在讨论n8n，n8n有多牛逼，天天被玩出海的同学洗脑，好奇的我也来尝试一下。

不得不说n8n有点难度，搞n8n环境我就折腾了1个多小时，更不用说新手或者非程序员背景的同学，难度极大，身边好多同学都直接放弃了，但我必须搞定呀，我只是坚信自己能搞定，一直死磕。

![](img/8be12421bd2ba9d7777e2af391ca9141.png)

> 程序员出身的我深知，新人学习写代码，最重要的一步就是配置好开发环境，如果你能配置好开发环境，成功运行第一句代码 Hello world，那么恭喜你，后面的事儿反而不难了。

>

> 我这篇教程也是手把手教你配置好n8n开发环境，先把第一步跑通之后，后面就是一马平川。

搞好后的开发环境如下

![](img/857ba15ae0253676f16b9ce18c0ef8a4.png)

我踩了很多坑，写这篇文章就是帮大家避坑，文末一定要给我点个赞呀。

这篇文章是手把手带大家入门N8N，新手学习n8n，要踩不少坑，我自己也花了3个小时来踩坑，终于有点小成果给大家分享，成果展示：

![](img/78ff491318e9851b514f54f9a3b1852a.png)

![](img/4715e4ac844bd552b8df81469c6ecf82.png)

其中搭建环境就花了我1个多小时时间，我还是在网上找了一些资料，但很多资料没有注明坑点，所以也踩了不少坑，写这个保姆级教程希望大家不要踩坑了。

> 说几个坑点：

+   首先开发环境，你的电脑是否兼容n8n开发环境，坑掉一批同学

+   下载镜像文件需要特殊网络，又要坑掉一批同学

+   镜像参数必须配置，稍不注意，又要坑掉一批同学

+   另外基本都是英文，估计又要坑掉一批同学

**好不**容易把N8N第一个环境搭好了，坑蛮多的，估计很多新人搭环境就要直接放弃了，网上找了很多教程，但细节和坑点没有注明，我也踩了不少坑，网上教程也没那么细，那我自己来写吧，大家按着我的步骤做就行了，坑都填好了。

上车，go，go，go...

> 本文注重实操，直接带大家入门，拿结果，看完文末麻烦我点赞,满足我这该死的虚荣心。

# 用Docker搭建n8n本地开发环境(Mac版)

这里只介绍Docker一种方式，对于新手来说，先入门做点成绩出来最重要，其他的方式后续再介绍

下载Docker DeskTop https://www.docker.com/products/docker-desktop/

我的电脑版本比较旧 MacOS 12.7的，好不容易找到了安装包，反正安装就好了，我是4.35.0版本。

| 我的主界面 | ![](img/606426e6fea0c3d0b220ceafc6616957.png) |
| --- | --- |
| 配置Volumes，添加Volumes | ![](img/f1fefa3a809e8e0dbb52dd6d31a84603.png) |
| 输入Volume名字 | ![](img/b8a2d090d3754b9257c1ac93c4bb373f.png) |
| 添加镜像 | ![](img/8ec1b03b32295a142b0eb3d73a9311aa.png) |
| 搜索框输入n8n，然后点击第一个结果 | ![](img/23310e73be992e51e9b8cdae51b020bd.png) |
| 得到镜像详情 | ![](img/fcb8c225ebe45d92cd190791a4312b53.png) |
| 加载出来之后，需要点击Pull按钮 | ![](img/07a0fd9f5a651acbc1b2ead0c3c3288a.png) |
| 等待资源拉取完毕 | ![](img/eeb0deca57884ea7ed86994655fa131f.png) |
| 资源拉取完毕后，进入Images菜单 | ![](img/8d742490049dcf591ca8de8d6936937b.png) |
| 配置容器信息 | ![](img/eb12c419a912ec3d49f6a609656750c0.png) |
| 容器信息配置一下 | ![](img/1a1c019b66522dbf519b21f47635c464.png) |
| 运行完毕之后，点击 | ![](img/78ab642221d89e6ba883bb8ac35c6832.png) |
| 最终我们的容器配置完毕 | ![](img/0ccfefe34392990213e2e87d9fbad951.png) |
| 填写账号和密码进入下一个页面 | 记得注意保存好你的账号密码 |
| 登录后进入新的页面 | ![](img/16282f63495b77c2e425706bf334c1e3.png) |

> 添加镜像，注意这里需要**特殊网络**才能加载

> 容器信息一定要配置

至此恭喜你，已经把n8n开发环境搭建好了，接下来就可以愉快的开发了。

# N8N部署(Win版)

[10分钟搞定n8n全域部署](https://fcnyd8nggrgd.feishu.cn/docx/HNFedtdVqo3FQnx3TKCcyzdinIg)

# 激活N8N计划

![](img/c5da0b8e0a77d5e8ec63af7f36d2cbdc.png)

![](img/968822c83f56e9924c17b5b8f96d776e.png)

![](img/84743bb63c780db72ad28b4c26d5959b.png)

# 搭建一个n8n定时采集数据到飞书多维表格的案例(对比Coze工作流学习)

把n8n当Coze工作流来开发就好了，n8n自由度更高，但开发逻辑差别不大，掌握了底层逻辑一切都好说

### 整体流程图，对比Coze学习

| +   节点1是一个**定时器**，可以定时执行任务 | ![](img/b09375f225e8411976041e93a5d96c7c.png) |
| --- | --- |

### 创建工作流：

| 1.  点击+号，弹出工作流菜单在点击创建工作流 | ![](img/80756e4efdcec71ff76e7871fae3cb6a.png) |
| --- | --- |

### 添加定时器节点

|  | ![](img/85e220d82c6259663bbf50ab55e1cd17.png) |
| --- | --- |
|  |  |

![](img/0c8b2b861ebcc69533cd67b6ae61f2fc.png)

![](img/6b8bab1eaf7a7952663ce59b840cfc18.png)

### 添加HTTP请求节点

|  | ![](img/4d65d4425f31f0f7f73565efc6ac3e08.png) |
| --- | --- |
|  | ![](img/2bb6697a57f466c45e753d281bd44925.png) |

### 添加大模型节点

|  | ![](img/a079988f8ddd95bb84a1724e1e4caf53.png) |
| --- | --- |
|  | ![](img/2f07ea83b3d2493477e277b1c089e92f.png) |
|  |  |
| 在下面添加选择大模型，和Coze里面一样 |  |
| 创建一个DeepSeek账户，然后输入APIkey |  |
| 选择对话模式就行了，不用深度思考 | ![](img/5593857ea7b81337152665f55d775edf.png) |
| 上面大模型配置好之后，回答AI Agent页面， | ![](img/fe00f2d13f3adbfd94a37470f931fd55.png) |
|  | ![](img/3b1c675efe6b489a446a55548f165094.png) |

![](img/744a8a36dedbb76d0c497a04e8565887.png)

![](img/f44343cb9ac96cceefb289812eb00b2b.png)

![](img/7db9852432a325a10017b51b37701b3a.png)

![](img/1621c3d0c623fa987ee0009c9e0e3e0f.png)

> 进入DeepSeek API开放平台，然后获取你的APIKey，注意记得充值哦，没充值用不了

![](img/ca2926b42402bf2f9bc00dd86432429c.png)

![](img/a27a48d13ff9f05d5d8d9c0d573dec0d.png)

### 添加代码节点

在+号后面继续添加节点，这里是代码节点

| 第一步：点击➕号 | ![](img/d46ea71cb32162d1f5edb0c19eb378d3.png) |
| --- | --- |
| 编程语言选择Python | ![](img/2d8f7b0605a64c5fb7f539c7a919ee09.png) |

### 添加飞书节点

> [老司机手把手带你入门N8N](https://svox0dxsvym.feishu.cn/wiki/JhLYwtsj2iCYQskHf15c6tuYnmh?renamingWikiNode=false#share-RIS9dJRHEokRSyxgnNMcNbBxnSK)增飞书节点之前，请先在本地安装飞书节点：

| 把上面的飞书节点安装好之后 | ![](img/7e4db710743d58884833e020322d4ba2.png) |
| --- | --- |
| 点击新增记录 | ![](img/c3acf2dc689b150e31246c3392eb0bc8.png) |
| +   [N8N扫盲，老司机手把手带你入门N8N](https://svox0dxsvym.feishu.cn/wiki/JhLYwtsj2iCYQskHf15c6tuYnmh?renamingWikiNode=false#share-K0yFdUCLuoPqMxxGjfGcRMmQnpg)熟悉多维表格的同学，先看看教程   | ![](img/ac13733af0950b1b01de96b1af9ce59f.png) |
| +   从多维表格浏览器地址中获取多维表格Token和TableId | ![](img/65a642dad6bc494c7270d4d8ba721f7c.png) |
| 获取飞书AppId和AppSecret教程， | ![](img/9b8f18d170e24d4f9739664218db272e.png) |
| 代码块： | ![](img/14f34a99d579928e7abe6dac67731206.png) |

### 测试工作流

至此整个工作流搭建完毕，现在来测试，点击红色按钮，运行成功

| 点击红色按钮，运行 | ![](img/3d4d6c726edbcaa65114f23cb5e3200f.png) |
| --- | --- |
| 数据完美插入 | ![](img/8883f5f584a091b34438f3a8b3671372.png) |

至此整个n8n流程搭建完毕，如果你走到这里，恭喜你，已经上手了，给自己撒花🎉

# 补充：飞书多维表格接入

### 创建应用获取AppID和AppSecret

| 首先打开飞书开发者后台(https://open.feishu.cn/app) 创建企业自建应用 | ![](img/6c01bbfd1937fa22947d1c5e94603404.png) |
| --- | --- |
| 填写应用名，记住这个应用名，后需要用到的 | ![](img/89f6129214fa76b268ec929aa263f3c2.png) |
| 1.  点击权限管理 | ![](img/5fce9d798a5dad1ebb92539b464e6252.png) |
| 1.  创建版本 | ![](img/c308e6981e12df285621a94b7ce3f14a.png) |
| 获取AppId和App Secret | ![](img/5d30ac30c9a93f0a2fe8e4a566575170.png) |

### 关联多维表格

|  |  |
| --- | --- |
| +   从多维表格浏览器地址中获取多维表格Token和TableId | ![](img/898afb4f3d46d73c0e013350dac8169a.png) |

### 添加凭证

| 把APPID和APP Secret添加到凭证中 | ![](img/6c57a608d5ec78c55cb43ee29223e84e.png) |
| --- | --- |

# 补充：准备API数据接口

注册数据平台：https://www.tianapi.com/

| 从首页获取数据接口，然后点击获取接口 | ![](img/606d945e6d8b3b8e9e42417b7b829267.png) |
| --- | --- |
| 申请接口后，点击确定，进入接口调试页面 | ![](img/68d31a46644ec6f70d62e533714f0dc9.png) |
| 准备完毕，你的接口不一定要与我一样 |  |

# 补充：N8N安装飞书节点

接入飞书前需要去社区安装飞书节点，因为n8n本身没有飞书节点，需要用插件的方式去安装，接下来是安装步骤

| 打开n8n主页，然后点下左下方的Settings | ![](img/9bbada029e60612b5d4737709cd82393.png) |
| --- | --- |
| 1.  点击Community Nodes | ![](img/cbdeb3ea0a71f7fba690db15442a1698.png) |
| 点击Browser | ![](img/e6a6d1b4f9334b749ffbb62e477b6d60.png) |
| 搜索框输入feishu | ![](img/9bdd4595203962af3a2cd49efb9da354.png) |
| 填写节点：粘贴刚才复制的节点   n8n-nodes-feishu-lite | ![](img/165f9afc7df04ac9c0c6ae58fabb8a6e.png) |
| 至此n8n就有了飞书节点 |  |

速度实操搞起来，速度点赞哦！

# 补充：N8N汉化教程

[n8n傻瓜式汉化教程](https://u0irowvdqye.feishu.cn/wiki/H46Qwjd49i3azYkqSW1cmYlrnoc)

# 补充：N8N的13个使用技巧

[从0到1玩转 n8n：1分钟学会13个n8n 技巧，让你快速入门（技巧篇01）](https://gcnya5tx6vij.feishu.cn/docx/DYYZd3OzWoderpxX9IRcumC6n3e)

# 补充：绕开N8N环境部署，直接上手N8N

N8N本地部署很麻烦，一下把很多同学都卡住了，现在官方推出了云端N8N版，可以不需要部署N8N就能直接使用

### 注册N8N

浏览器直接输入网址：https://app.n8n.cloud/login  注册即可

![](img/58a7c68e4d100582d70d93911be18a34.png)

### 注册成功

![](img/2ba47f56941928cc808ef3fda49025d1.png)

### 使用N8N

和本地没啥差别

![](img/b6f2348f046981ff1063543aeac58ce8.png)

### 白嫖14天

14天免费使用期，白嫖14天后换号注册继续白嫖，

当然到期后也可以展现自己的钞能力，24欧元/月，大概200元/月，对大家来说没啥压力吧

![](img/75901f61d10746589636d537efab8ecb.png)

### 建议

到期后换账号继续注册白嫖就行了，但长期来看，还是自己本地部署更香

![](img/eac01d6eca824339131d1a985072a671.png)

# 补充：常见问题整理

## 如何避免每次启动N8N都需要重新配置docker

|  |
| --- |

> 启动DockerDeskTop > Containers > 关掉only show running containers > 运行

## N8N网页打不开

|  |
| --- |

> 注意检查一下下面信息是否有配置

## 首次使用N8N正常，再次使用N8N无法访问的问题

![](img/015a3dafe3d4a6b2c751aebe59c3e15b.png)

![](img/4460692aa79f9bf1cb9c1a68ab9b0c69.png)

# 补充：常见问题整理

## 如何避免每次启动N8N都需要重新配置docker

|  |
| --- |

> 启动DockerDeskTop > Containers > 关掉only show running containers > 运行

## N8N网页打不开

|  |
| --- |

> 注意检查一下下面信息是否有配置

## 首次使用N8N正常，再次使用N8N无法访问的问题

![](img/f031d7221ee77cc8acbc73f7f7afc140.png)

![](img/936a1c21dd8b9b93a0873d7adb721247.png)

## 下载更多版本（针对Mac）

> 重点说明：很多同学的Mac电脑版本比较久，而Docker Desktop默认的版本比较新，这就导致不兼容问题。

### Docker Desktop所有版本

https://docs.docker.com/desktop/release-notes/

### 首先获取MacOS版本

点击右上角，获取你的MacOS版本，比如我的是12.7.4

![](img/43a0af7610cd75f0e089c79fe152489c.png)

### 向AI提问

我是问DeepSeek

```
您好！针对您的 macOS Monterey 12.7 系统，为您提供适配的 Docker Desktop 下载资源和详细指南。
```

### 旧版本的Docker DeskTop 适用于MacOS 12.7

通过网盘分享的文件：Docker (2).dmg

链接: https://pan.baidu.com/s/1jzCqujmI5dGxMFqVjN-0qw?pwd=3jsj 提取码: 3jsj 复制这段内容后打开百度网盘手机App，操作更方便哦

![](img/86fcaf8874eb025516d1ca0c8f243730.png)

[Docker (2).dmg](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QbphbWnaSoy8SUxYW2Vcsi7ZnOd)

### 核心信息确认

+   **您的系统**: macOS 12.7 (Monterey)

+   **适配版本****: Docker D**esktop 的 4.25.0 及以下 版本是已知在该系统上稳定运行的。最新版（目前为 4.31.0）通常也兼容，但如果您遇到问题，回退到 4.25.0 是一个稳妥的选择。

+   **关键选择**: 请根据您的 Mac 芯片类型选择正确的版本：

+   Apple Silicon (M1, M2, M3 等)

+   **Intel (x86-64)**

### 下载历史特定版本（如果最新版遇到问题）

如果您安装最新版后遇到兼容性问题，可以从 Docker 的 GitHub 发布页下载旧版本。

1.  访问 Docker Desktop for Mac 的发布页面：

[https://github.com/docker/docker-ce/releases?q=is%3Aope](https://github.com/docker/docker-ce/releases?q=is%3Aopen+is%3Aissue+label%3Aarea%2Fdocker-desktop+mac&expanded=true)n+is%3Aissue+label%3Aarea%2Fdocker-desktop+mac&expanded=true

或者直接浏览所有版本：

[https://docs.docker.com/de](https://docs.docker.com/desktop/release-notes/)sktop/release-notes/

1.  **寻找并下载版本 **4.25.0**：

在发布列表中找到 v4.25.0 版本的发布条目（发布于 2023 年底，与 macOS 12 兼容性极佳）。

1.  **下载链接**：

在 Assets 下拉列表中，根据您的芯片选择：

+   **Apple Silicon**: Docker.dmg (通常已标明 arm64)

+   **Intel**: Docker.dmg (通常已标明 x86_64 或 amd64)

1.  **安装**：方法同方案一。

---

### 安装后重要配置（大幅提升体验）

由于网络原因，从 Docker 官方拉取镜像可能非常慢，**强烈建议**配置国内镜像加速器。

1.  点击屏幕顶部菜单栏的 Docker 鲸鱼图标。

1.  选择 Settings... 或 Preferences...。

1.  导航到 Docker Engine 配置页面。

1.  在配置窗口中，添加以下镜像源之一（推荐使用第一个或第二个）：

```
{
  &quot;registry-mirrors&quot;: [
    &quot;https://hub-mirror.c.163.com&quot;,
    &quot;https://mirror.baidubce.com&quot;,
    &quot;https://docker.mirrors.ustc.edu.cn&quot;
  ],
  &quot;insecure-registries&quot;: [],
  &quot;features&quot;: {
    &quot;buildkit&quot;: true
  }
}
```

1.  点击 Apply & Restart 以应用配置并重启 Docker 服务。

---

### 验证安装

打开终端（Terminal），输入以下命令以验证安装是否成功：

```
# 检查 Docker 客户端版本
docker --version

# 检查 Docker 引擎和桌面端全面信息
docker version

# 运行一个测试容器
docker run --rm hello-world
```

如果 hello-world 容器能成功运行并输出欢迎信息，说明一切就绪！

### 注意事项

+   **系统权限**：安装和首次运行时，请务必授予它要求的全部系统权限，否则可能无法正常工作。

+   **Rosetta**：如果您是 Apple Silicon 芯片并需要运行仅支持 x86_64 架构的容器，系统可能会提示您安装 Rosetta 2，同意安装即可。

希望这份详细的指南能帮助您顺利完成安装！

# N8N接入飞书多维表格

![](img/c3c00f5ed77ebba9bb6aa9ec3c2a87ab.png)

[N8N关于多维表格梳理.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FfjDbZ8gjo2zt2xMnuacUF0snif)

1.  打开开发者后台:https://open.feishu.cn/app?lang=zh-CN 创建企业自建应用

1.  权限管理》开通权限》搜索框输入:多维表格，全选权限，确认开通权限

1.  版本管理与发布:版本号1.0.0

1.  飞书的云盘创建多维表格，注意一定是要在云盘创建多维表格绑定刚才飞书开发者后台创建的应用,设置为可管

1.  添加飞书节点，选择新增记录节点

1.  添加飞书凭证，选择应用级别凭证，输入APPID，APPSecret添加多维表格Token，表格ID

1.  插入json体，注意json体内:key要与多维表格列名一致

1.  测试