# 15秒完成销售统计，这个Coze工作流我直接开源了

大家好，我是XXX。之前有幸在赚钱三大部门轮转，跟着龙哥一路见证团队成长。每次赚钱要统计销售数据，人工手动弄30分钟只是保底，99%的情况下花的时间比这还长。后来我用Coze搭了一套工作流，同样数据量跑完只要15秒。

完整内容我放在飞书文档里了，欢迎跳转查看。之后我也会在龙哥的带领下，继续把干货分享给大家。

## 为什么做这个系统

赚钱的流量入口很多，什么10元产品、39元产品、星推官、👸号等等，渠道散。销售团队一共3个人，每个人手里还不止一个企微号，转化路径又分成私聊和直播。光是人数×转化方式，就有3×2=6种组合，再叠加各种来源，我设置变量的时候一口气设了40多个，基本把所有情况都覆盖了。

以前每次统计，人工至少要磨30分钟，99%的概率更久。更头疼的是，人手工点选多维表格里的多选选项，稍不留神就会勾错，导致数据算错。工作流只要逻辑转成代码后没问题，计算过程基本不会出错。

## 使用前提

我把这个工作流完全公开了，打包成zip文件（点击 Workflow-AnalyzeData_SiliaoZhibo-draft-6732 就能下载），大家按自己的业务改一改就能用。它适合用飞书多维表格记录业务的场景。想导入Coze的话需要开会员，不过只开第一个月就行，后面不用续。

## 工作流整体拆解

整个流程一共7个主要节点：

1. 开始节点：所有工作流必须有，负责把要处理的数据输入进来。本质就是IPO——输入、处理、输出。
2. 筛选条件节点：代码节点，生成一个json格式的筛选条件，方便从飞书多维表格里捞数据。
3. 飞书多维表格查询数据：用官方插件，直接把符合条件的数据查出来。
4. 统计循环节点：整个工作流的核心，里面有业务逻辑处理代码和中间变量设置。
5. 格式化数据节点：代码节点，把统计结果转成多维表格能接收的添加格式。
6. 统计数据存入表格：用官方插件把结果写回飞书多维表格。
7. 结束节点：所有工作流都需要，用来展示最终结果。

## 详细节点说明

### 开始节点

开始节点是工作流的入口，少了它流程根本跑不起来。它的作用就是把需要处理的原始数据喂给工作流。我这边要输入3个变量：

- `yuanbiao`：原始记录数据的飞书多维表格链接
- `Jilubiao`：统计结果要写入的飞书多维表格链接
- `qishu`：要统计的期数

### 筛选条件节点

这个节点是代码节点，里面写好了生成筛选条件的逻辑。输入变量就是开始节点传过来的`qishu`。它输出的是一段特定格式的json字符串，飞书多维表格的筛选就靠这个。示例格式类似：

```json
{
  "conditions": [
    {
      "field_name": "体验营期数开班日期",
      "operator": "is",
      "value": ["体27-0707"]
    },
    {
      "field_name": "是否退款",
      "operator": "doesNotContain",
      "value": ["已退款", "申请退款"]
    }
  ],
  "conjunction": "and"
}
```

我用它实现的筛选条件是：体验营期数开班日期等于指定期数，同时排除已经退款或申请退款的数据。具体字段规则可以参考飞书官方文档。

### 查询数据节点

这里直接用飞书官方插件，把筛选条件、表格链接（app_token）、查询条数（page_size）填进去就行。相当于官方帮你写好了代码，插件会把数据以特定格式输出，方便后续处理。

### 统计循环节点

这是整个工作流里最重要的部分。它是循环节点，内部包含业务逻辑代码。因为变量超过40个，截图截不全，大家可以下载zip导入Coze查看。整体逻辑是这样的：3个销售，每个人至少有2个企微账号，还要区分私聊成单和直播成单，再加上各渠道来源，一共40多个变量，需要把每个销售在每个渠道的表现都分得清清楚楚，才能做精细化管理。

