# N8N 新手避坑全攻略：老司机手把手入门指南

> 来源：[https://svox0dxsvym.feishu.cn/docx/MvlLdC2x4ogaFHx1EFXcbt5vn4b](https://svox0dxsvym.feishu.cn/docx/MvlLdC2x4ogaFHx1EFXcbt5vn4b)

# 本教程可靠，请放心阅读
这份教程来自头部社群，已帮助上万人学习 N8N，新手入门必读，可放心阅读。

![](img/8e7e9e251f72e155ba6a4853e3de1d5d.png)

# 先聊聊背景
你好，我是XXX，专注于 N8N、RPA、AI 智能体和 AI 编程等 AI 技术提效。

最近 n8n 非常火热，做出海的同学天天在讨论，我也出于好奇尝试了一下。

说实话，n8n 上手门槛不低，我配环境就折腾了一个多小时，零基础或非程序员背景的同学难度更大，身边好多人直接放弃了。但我坚信自己能搞定，一直死磕。

![](img/8be12421bd2ba9d7777e2af391ca9141.png)

> 作为程序员出身，我知道新手写代码最关键的一步是配好开发环境，只要跑通第一行 Hello World，后面就顺多了。

>

> 本文也是手把手教你配好 n8n 开发环境，跑通第一步，后面就是一马平川。

搭好后的开发环境如下

![](img/857ba15ae0253676f16b9ce18c0ef8a4.png)

我踩了不少坑，写这篇就是帮大家避坑，文末记得点个赞。

这是一篇保姆级 N8N 入门指南，新手学习 n8n 难免踩坑，我自己花了 3 小时踩坑，终于有点小成果给大家分享，成果展示：

![](img/78ff491318e9851b514f54f9a3b1852a.png)

![](img/4715e4ac844bd552b8df81469c6ecf82.png)

搭建环境就花了我 1 个多小时，网上也找了一些资料，但很多资料没标注坑点，我也踩了不少坑。写这篇保姆级教程，希望大家少踩坑。

> 几个常见坑点：

> - 电脑是否兼容 n8n 开发环境，容易劝退一批人

> - 下载镜像需要特殊网络，又是一道坎

> - 镜像参数必须配对，稍不注意就出错

> - 界面基本全英文，不少人看不懂

好不容易把第一个 n8n 环境搭好了，坑不少，很多新人搭环境时就直接放弃了。网上教程很多，但细节和坑点没标注，我也踩了不少坑，网上教程不够细，那我自己来写，大家按步骤做就行，坑都填好了。

上车，出发！

> 本文注重实操，直接带你入门、拿结果，文末点个赞，满足我一点小虚荣心。

# Mac 端用 Docker 搭建 n8n 本地开发环境
这里只介绍 Docker 一种方式，新手先快速入门、出成果最重要，其他方式后面再说。

去官网下载 Docker Desktop https://www.docker.com/products/docker-desktop/

我的电脑版本较旧，MacOS 12.7，好不容易找到了安装包，安装完成，版本是 4.35.0。

| Docker 桌面端主界面 | ![](img/606426e6fea0c3d0b220ceafc6616957.png) |

| --- | --- |

| 设置持久化卷，点击添加卷 | ![](img/f1fefa3a809e8e0dbb52dd6d31a84603.png) |

| 输入卷名称 | ![](img/b8a2d090d3754b9257c1ac93c4bb373f.png) |

| 添加镜像 | ![](img/8ec1b03b32295a142b0eb3d73a9311aa.png) |

| 搜索框输入 n8n，点击第一个结果 | ![](img/23310e73be992e51e9b8cdae51b020bd.png) |

| 查看镜像详情 | ![](img/fcb8c225ebe45d92cd190791a4312b53.png) |

| 加载后，点击 Pull 按钮 | ![](img/07a0fd9f5a651acbc1b2ead0c3c3288a.png) |

| 等待资源拉取完成 | ![](img/eeb0deca57884ea7ed86994655fa131f.png) |

| 拉取完成后，进入 Images 菜单 | ![](img/8d742490049dcf591ca8de8d6936937b.png) |

| 配置容器信息 | ![](img/eb12c419a912ec3d49f6a609656750c0.png) |

| 完成容器配置 | ![](img/1a1c019b66522dbf519b21f47635c464.png) |

| 运行完毕后，点击 | ![](img/78ab642221d89e6ba883bb8ac35c6832.png) |

| 容器配置完成 | ![](img/0ccfefe34392990213e2e87d9fbad951.png) |

| 填写账号密码进入下一步 | 记得妥善保存账号密码 |

| 登录后进入新页面 | ![](img/16282f63495b77c2e425706bf334c1e3.png) |

> 拉取镜像时需要特殊网络才能加载

> 容器信息务必配置

至此，n8n 开发环境已搭建完成，可以开始开发。

# Windows 端 n8n 部署
[Windows 端 n8n 全域部署，10 分钟搞定](https://fcnyd8nggrgd.feishu.cn/docx/HNFedtdVqo3FQnx3TKCcyzdinIg)

# N8N 激活方案

![](img/c5da0b8e0a77d5e8ec63af7f36d2cbdc.png)

![](img/968822c83f56e9924c17b5b8f96d776e.png)

![](img/84743bb63c780db72ad28b4c26d5959b.png)

# 实战：用 n8n 定时采集数据并写入飞书多维表格（对比 Coze 工作流）

把 n8n 当成 Coze 工作流来开发，n8n 自由度更高，开发逻辑差别不大，掌握底层逻辑一切都好说。

### 整体流程图，对比 Coze 学习

| 流程第一个节点是定时器，支持定时执行任务 | ![](img/b09375f225e8411976041e93a5d96c7c.png) |

| --- | --- |

### 创建工作流

| 点击 + 号，弹出工作流菜单，再点击创建工作流 | ![](img/80756e4efdcec71ff76e7871fae3cb6a.png) |

| --- | --- |

### 添加定时器节点

| | ![](img/85e220d82c6259663bbf50ab55e1cd17.png) |

| --- | --- |

| | |

![](img/0c8b2b861ebcc69533cd67b6ae61f2fc.png)

![](img/6b8bab1eaf7a7952663ce59b840cfc18.png)

### 添加 HTTP 请求节点

| | ![](img/4d65d4425f31f0f7f73565efc6ac3e08.png) |

| --- | --- |

| | ![](img/2bb6697a57f466c45e753d281bd44925.png) |

### 添加大模型节点

| | ![](img/a079988f8ddd95bb84a1724e1e4caf53.png) |

| --- | --- |

| | ![](img/2f07ea83b3d2493477e277b1c089e92f.png) |

| | |

| 选择大模型，与 Coze 类似 |

| 注册 DeepSeek 账户，输入 APIKey |

| 选对话模式，无需深度思考 | ![](img/5593857ea7b81337152665f55d775edf.png) |

| 大模型配置好后，进入 AI Agent 页面 | ![](img/fe00f2d13f3adbfd94a37470f931fd55.png) |

| | ![](img/3b1c675efe6b489a446a55548f165094.png) |

![](img/744a8a36dedbb76d0c497a04e8565887.png)

![](img/f44343cb9ac96cceefb289812eb00b2b.png)

![](img/7db9852432a325a10017b51b37701b3a.png)

![](img/1621c3d0c623fa987ee0009c9e0e3e0f.png)

> 前往 DeepSeek API 开放平台获取 APIKey，记得充值，否则无法使用。

![](img/ca2926b42402bf2f9bc00dd86432429c.png)

![](img/a27a48d13ff9f05d5d8d9c0d573dec0d.png)

### 添加代码节点

在 + 号后继续添加节点，这里是代码节点

| 点击 + 号 | ![](img/d46ea71cb32162d1f5edb0c19eb378d3.png) |

| --- | --- |

| 编程语言选择 Python | ![](img/2d8f7b0605a64c5fb7f539c7a919ee09.png) |

### 添加飞书节点

> 在添加飞书节点前，请先在本地安装飞书节点：

| 飞书节点安装好之后 | ![](img/7e4db710743d58884833e020322d4ba2.png) |

| --- | --- |

| 点击新增记录 | ![](img/c3acf2dc689b150e31246c3392eb0bc8.png) |

| 熟悉多维表格的同学，先看教程 | ![](img/ac13733af0950b1b01de96b1af9ce59f.png) |

| 从多维表格浏览器地址获取 Token 和 TableId | ![](img/65a642dad6bc494c7270d4d8ba721f7c.png) |

| 获取飞书 AppId 和 AppSecret 教程 | ![](img/9b8f18d170e24d4f9739664218db272e.png) |

| 代码块： | ![](img/14f34a99d579928e7abe6dac67731206.png) |

### 测试工作流

工作流搭建完毕，现在测试，点击红色按钮，运行成功

| 点击红色按钮运行 | ![](img/3d4d6c726edbcaa65114f23cb5e3200f.png) |

| --- | --- |

| 数据完美写入 | ![](img/8883f5f584a091b34438f3a8b3671372.png) |

至此 n8n 流程搭建完毕，你走到这里，恭喜，已经上手了，给自己撒花🎉

# 补充：接入飞书多维表格

### 创建应用获取 AppID 和 AppSecret

| 打开飞书开发者后台 https://open.feishu.cn/app，创建企业自建应用 | ![](img/6c01bbfd1937fa22947d1c5e94603404.png) |

| --- | --- |

| 填写应用名称，记住它，后面要用 | ![](img/89f6129214fa76b268ec929aa263f3c2.png) |

| 点击权限管理 | ![](img/5fce9d798a5dad1ebb92539b464e6252.png) |

| 创建版本 | ![](img/c308e6981e12df285621a94b7ce3f14a.png) |

| 获取 AppId 和 App Secret | ![](img/5d30ac30c9a93f0a2fe8e4a566575170.png) |

### 关联多维表格

| |

| --- |

| 从多维表格浏览器地址中获取 Token 和 TableId | ![](img/898afb4f3d46d73c0e013350dac8169a.png) |

### 添加凭证

| 将 AppID 和 App Secret 添加到凭证中 | ![](img/6c57a608d5ec78c55cb43ee29223e84e.png) |

| --- | --- |

# 补充：准备 API 数据接口

注册数据平台：https://www.tianapi.com/

| 从首页获取数据接口，点击获取接口 | ![](img/606d945e6d8b3b8e9e42417b7b829267.png) |

| --- | --- |

| 申请接口后，点击确定，进入接口调试页面 | ![](img/68d31a46644ec6f70d62e533714f0dc9.png) |

| 准备完毕，你的接口不一定要和我一样 |

# 补充：安装 n8n 飞书节点

接入飞书前需要去社区安装飞书节点，因为 n8n 本身没有飞书节点，得用插件方式安装，步骤如下：

| 打开 n8n 主页，点击左下角 Settings | ![](img/9bbada029e60612b5d4737709cd82393.png) |

| --- | --- |

| 点击 Community Nodes | ![](img/cbdeb3ea0a71f7fba690db15442a1698.png) |

| 点击 Browser | ![](img/e6a6d1b4f9334b749ffbb62e477b6d60.png) |

| 搜索框输入 feishu | ![](img/9bdd4595203962af3a2cd49efb9da354.png) |

| 填写节点：粘贴复制的节点 n8n-nodes-feishu-lite | ![](img/165f9afc7df04ac9c0c6ae58fabb8a6e.png) |

| 至此 n8n 已拥有飞书节点 |

速度实操，记得点赞！

# 补充：n8n 汉化教程

[n8n 傻瓜式汉化教程](https://u0irowvdqye.feishu.cn/wiki/H46Qwjd49i3azYkqSW1cmYlrnoc)

# 补充：n8n 13 个使用技巧

[从 0 到 1 玩转 n8n：1 分钟学会 13 个 n8n 技巧，快速入门（技巧篇 01）](https://gcnya5tx6vij.feishu.cn/docx/DYYZd3OzWoderpxX9IRcumC6n3e)

# 补充：不想本地部署？直接上手云端 n8n

n8n 本地部署挺麻烦，劝退了不少人。官方推出了云端 n8n 版本，无需部署即可直接使用。

### 注册 n8n

浏览器直接访问 https://app.n8n.cloud/login，注册即可

![](img/58a7c68e4d100582d70d93911be18a34.png)

### 注册成功

![](img/2ba47f56941928cc808ef3fda49025d1.png)

### 使用 n8n

与本地差别不大

![](img/b6f2348f046981ff1063543aeac58ce8.png)

### 白嫖 14 天

14 天免费试用期，到期后换号注册继续白嫖。

当然也可以付费，24 欧元/月，约 200 元/月，对大多数人来说压力不大。

![](img/75901f61d10746589636d537efab8ecb.png)

### 建议

到期后换账号继续注册白嫖即可，但长期来看，自己本地部署更划算。

![](img/eac01d6eca824339131d1a985072a671.png)

# 补充：常见问题汇总

## 如何避免每次启动 n8n 都要重新配置 Docker

| |

| --- |

> 启动 Docker Desktop > Containers > 关闭“仅显示运行中的容器” > 运行

## n8n 网页打不开

| |

| --- |

> 检查以下信息是否已配置

## 首次使用 n8n 正常，再次使用无法访问

![](img/015a3dafe3d4a6b2c751aebe59c3e15b.png)

![](img/4460692aa79f9bf1cb9c1a68ab9b0c69.png)

# 补充：常见问题解答（续）

## 如何避免每次启动 n8n 都要重新配置 Docker

| |

| --- |

> 启动 Docker Desktop > Containers > 关闭“仅显示运行中的容器” > 运行

## n8n 网页打不开

| |

| --- |

> 检查以下信息是否已配置

## 首次使用 n8n 正常，再次使用无法访问

![](img/f031d7221ee77cc8acbc73f7f7afc140.png)

![](img/936a1c21dd8b9b93a0873d7adb721247.png)

## 下载更多版本（Mac 适用）

### Mac 装 Docker 老失败？先检查版本是否匹配

很多苹果电脑用户的系统版本偏旧，而 Docker Desktop 默认推送的往往是最新版，这样很容易出现不兼容，导致安装失败或运行异常。如果你也遇到这类问题，不妨按下面的步骤，找到适合自己电脑的版本。

### 查看 Docker Desktop 的全部历史版本

想了解所有历史版本，可以打开 Docker 官方的发行说明页面：

https://docs.docker.com/desktop/release-notes/

### 第一步：查看 Mac 系统版本

点击屏幕左上角的 Apple 图标，打开“关于本机”，就能看到系统版本号。拿我自己电脑来说，显示的是 12.7.4。

![](img/43a0af7610cd75f0e089c79fe152489c.png)

### 不知道选哪个版本？直接问 AI

以 DeepSeek 为例，把你的系统版本发给 AI，咨询适配的 Docker Desktop 版本号。

```
您好！针对您的 macOS Monterey 12.7 系统，为您提供适配的 Docker Desktop 下载资源和详细指南。
```

### macOS 12.7 对应的 Docker Desktop 旧版下载

若你的系统正是 macOS 12.7，可以通过下面的网盘渠道拿到旧版安装包：

通过网盘共享的文件：Docker (2).dmg

链接: https://pan.baidu.com/s/1jzCqujmI5dGxMFqVjN-0qw?pwd=3jsj 提取码: 3jsj 复制这段内容后打开百度网盘手机App，操作更方便哦

![](img/86fcaf8874eb025516d1ca0c8f243730.png)

[Docker (2).dmg](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QbphbWnaSoy8SUxYW2Vcsi7ZnOd)

### 核心信息速查

+ **你的系统**：macOS 12.7 (Monterey)

+ **合适的版本**：Docker Desktop 4.25.0 及以下版本，已知能在该系统上稳定运行。最新版（目前是 4.31.0）通常也能兼容，但万一出问题，退回到 4.25.0 是更稳妥的做法。

+ **挑选芯片版本**：根据自己 Mac 的芯片类型选对安装包：

+ Apple Silicon（M1、M2、M3 等等）

+ Intel（x86-64）

### 最新版用不了？手动下载旧版本

装了最新版却遇到兼容问题？可以去 Docker 的 GitHub 发布页找旧版。

1. 打开 Docker Desktop for Mac 的发布页面：

[https://github.com/docker/docker-ce/releases?q=is%3Aopen+is%3Aissue+label%3Aarea%2Fdocker-desktop+mac&expanded=true](https://github.com/docker/docker-ce/releases?q=is%3Aopen+is%3Aissue+label%3Aarea%2Fdocker-desktop+mac&expanded=true)

或者直接看全部版本：

[https://docs.docker.com/desktop/release-notes/](https://docs.docker.com/desktop/release-notes/)

2. 在列表里找到 v4.25.0 版本（2023 年底发布，和 macOS 12 兼容性不错）。

3. 在 Assets 下拉框里，按自己的芯片类型选文件：

+ **Apple Silicon**：Docker.dmg（一般标注 arm64）

+ **Intel**：Docker.dmg（一般标注 x86_64 或 amd64）

4. 安装步骤跟前面一样。

### 装好后配镜像加速，拉镜像更顺畅

受网络限制，从 Docker 官方拉镜像可能比较慢，因此强烈建议配置国内镜像加速器：

1. 点击屏幕顶部菜单栏上的 Docker 图标。

2. 选择 Settings... 或 Preferences...。

3. 进入 Docker Engine 设置页面。

4. 在配置窗口里加上下面任一镜像源（推荐前两个）：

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

5. 点击 Apply & Restart，应用配置并重启 Docker 服务。

### 验证安装是否成功

打开终端（Terminal），输入下面这条命令检查安装是否成功：

```
# 检查 Docker 客户端版本
docker --version

# 检查 Docker 引擎和桌面端全面信息
docker version

# 运行一个测试容器
docker run --rm hello-world
```

如果 hello-world 容器能顺利运行并打印欢迎信息，就说明环境已经就绪！

### 安装前后要注意的事项

+ **系统权限**：安装和首次运行时，一定要给它要求的全部系统权限，不然可能干不了活。

+ **Rosetta**：要是你用的是 Apple Silicon 芯片，还要跑只支持 x86_64 的容器，系统可能会提示装 Rosetta 2，同意就行。

希望以上步骤能帮你顺利装好 Docker Desktop！

# N8N 打通飞书多维表格全过程

![](img/c3c00f5ed77ebba9bb6aa9ec3c2a87ab.png)

[N8N关于多维表格梳理.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/FfjDbZ8gjo2zt2xMnuacUF0snif)

1. 打开飞书开放平台后台：https://open.feishu.cn/app?lang=zh-CN，新建一个企业自建应用。

2. 进到权限管理，开通权限，搜索框里输入“多维表格”，把所有权限全选，确认开启。

3. 在版本管理与发布部分，把版本号设成 1.0.0 并发布。

4. 去飞书云盘新建多维表格。注意：一定要在云盘里创建，并且要把这个表格绑定到你在开发者后台刚创建的应用上，权限设为可管理。

5. 在 N8N 里添加飞书节点，挑选“新增记录”这个操作。

6. 添加飞书凭证，选应用级别凭证，填入 APPID、APPSecret，还有多维表格的 Token 和表格 ID。

7. 插入 JSON 数据，注意 JSON 里的 key 要和多维表格的列名完全对应。

8. 做个测试，确认数据能正常写入。
