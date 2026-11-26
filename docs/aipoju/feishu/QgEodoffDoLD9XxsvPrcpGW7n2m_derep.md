# AI绘画落地变现实操指南

> 来源：https://arhw4sutfj.feishu.cn/docx/QgEodoffDoLD9XxsvPrcpGW7n2m

## 整体玩法

**轻量路径**：优先使用Midjourney，主打卡通画风；真人置脸通常会略显违和。核心手法是垫图、保存ID、blend混合，单一方法效果不佳时，建议多种策略叠加。

**进阶路径**：用Midjourney快速生成图片，再导入Stable Diffusion完成置脸。置脸方案众多，instant id表现相对理想，但对硬件要求较高，显存建议12GB起。不想自行搭建环境的，可以租用【青椒云】，月租32元，可用时长25小时。

**线下摆摊**：设备推荐小推车，灵活流动摆地摊；摸透完整流程后，再寻找附近商铺落地。选择人流密集、年轻群体多的区域，更容易被接受。

## 设备选型

选用这款照片打印机的理由：它专门用于照片输出，机身相对轻便，打印质感不错，支持A4和6寸照片，也方便后续选购画框。

摆摊推车建议选用可升降桌面，适应不同使用场景。

> ⚠️ 注意事项

1. 地铁不允许带摆摊工具，电源最大不能超过两万毫安；
2. 要关注天气情况！第一次在户外摆摊，天气变化太快，在外面冻得直打哆嗦，临时跑回家又加了一件衣服；
3. 提前把位置选好。有些免费地点可能不让摆摊，有些地点可能被城管赶走；也有付费摊位，大概一天一两百块，提前去了解一下；
4. 招牌必须写得比较显眼，不然别人只会当你是照相馆！

## 操作流程与注意事项

## 各风格提示词合集

### AI证件照

制作卡通AI证件照头像的关键词公式为：证件照参考图 + 主体描述 + 风格类型 + 参数设置。

女生示例：Chinese girl with short hair smiling in suit, bright light, white complexion, long straight hair, ID photo with white background, frontal photo, professional photo --ar 5:7 --v 6.0

完整提示词如下：

（An asian girl with long wavy hair, big eyes, smiling face, wearing a black suit jacket, a white shirt, and a red tie, Identity photo portrait with a pure blue background, ）Disney style, Pixar style, pastel color,fine luster,gentered composition,3D render, Soft focus,oc,blender,IP,best quality, --ar 3:4 --niji 5 --iw 2

括号内是主体描述，可根据实际证件照，随意更换发型、穿着、背景颜色等。

iw参数用于控制生成图与参考图的相似度，数值越大，原图占比越高，可取范围是0.5到2。

女性常见发型关键词列表：

1、长直发 Long straight hair  
2、大波浪长发 Long wavy hair  
3、长卷发 long curly hair  
4、齐刘海 blunt Bangs  
5、丸子头 Top knot  
6、短发 Short hair  
7、双麻花辫 Two braids  
8、高马尾 high ponytail  
9、波波头 Bob cut  

### 王家卫电影感·繁花人像

特写人像提示词：

Medium shot,chinese movie poster,foreground photography, by Wong Kar Wai movie style,a young girl standing in the street,looking at the viewer,sonwing::1.5 ,[snow on her shoulder]::2 ,1990’s Hong Kong city,light faces,Rembrandt light, ranking back light, circular bokeh, omantic and elegant,night time city lights,high brightness, Shallow depth of field,night photography, light gold and crimson, soft-focus, warm ambiguous lighting, dramatic contrast, fragmented --ar 5:7

![](img/ee585e20b9308eb0548da959b559b2b2.png)

![](img/34d082fce1bff9c91f1daf7be2641969.png)

