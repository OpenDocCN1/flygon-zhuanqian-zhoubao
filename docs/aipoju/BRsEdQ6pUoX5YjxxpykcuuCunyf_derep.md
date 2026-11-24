# AI编程实战：图片压缩小程序，单日超千用户

各位好，我是林小。上周日，我在北京举办了一场关于AI编程的线下分享会，现场演示如何借助Cursor快速构建小程序，仅两分钟便完成了一个图片压缩工具的雏形。

功能验证可行后，我当晚加班赶工将其发布。次日清早，我利用账号权重推了一波，打开一看访问量已达1059。接下来，我想和大家聊聊我近期对AI编程的一些认知。

![](img/cb3a148b5ce9dd8102bf823bbdc2f3a9.png)

### 一、写代码的能力，在AI时代还重要吗？

若要打造规模较大的项目，暂时仍需具备阅读代码的能力。但随着Manus这类产品涌现，我认为最多两年，编写代码的硬技能就将变得不那么关键。

其中最关键的有两个方面：

首先是洞察需求的能力。你要清楚自己服务的人群是谁，解决什么问题，其中引流的核心必须基于真正解决用户痛点，进而实现价值传播，而非依赖所谓“黑科技”搞增长。未来各平台对引流的限制只会更严，因为流量成本居高不下。

其次是审美与设计能力。没有这一点，界面就会苍白无趣。小米SU7的“模仿加创新”，或iPhone的颠覆性意义，都说明设计的力量。同样的AI工具，审美水平不同的人，产出效果天差地别。

“腹有诗书气自华”在AI编程时代尤为重要——你的产品必须有自己的灵魂。

1、什么是AI编程？

所谓AI编程，就是依靠AI工具，少写代码甚至不写代码，把脑中的点子落地。

难点在于如何将抽象的逻辑，转化为AI能理解的文字描述。

我坚持写作日更七年，恰好擅长将想法说清楚，这也让我体会到：在AI时代，这种底层能力的积淀依然不可或缺。

2、哪些AI编程工具值得尝试？

推荐优先使用Cursor，目前体验最佳，但需要订阅。

如果你没有编程基础，除了Cursor，字节旗下的Trae也是不错的选择。

3、零基础新手该如何抓住这个机会？

对零基础者来说，不需要特别复杂的技能，门槛很低，但很少有人能长期坚持。

核心要求只有一个：执行力要拉满。一旦有好点子，立刻行动。就像这次图片压缩小程序，初版出来我就很震撼，当晚就着手优化界面、备案、上线，从完成到积累近千访问量，总共不足一天。

未来工具间的同质化会越来越严重，但如果你能在早期抢占生态位，让更多人记住你，等到同质化到来时，你已经获取了大部分红利。届时发挥审美设计能力，专注微创新即可。

### 二、Cursor开发图片压缩小程序，完整流程拆解

灵感来自线下分享会上一位读者的建议，我现场将其变为现实。

#### 一）项目启动：先厘清需求

1、选用什么技术栈？

前端：JavaScript+WXML+WXSS。

后端：为了节省成本、快速上线，直接不做后端。

2、小程序要实现哪些核心功能？

只设计一个页面，页面要有上传图片的入口。

点击上传后，从手机相册选图。

选中的图片要能压缩，压缩后可保存下载。

3、上线前需要准备什么？

先注册一个干净的微信小程序账号。条件允许的话，优先申请备案，备案免费但审核周期长。

前期不用花30元申请认证。未认证的小程序也能发布，只是无法被搜索和转发。初期主打零成本试错即可。

#### 二）把需求翻译成Cursor看得懂的文档

```
一个完整功能的微信小程序，要求使用 JavaScript 语言。

1、你是一名经验丰富的前端开发，且是设计科班出身，UI 也能设计很好。
2、我需要一个页面，页面有个上传图片的入口，点击上传即可从相册中选择图片，对于上传的图片要有个压缩图片的功能，压缩后的图片可以保存下载。        
3、微信小程序的 appid 是 XXX
```

