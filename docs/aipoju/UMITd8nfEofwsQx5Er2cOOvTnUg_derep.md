# Coze智能体实操：批量抓取小红书爆款笔记（全流程教程）

大家好，我是大师兄，长期深耕AI与自媒体变现的实战。

自3月起投身小红书博主培育，目前为止，我已从零起步，打造出8个粉丝过万的账号，以及30多个拥有千粉规模的号。

要我提炼出新手做小红书和自媒体的核心诀窍，那就是：

> 锁定正确的对标账号，直接走“抄—超—钞”的路径。

然而，日常手动寻找对标账号的方式效率极低：需要逐条复制、手动记录数据、标题与文案，既浪费时间又费精力。

今天，我要分享一个高效解决方案：

搭建Coze工作流，轻松一键抓取对标账号全部笔记的链接、标题、正文、配图等完整数据，并自动同步至飞书表格。效果如下：

![](img/de925af5123b0de1dd558a07aad154bf.png)

完整工作流架构如下：

![](img/cef787c08f776b996fb927b66d2b75bc.png)

即便你没有技术背景，只要跟随我的步骤一步步操作，同样能打造出专属于自己的智能体。

## 第一步：起始节点设置

新建5个输入变量，分别是cookie、profile_url、table_url、authorinfotable_name、noteinfotable_name，变量类型全部保持默认即可。

![](img/c494cd5e934a97b82cf3ddb1d2a216cc.png)

各变量所需填写的内容如下：

- cookie：参照Cookie获取指南进行提取
- profile_url：目标小红书博主的主页链接
- table_url：飞书多维表格文档的链接
- authorinfotable_name：用于存放博主信息的数据表名称
- noteinfotable_name：用于存放博主笔记信息的数据表名称

此步的核心作用是采集小红书网页端的Cookie、需要分析的对标博主主页地址，以及最终用于保存数据的飞书多维表格。至于后两个数据表名称，暂时不用纠结，后续实际操作时直接填默认值即可。

## 第二步：链接转换环节（插件）

点击“+”号，添加插件，搜索“小红书分享链接提取”，将其加入画布。

![](img/686b5bc67f06e14f9cf814344a5575fc.png)

![](img/25f7131ae90b4b1348ccfc936fe7f229.png)

配置完成后，将该插件的变量值指向起始节点中的profile_url，也就是后续我们要填入的博主主页链接。

![](img/46d8bf6a297956bc2bf328382af75192.png)

这一步的目的是：无论你是在小红书APP里复制，还是在网页端复制，所获得的链接可能包含文字说明，也可能是纯链接。通过这个插件，都能稳定解析出真正可用的小红书笔记链接，为后续数据提取做好准备。

## 第三步：获取博主主页笔记（插件）

添加一个插件，搜索“小红书精选数据插件”，加入名为xhs_auther_notes的插件。

![](img/b7abafd50329bcc42ec4f5b9feea7c05.png)

- 将变量名cookieStr对应到起始节点的cookie值
- 将变量名userProfileUrl对应到链接转换节点的url值

![](img/c3be2d863a26d3af1c6e10513fb91aaf.png)

该插件承担双重功能：

1. 抓取对标账号的基本信息
2. 抓取对标账号主页下所有笔记的信息

因此，接下来会出现两条处理分支，分别对这两类信息进行处理，并写入飞书表格中。

## 分支A：获取笔记详细信息（插件）

搜索“小红书”，在画布中添加xhs_note_detail插件。

![](img/b2c5342ff1ce6661de8d35ef28bc96cb.png)

由于一个对标账号通常发布的笔记不止一条，因此这里需要启用批处理模式。

设置变量名item1，对应博主主页笔记中的notes变量值。

![](img/512269eda79f14eab2492e712d40094f.png)

接着配置输入：变量名cookie，取值来自起始节点的cookie。

![](img/375e12d13fc9cbc48c4d4ed39ae7b26c.png)

再设置变量名noteurl，取值为note_url。

![](img/4b3175e01f7ef04374369333594cf0a3.png)

## 分支A：提取笔记详情（代码节点）

插入一个代码节点。

![](img/575d5125df28bc5f746600f135b74e1c.png)

