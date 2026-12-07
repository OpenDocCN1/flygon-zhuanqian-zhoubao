# 不用🪜，Coze插件轻松调用Nano Banana





谷歌DeepMind此前推出的Nano Banana（学名Gemini 2.5 Flash Image），是一款图像生成与编辑能力相当能打的高性能模型。

这段时间它热度极高，下面这类手办图，你大概也在各种地方刷到过：

![](img/aefe7a6c645c50b43ecf7b3bf92d444e.png)

![](img/cf17a162511bcc111bfa328effc0c2ca.png)

操作路径其实并不复杂：把图片传上去，用浏览器访问 [https://aistudio.google.com/app/](https://aistudio.google.com/app)（记得先解决网络问题），再粘进下面这段提示词：

Use the nano-banana model to produce a 1/7 scale commercialized figure of the character from the illustration, rendered realistically with a lifelike setting. Set the figure on a computer desk, standing on a round transparent acrylic base with no lettering. Show the ZBrush sculpting process on the monitor, and put a BANDAI-style toy package printed with the original artwork beside the screen.

出图真实度很高，而且它还支持多图合成：

![](img/e77db60926974c90e7312aa83a565d11.png)

第一张是女生图，第二张是手办图，合起来就成了第三张——女生手里拿着那个手办。

拿它做电商主图，或者剪成产品介绍短片，成片质感都很在线。

问题也摆在那儿：要🪜、要英文提示词、界面全英文，新手看一眼就退缩了；就算是有经验的设计师，给客户交图交片时也得在好几个模型之间来回跳、反复写词，折腾得够呛。

于是我干脆做了个Coze插件。不用🪜，提示词也省了；如果客户那边要求走流程交付，还能直接封装成自己的工作流。

更多内容和工作流源代码，去飞书看：

[https://drgphlxsfa.feishu.cn/wiki/KpAWwOlnDiQnzxkGyrkcubGpnAf](https://drgphlxsfa.feishu.cn/wiki/KpAWwOlnDiQnzxkGyrkcubGpnAf)