# Sora 2 深度实战：原理、用法与案例拆解

> 来源：[https://metafengai.feishu.cn/docx/Fm47dhmD5oclZExCXdCc8JQPnXf](https://metafengai.feishu.cn/docx/Fm47dhmD5oclZExCXdCc8JQPnXf)

嗨，大家好，我是XXX。欢迎来到 AI 赚钱社群。

最近应“AI 赚钱”官方邀请，我给社群朋友们做了一场《Sora 2 深度实战与案例拆解》的线上分享。这是我头一回把 Sora 的实战经验整理成一套完整的课件——说实话，这个点子酝酿好久了，一直拖着没动，趁着这次机会终于把 PPT “逼”出来了。

**没赶上直播的朋友别着急**，戳下面海报链接就能听完整回放。从账号注册到高级技巧，从提示词优化到案例拆解，我都做了详细演示。

![](img/970ea8ccbfc01a13768271c318ee4036.png)

https://t.zsxq.com/zEHsr

![](img/bb39f7e64f09232370cff2765e3dbfaa.png)

同时，为了方便大家随时翻阅收藏，我也把 PPT 里的核心内容整理成了图文版。无论你是想系统学习，还是临时查某个知识点，这篇都能帮上忙。

![](img/156a65b1d34b8f6fbb48552cebf74fc1.png)

[19700121_1727_69072f26aaec8191ad20ab5171d0591f.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Nx8SbidgCod5WwxhKORcwLgBnxf)

正文开头那段 15 秒的自我介绍短片，同样出自 Sora 2 之手，也是我今天要拆解的案例之一。

![](img/fa84b46b3a9568b7857615c367650680.png)

我是 AI 赚钱行动家，可灵 AI 超级创作者，必火 AI 联合创始人，曾在 AI 赚钱数字人行动营担任教练，手头攥着 30 多颗“AI 之心”。

![](img/97d561d15e69551ce0accf42310736f1.png)

今天咱们不讲虚的，只聊干货。今天的内容分成四个部分：先说 Sora 2 到底凭什么强；再手把手教你用；接着深入聊聊核心功能——Cameo 出镜秀；最后，分享几个能落地的优秀案例和应用场景。

# 第一部分：Sora 2 到底强在哪里？

![](img/c4ab47c5ea66f994046dc73e981efd22.png)

那我们就从问题开始：Sora 2 究竟哪里强？

![](img/d31ed2590d7fcc16c819dd7be320b9ea.png)

得先回溯到 Sora 1。2024 年 2 月 15 日，OpenAI 发布了 Sora 1，当时还没对外开放。可它一亮相就震惊了业界，原因何在？它能一次性生成长达 17 秒的视频，场景细节丰富，镜头运动复杂，还能呈现多个情感饱满的角色。

![](img/79103712243644227a9b0cf088b8dbeb.png)

[Prompt “Beautiful, snowy Tokyo city is bustling. The camera moves through the bustling city street, following several people enjoying the beautiful snowy weather and shopping at nearby stalls. Gorgeous s.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ESJqbjqlooKGZxxIw4fczdW1nhb)

最刷屏的非“东京雪景”莫属。看看那个提示词写得多细：“美丽的、下雪的东京城市熙熙攘攘……摄像机穿过繁忙的城市街道，跟随几个人……漂亮的樱花瓣和雪花一起在风中飞舞。”彼时 Runway、Pika 等模型只能做出几秒短片，Sora 1 却直接做到了。

![](img/2dadd82bec9de0156a0a4e613b80ef9c.png)

![](img/0c655468e1dcd6357f90a4ffb47f935a.png)

[央视新闻报道Sora.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EaDxbJuYKoVllJx5ZAscR9pPn4d)

这件事闹得沸沸扬扬，甚至 CCTV 1 晚间新闻都做了报道，标题是“OpenAI 发布首个视频生成模型”。

![](img/af76d84a5ab5bedbad21984a668e14c6.png)

到了 2024 年底 12 月 10 日，Sora 1 才正式面向用户开放。此时它不再只是文生视频，还能让图片“活”起来，也就是图生视频，也能扩展、混音、融合已有视频。

真正的“王炸”，却是 2025 年 10 月 1 日发布的 Sora 2。

![](img/d973fe091e58e816ee2603176beee75c.png)

![](img/8d864489033cab3bf15031f0ce50fdbd.png)

[X2Twitter.com_NBpEG9tERHbwmA0F_1080p.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZIGRbHx64oD1Jixxgd8ciI6pn2d)

如果说 Sora 1 最多只是个“技术演示”，那 Sora 2 才是真正意义上的“稳定版”。官方表态：“Sora 2 能够完成先前视频生成模型难以做到的事情”。

它的强项在哪里？“物理准确性”和“真实感”更胜一筹，“可控性”实现重大飞跃，并且还内置了“同步音频”。

![](img/87cf491786a2619624402169837d22fa.png)

来看这个总结。Sora 2 带来了四大核心进步：物理模拟更精确、现实主义更清晰、支持同步音频生成，可控性与风格范围显著提升。

其中，最大的差异化、最强的杀手锏，就是“同步音频能力”。它能生成与画面内容，甚至口型都匹配的对话、音效和环境音。

![](img/c7f7c03adbf8d9868c4622573f4dd8e9.png)

这还没完。如果你只把 Sora 2 当成一个视频制作工具，那就想得太简单了。

Sora 2 发布时，随附一个独立的 iOS 社交应用，你看这个界面，跟 TikTok 简直如出一辙。

这暴露了 OpenAI 的真实意图。Sora 2 具有双重身份：表面上是创作工具，本质上是 OpenAI 杀入社交领域的“特洛伊木马”，目的是收集海量用户数据。

它的战略意图有两点：

+ 充当“行为显微镜”，捕捉用户到底喜欢什么样的视觉内容，理解那种只可意会的“Vibe 模式”；

+ 布局“社交电商”，构建“内容发现(Sora) → 交易完成(ChatGPT)”的闭环生态。

![](img/4cb526a54b012f38577f625d590af38e.png)

总结一下，Sora 2 的核心能力分三块：

**第一，物理模拟与现实主义**。早期 AI 视频搞不定物理交互，但 Sora 2 能真实还原“篮球未投中，从篮板反弹”的轨迹，说明它真理解动量、惯性这些物理规律。

**第二，音画同步，这是杀手锏**。模型一次性生成包含同步对话、音效的视频，对创作者来说太棒了，省去了繁琐的后期配音和拟音。

**第三，Cameo 出镜秀**。用户能创建自己的数字“演员”，包含声音和肖像。这不是为了好玩，而是为了服务 Sora 2 的社交战略。

# 第二部分：Sora 2 实操上手指南

![](img/92e15f2cc87f3c095ceca7637111cde2.png)

弄清楚了它为何强大，我们立刻进入实操。

首先，怎么才能用上？看这个官网界面，它不是复杂的创作工具，而是跟 TikTok 一样的“For you”信息流。

![](img/bd33839b0698c18446fbe59fd31ff300.png)

> **Sora 官网**：https://sora.chatgpt.com （需要🪜）

![](img/209883fd32eb6924ec61906498223b9d.png)

Sora 2 目前免费使用，免费额度：Pro 用户每天 100 次，其他人每天 30 次。

不过它实行严格的邀请制，必须持有邀请码才能使用。

**邀请码怎么来？**

1. 官方优先发给 ChatGPT Plus 和 Pro 订阅用户。

2. 社群裂变：早期用户会收到额外 4 个分享用的邀请码。很多社群朋友，就是靠这种方式在评论区里互相“裂变”激活的。

![](img/019ff791714723537ae76166771a9403.png)

邀请码在哪里？

电脑网页端：点左下角的“Invite friends 邀请朋友”。

手机 APP 端：点头像进个人页面，再点左上角的“邀请”。

接下来看网页版怎么操作。界面非常简洁，核心步骤就这几步：

![](img/d4e9ce1d260928dcb2f84f265946b143.png)

第一步：输入提示词。在底部输入框打字。注意，这里可以@人物出镜秀，比如@sama，这就是后面要讲的 Cameo 功能。

第二步：打开控制开关。点“设置”图标，会弹出更多选项。

第三步：选择比例。Orientation，横版 16:9 还是竖版 9:16。

第四步：选择时长。Duration，目前是 10 秒或 15 秒。

第五步：上传图片。点“+”号，可以“图生视频”，但注意，目前不支持出现真人人脸的图片。

第六步：开始生成。点击带箭头的“发送”按钮。

## Sora 2 文生视频实操

![](img/94fbb982112bf9263197265f4266d990.png)

该怎么写提示词？Sora 2 的提示词可不是一句话的事。下面先看几个案例。

### 案例一：

标题：“中国女性时尚杂志拍摄现场”

语言：“中文普通话”

时长：“10 秒”

场景：

+ 时间：“0s-3s”

内容：|

摄影师在白色地平线的摄影棚中拍摄年轻美丽的时尚模特

台词：摄影师说“稍微调整一下动作”

摄像机运动：拍摄时尚模特时，摄影师身后的视角

音效：摄像机快门声，以及监视拍摄的团队成员的“可爱”

氛围：严肃且充满紧张感的时尚杂志拍摄现场

+ 时间：“3s-7s”

内容：|

每秒切换画面，时尚模特姿态的变化

台词：“怎么样？就这样？”

相机：时尚模特的胸部特写视角。静止

音效：每次画面切换时，相机快门声

字幕：用时尚字体动态显示的「Amazing!!」

+ 时间：“7s-10s”

内容：|

时尚杂志拍摄结束后，模特回家的场景

台词：“今天也拍得很好啊！”

摄像机：以广角镜头捕捉整个拍摄现场。静止

音效：工作人员在工作室的拍摄场景、设备收拾时的声音

氛围：与拍摄中紧张的氛围不同，是和谐的氛围

![](img/09b5467d8446846edc9892cf5eb5f1d0.png)

[20251005_1154_01k6rvh4vwekwtns3cq3zsxh99.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UK1IbgqCPofq9YxUoUtcqX9cnBq)

**玩法一：结构化脚本**。这是一种非常专业的写法。看这个案例，它把一个 10 秒的视频，按时间（0s-3s、3s-7s、7s-10s）拆成了三个镜头。每个镜头都详细定义了：内容、摄影师在做什么；台词、摄影师说“稍微改变一下动作”；摄像机运动、摄影师身后的视角；音效、相机快门声；还有氛围，严肃且充满紧张感。这是“导演式”提示词，指令越清晰，Sora 2 执行越精准。

### 案例二：

![](img/bda18bce43bbd97f03b8a4a8f8860d94.png)

> 一段用手机拍摄的视频，前景中捕捉到汽车窗框的边缘，背景中则是一个极端肥胖的秃顶男子，留着黑色胡须，身穿鲜艳的花卉连衣裙，正在公路上骑着一辆极其小巧的摩托车，身旁还有一只猫坐在他的腿上，猫的爪子也抓握着车把，他们骑在车上在公路的车流中穿梭，看上去惊险刺激，还不时的将摩托车车头翘起，动感十足。这是一张充满动感的街头视频，背景中有运动模糊效果，构图自然随意

![](img/2f784942bd48a8cab32ed2a8fbb87b64.png)

[19700121_1641_68dcaade9cac8191999de8a28397ea97.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UOKLb1PNIo4uosxvpOgcBksZnhc)

三款模型对比来看，Sora 的表现最出色，无论是画面、音效还是人物讲话都很出众。

![](img/83771d2c5699e9da5645ada94dc7c0ac.png)

[文生视频 手机拍摄.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WXmbb2X80oGiwqxtjRQcfaQLnce)

可灵有音效，但没有任何旁白。

![](img/dc5f8ffc7e32ac6515519229cbbf4c95.png)

[jimeng-2025-10-11-5750-一段用手机拍摄的视频，前景中捕捉到汽车窗框的边缘，背景中则是一个极端肥胖的秃顶男....mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/JDXCbgnCAo88VwxwnctcfusdnCg)

即梦则只有画面，没有声音。

**玩法二：散文式描述**。这种打法可以说是“大力出奇迹”。你不用写脚本，只需用细腻生动的语言，把画面的每个细节都描摹出来。看这个案例：“极端肥胖的秃顶男子……身穿鲜艳的花卉连衣裙……骑着一辆极其小巧的摩托车……”这是“小说家式”提示词，考验的是你的文字功底和想象力。

### 案例三：

![](img/f8d26360504cd59f3673dcb59dbaf2c8.png)

参考图片：

![](img/b6eb23c413b0496fbfeba04a17641a87.png)

[🛰️视频2025-11-02_142801_735.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AzMxbQ0uGoHAxfxlbxscBMI0nSg)

**玩法三：图生视频（分镜图）**。这是一个进阶技巧。你甚至可以不用写文字，直接给它一张“分镜图”。看这个案例，用户上传了一张包含 9 个格子的漫画分镜图，然后告诉 Sora 2：“帮我生成一支薯片广告，镜头按图中分镜所示”。Sora 2 就能读懂这张分镜图的“起承转合”，把它变成一支完整的视频广告。

![](img/180d0b5b91b925f4aacb8e6c3e6dec1f.png)

### 案例四：

使用特定人脸或角色。这是后面第三部分要讲的出镜秀客串玩法。

![](img/adfe08158156918ad43d51a2418b8110.png)

[Sora Video Jan 21 1970.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UCVzb3lkOoQnVGxsEl2cIPwfn8f)

@metafeng 采访 @sama，探讨 Sora 2 此次提升效果显著的原因，单独推出 APP 的考量，以及为何选择在中国国庆节发布。

![](img/71ddbbc262630772190fcfa75ea5a7dd.png)

[20251102_1750_01k91eb0wae7r9pg8gftfvmgaz.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ewm2bjHZuoAMbsxmnmscIXxsnib)

@metafeng 骑着 @metafeng.daisydonke 悠闲地走在大街上，边走边唱歌，歌词是“我有一直小毛驴，我从来也不骑”。

## Sora 2 图生视频：暂不支持真人人脸图片

> 注意：

+ 若还未创建角色，在没建立个人人物形象的前提下，想生成人物口播视频，可以把自己的照片转成素描照片（gemini 可以实现），但生成的人物可能与原照片不太像。

+ 若需保持人物一致性，建议下载 Sora 2 手机端 APP，拍摄自己的视频来创建角色，这样在不同场景下人物形象都不会发生变化。

**解决办法：可以上传这种线稿图**

> 提示词：生成人物坐在茶桌前，桌上有热茶，口播正能量的视频，鼓励大家自信面对生活。

![](img/0050c6a6899087b664b9fd6a81249351.png)

![](img/628ab8fdc4d78ba4f061eabd24e372fc.png)

![](img/8d86f1faae3b5aa4ae6fe2c6783b0db2.png)

[Sora Video Dec 26 2025.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MFeNbnEMZoXVQtxIdt4cq4YRnEh)

![](img/cf2dcaaac60174a81ab70b400fcd557f.png)

[sora-video-5bf51ca2-f265-4aa9-9ed0-a4ce4a323593.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UORNb7tzsoaacEx3n5lcvRG9nkf)

![](img/c73d20b11a16016b86f1a4b859ac9398.png)

![](img/c616ddcc172a249dbec5c98f89deb6a3.png)

视频渲染完成后，先存入"草稿箱（Drafts）"。此时你有三种选择：

**Post（发布）**：发到Sora 2社交动态，公开给他人观看。

**Download（下载）**：存到本地设备。

**Delete（删除）**：移除这条草稿。

![](img/787cde7ac3c946fa2721e9cee7b9f071.png)

重点聊聊 **Remix（再创作）**——很多用户容易忽略，但非常实用。它不只是"合拍"，更接近"视频续集"或"跟拍续写"。

具体步骤：先生成一段视频 → **必须 Post（发布）**，因为草稿状态不可Remix → 发布后在视频下方点 **Remix（跟拍）** → 描述下一个场景。

举例：第一段是"@metafeng在喝酒"，Remix时输入"后面 @metafeng.bladewheel 也加入了酒局"，Sora 2会在第一段基础上续出第二段。这就是Sora 2做"连续剧"的能力。

![](img/d6b49efb0813ca61a1c8768b79f25c54.png)

[19700121_1725_69054e17a2348191817132bf9b8eb544.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/TCkJbeiu0oICrZxQr1JcjzvRnhf)

@metafeng.pandamaxsk 与 @metafeng 对饮，举杯说 Cheers!

![](img/e394abdca1d3ca9cd8d2e786b76e0853.png)

[Sora Video Nov 2 2025.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ianrbji5MoBqjyxwOhHcogeJnPg)

**Remix（再创作）：**

后面 @metafeng.bladewheel 也加入了酒局

### 官方《Sora 2 提示词指南》

![](img/923012eb7f5a07321fe553652937a8e6.png)

> 官方《Sora 2 提示词指南》：https://cookbook.openai.com/examples/sora/sora2_prompting_guide

OpenAI官方发布了《Sora 2提示词指南》。把自己当成给摄影师做简报的导演，而摄影师完全不了解你的分镜。细节越多，Sora 2对画面的掌控力和角色一致性越强。同时，把提示词当作"创意愿望清单"，而非严苛合同——Sora 2有创作自由，同一段描述生成多次，结果可能不同，这很正常。

![](img/a82b1fdd0c432d1f9cd660d1aadb97ce.png)

下面是官方推荐的 **黄金提示词框架**，建议收藏：

> 【散文式场景描述。用平实语言描写角色、服装、布景、天气等细节。越详细，结果越贴近设想。】

> 镜头：

> 镜头：【景别和角度，例如：广角全景，平视】

> 氛围：【整体基调，例如：电影感的紧张，俏皮的悬疑，奢华的期待】

> 动作：

+   【动作 1：一个清晰、具体的节拍或手势】

+   【动作 2：片段中的另一个清晰节拍】

+   【动作 3：另一个动作或台词】

> 对白：

> 【如果镜头里有台词，在此处加入简短自然的对话，或作为动作列表的一部分。保持简短，以匹配片段长度。】

以"锦衣卫"为例，正是按这个框架撰写，专业且有电影感。

一名穿暗红飞鱼服的锦衣卫，立于古寺荒芜院落。黄昏时分，天色沉闷，寒风扫起地上枯叶。他斗笠压得很低，遮住大半面容，只露出紧抿嘴唇和一道浅浅刀痕。腰间绣春刀的刀柄裹着黑布条。

镜头： 中景，平视（Eye level） 氛围：肃杀、压抑、充满悬念

动作：

+   他缓缓抬起戴皮质护手的左手，接住一片飘落的枯叶。

+   他碾碎了叶子，碎屑从指缝飘落。

+   他的头微微偏向一侧，仿佛在倾听远处马蹄声，右手不自觉按在刀柄上。

对白：（自言自语，声音低沉沙哑）“……时候到了。”

![](img/a5b80d90fff44614823f5d97babf4192.png)

[20251102_1606_01k91sm507ev9apkwspvqqn5cx.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HmWOb3peRoODlTx7I1ic7FPBnnf)

Sora 2提示词不仅能控制"内容"，还能精准掌控"风格"、"镜头语言"和"灯光效果"。

![](img/8f1539f7866e413771a79ec623ceb2e5.png)

风格： 1970年代浪漫剧情片风格。35毫米胶片拍摄，自然眩光、柔焦和温暖光渗（halation）。轻微胶片门抖动（gate weave）和手持微抖动，营造复古亲密感。柯达风格温暖色调；灯泡轻微光渗；胶片颗粒和柔和暗角增加时代真实感。

黄昏时分，砖砌廉租公寓屋顶变成临时舞台。晾衣绳上的白床单随风摇曳，捕捉最后一缕阳光。头顶几串不成套的小彩灯微弱闪烁。一位身着飘逸红色丝绸连衣裙的年轻女子赤脚起舞，卷发在渐逝光线中闪烁。她的伴侣——袖子卷起，吊带松垮——跟着节奏鼓掌，笑容灿烂。楼下，城市在喇叭声、地铁震动和远处笑声中嗡鸣。

镜头：

摄影机：中全景（medium-wide shot），平视角度缓慢向前推进（Dolly-in）

镜头：40毫米球面镜头；浅景深，将情侣从天际线中分离

灯光：金色自然光作为主光（Key light），辅以钨丝灯反光（Bounce）；小彩灯提供边缘光（Edge light）

氛围：怀旧、温柔、电影感

动作：

+   她旋转；裙摆飞扬，捕捉阳光。

+   女子（笑着说）：“看到了吗？今晚连这座城市都在和我们一起跳舞。”

+   他走上前，抓住她的手，带她下腰旋入一片阴影。

+   男子（微笑着）：“那只是因为有你带领。”

+   床单飘过画面，短暂遮住天际线，随即分开。

背景音：

只有自然环境音：微风、布料飘动声、街道噪音、隐约音乐。无额外配料。

![](img/2ed88aaef7f460a0fe06bd68c57e7213.png)

[20251102_1558_01k91rxaa7egetrhd5733m93y0.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/SwmPbUWh9o6E9xxYaJmcBwSYnof)

这个案例中，模型被赋予了"1970年代浪漫剧情片风格"、"35毫米胶片拍摄"、"柯达风格暖色调"、"40毫米球面镜头"等专业参数。

![](img/dd62576e44ac61aa82739afb88a7854c.png)

风格：手绘2D/3D混合动画，柔和笔触质感、温暖钨丝灯光，以及可触摸的定格动画韵味。美学灵感来自2000年代中期绘本动画——舒适、略有瑕疵、充满机械魅力。微妙水彩渲染和绘画纹理；冷暖色调平衡；电影感动态模糊增强动画真实感。

一间杂乱的工作室，架子堆满齿轮、螺栓和泛黄蓝图。中央，一个矮胖小圆机器人坐在木凳上，凹陷身体贴着不匹配金属补丁和旧漆。它紧张地摆弄嗡嗡作响的灯泡，两只发亮大眼睛闪烁淡蓝色光芒。空气中弥漫着安静机械运转声，雨点敲打窗户，背景时钟滴答作响。

镜头：

摄影机：中近景，从悬挂工具间缓慢推进，带轻微视差（parallax）

镜头：35毫米虚拟镜头；浅景深，柔化背景杂乱

灯光：头顶实用灯具提供暖色主光；窗户透入冷色补光形成对比

氛围：温柔、奇异、略带悬念

动作：

+   机器人轻敲灯泡；火花噼啪迸出。

+   它猛地缩回，灯泡掉落，眼睛睁大。

+   灯泡慢动作翻滚下落；它在最后一刻及时接住。

+   一股蒸汽从它胸口喷出——既是松了口气，也带着自豪。

+   机器人轻声说：“差点丢了……但我抓住了！”

背景音：雨声、时钟滴答声、轻柔机械嗡鸣、微弱灯泡嘶嘶声。

[20251102_1600_01k91rxpzbe1vsahsvaxe74vsj.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/XroLbje29ovV8LxdgKkcMXz3nwf)

这个案例定义了"手绘2D/3D混合动画风格"、"2000年代中期绘本动画感"、"35毫米虚拟镜头"等。由此可见，Sora 2专业上限非常高。

# 第三部分：Cameo 出镜秀核心玩法拆解

![](img/c50a594a18487b0bfbe4edfde103bd7d.png)

接下来进入重头戏——Sora 2最具核心竞争力、最独特的功能：Cameo 出镜秀。

![](img/85bca1585f7913564712acb617beaabc.png)

什么是Cameo？看这段视频，@gavenlin和@metafeng两位真实的Sora数字人形象，在泰山之巅比试武艺。

@gavenlin 和 @metafeng 两个人正在泰山之巅切磋武艺，展现中国武术。

![](img/35452168e97e6d86a0af607439e4b731.png)

[Sora Video Jan 21 1970.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/HyrSbYSmXoZxqpxiFkGccVSGnCf)

**定位：** Cameo是Sora 2社交应用的核心，也是它区别于所有其他模型的最独特功能。

**本质定义：** 简单说，Cameo就是一个"经你授权、可重复使用的个人'Deepfake（深度伪造）'"。它不仅复制你的面容，而是融合你"肖像+声音"的数字人模型。

**核心玩法：** 即"替换角色"（Swap Characters）。你可以把自己，或你的朋友，"放入"Sora 2生成的任意视频场景中。

### 怎么制作你的个人 Cameo？

目前（2025年11月5日）创建个人 Cameo 还有一定门槛：

> 个人 Cameo 的形象采集只能在手机上直接用摄像头拍摄，电脑网页端无法直接上传视频。

> 创建完成后，可在电脑网页端进行调用。

![](img/47ae442afeb68454c1f280e4fe14594d.png)

> **硬性门槛：** 必须使用苹果手机或 iPad，安卓设备暂时无法下载。

> **Apple ID：** 需要美区 Apple ID，中国区 ID 搜索不到 Sora。

> **网络条件：🪜美区🪜。**

> **App：** 搜索"Sora by OpenAI"下载。

![](img/98bb9c2971d82c0ceed0fec5fb757d95.png)

![](img/5d831f19d8b0e216d5d8721e8bd4c7d3.png)

录制过程其实很简单，全程 3 分钟就能完成。进入个人主页，点击"编辑 Cameo 出镜秀"。

**念 3 个数字**，用于采集你的声音特征。

**向左或向右转头**、**向下低头或向上抬头**，用于采集你脸部的 3D 数据。

等待 1 分钟上传视频，即可完成。

![](img/e576cf2fa311c549557de645ce39a7fd.png)

虽然录制不难，但质量至关重要。Sora 2 只能生成它"见过"的你。以下是几条高质量 Cameo 制作的秘籍：

**第一：光照，这是最重要的。** 千万别在光线平平、均匀的室内光下录制。最好是在能产生清晰阴影的自然光下录制，比如窗边，这样模型才能更好地理解你的五官轮廓。

**第二：环境。** 确保背景干净，房间安静无回声。

**第三：动作。** 按照提示缓慢转头，确保下颚线和发际线都被录进去。

**第四：表情，这是关键。** **一定要使用夸张的面部表情！** 比如大笑、悲伤、愤怒、困惑。原理是什么？模型无法生成它没有"看"过的表情。如果你录制时面无表情，那 Sora 2 以后也生成不了你生气的样子。

**第五：声音。** 持续地、富有表现力地说话，而不只是干巴巴地念数字，这有助于模型捕获你的声音特征。

> 官方的介绍，使用 Cameos 生成内容：https://help.openai.com/zh-hans-cn/articles/12435986-generating-content-with-cameos

![](img/bb272b9c930cc07d312a2c68d677911e.png)

录制完 Cameo 后，隐私问题自然令人关注。Sora 2 提供了详细的权限选项，你可以设置为：**只有我**、我批准的人、互关（好友）、所有人。你也可以随时删除。删除后，该 Cameo 无法用于新视频，但已生成的视频不受影响。OpenAI 会在 30 天内删除相关上传内容。

除了官方平台，任何第三方 API 产品也可以使用它。

如果你已经在 iOS 手机端制作了自己的出镜秀，并开放给大家访问，就可以在此处 @人名（注意 @人名 与后面文字之间要有空格）来制作视频。

![](img/e1d3b781f6f4225f272f5f7db3585d9d.png)

> ✅电影拍摄现场，**@metafeng** 正在四处乱逛，表现很惊讶，竖版

![](img/5ba6bf79cbe83d9e69f19f268ff266b6.png)

[b8fe8c2f-bd08-47f1-a4fb-9fa392751e68.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Ez1LbLfrtoXPVsxZPkzcluJTnke)

> ❌电影拍摄现场，**@metafeng正在四处乱逛**，表现很惊讶，横版

> 里面的人物不是我（ @人名 和后面文字需没有空格）

![](img/a512195f8b308ee16afd095f7161a4d6.png)

[ec017138-2b1a-4d75-80e6-c703238741e3.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZSrrbqbiRoMjjwxP86kcq9P6nXc)

> ✅电影拍摄现场，@gavenlin 和 @metafeng 正在四处乱逛，表现很惊讶，横版

![](img/a1a43c47de3d1967f1dba3398acc540d.png)

[5115cc60-4fc7-4aae-94c0-eeeb8f76e579.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/EjQYbU0bToDEdAx7nzacDnz6nxc)

### 建立“角色”Cameo（人设形象）

![](img/361cca058fb35426eed69d4f14938605.png)

> 角色 Cameo 在电脑网页端和手机端都可以创建和使用。

Sora 2 不仅能复刻"真人"，还能复刻"角色"。"角色 Cameo"专门用于"物体"或"宠物"。

**重要限制：** 此功能不适用于真人。录制真人必须走"个人 Cameo"流程。比如，你可以把自己的宠物狗、或一个可爱的熊猫手办，制作成可复用的角色。

比如下面这个卡通熊猫形象，我使用可灵 AI 绘制，并将其创建为一个 Sora 角色。

![](img/fd5838e4bb4e236fdbc9c9e7dd48b89c.png)

可灵画卡通熊猫

![](img/d7204909f7d9d5c79e1888ace170e4f1.png)

[可灵 AI 视频 2025年11月01日.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Xy5ObAMcOoeSVOx4UJmcFIplnrb)

图片转为视频

![](img/6ff2ffc6cf2e7f1443ff80008e74b189.png)

# 打造专属"角色Cameo"的步骤

进入个人主页，轻点"查看角色"，接着选择"新建角色"。

随后决定用什么方式呈现：直接**录制视频**，或**上传已有视频**（比如你事先绘制好的卡通熊猫短片）。

接下来进行**片段截取**：平台会提示你挑选最精彩的3秒作为角色素材。

接着完善**角色档案**：

**填写角色特征：** 尽量详细，比如把它描述成"Turbo Bamboo是一只热衷探索的都市熊猫"……

**设定用户名：** 示例为 metafeng.turbobambo。

**设定显示名称：** 示例为 Turbo Bamboo。

![](img/e114184274584ca189dd2ec6f4593b91.png)

角色设定完成后，该如何启用？**在提示词中标记角色：** 打开Sora 2的**提示词编辑器**，直接@角色的用户名或显示名称即可。

**多角色混搭：** 同一个画面里，你可以同时召唤多个Cameo角色。

![](img/2ed01df72705c22aa5dddba3f5817d46.png)

[Sora Video Nov 4 2025.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CuGZbaB1ioaT4oxMrv7cLkRnnTd)

@metafeng.pandamaxsk 从一无所有，到现在腰缠万贯

![](img/db4f2f9ac5339adfa0f287ada9d53b08.png)

[19700121_1725_69054e17a2348191817132bf9b8eb544.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/W3t9b2yESozIROxZdGncRMnvnih)

@metafeng.pandamaxsk正在和@metafeng一起对酒当歌，干杯并说Cheers！

看这个示例：指令是**“@metafeng.pandamaxsk正在和@metafeng一起对酒当歌，干杯并说Cheers!”**

最终成片中，Sora 2把"角色Cameo"（熊猫）与"个人Cameo"（真人）完美融合，呈现出跨次元的互动效果。需要注意的是，角色Cameo的使用权限与你的个人Cameo是独立设置的，你可以自行决定谁有权调用它。

**Cameo功能如此强大**，OpenAI显然不是公益项目，这正是其商业化的核心所在。参考OpenAI高管Bill Peebles在10月31日发布的帖子，他披露了Sora 2的商业化蓝图：

![](img/fcabe9593d8f6f7b33cfba8ce179e205.png)

**阶段一：视频按次付费。**他提到每日30次免费生成对重度用户而言远远不够，因此推出付费购买选项，例如10条视频4美元，让专业创作者能够"用多少付多少"。

**阶段二：构建"Sora经济体系"。**

**最终愿景：**"我们设想一个世界，**版权方（例如IP持有者）可以选择**为深受喜爱的角色Cameo和人物收取额外费用。" 通俗地说：未来迪士尼、漫威有可能把"米老鼠"、"钢铁侠"制作成官方Cameo。

你想在作品里调用它们？没问题，需要付费！同时，这也为新一代Sora创作者开辟了盈利渠道。

# 第四部分：实战案例与场景应用

![](img/65b612971c24ba618cf9ab64a4e5b1ba.png)

接下来，我们来看看几个真正落地的优秀案例和应用场景。

## 案例1：导演的特效工具箱——“混合实验”

![](img/cb0bfbb3baa7c65d060392acd5d57826.png)

![](img/113d226e9e60261b9d34d2abe331eb55.png)

[CAMEO Sora 2 短片被誉为天才_双语字幕.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MsvEbfKfFoxXtDx3qjxcAg97ndc)

https://youtu.be/XS1S1N08IgU?si=hi-kF4cU9hhwuSsQ

短片《CAMEO》在业内广为传播，作者是Tim Simmons。这部作品并非完全由Sora 2一键生成。它采用的是"混合实验"（Hybrid Experiment）的制作流程：

创作者先自行拍摄"真人实景"镜头，比如某人站在酒店门口的画面。随后，利用Sora 2生成那些昂贵的VFX（视觉特效）、B-Roll（辅助镜头）或难以实拍的超现实场景，例如一辆破旧汽车驶入画面。最后，将这两类素材进行"混合剪辑"。

这是目前较为有趣且较为成熟的工作模式。Sora 2不会取代导演，反而成了导演的"超级工具箱"。

## 案例2：全自动UGC广告流水线——“终极实战”

![](img/15cef624b5a7e55698b26016083050f4.png)

这个案例展示了Sora 2在商业领域的"终极实战"形态。目标是：打造一台全自动的"UGC广告生成机"。

看看这个流程：

**步骤一（图片）：** 营销人员只需准备一张产品图片，例如这款labubu玩偶。

![](img/381a50c9d2c6ab507285a39f826fb39b.png)

**步骤二（文本）：** 将图片输入视觉模型，如Gemini 2.5 Pro。AI会自动分析产品，"构思"出最适合带货的网红人设，并围绕这个人物和产品，自动撰写N个不同风格的UGC广告脚本。

> SCRIPT 1: Excited Discovery

> 能量感：咖啡因般亢奋，充满活力，纯粹的新玩具喜悦

> 对镜头说的话（含时间戳）：

> [0:00-0:02] "好的，伙计们……"

> [0:02-0:09] "看看这个小家伙！我刚拿到Fuzzy Bunny Dude，简直是我的全部。细节，你知道的？比如他的眼镜、毛茸茸的兜帽、小背心上的补丁。真的着迷。"

> [0:09-0:12] "你们一定得近距离看看，太疯狂了。"

>

> 分镜逐拆解：

> 整体技术细节：

> 手机方向：竖屏

> 拍摄方式：自拍模式，Charlie右手拿着手机。

> 主导手：右手握手机，左手与产品互动。

> 场景细节：Charlie的居家工作室书桌区域。下午时分，左侧自然窗光。桌面散落着素描本、彩笔和一杯喝剩一半的咖啡。

> 音频环境：安静房间，窗外偶尔有街道环境音。

>

> 第0-1秒：

> 摄像机位置：手机胸部高度，略微上仰，晃动。

> 摄像机运动：抖动，向右移动，Charlie轻微移动。

> 画面内容：Fuzzy Bunny Dude占据画面80%，握在Charlie左手中。画面最底部可见Charlie的下巴和脖子。背景是散落着素描本和咖啡杯的书桌，虚化。

> 灯光：左侧自然窗光，略微过曝玩具背心的白色部分。

> 创作者动作：Charlie走入画面，举起玩具，目光兴奋地看向镜头外。

> 产品曝光：Fuzzy Bunny Dude是即时焦点，距离镜头过近。

> 音频提示："Okay, so like, you guys..."

>

> 第1-2秒：

> 摄像机位置：手机稍微后拉，现在齐平眼睛。

> 摄像机运动：短暂稳定，然后开始自然的手抖。

> 画面内容：Charlie的面孔（戴着圆框厚眼镜，柔和的焦糖色头发略显凌乱）出现在画面上半部分，灿烂笑容。Fuzzy Bunny Dude握在他左手中，居中。

> 创作者动作：Charlie转头看向手机摄像头，双眼因兴奋而睁大。

> 产品曝光：Fuzzy Bunny Dude从头部到胸部清晰可见。

> 音频提示："...Look at this little guy!"

>

> 第2-3秒：

> 摄像机位置：手机稳定但仍有自然抖动，齐平眼睛。

> 摄像机运动：轻微向下倾斜，Charlie移动重心。

> 画面内容：Charlie上半身和Fuzzy Bunny Dude，靠近胸口。背景是挂着装裱画作的艺术墙。

> 焦点：焦点略微从Charlie的脸转到玩具，再转回脸。

> 创作者动作：Charlie把Fuzzy Bunny Dude稍微靠近摄像头。

> 产品曝光：Fuzzy Bunny Dude占据画面约40%，能清楚看到面部和上半身。

> 音频提示："I just got my hands on the Fuzzy Bunny Dude, and he's..."

>

> 第3-4秒：

> 摄像机位置：手机略微向左转，仍齐平眼睛。

> 摄像机运动：Charlie右手（握手机的手）向左自然晃动。

> 画面内容：Fuzzy Bunny Dude在Charlie左手中，右手短暂出现在镜头附近，几乎触及镜头。

> 创作者动作：Charlie轻轻晃动玩具，仿佛在展示。右手做了一个小小的热情手势。

> 产品互动：他轻轻旋转Fuzzy Bunny Dude，展示其侧面轮廓。

> 音频提示："...literally everything. The details, you know? Like, his..."

>

> 第4-5秒：

> 摄像机位置：手机靠近，数字变焦悄然启动。

> 摄像机运动：手机靠近玩具时出现轻微抖动。

> 画面内容：Fuzzy Bunny Dude面部特写，特别是黑框眼镜和毛茸茸兜帽。Charlie的左手拇指短暂遮住镜头右上角。

> 创作者动作：Charlie的左手拇指轻轻划过眼镜边缘。

> 产品互动：特写强调玩具的面部特征。

> 实体细节：毛茸茸兜帽的质地和黑色眼镜框清晰可见。

> 音频提示："...glasses, the fuzzy hood, the little vest..."（被拇指短暂闷住）

>

> 第5-6秒：

> 摄像机位置：手机稍微后拉，仍变焦但程度减弱。

> 摄像机运动：重新对焦，轻微向下平移。

> 画面内容：Fuzzy Bunny Dude胸部区域，展示白色背心上的彩色补丁/徽章。Charlie手指抓住玩具腰部。

> 创作者动作：Charlie用左手食指指向背心上的一个小刺绣补丁。

> 产品亮点：白色背心上的彩色精致补丁被凸显。

> 音频提示："...patches. Obsessed, honestly."

>

> 第6-7秒：

> 摄像机位置：手机回到齐平眼睛，稍微宽广的取景。

> 摄像机运动：Charlie移动重心时自然晃动，右手仍握着手机。

> 画面内容：Charlie再次露出微笑的面孔（占画面60%），Fuzzy Bunny Dude握在左手中，置于胸部位置，略微偏中心。背景可见墙上的画作。

> 创作者动作：Charlie的目光从玩具转到摄像头，露出真诚的大笑容。

> 产品曝光：Fuzzy Bunny Dude依然是主角，清晰可见。

> 音频提示："Seriously, you have to see him up close,"

>

> 第7-8秒：

# 半小时出片：一张图，一批人工智能广告片

过去借助人工智能做影像，更像是在摆弄玩具；现在，它已经跑成了一条实打实的流水线。

下面这段分镜，专门用来让该模型批量产出广告片。镜头微微下倾，保持手持的自然晃动。主人公调整手机握法，把“毛绒兔玩偶”举到与镜头齐平的高度，左手从下方托住，轻微旋转，让玩偶换个角度面向镜头，正面清晰可见。他语气激动：“这太疯狂了。”

几秒钟后，手机靠近，轻微数字变焦，对焦在玩偶眼睛和眼镜之间。特写拍到它调皮的笑容和小小牙齿，主人公眼角偶尔闪入画面左上角。他凑近些，像在跟玩偶分享秘密，满足地“嗯了一声。”

接着手机猛然后撤，回到胸口高度，动作有点生硬。画面里是主人公的胸口和肩膀，兔娃被左手随意握住，几乎贴在胸口，厚框眼镜清晰可见。他对着镜头灿烂一笑，身体放松，说：“我是说，看看这个小家伙，”声音渐渐低下去。

定格一下，主人公脸占上面半边，兔娃在下半边，左手拿着，吊坠项链能看见。他低头看了一眼兔娃，又看回镜头，轻轻点头，说：“这小家伙挺有个性，对吧？”

最后，手机往下移，兔娃慢慢移出画面。主人公会心一笑，准备放下手机。画面切掉。最后一句音频：“对，肯定值得入手。”（话音在“入”字处停住）

这段脚本，就是交给该模型批量生成广告视频的素材。就像下面这些不同网红手持拉布布讲解的片段，都能快速出炉，供投放测试。

![](img/f5795cd74b49af991acd3073810a119e.png)
[Sora Video Nov 4 2025 (1).mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/BlCDbkZXEoLBv3xw8ZFcncPhndw)
![](img/522cc4308109bb3c1b51fe4a38332920.png)
[拉布布视频1.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Z0n9bXqvToFDh3xUb6fcGV9inkg)
![](img/b089df1b759de145297c052ef5d09e1f.png)
[拉布布视频2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CYWcbMRs8owjpdxz3LWcZsJinEc)

这个流程能让品牌在几分钟之内，从“一张产品图”直接变成“大量可投放的素人风格视频广告”。这标志着智能影像创作，已经正式从“玩具”跨入“工厂”时代。

---

## 实战拆解：该模型 + n8n 自动产出插入画素材

![](img/17a8e23c29970090141316306a4c5f64.png)

前几天晚上，脑子里忽然闪过一个想法：该模型这么好用，人工智能这么强，能不能让它帮我批量生成短视频的插入画片段？

这个念头一出来就停不下来了。周末正好没别的事，索性动手试一下。没想到，还真被我搞定了——跑通了一套n8n自动化流程。

![](img/f4058c2e364d7b71fa53e9667abbaec4.png)

下面是剪辑完成的成品短视频，以及中间由该模型生成的插入画素材片段。

![](img/b77fcbe2a0a8d1797f39df07c2d52088.png)
[🛰️视频2025-10-31_164253_334.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Zk2RbMa4poox0WxPICEca3sxnQe)
![](img/2757def8671655fbcab44a52e30cb822.png)
[video_1392a7f1-de69-45d6-83ba-c6f0e8b9737d.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WT99bfucsovcURxG5CfcWbBinwg)
![](img/82afe214febb78a4ff4c876faa4d4447.png)
[video_309bd101-c8d8-4957-9e40-e32dadc98ae6.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/TIFDbUNFLohyChxAIUQc2TQqnAh)
![](img/155ba64d6881113b4dae2eb37a9509fb.png)
[video_fef2e101-c8d8-4957-9e40-e32dadc98ae6.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/YAcabXeOCof1TZxGYuecwgvun4b)

### 为什么要搭这套流程

做短视频的朋友应该都知道，插入画素材非常关键。它能让内容更丰富，节奏更紧凑，观众也不容易腻。

但现实很头疼：去素材库找，翻半天不一定有合适的，还浪费时间；自己拍摄，成本高、效率低。用人工智能生成倒是个好主意，但如果一次要十个、二十个不同场景的素材，难道还得一个个写指令词？那又回到了低效的手动模式。

该模型固然厉害，你说什么它就能生成什么。但我不想一个个去“下指令”。于是我琢磨，能不能把整个流程自动化？

最理想的情况是：我只输入一个主题，人工智能自动帮我完成脚本写作、分镜拆解、指令词生成、调用该模型出片，最后自动归档。一键搞定，多爽啊。

### 具体操作思路

有了想法，先验证可行性。

![](img/9429fce282279f9342d5e2fe46d40628.png)

我的思路如下：

第一步，让Claude撰写脚本。输入主题，比如“人工智能如何重塑教育”，交给Claude Sonnet 4.5写短视频文案，它很擅长，基本一次就能出稿。

第二步，把文案丢给Gemini 2.5 Pro拆镜头。我设定最多5个镜头，每个镜头包含场景描写、时长和关键元素，为后续生成视频提供依据。

第三步，自动生成该模型指令词。这一步决定视频质量。Gemini会根据每个分镜，写出专业的该模型指令。

第四步，批量调用该模型生成视频。流程自动循环，把每个分镜提交给该模型，然后每30秒轮询一次状态，查看是否完成。全程不用盯着，该忙啥忙啥。

第五步，自动归档整理。视频生成后，自动上传到飞书云空间，同时把文案、指令词、视频地址全部存入飞书多维表格。素材库就这样自动建立了。

第六步，调用必火AI虚拟主播。素材有了，还缺主讲人。必火AI是我们团队的合成人像平台，制作速度很快。把第一步的文案复制进去，选一个已克隆的虚拟形象，点击生成，3分钟就能出片。

第七步，剪辑拼接。把必火AI生成的虚拟主播主讲视频，和该模型生成的多段插入画素材剪在一起。

从输入主题到拿到可直接发布的短视频，全程不超过30分钟，九成左右的步骤交给人工智能处理。这就是“智能影像创作的自动化生产”。你不需要是专业导演或剪辑师，甚至不需要精通技术，只要有创意，剩下的交给必火AI和这套自动化流程。

### 实测结果如何

周末两天，我基本把这个流程搭出来了。先理清思路，在脑中过一遍并画出图，再动手写节点，逐个调试。

![](img/8542a4053f0b7ab177cf2998bd79f971.png)

说实话，中间踩过几个坑：该模型的API不稳定，经常报错，错误处理需要更优雅；飞书文件上传也麻烦，得先上传云空间拿到文件Token，再把Token存进多维表格；多维表格的字段映射一开始总是JSON报错，改了好几次。

![](img/e5a3cbe46030e3fd2e9484dcdfa913a9.png)

不过好在，整个流程最终跑通了。

我拿几个主题测试：
- “人工智能如何改变教育”
- “人工智能如何影响传统电影拍摄”
- “多和正能量的人在一起”

![](img/a6b5c41536267ae833a64ee053230288.png)

该模型生成较慢，平均一条视频约5分钟，每个主题大约30分钟就能出齐全部素材。质量方面，大部分可用，效果还不错。

这是另外两个案例，整体效果已经相当不错。

![](img/a4172588f9da110d8627e8e8458f1e99.png)
[MTVideo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Gn4hbjvu3o4gtlxI8XSc8CmIn8f)
![](img/ba07c8308c5190adc2c0729c30dace19.png)
[MTVideo.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/LM9DbHhnHou1HJxaZsrcfInpnkc)

当然，现在的版本仍属MVP阶段，很多地方还有优化空间：指令词质量可再提升，分镜逻辑可更智能，错误处理机制也不够完善。但核心功能已经验证，这就够了，剩下的慢慢打磨。

当时直播时，评论区非常热闹，不少伙伴都在问：“元峰老师，这个自动化流程能分享吗？”甚至已经有好几位朋友在直播间表示愿意付费购买完整的自动化方案。

说实话，这让我很受鼓舞。因为这恰恰证明了一件事：当技术真正变成产品、变成解决方案时，它就有了商业价值，就成了生产力。否则，无论技术多牛，也只是“玩具”而已。

关于这个自动化流程，我先把核心思路和框架分享给大家。具体的流程配置文件、详细步骤拆解，我会专门写一篇保姆级教程，手把手教大家搭建。

为什么今天不直接放出？原因有二：

第一，它现在还是“初步版本”。主流程跑通了，但错误处理、异常重试、素材去重等细节还需优化。我不想给大家一个“能勉强用但体验不佳”的东西，那不符合我的作风。

第二，光有流程文件，很多朋友也会摸不着头脑。拿到一个n8n的JSON文件，里面几十个节点，不知从哪改起，也不知道哪些参数要换成自己的。必须配有详细文档、参数指南和常见问题解答，大家才能真正用起来。

如果你对这个自动化流程感兴趣，请在评论区扣“1”或者留言“想要”。人多的话，我就优先把教程赶出来，争取下周发布。

最后，我想再说今天分享的核心思想：

在人工智能当下，比拼的不是你会用多少工具，而是你能否把这些工具“连接”起来，变成一条自动化生产线。

看今天这个案例，从单个主题到一条成品短片，半小时内完成，绝大部分环节都由人工智能代劳。而且已经有人愿意为它付费，说明这不是“炫技”，而是真正有市场需求的解决方案。

所以，我希望大家不要只停留在“学软件”，而要用“工具思维”去思考产品。问问自己：我能用这些人工智能工具，解决谁的什么问题？我能为谁创造什么价值？

想通这两个问题，你就不再是一个人工智能爱好者，而是一个人工智能创业者。

---

## AI洞察16：该模型为各行业释放的红利

最后，是龙哥在该模型刚发布时的赚钱分享洞察。该模型的出现，将为各行各业带来巨大红利，建议大家重新阅读，文中也分享了不少该模型应用方向。

![](img/abbb4f419e66534352fcf064296699cf.png)
https://wx.zsxq.com/group/15552545485212/topic/4842428512451128

核心改变：

第一：短视频生态底层改变。现在各平台对人工智能制品有所限制，但当该模型让机器生成内容和真人内容越来越难区分时，平台大概率会解除限制。

第二：人工智能制品成为主流。未来，人工智能生成的视频，甚至直播，将逐渐成为主流。

第三：新的人工智能视频社交平台崛起。该模型本身就在做这件事。

**红利就在眼前，谁先行动谁吃肉**

俱乐部里已经有朋友抢占了这波红利。以“莫西”为例，他运营的AI账号仅用五天就增粉接近一千，流量跑出60万，还诞生了一个20万+的爆款作品。这传递出一个明确信号：红利窗口期已经打开，行动越早，收获越大。

![](img/2dfc8de1dca3d54adfe4e7674e837bd6.png)

Sora 2引发的远不止技术层面的变革，它正在从根本上重塑内容创作、社交互动以及商业逻辑。关于Sora 2的更多高阶玩法，期待与大家共同钻研。

![](img/be06ef021804ce6e3563e9ccadcf5036.png)

谢谢你的观看！若本文对你有所启发，欢迎在星球里为这篇文章点赞支持，感谢。
