# 800块的第一单，我用Cursor做成了网站







刚交付了一个报价 800 元的小网站项目。甲方说得很清楚：用 PHP FastAdmin 打底，用户登录之后填进一篇文章链接，挑一个👸号，系统去调 Coze API，把文章内容推到指定的那个号上。

把这篇复盘看完，哪怕你一行代码都没写过，也能自己把网站搭起来。

接活之前，我的底子薄得可怜——只看得懂特别简单的 Python 脚本，SQL 语句倒是会写几条。PHP 是编程语言这件事我知道，FastAdmin 却完全没听过。接下这一单，一半是碰巧，一半是一股盲目的自信。

这回我换了套干法：全程让 AI 编码工具 Cursor 打下手。下面就把整个过程和我的感受完整记下来。

**甲方最初提的要求：**

项目的思路是把手头现成的资源（PHP 环境、FastAdmin 框架、服务器）串起来，快速跑通一个具体功能：

*   技术底座：PHP FastAdmin

*   账号怎么来：由管理员在后台统一开号，前台不做注册入口。

*   👸号怎么管：管理员在后台录入多个👸号，每个号配好自己的 appid 与 appsecret。

*   用户怎么用：普通用户登录，贴一个来源文章链接，从下拉列表里挑一个已配好的👸号，点按钮；系统把链接、所选👸号的 appid 和 appsecret 打包成参数，交给 Coze API 去跑。

*   结果怎么看：Coze API 回什么，页面上就显示什么。

# 一、先把需求捋顺

需求到手，我得把这一堆零散的点拼成一套说得通的技术路线。最省事的办法，就是把甲方的原话连同我自己的理解一并贴给 Cursor，试探它能不能吐出一份结构化的分析。

本机的 FastAdmin 标准环境装好之后，我把关键需求整理成一段话扔了过去：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

它给出的分析相当规整。

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

# 二、和 FastAdmin 的第一次照面

## 1、它到底是个啥

### （1）先问 AI

卡住的地方就交给 AI，我张口问 DeepSeek：FastAdmin 是什么。

> 老实说这段回答我压根没读懂，但也不想在细节上耗时间，先往下走。

![图片.png](img/1f2c5f6906ee1cdcefbf5a63d68dad58.png)  

### （2）转去 B 站找教程

![图片.png](img/25cc4e35049e7db49bf6a960f37cfec9.png)  

## 2、把 FastAdmin 装到自己电脑上

FastAdmin 是开源的，照着官网的安装视频在本地搭环境就行

