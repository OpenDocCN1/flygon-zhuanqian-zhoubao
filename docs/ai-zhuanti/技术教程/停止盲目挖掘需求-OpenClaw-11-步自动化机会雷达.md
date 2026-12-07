# 停止盲目挖掘需求：OpenClaw 11 步自动化机会雷达

我是XXX。我用 OpenClaw 构建了一套全自动化的需求探测体系，每天清晨手机都会推送一份最新的机会清单。下面我将完整拆解这套体系的搭建思路、每一步的执行方式、使用的工具以及关注的核心指标，读完后你可以直接复制搭建。

先说结论：整套系统共 11 个步骤，拥有搜索和社区两个发现入口，最终汇入同一条判断链路。部署在 OpenClaw 上，通过一个定时任务每天自动执行。

种子词  
→ ① 新词发现（Google Trends）  
→ ② 老词筛选（关键词数据库）  
→ ③ 第一次合并  
→ ④ Hacker News 信号扫描  
→ ⑤ GitHub 信号扫描  
→ ⑥ Tavily 社区验证  
→ ⑦ 社区词 → 趋势桥接  
→ ⑧ 社区词趋势验证  
→ ⑨ 第二次合并  
→ ⑩ SERP 竞争分析  
→ ⑪ 最终分级 shortlist  

下面逐节拆解。

![OpenClaw GitHub](img/9d921f962e610e6008b6d46c82965db9.png)

—— ✦ ——

**01 构建种子词库**

挖掘需求的起点始终是基础词汇。基础词汇不应凭主观臆断，而应是你目标品类的标准表述。

**选词思路：**

• 你所在细分领域的核心术语（例如打造 AI 工具导航，可将 ai generator、ai detector、ai editor 等作为基础词）

• 竞争对手排名靠前的关键词（可用 Ahrefs/Semrush 查看竞品表现优异的词项）

• 用户实际在搜索框输入的措辞（可参考 Google Suggest、Answer the Public）

**我的实践**：维护一份 `「seed_roots.json」` 文件，内置 127 个根词，流水线运行时自动调用。

基础词数量无需庞大，但需覆盖你关心的品类。后续流程会自动进行扩展。

—— ✦ ——

**02 捕捉新词：用 Google Trends 锁定正在升温的表达**

这一步要完成一件事：在巨大的候选词池里，筛出搜索热度正在走高的新表达。

![Google Trends 趋势对比](img/6af141f7c01e284a19924cf41243e4f2.png)

具体做法如下：

先用 pytrends 库调用谷歌趋势接口，批量检索候选词；再把每个词和基准词（我用的基准是 "gpts"）放在一起对比趋势。随后计算三项指标：过去一年的平均搜索占比（avg_ratio）、最近一个月的占比（last_ratio，用于研判当前势头）以及趋势斜率（slope，正值代表上升，负值代表下降）。

判定规则：

*   若 last_ratio 大于 6 且 slope 大于 0，标记为🔥强劲上升；
*   若 avg_ratio 大于 3 且 last_ratio 高于 avg_ratio，标记为📈稳步上升；
*   若 slope 小于 0 且 last_ratio 低于 avg_ratio，标记为📉正在衰退，直接跳过。

自动过滤三类干扰项：品牌词（比如 DeepSeek、ChatGPT、Midjourney，那是别人的流量）；娱乐词（比如 taylor swift、minecraft，与业务无关）；成熟大词（比如 free vpn、pdf converter，赛道已极度红海）。

参数设定：每轮检索 54 组趋势数据，从中选出前 80 个候选词进入下一环节。

—— ✦ ——

**03 老词筛选：从关键词库里淘出被低估的成熟词**

新词线找的是“正在升温”的表达，老词线找的是“已有搜索量但竞争还不算激烈”的词。

**数据源**：关键词数据库（我用的是 DataForSEO 的 Keywords Data API，Ahrefs API 或 Semrush API 均可）。

**具体筛选：**

第一步，从 127 个种子根词出发，每个根词提取 20 个相关词。

第二步，按以下条件过滤：

*   月搜索量超过 1000（太小的不考虑）

*   关键词难度（KD）低于 30（太难的打不过）

*   剔除品牌词

*   剔除纯导航词（例如“gmail login”）

第三步，按 search_volume 除以 KD 的比值排序——**搜索量越高、难度越低，机会越大**。

参数设定：127 个根词 × 每个 20 个 = 最多 2540 个候选，过滤后通常还剩 200-400 个。

—— ✦ ——

**04 第一次合并：新旧候选词汇合并与去重**

