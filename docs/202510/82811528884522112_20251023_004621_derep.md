# 【n8n入门系列】三步出图：三种方式让 n8n 自动画图，零基础也能跑通







我是小肥肠，平时主要整理 AI 方向的实操干货。这次要聊的是怎么让 n8n 替你出图：想调 OpenAI 的 DALL-E 可以，想接通义万相 MCP 服务也可以，或者用 HTTP Request 节点去请求豆包 SeeDream4.0，三条路子都能在可视化画布里拼出来，流程最长不超过三步，刚入门的朋友照着做也不会掉队。

长期追更的朋友应该发现了，我近期写的内容已经从 Coze 转向了 n8n 的实操笔记，入门篇和实战篇此前都发过。

环境搭建那一篇：[【n8n 入门系列】十分钟装好 n8n，从零跑通第一条自动化流程](https://pa23ntdf1gf.feishu.cn/wiki/CkpmwF2W6ivUkik4y4RcMj2Un4g?from=from_copylink)

实战第一篇（把对标账号的文章送进邮箱，上半段）：[关注的号总漏更？WeWe-RSS 搭配 n8n，让新文章每天自己进邮箱（上篇）](https://pa23ntdf1gf.feishu.cn/wiki/TFxTwja87i5MqtkR0a2cryQLnId?from=from_copylink)

实战第二篇（同一件事的下半段）：[关注的号总漏更？WeWe-RSS 搭配 n8n，让新文章每天自己进邮箱（下篇）](https://pa23ntdf1gf.feishu.cn/wiki/IJzYwoLlmi54BFkuGGvcPhben9e?from=from_copylink)

这一篇算是给入门系列补上“图片生成”那块拼图。**OpenAI 的 DALL-E、通义万相 MCP 服务、用 HTTP Request 调豆包 SeeDream4.0**，三条路线都靠可视化流程落地，新手同样跟得上。

**原文链接：[https://pa23ntdf1gf.feishu.cn/wiki/QWZawP0t3iZuqNk3svxcYWqxnwe?from=from\_copylink](https://pa23ntdf1gf.feishu.cn/wiki/QWZawP0t3iZuqNk3svxcYWqxnwe?from=from_copylink)**

---

### 飞书文档内容

【飞书文档内容】

【n8n 入门系列】十分钟装好 n8n：从零跑通第一条自动化流水线，新手照做就行

我是小肥肠，专注分享 AI 实用干货。这篇是 n8n 的手把手安装记录，装完顺手搭一条最精简的流程，带你摸到自动化的门。

1. 写在前面

做 AI 智能体时，豆包、飞书、数据库这类工具和服务常常需要串起来协同干活。

多数人第一反应是 Coze，它拿来快速搭一个对话式 AI 应用确实顺手。而本文的主角 n8n 更像一套连接万物的神经网络——开源的工作流自动化工具，负责把各个服务打通，让数据和指令在后端自己流动。

打个比方：Coze 帮你造机器人，n8n 帮你搭那条驱动机器人的流水线。下面就从安装起步，用一条最简单的流程带你进门。

image.png

2. 把 n8n 装起来

2.1. 安装 n8n

2.1.1 走 npm 的路子

npm 方式官网写得很全，这里不再重复：

https://docs.n8n.io/hosting/installation/npm/

2.1.2 走 Docker 的路子（我自己用的方案，Win10 可用）

第一步，装 WSL 2（系统需为 Windows 10 的 2004 及更新版本）：

Windows 子系统 Linux 2（WSL 2）带了一个完整的 Linux 内核，Docker Desktop 正好依赖它。按 win+R 调出运行框，敲 winver 回车，确认内部版本号高于 19041：

BCM4bUnPWougtoxhNUUcMLNznob.png

接着以管理员身份开 PowerShell，执行：

  wsl --install

装完记得重启电脑。

第二步，装 Docker Desktop

动手之前先确认 WSL 2 已装好并启用，在 PowerShell 里执行下面的命令即可检查：

wsl --list --verbose

去 Docker 官网 https://www.docker.com/products/docker-desktop 抓 Windows 版安装包。

WbhWb5NEIoTCXSxocLTczzK3nWc.png

双击 Docker Desktop Installer.exe，跟着向导走完；若提示重启，建议重启一次，让组件都正常起来。

UKJubfNBOoaDrrxknxMc2jy0nfe.png

重启后打开 Docker Desktop，首次启动会慢一些。

再顺手把镜像源换成国内地址：

WvYDbBaq5o0W8oxvOsecGK0Sn5O.png

下面这几个是我在用的国内源，你也可以自己找别的：

"registry-mirrors": [

    "https://mirror.ccs.tencentyun.com",

    "https://registry.docker-cn.com",

    "https://docker.mirrors.ustc.edu.cn"

  ]

第三步，写 docker-compose.yml

挑一块磁盘建个 n8n 文件夹用来存数据（我放在 F 盘），里面新建 docker-compose.yml，内容如下：

image.png

第四步，装 n8n

进到 F:\n8n，用 cmd 打开命令提示符：

image.png

执行：

docker-compose up -d

等它跑完：

image.png

用 docker ps 看看容器起没起，截图里 5678 端口的 n8n 容器已经跑起来了：

image.png

拿到容器 id 后看运行日志：docker logs --tail 200 你的容器id

image.png

从下图能看出 n8n 装好了，浏览器打开 http://localhost:5678 就是界面：

image.png

填好信息注册，就能进首页：

image.png

3. 跑通第一条工作流

首页点【Create Workflow】进画布。今天这条流程要做的事很朴素：请求一个公共接口，挑出需要的字段展示出来。初始页面长这样：

image.png

点画布中间的按钮加第一个节点，选 Trigger manually。

image.png

再加第二个节点，选 HTTP Request。

image.png

参数按下图填，URL 写 https://jsonplaceholder.typicode.com/todos，这是免费测试 API 提供的模拟待办清单接口。

点【Excute step】可以单独试跑这个节点，右边就是调用返回的内容。

接下来加第三个节点 Edit Fields。

image.png

它用来筛出接口结果里你要的字段，比如只要 title，把 title 拖进 Edit Fields 面板即可。

image.png

同样点【Excute step】验证一下，可以看到数据被规整过，只剩 title：

image.png

回到画布点【Excute workflow】跑整条流程，点最后一个节点就能看到结果：

image.png

搭完别忘了点保存。

image.png

后面我的更新基本都在 n8n 系列里（偶尔回扣子那边），👸号、小说推文、短剧这类工作流会陆续安排。

4. 结尾

能读到这儿，说明你的第一条流程已经跑起来了，而这只是起点。接下来会解锁更有意思的玩法。建议你现在就动手改一改这条流程，亲手折腾才是最好的学法。入门系列我计划更 7 到 10 篇，零基础的朋友欢迎跟着练。感谢观看，下期见。

image.png

---

【飞书文档内容】

关注的号总漏更？WeWe-RSS 搭配 n8n，让新文章每天自己进邮箱（上篇）

我是小肥肠，专注 AI 干货分享。这篇是 n8n 实战：用 n8n 抓取👸号对标账号的更新，每天定时投递到邮箱。

1. 写在前面

上一篇【n8n 入门系列】十分钟装好 n8n，从零跑通第一条自动化流程里，我带着大家把 n8n 装到了本地，后台不少读者反馈跟着做顺利跑通，还催着更新实战——这让我更有动力把好用的 n8n 技巧拆细讲透。

这次还是从基础起步，做一个真能用的流程：抓取👸号对标账号的文章，每天定时发到邮箱。考虑到有读者说我写得太密、看一半容易走神，这次拆成上下两篇：上篇专心把核心工具 WeWe-RSS 装好、用顺；下篇再一步步演示 n8n 的配置，节点怎么选、参数怎么填都会讲清楚，刚接触这类工具的朋友也能跟上节奏。

2. WeWe-RSS 是什么

是不是常有这种感觉：👸号关注了一堆，转头就找不着了。其实可以交给工具集中管理。WeWe-RSS 专做🛰️👸号内容聚合，把👸号文章转成标准 RSS 订阅源，你就能用第三方阅读器高效地读和管理这些内容。仓库地址：https://github.com/cooderl/wewe-rss

image.png

3. 在本机部署 WeWe-RSS

3.1. 装 Docker Desktop（装过的直接跳过）

（1）先装 WSL 2（Windows 10 需 2004 及以上）：它提供完整 Linux 内核，Docker Desktop 依赖于此。win+R 打开运行框，输入 winver 看版本，内部版本要高于 19041：

BCM4bUnPWougtoxhNUUcMLNznob.png

管理员身份开 PowerShell 执行：

  wsl --install

装完重启电脑。

（2）再装 Docker Desktop

先确认 WSL 2 已启用，PowerShell 里跑 wsl --list --verbose 检查。

去官网 https://www.docker.com/products/docker-desktop 下载 Windows 安装包。

WbhWb5NEIoTCXSxocLTczzK3nWc.png

双击 Docker Desktop Installer.exe 按提示安装，提示重启就重启，保证组件正常。

UKJubfNBOoaDrrxknxMc2jy0nfe.png

重启后启动 Docker Desktop，第一次会等一会儿。

镜像源改成国内地址：

WvYDbBaq5o0W8oxvOsecGK0Sn5O.png

以下是我在用的国内地址，不喜欢的可以自己找：

"registry-mirrors": [

    "https://mirror.ccs.tencentyun.com",

    "https://registry.docker-cn.com",

    "https://docker.mirrors.ustc.edu.cn"

  ]

3.2. 安装 WeWe-RSS

任选一块磁盘（我选 F 盘）新建 wewe 文件夹，在 F:\wewe 下放一个 docker-compose.yml。

version: '3.9'

services:

  db:

    image: mysql:8.3.0

    command: --mysql-native-password=ON

    environment:

      # 请修改为自己的密码

      MYSQL_ROOT_PASSWORD: 123456

      TZ: 'Asia/Shanghai'

      MYSQL_DATABASE: 'wewe-rss'

    volumes:

      - F:\wewe\data\mysql:/var/lib/mysql

    healthcheck:

      test: ['CMD', 'mysqladmin', 'ping', '-h', 'localhost']

      timeout: 45s

      interval: 10s

      retries: 10

    networks:

      - wewe-rss

  app:

    image: cooderl/wewe-rss:latest

    ports:

      - 4000:4000

    depends_on:

      db:

        condition: service_healthy

    environment:

      - DATABASE_URL=mysql://root:123456@db:3306/wewe-rss?schema=public&connect_timeout=30&pool_timeout=30&socket_timeout=30

      - AUTH_CODE=123567

      - SERVER_ORIGIN_URL=http://localhost:4000

    volumes:

      - F:\wewe\config:/app/config

    networks:

      - wewe-rss

networks:

  wewe-rss:

volumes:

  db_data:

进 F:\wewe，cmd 打开命令行：

image.png

执行 docker-compose up -d，装完用 docker ps 确认，截图里 wewe-rss 容器已启动。

image.png

浏览器访问 http://localhost:4000/，输入 compose 文件里设的密码（1234567）登录首页。

image.png

进首页后点【账号管理】，再点【添加读书账号】。

image.png


image.png

然后开始加订阅：点【公账号源】回到对应页面。

image.png

打开电脑版🛰️，找到想订阅的号，随便挑一篇文章（这里我选自己的），从右上角菜单里选【使用默认浏览器打开】。

复制文章链接，回到 wewe-rss 页面点【添加+】，把链接粘进去，点【确定】，订阅就成了。

image.png

WeWe-RSS 的安装与订阅就讲到这儿，堪称保姆级。下一篇用 n8n 把订阅到的文章消息发到邮箱，想看自己关注的号就更方便了。

4. 结尾

操作卡住了随时留言，比如 Docker 起不来、订阅时链接识别不了。下篇专攻 n8n 的流程配置，从选节点、填参数到试跑，一步步把“文章自动进邮箱”做出来，敬请期待～

image.png

---

【飞书文档内容】

关注的号总漏更？WeWe-RSS 搭配 n8n，让新文章每天自己进邮箱（下篇）

我是小肥肠，专注 AI 干货分享。本篇继续 n8n 实战：用 n8n 配合 WeWe-RSS 抓👸号对标账号的更新，每天定时发到邮箱。

1. 写在前面

上一篇关注的号总漏更？WeWe-RSS 搭配 n8n，让新文章每天自己进邮箱（上篇）里，WeWe-RSS（👸号内容聚合工具）已经装好；这次让 n8n 与它配合，把对标文章每天定时推到你的 🐧 邮箱，精彩内容不再错过。

image.png

这条流程属于初级难度，搭起来不费劲，新手也能照着复刻。话不多说，开始。

2. 准备工作与流程思路

2.1. 开通 SMTP 服务

动手前请确认 n8n 和 WeWe-RSS 都已就位，安装指引见：

n8n：【n8n 入门系列】十分钟装好 n8n，从零跑通第一条自动化流程

WeWe-RSS：关注的号总漏更？WeWe-RSS 搭配 n8n，让新文章每天自己进邮箱（上篇）

本篇要发邮件，所以得先开 SMTP 协议并拿到授权码，步骤是：

1. 用电脑端登录 🐧 邮箱

2. 进去后点顶部【设置】，切到【账号】标签页，开启 POP3/IMAP/SMTP/Exchange /CardDAV/CalDAV 服务；若已开启，点【管理服务】

image.png

先把邮箱授权搞定：进入邮箱的账号与安全设置，确认 POP3/IMAP/SMTP/Exchange/CardDAV 已启用，再点生成授权码，按提示完成，会得到 16 位字符，后面配置发信服务时要用。

2.2. 流程设计思路拆解

整体设计草图如下（原图略）。

若用文字说明，可拆成六件事：

1. 向本机 WeWe-RSS 请求数据，地址为 http://localhost:4000/feeds/all.atom
2. 接口返回 XML，先转为 JSON
3. 从 JSON 中定位文章主体 entry
4. 将主体转为 Markdown
5. 再将 Markdown 转为 HTML，便于邮件正文展示
6. 把 HTML 内容发送到 🐧 邮箱

3. 自动化链路搭建

完整链路如下（截图略）。

第 1 步：手动触发（正式使用建议改成定时）

在 n8n 新建 Create Workflow，进入编辑页，先放 Trigger manually。

第 2 步：请求 RSS 数据

添加 Http Request，URL 填 http://host.docker.internal:4000/feeds/all.atom，其余保持默认。单步运行，可见 XML 返回。

第 3 步：XML 转 JSON

添加 XML 节点，Mode 选 XML toJSON，Property Name 保持 data。运行后输出 JSON。

第 4 步：提取文章主体

添加 Edit Fields，把 entry 拖入字段面板。运行后仅保留 entry。

第 5 步：文章主体转 Markdown

添加 Code，放入转换脚本。运行后输出变为 Markdown。

```javascript
const list = $json.feed.entry;
let md = "# 每日公众号精选\n\n";

list.forEach((item) => {
  const name = item.title?._ || "无标题";
  const url = item.link?.href || "";
  const writer = item.author?.name || "未知作者";
  const time = new Date(item.updated).toLocaleString("zh-CN", {
    timeZone: "Asia/Shanghai",
  });

  md += `## [${name}](${url})\n`;
  md += `**作者：** ${writer}\n`;
  md += `**发布时间：** ${time}\n\n`;
  md += "---\n\n";
});

return {
  json: {
    markdownContent: md,
  },
};
```

第 6 步：Markdown 转 HTML

添加 Markdown 节点，Mode 选 Markdown to HTML，Markdown 字段绑定上一节点的 markdownContent，可拖拽引用。运行后变成 HTML。

第 7 步：取出 HTML 数据

继续添加 Edit Fields，只保留上一节点输出的 data。

第 8 步：发送到 🐧 邮箱

添加 Send Email。在 Credential to connect with 处新建凭据：User 填 🐧 邮箱，Password 填授权码，host 填 smtp.qq.com，port 填 465。若顶部出现连接成功提示，说明配置正确。

随后回到主面板：Subject 填主题，From Email 填发件邮箱，To Email 填收件邮箱，Email Format 选 HTML。

全部完成后，运行 Excute Workflow。成功后，🐧 邮箱会收到邮件。

若要每天自动推送，还需把手动触发改成定时，并部署到服务器；这部分放在后续中高级内容。

4. 结尾

到这里，用 n8n + WeWe-RSS 把👸号对标文章定时送到邮箱的完整做法就讲完了。想看什么内容，评论区告诉我；觉得有用，我会继续安排。

希望这篇内容对你有帮助，本次分享结束，感谢观看，下次见。

---

【补充教程】

【n8n入门系列】三种生图方案实操

大家好，我是小肥肠，专注分享 AI 实用技巧。这次聊 n8n 生图：无论使用 OpenAI DALL-E、阿里云百炼的通义万相 MCP，还是通过 HTTP Request 调用豆包 SeeDream4.0，都可以用可视化流程完成，新手也能照做。

1. 开场说明

最近内容重心从 Coze 转到 n8n，之前已更新安装篇，以及邮箱推送的上下篇实战。本篇补充图片生成部分。三条路线都能用可视化流程跑通，门槛不高。

2. n8n 出图实践

2.1. 通过 OpenAI 画图（DALL-E）

整体链路如下（截图略）。

起始节点选聊天触发（On chat message）。

随后添加 OpenAI Generate an image。

在凭据连接处新建凭据，填写 API Key 与 Base URL，按自身环境配置即可。

回到面板，Operation 选 Generate an Image，Model 选 DALL·E 3，Prompt 填 {{ $json.chatInput }}。

后接 Edit Fields，把 url 拖入属性面板。

切回主界面，打开聊天面板（Open chat），输入“画一只森林里的兔子，新海诚画风”，稍等即可获得图片链接。

把链接粘贴到浏览器，就能看到成品图。

2.2. 借助 MCP Client 出图（通义万相）

链路全貌如下（截图略）。

起始节点仍选聊天触发（On chat message）。

添加 AI Agent。Source for Prompt (User Message) 选 Connected Chat Trigger Node，Prompt（User Message）填 {{$json.chatInput }}；再点 Add Option，选择 System Message，填入：

```text
你是一个乐于助人的助手。

【关键规则】当你调用工具（例如图片生成工具）并收到成功结果（例如图片链接）时，最终回答必须包含该结果，不要只回复“OK”或“Done”。
```

在 Chat Model 处添加模型，选择 DeepSeek Chat Model，并在凭据连接处新建凭据，填入 API Key。API Key 可到 DeepSeek 官网申请：https://platform.deepseek.com/api_keys

在 Tool 处添加 MCP Client Tool，填写 Endpoint，Authentication 选 Header Auth。

这里对接阿里云百炼官方图像生成 MCP 服务：https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.7f474823m1K2xn&tab=mcp#/mcp-market/detail/WanImage

拉到页面底部“使用 MCP SDK 调用”，把 SSE Endpoint 填到 n8n 的 MCP Client Tool 节点。

回到该节点，在 Credential for Header Auth 处新建凭据，Name 填 Authorization，Value 填百炼 key。

再选择 Tools to Include 为 Selected，并勾选 modelstudio_image_gen。

打开聊天面板（Open chat），输入“绘制一只在森林里的兔子，新海诚画风”，等待几分钟即可看到结果。

把图片链接粘到浏览器，即可查看成品。

2.3 通过 HTTP Request 调用豆包 SeeDream4.0

整体链路如下（截图略），本节使用 SeeDream4.0 出图。

起始节点选聊天触发（On chat message）。

添加 HTTP Request，Method 选 Post，Authentication 选 Generic Credential Type，Generic Auth Type 选 Header Auth。

在 Header Auth 处新建凭据，Name 填 Authorization，Value 填 Seedream 4.0 的 API KEY。

API KEY 获取方式：打开 https://console.volcengine.com/ark/region:ark+cn-beijing/model/detail?Id=doubao-seedream-4-0，点击推理，在获取 API KEY 处复制 key，并在前面加上 Bearer 和英文空格，例如 Bearer 666，这才是要填入 n8n 的值。

回到 HTTP Request 面板，打开 Send Headers，Specify Headers 选 Using Fields Below，Name 填 Content-Type，Value 填 application/json。

打开 Send Body，Body Content Type 选 JSON，Specify Body 选 Using JSON，填入：

```json
{
  "model": "doubao-seedream-4-0-250828",
  "prompt": "{{ $json.chatInput }}",
  "sequential_image_generation": "disabled",
  "response_format": "url",
  "size": "2K",
  "stream": false,
  "watermark": true
}
```

后接 Edit Fields，把 url 拖入属性面板。

打开聊天面板（Open chat），输入“画一只森林里的兔子，新海诚画风”，稍等即可获得链接。

把链接粘进浏览器，成品图就出现了。

3. 收尾

三种生图方式到此讲完：OpenAI DALL-E、阿里云百炼 MCP Client、豆包 SeeDream4.0。表面不同，底层逻辑一致：触发节点 + 模型调用 + 结果处理，可以搭出轻量生图自动化。

希望内容对你有帮助，本期结束，感谢观看，下次见。