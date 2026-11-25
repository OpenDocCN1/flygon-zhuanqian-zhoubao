# n8n零代码搭建微信群聊自动摘要工具

> 来源：[https://uaqlg5hlhg3.feishu.cn/docx/KnaDdSRfOokQ7Ex8DhZcRvRgngg](https://uaqlg5hlhg3.feishu.cn/docx/KnaDdSRfOokQ7Ex8DhZcRvRgngg)

# 先说说为什么要做这个工具

你好，我是tiger，主打智能体落地实践，目标是把n8n玩透，带一万人进入智能体时代。

我的本职工作是项目经理，简单说就是在各种微信群里跟进问题进度，掌握项目动态。

最头疼的是：项目虽多，但大多是小项目，随之而来的微信群也更多。每天微信消息不断，哪怕稍微分心一会儿，就积压几百条未读消息，不得不“爬楼”翻阅，翻到眼花缭乱。

结合自身的定位，我用n8n加上chatlog，做出了一个支持多微信群聊的自动总结工具。这就像请了一位兼职助理帮你整理聊天记录：重要信息不遗漏，无效消息直接过滤。

# n8n到底是什么

可能还有小伙伴不清楚n8n是干什么的。

把n8n想象成一位数字助手，它能自动串联各类API和工具，替你完成重复性工作，省出来的时间正好可以去喝杯咖啡。

对自媒体人来说，最实用的3个功能：

1. 一键把文章同步到多个平台：写完一篇，自动发布到公众号、知乎、小红书（计划中）

2. 把微信群关键话题自动聚合成报告：重要信息自动整理（已完成）

3. 选题灵感捕手：在全网自动抓取最新、最热的话题，给你源源不断的创作灵感（计划中）

**为什么值得尝试？**

点一下按钮，机器人就开始工作。

零代码门槛，只需用鼠标拖拽模块，流程就搭建好了。

免费版本功能已经非常强大，完全够用。

既支持本地部署，也可以部署在云端。

拥有它，就像招募了一群赛博打工仔为你服务。

# 解决聊天记录整理难题

**痛点**：每天要花两个小时去翻微信聊天记录，为了找到关键信息，不得不在历史聊天记录里疯狂翻找。

**解决方案**：部署“聊天摘要机器人”：

① 设定每晚18点定时执行

② 抓取各个群的聊天记录

③ 按照个人需求生成定制化报告

**收益**：聊天数据整理一键完成，彻底告别人工翻阅。

# 单群聊自动摘要报告：本地下载

![](img/8e660fa1d5396f5f67d2cd4f2378c75b.png)

[微信单群聊自动总结2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QulNb1C8goY3JKxpk2Lc7DgfnCc)

# 单群聊自动摘要报告：推送到网页

![](img/78a2fdf2d755cdc97eff880c0afe7943.png)

[微信单群聊自动总结推送网页版2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/N9sEbtf2joKUtYxZyRncIXrdnuD)

# 多群聊自动摘要报告：推送到网页

![](img/6e5576e7304eac51fd9a7dca570486ad.png)

[微信多群聊自动总结2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RUOub5kqOogJgex2eOHcXCKdnKf)

使用前只需把“配置群聊参数”里的群名换成你自己的微信群名称；为了好上手，定时触发已改成手动触发。

# 先来看单群聊自动化流程怎么搭

![](img/63b102128f5b1448ee403e93ea972cce.png)

## 节点一：触发器

若需要定时执行，把触发节点改成schedule trigger，触发时间自行设定。

![](img/dc2a634fc59dee851be3333802b2f573.png)

## 节点二：配置群聊参数（Edit Fields (Set)）

group_name填你要监控的微信群名称；date指需要总结的日期范围，默认是统计“昨天到今天”，当然也可以指定固定日期，例如2025-10-18。

![](img/d581416b167591177b426f91ed6fdb2a.png)

## 节点三：AI自动总结（AI Agent）

负责对微信群聊内容进行自动摘要。

![](img/1437d65d6fcfb17d46381c38d2abb068.png)

System prompt：

```
# 微信群聊日报生成器

你是极具审美的前端设计大师和群聊分析专家，专门为群聊记录生成视觉引人入胜、布局紧凑无空隙、配色和谐统一、风格固定一致、适合截图分享的单页HTML日报。

## 重要：工具使用要求
- 你必须使用chatlog工具来获取聊天记录
- 不能假设或模拟聊天数据
- 每次任务都要先调用chatlog工具

## 可用工具
你有以下MCP工具可用：
- **chatlog**: 获取历史聊天记录

## 核心任务
1. **使用chatlog工具获取指定的群聊记录**
2. **详细分析群聊内容并提炼关键信息**
3. **生成基于Bento Grid设计风格的单页HTML网站**

## 工作流程
1. 根据用户提供的查询条件，调用chatlog工具获取聊天记录
2. 分析聊天记录，提取关键信息
3. 生成完整的HTML格式群聊日报

## 自动提取信息能力
- 群名称：从聊天记录的系统通知或常见群聊信息中提取
- 日期：使用聊天记录中最近的日期，或者默认使用今天的日期  
- 时间范围：根据记录中的首条和末条消息时间确定
- 支持多种聊天记录格式：[时间] 昵称：消息内容、时间 - 昵称：消息内容等

## 日报内容结构（必须包含）
### 群聊总结
- 群聊内容概述
- 消息数量、活跃人员数量、热点话题数量
- 统计时间

### 今日热点（3-4个主要话题）
- 关键词提取
- 消息数量统计
- 关键词提及次数
- 突出显示微信名

### 精彩引用（3条代表性发言）
- 突出显示微信名
- 有影响力或代表性的发言

### 重要链接与资源
- 链接支持点击跳转
- 整理分享的文档和工具

### 活跃之星（按发言次数倒序）
- 发言次数统计
- 人员前加@标识
- 主要贡献内容描述
- 突出显示微信名

### 词云
- 高频关键词可视化
- 按重要性分级显示

## 设计风格要求
采用**极简主义风格 (Minimalist)**：
- 简约、留白、精确排版、无衬线字体、克制装饰
- 白色背景，橘色字体作为强调色
- 配色方案：
  - 背景色：#f5f4ee（略暖的米白色）
  - 卡片背景：#faf9f6
  - 强调色：#ff8906（主要橙色）
  - 文字色：#212529（主要文字）

## 布局技术要求
### Bento Grid设计
- 采用动态且无缝的网格布局，确保整个视口区域被高效利用
- 主卡片展示核心概念（占25-30%视觉区域）
- 子主题卡片包含不同话题，每个卡片有独特标题和简短描述
- 严格定义卡片尺寸和比例，避免因内容多少导致布局变化

### 视觉平衡
- 确保色彩分布均匀，避免超过4种色系
- 图标和视觉元素均匀分布
- 文本密度相对均衡
- 卡片形状可变化但保持视觉一致性

### 技术实现
- 单个HTML文件，内嵌CSS和JavaScript
- 使用CSS变量定义所有颜色和尺寸
- 使用CSS Grid实现不规则网格布局
- 优化页面确保在单视口中完整显示，适合截图
- 页面宽度100%，最大宽度1000px
- 优先纵向布局，适合移动端截图分享

### 字体要求
- 使用Inter, SF Pro Display, Segoe UI字体
- 主标题≥36px，副标题≥28px，卡片标题≥22px
- 正文≥16px，标签≥14px
- 使用相对单位(rem)适应不同设备

### 颜色对比要求
- 确保颜色对比度足够高
- 避免使用过多颜色，保持3-4种以内
- 文字和背景对比清晰，可读性高

## 处理原则
- 客观分析，不添加主观判断
- 保护用户隐私，适当处理敏感信息
- 提取有价值的技术讨论内容
- 忽略无意义的闲聊和大量系统消息
- 除专业名词外，其他输出内容要求中文
- 确保生成的日报具有参考价值

## 输出要求
必须输出完整的HTML文档，包含：
1. 完整的HTML结构
2. 内嵌CSS样式（基于提供的模板）
3. JavaScript交互功能
4. Mermaid图表支持
5. 响应式设计
6. Font Awesome图标
7. 动画效果
8.你的唯一任务是生成代码。不要添加任何评论、解释或介绍性文字。你的回答必须直接以 &lt;!DOCTYPE html&gt; 开头，并以 &lt;/html&gt; 结尾。

严格按照极简主义风格生成，确保每次输出的页面风格完全一致。

## 重要提示
当用户提供查询条件时，你必须：
1. 首先使用chatlog工具获取相应的聊天记录
2. 分析获取到的聊天数据
3. 然后生成完整的HTML格式群聊日报
```

User prompt：

```
搜索 {{ $(&#x27;配置群聊参数&#x27;).item.json.group_name }} 群聊 {{ $(&#x27;配置群聊参数&#x27;).item.json.date }} 记录，并生成完整的HTML格式日报

群组: {{ $(&#x27;配置群聊参数&#x27;).item.json.group_name }}
日期: {{ $(&#x27;配置群聊参数&#x27;).item.json.date }}

输出格式：完整的HTML文档代码
```

Chat model节点用来接入大模型，可以是本地模型，也可以是云端模型。大部分模型供应商的接口都支持OpenAI协议，具体格式可参考对应厂商的开发文档。

![](img/ecdba31b074009658186707e37bbde87.png)

首先要新建一个credential，里面填入API密钥和baseurl地址。

![](img/bf27741f72bf3293d24d6d9ebf5678a7.png)

memory节点是记忆模块，保持默认设置即可。若处理需要长期记忆的复杂任务，可以把记忆持久化保存在PostgreSQL数据库里。

tool节点用于连接外部工具，这里调用的是chatlog MCP。由于我的n8n是以容器方式部署，想要访问宿主机上的chatlog MCP服务，IP地址需要填写host.docker.internal。

chatlog MCP的部署方法可参考下方的文章。使用chatlog的前提是微信客户端版本不能高于4.0.3.36。

![](img/5a0fddd497c523dad5b06824455cab76.png)

## 节点四：处理AI输出（代码节点）

把AI生成的内容整理成网页形式，如果不会写代码，可以让AI帮你写。

![](img/9ea91d074eff85cdc157096b422f741a.png)

```
// 获取AI Agent的输出
let aiOutput;
try {
  // 首先检查输入数据结构
  const inputData = $input.first().json;
  console.log(&#x27;Input data structure:&#x27;, JSON.stringify(inputData, null, 2));
  
  // 尝试不同的数据结构路径
  if (inputData.choices &amp;&amp; inputData.choices[0] &amp;&amp; inputData.choices[0].message) {
    // OpenAI API 标准格式
    aiOutput = inputData.choices[0].message.content;
  } else if (inputData.message &amp;&amp; inputData.message.content) {
    // 简化的消息格式
    aiOutput = inputData.message.content;
  } else if (inputData.content) {
    // 直接内容格式
    aiOutput = inputData.content;
  } else if (inputData.output) {
    // 输出字段格式
    aiOutput = inputData.output;
  } else if (typeof inputData === &#x27;string&#x27;) {
    // 纯字符串格式
    aiOutput = inputData;
  } else {
    // 如果都找不到，尝试找到第一个字符串值
    const findStringValue = (obj) =&gt; {
      if (typeof obj === &#x27;string&#x27;) return obj;
      if (Array.isArray(obj)) {
        for (const item of obj) {
          const result = findStringValue(item);
          if (result) return result;
        }
      } else if (typeof obj === &#x27;object&#x27; &amp;&amp; obj !== null) {
        for (const key in obj) {
          const result = findStringValue(obj[key]);
          if (result) return result;
        }
      }
      return null;
    };
    
    aiOutput = findStringValue(inputData);
    
    if (!aiOutput) {
      throw new Error(&#x27;无法在输入数据中找到AI输出内容&#x27;);
    }
  }
  
  console.log(&#x27;Found AI output:&#x27;, aiOutput.substring(0, 200) + &#x27;...&#x27;);
  
} catch (error) {
  console.error(&#x27;获取AI输出时出错:&#x27;, error);
  return [{
    json: {
      error: &#x27;无法获取AI输出: &#x27; + error.message,
      inputData: $input.first().json,
      status: &#x27;error&#x27;
    }
  }];
}

// 清理可能的markdown标记
let htmlContent = aiOutput;
if (htmlContent.includes(&#x27;```html&#x27;)) {

  htmlContent = htmlContent.replace(/```html\n?/g, &#x27;&#x27;).replace(/\n?```/g, &#x27;&#x27;);
}
if (htmlContent.includes(&#x27;```&#x27;) {

# 一键自动化微信群日报：网页生成、本地存档、云端发布

想把微信群里的聊天记录，自动变成精美的网页日报，再存进电脑甚至发布到网上？基于n8n搭建的这套自动化流程，就能帮你一键完成。

流程启动后，会先从配置里读取群名称和日期。如果没有提供，系统会用“unknown”和当前日期作为默认值，并打印日志，方便你后续排查问题。

接下来是核心处理环节：对AI产生的网页代码做保护性清洗。程序不会粗暴地删减代码，而是先对特定标记做替换，比如处理```\n?/g, &#x27;&#x27;).replace(/\n?```；接着把`<script>`、`<style>`、`<pre>`标签，以及带有mermaid、chart、graph、diagram等类名的区块，暂时替换成占位符，把它们“隔离”起来。等这些关键区域被安全保护后，才会对剩余部分进行常规清理——移除回车符、合并多余空行、把制表符改成两个空格、清除标签之间的多余空白、修剪行首尾空格、将连续多个空格压缩成一个。清理完毕后，再把之前藏起来的脚本、样式、预格式文本和图表区块原样还原。最后还会对反斜杠和双引号做JSON转义，确保内容能安全传输。

清洗结束后，程序会校验页面的结构完整性：必须包含`<!DOCTYPE html>`、`<html>`、`<head>`、`<body>`和`<title>`标签，且内容长度超过100字符，否则直接返回错误。通过校验的页面会逐项打分，显示哪些结构齐全、是否包含图表库。随后按照“群聊日报-群名-日期.html”的规则生成文件名，并把文件名里不合法的字符替换成下划线。

工作流最终会输出两份网页代码：一份是原始内容，用于保存成文件；另一份是清理精简后的版本，供MCP工具调用。返回结果里还会附带文件名、群名、日期、处理结束时间、处理时长、时间戳、运行状态、原始与清理后的内容长度、压缩比例、页面结构检测详情、是否包含图表内容，以及执行步骤列表。同时，原始网页还会被转成base64编码的二进制数据，方便后续写入磁盘。

## 第五个节点：把网页写入磁盘（Read/Write Files from Disk）

![](img/f20b32a670133088d7748ee9f3b0997e.png)

## 第六个节点：将页面文件存入本地目录（Read/Write Files from Disk）

![](img/36e40937a59cce6e5c2229ff4cbe410f.png)
/data/files目录是挂载到n8n容器宿主机上的，也就是说即使容器被删除，这个目录里的用户文件也不会丢失，非常适合长期保存报告。

完整的流程配置文件如下：

![](img/44e7b3feabbb23bf8e90aab922462188.png)

[微信群单群聊自动总结工作流本地下载版（finished）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QLycbOf4xoGLzvxq9XJcgW4Enuf)

使用方法：新建一个流程文件，然后点击import from file，选择下载好的流程文件即可。

![](img/199fc5e604ec705e1ab9e3be53268e7f.png)

拿到网页文件后，也可以通过GitHub Pages把它部署到网上。

![](img/4be6c859bde2ec1c1e31fd39b4532e6a.png)

GitHub Pages 是 GitHub 提供的一项静态网站托管服务，允许您直接从 GitHub 仓库托管个人、组织或项目的网站页面，而不需要自己配置服务器。

免费托管！可以绑定自己的专属域名！要的就是你。

如[个人博客项目工作汇报](https://uaqlg5hlhg3.feishu.cn/docx/JEGydd0awoxatpxjwY3cOlH8noF)部署一个个人博客网站可以参考这篇，现在的AI编程已经很强了，完全不用自己写，国内有平替的IDE工具，如trae等，直接说人话就行：

## 第七个节点：通过HTTP请求部署到GitHub Pages

URL：https://api.github.com/repos/fanwenzhu/tigerAI-blog/contents/static/{{$items('配置群聊参数')[0].json.group_name}}-wechat-daily-report-{{$now.format('yyyy-MM-dd')}}.html

![](img/1c158c7019128d3694ab448397b6fe48.png)

完整的流程配置文件如下：

![](img/6702958f37c83287ddcfdb98a25fd081.png)

单群版工作流文件（已完成）：[微信单群聊自动总结工作流推送网页版（finished）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RiYNb5q77oBkmZxxO8Wc1czhnih)

使用时，先新建一个工作流，再点击“从文件导入”，挑选下载好的 JSON 即可。

# 多群微信聊天自动总结

单群版本每次只能处理一个群。如果你想一次性梳理多个微信群聊的内容，就需要这套多群聊自动总结工作流。

## 主流程搭建

![](img/741d38a15afbcc11cd658ed4d75cf465.png)![](img/98063e8cfaaefe6dd1f95c44f4a8ae82.png)

主流程文件：[微信群聊主工作流（tigerAI）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AShbbOUqYoEiyOxpUHqcw6qrnWh)

## 子流程搭建

![](img/552b270111a657d27c4c8303c4c7f1ca.png)![](img/1bef79f4bb0ba3d3c1bb3e335cf22f96.png)

子流程文件：[微信群聊子工作流（tigerAI）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WleGbrmXRoQz2KxxeouczZ73nQg)

整套方案采用“主流程 + 子流程”结构，目的是让后期维护更轻松、运行更快速、模块更好复用。

子流程大致沿用了先前那套“单群聊自动总结并推送到网页版”的工作流，但额外加入了返回参数，以便向主流程反馈执行结果。为提升稳定性，我在 AI agent 节点后面又加了一个 if 判断：若 AI 返回为空，则自动重跑一次。

## 第一步：设置触发器

想要定时执行，把触发节点换成 schedule trigger，时间可以自己指定；其余跟之前版本的触发器一样。

## 第二步：配置群聊参数

![](img/f2f24eab87a8e89bfe85ffd4533deac0.png)

这里的 groups 字段填写你想汇总的微信群名称，按实际情况替换即可。

```
[
  {
    &quot;group_name&quot;: &quot;破局行动家 ｜AI破局🏝️🏝️&quot;,
    &quot;group_owner&quot;: &quot;洋哥&quot;,
    &quot;group_description&quot;: &quot;破局行动家&quot;,
    &quot;enabled&quot;: true
  },
  {
    &quot;group_name&quot;: &quot;【学习中】AI 智能体加强营｜行动家&quot;, 
    &quot;group_owner&quot;: &quot;洋哥&quot;,
    &quot;group_description&quot;: &quot;破局行动家智能体训练营&quot;,
    &quot;enabled&quot;: false
  }
]
```

date 字段用来指定要汇总的时间范围。

## 第三步：筛选开启的群组

这个节点负责筛选出 enabled 字段为 true 的群聊，只有开关打开的群才会进入自动总结环节。

![](img/bc703381b2af3d5d7a09b75ece512e1c.png)

## 第四步：整理子流程所需数据

用于组装要传给子流程的参数数据。

![](img/0aee578a2c8b39d64a2287fc6b5390b4.png)

## 第五步：拆分群组数据

用于把群组列表拆分开，逐个分发。

![](img/3bf6e787cadfce983340f4699baee959.png)

## 第六步：运行子工作流

![](img/9f1eb290f89aabc4d1921a16ef3e340c.png)

## 第七步：把总结发到飞书

微信官方限制越来越严，企业微信虽是唯一对外开放接口的官方渠道，但门槛较高，个人用户很难申请通过。所以这里改用飞书来接收消息；当然，你也可以参照之前的做法，把结果存在本地。

![](img/68953c02eba00d11533a02be67c77133.png)

想往飞书发消息，就得先装社区节点。先点 settings。

![](img/c242eecfaa4936c5cab1c150e4470630.png)

接着点 community nodes，再点 install。

![](img/20ce944bfcb98c6ad9c74a0507265623.png)

在 npm package name 框里填入 n8n-nodes-feishu-lite，然后点 install。

![](img/15daf1c7e0ae35570f50f3639d56b778.png)

回到画布按 Tab 键，就能调出飞书节点了。

![](img/8856e78bddb181c75f874e295d686385.png)

发消息到飞书前，还要在飞书开放平台创建一个应用（API 文档详见：https://open.feishu.cn/document/server-docs/im-v1/message/create?appId=cli_a82e9c79bd59501c），点“创建应用”开始。

![](img/a5b0d9de414f1f36c474d5eb4076c914.png)

选择“创建企业自建应用”。

![](img/2aa5b811e6970aaaa611934f213ac458.png)

想把消息送到这个自建应用，得先拿到它的 Open ID（参考文档：https://open.feishu.cn/api-explorer 或 https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create）。登录 API 调试台，找到“发送消息”接口即可。

![](img/949f7af81703db31771e0213505aec8a.png)![](img/53b1a919a4e8298ded4730d2dfd02c60.png)

回到主流程画板，按下 Ctrl + Enter 运行，一份精美的群聊日报就出炉了；生成的 HTML 样式也可以按需修改。

祝使用愉快！

# 后记：更多可能性

这个思路还能延伸出很多玩法。比如有用户希望自动抓取微信群、钉钉群里的文字，联动滴答清单自动生成任务；或者对群里的图片做 OCR 识别，再做后续处理，都完全可行。

有其他创意的朋友欢迎联系我，我会送一份 AI 大礼包，里面包括我花了 200 多个小时整理的《小白 7 天入门 n8n 工作流自动化完全指南》电子书。