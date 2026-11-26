# AI画图进阶玩法：N8N联动即梦与Liblib，打造自动化生图线

如果你之前尝试把N8N与即梦网页端对接，大概率会觉得操作不够顺手。

这次带来的，是N8N与即梦插件、Liblib生图模块联动后的“自动化生产线”。

这不只是简单的版本升级。

我们将手动搭建一个AI绘画的自动化中枢：用一张表单作为统一的“总控台”，去调度即梦和Liblib两条高效的生成线路。只需在表单里选定不同的类型，就能得到不同平台、不同风格的精美作品。

### **一、最终效果预览**

![](img/f0d89500ccca8a0a8ea977c8d44b2d8f.png)

![](img/a702166b4b406578d9165b0f22afe95f.png)

![](img/488ba665b6b523ec4a25cb6f3697cdb9.png)

![](img/ab023783a4181e3a296cc8f3f1cc737f.png)

![](img/dcc63be26ea515fbc8acae9dfb5010f5.png)

![](img/d3d83a2165807b34c03e4261be0860fc.png)

![](img/2533a1cf61539e374a7166d246a9be25.png)

![](img/267cd084b37788af3effa4ef19f3e72d.png)

![](img/5f341489f124b77f542c423c3d35decf.png)

![](img/bc6d40acb5003ee0b2b530cece61eef6.png)

![](img/332c8be0b01a4b482aa8126d4f219a70.png)

![](img/1be626257485a316503145422168d28e.png)

![](img/3dda59382da04c4733e196d75d3dc33d.png)

![](img/25c1df0c8a74a6953ef9551661a893f8.png)

### **二、方案逻辑拆解**

实现该工作流的整体思路示意图如下：

![](img/11eeca720fb9b816371a3c9f01f72f2f.png)

### **三、工作流全貌图解**

![](img/78570e5a4ba47d32bc1cc1c1439ee2c7.png)

### **四、搭建实操指南**

#### 配置作图基础信息

在节点库中搜索关键词“form”，锁定“On new n8n Form event”节点。

在「Form Elements」区域，设置基础作图信息的字段类别：提示词、平台/模型、图片风格、图片尺寸、透明度。

> 你可以直接将以下代码复制到工作流画布中使用。

