# DeepSeek接入WPS：办公效率升级实操



现在处理文档，AI已经不只是“锦上添花”，而是能实实在在减少重复劳动。DeepSeek在文本生成、润色、翻译等场景中表现亮眼，但不少人的使用方式还停留在网页端或本地环境之间来回切换，流程被切得很碎。

下面以WPS为例，讲清楚怎样把DeepSeek接入Office与WPS办公环境，让写作、修改、翻译等操作尽量在同一个界面里完成。

## 一、前置准备：装好WPS，拿到API密钥

**（一）先确认WPS已经安装**

电脑里需要先有WPS Office。如果还没有，可以前往金山办公官网获取并安装最新版本：  
[金山办公官网](https://www.wps.cn/)

**（二）注册DeepSeek账号并创建密钥**

1. **完成账号注册**

用浏览器进入DeepSeek官方网站：  
[DeepSeek官网](https://www.deepseek.com/)  
找到页面右上角的注册入口，按提示填写信息即可。

![](img/eee1756b869ca0eb0da199a825947e28.png)

2. **登录后生成API密钥**

账号注册完成后登录，进入右上角的API开放平台：  
[API开放平台](https://platform.deepseek.com/usage)  
在API管理页面选择创建API，给这个API起一个便于识别的名称，确认后系统会生成一串密钥，记得复制保存。

![](img/8f764fe3988aee8bb548f0073eccdb68.png)

## 二、在WPS中完成DeepSeek接入

先获取Office AI插件，下载入口如下：

**[百度网盘](https://pan.baidu.com/s/1rkifOXzslIkR-64W6Ek3Mg?pwd=bp27)**  
**[迅雷网盘](https://pan.xunlei.com/s/VOIOQ4X7ob4rrAN3oUw0oEyhA1?pwd=c3xh#)**  
**[夸克网盘](https://pan.quark.cn/s/3d1069ae0002)**  
**[UC网盘](https://drive.uc.cn/s/1aac3fd9cfe64?)**

下载完成后，运行安装程序：

![](img/443f9cf2cee4377e7713859cfb05b592.png)

![](img/1ff16ae563c56734bd1d6832f7432a05.png)

安装结束后打开Word，界面中会出现新的Office AI选项卡。进入该选项卡后，点击设置，再打开大模型设置页面。在这里启用本地部署开关，并点击API Key。随后在大模型下拉选项中选择DeepSeek，在模型名中选择DeepSeek R1。

![](img/e34b9d88f4488b017e3f97f060122d7f.png)

点击保存时，如果系统提示尚未安装私有化服务器端，不必紧张，按确认继续安装即可。

![](img/85b61ec788d626a0d072aa591ad62b07.png)

![](img/a5e04617e488c8aef14a3846176ec8f3.png)

安装完成后，点击界面右侧的Office AI，在弹出的面板中选择登录。登录成功后，就可以直接在这个面板里调用DeepSeek进行内容生成。

![](img/efc2fffb76d84221850ad10998405dd7.png)

如果配置一切正常，页面会呈现出正常可用状态。

![](img/1d41d165eb1df885fc8136d0112fa7ae.png)

## 三、总结

把DeepSeek接入WPS，不只是多了一个AI入口，更重要的是让文档编辑、内容生成、润色和翻译等工作能在更集中的环境里完成，减少来回切换带来的打断。

按照上面的步骤完成插件安装和模型配置后，日常办公中的很多文本任务都可以交给DeepSeek辅助处理。无论是写初稿、改表达，还是做多语言转换，都能更高效地完成。希望这套方法能帮你把办公流程理顺，让效率提升得更明显。