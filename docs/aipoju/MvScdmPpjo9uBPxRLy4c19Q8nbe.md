# coze+飞书多维表格：从 0 到 1 打造小红书对标收集+拆解系统，效率拉满（保姆级教程）

> 来源：[https://mailabmarket.feishu.cn/docx/MvScdmPpjo9uBPxRLy4c19Q8nbe](https://mailabmarket.feishu.cn/docx/MvScdmPpjo9uBPxRLy4c19Q8nbe)

大家好，我是明鉴，练习时长一年半的破局行动家。

定位从 RPA 开始，逐步到现在的 AI 智能体出海拓客公司的 CPO，曾担任多期破局 RPA 教练，组织过很多场线下活动，也服务过几十家大大小小的客户团队。

通过这两年的经历，我对 AI 在商业、流量上面有了**一些心得，值此洋**哥正好发起智能体赏金猎人活动，我就介绍一下团队比较常用的智能体在小红书上的应用实操。

全程比较干货，**保证你实操完能够**搭建属于自己的小红书对标拆解系统！

准备好🥤，话不多说，开始！

（全文 4000 字，预计 30min）

做过小红书的小伙伴都知道，在做账号的时候，最重要的环节之一，就是找对标，然后将对标进行拆解分析，从而创作出我们自己的作品。

在收集对标和拆解对标这两个环节，很多小伙伴会很头疼。

![](img/3dad6845e00968bf832a40763fb13702.png)

那么多账号和笔记，一条一条收集，然后再一条条拆解，非常耗费时间。

飞书多维表格中虽然有“小红书助手”插件，但是有数量限制，而且获取到的信息有限，灵活性也不佳。

今天给大家分享一套流程，只用【coze+多维表格】，就可以打造出一套批量收集小红书对标+高效拆解对标的系统。

# 场景概述

我们日常收集对标的时候，主要有两种场景：

+   **场景一：找到某个对**标博主，收集这个对标博主的所有笔记进行分析

+   场景二：日常刷对标笔记，对**有参考价值的笔记**进行分析

下面就基于这两种场景，分别介绍对应的解决方案。

# 场景一：批量收集对标博主笔记

> **适用场景：找到某个**对标博主，收集这个对标博主的所有笔记进行分析

## 一）流程拆解

两个部分：

+   对标收集：输入博主主页链接，获取该博主所有笔记，并同步写入飞书多维表格

+   对标拆解：通过飞书多维表格字段捷径，拆解对标笔记的内容和数据

## 二）收集对标笔记

> **流程：输入****博主主页链接**，获取该博主所有笔记，并同步写入飞书多维表格

> **实现方式：coze 工作流**

### 1、效果预览

先看下整体的运行效果：

![](img/14d8db4d19c6e5c06336b1893d60aa44.png)

[收集小红书对标-效果展示.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/JYRvbe0oYoRqouxOu4FcxWSZnoc)

下面一步一步拆解 coze 工作流。

### 2、coze 工作流概览

![](img/e5801bd545cb809c22d3cbc5b4425c56.png)

看起来有点复杂，拆解一下就很清晰了。

![](img/8174397d2822c111d474f068887b68fe.png)

输入：小红书博主主页链接

输出：小红书博主信息（单条）、小红书笔记信息（多条）【在飞书多维表格】

### 3、新建飞书多维表格

在搭建工作流之前，需要先在飞书新建一个多维表格，需要包含两张表，分别用来存放博主信息和笔记信息，两张表都需要先预置一列，放这些信息，如下图所示：

列名会在流程中关联，这个后面会介绍。

![](img/12558deff7b940b26ac1702d837b484b.png)

### 4、搭建 coze 工作流

下面开始搭建工作流，进入 coze，在工作空间中，新建一个工作流。

![](img/c64786efadd957e90d6718e70e1c7a8c.png)

#### 1）开始节点

开始节点，输入有 3 个值：

+   对标博主主页链接

+   小红书 cookie（获取方式在最后一部分）

+   飞书多维表格地址

![](img/40418b181ac573b2df4c3dbcff2e35c2.png)

#### 2）博主笔记获取节点

在插件中找到小红书插件，选择“xhs_auther_notes”，点击“添加”。

![](img/8793b4dee0fa2cc744f84bf70a1cb041.png)

这个节点需要输入两个变量：**小红书 cookie**，博主主页链接（都是“开始”那一步的输入）。

![](img/55162696d9dcb5f1d5df780a28be6847.png)

在信息抓取到之后，下面需要分两条路来走，一条是同步博主信息，另一条是同步笔记。

这两条路的不同之处在于：

**博主信息是单条数据**，也就是输入博主主页信息，同步到飞书多维表格的，只是这个博主的信息；

**笔记是多条信息**，也就是输入博主主页信息，同步到飞书多维表格的，是这个博主的多条笔记。

我们先看同步笔记这条路径。

#### 3）批处理

这里加了一个批处理节点，用了“xhs_**note_detail”这个**插件，作用是弥补上一步获取数据不全的问题，这里批量完善笔记信息。

先看批处理节点的输入，这里我们要批处理的内容，就是小红书博主的所有笔记。

![](img/c589845bb71665ae982f0489ee103abb.png)

然后用“xhs_note_detail”对笔记数据补全的节点，设置如下图所示，这一步也需要用到小红书 cookie。

![](img/b44cecebe951119300be01b8ff5a5fcc.png)

最后，设置批处理节点的输出，我们需要是小红书笔记的所有信息。

![](img/c7dfa2b26048fcb6596f3fe91890b7e8.png)

#### 4）代码节点

接着，对获取到的数据做格式整理，这里需要用到代码节点。

代码节点作用是，中构建一行数据的固定格式，将列数据写好发送到多维表格，以 JSON 格式处理。

对笔记数据的处理如下图所示：

![](img/3447c3e031082a5107eb3f8cd3e7db4b.png)

代码如下：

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

这里需要注意的是，在多维表格中，需要与代码中相匹配的列名称。

对博主列的数据处理同理，只是这里同步到飞书表格的数据是单条的。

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

#### 5）多维表格节点

接着，在 coze 中搜索飞书多维表格插件，添加“add_records”，也就是向飞书多维表格中新增数据。

![](img/12d8b28fb872238be6fb1e9c7de50b60.png)

这个节点配置需要三个输入：

第一个是飞书多维表格的地址（开始节点的输入）。

第二个是工作流抓取到的数据，也就是上一步代码节点的输出。

第三个是表格的 id 或者名字，因为咱们这个流程有对标博主和对标笔记两张表，这个值是为了让流程知道数据要写入哪张表。

用“table_id”和“table_name”哪一个区分都可以。

“table_id”获取方式如图：

![](img/ba97b4696e22bc0dd063173ba2d31e35.png)

“table_name”获取方式如图：

![](img/d52b3537db58b691e95db666bf40a182.png)

以“table_name”为例，两个节点的配置分别如下图所示：

![](img/620c6a855ef5155a3bdcdb315fa9e55e.png)

![](img/5e34df728846e418c448da9b253f5e65.png)

#### 6）结束节点

最后，就是结束节点了，因为我们最终获取到的数据已经写入了飞书多维表格，所以结束节点不配置输出也可以，或者配置为前一个节点的处理消息。

![](img/425e4eabc7f8f3654802fae28ed11dc2.png)

#### 7）试运行并授权

首次运行的话，会提示需要授权。点击上方“授权”按钮，或从链接进入进行授权即可。

![](img/f5b6bb9416dc78899c8eb338aa92e128.png)

授权后，再次运行，运行成功后，去飞书多维表格，就可以看到，博主和笔记已经都同步到多维表格中了。

![](img/46229e518d5f6c78cfdc0c7d57dd8d85.png)

![](img/352bfdf7a20a603f5a2eeb74e90fac83.png)

## 三）拆解对标笔记

### 1、信息概览

在飞书多维表格中的博主和笔记的数据，都是以 JSON 格式进行存储的。

单条内容如下图所示，咱们需要的信息基本上都包含了，在飞书多维表格用“信息提取”的字段捷径分离出来就可以。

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

### 2、关键信息提取

首先，我们要知道 JSON 中的每一个字段的含义。

![](img/06e31bf6b2fd040c41eeb88983a4892e.png)

![](img/5cfc79f6d29bf7bd2af4b669228c3da3.png)

用飞书多维表格“信息提取”字段捷径，就可以批量提取出对标笔记和博主的信息了。

![](img/390732afacacd9650996d351270560cf.png)

这里需要注意下，在提取笔记数据时，点赞、收藏、评论如果是过万的，它是以“N 万+”这种格式显示的，所以我们需要在自定义提取要求中加一个指令“输出结果为数字”。

![](img/89b02025dcedcee06a6567264d8d896e.png)

### 3、数据分析

前面我们相当于取出了绝对数据，下面我们需要计算出相对数据。

**举个例子，同样是万赞的笔记，来自于万**粉博主和来自于千粉博主，意义是不一样的。

如果是来自于千粉博主，说明这个笔记破圈了，也就是突破了博主现有的分析群体，得到了更多的推荐，这样的笔记的参考意义更大。

所以，我们需要计算相对值。

对于笔记的分析，因为我们需要参考笔记作者的粉丝体量，为了方便，可以把“对标博主”那张表的数据，引入到“对标笔记”这张表，如下图所示。

![](img/8c1e593e1f61e657101080dce01f276a.png)

接着，可以计算赞粉比，赞粉笔高，说明笔记破圈**了，获得**了更多的推荐，从中我们还可以找到低粉爆文的笔记。

![](img/6926df13fc7ee55ece5bf8dd01b824b4.png)

# 场景二：日常刷对标收集笔记

> 适用场景：日常刷对标，**找到值得对标的笔记**，对这个单条笔记做分析

## 一）流程拆解

![](img/0b5ef65502bc9ff045b7dabb3e112ce1.png)

两个部分：

+   在 coze 中搭建笔记分析智能体，并发布成为飞书多维表格的字段捷径

+   在飞书多维表格配置字段捷径，批量分析对标笔记信息

## 二）笔记分析智能体

### 1、创建智能体

![](img/817718c995f9e23b1e8bd84dcdecf9b4.png)

### 2、搭建工作流

点击“确认”后，进入到智能体编辑页面，点击“工作流”后面的“+”，新建一个工作流。

![](img/a94dbdfeaa162d58415444f3385ebc8d.png)

先看下整体的流程，在这个工作流中，我们除了“开始”和“结束”节点，再加一个节点就可以了。

![](img/2ffc8500708fbcba74a17c1d605467f3.png)

#### 1）开始节点

这个工作流的输入有两：小红书 cookie，小红书笔记链接。

![](img/7f9aed5a28b2fd10156021cc89faaba6.png)

#### 2）笔记分析节点

在第二个节点，添加笔记分析插件，搜索“小红书”，把“xhs_note_detail”这个插件添加进来，如下图所示。

![](img/adc4e775d7c6015d1e1663248ec79501.png)

![](img/97e5e37d5e225fbb442ee21a3ed89b70.png)

这个节点的输入主要就开始节点的两个输入。

![](img/6d2ae1add93366cd2ce00c805894e138.png)

#### 3）结束节点

输出节点，我们要获取的就是小红书笔记的所有信息。

![](img/ee76f6c1015e26973999f05b60a5e0ba.png)

#### 4）发布工作流

所有节点配置完成后，点击右上角“发布”，发布工作流。

![](img/d47b6365e50e586a84258598b689de9b.png)

### 3、编写提示词

工作流发布后，回到智能体界面，把刚才分工作流添加进来。

![](img/cb895bb0ac75a6bf44011bd72bf0b875.png)

然后在左侧撰写提示词。

这里要注意一点，工作流的输入有 cookie 和小红书笔记链接两个值，未来我们要在多维表格中输入小红书笔记链接，cookie 则是在配置字段捷径的时候填写。

所以提示词中要加入{{cookie}}这个变量。

![](img/bfa9a1dd3a6934847fda286ad07c1d12.png)

### 4、发布智能体

配置好后，再测试一下，能成功输出博笔记息，说明智能体的配置 OK 了，点击右上角“发布”。

![](img/9e3b8d99a96cfa7516b274ed8290ab5d.png)

在发布页面，选择“飞书多维表格”。

![](img/0ce37c5384d2e138db730f38b781955a.png)

配置下多维表格的信息，这里注意两个字段的类型不要选错。

![](img/ab5d6e8a778e7117bfc298a686b51f1e.png)

配置好后，完善上架信息，记得在表单中选择“仅自己使用”，这样审核会快一点。

![](img/b8f0085a48b12db3040382c061124db5.png)

![](img/7e1ccd67b7d8b177eb1a05ce8bc25eb2.png)

发布后，多维表格这里会显示“审核中”的状态，我们等着官方审核，需要一点时间。

![](img/ba782bc7c224df89dd9fa65354cd77a0.png)

看到“待审核”的状态消失，就说明审核完成了，就可以去配置飞书多维表格了。

## 三）多维表格配置

### 1、配置笔记分析字段捷径

新建一个多维表格，一列用来存放对标笔记链接，后面新增一列，配置咱们在 coze 发布过来的字段捷径。

![](img/310eaa38c47c3a475d59d0cc44231701.png)

注意，第一次使用要用全称搜索（也就是 coze 中智能体的名称）。

coze 智能体审核通过后，飞书多维表格可能会有延时，如果迟迟搜不到，可以第二天再试下。

选择好字段捷径后，配置我们要分析的笔记链接和 cookie。

![](img/fb60a2c50931b19dc30a2b991bd1a3dd.png)

配置好后，生成数据试一下。可以看到我们已经获取到了小红书笔记的全部信息。

![](img/46b9d739bdbebad4e6522bacce6bbfaa.png)

### 2、信息提取与分析

这一步与场景一【 [三）拆解对标笔记](https://mailabmarket.feishu.cn/docx/MvScdmPpjo9uBPxRLy4c19Q8nbe#share-Kvl4dVCtCoyWQfxaF31cjx95nDf) 】操作一致，可移步查看。

### 3、持续更新

后续我们在刷对标的时候，遇到有参考价值的小红书笔记，就可以直接把笔记链接粘贴进来，自动分析了。

![](img/bcc337d7606044470eb4727682ad192a.png)

# 附：如何获取小红书 cookie

入口：https://www.xiaohongshu.com/explore

进入小红书主页并登录，点击“右键”进入最下面的“检查”。

![](img/8d68f8b38269069521dd0b08197d94b6.png)

如下图所示，在检查界面，依次点击：

**“Network（网络）”>>“Fetch/XHR”>>主页**面的“推荐”按钮>>“homefeed”

![](img/1c20f2e047498ab1c241ce6aa2ea72d2.png)

点击“homefeed”，在左右弹出的界面中，选择“Headers（头部）”下面的“Request Headers（请求头部）”。

下面可以看到有一个“Cookie”项，把右侧所有的内容复制下来，就是我们要的小红书 cookie。

![](img/c17b2f6de4f4ab96cd2bf60f38c2868c.png)

# 总结

到这里，针对于小红书对标收集的两种常见场景，我们都做快速分析。

两种方式的本质，**都是通过 coze 中的“xhs_note_detail”插件，获取到小红书笔记的全部信息，**并以 JSON 格式输出，然后通过多维表格中的“信息提取”字段捷径提取重要信息。

这样，我们在做小红书账号拆对标的环节，就可以快速、准确、细致地分析，效率拉满。

感谢洋哥，感谢破局！