# 0 零基础用 Python 监控 YouTube：从 1250 条视频里，我找到了 55 粉 8.7 万播放的爆款

嗨，我是 Lily 姐，长期潜伏在行业一线观察。刚走出行动营，经历了一场难忘的实战。身兼 YouTube、Sora、技术三重新手身份，同时在“编程出海”与“视频出海”双营打滚。第一周完全迷茫，索性把选题调研打造成一套自动化系统。

#### 核心成果：

零成本搭建，靠 Python 脚本实现全天候自动监测。从 1250 条视频中提炼出 125 条高价值样本，率先锁定 Sora 奇幻科技赛道中 Rank_Score 871.73 的超级爆款——仅 55 个粉丝，播放量却突破 8.7 万。

#### 适合人群：

YouTube 创作者、视频出海新手、想系统化选题但不懂代码的内容工作者

#### 你将收获：

完整自动化监控系统（附源码）

可复制的 7 天实操路径

爆款筛选算法（Rank_Score 模型）

避坑指南（5 个致命错误）

---

## 一、为什么非得构建这套系统？（核心痛点与三大致命伤）

在 YouTube 出海赛道，选题调研既费时又关键。传统人工方式有三大硬伤：

1. **时间黑洞**：人工刷视频，花 2-3 小时可能只能捞到十几条有效数据，还无法形成系统化数据库。

2. **幸存者偏差**：你刷到的爆款都是算法已经推起来的，容易忽略“正在起飞”的黑马。

3. **数据碎片化**：各类插件抓取的数据零散，难以横向对比，更看不到热点流动趋势。

结果：选题靠运气，效率低下，方向不笃定。

## 二、解决方案：自动化取代人工重复劳动

### 核心思路：让代码替我干活

在“编程出海”和“视频出海”双营挣扎时，我突然想到：既然在学编程，何不让代码替我干活？

于是我请 Gemini 帮我设计抓取逻辑，重点监控近两天新增视频，并计算“每小时爆发力”。

数据抓取阶段，它借助 YouTube API 像雷达一样全网扫描关键词。

抓取回来后，脚本在内存中快速运行逻辑，自动去重，并算出那个决定生死的“爆款时速”。

### 系统架构：

YouTube API（数据源）

↓

Python 脚本（自动抓取+清洗+计算）

↓

飞书机器人（每天早上 8 点推送）

### 为何首选 Python，而非 N8N 或 Coze？

或许会有人问：Coze 和 N8N 不也能做吗？当然能。但 Python 安装一次后，每次直接跑脚本就行，无需开 Docker，也不用配 N8N 节点。扔进命令行运行一下，不满意随时让 Gemini 改脚本。一键复制粘贴，调整更灵活。

## 三、完整实操指南：新手也能一键启动

### 准备工作与“双钥匙”申请

很多同学看到 .py 结尾的文件就头大，其实它只是“导师+指令清单”。

#### 我的“AI 导师”：Gemini

整个过程中，Gemini 是我的首席架构师兼救火队长。无论会不会，甚至报错到想摔电脑，都丢给它推进和修复。

> **💡 Lily 姐秘籍：** 遇到报错别慌，把黑框里的英文全选复制给 Gemini，问：“我运行脚本出错了，请告诉我怎么修？”它比谁都耐心。

#### 两把核心“钥匙”：API 申请指南

脚本要干活，得先到 YouTube 的数据库和飞书的门口“刷脸”。申请链接如下，若迷路，直接问 Gemini，它能一步步带你点：

+ **YouTube Data API v3**：去 Google Cloud Console。

+ **作用**：让脚本合法进入 YouTube 后台“查户口”。每天免费额度 10,000 配额（足够用）。

+ **注意**：必须启用 YouTube Data API v3 服务。

+ **飞书群机器人 Webhook**：在飞书群点“设置” -> “机器人”。

+ **作用**：让脚本学会“说话”，每天早上 8 点把情报自动推送到手机。

