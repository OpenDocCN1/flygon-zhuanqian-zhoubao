# 排版不求人：智能整理助手

各位好，我是林。

本期写作班已经开课。筹备时，我一直思考：套用统一格式的文档难以沉淀，因为不同人的经历和从事工作各不相同，况且本期课程重点是老师直接批改。

最近我尝试用 AI 写代码，于是想到：可不可以做一个自动整理的助手？

立刻动手，具体做法如下～

呈现效果：语言模型自动处理用户给出的内容，完成版面调整，并可以将调整后的文字复制下来。

## 一、搭建路径

- 先画出页面草稿
- 对接语言模型，检验指令效果
- 参照页面草稿，借助 Cursor 搭建页面

## 二、在 MasterGo 中画界面草稿

```
做一个网页排版工具，左侧输入原文粘贴内容，右侧展示返回排版后的内容，支持切换移动换和网页端展示。
左侧下方一个输入框，输入秘钥下方一个开始排版按钮。
```

![](img/48a7933d96cac7775d6a56e6ad9b67e6.png)

![](img/a10dccfe2e62310be8ac533ec1e294a2.png)

## 三、对接 DeepSeek V3

这里使用 SiliconFlow 提供的接口。

### 1）生成访问密钥

链接：https://cloud.siliconflow.cn/account/ak

![](img/9538bc5f7e8ffe3a6220ed2e71b2c915.png)

### 2）打开模型选项页

链接：https://docs.siliconflow.cn/cn/api-reference/chat-completions/chat-completions

挑选想要接入的模型：

![](img/cd55878fd6c4df3911dfa57ee8d59a19.png)

### 3）查阅调用说明

![](img/493e51834aa1accc24c437adaaf8a21c.png)

### 4）组装 curl 链接

![](img/0afbaf202e6afcb2a56f719670eaa319.png)

### 5）验证接通情况

![](img/070c4f616509519bbae66cf60c48be61.png)

### 6）发出请求，观看流式回复

![](img/2f8a3bcf93e1a4427aa2c3dbbc53b086.png)

### 7）复制命令链接

![](img/4757e713ff0ff5660ff7671b15c71c5b.png)

## 四、用 Cursor 搭建网页

### 1）发送界面稿与指令

把之前生成的界面稿，以及下方的指令一起发给 Cursor，即可得到首个版本，随后测试。

![](img/e6c5e718f9da6b905cac5e20939b4008.png)

指令：

```
##需求描述

- 制作一款AI排版助手网页，使用html+css代码实现
- 页面样式参照图片
- 用户在左侧粘贴原文自动解析为markdown，支持上传markdown文件读取内容
- 左侧下方输入框中输入key，对应下方模型curl中的 [sk-*****] 内容
- 点击开始排版后，将输入框以及用户待排版的markdown内容带入到curl中，请求API
- 流式返回内容展示在页面右侧，进行markdown渲染

## 技术要求
- 请使用HTML、TailwindCSS和少量必要的JavaScript
- 引用Tailwind CSS（v3.0+）通过CDN
- 页面需完全响应式，在移动设备和桌面端都能良好显示

## 图标要求
- 使用Font Awesome或Material Icons等专业图标库 (通过CDN引用)
- 避免使用emoji作为图标替代品

## 设计风格
- 采用圆角布局
- 主题色调使用莫兰迪色系，避免强烈的视觉刺激，淡雅高级
- 增加留白、毛玻璃、半透明设计元素

## 模型调用

curl --request POST \
  --url https://api.siliconflow.cn/v1/chat/completions \
  --header &#x27;Authorization: Bearer sk-pyqheppemcwbazcwzfcssqrtxnkbvqntqooepmalpzngopud&#x27; \
  --header &#x27;Content-Type: application/json&#x27; \
  --data &#x27;{
  &quot;model&quot;: &quot;deepseek-ai/DeepSeek-V3&quot;,
  &quot;stream&quot;: true,
  &quot;max_tokens&quot;: 8000,
  &quot;temperature&quot;: 0.7,
  &quot;top_p&quot;: 0.7,
  &quot;top_k&quot;: 50,
  &quot;frequency_penalty&quot;: 0.5,
  &quot;n&quot;: 1,
  &quot;messages&quot;: [
    {
      &quot;content&quot;: &quot;你是一名专业的文字排版大师。请按照以下排版规范，重新排版我提供的文本内容，输出为markdown格式：
1. 数字、英文与汉字之间空一格，如：今天是 2023 年 12 月 25 日
2.高信息价值的金句，使用加粗格式
3. 使用中文引号「」代替英文引号 &quot;&quot;
4. 段落控制在200字以内，超出字数分段，段落间空行
5. 标题与标题之间、标题与正文之间均空一行
6. 标题层级格式[注意标题需要使用markdown格式分级，例如一级标题为# 一、]：
    - 一级标题：一、二、三、
    - 二级标题：一）二）三）
    - 三级标题：1、2、3、
    - 四级标题：1）2）3）
7. 仅输出排版后的内容，仅做排版，不修改原文的具体内容
请帮我重新排版以下文本，使其符合上述规范：

[用户需要调整格式的内容]&quot;,
      &quot;role&quot;: &quot;user&quot;
    }
  ]
}&#x27;

```

