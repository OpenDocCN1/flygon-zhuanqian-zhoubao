# ﻿# Qwen3-Coder 亲手做儿童番茄钟

各位好，我是XXX。前几天在朋友推荐下，参加了上海国资院的一场闭门交流会。会上让我更透彻地认识到，数据是 AI 领域最关键的护城河。另外，我最近跟 @亦辰 一起钻研 Qwen，弄了个有趣的小 Demo。下面分享两段心得，大约七千字。觉得有用，记得点个赞，我会继续产出更多实用内容～

---

## 一、Qwen3-Coder 模型与环境搭建

### Qwen3-Coder 是什么
通义千问在 7 月 22 日面向开发者发布了这个开源编程模型——Qwen3-Coder。它在代码生成、工具调用、智能体执行任务方面表现不错。原生上下文窗口 256K，最大能扩展到 100 万 token，处理超长代码库或复杂项目时更有优势。

### 安装通义灵码 AI IDE
官网：https://lingma.aliyun.com/download

Qwen3-Coder 已在通义灵码 AI IDE 中适配。现在下载需要先提交体验申请，提交后页面会自动跳到下载链接，选择对应系统版本下载安装就行。装完后登录方式和插件一样，打开任一文件夹就能开始动手。

## 二、案例实操：儿童番茄学习助手

### 原始需求
我想给 8 岁的娃做一个简单的作业闹钟。写作业老是拖延，想要番茄钟那种工具，可现有的都太复杂。希望自带简单的奖励机制。功能点：可以设定学习时长（比如 25 分钟）、显示倒计时、时间到提醒、做完任务拿“小星星”、星星能兑换奖励。界面得卡通可爱，小朋友喜欢。在电脑上跑，界面大点，操作简单，孩子能自己用，不联网。我不懂代码，希望有详细教程。

### 用结构化提示词优化需求
如果直接跟 AI 说口语化的需求，描述往往不够清晰，模型可能凭感觉发挥，输出结果常常不符合预期。结构化提示词则不同：它有结构、有层次，把任务拆解得更清晰，让大模型更容易理解任务、减少歧义。简单说：让模型知道你到底想要什么。

在 Lingma 的“智能问答”模式下，把刚才的口头需求贴进去，再补充一句：“帮我用结构化提示词优化一下这段需求”，AI 就会输出规范版本。

优化后的需求梳理如下：

**奖励兑换模块**
可以自定义奖励名字和所需星星数，支持新增、编辑、删除奖励条目。每个奖励后面配置“兑换”按钮，点击后先核对星星余额，余额够就扣款并弹出成功提示，不够就提醒。

**计时结束提醒**
倒计时归零时，屏幕中间显示完成提示，配合烟花特效和可选音效；同时自动弹出“领取星星”按钮，点一下就能收集奖励。

**防误触机制**
学习进行中：隐藏“重置”按钮，禁用“领取星星”，误触领取会提示“学习时间还未结束哦！”
学习准备中：显示“重置”按钮，“领取星星”不可点击。
学习完成后：恢复“重置”按钮，开启“领取星星”功能。

**界面体验**
卡通可爱风格，按钮放大，状态反馈清晰，避免误操作打断学习。

**技术要求**
本地浏览器运行，不联网，兼容主流浏览器，轻量级，响应快。

优化后的需求更加清晰、精确，AI 生成代码也更快，不会瞎猜。

接下来依据优化后的结构化需求生成代码，点击“接受”就行。生成结果基本覆盖了所有需求。

但在实际使用中发现，页面刷新或重新打开后，星星数量和已创建的奖励都会丢失，没有缓存。

于是我再次用结构化方式描述了数据持久化需求：

