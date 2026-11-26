# 手把手教程：用 AI 打造你的专属面试陪练

大家好，我是程序员鱼皮，龙哥盟合伙人，一直在编程领域深耕。今天这篇想跟大家聊聊 AI + 编程的一个落地玩法 —— AI 面试。

AI 现在已经渗透到我们生活的方方面面，求职、办公、日常处处都有它的身影。就拿招聘来说，今年美团校招已经引入了 AI 面试官，一边省成本一边提效率。

我自己也当过面试官，说真的，对 AI 面试官挺好奇的。毕竟每个候选人情况各不相同，要想全面摸清一个人的真实水平，必须结合他的简历和实际背景做个性化提问。**AI 真能做到这点吗？能当好一名合格的面试官吗？**

当然，站在求职者的角度，大家更关心的可能是：**怎么才能搞定 AI 面试官？**

嘿嘿，那当然是以魔法打败魔法！咱们也能用 AI 来给自己备战面试呀~

![1727625957429-d04692a5-14e6-44c6-89e1-3bd984b58ec8.png](img/885626b5008712c990b3724c33c7a2a4.png)

具体怎么玩？鱼皮今天就带大家亲手搞一个"AI 面试备战小助手"！

## 挑个好模型

第一步，得选一个给力的 AI 大模型，毕竟 AI 面试官的聪明程度全看它了。

我既是程序员也是创业者，带团队做过不少 AI 应用，挑大模型时最看重的就三点：理解能力、生成速度、花费成本。简单概括就是：准、快、省。

单论理解能力，OpenAI 的 o1-preview、o1-mini 确实领跑，但问题是门槛偏高、价格不菲。可能很多人还不知道，国产大模型这两年进步特别明显，比如智谱今年 9 月刚发布的 GLM-4-Plus，作为最新旗舰，在逻辑推理、编程算法、长文本生成上都实现了质的飞跃。

在最新的大模型评测榜单里，GLM-4-Plus 直接冲进第 3 名，把国外模型霸榜前三的局面给打破了！虽然跟 OpenAI 还有差距，但在国产模型里已经是妥妥的领头羊，稳居世界第一梯队。

![1727597222755-a470594a-d1ce-4c5d-8ce8-151f497c5f58.png](img/bbb3e0b0aaf61d4f9a6222fd5dde247b.png)

咱们直接上手试：打开智谱 AI 开放平台（bigmodel.cn），进到体验中心，选好模型就能开测。我习惯拿到新模型先搜一下自己。结果 GLM-4-Plus 的输出直接把我震住了——我 8 月底刚干的事，它居然全给我"抖"出来了？这消息也太灵通了吧！

![1727598162343-e93500fc-148d-4be6-85aa-381160de60fa.png](img/f448aa76a82dd48b62931190f44cd693.png)

背后应该是接了联网检索工具，先到网上扒一圈我的资料再做整合，准确度已经相当能打，我感觉这都能当我的私人日记本了。说不定 AI 再进化进化，就该变成我头顶上的摄像头了。

除了准确率，GLM-4-Plus 的生成速度也很稳。以前我用 OpenAI GPT 偶尔还会卡壳、生成失败，国内的明显更省心。

当然，对咱们大多数开发者来说，最最最最最关心的永远是价格。效果再好，用不起等于零。而 GLM-4-Plus 比之前版本直接便宜了 50%！

看到这我是真心动了，转头就跟团队同学说：薅它！

![1727627342488-2b26dabd-e3a9-40d6-800b-22d006ae24bc.png](img/aaca88331709aabf9815b37299fcdb2b.png)

## 先让 AI 当回面试官

模型选好了，先别急着写代码，直接用智谱体验中心模拟一下 AI 面试的场景。

右侧可以自由设置 AI Prompt 来定义它的行为，比如：你是一位面试官，要为一家公司招聘 Java 程序员，我会把候选人的情况介绍给你，请帮我出 10 道考察题。

搞完就能开聊了，简历文件也支持直接上传：

![1727601002422-0c00876b-1dfa-43cd-8894-6d5b6d9a2539.png](img/c157e54dd4c203d95635cd90e017c7bc.png)

AI 回答的时候，会先解析简历文件当作上下文。别说，它确实是围绕我的简历在提问，技术、项目、实习经历、综合能力全没落下，考察得那叫一个全面！

![1727601261685-e19b840e-eaad-49b6-8605-3dcd24cc97ce.png](img/fb22a6de49ec531f8d48e2577cfda544.png)

好家伙，AI 面试官你有点东西啊！但是话又说回来——公司能用 AI 考我们，我们凭什么不能用 AI 来答题？

来道经典面试题尝尝：MySQL 有哪些存储引擎？各自的优缺点是什么？

先把系统 Prompt 设成：你是一名求职者，正在面试某公司的 Java 程序员岗位，我会给你一些面试题，请帮我生成专业的回答。

AI 给出的答案很专业，如图：

![1727602209116-c60d9334-2bbb-48ef-8f66-f2e47d267ed3.png](img/03b7c19c8ab8146e89ef889fd4d79390.png)