代码核心部分是一个`myCount`函数，用来处理一个订单同时被多个销售跟进的情况。比如某条记录同时关联康豪、XXX、苏赛三个人，那就每个人各分1/3；关联两个人就各分1/2；只关联一个人就记1。这样能公平地把业绩归属到每个人头上。

### 格式化数据节点

统计完的数据还不能直接写入表格，需要先转成飞书多维表格添加记录时可以接受的格式，这也是个代码节点。

### 存入表格节点

用飞书官方插件，把格式化好的数据批量添加/更新到目标多维表格里。

### 结束节点

最后展示运行结果，整个流程跑完，15秒出统计报告。

这套工作流帮我从繁琐的手工统计里解放出来，准确率也高得多。如果你也用飞书多维表格管业务，不妨下载试试，按自己的需求改改，也许你的团队也能从30分钟变成15秒。

# 订单业绩自动归集：一段代码讲清全流程

销售管理里，一个订单常常会同时关联多位销售，还得区分免费、付费、星推官等不同来源，以及是否属于私聊成交。如果全部靠手工拆分，不仅耗时，还容易出错。下面这段 Python 代码的价值在于：把“谁跟单”和“订单来源”两个维度结合起来，自动完成业绩分摊与累计。我们按模块逐段拆开讲。

## 借用标准库处理 JSON

代码最先导入的是 `json`。它负责把 JSON 字符串转换成 Python 对象，或者反向序列化，后续解析输入参数时可以直接使用现成能力，无需重复造轮子。

[PRE*]
import json
[/PRE*]

## 业绩分摊函数

`myCount` 承担最核心的分配逻辑：通过三个跟单标记判断当前订单涉及哪几位销售，再按人数比例增加对应的累计值。

- 三人同时跟单：每人加 0.33
- 两人同时跟单：各加 0.5
- 只有一人跟单：该人加 1

函数末尾将三个数值返回，方便调用方接收更新后的结果。

[PRE*]
def myCount(KangHaoData,SusaiData,HaibinData,has_kanghao,has_haibin,has_susai):

    if has_kanghao and has_haibin and has_susai:

        SusaiData += 0.33

        KangHaoData += 0.33

        HaibinData += 0.33

    elif has_kanghao and has_haibin:

        KangHaoData += 0.5

        HaibinData += 0.5

    elif has_kanghao and has_susai:

        KangHaoData += 0.5

        SusaiData += 0.5

    elif has_haibin and has_susai:

        HaibinData += 0.5

        SusaiData += 0.5

    elif has_kanghao:

        KangHaoData += 1

    elif has_susai:

        SusaiData += 1

    elif has_haibin:

        HaibinData += 1

    return KangHaoData,SusaiData,HaibinData
[/PRE*]

## 读取入参与历史累计值

紧接着是一段较长的取数代码，但目的只有两个。

第一，从 `key_value` 中取出此前保存的 36 个基础数值。键名的规则是“销售 + 渠道 + 场景”，例如 `KangHaoFreeData` 代表康豪在免费渠道且非私聊下的累计数；若某个键缺失，则默认补 0。第二，解析 `fields` 字符串，提取“来源”“所在企微与成交方式”“序号”等字段。其中 `laiyuan` 会直接影响后续分支判断。

`key_value` 和 `fields` 都有可能是 JSON 字符串，因此先尝试通过 `json.loads` 转换；转换出错时回退为空字典，确保程序继续运行。