A beautiful woman stands by the window indoors and looks out. The interior decoration is grand and in the style of the 1990s and Hong Kong movies in the style of wong kar-wai, light red and dark amber, captivating lighting, bold contrast, rich hues, chicano-inspired,saturated color, film stills,batik,A slightly dim light --ar 5:7 --s 180 --v 6.0 --iw 2

![](img/4e3015f2b8b52eb617ad1559a115797b.png)

A beautiful woman stands by the window indoors and looks out. The interior decoration is grand and in the style of the 1990s and Hong Kong movies in the style of wong kar-wai, light red and dark amber, captivating lighting, bold contrast, rich hues, chicano-inspired,saturated color, film stills,batik,A slightly dim light --ar 5:7 --s 180 --v 6.0 --iw 2

![](img/840d1637b97004c6dda1f2958292119f.png)

### 韩国油画风格

Korean beauty girl with an starry sky background in the style of an oil painting. She has orange hair, red lips, wears a white shirt with a blue collar, and sits in yellow green grass under yellow stars. It is a high resolution, high quality, highly detailed portrait showing a closeup of her face with bright colors, natural lighting, soft shadows, and a smooth skin texture. She is smiling and making eye contact. --ar 3:4

![](img/33b84db201d26b2ad51d95d55e358dcc.png)

### 油画肖像

https://discord.com/channels/1202569439090974730/1216735154102603866/1217503519855083713

A cute little girl with two braids, smiling face, big eyes, wearing colorful , exquisite facial features, delicate brushstrokes, oil painting style, warm colors, portrait photography, closeup, background blur, in the style of realistic fantasy artwork, soft lighting, detailed character design, soft atmospheric perspective, colorful washes, high resolution --ar 3:4 --cref <https://s.mj.run/ENJqVgJX-ZU> --sref <https://s.mj.run/ENJqVgJX-ZU>

![](img/474be5a7db24c4fd4354afe1ccdf45f6.png)

### 新春主题

#### 新春醒狮

a cute girl，big Chinese lion hat, the traditional Chinese red banckground,The atmosphere of the Chinese Lunar New Yea,happy ,Chinese New Year，the girl's clothes are all red, soft movie lighting, octane rendering，C4D, OC rendering, extreme details --ar 5:7 --v 6.0

若是男性，可将girl替换为boy、young man等。

![](img/87192a348feaf1c5efa71e1ca0c72550.png)

#### 新春龙年

an anime girl in chinese dress holding two dragon animals, in the style of festive atmosphere, kawacy, anime aesthetic, trick of the eye paintings, michael malm, red and orange, eye-catching composition --ar 5:7 --v 6.0

![](img/81d47e37849bb03631bdf652ef2b0c55.png)

> a cartoon chinese girl holding some dragons, in the style of anime aesthetic, festive atmosphere, i can't believe how beautiful this is, realistic hyper-detail, anime art, close up, light amber and red --ar 5:7 --niji 6

![](img/ac47a72f4b509290ceb8b100010ae486.png)

#### 喜庆场景

a woman posing in a red dress, in the style of li shuxing, nostalgic atmosphere, miwa komatsu, igor zenin, handcrafted beauty, light gold and red, porcelain --ar 5:7 --s 250 --v 6.0

![](img/11f0ea2ae6b3d5d9ee3590f146e07c85.png)

### 奇幻风格

Midjourney关键词如下：

1.Portrait photography, high angle, full body, a girl in Hanfu next to a dragon, 8 years old, wearing earrings and delicate hairpins, Chinese cultural theme style, fluid photography,  hazy atmosphere, exquisite clothing, ferrania p30 , light gold and red --style raw --ar 5:7

3.A beautiful woman stands by the window indoors and looks out. The interior decoration is grand and in the style of the 1990s and Hong Kong movies in the style of wong kar-wai, light red and dark amber, captivating lighting, bold contrast, rich hues, chicano-inspired,saturated color, film stills,batik,A slightly dim light --ar 5:7 --s 180 --v 6.0 --iw 2

![](img/e7775def512971414f1ddfbf29749144.png)

