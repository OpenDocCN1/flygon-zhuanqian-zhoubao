# Codex 国内接入实测指南



原文地址：https://wx.zsxq.com/dweb2/index/topic_detail/55522521445828854

你好，我是XXX。

CodexGuide 刚上线，咨询区一下被挤爆了。

![](img/de2d80c7bc4b266916ac79a191b8d573.png)

出现频率最高的疑问是：在国内到底怎样把 Codex 跑起来？一定要升级 Plus 吗？

这种难受我太懂了。开 Plus 本身就有门槛，还要折腾付款方式，一套流程下来很耗神。

于是我用两天时间把能搜到的做法挨个实测，避开了一堆坑，最后留下三种比较稳的接入路线。

今天完整公开，按步骤操作即可。

这份说明也同步放到了 CodexGuide，之后可以随时回看。

![](img/8d29bbea58dd721511f7eb5e1b1f0e24.png)

如果这份折腾笔记对你有帮助，顺手点个 star 支持一下。

![](img/9b1002b7fa1e918d3c75c3a699b20857.png)

先说明前提：Codex 最稳妥的原生体验，仍然是使用官方 GPT 账号登录。

如果改走第三方 API，就属于进阶玩法，你需要明白 config.toml、API Key、Base URL 各自代表什么。

不了解也别急，照着下面顺序做就行。

# 三条路线怎么选

先上一张对照表，快速找到适合自己的方式：

| 路线 | 适合人群 | 优势 | 要留意 |
| --- | --- | --- | --- |
| 手动配置 | 想搞清底层逻辑的人 | 过程透明、便于控制，也方便排查 | 需要自己维护 config.toml，写错就不会生效 |
| Codex++ | 习惯桌面 App、偏好图形操作的人 | 有管理界面，配置可一键写入 | 属于第三方工具，Codex 升级后可能等待适配 |
| CCX + CC Switch | 供应商较多、需要协议转换的人 | 网关路由加上快速切换供应商 | 组件较多，需要理解端口与代理链路 |

如果你是新手，直接看路线二，最省力。

如果刚开始接触 Codex，建议先补一下此前的入门内容，再回来尝试第三方 API。

# 路线一：手动改配置

这条路线有个限制：无法使用 Codex APP 的插件能力。

需要插件的朋友，直接跳到路线二。

![](img/70339da4147c1bd97461d92b4f5fdc21.png)

手动路线主要围绕一个文件展开：~/.codex/config.toml。

动文件前先留备份，这是好习惯：

把 ~/.codex/config.toml 复制成 .backup，再把 ~/.codex/auth.json 也复制成 .backup。

![](img/40c4c081ecd842ba1dc7c17c14cf4b3b.png)

## 两种登录路线

| 路线 | 理解方式 | 适用情况 |
| --- | --- | --- |
| GPT 登录 | 保留官方登录状态，仅调整请求转发位置 | 既想保留官方能力，又想走中转 |
| API Key 登录 | 通过环境变量里的密钥，直接访问第三方 | 使用 OpenAI API Key 或自建兼容接口 |

一个提醒：不要一次改太多。先增加一个 provider，确认可用后，再扩展多套配置。

![](img/60f8352ea0b14ebe3256a1042e267c82.png)

## 保留 GPT 登录态的做法

也就是说，Codex 需要先完成 GPT 账号登录。

**第一步，修改配置文件：**

打开 ~/.codex/config.toml，加入所需内容。

字段和取值要按你的实际服务填写：

● model 填写目标模型，例如 gpt-5-codex

● model_reasoning_effort 设为 high

● disable_response_storage 设为 true

● preferred_auth_method 设为 apikey

● 增加 model_providers.ciyuan 段，name 可填 ciyuan

● base_url 填服务商地址，例如 https://ciyuan.today/v1

● wire_api 固定为 responses

● env_key 绑定 OPENAI_API_KEY

● requires_openai_auth 设为 false

几个高频错误点：