**当前问题**：刷新或重新打开页面后数据清空，涉及星星总数和奖励列表。
**解决方案**：调用浏览器 localStorage API，以 JSON 格式写入本地。
**存储内容**：星星总数（starsCount）；奖励列表（每项包含 ID、名称、所需星星数、创建时间戳，可选）。
**保存时机**：星星变动或奖励增删改时立即保存。
**读取时机**：页面加载时自动读取并恢复。
**默认设置**：初始星星为 0；默认奖励预设“休息 5 分钟 | 1 星”、“看一集动画片 | 5 星”、“买一个小玩具 | 10 星”。
**异常处理**：localStorage 不可用时退回到内存模式；读取失败用默认值；格式异常时修复或重置。

### 最终代码
下面是完整的单页 HTML 代码。把它复制下来，保存成 .html 文件，双击就能在本地浏览器里打开，不需要联网：

```html
<!DOCTYPE html>

<html lang="zh">

<head>

    <meta charset="UTF-8">

    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>学习小助手</title>

    <style>

        body {

            font-family: 'Arial Rounded MT Bold', 'Arial', sans-serif;

            background: linear-gradient(135deg, #FFE4E1, #E0FFFF);

            margin: 0;

            padding: 20px;

            display: flex;

            flex-direction: column;

            align-items: center;

            min-height: 100vh;

            overflow-x: hidden;

        }

        .container {

            background-color: white;

            border-radius: 20px;

            box-shadow: 0 10px 30px rgba(0,0,0,0.1);

            padding: 30px;

            width: 90%;

            max-width: 600px;

            text-align: center;

            margin-top: 20px;

            position: relative;

            z-index: 10;

        }

        h1 {

            color: #FF6B6B;

            font-size: 2.5em;

            margin-bottom: 10px;

        }

        .subtitle {

            color: #4ECDC4;

            font-size: 1.2em;

            margin-bottom: 30px;

        }

        .timer-display {

            font-size: 5em;

            font-weight: bold;

            color: #1A535C;

            margin: 30px 0;

            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);

        }

        .controls {

            display: flex;

            justify-content: center;

            gap: 15px;

            margin: 20px 0;

            flex-wrap: wrap;

        }

        button {

            background-color: #4ECDC4;

            color: white;

            border: none;

            border-radius: 50px;

            padding: 15px 25px;

            font-size: 1.2em;

            cursor: pointer;

            transition: all 0.3s;

            box-shadow: 0 4px 8px rgba(0,0,0,0.1);

        }

        button:hover {

            transform: translateY(-3px);

            box-shadow: 0 6px 12px rgba(0,0,0,0.15);

        }

        button:active {

            transform: translateY(1px);

        }

        button:disabled {

            background-color: #cccccc;

            cursor: not-allowed;

            transform: none;

            box-shadow: none;

        }

        #startBtn {

            background-color: #FF6B6B;

        }

        #resetBtn {

            background-color: #1A535C;

        }

        .stars-container {

            margin: 30px 0;

            padding: 20px;

            background-color: #FFF8E1;

            border-radius: 15px;

        }

        .stars-title {

            color: #FFD700;

            font-size: 1.5em;

            margin-bottom: 15px;

        }

        .stars-count {

            font-size: 3em;

            color: #FFD700;

            margin: 10px 0;

        }

        .rewards-container {

            margin-top: 30px;

            padding: 20px;

            background-color: #E8F5E9;

            border-radius: 15px;

        }

        .rewards-title {

            color: #4CAF50;

            font-size: 1.5em;

            margin-bottom: 15px;

            display: flex;

            justify-content: space-between;

            align-items: center;

        }

        .rewards-list {

            text-align: left;

            margin-top: 15px;

            color: #333;

        }

        .reward-item {

            padding: 12px;

            margin: 10px 0;

            border-radius: 8px;

            background-color: white;

            display: flex;

            justify-content: space-between;

            align-items: center;

            box-shadow: 0 2px 4px rgba(0,0,0,0.1);

        }

        .reward-info {

            flex-grow: 1;

        }

        .reward-name {

            font-weight: bold;

        }

        .reward-cost {

            color: #FF9800;

            font-weight: bold;

        }

        .reward-actions {

            display: flex;

            gap: 8px;

        }

        .reward-actions button {

            padding: 8px 12px;

            font-size: 0.9em;

        }

        .add-reward-form {

            margin-top: 15px;

            padding: 15px;

            background-color: #F1F8E9;

            border-radius: 10px;

        }
```

