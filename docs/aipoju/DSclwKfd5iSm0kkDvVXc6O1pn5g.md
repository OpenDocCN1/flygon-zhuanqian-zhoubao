# 雪见带你手把手玩转N8N工作流，本地部署Docker/N8N/抖音视频采集插件，一键批量提取抖音博主视频数据到飞书多维表格！

> 来源：[https://ult16lvzhl.feishu.cn/docx/XAcqdxzKBo2ABMxJPaAcNEcQnAg](https://ult16lvzhl.feishu.cn/docx/XAcqdxzKBo2ABMxJPaAcNEcQnAg)

> **大家好，我是雪见，破局精**英教练，破局优秀志愿者，聚焦 RPA+智能体+AI编程 赛道。最近几个月，很少玩RPA，玩AI编程和智能体比较多。也是《风变》AI编程讲师，用AI编程做了几个网站，然后也在玩最近特别火的N8N。

>

> 今天给大家带来我的N8N工作流，一键批量提取抖音博主视频数据到飞书多维表格。不是特别难，先给大家练练手，后续上难度。话不多说，直接开干！

>

> 雪见自己也用阿里云服务器搭建了一套N8N环境，供朋友们玩转。然后这个教程，主要是使用本地部署的N8N来玩转工作流。但是我看破局已经有很多N8N本地部署的教程了，虽然和我的有点不一样，不过能跑就行。对了，这套环境不局限于抖音视频，，你看看就知道咯，只能说很强！

>

> 所以这个教程，没有N8N本地部署的东西，如果需要，可以评论区留言。

>

> Of course，兄弟姐妹们，点赞三连啊，催更更快~

> 我随便录了一个视频，大家可以看看效果~~~

![](img/1ceabe836a015050d2a52d9e6d103111.png)

[破局.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Q3RJbv465oTL9LxWrfGcyKgznJf)

![](img/6f1dea084a951cf521e276ecde91df56.png)

>

> 其实雪见自己也有插件，可以直接提取抖音视频数据，但是这个教程带大家玩一下有趣的东西。

>

> Douyin_TikTok_Downlo[ad](https://www.douyin.com/)_[API 是一](https://www.tiktok.com/)个[开箱即用的高性能](https://www.bilibili.com/)异步抖音|TikTok|Bilibili数据爬取工具

>

> 支持API调用，在线批量解析及下载。

>

> 该项目是基于 [PyWebIO](https://github.com/pywebio/PyWebIO)，[FastAPI](https://fastapi.tiangolo.com/)，[HTTPX](https://www.python-httpx.org/)，快速异步的[抖音](https://www.douyin.com/)/[TikTok](https://www.tiktok.com/)数据[爬取工具，并通过We](https://github.com/Evil0ctal/Douyin_TikTok_Download_API/blob/Stable/scraper.py)b端实现在线[批量解析](https://pypi.org/project/douyin-tiktok-scraper/)以及下载无水印视频或图集，数据爬取API，iOS快捷指令无水印下载等功能。我们可以自己部署或改造本项目实现更多功能，也可以在我们自己的项目中直接调用scraper.py或安装现有的pip包作为解析库轻松爬取数据等.....

>

> **一些简单的运用场景：**

>

> [下载禁止下载的视频，进行数](https://apps.apple.com/cn/app/%E5%BF%AB%E6%8D%B7%E6%8C%87%E4%BB%A4/id915249334)据分析，iOS无水印下载（搭配iOS自带的快捷指令APP 配合本项目API实现应用内下载或读取剪贴板下载）等.....

> Docker Desktop 是 Docker 公司开发的一个桌面应用程序，它为开发者提供了在本地机器上运行和管理 Docker 容器的图形化界面和工具集。

>

> Docker Desktop 特别适合刚接触容器技术的开发者，以及需要在本地进行容器化应用开发和测试的场景。它大大降低了 Docker 的使用门槛，让容器技术变得更加易用。

>

> 本教程，雪见就带着大家，用这个 Docker Desktop 来本地部署 Douyin_TikTok_Download_API。

# 一、Docker Desktop 环境搭建

## 1）下载 Docker Desktop

### 1、官网下载

圈友们，请根据自己电脑的系统，安装相应版本即可。

**不过，官网下载可能有点慢，****我已经打包好了所有的下载安装包****，可以直接 **[点击下载](https://pan.quark.cn/s/d066511bc90f?pwd=xh5K)。

![](img/558a0d0d8e50f0f5d564ad7f2a4baf53.png)

雪见的电脑是 Windows，所以雪见直接点击了按钮《Download for Windows - AMD64》。

**然后会弹出窗口**让你选择另存为，圈友们请自行选择一个非C盘的文件夹即可。

![](img/5173a58d9b845a7c535985c44ed1b1fb.png)

### 2、云盘下载（强烈推荐）

[圈友们，](https://pan.quark.cn/s/d066511bc90f?pwd=xh5K)为了省事，请直接点右边的按钮下载，Docker 下载链接：点击下载

![](img/7f6a47632e65335579a7616facb7c1f1.png)

## 2）安装 Docker Desktop

### 1、准备命令

雪见用的 Window 电脑，就带大家安装《Download for Windows – AMD64.exe》了。

**重要的事情说3遍！！！**

大家一定一定一定不要直接双击安装，不然Docker直接安装到你的C盘去了，可能会特别占用磁盘空间！

大家一定一定一定不要直接双击安装，不然Docker直接安装到你的C盘去了，可能会特别占用磁盘空间！

大家一定一定一定不要直接双击安装，不然Docker直接安装到你的C盘去了，可能会特别占用磁盘空间！

请认真看完下面的步骤，再去安装你的 Docker ！

> 下载 docker desktop installer.exe，进入这个exe的下载目录，比如是 D:\tool

>

> 然后假设你要安装到 D:\docker_desktop

>

> 打开windows命令提示符（windows+r，输入cmd，然后回车），输入下面的指令：

>

> start /w "" "D:\tool\Docker Desktop Installer.exe" install --installation-dir=D:\docker_desktop

>

> 完事后docker安装完成；

>

> 一定要注意改成自己的盘符！

> 一定要注意改成自己的盘符！

> 一定要注意改成自己的盘符！

![](img/6daf282e8853558ff690dd20cf39104f.png)

在D盘新建一个文件夹：docker_desktop，然后我们就开始安装了。

![](img/92c55c28e77388fa3f41a81a5610d897.png)

### 2、开始安装

![](img/0a4a7ea792b11bb877e3d8bd681956cd.png)

![](img/86e0092b5380d136cb99297eb2078912.png)

**然后在这个界面，等着 Docker 安装**完成 就行了，需要一些时间，请耐心等待。

看到这个界面，就说明 Docker Desktop 安装成功了，我们点击 Close 即可。

![](img/883a6af443c58d62124688f6375f0dfc.png)

![](img/a101242b2174012f51e3ed3aa3f0911c.png)

然后我们的桌面上，会多一个快捷方式，我们双击启动即可。

当然你也可以点击上面图片里面的 Docker Desktop.exe 直接启动。

![](img/ad3fc7c08647e28f8723090930a744f5.png)

## 3）启动 Docker Desktop

### 1、登录账号

![](img/5023ebbf1cc86387ad1125bf5891266c.png)

双击 Docker Desktop.exe 后，会自动打开这个页面，雪见建议圈友们最好登录一下账号，这样功能应该更全。

可以用谷歌登录，github登录，或者创建一个docker的账号，这个地方大家自行选择即可。

雪见用的谷歌登录，然后就到了这个界面，我们直接点击按钮：打开Docker Desktop.exe即可。

![](img/859be90fd57fdecd812cf9c967e79a6c.png)

然后就会进入到 Docker Desktop 里面去。

![](img/551b96e2b9202efd23bfb5b1e337a2ad.png)

### 2、修改**磁盘镜像存储**

> 这个目录有啥用？

>

+   存储 Docker 镜像、容器和数据卷

+   **WSL 2 后端的虚拟磁盘文件**

+   所有 Docker 相关的持久化数据

>

> **我建议大家一定要修改，因**为这个目录存储了所有 Docker 数据：包含所有镜像、容器、数据卷。

>

> 一般来说，至少几十个G啊，安装到非C盘，可以节省 C 盘空间，提高性能，便于备份和管理。

**对了，我还建议大家一定要修改这个目录，这样**所有的数据都不会存储到C盘，一定要修改！

![](img/a35a803dcf7f29c3b386310e5b2e2d93.png)

**注意**：不要手动删除这个目录中的文件，否则会丢失所有 Docker 数据！

**好了，到这里，我们的 docker 环境 基本上 o****k了，撒花，**哈哈哈，真辛苦，苦中作乐。 🎉🎉🎉

# 二、一键批量提取抖音视频（压箱底的干货）

## 1）下载项目

### 1、github 克隆

注意：[不建议这](https://sdf)样克隆，需要特殊网络🧙‍♀️，可能下载不下来，请直接点击下载。

找一个文件夹，比如 D:\githubProjects，然后输入下面的指令克隆项目。

```
git clone https://github.com/Evil0ctal/Douyin_TikTok_Download_API.git
```

![](img/90f8a5ac8d38932a9dc12715f231be54.png)

![](img/abec34ad5105c203e298cd6973186bba.png)

### 2、用现成的源码（强烈推荐）

圈友们，**请直接 **[点击下载](https://pan.quark.cn/s/cec4db1069d3?pwd=Ck59)，下载这个压缩包：Douyin_TikTok_Download_API-main.zip。

![](img/b162eb4a7168af2048c14bec743f5a6e.png)

然后解压，进入项目目录。

![](img/5c1774d71745bfbedcdc1df02935269e.png)

## 2）打开项目

我们可以用自己喜欢的IDE工具打开这个项目，比如 **C**ursor、Trae、Wind**surf、Ki**ro、CodeBuddy、Augment。

[如果你啥](https://pan.quark.cn/s/dd64cfe55c98?pwd=FRP2)都没有😂😂😂，就直接点击下载，和雪见使用同款 IDE 工具 ：VSCode-win32-x64-1.104.1.zip 。

![](img/2e81c9de22895362497593efb2fc6376.png)

**雪见就用自己比较喜欢的：VSCode-win32-x**64-1.104.1，然后打开这个项目。

![](img/dbb90eeaf339732b7dfc2dbb091844b9.png)

## 3）配置项目

### 1、详细介绍（若对细节不感兴趣，可以直接跳过）

这是一个 抖音/TikTok 下载 API 项目的 Docker Compose 配置文件。

![](img/1b62a7b46d9d7bfb49d702406912c23e.png)

#### **1）版本声明**

```
version: &quot;3.9&quot;  # Docker Compose 文件版本
```

#### 2）**服务定义**

```
services:  # 定义服务列表
  douyin_tiktok_download_api:  # 服务名称
```

#### 3）**镜像配置**

```
image: evil0ctal/douyin_tiktok_download_api  # 使用的 Docker 镜像

来源：Docker Hub 上的公共镜像
功能：抖音/TikTok 视频下载 API
```

#### 4）**网络模式**（已注释）

```
**# ne****tw**ork_mode: host  # 使用主机网络模式

注释状态：未启用
作用：如果启用，容器将使用主机的网络栈
```

#### 5）**端口映射**

```
**port**s**:
  ****- **&quot;8888:80&quot;  # 将主机的 8888 端口映射到容器的 80 端口

外部访问：http://localhost:8888
容器内部：服务运行在 80 端口
用途：通过浏览器访问 API 服务
```

#### 6）**容器配置**

```
container_name: douyin_tiktok_download_api  # 容器名称
restart: always  # 容器退出后总是重启
```

#### 7）**数据卷挂载**

```
**vo****lu**mes:  # 挂载卷配置
  - ./crawlers/douyin/web/config.yaml:/app/crawlers/douyin/web/config.yaml
  # 其他配置文件挂载（已注释）

作用：将本地配置文件挂载到容器内
好处：可以在不重建镜像的情况下修改配置
```

#### 8）**环境变量**

```
environment:  # 环境变量配置
  TZ: Asia/Shanghai     # 设置时区为亚洲/上海
  PUID: 1026           # 设置容器内部的用户 ID
  PGID: 100            # 设置容器内部的用户组 ID
  privileged: true     # 设置特权模式以便容器内部可以执行特权操作
```

### 2、修改 Docker 编排配置（必看）

然后我们修改一下项目里面的 Docker编排 配置 docker-compose.yml

![](img/02f85b7e2b861e2a53fe93e9924abb25.png)

![](img/8b902e76f5463ac448a397f5c4f6e59e.png)

![](img/3c3577f9043c2c7d2f6489d8cfd9f11d.png)

完整版本的编排配置，我放下面了，大家可以自行参考。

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

### 3、修改 抖音 Cookie

![](img/6e8e1434dcec799fef6593f74ac7fb0f.png)

我们打开抖音推荐页，然后按照雪见的截图操作拿到Cookie的全部数据，截图很详细，大家跟着操作即可。

浏览器打开：https://www.douyin.com/?recommend=1，然后按键盘上的F12，就可以打开下面的界面。

![](img/04b8f2afc8547646d47efd1f78d4433d.png)

拿到上面截图里面的 Cookie ，全部复制，然后粘贴到下面的 Cookie: 右边。

![](img/19ceb0c8777762657d9e64964b86ebd5.png)

OK，到这里，我们的项目基本上修改完了，接下来，我们开始部署。

## 4）部署项目

我们打开项目文件夹，然后按住键盘上的 shift，然后鼠标点击右键，打开 PowerShell 窗口。

![](img/c1a3af2100d7a81e2174cc6875981c00.png)

然后我们输入：docker-compose up -d 来部署我们的项目。

![](img/ceffb49ba84ae723dbe693e9acb83f92.png)

接着，圈友们，请耐心等待即可。

![](img/5c1a66353e5152e2c72b7a31f1a47d97.png)

![](img/163e21c79fa88262ba3dedd4847c839c.png)

Nice，项目成功部署到了 Docker里面。

## 5）测试一下

![](img/995819a7494528ff963fcae17a245258.png)

非常棒，一把过，http://localhost:8888/，这个界面能够正常显示，就说明我们项目部署好了。

打开 http://localhost:8888/docs，这里有很多API接口，供我们使用。

![](img/ef582d2b58fb3cb655d72ac07c9554a2.png)

雪见来测试一下，顺便输入一个抖音视频链接，然后看看效果：

4.38 j@p.DU 10/30 qEU:/ 强力胶当成润滑油，大学生的爆笑派对，欧美爆笑喜剧 # 电影 # 喜剧 # 搞笑 # 电影解说 # 爆笑喜剧  https://v.douyin.com/o5ZDhg9Dp8Q/ 复制此链接，打开Dou音搜索，直接观看视频！

![](img/2cb7244d92b7b08449e60da4bdc40213.png)

非常棒，一把过，直接拿到了这个抖音视频的全部信息。

包括视频ID、视频下载地址（包含水印和无水印）、视频描述、作者ID、作者昵称等等。

![](img/650ca5246d38dd6523d62a6bfc22aa36.png)

**速度也很快，1s左右。**

![](img/1e4ceba6409c7d384c6a2d5e629a78f7.png)

**Of course，除了获取某个视频链接的数据，还可以**获取某个博主的所有视频数据，请自行研究~

# 三、搭建N8N工作流

## 1）新建工作流

雪见建议大家新建工作流的时候，最好提前创建一个文件夹，然后在文件夹里面去新建工作流。

![](img/ba60076df4288a55ba8da211ef77d034.png)

## 2）搭建工作流

### 1、When clicking ‘Execute workflow’

我们点击《手动触发》，在 n8n 中点击按钮时运行工作流，特别适合新手入门。

![](img/527a1b4651ea13ff4bd972e3f1df4699.png)

![](img/790454545818948ec5f20c42f8e3c0f8.png)

### 2、Edit Fields

在 n8n 中，**Edit Fields**** 节点是一个非常实用的数**据处理节点，主要用于修改、添加、删除或重命名工作流中的数据字段。

这里，我们用来设置变量的值，比如设置抖音博主的用户ID。

![](img/7033358a14f0677805c2185891f3ef3d.png)

我们去抖音随便找一个博主，然后进入他的主页，拷贝他的 user_id 到下面的配置里面去。

![](img/78127d988e95e65f5cce647c9c929b76.png)

![](img/5dd753b5160dc3fc63283ef572c8fd0a.png)

Nice，我们测试一下这个步骤有没有问题，可以看到节点确实已经成功执行了。

![](img/e639b1aff6a1b0f220cf8e4ff6d06083.png)

### 3、Code

> 在 n8n 中，**Code** 节点是最强大和灵活的节点之一，允许我们编写 自定义 JavaScript 代码 来处理数据，当然也有 python 代码。

## 主要功能

### 1. **自定义数据处理逻辑**

+   复杂的数据转换

+   业务逻辑实现

+   算法计算

### 2. **弥补其他节点的不足**

+   实现特殊的数据操作

+   处理复杂的条件逻辑

+   自定义函数和工具

![](img/5a4625054a3e86c4c5dde84a7e0d4926.png)

![](img/bfcaad55530ee125ed99acd738890454.png)

JavaScript 代码，雪见直接放这里来，供圈友们参考：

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

> 这个代码的作用是：**将两个平行数组合并成对象数组。**

>

### **转换前（输入）**

>

> 2个分离的数组：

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

### **转换后（输出）**

>

> 2个独立的对象：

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

### 3、Limit

> 在 n8n 中，**Limit** 节点用于**控制数据流的数量**，是一个重要的流量控制节点。

## 主要功能

### 1. **限制数据项数量**

+   只允许指定数量的数据项通过

+   防止数据量过大导致的性能问题

### 2. **数据采样**

+   从大量数据中取样本进行测试

+   快速验证工作流逻辑

**如果你要采集几十个博主的所有视频数据，那么这个工作流就需要很**长时间，我们测试的时候可以限制一下数量。

![](img/0b975e093d09134348ec09af680ee788.png)

![](img/5dc10550341a0a0ad4acf4d55ca83973.png)

### 4、HTTP Request

> 在 n8n 中，**HTTP Request**** 节点是最核心和常用**的节点之一，用于发送 HTTP 请求到外部 API 或网站。

>

## 主要功能

### 1. **发送各种 HTTP 请求**

+   GET、POST、PUT、DELETE、PATCH 等

+   与任何支持 HTTP 的服务通信

### 2. **数据获取和提交**

+   从 API 获取数据

+   向服务器提交数据

+   文件上传下载

>

> 总之，HTTP Request 节点是 n8n 与外部世界通信的桥梁，掌握它的使用对构建强大的自动化工作流至关重要。

![](img/8f4899e02cb414c3e303e58c07566940.png)

URL 我们输入：http://host.docker.internal:8888/api/douyin/web/fetch_user_post_videos，这是采集某个博主的视频数据。

可能你要问我这链接怎么来的？http://localhost:8888/docs 这里来的，可以搜一下。

![](img/773af271d729d62ab6ba0864d8fdb3d2.png)

![](img/86b19d65c1274fffd9fc50214b6f8bbf.png)

sec_user_id，我们直接把上个节点的user_id拖进来就行了。

![](img/5b3593c00591c2105290e7cd82e070f8.png)

测试一下，Nice，这2个抖音博主的视频数据，我们就拿到了！

认真看一下下面的json，确实拿到了2个抖音博主的视频数据，各自20个视频数据。

![](img/f9d0b2168f219b41f0ec6ded7c221476.png)

我们来看看目前的整个 N8N 工作流 长什么样。

![](img/14b42c20312c4a05acc7f57b2c19bf45.png)

### 5、Loop Over Items

> **Loop** Over Items 是一个循环节点，用于对输入的数组进行逐项处理。

>

> **Loop Over Items** 节点的核心功能：将数组拆分为单个项目，逐一处理！

>

![](img/ef4824e6d5c536938e80839ad032d339.png)

![](img/ccfec3d0b72988c03410eabda2bd84cc.png)

![](img/92ed6428518f77100e8d5ad9238a276b.png)

![](img/d4815e21d345f14b729f725bb885df80.png)

### 6、Split Out

> **Split **Out 是 n8n 中的一个数据分割节点，用于将单个输入项拆分成多个输出项。

>

> Split Out 是将**嵌套数组展开为独立项目**的关键节点，特别适合处理 API 返回的批量数据！

我制作了几个图，供圈友们参考，这样应该更加清晰。

![](img/b83b8aafa454d6bb4c3aa193aed744f2.png)

![](img/21b95c91e332e905f9e91a18fa1f6056.png)

![](img/271eb3d92f8c57d8d812ad44add87f11.png)

![](img/22fc49590a1c5005fb5a41a423ba57d1.png)

![](img/c8993829d2e848019f52117c95590f36.png)

很好，现在跟着雪见一起回顾下整个N8N工作流。

![](img/60badbb4ede51e3c42ad6c7761290699.png)

### 7、Code2

对了，之前那个代码节点用的 JavaScript ，这个雪见采用 python，带着大家一起学习下代码节点。

## **这个代码的作用**

> 这是一个 **数据转换和格式化** 的代码。

### **核心功能**

> 将**抖音视频数据**转换成**飞书多维表格**可以接受的格式

![](img/87966da61dab372f4c148aa2e5c5c679.png)

然后雪见又新增了字段进去，可以参考下面的图片

![](img/bc4b6431d705f738331a3ef45ce6dd9f.png)

完整代码如下：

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

### 8、Bitable:table:record:batchAdd

> Bitable:table:record:batchAdd

>

> 是飞书 n8n 集成中的**批量添加记录**节点，用于向飞书多维表格批量插入数据。

>

## **节点功能**

### **基本作用**

+   向指定的飞书多维表格批量添加记录

+   支持一次性插入多条数据

+   提高数据插入效率，避免单条插入的性能问题

>

> **这个节点是将我们采集**到的抖音视频数据高效批量导入飞书表格的最佳选择！

![](img/608495b3a01adc2713b614578c99409b.png)

![](img/60af4b5e755801bcca72ccddac2e7f93.png)

![](img/40d182dd667f0ee030d09a4ffc65dda8.png)

![](img/b12a93c404723cde74845d3d8777f04a.png)

![](img/283a74033997d4d52b077daf8963c0b8.png)

这里需要去飞书开放平台创建企业自建应用，然后发版，才能拿到 飞书的 App ID 及 App Secret。

并且，还需要配置飞书多维表格的权限，不然抖音视频数据是写不进去的。

这里，雪见就不细讲了，因为破局有很多讲多维表格怎么弄？相信圈友们的学习能力都很强~

如果实在还是不会，欢迎评论区找我。

![](img/64fe93c7d4b7811ee5a9dcc1bec6cece.png)

雪见新建了一个飞书多维表格，里面就3个字段。

1、视频ID

2、视频描述

3、创建时间

![](img/d8f11e3f33646cc33153a62ce507fb1e.png)

**对了，有个特别特别关键的地方，一定要加文**档应用，就是上面我们创建的企业自建应用。

**对了，有个特别特别关键的地方，一定要加文**档应用，就是上面我们创建的企业自建应用。

**对了，有个特别特别关键的地方，一定要加文**档应用，就是上面我们创建的企业自建应用。

![](img/46a7580dee36770a88503daf2ab29c0d.png)

![](img/395771931cf9f7ce559b636844fb081d.png)

![](img/73d9d9461e5a4a1f15792259cc1793b2.png)

# 四、测试 N8N 工作流

## 1）完整工作流

![](img/ffed80bccaf2e08bf79f1dc920494b05.png)

## 2）测试下效果

**雪见再来测试一下：**

![](img/139b0850869d6e3b842d569df12eafd5.png)

卧槽，Nice，大家可以看到，2个博主，各自20个视频，一共40个，都写到雪见的飞书多维表格里面了。

对了，如果要采集某个抖音博主的几百个视频的话，需要改造这个工作流，循环采集，这个大家研究一下就知道怎么弄了。

飞书多维表格链接：[抖音](https://ult16lvzhl.feishu.cn/base/ALjebIbryaa8e5sOPllcZOCAn3b?from=from_copylink)

![](img/8790d93faadc3e27a7b24af8dce5d667.png)

# 五、总结

这个案例算简单的了，雪见玩N8N很久了，总体上感觉比Coze复杂很多。这个案例还有很多可以扩展的东西，比如视频的封面图还有视频下载，现在这个飞书多维表格上存储的都是一些链接，可以直接一键存储为图片甚至是视频。之前雪见用coze实现过，大家自行扩展吧。并且还可以进行视频文案自动提取，仿写二创等等，或者作为自己的一些素材。如果觉得有难度，可以在破局星球里面给雪见点赞催更！到时候我继续加急完善后续~

**对了，里面的代码节点，直接让 AI 帮你写就行了，**大家不要畏难，AI时代，人人都可以编程！

雪见直接提供一个 N8N 代码节点提示词：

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

# 六、关于雪见

![](img/b26d8fd0c55e303e4409c4d038d8dd19.png)

![](img/bd619860ee75d5e9f7619b0e2e5edc3e.png)

![](img/a0525f47255e9e7a10277843dd173717.png)

![](img/140d8f37079c5a98fd7dac33cb1a6a87.png)

![](img/1cc873de596426e0a0e61a3c812abfcf.png)

# 七、感谢破局

感谢破局提供这么好的平台，看到好多朋友都在分享自己的N8N工作流，雪见受益匪浅，越分享越幸运~

先来一个N8N工作流，抛砖引玉~