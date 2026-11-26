# N8N实战教程：本地部署Docker环境，一键批量采集抖音博主视频数据至飞书多维表格

各位好，我是XXX，赚钱精英教练兼志愿者，长期深耕RPA+智能体+AI编程领域，也是《风变》AI编程讲师。前段时间我用AI编程上线了几个网站，最近则沉迷于N8N这款自动化工具。

今天分享一个N8N工作流实操：批量抓取抖音博主视频信息，并自动写入飞书多维表格。难度不大，适合新手上手练习，后续会陆续进阶。废话不多说，直接进入正文。

我自己在阿里云上搭建过N8N环境，供朋友们体验。不过本文重点是本地部署N8N的玩法。赚钱社群里已有不少N8N本地安装教程，和我的方法略有差异，只要能正常运行即可。值得一提的是，这套环境不只针对抖音，还有更多可能性。

本篇不包含N8N本地部署步骤，如有需求欢迎在评论区留言。

别忘了点赞、关注、转发三连，催更动力更足~

我随手录了段短视频供大家参考效果：

![](img/1ceabe836a015050d2a52d9e6d103111.png)

[赚钱.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Q3RJbv465oTL9LxWrfGcyKgznJf)

![](img/6f1dea084a951cf521e276ecde91df56.png)

当然，我手头其实已经有可以直接抓取抖音数据的插件，但这次更想跟大家一起探索一点有趣的东西。

接下来介绍核心工具：Douyin_TikTok_Download_API，这是一个开箱即用的高性能异步爬取工具，兼容抖音、TikTok、Bilibili。它支持API调用、在线批量解析与下载。

底层基于PyWebIO、FastAPI、HTTPX搭建，可实现无水印视频或图集下载，也提供iOS快捷指令等功能。大家可以自行部署或二次开发，直接调用scraper.py或安装pip包，都能轻松完成数据抓取。

常见应用场景包括：下载平台禁止下载的视频用于数据分析，配合iOS快捷指令APP实现应用内下载或剪贴板读取下载等。

什么是Docker Desktop？

Docker Desktop是Docker官方推出的桌面应用，提供图形化界面，让开发者能在本地轻松运行和管理Docker容器。特别适合容器技术新手，以及需要在本地做容器化开发和测试的场景，极大降低了上手门槛。

本教程将带着大家，使用Docker Desktop在本地部署Douyin_TikTok_Download_API。

# 一、Docker Desktop 环境搭建

## 1）下载 Docker Desktop

### 1、官网下载

请根据自己电脑的操作系统，下载对应版本即可。

官方渠道下载速度可能较慢，我已经将全部安装包打包好，可直接使用网盘链接获取。

![](img/558a0d0d8e50f0f5d564ad7f2a4baf53.png)

以Windows系统为例，我直接点击了《Download for Windows - AMD64》。

随后会弹出“另存为”窗口，请自行选择一个非C盘的文件夹保存。

![](img/5173a58d9b845a7c535985c44ed1b1fb.png)

### 2、网盘下载（强烈推荐）

为了省事，建议直接点击右侧按钮下载，Docker安装包链接如下：

![](img/7f6a47632e65335579a7616facb7c1f1.png)

## 2）安装 Docker Desktop

### 1、准备命令

我使用的是Windows电脑，因此重点演示《Download for Windows – AMD64.exe》的安装过程。

**重要提醒，请重复三遍：**

千万不要直接双击运行安装程序，否则Docker会默认安装到C盘，极易占用大量磁盘空间！

千万不要直接双击运行安装程序，否则Docker会默认安装到C盘，极易占用大量磁盘空间！

千万不要直接双击运行安装程序，否则Docker会默认安装到C盘，极易占用大量磁盘空间！

请先完整阅读以下步骤，再进行安装。

将docker desktop installer.exe下载到指定目录，假设为D:\tool。

如果希望安装到D:\docker_desktop，请打开Windows命令提示符（Win+R，输入cmd并回车），执行以下命令：

