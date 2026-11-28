# Windows装Claude Code，手把手教程+免费100刀API

大家好，我是XXX。

本期要跟大家聊聊怎么在Windows电脑里把Claude Code跑起来。我是边安装边记录的，中间遇到不少坑，现在全部整理出来供你参考。文章最后，还会分享一种可以白嫖100美元Claude API额度的渠道。

## 1. 安装WSL

Claude Code目前无法在Windows原生环境直接运行，必须借助WSL（Windows Subsystem for Linux）在Windows内部跑Linux环境。

WSL是微软官方推出的兼容层，让你在Windows上直接运行Linux系统，不用装虚拟机，也不用分双系统。它提供完整的Linux命令行体验，绝大多数Linux应用（Python、Node.js、GCC等）都能正常使用。

### 获取WSL

以管理员身份打开命令行窗口。

![](img/a7a3514ed5c1c37110a1bd8cf76f67b0.png)

执行下面这条命令，会自动帮你装好WSL 2，并默认安装Ubuntu发行版：

> wsl --install

![](img/97c59bd8d49c24e9dcc97dce3f0dac91.png)

你会看到系统先下载“适用于Linux的Windows子系统”，接着可能提示因为缺少必要组件而无法启动。遇到这种情况，先重启电脑，再运行一次 `wsl --install` 即可。

安装完成后，系统会让你设置用户名和密码。用户名必须用小写字母；输入密码时屏幕不会显示任何字符，这是正常现象。

到此，你的Windows就已经装好了Linux环境。

## 2. 更改WSL安装位置

WSL默认安装在C盘，而C盘空间通常比较紧张，所以建议把它移到D盘等其他盘符。如果你C盘空间充足，也可以直接跳过本节，进入下一步。

### 2.1 导出WSL

导出前，先在目标盘创建一个文件夹，比如我在D盘新建了一个叫wsl的目录。

运行命令：

> wsl --export Ubuntu D:\wsl\wsl-ubuntu24.04.tar

![](img/d090728fa22f6eb43b2ead0d71c1b4b4.png)

### 2.2 注销现有的WSL发行版

运行命令：

> wsl --unregister Ubuntu

![](img/50bf6ad49d44e8dfbd30bfd5b831a6e9.png)

### 2.3 在新目录导入Ubuntu

运行命令：

> wsl --import Ubuntu D:\wsl\wsl-ubuntu24.04 D:\wsl\wsl-ubuntu24.04.tar

![](img/e87f4ea026ee016e6ab96e8f4f295ee5.png)

这样，WSL就成功迁移到了D盘。

## 3. 安装Node.js

Claude Code要求Node.js版本在18或以上。

![](img/7ea46fc059ead4c425c680bcb0ad2fef.png)

接下来进入WSL里安装Node.js环境。

### 3.1 升级Ubuntu

先打开Ubuntu终端。

![](img/596f3c48e7bce5e635c0020398f7812b.png)

依次执行：

> sudo apt update

>

> sudo apt upgrade

系统会要求你输入密码。

![](img/53748e812fd3b297158b16f99369c047.png)

出现提示时输入Y继续下载。

![](img/52382297e158c37500a9248c72397836.png)

### 3.2 下载Node.js

更新完成后，安装Node.js和npm：

> sudo apt install nodejs npm

过程中如果出现询问，输入Y继续。安装结束后，执行：

> node --version

>

> npm --version

如果能正常显示版本号，就说明安装成功了。

![](img/cb20cc8b5fc53c50701e3617682c1262.png)

## 4. 下载Claude Code

现在正式安装Claude Code，这一步我踩过不少坑，下面把避坑指南都列出来。

打开Ubuntu，运行：

> npm install -g @anthropic-ai/claude-code

### 4.1 解决npm权限问题

安装时很可能先遇到权限报错。

![](img/a618c202d8856c1fb91355dc1657df6e.png)

遇到这类问题，可以用AI帮忙排查。参照下面的步骤处理即可：

> 1. mkdir ~/.npm-global

>

> 2. npm config set prefix '~/.npm-global'

>

> 3. export PATH=~/.npm-global/bin:$PATH

>

> 4. source ~/.bashrc # 或 source ~/.zshrc

完成后，再次运行 `npm install -g @anthropic-ai/claude-code`。

![](img/6af05e3346bab97246bc3f94cd14490e.png)

![](img/fc6fecf8017bdf2a26f960c521e9a32d.png)

### 4.2 切换到淘宝镜像源

如果还是报错，大概率是网络原因，可以把npm镜像换成淘宝源：

> npm config set registry https://registry.npmmirror.com

再次运行安装命令：

> npm install -g @anthropic-ai/claude-code

这次应该能顺利安装成功。

![](img/6dfe4dbdabf5c5db74e7504ae858349f.png)

## 5. 启动Claude Code

新建一个文件夹，然后在里面输入 `wsl` 进入Linux环境。

![](img/2b87e9417da9b494f17ff74873e7fd3e.png)

接着输入 `claude`，选择信任该文件，就能进入Claude Code了。

![](img/3eb99ef42e23136f0b0cf6ab1d1e6a8d.png)

不过，如果终端提示“Claude is not a command”，说明npm全局安装路径没有正确加到Linux的PATH环境变量里。我之前也为此折腾了很久，下面直接给出解决办法。

### 5.1 修复环境变量

1. 查找npm的全局安装路径：

> npm config get prefix

![](img/72207037c9752ef49d9e29644fc61b63.png)

假设输出是 `/home/lixiang/.npm-global`，记住这个路径，其他内容不用管。

2. 将该目录加入PATH：

编辑bash配置文件：

> nano ~/.bashrc

在文件末尾加上：

> export PATH="$HOME/.npm-global/bin:$PATH"

![](img/294248c3ea325a794eeb21067aa74cc3.png)

保存并退出：按 `Ctrl+O`，回车确认，再按 `Ctrl+X` 退出编辑器。

这里要注意：`.npm-global` 部分要替换成你前一步 `npm config get prefix` 输出的内容，但不要带前面的 `/home/lixiang`，只保留 `.npm-global` 即可。因为 `$HOME` 是系统环境变量，指向当前用户的家目录，这样在不同系统或不同用户下都能正确适配。

3. 让配置生效：

> source ~/.bashrc

到这里，环境变量问题就解决了。

再次输入 `claude`，就能成功启动Claude Code了。

## 6. 免费领100美元Claude API方案

国内用户注册Claude比较困难，容易面临封号风险。因此市面上出现了不少API中转服务，我这里推荐一个注册即送100美元额度的平台。

地址：https://anyrouter.top/register?aff=aflM

![](img/55f1a82532a83bcbf8511c30f89a8f35.png)

使用这个链接注册，你还能额外多拿到50美元。

![](img/e5becb80762ccee9e88f67c3a4317a92.png)

拿到API key后，在相关工具里配置好token，就能直接使用了。这种方式最大的好处是，你不需要自己解决🪜的问题。