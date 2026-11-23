# 手把手教你使用n8n自动总结微信群聊信息

> 来源：[https://uaqlg5hlhg3.feishu.cn/docx/KnaDdSRfOokQ7Ex8DhZcRvRgngg](https://uaqlg5hlhg3.feishu.cn/docx/KnaDdSRfOokQ7Ex8DhZcRvRgngg)

#### 大家好，我是tiger，定位于智能体的行动家。立志成为n8n大师，带领1万人走进智能体时代！

# 前言

我的本职工作是项目经理，其实就是在各个微信群里跟进一下问题的进度，项目情况怎么样了？

首先要解决的烦恼就是由于项目多，都TM是小项目，微信群就更多了，每天微信的消息就闪个不停，一会儿不看，就几百条，爬楼爬到眼冒金星。结合自身的定位，我用n8n+chatlog实现了多微信群聊的自动总结工具，就像请了个兼职助理帮你整理聊天记录，重要信息不遗漏，无效消息直接过滤。

# n8n是啥？

可能有小伙伴不知道啥是n8n。

**n8n就像你的**"智能小管家"，能把各种API和工具自动连接起来干活，不用你手动操作，省下来的时间喝杯咖啡不香吗？

对咱们自媒体人最有用的3个功能：

1.  多平台内容一键分发：写一篇文章，自动同步到公众号、知乎、小红书（计划实现中）

1.  个人微信群消息自动汇总：微信群重要信息自动整理成报告（已实现）

1.  选题小能手：去全网自动获取最新、最热的话题为你提供源源不断的灵感（计划实现中）

**为什么一定要试试？**

你只需点一下这个按钮，机器人就开始工作啦！

完全不用写代码！鼠标拖拖拽拽就能搭好流程，

免费版就够用，功能异常强大。

既能在本地跑，也能在云上跑。

有了它，你就相当于请了N个赛博牛马为你打工。

# 数据整理场景

**痛点**：每天花2小时翻阅微信聊天信息，为了查找重要信息疯狂翻阅过往的聊天记录

**解决方案**：配置"聊天总结机器人"：

① 设定每天18:00自动运行

② 抓取各群聊聊天数据

③ 根据自己的需求生成定制的报告

**收益**：聊天数据整理一键运行，无需人工翻阅

# 效果展示（微信单群聊自动总结报告下载到本地）

![](img/8e660fa1d5396f5f67d2cd4f2378c75b.png)

[微信单群聊自动总结2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QulNb1C8goY3JKxpk2Lc7DgfnCc)

# 效果展示（微信单群聊自动总结报告推送到网页）

![](img/78a2fdf2d755cdc97eff880c0afe7943.png)

[微信单群聊自动总结推送网页版2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/N9sEbtf2joKUtYxZyRncIXrdnuD)

# 效果展示（微信多群聊自动总结报告推送到网页）

![](img/6e5576e7304eac51fd9a7dca570486ad.png)

[微信多群聊自动总结2.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RUOub5kqOogJgex2eOHcXCKdnKf)

你需要做的是修改“配置群聊参数”里的群聊名称改成你自己的微信群聊名称，为了简化操作，已经将定时器触发更换为手动触发。

# 先从微信单群聊工作流开始

![](img/63b102128f5b1448ee403e93ea972cce.png)

## 第一个节点：触发器

如果是需要定时执行，则将触发器更换为schedule trigger，触发时间可以自己指定。

![](img/dc2a634fc59dee851be3333802b2f573.png)

## 第二个节点：配置群聊参数（Edit Fields (Set)）

group_name就是微信群聊的名称

date就是要总结的日期，此处的日期是总结昨天到今天的。也可以固定日期如：2025-10-18

![](img/d581416b167591177b426f91ed6fdb2a.png)

## 第三个节点：自动总结（AI agent）

用于对微信群聊自动总结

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

Chat model就是要连接的大模型，可以是本地的，也可以是在线的。很多大模型厂商的接口都兼容OpenAI格式，一般在模型厂商的开发文档中会有说明。

![](img/ecdba31b074009658186707e37bbde87.png)

先创建credential，配置好 API 密钥和baseurl

![](img/bf27741f72bf3293d24d6d9ebf5678a7.png)

memory就是记忆，默认的就行。如果需要长期记忆的复杂任务，可以将记忆持久化存储在 PostgreSQL 数据库中。

tool就是要连接的工具，此处调用的是chatlog MCP。因为我的n8n是容器部署的，为了访问宿主机的chatlog MCP服务，ip地址要填：host.docker.internal。

如何部署chatlog MCP可以看下面这篇文章。要使用chatlog，微信的客户端最高支持到4.0.3.36。

![](img/5a0fddd497c523dad5b06824455cab76.png)

## 第四个节点：处理AI输出（code）

将AI输出的内容整理成网页格式，不会写的话就让AI写。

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
if (htmlContent.includes(&#x27;```&#x27;)) {
  htmlContent = htmlContent.replace(/```\n?/g, &#x27;&#x27;).replace(/\n?```/g, &#x27;&#x27;);
}

// 获取群聊名称和日期（从工作流输入或设置默认值）
const groupName = $(&#x27;配置群聊参数&#x27;)?.item?.json?.group_name || &#x27;unknown&#x27;;
const date = $(&#x27;配置群聊参数&#x27;)?.item?.json?.date || new Date().toISOString().split(&#x27;T&#x27;)[0];

console.log(&#x27;群聊信息:&#x27;, { groupName, date });

// 🔥 改进：智能HTML内容清理 - 保护图表和脚本内容
console.log(&#x27;开始HTML清理，原始长度:&#x27;, htmlContent.length);

// 智能清理HTML内容，保护重要的代码区域
const smartCleanHtmlForMCP = (html) =&gt; {
  // 1. 首先保护重要的代码区域
  const protectedSections = [];
  let cleanedHtml = html;
  
  // 保护 script 标签内容（包括 mermaid, chart.js 等）
  cleanedHtml = cleanedHtml.replace(/&lt;script[^&gt;]*&gt;[\s\S]*?&lt;\/script&gt;/gi, (match, offset) =&gt; {
    const placeholder = `__PROTECTED_SCRIPT_${protectedSections.length}__`;
    protectedSections.push(match);
    return placeholder;
  });
  
  // 保护 style 标签内容
  cleanedHtml = cleanedHtml.replace(/&lt;style[^&gt;]*&gt;[\s\S]*?&lt;\/style&gt;/gi, (match, offset) =&gt; {
    const placeholder = `__PROTECTED_STYLE_${protectedSections.length}__`;
    protectedSections.push(match);
    return placeholder;
  });
  
  // 保护 pre 标签内容（可能包含图表定义）
  cleanedHtml = cleanedHtml.replace(/&lt;pre[^&gt;]*&gt;[\s\S]*?&lt;\/pre&gt;/gi, (match, offset) =&gt; {
    const placeholder = `__PROTECTED_PRE_${protectedSections.length}__`;
    protectedSections.push(match);
    return placeholder;
  });
  
  // 保护具有特殊class的div（如mermaid图表容器）
  cleanedHtml = cleanedHtml.replace(/&lt;div[^&gt;]*class=&quot;[^&quot;]*(?:mermaid|chart|graph|diagram)[^&quot;]*&quot;[^&gt;]*&gt;[\s\S]*?&lt;\/div&gt;/gi, (match, offset) =&gt; {
    const placeholder = `__PROTECTED_CHART_${protectedSections.length}__`;
    protectedSections.push(match);
    return placeholder;
  });
  
  // 2. 对其余内容进行清理
  cleanedHtml = cleanedHtml
    // 只清理普通的换行符和制表符，但保留必要的格式
    .replace(/[\r]/g, &#x27;&#x27;)           // 移除回车符
    .replace(/\n\s*\n/g, &#x27;\n&#x27;)      // 将多个换行合并为一个
    .replace(/\t/g, &#x27;  &#x27;)           // 将制表符转换为两个空格
    // 清理HTML标签间的多余空格，但不影响文本内容
    .replace(/&gt;\s+&lt;/g, &#x27;&gt;&lt;&#x27;)
    // 清理行首行尾空格
    .replace(/^\s+|\s+$/gm, &#x27;&#x27;)
    // 将多个连续空格合并，但保留单个换行
    .replace(/ +/g, &#x27; &#x27;);
  
  // 3. 恢复受保护的内容
  protectedSections.forEach((section, index) =&gt; {
    const scriptPlaceholder = `__PROTECTED_SCRIPT_${index}__`;
    const stylePlaceholder = `__PROTECTED_STYLE_${index}__`;
    const prePlaceholder = `__PROTECTED_PRE_${index}__`;
    const chartPlaceholder = `__PROTECTED_CHART_${index}__`;
    
    cleanedHtml = cleanedHtml.replace(scriptPlaceholder, section);
    cleanedHtml = cleanedHtml.replace(stylePlaceholder, section);
    cleanedHtml = cleanedHtml.replace(prePlaceholder, section);
    cleanedHtml = cleanedHtml.replace(chartPlaceholder, section);
  });
  
  // 4. 最后只对JSON传输做必要的转义
  return cleanedHtml
    .replace(/\\/g, &#x27;\\\\&#x27;)    // 转义反斜杠
    .replace(/&quot;/g, &#x27;\&quot;&#x27;);     // 转义双引号
};

// 应用智能清理
const originalHtmlContent = htmlContent;
htmlContent = smartCleanHtmlForMCP(htmlContent);

console.log(&#x27;智能HTML清理完成&#x27;);
console.log(&#x27;- 原始长度:&#x27;, originalHtmlContent.length);
console.log(&#x27;- 清理后长度:&#x27;, htmlContent.length);
console.log(&#x27;- 节省空间:&#x27;, originalHtmlContent.length - htmlContent.length, &#x27;bytes&#x27;);

// 检查是否包含图表相关内容
const hasCharts = originalHtmlContent.match(/(mermaid|chart\.js|echarts|d3\.js|plotly|canvas|svg)/i);
if (hasCharts) {
  console.log(&#x27;✅ 检测到图表内容，已应用保护性清理&#x27;);
} else {
  console.log(&#x27;ℹ️ 未检测到图表内容&#x27;);
}

// 验证HTML文档完整性
if (!htmlContent.includes(&#x27;&lt;!DOCTYPE html&gt;&#x27;)) {
  console.error(&#x27;AI输出不是完整的HTML文档&#x27;);
  return [{
    json: {
      error: &#x27;AI输出不是完整的HTML文档&#x27;,
      receivedContent: htmlContent.substring(0, 500),
      status: &#x27;error&#x27;
    }
  }];
}

// 额外的HTML内容验证
const validateHtml = (html) =&gt; {
  const checks = {
    hasDoctype: html.includes(&#x27;&lt;!DOCTYPE html&gt;&#x27;),
    hasHtmlTag: html.includes(&#x27;&lt;html&#x27;) &amp;&amp; html.includes(&#x27;&lt;/html&gt;&#x27;),
    hasHeadTag: html.includes(&#x27;&lt;head&#x27;) &amp;&amp; html.includes(&#x27;&lt;/head&gt;&#x27;),
    hasBodyTag: html.includes(&#x27;&lt;body&#x27;) &amp;&amp; html.includes(&#x27;&lt;/body&gt;&#x27;),
    hasTitle: html.includes(&#x27;&lt;title&#x27;),
    isNotEmpty: html.length &gt; 100,
    hasChartLibraries: /(?:mermaid|chart\.js|echarts|d3\.js|plotly)/i.test(html)
  };
  
  const passed = Object.values(checks).filter(Boolean).length;
  const total = Object.keys(checks).length;
  
  console.log(&#x27;HTML验证结果:&#x27;, checks);
  console.log(`HTML质量评分: ${passed}/${total}`);
  
  return { checks, score: passed / total };
};

const validation = validateHtml(htmlContent);

// 生成文件名 - 使用群聊名称和日期
const filename = `群聊日报-${groupName}-${date}.html`;
const safeFilename = filename.replace(/[^a-z0-9\u4e00-\u9fa5_\-\.]/gi, &#x27;_&#x27;);

console.log(&#x27;文件名生成:&#x27;, { 
  original: filename, 
  safe: safeFilename,
  groupName: groupName,
  date: date 
});

// 生成清理后的HTML用于MCP工具
const mcpReadyHtml = htmlContent;

// 计算处理时长
let processDuration = null;
try {
  const startTime = $now;
  if (startTime) {
    const startDate = new Date(startTime);
    const endDate = new Date();
    // 计算秒数差
    processDuration = Math.round((endDate - startDate) / 1000);
  }
} catch (e) {
  console.log(&#x27;计算处理时长失败:&#x27;, e.message);
  processDuration = null;
}


// 返回处理结果 - 包含两个版本的HTML
return [{
  json: {
    // 原始HTML（用于文件保存）
    htmlContent: originalHtmlContent,
    // 清理后的HTML（用于MCP工具调用）
    mcpHtmlContent: mcpReadyHtml,
    // 文件信息 - 使用群聊名称
    filename: safeFilename,
    originalFilename: filename,
    groupName: groupName,
    date: date,
    process_end_time: $now.toISO(),
    process_duration: processDuration,
    timestamp: new Date().toISOString(),
    status: &#x27;success&#x27;,
    // 统计信息
    originalContentLength: originalHtmlContent.length,
    cleanedContentLength: mcpReadyHtml.length,
    compressionRatio: ((originalHtmlContent.length - mcpReadyHtml.length) / originalHtmlContent.length * 100).toFixed(2) + &#x27;%&#x27;,
    // HTML质量信息
    htmlValidation: validation,
    hasChartContent: hasCharts !== null,
    // 调试信息
    processingSteps: [
      &#x27;✅ AI输出解析成功&#x27;,
      &#x27;✅ Markdown清理完成&#x27;, 
      &#x27;✅ 智能HTML清理完成（保护图表）&#x27;,
      &#x27;✅ MCP格式优化完成&#x27;,
      `✅ HTML验证完成 (${(validation.score * 100).toFixed(1)}%)`,
      `✅ 文件名生成完成: ${safeFilename}`
    ]
  },
  binary: {
    data: {
      data: Buffer.from(originalHtmlContent, &#x27;utf8&#x27;).toString(&#x27;base64&#x27;),
      mimeType: &#x27;text/html&#x27;,
      fileName: safeFilename,
      fileExtension: &#x27;html&#x27;
    }
  }
}];
```

## 第五个节点：保存生成好的HTML文件（Read/Write Files from Disk）

![](img/f20b32a670133088d7748ee9f3b0997e.png)

## 第六个节点：将HTML文件保存到本地目录（Read/Write Files from Disk）

/data/files 是我的n8n容器绑定的host主机目录，主要用于存放用户文件，即使容器被删，里面的文件也不会丢失。

![](img/36e40937a59cce6e5c2229ff4cbe410f.png)

完整的工作流文件如下：

![](img/44e7b3feabbb23bf8e90aab922462188.png)

[微信群单群聊自动总结工作流本地下载版（finished）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/QLycbOf4xoGLzvxq9XJcgW4Enuf)

使用方法：新建一个工作流文件，然后点击import from file，选择下载好的工作流文件即可。

![](img/199fc5e604ec705e1ab9e3be53268e7f.png)

其实我们获取了HTML文件后，也可以通过GitHub pages部署到网页上。

![](img/4be6c859bde2ec1c1e31fd39b4532e6a.png)

GitHub Pages 是 GitHub 提供的一项静态网站托管服务，它允许您直接从 GitHub 仓库托管个人、组织或项目的网站页面，而不需要自己配置服务器。

免费托管！可以绑定自己的专属域名！要的就是你。

如[个人博客项目工作汇报](https://uaqlg5hlhg3.feishu.cn/docx/JEGydd0awoxatpxjwY3cOlH8noF)部署一个个人博客网站可以参考这篇，现在的AI编程已经很强了，完全不用自己写，国内有平替的IDE工具，如trae等，直接说人话就行：

## 第七个节点：GitHub pages部署（http request）

URL：https://api.github.com/repos/fanwenzhu/tigerAI-blog/contents/static/{{$items('配置群聊参数')[0].json.group_name}}-wechat-daily-report-{{$now.format('yyyy-MM-dd')}}.html

![](img/1c158c7019128d3694ab448397b6fe48.png)

完整的工作流文件如下：

![](img/6702958f37c83287ddcfdb98a25fd081.png)

[微信单群聊自动总结工作流推送网页版（finished）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RiYNb5q77oBkmZxxO8Wc1czhnih)

使用方法：新建一个工作流文件，然后点击import from file，选择下载好的工作流文件即可。

# 微信多群聊自动总结工作流

单群聊工作流一次只能总结一个群聊。当我们需要一次总结多个微信群聊呢？就需要多群聊的自动总结工作流了。

## 主工作流

![](img/741d38a15afbcc11cd658ed4d75cf465.png)

![](img/98063e8cfaaefe6dd1f95c44f4a8ae82.png)

[微信群聊主工作流（tigerAI）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/AShbbOUqYoEiyOxpUHqcw6qrnWh)

## 子工作流

![](img/552b270111a657d27c4c8303c4c7f1ca.png)

![](img/1bef79f4bb0ba3d3c1bb3e335cf22f96.png)

[微信群聊子工作流（tigerAI）.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WleGbrmXRoQz2KxxeouczZ73nQg)

此处采用主子工作流的架构，提升可维护性、处理速度与复用性。

子工作流基本复用了之前单群聊自动总结推送到网页版的工作流，增加了返回参数用于给主工作流发送成功信息。为了增加工作流的健壮性，在AI agent节点后增加if节点判断AI agent节点的输出是否为空，如为空则重新执行。

## 主工作流第一个节点：触发器

如果是需要定时执行，则将触发器更换为schedule trigger，触发时间可以自己指定。同之前的触发器。

## 主工作流第二个节点：配置群聊参数（Edit Fields (Set)）

![](img/f2f24eab87a8e89bfe85ffd4533deac0.png)

groups是需要总结的微信群聊名称，各位更换名称即可。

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

date是要总结的时间周期

## 主工作流第三个节点：筛选启用群组（Edit Fields (Set)）

用于提取有哪些群聊的enabled开关是true的，只有true才会自动总结。

![](img/bc703381b2af3d5d7a09b75ece512e1c.png)

## 主工作流第四个节点：准备子工作流数据（Edit Fields (Set)）

用于构造需要传递给子工作流的参数

![](img/0aee578a2c8b39d64a2287fc6b5390b4.png)

## 主工作流第五个节点：分发群组数据（split out）

用于分发群组数据

![](img/3bf6e787cadfce983340f4699baee959.png)

## 主工作流第六个节点：执行子工作流

![](img/9f1eb290f89aabc4d1921a16ef3e340c.png)

## 主工作流第七个节点：发送消息到飞书（feishu）

由于微信官方管控趋于严格，企业微信为官方唯一有对外接口的渠道，但是申请比较严格，不适合个人用户。此处采用飞书作为消息接收的渠道。也可以像之前的工作流一样保存到本地。

![](img/68953c02eba00d11533a02be67c77133.png)

如果需要发消息给飞书，需要安装社区节点。点击settings

![](img/c242eecfaa4936c5cab1c150e4470630.png)

再点击community nodes，再点击install

![](img/20ce944bfcb98c6ad9c74a0507265623.png)

在npm package name框中输入 n8n-nodes-feishu-lite后，再点击install

![](img/15daf1c7e0ae35570f50f3639d56b778.png)

画布中按tab键就会出现feishu node

![](img/8856e78bddb181c75f874e295d686385.png)

为了发消息到飞书（详细参考飞书API文档：https://open.feishu.cn/document/server-docs/im-v1/message/create?appId=cli_a82e9c79bd59501c），还需要在飞书中创建一个应用，点击创建应用

![](img/a5b0d9de414f1f36c474d5eb4076c914.png)

点击  创建企业自建应用

![](img/2aa5b811e6970aaaa611934f213ac458.png)

为了发送给自建应用，需要获取它的Open ID（详细参考https://op[en.feis](https://open.feishu.cn/api-explorer)hu.[cn/d](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1/message/create)ocument/faq/trouble-shooting/how-to-obtain-openid），登录 API 调试台，找到发送消息接口

![](img/949f7af81703db31771e0213505aec8a.png)

![](img/53b1a919a4e8298ded4730d2dfd02c60.png)

回到主工作流节目 crtl + enter  执行即可。一份精美的群聊日报就产生了，对于生成的HTML格式也可自行调整。

### 祝大家玩得愉快！

# 后记

其实这里还可以有很多扩展和想象的空间，比如有个客户希望通过自动抓取微信群、钉钉群文字消息，联动滴答清单，实现任务自动创建。甚至对群聊中的图片进行OCR识别，再进一步操作都是可以的。

如果大家还有什么想法，欢迎大家链接我，我会送一份AI大礼包给你，包括我耗时200多个小时写的《小白7天入门n8n工作流自动化完全指南》电子书一本。