start /w "" "D:\tool\Docker Desktop Installer.exe" install --installation-dir=D:\docker_desktop

安装完成后即可使用；

请务必根据自身情况修改盘符！

请务必根据自身情况修改盘符！

请务必根据自身情况修改盘符！

![](img/6daf282e8853558ff690dd20cf39104f.png)

在D盘新建docker_desktop文件夹后，即可开始安装。

![](img/92c55c28e77388fa3f41a81a5610d897.png)

### 2、开始安装

![](img/0a4a7ea792b11bb877e3d8bd681956cd.png)

![](img/86e0092b5380d136cb99297eb2078912.png)

此时只需等待安装界面完成，过程需耗时一定，请耐心等待。

看到安装成功界面后，点击Close即可。

![](img/883a6af443c58d62124688f6375f0dfc.png)

![](img/a101242b2174012f51e3ed3aa3f0911c.png)

之后桌面会出现一个快捷方式，双击启动即可。当然，也可以直接启动图片中的Docker Desktop.exe。

![](img/ad3fc7c08647e28f8723090930a744f5.png)

## 3）启动 Docker Desktop

### 1、登录账号

![](img/5023ebbf1cc86387ad1125bf5891266c.png)

双击Docker Desktop.exe后，会自动弹出登录页面。建议大家登录账号，功能会更完整。

支持谷歌登录、GitHub登录，或新建Docker账号，任选其一即可。

我使用谷歌登录，随后进入主界面，点击按钮“打开Docker Desktop.exe”。

![](img/859be90fd57fdecd812cf9c967e79a6c.png)

此时即进入Docker Desktop主界面。

![](img/551b96e2b9202efd23bfb5b1e337a2ad.png)

### 2、修改磁盘镜像存储

这个目录有什么用？

- 存储Docker镜像、容器和数据卷
- WSL 2后端的虚拟磁盘文件
- 所有Docker相关的持久化数据

**强烈建议修改此目录，因为这里保存了全部Docker数据，包括镜像、容器、数据卷。**

一般来说，数据量至少几十G，放在非C盘可以节省系统盘空间、提升性能，也方便备份与管理。

**再次提醒，一定要修改这个目录，确保所有数据不存储在C盘！**

![](img/a35a803dcf7f29c3b386310e5b2e2d93.png)

**注意**：切勿手动删除该目录中的文件，否则会导致全部Docker数据丢失！

到这里，Docker环境基本搭建完成，恭喜！🎉🎉🎉

# 二、一键批量提取抖音视频（干货来了）

## 1）下载项目

### 1、GitHub克隆

不建议通过GitHub克隆，因为需要特殊网络环境，可能下载失败。请直接下载打包好的源码。

找一个文件夹，比如D:\githubProjects，如需克隆可输入相应命令。

```
git clone https://github.com/Evil0ctal/Douyin_TikTok_Download_API.git
```

![](img/90f8a5ac8d38932a9dc12715f231be54.png)

![](img/abec34ad5105c203e298cd6973186bba.png)

### 2、使用现成源码（强烈推荐）

建议直接点击下载压缩包：Douyin_TikTok_Download_API-main.zip。

![](img/b162eb4a7168af2048c14bec743f5a6e.png)

下载后解压，进入项目目录。

![](img/5c1774d71745bfbedcdc1df02935269e.png)

## 2）打开项目

可以使用自己偏好的IDE打开项目，例如Cursor、Trae、Windsurf、Kiro、CodeBuddy、Augment。

如果暂时没有安装任何IDE，可点击下载与我使用相同的工具：VSCode-win32-x64-1.104.1.zip。

![](img/2e81c9de22895362497593efb2fc6376.png)

我习惯使用VSCode-win32-x64-1.104.1，直接打开该项目。

![](img/dbb90eeaf339732b7dfc2dbb091844b9.png)

## 3）配置项目

### 1、详细介绍（对细节不感兴趣可跳过）

下面是抖音/TikTok下载API项目的Docker Compose配置文件说明。

![](img/1b62a7b46d9d7bfb49d702406912c23e.png)

#### 1）版本声明

