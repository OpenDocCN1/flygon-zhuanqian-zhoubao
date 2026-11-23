# Claude Code 搭配 15 个效率神器引爆生产力

> 来源：[https://drwnsc5veu.feishu.cn/docx/AsnKdtoBEowB3Vx4j5tcR3cQnJb](https://drwnsc5veu.feishu.cn/docx/AsnKdtoBEowB3Vx4j5tcR3cQnJb)

大家好，我是云中江树。

3 分钟内，我让 AI 帮我下载了 10 个 B 站视频、翻译了 5 篇英文论文、启动了电脑里找不到的软件——这就是 Claude Code + 效率神器组合的威力。

比如下载 B 站视频

![](img/2a5e67dd3b4853c8276b35bfaa82bb16.png)

比如下载、翻译、整理文章

![](img/efdfe0a13da53eb351833161a36bea6a.png)

![](img/0db499f3bdb6a510eb469f3fe55415e1.png)

比如，帮我启动我电脑中近百个软件中其中一个我早已经找不到在哪的软件。

以 Firefox 浏览器为例子，不需要找软件图标，只需要下发指令就可以直接启动软件。

![](img/ad755c7fd90c8a9581505cb9384f5e01.png)

![](img/76712758ef5374fbf2904ddff8d6fecf.png)

配置好软件驱动以后，可以直接驱动浏览器上网并执行许多操作。

说实话，有了 Claude Code 以后什么都不想干，许多事情都只想交给 AI 来处理。

为了实现这个目标，我用 Claude Code 搭配一整套效率神器，将我的 MAC 打造成了一个全自动的 AI 笔记本。

下面和大家分享一下我是怎么做到的。

温馨提示：AI 有风险，使用需谨慎。没有命令行经验的朋友建议慎重使用。

## 一、回归命令行：效率的终极表达

其实，在我们熟悉图形界面之前，命令行界面才是电脑的本来面目。

命令行的魅力在于：

+   一行命令完成复杂操作的极致简洁

+   轻量级工具带来的丝滑体验

+   参数化操作的可预期性

+   自动化脚本让重复工作成为历史

图形界面是给人看的，命令行才是给效率狂魔用的。

![](img/d098d6c246caa05ee49b940df13f7d02.png)

通过 CLI 指令和代码，我们可以直接与电脑对话。即使不使用 Claude 专门的 computer use 功能，仅凭 Claude Code 这个编程引擎，也能让 AI 成为我们手中最锋利的工具。

在命令行中，我们可以调用无数工具。

通过精心配置这些工具，并为 Claude 提供详细的使用说明书，我们就能让 AI 驱动这些工具为我们服务。这种感觉，就像是拥有了一个永不疲倦的数字助理。

## 二、AI 大脑层

### 一）Claude Code - 代码界的智能大脑

最推荐的还是官方原版，但是原版确实有降智、限速、需要特殊网络等问题，确实比较麻烦。

补充一个点，可以用 Claude Proxy 这个方法，将 Claude API 请求转换为 OpenAI 格式，使用更便宜的替代服务（如 Groq、Google Gemini、Qwen、GLM）等模型

![](img/9d713ae734ce1e3961968f61a14b41e6.png)

Claude Proxy:

https://github.com/tingxifa/claude_proxy

**解决痛点**：Claude Code 过于昂贵，需要更经济的解决方案。

这个代理服务让你能够一键配置脚本，简化设置流程，支持动态路由任意 OpenAI 兼容 API，支持 Cloudflare Workers 部署。

链接：https://github.com/tingxifa/claude_proxy

### 二）Claude Code 替代品

类似的工具如 Gemini CLI、OpenCode 等也可以作为 Claude Code 的替代品

![](img/c832a53c45afc4637588fa1c3e91e5af.png)

Gemini CLI

![](img/102b26ab809e9e9740ba549115d3d7a1.png)

链接：

https://github.com/sst/opencode

### 三）AI Shell - 自然语言驱动的命令行魔法

AI Shell 是用自然语言生成 shell 命令的 AI 工具，堪称命令行界的翻译官。

![](img/629b312d6a0eda8f03b7f857b96dcea1.png)

AI Shell

链接：https://github.com/BuilderIO/ai-shell

记得之前有朋友问我有没有 Warp.dev 的替代软件，当时我还没找到满意的答案。

现在我推荐 AI Shell，用了一段时间，确实很棒。

![](img/2cf22f6cf4c4e0844a8322a6b176e289.png)

warp.dev

这就是自然语言驱动命令行的魅力——有嘴就行。

Claude Code 负责中大型复杂任务，AI Shell 负责日常临时简单任务，两者形成完美互补。

推荐使用硅基流动的 API：https://cloud.siliconflow.cn/i/TxUlXG3u

模型我选择的是：Qwen/Qwen3-Coder-480B-A35B-Instruct

安装配置很简单（记得从硅基流动获得 api_key 填入 OPENAI_KEY 后面）：

```
npm install -g @builder.io/ai-shell
ai config set OPENAI_KEY=sk-xxx
ai config set OPENAI_API_ENDPOINT=https://api.siliconflow.cn/v1
ai config set MODEL=Qwen/Qwen3-Coder-480B-A35B-Instruct
ai config set SILENT_MODE=true
```

想要查找所有。log 文件但不记得确切命令？只需输入：

```
ai list all log files
```

AI Shell 会智能分析你的需求，生成对应的 shell 命令：

```
find . -name &quot;*.log&quot;
```

经过确认后即可执行。再也不用死记硬背各种命令参数了。

## 二、内容获取层

### 一）yt-dlp - 视频下载界的万能钥匙

每当看到优质的 B 站、抖音视频想要保存学习时，yt-dlp 这个支持 1000+网站的命令行神器就成了我的得力助手。

![](img/9de37cdb1bb1a3dce96043fa3a3b1951.png)

yt-dlp

这个工具堪称视频下载界的万能钥匙：

+   支持 1000+网站，从抖音、哔哩哔哩到 YouTube、TikTok

+   音频视频分离下载

+   移动端内容完美支持

+   批量下载让效率翻倍

安装：

```
python3 -m pip install -U &quot;yt-dlp[default]&quot;
```

当你对 AI 说「下载关于 Python 教程的 B 站视频，视频链接 xxx」时，AI 会自动生成 yt-dlp 命令并执行下载。

使用：

```
ai &quot;使用 yt-dlp 工具下载下面的视频 &quot;https://www.bilibili.com/video/BV1rFuGz5EqT&quot;&quot;
```

![](img/89aabf7826d92f978b5cf1017b8fa9d8.png)

这种丝滑的体验，让内容获取变得前所未有的简单。

### 二）Aria2 - 突破限速的下载神器

![](img/db43e159cd4d1e033c94c0a96a7ee379.png)

Aria2

链接：https://github.com/aria2/aria2

Aria2 是经典的下载神器了，可以多线程下载，突破百度网盘等各种限速。

配合浏览器插件，还能够：

+   多连接并发下载

+   断点续传

+   支持 HTTP/HTTPS/FTP/BitTorrent

+   Web 界面监控

**安装配置**：

```
brew install aria2
# 配置RPC模式
aria2c --enable-rpc --rpc-listen-all=true --rpc-allow-origin-all
```

如果遇到大文件需要下载时，AI 可以一键调用这个下载神器下载内容。

### 三）s-search - 命令行搜索利器

![](img/2682f6ecf83bd28744fbb7d81a7d2290.png)

s-search

直接从终端搜索任何内容

**安装命令**：

```
brew install s-search
```

比如调用谷歌搜索可以直接用指令：

```
s -p google &quot;dragonflies&quot;
```

![](img/2f096434a6daddaca405f08288375686.png)

搜索结果

## 三、内容处理层

### 一）ImageMagick - 图像处理的艺术大师

ImageMagick 为我们提供了强大而优雅的图像处理能力。

安装：

```
brew install imagemagick
```

批量调整图片大小变得如此简单：

```
convert *.jpg -resize 50% output/
```

有了 AI 的加持，ImageMagick 就像是一位听话的艺术大师，能够按照你的意图完成各种图像处理任务。

### 二）FFmpeg - 视频处理的瑞士军刀

FFmpeg 是视频处理领域的传奇工具，提供了一整套视频编辑、转码、剪辑的命令行解决方案。

安装：

```
brew install ffmpeg
```

视频格式转换轻而易举：

```
ffmpeg -i input.mov -c:v libx264 output.mp4
```

通过 AI 调用 FFmpeg ，我们可以轻松实现视频格式转换、压缩、剪辑等各种视频处理需求。

### 三）Glow - Markdown 渲染美化神器

在终端中优雅地阅读 Markdown 文档

![](img/dd408bfb315229f436d201c16b6a796a.png)

Glow

**安装**：

```
brew install glow
```

**使用**：

```
glow README.md
```

Glow 能够美化 Markdown 显示效果，自动发现本地 Markdown 文件，内置搜索功能。

Claude Code 写完的 Markdown 文档，可以直接调用 glow 查看，非常方便。

## 四、开发协作层

### 一）GitHub CLI - 代码世界的直通车

作为程序员，GitHub 几乎承载了我们所有的项目。GitHub CLI 让我们能在终端中完成整个开发流程，这对 Claude Code 来说简直是完美搭档。

![](img/b5424c77ac041d7e60760029dd497345.png)

GitHub CLI

告别频繁的浏览器切换，一行命令走遍GitHub：

+   创建和管理 Pull Request

+   处理 Issues

+   查看 CI/CD 状态

+   管理 Releases

安装：

```
brew install gh
```

常用命令：

```
gh pr create --title &quot;新功能&quot; --body &quot;功能描述&quot;
gh issue list
gh pr status
```

Claude Code 开发完项目后，通过 gh 命令直接上传发布到 GitHub，还能触发 Action 自动化流程。这种无缝衔接的开发体验，让代码从本地到云端的旅程变得如此优雅。

### 二）ffsend - 安全文件分享

基于 Firefox Send 的命令行文件分享工具

![](img/322b63fdd7625f97ea1242bb78d33584.png)

ffsend

**安装**：

```
brew install ffsend
```

**上传**：

```
ffsend upload document.pdf
```

使用这个工具可以直接分享文件，文件会上传到云端，并且获得一个分享链接，将链接发送给要分享的朋友，就完成了分享。

用 AI 处理好文件以后，可以调用这个软件直接获取分享链接分享给外部。

## 五、系统美化层

### 一）nnn - 命令行中的文件管理艺术

nnn 让文件管理在命令行中变成了一种艺术。

![](img/bc1c90fe1468d1bcaafaddcb4b15af41.png)

nnn: https://github.com/jarun/nnn

文件浏览速度飞快，插件生态丰富，预览和批量操作样样精通。

当你需要快速浏览和管理文件时，nnn 就是你最可靠的伙伴。

安装：

```
brew install nnn
```

### 二）Emacs - 编辑器之神

Emacs，被誉为编辑器之神，不仅仅是文本编辑器，更是一个完整的工作环境。

安装：

```
brew install --cask emacs
```

在命令行需要进行文本编辑时，Emacs 提供的不仅是功能，更是一种思考和创作的方式。

### 三）Oh My Zsh - 让终端更优雅

如果你还在使用默认的 bash，那真的是委屈了你的终端。

![](img/016f1005aeae2ca9cc446ecc6b397402.png)

Oh My Zsh

Oh My Zsh 不仅提供 200+精美主题和 300+实用插件，更重要的是它让终端使用变得优雅而高效。智能自动补全、Git 状态显示，每一个细节都体现着对效率的追求。

安装：

```
sh -c &quot;$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)&quot;
```

### 四）Oh My Tmux - 多任务管理的禅意

tmux 本身就很强大，但 oh-my-tmux 让它变得更加优雅。美观的状态栏、优化的快捷键、鼠标支持切换——每一个改进都让多任务管理变得如行云流水般自然。

链接：https://github.com/gpakosz/.tmux

快速安装：

```
cd ~
git clone https://github.com/gpakosz/.tmux.git
ln -s -f .tmux/.tmux.conf
cp .tmux/.tmux.conf.local .
```

## 六、实战配置：软件启动如呼吸般自然

在 macOS 中通过命令行启动应用程序，我们有几种优雅的方式：

使用open命令：

```
open /path/to/MyApp.app
```

或直接运行应用程序的可执行文件：

```
/path/to/MyApp.app/Contents/MacOS/MyApp
```

AI 只需要获取电脑里的软件列表，就可以轻松调用启动各个软件。

比如我电脑里就安装了近百个软件，某个软件你已经很久没用过，图标早就不知道藏在哪个角落。

我以前的做法是用搜索栏搜索，或者在 Applications 文件夹里翻找。但现在，只需要对 AI 说：「帮我启动 Firefox 浏览器」，AI 就会自动找到路径并启动。

这种体验，就像是拥有了一个永远记得所有软件位置的 AI 管家。

以 Firefox 浏览器为例，配置好软件驱动后，AI 不仅能启动浏览器，还能驱动它执行各种操作——打开特定网页、截图、下载文件。

这种人机交互的新模式，重新定义了效率！让生产力超级加倍！

## 七、一键配置清单：开启 AI 自动化之旅

为了让大家能够快速上手，我整理了这份配置清单。复制粘贴，一气呵成：

```
# 基础工具包
brew install aria2 gh imagemagick ffmpeg glow s-search nnn
npm install -g @builder.io/ai-shell

# 终端美化
sh -c &quot;$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)&quot;

# Python工具
python3 -m pip install -U &quot;yt-dlp[default]&quot;

# AI Shell配置（记得替换为你的API Key）
ai config set OPENAI_KEY=sk-xxx
ai config set OPENAI_API_ENDPOINT=https://api.siliconflow.cn/v1
ai config set MODEL=Qwen/Qwen3-Coder-480B-A35B-Instruct
ai config set SILENT_MODE=true
```

## 八、写在最后

说实话，折腾完这套组合拳之后，我发现自己对电脑的使用习惯彻底变了。

以前，我们是电脑的操作员，现在，我们成了电脑的指挥官。

未来的操作系统，将不再是今天这个样子。

当 AI 真正融入操作系统的每个角落：

+   你只需要说「帮我整理桌面」，系统就会智能分类所有文件

+   你说「我要做个 PPT」，AI 会自动启动软件、调用模板、甚至生成初稿

+   你说「明天的会议资料准备好」，AI 会自动收集邮件、整理文档、设置提醒

电脑将从工具变成伙伴，从被动响应变成主动协作。

![](img/b84cfa3ef0baed5b8dbf165d13dfefcc.png)

我们现在配置的这些工具，其实是在为这个未来做准备。

Claude Code + 命令行工具的组合，就是未来 AI 驱动操作系统的雏形。

每一个配置好的工具，都是未来系统的一个「技能包」。

而我们，将被彻底解放出来。

这就是我想要的未来：人负责想，机器负责做。