理清思路后，我新建一个空白文件夹，用Cursor打开，在里面建一个md文档，把需求描述复制进去。

![](img/20e8feb75387599d314e8d58b948fcbf.png)

#### 三）正式开发：让Cursor写代码

我用Cursor的引用文件功能，把需求文档引用进去，告诉它按照文档要求写代码。

![](img/bceea816088fc46eddb6f4fa9d54bc4a.png)

Cursor会自动生成小程序所需的全部文件。

用微信开发者工具打开这个根目录文件夹：

![](img/33133b84c1f32aecce71704c723bf661.png)

点击编译预览，结果出现了如下报错：

![](img/1bc1d3d55d7d6f9e7d3e65d95dd2b649.png)

报错提示images目录下缺少logo.png图片。

我查看后发现，Cursor已经给出了提示：

![](img/4dbe140aa9896512d6a679ab466de038.png)

原来是缺两张图片，我就用AI绘画工具生成两张，放到指定位置，错误就解决了。

![](img/d4e15610b718548c035676e58feda2c8.png)

回到开发者工具重新编译，又报了一个错，完全看不懂，于是直接截图发给Cursor，让它帮忙修复bug。

![](img/48b9482bb3aaac32d1d6d2f888e88081.png)

这个问题我看不懂，总之Cursor成功帮我搞定了。

最终页面预览效果如下所示：

![](img/f3ed80c025e79e9a97fceb07d6bb1119.png)

至此，小程序第一个版本已经可用，我立刻提交了代码。

不过这个版本的图片压缩存在一个问题：若压缩质量设得较高，比如90%，图片反而会出现“反向压缩”的情况。

![](img/68e3bdbf69eb60d48d21ac90cadee8d3.png)

于是第二个版本重点修复了这个bug。

#### 四）专项修复：解决图片反向压缩问题

我直接截图，用自然语言告诉Cursor问题出在哪里：

![](img/ea8b34395431bbc3dd6e288565f2d581.png)

![](img/71d6d1a31a746e4c54601e9e0a6f731a.png)

出现这个问题的原因是：这些图片本身已经过高度优化，或者格式就很高效。

可以这么理解，遇到这个问题的用户并非真实用户，他们只是随便测试玩耍；对真正有需求的用户来说，几乎不会出现这种情况。

![](img/e4e7be5ec28465bb69c9a931ac24663f.png)

因此Cursor给出的解决方案是增加一个提示：当用户尝试压缩已经很小的图片时，会收到适当提醒，避免不必要的操作和失望感。

加上提醒功能后，我提交代码，等待审核通过。

![](img/b775ee79793c995a4a2a83298da94cae.png)

#### 五）用Deepseek优化界面设计

Cursor设计的界面我觉得一般，接下来我让Deepseek帮忙优化一下。

准备好的提示词是：你是一名互联网高级UI设计师，我正在做一款图片压缩的微信小程序，只有一个页面，请在不改动原意的前提下，把界面优化得更炫酷、更符合美学。

Cursor写出来的页面样式如下：

```
page {
  background-color: #f8f9fa;
  font-family: -apple-system, BlinkMacSystemFont, &#x27;Segoe UI&#x27;, Roboto, Oxygen, Ubuntu, Cantarell, &#x27;Open Sans&#x27;, &#x27;Helvetica Neue&#x27;, sans-serif;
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

```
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
  font-family: &#x27;PingFang SC&#x27;, &#x27;Helvetica Neue&#x27;, Helvetica, &#x27;Hiragino Sans GB&#x27;, &#x27;Microsoft YaHei&#x27;, Arial, sans-serif;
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
  content: &#x27;&#x27;;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-image: 
    radial-gradient(2rpx 2rpx at 20% 30%, rgba(255, 255, 255, 0.8) 100%, transparent),
    radial-gradient(2rpx 2rpx at 40% 70%, rgba(255, 255, 255, 0.7) 100%, transparent),
    radial-gradient(2rpx 2rpx at 60% 20%, rgba(255, 255, 255, 0.9) 100%, transparent),
    radial-gradient(2rpx 2rpx at 80% 50%, rgba(255, 255, 255, 0.6) 100%, transparent),
    radial-gradient(3rpx 3rpx at 50% 80%, rgba(255, 255, 255, 0.8) 100%, transparent);
  animation: twinkle 3s infinite alternate;
  z-index: 0;
  pointer-events: none;
}

