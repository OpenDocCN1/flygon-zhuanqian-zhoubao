# 免费从0到1搭建公众号监控雷达：workbuddy+wewe-rss + 飞书多维表格 + 群消息推送

> 来源：[https://a0e3bazi4ho.feishu.cn/docx/NFo1dk4GkoDwfyx2j4Cc9UNznje](https://a0e3bazi4ho.feishu.cn/docx/NFo1dk4GkoDwfyx2j4Cc9UNznje)

大家好，我是子奕。

目前主要专注智能体提效和公众号变现。也是机械工业出版社《DeepSeek超简单入门》作者。

## 写在前面：为什么要搭这套东西

不知道你有没有这样的经历：

+   关注了十几个甚至几十个公众号，每天早上打开微信，消息列表里红点点一片，根本不知道哪篇值得看。

+   想看某几个对标账号最近写了什么，只能一个个点进去翻历史文章，翻到手酸。

+   公司让做竞品监控，老板一句「你每天把行业大号的文章整理一下」，你就得手动复制标题、链接、正文，粘到 Excel 里，一搞就是半小时。

所以就把它自动化了。

这套系统搭好之后，我每天10 点会收到一条飞书群消息，告诉我昨天监控的公众号更新了哪些文章、大概讲了什么、有没有值得关注的热点。所有文章的标题、发布时间、链接、正文都自动进了飞书多维表格，我想回看、筛选、搜索都很方便。

让机器干它该干的，把人的时间省出来干点更有价值的事。

## 一、我们要搭什么

整套系统其实就三块：

1.  **wewe-rss**：盯微信公众号的那个「眼睛」。它通过微信读书账号登录，每隔一段时间去拉公众号的文章。

1.  **Python 同步脚本**：每天跑一次，把 wewe-rss 里「昨天」的文章捞出来，补正文、生成 Excel/CSV，再同步到飞书多维表格。

1.  **飞书群消息脚本**：同步完之后，给飞书群发条消息，告诉你今天抓了几篇、有没有失败。

数据这样流动：

```
微信公众号 ──&gt; wewe-rss（本地 3000 端口）
                   │
                   ▼
        Python 同步脚本（每日 08:00 运行）
                   │
       ┌──────────┼──────────┐
       ▼          ▼          ▼
   本地 Excel   本地 CSV    飞书多维表格
                              │
                              ▼
                        飞书群消息推送
```

### 1.1 WorkBuddy 在整个系统里扮演什么角色

整套自动化拆分开有 RSS 采集、脚本处理、飞书存储、消息提醒多个独立环节，各工具单独使用时没法自动衔接、统一管控，WorkBuddy 就是整套流程的 “总管家”，把所有零散工具整合调度起来，具体能干这些事：

+   统一管理定时任务：不用再去 Windows 计划任务里一层层点菜单设置，直接在 WorkBuddy 里填好执行时间、目标脚本和运行文件夹就行。

+   自动带入隐私配置：飞书各类密钥、表格 ID 这类敏感信息统一存成环境变量，运行脚本时工具会自动带入，不用把私密信息写死在代码里。

+   集中查看执行记录：脚本运行成功还是报错，直接在自动化记录页面就能查到，不用到处翻系统日志排查问题。

+   打通各类工具联动：不仅能运行 Python 脚本，还能调用 Docker、飞书命令工具，也能自动生成 Obsidian 笔记。后续想搭建 “抓取内容→同步表格→推送群消息→自动生成日报” 全链路流程，都能靠它一站式编排。

+   流程打包复用：一套自动化流程调试完成后，可打包成专属 Skill 模板。更换设备或者给他人部署时，直接导入模板即可使用，不用重复从零配置。

简单概括：wewe-rss 负责抓取素材，Python 脚本负责清洗、转发数据，飞书用来存储和查看内容，群消息实现推送提醒，而 WorkBuddy 作为核心调度工具，串联起全部环节，实现整套流程全自动定时运行。

## 二、前置准备

### 2.1 需要提前准备好

### 2.2 安装 WorkBuddy 并接入飞书连接器

1.  下载 WorkBuddy 客户端并安装。

1.  打开 WorkBuddy，进入「连接器」页面。

1.  找到「飞书」连接器，点击「授权」。

1.  用飞书扫码登录，授权 WorkBuddy 访问你的飞书账号。

1.  授权成功后，WorkBuddy 会自动安装 lark-cli 等命令行工具，后面解析飞书表格 URL、同步记录都会用到。

![](img/f52c0ec166ccc3958f34701be3bf4e68.png)

**接入飞书连接器之后有啥好处？**

+   你可以直接在 WorkBuddy 里用大白话跟它说「把这篇文章同步到飞书多维表格」，它会自动帮你调用 lark-cli。

+   飞书表格的 base_token、table_id 可以通过 lark-cli base +url-resolve 命令一键解析，不用手动去找。

+   自动化任务里可以直接用 WorkBuddy 的 Python 环境，不用自己配虚拟环境。

> ⚠️ 注意：WorkBuddy 的飞书连接器授权的是当前登录的飞书账号。如果你同时有飞书个人版和企业版，确保授权的是你想用来存表格的那个账号。

---

注：如果不想自己一步步操作，可以借助workbuddy来自动化操作，下载下面的文件，发给workbuddy即可，workbuddy会引导你一步步完成。

如果想了解更多细节，可继续查看后面的部分。

> 过程中遇到问题，也可以发给workbuddy来解决。

>

> 每个人的电脑环境，路径不同。遇到问题，可以直接问WorkBuddy，让它去解决

>

> 必要的时候需要切换成“完全访问权限”，让它能够直接执行命令

>

> 如果想更改飞书群推送消息的格式，也可以让Workbuddy修改

![](img/adcbdbaff7941757d6d075cc55f708d1.png)

可下载版本 [wewe-rss 公众号监控雷达 — WorkBuddy 执行手册](https://a0e3bazi4ho.feishu.cn/wiki/EIb1wGipPiG3jzkwTQacfUPAnvw?fromScene=spaceOverview)

![](img/92994acd3eaf89297efd63248f3794de.png)

[wechat-rss-radar-SKILL.md](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/B3IabAPBSoHVDtxe1aPcNwhlnmc)

### 2.3 关于安装路径的一点小建议

我习惯把安装目录和项目目录分开，尽量不往 C 盘塞东西：

+   安装包放：D:\tool

+   安装目录放：D:\installlist

+   项目目录放：F:\workbuddy_file\<日期>\wewe-rss

你可以按自己的习惯来，但建议项目目录和 Docker 数据卷放在同一个盘，这样以后备份和迁移都会方便很多。

**为啥要特别强调路径这件事？**

因为 Docker 的 volumes 映射会把容器里的数据落到本机硬盘上。如果项目目录在 D 盘，Docker 数据却写到了 C 盘，一旦系统重装，数据很容易丢。统一放在 D 盘或 F 盘，要备份的时候只要复制整个项目文件夹就行了。

### 2.4 安装 Docker Desktop

1.  去 Docker 官网下载 Windows 版安装包(https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe)。

1.  安装时勾选 Use WSL 2 instead of Hyper-V。

1.  安装完成后重启电脑。

1.  打开 Docker Desktop，第一次启动会比较慢，等左下角状态变成绿色小鲸鱼就可以了。

![](img/b2291aa7c19da7490269eef1f930ca76.png)

[Docker Desktop Installer.exe](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WsGkbYZOeohLOAxDJibcI2hFnbh)

> WSL2 是 Windows 的 Linux 子系统，Docker Desktop 通过它来运行 Linux 容器。安装过程中 Docker 可能会提示你安装 WSL2 内核更新包，按提示下载安装就好。装完之后，打开 PowerShell 输入 wsl -l -v，能看到 docker-desktop 和 docker-desktop-data 两个发行版就说明成功了。

### 2.5 设置 Docker Desktop 开机自启

这样以后重启电脑，wewe-rss 会自动跟着跑起来，不用每次手动启动。

1.  打开 Docker Desktop 设置 → General。

1.  找到 **S**tart Docker Desktop when you sign in to your computer，勾选上。

![](img/d8ac11b8b4b7960d15b1761786e1b853.png)

或者在配置文件里改（可选）：

```
{
  &quot;AutoStart&quot;: true
}
```

配置文件路径一般在：

```
%APPDATA%\Docker\settings-store.json
```

> ⚠️ 注意 ：如果你手动执行过 docker compose down 或 docker stop wewe-rss，那即使 Docker 设了开机自启，这个容器也不会自动恢复，需要重新执行一次 docker compose up -d。

## 三、部署 wewe-rss

### 3.1 创建项目目录

在你想放项目的地方新建一个文件夹 wewe-rss，比如：<你的项目目录>/wewe-rss

我实际用的是：

```
F:\workbuddy_file\2026-06-26-15-07-39\wewe-rss
```

你可以改成自己的路径。

**小建议**：目录名最好不要用中文，也尽量不要带空格，避免后面在命令行操作时出问题。比如用 wewe-rss 就比用 微信公众号监控 稳妥得多。

### 3.2 创建 docker-compose.local.yml

在项目目录下新建一个文件，叫 docker-compose.local.yml，内容如下：

```
version: &#x27;3.9&#x27;

services:
  app:
    image: cooderl/wewe-rss-sqlite:latest
    container_name: wewe-rss
    ports:
      - 3000:4000
    environment:
      - DATABASE_TYPE=sqlite
      - AUTH_CODE=123567
      - FEED_MODE=fulltext
      - ENABLE_CLEAN_HTML=true
      - TZ=Asia/Shanghai
      - CRON_EXPRESSION=30 10 * * *
      - UPDATE_DELAY_TIME=120
      - MAX_REQUEST_PER_MINUTE=30
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

逐行解释一下每句话：

+   image: cooderl/wewe-rss-sqlite:latest：使用 SQLite 版本的 wewe-rss 镜像，不需要额外装 MySQL/PostgreSQL，省事。

+   ports: - 3000:4000：把容器里的 4000 端口映射到本机的 3000 端口，这样你访问 http://localhost:3000 就能打开 wewe-rss。

+   AUTH_CODE=123567：wewe-rss 后台的授权码，登录后台时会用到。你可以改成自己喜欢的任意数字。

+   F**EED_MO**DE=fulltext：这一行很关键。开启全文模式后，RSS feed 里会包含文章正文的 HTML，我们后面的 Python 脚本才能直接拿到正文，不用单独去抓文章页面。

+   ENABLE_CLEAN_HTML=true：让 wewe-rss 清理一下正文 HTML，去掉一些乱七八糟的样式，拿到的结果会更干净。

+   volumes: - ./data:/app/data：把容器里的数据库持久化到本机的 ./data 文件夹，这样即使容器被删了，数据也不会丢。

+   restart: unless-stopped：只要容器不是被你手动停掉的，Docker 重启后它会自动启动，不用每次手动拉起来。

### 3.3 启动 wewe-rss

在项目目录下打开终端（Git Bash、PowerShell、CMD 都可以），执行：

```
docker compose -f docker-compose.local.yml up -d
```

第一次启动会下载镜像，耐心等一会儿。看到类似 Container wewe-rss Started 就是成功了。

**这条命令：**

+   docker compose：Docker 的编排命令，用来管理多容器应用。

+   -f docker-compose.local.yml：指定使用哪个配置文件。如果你的文件名就是 docker-compose.yml，可以不写 -f。

+   up -d：启动服务并在后台运行（daemon 模式），这样关掉终端容器也还在。

### 3.4 验证服务是否启动

打开浏览器，访问：

```
http://localhost:3000/dash
```

如果看到登录页面，说明服务已经跑起来了。

![](img/91f8f6411ab133dd102a558853c2de47.png)

首次登录需要输入授权码，就是你在 docker-compose.local.yml 里设置的 AUTH_CODE，默认是：

```
123567
```

输入后就能进入后台了。

**验证容器状态的命令：**

```
docker ps
```

看到 wewe-rss 状态是 Up 就是正常。如果状态是 Exited，说明容器退出了，可以用 docker logs wewe-rss 查看是啥原因报的错。

> ⚠️ 注意 ：如果打不开 localhost:3000，先检查 Docker Desktop 是否在运行，再执行 docker ps 看看 wewe-rss 容器是不是 Up 状态。

> ⚠️ 注意 ：如果端口 3000 被其他程序占用了，可以把 docker-compose.local.yml 里的 3000:4000 改成 8080:4000，然后用 http://localhost:8080/dash 访问。

> wewe-rss 的容器名是 wewe-rss，数据库文件在 ./data/wewe-rss.db。即使容器被删除，只要 data 文件夹还在，重新执行 docker compose up -d 就能把数据恢复回来。

---

## 四、登录微信读书并添加公众号

### 4.1 进入账号管理页面

登录 wewe-rss 后台后，点击左侧菜单的「账号管理」，或者直接在浏览器访问：

```
http://localhost:3000/dash/accounts
```

![](img/56051400cf4fde53e7860d5f1eeeb39b.png)

### 4.2 添加微信读书账号

1.  点击「添加账号」按钮。

1.  会弹出一个二维码。

1.  用微信扫一扫，授权登录。

> ⚠️ 注意 ：微信读书账号的登录态没有固定的过期时间，一般是几天左右。如果你发现文章不更新了，就回到这个页面重新扫个码登录。

> wewe-rss 是通过微信读书账号来间接获取公众号文章的。微信读书和微信公众号是互通的，你在微信读书里能订阅的公众号，wewe-rss 就能帮你监控。所以扫码时一定要用能正常登录微信读书的那个微信号。

### 4.3 添加公众号

1.  账号添加成功后，点击左侧菜单「订阅源」。

1.  点击「添加」。

1.  输入你想监控的公众号名称，或者直接把一篇公众号文章链接贴进去。

1.  系统会自动识别出公众号，点击确认添加。

![](img/29df1f38866d412652d0be2d731c8658.png)

添加成功后，wewe-rss 会开始抓这个公众号的历史文章。等几分钟刷新页面，就能看到文章列表了。

> ⚠️ 注意 ：wewe-rss 抓文章需要一点时间，刚添加完别急着跑同步脚本，先等 5–10 分钟，确认后台有文章了再说，不要 频繁点击刷新。

---

## 五、创建 Python 虚拟环境并安装依赖

### 5.1 创建虚拟环境

建议在项目目录下创建一个虚拟环境，不要把包装到系统 Python 里，避免把系统环境搞乱。

在项目目录下执行：

```
python -m venv .venv
```

**虚拟环境是什么？**

简单说，虚拟环境就是 Python 的一个独立小房间，你在里面安装的库不会影响到系统 Python 或其他项目。比如项目 A 需要 requests 2.28，项目 B 需要 requests 2.20，有了虚拟环境就不会冲突，各用各的，互不干扰。

### 5.2 激活虚拟环境

Windows PowerShell：

```
.venv\Scripts\Activate.ps1
```

Windows CMD：

```
.venv\Scripts\activate.bat
```

Git Bash：

```
source .venv/Scripts/activate
```

激活后，命令行前面会出现 (.venv) 字样，说明你已经进入这个独立小房间了。

**激活失败的常见原因：**

+   PowerShell 执行策略限制：如果提示「无法加载脚本」，先执行 Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser，然后重新激活。

+   路径包含中文或空格：建议项目目录用英文路径，能避掉很多莫名其妙的问题。

### 5.3 安装依赖

激活虚拟环境后，安装下面这几个包：

```
pip install pandas requests beautifulsoup4 openpyxl lxml
```

这几个包分别干啥的：

+   pandas：处理 Excel/CSV 的读写。

+   requests：请求 wewe-rss 的本地接口和飞书 API。

+   beautifulsoup4 + lxml：把文章 HTML 解析成纯文本。

+   openpyxl：写 Excel 文件。

> ⚠️ 注意 ：如果 pip 安装很慢，可以换国内镜像源，比如清华源：

```
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pandas requests beautifulsoup4 openpyxl lxml
```

> 补充一下：如果你使用 WorkBuddy 的 Python 环境，这些包可能已经预装好了。你可以执行 python -c "import pandas, requests, bs4, openpyxl, lxml" 验证一下，没有报错就说明已经装好了，不用重复装。

---

## 六、创建飞书多维表格

### 6.1 新建多维表格

1.  打开飞书，进入「多维表格」。

1.  新建一个表格，可以命名为「公众号文章选题库」。

1.  把默认的字段删掉，按下面这张表创建字段：

可以在飞书多维表格，输入需求，就会快速搭建多维表格

![](img/ba3e829286ab1ba67bb2f3d33f3a0c64.png)

![](img/7d2d8ba5472fc7cd1143039ce33b173f.png)

> ⚠️ 注意 ：字段名必须和脚本里写的一致，尤其是「文章ID」「公众号」「标题」「发布时间」「封面图」「文章链接」「正文文本」「抓取时间」「更新时间」。如果名字对不上，同步的时候会报错。

**字段类型设置的小细节：**

+   **文章ID**：文本类型，不要设成数字，因为微信文章 ID 可能是带字母或特殊字符的字符串。

+   发布时间 / 抓取时间 / 更新时间：都选「日期时间」类型，这样飞书能按时间排序和筛选，后面查起来方便。

+   **封面图 / 文章链接**：超链接，这样点击就能直接打开链接。

+   **正文文本**：文本类型即可。注意飞书文本字段有字数上限（约 5 万字符），如果文章特别长，会被截断。不过完整正文我们保留在本地 CSV/SQLite 中了，不影响。

### 6.2 获取表格的 base_token 和 table_id

同步脚本需要两个参数：base_token 和 table_id。

**方法一：通过 lark-cli 解析 URL（推荐**，需要 WorkBuddy 飞书连接器）

如果你已经装了 WorkBuddy 并且接入了飞书连接器，可以直接执行：

```
lark-cli base +url-resolve --url &quot;&lt;你的飞书表格URL&gt;&quot; --as user
```

会返回类似：

```
{
  &quot;base_token&quot;: &quot;Jymfb8GFxaubydsLcgicQnOdnCe&quot;,
  &quot;table_id&quot;: &quot;tblXCfGNUH8if6pC&quot;
}
```

**方法二：手动从 URL 里看**

飞书多维表格的 URL 长这样：

```
https://a0e3bazi4ho.feishu.cn/wiki/YewUwZw3xi9gOAkXLVOcf97Dnrh?table=tblXCfGNUH8if6pC&amp;view=vew5AW58lU
```

+   table= 后面那串就是 table_id。

+   base_token 需要点浏览器地址栏上方或者通过飞书开发者工具查看，不直接显示在 URL 里。

[配图：飞书表格 URL 中 table_id 的位置标注]

把这两个值记下来，后面要写进脚本里。

> base_token 是飞书多维表格的标识，相当于表格的「身份证」。table_id 是表格里某一张子表的标识。一个多维表格文件里可以有多个子表，所以同步时一定要确认 table_id 对应的是你想要写入的那张子表。

> 怎么查看 base_token：在飞书网页版打开多维表格，按 F12 打开开发者工具，切换到 Network 标签，刷新页面，找一个以 bitable/v1/ 开头的请求，在请求 URL 里能看到 base_token 参数。或者直接在 WorkBuddy 里用 lark-cli base +url-resolve 命令解析，最省事。

---

## 七、配置 Python 同步脚本

这一章会把 Python 同步脚本从头到脚配好。你需要做四件事：创建目录、复制脚本、填写 .env 配置文件、安装依赖，最后跑一遍测试。

### 7.1 创建 scripts 目录和 .env 文件

打开终端，进入你的项目目录，然后创建 scripts 文件夹：

```
cd &lt;你的项目目录&gt;/wewe-rss
mkdir scripts
```

项目目录结构会变成这样：

```
wewe-rss/
├── data/                        # wewe-rss 数据库（容器自动创建）
├── docker-compose.local.yml
├── scripts/                     # 本章节创建的 Python 脚本放这里
└── topic-lib/                   # 脚本运行后生成的本地选题库（自动创建）
```

然后在项目根目录创建一个空文件 .env，后面会把所有敏感配置写进去：

```
type nul &gt; .env
```

> .env 文件里会放 base_token、table_id、chat_id 这些敏感信息。

### 7.2 创建 build_topic_lib.py

在 scripts 目录下新建 build_topic_lib.py，完整内容如下。你可以直接复制进去：

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
&quot;&quot;&quot;
build_topic_lib.py

增量抓取 wewe-rss 监控公众号的昨日文章，补充正文文本，
保存到本地 SQLite 并导出 Excel/CSV 备份，同时同步到飞书多维表格。

设计约束：
- 每日运行一次（推荐 08:00）
- 只处理每个公众号“昨天”发布的文章
- 只使用 wewe-rss 已有 RSS 数据，不再访问微信文章页
- 按文章 ID 在飞书多维表格中更新或插入

通用版配置：
- 所有配置优先从环境变量读取
- 若环境变量不存在，从脚本所在目录的 .env 文件读取
- 必填项缺失时会在启动时报错并提示
&quot;&quot;&quot;

import json
import logging
import os
import platform
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# 确保 Windows 终端下 stderr 输出中文不乱码
if hasattr(sys.stderr, &quot;reconfigure&quot;):
    sys.stderr.reconfigure(encoding=&quot;utf-8&quot;)

# -----------------------------------------------------------------------------
# 配置加载：环境变量 &gt; .env 文件
# -----------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / &quot;.env&quot;


def _load_dotenv(env_path: Path) -&gt; None:
    &quot;&quot;&quot;简单解析 KEY=VALUE 形式的 .env 文件，不覆盖已存在的环境变量。&quot;&quot;&quot;
    if not env_path.exists():
        return
    with open(env_path, encoding=&quot;utf-8&quot;) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(&quot;#&quot;):
                continue
            if &quot;=&quot; not in line:
                continue
            key, value = line.split(&quot;=&quot;, 1)
            key = key.strip()
            value = value.strip().strip(&#x27;&quot;&#x27;).strip(&quot;&#x27;&quot;)
            if key and key not in os.environ:
                os.environ[key] = value


_load_dotenv(ENV_FILE)


# -----------------------------------------------------------------------------
# 配置读取与校验
# -----------------------------------------------------------------------------
def _require_env(name: str, hint: str = &quot;&quot;) -&gt; str:
    value = os.environ.get(name, &quot;&quot;).strip()
    if not value:
        msg = f&quot;缺少必要配置: {name}&quot;
        if hint:
            msg += f&quot;\n提示: {hint}&quot;
        msg += f&quot;\n请在环境变量或 {ENV_FILE} 中设置。&quot;
        raise SystemExit(msg)
    return value


WWE_RSS_BASE = os.environ.get(&quot;WWE_RSS_BASE&quot;, &quot;http://localhost:3000&quot;).rstrip(&quot;/&quot;)
FEISHU_BASE_URL = _require_env(
    &quot;FEISHU_BASE_URL&quot;,
    &quot;飞书多维表格完整 URL，例如 https://xxx.feishu.cn/wiki/YYY?table=tblZZZ&amp;view=vewWWW&quot;,
)
FEISHU_BASE_TOKEN = _require_env(
    &quot;FEISHU_BASE_TOKEN&quot;,
    &quot;base_token 可通过 lark-cli wiki +node-get --node-token &lt;url&gt; 获取 obj_token&quot;,
)
FEISHU_TABLE_ID = _require_env(
    &quot;FEISHU_TABLE_ID&quot;,
    &quot;URL 中 table= 后面的值，例如 tblXXXXXXXXXXXXXX&quot;,
)
FEISHU_VIEW_ID = os.environ.get(&quot;FEISHU_VIEW_ID&quot;, &quot;&quot;)

FEISHU_TEXT_MAX_LENGTH = int(os.environ.get(&quot;FEISHU_TEXT_MAX_LENGTH&quot;, &quot;50000&quot;))
LARK_CLI_PATH = os.environ.get(&quot;LARK_CLI_PATH&quot;, &quot;&quot;)

TIMEZONE = &quot;Asia/Shanghai&quot;
REQUEST_TIMEOUT = (10, 90)  # (connect, read)

logging.basicConfig(
    level=logging.INFO,
    format=&quot;%(asctime)s [%(levelname)s] %(message)s&quot;,
    datefmt=&quot;%Y-%m-%d %H:%M:%S&quot;,
)
logger = logging.getLogger(&quot;topic_lib&quot;)

# 路径配置（全部放在 wewe-rss 项目目录，避免中文路径和 C 盘问题）
WW_DB_PATH = BASE_DIR / &quot;data&quot; / &quot;wewe-rss.db&quot;
LIB_DIR = BASE_DIR / &quot;topic-lib&quot;
LIB_DB_PATH = LIB_DIR / &quot;topic_library.db&quot;
EXCEL_PATH = LIB_DIR / &quot;topic_library.xlsx&quot;
CSV_PATH = LIB_DIR / &quot;topic_library.csv&quot;
BACKUP_DIR = LIB_DIR / &quot;backups&quot;

# -----------------------------------------------------------------------------
# HTTP 会话：带重试（用于请求 wewe-rss 本地服务）
# -----------------------------------------------------------------------------
def _make_session() -&gt; requests.Session:
    session = requests.Session()
    session.headers.update(
        {
            &quot;User-Agent&quot;: (
                &quot;Mozilla/5.0 (Windows NT 10.0; Win64; x64) &quot;
                &quot;AppleWebKit/537.36 (KHTML, like Gecko) &quot;
                &quot;Chrome/126.0.0.0 Safari/537.36&quot;
            ),
            &quot;Accept&quot;: &quot;text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8&quot;,
            &quot;Accept-Language&quot;: &quot;zh-CN,zh;q=0.9,en;q=0.8&quot;,
        }
    )
    retries = Retry(
        total=2,
        backoff_factor=2,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=[&quot;GET&quot;],
    )
    session.mount(&quot;https://&quot;, HTTPAdapter(max_retries=retries))
    session.mount(&quot;http://&quot;, HTTPAdapter(max_retries=retries))
    return session


SESSION = _make_session()

# -----------------------------------------------------------------------------
# 数据库初始化
# -----------------------------------------------------------------------------
def init_library_db() -&gt; None:
    LIB_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(LIB_DB_PATH) as conn:
        conn.execute(
            &quot;&quot;&quot;
            CREATE TABLE IF NOT EXISTS topic_articles (
                id TEXT PRIMARY KEY,
                mp_id TEXT,
                mp_name TEXT,
                title TEXT,
                publish_time INTEGER,
                pic_url TEXT,
                link TEXT,
                content_html TEXT,
                content_text TEXT,
                fetched_at INTEGER,
                updated_at INTEGER
            )
            &quot;&quot;&quot;
        )
        # 兼容旧表结构：如缺少 link 列则补充
        cursor = conn.execute(&quot;PRAGMA table_info(topic_articles)&quot;)
        existing_columns = {row[1] for row in cursor.fetchall()}
        if &quot;link&quot; not in existing_columns:
            conn.execute(&quot;ALTER TABLE topic_articles ADD COLUMN link TEXT&quot;)
            logger.info(&quot;[DB] 已兼容升级：添加 link 列&quot;)
        conn.execute(
            &quot;&quot;&quot;
            CREATE TABLE IF NOT EXISTS sync_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_at INTEGER,
                articles_checked INTEGER,
                articles_enriched INTEGER,
                articles_failed INTEGER,
                note TEXT
            )
            &quot;&quot;&quot;
        )
        conn.commit()


# -----------------------------------------------------------------------------
# 时间工具
# -----------------------------------------------------------------------------
def yesterday_boundaries(tz_name: str = TIMEZONE) -&gt; tuple[int, int]:
    &quot;&quot;&quot;返回昨日 00:00 到今日 00:00 的秒级时间戳（指定时区）。&quot;&quot;&quot;
    tz = ZoneInfo(tz_name)
    now = datetime.now(tz)
    today = now.replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday = today - timedelta(days=1)
    return int(yesterday.timestamp()), int(today.timestamp())


def format_datetime(ts: int | None) -&gt; str:
    if ts is None:
        return &quot;&quot;
    return datetime.fromtimestamp(ts, ZoneInfo(TIMEZONE)).strftime(&quot;%Y-%m-%d %H:%M:%S&quot;)


# -----------------------------------------------------------------------------
# 读取 wewe-rss 源数据
# -----------------------------------------------------------------------------
def get_yesterday_articles(start_ts: int, end_ts: int) -&gt; list[dict]:
    if not WW_DB_PATH.exists():
        raise FileNotFoundError(f&quot;wewe-rss 数据库不存在: {WW_DB_PATH}&quot;)

    uri = f&quot;file:{WW_DB_PATH}?mode=ro&quot;
    rows = []
    with sqlite3.connect(uri, uri=True) as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            &quot;&quot;&quot;
            SELECT a.id, a.mp_id, a.title, a.pic_url, a.publish_time, f.mp_name
            FROM articles a
            JOIN feeds f ON a.mp_id = f.id
            WHERE a.publish_time &gt;= ? AND a.publish_time &lt; ?
            ORDER BY a.publish_time DESC
            &quot;&quot;&quot;,
            (start_ts, end_ts),
        )
        for row in cur.fetchall():
            rows.append(dict(row))
    return rows


# -----------------------------------------------------------------------------
# 获取公众号 Feed（复用 wewe-rss 全文能力）
# -----------------------------------------------------------------------------
def fetch_account_feed(mp_id: str, limit: int = 200) -&gt; dict[str, dict]:
    &quot;&quot;&quot;获取指定公众号的 Atom feed，返回 {article_id: entry}。&quot;&quot;&quot;
    url = f&quot;{WWE_RSS_BASE}/feeds/{mp_id}.atom&quot;
    params = {&quot;limit&quot;: limit, &quot;mode&quot;: &quot;fulltext&quot;}
    logger.info(&quot;[Feed] 获取公众号 feed: %s (limit=%d)&quot;, mp_id, limit)
    resp = SESSION.get(url, params=params, timeout=REQUEST_TIMEOUT)
    resp.raise_for_status()
    return _parse_atom(resp.text)


def _parse_atom(xml_text: str) -&gt; dict[str, dict]:
    ns = {&quot;atom&quot;: &quot;http://www.w3.org/2005/Atom&quot;}
    root = ET.fromstring(xml_text.encode(&quot;utf-8&quot;))
    entries: dict[str, dict] = {}
    for entry in root.findall(&quot;atom:entry&quot;, ns):
        entry_id = entry.findtext(&quot;atom:id&quot;, &quot;&quot;, ns).strip()
        title = entry.findtext(&quot;atom:title&quot;, &quot;&quot;, ns).strip()
        link_el = entry.find(&quot;atom:link&quot;, ns)
        link = link_el.get(&quot;href&quot;, &quot;&quot;) if link_el is not None else &quot;&quot;
        updated = entry.findtext(&quot;atom:updated&quot;, &quot;&quot;, ns).strip()
        content_el = entry.find(&quot;atom:content&quot;, ns)
        content = content_el.text if content_el is not None else &quot;&quot;
        entries[entry_id] = {
            &quot;id&quot;: entry_id,
            &quot;title&quot;: title,
            &quot;link&quot;: link,
            &quot;updated&quot;: updated,
            &quot;content_html&quot;: content,
        }
    logger.info(&quot;[Feed] 解析到 %d 篇文章&quot;, len(entries))
    return entries


def html_to_text(html: str) -&gt; str:
    if not html:
        return &quot;&quot;
    soup = BeautifulSoup(html, &quot;html.parser&quot;)
    for tag in soup([&quot;script&quot;, &quot;style&quot;]):
        tag.decompose()
    text = soup.get_text(separator=&quot;\n&quot;)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return &quot;\n&quot;.join(lines)


def truncate_text(text: str, max_length: int = FEISHU_TEXT_MAX_LENGTH) -&gt; str:
    &quot;&quot;&quot;截断文本到指定长度，保留尾部提示。&quot;&quot;&quot;
    if not text or len(text) &lt;= max_length:
        return text
    return text[: max_length - 20] + &quot;\n...[内容已截断]&quot;


# -----------------------------------------------------------------------------
# 飞书多维表格同步
# -----------------------------------------------------------------------------
def _resolve_lark_cli() -&gt; tuple[list[str], bool]:
    &quot;&quot;&quot;返回 [命令前缀, ...] 和是否需要 shell=True。&quot;&quot;&quot;
    if LARK_CLI_PATH:
        candidate = Path(LARK_CLI_PATH)
        if candidate.exists():
            return [str(candidate)], True
        raise FileNotFoundError(f&quot;指定的 LARK_CLI_PATH 不存在: {LARK_CLI_PATH}&quot;)

    cli_path = shutil.which(&quot;lark-cli&quot;)
    if cli_path is None:
        # 尝试 WorkBuddy 内置路径（常见默认位置）
        home = Path.home()
        candidate = home / &quot;.workbuddy&quot; / &quot;binaries&quot; / &quot;node&quot; / &quot;cli-connector-packages&quot; / &quot;lark-cli.cmd&quot;
        if candidate.exists():
            return [str(candidate)], True
        raise FileNotFoundError(
            &quot;找不到 lark-cli，请确认已安装 WorkBuddy 飞书连接器并授权，&quot;
            &quot;或设置 LARK_CLI_PATH 环境变量指向 lark-cli.cmd。&quot;
        )
    # Windows 下 which 可能返回无扩展名的 shim；优先找 .cmd
    if platform.system() == &quot;Windows&quot;:
        cmd_path = Path(cli_path).with_suffix(&quot;.cmd&quot;)
        if cmd_path.exists():
            return [str(cmd_path)], True
    return [&quot;lark-cli&quot;], False


_LARK_CLI_CMD, _LARK_CLI_SHELL = _resolve_lark_cli()


def _run_lark_cli(args: list[str], check: bool = True, cwd: str | None = None) -&gt; dict:
    &quot;&quot;&quot;调用 lark-cli 并解析 JSON 输出。&quot;&quot;&quot;
    cmd = _LARK_CLI_CMD + [&quot;base&quot;] + args + [&quot;--as&quot;, &quot;user&quot;]
    logger.debug(&quot;[Feishu] 执行: %s&quot;, &quot; &quot;.join(cmd))
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding=&quot;utf-8&quot;,
        shell=_LARK_CLI_SHELL,
        cwd=cwd,
    )
    if result.returncode != 0:
        logger.error(&quot;[Feishu] CLI 错误: %s&quot;, result.stderr.strip())
        if check:
            raise RuntimeError(f&quot;lark-cli 执行失败: {result.stderr.strip()}&quot;)
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        if check:
            raise RuntimeError(f&quot;lark-cli 返回非 JSON: {result.stdout}&quot;)
        return {}
    logger.debug(&quot;[Feishu] 返回: %s&quot;, json.dumps(data, ensure_ascii=False)[:500])
    return data


def find_record_by_article_id(base_token: str, table_id: str, article_id: str) -&gt; str | None:
    &quot;&quot;&quot;按文章ID查找飞书记录，返回 record_id 或 None。&quot;&quot;&quot;
    safe_id = re.sub(r&quot;[^\w\-]&quot;, &quot;_&quot;, article_id[:16])
    filter_payload = {&quot;logic&quot;: &quot;and&quot;, &quot;conditions&quot;: [[&quot;文章ID&quot;, &quot;==&quot;, article_id]]}
    filter_file = BASE_DIR / f&quot;_feishu_filter_{safe_id}.json&quot;
    try:
        with open(filter_file, &quot;w&quot;, encoding=&quot;utf-8&quot;) as f:
            json.dump(filter_payload, f, ensure_ascii=False)
        data = _run_lark_cli(
            [
                &quot;+record-list&quot;,
                &quot;--base-token&quot;, base_token,
                &quot;--table-id&quot;, table_id,
                &quot;--filter-json&quot;, f&quot;@{filter_file.name}&quot;,
                &quot;--field-id&quot;, &quot;文章ID&quot;,
                &quot;--limit&quot;, &quot;1&quot;,
                &quot;--format&quot;, &quot;json&quot;,
            ],
            check=False,
            cwd=str(BASE_DIR),
        )
    finally:
        try:
            filter_file.unlink()
        except OSError:
            pass

    if not data.get(&quot;ok&quot;):
        logger.warning(&quot;[Feishu] 查询记录失败: %s&quot;, data.get(&quot;error&quot;, {}).get(&quot;message&quot;, &quot;&quot;))
        return None
    record_id_list = data.get(&quot;data&quot;, {}).get(&quot;record_id_list&quot;, [])
    if record_id_list:
        return record_id_list[0]
    return None


def build_feishu_payload(art: dict) -&gt; dict:
    &quot;&quot;&quot;构造飞书记录字段映射。&quot;&quot;&quot;
    content_text = truncate_text(art.get(&quot;content_text&quot;, &quot;&quot;))
    return {
        &quot;文章ID&quot;: art[&quot;id&quot;],
        &quot;公众号&quot;: art[&quot;mp_name&quot;],
        &quot;标题&quot;: art[&quot;title&quot;],
        &quot;发布时间&quot;: format_datetime(art[&quot;publish_time&quot;]),
        &quot;封面图&quot;: art.get(&quot;pic_url&quot;) or &quot;&quot;,
        &quot;文章链接&quot;: art.get(&quot;link&quot;) or &quot;&quot;,
        &quot;正文文本&quot;: content_text,
        &quot;抓取时间&quot;: format_datetime(art.get(&quot;fetched_at&quot;)),
        &quot;更新时间&quot;: format_datetime(int(time.time())),
    }


def sync_article_to_feishu(art: dict, base_token: str, table_id: str) -&gt; bool:
    &quot;&quot;&quot;同步单篇文章到飞书，已存在则更新，不存在则创建。&quot;&quot;&quot;
    safe_id = re.sub(r&quot;[^\w\-]&quot;, &quot;_&quot;, art[&quot;id&quot;][:16])
    payload_file = BASE_DIR / f&quot;_feishu_payload_{safe_id}.json&quot;
    try:
        record_id = find_record_by_article_id(base_token, table_id, art[&quot;id&quot;])
        payload = build_feishu_payload(art)
        logger.debug(&quot;[Feishu] payload: %s&quot;, json.dumps(payload, ensure_ascii=False)[:300])

        # 将 JSON payload 写入 BASE_DIR 下的临时文件，避免 shell 转义问题
        with open(payload_file, &quot;w&quot;, encoding=&quot;utf-8&quot;) as f:
            json.dump(payload, f, ensure_ascii=False)

        args = [
            &quot;+record-upsert&quot;,
            &quot;--base-token&quot;, base_token,
            &quot;--table-id&quot;, table_id,
            &quot;--json&quot;, f&quot;@{payload_file.name}&quot;,
        ]
        if record_id:
            args.extend([&quot;--record-id&quot;, record_id])
            logger.info(&quot;[Feishu] 更新记录: %s (record_id=%s)&quot;, art[&quot;id&quot;], record_id)
        else:
            logger.info(&quot;[Feishu] 创建记录: %s&quot;, art[&quot;id&quot;])

        data = _run_lark_cli(args, check=False, cwd=str(BASE_DIR))
        if not data.get(&quot;ok&quot;):
            logger.error(&quot;[Feishu] 写入失败 %s: %s&quot;, art[&quot;id&quot;], data.get(&quot;error&quot;, {}).get(&quot;message&quot;, &quot;&quot;))
            return False
        logger.info(&quot;[Feishu] 成功: %s&quot;, art[&quot;id&quot;])
        return True
    except Exception as exc:
        logger.error(&quot;[Feishu] 同步异常 %s: %s&quot;, art[&quot;id&quot;], exc)
        return False
    finally:
        try:
            payload_file.unlink()
        except OSError:
            pass


# -----------------------------------------------------------------------------
# 存储与导出
# -----------------------------------------------------------------------------
def save_articles(articles: list[dict]) -&gt; None:
    if not articles:
        return
    now = int(time.time())
    with sqlite3.connect(LIB_DB_PATH) as conn:
        for art in articles:
            conn.execute(
                &quot;&quot;&quot;
                INSERT INTO topic_articles
                (id, mp_id, mp_name, title, publish_time, pic_url, link,
                 content_html, content_text, fetched_at, updated_at)
                VALUES (:id, :mp_id, :mp_name, :title, :publish_time, :pic_url, :link,
                        :content_html, :content_text, :fetched_at, :updated_at)
                ON CONFLICT(id) DO UPDATE SET
                    mp_name=excluded.mp_name,
                    title=excluded.title,
                    pic_url=excluded.pic_url,
                    link=excluded.link,
                    content_html=excluded.content_html,
                    content_text=excluded.content_text,
                    updated_at=excluded.updated_at
                &quot;&quot;&quot;,
                {
                    &quot;id&quot;: art[&quot;id&quot;],
                    &quot;mp_id&quot;: art[&quot;mp_id&quot;],
                    &quot;mp_name&quot;: art[&quot;mp_name&quot;],
                    &quot;title&quot;: art[&quot;title&quot;],
                    &quot;publish_time&quot;: art[&quot;publish_time&quot;],
                    &quot;pic_url&quot;: art.get(&quot;pic_url&quot;),
                    &quot;link&quot;: art.get(&quot;link&quot;),
                    &quot;content_html&quot;: art.get(&quot;content_html&quot;, &quot;&quot;),
                    &quot;content_text&quot;: art.get(&quot;content_text&quot;, &quot;&quot;),
                    &quot;fetched_at&quot;: art.get(&quot;fetched_at&quot;, now),
                    &quot;updated_at&quot;: now,
                },
            )
        conn.commit()


def log_sync(checked: int, enriched: int, failed: int, note: str = &quot;&quot;) -&gt; None:
    with sqlite3.connect(LIB_DB_PATH) as conn:
        conn.execute(
            &quot;INSERT INTO sync_log (run_at, articles_checked, articles_enriched, articles_failed, note) VALUES (?, ?, ?, ?, ?)&quot;,
            (int(time.time()), checked, enriched, failed, note),
        )
        conn.commit()


def export_to_excel_and_csv() -&gt; None:
    with sqlite3.connect(LIB_DB_PATH) as conn:
        df = pd.read_sql_query(
            &quot;&quot;&quot;
            SELECT
                id AS 文章ID,
                mp_name AS 公众号,
                title AS 标题,
                publish_time AS 发布时间戳,
                pic_url AS 封面图,
                link AS 文章链接,
                content_text AS 正文文本,
                fetched_at AS 抓取时间戳,
                updated_at AS 更新时间戳
            FROM topic_articles
            ORDER BY publish_time DESC
            &quot;&quot;&quot;,
            conn,
        )

    # 把时间戳转成可读的北京时间
    df[&quot;发布时间&quot;] = df[&quot;发布时间戳&quot;].apply(format_datetime)
    df[&quot;抓取时间&quot;] = df[&quot;抓取时间戳&quot;].apply(format_datetime)
    df[&quot;更新时间&quot;] = df[&quot;更新时间戳&quot;].apply(format_datetime)

    # 调整列顺序
    columns = [
        &quot;文章ID&quot;,
        &quot;公众号&quot;,
        &quot;标题&quot;,
        &quot;发布时间&quot;,
        &quot;封面图&quot;,
        &quot;文章链接&quot;,
        &quot;正文文本&quot;,
        &quot;抓取时间&quot;,
        &quot;更新时间&quot;,
    ]
    df = df[columns]

    try:
        df.to_excel(EXCEL_PATH, index=False, engine=&quot;openpyxl&quot;)
        logger.info(&quot;[Export] Excel: %s&quot;, EXCEL_PATH)
    except PermissionError:
        logger.warning(&quot;[Export] Excel 文件被占用，跳过写入: %s&quot;, EXCEL_PATH)
    except Exception as exc:
        logger.error(&quot;[Export] Excel 写入失败: %s&quot;, exc)

    try:
        df.to_csv(CSV_PATH, index=False, encoding=&quot;utf-8-sig&quot;)
        logger.info(&quot;[Export] CSV:  %s&quot;, CSV_PATH)
    except PermissionError:
        logger.warning(&quot;[Export] CSV 文件被占用，跳过写入: %s&quot;, CSV_PATH)
    except Exception as exc:
        logger.error(&quot;[Export] CSV 写入失败: %s&quot;, exc)

    # 每日快照
    try:
        today_str = datetime.now(ZoneInfo(TIMEZONE)).strftime(&quot;%Y%m%d&quot;)
        backup_path = BACKUP_DIR / f&quot;topic_library_{today_str}.xlsx&quot;
        df.to_excel(backup_path, index=False, engine=&quot;openpyxl&quot;)
        logger.info(&quot;[Export] 备份: %s&quot;, backup_path)
    except PermissionError:
        logger.warning(&quot;[Export] 备份文件被占用，跳过写入&quot;)
    except Exception as exc:
        logger.error(&quot;[Export] 备份写入失败: %s&quot;, exc)


# -----------------------------------------------------------------------------
# 主流程
# -----------------------------------------------------------------------------
def run() -&gt; None:
    init_library_db()
    start_ts, end_ts = yesterday_boundaries()
    logger.info(&quot;[Run] 处理昨日文章: %s ~ %s&quot;, format_datetime(start_ts), format_datetime(end_ts))

    articles = get_yesterday_articles(start_ts, end_ts)
    if not articles:
        logger.info(&quot;[Run] 昨日无新文章，结束。&quot;)
        log_sync(0, 0, 0, &quot;昨日无新文章&quot;)
        export_to_excel_and_csv()
        return

    logger.info(&quot;[Run] 共找到 %d 篇昨日文章&quot;, len(articles))

    # 按公众号分组，并为每个公众号拉一次 feed（复用全文）
    articles_by_mp: dict[str, list[dict]] = {}
    for art in articles:
        articles_by_mp.setdefault(art[&quot;mp_id&quot;], []).append(art)

    enriched: list[dict] = []
    failed_ids: list[str] = []
    feishu_failed_ids: list[str] = []

    for mp_id, mp_articles in articles_by_mp.items():
        logger.info(&quot;[Run] 处理公众号 %s，昨日共 %d 篇&quot;, mp_id, len(mp_articles))
        try:
            feed_entries = fetch_account_feed(mp_id, limit=max(50, len(mp_articles) + 10))
        except Exception as exc:
            logger.error(&quot;[Feed] 获取公众号 %s feed 失败: %s&quot;, mp_id, exc)
            feed_entries = {}

        for idx, art in enumerate(mp_articles, start=1):
            article_id = art[&quot;id&quot;]
            logger.info(&quot;[Run] 处理第 %d/%d 篇: %s&quot;, idx, len(mp_articles), article_id)

            entry = feed_entries.get(article_id)
            content_html = entry.get(&quot;content_html&quot;, &quot;&quot;) if entry else &quot;&quot;
            content_text = html_to_text(content_html)
            link = entry.get(&quot;link&quot;, &quot;&quot;) if entry else &quot;&quot;

            now = int(time.time())
            enriched.append(
                {
                    &quot;id&quot;: article_id,
                    &quot;mp_id&quot;: art[&quot;mp_id&quot;],
                    &quot;mp_name&quot;: art[&quot;mp_name&quot;],
                    &quot;title&quot;: art[&quot;title&quot;],
                    &quot;publish_time&quot;: art[&quot;publish_time&quot;],
                    &quot;pic_url&quot;: art[&quot;pic_url&quot;],
                    &quot;link&quot;: link,
                    &quot;content_html&quot;: content_html,
                    &quot;content_text&quot;: content_text,
                    &quot;fetched_at&quot;: now,
                }
            )

            # 同步到飞书
            if not sync_article_to_feishu(enriched[-1], FEISHU_BASE_TOKEN, FEISHU_TABLE_ID):
                feishu_failed_ids.append(article_id)

            # 请求 wewe-rss 本地服务也做短间隔，避免压垮本地服务
            if idx &lt; len(mp_articles):
                time.sleep(1)

    save_articles(enriched)
    export_to_excel_and_csv()
    log_sync(
        checked=len(articles),
        enriched=len(enriched) - len(failed_ids),
        failed=len(failed_ids) + len(feishu_failed_ids),
        note=f&quot;飞书同步失败: {&#x27;, &#x27;.join(feishu_failed_ids)}&quot; if feishu_failed_ids else &quot;&quot;,
    )
    logger.info(
        &quot;[Done] 检查 %d 篇，本地成功 %d 篇，飞书同步失败 %d 篇&quot;,
        len(articles),
        len(enriched) - len(failed_ids),
        len(feishu_failed_ids),
    )


if __name__ == &quot;__main__&quot;:
    try:
        run()
    except Exception as exc:
        logger.exception(&quot;[Fatal] 脚本执行异常: %s&quot;, exc)
        sys.exit(1)
```

![](img/025dbfd0fbf50932e131b536ebeaaf64.png)

> 这个脚本比较长，但不用慌。你不需要逐行读懂，只要保证两点：第一，.env 文件里的参数填对了；第二，wewe-rss 服务在跑。剩下的脚本会自己处理。

### 7.3 脚本里每个部分在干什么

为了让你心里有数，我把脚本拆成几块简单说一下：

**为啥要从两个地方读数据？**

+   wewe-rss.db 里已经有文章标题、发布时间、公众号等元数据，直接 SQL 查询最快。

+   但 wewe-rss.db 里的正文不一定完整，所以脚本再调一次 http://localhost:3000/feeds/{mp_id}.atom?mode=fulltext，从 RSS feed 里拿正文 HTML。这样正文更全，也不需要去微信文章页抓取，避免被封。

### 7.4 创建 .env 配置文件

把项目根目录的 .env 文件打开，填入下面这段模板，并把每个值换成你自己的：

```
# wewe-rss 服务配置
WWE_RSS_BASE=http://localhost:3000

# 飞书多维表格配置（用于 build_topic_lib.py）
FEISHU_BASE_URL=https://your-domain.feishu.cn/wiki/XXXX?table=tblYYYY&amp;view=vewZZZZ
FEISHU_BASE_TOKEN=your_base_token_here
FEISHU_TABLE_ID=tblYYYY
FEISHU_VIEW_ID=vewZZZZ

# 飞书正文字段长度限制（text 字段上限约 10 万字符，默认保留 5 万）
FEISHU_TEXT_MAX_LENGTH=50000

# 可选：WorkBuddy 内置 lark-cli 路径
# LARK_CLI_PATH=C:/Users/YOUR_NAME/.workbuddy/binaries/node/cli-connector-packages/lark-cli.cmd
```

每个参数怎么填：

> 注意：.env 文件里不要加引号，直接写 KEY=VALUE 就行。例如 FEISHU_TABLE_ID=tblXCfGNUH8if6pC。

### 7.5 安装 Python 依赖

这个脚本依赖几个 Python 包。建议你新建一个虚拟环境，避免污染系统 Python。

**步骤 1：创建虚拟环境**

在项目目录下执行：

```
python -m venv .venv
```

如果你用的是 WorkBuddy 的隔离 Python 环境，路径可能是：

```
C:\Users\&lt;你的用户名&gt;\.workbuddy\binaries\python\versions\3.13.12\python.exe -m venv .venv
```

**步骤 2：激活虚拟环境**

Windows PowerShell：

```
.venv\Scripts\Activate.ps1
```

Windows CMD：

```
.venv\Scripts\activate.bat
```

激活后，命令行前面会出现 (.venv) 字样。

**步骤 3：安装依赖包**

```
pip install pandas requests beautifulsoup4 openpyxl lxml
```

如果你使用的是 WorkBuddy 的 Python 环境，建议用完整路径：

```
.venv\Scripts\pip.exe install pandas requests beautifulsoup4 openpyxl lxml
```

这几个包分别是干啥的：

### 7.6 检查飞书表格字段

在跑脚本之前，再确认一下飞书多维表格里的字段名和脚本里的一致。如果第六章已经创建好了，这里只要核对一遍：

如果字段名和脚本里不一致，同步会报错。建议直接复制脚本里的字段名，在飞书里原样创建。

### 7.7 手动运行测试

一切准备就绪后，在项目根目录执行：

```
.venv\Scripts\python.exe scripts\build_topic_lib.py
```

如果一切正常，你会看到类似这样的日志输出：

```
2026-06-29 08:00:00 [INFO] [Run] 处理昨日文章: 2026-06-28 00:00:00 ~ 2026-06-29 00:00:00
2026-06-29 08:00:00 [INFO] [Run] 共找到 X 篇昨日文章
2026-06-29 08:00:01 [INFO] [Feed] 获取公众号 feed: xxx (limit=50)
2026-06-29 08:00:02 [INFO] [Feishu] 创建记录: xxx
2026-06-29 08:00:05 [INFO] [Done] 检查 X 篇，本地成功 X 篇，飞书同步失败 0 篇
```

同时，项目目录下会生成：

+   topic-lib/topic_library.xlsx

+   topic-lib/topic_library.csv

+   topic-lib/topic_library.db

+   topic-lib/backups/topic_library_YYYYMMDD.xlsx（每日备份）

打开 Excel 或飞书表格，确认文章已经同步进去了。

### 7.8 脚本运行逻辑详解

第一次运行和日常运行有啥区别？

**为啥只处理昨天的文章？**

因为 wewe-rss 会不断更新公众号文章，如果每天全量同步，飞书表格会越来越大，而且历史数据不需要重复处理。只处理昨天的文章，既能保证不遗漏，又能避免做无用功。

**如果昨天没有新文章怎么办？**

脚本会正常结束，日志显示「昨日无新文章」，不会报错，也不会在飞书表格里新增空记录。这是正常行为，不用慌。

### 7.9 常见问题排查

## 八、配置飞书群消息推送（如用WorkBuddy，此步骤可省略）

这一章会带你从零创建一个飞书企业自建应用机器人，把它拉进群，然后用 Python 脚本往群里发消息。最后我们还会把它接到同步流程里，让每天同步完成后自动报告结果。

### 8.1 创建飞书群

1.  打开飞书客户端。

1.  点击左上角「+」→「创建群聊」。

1.  群名可以叫「公众号监控日报」。

1.  创建完成后，先不用急着记 chat_id，下一步创建机器人后会再获取。

### 8.2 创建飞书企业自建应用

1.  打开飞书开放平台：https://open.feishu.cn/

1.  用飞书账号扫码或密码登录。

1.  登录后，点击页面顶部或左侧的「开发者后台」。

1.  在开发者后台页面，点击「创建企业自建应用」。

1.  输入应用名称，比如「公众号监控机器人」。

1.  应用类型选择「企业自建应用」。

1.  点击「创建应用」。

1.  创建完成后，自动进入应用详情页。

![](img/d150982a4f354a4ae0c12206703ed45a.png)

### 8.3 获取 App ID 和 App Secret

1.  在应用详情页左侧菜单，点击「凭证与基础信息」。

1.  在页面右侧可以看到：

+   **App ID**：形如 cli_xxxxxxxxxxxxxx

+   **App Secret**：点击「查看」按钮会显示出来，形如一串随机字符

1.  把这两个值复制下来，后面要填进 .env 文件。

![](img/2c47d806ffddf4e3ebc7a2965a2fe9de.png)

> ⚠️ 注意 ：App Secret 非常敏感，不要随便泄露。建议只保存在本地 .env 文件里，不要截图发到网上，也不要写进代码里。

### 8.4 给应用开通权限

1.  在应用详情页左侧菜单，点击「权限管理」。

1.  在权限管理页面，搜索并勾选以下两个权限：

+   im:chat:readonly（读取群信息）

+   im:message:send_as_bot（以机器人身份发送消息）

1.  勾选后，点击页面下方的「批量开通」或「保存」。

![](img/60d08deb1eacdc74481dae29db0a6a01.png)

**权限开通后还需要啥？**

企业版飞书通常需要管理员审批这些权限。如果你的应用权限一直处于「待审核」状态，需要联系你们公司的飞书管理员点一下通过。否则机器人发不出消息，白搭。

### 8.5 发布应用版本

很多企业版飞书要求应用必须发布一个版本后，机器人才能在群里正常使用。

1.  在应用详情页左侧菜单，点击「版本管理与发布」。

1.  点击「创建版本」。

1.  版本号填 1.0.0，更新说明可以写「公众号监控机器人首次发布」。

1.  点击「保存」并「申请发布」。

1.  等待管理员审核通过（如果你自己是管理员，可以直接通过）。

![](img/a485905323ab05b6e726665c08af5e87.png)

### 8.6 把机器人拉进群

1.  打开你刚才创建的飞书群「公众号监控日报」。

1.  点击群右上角「···」或「群设置」。

1.  找到「群机器人」或「机器人」选项，点击进入。

1.  点击「添加机器人」。

1.  在机器人列表里找到你创建的自建应用「公众号监控机器人」。

1.  点击「添加」。

1.  添加成功后，群里会显示一条「公众号监控机器人」加入群聊的消息。

![](img/574bb06f01146f54b89705796f038ff5.png)

> 机器人进群后，才能拿到 chat_id。如果你用接口查询 chat_id 查不到，先确认机器人是不是真的在群里，别在查询上浪费时间。

### 8.7 获取 chat_id

机器人进群后，需要知道群的 chat_id。下面提供两种方法，推荐用方法二，最简单。

#### 方法一：通过飞书 Open API 查询

步骤 1：获取 tenant_access_token

打开终端，执行下面的 curl 命令（把 <你的AppID> 和 <你的AppSecret> 替换成真实值）：

```
curl -X POST https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal \
  -H &quot;Content-Type: application/json&quot; \
  -d &#x27;{&quot;app_id&quot;:&quot;&lt;你的AppID&gt;&quot;,&quot;app_secret&quot;:&quot;&lt;你的AppSecret&gt;&quot;}&#x27;
```

返回示例：

```
{
  &quot;code&quot;: 0,
  &quot;msg&quot;: &quot;ok&quot;,
  &quot;tenant_access_token&quot;: &quot;t-xxxxxxxxxxxxxxxx&quot;,
  &quot;expire&quot;: 7200
}
```

把 tenant_access_token 的值复制下来。

**步骤 2：查询机器人所在群列表**

```
curl -X POST https://open.feishu.cn/open-apis/im/v1/chats \
  -H &quot;Authorization: Bearer &lt;上一步获取的token&gt;&quot; \
  -H &quot;Content-Type: application/json&quot;
```

返回示例：

```
{
  &quot;code&quot;: 0,
  &quot;data&quot;: {
    &quot;items&quot;: [
      {
        &quot;chat_id&quot;: &quot;oc_xxxxxxxxxxxxxxxx&quot;,
        &quot;name&quot;: &quot;公众号监控日报&quot;
      }
    ]
  }
}
```

找到群名对应的 chat_id，复制下来。

#### 方法二：用脚本自动发送测试消息（推荐）

更简单的方法是直接跑一遍发送消息的脚本。如果群里收到了消息，说明 chat_id 是对的。具体步骤见 8.9 节。

### 8.8 创建 send_feishu_msg.py

在 scripts 目录下新建 send_feishu_msg.py，完整内容如下：

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
&quot;&quot;&quot;
send_feishu_msg.py

通过飞书 Open API 直接发送群消息，不依赖 lark-cli。

通用版配置：
- 所有配置优先从环境变量读取
- 若环境变量不存在，从脚本所在目录的 .env 文件读取
- 必填项缺失时会在启动时报错并提示

用法：
    python send_feishu_msg.py &quot;你的消息内容&quot;
    或
    echo &quot;你的消息内容&quot; | python send_feishu_msg.py
&quot;&quot;&quot;

import json
import os
import sys
from pathlib import Path

import requests


BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / &quot;.env&quot;


def _load_dotenv(env_path: Path) -&gt; None:
    &quot;&quot;&quot;简单解析 KEY=VALUE 形式的 .env 文件，不覆盖已存在的环境变量。&quot;&quot;&quot;
    if not env_path.exists():
        return
    with open(env_path, encoding=&quot;utf-8&quot;) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(&quot;#&quot;):
                continue
            if &quot;=&quot; not in line:
                continue
            key, value = line.split(&quot;=&quot;, 1)
            key = key.strip()
            value = value.strip().strip(&#x27;&quot;&#x27;).strip(&quot;&#x27;&quot;)
            if key and key not in os.environ:
                os.environ[key] = value


_load_dotenv(ENV_FILE)


def _require_env(name: str, hint: str = &quot;&quot;) -&gt; str:
    value = os.environ.get(name, &quot;&quot;).strip()
    if not value:
        msg = f&quot;缺少必要配置: {name}&quot;
        if hint:
            msg += f&quot;\n提示: {hint}&quot;
        msg += f&quot;\n请在环境变量或 {ENV_FILE} 中设置。&quot;
        raise SystemExit(msg)
    return value


APP_ID = _require_env(&quot;FEISHU_APP_ID&quot;, &quot;飞书企业自建应用的 App ID&quot;)
APP_SECRET = _require_env(&quot;FEISHU_APP_SECRET&quot;, &quot;飞书企业自建应用的 App Secret&quot;)
CHAT_ID = os.environ.get(&quot;FEISHU_CHAT_ID&quot;, &quot;&quot;)


def get_tenant_token() -&gt; str:
    url = &quot;https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal&quot;
    resp = requests.post(url, json={&quot;app_id&quot;: APP_ID, &quot;app_secret&quot;: APP_SECRET})
    data = resp.json()
    if data.get(&quot;code&quot;) != 0:
        raise Exception(f&quot;获取 tenant_access_token 失败: {data}&quot;)
    return data[&quot;tenant_access_token&quot;]


def send_text(token: str, chat_id: str, text: str) -&gt; dict:
    url = &quot;https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id&quot;
    headers = {&quot;Authorization&quot;: f&quot;Bearer {token}&quot;, &quot;Content-Type&quot;: &quot;application/json&quot;}
    payload = {
        &quot;receive_id&quot;: chat_id,
        &quot;msg_type&quot;: &quot;text&quot;,
        &quot;content&quot;: json.dumps({&quot;text&quot;: text}, ensure_ascii=False),
    }
    resp = requests.post(url, headers=headers, json=payload)
    return resp.json()


if __name__ == &quot;__main__&quot;:
    # 获取消息文本（从命令行参数或 stdin）
    if len(sys.argv) &gt; 1:
        text = sys.argv[1]
    else:
        text = sys.stdin.read().strip()

    if not text:
        print(&quot;错误：消息内容不能为空&quot;, file=sys.stderr)
        print(&quot;用法: python send_feishu_msg.py \&quot;你的消息内容\&quot;&quot;, file=sys.stderr)
        sys.exit(1)

    # chat_id 优先级：环境变量 &gt; .env &gt; 命令行参数（预留）
    chat_id = CHAT_ID
    if not chat_id:
        print(&quot;错误：缺少 FEISHU_CHAT_ID，请配置环境变量或 .env&quot;, file=sys.stderr)
        sys.exit(1)

    token = get_tenant_token()
    result = send_text(token, chat_id, text)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result.get(&quot;code&quot;) != 0:
        sys.exit(1)
```

这个脚本干了三件事：

1.  从 .env 或环境变量读取 FEISHU_APP_ID、FEISHU_APP_SECRET、FEISHU_CHAT_ID。

1.  用 App ID 和 App Secret 向飞书申请一个 tenant_access_token（有效期 2 小时）。

1.  用 token 调用 im/v1/messages 接口，把消息发到指定 chat_id 的群里。

### 8.9 更新 .env 配置文件

把下面这三行加进项目根目录的 .env 文件里：

```
# 飞书自建应用配置（用于 send_feishu_msg.py 群消息推送）
FEISHU_APP_ID=cli_xxxxxxxxxxxxxxxx
FEISHU_APP_SECRET=your_app_secret_here
FEISHU_CHAT_ID=oc_xxxxxxxxxxxxxxxx
```

每个参数怎么填：

完整的 .env 文件示例：

```
# wewe-rss 服务配置
WWE_RSS_BASE=http://localhost:3000

# 飞书多维表格配置（用于 build_topic_lib.py）
FEISHU_BASE_URL=https://your-domain.feishu.cn/wiki/XXXX?table=tblYYYY&amp;view=vewZZZZ
FEISHU_BASE_TOKEN=your_base_token_here
FEISHU_TABLE_ID=tblYYYY
FEISHU_VIEW_ID=vewZZZZ
FEISHU_TEXT_MAX_LENGTH=50000

# 飞书自建应用配置（用于 send_feishu_msg.py）
FEISHU_APP_ID=cli_xxxxxxxxxxxxxxxx
FEISHU_APP_SECRET=your_app_secret_here
FEISHU_CHAT_ID=oc_xxxxxxxxxxxxxxxx
```

### 8.10 发送测试消息

在项目根目录执行：

```
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;测试消息：公众号监控机器人已上线&quot;
```

如果群里收到了这条消息，说明整个群消息推送链路已经跑通了。

![](img/5ff421ebf1e3c2c7cb537e9d3bd77ef9.png)

> ⚠️ 注意 ：如果发送失败，先检查应用权限是否开通了 im:message:send_as_bot，再检查机器人是否真的在群里。

> ⚠️ 注意 ：飞书个人版和企业版的接口略有不同，如果用个人版某些权限可能受限。建议用企业版或飞书试用企业。

> tenant_access_token 有效期是 2 小时，但每次发送消息都会重新申请，所以不需要你手动维护。真正部署后，脚本会自动处理 token 刷新，你不用操心这件事。

### 8.11 把群消息接入同步流程

现在 build_topic_lib.py 和 send_feishu_msg.py 都能单独跑了。接下来我们要让每天同步完成后，自动发一条群消息报告结果。

最简单的方式是在 WorkBuddy 自动化里配置两条命令：

```
.venv\Scripts\python.exe scripts\build_topic_lib.py
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;公众号选题库同步完成&quot;
```

如果你想让消息内容更具体（比如报告今天同步了几篇），可以写一个小的批处理脚本 run_daily.bat：

```
@echo off
chcp 65001 &gt;nul
.venv\Scripts\python.exe scripts\build_topic_lib.py &gt; run_daily.log 2&gt;&amp;1
if %errorlevel% neq 0 (
    .venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;公众号选题库同步失败，请检查日志&quot;
) else (
    .venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;公众号选题库同步完成，请查看飞书表格&quot;
)
```

然后在 WorkBuddy 自动化里只调用这一行：

```
run_daily.bat
```

> 注意：具体怎么在 WorkBuddy 自动化里配置，下一章（第九章）会详细讲。这里先知道「同步脚本 + 群消息脚本」要一起跑就行。

### 8.12 常见问题排查

---

## 九、设置每日自动运行

### 9.1 方案一：WorkBuddy 自动化（推荐）

如果你用 WorkBuddy，可以直接创建一个自动化任务：

1.  打开 WorkBuddy 自动化管理。

1.  新建自动化，名称可以叫「wewe-rss 公众号选题库每日更新」。

1.  设置触发时间：每天 08:00。

1.  工作目录设置为你的项目目录：<你的项目目录>\wewe-rss。

1.  执行命令：

```
&lt;你的Python解释器路径&gt; scripts\build_topic_lib.py
```

如果你用虚拟环境，就写成：

```
&lt;你的项目目录&gt;\wewe-rss\.venv\Scripts\python.exe scripts\build_topic_lib.py
```

1.  如果需要群消息推送，可以在命令后面再加一步，发送运行结果：

```
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;公众号选题库同步完成&quot;
```

#### 9.1.1 WorkBuddy 自动化详细配置步骤

下面一步步讲怎么在 WorkBuddy 里创建这个自动化：

**步骤 1：打开自动化管理**

在 WorkBuddy 左侧或顶部菜单找到「自动化」或「Automations」，点击进入。

**步骤 2：新建自动化**

点击「新建自动化」或「创建自动化」按钮。

**步骤 3：填写基础信息**

+   名称：wewe-rss 公众号选题库每日更新

+   描述（可选）：每天 08:00 从 wewe-rss 抓取昨日公众号文章，同步到飞书多维表格，并推送群消息。

+   状态：ACTIVE（启用）

**步骤 4：设置触发器**

+   类型：选择「定时任务」或「Recurring」。

+   规则：RRULE:FREQ=DAILY;BYHOUR=8;BYMINUTE=0;BYSECOND=0

+   或者直接在界面里选择「每天」+ 时间「08:00」。

**步骤 5：设置工作目录**

这一步很重要。WorkBuddy 运行脚本时，默认工作目录可能不是项目目录。你需要手动设置为：

```
&lt;你的项目目录&gt;\wewe-rss
```

例如：

```
F:\workbuddy_file\2026-06-26-15-07-39\wewe-rss
```

**步骤 6：设置执行命令**

在 Prompt 或命令框里填写：

里面涉及到的变量，需要替换为自己实际的变量名称 ，或者直接让WorkBuddy根据实际情况修改

```
在 &lt;项目目录&gt; 目录下执行以下步骤：

**第一步：运行选题库同步脚本**
运行 &lt;venv&gt;\Scripts\python.exe scripts\build_topic_lib.py。脚本自动读取 wewe-rss 的 SQLite 数据库，只使用 RSS 数据，处理每个公众号昨天发布的文章，提取标题、公众号、发布时间、封面图、文章链接、正文文本，保存到本地 topic-lib\topic_library.db、topic_library.xlsx、topic_library.csv，并同步到飞书多维表格 &lt;FEISHU_BASE_URL&gt;。脚本按文章 ID 去重，已存在的记录更新，不存在的创建。不再抓取阅读量、点赞量、转发量。运行完成后检查本地 CSV 和飞书表格是否已更新。

**第二步：分析选题库并生成日报**
查询 topic-lib\topic_library.db 中所有文章（按发布时间倒序），分析：
1. 今日同步概况（新增篇数、库内总数）
2. 库内文章列表（公众号、标题）
3. 共性热点分析（共同关键词、主题趋势）
4. 选题建议（3-5 条可执行方向）

**第三步：发送飞书日报到「你的群名」群（必须用 PowerShell + .ps1 脚本，禁止用 .cmd）**
用 PowerShell 执行以下命令发送消息：
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
$msg = &quot;📊 选题库日报 | [日期]`n`n[日报正文内容，用 `n 换行]`n`n飞书表格：&lt;FEISHU_BASE_URL&gt;&quot;
&amp; &quot;&lt;LARK_CLI_PS1&gt;&quot; im +messages-send --chat-id &lt;FEISHU_CHAT_ID&gt; --as bot --text $msg
```

**步骤 7：设置环境变量（可选）**

如果你的脚本依赖环境变量，可以在 WorkBuddy 自动化配置里添加：

+   FEISHU_BASE_URL

+   FEISHU_BASE_TOKEN

+   FEISHU_TABLE_ID

+   FEISHU_VIEW_ID

+   FEISHU_CHAT_ID

这样脚本里只需要读环境变量，不需要写死，换环境的时候也不用改代码。

**步骤 8：保存并启用**

点击保存，自动化任务就会每天 08:00 自动运行了。

![](img/d254c275fa9046e5bee51c0f9729ce5b.png)

#### 9.1.2 用 WorkBuddy 自动化比 Windows 计划任务好在哪里？

如果你已经在用 WorkBuddy，强烈建议用它的自动化，不用去折腾 Windows 计划任务了。

### 9.2 方案二：Windows 计划任务

如果你不用 WorkBuddy，可以用 Windows 自带的「任务计划程序」：

1.  打开「任务计划程序」。

1.  点击「创建基本任务」。

1.  名称：wewe-rss 公众号选题库每日更新。

1.  触发器：每天 10:00。

1.  操作：启动程序。

1.  程序/脚本：<你的项目目录>\wewe-rss\.venv\Scripts\python.exe

1.  添加参数：scripts\build_topic_lib.py

1.  起始于：<你的项目目录>\wewe-rss

> ⚠️ 注意 ：Windows 计划任务默认不会加载你的环境变量，所以建议在脚本里把 FEISHU_BASE_TOKEN 等值写死，或者设置系统环境变量。

---

## 十、验证整个流程跑通

### 10.1 手动跑一遍

在cmd终端执行：

```
cd &lt;你的项目目录&gt;/wewe-rss
.venv\Scripts\python.exe scripts\build_topic_lib.py
```

然后检查三件事：

1.  本地 topic-lib/topic_library.csv 里有没有昨天的文章。

1.  飞书多维表格里有没有新增记录。

1.  重复运行一次，记录数没有翻倍（验证去重是否正常工作）。

### 10.2 验证群消息

执行：

```
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;今日公众号选题库同步完成，共 X 篇&quot;
```

群里收到消息就说明这一块也通了。

如用WorkBuddy自动化，直接点击运行即可。

![](img/39a7ae34bbf121f79b119ee9febdea62.png)

### 10.3 等第二天早上自动跑

设置好自动化后，第二天早上 10 点左右打开飞书表格和群聊，看有没有新数据。如果前三天都正常，说明整个系统已经稳了。

> 第一次自动运行前，建议先手动跑一次确认没问题。因为自动化运行时你看不到实时日志，如果脚本有报错，只能去看历史记录。手动跑通后再交给自动化，心里有底。

---

## 十一、常见问题与避坑汇总

### 常见问题表格

### 账号失效

实测发现，wewe-rss每个更新完微信文章之后，微信读书账号容易失效。最好每天重新登录一次。如果监控的微信公众号较多，最好登录2个微信读书账号

![](img/7325bb60d2af36e8a532abe3acf1b54b.png)

### 修改wew-rss的自动更新时间和时区

docker-compose.local.yml文件加入下面的变量

```
      - TZ=Asia/Shanghai
      - CRON_EXPRESSION=30 10 * * *
      - UPDATE_DELAY_TIME=120
      - MAX_REQUEST_PER_MINUTE=30
```

| 变量 | 值 | 含义 |
| --- | --- | --- |
| TZ | Asia/Shanghai | **时区**。让容器用北京时间。关键点是：下面 CRON_EXPRESSION 的触发时间会按这个时区算，日志时间戳也跟着走。 |
| CRON_EXPRESSION | 30 10 * * * | **定时抓取任务**。格式是 分 时 日 月 周，所以这是「每天北京时间 10:30 自动跑一次，拉取你订阅的公众号新文章」。改成 0 */2 * * * 就是每 2 小时整点跑。 |
| UPDATE_DELAY_TIME | 120 | **账号间更新延迟（秒）**。每次定时任务触发后，处理完一个公众号、再处理下一个之前先等 120 秒（2 分钟）。作用是错峰、降低对微信接口的请求压力，避免被限流。 |
| MAX_REQUEST_PER_MINUTE | 30 | **每分钟最大请求数（限流）**。限定程序每分钟最多向微信侧发 30 次请求。同样是防过快触发风控/封号，和上面的延迟一起构成双保险。 |

## 十二、WorkBuddy 进阶玩法

搭完这套基础方案后，你可以利用 WorkBuddy 的编排能力继续扩展：

### 12.1 自动生成每日选题摘要

让 WorkBuddy 在抓取完文章后，调用 AI 模型读取标题和正文，生成一句话摘要，再写入飞书表格的新字段「AI摘要」，每天早上打开表格就能一眼看到重点。

### 12.2 多公众号分类同步

不同公众号同步到不同的飞书表格或视图，方便按领域查看。例如：「AI 领域号」「产品运营号」「个人成长号」分别建表，各看各的。

### 12.3 生成 Obsidian 日报笔记

WorkBuddy 可以每天把同步结果整理成 Markdown 笔记，写入你的 Obsidian 仓库，例如 11.实操经验/公众号选题日报/2026-06-29.md，一篇一篇积累下来就是你的选题资产。

### 12.4 保存为 Skill 复用

整个流程跑通后，可以在 WorkBuddy 里把步骤保存为一个 Skill。下次换电脑、帮朋友搭建、或者团队复用，直接加载 Skill 就行，不用从头配置，省下大把时间。

---

## 十三、附录：

### 附录 A: 关键文件速查

### 附录 B：常用命令速查

```
# 启动 wewe-rss
cd &lt;你的项目目录&gt;/wewe-rss
docker compose -f docker-compose.local.yml up -d

# 查看容器状态
docker ps

# 查看容器日志
docker logs wewe-rss

# 停止 wewe-rss
docker compose -f docker-compose.local.yml down

# 激活虚拟环境（PowerShell）
.venv\Scripts\Activate.ps1

# 运行同步脚本
.venv\Scripts\python.exe scripts\build_topic_lib.py

# 发送测试群消息
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;测试消息&quot;

# 解析飞书表格 URL（需 WorkBuddy 飞书连接器）
lark-cli base +url-resolve --url &quot;&lt;你的飞书表格URL&gt;&quot; --as user
```

---

## 十四、写在最后

**用一句话总结整套方案的核心思路：wewe-rss 负责「采」，Python** 脚本负责「洗+传」，飞书负责「存+看」，群消息负责「提醒」，WorkBuddy 负责「每天自动串起来跑一遍」。

把这套逻辑理明白了之后，你会发现它不止能做公众号监控，换成 RSS 源，思路都差不多，都是「采 → 洗 → 存 → 提醒」这一条链路。

如果你搭的过程中遇到报错，先把报错信息复制到搜索引擎或 AI 里搜一下，大部分问题都出在路径、权限、字段名这三类上。把这三块搞定了，基本就稳了。

---

## 十五、参考链接

下面是搭建过程中可能会用到的官方文档和项目地址，收藏一下，遇到细节问题时可以直接翻原文档或者发给AI：

+   Docker Desktop 官方文档：https://docs.docker.com/desktop/

+   Docker Compose 官方文档：https://docs.docker.com/compose/

+   wewe-rss GitHub 项目地址：https://github.com/cooderl/wewe-rss

+   **飞书开放平台**：https://open.feishu.cn/

+   **WorkBuddy 官方文档**：[https://www.codebuddy.cn/doc](https://www.codebuddy.cn/docs/workbuddy/Overview)s/workbuddy/Overview

+   **Python 官方文档**：https://docs.python.org/zh-cn/3/

> wewe-rss 的 GitHub 仓库里有一个 README.md，里面会写最新的部署命令、环境变量说明和已知问题。如果某个步骤和你看到的仓库最新版不一致，请以仓库 README 为准，因为开源项目更新比较快。