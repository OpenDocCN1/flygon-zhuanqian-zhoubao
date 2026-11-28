# 从零跑通 OpenClaw

假期前有点坐不住，刚好新一代 GML-5 上线，我顺手把接口接通，目标就是最近很热的 OpenClaw。下面按实际顺序整理部署过程，并补上 Windows/WSL 侧的关键点。

![](img/fe8f8bff404a94efdaefe894c76f3070.png)

## 运行前提
动手前先核对基础条件。

![](img/9641767c3914f3e6a99a956f8bc7aa5c.png)

**提醒**：正文以 Linux 为主；Windows 侧需先启用 WSL2。

## Windows 侧准备
在 Windows 中运行，需要先打开 **WSL 2**。

1. 先装好 WSL 2，可参考微软官方文档。

![](img/ced0ce9334e65b8cdbe07c4ab9206140.png)

2. 准备 Ubuntu，可在 Microsoft Store 选取 Ubuntu 24.04 一类发行版；也可用命令：  
`wsl --install Ubuntu`

3. 确认 Git 已就位，后续拉取项目会用到。

## 实操流程

### 先备好 Git
打开浏览器访问 Git 官网下载页，按 Windows 版本获取程序。

![](img/643a101b93f697a0ce34ee8a1cfe05d4.png)

### 用 NVM 管理 Node
为便于切换 Node 版本，建议引入 NVM。

1. 获取 NVM，两种方式任选其一：

- 优先国内镜像：通过 curl 拉取 Gitee 上 nvm-cn 的 install.sh，再交给 bash。
- 官方渠道：通过 curl 拉取 GitHub 上 nvm-sh 仓库 v0.39.1 的 install.sh，再交给 bash。

2. 让环境生效，并准备 Node 22：

`nvm install 22`  
`node -v`  
版本号落在 22 系列即可。

![](img/33c2d0eb97c0b8373b6a7853a66d5912.png)

### 落地 OpenClaw
环境齐备后，执行官方脚本即可。更省事的做法，是先把基础环境弄好，再交给 AI 工具代劳；我这次用的是 Trae。

官方脚本位于 openclaw.bot 的 install.sh 路径，可用 curl 的 fsSL 参数拉取后交给 bash。

**注意**：若下载中断，先排查网络，必要时设置代理。

部署过程中，终端会显示初始化信息，包括系统识别、Node 版本、Git 状态、进度和成功提示。

## 首次引导

部署结束后，将自动进入引导流程。

### 1. 先确认风险
界面会给出安全提示，说明该工具能读写文件并执行命令。

确认选项为 **Yes**。

![](img/13e517c3f07b8dd538145256a44805c6.png)

### 2. 起步模式
这里选 **QuickStart**（轻量起步）。

![](img/a2fddfe5e41d5bdbb21bb559eac2d731.png)

### 3. 指定模型来源
本篇以智谱 GML 为例。

选智谱对应项。

![](img/d39429d9cedd82c9f9b8726fb26909ae.png)

### 4. 完成鉴权
界面会给出授权链接和验证码；若提示，也需要填写 API 密钥。

![](img/61eaf626bcae344bc4e7ea6c7122db8e.png)

### 5. 模型、通道与技能
- 默认模型：保持当前。
- 消息渠道：先不接 Telegram、Discord、飞书等，暂时跳过。
- 技能：暂不启用，选否。

### 6. 运行形态
选“在终端界面中启动（推荐）”。

随后进入终端交互窗口。可先发 Hello 验证。想离开按 Ctrl+C，进程仍在后台。

若网页端报 1008，不用急。

![](img/c56bda57d5e3996352fdf4a8a0322ec2.png)

终端输出里会给出带令牌的链接，直接通过该链接打开。

![](img/6a2e6c2d8bdd8f17f6c7d6bc0324d861.png)

进入后即可在对话页做个性化设置。

## 运行查看与网页面板

### 查看运行情况
执行：

`openclaw status`

运行正常时，会看到包含面板地址、系统信息、网关情况等内容的信息表。

### 打开网页面板
该工具默认监听本机 `127.0.0.1` 的 `18789` 端口。

若运行在远端主机或 WSL 里，需要建立 SSH 端口转发：

1. 本地终端建立隧道：  
`ssh -N -L 18789:127.0.0.1:18789 用户名@服务器IP`

2. 浏览器访问：  
`http://127.0.0.1:18789/`

**获取面板地址**：若页面显示未授权，可在远端主机执行：

`clawdbot dashboard`

复制终端里带令牌的地址，再访问即可。

## 扩展：接入飞书
若希望把 OpenClaw 接到飞书：

1. 执行设置命令：  
`openclaw configure`

2. 选 **渠道** -> **飞书/Lark**。

![](img/a825d5bb85cc106ce385872be1d7f46a.png)

3. 按提示填入飞书开放平台的应用标识与密钥。

![](img/2dfe26f616a2f77b2686f73b4c1c94bb.png)

![](img/389ae54abdc38a1f4c202dc61ff97585.png)

![](img/2e0ec9f07cf23489cfaae1821bf6f002.png)

4. 先进入飞书开放平台，在后台新建企业自建应用。

![](img/942833ccefb8b9cd0f53564cb325acfc.png)

![](img/dade3a2537c29fb33824e9848eaa4efe.png)

给应用取个名称。

![](img/410a105920c46718a207e247260bb66d.png)

接着设置权限。

![](img/db1e5a1ca4607953dff0d5f1306b20a6.png)

把权限清单替换为所需内容，涵盖通讯录基础只读、群聊查看与更新、消息读取与发送、群聊@提醒、单聊消息、机器人身份发送、资源访问等。

![](img/eac4427cc603f174a0c94f2642c0adf4.png)

创建结束后，到凭证管理里取得应用标识与密钥。

![](img/2dfe26f616a2f77b2686f73b4c1c94bb.png)

接着把机器人加入飞书。

![](img/d4fd67a0a2c037e519d4f93b36b9b0ee.png)

再设置事件订阅（回调），之后即可在飞书内对话。

![](img/ce6c37e39461f9d9be31312efa6eaf48.png)

补全回调信息。

![](img/0b49f428906865eedadd7d90476878b3.png)

若页面提示版本变动，需再次发布应用。

![](img/eccc52fb8ec5b5f21ef213eeff182ecc.png)

发布结束后，就能在飞书中使用这款工具。

![](img/42e2588e500aed919b4069deb61923ca.png)

![](img/934332598dde805f58203512bdf1cd09.png)

愿这份流程能帮你顺利跑起来。🦞