[PRE*]
    params = args.params

    input_data = params.get('userData', [])

    fields_str = input_data.get("fields", "{}")

    key_value_str = params.get('key_value',"")

    try:

        key_value = json.loads(key_value_str) if isinstance(key_value_str, str) else key_value_str

    except json.JSONDecodeError as e:

        print(f"Fields解析失败: {e}")

        key_value = {}

    KangHaoFreeData_Init = key_value.get("KangHaoFreeData", 0)

    KangHao10Data_Init = key_value.get("KangHao10Data", 0)

    KangHao39Data_Init = key_value.get("KangHao39Data", 0)

    KangHaoWeizhiFufeiData_Init = key_value.get("KangHaoWeizhiFufeiData", 0)

    KangHaoBlankData_Init= key_value.get("KangHaoBlankData", 0)

    KangHaoStarData_Init =  key_value.get("KangHaoStarData", 0)

    KangHaoFreeSi_Init = key_value.get("KangHaoFreeSi", 0)

    KangHao10Si_Init = key_value.get("KangHao10Si", 0)

    KangHao39Si_Init = key_value.get("KangHao39Si", 0)

    KangHaoWeizhiFufeiSi_Init = key_value.get("KangHaoWeizhiFufeiSi", 0)

    KangHaoBlankSi_Init= key_value.get("KangHaoBlankSi", 0)

    KangHaoStarSi_Init =  key_value.get("KangHaoStarSi", 0)

    SuSaiFreeData_Init = key_value.get("SuSaiFreeData", 0)

    SuSai10Data_Init = key_value.get("SuSai10Data", 0)

    SuSai39Data_Init = key_value.get("SuSai39Data", 0)

    SuSaiWeizhiFufeiData_Init = key_value.get("SuSaiWeizhiFufeiData", 0)

    SuSaiBlankData_Init= key_value.get("SuSaiBlankData", 0)

    SuSaiStarData_Init =  key_value.get("SuSaiStarData", 0)

    SuSaiFreeSi_Init = key_value.get("SuSaiFreeSi", 0)

    SuSai10Si_Init = key_value.get("SuSai10Si", 0)

    SuSai39Si_Init = key_value.get("SuSai39Si", 0)

    SuSaiWeizhiFufeiSi_Init = key_value.get("SuSaiWeizhiFufeiSi", 0)

    SuSaiBlankSi_Init= key_value.get("SuSaiBlankSi", 0)

    SuSaiStarSi_Init =  key_value.get("SuSaiStarSi", 0)

    HaiBinFreeData_Init = key_value.get("HaiBinFreeData", 0)

    HaiBin10Data_Init = key_value.get("HaiBin10Data", 0)

    HaiBin39Data_Init = key_value.get("HaiBin39Data", 0)

    HaiBinWeizhiFufeiData_Init = key_value.get("HaiBinWeizhiFufeiData", 0)

    HaiBinBlankData_Init= key_value.get("HaiBinBlankData", 0)

    HaiBinStarData_Init =  key_value.get("HaiBinStarData", 0)

    HaiBinFreeSi_Init = key_value.get("HaiBinFreeSi", 0)

    HaiBin10Si_Init = key_value.get("HaiBin10Si", 0)

    HaiBin39Si_Init = key_value.get("HaiBin39Si", 0)

    HaiBinWeizhiFufeiSi_Init = key_value.get("HaiBinWeizhiFufeiSi", 0)

    HaiBinBlankSi_Init= key_value.get("HaiBinBlankSi", 0)

    HaiBinStarSi_Init =  key_value.get("HaiBinStarSi", 0)

    try:

        fields = json.loads(fields_str) if isinstance(fields_str, str) else fields_str

    except json.JSONDecodeError as e:

        print(f"Fields解析失败: {e}")

        fields = {}

    laiyuan = fields.get("来源（免费/付费/星推官）", [])

    qiwei = fields.get("所在企微与成交方式", [])

    xuhao = fields.get("序号", "")
[/PRE*]

## 按来源与私聊状态分流

拿到 `laiyuan` 后，代码需要决定订单累加到哪一组变量。判断思路很清晰：先看来源属于哪一类，再看 `Is_Si` 是否为真——为真表示私聊成交，为假表示普通成交。每类来源都有两个“桶”，例如“免费 + 普通”和“免费 + 私聊”。

素材中的这段代码是从分支中间开始的，缺少最前面的 `if` 条件。结合变量名推测，缺失的应该是“免费渠道 + 非私聊”的场景。后续每个分支的结构完全一致：调用 `myCount` 更新对应的变量。