1. model_provider 必须与 [model_providers.xxx] 中的 xxx 完全一致，不能差字符。

2. base_url 只写到 /v1，不要把 /v1/responses 一起写进去。

3. wire_api = "responses" 表示按 Responses API 形式请求，不要改。

4. requires_openai_auth = false 表示不依赖官方登录态。

![](img/d1403f512aa8030abc2b7771f6c0a63b.png)

**第二步，配置环境变量**

打开终端并执行：

export OPENAI_API_KEY="这里填你的key"

![](img/468539b205e8d666eefc825a19c36e13.png)

**第三步，从终端启动 Codex APP**

这里有个细节：Mac 用户最好从终端启动，直接点图标可能读不到模型。

启动前先彻底退出 Codex APP，然后在终端执行：

open -a Codex

**第四步，确认结果**

重新打开 Codex APP，如果模型已经变化，说明切换完成：

![](img/682a37d60f288efb0da48f8403b62dea.png)

这样一来，体验就顺畅多了。

## 直接用 API Key 的做法

如果采用 API Key 模式，请记住：密钥交给环境变量，不要硬写进配置文件。

export OPENAI_API_KEY="sk-your-api-key"

对应的 config.toml 可以这样理解：

● model 填 gpt-5.1-codex-max

● model_provider 填 my-api-provider

● 增加 model_providers.my-api-provider 段

● name 填 My API Provider

● base_url 填 https://example.com/v1

● wire_api 填 responses

● env_key 填 OPENAI_API_KEY

● requires_openai_auth 填 false

需要注意：如果上游仅支持 Chat Completions，不支持 Responses API，只改配置不够，需要借助 CCX 这类网关做转换，路线三会说明。

**调整鉴权文件**

打开 ~/.codex/auth.json，把 OPENAI_API_KEY 替换成你模型服务商的密钥：

![](img/3abb601a77a47c13b89945ddc751658c.png)

## 配置完成后怎么确认

改完先别急，按下面步骤验证：

1. 彻底关闭 Codex，再重新打开。

2. 让它完成一个只读任务，例如梳理当前目录结构。

3. 若报错，优先核对 model_provider 名称、base_url、环境变量。

4. 如果出现认证问题，先恢复备份配置，避免继续误改。

# 路线二：Codex++

如果不想手动碰配置，可以看看 Codex++。

它提供图形化管理，可以一键完成中转配置，不用手写 toml。

而且它能用插件，这是路线一无法提供的。

![](img/bfcacf99724835721863bbf9f382525e.png)

适合以下人群：

1. 主要使用 Codex 桌面 App 的人。

2. 不想手写配置文件的人。

3. 希望能随时回到官方模式的人。

### 安装流程

1. 前往 Codex++ Releases，下载安装包。

![](img/8e85f475ecfcc24d51d2911bb7aad2f4.png)

页面里会有两个安装包：“Codex++ 管理工具”和“Codex++ app”，两者都要安装。

![](img/0794d34c4ceab89525c5e70cb1913ee8.png)

1. 安装完成后，打开“Codex++ 管理工具”。

如果首次打开出现提示，不必紧张：

![](img/592716591a1c2ffc4da1e33b161e2ed4.png)

进入“系统设置”的“隐私与安全性”，选择“仍要打开”即可：

![](img/41d5cec4df35d6cba282fdceb72fb8a1.png)

随后会进入管理界面：

![](img/7ad9a10c168ab726ddc03454848676b7.png)

用同样方式安装 Codex++ app，等管理工具检测全部通过即可：

![](img/2911a836a7d14d99567d458ef15d8edc.png)

确认已经识别到 GPT 登录状态。

1. 增加中转配置。

选择“供应商配置”，添加供应商，并填入 Base URL 与 Key。

接入方式选择“纯API”：

![](img/424258a6f4e7a3daeebd5463822ac6fd.png)

模型列表可从上游拉取；如果配置的是中转站，可选模型会更多：

![](img/eb95e622c813bca50d31d76729449421.png)

