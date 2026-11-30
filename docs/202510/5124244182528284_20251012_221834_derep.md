# 九成人没玩过的AI画图套路：N8N 一个入口联动即梦 / Liblib

多数人搭 N8N 工作流，想的都是数据处理、消息推送这类常规操作。但拿它来调度不同的 AI 绘图平台，知道的人就不多了。

之前我用 N8N 配合即梦网页版做过一套流程，实际用下来总感觉不够流畅。于是这次直接换思路：把 N8N 与即梦插件、Liblib 生图能力接起来，做成了更完整的生图链路。这套方案的核心，是用一个表单统一触发，把即梦和 Liblib 都纳入同一个入口——你只要在表单里切换选项，就能拿到不同平台、不同画风的作品，不用再分别去各个网站手工操作。

文档原文请移步飞书链接查看。

### 飞书文档内容

这次分享的不只是简单的功能升级，而是把整条 AI 出图流程重新理顺：一个入口、两个平台，从填写信息到出图体验都更顺畅。下面按实操顺序拆解。

一、成品图

这一部分放的是这套工作流实际跑出来的效果图，覆盖多种风格与平台，具体样张可见原文档内嵌图片。

二、整体实现思路

这里用一张流程图梳理了整个工作流的运转逻辑：表单提交后如何分发到不同平台、再如何取回结果，原文档中已附完整示意图。

三、工作流概览图

如果想看节点之间的连接关系，可以参考原文档中的工作流总览图，方便对照后续步骤逐步搭建。

四、实操步骤

整个搭建过程从表单配置开始。

先在 n8n 的画布中搜索关键词“form”，找到节点“On new n8n Form event”。添加后，在「Form Elements」里填写这几项基础信息：提示词、平台/模型、图片风格、图片尺寸、透明度。

表单标题可以设为“n8n 图片生成工作流”，描述写“多风格创作，助力每一次灵感！”，这两处可按自己的习惯调整。

具体字段设置如下：
- 提示词：使用多行文本（textarea），并设为必填；
- 平台/模型：下拉选择，可选 FLUX.1-schnell-Free、GPT Image 1、RunningHub、本地 ComfyUI、Google Imagen、Liblib AI、即梦；
- 图片风格：下拉选择，内置了大量风格预设，比如吉卜力风格、乐高城市景观、怀旧动漫电影海报、3D Q版风格、📕封面、迪士尼动画风格、极简主义 3D 插画等；
- 图片尺寸：下拉选择，覆盖 1:1、3:2、2:3、16:9、9:16、4:3、16:10、2:1 等多种比例；
- 透明度：按实际需求填写即可。

配置好表单字段后，后续节点再按“平台分发—调用生图—结果回传”的顺序接起来，即可形成完整可用的工作流。完整的 JSON 配置和其余节点细节，可以直接从原文档对应代码块中复制使用。照着这个思路搭一遍，你也能拥有自己的多平台 AI 出图工作流。

# n8n工作流实战：从表单到出图，Liblib与即梦双线自动生图

大家好，今天分享一个基于n8n的AI生图自动化工作流。它让你只需填一份表单，就能自动跑通“需求描述→风格提示词生成→模型调用→出图”的全流程，并且同时兼容Liblib AI和即梦两条生图通道，省去来回切换的麻烦。无论是批量出图还是二次开发，都非常实用。

整个流程可以拆成四个环节：收集需求、参数转换、风格提示词生成、路由分发。下面我们一步步拆解。

## 1. 搭建输入表单

先在n8n中添加“Form Trigger”节点，把以下字段设为必填项：

- prompt：图片内容描述
- size：画幅尺寸
- style：视觉风格
- background：背景设定
- 平台/模型：选择用即梦还是Liblib AI
- 透明度：可选，支持auto、transparent、opaque

这些字段会在后续节点中被反复引用。

## 2. 设置参数映射

搜索“Edit Fields (Set)”节点，将表单数据与API调用参数一一对应。除了prompt、size、style、background这四个通用字段外，还需要补齐Liblib API调用的固定参数：

