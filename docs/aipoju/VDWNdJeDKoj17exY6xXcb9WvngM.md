# 告别API付费！手把手教你用N8N免费白嫖Gemini 3.0最强模型

> 来源：[https://fcnyd8nggrgd.feishu.cn/docx/VDWNdJeDKoj17exY6xXcb9WvngM](https://fcnyd8nggrgd.feishu.cn/docx/VDWNdJeDKoj17exY6xXcb9WvngM)

![](img/b862598fcbe52d56fca9df8ef9d1903d.png)

谷歌老大哥最近发布的 **Gemini 3.0** 及其生图模型 **Nano Banana Pro**，凭借其强大的多模态能力，可以说提前预定了“年度最佳模型”的席位。很多朋友在官网体验后都大呼过瘾，但作为一个追求效率的自动化玩家，我们更关心的是：如何将这些顶级能力集成到 N8N 中？

上周线下组局，我演示过一套基于谷歌云平台（GCP）的 N8N 自动化方案，有不少同学在后台咨询细节。为了让大家都能丝滑上手，今天特意写了这篇详细教程，不仅教你如何接入Gemini 3.0 Pro、Nano Banana Pro、Veo3.1，同时也教你如何免费薅到谷歌云平台（GCP）的 $300 赠金（可以重复薅），彻底打通 N8N 的任督二脉。

# 第一步：准备一个谷歌（Gmail）邮箱账号

> 有美区谷歌邮箱账号可以跳过这一步。

## 快速查看谷歌账号地区

1.  管理Google账号

1.  查看条款

1.  查看国家地区

![](img/a3c2b2d72a817eb07db51552131cab21.png)

![](img/ab1cb3121b8b7017fac796569c44d2bc.png)

![](img/607115fac6835b343b904f05c56867c1.png)

## 使用手机谷歌浏览器快速注册邮箱

> 手机建议切换纯净的美区节点（直接注册的就是美区账号）​

>

> **注册邮箱（常规注册流程）**

1.  打开手机谷歌浏览器，点击右上角登录按钮

1.  选择添加账号

1.  点击左下角创建账号（选择个人用途）​​

1.  填写信息，选择邮箱，完成注册

1.  登录并管理谷歌账号，添加辅助手机号

>

1.  电脑登录并开启两步验证

1.  完成最终注册

>

> **注意：手机注册谷歌邮箱可以跳过手机号**验证阶段，登录后直接绑定辅助手机号即可。

## 去闲鱼买一个成品号

> 买一个美区成品号即可，价格很便宜（10块钱以内都ok，省时省力省心）。

# 第二步：配置谷歌云平台（GCP）

> **🪜最好选择美区节点。**

> 访问地址：https://cloud.google.com/

## 访问谷歌云平台

![](img/f1c6636d0048ede8db5eb4dbb06364d5.png)

## 点击免费开始使用按钮（登录平台）

![](img/b28c67693c22b318e0a4dbc704961a27.png)

![](img/65699f99a3342bd2dce21164ce309ddd.png)

![](img/b8e70a556421a94e4b37e1f97fe191f3.png)

## 选择国家/地区

+   选择美国

+   阅读并同意服务条款，然后点击“**同意并继续**”

![](img/4d026cf0089c5a728f5d5a06a3c8e8b9.png)

## 付款信息验证-联系信息

+   点击右侧添加按钮

![](img/cff614618ce2084ad40e30a9161b5219.png)

+   填写联系信息（资料类型选择**个人**）

![](img/cbc4bbda64ce04b9c3a26e9a8de422b1.png)

+   个人信息可以自动生成：https://www.meiguodizhi.com/

![](img/021538306e653f94cdc414ddc2d83cb5.png)

+   将生成的信息填写到对应的地方

+   街道地址

+   市/区

+   州

+   邮编

## 付款信息验证-付款方式

+   点击右侧添加按钮

![](img/f427a6f7e6b56f78355aa7d7918a480d.png)

+   添加信用卡

> **本人测试的信用卡是：招行的万事达全币种信用卡，可重**复使用，绑了差不多20个账号，还算稳定。

> 大家有别的国内银行的万事达、Visa卡或者海外信用卡也可以尝试使用。

![](img/c1194ce8e278c2abb390a548c39e84a3.png)

+   填写卡号信息

![](img/71385012bd7c889c327eab265a71b24d.png)

## 免费开始使用

![](img/b4d252b8508b74cc58e6350e14214f4a.png)

![](img/81d72d7dbbd70134ec1486b1bb7ce55d.png)

> **注意注意注意：**

> **绑完卡默认会扣除1美元，但是一般会立即返还，如未返还 $3**00 使用完或者3个月到期后可自动退回。

# 第三步：激活并创建谷歌云平台（GCP）项目

![](img/caa44096b279090f39db2e971de7c65d.png)

![](img/adb44e4b0fc34f0846cbc2acc165f373.png)

## 激活完整账号

![](img/1983d846b3d59125dba3e65a9a46daff.png)

![](img/2a82d86e4f47d8116a563b2578a046c2.png)

![](img/a8cc09e8114751796fb20d82da219cbd.png)

## 创建项目

> 正常成功登录谷歌云平台会默认创建一个项目，我们也可以自行创建项目。

+   点击左上角已经选择的项目

![](img/6e9641ac3d5f4433f5cc52560331c11f.png)

+   新建项目

![](img/771045669fb61a3d7c9d577d121ad987.png)

+   填写项目名称并创建

![](img/2b7c3c387a1343c1a31275f1340c8f47.png)

+   选择新创建的项目（左上角也可以自行选择）

![](img/d5c883613e9bc38bfe60f87c7c4ecca7.png)

+   完成准备工作

![](img/e283fcde103a53542be8a96031c3fc6d.png)

# 第四步：N8N快速接入Gemini 3.0 Pro

![](img/93b6119dcc695afdb3d89a5a25f67374.png)

## 获取API Key

### 点击左侧导航菜单

![](img/f52c5643c9c577f87986558631ed39d0.png)

### 选择API和服务 -> 已启动的API和服务

![](img/346337ae003386071fcd75e872a7e55d.png)

+   点击启用API和服务按钮

![](img/94c830b11a035176ec8b24daa880646b.png)

+   搜索**Genera**tive Language API ，点击进入

![](img/755eab1e642137b90259f888fe2d6948.png)

+   启动API

![](img/ebbdc2f66d16727507c4dd98779e2b02.png)

+   进入凭证页面

![](img/a8277a88fff9e3f62f62c1afe93cfb39.png)

+   创建API密钥

![](img/b8cef3f6ceefde314100c631f66d69e8.png)

+   填写API密钥信息并创建

![](img/9f0024c9778a9c52f76c14b27eab6712.png)

+   完成创建复制密钥备用

![](img/303ebd2b6599940068467a5eecaf0a20.png)

## 工作流搭建

### 添加 On chat message 节点

![](img/6552c746d8bbb2525c7356c8f6d07c38.png)

### 添加 AI Agent 节点

![](img/297a51331720ff7dde47b3d45b98d31d.png)

### 添加 Google Gemini Chat Model 节点

![](img/a0d93e44fa2f22c165f49f363551bca7.png)

### 配置 Google Gemini Chat Model 节点

+   创建新凭证

![](img/d4521ce3dac14b4fdbd952ae8803b626.png)

+   配置新凭证（复制刚刚创建的API密钥）

![](img/ad7ad8f5c01411b4d67ba3b44af8b7c5.png)

+   选择凭证和模型

![](img/866f1358178500ca2e5fb06b587f0428.png)

### 测试效果

+   gemini-3-pro-preview

![](img/931a310630c67db15c62ab575a4dc4a7.png)

+   gemini-3-pro-image-preview

![](img/390b219b0a5e33518016c7948c9a799c.png)

# 第五步：N8N快速接入Nano Banana Pro

![](img/6e63fde68ee01a4871e1b6488514a2fa.png)

## Vertex AI Studio功能开启

### 点击左上角导航菜单

![](img/f489484e60796c232c8dbe604e218e20.png)

### 选择Vertex AI -> Vertex AI Studio

![](img/c38227b8a956f02a633b869b2f231af3.png)

### 启动API

![](img/c97f570a820b297a5959c8d183def9f0.png)

### 一键启用必要的API

![](img/cf5502ea7fa3c44b241b44fe5b9eaf74.png)

### 进入图片编辑和创作

+   点击进入

![](img/f2c5a90c774e2f2a4a76438e4279dfed.png)

+   点击代码

![](img/7b489543a2fc0e91cf758a4ae14894aa.png)

+   获取请求参数详情，方便后续调用

![](img/1102b5603a18f972229a2aecadc43127.png)

## OAuth配置

### 点击左上角导航菜单

![](img/496b43818968cedf049b8f72e509954c.png)

### 选择API和服务 -> OAuth权限请求页面

![](img/7876535964130e785ccfd517cfbe4d69.png)

### 项目配置

+   进入项目配置页面

![](img/189132c9305baa7c2ddb19cb19837ac0.png)

+   填写应用信息

![](img/2f495848ffc0d52aad23b7a4d75c1298.png)

+   填写受众群体

![](img/7b009a95ea9cb74fb2e3a9bb378e548a.png)

+   填写联系信息

![](img/a6ccdf7793ef8a890cba6e3410e1e8a5.png)

+   完成创建

![](img/fea183d05d86eb86a39ccd797457efc9.png)

+   发布应用

![](img/4d282af9a51d5abdf37d54488e8f89f2.png)

### 创建OAuth客户端

+   进入客户端创建页面

![](img/631d4d17bdf42c24ffb0ed79e9ddac5b.png)

+   选择应用类型

![](img/ec31d9fc9062d509f071d4198bfd0929.png)

+   填写信息

![](img/b0221aaa2cf21db69a4112bcaf613b67.png)

> 重定向URI需要通过N8N创建凭证节点获取，进入N8N页面。

+   创建N8N凭证

![](img/820621fc048ef67f970c6a06be992e4f.png)

选择：Google OAuth2 API

![](img/60857c4faffa0f08b3e670cc1c20b628.png)

复制重定向地址：http://localhost:5678/rest/oauth2-credential/callback

![](img/f58521b6a160c60e3fa5f27c46a6fef5.png)

+   完成创建

![](img/4b2f0ef52288146b4df4d90fe0c24186.png)

下载JSON文件，后续N8N凭证校验需要填写对应客户端ID和客户端密钥

![](img/d7a9f85411c8aec009e4c39618a01292.png)

+   完成创建

![](img/1e0558f5ff34a8f8b274909d513314c6.png)

### N8N创建Google OAuth2 API凭证

+   继续填写对应客户端ID和客户端密钥（复制刚才下载的JSON文件中对应的字段内容）

![](img/d2891566f4afbc6656d7e407230d6c8c.png)

+   填写Scope：https://www.googleapis.com/auth/cloud-platform

![](img/0735d4e054e63d60fabc92c614ff7507.png)

+   保存并登录认证

![](img/900f853a4ac41b781188c70364125e9f.png)

+   登录谷歌账号

选择账号

![](img/d70d3c26ac7246075dd80102a4997679.png)

点击高级

![](img/f42634b20f0aa1b79424801548b377c9.png)

跳转到重定向链接

![](img/53e4cf45cd1cb6f9488f8255699dbff8.png)

点击继续（如需勾选权限，全选即可）

![](img/a2224a43eda1c8572f111dbbeb340b3d.png)

完成凭证创建

![](img/28c93057a1ee7a0af330848a1b3063d2.png)

## 工作流搭建

> **工作流涉及到的请求参数，参考 Vertex** AI Studio 中提供的代码参数。

![](img/5f7f835e3bcaf1073b8bbef8f6eee591.png)

### 添加表单节点

![](img/0eff2be3e0802e569f8ab61dc4603d7b.png)

![](img/9e022669d075034adbb904402aacf138.png)

```
// 参数配置

// 参考图片支持格式
.jpeg, .png, .webp

// 图片比例
1:1 | 2:3 | 3:2 | 3:4 | 4:3 | 4:5 | 5:4 | 9:16 | 16:9 | 21:9

// 图片分辨率
1k | 2k | 4k
```

### 添加 Edit Fields（Set）节点

![](img/55c69321cc46e39971cb713aed675efd.png)

![](img/08c1b01f9a061183dbd6127b376fb933.png)

```
// 字段名称

// 表单传递

prompt: {{ $json[&#x27;图片描述&#x27;] }}

aspectRatio: {{ $json[&#x27;图片比例&#x27;] }}

imageSize: {{ $json[&#x27;图片分辨率&#x27;] }}

format: {{ $json[&#x27;图片输出格式&#x27;] }}

// 接口文档提供

// 直接创建的API凭证可直接使用
API_KEY=&quot;&lt;YOUR_API_KEY&gt;&quot;

// 代码参数默认
API_ENDPOINT=&quot;aiplatform.googleapis.com&quot;

// 代码参数默认
MODEL_ID=&quot;gemini-3-pro-image-preview&quot;

// 代码参数默认
GENERATE_CONTENT_API=&quot;streamGenerateContent&quot;
```

### 添加 Code 节点

![](img/f139225408a5b237fd179ff3706f9422.png)

```
const results = [];

// 1. 遍历所有的 Items (应对多个 Item 的情况)
for (const item of $input.all()) {
  
  // 确保 binary 数据存在
  if (item.binary) {
    
    // 2. 遍历当前 Item 下所有的 Binary Keys (应对一个 Item 含多张图的情况)
    // Object.keys(item.binary) 会自动获取 data, data_0, data_1 等所有键名
    for (const key of Object.keys(item.binary)) {
      
      const binaryFile = item.binary[key];

      // 3. 构造 Gemini 需要的格式并推入结果数组
      results.push({
        inlineData: {
          mimeType: binaryFile.mimeType,
          data: binaryFile.data
        }
      });
    }
  }
}

return  {
  data: JSON.stringify({
    contents: [
      {
        role: &quot;user&quot;,
        parts: [
          ...results,
          {
            text: $input.first().json.prompt
          }
        ]
      }
    ],
    generationConfig: {
      responseModalities: [&quot;TEXT&quot;, &quot;IMAGE&quot;],
      imageConfig: {
        aspectRatio: $input.first().json.aspectRatio,
        imageSize: $input.first().json.imageSize,
        imageOutputOptions: {
          mimeType: `image/${$input.first().json.format}`
        }
      }
    },  
    &quot;tools&quot;: [
      {
        &quot;googleSearch&quot;: {}
      }
    ]
  }),
}
```

### 添加 HTTP Request 节点

![](img/33f0aa3e53fba38653657e01c089791d.png)

![](img/acf61ec8186f202c736312c84e4b0b6c.png)

```
// 参数配置

// Method
Post

// URL
https://{{ $(&#x27;参数聚合&#x27;).item.json.API_ENDPOINT }}/v1/publishers/google/models/{{ $(&#x27;参数聚合&#x27;).item.json.MODEL_ID }}:{{ $(&#x27;参数聚合&#x27;).item.json.GENERATE_CONTENT_API }}

// Authentication
选择我们之前创建的OAuth客户端凭证即可

// Query
key：{{ $(&#x27;参数聚合&#x27;).item.json.API_KEY }}

// Body
{{ $json.data }}
```

### 添加 If 节点

![](img/dfc1422995f23a67e8d4c4ca8278c5a2.png)

```
// 参数配置

{{ $json.candidates[0].content.parts[0].inlineData.data }}
```

### 添加 Convert to File 节点

![](img/36591c26cae7656afe15e68393dfe0ec.png)

```
// 参数配置

// Operation
Move Base64 String to File

// Base64 Input Field
candidates[0].content.parts[0].inlineData.data

// Put Output File in Field
data

// Options

File Name：{{ $now.toString() }}.{{ $(&#x27;参数聚合&#x27;).item.json.format }}

MIME Type：{{ $json.candidates[0].content.parts[0].inlineData.mimeType }}
```

### 工作流测试

+   文生图：绘制上海未来一周天气预报和穿衣指南图

![](img/670a0c45abf659074af919229aab05c3.png)

+   图像编辑：手绘风格转换

![](img/a478f8b4b79c8a3bbc4621e1d9d22d3f.png)

# 第六步：N8N快速接入Veo3.1

![](img/ed80f531c642d4e965c250c02fbd5e25.png)

## 工作流搭建

> **工作流涉及到的请求参数，参考 Vertex** AI Studio 中提供的代码参数。

![](img/3a77f9cf248ac799a0e395a435614ee1.png)

![](img/3d48182ba07e9ec5fe434acd52c54bdf.png)

![](img/71873c53db6297cbecb0a12319164dbc.png)

### 添加表单节点

![](img/789928c3ec6a8cacc5c03ea54b47b2c9.png)

![](img/60cf81aa25bb3a3755c664d9d3406833.png)

```
// 参数配置

// 参考图片支持格式
.jpeg, .png, .webp

// 视频比例
9:16 ｜ 16:9

// 视频时长
4 ｜ 6 ｜ 8

// 视频分辨率
720p ｜ 1080p
```

### 添加 Edit Fields（Set）节点

![](img/bf2a601e470f4697bba0c24cb36da083.png)

![](img/25fabe3c5717abcb05a42f4de96edf75.png)

```
// 字段名称

// 表单传递

prompt: {{ $json[&quot;视频描述&quot;] }}

aspectRatio: {{{ $json[&quot;视频比例&quot;] }}

durationSeconds: {{ $json[&quot;视频时常（s）&quot;] }}

generateAudio: {{ $json[&quot;生成音频&quot;] === &quot;是&quot; ? true : false }}

resolution：{{ $json[&quot;视频分辨率&quot;] }}

// 接口文档提供

// 代码参数默认
PROJECT_ID=&quot;&quot;

// 代码参数默认
LOCATION_ID=&quot;&quot;

// 代码参数默认
API_ENDPOINT=&quot;&quot;

// 代码参数默认
MODEL_ID=&quot;&quot;
```

### 添加 Code 节点

![](img/f76d72549c3758c5a4b3976ccb9d6f77.png)

```
const results = [];

// 1. 遍历所有的 Items (应对多个 Item 的情况)
for (const item of $input.all()) {
  
  // 确保 binary 数据存在
  if (item.binary) {
    
    // 2. 遍历当前 Item 下所有的 Binary Keys (应对一个 Item 含多张图的情况)
    // Object.keys(item.binary) 会自动获取 data, data_0, data_1 等所有键名
    for (const key of Object.keys(item.binary)) {
      
      const binaryFile = item.binary[key];

      // 3. 构造 Gemini 需要的格式并推入结果数组
      results.push({
        image: {
          mimeType: binaryFile.mimeType,
          bytesBase64Encoded: binaryFile.data
        }
      });
    }
  }
}

return  {
  data: JSON.stringify({
    endpoint: `projects/${$(&#x27;参数设置&#x27;).first().json.PROJECT_ID}/locations/${$(&#x27;参数设置&#x27;).first().json.LOCATION_ID}/publishers/google/models/${$(&#x27;参数设置&#x27;).first().json.MODEL_ID}`,
    instances: [
      {
        prompt: $(&#x27;参数设置&#x27;).first().json.prompt,
        image: {
          ...results[0]?.image
        }
      }
    ],
    parameters: {
      aspectRatio: $input.first().json.aspectRatio,
      sampleCount: 1,
      durationSeconds: $input.first().json.durationSeconds,
      personGeneration: &quot;allow_all&quot;,
      addWatermark: false,
      includeRaiReason: true,
      generateAudio: $input.first().json.generateAudio,
      resolution: $input.first().json.resolution
    }
  })
}
```

### 添加 HTTP Request 节点

![](img/4cca6dfa2a22d7130032d450bfbdfac9.png)

```
// 参数配置

// Method
Post

// URL
https://{{ $(&#x27;参数设置&#x27;).item.json.API_ENDPOINT }}/v1/projects/{{ $(&#x27;参数设置&#x27;).item.json.PROJECT_ID }}/locations/{{ $(&#x27;参数设置&#x27;).item.json.LOCATION_ID }}/publishers/google/models/{{ $(&#x27;参数设置&#x27;).item.json.MODEL_ID }}:predictLongRunning

// Authentication
选择我们之前创建的OAuth客户端凭证即可

// Body
{{ $json.data }}
```

### 轮询获取生成状态

![](img/46273d37f927782f5920c7c5d5317eb8.png)

+   添加 Wait 节点

![](img/b3151e5322cbf2ef7c29f86714ad97ee.png)

+   添加 HTTP Request 节点

![](img/83a04ecd51ee87550f9782ce411d4d56.png)

![](img/0d2049bfc864a71120236ab458b82a08.png)

```
// 参数配置

// Method
Post

// URL
https://{{ $(&#x27;参数设置&#x27;).item.json.API_ENDPOINT }}/v1/projects/{{ $(&#x27;参数设置&#x27;).item.json.PROJECT_ID }}/locations/{{ $(&#x27;参数设置&#x27;).item.json.LOCATION_ID }}/publishers/google/models/{{ $(&#x27;参数设置&#x27;).item.json.MODEL_ID }}:fetchPredictOperation

// Authentication
选择我们之前创建的OAuth客户端凭证即可

// Body
operationName：{{ $json.name }}
```

+   添加 If 节点

![](img/b2c447eb53fa9714670d89b7efe040fc.png)

```
// 参数配置

{{ $json.done }} is true
```

### 添加 Convert to File 节点

![](img/8a0b56c867d9e8385a8777175a8cb1a3.png)

```
// 参数设置

// Operation
Move Base64 String to File

// Base64 Input Field
response.videos[0].bytesBase64Encoded

// Put Output File in Field
data
```

### 工作流测试

![](img/4323a8a8be623d8260cabb09e9c56a02.png)

[file.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/I9ySb35R0oEfkGxxMdlc4DACnYf)

# 第七步：Google AI Studio

> 访问地址：https://aistudio.google.com/

## 创建API Key

> 和直接在谷歌云平台创建的效果一致。

+   跳转到API Key创建页面

![](img/a83c3ed451d88f129a004ca0a6fdbd59.png)

+   输入密钥名称，选择谷歌云平台创建的项目

![](img/7e28b05a3fcd6f8f6d2f129991c0914d.png)

+   复制API Key可直接使用

![](img/e575edb8ace3a9fe29ed59cdd7eafba8.png)

## 功能体验

+   绑定之前创建的API Key

![](img/40e59483f09426caaa32fab0d1d07743.png)

+   选择项目和API Key

![](img/b096dc1755959f17b15ddcf1312b6d37.png)

+   点击右侧模型选择进行体验

![](img/c31f6f33e9777b16f7edd0f5d2c0f813.png)

## API调用

+   点击右上角“**Get Code**”

![](img/c073e8a73923a025f7cc42cfb726e8c0.png)

+   通过N8N HTTP Request节点进行调用

![](img/436b99577b7b9af94ea78a9675e03825.png)

## Build功能体验

![](img/beb68c6aa43e82c7c2c96b0126b6add9.png)

![](img/339ae8c1a42be1f090658ac63b9a8867.png)

![](img/f08b67beae57a2899a0983c8fa8705a0.png)

![](img/f82ebf8f26436811d7f0079da19ace21.png)

# 写在最后

这篇教程核心逻辑很简单：**利用谷歌云平台提供的 $300 赠金红利，通过 **N8N 零成本构建一套顶级的内容生产线。

**现在，你手里已经**掌握了目前市面上最强的文本、生图、视频自动化基建工作流。不要把它们仅仅当成“测试demo”，N8N 给了我们无限的自由度，而谷歌给了我们强大的弹药。工具已经交到你手上了，接下来能搭建出怎样惊艳的自动化流程，就看各位的脑洞了！

期望能够对你有所帮助！