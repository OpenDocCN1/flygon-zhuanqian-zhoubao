# n8n+Coze+飞书：自动收文拆解，建选题库







**我是XXX。下面这条链路把 n8n、Coze 和飞书表连起来：自动抓取新内容，交给 AI 剖析，再结构化入库。跟完一遍，就能搭出自己的选题库。**

做订阅号运营，最磨人的往往不是没东西可写，而是**为了找参照，把精力耗在机械搬运上**。

之前我分享过 **WeWe-RSS + n8n** 的邮件方案：[上篇教程](https://pa23ntdf1gf.feishu.cn/wiki/TFxTwja87i5MqtkR0a2cryQLnId?from=from_copylink)，[下篇教程](https://pa23ntdf1gf.feishu.cn/wiki/IJzYwoLlmi54BFkuGGvcPhben9e?from=from_copylink)。有网友留言：仅阅读不够，希望把优质内容留存，并研究其传播逻辑。

这次把能力再往前推：**n8n 做调度，Coze 做解析，飞书表做沉淀**，形成自动抓取与拆解链路。

**设想一下：** 你休息时，机器人已经抓取同行新推文，交给 Coze 提炼标题、亮点句、行文结构，最后写入飞书表。第二天打开，看到的是整理好的灵感资料。下面直接演示。

执行时，只需点底部【Excute workflow】。

![](img/fd7b27949d949212837a7d6b8772684e.png)

等几分钟，内容会出现在飞书表里。

![](img/5a091277d179a7d65ba5b569e939f539.png)

点开任意记录，能看到完整字段。**若改成计划执行，就能持续自动抓取并归档。**

![](img/41753af016fbbf6aad44e10589688d1c.png)

**后面还可以借助飞书字段捷径做二次创作，或用图表观察同类内容规律。这块我会单独做飞书专题。**

![](img/bf17437a09f11567ee751fa9022106f0.png)

建议先收藏。本篇会讲 n8n + Coze 的进阶玩法。

**原文链接：**[https://pa23ntdf1gf.feishu.cn/wiki/YsXgwixUni3XdGkgU1ncmWaInyb?from=from\_copylink](https://pa23ntdf1gf.feishu.cn/wiki/YsXgwixUni3XdGkgU1ncmWaInyb?from=from_copylink)

---

### 飞书文档内容

【飞书文档内容】

订阅号同类内容总刷漏？WeWe-RSS + n8n 邮件定时推送（上篇）

我是XXX，专注 AI 实操分享。本篇为 n8n 实战：抓取订阅号同行推文，并按计划送入邮箱。

1. 前言

前一期【n8n 入门系列】10 分钟部署 n8n，手把手教你搭第一个自动化工作流，小白可学！中，我们完成了 n8n 本地安装。不少读者反馈已跑通，并催更实战，这让我更有动力把技巧拆细。

考虑到篇幅，这次分上下两篇：上篇配置 WeWe-RSS，下篇配置 n8n。每步都会说明，新手可跟。

2. WeWe-RSS简介

订阅很多号后，回头找内容很麻烦。WeWe-RSS 用于聚合🛰️内容，将推文转为标准 RSS，便于第三方阅读器管理。仓库地址：https://github.com/cooderl/wewe-rss

image.png

3. 本地部署WeWe-RSS

3.1. Docker Desktop安装（已安装可跳过）

1. 准备 WSL 2（适用于 Windows 10 版本 2004 及以上）：

WSL 2 提供 Linux 内核，Docker Desktop 依赖。按 win+R，输入 winver，确认内部版本高于 19041：

BCM4bUnPWougtoxhNUUcMLNznob.png

以管理员身份打开 PowerShell，执行：

wsl --install

完成后重启电脑。

2. 安装 Docker Desktop

先确认 WSL 2 已启用：

wsl --list --verbose

到 Docker 官网下载 Windows 安装包：https://www.docker.com/products/docker-desktop

WbhWb5NEIoTCXSxocLTczzK3nWc.png

双击安装程序，按提示完成。若系统提示重启，建议重启。之后启动 Docker Desktop，首次启动会稍慢。

UKJubfNBOoaDrrxknxMc2jy0nfe.png

再配置镜像加速：

WvYDbBaq5o0W8oxvOsecGK0Sn5O.png

可使用国内源：

```json
"registry-mirrors": [
    "https://mirror.ccs.tencentyun.com",
    "https://registry.docker-cn.com",
    "https://docker.mirrors.ustc.edu.cn"
  ]
```

3.2.WeWe-RSS安装

在磁盘里新建目录。我放在 F 盘，创建 wewe 文件夹，并在 F:\wewe 下创建 docker-compose.yml。

```yaml
version: '3.9'

services:

  db:

    image: mysql:8.3.0

    command: --mysql-native-password=ON

    environment:

      # 自定义数据库密码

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
```

进入 F:\wewe，打开 cmd。

image.png

运行 docker-compose up -d。完成后用 docker ps 检查容器。下图显示 wewe-rss 已启动。

image.png

浏览器访问 http://localhost:4000/。输入配置中设置的访问码（示例为 1234567）进入首页。

image.png

点【账号管理】，选择【添加读书账号】。

image.png

🛰️扫码绑定账号。

image.png

然后添加订阅源，点【公账号源】。

image.png

在电脑🛰️中找到目标👸号，打开任意推文，右上角选择【使用默认浏览器打开】。

复制推文链接，回到 WeWe-RSS，点【添加+】，粘贴链接并确认。

image.png

到这里，WeWe-RSS 安装与订阅完成。下一篇用 n8n 把更新内容发到邮箱。

4. 结语

若遇到 Docker 启动失败、链接无法识别等问题，可留言。下篇会配置 n8n，从节点、参数到测试，完成邮件推送。

image.png

---

【飞书文档内容】

订阅号同类内容总刷漏？WeWe-RSS + n8n 邮件推送（下篇）

我是XXX，专注 AI 实操。本篇继续用 n8n 对接 WeWe-RSS，把同行推文定时送到 🐧 邮箱。

1. 前言

上一篇完成了 WeWe-RSS 安装。本篇用 n8n 串联，实现每日定时推送。流程简单，新手可复刻。

image.png

2. 前置准备及工作流思路梳理

2.1. 开通SMTP服务

开始前确认 n8n 与 WeWe-RSS 可用。安装参考：

n8n：【n8n 入门系列】10 分钟部署 n8n，手把手教你搭第一个自动化工作流，小白可学！

WeWe-RSS：订阅号同类内容总刷漏？WeWe-RSS + n8n 邮件定时推送（上篇）

由于要发邮件，需要开启 SMTP 并获取授权码：

1. 电脑登录 🐧 邮箱。

2. 进入【设置】-【账号】，开启 POP3/IMAP/SMTP/Exchange /CardDAV/CalDAV；已开启则点【管理服务】。

image.png

在账号与安全页找到相关服务，点击【生成授权码】，按提示取得 16 位授权码。

image.png

2.2. 工作流构建思路梳理

整体思路如下图：

吃播.16drawio.png

文字版：

1. 请求 WeWe-RSS 数据；本地地址为 http://localhost:4000/feeds/all.atom。

2. 接口返回 XML，需要转为 JSON。

3. 提取文章主体。

4. 转成 Markdown。

5. 再转 HTML，便于邮件展示。

6. 投递到 🐧 邮箱。

3. 工作流搭建

完整链路如下图：

image.png

节点1（手动触发，正式使用可改定时）：

在 n8n 点【Create Workflow】，添加手动触发节点。

image.png

节点2（请求WeWe-RSS数据）：

添加 Http Request。URL 填 http://host.docker.internal:4000/feeds/all.atom，其余默认。点【Excute step】，结果为 XML。

image.png

节点3(将XML转换为JSON数据):

添加 XML 节点，Mode 选 XML toJSON，Property Name 保持 data。执行后看到 JSON。

image.png

节点4（获取文章主体）：

添加 Edit Fields，把 entry 拖入属性面板。

image.png

执行后仅保留 entry。

image.png

节点5（将文章主体内容转换为Markdown格式）：

添加 Code 节点，粘贴转换代码：

```javascript
const articles = $json.feed.entry;
let md = "# 每日内容精选\n\n";

for (const item of articles) {
  const title = item.title?._ || '无标题';
  const link = item.link?.href || '';
  const author = item.author?.name || '未知作者';
  const updated = new Date(item.updated).toLocaleString('zh-CN', {
    timeZone: 'Asia/Shanghai'
  });

  md += `## [${title}](${link})\n`;
  md += `**作者:** ${author}\n`;
  md += `**发布于:** ${updated}\n\n`;
  md += "---\n\n";
}

return {
  json: {
    markdownContent: md
  }
};
```

执行后输出 Markdown。

image.png

节点6（将Markdown格式转换为HTML）：

添加 Markdown 节点，Mode 选 Markdown to HTML，Markdown 选择 markdownContent。

image.png

执行后变为 HTML。

image.png

节点7（获取文章HTML）：

添加 Edit Fields，提取上一节点 data。

image.png

节点8（发送邮件到🐧邮箱）：

添加 Send Email。点击【Create new credential】，User 填 🐧 邮箱，Password 填授权码，host 填 smtp.qq.com，port 填 465。显示 Connection tested successfully 即成功。

image.png

# 对标文章自动入库，爆款素材库越攒越厚

大家好，我是XXX。上一篇我们靠 WeWe-RSS 加 n8n，让对标账号的新文章定时落进 🐧 邮箱；至于把它改成定时触发、部署到自己服务器上每天推送，那部分留到后面的中高级课再展开。不过留言区里呼声很高的一句是啊：邮件只能"看"，看到好文还是想留住，最好顺手把它的爆款逻辑也剖开。这一篇就把这件事一次做透。

这次动用的三件套各有分工：n8n 负责把流程自动跑起来，Coze 当那个会思考的大脑，飞书多维表格负责把成果沉淀成资产。整条链路是全自动的——抓取、AI 拆解、入库一气呵成。想象一下这个场景：你还在梦里，机器人已经把对标账号刚发布的文章捞走，交给 Coze 拆出标题、金句与行文逻辑，最后工工整整填进飞书表格。睁眼时你面对的不再是一团乱麻的信息流，而是一份整理完毕的写作灵感库。不啰嗦了，直接演示。

整条工作流要跑起来，只需点一下界面底部的【Excute workflow】。

image.png

等上几分钟，对标账号的文章内容就写进飞书表格了。

image.png

点开任意一条记录都能看到详情。再把触发方式换成定时，文章的读取与录入就能完全无人值守。

image.png

数据一旦落进飞书，可玩的花样就多了：字段捷径拿来做二创改写，图表功能用来横向揣摩对标账号的内容特征。这一块我准备另开一个飞书专题细讲。

image.png

这篇属于 n8n + Coze 的进阶玩法，建议先码住，再跟着敲一遍。

## 1. 先看效果

做👸号最磨人的环节，往往不是憋不出稿子，而是盯着对标账号找灵感时，把大把时间耗在机械的复制粘贴上。

前几期我们跑通了"对标文章自动进邮箱"这条线（WeWe-RSS + n8n 的上篇与下篇）。可朋友们的反馈很一致：光看不够，好文章得存下来，最好还能分析它凭什么爆。

所以这回不只往前迈一步，而是迈一大步——把 n8n 的自动化能力、Coze 的 AI 算力、飞书表格的数据沉淀拧成一股绳，做出一套全自动的文章采集加拆解流水线。

## 2. 开工前的准备

### 2.1. 把 WeWe-RSS 装好

WeWe-RSS 是专门做🛰️👸号内容聚合的工具，核心作用是把👸号文章转换成标准化的 RSS 订阅源，之后用任意第三方阅读器就能高效收取与管理。项目地址：https://github.com/cooderl/wewe-rss

image.png

它的安装过程在上篇教程里已经讲得足够细，此处不再重复。

### 2.2. 补上飞书社区节点

本文的流程要用到飞书社区节点，得自己装一下。进入 Community nodes 界面，点【Install】，在 npm Package Name 一栏填 n8n-nodes-feishu-lite，勾上下方的协议，再点一次【Install】就完成了。

image.png

装好之后还要建飞书凭证：回到 n8n 主页点【Create Credential】，新增一条飞书凭证。

image.png

接着打开飞书开放平台 https://open.feishu.cn/app ，创建一个企业自建应用。进入应用后，把 App ID 粘到凭证里的 Client ID，App Secret 粘到 Client Secret。

image.png

把飞书凭证里的 OAuth Redirect URL 复制出来，填进飞书应用【安全设置】页面的重定向 URL。

image.png

凭证里列出的 Scop 权限，需要在飞书应用的【权限管理】页面逐条开通。

image.png

最后去【版本管理与发布】提交应用发布，审核通过，n8n 里就能正常操作飞书多维表格了。

image.png

## 3. 工作流搭建

完整链路见下图：

image.png

**开始节点**：选手动触发。点【Excute workflow】后流程启动。

**HTTP Request（拉取 WeWe-RSS 数据）**：在开始节点后点【+】添加。

Method 选 GET

URL 填 http://host.docker.internal:4000/feeds/all.atom?title_include=n8n ，含义是只取标题里带 n8n 的文章。

image.png

**XML（XML 转 JSON）**：在 HTTP Request 后点【+】添加 XML 节点。

Mode 选 XML to JSON

Property Name 填 data

image.png

**Edit Fields（摘出文章主体）**：在 XML 节点后点【+】添加。它的任务是把文章主体抽出来，包括作者名、标题、文章链接、发布时间。

image.png

**Code in JavaScript（拼装对象）**：在 Edit Fields 后点【+】添加。作用是把作者名、标题、链接、发布时间这几项重新组合成一个新对象。

image.png

源代码：

```
const inputData = $input.first().json;

const entries = inputData.feed.entry;

const results = entries.map(item => {

  const formattedTime = item.updated.replace('T', ' ').substring(0, 19);

  return {

    json: {

      title: item.title._,

      link: item.link.href,

      author: item.author.name,

      publish_time: formattedTime 

      }

  };

});

return results;
```

**Edit Fields（单独取出链接）**：再接一个 Edit Fields 节点，专门把文章链接拎出来，交给 Coze 工作流去抓取和解析正文。

image.png

**HTTP Request（调 Coze 工作流做提取与解析）**：在 Edit Fields 后点【+】添加 HTTP Request，用来调用 Coze 工作流的 API。

Method 选 POST

URL 填 https://api.coze.cn/v1/workflow/run

Authentication 选 Generic Credential Type

Generic Auth Type 选 Bearer Auth

Bearer Auth 里填 Coze 工作流的凭证

打开 Send Headers，按下图填写：Name 为 Content-Type，Value 为 application/json

打开 Send Body，Body Content Type 选 JSON，Specify Body 选 Using JSON，请求体写：

```
{

  "workflow_id": "你的工作流id",

  "parameters": {

    "input": "{{ $json.link }}"

  }

}
```

image.png

Coze 那边的工作流也摊开给你看，它的运行逻辑是四步：接住文章链接 → 靠 LinkReaderPlugin 插件拿到标题和正文 → 清洗数据、剔除无意义文字 → 基于对标账号的正文与标题做拆解，输出写作思路和建议。

image.png

**Merge**：调用 Coze 的 HTTP Request 与封装对象的 Code 节点后面都要接一个 Merge，用来承接两边的结果数据。

image.png

**Code in JavaScript（转成飞书多维表格吃得下的格式）**：Merge 之后点【+】添加，把前面产出的数据改造为多维表格的字段结构。

image.png

源代码：

```
const results = items.map(item => {

  const input = item.json;

  const innerData = input.data || {};

  return {

    json: {

      "账号名称": input.author,

      "文章标题": input.title,

      "原文链接": input.link,

      "原文": innerData.content,       

      "文章分析": innerData.suggest,   

       "发布时间": innerData.publish,

    }

  };

});

return results;
```

**写入飞书（Bitable:table:record:add bitable）**：最后点【+】添加飞书节点的 Bitable:table:record:add bitable。

用户级别凭证选前面建好的飞书凭证

Operation 选新增记录

多维表格 Token 和 id 填自己表格的值。举个例子，我的多维表格链接是 https://pa23ntdf1gf.feishu.cn/base/EgCybUB87aXJWQsWpv3c5kmqnWc?table=tbl1FkZMiEneiOvX&view=vewjxGPL80 ，那么 token 就是 EgCybUB87aXJWQsWpv3c5kmqnWc，表格 id 为 tbl1FkZMiEneiOvX&view=vewjxGPL80。

请求体 JSON 填 {{ JSON.stringify({ "fields": $json }) }}

image.png

到这儿，整条工作流的每个环节都拆完了，手痒的朋友可以直接照着实操一遍。

## 4. 结语

至此，一条把 WeWe-RSS 取数、Coze 智能解析、n8n 自动调度、飞书数据沉淀串起来的全自动流水线就成型了。它远不止是个搬运文章的工具，而是我们搭建私有内容库的第一块砖。表格里的对标文章攒得越多，配合飞书自带的仪表盘（Dashboard），爆款的门道会看得越清楚；再往前一步，甚至能用 AI 训出一个更懂你调性的写作搭子。

image.png