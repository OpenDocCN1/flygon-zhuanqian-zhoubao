# 2700人都在用的AI减肥小程序，我是用Cursor一夜开发的

![](img/1782403cf8fcf881e7ceed4e3fe0cb33.png)

大家好，我是小林。最近很明显感觉到代谢在下滑，再加上没怎么运动，体重一直往上蹭蹭涨。每次吃完饭坐下来，我就琢磨着得做个减肥记录小程序。一是想彻底告别广告骚扰，二是觉得用自己亲手做的工具记录瘦身过程，动力会更足。

昨晚熬夜捣鼓了一整夜，减肥小程序的初版已经跑通了，第二版也已经把AI接口给接上了。

### 一、Cursor零基础开发减肥打卡小程序，完整思路拆解

熬夜把第一版迭代完成后，我把整个开发思路梳理出来，分享给大家。

#### **1）先明确需求，做好项目初始化**

##### 1、技术选型

前端：JavaScript + WXML + WXSS  
后端：为了开发简单，数据直接缓存在用户手机本地，不走服务器。

##### 2、核心功能模块

- 录入用户基础信息，比如身高、体重  
- 根据BMI自动算出合理的健康计划  
- 计划达成后支持打卡记录  
- 所有数据存在本地缓存里

#### **2）把业务逻辑翻译成Cursor听得懂的语言**

根据上面的功能点，组织项目框架，让Cursor准确理解意图。

##### 1、对核心功能做总结

小程序需要3个页面：首页、健康计划、我的。

首页展示BMI、日历打卡、体重记录；  
健康计划页面展示BMI、进度条、健康计划内容；  
“我的”页面包含两部分：基本信息设置、专业名词解释。

##### 2、先搭出大致UI界面

如果暂时没设计灵感，可以在🛰️里搜“体重管理”，看看同类小程序的界面设计，找一个顺眼的直接模仿就行。

![](img/0adbee68c66ccddf6cb5b72477a76d19.png)

##### 3、写给Cursor的指令示例

例如：

```
我要做一个微信小程序，小程序是一个体重管理小程序，可以通过 BMI 判断一个人的健康状况，并且给出合理的健康计划用于控制体重。

要求：

1）拥有三个导航页面；
2）第一个导航页面为首页，包含 BMI 展示、打卡日历和体重记录；
3）第二个导航页面为健康计划，包含 BMI 显示、进度条和健康计划；
4）第三个导航页面为我的，包含基本信息编辑和健康名词解释；
5）提供个性化的健康计划，且根据 BMI 的不同显示不同的计划。
```

注意：样式部分不需要在指令里重点描述，直接交给Cursor自由发挥即可。因为Cursor很难把控小程序的宽度边界，要么太宽要么太窄，最后还得靠Deepseek来调样式，干脆一开始就不描述样式，反而开发更高效。

建议：选择大模型时，优先用Claude 3.7或Claude 3.5。虽然GPT生成代码很快，但整体效果不如Claude。

#### **3）逐页面开发对应功能**

##### 1、健康计划页面

这是整个小程序最核心的页面，需要在此完成逻辑和UI设计。

当前页面只有一个核心功能：根据BMI生成合理的健康计划。UI设计可以参考同类小程序。

注意：虽然Cursor第一步通常能把三个页面都生成出来，功能大致也差不多，但经常会出现各种小毛病：比如BMI计算不统一、健康计划没有进度条、打卡日历无法正常打卡等等。这时候就需要让Cursor重新生成。

![](img/b6177ba77dbac699b25b72f011d0d723.png)

组织Cursor指令，例如：

```
帮我完善该小程序的健康计划页面。

要求：

1）统一管理 BMI，BMI 是变化的，只要信息有所改变，所有 BMI 都需要一起改变；
2）只有健康计划进度 100%，才能打卡；
3）健康计划不是固定的，而是根据 BMI 的不同做出不同的改变；
4）页面最上方可以显示当前 BMI 信息。
```

##### 2、完善首页

首页UI比较简单，主要就是两个功能：打卡和记录体重。

因为一次性描述太多效果不佳，建议分两步来做：先完成打卡功能，再完善体重记录功能。

![](img/b9e133448af925d61ff6b0e845ccf423.png)

组织Cursor指令，例如：

