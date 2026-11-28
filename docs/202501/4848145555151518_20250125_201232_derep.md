# 让 VSCode 学会写代码：三步接入 DeepSeek







想把手里那个普通的代码编辑器升级成随叫随到的智能帮手吗？下面这套流程会告诉你，怎样把 DeepSeek 的模型能力接进 VSCode，让它帮你补功能、改逻辑。步骤不多，跟着做就行，没写过几行代码的人同样能跑通。

![](img/d67141be832d42ba62fcf10eba055f19.png)

## 第一步：拿到 DeepSeek 账号和密钥

先打开[ DeepSeek 官网](https://www.deepseek.com/)，把账号注册好。流程很轻量，填几项基础信息即可。目前新账号会附赠 10 元额度，拿来试水完全够用，等确认顺手了再考虑掏钱。

[https://www.deepseek.com/](https://www.deepseek.com)

![](img/58489f5adec36bf0fb930c7d92201b66.png)

登录之后找到“API Keys”这一栏，新建一个密钥。生成出来的字符串请立刻复制保存，后面在 VSCode 里还要用到它。

![](img/eb174bb9d8bad26b10d26560ba93a25a.png)

## 第二步：把编辑器准备好

接着要请出我们的主力工具——Visual Studio Code，大家习惯叫它 VSCode。它体积不大，本事却不小，语言支持面广，插件生态也热闹，算是程序员工具箱里的多面手。按你的系统挑对应的安装方式就行。

我这边是 Mac，最终选了 VSCodium，一个剥离了微软元素的 VSCode 分支，更偏向自由与开源。一行命令搞定：

brew install --cask vscodium

[https://github.com/VSCodium/vscodium](https://github.com/VSCodium/vscodium)

换成 Windows 或 Linux 的朋友，去[ Visual Studio Code 官网](https://code.visualstudio.com/)挑合适的安装包即可。

[https://code.visualstudio.com/](https://code.visualstudio.com/) 

## 第三步：把 Cline 插件装上

还差最后一块拼图——Cline。这是 VSCode 的扩展之一，装上它，编辑器就能直接联络 DeepSeek 的接口，AI 辅助编码随即生效。

![](img/a260407e6208db137a8e448b2345244c.png)

装好之后，侧边栏会多出一个图标。点开它，在“API Provider”里选中“DeepSeek”，再把先前存下的密钥填进去，配置就齐活了。

![](img/d46116f07f668f30942b52170822e0bb.png)

至于给旧代码添新功能实测下来效果如何，我另写了一篇完整记录，有兴趣可以看看：[https://tcnsnwj3d31i.feishu.cn/wiki/Kgpkwp2Q7ihZmbk6QaLcMJ4bnAc](https://tcnsnwj3d31i.feishu.cn/wiki/Kgpkwp2Q7ihZmbk6QaLcMJ4bnAc)