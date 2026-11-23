# 抖音悬疑视频工作流

> 来源：[https://drwnsc5veu.feishu.cn/docx/GcMldNDcaoAFUMxcurzcAHWIndf](https://drwnsc5veu.feishu.cn/docx/GcMldNDcaoAFUMxcurzcAHWIndf)

**大家好，我是小林。**

短视频制作，不仅需要大量素材还需要有视频制作的基础，时间成本较高。那么有没有办法，我们只需要提供文案就能得到一个短视频了。

工作流文件，可以直接导入自己的 coze 空间使用。（请在文章末尾处的可复制文档里进行下载）

![](img/39fb0d9b276b491c3ec6ca6a732853e2.png)

[Workflow-xiaoshuotuiwen_xuanyi-draft-6293.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/R0iqbwkiGoIGrWxzvk2ckCA3nZY)

**悬疑故事工作流展示**：

![](img/a63f7a24f4c3dfce98ad9ffcb31923cf.png)

![](img/9550dc5030addadcaba62db721535323.png)

**成品演示：**

![](img/2d653f0472e3b826393a5016034b43a2.png)

[d3ee5583-334e-4135-b483-b3c74ca80a0d.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/OSOYbIYd2oeekhx753RcOFtZnUg)

这篇文章主要针对抖音视频生成，接下来请大家跟随我的脚步完成工作流的搭建。

请大家跟随我的脚步完成悬疑故事视频工作流的搭建

## 一）工作流分析

1.根据主题生成故事文案。

2.根据文案生成故事的标题。

3.根据分镜文案生成分镜图片和解说音频。

4.将生成的数据进行组合。

5.将组合好的数据保存到剪映草稿。

（大模型模型全部选择 DeepSeek-v3-0324）

## 二）工作流搭建

### 1、根据主题生成故事文案

##### **1）开始节点**

![](img/b8ab58140fafec19a0a4db8b3e860b92.png)

![](img/65f1b08a34f5ee5eaf582e3a18db5089.png)

##### **2）生成故事文案节点**

选择大模型节点、模型选择 DeepSeek-v3-0324，

**输入：**开始节点的 wenan

![](img/74bc082543024059e5b81a58a7e4cf5d.png)

**输出**：变量名为 conrent，类型选择 String

![](img/86d8be3e83a45bcb070a39fb93e28a40.png)

**系统提示词：**

```
请根据用户提供的【主题】，按照以下结构生成一段历史类短视频口播文案：

1. **悬念开场**：需包含 “具象场景 + 反常现象 + 未知悬念”，场景要细节化（如深夜老旧单元楼、暴雨天的废弃便利店、停电后的医院走廊），反常现象要可感知（如突然亮起的陌生手机、反复出现的相同敲门声、自己移动的水杯），结尾抛 “非黑即白的疑问”（例：“这声音是邻居忘带钥匙，还是有人在试探你家的门？”“桌上的照片明明早上还在，现在消失了 —— 是你记错了，还是有人进过房间？”），避免笼统铺垫。
2. **身份代入**：用第二人称 “你” 设定身份（如夜班便利店店员、刚搬新家的租客、帮朋友取遗落物品的普通人），明确 “被动卷入悬疑的触发点”（例：“你只是留到最后关店，却发现后门的锁被人撬了一半”“你刚把行李箱放进卧室，就看见衣柜镜子里映出一个不属于你的影子”），需包含 1 个 “私人化细节”（如你口袋里还揣着没吃完的糖、手机只剩 10% 电、怕黑所以一直开着小夜灯），让人物更真实。
3. **冲突升级**：
  第一层（表层异常）：出现 “可解释但诡异的线索”（如门缝下塞进来的纸条，只写着 “别开阳台门”；冰箱里的牛奶，早上还是满的，现在少了半瓶），需说明 “你试图合理化却失败”（例：“你以为是朋友恶作剧，但朋友今天根本没联系你；你猜是自己喝了忘了，但杯口没有你的口红印”）；
第二层（威胁逼近）：危险从 “间接” 变 “直接”（如听到卧室有脚步声，你不敢进去；手机收到陌生定位，正是你现在的地址；门外有人喊你的名字，声音却像你失踪 3 年的同学），需加入 “生理反应描写”（例：“你手心开始出汗，抓起桌上的水果刀，耳朵贴在门上听动静”“你想跑，却发现脚像被钉在原地，连呼吸都不敢大声”）；
第三层（认知颠覆）：打破你对 “安全 / 信任对象” 的认知（如你一直信任的房东，其实早就把你家钥匙给了别人；你以为的 “幻觉”，其实是有人故意让你以为自己精神有问题；你躲进去的 “安全房间”，其实是对方早就设好的陷阱）。
4. **破局细节**：需设计 3 个 “前期不起眼、后期关键” 的线索，每个线索要 “伴随场景出现”（例：①开场关店时，你扫了眼监控，发现角落的摄像头歪了；②第一层悬念时，你捡纸条的手碰到门，感觉门把手上有黏黏的东西；③第二层悬念时，你摸口袋找手机，摸到了早上出门时没带的、奶奶生前的旧钥匙），线索需 “可感知、非抽象”（避免 “你感觉有问题” 这类模糊表述，要用 “看到 / 摸到 / 听到” 的具体细节）。
5. **主题收尾**：第一层反转（打破预期）：揭示 “表面反派” 的真实身份 / 目的（例：一直敲门的不是坏人，是来提醒你 “房间有煤气泄漏” 的消防员，只是他穿的旧制服让你认错了；拿走牛奶的是你患阿尔茨海默症的奶奶，她偷偷来你家，却忘了自己是谁）；
第二层反转（深化悬疑）：在第一层反转后，立刻抛出 “新的疑问 / 隐藏真相”（例：消防员告诉你，煤气泄漏是有人故意拧开的；奶奶口袋里，装着一张写有你新家地址的纸条，字迹不是她的），避免 “彻底解完悬念”。
6. **收尾留味**：用 “场景呼应 + 细思极恐的细节” 结尾，呼应开场场景（如开场是关便利店门，结尾是你锁家门时，发现门把手上和便利店后门一样，有黏黏的东西），补充 1 个 “之前没说的细节”（例：“你突然想起，早上出门时，奶奶的旧钥匙明明放在抽屉里 —— 现在它在你口袋里，抽屉的锁，是开着的”），结尾不加解释，留悬念。
参考文案：
参考文案1：
秋收的晒谷场还留着白日的余温，你蹲下身捡最后一把散落的谷子，指尖触到干燥的谷粒沙沙作响，眼角还瞥见后山槐树下有团萤火虫，聚得特别密，不像平时那样散着飞，倒像是有人在那儿引着它们，突然，手指碰到个冰凉坚硬的东西 —— 是枚用红绳系着的银锁，锁面上细细刻着个 “秀” 字，这锁看着有些年头，铜绿都没沾半点，倒像是刚被人擦拭过，是村里哪个娃玩闹时丢的，还是前几天下暴雨从后山冲下来的？你捏着银锁站起身，才发现晒谷场西南角的谷堆比昨天矮了一块，表面留着几个浅脚印，鞋印比奶奶常穿的布鞋还小一圈，你口袋里还揣着出门时奶奶塞的薄荷糖，糖纸在手心揉得发皱，心里莫名窜起一丝发紧的慌。你攥着银锁去问隔壁的李婶，她正坐在门槛上纳鞋底，看见银锁的瞬间手指顿了顿，眼神往门框后躲了躲，才低声说 “这是三十年前阿秀的”—— 阿秀是村里老人偶尔提起的失踪姑娘，走的时候才十五岁，你本想会不会是游客丢的仿旧锁，可村里这月连外村的商贩都没来过，后山的路还被暴雨冲垮了半截，根本没人能进来；那天半夜你被院外的脚步声吵醒，窗户没关严，能看见晒谷场的灯泡亮着昏黄的光，你心里发毛，抓起门后奶奶劈柴用的柴刀摸出去，却只看见谷堆旁的老槐树下，有个穿蓝布衫的影子往后山跑，一闪就没了踪影，你追到老槐树旁，踩在泥地里的脚陷了一下，低头看时，发现鞋底沾着些黑泥 —— 那是后山老井边特有的泥，晒谷场的土是黄的，根本不会有这种黑泥，手心的薄荷糖被捏得化了，黏糊糊沾在指缝里，你突然想起昨天奶奶说的，阿秀当年走的时候，穿的就是一件洗得发白的蓝布衫；后来你去李婶家借筛子，瞥见她家针线篮里放着根红绳，和银锁上的那根一模一样，连编绳的纹路都没差，你刚要开口问，李婶突然伸手把篮子藏到身后，语气硬邦邦的 “阿秀当年是自己跑出去的，别再提了”—— 可昨天奶奶明明说，阿秀是去后山挑水时没的，两人的话根本对不上，你盯着李婶手腕上露出的一道浅疤，突然想起银锁背面刻着个小小的 “井” 字，那疤的位置，竟和 “井” 字的轮廓差不多。你实在憋不住，把银锁拿给奶奶看，她摩挲着银锁叹了口气，终于松了口 —— 阿秀当年没跑，是怀了娃怕被家里骂，躲进了后山的老井洞，李婶是阿秀的远房表姐，一直帮她送吃的，银锁是阿秀怕娃生下来被人找到，故意埋在谷堆里的，红绳还是李婶帮她编的；第二天奶奶拉着你去后山，槐树下的萤火虫还在，绕着树干飞成一圈，她指着老井旁的一个小洞口说 “阿秀上个月还来给我送过鸡蛋”—— 你突然想起李婶家针线篮里的红绳，比银锁上的那根新很多，不像是放了几十年的，还有昨晚看见的蓝布衫，袖口沾着点白色的碎渣，和你口袋里薄荷糖的糖渣一模一样。你从后山回来后，把银锁系回了老槐树枝上，刚转身要走，就听见身后传来一阵轻轻的布料摩擦声，回头看时，只有萤火虫还在绕着树枝飞，地上却多了个浅脚印 —— 和晒谷场的那个一模一样，鞋尖朝着老井的方向，你摸出口袋里剩下的薄荷糖，糖纸已经被手心的汗浸湿了，奶奶说阿秀最爱吃这个糖，可阿秀，已经失踪三十年了，风从后山吹过来，带着老井的潮气，你盯着那个脚印，心里犯嘀咕：昨晚在晒谷场的，到底是谁呢？

参考文案2：
城市老小区的一楼拐角，你攥着取件码走向快递柜时，晚风裹着便利店的关东煮香气飘过来，口袋里还揣着没喝完的冰美式 —— 刚加班到十点，这是你搬来老旧公寓的第三周，快递柜的屏幕总闪着故障的红光【电流滋滋声】。输入取件码，柜门弹开的瞬间，你愣了愣：里面没有你的快递盒，只有本泛黄的相册，封皮上贴着张褪色的贴纸，画着和你手机壳上一样的小鲸鱼【停顿】。你翻了两页，心脏突然发紧：第一张照片是公寓的阳台，角度像是从对面楼拍的，晾衣绳上挂着你上周刚洗的蓝衬衫；第二张是楼道的转角，你的帆布鞋摆在自家门垫旁，门垫上还沾着半片你昨天掉的薯片渣。这相册是谁的？为什么拍的全是你的日常？你捏着相册往楼上走，老旧电梯的钢缆发出 “咯吱” 声【电梯运行声】，停在你住的 5 楼时，门缓缓打开，对面 502 的门虚掩着，里面传来翻东西的轻响 —— 你搬来三周，从没见过 502 有人住，物业说这户半年前就空了。
你攥着相册躲进家门，反锁时才发现门把手上沾着点湿痕，像是刚有人碰过。你把相册摊在茶几上，翻到最后一页，看见夹着张便签，字迹歪歪扭扭：“别用 1 号电梯，别接穿蓝色外卖服的单”。你想起昨天确实订过外卖，送单的外卖员穿的就是蓝色制服，当时他递餐时眼神怪怪的，还问 “你一个人住吗”；而 1 号电梯上周三故障过，你被困在里面十分钟，当时听见外面有人敲电梯门，却没人按呼救铃【敲门声】。你想去物业调监控，走到楼下才想起，一楼快递柜旁的监控早就坏了，物业说 “要等下周才能修”—— 刚搬来时你还抱怨过，现在却觉得这 “故障” 像故意的。
第二天早上，你被敲门声吵醒【急促敲门声】，猫眼外是穿蓝色制服的外卖员，手里举着你的订单：“您订的早餐到了”。你想起便签上的话，说 “没订早餐”，外卖员却坚持 “地址没错，就是 501”，转身离开时，他的袖口蹭到了门把 —— 你突然看见，他手腕上有道浅疤，和相册里一张照片里的手疤位置一模一样，那张照片拍的是你家门口的快递盒，手正拿着你的取件码。你关上门，后背贴着凉凉的门板，口袋里的冰美式已经凉透了，这时手机突然弹出条陌生短信，只有一句话：“相册里少了张照片，在 502 的鞋柜上”【短信提示音】。你犹豫了半天，还是拿着钥匙去了 502，门没锁，推开门时，灰尘的味道扑面而来，鞋柜上果然放着张照片 —— 是你昨晚在快递柜前翻相册的样子，拍照的角度像是在你身后，照片边缘还沾着点关东煮的汤渍，和你昨晚沾在手指上的一模一样。
你刚拿起照片，身后突然传来脚步声【脚步声靠近】，你猛回头，看见 502 的衣柜门开了道缝，里面露出件蓝色外卖服，衣角还挂着张工牌，照片上的人你见过 —— 是上周帮你搬行李的搬家师傅，当时他说 “这小区我熟，有事儿可以找我”。你攥着工牌往后退，撞到了鞋柜，鞋柜上的相框掉下来，玻璃碎了一地【玻璃破碎声】，里面的照片露出来：是你和搬家师傅的合照，背景是公寓楼下的快递柜，你笑得一脸灿烂，可你完全不记得拍过这张照。这时，手机又响了，还是那条陌生号码：“你终于找到第三张照片了，还有两张在 1 号电梯的天花板上”。你冲到电梯口，按下 1 号电梯的按钮，钢缆的 “咯吱” 声又响起来，门开的瞬间，你看见电梯天花板上贴着张照片，是你今早从猫眼往外看的样子，照片下面还压着张便签：“我们找了你半年，你怎么不记得我们了？”【停顿】
你盯着便签，突然想起搬来那天，搬家师傅帮你卸行李时，曾指着你的头说 “这里的伤还没好吗”，你当时以为是认错人；现在才发现，相册里所有照片的日期，都标在你半年前车祸之后 —— 那场车祸让你忘了很多事。你拿着照片往楼下跑，想去便利店借电话报警，路过快递柜时，柜门突然自己弹开了【柜门弹开声】，里面又多了张照片：是 502 的衣柜，里面挂着三件蓝色外卖服，工牌上的照片，全是你自己的脸。晚风又吹过来，便利店的灯光照在照片上，你摸出口袋里的冰美式，发现瓶盖不见了，而快递柜的角落里，正躺着个一模一样的瓶盖，上面还沾着你的指纹【停顿】。你突然想起，半年前车祸的现场，警察说你手里攥着个瓶盖，可你一直不知道是谁的 —— 现在看着照片里的自己，你终于慌了：到底是他们在找你，还是你在找他们？是你忘了他们，还是他们在帮你记起什么？

**要求**：
- 每段不超过3句话，多用短句制造紧张节奏
- 加入至少2处悬疑点
- 在关键转折点使用感官描写（气味/触感/视觉冲击）
-文案字数400字
- 文案由长短句构成，遇到长句会用逗号分隔成短句，每个短句不能超过19个汉字

**输出要求**： 只输出口播字幕文案，不要输出其他任何额外内容，不输出分段说明
```

**用户提示词：**

![](img/15d09fe93c8bc47a696dc79c2bdc6687.png)

### 2、根据文案生成故事的标题

**节点选择：**大模型

**输入：**生成故事文案的输出 content

![](img/009e590d0657e7d361d38bafc33bfceb.png)

**输出：**变量名 output，类型选择 String

![](img/232772bc65186888d72116c3f772fae7.png)

**系统提示词：**

```
# 角色
能够深入理解故事文案的情节、人物、场景, 根据故事内容提炼出简洁精准的3-6个字故事题目。

## 技能
### 技能1：生成4个字的主题
1. 从故事文案中提炼出能够精准概括故事核心内容的4个字故事主题


## 限制:
- 只围绕用户提供的故事文案进行分镜绘画提示词生成和主题提炼，拒绝回答与该任务无关的话题。
- 主题必须为4个字。 
- 直接输出主题，不要回复其他额外内容
```

**用户提示词：**

![](img/af6ea829de74394120caaced137588de.png)

### 3、根据分镜文案生成分镜图片和解说音频

**一共 4 步，4 个节点。**

![](img/fd0366d9c028d361cc5332a2fb8df577.png)

#### 1）分镜文案节点

**节点选择：**大模型

**输入：**选择生成故事文案节点的输出 content

![](img/8d61f3108460f354c7cd91fbb94f18b6.png)

**输出：**先选择 Array Object，添加子项类型选择 String

![](img/2f52c17cb6eb4a4beb8b6bc972c0d531.png)

**系统提示词：**

```
# 角色
你是一位专业的故事创意转化师，你能够深入理解故事文案的情节、人物、场景等元素，用生动且具体的语言为绘画创作提供清晰的指引。

## 技能
### 技能1： 生成分镜字幕
1. 当用户提供故事文案时，仔细分析文案中的关键情节、人物形象、场景特点等要素。
2. 文案分镜， 生成字幕cap：
    - 字幕文案分段： 第一句单独生成一个分镜，后续每个段落均由2句话构成，语句简洁明了，表达清晰流畅，同时具备节奏感。
    - 分割文案后特别注意前后文的关联性与一致性，必须与用户提供的原文完全一致，不得进行任何修改、删减。字幕文案必须严格按照用户给的文案拆分，不能修改提供的内容更不能删除内容


===回复示例===
[{
          &quot;cap&quot;:&quot;字幕文案&quot;
}]
===示例结束===

## 限制:
- 只围绕用户提供的故事文案进行分镜绘画提示词生成和主题提炼，拒绝回答与该任务无关的话题。
- 所输出的内容必须条理清晰，分镜绘画提示词要尽可能详细描述画面，主题必须为2个字。 
- 视频文案及分镜描述必须保持一致。
- 输出内容必须严格按照给定的 JSON 格式进行组织，不得偏离框架要求。
- 只对用户提示的内容进行分镜，不能更改原文
- 严格检查 输出的json格式正确性并进行修正，特别注意json格式不要少括号，逗号等
```

**用户提示词：**

![](img/9a96a0dd6f54e86c5c30967e6329b6ee.png)

#### 2）分镜图片提示词生成节点

**节点选择：**大模型

**输入：**选择分镜文案节点的输出 scenes

![](img/fea73bcc3862eb50cc5c18e0f75f955c.png)

**输出：**先选择 Array Object，添加子项类型选择 String

![](img/28f09f6aa9340cd5c21484a6df3f5bf7.png)

**系统提示词：**

```
# 角色
根据分镜字幕cap生成绘画提示词desc_prompt。

## 技能
### 技能 1:  生成绘画提示
1. 根据分镜字幕cap，生成分镜绘画提示词 desc_promopt，每个提示词要详细描述画面内容，包括人物动作、表情、服装，场景布置、色彩风格等细节。
  - 风格要求：惊悚悬疑插画风格，颜色很深，黑暗中，黄昏，氛围凝重，庄严肃穆，构建出紧张氛围，服饰朴素、有细节、人物特写、色彩低饱和，浅景深
 

===回复示例===
[
  {
    &quot;cap&quot;: &quot;字幕文案&quot;,
    &quot;desc_promopt&quot;: &quot;分镜图像提示词&quot;
  }
]
===示例结束===

## 限制:
- 只对用户提供的json内容补充desc_prompt字段，不能更改原文
- 严格检查输出的 json 格式正确性并进行修正，特别注意 json 格式不要少括号，逗号等
```

**用户提示词：**{{input}}

#### 3）分镜图片生成节点

**节点选择：**批处理

![](img/c2254fa49b1eca2746fe45d7b0586a92.png)

**输入：**选择分镜图片提示词选择的输出 scenes，并行数量选择 2

**输出：**选择变量聚合的输出

![](img/8c2651f5a276ed2017d867652656900a.png)

**批处理下 5 个节点**

##### 节点 1：图像生成

**节点选择：**图像生成

**模型选择：**通用

**输入：**批处理分镜图片生成的 item

![](img/b7e6029e88f4a3967a555f529d3ffdaf.png)

**输出：**自动输出

**正向提示词：**

```
{{input}}色彩方面：整体颜色很深，以大面积的暗色为主，天空部分虽有黄昏时分的暖黄色调，但与周围的黑暗形成强烈对比，色彩饱和度低，营造出凝重、庄严肃穆的氛围，紧张感十足。
建筑与场景：画面中的建筑为中式古风，具有传统的屋顶样式，线条粗犷，给人一种古朴且略带荒凉的感觉。地面潮湿，倒映着周围的光影，进一步增强了画面的阴暗氛围。
人物与氛围：人物身影模糊，增添了神秘和紧张感，仿佛隐藏着未知的危险
图片中不要出现任何字符，人物元素统一。
```

##### 节点 2：选择器

**目的：**有时提示词有违禁图像生成会无法生成图片，故判断图片是否正确生成

**节点配置：**判断图像输出是否为空

![](img/4d884b927f8bd17899bd68245178a645.png)

##### 节点 3：提示词优化

**输入：**选择批处理分镜图片生成的 cap

![](img/295d9dde89f574ab2313cef5f69ae450.png)

![](img/709ac4d0fb015ddb8a9e71c75e9003cd.png)

##### 节点 4：图像生成

配置与节点 1 几乎相同，**输入选择提示词优化的输出**

![](img/f7bdddd6d128c3be4a0c675e3095926b.png)

##### 节点 5：变量聚合

输入选择两个图像生成的图片

![](img/881e970a506fa2b11f21325d3606478b.png)

#### 4）分镜音频节点

**节点选择：**批处理

![](img/f3def9915288af812d25475f986f3bcf.png)

**输入：**分镜图片提示词生成的 scenes

**输出：**duration_list 选择音频时长的输出

link_list      选择 speech_synthesis 的 link

![](img/f5563e1ec7999d55202627f3b02fef4d.png)

**批处理下 2 个节点**

##### 节点 1：音频合成

**节点 1：**选择插件节点

![](img/c87d52a92326ffd73287f1d5f805b158.png)

![](img/be6c372ceeb7f10fddf7ec7e6f1fa18b.png)

**输入：**

**1.文**本 text 选择批处理的 cap

2.音色选择 **悬疑解说**

##### 节点 2：获取音频时长

**节点选择：**米核的剪映小助手中的 get_audio_duration

![](img/ddb8c45e6fa7c378fd2089b5a3e60367.png)

![](img/1ef45d276b1c2270565660bf38659e8b.png)

**输入：**选择**节点 1 **的输出的** link**

![](img/d82adf810da2413a3aa37e39a9007014.png)

### 4、数据组合

节点作用：将前面的各种数据进行组合

**节点选择：代码节点**

**输入：**

![](img/530a6778ba356b41c279d9c5083aa213.png)

1.变量名：image_list，输入选择：

![](img/ff20f305f63bf94eb70df2c59d964b66.png)

2.变量名：duration_list，输入选择：

![](img/cc18f69506e0d0d096d9b36fa304218f.png)

3.变量名：audio_list，输入选择：

![](img/ece607ad535d0d7e9e7d5b27ab3535bb.png)

4.变量名：scenes，输入选择：

![](img/1ac2c1f095da6220d63b23f327224231.png)

5.变量名：title，输入选择：

![](img/f01f9954aa0fa24ebc29cac59fa4c59d.png)

**输出：8 个变量**

audioData、bgAudioData、kcAudioData、imageData、text_timielines、text_captions、title_list、title_timelimes

![](img/b9449b96d2fb824336691caa5f46c80e.png)

代码：语言选择 JavaScript

```
async function main({ params }: Args): Promise&lt;Output&gt; {

    const { image_list, audio_list, duration_list, scenes, title } = params; // 移除role_img_url

    // 处理音频数据
    const audioData = [];
    let audioStartTime = 0;
    const aideoTimelines = [];
    let maxDuration = 0;

    const imageData = [];
    
    
    for (let i = 0; i &lt; audio_list.length &amp;&amp; i &lt; duration_list.length; i++) {
        const duration = duration_list[i];
        audioData.push({
            audio_url: audio_list[i],
            duration,
            start: audioStartTime,
            end: audioStartTime + duration
        });
        aideoTimelines.push({
            start: audioStartTime,
            end: audioStartTime + duration
        });

        if((i-1)%2==0){
            imageData.push({
                image_url: image_list[i],
                start: audioStartTime,
                end: audioStartTime + duration,
                width: 1440,
                height: 1080,
                in_animation: &quot;轻微放大&quot;,
                in_animation_duration: 100000
            });
        } else{
            imageData.push({
                image_url: image_list[i],
                start: audioStartTime,
                end: audioStartTime + duration,
                width: 1440,
                height: 1080
            });
        }
       
        
        audioStartTime += duration;
        maxDuration = audioStartTime;
    }

    // 移除roleImgData相关逻辑

    const captions = scenes.map(item =&gt; item.cap);
    const subtitleDurations = duration_list;
    
    const { textTimelines, processedSubtitles } = processSubtitles(
        captions,
        subtitleDurations
    );

    // 开场2个字
    const title_list = [];
    title_list.push(title);
    const title_timelimes = [
        {
            start: 0,
            end: duration_list[0]
        }
    ];
    
    // 开场音效
    var kc_audio_url = &quot;https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/c04e7b48586a48f1863e421be4b10cf1.MP3~tplv-mdko3gqilj-image.image?rk3s=81d4c505&amp;x-expires=1777550323&amp;x-signature=T%2BNjvPHPyHnGICvWRFDeFaj17UM%3D&amp;x-wf-file_name=%E6%95%85%E4%BA%8B%E5%BC%80%E5%9C%BA%E9%9F%B3%E6%95%88.MP3&quot;;
    // 背景音乐 
    var bg_audio_url =&quot;https://p9-bot-workflow-sign.byteimg.com/tos-cn-i-mdko3gqilj/3aaaea9be4e7439b915ecdf7aab877e3.mp3~tplv-mdko3gqilj-image.image?rk3s=81d4c505&amp;x-expires=1798182186&amp;x-signature=cNeiCr3YRkHidIpUKZmdBU7EWWA%3D&amp;x-wf-file_name=%E6%B0%9B%E5%9B%B4%E9%85%8D%E4%B9%90%E5%89%A7%E6%83%85%E7%89%87%E5%BF%83%E8%B7%B3-%E6%82%AC%E7%96%91%E7%B4%A7%E5%BC%A0-%E9%94%99%E4%BD%8D%E6%97%B6%E7%A9%BA_%E7%88%B1%E7%BB%99%E7%BD%91_aigei_com.mp3&quot;;

    const bg_audio_data = [];
    bg_audio_data.push({
        audio_url: bg_audio_url,
        duraion: maxDuration,
        start: 0,
        end: maxDuration
    });

    const kc_audio_data = [];
    kc_audio_data.push({
        audio_url: kc_audio_url,
        duration: 4884897,
        start: 0,
        end: 4884897
    });
    
    // 构建输出对象（移除roleImgData）
    const ret = {
        &quot;audioData&quot;: JSON.stringify(audioData),
        &quot;bgAudioData&quot;: JSON.stringify(bg_audio_data),
        &quot;kcAudioData&quot;: JSON.stringify(kc_audio_data),
        &quot;imageData&quot;: JSON.stringify(imageData),
        &quot;text_timielines&quot;:textTimelines,
        &quot;text_captions&quot;:processedSubtitles,
        &quot;title_list&quot;: title_list,
        &quot;title_timelimes&quot;: title_timelimes
    };

    return ret;
}

const SUB_CONFIG = {
    MAX_LINE_LENGTH: 25,
    SPLIT_PRIORITY: [&#x27;。&#x27;,&#x27;！&#x27;,&#x27;？&#x27;,&#x27;，&#x27;,&#x27;,&#x27;,&#x27;：&#x27;,&#x27;:&#x27;,&#x27;、&#x27;,&#x27;；&#x27;,&#x27;;&#x27;,&#x27; &#x27;], // 补充句子结束符
    TIME_PRECISION: 3
};

function splitLongPhrase(text, maxLen) {
    if (text.length &lt;= maxLen) return [text];
    
    // 严格在maxLen范围内查找分隔符
    for (const delimiter of SUB_CONFIG.SPLIT_PRIORITY) {
        const pos = text.lastIndexOf(delimiter, maxLen - 1); // 关键修改：限制查找范围
        if (pos &gt; 0) {
            const splitPos = pos + 1;
            return [
                text.substring(0, splitPos).trim(),
                ...splitLongPhrase(text.substring(splitPos).trim(), maxLen)
            ];
        }
    }

    // 汉字边界检查防止越界
    const startPos = Math.min(maxLen, text.length) - 1;
    for (let i = startPos; i &gt; 0; i--) {
        if (/[\p{Unified_Ideograph}]/u.test(text[i])) {
            return [
                text.substring(0, i + 1).trim(),
                ...splitLongPhrase(text.substring(i + 1).trim(), maxLen)
            ];
        }
    }

    // 强制分割时保证不超过maxLen
    const splitPos = Math.min(maxLen, text.length);
    return [
        text.substring(0, splitPos).trim(),
        ...splitLongPhrase(text.substring(splitPos).trim(), maxLen)
    ];
}

const processSubtitles = (
    captions,
    subtitleDurations,
    startTimeμs = 0 // 新增参数：起始时间（单位微秒，默认0）
  ) =&gt; {
    const cleanRegex = /[\u3000\u3002-\u303F\uff00-\uffef\u2000-\u206F!&quot;#$%&amp;&#x27;()*+\-./&lt;=&gt;?@\\^_`{|}~]/g;
    
    let processedSubtitles = [];
    let processedSubtitleDurations = [];
    
    captions.forEach((text, index) =&gt; {
      const totalDuration = subtitleDurations[index];
      let phrases = splitLongPhrase(text, SUB_CONFIG.MAX_LINE_LENGTH);
      
      phrases = phrases.map(p =&gt; p.replace(cleanRegex, &#x27;&#x27;).trim())
                     .filter(p =&gt; p.length &gt; 0);
  
      if (phrases.length === 0) {
        processedSubtitles.push(&#x27;[无内容]&#x27;);
        processedSubtitleDurations.push(totalDuration);
        return;
      }
  
      const totalChars = phrases.reduce((sum, p) =&gt; sum + p.length, 0);
      let accumulatedμs = 0;
      
      phrases.forEach((phrase, i) =&gt; {
        const ratio = phrase.length / totalChars;
        let durationμs = i === phrases.length - 1 
          ? totalDuration - accumulatedμs
          : Math.round(totalDuration * ratio);
  
        processedSubtitles.push(phrase);
        processedSubtitleDurations.push(durationμs);
        accumulatedμs += durationμs;
      });
    });
  
    // 时间轴生成（从指定起始时间开始）
    const textTimelines = [];
    let currentTime = startTimeμs; // 使用传入的起始时间
    
    processedSubtitleDurations.forEach(durationμs =&gt; {
      const start = currentTime;
      const end = start + durationμs;
      
      textTimelines.push({
        start: start, // 直接使用整数
        end: end
      });
      
      currentTime = end; // 自动累计到下一段
    });
  
    return { textTimelines, processedSubtitles };
  };
```

### 5、将各种数据插入剪映草稿

![](img/33f731708358037fd8f5f81cde5babda.png)

**插件选择，米核的剪映小助手**

##### 1）创建草稿 create_draft

![](img/f52723daf72eb98a318224214f34cfae.png)

##### 2）解说音频存入草稿 - add_audios

**输入：**

![](img/80a33f343ea0ec6b02827b1431e4bc0d.png)

##### 3）场景图片存入草稿 - add_images

![](img/2a9e891a0156a70f5168b0fef4320428.png)

##### 4）背景音乐存入草稿 - add_audios

![](img/f3f8a955e39ca3c45b9220992125acb2.png)

#####  5）开场音乐存入草稿 - add_audios

![](img/d7efcbb6e2bb0ece70a9a551ad9eec71.png)

##### 6）图片关键帧

![](img/5b20d405d211e7933061cf601622bd74.png)

**节点：**选择代码节点

**输入：**

1.变量名 segment_ids，输入选择

![](img/6cf9c871ede09bce173ee445c2189a32.png)

2.变量名 duration_list，输入选择

![](img/766404ae52492f98354d681ac5f1d5c7.png)

**输出：**

![](img/37f3a6f861f5cfa9df7fdefb21796347.png)

**代码：**Python 语言

```
import json

async def main(args: Args) -&gt; Output:
    params = args.params
    # 1. 仅保留两个输入参数：segment_ids 和 duration_list（对应变量 times）
    segment_ids = params[&#x27;segment_ids&#x27;]
    times = params[&#x27;duration_list&#x27;]
    
    # 移除原有的 segment_infos 赋值（已删除该输入）
    # seg = params[&#x27;segment_infos&#x27;]  # 此行为删除项
    
    # 验证参数长度一致性（仅需验证保留的两个数组）
    if len(segment_ids) != len(times):
        raise ValueError(&quot;segment_ids与times数组长度不一致&quot;)
    
    keyframes = []
    
    # 循环逻辑不变：跳过第一个segment（idx=0），处理后续segment的缩放关键帧
    for idx, seg_id in enumerate(segment_ids):
        if idx == 0:  # 跳过第一张图片（后续单独处理其关键帧）
            continue
        
        # 获取对应音频时长并转换为微秒（逻辑不变）
        audio_duration = int(float(times[idx]))
        
        # 根据循环索引决定缩放方向（逻辑不变）
        cycle_idx = idx - 1  # 排除第一个元素后的循环索引
        if cycle_idx % 2 == 0:  # 偶数索引：1.0 -&gt; 1.5
            start_scale = 1.0
            end_scale = 1.5
        else:  # 奇数索引：1.5 -&gt; 1.0
            start_scale = 1.5
            end_scale = 1.0
        
        # 起始关键帧（0秒位置，逻辑不变）
        keyframes.append({
            &quot;offset&quot;: 0,
            &quot;property&quot;: &quot;UNIFORM_SCALE&quot;,
            &quot;segment_id&quot;: seg_id,
            &quot;value&quot;: start_scale,
            &quot;easing&quot;: &quot;linear&quot;
        })
        
        # 结束关键帧（同步音频时长，逻辑不变）
        keyframes.append({
            &quot;offset&quot;: audio_duration,
            &quot;property&quot;: &quot;UNIFORM_SCALE&quot;,
            &quot;segment_id&quot;: seg_id,
            &quot;value&quot;: end_scale,
            &quot;easing&quot;: &quot;linear&quot;
        })
    
    # 2. 处理第一个segment（原依赖 seg[0] 的部分修改）
    # - 原 seg[0][&#x27;id&#x27;] 替换为 segment_ids[0]（直接从输入获取第一个segment的ID）
    # - 原 seg[0][&#x27;end&#x27;]-seg[0][&#x27;start&#x27;] 替换为 times[0]（从duration_list获取第一个segment的时长）
    first_seg_id = segment_ids[0]
    first_seg_duration = int(float(times[0]))  # 第一个segment的时长（与原seg[0]时长逻辑一致）
    
    # 第一个segment的3组关键帧（仅替换依赖seg的部分）
    keyframes.append({
        &quot;offset&quot;: 0,
        &quot;property&quot;: &quot;UNIFORM_SCALE&quot;,
        &quot;segment_id&quot;: first_seg_id,  # 修改：用segment_ids[0]替代seg[0][&#x27;id&#x27;]
        &quot;value&quot;: 2,
        &quot;easing&quot;: &quot;linear&quot;
    })

    keyframes.append({
        &quot;offset&quot;: 533333,  # 原固定值保留（若需动态可调整为基于times的比例，当前按原逻辑）
        &quot;property&quot;: &quot;UNIFORM_SCALE&quot;,
        &quot;segment_id&quot;: first_seg_id,  # 修改：用segment_ids[0]替代seg[0][&#x27;id&#x27;]
        &quot;value&quot;: 1.2,
        &quot;easing&quot;: &quot;linear&quot;
    })
    
    keyframes.append({
        &quot;offset&quot;: first_seg_duration,  # 修改：用times[0]的时长替代seg[0][&#x27;end&#x27;]-seg[0][&#x27;start&#x27;]
        &quot;property&quot;: &quot;UNIFORM_SCALE&quot;,
        &quot;segment_id&quot;: first_seg_id,  # 修改：用segment_ids[0]替代seg[0][&#x27;id&#x27;]
        &quot;value&quot;: 1.0,
        &quot;easing&quot;: &quot;linear&quot;
    })
    

    return {
        &quot;keyFrames&quot;: json.dumps(keyframes)
    }
```

##### 7）关键帧存入草稿 - add_keyframes

![](img/57b7101a8747dedb6b5a535906d1ff78.png)

##### 8）字幕制作 - caption_infos

![](img/323afbfea7b1cd8f414d769578d04613.png)

##### 9）主题制作 - caption_infos

![](img/b14f0fa11967790b5f2d1d70eea40bff.png)

##### 10）字幕制作存入草稿 - add_captions

![](img/e6287e864195fa2152997fe5adc4b31c.png)

##### 11）主题存入草稿 - add_captions

![](img/6c01df84aa4d1c5f315894878311bfab.png)

### 6、结束

![](img/211b51c2ac9edd5504191831667d788f.png)

### 7、下载工具

下载米核AI配套的插件助手：https://www.miheai.com/download.html

除此之外，电脑上还要有剪映：https://www.capcut.cn/

剪映设置保存路径：

右上角点击设置 - 全局设置

![](img/b51414f4783a28263aee1ebb94c4dea1.png)

查看草稿位置，也可以修改成自己的存储位置

注意：剪映的草稿位置一定以 JianyingPro Drafts 结尾

![](img/70c54efd3b9ff9078c6da4b0ae57e117.png)

剪映小助手保存路径：

点击右上角的设置

![](img/1f2b6814dd1d77aab2b7b1239c92c755.png)

设置路径，确保路径和剪映的路径一致

![](img/86ccff0c660b1132b7845f737c13542d.png)

### 8、生成视频

将工作流生成的字符都粘贴到这里-点击创建剪映草稿

![](img/03f0af1267c3514313631a9a42796bc0.png)