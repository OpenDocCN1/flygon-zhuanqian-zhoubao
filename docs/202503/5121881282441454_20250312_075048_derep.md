# 我用 Cursor 花一小时做了个爆款：1.3 万人在用

先自我介绍一下，我是XXX。早前分享过一套题库应用，积累了 4.12 万次访问，带来 3000 多块收益，当时也是 Cursor 和 Deepseek 的组合。这次又做了一个新玩意：寿命推算工具。第一版仅用 60 分钟就写完了，随后又花半小时按内测反馈快速改了第二版；经过一个周末的连续打磨，已经迭代到第 6 版，累计用户超过 1.3 万，数字还在往上走。

这次在商业化上做得很克制，只在启动时放了一个广告位，广告累计盈利几百块，相当于每天多一顿饭钱。

先说一个重要提醒：不要对 Cursor 抱有全知全能的幻想。例如应用里的“结果存图”功能，在开发版本、体验版本、实机调试版本中都运作正常，唯独线上发布版本总是报错。我在 Cursor 里翻来覆去找了很久也定位不到问题，最后靠搜索引擎查答案，才发现只需更新一下服务条款，一分钟就能解决。可见太过细节的坑，大模型还真不一定兜得住，搜索引擎依然值得依赖。

下面把整件事拆成三块：创意来源、用户增长、开发过程。

# 一、创意是从哪来的

点子来自龙哥。上周三的深夜，龙哥在私信里抛来一篇分享，那篇基本能看作我们社区的选题方向。看完的瞬间，我脑中冒出一个念头：这个方向能不能做成🛰️平台上的应用？只要能在🛰️里跑顺手，复制传播的可能性极高。再加上龙哥半夜还在关心进度，这个执行力不打满都对不起他。于是当晚就动手，几天里快速完成了 6 个版本的迭代。说到底，AI 编程几乎谈不上门槛了，有想法就赶紧动，别让念头过夜。

# 二、用户是怎么涨起来的

上次文章发完，不少人追着问同一个问题：流量到底从哪里来。想明白这件事之前，得先接受一个观点：你的产品对别人有用，用户才会来、才会留、才会传。

## （一）种子用户

首批用户来自我日常维护的两个交流群。这两个群平时氛围不错，也给我提了不少中肯建议。没有太多资源的人，把朋友圈和家人群当作发射台是很合适的，尤其是你能当面观察他们的操作，一眼就能知道哪里用得不顺。举个例子，在“死亡钟”的交互里，点选答案后会自动跳到下一题，可是界面底部还有一个“下一题”按键，两个动作叠在一起就很容易误触。这种细节问题，坐在对方身边看一次就能冒出来。

## （二）传播机制怎么做

让人主动帮你做宣传，核心只有两条：第一，产品真的让人满意；第二，分享之后用户能占到便宜。这就像常见的内容平台，读到关键章节时会弹提醒：“把内容转发到三个聊天群，就能解锁 VIP 部分。”

但要注意，🛰️对强制分享非常敏感。比如不转发就不能继续使用，这类设计踩线后很容易被处理。

我落地的方法，是给用户一张可传播的“成果海报”：填写昵称之后，系统会生成一张专属的寿命预估图，图的右下角附带一个入口码。只要有人愿意晒到朋友圈，传播就自动完成了。这张海报目前的体验还不够精致，是 Deepseek 搭的第一版，之后还得慢慢调。

## （三）把已有资源用起来

这一环节拼的是平时积累。自身若已具备一定影响力，产品又做得不差，几条文案就能带起一波增长。我这个应用能这么快冲到 1.3 万用户，平时沉淀下的关注者至少贡献了一半功劳。

🛰️公号也是一个顺手渠道：后台把应用关联好之后，号内菜单上就可以放入口；日常更新的内容里也能插入带链接的卡片，比如“点一下，测测你的寿命还有多长”。如果账号属于企业认证的视频类型，还可以在主页的服务列表里添加应用入口。

## （四）让用户搜得到

用户主动搜索，是常被忽略的一大流量入口。做这件事的核心，在于提升应用在🛰️搜一搜中的排名。拿“AI”这种热词来说，排在该词下第一位的应用，每天自然涨上千用户完全有可能。

