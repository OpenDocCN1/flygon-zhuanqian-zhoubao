# 搭建私人AI中转，日耗上亿Token低成本畅用GPT-5.4

> 来源：[https://jinhuaclub.feishu.cn/docx/IHYld8DAeo2KtOxZS1XcX2q2nB0](https://jinhuaclub.feishu.cn/docx/IHYld8DAeo2KtOxZS1XcX2q2nB0)

日常我深度依赖 Claude Code 与 Codex 进行编程及内容产出，长期开通 GPT Pro（月付 200 美元）和 Claude 5x，仅订阅一项每月就得花上两千多元。

不过要正式订阅，IP 质量、支付渠道等环节处处是雷区，折腾起来极耗精力。

因此我一直在寻找既便宜又省心的方案。近期 AI 中转站很火，我钻研之后摸索出了自建路径，亲手搭了一个个人中转，也分给几位好友试用，才发现这其中并无高深莫测之处，捅破这层纸窗就全明白了。

我个人每天大约消耗上亿 Token，若按官方 API 定价算，得花两百多美元，但实际月成本却不足原来订阅费的 10%。

![](img/dd612b0afaf342fe61eb5a1093ed4916.png)

目前 Codex 已经比较顺畅，而 Claude 还在继续调试中。

下面我就把搭建过程完整拆解一遍，如果你也有类似需求，按步骤操作即可。

## 一、工作原理

一旦理清原理，你会发现这本质上就是一层纸窗，捅破后也就不存在什么信息差了。

核心依赖的是开源项目 Sub2API，它能够把网页订阅账号转换为符合 OpenAI 与 Anthropic 规范的 API 接口，并实现输出与分发。

另外，ChatGPT 免费账号也能分到一定的 GPT-5.4 额度，Plus 和 Business 订阅也有闲鱼等低价渠道；而且 ChatGPT 封号的力度不如 Claude 那么严苛。

这为我们的操作创造了空间。

整体链路梳理如下：

1. 在海外服务器上完成 sub2api 部署
2. 在后台接入多个 ChatGPT 账号
3. 生成统一的 API Key
4. 将 Codex、Claude Code、OpenClaw、Hermes 等工具的请求全部接入这个 API

## 二、前期准备

### 服务器采购

我选用的是雨云的新加坡服务器，价格较为亲民。

首先在雨云注册账号

https://www.rainyun.com/NzQ1MDA1_

注册完成后，点击购买云服务器。

![](img/33da4501a4c941274611a885a5c27d4b.png)

选择海外线路（日本或美国），切忌选香港。推荐日本节点，配置选 1 核 1 G 即可，先购买一个月试用。

![](img/91cc16d46aba7829624bf63ace18e128.png)

操作系统选择 Ubuntu 24.04 LTS 版本。

![](img/552d9d845da69a4e6f77dc9225b070a1.png)

等待初始化完成后，通过 SSH 连接服务器。

```
ssh root@你的服务器ip
```

输入远程密码，首次会提示确认，输入 yes 并回车即可。

![](img/5d4d283c0c0371d52779d25c842b6943.png)

建议先更新软件源和系统包。

```
sudo apt update
sudo apt upgrade -y
sudo apt autoremove -y
```

### Docker 与 Docker Compose

sub2api 的官方推荐是使用 Docker Compose 部署。

在服务器上先确认：

```
docker --version
docker compose version
```

![](img/4f1b8c6772c4c81cc779b64fe3669087.png)

若能输出版本号即表示正常；未安装 Docker 则需先行安装。

先更新系统包索引并安装依赖

```
sudo apt update
sudo apt install -y ca-certificates curl gnupg
```

再次更新系统包索引并安装依赖

```
sudo apt update
sudo apt install -y ca-certificates curl gnupg
```

添加 Docker 的官方 GPG 密钥

```
sudo install -m 0755 -d /etc/apt/keyrings

sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc

sudo chmod a+r /etc/apt/keyrings/docker.asc
```

添加 Docker 的官方 apt 软件源

```
echo \
&quot;deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \
$(. /etc/os-release &amp;&amp; echo &quot;${UBUNTU_CODENAME:-$VERSION_CODENAME}&quot;) stable&quot; | \
sudo tee /etc/apt/sources.list.d/docker.list &gt; /dev/null
```

安装 Docker Engine 及 Compose 插件

```
sudo apt update

sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

启动并设置开机自动启动

```
sudo systemctl enable --now docker
```

确保开机自动启动

```
sudo docker run hello-world
docker --version
docker compose version
```

## 三、部署 sub2api

采用 Docker Compose 方式进行部署。

在服务器上执行：

```
# 创建部署目录
mkdir -p sub2api-deploy &amp;&amp; cd sub2api-deploy

# 下载并运行部署准备脚本
curl -sSL https://raw.githubusercontent.com/Wei-Shaw/sub2api/main/deploy/docker-deploy.sh | bash

# 启动服务
docker compose up -d

# 查看日志
docker compose logs -f sub2api
```

若无意外，服务默认运行在 8080 端口，在浏览器中输入

```
http://服务器IP:8080
```

看到该页面即代表安装成功。

![](img/3f90fabff758c183d0aaaeeadd1ecf8a.png)

你也可以去 Cloudflare 购买域名，完成 DNS 解析并安装 HTTPS 证书后，使用 HTTPS 服务。

默认管理员邮箱和密码如下，登录后请记得修改密码。

```
Email: admin@sub2api.local
Password: admin123
```

> 具体安装问题可参考官方文档
> https://github.com/Wei-Shaw/sub2api/blob/main/README_CN.md

## 四、账号设置

以 admin 身份登录后台后，系统会自动弹出详细教程，建议认真阅读，上手很容易。

### 第一步：建立分组

![](img/e7dfa490596e7848e3154c4f36d7c58f.png)

选择 OpenAI 平台，输入名称，自用的话费率可随意填写，其余保持默认。

![](img/34925fb89acc0fc3e118f285249becad.png)

### 第二步：接入账号

![](img/db308e88ec070ae86e7b95b26e0521d5.png)

选择 OpenAI 平台 - OAuth 授权。

![](img/08aacf71eb17277a37ba884c233486e8.png)

建议清空所有模型，这样之后有新模型发布，就不需要为每个账号逐一添加，默认全部包含。

并发数默认为 10，可按需增大或保持不变。

![](img/910e87749308fde542b136a497c8889c.png)

最后勾选第一步创建的分组，然后点击下一步。

![](img/117ddaa130aa4cd2f6e20a7c1d803f44.png)

点击生成授权链接，将其贴到浏览器（建议使用无痕模式）中，登录你的 ChatGPT 账号。

![](img/f595ac664ab0d8da9ce232f18b05c9ee.png)

输入账号密码，填写邮箱验证码后点击继续。

![](img/eaa01599bd3c3ffb4c2fae43e84b88ba.png)

需要注意的是，Business 用户会被提示选择空间，可选 team 空间。

确认后可能会出现报错页面，不用慌张，直接选中浏览器地址栏的完整链接并复制。

![](img/f96c27a3e1da0c3d65c45dc228e8fb06.png)

回到后台粘贴该链接，即可完成挂载。

![](img/6f7d2ae315f5bc3e430615a3b16caf4a.png)

可以测试一下，GPT-5.4 返回成功！

![](img/44c2c197878305702fcdcd3f4e3101fa.png)

我之前的做法是，每天手动用 163 邮箱注册几个号并绑定，正常个人使用比较稳定。

![](img/aea33011e9b0308f4b907908ba4f8e48.png)

嫌麻烦的话，也可以在闲鱼寻找便宜的 team 账号。

个人使用，免费账号加上一些便宜的 team 账号就足够了。

### 第三步：生成密钥

添加完账号后，需要生成自己的 API Key。

![](img/777bcb67dcf4b90ec0c9ae86a0cee6b8.png)

拿到这个 API Key 后，就可以在不同的命令行工具中直接调用你所有的 ChatGPT 账号了。

## 五、将 CLI 接入 sub2api

这里推荐直接安装开源软件 cc-switch。

前往 CC Switch Release 下载安装后，点击“导入到 CCS”即可完成一键导入：

![](img/fa9f27c3debfd0221c2a61b63bf3aefc.png)

![](img/e36085e676425fdd46cb740359fbd840.png)

除了 Codex CLI，OpenClaw、Hermes 也都可以直接导入。

值得一提的是，cc-switch 还能把 Codex 的 API 导入到 Claude Code 中使用。

至此，你就实现了 GPT 自由。

天才程序员就此诞生！
