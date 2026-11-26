# AI寿命小程序：6版迭代，用户突破1.3万

我是小林，初版仅用1小时完成。内测后根据群友反馈，30分钟推出第二版，周末密集迭代，目前已更新至第6个版本，用户数已突破1.3万，还在持续增长。

![](img/09b81e904c3666737039761e47628d39.png)

此次特别注重用户体验，变现方式仅保留小程序开屏广告，累计收益几百元，大约够每天一份饭钱。

特别提醒：千万不要完全依赖Cursor。小程序内置“保存图片”功能，真机调试、体验版、开发版都能正常保存，但正式版每次都保存失败。用Cursor调试了很久也没解决。

最终通过搜索引擎找到答案——只需更新用户协议，不到1分钟就修复好了。这说明搜索引擎仍不可替代，面对这类极细碎的问题，大模型往往束手无策。

接下来把做法复盘一遍，分为灵感来源、流量获取、开发流程三个部分。

### 一、灵感来源
灵感来自国外的一款“死亡时钟”工具，能以倒计时方式展示剩余寿命。

### 二、流量获取与裂变
很多人都在问流量从何而来。获得流量的本质，在于你做出的工具是否真正能为他人创造价值。

#### 1）种子用户
种子用户来自分别由我运营的两个微信群，群里活跃度不错，不少朋友提出了很实用的建议。对普通人来说，朋友圈和家庭群都是很好的冷启动渠道，尤其可以当面观察他们的使用体验，看出哪些习惯会导致小程序使用不顺畅。

![](img/571f269de01cdf2fc756cce6e49445e7.png)

以我的死亡钟为例：点击选项会自动进入下一题，但底部又多了一个“下一题”按钮，很容易被重复点击。当面观察到的每一个不顺畅之处，都值得优化。

#### 2）如何裂变
裂变的核心，就是让用户主动帮你拉人，而且是心甘情愿的。

核心只有两点：一是用户自己用起来很爽；二是分享之后能占到便宜。

比如分享解锁隐藏福利。你在小程序里看小说，突然弹窗提示：分享到3个群，免费解锁VIP章节。

需要注意，微信禁止强制分享，比如不分享就不能用，很容易被封号。

我的具体做法是：做了一个生成图片的功能。用户输入昵称，就能生成自己的寿命预测图，图片右下角带有小程序码。如果用户把这张图发到朋友圈，就实现了自然裂变。

![](img/9262cfd1e9412cb8df9d2ad555f6c898.png)

这个页面还有优化空间，目前由Deepseek编写，后续会持续打磨。

#### 3）基于私域宣传
这部分很大程度上取决于个人积累。如果你本身有一定影响力，工具做得足够到位，一波文案就能让数据起飞。

我这个小程序能快速达到1.3万用户，至少有一半功劳来自平时的积累。

公众号也是不错的推广渠道，后台关联小程序后，就能在公众号菜单栏里加入小程序入口。

![](img/fcc1a088383c72e21558e4fb9e275e89.png)

日常推文中也可以嵌入小程序卡片，例如“点击测试你的预估寿命”，引导用户跳转。

![](img/ae5933d298cc4d1fe4ba14efa853972b.png)

如果你的视频号是企业类型，也可以在视频号主页上添加小程序，引导用户点击，具体位置在服务菜单模块。

#### 4）小程序SEO
什么是小程序SEO？简单来说，就是让你的小程序更容易被微信搜索功能找到。比如用户在微信里搜索“AI”，你的小程序能排在前面，这就是SEO的作用。

![](img/1dd2dd6f69e663c65bc0aadffece0416.png)

排名靠前的小程序能获得大量免费流量，无需天天投放广告。我估算，在“AI”这个关键词下排第一的小程序，每天自然增长1000用户完全没问题。

怎么做小程序SEO？首先是名称：小程序名字里带关键词，比如“北京火锅外卖”，不要用太文艺的名字。

