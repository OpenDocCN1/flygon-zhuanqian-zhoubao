# 零成本搭公众号监控系统：WorkBuddy + wewe-rss + 飞书多维表格 + 群消息推送

> 来源：[https://a0e3bazi4ho.feishu.cn/docx/NFo1dk4GkoDwfyx2j4Cc9UNznje](https://a0e3bazi4ho.feishu.cn/docx/NFo1dk4GkoDwfyx2j4Cc9UNznje)

你好，我是子奕。长期专注智能体效率提升与公众号商业变现，同时也是机械工业出版社《DeepSeek超简单入门》的作者。

## 先说原因：为什么要搭这套系统

你是否遇到过这种情况：

+ 关注了二十几个甚至更多的公众号，每天早上打开微信，消息列表红点一片，根本分不清哪篇该看。

+ 想跟踪几个竞品账号的最新动态，只能一个个翻历史文章，手都翻酸了。

+ 老板让做行业监控，要求每天把大号文章整理一下，你就得手动复制标题、链接、正文，粘贴到 Excel 里，光这一项就要半小时。

于是我把这套流程全自动化了。

部署完成后，我每天上午 10 点会收到飞书群里的一条汇总消息，里面会列出昨天监控的公众号更新了哪些文章、大致讲了什么内容、有哪些热点值得关注。所有文章的标题、发布时间、链接、正文都会自动写入飞书多维表格，之后想复盘、筛选、搜索都很方便。

把重复性工作交给机器，把时间留给更有价值的事情。

## 一、这套系统由哪几部分组成

整套方案包含三个核心模块：

1. **wewe-rss**：公众号内容的「眼睛」。它通过微信读书账号登录，定时抓取指定公众号的新文章。

2. **Python 同步脚本**：每天运行一次，把 wewe-rss 中「昨日」的文章提取出来，补全正文，生成 Excel/CSV，再写入飞书多维表格。

3. **飞书群消息脚本**：同步结束后，在飞书群发一条汇总消息，说明今天抓取了多少篇、是否有失败。

数据在各环节之间是这样流转的：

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

### 1.1 WorkBuddy 在这个流程中承担什么职责

把 RSS 采集、脚本处理、飞书存储、消息通知拆开来看，每个工具单独使用时很难自动衔接、统一管控。WorkBuddy 就像这套流程的「管家」，把零散工具整合起来统一调度，具体能做这些事：

+ 统一管理定时任务：不用在 Windows 计划任务里层层点选，直接在 WorkBuddy 里填好执行时间、目标脚本和运行目录即可。

+ 自动注入隐私配置：飞书密钥、表格 ID 等敏感信息统一以环境变量形式保存，运行脚本时自动带入，避免私密信息硬编码在代码里。

+ 集中查看执行记录：脚本运行成功或报错，直接在自动化记录页面查看，无需翻阅系统日志排查。

+ 打通多种工具联动：不仅能运行 Python 脚本，还能调用 Docker、飞书命令行工具，也能自动生成 Obsidian 笔记。后续若想搭建「抓取内容 → 同步表格 → 推送群消息 → 自动生成日报」的完整链路，都能靠它一站式编排。

+ 流程打包复用：调试好一套自动化后，可打包成专属 Skill 模板。换设备或给别人部署时，直接导入模板，无需从零开始配置。

简单概括：wewe-rss 负责抓素材，Python 脚本负责清洗转发，飞书负责存储和查看，群消息负责推送提醒，而 WorkBuddy 作为核心调度工具，串联全部环节，让整套流程定时全自动运行。

## 二、开工前的准备

### 2.1 需提前准备的内容

### 2.2 安装 WorkBuddy 并接入飞书连接器

1. 下载 WorkBuddy 客户端并完成安装。

2. 打开 WorkBuddy，进入「连接器」页面。

3. 找到「飞书」连接器，点击「授权」。

4. 用飞书扫码登录，授权 WorkBuddy 访问你的飞书账号。

5. 授权成功后，WorkBuddy 会自动安装 lark-cli 等命令行工具，后续解析飞书表格 URL、同步记录都会用到。

![](img/f52c0ec166ccc3958f34701be3bf4e68.png)

接入飞书连接器后有什么好处？

+ 可以直接在 WorkBuddy 里用大白话对它说「把这篇文章同步到飞书多维表格」，它会自动帮你调用 lark-cli。

+ 飞书表格的 base_token、table_id 可以通过 lark-cli base +url-resolve 命令一键解析，无需手动查找。

+ 自动化任务里可以直接使用 WorkBuddy 内置的 Python 环境，不必自己配虚拟环境。

> ⚠️ 提醒：WorkBuddy 的飞书连接器授权的是当前登录的飞书账号。如果你同时有飞书个人版和企业版，请确保授权的是你打算用来存表格的那个账号。

---

注：如果不想手动一步步操作，可以借助 WorkBuddy 来自动化完成。下载下面的文件，发给 WorkBuddy 即可，它会引导你一步步操作。

如想了解更多细节，可继续阅读后续章节。

> 过程中遇到问题，也可以发给 WorkBuddy 来解决。

>

> 每个人的电脑环境、路径都不一样。遇到问题，可以直接问 WorkBuddy，让它去解决。

>

> 必要时需要切换成「完全访问权限」，让它能直接执行命令。

>

> 若想修改飞书群推送消息的格式，也可以让 WorkBuddy 帮你改。

![](img/adcbdbaff7941757d6d075cc55f708d1.png)

可下载版本：wewe-rss 公众号监控雷达 — WorkBuddy 执行手册

![](img/92994acd3eaf89297efd63248f3794de.png)

wechat-rss-radar-SKILL.md

### 2.3 关于安装路径的一点建议

我习惯把安装目录和项目目录分开，尽量不往 C 盘塞东西：

+ 安装包放：D:\tool

+ 安装目录放：D:\installlist

+ 项目目录放：F:\workbuddy_file\<日期>\wewe-rss

你可以按自己的习惯来，但建议项目目录和 Docker 数据卷放在同一个磁盘，这样以后备份和迁移会方便很多。

**为什么要特别强调路径？**

因为 Docker 的 volumes 映射会把容器里的数据落到本机硬盘上。如果项目目录在 D 盘，Docker 数据却写到了 C 盘，一旦系统重装，数据很容易丢。统一放在 D 盘或 F 盘，备份时只需复制整个项目文件夹即可。

### 2.4 安装 Docker Desktop

1. 从 Docker 官网下载 Windows 版安装包。

2. 安装时勾选「使用 WSL 2 而不是 Hyper-V」。

3. 安装完成后重启电脑。

4. 打开 Docker Desktop，首次启动会比较慢，等左下角状态变成绿色小鲸鱼即可。

![](img/b2291aa7c19da7490269eef1f930ca76.png)

> WSL2 是 Windows 的 Linux 子系统，Docker Desktop 借此运行 Linux 容器。安装时 Docker 可能会提示安装 WSL2 内核更新包，按提示下载安装即可。安装完成后，打开 PowerShell 输入 `wsl -l -v`，能看到 docker-desktop 和 docker-desktop-data 两个发行版就说明成功了。

### 2.5 设置 Docker Desktop 开机自启

这样重启电脑后，wewe-rss 会自动启动，无需每次手动开启。

1. 打开 Docker Desktop 设置 → General。

2. 勾选「Start Docker Desktop when you sign in to your computer」。

![](img/d8ac11b8b4b7960d15b1761786e1b853.png)

或通过配置文件修改（可选）：

```
{
  &quot;AutoStart&quot;: true
}
```

配置文件路径一般在：

```
%APPDATA%\Docker\settings-store.json
```

> ⚠️ 提醒：如果你手动执行过 `docker compose down` 或 `docker stop wewe-rss`，即使 Docker 设置了开机自启，该容器也不会自动恢复，需要重新执行一次 `docker compose up -d`。

## 三、部署 wewe-rss

### 3.1 创建项目目录

在你想存放项目的地方新建一个名为 wewe-rss 的文件夹，路径示例：<你的项目目录>/wewe-rss

我实际使用的是：

```
F:\workbuddy_file\2026-06-26-15-07-39\wewe-rss
```

你可以换成自己的路径。

**小建议**：目录名最好不要用中文，也尽量不带空格，避免后续在命令行操作时出问题。例如用 `wewe-rss` 比用 `微信公众号监控` 更稳妥。

### 3.2 创建 docker-compose.local.yml

在项目目录下新建一个文件，命名为 `docker-compose.local.yml`，内容如下：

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

逐行解释一下：

+ `image: cooderl/wewe-rss-sqlite:latest`：使用 SQLite 版本的 wewe-rss 镜像，无需额外安装 MySQL/PostgreSQL，更省事。

+ `ports: - 3000:4000`：把容器内的 4000 端口映射到本机的 3000 端口，这样访问 `http://localhost:3000` 即可打开 wewe-rss。

+ `AUTH_CODE=123567`：wewe-rss 后台的授权码，登录后台时会用到，可以改成任意数字。

+ `FEED_MODE=fulltext`：这一行非常关键。开启全文模式后，RSS feed 里会包含文章正文的 HTML，后面的 Python 脚本才能直接获取正文，无需单独抓取文章页面。

+ `ENABLE_CLEAN_HTML=true`：让 wewe-rss 清理正文 HTML，去掉一些冗余样式，拿到的结果会更干净。

+ `volumes: - ./data:/app/data`：把容器内的数据库持久化到本机的 `./data` 文件夹，这样即使容器被删，数据也不会丢。

+ `restart: unless-stopped`：只要容器不是被你手动停止的，Docker 重启后它会自动启动，无需每次手动拉起。

### 3.3 启动 wewe-rss

在项目目录下打开终端（Git Bash、PowerShell、CMD 都可以），执行：

```
docker compose -f docker-compose.local.yml up -d
```

第一次启动会下载镜像，请耐心等待。看到类似 `Container wewe-rss Started` 即表示成功。

**命令说明：**

+ `docker compose`：Docker 的编排命令，用于管理多容器应用。

+ `-f docker-compose.local.yml`：指定使用哪个配置文件。如果文件名就是 `docker-compose.yml`，可以不写 `-f`。

+ `up -d`：启动服务并在后台运行（守护进程模式），关掉终端容器也仍在运行。

### 3.4 验证服务是否启动

打开浏览器，访问：

```
http://localhost:3000/dash
```

如果看到登录页面，说明服务已经跑起来了。

![](img/91f8f6411ab133dd102a558853c2de47.png)

首次登录需要输入授权码，即你在 `docker-compose.local.yml` 中设置的 `AUTH_CODE`，默认是：

```
123567
```

输入后即可进入后台。

**验证容器状态的命令：**

```
docker ps
```

看到 wewe-rss 状态为 `Up` 就是正常。如果状态是 `Exited`，说明容器退出了，可以用 `docker logs wewe-rss` 查看报错原因。

> ⚠️ 提醒：如果打不开 `localhost:3000`，先检查 Docker Desktop 是否在运行，再执行 `docker ps` 看看 wewe-rss 容器是不是 `Up` 状态。

> ⚠️ 提醒：如果 3000 端口被其他程序占用，可以把 `docker-compose.local.yml` 中的 `3000:4000` 改成 `8080:4000`，然后用 `http://localhost:8080/dash` 访问。

> wewe-rss 的容器名是 `wewe-rss`，数据库文件在 `./data/wewe-rss.db`。即使容器被删除，只要 `data` 文件夹还在，重新执行 `docker compose up -d` 就能把数据恢复回来。

---

## 四、登录微信读书并添加公众号

### 4.1 进入账号管理页面

登录 wewe-rss 后台后，点击左侧菜单的「账号管理」，或直接在浏览器访问：

```
http://localhost:3000/dash/accounts
```

![](img/56051400cf4fde53e7860d5f1eeeb39b.png)

### 4.2 添加微信读书账号

1. 点击「添加账号」按钮。

2. 会弹出一个二维码。

3. 用微信扫一扫，授权登录。

> ⚠️ 提醒：微信读书账号的登录态没有固定过期时间，一般几天左右。如果发现文章不更新了，回到这个页面重新扫码登录。

wewe-rss 是通过微信读书账号间接获取公众号文章的。微信读书和微信公众号是互通的，你在微信读书里能订阅的公众号，wewe-rss 就能帮你监控。所以扫码时一定要使用能正常登录微信读书的那个微信号。

### 4.3 添加公众号

1. 账号添加成功后，点击左侧菜单「订阅源」。

2. 点击「添加」。

3. 输入你想监控的公众号名称，或直接粘贴一篇公众号文章链接。

4. 系统会自动识别出公众号，点击确认添加。

![](img/29df1f38866d412652d0be2d731c8658.png)

添加成功后，wewe-rss 会开始抓取该公众号的历史文章。等几分钟刷新页面，就能看到文章列表了。

> ⚠️ 提醒：wewe-rss 抓文章需要一点时间，刚添加完别急着运行同步脚本，先等 5–10 分钟，确认后台有文章了再说，不要频繁刷新。

---

## 五、创建 Python 虚拟环境并安装依赖

### 5.1 创建虚拟环境

建议在项目目录下创建一个虚拟环境，不要把包安装到系统 Python 里，避免把系统环境搞乱。

在项目目录下执行：

```
python -m venv .venv
```

**虚拟环境是什么？**

简单说，虚拟环境就是 Python 的一个独立「小房间」，你在里面安装的库不会影响到系统 Python 或其他项目。比如项目 A 需要 requests 2.28，项目 B 需要 requests 2.20，有了虚拟环境就不会冲突，各用各的，互不干扰。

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

虚拟环境启动后，终端提示符前会显示 (.venv)，这就代表你已切换到这个独立的工作空间。

**激活不成功时通常由以下原因导致：**

+ PowerShell 的执行策略拦截：若遇到「无法加载脚本」的报错，请先运行 Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser，再次尝试激活即可。

+ 目录路径含有中文或空格：推荐使用纯英文路径作为项目文件夹，可规避不少诡异错误。

### 5.3 安装依赖

进入虚拟环境之后，接下来安装所需的第三方库：

```
pip install pandas requests beautifulsoup4 openpyxl lxml
```

各个库的作用如下：

+ pandas：负责读写 Excel 与 CSV 文件。

+ requests：用于访问 wewe-rss 本地接口以及飞书开放平台的 API。

+ beautifulsoup4 配合 lxml：将网页 HTML 内容转换为纯文本。

+ openpyxl：用于生成 Excel 文档。

> 💡 提醒：若 pip 下载速度较慢，建议切换到国内镜像源，例如清华大学源：

```
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pandas requests beautifulsoup4 openpyxl lxml
```

> 📝 备注：若你正在使用 WorkBuddy 自带的 Python 环境，上述库可能已预装。可运行 python -c "import pandas, requests, bs4, openpyxl, lxml" 进行检查，若未出现报错则表示已安装，无需重复操作。

---

## 六、创建飞书多维表格

### 6.1 新建多维表格

1. 启动飞书应用，切换到「多维表格」模块。

2. 新建一张多维表格，名称可设为「公众号文章选题库」。

3. 移除默认字段，按照下表新建所需字段：

在飞书多维表格中，直接输入需求描述，即可快速生成对应的多维表格结构。

![](img/ba3e829286ab1ba67bb2f3d33f3a0c64.png)

![](img/7d2d8ba5472fc7cd1143039ce33b173f.png)

> ⚠️ 提醒：表格字段名称必须与脚本中定义完全一致，重点核对「文章ID」「公众号」「标题」「发布时间」「封面图」「文章链接」「正文文本」「抓取时间」「更新时间」等字段，命名不匹配会导致同步报错。

**关于字段类型的几点设置建议：**

+ **文章ID**：应设为文本类型，切勿选数字类型，因微信文章 ID 可能包含字母或特殊符号，属于字符串。

+ 「发布时间」「抓取时间」「更新时间」三个字段均选择「日期时间」类型，便于飞书按时间进行排序与筛选，日后检索更高效。

+ **封面图**与**文章链接**：设置为超链接类型，点击即可直接跳转打开。

+ **正文文本**：选择文本类型就行。需注意飞书文本字段存在字符数上限（约 5 万字符），超长文章会被截断，但完整内容已保存在本地 CSV 或 SQLite 中，所以不影响使用。

### 6.2 获取表格的 base_token 和 table_id

运行同步脚本需要获取两个关键参数：base_token 与 table_id。

**方式一：使用 lark-cli 解析链接（推荐，前提是已安装 WorkBuddy 并接入飞书连接器）**

如果你已经安装了 WorkBuddy 并成功接入飞书连接器，可以直接执行：

```
lark-cli base +url-resolve --url &quot;&lt;你的飞书表格URL&gt;&quot; --as user
```

执行后会返回类似结果：

```
{
  &quot;base_token&quot;: &quot;Jymfb8GFxaubydsLcgicQnOdnCe&quot;,
  &quot;table_id&quot;: &quot;tblXCfGNUH8if6pC&quot;
}
```

**方式二：从 URL 中直接提取**

飞书多维表格的访问链接格式如下：

```
https://a0e3bazi4ho.feishu.cn/wiki/YewUwZw3xi9gOAkXLVOcf97Dnrh?table=tblXCfGNUH8if6pC&amp;view=vew5AW58lU
```

+ 紧跟 table= 之后的字符串即为 table_id。

+ base_token 不会直接出现在 URL 中，需点击浏览器地址栏上方区域，或借助飞书开发者工具进行查看。

[配图：飞书表格 URL 中 table_id 的位置标注]

请将这两个数值记下，稍后将填入脚本中。

> 📌 说明：base_token 是多维表格文件的唯一标识，类似表格的「身份证」；table_id 则是文件内某个子表的编号。由于一个多维表格文件可包含多个子表，写入数据前务必核对 table_id 是否对应目标子表。

> 查看 base_token 的方法：在飞书网页版打开多维表格，按 F12 调出开发者工具，切换至 Network 面板，刷新页面，定位一个以 bitable/v1/ 开头的请求，其请求 URL 中即可找到 base_token 参数。更简便的做法是在 WorkBuddy 中执行 lark-cli base +url-resolve 命令进行解析。

---

## 七、配置 Python 同步脚本

本章将引导你完成 Python 同步脚本的全流程配置，主要包括四个步骤：创建目录、复制脚本、编写 .env 配置文件、安装依赖，最后进行测试运行。

### 7.1 创建 scripts 目录和 .env 文件

打开终端，进入你的项目目录，然后创建 scripts 文件夹：

```
cd &lt;你的项目目录&gt;/wewe-rss
mkdir scripts
```

项目目录结构将如下所示：

```
wewe-rss/
├── data/                        # wewe-rss 数据库（容器自动创建）
├── docker-compose.local.yml
├── scripts/                     # 本章节创建的 Python 脚本放这里
└── topic-lib/                   # 脚本运行后生成的本地选题库（自动创建）
```

接着，在项目根目录新建一个空白的 .env 文件，稍后将所有敏感配置写入其中：

```
type nul &gt; .env
```

> .env 文件用于存储 base_token、table_id、chat_id 等敏感配置项。

### 7.2 创建 build_topic_lib.py

在 scripts 文件夹中新建 build_topic_lib.py，完整代码如下，可直接复制使用：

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

别被这段代码吓到，根本没必要一行行去啃。你只要盯着两点就行：第一，.env 文件里的参数填得对不对；第二，wewe-rss 服务是不是正常跑着。只要这两点没问题，后面的流程程序会自动帮你搞定。

### 7.3 程序各个模块分工

为了让你心里有底，我把代码拆成几块来简单说说：

**为什么得从两个渠道读数据？**

- wewe-rss.db 已经记好了文章标题、发布时间、公众号等元数据，直接走 SQL 查询最快。
- 不过数据库里的正文不一定完整，程序会再次请求 http://localhost:3000/feeds/{mp_id}.atom?mode=fulltext，从 RSS 源里把完整正文 HTML 拿过来。这样正文更齐全，又不需要爬取微信文章页面，能降低被封号的风险。

### 7.4 设置 .env 文件

打开项目根目录下的 .env 文件，参照下方模板填写，把每个值都换成你自己的：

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

参数填法说明：

> 小提示：.env 文件里不用加引号，直接写 KEY=VALUE 即可，比如 FEISHU_TABLE_ID=tblXCfGNUH8if6pC。

### 7.5 添加 Python 依赖库

程序运行需要几个第三方 Python 包。为了不污染系统 Python，建议单独新建一个虚拟环境。

**第一步：新建独立环境**

在项目目录下执行：

```
python -m venv .venv
```

如果你用的是 WorkBuddy 的隔离 Python 环境，路径可能是：

```
C:\Users\&lt;你的用户名&gt;\.workbuddy\binaries\python\versions\3.13.12\python.exe -m venv .venv
```

**第二步：激活虚拟环境**

Windows PowerShell：

```
.venv\Scripts\Activate.ps1
```

Windows CMD：

```
.venv\Scripts\activate.bat
```

激活成功后，命令行提示符前面会出现 (.venv) 标记。

**第三步：安装所需依赖**

```
pip install pandas requests beautifulsoup4 openpyxl lxml
```

若你使用的是 WorkBuddy 的 Python 环境，推荐使用完整路径：

```
.venv\Scripts\pip.exe install pandas requests beautifulsoup4 openpyxl lxml
```

下面简单说明一下这些依赖包各自的用途：

### 7.6 核对飞书多维表字段

运行程序前，请务必核对飞书多维表格中的字段名称是否与程序一致。如果第六章已经完成表格搭建，这里只需快速核对即可：

字段名称若与程序不匹配，同步过程会出错。最稳妥的办法是直接复制程序中的字段名，在飞书里原样新建。

### 7.7 手动执行一次程序

所有准备工作就绪后，在项目根目录下执行：

```
.venv\Scripts\python.exe scripts\build_topic_lib.py
```

若运行正常，你会看到类似下方的日志输出：

```
2026-06-29 08:00:00 [INFO] [Run] 处理昨日文章: 2026-06-28 00:00:00 ~ 2026-06-29 00:00:00
2026-06-29 08:00:00 [INFO] [Run] 共找到 X 篇昨日文章
2026-06-29 08:00:01 [INFO] [Feed] 获取公众号 feed: xxx (limit=50)
2026-06-29 08:00:02 [INFO] [Feishu] 创建记录: xxx
2026-06-29 08:00:05 [INFO] [Done] 检查 X 篇，本地成功 X 篇，飞书同步失败 0 篇
```

与此同时，项目目录中会生成以下文件：

+ topic-lib/topic_library.xlsx

+ topic-lib/topic_library.csv

+ topic-lib/topic_library.db

+ topic-lib/backups/topic_library_YYYYMMDD.xlsx（每日备份）

打开 Excel 或飞书多维表格，确认文章是否已成功同步。

### 7.8 程序运行逻辑拆解

首次运行和平时运行有什么不同？

**为什么程序只处理昨天的文章？**

wewe-rss 会持续抓取新的公众号文章，若每天都全量同步，飞书表格会不断膨胀，历史数据也没有必要重复处理。只同步前一天的文章，既能防止遗漏，又能避免无效操作。

**如果昨天没有新文章，该怎么办？**

程序会正常退出，日志中显示「昨日无新文章」，不会报错，也不会在飞书表格中新增空白记录。这属于正常现象，无需担心。

### 7.9 常见问题排查

## 八、设置飞书群消息推送（使用 WorkBuddy 可跳过此章）

本章将手把手教你从零开始创建一个飞书企业自建应用机器人，将其拉入群聊，并使用 Python 脚本向群内发送消息。最后，我们还会把它接入同步流程，实现每日同步完成后自动发送报告。

### 8.1 新建飞书群聊

1. 启动飞书客户端。

1. 点击左上角的「+」，选择「创建群聊」。

1. 群聊名称可设为「公众号监控日报」。

1. 群建好之后，暂时不必记录 chat_id，创建机器人之后会再获取。

### 8.2 创建飞书企业自建应用

1. 访问飞书开放平台：https://open.feishu.cn/

1. 使用飞书账号扫码或密码登录。

1. 登录后，点击页面顶部或左侧的「开发者后台」。

1. 进入开发者后台页面，点击「创建企业自建应用」。

1. 输入应用名称，例如「公众号监控机器人」。

1. 应用类型选「企业自建应用」。

1. 点击「创建应用」。

1. 完成后，会自动跳转到应用详情页。

![](img/d150982a4f354a4ae0c12206703ed45a.png)

### 8.3 拿到 App ID 与 App Secret

1. 在应用详情页左侧菜单中，点击「凭证与基础信息」。

1. 页面右侧会展示：

+ **App ID**：类似 cli_xxxxxxxxxxxxxx

+ **App Secret**：点击「查看」按钮即可显示，是一串随机字符

1. 将这两个值复制保存，稍后需要填入 .env 文件。

![](img/2c47d806ffddf4e3ebc7a2965a2fe9de.png)

> ⚠️ 提醒：App Secret 非常敏感，请勿外泄。建议仅保存在本地 .env 文件中，不要截图上传到网络，也不要直接写进代码里。

### 8.4 为应用开通所需权限

1. 在应用详情页左侧菜单中，点击「权限管理」。

1. 在权限管理页面，搜索并勾选以下两项权限：

+ im:chat:readonly（读取群聊信息）

+ im:message:send_as_bot（以机器人身份发消息）

1. 勾选完成后，点击页面底部的「批量开通」或「保存」。

![](img/60d08deb1eacdc74481dae29db0a6a01.png)

**开通权限后还需要做什么？**

如果是企业版飞书，通常需要管理员审批这些权限。若应用权限一直停留在「待审核」状态，请联系公司飞书管理员审核通过。否则机器人无法发消息，白费力气。

### 8.5 发布应用版本

1. 在应用详情页左侧菜单中，点击「版本管理与发布」。

1. 点击「创建版本」。

1. 版本号填写 1.0.0，更新说明可写「公众号监控机器人首次发布」。

1. 点击「保存」，再点击「申请发布」。

1. 等待管理员审核通过（若你本身就是管理员，可以直接通过）。

![](img/a485905323ab05b6e726665c08af5e87.png)

### 8.6 将机器人拉入群聊

1. 打开刚才创建的飞书群「公众号监控日报」。

1. 点击群右上角的「···」或「群设置」。

1. 找到「群机器人」或「机器人」入口，点击进入。

1. 点击「添加机器人」。

1. 在机器人列表中找到你创建的自建应用「公众号监控机器人」。

1. 点击「添加」。

1. 添加成功后，群内会提示「公众号监控机器人」已加入群聊。

![](img/574bb06f01146f54b89705796f038ff5.png)

> 只有机器人成功入群之后，才能获取 chat_id。如果通过接口查询不到 chat_id，请先确认机器人是否真的已经进群，避免在查询环节浪费时间。

### 8.7 获取 chat_id

机器人进群后，你需要知道群聊的 chat_id。下面介绍两种方法，推荐使用第二种，最简单。

#### 方法一：通过飞书 Open API 查询群 ID

**步骤 1：获取 tenant_access_token**

打开终端，执行以下 curl 命令（将 <你的AppID> 和 <你的AppSecret> 替换为实际值）：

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

复制返回结果中的 tenant_access_token 值。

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

找到对应群聊名称的 chat_id，并复制保存。

#### 方法二：运行脚本发送测试消息（推荐）

更便捷的方式是直接运行发送消息的脚本。如果群里收到了消息，说明 chat_id 正确。具体操作见 8.9 节。

### 8.8 创建发送飞书消息的脚本

在 scripts 目录下创建 send_feishu_msg.py，完整代码如下：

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

这段代码的核心逻辑可以拆解为三步：首先，从本地环境变量或 .env 文件里抓取飞书应用的 App ID、App Secret 以及目标群聊 ID；接着，凭借这两个凭据向飞书服务端换取一个有效期两小时的 tenant_access_token；最后，拿着这个令牌调用消息发送接口，将内容推送到指定的群聊中。

### 8.9 更新 .env 配置文件

在项目根目录下的 .env 文件中，追加以下三行配置：

```
# 飞书自建应用配置（用于 send_feishu_msg.py 群消息推送）
FEISHU_APP_ID=cli_xxxxxxxxxxxxxxxx
FEISHU_APP_SECRET=your_app_secret_here
FEISHU_CHAT_ID=oc_xxxxxxxxxxxxxxxx
```

各参数填写说明如下：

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

参考下面这个完整的 .env 写法：

### 8.10 发送测试消息

切换到项目根目录，运行下面这条命令：

```
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;测试消息：公众号监控机器人已上线&quot;
```

只要飞书群里成功收到这条测试消息，就代表消息推送的整条链路已经正常打通。

![](img/5ff421ebf1e3c2c7cb537e9d3bd77ef9.png)

> ⚠️ 提醒：发送不成功时，优先排查应用是否已开通 im:message:send_as_bot 权限，并确认机器人确实已加入目标群聊。

> ⚠️ 提醒：飞书个人版与企业版的接口略有差异，个人版部分权限可能受限，推荐使用企业版或飞书试用企业。

> ⚠️ 提醒：tenant_access_token 的有效期为两小时，不过脚本每次发消息前都会自动重新申请，无需人工维护。正式部署后，token 的刷新机制由脚本自动处理，你完全可以忽略这个细节。

### 8.11 把群消息接入同步流程

build_topic_lib.py 与 send_feishu_msg.py 目前都可以独立运行。下一步，我们要把飞书群消息接入日常同步流程，实现每天同步结束后自动推送一条结果报告。

最直接的做法，是在 WorkBuddy 的自动化规则里配置两条执行命令：

```
.venv\Scripts\python.exe scripts\build_topic_lib.py
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;公众号选题库同步完成&quot;
```

若希望推送的内容更丰富（例如包含当天同步了多少篇文章），可以编写一个简单的 bat 批处理文件 run_daily.bat：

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

之后，在 WorkBuddy 自动化任务中只需调用这一行即可：

```
run_daily.bat
```

> ⚠️ 提醒：WorkBuddy 自动化的具体配置方法，将在第九章中详细说明。此刻只需明白，同步脚本与群消息脚本需要配合运行即可。

### 8.12 常见问题排查

---

## 九、设置每日自动运行

### 9.1 方案一：WorkBuddy 自动化（推荐）

如果你正在使用 WorkBuddy，最便捷的方式是直接新建一个自动化任务：

1. 启动 WorkBuddy，进入自动化管理页面。

2. 点击新建，任务名可设为「wewe-rss 公众号选题库每日更新」。

3. 设置定时触发，固定在每天早上 8 点执行。

4. 工作目录指向你的项目文件夹：<你的项目目录>\wewe-rss。

5. 填写执行命令：

```
&lt;你的Python解释器路径&gt; scripts\build_topic_lib.py
```

若使用了虚拟环境，命令应写作：

```
&lt;你的项目目录&gt;\wewe-rss\.venv\Scripts\python.exe scripts\build_topic_lib.py
```

若还需要群消息推送，可以在执行完上述命令后，追加一步来发送运行报告：

```
.venv\Scripts\python.exe scripts\send_feishu_msg.py &quot;公众号选题库同步完成&quot;
```

#### 9.1.1 WorkBuddy 自动化详细配置步骤

下面我们拆解一下，在 WorkBuddy 里逐步搭建这个自动化任务：

**步骤 1：进入自动化管理**

在 WorkBuddy 的左侧栏或顶部导航栏，找到「自动化」或「Automations」入口并点击。

**步骤 2：创建自动化任务**

点击「新建自动化」或「创建自动化」。

**步骤 3：完善基本信息**

+ 名称：wewe-rss 公众号选题库每日更新

+ 描述（可选）：每天早上 8 点，从 wewe-rss 抓取前一天的公众号文章，将其同步至飞书多维表格，并将结果推送到飞书群。

+ 状态：ACTIVE（启用）

**步骤 4：配置触发器**

类型选「定时任务」或「Recurring」，规则填写 RRULE:FREQ=DAILY;BYHOUR=8;BYMINUTE=0;BYSECOND=0，或者直接在界面选择「每天」，时间设为「08:00」。

**步骤 5：指定工作目录**

这一点非常关键，因为 WorkBuddy 运行脚本时，默认目录可能并非你的项目路径。必须手动把它改为：

```
&lt;你的项目目录&gt;\wewe-rss
```

例如：

```
F:\workbuddy_file\2026-06-26-15-07-39\wewe-rss
```

**步骤 6：输入执行命令**

在命令输入框中填写：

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

&amp; &quot;&lt;LARK_CLI_PS1&gt;&quot; im +messages-send --chat-id <FEISHU_CHAT_ID> --as bot --text $msg

# wewe-rss 部署与选题库同步命令手册

这里收集了 wewe-rss 的常用操作指令，包括生成选题库、向飞书推送消息、配置定时任务相关环境变量，以及使用 Docker 启动、查看状态、输出日志和停止服务。需要哪条就复制哪条，即可快速上手。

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
```

依次执行这些命令，就能打通脚本运行与容器部署的完整流程，定时同步也能稳定落地。如需做调整，请记得同步修改环境变量与 Cron 表达式。