+ **获取方式**：复制 Webhook 链接即可。

+ **常见坑**：找不到“自定义机器人”选项？→ 说明企业权限未开启，去飞书管理后台开启。

![](img/a3b1f5b419a785399795e1e4c3442787.png)

### CMD 运行三部曲：新手也能一键启动

我们要把过程在“黑框框”（CMD 终端）里还原。

**第一步：安装 Python 环境** 前往 Python 官网下载安装包（3.8+ 版本）。

> **🔴 重点警告：** 安装时一定要勾选底部的“Add Python to PATH”！不勾这一句，后面全是泪，黑框框会提示“不认识 Python”。

> 关键操作：安装时务必勾选“Add Python to PATH”。

> 验证安装：打开 CMD 输入 python --version，显示版本号即成功。

**第二步：安装谷歌 API 依赖包** 打开 CMD（Win 键搜“cmd”回车），把下面这一行代码复制进去，然后回车。这一步给 Python 装上“专业工具箱”：

> 安装依赖包：打开 CMD（Win 键搜索 cmd），复制粘贴这行代码，回车：

```
pip install google-api-python-client isodate requests pandas
```

> 如何判断成功？

> 看到 Successfully installed...字样 → 成功

> 看到 Requirement already satisfied→ 之前装过了，也是成功

![](img/3484bb89a4e8e2b1a5c3d5ae97b025ff.png)

![](img/e664893e14324e4f262dc36d71e297dd.png)

如果你和我一样之前安装过，系统会淡定提示：Requirement already satisfied: google-api-python-client in... 看到这个，说明“工具箱”已齐。

**第三步：修改脚本，运行起来！**

1）右键打开文末脚本，找到这 3 行，填入你的密钥：

> API_KEY = "你的 YouTube API 密钥"

> FEISHU_WEBHOOK_URL = "你的飞书 Webhook 链接"

> GEMINI_API_KEY = "你的 Gemini 密钥（可选）"

修改关键词（可选）：KEYWORDS = ["Sora", "AI Video", "你的关键词"]

2）一键运行（10 分钟搞定）

Windows 用户：

按 Win+R，输入 cmd，回车；

输入 cd（后加空格），把脚本文件拖进黑框，回车

输入 python youtube_monitor.py，回车；

Mac 用户：

打开终端（Terminal）；

输入 cd，把脚本拖进终端，回车；

输入 python3 youtube_monitor.py，回车；

问：如何判断运行成功？

答：黑框里不断出现“正在扫描情报源：Sora”；最终生成 CSV 文件：Sora_Insight_01311200.csv；看到视频数据滚动出现 → 成功！

飞书群收到 Top 15 爆款推送 → 完美！

> 💡 Lily 姐深度提醒：别在“机器人”这里转圈圈！

很多同学问，飞书机器人到底要不要申请 API？我的血泪教训是：如果只想每天坐等简报，直接用 Webhook 最快！

我当时也在飞书开放平台那一大堆 App ID、Secret、权限配置里绕晕了，感觉像在考研。后来 Gemini 告诉我：对于刚起步的监控脚本，直接在群设置里点“添加自定义机器人”拿 Webhook 链接就行。

**注意：** 如果你在群里找不到“自定义机器人”，那是公司或团队权限没开。别硬刚，去问 Gemini：“飞书群设置里找不到自定义机器人选项，怎么在后台开启？”它会带你去管理后台一键搞定。

### 实操过程：脚本内容见文末

#### 脚本核心逻辑（技术原理）：搭建 48 小时/24 小时监控双漏斗

脚本分为三个模块：抓取、清洗、汇报。看不懂没关系，反正都封装在文末脚本里，看不懂可跳过。

+ **数据抓取**：先通过 YouTube API 像雷达一样全网扫描关键词。

+ **数据清洗**：抓回来后，在内存中飞速运行逻辑，自动剔除重复项，并计算决定生死的“爆款时速”。