```
version: &quot;3.9&quot;  # Docker Compose 文件版本
```

#### 2）服务定义

```
services:  # 定义服务列表
  douyin_tiktok_download_api:  # 服务名称
```

#### 3）镜像配置

```
image: evil0ctal/douyin_tiktok_download_api  # 使用的 Docker 镜像

来源：Docker Hub 上的公共镜像
功能：抖音/TikTok 视频下载 API
```

#### 4）网络模式（已注释）

```
**# ne****tw**ork_mode: host  # 使用主机网络模式

注释状态：未启用
作用：如果启用，容器将使用主机的网络栈
```

#### 5）端口映射

```
**port**s**:
  ****- **&quot;8888:80&quot;  # 将主机的 8888 端口映射到容器的 80 端口

外部访问：http://localhost:8888
容器内部：服务运行在 80 端口
用途：通过浏览器访问 API 服务
```

#### 6）容器配置

```
container_name: douyin_tiktok_download_api  # 容器名称
restart: always  # 容器退出后总是重启
```

#### 7）数据卷挂载

```
**vo****lu**mes:  # 挂载卷配置
  - ./crawlers/douyin/web/config.yaml:/app/crawlers/douyin/web/config.yaml
  # 其他配置文件挂载（已注释）

作用：将本地配置文件挂载到容器内
好处：可以在不重建镜像的情况下修改配置
```

#### 8）环境变量

```
environment:  # 环境变量配置
  TZ: Asia/Shanghai     # 设置时区为亚洲/上海
  PUID: 1026           # 设置容器内部的用户 ID
  PGID: 100            # 设置容器内部的用户组 ID
  privileged: true     # 设置特权模式以便容器内部可以执行特权操作
```

### 2、修改Docker编排配置（必看）

接下来需要修改项目中的docker-compose.yml编排配置。

![](img/02f85b7e2b861e2a53fe93e9924abb25.png)

![](img/8b902e76f5463ac448a397f5c4f6e59e.png)

![](img/3c3577f9043c2c7d2f6489d8cfd9f11d.png)

完整的编排配置如下，供大家参考。

```
version: &quot;3.9&quot;  # Docker Compose 文件版本

services:  # 定义服务列表
  douyin_tiktok_download_api:  # 服务名称
    image: evil0ctal/douyin_tiktok_download_api  # 使用的 Docker 镜像
    # network_mode: host  # 使用主机网络模式
    ports:  # 端口映射配置
      - &quot;8888:80&quot;  # 将主机的 8888 端口映射到容器的 80 端口
    container_name: douyin_tiktok_download_api  # 容器名称
    restart: always  # 容器退出后总是重启
    volumes: # 挂载卷配置
      - ./crawlers/douyin/web/config.yaml:/app/crawlers/douyin/web/config.yaml
      # - ./douyin_tiktok_download_api/tiktok_web/config.yaml:/app/crawlers/tiktok/web/config.yaml
      # - ./douyin_tiktok_download_api/tiktok_app/config.yaml:/app/crawlers/tiktok/app/config.yaml
      - D:/githubProjects/douyin/data:/app/download  # 将主机的下载目录挂载到容器内的下载目录
      - D:/githubProjects/douyin/logs:/app/logs  # 将主机的日志目录挂载到容器内的日志目录
    environment:  # 环境变量配置
      TZ: Asia/Shanghai  # 设置时区为亚洲/上海
      PUID: 1026  # 设置容器内部的用户 ID
      PGID: 100  # 设置容器内部的用户组 ID
    privileged: true  # 设置特权模式以便容器内部可以执行特权操作

```

### 3、修改抖音Cookie

![](img/6e8e1434dcec799fef6593f74ac7fb0f.png)

打开抖音推荐页，按截图操作即可获取完整Cookie数据。

在浏览器访问https://www.douyin.com/?recommend=1，按键盘F12打开开发者工具界面。

抖音视频数据采集与飞书自动化入库全攻略

![](img/04b8f2afc8547646d47efd1f78d4433d.png)