[PRE*]
        KangHaoFreeData_Init,SuSaiFreeData_Init,HaiBinFreeData_Init = myCount(KangHaoFreeData_Init,SuSaiFreeData_Init,HaiBinFreeData_Init,has_kanghao,has_haibin,has_susai)

    elif "付费39元" in laiyuan and not Is_Si:

        KangHao39Data_Init,SuSai39Data_Init,HaiBin39Data_Init = myCount(KangHao39Data_Init,SuSai39Data_Init,HaiBin39Data_Init,has_kanghao,has_haibin,has_susai)

    elif "付费39元" in laiyuan and Is_Si:

        KangHao39Si_Init,SuSai39Si_Init,HaiBin39Si_Init = myCount(KangHao39Si_Init,SuSai39Si_Init,HaiBin39Si_Init,has_kanghao,has_haibin,has_susai)

    elif "付费10元" in laiyuan and not Is_Si:

        KangHao10Data_Init,SuSai10Data_Init,HaiBin10Data_Init = myCount(KangHao10Data_Init,SuSai10Data_Init,HaiBin10Data_Init,has_kanghao,has_haibin,has_susai)

    elif "付费10元" in laiyuan and Is_Si:

        KangHao10Si_Init,SuSai10Si_Init,HaiBin10Si_Init = myCount(KangHao10Si_Init,SuSai10Si_Init,HaiBin10Si_Init,has_kanghao,has_haibin,has_susai)

    elif "付费未知" in laiyuan and not Is_Si:

        KangHaoWeizhiFufeiData_Init,SuSaiWeizhiFufeiData_Init,HaiBinWeizhiFufeiData_Init = myCount(KangHaoWeizhiFufeiData_Init,SuSaiWeizhiFufeiData_Init,HaiBinWeizhiFufeiData_Init,has_kanghao,has_haibin,has_susai)

    elif "付费未知" in laiyuan and Is_Si:

        KangHaoWeizhiFufeiSi_Init,SuSaiWeizhiFufeiSi_Init,HaiBinWeizhiFufeiSi_Init = myCount(KangHaoWeizhiFufeiSi_Init,SuSaiWeizhiFufeiSi_Init,HaiBinWeizhiFufeiSi_Init,has_kanghao,has_haibin,has_susai)

    elif not laiyuan and not Is_Si:

        KangHaoBlankData_Init,SuSaiBlankData_Init,HaiBinBlankData_Init=myCount(KangHaoBlankData_Init,SuSaiBlankData_Init,HaiBinBlankData_Init,has_kanghao,has_haibin,has_susai)

    elif not laiyuan and Is_Si:

        KangHaoBlankSi_Init,SuSaiBlankSi_Init,HaiBinBlankSi_Init=myCount(KangHaoBlankSi_Init,SuSaiBlankSi_Init,HaiBinBlankSi_Init,has_kanghao,has_haibin,has_susai)

    elif "星推官" in laiyuan and not Is_Si:

        KangHaoStarData_Init,SuSaiStarData_Init,HaiBinStarData_Init = myCount(KangHaoStarData_Init,SuSaiStarData_Init,HaiBinStarData_Init,has_kanghao,has_haibin,has_susai)

    elif "星推官" in laiyuan and Is_Si:

        KangHaoStarSi_Init,SuSaiStarSi_Init,HaiBinStarSi_Init = myCount(KangHaoStarSi_Init,SuSaiStarSi_Init,HaiBinStarSi_Init,has_kanghao,has_haibin,has_susai)
[/PRE*]

这段代码分支虽多，但本质是“选择变量名”的重复模式，真正的计算逻辑仍然集中在 `myCount` 中，整体复杂度并不高。

## 组装结果并返回

所有分支处理完成后，程序把 36 个更新后的数值重新装入 `key_value`，再与订单序号 `xuhao` 一起放进 `result`。外部拿到 `result` 后，既能知道当前处理的是哪条订单，也能直接读取各维度的累计值，方便后续展示或存储。

