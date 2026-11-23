# 90%的人不会用的AI画图新玩法：N8N + 即梦 / Liblib联动教程来了

> 来源：[https://ucnxt6oajyqe.feishu.cn/docx/Yn09dpto2oU05NxlsDwcNSwvnEg](https://ucnxt6oajyqe.feishu.cn/docx/Yn09dpto2oU05NxlsDwcNSwvnEg)

之前自己搭过「N8N+即梦网页」的工作流，使用起来觉得不那么丝滑……

这次给大家带来了，N8N+即梦插件/liblib生图的“生产线”。

这不仅仅是一次简单的升级。

我们将亲手搭建一个真正的AI绘画“超级工厂”：它拥有一个统一的“总控台”（一个表单），能够调度“即梦”和“Liblib”两条高效的“生产线” 。

只需选择不同的类型，就能收获不同平台、不同风格的精美作品 。

### **一、成品图**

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

### **二、整体实现思路**

实现整个工作流的思路流程图如下：

![](img/11eeca720fb9b816371a3c9f01f72f2f.png)

### **三、工作流概览图**

![](img/78570e5a4ba47d32bc1cc1c1439ee2c7.png)

### **四、实操步骤**

#### 填写作图的基础信息

搜索关键词“form”，找到“On new n8n Form event”。

在「Form Elements」填写基础信息的类目——提示词、平台/模型、图片风格、图片尺寸、透明度。

> 可以直接拷贝如下代码到工作流的画布中。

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

#### 输入表单

搜索关键词“field”，找到“Edit Fields (Set)”。

然后依次将左边的字段，拖到右边的空白栏中。

![](img/0dcde9ddf2914b63280cb6ed1e8d9be7.png)

![](img/8447cd0bd852ab0c29801e409b536e6d.png)

#### 设置参数

搜索关键词“field”，找到“Edit Fields (Set)”。

内容填写如下表：

| 表单字段 | 填写参数 |
| --- | --- |
| prompt | {{ $json.prompt }} |
| size | {{ $json.size }} |
| style | {{ $json.style }} |
| image stytle | **1.风格名称** : 代码风格名片 (by [@umesh_ai](https://x.com/umesh_ai))     **提示词**：              特写镜头：一只手正拿着一张设计成 VS Code 中 JSON 文件外观的名片。名片上的代码以真实的 JSON 语法高亮格式呈现。窗口界面包含典型的工具栏图标和标题栏，标题显示为 Business Card.json，整体风格与 VS Code 界面完全一致。背景略微虚化，突出展示名片内容。     名片上的 JSON 代码如下所示：     {       &quot;name&quot;: &quot;Jamez Bondos&quot;,       &quot;title&quot;: &quot;Your Title&quot;,       &quot;email&quot;: &quot;your@email.com&quot;,       &quot;link&quot;: &quot;yourwebsite&quot;     } |
| model | {{ $(&#x27;图片要求提交&#x27;).item.json[&#x27;平台/模型&#x27;] }} |
| background | {{ $json.background }} |
| Liblib 主模型编号 | 18f9028ffe9542a5bdf3679d287c099e |
| LoRa 模型编号 | dd8531e7ccc04ca79d7b519e6701a58f |
| Lora 模型触发词 | 3D |
| Timestamp | {{ Date.now().toString() }} |
| SignatureNonce | {{ Math.random().toString(36).slice(2) }} |
| Liblib 生图 | /api/generate/webui/text2img |
| Liblib AccessKey | 填写自己的 |
| Liblib SecretKey | 填写自己的 |
| Liblib 结果 | /api/generate/webui/status |
| Liblib 网址 | https://openapi.liblibai.cloud |

![](img/85be3c8616adb10d25f05519f8eacbe7.png)

![](img/ce26b8687c37d2a21b43580561f8b322.png)

> tips：

> 1️⃣「versionUuid」是指网址中“=”号后面的数字和字母的一串字符。

>

> 2️⃣「LoRa 模型编号」是最终使用的模型网页的versionUuid，即下面网页的“dd8531e7ccc04ca79d7b519e6701a58f”

> https://www.liblib.art/modelinfo/8cae03ab5e9d4ccd95f31bb7c342deed?from=search&versionUuid=dd8531e7ccc04ca79d7b519e6701a58f

>

> 3️⃣「Liblib 主模型编号」是该模型页面「推荐参数」里面推荐搭配的第一个大模型的versionUuid。

> 即下面网页的“18f9028ffe9542a5bdf3679d287c099e”。

> https://www.liblib.art/modelinfo/2725e4a7f2c7447a9accc45075de63bd?from=struct&versionUuid=18f9028ffe9542a5bdf3679d287c099e

>

> 4️⃣「Liblib AccessKey」和「Liblib SecretKey」从下面网页登录即可查看到，新用户登录会赠送 500 积分。

> https://www.liblib.art/apis

![](img/aa1842a973b764bb5db47f7b3395684c.png)

![](img/5ec1832844b3759a4bfa2ce058113350.png)

![](img/c4372a1efd9143a5df296c9e1d2ad274.png)

#### 风格图片提示词生成

搜索关键词“agent”，找到“AI Agent”。

用户提示词如下：

```
图片基础元素描述：
{{$json.prompt}}
指定的艺术风格为：
{{$json.style}}
图片宽高尺寸及宽高比为：
{{$json.size}}
```

系统提示词如下：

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
    特写镜头：一只手正拿着一张设计成 VS Code 中 JSON 文件外观的名片。名片上的代码以真实的 JSON 语法高亮格式呈现。窗口界面包含典型的工具栏图标和标题栏，标题显示为 Business Card.json，整体风格与 VS Code 界面完全一致。背景略微虚化，突出展示名片内容。
    名片上的 JSON 代码如下所示：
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
    创建一幅高度精细且色彩鲜艳的乐高版上海外滩景象。前景呈现经典的外滩历史建筑群，用乐高砖块精致还原西式与新古典主义风格的建筑立面，包括钟楼、穹顶、柱廊等细节。乐高小人们正在沿江漫步、拍照、观光，街道两旁停靠着经典样式的乐高汽车。背景是壮观的黄浦江，以蓝色半透明乐高砖拼接，江面上有乐高渡轮和游览船。对岸的浦东陆家嘴高楼林立，包括东方明珠塔、上海中心、金茂大厦和环球金融中心，这些超现代乐高摩天大楼色彩丰富、造型逼真。天空为乐高明亮蓝色，点缀少量白色乐高积木云朵，整体呈现充满活力与现代感的视觉效果。
    ```
3. **风格名称** : 玻璃材质重塑 (by [@egeberkina](https://x.com/egeberkina))
    **提示词**：
    
    ```
    retexture the image attached based on the json below:
    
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
    一枚精致的水晶球静静摆放在窗户旁温暖柔和的桌面上，背景虚化而朦胧，暖色调的阳光轻柔地穿透水晶球，折射出点点金光，温暖地照亮了四周的微暗空间。水晶球内部自然地呈现出一个以 {嫦娥奔月} 为主题的迷你立体世界，细腻精美而梦幻的3D景观，人物与物体皆是可爱的Q版造型，精致而美观，彼此之间充满灵动的情感互动。整体氛围充满了东亚奇幻色彩，细节极为丰富，呈现出魔幻现实主义般的奇妙质感。整个场景如诗如梦，华美而典雅，散发着温馨柔和的光芒，仿佛在温暖的光影中被赋予了生命。
    ```、
5. **风格名称** : 怀旧动漫风格电影海报 (by photis (Sora))
    **提示词**：
    
    ```
    {The Lord of the Rings} 的动漫电影海报，这张动漫海报的风格参考了《恶魔高中DXD（High School DXD）》。
    海报上可以清晰看到折叠的痕迹，因为长时间以来被反复折叠，导致在褶皱处出现了物理性的损伤和擦痕，颜色也在部分区域出现了褪色。
    由于来回搬动，海报表面散布着无规律的折痕、翻折痕迹和细微划痕，这些微小但不断累积的损耗，正如无法逃避的熵增过程一样，渐渐扩展。
    然而，留存在我们心中的美好回忆却始终完整无缺。
    当你凝视这张充满怀旧气息的海报时，所能感受到的，正是那些随着岁月积累、变得无比珍贵的点点收藏物所承载的情感本质。
    ```
    
```

![](img/e6b674ab83e4830ab5ca90eb83cd839b.png)

![](img/77791bdfa614f3ac1cde81e31432cea4.png)

依次连接AI大模型和结构化输出解析器，如下图：

![](img/b6b2b5b9cbc52708b80f5e9ac09e9c18.png)

![](img/2fafc5fd7b3c6c18d98081a90e6ac53f.png)

![](img/6cadc1037ec6da67185944849edf8e58.png)

#### 路由-模型

搜索关键词“Switch”，分出2条支线，分别是即梦插件生图工作流、liblib生图工作流。

{{$('设置参数').item.json.model}}  is equal to  即梦，Output Name“即梦”。

{{$('设置参数').item.json.model}}  is equal to  Liblib AI，Output Name“Liblib AI”。

![](img/661324ca28c5c763a1d7981a36afe9ba.png)

![](img/8ce36b1899b0c6d2948520f562f946e9.png)

#### 即梦插件支线

##### 合法化宽高

搜索关键词“code”，代码如下：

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

##### 文生图

[1️⃣从设置节点跳转到社区节点 h](https://www.npmjs.com/search?q=jimeng)ttps://www.npmjs.com/search?q=jimeng 搜索 “jimeng”，官方认证的节点是这个 n8n-nodes-jimeng。

![](img/1b7ce655b0aa2f63f780c28373e85716.png)

![](img/c784ea0ba8ef46a30cecbc4dfeb72dd0.png)

2️⃣返回到社区安装节点：[http://localhost:5678/sett](http://localhost:5678/settings/community-nodes)ings/community-nodes ，安装好这个节点

![](img/9ca25d272fbe34cf0e92529ce488a2f8.png)

![](img/1e5916c529361499a1276a49f81b120c.png)

3️⃣在工作流中搜索“jimeng”，添加“jimeng Node”节点。

| Resource | 图片生成 |
| --- | --- |
| Operation | 文生图 |
| 提示词 | {{ $json.prompt_zh }} |
| 模型 | jimeng-3.1 |
| width | {{ $json.width }} |
| height | {{ $json.height }} |

![](img/652c7b7d30a1c6787a0c0df5092a2119.png)

![](img/d154230386dfc14c7e0d84d0d699106e.png)

“jimeng Credentials account” 的sessionid获取方式：

登录即梦官网https://jimeng.jianying.com/，Fn+F12快捷键, 在application应用 里面看 cookies 下的 jimeng 的 sessionid。

![](img/7f19082a67018fa63c5c83a64d1ff055.png)

![](img/ca914f3e240bb90f4045da8ee7984ee3.png)

##### 展开图片list

搜索关键词“code”，代码如下：

```
// 输入示例：{ list: [&quot;https://...0.png&quot;,&quot;https://...1.png&quot;,&quot;https://...2.png&quot;,&quot;https://...3.png&quot;] }
const urls = $json.list || [];
return urls.map((u, i) =&gt; ({ json: { url: u, index: i + 1 }}));

```

![](img/80a817a25da7c7a3eb8b435856e4254b.png)

![](img/8293c9d9f99f8436830523cb2a27b467.png)

##### HTTP请求

搜索关键词“HTTP”，配置如下图。

![](img/df03d9dc1420e715853fbb0e4e60d037.png)

![](img/ac9b96187c4cb3d72a422d20750bfb90.png)

##### 写入本地磁盘

搜索关键词“write”，配置如下图。

```
/data/files/{{ $now.toFormat(&#x27;yyyyMMddHHmmssSSS&#x27;) }}.png
```

![](img/4405e7719237340cc0ed8f47915cee0e.png)

![](img/f0c0086004d6c584450ea98494bbf4b8.png)

#### Liblib AI 支线

##### Liblib拼接-生图

搜索关键词“field”，找到“Edit Fields (Set)”。

设置字段“raw”的代码如下：

```
{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 生图&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Timestamp&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;SignatureNonce&#x27;] }}
```

![](img/fce3fc5cd9d6e67d464608c8bf0592c9.png)

![](img/f99da707eda3acca003356b4ede2a790.png)

##### 签名-生图

搜索关键词“cryptol”，找到“Crypto Tool”。

| 参数名称 | 参数设置 |
| --- | --- |
| Action | Hmac |
| Type | SHA1 |
| Value | {{ $json.raw }} |
| Property Name | data |
| Secret | {{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib SecretKey&#x27;] }} |
| Encoding | BASE64 |

![](img/a36e9341401764cc1369663ed63fe615.png)

![](img/421b0ef06e10a1db187ebfd42357be9e.png)

##### URL 安全-生图

搜索关键词“code”，用JavaScript语言。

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

##### Liblib 生图

搜索关键词“http”，找到“HTTP Request”。

| **参数名称** | **参数设置** |
| --- | --- |
| Method | POST |
| URL | https://openapi.liblibai.cloud{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 生图&#x27;] }}?AccessKey={{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib AccessKey&#x27;] }}&amp;Signature={{ $json.signature }}&amp;Timestamp={{ $(&#x27;设置参数&#x27;).item.json[&#x27;Timestamp&#x27;] }}&amp;SignatureNonce={{ $(&#x27;设置参数&#x27;).item.json[&#x27;SignatureNonce&#x27;] }} |
| Authentication | None |
| Send Headers | 打开 |
| Specify Headers | Using Fields Below |
| Header Parameters | Name ：Content-Type |
| Body Content Type | JSON |
| Specify Body | Using JSON |
| JSON | { |

![](img/0470dcc674ff47dd13370f40cf7dd65e.png)

![](img/7d7bc0a4c2fe02be799cf8ebfa694423.png)

![](img/92b42e867d979d1d04c20340cdd6eb01.png)

其中「templateUuid」与上文第3步的「Liblib 主模型」对应的基础模型相关。

可以参考官方文档[LiblibAI x 星流 图像大模型API 使用说明](https://liblibai.feishu.cn/wiki/UAMVw67NcifQHukf8fpccgS5n6d)

![](img/4a623027d4ef643a680e94a7be847d66.png)

![](img/e7c73488c1a1586502d22173cc13471d.png)

##### ⌛️等待30秒

搜索关键词“Wait”

![](img/f13daba5b37cec80906c2efcbb497a37.png)

##### Liblib拼接-结果

搜索关键词“field”，找到“Edit Fields (Set)”。

```
{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 结果&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Timestamp&#x27;] }}&amp;{{ $(&#x27;设置参数&#x27;).item.json[&#x27;SignatureNonce&#x27;] }}
```

##### 签名-结果

搜索关键词“cryptol”，找到“Crypto Tool”。

| 参数名称 | 参数设置 |
| --- | --- |
| Action | Hmac |
| Type | SHA1 |
| Value | {{ $json.raw }} |
| Property Name | data |
| Secret | {{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib SecretKey&#x27;] }} |
| Encoding | BASE64 |

##### URL 安全-结果

搜索关键词“code”，用JavaScript语言。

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

##### Liblib 结果

搜索关键词“http”，找到“HTTP Request”。

| **参数名称** | **参数设置** |
| --- | --- |
| Method | POST |
| URL | https://openapi.liblibai.cloud{{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib 结果&#x27;] }}?AccessKey={{ $(&#x27;设置参数&#x27;).item.json[&#x27;Liblib AccessKey&#x27;] }}&amp;Signature={{ $json.signature }}&amp;Timestamp={{ $(&#x27;设置参数&#x27;).item.json.Timestamp }}&amp;SignatureNonce={{ $(&#x27;设置参数&#x27;).item.json.SignatureNonce }} |
| Authentication | None |
| Send Headers | 打开 |
| Specify Headers | Using Fields Below |
| Header Parameters | Name ：Content-Type |
| Body Content Type | JSON |
| Specify Body | Using Fields Below |
| Body Parameters | Name：generateUuid |

##### 判断-Liblib敏感

搜索关键词“IF”，找到“If”判断。

{{ $json.msg }}   contains   敏感

{{ $json.msg }}   contains   无效

![](img/f9383061b07339778610df98d11f0b28.png)

![](img/2837e1cdca98fe65fb2ce9dd2f388ded.png)

##### 判断-Liblib

搜索关键词“IF”，找到“If”判断。

{{ $('Liblib 结果').item.json.data.images[0].imageUrl }}    contains    https

![](img/12c6a4cb3ae8cb67d808b9cd228d58b8.png)

##### 下载图片

搜索关键词“http”，找到“HTTP Request”。

可直接拷贝左下边的代码，也可按照右下图进行配置。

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

#### 执行工作流

点击「Execute workflow」，填写基础信息，点击「开始生图」。

##### 即梦插件生图

![](img/cbd99c162b8758034a720ff6d42ea8c2.png)

![](img/91aeaf09c2ee2de6c5dd347bfbc9910c.png)

效果图如下：

![](img/c2e953ecfae87eb47acdf25dba6e5218.png)

##### Liblib AI 生图

![](img/985ff9a25344a45181482a6f7d64c9f9.png)

![](img/cb9353cf61ef58a5cd43a45f55b06ae6.png)

效果图如下：

![](img/f8607dda3585bae8d630d8a28c73fc80.png)

![](img/8d7540f5946957bf35e8d0630796a040.png)

🎉 恭喜你看到这里！随着最后一张图片生成，我们的AI绘画『超级工厂』，正式竣工！

从现在起，我们不再只是AI工具的『使用者』，更是自己创作流程的『设计师』。我们亲手解决的每个难题，都已成为宝贵技能。

**现在，轮到你了。**

**赶紧动手试试吧~**

如果这篇教程对你有用，请点个小赞👍哦，你的支持是我更新的最大动力！