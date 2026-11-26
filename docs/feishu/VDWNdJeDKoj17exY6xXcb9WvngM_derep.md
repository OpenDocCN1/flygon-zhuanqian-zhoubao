# N8N免费接入Gemini 3.0，附GCP $300赠金领取全流程

![](img/b862598fcbe52d56fca9df8ef9d1903d.png)

谷歌最新发布的Gemini 3.0与配套的Nano Banana Pro图像模型，多模态能力非常出色，很多体验过的用户都直呼过瘾。如果你是N8N自动化爱好者，大概率也想把这些顶尖能力搬进自己的工作流。

最近一次线下聚会，我演示了一套建立在谷歌云（GCP）之上的N8N自动化方案，不少朋友私下询问具体怎么操作。于是整理成这篇教程，带你一步步接入Gemini 3.0 Pro、Nano Banana Pro、Veo 3.1，同时还会教你如何零成本撸到GCP的300美元赠金（可重复领取），让你的N8N AI自动化彻底跑起来。

# 第一步：准备一个谷歌（Gmail）邮箱账号

> 已持有美区Gmail可跳过本节。

## 核对账号归属地

- 打开Google账号管理中心

- 进入条款页面

- 查看所在国家/地区

![](img/a3c2b2d72a817eb07db51552131cab21.png)

![](img/ab1cb3121b8b7017fac796569c44d2bc.png)

![](img/607115fac6835b343b904f05c56867c1.png)

## 通过手机端浏览器注册新邮箱

> 推荐手机切换至干净的美国节点，注册出来默认就是美区账户。

> 注册流程：

1. 在手机谷歌浏览器点击右上角登录

1. 选择“添加账号”

1. 点击左下角“创建账号”，用途选“个人”

1. 填写资料并完成邮箱创建

1. 登录后进入账号管理，绑定备用手机号

>

1. 改用电脑登录，开启两步验证

1. 账号彻底激活

>

> 小提示：手机端注册Gmail可暂不填手机号，登录后再绑辅助号码即可。

## 直接购买现成账号

> 在二手平台淘一个美区成品号，几块钱到十几块钱就能搞定，省时省心。

# 第二步：配置谷歌云平台（GCP）

> 建议优先使用美国网络节点。

> 平台入口：https://cloud.google.com/

## 打开谷歌云官网

![](img/f1c6636d0048ede8db5eb4dbb06364d5.png)

## 点击“免费试用”按钮进入后台

![](img/b28c67693c22b318e0a4dbc704961a27.png)

![](img/65699f99a3342bd2dce21164ce309ddd.png)

![](img/b8e70a556421a94e4b37e1f97fe191f3.png)

## 指定账单所在国

- 选定“美国”

- 阅读服务条款后，勾选并点击“同意并继续”

![](img/4d026cf0089c5a728f5d5a06a3c8e8b9.png)

## 填写联系信息（付款验证第一部分）

- 点击右侧“添加”

![](img/cff614618ce2084ad40e30a9161b5219.png)

- 账户类型选“个人”

![](img/cbc4bbda64ce04b9c3a26e9a8de422b1.png)

- 个人信息可用此网站随机生成：https://www.meiguodizhi.com/

![](img/021538306e653f94cdc414ddc2d83cb5.png)

- 把生成的地址、城市/区、州、邮编分别填入对应栏位

## 填写付款方式（付款验证第二部分）

- 点击右侧“添加”

![](img/f427a6f7e6b56f78355aa7d7918a480d.png)

- 绑定信用卡

> 作者亲测：招行万事达全币种信用卡可用，已绑约二十个账号，比较稳。

> 其他银行的万事达、Visa卡或境外信用卡也可尝试。

![](img/c1194ce8e278c2abb390a548c39e84a3.png)

- 输入银行卡号

![](img/71385012bd7c889c327eab265a71b24d.png)

## 完成免费开通

![](img/b4d252b8508b74cc58e6350e14214f4a.png)

![](img/81d72d7dbbd70134ec1486b1bb7ce55d.png)

> ⚠️ 重要提醒：

> 绑卡后通常会先扣1美元，这笔钱一般会马上原路退回。如果没退，等300美元额度用完或三个月后会自动退款。

# 第三步：激活并创建谷歌云平台（GCP）项目

![](img/caa44096b279090f39db2e971de7c65d.png)

![](img/adb44e4b0fc34f0846cbc2acc165f373.png)

## 激活完整账户

![](img/1983d846b3d59125dba3e65a9a46daff.png)

![](img/2a82d86e4f47d8116a563b2578a046c2.png)

![](img/a8cc09e8114751796fb20d82da219cbd.png)

## 新建项目

> 登录GCP后系统通常会默认生成一个项目，当然你也可以手动再建一个。

- 点击左上角当前选中的项目

![](img/6e9641ac3d5f4433f5cc52560331c11f.png)

- 创建新项目

![](img/771045669fb61a3d7c9d577d121ad987.png)

- 输入项目名称并提交

![](img/2b7c3c387a1343c1a31275f1340c8f47.png)

- 切换至刚建好的项目（左上角也可手动选）

