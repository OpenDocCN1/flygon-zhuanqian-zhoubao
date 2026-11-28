# Obsidian 接入 Codex：5 个坑一次讲清

> 文/竹清风（Junsen）  
> 2026-06-08 22:42:29  
> 原帖：https://wx.zsxq.com/dweb2/index/topic_detail/82255284218518582

最近，Claudian 在 Obsidian 用户里的讨论热度明显上升，后台不少人问：Codex 通道到底怎么接？我以前只启用 Claude 通道，Codex 一直处在灰置状态。前些天突然想试试把它打通，结果花了一整天，连续踩进 5 个坑。不过跑通之后确实舒服：文字类任务交给 Claude，代码类任务交给 Codex，两条通道互不干扰。

![](img/f149152b41b6e463e5cdc898c91c0d36.png)

既然路已经踩过，干脆整理成一份可复现的路线，给后面的人省点时间。照做即可。

开始之前，需要准备：

1. Windows 环境（Mac 思路相同，替换路径）
2. Node.js 18 或更高，并安装 npm
3. Obsidian 已装 Claudian，版本至少 2.0.1
4. 一个能支持 Codex 的中转站 API Key

对国内用户来说，直连 OpenAI 不现实，中转站几乎是唯一可选项。我使用的是问问（wenwen-ai）；如果你换别家，只需要同步替换地址和 Key。

## C 盘告急：先把 npm 全局目录搬走

Codex CLI 通过 npm 全局安装。问题来了：npm 默认把全局包放在 C 盘，而我的 C 盘早已飘红，不能再往里塞几百 MB 的东西。

第一步，创建新目录：

```powershell
mkdir D:\npm-global
```

第二步，修改 npm 的全局安装前缀：

```powershell
npm config set prefix "D:\\npm-global"
```

Windows 下要注意：npm config 中反斜杠可能被解释成转义字符，所以写成双反斜杠更保险。

第三步，检查是否修改成功：

```powershell
npm config get prefix
# D:\\npm-global
```

![](img/3b0c410930512cc7d36831b6f9f8b056.png)

然后，把新目录加入用户 PATH：

```powershell
$oldPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
if ($oldPath -notlike '*D:\\npm-global*') {
    [Environment]::SetEnvironmentVariable('PATH', "D:\\npm-global;$oldPath", 'User')
}
```

这套操作只是追加新路径，不会删除 C 盘原有内容，旧的全局包仍然可用。若旧路径下还装过其他工具，例如飞书 CLI，可以重新安装：

```powershell
npm install -g @larksuite/cli
```

## Codex 安装很简单，真正的问题在后面

安装命令只有一行：

```powershell
npm install -g @openai/codex
```

等待下载结束后，用下面的命令确认：

```powershell
codex --version
# codex-cli 0.137.0
```

![](img/fd3f9aeb80b51f6da457a7c58e1948f5.png)

看到版本号，代表安装成功。但先别急着继续，这里埋了一个会爆炸的问题：npm 全局安装会生成 `codex`、`codex.cmd`、`codex.ps1` 三个入口，它们接下来都不能直接拿来用。

## 5 个坑全记录

Claudian 里的 Codex 配置，看起来只是填字段，实际每个字段都可能是陷阱。

![](img/5c14855322727641790345a123d7c3de.png)

### 坑一：改错文件

我最初打开的是 `.obsidian/plugins/claudian/data.json`。看到 JSON 内容，我下意识觉得 AI 通道配置就在这里。结果完全不是。

该文件主要保存 `tabManagerState`，也就是标签页布局，和模型通道无关。

正确的配置文件是：

```text
.claudian/claudian-settings.json
```

里面 `providerConfigs.codex` 才是 Codex 通道的关键。起初我在 `data.json` 中写了一大堆 `providerConfigs`，反复重启也没任何变化，问题根源就是改错了地方。

![](img/3fdbb669b53cbd97b5855a02f1f16966.png)

### 坑二：spawn EINVAL，.cmd 不能直接用

