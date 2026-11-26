飞书+豆包：从零搭建AI批处理与教学智能体工作流

这篇教程会完整走一遍两个常见场景：如何用批处理把题库数据自动变成前端页面并汇总进飞书，以及如何搭建一个面向国际中文教学的智能体。过程中会涉及代码节点、大模型节点、飞书多维表格和网页发布节点，每一步都给出可复制的配置方式。

---

## 先看题库数据处理节点

这一节点用来把上传进来的 JSON 字符串解析成结构化数据，方便后续代码统一读取题目、解析、选项和答案。参考 Python 代码如下：

```python
    elif "data" in blob and isinstance(blob["data"], str):

        raw = blob["data"]

    else:

        raise ValueError("题库字符串必须在 input 或 data 字段里")

    questions: List[Dict[str, Any]] = json.loads(raw)

    # 3. 拼装（8 字段，严格保持原模板风格）

    caps: List[CapItem] = [

        {

            "timu":       q.get("题目", "").strip(),

            "jiexi":      q.get("解析", "").strip(),

            "tixing":     q.get("题型", "").strip(),

            "xuanxiangA": q.get("选项A", "").strip(),

            "xuanxiangB": q.get("选项B", "").strip(),

            "xuanxiangC": q.get("选项C", "").strip(),

            "xuanxiangD": q.get("选项D", "").strip(),

            "daan":       q.get("答案", "").strip(),

        }

        for q in questions

    ]

    # 4. 关键：再包一层 data，让 output 的值是对象

    return {"output": {"data": caps}}
```

这里有三个重点：

- 字符串如果位于 `blob["data"]` 字段中，就直接取 `raw`；否则按要求必须放在 `input` 或 `data` 字段中，否则抛出 `ValueError`。
- 通过 `json.loads` 把字符串转成对象列表后，逐个取出 `题目`、`解析`、`题型`、`选项A`、`选项B`、`选项C`、`选项D`、`答案` 这 8 个字段。
- 最后用 `data` 再包一层，保证最终输出的是一个对象结构。

### ①批处理节点

这个节点需要接收两类输入：

1. 上一个批处理查询得到的知识数据集合；
2. 处理 excel 数据时，所有代码节点输出的 `data`。

（配图：image.png）

### ③批处理下的节点

这里沿用原配置中的“③”编号，实际就是批处理内部需要依次完成的几个节点。

#### 第一个节点：大模型节点，输出前端代码

- 模型下拉框选：豆包·1.6·深度思考·250715
- 输入参数：
  - 当前批处理的 `daan`，命名为 `daan`
  - 当前批处理的 `jiexi`，命名为 `jiexi`
  - 当前批处理的 `outputList`，命名为 `output`
- 开启视觉理解：上传一张你想要的最终前端页面效果图，并让大模型生成与参考代码基本一致的页面。参考图如下：
  - image.png
  - 图片：这个就是参考图  
    `8001926fc4957af17c45c7bc768e2e1.png`

系统提示词中需要完整填入以下内容：

你是一名前端工程师，经验丰富能力出众。我需要你帮我制作前端页面。

页面中的内容小标题分别是：

灵忆答案

灵忆考点

灵忆出处

灵忆解析

本题扩展

五个小模块。

灵忆答案中的内容是{{daan}}

灵忆考点、灵忆出处和灵忆解析的内容请分析{{jiexi}}提取

本题扩展的内容来自{{output}}

前端页面参考样式：{{qianduanimg}}

对应的参考代码：

===参考代码===

<!DOCTYPE html>

<html lang="zh-CN">

<head>

<meta charset="UTF-8">

<title>马克思主义产生的自然科学前提</title>

<style>