- 主模型编号：`18f9028ffe9542a5bdf3679d287c099e`
- LoRA模型编号：`dd8531e7ccc04ca79d7b519e6701a58f`
- LoRA触发词：`3D`
- 时间戳：`{{ Date.now().toString() }}`
- 签名随机数：`{{ Math.random().toString(36).slice(2) }}`
- 生图接口：`/api/generate/webui/text2img`
- 结果查询接口：`/api/generate/webui/status`
- API域名：`https://openapi.liblibai.cloud`

AccessKey和SecretKey需要替换成你自己的，可以登录Liblib官方API页面查看，新用户注册会赠送500积分。

## 3. 获取模型编号的小技巧

新手常被`versionUuid`这个概念卡住，其实它就是网址中`=`号后面的那串字符。比如LoRA模型页面的链接是：

`https://www.liblib.art/modelinfo/8cae03ab5e9d4ccd95f31bb7c342deed?from=search&versionUuid=dd8531e7ccc04ca79d7b519e6701a58f`

那么末尾的`dd8531e7ccc04ca79d7b519e6701a58f`就是我们要填的LoRA模型编号。

而主模型编号，则是模型页面“推荐参数”里排在第一位的大模型对应的`versionUuid`，例如`18f9028ffe9542a5bdf3679d287c099e`。

## 4. 生成风格提示词

这个环节是关键。搜索“AI Agent”节点，配置两组消息。

**用户消息**中写入三项内容：

- 图片基础元素描述：`{{$json.prompt}}`
- 指定的艺术风格：`{{$json.style}}`
- 图片宽高尺寸及宽高比：`{{$json.size}}`

**系统消息**则把AI设定为“AI绘画图像风格提示词生成专家”，核心要求是：

- 解析用户的图片描述与艺术风格；
- 从320个精选艺术风格库中提取视觉要素；
- 如果风格不在库中，根据描述或参考图自行分析风格特征；
- 将风格特征与用户描述融合，生成兼容Flux、GPT-image-1和即梦AI的提示词；
- 输出格式必须为JSON，包含`image_name_zh`、`image_name_en`、`prompt_zh`、`prompt_en`、`image_width`、`image_height`，且不包含尺寸比例信息。

为了让AI有更丰富的参考，我们内置了5组风格范例（占位符```
    特写镜头：一只手正拿着一张设计成 VS Code 中 JSON 文件外观的名片。名片上的代码以真实的 JSON 语法高亮格式呈现。窗口界面包含典型的工具栏图标和标题栏，标题显示为 Business Card.json，整体风格与 VS Code 界面完全一致。背景略微虚化，突出展示名片内容。
    名片上的 JSON 代码如下所示：
    {
      "name": "Jamez Bondos",
      "title": "Your Title",
      "email": "your@email.com",
      "link": "yourwebsite"
    }
    ```-```
    {The Lord of the Rings} 的动漫电影海报，这张动漫海报的风格参考了《恶魔高中DXD（High School DXD）》。
    海报上可以清晰看到折叠的痕迹，因为长时间以来被反复折叠，导致在褶皱处出现了物理性的损伤和擦痕，颜色也在部分区域出现了褪色。
    由于来回搬动，海报表面散布着无规律的折痕、翻折痕迹和细微划痕，这些微小但不断累积的损耗，正如无法逃避的熵增过程一样，渐渐扩展。
    然而，留存在我们心中的美好回忆却始终完整无缺。
    当你凝视这张充满怀旧气息的海报时，所能感受到的，正是那些随着岁月积累、变得无比珍贵的点点收藏物所承载的情感本质。
    ```对应完整可复制文本）：

1. **代码风格名片**：把名片设计成VS Code中JSON文件的外观，代码高亮，窗口标题为Business Card.json，背景虚化，卡片上包含姓名、头衔、邮箱、网址等字段。```
    特写镜头：一只手正拿着一张设计成 VS Code 中 JSON 文件外观的名片。名片上的代码以真实的 JSON 语法高亮格式呈现。窗口界面包含典型的工具栏图标和标题栏，标题显示为 Business Card.json，整体风格与 VS Code 界面完全一致。背景略微虚化，突出展示名片内容。
    名片上的 JSON 代码如下所示：
    {
      "name": "Jamez Bondos",
      "title": "Your Title",
      "email": "your@email.com",
      "link": "yourwebsite"
    }
    ```
