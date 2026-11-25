# 95后程序员用人工智能编程，iOS应用次日进榜前30

我是王登康，95后程序员。借助人工智能辅助编程，我把一个iOS应用从构思到上架全部打通。应用开始收费后第二天，就挤进了苹果应用商店付费排行榜前30，最高名次第24位。

![](img/dcd03d83f47506e2257a75685d49f6db.png)

这款工具主打两项功能：一是把Markdown内容转成纯文字，二是将HTML页面生成图片。它们都是围绕AI输出文本的格式转换而设计的。

![](img/f81bb094f14298f1d97c3eb21cdf213c.png)

# 一、我为什么会做这个App？

平时我是公司上班的打工人，白天只能挤出零碎时间，常用这些间隙构思想法，灵感来了就随手记下。最初的灵感其实就来自于我自己的使用体验。

我在用DeepSeek时注意到，复制出来的内容自带Markdown标记，并不是我需要的样子，得手动整理才能用。我猜想其他人可能也有同样的烦恼，于是在小红书上搜了一下相关话题，看看是不是真有人有这个需求。结果发现，帖子和评论区讨论都非常热烈。普通用户可能并不了解什么叫Markdown，但会觉得那些星号和点点很碍眼，想把它们去掉。

![](img/92ed0db0ce5def8b4449257e7d50761f.png)

说到底，核心问题是AI吐出了带特殊标记的文本，我们没法直接拿来用，还要额外花时间处理。所以这款应用的整体设计思路是围绕AI生成的内容做周边优化，帮助用户更高效地从AI产出中提取有用信息，让这些AI产生的资料发挥出最大价值。

起初我先做了一个浏览器插件来试水，插件可以把DeepSeek的输出导出为纯文本、图片、表格等格式。插件在各个渠道收到的用户反馈都不错，甚至有人问我有没有手机端版本，怎么付费等等。

结合我自己的痛点，以及公开平台上大家的需求反馈，再加上插件试水效果良好且用户有付费意愿，我确认这确实是一个真实需求，于是开始动手开发这个应用。下面我把开发全过程分享给大家。

![](img/b0aa7ec49dc87907eeb738f86e7f326b.png)

# 二、App 开发需要准备哪些**？

首先，制作苹果手机应用必须在苹果系统环境中进行，需要一台能运行Xcode的Mac电脑。我自己用的是一台 MacBook Pro 笔记本。如果你暂时没有苹果电脑，但又想制作苹果应用且预算有限，可以考虑入手Mac Mini作为开发机器。

接着，注册Apple开发者账号。访问 https://developer.apple.com/account，按照提示逐步操作即可。如果你还在开发阶段、尚未上架，也可以先不急着注册，因为开发者账号主要是为了上架使用，而且每年要缴纳99美元年费。注册的时候我碰到了一个小插曲：申请之后多日都没有收到审核通过的通知，于是我联系了Apple支持，访问 https://developer.apple.com/contact/topic/select，点击“会员资格和账户”，可以通过邮件或电话的方式获得苹果工作人员的帮助。经查是因为身份证件图片不够清晰，重新上传后很快就通过了审核。

![](img/e7f5bdf720c73e9794f828eaa13811d1.png)

然后，去Cursor官网注册一个账号。访问 https://www.cursor.com/，用邮箱注册并登录（新用户有免费试用期）。接下来的开发主要会用到这个人工智能编程助手。

最后，注册即梦账户。访问 https://jimeng.jianying.com/，用抖音账号登录（如果没有，需要先注册）。通过这个网站可以快速制作应用图标等图片素材。

# 三、如何搭建开发环境？

