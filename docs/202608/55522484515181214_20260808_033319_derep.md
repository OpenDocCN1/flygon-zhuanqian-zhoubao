# 367篇飞书文档搬进Obsidian，WorkBuddy三步跑通（附全流程）







我是XXX。这段时间 Obsidian 配 WorkBuddy 用得挺顺手，这次打算把飞书里的一个知识库空间**整体平移**到本机的 Obsidian——一共 **367 篇文档**，靠人手动一篇篇复制，估计得干到崩溃。

好在飞书、WorkBuddy、Obsidian 三者串起来能**全自动**完成，几分钟的事。干脆把过程整理成教程，分享给同样有需求的朋友。

流程拆开看只有 3 步

1.把 workbuddy 装上

2.把 obs 装上

3.让 obs、workbuddy 与飞书三方打通

下面逐步展开实操细节。

## **先拿到 workbuddy 的安装包**

浏览器里输入 **WorkBuddy 官网**地址：[https://www.workbuddy.cn/](https://www.workbuddy.cn)

首页加载完后，把光标移到「**下载 WorkBuddy**」上，页面会自行判断你用的是 Windows 还是 Mac，选对应那一版下载就行。

![](img/5906d862616c6ea132a339971be3ab91.png)

有三个细节**别忽略**：

1.体积在 **200-300 MB** 上下，连 Wi-Fi 会舒服很多


3.万一被安全策略拦下来，选「**保留**」

![](img/f0470533c083700d530ef3cea1ba7b59.png)

## **把安装包跑起来**

**用 Windows 的**：直接双击 .exe 文件。

![](img/a3bccf961975c4f8119b77167579997f.png)

![](img/0eea84a12415a98160ad07d589899688.png)

**用 Mac 的**：双击 .dmg，再把 WorkBuddy 拖到「**应用程序**」里。

碰上报错可以这样处理：

\-Windows 弹出「无法识别的应用」：选「**仍要运行**」

\-Mac 提示打不开：进「**系统设置 → 隐私与安全性**」，点「仍要打开」

## **走一遍安装向导（这里用 Windows 演示）**

1.双击安装包，**把安装程序拉起来**；

![](img/a3bccf961975c4f8119b77167579997f.png)

2.把「**我同意此协议**」勾上，继续；

![](img/0eea84a12415a98160ad07d589899688.png)

3.挑一个**安装目录**（不改的话直接用默认值也行），继续；

![](img/834f07e503099238d0265ca996f85255.png)

4.看一眼**开始菜单文件夹**的设置，继续；

![](img/4f4665e6adc37b7407e1eb69362ad949.png)

5.「**创建桌面快捷方式**」这一项推荐勾上，继续；

![](img/22e46912a8f30c1d857c9e28c153b799.png)

6.参数都对得上就点**安装**；

![](img/dba8ab1e3f7df1434f6f6810b6435d64.png)

7.进度条走完后点**完成**，向导自动关闭。

![](img/f5af86860b540865b92ae1c068a440e8.png)

## **拿🛰️扫码进去**


![](img/b77e903137fb38c45c49adce8ad0c70c.png)

界面变成这样，说明**登进去了**：

![](img/c305b0823f9e22d35cd724d5dd48ad41.png)

要是显示的是英文，或者想把字体换成中文，点左下角的**头像 → 语言**切换一下。

![](img/900c0d8eb87997758bfdc0b1833d0f9d.png)

![](img/4c9beefadcb07f6dcad9b15119d49b44.png)

## **接着进入第二步，装 obs，同样以 Windows 为例。**

**把安装包下下来**

1.浏览器打开 **obsidian.md**

2.点顶部那排导航里的「**Download**」

3.在页面上找到「**Windows**」对应的安装文件

4.开始下载，文件名形如 Obsidian-Setup-x.x.x.exe（体积约 **100MB**）

![](img/4831e1feeb6ba19f6673dfc31c3612ed.png)

**把软件装上**

1.双击刚下好的 .exe

2.要是出现「Windows 保护您的电脑」，点「**仍要运行**」

3.等安装程序起来，看到**欢迎页**后点「Next」

4.选好**安装目录**（通常保持默认就好），点「Next」

5.点「**Install**」，安装正式开始

6.结束后点「**Finish**」

## **建一个属于你的库（****Vault****）**

在 Obsidian 里，**Vault** 是最关键的一个设定——说到底它就是一个本地目录，你的笔记、配置、插件、附件全都归它管。

刚装好第一次启动，有可能直接落到默认的**临时标签页**里。

真进了临时标签页，点页面左上角那个按钮，看图。

![](img/cb5786109283e270ad5cea04ffcb479f.png)

![](img/62ecc874806d9d482cacc69fb53fe02d.png)

然后选「**管理仓库**」

![](img/b704ebc4cc3f83e621258bf1a6479e80.png)

给**仓库起个名**，再定好它**放在哪儿**。

![](img/be8934a62901006c852f7c930f03657c.png)

**真正的最后一环来了**，把飞书、WorkBuddy 和 Obsidian 三方接起来，实现**全自动**。

## **开工前得备齐这些**

1.一台装了 **Node.js** 的机器（飞书官方 CLI 要在上面跑）

2.本机的 **Obsidian** 已装好并且开着（后面要用到它的命令行通道，有截图）

3.一个飞书账号，外加**开放平台**的使用资格（不花钱）

## **把飞书 ****CLI**** 装上**

飞书官方提供了命令行工具，没必要在本机折腾，让 WorkBuddy **替你装**最省事，把这句话丢给它：

帮我安装飞书 CLI：https://open.feishu.cn/document/no\_class/mcp-archive/feishu-cli-installation-guide.md

## ![](img/b210ccde9419a2f7893538bd43d256ae.png)

## **建飞书应用并把权限授出去**

装的过程里会引导你去创建一个飞书应用并完成授权，界面如下：

![](img/cc7db499d4497f0c52d7865e7a3221dc.png)

顺着链接过去，在飞书开放平台随便起个应用名、挑张头像，提交即可。走完这一步会拿到一个 **AppID**（形如 cli\_xxxx），机器人的身份就有了。

![](img/16959fdd537271200ac1f51ecee2a509.png)

![](img/4ad2393761d01bd41fecaea5b9efadfc.png)

授权做完，跟 WorkBuddy 回一句「**已授权**」或者「**已完成**」


![](img/a62396ece883ceb6dc27556cd250d2ad.png)

## **装上 Obsidian Skills，把本地 Obsidian 接进来**

先在 WorkBuddy 里把 **Obsidian Skills** 装好，输入这段内容：

帮我安装一下 Obsidian Skills，安装地址：https://github.com/kepano/obsidian-skills/tree/main/skills

装好之后它会给出这样的反馈：

![](img/f748050b21bd032ef514737ea7c8074e.png)

顺带说一句，Obsidian 本身就带**命令行接口**，条件只有一个：本机的 Obsidian 处于运行状态，并且这一项已经打开。没开的话到下面这个位置开一下。

![](img/8372ad0a401f7ed4af1f75b13dad7449.png)

## **正式开干**

前期准备全部就绪，直接对 WorkBuddy 下指令：

把我飞书中知识库的内容全部转移到 Obsidian 中，所有的文章放在我的 Obsidian 中我单独建立的飞书文档路径下D:\\ObsidianVaults\\MyVault\\03.参考资料库，可以单独创建个文件夹

这句话完全可以换成你自己的说法，说完它就**自动跑起来了**，几分钟后整批内容就落地了。

![](img/34765266288d12129ca4d2a2a961c921.png)