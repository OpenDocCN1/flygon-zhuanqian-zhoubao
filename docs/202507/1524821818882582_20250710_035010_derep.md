# AI编程实战01｜Claude Code免费使用全教程



> 我是XXX 😄，专注AI编程与智能体实战，欢迎共建共进。

2025年，AI编程工具百花齐放，**Claude Code**的登场让市场格局出现了新变化。

最让我印象深刻的是，它带来的思维转变：不再是"**与AI协作编写代码**"，而是"**交由AI独立完成代码**"，这让你能更专注于核心问题❕

## 为什么建议你立刻试用Claude Code

用Cursor时，我习惯逐行审查、确认、修改、纠错，感觉就像在带一名实习生。

换到Claude Code后，体验完全不同——我只需要阐述需求，它就能交付高质量代码。

![](img/1bb53225fe434bae8e69af5db02518b8.png)

速度上，Claude Code非常出色。因为没有中间层，请求直接发往Claude服务器并立即返回，响应比Cursor快很多。

更重要的是，生成代码的水准很高。Cursor输出的代码经常需要大量改动，而Claude Code的结果几乎免修即可上线。它能准确把握意图，不会像Cursor那样产生冗余代码。

开始时，我担心在终端里操作会削弱对代码的掌控感。实际使用后发现，极简的界面反而帮我把注意力集中在真正重要的事情上——解决问题，而不是修饰界面👇

## 快速上手Claude Code

上手非常简单，目前还有**免费入口**🔗：**https://anyrouter.top/register?aff=IMIw**

用GitHub账号直接注册登录，然后按以下步骤即可开始：

### 1 安装 Node.js（已安装可跳过）

⚠️Node.js版本需18.0及以上

\# Ubuntu / Debian 用户

curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo bash -

sudo apt-get install -y nodejs

node --version

\# macOS 用户（本文以mac为例）

sudo xcode-select --install

/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

brew install node

node --version

![](img/a581917fc3db6b422260b127fdcce3fd.png)

### 2 安装 Claude Code

npm install -g @anthropic-ai/claude-code

claude --version

![](img/d3faf7d6f9073782bd0322ef6b4a4908.png)

### 3 开始使用

1️⃣ 获取凭证

获取 Auth Token：ANTHROPIC_AUTH_TOKEN：注册后在接口令牌页点击新建令牌即可（以sk-开头）

名称随意，配额建议设为不限，其余保持默认

![](img/c89a6ad75f31b230373463c24d282039.png)

2️⃣ 命令行使用

端点地址：ANTHROPIC_BASE_URL：**https://anyrouter.top**，与anyrouter官网一致

然后新建一个项目文件夹，在该目录下执行：

cd your-project-folder

export ANTHROPIC_AUTH_TOKEN=sk-...

export ANTHROPIC_BASE_URL=https://anyrouter.top

claude

运行后

挑选偏好主题并回车

确认安全协议并回车

采用默认终端设置并回车

授信当前工作路径并回车

用俄罗斯方块小游戏快速试水🚀

![](img/64c9721232f06fecfb85625107370fde.png)

**完整演示效果👇**

![](img/10f2f6eed6d2c51ed871b20320039745.png)

### 4 配置环境变量（推荐）

为了免去反复手动输入，建议把环境变量写入bash_profile与bashrc：

echo -e '\\n export ANTHROPIC_AUTH_TOKEN=sk-...' >> ~/.bash_profile

echo -e '\\n export ANTHROPIC_BASE_URL=https://anyrouter.top' >> ~/.bash_profile

echo -e '\\n export ANTHROPIC_AUTH_TOKEN=sk-...' >> ~/.bashrc

echo -e '\\n export ANTHROPIC_BASE_URL=https://anyrouter.top' >> ~/.bashrc

echo -e '\\n export ANTHROPIC_AUTH_TOKEN=sk-...' >> ~/.zshrc

echo -e '\\n export ANTHROPIC_BASE_URL=https://anyrouter.top' >> ~/.zshrc

重启终端之后，随即可用：

cd your-project-folder

claude

## 结语

从产品角度来看，Claude Code颠覆了我与AI的协作模式。

以前我负责检查，如今我负责下达指令。我设定目标，Claude Code负责落地，我只做最终把关。

若你常被Cursor打扰或束缚，建议试试Claude Code。它能重新定义你的AI编程体验，找回写代码的乐趣，**快收藏起来试一下！**