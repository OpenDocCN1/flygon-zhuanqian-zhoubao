# AI编程先装Node

大家好，我是XXX。

最近 AI 编程的热度越来越高，但不少刚入门的朋友都会卡在同一个地方：为什么总提示需要 Node 环境？这个项目要 Node，那个 MCP 也要 Node，到底该装哪个版本？

比如刚出现的 Gemini-cli，就明确要求先准备 Node.js 18。

![wechat\_2025-06-27\_151047\_685.png](img/f607458622e46cdcc9d073aa1ed12dcd.png)

为了让更多新手能顺利进入 AI 编程的大门，这篇内容会把 Node 的基础概念和版本管理方法一次讲清楚，并顺带推荐一个很实用的版本切换工具。

# 1. Node到底是什么

很多人第一次看到 Node，会以为这是一门必须掌握的技术。

![wechat\_2025-06-27\_165300\_332.png](img/53d91ee916160a777e6a6384d0c77624.png)

官方对它的描述是：一个基于高性能 V8 引擎、可在服务器端执行 JavaScript 的运行平台，凭借事件驱动和非阻塞 I/O 的特点，非常适合搭建高性能、可扩展的网络应用，同时拥有极其庞大的 npm 生态。

但对初学者来说，这些并不是重点。你不需要真的去学 Node 这门语言，真正重要的是它背后那个巨大的开源包仓库 npm。

npm 里有大量可复用的代码包，也就是常说的模块。我们要下载项目依赖、安装各种工具，很多都绕不开它。换句话说，学会基础使用，才能更好地接触 AI 编程，也才能跑起来 GitHub 上的各种项目。

# 2. 下载与安装

先访问 Node 官网：  
https://nodejs.org/zh-cn

进入页面后，选择 Install 即可。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)![wechat\_2025-06-27\_165344\_284.png](img/dac38b7cdd3de45be39a2bad0e43e2b5.png)

在这里可以挑选需要的 Node 版本，同时确认自己的操作系统，然后点击 .msi 文件开始下载。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)![wechat\_2025-06-27\_153704\_231.png](img/f2ed0b1df1796e1974c8a4f4bb92a959.png)

文件下载完成后，双击运行，一路点击 next 即可。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)![wechat\_2025-06-27\_153907\_065.png](img/127ce452b6128f3379518a231de491df.png)

如果你不想占用 C 盘空间，也可以在安装过程中把目录改到其他位置，然后继续 next。

![wechat\_2025-06-27\_153957\_706.png](img/6c89be3b46146de21e8829349d202165.png)

最后点击 Install，Node 就会被安装到电脑中。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)

![wechat\_2025-06-27\_154040\_153.png](img/9319e24f332dca24ed8e21e68ad9a4ff.png)

安装完成后，按 Win+R，输入 cmd，打开终端。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)

![wechat\_2025-06-27\_154339\_921.png](img/55e12d0827a1a9bf51e137c0a1411c7e.png)

接着分别执行：

node -v  
npm -v

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)![wechat\_2025-06-27\_154520\_986.png](img/28f66aac60ea61d9d0abbb6d5f6e5ed4.png)

如果终端正常输出版本号，说明 Node 已经安装成功。

# 3. 用nvm管理Node版本

了解完 Node 是什么之后，还有一个非常值得掌握的工具：nvm。

项目地址：  
https://github.com/coreybutler/nvm-windows

![wechat\_2025-06-27\_161112\_751.png](img/39bc75a6e168c60ad13ad0e2a395e685.png)

为什么需要它？因为在实际使用过程中，不同项目对 Node 版本的要求经常不一样。装完依赖后项目报错、启动失败，很多时候并不是代码问题，而是 Node 版本不匹配。

有的项目需要 18，有的项目可能需要 22，甚至其他版本。如果每换一个项目就重新安装一次 Node，显然太麻烦。

nvm 的作用就是解决这个痛点。它可以安装多个 Node 版本，并让你在不同项目之间快速切换，减少因为版本不一致导致的依赖安装和启动问题。

下载地址：  
https://github.com/coreybutler/nvm-windows/releases

进入发布页面后，找到下载入口。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)![wechat\_2025-06-27\_161212\_789.png](img/ac4e456dd93b8dd2afdedd683e8cb68e.png)

选择红框中的 exe 文件下载即可。安装前，如果之前已经装过 Node，建议先卸载；如果没装过，就不用处理这一步。

安装时同样一路下一步，但要注意安装路径不要包含中文。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)![wechat\_2025-06-27\_161326\_808.png](img/0a378c384be9e4243f1c2911fb5dd61d.png)

安装完成后，打开 Win+R，输入 cmd，然后执行：

nvm -v

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)

![wechat\_2025-06-27\_161600\_008.png](img/fd67de4c3e06da5f79623963518e103d.png)

能看到版本号，就说明 nvm 已经可用。

之后可以用下面这条命令安装指定版本的 Node：

nvm install 18.20.7

![wechat\_2025-06-27\_162212\_991.png](img/76c02d0fc8265ca6b66d6a21cc0e8849.png)

想查看本机已经安装了哪些版本，可以执行：

nvm list

例如我这里有两个版本，星号表示当前正在使用的是 18.20.7。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)

![wechat\_2025-06-27\_162212\_991.png](img/76c02d0fc8265ca6b66d6a21cc0e8849.png)

如果要切换版本，只需要执行类似下面的命令：

nvm use 23.0.0

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)

切换完成后即可生效。

![wechat\_2025-06-27\_162328\_542.png](img/388aa8d14a83eea0cc766a471932c0b3.png)

最后整理一份常用命令，方便随时查阅：

| 指令 | 作用 |
|---|---|
| `nvm install <version>` | 安装指定版本 |
| `nvm install lts` | 安装最新的长期支持版本 |
| `nvm use <version>` | 切换到指定版本 |
| `nvm list` | 查看本机已安装版本 |
| `nvm ls-remote` | 查看远端可安装版本 |
| `nvm uninstall <version>` | 卸载指定版本 |
| `nvm alias default <version>` | 设置默认版本 |
| `nvm current` | 查看当前使用版本 |
| `nvm on` | 启用版本管理 |
| `nvm off` | 关闭版本管理 |
| `nvm version` | 查看 nvm 自身版本 |
| `nvm proxy [url]` | 设置或查看代理 |
| `nvm node_mirror [url]` | 设置或查看 Node 镜像地址 |
| `nvm npm_mirror [url]` | 设置或查看 npm 镜像地址 |
| `nvm reinstall-packages <ver>` | 将当前 npm 包迁移到新版本 |
| `nvm list available` | 查看可安装版本列表，适用于 Windows |
| `nvm root [path]` | 设置或查看 nvm 安装目录 |
| `nvm cache dir` | 查看缓存目录 |
| `nvm cache clear` | 清理缓存 |

# 4. 最后小结

这篇内容就到这里。到这里，你已经掌握了 AI 编程入门过程中非常基础但很关键的一步：理解 Node、安装 Node，并学会用 nvm 管理不同版本。

![图片.png](img/63c9433821d068b1acdafc2b985bda91.png)