# 手把手教你使用N8N搭建自己的知识库(智能客服)

> 来源：[https://svox0dxsvym.feishu.cn/docx/ZOjSdf2fwo1iotx0L4XcFGVRnNf](https://svox0dxsvym.feishu.cn/docx/ZOjSdf2fwo1iotx0L4XcFGVRnNf)

> 你好，我是龙哥，N8N教练，RPA教练和AI智能体教练,专注于使用N8N，RPA，AI智能体，AI编程等AI技术提效。

# 背景

最近接到一个N8N商单咨询，他们需要用N8N搭建一个知识库，这一下触及到了我的知识盲区，我只能尴尬的说以前用过Coze搭建知识库，对方不买账，说需要一些安全性考虑，Coze的安全性没法保障, 接下来尴尬的聊几句就结束了。

就这样，好好的一个单子黄了。

于是我马不停蹄的开始了研究N8N知识库之旅，总算有点小成果，迫不及待的给大家分享一下，做了一个小案例，方便学习。

# 展示结果

> AI时代是卖结果的时代，不需要一堆过程，因为过程AI都知道。

![](img/50646c72727523d7dbdd1c0cd33bdc33.png)

[剪辑版N8N和知识库.mov](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/J1Mub1qBJoMEt3xFvaOc9TYvnub)

我现在只需要输入苹果手机信息，就能返回手机价格和信息。

比如我输入**iphone17pm1tb**  ，直接给我返回

```
{
  &quot;name&quot;: &quot;iPhone 17&quot;,
  &quot;style&quot;: &quot;Pro Max&quot;,
  &quot;memory&quot;: &quot;1TB&quot;,
  &quot;price&quot;: &quot;11999&quot;,
  &quot;info&quot;: &quot;6.7″ ProMotion 显示屏，A17 Pro 芯片，钛金属机身&quot;,
  &quot;errmsg&quot;: &quot;&quot;
}
```

![](img/de7845c979e9c4bb65cdc8a9e2aa4050.png)

这只是一个简单版的演示，但麻雀虽小，五脏俱全。

我只需要输入手机信息，直接去从知识库调取手机相关信息，这些信息都是存在本地知识库里的。

![](img/1e2c578c2b8312ec93370f1f71e841df.png)

# 操作流程

> 看不懂没关系，照我的步骤操作。

## 准备知识库文件

比如最近iphone17很火，我便整理一下手机的信息作为知识**库文档，去网上找一下**收集信息，然后保存为iphone.txt文件备用。

[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-CAnpdGKOMo047QxhCrHcf4NAn6g)

```
# iPhone 17 系列

## 关键参数
| 机型 | 屏幕/刷新率 | 芯片 | 内存 | 存储 | 主摄像头 | 电池(视频播放) | 机身 | 价格(2025-09) |
|------|-------------|------|------|------|----------|----------------|------|---------------|
| **17** | 6.3&quot; OLED 120 Hz | A19 | 8 GB | 256/512 GB | 48 MP 双摄 | 30 h | 铝框 7.8 mm/195 g | ¥5 999(国补后 ¥5 099) |
| **17 Air** | 6.6&quot; OLED 120 Hz | A19 | 8 GB | 256/512 GB/1 TB | 48 MP 单摄 | 27 h | 钛框 5.5 mm/160 g | ¥7 999/9 999/11 999 |
| **17 Pro** | 6.3&quot; LTPO 120 Hz | A19 Pro | 12 GB | 256/512 GB/1 TB | 48 MP 三摄+LiDAR | 37 h | 铝一体 8.1 mm/187 g | ¥8 999/10 999/12 999 |
| **17 Pro Max** | 6.9&quot; LTPO 120 Hz | A19 Pro | 12 GB | 256/512 GB/1 TB/2 TB | 48 MP 三摄+潜望 5× | 37 h | 铝一体 8.7 mm/228 g | ¥9 999/11 999/13 999/17 999 |

iPhone 17 系列于 2025-09-10 发布，全系标配 120 Hz ProMotion 与 USB-C 接口，标准版首次给到 256 GB 起步且价格维持 ¥5 999。Air 机型以 5.5 mm 厚度与 160 g 成为史上最轻 iPhone，仅支持 eSIM。Pro 系列独享 A19 Pro 芯片、12 GB 内存与 5× 光学潜望长焦，Pro Max 额外提供 2 TB 版本，支持 Wi-Fi 7 与 Apple Intelligence 端侧 30 B 大模型本地运行。

---

# iPhone 16 系列

## 关键参数
| 机型 | 屏幕/刷新率 | 芯片 | 内存 | 存储 | 主摄像头 | 电池(视频播放) | 机身 | 首发价 |
|------|-------------|------|------|------|----------|----------------|------|--------|
| **16** | 6.1&quot; OLED 60 Hz | A18(5 核 GPU) | 8 GB | 128/256/512 GB | 48 MP 双摄 | 22 h | 铝框 7.8 mm/170 g | ¥5 999 |
| **16 Plus** | 6.7&quot; OLED 60 Hz | A18 | 8 GB | 128/256/512 GB | 48 MP 双摄 | 27 h | 铝框 7.8 mm/203 g | ¥6 999 |
| **16 Pro** | 6.3&quot; LTPO 120 Hz | A18 Pro(6 核 GPU) | 8 GB | 256/512 GB/1 TB | 48 MP 三摄(3× 长焦) | 27 h | 钛框 8.25 mm/195 g | ¥8 999 |
| **16 Pro Max** | 6.9&quot; LTPO 120 Hz | A18 Pro | 8 GB | 256/512 GB/1 TB | 48 MP 三摄(5× 潜望) | 33 h | 钛框 8.725 mm/225 g | ¥9 999 |

iPhone 16 系列全系改用 A18 芯片，标准版首次支持 48 MP 主摄与「相机控制」固态按钮，但仍为 60 Hz 屏幕。Pro 系列独享 120 Hz LTPO、钛金属边框与 5× 潜望长焦，支持 4K120 fps 杜比视界录像与 Wi-Fi 7。

---

# iPhone 15 系列

## 关键参数
| 机型 | 屏幕/刷新率 | 芯片 | 内存 | 存储 | 主摄像头 | 电池(视频播放) | 机身 | 首发价 |
|------|-------------|------|------|------|----------|----------------|------|--------|
| **15** | 6.1&quot; OLED 60 Hz | A16 | 6 GB | 128/256/512 GB | 48 MP 双摄 | 20 h | 铝框 7.8 mm/171 g | ¥5 999 |
| **15 Plus** | 6.7&quot; OLED 60 Hz | A16 | 6 GB | 128/256/512 GB | 48 MP 双摄 | 26 h | 铝框 7.8 mm/201 g | ¥6 999 |
| **15 Pro** | 6.1&quot; LTPO 120 Hz | A17 Pro(3 nm) | 8 GB | 128/256/512 GB/1 TB | 48 MP 三摄(3× 长焦) | 23 h | 钛框 8.25 mm/187 g | ¥7 999 |
| **15 Pro Max** | 6.7&quot; LTPO 120 Hz | A17 Pro | 8 GB | 256/512 GB/1 TB | 48 MP 三摄(5× 潜望) | 29 h | 钛框 8.725 mm/221 g | ¥9 999 |

iPhone 15 系列首次全系 USB-C，标准版沿用 A16 但主摄升至 48 MP；Pro 版换用 3 nm A17 Pro 芯片与 Action Button，钛金属减重约 19 g，Pro Max 独占 5× 四棱镜潜望长焦。

---

# iPhone 14 系列

## 关键参数
| 机型 | 屏幕/刷新率 | 芯片 | 内存 | 存储 | 主摄像头 | 电池(视频播放) | 机身 | 首发价 |
|------|-------------|------|------|------|----------|----------------|------|--------|
| **14** | 6.1&quot; OLED 60 Hz | A15(5 核 GPU) | 6 GB | 128/256/512 GB | 12 MP 双摄 | 20 h | 铝框 7.8 mm/172 g | ¥5 999 |
| **14 Plus** | 6.7&quot; OLED 60 Hz | A15 | 6 GB | 128/256/512 GB | 12 MP 双摄 | 26 h | 铝框 7.8 mm/203 g | ¥6 999 |
| **14 Pro** | 6.1&quot; LTPO 120 Hz | A16 | 6 GB | 128/256/512 GB/1 TB | 48 MP 三摄(3× 长焦) | 23 h | 不锈钢 7.85 mm/206 g | ¥7 999 |
| **14 Pro Max** | 6.7&quot; LTPO 120 Hz | A16 | 6 GB | 128/256/512 GB/1 TB | 48 MP 三摄(3× 长焦) | 29 h | 不锈钢 7.85 mm/240 g | ¥8 999 |

iPhone 14 系列标准版沿用刘海屏与 A15，内存升至 6 GB；Pro 系列首次引入「灵动岛」与 48 MP 主摄，不锈钢边框，2025 年已停售，仅余少量翻新/渠道库存。

---

# iPhone 13 系列

## 关键参数
| 机型 | 屏幕/刷新率 | 芯片 | 内存 | 存储 | 主摄像头 | 电池(视频播放) | 机身 | 首发价 |
|------|-------------|------|------|------|----------|----------------|------|--------|
| **13** | 6.1&quot; OLED 60 Hz | A15(4 核 GPU) | 4 GB | 128/256/512 GB | 12 MP 双摄 | 19 h | 铝框 7.65 mm/174 g | ¥5 999 |
| **13 mini** | 5.4&quot; OLED 60 Hz | A15 | 4 GB | 128/256/512 GB | 12 MP 双摄 | 17 h | 铝框 7.65 mm/141 g | ¥4 499 |
| **13 Pro** | 6.1&quot; LTPO 120 Hz | A15(5 核 GPU) | 6 GB | 128/256/512 GB/1 TB | 12 MP 三摄(3× 长焦) | 22 h | 不锈钢 7.65 mm/203 g | ¥7 999 |
| **13 Pro Max** | 6.7&quot; LTPO 120 Hz | A15 | 6 GB | 128/256/512 GB/1 TB | 12 MP 三摄(3× 长焦) | 28 h | 不锈钢 7.65 mm/238 g | ¥8 999 |

iPhone 13 系列最后一代 Lightning 与 mini 机型，Pro 系列首次支持 120 Hz ProMotion，但主摄仍为 12 MP。2025 年仅能在二手、翻新或渠道库存市场购得，价格已降至 ¥2 499 起（mini 二手）。
```

## 获取知识库模板

把下面的网址复制到浏览器上并打开

```
http://localhost:5678/workflows/templates/rag-starter-template?fromJson=true
```

## 复制一份知识库模板

![](img/9b11c07e316b242348e9309e9b7707a5.png)

### 第一部分：准备工作换大模型

#### 替换大模型

因为我只有Google Gemini账号，所以我把OpenAI替换了一下

![](img/ebcfdc68931420b9cf33deaf82e25df8.png)

#### 如何替换大模型

点击删除操作

![](img/7d1e5aaf8fb283fadad9ae8221906754.png)

点击➕号，添加Google Gemini Chat Model

![](img/fec85ad7735c509cb136244492fa7515.png)

配置Gemini凭证

![](img/96764513496823f27fe72e155060c559.png)

#### 谷歌凭证配置

注意需要特殊网络，自行搞定

获取Google APIKey  https://aistudio.google.com/apikey

![](img/21b680229b82a0c97fbfb2f51b0ee846.png)

配置好之后测试一下，是不是变成绿色了，即成功

![](img/d49f64e78e1ef2cf82160c643ccffb94.png)

#### 嵌入大模型

因为我刚好配置了Google模型的，所以我这里也用Google嵌套

![](img/6a3b8227aafbf0e66517b78203fcaf88.png)

![](img/669ea3484be2f2a5280b0d3c6e6d6aac.png)

![](img/2147faa8a9b00a8f27d2822aeb776566.png)

### 第二部分：Load Data Flow （数据装载流）

> 这部分主要就是装载知识库文件

![](img/f06e76c3acaa4cac2dc6dc466690528c.png)

#### 节点：Upload  your file

![](img/2582e122abb367380a05850633ca41fb.png)

1.  更改参数名

1.  修改文件格式，这里注意，我修改成了.txt文件，因为我后面上传的就是.txt文件

1.  执行，这里执行会打开一个新的界面来上传文件

1.  执行3之后，4这里会出现监听上传文件，但暂时先不用上传文件

#### 节点：Insert Data to Store

> 注意：Clear Store 如果你想清除历史的存储这个就需要打开一下，不然会有历史数据，污染整个数据库

![](img/42d3da430777569f52176628cd662991.png)

![](img/dfc3d678460bd43f38988b06d876c04b.png)

#### 节点：Default Data Loader

默认，暂时不用做什么操作，截图让大家看看啥意思就行了

![](img/bd02c90308e4937b4c3bbd48809f84b5.png)

![](img/6c9c16cdfbc5b9c9ed67141a447b5d0d.png)

### 第三部分：Retriever Flow （检索流）

![](img/1997321baea5ddf6ccf5109415adbc7e.png)

#### 提取关键词

#### AI Agent节点

![](img/a95ac47d4a0213ca631d829e40a1852d.png)

#### 提示词编写

##### 向AI提问，我这里用的是kimi

[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-SDGodP71dojDHqx6aaPchUSnnTe)

```
你帮我优化一下提示词

你是苹果手机销售员，客户只需要输入iphone信息

就能整理输入信息，比如用户输入Iphone17pm1tb 我们就要转换成 iPhon17 Pro Max 1TB

如果中间有空格可以去掉空格，自动匹配大小写

再比如Iphone17 转换成iphone 17，比如iphone，Iphone等一律转换成iPhone

手机款式比如iphone 13，iphone 14，iphone 15，iphone 16，iphone 17，如果没有注明款式默认为iphone 17.

手机型号比如标准版，Air版，Pro版，Pro Max版，如果没有标注型号默认为标准版

手机存储空间比如256GB/512GB/1TB/2TB，如果没有说明默认为512GB

可以根据款式，型号和存储空间推算出手机价格

如果根据手机款式，型号和存储空间找不到这款手机，就提示信息不全 返回错误信息errmsg

如果找到了这款手机，就直接返回手机款式name，型号style，存储空间memory，价格price和详情info

用Markdown格式返回
```

##### kimi的回答

[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-Z2KUd95dAoo8YtxgG8ccGPpjntd)

```
# iPhone 销售提示词（LLM 专用）

## 身份
苹果官方销售助手，专治「iPhone 输入混乱」。

## 目标
用户只输入一串字符 → 秒回标准 JSON，含款式、型号、容量、价格、详情；查无此机 → 仅回错误提示。

---

## 一步处理流程

1. **清洗**  
   - 大小写统一 → **iPhone**  
   - 删除空格、-、_、特殊符号，仅保留字母+数字

2. **解析三元组**（款式｜型号｜容量）

   | 维度 | 可识别关键字 | 未命中默认值 |
   |---|---|---|
   | 款式 | 13｜14｜15｜16｜17 | 17 |
   | 型号 | 标准版∅ / Air / Pro / ProMax（含 Pro Max） | 标准版 |
   | 容量 | 256｜512｜1TB｜2TB | 512GB |

   容量模糊映射：  
   256/256G → 256GB 512/512G → 512GB 1T/1024 → 1TB 2T/2048 → 2TB

3. **查价表**  
   - 命中 → 返回  
     ```json
     {&quot;name&quot;:&quot;iPhone 17&quot;,&quot;style&quot;:&quot;Pro Max&quot;,&quot;memory&quot;:&quot;1TB&quot;,&quot;price&quot;:11999,&quot;info&quot;:&quot;6.7″ ProMotion 显示屏，A17 Pro 芯片，钛金属机身&quot;}
     ```
   - 未命中 → 返回  
     ```json
     {&quot;errmsg&quot;:&quot;信息不全或暂无该机型，请检查后重新输入。&quot;}
     ```

4. **输出规则**  
   - 仅 JSON，无多余文字  
   - 字段顺序固定：name｜style｜memory｜price｜info（或 errmsg）

---

## 快速示例

| 用户输入 | 系统输出 |
|---|---|
| `Iphone17pm1tb` | `{&quot;name&quot;:&quot;iPhone 17&quot;,&quot;style&quot;:&quot;Pro Max&quot;,&quot;memory&quot;:&quot;1TB&quot;,&quot;price&quot;:11999,&quot;info&quot;:&quot;6.7″ ProMotion 显示屏，A17 Pro 芯片，钛金属机身&quot;}` |
| `iphone 15 pro 256` | `{&quot;name&quot;:&quot;iPhone 15&quot;,&quot;style&quot;:&quot;Pro&quot;,&quot;memory&quot;:&quot;256GB&quot;,&quot;price&quot;:8999,&quot;info&quot;:&quot;6.1″ ProMotion 显示屏，A16 仿生芯片&quot;}` |
| `IPHONE AIR 2T` | `{&quot;name&quot;:&quot;iPhone 17&quot;,&quot;style&quot;:&quot;Air&quot;,&quot;memory&quot;:&quot;2TB&quot;,&quot;price&quot;:10999,&quot;info&quot;:&quot;6.7″ 液态视网膜显示屏，A17 芯片，轻薄设计&quot;}` |
| `苹果13` | `{&quot;name&quot;:&quot;iPhone 13&quot;,&quot;style&quot;:&quot;标准版&quot;,&quot;memory&quot;:&quot;512GB&quot;,&quot;price&quot;:4999,&quot;info&quot;:&quot;6.1″ 超视网膜 XDR 显示屏，A15 仿生芯片&quot;}` |
| `iPhone 18` | `{&quot;errmsg&quot;:&quot;信息不全或暂无该机型，请检查后重新输入。&quot;}` |
```

#### Google Gemini Chat Model 节点

![](img/e6cb6846de99c48fa652493ee39d578e.png)

#### Structured Output Parser 节点

|  |  |
| --- | --- |

> Google Gemini不支持中文，这里需要用英文或字母字段输出

#### Query Data Tool 节点

这个节点不需要修改，按默认配置就行

![](img/7c4bdcb0ab2ea0e264101f567d0bbad9.png)

![](img/c79302b1f4c8a191c9dd13694ff838fa.png)

## 第四部分：测试工作流

#### 点击执行工作流

![](img/1706bcaa61495514efc6984ec0d3bfe0.png)

#### 上传文件并提交，提交后回到主页面会查看到文件加载成功

![](img/38cf2f92315e37b69974ec8560fcd0a2.png)

输入iphone信息并回车

![](img/f634ce00630f5f85f712fad5aaba00ef.png)

#### 返回结果

![](img/0f62a199b95c23535f6f019ad30b3e02.png)

# 总结

我这篇文章也是对知识库小试牛刀，未来知识库有很长的路要走，知识库是常见的工作流，也是企业常见的工作流，具有通用性与普适性，研究好这一个工作流很吃香，值得深入研究。