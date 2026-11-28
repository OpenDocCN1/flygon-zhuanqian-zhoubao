# 一支 AI 视频团队的自动化落地复盘

我来自一支长期做视频自动化的团队，平时主要把智能体、生成式模型和节点编排结合起来，减少重复劳动。

前阵子看到龙哥分享的内容，发现和我们正在做的事高度重合。围绕生成式 AI 的商业使用，我总结了三块已经跑通的方向：

- 建立“模型比稿台”：让不同大模型分别写剧本、拆分镜，再横向比较，挑出更稳的版本；同时和协作文档打通，方便团队一起改。
- 把画图与视频生成做成统一入口：通过 MCP 方式连接多个平台，用自然语言指定执行方；再往前一步，可以做成智能出图代理，根据需求自动挑选合适引擎。
- 用信息差降低开销：人均能省下 300 美元以上，谷歌、即梦、Flux 等调用也更顺。

# 一、模型比稿台：自动选出更合适的方案

刚开始，我们也说不清哪家引擎更擅长哪类任务。文本、图像、视频都试过，但业务跑久之后，每个固定环节都会沉淀出相对固定的选择。

在 N8N 这类节点平台里，可以用模型选择节点按场景切换引擎，线上服务和本地垂直模型都能接进来。比如本地有擅长图像转文字的轻量模型，也可以挂进去使用。

![](img/dbf2c730c877d644366b71367f96bde0.png)

每个业务都能绑定一套规则，由流程自动挑当前最合适的引擎。新人接手某个模块时，不需要重新摸索，默认就会走成熟路径。

![](img/54ab9a7344c5c3c7dc7b080e7e38e9b4.png)

这套思路不只适用于我们。只要你的业务也面临“多引擎怎么选”的问题，就可以结合自身行业经验，把常用组合固化下来，让产出更稳、更快。

# 二、统一接入图像与视频生成能力

把接口封装好之后，最大的好处就是一次搭建、反复使用。

![](img/967f4ef4a649bfd31b738625ac888f19.png)

整条链路比较长，配套文档里放了各引擎的差异、优缺点、适用场景和可复制源码，粘贴到节点平台即可运行。

**这份长篇材料属于本次赚钱行动与行动家智能体加强营的中高阶实操内容，想完整复现，需要一点自学能力和耐心。**

# 三、用信息差压缩调用开销

这块我之前单独写过，主要讲如何拿到谷歌云 300 美元额度。除此之外，我们还用 AI 编程做了一个节点平台的🛰️插件，用来自动传素材；插件市场能搜到，累计下载量已有数千次，目前使用也没有遇到封号。

![](img/a9a384b4b766753ec9e121f2f89479a3.png)

以上就是这次分享。希望这些做法能帮大家把节点自动化真正嵌进业务，让重复性工作交给机器，把人力释放到更有价值的地方。欢迎一起交流。

---

### 附：成批产图实操笔记

七、多平台成批文生图实操

这一节会把多家平台串起来：liblib、runninghub、ComfyUI、即梦、Fluxshell、GPT-Image-1、Google Imagen、Nano Banana 等，都纳入同一套成批生成链路。

（难度偏高，建议先理解整体思路，优先把即梦和 liblib 的基础链路跑通。）

一）全景路线：先搭骨架，再抠细节

我结合 SOP、深度推理和联网检索，整理了一张平台对照表，方便选型。

整体按 PPRR 四步循环拆分：

- 收集：填写页、网络钩子、表格、多维表、定时任务。
- 编排：统一字段、条件分流、供应方适配。
- 运行：分批控速、接口或官方节点出图、失败重试。
- 复盘：图片上传图床或网盘、回写记录、异常提醒、费用与通过率看板。

最终要做出两种东西：

- 规模化出图管线：从表格读任务，多引擎限速生成，上传后回写链接和花费。
- 即时出图入口：填写页或网络钩子一键触发，复用同一套数据格式和适配层。

二）开工前的准备

基础环境：

- 节点平台，建议用 Docker 部署。
- 任务来源：内置填写页或协作多维表（如飞书），二选一即可。
- 至少一个引擎凭证：Together 可走 FLUX 或 GPT-Image-1；也可以已有 liblib、runninghub、即梦、Fluxshell；本地 ComfyUI 需要开启 API。

凭证要提前配好：

- 谷歌 OAuth 或协作平台权限，涉及多维表、网盘。
- 各平台 API Key 放进凭证管理，不要明文写在 Set 节点。
- Cloudinary 可选。

三）关键组件

- 触发：定时扫表、填写页、网络钩子。
- 控制：分批、等待、条件分流、汇合。
- 数据：统一字段、代码节点处理尺寸、费用估算、ComfyUI JSON 组装。
- 执行：HTTP 请求最通用，官方节点能省则省。
- 观测：异常触发提醒。

四）引擎调用优先级

可以按金字塔来选：

- 官方商业接口：质量与可靠度更好，但费用更高，例如 GPT-Image-1、Google Imagen。
- 托管聚合平台：性价比更均衡，包括 liblib、runninghub、Fluxshell、即梦，排队和稳定度因平台而异。
- 本地部署：控制力最强，单次花费低，但需要 GPU 和维护，接口是节点图 JSON。

推荐顺序：先选可控且稳定的方案，再考虑聚合平台兜底，最后才上本地部署。所有分支都保持相同输入输出，方便随时替换。

五）统一数据格式

不管任务从哪里来，都先整理成下面这套字段，下游分支只认这一份结构：

```json
{
  "任务编号": "自动生成，用于幂等",
  "画面描述": "主提示词",
  "排除项": "可选",
  "服务通道": "gpt-image-1 / flux / imagen / comfy / liblib / jimeng",
  "宽": 1024,
  "高": 1024,
  "迭代": 25,
  "引导强度": 7.5,
  "随机种子": null,
  "风格": "可选",
  "参考图": "可选",
  "返回形式": "链接或base64",
  "来源": {
    "行号": 123,
    "表名": "Tasks"
  }
}
```