![](img/d5c883613e9bc38bfe60f87c7c4ecca7.png)

- 前期准备就绪

![](img/e283fcde103a53542be8a96031c3fc6d.png)

# 第四步：让N8N快速接入Gemini 3.0 Pro

![](img/93b6119dcc695afdb3d89a5a25f67374.png)

## 获取API密钥

- 打开左边的导航栏

![](img/f52c5643c9c577f87986558631ed39d0.png)

- 找到“API和服务”，进入“已启用的API和服务”

![](img/346337ae003386071fcd75e872a7e55d.png)

- 点击“启用API和服务”

![](img/94c830b11a035176ec8b24daa880646b.png)

- 搜索“Generative Language API”并点开

![](img/755eab1e642137b90259f888fe2d6948.png)

- 启用该API

![](img/ebbdc2f66d16727507c4dd98779e2b02.png)

- 进入“凭证”页面

![](img/a8277a88fff9e3f62f62c1afe93cfb39.png)

- 创建API密钥

![](img/b8cef3f6ceefde314100c631f66d69e8.png)

- 填写密钥说明并生成

![](img/9f0024c9778a9c52f76c14b27eab6712.png)

- 创建完成后复制密钥，妥善保存

![](img/303ebd2b6599940068467a5eecaf0a20.png)

## 搭建N8N工作流

- 加入“On chat message”节点

![](img/6552c746d8bbb2525c7356c8f6d07c38.png)

- 加入“AI Agent”节点

![](img/297a51331720ff7dde47b3d45b98d31d.png)

- 加入“Google Gemini Chat Model”节点

![](img/a0d93e44fa2f22c165f49f363551bca7.png)

### 配置Google Gemini Chat Model节点

- 新建凭证

![](img/d4521ce3dac14b4fdbd952ae8803b626.png)

- 配置新凭证（把刚才复制的API密钥粘贴进去）

![](img/ad7ad8f5c01411b4d67ba3b44af8b7c5.png)

- 挑选凭证和模型

![](img/866f1358178500ca2e5fb06b587f0428.png)

### 测试运行

- 使用模型：gemini-3-pro-preview

![](img/931a310630c67db15c62ab575a4dc4a7.png)

- 使用模型：gemini-3-pro-image-preview

![](img/390b219b0a5e33518016c7948c9a799c.png)

# 第五步：让N8N快速接入Nano Banana Pro

![](img/6e63fde68ee01a4871e1b6488514a2fa.png)

## 开通Vertex AI Studio功能

- 点击左上角主导航

![](img/f489484e60796c232c8dbe604e218e20.png)

- 进入“Vertex AI” → “Vertex AI Studio”

![](img/c38227b8a956f02a633b869b2f231af3.png)

- 启用API

![](img/c97f570a820b297a5959c8d183def9f0.png)

- 一键开通所需API

![](img/cf5502ea7fa3c44b241b44fe5b9eaf74.png)

### 进入图片编辑与生成

- 点击进入相关页面

![](img/f2c5a90c774e2f2a4a76438e4279dfed.png)

- 点击“代码”查看

![](img/7b489543a2fc0e91cf758a4ae14894aa.png)

- 把请求参数详情记下来，后面调用要用

![](img/1102b5603a18f972229a2aecadc43127.png)

## 配置OAuth权限

- 点击左上角主导航

![](img/496b43818968cedf049b8f72e509954c.png)

- 选择“API和服务” → “OAuth权限请求页面”

![](img/7876535964130e785ccfd517cfbe4d69.png)

### 项目基础设置

- 进入项目配置页

![](img/189132c9305baa7c2ddb19cb19837ac0.png)

- 填写应用基本信息

![](img/2f495848ffc0d52aad23b7a4d75c1298.png)

- 填写受众人群

![](img/7b009a95ea9cb74fb2e3a9bb378e548a.png)

- 填写联系方式

![](img/a6ccdf7793ef8a890cba6e3410e1e8a5.png)

- 完成创建

![](img/fea183d05d86eb86a39ccd797457efc9.png)

- 发布应用

![](img/4d282af9a51d5abdf37d54488e8f89f2.png)

### 创建OAuth客户端

- 进入客户端创建页

![](img/631d4d17bdf42c24ffb0ed79e9ddac5b.png)

- 挑选应用类型

![](img/ec31d9fc9062d509f071d4198bfd0929.png)

- 填写相关资料

![](img/b0221aaa2cf21db69a4112bcaf613b67.png)

> 回调地址需要在N8N的凭证节点里获取，请先打开N8N页面。

- 在N8N里建凭证

![](img/820621fc048ef67f970c6a06be992e4f.png)

- 选“Google OAuth2 API”

![](img/60857c4faffa0f08b3e670cc1c20b628.png)

- 复制回调URL：http://localhost:5678/rest/oauth2-credential/callback

![](img/f58521b6a160c60e3fa5f27c46a6fef5.png)

- 完成创建

![](img/4b2f0ef52288146b4df4d90fe0c24186.png)

- 下载JSON文件，后续N8N凭证校验需要客户端ID和客户端密钥

