# 用 Flux 训练私人 AI 人像，逼真到好友误以为我快举办婚礼了

各位朋友，我是XXX。

最近提到开源 AI 作画，SD 似乎不再是大家关注的焦点，大家都涌向了 Flux。可以说 Flux 现在是开源图像生成领域里最强的选手之一，尤其是在人物面部渲染方面，写实程度极高，老牌的 SD 都望尘莫及。

用 Flux 最省心的地方在于，只需打开浏览器即可操作，既不需要高性能电脑，也不需要编写复杂的代码。

本期我来教大家如何在 Flux 里训练 LoRA，制作属于自己的个人 AI 形象，效果绝对让你大开眼界。

我亲自测试了一次，把手机里的自拍照扔给 AI，大约 20 分钟后，一大堆创意十足的图片就生成出来了，我全程担任主角，效果非常赞。

![](img/a9e9aa84b41e3f6020a54d1dbb976ee0.png)

最经典的一次，我把一张 AI 生成的个人写真发给朋友，他当场问我：“你快结婚了吗？”他完全没看出来是 AI 作图。🥲

接下来我会手把手教你如何微调 Flux，让它为你生成专属 AI 图片。保证又好玩又简单，让你兴奋得想跳起来！

如果你对 Flux 还不太了解，没关系，可以先看我之前写的这篇文章：