![](img/5974e0f263139675c93a5f3f9bcf5d8f.png)

![](img/417d33d6446e3cde3a0f1f73b4c5caf6.png)

### 红包与金币雨

A beautiful woman wearing a gold qipao,threw a large amount of gold coin into the air. At a banquet in China, the background crowd gathered to watch,in the style of advertisement inspired, red, festive atmosphere, li shuxing, poster, sonian, simplicity --ar 5:7 --v 6.0 --s 500

A beautiful woman wearing a gold qipao,threw a large amount of red envelope into the air. At a banquet in China, the background crowd gathered to watch,in the style of advertisement inspired, red, festive atmosphere, li shuxing, poster, sonian, simplicity --ar 5:7 --v 6.0

#### 白龙少年

Surrealistic children's photography,Studio Portrait photo, cute smile, a handsome Chinese boy, 7-years, short haircut,surrounded by a huge white dragon, in the style of carolina herrera, shilin huang, barbizon school, uniformly staged images, grandparentcore, acrobatic self-portraits, hyper-realistic portraiture, dressed in gorgeous male Hanfu, light gray and light yellow, light magenta, and lightblue --s 750 --v 6.0 --ar 5:7

![](img/e4f9802c62dbb13a87f5616e7b015ae5.png)

### 壁纸

A 22-year-old Chinese girl ,photography close-up,Front-facing audience, highest quality,Hong Kong retro, old newspaper background, anime style --ar 5:7 --s 750 --v 6.0

### 可爱宠物

white dog standing between orange flowers, in the style of charming anime characters, caricature-like illustrations, chromatic landscape, animecore, furry art, rtx on, illustration --ar 4:3 --s 250

one white dog sitting in the forest, in the style of vibrant manga, playful caricature, ps1 graphics, japanese, orange, lush and detailed, saturated color field --ar 5:7 --s 250

### 海洋写真

prompt:a woman in white standing next to the ocean, in the style of he jiaying, video montages, soft-focus portraits, caricature-like, skillful, bo chen, soft-edged --ar 5:7 --v 6.0

### 卡通系列

#### 迪士尼

🔥更形似

准备两张相似度高的图片，末尾加上--iw 2，这两种方法都能提升相似度，不过关键还在于对人物外貌、情绪与动作的描写。

🔥更神似

采用3D或插画风格时，夸张表情会更神似，可以添加exaggerated facial features，或是加入画风浮夸的艺术家，如craig mccracken、robert dejesus等。

🔥更好看

# AI 绘画咒语实用手册：一键提升画面质感

想让 AI 出图更有质感？在 Prompt 里塞进 masterpiece、award winning work、charming character illustration 这类美化词，画面档次立刻上去。下面是一份可直接复制的提示词合集，按风格分好类，随时拿来用。

下面这组侧重迪士尼与皮克斯风格，核心是让动作、表情、穿着、形象在多张图中保持统一：

Design by Disney Pixar Studio, by craig mccracken, maintaining consistency in the actions, expressions, clothing, shape, and appearance of the photos, three-quarter side looking at camera, a cute 20-year-old chinese girl, black hair, playful glowing eyes, smug, smirk, white pale skin, bright smile, charming detailed face, black t-shirt, content and hopeful, gradient background, fantasy artwork, dramastic contrast, impressive, CGsociety style, 3d rendering, Blender, octane render, C4D, realistic, soft focus, 8k, super detail --style expressive

![](img/e3630f0ea1b3001f47f84280189c7829.png)

下面这个男童形象走萌系路线，直发配碎发，色调柔和，很适合做盲盒玩具：

A super cute boy, Straight hair, parted bangs,pastel color, mockup, fine luster,clean background, 3Drenderm, Soft focus, oc, blender 1P, blind box toy style, Pixar, close-up, high quality, high details, 1k --ar 5:7

![](img/4932077cd18d1f6ee738be71e4264782.png)

