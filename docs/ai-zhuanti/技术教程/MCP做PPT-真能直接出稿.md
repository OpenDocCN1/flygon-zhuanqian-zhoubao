# MCP做PPT，真能直接出稿？

文/孟健  
时间：2025-05-16  
原文：https://wx.zsxq.com/dweb2/index/topic_detail/4845241444285128

我是XXX，一个喜欢折腾新工具的赚钱行动家。前几天逛 Smithery 的 MCP 项目广场时，注意到几个最近热度不错的新面孔，其中有一个专门围绕 PPT 展开，立刻勾起了我的好奇心：

![](img/83427c6a3a08bb33e7ecaac30c0b16e4.png)

这次就实际跑一遍，看看让 MCP 生成 PPT 到底靠不靠谱。

## 先备好环境

和往常一样，开始之前需要确认电脑里已经有 Nodejs 和 Cursor：

Nodejs 安装地址：  
https://nodejs.org/zh-cn

Cursor 安装地址：  
https://www.cursor.com

## 把MCP装进Cursor

打开 Smithery 的对应页面：  
https://smithery.ai/server/@GongRzhe/Office-PowerPoint-MCP-Server

在右侧的安装区选择 Cursor，然后把终端命令复制出来：

![](img/0a8d68ae0de4f83c09b0be88918b15a6.png)

回到终端粘贴执行：

![](img/e5b2a10b6f4000b34af058d332bbaedb.png)

随后进入 Cursor Settings：

![](img/d21934a674463b908802c7a0b74f716a.png)

切到 MCP 页面，如果指示灯变成绿色，就说明已经接上了。

![](img/99df6cccc5b2c4d5d71775c894787aca.png)

## 真机跑一遍

我随便挑了一篇论文：  
https://arxiv.org/abs/2304.03442

给它的指令很直接：读完这篇 arXiv 论文，生成一份 PPT，并放到项目根目录。

![](img/366bdbc857d7c5e753b5943e0c725b97.png)

接下来，工具调用开始密集出现。

![](img/cb42d803028bd3ba9bf9d1d367a80306.png)

说实话，生成结果有点像学生时代赶作业用的课件：结构有了，但版式和视觉都比较朴素。换更复杂的要求再试，提升也有限。

原因其实不难猜。这个 MCP 目前能做的，主要是 create_slide、add_text 这类基础动作。想让它一步到位做出漂亮成品，确实要求过高。

所以，它更适合先搭骨架，后续再由人工补充设计。

## 有没有更优解？

我继续找了一个同样支持 MCP 的 PPT 工具：chatPPT。

项目地址：  
https://github.com/YOOTeam/ChatPPT-MCP

不过使用前需要先到官网拿一个 token。

## 领取token

打开 chatPPT 官网：  
https://www.yoo-ai.com/

登录后台后，新建应用并选择“智能 PPT（API 版）”：

![](img/6506388760c5602d7ccee47a2098ff10.png)

填写名称和说明，再把需要的功能勾上（我直接全选了）：

![](img/e75a3f50d1fea5d7f1dda7bffb95d452.png)

进入接口调用文档，找到 Token 管理，就能拿到 API Key：

![](img/7e5608e13f8e4e467c3bcc0e0d5b6467.png)

## 再装一个MCP

回到 Cursor 的 MCP 面板，选择“Add new global MCP server”，加入以下配置：

{
  "mcpServers": {
    "chatppt": {
      "command": "npx",
      "args": ["-y", "@chatppt/mcp-server-chatppt"],
      "env": {
        "API_KEY": "<YOUR_API_KEY>"
      }
    }
  }
}

把 <YOUR_API_KEY> 换成刚拿到的密钥。

![](img/be85a0bc644fe866fe453a99b1b97759.png)

刷新 MCP 页面，看到绿色状态，就表示接入完成。

![](img/62f6c9fc07b55a2a6d7841db41c225d2.png)

## 效果差距明显

原本以为可以低成本体验，结果刚准备测试，就被提示余额不够，需要付费。

看来，好用的 AI PPT 并没有免费午餐。

更让人无语的是，最低充值金额是 100 元。

文章已经写到这里，只能自己掏钱试水，顺便帮大家提前排雷。

![](img/075ad00c6ff790f6f0f940535b82a082.png)

仍然用同样简单的指令：  
https://arxiv.org/abs/2304.03442

根据这篇 arXiv 论文生成幻灯片。

![](img/7505af7b7f079cb6dcccccb740bbfb3c.png)

目前它对 Cursor 的兼容还不算丝滑，我是手动打开返回的 preview_url 才看到结果：

![](img/ec96f1498fea83f5e1984d7f80fcd10e.png)

![](img/6e874a848518e23d71d7dd29f02e6078.png)

![](img/3e4027e20bb23d6859de835a08a9c77d.png)

![](img/d9433617d7694da1944cf6538df1eefe.png)

这一版在观感上明显提升，会自动匹配合适模板，更像可以直接交付的成稿，也能下载后继续编辑。

## 组合玩法才是关键

MCP 做 PPT 真正有意思的地方，是它能和其他 MCP 串联起来。比如搜索类、地图类 MCP 都能接进来，形成一条龙流程。

我尝试用 chatlog 读取🛰️聊天记录，把群里的重要分享直接转成幻灯片：

用 chatlog 读取“2025生·靠谱·财 ⑩”群前天的消息，整理成 PPT。

![](img/4a6bb81989b4ef16ef19bed5e6a386cc.png)

![](img/562f56aa5028c6c37f7c4684db10d9c6.png)

![](img/6ef58a515edccb17d76281b045a2a116.png)

![](img/51d759256c180fb65ee8ce894cf1f19c.png)

成品效果不错。以后想把🛰️里的高价值内容快速沉淀成演示材料，会方便很多。

除了🛰️场景，官方还展示了更多联动方式，例如与地图 MCP 结合：

https://yoo-web-public.cdn.bcebos.com/chatppt%2Fimport_example%2F【case%20video】chatppt-gaode%20maps%20of%20plan.mp4

## 收尾一点感受

MCP 与 PPT 的结合，还有不少可探索空间。

当多个 MCP 能力叠加后，素材来源会更丰富，制作流程也能更自动。对于经常要做汇报材料的人，确实是很实用的提效方向。

不过现实情况是，高质量的 AI PPT 服务仍有成本，价格也不算便宜。

期待未来有更多 AI PPT 厂商进入 MCP 生态，把使用门槛压下来，让整个市场往更健康的方向走。

今天的体验就聊到这里。欢迎留言讨论，也欢迎更多厂商加入这场 MCP PPT 的竞赛。