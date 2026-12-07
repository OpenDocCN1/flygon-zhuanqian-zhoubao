# 一句话出图：用Claude Skills做📕美食手账







嗨，我是小肥肠，平时专门整理AI实操干货。这次要聊的玩法，是借助Claude Code，在十分钟内做出一套能批量产出📕美食手账图的工具。

知识卡片那期教程发出来后，后台收到不少留言：步骤太绕，看不太明白。

[ n8n工作流：一键把复杂知识变成📕科普卡片，直接存入本地磁盘！](https://pa23ntdf1gf.feishu.cn/wiki/PXt4w3yUGi8Seeko3DXc4JBLnXf)

客观讲，上手n8n多少要懂点技术。也有朋友点名想看📕上正火的美食手账图文，还补了一句：门槛越低越好。

![](img/69dd00bc2e8c5fae9ef0cd7d6abd9121.png)

接下来这篇，就带你在十分钟里把这套美食手账出图流程搭起来。你只需要丢一句话进去，比如"做一张蛋炒饭的手账卡片"，等上几分钟，成品图就躺在本地文件夹里了，剩下的配文环节随手写两句，📕或视频号的图文笔记就能发。

![](img/f71ba9c8819b386d978a5af3e7925894.png)

图1细节：

![](img/0546562d9ba94f19bc69a51e7245750c.png)

图2细节：

![](img/84ca853151d2e0e243415a52baaebd77.png)



---

### 飞书文档内容

【飞书文档内容】

 n8n工作流：一键把复杂知识变成📕科普卡片，直接存入本地磁盘！

我是小肥肠，长期分享智能体方向的实战教程。今天这套内容，讲的是怎么用n8n搭一条自动化内容流水线：丢进一个生涩的知识点，出来一套📕爆款风格的知识科普卡片，并且自动落盘到你的电脑里。

1. 前言

这段时间我在研究📕虚拟资料，撞见了一个很吃香的细分方向——知识科普卡片。无论是初中生物图解，还是亲子互动游戏卡，数据都相当能打。我随手存了几张典型笔记（见下图），共同特征很明显：单位面积里的信息量大、版式讲究，还带着手账那种手绘的亲近感。

fad2dbddb608bef7e4f0c1fca677cef8.png

2d966549d654697ae4bea557eb761775.png

顺着一位对标博主的主页翻下去，橱窗成绩挺夸张：粉丝才1600，销量已经700+。需求摆在那儿。可要是自己照着手描，画指示箭头、调版面、找配图，一分钟都省不下来。

5c5822fcd926d8e60f1f9668998c8ce0.jpg

东西是好东西，卡点在于产量。所以我用n8n拼了一条工作流：输入一个主题，AI自己抓重点、出Ins风或手绘风的卡片图，最后直接写进本地磁盘。效果先睹为快，一共三张，主题分别是天空为何呈蓝色、光合作用、细胞分裂。

天空为什么是蓝色：

zhishi_0.png

光合作用：

zhishi_0.png

细胞分裂：

zhishi_0.png

用法不绕：打开对应页面，点【Open Chat】，在输入框里写下知识点（例如"光合作用"），按发送，等工作流跑完即可。

image.png

卡片这时已经生成到本地磁盘。

image.png

2. 工作流搭建

先看整体结构图。

image.png

流程本身并不复杂，下面按节点逐个说明。

（1）进入n8n首页，点【Create Workflow】。

image.png

（2）在初始化界面点【+】，放入首个节点 On chat message，含义是由聊天消息来触发整条流程。

image.png

（3）继续点【+】添加 AI Agent 节点，它负责把用户给的主题翻译成文生图提示词，用来构造知识卡片。

Source for Prompt 选 Define below。

Prompt 里写提示词，我的编写思路如下（可以整段丢给豆包，让它扩写成完整版）：

1. 接住用户输入的主题

2. 由主题推导文生图提示词。

图片布局：

- 垂直模块化网格，用手绘直线、虚线或"纸胶带"划分区块。

- 关键步骤之间用手写感箭头或圆点串联，让视线有明确的行进路线。

图片风格：

-现代简约 Ins 风"精装修"手账，把矢量插画的利落和水彩的柔和揉在一起。

-兰迪色系（[颜色1] 用于标题，[颜色2] 用于强调，底色走奶油白）。

3. 输出文生图提示词

image.png

点【Execute step】跑一次，左侧就能看到生成的提示词。

image.png

（4）点【+】加入 HTTP Request 节点，用来调 nano banana Pro 的绘图接口出图。

Method 选 POST。

URL 填 https://kg-api.cloud/v1/images/generations

Authentication 选 Generic Credential Type。

Generic Auth Type 选 Bearer Auth。

在 Bearer Auth 处点【+Create new credential】，弹窗里填 Bearer Token；Token 需要先去 https://kg-api.cloud/ 注册登录，自行取 key 填入，凭证命名成 kg-img，方便后续工作流复用。

image.png

把【Send body】打开。

Body Content Type 选 JSON。

Specify Body 选 Using JSON。

JSON 内容：

{

    "prompt": {{ JSON.stringify($json.output) }},

    "model": "nano-banana-2-4k"

}

image.png

点【Execute step】，左侧会返回图片链接信息（图里的 url 就是链接）。

image.png

（5）点【+】添加 Edit Field 节点，作用是把上一步的图片链接单独取出来。

Mode 选 Manual Mapping。

用鼠标左键按住 url 属性，拖到属性面板里。

image.png

点【Execute step】，左侧便拿到了图片链接。

image.png

（6）点【+】再加一个 HTTP Request 节点，把链接转成文件。

Method 选 GET。

用鼠标左键按住 text 属性，拖进 URL 属性项。

点【Add option】选 Response，Response Format 选 File，Put Output in Field 填 data。

image.png

点【Execute step】，链接就变成本地文件了，点【View】能直接预览出图效果。

image.png

（7）最后一个节点 Read/Write Files from Disk，把图写进本地磁盘。

Operation 选 Write File to Disk。

File Path and Name 填 /files/zhishi_{{ $itemIndex }}.png

Input Binary Field 填 data。

image.png

点【Execute step】，写入成功。

image.png

到这儿，整条工作流就拆完了。手快的同学可以照着实操一遍。这份工作流已经放进小肥肠共学群，想要源文件的话，进群直接取用。

3.  结语

复盘一下：n8n 把 AI 的创意能力（文生图）和传统编程逻辑（HTTP 请求、本地读写）缝在了一起。省下的不只是每次手动做图的时间，更关键的是，灵感从此变成能批量归档、随时取用的本地资产。

如果这次分享帮到了你，顺手一键三连支持一下小肥肠，下期见~

WCcubIQp9o3gt0x4t2OcIbWynBh.png

---

【飞书文档内容】

 告别n8n：一句话生成📕美食手账

我是小肥肠，专做AI干货教程。本篇要交付的，是用Claude Code在十分钟内做出一台📕美食手账出图机。

1. 前言

知识卡片那期之后，评论区的共识是：太难了，看不懂。

 n8n工作流：一键把复杂知识变成📕科普卡片，直接存入本地磁盘！

说白了，n8n 对没有技术底子的人并不友好。也有人许愿：能不能安排一期📕爆火的美食手账图文，步骤尽量傻瓜化。

image.png

于是有了这篇——十分钟搭好这套美食手账出图流程。只要一句话，比如让它做蛋炒饭的手账卡，几分钟后成品就出现在本地目录，你补几句文案，📕或视频号的图文笔记即可发布。

image.png

图1细节：

xhs_card_20260212_162935.png

图2细节：

xhs_card_20260212_163203.png

2. 为何从n8n转到Claude Skills

n8n 能力不弱，但让非技术用户去理解 Webhook、JSON 结构、还要自己排错，基本是折磨。转向 Claude Skills 的理由，是三点几乎降维的优势：

zhishi_0.png

1. 交互进化

 n8n 要你像工程师一样把逻辑节点连起来；Claude Skills 只要你像老板一样把话说清楚。

2. 灵活多变

 想换套配色？n8n 里得回去翻参数，这边一句"颜色再鲜一点"就行，它听得懂人话，会当场调整。

3. 本地直连

n8n 一般跑在云端或 Docker，文件落地还得折腾；Claude Skills 就在本地终端里运行，图直接出现在你的文件夹，看到什么就是什么。

3. 搭建过程

3.1. 安装Claude Code（windows系统）

Agent Skills 系列里其实讲过安装流程，但仍有不少人卡住，这次讲得更细。

1. 先装node.js

Claude Code 是跑在终端里的工具，离不开 Node 环境。打开 Node.js 官网 https://nodejs.org/，选好安装包，一路下一步装完。

image.png

装好之后，按 win+r 唤出运行框，敲 cmd 进命令提示符，输入 node -v 回车，能正常打印版本号就说明装成了。

image.png

2. 再装python

去 Python 官网 https://www.python.org/downloads/windows/ 拉安装包。

注意： 安装界面上的 Add Python to PATH 一定要勾（这步最关键，漏了终端就找不到 Python）。

image.png

装完同样按 win+r，输入 cmd 打开命令提示符，敲 python --version 回车，正常显示版本号即成功。

image.png

3. 装Claude Code

按 win+r 打开运行框，输入 cmd 进命令提示符，执行 npm install -g @anthropic-ai/claude-code 回车等待安装。

image.png

装完输入 claude 验证一下。

image.png

4. 配置doubao-seed-code

Claude Code 装好只是空壳，还得给它接一个大模型来驱动。打开电脑上的 Powershell，输入 notepad $HOME\.claude\settings.json。

image.png

回车后会弹出 setting.js 文件，驱动 claude code 的模型就在这里配，我用的是豆包编程模型。

image.png

ANTHROPIC_AUTH_TOKEN 填火山引擎的 API 访问秘钥，地址 https://console.volcengine.com/iam/keymanage

image.png

ps：得先订阅对应套餐才能调用。

3.2. 搭建项目

直接开工。这次 Agent Skill 的目录结构如下：

xiaohongshu-card-maker/

├── SKILL.md          # 必填：使用说明 + 元数据

├── scripts/          # 必填：可执行代码

├── references/       # 可选：文档资料

└── assets/           # 可选：模板、资源文件

└── output/            # 必填：输出手账图片的目录

照这个结构，在 .claude 目录里建项目文件夹。我的做法是在 F:\skill-project\.claude\skills\ 下新建 xiaohongshu-card-maker。

image.png

1. 写 skill.md。

从下图能看出，这个 skill 叫 xiaohongshu-card-master，人设是📕爆款手账专家，核心职责是围绕小八来做美食手账。

我写提示词的思路，你可以整段喂给豆包做扩写：

1. 接住用户报出的菜名

2. 调 generate.py 执行出图

图片布局：

- 垂直模块化网格，用手绘直线、虚线或"纸胶带"切分区域。

- 关键步骤之间靠手写感箭头或圆点衔接，形成顺畅的阅读路径。

图片风格：

-现代简约 Ins 风"精装修"手账，矢量插画的精准感加水彩的温度。

-IP 形象统一固定为小八。

3. 图片落到 output 文件夹

image.png

2. 写 generate.py。

到 .claude/skills/xiaohongshu-card-maker/scripts 目录下创建 generate.py。

我的代码思路，同样可以丢给豆包扩写：

1. 收参数：从命令行接收 Claude 递来的绘画提示词（--prompt）。

2. 打接口：把提示词发给云端绘图 API（代码里配的是 kg-api.cloud），指定 nano-banana-2-4k 模型出图。

3. 自动存：拿到图片链接后自动下载，按时间戳命名，存进本地 output 文件夹。

image.png

3.3 测试

退回 .claude 的上一级目录，在地址栏敲 cmd 打开命令提示符，输入 claude 进入 claude code，再问一句有哪些可用 skill，就能看到做📕手账卡片的 skill 已经挂上了。

image.png

接着输入：帮我生成制作糖醋里脊的📕手账卡片

image.png

等上几分钟，卡片就做好了。

image.png

打开 output 文件夹，糖醋里脊的手账图文已经躺在里面。

image.png

细节展示：

xhs_card_20260213_105148.png

xhs_card_20260213_105325.png

整个 skill 的搭建流程到此拆解完毕，动手能力强的同学不妨亲自跑一遍。

4. 结语

到这里，只靠两个文件（SKILL.md 与 generate.py），我们就完成了从 n8n 那一堆连线到 Claude Agent 智能体的跃迁。

觉得这次分享有用的话，欢迎一键三连支持小肥肠，我们下期再会~

Stm9b2jUfobafgx9gdBcFEG5nLf.png