填好 Key 和地址，保存并重启 Obsidian。Codex 通道终于出现。我兴奋地发了一条消息，结果收到：

```text
Error: spawn EINVAL
```

![](img/6277e541cb303fa153e6bd98206f0ffe.png)

查了很久才发现，Claudian 底层通过 Node.js 的 `child_process.spawn()` 拉起 Codex CLI。Windows 中该选项默认 `shell: false`，会直接调用 `CreateProcess`。这个系统接口不接受 `.cmd` 和 `.bat`，只认 `.exe`。

npm 生成的 `codex.cmd` 本质只是批处理壳，内容大致为：

```bat
node "D:\npm-global\node_modules\@openai\codex\bin\codex.js" %*
```

终端里能运行，是因为 `cmd.exe` 会解析批处理；但 `spawn()` 不经过终端，所以失败。

真正可用的是包内自带的 Windows 原生程序，路径如下：

```text
D:\npm-global\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe
```

这是约 247MB 的 Rust 编译原生二进制，才是能启动的版本。

![](img/f1c52ae7de95d0009d38bde8287fd8db.png)

可以这样确认：

```powershell
"D:\npm-global\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe" --version
# codex-cli 0.137.0
```

因此 `cliPath` 应指向 `.exe`，而不是 `codex.cmd`。更推荐的方案是：不手动填写 `cliPath`，把 `.exe` 所在目录加入 PATH，让 Claudian 自动找到 `codex.exe`。这样还能避免设置面板保存时覆盖手写值。

```powershell
$exeDir = "D:\npm-global\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin"
$oldPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
if ($oldPath -notlike "*$exeDir*") {
    [Environment]::SetEnvironmentVariable('PATH', "$exeDir;$oldPath", 'User')
}
```

### 坑三：设置面板覆盖手改配置

这是最阴的一处。明明已经写好 `cliPath`，但我进入 Claudian 设置面板切换了一次 `envSnippet` 并保存后，Codex 又开始报 `spawn EINVAL`。

原因在于设置面板保存时会重写整个 Codex 配置块，手写值会被默认值覆盖。于是 `cliPath` 留空才是稳妥选择：自动检测不写这个字段，也就不会被面板改掉。

![](img/f6c62579a76732b343999c61da8360f1.png)

### 坑四：API Key 分组选错

我申请了一个所谓 Codex 专用 Key，填进去后一直超时。为了判断问题，可以直接在终端请求中转站：

```bash
curl "https://你的中转站地址/v1/models" -H "Authorization: Bearer 你的Key"
```

如果返回的模型列表全是 Claude 系列，说明 Key 被分到了 Claude 特价分组，只挂了 Claude 模型通道。用这个 Key 调 Codex 模型时，后端会返回 `model_not_found`。

解决办法并不复杂：联系中转站管理员，把 Key 调整到 Codex 分组，或者在当前分组里增加 Codex 模型通道。

![](img/8aa1e6cc37a0263305e9d92905c78a11.png)

分组正确时，返回内容里应能看到类似条目：

```json
{"data":[{"id":"gpt-5.4","object":"model"},{"id":"gpt-5.5","object":"model"}]}
```

出现 `gpt-5.4` 和 `gpt-5.5`，才算方向正确。

### 坑五：Codex CLI 用 WebSocket 直连 OpenAI，国内走不通

前四个问题都处理后，通道能打开，终端测 Key 也正常，但消息依旧超时。这次不是中转站的问题，而是 Codex CLI 自身在连接官方地址。

可以用它自带的诊断命令：

```powershell
codex doctor
```

输出里出现了致命信息：

```text
⚠ websocket Responses WebSocket timed out
endpoint: wss://api.openai.com/v1/...
handshake timed out
✗ reachability one or more required provider endpoints are unreachable
```

![](img/9cdc26928e8e8f7d9cba640faa0e609a.png)

原因在于 v0.137.0 默认使用 `openai provider`，初始化会尝试通过 WebSocket 连接 `wss://api.openai.com`。这个地址在国内环境基本不可达。并且在这个版本里，单纯设置 `OPENAI_BASE_URL` 已经不够，它不会再把第三方端点从这个变量里读取。