核心思路只有一句：入口和出口都统一，供应方只负责翻译。这样更换引擎，只是替换适配节点，不用动全局。

六）实战：12 步搭出成批产图管线

这里先讲前半段：接参数、优化描述、做分流，再到各平台分支。

触发方式我配了两种：一种是填写页提交；另一种是父流程调用，父流程可以由 MCP、网络钩子、协作平台或 Notion 事件发起。

1、任务入口

这里先用填写页，后面也可以嵌入文档或多维表。若用表格触发，可以监听新增行，或定时扫描状态为待处理的记录，读取描述、引擎、尺寸、风格、参考图等字段。

把下面结构粘贴到节点平台编辑页，按需修改。填写页内置多种视觉风格；如果完全跟随描述生成，就选“跟随描述”。

```json
{
  "入口": {
    "标题": "AI 出图工作台",
    "说明": "填写需求并选择风格",
    "字段": [
      {
        "名称": "画面描述",
        "类型": "多行文本",
        "必填": true
      },
      {
        "名称": "服务通道",
        "类型": "下拉",
        "必填": true
      },
      {
        "名称": "视觉基调",
        "类型": "下拉"
      }
    ]
  }
}
```

# 表单转指令：生图流程这样搭

这条 n8n 工作流的落点很清晰：把表单里的人类描述，自动加工成绘图模型能直接消费的指令。整体由表单入口、字段归一、公共参数、智能体加工、结果解析组成。

## 输入-表单

表单先收集三类关键选择。

视觉样式下拉覆盖设计、艺术、三维与像素等方向，可理解为：

- 极简三维插画（带文字）
- 📕封面
- 情侣珠宝盒 3D 摆件
- 古典写实
- 拼贴
- 游戏概念设定
- 社交媒体相框
- 演出海报
- 肖像
- 批判写实
- 立体主义
- 桥社涂鸦
- 迪士尼动画
- 童话
- 野兽派
- 极简 3D
- 布丁老虎机
- 彩色矢量海报
- 8 位像素图标
- 跟随原始指令

该项为必填。

画幅部分覆盖方形、横向、竖向与宽屏，比例包括 1:1、3:2、2:3、16:9、9:16、3:4、4:3、16:10、2:1；像素档位分布在 1024、1280、1536、640、720、768、1200 等常见组合中，部分带 GPT 适配标记。

背景控制提供自动、透明、不透明三种模式，同样必填。

按钮与路径可概括为：

```json
{
  "按钮文字": "开始生图",
  "访问路径": "xys-text-image-generator",
  "显示署名": false
}
```

节点身份可简写为：

```json
{
  "节点类型": "n8n-nodes-base.formTrigger",
  "节点版本": "2.2",
  "节点名称": "表单入口"
}
```

当前连线为空，元信息标记模板凭据已配置：

```json
{
  "连接": { "表单入口": { "主": [[]] } },
  "固定数据": {},
  "元信息": { "模板凭据已配置": true }
}
```

## 2、设置参数

公共参数节点用于存放全流程共享值。初版不必一次配齐，等后续分支真正需要时再补充。

## 3、智能体：样式融合与英文化

该节点接收指令、样式、尺寸，产出英文指令、宽度、高度等结构化结果。

用户侧输入可写为：

```text
画面基础元素：
{{ $json.Prompt }}

目标视觉样式：
{{ $json.Stytle }}

尺寸与比例：
{{ $json.Size }}
```

智能体角色是图像风格指令设计专家。它需要熟悉 Flux、GPT-image-1、即梦等绘图模型，具备艺术理论、视觉拆解与风格迁移能力。执行时先理解用户画面描述和目标样式，再从 320 个精选视觉样式库中抽取关键视觉点；如果目标样式未收录，则依据描述或参考图归纳色彩、构图、表现手法。最后融合用户意图与样式特征，产出专业、精确、审美在线且能复现目标风格的指令。结果不得包含比例、尺寸，并以 JSON 返回中文图名、英文图名、中文指令、英文指令、像素宽、像素高。

风格参考涉及代码名片、乐高城景、玻璃质感、水晶球故事、复古动画海报。其中玻璃质感需要参考图，水晶球故事可替换花括号内容。占位如下：

```text
1. ```
    特写镜头：一只手正拿着一张设计成 VS Code 中 JSON 文件外观的名片。名片上的代码以真实的 JSON 语法高亮格式呈现。窗口界面包含典型的工具栏图标和标题栏，标题显示为 Business Card.json，整体风格与 VS Code 界面完全一致。背景略微虚化，突出展示名片内容。
    名片上的 JSON 代码如下所示：
    {
      "name": "Jamez Bondos",
      "title": "Your Title",
      "email": "your@email.com",
      "link": "yourwebsite"
    }
    ```
2. ```
    创建一幅高度精细且色彩鲜艳的乐高版上海外滩景象。前景呈现经典的外滩历史建筑群，用乐高砖块精致还原西式与新古典主义风格的建筑立面，包括钟楼、穹顶、柱廊等细节。乐高小人们正在沿江漫步、拍照、观光，街道两旁停靠着经典样式的乐高汽车。背景是壮观的黄浦江，以蓝色半透明乐高砖拼接，江面上有乐高渡轮和游览船。对岸的浦东陆家嘴高楼林立，包括东方明珠塔、上海中心、金茂大厦和环球金融中心，这些超现代乐高摩天大楼色彩丰富、造型逼真。天空为乐高明亮蓝色，点缀少量白色乐高积木云朵，整体呈现充满活力与现代感的视觉效果。
    ```
3. ```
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
4. ```
    一枚精致的水晶球静静摆放在窗户旁温暖柔和的桌面上，背景虚化而朦胧，暖色调的阳光轻柔地穿透水晶球，折射出点点金光，温暖地照亮了四周的微暗空间。水晶球内部自然地呈现出一个以 {嫦娥奔月} 为主题的迷你立体世界，细腻精美而梦幻的3D景观，人物与物体皆是可爱的Q版造型，精致而美观，彼此之间充满灵动的情感互动。整体氛围充满了东亚奇幻色彩，细节极为丰富，呈现出魔幻现实主义般的奇妙质感。整个场景如诗如梦，华美而典雅，散发着温馨柔和的光芒，仿佛在温暖的光影中被赋予了生命。
    ```
