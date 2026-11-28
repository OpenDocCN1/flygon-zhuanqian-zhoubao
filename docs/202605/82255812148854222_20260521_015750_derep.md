# 2026 Hermes Agent 安装全流程

> 作者｜郭奕  
> 发布时间｜2026-05-21 01:57:50  
> 原文链接｜https://wx.zsxq.com/dweb2/index/topic_detail/82255812148854222

你好，我是XXX。这篇会把 Hermes 的安装过程拆到每一步都能照着做，新手也能完成部署。这也是我写的第一篇教学文章；如果它帮到了你，希望可以收到一个免费的赞。之后我还会继续分享更细致的手把手内容，提前谢谢大家。

# WSL 中安装 Hermes：先准备两项工具

## 一、Git 工具：比系统自带终端更适合新手

正式安装 Hermes 前，需要提前准备两个工具。第一个是 Git。相比 Windows 自带的 CMD、PowerShell，Git Bash 对新手更友好。

相关文件可到飞书获取：
https://my.feishu.cn/wiki/PWn6wuFpKiSf0OkDWd9cFOM1n5f?from=from_copylink

Git 官方下载页面：
https://git-scm.com/install/windows

#### 1.1 Git 安装流程

这里重复提醒：重点看前三个环节，后面持续点击“下一步”即可。

环节 1：打开已下载好的 Git 安装包。
![](img/bcc916a648d36b68a5c404f5d376ea7e.png)

环节 2：选择安装路径。新手不建议修改，实际占用空间不大。
![](img/ed15b25b102ebbac22d499fc2380ff95.png)

环节 3：进入选项页面。若想创建桌面图标，可勾选第一项；其他选项保持默认，然后继续。
![](img/033e8b26218474e823191f3252f445ac.png)

从这一步之后，基本可以连续点击 Next。为了方便纯新手，下面把中间省略的细节补上。

环节 4：继续点击 Next。
![](img/8dbc26e8d250466cf8a5cdcaa90fe716.png)

环节 5：默认文本编辑器是 Vim，无需处理，继续下一步。
![](img/441ddb52225067dc2c25fb9eb92ee0bb.png)

环节 6：默认仓库分支设置暂时用不到，继续。
![](img/2ede52d06c9ff1c3c896fadd1e83dac2.png)

环节 7：将 Git 加入环境变量。看不懂也没关系，直接继续。
![](img/0b82678f6fa88ce93aaabdddf5966748.png)

环节 8：保持默认选项，继续。
![](img/0ddef827b222bce1aad17113adb1dc4e.png)

环节 9：继续 Next。
![](img/cb37797dd55965d2912bd35feef1f23f.png)

环节 10：继续下一步。
![](img/262bc91ae43bf36e72873ba1b1f5a2df.png)

环节 11：选择 Git 自带窗口，继续。
![](img/8d63b5669ad6047b0627f8bc867053a7.png)

环节 12：该选项与当前安装关系不大，继续。
![](img/b70efd25f397fc9ca1d0520ec2d2925d.png)

环节 13：继续下一步。
![](img/10390122520170d4a4d7d97abc649506.png)

终于来到安装阶段，点击 install。
![](img/ba402751ed567a0722551766b8507bf6.png)

耐心等待安装完成。建议取消勾选启动网页的选项，避免弹出浏览器；随后点击 Finish。
![](img/715ce38c7781bc499dd220db4a7d4e85.png)

## 二、WSL（官方推荐）：让 Windows 运行 Linux

Hermes 早期只支持 Linux。WSL 是微软官方提供的虚拟化工具，可以在 Windows 中安装并运行 Linux。近期版本的 Hermes 已经支持直接安装在 Windows 上，后续我也会单独整理 Windows 安装教程。

安装前必须确认：Windows 版本不能低于 Win 10；系统不能是精简版；要能正常开启 Windows 更新。否则 WSL 可能无法安装，这个坑我已经踩过，大家尽量避开。

#### 2.1 WSL 安装流程

环节 1：在开始菜单搜索“Git”，右键选择“以管理员身份运行”Git Bash。
![](img/1ed61a2484fceeae511a106bba88412f.png)

环节 2：在窗口中输入 wsl --install。注意中间空格，install 前是两个短横线；输入后按回车。
![](img/2e06c81f7e2903aab258eccb14b5f7ce.png)

执行后通常会出现两种情况。

第一种：屏幕出现大量文字。
![](img/4bea27c3521c68ada737c48f872be191.png)
这说明当前 WSL 版本较旧，需要先升级。输入 wsl --update 并回车，同样注意空格与短横线。升级完成后，再次执行 wsl --install。

第二种：系统显示部署服务。等待部署完成后，重启电脑（务必重启）。
![](img/a2025ea63aab84704c2de1a936f3e955.png)

如果没有遇到以上两种情况，那么恭喜，可以继续安装 Linux。