2. **乐高城市景观**：以上海外滩为原型，用乐高积木还原外滩历史建筑与陆家嘴摩天楼群，乐高小人漫步江边，天空点缀积木云朵，整体明快鲜艳。```
    创建一幅高度精细且色彩鲜艳的乐高版上海外滩景象。前景呈现经典的外滩历史建筑群，用乐高砖块精致还原西式与新古典主义风格的建筑立面，包括钟楼、穹顶、柱廊等细节。乐高小人们正在沿江漫步、拍照、观光，街道两旁停靠着经典样式的乐高汽车。背景是壮观的黄浦江，以蓝色半透明乐高砖拼接，江面上有乐高渡轮和游览船。对岸的浦东陆家嘴高楼林立，包括东方明珠塔、上海中心、金茂大厦和环球金融中心，这些超现代乐高摩天大楼色彩丰富、造型逼真。天空为乐高明亮蓝色，点缀少量白色乐高积木云朵，整体呈现充满活力与现代感的视觉效果。
    ```
3. **玻璃材质重塑**：基于上传的参考图，按指定JSON参数生成玻璃材质效果，纯白背景、居中构图、柔和影室灯光，保留反射并关闭阴影。```
    retexture the image attached based on the json below:
    
    {
      "style": "photorealistic",
      "material": "glass",
      "background": "plain white",
      "object_position": "centered",
      "lighting": "soft, diffused studio lighting",
      "camera_angle": "eye-level, straight-on",
      "resolution": "high",
      "aspect_ratio": "2:3",
      "details": {
        "reflections": true,
        "shadows": false,
        "transparency": true
      }
    }
    ```
4. **水晶球故事场景**：水晶球置于窗边暖光桌面，内部呈现Q版嫦娥奔月的立体世界，氛围梦幻，充满东亚奇幻色彩。```
    一枚精致的水晶球静静摆放在窗户旁温暖柔和的桌面上，背景虚化而朦胧，暖色调的阳光轻柔地穿透水晶球，折射出点点金光，温暖地照亮了四周的微暗空间。水晶球内部自然地呈现出一个以 {嫦娥奔月} 为主题的迷你立体世界，细腻精美而梦幻的3D景观，人物与物体皆是可爱的Q版造型，精致而美观，彼此之间充满灵动的情感互动。整体氛围充满了东亚奇幻色彩，细节极为丰富，呈现出魔幻现实主义般的奇妙质感。整个场景如诗如梦，华美而典雅，散发着温馨柔和的光芒，仿佛在温暖的光影中被赋予了生命。
    ```
5. **怀旧动漫电影海报**：以某经典动漫画风绘制《指环王》主题海报，带有折痕、褪色和细微划痕，突出岁月沉淀的收藏感。```
    {The Lord of the Rings} 的动漫电影海报，这张动漫海报的风格参考了《恶魔高中DXD（High School DXD）》。
    海报上可以清晰看到折叠的痕迹，因为长时间以来被反复折叠，导致在褶皱处出现了物理性的损伤和擦痕，颜色也在部分区域出现了褪色。
    由于来回搬动，海报表面散布着无规律的折痕、翻折痕迹和细微划痕，这些微小但不断累积的损耗，正如无法逃避的熵增过程一样，渐渐扩展。
    然而，留存在我们心中的美好回忆却始终完整无缺。
    当你凝视这张充满怀旧气息的海报时，所能感受到的，正是那些随着岁月积累、变得无比珍贵的点点收藏物所承载的情感本质。
    ```

注意，玻璃材质重塑这一条需要额外上传参考图片。

Agent输出后，记得把它和“结构化输出解析器”节点连接，这样后面的节点才能直接读取JSON字段值。

## 5. 路由分流

最后是路由配置。添加“Switch”节点，根据模型参数做分流判断：

- 当`{{$('设置参数').item.json.model}}`等于“即梦”，走即梦插件生图支线；
- 当它等于“Liblib AI”，走Liblib API生图支线。