其次是简介：描述里多次出现关键词，比如“提供北京本地最便宜的鲜花配送服务”。

再次是内容优化：小程序里多放文字内容，不要只放图片，因为搜索引擎看不懂图片。

页面标题也要用关键词，比如“北京旅游攻略_天安门景点推荐”。

小程序SEO = 取个好名字 + 多写关键词 + 提升用户体验 + 多渠道留入口。本质是让平台觉得你的小程序可靠，用户有需求时优先推荐你。

裂变的路径基本就这些，最容易躺赚的还是SEO搜索流量，建议大家钻研。

### 三、Cursor开发详解
分为四个环节，同样使用Deepseek辅助优化页面UI。

#### 一、项目初始化，明确需求

##### 1、技术栈
前端：JavaScript+WXML+WXSS；后端：为简化开发，数据缓存在用户手机本地。

##### 2、核心功能
核心功能包括：收集用户多维度的健康相关数据；分析数据，生成健康评估报告；根据报告，给出合理的健康计划；数据保留在本地缓存。

#### 二、梳理Cursor能看懂的业务逻辑
根据需求组织项目框架描述，确保Cursor能听懂。

##### 1、核心功能总结
总体需要两个页面（首页和我的）。首页是小程序简介和开始评估按钮。“我的”页面包含两部分：健康评估、健康计划，点击后进入不同页面。

##### 2、构建大致UI
如果没有设计思路，建议在微信里看看同类型的小程序是怎么做的。给大家一个建议：搜索“MBTI测试”，会出现一大批小程序，找一个顺眼的，直接模仿。

![](img/1426f7d2078a8e16ba7f28b092a4064e.png)

![](img/8d74d84842e320776c7ed8d2bc4c2eed.png)

注意：长寿指南页面后面会提到。

##### 3、组织Cursor语句
示例：```
我要做一个微信小程序，小程序是一个健康评估小程序，可以通过 30 道题判断一个人的健康状况，并且预测寿命且给出合理的健康建议。

要求：

1）拥有两个导航页面；
2）第一个导航页面为首页，包含小程序简介和开始按钮；
3）第二个导航页面为我的页面，包含健康评估、健康计划；
4）通过 30 个选择题评估用户的健康习惯并预测其寿命”；
5）提供个性化的健康建议和长寿计划。
```

注意：样式无需重点描述，让Cursor自由发挥即可。Cursor拿不准小程序的边界，要么太宽，要么太窄，最后免不了要用Deepseek优化样式，干脆不描述，反而更高效。

#### 三、基于业务逻辑逐个页面开发

##### 1、做题页面
做题页面是小程序最核心的功能，需要在这一步完善页面跳转逻辑和UI设计。跳转逻辑是：点击首页“开始评估”跳转到做题页面。UI设计可以参考同类型小程序。

需要注意的是，Cursor通常会在第一步就生成做题页面，但会出现各种毛病，比如题目不足30题、题型重复，这时候需要重新对话，让Cursor重新生成。

![](img/0dc93a1f679d09a845196ed44de3b2d5.png)

组织Cursor语句，示例：```
帮我完善该小程序的刷题页面。

要求：

1）点击开始评估按钮，跳转到刷题页面；
2）刷题页面最上方为进度条，中间为题目，页面下方固定两个按钮，分别是“上一题”“下一题”；
3）第一题没有上一题按钮，最后一题将下一题按钮替换为提交评估；
4）30 道题不能有重复的。
```

##### 2、完善健康评估页面
健康评估页面的UI设计很简单，难点在于“将上述结果保存图片到相册”的功能。我们分两步进行：先完善健康评估页面，再专门描述“保存图片到相册”的功能。

![](img/7945892a1e9c6538ff11275d4d29b4d0.png)