---

感兴趣的朋友欢迎点赞关注。下一篇我会继续分享更多 AI 实战干货，笔芯～

# 让学习像闯关一样有趣！这个专注小助手太会了

总是坐不住，学习三分钟就想刷手机？这款“学习专注小助手”能帮你把枯燥的复习变成一场闯关游戏，让自律不再靠硬撑意志力。

**先定时间，再专注投入**  
不管你是想快速冲刺5分钟，还是深度沉浸60分钟，学习时长完全由你做主。系统默认给你设定25分钟，正好契合番茄钟节奏，倒计时清晰可见，一键开始、随时暂停、一键重置，时间掌控感拿捏得死死的。

**学习完成，星星到手**  
每当你完成一次学习任务，屏幕就会跳出庆祝提示，奖励你一颗小星星。星星数量实时显示，攒得越多，成就感越强。

**兑换奖励，动力翻倍**  
攒够了星星？快去“奖励商店”兑换吧！默认选项里就有“玩10分钟游戏”、“看一集动画片”、“买一个小玩具”、“去公园玩”等诱人奖励。如果这些还不够对你的胃口，你还能自己添加奖励名称和所需星星数，打造专属激励清单，让学习有奔头。

**完成庆祝，数据不丢**  
任务结束后，还会弹出动画庆祝窗口，让每一次学习都像通关一样开心。你的星星数量和奖励列表会自动保存，下次打开依然在用，进度不会丢失。

适合需要培养专注力的学生、远程办公族，也非常适合家长陪孩子一起使用。把学习变成积攒星星的小游戏，专注力不再枯燥。

想试试？设定好时间，点击“开始学习”，让专注力为你打卡吧！

专注计时，完成即领星星

想把学习时间变成可见的成长吗？这款专注计时器不仅能帮你倒计时，还会在每次专注完成后送上烟花与星星，让自律变得有回报、有仪式感。

设定目标，专注开始
打开页面，先从选项里选好你想专注的分钟数。请注意，只有在计时未运行时才能修改时长。设定完成后，系统会自动换算成总秒数，并以“00:00”的形式实时显示在屏幕上。

准备好后点击“开始学习”，计时立即启动，按钮文字会变成“学习中...”，重置按钮暂时消失。每一秒都在倒数，直到时间归零。此时计时器自动停止，完成窗口弹出，按钮恢复为“开始学习”。

如果中途需要歇一会儿，点击暂停，按钮会切换为“继续学习”，随时可以恢复倒计时。想重新来过？点击重置，所有状态回到初始，重置按钮重新显示，倒计时也会回到你最初选择的分钟数。

烟花庆典，星星入账
学习结束的那一刻，屏幕上会绽放100朵随机颜色、随机位置的烟花。它们带有重力下落效果，边飞边变小、边飞边淡出，像一场专属于你的庆祝焰火。

完成后，系统会自动为你增加一颗星星。星星数量会伴随一个可爱的缩放动画显示在页面上，同时数据被保存。如果你还没完成学习就想领星星，页面会弹出温馨提示：“学习时间还未结束哦！”

自建奖励清单，兑换专属礼遇
除了系统赠送的星星，你还可以亲手打造奖励列表。点击“添加奖励”，填写奖励名称和所需星星数量（必须大于0），保存后它就会出现在清单里。

每个奖励项都会标明名称和需要消耗的星星，旁边配有“编辑”“兑换”“删除”三个按钮。你可以随时修改奖励内容，或在攒够星星后将其兑换。所有奖励数据都会自动保存，换个页面或刷新后依然在。