同一个词可能会同时出现在新词线和老词线中，因此需要把两条线的候选词汇合并到一个池子里，自动去重，保留双方的证据，避免重复计算。

这个步骤并不复杂，却非常必要。

—— ✦ ——

**05 社区信号层：Hacker News、GitHub 与社区捕捉**

本系统最具差异化的部分在于社区信号。**技术社区里的讨论往往比搜索趋势早 3-6 个月出现。**

![Hacker News 首页](img/f49d2310c7f779b58fdd342530fa0474.png)

**Hacker News 扫描**

工具是 Algolia HN Search API（免费，无需密钥）；方法是用候选词检索过去 30 天的帖子和评论；观察指标包括提及频次、讨论深度（评论数量）以及情感倾向（正面讨论还是吐槽）。举个实际例子：我在 Hacker News 上注意到 "ai humanizer" 被高频提及时，谷歌趋势上它还只是一条微弱的上升曲线。

![GitHub Trending](img/f825542e9446ffef4963997609744a26.png)

**GitHub 扫描**

工具是 GitHub Search API；方法是扫描近期 star 增长迅速的仓库，提取仓库名、topic 和 description。其价值在于：**仓库名称本身就是一种需求的产品化表达**。比如仓库叫 "ai-tattoo-generator"，那么 "ai tattoo generator" 就是一个候选关键词。

**Tavily 社区验证**

工具是 Tavily Search API（$1 可搜 1000 次）；方法是针对候选词在 Reddit、Product Hunt 上搜索讨论；观察内容包括用户讨论的痛点、对比的工具、抱怨的问题。之所以不直接用 Reddit API，是因为 Reddit API 限制多且不稳定，Tavily 的间接抓取更省事。

**🔴 关键设计：社区词不直接进入 shortlist。**

这是很多人容易掉进去的坑。Reddit 上的热议不代表有搜索量，GitHub 上的火爆不代表 SERP 可切入。

所以我设计了一个“回流”机制——

—— ✦ ——

**06 社区词回流验证：新增词必须重新过一趟趋势检验**

从社区中捞取的候选词，会被重新送回谷歌趋势做趋势验证。

**具体流程：**

第一步，运行 `「build_trend_candidates_from_community.py」`，从 HN/GitHub/Tavily 的结果中提取候选关键词。

第二步，运行 `「run_community_trend_validation.py」`，使用和新词线相同的趋势逻辑进行验证（avg_ratio、last_ratio、slope）。

第三步，验证通过的词并入主候选池（第二次合并）。

**设计思路：**

来源可以各异，但判断标准必须统一。无论词源自趋势工具还是 Reddit，最终都要过同一条验证链。

**这一步的意义：社区层既能补充词汇，也必须把补充出来的词送回统一判断链路。**

—— ✦ ——

**07 SERP 主判断：谁在首页决定一切**

到这一步，候选词已经完成趋势验证和社区验证。但还差最关键的一刀：**SERP 竞争格局分析。**

![DataForSEO](img/27451b539847e524b6a4b0a05610ad5b.png)

**工具**：DataForSEO SERP API（单次查询 $0.002，价格很低）

**判断方法：**

1. 抓取前 10 个搜索结果

2. 把每个域名分类为“大站”或“垂直站”

3. 计算比例

**大站清单**（我维护了 30 多个）：

Wikipedia、Amazon、YouTube、Reddit、Forbes、PCMag、CNET、G2、Capterra、OpenAI、Anthropic、Figma、Canva、Adobe、Grammarly、Turnitin……

**评估标准：**

| SERP 格局 | 结论 | 建议 |

|---|---|---|

| 垂直 ≥ 7 : 大站 ≤ 3 | 🟢 搜索结果页对小站友好 | 值得继续 |

| 垂直 5-6 : 大站 4-5 | 🟡 有一定空间 | 可观察 |

| 垂直 ≤ 4 : 大站 ≥ 6 | 🔴 大站锁死 | 不值得做 |

**今日墨探（我的市场 Agent）跑出的真实数据：**

![墨探自动输出的需求挖掘结果：3 个值得继续、2 个可观察](img/bde13456d1b1896e21a10185235a4ceb.png)

• **ai character generator**：月搜 22,200，KD 19，垂直 7 : 大站 3 → ✅ 最值得做，可切角色类型子方向

• **ai anime generator**：月搜 8,100，KD 15，垂直 7 : 大站 2 → ✅ 值得做，趋势稳定、竞争可控

• **email generator**：last_ratio 6.25x（最近热度飙到基准 6 倍），垂直 7 : 大站 2 → ✅ 值得继续观察