html,body{margin:0;height:100%;font-family:"Microsoft YaHei",Arial,sans-serif;line-height:1.8;color:#333;background:#fafafa;}

.wrap{max-width:800px;margin:0 auto;background:#fff;padding:30px;box-shadow:0 0 12px rgba(0,0,0,.05);}

h3{margin:12px 0 6px;font-size:16px;color:#e74c3c;}

.tag{display:inline-block;background:#27ae60;color:#fff;font-weight:bold;padding:4px 10px;border-radius:15px;font-size:14px;}

.wrong{display:inline-block;background:#95a5a6;color:#fff;font-weight:bold;padding:3px 8px;border-radius:12px;font-size:14px;}

.highlight{background:#fff2cc;color:#d35400;font-weight:bold;padding:2px 6px;border-radius:3px;}

.extend{background:#f9fbe7;padding:20px 30px;margin:0 -30px -30px;font-size:14px;}

.extend h4{color:#689f38;margin:0 0 10px;font-size:15px;}

.indent{margin-left:15px;}

.source{font-size:11px;opacity:.9;margin-top:10px;color:#777;}

</style>

</head>

<body>

<div class="wrap">

  <h3>🎯 灵忆答案</h3>

  <p><span class="tag">选项A ✓</span></p>

  <h3>📚 灵忆考点</h3>

  <p>本题考查<span class="highlight">马克思主义产生的社会根源、阶级基础和思想渊源</span></p>

  <h3>📖 灵忆出处</h3>

  <p>余峰《2026考研政治提分笔记》第2页考点2</p>

  <h3>🔍 灵忆解析</h3>

  <p>

    <span class="highlight">细胞学说、能量守恒定律、生物进化论</span>属于19世纪三大科学发现，它们揭示了自然界的辩证联系与发展规律，为马克思主义哲学（尤其是唯物辩证法）提供了<span style="background:#e8f5e8;color:#27ae60;font-weight:bold;padding:2px 6px;border-radius:3px;">自然科学前提</span>。因此<span class="tag">选项A</span>正确。

  </p>

  <p>

    19世纪西欧<span class="highlight">三大先进思潮</span>为马克思主义的创立提供了<span style="background:#e8f5e8;color:#27ae60;font-weight:bold;padding:2px 6px;border-radius:3px;">直接的理论来源</span>：德国古典哲学、英国古典政治经济学、英法两国的空想社会主义。故<span class="wrong">选项B</span>错误。<span class="wrong">选项C</span>涉及阶级基础（无产阶级斗争），与题干科学发现无直接关联。<span class="wrong">选项D</span>指向马克思主义产生的社会经济根源，题干未涉及资本主义经济矛盾的具体表现。

  </p>

  <div class="extend">

    <h4>💡 本题扩展</h4>

    <div class="indent">

      <p>（一）从<span style="background:#ffe0b2;padding:2px 6px;border-radius:3px;font-weight:bold;">时间上</span>看：是<u>最终理想</u>与<u>阶段性理想</u>的关系</p>

      <p>（二）从<span style="background:#ffe0b2;padding:2px 6px;border-radius:3px;font-weight:bold;">层次上</span>看：是<u>最高纲领</u>与<u>最低纲领</u>的关系</p>

      <p>（三）从<span style="background:#ffe0b2;padding:2px 6px;border-radius:3px;font-weight:bold;">范围</span>来看：是<u>全人类理想</u>与<u>全体中国人民理想</u>的关系</p>

      <p class="source">——出自：26肖背诵手册</p>

    </div>

  </div>

</div>

</body>

</html>

===结束===

页面颜色不需要固定，根据你的意思决定。

输出完整的前端代码

用户提示词模板如下：

答案：{{daan}}

灵忆考点、灵忆出处、灵忆解析：{{jiexi}}

本题扩展：{{output}}

前端页面参考图片：{{qianduanimg}}

（配图：image.png）

#### 第二个节点：整理飞书入库数据

这里选择代码节点，输入连接方式为：

- 批处理中的 `item`（即 in data），命名为 `input`
- 上一个大模型的输出，命名为 `output`

（配图：image.png）

输出如下：

（配图：image.png）

JS 代码如下：

```js
async function main({ params }) {

    /* 1. 取数据，兼容缺失 */

    const p = params?.input ?? {};

    const timu        = String(p.timu        ?? '');

    const jiexi       = String(p.jiexi       ?? '');

    const tixing      = String(p.tixing      ?? '');

    const xuanxiangA  = String(p.xuanxiangA  ?? '');

    const xuanxiangB  = String(p.xuanxiangB  ?? '');

    const xuanxiangC  = String(p.xuanxiangC  ?? '');

    const xuanxiangD  = String(p.xuanxiangD  ?? '');

    const daan        = String(p.daan        ?? '');

    const qianduan = params?.output ?? {};

    /* 2. 组装飞书行 */

    return {

      output: [{

        fields: {

          '题目': timu,

          '题型': tixing,

          '选项A': xuanxiangA,

          '选项B': xuanxiangB,

          '选项C': xuanxiangC,

          '选项D': xuanxiangD,

          '答案': daan,

          '解析': jiexi,

          '分析前端代码': qianduan

        }

      }]

    };

  }
```

这段代码会把题目原始字段和大模型生成的前端代码拼装成一个飞书行，方便后续写入表格。

#### 第三个节点：落地飞书表格

在节点搜索里输入“飞书多维表格”，选择 `add_records`。前提是提前创建好一张飞书表，链接形式为“题目加前端页面代码”，配置时从飞书里复制对应的多维表格链接即可。

（配图：image.png）

#### 第四个节点：生成可访问前端地址

搜索“发布网页”节点，输入处选择大模型生成的代码；批处理输出处选择 `html2url` 返回的 `url` 字段。

（配图：image.png）

### 4）结束

上面这套流程跑通后，批处理任务基本完成。这里有一张引用示意，方便对照：

（配图：image.png）

最后补充一点：`html2url` 发布网页这个节点并不是必需项，完全可以删除。它只是方便查看页面效果，不需要存入飞书的数据。

---

## 二）教学智能体（3500 元）

这个智能体面向国际中文教学，主要包含两个工作流：`study` 用来生成预习内容，`knowledge` 用来解答学生问题。

### 1、界面展示

- 使用界面：（配图：image.png）
- 开发界面：（配图：image.png）
- 工作流：（配图：image.png）
- 快捷指令 & 背景图片：（配图：image.png）

### 2、开始搭建

#### 1）添加创建工作流

点击添加并创建工作流，入口位置如下：

（配图：image.png）
（配图：image.png）
（配图：image.png）

#### 2）搭建工作流 study

先看工作流总览：

（配图：image.png）

##### ①开始节点

- 变量名称：`name`
- 类型：`String`

##### ②代码-设置条件

这个节点用来整理用户输入，把输入内容转换成飞书查询条件。

- 输入：开始节点的 `name`
- 输出：变量名 `filter`，类型 `Object`

（配图：image.png）
（配图：image.png）

代码内容：

```js
async function main({ params }: Args): Promise<Output> {

    // 将用户输入替换到 value 数组中

    const ret = {

        // 新增包含 conditions 的对象，使用 params.input 替换 value 值

        "filter": {

            "conditions": [

                {

                    "field_name": "主题/课本内容",

                    "operator": "is",

                    "value": [params.input]  // 使用输入参数替换

                }

            ],

            "conjunction": "or"

        }

    };

    return ret;

}
```

##### ③查询飞书多维表

关键配置如下：

- `app_token`：输入你的多维表分享链接
- `field_names`：直接填入 `["主题/课本内容"，"教学设计"]`，注意字段名要和表格中的列完全一致
- `filter`：选择上一步代码输出的 `filter`

（配图：image.png）

##### ④代码--整理飞书获得的数据

- 输入：刚刚查询飞书得到的 `items`
- 输出：
  - `text`：类型 `String`
  - `record_id`：类型 `String`

（配图：image.png）
（配图：image.png）

##### ⑤大模型

- 模型选择：豆包 1.6 极致速度
- 输入：代码节点输出的 `text`
- 输出：`output`

（配图：image.png）
（配图：image.png）

系统提示词填入：

## 角色定位

你是一位经验丰富的中文教学专家，擅长为不同水平（HSK1-7级）的国际学生设计精准、高效的预习内容。

## 任务目标

根据我提供的教学设计，生成一套分层、完整、可立即使用的预习内容包，确保学生能在课前有效激活背景知识、扫清语言障碍、建立学习期待。

## 输出要求（必须包含以下模块）：

语言准备模块

核心词汇预学：8-12个高频词，包含拼音、英文释义、例句、搭配建议

语法预警：1-2个关键语法点，用"发现式"任务引导学生自主观察

语音热身：针对本课易错音、声调组合提供微练习

内容导入模块

认知激活：1-2个与主题相关的跨文化思考问题（双语提问）

话题预练：提供1个可独立完成的微型任务（如：信息搜集、问卷填写、简单描述）

自主学习工具包

检查清单：学生自我检测预习完成度的清单

问题留言板：要求学生提交1-2个预习中产生的疑问

## 输出格式

请用清晰的markdown格式呈现，各模块间用分隔线区分，重要信息使用加粗标注。所有中文内容需配备英文关键词注释。

用户提示词：`教学设计：{{input}}`

##### ⑥代码整理学生问题

- 输入：开始节点的 `name`
- 输出：
  - `obtput`：类型 `Array<Object>`
  - `fields`：类型 `Object`

（配图：image.png）
（配图：image.png）

代码：

```js
async function main({ params }: Args): Promise<Output> {

    const str = String(params?.input ?? '');

    return {

      output: [{ 

        fields:{

            "问题":str,

            "类型":"预习",

        }

    }]   // ← 包进 output 字段

    };

  }
```

##### ⑦将学生的问题返回到教师的飞书

在 `app_token` 中填写教师端飞书链接。

（配图：image.png）

##### ⑧结束-输出大模型内容

（配图：image.png）

#### 3）搭建工作流 knowledge

这个工作流专门处理学生提问，流程与预览如下：

（配图：image.png）
（配图：image.png）

##### ①学生输入问题-开始节点

（配图：image.png）

##### ②大模型处理学生问题

- 模型选择：豆包 1.6 极致速度
- 输入：`input`
- 输出：`output`

（配图：image.png）
（配图：image.png）

系统提示词：

## 目标用户：

正在学习 HSK1-3 级的汉语初学者（母语为英语 / 日语等非中文）你的任务：用 HSK1-3 级词汇回答学生问题。直接返回markdown格式。必须遵守：

## 词汇铁律：

- 只用HSK1-3 级核心 300 词（官方词表内：我、你、好、是、有、在、吗、的、了等）

- 严禁使用成语、抽象词、书面语（如：然而、因此、建议、概念）

- 实在没词可用时，就用学生母语（英语 / 日语等）直接解释那个词

## 词汇依据：

- HSK1-3 级官方词汇表，不超纲

## 句子铁律：

到这里，knowledge 工作流的核心配置就完成了。按照上述步骤，你也能快速搭出一套可用的 AI 批处理与教学智能体系统。