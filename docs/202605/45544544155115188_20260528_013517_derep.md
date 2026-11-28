# Codex 接 DeepSeek：Windows 上得手动配置

在 Windows 里装好 Codex Desktop 后，它默认只会连向 OpenAI 的服务，想直接使用它家模型，就得先过充值和访问这一关。如果换成国内模型，也不是开箱即用；不做额外处理，两边很难正常通信。

![](img/87b2be191e7a2ed1b00f53d42c6143d1.png)

如今网上能找到不少方案，常见做法是通过 CCX 和 CC Switch，把 Codex 的协议转接到国内模型厂商。不过我亲自试下来发现，这类工具更新节奏很快，教程里的步骤时常会变，完全照着做反而容易卡住。下面记录一下我部署时遇到的情况。

## 先部署 CCX

到官方仓库获取最新版本，我这里展示的是当时使用的版本。

[https://github.com/BenedictKing/ccx](https://github.com/BenedictKing/ccx)

![](img/58241bd12901bea1c4c737f8cd1edfb1.png)

配置时重点看这几项：

1. 先进入 Codex 区域，创建一条新渠道。
2. 编辑渠道时，服务类型这一项只能挑 OpenAI Chat。我先前误勾了 Responses (Codex)，结果后续始终连不通。
3. 把“规范化非常见 Chat rules”勾选上。

![](img/f84607b6df07121de3a5f70bead7724b.png)

![](img/b577fa6505cf429632a99681f2a29cad.png)

随后进入网关监控页，启动服务。

再到环境参数里找到端口和 PROXY_ACCESS_KEY，这两个信息后面要交给 CC Switch 使用。

![](img/28b278ccfcd17a8b2980a6192cc827a6.png)

![](img/3e4bb3ed45ee988b5105f660ab7ad228.png)

## 再部署 CC Switch

项目地址如下：

[https://github.com/farion1231/cc-switch](https://github.com/farion1231/cc-switch)

从官方页面取得并安装 CC Switch。

![](img/a65fa160dd462fbfcbc436a91e87bc49.png)

同样进入 Codex 区域，新增一个供应商，这里选择 DeepSeek。需要填写的 API Key 与请求地址，来自上一步 CCX 提供的信息。

![](img/f0746f8863c525d26379420234939530.png)

![](img/c04ad2dff7eeaff9bed4dda9492fd059.png)

## 选读：Claude Code 更省事

如果使用的是 Claude Code，配置会轻松不少。先安装 Node.js，然后在 CMD 中执行下面的命令即可，不需要额外网络手段。

npm install -g @anthropic-ai/claude-code@latest

Claude Code 这边只需要配置 CC Switch，比 Codex 简单很多，不用再通过 CCX 做协议转换。

![](img/6b23a27626aeb14026e346ad5740c5ad.png)

![](img/0ce98a0f9f93d9256d30aab08a8119d7.png)

![](img/ed2707d69b5424bc4ac8bde5b8e55e55.png)

## 顺手测个生成效果

我让它写一个街头霸王风格的经典游戏，并要求画质达到顶级精美水准。

返回结果如下：

![](img/1f20e0f8acf5726046ffa83b8a023995.png)

接着拿到 Chrome 浏览器里试跑：

![](img/28f3d45519aeddff17e5d15319674797.png)

![](img/04b1fa672f702d4fe74c64a7292e126f.png)