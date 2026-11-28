# Github Copilot 直通 Claude 3.5 教程

文/若辉  
发布：2025-04-19 02:02:06  
原文：https://wx.zsxq.com/dweb2/index/topic_detail/8852245825585142

这次分享一个能落地的思路：借助 Github Copilot 来访问 Claude 3.5。官方入口是 [https://github.com/copilot](https://github.com/copilot)，每个账号每月都能获得 50 次模型调用福利。

如果页面无法正常打开，就需要用到下面几个小操作。

# 先查出 GitHub 的 IP（能正常访问可略过）

这里以 Windows 10 作为演示环境。先打开 [https://tool.lu/ip/](https://tool.lu/ip)，在搜索框里输入「github.com」，然后点击「查询」。

查询结果里会出现一串数字地址，把它复制保存。

![](img/f36148bbc32c97083e021366bdd51cdd.png)

# 用管理员权限启动记事本

只有管理员身份才有权限改动 hosts。点击电脑左下角的搜索框，输入「记事本」，再选择「以管理员身份运行」。

![](img/0c0a4c0ee39000f47fce409568e451f5.png)

打开后，依次点击文件、打开。

![](img/e8363c3dffeab48b22aa73bb226bf9a8.png)

在弹出的地址栏里粘贴 `C:\Windows\System32\drivers\etc\hosts`，然后点击「打开」。

![](img/5e31e0bfa95337929c453b9808c48015.png)

把文件拉到最底部，新增一条记录，把刚复制的 IP 与 [www.github.com](http://www.github.com) 对应起来。随后按 Ctrl+S 保存。

![](img/5c451405116cfca3cfce4403934cdcb3.png)

此时再访问相关页面，就会顺畅很多。

# 完成 Github 账号注册

回到 [https://github.com/copilot](https://github.com/copilot)，选择「Create an account」创建账号。

![](img/a5121b626d8e30234477fa6bb923a591.png)

完成账号创建，并登录。

![](img/73330f04aae7f1661f6f396e5cfd9c7e.png)

如果页面提示需要邮箱校验，就去邮箱里找对应邮件。

![](img/9a9afe0205b3cdc85e622b6d33855d4f.png)

GitHub 发来的邮件是全英文，找到里面的 6 位数字，填写后点击「Verify」。

![](img/e00e5024c1eb9716c8e5c975f18f7d8b.png)

# 切换模型并体验 Claude 3.5

进入之后，看到的就是 Github Copilot 首页。

![](img/9f6f6b9a17e7de5e4c87a3a4f8a1d606.png)

页面默认使用的是 GPT-4o，点击下拉菜单就能切换模型。

![](img/ed4a842847fe4df2de3f4e7dbafbe398.png)

下方输入框可以直接发起提问。

![](img/f9bc9de8e875c64bdccf46a4108387ca.png)

第一个图标用来查看过往对话，第二个图标用来开启一段新的聊天。

![](img/94f031e6b6a42bbd6a395aa789bd3759.png)

历史会话会集中展示在这里。

![](img/163047e89f0d39c3d524fef276c7195e.png)

每位用户每月有 50 次免费额度。由于内置了偏编程方向的提示词，有时遇到非编程问题会被拒答；这时只要新建对话，让提示词环境发生变化即可。

（结尾提醒：如果突然打不开，可能是 Github 官网的 IP 又变了，按上述步骤重新操作一次即可恢复。）