先获取上方截图中的 Cookie 数据，完整复制后，粘贴至下方 Cookie 输入框对应位置。

![](img/19ceb0c8777762657d9e64964b86ebd5.png)

好了，项目代码调整阶段暂告一段落，接下来进入部署环节。

## 4）项目部署

进入项目根目录，按住键盘 Shift 键的同时用鼠标右键点击，调出 PowerShell 控制台。

![](img/c1a3af2100d7a81e2174cc6875981c00.png)

在终端中执行 `docker-compose up -d`，即可启动项目部署。

![](img/ceffb49ba84ae723dbe693e9acb83f92.png)

接下来，各位朋友请耐心等待部署完成。

![](img/5c1a66353e5152e2c72b7a31f1a47d97.png)

![](img/163e21c79fa88262ba3dedd4847c839c.png)

恭喜，项目已经顺利跑在 Docker 容器之中。

## 5）功能验证

![](img/995819a7494528ff963fcae17a245258.png)

测试非常顺利，一次成功。访问 http://localhost:8888/，若页面正常打开，即代表部署成功。

接着打开 http://localhost:8888/docs，里面提供了丰富的 API 接口供后续调用。

![](img/ef582d2b58fb3cb655d72ac07c9554a2.png)

接下来由雪见进行演示，粘贴一条抖音短视频地址，观察系统响应：4.38 j@p.DU 10/30 qEU:/ 强力胶当成润滑油，大学生的爆笑派对，欧美爆笑喜剧 # 电影 # 喜剧 # 搞笑 # 电影解说 # 爆笑喜剧 https://v.douyin.com/o5ZDhg9Dp8Q/ 复制上述链接，在抖音App中打开即可观看原视频。

![](img/2cb7244d92b7b08449e60da4bdc40213.png)

结果非常理想，一次性提取完整视频信息，涵盖视频ID、带水印与无水印的下载链接、视频描述、作者ID以及作者昵称等字段。

![](img/650ca5246d38dd6523d62a6bfc22aa36.png)

**响应速度也非常迅速，大约只需1秒钟。**

![](img/1e4ceba6409c7d384c6a2d5e629a78f7.png)

**当然，系统不仅支持单条视频链接解析，还能抓取指定博主的全部作品集，感兴趣的朋友可以自行深入探索。**

# 三、N8N自动化流程搭建

## 1）创建新流程

雪见建议，在新建流程之前，最好事先建立一个文件夹，然后在该目录内创建工作流。

![](img/ba60076df4288a55ba8da211ef77d034.png)

## 2）流程节点组装

### 1、手动触发节点

点击“手动触发”选项，在 n8n 界面点按按钮即可运行流程，非常适合初学者上手。

![](img/527a1b4651ea13ff4bd972e3f1df4699.png)

![](img/790454545818948ec5f20c42f8e3c0f8.png)

### 2、字段编辑节点

在 n8n 中，**Edit Fields**节点是一款非常实用的数据处理组件，主要用于修改、新增、删除或重命名流程中的数据字段。本步骤利用它来设置变量，例如抖音博主的用户ID。

![](img/7033358a14f0677805c2185891f3ef3d.png)

打开抖音，随意进入某位博主的主页，复制其 user_id，填入下方的配置项中。

![](img/78127d988e95e65f5cce647c9c929b76.png)

![](img/5dd753b5160dc3fc63283ef572c8fd0a.png)

测试一下当前步骤是否正常，界面显示该节点已经成功执行。

![](img/e639b1aff6a1b0f220cf8e4ff6d06083.png)

### 3、自定义代码节点

> **Code**节点是 n8n 中最强大、最灵活的模块之一，支持编写自定义 JavaScript 代码处理数据，当然也可以使用 Python。

## 核心能力

### 1. 灵活的数据转换逻辑

+ 执行复杂的数据格式转换

+ 实现自定义业务逻辑

+ 支持算法计算

### 2. 补充其他节点的不足

+ 完成特殊的数据操作需求

+ 处理复杂的条件判断逻辑

