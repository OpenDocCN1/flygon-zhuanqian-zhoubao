# 抽卡可以停了：n8n＋Coze 自动产出固定IP的老纪风漫画





大家好，我是小肥肠。这一期把 n8n 和 Coze 拼在一起做个硬核实战：生图不必再靠运气，固定IP角色配老纪先生的画风，整条链路自动跑完。你只丢一个标题进去，文案、分镜、排版全交给AI，几分钟后一篇神韵在线的连贯漫画就直接落进草稿箱。

最近刷朋友圈和👸号，总能撞见一类治愈系漫画：角色始终是同一个，画风始终是老纪先生那味儿。这种「固定IP形象＋走心文案」的图文之所以能成流量密码，靠的就是情绪价值和辨识度，阅读数据也确实好看。

![](img/053014c3d9221cd7be56bfba569681e0.png)

这条赛道适合当个人IP长期做，落地门槛并不高。我把它接成了一键写入草稿箱：打开 n8n 的工作流页面，点底部的 **【Excute workflow】**：

![](img/1f1f55081387a551f9af3860d126330e.png)

表单里只需要填两样东西——**文章标题**和**图片张数（通常填3）**，等上两分钟，漫画稿自己就出现在👸号草稿箱里。

前后我一共调了三版形象（形象调试并不费劲，固定形象的具体做法后文会交代）：

![](img/f6fa200f0686bd2c21c06a67be8f8411.png)

![](img/90ea4855e096f38e58612ff02ed8c3c8.png)

![](img/139a82f6f494cff9834c8437afaa634b.png)

接下来你要做的只剩一步：点底部的 **【发表】**。铺垫到此为止，直接进搭建环节，感兴趣就往下看~