贴心通知，不打扰节奏
任务完成、操作反馈等信息会以一个3秒后自动消失的通知条形式出现，提醒你又获得了一颗小星星⭐，不会打断你的专注节奏。

从设定倒计时，到烟花绽放，再到星星入账，每一个环节都在鼓励你坚持下去。试试这款学习计时器，让每一次专注都有结果，让每一次自律都值得庆祝。

});

            });

            document.querySelectorAll('.redeem-btn').forEach(btn => {

                btn.addEventListener('click', (e) => {

                    const id = parseInt(e.target.getAttribute('data-id'));

                    const cost = parseInt(e.target.getAttribute('data-cost'));

                    redeemReward(id, cost);

                });

            });

            document.querySelectorAll('.delete-btn').forEach(btn => {

                btn.addEventListener('click', (e) => {

                    const id = parseInt(e.target.getAttribute('data-id'));

                    deleteReward(id);

                });

            });

        }

        // 编辑奖励

        function editReward(id) {

            const reward = rewards.find(r => r.id === id);

            if (reward) {

                const newName = prompt("请输入新的奖励名称:", reward.name);

                const newCost = prompt("请输入新的星星数:", reward.cost);

                if (newName !== null && newName.trim() !== "") {

                    reward.name = newName.trim();

                }

                if (newCost !== null && !isNaN(parseInt(newCost)) && parseInt(newCost) > 0) {

                    reward.cost = parseInt(newCost);

                }

                renderRewardsList();

                // 保存数据

                saveData();

            }

        }

        // 兑换奖励

        function redeemReward(id, cost) {

            if (stars >= cost) {

                stars -= cost;

                starsCountDisplay.textContent = stars;

                showNotification(`成功兑换奖励！剩余星星：${stars}⭐`);

                // 保存数据

                saveData();

            } else {

                showNotification(`星星不够哦！还需要${cost - stars}⭐`);

            }

        }

        // 删除奖励

        function deleteReward(id) {

            if (confirm("确定要删除这个奖励吗？")) {

                rewards = rewards.filter(r => r.id !== id);

                renderRewardsList();

                // 保存数据

                saveData();

            }

        }

    </script>

</body>

</html>

# Live Server 与 EdgeOne Pages MCP：网页开发快速预览与一键上线

想在修改 HTML 后立刻在浏览器里看到效果，不用手动刷新？Live Server 正好解决这个问题。

打开编辑器，左侧边栏找到第六个扩展，搜索安装“Live Server”。安装好之后，对着 HTML 文件点击右键，选择“Open with Live Server”，浏览器就会自动打开页面。以后每次保存代码，页面都会实时更新，调试起来非常方便。

image.png

如果你想把本地页面快速发布到网络，可以试试 Edge One Pages MCP。

点击右上角头像，进入“个人设置”，添加 MCP；在 MCP 广场输入“edgeone-pages”并回车搜索，找到后直接添加。添加完成后，到“我的服务”页面就能看到已安装的 MCP。回到对话框，记得切换到“智能体模式”，否则无法调用 MCP。最后使用 edgeone-pages-mcp-server 把页面部署上线，部署完成后会生成一个预览链接，例如 https://mcp.edgeone.site/share/mDvirESnH76W-Ey4MHq3d

image.png

---

# 二、国资 AI 线下观察：数据究竟如何估价？

数据常被视为 AI 时代的核心护城河，但背后的估值逻辑远比想象复杂。以下是某场国资闭门分享会上的核心内容整理。

## 一）风控模型死磕极少数坏账

事情得从某城商行的风控部门说起。他们引以为傲的智能模型最近表现诡异：对那些只占总数据不足千分之三的坏账客户异常敏感，几乎像嗜血一样，而对海量正常客户却毫不在意。

这并非系统简单抽风，更像一把手术刀，剖开了数据价值评估的老难题。

从前大家买卖数据，习惯按条计费，或者按月、按年打包。但在数据可以随意混搭组合的新时代，这套老定价法已经彻底失效。

