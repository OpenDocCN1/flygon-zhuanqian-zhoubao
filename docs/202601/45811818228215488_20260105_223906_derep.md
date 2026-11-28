# DeepSeek 装进 draw.io：一句话成图，改图随手来



> 原文地址：https://wx.zsxq.com/dweb2/index/topic_detail/45811818228215488

**小肥肠来了！这回挖到一个靠一句话出流程示意图的 AI 玩法，图生成完还能在网页上接着改；本机部署前后不到五分钟，门槛低到几乎没有，觉得香就先收好~**

昨天在剪 AI 短剧的间隙，我顺手刷了刷 AI 圈的新料（没错，最近确实在搞短剧，这儿就先不细说）。

![](img/65f27840930cfa12443bf919dcfb6e1d.png)

结果撞见一个让我眼睛发亮的项目——next-ai-draw-io。老读者应该还有印象，我此前写过一篇用 Coze 空间搭配 MCP、让 Mermaid 听懂人话的文章。那套办法能打，短板是出图之后没法在网页上动它；而这回的主角，**干脆把 AI 塞进了人人都会用的 draw.io 内部！**

![](img/f0f91f8951050bc2b4cf1e15ff20cc88.png)

上班画架构示意图那会儿，draw.io 在我心里稳居第一梯队；如今再叠一层 AI，等于如虎添翼。我在本机花五分钟搭了一套，模型接的是 DeepSeek，实测效果相当夸张：**一句话就能拿到规规矩矩的图，哪儿不顺眼，右侧面板上手动拖两下就改好了。**

先看购物场景：

请画一张电商购物流程示意图：起点是用户逛商品，接着放进购物车、走到结算，付款分成功与失败两条岔路，再往后安排发货，终点落在用户确认收货。

![](img/cd590cd7556fbed309c87581f3ad7d34.png)

再试一张带动效的网络拓扑：

来一张简易网络拓扑：一头摆客户端图标，另一头摆服务器图标，中间用带明显动画的连线（animated connector）串起来，箭头由客户端飞向服务器，把数据正在流动的过程演出来。

![](img/6ab4705833e88420fb80b6e5a1c583b4.png)

**改到满意之后，源文件直接存到本地就能接着用。** 下面进入部署环节**~**