#### 女生形象

An Asian girl with black hair,big eyes,a smile,wearing a whiteshirt and top,ldentity photo portrait with a pure blue background,Disney style, Pixar style, pastel color, fine luster,gentered composition,3D render ,Soft focus,blender,IP,best quality, --ar 5:7

![](img/03e5a38f5ce799b5e23f1f71e961529d.png)

#### 男生形象

提示词：An Asian boy with black hair,big eyes,a smile,wearing a whiteshirt and top,ldentity photo portrait with a pure blue background,Disney style, Pixar style, pastel color, fine luster,gentered composition,3D render ,Soft focus,blender,IP,best quality, --ar 5:7 --v 6.0

![](img/42ff1a9c6b4c4c50b4a75007ff4d77cc.png)

这位英俊小伙要求动作、表情、穿着、形象与照片保持一致，采用迪士尼皮克斯 3D 角色风格，细节极尽精细，Blender 渲染，柔光效果，盲盒 IP 质感，配合电影边缘光，营造浪漫场景：

handsome young man, keep the consistency of action, expression, clothing, shape and appearance of the photos, 3d character from Disney Pixar, super detail,blender, soft lighting, ip, blind box, cinematic edge lighting,romantic scenes

![](img/8976ea0ac435e98ade85d4cf65b8737c.png)

### 克莱因蓝迪士尼风
### 克莱因色系美学
### 皮克斯渲染语境

Clean background,Naturalighting,chibi，Blind Box Style Girl character, smile,blue hair,8K, best quality, ultra - detail, 3D, C4DBlender, OC renderer, ultra HD,3D rendering，detailed skin texture, detailed cloth texture, beautiful detailed face, intricate details, ultra detailed --style expressive --niji 5 --ar 5:7

![](img/ec91dd9158eaa15e2c13d59cd8c5ebd0.png)

这组由迪士尼皮克斯工作室与 craig mccracken 操刀，要求人物的动作、表情、穿着、形态与外观保持高度一致。镜头是三分之二侧脸望向镜头，主角是一位可爱的 20 岁中国少女，黑发，眼神俏皮且闪闪发光，表情带点得意和嘲讽，肤色苍白，笑容灿烂，面部精致迷人，穿着黑色 T 恤，整体氛围满足又充满希望，背景为渐变色，属于奇幻艺术风格，对比度强烈，视觉冲击力十足，CGsociety 风格，采用 3D 渲染、Blender、Octane 渲染、C4D 制作，写实质感，柔焦处理，8K 分辨率，超多细节：

Design by Disney Pixar Studio,by craig mccracken, maintaining consistency in the actions, expressions, clothing, shape, and appearance of the photos, three-quarter side looking at camera, a cute 20-year-old chinese girl, black  hair, playful glowing eyes, smug, smirk, white pale skin, bright smile, charming detailed face, black t-shirt, content and hopeful, gradient background, fantasy artwork, dramastic contrast, impressive, CGsociety style, 3d rendering, Blender, octane render, C4D, realistic, soft focus, 8k, super detail -- ar 5:7

![](img/72b21fba3be5a460e97d6a6540aff306.png)

## 艺术大师风格

### 莫奈印象派

Impressionism, Young man in white shirt, by Oscar-Claude Monet and STUDIO GHIBLI --niji 5 --ar 5:7

![](img/8f4cfe9c90396653f500cd0aaa7cb7cc.png)

### 新海诚式电影质感

akoto Shinkai, in a realistic hyper detailed render style, Standing by the seaside，beautiful picture, wide angle lens, movie lens, Japanese anime movie, realistic oil --ar 5:7 --v 6.0

![](img/156fba2b258c0c0d30fe774d1fe2a77a.png)

### 八零年代复古动漫

a beautiful anime girl, big bright eyes, black long hair, red bow hairband, light blush, 1980s anime style, dreamy realism, high details, portrait, purple background --ar 5:7 --niji 5

