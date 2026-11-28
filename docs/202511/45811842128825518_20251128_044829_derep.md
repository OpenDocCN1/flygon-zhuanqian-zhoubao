# 小佛陀漫画量产指南：一条 n8n 流水线，专攻中老年高互动图文





**我是XXX。这次上点硬货：只丢一个标题进去，剩下的写文案、配图全交给 AI，几分钟后一整套小佛陀漫画就躺在你的本地文件夹里了。**

后台被问到最多的问题之一，就是有没有现成的小佛陀漫画工作流。这个方向瞄准的是中老年读者，最突出的特点就是互动数据好看。我随手翻到一个同类账号：阅读 817、点赞 218、在看 188、留言 324，光是“喜欢”就攒了 11 个。

![](img/d15de4a35df6370386a72dfab590be6c.png)

内容套路其实不复杂：一段能量拉满的祝福文案，配一张憨态可掬的小佛陀。**它能打动人，关键在于文字刚好戳中了读者心里那处柔软的地方。**

小佛陀这波热度不是新鲜事，按理 Coze 上早就该有人把工作流搬出来了。真去问了一圈，得到的回复是：Coze 那边老是撞上防御机制，图压根出不来。我自己上手试了一遍，情况确实如此。

问的人实在太多，索性自己动手，用 n8n 搭了一条能跑通小佛陀漫画的流程。先看成品效果，整体结构见下图：

![](img/272453dc2167636add34697fbcd78e8d.png)

操作门槛很低：点一下界面底部的【Excute workflow】，在弹出来的表单里把漫画标题填上就行。

![](img/237e5df3274b84400d3050a4d5531897.png)

耐心等上几分钟，图片就自动落进本地磁盘了：

![](img/05937e536f11fbbd3a68643c2304aa05.png)

下面三张成品供参考（字体还没细调，想要别的字形，在提示词里改一改即可）：

封面：

![](img/7b621966aacf02f3e1fa57dcf28abb4b.png)

正文图 1：

![](img/fa9d3a5549744ae18cce3cb3b724fe61.png)

正文图 2：

![](img/f4c92dbea071330d723e6c524b91f6e3.png)

**再往前推一步就能彻底放手：把起始节点换成定时触发，工作流激活之后，小佛陀漫画会按天自动写进磁盘，真正意义上的无人值守产出。**



---

### 飞书文档正文

【飞书文档内容】

小佛陀漫画量产指南：一条 n8n 流水线，专攻中老年高互动图文

我是XXX。这次上点硬货：只丢一个标题进去，剩下的写文案、配图全交给 AI，几分钟后一整套小佛陀漫画就躺在你的本地文件夹里了。

**1. 效果先看**

后台被问到最多的问题之一，就是有没有现成的小佛陀漫画工作流。这个方向瞄准的是中老年读者，最突出的特点就是互动数据好看。我随手翻到一个同类账号：阅读 817、点赞 218、在看 188、留言 324，光是“喜欢”就攒了 11 个。

image.png

内容套路其实不复杂：一段能量拉满的祝福文案，配一张憨态可掬的小佛陀。**它能打动人，关键在于文字刚好戳中了读者心里那处柔软的地方。**

小佛陀这波热度不是新鲜事，按理 Coze 上早就该有人把工作流搬出来了。真去问了一圈，得到的回复是：Coze 那边老是撞上防御机制，图压根出不来。我自己上手试了一遍，情况确实如此。

问的人实在太多，索性自己动手，用 n8n 搭了一条能跑通小佛陀漫画的流程。先看成品效果，整体结构见下图：

image.png

操作门槛很低：点一下界面底部的【Excute workflow】，在弹出来的表单里把漫画标题填上就行。

image.png

耐心等上几分钟，图片就自动落进本地磁盘了：

image.png

下面三张成品供参考（字体还没细调，想要别的字形，在提示词里改一改即可）：

封面：

Gemini_Generated_Image_wsqphswsqphswsqp.png

正文图 1：

xft_0.png

正文图 2：

xft_1.png

再往前推一步就能彻底放手：把起始节点换成定时触发，工作流激活之后，小佛陀漫画会按天自动写进磁盘，真正意义上的无人值守产出。

**2. 开工前的准备**

出图这一环用的是通义万相 2.5 的 MCP Server，得先去官网把服务开通。

通义万相 2.5-图像视频生成开通地址：

