# 用Cursor两分钟搞定🛰️小程序，1059UV的实操复盘

北京那场AI编程线下聚会刚结束，我当场演示如何用Cursor制作🛰️小程序，两分钟内把一个图片压缩工具做出来。分享环节结束后，我熬夜处理备案等细节，凌晨三点提交上线。第二天一早朋友圈推了一下，访问量已经突破1059。下面分享近期关于AI编程的思考，以及这两天的实操经验。记得点个赞💕

---

## 一、AI编程还需要编程能力吗？

开发速度正在发生质变。春节假期我花三天才做出一个小程序；上上周只要一小时；现在只需几分钟就能完成。工具本身不是关键，真正的跃迁在于我写需求文档的能力——能更快地把想法转化成Cursor听得懂的指令。而这源于七年日更写作的积累，正是AI时代的核心竞争力。

如果要做比较复杂的项目，目前多少还是需要看懂一点代码。不过随着Manus这类工具的出现，我预估最多两年，纯编程能力就几乎可以忽略不计。

未来决定胜负的是下面两项能力：

### 1、需求挖掘能力
你要清楚要为哪些人群解决什么问题。引流的本质必须是解决用户真实需求，进而产生价值裂变，而不是依赖所谓的“黑科技”裂变。未来各平台对引流的管控会越来越严，因为流量越来越贵。

### 2、审美设计能力
UI没有灵魂，产品也就失去灵魂。就像小米SU7的“模仿+创新”，以及iPhone的划时代意义。审美能力不同的人，即使用同一个工具，产生的效果也天差地别。“腹有诗书气自华”这句诗在AI编程时代格外重要，你得拥有自己的产品灵魂。

### 1、AI编程到底是什么？

简单说，就是通过AI工具，不写代码或者只写很少代码，就把脑海里的想法实现出来。

最难的是把脑海里的抽象逻辑具象化成AI能理解的文字。我坚持写作日更7年，正好擅长这一点。可以发现，AI时代，元能力的积累一样重要。

### 2、推荐哪些AI编程工具？

优先推荐Cursor，目前体验最好的AI编程工具，就是需要付费。

如果你是零基础，除了Cursor，国产AI工具，字节旗下的Trae可以考虑。

### 3、零基础小白需要具备哪些能力才能抓住机遇？

不需要特别复杂的能力和技能，要求非常简单，但是很少有人能长期坚持。

这个要求是：拉满执行力。当你有个好idea的时候，要立刻马上去实现。就像今天这个图片压缩的小程序，做出来那一刻我很吃惊，当晚就折腾优化UI、备案，部署上线，从做出来到将近1000UV，加起来都不到24小时。

未来工具的同质化会越来越严重，但是如果你能在前期就抢占生态位，就深入人心，当同质化那天来临，你已经吃到很多红利了，届时发挥你的审美设计能力，聚焦精力在微创新即可。

---

## 二、Cursor开发图片压缩小程序详解

灵感来源于线下组局圈友提供的idea，我当场实现。

### 一、项目初始化明确自己的需求

#### 1、技术栈
前端：JavaScript+WXML+WXSS  
后端：为节省成本和快速部署上线，直接砍掉后端。

#### 2、核心功能
单独一个页面，页面要求有个上传图片的入口。  
点击上传即可从相册中选择图片。  
对于上传的图片要有个压缩图片的功能，压缩后的图片可以保存下载。

#### 3、前期准备
提前注册好一个干净的🛰️小程序，如果可以的话，优先申请备案，备案是免费的，但是审核时间很长。  
前期无需花30元申请认证，不认证的小程序也是可以部署上线的，但是无法搜索和转发，前期零成本试错先。

### 二、梳理Cursor能理解的需求文档

一个完整功能的🛰️小程序，要求使用JavaScript语言。

1、你是一名经验丰富的前端开发，且是设计科班出身，UI也能设计很好。  
2、我需要一个页面，页面有个上传图片的入口，点击上传即可从相册中选择图片，对于上传的图片要有个压缩图片的功能，压缩后的图片可以保存下载。  
3、🛰️小程序的appid是XXX

梳理好之后，我直接创建个干净的文件夹，用Cursor打开，创建个md文档，将文字描述复制进来。

### 三、开发实操

使用Cursor的引用文件功能，引用需求文档，告知请根据文档里面的要求编写代码。

Cursor会自动创建小程序所需要的文件。

用🛰️开发者工具打开根目录的文件夹：

点击编译看效果，结果出现了下述报错：

看报错是images文件夹下缺少logo.png图片。

回过头来看，发现Cursor给了说明：

