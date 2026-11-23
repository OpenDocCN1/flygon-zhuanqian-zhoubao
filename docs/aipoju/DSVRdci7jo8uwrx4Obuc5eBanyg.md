# 零基础 12 天成功上架免费 iOS APP 陪伴日记

> 来源：[https://drwnsc5veu.feishu.cn/docx/DSVRdci7jo8uwrx4Obuc5eBanyg](https://drwnsc5veu.feishu.cn/docx/DSVRdci7jo8uwrx4Obuc5eBanyg)

大家好，我是小林，医学院毕业，最近和我一起干 AI 编程的 @予贝 从 0 到 1 成功上线了一款 APP，iOS 已经可以使用。

很有意思的是，予贝也不是科班出身，本科是学机械的。

下面给大家分享一下我们团队的探索心得～

按照小林哥的团队规划，我（予贝）在 AI 编程领域聚焦在 iOS 开发上。

从 3 月 5 日购买 Mac 笔记本到 3 月 17 日，仅用了 12 天时间，完成了一款陪伴类型应用的开发，并成功上架到应用商店，在 AI 编程出现之前，从未想象过能如此高效地完成这一过程。

# 一、为什么选择 iOS APP 开发

安卓上架的繁琐性集中在设备适配、政策合规和后期维护，而非苹果的严格前置审核。

安卓设备型号、屏幕尺寸、系统版本（从Android 5到最新版）差异极大，需进行多设备兼容性测试。

而且需要处理不同厂商的定制系统（如华为EMUI、小米MIUI）可能引发的功能异常。

对独立开发者来说，合规成本太高了。

## 一）iOS 介绍

iOS 开发是为苹果公司的移动设备（如 iPhone、iPad）开发应用程序的过程。开发者使用苹果提供的工具和框架，创建运行在 iOS 操作系统上的应用。

iOS 开发的主要编程语言是 **Swift** ，界面开发可以使用 SwiftUI（声明式 UI 框架）。开发工具是 Xcode，一款功能强大的集成开发环境（IDE），只能在 macOS 系统上运行。

iOS 开发生态由硬件、软件和分发渠道三部分组成：

| **组成部分** | **描述** |
| --- | --- |
| **硬件** | iPhone、iPad、Apple Watch、Apple TV 等苹果设备。 |
| **软件** | iOS 操作系统，提供丰富的框架和 API，如 SwiftUI、UIKit、Core Data 等。 |
| **分发渠道** | App Store 是唯一的官方应用分发平台，开发者通过它向全球用户发布应用。 |

## 二）iOS 开发的优势

**统一的硬件和软件环境**：苹果严格控制硬件和软件的兼容性，使得开发者能够更好地优化应用性能。

**强大的开发工具**：Xcode 提供了代码编辑、调试、界面设计、性能分析等一站式开发体验。

**丰富的文档和社区支持**：苹果官方文档详尽，社区活跃，开发者可以快速找到解决方案。

**全球分发渠道**：通过 App Store，开发者可以轻松触达全球数亿用户，并从中获得收益。

# 二、Cursor 开发 iOS APP 详解

项目灵感源自女友，她喜欢种植花卉并常拍摄照片，但照片杂乱地存储在相册中，不便查找。为此，开发了一款陪伴日记应用，主要功能及界面如下：

> • 物品管理：创建和分类珍视的物品（宠物，植物等），添加详细信息和封面图片

> • 记忆卡片：为每个物品记录相关的回忆和感受，支持多张图片和心情标记

> • 时间轴视图：按时间顺序直观展示您的所有回忆，支持按周、月、年筛选

> • 数据统计：查看物品和记忆的总览数据，分析心情分布和记录频率

> • 多媒体支持：支持添加多张图片到每个记忆，并以美观的网格方式展示

> • 分类管理：自定义创建和管理物品分类，轻松整理您的收藏

> • 心情追踪：记录每个回忆的心情状态（开心、平静、怀念、伤感、激动）

> • 搜索功能：快速查找特定物品和记忆

> • 图片查看：支持点击查看大图，浏览您珍藏的每一张照片

![](img/2dff3d90f0372d85ce9ab37e81b32bbb.png)

![](img/dfa41183419d2b86de8ef5089566972b.png)

![](img/c79f72973500a0c715a20916f8e3473f.png)

接下来我将分享如何利用 AI 编程进行 iOS 应用开发并成功上架的完整流程。

## 一）**环境准备**

### 1、**硬件准备**

###

Mac 电脑（macOS 10.15 或更高版本）

iPhone（用于测试）

### 2、**软件准备**

#### 1）Apple ID

用于登录 Xcode 和 App Store Connect

刚开始配置苹果电脑的时候都需要提前配置 Apple ID，没有可以在 https://account.apple.com/创建

点击上方菜单栏 Account 或者账户

![](img/9ad2fd650772187a77972e5766c17d7c.png)

立即创建账户：

![](img/cb2c023abbf0047c6191d43380c1201e.png)

按照提醒填写信息即可。

![](img/4d2e8dc1f59e6cfa59c70fb1da064385.png)

#### 2）Xcode 安装

Xcode 是苹果公司推出的集成开发环境（IDE），专为开发 macOS、iOS、watchOS 和 tvOS 应用程序设计，支持多种编程语言，提供强大的调试和界面设计工具。

Mac 电脑上打开 App Store，需要先登录 Apple 账号。

登录成功后，搜索 Xcode，找到后点击获取下载，下载需要一段时间，大概 3G 左右。

![](img/acab9bbeb31966922da29ac1149391bf.png)

安装完成后打开，同意 license，同意后点击下一步：

![](img/72eebe2bfc298ad704651a79d1c80068.png)

安装完成后，界面如下所示，点击 Create New Project 可以创建新项目：

![](img/50736696778deea6fe69f1532e106029.png)

接下来将重新实现一个简单的陪伴日记功能，具体功能如下：

```
物品管理：创建和分类珍视的物品（宠物，植物等），添加详细信息和封面图片
记忆卡片：为每个物品记录相关的回忆和感受，支持多张图片和心情标记，按照时间进行排序
```

## 二）创建 iOS 项目

打开 Xcode，点击 Create New Project 创建新项目，新建的项目会在右侧展示：

![](img/9a3c0be3450a1ba85aceb7f59be6885b.png)

依次选择 iOS -> App，点击 Next：

![](img/ecff4fc8b9c647184db5af8eb3f65468.png)

配置如下内容：

+   Product Name：项目名，中文，英文都可以

+   Team：需要添加账户，后续介绍

+   Organization Identifier ：行业内目前都是产品官网的倒置域名，随便写也行

+   Bundle Identifier：自动生成，Organization Identifier + Product Name

+   Interface：使用 SwiftUI

+   Language：使用 Swift

+   Testing System ：选择 None，可以不需要该目录

+   Storage：选择 None

配置完成后点击 Next，会提示选择项目存放路径，选择合适的路径存放：

![](img/f7505df587375fb4712f9e03317ec798.png)

Team 填写：点击 Add Account，使用苹果账号登录：

![](img/a49c980c72b8883cf9e86bb5905188d9.png)

登录成功后回到配置界面，重新选择 Team，会出现我们之前登录的账号，选择该账号。

配置完成后，初始化界面如下，右侧界面可以进行代码预览：

![](img/92a4164ed4ad396dec1c8523fce150ba.png)

然后选择左侧工程文件夹，依次点击 General -> TARGETS 下的 Diary，删除其他平台，只保留 iPhone，最低版本选择 15.6，尽量满足不同系统的要求。

![](img/d097a97960b3f7365388e8eff818c110.png)

接下来用 Cursor 打开之前保存的项目路径，并让 Cursor 阅读该项目，这样能让 Cursor 知道现在编写了什么内容。

![](img/27b8de8a3a4b42db90fa185ac58ff16b.png)

## 三）梳理 Cursor 能理解的需求文档

有想法后可以直接用 Cursor 进行需求梳理，提示词：

```
我想开发一个iOS app，希望能够对生活中的物品进行分类管理，并记录陪伴时间
物品管理：创建和分类珍视的物品（宠物，植物等），添加详细信息和封面图片
记忆卡片：为每个物品记录相关的回忆和感受，支持多张图片和心情标记，按照时间进行排序

# 要求
- 不要乱添加功能，数据存储不使用CoreData
- 支持最低版本为iOS15
- 不使用云开发，所有数据保存在本地
- 不对接任何云服务
- 输出保存为需求分析.md
```

####

输出完成后大概阅览一下，点击 Accept 接受：

![](img/f4fc5a74760f8cb80a3c8d7990413381.png)

## 四）系统设计

需求分析完成后进行系统设计，提示词：

```
很好，接下来进行系统设计文档的编写，主要对该程序进行阶段性开发的设计

# 要求
- 不要乱添加功能，数据存储不使用CoreData
- 支持最低版本为iOS15
- 不使用云开发，所有数据保存在本地
- 不对接任何云服务
- 不要输出代码示例
- 输出保存为系统设计.md
```

同样还是看不懂，接受即可。

![](img/6d88a32c7916388bf16110128a772dce.png)

## 五）分阶段 Cursor 编写代码

大模型由于上下文限制，一次性处理过多需求会导致后续开发混乱，问题频发。采用分治思想，将功能开发划分为多个阶段，逐步推进，这样能让开发更加愉快的进行。

### 1、一阶段开发

需求分析和系统设计完成后，开始让 Cursor 帮助我们进行代码开发，不需要太复杂提示词，按照系统设计文档开发。

![](img/efa71337029acf74214e82bce2401a6e.png)

第一阶段开发完成，完成了基础类的编写：

![](img/912e3cd2c965886b41e84c07df15fdcb.png)

编译正常通过：

![](img/a944c07af8912020447017e0788ebc71.png)

### 2、二阶段开发

![](img/027bb343fad575d28300fdbfa523de99.png)

开发完成后，按照 Cursor 给的测试步骤测试：

![](img/64b476e6004ac6e2df0ad9f6d1e6a64e.png)

在 xcode 界面，使用快捷键 command+r，可以快速进行编译和启动模拟器测试，测试界面如下所示：

![](img/46bf9c4a4aa8f336ff177f6bf38d04c9.png)

![](img/c5365a766cdf50487a45c98657e20c5f.png)

测试有一些问题，反馈给 Cursor 进行修复：

![](img/41230312d702d09a7674bb3e3af1f1a2.png)

修复完成，按下 command+r 重新编译，启动程序，图标可以进行更换，分类也可以删除了。

后续所有更新后都需要重新编译，启动：

![](img/e9f4a0c1abb1e8adec887bc9c09ec5ab.png)

### 3、三阶段开发

![](img/fb6a114a04dd4b159bfb3727475e5c5e.png)

开发完成后编译出现了一些小 bug，给到 Cursor 进行修复

![](img/b26f578587f5a3f409844e104dc7b99b.png)

bug 修复完成后，测试可以正常添加物品

![](img/3bc8afa2e74a517fd24a3dc9c096add2.png)

### 4、四阶段开发

同之前逻辑一样，进行进行下一阶段功能的开发

![](img/85914fac57aec9c87399cb149d10faee.png)

测试基本通过

![](img/79522f2ac1d953aacc5aa602dccd3201.png)

接下来需要对 UI 进行优化一下，想把动物列表展示直接放到首页

![](img/713430c8acaafbb60a0d510800918667.png)

效果如下

![](img/aa37516a3fc5a9bac3244d2983e768fc.png)

本案例开发就到这里了，刚开始提到的基本功能已经满足，后续的其他功能大家按照如上流程自由发挥，期待大家开发出更好用的 APP

## 六）图标设计

程序开发完成后，需要对图标 logo 进行设计，使 canvas 生成 logo

canva 官网：https://www.canva.cn/

### 1、图标生成

打开 canva 官网，选择 logo 设计

![](img/efc732487a5267229d96851c5913700f.png)

左侧选择 AI 生图，风格我选择的简约风

![](img/7efc8ae1cf8938a18fdfb9c473a6a24f.png)

Cursor 既然能写代码，那肯定也能写文档，使用 Cursor 生成 canva 提示词

```
你是一位专业的UI设计师，请阅读我的项目，针对我的项目功能，生成一个适合canva使用的AI绘图提示词

# 要求
- 图标要尽量简洁，使用纯色背景，可爱风格
- 中间有物品图标，可以是动物或者宠物，2维图标，物品要与背景融合，不要加边框
- 设计需要符合程序设计
```

生成提示词如下

![](img/ed5e80477bc906427c3215f09307d486.png)

复制提示词到 canva 中，生成 4 个图片，选择合适的即可，不合适再重新生成，完成后点击导出

![](img/85b664d8201f5a4a523c15f4cf3697f8.png)

### 2、图标配置

iOS 上架需要支持多种尺寸的图标，可以使用 App Icon Generator 一键生成

App Icon Generator 官网：https://appicon.co/

上传之前生成的 logo，选择 iPhone 和 iPad 设备，点击 Generate，导出生成的图标

![](img/9101f8f61ac4268e3c8566a6582d4b66.png)

导出后是压缩包，解压后包含如下文件，复制 Assets.xcassets 文件夹

![](img/9cd5423b855b7124634a1b28b408b991.png)

找到我们工程的目录，删除 Assets.xcassets 文件夹，粘贴上一步复制的文件夹

![](img/23069e0b788e72d1b7e0619f59b1fb02.png)

xcode 中打开 Assets，能看到所有的图标都配置成功了

![](img/02c192541c68f25f4b786b08f90eba14.png)

## 七）程序测试

未开通开发者账号可以使用模拟器和真机设备进行测试

### 1、模拟器测试

程序开发过程中使用 command+r 运行的就是模拟器

模拟器能够快速启动应用程序，无需依赖实体设备即可进行即时测试，支持多种设备型号和系统版本的模拟，为开发者提供了一个灵活且成本效益高的测试环境。

但模拟器也有其局限性，无法完全复制实体设备的硬件特性，如传感器数据、电池状态和网络条件，相机等，这可能导致在实际设备上出现与模拟器测试结果不一致的情况。

可以通过界面最上方更改模拟测试设备型号

![](img/eec74761f703ede23150aa4644d29e9d.png)

### 2、真机测试

手机设备连接到电脑后，同样点击界面上方设备区域，如果显示设备名，则连接成功，选择该设备，使用 command+r 进行编译

![](img/eb1d4d7f7b1b399f14dd4abedec9ab34.png)

编译成功后会直接在手机进行安装（需要进行一些认证），测试即可

![](img/55844d8d05d1df1cca62afee11e815cc.png)

![](img/b2d227164d6d168bacddc19896d81224.png)

# 三、iOS APP 上架全流程

下述我会从证书申请切入一直到测试后上架给大家讲透里面的坑。

## 一）Apple 开发者账号注册与配置

开发者账号每年 99 美金，中国大陆 688，开通后可以将应用上架到商店。

学习阶段可以先跳过该教程，不用开通。

访问 [Apple Developer](https://developer.apple.com/) 注册开发者账号，选择右上角账户，点击立即报名。

![](img/97588462fe3fe90e1d5cf73fe45f3e54.png)

报名后会提示使用 Apple Developer 应用程序注册，该软件需要到 app store 进行下载。

![](img/4fdea526d6930a9c0ace97d9faddb08b.png)

在 app store 搜索 apple developer，找到后点击下载。

![](img/44948a82202d10170da34d5973bca8cf.png)

下载完成后打开：

![](img/6c53a7446fe579e49f1bde7ef2e9c047.png)

左下角使用之前注册的 Apple 账号进行登录，登录成功后点击立即注册：

![](img/430cfcf396d287aef2e966e430e7f75e.png)

点击注册后，输入联系信息，填写完成后，开通会员权益：

![](img/a1a77cc67becb1ef0837bc34e6290833.png)

![](img/0fc51888a021e8899594c82666a82748.png)

点击我同意，进入身份证信息认证：

![](img/4928253616509ea9f77025d68a8cd47e.png)

![](img/ee4ce6f4551e7e1b0fba9e355ee4e561.png)

最后付款完成后，就成功开通开发者账号了。

继续，iOS 应用开发和发布过程中证书申请的主要流程梳理。

## 二）生成证书签名请求（CSR）

打开 Mac 上的“钥匙串访问”工具，选择“钥匙串访问” > “证书助理” > “从证书颁发机构请求证书…”。

![](img/9431d285337f69d3c5262595079acc5c.png)

填写信息并选择“保存到磁盘”，生成 CSR 文件，CA 电子邮件地址可以不用填写。

![](img/acf59a6f61ee76faca41768a44b2098f.png)

进入访达中查看，已经生成 CSR 文件。

![](img/ddcf10e67c28b83f598c7e4a58d2efd6.png)

## 三）创建发布证书（Certificates）

进入“Certificates， Identifiers & Profiles”：https://developer.apple.com/account/resources/certificates/list，选择“Certificates”，点击“+”按钮。

![](img/e32bf6333d448bd30876092e5459873a.png)

Apple Development 证书用于开发和测试阶段，供开发人员在真机上调试应用。

Apple Distribution 证书用于发布应用，例如上架 App Store 或通过 TestFlight 分发。由于此处是为了发布应用，所以选择 Apple Distribution 类型，选择后点击 Continue。

![](img/cf85daa766d89559ff1e564513c48790.png)

选择上一步生成的 CSR 证书，Continue：

![](img/2506dc36976c75886257a85d6d967bf1.png)

下载证书到本地：

![](img/63675f8b69b40224c2134110667768dc.png)

双击进行安装，在钥匙串访问中能找到的话安装成功。

![](img/74f12747f8171bd4c21c394b4e03ca20.png)

## 四）创建 App ID （ Identifiers）

在“Certificates， Identifiers & Profiles”中，选择“Identifiers”

![](img/8c05cd8be07075e5cdb05f1846e1ca93.png)

点击“+”按钮，选择“App IDs”，Continue：

![](img/bb618897b4be7be9f8d840a1b2470084.png)

选择 App，Continue：

![](img/96b971168ad6d574426379fc064fa918.png)

配置 App ID 信息（描述、Bundle ID 等），选择所需服务，注册 App ID。

![](img/a8ee941b68ff2d85a6fcb6e334941b12.png)

点击 Register，进行注册：

![](img/fdca1c52da96827541b4bc54aef57524.png)

注册完成后会在刚开始界面显示：

![](img/b5fb106df9f36c9f98ba9b8fe6e59285.png)

## 五）创建 Provisioning Profiles

在“Certificates， Identifiers & Profiles”中，选择“Profiles”，点击“+”按钮

![](img/a17649810bc0d0dfc6efa56d11ca2e80.png)

选择 App Store Connect：

![](img/59ed655d6a918b9ca1562874883f4bb8.png)

App ID 选择上一步配置的 Bundle ID。

![](img/5c0ff18d047cb3e58716beb9c5f1bfe8.png)

选择之前生成的 CSR 配置：

![](img/5b472217212cd7b28f14e357ced9afc4.png)

填写后续保存的证书文件名称，该文件后续会用到。

![](img/32329ed71f5d4bbfd9e2d1a495c38f39.png)

配置完成后下载该文件：

![](img/6f3a91a1af0dd2eceb6ea12723b03587.png)

最后输出文件如下：

![](img/a15ad8762a0948ac968e9387f4bdd173.png)

## 六）配置 Xcode 项目

打开 Xcode 项目，进入“Signing & Capabilities”选项卡，取消勾选 Automatically manage signing

![](img/f759600d998838ac5feb4460c83c9dac.png)

在 Provisioning Profile 区域导入上一步生成的 Profiles 文件。

![](img/957cc151186883988342e53e5b41cf10.png)

导入后，如果正常显示我们之前配置的信息就配置成功了。

![](img/d98b032e8d839bb75a8590d390114d10.png)

至此，所有的配置文件已经都准备，接下来就可以进行打包发布。

## 七）提交应用

在 https://appstoreconnect.apple.com/apps ， 新建 App，填写配置信息，填写完成后点击创建。

![](img/83bfdee355b30f3c28d35305067fdbc1.png)

在 Xcode 中，选择“Product” > “Archive”生成归档文件。

![](img/8433ac14d27b974603b191abd9680fc9.png)

打开“Organizer”，选择打包文件，点击“Distribute App”。

![](img/c6ceb40298f00a885a603f6498416eed.png)

选择发布方式（App Store Connect），上传应用。

![](img/d3bb7765f1d45bc2b41369411ac6c04b.png)

上传完成：

![](img/22210a8b692ccd659b68025d2a9d680d.png)

## 八）T**estFlight **分发测试

TestFlight 是 Apple 提供的一款应用测试平台，允许开发者将未发布的 iOS 应用分发给测试人员进行内部或外部测试。通过 TestFlight，开发者可以收集测试反馈、监控崩溃日志，并在应用正式上架 App Store 之前修复问题，确保应用的质量和稳定性。

程序提交之后选择 TestFlight，会看到提交的内容正在处理，等待处理完成，会处理一段时间。

![](img/ecdb0dd37fdba887a9e30c2b6515117f.png)

处理完成后，状态会显示缺少出口合规证明：

![](img/1924360fb41be1271553bd5f2101cfad.png)

点击管理，因为程序中没有用到加密算法，如果用到，需要如实填写，这里选择不属于，程序就能正常提交了。

![](img/7893d2b7333a93b90f53d360bb9c9b58.png)

点击左侧内部测试+号，创建测试群组：

![](img/31249e88da75c9dd8ab1653c019e1f14.png)

添加测试员需要在用户管理内提前配置好团队成员，默认会有自己的账号，个人开发者完全够用。

![](img/873eea6ce6aa92ce6856dfa9422b3172.png)

点击+号添加测试员：

![](img/f0e2b65e328c3df7399f7afccdfcdd0a.png)

添加之后会向用户邮箱发送一个邀请码：

![](img/bcd7b38584ac662a750856913d5c4c60.png)

在邮箱中可以看到有如下一串邀请码，复制该邀请码。

![](img/63d856bfbe4dabdd9e2d20bd6ad002e4.png)

在测试手机上下载 TestFlight 软件，找到兑换邀请。

第一次使用会直接提示输入邀请码，将邮件里的邀请码填入即可。

![](img/5a129612e1c10c1021db2a6e33f5c357.png)

![](img/c3927af438be4dbdf17762ab8dc0a18f.png)

填写好邀请码之后，会直接下载好，然后可以开始测试：

![](img/900a7c312f956f624744136f55aa4f62.png)

![](img/f4f4bc101e69e63230cb14335d327231.png)

## 九）应用审核上架

在使用 TestFight 测试功能无误后，就可以申请上架了，上架有很多信息需要填写，接下来将一一介绍

本次配置仅针对手机本地即可运行的工具，不包含联网等服务，如果有的话可能需要进行备案或者其他配置

返回分发界面，首先是需要提供一些程序截图或者 App 预览图，用于 AppStore 展示，3-5 张即可

![](img/715f08a9193fd6648a3f2a68ec8f3758.png)

接下来是推广文本，描述和关键词，这些使用 Cursor 生成即可

![](img/82fa353dab657f8046ad03f10c334949.png)

```
很好，接下来我要上架AppStore进行应用审核，需要提供该程序的推广文本，描述和关键词内容，帮我编写这3部分内容
```

将 Cursor 生成的内容复制到文本框中即可

![](img/bda39cae19a9b4691a306b50e6e644b6.png)

#

技术支持网址和营销网址，我均填写的之前在 github 部署的个人静态网页，这里建议大家优先 Cursor 编写一个个人网页并部署到 github 上，版权写自己名字就行

![](img/a7b194b26e3795dde7f2cafb82ebb709.png)

构建版本选择 TestFlight 测试的最新发布版本，如果软件不需要登录，取消勾选需要登录框，并添写自己的联系信息

![](img/f3424aee7be9a7dd84dd9b521d6479aa.png)

配置完成后，点到 App 信息界面，配置程序名称和副标题，根据自己程序类型选择程序分类

![](img/3d220a77b2670b8e46d1ad58ded4dd44.png)

接下来设置内容版权信息和设定年龄分级，如实填写即可

![](img/5f004a8a2df6c6afb4917e8268e0d89e.png)

接下来跳转到 App 隐私，点击编辑，网址我依旧用的个人官网，然后点击开始，配置隐私规则

![](img/f6ffe0fa5ee586a055de435c5fc97506.png)

####

接下来跳转到价格与销售范围进行定价配置

![](img/8ab52ae053472fa635c815825b64ecc3.png)

配置完成后返回提交界面，点击添加以供审核

![](img/1f52185251826cbe5d90ddf731f4b7ce.png)

点击提交至 App 审核

![](img/927354f4d152c0392876942c8e153b2a.png)

提交后就处于等待审核阶段了，大概需要 1-2 天时间，等待审核期间可以进行更改和取消

![](img/057a78b4f9eb34417fcd821977215ff0.png)

审核成功后，会自动上架到应用商店，就能正常使用了

# 结尾：

从购买电脑到成功上架 App，再到完成这篇文章，整个过程仅用了半个月时间。我之前对 iOS 开发完全陌生。借助 AI 的力量，几乎跳过了学习曲线，快速实现了从零到一的突破。

在这篇文章中，编程部分并没有占据太多篇幅，因为通过与 Cursor 的简单对话，就能在短时间内完成开发任务。AI 编程的崛起，使得编码能力不再是核心，真正的重点已经转向需求分析、产品设计等更高层次的技能。

未来，我将继续探索更多商业性质 App 的开发，同时也期待大家能够利用 AI 工具，创造出更多优秀的产品。AI 的力量正在改变开发的方式，而我们也站在了一个全新的起点上。