组织Cursor语句，示例：```
帮我完善该小程序的健康评估页面的。

要求：

1）点击提交评估后，跳转到健康评估页面；
2）健康评估页最上方为寿命和分数，中间为健康维度分析和两个按钮，分别为“查看健康计划”“保存结果”，页面下方为健康建议；
3）请设置合理的算法分析这 30 条数据；
4）根据报告给出相应的建议。
```

##### 3、完善保存图片到相册的功能
这个功能看似简单，实际上比健康评估页面更复杂，因此需要单独拿出来描述。组织Cursor语句，示例：```
完善上述结果保存图片到相册的功能

要求：

1）点击保存结果，弹出“是否在图片上加上你的昵称？”，用户点击确定后，弹出文本框，用户可以填入昵称，填写完昵称后，弹出提示框，提示“是否以 XXX（用户输入的昵称）显示”；当用户点击取消，弹出提示框，提示“是否以默认的昵称显示”；

2）在第一步操作完后，会再次弹出选择框“是否生成图片？”，选择确认生成后，跳到预览页面，预览界面有“取消”和“确认”两个按钮，点击取消后，取消生成图片，点击确认后，小程序会检测是否有获取相册的权限，如果有，可以立即生成，如果没有，会先弹出“是否允许保存在相册”，只有用户同意授予权限，才能生成图片；

3）预览界面的样式：上方为生成的图片，下方为“取消”和“确认”按钮。

4）不要修改其他功能和样式，只针对保存结果功能添加修改；
```。

注意：一定要描述清楚，否则Cursor会按自己的想法来做。

##### 4、完善健康计划页面
健康计划页面的功能只有一个：根据用户的健康报告生成个性化健康计划，而且这个功能逻辑也很简单。

![](img/e765fc7fee9718ab1e69be10aa1d5bdc.png)

组织Cursor语句，示例：```
帮我完善该小程序的健康计划页面。

1）健康计划应该根据每个维度的分数和总分生成；
2）健康计划页由两部分组成，上面为计划，下面为进度条；
3）健康计划一定是灵活多变的，而不是固定式的；
```

##### 5、完善“我的”页面
到此，小程序的核心功能就完成了，但还有一些细节需要改进。因为“我的”页面有些空旷，优化时让Cursor多生成一个长寿指南页面。组织Cursor语句，示例：```
完善小程序的我的页面，在原有基础上增加长寿指南页面。

要求：

1）由三部分组成，上面为健康评估，健康计划，长寿指南，下方为重新预测按钮；
2）将健康评估的寿命和分数体现出来；
3）将健康计划的进度体现出来；
4）自行设置长寿指南页面，符合逻辑即可；
5）点击重新预测按钮会跳转到做题页面，并清除之前的数据。
```

#### 四、优化UI与调试bug
到此，小程序功能全部完成，只差页面样式优化。前面也提到过，Cursor不太擅长设计小程序UI。所以建议使用Deepseek，虽然Deepseek不是专业UI工具，但对于这种小程序来说已经足够了。

##### 1、使用Deepseek优化UI
操作非常简单，只需要复制粘贴。示例：直接把WXML和WXSS代码发给Deepseek，要求：

1）颜色不变，只修改样式，要符合正常页面的布局和大小；
2）WXML不做改动，只修改WXSS。

注意：需要发送完整的WXML和WXSS代码。

我的输入：