原来是缺少两张图片，于是我用AI绘画工具画了两张图，放到指定位置，报错解决。

回到🛰️开发者工具，编译运行，又报错了，完全看不懂这个报错，遂截图提交给Cursor让它优化bug。

这个bug我看不懂，总之Cursor成功帮我解决了。

最终页面预览效果如下：

至此第一个版本的小程序已经能使用了，于是我第一时间申请了提交代码。

这个版本的图片压缩有点bug，如果压缩质量选择比较大，比如90%，图片会出现反向压缩。

遂第二个版本重点优化这个bug。

### 四、优化图片压缩bug

直接截图+自然语言告知Cursor：

出现这个bug的原因是：这些图片本身已经高度优化，或者格式本身就很高效。

可以理解成出现这个问题的用户不是真实用户，他们在随便测试玩，对于真实需求的用户几乎不可能出现这个问题。

所以Cursor给的解决方案是加个提醒：当用户尝试压缩已经很小的图片时，会收到适当的提示，避免不必要的操作和失望。

加上提醒功能，提交代码，等待审核通过。

### 五、Deepseek优化小程序UI

Cursor设计的UI我感觉一般，接下来我让Deepseek给我优化下。

准备好提示词：你是一名互联网高级UI设计师，我在做一款图片压缩的🛰️小程序，只有一个页面，请在不修改原意的情况下，请优化到炫酷一些，更加符合美学。

Cursor写的页面样式：

```css
page {
  background-color: #f8f9fa;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
}

.container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  padding: 30rpx;
  box-sizing: border-box;
}

/* 头部样式 */
.header {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 60rpx;
  padding-top: 40rpx;
}

.logo {
  width: 120rpx;
  height: 120rpx;
  margin-bottom: 20rpx;
}

.title {
  font-size: 40rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 10rpx;
}

.subtitle {
  font-size: 28rpx;
  color: #666;
}

/* 内容区域 */
.content {
  flex: 1;
  width: 100%;
}

/* 上传区域 */
.upload-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 400rpx;
  background-color: #fff;
  border-radius: 20rpx;
  box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.05);
  margin-bottom: 30rpx;
  padding: 40rpx;
  box-sizing: border-box;
  border: 2rpx dashed #ddd;
}

.upload-icon {
  width: 100rpx;
  height: 100rpx;
  margin-bottom: 30rpx;
}

.upload-text {
  font-size: 32rpx;
  font-weight: 500;
  color: #333;
  margin-bottom: 10rpx;
}

.upload-desc {
  font-size: 24rpx;
  color: #999;
}

/* 图片预览区域 */
.image-preview {
  background-color: #fff;
  border-radius: 20rpx;
  box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.05);
  padding: 30rpx;
  box-sizing: border-box;
}

.preview-img {
  width: 100%;
  height: 400rpx;
  border-radius: 10rpx;
  margin-bottom: 30rpx;
}

.image-info {
  margin-bottom: 30rpx;
  padding: 20rpx;
  background-color: #f8f9fa;
  border-radius: 10rpx;
}

.info-item {
  display: flex;
  align-items: center;
  margin-bottom: 10rpx;
}

.info-label {
  font-size: 28rpx;
  color: #666;
  width: 160rpx;
}

.info-value {
  font-size: 28rpx;
  color: #333;
  font-weight: 500;
}

.compression-rate {
  font-size: 24rpx;
  color: #3A7FED;
  margin-left: 20rpx;
}

/* 质量滑块 */
.quality-slider {
  margin-bottom: 30rpx;
  background-color: #f8f9fa;
  padding: 20rpx;
  border-radius: 10rpx;
}

.slider-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.slider-label {
  font-size: 28rpx;
  color: #666;
}

.slider-value {
  font-size: 28rpx;
  font-weight: 500;
  color: #3A7FED;
  background: rgba(58, 127, 237, 0.1);
  padding: 4rpx 16rpx;
  border-radius: 20rpx;
}

.quality-tips {
  display: flex;
  justify-content: space-between;
  margin-top: 10rpx;
}

.quality-tip-text {
  font-size: 24rpx;
  color: #999;
}

/* 按钮组 */
.btn-group {
  display: flex;
  justify-content: space-between;
}

.btn {
  flex: 1;
  height: 80rpx;
  border-radius: 40rpx;
  font-size: 28rpx;
  font-weight: 500;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 10rpx;
}

.btn:first-child {
  margin-left: 0;
}

.btn:last-child {
  margin-right: 0;
}

.reset-btn {
  background-color: #f0f0f0;
  color: #666;
}

.compress-btn {
  background-color: #3A7FED;
  color: #fff;
}

.save-btn {
  background-color: #3A7FED;
  color: #fff;
}

/* 底部 */
.footer {
  padding: 30rpx 0;
  text-align: center;
}

.footer-text {
  font-size: 24rpx;
  color: #999;
}

.logo-circle {
  width: 120rpx;
  height: 120rpx;
  border-radius: 60rpx;
  background-color: #3A7FED;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20rpx;
}

.logo-text {
  color: white;
  font-size: 40rpx;
  font-weight: bold;
}

.upload-icon-wrapper {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50rpx;
  background-color: #f0f0f0;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 30rpx;
}

.upload-icon-text {
  font-size: 60rpx;
  color: #999;
  line-height: 90rpx;
}

.small-image-tip {
  margin-top: 16rpx;
  padding: 10rpx;
  background-color: rgba(255, 193, 7, 0.1);
  border-radius: 8rpx;
}

.tip-text {
  font-size: 24rpx;
  color: #FF9800;
}
```