### 2）把指令复制到 Cursor 中执行

![](img/cb724342ca33f878ccc991db52b7495c.png)

### 3）运行后的页面

![](img/dc0e8f97f6ebeb5799700c86a5028f7e.png)

### 4）实际体验

只需在左边输入区粘贴待处理内容，填入自己的接口凭证，按下开始，右边就会呈现处理后的版本，前后对比很明显。

![](img/9f6504c3935433372a3dfdbf23c2bce7.png)

### 5）完整代码

从功能构思到流程跑通，虽然细节仍需打磨，但基础效果已实现。

作者将代码分享给大家，欢迎自行研究。

![](img/81b1e79ab11241319ed8f3a1095c5878.png)

[index.html](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DJU2bTdOko7DtCxilXKcHe2dnkh)

## 五、界面预览与第二份代码

```
做一个网页排版工具，左侧输入原文粘贴内容，右侧展示返回排版后的内容，支持切换移动换和网页端展示。
左侧下方一个输入框，输入秘钥下方一个开始排版按钮。
```

![](img/13984f5f93c674d31a53ec869db53b5d.png)

![](img/60b525c4a74187b1e05a8bb47f9ed8a3.png)

![](img/7b3032c277199547197c95bd28929c5b.png)

![](img/8b7881a16e9c07a724d1c2956f178b18.png)

![](img/65e063f4330053b6084117ea318334bc.png)

![](img/064e33a8ab7f7659ec72f93138a1ebad.png)

![](img/2ceadba2acb8bd27a3ddb84825bbc95d.png)

![](img/5e9d9c8eab503f57d4347341bee605e6.png)

![](img/98f1bf329a5bb02cfae029826a7ff0a4.png)

![](img/67444e5bf0510a07d94114475a13aa3a.png)

```
##需求描述

- 制作一款AI排版助手网页，使用html+css代码实现
- 页面样式参照图片
- 用户在左侧粘贴原文自动解析为markdown，支持上传markdown文件读取内容
- 左侧下方输入框中输入key，对应下方模型curl中的 [sk-*****] 内容
- 点击开始排版后，将输入框以及用户待排版的markdown内容带入到curl中，请求API
- 流式返回内容展示在页面右侧，进行markdown渲染

## 技术要求
- 请使用HTML、TailwindCSS和少量必要的JavaScript
- 引用Tailwind CSS（v3.0+）通过CDN
- 页面需完全响应式，在移动设备和桌面端都能良好显示

## 图标要求
- 使用Font Awesome或Material Icons等专业图标库 (通过CDN引用)
- 避免使用emoji作为图标替代品

## 设计风格
- 采用圆角布局
- 主题色调使用莫兰迪色系，避免强烈的视觉刺激，淡雅高级
- 增加留白、毛玻璃、半透明设计元素

## 模型调用

curl --request POST \
  --url https://api.siliconflow.cn/v1/chat/completions \
  --header &#x27;Authorization: Bearer sk-pyqheppemcwbazcwzfcssqrtxnkbvqntqooepmalpzngopud&#x27; \
  --header &#x27;Content-Type: application/json&#x27; \
  --data &#x27;{
  &quot;model&quot;: &quot;deepseek-ai/DeepSeek-V3&quot;,
  &quot;stream&quot;: true,
  &quot;max_tokens&quot;: 8000,
  &quot;temperature&quot;: 0.7,
  &quot;top_p&quot;: 0.7,
  &quot;top_k&quot;: 50,
  &quot;frequency_penalty&quot;: 0.5,
  &quot;n&quot;: 1,
  &quot;messages&quot;: [
    {
      &quot;content&quot;: &quot;你是一名专业的文字排版大师。请按照以下排版规范，重新排版我提供的文本内容，输出为markdown格式：
1. 数字、英文与汉字之间空一格，如：今天是 2023 年 12 月 25 日
2.高信息价值的金句，使用加粗格式
3. 使用中文引号「」代替英文引号 &quot;&quot;
4. 段落控制在200字以内，超出字数分段，段落间空行
5. 标题与标题之间、标题与正文之间均空一行
6. 标题层级格式[注意标题需要使用markdown格式分级，例如一级标题为# 一、]：
    - 一级标题：一、二、三、
    - 二级标题：一）二）三）
    - 三级标题：1、2、3、
    - 四级标题：1）2）3）
7. 仅输出排版后的内容，仅做排版，不修改原文的具体内容
请帮我重新排版以下文本，使其符合上述规范：

[用户需要调整格式的内容]&quot;,
      &quot;role&quot;: &quot;user&quot;
    }
  ]
}&#x27;

```

![](img/0538688436c225d91b442958a88775be.png)

![](img/d6170355c4f45b7721a3659bf62d02cd.png)

![](img/9ba73f0855596d10306d13352d5c1f41.png)

![](img/556ea22b33541fbb56b645f881554219.png)

另一份代码：

[index.html](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/RukDbLEtPoCK92xRhP9cFS9hnbR)

作者：林，AI 开发知识库运营者。