它的核心作用，是帮你更轻松地写入配置，减少手动修改文件：

![](img/399cc1f8d5be36a391d73f87bafe93f1.png)

保存后先测试连通性，确认无误即可使用：

![](img/69b96f75235bcda145f48757a3d3408b.png)

1. 通过 Codex++ 入口启动 Codex。

注意要从 Codex++ 启动，而不是原版 Codex：

![](img/7dd06a5983dbb800fec599956ec1e11e.png)

重启后，你会看到 Codex 已使用自定义模型供应商，模型选项也变多了：

![](img/8f6c3775c2ce275a1e6945314dddfbe5.png)

插件同样可以直接使用，这才是完整形态：

![](img/47cb25abfb5736d3483ba413d94a25cc.png)

实际体验下来，这条路线目前最顺，优先推荐。

### 想退回官方模式

1. 在管理工具中清除 API 模式，切回官方配置。

2. 如果 Codex 更新后 Codex++ 暂时不可用，等待适配即可，不影响原版使用。

# 路线三：CCX 与 CC Switch

这条路线更适合进阶用户，它把“网关”和“切换工具”分开处理：

1. CCX：API 代理网关，负责协议转换和路由，可支持 Claude、OpenAI、Codex、Gemini 等入口。

2. CC Switch：桌面管理工具，可一键切换不同供应商配置。

![](img/82079e463ed5a2caf70c2ffb22447d8a.png)

什么时候适合它？当你拥有多个国产模型 API、多个中转服务、多个 Key，或者上游只支持 Chat Completions，需要转成 Responses API 时。

### 第 1 步：启动 CCX 网关

可以用 Docker 一条命令启动：

● docker run -d

● --name ccx

● -p 3000:3000

● -e PROXY_ACCESS_KEY=your-proxy-access-key

● -e APP_UI_LANGUAGE=zh-CN

● -v $(pwd)/.config:/app/.config

● crpi-i19l8zl0ugidq97v.cn-hangzhou.personal.cr.aliyuncs.com/bene/ccx:latest

启动完成后，用浏览器访问对应地址即可。

### 第 2 步：接入上游渠道

进入 CCX 管理界面，添加渠道：

1. 选择上游服务类型。

2. 填写 API Key 与 Base URL。

3. 设置模型映射和路由规则。

4. 使用内置测试确认连通。

关键点：Codex 需要 Responses API 入口。若上游只有 Chat Completions，CCX 会负责转换，这也是使用它的主要原因。

### 第 3 步：安装切换工具

通过命令行安装：

npm install -g cc-switch

接着初始化：

cc-switch init

初始化时，把 CCX 地址填为中转入口。

![](img/82079e463ed5a2caf70c2ffb22447d8a.png)

### 第 4 步：切换并重启

用一条命令切换供应商：

cc-switch use <配置名>

随后重启 Codex 即可生效。

切换后建议查看 ~/.codex/config.toml：

1. model_provider 是否为你刚选择的配置。

2. base_url 是否指向 CCX。

3. Key 是否误入公开仓库（这一点非常关键）。

# 常见问题排查

最后整理一张排错表，遇到问题先对照检查：

| 现象 | 优先检查 |
| --- | --- |
| 切换后没有生效 | 是否完全重启 Codex，model_provider 名称是否一致 |
| 出现认证错误 | API Key 是否有效，环境变量是否被当前 shell 继承 |
| 提示接口路径错误 | base_url 是否只写到 /v1，避免重复拼接 /responses |
| 国产模型无响应 | 上游是否支持 Responses API，不支持则需用 CCX 转换 |
| 插件配置消失 | 切换工具是否覆盖配置，是否提前备份 |

三种路线我都实际跑通，日常最常用的是路线二 Codex++，确实更省心。

如果你手上有多个 Key、多个供应商，路线三会更合适。

今天的分享就到这里。

如果这篇教程对你有帮助，点个赞告诉我，之后我会继续更新 Codex 的实战内容。

有问题可以留言，我看到会回复。