Deepseek优化后的wxss：

```css
/* 添加星空背景动画 */
@keyframes twinkle {
  0% { opacity: 0.2; }
  50% { opacity: 0.8; }
  100% { opacity: 0.2; }
}

@keyframes float {
  0% { transform: translateY(0); }
  50% { transform: translateY(-10rpx); }
  100% { transform: translateY(0); }
}

page {
  background: linear-gradient(135deg, #1a1b3b 0%, #202442 50%, #161832 100%);
  color: #FFFFFF;
  font-family: 'PingFang SC', 'Helvetica Neue', Helvetica, 'Hiragino Sans GB', 'Microsoft YaHei', Arial, sans-serif;
}

.container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  padding: 30rpx;
  box-sizing: border-box;
  position: relative;
  overflow: hidden;
}

/* 添加星星背景 */
.container::before {
  content: '';
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-image: 
    radial-gradient(2rpx 2rpx at 20% 30%, rgba(255, 255, 255, 0.8) 100%, transparent),
    radial-gradient(2rpx 2rpx at 40% 70%, rgba(255, 255, 255, 0.7) 100%, transparent);
}
```

优化后，页面多了星空背景动画和浮动效果，整体质感明显提升，更加炫酷、更符合美学。

---

AI编程把开发门槛降到极低。关键不在会多少代码，而在能多快识别需求、立即行动，以及对产品美学的追求。行动起来，下一个1000UV可能就是你。

# 未来感图片处理页面：前端样式代码拆解

想要打造一款兼具科技感与实用性的图片上传压缩界面？下面这段前端样式代码展示了一套完整的霓虹科技风设计方案，从动态背景到交互按钮，细节拉满。我把其中的关键设计思路整理如下，供你参考借鉴。

## 整体视觉基调

界面主打深色磨砂质感，辅以亮蓝与电光青的渐变光晕，营造出浓厚的赛博朋克氛围。大量运用了毛玻璃模糊效果，搭配内外阴影与边框高光，使各个模块呈现出若隐若现的立体层次感。最底层的背景元素设置了较低的交互优先级，确保不会干扰上层操作。

## 头部区域与 Logo

页面顶部采用垂直居中的弹性布局，底部留有足够间距，并设置了顶部内边距。头部背景是一块绝对定位的渐变色块，以 135 度角由青色过渡到深蓝，透明度较低，并外加模糊滤镜与底部霓虹边框，还带有缓慢流动的颜色渐变动画，位于内容层之下。

Logo 位于头部中央，外围是一个发光的圆形容器，带有圆角与柔和阴影，会以三秒为周期轻微上下漂浮。圆形边缘还绘制了一圈半透明边框，配合两秒一次的呼吸闪烁动画。内部是一个深色圆心区域，上面居中显示加粗的白色标识文字，并附有青色光晕投影，增强辨识度。标题与副标题分别采用白色加粗与半透明白色，字号适中，字母间距略微拉开，整体简洁利落。

## 上传区域

中间是一个垂直居中的上传容器，固定高度，背景为深色半透明并开启模糊效果，圆角边框与青色细边相搭配，外带投影。容器支持按下时轻微缩小的反馈，并附带过渡动画。边框区域绘制了虚线轮廓，提示用户可在此投放文件。

上传图标包裹在一个圆形渐变背景中，下方配有醒目的白色说明文字与较小的副说明，字体颜色逐渐变浅，引导用户完成上传操作。

## 图片预览与信息卡片