不过真到了面试场上，按这种路子答多少有点"太标准"了。咱们换个 Prompt：你是一位求职者，正在面试某公司的 Java 岗位，我会给你面试题，请用第一人称回答，一段话讲清楚就行，不用太详细。

嘿，效果也不错，关键是这次回答明显更像真人了：

![1727602084020-b51104d8-9249-4ba8-81f4-b3a285c44530.png](img/4df75bbd2367b912022d82803de4b67b.png)

不过要提醒大家一句：面试时偷偷用 AI 风险非常大，鱼皮真不推荐这么干——就算作弊混过了面试，进了公司也迟早露馅。

但我有个大胆的想法：既然 AI 面试官和 AI 求职者都整出来了，能不能把它俩拼在一起——先让 AI 面试官分析简历出题，再让 AI 求职者给出参考答案？这样一来，面试官大概会问什么、我该怎么答，不就全摸透了吗？相当于白得一场有人指导的模拟面试，拿来备战再合适不过。

想实现这个"备战面试小助手"，光靠智谱体验中心可不行。好在开放平台还提供了 API 接口，咱们可以自己写程序搞定。

## 动手开发备战面试小助手

### 1、接入 AI

在项目里接入 AI 其实很简单，直接用官方 SDK 就行（支持 Java 和 Python），其他语言也可以用 HTTP 请求来调。

如果是 Maven 管理的 Java 项目，引入下面的依赖：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

先写个简单的 Demo，测一下 AI 调用能不能通。

进到智谱 AI 开放平台的 API 密钥管理页面，新建一个 API Key 并复制好，注意千万别泄露：

![1727610461785-4cf2d733-0d89-4598-986c-592d6f319471.png](img/871bc1772579b832aeefe698a3169910.png)

拿到密钥后，在代码里初始化客户端，准备调用 AI 能力：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

再写个方法，给 AI 发一句"你好"，看看它返回什么：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

把上面的代码拼起来跑一遍，能正常看到 AI 的回复：

![1727610731414-701f31fc-2c44-4ede-bcde-15c647f48412.png](img/6ef6075416dd5e9bf66f92f2ae072bf1.png)

为了让项目里用起来更方便，可以再封装一个通用方法，专门负责调 AI 并拿结果。代码如下：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

### 2、梳理实现流程

先把整体流程捋一捋：

- 1. 把求职者的简历内容交给 AI 面试官，让它分析并生成面试问题
- 2. 把生成好的题目逐个抛给 AI 求职者，让它给出标准答案
- 3. 把 AI 生成的内容做组合整理

下面按这个流程一步步写代码。

### 3、助手开发

#### 1）开发 AI 面试官

先写 AI 面试官的系统 Prompt，建议先在智谱体验中心调几轮。示例 Prompt 如下：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

写代码，把系统 Prompt 和用户简历（作为用户 Prompt）一起传给 AI，再输出结果：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

当然，你也可以把简历内容换成更复杂的输入，比如让程序先去解析 PDF 文档。

执行上面这段程序，能看到 AI 按我们的格式要求生成了数据：

![1727612117014-95291e7c-dcee-4e2f-85f5-95bb19133a49.png](img/15cfd5b4f720dd3affbdfff030a6ceef.png)

接着按换行符拆分字符串，就能拿到问题数组了：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

打断点调试一下，效果看图：

![1727612578896-383c0389-984d-4816-9e98-bb80b0ef1ec6.png](img/14c6893fb25c8ad91b6de939fe00cc8f.png)

实测下来，用智谱 GLM-4-Plus 模型生成面试问题非常稳定。不过 AI 输出的稳定性跟 Prompt 写得多好也有关系，所以建议还是做好异常处理，防一手特殊情况。

#### 2）开发 AI 求职者

先写 AI 求职者的系统 Prompt，让它用第一人称简洁作答，整体会更像真人。示例如下：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

接下来遍历面试问题列表，每道题都要单独调一次 AI 求职者，把简历和问题一起作为用户 Prompt 传进去。代码如下：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

打断点看一看，给出的答案质量还真不赖：

![1727613757051-6c2c2193-c56c-4fd6-85d8-73afddbdc954.png](img/ea64495975858a71ac816fb8b9afc7a1.png)

#### 3）组合整理 AI 生成的结果

用 LinkedHashMap 结构，按顺序把每一道问题和对应答案存起来。代码如下：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

打断点调试，这时候我们就已经拿到了属于自己的面试题和参考答案了！

![1727614054243-84b9d050-733f-4bfc-92bd-fe14c5d8344b.png](img/c17ac13ffd0277af98de9062633567c5.png)

上面这套更多是把核心流程跑通，大家完全可以按自己的实际需求写更细的 Prompt，产出的质量还能再上一个台阶。

智谱 AI 开放平台的官方文档里还总结了 Prompt 编写技巧，搞 AI 应用开发之前强烈建议先完整读一遍，这可是 AI 程序员的入门必修课~

![1727614226957-023863c8-384c-467e-9620-2f22a80b069e.png](img/fb1c442703636375d1926d763aa7fb25.png)