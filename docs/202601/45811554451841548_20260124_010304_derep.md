# 三次沟通，跑通 PayPal 订阅





你好，我是XXX。

此前我介绍过 PayPal.cn 已支持个人卖家入驻，并给出了注册路径。现在不少读者已经拥有卖家账户，却卡在下一步：站点如何接入 PayPal 并完成订阅扣款？

这篇文章记录我最近一次真实落地过程。

## 00 先确定收费方案

我的网站此前已完成定价和权益规划，页面上只放了一个 waitlist 入口。现在要做的事很直接：把这个入口替换为真实的 PayPal 订阅按钮，并把支付结果同步进数据库。

如果你的商业模式还没梳理清楚，建议先把权益和价格定下来，否则后续接入会反复修改。

## 01 在 PayPal.cn 获取接入信息

进入 PayPal.cn，找到首页的「去集成」入口：

![](img/c4f1aa50555026d1545073be405d3fbb.png)

页面随后会带你去 PayPal.com 的 Checkout 介绍页，选择「立即开始」：

![](img/6e0379b5663edd9bc71d268e16ef8e10.png)

在引导流程里，选择「在网站上自行集成 PayPal」：

![](img/77e459e47e76f8e444c1e23918a0bcde.png)

下一页选择「获取标准版」：

![](img/f948fedd292ee1f92e72d53e804f3ea8.png)

完成后会获得两组凭证：沙箱环境的 Client ID / Secret，以及正式环境的 Client ID / Secret。

![](img/89e3ce6817ba48a480b94f3f7e2eac87.png)

## 02 第一轮沟通：让 AI 搭好支付骨架

我使用 Codex（5.2 xhgh 模式）。下面是我实际使用的提示词结构，你可以根据项目改写：

```
根据当前项目信息和价格权益设计，帮我完成 PayPal 的集成，
要求数据库设计通用（便于后续 Stripe 的接入）。

参考集成文档：
https://docs.paypal.ai/reference/sdk/js/v6/reference
https://developer.paypal.com/docs/subscriptions/integrate/
```

这一轮，AI 通常会完成几件事：建立订单、订阅、支付记录、用户权益等数据表；接入 PayPal SDK，覆盖前端按钮和后端创建/校验；把支付结果写入数据库，并预留后续接入 Stripe 的能力。

![](img/8d1898c064746b8d1b359e0cf2f643eb.png)

就我的使用感受看，Codex 的自动化程度已经很高，几乎不用频繁人工修正，就能把数据层、服务层、路由和按钮串起来。

## 03 第二轮沟通：写入密钥并生成 Product / Plan

把刚拿到的 CLIENT_ID 与 SECRET 填入项目 .env 或部署环境变量：

![](img/7e36b83bdff6f1e308e21c2469605a84.png)

接着继续告诉 AI：

```
CLIENT_ID 和 SECRET 我已填入 env。
你帮我根据以下文档，创建好 product 和 plan：
https://developer.paypal.com/docs/subscriptions/integrate/
```

它会先用 OAuth 换取访问令牌，再请求 PayPal 的订阅能力，生成 product_id 和 plan_id；多数情况下，还会同步补进配置。

![](img/b4426350d7cca1d3d7fee8dc5092771b.png)

你也可以到 PayPal Developer Dashboard 检查：

[https://developer.paypal.com/dashboard](https://developer.paypal.com/dashboard)

![](img/668340291e076edc3f3af9a9c396cbcd.png)

## 04 第三轮沟通：配置 Webhook 并本地调试

做订阅支付，Webhook 无法绕过。它的作用是把订阅建立、扣款成功、续费异常、用户取消等通知传回来，保证数据库记录和 PayPal 不脱节。

打开 PayPal Developer Dashboard，选中你的应用，在 Webhooks 区块添加回调地址：

![](img/9d20176685ee30ddc0fbecdffbb218bd.png)

本地阶段缺少公网入口，我会让 AI 起一个代理服务；这次我选的是 Cloudflare Tunnel：

```
我要调试 webhook，你帮我挂一下 cf 代理，本地 3000 端口
```

![](img/503439623115ab38a6c07ea6f2c17e6a.png)

等 AI 给出可访问链接，再将它填入 PayPal 的 webhook 设置。

若项目属于订阅制，优先选择订阅类事件；如果暂时拿不准，调试期可先全部勾选，之后再慢慢裁剪。

![](img/be02f281d3632f33b7a3466cd9fcfed0.png)

![](img/070dc1c38ca4f0ca0fe0e1082c653b8b.png)

## 05 沙箱实测：用测试买家完成付款

最后一步，是在 Sandbox 中完整走一遍。

在左侧导航找到「Sandbox 测试账号」，新建或查看一个买家测试账号：

![](img/06c9d3ef7e278b911af85d81a3b4ac2f.png)

![](img/b48d33fe15699685f534aff46bce84e4.png)

本地发起支付时，用这个账号的邮箱和密码完成登录与付款：

![](img/c13af513b4a7257be48d210a2c952561.png)

系统会模拟一个虚拟买家走完沙箱付款：

![](img/f454afb35700a31e3cdde13d4148dc23.png)

当付款结束，回到 Webhook 日志中查看回调记录；如果事件成功到达，同时数据库状态同步无误，就代表沙箱链路已经跑通。

![](img/418357a313a9d1b903511c0d9f0fcf39.png)

## 06 切换正式环境：更换密钥并重建配置

沙箱测试没有问题后，就可以把配置切到 Live 正式环境：

1. 将 .env 中的 CLIENT_ID / SECRET 替换为 Live 凭证  
2. 检查 API_BASE 或请求域名是否指向正式环境  
3. 请 AI 在正式环境重新生成 product 与 plan  

当时用到的提示词如下：

```
env 我已经改成正式环境了，你帮我改一下 API_BASE，
并且创建一下正式环境的 product 和 plan 吧
```

![](img/39d84eae8ad9acd363f68941f611ca56.png)

走到这一步，PayPal 订阅接入就收尾了；剩下的动作就是提交代码并部署上线。

## 写在最后

放在传统开发流程里，接入订阅付款往往要读大量资料、补齐各种异常分支、搭建订单与订阅模型，还要反复调试回调。

而这一次，我仅通过大约三轮交流，就完成了整套订阅支付体系的落地。

进入 AI 编程阶段后，真正重要的是把需求讲透、把密钥配齐、把最终效果确认到位。

本次复盘就写到这里，推荐大家尽早适应新的 AI 开发方式。

我判断，今年 AI 编程的进展，可能会超出现在很多人的想象。