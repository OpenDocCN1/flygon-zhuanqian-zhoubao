# 手把手教你用N8N制作Sora视频并上传Youtube工作流实现躺赚

> 来源：[https://ai.feishu.cn/docx/DIE5dE5wdoajDlxnjaVcXaMSntd](https://ai.feishu.cn/docx/DIE5dE5wdoajDlxnjaVcXaMSntd)

> 你好，我是龙哥，N8N教练，RPA教练和AI智能体教练,专注于使用N8N，RPA，AI智能体，AI编程等AI技术提效，在线下做过几十场AI提效技术实操培训。

>

> 如果你是第一次接触N8N，可以先看看我写的N8[N8N扫盲，老司机手把手带你入门N8N](https://svox0dxsvym.feishu.cn/wiki/JhLYwtsj2iCYQskHf15c6tuYnmh?from=from_copylink)入门贴，已经带领了上万人学习了N8N

众所周知在Youtube上开通了YPP就可以实现赚取流量收益，牛逼的同学搞一个月就是万刀收入，和我们汇率一换算可能就是6位数，这个真的太香了。

今天手把手教大家用N8N来创作Sora视频并发布到Youtube工作流中赚钱，每天只需要用N8N工作流制作爆款视频发布到Youtube上就行了，一个人能开通几十个账号，而且全程无需人工操作，是不是特别香。

# 效果展示

![](img/3b36214757b2180ddf437a5b3be7b3b7.png)

[成品_N8N生成Sora视频并上传到Youtube上.MOV](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MTvgbq1D6oeqBaxgcDUcdBTDnub)

# 工作流展示

![](img/4abcd0433cac8519694c2863abeca008.png)

# 准备工作

### 准备Youtube凭证

[手把手教你用N8N制作Sora视频并上传Youtube工作流实现躺赚](https://ai.feishu.cn/wiki/Yp7Ew6PNciRfUukZvYPc0IYjnbd#share-UUBnd2LmZoxpZGxgSOfcSDQNn9c)

### KIE账号

#### 注册

https://kie.ai/zh-CN

KIE平台目前比较好用的的视频，图像，音乐模型平台，用好一个就够了，后续会经常用到。

![](img/87111908130434fec0c37fba9245e643.png)

#### 充值

注意必须充值，否则无法使用

![](img/40384914a6db20a329fb0175daefd214.png)

#### 获取APIKEY

获取API Key备用

![](img/4e22e1807c5e258c1f68a0ac7ae3dc65.png)

# 流程拆解

### 节点一：

| 点击右边搜索框输入：**manual Trigger**，点击回车获得这个节点 |
| --- |

### 节点二：添加临时变量节点

| 点击右边搜索框输入：**edit fields**，点击回车获得这个节点 | ![](img/0a994109a8127d8faa7e6f7373171010.png) | sys_prompt提示词 |
| --- | --- | --- |

### 节点三：接入AI大模型生成提示词提示词

| 点击右边搜索框输入：**HTTP Request**，点击回车获得这个节点 | **为了不影响SOP逻辑连贯性：** | ``` {   &amp;quot;model&amp;quot;: &amp;quot;claude-opus-4-1-20250805&amp;quot;,   &amp;quot;messages&amp;quot;: [     {       &amp;quot;role&amp;quot;: &amp;quot;system&amp;quot;,       &amp;quot;content&amp;quot;: {{ $json.sys_prompt.toJsonString() }}     },     {       &amp;quot;role&amp;quot;: &amp;quot;user&amp;quot;,       &amp;quot;content&amp;quot;: {{ $json.info_content.toJsonString() }}     }   ] }  ``` |
| --- | --- | --- |

### 节点四：解析AI响应结果

| 点击右边搜索框输入：**Code**，点击回车获得这个节点, |  | ``` import json  for item in _input.all():     # 解析data字段中的JSON     response_data = json.loads(item.json[&amp;quot;data&amp;quot;])     content = response_data[&amp;quot;choices&amp;quot;][0][&amp;quot;message&amp;quot;][&amp;quot;content&amp;quot;]          # 提取JSON部分     json_str = content.replace(&amp;quot;```json&amp;quot;, &amp;quot;&amp;quot;).replace(&amp;quot;```&amp;quot;, &amp;quot;&amp;quot;).strip()     data = json.loads(json_str)          # 添加字段     item.json[&amp;quot;prompt&amp;quot;] = data.get(&amp;quot;prompt&amp;quot;, &amp;quot;&amp;quot;)     item.json[&amp;quot;title&amp;quot;] = data.get(&amp;quot;title&amp;quot;, &amp;quot;&amp;quot;)     item.json[&amp;quot;content&amp;quot;] = data.get(&amp;quot;content&amp;quot;, &amp;quot;&amp;quot;)     item.json[&amp;quot;tags&amp;quot;] = data.get(&amp;quot;tags&amp;quot;, &amp;quot;&amp;quot;)  return _input.all() ``` |
| --- | --- | --- |

### 节点五：生成Sora视频

| 点击右边搜索框输入：**HTTP Request**，点击回车获得这个节点 | 详情移步：[手把手教你用N8N制作Sora视频并上传Youtube工作流实现躺赚](https://ai.feishu.cn/wiki/Yp7Ew6PNciRfUukZvYPc0IYjnbd#share-DEnrdP7W4ogIluxJ0ENczneenDd) | 接入文生视频API |
| --- | --- | --- |

> tips：先把上面各种参数配置好，最后在复制cURL内容到HTTP Request的 import cURL中

### 节点六：长等待

| 点击右边搜索框输入：**wait**，点击回车获得这个节点， | ![](img/8c143c93299c91b1483e2ac33fdc96cb.png) |  |
| --- | --- | --- |

### 节点七：查询任务状态

| 点击右边搜索框输入：**HTTP Request**，点击回车获得这个节点 |  | 获取任务详情 |
| --- | --- | --- |

> tips：先把上面各种参数配置好，最后在复制cURL内容到HTTP Request的 import cURL中

### 节点八：短等待

| 点击右边搜索框输入：**wait**，点击回车获得这个节点 | ![](img/c407f581fb706ab4fed0ccbc37c0782e.png) |  |
| --- | --- | --- |

### 节点九：状态判断

| 点击右边搜索框输入：**if**，点击回车获得这个节点 | ![](img/5062eb7b1823b88de5b4b37a184a9b99.png) |  |
| --- | --- | --- |

### 节点十：结果解析

| 点击右边搜索框输入：**code**，点击回车获得这个节点，语言选择Python，提取上一个节点返回的视频下载地址 |  | ``` import json  for item in _input.all():     # 提取resultUrls     result_json = json.loads(item.json[&amp;quot;data&amp;quot;][&amp;quot;resultJson&amp;quot;])     item.json[&amp;quot;resultUrls&amp;quot;] = result_json.get(&amp;quot;resultUrls&amp;quot;, [])  return _input.all() ``` |
| --- | --- | --- |

### 节点十一：接入飞书，添加视频地址

| 点击右边搜索框输入：feishu&gt;多维表格 新增记录，点击回车获得这个节点， | ![](img/16f6923be8543cb51ac0693a9808c266.png) | ``` {&amp;quot;fields&amp;quot;:{   &amp;quot;视频链接&amp;quot;: {{ $json.resultUrls[0].toJsonString() }} }}  ``` |
| --- | --- | --- |

### 节点十二：下载视频

| 点击右边搜索框输入：**manual Trigger**，点击回车获得这个节点 | ![](img/281319b6ac8dea4ae8a6d3a90a4b9f6b.png) |  |
| --- | --- | --- |

### 节点十三：上传到Youtube

| 点击右边搜索框输入：Youtube &gt; upload a video，点击回车获得这个节点 | [手把手教你用N8N制作Sora视频并上传Youtube工作流实现躺赚](https://ai.feishu.cn/wiki/Yp7Ew6PNciRfUukZvYPc0IYjnbd#share-RmH9dVnV5oA5ZwxIwfzcio5snAh)里我重点讲一下怎么配置Youtube凭证 ，请移步： | 配置好Youtube凭证后，开始见证奇迹。 |
| --- | --- | --- |

# 补充

### 接入问问API

你也可以用其他的API大模型，我这里是用中转站，可以接入Claude大模型

登录 [问问API平台](https://breakout.wenwen-ai.com/register?aff=eIjc)

##### 添加令牌：

从这里获取到Key

![](img/e4b0546afd9f591cbd4c0ff7ca5c854f.png)

##### 获取import cURL信息

进入API平台  https://breakoutapi.apifox.cn/343683300e0

![](img/9e55a8b694e258327584ee44d1353189.png)

> 完整cURL代码，把下面代码导入到HTTP Request节点中 点击按钮Import cURL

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

### 配置Youtube凭证(重难点)

**全程需要特殊网络环境**

参考N8N中文网配置Youtube凭证：

https://docs.n8ncn.io/integrations/builtin/credentials/google/

![](img/ac1604cb66d5380b612ac4af8db1fc4a.png)

![](img/33ce957cda166661f246e742a8430fe2.png)

直接输入：我想接入Youtube凭据，怎么操作

![](img/8bafb2186b23e590fa95fe04909b784d.png)

![](img/9ec4128b81a96416bd5313cdf2069bd5.png)

> 上面给的步骤特别清晰，跟着走就好了，我复制上面的步骤来执行，看我表演。

##### 登录 Google Cloud[** Console，**](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/#create-a-google-cloud-console-project)创建或选择一个项目。[OAuth 单服务]

![](img/25c134c21235d1e6f7ef990d8c094ea0.png)

![](img/6a91b9ecf9ecbf773104c88878a6c080.png)

切换到我新建的项目

![](img/ed6e21486b2adb540687e26949d8c552.png)

##### 在左侧进入 APIs & Services → Library，搜索并启用：

1.  YouTube Data AP[**I v3（Y**](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/#enable-apis)ou[**Tube**](https://community.n8n.io/t/135379) 节点必需）[启用 API; 论坛示例]

![](img/7ce15c5df36911be46f55b6644b6fe19.png)

![](img/0ea1855386b9f58f6f32fc6bce107936.png)

##### 启用Youtube Data API v3服务

![](img/31d59565aaa40512f9449a80b80c5291.png)

##### 配置OAuth信息

在 **APIs & Services → **[**OAuth con**](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/#set-up-oauth)sent screen 配置 OAuth 同意屏幕（应用名称、用户类型、测试用户等）。[OAuth 单服务]

![](img/c562bfd56a085ec045454d65faf88977.png)

![](img/8907925a9d122425b5a734b2210a6ce5.png)

![](img/b4e3af71e2d423e341ca782a111fda17.png)

![](img/053a9b472c60733cf905210e549dcc5d.png)

![](img/222db840f96807888443246b763174d9.png)

![](img/83ec1a16275e8a8bb559b4e5c1178be9.png)

##### 创建OAuth客户端

在 [**APIs & Servi**](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/#create-your-google-oauth-client-credentials)ces → Credentials 中创建 OAuth 客户端：[创建 OAuth 客户端]

![](img/031f8ed0e342a8e42515264ab8fa48b3.png)

![](img/f0f96adb9df17646160bfae751f14df5.png)

![](img/4b64ccb963500a25730e05de20b24017.png)

![](img/1723681a74d14b5fd4c1370be6a25f6e.png)

##### 获得 **Client ID** 和 **Client Secret**

![](img/f2c0d6d44204f5ceb35e55ed16d0c39f.png)

##### 把客户端ID和密钥放到N8N Youtube2凭证里

![](img/ef99f70b2049e5aa99c48ee6136cfb3a.png)

##### N8N连接到Google验证

回到 n8n 凭据页面，点击 Sign in with Google / 连接账号[** 按钮，按提示登录**](https://docs.n8n.io/integrations/builtin/credentials/google/oauth-generic/#finish-your-n8n-credential)并授权 YouTube 权限。授权完成后，凭据应显示为已连接（绿色勾）。[完成 n8n 凭据]

![](img/e5afbe07533df99cc13cd552365c9207.png)

![](img/c8c3e88c0d10c0f37dee85410ac0ffc0.png)

需要发布应用才可行

![](img/fee9c32447678bf3938afab498e2a110.png)

![](img/ed0f7e43fe3ae8bd9f2c9b3654b8e1f9.png)

##### 再次验证

![](img/30a85779239f101607c6dbce6513d8a4.png)

中间可能有风险提示，直接无视，然后走到这一步

![](img/e78f0cc73ab14f4d91e07a2cc04007a3.png)

![](img/a53e86550a2e05b55ba585d2f35a0f70.png)

##### 连接成功

![](img/aad0e56708714d87c8e571903d0d6ab2.png)

连接成功，至此整个配置Youtube凭证完整，开始见证奇迹

# 后续：

1.  结合多维表格，对标爆款视频，批量创作，让人工参与度进一步降低

1.  开通多个Youtube账号实现矩阵收益

期待你来报喜，欢迎点赞鼓励