[PRE*]
    key_value = {

        "KangHaoFreeData": KangHaoFreeData_Init,

        "KangHao10Data": KangHao10Data_Init,

        "KangHao39Data": KangHao39Data_Init,

        "KangHaoWeizhiFufeiData": KangHaoWeizhiFufeiData_Init,

        "KangHaoBlankData": KangHaoBlankData_Init,

        "KangHaoStarData": KangHaoStarData_Init,

        "KangHaoFreeSi": KangHaoFreeSi_Init,

        "KangHao10Si": KangHao10Si_Init,

        "KangHao39Si": KangHao39Si_Init,

        "KangHaoWeizhiFufeiSi": KangHaoWeizhiFufeiSi_Init,

        "KangHaoBlankSi": KangHaoBlankSi_Init,

        "KangHaoStarSi": KangHaoStarSi_Init,

        "SuSaiFreeData": SuSaiFreeData_Init,

        "SuSai10Data": SuSai10Data_Init,

        "SuSai39Data": SuSai39Data_Init,

        "SuSaiWeizhiFufeiData": SuSaiWeizhiFufeiData_Init,

        "SuSaiBlankData": SuSaiBlankData_Init,

        "SuSaiStarData": SuSaiStarData_Init,

        "SuSaiFreeSi": SuSaiFreeSi_Init,

        "SuSai10Si": SuSai10Si_Init,

        "SuSai39Si": SuSai39Si_Init,

        "SuSaiWeizhiFufeiSi": SuSaiWeizhiFufeiSi_Init,

        "SuSaiBlankSi": SuSaiBlankSi_Init,

        "SuSaiStarSi": SuSaiStarSi_Init,

        "HaiBinFreeData": HaiBinFreeData_Init,

        "HaiBin10Data": HaiBin10Data_Init,

        "HaiBin39Data": HaiBin39Data_Init,

        "HaiBinWeizhiFufeiData": HaiBinWeizhiFufeiData_Init,

        "HaiBinBlankData": HaiBinBlankData_Init,

        "HaiBinStarData": HaiBinStarData_Init,

        "HaiBinFreeSi": HaiBinFreeSi_Init,

        "HaiBin10Si": HaiBin10Si_Init,

        "HaiBin39Si": HaiBin39Si_Init,

        "HaiBinWeizhiFufeiSi": HaiBinWeizhiFufeiSi_Init,

        "HaiBinBlankSi": HaiBinBlankSi_Init,

        "HaiBinStarSi": HaiBinStarSi_Init

    }

    result = {

        "xuhao": xuhao,

        "key_value": key_value

    }

    return result
[/PRE*]

## 跟单标记的初始化

素材末尾还有两行简单的赋值，将 `has_kanghao` 和 `has_susai` 设为 `False`。这应当是用来标记“当前订单是否有某位销售参与”的初始状态。按照命名规律，后面大概率还会有 `has_haibin` 的对应初始化，只是素材未展开。这些标记后续会被更新为 `True` 或 `False`，再传给 `myCount` 决定业绩归属。

至此，整个流程已经形成闭环：先读取历史累计值，再解析当前订单的来源与成交方式，接着根据来源和私聊状态选定统计对象，最后通过同一个分摊函数完成累加并打包返回。代码结构清晰，扩展起来也很方便。

在给销售团队搭建数据统计工作流时，我遇到一个很实际的场景：需要把每个销售名下的成交单自动归类，并且看清楚每一单到底是直播渠道来的，还是私聊渠道来的。整个流程跑完后，结果能直接写进飞书多维表格，方便团队查看。

先说最核心的判断逻辑。第一步，先用一个循环扫描全部记录，确认是否存在“私聊”标记；只要有一条记录没有这个标记，就判定这批单子不属于纯私聊，而是属于直播间或其他来源。第二步，再开一次循环，逐个检查记录里出现了“康豪”“苏赛”还是“XXX”，分别落下对应的标记。这样，后续就能把每一笔成交归到具体销售名下，并同步判断出单方式。

