# iOS App 开发从 0 到 1 登上 AppStore 付费榜单

> 来源：[https://q0mws5wfd0i.feishu.cn/docx/JDQZdfICgoO8x0xqaGacbHKznrg](https://q0mws5wfd0i.feishu.cn/docx/JDQZdfICgoO8x0xqaGacbHKznrg)

我是王登康，95 后，程序员，通过用 AI 编程，我跑通了 iOS App 从开发到上架的完整闭环，App 收费后次日，登上了 App Store 分类付费榜 Top30（最高第 24 位，如图）。

![](img/dcd03d83f47506e2257a75685d49f6db.png)

这款 App 有两个核心功能，一个是 Markdown 转纯文本，一个是 HTML 转图片，都是围绕 AI 输出文本的格式做转换。

![](img/f81bb094f14298f1d97c3eb21cdf213c.png)

# 一、我为什么会做这个App？

自己是上班族，白天只有碎片化时间，这个时间我会用来想想一些思路，自己灵感的瞬间会记录下来。所以起初，想法来源于我的个人需求。

我发现DeepSeek回复的内容复制出来的Markdown格式不是我要的，需要处理一下才能用。我想，别人可能也会遇到这样的问题，于是去小红书看看别人有没有相关的讨论，来确认是否别人也有类似需求。一看发现，关于此需求不管帖子还是评论区都非常多。可能普通用户不知道所谓的文本格式 Markdown，但是会觉得那些星星点点很碍事，想要去除掉。

![](img/92ed0db0ce5def8b4449257e7d50761f.png)

延伸一下，其实就是AI输出了特殊格式文本，而我们没法直接用，还得手动处理。所以由此引出设计App整体思路可以是围绕 AI 输出内容做周边优化，帮助用户提高对 AI 产生的内容的提取效率，使 AI 内容价值最大化。

早期我先尝试做了相关的浏览器插件试水，插件支持导出 DeepSeek 输出内容为纯文本，导出图片，导出表格等。插件功能在各渠道收到的用户反馈都不错，也有人问我有没有适配 App，怎么收费等等。

由我自己的需求出发，也看到公域平台他人有类似需求，做了插件试水反馈良好且有付费意愿，于是我确认了这个需求应该是个真需求就开发了 App，下面是开发这个 App 的过程分享。

![](img/b0aa7ec49dc87907eeb738f86e7f326b.png)

# 二、App 开发需要准备哪些**？**

1.  iOS App 开发是需要在苹果系统环境下来进行的，需要一台可以运行 iOS App 开发工具 Xcode 的苹果电脑。我这边使用的是 MacBook Pro，如果你尚无苹果系列电脑，现在又打算做 iOS 开发且预算有限的话，可以考虑购买 Mac Mini 作为开发机器。

1.  注册 Apple 开发者账号：访问 https://developer.apple.com/account，按照提示信息一步步操作。如果在开发阶段，还未上架，可以考虑稍后再注册账号也可以，因为注册账号主要是为了上架且需要支付 99 美元年费。在注册账号的环节还有一个小插曲，我的账号在申请后多日未收到通过审核的通知，于是我选择了申请 Apple Support，访问 https://developer.apple.com/contact/topic/select，点击“会员资格和账户”，可以邮件或电话的方式获得苹果工作人员的帮助。经查是我的身份证件图片不清晰导致的问题，重新上传后，很快便通过审核。

![](img/e7f5bdf720c73e9794f828eaa13811d1.png)

1.  注册 Cursor 账号：访问 https://www.cursor.com/，使用邮箱注册账号用于登录（对于新用户 Cursor 有免费试用期），这是接下来开发主要用到的 AI 编程工具。

1.  注册即梦账号：访问 https://jimeng.jianying.com/，通过抖音账号登录（如无，则需要注册）。通过这个网站可以实现 App logo 等图片的快速制作。

# **三、如何搭建开发环境？**

1.  安装 Cursor：访问 [Downloads | Cursor ](https://www.cursor.com/cn/downloads)- The AI Code Editor，根据实际情况下载对应的版本。

![](img/d7a801d43025b84fbd3bef9ac175755d.png)

1.  安装 Xcode：直接在 App Store 搜索下载最新版本即可。

![](img/b0ba9a3855cfaf036ff8e8c63ec79e1f.png)

# 四、如何**创建与配置Xcode 项目？**

1.  打开 Xcode，选择"Create New project..."

![](img/880ae7a63ddc6f1a3638c79e00327c54.png)

1.  选择 iOS → App 模板

![](img/f09bf685621237d39ee268b21708dc39.png)

1.  配置关键参数：

+   Product Name：输入应用名称，这个会成为项目名称

+   Organization Identifier：一般使用反向域名格式（例如 com.aigconly），主要是为了保证项目唯一性，后面上架也会用到这个。

![](img/00a7e2dcccfdd4945539abdcb850836b.png)

1.  需要填写 DisplayName，如果不设置，应用上架后在手机桌面上将默认显示项目名称。

1.  将iOS Target设置为 iOS 15.6，确保兼容旧系统。

![](img/af83101af9b37775e9983157c0574ef3.png)

1.  创建.gitignore 文件（使用 Git 做代码版本管理，此文件可以忽略提交一些编译后的文件）

+   在项目根目录新建名为.gitignore 的文件，内容如下：

```
# Xcode
.DS_Store
*.swp
*.mode1v3
*.mode2v3
*.perspectivev3
*.pbxuser
*.xcworkspace
!default.xcworkspace
xcuserdata
profile
*.moved-aside
DerivedData
*.hmap
*.xccheckout
*.xcscmblueprint

# Build
build/
DerivedData/
*.o
*.ipa
*.dSYM.zip
*.dSYM

# CocoaPods
Pods/
!Podfile
!Podfile.lock

# Carthage
Carthage/
!Cartfile
!Cartfile.resolved

# Fastlane
fastlane/report.xml
fastlane/Preview.html
fastlane/screenshots
fastlane/test_output

# App specific
*.xcodeproj/*
!*.xcodeproj/project.pbxproj
!*.xcodeproj/xcshareddata/
!*.xcodeproj/project.xcworkspace/
*.xcodeproj/xcuserdata/

# Swift Package Manager
.swiftpm
.build/

# Other
*.log
*.backup
*.orig
*~
*.rej

# Local development files
.env
.env.local
.env.*.local

# Code coverage
*.gcda
*.gcno

# Playgrounds
timeline.xctimeline
playground.xcworkspace

# SwiftLint
.swiftlint.yml

# AppCode
.idea/

# VSCode
.vscode/

# macOS
.DS_Store
```

# 五、如何用Cursor 开发项目？

1.  打开软件，进入 iOS App项目的根目录

1.  配置 AI 开发规则 Cursor Rule

![](img/6dd5c2904e78202e522fca0488a36d13.png)

```
# iOS开发规则
1. 所有代码使用Swift 5.7+编写
2. 必须兼容iOS 15.6
3. 禁止自行生成Info.plist文件
4. UI操作必须在主线程执行
5. 每段代码需添加详细注释
```

1.  在 Cursor 编辑器中按 Ctrl+L，选择Agent 模式，此模式可以帮助自动创建文件以及修改代码。

1.  模型选项有很多，我这边试用下来觉得选择 Claude 3.7 Sonnet 模型效果很好。

![](img/a6a8e5e9deb1ab6b9898bc6aa361b91a.png)

1.  输入命令

```
制作一个 iOS App，包含 HTML 转图片以及 Markdown 转纯文本功能。
```

1.  AI 会生成项目代码

1.  按 Ctrl+S 保存文件

1.  出现编译错误如何修复？直接复制报错，粘贴给 Cursor，让 Cursor 自动修复

1.  修复报错后，编译到模拟器中，查看App效果

1.  根据自己实际的需求，与AI对话，一步步调整至满意为止

# 六、如何制作App图标？

1.  打开即梦 AI（https://jimeng.jianying.com/）

1.  输入提示词：

```
一个 iOS App icon，体现格式转换，色彩丰富一些，体现转换的过程，不要包含文字
```

![](img/08dad212e2c31bb16d662d338c1e8f4c.png)

1.  下载自己觉得不错的图标，这里我选择了最后一个

1.  在 Xcode 中打开 Assets

1.  将图标放置到AppIcon 区域即可

![](img/e4ae2edb898ce075209d0c0d052a7ac4.png)

# 七、如何用真机测试App？

1.  iPhone 开启开发者模式：设置 → 隐私与安全 → 开发者模式 → 开启

1.  用 USB 线连接 iPhone 和 Mac

1.  连接电脑时选择信任设备

1.  在 Xcode 顶部菜单选择你的设备作为运行目标

1.  在项目设置中（Signing & Capabilities）勾选"Automatically manage signing"

1.  选择自己的开发者账号

1.  测试核心功能，确保转换的功能正常工作

# 八、如何上架苹果App Store？

1.  给App起一个上架后的名字：易转 - 轻松渲染 HTML/Markdown

1.  铺排关键词：100 字符内逗号分隔（如"易转，海报，Markdown，HTML"），这个参数对App搜索流量很重要

1.  制作应用截图：

1.  在 Xcode 运行模拟器（Cmd+R）

1.  操作 App 到关键界面后按 Cmd+S 保存截图

+   3 张截图

+   必须是核心功能页面，而不能是 App 启动页或空白页面

1.  为了方便获得符合上架要求的图片，我写了工具处理截图尺寸：https://aigconly.com/picsize.html

1.  生成隐私政策：

1.  在 Cursor 输入：

```
生成符合Apple审核要求iOS App隐私政策, 以HTML格式返回。
```

1.  得到结果：

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;App 隐私政策&lt;/title&gt;
    &lt;style&gt;
        body {
            font-family: -apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Roboto, Helvetica, Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }
        h1 {
            color: #000;
            text-align: center;
            font-size: 24px;
            margin-bottom: 30px;
        }
        h2 {
            color: #000;
            font-size: 20px;
            margin-top: 25px;
            margin-bottom: 15px;
        }
        p {
            margin-bottom: 15px;
        }
        ul {
            margin-bottom: 15px;
            padding-left: 20px;
        }
        li {
            margin-bottom: 8px;
        }
        .last-update {
            text-align: right;
            font-style: italic;
            margin-bottom: 30px;
        }
    &lt;/style&gt;
&lt;body&gt;
    &lt;h1&gt;App 隐私政策&lt;/h1&gt;
    
    &lt;p&gt;欢迎使用[App]（以下简称&quot;本应用&quot;）。我们非常重视您的隐私保护，本隐私政策旨在说明我们如何收集、使用、存储、共享和保护您的个人信息。请在使用本应用前仔细阅读本政策。&lt;/p&gt;
    
    &lt;h2&gt;1. 信息收集&lt;/h2&gt;
    &lt;p&gt;为了提供更好的服务，我们可能会收集以下信息：&lt;/p&gt;
    &lt;ul&gt;
        &lt;li&gt;&lt;strong&gt;设备信息：&lt;/strong&gt;包括设备型号、操作系统版本、唯一设备标识符等&lt;/li&gt;
        &lt;li&gt;&lt;strong&gt;使用数据：&lt;/strong&gt;包括应用使用频率、功能使用情况、崩溃日志等&lt;/li&gt;
        &lt;li&gt;&lt;strong&gt;位置信息：&lt;/strong&gt;仅在您授权的情况下获取您的位置信息&lt;/li&gt;
        &lt;li&gt;&lt;strong&gt;其他信息：&lt;/strong&gt;您在使用过程中主动提供的任何信息&lt;/li&gt;
    &lt;/ul&gt;
    
    &lt;h2&gt;2. 信息使用&lt;/h2&gt;
    &lt;p&gt;我们收集的信息将用于以下目的：&lt;/p&gt;
    &lt;ul&gt;
        &lt;li&gt;提供、维护和改进我们的服务&lt;/li&gt;
        &lt;li&gt;分析使用情况以优化用户体验&lt;/li&gt;
        &lt;li&gt;诊断技术问题并提供客户支持&lt;/li&gt;
        &lt;li&gt;防止欺诈和确保服务安全&lt;/li&gt;
        &lt;li&gt;遵守法律法规要求&lt;/li&gt;
    &lt;/ul&gt;
    
    &lt;h2&gt;3. 信息共享&lt;/h2&gt;
    &lt;p&gt;我们承诺不会将您的个人信息出售给第三方。但在以下情况下，我们可能会共享信息：&lt;/p&gt;
    &lt;ul&gt;
        &lt;li&gt;获得您明确同意或授权&lt;/li&gt;
        &lt;li&gt;根据法律法规或政府机关的要求&lt;/li&gt;
        &lt;li&gt;为保护本应用、用户或公众的合法权益&lt;/li&gt;
        &lt;li&gt;与服务提供商共享必要信息以提供服务（这些服务提供商有义务保护您的信息）&lt;/li&gt;
    &lt;/ul&gt;
    
    &lt;h2&gt;4. 数据安全&lt;/h2&gt;
    &lt;p&gt;我们采取合理的安全措施保护您的个人信息，防止未经授权的访问、修改、披露或销毁。然而，请注意没有任何互联网传输或电子存储方法是100%安全的。&lt;/p&gt;
    
    &lt;h2&gt;5. 数据保留&lt;/h2&gt;
    &lt;p&gt;我们仅在实现本政策所述目的所需的期限内保留您的个人信息，除非法律要求或允许更长的保留期。&lt;/p&gt;
    
    &lt;h2&gt;6. 隐私政策的变更&lt;/h2&gt;
    &lt;p&gt;我们可能会不时更新本隐私政策。更新后的政策将在本页面发布。建议您定期查看本政策以了解任何变更。&lt;/p&gt;
    
    &lt;h2&gt;7. 联系我们&lt;/h2&gt;
    &lt;p&gt;如果您对本隐私政策或您的个人信息有任何疑问、意见或建议，请通过以下方式联系我们：&lt;/p&gt;
&lt;/body&gt;
&lt;/html&gt; 
```

1.  将生成的 HTML 上传到服务器

1.  在 App Store Connect 填写隐私政策 URL

1.  各个必要的信息填写完成后，便可以提交审核，一般1-2个工作日，App审核就会有结果，审核通过App可发布至Store

![](img/30dce2cb77adfb8d1b787200fa37328c.png)

# 九、App如何登上付费榜单？

1.  精准把握需求是核心，也是最耗时的环节。 这步绝对不能省，就像我在开篇提到的，必须扎扎实实通过前期调研、小范围测试甚至原型验证，把用户真正的痛点挖出来、验证清楚。前期需求找不准，后面做再多都可能是白费劲。

1.  定价策略很关键，我走的是“免费验证 -> 低价买断”的路子。 一开始必须完全免费！核心目的是快速积累基础用户量和使用数据。这步就是试金石： 如果免费都吸引不来人下载、使用，那基本可以断定这App解决的是个“伪需求”，就该果断止损。只有免费阶段数据跑起来了，证明这个东西确实有人用、有价值，官方（应用商店）才会注意到你，给你持续曝光的机会。 等有了一定用户基础和口碑，再考虑定价，我这边是直接1元买断，简单粗暴，降低用户决策门槛。

1.  关键词选词要讲究策略，不能瞎填。 得好好琢磨几个核心关键词：既要精准反映App的核心功能（比如用户搜索什么词最可能用到你），又要考虑竞争热度（太热的词抢不到排名，太冷的没人搜）。目标是选那些搜索量不错、竞争相对没那么激烈、又和自己App功能强相关的词。

1.  图标和截图就是门面，必须足够“抓眼球”。 应用商店里App海了去了，用户扫一眼就决定点不点进来。图标要简洁、有辨识度、一眼能联想到功能；截图更要精心设计，用最直观的方式展示核心亮点和操作流程，让人一看就想试试。视觉吸引力不行，后面功能再好也白搭。

1.  功能描述要清晰、直接了当，别整虚的。 在应用商店的描述页，用最简洁有力的语言把App能解决什么问题、怎么解决、主要优势是什么讲清楚。用户停留时间很短，信息模糊或者啰嗦会直接导致流失，转化率就上不去。

1.  自己的圈子也先用起来，小范围引爆一下。 上架初期，自己的朋友圈、相关社群都是不错的免费宣传渠道。真诚地分享一下你解决了什么问题，邀请朋友试用反馈，积累第一波真实用户和评价，对初期权重和口碑很重要。

1.  这款App设计时就刻意没做登录系统，打开即用，彻底砍掉了后端服务器。 这意味着什么呢？上架之后，除了应用商店年费，几乎不会再产生任何额外的服务器、维护、人力成本！ 这种“零负担”模式，才是个人开发者或小团队能实现App长期在线、真正可持续运营的关键。核心优势：极简架构，零运营成本，实现“躺赚”。不用老想着续费服务器，也不用担心没人用还亏钱。

1.  必须狠狠抓住苹果对新App的流量扶持期！ 这是白给的高质量曝光机会，绝对不能浪费。苹果商店为了鼓励新应用，通常会在上架初期（比如前几周）给予一定的自然流量倾斜——可能是更高的搜索权重、更易进入“新鲜App”推荐位、或者“本周新App”这类榜单。这个黄金窗口期很短，但曝光效率极高！怎么“薅”这波羊毛？核心就是：准备充分，快速冲量。 在上架前就要把前面说的关键词、图标、截图、描述全部优化到位，确保用户被苹果推过来时，你的页面转化率能打。同时，上架头几天，自己的朋友圈、社群宣传要跟上，尽可能引导第一波真实下载和评价（哪怕只是点个星）。苹果的算法喜欢看到“新App一上来就有不错的活跃度和用户反馈”，这能大大增加你被持续推荐的概率。简单说：利用好扶持期，把数据（下载、使用、评分）快速做漂亮，让它成为撬动更大流量的杠杆。 别等扶持期过了才后悔没准备好，那会儿再想获得同等曝光，成本可就高太多了！

至此，一个iOS App的开发、上架与推广就完成了。全程没有写一行代码，从构思到上架，仅凭自然语言与 AI 一步步沟通、迭代、调试，就将想法变成了 App Store 上真实可用的产品。我们解锁了用人类最本能的方式（说话）来构建数字产品的超能力：“清晰描述 + 持续对话 = 功能完整的应用”。技术从未如此触手可及，保持对话，持续创造，我们的每个想法，都有机会在 App Store 发光。