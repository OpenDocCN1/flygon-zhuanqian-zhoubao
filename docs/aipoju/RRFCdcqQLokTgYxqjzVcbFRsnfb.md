# AI 开发寿命预估小程序（1.3万用户）

> 来源：[https://drwnsc5veu.feishu.cn/docx/RRFCdcqQLokTgYxqjzVcbFRsnfb](https://drwnsc5veu.feishu.cn/docx/RRFCdcqQLokTgYxqjzVcbFRsnfb)

大家好，我是小林，第一个版本 1 个小时就开发好了，内测了一下，基于内测用户提的建议用 30 分钟优化了第二个版本，周末疯狂迭代，已经迭代 6 个版本， 1.3 万用户，还在增长中。

![](img/09b81e904c3666737039761e47628d39.png)

这次比较重视用户体验，变现只有小程序的开屏广告，广告费累计有几百，基本上每天躺赚饭钱。

**开头**特别提醒下：千万不要完全依赖 Cursor，这个小程序有个保存图片功能，真机调试版、体验版、开发版都可以正常保存，但正式版每次都是保存失败，用 Cusor 调试了很久发现解决不了。

最后利用搜索引擎找到了答案，需要更新用户协议，不到 1 分钟给解决了。

所以搜索引擎还是很重要的，大模型对于这种非常细节的问题，它解决不了。

下面我来详细复盘一下怎么做，含三部分：灵感来源、如何裂变、开发流程。

### 一、寿命预测小程序灵感来源

灵感来源于海外的一款死亡钟，可以倒计时寿命。

### 二、小程序引流裂变

很多人比较关心流量从哪里来，获取流量的本质是你做出的工具对别人有一定价值。

#### 一）种子用户

种子用户来源于我自己运营的两个微信群，平时运营的还不错，活跃度有，不少同学给我提了很实用的建议。

对普通人来说，自己的朋友圈，家庭群都是很好的冷启动，尤其是你可以当面观察他们的用户体验，看看他们的习惯导致小程序哪里使用不顺畅。

![](img/571f269de01cdf2fc756cce6e49445e7.png)

比如我的死亡钟，点击选项会自动跳转下一题，但是底部也有个下一题的按钮，导致很容易重复点击。

当面观察到的所有不顺畅，都可以优化。

#### 二）如何裂变

裂变的本质：让用户主动帮你拉人，还拉得心甘情愿。

核心就两点，一是用户自己觉得爽；二是用户分享后能占便宜。

比如分享解锁隐藏福利，你在小程序里看小说，突然弹出分享到 3 个群，免费看 VIP 章节。

注意微信禁止强制分享，比如不分享不能用，很容易被封。

我的具体方法是，做了一个生成图片的功能，用户可以填写昵称生成自己的寿命预测图，且图片右侧底部有小程序码，如果用户发了朋友圈，就直接裂变了。

![](img/9262cfd1e9412cb8df9d2ad555f6c898.png)

这个页面还有很大的优化空间，目前是 Deepseek 帮我写的，后续还会持续优化。

#### 三）基于私域宣传

这个就看大家各自的积累了，如果你本身就有一定影响力，工具做到到位，一波文案直接就起飞了。

我这个小程序能很快到 1.3 万用户，至少一半的功劳在平时的积累。

公众号也是很好的推广渠道，后台设置一下关联小程序就能在公众号的菜单栏添加小程序入口。

![](img/fcc1a088383c72e21558e4fb9e275e89.png)

平时的推文也可以内嵌小程序卡片（如“点击测试你的预估寿命”），引导用户跳转。

![](img/ae5933d298cc4d1fe4ba14efa853972b.png)

如果你的视频号是企业类型的，也可以在视频号主页添加小程序，引导用户点击，具体位置在服务菜单模块。

#### 四）小程序 SEO

什么是小程序 SEO？

简单说，就是让你的小程序更容易被微信的搜索功能 找到，比如用户在微信里搜 AI，你的小程序能排在前面，这就是 SEO 的作用。

![](img/1dd2dd6f69e663c65bc0aadffece0416.png)

排名靠前的小程序能获得很多免费流量，不用天天发广告，我预估 AI 这个关键词下的第一个小程序，每天自然增长 1000 用户没有任何问题。

怎么做小程序 SEO？

名称：小程序名字里带关键词，比如北京火锅外卖，别用太文艺的名字。

简介：描述里多重复关键词，比如提供北京本地最便宜的鲜花配送服务。

内容优化：小程序里多放文字内容，别只放图片，因为搜索引擎看不懂图。

页面标题用关键词，比如北京旅游攻略_天安门景点推荐。

小程序 SEO = 取个好名字 + 多写关键词 + 让用户用着爽 + 到处留入口，本质上就是让平台觉得你的小程序靠谱，用户需要时优先推荐你。

裂变的路径基本上就这这几条，最容易躺赚的还是 SEO 搜索流量，这块大家可以钻研一下。

### 三、Cursor 开发详解

四个环节，这次同样用 Deepseek 辅助优化页面 UI。

#### **一）项目初始化明确自己的需求**

##### 1、技术栈

前端：JavaScript+WXML+WXSS

后端：为了简便开发，数据缓存在用户手机本地。

##### 2、核心功能

收集用户的健康相关数据，包含多个维度的健康问题。

分析用户数据，得到健康评估报告。

根据健康评估报告，给出合理的健康计划。

将数据保留在本地缓存。

#### 二）梳理 Cursor 能看懂的业务逻辑

根据需求组织项目框架语句，确保 Cursor 可以听懂。

##### 1、对上述核心功能进行总结

我们需要 2 个页面（首页+我的）

首页是小程序简介和开始评估的按钮。

我的页面由 2 部分组成，健康评估、健康计划，点击会进入不同页面。

##### 2、构建出大致的 UI

如果没有设计思路，建议上微信看看同类型小程序是怎么做的。

给大家一个好的建议。可以搜“MBTI 测试”，会出来一大堆小程序，看哪个顺眼，直接拿去模仿。

![](img/1426f7d2078a8e16ba7f28b092a4064e.png)

![](img/8d74d84842e320776c7ed8d2bc4c2eed.png)

注意：长寿指南页面后面会提到。

##### 3、组织 Cursor 语句

例：

```
我要做一个微信小程序，小程序是一个健康评估小程序，可以通过 30 道题判断一个人的健康状况，并且预测寿命且给出合理的健康建议。

要求：

1）拥有两个导航页面；
2）第一个导航页面为首页，包含小程序简介和开始按钮；
3）第二个导航页面为我的页面，包含健康评估、健康计划；
4）通过 30 个选择题评估用户的健康习惯并预测其寿命”；
5）提供个性化的健康建议和长寿计划。
```

注意：样式不需要着重描述，让 Cursor 自由发挥就行，Cursor 无法把握小程序的边界，要么太宽，要么太窄，最后免不了要用 Deepseek 优化样式，干脆不描述，还能提高效率。

#### 三）基于业务逻辑开发对应页面

##### 1、做题页面

这是小程序最为核心的功能，需要在这一步完善页面跳转逻辑和 UI 设计。

跳转逻辑为点击首页的开始评估会跳转到做题页面，UI 设计可以参考同类型的小程序。

注意：Cursor 应该会在第一步就生成完做题页面，但是 Cursor 会出现各种各样的毛病，例如：不够 30 题，题型重复，这就需要你重新对话，让 Cursor 重新生成。

![](img/0dc93a1f679d09a845196ed44de3b2d5.png)

组织 Cursor 语句，例：

```
帮我完善该小程序的刷题页面。

要求：

1）点击开始评估按钮，跳转到刷题页面；
2）刷题页面最上方为进度条，中间为题目，页面下方固定两个按钮，分别是“上一题”“下一题”；
3）第一题没有上一题按钮，最后一题将下一题按钮替换为提交评估；
4）30 道题不能有重复的。
```

##### 2、完善健康评估页面

健康评估页面 UI 设计很简单，难的是“上述结果保存图片到相册”的功能。

我们在这分两步操作，先完善健康评估页面，再专门描述“上述结果保存图片到相册”的功能。

![](img/7945892a1e9c6538ff11275d4d29b4d0.png)

组织 Cursor 语句，例：

```
帮我完善该小程序的健康评估页面的。

要求：

1）点击提交评估后，跳转到健康评估页面；
2）健康评估页最上方为寿命和分数，中间为健康维度分析和两个按钮，分别为“查看健康计划”“保存结果”，页面下方为健康建议；
3）请设置合理的算法分析这 30 条数据；
4）根据报告给出相应的建议。
```

##### 3、完善上述结果保存图片到相册的功能

这个功能看似很容易，其实相比较于健康评估页面，这个功能更复杂，所以需要单独拿出来描述。

组织 Cursor 语句，例：

```
完善上述结果保存图片到相册的功能

要求：

1）点击保存结果，弹出“是否在图片上加上你的昵称？”，用户点击确定后，弹出文本框，用户可以填入昵称，填写完昵称后，弹出提示框，提示“是否以 XXX（用户输入的昵称）显示”；当用户点击取消，弹出提示框，提示“是否以默认的昵称显示”；

2）在第一步操作完后，会再次弹出选择框“是否生成图片？”，选择确认生成后，跳到预览页面，预览界面有“取消”和“确认”两个按钮，点击取消后，取消生成图片，点击确认后，小程序会检测是否有获取相册的权限，如果有，可以立即生成，如果没有，会先弹出“是否允许保存在相册”，只有用户同意授予权限，才能生成图片；

3）预览界面的样式：上方为生成的图片，下方为“取消”和“确认”按钮。

4）不要修改其他功能和样式，只针对保存结果功能添加修改；
```

注意：要求一定要描述清楚，不然 Cursor 就会按照它的想法来做。

##### 4、完善健康计划页面

健康计划页面的功能只有一个，根据用户的健康报告生成个性化健康计划，而且这个功能逻辑也很简单。

![](img/e765fc7fee9718ab1e69be10aa1d5bdc.png)

组织 Cursor 语句，例：

```
帮我完善该小程序的健康计划页面。

1）健康计划应该根据每个维度的分数和总分生成；
2）健康计划页由两部分组成，上面为计划，下面为进度条；
3）健康计划一定是灵活多变的，而不是固定式的；
```

##### 5、完善我的页面

到此，小程序的核心功能也就完成了，但是还有一些细节需要改进。因为我的页面有些空旷，所以在优化时，让 Cursor 多生成一个长寿指南页面。

组织 Cursor 语句，例：

```
完善小程序的我的页面，在原有基础上增加长寿指南页面。

要求：

1）由三部分组成，上面为健康评估，健康计划，长寿指南，下方为重新预测按钮；
2）将健康评估的寿命和分数体现出来；
3）将健康计划的进度体现出来；
4）自行设置长寿指南页面，符合逻辑即可；
5）点击重新预测按钮会跳转到做题页面，并清除之前的数据。
```

#### 四）优化 UI 与调试 bug

到此，小程序功能全部完成，只差页面样式优化，前面我就提到了，Cursor 不太会设计小程序 UI。

所以我建议使用 Deepseek，虽然 Deepseek 也不是专业的，但是对于这样的小程序来说已经足够了。

##### 1、使用 Deepseek 优化 UI

无脑操作即可，只需要复制粘贴。

例：直接将 WXML 和 WXSS 代码发给 Deepseek，要求：

1）颜色不变，只修改样式，要符合一个正常页面的布局和大小；

2）WXML 不要改变，只对 WXSS 进行修改。

注意：你需要发送一份完整的 WXML 和 WXSS 代码。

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

Deepseek 的输出：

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

生成完后，直接复制粘贴即可。

注意：每个页面都可以这么做，生成的结果直接复制粘贴就行。

##### 2、报错的解决办法

你在使用 Cursor 的过程中一定会报错。建议先将报错的信息和代码发给 Deepseek，再把 Deepseek 生成的错误原因发给 Cursor 解决，百分之 90 的错误可以利用 Deepseek + Cursor 可以解决。

注意：这一步操作其实为 2 步，先让 deepseek 生成错误原因，再让 Cursor 分析。

为什么不直接让 Cursor 解决报错呢？因为当 Cursor 生成错误代码的时候，如果 Cursor 可以解决，那最好不过，要不然 Cursor 只会越改越乱，甚至擅作主张修改你的其他代码。

例：请分析为什么获取昵称的对话框不能正常显示，但是可以保存图片，保存的是默认昵称？

我的输入：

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

Deepseek 的输出：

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

将 Deepseek 生成的的错误原因直接发给 Cursor，Cursor 可以通过获取上下文快速修改，Deepseek 改正后的代码不要复制粘贴，如果你看不懂，那就没有意义。

例：将 Deepseek 生成的错误原因发给 Cursor，检测 wx.getUserProfile 是否正确触发，是否正确处理授权结果，默认昵称的来源，是否存在异步逻辑问题。

Cursor 的解决办法：

![](img/bb23c1a68bae6ece81c8fed24ee72c31.png)

当项目在微信开发者工具正常跑起来后，实际上线依然存在报错的可能。

而且这一步，Cursor 也很难修复。你需要找对应的功能，看看是哪个逻辑错了。

找到错误地方后，需要去微信开放文档（developers.weixin.qq.com）搜索。

![](img/66bedeaf38000ebe9f4b440c6533deef.png)

点进去后查看接口文档，将接口发给 Cursor，让 Cursor 修改。

例：组织 cursor 语句：修改保存图片的接口，使用 XXX 接口（从微信开放文档得到的）

![](img/02e625f6057d0b0cdf80abba7e8591dd.png)

只有到这一步，小程序才算是全部完工。

我必须提醒一句，你可以不会敲代码，但至少你能大致看懂一点 HTML+CSS+JS 代码，如果你一点都不懂，一但报错，直接两眼摸黑，毫无头绪。当然，根据我的实测，出现错误的概率还是比较小的，尤其是没有什么逻辑的代码，几乎可以一句话生成，立马跑起来。

注意：我使用 Cursor 也有接近 500 句对话了，Cursor 也会出现脑抽的情况，理解不了你的意思，直接胡乱修改你的代码，遇到这种情况不要着急，换个模型或者重启就行。

### 结尾：

这次寿命预测小程序从灵感到上线，只用了不到一天时间，用户的增长也验证了工具+执行力的威力。

Cursor+Deepseek 让我这种三年没写代码的二流程序员也能快速落地想法。

如果你也有想法，一定别停留在脑子里，立刻行动起来，说不定下一个爆款就是你。