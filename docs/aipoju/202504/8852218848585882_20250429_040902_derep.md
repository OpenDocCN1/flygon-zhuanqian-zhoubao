# DeepSeek+Coze 实操：零基础搭建对标账号监控智能体

各位好，我是汤师爷，南大硕士，大厂资深架构师，👸号3W+粉丝，专注AI Agent实战分享。

短视频运营新手通常会卡在这样几个问题里：对标账号今天更新了哪些作品？为什么别人的视频互动这么好？每天死盯着竞品，手动记录数据，又累又低效。可要是不监控，又怕漏掉关键信息，落后于竞争对手。

今天，我想跟大家分享一个省时省力的法子：用对标账号监控智能体，把竞品追踪做得又快又准。简单配置一下，就能自动捕捉对标账号动态，再也不用手忙脚乱地搜集数据。完整教程已放到飞书文档，戳这里查看：

---

## 1. 对标账号监控的本质

对标账号监控本质上是一种竞品分析手段，核心是追踪并剖析竞争对手在短视频平台上的发布表现。

它主要包含三块内容：

内容采集：及时抓取竞品视频、发布频次、内容主题

数据分析：汇总并研究竞品内容的互动数据，比如点赞、评论、转发

趋势洞察：从竞品内容中发现热门选题

做好对标监控，我们可以及时掌握行业动态和竞品动向，挖掘新的选题机会，进而优化内容策略和运营方向。

## 2. 新手做监控常见的坑

在做对标账号监控时，短视频新手常会踩以下几个坑：

花钱购工具：动辄好几千的数据采集工具，价格不菲

编程门槛高：想亲手写爬虫抓数据？非代码高手很难搞定

手动收集太耗时：一个个复制粘贴，又累又容易出错

信息滞后：等你整理完数据，重要信息早已过时，跟不上竞争节奏

不过，今天利用Coze平台搭建对标账号监控智能体，就能轻松化解这些问题。

只需输入目标用户的视频链接，就能自动批量抓取该用户全部视频内容，轻松完成对标账号采集。

无需技术基础，也不用花一分钱购买工具，就能解决竞品分析中最费时的数据采集环节。

效果不错吧？如下图所示，接下来我来拆解具体操作步骤。

1e9e4876-2ed2-417e-9444-71f967db0f76.jpeg

## 3. 智能体搭建的整体流程

为了让对标账号监控智能体正常运转，先梳理搭建路径。

整个过程主要分为两步：搭建工作流、创建智能体。

3.1 搭建工作流

把业务场景拆解成可自动化执行的模块化步骤。

根据短视频链接，获取用户基础信息

根据用户ID，批量获取视频列表

筛选出对标账号当天发布的视频

将数据写入飞书表格

3.2 创建智能体

新建智能体：在Coze平台新建一个智能体

设定人设与逻辑：配置对标账号监控智能体的角色特征、回复语风格和决策逻辑

绑定工作流：把工作流与智能体关联，赋予其执行具体任务的能力

设置触发器：定义智能体的启动条件和触发规则，使其定时运行工作流，采集对标账号视频

测试并发布：完成全面功能测试，确认无误后正式发布至生产环境

## 4. 具体搭建工作流

登录Coze官网，进入“资源库-工作流”，新建空白工作流，命名为“fetch_douyin_user_videos_daily”。

4.1 根据短视频链接，获取用户基础信息

使用【视频搜索】插件的douyin_data功能，即可获取用户ID和昵称：

435104cf-2400-4bf8-922c-2b109784de86.jpeg

输入项：

douyin_url：短视频链接

api_token：点击“感叹号”，通过网站获取

acf0cce8-ccb8-4143-9513-373f2e39a05a.jpeg

4.2 根据用户ID，批量获取视频列表

继续使用【视频搜索】插件，调用其中的get_user_video_list功能：

c0c2c2ce-88a3-4207-9d31-30f7a4532ee1.jpeg

通过该功能，可以获取用户的最新短视频：

输入：

api_token：点击“感叹号”图标，获取网站授权码

sec_uid：在“获取对标账号视频信息”节点的输出变量中，选取用户ID（sec_uid）

count：需要抓取的短视频数量，建议填5个

a07dbeaa-df61-447a-b638-d242b9bc30b5.jpeg

0c02c9c3-5015-4675-9326-a087611c41c2.jpeg

输出：用户的抖音视频列表

