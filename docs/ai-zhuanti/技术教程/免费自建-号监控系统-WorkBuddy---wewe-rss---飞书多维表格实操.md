# 免费自建👸号监控系统：WorkBuddy + wewe-rss + 飞书多维表格实操

我是XXX，平时研究 AI Agent 提效和👸号内容变现，也是机械工业出版社《DeepSeek超简单入门》的作者。今天分享一套我常用的🛰️👸号更新监控方案，全程免费，基本不要求编程能力。

你有没有过这样的早晨：关注的号太多，🛰️里全是红点，根本不知道哪篇值得读；想复盘几个对标账号的发文，只能一个个点进主页翻历史；老板让你每天整理行业大号的文章，你只好手动复制标题、链接、正文，一张 Excel 表磨蹭半小时。

所以我把这套活儿自动化了。现在每天早上10点，飞书群会自动收到一条推送：昨天监控的公号更新了哪些文章、每篇大概讲什么、有没有值得关注的热点。同时，所有文章的标题、发布时间、链接和全文都会自动沉淀到飞书多维表格，后续想检索、筛选、回溯都非常轻松。

听起来很技术？别担心，WorkBuddy 可以把安装步骤接管过去，一步一步带你完成。下面进入正题。

## 一、整体方案拆解

这套方案由三个模块构成：

- wewe-rss：盯住🛰️👸号的“眼睛”。它通过🛰️读书账号登录，定时抓取👸号文章。
- Python 同步脚本：每天自动运行，把 wewe-rss 中的昨日文章取出，补全正文，生成 Excel/CSV，再同步到飞书多维表格。
- 飞书群消息脚本：同步结束后向飞书群发送消息，说明本次抓取篇数和是否有失败。

数据流向：🛰️👸号 → wewe-rss（本机 3000 端口） → Python 同步脚本（每日 08:00 执行） → 本地 Excel / 本地 CSV / 飞书多维表格 → 飞书群消息。

### 1.1 WorkBuddy 在这里扮演什么角色

如果没有统一调度，这几个环节很难自动衔接。WorkBuddy 扮演的是总调度角色，把所有工具按流程串起来。具体能做什么：

- 定时任务不用再进 Windows 计划任务一层层点菜单，直接在 WorkBuddy 里填执行时间、脚本路径和运行目录。
- 飞书密钥、表格 ID 这类敏感信息统一放到环境变量里，脚本运行时自动代入，不会硬编码在代码中。
- 脚本跑完是成功还是报错，直接在自动化记录页面就能看到，省去到处翻日志的时间。
- 除了运行 Python 脚本，WorkBuddy 还能调用 Docker、飞书命令工具，甚至生成 Obsidian 笔记。以后想搭建“抓取内容→同步表格→推送群消息→自动生成日报”的完整链路，也可以在这一站式编排。
- 调好的流程能打包成 Skill 模板，换设备或给别人部署时直接导入，不必从零再来。

简单来说：wewe-rss 承担采集，Python 脚本承担清洗和传输，飞书承担存储展示，群消息承担提醒，WorkBuddy 则居中调度，让整条流水线自动按时跑起来。

## 二、开工前的准备事项

### 2.1 需要准备什么

如果不想手动一步步操作，可以下载随附的 wechat-rss-radar-SKILL.md 文件，发给 WorkBuddy，它会引导你走完安装流程。想了解细节可继续往下读；过程中遇到问题，也可以交给 WorkBuddy 解决。

### 2.2 安装路径怎么规划更好

我不想把东西都堆在 C 盘，一般是分开放：安装包放 D:\tool，安装目录放 D:\installlist，项目目录放 F:\workbuddy_file\<日期>\wewe-rss。你可以按自己习惯改，但建议项目目录与 Docker 数据卷放在同一个盘。因为 Docker 的 volumes 映射会把容器数据写到本机硬盘，如果项目在 D 盘而数据在 C 盘，重装系统时会很危险。统一放在 D 盘或 F 盘，备份时复制整个项目文件夹即可。

### 2.3 安装 Docker Desktop 并启用 WSL2

先去 Docker 官网下载 Windows 版安装包，地址是 https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe。安装时勾选 Use WSL 2 instead of Hyper-V，装完重启电脑。第一次打开 Docker Desktop 可能会等一阵，看到左下角变成绿色小鲸鱼就代表正常。WSL2 是 Windows 的 Linux 子系统，Docker Desktop 靠它运行 Linux 容器。若安装时提示更新 WSL2 内核，按提示操作。完成后在 PowerShell 执行 wsl -l -v，能看到 docker-desktop 和 docker-desktop-data 两个发行版，就说明环境没问题。

### 2.4 设置 Docker Desktop 开机自启

这样重启电脑后，wewe-rss 就能自动跟着启动，不用每次手动打开。在 Docker Desktop 的设置里，进入 General，勾选 Start Docker Desktop when you sign in to your computer。也可以编辑配置文件 %APPDATA%\Docker\settings-store.json，加入：

```json
{
  "AutoStart": true
}
```

注意，如果你手动执行过 docker compose down 或 docker stop wewe-rss，即使开了自启，容器也不会恢复，需要再运行一次 docker compose up -d。

### 2.5 安装 WorkBuddy 并接入飞书连接器

下载并安装 WorkBuddy 客户端，打开后进入「连接器」页面，找到「飞书」，点击「授权」，用飞书扫码登录。授权后 WorkBuddy 会自动安装 lark-cli 等命令行工具，之后解析飞书表格 URL、同步记录都会用到。连上飞书有几个好处：第一，可以直接用日常语言告诉 WorkBuddy“把这篇文章同步到飞书多维表格”，它会自动调 lark-cli 执行；第二，base_token、table_id 用 lark-cli base +url-resolve 就能一键解析，不用手动找；第三，自动化任务可以直接使用 WorkBuddy 的 Python 环境，省去自己配虚拟环境的步骤。提醒：WorkBuddy 授权的是当前登录的飞书账号，如果你同时有个人版和企业版，记得选准备存表格的那个账号。