![](img/c7edb008a0d8df8435f01f09c28cfd85.png)

## 中国风系列

### 汉服造型

An Asian girl in a Chinese-style courtyard, Wearing red Hanfu,facing the camera, close-up, flowers on the screen, soft light --ar 5:7 --niji 5

![](img/c38b6c7d3bbe29182011b1b51a80b7bd.png)

### 呆萌汉服小女孩

A five year old girl with a round face, cute, big eyes, black hair, exquisite hair accessories, wearing a light pink Hanfu, Chinese Qing Dynasty clothing, light solid color background, meticulous painting, minimalist portrait, ultra-high definition image quality, cartoon lithograph --niji 5 --ar 5:7

![](img/8f405660d4036b04911fd5fecf2a55d8.png)

### 武侠女主角

A young girl dressed in ancient Chinese clothing, bull body ,long shot ,Asian people , holding a blade , dancing , Martialarts and fairy - like vibe, Game character, Surrounded by runes, Cyberpunkstyle, neon lights, best quality, masterpiece, cg, hdr, high - definition, extremely detailed, photorealistic, epic, detailed face, pretty, detailed UHD     --chaos 15

![](img/265c0ad555392203da967b922eb0a660.png)

### 时尚走秀·玉器主题

Full-body photography,full length shot ,a beautiful black hair hybrid chinese girl walks down the catwalk in full height ,beautiful face,smile ,wearing in ancient chinese clothing,deep v ,color in white and green,jade,Oude Waag ,white high heels ,off-shoulder dress ,Exquisite embroidery ,blink-and-you-miss-it detail ,fashion photography, , hyper realism ,Fashion show, Costume design --v 6 --ar 5:7 --s 400 --q 1.8

![](img/1b88a43d9efd58070d166b6bcf4a5c02.png)

### 国潮茶道

masterpiece,best quality, a girl,making tea, in qipao, full body , ancient chinese style,in the style of dark gold and red, fantasy characters,hyper-realistic portraits,magewave, blink-and-you-miss-it detail, --v 6.0 --ar 5:7 --s 150 --q 1.9

![](img/1f097ac13e7b8aa6dc819643334a9dac.png)

### 撑油纸伞的女子

a woman with a chinese costume is sitting with a parasol, in the style of minimalist beauty, dark black and light black, 32k uhd, xiaofei yue, glamorous pin-ups, the snapshot aesthetic, mirror --ar 5:7 --v 6.0

![](img/22f96a0c6006a427f1b0a51b04d3f144.png)

### 跃动的汉服女子

A leaping woman in ancient Chinese costume, hair braided, smiles at the audience wearing an intricate and mysterious horn headdress and Hanfu, high detail, Masteracy 4K --ar 3:4 --v 6.0 --s 750 --style raw

![](img/1640885d2b8afd8344c27f3f0062e9bf.png)

## 情侣主题

3D 渲染、皮克斯或迪士尼风格

## 仙气装扮

handsome beauty, delicate face, fair and smooth skin, sharp eyes, wearing white and light yellow clothes, flying hair, flowing sleeves, portrain face close-up, chinese traditional painting style, the style of the ancient sui and tang dynasties, refers to song huizong, wind dancing posture, face shot, point-of-view --niji 6

## 黑色电影

## 韩流

## 凯斯哈林

## 人像写真

Man Portraits, subtle tonal values, spirited portraits, strong facial expression, contest winner, uhd image --ar 5:7 --style raw

![](img/7adfb1e2b5acd5a6973ab48e9623fb75.png)

Chinese, 55 years old, man, black suit, blue background, the upper part of the body,Work ID photo,front,mug shot

![](img/a0d864356246ccd710202c3d20b7020a.png)

## 更多风格

黏土公仔风格：C4D, IP character, Blender, doll，

3D 动漫美学：C4D, pixiv, Japanese cartoon

