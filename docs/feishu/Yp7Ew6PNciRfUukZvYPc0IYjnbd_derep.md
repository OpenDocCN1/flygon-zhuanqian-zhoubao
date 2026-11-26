# N8N×Sora自动视频线，YouTube躺赚实操指南

笔者长期深耕N8N、RPA与AI智能体领域，致力于将AI技术转化为实际生产力，线下已主持数十场实操培训。

初次接触N8N的朋友，可先参考新手入门指南，已有上万人通过该教程快速上手。

开通YouTube合作伙伴计划（YPP）后，播放量即可转化为收益。顶尖创作者月入数万美元，换算成人民币可达六位数，机会非常诱人。

本文将手把手拆解一套基于N8N的自动化流程：利用Sora生成爆款短视频，直接发布到YouTube并变现。每天只需让工作流运行，一个人即可管理多个频道，全程无需人工干预，是不是非常心动？

## 成片示例

![](img/3b36214757b2180ddf437a5b3be7b3b7.png)

[观看示例视频](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MTvgbq1D6oeqBaxgcDUcdBTDnub)

## 自动化流程架构

![](img/4abcd0433cac8519694c2863abeca008.png)

# 环境准备

### 1. YouTube账号凭据

[手把手教你用N8N制作Sora视频并上传Youtube工作流实现躺赚](https://ai.feishu.cn/wiki/Yp7Ew6PNciRfUukZvYPc0IYjnbd#share-UUBnd2LmZoxpZGxgSOfcSDQNn9c)

### 2. KIE平台账号

#### 注册

https://kie.ai/zh-CN

KIE平台整合了视频、图像、音乐等多种模型，掌握其一足以应付大部分需求，未来也会经常用到。

![](img/87111908130434fec0c37fba9245e643.png)

#### 充值

务必完成充值，否则无法正常使用。

![](img/40384914a6db20a329fb0175daefd214.png)

#### 获取API密钥

拿到API Key后妥善保存，后续步骤会用到。

![](img/4e22e1807c5e258c1f68a0ac7ae3dc65.png)

# 工作流节点拆解

### 节点一：手动启动

| 在右侧节点搜索框输入：**manual Trigger**，回车即可添加该节点 |

| --- |

### 节点二：临时变量设置

| 在右侧节点搜索框输入：**edit fields**，回车添加此节点 | ![](img/0a994109a8127d8faa7e6f7373171010.png) | 系统提示词(sys_prompt)配置 |

| --- | --- | --- |

### 节点三：AI提示词生成

| 在右侧节点搜索框输入：**HTTP Request**，回车获得该节点 | 确保SOP逻辑顺畅衔接 | ``` {   &amp;quot;model&amp;quot;: &amp;quot;claude-opus-4-1-20250805&amp;quot;,   &amp;quot;messages&amp;quot;: [     {       &amp;quot;role&amp;quot;: &amp;quot;system&amp;quot;,       &amp;quot;content&amp;quot;: {{ $json.sys_prompt.toJsonString() }}     },     {       &amp;quot;role&amp;quot;: &amp;quot;user&amp;quot;,       &amp;quot;content&amp;quot;: {{ $json.info_content.toJsonString() }}     }   ] }  ``` |
| --- | --- | --- |

### 节点四：AI回复解析

| 在右侧节点搜索框输入：**Code**，回车添加此节点 | | ``` import json  for item in _input.all():     # 解析data字段中的JSON     response_data = json.loads(item.json[&amp;quot;data&amp;quot;])     content = response_data[&amp;quot;choices&amp;quot;][0][&amp;quot;message&amp;quot;][&amp;quot;content&amp;quot;]          # 提取JSON部分     json_str = content.replace(&amp;quot;``````&amp;quot;, &amp;quot;&amp;quot;).strip()     data = json.loads(json_str)          # 添加字段     item.json[&amp;quot;prompt&amp;quot;] = data.get(&amp;quot;prompt&amp;quot;, &amp;quot;&amp;quot;)     item.json[&amp;quot;title&amp;quot;] = data.get(&amp;quot;title&amp;quot;, &amp;quot;&amp;quot;)     item.json[&amp;quot;content&amp;quot;] = data.get(&amp;quot;content&amp;quot;, &amp;quot;&amp;quot;)     item.json[&amp;quot;tags&amp;quot;] = data.get(&amp;quot;tags&amp;quot;, &amp;quot;&amp;quot;)  return _input.all() ``` |
| --- | --- | --- |

### 节点五：Sora视频生成

| 在右侧节点搜索框输入：**HTTP Request**，回车添加该节点 | 接口详情参考：[手把手教你用N8N制作Sora视频并上传Youtube工作流实现躺赚](https://ai.feishu.cn/wiki/Yp7Ew6PNciRfUukZvYPc0IYjnbd#share-DEnrdP7W4ogIluxJ0ENczneenDd) | 对接文生视频接口 |

| --- | --- | --- |

> 提示：先完成各项参数配置，最后再把cURL内容导入到HTTP Request节点的import cURL中。

### 节点六：长时间等待

| 在右侧节点搜索框输入：**wait**，回车添加此节点 | ![](img/8c143c93299c91b1483e2ac33fdc96cb.png) | |

| --- | --- | --- |

### 节点七：任务状态查询

| 在右侧节点搜索框输入：**HTTP Request**，回车添加该节点 | | 拉取任务状态详情 |

| --- | --- | --- |

> 提示：参数就绪后，再把cURL内容导入HTTP Request节点的import cURL中。

### 节点八：短暂停顿

| 在右侧节点搜索框输入：**wait**，回车添加此节点 | ![](img/c407f581fb706ab4fed0ccbc37c0782e.png) | |

| --- | --- | --- |

### 节点九：状态分支判断

| 在右侧节点搜索框输入：**if**，回车添加此节点 | ![](img/5062eb7b1823b88de5b4b37a184a9b99.png) | |

| --- | --- | --- |

### 节点十：结果数据解析

| 在右侧节点搜索框输入：**code**，回车添加此节点，语言选择Python，提取上一步返回的视频下载链接 | | ``` import json  for item in _input.all():     # 提取resultUrls     result_json = json.loads(item.json[&amp;quot;data&amp;quot;][&amp;quot;resultJson&amp;quot;])     item.json[&amp;quot;resultUrls&amp;quot;] = result_json.get(&amp;quot;resultUrls&amp;quot;, [])  return _input.all() ``` |
| --- | --- | --- |

### 节点十一：飞书多维表格写入

| 在右侧节点搜索框输入：feishu>多维表格 新增记录，回车添加此节点 | ![](img/16f6923be8543cb51ac0693a9808c266.png) | ``` {&amp;quot;fields&amp;quot;:{   &amp;quot;视频链接&amp;quot;: {{ $json.resultUrls[0].toJsonString() }} }}  ``` |

| --- | --- | --- |

### 节点十二：视频文件下载

| 在右侧节点搜索框输入：**manual Trigger**，回车添加此节点 | ![](img/281319b6ac8dea4ae8a6d3a90a4b9f6b.png) | |

| --- | --- | --- |

### 节点十三：上传到YouTube

| 在右侧节点搜索框输入：Youtube > upload a video，回车添加此节点 | YouTube凭证配置教程见原文：[手把手教你用N8N制作Sora视频并上传Youtube工作流实现躺赚](https://ai.feishu.cn/wiki/Yp7Ew6PNciRfUukZvYPc0IYjnbd#share-RmH9dVnV5oA5ZwxIwfzcio5snAh) | 凭证配置完成后，即可开始发布。 |

| --- | --- | --- |

# 进阶配置

## 接入问问API

除问问API外，也可接入其他大模型，此处演示通过中转站对接Claude。

登录 [问问API平台](https://breakout.wenwen-ai.com/register?aff=eIjc)

### 添加令牌

从此处获取Key

![](img/e4b0546afd9f591cbd4c0ff7ca5c854f.png)

### 获取import cURL信息

打开API调试平台 https://breakoutapi.apifox.cn/343683300e0

![](img/9e55a8b694e258327584ee44d1353189.png)

> 将完整cURL代码导入到HTTP Request节点，点击Import cURL按钮。

[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-Pbn2dzAehot3vuxc6iMcBJIAnPd)

```
curl --location --request POST &#x27;https://breakout.wenwen-ai.com/v1/chat/completions&#x27; \
--header &#x27;Authorization: Bearer {YOUR_API_KEY}&#x27; \
--header &#x27;Content-Type: application/json&#x27; \
--data-raw &#x27;{
    &quot;model&quot;: &quot;claude-opus-4-1-20250805&quot;,
    &quot;messages&quot;: [
        {
            &quot;role&quot;: &quot;system&quot;,
            &quot;content&quot;: &quot;这里填系统提示词.&quot;
        },
        {
            &quot;role&quot;: &quot;user&quot;,
            &quot;content&quot;: &quot;这里填用户提示词&quot;
        }
    ]
}&#x27;
```

## YouTube凭证配置（重难点）

整个过程依赖特殊网络环境。

参考官方文档配置YouTube凭证：

https://docs.n8ncn.io/integrations/builtin/credentials/google/

![](img/ac1604cb66d5380b612ac4af8db1fc4a.png)

![](img/33ce957cda166661f246e742a8430fe2.png)

直接输入：我想接入YouTube凭据，怎么操作

![](img/8bafb2186b23e590fa95fe04909b784d.png)

![](img/9ec4128b81a96416bd5313cdf2069bd5.png)

> 步骤已经写得很清楚，照着做就行。下面我亲自演示一遍。

### 登录Google Cloud Console，新建或选用项目

[OAuth单服务]

![](img/25c134c21235d1e6f7ef990d8c094ea0.png)

![](img/6a91b9ecf9ecbf773104c88878a6c080.png)

切换至新建的项目

![](img/ed6e21486b2adb540687e26949d8c552.png)

### 在左侧菜单进入 APIs & Services → Library，搜索并启用：

1. YouTube Data API v3（YouTube节点必需）[启用 API; 论坛示例]

![](img/7ce15c5df36911be46f55b6644b6fe19.png)

![](img/0ea1855386b9f58f6f32fc6bce107936.png)

### 启用YouTube Data API v3服务

![](img/31d59565aaa40512f9449a80b80c5291.png)

### 配置OAuth信息

在 **APIs & Services → OAuth consent screen** 配置 OAuth 同意屏幕（应用名称、用户类型、测试用户等）。[OAuth单服务]

![](img/c562bfd56a085ec045454d65faf88977.png)

![](img/8907925a9d122425b5a734b2210a6ce5.png)

![](img/b4e3af71e2d423e341ca782a111fda17.png)

![](img/053a9b472c60733cf905210e549dcc5d.png)

![](img/222db840f96807888443246b763174d9.png)

![](img/83ec1a16275e8a8bb559b4e5c1178be9.png)

### 创建OAuth客户端

在 **APIs & Services → Credentials** 中创建 OAuth 客户端：[创建 OAuth 客户端]

![](img/031f8ed0e342a8e42515264ab8fa48b3.png)

![](img/f0f96adb9df17646160bfae751f14df5.png)

![](img/4b64ccb963500a25730e05de20b24017.png)

![](img/1723681a74d14b5fd4c1370be6a25f6e.png)

### 获取 Client ID 与 Client Secret

![](img/f2c0d6d44204f5ceb35e55ed16d0c39f.png)

##### 将客户端 ID 和密钥填入 N8N YouTube 凭证

![](img/ef99f70b2049e5aa99c48ee6136cfb3a.png)

##### 用 Google 账号链接 n8n

返回 n8n 的凭据管理页面，点击“使用 Google 登录 / 关联账户”按钮[** 按钮，按提示登录**](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-generic/#finish-your-n8n-credential)，按照提示完成登录，并同意开通 YouTube 相关权限。授权成功后，凭据状态会变为“已连接”，并出现绿色对勾。[完成 n8n 凭据]

![](img/e5afbe07533df99cc13cd552365c9207.png)

![](img/c8c3e88c0d10c0f37dee85410ac0ffc0.png)

必须先发布该应用，才能正常使用。

![](img/fee9c32447678bf3938afab498e2a110.png)

![](img/ed0f7e43fe3ae8bd9f2c9b3654b8e1f9.png)

##### 二次校验确认

![](img/30a85779239f101607c6dbce6513d8a4.png)

操作过程中如果弹出风险提示，直接忽略即可，继续往下走直到到达这一步。

![](img/e78f0cc73ab14f4d91e07a2cc04007a3.png)

![](img/a53e86550a2e05b55ba585d2f35a0f70.png)

##### 凭据连接完成

![](img/aad0e56708714d87c8e571903d0d6ab2.png)

连接已成功建立，YouTube 凭据的完整配置现已结束，接下来就可以开始使用了。

# 后续：

1.  借助多维表格，参照爆款视频进行批量内容生产，进一步减少人工干预

1.  启用多个 YouTube 频道，构建矩阵式收益模式

期待你的好消息，欢迎点赞支持
