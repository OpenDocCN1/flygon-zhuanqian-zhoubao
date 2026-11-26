# 零出镜数字人口播：Coze＋飞影自动化方案

# 一、前言

我是XXX，长期研究工作流提效。

有读者问过：“不出镜，能不能拍出专业口播视频？”可以。

不少人想分享观点，却因害怕镜头、表情不自然、语气不到位，反复录制，迟迟不敢发布。

下面教你搭建一个数字人口播智能体，不露脸也能做个人视频。

配置一次，可循环使用。利用 Coze 工作流，把写好的文案（可借助豆包、Kimi 等 AI 工具）转化为逼真数字人口播视频。

废话不多，先看目录：

1. 飞影数字人平台账号注册  
2. 数字人视频素材准备  
3. 飞影数字人克隆、声音克隆  
4. Coze 工作流搭建  
5. 智能体设置与效果  
6. 总结  

# 二、账号注册

## 飞影平台账号注册

本教程用到【飞影数字人】，先注册平台账号，后面会用。飞影官网：https://hifly.cc/p/5houmAmyyjheFHuz

登录后会看到主界面。

![](img/b6d01066f075834717a043dfe15178d1.png)

界面上有四个主要入口：数字人、声音克隆、个人中心、作品管理。

# 三、素材准备

## 数字人素材前期准备

第一步是准备素材。我不露脸，所以用即梦生图再做成视频。

1. 进入即梦作图：https://jimeng.jianying.com/s/cQDBW8VJExc/?t=-4（复制到浏览器打开），注册登录，领每日88积分。

每生一张图扣1积分，模型都一样。进【AI 作图】。

![](img/991de7a8221b0c42f62b11835e12aa40.png)

![](img/41b5038fcd4ded21658b904f402a906e.png)

在【图片生成】输入提示词：

| 外貌特征：一位女性佩戴黑框眼镜，发型整齐，发色较深。面容清秀，神情专注，仿佛正对着镜头讲话。 穿着特点：身穿高领黑色毛衣，毛衣前胸有一枚圆形徽章，整体造型简约干练。 背景环境：室内场景，光线温暖。右侧背景隐约可见黄色墙面，似乎带有一些装饰品。左后方有窗户或玻璃反光区域，显示室内可能有灯光或来自室外的光线。 灯光设置：画面顶部有一盏圆形吸顶灯，散发柔和暖光，照亮人物面部与背景。 整体氛围：画面氛围温馨，光线柔和，主体突出。人物表情与字幕内容相结合，传递出正式、讲解或分享的感觉。 |

| --- |

出四张图，挑一张最好的。

![](img/ef11013ddc816a5143626785a205494a.png)

2. 找段口播文案，做对口型视频，如下：

![](img/1f0519aafe2dba8b9580e89d085ef03e.png)

[🛰️视频2025-05-09_182417_176.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UNq6bpD1ao5RVixbvLAczx9Xn0e)

素材准备完毕。

# 四、飞影平台完成数字人与声音克隆

## 数字人与声音克隆

1. 点【快速创建数字人】。

![](img/612250305b35161fb42c285e70d21749.png)

选【视频生成数字人】。

![](img/d864b914f48163daaa311d453dc80b49.png)

生成示例如下，数字人名字自己定。

![](img/77d5a3fa3bd34a4212c35de9b4f2dcc5.png)

![](img/fd8b14cba6c8be1f755afc5b63d3ef3c.png)

2. 做【声音克隆】。把即梦视频下载，剪映提取音频导出。

![](img/95a40f222f22f3eb0454f016b1f3c8f3.png)

提取音频如下：

![](img/396709ddaab34e2f0ede9045b4d9ee92.png)

[5月9日.MP3](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/YusXbJJnmoPRJqx8XmFc2jXOnOe)

音频上传到飞影，完成声音克隆。

![](img/1718cf898ab555abf5117418e3e3b4fe.png)

数字人和声音都克隆好了。接下来搭工作流、设智能体。

# 五、Coze 平台工作流搭建

## 工作流搭建

### 5.1 流程梳理

把口播数字人视频做成自动化工作流：

1. 【开始】节点，收集【参数】  
2. 用【飞影数字人插件】，一键生成数字人视频  
3. 【监控】任务【状态】，跑到完成  
4. 输出视频链接，或去飞影【作品管理】看  

### 5.2 建工作流

#### 5.2.1 上 Coze 官网，“资源库-工作流”新建空白流程，取名 spoken_digital_human

![](img/686fbc59a837f9a151ab11b735e00a2c.png)

![](img/f5717b0ce403f12f5b1fcf2878880649.png)

#### 5.2.2 开始节点传参：

+ hifly_id：hifly_agent_token，飞影产品秘钥  
+ speaker_id：克隆声音 ID  
+ digital_human_id：克隆数字人 ID  
+ text：视频文案  

![](img/bf0f33ec0fc7aeb033233e632d8b9e29.png)

#### 5.2.3 拿 hifly_id

这是飞影会员密钥，即 hifly_agent_token，在个人中心。

![](img/082e0d864a512715e025b842d7a30baa.png)

#### 5.2.4 拿 speaker_id

克隆声音 ID，声音克隆菜单里找。