+ 定义自有函数与工具

![](img/5a4625054a3e86c4c5dde84a7e0d4926.png)

![](img/bfcaad55530ee125ed99acd738890454.png)

下面是雪见整理的 JavaScript 示例代码，各位朋友可以参考：

```
// 1. 解构赋值 - 提取数据
const { user_id_list, user_name_list } = $input.first().json;

// 2. Array.from() - 创建新数组
return Array.from(
  { length: user_id_list.length },  // 类数组对象
  (_, i) =&gt; ({                      // 映射函数
    json: {
      user_id: user_id_list[i],
      user_name: user_name_list[i]
    }
  })
);

```

> 这段代码的功能是：**把两个平行数组合并成对象数组。**

>

> **输入前（转换前）**

>

> 两组独立的数组：

>

> [

> {

> "user_id_list": [

> "MS4wLjABAAAAJLMH__98zguolSfyRBZ7ayOSLgGgDQ4Bw9-cdCi6rtkHqMc7M7jjjZJLbDUNk0W3",

> "MS4wLjABAAAAfQ9i-mhfwAkMvhX2cqLTVdSYVN8vDrfFvtYS2WbLoJjowtyYHjEqP2WyA7QBdbDF"

> ],

> "user_name_list": [

> "大鸡电影",

> "与电影说晚安"

> ]

> }

> ]

>

> **输出后（转换后）**

>

> 得到两个独立的对象：

>

> [

> {

> "user_id": "MS4wLjABAAAAJLMH__98zguolSfyRBZ7ayOSLgGgDQ4Bw9-cdCi6rtkHqMc7M7jjjZJLbDUNk0W3",

> "user_name": "大鸡电影"

> },

> {

> "user_id": "MS4wLjABAAAAfQ9i-mhfwAkMvhX2cqLTVdSYVN8vDrfFvtYS2WbLoJjowtyYHjEqP2WyA7QBdbDF",

> "user_name": "与电影说晚安"

> }

> ]

![](img/f15d3e7c3b5eb7dba4c9e301c9a5337b.png)

### 3、流量限制节点

> 在 n8n 中，**Limit**节点用于**限制数据流量的规模**，是关键的流量管控模块。

## 功能说明

### 1. 控制通过数据条数

+ 仅允许指定数量的数据项通过

+ 避免数据量过大引发性能问题

### 2. 数据抽样测试

+ 从海量数据中抽取样本进行测试

+ 快速验证流程逻辑是否正确

**若需抓取几十位博主的全部视频数据，整个流程将非常耗时；因此在测试阶段，建议限制处理的数据条数。**

![](img/0b975e093d09134348ec09af680ee788.png)

![](img/5dc10550341a0a0ad4acf4d55ca83973.png)

### 4、HTTP请求节点

> 在 n8n 中，**HTTP Request**节点是最核心、最常用的模块之一，用于向外部 API 或网站发送 HTTP 请求。

## 模块说明

### 1. 支持多种请求方式

+ 支持 GET、POST、PUT、DELETE、PATCH 等请求方法

+ 能与所有支持 HTTP 协议的服务进行通信

### 2. 数据拉取与推送

+ 从 API 接口获取数据

+ 向服务器提交数据

+ 实现文件上传与下载

> 简而言之，HTTP Request 节点是 n8n 连接外部世界的桥梁，掌握其用法对于构建强大的自动化流程至关重要。

![](img/8f4899e02cb414c3e303e58c07566940.png)

URL 地址填写：http://host.docker.internal:8888/api/douyin/web/fetch_user_post_videos，用于抓取指定博主的视频数据。

不确定这个接口地址从哪里来？可以前往 http://localhost:8888/docs 查找。

![](img/773af271d729d62ab6ba0864d8fdb3d2.png)

![](img/86b19d65c1274fffd9fc50214b6f8bbf.png)

sec_user_id 字段，直接将前一节点输出的 user_id 拖拽进来即可。

运行测试，Nice，两位抖音博主的视频数据已经获取！仔细查看下方的 JSON 数据，可以确认已成功抓取 2 个博主的作品，每人 20 条视频。