```
这是我的WXML代码：

&lt;!--index.wxml--&gt;
&lt;scroll-view class=&quot;scrollarea&quot; scroll-y type=&quot;list&quot;&gt;
  &lt;view class=&quot;container&quot;&gt;
    &lt;view class=&quot;header&quot;&gt;
      &lt;text class=&quot;title&quot;&gt;健康寿命评估&lt;/text&gt;
      &lt;text class=&quot;subtitle&quot;&gt;了解您的健康状况，预测潜在寿命&lt;/text&gt;
    &lt;/view&gt;

    &lt;view class=&quot;content&quot;&gt;
      &lt;view class=&quot;feature-card&quot;&gt;
        &lt;view class=&quot;feature-item&quot;&gt;
          &lt;text class=&quot;feature-title&quot;&gt;科学评估&lt;/text&gt;
          &lt;text class=&quot;feature-desc&quot;&gt;基于30个专业问题进行全面分析&lt;/text&gt;
        &lt;/view&gt;
        &lt;view class=&quot;feature-item&quot;&gt;
          &lt;text class=&quot;feature-title&quot;&gt;个性化建议&lt;/text&gt;
          &lt;text class=&quot;feature-desc&quot;&gt;获取定制的健康改善方案&lt;/text&gt;
        &lt;/view&gt;
        &lt;view class=&quot;feature-item&quot;&gt;
          &lt;text class=&quot;feature-title&quot;&gt;长寿指南&lt;/text&gt;
          &lt;text class=&quot;feature-desc&quot;&gt;掌握科学的健康生活方式&lt;/text&gt;
        &lt;/view&gt;
      &lt;/view&gt;

      &lt;button class=&quot;start-btn&quot; bindtap=&quot;startAssessment&quot;&gt;开始评估&lt;/button&gt;
      
      &lt;view class=&quot;tips&quot;&gt;
        &lt;text class=&quot;tips-text&quot;&gt;评估时间约5分钟&lt;/text&gt;
        &lt;text class=&quot;tips-text&quot;&gt;请如实回答以获得准确结果&lt;/text&gt;
      &lt;/view&gt;
    &lt;/view&gt;
  &lt;/view&gt;
&lt;/scroll-view&gt;

这是我的WXSS代码：
/**index.wxss**/
page {
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.scrollarea {
  flex: 1;
  overflow-y: hidden;
}

.userinfo {
  display: flex;
  flex-direction: column;
  align-items: center;
  color: #aaa;
  width: 80%;
}

.userinfo-avatar {
  overflow: hidden;
  width: 128rpx;
  height: 128rpx;
  margin: 20rpx;
  border-radius: 50%;
}

.usermotto {
  margin-top: 200px;
}

.avatar-wrapper {
  padding: 0;
  width: 56px !important;
  border-radius: 8px;
  margin-top: 40px;
  margin-bottom: 40px;
}

.avatar {
  display: block;
  width: 56px;
  height: 56px;
}

.nickname-wrapper {
  display: flex;
  width: 100%;
  padding: 16px;
  box-sizing: border-box;
  border-top: .5px solid rgba(0, 0, 0, 0.1);
  border-bottom: .5px solid rgba(0, 0, 0, 0.1);
  color: black;
}

.nickname-label {
  width: 105px;
}

.nickname-input {
  flex: 1;
}

.container {
  padding: 40rpx;
  min-height: 100vh;
  background-color: #f8f8f8;
}

.header {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 60rpx;
}

.logo {
  width: 200rpx;
  height: 200rpx;
  margin-bottom: 30rpx;
}

.title {
  font-size: 48rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.subtitle {
  font-size: 28rpx;
  color: #666;
  text-align: center;
}

.feature-card {
  background: #fff;
  border-radius: 20rpx;
  padding: 40rpx;
  margin-bottom: 40rpx;
  box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.1);
}

.feature-item {
  margin-bottom: 30rpx;
}

.feature-title {
  font-size: 32rpx;
  font-weight: 500;
  color: #333;
  margin-bottom: 10rpx;
  display: block;
}

.feature-desc {
  font-size: 28rpx;
  color: #666;
  display: block;
}

.start-btn {
  background: #4CAF50;
  color: #fff;
  font-size: 32rpx;
  padding: 20rpx 0;
  border-radius: 40rpx;
  width: 80%;
  margin: 40rpx auto;
}

.tips {
  text-align: center;
  margin-top: 30rpx;
}

.tips-text {
  font-size: 24rpx;
  color: #999;
  display: block;
  line-height: 1.8;
}
要求：
1、颜色不变，只修改样式，要符合一个正常页面的布局和大小
2、WXML不要改变，只对WXSS进行修改
```