## 三、部署 wewe-rss

### 3.1 创建项目目录

在想要的位置新建一个 wewe-rss 文件夹，例如 F:\workbuddy_file\2026-06-26-15-07-39\wewe-rss。路径可以自己定，但目录名最好别用中文、别带空格，否则后续命令行操作容易踩坑，用 wewe-rss 这样的命名更稳。

### 3.2 创建 docker-compose.local.yml

在项目目录下新建 docker-compose.local.yml，写入以下内容：

```yaml
version: '3.9'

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
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

逐项说明：

- image 指定了 SQLite 版本镜像，省去额外装 MySQL/PostgreSQL。
- ports 把容器内的 4000 端口映射到本机 3000 端口，之后访问 localhost:3000 即可。
- AUTH_CODE 是后台登录授权码，可改成自己喜欢的数字。
- FEED_MODE=fulltext 会开启全文模式，RSS 源中带上正文 HTML，后面的脚本才能直接获取正文。
- ENABLE_CLEAN_HTML=true 用来清理正文里多余的样式，让结果更干净。
- volumes 将容器数据持久化到本机 ./data 目录，容器删掉数据也不丢。
- restart: unless-stopped 表示只要不是手动停止，Docker 重启后容器会自动启动。

### 3.3 启动 wewe-rss

在项目目录打开终端（Git Bash、PowerShell、CMD 均可），运行：

```bash
docker compose -f docker-compose.local.yml up -d
```

首次运行会拉取镜像，耐心等一会儿，出现类似 Container wewe-rss Started 的提示就是成功。命令拆解：docker compose 用来编排多个容器；-f 指定配置文件，如果文件名是 docker-compose.yml 可以不写；up -d 表示在后台启动服务，终端关闭后容器依然运行。

### 3.4 确认服务正常运行

打开浏览器，进入 http://localhost:3000/dash，看到登录页面说明服务已启动。首次登录需要输入授权码，就是 docker-compose.local.yml 里的 AUTH_CODE，默认是 123567。还想确认容器状态，可以执行 docker ps，看到 wewe-rss 为 Up 即正常；如果显示 Exited，用 docker logs wewe-rss 看报错。注意两点：如果 localhost:3000 打不开，先确认 Docker Desktop 在运行，再检查容器状态；如果 3000 端口被其他程序占用，可以把映射改成 8080:4000，然后访问 http://localhost:8080/dash。wewe-rss 的数据库文件位于 ./data/wewe-rss.db，即使容器被删，只要 data 目录还在，重新 docker compose up -d 就能恢复。

## 四、用🛰️读书授权并添加👸号

### 4.1 打开账号管理页

登录 wewe-rss 后台后，在左侧菜单点「账号管理」，或者直接访问 http://localhost:3000/dash/accounts。

### 4.2 添加🛰️读书账号

### 4.3 添加👸号

账号添加成功后，进入左侧「订阅源」，点「添加」，输入公号名称，或直接粘贴一篇该公号的文章链接，系统会自动识别并确认。添加后 wewe-rss 会开始抓取历史文章，等几分钟刷新页面就能看到列表。注意刚添加完别急着跑同步脚本，先等 5-10 分钟，确认后台已有数据。

## 五、准备 Python 虚拟环境与依赖

### 5.1 创建虚拟环境

虚拟环境相当于项目专属的 Python 小房间，里面装的库不会影响系统 Python，也不会和其他项目冲突。比如项目 A 需要 requests 2.28，项目 B 需要 requests 2.20，虚拟环境能各管各的。在项目目录执行：

```bash
python -m venv .venv
```

### 5.2 激活虚拟环境

按照所用的终端选择命令。Windows PowerShell 用：

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD 用：

```cmd
.venv\Scripts\activate.bat
```

Git Bash 用：

```bash
source .venv/Scripts/activate
```

激活后命令行前端会出现 (.venv)，代表已进入虚拟环境。如果 PowerShell 提示“无法加载脚本”，先执行 Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser，再试一次。路径含中文或空格也可能导致失败，所以项目目录建议用英文。

### 5.3 安装依赖

在虚拟环境中安装以下包：

```bash
pip install pandas requests beautifulsoup4 openpyxl lxml
```

各包职责：pandas 读写 Excel/CSV；requests 调用 wewe-rss 本地接口和飞书 API；beautifulsoup4 与 lxml 负责把 HTML 正文解析成纯文本；openpyxl 用于生成 Excel 文件。pip 下载慢时，可改用清华镜像源：

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pandas requests beautifulsoup4 openpyxl lxml
```

如果使用 WorkBuddy 的 Python 环境，这些包可能已经预装。执行 python -c "import pandas, requests, bs4, openpyxl, lxml" 验证，没有报错就不用再装。

## 六、创建飞书多维表格

### 6.1 新建多维表格

打开飞书，进入「多维表格」，新建一个表格并命名，例如「👸号文章选题库」。把默认字段删除，再按需要创建字段。也可以直接在飞书多维表格中输入需求，让 AI 帮你搭建表结构。字段准备完毕后，这套自动化的存储端就完成了。

先提醒一句：脚本里字段怎么写，飞书表格里的列名就得怎么设，绝对不能擅自改名。特别是「文章ID」「👸号」「标题」「发布时间」「封面图」「文章链接」「正文文本」「抓取时间」「更新时间」这几个，任何一处对不上，同步的时候都会直接报错。