将输入变量设置为“笔记详细信息获取”节点中的outputlist。

![](img/041f4d28a934d719b82d12321858699f.png)

代码部分，直接复制粘贴下方这段代码：

```
async function main(context) {
    // 获取输入数据
    const inputData = context.params.input || [];
    console.log(&quot;输入数据:&quot;, JSON.stringify(inputData).substring(0, 200));
    
    // 解析数字字符串的函数
    function parseNumberString(str) {
      if (str === undefined || str === null) return 0;
      
      // 如果已经是数字，直接返回
      if (typeof str === &#x27;number&#x27;) return str;
      
      // 转换为字符串
      const numStr = String(str).trim();
      
      // 如果是纯数字，直接解析
      if (/^\d+$/.test(numStr)) {
        return parseInt(numStr, 10);
      }
      
      // 移除任何非数字、非小数点、非中文单位的字符（如&quot;+&quot;号）
      let cleanStr = numStr.replace(/[^\d\.\u4e00-\u9fa5]/g, &#x27;&#x27;);
      
      // 提取数字部分
      const numPart = parseFloat(cleanStr) || 0;
      
      // 检查单位并相应调整数值
      if (cleanStr.includes(&#x27;万&#x27;)) {
        return numPart * 10000;
      } else if (cleanStr.includes(&#x27;千&#x27;) || cleanStr.includes(&#x27;k&#x27;) || cleanStr.includes(&#x27;K&#x27;)) {
        return numPart * 1000;
      } else if (cleanStr.includes(&#x27;亿&#x27;)) {
        return numPart * 100000000;
      }
      
      // 如果没有单位或无法识别的格式，返回解析出的数字
      return numPart;
    }
    
    // 创建结果数组
    const result = [];
    
    // 遍历输入数据
    for (let i = 0; i &lt; inputData.length; i++) {
      const item = inputData[i];
      // 尝试从不同可能的路径获取笔记数据
      const noteData = item.data?.note || item.note || item;
      
      if (noteData) {
        // 创建新的字段对象
        const fields = {
          &quot;小红书账号名&quot;: noteData.auther_nick_name,
          &quot;笔记ID&quot;: noteData.note_id,
          &quot;笔记链接&quot;: noteData.note_url,
          &quot;笔记类型&quot;: noteData.note_card_type,
          &quot;视频链接&quot;: noteData.video_h264_url,
          &quot;笔记标题&quot;: noteData.note_display_title,
          &quot;笔记配文&quot;: noteData.note_desc,
          &quot;配图列表&quot;: Array.isArray(noteData.note_image_list) ? noteData.note_image_list.join(&#x27;\n&#x27;) : noteData.note_image_list,
          // 使用parseNumberString函数处理各种格式的数字
          &quot;点赞数&quot;: parseNumberString(noteData.note_liked_count),
          &quot;分享数&quot;: parseNumberString(noteData.share_count),
          &quot;收藏数&quot;: parseNumberString(noteData.collected_count),
          &quot;评论数&quot;: parseNumberString(noteData.comment_count),
          &quot;笔记创建时间&quot;: noteData.note_create_time,
          &quot;最近修改时间&quot;: noteData.note_last_update_time
        };
        
        // 修改：将 fields 对象转换为字符串后再添加到结果数组
        result.push({ 
            fields: JSON.stringify(fields)  // 将对象转换为字符串
        });
      }
    }
    
    console.log(&quot;输出数据:&quot;, JSON.stringify(result).substring(0, 200));
    return result;
}
```

代码环节相对复杂，我本人也不完全明白其中每一行的具体逻辑，直接沿用了面面老师提供的代码，原则是能跑通就行。

设置输出变量，命名为output，并注意调整变量的数值类型，否则后续向飞书复制数据时可能会报错。

![](img/95f7b19d1c0fe9ebb4d7a13a7a182930.png)

![](img/af113d460017197ebc2666a2259e69b5.png)

## 分支A：将博主笔记采集结果写入飞书（插件）

搜索飞书，将add_records插件添加到画布中。

![](img/2f3d06aa39435876c5f8a07eab3771bf.png)

需要设置3个输入变量：