环节 3：输入 wsl --install -d Ubuntu，该命令会安装最新的 Ubuntu。
![](img/d9190758ea3cf1d948755b339e026f18.png)
若出现报错，多尝试几次即可，多数情况与网络不稳定有关。

环节 4：设置账号和密码。
![](img/e52a92d27d0d80e93eac228d7be23862.png)
需要注意：Linux 出于安全考虑，不会显示输入中的密码。看起来像键盘失灵，其实正常，输入完成后直接回车。
![](img/32dd8f4d5252489833be6a88a1b135e8.png)
![](img/1e8d16f4f6c0552aef4cb6a2e08c8c1b.png)

到这里，WSL 和 Ubuntu 已安装成功，可以正式开始安装 Hermes。
![](img/545085a2a85f65d0fae260564f377af3.png)

如果遇到本教程之外的问题，可参考微软官方 WSL 教程：
https://learn.microsoft.com/zh-cn/windows/wsl/install

#### 2.2 正式安装 Hermes

安装 Hermes 前，需要确认自己已经进入 Ubuntu。可在 Git Bash 中输入 wsl -d Ubuntu，同样注意空格与短横线。
![](img/679ae88163bae8d4484a2ef3730e0d3a.png)

建议先执行以下命令，更新软件源并升级已安装软件，避免旧软件导致报错：
sudo apt update && sudo apt upgrade -y

前置准备完成后，进入安装环节。Hermes 有两种安装方式，优先推荐国内镜像。

国内镜像（推荐）：
curl -fsSL https://res1.hermesagent.org.cn/install.sh | bash

官方源（网络不佳时可能较慢）：
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

我实测两种方式都能安装，也不需要额外配置网络。我测试时使用了官方源，其实两个来源都可以。把命令复制到 Ubuntu 中，按回车等待安装。
![](img/8c66036892673a18258aa5a1cfc4a9dc.png)

安装期间，如果询问是否安装 ffmpeg，输入 y 后回车。
![](img/990779ee45a01a8c3c0fed631940c885.png)

接着会要求输入密码。Linux 默认不会显示密码，输入完成后直接回车。
![](img/3a0d54ed94f27c439af0bdb6de94b3e8.png)

如果提示某些依赖安装失败，并要求手动安装两个依赖，不用紧张，这不会妨碍 Hermes 正常安装，耐心等待即可。
![](img/a3f9764e9aeb099ec362c3aaa4f49ba0.png)

看到成功提示，说明 Hermes 已安装完成。此时会打开快速安装向导，这里先不做配置。
![](img/73b59eab28cfd3bc7336bb9665cdceb0.png)

按 Ctrl + C，必要时多按几次，退出配置界面。然后输入 source ~/.bashrc，重新加载环境。
![](img/f19f06934831a4d866d47ea2aa64c414.png)

最后输入 hermes 并回车。
![](img/1c681d5a556877e56fef6c0fccff1b56.png)

随后你会看到一个可交互的 Hermes。
![](img/f945a3aeba60e080bd32d26205fdf13d.png)

## 收尾提醒

这篇内容已经尽量写得细致，但仍无法覆盖所有安装问题。如果你遇到其他情况，欢迎留言讨论。无论做什么项目，环境配置往往最耗时间。感谢你能读到最后，祝你顺利把“小马”养起来。

我是XXX，一个热爱探索、喜欢折腾的 AI 斜杠青年。下期会讲如何接入🛰️和 deepseek，让你的小马真正动起来。如果这篇教程对你有帮助，就点个赞吧。

先把这条安装命令贴进 Ubuntu 终端，再敲回车，剩下交给等待：

```bash
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
```

这次实测能顺利装好，也不用额外折腾网络设置（这里不展开）。我临时切到了官方源做验证，其实两种来源都能走通。

执行过程中，它会询问是否补上 ffmpeg。直接键入 y，再回车。

接着要求输入密码。Linux 终端通常不会把密码显示出来，所以放心敲完回车即可。

中途若出现提示，说有两个依赖需要手动处理，别慌。这并不会挡住 Hermes 的安装流程，继续等就行。

当看到成功提示出现时，说明 Hermes 已经装好了。此时会跳出一个引导配置页面，我们先跳过它。

连续按几次 Ctrl + C，把向导退出。然后执行：

```bash
source ~/.bashrc
```

让环境变量重新生效。最后再输入：

```bash
hermes
```

回车后，界面里就会出现那个看起来很鲜活的 Hermes。看到对应页面，就代表整个安装已经完成。

最后说几句。这篇记录已经尽量写细，但环境安装总有意料之外的情况，遇到别的问题可以评论区聊。折腾项目时，环境往往最磨人。感谢看到这里的你，祝你快乐养马。我是XXX，一个喜欢折腾、也爱探索的 AI 斜杠青年。下一篇会聊怎么把🛰️和 deepseek 接进来，让小马真正动起来。如果这篇对你有帮助，点个赞吧。