图片预览占据宽度，固定高度，四角微圆，边框与阴影均带有青色高光。信息展示区采用毛玻璃背景，左侧设置亮色竖条作为装饰，内部逐行显示图片相关数据。标签与数值分居左右，数值加粗白色显示。若存在压缩比例标识，则以渐变圆角胶囊形式附在数值旁边，突出处理结果。

## 质量调节滑块

滑块模块同样沿用深色毛玻璃风格，内边距与圆角边框保持统一。顶部采用两端对齐布局，左侧为说明文字，右侧显示当前质量数值，并包裹在渐变标签中。下方是提示行，文字颜色较浅；针对体积较小的图片，还专门设计了橙色警示框，左侧带有橙色竖边，提醒用户注意处理细节。

## 操作按钮组

底部按钮组横向铺开，按钮之间留有间距。每个按钮为圆胶囊形状，固定高度，字体加粗居中显示，边框为空，支持点击缩放反馈。重置按钮采用深色半透明底色与浅色边框，文字偏灰；压缩与保存按钮则使用亮蓝到深蓝的线性渐变填充，白色文字，并附有外发光与内高光阴影，视觉重心更强。

## 底部装饰

页面底部设置一条渐变分割线，两端透明、中间呈现青色光带。线下方居中放置署名文字，字号不大，颜色偏淡，同样采用渐变文字裁剪与青色文字阴影，与整体基调呼应。

## 动态效果

代码中内置了多个关键帧动画：背景星光以三秒周期交替闪烁，头部渐变色块在十秒内缓慢流动，Logo 圆圈三秒一次平滑漂浮，边缘光环则以两秒周期呼吸渐隐。这些动画细节让静态界面多了几分生动与未来感。

以上便是这套科技风图片处理页面的样式拆解，从布局结构到色彩细节，均可作为类似项目的参考模板。

# 零代码上线小程序，普通人如何实现变现？

页面里有个圆形的Logo区域，宽高都是120rpx，背景填充的是#3A7FED这种蓝色，文字居中且是白色粗体；下面跟着一个100rpx的上传图标包裹层，浅灰底色，圆角50rpx，里面放着灰色的图标字符；再下方是一个提示条，浅黄色半透明背景，圆角8rpx，字体是橙色的，用来提示图片尺寸问题。

预览效果如下：

image.png

说实话，最初做出来的界面还不太好看，这又绕回到了审美设计能力这个话题。小林现场演示了一遍，具体怎么调优，大家还是要自己动手实践。

看到这里，应该都能明白：这个小程序确实很简单，头到尾我都没有写过一行代码，却能快速运行起来。说自己的执行力还行，hh，就这一点，觉得值得去星球给帖子点个赞。（手动狗头）

三、小程序引流变现

引流和变现，终究是结果，是你帮别人解决问题后得到的回馈，是创造价值后自然产出的东西。

一）没有流量基础怎么做出有人使用的小程序？

周日线下聚会时，我跟圈里的朋友们聊过一个思路：如果你的小程序是面向某类人群解决实际痛点，不妨在自媒体账号上把制作过程的细节拆开来发，做成一个“养成”系列。

这样一来，反而解决了自媒体内容创作的难题。万一哪条笔记突然爆了，小程序就有了用户群体，个人IP也随之水涨船高。

就我所见，📕现在是个不错的选择，平台最近也在全力支持独立开发大赛，感兴趣的可以留意一下。

关于具体怎么引流，我在之前的文章里总结了四种方法论，想详细了解的可以去读读：《突破1.3万用户：Cursor 1小时极速开发小程序》

二）零基础的普通人如何利用AI编程来变现？

小程序变现最简单的路子，是赚平台的广告分成。只要积累到500个用户，就能申请开通流量主功能。

最近AI编程行动营刚开营，就有学员问：上线之后真的能赚钱吗？后续运营需要投入金钱和精力吗？

这些问题，行动营里都会讲清楚。教练可以保证内容交付足够认真，但能不能百分百落地执行，最终还是看个人。

不要指望啥都不做就能躺赚，没有付出就想赚钱。就拿这次做的小程序来说，我也是熬到凌晨三点才赶紧上线的。想成事，就得有付出，得先搞清楚自己手里的筹码是什么。

具体的两种常见变现方式，我写在更早的一篇文章里了，感兴趣可以去看：《4.12万UV，累计变现3000+：春节Cursor+Deepseek开发小程序全流程》

结尾：

凌晨三点提交代码的那一刻，窗外的北京只剩下零星灯火。

AI编程工具确实让技术门槛断崖式下降，但真正让一个产品活下来的，永远是那颗愿意为他人解决问题的心，还有超强的执行力。