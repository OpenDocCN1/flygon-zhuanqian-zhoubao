# 0 基础搭建自动化监控：用 Python 抓取 1250 条 YouTube 数据，挖出 55 粉丝播放 8.7 万的爆款密码

> 来源：[https://my.feishu.cn/docx/U5yUdEvMNoEsnDxzUMzcVcXGnUd](https://my.feishu.cn/docx/U5yUdEvMNoEsnDxzUMzcVcXGnUd)

Hello 大家好，我是一直深度潜水的 Lily 姐。刚刚结束行动营中，我经历了难忘且收获颇丰的一次行动。作为一个“YouTube、Sora、技术”三重新的大姐，脚踏“编程出海”和“视频出海”两个训练营，开局的第一周我简直是懵得晕头转向，于是决定把“调研”变成一个“自动化工程”。

#### **核心成果：**

0 成本，用 Python 脚本实现 24 小时自动监控，从 1250 条视频中筛选出 125 条高价值数据，第一时间发现Sora视频中细分领域（奇幻科技）Rank_Score 871.73 的超级爆款（55 粉丝，8.7 万播放）。

#### 适合人群：

YouTube 创作者、视频出海新手、想系统化选题但不懂编程的内容工作者

#### 你将获得：

完整的自动化监控系统（含源码）

可复制的 7 天实操路径

爆款筛选算法（Rank_Score 模型）

避坑指南（5 个致命错误）

---

## 一、为什么需要这套系统？（核心痛点与三大死穴）

在 YouTube 视频出海领域，选题调研是最耗时且最关键的环节。传统方法存在三大死穴：

1. **时间黑洞**：手动刷视频，2-3 小时可能找到的有效数据不过 10 几条，且无法形成系统性数据。

2. **幸存者偏差**：你刷到的爆款都是算法已经推起来的，看不到"正在起飞"的黑马

3. **数据碎片化**：各种插件抓的数据零散，无法横向对比，更看不到热点流动趋势

结果：选题靠运气，效率低下，方向不笃定。

## 二、解决方案总览：用自动化代替重复劳动

### **核心思路：用自动化代替重复劳动**：

当我在"编程出海"和"视频出海"双训练营中挣扎时，突然意识到：既然在学编程，为什么不让机器帮我受累？

于是我让 Gemini 帮我设计了抓取逻辑，重点在于监控近两天的新增视频，并计算“小时爆发力”。

数据抓取它先通过 YouTube API 像雷达一样全网扫描关键词。

抓回来后，它在内存里飞速运行逻辑，自动剔除重复项，并计算出那个决定生死的“爆款时速”。

### 系统架构：

YouTube API（数据源）

↓

Python 脚本（自动抓取+清洗+计算）

↓

飞书机器人（每天 8 点推送）

### 为什么用这个方法，不用 N8N、Coze 工作流之类的？

也许有人问，这不是 coze 和 N8N 也能做么，对的对的。但是可但是，python 安装一次之后，每次一个脚本就直接跑了，不用开 docker，不用配 N8N 的节点等。扔去 cmd 跑一下。不满意，让 gemini 随时改脚本。一键复制粘贴，调整比较随意灵活。

## 三、完整实操方法论：小白也能一键启动

###  准备工作与“双钥匙”申请

很多同学看到。py 结尾的文件就头大，其实它只是一个导师+“指令清单”。

#### 我的“数字导师”：Gemini

在整个过程中，Gemini 是我的首席架构师兼救火队长。我全程会的、不会的、甚至报错报到想摔电脑的，全都丢给它去推进和修复。

> **💡 lily 姐秘籍： **遇到报错别慌，把黑框里的英文全选复制给 Gemini，问它：“我运行脚本出错了，请告诉我怎么修？”它比谁都耐心。

#### 两把核心“钥匙”：API 申请指南

脚本要干活，得先去 YouTube 的数据库和飞书的门口“刷脸”。申请链接如下，具体步骤如果迷路了，直接问 Gemini，它能一步步带你点：

+   YouTube Data API v3：去 Google Cloud Console。

+   **作用**：让脚本合法地进入 YouTube 后台“查户口”。每天免费额度 10,000 配额（够用）

+   **注意**：必须启用 YouTube Data API v3 服务

+   **飞书群机器人 Webhook**：在飞书群点“设置” -> “机器人”。

+   **作用**：让脚本学会“说话”，每天早上 8 点把情报自动推送到你手机。

+   **获取方式**：复制 Webhook 链接即可

+   **常见坑**：找不到"自定义机器人"选项？→ 说明企业权限未开启，去飞书管理后台开启

![](img/a3b1f5b419a785399795e1e4c3442787.png)

### CMD 运行三部曲：小白也能一键启动

我们要把这个过程在你的“黑框框”（CMD 终端）里还原。

**第一步：装 Python 环境** 去 [Python 官网](https://www.python.org/) 下载安装包（3.8+版本）。

> **🔴 重点警告： **安装时一定要勾选底部的 "Add Python to PATH"！这句不勾，后面全是泪，你的黑框框会告诉你“不认识 Python”。

> 关键操作：安装时务必勾选"Add Python to PATH"

> 验证安装：打开 CMD 输入 python --version，显示版本号即成功

>

**第二步：装谷歌 API 依赖包** 打开 CMD（点击 Win 键搜“cmd”回车），把下面这一行代码复制进去，然后按回车。这一步是给 Python 装上“专业工具箱”：

> 安装依赖包： 打开 CMD（Win 键搜索 cmd），复制粘贴这行代码，回车：

```
pip install google-api-python-client isodate requests pandas
```

> 如何判断成功？

> 看到 Successfully installed...字样 → 成功

> 看到 Requirement already satisfied→ 之前装过了，也是成功

![](img/3484bb89a4e8e2b1a5c3d5ae97b025ff.png)

![](img/e664893e14324e4f262dc36d71e297dd.png)

如果你和我一样之前安装过了，系统会很淡定地提示： Requirement already satisfied: google-api-python-client in... 看到这个，说明你的“工具箱”已经齐了。

**第三步：改脚本，跑起来！**

1）右键打开我给你的脚本（在本文底部），找到这 3 行，填入你的密钥：

> API_KEY = "你的 YouTube API 密钥"

> FEISHU_WEBHOOK_URL = "你的飞书 Webhook 链接"

> GEMINI_API_KEY = "你的 Gemini 密钥（可选）"

修改关键词（可选）：KEYWORDS = ["Sora"， "AI Video"， "你的关键词"]

2） 一键运行（10 分钟搞定）

Windows 用户：

按 Win+R，输入 cmd，回车；

输入 cd （cd 后有空格），然后把脚本文件拖进黑框，回车

输入 python youtube_monitor.py，回车；

Mac 用户：

打开终端（Terminal）；

输入 cd ，把脚本拖进终端，回车；

输入 python3 youtube_monitor.py，回车；

Q:如何判断运行成功？

A:黑框里不断出现"正在扫描情报源： Sora"；最后生成 CSV 文件：Sora_Insight_01311200.csv；看到视频数据滚动出现 → 成功！

飞书群收到 Top 15 爆款推送， → 完美！

> 💡 大姐的深度提醒：别在“机器人”这里转圈圈！

很多同学问，飞书机器人到底要不要申请 API？我的血泪教训是：如果你只想每天坐等简报，直接用 Webhook 最快！

当时我也在飞书开放平台那一大堆 App ID、Secret、权限配置 里绕晕了，感觉像在考研。后来** Gemini 告诉**我，对于咱们这种刚起步的监控脚本，直接在群设置里点 “添加自定义机器人” 拿 Webhook 链接就行。

**注意：** 如果你在群里找不到“自定义机器人”，那是你的公司（或团队）权限没开。这时候别硬刚，去问 Gemini：“飞书群设置里找不到自定义机器人选项，怎么在后台开启？” 它会带你去管理后台一键搞定。

### 实操过程：脚本内容见底部

#### 脚本核心逻辑（技术原理）：建立 48H/24H 监控双漏斗

我的监控脚本分为三个模块：抓取、清洗、汇报。看不懂没关系，反正都封装好在文末的脚本里了，看不懂跳过。

+   **数据抓取：**它先通过 YouTube API 像雷达一样全网扫描关键词。

+   **数据清洗：**抓回来后，它在内存里飞速运行逻辑，自动剔除重复项，并计算出那个决定生死的“爆款时速”

+   **自动化汇报：**将筛选出的 Top 10 爆款信息格式化，生成飞书机器人可读的消息文本，确保每天早上 8 点，数据能准时跳进我的手机的飞书群，叮声一响，黄金万两。

#### 这里的 Gemini 关键提示词 （Prompt） 如下：

为了让脚本不仅能动，还要好用，我反复调优了提示词：

> **Prompt 1 （逻辑构建）**：“我是一个编程小白，我需要写一个 Python 脚本。目标是每隔 24 小时监控 YouTube 上包含关键词 'Sora AI' 的最新视频。请帮我设计数据结构，包含标题、链接、播放量和发布时间，并按播放量排序。”

> **Prompt 2 （异常修复）**：“脚本运行报错 502，且我的 netstat -ano 显示 7890 端口已建立连接但数据传不回来，请帮我排查是不是 Windows 网络重置导致的物理链路断裂，并给出修复步骤。”

### 工作流和逻辑总结：

#### 自动化运行全景（从数据到飞书），大家可以把这套系统想象成一个自动化的净水系统：

1.  水源抽水（YouTube API）：雷达全网扫描，把 1250+ 条“原始混水”抽上来。

1.  **三级过滤（Python 脚本）**：

+   第一层：时长、播放量物理过滤（滤掉沙子）。

+   第二层：Rank_Score 爆发力计算（滤掉死水）。

+   第三层：Gemini AI 语义筛选（滤掉杂质，留下精华）。

1.  **精准入户（飞书机器人）**：每天早上 8 点，把过滤好的“纯净情报”送到我杯子里

#### API 申请“双钥匙

### 爆款加速度算法解析

+   （**备注**：高爆发评分逻辑：什么是 Rank_Score？可以理解为爆发时速，我不用播放量排序，因为大**号发个垃**圾视频播放量也高。我们用的是 小时级别的爆发力评分 （Rank_Score）。核心公式：Rank Score = Views/hours

核心公式：Rank Score = Views / Hours 这就是视频的“爆款加速度”。

+   一个 100 万粉丝的号，播了 10 万次，Rank_Score 很低，说明是靠老粉撑着的，不具备参考性。

+   我抓到的某数据：粉丝只有 **55 个**，播放却有 **8.7 万**。它的 Rank_Score 高达 **871.73**！

+   **结论**：这个分值越高，说明这个视频的“原生爆发力”越强，算法正在疯狂推它。这才是我们要“像素级对标”的真爆款。

### 为什么有效

#### 1. 消除粉丝基数影响

#### 2. 发现"正在爆发"的视频

#### 3. 优先捕捉算法推荐的潜力股

实际案例：

Pani Puri Car 视频：55 粉丝，8.7 万播放，发布 100 小时

Rank_Score = 87000 / 100 = 870

结论：这是算法正在疯狂推送的超级爆款！

####  数据解读方法（从数字到决策）

核心看板指标：

Rank_Score → 爆发潜力（>500=超级爆款）

Subscribers → 低粉高播=蓝海机会

Category → 发现热点聚集的分类

Tags → 提取高频关键词

热点流动分析（我的真实发现）：

迪拜理发机（1 月初）

↓

全自动美容机（1 月中）

↓

宠物智能房（1 月下）

↓

儿童安全舱（当前趋势）

如何用于选题？

跟随趋势：做"儿童安全舱"类视频

提前预判：根据规律推测下一个热点（可能是老人科技）

差异化：在同一热点下寻找未被覆盖的角度

## 四、 避坑指南：大姐的血泪提醒

这个过程中，最难的不是写代码，而是系统环境的冲突，如有可能未知的问题，一律交给 Gemini，包括并不仅局限于⬇️。

+   **别在“机器人”这里转圈圈**：直接用 Webhook 最快！不要在 App ID、Secret 权限配置里绕晕了。

+   **物理链路修复**：如果连接断了，通过 Gemini 引导检查 PID 进程，从监听模式改到全局模式。

+   **换钥匙**：代码开头那两个 XXXX 必须换成你申请的长串密钥。

+   **配网络**：如果看到 Proxy 或端口设置，记得和你的魔法上网工具端口对齐（如 7890）。

+   **装依赖**：一定要在 CMD 里跑完那句 pip install...

## 五、 数据复盘与成果展示

### 核心数据漏斗

我的“数字分身”完成了一次从大海捞针到精准落位的过程：

+   全量抓取（Fetched）：1250+ 条 脚本在 YouTube 的 #ai、#sora、#dubai 等关键词母池中，通过 API 实时检索到了超过 1250 条相关视频线索。

+   自**动化清洗（****Cleaned）：**1**25 条 这是最关键的**一步。脚本自动剔**除了播放量低于** 50 的废弃号、时长不符的视频、以及纯广告内容，最终沉淀出 125 条 具有研究价值的“爆款种子”。（逻辑：脚本通过 时长过滤（>5s）、播放量硬指标（>50） 以及最重要的 AI 语义筛选（剔除掉标题党、纯搬运、非奇妙科技类视频），才把 1250 条杂讯提纯成了这 125 条含金量极高的‘爆款种子）

+   高爆发种子（Useful）：47 **条 在这** 12**5 条精选数据中，通过 Ra**nk_Score 模型筛选出 47 条 爆发评分 > 10 的高潜力视频。正是这些视频，帮我锁定了 Pani Puri car（互动比 871.73） 和 Dubai AI Salon 这样的顶级选题。

### 实时监控结果展示：自动推送到飞书群， 效果如图

![](img/56646088539e0c682f59cf80af7d5bb8.png)

![](img/e1d1fd2cd66d98d5fffbef0318a037a3.png)

### 投入产出对比（ROI）

**手动刷视频：**

时间投入：2 小时/天 × 7 天 = 14 小时

数据量：约 60 条有价值视频

问题：幸存者偏差、无法追踪热点流动

**自动化脚本（新方法）**：

一次性投入：2.5 小时（学习+配置）

日常维护：10 分钟/天（查看报告）

数据量：125 条/天 × 7 天 = 875 条

额外收益：24 小时实时监控、热点流动分析、可复用

**ROI 计算：**

节省时间：14 小时 - 1.17 小时 = 12.83 小时/周

数据质量提升：875 条 vs 50 条（17.5 倍）

持续收益：脚本可长期使用，边际成本趋近于 0

## 六、 关键洞察：从 125 条数据中看透“热点流动”

通过脚本连续运行，第一次运行时我即抓取到了 125 条核心爆款数据。对比分析后，我发现了奇妙科技赛道的密码：

+   **热点的进化链****：我发现爆****款题材是有“**迁移性”的**。从最早的** 迪拜理发机 爆火后**，流量迅速流向**了同质感的 全自动美容机，接着是 宠物科技房，现在最新的趋势是 儿童智能安全舱。

+   **高仿真 > 赛博风**：**数据证明，观众对“一眼假”**的赛博滤镜已经疲劳，反而是那种极其写实、有真实机械互动的“高仿真”视频（如 Pani Puri car）互动比最高。

+   **新号机会**：在我的 Rank 表单里，Top 5 往往是订阅数极低的新号，这给了我极大的笃定感。

## 七、 立即行动指南：

### 新手 7 天计划

Day 1:申请 YouTube API  （30 分钟）  获得 API 密钥

Day 2:安装并熟悉 Python 环境（1 小时），CMD 输入 python 有响应

Day 3:配置脚本+首次运行（1-2 小时），生成 CSV 文件

Day 4:学习数据解读（1 小时） 能识别 Rank_Score 含义

Day 5:优化关键词（30 分钟） 抓取数据符合自己赛道

Day 6:设置定时任务（30 分钟），实现每天自动运行

Day 7:总结首周数据（1 小时），找到 1-2 个可执行选题

### FAQ

Q1：我完全不懂编程，能学会吗？

A：可以！我也是零基础。关键是：不需要理解代码原理，只需"复制粘贴+填空"，遇到报错直接问 Gemini/GPT，复制错误信息即可，实际操作时间<3 小时。

Q2：脚本会不会被 YouTube 封号？

A：不会。因为：使用官方 API，完全合规。免费额度内使用（每天<100 次请求）。只读数据，不涉及任何写操作

Q3：能监控中文视频吗？

A：可以！修改 KEYWORDS 为中文关键词即可：KEYWORDS = ["AI 视频"， "Sora 教程"， "视频生成"]

Q4：为什么不用 N8N/Coze？

A：对比如下：

N8N：需要 Docker 环境，节点配置复杂

Coze：依赖平台稳定性，自定义能力弱

Python 脚本：一次配置，本地运行，随时修改，无平台依赖

Q5：如何设置每天自动运行？

Windows：用"任务计划程序"

Mac：用 crontab

具体教程：问 Gemini"如何设置 Python 脚本定时运行"

###  进阶优化方向

优化 1：多赛道监控

复制脚本，修改关键词

例如：sora_monitor.py、tech_monitor.py、beauty_monitor.py

优化 2：增加数据维度

抓取评论关键词（sentiment analysis）

分析视频标签共现（找高频组合）

追踪频道成长轨迹（持续监控同一频道）

优化 3：可视化看板

用 Tableau/Power BI 导入 CSV

制作交互式仪表盘

实时监控热点迁移

5.4 工具与资源清单

必备工具：

[√] Python 3.8+( python.org)

[√ ] CMD/Terminal（系统自带）

[√] 飞书/企业微信（消息推送）

[√] VSCode（可选，更好的代码编辑体验）

学习资源：

YouTube Data API 文档：developers.google.com/youtube/v3

Python 基础（B 站搜索"Python 零基础教程"）

Gemini 使用技巧：直接问它"我想学 X，请给我学习路径"

## 八、 复盘沉淀：摆脱焦虑，建立方向的笃定感

这篇复盘不仅是技术的记录，更是做项目掌控感的转变。

1.  **定义工具比使用工具更重要**：以前我是插件的奴隶，到处找还用不好，现在我是数据的指挥官。

1.  **建立确定性**：当我能每天看到全球热点流动的脉络，我不再担心“明天拍什么”，我只需要在数据指引的蓝海里，做出极致的 10s 画面。

1.  **技术小白也能突围**：只要敢于把痛点交给 AI（Gemini），即使不懂代码，也能搭建出属于自己的情报系统。

感谢教练的指导与调优，希望我的经历能帮到正在选题黑洞里挣扎的你们。

1.  **低粉爆款是唯一的路****： 在我的这份 125 条**清单里，排名**第 3 的 **Pani Puri ca**r，频道只有 5**5 个粉丝，却在短短时间内跑出了 8.7 万次播放。如果没有脚本算出的 Rank_Score（871.73），我可能会把它当成一个普通视频滑过去，从而错过这个超级选题。

1.  **题材流转的确定性****： 通过 **24 小时和 48 小时的两份报告对比，我发现 “理发机” 的热度正在向 “迪拜理发机-美容机-宠物机-儿童舱..” 迁移。这种通过数据抓到的“脉络”，让我的选题不再是盲目跟风，而是提前预判。

---

## **九、附件（脚本源码）：**

+   自动化监控脚本源码

> 同学们拿到代码后，有三个地方一定要对齐，否则“水管”接不通：

1.  **换钥匙**：代码开头那两个 XXXX 必须换成你申请的长串密钥。

1.  **配网络**：如果你在脚本里看到 Proxy 或者端口设置，记得和你的魔法上网工具端口对齐（比如常见的 7890 或 12334）。

1.  **装依赖**：一定要在 CMD 里跑完那句 pip install...。

> 只要这三点通了，剩下的就交给机器，你只需要负责“坐等汇报”！

```
import os
import csv
import json
import re
import requests
import time
from datetime import datetime, timedelta
from googleapiclient.discovery import build
import isodate

# --- 配置区 (已保留你的 API 信息) ---
API_KEY = &quot;XXXXXXXXXXXXXXXXXYouTube 的钥匙，这个双引号里填入你自己的APIkey&quot;  
FEISHU_WEBHOOK_URL = &quot;XXXXXXXXXXXXXXXXXXXXXX这里填你自己的飞书webhook链接&quot;
GEMINI_API_KEY = &quot;XXXXXXXXXXXXXXGemini 的钥匙，跟第一个是一个都在cloud里申请的那个&quot; 

KEYWORDS = [&quot;Sora&quot;, &quot;Sora2&quot;, &quot;OpenAI Sora&quot;, &quot;Sora AI&quot;, &quot;Sora prompts&quot;]
MIN_DURATION_SECONDS = 5      
VIEW_THRESHOLD = 50          
TARGET_HOURS = 24            
PUSH_COUNT = 15               

# --- 🚀 路径锁定逻辑 ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN_PROJECT_DIR = os.path.dirname(SCRIPT_DIR)

youtube = build(&#x27;youtube&#x27;, &#x27;v3&#x27;, developerKey=API_KEY)
channel_cache = {}

def generate_ai_summary(hits):
    if not hits: return &quot;暂无数据可分析。&quot;
    # 给 AI 提供更多背景，让总结更精准
    data_for_ai = [f&quot;标题: {h[&#x27;Title&#x27;]}, 播放量: {h[&#x27;Views&#x27;]}, 标签: {h[&#x27;Tags&#x27;][:50]}&quot; for h in hits[:10]]
    prompt_text = f&quot;你是一个 AI 视频赛道的情报分析专家。分析这些 YouTube 数据并输出看板总结（关键词、爆发类型、1条建议），要求 150 字内，多用 Emoji：\n{json.dumps(data_for_ai, ensure_ascii=False)}&quot;
    url = f&quot;https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent?key={GEMINI_API_KEY}&quot;
    try:
        res = requests.post(url, json={&quot;contents&quot;: [{&quot;parts&quot;: [{&quot;text&quot;: prompt_text}]}]}, timeout=15)
        return res.json()[&#x27;candidates&#x27;][0][&#x27;content&#x27;][&#x27;parts&#x27;][0][&#x27;text&#x27;]
    except:
        return &quot;分析官目前无法联网，请看下方原始列表。&quot;

def send_feishu_notification(content):
    if not FEISHU_WEBHOOK_URL: return
    try:
        requests.post(FEISHU_WEBHOOK_URL, json={&quot;msg_type&quot;: &quot;text&quot;, &quot;content&quot;: {&quot;text&quot;: content}})
    except: pass

def get_channel_info_batch(channel_ids):
    new_ids = [cid for cid in channel_ids if cid not in channel_cache]
    if not new_ids: return
    try:
        response = youtube.channels().list(part=&#x27;snippet,statistics&#x27;, id=&#x27;,&#x27;.join(new_ids)).execute()
        for item in response.get(&#x27;items&#x27;, []):
            channel_cache[item[&#x27;id&#x27;]] = {
                &#x27;Created_At&#x27;: item[&#x27;snippet&#x27;].get(&#x27;publishedAt&#x27;, &#x27;Unknown&#x27;),
                &#x27;Total_Videos&#x27;: item.get(&#x27;statistics&#x27;, {}).get(&#x27;videoCount&#x27;, &#x27;0&#x27;),
                &#x27;Subscribers&#x27;: item.get(&#x27;statistics&#x27;, {}).get(&#x27;subscriberCount&#x27;, &#x27;0&#x27;)
            }
    except: pass

def smart_extract_prompt(text, title):
    if not text: return &quot;Not Found&quot;
    # 尝试多种提取逻辑
    patterns = [r&quot;(?:Prompt|Input|提示词|指令)[:：]\s*(.*)&quot;, r&quot;(?:\&quot;|“)(.*)(?:\&quot;|”)&quot;]
    for p in patterns:
        match = re.search(p, text, re.IGNORECASE)
        if match:
            content = match.group(1).split(&#x27;\n&#x27;)[0].strip()
            if len(content) &gt; 10: return content[:200]
    return &quot;Not Found&quot;

def run_monitor():
    timestamp_str = datetime.now().strftime(&#x27;%m%d%H%M&#x27;)
    print(f&quot;[{datetime.now()}] 🚀 启动全量级数据采集...&quot;)
    all_hits = []
    time_limit = (datetime.utcnow() - timedelta(hours=TARGET_HOURS)).isoformat() + &quot;Z&quot;
    
    for kw in KEYWORDS:
        print(f&quot;正在扫描情报源: {kw}&quot;)
        try:
            res = youtube.search().list(q=kw, part=&quot;snippet&quot;, maxResults=50, publishedAfter=time_limit, type=&quot;video&quot;, order=&quot;viewCount&quot;).execute()
            v_ids = [item[&#x27;id&#x27;][&#x27;videoId&#x27;] for item in res.get(&#x27;items&#x27;, [])]
            if not v_ids: continue
            
            # 批量获取视频详细元数据 (包含分类、标签、时长)
            v_details = youtube.videos().list(part=&quot;snippet,contentDetails,statistics&quot;, id=&quot;,&quot;.join(v_ids)).execute()
            c_ids = [v[&#x27;snippet&#x27;][&#x27;channelId&#x27;] for v in v_details.get(&#x27;items&#x27;, [])]
            get_channel_info_batch(c_ids)

            for v in v_details.get(&#x27;items&#x27;, []):
                snippet, stats, content = v[&#x27;snippet&#x27;], v[&#x27;statistics&#x27;], v[&#x27;contentDetails&#x27;]
                views = int(stats.get(&#x27;viewCount&#x27;, 0))
                
                # 过滤逻辑
                duration_sec = isodate.parse_duration(content[&#x27;duration&#x27;]).total_seconds()
                if duration_sec &lt; MIN_DURATION_SECONDS or views &lt; VIEW_THRESHOLD: continue

                # 计算爆发力得分
                pub_time = datetime.strptime(snippet[&#x27;publishedAt&#x27;], &quot;%Y-%m-%dT%H:%M:%SZ&quot;)
                hours = max((datetime.utcnow() - pub_time).total_seconds() / 3600, 0.5)
                
                c_info = channel_cache.get(snippet[&#x27;channelId&#x27;], {&#x27;Subscribers&#x27;: &#x27;0&#x27;, &#x27;Created_At&#x27;: &#x27;Unknown&#x27;, &#x27;Total_Videos&#x27;: &#x27;0&#x27;})

                # --- 恢复全量字段映射 ---
                all_hits.append({
                    &#x27;Rank_Score&#x27;: round(views / hours, 2),        # 1. 爆发力得分
                    &#x27;Views&#x27;: views,                                # 2. 播放量
                    &#x27;PublishTime&#x27;: snippet[&#x27;publishedAt&#x27;],         # 3. 发布时间
                    &#x27;Subscribers&#x27;: c_info[&#x27;Subscribers&#x27;],          # 4. 频道订阅数
                    &#x27;Category&#x27;: snippet.get(&#x27;categoryId&#x27;, &#x27;N/A&#x27;), # 5. 视频分类ID
                    &#x27;Title&#x27;: snippet[&#x27;title&#x27;],                     # 6. 视频标题
                    &#x27;Link&#x27;: f&quot;https://www.youtube.com/watch?v={v[&#x27;id&#x27;]}&quot;, # 7. 链接
                    &#x27;Duration&#x27;: f&quot;{int(duration_sec)}s&quot;,           # 8. 时长
                    &#x27;Full_Description&#x27;: snippet[&#x27;description&#x27;][:500].replace(&#x27;\n&#x27;, &#x27; &#x27;).replace(&#x27;,&#x27;, &#x27; &#x27;), # 9. 描述清洗
                    &#x27;Tags&#x27;: &quot;,&quot;.join(snippet.get(&#x27;tags&#x27;, [])),     # 10. 标签
                    &#x27;Detected_Prompt&#x27;: smart_extract_prompt(snippet[&#x27;description&#x27;], snippet[&#x27;title&#x27;]), # 11. Prompt提取
                    &#x27;Channel&#x27;: snippet[&#x27;channelTitle&#x27;],            # 12. 频道名称
                    &#x27;Ch_Created&#x27;: c_info[&#x27;Created_At&#x27;],            # 13. 频道创建时间
                    &#x27;Ch_Videos&#x27;: c_info[&#x27;Total_Videos&#x27;]            # 14. 频道作品总数
                })
        except Exception as e:
            print(f&quot;抓取异常: {e}&quot;)
            continue

    unique_hits = list({h[&#x27;Link&#x27;]: h for h in all_hits}.values())
    sorted_hits = sorted(unique_hits, key=lambda x: x[&#x27;Rank_Score&#x27;], reverse=True)

    if sorted_hits:
        filename = f&quot;Sora_Insight_{timestamp_str}.csv&quot;
        full_path = os.path.join(MAIN_PROJECT_DIR, filename)
        
        keys = sorted_hits[0].keys()
        with open(full_path, &#x27;w&#x27;, newline=&#x27;&#x27;, encoding=&#x27;utf-8-sig&#x27;) as f:
            dw = csv.DictWriter(f, fieldnames=keys)
            dw.writeheader()
            dw.writerows(sorted_hits)
        
        print(f&quot;✅ 全量级 CSV 已成功保存至: {full_path}&quot;)

        print(&quot;🤖 AI 正在处理看板数据总结...&quot;)
        ai_summary = generate_ai_summary(sorted_hits)
        
        push_msg = f&quot;🌟 Sora 2 智能情报看板 ({datetime.now().strftime(&#x27;%Y-%m-%d %H:%M&#x27;)})\n&quot;
        push_msg += f&quot;💡 AI 分析：\n{ai_summary}\n\n&quot;
        for i, item in enumerate(sorted_hits[:PUSH_COUNT]):
            push_msg += f&quot;NO.{i+1} {item[&#x27;Title&#x27;]}\n📈 {item[&#x27;Rank_Score&#x27;]}次/时 | {item[&#x27;Link&#x27;]}\n&quot;
        
        send_feishu_notification(push_msg)
        print(&quot;🚀 飞书推送已同步更新！&quot;)
    else:
        print(&quot;❌ 本轮未发现高价值情报。&quot;)

if __name__ == &quot;__main__&quot;:
    run_monitor()
```

此致，感谢！