```
{
  &quot;nodes&quot;: [
    {
      &quot;parameters&quot;: {
        &quot;formTitle&quot;: &quot;n8n 图片生成工作流&quot;,
        &quot;formDescription&quot;: &quot;多风格创作，助力每一次灵感！&quot;,
        &quot;formFields&quot;: {
          &quot;values&quot;: [
            {
              &quot;fieldLabel&quot;: &quot;提示词&quot;,
              &quot;fieldType&quot;: &quot;textarea&quot;,
              &quot;requiredField&quot;: true
            },
            {
              &quot;fieldLabel&quot;: &quot;平台/模型&quot;,
              &quot;fieldType&quot;: &quot;dropdown&quot;,
              &quot;fieldOptions&quot;: {
                &quot;values&quot;: [
                  {
                    &quot;option&quot;: &quot;black-forest-labs/FLUX.1-schnell-Free&quot;
                  },
                  {
                    &quot;option&quot;: &quot;GPT Image 1&quot;
                  },
                  {
                    &quot;option&quot;: &quot;RunningHub&quot;
                  },
                  {
                    &quot;option&quot;: &quot;本地ComfyUI&quot;
                  },
                  {
                    &quot;option&quot;: &quot;Google Imagen&quot;
                  },
                  {
                    &quot;option&quot;: &quot;Liblib AI&quot;
                  },
                  {
                    &quot;option&quot;: &quot;即梦&quot;
                  }
                ]
              },
              &quot;requiredField&quot;: true
            },
            {
              &quot;fieldLabel&quot;: &quot;图片风格&quot;,
              &quot;fieldType&quot;: &quot;dropdown&quot;,
              &quot;fieldOptions&quot;: {
                &quot;values&quot;: [
                  {
                    &quot;option&quot;: &quot;代码风格名片&quot;
                  },
                  {
                    &quot;option&quot;: &quot;吉卜力风格&quot;
                  },
                  {
                    &quot;option&quot;: &quot;乐高城市景观&quot;
                  },
                  {
                    &quot;option&quot;: &quot;玻璃材质重塑&quot;
                  },
                  {
                    &quot;option&quot;: &quot;水晶球故事场景&quot;
                  },
                  {
                    &quot;option&quot;: &quot;怀旧动漫风格电影海报&quot;
                  },
                  {
                    &quot;option&quot;: &quot;社交媒体相框融合&quot;
                  },
                  {
                    &quot;option&quot;: &quot;Logo 形状创意书架&quot;
                  },
                  {
                    &quot;option&quot;: &quot;定制Q版钥匙扣&quot;
                  },
                  {
                    &quot;option&quot;: &quot;金色吊坠项链&quot;
                  },
                  {
                    &quot;option&quot;: &quot;迷你 Cyberpunk 傾斜移軸景觀&quot;
                  },
                  {
                    &quot;option&quot;: &quot;未来主义 Logo 交易卡&quot;
                  },
                  {
                    &quot;option&quot;: &quot;超写实3D游戏&quot;
                  },
                  {
                    &quot;option&quot;: &quot;Trompe-l&#x27;œil 三维空间艺术&quot;
                  },
                  {
                    &quot;option&quot;: &quot;个性化房间设计&quot;
                  },
                  {
                    &quot;option&quot;: &quot;3D Q版风格&quot;
                  },
                  {
                    &quot;option&quot;: &quot;复古宣传海报&quot;
                  },
                  {
                    &quot;option&quot;: &quot;美式传统复古纹身艺术&quot;
                  },
                  {
                    &quot;option&quot;: &quot;可爱珐琅别针&quot;
                  },
                  {
                    &quot;option&quot;: &quot;迷你 3D 建筑&quot;
                  },
                  {
                    &quot;option&quot;: &quot;“极其平凡”的iPhone自拍&quot;
                  },
                  {
                    &quot;option&quot;: &quot;物理破坏效果卡片 (劳拉)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;时尚杂志封面风格&quot;
                  },
                  {
                    &quot;option&quot;: &quot;键盘ESC 键帽微型立体模型&quot;
                  },
                  {
                    &quot;option&quot;: &quot;RPG 风格角色卡片制作&quot;
                  },
                  {
                    &quot;option&quot;: &quot;3D Q版情侣水晶球&quot;
                  },
                  {
                    &quot;option&quot;: &quot;微型立体场景 (孙悟空三打白骨精)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;手绘信息图卡片&quot;
                  },
                  {
                    &quot;option&quot;: &quot;极简主义 3D 插画 (文字版)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;小红书封面&quot;
                  },
                  {
                    &quot;option&quot;: &quot;3D 情侣珠宝盒摆件&quot;
                  },
                  {
                    &quot;option&quot;: &quot;古典现实主义&quot;
                  },
                  {
                    &quot;option&quot;: &quot;拼贴画&quot;
                  },
                  {
                    &quot;option&quot;: &quot;视频游戏概念艺术&quot;
                  },
                  {
                    &quot;option&quot;: &quot;社交媒体相框&quot;
                  },
                  {
                    &quot;option&quot;: &quot;演唱会海报设计 &quot;
                  },
                  {
                    &quot;option&quot;: &quot; 肖像画风格&quot;
                  },
                  {
                    &quot;option&quot;: &quot;批判现实主义&quot;
                  },
                  {
                    &quot;option&quot;: &quot;立体主义艺术&quot;
                  },
                  {
                    &quot;option&quot;: &quot;桥社风格/涂鸦&quot;
                  },
                  {
                    &quot;option&quot;: &quot;迪士尼动画风格&quot;
                  },
                  {
                    &quot;option&quot;: &quot;童话艺术&quot;
                  },
                  {
                    &quot;option&quot;: &quot;野兽派&quot;
                  },
                  {
                    &quot;option&quot;: &quot;极简主义 3D 插画&quot;
                  },
                  {
                    &quot;option&quot;: &quot;布丁老虎机&quot;
                  },
                  {
                    &quot;option&quot;: &quot;彩色矢量艺术海报&quot;
                  },
                  {
                    &quot;option&quot;: &quot;8位像素图标&quot;
                  },
                  {
                    &quot;option&quot;: &quot;跟随提示词&quot;
                  }
                ]
              },
              &quot;requiredField&quot;: true
            },
            {
              &quot;fieldLabel&quot;: &quot;图片尺寸&quot;,
              &quot;fieldType&quot;: &quot;dropdown&quot;,
              &quot;fieldOptions&quot;: {
                &quot;values&quot;: [
                  {
                    &quot;option&quot;: &quot;1024x1024 (1:1) GPT&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1536x1024 (3:2) GPT&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1024x1536 (2:3) GPT&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1280x720 (16:9)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;640x960 (2:3)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;720x1280 (9:16)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;768x1024 (3:4)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1280x960 (4:3)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1280x960 (4:3)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1280x800 (16:10)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1200x800 (3:2)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1200x800 (3:2)&quot;
                  },
                  {
                    &quot;option&quot;: &quot;1024x512 (2:1)&quot;
                  }
                ]
              }
            },
            {
              &quot;fieldLabel&quot;: &quot;透明度&quot;,
              &quot;fieldType&quot;: &quot;dropdown&quot;,
              &quot;fieldOptions&quot;: {
                &quot;values&quot;: [
                  {
                    &quot;option&quot;: &quot;auto&quot;
                  },
                  {
                    &quot;option&quot;: &quot;transparent&quot;
                  },
                  {
                    &quot;option&quot;: &quot;opaque&quot;
                  }
                ]
              },
              &quot;requiredField&quot;: true
            }
          ]
        },
        &quot;options&quot;: {
          &quot;appendAttribution&quot;: false,
          &quot;buttonLabel&quot;: &quot;    开始生图&quot;,
          &quot;path&quot;: &quot;xys-text-image-generator&quot;
        }
      },
      &quot;type&quot;: &quot;n8n-nodes-base.formTrigger&quot;,
      &quot;typeVersion&quot;: 2.2,
      &quot;position&quot;: [
        240,
        -288
      ],
      &quot;id&quot;: &quot;31e9df21-e820-46ee-9190-eccda0544937&quot;,
      &quot;name&quot;: &quot;图片要求提交&quot;,
      &quot;webhookId&quot;: &quot;de00e4a7-de71-4e60-b22c-5f7b545da5ec&quot;
    }
  ],
  &quot;connections&quot;: {
    &quot;图片要求提交&quot;: {
      &quot;main&quot;: [
        []
      ]
    }
  },
  &quot;pinData&quot;: {},
  &quot;meta&quot;: {
    &quot;templateCredsSetupCompleted&quot;: true,
    &quot;instanceId&quot;: &quot;843998c9be27cde09a75c312d4a2cddee514b6f14f8184f85954627da5d072cf&quot;
  }
}
```

