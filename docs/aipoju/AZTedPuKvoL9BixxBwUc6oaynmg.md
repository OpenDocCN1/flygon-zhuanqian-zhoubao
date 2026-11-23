#  Mj 画头像的技巧

> 来源：[https://f3r75d0mct.feishu.cn/docx/AZTedPuKvoL9BixxBwUc6oaynmg](https://f3r75d0mct.feishu.cn/docx/AZTedPuKvoL9BixxBwUc6oaynmg)

#### 3D 卡通头像

第一个要分享的是卡通头像。首先跟大家强调下：

1.  我基本上把国内国外的生成头像教程都看过，并试过一遍，还跟 Midjourney 社群的人也交流过，我的理解是，以目前 V5 的能力，不管你如何调整 prompt ，想用垫图方法生成一张非常像原图的图片，基本靠运气，当然我们可以通过换脸插件来完成

1.  各位在学习的过程中，如果发现生成的图片不像原图，也不需要气馁，这是正常的

在 prompt 里加上原图链接（建议使用证件照，或者背景比较单一的照片，这样成功率会高一些），然后用我前面提到的框架设计一个 prompt：

最后，还有三个技巧：

1.  如果你生成的照片并不像预设的照片，可以在四张图里，挑一张比较像的，然后点 V（Variation），让模型继续生成，再继续挑一张像一点的照片，然后继续生成新照片，直到出现一张比较像的

1.  第二个，我觉得很神奇，如果前两个方法你都试过了，你生成的图片还是跟原图不像，那就在 prompt 里加上「wear glasses（戴眼镜）」，真的很神奇，我只要加上戴眼镜就像非常多，如果你原图戴眼镜了，你试试在参数里加个--no glasses，你会得到一张更不像你的图

![](img/666fb04cf255c399eeef52ed1d35adb2.png)

#### 技巧：多参数同时使用

在使用垫图的方法生成头像时，我发现问题是「文字权重比图片权重高」，导致其生成的图片不像原图，iw参数在 V5 里最多提升图片权重到 2，所以提高该数值可以进一步降低文字的权重，但如果太高我们的提示词就不起太多作用了，也不能太大

然后我就是通过加入 s 参数，发现的确好了很多

如果生成的图片还是不像，你可以在--iw 1.2 基础上，再加一个参数 --s 200 ，注意同时用两个参数时，中间不要有逗号

我想通过这个案例告诉大家，多个参数一起使用，有可能会形成合力，进一步放大模型的能力，未来有新的参数能力，不妨也想想有没有可能一起用

#### 动漫风头像

与 3D 卡通头像一样，主要的修改是在图片风格上：

![](img/ac8b01fdc586772a5b9c81582bfdc56b.png)

#### 赛博朋克头像

这是我最喜欢的风格之一，也是只需要改一下风格和背景即可：

![](img/9892def7d05ab577b7eeebf9f1081a0e.png)

#### 使用 Seed 参数对图进行二次修改

关于Seed种子的介绍可以参考前面教程

然后我修改上面的赛博朋克头像的 prompt，将其背景改为 China Town，此时需要注意：

+   新的 prompt 并不是只改 background，你需要将之前的 prompt 都带上

+   prompt 仅修改 background 的部分

+   最后带上 seed 参数

以下是我的案例：

原 prompt：

```
{img url}  avatar, cyberpunk robot face, holographic VR glasses,holographic cyberpunk clothing, neon-lit cityscape background, Cyberpunk, by Josan Gonzalez --s 500 --iw 1
```

新 prompt（seed 码只是示例，你要填写自己的 seed）：

```
{img url}  avatar, cyberpunk robot face, holographic VR glasses,holographic cyberpunk clothing, China Town background, Cyberpunk, by Josan Gonzalez --s 500 --iw 1 --seed 1832124166
```

以下是生成的效果，可以看到，背景就可以换了，中国风的赛博朋克

![](img/36b87fecec9770dac8d6296dd47408bd.png)

#### 技巧：善用blend功能

这个技巧，说实话，我感觉不能称其为技巧，但这又是一个 Midjourney 非常重要的工具，我在基础教程中就已经介绍过了

![](img/89e746dd6808bc804f2c2026b42d7ec1.png)

我觉得它真的很适合做头像，将自己的头像跟另一张图片融合一下，就能生成一张不错的图，方便又快捷