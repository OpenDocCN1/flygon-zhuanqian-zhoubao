# 对标文章自动入库，爆款素材库越攒越厚

大家好，我是小肥肠。上一篇我们靠 WeWe-RSS 加 n8n，让对标账号的新文章定时落进 QQ 邮箱；至于把它改成定时触发、部署到自己服务器上每天推送，那部分留到后面的中高级课再展开。不过留言区里呼声很高的一句是啊：邮件只能"看"，看到好文还是想留住，最好顺手把它的爆款逻辑也剖开。这一篇就把这件事一次做透。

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

做公众号最磨人的环节，往往不是憋不出稿子，而是盯着对标账号找灵感时，把大把时间耗在机械的复制粘贴上。

前几期我们跑通了"对标文章自动进邮箱"这条线（WeWe-RSS + n8n 的上篇与下篇）。可朋友们的反馈很一致：光看不够，好文章得存下来，最好还能分析它凭什么爆。

所以这回不只往前迈一步，而是迈一大步——把 n8n 的自动化能力、Coze 的 AI 算力、飞书表格的数据沉淀拧成一股绳，做出一套全自动的文章采集加拆解流水线。

## 2. 开工前的准备

### 2.1. 把 WeWe-RSS 装好

WeWe-RSS 是专门做微信公众号内容聚合的工具，核心作用是把公众号文章转换成标准化的 RSS 订阅源，之后用任意第三方阅读器就能高效收取与管理。项目地址：https://github.com/cooderl/wewe-rss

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