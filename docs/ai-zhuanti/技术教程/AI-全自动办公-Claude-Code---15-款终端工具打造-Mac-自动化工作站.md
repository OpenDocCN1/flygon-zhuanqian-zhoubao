# ﻿# AI 全自动办公！Claude Code + 15 款终端工具打造 Mac 自动化工作站

我是XXX。

短短三分钟，AI 就帮我搞定了下载 10 个 B 站视频、翻译 5 篇英文论文、启动一款早已找不到图标的软件。

这就是 Claude Code 联合效率工具组合的真实威力。下面奉上 5000 字技术干货，手把手教你把 Mac 改造成全自动 AI 工作站。

看完别忘了点个赞哦~

---

温馨提示：AI 工具使用有风险，操作请谨慎。不熟悉命令行的朋友建议三思后再行。

## 一、回归终端：效率的终极形态

图形界面流行之前，终端才是操作电脑的本真面目。

终端之所以迷人，在于：

- 单条指令搞定复杂任务，简洁干脆
- 轻量级工具带来顺滑手感
- 参数化操作结果可预期
- 自动化脚本让重复性工作一劳永逸

GUI 是给人看的，终端才是效率狂魔的主战场。

通过 CLI 指令和代码，我们能直接和电脑对话。哪怕不借助 Claude 的电脑操作功能，仅靠 Claude Code 这个编程引擎，AI 也能变成手里最锋利的工具。

终端世界里藏着大量实用工具。只要把这些工具配置好，再给 Claude 一份详细的使用说明，AI 就能驱动它们为我们服务。那种感觉，就像拥有了一个不眠不休的数字助手。

## 二、AI 大脑中枢：模型与代理方案

### （一）Claude Code 与 Claude Proxy

首选官方原版，但降智、限速、网络门槛等问题让上手变得不轻松。

这里有个替代思路：借助 Claude Proxy，把 Claude API 请求转成 OpenAI 格式，从而切换到更便宜的模型服务，比如 Groq、Google Gemini、Qwen、GLM 等。

Claude Proxy 项目地址：
https://github.com/tingxifa/claude_proxy

它解决的核心痛点是 Claude Code 太贵，需要更经济的方案。这个代理支持一键配置脚本，简化设置流程，能动态路由任意 OpenAI 兼容 API，也支持用 Cloudflare Workers 部署。

链接：https://github.com/tingxifa/claude_proxy

### （二）Claude Code 的替代品

市面上也有类似工具可作替代，比如 Gemini CLI、OpenCode。

OpenCode 项目地址：
https://github.com/sst/opencode

### （三）AI Shell：自然语言驱动的命令行工具

AI Shell 能把人类语言直接翻译成 Shell 指令，堪称终端界的翻译官。

AI Shell 项目地址：
https://github.com/BuilderIO/ai-shell

之前有朋友询问 Warp.dev 的替代方案，当时我还没找到满意的答案。现在可以推荐 AI Shell，实际使用一段时间后感觉非常不错。

Warp 官网：warp.dev

这就是自然语言驱动命令行的魅力——只要会说话就行。

大型复杂任务交给 Claude Code，琐碎日常事务交由 AI Shell 处理，二者相辅相成，正好组成完美搭档。

建议使用硅基流动的 API：https://cloud.siliconflow.cn/i/TxUlXG3u

模型选用：Qwen/Qwen3-Coder-480B-A35B-Instruct

安装配置很简单（记得从硅基流动拿到 api_key，填到 OPENAI_KEY 后面）：

npm install -g @builder.io/ai-shell

ai config set OPENAI_KEY=sk-xxx

ai config set OPENAI_API_ENDPOINT=https://api.siliconflow.cn/v1

ai config set MODEL=Qwen/Qwen3-Coder-480B-A35B-Instruct

ai config set SILENT_MODE=true

假设你想查找当前目录下所有 .log 文件，却记不起具体命令，直接输入：

ai list all log files

AI Shell 会智能解析你的需求，生成对应的 Shell 指令：

find . -name "*.log"

确认后即可执行。从此不用死记硬背各种命令参数。

## 三、内容抓取层：视频与文件下载

### （一）yt-dlp：视频下载的全能钥匙