这样用户在表单里选择不同的平台，工作流就会自动进入对应的生图引擎。

## 6. 后续扩展

即梦插件支线后面还可以继续添加“合法化宽高”等处理步骤，让输出尺寸更规范。你可以根据自己的业务需求灵活串联更多节点。

搭建完成后，只需要填表、提交，剩下的交给n8n就能自动完成出图。这套方案也方便接入企业🛰️、飞书等通知工具，实现更丰富的自动化场景。希望今天的拆解对你有帮助，欢迎在评论区交流你的搭建心得！

# n8n 全自动 AI 生图：即梦 + Liblib 实操手册

在 n8n 里做 AI 生图，难度不在于模型本身，而在于节点之间的数据转换和接口鉴权。这篇教程从零走一遍完整闭环：先用即梦生成图片，再接入 Liblib AI 做二次出图，最后把成品保存到本地。每个环节都给出可直接复制的配置。

## 尺寸参数预处理

上游传来的宽高可能是字符串或空值，直接喂给图像接口会出问题。先拖入一个 Code 节点，把宽高解析成数字，限制在 512~2048 区间，并按 64 对齐；同时保留中文 Prompt。

```javascript
const src = $input.first().json;
const img = src?.output ?? {};

const toInt = (val, fallback) => {
  const num = Number(String(val ?? '').replace(/[^\d.-]/g, ''));
  return Number.isFinite(num) ? Math.trunc(num) : fallback;
};

const fit = (v, lo = 512, hi = 2048, base = 64) =>
  Math.round(Math.min(Math.max(v, lo), hi) / base) * base;

const width = fit(toInt(img.image_width, 1024));
const height = fit(toInt(img.image_height, 1024));

return [{
  json: {
    ...src,
    prompt_zh: String(img.prompt_zh ?? ''),
    width,
    height
  }
}];
```

如果上游默认值不是 1024，把 `toInt` 的第二个参数改掉即可。

## 安装即梦节点

浏览器打开 npm 市场，搜索 jimeng，认准官方认证的 `n8n-nodes-jimeng` 并安装：
https://www.npmjs.com/search?q=jimeng

随后回到 n8n 的社区节点页安装本地版本：
http://localhost:5678/settings/community-nodes

装好后回到画布，加入 `jimeng Node`，按下面的值配置：

- Resource：图片生成
- Operation：文生图
- Prompt：{{ $json.prompt_zh }}
- 模型：jimeng-3.1
- width：{{ $json.width }}
- height：{{ $json.height }}

即梦凭证需要手动填 sessionid：登录即梦官网，按 Fn+F12 打开开发工具，在 Application 面板的 Cookies 里找到 jimeng 对应的 sessionid 复制即可。

## 展开图片列表并落盘

即梦接口返回的是 URL 数组，用 Code 节点拆成单条记录：

```javascript
const links = $json.list ?? [];
return links.map((link, idx) => ({
  json: { url: link, index: idx + 1 }
}));
```

之后用 HTTP Request 拉取图片，再用 Write Files From Disk 保存。保存路径建议用毫秒时间戳：

```
/data/files/{{ $now.toFormat('yyyyMMddHHmmssSSS') }}.png
```

到此即梦主链路完成。接下来是 Liblib AI 部分。

## Liblib 鉴权与生图

Liblib 的每个请求都需要签名，规则是“原始串 → HMAC-SHA1 → Base64 → URL-safe”。所以在生图和结果轮询两处都要走一遍。

### 拼原始串

用 Edit Fields (Set) 节点新增 `raw` 字段，值由接口路径、时间戳和随机数组成：

```
{{ $('设置参数').item.json['Liblib 生图'] }}&{{ $('设置参数').item.json['Timestamp'] }}&{{ $('设置参数').item.json['SignatureNonce'] }}
```

### HMAC 签名

用 Crypto Tool 节点完成签名。参数：

- Action：Hmac
- Type：SHA1
- Value：{{ $json.raw }}
- Property Name：data
- Secret：{{ $('设置参数').item.json['Liblib SecretKey'] }}
- Encoding：BASE64

