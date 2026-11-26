# AI绘画变现实操：Midjourney核心技巧拆解

大家晚上好，我是本期的分享人清风明月，同时也是AI破局俱乐部“大航海”绘画方向Midjourney教程的编写者。从前我在思科担任高级软件工程师，如今加入一家专注数据中心的高端以太网交换机芯片初创公司，主要负责配套软件SDK的开发。自三月份接触GPT以来，我便一直在学习并实践各类AI工具，Midjourney自然也在我的关注列表里。非常感谢AI破局俱乐部的信任，也感谢智程的邀请以及梦雅的主持。

想必经过这几天的学习，大家对Midjourney的基础操作已经有所了解。社群里的“破局精华帖”和“中标贴”中，涌现了不少利用AI绘画实现变现的成功案例。

今晚我将结合个人经历，剖析社群中部分AI绘画变现精华帖背后的逻辑，并聊聊如果要模仿复制这些案例，可能会涉及哪些Midjourney使用方法——也就是这些AI绘画案例背后的可能绘画技巧，涵盖反向推导图片提示词、微调、垫图、换脸、剖析提示词中的关键词、切换模式、局部重绘等内容，希望对大家有所启发。

[https://t.zsxq.com/12j8sezg3](https://t.zsxq.com/12j8sezg3)

[https://t.zsxq.com/12vUk5Z5i](https://t.zsxq.com/12vUk5Z5i)

[https://t.zsxq.com/124RNp9Zf](https://t.zsxq.com/124RNp9Zf)

[https://t.zsxq.com/127Sq5oxB](https://t.zsxq.com/127Sq5oxB)

[https://t.zsxq.com/123vZwp3X](https://t.zsxq.com/123vZwp3X)

通过以上社群精华帖可以看出，要想最终实现成交，首先得有流量；而要获取流量，就要尝试在各大平台打造爆款内容。爆款可以紧跟当下的热点话题，比如八月底的福岛核污水事件、六月初的成都太古里街拍；也可以围绕个人的强烈需求，如AI头像、四维彩超胎儿长相预测、二次元情侣壁纸、赛博机车男/女等。具体选择哪个方向，取决于个人的定位和意愿。初期为了练手，不妨先尝试上手容易、需求量大的AI头像、二次元情侣壁纸等图片。虽然单价不高，但作为练习并获得正反馈，是非常不错的切入点。

不管选择什么领域，定位好之后，第一步都是模仿当前市面上表现不错的爆款账号。如果博主没有分享相关提示词，而你又想用Midjourney模仿爆款图片的风格和内容，那么首先要用到的命令是反向推理图片提示词，也就是/describe命令。

比方说，我想分析一下这张由Midjourney生成的图片可能使用的提示词，

[PRE0]

/describe命令通过解析上传的图片生成四种可能的提示词，具体操作如下所示：

[PRE1]

上传文件之后，***记得点击【Enter】发送。*** Midjourney会将图片转换为如下图所示的4个句子，点击句子下方的1、2、3、4，可将对应的句子转为图片。而且，可以在弹出的窗口直接修改描述语，再点击则可生成图片

[PRE2]

这样就能获得相关的可能提示词。接着，根据推荐提示词并结合自身需求，重新将提示词输入到对话框，就能生成类似的图片。

如果根据推荐提示词生成的四宫格图片整体风格令人满意，但细节还不够理想，可以考虑使用微调技术。

比方说下面的示意图中有**V1/V2/V3/V4四个按钮，**

[PRE3]

这四个微调按钮用于生成与所选图像整体风格和构图相似的新四宫格。比如点击“V1”，则基于图1（左上角图）进行变化，重新生成新的4张。

如果根据推荐提示词生成的四宫格图片都不满意，或者想用同样的关键词多生成一些更满意的图片，可以使用“重复”按钮。

[PRE4]

点击刷新按钮后，等待一小段时间，就可以重新生成一批新图片，且不会覆盖原图。

有时候根据推荐提示词生成的图片与期望的图片仍有差距，这时可以把对标博主分享的图片作为参考底图，结合Midjourney的垫图功能尝试生成期望图片。

所谓垫图，就是找到一张合适的图片作为参考底图，加上文字描述，得到与图文相符的图像，从而快速高效地得到想要的效果图。这在制作头像时是必备的命令。具体垫图操作流程为：点击对话框的“+”图标，上传要作为参考的图片。

[PRE5]

鼠标停留在对话框，***敲回车键(Enter)上传图片***，很多朋友容易漏掉这一步；

[PRE6]

输入 /imagine 基础指令，将图片拖拽到对话框中，成功后会显示该图片的链接。***图片链接最后，记得空一格***，再开始敲关键词，完成后发送。

如果要求出图的风格、脸型等与垫图风格非常接近，需要在末尾添加垫图权重参数 – iw 2。垫图权重越高，越接近原图。默认权重为0.25。

[PRE7]

比方说，以刚才发的女孩图片为垫图，输入如下命令/image <[https://s.mj.run/1dV7bdFI454](https://s.mj.run/1dV7bdFI454)\>

a Chinese girl with long hair standing on top of a field, in the style of romantic soft focus and ethereal light, chen zhen, 32k uhd, he jiaying, dark white and light amber, quietly poetic, majismo --v 5.2 --s 1000 --ar 16:9

可以得到类似于这样的四宫格图

[PRE8]

如果只想根据女孩的脸部作为垫图，可以自己截图保存并上传作为垫图。用同样的提示词，/image [https://s.mj.run/vid43tKsoOk](https://s.mj.run/vid43tKsoOk)** Chinese ****girl with long hair standing on top of a field, in the style of romantic soft focus and ethereal light, chen zhen, 32k uhd, he jiaying, dark white and light amber, quietly poetic, majismo --v 5.2 --s 1000 --ar 16:9**

[PRE9]

输入同样的命令后可以得到类似于这样的图片

[PRE10]

顺便提一下，垫图功能还可用于基于真人制作AI头像，以及四维彩超预测宝宝长相等需求场景。

另外，使用垫图时，需要注意期望生成的图片与提供的参考图片风格要尽可能相近。如果差异度很大，要么从提供的图片中抠出脸部等关键部分作为参考图，要么更换一张图片，否则很难画出满意的图片。

所以在使用垫图作图之前，尽可能找一张高质量的正面图片。如果是画真人AI头像，可以让对方提供他/她认为最好的一张或两张图片。这样通过垫图方式生成的图片才像本人且不会难看。参考图越简约直观，AI理解起来越快、越准确；此外，还与出图要求相关，要求越少，效果越好。

在生成AI人物图片中，如果对人脸有特定要求，比方说尽可能像某个人的脸，除了常规垫图方法，更高效的办法是使用第三方插件insightface。使用insightface之前，需要先把insightface添加到自己的Discord服务器里：[https://discord.com/oauth2/authorize?client_id=1090660574196674713&permissions=274877945856&scope=bot](https://discord.com/oauth2/authorize?client_id=1090660574196674713&permissions=274877945856&scope=bot)。

这样在菜单里就会出现/saveid命令了。

换脸操作主要分两步：

第一步，使用/saveid命令，上传需要换成的目标照片（即真人照片），再输入一个名称作为标识。若要使用InsightFace进行换脸，通常情况下，提供的脸部图片和需要换脸的图片人物的角度应尽量一致。因为被换图片中的脸通常都是正脸，所以需要换成的图片中最好是正脸、无遮挡、比较清晰的。

[PRE11]

第二步，在之前Midjourney生成的图片中，点击右键的APP里的INSwapper菜单，就会将目标头像直接换到之前生成的图片中了。

[PRE12]

InsightFace与Midjourney的整合带来了巨大的创造可能，但也存在一些限制：如果原脸和被替换的脸之间的面部特征差异过大，换脸效果并不好。新版本已支持ID照片戴着眼镜，但为了更好的效果，还是要确保面部清晰无遮挡。免费用户每天可以执行50条命令，付费用户享有更多命令和其他高级功能，比如付费用户拥有高保真模式的权益，换脸后的图片清晰度更高。而免费版除了每天只能50点，还有每张图像替换一张脸的限制；如果一张图像中有多个人脸，则替换图像中最大人脸，而付费版每张图像最多可以替换四张脸。

刚才我们介绍了使用/describe命令反推对标图片可能的提示词，生成新图片不满意可以“重画”或“微调”，若仍不满意，可以使用对标图片作为垫图生成新图片，并加上–iw参数调整垫图权重；如果对脸有特定要求，还可以使用insightface插件换成目标图片中的脸。

在精华帖中可以看到，除了尽可能对标目标图片风格，还可以试着进行微创新。微创新的目的是避免过多的同质化竞争，因为你可以对标某个博主，其他人也可以对标这个博主；进行微创新能让观众粉丝审美不疲倦，形成差异化竞争。但也不必过量创新，毕竟粉丝是因你之前的爆款图片被吸引而来，若过量创新，可能会产生定位不清晰的感觉。

所以，利用Midjourney作图进行微创新，个人看来，主要是修改某些关键词或图片的某种风格即可。如何快速了解提示词中的关键字并修改关键字来重新生成新图片呢？这里要引出两条命令：一个是/shorten命令，一个是/prefer remix。

Midjourney v5.2模型新引入了shorten命令，用于分析输入的提示词中的关键字，并生成更简洁的提示词。比如用下面的提示词，可以生成一张美女图片。但哪些才是真正影响出图的关键字呢？

"A moody nighttime street portrait of a Chinese woman, lit by the warm glow of city lights and neon signs, her face partially obscured by shadows, a quiet and contemplative expression, conveying a sense of solitude and reflection, Photography, Fujifilm X-T4 with 35mm f/1.4 lens, --ar 3:2 --v 5.2"

[PRE13]

试着用shorten命令分析刚才的提示词，分析出Midjourney认为重要的关键字，并给出5个更简短的提示词。

[PRE14]

接下来看看/prefer remix命令，该命令用于让Midjourney切换到混合模式。

[PRE15]

[PRE16]

开启remix模式后，可以在原图提示词基础上修改相关提示词或参数。简单理解，Remix模式将基于原始图像，融入新的提示，从而实现局部修改图片的效果。

具体操作是，先打开remix模式，找到一张生成的图片，在四宫格图的情况下，点击V1/V2/V3/V4，或者点击单图修改，会出现一个弹窗，里面的提示词是原本的提示词，可以在这个基础上修改提示词。当我们知道某个图片提示词中的关键字，又在remix模式下使用微调来修改关键字，就能实现案例中提到的微创新了。具体操作如下：

[PRE17]

[PRE18]

[PRE19]

[PRE20]

如果需要关闭remix模式，直接重新输入一遍即可。

[PRE21]

前不久，Midjourney新增了局部重绘功能，也可作为微调的一种方式。具体操作如下：

当单张图片产出之后，下方会多出一个【Vary（Region）】按钮。

[PRE22]

点击按钮后会跳转出这个二级页面，左上角的刷新按钮用于重置画面框选内容，左下角的两个方形是框选工具，套索工具是更灵活的选择方式。选择之后，进行词语描绘，单击调整要改变的地方，比方说变换衣服颜色，或变换狗头。

[PRE23]

[PRE24]

[PRE25]

需要注意的是，局部重绘功能在图像的大区域（图像的20%到50%）上效果最好，该功能最适合在图片局部做微妙变化。改变提示词时，需要尽可能符合逻辑，比如在角色部位添加帽子，而不是添加非常不合适的东西（如森林里的海豚）。

最后一个讲解环节。想象一个场景：当以某张图片为底图，只希望生成的图片中头像与参考图类似，但背景图由自己去想象，甚至没有参考图片，脑海里只有少量几个关键字，该怎么高效写出相应的Midjourney提示词？这时候可以借助AI来生成更好的提示词。

比方说，可以在AI对话框中输入下面这样的一段话：

"接下来我会发一个Midjourney的万能公式给你，请你学习一下，如果你理解了，请输出【明白了】。公式是：<主体描绘 + 核心主体 + 主体动作 + 风格 + 光效 + 色彩 + 视角 + 质量 + 命令，下面是对公式中各个属性的讲解： 核心主体：人，如Young woman，Old male；动物，如Tiger老虎，Fox狐狸，Rooster公鸡；地方，如New York纽约市，Roman Colosseum罗马斗兽场，Stadium体育馆 主体描绘：Cute可爱，Gorgeous华丽，Mysterious神秘的，Full body全身 主体动作：“be doing”或“逗号+doing”，如“Peppa is reading the newspaper”佩奇在读报纸，“A girl,laughing, holding microphone”小女孩拿着麦克风大笑 风格：艺术风格，如Pixel art像素画风，minimalist极简主义；艺术家，如Pixar皮克斯工作室，Ghibli宫崎骏/吉卜力工作室；材质，如Frosted glass毛玻璃，Chrome metal铬金属 光效：Spotlight 聚光，Backlight逆光，Glowing neon霓虹灯 色彩：Warm color暖色调，Pastel color粉彩色，Dark Cyan深青色 视角：Closeup近景特写，Epic wide shot史诗广角，Low angle低角度仰拍 质量：Extremely detailed极为细致，UHD超高清，Realistic逼真 命令：图片尺寸“--ar [x]:[y]”，[x]为宽、[y]为高，如“--ar 16:9”、“--ar 3:4”；模型版本“--v [n]”，[n]为数字，目前版本有1~5，以及Niji>。学习完之后，我会输入一段话，我希望你直接按照这个顺序【主体描绘 + 核心主体 + 主体动作 + 风格 + 光效 + 色彩 + 视角 + 质量 + 命令】，把Midjourney的关键词写出来，注意不要添加解释性的语言，公式中的每个属性直接用逗号隔开，例如Young woman，Cute，reading the newspaper，Pixel art，Spotlight，Warm color，Closeup，Extremely detailed，--ar 2：3。你是否全部理解了？ Please write in English (US) language."

这时候AI就会回复我们类似于下面这段话：