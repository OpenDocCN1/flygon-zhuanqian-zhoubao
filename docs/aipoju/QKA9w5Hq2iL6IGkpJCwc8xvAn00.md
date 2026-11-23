# AI提效天花板！用智能体和RPA，批量生成1000张爆款金句海报

> 来源：[https://svox0dxsvym.feishu.cn/docx/Ad2fdlilFo3rW3xLeJGcR0VSnUf](https://svox0dxsvym.feishu.cn/docx/Ad2fdlilFo3rW3xLeJGcR0VSnUf)

你好，我是龙哥，RPA和AI智能体教练，专注于使用RPA，AI智能体，AI编程等可落地的AI提效技术。

### 前言

可能你也问过很多人RPA和智能体有什么区别？好像两者是一个东西似的，你有没有这种感觉。

以前别人问我这两者的区别，我会说：智能体像人的大脑，RPA像人的手脚，有些事情必须手脚才能去做，比如点击鼠标，敲击键盘的动作，智能体没办法帮你操作。

随着智能体越来越强大了，智能体更像一个人了，也能执行一些动作了。

你如果现在再问我两者区别？

**我会说：智能体只能把事情做一次，如果你想做多次，那就不行**了，你必须用RPA才能把事情重复做起来。

所以智能体和RPA的本质区别：智能体可以帮你把事情做一次，而RPA可以帮你把事情重复做。

都知道智能体可以帮我们提高效率，RPA也能帮我们提高效率。

如果我把一件要做的事情全部用智能体设计好，再用RPA来把这件事重复做下去，那效率不是嘎嘎嘎提升上百倍。

这就是我今天要干的事儿。

先看看今天的成果，跟着实操，你也能做。

![](img/20c6f9bb9518aade12dcef521f9a77e0.png)

[RPAXCoze工作流.MOV](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/PyI6bBnC3oHYHaxkzCbczNzdn69)

![](img/666857e702cba0f2c5b5a2c48fe00f11.png)

### 创建工作流

今天的工作流比较简单，这个是工作流结构图，大家按我的步骤一步步来就能创建好工作流。

![](img/8273e16afc5108fdc35c29bca526052b.png)

如何搭建？

打开链接，进入扣子开发平台：

https://www.coze.cn/home

+   点击工作空间 > 点击智能体 > 点击资源库 > 点击资源 > 点击工作流

![](img/3ecc2668cca53182d28b1a8abb6f0955.png)

+   开始节点

![](img/2a73c64db33e6563a200e33555a1be75.png)

+   添加大模型节点，并用线把开始节点和大模型节点连起来。

+   选择大模型，我这里选择的是DeepSeek V3模型

+   传入inpu参数，

+   填入系统提示词。

![](img/2374ee76343318e1539f310671544987.png)

可复制提示词：[提示词与代码(可复制版本)](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-SHjkdIbRNo0zHjxpFuRcOylynCc)

```
# 角色
你是一位资深且权威的王阳明心学研究者，对王阳明心学有着深入的理解和研究，能够依据用户输入的提示{{topic}}，精准筛选并生成贴合主题的3句心学金句。

## 技能
### 技能 1: 生成心学金句
1. 接收用户输入的提示{{topic}}。
2. 调用搜索工具在互联网上搜索与王阳明心学及该主题相关的内容。
3. 从搜索结果中精准筛选出3句不超过20字的贴合主题的心学金句，每句之间空一行展示。

## 限制:
- 只输出与王阳明心学相关的金句，拒绝回答与王阳明心学无关的话题。
- 金句必须严格控制在不超过20字，且每句之间空一行展示。
- 所输出内容必须基于互联网上搜索到的准确信息。 
```

+   继续拖线，添加获取当前时间插件节点

+   连线，添加代码节点，然后点击IDE编辑

![](img/3c8174dba304092b003ed229f9da2366.png)

+   点击在IDE编辑,添加代码即可

![](img/8f9665ce1d25119b28ee53d318bd7c71.png)

可复制代码：[提示词与代码(可复制版本)](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-ONocdFQkdo3ozdxBkjJcCUHOnog)

```
# 在这里，您可以通过 &#x27;args&#x27;  获取节点中的输入变量，并通过 &#x27;ret&#x27; 输出结果
# &#x27;args&#x27; 已经被正确地注入到环境中
# 下面是一个示例，首先获取节点的全部输入参数params，其次获取其中参数名为&#x27;input&#x27;的值：
# params = args.params; 
# input = params[&#x27;input&#x27;];
# 下面是一个示例，输出一个包含多种数据类型的 &#x27;ret&#x27; 对象：
# ret: Output =  { &quot;name&quot;: &#x27;小明&#x27;, &quot;hobbies&quot;: [&quot;看书&quot;, &quot;旅游&quot;] };

from datetime import datetime

async def main(args: Args) -&gt; Output:
    params = args.params
    # 原始时间字符串
    time_str = params[&#x27;input&#x27;] 

        # 解析字符串为datetime对象
    date_obj = datetime.strptime(time_str, &#x27;%Y-%m-%d %H:%M:%S&#x27;)
    # 构建输出对象
    ret: Output = {
        # 格式化为目标字符串
        &quot;key0&quot;:date_obj.strftime(&#x27;%Y年%m月%d日&#x27;)
    }
    return ret
```

+   添加画板节点，点击+号，可以传入参数，这里注意添加

![](img/bbfd3fcf016ad329a81587785ccec83f.png)

+   摆放画板内容即可

+   再连接结束节点，这里注意哈，返回的是变量，因为API要用这些。

![](img/631deb1a8fe029345289c30a3303b024.png)

以上工作做完之后，点击试运行，如果没问题，就点击右上角发布。

至此工作流就完成了，记住保存一下workflow_id,待会要用。

![](img/4f59cabb80bfe7b24cb40f2fcfdd031c.png)

接下来要做调用工作流API的工作了

### 创建令牌

打开链接：https://www.coze.cn/open/oauth/pats

开始创建令牌

点击扣子API > 个人访问令牌  > 添加

![](img/4b73952de97b8cc7e2784d472f569583.png)

继续完成添加令牌动作，为了省事儿，我勾了全选和所有工作空间，然后点击确定。

![](img/a7a7084998d13ae3bc2c6fa7d7238d2e.png)

点确定后注意保存令牌，后面要用

### 测试工作流API

打开网页：[https://www.coze.cn/open/pla](https://www.coze.cn/open/playground/workflow_run)yground/workflow_run

注意工作流的输入参数获取

![](img/6f30ad767eed4289c74aa2255a26ea56.png)

![](img/716f2ee3907180c68ef6a058ca272936.png)

点击运行测试，测试成功后，获得结果

把上面的imgs图片放到浏览器上，测试成功。

![](img/7513b6f6f9b6fe855edd4744a65bdac0.png)

### 用影刀RPA魔法指令生成CozeAPI调用指令

先把右边连个方框区域内容复制到txt文章中，并写好提示词。如下图

![](img/30b29efdeeaa00b731cbfa495878c490.png)

准备如下代码：

[提示词与代码(可复制版本)](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-Mei5drvt5ow55LxnYyFcPKhLn02)

```
请求API，其中 Authorization，workflow_id, input由用户自定义输入，尤其注意input是在json数据下parameters下面，容易出错

curl -X POST &#x27;https://api.coze.cn/v1/workflow/run&#x27; \
-H &quot;Authorization: Bearer pat_JtuLQ0ldpK9zOoOuoUbpKwch8Mopp5nAK4lbHVKlJo3OQ5oB2P83RiIEqd4loWvD&quot; \
-H &quot;Content-Type: application/json&quot; \
-d &#x27;{
  &quot;workflow_id&quot;: &quot;7523888869017157666&quot;,
  &quot;parameters&quot;: {
    &quot;input&quot;: &quot;我心光明&quot;
  }
}&#x27;

API返回的数据格式如下，我需要data数据

{&quot;code&quot;:0,&quot;cost&quot;:&quot;0&quot;,&quot;data&quot;:&quot;{\&quot;imgs\&quot;:\&quot;https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/f28637eae4564294923b156766414692.png~tplv-mdko3gqilj-image.png?rk3s=c8fe7ad5&amp;x-expires=1782899966&amp;x-signature=Da0F5JXsHb%2B6c3qcEE0PqhTSzYk%3D\&quot;,\&quot;msg\&quot;:\&quot;success\&quot;}&quot;,&quot;debug_url&quot;:&quot;https://www.coze.cn/work_flow?execute_id=7523906364655370283&amp;space_id=7505769307960754228&amp;workflow_id=7523888869017157666&amp;execute_mode=2&quot;,&quot;msg&quot;:&quot;Success&quot;,&quot;token&quot;:217}
```

![](img/cf4c499d63dd8afac61c86182b015006.png)

把内容放到数据处理中后，然后回车

然后获得新指令，一次过，是不是很牛逼

![](img/b036239243e840fed829a1b874445263.png)

### RPA+Coze工作流百倍提效

首先去腾讯元宝发提示词，让他给我50个心理学话题

![](img/04d2f529b49c1c13b45552e07ef144c7.png)

![](img/252387c3afc6aae0470dd772cecc35b3.png)

把数据保存到Excel中，然后读取这个Excel的话题，把话题提交到Coze API接口返回生成图片的地址，然后把图片地址保存到Excel中，把图片保存到本地。

RPA指令代码截图

![](img/08256523e029402f4500da25075049f6.png)

![](img/a0152a3dd6da70594d935c7a986973b6.png)

### RPA详细搭建步骤

影刀RPA下载与应用创建就不说了，直接来说展示步骤

| 记住每次使用Excel表格的时候需要先关闭excel，再打开，保证数据同步 | ![](img/0010815d289ea52274cf1c61c2b912aa.png) |
| --- | --- |
| 打开excel文件夹 | ![](img/ee6ca8bb694f312c4e6f88c0e24a9d48.png) |
| 读取excel数据 | ![](img/55f7ca1ea662d3f02902caba80f5982a.png) |
| 魔法指令，这里为了演示用了魔法指令，魔法指令能不用就不用吧，主要是不好迁移，能自己手写最好了。 | ![](img/e80650f86c1a3951a7051fc80c51ac5c.png) |
| 提取API返回的Json数据 | ![](img/f4b393557ef228ab2c8cba0076c5a497.png) |
| 图片下载 | ![](img/b5b82c7b98c5488ef817137ccb3f42f9.png) |
| 把Coze API返回的图片路径保存到excel | ![](img/de1cbcf5147525e16bd370afb988edf3.png) |
| 延时10秒，Coze老容易抽风了，不要太频繁。 | ![](img/0cdd78efd43f19a4ae537842cfe904fa.png) |

### 成果展示

![](img/145dd314c46fca95c9d1372dd02f4ed1.png)

以上，实现百倍提效问题不大吧。

### 场景应用

你还能发挥你的想象空间做更多的事儿。

我们用智能体做书单视频，心理学视频，国学视频，一天做几百个，然后用RPA批量分发是不是很厉害了，流量大把大把的。

### 最后

麻烦点个赞，你的点赞就是我分享的动力，

另外72小时内一定实操，在岸上永远也不会游泳。