https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.7f477980N1ex6P&tab=mcp#/mcp-market/detail/Wan25Media

image.png

**3. 开始搭建**

小佛陀漫画的完整流程见下图：

image.png

开始节点：类型选 On form submission，也就是表单一提交就启动流程。

生成文案（AI Agent）： 在开始节点后面点【+】加一个 AI Agent。它靠 Gemini 2.5 Pro 干活，把表单里填的标题扩写成漫画文案。

image.png

Code in JavaScript：接着在生成文案（AI Agent）后面点【+】补一个 Code in JavaScript。它的活儿是按 \n 把上一步的文案切成一串条目。

image.png

源代码：

const content = $input.first().json.output;

if (!content) {

  return { json: { list: [] } };

}

const stringArray = content.split('\n');

const cleanList = stringArray.filter(item => item.trim() !== "");

return {

  json: {

    list: cleanList

  }

};

3.1. 封面部分

生成封面（AI Agent）：在 Code in JavaScript 后面点【+】再加一个 AI Agent，负责把文案变成👸号封面图。

image.png

提示词怎么写：

1. 依据前面的文案，先把氛围合适的背景画出来

2. 再把形象固定的小佛陀摆到画面里合适的位置

3. 最后把图片链接返回

Chat Model 那栏点【+】，添加 OpenAI Chat Mode（DeepSeek Chat Model 同样可以）。

Tool 那栏点【+】，添加 MCP Client Tool，专门管出图。

image.png

Endpoint 填 https://dashscope.aliyuncs.com/api/v1/mcps/Wan25Media/sse。

Server Transport 挑 Server Sent Events (Deprecated)。

Authentication 挑 Header Auth。

Credential for Header Auth 点 Create new credential，Name 写 Authorization，Value 填阿里云百炼的 key，注意 key 前面要补 Bearer 再加一个英文空格。这个 Auth 命名为 bailian，后面的节点直接复用。

image.png

Edit Fields：在生成封面（AI Agent）后面点【+】加 Edit Fields，把封面图的字段名统一改成 fm。

image.png

3.2 内页部分

Split Out:在 Code in JavaScript 后面点【+】加 Split Out，把文案列表拆开，逐条往下走。

image.png

Edit Fields:在 Split Out 后面点【+】加 Edit Fields，用来记下当前是第几轮，同时把上一步的文案取出来。

点【Add Field】，字段名写 round_number，value 填 {{ $itemIndex }}

再把上一步的文案字段（list）拖进 Fields to Set 面板

image.png

生成正文（AI Agent）：在 Edit Fields 后面点【+】加 AI Agent，结合文案和轮数的奇偶来出图。轮数是偶数，小佛陀站右边；奇数就换到左边。

image.png

提示词怎么写：

1. 先看轮数奇偶，定小佛陀在画面里的左右位置，偶数靠右，奇数反过来

2. 依据文案，把意境匹配的背景画出来

3. 把形象固定的小佛陀摆进对应位置

4. 把文案排到图上

5. 把图片链接返回

Code in JavaScript：在生成正文（AI Agent）后面点【+】加 Code in JavaScript，把前面产出的图片链接收进一个数组。

image.png

3.3. 保存到磁盘

Merge：在 Code in JavaScript 和 Edit Fields 后面点新增 Merge，把封面图和正文漫画这些元素汇到一处。

Mode 选 Combine

Combine By 选 Position

Number of Inputs 选 2

image.png

HTTP Request（存封面）：在 Merge 后面点【+】加 HTTP Request，把图片链接变成真正的文件。

Method 选 GET

URL 填 {{ $json.fm }}

点【Add option】挑 Response，Response Format 选 File。

image.png

Read/Write Files from Disk（存封面）：在 HTTP Request 后面点【+】加 Read/Write Files from Disk，把上一步的文件落到本地。

Operation 选 Write File to Disk

File Path and Name 填 /tmp/xft_fm.jpg

Input Binary Field 填 data

image.png

正文的存法与封面一致，这里不再重复。流程到这儿就完整了，手痒的可以直接照着一遍遍搭。

**4. 最后说两句**

这套小佛陀漫画流程只是个起点。它的骨架换个皮就能用在任何 IP 形象上，再往前接一层视频生成模型，短视频的自动产出也不在话下。

觉得有用的话，顺手三连支持一下小肥肠，下期见~

SRgdbaOK6ordTNx0hCwcn0vInyb.png