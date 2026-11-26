# 八、实战：用 Stable Diffusion 制作插图绘本

梳理完 ControlNet 各类模型后，我们已经掌握了一些有趣的创作基础。本节将带你用 Stable Diffusion 做一件有意思的事：制作一本带插图的小故事绘本。

## 1. 让角色面容保持一致

在动手制作绘本前，先认识一款非常实用的 ControlNet 模型——Reference only。它的作用在于：即便换掉人物姿态、更换场景或重新构图，角色的面部五官与发型仍能被稳定保留，形象高度统一。听起来是不是很厉害？

在 AI 作画中，要连续输出“同一个人”向来不容易。常见手段是固定 seed 值，或专门训练该人物的 LoRA（后续章节会说明 LoRA 是什么），但实际成果往往不理想，过程也比较繁琐。

Reference only 正好攻克了这个难题。下面用实例看看它的表现，我们先画一张女孩的形象。

**正向提示词**

best quality, masterpiece, ultra high definition, photorealistic, 1girl, long hair, stockings, strolling down the avenue, Makoto Shinkai

**反向提示词**

deformed, bad anatomy, disfigured, poorly drawn face, mutated, extra limb, ugly, poorly drawn hands, missing limb, floating limbs, disconnected limbs, malformed hands, out of focus, long neck, long body, mutated hands and fingers

生成结果是一幅新海诚风格的插画，这种动漫美学非常合我的口味。

![](img/325b30de35472adb463f68028afd58de.png)

接下来，试用 ControlNet 的 Reference only 功能（**温馨提醒：请先更新镜像**），将正向提示词改为“在海边坐着”，反向提示词不变。更新后的正向提示词如下：

**正向提示词**

best quality, masterpiece, super high resolution, realistic, 1girl, long hair, stockings, sitting beside the ocean, Makoto Shinkai

**反向提示词**

mutated hands and fingers, deformed, bad anatomy, disfigured, poorly drawn face, mutated, extra limb, ugly, poorly drawn hands, missing limb, floating limbs, disconnected limbs, malformed hands, out of focus, long neck, long body

把第一张生成的图当作 ControlNet 的参考图片。需要设置的参数如下：

![](img/02202e46f7be1c9a2ab2898199b969f6.png)

红框标出的参数均需勾选。参数配置完成后，直接更换提示词：

![](img/1d64f23db874339b4790e7a60db85b35.png)

看看最终生成的效果，是不是面容和发型都非常接近？可以发现，尽管服装、姿态和背景都不同，但脸和发型高度一致。若想让穿着也保持统一，则需要在提示词中详细注明衣服的颜色、款式和风格。

![](img/74cbb56ceef6b6f8545d9e760f83f539.png)

有了稳定的人脸，再配合不同场景，就能生成连贯的画面系列，比如漫画分镜或虚拟角色形象，创作空间大大拓宽。

## 2. 制作一本AI插图绘本

既然 Stable Diffusion 能够生成固定人脸，用它来制作故事绘本也是可行的。下面开始实操。首先，请 ChatGPT 帮我们构思一个故事。

**给 ChatGPT 的指令**

你是一位小说家，请以“快乐的都市少女”为主题，创作一篇约 200 字的短篇故事，内容要蕴含人生哲理。

**ChatGPT 返回的内容**

在繁华喧嚣的城市里，住着一个叫小雨的快乐少女。她穿着色彩鲜艳的衣服，笑容像阳光一样灿烂，总能给周围的人带来欢乐与希望。

小雨每天轻快地走在拥挤的街道上，对生活充满好奇，总能发现身边微小的美好。她喜欢与陌生人攀谈，用温暖的话语点亮他人内心。

有一天，小雨遇到了一位对生活失去信心的中年人，他显得十分悲观。小雨安静地听完他的倾诉，然后微笑着说：“每个黑暗的角落里，都藏着一道光。试着去寻找，你会看到生活的美好。”

中年人不解地看着她，但小雨没有停下脚步。她继续传递快乐和希望，给身边的人带去温暖。渐渐地，人们开始重新审视自己的生活，发现了被忽略的美好。

在小雨的影响下，那位中年人逐渐走出悲观情绪，重新找回了对生活的热情。他悟出一个道理：快乐不取决于外界环境或他人，而是源于内心的态度和选择。

故事梗概已经确定，接下来为每一段情节生成配图。

masterpiece, best quality, ultra high definition, realistic, Modern City, bustling city, Makoto Shinkai

![](img/4711762a1f379b36fba50fbaeb31db06.png)

繁华都市里的一天

有一个叫小雨的快乐少女，她穿着鲜艳的衣服，笑容像阳光，总能给身边的人带来欢乐和希望。

masterpiece, best quality, ultra high definition, realistic, cheerful girl in a bustling city, skirt, pink outfit, black stockings, sunny weather, Makoto Shinkai

![](img/b5beee49dd7c484acec6d20f7e116208.png)

小雨每天轻快地走在拥挤的街道上，对生活充满好奇，总能发现身边微小的美好。她喜欢与陌生人攀谈，用温暖的话语点亮他人内心。有一天，她遇到了一位对生活充满失望的中年男子，他显得十分悲观。

![](img/24442945beca3869d7d597e6a4f24a11.png)

小雨安静地听完他的抱怨，随后微笑着说：“每个黑暗的角落里，都藏着一道光。试着去寻找，你会看到生活的美好。”

![](img/5ed27537e392a7f348c7d8fdbe74ee8a.png)

中年人不解地望着她，但小雨没有停下脚步。她继续传递快乐与希望，不断给周围的人带去温暖。渐渐地，人们开始重新审视自己的生活，发现了被忽略的美好。

![](img/35a4a07d9a54c6b51856c53cc24a394c.png)

在小雨的影响下，那位中年人逐渐走出悲观情绪，重新找回了对生活的热情。他悟出一个道理：快乐不取决于外界环境或他人，而是源于内心的态度和选择。

整个故事就此结束。剧情方面还算平淡，如果精力允许，完全可以打磨出更精彩的情节，并搭配更出色的插图。

虽然 ControlNet 的 Reference only 模型能够生成动作连贯的人物，但要制作一本高质量的故事绘本，并非易事。比如，我曾想生成女主角与中年男子并肩而坐的画面，尝试了几次都没有令人满意的结果，最后只能放弃。

不过，无论如何，能够让 AI 输出人脸一致的图像，本身已经是巨大的进步。