[120 亿参数背后，Flux.1 如何击败 AI 绘画界的三巨头？附免费使用方法](https://esouqpttmy.feishu.cn/wiki/Ox9twv1yTi1l1Skc4vyc3HjtnOd?from=from_copylink)

动手之前，请准备好以下东西：

+ 至少 10 张本人清晰照片
+ 一个 Replicate 账号
+ 支付训练费用的渠道（境外信用卡💳，大约 2 美元）

准备齐全后，我们就正式开始。

![](img/78e73fd0c558267db9a6e84b5ba2b3f3.png)

# 使用 Replicate 微调 Flux 训练 LoRA

## 第 1 步：收集训练用照片

第一步是准备训练素材，至少搜集 10 张自己的照片。

+ 这些照片要把脸部拍清楚，角度和光线最好多样化，这样 Flux 有更多内容可学。
+ 格式可以是 WebP、JPG 或 PNG。
+ 最好用高清图，分辨率至少 1024x1024。
+ 文件名和长宽比随便。

![](img/2302853b99010f1c581e3a0105a28f1a.png)

记住，角度和光线越丰富，效果越好。不过图片越多，训练耗时也越长。

收集完毕后，把图片打包成 zip 压缩包（不需要密码），文件名随意。

## 第 2 步：设定独一无二的激活词

生成图片时，提示词里必须用一个独一无二的“激活词”来做标识，这一点很关键。

别用“人”或“狗”这种泛指词。建议用自己的名字，比如“metafeng”，作为激活词。

选激活词要注意：

+ 必须独一无二，比如 MY_UNIQ_TRGGR，长度不限。
+ 不能是任何语言里已有的词，像 dog 或 cyberpunk 都不行。
+ 不能是 TOK，否则和其他微调模型混用会冲突。
+ 大小写不敏感，但用大写字母能在提示词里一眼看出是激活词。

确定激活词后，请务必保持唯一性，训练完模型之后后面都会一直用到。

## 第 3 步：开始训练 Flux 图像模型

重点来了：**训练模型**。登录你的 Replicate 账号，在“探索”标签页里找到“flux-dev-lora-trainer”。

![](img/6dfd06566a2daad00050298b31021728.png)

进入“**创建训练**”区域，设定模型目标。可以沿用已有模型，也可以新建一个。

![](img/b545bc3d4e362b7888886230e3677c7b.png)

本例中，我们新建一个名为“metafeng-flux”的模型，用自己的照片训练。记得把可见性设成“私有”，防止其他用户访问。

![](img/ede81d9ab07148ec7b1644d4ddaef53a.png)

在“输入图像”部分，上传包含训练照片的 zip 压缩包。

![](img/e2999497f07f7e1a4303c7c9a8c9c9f0.png)

接着，填入第 2 步选好的激活关键词。

![](img/1d2ccc1345af2573401b5552326813b6.png)

其他字段保持默认，然后点击“创建训练”按钮。

![](img/63f714f56c55fd44bc8f2759078bde9f.png)

注意，不添加付款方式的话，训练不会启动。

![](img/e4c158fec7fbc069541bd7dfd185bf32.png) ![](img/13442beab68f5f1b3ab103babb456a73.png)

付款环节可能需要虚拟信用卡。

![](img/ac2ac6b4699874a31ae3cea3a3ddc21f.png)

训练结束后，你会看到成功状态和下面这条消息：

训练大约需要 20 分钟完成，具体时间取决于队列长度。想看进度，去“训练”页面，选中正在训练的模型即可。

**模型训练中**

![](img/4a2997ec8638c428512b91187c9d6192.png)

**22 分钟后，训练完成！**

![](img/55be5c1dc5d3235a9f0d2638a94d1755.png)

> 训练成功！现在你可以在网络游乐场里运行模型，了解更多关于训练模型的信息，或者开始通过 Replate API 进行预测。

现在可以对微调后的模型做测试运行了。点击“运行训练模型”开始。写提示词时，记得加上激活词，比如我的 metafeng，这样才能在绘图时触发训练好的 LoRA。

# 制作定制图片

现在可以开始生成定制图片了。先来看个例子：

> Prompt: metafeng, wearing a tuxedo posing for a magazine in a red carpet show, the room is well lit, he’s facing the camera, fhalf body shot
> metafeng，身穿燕尾服，在红毯杂志秀上摆姿势，房间光线充足，面对镜头，半身照

![](img/85736ae1cfa26b99e6d823bd031f4697.png)

第一次看到这张照片，我又惊喜又开心。看看这逼真程度，跟我脸的相似度有多高。既离奇又搞笑，同时也令人惊叹！

![](img/0b07d8e0c7033a2ac9c127e37a2b01f1.png)

动作完美复刻了训练集里的一张形象照。

下面还有几张：

> Prompt: metafeng, studio photoshoot, wearing white polo, and black pants, smiling
> metafeng，工作室写真，穿白色 Polo 衫搭黑色裤子，面带微笑

![](img/4d3aeb1079708d398398a747811b70f3.png)

> Prompt: metafeng, in a white oversize T-shirt posing for a brand shooting in front of a skyblue backround, full body shot
> metafeng，穿白色 oversize T 恤，在天蓝背景前拍品牌全身大片

![](img/59c325d265199839732a8ca88f8c4692.png)

当然，也有翻车的时候，硬生生把我“变性”了，变成了一个娇滴滴的妹子……

![](img/027de82eb303ddcb48b101ddf1298e60.png)

> Prompt: metafeng, In the office, sitting in front of the computer, thinking carefully
> metafeng，办公室里，坐在电脑前，认真思考

![](img/c426f68a26ea77d68ff7fae0fd8ba8df.png) ![](img/a6d6fa410de86cfae855ecdf288f3f4d.png)

Flux 的表现让我大吃一惊，我也没想到效果这么好。整体画面和文字描述简直完美匹配，主题和想法几乎完全一致。最厉害的是，手部画得非常完美——手部可是很多 AI 绘画工具的老大难！

你是不是也跃跃欲试？赶紧试试不同的提示词吧。别害羞，大胆玩起来！我懂你的感受，这东西太上瘾了，一不小心就出了一大堆图。

**想看生成历史**，去“预测”标签页，点击 ID 链接。

![](img/debe0ac5bf6751063a2ebe03f1eceb66.png)

你也可以通过 API 调用这个模型，把它集成到自己的应用里。下面是 Node.js 示例代码：

```
import Replicate from &quot;replicate&quot;;

const replicate = new Replicate({
  auth: process.env.REPLICATE_API_TOKEN,
});

const output = await replicate.run(
  &quot;metafeng/metafegn-flux:4636fa811036020fae1d96f39454a55cafXXXXXXXXX&quot;,
  {
    input: {
      model: &quot;dev&quot;,
      lora_scale: 1,
      num_outputs: 1,
      aspect_ratio: &quot;1:1&quot;,
      output_format: &quot;webp&quot;,
      guidance_scale: 3.5,
      output_quality: 90,
      prompt_strength: 0.8,
      extra_lora_scale: 1,
      num_inference_steps: 28
    }
  }
);
console.log(output);
```

# 赚钱方向

**定制服务：**利用 Flux 强大的图像生成能力，可以为用户提供个性化图片或艺术作品。服务对象可以是个人、企业或品牌，通过独特图像创作盈利。

按图像复杂度和数量收费。比如每张定制图固定费用，或按项目规模报价。也可以提供不同套餐：基础套餐（少量图片）、高级套餐（更多图片和定制需求）、专业套餐（复杂图片和高级定制）。

**API 集成：**把 Flux 模型 API 集成到其他应用或服务中，提供图像生成功能，通过 API 调用费盈利。这样可以把 Flux 能力扩展到更多平台和应用。也可以在对应应用上推出会员订阅，用户选择不同计划，获得高级功能和更多图像生成选项。

**联盟营销：**推广相关 AI 工具获取推荐佣金。比如我们刚才用 Replicate 微调训练需要国外信用卡，而我推荐的 wildcard 信用卡，充值方便，支持支付宝直接充值付款。每邀请一个新用户，可赚 2 美元。提现很快，点击“奖励提现”直接到支付宝。

![](img/58bb01130197bec6c9be38ce7359eb4b.png)

还能充值常见 AI 工具，比如 ChatGPT、Claude、Midjourney 等。

![](img/ade9fbf7c1db2a01664257824ad86927.png)

# 总结感悟

总的来说，用微调后的 Flux 模型生成自己的照片太有趣了！而且只训练了 1000 步就能达到这种效果，又快又便宜，花 2 美元就搞定了。结果真的很棒，跟我长得特别像，也跟提示词描述很贴合。

不过提醒一下，本文用的是 DEV 版本模型，不是 Pro 版。如果想要更强大的图像生成效果，Flux Pro 是首选。它在遵循提示词、画面质量、细节表现和多样性输出上都更出色，比 Dev 版强很多。所以想要更好的图片，选 Pro 版没错！
