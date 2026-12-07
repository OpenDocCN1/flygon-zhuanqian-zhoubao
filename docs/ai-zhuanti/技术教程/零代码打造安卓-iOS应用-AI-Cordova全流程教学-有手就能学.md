# 零代码打造安卓/iOS应用？AI+Cordova全流程教学，有手就能学

你现在看到的这款 App，正是我用 AI 全自动生成的，完全没手写过一句代码。究竟是怎么做到的？我给你慢慢拆解。

![](img/341bdd653e325a0741573c8b7d6fcb19.png)

我是程序员鱼皮。如今 AI 的火爆程度不用多说，用它做网站已经变得稀松平常，但要想纯靠 AI 开发出能在手机上跑的 App，网上的系统教程还真没几篇。所以我就来补这个空缺。以下是保姆级实操，几分钟带你走通全流程。
⭐️ 视频版指路：[https://bilibili.com/video/BV17HMcziEye](https://bilibili.com/video/BV17HMcziEye/)

今天的主角，是 `Cordova`。

## 一、Cordova 是个啥？

Apache Cordova 是一个开源的移动应用开发框架，它的核心思想是：让你用 HTML、CSS、JavaScript 这些 Web 技术，直接构建 **跨平台** 的移动应用。Cordova 会把 Web 代码装进一个本地壳里，这样一来，开发者写一套代码，就能同时发布到 Android、iOS、Windows 等平台。

它主要由下面几个核心组件构成，感兴趣可以深入了解一下：

![](img/64596120071b93db65a7f7a54d633684.png)
![](img/058cc6d9e77fb5a3712194191f8f5d89.png)

简单总结，我们要开发 App，只需把网站文件交给 Cordova，再按需装些插件、调调配置，接着用它的构建工具把 Web 应用打成原生安装包（比如 APK）就完事了。整个过程基本不需要你亲自写代码。

听起来是不是特别轻松？但现实是，想要真正用 Cordova 干活，你得先在电脑上把环境工具装齐，而安装 Android 和 iOS 相关环境的难度，只能用 **地狱级** 来形容。

自己慢慢折腾的话，少说也得耗上几天，踩不完的坑，网上的解决办法也是东一个西一个。正因如此，我才专门做了这份教程，坑我都替你填平了，只为让你 **用最少的时间配好环境，再顺利用 AI + Cordova 造出 App**。开始之前别忘了 **点赞收藏加关注**，你看我这所剩无几的头发，实在经不起折腾啦！

![](img/f127eba6f3bb0cf50ffc0b9df485e5ec.png)

## 二、环境配置

### 装好 Cordova

第一步，先把 Cordova 装上。Cordova 要跑起来，先得有 Node.js 和 NPM 这两个前端基础工具，前往 [Node.js 官网](https://nodejs.org/zh-cn) 下载安装包，NPM 会跟着一块装好。

![](img/93fd8090072088bb532480dfdc7c3d53.png)

可以把 NPM 理解成一个帮你安装各种命令行小工具的应用商店。装好后，打开终端，运行下面的命令就能全局安装 Cordova：

npm install -g cordova

Cordova 能把网站打包成 Android、iOS 移动应用，也能打包成 Electron 桌面应用。下面我选最考验人的 **Android 环境** 来演示。接下来每一步操作本身都不复杂，但每个细节都得留意，稍不留神就会报错。

### 配置 Android 环境

由于我们刚装的是最新版 Cordova，最好先阅读[最新官方文档](https://cordova.apache.org/docs/en/dev/guide/platforms/android/index.html)，确认要装的依赖版本。我用到的关键依赖有这些：

![](img/d511feb9647cf4306d1f19a3dda5d63b.png)

其中最重要的三个是：

1. Java 17
2. Gradle 8.13
3. Android API 级别 ≥ 24

接下来逐个安装。

#### 1、安装 Java

Java 一定得是 17 版本，可以直接用现成的 [Windows 安装包](https://www.azul.com/downloads/?version=java-17-lts&os=windows&package=jdk#zulu)：

![](img/bff2a09561af52e68d241658e0c870b5.png)

安装过程中，记得勾选 **自动配置环境变量**（包括 Path 和 JAVA_HOME），这样省得手动去配：

![](img/13689e40e4d035605d7762ba461bd468.png)

等它装完，打开终端跑一下 `java -version`，看到版本信息输出就说明成功了：

![](img/9dbc726817a4f287eaf0f8cdf7524ef7.png)

要是执行后提示找不到命令，那基本就是 Path 环境变量没配好。

![](img/6d2f6c57fd9033b9526f8a8092ea94e3.png)

#### 2、安装 Gradle

按前面说的版本，我们要装的是 Gradle 8.13。去[官网](https://gradle.org/releases/)下载二进制压缩包：

![](img/2904c32679c1c2eaf310f4d1a9daf86f.png)

解压之后，把文件夹放到一个 **不含中文字符的路径** 下，然后再配置环境变量，需要加 Path 和 GRADLE_HOME 两项：

![](img/28fd2522093a746a46a6259e9d9597f6.png)
![](img/889ad222f06b852bd60cef0c6959c75b.png)

一切就绪后，在终端执行 `gradle -v`，能显示版本号就是正常：

![](img/6f10369b733ef71f323dfc6f784b6405.png)

如果报“无法识别”，大概率是 Path 没配对。

#### 3、安装 Android

最省心的方式，就是直接安装 [Android Studio](https://developer.android.com/studio?hl=zh-cn)，它会顺带帮你装好 Android SDK 和运行环境。

去官网下载 Android Studio，运行安装程序，一路点“下一步”就行：

![](img/72f57a7de8dec7c1c38eac61f7c0d83b.png)

首次启动时，它会提示你安装 Android SDK：

![](img/42ef8834d91dee4cfeb9436ceb0e76b1.png)

记得别把 SDK 组件放到带中文的目录里，好在安装界面也会限制，不然又得坑一群人：

![](img/91da3334d5091e55dbafcec0f4335741.png)

接下来基本就是无脑“下一步”，Android 开发常用工具和模拟器都会自动安排上：

![](img/1cb7a49a46ec4f7fcbec50ddab29ea8c.png)

这一环节可能要多等一会儿，部分地区还得借助一些“网络魔法”，懂的都懂：

![](img/37e652300461e29ed9ef54e836dd9eec.png)
![](img/38200d63d39e418c529cbeb169c90ecb.png)

等 SDK 装好了，接下来设置环境变量 ANDROID_HOME：

![](img/08b2ab63eef10f9b02523b624c534613.png)

再把 platform-tools 也加到 Path 里，里面有各种命令行工具：

![](img/7f8f666ecdcea3ee35663e7639dc015a.png)

配置完成后，重新打开 Android Studio，进入右上角的 SDK Manager，根据 Cordova 的版本要求，安装对应 API Level 的 SDK。像我这里就装了 34 和 35：

![](img/6537a8b1849769ff092afdb9144c7568.png)

这一步同样可能会比较久，耐心等它跑完：

![](img/a8d78ee1ecad8a851b8d4a50d8073747.png)

装好 SDK 之后，再到 SDK Tools 选项卡里，安装 Command-line Tools 命令行工具，以后在电脑上跑 APK 包可能会用到：

![](img/025883c0e222249cc51a059756cf2eed.png)

同样，也需要把 Command-line Tools 加进 Path，路径是 `%ANDROID_HOME%\cmdline-tools\latest\bin`。这样一些常用工具如 apkanalyzer 就能直接在终端里调用了：

![](img/d48409c4d804adc8fd82079b229c3465.png)

#### 4、安装 Android 模拟器

接下来要在电脑上装个安卓手机模拟器，调试起来会方便很多。

打开 Android Studio 的设备管理器，点“新建设备”：

![](img/1827d5076289b8079a2180b3a74014aa.png)

挑一个机型，建议选 API 等级高一点的，我这里选的是 Pixel 7：

![](img/762dd367428921c4a34767de9f40730a.png)

按提示安装推荐的系统镜像：

![](img/2ca7f44bd8fe0df1d978b3f6fdedfa45.png)

等它下载完成后，设备就创建好了，直接点运行：

![](img/d2f8fc34f9ce80588c02335930a64eef.png)

结果，翻车了！

![](img/be0649a778b0c443f2fb4ccaf2ebb906.png)

如果你也遇到这种报错，可以进入 Android 模拟器所在目录，在终端里手动启动虚拟设备，这样能看到更详细的报错日志，方便排查：

![](img/5baf4bb39b5c960788816af80d825f4a.png)

比如我这个，原因就很明显：路径里有中文！哎，当初一时大意，给用户名起了个中文名……

![](img/7d7f1b444976f7c226a8983d3087f937.png)

解决办法也简单：手动建一个不含中文的 avd 目录，再把它配置成环境变量 ANDROID_SDK_HOME：

![](img/16d6beb0a00e33b060afb681a09a3ca5.png)

然后重新用 Android Studio 创建设备并运行，这次就成功了。恭喜你，白捡一部手机！

![](img/481c28a81a22961b95675e5fe3a8594f.png)

到这里，环境总算是搞定了。接下来进入正题：用 AI + Cordova 开发 App。

## 三、AI + Cordova 实战

### 创建项目

打开终端，进到你准备放项目的目录，先执行 `cordova create` 命令来新建项目：

cordova create <你的项目英文名称>

第一次创建时可能会有一些提示：

![](img/4d8000226249b5fd08da49167be285a0.png)

### 生成代码

这里有两条路子：

1. 先创建 Cordova 项目，然后在项目里让 AI 写代码。告诉 AI 你要做一个兼容 Cordova APP 的网站，直接让 AI 生成对应代码。这样最大的好处是：生成的代码能 **借助 Cordova 插件调用系统原生能力**，比如调起摄像头拍照。

2. 先在 Cordova 项目外单独让 AI 生成一个网站项目，AI 不会管你之后要不要转成 APP，然后把生成好的网站挪到 Cordova 项目中。好处是这样的代码更容易直接跑起来，而且 **当你手里已有现成网站项目时特别适用**。

下面我两种方式都演示一遍。先说第一种，让 AI 生成一个「表情包生成器」的 Cordova APP。

用 Cursor 打开刚建好的 Cordova 项目目录，把下面这段提示词发给 AI（提示词里要带上 Cordova 和 **兼容性** 关键词）：

请帮我开发一个【移动端表情包生成器】Web APP，使用纯前端技术 + Cordova 实现。如果需要，你可以通过 Cordova 调用系统原生功能。请生成完整的项目代码，确保功能完整可用，而且所有功能都需要同时兼容网页端和移动设备。 ## 📋 功能需求 ### 1. 图片获取 - 支持摄像头拍照 - 支持从本地选择图片文件 - 自动缩放图片到合适尺寸 ### 2. 表情包模板 - 提供8-10个常用表情包模板（惊呆了、无语、赞、点赞、emo了等） - 网格布局展示模板，点击选择应用 ### 3. 文字编辑 - 输入自定义文字内容 - 调整字体大小（20px-50px） - 选择文字颜色（白色、黑色、红色等基础色彩） - 添加文字描边效果 - 拖拽移动文字位置 ### 4. 贴纸功能 - 提供常用emoji表情贴纸（😂🤣😭😍🤔等5-10个） - 提供简单装饰贴纸（星星、爱心、箭头等） - 支持拖拽移动和简单缩放 ### 5. 保存功能 - 将编辑后的表情包导出为图片 - 支持下载保存到本地 ## 🎨 界面要求 - 移动端优先：适配手机屏幕，大按钮设计 - 页面布局： - 主页：拍照按钮、选择图片按钮 - 编辑页：顶部工具栏 + 中央画布 + 底部功能区 - 操作简单：实时预览效果，一键保存 ## 📱 操作流程 1. 拍照或选择图片 2. 选择表情包模板 3. 编辑文字内容和样式 4. 添加emoji或装饰贴纸 5. 预览效果并保存图片

AI 生成的网站代码放在 `www` 目录下。等它写完后，可能会自动把打包和运行命令告诉你。先别急着执行，因为生成的代码不保证第一次就能跑，我们得先在网页端做调试：

![](img/a3e6c961f4fd3b3626820fe7bae27a7f.png)

### 网页预览

最简单的方法，直接双击生成的 `www/index.html` 文件查看效果。不过更推荐用 cordova 命令来添加平台并运行。

先加浏览器平台：

cordova platform add browser

执行命令时如果遇到报错，直接把错误丢给 AI 即可。比如我就碰到了执行权限不够的报错：

![](img/910fcc0be441d279f78e9018551eecbe.png)

解决办法是执行下面这条命令，调整 PowerShell 的执行策略：

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

平台添加成功后，再用 `cordova run` 启动它：

cordova run browser

然后就能在浏览器里看到运行效果了。要注意的是，Cordova Browser 平台比较特殊，这么跑出来的页面效果，可能和双击 HTML 文件或本地起服务器看的不太一样：

![](img/b803374d9a72adac59db2e47a266162f.png)

除了上面的命令，如果还想快速调试多个不同平台，也可以执行：

cordova serve --port 8000

在一个地址下统一预览各平台效果：

![](img/3c035a2e6bf327b25bf43e25c821cb4d.png)

### 添加安卓平台

接下来用类似的命令加上安卓平台：

cordova platform add android

如图，添加成功了。注意要 **确认输出的 Target SDK 和 Compile SDK 版本一致**：

![](img/d4515612c2ca400d37e7f7d37bb02e4b.png)

如果不一致，App 运行可能会出问题。这时候可以改 `config.xml` 里的 targetSdkVersion 来对齐版本：

![](img/a46b4a0472c5e16babdd09cb9063b649.png)

### 添加插件

我的项目要调摄像头，所以得加个对应插件，执行：

cordova plugin add cordova-plugin-camera

插件装好了：

![](img/1fe98a54e0aaf240c173bda06add2f90.png)

### 打包运行安卓 App

#### 打包

插件到位后，运行 `cordova build` 就能打出 Android 的 apk 包：

cordova build android

看到这个界面就是打包成功了：

![](img/083c720283c0570027dfa051f629535c.png)

拿到 apk 文件后，有 2 种运行方式：

#### 装到手机运行

把 apk 文件发到手机，直接安装运行就行：

![](img/201499c455a1a40d4b3f24ea6728f901.png)
![](img/bfb170f42dc03293c51d9aab495a9164.png)
![](img/19bfe4fa8986a6a8e8647a1d1d79e5ef.png)

运行效果长这样：

#### 用电脑运行

先打开 Android Studio，启动安卓虚拟设备，然后执行：

cordova run android

这样就会把 apk 自动装到模拟器里并跑起来，效果如下：

![](img/5501ffccce1ab42daae2f6a7d5fa4f29.png)

### 常见报错

常见报错及解决办法，各位可以优先参考 AI 给的提示，或者把报错截图发到评论区找我。

打包一个 APP，永远像开盲盒。你永远不知道下一步会不会“咔”一下，报个错，卡住整个进程。

比如缺个文件、少个插件，或者依赖装到一半突然断网……各种你能想到和想不到的问题都可能冒出来。遇到这种情况，我的经验是：别硬啃，直接把报错信息甩给 AI，让它帮你排查，往往 10 分钟内就能找到解决方法。

下面就来聊聊，我在实际操作中踩过的一些坑，也给你提个醒。

### 一、打包时最容易踩的坑

**1、丢失文件**

有一次我打包项目时，系统提示说少了图标文件，找了一圈没找到。让 AI 帮我生成一个，倒是挺快的：

![](img/9d43415840f964b0eec0d0c121da6bef.png)

更省事的办法也有，直接把配置文件中关于图标的引用删掉，不引用了，也能跑起来：

![](img/6b24aa9298bdad861ced40675ff125b8.png)

![](img/1640b07e838db42397db31b762943df1.png)

**2、缺少环境变量**

如果环境配置不够顺滑，很可能会遇到下面这种报错。不用慌，照着报错提示去补配对应的环境变量就行：

![](img/6b2cc610acfb1cfc8d8fc5d8394cdff0.png)

**3、命令执行失败**

比如我执行 `cordova run` 的时候，直接跳出来一句“命令执行失败”。后来排查发现，是命令行工具没有加进环境变量的 Path 里。补上配置，再试一次，就好了：

![](img/fe8bc8cc88a77329089657b787a87f5a.png)

**4、Gradle 一直装不上**

明明下载了 Gradle，Cordova 还是要自己去装，而且由于网络原因可能一直下不成功：

![](img/b31d01826efbb9280bee26f3facf6b11.png)

这时候可以设置环境变量 `CORDOVA_ANDROID_GRADLE_DISTRIBUTION_URL`，让它去读取本地已有的 Gradle 压缩包路径，用本地文件替代在线下载：

![](img/407701561790864558670171cf66ba29.png)

如果配置完之后再跑打包命令，还是继续报错的话，建议把项目里的 `platforms/android/.gradle` 缓存文件删掉，清干净之后重试一次，很多时候问题就解决了。

## 二、已有网站项目如何打包成 APP？

前面咱们说的是用 AI 从零生成一个 Cordova 项目，那如果你手里已经有一个做好的网站，能不能也打包成 APP？当然可以，过程还特别顺。

比如，我这儿有个消消乐网页小游戏，想把它变成手机上能直接打开的 APP，操作大概是这样：

1）先创建一个 Cordova 项目：

cordova create yu-game-web-app

2）再把已经做好的网页文件，复制到项目的 `www` 目录下面：

![](img/5ecfc9d03472cb4ad20c88de8db8a932.png)

3）接着添加 Android 平台支持：

cordova platform add android

4）最后进行打包，或者直接跑起来：

cordova run android

运行成功的效果真的不错，有图有真相：

![](img/e299a56a035c7f0fd3458d9cfd862348.png)

![](img/a836e318d656bee0cbfaded696e5958e.png)

## 最后

好了，本次分享就到这儿了。因为手头设备有限，iOS 这边就先不演示了。

最后多说几句心里话。Cordova 这个方案，更适合中小型网站项目，尤其是你已经有网站、想快速转为 APP 的时候，非常顺手。但如果是那种体量复杂、需要大量调用移动设备原生能力的大项目，那用 Cordova 就不太合适了，建议直接用 Flutter，开发体验和灵活性都会更好。

尤其要提醒一点，如果你没怎么写过代码，最好不要直接让 AI 去生成一个复杂的 Cordova APP，万一碰到棘手的代码问题，很可能收拾不了。但如果是整点小游戏、小工具，那问题不大，效果还挺好。

希望今天的分享对你有用。想多看些编程和 AI 实战干货的，欢迎关注鱼皮，下期见~

#AI# #教程# #APP# #交流# #学习指南# #技术# #软件开发#