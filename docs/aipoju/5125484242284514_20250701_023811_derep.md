# 实战12｜Coze＋剪映小助手，0元出片

> 文/一臻

> 2025-07-01 02:38:11

> 链接：https://wx.zsxq.com/dweb2/index/topic_detail/5125484242284514

> 你好，阿臻在这 😄 一起把AI项目真正跑起来，边实践边成长。

*这篇内容会讲清楚：做视频链路里需要的剪辑插件、剪映小助手的上手方式，以及怎样借助剪辑端把草稿转成能对外发布的成片。*

*把这套方法吃透，线条动画类热门短片的核心做法就能掌握，之后按自己的创意改编也没问题。*

先看成品👇

![](img/d3fb0ee63075fc75f1dcb9249f290cc2.png)

# 一、整体链路

![](img/dc00acdd9ff3fecedc78bd58f01acd84.png)

整张图可拆成三块：

**1. Coze链路**

负责产出文案、画面、声音，并由处理环节整理参数（图片、声音、字幕等交给下游插件），最后通过剪辑插件生成工程json。

**2. 剪映小助手**

下载入口 🔗 [https://www.51aigc.cc/#/home?user\_id=301206](https://www.51aigc.cc/#/home?user_id=301206)

它的作用是把工程落地，并让保存位置与剪辑端保持一致。

**3. 剪辑端**

通过桌面端打开生成的工程，既能继续修改，也能直接导出使用。

# 二、Coze产出剪辑工程

下面用一个简易动漫插画案例来拆解。

**完整链路如下**：

![](img/9e07bf27515bfabfa1e385ef7f348ff8.png)

## 2.1 输入环节

这里用来放测试文案，直接粘贴下面三行即可；若想更省事，前面也可接一个生成式模型自动写内容。

\[

"有人看海",

"有人听雨",

"借一段..."

\]

![](img/9ef8a9f744c8c498d8f4340e7c0ab9e3.png)

## 2.2 循环环节

配置重点有三个：

1. 类型：选择数组遍历

2. 数据源：接入输入环节的变量

3. 结果：取循环体内部画面生成环节的data（需先按后文完成内部配置）

![](img/ad1fa7451a64d20df32c3cfbda3740d2.png)

建好之后，先补全内部循环体：新增一个画面生成环节。

![](img/5cf9250ed08b6d1df209f98a2badff78.png)

需要配置四处：

1. 模型：通用-Pro

2. 画幅：竖屏9:16

3. 输入：绑定循环体的input

4. 提示词：

校园场景里，少男少女羞涩地牵手迎面走来，上方浮现“{{var\_input}}”；整体暖色调，线条清爽，呈现可爱治愈的卡通漫画感。

## 2.3 参数处理环节

该环节用于整理成片所需参数，包括图片和声音。

1. 输入：循环环节的结果

2. 输出：

1.  a. imgs：画面生成环节产出的图片变量

2.  b. audio\_infos：声音变量（本案例直接使用公开oss音频）

3. 代码：

async function main({ params }: Args): Promise<Output> {

  const pictureList = params.imageList ?? [];

  const pictureItems = [];

  let cursor = 0;

  for (const url of pictureList) {

    const begin = cursor;

    const finish = cursor + 3000000; // 每张停留3秒

    pictureItems.push({

      image\_url: url,

      width: 576,

      height: 1024,

      start: begin,

      end: finish,

      transition: "翻页",

      transition\_duration: 1000000 // 转场1秒

    });

    cursor = finish;

  }

  const wholeDuration = pictureList.length * 3000000;

  const soundItems = [{

    audio\_url: "https://codel-agent.oss-cn-shanghai.aliyuncs.com/zhlyy.mp3",

    duration: wholeDuration,

    start: 0,

    end: wholeDuration

  }];

  return {

    imgs: JSON.stringify(pictureItems),

    audio\_infos: JSON.stringify(soundItems)

  };

}

![](img/1c7b5f0d056412174d620f39d5e7bbbc.png)

## 2.4 剪辑插件环节

![](img/e9392b932211a0bcb9cd5049a0fb682e.png)

### 2.4.1 新建工程

**create\_draft插件**先建立空工程，用来承载后续图片、声音和字幕：

![](img/c314df9e139c70b6adfb4efd8b459e13.png)

### 2.4.2 写入图片

**add\_images插件**把画面生成环节得到的图片写入工程：

![](img/9ddb70fa4df3bc2e9eca1d424d4b57f4.png)

### 2.4.3 写入声音

**add\_audios插件**接收上游传入的声音内容：

![](img/12a8844002aeda7a35d202239972b67a.png)

### 2.4.4 保存工程

**save\_draft插件**输出最终保存的工程文件：

![](img/5a62a3bb9f6d73b0879e6452058e4b0a.png)

## 2.5 输出环节

直接返回**save\_draft环节的draft\_url**：

![](img/7cfeb236ece337710659dd54436ceea5.png)

# 三、剪映小助手安装与路径配置

## 3.1 获取剪映小助手

在网页端打开[剪映小助手](https://www.51aigc.cc/#/home?user_id=301206)，点击下载：

![](img/d4f60f2d94af3a0821435d95a3cf8ad8.png)

## 3.2 对齐草稿目录

### 3.2.1 小助手侧

1. 下载结束后


3. 进入账户页

4. 找到剪映路径设置，指定目录

![](img/4743ea1b70848e2c700a78ffc7ebbf9b.png)

### 3.2.2 剪辑端侧

1. 先安装桌面端

2. 点开顶部设置

3. 选择总体设置

4. 将\[草稿位置\]设为与小助手相同

⚠️两侧目录统一后，小助手生成视频文件，剪辑端的\[草稿\]里便会自动现身

![](img/2e34f656742f9aba8746ef4a947e9362.png)

# 四、剪辑端完成成片

1. 把Coze链路输出的json粘贴到剪映小助手：[https://ts.fyshark.com/#/cozeToJianyin?drafId=https://video-snot-12220.oss-cn-shanghai.aliyuncs.com/draft/84fec893-7579-4c11-9816-b3bcaa43f050.json](https://ts.fyshark.com/#/cozeToJianyin?drafId=https://video-snot-12220.oss-cn-shanghai.aliyuncs.com/draft/84fec893-7579-4c11-9816-b3bcaa43f050.json)

2. 在小助手中点击\[创建剪映草稿\]

3. 工程生成后，打开剪映继续编辑或导出

![](img/7f9c0303ef0f9f7c4db7c909dfbccfc7.png)

**教程就交到这里，赶紧去试试 😁**