第一步，安装Cursor。访问 [Downloads | Cursor ](https://www.cursor.com/cn/downloads)，根据实际情况下载对应的版本。

![](img/d7a801d43025b84fbd3bef9ac175755d.png)

第二步，安装Xcode。直接在苹果官方应用商店搜索并下载最新版本即可。

![](img/b0ba9a3855cfaf036ff8e8c63ec79e1f.png)

# 四、如何创建与配置Xcode 项目？

启动Xcode，在界面中点击新建项目选项。

![](img/880ae7a63ddc6f1a3638c79e00327c54.png)

然后在模板里选择 iOS → App。

![](img/f09bf685621237d39ee268b21708dc39.png)

接着配置关键参数：
- Product Name：输入应用名称，这也会成为项目名称。
- Organization Identifier：一般使用反向域名格式，例如 com.aigconly，主要是为了保证项目唯一性，后续上架也会用到。

![](img/00a7e2dcccfdd4945539abdcb850836b.png)

另外需要填写 DisplayName。如果不设置，应用上架后在手机桌面上会默认显示项目名称。

将部署目标设定为 iOS 15.6，确保能兼容旧版系统。

![](img/af83101af9b37775e9983157c0574ef3.png)

再创建一个名为 .gitignore 的文件（使用Git进行代码版本管理，这个文件可以让某些编译后的文件不被提交）：
在项目根目录新建一个名为 .gitignore 的文件。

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

打开软件，进入这个项目的根目录。

先配置 AI 开发规则 Cursor Rule。

![](img/6dd5c2904e78202e522fca0488a36d13.png)

```
# iOS开发规则
1. 所有代码使用Swift 5.7+编写
2. 必须兼容iOS 15.6
3. 禁止自行生成Info.plist文件
4. UI操作必须在主线程执行
5. 每段代码需添加详细注释
```

然后在 Cursor 编辑器里按 Ctrl+L，进入能够自动创建文件并修改代码的模式。

模型选项有很多，我试用下来觉得 Claude 3.7 Sonnet 效果不错。

![](img/a6a8e5e9deb1ab6b9898bc6aa361b91a.png)

接着输入指令。

```
制作一个 iOS App，包含 HTML 转图片以及 Markdown 转纯文本功能。
```

AI 会生成项目代码。

使用快捷键 Ctrl+S 保存文件。

如果出现编译错误，直接复制报错信息，粘贴给 Cursor，让 Cursor 自动修复。

修复报错后，编译到模拟器中，查看应用效果。

根据实际需求，与人工智能对话，一步步调整至满意为止。

# 六、如何制作应用图标？

打开即梦 AI（https://jimeng.jianying.com/）。

输入提示词：

```
一个 iOS App icon，体现格式转换，色彩丰富一些，体现转换的过程，不要包含文字
```

![](img/08dad212e2c31bb16d662d338c1e8f4c.png)

下载自己觉得不错的图标，这里我选择了最后一个。

在 Xcode 中打开资源管理面板。

把图标放到图标设置区域即可。

![](img/e4ae2edb898ce075209d0c0d052a7ac4.png)

# 七、如何用真机测试应用？

iPhone 开启开发者模式：设置 → 隐私与安全 → 开发者模式 → 开启。

用数据线把手机和电脑连起来。

连接电脑时选择信任设备。

在 Xcode 的菜单栏里把自己的设备作为运行目标。

在项目设置里勾选“Automatically manage signing”。

选择自己的开发者账号。

测试核心功能，确保转换功能正常工作。

# 八、如何上架苹果应用商店？

给应用起一个上架后的名字：易转 - 轻松渲染 HTML/Markdown。

铺排关键词：100 字符内逗号分隔（如"易转，海报，Markdown，HTML"），这个参数对应用商店搜索流量很重要。

制作应用截图：
- 在 Xcode 运行模拟器（Cmd+R）
- 操作应用到关键界面后按 Cmd+S 保存截图
- 3 张截图
- 必须是核心功能页面，而不能是开机画面或空白页面

为了方便获得符合上架要求的图片，我写了工具处理截图尺寸：https://aigconly.com/picsize.html

生成隐私政策：
在 Cursor 输入：

```
生成符合Apple审核要求iOS App隐私政策, 以HTML格式返回。
```

得到结果。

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

1. 把写好的 HTML 文件传到服务器上

1. 去 App Store Connect 填隐私政策的链接

1. 必填内容都填完了就能提交审核，大概一两个工作日就有结果，审核过了软件就能在商店卖了

![](img/30dce2cb77adfb8d1b787200fa37328c.png)

# 九、App如何冲进付费榜单？

1. 想让软件卖得好，先搞清楚用户到底要什么——这是最关键，也最费时的一步，绝对不能跳过。就像开头强调的，得靠早期用研、小规模试用甚至原型验证，把用户的真实痛点摸清楚并验证。如果起点没选对，后期再怎么努力也可能白费。

1. 收费策略上，我采用“先免后付费”的打法。刚上线时必须完全不收费！主要目的就是快速积攒首批用户和使用数据。这步是试金石：如果就算不收费都吸引不了人下载试用，基本就能判定这是个“假需求”，应该果断止损。只有免费期数据漂亮，证明真有人在用、有价值，应用商店才会注意到你，给你持续曝光的机会。等积累了一定用户基础和口碑后，再考虑收费，我这边是直接1元一次性付费，简单粗暴，降低用户决策门槛。

1. 关键词填写要讲技巧，切忌随意。需要认真挑选几个核心词：一方面必须精准对应软件的主功能（用户搜什么最容易找到你），另一方面也要权衡竞争程度（太热门的词难排上去，太冷门的又没人搜）。理想选择是那些搜索量尚可、竞争没那么白热化、又与你的软件功能高度相关的关键词。

1. 图标与截图相当于软件的招牌，必须足够醒目。应用市场里软件多如牛毛，用户扫一眼就决定点进或划走。图标要简洁、容易辨认、一眼看出功能；截图要精心设计，用最直观的方式呈现核心卖点和操作流程，让用户一看就想下载试用。视觉吸引力不足，功能再强也白费。

1. 功能介绍要干脆利落，别打哑谜。在商店页面里，用简练有力的语言把应用能解决什么问题、怎么解决、核心优势在哪里说明白。用户驻留时长很短，要是信息含糊或啰里啰嗦，人就会流失，转化率也就提不上去。

1. 软件刚上架时，可以先拉自己的人脉，小范围带动一下。朋友圈和相关社群都是不错的免费宣传渠道。诚恳地跟大家分享你解决了什么问题，邀请朋友试用并给出反馈，积攒首批真实用户和评价，对起步期的权重和口碑非常关键。

1. 这款应用从设计之初就刻意取消了登录体系，打开即用，彻底去掉了服务器端。这意味着什么？上架之后，除了应用市场年费，几乎不会再产生额外的服务器、运维或人力开支！这种“零负担”模式，正是独立开发者或小型团队让软件长期在线、实现可持续运营的关键。核心优势：架构极简、运营成本为零，实现“躺赚”。无需为服务器续费发愁，也不用担心没人用还倒贴钱。

1. 必须紧紧抓住平台对新软件的流量扶持期！这是白白送来的高质量曝光机会，绝不能虚掷。为了鼓励新软件，应用市场通常会在发布初期（比如前几个星期）提供自然流量倾斜——可能表现为更高的搜索排序权重、更容易进入“新品专区”或“本周新品”这类排行榜。这个黄金期很短，但曝光效率非常高！该如何“薅”这波羊毛？核心在于：提前准备好，迅速冲量。发布前就要把关键词、图标、截图、描述全部调整妥当，确保平台把用户引荐过来时，详情页转化率够高。同时，发布头几天，朋友圈和社群宣传要跟上，尽量引导首批真实下载和评价（哪怕只是点个评分）。平台的算法喜欢看到“新软件一上线就有不错的活跃程度和使用者反馈”，这能大大提高持续获得推荐的概率。简而言之：好好利用扶持期，把下载量、使用量、评分等数据快速整理漂亮，让它成为带动更大流量的杠杆。别等扶持期过去了才后悔没准备好，到时候再想获得同样的曝光，成本会高得多！

到此，一款 iOS 软件的研发、发布及宣传就全部结束了。整个过程一行代码都没写，从最初设想到最终上线，只凭用自然语言与 AI 逐步交流、调试、优化，就把想法变成了商城里真实可用的产品。我们掌握了用最自然的方式（开口说话）来打造数字工具的超能力：“清晰表述 + 持续对话 = 功能齐全的软件”。技术从未如此近在咫尺，继续交流，继续创作，咱们的每个点子，都有机会在商城里发光。