( https://www.fastadmin.net/video/install.html)

### （1）Windows 版宝塔面板

> https://www.bt.cn/new/product\_windows.html

![image.png](img/fb40b2396f2570c461af7fdc8ef8f5f6.png)  

![image.png](img/371dc94e92d154a021b68525d292cb32.png)  

宝塔的 Windows 版只认 Windows Server，我手上的普通 Windows 要跑得先架虚拟机，太折腾。

### （2）换成 Windows 版小皮面板

为了省时间，我改用了小皮面板。

> https://www.xp.cn/php-study

![image.png](img/d59b356380a2a7a2d7652915490b7f71.png)  

![image.png](img/12a1410012a51f46fff19f5d31274afa.png)  

### （3）把 WNMP 跑起来

![image.png](img/399f71f295c1ce4c38890ceb7e135cf6.png)  

### （4）补上 PHP 与数据库管理工具

官网特别提醒：PHP 得挑 7.4，7.1 到 7.3 那几档已经不再维护了。

![image.png](img/3c0583d1b68675cc59cb80f878a32780.png)  

![image.png](img/e78e2018988239f07349085d5dab6fd8.png)  

### （5）在网站菜单里建站点和库

![image.png](img/5a5a517dbf615c79dad98fc8892d86f5.png)  

![image.png](img/f133eb13cec1bf7d1109a3ebfb4cbeff.png)  

![image.png](img/6bd9a99456de91e33703d796c1992492.png)  

![image.png](img/453c1768fb59499c183dcef062f1e35f.png)  

伪静态规则：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

### （6）把 FastAdmin 完整包拉下来

> https://www.fastadmin.net/download.html

![image.png](img/737bb4d73e043ae23d0deddc6a669bb9.png)  

压缩包解开，里面的东西一股脑挪到面板默认的网站根目录。

![image.png](img/e6d6c8360e43ff8b7bffe71aadebb845.png)  

![image.png](img/5b017fb9970c3333bfbb136107bf619f.png)  

### （7）回头改一下面板的根目录指向

![图片.png](img/8ecf445a9227198c50eea81003c57c87.png)  

### （8）走安装流程

浏览器里敲 www.fa.com，安装页会出来，数据库账号密码和管理员密码都在这一步定。

![图片.png](img/dfa7ea676708648165d0a74a0a76cc4d.png)  

### （9）登进去看看

后台入口：http://www.fa.com/royvqIZJSl.php

后台账号：admin/admin123456

前台入口：http://www.fa.com

前台账号：test123/test123 admin/admin123456

![图片.png](img/5156af63ab11fc3fc8ecb7c6eddac61f.png)  

![图片.png](img/2d87a93879f16bc538b09841450151d7.png)  

### （10）把调试开关打开

去 .env 里把 debug 改成 true。不打开调试，后台根本加不了新配置项。

![图片.png](img/9753ddc4ca3260bf972e3f3c34445305.png)  

![图片.png](img/eb177450dbee21a04cffca26c45e8b8c.png)  

# 三、让 Cursor 动手改代码

## 一）把刚下载的 FastAdmin 代码在 Cursor 里打开

![图片.png](img/93acef9abb4f87374ff23ba29eb8ca26.png)  

![图片.png](img/3cdfa6beb23288f428dfc9f6c1b635b1.png)  

## 二）模式切到 Agent，模型选 Claude3.7

![图片.png](img/982d67f15ca4bd018cf1b2b8538401ad.png)  

## 三）照着需求分析里定好的步骤写提示词

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

提示词 1：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

提示词 2：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

提示词 3：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

提示词 4：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

提示词 5：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

## 四）SQL 得自己动手跑

Agent 模式用下来，我发现 Cursor 碰不了 SQL 文件里的那些数据库操作。

文件里写好的语句它执行不了，只能我自己抠出来，丢进数据库管理工具里手动跑一遍。你可以把 SQL 文件想成一个记事本，里面记的全是专门跟数据库这座大仓库对话的指令。

![图片.png](img/77c9ca9adf5a06b35bd7ebf6781344b4.png)  

![图片.png](img/7736c197bf1fceb1d622148d7779ccc8.png)  

小皮面板首页就有数据库工具，打开 SQL Front，选中目标库，进 SQL 编辑器，把语句粘到右边那块输入区，点绿色三角，开跑。

![图片.png](img/43b50e3fd2726c2ce69062d081ba7a35.png)  

![图片.png](img/adb6cf913a35721e82c49b10d4e0786c.png)  

# 四、把 Coze API 的配置弄到手

想让 API 把某个工作流跑起来，得备齐两样东西：一个工作流 ID，一个令牌。目标工作流打开后，看地址栏 workflow\_id 后面那串数字，它就是工作流 ID。

![图片.png](img/a94161ade5d44e668e6611bb43db0d01.png)  

接着回首页，路线是：扣子 API → 授权 → 个人访问令牌 → 添加新令牌 → 挑过期时间 → 勾上工作流 → 范围选指定工作空间下的个人空间 → 确定。

令牌窗口随即弹出，点复制，收好别弄丢。

![图片.png](img/3b54cb093c9c55b685f8e1c0e6baae5f.png)  

想验证一下，就点执行工作流：token 那栏贴令牌，workflow\_id 那栏贴 ID，再把工作流的入参填好，右上角运行一点，返回结果里就能看到实际效果。

请求长什么样、响应长什么样，这下都清楚了。把这两份格式交给 Cursor 当参照，请求代码和解析返回结果的代码就交给它写。

![图片.png](img/a34c95aec3480c2c796d40219cee43ce.png)  

令牌和工作流 ID 都配齐之后，在页面上丢一个文章链接，选好👸号，工作流一跑，文章就被改写并落进👸号的草稿箱。

![图片.png](img/f8af1082c6abdbf72592f8d2fe06c7fc.png)  

# 五、几句收尾的话

这单开始的时候，PHP 和 FastAdmin 对我来说基本是空白，正因为先把钱接了，才有了逼自己快点学的那股劲。过程一点都不轻松：环境部署把我卡了很久，Cursor 改代码、生成代码也不是每次都能一次到位，中间我好几次都想撂挑子。

好在咬牙撑着，一遍遍试，障碍一个个被搬开，功能最终都跑通了。回头看，Cursor 在梳理结构和打底代码这两件事上确实帮了不少。

这一趟下来我最清楚的一点是：AI 工具再强，撞上陌生领域和真实开发里的种种麻烦，肯学、会解决问题、加上不轻易认输的那股韧劲，才是把事情做成的东西。

除了到手的收入，我还白赚了一套从零啃下一门新技术栈的经验——把压力拧成动力，这笔买卖不亏。