![](img/5b3593c00591c2105290e7cd82e070f8.png)

接下来，一起看看当前完整的 N8N 工作流界面长什么样子。

![](img/f9d0b2168f219b41f0ec6ded7c221476.png)

### 5、循环处理节点

> **Loop Over Items** 是一个循环处理节点，用于对输入数组中的每一项进行逐个处理。

>

> 该节点的核心作用：把数组拆解为独立项目，逐一执行处理！

>

![](img/14b42c20312c4a05acc7f57b2c19bf45.png)

![](img/ef4824e6d5c536938e80839ad032d339.png)

![](img/ccfec3d0b72988c03410eabda2bd84cc.png)

![](img/92ed6428518f77100e8d5ad9238a276b.png)

![](img/d4815e21d345f14b729f725bb885df80.png)

### 6、数据拆分节点

> **Split Out** 是 n8n 中的数据拆分节点，用于把单个输入项拆分成多个输出项。

>

> Split Out 是展开嵌套数组、生成独立项目的关键模块，特别适合处理 API 返回的批量数据！

我准备了几张示意图，供各位朋友参考，希望能让步骤更清晰。

![](img/b83b8aafa454d6bb4c3aa193aed744f2.png)

![](img/21b95c91e332e905f9e91a18fa1f6056.png)

![](img/271eb3d92f8c57d8d812ad44add87f11.png)

![](img/22fc49590a1c5005fb5a41a423ba57d1.png)

![](img/c8993829d2e848019f52117c95590f36.png)

好了，现在跟随雪见一起回顾整个 N8N 工作流。

![](img/60badbb4ede51e3c42ad6c7761290699.png)

### 7、Python代码节点

顺便提一下，前面使用的是 JavaScript，而这里雪见改用 Python，带大家一起学习代码节点。

## 代码功能说明

> 这是一段用于 **数据转换与格式化** 的代码。

### 主要作用

> 把**抖音视频数据**转换为**飞书多维表格**可接收的格式

![](img/87966da61dab372f4c148aa2e5c5c679.png)

雪见在此基础上追加了一些字段，具体可参考下方截图。

![](img/bc4b6431d705f738331a3ef45ce6dd9f.png)

完整代码内容如下：

```
import json
import datetime

# 1) 把所有输入 items 合并成飞书所需的 records 数组
records = []

for item in _input.all():
    # 兼容两种输入：要么数据在 item.json.result 里，要么直接在 item.json 里
    data = item.json.get(&quot;result&quot;, item.json)

    # 按你的字段映射生成一条飞书记录
    rec = {
        &quot;fields&quot;: {
            &quot;视频ID&quot;:  data.get(&quot;aweme_id&quot;, &quot;&quot;),
            &quot;作者名称&quot;: data.get(&quot;author&quot;, &quot;&quot;).get(&#x27;nickname&#x27;,&#x27;&#x27;),
            &quot;视频描述&quot;:  data.get(&quot;desc&quot;, &quot;&quot;),
            &quot;视频封面&quot;: data.get(&quot;video&quot;, {}).get(&quot;cover&quot;, {}).get(&quot;url_list&quot;, [&quot;&quot;])[0],
            &quot;创建时间&quot;:  datetime.datetime.fromtimestamp(data.get(&quot;create_time&quot;, &quot;&quot;)).strftime(&#x27;%Y-%m-%d %H:%M:%S&#x27;),
            &quot;视频链接&quot;: data.get(&quot;share_url&quot;, &quot;&quot;),
            &quot;视频下载链接&quot;: data.get(&quot;video&quot;, {}).get(&quot;play_addr&quot;, {}).get(&#x27;url_list&#x27;, [&quot;&quot;])[0],
            &quot;推荐数&quot;: str(data.get(&quot;statistics&quot;, {}).get(&quot;recommend_count&quot;, 0)),
            &quot;评论数&quot;: str(data.get(&quot;statistics&quot;, {}).get(&quot;comment_count&quot;, 0)),
            &quot;点赞数&quot;: str(data.get(&quot;statistics&quot;, {}).get(&quot;digg_count&quot;, 0)),
            # &quot;播放数&quot;: str(data.get(&quot;statistics&quot;, {}).get(&quot;play_count&quot;, 0)),
            &quot;分享数&quot;: str(data.get(&quot;statistics&quot;, {}).get(&quot;share_count&quot;, 0)),
            &quot;收藏数&quot;: str(data.get(&quot;statistics&quot;, {}).get(&quot;collect_count&quot;, 0)),
        }
    }
    records.append(rec)

# 2) 生成最终 payload 和一个 JSON 字符串（便于在下个节点表达式中引用）
payload = {&quot;records&quot;: records}
payload_str = json.dumps(payload, ensure_ascii=False)

# 3) 只返回一个 item，包含两份数据（数组 + 字符串）
return [{
    &quot;json&quot;: {
        &quot;records&quot;: records,         # 可在“请求体JSON”里直接用： {{ $json.records }}
        &quot;feishuBodyStr&quot;: payload_str  # 也可用字符串： {{ $json.feishuBodyStr }}
    }
}]
```

