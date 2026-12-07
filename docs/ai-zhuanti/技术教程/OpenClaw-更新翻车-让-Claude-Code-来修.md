# OpenClaw 更新翻车？让 Claude Code 来修





我是林浩，文科出身，写代码这件事上完全是个新手。

这两天有粉丝更新 OpenClaw 时栽了跟头，而它自己又没法把自己救回来。我就琢磨：既然 OpenClaw 修不了自身，那换成 Claude Code 来收拾，行不行？

真去试了一遍，居然成了。

要是大家觉得用得着，我可以再补一版配着截图、一步步走的加长版；顺便也想听听意见，要不要把 HappyCoder 一并塞进去。

一、先把 Claude Code 装到云服务器上

在服务器的终端里直接安装即可。

提醒一句：它如今走的是原生安装这条路，npm 那套已经不用。装好之后确认一下，它跟 openclaw 一样，都待在 root 目录下面。

有个必须记住的细节——Claude Code 运行时要 TTY 环境。你要是图省事，写成脚本去调，进程就会僵在那里。我本人就是这么掉坑里的。

二、脚本卡死的破解办法

常规写法长这样：

/root/.local/bin/claude -p "xxx"

放在终端里跑没问题，可一旦挪进 OpenClaw 的 Bash 工具里执行，它就开始干等，迟迟不返回。

出路是两步：先装上 expect，再借 unbuffer 伪造一个 TTY 出来：

unbuffer /root/.local/bin/claude -p "你的问题"

整条链路能不能跑通，关键就压在这一句上。

三、让 OpenClaw 在 Telegram 里也能唤起 CC

老实讲，代码我看不明白；而 OpenClaw 的配置只要动错一处，轻则整个崩掉，重则把原有的设置搅成一团。所以我压根没去碰那份 JSON，全部交给脚本。

阿里云 coding plan 最近正在搞活动，我顺手买了一个来体验，用下来感觉挺好，国内几家旗舰模型都能使，首月 7.9 元起。

购买地址：[https://www.aliyun.com/benefit/ai/aistar?clubBiz=subTask..12387176..10263..](https://www.aliyun.com/benefit/ai/aistar?clubBiz=subTask..12387176..10263..)

有需要的可以看看。

考虑到想在不同模型之间来回切换，我给每个模型各配了一个脚本：

cc-kimi.sh／cc-qwen.sh／cc-glm.sh／cc-minimax.sh

每个脚本要做三件事：

1. 划出一块独立的 HOME
2. 设定 ANTHROPIC_MODEL
3. 用 unbuffer 去调 claude

靠这个来强制换模型。

这里还藏着一个坑：若只动环境变量，Claude Code 会先翻 ~/.claude/settings.json，环境变量未必压得住。后来我去问了 ChatGPT，它给的法子是为每个模型单独备一个 HOME 目录，每个目录里各放一份自己的 .claude/settings.json。

四、Telegram 前缀怎么定

为了方便记、也方便分辨，我用的是这类形式：/cck 指向 kimi。

OpenClaw 只要发现消息是以对应前缀打头的，就调用 Bash 去跑那个脚本，随后把输出原样回传。

写在最后

更新 OpenClaw 失败的时候，不妨试试让 Claude Code 直接上手改配置文件。插件报错时，也可以让它翻日志、动 JSON。

要是这些对你有点启发，欢迎点个赞给我撑撑劲。

哪里有毛病，或者你手上还有更靠谱的招法，也请不吝指点，我正好加快学习的节奏，谢谢！