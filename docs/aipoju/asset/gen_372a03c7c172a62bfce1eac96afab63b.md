# 一天烧掉一亿token，成本只剩十分之一

> 作者：新侠
> 发布时间：2026-04-27 08:42:04
> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/45544885285442158

写代码、做内容，Claude Code 和 Codex 基本是我每天的标配。订阅上，GPT Pro 每月 200 刀，Claude 5x 也常年续着，两项叠起来，月开销两千出头。

麻烦的其实不是钱。想把账号正正经经订下来，节点干不干净、卡怎么刷，每一步都有坑，来回折腾特别耗神。

所以我一直在留意更便宜也更省心的路子。最近"AI 中转站"忽然火了起来，顺着这条线往下挖，我摸到了自己搭的办法，动手做了一个自用，又小范围分给几个朋友，试完发现门槛低得离谱，本质就是一层纸。

按我现在的用量，一天要消耗一亿多 token，换成官方 API 报价差不多 200 多刀；可实际每月花出去的钱，连从前的十分之一都不到。

[PRE0]

目前 Codex 这条线跑得挺顺，Claude 那边还得继续折腾。

下面把搭建过程完整写一遍，有同样需求的照着走就行。

## 一、原理

逻辑捋清楚之后会发现，这里真没什么信息差，捅破那层纸就完事了。

工具上靠一个开源项目 Sub2API，它的作用是把网页版订阅账号包装成 OpenAI、Anthropic 都认的 API，再往外分发。

账号上也有空间：ChatGPT 的 free 账号本身带一定额度 GPT-5.4，plus/business 有低价渠道（闲鱼上就有），而且 ChatGPT 的封禁力度远没有 Claude 那么凶。

两边一凑，路子就通了。整体流程是：

1. 在海外服务器上把 sub2api 跑起来
2. 后台陆续挂上多个 ChatGPT 账号
3. 生成一把统一的 API Key
4. codex、claude code、openclaw、hermes 等客户端的请求全部指向这把 Key

更细的说明在飞书文档里：https://jinhuaclub.feishu.cn/wiki/MKoKwer1ziaDBmkvic2cwgVJnmb?from=from_copylink

---

### 飞书文档内容

【飞书文档内容】

## 二、准备工作

**先买一台服务器。** 我用的是雨云新加坡节点，价格比较友好。

先在雨云注册：https://www.rainyun.com/NzQ1MDA1_

注册完点购买云服务器。

（配图：image.png）

线路选海外——日本或美国都行，**别选香港**。

（配图：image.png）

我推荐日本，配置 1 核 1G 够用，先买一个月试试。

系统挑 Ubuntu 24.04 LTS。

（配图：image.png）

等初始化跑完，SSH 上去：

```bash
ssh root@你的服务器ip
```

输入远程密码，第一次会问是否确认，打 yes 回车。

（配图：image.png）

建议先把源和系统包更新一遍：

```bash
sudo apt update
sudo apt upgrade -y
sudo apt autoremove -y
```

**再装 Docker 和 Docker Compose。** sub2api 官方推荐用 Docker Compose 部署，先在服务器上确认：

```bash
docker --version
docker compose version
```

（配图：image.png）

能打出版本号就没事，没装的话按下面来。

更新索引、装依赖：

```bash
sudo apt update
sudo apt install -y ca-certificates curl gnupg
```

加 Docker 官方 GPG key：

```bash
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

加 Docker 官方 apt 源：

```bash
echo \
"deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \
$(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}") stable" | \
sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

装 Engine 和 Compose 插件：

```bash
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

启动并设成开机自启：

```bash
sudo systemctl enable --now docker
```

验证一下：

```bash
sudo docker run hello-world
docker --version
docker compose version
```

## 三、部署 sub2api

同样走 Docker Compose。在服务器上依次执行：

```bash
# 建部署目录
mkdir -p sub2api-deploy && cd sub2api-deploy

# 拉取并运行部署准备脚本
curl -sSL https://raw.githubusercontent.com/Wei-Shaw/sub2api/main/deploy/docker-deploy.sh | bash

# 拉起服务
docker compose up -d

# 看日志
docker compose logs -f sub2api
```

顺利的话服务默认监听 8080，浏览器打开 `http://服务器IP:8080`，看到这个页面就说明装好了。

（配图：image.png）

想更正规一点，可以在 Cloudflare 买个域名，做 DNS 解析、装好 HTTPS 证书，换成 https 访问。

默认管理员账号密码如下，**登录后记得改掉**：

```
Email: admin@sub2api.local
Password: admin123
```

具体安装问题查官方文档：https://github.com/Wei-Shaw/sub2api/blob/main/README_CN.md

## 四、账号配置

用 admin 登进后台，系统会自动弹一份挺详细的教程，建议认真过一遍，上手不难。

**第一步，建分组。**

（配图：image.png）

平台选 OpenAI，名称随便起，费率自用的话填什么都行，其余保持默认。

（配图：image.png）

**第二步，加账号。**

（配图：image.png）

平台选 OpenAI，授权方式选 OAuth。

（配图：image.png）

建议把模型列表清空，以后出新模型就不用一个个账号去补，默认全包。

并发默认 10，想调大也行，保持不动也没问题。

（配图：image.png）

然后勾上第一步建的分组，点下一步。

（配图：image.png）

点生成授权链接，粘到浏览器（建议无痕）里登录你的 ChatGPT 账号。

（配图：image.png）

输账号密码，填邮箱验证码，继续。

（配图：image.png）

这里有个细节：business 账号会让你选空间，选 team 就行。

确认后会跳出一个报错页，别慌，把浏览器地址栏整条复制下来。

（配图：image.png）

回后台粘进去，挂载就完成了。

（配图：image.png）

测一下，GPT-5.4 正常返回，成了。

（配图：image.png）

我自己以前的做法是每天用 163 邮箱人工注册几个号绑上去，个人用挺稳。

（配图：image.png）

懒得折腾的话，闲鱼上也能淘到便宜的 team 号。

个人使用，free 号加几个便宜 team 号，完全够用。

**第三步，生成 API Key。**

（配图：image.png）

拿到这把 Key，你就能在各个 CLI 里直接调自己名下所有 ChatGPT 账号了。

## 五、把 CLI 接到 sub2api

这里推荐直接装开源软件 cc-switch。

去 CC Switch Release 下载安装，然后点"导入到 CCS"一键搞定：

（配图：Yty1b69ryoGyVOxraDPcdQObnzd.png）

（配图：BFombf6uvotyWdxZUfSczdI6nib.png）

除了 codex CLI，OpenClaw、Hermes 也都能直接导入。

还有个挺妙的点：cc-switch 能把 codex 的 API 拿给 claude code 用。

到这一步，GPT 自由就算实现了。

恭喜，天才程序员诞生。