```
帮我完善该小程序首页的打卡功能。

要求：

1）当健康计划进度 100%时，可以打卡，打卡后当前日历颜色加深；
2）健康计划应该存在总打卡天数和连续打卡，将数据缓存在本地；
3）其他功能不要改变，只针对打卡日历修改。
```

组织Cursor指令，例如：

```
帮我完善该小程序首页的体重记录功能。

要求：

1）右下角生成一个添加按钮，点击即可添加体重记录；
2）体重记录的体重一旦更新，会同步到所有的 BMI；
3）体重记录可以被删除，删除会弹出确认框；
4）如果是最新的体重记录删除，自动更新为下一条记录，如果只有一条体重记录，删除后不会有任何变化。
```

注意：指令必须描述清楚，否则Cursor会按自己的理解去做，结果可能偏离预期。

##### 3、完善“我的”页面

“我的”页面也有两个功能：编辑个人信息、查看名词解释。同样建议拆成两步来描述。

![](img/9bdd3a6e35275bb8bbabeb3689ec5f1a.png)

组织Cursor指令，例如：

```
帮我完善该小程序的我的页面的个人信息。

1）个人信息在没有填写的时候，文本框里面有提示写什么；
2）只有身高和体重是必填项，并且填完后，自动更新 BMI；
3）性别和年龄全部做成选择的形式来区分选填项，性别为“男”“女”，年龄从 0-100，且从 30 开始浮动，而不是从 0 开始浮动；
```

组织Cursor指令，例如：

```
帮我完善该小程序的我的页面的健康名词解释。

要求：

1）健康名词解释应该包含：BMI 指数、基础代谢、营养摄入、热量；
2）点击不同的名词跳到对应的页面，用页面加名称的形式显示不同的内容，不需要生成 4 个页面；
3）每个名词的解释都必须足够清晰；
```

到这里，小程序的全部功能就实现了，但还有一些细节需要打磨，比如样式调整、Bug修复。这就要进入第四步了。

#### **4）为什么不用Cursor来优化UI**

UI优化的要求不用太高，毕竟咱们也不是专业UI设计师，把所有页面交给Deepseek优化就足够了。

那为什么不让Cursor优化UI呢？

前面已经提到过，Cursor不太擅长设计小程序界面，它能处理上下边界，但左右边界总把控不好。而且对于刚注册的新手来说，用Deepseek还能节省Cursor的使用次数。

所以我的建议是：用Deepseek优化UI。虽然它不是专业UI工具，但针对这种小程序已经完全够用了。

##### 1、用Deepseek优化UI界面

操作非常简单，直接复制粘贴即可。

只需要把WXML和WXSS代码发给Deepseek，并提出要求：

1）颜色保持不变，只修改WXSS，让页面布局和尺寸符合正常规范；  
2）仔细分析WXML和WXSS的对应关系。

注意：必须发送完整的WXML和WXSS代码，并且一定要加上“只修改WXSS”这个要求。如果不加，Deepseek可能会先改WXML、再改WXSS，到时候你把代码全复制粘贴回去，项目就跑不起来了。

我的输入如下：

```
帮我优化小程序的页面。
要求：
1、只修改wxss，符合正常页面的布局和大小；
2、请仔细分析WXML和WXSS的对应关系。

这是我的WXML文件

贴你的 wxss代码
```

Deepseek生成结果后，直接复制粘贴替换即可。每个页面都可以这么操作，生成的结果直接用就行。

##### 2、报错如何解决

用Cursor开发的过程中，报错几乎是必经之路。之前我的建议是：先把报错信息和代码发给Deepseek，再把Deepseek分析的原因发给Cursor去解决。但现在我认为，如果小程序逻辑不算复杂，直接让Cursor自己解决也没问题，而且效率更高。

举个例子：为什么点击日历，老是提示“当前体重记录”？

我的输入：不需要任何代码，只需要添加页面，把pages加进去。

![](img/0c14046c947a296ea6f182ca3b1a6bc1.png)

Cursor的输出如下：