字段类型上也有一些容易踩的坑：
- 「文章ID」必须选“文本”，不要用“数字”。🛰️的文章ID可能带有字母或特殊符号，纯数字类型根本存不下来。
- 「发布时间」「抓取时间」「更新时间」这三项统一选“日期时间”，这样飞书才支持按时间排序和筛选，后续查数据会顺手很多。
- 「封面图」「文章链接」建议设为“超链接”，点一下就能跳转到图片或原文。
- 「正文文本」用“文本”类型就行，不过飞书的文本列容量上限大约五万字符，超长文章会被截断。好在完整正文已经同步存进本地 CSV/SQLite，完全不影响使用。

6.2 base_token 与 table_id 的两种获取路径

同步脚本运行前需要准备好两个参数：base_token 和 table_id。

第一种方式推荐用 lark-cli 解析 URL（需要 WorkBuddy 飞书连接器）。如果已经接入连接器，直接执行：

lark-cli base +url-resolve --url "<你的飞书表格URL>" --as user

返回结果形如：

{
  "base_token": "Jymfb8GFxaubydsLcgicQnOdnCe",
  "table_id": "tblXCfGNUH8if6pC"
}

第二种方式是从 URL 中手动读取。飞书多维表格的链接通常类似：

https://a0e3bazi4ho.feishu.cn/wiki/YewUwZw3xi9gOAkXLVOcf97Dnrh?table=tblXCfGNUH8if6pC&view=vew5AW58lU

注意链接中 table=tblXCfGNUH8if6pC 这段，等号后的内容就是 table_id；而 base_token 不会出现在链接里，需要另外通过飞书开发者工具或浏览器地址栏上方的入口来查看。

（配图：飞书表格 URL 中 table_id 的位置标注）

拿到这两个值后，先保存好，后面写脚本时要用。

简单理解一下：base_token 是整个多维表格的唯一标识，相当于这份表格的“身份证号”；table_id 则表示文件内部的某一张子表。由于一个多维表格里可以放多张子表，同步前必须确认 table_id 指向的正是你想写入数据的那一张。

想手动查 base_token 的话，也有办法：打开飞书网页版里的表格，用 F12 唤起开发者调试工具，在 Network 面板刷新一次页面，然后从以 bitable/v1/ 开头的请求中找，URL 参数里就带着 base_token。当然，最推荐的还是前面提到的 lark-cli 一行命令搞定。

七、Python 同步脚本配置全流程

这一节把同步脚本从零到一配好。整体分四步：建立目录、放入脚本、填写 .env、安装依赖，最后运行一次做验证。

7.1 先建 scripts 目录与 .env

打开终端，先进入项目根目录，然后创建 scripts 文件夹：

cd <你的项目目录>/wewe-rss
mkdir scripts

完成后项目结构如下：

wewe-rss/
├── data/                        # wewe-rss 数据库，由容器自动创建
├── docker-compose.local.yml
├── scripts/                     # 本章的 Python 脚本存放位置
└── topic-lib/                   # 脚本运行后自动生成的本地选题库

接着在项目根目录新建一个名为 .env 的空文件：

type nul > .env

后面 base_token、table_id、chat_id 等敏感配置都会写进这个文件。

7.2 编写 build_topic_lib.py

在 scripts 目录下新建 build_topic_lib.py，将完整代码复制进去。

这个脚本的核心逻辑是：先把 wewe-rss 监控账号在昨天发布的文章增量拉下来，补全正文内容，落一份到本地 SQLite，同时导出 CSV/Excel 备份，最后再推到飞书多维表格。

脚本的设计原则有这几条：
- 每天运行一次，建议安排在 08:00
- 每个👸号只处理“昨天”发布的内容
- 数据源只用 wewe-rss 已有的 RSS 输出，不再抓取🛰️文章页
- 按文章 ID 在飞书表格里决定新增还是更新

配置读取的机制是：优先读环境变量；环境变量里没有，就去项目目录下的 .env 文件读取。必填项缺失时，程序会在启动阶段直接报错并提示，避免带错运行。

代码内部还实现了 HTTP 请求自动重试、SQLite 建表（自动生成 topic_articles 和 sync_log 两张表，旧库缺 link 列也会自动补齐）、时间处理等功能。文件比较长，建议直接使用完整版保存运行。

我把👸号文章自动同步到了飞书多维表格

最近写了一个小工具，用来定时把👸号文章采集到飞书多维表格。整体思路是先把昨天发布的所有文章找出来，再抓取每篇文章的完整正文，清洗后写入表格，整个过程全自动，无需手工复制粘贴。

首先，它通过 wewe-rss 的 SQLite 数据库来定位文章。连接数据库时采用只读方式，避免干扰原服务。查询条件很简单：发布时间落在昨天零点到今天零点之间，同时关联👸号表拿到👸号名称，结果按发布时间倒序排列。这样就能获得一份“昨日文章清单”。

接着是内容获取。脚本会为每个👸号单独请求 wewe-rss 的 Atom feed，并且指定 fulltext 模式，拿到的就是完整的 HTML 正文。接口默认每次最多返回 200 条，足够覆盖大多数👸号的单日更新量。解析 XML 时，会把文章 ID、标题、链接、更新时间以及正文内容提取出来，放进一个以文章 ID 为键的字典里，方便后续使用。

拿到 HTML 正文后，不可能直接塞进表格，所以需要清洗。脚本用 BeautifulSoup 把 script 和 style 标签整个移除，然后按换行符提取文本，去掉空行。如果正文太长，还会做截断处理，在结尾保留一行“内容已截断”的提示，这样既不会撑爆字段，也能让阅读者知道文章并不完整。