• **ai detector**：垂直 3 : 大站 7 → ❌ 大站锁死

• **free ai checker**：垂直 2 : 大站 8 → ❌ 大站锁死

—— ✦ ——

**08 最终分级：三类去向**

候选词走完整条链路后，会被分为三类：

**✅ 值得继续**：搜索结果页可切入 + 趋势、数据、社区中至少两个维度有证据。可以开始产品规划。

**⚠️ 可观察**：有一定信号但证据不够充分，或者 SERP 竞争不确定。放入观察池，下周再跑一次观察变化。

**❌ 不值得做**：大站锁死、品牌词、娱乐噪音、或者趋势在下降。直接排除。

**本轮从几百个种子词中最终产出：13 个值得继续，3 个可观察，其余全部淘汰。**

—— ✦ ——

**09 在 OpenClaw 上如何运行**

**脚本结构：**

scripts/

├── run_full_keyword_research_pipeline.py  # 主编排脚本

├── run_new_word_pipeline.py               # 新词发现

├── run_old_word_pipeline.py               # 老词筛选

├── merge_keyword_candidates.py            # 候选词合并

├── run_hn_signal_scan.py                  # HN 扫描

├── run_github_signal_scan.py              # GitHub 扫描

├── run_tavily_community_scan.py           # Tavily 社区验证

├── build_trend_candidates_from_community.py  # 社区→趋势桥接

├── run_community_trend_validation.py      # 社区词趋势验证

├── run_keyword_research_review.py         # SERP 分析

├── build_final_keyword_shortlist.py       # 最终分级

└── keyword_pipeline_common.py             # 公共函数

主脚本 `「run_full_keyword_research_pipeline.py」` 按顺序调用 11 个子脚本，每一步的输出存到 `「data/pipeline_results/」`，最终 shortlist 存到 `「reports/」`。

**OpenClaw 定时任务配置：**

我为市场 Agent（墨探）设置了一个 daily cron job。每天早上自动执行完整链路，跑完后自动把结果发送到 Telegram 群组。

**各步骤外部 API 与实际费用：**

| 步骤 | 接口 | 单价 | 实际费用 |

|---|---|---|---|

| 新词趋势 | pytrends（免费） | $0 | $0 |

| 老词数据 | DataForSEO 关键词数据 | $0.009/次 | ~$1.65 |

| HN 扫描 | Algolia HN API | $0 | $0 |

| GitHub 扫描 | GitHub 搜索 API | $0 | $0 |

| 社区验证 | Tavily Search | $0.001/次 | ~$0.05 |

| SERP 分析 | DataForSEO SERP | $0.002/次 | ~$0.03 |

| 趋势验证 | pytrends（免费） | $0 | ~$0.69 |

整套流程每次运行的实际成本大约在 $2-3 之间。每天运行一次，一个月大约 $60-90——比一个 Ahrefs 标准订阅（$99/月）还便宜，同时你能拿到每天更新的、经过完整验证的机会清单。

DataForSEO 注册即送 $50 免费额度，足够免费使用半个多月。

—— ✦ ——

**10 你自己搭建需要准备什么**

如果你想参照搭建一套，需要准备以下内容：

1. **OpenClaw 已部署**（一台 VPS 即可）

2. **DataForSEO 账号**（注册送 $50 额度，能用很久）

3. **Tavily API Key**（$1 可搜 1000 次）

4. **Google 账号**（pytrends 免费）

5. **一份种子词列表**（你所在业务领域的核心关键词，20-50 个即可）

6. **Python 运行环境**（全部脚本使用 Python 编写）

不需要订阅 Ahrefs 或 Semrush 的高价套餐（两者起步价分别为 $99/月和 $129/月）。整套系统的数据源成本每月不足 $12。DataForSEO 注册即送 $50 额度，够你使用大半年。

—— ✦ ——

**结语**

**2026 年，独立开发者的核心瓶颈正在从“不会开发”转向“不知道做什么”。**

AI 让写代码变得简单，让设计变得简单。但“找到一个值得做的方向”这件事，仍然需要判断力。而判断力需要数据支撑。

这套系统的作用就是：**让 AI 帮你完成判断前的所有脏活——收集、清洗、验证、分级——你只需要看结论、做决策。**

Agent 跑数据，人做判断。这才是正确的分工。

**AI 最有价值的用法，不是取代你的思考，而是帮你跑完思考前的那些脏活。**

你现在是怎么寻找需求的？评论区聊聊，我每条都会看。