5. ```
    {The Lord of the Rings} 的动漫电影海报，这张动漫海报的风格参考了《恶魔高中DXD（High School DXD）》。
    海报上可以清晰看到折叠的痕迹，因为长时间以来被反复折叠，导致在褶皱处出现了物理性的损伤和擦痕，颜色也在部分区域出现了褪色。
    由于来回搬动，海报表面散布着无规律的折痕、翻折痕迹和细微划痕，这些微小但不断累积的损耗，正如无法逃避的熵增过程一样，渐渐扩展。
    然而，留存在我们心中的美好回忆却始终完整无缺。
    当你凝视这张充满怀旧气息的海报时，所能感受到的，正是那些随着岁月积累、变得无比珍贵的点点收藏物所承载的情感本质。
    ```
```

模型选用 Gemini-2.5-flash，也可按环境替换。

## 结构化解析

Agent 返回文本需要二次解析，供后续生图节点使用。可理解为：

```json
{
  "中文图名": "<图片名称>",
  "英文图名": "<英文名称>",
  "中文指令": "<中文生成指令>",
  "英文指令": "<英文生成指令>",
  "宽度像素": "<宽度>",
  "高度像素": "<高度>"
}
```

跑这套图像生成流程之前，先把入参准备好，字段大致长这样（可作参考）：

```json
{
    "prompt_en": "<Prompt for Generation (English)>",
    "image_width": "<Image Width (px)>",
    "image_height": "<Image Height (px)>"
}
```

可选环节一 · 请求去重（幂等）

先写段代码算出唯一的 request_id，算法是把 model、prompt、width、height，再拼上参考图地址（没有就补个空串）一起做 md5。拿到这个 id 之后，去"结果表"里比对一下：如果它已经存在，说明这条早就跑过了，直接跳过即可（本质就是取 A 与 B 的差集）。

可选环节二 · 加一道限速阀

用 Split In Batches 把任务按每批 8 条切分，每批结束后在尾部停 7500 毫秒，再绕回 Split 拉下一批。这么做的好处很直接：先把全部任务拉平汇总，再统一往下发，从而避免某一个 Provider 被瞬时流量打爆。

4、Switch｜路由

分流的条件是看 `{{$('设置参数').item.json.Model}}` 有没有落在下面这组值里：["gpt-image-1", "flux-schnell", "imagen", "comfyui", "liblib", "runninghub", "jimeng", "fluxshell"]。凡是命中的分支，后面各自接一个"适配器（HTTP 或官方接口）"。

【提醒】并非每个平台都必须接，按实际需要取舍就够了；真要一个不落地全部跑通，得花上相当可观的时间去逐一调试。

可参考的 json 配置如下：

```json
{
  "nodes": [
    {
      "parameters": {
        "rules": {
          "values": [
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "leftValue": "",
                  "typeValidation": "strict",
                  "version": 2
                },
                "conditions": [
                  {
                    "leftValue": "={{ $('设置参数').item.json.Model }}",
                    "rightValue": "black-forest-labs/FLUX.1-schnell-Free",
                    "operator": {
                      "type": "string",
                      "operation": "equals"
                    },
                    "id": "8dfc7437-ec98-476b-adfd-2263b23c4600"
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "black-forest-labs/FLUX.1-schnell-Free"
            },
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "leftValue": "",
                  "typeValidation": "strict",
                  "version": 2
                },
                "conditions": [
                  {
                    "id": "2e62839d-b620-4767-b64e-0b4b80380a2c",
                    "leftValue": "={{ $('设置参数').item.json.Model }}",
                    "rightValue": "GPT Image 1",
                    "operator": {
                      "type": "string",
                      "operation": "equals",
                      "name": "filter.operator.equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "GPT Image 1"
            },
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "leftValue": "",
                  "typeValidation": "strict",
                  "version": 2
                },
                "conditions": [
                  {
                    "id": "de00c2bf-d9b6-4699-a78e-daec475ba23f",
                    "leftValue": "={{ $('设置参数').item.json.Model }}",
                    "rightValue": "RunningHub",
                    "operator": {
                      "type": "string",
                      "operation": "equals",
                      "name": "filter.operator.equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "RunningHub"
            },
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "leftValue": "",
                  "typeValidation": "strict",
                  "version": 2
                },
                "conditions": [
                  {
                    "id": "753ca103-8439-4bbe-b798-b77bef2cadf4",
                    "leftValue": "={{ $('设置参数').item.json.Model }}",
                    "rightValue": "本地ComfyUI",
                    "operator": {
                      "type": "string",
                      "operation": "equals",
                      "name": "filter.operator.equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "本地ComfyUI"
            },
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "leftValue": "",
                  "typeValidation": "strict",
                  "version": 2
                },
                "conditions": [
                  {
                    "id": "efd9efde-e09c-437d-a8e6-a42be4244cd9",
                    "leftValue": "={{ $('设置参数').item.json.Model }}",
                    "rightValue": "Google Imagen",
                    "operator": {
                      "type": "string",
                      "operation": "equals",
                      "name": "filter.operator.equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "Google Imagen"
            },
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "leftValue": "",
                  "typeValidation": "strict",
                  "version": 2
                },
                "conditions": [
                  {
                    "id": "b199261d-175f-4763-ac6a-cc52271b391d",
                    "leftValue": "={{ $('设置参数').item.json.Model }}",
                    "rightValue": "Liblib AI",
                    "operator": {
                      "type": "string",
                      "operation": "equals",
                      "name": "filter.operator.equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "Liblib AI"
            },
            {
              "conditions": {
                "options": {
                  "caseSensitive": false,
                  "leftValue": "",
                  "typeValidation": "strict",
                  "version": 2
                },
                "conditions": [
                  {
                    "id": "edca4391-27b8-43cd-aa20-68eba9784556",
                    "leftValue": "={{ $('设置参数').item.json.Model }}",
                    "rightValue": "即梦",
                    "operator": {
                      "type": "string",
                      "operation": "equals",
                      "name": "filter.operator.equals"
                    }
                  }
                ],
                "combinator": "and"
              },
              "renameOutput": true,
              "outputKey": "即梦"
            }
          ]
        },
        "options": {
          "fallbackOutput": 0,
          "ignoreCase": true,
          "allMatchingOutputs": false
        }
      },
      "type": "n8n-nodes-base.switch",
      "typeVersion": 3.2,
      "position": [-1472, 224],
      "id": "fedbe967-4024-4cda-96d5-7a31b111bb61",
      "name": "路由-模型"
    }
  ],
  "connections": {
    "路由-模型": {
      "main": [[], [], [], [], [], [], []]
    }
  },
  "pinData": {},
  "meta": {
    "templateCredsSetupCompleted": true,
    "instanceId": "be33e7a4c93bf3fbad46ee9dd2261c1867b920251d4e05c1a2fedf55455fa8e4"
  }
}
```

（配图：image.png）

5、即梦（推荐）

即梦是字节跳动自家推出的 AI 绘画兼视频平台，做国风类题材时效果格外出彩，综合能力也相当扎实。

入口：https://jimeng.jianying.com/ai-tool/home

从实际输出看，一次请求就能带回四张图：

- Red Warrin-1756099726628.png
- Red Warrin-1756099726607.png
- Red Warrin-1756099726636.png
- Red Warrin-1756099726646.png

整条工作流的节点排布可对照下图（image.png）查看。

其中"宽高合法化"这一步是可选项，用途是给输入图片的尺寸套上一层约束。

（要留意的是，即梦模型更新后，某些尺寸可能就不再受支持了，所以前期调试时最好统一按 1024x1024 来测。）

结尾这段代码：

```javascript
return items.map(it => {
```

# n8n 生图实操：即梦、本地 ComfyUI 与 Liblib

先把流程入口的尺寸参数处理一下。下面这段代码会从节点返回里取出图片宽高，把非数字字符剔除，转换成整数，再把数值限制在接口可接受的范围，并按 64 对齐。这样生图接口不会因为尺寸格式问题报错。

```javascript
const iw = it.json?.output?.image_width;
const ih = it.json?.output?.image_height;

const toInt = (s, def) => {
  const n = Number(String(s ?? '').replace(/[^\d.-]/g, ''));
  return Number.isFinite(n) ? Math.trunc(n) : def;
};

// 即梦接口通常只接收整数，并限定区间，常要求 64 对齐
const normalize = (n, min=512, max=2048, step=64) => {
  n = Math.min(Math.max(n, min), max);
  return Math.round(n / step) * step;
};

const width = normalize(toInt(iw, 1024));
const height = normalize(toInt(ih, 1024));

return {
  json: {
    ...it.json,
    prompt_zh: String(it.json?.output?.prompt_zh ?? ''),
    width,
    height
  }
};
```

接入即梦，通常有两条路径。

路径一（可选）：

如果想自己接 API，即梦能力挂在火山引擎上。先开通服务：https://www.volcengine.com/product/jimeng

进入“即梦 AI-图片生成”的产品页，按页面引导完成配置。之后可以在 n8n 里使用 HTTP 请求，或者直接调用 jimeng 专用节点。

开始之前，需要先拿到密钥并保存好，后面创建凭证时会用到。

官方文档：https://www.volcengine.com/docs/85621/1756900

这套方式可以试，不过授权字段往往最容易卡住。

路径二（推荐）：

更省事的做法是安装社区插件。先到 npm 搜索 jimeng：https://www.npmjs.com/search?q=jimeng

找到官方发布的 n8n-nodes-jimeng，再回到社区节点安装页面添加：http://localhost:5678/settings/community-nodes

安装完成后，在流程编辑器里搜索插件，就能看到它。其他扩展节点也按同样逻辑处理。

选择文生图节点，创建凭证。这个插件的凭证取值方式比较特殊：按 F12 打开开发者工具，进入 Application，在 Cookies 里找到 jimeng 的 sessionid，填进凭证并保存。

随后运行流程，填写表单，引入变量，把路由中的字段拖到目标位置。跑完会得到四张图片。

这里必须留意：即梦要求图片宽高是数字类型，不能传字符串。

前端页面也会显示同样数量的结果。

如果希望一次性下载全部图片，可以加一个代码节点，命名为“展开图片List”。它的作用是把图片链接列表拆成一条条记录：

```javascript
const urls = $json.list || [];
return urls.map((u, i) => ({ json: { url: u, index: i + 1 }}));
```

后面接 HTTP 节点，逐个请求链接，即可把图片拉下来。再往后接“写入到磁盘”节点，文件名可以这样拼：

/data/files/1/{{ $('图片要求提交').item.json['平台/模型'] }}_{{ $('风格图片提示词生成').item.json.output.image_name_zh.slice(0,10) }}.png

另外，若想用更新的模型，可以回看前面的即梦 4.0 流程，里面能调用即梦 4.0。

6、ComfyUI 本地部署（难度较高）

这条路线对硬件有要求：本机最好有独立显卡，显存建议不低于 8GB。查看方式很简单，右键“此电脑”，打开属性即可看到。

它的优势在于自由度高，成本也相对可控，只要显卡性能足够，使用体验会很顺畅。

要让 n8n 调用本地 ComfyUI，先安装对应插件。包名是 n8n-nodes-comfyui，复制后到社区节点安装页添加：http://localhost:5678/settings/community-nodes

安装完成后，节点会出现在列表里；回到流程编辑器能搜索到，就说明配置成功。

接着创建 ComfyUI 凭证。若本机 ComfyUI 是通过秋叶整合包安装的，需要先在高级设置里开放远程连接，否则 Docker 中运行的 n8n 无法连上。

如果 n8n 部署在本机 Docker，API URL 可填：http://host.docker.internal:8188

如果部署在云端，则填写对应地址与端口号。不知道地址时，可以用 Win + R 打开 CMD，执行 ipconfig 查看 IPv4。

导出 ComfyUI 流程时，要选 API 类型。想要画质更稳，选 PNG；想减少占用，选 JPEG。

若希望调用更稳定，可以用 Edit Fields（set）节点，把整个 ComfyUI 流程作为一个对象导入 n8n，再逐项赋值，并通过本地 HTTP 请求发送任务。

前提是：最基础的文生图流程要先在本地 ComfyUI 中跑通，再导出到 n8n。下面是一份可参考的 API 结构：

```json
{
  "8": {"inputs":{"samples":["31",0],"vae":["39",0]},"class_type":"VAEDecode","_meta":{"title":"VAE解码"}},
  "9": {"inputs":{"filename_prefix":"ComfyUI","images":["8",0]},"class_type":"SaveImage","_meta":{"title":"保存图像"}},
  "27": {"inputs":{"width":1280,"height":720,"batch_size":1},"class_type":"EmptySD3LatentImage","_meta":{"title":"空Latent_SD3"}},
  "31": {"inputs":{"seed":462462031137045,"steps":20,"cfg":1,"sampler_name":"euler","scheduler":"simple","denoise":1,"model":["38",0],"positive":["41",0],"negative":["42",0],"latent_image":["27",0]},"class_type":"KSampler","_meta":{"title":"K采样器"}},
  "38": {"inputs":{"unet_name":"flux1-dev-fp8.safetensors","weight_dtype":"default"},"class_type":"UNETLoader","_meta":{"title":"UNET加载器"}},
  "39": {"inputs":{"vae_name":"ae.safetensors"},"class_type":"VAELoader","_meta":{"title":"VAE加载器"}},
  "40": {"inputs":{"clip_name1":"clip_l.safetensors","clip_name2":"t5xxl_fp8_e4m3fn.safetensors","type":"flux","device":"default"},"class_type":"DualCLIPLoader","_meta":{"title":"双CLIP加载器"}},
  "41": {"inputs":{"clip_l":"{{ $('风格图片提示词生成').item.json.output.prompt_en }}","t5xxl":"{{ $('风格图片提示词生成').item.json.output.prompt_en }}","guidance":3.5,"clip":["40",0]},"class_type":"CLIPTextEncodeFlux","_meta":{"title":"CLIP文本编码Flux"}},
  "42": {"inputs":{"conditioning":["41",0]},"class_type":"ConditioningZeroOut","_meta":{"title":"条件零化"}}
}
```

导出后，把它粘贴到 n8n 的 ComfyUI 节点中，并把 clip_l、t5xxl 两个字段替换成前面生成的提示词。

然后启动本地 ComfyUI，向 http://host.docker.internal:8188/prompt 发送任务。

查询任务可以用：http://host.docker.internal:8188/history/{{ $('发送任务').item.json.prompt_id }}

出图速度受显卡性能和分辨率影响，建议先估算时间，用 Wait 节点等待，比如 10 秒或 30 秒。随后用 If 判断节点检查是否有输出：

{{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

有值就下载，没有值就继续循环查询。本地 ComfyUI 界面也能看到当前进度。

下载图片的地址为：

http://host.docker.internal:8188/view?filename={{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

同样是 GET 请求。最后用 Read/Write Files from Disk 把文件保存到本地。

7、Liblib（推荐）

Liblib 是国内比较能打的 SD 套壳平台，里面可以方便地使用 SD WebUI、ComfyUI 等能力。如果本机显卡性能不足，又想尝试 SD，这里会比较合适。

在 n8n 中，同样通过 API 接入，入口地址：https://www.liblib.art/apis

网页端操作相对直观；API 参数更多，主要用 AccessKey、SecretKey 两个凭据做鉴权，具体接口说明可参考“LiblibAI x 星流 图像大模型API 使用说明”。

新用户登录会获得 500 积分。

实测带 Lora 的文生图，单次消耗 15 积分。下面两张是生成结果示例。

参数设置里需要填写的字段如下。整体节点结构偏复杂，重点是提前把参数配置完成。可以把下面的 JSON 直接粘贴到 n8n 的流程编辑页面：

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "=https://openapi.liblibai.cloud{{ $('设置参数').item.json['Liblib 生图'] }}?AccessKey={{ $('设置参数').item.json['Liblib AccessKey'] }}&Signature={{ $json.signature }}&Timestamp={{ $('设置参数').item.json['Timestamp'] }}&SignatureNonce={{ $('设置参数').item.json['SignatureNonce'] }}",
        "sendHeaders": true,
        "headerParameters": {
          "parameters": [
            {
              "name": "Content-Type",
              "value": "application/json"
            }
          ]
        },
        "sendBody": true,
        "specifyBody": "json"
      }
    }
  ]
}
```

这段 n8n 配置的核心思路，是把 Liblib 的 AI 出图能力串成一条自动化链路：先准备请求，再完成签名，随后等待并查询结果，最后根据返回内容做分流。

请求侧先固定模板标识：e10adc3949ba59abbe56e057f20f883e。出图使用的主模型取自“Liblib 主模型编号”，画面描述来自上游“风格图片提示词生成”节点生成的英文提示。负向提示中包含 ng_deepnegative_v1_75t、badhandv4（权重 1.2）、EasyNegative，以及 worst quality（权重 2）。生成参数设置为：采样器 1、28 步、CFG 3.5、输出 1 张、随机来源 0、种子 -1、不开启人脸修复。宽高不直接写死，而是读取提示词节点返回的 image_width 与 image_height。LoRA 通过“LoRa 模型编号”加载，权重 0.8。高清修复参数包括：30 步、0.7 重绘强度、放大器 11，输出尺寸 2048×1152。

认证部分分成两条：一条面向生图请求，一条面向结果查询。两条都会把接口路径、Timestamp、SignatureNonce 拼接成待签名原文，然后使用 Liblib SecretKey 计算 HMAC-SHA1，并转为 Base64。接着代码会将 + 替换为 -，将 / 替换为 _，再删除末尾 =，得到适合 URL 传输的签名。

签名完成后，流程会先等待 30，避免请求过快。随后向 openapi.liblibai.cloud 发起 POST，请求地址中携带 AccessKey、Signature、Timestamp、SignatureNonce，正文只传 generateUuid。返回数据会先检查图片地址是否包含 https；同时也会识别返回消息中是否出现“敏感”或“无效”，以便进入后续处理分支。整个过程中的相关节点没有设置额外选项。

8、RunningHub 接入思路

如果希望在 n8n 里继续扩展 AI 图像或视频生成能力，RunningHub 可以作为一个成本更轻、并且集成了较多开源模型的选择。它的调用入口是 https://www.runninghub.cn/call-api，相关 API 文档可以在 https://www.runninghub.cn/runninghub-api-doc/api-276613249 查看。

想要使用 RunningHub 的接口，需要先到企业 API 的消费接口页面 https://www.runninghub.cn/enterprise-api/consumerApi 获取 APIKey。这里需要注意，账户至少要达到基础版本，否则无法调用。开通会员后，每天还会附带一部分第三方接口的免费额度。

在实际接入时，最核心的是两项配置：apiKey 和 workflowId。apiKey 来自账户权限，workflowId 则需要进入具体工作流详情页获取。例如页面左上角显示的数字串 1951105950621048833，就可以作为该工作流的 ID。

如果需要修改提示词、画幅或其他参数，可以先下载对应工作流详情，再把它导入本地或线上 ComfyUI 中查看。比如提示词所在节点编号为 53，字段名为 Text Multiline；画幅控制节点编号为 52，字段名为 CR SDXL Aspect Ratio。字段名称通常也能在导出的 JSON 中直接搜索到。

接下来，在 n8n 的“设置参数”节点里配置好变量，再通过 HTTP 请求发送给 RunningHub。请求体中可包含 apiKey、workflowId，以及 nodeInfoList。其中 53 号节点用于写入中文提示词，52 号节点用于传入宽度、高度以及自定义比例等参数。

提交任务后，并不能立刻拿到结果，因此需要轮询任务状态。可以调用 RunningHub 的状态查询接口，文档为 https://www.runninghub.cn/runninghub-api-doc/api-276613252，然后在 n8n 中加入 IF 判断，确认任务是否完成。若已经完成，再调用结果获取接口，文档为 https://www.runninghub.cn/runninghub-api-doc/api-276613253。这个接口与状态查询相比，主要只是切换了 URL 路径。

拿到结果后，用 GET 请求读取文件地址即可，常见返回路径为 {{ $json.data[0].fileUrl }}。这样整条链路就能完成从提交任务、等待执行到获取成品的闭环。

Liblib 部分也采用了类似思路。生图节点中的 templateUuid 并不是固定不变的，需要根据官方文档选择不同值，以对应 Flux 文生图、XL 图生图等不同能力。modelId 表示所选的 LoRA 模型；versionUuid 则通常来自模型详情页链接中 versionUuid= 后面的字符串。

从工作流结构看，Liblib 结果链路会经过拼接、签名、URL 安全校验，再进入结果判断节点；生图链路也会经过拼接、签名和安全校验后，正式发起生图。最终会先进行敏感内容判断，如果命中风险，则进入后续判断节点；如果没有命中，就进入下载图片节点。相关节点包括等待、签名、URL 安全、判断以及文件下载等。整体流程可以通过复制 JSON 到 n8n 中复现。

9、FLUX 与 GPT Image 1 对比

这一部分对比了两种生成方案：FLUX.1-schnell-Free 和 OpenAI GPT Image 1。素材中展示了二者的生成效果，同时给出了可以粘贴进 n8n 工作流开发页面的完整 JSON。

在 Together 图片生成节点里，请求地址为 https://api.together.xyz/v1/images/generations，方法为 POST。鉴权信息放在 Authorization 头中，格式为 Bearer Token，Token 取自“设置参数”里的 together ai API key。请求体为 JSON，主要包含模型名称、英文提示词、图片宽度、图片高度、步数、生成数量以及返回格式。

该节点还设置了较长超时时间、失败处理策略和重试间隔，方便应对耗时较长的出图任务。请求体中模型名来自设置参数，提示词来自风格图片提示词生成节点，宽高也同样由该节点输出。

生成完成后，可以通过响应节点以 showText 的方式返回文本内容。将完整流程 JSON 粘贴到 n8n 中，就能快速搭建一条从提示词生成、参数配置到图片调用的自动化流程。

# 生图流程闭环怎么搭

如果你在做 AI 出图页面，这套“西羊石AI视频”的 n8n 图片生成流程很值得参考。它并不是简单调一次接口，而是把需求提交、模型出图、结果展示、失败提示和返回重试串成一条完整链路。界面采用深色底，中间重点放成图，下方是风格说明和返回入口。

用户提交画面风格后，系统会进入出图环节。成功时，页面直接展示成品图像，并同步标出本次使用的画面风格；页面还保留了一个入口，点击后可回到生成表单继续创作。该入口指向 http://localhost:5678/form/xiangyu-flux-image-generator。若过程出错，则会显示异常提醒，把问题说明清楚，并引导用户返回首页重新尝试。

在内部处理上，流程会把不同来源的产出与异常分别接住。Together 分支和 GPT 分支各自都有报错处理节点，随后这些错误会被汇总到统一提示中，避免信息散乱。图像接口返回的是 base64 数据，后续会通过转换节点从 b64_json 字段中提取内容，并变成页面可展示的二进制图片文件。

调用部分使用的是 302.ai 的图片生成接口，模型为 gpt-image-1。请求中会带上提示词、尺寸、高清质量以及背景设置，并设置较长超时；如果调用失败，不会直接中断，而是进入错误输出分支。整个表单还带有约半分钟的等待与恢复机制，让结果返回和页面跳转更连贯。

总的来说，这条工作流的价值在于完整闭环：能出图，也能展示；能调用模型，也能处理异常；还能在失败后把用户带回起点。对于想做自动化图像生成的人来说，这种结构能明显提升稳定性。

# n8n 出图链路实战：免费 Flux、GPT Image 与 Imagen 4

先给两条可直接复用的路线：一条走 Together AI，一条走 302.ai；调用时都需要外网环境。

**Together AI**：schnell 免费版可不限次数使用。入口是 https://api.together.ai ，密钥在页面右下角领取。

**302.ai**：GPT Image 1 需要付费，高质量出图一次约 0.25076 美元。接口说明与计费规则可在 https://api.302.ai 查看。

做法并不复杂：把“OpenAI 出图请求”模块中的参数补全即可。如果要切换其他服务，也可以照 302 的接口文档举一反三。填好后提交输入表，跑一次试运行。

这里有个关键细节：使用 GPT Image 1 时，输出形式必须选择 fixed，值填写 data[0].b64_json。

执行完成后，就能看到返回图像。

另外，也可以尝试 OpenAI 官方密钥调用 GPT Image 1，但受网络与参数影响，未必像 302 这么省事。

顺带说明导出配置中的连接关系：出图请求后，分别进入 GPT 与 FLUX 的 bin 转换模块，再汇入聚合，最后由返回图片模块呈现；GPT 支路出错时，会进入报错-GPT，再汇入聚合报错信息，并触发报错提醒。

## 10、Google Imagen 4（门槛较高，新手慎入）

这条链路在 n8n 里看似只有三步，但前置准备较多：国际信用卡、谷歌云项目等。相关注册与绑定可参考《谷歌云相关服务注册与绑定N8N》。

### 步骤 1：获取密钥

到 Google AI Studio 创建 Gemini 密钥，起步免费、按量计费：https://ai.google.dev/gemini-api/docs

完成后会得到一串 AIza 开头的字符串。官方文档说明，可通过 Gemini 接口调用 Imagen 4，并给出模型标识与 REST 地址。不过实际看，即便密钥来自 AI Studio，通常仍需先在谷歌云建立项目；这一步对新手并不友好。

模型标识：imagen-4.0-generate-001

POST 地址：

```
https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-generate-001:predict
```

鉴权请求头：x-goog-api-key: <你的API Key>，不需要 OAuth。

### 步骤 2：在 n8n 中新增请求模块

- 方法：POST
- 地址：上面的 predict 地址
- 查询参数：key 填 Google 密钥，建议放到环境变量或 Credentials
- 请求头：Content-Type: application/json

也可以把两项都放进 header，但密钥字段名必须是 x-goog-api-key，并且只能写固定值，不能引用变量。

Body 选择 JSON，可粘贴以下内容，把 prompt 替换成自己的描述：

```json
{
  "instances": [
    {
      "prompt": "{{ $('风格提示语生成').item.json.output.prompt_en }}",
      "aspectRatio": "{{ $('输入表').item.json.Size.split('(')[1]?.split(')')[0] || '1:1' }}"
    }
  ],
  "parameters": {
    "sampleCount": 1
  }
}
```

### 步骤 3：把返回的 base64 转成 bin 或链接

Gemini 接口响应中会带图像字节。常见字段包括 generatedImages[i].image.imageBytes，也可能在 predictions[i].bytesBase64Encoded 中。可在后面接一个 Code 模块完成转换，便于落盘、上传图床或回显：

```javascript
const payload = $json;
const encoded =
  payload.generatedImages?.[0]?.image?.imageBytes ??
  payload.predictions?.[0]?.bytesBase64Encoded;

if (!encoded) {
  throw new Error('未找到图像字节');
}

return [
  {
    binary: {
      image: {
        data: Buffer.from(encoded, 'base64'),
        fileName: 'imagen4.png',
        mimeType: 'image/png'
      }
    },
    json: { ok: true }
  }
];
```

后续可接 Write Binary File 落盘，或接 HTTP Response / Form 模块，把图像直接展示给前端。

官方关于 Gemini API 调用 Imagen 4 的说明页明确：可通过 Gemini API 使用 Imagen 4，并推荐作为默认选择，同时给出模型标识与 REST 路径。

**小抄与高频坑**

- 模型标识与地址：Gemini 接口用 imagen-4.0-generate-001:predict，鉴权用 x-goog-api-key；若改用 query，字段名为 key。Vertex AI 则使用 .../models/imagen-4.0-generate-***:predict，并配 OAuth 令牌。
- 宽高比：aspectRatio 支持 1:1、16:9、3:4 等常见比例。
- 返回解析：拿到 base64 后，可在 n8n 中转成 bin 文件、写入文件或回显。

**回写**：Google Sheets / Bitable 更新 status=done、image_url、provider、latency_ms、cost_estimate。

**失败支路**：所有 HTTP 模块勾选 Retry on Fail（Max 3 / Wait 1000ms），并让 onError 输出到“异常合流”；再配置 Error Trigger 流程，把异常 JSON 推送到群里，并记入“异常表”。

**观测字段**：在关键 Set 模块记录 request_id、provider、batch_index、cost_usd、retries、started_at、ended_at。

## 11、Gemini 2.5 Flash Image（Nano Banana）

这条路线可以出图，图像编辑能力尤其突出。上手难度相对低，简易模板如下。

输入表作为入口，字段可自定义，文本和文件都支持。

模型选择 gemini-2.5-flash-image-preview。

Agent 指令保持简洁即可，或者直接复用输入表中的 chatInput 字段，更省事，效果也稳定。

文生图指令可参考示例，最终返回效果图也会一并展示。

再接入两个模块，就能下载产出的图像。注意文件转换环节，模型输出可能位于 output[1].inlineData.data，也可能位于 output[0].inlineData.data，建议在指令或链路中做兼容。

## 七）Provider 字段对照（高频项）

下面将各平台常用字段横向比较，仅作参考。

课堂提示：在适配器里做“键名翻译”，避免平台命名泄漏到上游。

## 八）现有输入表升级：批量化与多供应方

当前链路为：图片要求提交 → 风格提示语生成 → 图像产出 → 返回图片/下载到本地。可按以下方式补齐：

- 入口双通道：保留输入表，同时新增飞书表格触发器，或采用其他子流程触发方式。
- Set 统一 schema：把输入表与表格字段映射到统一结构，包含尺寸解析与风格。
- 幂等去重：为每条任务创建 request_id，再用 Merge(A−B) 过滤重复项。
- 批处理：在 Switch 前包一层 Split In Batches + Wait。
- 多 Provider 适配器：复制 Together 出图模块，改为 Provider 适配器（HTTP），每家一条支路。
- 失败聚合：把已有“报错提醒/聚合报错信息”并入 Error Trigger。
- 托管与回写：保留“返回图片”界面，新增 Sheets/Bitable Update，把链接与状态写回。
- 凭证安全：把 JSON 中的密钥迁移到 Credentials，并在 Header 中用表达式读取。

## 九）可复用片段（参考）

**1）尺寸字符串转数值宽高**

```javascript
const row = $input.item.json;
const raw = String(row.size || row.Size || `${row.width}x${row.height}`);
const found = raw.match(/(\d{2,4})\D+(\d{2,4})/);

row.width = found ? Number(found[1]) : (row.width || 1024);
row.height = found ? Number(found[2]) : (row.height || 1024);

return [{ json: row }];
```

**2）请求幂等哈希**

```javascript
const crypto = require('crypto');
const rows = $input.all();

for (const row of rows) {
  const source = [
    row.json.model,
    row.json.prompt,
    row.json.width,
    row.json.height,
    row.json.ref_image_url || ''
  ].join('|');

  row.json.request_id = crypto
    .createHash('md5')
    .update(source)
    .digest('hex');
}

return rows;
```

**3）Split In Batches 限速循环**

Split In Batches 设置 batchSize=8；批尾 Wait 设置 7500ms；Wait 后回到 Split，直到 noItemsLeft 停止。

**4）HTTP 模块失败重试**

在 Settings 勾选 Retry on Fail：Max Tries = 3，Wait Between Tries(ms) = 1000。

**5）Together 适配器请求体示例**

```json
{
  "n": 1,
  "response_format": "b64_json",
  "model": "{{ $json.model === 'gpt-image-1' ? 'gpt-image-1' : 'black-forest-labs/FLUX.1-schnell' }}",
  "prompt": "{{ $json.prompt }}",
  "width": {{ $json.width }},
  "height": {{ $json.height }},
  "steps": {{ $json.steps || 4 }}
}
```

**6）Base64 转 bin**

Operation 选择 JSON to Binary；Property 填 data[0].b64_json 或 images[0].base64；Binary Property Name 填 image；File Name 填 {{$json.request_id}}.png。

**7）表格回写**

Range 定位到 meta.source_row；更新 status=done、image_url={{$json.image_url}}、provider={{$json.provider}}。

**8）成本估算示例**

```javascript
const rows = $input.all();

for (const row of rows) {
  const model = row.json.model;
  let fee = 0;

  if (model === 'gpt-image-1') {
    fee = row.json.width * row.json.height >= 1536 * 1536 ? 0.08 : 0.04;
  }

  if (model === 'flux-schnell') {
    fee = 0.002; // 示例，按账户计费表调整
  }

  row.json.cost_usd = Number(fee.toFixed(4));
}

return rows;
```

## 十）高频问题与排障

- 429/排队：优先使用 Split In Batches + Wait；必要时按供应方分别设置批次。
- base64 过大或模块超时：调大 HTTP Timeout，尽量先上传图床，再传递链接。
- ComfyUI 无响应：检查是否启用 --enable-api、prompt 图键名是否匹配、端口与防火墙是否放行。
- 表格回写错行：务必让 source_row 随链路流转，更新时使用它，不要靠索引猜测。
- 密钥泄露：统一使用 Credentials，Body 与 Set 中不要硬编码。
- 指令跑偏：配置风格库与统一器，温度控制在 0.5 以下，必要时中文转英文。

## 十一）落地建议

把上述环节串联起来，就能形成一条可批量、可切换供应方、带容错与回写的出图链路。

建议先打开SOP文档，把其中1-2条链路亲手跑一遍，上手门槛最低的是即梦插件那条路线。

十二）全文小结

这份文档的核心，是把 n8n 批量文生图工作流的骨架讲清楚了。原本散落在各个平台的AI出图能力，被收拢进同一条链路里统一运行，拿它当 n8n 在 AI 绘画场景中的入门样本，再合适不过。

当然，这套流程还谈不上成熟。想真正长成稳定的 AI 智能体，系统层面仍有功课要补：入参得拉齐，返回结构得拉齐，报错口径也得拉齐。

要是你对 MCP 已经有所了解，还能借子工作流触发的方式，把它包装成 MCP 服务器，拿到别的平台去调用。

这些底子打牢之后，再进入视频创作的流程，你会顺手得多。