必须正式注册 provider，也就是编辑：

```text
C:\Users\<用户名>\.codex\config.toml
```

内容如下：

```toml
model_provider = "wenwen"
model = "gpt-5.4"

[marketplaces.openai-bundled]
# ...... 保留原有内容 ......

[model_providers.wenwen]
name = "问问中转站"
base_url = "https://breakout.wenwen-ai.com/v1"
env_key = "WENWEN_API_KEY"
wire_api = "responses"
requires_openai_auth = false
```

这里有三个关键细节：

1. `model_provider` 与 `model` 必须写在文件最顶部，也就是所有 `[section]` 之前。否则 TOML 解析器会把它们归到上一个 section 下，导致配置无效。

![](img/beb24028ff5a8069ead05a6f705b84a5.png)

2. `wire_api` 需要写成 `"responses"`。v0.137.0 已不再支持 `"chat"` 模式，只会走 `/v1/responses`。好在问问中转站支持该端点，实测可用。

3. `env_key` 可自定义，这里写的是 `WENWEN_API_KEY`，那么环境变量名也必须一致，不能再沿用 `OPENAI_API_KEY`。

随后更新 Claudian 的 Codex 环境变量，在 `claudian-settings.json` 的 `providerConfigs.codex.environmentVariables` 中写：

```text
WENWEN_API_KEY=sk-你的Codex专用Key
CODEX_SANDBOX=workspace-write
```

不再需要 `OPENAI_BASE_URL` 和 `OPENAI_MODEL`，这些职责已由 `config.toml` 接管。

## 直接抄配置

### `~/.codex/config.toml`（节选，放文件最开头）

```toml
model_provider = "wenwen"
model = "gpt-5.4"

# ...... 原有内容保持不动 ......

[model_providers.wenwen]
name = "问问中转站"
base_url = "https://breakout.wenwen-ai.com/v1"
env_key = "WENWEN_API_KEY"
wire_api = "responses"
requires_openai_auth = false
```

### `.claudian/claudian-settings.json` 中 `providerConfigs.codex`

```json
"codex": {
  "enabled": true,
  "safeMode": "workspace-write",
  "cliPath": "",
  "reasoningSummary": "detailed",
  "environmentVariables": "WENWEN_API_KEY=sk-你的Key\nCODEX_SANDBOX=workspace-write",
  "installationMethodsByHost": {
    "Junsen": "native-windows"
  }
}
```

![](img/42dff8057936b7dbcc48b08f0d2d3603.png)

## 配好之后，这样开始用

1. 重启 Obsidian。
2. 在 Claudian 面板点「+」新建标签页。
3. 打开模型下拉框，向下找到 Codex 分组。
4. 选中目标模型，标签页会自动切到 Codex 通道。
5. 开始使用。

![](img/44bc9b5ae5fdbf72d83f786a904b19c2.png)

文字任务交给 Claude，代码任务交给 Codex。双通道轮换，体验确实更顺。

![](img/9de3967359c4452a1f357fad02128500.png)

## 写在最后

5 个坑，一整天。从最初改错配置文件，到 `.cmd` 无法被 `spawn`，再到设置面板覆盖手写值、API Key 分错组，最后又发现 v0.137.0 依赖 WebSocket 连接 OpenAI，国内必须用 `config.toml` 正式注册第三方 provider。

说实话，真正连通的瞬间并没有预想中的兴奋。我只是平静地看它返回第一个 “Hi”，心里冒出一句：终于。

对 Claudian 而言，Codex 通道并非必备，Claude 通道本身已经足够好用。但多一条通道，就多一个完全不同的 Agent，也多一种可能。

有时候折腾这些，也不完全为了效率，只是想知道它究竟能不能跑起来。现在，答案有了。

![](img/64a198f0496226bf5586737ddf30c928.png)

以上。如果你也在折腾 Claudian 的 Codex 通道，希望这份记录能让你少绕几圈。若觉得有帮助，也可以转给正在折腾的朋友。

我们下次见。