+ **自动化汇报**：把筛选出的 Top 10 爆款信息格式化，生成飞书机器人可读的消息文本，确保每天早上 8 点，数据准时跳进手机飞书群，叮一声，黄金万两。

#### Gemini 关键提示词（Prompt）

为了让脚本不仅能动，还要好用，我反复调优了提示词：

> **Prompt 1（逻辑构建）**：“我是一个编程小白，我需要写一个 Python 脚本。目标是每隔 24 小时监控 YouTube 上包含关键词 'Sora AI' 的最新视频。请帮我设计数据结构，包含标题、链接、播放量和发布时间，并按播放量排序。”

> **Prompt 2（异常修复）**：“脚本运行报错 502，且我的 netstat -ano 显示 7890 端口已建立连接但数据传不回来，请帮我排查是不是 Windows 网络重置导致的物理链路断裂，并给出修复步骤。”

### 工作流与逻辑总结

#### 自动化运行全景（从数据到飞书）

把这套系统想象成一套自动化净水系统：

1. **水源抽水（YouTube API）**：雷达全网扫描，把 1250+ 条“原始混水”抽上来。

2. **三级过滤（Python 脚本）**：

+ 第一层：时长、播放量物理过滤（滤掉沙子）。

+ 第二层：Rank_Score 爆发力计算（滤掉死水）。

+ 第三层：Gemini AI 语义筛选（滤掉杂质，留下精华）。

3. **精准入户（飞书机器人）**：每天早上 8 点，把过滤好的“纯净情报”送到杯子里。

### 双钥匙申请说明

（同前文，此处不再赘述，请回顾上方“两把核心钥匙”部分。）

### 爆款加速度算法拆解

**（备注）：** 高爆发评分逻辑：什么是 Rank_Score？可以理解为爆发时速。我不使用播放量排序，因为大号发个垃圾视频播放量也高。我们用的是小时级别的爆发力评分（Rank_Score）。核心公式：

Rank Score = Views / Hours

这就是视频的“爆款加速度”。

+ 一个 100 万粉丝的号，播了 10 万次，Rank_Score 很低，说明是靠老粉撑场面，参考价值不大。

+ 我抓到的某数据：粉丝只有 55 个，播放却有 8.7 万。它的 Rank_Score 高达 871.73！

+ **结论**：分值越高，说明视频的“原生爆发力”越强，算法正在疯狂推送。这才是我们要“像素级对标”的真爆款。

### 为什么这套方法有效

#### 1. 消除粉丝基数影响

#### 2. 发现“正在爆发”的视频

#### 3. 优先捕捉算法推荐的潜力股

实际案例：

Pani Puri Car 视频：55 粉丝，8.7 万播放，发布 100 小时

Rank_Score = 87000 / 100 = 870

结论：这是算法正在疯狂推送的超级爆款！

### 数据解读方法（从数字到决策）

核心看板指标：

Rank_Score → 爆发潜力（>500=超级爆款）

Subscribers → 低粉高播=蓝海机会

Category → 发现热点聚集的分类

Tags → 提取高频关键词

热点流动分析（我的真实发现）：

迪拜理发机（1 月初）

↓

全自动美容机（1 月中旬）

↓

宠物智能房（1 月下旬）

↓

儿童安全舱（当前趋势）

如何用于选题？

跟随趋势：做“儿童安全舱”类视频

提前预判：根据规律推测下一个热点（可能是老人科技）

差异化：在同一热点下寻找未被覆盖的角度

## 四、避坑指南：Lily 姐的血泪教训

这个过程中，最难的不是写代码，而是系统环境冲突。如有未知问题，一律交给 Gemini，包括但不限于：

+ **别在“机器人”这里转圈圈**：直接用 Webhook 最快！不要在 App ID、Secret 权限配置里绕晕。

+ **物理链路修复**：如果连接断了，通过 Gemini 引导检查 PID 进程，从监听模式改到全局模式。

