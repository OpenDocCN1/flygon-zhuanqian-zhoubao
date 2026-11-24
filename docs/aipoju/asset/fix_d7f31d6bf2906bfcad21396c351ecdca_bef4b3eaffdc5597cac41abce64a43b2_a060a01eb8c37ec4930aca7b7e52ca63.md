# 不再纠结：订单业绩如何按来源与私聊场景自动归集

本文用一段实际代码，拆解销售业绩自动归集的思路。核心要解决的是：同一订单可能同时关联康豪、速赛、海滨中的一人或多人，系统需要结合订单来源（免费、付费档位、未知、空白、星推官等）和是否私聊成交，把业绩准确累加到对应统计位上。下面逐步说明。

## 依赖模块引入

[PRE*]
import json
[/PRE*]

代码第一行只是引入内置模块，相当于借用现成工具来完成字符串与对象的互相转换，后续解析输入参数时会用到。

## 业绩分配函数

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

这个函数是整个流程的计算核心。三个布尔参数分别表示三位销售是否参与该单：三人同时在场，每人分得三分之一（代码用 0.33 表示）；两人在场，则各占一半；只有一人时，整单归他。函数最后把更新后的三个计数返回。

## 参数解析与历史值装载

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

这一大段赋值看起来繁复，实际上只完成两件基础工作：

1. 从传入参数中取出历史累计值，也就是上一轮保存的 36 个计数。每个键如果不存在，就默认从 0 开始。
2. 解析订单的 `fields` 信息，得到订单的来源渠道、企业微信与成交方式、序号等字段，为后续分支判断做准备。

变量命名也遵循固定规则：前面是销售名，中间是渠道类型，后缀 `Data` 或 `Si` 分别对应非私聊和私聊场景。

## 按来源与私聊状态分流累计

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

素材中的这段代码开头被截断了，缺少最前面的 `if` 分支；但从变量名推断，第一个分支对应的应该是“免费渠道 + 非私聊”场景。后续每个分支的模式一致：先判断来源属于哪一类，再判断 `Is_Si` 是否为真，然后调用同一个 `myCount` 函数，把分摊结果写回对应变量。分支虽多，但逻辑统一。

## 汇总结果并返回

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

收尾部分也不复杂：把所有更新过的计数重新打包成字典，连同订单序号一起放进 `result` 返回。这样调用方拿到的就是一个包含全部统计结果的完整对象，可以直接用于后续展示或存储。

素材末尾还有两行初始化语句，把 `has_kanghao` 和 `has_susai` 都设为 False，这应该是为后续判断哪些销售跟单做准备。按同样逻辑，后面大概率还会有 `has_haibin` 的对应初始化，只是素材没有继续展示。整体流程可以概括为：先取历史数据，再按渠道和私聊状态分流，通过同一个分摊函数完成累加，最后统一打包输出。