Deepseek 生成结果：

```
/**index.wxss**/
page {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8f8f8; /* 将背景色移到 page，避免重复 */
}

.scrollarea {
  flex: 1;
  overflow-y: auto; /* 改为 auto，确保内容超出时可以滚动 */
}

.container {
  padding: 40rpx;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center; /* 内容居中 */
}

.header {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 60rpx;
  text-align: center; /* 标题和副标题居中 */
}

.title {
  font-size: 48rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.subtitle {
  font-size: 28rpx;
  color: #666;
  line-height: 1.5; /* 增加行高，提升可读性 */
}

.content {
  width: 100%; /* 内容区域宽度占满 */
  max-width: 600rpx; /* 限制最大宽度，避免在大屏幕上过宽 */
}

.feature-card {
  background: #fff;
  border-radius: 20rpx;
  padding: 40rpx;
  margin-bottom: 40rpx;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.1); /* 调整阴影，更柔和 */
}

.feature-item {
  margin-bottom: 30rpx;
}

.feature-item:last-child {
  margin-bottom: 0; /* 最后一个 item 去掉 margin-bottom */
}

.feature-title {
  font-size: 32rpx;
  font-weight: 500;
  color: #333;
  margin-bottom: 10rpx;
  display: block;
}

.feature-desc {
  font-size: 28rpx;
  color: #666;
  display: block;
  line-height: 1.6; /* 增加行高，提升可读性 */
}

.start-btn {
  background: #4CAF50;
  color: #fff;
  font-size: 32rpx;
  padding: 20rpx 0;
  border-radius: 40rpx;
  width: 100%; /* 按钮宽度占满 */
  max-width: 400rpx; /* 限制最大宽度 */
  margin: 40rpx auto; /* 居中 */
  display: block; /* 确保按钮居中 */
  border: none; /* 去掉默认边框 */
}

.tips {
  text-align: center;
  margin-top: 30rpx;
}

.tips-text {
  font-size: 24rpx;
  color: #999;
  display: block;
  line-height: 1.8;
}
```

生成完成后，直接复制粘贴就能用。

小贴士：每个页面都适用，结果出来直接复制即可。

##### 2、Cursor 报错解决办法

用 Cursor 写代码，报错基本上是躲不过的。比较稳妥的做法是：先把报错信息和相关代码发给 Deepseek，请它分析错误原因；拿到 Deepseek 给出的原因后，再发给 Cursor 让它去修复。按照这个方法，大约 90% 的报错都能通过 Deepseek + Cursor 的组合拳解决。

这里需要特别提醒，这其实分成了两步：第一步，让 Deepseek 先生成错误原因；第二步，再把原因交给 Cursor 分析。

为什么不直接让 Cursor 自己解决报错呢？很简单：如果 Cursor 一次就能修好，那当然最好；但如果它搞不定，盲目反复尝试很容易让代码越改越乱，甚至可能擅自修改你原本正常的其他代码部分。

举个例子，你可以这样提问：“为什么‘获取昵称’弹窗显示不出来，但图片能正常保存？而且保存后的昵称全是默认值？”

我的输入：

Deepseek + Cursor：微信小程序调试实用指南

