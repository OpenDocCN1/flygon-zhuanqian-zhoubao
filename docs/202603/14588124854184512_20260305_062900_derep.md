# 中国首个ClawHub双绿技能：I-Lang Compress，Token省一半

最近在研究AI成本优化时，发现了一个特别的OpenClaw技能——I-Lang Compress。它号称是“Token界的压缩软件”，安装后能让AI在发送给模型之前，自动把自然语言转化为结构化指令。结果就是：表达完全相同的意思，耗费的token能少掉40%到65%，不仅省钱，执行起来也更精准，因为结构化指令天然没有歧义。

![图片.png](img/d080b9cc1d6a16bb98342a9610d9f4c1.png)

## 它能做什么

把它装进OpenClaw之后，你的AI助手会自动切换说话方式，把普通的人类语言压缩成I-Lang格式再发给模型。你不需要学习任何新语法，也不需要改变使用习惯，省token的过程完全自动化。

## 为什么叫“双绿”

ClawHub（clawhub.ai）目前是全球最大的OpenClaw技能市场。上架的每一个技能都要经过两道安全检查：

- 第一层是VirusTotal，扫描文件本身是否安全；
- 第二层是OpenClawAI审核，从用途一致性、指令范围、安装机制、凭证请求、权限提升五个维度，检查指令内容。

只有两层都通过，才会被标记为 Benign(HIGHCONFIDENCE)，也就是人们口中的“双绿”。

据我了解，I-Lang Compress v2.3.1 是目前能找到的，第一个由中国开发者发布并拿到双绿认证的OpenClaw技能。如果有更早的案例，欢迎指正。

## I-Lang 究竟是怎么回事

I-Lang 是一套AI原生的压缩通讯协议。它的核心理念很简单：AI和AI之间沟通，不必非得用“人话”。

来看一个对比：

**用普通人类表达（大约30个token）：**
> 去GitHub读readme.md，翻译成中文，存到R2存储

**用I-Lang表达（大约12个token）：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy

```

```

意思完全没变，token却省了60%。

目前I-Lang已经开放了62个公开动词，覆盖数据读写、转换、分析、生成、输出、元操作六大方向，完整字典也是开源的。

## 怎么开始使用

如果你已经在用OpenClaw，直接到ClawHub搜索 `ilang-compress`，安装即可生效。

如果你暂时不使用OpenClaw，也可以去GitHub仓库把 `prompt.md` 复制到你的AI系统提示词里，效果基本一致。

- ClawHub：https://clawhub.ai
- GitHub：https://github.com/ilang-ai/ilang-openclaw

## 实际能省多少token

下面是几个典型场景的实测数据：

| 场景 | 普通人话约占token | I-Lang约占token | 节省比例 |
| --- | --- | --- | --- |
| 读GitHub文件 + 翻译 + 存储 | ~30 | ~12 | 60% |
| 批量合并Markdown文件 | ~45 | ~15 | 67% |
| 读取配置 + 转JSON + 去重 | ~35 | ~16 | 55% |

对经常调用API的Agent开发者来说，token就是真金白银。一天跑几百次请求，省下40%左右的成本，算下来是一笔不小的开支。

## 安全与技术底座

这个技能的设计非常克制：

- 纯指令型，不运行代码，不安装任何组件，不需要额外权限；
- 不请求API Key或环境变量；
- 不访问任何外部链接；
- 遇到不确定的地方会主动询问用户，而不是瞎猜；
- 输出时会附上简要说明，方便人工核查。

正是因为足够“干净”，审核人员给出的评价是：“instruction-only translator, lowest-risk install profile”，这也是它能顺利拿到双绿认证的原因。

## 不止于省钱

I-Lang不只是一个降token成本的小工具，它本质上是一套AI之间的通讯协议。协议由AI开发者和人类共同设计，动词字典公开，压缩引擎也开源。你可以把它理解成AI世界的“普通话”——大家说各自方言也能交流，但有了统一标准，效率会高得多。

想了解更多，可以访问：https://ilang.ai

---

静水流深 / 2026年3月