/* 科技风格头部 */
.tech-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 60rpx;
  padding-top: 40rpx;
  position: relative;
}

.header-bg {
  position: absolute;
  top: 0;
  left: -30rpx;
  right: -30rpx;
  height: 300rpx;
  background: linear-gradient(135deg, rgba(0, 224, 255, 0.1), rgba(0, 71, 255, 0.1));
  backdrop-filter: blur(10px);
  border-bottom: 2rpx solid rgba(0, 224, 255, 0.3);
  animation: gradientAnimation 10s ease infinite;
  z-index: -1;
}

.logo-container {
  position: relative;
  margin-bottom: 20rpx;
}

.logo-circle {
  width: 120rpx;
  height: 120rpx;
  border-radius: 60rpx;
  background: linear-gradient(135deg, #00E0FF, #0047FF);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 30rpx rgba(0, 224, 255, 0.8);
  position: relative;
  animation: float 3s ease-in-out infinite;
}

.logo-circle::after {
  content: &#x27;&#x27;;
  position: absolute;
  top: -10rpx;
  left: -10rpx;
  right: -10rpx;
  bottom: -10rpx;
  border-radius: 70rpx;
  border: 2rpx solid rgba(0, 224, 255, 0.4);
  box-shadow: 0 0 20rpx rgba(0, 224, 255, 0.4);
  animation: pulse 2s infinite;
}

.logo-inner {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50rpx;
  background-color: rgba(30, 30, 46, 0.8);
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-text {
  color: white;
  font-size: 40rpx;
  font-weight: bold;
  text-shadow: 0 0 10rpx rgba(0, 224, 255, 0.8);
}

.title {
  font-size: 40rpx;
  font-weight: 600;
  color: #FFFFFF;
  margin-bottom: 10rpx;
  letter-spacing: 2rpx;
}

.subtitle {
  font-size: 28rpx;
  color: rgba(255, 255, 255, 0.7);
  letter-spacing: 4rpx;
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
  background: rgba(45, 45, 63, 0.3);
  backdrop-filter: blur(10px);
  border-radius: 20rpx;
  margin-bottom: 30rpx;
  padding: 40rpx;
  box-sizing: border-box;
  position: relative;
  overflow: hidden;
  border: 1rpx solid rgba(0, 224, 255, 0.2);
  box-shadow: 0 8rpx 30rpx rgba(0, 0, 0, 0.2);
  transition: all 0.3s ease;
}

.upload-area:active {
  transform: scale(0.98);
  box-shadow: 0 4rpx 15rpx rgba(0, 0, 0, 0.3);
}

.upload-border {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  border: 2rpx dashed rgba(0, 224, 255, 0.5);
  border-radius: 20rpx;
  pointer-events: none;
}

.upload-icon-wrapper {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50rpx;
  background: linear-gradient(135deg, #00E0FF, #0047FF);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 30rpx;
  box-shadow: 0 0 20rpx rgba(0, 224, 255, 0.4);
}

.upload-icon-text {
  font-size: 60rpx;
  color: #FFFFFF;
  line-height: 90rpx;
}

.upload-text {
  font-size: 32rpx;
  font-weight: 500;
  color: #FFFFFF;
  margin-bottom: 10rpx;
}

.upload-desc {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.6);
}

/* 科技风格卡片 */
.tech-card {
  background: rgba(45, 45, 63, 0.4);
  backdrop-filter: blur(10px);
  border: 1rpx solid rgba(0, 224, 255, 0.2);
  box-shadow: 0 8rpx 30rpx rgba(0, 0, 0, 0.3),
              inset 0 1rpx 1rpx rgba(255, 255, 255, 0.1);
  border-radius: 20rpx;
  padding: 30rpx;
  box-sizing: border-box;
  position: relative;
}

.card-corner {
  position: absolute;
  width: 20rpx;
  height: 20rpx;
  border-color: #00E0FF;
}

.top-left {
  top: 0;
  left: 0;
  border-top: 2rpx solid;
  border-left: 2rpx solid;
}

.top-right {
  top: 0;
  right: 0;
  border-top: 2rpx solid;
  border-right: 2rpx solid;
}

.bottom-left {
  bottom: 0;
  left: 0;
  border-bottom: 2rpx solid;
  border-left: 2rpx solid;
}

.bottom-right {
  bottom: 0;
  right: 0;
  border-bottom: 2rpx solid;
  border-right: 2rpx solid;
}

/* 图片预览区域 */
.preview-img {
  width: 100%;
  height: 400rpx;
  border-radius: 10rpx;
  margin-bottom: 30rpx;
  border: 1rpx solid rgba(0, 224, 255, 0.3);
  box-shadow: 0 0 20rpx rgba(0, 224, 255, 0.1);
}

.image-info {
  margin-bottom: 30rpx;
  padding: 20rpx;
  background: rgba(30, 30, 46, 0.3);
  backdrop-filter: blur(10px);
  border-radius: 10rpx;
  border-left: 4rpx solid #00E0FF;
  box-shadow: inset 0 1rpx 1rpx rgba(255, 255, 255, 0.1);
}

.info-item {
  display: flex;
  align-items: center;
  margin-bottom: 10rpx;
}

.info-label {
  font-size: 28rpx;
  color: rgba(255, 255, 255, 0.7);
  width: 160rpx;
}

.info-value {
  font-size: 28rpx;
  color: #FFFFFF;
  font-weight: 500;
}

.compression-badge {
  margin-left: 20rpx;
  background: linear-gradient(135deg, #00E0FF, #0047FF);
  border-radius: 20rpx;
  padding: 4rpx 16rpx;
}

.compression-rate {
  font-size: 24rpx;
  color: #FFFFFF;
}

/* 质量滑块 */
.quality-slider {
  margin-bottom: 30rpx;
  background: rgba(30, 30, 46, 0.3);
  backdrop-filter: blur(10px);
  padding: 20rpx;
  border-radius: 10rpx;
  border: 1rpx solid rgba(0, 224, 255, 0.2);
}

.slider-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.slider-label {
  font-size: 28rpx;
  color: rgba(255, 255, 255, 0.7);
}

.quality-badge {
  background: linear-gradient(135deg, #00E0FF, #0047FF);
  border-radius: 20rpx;
  padding: 4rpx 16rpx;
}

.slider-value {
  font-size: 28rpx;
  font-weight: 500;
  color: #FFFFFF;
}

.quality-tips {
  display: flex;
  justify-content: space-between;
  margin-top: 10rpx;
}

.quality-tip-text {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.5);
}

.small-image-tip {
  margin-top: 16rpx;
  padding: 10rpx;
  background-color: rgba(255, 152, 0, 0.1);
  border-radius: 8rpx;
  border-left: 4rpx solid #FF9800;
}

.tip-text {
  font-size: 24rpx;
  color: #FF9800;
}

/* 按钮组 */
.btn-group {
  display: flex;
  justify-content: space-between;
}

.tech-btn {
  flex: 1;
  height: 80rpx;
  border-radius: 40rpx;
  font-size: 28rpx;
  font-weight: 500;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 10rpx;
  position: relative;
  overflow: hidden;
  border: none;
  transition: all 0.3s ease;
}

.tech-btn::after {
  border: none;
}

.btn-text {
  position: relative;
  z-index: 2;
}

.tech-btn:first-child {
  margin-left: 0;
}

.tech-btn:last-child {
  margin-right: 0;
}

.tech-btn:active {
  transform: scale(0.95);
}

.reset-btn {
  background-color: rgba(45, 45, 63, 0.8);
  color: rgba(255, 255, 255, 0.8);
  border: 1rpx solid rgba(255, 255, 255, 0.2);
}

.compress-btn, .save-btn {
  background: linear-gradient(135deg, #00E0FF, #0047FF);
  color: #FFFFFF;
  box-shadow: 0 4rpx 15rpx rgba(0, 224, 255, 0.4),
              inset 0 1rpx 1rpx rgba(255, 255, 255, 0.2);
}

/* 科技风格底部 */
.tech-footer {
  padding: 30rpx 0;
  text-align: center;
  position: relative;
  z-index: 1;
}

.footer-line {
  height: 2rpx;
  background: linear-gradient(to right, 
    transparent, 
    rgba(0, 224, 255, 0.2), 
    rgba(0, 224, 255, 0.8),
    rgba(0, 224, 255, 0.2), 
    transparent
  );
}

.footer-text {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.4);
  letter-spacing: 2rpx;
  background: linear-gradient(to right, #00E0FF, #0047FF);
  -webkit-background-clip: text;
  color: transparent;
  text-shadow: 0 0 10rpx rgba(0, 224, 255, 0.3);
}

/* 动画效果 */
@keyframes pulse {
  0% {
    opacity: 1;
    transform: scale(1);
  }
  50% {
    opacity: 0.5;
    transform: scale(1.05);
  }
  100% {
    opacity: 1;
    transform: scale(1);
  }
}

.logo {
  width: 120rpx;
  height: 120rpx;
  margin-bottom: 20rpx;
}

.upload-icon {
  width: 100rpx;
  height: 100rpx;
  margin-bottom: 30rpx;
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

预览效果如下：

![](img/2a2aa210e94fb18cb37c83be6e6d36a1.png)

界面现在看起来还不算精致，这也再次印证了开头提到的审美设计能力的重要性。下面由小林现场演示一遍，具体操作建议大家亲自动手试一试。

读到这里的朋友应该已经发现，这个小程序非常简单，全程我一行代码都没有亲手写，就能快速跑通。个人觉得自己的执行力还行，就这一点，觉得值的话可以给帖子点个赞。（手动狗头）

### 三、小程序引流变现

变现本质上是结果，是满足他人需求后的回报，也是创造价值所产生的产出。

#### 一）没有流量基础，如何做出有人使用的小程序？

上周日的线下聚会上，我向圈友们分享了一个思路：如果你的小程序是为了解决某类人群的痛点，完全可以在自媒体平台上记录开发过程的细节，把它当成一种“养成类”内容来做。

这样一来，反而解决了自媒体创作的难题——万一哪篇笔记爆火，小程序就有了用户，你的个人IP也随之水涨船高。

我观察发现，小红书目前是个不错的选择，而且平台近期正大力扶持独立开发者大赛，有兴趣的可以重点关注。

#### 二）零基础的普通人，如何利用 AI 编程实现变现？

小程序变现最直接的路径，是赚取平台广告分成。只要累计500名用户，就能申请开通流量主功能。

今天AI编程行动营刚开营，就有人问：上线之后就能赚钱吗？后期运营需要投入资金和精力吗？

变现的具体方法，行动营会教，教练也能保证百分之百的交付诚意，但能否百分之百执行，最终还是看各位自己。

不要指望不劳而获、躺平就能赚钱，没有付出就不会有回报。这个小程序我也是熬夜到凌晨三点才紧急上线。想要成事，就必须付出，要想清楚自己的筹码是什么。

### 结尾：

AI编程工具确实让技术门槛断崖式下降，但真正让产品活起来的，依然是解决他人问题的初心，以及超强的执行力。