```
请分析为什么获取昵称的对话框不能正常显示，但是可以保存图片，保存的是默认昵称
async shareResult() {
    try {
        // 1. 先显示确认对话框
        const { confirm } = await new Promise((resolve) =&gt; {
            wx.showModal({
                title: &#x27;保存结果&#x27;,
                content: &#x27;是否将评估结果保存到手机相册？&#x27;,
                success: (res) =&gt; resolve(res)
            });
        });

        // 如果用户点击取消，则直接返回
        if (!confirm) {
            return;
        }
        // 2. 获取用户权限（昵称）
        const userInfo = await new Promise((resolve, reject) =&gt; {
          wx.getUserProfile({
            desc: &#x27;用于展示用户昵称&#x27;, // 声明用途
            success: (res) =&gt; resolve(res.userInfo),
            fail: (err) =&gt; reject(err),
          });
        });
        const nickname = userInfo.nickName; // 获取昵称
        this.setData({ nickname }); // 将昵称存储到 data 中
        // 3. 获取相册权限
        const { authSetting } = await wx.getSetting();
        if (!authSetting[&#x27;scope.writePhotosAlbum&#x27;]) {
            const { confirm: authConfirm } = await new Promise((resolve) =&gt; {
                wx.authorize({
                    scope: &#x27;scope.writePhotosAlbum&#x27;,
                    success: () =&gt; resolve({ confirm: true }),
                    fail: () =&gt; {
                        wx.showModal({
                            title: &#x27;提示&#x27;,
                            content: &#x27;需要您授权保存图片到相册&#x27;,
                            success: (res) =&gt; resolve(res)
                        });
                    }
                });
            });

            if (authConfirm) {
                await wx.openSetting();
                return;
            }
            return;
        }

        // 4. 以下是原有的保存逻辑
        const systemInfo = wx.getSystemInfoSync();
        const screenWidth = systemInfo.screenWidth;
        const scale = 750 / screenWidth;
        
        // 获取结果头部和分析部分的高度
        const query = wx.createSelectorQuery();
        const rects = await new Promise(resolve =&gt; {
          query.select(&#x27;.result-header&#x27;).boundingClientRect()
               .select(&#x27;.category-analysis&#x27;).boundingClientRect()
               .exec(res =&gt; resolve(res));
        });
    
        const headerHeight = rects[0].height * scale;
        const analysisHeight = rects[1].height * scale;
        const totalHeight = headerHeight + analysisHeight + 200; // 增加高度以容纳图片和文字
    
        // 创建画布
        const canvasId = &#x27;shareCanvas&#x27;;
        this.setData({
          canvasWidth: 750,
          canvasHeight: totalHeight
        });
    
        // 等待画布创建完成
        await new Promise(resolve =&gt; setTimeout(resolve, 100));
    
        // 获取画布上下文
        const query2 = wx.createSelectorQuery();
        const canvas = await new Promise(resolve =&gt; {
          query2.select(&#x27;#shareCanvas&#x27;)
            .fields({ node: true, size: true })
            .exec((res) =&gt; resolve(res[0].node));
        });
    
        const ctx = canvas.getContext(&#x27;2d&#x27;);
    
        // 设置画布大小
        canvas.width = 750;
        canvas.height = totalHeight;
    
        // 绘制背景
        ctx.fillStyle = &#x27;#fff&#x27;;
        ctx.fillRect(0, 0, 750, totalHeight);
    
        // 绘制分类分析标题（下移80）
        ctx.fillStyle = &#x27;#333&#x27;; // 文字颜色
        ctx.font = &#x27;bold 37px sans-serif&#x27;; // 字体样式
        ctx.textAlign = &#x27;left&#x27;; // 左对齐
        ctx.fillText(`${nickname}的健康维度分析`, 50, 110); // y坐标从50改为130（下移80）
    
        // 绘制各个类别得分
        let yOffset = 180; // 起始位置下移80（100 + 80）
        this.data.categoryList.forEach((item, index) =&gt; {
          // 绘制类别名称和分数
          ctx.font = &#x27;28px sans-serif&#x27;;
          ctx.textAlign = &#x27;left&#x27;;
          ctx.fillText(item.category, 50, yOffset);
          ctx.textAlign = &#x27;right&#x27;;
          ctx.fillText(`${item.score}分`, 700, yOffset);
    
          // 绘制进度条背景
          ctx.fillStyle = &#x27;#eee&#x27;;
          ctx.fillRect(50, yOffset + 20, 650, 16);
    
          // 绘制进度条
          ctx.fillStyle = item.color;
          ctx.fillRect(50, yOffset + 20, 650 * (item.percentage / 100), 16);
    
          yOffset += 80;
        });
    
        // 绘制预测寿命
        ctx.fillStyle = &#x27;#333&#x27;; // 默认文字颜色
        ctx.font = &#x27;bold 37px sans-serif&#x27;; // 字体样式
        ctx.textAlign = &#x27;left&#x27;; // 左对齐
        ctx.fillText(&#x27;预测寿命: &#x27;, 50, yOffset + 50);
    
        // 设置数据部分的颜色
        ctx.fillStyle = &#x27;#4CAF50&#x27;; // 数据部分颜色
        ctx.fillText(`${this.data.predictedAge}岁`, 50 + ctx.measureText(&#x27;预测寿命: &#x27;).width, yOffset + 50);
    
        // 绘制健康评分
        ctx.fillStyle = &#x27;#333&#x27;; // 默认文字颜色
        ctx.font = &#x27;bold 37px sans-serif&#x27;; // 字体样式
        ctx.textAlign = &#x27;left&#x27;; // 左对齐
        ctx.fillText(&#x27;健康评分: &#x27;, 330, yOffset + 50);
    
        // 设置数据部分的颜色
        ctx.fillStyle = &#x27;#2196F3&#x27;; // 数据部分颜色
        ctx.fillText(`${this.data.totalScore}`, 330 + ctx.measureText(&#x27;健康评分: &#x27;).width, yOffset + 50);
    
        // 加载图片
        const imagePath = &#x27;../../images/qrcode.jpg&#x27;; // 替换为你的图片路径
        const image = await new Promise((resolve, reject) =&gt; {
          const img = canvas.createImage();
          img.onload = () =&gt; resolve(img);
          img.onerror = reject;
          img.src = imagePath;
        });
    
        // 在画布上绘制图片
        const imageX = 600; // 图片的X坐标
        const imageY = yOffset - 20; // 图片的Y坐标
        const imageWidth = 100; // 图片的宽度
        const imageHeight = 100; // 图片的高度
        ctx.drawImage(image, imageX, imageY, imageWidth, imageHeight);
    
        // 在图片下方绘制文字
        ctx.fillStyle = &#x27;#333&#x27;; // 文字颜色
        ctx.font = &#x27;bold 18px sans-serif&#x27;; // 字体样式
        ctx.textAlign = &#x27;center&#x27;; // 文字居中
        ctx.fillText(&#x27;长按免费测&#x27;, imageX + imageWidth / 2, imageY + imageHeight + 30);
    
        // 生成图片
        const tempFilePath = await new Promise((resolve, reject) =&gt; {
          wx.canvasToTempFilePath({
            canvas,
            success: res =&gt; resolve(res.tempFilePath),
            fail: reject
          });
        });
    
        // 保存到相册
        await wx.saveImageToPhotosAlbum({
          filePath: tempFilePath
        });
    
        wx.showToast({
          title: &#x27;结果图片已保存到相册&#x27;,
          icon: &#x27;success&#x27;
        });
    
    } catch (error) {
        console.error(&#x27;生成分享图片失败：&#x27;, error);
        wx.showToast({
            title: &#x27;生成分享图片失败&#x27;,
            icon: &#x27;none&#x27;
        });
    }
  },
```