4.3 批量获取视频详细信息

这一环节使用循环节点，循环体内部包含两个节点：

69a11b67-4bd6-4b54-af94-6e89e7623097.jpeg

1. 单独获取视频详情

通过“视频搜索”插件的“douyin_data”工具，单独获取视频详情。

输入：

douyin_url：从“批量获取视频详细信息”的输出变量中，选择share_url

f7f05c92-71f6-40a9-ba6c-3541cbda958d.jpeg

2. 将视频详情整合进视频列表

97be2e5d-80a3-4435-897a-93f6241104b6.jpeg

输入：

aweme_detail：从“获取单个视频详情”的输出变量中，选择aweme_detail

aweme：从“批量获取视频详细信息”的输出变量中，选择aweme

cc756a9a-4578-4fa1-8c41-8955950b626b.jpeg

50dc333f-b6f3-4f2b-8a32-7dbf3f7785f4.jpeg

使用Python代码，把视频详情整合进视频列表，方便后续处理。代码如下：

[PRE*]
async def main(args: Args) -> Output:

    params = args.params

    aweme_detail = params.get("aweme_detail", {})

    aweme = params.get("aweme", {})

    aweme["aweme_detail"] = aweme_detail

    ret: Output = {

        "aweme": aweme

    }

    return ret
[/PRE*]

4.4 通过代码，筛选出对标账号昨天发布的视频

在这一步，我们通过代码，筛选出对标账号昨天发布的视频：

5b8435d1-a553-435d-86dc-65aaa1853e84.jpeg

下面是处理数据的Python代码：

[PRE*]
import time

import datetime

async def main(args: Args) -> Output:

    # 1. 先安全地获取 params

    params = getattr(args, "params", {})  # 如果 args 或 params 不存在，就给空字典

    if not isinstance(params, dict):

        return []  # 如果 params 不是字典，直接返回空列表

    # 2. 安全地获取 aweme_list

    aweme_list = params.get("aweme_list", [])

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

        aweme_detail = aweme.get("aweme_detail", {})

        if not isinstance(aweme_detail, dict):

            continue

        # raw_create_time 应该是秒级时间戳

        raw_create_time = aweme_detail.get("create_time", 0)

        if isinstance(raw_create_time, int):

            if yesterday_start_ts <= raw_create_time < today_start_ts:

                result.append(aweme)

    return result
[/PRE*]

4.5 选择器判断列表是否为空

52ce0cac-cf45-44af-921e-db97b2368d12.jpeg

4.6 通过代码将信息整理为飞书表格可以使用的数据

在这一步，我们通过代码，将信息整理为飞书表格可以使用的数据。

1fa58bf3-ed16-47ea-ae8d-7f72939712c9.jpeg

下面是处理数据的Python代码：

[PRE*]
async def main(args: Args) -> Output:

    """

    处理传入的 args.params.aweme_list 列表，提取每条视频的关键信息并返回。

    """

    # 1. 先安全地获取 params

    params = getattr(args, "params", {})  # 如果 args 或 params 不存在，就给空字典

    if not isinstance(params, dict):

        return []  # 如果 params 不是字典，直接返回空列表

    # 2. 安全地获取 aweme_list

    aweme_list = params.get("aweme_list", [])

    if not isinstance(aweme_list, list):

        return []  # 如果 aweme_list 不是列表，也直接返回空列表

    result = []

    # 3. 遍历 aweme_list，依次处理

    for aweme in aweme_list:

        # 如果当前 aweme 非字典类型，直接跳过

        if not isinstance(aweme, dict):

            continue

        # 4. 安全获取 share_info 和 statistics

        share_info = aweme.get("share_info", {}) if isinstance(aweme.get("share_info"), dict) else {}

        statistics = aweme.get("statistics", {}) if isinstance(aweme.get("statistics"), dict) else {}

        # 5. 提取各字段信息，并在取值时加默认值

        video_id = statistics.get("aweme_id", "")

        title = share_info.get("share_title", "")

        link = share_info.get("share_url", "")

        digg_count = statistics.get("digg_count", 0)

        comment_count = statistics.get("comment_count", 0)

        collect_count = statistics.get("collect_count", 0)

        share_count = statistics.get("share_count", 0)

        # 6. 获取 aweme_detail 并判空

        aweme_detail = aweme.get("aweme_detail", {}) if isinstance(aweme.get("aweme_detail"), dict) else {}

        #   获取作者信息

        author_info = aweme_detail.get("author", {}) if isinstance(aweme_detail.get("author"), dict) else {}

        author_name = author_info.get("nickname", "")

        signature = author_info.get("signature", "")

        sec_uid = author_info.get("sec_uid", "")

        # 7. 获取时间和时长，这里可以进一步做类型检查，防止计算时报错

        raw_create_time = aweme_detail.get("create_time", 0)

        create_time_ms = raw_create_time * 1000 if isinstance(raw_create_time, int) else 0

        raw_duration = aweme_detail.get("duration", 0)

        duration_sec = raw_duration / 1000 if isinstance(raw_duration, (int, float)) else 0

        # 8. 组装返回数据

        item_dict = {

            "fields": {

                "视频ID": video_id,

                "标题": title.strip(),

                "链接": {

                    "text": "查看视频",

                    "link": link.strip(),

                },

                "点赞数": digg_count,

                "评论数": comment_count,

                "收藏数": collect_count,

                "分享数": share_count,

                "作者": author_name,

                "用户简介": signature,

                "用户ID": sec_uid,

                "发布日期": create_time_ms,

                "时长": duration_sec

            }

        }

        result.append(item_dict)

    return result