具体做法：
- 名称带上高频搜索词，例如“城市火锅外卖”，不要起看不出用途的文雅名字；
- 后台配置 10 个搜索词，像奶茶、甜品、下午茶这类；
- 简介部分反复出现搜索词，比如主打“本地最低价鲜花配送”；
- 内容区域多放文字，搜索引擎读不懂纯图片；
- 页面标题可以做成“搜索词_场景”的组合，例如“北京旅游攻略_天安门景点推荐”。

归结起来：让平台方觉得应用靠谱，用户在需要时才会被优先推荐。刚才提到的几条增长路子里，搜索的性价比最高，还相对稳定，非常值得投入精力。

# 三、从 0 到 1 的实现过程

整个实现分为四个阶段，界面方面又让 Deepseek 帮了不少忙。

## （一）先把需求定清楚

技术选型很轻量：界面层用 JavaScript、WXML、WXSS；服务端直接省略，数据统一保存在用户手机上。

功能层面定下四项任务：收集多维健康数据；生成身体状态诊断；输出一套可执行的健康方案；把过程数据留在本地缓存。

## （二）把想法翻译给 Cursor

让 Cursor 好好干活，第一步是把需求拆成它能读懂的指令。

1. 界面框架：只用两个 Tab，一个是首页，一个是个人中心。首页放应用说明与启动键；个人中心则摆“状态诊断”和“健康方案”两个入口。
2. 设计参考：脑中没画面时，可以去搜索“十六型人格测试”，同类应用会跳出一大堆，挑一个看得顺眼的模仿即可。
3. 指令示范：我想做一个🛰️内的健康评测工具，通过 30 轮问答判断使用者的身体状况，再估算其预期寿命，同时给出合理的养生建议。要求有两个导航页：第一个是首页，放产品简介和一个启动按键；第二个是个人中心，里面有状态诊断、健康方案；用这 30 轮问答评估使用者的基本生活习惯，并估算其预期寿命；提供因人而异的养生提醒与长寿计划。

值得注意的是，指令里最好少写样式，让 Cursor 自由发挥。它判断不准应用在手机上的边界，做出来的界面不是偏宽就是偏窄，后期反正是要交给 Deepseek 去修，不如开头就不写样式，效率更高。

## （三）逐个开发应用界面

### 1. 答题模块

这是整个产品的核心，跳转逻辑和界面观感都要在这里定下。流程是：按下首页的启动键，就会进入答题模块。Cursor 往往在第一轮就会生成大量代码，可常见问题也不少，例如题数凑不满 30 道、题目相互重复等，遇到这种情况直接开个新对话让它重新来。

指令参考：帮我完善答题模块。要求：按下首页的启动键后进入答题页；页面顶部放置进度条，中部展示问题，底部固定左右两个切换键，分别负责回到上一问、前进到下一问；第一题时不显示返回键，最后一题时把前进键替换成“交卷”；确保 30 个问题互不重复。

### 2. 状态报告页面

报告页的界面做起来不难，真正有挑战的是把结果转成一张图并保存下来。我选择先做页面，再把存图功能单独拎出来处理。

指令参考：帮我完善状态报告页。要求：点击交卷后跳转到本页；最上方展示预期寿命和评分；中部列出几个维度的分析，并安排“查看健康方案”“保存结果”两个按钮；底部展示几条养生提醒；用合理算法对 30 轮回答做汇总，并给出对应建议。

### 3. 结果转图功能

这个能力看起来简单，实操时比报告页更容易出问题，最好单独向 Cursor 描述清楚。

指令参考：完善结果转图功能。要求：点击保存键后弹出询问“要不要把你的昵称印在图上？”；选“确定”后出现输入框，用户填写昵称，随后再确认“是否以 XXX（用户输入的昵称）展示”；若选“取消”则提示“是否以默认昵称展示”；完成上述步骤后再次询问“是否输出成品图？”，确认后进入预览界面；预览界面上有“取消”和“确认”两个按钮，取消则放弃生成，确认则先检查相册权限；已有权限直接保存，没有权限就弹“是否允许写入相册”，用户同意后才能保存；预览界面上方是成品图，下方是“取消”“确认”按钮。不要改动其他功能和界面。

注意，这一处的需求必须表达得很精确，否则 Cursor 会顺着自己的想法乱跑。

### 4. 健康方案页