每当发现优质的 B 站或抖音视频想留着学习时，yt-dlp 就是得力助手。这个支持 1000 多个网站的命令行工具，从抖音、哔哩哔哩到 YouTube、TikTok 都能搞定。

yt-dlp 项目：
https://github.com/yt-dlp/yt-dlp

它堪称视频下载界的全能钥匙：

- 支持 1000 多个网站，涵盖抖音、哔哩哔哩、YouTube、TikTok
- 音频与视频可分离下载
- 移动端内容完美支持
- 批量下载，效率翻倍

安装：

python3 -m pip install -U "yt-dlp[default]"

当你对 AI 说「下载关于 Python 教程的 B 站视频，链接 xxx」时，AI 会自动生成 yt-dlp 命令并执行。

使用示例：

ai "使用 yt-dlp 工具下载下面的视频 "https://www.bilibili.com/video/BV1rFuGz5EqT""

体验丝滑，内容获取变得前所未有地简单。

### （二）Aria2：突破限速的下载利器

Aria2 是老牌下载神器，支持多线程，能突破百度网盘等限速。

Aria2 项目地址：
https://github.com/aria2/aria2

配合浏览器插件，还能实现：

- 多连接并发下载
- 断点续传
- 支持 HTTP/HTTPS/FTP/BitTorrent
- Web 界面监控

安装配置：

brew install aria2

# 配置 RPC 模式

aria2c --enable-rpc --rpc-listen-all=true --rpc-allow-origin-all

面对大文件下载，AI 可以一键调用这个工具完成任务。

### （三）s-search：命令行搜索利器

s-search 能直接在终端搜索任何内容。

安装：

brew install s-search

例如调用谷歌搜索，只需一条指令：

s -p google "dragonflies"

## 四、内容加工层：图像与视频处理

### （一）ImageMagick：图像处理的艺术大师

ImageMagick 提供强大优雅的图像处理能力。

安装：

brew install imagemagick

批量调整图片尺寸变得轻而易举：

convert *.jpg -resize 50% output/

有了 AI 加持，ImageMagick 就像一位听话的艺术大师，能完全按你的意图完成各种图像处理任务。

### （二）FFmpeg：视频处理的万能工具箱

FFmpeg 是视频处理领域的传奇工具，提供了完整的编辑、转码、剪辑命令行方案。

安装：

brew install ffmpeg

视频格式转换轻而易举：

ffmpeg -i input.mov -c:v libx264 output.mp4

通过 AI 调用 FFmpeg，我们可以轻松完成视频格式转换、压缩、剪辑等各种处理需求。

### （三）Glow：Markdown 渲染美化利器

在终端中优雅阅读 Markdown 文档。

Glow 项目：
https://github.com/charmbracelet/glow

安装：

brew install glow

使用：

glow README.md

Glow 能美化 Markdown 显示效果，自动发现本地 Markdown 文件，内置搜索功能。

Claude Code 写完的 Markdown 文档，直接调用 glow 查看，非常方便。

## 五、开发协作层：代码与文件共享

### （一）GitHub CLI：代码世界的快捷通道

对程序员来说，GitHub 几乎承载了所有项目。GitHub CLI 让我们能在终端里完成整个开发流程，对 Claude Code 来说简直是完美搭档。

GitHub CLI 项目：
https://cli.github.com/

告别频繁切换浏览器，一行命令走遍 GitHub：

- 创建和管理 Pull Request
- 处理 Issues
- 查看 CI/CD 状态
- 管理 Releases

安装：

brew install gh

常用命令：

gh pr create --title "新功能" --body "功能描述"

gh issue list

gh pr status

Claude Code 开发完项目后，可用 gh 命令直接发布到 GitHub，还能触发 Action 自动化流程。代码从本地到云端的旅程，就这样变得优雅。

### （二）ffsend：私密文件分享

基于 Firefox Send 的命令行文件分享工具。

ffsend 项目：
https://github.com/timvisee/ffsend

安装：

brew install ffsend

上传：

ffsend upload document.pdf

使用这个工具，文件会上传到云端并生成分享链接，把链接发给朋友，分享就完成了。

AI 处理好文件后，可以调用它直接获取分享链接，分享给外部。

