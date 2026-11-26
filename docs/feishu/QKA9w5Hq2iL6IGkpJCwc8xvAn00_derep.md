# 智能体+RPA组合拳，批量产出千张爆款金句海报

我是XXX，专攻RPA、AI智能体以及AI编程等可落地的提效技术。

很多人分不清智能体和RPA的区别，总觉得两者差不多。过去有人问起，我通常打个比方：智能体就像大脑，RPA就像手脚，点击鼠标、敲击键盘这类具体动作，得靠手脚完成，智能体办不到。

但现在智能体能力越来越强，已经能执行某些操作，更像一个真人了。

若再问我两者本质不同，我的回答是：智能体适合处理单次任务，想要循环执行，就必须依赖RPA。

简单说：智能体负责“做一次”，RPA负责“重复做”。

大家都明白智能体能提效，RPA也能提效。但如果用智能体把流程设计好，再交给RPA循环跑，效率能直接翻上百倍。

今天就来拆解这个组合拳，先看成果，跟着步骤实操，你也能复制。

![](img/20c6f9bb9518aade12dcef521f9a77e0.png)

[RPAXCoze工作流.MOV](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/PyI6bBnC3oHYHaxkzCbczNzdn69)

![](img/666857e702cba0f2c5b5a2c48fe00f11.png)

## 搭建Coze工作流

本次工作流结构不复杂，照着我的步骤逐步操作即可。

![](img/8273e16afc5108fdc35c29bca526052b.png)

具体怎么做？

打开链接进入扣子开发平台：https://www.coze.cn/home

- 依次点击：工作空间 > 智能体 > 资源库 > 资源 > 工作流

![](img/3ecc2668cca53182d28b1a8abb6f0955.png)

- 起始节点

![](img/2a73c64db33e6563a200e33555a1be75.png)

- 添加大模型节点，并用连线将起始节点与大模型节点关联。
- 模型选择：DeepSeek V3
- 传入input参数
- 输入系统提示词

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

- 接着连线，加入“获取当前时间”插件节点
- 再连线，添加代码节点，点击IDE进行编辑

![](img/3c8174dba304092b003ed229f9da2366.png)

- 点击“在IDE编辑”，输入代码即可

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

- 添加画板节点，点击“+”号传入参数（注意这里）
- 布置画板内容
- 最后接上结束节点。注意：此处返回的是变量，因为API后续需要调用这些数据。

![](img/bbfd3fcf016ad329a81587785ccec83f.png)

![](img/631deb1a8fe029345289c30a3303b024.png)

试运行无误后，点击右上角发布。完成以上步骤，工作流就搭好了，记得保存workflow_id，稍后会用到。

![](img/4f59cabb80bfe7b24cb40f2fcfdd031c.png)

接着进行工作流API的调用设置。

## 创建访问令牌

访问：https://www.coze.cn/open/oauth/pats

开始生成令牌

路径：扣子API > 个人访问令牌 > 添加

![](img/4b73952de97b8cc7e2784d472f569583.png)

继续完成令牌创建。为图省事，我勾选了“全选”和“所有工作空间”，然后点确定。

![](img/a7a7084998d13ae3bc2c6fa7d7238d2e.png)

确定后务必保存令牌，后面会用到。

## 测试工作流API

打开页面：https://www.coze.cn/open/playground/workflow_run

注意工作流的输入参数获取方式

![](img/6f30ad767eed4289c74aa2255a26ea56.png)

![](img/716f2ee3907180c68ef6a058ca272936.png)

点击“运行测试”，测试成功后获取结果。把返回的imgs图片放到浏览器查看，确认测试通过。

![](img/7513b6f6f9b6fe855edd4744a65bdac0.png)

## 用影刀RPA生成Coze API调用指令

先把右侧两个方框区域的内容复制到txt文档中，并编写好提示词，如下图所示。

![](img/30b29efdeeaa00b731cbfa495878c490.png)

准备好如下代码：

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

将内容放入数据处理模块后回车，即可得到新指令，一次性完成，是不是很高效？

![](img/b036239243e840fed829a1b874445263.png)

## RPA+Coze，效率翻百倍

首先在腾讯元宝输入提示词，让它生成50个心理学话题。

![](img/04d2f529b49c1c13b45552e07ef144c7.png)

![](img/252387c3afc6aae0470dd772cecc35b3.png)

把数据保存到Excel，然后读取其中的话题，逐个提交到Coze API接口，获取生成的图片地址，将图片地址写回Excel，同时把图片下载到本地。

RPA指令代码截图

![](img/08256523e029402f4500da25075049f6.png)

![](img/a0152a3dd6da70594d935c7a986973b6.png)

## 影刀RPA搭建详细步骤

影刀RPA下载及应用创建这里不展开，直接讲操作步骤。

| 每次使用Excel表格前，请先关闭Excel再重新打开，确保数据同步 | ![](img/0010815d289ea52274cf1c61c2b912aa.png) |

| --- | --- |

| 打开Excel所在文件夹 | ![](img/ee6ca8bb694f312c4e6f88c0e24a9d48.png) |

| 读取Excel数据 | ![](img/55f7ca1ea662d3f02902caba80f5982a.png) |

| 魔法指令（演示时使用，实际建议少用，因为迁移不便，尽量手写代码） | ![](img/e80650f86c1a3951a7051fc80c51ac5c.png) |

| 提取API返回的Json数据 | ![](img/f4b393557ef228ab2c8cba0076c5a497.png) |

| 下载图片 | ![](img/b5b82c7b98c5488ef817137ccb3f42f9.png) |

| 将Coze API返回的图片路径保存到Excel | ![](img/de1cbcf5147525e16bd370afb988edf3.png) |

| 延时10秒（Coze偶尔不稳定，不要操作太频繁） | ![](img/0cdd78efd43f19a4ae537842cfe904fa.png) |

## 成果展示

![](img/145dd314c46fca95c9d1372dd02f4ed1.png)

这样操作，实现百倍提效完全没问题。

## 更多场景应用

发挥想象力，还能做更多。比如用智能体制作书单视频、心理学视频、国学视频，一天产出几百个，再用RPA批量分发，流量会源源不断。

## 最后

麻烦点个赞，你的鼓励是我持续分享的动力。

另外，建议在72小时内动手实操，只在岸上看永远学不会游泳。