最后一步是同步到飞书。工具依赖 lark-cli 这个命令行程序，但不同的环境安装位置不同，所以脚本会依次检查：环境变量 LARK_CLI_PATH 是否存在且有效；系统 PATH 里能不能找到 lark-cli；若都不行，再尝试 WorkBuddy 自带的默认路径。Windows 下还会特意把命令补全成 .cmd 后缀，避免执行的是无扩展名的 shim。所有命令都通过 subprocess 运行，并解析 JSON 输出。如果返回码不是 0，会记录错误并抛出异常。

为了做到“有则更新、无则创建”，脚本先根据文章 ID 调用 lark-cli 的 record-list 接口去查一遍。这个查询条件写在一个临时 JSON 文件里，通过 @文件名的形式传给 CLI。为了防止文件名冲突，文章 ID 会被截断并替换掉特殊字符。查到 record_id 就说明记录已存在，否则创建一个新记录。构造字段时，除了文章 ID、👸号、标题、发布时间、封面图、链接和正文外，还会记录抓取时间和更新时间，方便后期管理。

最后，临时文件无论执行成功与否都会被清理，不留下垃圾数据。如果 wewe-rss 数据库不存在，或 lark-cli 始终找不到，脚本也会给出明确的报错提示，方便排查问题。整套流程可以用定时任务驱动，每天执行一次，飞书表格里就能自动积累👸号的内容仓库，非常省心。

**自动归档👸号文章：飞书同步 + Excel/CSV 导出**

做内容运营的朋友，是不是经常为👸号文章的留存和整理头疼？手动复制粘贴、转存、做表格，不仅效率低，还容易漏掉细节。其实这套流程完全可以自动化。今天我拆解一个实用的 Python 工具，它每天会自动处理👸号发布的文章，把全文抓下来、存进数据库、同步到飞书，顺便生成 Excel 和 CSV 报表，还能自动做每日备份。

先看整体流程。脚本启动后会先初始化本地数据库，确保表结构就绪。然后计算昨天的起止时间，抓取该时间段内所有👸号发布的新文章。如果昨天没有新文章，就直接记一条同步日志，更新一下导出文件，然后干净退出，不浪费任何资源。

要是有待处理的文章，脚本会按👸号 ID 进行分组，每个👸号只请求一次 Feed，请求数量会根据文章数量动态控制——至少 50 篇，同时多取 10 篇作为余量，保证覆盖完整。接下来逐篇文章处理：从 Feed 中匹配出 HTML 正文和纯文本，连同原始链接、封面图、发布时间等信息，一并写入 SQLite 数据库。如果文章 ID 已经存在，就更新标题、封面、链接和正文等字段；如果是新文章就直接插入。这里用到了 UPSERT 语法，避免重复数据。

在数据入库的同时，每篇文章还会尝试同步到飞书多维表格。这里有一个很妙的细节：为了规避命令行转义带来的坑，脚本会把 JSON 负载先写进临时文件，再调用飞书 CLI 去执行写入操作。如果记录已经有 ID，就走更新；没有则创建新记录。同步失败的 ID 会被单独记下来，方便事后排查。另外，两次同步之间故意停顿 1 秒，避免给本地服务造成太大压力。

数据保存妥当后，就是导出环节。脚本会从数据库读取全部文章，生成一份 Excel 和一份 CSV 文件，字段包括文章 ID、👸号名称、标题、发布时间（自动转成北京时间）、封面图、原文链接、正文文本、抓取时间和更新时间等，并且按发布时间倒序排列。如果 Excel 文件正被其他程序占用（比如你正打开着），脚本不会报错崩溃，而是给出警告并跳过这次写入，流程照常继续。每天它还会在备份目录生成一个以当天日期命名的 Excel 快照，方便日后追溯历史版本。

这个工具本质上是一个“全自动内容管道”：抓取、富化、存储、同步、导出，一气呵成。无论是个人知识库还是团队协作，把它挂在定时任务里，每天就能自动拿到一份干净整洁的文章归档，省下的时间干点别的不好吗？

先别被这串代码的长度吓到。它其实是一段自动化的执行流程：先把解析后的文章存下来，再生成 Excel 和 CSV，随后记录同步结果；如果中途遇到异常，也会留下错误日志并终止进程。你真正要做的准备工作只有两项：一是确认 .env 中的各项参数都对，二是确保 wewe-rss 处于运行状态。只要这两点成立，剩下的交给程序就好。

（相关截图：企业🛰️截图_17827189061213.png）

### 7.3 各环节分别承担什么职责

为什么会有两处数据来源？简单来说，wewe-rss.db 存着每篇文章的标题、发布时间、👸号等元信息，用 SQL 检索速度是最理想的；但该库里的正文有时并不完整。于是脚本会额外请求一次 `http://localhost:3000/feeds/{mp_id}.atom?mode=fulltext`，从 RSS 的全文模式下把 HTML 正文取回来。这么设计既能拿到更完整的文章内容，又不需要访问🛰️原始页面，从而降低被风控的概率。

### 7.4 编辑 .env 文件

在项目根目录中找到 .env 文件，用文本编辑器打开，然后把下面的模板粘贴进去，记得把每一项占位内容替换成你自己的真实信息：