## 六、终端美化层：让命令行好用又好看

### （一）nnn：终端里的文件管理美学

nnn 让命令行里的文件管理变成一门艺术。

nnn 项目地址：
https://github.com/jarun/nnn

文件浏览飞快，插件生态丰富，预览和批量操作样样精通。需要快速浏览和管理文件时，nnn 是最可靠的伙伴。

安装：

brew install nnn

### （二）Emacs：编辑器的终极形态

Emacs 被誉为编辑器之神，不只是文本编辑器，更是一个完整的工作环境。

安装：

brew install --cask emacs

在命令行需要做文本编辑时，Emacs 提供的不只是功能，更是一种思考和创作的方式。

### （三）Oh My Zsh：让终端焕然一新

要是你还在用默认的 bash，那真是委屈了你的终端。

Oh My Zsh 项目：
https://ohmyz.sh/

Oh My Zsh 不仅提供 200 多个精美主题和 300 多个实用插件，更重要的是让终端使用变得优雅又高效。智能自动补全、Git 状态显示，每一个细节都体现对效率的追求。

安装：

sh -c "$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"

### （四）Oh My Tmux：多任务管理的从容之道

tmux 本身很强大，而 oh-my-tmux 让它更优雅。美观的状态栏、优化的快捷键、鼠标支持切换，每一个改进都让多任务管理像行云流水一样自然。

项目链接：https://github.com/gpakosz/.tmux

快速安装：

cd ~

git clone https://github.com/gpakosz/.tmux.git

ln -s -f .tmux/.tmux.conf

cp .tmux/.tmux.conf.local .

## 七、实战演练：让软件启动轻而易举

在 macOS 中通过命令行启动应用，有几种优雅方式：

使用 open 命令：

open /path/to/MyApp.app

或直接运行应用程序的可执行文件：

/path/to/MyApp.app/Contents/MacOS/MyApp

AI 读取本地软件清单后，即可快速定位并启动任意程序。

我电脑里装了近百个软件，有些好久不用，图标早就不知道躲在哪个角落。

以前我习惯用搜索栏找，或者在 Applications 文件夹里翻找。现在只需要对 AI 说：「帮我启动 Firefox 浏览器」，AI 就会自动定位路径并启动。

这种体验，就像拥有了一个永远记得所有软件位置的 AI 管家助手。

以 Firefox 为例，配置好软件驱动后，AI 不仅能启动浏览器，还能驱动它执行各种操作——打开特定网页、截图、下载文件。

这种人机交互新模式，重新定义了效率，让生产力翻倍提升！

## 八、一键部署清单：快速开启 AI 自动化

为了让大家快速上手，下面是这份配置清单。直接复制粘贴即可：

# 基础工具包

brew install aria2 gh imagemagick ffmpeg glow s-search nnn

npm install -g @builder.io/ai-shell

# 终端美化

sh -c "$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"

# Python 工具

python3 -m pip install -U "yt-dlp[default]"

# AI Shell 配置（记得替换为你的 API Key）

ai config set OPENAI_KEY=sk-xxx

ai config set OPENAI_API_ENDPOINT=https://api.siliconflow.cn/v1

ai config set MODEL=Qwen/Qwen3-Coder-480B-A35B-Instruct

ai config set SILENT_MODE=true

## 九、结语：人思机行，重塑未来

说实话，配置完这套组合拳后，我对电脑的使用习惯彻底改变了。

过去，我们是电脑的操作员，如今，我们成了电脑的指挥官。

未来的操作系统，将不再是今天这个样子。

当 AI 真正融入操作系统的每个角落：

你说「帮我整理桌面」，系统就会智能分类所有文件

你说「我要做个 PPT」，AI 会自动启动软件、调用模板、甚至生成初稿

你说「明天的会议资料准备好」，AI 会自动收集邮件、整理文档、设置提醒

电脑将从工具变成伙伴，从被动响应变成主动协作。

我们现在配置的这些工具，其实是在为这个未来做准备。

Claude Code + 命令行工具的组合，就是未来 AI 驱动操作系统的雏形。

每一个配置好的工具，都是未来系统的一个「技能包」。

而我们，将被彻底解放出来。

这就是我想要的未来：由人来思考，由机器来执行。