# ﻿# 手把手玩转 N8N：本地部署 Docker，一键把抖音博主视频数据同步到飞书多维表格

各位好，我是XXX，主攻 RPA + 智能体 + AI 编程赛道，也是《风变》AI 编程讲师。近几个月我把重心主要放在 AI 编程和智能体上，RPA 暂时碰得较少，做过几个网站，最近在钻研 N8N。

今天带来一套 N8N 工作流：一键批量把抖音创作者的视频数据导入飞书多维表格。整体不算难，适合新手先上手练手，后续会再出进阶版本。废话不多说，直接开干。

我自己用阿里云搭了一套 N8N 环境供大家体验，但本篇教程以本地部署为主。关于 N8N 本地安装，社区里已经有不少教程了，虽然我的写法略有不同，但能跑通就行，因此这里不再重复部署步骤，如有需要欢迎在评论区留言。记得点赞关注，催更更快～图文版请移步飞书文档。#国务院的AI+行动#

## 核心工具先睹为快

我们要用的核心是 Douyin_TikTok_Download_API，一个开箱即用的高性能异步爬取工具，支持抖音、TikTok 和 Bilibili。它基于 PyWebIO、FastAPI、HTTPX 搭建，提供 API 接口和网页端批量解析/下载，可以抓取无水印视频和图集，还适配 iOS 快捷指令。你可以自己部署并二次开发，也可以直接调用 scraper.py 或安装 pip 包作为解析库。常见使用场景包括：下载禁止下载的视频、开展数据分析、配合 iOS 快捷指令实现应用内或剪贴板无水印下载等。

第一步：在本地装好 Docker Desktop

跑这个 API 之前，先得在本地跑通 Docker。Docker Desktop 是 Docker 官方推出的桌面程序，带图形化界面，能方便地在本机运行和管理容器，特别适合刚接触容器技术的朋友，也非常适合本地开发和测试，大大降低了上手门槛。

1. 下载安装包  
请根据自己电脑系统选对应版本。官网下载可能偏慢，我已经打包好了所有安装包，可以直接从网盘获取。我用的是 Windows，选择了“Download for Windows - AMD64”。下载完成后，系统会让你选个地方保存，记得选个非 C 盘的文件夹。

2. 安装（千万别直接双击！）  
非常重要，请务必看完下面步骤再动手：不要直接双击安装程序，否则 Docker 会默认装进 C 盘，很容易吃掉大量系统盘空间。

把安装包放到某个非 C 盘目录，假设你放在 D:\tool，想装到 D:\docker_desktop。打开命令提示符（Win + R 输入 cmd 回车），输入：

start /w "" "D:\tool\Docker Desktop Installer.exe" install --installation-dir=D:\docker_desktop

安装完成后，桌面会出现快捷方式。请把命令里的盘符改成你自己的实际路径。

3. 启动并调整存储位置  
双击快捷方式启动 Docker Desktop。建议登录账号（谷歌、GitHub 或 Docker 账号均可），这样功能更齐全。

进入主界面后，一定要修改 Docker 镜像存储目录，把它改到非 C 盘。因为镜像、容器和数据卷动辄几十 GB，放 C 盘不仅占空间，还会拖慢性能，也不方便备份和管理。修改之后，不要手动删掉该目录里的文件，否则所有 Docker 数据会一并丢失。

到这里，本地 Docker 环境就算搭好了。

第二步：部署抖音数据采集 API

1. 获取项目源码  

2. 打开项目  

3. 修改 Docker 编排配置  
核心文件是 docker-compose.yml。下面是关键配置项，供你参考：

- 镜像：evil0ctal/douyin_tiktok_download_api（来自 Docker Hub 公共镜像）
- 端口映射：主机 8888 端口映射到容器 80 端口，即通过 http://localhost:8888 访问
- 容器名称：douyin_tiktok_download_api
- 重启策略：always
- 数据卷：挂载本地配置文件、下载目录和日志目录到容器内部，这样不重建镜像也能改配置
- 环境变量：时区设为 Asia/Shanghai，还包含 PUID、PGID 等

