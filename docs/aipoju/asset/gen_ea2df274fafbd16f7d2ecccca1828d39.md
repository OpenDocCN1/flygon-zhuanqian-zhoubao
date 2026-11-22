交付前兜底：四张自检卡

功能卡：目录能否点击？跳转后是否落在正确章节？回目录的入口明显吗？

数据卡：场次和条数是否匹配？有没有把两场错误地合并成一场？

界面卡：手机端会不会溢出边界？长标题会不会被强制断成两行？

异常卡：空值如何处理？重复提交会不会出错？换一台电脑还能不能正常运行？

四张卡都要亲自点一遍。AI声称“已修复”，不等于真的通过测试；它说“已整理好”，也不等于场次齐全。我吃过这个亏，所以每次交付都老老实实亲自点一遍，不轻信AI的那句“好了”。

八、下一步：把这套流程接回去

第二个Skill上线让我意识到，上架并非终点，而是全新的起点。它迫使我将过去凭感觉完成的工作，转化为每一步都能讲清楚的事。因为要把内容写进Skill，就必须回答三个问题：这一步做什么？失败后怎么办？如何判断做对了？这三个问题，是我从未认真作答过的。

如今我会这样操作：换一批完全不同的直播课件，重新跑一遍这套流程，只替换输入，步骤保持不变，跑通了才敢称可复用。否则只能等下一期，那不算验证。

每踩过一个坑，我就会把它补进这两个Skill里，让它们越来越厚实。

如果你也想把一套手工流程沉淀成Skill，我最想说的一句话是：先明确做什么、不做什么，再写功能。我第一次就是反着来，被退回一次才醒悟。资料不是堆完就交了，而是你说的每句话，都要能兑现。

九、致谢

2026.10.29优秀资料官.jpg

衷心感谢洋哥和破局平台开放了CLI，让我们有机会基于自有内容，打造真正想要的Skill。本期获评优秀资料官，离不开三位运营：王庆、运营鑫、乔的指导与支持。

还要感谢FDE初探营一群的兔女财领队，特别感谢您让我主持一场群内分享，虽然后来因突发情况未能主持，这份信任弥足珍贵；二群的杜汭锜领队，感谢您主动接手相关事宜，这份暖心支持让我倍感安心。

两位领队面对突发事件时灵活调度的默契，既展现了破局优秀领队的带营能力，又诠释了破局真诚、聚焦、利他的理念。借此文，我由衷感谢两位领队的信任、理解与支持，在营期间得到两位的用心点拨，受益匪浅，随缘而遇，感恩遇见。

文末我附了四个附录，有需要的朋友请拿走：Skill提审前自查清单、蓝色风格群内干货分享、群聊问答提取代码、12期WorkBuddy铸造营结营知识盘点。你觉得把这套流程做成Skill，哪一步最容易出问题？评论区聊聊，我帮你对照清单看一眼。

十、附录

附录一：SKILL提审前自查清单，照着打勾再传

这张表是我每次打包前的终极关卡。上面的10个坑，按顺序对应下面的10条。每条都是“如何避开那个坑”。提审前过一遍，打勾就能绕开。

☐ 1. 确认自己打包的是最终版吗

☐ 2. 提审前已全部自查到位、确认这就是最终版，不指望提交后再改

☐ 3. 交付前，自己当最不懂的那个人，从头用一遍了吗

☐ 4. 卡片上承诺的重点，正文都展开印出来了吗

☐ 5. 边界说明、差异点写在第一屏，描述里也写了一遍吗

☐ 6. 视觉皮肤从卖点里拿掉了吗

☐ 7. 包里只有给使用者看的文件吗

☐ 8. 脚本复制到空目录实测全绿、没有硬编码本机路径了吗

☐ 9. 打包后全文搜过项目名、残留了吗

☐ 10. 提交后，打算去商城点开验证一遍吗

附录二：蓝色风格群内干货分享（版式规格+核心CSS）

我一直沿用这一套做群内问答汇编和干货输出，涵盖了11-12期小红书虚拟产品行动营、12期FDE初探营，一直到WorkBuddy铸造营，确保每份文件的版式统一、不走样。

一、版式骨架

header（蓝色渐变头部+主标题+副标题+4个emoji胶囊，需在单行内完整展示）→ .stat-row（四个大型数据卡片）→ .toc-row（带编号的圆点导航卡，支持点击跳转）→ .card（蓝色左侧竖条章节标题+浅蓝背景问答区域）→ .footer。

二、配色标准（直接套用，请勿擅自修改）