- app_token：对应起始节点中的table_url，即我们将要填写的飞书表格链接
- records：对应“提取笔记详情”节点中的output，也就是上一步通过代码提取出来的笔记详情信息
- table_name：对应起始节点中的noteinfotable_name，即飞书表格中用于记录笔记信息的表头名称

![](img/ab4a2a6c39a78d34d95049d3edc50659.png)

这部分即使暂时看不懂，也没关系，照着填写即可。后续在实际使用多维表格时，我会一并说明具体操作。

至此，分支A的搭建工作已经全部完成。接下来，我们进入博主信息的提取环节。

![](img/7a900b959e4a3c75faa7e5d4965e432f.png)

## 分支B：提取博主信息（代码节点）

返回到xhs_auther_notes这个节点，点击新建代码节点。

![](img/c716bededd2a05e65ef457c4ad337162.png)

![](img/2f30bc410f8f3e904a22d7fd65f8f637.png)

设置输入内容。

![](img/20001bea01afad8a9c3d9dacfce0c90d.png)

代码片段，直接复制粘贴如下代码：

```
async function main(context) {
    // 获取输入数据
    const inputData = context.params.input || {};
    console.log(&quot;输入数据:&quot;, JSON.stringify(inputData).substring(0, 200));
    
    // 获取作者信息对象
    const authorInfo = inputData.auther_info || inputData;
    
    // 解析数字字符串的函数
    function parseNumberString(str) {
      if (str === undefined || str === null) return 0;
      
      // 如果已经是数字，直接返回
      if (typeof str === &#x27;number&#x27;) return str;
      
      // 转换为字符串
      const numStr = String(str).trim();
      
      // 如果是纯数字，直接解析
      if (/^\d+$/.test(numStr)) {
        return parseInt(numStr, 10);
      }
      
      // 移除任何非数字、非小数点、非中文单位的字符（如&quot;+&quot;号）
      let cleanStr = numStr.replace(/[^\d\.\u4e00-\u9fa5]/g, &#x27;&#x27;);
      
      // 提取数字部分
      const numPart = parseFloat(cleanStr) || 0;
      
      // 检查单位并相应调整数值
      if (cleanStr.includes(&#x27;万&#x27;)) {
        return numPart * 10000;
      } else if (cleanStr.includes(&#x27;千&#x27;) || cleanStr.includes(&#x27;k&#x27;) || cleanStr.includes(&#x27;K&#x27;)) {
        return numPart * 1000;
      } else if (cleanStr.includes(&#x27;亿&#x27;)) {
        return numPart * 100000000;
      }
      
      // 如果没有单位或无法识别的格式，返回解析出的数字
      return numPart;
    }
    
    // 创建结果数组
    const result = [];
    
    // 直接创建字段对象，明确映射每个字段
    const fields = {
      &quot;简介&quot;: authorInfo.desc,
      &quot;粉丝数&quot;: parseNumberString(authorInfo.fans),  // 使用parseNumberString处理
      &quot;获赞与收藏数&quot;: parseNumberString(authorInfo.interaction),  // 使用parseNumberString处理
      &quot;博主昵称&quot;: authorInfo.nick_name,
      &quot;小红书ID&quot;: authorInfo.red_id,
      &quot;主页链接&quot;: authorInfo.user_link_url,
      &quot;关注数&quot;: parseNumberString(authorInfo.follows),  // 使用parseNumberString处理
      &quot;IP地址&quot;: authorInfo.ip_location,
      &quot;标签&quot;: Array.isArray(authorInfo.tags) ? authorInfo.tags.join(&#x27;, &#x27;) : authorInfo.tags,
      &quot;用户ID&quot;: authorInfo.user_id
    };
    
    // 修改：将 fields 对象转换为字符串
    result.push({ 
        fields: JSON.stringify(fields)  // 将对象转换为字符串
    });
    
    console.log(&quot;输出数据:&quot;, JSON.stringify(result).substring(0, 200));
    return result;
}

```

# 小红书对标笔记一键采集到飞书，完整搭建教程

首先在输出端定义一个名为output的变量，并注意将其数值格式调整正确，避免后续将数据写入飞书时出现类型错误。