洛可可油画调性：oil painting, Rococo Art

吉卜力动画风：style of Studio Ghibli

二维动画：Japanese comics, Miyazaki's style

黑白漫画本：Japanese comics, line work, black and white

### 洛可可人像

a girl with oil painting, Rococo Art style, head portrait, 45-degree angle profile, smile, Slender nose, slightly curly and just reaching her shoulders, brown black color hair, big eyes with glasses, sweet smile, real person, photography, Ultra details, detailed face, perfect face, fashion model face, Asian beautiful girl, real human face --ar 5:7 --v 6.0

![](img/1278c099a7cf991f73ddc6ec23470630.png)

### 多巴胺系女孩

a cartoon illustration, a lady in a blue shirt,in the style of grunge beauty, sandara tang, mixed patterns, text and emoji installations, close up,charming character,illustrations,folkloric --niji 6 --ar 5:7 --s 250

![](img/1d0dce518c540df4fc9856ee5d9fd431.png)

### 香港复古风壁纸

A beautiful girl, light black hair, wavy hair, blue eyes, earrings, black suspenders, metal necklace, photography close-up,Front-facing audience, highest quality,Hong Kong retro, old newspaper background, anime style --niji 5 --ar 5:7

### 壁纸系美少女

The Asian beauty wore a black dress that showed off her collarbones, pink sweater, long brown hair, sweet style, big earrings, pink lipstick, and a background with lots of newspapers,3D rendering --ar 5:7 --niji 5

### 中国风人物插画

# AI写真换脸全攻略：MJ人像咒语与SD环境搭建

想要快速出高质量的人像AI写真，或者想自己搭建换脸工作流？这篇整理把Midjourney的人像关键词、SDXL写真参数，以及Stable Diffusion换脸环境的搭建步骤，重新梳理成可直接参考的版本，适合创作者学习与实操。

## MJ东方人像写真关键词

先分享两组带有东方古典韵味的人像提示词，适合用于Mark生成。一组对应亚洲男孩形象，另一组对应留长发的亚洲少女。两者都强调凤眼与沉思表情，背景为青色调，配色复古，风格走精美平面插画与中国传统极简主义，整体优雅内敛。

亚洲男孩，凤眼，沉思表情，青色背景，复古配色，精美插画风格，东方古典气质，优雅，平面插画，中国传统极简主义。参数：niji模型版本5，宽高比5:7，风格化数值250。

![](img/0c7888c12e1f35ba1ccc2879e0ea8647.png)

亚洲少女，长黑发，凤眼，沉思表情，青色背景，复古配色，精美插画风格，东方古典气质，优雅，平面插画，中国传统极简主义。参数：niji模型版本5，宽高比5:7，风格化数值250。

接下来是一组水下人像咒语，描绘一名开心游泳的可爱女孩，眼睛明亮，画面采用明亮色彩，带有奇幻氛围，是人像特写类型。

可爱女孩水下游泳，明亮眼睛，人像特写，快乐，奇幻，亮色。参数：质量2，风格化250，宽高比5:7，niji模型版本5。

## AI人像写真主题合集

下面列出了一系列可供参考的人像写真主题，部分主题附有具体生成描述，部分作为创意方向保留：

### 森鹿之灵
![](img/0ff8841754479edcdb260b4213a1404b.png)

### 冰雪奇缘

一位穿着梦幻浅蓝色爱莎公主裙的七岁中国女孩，裙装点缀闪亮宝石，正与雪人欢快互动。背景是爱莎的冰城堡，渐次透明，壮观宏大，天空中雪花飘落。画面为高清角色特写，呈现《冰雪奇缘》主题风格。参数：宽高比5:7，模型版本6.0，风格化250。

![](img/938972548900abf8571493a1b9cec84c.png)

![](img/e4f3c8e9fa9dd3d05520550a2956c4bb.png)