| 用途 | 色值 |
|------|------|
| 顶部渐变 | linear-gradient(135deg,#1e3a8a,#2563eb 55%,#3b82f6) |
| 章节竖条 | #1e3a8a |
| 问号标签/统计数字 | #1d4ed8 |
| 问题正文 | #1e3a8a（加粗） |
| 回答标签 | #059669（绿色） |
| 回答正文 | #374151 |
| 问答区背景 | #f6f8fa |
| 页面底色 | #f6f8fb |
| 导航圆点配色顺序 | #2563eb / #0891b2 / #059669 / #7c3aed / #ea580c / #db2777 / #64748b |

三、字号（pt，直接使用，不要换算成px）

主标题19 | 副标题9.4 | 胶囊9.4 | 统计卡数字12.8 | 导航卡编号/标题10.5、条数9.4 | 章节标题13.5 | badge 9.4 | 正文Q/A 11.1。

四、色块语义（内容层约定）

💡 蓝：给学员的方法与提示；⚠ 橙：核心结论与关键提醒；📌 藏青：金句；✅ 绿：清单与可执行步骤。

五、核心样式（精简版，完整版见蓝色风格群内干货分享Skill）

/* 蓝色风格 · 核心规则 */

header { background:linear-gradient(135deg,#1e3a8a 0%,#2563eb 55%,#3b82f6 100%); color:#fff; border-radius:0 0 26px 26px; padding:42px 20px 34px; text-align:center; }

.stat-row { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; }

.stat-pill { background:#fff; border-radius:14px; padding:18px 10px; text-align:center; }

.stat-pill .n { font-size:12.8pt; font-weight:800; color:#1d4ed8; }

.toc-row { display:grid; grid-template-columns:repeat(5,1fr); gap:11px; }

.card { background:#fff; border-radius:16px; padding:22px 24px; margin-bottom:20px; }

.section-title { display:flex; align-items:center; gap:10px; font-size:13.5pt; font-weight:800; padding-left:12px; border-left:5px solid #1e3a8a; }

.qa-box { background:#f6f8fa; border-radius:14px; padding:16px 18px; }

.qa-item { padding:9px 0; border-bottom:1px dashed #d7dce3; }

.qa-q .qtag { color:#1d4ed8; font-weight:800; border-right:2px solid #1d4ed8; padding-right:6px; }

.qa-q .qtxt { color:#1e3a8a; font-weight:700; }

.qa-a .atag { color:#059669; font-weight:800; }

.footer { text-align:center; color:#6b7280; border-top:1px dashed #c9d1d9; }

六、两个铁律

分页：.qa-item 禁止使用 break-inside:avoid，否则长答案会被整段推至下一页，导致半页空白；仅对 .stat-pill、.toc-item、.flow-box、table 使用 avoid。

回跳不要依赖 position:fixed：Chrome 打印时 fixed 仅渲染一次，正确做法是在每个板块卡片右上角放置目录与顶部链接，并在每10条面包屑内嵌回跳，这样PDF翻到任何页面都能返回目录。

附录三：群聊记录转问答的核心代码

那份共101条的问答，并非我逐条手动录入。群聊导出的docx文件里堆积了几千条消息，靠肉眼逐条筛选根本不现实。我让脚本分三个阶段完成：先按时间戳把docx拆分成一条条独立消息，再识别学员提问并向下收集教练与学员的实质回复，最后根据关键词将问答归并至不同主题。下面是提炼出的核心逻辑，你可以根据自身的群聊导出文件稍作调整后运行。

群聊问答提取 · 核心逻辑（节选一）

# 1) 将导出的群聊docx拆分成单条消息

from docx import Document

import re

doc = Document("群聊导出.docx")

paras = [p.text for p in doc.paragraphs]

ts_pat = re.compile(r'^\d{4}年\d{2}月\d{2}日 \d{2}:\d{2}$')

msgs, i, n = [], 0, len(paras)

while i < n:

    if ts_pat.match(paras[i].strip()):        # 遇到时间戳行，意味着一条新消息开始

        sp = paras[i-1].strip()               # 上一段落是发言人

        tm = paras[i].strip()                 # 这一行是时间戳

        j = i+1; content = []

        while j < n and not ts_pat.match(paras[j].strip()):

            content.append(paras[j].strip()); j += 1

        msgs.append((sp, tm, "\n".join(content).strip())); i = j

    else:

        i += 1

# 2) 提问特征识别：学员发言、含疑问词、非刷屏/媒体占位

#    （真实版里还有去除媒体占位 [视频]/[图片] 和欢迎刷屏的辅助函数）

QKW = re.compile(r'(？|\?|怎么|如何|为什么|能否|可否|能不能|有没有|是不是|哪些|几个|多少|咋)')

def is_q(t):

    if len(t) < 6: return False

    if is_media_only(t) or is_spam(t): return False

    return bool(QKW.search(t))

群聊问答提取 · 核心逻辑（节选二）

# 3) 问答配对：学员提问后，向下收集教练/助教/学员的实质回复

COACH = ['卡尔','高十二','飞锅','李李','一只舟','花音','白兰度','善若水','灿灿','扬玉']

qa = []

for k, (sp, tm, t) in enumerate(msgs):

    if sp not in COACH and is_q(t):

        answers = []

        for sp2, tm2, t2 in msgs[k+1:]:

            if sp2 not in COACH and is_q(t2): break      # 碰到下一个提问就结束收集

            if sp2 in COACH or len(t2) >= 15:            # 教练的回复全收；学员的回复只保留实质内容

                answers.append((sp2, t2))

        qa.append((sp, t, answers))

# 4) 主题归并：根据关键词将问答归类到各个主题（谁先匹配归谁）

CATEGORIES = {"安装与下载":["下载","解压","登录","安装"],

              "模型与额度":["模型","积分","额度","会员"],

              "工作空间":["工作空间","文件","同步","换机"],

              "Skill与专家":["Skill","专家","一纸"],

              "飞书与MCP":["飞书","MCP","机器人","连接器"],

              "内容生产":["公众号","短视频","小红书","选题"]}

def classify(q, a_blob):

    for cat, kws in CATEGORIES.items():

        if any(k in (q+a_blob) for k in kws): return cat

    return "其他"

这套提取流程已经制作成了能反复调用的Skill（资料官SOP系列）：把群聊docx丢进去，它会自动完成切块、识别、归并，直接输出一份分好类的问答清单。需要时直接调用Skill，无须自己维护这段代码。

附录四、12期WorkBuddy铸造营结营知识盘点

这份盘点提供了两种格式，任选顺手的一种。PDF版共43页，便于存档与打印：点此查看PDF版。飞书版见链接：WorkBuddy铸造营结营知识盘点（手机端可点击目录）

正文中的几张截图是结营时导出的初版，后来又补充了重点条目和课件归档核对，才形成了这份PDF定稿。飞书版因按手机阅读重新分块，条数与PDF未逐条对齐，但不影响查找信息。