![](img/762e77410320eb6c606804ea7466ce9d.png)

![](img/d5926dfe27103bdab2a125bca3c53163.png)

## 分支2：写入博主信息表（插件篇）

在插件库里检索飞书，把add_records组件拖入画布。

![](img/422bc236ac094f8c60a9531a404def4d.png)

这一步的操作逻辑，和分支一里写入飞书的节点基本相同。

接下来需要配置相关变量：

第一个变量app_token，对应起始节点中的table_url，也就是你之后要填入的飞书表格链接地址。

第二个变量records，对应之前代码步骤中提取出的笔记详情，也就是output变量的值。

第三个变量table_name，对应起始节点的authorinfotable_name，即飞书表格中用来存放博主信息的表头名称。

![](img/7928f73bf923b16d3d83e58632852e91.png)

## 结束节点

最后，设置结束节点。将两条分支的输出端都连接到结束节点，最终返回文本结果。

![](img/569f1e74759d2299b6ce7356f573faaa.png)

至此，整个工作流就搭建完成了。接下来，进入具体的使用环节。

## 工作流使用方法

### 1、获取小红书网页端Cookie

获取方式可以直接搜索相关教程视频，这里就不赘述了。

![](img/50ce3bfeebbc280a9e632d7b448418c5.png)

拿到Cookie之后，复制并保存到记事本里，以便后续使用。

### 2、建立复制飞书表格

点击下方的飞书多维表格链接，生成一份副本，并将权限设置为“所有获得链接的人均可编辑”。

[小红书批量采集笔记+Deepseek分析创作工作流 副本](https://handmtok46.feishu.cn/wiki/PgFewf9PaiZdy9kFlAlcYppPnhc?from=from_copylink)

![](img/85f7d7d4e79a3a560117a1b63f55070e.png)

新建两张子表，分别命名为“博主信息表”和“博主笔记采集结果”。

如果你喜欢用其他名称也可以，但记得在下一步试运行时，把对应的表名改过来。

![](img/7f25237e38030a2fd2dd274a4aaea504.png)

### 3、试运行工作流

按照示意图，依次填入对应的链接、表格名称及相关信息即可。

![](img/d38ba11eac4202c6f078828172ea8776.png)

填好之后，点击“试运行”，正常情况下，智能体就会把对标账号的笔记信息采集到飞书表格中。

![](img/d63784f0a9a023e5c2b81c1b4d281c3b.png)

总体来说，这个智能体非常实用，它能一键采集对标账号的笔记，帮你省去大量手动整理的时间。

从实际操作来看，如果你只想采集笔记内容，不需要博主信息，整个流程其实只有六步：

+ 输入Cookie与飞书表格链接
+ 转换小红书笔记链接地址
+ 抓取博主主页下的笔记
+ 提取笔记详细内容
+ 将数据写入飞书
+ 返回运行结果

最近在使用智能体的过程中，我发现扣子平台的上手门槛并不高。刚开始不必纠结对方为什么要这样搭建，先照着别人的工作流模仿一遍。

模仿之后，尝试亲手搭建一遍。多试几次，你会发现很多模块都是可以复用的。

文中看起来最复杂的代码部分，询问当事人后得知，其实也是AI生成的，所以新手上手门槛其实很低。

如果这篇内容对你有帮助，欢迎点赞、转发、在看，给个三连支持~

## 搭建问题答疑

PS：

有用户反映表格里没有数据，常见原因是xhs_author_notes节点前后输入的链接不正确，导致无法读取。建议逐步排查，查看是否出现“msg”类报错。

![](img/cfe6bb4b05884c594169faa281324953.png)

pps：

> 如果手动搭建仍然遇到问题，也可以直接导入压缩包，获取完整工作流。

![](img/54d1008f218d9837ee43ba01e945a431.png)

[Workflow-xhs_author_1_2-draft-2310.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ITPKbhA7foiMkHxf9TAceEF8nKg)

多维飞书表格在线复制版链接：

[小红书批量采集笔记+Deepseek分析创作工作流 ](https://handmtok46.feishu.cn/wiki/PgFewf9PaiZdy9kFlAlcYppPnhc?from=from_copylink)