```
# wewe-rss 服务配置
WWE_RSS_BASE=http://localhost:3000

# 飞书多维表格配置（用于 build_topic_lib.py）
FEISHU_BASE_URL=https://your-domain.feishu.cn/wiki/XXXX?table=tblYYYY&view=vewZZZZ
FEISHU_BASE_TOKEN=your_base_token_here
FEISHU_TABLE_ID=tblYYYY
FEISHU_VIEW_ID=vewZZZZ

# 飞书正文字段长度限制（text 字段上限约 10 万字符，默认保留 5 万）
FEISHU_TEXT_MAX_LENGTH=50000

# 可选：WorkBuddy 内置 lark-cli 路径
# LARK_CLI_PATH=C:/Users/YOUR_NAME/.workbuddy/binaries/node/cli-connector-packages/lark-cli.cmd
```

这里有个最容易踩的坑：.env 中禁止使用引号包裹值，直接以 `KEY=VALUE` 的格式书写即可，例如 `FEISHU_TABLE_ID=tblXCfGNUH8if6pC`。

### 7.5 准备依赖环境

该脚本依赖若干第三方 Python 库。强烈建议创建独立虚拟环境，避免破坏系统解释器。

**第一步**，在项目根目录下生成虚拟环境：

```
python -m venv .venv
```

如果你使用的是 WorkBuddy 自带的 Python，路径可能如下：

```
C:\Users\<你的用户名>\.workbuddy\binaries\python\versions\3.13.12\python.exe -m venv .venv
```

**第二步**，按系统选择合适的激活命令。Windows PowerShell：

```
.venv\Scripts\Activate.ps1
```

Windows CMD：

```
.venv\Scripts\activate.bat
```

激活生效后，命令提示符开头会出现 `(.venv)` 标识。

**第三步**，安装依赖包：

```
pip install pandas requests beautifulsoup4 openpyxl lxml
```

如果使用的是 WorkBuddy 的 Python 环境，推荐直接指定完整 pip 路径：

```
.venv\Scripts\pip.exe install pandas requests beautifulsoup4 openpyxl lxml
```

简要来说，pandas 负责数据操作，requests 发起网络请求，beautifulsoup4 解析网页，openpyxl 输出 Excel 文件，lxml 提供高效的 HTML/XML 解析能力。

### 7.6 核对飞书表列名

正式执行前，再检查一下飞书多维表格中各列的名称是否与脚本中的字段名完全一致。如果之前已经建过表，此处只需要对照验证一下。名称不匹配会导致数据写入失败。最稳妥的做法：把脚本里定义的字段名直接复制到飞书表头中。

### 7.7 试运行

环境没问题后，在项目根目录执行：

```
.venv\Scripts\python.exe scripts\build_topic_lib.py
```

正常的话，日志会呈现出类似下面的内容：

```
2026-06-29 08:00:00 [INFO] [Run] 处理昨日文章: 2026-06-28 00:00:00 ~ 2026-06-29 00:00:00
2026-06-29 08:00:00 [INFO] [Run] 共找到 X 篇昨日文章
2026-06-29 08:00:01 [INFO] [Feed] 获取公众号 feed: xxx (limit=50)
2026-06-29 08:00:02 [INFO] [Feishu] 创建记录: xxx
2026-06-29 08:00:05 [INFO] [Done] 检查 X 篇，本地成功 X 篇，飞书同步失败 0 篇
```

同时，项目目录下会多出以下文件：

```
topic-lib/topic_library.xlsx
topic-lib/topic_library.csv
topic-lib/topic_library.db
topic-lib/backups/topic_library_YYYYMMDD.xlsx（每日备份）
```

打开生成的 Excel 或飞书表格，看到文章数据已录入，就说明这次同步成功。

### 7.8 运行逻辑：为何只选昨天

脚本默认处理的时间窗口是前一天，而非所有历史数据。原因在于 wewe-rss 会持续把新文章加入库中，若每次都跑一次全量同步，飞书表会迅速膨胀，且已有历史记录根本不需要重写。选择二十四小时窗口，既能防止遗漏，也能省去大量无用请求。假如昨天没有新内容，脚本也会安然退出，日志标注“昨日无新文章”，不会误报错误或插入空记录，这都属于正常表现。

### 7.9 常见问题排查

遇到异常时，可以顺着三条线检查：.env 中的取值是否规范，飞书表格列名是否和代码一致，以及虚拟环境中的依赖有没有装全。

## 八、给飞书群发消息的完整流程

本章会带你从零搭建一个飞书机器人，把它邀入群聊，再用 Python 往群里发一条测试消息，最后让它融入每日同步流程，实现完成后的自动播报。

### 8.1 新建一个群

启动飞书客户端，点击左上角的“+”号，选择“创建群聊”。群名可写“👸号监控日报”。群建立后暂时不用关心 chat_id，等下一步机器人建好后再获取也来得及。

### 8.2 创建企业自建应用

### 8.3 取得 App ID 与 App Secret

在应用详情页左侧菜单中，点开“凭证与基础信息”。右侧会列出两个关键值：App ID（通常以 cli_ 开头）和 App Secret（需要点击“查看”后才会展示）。请立即复制这两个值，后续写入 .env 时使用。（参考截图：企业🛰️截图_17827197342762.png）

再次提醒：App Secret 属于高敏感凭证，不要截图外传，也不要放进代码仓库，应该只出现在本机的 .env 文件里。

### 8.4 申请权限

在应用详情页左侧栏进入“权限管理”。在搜索框中查找以下两项并勾选：`im:chat:readonly`（读取群信息）与 `im:message:send_as_bot`（以机器人身份发送消息）。完成后，点击页面底部的“批量开通”或“保存”。（参考截图：企业🛰️截图_17827197867306.png）

需要注意，企业版飞书通常会要求管理员对权限进行审批。如果权限一直停留在“待审核”，需要联系公司的飞书管理员手动通过。否则机器人无法发出消息。

### 8.5 发布一个版本

