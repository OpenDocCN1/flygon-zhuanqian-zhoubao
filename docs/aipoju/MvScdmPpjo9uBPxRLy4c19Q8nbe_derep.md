# Coze + 飞书多维表格：小红书对标采集与拆解系统搭建指南（保姆级教程）

> 来源：[https://mailabmarket.feishu.cn/docx/MvScdmPpjo9uBPxRLy4c19Q8nbe](https://mailabmarket.feishu.cn/docx/MvScdmPpjo9uBPxRLy4c19Q8nbe)

各位好，我是明鉴，一名实战沉淀一年半的破局探索者。

职业路径从 RPA 起步，现已成长为 AI 智能体出海获客公司的首席产品官，曾多次担任破局 RPA 训练营教练，策划过多场线下交流，服务过数十支不同规模的客户团队。

这两年的实践让我在 AI 商业变现与流量获取方面积累了一些经验。正逢洋哥发起智能体赏金猎人活动，我想借此机会，拆解一下团队日常在小红书上使用的智能体实战玩法。

全文干货满满，跟着步骤操作，你也能搭建出专属的小红书对标拆解系统！

备好饮料🥤，废话不多说，直接进入正文！

（全文约 4000 字，阅读时长约 30 分钟）

有小红书运营经验的朋友都清楚，做账号时一个关键步骤，就是寻找标杆账号并进行拆解分析，以此为自己创作提供参考。

不过，在“搜集对标”和“拆解对标”这两个环节上，不少人都感到十分棘手。

![](img/3dad6845e00968bf832a40763fb13702.png)

面对海量账号和笔记，逐条搜集、逐条拆解，效率实在太低。

尽管飞书多维表格自带“小红书助手”插件，但它存在抓取数量上限，获取的信息也不够全面，灵活性有限。

今天，我要分享的一套方法，只需要【Coze + 多维表格】，就能帮你搭建起一套小红书对标批量采集与高效拆解的系统。

# 场景概述

日常搜集对标时，主要遇到两种情况：

+   **场景一：锁定某个标杆博主，收集该博主的全部笔记进行分析**

+   场景二：平时刷笔记时，对**有参考价值的笔记**单独进行拆解

接下来，我将针对这两种场景，分别说明对应的解决方案。

# 场景一：批量采集标杆博主的全部笔记

> **适用场景：找到某个对标博主，收集这个对标博主的所有笔记进行分析**

## 一）流程拆解

两个部分：

+   对标采集：输入博主主页链接，抓取该博主全部笔记，并自动写入飞书多维表格

+   对标拆解：借助飞书多维表格的字段捷径，剖析笔记内容和相关数据

## 二）收集对标笔记

> **流程：输入****博主主页链接**，获取该博主所有笔记，并同步写入飞书多维表格**

> **实现方式：coze 工作流**

### 1、效果预览

先来看看整体运行效果：

![](img/14d8db4d19c6e5c06336b1893d60aa44.png)

[收集小红书对标-效果展示.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/JYRvbe0oYoRqouxOu4FcxWSZnoc)

下面一步一步拆解 coze 工作流。

### 2、coze 工作流概览

![](img/e5801bd545cb809c22d3cbc5b4425c56.png)

乍一看流程图较为复杂，拆解开来反而很简单。

![](img/8174397d2822c111d474f068887b68fe.png)

输入项：小红书博主主页链接

输出项：小红书博主信息（单条）、小红书笔记信息（多条），全部写入飞书多维表格

### 3、新建飞书多维表格

搭建工作流前，先在飞书新建一个多维表格，内含两张数据表，分别存储“博主信息”和“笔记信息”。两张表都要提前预设好对应列，用于后续流程关联，具体列名后文会说明。

列名会在流程中关联，这个后面会介绍。

![](img/12558deff7b940b26ac1702d837b484b.png)

### 4、搭建 coze 工作流

现在进入 Coze，在工作空间里新建一个工作流，开始搭建。

![](img/c64786efadd957e90d6718e70e1c7a8c.png)

#### 1）开始节点

开始节点需要配置 3 个输入变量：

+   标杆博主主页链接

+   小红书 Cookie（获取方法在文末说明）

+   飞书多维表格的链接

![](img/40418b181ac573b2df4c3dbcff2e35c2.png)

#### 2）博主笔记抓取节点

进入插件市场，找到小红书插件，选择“xhs_auther_notes”并点击“添加”。

![](img/8793b4dee0fa2cc744f84bf70a1cb041.png)

该节点需要填入两个变量：小红书 Cookie 和博主主页链接，均来自“开始节点”的输入。

![](img/55162696d9dcb5f1d5df780a28be6847.png)

抓取到信息后，流程需要分成两条分支：一条同步博主基础信息，另一条同步笔记列表。

两者的区别在于：

**博主信息是单条数据**，即仅同步该博主本人的档案；

**笔记信息是多条数据**，即同步该博主发布的全部笔记。

下面先来看笔记同步的分支。

#### 3）批处理

此处插入一个批处理节点，调用“xhs_note_detail”插件，用来补充上一步遗漏的数据，批量完善笔记详情。

先看批处理节点的输入，处理对象即为该博主的全部笔记。

![](img/c589845bb71665ae982f0489ee103abb.png)

接着，利用“xhs_note_detail”节点对笔记数据进行补全，设置如下图所示，此步同样需要小红书 Cookie。

![](img/b44cecebe951119300be01b8ff5a5fcc.png)

最后，设置批处理节点的输出，结果应为笔记的完整信息。

![](img/c7dfa2b26048fcb6596f3fe91890b7e8.png)

#### 4）代码节点

接下来，需要对抓取到的数据进行格式整理，这时就要用到代码节点。

代码节点的作用是：按照固定格式组织每一行数据，把列内容整理好，以 JSON 形式发送至多维表格。

笔记数据的处理方式如下图所示：

![](img/3447c3e031082a5107eb3f8cd3e7db4b.png)

对应代码如下：

```

import json

async def main(args: Args) -&gt; Output:
    # 从输入参数中获取notes_info
    notes_info = args.params[&#x27;notes_info&#x27;]
    
    # 初始化输出列表
    records = []
    
    # 遍历每个笔记信息
    for note in notes_info:
        # 将笔记信息转换为JSON字符串，并嵌套在details字段中
        details_json = json.dumps(note, ensure_ascii=False)
        fields_json = json.dumps({&quot;details&quot;: details_json}, ensure_ascii=False)
        
        # 构建输出记录
        record = {
            &quot;fields&quot;: fields_json
        }
        
        # 将记录添加到输出列表
        records.append(record)
    
    # 构建并返回输出JSON（字典格式）
    ret: Output = {
        &quot;records&quot;: records
    }
    
    return ret
```

需要注意的是，多维表格里的列名必须与代码中保持一致。

博主信息的处理逻辑相同，只不过同步到飞书表格的是单条数据。

![](img/8fd728f24e44346e0bcdace1ac13aa85.png)

代码如下：

```
async def main(args: Args) -&gt; Output:
    # 从输入参数中获取auth_info
    params = args.params
    auth_info = params[&#x27;auth_info&#x27;]
    
    # 将auth_info转换为JSON字符串
    details_json = json.dumps(auth_info, ensure_ascii=False)
    
    # 构建输出字典，将details_json作为fields的值
    ret: Output = {
        &quot;records&quot;: [
            {
                &quot;fields&quot;: json.dumps({&quot;details&quot;: details_json}, ensure_ascii=False)
            }
        ]
    }
    
    return ret
```

#### 5）多维表格写入节点

在 Coze 中搜索并添加飞书多维表格插件，选择“add_records”，用于向表格中写入新数据。

![](img/12d8b28fb872238be6fb1e9c7de50b60.png)

该节点需要配置 3 个输入项：

第一个是飞书多维表格的地址，来自“开始节点”输入。

第二个是工作流抓取的数据，即上一步代码节点的输出。

第三个是表格 ID 或表格名称。由于本流程涉及“博主信息”和“笔记信息”两张表，此参数用于告诉系统数据应写入哪一张表。

可以使用“table_id”或“table_name”来区分，二者任选其一。

“table_id”获取方法如图所示：

![](img/ba97b4696e22bc0dd063173ba2d31e35.png)

“table_name”获取方法如图所示：

![](img/d52b3537db58b691e95db666bf40a182.png)

以“table_name”为例，两个节点的配置如下：

![](img/620c6a855ef5155a3bdcdb315fa9e55e.png)

![](img/5e34df728846e418c448da9b253f5e65.png)

#### 6）结束节点

最后是结束节点。由于数据已写入飞书多维表格，结束节点可以不设置输出，也可以设置为前一节点的处理消息。

![](img/425e4eabc7f8f3654802fae28ed11dc2.png)

#### 7）试运行与授权

初次运行时，系统会提示授权。点击上方“授权”按钮，或通过链接进入完成授权即可。

![](img/f5b6bb9416dc78899c8eb338aa92e128.png)

授权完成后再次运行，运行成功后，打开飞书多维表格，即可看到博主信息和笔记数据已全部同步进去。

![](img/46229e518d5f6c78cfdc0c7d57dd8d85.png)

![](img/352bfdf7a20a603f5a2eeb74e90fac83.png)

# 三、拆解对标笔记

### 1、信息概览

飞书多维表格中存储的博主和笔记数据，全部采用 JSON 格式。

单条数据如下图所示，所需信息基本都已包含，只需在飞书多维表格中使用“信息提取”字段捷径，即可将其拆分出来。

```
{&quot;avatar&quot;:&quot;[https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo30r](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo30rf2jd8t1g6g49s7grm12nl7i6clha8?imageView2/2/w/360/format/webp)[f](https://www.xiaohongshu.com/user/profile/59d62c1151783a1835ef5ea7)2jd8t1g6g49s7grm12nl7i6clha8?imageView2/2/w/360/format/webp&quot;,
&quot;desc&quot;:&quot;愿你我都有自己的节奏与步调\n成长 | 从简 | 悦己 | 爱人\nxiaojingzii✉️qq&quot;,
&quot;fans&quot;:&quot;9590&quot;,
&quot;follows&quot;:&quot;805&quot;,
&quot;gender&quot;:&quot;未知&quot;,
&quot;interaction&quot;:&quot;172289&quot;,
&quot;ip_location&quot;:&quot;广东&quot;,
&quot;nick_name&quot;:&quot;静子小姐&quot;,
&quot;red_id&quot;:&quot;267387073&quot;,
&quot;tags&quot;:[],
&quot;user_id&quot;:&quot;59d62c1151783a1835ef5ea7&quot;,
&quot;user_link_url&quot;:&quot;https://www.xiaohongshu.com/user/profile/59d62c1151783a1835ef5ea7&quot;}
```

```
[{&quot;auther_avatar&quot;:&quot;https://sns-avatar-qc.](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo30rf2jd8t1g6g49s7grm12nl7i6clha8)[x](https://www.xiaohongshu.com/user/profile/59d62c1151783a1835ef5ea7)[hsc](http://sns-webpic-qc.xhscdn.com/202503242139/97714ea98066eb6a491821525d74eea6/1040g2sg316se5mtp3ua049s7grm12nl7fndlm2g!nd_dft_wlteh_webp_3)dn.com/avata[r/1040g2jo30rf2jd8t1g6g49s7grm12nl7i6clha8&quot;,
&quot;auther_home_](https://www.xiaohongshu.com/explore/66c9784b000000001f03d24c?xsec_token=AB2aTKBc7iAZpxKrQJVih9w6YxKXb2qZPt_dC2e0nFKwI=)page_url&quot;:&quot;https://www.xiaohongshu.com/user/profile/59d62c1151783a1835ef5ea7&quot;,
&quot;auther_nick_name&quot;:&quot;静子小姐&quot;,
&quot;auther_user_id&quot;:&quot;59d62c1151783a1835ef5ea7&quot;,
&quot;collected&quot;:false,
&quot;collected_count&quot;:&quot;14&quot;,
&quot;comment_count&quot;:&quot;2&quot;,
&quot;note_card_type&quot;:&quot;normal&quot;,
&quot;note_create_time&quot;:&quot;2024-08-26 07:00:29&quot;,
&quot;note_desc&quot;:&quot;极简生活2年，从盲目扔扔扔到理性断舍离，我发现普通人真的很容易陷入极简主义的一些误区。\n极简生活的精髓在于通过理性地断舍离，实现对个人价值观的深入思考和对生活品质的提升，而非简单地追求物质上的减少。\n今天给大家分享一些我极简2年的心得，希望我们都能找到适合自己的生活方式～\n-\n我是静子，期待与你一起成长\n更多内容移步[猪头R]页，欢迎来玩~\n#极简[话题]# #极简生活主义[话题]# #精致生活观察者[话题]# #自我提升[话题]# #极简生活方式[话题]# #更好的自己[话题]# #极简生活[话题]# #女性成长[话题]# #极简主义陷阱[话题]# #精简生活理念[话题]#&quot;,
&quot;note_display_title&quot;:&quot;极简2年，我为什么劝你不要“极简”&quot;,
&quot;note_duration&quot;:null,
&quot;note_id&quot;:&quot;66c9784b000000001f03d24c&quot;,
&quot;note_image_list&quot;:[&quot;http://sns-webpic-qc.xhscdn.com/202503242139/97714ea98066eb6a491821525d74eea6/1040g2sg316se5mtp3ua049s7grm12nl7fndlm2g!nd_dft_wlteh_webp_3&quot;],
&quot;note_last_update_time&quot;:&quot;2024-08-24 14:59:43&quot;,
&quot;note_liked&quot;:false,
&quot;note_liked_count&quot;:&quot;52&quot;,
&quot;note_model_type&quot;:&quot;note&quot;,
&quot;note_tags&quot;:[&quot;极简&quot;,&quot;极简生活主义&quot;,&quot;精致生活观察者&quot;,&quot;自我提升&quot;,&quot;极简生活方式&quot;,&quot;更好的自己&quot;,&quot;极简生活&quot;,&quot;女性成长&quot;,&quot;极简主义陷阱&quot;,&quot;精简生活理念&quot;],
&quot;note_url&quot;:&quot;https://www.xiaohongshu.com/explore/66c9784b000000001f03d24c?xsec_token=AB2aTKBc7iAZpxKrQJVih9w6YxKXb2qZPt_dC2e0nFKwI=&quot;,
&quot;share_count&quot;:&quot;3&quot;,
&quot;video_a1_url&quot;:null,
&quot;video_h264_url&quot;:null,
&quot;video_h265_url&quot;:null,
&quot;video_h266_url&quot;:null,
&quot;video_id&quot;:null}
```

### 2、核心字段解读

在动手之前，先搞清楚 JSON 里每个字段到底代表什么。

![](img/06e31bf6b2fd040c41eeb88983a4892e.png)

![](img/5cfc79f6d29bf7bd2af4b669228c3da3.png)

借助飞书多维表格的“信息提取”字段捷径，能够一次性把对标账号和对标笔记的关键数据批量抓出来。

![](img/390732afacacd9650996d351270560cf.png)

提取数据时要留意一个细节：当点赞、收藏或评论数超过一万，系统会显示成“N 万+”的形式。为了拿到精确数字，记得在自定义提取要求里加上一句指令：“输出结果为数字”。

![](img/89b02025dcedcee06a6567264d8d896e.png)

### 3、相对数据计算

拿到这些绝对数值之后，还得进一步算出相对指标，才能看出真正的价值。

**举个例子：两条笔记都拿到了万赞，一条出自百万粉大号，另一条来自千粉小号，它们的含义完全不同。**

如果是千粉博主发出的万赞笔记，说明内容已经突破原有粉丝圈层，获得了平台更多流量推荐，破圈效应明显，这类笔记的参考价值更高。

基于此，计算相对数值显得尤为重要。

分析笔记时，必须结合作者的粉丝规模来看。为简化操作，可以把“对标博主”表里的数据导入到“对标笔记”表中，如下图所示。

![](img/8c1e593e1f61e657101080dce01f276a.png)

接下来算一下赞粉比。比例越高，代表笔记越容易破圈，拿到的推荐也越多，这样就能从中筛选出那些粉丝不多却爆火的笔记。

![](img/6926df13fc7ee55ece5bf8dd01b824b4.png)

# 场景二：日常对标笔记采集

> 适用场景：平时刷对标时，**挑选出值得研究的单条笔记**，进行针对性分析

![](img/0b5ef65502bc9ff045b7dabb3e112ce1.png)

## 一）整体流程

整体分两步走：

+   在 Coze 上搭建一款笔记分析智能体，并将其发布为飞书多维表格的字段捷径
+   在飞书多维表格中配置该字段捷径，实现对标笔记信息的批量解析

## 二）笔记分析智能体

### 1、创建智能体

![](img/817718c995f9e23b1e8bd84dcdecf9b4.png)

### 2、搭建工作流

点击“确认”进入智能体编辑页，找到“工作流”旁边的“+”号，新建一个工作流。

![](img/a94dbdfeaa162d58415444f3385ebc8d.png)

理清整体流程：工作流里只需保留“开始”和“结束”两个基础节点，再额外添加一个功能节点即可。

![](img/2ffc8500708fbcba74a17c1d605467f3.png)

#### 1）开始节点

起始节点需要两个输入：小红书 Cookie 和小红书笔记链接。

![](img/7f9aed5a28b2fd10156021cc89faaba6.png)

#### 2）笔记分析节点

第二个节点是笔记分析环节。搜索“小红书”，添加“xhs_note_detail”插件，如下图所示。

![](img/adc4e775d7c6015d1e1663248ec79501.png)

![](img/97e5e37d5e225fbb442ee21a3ed89b70.png)

该节点的输入就直接沿用起始节点中的那两个值。

![](img/6d2ae1add93366cd2ce00c805894e138.png)

#### 3）结束节点

最后是输出节点，目标是获取小红书笔记的全部信息。

![](img/ee76f6c1015e26973999f05b60a5e0ba.png)

#### 4）发布工作流

全部节点设置好之后，点击右上角的“发布”按钮，发布工作流。

![](img/d47b6365e50e586a84258598b689de9b.png)

### 3、编写提示词

工作流发布完毕后，返回智能体页面，将刚才构建的工作流添加进去。

![](img/cb895bb0ac75a6bf44011bd72bf0b875.png)

接着在左侧编写提示词。

需要注意，工作流需要 Cookie 和笔记链接两个输入值。在实际使用中，笔记链接会在多维表格里填写，而 Cookie 则是在配置字段捷径阶段输入。

因此，提示词里必须加入 {{cookie}} 这个变量。

![](img/bfa9a1dd3a6934847fda286ad07c1d12.png)

### 4、发布智能体

配置完成后先做个测试，如果能正常输出笔记信息，说明智能体已经配置成功。此时点击右上角“发布”。

![](img/9e3b8d99a96cfa7516b274ed8290ab5d.png)

在发布页面选择“飞书多维表格”。

![](img/0ce37c5384d2e138db730f38b781955a.png)

配置多维表格相关信息时，注意两个字段的类型必须选对。

![](img/ab5d6e8a778e7117bfc298a686b51f1e.png)

设置完成后，完善上架信息，在表单里勾选“仅自己使用”，审核速度会更快。

![](img/b8f0085a48b12db3040382c061124db5.png)

![](img/7e1ccd67b7d8b177eb1a05ce8bc25eb2.png)

发布之后，多维表格会显示“审核中”，需要等待官方审核，这会花一点时间。

![](img/ba782bc7c224df89dd9fa65354cd77a0.png)

当“待审核”状态消失，就代表审核已经通过，接着就可以去配置飞书多维表格了。

## 三）多维表格配置

### 1、配置笔记分析字段捷径

新建一个多维表格，第一列用来存放对标笔记链接，再新增一列来配置 Coze 发布过来的字段捷径。

![](img/310eaa38c47c3a475d59d0cc44231701.png)

第一次使用时，需要用智能体的全称来搜索（即 Coze 中设置的名称）。Coze 智能体审核通过后，飞书多维表格可能会有延迟，如果一时搜不到，可以隔天再试。

选好字段捷径之后，配置要分析的笔记链接和 Cookie。

![](img/fb60a2c50931b19dc30a2b991bd1a3dd.png)

配置完成后生成数据测试一下，就能看到小红书笔记的完整信息已经获取到了。

![](img/46b9d739bdbebad4e6522bacce6bbfaa.png)

### 2、信息提取与分析

这一步和场景一中的“拆解对标笔记”操作完全一样，详情可移步查看：[三）拆解对标笔记](https://mailabmarket.feishu.cn/docx/MvScdmPpjo9uBPxRLy4c19Q8nbe#share-Kvl4dVCtCoyWQfxaF31cjx95nDf)

### 3、持续更新

日后刷对标时，只要遇到有参考价值的小红书笔记，直接把笔记链接粘贴进来，就能自动完成分析。

![](img/bcc337d7606044470eb4727682ad192a.png)

# 附：如何获取小红书 cookie

![](img/8d68f8b38269069521dd0b08197d94b6.png)

打开小红书主页并登录后，点击鼠标右键，选择最下方的“检查”。

如下图所示，在检查界面依次点击：

**“Network（网络）”>>“Fetch/XHR”>>主页**面的“推荐”按钮>>“homefeed”

![](img/1c20f2e047498ab1c241ce6aa2ea72d2.png)

点击“homefeed”，在弹出的左右侧界面中，选择“Headers（头部）”下的“Request Headers（请求头部）”。随后可以看到一个“Cookie”项，将右侧全部内容复制下来，这就是所需的小红书 Cookie。

![](img/c17b2f6de4f4ab96cd2bf60f38c2868c.png)

# 总结

到此，针对小红书对标收集的两种常见场景，我们都已经完成了快速分析。

两种方法的本质相同：**都通过 Coze 中的“xhs_note_detail”插件获取小红书笔记的全部信息，**并以 JSON 格式输出，再借助多维表格中的“信息提取”字段捷径提取关键信息。

这样一来，在做小红书账号对标拆解环节时，就能快速、精准、细致地完成分析，效率直接拉满。

特别感谢洋哥，感谢破局！