+ **换钥匙**：代码开头那两个 XXXX 必须换成你申请的长串密钥。

+ **配网络**：如果看到 Proxy 或端口设置，记得和你的魔法上网工具端口对齐（如 7890）。

+ **装依赖**：一定要在 CMD 里跑完那句 pip install...

## 五、数据复盘与成果展示

### 核心数据漏斗

我的“数字分身”完成了一次从大海捞针到精准落位的过程：

+ **全量抓取（Fetched）**：1250+ 条。脚本在 YouTube 的 #ai、#sora、#dubai 等关键词母池中，通过 API 实时检索到超过 1250 条相关视频线索。

+ **自动化清洗（Cleaned）**：125 条。这是最关键的一步。脚本自动剔除播放量低于 50 的废弃号、时长不符的视频、以及纯广告内容，最终沉淀出 125 条具有研究价值的“爆款种子”。（逻辑：脚本通过时长过滤（>5s）、播放量硬指标（>50）以及最重要的 AI 语义筛选（剔除标题党、纯搬运、非奇妙科技类视频），才把 1250 条杂讯提纯成了这 125 条含金量极高的“爆款种子”）

+ **高爆发种子（Useful）**：47 条。在这 125 条精选数据中，通过 Rank_Score 模型筛出 47 条爆发评分 >10 的高潜力视频。正是这些视频，帮我锁定了 Pani Puri car（互动比 871.73）和 Dubai AI Salon 这样的顶级选题。

### 实时监控结果展示：自动推送到飞书群，效果如图

![](img/56646088539e0c682f59cf80af7d5bb8.png)

![](img/e1d1fd2cd66d98d5fffbef0318a037a3.png)

### 投入产出对比（ROI）

**人工刷视频：**

时间投入：2 小时/天 × 7 天 = 14 小时

数据量：约 60 条有价值视频

问题：幸存者偏差、无法追踪热点流动

**自动化脚本（新方法）：**

一次性投入：2.5 小时（学习+配置）

日常维护：10 分钟/天（查看报告）

数据量：125 条/天 × 7 天 = 875 条

额外收益：24 小时实时监控、热点流动分析、可复用

**ROI 计算：**

节省时间：14 小时 - 1.17 小时 = 12.83 小时/周

数据质量提升：875 条 vs 50 条（17.5 倍）

持续收益：脚本可长期使用，边际成本趋近于 0

## 六、关键洞察：125 条数据揭示“热点流动”

通过脚本连续运行，第一次运行时即抓取到 125 条核心爆款数据。对比分析后，我发现了奇妙科技赛道的密码：

+ **热点的进化链**：爆款题材具有“迁移性”。从最早的迪拜理发机爆火后，流量迅速流向同质感的全自动美容机，接着是宠物科技房，现在最新的趋势是儿童智能安全舱。

+ **高仿真 > 赛博风**：数据证明，观众对“一眼假”的赛博滤镜已经疲劳，反而是极其写实、有真实机械互动的“高仿真”视频（如 Pani Puri car）互动比最高。

+ **新号机会**：在我的 Rank 表单里，Top 5 往往是订阅数极低的新号，这给了我极大的笃定感。

## 七、立即行动指南：

### 新手 7 天计划

Day 1：申请 YouTube API（30 分钟）获得 API 密钥

Day 2：安装并熟悉 Python 环境（1 小时），CMD 输入 python 有响应

Day 3：配置脚本 + 首次运行（1-2 小时），生成 CSV 文件

Day 4：学习数据解读（1 小时）能识别 Rank_Score 含义

Day 5：优化关键词（30 分钟）抓取数据符合自己赛道

Day 6：设置定时任务（30 分钟），实现每天自动运行

Day 7：总结首周数据（1 小时），找到 1-2 个可执行选题

### FAQ

Q1：我完全不懂编程，能学会吗？

A：可以！我也是零基础。关键是：不需要理解代码原理，只需“复制粘贴+填空”，遇到报错直接问 Gemini/GPT，复制错误信息即可，实际操作时间<3 小时。