同一份企业工商注册信息，放到银行评估贷款风险时，可能值个百八十万；但要是挪到医学院研究流行病传播，可能一文不值。

神奇的是，如果再加上用户手机通话记录、有没有打过官司等信息，它的身价又能像乘坐火箭一样蹭蹭往上涨。

数据的价值不再是一成不变的死数字，它像流水一样流动，像阵风一样变幻，交织成一个让老规矩彻底失效的超级迷宫。

## 二）少量样本也能创造大价值

2018 年，一家金融安全实验室里，一群不服输的研究员启动了一个大胆计划，叫“数据价值反推计划”。

他们想出一个办法，让 AI 模型来当裁判，给数据定价。

规定了两条铁律：第一，真实的价值必须堵死所有钻空子套利的可能；第二，既要让机构愿意拿出优质数据，又不能让少数人把价值抢跑，公平和效率要兼顾。

实验找了五家做征信的机构参与。结果一出炉，实验室里一片寂静：C 机构只提供了 50 个客户样本，可它在模型风险判断中的权重，竟然高达 37%！

而 A 机构辛苦上交了 20000 条客户记录，价值所占比例却不足 5%。

更扎心的是，D 机构的样本数也只有 50 个，可价值回报却比 C 机构低了三倍多！

原因何在？关键在于 C 机构的样本池坏账率高达 68%，而银行通常的坏账率仅在 2% 到 3% 之间。

这也解释了为什么部分网贷平台宁愿花钱买黑市数据，也不只依赖官方征信报告——数据价值不看体量大小，而看它能否像利刃一样直插核心痛点。

这种稀缺的、穿透性的价值，才是真金白银。

受此启发，团队沿着数据从产生到消亡的整条链路，打造了一套三层价值追踪系统。

第一层：数据 DNA 解码器。该系统能实时监听数据库的操作日志（SQL），自动绘制数据来源、经手环节、形态变化以及最终去向的完整家谱。

某大型能源集团采用后，数据治理成本直接下降了 70%，节省了大量资金和精力。

第二层：贡献度穿透算法。当风控系统亮红灯，判定某客户风险极高时，该算法可以沿线索反向追溯，找出到底是哪个源头数据点起了关键作用，并计算其贡献度。

电网公司用它来预测故障，结果能精准定位到气象局提供的一份看似平常的空气湿度数据；在特定条件下，这份数据对预测的价值权重非常高。

第三层：资产图谱防火墙。它构建了一个动态更新的数据价值知识图谱，不仅能给数据合理定价，还能意外抑制大模型幻觉。

## 三）场景、生态与试错资本

苏州国际博览园听到的 AI 在工厂中的分层作用：

决策层： 工业大模型，负责跨工序、跨车间的全局调度和优化。

执行层： 垂直领域的小模型，专精于某个具体任务，比如检测微小的产品缺陷，或者控制设备进行精密操作，响应速度快到以微秒计。

代理层： 智能体集群，像一群勤快的 AGV 小车，负责调用各种工具，协调人机协作。

国有企业搞数字化转型有两招：

第一招是场景垄断权，像国家电网，它的电表连着全国 11 亿个家庭和工厂，这电力数据的金矿，别人想挖也挖不着。再看看高铁，钢轨上安装的传感器日夜不停地采集数据，这厚厚的数据壁垒，不是谁都能轻易跨越的。

第二招是生态控制力，从底层提供算力的天翼云，到上面跑的各种工业软件（比如鲲鹏系列），他们努力构建一个从根子上就自主可控的全家桶，把命脉攥在自己手里。

未来预判：

2025-2026： 必须啃下硬骨头，把深奥的工业原理知识，和大模型强大的学习能力，真正融合起来。

2027： 要实现设备之间能自主沟通、协同决策，像一支训练有素的军队。

窗口关闭： 时间一到，那些老旧的工业软件架构，将被彻底扫进历史。

结尾：

仰望星空脚踏实地，一起赚钱！！！