接下来是渠道拆分的活。流量来源有很多种：免费、付费39元、付费10元、付费未知、星推官，以及来源为空的情况。每一种来源还要再叠加“是否私聊”这个维度。代码里用了一系列 if...elif... 分支，每种组合都调用同一个计数函数，把数值累加到对应的变量里。这样一来，最终的统计结果就能覆盖“康豪免费直播”“苏赛39元私聊”“海滨星推官私聊”等等所有组合，形成一张完整的销售数据矩阵。

统计完成后，代码把这些数值打包进一个 key_value 字典，再用 result 把序号和 key_value 一起封装好，传递给下一个节点。最后一句 return result，把运行结果推往下一环节。

第 5 个节点——格式化数据方便添加
这个节点负责把英文变量名“翻译”成飞书多维表格能识别的中文列名。上一个节点输出的 key 基本是脱胎于变量名的，像 KangHaoFreeData 这样的字符串，直接入库显然不合适。于是我用 replace 方法做逐个替换：KangHao 变成“康豪”，HaiBin 变成“XXX”，SuSai 变成“苏赛”，Data 后缀改成“直播”，Si 后缀改成“私聊”，再把付费金额、未知付费、免费、星推官这些关键词全部转成中文。最终拼装成带 fields 字段的数组对象，插入多维表格时数据结构和列名都能一一对应。

第 6 个节点——统计数据存入多维飞书表格
这个节点没有自己写代码，用的飞书多维表格官方插件。不过插件只认固定格式的数据，所以第 5 节点的格式化工作非常关键，整理不好，插件就没办法正确写入。

第 7 个节点——结束
每个工作流都需要一个收尾出口。我在这里返回的是写入结果：数据有没有成功存进多维表格，一眼就能看到。整个流程到此闭环。

开发出来的感悟
真正推动技术落地的，从来不是工具本身，而是需求。在行动家组和拉新组服务时，我发现一个现象：大家看到爆火的工具就一拥而上，问想学什么 AI 方向，回答常常是“想学 Claude Code”“你们教扣子吗”“Workbuddy 用不明白”。但很少有人认真想过自己的应用场景，自己的真实需求是什么。就算提到需求，也往往很模糊——想赚钱、办公提效、希望客人来线下店，都是空泛的愿望。这就像给 AI 提一个模糊的问题，得到的也只能是正确但没用的大而全回答。遇到这种情况，很多人习惯骂一句“AI 真垃圾”，却忘了先把自己的需求讲清楚。

明确需求，是让技术替我们干活的第一步；不钻进技术的细枝末节，是第二步。我一开始纠结飞书多维表格里的多选字段怎么用代码拆开，卡了将近一周。后来想明白，自己要的只是把多选数据按选项分类而已，于是直接用 Python 里的一个数组就轻松解决了，根本没那么复杂。

把第一性原理落到实处，效果很明显。我按六步走：系统化拆解、质疑一切、应删则删、逐项优化、加快运转、自动化。做数据拆解时，我把整件事当一个系统看，套用“系统 = 要素 * 连接关系 * 环境”的公式——要素是三位销售，连接关系是渠道来源和转化方式，环境是每一期的转化周期。到质疑一切这一环，我原先只分付费和免费，后来发现付费还得拆成 10 元、39 元和未知金额，才把维度补全；最开始想把统计结果直接堆在结束节点里，可满屏英文加拼音的变量名只能自己看懂，后来改成写进飞书多维表格才真正可用。到应删则删时，我发现自己每个分类都要写一长串 if...else...，至少六段，每段 27 个分支，合计就是 162 段重复代码。后来用封装函数把相同逻辑抽出来，一遍就能跑通全部分支，代码量锐减不说，以后要加人加渠道也只需改一处。