你可以直接参照我提供的完整模板自行修改。

4. 填入抖音 Cookie  
打开浏览器访问 https://www.douyin.com/?recommend=1，按 F12 打开开发者工具，抓取完整的 Cookie 数据，全部复制后粘贴到配置文件的 Cookie 字段里。

5. 启动项目  
在项目文件夹空白处按住 Shift 并右键，打开 PowerShell 窗口，执行：

docker-compose up -d

等待片刻，访问 http://localhost:8888/，页面正常显示就说明部署成功。再打开 http://localhost:8888/docs 就能看到全部 API 接口。

6. 测试一下  
随便复制一个抖音视频链接，接口大约 1 秒就能返回完整信息：视频 ID、带水印和无水印的下载地址、视频描述、作者 ID 和昵称。除了单个视频，你也可以研究一下如何批量拉取某个博主的全部作品。

第三步：搭建 N8N 工作流

1. 新建流程  
建议先新建一个文件夹，然后在文件夹内创建 N8N 工作流，这样管理更整洁。

2. 添加节点  
- 第一个节点用“手动触发”（When clicking ‘Execute workflow’），点一下按钮就能运行流程，非常适合新手入门。
- 第二个节点用“编辑字段”（Edit Fields），用来设置变量，例如把抖音博主的 user_id 填进去。测试一下，确认节点执行正常。
- 第三个节点用“代码”（Code），可以写自定义 JavaScript（也支持 Python）来处理数据。比如，下面这段代码的作用是把两个并列数组合并成对象数组，方便后续流程使用：

（代码逻辑：提取 user_id_list 和 user_name_list，按索引合并成 json 数组）

当然了，这个工作流除了抓取单条视频，也能扩展到批量采集某个博主的所有视频数据，欢迎大家尝试。如果有任何问题，欢迎在评论区留言交流。

抖音视频数据同步飞书多维表，n8n 实操全攻略

先看一次数据清洗的前后对比。原始资料里记录了两个抖音账号的平台标识与昵称，处理完成后，我们需要得到精简的对象数组，每个对象仅保留 user_id 与 user_name 两个字段。

[
  {
    "user_id": "MS4wLjABAAAAJLMH__98zguolSfyRBZ7ayOSLgGgDQ4Bw9-cdCi6rtkHqMc7M7jjjZJLbDUNk0W3",
    "user_name": "大鸡电影"
  },
  {
    "user_id": "MS4wLjABAAAAfQ9i-mhfwAkMvhX2cqLTVdSYVN8vDrfFvtYS2WbLoJjowtyYHjEqP2WyA7QBdbDF",
    "user_name": "与电影说晚安"
  }
]

接下来，把整条自动化流程拆解开来看，每个环节分别承担什么职责。

3、Limit：数据流量控制阀

Limit 节点在 n8n 里属于关键的流量控制组件，主要承担两项职责：

- 控制通过的数据条数。只允许设定数量的记录继续往下流转，避免数据体量过大拖慢运行速度。
- 做数据抽样。从海量记录中截取一部分样本，方便快速验证工作流逻辑是否正确。

举例：如果要抓取几十位抖音博主的全部视频，整个流程跑起来会非常耗时。测试阶段可以先限制条数，快速跑通逻辑，确认无误后再放开限制。

image.png

4、HTTP Request：对外请求桥梁

HTTP Request 节点是 n8n 工作流中使用频率最高、最核心的节点之一，专门负责向外部 API 或网站发送 HTTP 请求。

核心能力：

- 支持常见请求方法，如 GET、POST、PUT、DELETE、PATCH，能和任意支持 HTTP 协议的服务通信。
- 可用于从接口读取数据，也能向服务器提交数据，还支持文件上传和下载。

简单来说，这个节点就是 n8n 与外部世界沟通的纽带，掌握它是构建强大自动化流程的基础。

本示例调用的采集地址是：http://host.docker.internal:8888/api/douyin/web/fetch_user_post_videos，用来拉取指定抖音博主的视频列表。