```
这是因为在日历组件的点击事件中触发了显示记录的逻辑。让我们修改一下代码，只在当天完成任务时才允许打卡，其他日期点击不做响应：
才允许打卡，其他日期点击不做响应：
// 在日历组件中修改 selectDate 方法
selectDate(e) {
  const { date } = e.currentTarget.dataset;
  if (!date) return;
  
  // 只处理当天的点击事件
  const today = this.formatDate(new Date());
  if (date === today) {
    this.checkCanSignIn(date);
  }
}

// 检查是否可以打卡
checkCanSignIn(date) {
  // 获取当天健康计划完成情况
  const planKey = `plan_${date}`;
  const todayPlan = wx.getStorageSync(planKey) || [];
  
  // 检查是否所有任务都已完成
  const allCompleted = todayPlan.length &gt; 0 &amp;&amp; todayPlan.every(item =&gt; item.completed);
  
  if (allCompleted) {
    // 如果已完成所有任务，允许打卡
    if (!this.properties.signedDays.includes(date)) {
      this.triggerEvent(&#x27;onSignIn&#x27;, { date });
    }
  } else {
    // 如果未完成所有任务，提示用户
    wx.showToast({
      title: &#x27;请先完成今日健康计划&#x27;,
      icon: &#x27;none&#x27;
    });
  }
}
同时，修改首页的相关代码：
// 删除或修改 onSelectDate 方法
onSelectDate(e) {
  // 不需要显示记录的逻辑，可以删除这个方法
  // 或者只在特定情况下显示
  console.log(&#x27;日期选择:&#x27;, e.detail.date);
}

// 保留打卡相关的方法
onSignIn(e) {
  const { date } = e.detail;
  const planKey = `plan_${date}`;
  const todayPlan = wx.getStorageSync(planKey) || [];
  
  const allCompleted = todayPlan.length &gt; 0 &amp;&amp; todayPlan.every(item =&gt; item.completed);
  
  if (allCompleted) {
    const signedDays = [...this.data.signedDays];
    if (!signedDays.includes(date)) {
      signedDays.push(date);
      this.setData({ signedDays });
      wx.setStorageSync(&#x27;signedDays&#x27;, signedDays);
      
      wx.showToast({
        title: &#x27;打卡成功&#x27;,
        icon: &#x27;success&#x27;
      });
    }
  } else {
    wx.showToast({
      title: &#x27;请先完成今日健康计划&#x27;,
      icon: &#x27;none&#x27;
    });
  }
}
这样修改后：
只有点击当天的日期才会触发打卡检查
其他日期点击不会有任何响应
保留了打卡成功的提示
移除了显示历史记录的弹窗

这样的交互逻辑会更加清晰和合理。
```

把Cursor生成的修改代码全部应用即可。

只有走到这一步，整个小程序才算是真正完工。

### 二、小程序接入AI功能的完整流程

只有企业类型的🛰️小程序才能接入AI功能，个人类型的小程序暂时不支持。

1、进入火山引擎官网  
https://www.volcengine.com/

2、搜索“火山方舟”

![](img/b2f71ff3325b3c3d0fbde4fd23057f68.png)

3、点击“API接入”

![](img/61c40c4839f3e8671c688349ee615d26.png)

4、选择你想接入的大模型，点击“我已完成调试”

![](img/b292761c011957d754bb16db4598f7f9.png)

5、生成的代码就是可以直接使用的接口

![](img/d08079d1d69cc15b0ecf479c072f62eb.png)

6、接口测试：先用Cursor生成一个静态网页，检查能否正常调通。

提示词如下：

```
curl https://ark.cn-beijing.volces.com/api/v3/chat/completions \
  -H &quot;Content-Type: application/json&quot; \
  -H &quot;Authorization: 替换成你的key&quot; \
  -d &#x27;{
    &quot;model&quot;: &quot;deepseek-v3-250324&quot;,
    &quot;messages&quot;: [
      {&quot;role&quot;: &quot;system&quot;,&quot;content&quot;: &quot;你是人工智能助手.&quot;},
      {&quot;role&quot;: &quot;user&quot;,&quot;content&quot;: &quot;用户输入的问题&quot;}
    ]
  }&#x27;

帮我在 health-plan.wxml 末尾，调用上述接口，用户输入的内容替换 content 字段“用户输入的问题”
```

7、打开Cursor生成的静态网页，输入问题测试，发现可以正常使用，接口没问题！

![](img/776192a09b90ecfafd14c5834d965351.png)

8、用Cursor在小程序里调用该接口，注意描述要具体到小程序的子页面。

health-plan.wxml是我要加入AI功能的页面，提示词如下：

