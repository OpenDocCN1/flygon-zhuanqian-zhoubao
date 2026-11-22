# 2分钟做出小程序？Cursor实战全复盘

最近在北京组织了一场AI编程线下聚会，我当场演示如何用Cursor开发微信小程序。只花了2分钟，一个图片压缩小程序就做出来了。分享结束后，我又熬夜处理备案等细节，凌晨3点提交上线，次日一早发朋友圈，访问量已突破1059人次。

下面把近期的AI编程思考，以及这两天的实操步骤，完整分享给大家。记得点个赞哦💕

---

## 一、AI编程进化太快：3天变1小时，再变几分钟

春节时我花了3天才做出一个小程序；上上周只用了1小时；到现在，几分钟就能搞定。

这个速度提升的背后，核心不是工具本身，而是我的需求文档写作能力实现了跃迁——能更快地把脑子里的想法，翻译成Cursor听得懂的语言。而这，是多年日积月累的结果。我写作日更已经7年，这恰恰是我在AI时代的“元能力”。

---

## 二、会写代码，未来还重要吗？

针对复杂项目，目前多多少少还是得看懂点代码。但随着Manus这类工具的出现，我预估最多两年，纯编程能力就几乎可以忽略不计。

未来真正决定成败的，是下面两项能力：

### 1. 挖掘需求的能力
你要清楚：要为哪些人解决什么问题。引流的核心也一定是基于解决用户真实需求，进而产生价值裂变，而不是靠所谓的“黑科技”裂变。未来各平台对引流的管控会越来越严，因为流量成本只会越来越高。

### 2. 审美设计能力
UI没有灵魂，产品就没有灵魂。就像小米SU7的“模仿+创新”，以及iPhone的划时代设计，美学能力决定了产品的上限。同样一个AI工具，不同审美的人做出来，效果天差地别。“腹有诗书气自华”这句诗，在AI编程时代格外重要——你得拥有自己的产品灵魂。

---

## 三、什么是AI编程？

简单来说，就是通过AI工具，不写代码或者只写很少代码，就把脑海里的想法变成现实。

这里面最难的一点，是如何把抽象逻辑具象化成AI能理解的文字。我写作日更7年，正好擅长这一块。发现没有？AI时代，这种元能力的积累依然一样关键。

---

## 四、AI编程工具选哪个？

优先推荐Cursor，目前体验最好的AI编程工具，就是需要付费。

如果你是零基础，除了Cursor，也可以考虑字节旗下的Trae。

---

## 五、零基础小白如何抓住这个机遇？

不需要特别复杂的能力和技能，门槛很简单，但很少有人能长期坚持。

这个要求就是：拉满执行力。当你有个好idea时，要立刻马上去实现。

就像这次图片压缩小程序，做出来那一刻我就很吃惊，当晚就开始优化UI、备案、部署上线；从做出来到获得近1000 UV，加起来不到24小时。

未来工具同质化会越来越严重，但如果你能在前期就抢占生态位，让产品深入人心，等同质化那天来临，你已经吃到很多红利了。届时再发挥审美设计能力，聚焦精力做微创新即可。

---

## 六、Cursor开发图片压缩小程序，详细步骤拆解

### 1. 项目初始化，先明确需求

**（1）技术栈**
前端：JavaScript + WXML + WXSS  
后端：为了节省成本、快速部署，直接砍掉。

**（2）核心功能**
只做一个页面。页面要有上传图片的入口，点击后从相册选择图片；上传的图片要能压缩，压缩后的图片可以保存、下载。

**（3）前期准备**
提前注册一个干净的微信小程序。如果条件允许，优先申请备案（免费，但审核时间很长）。前期不需要花30元申请认证，未认证的小程序也能部署上线，只是无法搜索和转发。前期主打零成本试错。

### 2. 梳理Cursor能看懂的需求文档

一个完整的微信小程序，使用JavaScript开发：

- 你是一名经验丰富的前端开发，且是设计科班出身，UI也能设计得很好。
- 我需要一个页面，页面有个上传图片的入口，点击上传即可从相册中选择图片；对于上传的图片要有个压缩图片的功能，压缩后的图片可以保存下载。
- 微信小程序的AppID是：XXX

把上面文字整理好，新建一个干净文件夹，用Cursor打开，创建一个Markdown文档，把文字复制进去。

### 3. 开发实操：边报错边修复

用Cursor的“引用文件”功能，引入需求文档，告诉它根据文档要求编写代码。

Cursor会自动创建小程序所需的所有文件。然后用微信开发者工具打开根目录，点击编译看效果。

第一次编译就报错了：images文件夹下缺少logo.png。查看Cursor给的提示，原来是缺少两张图片。于是我用AI绘画工具画了两张图，放到指定位置，报错解决。

回到微信开发者工具再次编译，又冒出一个完全看不懂的报错。直接截图发给Cursor，让它帮忙优化Bug。这个Bug我也看不懂，但Cursor成功帮我解决了。

最终页面预览效果出来了，第一个版本的小程序已经可用。于是我第一时间申请了提交代码。

不过这个版本有个Bug：如果压缩质量选得比较大，比如90%，图片会出现“反向压缩”。

于是第二个版本重点优化这个问题。

### 4. 优化图片压缩Bug

直接截图，用自然语言告诉Cursor出了什么问题。

出现这个Bug的原因是：这些图片本身已经高度优化，或者格式本身就很高效。可以理解成，出现这个问题的用户不是真实用户，他们只是随便测试玩一下；对于真实有需求的用户，几乎不可能出现这种情况。

所以Cursor给出的解决方案是：加个提醒。当用户尝试压缩已经很小的图片时，会收到适当的提示，避免不必要的操作和失望。

加上提醒功能后，提交代码，等待审核通过。

### 5. 用Deepseek优化小程序UI

Cursor设计的UI我觉得一般，接下来我让Deepseek来优化一下。

准备好的提示词是：你是一名互联网高级UI设计师，我在做一款图片压缩的微信小程序，只有一个页面，请在不修改原意的情况下，请优化到炫酷一些，更加符合美学。

以下是Cursor原本写的页面样式（部分）：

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
```

Deepseek优化后的WXSS（部分）：

```css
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

优化后，页面多了星空背景动画和浮动效果，整体质感明显提升，变得更炫酷、更符合美学。

---

## 结语

AI编程已经把开发门槛降到了前所未有的低度。关键不在于你会多少代码，而在于你能多快识别需求、马上行动，以及对产品美学的追求。行动起来，下一个1000 UV，可能就是你的。