这个页面逻辑上最直接，根据报告内容生成方案即可。

指令参考：完善健康方案页。要求：按各维度单项评分与整体总分来生成方案；页面由上下两部分组成，上方为方案内容，下方为完成进度；方案不能是固定模板，要有弹性变化。

### 5. 个人中心

核心功能做完后，个人中心显得有些空，于是让 Cursor 又加了一个长寿指南模块。

指令参考：完善个人中心，在原有基础上增加长寿指南。要求：页面由三个部分组成，上方为状态诊断、健康方案、长寿指南，下方放一个再次测算按钮；把诊断得到的寿命与分数展示出来；把方案的完成进度也展示出来；长寿指南的内容可自行设置，逻辑合理即可；点击再次测算会清掉上次数据并回到答题页。

## （四）样式打磨与问题修复

功能全部收口之后，还剩下间距、字体、配色这一类外貌工程。坦白说，Cursor 对审美比较迟钝，Deepseek 虽然也不是专业设计师，但应付这种体量的界面绰绰有余。

### 用 Deepseek 修改样式

操作方式可以很省事：直接把一套完整的 WXML 和 WXSS 复制过去，提两条要求：第一，颜色不要变，只调整布局与尺寸，使其符合一个正常页面的展示结构；第二，不要动 WXML 文件，只改 WXSS。

需要提醒的是，必须发完整代码。我当时就是把首页的 index.wxml 与 index.wxss 整段贴了进去。

以上便是这个项目从 0 到 1.3 万用户的完整复盘。AI 编程早已不是高不可攀的事，真正稀缺的，永远是“现在就开始”。如果文章对你有点启发，记得点个赞，也欢迎在评论区聊聊你的想法。

Deepseek + Cursor 组合工作流：样式调整与报错排查

最近写小程序的过程里，我发现把 Deepseek 和 Cursor 组合起来用，效率提升特别明显。以前碰到页面样式不对或者代码报错，我都是自己一个人折腾半天，现在只需要让这两个工具各司其职，问题很快就能解决。下面我把自己最常用的两个用法整理出来，希望能给你一些参考。

先说说样式调整这一块。页面排版看起来很别扭，自己去调又总是不尽如人意？这种情况我一般会把现有的代码片段和修改要求整理好，一起交给 Deepseek 处理。之前我就遇到过一个页面，当时它的样式文件局部长这样：

```css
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
```

我给 Deepseek 提的约束有两点：其一，所有颜色值都保持不变，只允许在样式本身上下功夫，最终呈现出来的效果要达到常规页面的水准；其二，WXML 不要有任何改动，只能修改 WXSS 文件。它返回的结果是一份完整的 index.wxss：

