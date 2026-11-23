# 扣子Coze智能体实战：自动采集1000条小红书对标账号爆款笔记（保姆级教程）

> 来源：[https://handmtok46.feishu.cn/docx/UMITd8nfEofwsQx5Er2cOOvTnUg](https://handmtok46.feishu.cn/docx/UMITd8nfEofwsQx5Er2cOOvTnUg)

大家好，我是大师兄，专注AI+自媒体变现实战。

今年3月开始做小红书博主孵化，到现在我已经从0带出了8个万粉号，30多个千粉。

如果让我总结一条新手做小红书和自媒体的诀窍，那么一定是：

> 找对对标账号，直接进入抄-超-钞的模式。

但问题是，日常手动找对标账号的方式太麻烦，要一条一条复制、记录数据、标题、文案，耗时又耗力。

那么今天就来给大家分享一个解决方案：

**通**过搭建coze工作流，一键抓取对标账号的所有笔记的链接、标题、文案、配图各项具体数据，然后自动写入飞书表格中，具体效果如下：

![](img/de925af5123b0de1dd558a07aad154bf.png)

完整的工作流如下：

![](img/cef787c08f776b996fb927b66d2b75bc.png)

如果你同样也是非技术背景，只要跟着我走完全程，相信你也能做出一个自己的智能体。

## 开始节点

新建5个输入变量，cookie、profile_url、table_url、authorinfotable_name、noteinfotable_name，所有的变量类型都选择默认。

![](img/c494cd5e934a97b82cf3ddb1d2a216cc.png)

具体每个变量对应要输入的内容：

-cookie：按照cookie获取指南获得

-profile_url：小红书博主主页链接

-table_url：飞书多维表格文档链接

-authorinfotable_name：装博主信息的数据表名

-noteinfotable_name：装博主笔记信息的数据表名

这一步的作用主要是收集小红书网页的cookie、对标的博主主页链接以及最后保存数据的飞书多维表格，另外两个数据表名可以先不管，后续实际使用的时候直接填默认的即可。

## 链接转换节点-插件

点击+号，添加插件，搜索”小红书分享链接提取“，添加进画布中。

![](img/686b5bc67f06e14f9cf814344a5575fc.png)

![](img/25f7131ae90b4b1348ccfc936fe7f229.png)

-添加完成之后，把变量值对应到开始节点的profile_url，也就是后续我们实际要填写的博主主页链接。

![](img/46d8bf6a297956bc2bf328382af75192.png)

这一步的作用，是从我们上一步在小红书APP复制，或者在网页端复制出来的链接，获取到真实的小红书笔记链接。

这样不管我们是复制到了带文字的分享链接，还是纯链接，最后都可以顺利解析出来真实可用的小红书链接，方便后续提取。

## 获取博主主页笔记-插件

获取博主主页笔记-插件

-添加一个插件，搜索小红书精选数据插件，添加这个名字为xhs_auther_notes的插件

![](img/b7abafd50329bcc42ec4f5b9feea7c05.png)

-给变量名cookieStr，对应开始节点的变量值cookie

-给变量名userProfileUrl，对应链接转换节点的变量值url

![](img/c3be2d863a26d3af1c6e10513fb91aaf.png)

这个插件有两个作用：

1.  获取对标账号的信息

1.  获取对标账号主页所有笔记的信息

所以接下来会有两条分支，它们要分别处理两个信息并且写入飞书表格中去。

## 分支1 笔记详细信息获取-插件

-插件搜索“小红书”，添加xhs_note_detail到画布中

![](img/b2c5342ff1ce6661de8d35ef28bc96cb.png)

-因为对标账号必然不止一条笔记，所以这里要选择批处理。

给变量名item1，对应博主主页笔记的变量值notes

![](img/512269eda79f14eab2492e712d40094f.png)

-设置输入，给变量名cookie，对应开始节点的变量值cookie

![](img/375e12d13fc9cbc48c4d4ed39ae7b26c.png)

-给变量名noteurl，对应变量值note_url

![](img/4b3175e01f7ef04374369333594cf0a3.png)

## 分支1 提取笔记详情-代码

-添加一个代码节点

![](img/575d5125df28bc5f746600f135b74e1c.png)

-输入，变量值设置为笔记详细信息获取的中的outputlist

![](img/041f4d28a934d719b82d12321858699f.png)

-代码部分，直接复制粘贴下面这一块代码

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

代码这一块是最难的，我也看不懂具体的细节，所以是直接复制面面老师的代码，主打一个管用就行。

-设置输出变量，命名为output，注意这里要调整一下变量的数值类型，否则复制飞书的时候会出错

![](img/95f7b19d1c0fe9ebb4d7a13a7a182930.png)

![](img/af113d460017197ebc2666a2259e69b5.png)

## 分支1 写入博主笔记采集结果-插件

-插件搜索飞书，添加add_records到画布中

![](img/2f3d06aa39435876c5f8a07eab3771bf.png)

-设置3个输入变量名

给变量名app_token，对应开始节点的变量值table_url，即我们后续要填写的飞书表格链接。

给变量名records，对应提取笔记详情的变量值output，即我们上一步用代码提取出的笔记详情信息。

给变量名table_name，对应开始节点的变量值noteinfotable_name，即我们后续在飞书表单里，收录笔记信息的表单表头名称

![](img/ab4a2a6c39a78d34d95049d3edc50659.png)

这里看不懂没关系，照着填就行。

后续到具体如何使用，复制多维表格时会一并告诉你。

总之我们到这里已经完成了分支1的搭建，下一步去做博主信息的提取。

![](img/7a900b959e4a3c75faa7e5d4965e432f.png)

## 分支2 提取博主信息-代码

-回到xhs_auther_notes这个节点，点击新建代码节点

![](img/c716bededd2a05e65ef457c4ad337162.png)

![](img/2f30bc410f8f3e904a22d7fd65f8f637.png)

-设置输入

![](img/20001bea01afad8a9c3d9dacfce0c90d.png)

-代码片段，直接复制粘贴以下代码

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

-设置输出变量，命名为output，注意这里要调整一下变量的数值类型，否则复制飞书的时候会出错

![](img/762e77410320eb6c606804ea7466ce9d.png)

![](img/d5926dfe27103bdab2a125bca3c53163.png)

## 分支2 写入博主信息表-插件

-插件搜索飞书，添加add_records到画布中

![](img/422bc236ac094f8c60a9531a404def4d.png)

到这一步的话跟分支1的写入飞书节点几乎一样

-设置两个变量值

给变量名app_token，对应开始节点的变量值table_url，即我们后续要填写的飞书表格链接。

给变量名records，对应提取笔记详情的变量值output，即我们上一步用代码提取出的笔记详情信息。

给变量名table_name，对应开始节点的变量值authorinfotable_name，即我们后续在飞书表单里收录博主信息的表单表头名称

![](img/7928f73bf923b16d3d83e58632852e91.png)

## 结束节点

-最后设置结束节点

把两个分支的输出连接到结束，返回文本即可

![](img/569f1e74759d2299b6ce7356f573faaa.png)

到这里我们就已经完成了整个工作流的搭建，接下来说下具体如何使用。

## 工作流具体使用方法

### 1、获取小红书网页cookie

具体直接搜索找对应的视频获取即可，这里我就不重复造轮子了

![](img/50ce3bfeebbc280a9e632d7b448418c5.png)

获取到cookie以后，可以复制粘贴到记事本中备用。

### 2、建立复制飞书表格

-点击下面这个飞书多维表单，生成副本，权限设置为所有获得链接的人可编辑

[小红书批量采集笔记+Deepseek分析创作工作流 副本](https://handmtok46.feishu.cn/wiki/PgFewf9PaiZdy9kFlAlcYppPnhc?from=from_copylink)

![](img/85f7d7d4e79a3a560117a1b63f55070e.png)

-新建两个子表格，分别命名为：博主信息表、博主笔记采集结果

当然你想用其它命名也可以，记得在下一步试运行时修改对应名称。

![](img/7f25237e38030a2fd2dd274a4aaea504.png)

### 3、试运行工作流

-如下图所示，逐个填写对应的链接、表名、信息就行

![](img/d38ba11eac4202c6f078828172ea8776.png)

填写完成之后，选择试运行，正常情况下这个智能体就能采集对应的对标笔记信息到飞书里了。

![](img/d63784f0a9a023e5c2b81c1b4d281c3b.png)

总的来说，我觉得这个智能体确实非常实用，因为它真正可以一键采集对标账号笔记了，省去很多手动整理的时间。

在实际步骤上，如果你不想采集博主信息，只想采集笔记，那么总共其实也就6步：

+   输入cookie和飞书链接

+   转换小红书笔记链接

+   获取博主主页笔记

+   提取笔记详细信息

+   在飞书写入信息

+   返回完成结果

随着最近智能体用得越来越多，我发现扣子的门槛确实低，一开始不要想着理解别人为什么这么搭建，就跟着别人的工作流先模仿。

模仿完了以后再手动搭建一遍，试的次数多了，你会发现很多东西都是重复利用。

而这篇文章中看着最唬人的代码，我问了一下本人，其实也是用AI写的，新手入手门槛真不高。

以上，如果对你有启发，欢迎**点赞、转发、在看**，三连支持一下~

## 搭建问题Q&A

PS：

有圈友反馈表格无数据，这种情况常见问题出在xhs_auther_notes前后的节点具体输入的链接不正确，导致无法正确读取到链接，建议逐步排查是否存在“msg”报错。

![](img/cfe6bb4b05884c594169faa281324953.png)

pps：

> 如果手动搭建还是出问题，可以直接导入压缩包，获取本工作流。

![](img/54d1008f218d9837ee43ba01e945a431.png)

[Workflow-xhs_author_1_2-draft-2310.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ITPKbhA7foiMkHxf9TAceEF8nKg)

多维飞书表格在线复制版：

[小红书批量采集笔记+Deepseek分析创作工作流 ](https://handmtok46.feishu.cn/wiki/PgFewf9PaiZdy9kFlAlcYppPnhc?from=from_copylink)