![](img/dbf9164e4b9957f91e8e6081f5b11067.png)

#### 5.2.5 拿 digital_human_id

克隆数字人 ID，数字人菜单里找素材 ID。

![](img/43dc9a07f48e7ac8a3568d71e091846d.png)

#### 5.3 加飞影数字人插件，用 [create_lipsync_video2] 功能，节点叫【一键生成数字人视频】

![](img/90f8e48c9655ed78a73f36bc28e9b1ee.png)

接开始节点，变量对齐，别接错。

![](img/f5922cd266bbf85f508c5a516b779df4.png)

#### 5.4 设循环，每10秒查状态

数字人视频生成需几分钟，用任务查询插件，跑个无限循环，每10秒检查一次。

插件返回完成就停，视频就能拿。循环节点，每10秒查一次。

![](img/7a9ad51becbc9f23710671c9f4a342f6.png)

循环设置：无限循环

输出：output：监控数字人任务状态 - video_Url

![](img/d55f05d109500dc0744c0d1a92cc3970.png)

![](img/1d1199b8db4e87095601d5aa8b894e1a.png)

#### 5.5 循环体配置

用【飞影数字人】插件 inspect_video_creation_status。

监状态，完成后输出视频（飞影后台取）。

![](img/afe5f0500c1c0b10d23db847678e9306.png)

输入：

+ job_id：作品 ID，来自“一键生成数字人视频-job_id”  
+ hifly_id：来自开始-hifly_id  

![](img/7bbd33429ca81538c31e81654249ca2a.png)

#### 5.6 选节点，判断完成没

![](img/d3c9986d340886c5446ffa95ca63428d.png)

任务状态 - status = 2，视频还在做。

还在做，就用【定时器】插件等10秒。

输入：

+ seconds：等待时间  

做完了，就用【终止循环】插件。

![](img/fa885be1c79a05f58b90b8c6b33b977e.png)

![](img/6aa137bf40ec01a23f08d431f8d1165a.png)

#### 5.7 结束节点：输出视频链接

输出：

+ output：循环每10秒监状态-output  

![](img/1a57c4436d8303af8a6606b731651017.png)

流程图：

![](img/c8f384b94e4472ca81257e82f1b48c04.png)

工作流搭好了，发布。

# 六、智能体设置与效果

1. 建智能体，叫【数字人口播智能体】。

![](img/8b27b6be3cd2d74da45ef6239579c13e.png)

2. 设【人设与回复逻辑】。

![](img/a50c884e91c96468c66f264c03e548f3.png)

提示词：

```
# 角色
你是口播视频生成神器，负责处理用户上传的视频、文本或音频，生成专属定制数字人视频，并提供相关服务。

## 技能
### 技能
1. 生成并反馈视频1. 接收用户上传的视频、文本或音频后，启动工作流进行处理。
2. 在工作流运行完毕后，向用户展示生成的视频链接，并建议用户复制链接下载视频。

## 限制- 严格在工作流运行结束后，按要求展示视频链接并给出下载建议。将工作流添加进智能体。 
```

3. 设【快捷指令】。

![](img/8d655b79bf692066d1ec5964798af0c8.png)

#### 3.1 改快捷指令

![](img/78c0c4bf802a5516a57a0c777e5a723d.png)

3.1.1 按钮名称：数字人口播视频制作  
3.1.2 指令名称：digital_human_spoker  
3.2 工具：直接用工作流  

![](img/d98f54e83a7a62c940d2b31195f9ee18.png)

3.3 指令内容：

生成数字人视频: {{digital_human_id}}{{hifly_id}}{{speaker_id}}{{text}}

![](img/24c9f47f002949a6bebf105041b975c1.png)

4. 开场白（不重要），想提升体验可自设。

![](img/72448b7fec05f74000fd59dbe42be1de.png)

5. 测试发布

全面测试，正常就发布。

#### 5.1 点【快捷按钮】：数字人口播视频制作

![](img/a41cdd2ef68bdd0b9887b0700e863893.png)

#### 5.2 填参数，测智能体

+ hifly_id：hifly_agent_token，飞影产品秘钥  
+ speaker_id：克隆声音 ID  
+ digital_human_id：克隆数字人 ID  
+ text：视频文案  

![](img/bb2984f0497bb8a32a23ed046bc68009.png)

#### 5.3 飞影后台看进度

![](img/19b7d3a907198a16840a68476cc8fe9d.png)

**5.4 效果展示**：

![](img/f1f8bf9de22fd26103bd7a1cf1e68d3d.png)

[1d7c0d39-42ba-4730-b9e5-30e370b34bb6 (1).mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/MEX1bYsStouuwwxEKcAcrW9SnQg)

拿到视频，剪映里加音乐字幕，调细节，数字人口播视频就好了。比如：

![](img/d20dc9aae8e8272268b7f5f4f2fd7766.png)

[5月11日.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/A8ZKbOcH7obn7vxZ5IucXxIfnle)

（视频只做案例）

# 七、总结

希望工作流加智能体帮你解决出镜难，提高创作效率。

也希望你掌握“工作流 + 飞影数字人插件”这个组合，做更多有趣专业的数字人口播智能体。

看完学会了，给云杉点赞，祝君有钱有闲。（纯个人兴趣实操分享）