### 转 URL-safe

Base64 签名中包含 `+`、`/` 和尾部等号，需要替换成 URL 可用的格式。加 Code 节点：

```javascript
const b64 = $input.first().json.data;
const safe = b64.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
return { json: { ...$input.first().json, signature: safe } };
```

### 生图请求

用 HTTP Request 发起 POST，URL 拼接 `https://openapi.liblibai.cloud` 加接口路径，查询参数带上 AccessKey、Signature、Timestamp 和 SignatureNonce，Header 设置 `Content-Type: application/json`。Body 可直接参考下面模板：

```json
{
  "generateParams": {
    "prompt": {{ JSON.stringify($('风格图片提示词生成').item.json.output.prompt_en) }},
    "negativePrompt": "ng_deepnegative_v1_75t,(badhandv4:1.2),EasyNegative,(worst quality:2),",
    "checkPointId": "{{ $('设置参数').item.json['Liblib 主模型编号'] }}",
    "additionalNetwork": [
      { "modelId": "{{ $('设置参数').item.json['LoRa 模型编号'] }}", "weight": 0.8 }
    ],
    "hiResFixInfo": {
      "hiresSteps": 30,
      "hiresDenoisingStrength": 0.7,
      "upscaler": 11,
      "resizedWidth": 2048,
      "resizedHeight": 1152
    },
    "width": {{ $('风格图片提示词生成').item.json.output.image_width }},
    "height": {{ $('风格图片提示词生成').item.json.output.image_height }},
    "cfgScale": 3.5,
    "sampler": 1,
    "steps": 28,
    "imgCount": 1,
    "randnSource": 0,
    "restoreFaces": 0,
    "seed": -1
  },
  "templateUuid": "6f7c4652458d4802969f8d089cf5b91f"
}
```

注意 `templateUuid` 要与主模型的基础模型对应。LoRa 如果不使用，删掉 `additionalNetwork` 即可。完整字段说明见官方文档“LiblibAI x 星流 图像大模型 API 使用说明”。

### 等待结果

生图请求后放一个 Wait 节点，等 30 秒再轮询结果。

### 结果轮询

结果查询的签名步骤和生图完全一样：先用 Edit Fields 拼 `raw`，再到 Crypto Tool 生成摘要，最后用前面那段 JavaScript 做 URL-safe 转换。唯一的区别是接口路径换成 `Liblib 结果`。

之后加 HTTP Request，Method 为 POST，URL 拼接规则不变。Body 用字段模式添加 `generateUuid`，值写入：

```
{{ $('Liblib 生图').item.json.data.generateUuid }}
```

### 结果校验

接两个 If 节点：

1. 判断 `{{ $json.msg }}` 是否包含“敏感”或“无效”，命中任意一个都说明结果不可用。
2. 判断 `{{ $('Liblib 结果').item.json.data.images[0].imageUrl }}` 是否以 https 开头，确保拿到有效图片链接。

### 保存图片

最后用 HTTP Request 下载图片。可直接导入下面的节点 JSON，也可以手动按同配置填写：

```json
{
  "meta": {
    "templateCredsSetupCompleted": true,
    "instanceId": "843998c9be27cde09a75c312d4a2cddee514b6f14f8184f85954627da5d072cf"
  },
  "pinData": {},
  "connections": {},
  "nodes": [
    {
      "id": "c5076788-f7fa-4f1c-ab52-292f8008a144",
      "name": "下载图片",
      "parameters": {
        "url": "={{ $json.data.images[0].imageUrl }}",
        "options": {
          "response": {
            "response": {
              "responseFormat": "file"
            }
          }
        }
      },
      "position": [1616, 64],
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2
    }
  ]
}
```

## 启动流程

节点全部连好后，点击右上角执行按钮，把基础配置填写完整，再触发生成。即梦和 Liblib 会依次返回图片，并自动保存到本地目录。

整套流程跑通后，你就有了一条可复用的 AI 出图产线。它不只能帮你省下重复操作，还能让你按自己的想法改造生成逻辑。如果这篇内容对你有帮助，点赞就是最好的支持：）