Q2：脚本会不会被 YouTube 封号？

A：不会。因为：使用官方 API，完全合规。免费额度内使用（每天<100 次请求）。只读数据，不涉及任何写操作。

Q3：能监控中文视频吗？

A：可以！修改 KEYWORDS 为中文关键词即可：KEYWORDS = ["AI 视频", "Sora 教程", "视频生成"]

Q4：为什么不用 N8N/Coze？

A：对比如下：

N8N：需要 Docker 环境，节点配置复杂

Coze：依赖平台稳定性，自定义能力弱

Python 脚本：一次配置，本地运行，随时修改，无平台依赖

Q5：如何设置每天自动运行？

Windows：用“任务计划程序”

Mac：用 crontab

具体教程：问 Gemini“如何设置 Python 脚本定时运行”

### 进阶优化方向

优化 1：多赛道监控

复制脚本，修改关键词

例如：sora_monitor.py、tech_monitor.py、beauty_monitor.py

优化 2：增加数据维度

抓取评论关键词（情感分析）

分析视频标签共现（找高频组合）

追踪频道成长轨迹（持续监控同一频道）

优化 3：可视化看板

用 Tableau/Power BI 导入 CSV

# 打造互动数据看板
## 追踪热点实时位移

### 5.4 必备工具与学习资源

**核心工具：**

[√] Python 3.8 及以上版本（python.org）

[√] 系统自带命令行工具（CMD 或 Terminal）

[√] 飞书或企业微信（用于消息推送）

[√] VSCode（选装，可获得更好的编码体验）

**学习资源：**

YouTube Data API 开发文档：developers.google.com/youtube/v3

B站搜索“Python 零基础教程”，快速补齐编程基础

对 Gemini 直接说：“我想学 X，请给我一条学习路径”

---

## 八、复盘沉淀：告别焦虑，锚定方向的笃定感

这份复盘不只是技术笔记，更是把握项目主动权的心态转折。

1. **工具的定义权胜过工具的使用权**：过去我是插件的附庸，四处寻找却用得磕磕绊绊；如今我是数据的调度者。

2. **构建确定感**：每天都能清晰看见全球热点的流动路径，我再也不为“明天拍什么”发愁——只需遵循数据指引，在那片蓝海中打造极致 10 秒短片。

3. **零代码基础也能杀出重围**：只要把痛点交给 AI（Gemini），哪怕不懂编程，也能搭建专属的情报监控系统。

特别感谢教练的悉心指导与调优。希望这段经历，能给正在选题迷雾中摸索的朋友们一些启发。

1. **小账号也能造爆款，是唯一出路**：在我整理的 125 条清单里，排在第 3 位的“Pani Puri car”，账号仅 55 粉丝，却在短时间内斩获 8.7 万播放。若非脚本算出的 Rank_Score（871.73），我可能会将其视作普通视频轻轻划过，从此错过这个超级选题。

2. **选题流转有迹可循**：将 24 小时与 48 小时两份报告做对比，我发现“理发机”的热度正沿着“迪拜理发机→美容机→宠物机→儿童舱……”这条路径迁移。靠数据捕捉到的这种“脉络”，让我的选题从盲目跟风变成了提前预判。

---

## 九、附件：脚本源码

**自动化监控脚本源码**

拿到代码的同学请务必核对以下三点，否则“水管”接不通，数据跑不起来：

1. **更换密钥**：代码开头的两个 XXXX 处，必须替换为你申请的长串密钥。

2. **对齐网络**：若脚本中出现 Proxy 或端口设置，请与你的代理工具端口保持一致（常见如 7890 或 12334）。

3. **安装依赖**：一定要在 CMD 里完整运行那条 pip install... 命令。

这三项都通了之后，剩下的交给机器自动完成，你只需“坐等汇报”即可。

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

全部内容到此结束。最后，衷心感谢每一位朋友的阅读与支持。