# 灵感总断档？50K Star开源项目把热点端到我面前

> 作者：后端小肥肠

> 发布时间：2026-04-03 17:45:13

> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/45544418445848828

大家好，我是小肥肠。今天要推荐的工具叫**TrendRadar**，它能把散落在不同平台的热门内容归拢到一处，筛掉不关心的，再主动送到我眼前。前段时间我写的那几篇**Claude主题图文**，选题正是它抓完热点后发给我的：

[PRE0]

## 

做AI知识博主，最怕的就是脑子里突然一片空白。所以我一直想弄一个工具，替我把全网的AI动态盯得死死的。

[PRE1]

我希望它能包办下面四件事：

- 把我关注的几个平台上的热门话题汇总到一处
- 依照我设定的关键词，帮我筛掉不相关的内容
- 请AI出手，做一份简要归纳
- 把整理好的内容，送进我平时常用的通知渠道

---

## 1. 前言

搞AI内容的人大多都有这个烦恼：选题灵感说没就没。我早就有个想法，做一个工具帮我盯着全平台的AI风向。

具体要它包办的事情，我列了个清单：

1. 我感兴趣的几个平台，上面的热门内容要能一并收集
2. 筛掉不关心的，只留下命中我关键词的
3. 内容太杂，让AI帮着梳理归纳
4. 整理好的结果，要能送到我常用的通知渠道

## 2. 搭建热点情报站

### 2.1 TrendRadar 是什么

我原本估摸着，这样的工具从零折腾出来，少说也得一个月。前几天在GitHub上闲逛，我碰见了TrendRadar。下载下来就能跑，我想要的功能它几乎全有。项目已经开源，地址如下：

https://github.com/sansan0/TrendRadar

截至目前，这个项目已经揽下50K Star，介绍写得也很实在。我挨个功能看下来，发现我想要的东西基本都在里面。

它的设计里有几个点让我印象很深：

Gemini_Generated_Image_twqvbetwqvbetwqv.png

- **多平台热点一并汇总**：抖音、知乎、哔哩哔哩热搜、今日头条、百度热搜、微博等都在覆盖范围内
- **RSS也能订阅**：在config.yaml里添上订阅源就行
- **关键词筛选**：只留下你关心的内容
- **AI分析与AI翻译**：推送内容可以译成任意语言，语言不再是障碍。国内热点也好，通过RSS订阅的海外资讯也罢，都能用母语读
- **推送渠道丰富**：企业微信、飞书、钉钉等都支持
- **Docker部署**：一条命令搞定，与本地环境互不干扰
- **数据存放灵活**：留在本地或放到云端都可以

这些功能单独拿出来，都算不上什么新鲜事。可把它们凑到一起，还尽量做得让普通人也能轻松上手，我觉得这件事很有价值。

### 2.2 两种方案怎么选

按使用场景，TrendRadar大致有两种玩法：

| 方案 | 适合谁 | 特点 |
| --- | --- | --- |
| 本地部署 + 任意信息渠道推送 | 想先快速跑通的人（本文的方案） | 部署在自己电脑上，定时抓取热点并推送到飞书、企业微信、钉钉等平台，适合个人使用和前期试水。 |
| 服务器部署 | 想长期稳定运行的人+团队 | 不依赖本地电脑开机，适合长期追踪热点、团队协作，或者接入自己的网站和系统。 |

我的读者里新手不少，所以接下来就以“本地部署 + 飞书推送”为例，直接上手配置。

## 3. 基于本地Docker部署TrendRadar

### 3.1 Win10 安装 Docker Desktop

**第一步：安装WSL 2（Win10版本2004及以上适用）**

Docker Desktop要跑起来，离不开WSL 2，也就是Windows Subsystem for Linux 2，它自带一个完整的Linux内核。先用win+R调出运行窗口，敲入winver查看系统版本，内部版本得在19041以上：

BCM4bUnPWougtoxhNUUcMLNznob.png

接着以管理员身份打开PowerShell，执行：

  wsl --install

装好以后，记得让电脑重启一次。

**第二步：安装Docker Desktop**

动手之前，先确认WSL 2已经装好并处于启用状态。在PowerShell里跑一遍下面的命令就能查看：

wsl --list --verbose

然后去Docker官网，把Windows版的Docker Desktop安装包下载下来。

WbhWb5NEIoTCXSxocLTczzK3nWc.png

双击Docker Desktop Installer.exe，跟着提示一步步装完即可。