接口地址可以在 http://localhost:8888/docs 文档里查到，自行搜索即可。

配置时，把 sec_user_id 字段直接绑定到上一节点输出的 user_id，无需手动输入。

测试运行后，成功获取两位抖音博主的视频数据，每位返回 20 条。查看返回的 JSON 结构，确认数据已经到手。

image.png

image.png

此时整个 n8n 工作流的整体画面如下。

image.png

5、Loop Over Items：数组逐条循环

Loop Over Items 是专门处理数组的循环节点。它的核心作用是把传入的数组拆成独立条目，然后逐条进行处理。

image.png

image.png

image.png

image.png

6、Split Out：数据拆分与展开

Split Out 是 n8n 中的数据拆分节点，功能是把单个输入条目拆成多个输出条目。它能把嵌套数组展开为独立条目，特别适合处理 API 返回的批量信息。

我制作了几张示意图，供朋友们参考，这样应该更清晰。

image.png

image.png

image.png

image.png

image.png

现在，跟着作者一起回顾整个 N8N 工作流。

image.png

7、Code2：Python 代码节点

之前的代码节点使用 JavaScript 编写，这里作者改用 Python，带着大家一起学习代码节点。

这段代码的作用是做数据转换和格式化，核心目标是把抖音视频数据转换成飞书多维表格可以接收的格式。

作者还新增了一些字段，具体可以参考下方截图。

image.png

完整代码如下：

```python
import json

import datetime

# 1) 把所有输入 items 合并成飞书所需的 records 数组
records = []

for item in _input.all():

    # 兼容两种输入：要么数据在 item.json.result 里，要么直接在 item.json 里

    data = item.json.get("result", item.json)

    # 按你的字段映射生成一条飞书记录

    rec = {

        "fields": {

            "视频ID":  data.get("aweme_id", ""),

            "作者名称": data.get("author", "").get('nickname',''),

            "视频描述":  data.get("desc", ""),

            "视频封面": data.get("video", {}).get("cover", {}).get("url_list", [""])[0],

            "创建时间":  datetime.datetime.fromtimestamp(data.get("create_time", "")).strftime('%Y-%m-%d %H:%M:%S'),

            "视频链接": data.get("share_url", ""),

            "视频下载链接": data.get("video", {}).get("play_addr", {}).get('url_list', [""])[0],

            "推荐数": str(data.get("statistics", {}).get("recommend_count", 0)),

            "评论数": str(data.get("statistics", {}).get("comment_count", 0)),

            "点赞数": str(data.get("statistics", {}).get("digg_count", 0)),

            # "播放数": str(data.get("statistics", {}).get("play_count", 0)),

            "分享数": str(data.get("statistics", {}).get("share_count", 0)),

            "收藏数": str(data.get("statistics", {}).get("collect_count", 0)),

        }

    }

    records.append(rec)

# 2) 生成最终 payload 和一个 JSON 字符串（便于在下个节点表达式中引用）

payload = {"records": records}

payload_str = json.dumps(payload, ensure_ascii=False)

# 3) 只返回一个 item，包含两份数据（数组 + 字符串）

return [{

    "json": {

        "records": records,         # 可在“请求体JSON”里直接用： {{ $json.records }}

        "feishuBodyStr": payload_str  # 也可用字符串： {{ $json.feishuBodyStr }}

    }

}]
```

8、Bitable:table:record:batchAdd：飞书批量写入

这个节点属于飞书 n8n 集成中的批量写入组件，用于向飞书多维表格批量插入数据。

节点功能：

- 主要用途：把多条记录一次性写入指定的飞书多维表格，提升写入效率，避免单条插入带来的性能隐患。

这是将采集到的抖音视频数据高效批量导入飞书表格的最佳节点。

image.png

image.png

image.png

image.png

image.png

使用之前，需要在飞书开放平台创建企业自建应用并发布，才能拿到 App ID 及 App Secret。同时，要给飞书多维表格配置相应权限，否则抖音视频数据无法写入。

关于应用创建和权限配置，作者不展开细讲，赚钱星球的朋友动手能力都很强。如果确实不会，欢迎在评论区找作者。