```css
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

这份结果拿过去可以直接复用，不需要再做额外的调整。而且这一招不止适用于当前页面：任何页面遇到类似需求，只要把代码和约束发过去，生成的内容都能直接替换使用。

2、碰上报错怎么办

在 Cursor 上开发，报错几乎是躲不掉的。我的习惯是让 Deepseek 先做一轮诊断：把报错的具体信息、相关的代码片段都发给它，让它指出问题根源在哪里；拿到它的分析结果后，再交给 Cursor 按照这个结论去改动。这样一套流程走下来，绝大多数的报错都能被解决，按我自己的体感，成功率大概有九成。

要特别记住，这个过程实际上分为两步：先让 Deepseek 生成原因分析，然后再让 Cursor 根据分析去处理。有人可能会想，报错直接让 Cursor 自己看不就行了吗？问题的关键在于，代码如果是 Cursor 自己写出来的，它很多时候意识不到自己的错，硬要它修改，代码反而会被折腾得越来越乱，严重的时候它还会自作主张去动其他无关的地方。所以比较稳妥的做法，始终是先诊断后修改。

当时遇到一个很怪的问题：授权昵称这步的弹窗完全不出现，可图片保存又是好的，只是最终带上的昵称还是默认值。我把相关代码整理好，提交给了 Deepseek：

```js
async shareResult() {

    try {

        // 1. 先显示确认对话框

        const { confirm } = await new Promise((resolve) => {

            wx.showModal({

                title: '保存结果',

                content: '是否将评估结果保存到手机相册？',

                success: (res) => resolve(res)

            });

        });

        // 如果用户点击取消，则直接返回

        if (!confirm) {

            return;

        }

        // 2. 获取用户权限（昵称）

        const userInfo = await new Promise((resolve, reject) => {

          wx.getUserProfile({

            desc: '用于展示用户昵称', // 声明用途

            success: (res) => resolve(res.userInfo),

            fail: (err) => reject(err),

          });

        });

        const nickname = userInfo.nickName; // 获取昵称

        this.setData({ nickname }); // 将昵称存储到 data 中

        // 3. 获取相册权限

        const { authSetting } = await wx.getSetting();

        if (!authSetting['scope.writePhotosAlbum']) {

            const { confirm: authConfirm } = await new Promise((resolve) => {

                wx.authorize({

                    scope: 'scope.writePhotosAlbum',

                    success: () => resolve({ confirm: true }),

                    fail: () => {

                        wx.showModal({

                            title: '提示',

                            content: '需要您授权保存图片到相册',

                            success: (res) => resolve(res)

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

        const rects = await new Promise(resolve => {

          query.select('.result-header').boundingClientRect()

               .select('.category-analysis').boundingClientRect()

               .exec(res => resolve(res));

        });

        const headerHeight = rects[0].height * scale;

        const analysisHeight = rects[1].height * scale;

        const totalHeight = headerHeight + analysisHeight + 200; // 增加高度以容纳图片和文字

        // 创建画布

        const canvasId = 'shareCanvas';

        this.setData({

          canvasWidth: 750,

          canvasHeight: totalHeight

        });

        // 等待画布创建完成

        await new Promise(resolve => setTimeout(resolve, 100));

        // 获取画布上下文

        const query2 = wx.createSelectorQuery();

        const canvas = await new Promise(resolve => {

          query2.select('#shareCanvas')

            .fields({ node: true, size: true })

            .exec((res) => resolve(res[0].node));

        });

        const ctx = canvas.getContext('2d');

        // 设置画布大小

        canvas.width = 750;

        canvas.height = totalHeight;

        // 绘制背景

        ctx.fillStyle = '#fff';

        ctx.fillRect(0, 0, 750, totalHeight);

        // 绘制分类分析标题（下移80）

        ctx.fillStyle = '#333'; // 文字颜色

        ctx.font = 'bold 37px sans-serif'; // 字体样式

        ctx.textAlign = 'left'; // 左对齐

        ctx.fillText(`${nickname}的健康维度分析`, 50, 110); // y坐标从50改为130（下移80）

        // 绘制各个类别得分

        let yOffset = 180; // 起始位置下移80（100 + 80）

        this.data.categoryList.forEach((item, index) => {

          // 绘制类别名称和分数

          ctx.font = '28px sans-serif';

          ctx.textAlign = 'left';

          ctx.fillText(item.category, 50, yOffset);

          ctx.textAlign = 'right';

          ctx.fillText(`${item.score}分`, 700, yOffset);

          // 绘制进度条背景

          ctx.fillStyle = '#eee';

          ctx.fillRect(50, yOffset + 20, 650, 16);

          // 绘制进度条

          ctx.fillStyle = item.color;

          ctx.fillRect(50, yOffset + 20, 650 * (item.percentage / 100), 16);

          yOffset += 80;

        });

        // 绘制预测寿命

        ctx.fillStyle = '#333'; // 默认文字颜色

        ctx.font = 'bold 37px sans-serif'; // 字体样式

        ctx.textAlign = 'left'; // 左对齐

        ctx.fillText('预测寿命: ', 50, yOffset + 50);

        // 设置数据部分的颜色

        ctx.fillStyle = '#4CAF50'; // 数据部分颜色

        ctx.fillText(`${this.data.predictedAge}岁`, 50 + ctx.measureText('预测寿命: ').width, yOffset + 50);

        // 绘制健康评分

        ctx.fillStyle = '#333'; // 默认文字颜色

        ctx.font = 'bold 37px sans-serif'; // 字体样式

        ctx.textAlign = 'left'; // 左对齐

        ctx.fillText('健康评分: ', 330, yOffset + 50);

        // 设置数据部分的颜色

        ctx.fillStyle = '#2196F3'; // 数据部分颜色

        ctx.fillText(`${this.data.totalScore}`, 330 + ctx.measureText('健康评分: ').width, yOffset + 50);

        // 加载图片

        const imagePath = '../../images/qrcode.jpg'; // 替换为你的图片路径

        const image = await new Promise((resolve, reject) => {

          const img = canvas.createImage();

          img.onload = () => resolve(img);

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

        ctx.fillStyle = '#333'; // 文字颜色

        ctx.font = 'bold 18px sans-serif'; // 字体样式

        ctx.textAlign = 'center'; // 文字居中

        ctx.fillText('长按免费测', imageX + imageWidth / 2, imageY + imageHeight + 30);

        // 生成图片
```

Deepseek 看完这段代码，很快给出了原因分析。我把它的分析结果转发给 Cursor，让它照着调整，修改完成后问题便得到解决，整个过程基本不用自己插手。如果你也在用 Cursor 写代码，强烈建议把 Deepseek 加进来试试这套工作流。

开发🛰️小程序时，分享功能总是最让人头疼的一环。最近我把一个“寿命预测”小程序从零到上线跑通，期间踩了不少坑，这里把排查过程和解决方法完整记录下来。

先说说保存图片那步。代码逻辑是先把 canvas 通过 wx.canvasToTempFilePath 转成临时文件，再用 wx.saveImageToPhotosAlbum 存到相册，成功后 toast 提示，失败就打印错误并给用户一个“生成分享图片失败”的提示。这步本身没什么问题，但真正麻烦的是分享图里的昵称。

如果你也遇到了昵称一直显示默认值的情况，大概率是以下四个原因造成的：

第一，wx.getUserProfile 必须在用户点击手势里直接调用。它不像普通接口，想调就调。如果你把它放在异步逻辑里，比如先请求了别的数据再调用，授权弹窗就弹不出来。解决办法很简单：把获取昵称的逻辑绑定到一个独立的按钮点击事件上，或者让用户在点击分享结果后再次确认授权。

第二，用户已经授权过一次后，系统不会再弹出授权框，而是直接返回用户信息。这时候如果你没有在 success 回调里把 data.nickname 更新掉，那么后面用的还是旧值。所以检查一下回调中有没有正确赋值，同时注意别在其它地方又把 nickname 覆盖了。

第三，如果上面两步都没做对，nickname 就会是空的。绘制画布时遇到空值，程序就会用兜底文案，比如“的健康维度分析”。你可以在画布前判断一下，如果 nickname 没值，弹个提示让用户重新授权，或者干脆用默认昵称。

第四，异步顺序也很重要。wx.getUserProfile 返回数据需要时间，如果你没等它完成就开始画图，画布上自然是老样子。正确做法是用 await 把获取昵称的步骤和后续流程串起来，确保数据到位后再继续。

排查出原因后，你可以把这些情况直接丢给 Cursor，它结合上下文就能快速做出修改。但有一点要记住：不要直接复制粘贴改好的代码，你得先自己看懂大概意思，否则下次遇到同样问题还是无从下手。

此外，🛰️开发者工具里跑得通，不代表线上就没问题。真到上线后报错，你就需要找到对应的功能模块，去🛰️开放文档里搜相关接口，然后把接口文档的内容发给 Cursor，让它参考着帮你改。比如用“修改保存图片的接口，改用文档里的 XXX 接口”这样的指令。做到这一步，小程序才算真正收工。

这里也提醒一句：你可以不会写代码，但至少要能看懂一点点 HTML+CSS+JS。要是完全不懂，一旦报错就真的两眼一抹黑，完全没头绪。不过实测下来，出错的概率并不大，尤其是逻辑简单的代码，几乎一句话就能生成并跑起来。

另外，我自己和 Cursor 对话已经接近 500 句，它偶尔也会犯迷糊，突然理解不了你的意思，然后乱改一通代码。遇到这种情况先别急，换个模型或者重启一下会话，基本就能恢复正常。

最后说下结果：这次寿命预测小程序从产生灵感到正式上线，只用了不到一天。用户量的增长让我真切体会到，工具加上执行力，威力确实惊人。作为一个三年没写过代码的“二流程序员”，靠 Cursor 和 Deepseek 也能把想法快速落地。所以，如果你心里也有什么好点子，别只停留在脑子里，现在就动手去做。说不定，下一个爆款就是你的。