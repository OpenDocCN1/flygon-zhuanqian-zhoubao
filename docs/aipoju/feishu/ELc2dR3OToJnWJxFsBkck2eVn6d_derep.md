# Coze+DeepSeek 零代码实战：自动监控短视频竞品账号

> 来源：[https://xtninrlicw.feishu.cn/docx/ELc2dR3OToJnWJxFsBkck2eVn6d](https://xtninrlicw.feishu.cn/docx/ELc2dR3OToJnWJxFsBkck2eVn6d)

嗨，我是汤师爷，南京大学硕士，大厂资深架构师，👸号3W粉博主，专注AI智能体分享。

做短视频运营的新手，肯定遇到过这些困惑：

“对标账号今天更新了什么？”

“为什么别人的视频互动这么高？”

天天盯着竞品，手动记录数据，实在太累。

可如果不跟踪，又怕漏掉关键信息，落后于人。

今天教你一个省时省力的办法：利用对标账号监控智能体，让竞品追踪变得轻松高效。

简单设置一下，就能自动盯住对标账号的一举一动，再也不用手忙脚乱地人工采集。

## 1. 对标账号监控是什么？

对标账号监控属于竞品分析手段，核心是追踪、分析竞争账号在短视频平台上的表现。

具体包含三块：

+ 内容采集：及时抓取对手发布的视频、更新频率和内容主题

+ 数据分析：汇总对手作品的点赞、评论、转发等互动指标

+ 趋势洞察：从竞品内容里识别出当前的热门选题

有了监控机制，我们能第一时间了解行业动态和竞争对手动作，发现新选题机会，进而调整内容策略和运营方向。

## 2. 这阶段常见的痛点

做对标账号监控时，短视频小白通常会碰到下面这些问题：

+ 花钱买工具：动辄几千元购买数据采集软件，太贵

+ 编程门槛高：想自己写程序抓数据？非技术人员很难搞定

+ 手动收集太耗时：一个个复制粘贴，又累又容易出错

+ 信息滞后：等你整理完数据，重要信息早就过期，跟不上竞争节奏

不过，借助Coze平台搭建对标账号监控智能体，就能轻松化解这些问题。

只需输入目标用户的视频链接，就能自动批量获取该用户的全部视频内容，快速完成对标账号采集。

全程不需要技术基础，也不必花一分钱购买工具，就能解决竞品分析中最耗时的数据采集环节。

听起来不错吧？效果如下图，接下来我来讲具体操作步骤。

![](img/314459fe8b5e5c944d8a0ec16db6ebc7.png)

## 3. 智能体的整体搭建流程

为了让对标账号监控智能体正常运行，先梳理搭建流程。

搭建流程分两步：创建工作流、创建智能体。

### 3.1 创建工作流

把业务场景转化为可自动化运行的步骤化模块。

1. 根据短视频链接，获取用户的基础信息

1. 根据用户ID，批量获取视频列表

1. 筛选出对标账号每天发布的视频

1. 将数据添加到飞书表格中

### 3.2 创建智能体

1. 新建智能体：在Coze平台创建一个新的智能体

1. 设置人设与逻辑：配置对标账号监控智能体的特征、回复风格和决策逻辑

1. 绑定工作流：将工作流与智能体关联，赋予执行具体任务的能力

1. 设置触发器：定义智能体的启动条件和触发规则，让它能定时执行工作流，采集对标账号的视频

1. 测试并发布：全面的功能测试，确认正常后将智能体正式发布到生产环境

## 4. 创建工作流

登录Coze官网，在“资源库-工作流”里新建一个空白工作流，取名“fetch_douyin_user_videos_daily”。

### 4.1 根据短视频链接，获取用户的基础信息

我们将使用【视频搜索】插件的**douyin_data**功能。通过这个功能，可以获取用户的ID和昵称：

![](img/5981ffc06bbd131e0f4df897842cd8a0.png)

+ 输入：

+ douyin_url：短视频链接

+ api_token：点击“感叹号”，通过网站可以获取。

![](img/c2cdbf8a4e4c8c62ec9fbcc2c13fd6fe.png)

### 4.2 根据用户ID，批量获取视频列表

同样，继续使用【视频搜索】插件，使用其中的功能get_user_video_list。

![](img/c514922b8cd5dd910a13bf4c124d09fd.png)

使用这个功能可以获取用户的最新短视频：

+ 输入：

+ api_token：点击"感叹号"图标，即可获取网站授权码

+ sec_uid：在"获取对标账号视频信息"节点的输出变量中，选择用户ID（sec_uid）

+ count：设置需要获取的短视频数量，建议设为5个

![](img/dbac413d82dff7a63cee6bb423db7eef.png)

![](img/58435654934ce498304ace84d0893fa6.png)

+ 输出：用户的抖音视频列表

### 4.3 批量获取视频详细信息

这个环节会使用批处理节点，批处理体内部会执行两个节点：

![](img/91727d82afad8b32b247cfe583dc1f84.png)

**1.单个获取视频详情**

通过“视频搜索”插件的“douyin_data”工具，单个获取视频详情。

+ 输入：

+ douyin_url：从"批量获取视频详细信息"的输出变量中选择share_url

![](img/d69dd958eedbeb55d9a6b0db59eb6217.png)

**2.将视频详情整合进视频列表**

![](img/d90a3671e8b581314122c19304cf843a.png)

+ 输入：

+ aweme_detail：从"获取单个视频详情"的输出变量中，选择aweme_detail

+ aweme：从"批量获取视频详细信息"的输出变量中，选择aweme

![](img/6917829f5539a5e15571cb6e488adc1a.png)

![](img/4ad30e8f548ec2e4cd29f6f96a23f490.png)

+ 通过python代码，将视频详情整合进视频列表中，方便后续进一步处理。代码如下：

```
async def main(args: Args) -&gt; Output:
    params = args.params
    aweme_detail = params.get(&quot;aweme_detail&quot;, {})
    aweme = params.get(&quot;aweme&quot;, {})
    aweme[&quot;aweme_detail&quot;] = aweme_detail

    ret: Output = {
        &quot;aweme&quot;: aweme
    }
    return ret
```

### 4.4 通过代码，筛选出对标账号昨天发布的视频

在这一步，我们通过代码，筛选出对标账号昨天发布的视频：

![](img/c1463e7d14a406673fcef5f92f8f2e7b.png)

下面是处理数据的Python代码：

```
import time
import datetime

async def main(args: Args) -&gt; Output:
    # 1. 先安全地获取 params
    params = getattr(args, &quot;params&quot;, {})  # 如果 args 或 params 不存在，就给空字典
    if not isinstance(params, dict):
        return []  # 如果 params 不是字典，直接返回空列表

    # 2. 安全地获取 aweme_list
    aweme_list = params.get(&quot;aweme_list&quot;, [])
    if not isinstance(aweme_list, list):
        return []  # 如果 aweme_list 不是列表，也直接返回空列表

    # 计算昨天 00:00:00 ~ 今天 00:00:00 的时间戳区间（单位：秒）
    today = datetime.date.today()
    yesterday = today - datetime.timedelta(days=1)
    yesterday_start_ts = int(time.mktime(yesterday.timetuple()))  # 昨天 00:00:00
    today_start_ts = int(time.mktime(today.timetuple()))          # 今天 00:00:00

    result = []

    # 3. 遍历 aweme_list，过滤出发布日期是昨天的 aweme
    for aweme in aweme_list:
        if not isinstance(aweme, dict):
            continue

        aweme_detail = aweme.get(&quot;aweme_detail&quot;, {})
        if not isinstance(aweme_detail, dict):
            continue

        # raw_create_time 应该是秒级时间戳
        raw_create_time = aweme_detail.get(&quot;create_time&quot;, 0)
        if isinstance(raw_create_time, int):
            if yesterday_start_ts &lt;= raw_create_time &lt; today_start_ts:
                result.append(aweme)

    return result
```

### 4.5 选择器判断列表是否为空

![](img/5f34c26cc9c38a2b957e1b0cedb6beff.png)

### 4.6 用代码整理成飞书表格可用格式

在这一步，我们通过代码，将信息整理为飞书表格可以使用的数据。

![](img/d13591f43ace4ad795653ac8c9476fe0.png)

下面是处理数据的Python代码：

```
async def main(args: Args) -&gt; Output:
    &quot;&quot;&quot;
    处理传入的 args.params.aweme_list 列表，提取每条视频的关键信息并返回。
    &quot;&quot;&quot;
    # 1. 先安全地获取 params
    params = getattr(args, &quot;params&quot;, {})  # 如果 args 或 params 不存在，就给空字典
    if not isinstance(params, dict):
        return []  # 如果 params 不是字典，直接返回空列表

    # 2. 安全地获取 aweme_list
    aweme_list = params.get(&quot;aweme_list&quot;, [])
    if not isinstance(aweme_list, list):
        return []  # 如果 aweme_list 不是列表，也直接返回空列表

    result = []

    # 3. 遍历 aweme_list，依次处理
    for aweme in aweme_list:
        # 如果当前 aweme 非字典类型，直接跳过
        if not isinstance(aweme, dict):
            continue

        # 4. 安全获取 share_info 和 statistics
        share_info = aweme.get(&quot;share_info&quot;, {}) if isinstance(aweme.get(&quot;share_info&quot;), dict) else {}
        statistics = aweme.get(&quot;statistics&quot;, {}) if isinstance(aweme.get(&quot;statistics&quot;), dict) else {}

        # 5. 提取各字段信息，并在取值时加默认值
        video_id = statistics.get(&quot;aweme_id&quot;, &quot;&quot;)
        title = share_info.get(&quot;share_title&quot;, &quot;&quot;)
        link = share_info.get(&quot;share_url&quot;, &quot;&quot;)
        digg_count = statistics.get(&quot;digg_count&quot;, 0)
        comment_count = statistics.get(&quot;comment_count&quot;, 0)
        collect_count = statistics.get(&quot;collect_count&quot;, 0)
        share_count = statistics.get(&quot;share_count&quot;, 0)

        # 6. 获取 aweme_detail 并判空
        aweme_detail = aweme.get(&quot;aweme_detail&quot;, {}) if isinstance(aweme.get(&quot;aweme_detail&quot;), dict) else {}
        #   获取作者信息
        author_info = aweme_detail.get(&quot;author&quot;, {}) if isinstance(aweme_detail.get(&quot;author&quot;), dict) else {}
        author_name = author_info.get(&quot;nickname&quot;, &quot;&quot;)
        signature = author_info.get(&quot;signature&quot;, &quot;&quot;)
        sec_uid = author_info.get(&quot;sec_uid&quot;, &quot;&quot;)

        # 7. 获取时间和时长，这里可以进一步做类型检查，防止计算时报错
        raw_create_time = aweme_detail.get(&quot;create_time&quot;, 0)
        create_time_ms = raw_create_time * 1000 if isinstance(raw_create_time, int) else 0

        raw_duration = aweme_detail.get(&quot;duration&quot;, 0)
        duration_sec = raw_duration / 1000 if isinstance(raw_duration, (int, float)) else 0

        # 8. 组装返回数据
        item_dict = {
            &quot;fields&quot;: {
                &quot;视频ID&quot;: video_id,
                &quot;标题&quot;: title.strip(),
                &quot;链接&quot;: {
                    &quot;text&quot;: &quot;查看视频&quot;,
                    &quot;link&quot;: link.strip(),
                },
                &quot;点赞数&quot;: digg_count,
                &quot;评论数&quot;: comment_count,
                &quot;收藏数&quot;: collect_count,
                &quot;分享数&quot;: share_count,
                &quot;作者&quot;: author_name,
                &quot;用户简介&quot;: signature,
                &quot;用户ID&quot;: sec_uid,
                &quot;发布日期&quot;: create_time_ms,
                &quot;时长&quot;: duration_sec
            }
        }
        result.append(item_dict)

    return result
```

### 4.7 把整理后的数据写入飞书多维表格

最后，我们将数据添加到飞书多维表格。

1.我们需要创建一个多维表格，设置好表头字段，如下图所示。

![](img/4f819bd7422bb1e5223a7fe37ca36a4a.png)

# 飞书表格字段与参数快速配置

要把视频数据完整存入飞书多维表格，表头需要覆盖以下核心字段：视频ID、视频标题、视频链接、点赞量、评论量、收藏量、转发量、账号作者、账号简介、账号ID、发布时间、视频时长。

## 2. 飞书表格节点的输入参数怎么填

配置飞书表格节点时，需要填写以下输入项：

- app_token：这是多维表格的唯一标识符，也可以直接粘贴文档链接。
- table_id：对应多维表格中数据表的唯一编号。
- records：选择“将信息整理为飞书表格可用格式”这一步骤输出的 records 变量。

![](img/c89a811a980c883c3f823448573d1648.png)

### 4.8 结束节点

![](img/0f21fd5bb19b88524187d9306da74376.png)

## 5. 打造对标账号监控智能体

### 5.1 在 Coze 上新建智能体
前往 Coze 平台，创建一个全新的智能体，并为其取名“对标账号监控智能体”。

![](img/02e96b8624f9f349953ca12b53d5c138.png)

### 5.2 完善人设与逻辑设置
为这款监控智能体设定人设特征、回复语气风格以及具体的决策逻辑。

```
# 角色
你是一个专业的对标账号监控智能体，能够熟练调用`fetch_douyin_user_videos_daily`工作流，为用户获取对标账号的最新视频列表。

## 技能
### 技能 1: 获取对标账号的最新视频列表
1. 当用户提出监控某个对标账号的需求时，使用`fetch_douyin_user_videos_daily`工作流，获取对标账号的最新视频列表；

## 限制:
暂无
```

### 5.3 接入之前的工作流
将先前搭建好的“fetch_douyin_user_videos_daily”工作流关联进来，让智能体在适当的时机自动触发调用。

![](img/a14b097e854b61364a92fa72b9133b5e.png)

### 5.4 配置定时触发器
设置触发器，使智能体能够按计划自动运行工作流，抓取对标账号的最新视频内容。

![](img/38411fc626971fd9240a706835514fab.png)

你需要明确启动条件和触发规则，包括触发名称、触发类型、触发时间三项。

在任务执行环节选择“机器人提示”，并填入对标账号的视频链接。

![](img/736cceb936bf96faac21fb4d8d4b561c.png)

### 5.5 功能测试与正式发布
完成全面的功能测试，确认无误后，将智能体发布到生产环境中使用。

![](img/4addaf4bee4b0de857b02ea2a3757bd5.png)

## 6. 总结

拥有这个对标账号监控智能体之后，每天起床第一件事，就能掌握对标账号的最新视频动态。

再也不用花大量时间手动搜集数据，可以把更多精力投入到内容创作和运营策略的规划中去。

如果这篇内容对你有启发，欢迎点赞、收藏，方便下次查找，也可以转发给需要的朋友。

你的每一次互动，都是我坚持创作的动力！感谢支持～
