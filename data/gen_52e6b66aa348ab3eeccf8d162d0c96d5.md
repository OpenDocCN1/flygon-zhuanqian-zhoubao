# AI智能体实战12 | Coze工作流+剪映小助手，0成本出片

> 作者：一臻

> 发布时间：2025-07-01 02:38:11

> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/5125484242284514

> 你好呀，我是一臻 😄 咱们一起把AI智能体真正跑起来，边做边成长。

*这篇内容会讲清楚：跑Coze视频工作流离不开的剪映插件是什么、剪映小助手该怎么上手，以及最后如何借剪映把草稿变成能直接发布的成片。*

*把这套流程摸透，火柴人那一类爆款视频的做法基本就吃透了——照着自己想法改，怎么玩都行。*

先看看成品长什么样👇

[PRE0]

# 一、主流程

[PRE1]

整体拆成三块：

**1.** Coze工作流

负责把文案、画面、声音依次产出，再由代码环节整理参数（图片、音频、字幕等变量交给下游插件用），最后靠剪映插件吐出一份剪映草稿json。

**2.** 剪映小助手

官方地址在此 🔗 [https://www.51aigc.cc/#/home?user\_id=301206](https://www.51aigc.cc/#/home?user_id=301206)

它负责把草稿落地，并让落点与剪映的草稿目录对上。

**3.** 剪映

用客户端把上面产出的视频调出来，想再修一修就直接剪，赶时间就导出拿去用。

# 二、让Coze交出剪映草稿

下面拿一组简单的动漫插画做示范，一步步拆开看。

**完整工作流长这样**：

[PRE2]

## 2.1 开始节点

这个节点用来喂测试文案，把下面几行直接贴进去就行（想省事的话，前面串一个大模型节点自动生成也可以）：

\[

"有人放烟花",

"有人吹晚风",

"借一缕..."

\]

[PRE3]

## 2.2 循环节点

这里有三个地方要留意：

1\. 循环类型：挑\[使用数组循环\]

2\. 循环数组：把开始节点的变量接进来

3\. 输出：取**循环体里图像节点**的**data**（循环体得先按后文搭好）

[PRE4]

节点建好之后，别急着往下走，先把它肚子里面的循环体填满——新建一个**图像生成节点**：

[PRE5]

四处配置：

1\. 模型：通用-Pro

2\. 比例：9:16，也就是平时刷到的竖屏

3\. 输入：绑定循环体的input

4\. 提示词：

校园里一位男生和一位女生青涩地牵着手正迎面走来，头顶写着“{{var\_input}}”的文字内容，整体画面色彩柔和温暖、线条简洁流畅，温馨可爱且治愈的卡通漫画风格。

## 2.3 代码节点

视频要用的参数都在这里收拾干净，图片的、音频的都在内。

1\. 输入：接循环节点的结果

2\. 输出：

1.  a. imgs：**图像节点**产出的图片变量

2.  b. audio\_infos：声音变量（本例直接借用网友传好的oss文件）

3\. 代码：

async function main({ params }: Args): Promise<Output> {

// 准备返回结构

const imgList = params.imageList || \[\];

const imgs = \[\];

// 逐张排时间轴，算好每张的间隔

let imgStart = 0;

for (const element of imgList) {

const start = imgStart;

const end = imgStart + 3000000; // 单张3秒

imgs.push({

image\_url: element,

width: 576,

height: 1024,

start: start,

end: end,

transition: "翻页",

transition\_duration: 1000000 // 转场1秒

});

imgStart = end;

}

// 音频时长跟图片总时长对齐

const totalDuration = imgList.length \* 3000000;

const audio = \[

{

audio\_url: "https://codel-agent.oss-cn-shanghai.aliyuncs.com/zhlyy.mp3",

duration: totalDuration,

start: 0,

end: totalDuration

}

\];

// 序列化成字符串返回

const ret = {

imgs: JSON.stringify(imgs),

audio\_infos: JSON.stringify(audio) 

};

return ret;

}

[PRE6]

## 2.4 剪映插件节点

[PRE7]

### 2.4.1 剪映草稿节点

**create\_draft插件节点**先把空草稿搭起来，后面画面、声音、字幕都往它身上挂：

[PRE8]

### 2.4.2 剪映图像节点

**add\_images插件节点**把图像节点画出来的图塞进去：

[PRE9]

### 2.4.3 剪映音频节点

**add\_audios插件节点**接住上游递来的声音：

[PRE10]

### 2.4.4 剪映草稿保存节点

**save\_draft插件节点**把草稿真正写到磁盘上：

[PRE11]

## 2.5 结束节点

把**save\_draft节点的draft\_url**抛出去就完事：

[PRE12]

# 三、剪映小助手怎么装、怎么配

## 3.1 装小助手

浏览器里打开[剪映小助手](https://www.51aigc.cc/#/home?user_id=301206)，页面上下载按钮点一下：

[PRE13]

## 3.2 把草稿路径对齐

### 3.2.1 小助手这边

1\. 小助手下载完

2\. 微信扫码登进去

3\. 进个人中心

4\. 剪映路径设置 -> 设置路径

[PRE14]

### 3.2.2 剪映那边

1\. 剪映客户端先装上

2\. 右上角齿轮点开

3\. 走全局设置

4\. 把\[草稿位置\]改成和小助手一致的那个目录

⚠️两边目录一致以后，小助手一生成完视频文件，剪映的\[草稿\]里就会自动冒出来

[PRE15]

# 四、剪映收尾出片

1\. 把Coze工作流吐出来的json复制进剪映小助手：[https://ts.fyshark.com/#/cozeToJianyin?drafId=https://video-snot-12220.oss-cn-shanghai.aliyuncs.com/draft/84fec893-7579-4c11-9816-b3bcaa43f050.json](https://ts.fyshark.com/#/cozeToJianyin?drafId=https://video-snot-12220.oss-cn-shanghai.aliyuncs.com/draft/84fec893-7579-4c11-9816-b3bcaa43f050.json)

2\. 在小助手里点\[创建剪映草稿\]

3\. 草稿出来之后，剪映打开就能接着编

**教程到这就全部交给你们了，抓紧上手试试 😁**