```
curl https://ark.cn-beijing.volces.com/api/v3/chat/completions \
  -H &quot;Content-Type: application/json&quot; \
  -H &quot;Authorization: 替换成你的key&quot; \
  -d &#x27;{
    &quot;model&quot;: &quot;deepseek-v3-250324&quot;,
    &quot;messages&quot;: [
      {&quot;role&quot;: &quot;system&quot;,&quot;content&quot;: &quot;你是人工智能助手.&quot;},
      {&quot;role&quot;: &quot;user&quot;,&quot;content&quot;: &quot;用户输入的问题&quot;}
    ]
  }&#x27;

帮我在 health-plan.wxml 末尾，调用上述接口，用户输入的内容替换content 字段“用户输入的问题”
```

9、接入后，如果🛰️开发者工具没有任何反应，需要临时关闭域名检查。

操作方法：点击开发者工具右上角的“详情”，在本地设置里勾选“不校验合法域名”、“web-view（业务域名）”、“TLS版本”以及“HTTPS证书”。

![](img/ff483b5078241e639d42482deaf2b7ae.png)

10、做完上述设置后，🛰️开发者工具编译预览效果如下：

![](img/6e9bfbee4544532e6b2e549ae5900a8f.png)

测试发现，AI回复的内容是Markdown格式，直接渲染出来样子有点丑。

![](img/3ca35626f969ba808144d99d94191817.png)

让Cursor重新优化一下，大家可以参考我的提示词：

```
当用户输入健康问题后，系统会将问题嵌入到提示词中。
并要求 AI 以营养专家的身份回答，同时返回 HTML+CSS 格式的卡片。
返回的 HTML 内容会通过 rich-text 组件展示出来。
```

优化之后，页面样式就正常了。

![](img/bd2b0c308b85aeae81cfc10e6a0e58f6.png)

这里再提供一个更好的提示词，让最终渲染出来的页面看起来更好看：

```
你是一名资深的营养专家，用户的问题是【BMI过高，经常熬夜】，请你进行认真解答，包括问题分析、解决方案、后续建议等。并帮我生成美观且响应式的HTML+CSS代码

## 技术要求
- 请使用HTML、TailwindCSS和少量必要的JavaScript
- 引用Tailwind CSS（v3.0+）通过CDN
- 页面需完全响应式，在移动设备和桌面端都能良好显示

## 图片资源
- 请使用https://picsum.photos/1920/1080?random=1作为图片展示填充
- 每个图片链接使用不同随机参数，保证图片不同

## 图标要求
- 使用Font Awesome或Material Icons等专业图标库 (通过CDN引用)
- 避免使用emoji作为图标替代品

## 设计风格
- 采用圆角布局
- 主题色调使用莫兰迪色系，避免强烈的视觉刺激，淡雅高级
- 增加留白、毛玻璃、半透明设计元素
```

11、发布上线带 AI 能力的🛰️应用，类目栏必须填“深度合成”，这步是硬性规定。

![](img/4ff87b3816420d0cfaddcc7f84895388.png)

12、具体服务方向锁定“深度合成 - AI 问答 2.2”。

![](img/a55c8ec30f0a100b0878481ba9d38438.png)

13、接下来回到火山引擎后台，把资质材料和订单合同都下载下来。注意，火山引擎的企业认证主体，要和你的🛰️应用主体完全一致。

![](img/84cdcd8d4cb6ec3e650270fd37683b8d.png)

14、共需要导出两份文档：

![](img/abbd9e5b1d2e6cd0d1deab6a2a9d2910.png)

一份来自合同管理的资质证明，

![](img/01e55c70b45d3eec7755dfab9d08825e.png)

另一份是订单合同。
这两份导出来全是 PDF，你得自己把它们拼成长条图片，因为审核端只认图片格式。另外，订单合同里的盖章必须是真的，公章或鲜章都要实际盖上，只是电子扫描是不行的，审核过不去。

![](img/2d12fd859dd2165cf9852d6cc2f74171.png)

16、正式版上线前，进入🛰️应用管理后台，走“开发 → 开发设置 → 服务器域名”路径，在 request 合法域名栏里，填入 Cursor 生成的接口地址。

![](img/5783baa183c32f6f4aefc6de2df0a24b.png)

至此，整个接入流程就全部跑通了。

### 收语：

熬夜开完这版本，我最深的感受是：行动是治愈焦虑的最好办法。
代码还很稚嫩，但态度十足真诚——大概这就是开发者最动人的表白。