**原文链接:**[https://pa23ntdf1gf.feishu.cn/wiki/MTUEwoKukim6tqk8KyHcUiL0n5c?from=from\_copylink](https://pa23ntdf1gf.feishu.cn/wiki/MTUEwoKukim6tqk8KyHcUiL0n5c?from=from_copylink)

---

### 飞书文档原文

【飞书文档内容】

抽卡可以停了：n8n＋Coze 自动产出固定IP的老纪风漫画

大家好，我是小肥肠。这一期把 n8n 和 Coze 拼在一起做个硬核实战：生图不必再靠运气，固定IP角色配老纪先生的画风，整条链路自动跑完。你只丢一个标题进去，文案、分镜、排版全交给AI，几分钟后一篇神韵在线的连贯漫画就直接落进草稿箱。

## 1. 先看成品长什么样

最近刷朋友圈和👸号，总能撞见一类治愈系漫画：角色始终是同一个，画风始终是老纪先生那味儿。这种「固定IP形象＋走心文案」的图文之所以能成流量密码，靠的就是情绪价值和辨识度，阅读数据也确实好看。

11.jpg

这条赛道适合当个人IP长期做，落地门槛并不高。我把它接成了一键写入草稿箱：打开 n8n 的工作流页面，点底部的 **【Excute workflow】**：

image.png

表单里只需要填两样东西——**文章标题**和**图片张数（通常填3）**，等上两分钟，漫画稿自己就出现在👸号草稿箱里。

前后我一共调了三版形象（形象调试并不费劲，固定形象的具体做法后文会交代）：

image.png

image.png

image.png

接下来你要做的只剩一步：点底部的 **【发表】**。铺垫到此为止，直接进搭建环节，感兴趣就往下看~

## 2. 工作流怎么搭

完整链路见下图。

image.png

用一句话串起来就是：

1. 表单填好标题和图片数量并提交
2. AI 写文案
3. 逐句生成正文图
4. 生成封面图
5. 把图与文丢给 Coze 工作流排版，推进👸号草稿箱

image.png

On form submission：链路的第一站，表单一提交就触发出图流程。表单两个字段——文章标题（Text）和图片个数（Number）。

image.png

生成文案（AI Agent）：在 On form submission 后面按住 **【+】** 加一个 AI Agent，改名「生成文案」，职责是照着头节点给的标题写漫画文案，产出是一个文案数组。

配置项：Chat Model 处点 **【+】** 挂上 DeepSeek Chat Model。

image.png

### 2.1 封面图怎么来

生成封面图（AI Agent）：在「生成文案」后面点 **【+】** 再补一个 AI Agent，命名「生成封面」，它拿第一句文案去出封面。

提示词怎么写，思路是三条：

依据第1条文案作画，作画要求：

1. IP形象锁死，这里用的是我自己的IP，靠发型＋长相＋穿着三个维度把一致性钉牢
2. 画风先定好（水墨、马克笔、水彩随你挑）
3. 角色的动作跟着文案走

image.png

配置项：

Chat Model 指向上一步新建的 DeepSeek Chat Model。

Tool 处点 **【+】** 添一个 MCP Client Tool，出图交给它。

image.png

Endpoint 填 https://dashscope.aliyuncs.com/api/v1/mcps/Wan25Media/sse。

Server Transport 挑 Server Sent Events (Deprecated)。

Authentication 挑 Header Auth。

Credential for Header Auth 点 Create new credential，Name 写 Authorization，Value 写阿里云百炼的 key，注意 key 前面要带 Bearer 再加一个英文空格。最后把这个 Auth 起名叫 bailian。

image.png

Edit Fields：在「生成封面图（AI Agent）」后面点 **【+】** 加 Edit Fields，把封面字段名改成 fm。

image.png

### 2.2 正文图怎么来

Split Out：在「生成文案」后面点 **【+】** 加 Split Out，它会把数组拆成 n 个独立 Item，下游节点于是自动跑 n 轮，一条数据管一轮。

image.png

生成正文（AI Agent）：Split Out 后面点 **【+】** 加 AI Agent，负责逐句文案出图。

提示词思路与封面一致：

根据文案绘制图像，绘制要求：

1. IP形象固定，这里用了我自己的IP，从发型＋长相＋穿着三个纬度锁住强一致性
2. 规定画风（水墨画、马克笔、水彩等任选）
3. 动作按文案内容安排

配置项：

Chat Model 指向上一步新建的 DeepSeek Chat Model。

Tool 处接上刚建好的 MCP Client。

image.png

Code in JavaScript1（正文图片合并为数组）：这是个代码节点，把前面产出的图片链接收进一个数组。

源代码：

```
const items = $input.all();

const outputArray = items.map(item => item.json.output);

return [

  {

    json: {

      allLinks: outputArray

    }

  }

];
```

image.png

### 2.3 送进草稿箱

Merge：在 Code in JavaScript 和 Edit Fields 后面点 **【+】** 加 Merge，把封面图和正文漫画等元素汇到一起。

配置项：

Mode 选 Combine

Combine By 选 Position

Number of Inputs 选 2

image.png

（调用Coze排版工作流）HTTP Request：Merge 后面点 **【+】** 加 HTTP Request，由它去调 Coze 工作流完成排版并发布。

配置项：

Method 选 POST

URL 填 https://api.coze.cn/v1/workflow/run

Authentication 选 Generic Credential Type

Generic Auth Type 选 Header Auth，Header Auth 里填 Coze 凭证

打开 Send Headers，Specify Headers 选 Using Fields Below，Name 填 Content-Type，Value 填 application/json

打开 Send Body，Body Content Type 选 JSON，Specify Body 选 Using JSON。JSON 内容填入：

```
{

    "workflow_id": "7575075753932685318",

    "parameters": {

        "laoji_imgs":{{ $json.allLinks.toJsonString() }} ,

        "title": "{{ $('On form submission').item.json['文章标题'] }}",

        "wenan":{{ $('生成文案').item.json.output.toJsonString() }},

        "fm": {{ $json.fm.toJsonString() }}

    }

}
```

image.png

Coze 那边也不复杂，全貌如下图，跑起来三步：开始节点收下文章标题、文案、封面图与正文图；进循环把图文拼成最终漫画；再借插件把封面、标题、正文漫画一起发到👸号草稿箱。

image.png

到这儿整条链路就拆完了，动手能力强的朋友照着跑一遍就能复现。

## 3. 写在最后

从一句灵感输入到成品自动发布，闭环已经打通。技术的价值终究要落在能跑起来的东西上。希望看完这篇的你，别让它只在收藏夹里积灰——打开电脑，把自己的第一条自动化工作流跑通吧！

如果这次分享对你有用，顺手一键三连支持一下小肥肠，下期见~

QE7Lbdvgao4w1txzFwEc7Y2inRc.png