[/PRE*]

4.7 将数据写入飞书多维表格

最后，把数据添加到飞书多维表格。

1.首先创建一个多维表格，设置好表头字段，如下图所示。

0d4272e5-077d-482b-96f3-14db70670ee0.jpeg

表头字段包含视频的全部关键信息：视频ID、标题、链接、点赞数、评论数、收藏数、分享数、作者、用户简介、用户ID、发布日期、时长。

2.飞书表格节点填写正确的输入参数

输入：

app_token：多维表格的唯一标识符，支持输入文档 url。

table_id：多维表格数据表的唯一标识符

records：从“将信息整理为飞书表格可以使用的数据”的输出变量中，选择records

6d247f5f-c1dd-4940-b5a7-b507f3142b23.jpeg

4.8 结束节点

97186527-ae1c-481a-81ce-ce2ebb85c38e.jpeg

## 5. 创建智能体

5.1 新建智能体

在Coze平台新建一个智能体，命名为“对标账号监控智能体”。

d7a8c089-20f9-48c0-8b04-ba4ec1b73467.jpeg

5.2 设置人设与逻辑

配置对标账号监控智能体的特征、回复风格和决策逻辑。

# 角色

你是一个专业的对标账号监控智能体，能够熟练调用`fetch_douyin_user_videos_daily`工作流，为用户获取对标账号的最新视频列表。

## 技能

### 技能 1: 获取对标账号的最新视频列表

搭建完成后，你就拥有了一个全天候工作的竞品监控助手。不再手动刷页面，不再花高价购买工具，对标账号的每一次更新都尽在掌握。赶紧动手试试吧！

抖音对标账号怎么自动监控？智能体搭建指南

想盯住某个抖音对标账号，先调用 `fetch_douyin_user_videos_daily` 工作流，把对方最新发布的视频列表抓下来。

5.3 绑定工作流

把 `fetch_douyin_user_videos_daily` 工作流接入智能体，设定在合适的环节自动触发调用。

d485b654-cb7e-4ca5-8cf3-d55cd0f5e87f.jpeg

5.4 设置触发器

配置定时触发器，使智能体按照既定计划启动工作流，自动抓取目标账号的视频素材。

796c2e36-3d07-4433-a38f-0b760ad18b5b.jpeg

此时需要设定触发条件与运行规则，包括任务名称、触发方式以及执行时间点。进入执行环节时，选择机器人提示模板，并把对标账号的视频链接填入。

f10a85f3-a7e2-43d4-b661-72a6361985d5.jpeg

5.5 测试并发布

开展全面功能测试，确认运行无误后，将智能体部署到生产环境。

b7368559-91fc-4be6-a323-5bed9952fa71.jpeg

6. 总结

监控智能体搭建完成后，每天醒来就能第一时间掌握竞品账号的新视频和最新动态。

再也不用花大量时间人工搜集数据，你可以把精力更多地放在内容创作和运营策略制定上。

如果这篇内容对你有帮助，欢迎点赞、收藏，不迷路，也可以转发给有需要的朋友。

你的每一次互动，都是我继续创作的动力，感谢支持～