部分企业版飞书会限制未发布版本的应用使用机器人能力。请进入“版本管理与发布”，点击“创建版本”。版本号填“1.0.0”，更新说明可写“👸号监控机器人首次发布”。保存后点击“申请发布”，等待管理员审核；若你就是管理员，可以直接点击通过。（见下图：image.png）

### 8.6 把机器人请进群

回到“👸号监控日报”群聊，点开右上角的“···”（也叫“群设置”），进入“群机器人”或“机器人”设置页，选择“添加机器人”。在机器人列表中找到刚才创建的自建应用“👸号监控机器人”，点击“添加”。添加成功后，群内会出现一条机器人入群的系统消息。（参考截图：企业🛰️截图_17827198917122.png）

chat_id 只有在机器人入群后才会生效。如果调用接口查不到对应的 chat_id，先回群里确认机器人是否真的在列，不要一直纠结于查询本身。

### 8.7 获取 chat_id 的两种路径

这里更推荐第二种方案，第一种仅作了解。

**方法一：通过 Open API 手动查询**

先取得 tenant_access_token。在终端中执行下面的 curl 命令（请将 `<你的AppID>` 和 `<你的AppSecret>` 替换为实际值）：

```
curl -X POST https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal \
  -H "Content-Type: application/json" \
  -d '{"app_id":"<你的AppID>","app_secret":"<你的AppSecret>"}'
```

服务器返回的 JSON 形如：

```
{
  "code": 0,
  "msg": "ok",
  "tenant_access_token": "t-xxxxxxxxxxxxxxxx",
  "expire": 7200
}
```

拿到 tenant_access_token 后，继续查询机器人所在的群列表：

```
curl -X POST https://open.feishu.cn/open-apis/im/v1/chats \
  -H "Authorization: Bearer <上一步获取的token>" \
  -H "Content-Type: application/json"
```

响应内容如下：

```
{
  "code": 0,
  "data": {
    "items": [
      {
        "chat_id": "oc_xxxxxxxxxxxxxxxx",
        "name": "公众号监控日报"
      }
    ]
  }
}
```

在 items 数组里找到群名为“👸号监控日报”的项，把它的 chat_id 记下来。

**方法二：直接发送一条测试消息（推荐）**

无需单独查询 chat_id，直接运行发送脚本，如果群内确实收到了消息，就说明 chat_id 配置无误。具体步骤见下一节。

### 8.8 创建 send_feishu_msg.py

在 scripts 目录下新建 send_feishu_msg.py，将以下代码完整保存进去：

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
send_feishu_msg.py

通过飞书 Open API 直接发送群消息，不依赖 lark-cli。

通用版配置：
- 所有配置优先从环境变量读取
- 若环境变量不存在，从脚本所在目录的 .env 文件读取
- 必填项缺失时会在启动时报错并提示

用法：
    python send_feishu_msg.py "你的消息内容"
    或
    echo "你的消息内容" | python send_feishu_msg.py