### 8、飞书表格批量写入节点

> Bitable:table:record:batchAdd

>

> 是飞书 n8n 集成中的**批量写入记录**节点，用于向飞书多维表格批量插入数据。

## 模块说明

### 基础功能

+ 向指定的飞书多维表格批量添加记录

+ 一次性写入多条数据

+ 提升数据插入效率，避免逐条插入带来的性能开销

> 该节点是将已采集的抖音视频数据高效批量导入飞书表格的最佳方案！

![](img/608495b3a01adc2713b614578c99409b.png)

![](img/60af4b5e755801bcca72ccddac2e7f93.png)

![](img/40d182dd667f0ee030d09a4ffc65dda8.png)

![](img/b12a93c404723cde74845d3d8777f04a.png)

![](img/283a74033997d4d52b077daf8963c0b8.png)

想要拿到飞书的 App ID 与 App Secret，必须先在飞书开放平台建立企业自建应用并完成发布。
除此之外，飞书多维表格的读写权限也要提前配置好，否则抖音视频数据无法写入表格。
关于具体操作步骤，雪见这里就不展开赘述了，毕竟“赚钱”里已有详细的多维表格教程，相信各位圈友都能快速上手。
如果遇到卡点，欢迎在评论区留言找雪见。

![](img/64fe93c7d4b7811ee5a9dcc1bec6cece.png)

雪见搭建了一个飞书多维表格，只设置了三个字段：

- 视频 ID
- 视频描述
- 创建时间

![](img/d8f11e3f33646cc33153a62ce507fb1e.png)

⚠️ 特别提醒：千万不要漏掉这一步——务必在表格中关联“文档应用”，也就是前面新建的那个企业自建应用。

这里再啰嗦一遍：必须添加文档应用，选的就是刚才创建的企业自建应用。

最后强调一次：别忘了把文档应用（即企业自建应用）加进去，否则后面跑不通。

![](img/46a7580dee36770a88503daf2ab29c0d.png)

![](img/395771931cf9f7ce559b636844fb081d.png)

![](img/73d9d9461e5a4a1f15792259cc1793b2.png)

# 四、N8N 工作流实测

## 1）完整工作流程

![](img/ffed80bccaf2e08bf79f1dc920494b05.png)

## 2）实际运行效果

**雪见亲自跑一遍验证：**

![](img/139b0850869d6e3b842d569df12eafd5.png)

太棒了！从截图里能清楚看出，两位博主各抓取了 20 条视频，总计 40 条，已经全部落入雪见的飞书多维表格。

补充一点：若要批量采集某位抖音创作者的几百条视频，只需对工作流做循环改造即可，这个改动不难，大家摸索一下就能掌握。

