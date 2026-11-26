# N8N+Reddit：自动采海外需求，数据直存飞书多维表格

你好，我是 XXX，RPA教练兼AI智能体教练，长期钻研N8N、RPA、AI智能体和AI编程等提效工具，也是本次“破局行动智能体进阶营”的教练。

最近洋哥反复提到Reddit，出于好奇我去逛了逛，意外发现Reddit才更接近这个世界的真实样子。把它和国内的微博、知乎、豆瓣放在一起对比，差距非常明显。平台上有35万个兴趣社区，无论你想找什么创意、需求或有趣内容，几乎都能找到，非常值得深挖。感谢洋哥带来的这个信息差，大家有空一定去看看。

我用N8N搭建了一套工作流，可以深入Reddit的任意子版块，抓取指定关键词下的热门帖子，再通过AI翻译和提炼，方便查阅和研究。下面就直接进入实操。

Go，Go，Go。

---

## 为什么Reddit是出海挖掘需求的好地方

Reddit不是一个单一的大社区，而是无数个独立小社区的集合。它的内容不靠编辑推荐，完全靠用户民主投票决定；每个子社区的氛围和文化也由成员自己塑造。因为这种去中心化的特点，Reddit既是获取深度、前沿信息的天堂，也可能混杂一些低质内容，但整体上是一个非常活跃的互联网缩影，能听到全世界的声音。

我曾用DeepSeek把Reddit和知乎、豆瓣、微博做过对比，结论很明确：Reddit在信息质量和讨论氛围上甩对方几条街。这也是为什么很多大佬都在重视它的原因。

## 我是如何利用Reddit获取高质量信息的

比如我想了解N8N子频道里关于YouTube的讨论，我会设置关键词，筛选最近半年内、点赞数超过50的帖子，然后用AI翻译并整理，生成一份包含前景和可行性分析的报告，最后保存到多维表格里，方便后续研究。

同样的方法，我也可以抓取r/startup下的创业信息，或者任何你感兴趣的主题。只要自定义关键词和子频道，就能把全球的第一手信息翻译、提炼后存入飞书，随时查阅。是不是很酷？

---

## N8N工作流搭建步骤

下面是具体的搭建流程，建议照着一步步操作。

### 1. 对话启动节点
点击➕号，在搜索框输入“chat”，选中对应的触发器节点。

### 2. 获取关键词节点
再点➕号，输入“edit”，选中编辑控件，用来设置你要搜索的关键词。

### 3. Reddit关键词搜索节点
添加Reddit节点，搜索“reddit”并选中，然后选择“Search for a post”。

配置项说明：
- 凭证：需要先配置Reddit凭证（下面会详细说明）。
- 频道范围：选择子频道，而不是全站。
- 子频道名：示例中我填的是“startup”。
- 数据限制：最多抓取100条。
- 排序方式：按热点排序。
- 搜索关键词：填入你要追踪的词。
- 操作类型：选择“搜索”。

#### 如何获取Reddit Client ID和Client Secret
打开N8N官方关于Reddit凭证的文档页面，搜索“Generate both by creating a third-party app”，点击蓝色的third-party app链接进入新页面，继续点击third-party app，就能获取你的Client ID和Client Secret。把两者填入N8N的凭证设置里即可。

### 4. IF筛选节点
添加一个IF节点，设置以下筛选条件：
- 文本内容不为空；
- 点赞数大于30；
- 发布时间在最近12个月内。

### 5. 提炼数据节点
添加另一个Edit节点，对筛选后的数据进行字段提炼。

### 6. AI分析提炼节点
添加AI节点，选择AI Agent，把数据拖入其中。

提示词示例：
把原文{{ $('Search for a post').item.json.selftext }}翻译成中文作为新内容new_content；
总结内容，提炼需求；
分析可行性feasibility；
分析前景prospect；
把标题{{ $json["标题"] }}翻译成中文标题。

大模型可以自由选择，我这里用的是DeepSeek。有关模型接入可参考之前的N8N入门指南。

开启“Require Specific Output Format”开关，点击Output Parser，使用相同的提示词结构化输出，确保字段能被后续节点正确解析。

### 7. 飞书新增记录节点
注意：N8N必须是本地部署或自建服务器部署，网页版N8N不支持安装社区节点。

如果你还没安装飞书社区节点，请按以下步骤操作：
1. 打开n8n主页，点击左下角Settings；
2. 进入Community Nodes，点击Install；
3. 选择Browser；
4. 搜索框输入feishu，复制节点标识；
5. 粘贴节点，同意条款，完成安装。

安装好飞书节点后：
- 再次点➕号，输入feishu，选中飞书Node，点击“新增记录”。
- 在飞书云盘里创建一个多维表格，然后在“更多”里关联应用并添加应用。
- 你可以参考我的“Reddit研究所”模板结构建立表格。
- 从多维表格浏览器地址栏获取多维表格Token（TableToken）和表格ID（TableId）。Open ID和唯一标识可以不用管。

#### 请求体JSON配置
在节点中配置字段映射，示例如下（每个字段后面记得补上toJsonString()）：

{
  "fields": {
    "采集关键词": {{ $('分割提取关键词').item.json['搜索关键词'].toJsonString() }},
    "新内容": {{ $json.output['新内容'].toJsonString()}},
    "前景": {{ $json.output['前景'].toJsonString() }},
    "可行性": {{ $json.output['可行性'].toJsonString() }},
    "子频道": {{ $('Edit Fields').item.json['频道'].toJsonString() }},
    "原文本": {{ $('Edit Fields').item.json['原文本'].toJsonString() }},
    "评论数量": {{ $('Edit Fields').item.json['评论数量'].toJsonString() }},
    "发布时间": {{ $('Edit Fields').item.json['发布时间'].toJsonString() }},
    "点赞量": {{ $('Edit Fields').item.json['点赞量'].toJsonString() }},
    "标题": {{ $('Edit Fields').item.json['标题'].toJsonString() }},
    "超链接": {
      "text": {{ $json.output["中文标题"].toJsonString()}},
      "link": {{ $('Edit Fields').item.json['链接'].toJsonString() }}
    }
  }
}

字段名称要和你多维表格里的列名一一对应。

---

## 测试验证

在输入端填入“N8N#Youtube”，就能抓取N8N子频道下与YouTube相关的内容；  
填入“vibecoding#claudeCode”，则能获取vibecoding频道下关于claudeCode的帖子。

运行节点，检查飞书多维表格，数据应该已经完整出结果了。

---

以上就是完整实操流程，你也可以动手试试！

最后报个喜：我之前写的N8N入门贴获得过万次阅读，非常感谢洋哥和“破局”平台的支持。破局行动智能体N8N进阶营即将开营，我把过往的N8N长文和短文教程都整理好了，都是保姆级、可直接上手实操的内容，感兴趣的同学可以点赞收藏，方便随时查阅。