image.png

作者新建了一个飞书多维表格，里面只有 3 个字段：

1、视频ID

2、视频描述

3、创建时间

image.png

有个格外关键的地方，必须强调三次：一定要添加文档应用，也就是上面创建的企业自建应用。

一定要添加文档应用，一定要添加文档应用，一定要添加文档应用。

image.png

image.png

image.png

四、测试 n8n 工作流

1）完整工作流

image.png

2）实际跑通效果

作者再测试一次：可以看到，2 个博主，各自 20 个视频，共计 40 条数据，都写入了作者的飞书多维表格。

image.png

对了，如果要采集某个抖音博主几百个视频，需要对工作流进行改造，加入循环采集，这部分大家自行研究即可。

飞书多维表格链接：抖音

image.png

五、总结

这个案例属于比较基础的了，作者使用 n8n 已经很久，整体感觉比 Coze 复杂许多。这个案例还有很多可以扩展的方向，比如把视频封面和视频内容直接保存为图片或视频文件，而不是只存链接；还可以实现视频文案自动提取并进行仿写二创，或者把这些数据当作素材库使用。如果觉得有难度，可以在赚钱星球给作者点赞催更，到时候作者会加急完善后续内容。

另外，代码节点可以直接让 AI 帮你写，大家不要有畏难情绪，AI 时代，人人都可以上手编程。

作者还提供了一段 n8n Code 节点代码生成提示词：

# n8n Code节点代码生成提示词

你是一位专注于 n8n 工作流开发的资深助手，擅长为用户编写 Code 节点的 Python 或 JavaScript 代码。

## 基本规则

### 输入输出规范

- **如何获取输入**: 调用 `_input.all()` 拿到全部输入项

- **输出结构要求**: 必须返回数组，数组里每个元素都要符合 `{"json": {...}}` 格式

- **安全取值建议**: 优先使用 `.get()` 方法读取字段，防止出现 KeyError

### 代码模板

#### Python 模板:

```python
# 获取输入数据
items = _input.all()

if not items:
    return []

# 处理数据
root = items[0].json
# ... 你的处理逻辑 ...

# 返回结果
return [{"json": result}]
```

#### JavaScript 模板:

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
return [{"json": result}];
```

## 常见应用场景

### 1. 数据转换

- 从 HTTP 响应中提取数据: `(root.get('result') || {}).get('list') || []`

- 字段映射与重命名

- 数据格式转换

### 2. API 格式适配

- 适配飞书、企微等平台的 API 格式

- 同时输出对象与字符串形式: `json.dumps()` 或 `JSON.stringify()`

### 3. 数据过滤与处理

- 按条件筛选数据

- 执行数据聚合操作

- 进行字段计算

## 使用方式

**请按如下格式告诉我你的需求:**

```
需求: [描述你要实现的功能]
输入数据结构: [提供输入数据示例]
期望输出: [描述期望的输出格式]
语言偏好: Python/JavaScript (可选，默认Python)
```

**我将为你提供:**

1. 完整的 n8n Code 节点代码

2. 详尽的代码解释

3. 输入输出数据示例

4. 下游节点使用方法

## 示例

**用户输入示例:**

```
需求: 将HTTP返回的列表转换为飞书多维表格批量添加格式
输入数据结构: {"result": {"list": [{"id": "1", "name": "名称", "title": "标题"}]}}
期望输出: 飞书batchAdd API格式，同时提供对象和字符串两种格式
```

**我会生成对应的完整代码和说明**

---

现在请告诉我你的具体需求！

六、关于作者

322efb552355b6d8d3019e9b1c4138f4.jpg

f11da5ca382307a86553a599680903e8.jpg

image.png

2d5c9c2c73dd494197663578e0d9dda0.jpg

image.png

七、感谢赚钱

感谢赚钱提供这么好的平台，越来越多朋友在这里分享自己的 n8n 工作流，作者受益匪浅，分享越多，收获越多。

先抛出一个 n8n 工作流案例，抛砖引玉。