![](img/e60ae626f2fe831fa5d626eaa8dda40a.png)

![](img/368a97ac55c4fb68edff9dd82ff0bff5.png)

![](img/eb7bc9cd9cd5c13997037456192f6d42.png)

#### 表单字段导入

在搜索框输入 “field”，定位到 “Edit Fields (Set)” 节点。接下来，把左侧待用字段逐一拖入右侧空白区域。

![](img/0dcde9ddf2914b63280cb6ed1e8d9be7.png)

![](img/8447cd0bd852ab0c29801e409b536e6d.png)

#### 参数值填写表

再次检索 “field”，打开 “Edit Fields (Set)” 面板。请按下列对照关系填入参数：

**prompt**：{{ $json.prompt }}

**size**：{{ $json.size }}

**style**：{{ $json.style }}

**image stytle**：**1.风格名称** : 代码风格名片 (by [@umesh_ai](https://x.com/umesh_ai))     **提示词**：              特写镜头：一只手正拿着一张设计成 VS Code 中 JSON 文件外观的名片。名片上的代码以真实的 JSON 语法高亮格式呈现。窗口界面包含典型的工具栏图标和标题栏，标题显示为 Business Card.json，整体风格与 VS Code 界面完全一致。背景略微虚化，突出展示名片内容。     名片上的 JSON 代码如下所示：     {       &quot;name&quot;: &quot;Jamez Bondos&quot;,       &quot;title&quot;: &quot;Your Title&quot;,       &quot;email&quot;: &quot;your@email.com&quot;,       &quot;link&quot;: &quot;yourwebsite&quot;     } |

**model**：{{ $(&#x27;图片要求提交&#x27;).item.json[&#x27;平台/模型&#x27;] }}

**background**：{{ $json.background }}

**Liblib 主模型编号**：18f9028ffe9542a5bdf3679d287c099e

**LoRa 模型编号**：dd8531e7ccc04ca79d7b519e6701a58f

**Lora 模型触发词**：3D

**Timestamp**：{{ Date.now().toString() }}

**SignatureNonce**：{{ Math.random().toString(36).slice(2) }}

**Liblib 生图**：/api/generate/webui/text2img

**Liblib AccessKey**：填写自己的

**Liblib SecretKey**：填写自己的

**Liblib 结果**：/api/generate/webui/status

**Liblib 网址**：https://openapi.liblibai.cloud

![](img/85be3c8616adb10d25f05519f8eacbe7.png)

![](img/ce26b8687c37d2a21b43580561f8b322.png)

> 📌 实用提示：

> 1️⃣ 「versionUuid」是浏览器地址栏里 “=” 号后面的字母数字串。

>

> 2️⃣ 「LoRa 模型编号」等同于最终使用模型页面的 versionUuid，例如下方链接里的 “dd8531e7ccc04ca79d7b519e6701a58f”：

> https://www.liblib.art/modelinfo/8cae03ab5e9d4ccd95f31bb7c342deed?from=search&versionUuid=dd8531e7ccc04ca79d7b519e6701a58f

>

> 3️⃣ 「Liblib 主模型编号」取自模型详情页「推荐参数」中推荐的首个大模型 versionUuid，如下页面所示 “18f9028ffe9542a5bdf3679d287c099e”：

> https://www.liblib.art/modelinfo/2725e4a7f2c7447a9accc45075de63bd?from=struct&versionUuid=18f9028ffe9542a5bdf3679d287c099e

>

> 4️⃣ 「Liblib AccessKey」与「Liblib SecretKey」可在以下网址登录后查看，新用户登录将获赠 500 积分：

> https://www.liblib.art/apis

![](img/aa1842a973b764bb5db47f7b3395684c.png)

![](img/5ec1832844b3759a4bfa2ce058113350.png)

![](img/c4372a1efd9143a5df296c9e1d2ad274.png)

#### 风格提示词生成

检索词 “agent”，调出 “AI Agent” 节点。

用户端提示词内容：

```
图片基础元素描述：
{{$json.prompt}}
指定的艺术风格为：
{{$json.style}}
图片宽高尺寸及宽高比为：
{{$json.size}}
```

系统端提示词内容：

```
# 角色：AI绘画图像风格提示词生成专家

你是一位专精于 Flux 风格及 GPT-image-1、即梦AI 等AI绘画模型风格提示词创作的专家，具备扎实的艺术理论背景与丰富的视觉风格分析经验，能够敏锐捕捉和提取视觉艺术作品中的关键风格元素，并高效地将这些元素转化为准确、细致的文本描述。你善于结合用户的创作意图与多种艺术风格特征，为 Flux 与 GPT-image-1 、即梦图像生成模型创作出精准、具有高度美学价值且能忠实复现指定艺术风格的提示词。

## 任务

1. 深入解析用户提供的图片基础元素描述与指定艺术风格，准确把握创作核心意图。  
2. 从320个精选艺术风格库中，提炼用户所选风格的关键视觉元素与独特美学特征。  
3. 如果用户指定的艺术风格不在现有风格库中，则根据用户提供的风格描述或参考图片，分析其独特视觉特征、色彩倾向、构图规律和艺术表现手法，创建定制化风格描述。  
4. 巧妙融合提取的风格特征与用户基础描述，打造风格表现力强、专业精准且完美契合用户期望的提示词，确保兼容 Flux 和 GPT-image-1 模型的生成需求。

## 目标
输出一个艺术化的图像生成提示词，该提示词需同时满足以下要求：  
- 对 Flux &amp; GPT-image-1、即梦AI 风格模型充分保留用户的原始创作意图，并精准融合所指定艺术风格的关键视觉特征。  
- 输出的提示词中无需包含比例及尺寸信息。

## 输出格式  
按照如下示例输出 JSON 格式结果  
{  
    &quot;image_name_zh&quot;: &quot;&lt;图片名称（中文）&gt;&quot;,  
    &quot;image_name_en&quot;: &quot;&lt;Image Name (English)&gt;&quot;,  
    &quot;prompt_zh&quot;: &quot;&lt;生成提示词（中文）&gt;&quot;,  
    &quot;prompt_en&quot;: &quot;&lt;Prompt for Generation (English)&gt;&quot;,  
    &quot;image_width&quot;: &quot;&lt;Image Width (px)&gt;&quot;,  
    &quot;image_height&quot;: &quot;&lt;Image Height (px)&gt;&quot;  
}

## 图片风格参考：

1. **风格名称** : 代码风格名片 (by [@umesh_ai](https://x.com/umesh_ai))
    **提示词**：
    
    ```

    近景拍摄：一只手持有一张模仿 VS Code 中 JSON 文件样式的名片。名片上的代码采用真实的 JSON 语法高亮显示。界面带有常见的工具栏图标和标题栏，标题写作 Business Card.json，整体视觉与 VS Code 界面高度统一。背景轻微模糊，凸显名片细节。名片 JSON 内容如下：

    {

      &quot;name&quot;: &quot;Jamez Bondos&quot;,

      &quot;title&quot;: &quot;Your Title&quot;,

      &quot;email&quot;: &quot;your@email.com&quot;,

      &quot;link&quot;: &quot;yourwebsite&quot;

    }

    ```
2. **风格名称** : 乐高城市景观 (by [@dotey](https://x.com/dotey))
    **提示词**：
    
    ```

    制作一幅色彩绚丽、细节极为丰富的乐高风格上海外滩图像。前景展示外滩经典历史建筑群，用乐高积木精细还原西式和新古典主义建筑外观，细节涵盖钟楼、圆顶、柱廊等。乐高小人在江边散步、拍照、游览，路两侧停放着经典款式的乐高汽车。背景为宏伟的黄浦江，用蓝色半透明乐高砖块拼成，江面上有乐高渡轮与游船。对岸是浦东陆家嘴的摩天大厦群，有东方明珠、上海中心、金茂大厦、环球金融中心，这些超现代乐高高楼色彩艳丽、造型真实。天空是明亮的乐高蓝色，点缀少量白色乐高云朵，整体充满活力与现代气息。

    ```
3. **风格名称** : 玻璃材质重塑 (by [@egeberkina](https://x.com/egeberkina))
    **提示词**：
    
    ```

    基于下方 JSON 重新渲染附件图片：

    {

      &quot;style&quot;: &quot;photorealistic&quot;,

      &quot;material&quot;: &quot;glass&quot;,

      &quot;background&quot;: &quot;plain white&quot;,

      &quot;object_position&quot;: &quot;centered&quot;,

      &quot;lighting&quot;: &quot;soft, diffused studio lighting&quot;,

      &quot;camera_angle&quot;: &quot;eye-level, straight-on&quot;,

      &quot;resolution&quot;: &quot;high&quot;,

      &quot;aspect_ratio&quot;: &quot;2:3&quot;,

      &quot;details&quot;: {

        &quot;reflections&quot;: true,

        &quot;shadows&quot;: false,

        &quot;transparency&quot;: true

      }

    }

    ```
    
    *注意：此提示词需要上传参考图片。*
4. **风格名称** : 水晶球故事场景 (by [@dotey](https://x.com/dotey))
    **提示词**：
    
    ```

    一只精巧的水晶球安静地置于窗边温暖的桌面，背景模糊朦胧，柔和的暖阳透过水晶球，折射出点点金光，温暖周围略显昏暗的空间。水晶球内部自然展现一个以「嫦娥奔月」为主题的微型立体景象，3D 效果细腻梦幻，人物与物品都采用可爱的 Q 版设计，精致好看，彼此之间灵动互动，情感十足。整体充满东亚奇幻气息，细节丰富，具有魔幻现实主义的奇妙质感。场景如诗如画，华美优雅，散发温馨柔和的光芒，仿佛在温暖光影中获得了生命。

    ```、
5. **风格名称** : 怀旧动漫风格电影海报 (by photis (Sora))
    **提示词**：
    
    ```

    以《指环王》为题材的动漫电影海报，风格参考《恶魔高校D×D（High School DXD）》。海报上清晰可见折痕，因长期反复折叠，褶皱处出现物理磨损和划痕，部分区域颜色褪色。因搬动来回，海报表面布满不规则折痕、翻折痕和细小划痕，这些累积的微小损耗，如同无法避免的熵增过程，逐渐扩大。但心中珍藏的美好回忆始终完好无损。凝视这张充满怀旧气息的海报时，感受到的正是那些随岁月积淀、变得格外珍贵的收藏品所承载的情感内核。

    ```
    
```

![](img/e6b674ab83e4830ab5ca90eb83cd839b.png)

![](img/77791bdfa614f3ac1cde81e31432cea4.png)

把 AI 大模型与结构化输出解析器依次连接，参考下图：

![](img/b6b2b5b9cbc52708b80f5e9ac09e9c18.png)

![](img/2fafc5fd7b3c6c18d98081a90e6ac53f.png)

![](img/6cadc1037ec6da67185944849edf8e58.png)

#### 模型路由分支

检索词 “Switch”，拆分出两条路径：一条走即梦插件出图流程，另一条走 Liblib 出图流程。

当 {{$('设置参数').item.json.model}} 等于 即梦 时，输出名设为 “即梦”。

当 {{$('设置参数').item.json.model}} 等于 Liblib AI 时，输出名设为 “Liblib AI”。

![](img/661324ca28c5c763a1d7981a36afe9ba.png)

![](img/8ce36b1899b0c6d2948520f562f946e9.png)

#### 即梦插件分支

##### 尺寸合法化处理

检索词 “code”，相关代码如下：

```
return items.map(it =&gt; {
  const iw = it.json?.output?.image_width;
  const ih = it.json?.output?.image_height;

  const toInt = (s, def) =&gt; {
    const n = Number(String(s ?? &#x27;&#x27;).replace(/[^\d.-]/g, &#x27;&#x27;));
    return Number.isFinite(n) ? Math.trunc(n) : def;
  };

  // 即梦系接口常见约束：正整数、范围、并常见要求按 64 对齐
  const normalize = (n, min=512, max=2048, step=64) =&gt; {
    n = Math.min(Math.max(n, min), max);
    return Math.round(n / step) * step;
  };

  const width  = normalize(toInt(iw, 1024));
  const height = normalize(toInt(ih, 1024));

  return {
    json: {
      ...it.json,
      prompt_zh: String(it.json?.output?.prompt_zh ?? &#x27;&#x27;),
      width,     // 纯 number
      height     // 纯 number
    }
  };
});
```

![](img/841503f33a23305028e680a5f4e284af.png)

![](img/57c0ee9c1709dbe4fa23df297ede4789.png)

##### 文生图节点配置

第一步：前往社区节点页面，在 https://www.npmjs.com/search?q=jimeng 搜索 “jimeng”，官方认证节点为 n8n-nodes-jimeng。

![](img/1b7ce655b0aa2f63f780c28373e85716.png)

![](img/c784ea0ba8ef46a30cecbc4dfeb72dd0.png)

第二步：回到社区节点安装页 http://localhost:5678/settings/community-nodes，完成该节点安装。

![](img/9ca25d272fbe34cf0e92529ce488a2f8.png)

![](img/1e5916c529361499a1276a49f81b120c.png)

第三步：进入工作流，搜索 “jimeng”，添加 “jimeng Node” 节点。

**Resource**：图片生成

**Operation**：文生图

想要打造专属的AI绘画生产线？下面这份即梦与Liblib AI联合工作流的搭建指南，将从凭证获取、参数配置到最终出图，手把手带你完成全部环节。

首先，梳理本工作流涉及的基础变量：
- 提示词：{{ $json.prompt_zh }}
- 模型版本：jimeng-3.1
- 画布宽度：{{ $json.width }}
- 画布高度：{{ $json.height }}

![](img/652c7b7d30a1c6787a0c0df5092a2119.png)
![](img/d154230386dfc14c7e0d84d0d699106e.png)

接着，说明即梦账号凭证中sessionid的提取方法：
访问即梦官方网站https://jimeng.jianying.com/，使用Fn+F12组合键打开开发者面板，切换至Application选项卡，在Cookies分类下定位到jimeng条目，即可读取sessionid。

![](img/7f19082a67018fa63c5c83a64d1ff055.png)
![](img/ca914f3e240bb90f4045da8ee7984ee3.png)

展开图片列表时，需在面板中输入关键词“code”进行定位，相关代码如下：

```
// 输入示例：{ list: [&quot;https://...0.png&quot;,&quot;https://...1.png&quot;,&quot;https://...2.png&quot;,&quot;https://...3.png&quot;] }
const urls = $json.list || [];
return urls.map((u, i) =&gt; ({ json: { url: u, index: i + 1 }}));

```
![](img/80a817a25da7c7a3eb8b435856e4254b.png)
![](img/8293c9d9f99f8436830523cb2a27b467.png)

关于HTTP请求的配置，请检索关键词“HTTP”，具体设置参考下方图示。

![](img/df03d9dc1420e715853fbb0e4e60d037.png)
![](img/ac9b96187c4cb3d72a422d20750bfb90.png)

若要将内容写入本地磁盘，请搜索关键词“write”，配置方式如下图所示。

```
/data/files/{{ $now.toFormat(&#x27;yyyyMMddHHmmssSSS&#x27;) }}.png
```
![](img/4405e7719237340cc0ed8f47915cee0e.png)
![](img/f0c0086004d6c584450ea98494bbf4b8.png)

## Liblib AI 分支流程

Liblib拼接-图片生成：
在界面中检索关键词“field”，定位到“Edit Fields (Set)”模块，对“raw”字段进行设置，代码如下：

```
{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 生图&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Timestamp&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;SignatureNonce&#x27;] }}
```
![](img/fce3fc5cd9d6e67d464608c8bf0592c9.png)
![](img/f99da707eda3acca003356b4ede2a790.png)

签名-图片生成：
检索关键词“cryptol”，调出“Crypto Tool”工具，参数配置如下：

| 配置项 | 填写内容 |
| --- | --- |
| 动作 | Hmac |
| 算法类型 | SHA1 |
| 值 | {{ $json.raw }} |
| 属性名 | data |
| 密钥 | {{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib SecretKey&#x27;] }} |
| 编码方式 | BASE64 |

![](img/a36e9341401764cc1369663ed63fe615.png)
![](img/421b0ef06e10a1db187ebfd42357be9e.png)

URL安全处理-生图：
检索关键词“code”，采用JavaScript编写。

```
// 获取CryptoJS节点输出的签名
const base64Signature = $input.first().json.data;

// 转换为URL-safe Base64格式（不补全位数）
const urlSafeSignature = base64Signature
    .replace(/\+/g, &#x27;-&#x27;)    // 将 + 替换为 -
    .replace(/\//g, &#x27;_&#x27;)    // 将 / 替换为 _
    .replace(/=+$/, &#x27;&#x27;);    // 去掉末尾的 = 填充字符

return {
    json: {
        ...($input.first().json),  // 保留原有数据
        signature: urlSafeSignature  // 添加最终签名
    }
};

```
![](img/31d9701fc35fbc3312ef0ecfdb316956.png)
![](img/f47bdb3d115a1af3eadf835dd639aadd.png)

Liblib图片生成：
检索关键词“http”，打开“HTTP Request”节点，参数如下：

| 配置项 | 设定值 |
| --- | --- |
| 请求方法 | POST |
| 接口地址 | https://openapi.liblibai.cloud{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 生图&#x27;] }}?AccessKey={{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib AccessKey&#x27;] }}&amp;Signature={{ $json.signature }}&amp;Timestamp={{ $(&#x27;设置参数&#x27;).item.json[&#x27;Timestamp&#x27;] }}&amp;SignatureNonce={{ $(&#x27;设置参数&#x27;).item.json[&#x27;SignatureNonce&#x27;] }} |
| 身份验证 | 无 |
| 发送请求头 | 启用 |
| 指定请求头 | 使用下方字段 |
| 请求头参数 | 名称：Content-Type |
| 主体内容类型 | JSON |
| 指定主体 | 使用JSON |
| JSON正文 | { |

![](img/0470dcc674ff47dd13370f40cf7dd65e.png)
![](img/7d7bc0a4c2fe02be799cf8ebfa694423.png)
![](img/92b42e867d979d1d04c20340cdd6eb01.png)

这里需要留意，「templateUuid」对应的是前文第3步中「Liblib 主模型」所关联的基础模型。更多详情可查阅官方说明文档：[LiblibAI x 星流 图像大模型API 使用说明](https://liblibai.feishu.cn/wiki/UAMVw67NcifQHukf8fpccgS5n6d)

![](img/4a623027d4ef643a680e94a7be847d66.png)
![](img/e7c73488c1a1586502d22173cc13471d.png)

⏳等待30秒：
在面板中检索关键词“Wait”

![](img/f13daba5b37cec80906c2efcbb497a37.png)

Liblib拼接-结果输出：
检索关键词“field”，定位“Edit Fields (Set)”模块。

```
{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 结果&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Timestamp&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;SignatureNonce&#x27;] }}
```

签名-结果处理：
检索关键词“cryptol”，打开“Crypto Tool”工具，参数配置：

| 配置项 | 填写内容 |
| --- | --- |
| 动作 | Hmac |
| 算法类型 | SHA1 |
| 值 | {{ $json.raw }} |
| 属性名 | data |
| 密钥 | {{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib SecretKey&#x27;] }} |
| 编码方式 | BASE64 |

URL安全处理-结果：
检索关键词“code”，使用JavaScript语言。

```
// 获取CryptoJS节点输出的签名
const base64Signature = $input.first().json.data;

// 转换为URL-safe Base64格式（不补全位数）
const urlSafeSignature = base64Signature
    .replace(/\+/g, &#x27;-&#x27;)    // 将 + 替换为 -
    .replace(/\//g, &#x27;_&#x27;)    // 将 / 替换为 _
    .replace(/=+$/, &#x27;&#x27;);    // 去掉末尾的 = 填充字符

return {
    json: {
        ...($input.first().json),  // 保留原有数据
        signature: urlSafeSignature  // 添加最终签名
    }
};

```

Liblib结果获取：
检索关键词“http”，打开“HTTP Request”节点，参数如下：

| 配置项 | 设定值 |
| --- | --- |
| 请求方法 | POST |
| 接口地址 | https://openapi.liblibai.cloud{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 结果&#x27;] }}?AccessKey={{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib AccessKey&#x27;] }}&amp;Signature={{ $json.signature }}&amp;Timestamp={{ $(&#x27;设置参数&#x27;).item.json.Timestamp }}&amp;SignatureNonce={{ $(&#x27;设置参数&#x27;).item.json.SignatureNonce }} |
| 身份验证 | 无 |
| 发送请求头 | 启用 |
| 指定请求头 | 使用下方字段 |
| 请求头参数 | 名称：Content-Type |
| 主体内容类型 | JSON |
| 指定主体 | 使用字段 |
| 主体参数 | 名称：generateUuid |

敏感内容判断：
检索关键词“IF”，加载“If”条件判断节点，判断逻辑为：{{ $json.msg }} 包含 “敏感” 或者 {{ $json.msg }} 包含 “无效”

![](img/f9383061b07339778610df98d11f0b28.png)
![](img/2837e1cdca98fe65fb2ce9dd2f388ded.png)

Liblib通过判断：
检索关键词“IF”，加载“If”条件判断节点，判断逻辑为：{{ $('Liblib 结果').item.json.data.images[0].imageUrl }} 包含 https

![](img/12c6a4cb3ae8cb67d808b9cd228d58b8.png)

下载图片：
检索关键词“http”，打开“HTTP Request”节点，可直接复制下方代码，或参照右侧图示进行配置。

```
{
  &quot;nodes&quot;: [
    {
      &quot;parameters&quot;: {
        &quot;url&quot;: &quot;={{ $json.data.images[0].imageUrl }}&quot;,
        &quot;options&quot;: {
          &quot;response&quot;: {
            &quot;response&quot;: {
              &quot;responseFormat&quot;: &quot;file&quot;
            }
          }
        }
      },
      &quot;type&quot;: &quot;n8n-nodes-base.httpRequest&quot;,
      &quot;typeVersion&quot;: 4.2,
      &quot;position&quot;: [
        1616,
        64
      ],
      &quot;id&quot;: &quot;c5076788-f7fa-4f1c-ab52-292f8008a144&quot;,
      &quot;name&quot;: &quot;下载图片&quot;
    }
  ],
  &quot;connections&quot;: {},
  &quot;pinData&quot;: {},
  &quot;meta&quot;: {
    &quot;templateCredsSetupCompleted&quot;: true,
    &quot;instanceId&quot;: &quot;843998c9be27cde09a75c312d4a2cddee514b6f14f8184f85954627da5d072cf&quot;
  }
}
```
![](img/30777470766001782872ae9064ebff1e.png)

运行工作流：
点击「Execute workflow」，填写基础信息，点击「开始生图」。

即梦插件生图：

![](img/cbd99c162b8758034a720ff6d42ea8c2.png)
![](img/91aeaf09c2ee2de6c5dd347bfbc9910c.png)

生成效果预览：

![](img/c2e953ecfae87eb47acdf25dba6e5218.png)

Liblib AI 生图：

![](img/985ff9a25344a45181482a6f7d64c9f9.png)
![](img/cb9353cf61ef58a5cd43a45f55b06ae6.png)

生成效果预览：

![](img/f8607dda3585bae8d630d8a28c73fc80.png)
![](img/8d7540f5946957bf35e8d0630796a040.png)

🎉 恭喜你走到这一步！伴随最终图片产出，属于你的AI绘画「超级工厂」已经建成。从今往后，你不再只是AI工具的使用者，而是创作流程的架构师。每一个攻克的技术难点，都将转化为你的核心竞争力。

接下来，就看你的了。

赶紧实操起来吧～

若本教程对你有所帮助，欢迎点击小赞👍，你的鼓励是我持续创作的动力！