"""

import json
import os
import sys
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

def _load_dotenv(env_path: Path) -> None:
    """简单解析 KEY=VALUE 形式的 .env 文件，不覆盖已存在的环境变量。"""
    if not env_path.exists():
        return
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = value

_load_dotenv(ENV_FILE)

def _require_env(name: str, hint: str = "") -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        msg = f"缺少必要配置: {name}"
        if hint:
            msg += f"\n提示: {hint}"
        msg += f"\n请在环境变量或 {ENV_FILE} 中设置。"
        raise SystemExit(msg)
    return value

APP_ID = _require_env("FEISHU_APP_ID", "飞书企业自建应用的 App ID")
APP_SECRET = _require_env("FEISHU_APP_SECRET", "飞书企业自建应用的 App Secret")
CHAT_ID = os.environ.get("FEISHU_CHAT_ID", "")

def get_tenant_token() -> str:
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    resp = requests.post(url, json={"app_id": APP_ID, "app_secret": APP_SECRET})
    data = resp.json()
    if data.get("code") != 0:
        raise Exception(f"获取 tenant_access_token 失败: {data}")
    return data["tenant_access_token"]

def send_text(token: str, chat_id: str, text: str) -> dict:
    url = "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=chat_id"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    payload = {
        "receive_id": chat_id,
        "msg_type": "text",
        "content": json.dumps({"text": text}, ensure_ascii=False),
    }
    resp = requests.post(url, headers=headers, json=payload)
    return resp.json()

if __name__ == "__main__":
    # 获取消息文本（从命令行参数或 stdin）
    if len(sys.argv) > 1:
        text = sys.argv[1]
    else:
        text = sys.stdin.read().strip()
    if not text:
        print("错误：消息内容不能为空", file=sys.stderr)
```

在接入飞书群通知之前，先认识一下 `send_feishu_msg.py` 这个工具。它的工作链条非常短：读配置 → 换令牌 → 发消息。核心代码如下：

```python
print("用法: python send_feishu_msg.py \"你的消息内容\"", file=sys.stderr)

sys.exit(1)

# chat_id 优先级：环境变量 > .env > 命令行参数（预留）

chat_id = CHAT_ID

if not chat_id:

    print("错误：缺少 FEISHU_CHAT_ID，请配置环境变量或 .env", file=sys.stderr)

    sys.exit(1)

token = get_tenant_token()

result = send_text(token, chat_id, text)

print(json.dumps(result, ensure_ascii=False, indent=2))

if result.get("code") != 0:

    sys.exit(1)
```

拆开来看，主逻辑只有三个环节：

1. 从配置来源中取出飞书应用的 `FEISHU_APP_ID`、`FEISHU_APP_SECRET`，同时拿到目标群的 `FEISHU_CHAT_ID`。
2. 用 App ID 与 App Secret 向飞书申请 `tenant_access_token`，这个令牌的有效期是 120 分钟。
3. 用令牌请求 `im/v1/messages` 接口，将文本投递到 `chat_id` 指向的群聊。

`chat_id` 的取值顺序是：环境变量最高，`.env` 次之，命令行参数目前只是预留了扩展点。

### 8.9 在 .env 中补齐飞书应用参数

进到工程主目录，打开 `.env`，把下面这段配置追加到文件末尾：

```ini
# 飞书自建应用配置（用于 send_feishu_msg.py 群消息推送）
FEISHU_APP_ID=cli_xxxxxxxxxxxxxxxx
FEISHU_APP_SECRET=your_app_secret_here
FEISHU_CHAT_ID=oc_xxxxxxxxxxxxxxxx
```

三个键的用法：

- `FEISHU_APP_ID`：自建应用的 ID；
- `FEISHU_APP_SECRET`：应用密钥，申请令牌时使用；
- `FEISHU_CHAT_ID`：消息接收群对应的群 ID。

如果想把所有相关配置一次理清，可以参考下面的完整模板，将占位符替换成实际值即可：

```ini
# wewe-rss 服务配置
WWE_RSS_BASE=http://localhost:3000

# 飞书多维表格配置（用于 build_topic_lib.py）
FEISHU_BASE_URL=https://your-domain.feishu.cn/wiki/XXXX?table=tblYYYY&view=vewZZZZ
FEISHU_BASE_TOKEN=your_base_token_here
FEISHU_TABLE_ID=tblYYYY
FEISHU_VIEW_ID=vewZZZZ
FEISHU_TEXT_MAX_LENGTH=50000

# 飞书自建应用配置（用于 send_feishu_msg.py）
FEISHU_APP_ID=cli_xxxxxxxxxxxxxxxx
FEISHU_APP_SECRET=your_app_secret_here
FEISHU_CHAT_ID=oc_xxxxxxxxxxxxxxxx
```

### 8.10 发一条测试消息探路

在工程主目录下执行：

```bash
.venv\Scripts\python.exe scripts\send_feishu_msg.py "测试消息：公众号监控机器人已上线"
```

如果群聊中出现了这行字，说明整条推送链路已经畅通。

两个容易忽略的坑：

- 发送失败时，先去应用权限里确认是否已开启 `im:message:send_as_bot`，再确认机器人是否在群内。
- 飞书个人版与企业版的接口能力存在差异，个人版部分权限可能受限，建议直接使用企业版或试用企业。

`tenant_access_token` 虽然只有两小时寿命，但程序每次发送前都会自动重新获取，部署后无需人工维护。

### 8.11 让每日同步跑完自动发通知

`build_topic_lib.py` 和 `send_feishu_msg.py` 现在都能单独工作。接下来要做的，是把它们串成一条流水线：抓取结束，通知随即发出。

最简单的办法，是在 WorkBuddy 的作业流中连续放置两条命令：

```bash
.venv\Scripts\python.exe scripts\build_topic_lib.py
.venv\Scripts\python.exe scripts\send_feishu_msg.py "公众号选题库同步完成"
```

如果想让通知内容更丰富，比如带上当日抓取的文章数，可以写一个 `run_daily.bat`：

```bat
@echo off
chcp 65001 >nul
.venv\Scripts\python.exe scripts\build_topic_lib.py > run_daily.log 2>&1
if %errorlevel% neq 0 (
    .venv\Scripts\python.exe scripts\send_feishu_msg.py "公众号选题库同步失败，请检查日志"
) else (
    .venv\Scripts\python.exe scripts\send_feishu_msg.py "公众号选题库同步完成，请查看飞书表格"
)
```

这个批处理会先执行抓取并记录日志，再根据返回码决定发送成功还是失败的通知。之后 WorkBuddy 只需调用 `run_daily.bat` 一个入口。

关于作业流里如何填写具体命令，第九章会展开说明。这里先记住：抓取和通知要绑定在一起。

### 8.12 常见问题排查

本节暂不展开，若遇到问题可以跳到第十一章，或重点检查权限、路径、字段名这三类情况。

## 九、设置每日自动运行

### 9.1 首选方案：WorkBuddy 定时作业

已经安装 WorkBuddy 的话，可以直接在它的自动作业面板中新建一个每日任务：每天 08:00 执行 `build_topic_lib.py`，如需要群提醒，再追加一条 `send_feishu_msg.py` 命令。

### 9.1.1 WorkBuddy 定时作业配置全流程

具体创建过程可以分为以下几点：

1. 入口：在 WorkBuddy 左侧或顶部菜单进入「Automations」页面。
2. 新建：点击页面上的创建按钮。
3. 基础信息：名称写「每日公号选题更新」，描述可留空或写“每天 08:00 抓取昨日文章并写入飞书多维表格，同时推送群通知”，状态设为 ACTIVE。
4. 触发器：类型选「定时任务」，规则填 `RRULE:FREQ=DAILY;BYHOUR=8;BYMINUTE=0;BYSECOND=0`，或者在界面上直接选择“每天”并把时间调成 08:00。
5. 目录设置：必须把起始目录指向 `<你的项目目录>\wewe-rss`，例如 `F:\workbuddy_file\2026-06-26-15-07-39\wewe-rss`。
6. 执行指令：在 Prompt 或命令框中输入类似内容：先用 Python 解释器执行 `scripts\build_topic_lib.py`，随后再执行 `scripts\send_feishu_msg.py`，并带上“👸号选题库同步完成，今日同步 X 篇昨日文章”这条文案。
7. 环境变量（可选）：如果程序依赖外部配置，可以在任务中直接声明 `FEISHU_BASE_URL`、`FEISHU_BASE_TOKEN`、`FEISHU_TABLE_ID`、`FEISHU_VIEW_ID`、`FEISHU_CHAT_ID`。这样一来，代码无需写死任何值，换环境时也只需要改任务配置。
8. 保存并启用，之后每天 08:00 会自动触发。

### 9.1.2 为什么优先推荐 WorkBuddy？

如果你已经在使用 WorkBuddy，就完全没必要再折腾 Windows 计划任务。WorkBuddy 在路径处理、环境加载和日志记录上更省心，出错时也更容易定位问题。

### 9.2 备选方案：Windows 计划任务

不使用 WorkBuddy 的情况下，可以借助系统自带的「任务计划程序」来完成：

1. 启动「任务计划程序」，选择「创建基本任务」。
2. 名称填写「每日公号选题更新」。
3. 触发器设为“每天”，时间指定为 10:00。
4. 操作选「启动程序」。
5. 程序/脚本填写 `<你的项目目录>\wewe-rss\.venv\Scripts\python.exe`，参数写 `scripts\build_topic_lib.py`，起始于填 `<你的项目目录>\wewe-rss`。

有一点要特别提醒：Windows 计划任务默认不会加载用户环境变量，因此类似 `FEISHU_BASE_TOKEN` 的配置要么直接写进脚本，要么设为系统级变量。

## 十、验证整个流程

### 10.1 手动跑一次同步

打开 cmd，进入项目目录，执行：

```bash
cd <你的项目目录>/wewe-rss
.venv\Scripts\python.exe scripts\build_topic_lib.py
```

随后确认三件事：

- `topic-lib/topic_library.csv` 里是否出现了昨天的文章；
- 飞书多维表格中是否新增了记录；
- 再重复执行一次，确认记录数没有翻倍，以此验证去重是否生效。

### 10.2 验证群通知

执行下面的命令：

```bash
.venv\Scripts\python.exe scripts\send_feishu_msg.py "今日公众号选题库同步完成，共 X 篇"
```

群聊中能看到这条消息，说明通知环节也已打通。

### 10.3 等次日自动执行结果

定时任务生效后，第二天早上 10 点左右去多维表格和群聊里查看有没有新数据。如果连续三天都正常，就可以认为整套系统已经稳定。

强烈建议在首次交给自动任务前，先手动跑通一次。自动化执行期间看不到实时日志，如果出错只能翻历史记录；人工验证通过后再托管，心里更有底。

## 十一、常见问题与避坑汇总

该章节暂无额外内容。实际排错时，优先检查路径、权限、字段名三类问题。

## 十二、WorkBuddy 进阶玩法

基础链路搭好之后，WorkBuddy 的编排能力还能带来更多便利。

### 12.1 每日自动生成选题摘要

抓取完成后，让 WorkBuddy 调用 AI 模型，根据标题和正文生成一句话摘要，并写入多维表格新增的「AI摘要」字段。每天早上打开表格，一眼就能看到当天的重点。

### 12.2 按账号分类同步

可以为不同类型的公号建立各自的飞书表格或视图，例如「AI 领域号」「产品运营号」「个人成长号」分别建表，按领域查看时互不干扰。

### 12.3 自动生成 Obsidian 日报笔记

WorkBuddy 可以把每天的抓取结果整理成 Markdown 笔记，放进 Obsidian 仓库，比如 `11.实操经验/👸号选题日报/2026-06-29.md`。日积月累，这些笔记会成为你的选题资产。

### 12.4 将流程保存为 Skill 复用

整套流程跑顺后，在 WorkBuddy 中把步骤保存为 Skill。换电脑、帮朋友搭建或团队复用，直接加载 Skill 即可，不需要重新配置一遍。

## 十三、附录

### 附录 A 关键文件速查

本文涉及的关键文件有 `build_topic_lib.py`、`send_feishu_msg.py`、`.env` 与 `run_daily.bat`，不再单独列表。

### 附录 B 常用命令速查

以下命令覆盖了启动、查看日志、运行同步和发送通知等常见操作：

```bash
# 启动 wewe-rss
cd <你的项目目录>/wewe-rss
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
.venv\Scripts\python.exe scripts\send_feishu_msg.py "测试消息"

# 解析飞书表格 URL（需 WorkBuddy 飞书连接器）
lark-cli base +url-resolve --url "<你的飞书表格URL>" --as user
```

## 十四、最后的话

把整套方案浓缩成一句话：wewe-rss 负责采集，Python 程序负责清洗与上传，飞书负责存储和展示，群通知负责提醒，WorkBuddy 负责把这一切每天自动串起来。

这条链路并不局限于👸号监控。换成任意 RSS 源，本质都是“采集 → 清洗 → 存储 → 提醒”。

搭建过程中遇到报错，先把错误信息丢给搜索引擎或 AI。绝大多数问题集中在路径、权限、字段名三个方面，解决了这三件事，系统基本就稳了。

## 十五、参考资料

以下是搭建过程中常用的官方文档和项目地址，遇到细节问题可直接查阅：

- Docker Desktop 官方文档：https://docs.docker.com/desktop/
- Docker Compose 官方文档：https://docs.docker.com/compose/
- wewe-rss GitHub 仓库：https://github.com/cooderl/wewe-rss
- 飞书开放平台：https://open.feishu.cn/
- WorkBuddy 官方文档：https://www.codebuddy.cn/docs/workbuddy/Overview
- Python 官方文档：https://docs.python.org/zh-cn/3/

另外，wewe-rss 的 README 是项目最新信息的权威来源，部署命令、环境变量和已知问题都会在那里更新。若本文步骤与 README 不一致，请以 README 为准。