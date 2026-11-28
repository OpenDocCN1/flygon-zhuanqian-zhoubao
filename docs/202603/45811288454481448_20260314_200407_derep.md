# 我用 OpenClaw 落地 5 个 IP 站点







我是XXX。最近我的小龙虾又升级了，现在可以直接把状态做成可视化界面。

作为一个写代码的人，我第一反应就是给它做一个展示面板：今天完成了什么、token 用了多少、装了哪些技能，全都摆在眼前。

![](img/992641fc8164bb03d8944fb9c0b7a5ae.png)

**热点选题捕捉**

![](img/ca209f131617de96d6860b6ecb2a1a12.png)

**个人博客站点**

![](img/b539a62c2c6285d0ccd176d3fc60a230.png)

**SKILL 技能清单**

![](img/fca1edd0a2f12453b5275b1789f3beab.png)

**PPT 演示页**

![](img/be14907019b8106bcf20d613a0725c71.png)

接下来我会讲讲这些站点是怎么搭起来的，以及怎样让它们持续替我干活。

首页主要突出网页生成能力。编程本来就是 AI 的强项，关键是怎样让人直观看到结果。如果你用的是腾讯云，可以参考我这套方式，把 Web UI 打开，再借助这一个入口展示更多页面。

### 一、配置 Web UI 入口

1. 先让小龙虾帮你把反向代理配好。

请它在服务器中安装 nginx，并将 http://localhost:18789 配置为反向代理目标。

![](img/ce26d66f9600b1d5e6497310232fa9da.png)

配置完成后，到云服务控制台找到对应实例继续操作。

![](img/f755107e93365dbe439d628f37385c16.png)

点击登录。

![](img/7ea1e5196662531c5af1bbc9666e9c91.png)


![](img/c273b3881080a9fbb3bc437220601b04.png)

进入后，你会看到类似这样的界面。

![](img/071b7bac475a93d9d8b2cb9ae8adcf97.png)

然后回到腾讯云服务器页面，在概要里获取服务器内外网 IP，并填入网关配置。

![](img/b9e5f6c7422580fae591ef8273def74c.png)

在“网络与域名”区域，复制“（内）”后面的 IP。

![](img/2789660cf7f2598fc8ff4809a947c98b.png)

复制完成后，返回刚才登录的命令行页面。

![](img/6ced27fa1fa7cc977d6b6840f1f69f23.png)

执行下面命令并回车：

vi ~/.openclaw/openclaw.json

打开后按 i 进入编辑状态。

![](img/199a9c38c40c2ef52658e515e95c5061.png)

找到 gateway，把 http://IP:18789 添加到 openclaw.json 中 gateway 下的 allowedOrigins。这里的 IP 使用内网地址。

![](img/e0f967d4a4e2f8ad355800da698c3432.png)

**这一步别漏，漏填可能导致保存失败。**

![](img/32fa8e8b071d5be0c642c1cdffc6d8f6.png)

编辑完成后，按 Esc。

![](img/a3d85f893136fa9809de8975e7850d9e.png)

输入 :wq，然后回车。

![](img/edea666dba2fdb2961bf8f2a6c8e1ee7.png)

退出后，再执行 openclaw gateway restart。

![](img/93e926e2aec6ab2a930e20cef41b531d.png)

接着到网页防火墙中，把 80 端口放行。

![](img/f6ce22fca56c2800ec3b07bf3a5375f5.png)

最后打开你的 IP 地址。

这样就能通过浏览器访问云服务器上的页面了。

### 二、搭建个人 IP 网站

访问打通之后，再做一个完整网站就简单多了。

1、个人站点先做展示首页，还是先做知识库存储？

除了 PPT 生成技能，其余页面基本都是我通过自然语言描述后生成的。

比如我会提出：做一个基于 Hexo 的博客系统，每次生成文章时，把文章风格也保存进博客。

面板中目前确认有 14 个技能：

系统技能 7 个：

1. Coze-Image-Gen

2. Essence Distiller

3. frontend-slides

4. OCR-Skill

5. RedBookSkills

6. WeChat-Coze-Publisher

7. youtube-instant-article

工作区技能 7 个：

1. baoyu-post-to-wechat

2. ddg-search

3. find-skills

4. Self-Improving Agent

5. skill-creator

6. wechat-article-publisher

7. xiaohongshu-deep-research

过去运维还要围绕 Claude Code 操作，现在直接在面板里与 OpenClaw 交互。它不只是一个工具变化，更像下一代软件的入口。

很多人希望一步到位，但事实并非如此：AI 可以帮你完成大约八成的提效，剩下两成仍然要靠自己落地。总想追求一次到位的完美主义，反而容易卡住。

愿你的小龙虾也能越来越懂你。