把需求想透，再按照第一性原理一步步打磨，这套工作流最终稳稳跑了起来。技术有时候看着唬人，但真上手之后会发现，障碍更多是自己给自己设置的。

**从手动统计到百倍提速，我的 Coze 工作流开发复盘**

先说说最直接的一点：我把那堆重复的计数逻辑统一收拢成一个函数，几十行类似的判断一下子被压缩掉，至少省了一百多行代码。精简，就从这里开始。

**第四步：聚焦关键节点精修**

系统完成瘦身后，我才回过头逐一打磨那些值得保留的关键环节。到了这一阶段，工作流的整体框架其实已经立起来了，但优化空间仍然很大，还需要继续往下走——只是最近确实忙得没有整块时间。

**第五步：全力提速**

当系统状态趋于最优，接下来要做的就是把杠杆放大、把速度拉满。我一直有个习惯：每写完一段代码，先立刻跑一遍测试，确认没问题再继续下一个功能。就这样一段一段地推进，几十个变量陆续到位之后，整个工作流的搭建速度明显快了起来。

**第六步：让系统自己跑**

当流程稳健、节奏也足够快时，就可以把重复性工作交给自动化工具去执行。Coze 本身就是在自动化引擎上运行的，这一点不用我多解释。

**困难，往往只存在于想象里**

技术层面的准备做得差不多时，我反而一直拖着没有去梳理业务逻辑，总有种“这里面的关系我可能理不清”的感觉。后来拉着销冠浩哥一起捋了一遍，才发现只要迈出第一步，后面并没有想象中那么难。

这其实是完美主义在作祟：要么不做，要做就做到最好。这种心态让我一直待在舒适区里，迟迟不肯开工。《福格行为模型》里讲得很明白，总抱着“做不了大事就干脆不做”的想法，你只会对自己越来越失望。

所以，别让臆想中的困难挡住去路。更实际的做法是“先起飞，再空中加油”，用一个个微小的动作让自己真正动起来。

**把开发当成一次自我挑战**

猫哥（腾云猫）看到我在弄工作流，建议我可以让 Codex 来帮着开发。我跟他说，现在很多人已经过度依赖 AI 了，我更想自己动手做一遍，这样既能更懂业务，也能彻底搞明白 Coze 工作流的原理。

我读过一段英文，翻译过来大意是：AI 是一个推动知识民主化的工具。有人使用它，是为了自己什么也不用做；也有人使用它，是为了有机会学会所有东西。我更愿意做后者。把这次开发当成一次挑战自己的机会，也当成一次学习的机会。

**先相信，后看见**

有人跟我说：“等你把工作流做出来，我要先自己算一遍，确认没问题再学。” 这本质上就是“看见了才肯相信”。我以前也劝过他多尝试工作流，但他多少有点抗拒。

而我做过程序员，所以我打心里相信这个销售统计工具流一定能跑通。正是因为先有了这份相信，才最终看到了结果——效率提升了整整 100 倍。更重要的是，人工统计的负担没有了，人可以去做更有价值的事。

**改变，从善待自己开始**

《福格行为模型》里有一句英文：People change best by feeling good, not by feeling bad. 说白了就是：人在感觉良好的时候改变最快，感觉糟糕的时候反而容易停滞。

我开发工作流时也踩了不少坑，甚至经常熬到深夜。每次解决掉一个功能，我会夸自己：太棒了，这点难题难不倒你。就算深夜还没搞定，我也会对自己说：碰上这么麻烦的问题，你都没放弃，还在坚持，这本身就足够厉害。

说白了，就是不断给自己正向反馈，别让自己长期泡在挫败感里。感觉好了，改变的动力才源源不断。

**最后，道一声感谢**

谢谢龙哥。他的辛苦我一直看在眼里，没有他，就没有赚钱的生态。也谢谢赚钱的同事们，是那种积极向上的氛围，让我感到特别温暖。

有人帮我算过命，说我会遇到不少贵人。回头看，身边确实有一群愿意帮忙的人，我真的非常感谢他们。