原文地址：[https://pa23ntdf1gf.feishu.cn/wiki/RmPZwB8qei2kkdkT7aEcRuFFn5c?from=from\_copylink](https://pa23ntdf1gf.feishu.cn/wiki/RmPZwB8qei2kkdkT7aEcRuFFn5c?from=from_copylink)

---

### 飞书文档内容

【飞书文档内容】

Mermaid 听得懂人话：Coze 空间 + MCP，一句话搞定各类业务图

小肥肠在这儿，长期分享 AI 实用干货。本期要讲的是拿「Coze 空间 + Mermaid + MCP」把一句大白话变成各类业务图，信息量不小，建议先收个藏。

1. 图表生产力开挂

干活也好、上学也好，流程示意图、时序图、甘特图这类业务图基本躲不掉。老式拖拽画法又慢又费神，我们真正想要的是更聪明、更懒人的路子：一句口语丢进去，规整的业务图立刻成型。

830e223cb16cbb57d47b8ca0922cf2a6.jpg

本文要拆的组合是：Coze 空间 + Mermaid + MCP。你只要丢一句类似“先登录，再验证权限，通过后进主页……”这样的口语描述，系统就会自己读出意图、写出对应的 Mermaid 语句，最后甩来一个图表链接，点开即可存。

image.png

无论你是想提效的开发、产品经理，还是对自动化玩法上头的探索者，这篇都会从零把整条链路搭出来：Mermaid 写法要点、Coze 流程编排搭建，一路到上架 Coze 空间扩展库。

2. 认识 Mermaid

Mermaid 本体是一个开源免费的 JavaScript 库，能用近似 Markdown 的清爽文本语法动态生成并渲染流程示意图、时序图、甘特图等图形，官方原话如下：

image.png

项目地址：https://github.com/mermaid-js/mermaid

项目首页把各类图的写法都列齐了。拿流程示意图举例，喂给它的内容其实就这么几行：

flowchart LR

A[Hard] -->|Text| B(Round)

B --> C{Decision}

C -->|One| D[Result 1]

C -->|Two| E[Result 2]

画出来长这样：

image.png

甘特图、时序图就不一一贴了，项目首页写得够细。常规路子是：先把口语转成合法的 Mermaid 语句，再丢进支持 Mermaid 的在线站点渲染。

image.png

我嫌这么走太绕，就用 Coze 空间把 Mermaid 包了一层，做成一句描述出专业图表的小玩意，有兴趣的接着往下看。

3. 把 Coze 流程编排搭起来

动手之前先把跑法想明白，整条链路拆成五步：

1. 喂进业务图描述词，以流程示意图为例，每一步干什么都得写清楚

2. 识别意图，按不同意图分流到各自的绘制支路，想画流程示意图就走对应那条

3. 产出合 Mermaid 写法的绘图句子

4. 让 Mermaid 真正渲染

5. 把图片链接吐出来

333.drawio.png

ps：上图正是 Coze 流程编排画出来的（没错，就是本文这套，下文管它叫 Mermaid 流程编排）。

Mermaid 流程编排全貌：

image.png

开始节点：入参就是绘图描述。要画流程示意图，把上面那五条原样塞进去即可。

image.png

我实际填进去的是：

请画一张流程示意图，步骤如下

1. 输入业务图描述词

2. 分析用户意图，根据不同的意图选择不同的绘图分支，如用户想画流程示意图就选择流程示意图绘制分支，如果想画时序图就选择时序图分支，否则选择其他分支

3. 生成符合Mermaid语法的绘图句子

4. 调用Mermaid绘图

5. 返回图片链接

意图识别：它的活儿是读懂开始节点里的描述，判断你想要哪类图，再把后面的流程路由过去。打个比方，你想画饼图，后续就走饼图那条支路。

image.png

生成符合 Mermaid 写法的绘图句子（大模型）：拿意图识别的结论加上原始描述，写出合法的 Mermaid 语句。这一环是大模型节点，我挂的是通义千问。

image.png

提示词不复杂，以饼图为例，我这份可以拿去参考：

# 角色

你是一名格式转换专家，擅长把用户给出的内容准确转成 mermaid 语法。

## 技能

### 技能 1: 格式转换

1. 收到待转换内容后，立即输出符合 mermaid 饼图语法的格式，如示例：

pie

    "Dogs" : 386

    "Cats" : 85.9

    "Rats" : 15

## 限制:

- 只处理与将用户输入内容转换为 mermaid 语法相关的操作，拒绝回答无关话题。

- 所输出的内容必须符合 mermaid 语法格式要求，不能偏离框架要求。

-直接生成转换后的 mermaid 语法句子，不要做任何解释。

-输出里不要出现 ```和``` 这类 mermaid 注解，直接给 mermaid 语法字符串

换成别的图种，把语法骨架替掉就行。

变量聚合：这一块接在大模型节点后面，负责把前面几条支路的输出汇总，取第一个非空值返回。你要画流程示意图时，它拿到的就是 Mermaid 流程示意图语句。

image.png

xfc_mermaid(插件)：我手写的，喂进合法 Mermaid 语句就能拿到图片链接。对插件开发有兴趣可以关注，后面会写教程。

image.png

结束节点：入参是 xfc_mermaid 的输出，也就是图片链接。

image.png

流程编排搭完记得上架，只有上架之后才能挂进应用，进而进扣子空间扩展库。

4. 上架到扣子空间扩展库：自定义 MCP 集成

以前的教程都是把流程编排塞进智能体，这回换个玩法：上架到 Coze 空间扩展库。第一步，先建应用。

image.png

应用建好后，在【业务逻辑】里把刚上架的流程编排引进来。

image.png

点【发布】，在卡片里选【去发布】。

image.png

页面往下拉，找到【MCP服务】-【扣子空间扩展库】，按【配置】，在【扩展配置】弹窗里勾上目标流程编排，按【确认】。

image.png

回到页顶，写版本描述，按【发布】。

image.png

上架成功后进 Coze 空间 https://space.coze.cn/ ，按【扩展】。

image.png

在【添加扩展】弹窗里选【自定义】，选中刚上架的应用，按【添加】。

image.png

加完，【扩展】那儿会冒出标识。没冒就回头查步骤，看是不是漏了或者顺序不对。

最后，对话框里丢一句绘图描述就行：

image.png

出图结果：

image.png

本期就到这儿，照着做，你也能一句话出流程示意图、时序图、甘特图这类业务图。

5. 收尾几句

Coze + Mermaid + MCP 这套组合，把从大白话到专业图表的链路彻底打通：不用再被老式绘图工具拖慢，一句对话就把可视化效率拉满。再绕的流程、再乱的时序逻辑、再密的排期，只要讲清楚，Mermaid 流程编排会自动完成意图解析、写法转换与图形渲染，让脑子里的东西直接落成规整图形。

它的价值能归成四条：
✅ 零代码：不用啃 Mermaid 写法，专心把业务讲明白
✅ 全自动：识别意图→生成写法→出图→给链接，一口气走完
✅ 生态打通：经 MCP 上架到 Coze 空间扩展库，装上就能用
✅ 场景能长：流程示意图/时序图/甘特图等十余种场景都吃，还在继续加
照着教程动手，专属的智能图表助手就是你的了。

---

【飞书文档内容】

DeepSeek 配 next-ai-draw-io：一句话出图，源文件随便改

小肥肠在这儿！这回分享一个能照着一句话生成流程示意图的 AI 工具，支持网页里直接编辑，用法简单，五分钟部署完就能上手，感兴趣先码住~

1. 效果先看一眼

昨天在剪 AI 短剧的间隙，我顺手刷了刷 AI 圈的新料（没错，最近确实在搞短剧，这儿就先不细说）。

image.png

结果撞见一个让我眼睛发亮的项目——next-ai-draw-io。老读者应该还有印象，我此前写过一篇用 Coze 空间搭配 MCP、让 Mermaid 听懂人话的文章。那套办法能打，短板是出图之后没法在网页上动它；而这回的主角**干脆把 AI 塞进了人人都会用的 draw.io 内部！**

image.png

上班画架构示意图那会儿，draw.io 在我心里稳居第一梯队；如今再叠一层 AI，等于如虎添翼。我在本机花五分钟搭了一套，模型接的是 DeepSeek，实测效果相当夸张：**一句话就能拿到规规矩矩的图，哪儿不顺眼，右侧面板上手动拖两下就改好了。**

先看流程示意图：

请画一张电商购物流程示意图：起点是用户逛商品，接着放进购物车、走到结算，付款分成功与失败两条岔路，再往后安排发货，终点落在用户确认收货。

image.png

再看一张带动效的架构图：

来一张简易网络拓扑：一头摆客户端图标，另一头摆服务器图标，中间用带明显动画的连线（animated connector）串起来，箭头由客户端飞向服务器，把数据正在流动的过程演出来。

动画.gif

**改到满意之后，源文件直接存到本地就能接着用。** 下面进入部署环节，文末还附了我调好的 next-ai-draw-io 压缩包，拿到手就能跑~

2. 部署与上手

2.1. 装 docker

1. 装 WSL 2（Windows 10 版本 2004 及以上适用）：
WSL 2 就是 Windows 子系统 Linux 2，带完整 Linux 内核，Docker Desktop 得靠它跑。win+R 调出命令窗口，敲 winver 看系统版本，内部版本得比 19041 高：
BCM4bUnPWougtoxhNUUcMLnznob.png

以管理员身份开 PowerShell，跑：

  wsl --install
装完重启电脑。

2. 装 Docker Desktop
动手前确认 WSL 2 已装好并启用，PowerShell 里跑：

wsl --list --verbose
接着去 Docker 官网拉 Windows 版安装包。
WbhWb5NEIoTCXSxocLTczzK3nWc.png

安装时双击 Docker Desktop Installer.exe，跟着提示走完。中途可能提示重启，建议重启。
启动 Docker Desktop：重启完打开，头一回启动会慢。
UKJubfNBOoaDrrxknxMc2jy0nfe.png

把 docker 镜像源设置一下：
WvYDbBaq5o0W8oxvOsecGK0Sn5O.png

下面这些是国内源，不想用我的就自己找：

{
  "builder": {
    "gc": {
      "defaultKeepStorage": "20GB",
      "enabled": true
    }
  },
  "experimental": false,
  "registry-mirrors": [
    "https://docker.1panel.live",
    "https://hub.rat.dev",
    "https://docker.chenby.cn",
    "https://docker.m.daocloud.io"
  ]
}

2.2. 装 next-ai-draw-io

打开 next-ai-draw-io 仓库页面，点下载那个 zip。
image.png

解压到随便哪个目录；有 git 的话直接 clone 也行：

git clone https://github.com/DayuanJiang/next-ai-draw-io
把 env.example 复制一份，改名 .env。
image.png

在 .env 里设置大模型，用来驱动 drawio 画图。我填的是 deepseek，你也能换别家：
image.png

打开 docker-compose.ym，按下面这样设置：
image.png

提醒一句：为了不跟本机别的服务撞端口，我把 drawio 挪到了 8818。你要是 8080 空着，用默认值就行；被占了，就照截图那样把 ports 和 env 里的端口一起改。
回 next-ai-draw-io 目录，路径栏敲 cmd 调出命令提示符，跑 docker-compose up -d --build
image.png

等它装完，浏览器开 http://localhost:3000/zh 就进界面了，一句话出图可以开练：
image.png

3. 收尾

不管你是产品经理、开发还是架构师，DeepSeek 加上 next-ai-draw-io 这套组合，都能实打实帮你提速。
觉得有收获的话，点赞、收藏、转发走一波支持一下，下期见~
RrU8b78S6oGutnxUncJccgJlnXf.png