# 腾讯云部署 OpenClaw 并接入🛰️全流程

本文由 andy（周安迪）整理，时间标注为 2026-03-26 06:08:18，原始讨论可查看：https://wx.zsxq.com/dweb2/index/topic_detail/45811252421148418

这篇内容把 OpenClaw 连接🛰️的整套做法重新梳理了一遍，步骤更清晰，按照顺序操作即可完成。

一、先完成服务器购买

1.1 在浏览器中打开腾讯云活动页：https://cloud.tencent.com/act/pro/openclaw

![](img/6e999187bb7da66da6eec7f14efb228c.png)

1.2 选定需要的规格与机房位置，再点击【立即购买】。

![](img/4ddf07355a89be2333784f50acc56c0c.png)

1.3 勾选同意相关条款后，进入下一页。

![](img/5590e2a9720d56f72804f278b31ccb59.png)


![](img/bde82addd4bb9cf8d204f9549612ccbd.png)

二、开通 MiNIMax Coding 套餐

2.1 进入 MiNIMax 登录页面：https://platform.minimaxi.com/login，使用手机号与验证码完成登录。

![](img/540ba4dc2577a87ae140e199a538a913.png)

2.2 前往订阅页面：https://platform.minimaxi.com/subscribe/token-plan，可按按月或按年方式选择。若使用频率不高，建议先选 starter 套餐。

![](img/9f702c2c49e52a25143efd423544ec6f.png)

2.3 在 token plan 中找到 api key，并将其复制保存。

![](img/a8f63bdefb5895dff9abefcd46fd9eb2.png)

三、在腾讯云侧完成 minimax api key 配置

3.1 在浏览器中打开实例应用页：https://console.cloud.tencent.com/lighthouse/instance/detail?rid=4&id=lhins-p1f0hde6&tab=application

![](img/3200aee02f3ee0a61411f02d19942595.png)

3.2 让🛰️与 OpenClaw 建立连接

![](img/7088a099076cc9cf014b02b18f17f243.png)

先在【🛰️】入口处进行点选，然后执行【前往收起】。

![](img/b05727e9550e4e499599d599db286a6a.png)


![](img/31a68f42d2fa3721d37e6c618f62ea02.png)

把页面刷新一下，如果出现“已连接🛰️clawbot”字样，就代表绑定成功。

![](img/8d36bc6c25c94055586272bb2a1f04b1.png)

之后可以直接在🛰️里发送消息进行测试，例如询问“你能干什么?”

![](img/9a4514e24d58d4371dda49e310167636.png)