# Obsidian 自动写笔记：n8n 实战指南



有没有过这种别扭的时刻：笔记攒了几百篇，插件也装了一长串，可一旦需求稍微刁钻些——每天定点去某个专栏蹲更新、开完会顺手把纪要归好类——翻遍社区插件市场，要么功能死板得没法改，要么压根没有对口的。

有些工具确实能把内容搬进来，但走的是它自己定好的那条路。**要是你想要一套完全由自己说了算的自动化呢？**

📌 设想几个画面：

1. 早上一睁眼，当天的日记文件已经躺在库里，日期、天气、待办框架都填好了
2. 小报童专栏一有更新，文章自动被抓下来，按你惯用的排版落成笔记
3. 要紧的邮件自动归档，按关键词分流进不同文件夹

这些活儿，现成插件一个都接不了。

而 **n8n** 搭配 Obsidian 的 **Local REST API 插件**，能把你的知识库改造成一个可以被任意程序调用的智能工作台，流程怎么走，全由你写。

完整步骤我也整理在飞书文档里：[https://rvfdqgohv5q.feishu.cn/wiki/RxoDwbSEXiZuoukLVO4cxBatnfc](https://rvfdqgohv5q.feishu.cn/wiki/RxoDwbSEXiZuoukLVO4cxBatnfc)

---

### 飞书文档内容

让 Obsidian 自动干活：n8n 搭建流程全记录（配演示视频：小报童文章同步到 Obsidian.mp4）

下面从零走一遍，目标是三件事：

把 Obsidian 和 n8n 之间的通道打通；

先验证读、写都通；

再拿“抓小报童入库”这个真实场景收尾。

## 一、给 Obsidian 装上 Local REST API

### 一）这插件到底干什么

它是社区插件里挺能打的一个，作用说白了就一句：把 HTTP 接口开出来，让外面的程序按标准 REST 的方式摆弄你的库。

相当于在 Obsidian 和外界之间搭了座桥。

### 二）装它

1、设置 → 社区插件 → 浏览

2、搜 Local REST API

3、点安装

### 三）装完要调的地方

1、把插件启用（Enable）

2、点 Options 进设置页

3、把 Enable Non-encrypted(HTTP) Server 打开

两个信息记下来：

API Key：设置页最上方，复制备用

API Endpoint：默认 http://127.0.0.1:27123/

⚠️ 关于安全：它只听本机回环地址 127.0.0.1，外网碰不到你的库，这一点比较让人放心。

### 四）能干什么

官方接口清单在这里：👉 https://coddingtonbear.github.io/obsidian-local-rest-api/

读正文、建新笔记、改旧笔记、删笔记、管文件夹、全文搜索，这些都在能力范围内。

## 二、在 n8n 里把连接建起来

### 一）先备好 Bearer Token 凭证

1、界面右上角 Create Credential

2、类型选 Bearer Auth

3、Bearer Token 填你从 Obsidian 复制来的那串 API Key

### 二）试一发：把库里的清单读出来

1、加一个 HTTP Request 节点，起名“读取知识库列表”

2、参数这么填：

Method 选 GET

URL 写 http://host.docker.internal:27123/vault/

Authentication 挂刚才那个 Obsidian 凭证

地址怎么选：n8n 跑在 Docker 里就用 host.docker.internal 顶替 127.0.0.1；本机直接装的，照写 http://127.0.0.1:27123/ 即可

3、点右上角 Execute step

通了的话会回一段 JSON，里面就是你库里全部笔记的清单。到这一步，n8n 已经握住了你知识库的入口。

## 三、造出第一篇自动笔记

读通只是热身，接着让它写。

### 一）写节点怎么配

再开一个 HTTP Request 节点，这回负责落笔。

方法改 POST，URL 给 http://host.docker.internal:27123/vault/n8n自动化测试笔记.md，认证凭证照旧选 Obsidian 那个。

Body 部分：Send Body 打开，Body Content Type 选 Raw，Content Type 填 text/plain。最关键的是正文，切到表达式模式，写入：

```markdown
# n8n 与 Obsidian 打通验证

> 落笔时刻：{{$now.format('yyyy-MM-dd HH:mm:ss')}}

## 这次要确认什么

借工作流跑一遍 Local REST API 的写入通道，为后面的自动化知识管理铺路。

## 接下来想做的

- [ ] 把 Obsidian API 的其余能力摸一遍
- [ ] 让小报童文章自己进库
- [ ] 试试批量建笔记的性能

## 技术要点

1. **认证**：Bearer Token
2. **格式**：Markdown
3. **编码**：UTF-8
4. **端点**：http://127.0.0.1:27123/

## 下一步

再往上加文件夹管理、笔记更新、搜索这些玩法，最终目标是整条自动化知识管理链路。
```

配好点 Execute step。

### 二）去库里对一眼

切回 Obsidian，n8n自动化测试笔记.md 已经躺在那儿了。

### 三）再进一步：每天自动生成当日框架

手动建会了，接着让它自己按点开工——每天早上给你铺好当天的记录骨架，天气也能顺手塞进去。

1、只要骨架：极简版

新建工作流，先放 Schedule Trigger，再接一个 HTTP Request，URL 里的日期要动态算：

http://host.docker.internal:27123/vault/每日记录/{{$now.format('yyyy')}}/{{$now.format('MM')}}/{{$now.format('yyyy-MM-dd')}} 每日记录.md

年份会自动变成文件夹，落点是 每日记录/2025/10/2025-10-05 每日记录.md 这种结构。

Body 可以这么写：

```markdown
---

date: {{$now.format('yyyy-MM-dd')}}
tags: 
  - 每日记录
created: {{ $now.format('yyyy-MM-dd hh:mm:ssa') }}

---

> 📅 {{$now.format('yyyy年MM月dd日 EEEE', 'zh-CN')}}

## 🌅 今天要做的
- [ ] 

## 📚 学到的
## 💼 工作流水
## 🌙 收个尾
---
**本文件生成于 {{$now.format('HH:mm:ss')}}**
```

2、加天气：进阶版

想更聪明点，就把实时天气接进来，多几个节点：

1）触发器后面挂 Set，把城市写死

2）再加 AI Agent，底下连三个子节点：

DeepSeek Chat Model 负责生成语言

高德地图 MCP 供天气数据

结构化输出解析器负责把预报整成固定格式

User Prompt 参考：

```
根据下面的天气数据，写一段个性化播报：

城市：{{ $json.city || '温州' }}
查询时间：{{ $json.request_time }}

内容需要覆盖：
1. 🌤️ 白天概况
2. 🌡️ 气温与体感
3. 👔 穿什么
4. 🚗 出门注意
5. 💡 生活小提示

要求：语气亲切好读，建议要能用上，配 emoji，篇幅 200-300 字。
```

System Prompt 参考：

```
你是一位会讲人话的天气播报员，擅长把干巴巴的数据翻译成暖心又实用的生活建议，语气温和友好。
```

3）最后写库时把结果引进来：

```markdown
---

date: {{$now.format('yyyy-MM-dd')}}
tags: 
  - 每日记录
created: {{ $now.format('yyyy-MM-dd hh:mm:ssa') }}

---

> 📅 {{$now.format('yyyy年MM月dd日 EEEE', 'zh-CN')}}

## 🌤️ 天气
{{ $json.output.formatted_report }}

## 🌅 今天要做的
- [ ] 

## 📚 学到的
## 💼 工作流水
## 🌙 收个尾
---
**本文件生成于 {{$now.format('HH:mm:ss')}}**
```

把工作流右上角的 Active 打开。此后每天七点，库里自动多出一篇日期、天气、骨架都齐活的当日记录，你只管往里填。

想再加健康打卡、习惯追踪、每日金句，照这个套路接就行。方法一旦通了，什么信息都能自动流进来——任何时间、任何触发条件、任何数据源，n8n 都能替你建笔记。

## 四、实战：小报童文章自己入库

读写都验证过了，来点真能用的：把小报童专栏的文章自动搬进知识库。

### 一）怎么拆这条流程

我之前写过《用 n8n + Crawl4AI 一键下载小报童专栏》，抓取那段可以复用。这次改动只有一处：抓到的内容不再落地成本地文件，而是直接写进 Obsidian。

三段来看：

配置与抓取（绿）：填专栏参数，Crawl4AI 批量取文

文章处理（蓝）：拆开列表，判断哪篇要抓

写入 Obsidian（紫）：HTML 转 Markdown，直接入库

### 二）旧流程怎么改

已有抓取工作流的话，把“存本地文件”那段换成“写 Obsidian”就行。改动点落在 HTML 转 Markdown 之后，那里要接上新逻辑去调 Obsidian 接口。

### 三）处理文件信息

在转换节点后面补一个 Code 节点，专门算路径和文件名：

```javascript
// 取出标题与正文
let title = $input.first().json.title;

// 标题缺失时兜底
if (!title) {
  const articleId = $input.first().json.id;
  title = articleId ? `文章_${articleId}` : `未命名文章_${Date.now()}`;
}

// 洗掉文件名里的非法字符
const safeTitle = title.replace(/[\/\\?%*:|"<>]/g, '_');
const markdown = $input.first().json.data;

// 从链接里抠出专栏标识
function extractColumnId(targetUrl) {
  const match = targetUrl.match(/\/p\/([^\/]+)\/?$/);
  return match ? match[1] : 'unknown';
}

const targetUrl = $('配置专栏参数').first().json.target_url;
const outputBasePath = $('配置专栏参数').first().json.output_base_path;
const columnId = extractColumnId(targetUrl);

// 拼出完整落点（目录结构可自行调整）
const filePath = `${outputBasePath}/${columnId}/${safeTitle}.md`;

return {
  json: {
    title: safeTitle,
    markdown: markdown,
    filePath: filePath
  }
};
```

它干了三件事：拿到标题和 Markdown 正文；把标题里的特殊符号清掉，换来一个安全文件名；拼出完整路径（我这里统一归到 小报童专栏 目录下）。

### 四）写入节点

收尾再放一个 HTTP Request。方法 POST，URL 走表达式：http://host.docker.internal:27123/vault/{{$json.filePath}}，路径由上一个节点动态给。

Body：Send Body 打开，Body Content Type 选 Raw，Content Type 填 text/plain，正文写表达式 {{$json.markdown}}，前面处理好的内容就进去了。

到这儿整条链路成型。

### 五）跑一遍看结果

点 Execute Workflow。它会依次完成：从 Crawl4AI 拿专栏文章列表 → 逐篇循环 → HTML 转 Markdown → 落进 Obsidian 的 小报童专栏 文件夹。

几秒后切到 Obsidian，那个文件夹里已经整整齐齐排好了文章。全是标准 Markdown，能读能改，双向链接和标签也照样能用。

### 六）还能再打磨

1、补元数据

入库前给每篇加一段 YAML Front Matter：

```markdown
---

title: {{文章标题}}
source: 小报童
column: {{专栏名称}}
created: {{抓取时间}}
tags: 
  - 小报童
  - 自动采集

---

{{文章内容}}
```

2、别重复抓

写之前先 GET 一下：http://host.docker.internal:27123/vault/{{$json.filePath}。回 404 说明还没这篇，可以建；回 200 说明在了，跳过或者更新都行。

3、让它定时自己跑

把触发方式换成定时，工作流就能按你定的节奏自动开工，不用每次手点。

一句话收尾：把这条通道搭通之后，你的知识库就不再是个只会被动接收的仓库，而是能被程序随时调用的工作台。

让 Obsidian 笔记库自动扩充

先在采集流程的最前面放一个定时触发器（Schedule Trigger），把执行周期设成每天一次，文章采集就能全程无人值守。

五、总结复盘

把整个搭建过程拆开来看，其实只做了三件事：

先装 Local REST API 插件，给 Obsidian 打开数据入口；
接着在 n8n 里完成身份验证，把两端连通起来；
最后调整原有流程，把抓取到的内容直接写进笔记库，而不是存成设备里的文件。

工具是手段，思维才是核心。一旦掌握这套操作逻辑，Obsidian 就能接入任意信息源：

• 清晨自动产出日记框架和待办事项；
• 订阅源里的内容自动归类入库；
• 会议记录经 API 接口存入；
• 关键邮件一键存进笔记条目；
• 数据库按周期导出，再制成报表。

小报童内容的自动获取，仅是其中一个应用场景。🛰️订阅号、知乎上的专栏、Medium，乃至自建数据库，只要能获取数据，就能实现直接写入 Obsidian。

学会之后，你可以按实际需求自由组合，衍生出多种玩法。你的笔记库不再需要人工逐条维护，而是一个能够自主扩充的动态知识网络。