### 梦幻写真
![](img/ba46038c9c5047a5694dd8b4727f5d42.png)

### 金龙贺新年
![](img/8803bd33ba450973388f115a0e01c8e8.png)

### 爱丽丝梦游仙境
![](img/143e39637c38c30536c955905ca8bcd8.png)

### 折射灯写真
![](img/f01020300a5eddf56c88804914600c7b.png)

### 女刺客

一名三岁中国女孩，动态动作镜头，身穿红色武士盔甲与浴衣混搭造型，无武器，外形可爱。头发扎高马尾，红色绳带作发饰，眼周有线条装饰。画面写实，皮肤锐利，她持刀摆出动态姿势，臀宽腿长，气场十足。背景是锻造炉与熔融金属，强风吹拂。参数：角色参数0，宽高比5:7，风格化250，模型版本6.0。

### 新年男
![](img/95b620dac47d89fce8ab91862b7e1690.png)

### 黑色婚纱
![](img/93d786c15b0391df01ee02c49f00a3cc.png)

### 杂志写真大片

一张时尚杂志大片，中国模特女孩，白色短发，目光犀利，穿迷彩夹克，佩戴银色链条饰品，叠穿牛仔装。背景是黄昏沙漠中的三角形霓虹灯，色调深蓝紫，情绪动感前卫。参数：风格化250，模型版本6.0，宽高比5:7。

### 青衫映雪
![](img/45e2661195338cf30e2d8302a8b8b538.png)

## SDXL写真参数模板

下面整理了四套SDXL写真提示词与完整生成参数，可直接用于Stable Diffusion XL工作流。

### 第一套：赛博时代广场人像

正向描述：一位女性，精细面部特写，背景为详细的时代广场场景，呈现赛博朋克阴影与戏剧性光影，风格受比尔·西ENKE维奇影响，SimplepositiveXLv1模型权重设为0.7。

反向提示语：屏蔽最差质量、低质量、插画、三维、二维、绘画、卡通、素描，并特别避免出现牙齿和张嘴。

完整参数：采样步数30，VAE文件使用sdxl_vae.safetensors，输出尺寸768×1280，随机种子1071333911，基础模型为XXMix_9realisticSDXL_v1.71，程序版本v1.6.0，采样器选用Restart，VAE哈希值551eac7037，CFG系数8，Clip跳过2，模型哈希a94255c529。

细节修复部分：启用face_yolov8n.pt，ADetailer版本23.9.1，掩膜模糊4；其次使用hand_yolov8n.pt，置信度0.3，膨胀与腐蚀数值32，掩膜模糊4，置信度0.3，内填充32。反向提示同步屏蔽低质量类标签以及牙齿、张嘴；二次膨胀/腐蚀32，去噪强度0.4，仅对蒙版区域修复，内填充32，二次去噪强度0.25，二次同样仅修复蒙版区域。

### 第二套：湿发水滴人像

正向描述：xxmixgirl，1名女孩，湿T恤带水滴，溅射细节，超现实戏剧性光影阴影（lofi，模拟胶片），Kodak胶片风格，Brandon Woelfel Ryan McGinley。

反向提示语：屏蔽最差质量、低质量、插画、三维、二维、绘画、卡通、素描，并特别避免出现牙齿和张嘴。

完整参数：采样步数28，VAE文件使用sdxl_vae.safetensors，输出尺寸768×1280，随机种子2817849521，基础模型为XXMix_9realisticSDXL_v1.71，程序版本v1.6.0，采样器选用Restart，VAE哈希值551eac7037，CFG系数10，Clip跳过2，模型哈希a94255c529。

### 第三套：日落氛围人像

正向描述：xxmixgirl，1名女孩，日落详细，超现实戏剧性光影阴影（lofi，模拟胶片，Kodak胶片），Brandon Woelfel Ryan McGinley。