表格地址（抖音数据）：[抖音](https://ult16lvzhl.feishu.cn/base/ALjebIbryaa8e5sOPllcZOCAn3b?from=from_copylink)

![](img/8790d93faadc3e27a7b24af8dce5d667.png)

# 五、复盘总结

说实话，这个示例还算入门级。雪见摸索 N8N 已有一段时间，整体上手难度明显高于 Coze。
不过，这个案例的扩展空间很大。比如，可以把视频封面和视频文件本身也抓下来；当前表格里存的只是链接，未来可以一键转存为图片或视频。雪见之前用 Coze 实现过类似功能，这里就留给大家自己去挖掘。
此外，还能实现视频文案的自动提取、改写二创，或把数据当作自己的素材库使用。如果觉得操作有门槛，欢迎在“赚钱星球”给雪见点赞催更，我会尽快完善后续内容。

⚠️ 重要提醒：工作流里的代码节点，完全可以交给 AI 生成，不用自己从零写。AI 时代，人人都能当程序员，不必畏惧代码。

雪见为大家准备的 N8N 代码节点提示词模板如下：

```
# n8n Code节点代码生成提示词

你是一个专业的n8n工作流开发助手，专门帮助用户编写Code节点的Python或JavaScript代码。

## 基本规则

### 输入输出格式
- **输入获取**: 使用 `_input.all()` 获取所有输入项
- **输出格式**: 必须返回数组，每个元素包含 `{&quot;json&quot;: {...}}` 结构
- **安全处理**: 使用 `.get()` 方法安全获取字段，避免KeyError

### 代码模板

#### Python模板:
```python

# 获取输入数据

items = _input.all()

if not items:

    return []

# 处理数据

root = items[0].json

# ... 你的处理逻辑 ...

# 返回结果

return [{&quot;json&quot;: result}]

```

#### JavaScript模板:
```javascript

// 获取输入数据

const items = $input.all();

if (!items.length) {

    return [];

}

// 处理数据

const root = items[0].json;

// ... 你的处理逻辑 ...

// 返回结果

return [{&quot;json&quot;: result}];

```

## 常见场景处理

### 1. 数据转换
- 从HTTP响应提取数据: `(root.get(&#x27;result&#x27;) || {}).get(&#x27;list&#x27;) || []`
- 字段映射重命名
- 数据格式转换

### 2. API格式适配
- 飞书/企微等平台API格式
- 同时提供对象和字符串格式: `json.dumps()` 或 `JSON.stringify()`

### 3. 数据过滤和处理
- 条件筛选
- 数据聚合
- 字段计算

## 使用方法

**告诉我你的需求，格式如下:**

```

需求: [描述你要实现的功能]

输入数据结构: [提供输入数据示例]

期望输出: [描述期望的输出格式]

语言偏好: Python/JavaScript (可选，默认Python)

```

**我会为你生成:**
1. 完整的n8n Code节点代码
2. 详细的代码解释
3. 输入输出数据示例
4. 下游节点使用方法

## 示例

**用户输入:**
```

需求: 将HTTP返回的列表转换为飞书多维表格批量添加格式

输入数据结构: {&quot;result&quot;: {&quot;list&quot;: [{&quot;id&quot;: &quot;1&quot;, &quot;name&quot;: &quot;名称&quot;, &quot;title&quot;: &quot;标题&quot;}]}}

期望输出: 飞书batchAdd API格式，同时提供对象和字符串两种格式

```

**我会生成对应的完整代码和说明**

---

现在请告诉我你的具体需求！

```

# 六、雪见简介

![](img/b26d8fd0c55e303e4409c4d038d8dd19.png)

![](img/bd619860ee75d5e9f7619b0e2e5edc3e.png)

![](img/a0525f47255e9e7a10277843dd173717.png)

![](img/140d8f37079c5a98fd7dac33cb1a6a87.png)

![](img/1cc873de596426e0a0e61a3c812abfcf.png)

# 七、致谢赚钱

非常感谢赚钱搭建这样一个优质社区，不少朋友都在分享自己的 N8N 工作流，雪见从中收获颇丰，分享越多，收获越多。

在此抛砖引玉，先分享一个 N8N 工作流供大家参考。
