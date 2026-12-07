# Obsidian 一键发👸号，两步搞定

![公众号首图.png](img/16cd53e5c11f302aa7cb78ad3177ffbb.png)

很多人已经把 Obsidian 当作自己的“第二大脑”。不过在 Obsidian 里写完笔记，再同步到👸号，步骤总是显得麻烦。

过去我靠墨滴做排版，成果还行，但得掏钱。后来又试过不少自动化工具，它们能一键把内容塞进草稿箱，却在发布前看不见最终样子。发布之后才惊觉排版全乱了，只能删掉重做，特别恼火。

现在我用的方案是：在 Obsidian 左边窗口敲 Markdown，右边窗口即时呈现👸号样式；落笔之后，一点即可把草稿送入👸号草稿箱。完全摆脱墨滴，也不用 Skills，还能自由修改 CSS。

## 需要准备的工具

1、BRAT 插件  
2、obsidian-mp-publisher

BRAT 的 GitHub 地址：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy  

```

```

### 什么是 BRAT，为什么要用它？

通俗讲，BRAT 就是 Obsidian 里的一个工具插件。它能让你把还没进官方库的测试版或第三方插件装进 Obsidian，并且自动检查更新，安装方式是通过 GitHub Release 地址直接导入。

用它的理由很简单：obsidian-mp-publisher 尚未列入官方社区插件，官方商店搜不到它。这时候就需要 BRAT 出马，直接通过 GitHub 地址把第三方插件安装进来。

### 安装 BRAT

#### 第一步：在 Obsidian 设置里找到第三方插件选项，把安全模式关掉

设置按钮位于左下角齿轮形状的图标中。

![图片.png](img/e46d1f05edf084a433c2758714639ea2.png)

#### 第二步：点「浏览」，搜索 BRAT 并安装，然后启用

![图片.png](img/677af6e213cd15201ba6f3e10c3010df.png)

#### 第三步：BRAT 启用后，去它的设置页面，点「添加插件」

要找 BRAT 的设置，还是去左下角的小齿轮，打开后在弹出窗口左侧的插件栏里定位。

![图片.png](img/50351ce86927bb4907ebc29e70be3555.png)

## 2、安装 obsidian-mp-publisher

### 添加 MP Publisher

进入 BRAT 设置面板，选择「添加 Beta 插件」

![图片.png](img/ed0746b8b9af7c49d34c549b2e445824.png)

#### 输入地址：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy  

```

```

![图片.png](img/df1be775b646f11b47a9e57289c556e1.png)

BRAT 会自动帮你下载并安装。安装好之后，到 Obsidian 的第三方插件列表里把它启用就行。

添加完之后，MP Publisher 就会出现在第三方插件列表中。

![图片.png](img/44741f9cda0a4346d4f0c5eabcd6692b.png)

MP Publisher 安装好了。

### 配置自动发布

配置起来也不复杂，只需准备两个东西：**AppID 与 AppSecret**。

登录🛰️公众平台后，进到「设置与开发」下的「基本配置」页面，把 AppID 和 AppSecret 复制下来，贴到插件的设置栏里。

还有一步很多人会漏掉——配置 IP 白名单。得把你电脑当前的公网 IP 添加到🛰️后台，不然发布时会弹出 40164 错误。

装好之后怎么用？

先打开你要发布的笔记，然后在命令面板里搜「MP Publisher」，调出预览窗口。

![图片.png](img/0479291ab03b78fc33730954189bc7db.png)

界面分两边：左边写 Markdown，右边实时显示👸号的渲染效果。

它支持的格式挺全面：标题、加粗、代码块、表格、引用、脚注都在列。Callout 提示框也能用，连数学公式都会自动变成图片。

不喜欢自带样式？插件内置了好几套主题。如果还不满足，可以自写 CSS，以 `.mp-content-section` 作为根选择器。

预览确认无误后，点一下发布，内容会自动进到👸号草稿箱。改完再次发布，会自动覆盖原草稿，不会建立重复条目。

图片也会自动传到🛰️服务器，省得你一张张手动上传。

完整流程很简单：**Obsidian 撰写 → 预览核对 → 一键送草稿**。

和以前先复到墨滴、再复到👸号的做法相比，省了三个步骤；和 Skills 直接推草稿箱相比，多了一个预览环节。既不花钱，也避免了重做。

要是你也用 Obsidian 写👸号，花五分钟把这两个插件装好，写完就能直接发布，再也不用为排版绞尽脑汁。

* * *

> 你好，我是XXX  
> 国企职场人，一岁女儿的90后奶爸  
> 白天上班，晚上带娃，深夜钻研AI  
> 深信：只有能复利的事情，才值得投入时间  
> 好用的工具，我会手把手教你用  

* * *

希望这个教程对大家有帮助。

> 获取👸号/AppID/AppSecret 的路径：🛰️公众平台 → 设置与开发 → 基本配置  

> [BRAT 插件地址](https://github.com/TfTHacker/obsidian42-brat)  

> [MP Publisher 地址](https://github.com/joeytoday/obsidian-mp-publisher)