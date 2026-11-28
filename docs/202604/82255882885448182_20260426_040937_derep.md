# 一周的Obsidian报错，被Claude十分钟收工




整整七天，今天算是把这根刺拔掉了。

说出来你可能觉得夸张：卡住我的不是什么高深难题，而是 Obsidian 里 Claudian 插件反复弹出的报错，每天一打开就添堵。奇怪的是，终端里跑 Claude Code 一切正常，唯独插件死活不肯启动。

![](img/75592fe5e15c771d000c70417540c7c5.png)

那几天我几乎把能想到的路子轮了一遍：重启、重装、清缓存，一个不落，结果毫无起色。

## 我挨个试过的招

**招数一：让 Obsidian 真正退出**

别只点右上角那个叉，那不过是关了个窗口。Mac 上到屏幕顶部菜单栏找到 Obsidian 图标，右键选退出；Windows 则去右下角任务栏托盘里找。彻底关掉再打开，有些残留进程就是这么被清掉的。

**招数二：核对三个环境变量**

路径是：设置 → Claudian → Claude 标签 → 自定义变量。下面三行都得有：

- ANTHROPIC_API_KEY：填你的 Key，sk- 开头，且账户里得有余额
- ANTHROPIC_BASE_URL：https://breakout.wenwen-ai.com
- ANTHROPIC_MODEL：claude-sonnet-4-5-20250929

前后别留空格，也别加引号，弄完重启一次。

**招数三：借 BRAT 把插件重装一遍**

设置 → 第三方插件 → 找到 BRAT → Add Beta Plugin → 把 Claudian 的 GitHub 链接贴进去。

三招走完，报错照旧。

## 病根到底在哪

折腾到最后我才明白：**机器上躺着两个 Claude Code，彼此在抢地盘。**

- nvm 装的：/Users/fenger/.nvm/versions/node/v24.12.0/bin/claude，版本 2.1.119，新的
- Homebrew 装的：/opt/homebrew/bin/claude，版本 2.0.1，旧的

Claudian 默认奔着 Homebrew 那条路径去，可那个版本早就跟不上兼容性了，于是每次都崩。

早些年我用不同方式装过 Claude Code，日子一长就忘了这茬。更麻烦的是当初装在了自定义目录，直接 npm uninstall -g @anthropic-ai/claude-code 压根卸不动——坑就埋在这儿。

## 我是怎么脱困的

这一段基本是我把活儿甩给 Claude Code，它自己跑完的，我说下流程。

**第一步：把两个版本的位置揪出来**

我给它的原话大意是：本机装了两份 Claude Code，在 Obsidian 里调用时彼此冲突，请把它们都找出来，卸掉版本较低的那个。

![](img/4089612cb8ce00c5c8df9fe8f1cecf25.png)

![](img/0e3159cea35326395574348e3a2256e6.png)

它琢磨了五分钟左右，两条路径都摸出来了，接着逐个查版本：

/Users/fenger/.nvm/versions/node/v24.12.0/bin/claude --version

# 2.1.119

/opt/homebrew/bin/claude --version

# 2.0.1

哪个旧，一目了然。

**第二步：卸掉旧的那个**

![](img/90b43382e297e6e196d2c286cc1a2dab.png)

npm uninstall -g @anthropic-ai/claude-code --prefix /opt/homebrew

要紧的是末尾那个 --prefix。我自己动手时漏了它，怎么删都删不掉，是 Claude Code 给我补上的。

删完我以为大功告成，Obsidian 依旧在报错。

![](img/840e0f5928744cf7982926faaffcd47a.png)

敢情插件的配置里还硬写着旧路径，旧版本没了，它仍旧照那个地址找，自然扑空。

**第三步：改配置，把路径换到新版**

我本想从 Obsidian 的设置界面下手，翻来翻去找不到 pathToClaudeCodeExecutable 这一项藏在哪儿。

![](img/4935195bce47ba11e6ffa931fe7b2045.png)

于是干脆让 Claude Code 直接动配置文件：

/你的Obsidian仓库/.obsidian/plugins/claudian/data.json

在这个 JSON 里补上一行：

{

"pathToClaudeCodeExecutable": "/Users/fenger/.nvm/versions/node/v24.12.0/bin/claude",

...其他配置

}

存盘，重启 Obsidian，通了。

## 写在最后

这个问题咬了我一周，每天睁眼看到那行报错就窝火。招数换了一轮又一轮，偏偏没往“版本打架”上想。

到头来，用 Claude Code 修 Claude Code 的毛病，听着绕，实际挺灵。找路径、查版本、执行卸载、改配置文件，全程它包了，我只开口一次，前后几分钟就结束。

要是你也在 Obsidian 配 Claudian 插件，撞上类似报错，不妨先看看本机是不是装了不止一个 Claude Code，十有八九问题就在这儿。

工具链：Obsidian + Claudian 插件 + Claude Code v2.1.119