![](img/d7a9f85411c8aec009e4c39618a01292.png)

- 再次确认完成

![](img/1e0558f5ff34a8f8b274909d513314c6.png)

### 在N8N内配置Google OAuth2 API凭证

- 继续填入客户端ID和客户端密钥（内容来自刚才下载的JSON文件）

![](img/d2891566f4afbc6656d7e407230d6c8c.png)

- 填写权限范围：https://www.googleapis.com/auth/cloud-platform

![](img/0735d4e054e63d60fabc92c614ff7507.png)

- 保存并开始账号验证

![](img/900f853a4ac41b781188c70364125e9f.png)

- 登录谷歌账号，挑选账户

![](img/d70d3c26ac7246075dd80102a4997679.png)

- 点击“高级”

![](img/f42634b20f0aa1b79424801548b377c9.png)

- 跳转到回调链接

![](img/53e4cf45cd1cb6f9488f8255699dbff8.png)

- 点击“继续”（需要勾选权限的话全选）

![](img/a2224a43eda1c8572f111dbbeb340b3d.png)

- 凭证创建完毕

![](img/28c93057a1ee7a0af330848a1b3063d2.png)

## 搭建工作流

> 工作流里的请求参数，请参考Vertex AI Studio给出的代码示例。

![](img/5f7f835e3bcaf1073b8bbef8f6eee591.png)

- 插入表单节点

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

- 插入“Edit Fields（Set）”节点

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

- 插入“Code”节点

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

### 接入 HTTP Request 模块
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

### 插入 If 判断模块
![](img/dfc1422995f23a67e8d4c4ca8278c5a2.png)
```
// 参数配置

{{ $json.candidates[0].content.parts[0].inlineData.data }}
```

### 插入 Convert to File 模块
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

### 运行工作流测试
+ 文生图示例：制作上海近七天天气预报及着装建议图片
![](img/670a0c45abf659074af919229aab05c3.png)
+ 图像编辑示例：将图片转为手绘风格
![](img/a478f8b4b79c8a3bbc4621e1d9d22d3f.png)

# 第六步：快速将 N8N 对接 Veo3.1
![](img/ed80f531c642d4e965c250c02fbd5e25.png)

## 搭建工作流
> 请求参数可参考 Vertex AI Studio 里给出的代码示例。

![](img/3a77f9cf248ac799a0e395a435614ee1.png)
![](img/3d48182ba07e9ec5fe434acd52c54bdf.png)
![](img/71873c53db6297cbecb0a12319164dbc.png)

### 加入表单节点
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

### 加入 Edit Fields（Set）节点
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

### 加入 Code 节点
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

### 加入 HTTP Request 节点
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

### 轮询查询生成进度
![](img/46273d37f927782f5920c7c5d5317eb8.png)
+ 插入 Wait 节点
![](img/b3151e5322cbf2ef7c29f86714ad97ee.png)
+ 插入 HTTP Request 节点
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
+ 插入 If 节点
![](img/b2c447eb53fa9714670d89b7efe040fc.png)
```
// 参数配置

{{ $json.done }} is true
```

### 加入 Convert to File 节点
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
> 入口地址：https://aistudio.google.com/

## 生成 API Key
> 与在谷歌云平台直接创建的结果一致。
+ 前往 API Key 创建页面
![](img/a83c3ed451d88f129a004ca0a6fdbd59.png)
+ 填写密钥名称，并选定谷歌云平台中的项目
![](img/7e28b05a3fcd6f8f6d2f129991c0914d.png)
+ 复制 API Key 后即可使用
![](img/e575edb8ace3a9fe29ed59cdd7eafba8.png)

## 功能体验
+ 绑定已创建的 API Key
![](img/40e59483f09426caaa32fab0d1d07743.png)
+ 选择项目及对应 API Key
![](img/b096dc1755959f17b15ddcf1312b6d37.png)
+ 点击右侧的模型选择器开始体验
![](img/c31f6f33e9777b16f7edd0f5d2c0f813.png)

## API 调用
+ 点击右上角的“**Get Code**”
![](img/c073e8a73923a025f7cc42cfb726e8c0.png)
+ 使用 N8N 的 HTTP Request 节点进行调用
![](img/436b99577b7b9af94ea78a9675e03825.png)

## Build 功能体验
![](img/beb68c6aa43e82c7c2c96b0126b6add9.png)
![](img/339ae8c1a42be1f090658ac63b9a8867.png)
![](img/f08b67beae57a2899a0983c8fa8705a0.png)
![](img/f82ebf8f26436811d7f0079da19ace21.png)

# 结语
这套教程的核心思路非常简单：**借助谷歌云平台提供的 $300 赠金福利，使用 N8N 零成本打造一流的内容生产流水线。

**现在，你已经掌握了目前市面上最强大的文本、图像生成、视频制作自动化基础流程。请不要把这些工作流仅仅当成“测试 demo”，N8N 提供了无限的扩展空间，而谷歌则提供了强大的算力支撑。工具已经交到你手中，接下来能构建出多么惊艳的自动化方案，完全取决于你的创意！

希望这份内容对你有所帮助！
