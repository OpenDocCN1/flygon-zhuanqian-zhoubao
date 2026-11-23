# AI绘画实战

> 来源：[https://arhw4sutfj.feishu.cn/docx/QgEodoffDoLD9XxsvPrcpGW7n2m](https://arhw4sutfj.feishu.cn/docx/QgEodoffDoLD9XxsvPrcpGW7n2m)

# 总体思路

简易版: 尽量用mj，主要是卡通风格，真人换脸会有点别扭，核心技术是垫图，save id和blend，一个效果不好建议组合使用。

复杂版: mj快速出图放到sd换脸，市面上很多换脸技术，instant id这个效果相对好，设备要求较高，显存建议12GB以上，大家怕麻烦可以使用【青椒云 】，月租 32元/25h。

线下

1.  设备建议小推车，流动摆摊，熟悉完整流程后寻找附近商铺

1.  选择人流量大且年轻人多的地方，接受程度更高

＃设备清单

设备选取原因解释:  打印机这个专门用来打印照片的，设备相对轻便，打印照片质感很好，支持A4和6寸的照片打印，两款也方便相框的采购。

摆摊推车使用可升降桌子，更方便不同环境的使用

> 注意事项！！！

> 1、摆摊不能上地铁，最大电源不能超过2w毫安；

> 2、看好天气！！！第一次摆摊因为天气变化太快，在户外被冻的直哆嗦，临时回去加了件衣服

> 3、提前选好位置。有免费的地点，但有点的可能不允许摆摊，会被城管驱逐。也有付费的摊位，一两百多一天大概这样子的价格，提前了解。

> 4、一定要把自己招牌写明显一点，不然别人只是以为你是打印照片的！！！

# **操作步骤及注意事项**

# **不同风格prompt**

## **证件**

生成卡通AI证件照头像的关键词公式：证件照垫图+主体描述+风格类型+参数设置。

女生：Chinese girl with short hair smiling in suit, bright light, white complexion, long straight hair, ID photo with white background, frontal photo, professional photo --ar 5:7 --v 6.0

完整关键词咒语如下：

（An asian girl with long wavy hair, big eyes, smiling face, wearing a black suit jacket, a white shirt, and a red tie, Identity photo portrait with a pure blue background, ）Disney style, Pixar style, pastel color,fine luster,gentered composition,3D render, Soft focus,oc,blender,IP,best quality, --ar 3:4 --niji 5 --iw 2

括号中的主体描述关键词，可以根据证件照的样子，任意更改发型、穿着、背景颜色等

iw可以控制生成图片与参考图的相似程度，数值越大，参考原图的比重越高，参数数值范围为 0.5～2

女生常见的发型关键词汇总：

1、长直发  Long straight hair

2、大波浪长发 Long wavy hair

3、长卷发 long curly hair

4、齐刘海 blunt Bangs

5、丸子头Top knot

6、短发 Short hair

7、双麻花辫 Two braids

8、高马尾  high ponytail

9、波波头 Bob cut

## **王家卫 繁花**

人像特写

Medium shot,chinese movie poster,foreground photography, by Wong Kar Wai movie style,a young girl standing in the street,looking at the viewer,sonwing::1.5 ,[snow on her shoulder]::2 ,1990’s Hong Kong city,light faces,Rembrandt light, ranking back light, circular bokeh, omantic and elegant,night time city lights,high brightness, Shallow depth of field,night photography, light gold and crimson, soft-focus, warm ambiguous lighting, dramatic contrast, fragmented --ar 5:7

![](img/ee585e20b9308eb0548da959b559b2b2.png)

![](img/34d082fce1bff9c91f1daf7be2641969.png)

A beautiful woman stands by the window indoors and looks out. The interior decoration is grand and in the style of the 1990s and Hong Kong movies in the style of wong kar-wai, light red and dark amber, captivating lighting, bold contrast, rich hues, chicano-inspired,saturated color, film stills,batik,A slightly dim light --ar 5:7 --s 180 --v 6.0 --iw 2

![](img/4e3015f2b8b52eb617ad1559a115797b.png)

A beautiful woman stands by the window indoors and looks out. The interior decoration is grand and in the style of the 1990s and Hong Kong movies in the style of wong kar-wai, light red and dark amber, captivating lighting, bold contrast, rich hues, chicano-inspired,saturated color, film stills,batik,A slightly dim light --ar 5:7 --s 180 --v 6.0 --iw 2

![](img/840d1637b97004c6dda1f2958292119f.png)

# 韩国油画风

Korean beauty girl with an starry sky background in the style of an oil painting. She has orange hair, red lips, wears a white shirt with a blue collar, and sits in yellow green grass under yellow stars. It is a high resolution, high quality, highly detailed portrait showing a closeup of her face with bright colors, natural lighting, soft shadows, and a smooth skin texture. She is smiling and making eye contact. --ar 3:4

![](img/33b84db201d26b2ad51d95d55e358dcc.png)

# 肖像油画

https://discord.com/channels/1202569439090974730/1216735154102603866/1217503519855083713

A cute little girl with two braids, smiling face, big eyes, wearing colorful , exquisite facial features, delicate brushstrokes, oil painting style, warm colors, portrait photography, closeup, background blur, in the style of realistic fantasy artwork, soft lighting, detailed character design, soft atmospheric perspective, colorful washes, high resolution --ar 3:4 --cref <https://s.mj.run/ENJqVgJX-ZU> --sref <https://s.mj.run/ENJqVgJX-ZU>

![](img/474be5a7db24c4fd4354afe1ccdf45f6.png)

## **新年**

### 新春醒狮

a cute girl，big Chinese lion hat, the traditional Chinese red banckground,The atmosphere of the Chinese Lunar New Yea,happy ,Chinese New Year，the girl's clothes are all red, soft movie lighting, octane rendering，C4D, OC rendering, extreme details --ar 5:7 --v 6.0

如果是男的，把girl 改成 boy , young man 等

![](img/87192a348feaf1c5efa71e1ca0c72550.png)

### 新春龙年

an anime girl in chinese dress holding two dragon animals, in the style of festive atmosphere, kawacy, anime aesthetic, trick of the eye paintings, michael malm, red and orange, eye-catching composition --ar 5:7 --v 6.0

![](img/81d47e37849bb03631bdf652ef2b0c55.png)

> a cartoon chinese girl holding some dragons, in the style of anime aesthetic, festive atmosphere, i can't believe how beautiful this is, realistic hyper-detail, anime art, close up, light amber and red --ar 5:7 --niji 6

![](img/ac47a72f4b509290ceb8b100010ae486.png)

### 喜庆

a woman posing in a red dress, in the style of li shuxing, nostalgic atmosphere, miwa komatsu, igor zenin, handcrafted beauty, light gold and red, porcelain --ar 5:7 --s 250 --v 6.0

![](img/11f0ea2ae6b3d5d9ee3590f146e07c85.png)

＃ 奇幻风格

Midjourney提示词：

1.Portrait photography, high angle, full body, a girl in Hanfu next to a dragon, 8 years old, wearing earrings and delicate hairpins, Chinese cultural theme style, fluid photography,  hazy atmosphere, exquisite clothing, ferrania p30 , light gold and red --style raw --ar 5:7

3.A beautiful woman stands by the window indoors and looks out. The interior decoration is grand and in the style of the 1990s and Hong Kong movies in the style of wong kar-wai, light red and dark amber, captivating lighting, bold contrast, rich hues, chicano-inspired,saturated color, film stills,batik,A slightly dim light --ar 5:7 --s 180 --v 6.0 --iw 2

![](img/e7775def512971414f1ddfbf29749144.png)

![](img/5974e0f263139675c93a5f3f9bcf5d8f.png)

![](img/417d33d6446e3cde3a0f1f73b4c5caf6.png)

## 红包/金币雨

A beautiful woman wearing a gold qipao,threw a large amount of gold coin into the air. At a banquet in China, the background crowd gathered to watch,in the style of advertisement inspired, red, festive atmosphere, li shuxing, poster, sonian, simplicity --ar 5:7 --v 6.0 --s 500

A beautiful woman wearing a gold qipao,threw a large amount of red envelope into the air. At a banquet in China, the background crowd gathered to watch,in the style of advertisement inspired, red, festive atmosphere, li shuxing, poster, sonian, simplicity --ar 5:7 --v 6.0

### 白龙少年

Surrealistic children's photography,Studio Portrait photo, cute smile, a handsome Chinese boy, 7-years, short haircut,surrounded by a huge white dragon, in the style of carolina herrera, shilin huang, barbizon school, uniformly staged images, grandparentcore, acrobatic self-portraits, hyper-realistic portraiture, dressed in gorgeous male Hanfu, light gray and light yellow, light magenta, and lightblue --s 750 --v 6.0 --ar 5:7

![](img/e4f9802c62dbb13a87f5616e7b015ae5.png)

壁纸

A 22-year-old Chinese girl ,photography close-up,Front-facing audience, highest quality,Hong Kong retro, old newspaper background, anime style --ar 5:7 --s 750 --v 6.0

## **萌宠**

white dog standing between orange flowers, in the style of charming anime characters, caricature-like illustrations, chromatic landscape, animecore, furry art, rtx on, illustration --ar 4:3 --s 250

one white dog sitting in the forest, in the style of vibrant manga, playful caricature, ps1 graphics, japanese, orange, lush and detailed, saturated color field --ar 5:7 --s 250

## **热辣海洋写真**

prompt:a woman in white standing next to the ocean, in the style of he jiaying, video montages, soft-focus portraits, caricature-like, skillful, bo chen, soft-edged --ar 5:7 --v 6.0

## 卡通

### **迪士尼**

🔥更形似

垫两张相似的图，尾缀—iw 2，两种方法都会更像，但主要还是对角色样貌情绪动作的描述

🔥更神似

走3d或插画风的话，表情夸张会更神似，加exaggerated facial features，或者加画风浮夸的艺术家craig mccracken、robert dejesus等

🔥更好看

添加提升美观度的形容词，masterpiece、award winning work、charming character illustration等

关键词分享：

Design by Disney Pixar Studio, by craig mccracken, maintaining consistency in the actions, expressions, clothing, shape, and appearance of the photos, three-quarter side looking at camera, a cute 20-year-old chinese girl, black hair, playful glowing eyes, smug, smirk, white pale skin, bright smile, charming detailed face, black t-shirt, content and hopeful, gradient background, fantasy artwork, dramastic contrast, impressive, CGsociety style, 3d rendering, Blender, octane render, C4D, realistic, soft focus, 8k, super detail --style expressive

![](img/e3630f0ea1b3001f47f84280189c7829.png)

A super cute boy, Straight hair, parted bangs,pastel color, mockup, fine luster,clean background, 3Drenderm, Soft focus, oc, blender 1P, blind box toy style, Pixar, close-up, high quality, high details, 1k --ar 5:7

#### **女生**

An Asian girl with black hair,big eyes,a smile,wearing a whiteshirt and top,ldentity photo portrait with a pure blue background,Disney style, Pixar style, pastel color, fine luster,gentered composition,3D render ,Soft focus,blender,IP,best quality, --ar 5:7

![](img/4932077cd18d1f6ee738be71e4264782.png)

#### **男生**

提示词：An Asian boy with black hair,big eyes,a smile,wearing a whiteshirt and top,ldentity photo portrait with a pure blue background,Disney style, Pixar style, pastel color, fine luster,gentered composition,3D render ,Soft focus,blender,IP,best quality, --ar 5:7 --v 6.0

![](img/03e5a38f5ce799b5e23f1f71e961529d.png)

handsome young man, keep the consistency of action, expression, clothing, shape and appearance of the photos, 3d character from Disney Pixar, super detail,blender, soft lighting, ip, blind box, cinematic edge lighting,romantic scenes

![](img/42ff1a9c6b4c4c50b4a75007ff4d77cc.png)

### **克莱因迪士尼**

### **克莱因蓝**

### **皮克斯**

Clean background,Naturalighting,chibi，Blind Box Style Girl character, smile,blue hair,8K, best quality, ultra - detail, 3D, C4DBlender, OC renderer, ultra HD,3D rendering，detailed skin texture, detailed cloth texture, beautiful detailed face, intricate details, ultra detailed --style expressive --niji 5 --ar 5:7

![](img/8976ea0ac435e98ade85d4cf65b8737c.png)

Design by Disney Pixar Studio,by craig mccracken, maintaining consistency in the actions, expressions, clothing, shape, and appearance of the photos, three-quarter side looking at camera, a cute 20-year-old chinese girl, black  hair, playful glowing eyes, smug, smirk, white pale skin, bright smile, charming detailed face, black t-shirt, content and hopeful, gradient background, fantasy artwork, dramastic contrast, impressive, CGsociety style, 3d rendering, Blender, octane render, C4D, realistic, soft focus, 8k, super detail -- ar 5:7

![](img/ec91dd9158eaa15e2c13d59cd8c5ebd0.png)

## 艺术大师

### **莫奈**

Impressionism, Young man in white shirt, by Oscar-Claude Monet and STUDIO GHIBLI --niji 5 --ar 5:7

![](img/72b21fba3be5a460e97d6a6540aff306.png)

### **新海诚**

女：akoto Shinkai, in a realistic hyper detailed render style, Standing by the seaside，beautiful picture, wide angle lens, movie lens, Japanese anime movie, realistic oil --ar 5:7 --v 6.0

![](img/8f4cfe9c90396653f500cd0aaa7cb7cc.png)

### **旧漫**

a beautiful anime girl, big bright eyes, black long hair, red bow hairband, light blush, 1980s anime style, dreamy realism, high details, portrait, purple background --ar 5:7 --niji 5

![](img/156fba2b258c0c0d30fe774d1fe2a77a.png)

## 国风

### 汉服

An Asian girl in a Chinese-style courtyard, Wearing red Hanfu,facing the camera, close-up, flowers on the screen, soft light --ar 5:7 --niji 5

### 可爱汉服女孩

A five year old girl with a round face, cute, big eyes, black hair, exquisite hair accessories, wearing a light pink Hanfu, Chinese Qing Dynasty clothing, light solid color background, meticulous painting, minimalist portrait, ultra-high definition image quality, cartoon lithograph --niji 5 --ar 5:7

![](img/c7edb008a0d8df8435f01f09c28cfd85.png)

### 武侠女主

A young girl dressed in ancient Chinese clothing, bull body ,long shot ,Asian people , holding a blade , dancing , Martialarts and fairy - like vibe, Game character, Surrounded by runes, Cyberpunkstyle, neon lights, best quality, masterpiece, cg, hdr, high - definition, extremely detailed, photorealistic, epic, detailed face, pretty, detailed UHD     --chaos 15

![](img/c38b6c7d3bbe29182011b1b51a80b7bd.png)

### 时尚T台秀-翡翠

Full-body photography,full length shot ,a beautiful black hair hybrid chinese girl walks down the catwalk in full height ,beautiful face,smile ,wearing in ancient chinese clothing,deep v ,color in white and green,jade,Oude Waag ,white high heels ,off-shoulder dress ,Exquisite embroidery ,blink-and-you-miss-it detail ,fashion photography, , hyper realism ,Fashion show, Costume design --v 6 --ar 5:7 --s 400 --q 1.8

![](img/8f405660d4036b04911fd5fecf2a55d8.png)

### 国潮与茶艺

masterpiece,best quality, a girl,making tea, in qipao, full body , ancient chinese style,in the style of dark gold and red, fantasy characters,hyper-realistic portraits,magewave, blink-and-you-miss-it detail, --v 6.0 --ar 5:7 --s 150 --q 1.9

![](img/265c0ad555392203da967b922eb0a660.png)

###

a woman with a chinese costume is sitting with a parasol, in the style of minimalist beauty, dark black and light black, 32k uhd, xiaofei yue, glamorous pin-ups, the snapshot aesthetic, mirror --ar 5:7 --v 6.0

![](img/1b88a43d9efd58070d166b6bcf4a5c02.png)

###

A leaping woman in ancient Chinese costume, hair braided, smiles at the audience wearing an intricate and mysterious horn headdress and Hanfu, high detail, Masteracy 4K --ar 3:4 --v 6.0 --s 750 --style raw

![](img/1f097ac13e7b8aa6dc819643334a9dac.png)

## **情侣**

3d或者皮克斯，迪士尼

## 仙女装

handsome beauty, delicate face, fair and smooth skin, sharp eyes, wearing white and light yellow clothes, flying hair, flowing sleeves, portrain face close-up, chinese traditional painting style, the style of the ancient sui and tang dynasties, refers to song huizong, wind dancing posture, face shot, point-of-view --niji 6

## **黑色电影**

## **韩流**

## **凯斯哈林**

## 肖像

Man Portraits, subtle tonal values, spirited portraits, strong facial expression, contest winner, uhd image --ar 5:7 --style raw

![](img/22f96a0c6006a427f1b0a51b04d3f144.png)

Chinese, 55 years old, man, black suit, blue background, the upper part of the body,Work ID photo,front,mug shot

![](img/1640885d2b8afd8344c27f3f0062e9bf.png)

## 其他

黏土娃娃：C4D, IP character, Blender, doll,

3D动漫风：C4D, pixiv, Japanese cartoon

洛可可油画风：oil painting, Rococo Art

吉卜力动漫：style of Studio Ghibli

二维动漫：Japanese comics, Miyazaki's style

黑白漫画书：Japanese comics, line work, black and white

### 洛可可油画

a girl with oil painting, Rococo Art style, head portrait, 45-degree angle profile, smile, Slender nose, slightly curly and just reaching her shoulders, brown black color hair, big eyes with glasses, sweet smile, real person, photography, Ultra details, detailed face, perfect face, fashion model face, Asian beautiful girl, real human face --ar 5:7 --v 6.0

![](img/7adfb1e2b5acd5a6973ab48e9623fb75.png)

### 多巴胺女孩

a cartoon illustration, a lady in a blue shirt,in the style of grunge beauty, sandara tang, mixed patterns, text and emoji installations, close up,charming character,illustrations,folkloric --niji 6 --ar 5:7 --s 250

![](img/a0d864356246ccd710202c3d20b7020a.png)

### 港风复古壁纸

A beautiful girl, light black hair, wavy hair, blue eyes, earrings, black suspenders, metal necklace, photography close-up,Front-facing audience, highest quality,Hong Kong retro, old newspaper background, anime style --niji 5 --ar 5:7

![](img/1278c099a7cf991f73ddc6ec23470630.png)

### 壁纸漫画美女

The Asian beauty wore a black dress that showed off her collarbones, pink sweater, long brown hair, sweet style, big earrings, pink lipstick, and a background with lots of newspapers,3D rendering --ar 5:7 --niji 5

![](img/1d0dce518c540df4fc9856ee5d9fd431.png)

### 古风人物插画

An Asian boy, Phoenix eye, pensive look, cyan background, retro color, beautiful illustration style, oriental classical temperament, elegant, flat illustration, traditional Chinese minimalism --niji 5  --ar 5:7 --s 250

![](img/0c7888c12e1f35ba1ccc2879e0ea8647.png)

An Asian girl with long black hair, Phoenix eye, pensive look, cyan background, retro color, beautiful illustration style, oriental classical temperament, elegant, flat illustration, traditional Chinese minimalism --niji 5 --ar 5:7  --s 250

### 水下人物

a cute girl swimming underwater,bright eyes,protrait,happy, fantasy,Bright colors --q 2 --s 250  --ar 5:7  --niji 5

# AI写真系列

# SDXL提示词

1.

girl,1 female detailed face time square detailed background cyberpunk shadow dramatic lighting by Bill Sienkiewicz ( SimplepositiveXLv1:0.7)

Negative prompt: (worst quality, low quality, illustration, 3d, 2d, painting, cartoons, sketch), tooth, open mouth

Steps: 30, VAE: sdxl_vae.safetensors, Size: 768x1280, Seed: 1071333911, Model: XXMix_9realisticSDXL_v1.71, Version: v1.6.0, Sampler: Restart, VAE hash: 551eac7037, CFG scale: 8, Clip skip: 2, Model hash: a94255c529, ADetailer model: face_yolov8n.pt, ADetailer prompt: "xxmixgirl, ADetailer version: 23.9.1, ADetailer mask blur: 4, ADetailer model 2nd: hand_yolov8n.pt, ADetailer confidence: 0.3, ADetailer dilate/erode: 32, ADetailer mask blur 2nd: 4, ADetailer confidence 2nd: 0.3, ADetailer inpaint padding: 32, ADetailer negative prompt: "(worst quality, low quality, illustration, 3d, 2d, painting, cartoons, sketch), tooth, open mouth", ADetailer dilate/erode 2nd: 32, ADetailer denoising strength: 0.4, ADetailer inpaint only masked: True, ADetailer inpaint padding 2nd: 32, ADetailer denoising strength 2nd: 0.25, ADetailer inpaint only masked 2nd: True, 1 female detailed face time square detailed background cyberpunk shadow dramatic lighting by Bill Sienkiewicz ( SimplepositiveXLv1: 0.7)"

2.

xxmixgirl, 1girl wet tshirt water drops, splash detailed, surreal dramatic lighting shadow (lofi, analog), kodak film by Brandon Woelfel Ryan McGinley

Negative prompt: (worst quality, low quality, illustration, 3d, 2d, painting, cartoons, sketch), tooth, open mouth

Steps: 28, VAE: sdxl_vae.safetensors, Size: 768x1280, Seed: 2817849521, Model: XXMix_9realisticSDXL_v1.71, Version: v1.6.0, Sampler: Restart, VAE hash: 551eac7037, CFG scale: 10, Clip skip: 2, Model hash: a94255c529

3.

xxmixgirl, 1girl sunset detailed, surreal dramatic lighting shadow (lofi, analog, kodak film) by Brandon Woelfel Ryan McGinley

Negative prompt: (worst quality, low quality:1.4), (deformed, distorted, disfigured:1.3), poorly drawn, bad anatomy, wrong anatomy, extra limb, missing limb, floating limbs, (mutated hands and fingers:1.4), disconnected limbs, mutation, mutated, ugly, disgusting, blurry, amputation. tattoo, watermark, text

Steps: 30, VAE: sdxl_vae.safetensors, Size: 768x1280, Seed: 1047496583, Model: XXMix_9realisticSDXL_v1.71, Version: v1.6.0, Sampler: Restart, VAE hash: 551eac7037, CFG scale: 10, Clip skip: 2, Model hash: a94255c529, disfigured: 1.3), poorly drawn, bad anatomy, wrong anatomy, extra limb, missing limb, floating limbs, low quality: 1.4), (deformed, distorted, ADetailer model: face_yolov8n.pt, ADetailer prompt: "xxmixgirl,1girl sunset detailed, surreal dramatic lighting shadow (lofi, analog, kodak film) by Brandon Woelfel Ryan McGinley", ADetailer version: 23.9.1, ADetailer mask blur: 4, ADetailer model 2nd: hand_yolov8n.pt, ADetailer confidence: 0.3, ADetailer dilate/erode: 32, ADetailer mask blur 2nd: 4, ADetailer confidence 2nd: 0.3, ADetailer inpaint padding: 32, ADetailer negative prompt: "(worst quality, (mutated hands and fingers: 1.4), disconnected limbs, mutation, mutated, ugly, disgusting, blurry, amputation. tattoo, watermark, text", ADetailer dilate/erode 2nd: 32, ADetailer denoising strength: 0.4, ADetailer inpaint only masked: True, ADetailer inpaint padding 2nd: 32, ADetailer denoising strength 2nd: 0.25, ADetailer inpaint only masked 2nd: True

4.

xxmixgirl,a close up of a woman with a red lipstick and earrings, up close shot shinji aramaki, beauty campaign, richly defined face, inspired by Zhang Shuqi, wearing pearl earrings, close - up on face, dewy skin, closeup of the face, products shot, kimi takemura, closeup on face, facial closeup

Negative prompt: (worst quality, low quality, illustration, 3d, 2d, painting, cartoons, sketch), tooth, open mouth

Steps: 28, VAE: sdxl_vae.safetensors, Size: 768x1280, Seed: 2765258346, Model: XXMix_9realisticSDXL_v1.71, Version: v1.6.0, Sampler: Restart, VAE hash: 551eac7037, CFG scale: 7, Clip skip: 2, Model hash: a94255c529

## 森鹿之灵

![](img/0ff8841754479edcdb260b4213a1404b.png)

## 冰雪奇缘

Beautiful, cute, 7-year-old Chinese girl, wearing a dreamy light blue dress of Elsa, the princess. Gems shining on her dress, the girl happily playing with Snowman. The background features Elsa's ice castle, gradually transparent, spectacular ice castle, snowflakes fluttering in the sky. High-definition photography of a character close-up in the theme style of Frozen --ar 5:7 --v 6.0 --s 250

![](img/938972548900abf8571493a1b9cec84c.png)

![](img/e4f3c8e9fa9dd3d05520550a2956c4bb.png)

## 梦幻写真

![](img/ba46038c9c5047a5694dd8b4727f5d42.png)

## 金龙贺新年

![](img/8803bd33ba450973388f115a0e01c8e8.png)

## 爱丽丝梦游仙境

![](img/143e39637c38c30536c955905ca8bcd8.png)

## 折射灯写真

![](img/f01020300a5eddf56c88804914600c7b.png)

## 女刺客

A 3-year-old chinese girl dynamic action shot, she is in red samurai armor mix with a yukata and without weapon, she is cute, with red cords as a ribbon in her hair around a high ponytail and lines around her eyes, realistic, sharp skin, wielding a katana, dynamic pose, wide hips, long legs, charismatic, forgery with a forge and molten metal in the background, strong wind, --c 0 --ar 5:7 --s 250 --v 6.0

## 新年男

![](img/95b620dac47d89fce8ab91862b7e1690.png)

## 黑色婚纱

![](img/93d786c15b0391df01ee02c49f00a3cc.png)

## 杂志写真大片

Editorial fashion shot, Chinese fashion girl, white short hair, sharp gaze, camouflage jacket, silver chain accessories, layered denim, background with triangular neon lights in the dusk desert scene, deep blue and purple tones, dynamic and avant-garde emotions --s 250 --v 6.0 --ar 5:7

## 青衫映雪

![](img/45e2661195338cf30e2d8302a8b8b538.png)

# 进阶版

## SD环境准备

秋叶模拟器更新到最新，打开webui，在controllent里面就会显示Instant_ID选项，这里我们需要用到两次Instant_ID

**模型下载**

点击进入网站：https://link.zhihu.com/?target=https%3A//github.com/Mikubill/sd-webui-controlnet/discussions/2589

![](img/043de6e1dcccab5dff3efc25293ea990.png)

先点第一个链接，下载后的名字叫ip-adapter.bin，需要改名为ip-adapter_instant_id_sdxl.bin

第二个下载后，原名是diffusion_pytorch_model.safetensors，改成为control_instant_id_sdxl.safetensors

然后这里两个 **controlNet** 要一起用才行，一个是记住你的脸部，另一个是要确定换脸的位置，通过一系列算法实现无痕换脸。

![](img/57794e9fba37a3c0672fd3176e8a2e3f.png)

然后在使用的时候点击Model旁边的小爆炸按钮，会下载其他的一些模型，如果你电脑下载不了，那就看一下电脑有没有使用魔法。

或者使用：https://huggingface.co/DIAMONIK7777/antelopev2/tree/main 进行下载

如果没有魔法的话可以从我这个链接下载：

如果**下载**成功，在 extensions\sd-webui-controlnet\annotator\downloads\insightface\models\antelopev2 目录下会有五个模型

![](img/a1c1748807ec50054e9a87ffd6692d5b.png)

小石在过年期间肝了好几天，把这些模型和参数给大家调出来了，这个文档有价值的点在哪呢

1.  超全类型MJ精美人像咒语

1.  保姆级教学SD插件安装

1.  提供的模型和花好几天调的适合人像换脸的参数

1.  实时更新的换脸图片模板

让你很快就能开始线上线下摆摊赚钱。

inpaintanything安装

AI绘画写真加油

一起学习

# 联系我们 西羊石AI视频 aaxiaoshi666

##