如果系统提示要重启，建议照做，好让各个组件都能正常运转。

电脑重启后，打开Docker Desktop。头一回启动会多等一会儿，耐心一点。

UKJubfNBOoaDrrxknxMc2jy0nfe.png

最后，把Docker的镜像源换成国内的地址：

WvYDbBaq5o0W8oxvOsecGK0Sn5O.png

下面这几个都是国内源，不合口味的话，你也可以自行寻觅：

 "registry-mirrors": [

    "https://docker.1panel.live",

    "https://hub.rat.dev",

    "https://docker.chenby.cn",

    "https://docker.m.daocloud.io"

  ]

### 3.2 TrendRadar部署及配置

打开TrendRadar的仓库页面，点一下【Code】，在下拉列表里选【Download ZIP】，让它开始下载。

image.png

压缩包下好后，解压到电脑上任意一个磁盘。我是放在F盘的。

image.png

解压完了先别急着运行。配置文件得先改好，否则十有八九会碰到“容器起来了，消息却一条不发”的尴尬。我要动的地方有三个：config.yaml、.env、ai_interests.txt。

#### 3.2.1 配置 config.yaml

用VS Code或者Notepad++打开项目里的config/config.yaml。

image.png

这个文件乍一看密密麻麻，第一次上手不必全都去碰。先照看以下几处就好：

- app.timezone：时区设置，在国内填Asia/Shanghai
- platforms.sources：决定抓取哪些平台，微博、知乎、抖音、头条之类都可以选
- rss.feeds：RSS订阅源在这里添加。我留的是默认的Hacker News，若你有常看的订阅源，不妨一并加上

image.png

#### 3.2.2 配置 .env

config.yaml之外，还有几个环境变量最好提前填好，它们一般写在.env里。

image.png

- **端口**：默认是8080，我换成了8999
- **飞书机器人webhook URL**：填好之后，TrendRadar每天就会按点把资讯发到群里
- **API Key**：打算用AI分析或AI翻译的话，就需要填上

image.png

  OPENAI_API_KEY=你的Key

  DEEPSEEK_API_KEY=你的Key

  GEMINI_API_KEY=你的Key

- **抓取与推送频率**：我定的是每2小时一次

image.png

image.png

#### 3.2.3 配置 ai_interests.txt

要是觉得单靠关键词过滤还不够，想让AI替你拿主意，判断哪些热点更值得一看，那就去设置config\ai_interests.txt。

image.png

在这个文件里，你用大白话告诉TrendRadar自己平时留意哪些方向，它便会借助AI分析，把更合你口味的内容挑出来，只把这些领域的资讯发给你。

拿我自己来说，关注的方向大致是这些：

我关注AI相关热点，尤其是大模型、AI产品、AI编程、Agent、出海工具、独立开发和自媒体相关内容。

我更关心有传播度、有讨论度、适合拿来写公众号选题的内容。

这类描述直接写进config/ai_interests.txt即可，不必硬凑成一串关键词，像平时说话那样写就行。实在不知如何下笔，可以让本地小龙虾代劳，我就是用workbuddy写的。workbuddy的安装和使用，可参考这篇：别再花钱找人“养虾”了！腾讯版OpenClaw发布，零门槛把AI塞进微信！

image.png

#### 3.2.4 启动容器

三处配置都改妥了，是时候把容器跑起来了。先进入docker目录。

image.png

在文件路径那里键入cmd，调出命令提示符窗口，再输入：docker compose up -d，回车即可启动。

image.png

头一次启动会慢一些，Docker得先把镜像拉下来。等它折腾完，再敲一条命令看看容器运行情况：docker ps。截图里能看到8999端口已经起来了，说明TrendRadar部署成功。

image.png

剩下的就交给飞书机器人，等它按点把热点资讯发过来。

image.png

想直接在网页上浏览聚合好的热点，可以访问：http://localhost:8999/#tab-0。页面里的板块不少，既能按需检索热点，也能拉到最底下，看看AI给出的总结和分析。

image.png

## 4. 结语

写到这里，TrendRadar的本地部署就算跑通了。在我看来，这个项目最妙的地方不止是把多个平台的热点汇到一起，更在于它能无缝嵌入我自己的工作流：收集由它开头，筛选由它接手，结果再被主动送进飞书。从此我刷信息不再是被动的，而是让信息主动找上门来。

如果这次分享对你有所启发，别忘了点赞、在看、转发三连支持一下小肥肠，我们下期见~

image.png