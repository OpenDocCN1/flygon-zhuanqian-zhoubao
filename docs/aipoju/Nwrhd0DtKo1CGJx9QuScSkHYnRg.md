# 看完全网疯狂转发的拼贴动画，我用谷歌Flow试了下，彻底不想手动加特效了

> 来源：[https://xiyangshiai.feishu.cn/docx/Nwrhd0DtKo1CGJx9QuScSkHYnRg](https://xiyangshiai.feishu.cn/docx/Nwrhd0DtKo1CGJx9QuScSkHYnRg)

![](img/c48273c60a39f7314fd4b60c33fc5807.png)

最近网上有种可爱拼贴动画非常火，看着很好玩，也非常适合放在口播里面作为背景。

大家直接先来看看效果。

![](img/e0170fd67ad9391267cd14f9b269d2f1.png)

[公众号横屏对比_原视频_vs_Gemini_Omni_带字幕_1080p.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/LZHEb3Tv7o4DUqx9Rt8cmTlMnY0)

大家也看到了，这条视频最开始什么都没有，就是一段普通口播。

但是能加这种很多特效，如果靠人工剪辑可累了，用谷歌Omni生成，一个提示词就搞定，而且制作成本超乎想象地低。

**这就是我珍藏了好久的AI视频制作工具 Google Fl**ow做出来的，一般人我不轻易告诉他！！！

![](img/dac53f300d0ebf7ed93875e0b83afc5b.png)

今天这篇文章给大家好好分享谷歌Flow的玩法，除了口播特效，我还用它做了海外AI短剧和广告，才发现Flow远不只是一个视频编辑工具。

# 口播拼贴动画

老虎不发威，咱还真以为谷歌是小卡拉咪，每天只会Good Morning。

![](img/0a6d145c1097de5eae4831d50dde2fe3.png)

前几天DeepSeek创始人梁文锋罕见露面，在投资人大会上长期很看好谷歌。

而虽然我们C端用户从去年的谷歌纳米香蕉图片模型，之后就没有被谷歌惊艳过，甚至很多人开始遗忘，这个曾经被誉为御三家的堂堂Gemini，现在也被月之暗面kimi k3冲击着。

别的不说，谷歌的多模态还是挺强的，我们这个口播拼贴动画，核心是谷歌Omni模型的视频编辑能力。制作步骤也很简单。

第一步，我们在pinterest中搜索collage（贴纸的意思）。

![](img/61dc45d0d6cdf57b83617e293d773400.png)

选择几个你觉得不错的图片，下载到本地。

第二步，丢给GPT或者是Kimi，让它给我们反推图片的风格。

这里我们可以把口播文案内容也放进去，能够让这些特效精确到每一句话的内容。

![](img/6c527cdae1736f853efd5babefef7fa4.png)

提示词我也放在这里了，大家需要的话自取即可，可能会看到很多博主提示词写得很长，可能会好点，但我这个效果也基本够用了，还是取决于模型本身的能力。

```
你要帮我拆解这些拼贴画的元素，我要一个可以输入给Gemini Omni的提示词，我会有一个口播视频，口播内容是 &lt;现在你看到这种可爱的拼贴动画 
完全是AI生成的 
你只需要录好一段口播视频 剩下的美术设计
抠图和动画AI全都能搞定
真正帮你实现口播自由&gt;，到时候我希望这些内容会在我口播后面一直有这样类似的拼贴动画 生动形象
```

这样我们就有 谷歌Omni 视频编辑提示词了。

![](img/98117913b7d634570b04605682fb79a9.png)

粘贴到我们的谷歌Flow里面即可，几分钟后就能生成好。

![](img/4b332262cf5ba0a4bb7cb049aafcfa3d.png)

不过这里有几个注意事项我想跟大家说。

第一个是Omni单次能编辑的视频时间不超过10s，所以我们要么提前处理素材，将口播视频变速到10s内，要么就裁剪长的片段。

第二是不建议原视频素材就带有字幕，Omni的中文字幕保持能力效果不好，我之前把有字幕的视频放进去，生成后视频中文字幕改变了。

![](img/dd1905a4ff4d093ff77ebbf2a8b4a69f.png)

[MTVideo_1_1080p_202607241714.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/OqpybIFZsoW6ilx17ZZcYWOTnqb)

我们可以再横向扩展，你的视频想要的任何特效，几乎在Omni这里都能生成，这就有很多可以玩的了，大家也可以发挥自己的想象力，比如下面的手绘涂鸦风格和3D动画风格。

![](img/29eaac6977716717d0da82f2196c7514.png)

[Omni_手绘涂鸦_vs_3D动画_横屏对比_带字幕_1080p.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/KsSAbPeqjodvDgx61jncH769nOb)

而且一次消耗20积分，一个月谷歌pro会员是有1000多积分的，所以生成50个还是没什么问题，足够我们日常使用，如果量大大不了多用几个号或者升级订阅。

# 海外AI短剧

除了上面展现的视频编辑能力，Flow还非常适合做海外AI短剧。

咱们国内很多AI视频模型，做海外的AI短剧总感觉会差点意思，有点水土不服。

但是谷歌Flow里面的Omni模型不会，从生成的人物角色长相这块，就比较欧美。

我用它做了一个海外AI短剧，可惜它现在还不能自动剪辑，所以我用OpenChatCut拼起来了，大家先看看大概的效果。

![](img/5fa4a495d5ba407b73191e03803e26b8.png)

![](img/2249ad8c952f3807e7ae4ff7b420dacb.png)

[Werewolf_Realistic_Final_SourceRes.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/CxWubG9p3osp6oxM7iTcTjEtnYb)

我们是直接把剧本丢给右侧的Agent，让它开始给我们生成角色资产。

![](img/92b38cc8d5d84f919619da35b275b3c7.png)

每一个角色会生成四张图片，我们可以挑选，点击收藏。

![](img/4dd4496a1510130dd0bda7a82cca6aff.png)

角色生成好之后这个Agent会生成场景，但我们如果用工具的话就都在那里面生成了。我们这他给我生成了一个九宫格，看着没什么大毛病就可以接着生成视频。

![](img/773d63f56c7640cc3c8b68bc4fe7a487.png)

当你有清晰的剧本，有更具体的分镜脚本之后，基本上就是跟他对话生成就行，但是有一个缺点就是这里经常容易审核不过，像画面中出现小孩，血腥暴力等等，这些我们在剧情、提示词这块就都需要注意，换一种别的表达形式展现。

# 广告片

第二条片子，我们准备拿一个运动饮料来做广告。

![](img/18965968087824e00d305bb5c13f9ae8.png)

先写了一个简单的15s广告但是由于omni一次只能生成10s，所以要么加快节奏要么单独生成几段，后续自己去剪辑。

做产品广告，前期主要是要有视频脚本跟产品图。

![](img/eddb0a6a328edd4bf837694c287202a2.png)

如果直接在Agent里面让他继续，可能会继续生成多宫格图，然后再用宫格图生成视频。

![](img/9c6dae08351c73716e5b0876abda1620.png)

缺点是用Omni生成分辨率太低了，默认只有720P，即使在Flow里面高清化1080p，变成下面这样也会有点模糊，所以高质量的还是可以用Veo更高清版本。

![](img/610f087d7345f8431e8eb76181f3ba0d.png)

[Animate_stadium_energy_drink_neon_202607242219.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Po9NbMhFsoPiatxN49LcpQZ8n0c)

AI视频模型效果这块咱们国产不输谷歌的，像可灵和字节Seedance，现在都有4k版本的视频，清晰度很高，且动效很好。

但这个Omni现在在Flow上面用相对来说会更便宜，适合我们广告脚本的快速预演。

# 其他工具

除了前面看到的Agent和图像、视频生成模型外，Flow里面还有非常多的工具，能够去处理针对性的场景，不仅能用谷歌官方的，还能用社区或者是自己创建的工具。

![](img/1e7569c47835732982f2a113aad1f8aa.png)

## Stroyboard Studio

我们先聊聊Stroyboard Studio。

Storyboard Studio是一个很好的生成海外AI短剧故事的工具，分为三大模块：故事脚本、资产和分镜图片。

![](img/5385771be4eae1ecfbadae970cf14f1c.png)

脚本这块我们可以把外面的文件导入或者粘贴文字，在这里面点击下面Agent的智能体会优化。

![](img/fab38b695dbb4768a0645b14a33d621b.png)

资产部分则是包括角色、场景和道具，在我们前面确定好画风之后，后续生成的这些资产都是统一的。

![](img/b595373a600e48cfccb0119b4222a1d2.png)

角色主要是三要素构成、包括人名、视角描述、衣服与配饰，不满意可以重新修改提示词。

![](img/b11ab545294ed278138fe45761196509.png)

场景则是修改名称、视觉描述和时间，白天和晚上是不一样的。

![](img/f7d4ab4782eb599bfbf3da514cdb6114.png)

我单独放大场景图，发现这种默认的效果还可以，比较符合3D卡通风格。

![](img/f0fc58223fdb8f8040b5a5bddc70fbca.png)

道具则就比较简单了，光是名称和视觉描述也足够了。

![](img/e5c399146e2b694b5b19753ef5ea594a.png)

然后就是开始生成场景，他这里面也是直接内置好了提示词和对应的角色，我们点击自动生成，如果有一些内容过审不了，则就再用别的AI对话工具优化即可，在这里都是用纳米香蕉2生成的，速度很快，且也方便进行角色的编辑。

![](img/9410e4cc2f07d4db2522222f562fd1f4.png)

我还挺喜欢这种3D动画风格的，就是这个女主角有点像英雄联盟的皎月女神哈哈，我玩联盟手游很喜欢玩这个英雄。

![](img/16ab1a4d8df3c6c60af2eb8cbc4f6882.png)

当然，如果你后续想用别的风格，这里也是很方便的，已经内置了3D动画、粘土动画、概念草图、写实风格等等，自定义风格也只是添加对应的文字描述就可以增加。

![](img/fb948d5cccb02e8b593dc2f9a8b0a269.png)

等到这些场景图都生成好了，我们点击完成就会是生成场景图的情况，然后让Agent批量生成视频即可，就跟前面是类似的，只是这种情况Agent主要是通过图生视频，把一段一段的视频生成出来。

我建议大家这时候把对应的分镜脚本再发给Agent一遍，让它知道每个分镜生成多少时长，不然默认都是10s的，有点浪费，也不方便后续剪辑。

![](img/de92f67add707df1eda91af9d2cdddea.png)

所以最后我还是让OpenChatCut给我拼接好了，如果是真正做海外AI短剧，还是需要很多人工精细调整。

（这是视频封面，不要单独放到文章里）

![](img/27ae33d573c4bd9ff78c03c9d62d0f91.png)

![](img/af272a1ecafb3b0afd6e502906dff9c1.png)

[Forbidden Moon Mark - EP1 - Horizontal - No Subtitles.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/ZghNbnxzKoPO55xhNH1c7zMhn6g)

## Prompt Tree

这是一个通过树形结构去构造图片的工具。

![](img/90143448076338c30b6ba4d4edac899e.png)

像上面这种提示词，生成效果是这样的，好处我觉得是让我们写提示词有条理，适合去做复杂精细化图片的调整。

![](img/b8c83bf576ac434cd6d5f16953874636.png)

## 结语

相信通过前面这些内容，我们已经知道Flow的整体的应用场景和效果。

在这里我们能非常方便，几乎免费的用纳米香蕉2这种强大的图片模型，还有很多积分能够去生成和编辑视频。

图片生成和视频编辑的需求，用Flow还是非常顺手的，以及如果我们想要低成本入门学习AI短剧，尤其是海外AI短剧，我认为Flow是不二选择。

如果你对海外AI短剧、前沿AI工具及其应用感兴趣，欢迎持续关注我们~

注：文中展示的图片与视频结果，均基于 AI 工具生成，并结合人工判断完成，仅代表个人实际使用体验。