### Deepseek 找出问题根源

```
wx.getUserProfile 未正确触发
问题原因：
wx.getUserProfile 是一个需要用户主动触发的 API，必须由用户的点击事件（如 bindtap）直接调用。
如果 wx.getUserProfile 不是由用户点击事件触发的（例如在异步逻辑中调用），则可能无法正常弹出授权对话框。
解决方案：
确保 wx.getUserProfile 是由用户的点击事件触发的。可以将获取昵称的逻辑放到一个独立的按钮点击事件中，或者在 shareResult 方法中增加用户点击确认的逻辑。
2. 用户已授权，但未正确处理授权结果
问题原因：
如果用户之前已经授权过，wx.getUserProfile 可能不会再次弹出授权对话框，而是直接返回用户信息。
如果代码中没有正确处理用户信息（例如未更新 this.data.nickname），则可能会使用默认昵称。
解决方案：
确保在 wx.getUserProfile 的 success 回调中，正确更新 this.data.nickname。
检查是否有其他地方覆盖了 nickname 的值。
3. 默认昵称的来源
问题原因：
如果 wx.getUserProfile 未正确触发或用户拒绝授权，nickname 可能是一个默认值（例如空字符串或未定义）。
在绘制画布时，如果 nickname 为空或未定义，可能会使用默认值（例如 &quot;的健康维度分析&quot;）。
解决方案：
在绘制画布前，检查 nickname 是否有值。如果没有值，可以提示用户重新授权或使用默认值。
4. 异步逻辑问题
问题原因：
如果 wx.getUserProfile 的异步逻辑未正确等待，可能会导致画布绘制时 nickname 还未更新。
解决方案：
确保 wx.getUserProfile 的异步逻辑被正确等待。可以使用 await 确保获取昵称的逻辑完成后，再继续执行后续代码。
```