反向提示语：屏蔽最差质量与低质量（权重1.4），变形、扭曲、毁容（权重1.3），绘制差劲，解剖错误，多肢，缺肢，浮肢，手指突变（权重1.4），肢体断开，突变，丑陋，恶心，模糊，截肢，纹身，水印，文字。

完整参数：采样步数30，VAE文件使用sdxl_vae.safetensors，输出尺寸768×1280，随机种子1047496583，基础模型为XXMix_9realisticSDXL_v1.71，程序版本v1.6.0，采样器选用Restart，VAE哈希值551eac7037，CFG系数10，Clip跳过2，模型哈希a94255c529。

细节修复部分：启用face_yolov8n.pt，ADetailer版本23.9.1，掩膜模糊4；其次使用hand_yolov8n.pt，置信度0.3，膨胀与腐蚀数值32，掩膜模糊4，置信度0.3，内填充32。反向提示同步屏蔽低质量类标签、变形与突变手指（权重1.4）、断开肢体、丑陋、恶心、模糊、截肢、纹身、水印、文字；二次膨胀/腐蚀32，去噪强度0.4，仅对蒙版区域修复，内填充32，二次去噪强度0.25，二次同样仅修复蒙版区域。

### 第四套：美妆特写人像

正向描述：xxmixgirl，女性特写，红色口红和耳环，近距离镜头，shinji aramaki，美妆活动，丰富面部细节，受张淑琦启发，佩戴珍珠耳环，面部特写，露水肌肤，面部特写，产品摄影，kimi takemura，面部特写，脸部特写。

反向提示语：屏蔽最差质量、低质量、插画、三维、二维、绘画、卡通、素描，并特别避免出现牙齿和张嘴。

完整参数：采样步数28，VAE文件使用sdxl_vae.safetensors，输出尺寸768×1280，随机种子2765258346，基础模型为XXMix_9realisticSDXL_v1.71，程序版本v1.6.0，采样器选用Restart，VAE哈希值551eac7037，CFG系数7，Clip跳过2，模型哈希a94255c529。

## 进阶篇：SD换脸环境搭建

### SD环境准备

首先确保秋叶模拟器已更新至最新版本，打开webui后，在ControlNet选项中会出现Instant_ID功能，本流程需要使用两次Instant_ID。

### 模型下载与重命名

访问指定GitHub讨论页面获取模型文件。

![](img/043de6e1dcccab5dff3efc25293ea990.png)

下载第一个文件后，将其改名为ip-adapter_instant_id_sdxl.bin；第二个文件原名为diffusion_pytorch_model.safetensors，需重命名为control_instant_id_sdxl.safetensors。

必须同时启用两个ControlNet模块：一个负责记录面部特征，另一个负责确定换脸位置，通过算法实现痕迹不可见的无缝换脸。

![](img/57794e9fba37a3c0672fd3176e8a2e3f.png)

实际操作时，点击Model旁边的爆炸按钮可下载其他所需模型。若本地网络无法下载，请检查是否开启代理工具。也可通过Hugging Face备用链接获取。

未配置代理的情况下，可以从提供的替代链接下载。

下载成功后，antelopev2模型组应出现在 extensions\sd-webui-controlnet\annotator\downloads\insightface\models\antelopev2 路径下，共包含五个模型文件。

![](img/a1c1748807ec50054e9a87ffd6692d5b.png)

### 文档核心价值与变现建议

这份资料在过年期间经多日整理调试而成，核心价值在于：

1. 涵盖极全面的Midjourney人像提示词；
2. 提供手把手的Stable Diffusion插件安装教程；
3. 包含针对人像换脸优化的模型与多日调试出的参数；
4. 提供实时更新的换脸图片模板。

有了这些素材，你可以快速开启线上线下摆摊或接单变现。

此外，文档还涉及inpaintanything的安装方法，适合AI绘画写真创作者学习使用。

一起学习，共同进步。

# 联系我们

西羊石AI视频，联系方式：aaxiaoshi666