不要直接把 Deepseek 给出的修复代码复制过去，尤其是当你根本不明白这些改动是在做什么时，这样操作毫无意义。更有效的做法是，让 Deepseek 分析出错的原因，然后把这些分析结果直接交给 Cursor。Cursor 能够读取项目上下文，在理解全局的前提下快速帮你改对代码。

比如，你可以这样指导 Cursor：拿着 Deepseek 提供的错误分析，去检查 wx.getUserProfile 接口有没有正常被调用，用户授权结果的处理逻辑对不对，默认昵称是从哪里来的，以及代码里是否存在异步处理方面的问题。

### Cursor 能力的边界

![](img/bb23c1a68bae6ece81c8fed24ee72c31.png)

即便你的项目在微信开发者工具里运行得很顺畅，发布到正式环境后仍然可能出错。这时候，Cursor 往往也很难直接帮你解决。

正确的步骤是：先定位到出错的具体功能模块，梳理清楚哪里的业务逻辑出了问题。找到问题根源之后，打开微信开放文档（developers.weixin.qq.com），查阅相关的接口说明。

![](img/66bedeaf38000ebe9f4b440c6533deef.png)

读完文档后，把对应的接口信息发给 Cursor，请它按照文档要求来修改代码。

举个例子，你可以对 Cursor 说：把保存图片的接口改掉，改用我在微信开放文档里查到的 XXX 接口来实现。

一天搞定小程序，AI编程真的这么香？

![](img/02e625f6057d0b0cdf80abba7e8591dd.png)

走到这一步，你的小程序才算是彻底完工了。

有必要提醒大家一点：虽然你不需要精通写代码，但起码要能大致看懂 HTML+CSS+JS。要是对代码完全没概念，一旦出现报错，你就会陷入完全的迷茫，不知从何下手。好在根据我的实际测试，报错的概率并不高，尤其是没有复杂逻辑的代码，基本上只要一句话生成，就能立即运行起来。

另外，我和 Cursor 已经聊了将近 500 句，但它偶尔也会“掉线”，根本听不懂你的意思，然后胡乱改代码。遇到这种情况千万别慌，换个模型或者重启一下通常就能恢复。

### 项目复盘：

这次寿命预测小程序，从有了灵感到正式上线，总共只用了不到一天时间。随后的用户增长也证明了，工具和执行力结合起来威力巨大。

Cursor 加上 Deepseek，让我这样已经三年没写过代码的“二流程序员”，也能快速把想法落地。

如果你脑子里也有想法，一定要马上行动，别光想想。说不定下一个爆款产品，就是你做出来的。