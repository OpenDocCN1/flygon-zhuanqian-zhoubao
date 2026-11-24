# Coze 实战：飞书多维表格销售数据自动统计方案

## 销售统计为什么要自动化

流量入口非常分散：10 元的入门产品、39 元的标准产品、星推官推广、公众号引流……而销售团队仅 3 人，每人还对应多个企业微信号。再加上私聊成交、直播下单等不同转化路径，单就“3 人 × 2 种方式”就有 6 种组合，再叠加各渠道来源，光是设置变量就超过了 40 个，几乎穷尽了所有可能性。

过去靠人工核算，哪怕按最快也要半小时，实际通常更久。现在基于 Coze 搭建的工作流，同样的数据量，跑完只需 15 秒。

![](img/97a7a49bd99760a5a5cd2ab8ce940b86.png)

提速不是唯一好处，更关键的是准确率。人工操作时，稍有不慎就会点错某个多选项，导致整组数据偏差。工作流把业务逻辑转化为代码后，计算过程基本不会出错，可靠性远胜人工。

## 使用这套工作流前需要注意什么

作者已经把这套工作流完整开源，打包成 zip 文件供下载，大家拿到之后可以根据自身业务做调整。前提是你的业务数据已在飞书多维表格中记录。想把它导入 Coze，需要开通会员，但只需开通首月，之后即可取消订阅。

## 工作流全流程拆解

### 7 个核心节点概览

![](img/906914bdcadbe1b5c524203d6a7eac2a.png)

整套流程包含 7 个主要节点。

第 1 个节点——入口。这是全部工作流的必备步骤，负责把需要处理的数据导入进去。

第 2 个节点——过滤规则。这是一个代码节点，用来构造 JSON 格式的筛选条件，便于从多维表格中提取匹配数据。

第 3 个节点——表格数据读取。调用飞书多维表格官方插件的查询功能，直接把符合条件的数据取出来。

第 4 个节点——循环计算。这是循环节点，内部包含业务逻辑代码和中间变量设置，是整个流程里最关键的环节。

第 5 个节点——数据整理。这是一个代码节点，把统计结果转换成多维表格可接收的格式。

第 6 个节点——结果写入。调用飞书多维表格官方插件的添加功能，把处理好的数据写入多维表格。

第 7 个节点——收尾。这是全部工作流都需要的节点，用于展示最终结果。

### 逐节点详解

接下来，我将一个接一个地为大家详细拆解，让你清晰了解这个工作流的实现过程。

#### 第 1 个节点——入口节点

入口节点是每个工作流的基础，没有它就无法运行。它的核心作用是把需要处理的数据导入工作流。简单说，工作流的本质就是 IPO（Input-Process-Output，输入-处理-输出）：先输入数据，工作流进行处理，最后输出结果。

我设定的入口节点需要输入 3 个变量：
- yuanbiao：最初记录数据的多维表格链接。
- Jilubiao：用于保存统计结果的多维表格链接。
- qishu：要统计的期数。

![](img/3cf837a5ef7151cbdb16eb6d066b581d.png)

#### 第 2 个节点——过滤规则

![](img/978d7b9ab6dc6d6862ae4047621a537e.png)

这是代码节点，内部是我自己编写的代码。

需要输入一个变量——qishu，即入口节点中输入的变量。

它的作用是生成一个 JSON 字符串对象，传递给下一个节点。因为多维表格的筛选条件不能直接用自然语言表达，需要像下面这样的 JSON 字符串：

```
{
    &quot;conditions&quot;: [
        {
            &quot;field_name&quot;: &quot;体验营期数开班日期&quot;,
            &quot;operator&quot;: &quot;is&quot;,
            &quot;value&quot;: [
                &quot;体27-0707&quot;
            ]
        },
        {
            &quot;field_name&quot;: &quot;是否退款&quot;,
            &quot;operator&quot;: &quot;doesNotContain&quot;,
            &quot;value&quot;: [
                &quot;已退款&quot;,
                &quot;申请退款&quot;
            ]
        }
    ],
    &quot;conjunction&quot;: &quot;and&quot;
}
```

这就是特定格式，详细说明可参考飞书官方文档：https://open.larkoffice.com/document/docs/bitable-v1/app-table-record/record-filter-guide

我在这里设置的筛选条件是：
1）体验营期数的开班日期为特定期数；
2）3天无理由退款期内未申请退款。

代码如下：

```
async def main(args: Args) -&gt; Output:
    params = args.params
    qishu = params.get(&#x27;qishu&#x27;, &quot;&quot;)
    myCondition = {
            &quot;conjunction&quot;: &quot;and&quot;,
            &quot;conditions&quot;: [
                {
                  &quot;field_name&quot;: &quot;体验营期数开班日期&quot;,
                  &quot;operator&quot;: &quot;is&quot;,
                  &quot;value&quot;: [qishu]
                },{
                  &quot;field_name&quot;: &quot;是否退款&quot;,
                  &quot;operator&quot;: &quot;doesNotContain&quot;,
                  &quot;value&quot;: [&quot;已退款&quot;,&quot;申请退款&quot;]                   
                }
              ]
    }
    # 构建输出对象
    ret: Output = {
        &quot;myCondition&quot;:myCondition
    }
    return ret
```

该节点最终输出 myCondition 这个 JSON 字符串对象。

#### 第 3 个节点——表格数据读取

![](img/893855a1fef04acf0286cb79908414e7.png)

这是飞书官方插件，专门用于查询多维表格。只需填写要查询的多维表格链接（app_token）、前一步生成的 JSON 筛选条件（filter）以及查询条数（page_size），即可完成查询。它相当于把代码已经封装好了，最后输出特定格式的数据，供后续步骤处理。

#### 第 4 个节点——循环计算

![](img/82dde9d9f4c6d51a51fc364af8d9e5c7.png)

![](img/2bad2f89a159ed21990b0b04812dc69f.png)

这是整个流程中最关键的节点，结合了循环与代码处理业务逻辑。由于变量超过 40 个，无法全部用截图展示，大家可以下载 zip 文件导入 Coze 自行查看。

关于这个节点的整体逻辑，我来简单说明：我们有 3 位销售，每位至少配备 2 个企业微信号，还需要区分私聊成单和直播成单，并考虑各个流量来源，这样加起来就是 40 多个变量。必须把每个销售的所有渠道来源拆开来看，才能实现精细化管理。

Python 整体代码如下：

```
import json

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

async def main(args):
    params = args.params
    input_data = params.get(&#x27;userData&#x27;, [])
    
    fields_str = input_data.get(&quot;fields&quot;, &quot;{}&quot;)

    key_value_str = params.get(&#x27;key_value&#x27;,&quot;&quot;)

    try:
        key_value = json.loads(key_value_str) if isinstance(key_value_str, str) else key_value_str
    except json.JSONDecodeError as e:
        print(f&quot;Fields解析失败: {e}&quot;)
        key_value = {}

    KangHaoFreeData_Init = key_value.get(&quot;KangHaoFreeData&quot;, 0)
    KangHao10Data_Init = key_value.get(&quot;KangHao10Data&quot;, 0)
    KangHao39Data_Init = key_value.get(&quot;KangHao39Data&quot;, 0)
    KangHaoWeizhiFufeiData_Init = key_value.get(&quot;KangHaoWeizhiFufeiData&quot;, 0)
    KangHaoBlankData_Init= key_value.get(&quot;KangHaoBlankData&quot;, 0)
    KangHaoStarData_Init =  key_value.get(&quot;KangHaoStarData&quot;, 0)
    KangHaoFreeSi_Init = key_value.get(&quot;KangHaoFreeSi&quot;, 0)
    KangHao10Si_Init = key_value.get(&quot;KangHao10Si&quot;, 0)
    KangHao39Si_Init = key_value.get(&quot;KangHao39Si&quot;, 0)
    KangHaoWeizhiFufeiSi_Init = key_value.get(&quot;KangHaoWeizhiFufeiSi&quot;, 0)
    KangHaoBlankSi_Init= key_value.get(&quot;KangHaoBlankSi&quot;, 0)
    KangHaoStarSi_Init =  key_value.get(&quot;KangHaoStarSi&quot;, 0)

    SuSaiFreeData_Init = key_value.get(&quot;SuSaiFreeData&quot;, 0)
    SuSai10Data_Init = key_value.get(&quot;SuSai10Data&quot;, 0)
    SuSai39Data_Init = key_value.get(&quot;SuSai39Data&quot;, 0)
    SuSaiWeizhiFufeiData_Init = key_value.get(&quot;SuSaiWeizhiFufeiData&quot;, 0)
    SuSaiBlankData_Init= key_value.get(&quot;SuSaiBlankData&quot;, 0)
    SuSaiStarData_Init =  key_value.get(&quot;SuSaiStarData&quot;, 0)
    SuSaiFreeSi_Init = key_value.get(&quot;SuSaiFreeSi&quot;, 0)
    SuSai10Si_Init = key_value.get(&quot;SuSai10Si&quot;, 0)
    SuSai39Si_Init = key_value.get(&quot;SuSai39Si&quot;, 0)
    SuSaiWeizhiFufeiSi_Init = key_value.get(&quot;SuSaiWeizhiFufeiSi&quot;, 0)
    SuSaiBlankSi_Init= key_value.get(&quot;SuSaiBlankSi&quot;, 0)
    SuSaiStarSi_Init =  key_value.get(&quot;SuSaiStarSi&quot;, 0)


    HaiBinFreeData_Init = key_value.get(&quot;HaiBinFreeData&quot;, 0)
    HaiBin10Data_Init = key_value.get(&quot;HaiBin10Data&quot;, 0)
    HaiBin39Data_Init = key_value.get(&quot;HaiBin39Data&quot;, 0)
    HaiBinWeizhiFufeiData_Init = key_value.get(&quot;HaiBinWeizhiFufeiData&quot;, 0)
    HaiBinBlankData_Init= key_value.get(&quot;HaiBinBlankData&quot;, 0)
    HaiBinStarData_Init =  key_value.get(&quot;HaiBinStarData&quot;, 0)
    HaiBinFreeSi_Init = key_value.get(&quot;HaiBinFreeSi&quot;, 0)
    HaiBin10Si_Init = key_value.get(&quot;HaiBin10Si&quot;, 0)
    HaiBin39Si_Init = key_value.get(&quot;HaiBin39Si&quot;, 0)
    HaiBinWeizhiFufeiSi_Init = key_value.get(&quot;HaiBinWeizhiFufeiSi&quot;, 0)
    HaiBinBlankSi_Init= key_value.get(&quot;HaiBinBlankSi&quot;, 0)
    HaiBinStarSi_Init =  key_value.get(&quot;HaiBinStarSi&quot;, 0)

    
    

    try:
        fields = json.loads(fields_str) if isinstance(fields_str, str) else fields_str
    except json.JSONDecodeError as e:
        print(f&quot;Fields解析失败: {e}&quot;)
        fields = {}

    laiyuan = fields.get(&quot;来源（免费/付费/星推官）&quot;, [])
    qiwei = fields.get(&quot;所在企微与成交方式&quot;, [])
    xuhao = fields.get(&quot;序号&quot;, &quot;&quot;)

    has_kanghao = False
    has_susai = False
    has_haibin = False
    Is_Si = True

    for qiweitext in qiwei:
        if not (&quot;私聊&quot; in qiweitext):
            Is_Si = False
            break
    

    # 先统一扫描整个列表，标记是否存在
    for qiweitext in qiwei:
        if &quot;康豪&quot; in qiweitext:
            has_kanghao = True
            continue
        elif &quot;苏赛&quot; in qiweitext:
            has_susai = True
            continue
        elif &quot;海滨&quot; in qiweitext:
            has_haibin = True
            continue

    # 再统一分配，不再循环
    if &quot;免费&quot; in laiyuan and Is_Si:
        KangHaoFreeSi_Init,SuSaiFreeSi_Init,HaiBinFreeSi_Init = myCount(KangHaoFreeSi_Init,SuSaiFreeSi_Init,HaiBinFreeSi_Init,has_kanghao,has_haibin,has_susai)
    elif  &quot;免费&quot; in laiyuan and not Is_Si:
        KangHaoFreeData_Init,SuSaiFreeData_Init,HaiBinFreeData_Init = myCount(KangHaoFreeData_Init,SuSaiFreeData_Init,HaiBinFreeData_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费39元&quot; in laiyuan and not Is_Si:
        KangHao39Data_Init,SuSai39Data_Init,HaiBin39Data_Init = myCount(KangHao39Data_Init,SuSai39Data_Init,HaiBin39Data_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费39元&quot; in laiyuan and Is_Si:
        KangHao39Si_Init,SuSai39Si_Init,HaiBin39Si_Init = myCount(KangHao39Si_Init,SuSai39Si_Init,HaiBin39Si_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费10元&quot; in laiyuan and not Is_Si:
        KangHao10Data_Init,SuSai10Data_Init,HaiBin10Data_Init = myCount(KangHao10Data_Init,SuSai10Data_Init,HaiBin10Data_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费10元&quot; in laiyuan and Is_Si:
        KangHao10Si_Init,SuSai10Si_Init,HaiBin10Si_Init = myCount(KangHao10Si_Init,SuSai10Si_Init,HaiBin10Si_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费未知&quot; in laiyuan and not Is_Si:
        KangHaoWeizhiFufeiData_Init,SuSaiWeizhiFufeiData_Init,HaiBinWeizhiFufeiData_Init = myCount(KangHaoWeizhiFufeiData_Init,SuSaiWeizhiFufeiData_Init,HaiBinWeizhiFufeiData_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费未知&quot; in laiyuan and Is_Si:
        KangHaoWeizhiFufeiSi_Init,SuSaiWeizhiFufeiSi_Init,HaiBinWeizhiFufeiSi_Init = myCount(KangHaoWeizhiFufeiSi_Init,SuSaiWeizhiFufeiSi_Init,HaiBinWeizhiFufeiSi_Init,has_kanghao,has_haibin,has_susai)
    elif not laiyuan and not Is_Si:
        KangHaoBlankData_Init,SuSaiBlankData_Init,HaiBinBlankData_Init=myCount(KangHaoBlankData_Init,SuSaiBlankData_Init,HaiBinBlankData_Init,has_kanghao,has_haibin,has_susai)
    elif not laiyuan and Is_Si:
        KangHaoBlankSi_Init,SuSaiBlankSi_Init,HaiBinBlankSi_Init=myCount(KangHaoBlankSi_Init,SuSaiBlankSi_Init,HaiBinBlankSi_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;星推官&quot; in laiyuan and not Is_Si:
        KangHaoStarData_Init,SuSaiStarData_Init,HaiBinStarData_Init = myCount(KangHaoStarData_Init,SuSaiStarData_Init,HaiBinStarData_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;星推官&quot; in laiyuan and Is_Si:
        KangHaoStarSi_Init,SuSaiStarSi_Init,HaiBinStarSi_Init = myCount(KangHaoStarSi_Init,SuSaiStarSi_Init,HaiBinStarSi_Init,has_kanghao,has_haibin,has_susai)

    key_value = {
        &quot;KangHaoFreeData&quot;: KangHaoFreeData_Init,
        &quot;KangHao10Data&quot;: KangHao10Data_Init,
        &quot;KangHao39Data&quot;: KangHao39Data_Init,
        &quot;KangHaoWeizhiFufeiData&quot;: KangHaoWeizhiFufeiData_Init,
        &quot;KangHaoBlankData&quot;: KangHaoBlankData_Init,
        &quot;KangHaoStarData&quot;: KangHaoStarData_Init,
        &quot;KangHaoFreeSi&quot;: KangHaoFreeSi_Init,
        &quot;KangHao10Si&quot;: KangHao10Si_Init,
        &quot;KangHao39Si&quot;: KangHao39Si_Init,
        &quot;KangHaoWeizhiFufeiSi&quot;: KangHaoWeizhiFufeiSi_Init,
        &quot;KangHaoBlankSi&quot;: KangHaoBlankSi_Init,
        &quot;KangHaoStarSi&quot;: KangHaoStarSi_Init,
        &quot;SuSaiFreeData&quot;: SuSaiFreeData_Init,
        &quot;SuSai10Data&quot;: SuSai10Data_Init,
        &quot;SuSai39Data&quot;: SuSai39Data_Init,
        &quot;SuSaiWeizhiFufeiData&quot;: SuSaiWeizhiFufeiData_Init,
        &quot;SuSaiBlankData&quot;: SuSaiBlankData_Init,
        &quot;SuSaiStarData&quot;: SuSaiStarData_Init,
        &quot;SuSaiFreeSi&quot;: SuSaiFreeSi_Init,
        &quot;SuSai10Si&quot;: SuSai10Si_Init,
        &quot;SuSai39Si&quot;: SuSai39Si_Init,
        &quot;SuSaiWeizhiFufeiSi&quot;: SuSaiWeizhiFufeiSi_Init,
        &quot;SuSaiBlankSi&quot;: SuSaiBlankSi_Init,
        &quot;SuSaiStarSi&quot;: SuSaiStarSi_Init,
        &quot;HaiBinFreeData&quot;: HaiBinFreeData_Init,
        &quot;HaiBin10Data&quot;: HaiBin10Data_Init,
        &quot;HaiBin39Data&quot;: HaiBin39Data_Init,
        &quot;HaiBinWeizhiFufeiData&quot;: HaiBinWeizhiFufeiData_Init,
        &quot;HaiBinBlankData&quot;: HaiBinBlankData_Init,
        &quot;HaiBinStarData&quot;: HaiBinStarData_Init,
        &quot;HaiBinFreeSi&quot;: HaiBinFreeSi_Init,
        &quot;HaiBin10Si&quot;: HaiBin10Si_Init,
        &quot;HaiBin39Si&quot;: HaiBin39Si_Init,
        &quot;HaiBinWeizhiFufeiSi&quot;: HaiBinWeizhiFufeiSi_Init,
        &quot;HaiBinBlankSi&quot;: HaiBinBlankSi_Init,
        &quot;HaiBinStarSi&quot;: HaiBinStarSi_Init
    }
    
    
    result = {
        &quot;xuhao&quot;: xuhao,
        &quot;key_value&quot;: key_value
    }

    return result
```

下面我来分段拆解这段代码，一块块给大家讲清楚。

```
import json
```
代码开头的第一行，是用来引入外部依赖的。简单理解，就是不用亲手写所有代码，直接调用别人已经写好的模块，就能快速实现我们想要的功能。

```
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
```
中间是【份额计算】模块：如果有三个销售共同参与，每个人就能分到总额的 1/3；只有两个销售时，每人分得 1/2；如果只有一个人，那么全部业绩就归该销售所有。

```
    params = args.params
    input_data = params.get(&#x27;userData&#x27;, [])
    
    fields_str = input_data.get(&quot;fields&quot;, &quot;{}&quot;)

    key_value_str = params.get(&#x27;key_value&#x27;,&quot;&quot;)

    try:
        key_value = json.loads(key_value_str) if isinstance(key_value_str, str) else key_value_str
    except json.JSONDecodeError as e:
        print(f&quot;Fields解析失败: {e}&quot;)
        key_value = {}



    KangHaoFreeData_Init = key_value.get(&quot;KangHaoFreeData&quot;, 0)
    KangHao10Data_Init = key_value.get(&quot;KangHao10Data&quot;, 0)
    KangHao39Data_Init = key_value.get(&quot;KangHao39Data&quot;, 0)
    KangHaoWeizhiFufeiData_Init = key_value.get(&quot;KangHaoWeizhiFufeiData&quot;, 0)
    KangHaoBlankData_Init= key_value.get(&quot;KangHaoBlankData&quot;, 0)
    KangHaoStarData_Init =  key_value.get(&quot;KangHaoStarData&quot;, 0)
    KangHaoFreeSi_Init = key_value.get(&quot;KangHaoFreeSi&quot;, 0)
    KangHao10Si_Init = key_value.get(&quot;KangHao10Si&quot;, 0)
    KangHao39Si_Init = key_value.get(&quot;KangHao39Si&quot;, 0)
    KangHaoWeizhiFufeiSi_Init = key_value.get(&quot;KangHaoWeizhiFufeiSi&quot;, 0)
    KangHaoBlankSi_Init= key_value.get(&quot;KangHaoBlankSi&quot;, 0)
    KangHaoStarSi_Init =  key_value.get(&quot;KangHaoStarSi&quot;, 0)



    SuSaiFreeData_Init = key_value.get(&quot;SuSaiFreeData&quot;, 0)
    SuSai10Data_Init = key_value.get(&quot;SuSai10Data&quot;, 0)
    SuSai39Data_Init = key_value.get(&quot;SuSai39Data&quot;, 0)
    SuSaiWeizhiFufeiData_Init = key_value.get(&quot;SuSaiWeizhiFufeiData&quot;, 0)
    SuSaiBlankData_Init= key_value.get(&quot;SuSaiBlankData&quot;, 0)
    SuSaiStarData_Init =  key_value.get(&quot;SuSaiStarData&quot;, 0)
    SuSaiFreeSi_Init = key_value.get(&quot;SuSaiFreeSi&quot;, 0)
    SuSai10Si_Init = key_value.get(&quot;SuSai10Si&quot;, 0)
    SuSai39Si_Init = key_value.get(&quot;SuSai39Si&quot;, 0)
    SuSaiWeizhiFufeiSi_Init = key_value.get(&quot;SuSaiWeizhiFufeiSi&quot;, 0)
    SuSaiBlankSi_Init= key_value.get(&quot;SuSaiBlankSi&quot;, 0)
    SuSaiStarSi_Init =  key_value.get(&quot;SuSaiStarSi&quot;, 0)


    HaiBinFreeData_Init = key_value.get(&quot;HaiBinFreeData&quot;, 0)
    HaiBin10Data_Init = key_value.get(&quot;HaiBin10Data&quot;, 0)
    HaiBin39Data_Init = key_value.get(&quot;HaiBin39Data&quot;, 0)
    HaiBinWeizhiFufeiData_Init = key_value.get(&quot;HaiBinWeizhiFufeiData&quot;, 0)
    HaiBinBlankData_Init= key_value.get(&quot;HaiBinBlankData&quot;, 0)
    HaiBinStarData_Init =  key_value.get(&quot;HaiBinStarData&quot;, 0)
    HaiBinFreeSi_Init = key_value.get(&quot;HaiBinFreeSi&quot;, 0)
    HaiBin10Si_Init = key_value.get(&quot;HaiBin10Si&quot;, 0)
    HaiBin39Si_Init = key_value.get(&quot;HaiBin39Si&quot;, 0)
    HaiBinWeizhiFufeiSi_Init = key_value.get(&quot;HaiBinWeizhiFufeiSi&quot;, 0)
    HaiBinBlankSi_Init= key_value.get(&quot;HaiBinBlankSi&quot;, 0)
    HaiBinStarSi_Init =  key_value.get(&quot;HaiBinStarSi&quot;, 0)

    
    

    try:
        fields = json.loads(fields_str) if isinstance(fields_str, str) else fields_str
    except json.JSONDecodeError as e:
        print(f&quot;Fields解析失败: {e}&quot;)
        fields = {}

    laiyuan = fields.get(&quot;来源（免费/付费/星推官）&quot;, [])
    qiwei = fields.get(&quot;所在企微与成交方式&quot;, [])
    xuhao = fields.get(&quot;序号&quot;, &quot;&quot;)
```
这段代码的作用是把所有输入变量提取出来，为后面的处理步骤做准备。

```
    has_kanghao = False
    has_susai = False
    has_haibin = False
    Is_Si = True

    for qiweitext in qiwei:
        if not (&quot;私聊&quot; in qiweitext):
            Is_Si = False
            break
    

    # 先统一扫描整个列表，标记是否存在
    for qiweitext in qiwei:
        if &quot;康豪&quot; in qiweitext:
            has_kanghao = True
            continue;
        elif &quot;苏赛&quot; in qiweitext:
            has_susai = True
            continue
        elif &quot;海滨&quot; in qiweitext:
            has_haibin = True
            continue

```
接着，程序会把成交订单归到对应的销售名下，并进一步判断这笔订单是来自直播带货，还是私聊成交。

```
   if &quot;免费&quot; in laiyuan and Is_Si:
        KangHaoFreeSi_Init,SuSaiFreeSi_Init,HaiBinFreeSi_Init = myCount(KangHaoFreeSi_Init,SuSaiFreeSi_Init,HaiBinFreeSi_Init,has_kanghao,has_haibin,has_susai)
    elif  &quot;免费&quot; in laiyuan and not Is_Si:
        KangHaoFreeData_Init,SuSaiFreeData_Init,HaiBinFreeData_Init = myCount(KangHaoFreeData_Init,SuSaiFreeData_Init,HaiBinFreeData_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费39元&quot; in laiyuan and not Is_Si:
        KangHao39Data_Init,SuSai39Data_Init,HaiBin39Data_Init = myCount(KangHao39Data_Init,SuSai39Data_Init,HaiBin39Data_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费39元&quot; in laiyuan and Is_Si:
        KangHao39Si_Init,SuSai39Si_Init,HaiBin39Si_Init = myCount(KangHao39Si_Init,SuSai39Si_Init,HaiBin39Si_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费10元&quot; in laiyuan and not Is_Si:
        KangHao10Data_Init,SuSai10Data_Init,HaiBin10Data_Init = myCount(KangHao10Data_Init,SuSai10Data_Init,HaiBin10Data_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费10元&quot; in laiyuan and Is_Si:
        KangHao10Si_Init,SuSai10Si_Init,HaiBin10Si_Init = myCount(KangHao10Si_Init,SuSai10Si_Init,HaiBin10Si_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费未知&quot; in laiyuan and not Is_Si:
        KangHaoWeizhiFufeiData_Init,SuSaiWeizhiFufeiData_Init,HaiBinWeizhiFufeiData_Init = myCount(KangHaoWeizhiFufeiData_Init,SuSaiWeizhiFufeiData_Init,HaiBinWeizhiFufeiData_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;付费未知&quot; in laiyuan and Is_Si:
        KangHaoWeizhiFufeiSi_Init,SuSaiWeizhiFufeiSi_Init,HaiBinWeizhiFufeiSi_Init = myCount(KangHaoWeizhiFufeiSi_Init,SuSaiWeizhiFufeiSi_Init,HaiBinWeizhiFufeiSi_Init,has_kanghao,has_haibin,has_susai)
    elif not laiyuan and not Is_Si:
        KangHaoBlankData_Init,SuSaiBlankData_Init,HaiBinBlankData_Init=myCount(KangHaoBlankData_Init,SuSaiBlankData_Init,HaiBinBlankData_Init,has_kanghao,has_haibin,has_susai)
    elif not laiyuan and Is_Si:
        KangHaoBlankSi_Init,SuSaiBlankSi_Init,HaiBinBlankSi_Init=myCount(KangHaoBlankSi_Init,SuSaiBlankSi_Init,HaiBinBlankSi_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;星推官&quot; in laiyuan and not Is_Si:
        KangHaoStarData_Init,SuSaiStarData_Init,HaiBinStarData_Init = myCount(KangHaoStarData_Init,SuSaiStarData_Init,HaiBinStarData_Init,has_kanghao,has_haibin,has_susai)
    elif &quot;星推官&quot; in laiyuan and Is_Si:
        KangHaoStarSi_Init,SuSaiStarSi_Init,HaiBinStarSi_Init = myCount(KangHaoStarSi_Init,SuSaiStarSi_Init,HaiBinStarSi_Init,has_kanghao,has_haibin,has_susai)
```
由于流量渠道比较分散，这部分代码负责对流量来源进行分类。把它和前面的【份额计算】逻辑结合起来，就可以统计出：每位销售在不同渠道下，通过直播还是私聊方式各完成了多少单。

# 销售统计工作流开发全记录

```
    key_value = {
        &quot;KangHaoFreeData&quot;: KangHaoFreeData_Init,
        &quot;KangHao10Data&quot;: KangHao10Data_Init,
        &quot;KangHao39Data&quot;: KangHao39Data_Init,
        &quot;KangHaoWeizhiFufeiData&quot;: KangHaoWeizhiFufeiData_Init,
        &quot;KangHaoBlankData&quot;: KangHaoBlankData_Init,
        &quot;KangHaoStarData&quot;: KangHaoStarData_Init,
        &quot;KangHaoFreeSi&quot;: KangHaoFreeSi_Init,
        &quot;KangHao10Si&quot;: KangHao10Si_Init,
        &quot;KangHao39Si&quot;: KangHao39Si_Init,
        &quot;KangHaoWeizhiFufeiSi&quot;: KangHaoWeizhiFufeiSi_Init,
        &quot;KangHaoBlankSi&quot;: KangHaoBlankSi_Init,
        &quot;KangHaoStarSi&quot;: KangHaoStarSi_Init,
        &quot;SuSaiFreeData&quot;: SuSaiFreeData_Init,
        &quot;SuSai10Data&quot;: SuSai10Data_Init,
        &quot;SuSai39Data&quot;: SuSai39Data_Init,
        &quot;SuSaiWeizhiFufeiData&quot;: SuSaiWeizhiFufeiData_Init,
        &quot;SuSaiBlankData&quot;: SuSaiBlankData_Init,
        &quot;SuSaiStarData&quot;: SuSaiStarData_Init,
        &quot;SuSaiFreeSi&quot;: SuSaiFreeSi_Init,
        &quot;SuSai10Si&quot;: SuSai10Si_Init,
        &quot;SuSai39Si&quot;: SuSai39Si_Init,
        &quot;SuSaiWeizhiFufeiSi&quot;: SuSaiWeizhiFufeiSi_Init,
        &quot;SuSaiBlankSi&quot;: SuSaiBlankSi_Init,
        &quot;SuSaiStarSi&quot;: SuSaiStarSi_Init,
        &quot;HaiBinFreeData&quot;: HaiBinFreeData_Init,
        &quot;HaiBin10Data&quot;: HaiBin10Data_Init,
        &quot;HaiBin39Data&quot;: HaiBin39Data_Init,
        &quot;HaiBinWeizhiFufeiData&quot;: HaiBinWeizhiFufeiData_Init,
        &quot;HaiBinBlankData&quot;: HaiBinBlankData_Init,
        &quot;HaiBinStarData&quot;: HaiBinStarData_Init,
        &quot;HaiBinFreeSi&quot;: HaiBinFreeSi_Init,
        &quot;HaiBin10Si&quot;: HaiBin10Si_Init,
        &quot;HaiBin39Si&quot;: HaiBin39Si_Init,
        &quot;HaiBinWeizhiFufeiSi&quot;: HaiBinWeizhiFufeiSi_Init,
        &quot;HaiBinBlankSi&quot;: HaiBinBlankSi_Init,
        &quot;HaiBinStarSi&quot;: HaiBinStarSi_Init
    }
    
    
    result = {
        &quot;xuhao&quot;: xuhao,
        &quot;key_value&quot;: key_value
    }
```
先定义两个变量，用来暂存要下发到后续环节的数据，确保传递顺畅。

```
 return result
```
而每个程序的收尾动作，就是把运行结果返回出去。

### 第 5 个节点——把数据整理成易写入的格式
![](img/87ed8a560d1522ef111a7fb69e8c6758.png)
接下来进入代码节点。第四节点输出的是类似 key:value 的字符串，其中 key 是英文命名，我要在这一步把它转成飞书多维表里对应的中文字段名。代码如下：

```
async def main(args: Args) -&gt; Output:
    params = args.params
    key_value = params.get(&#x27;key_value&#x27;,&quot;blank&quot;).replace(&quot;KangHao&quot;,&quot;康豪&quot;).replace(&quot;HaiBin&quot;,&quot;海滨&quot;).replace(&quot;SuSai&quot;,&quot;苏赛&quot;)
    key_value = key_value.replace(&quot;10Data&quot;,&quot;10元付费直播&quot;).replace(&quot;39Data&quot;,&quot;39元付费直播&quot;).replace(&quot;WeizhiFufeiData&quot;,&quot;未知付费直播&quot;)
    key_value = key_value.replace(&quot;FreeData&quot;,&quot;免费直播&quot;).replace(&quot;StarData&quot;,&quot;星推官直播&quot;)
    key_value = key_value.replace(&quot;WeizhiFufeiDat&quot;,&quot;未知付费直播&quot;).replace(&quot;WeizhiFufeiDa&quot;,&quot;未知付费直播&quot;)
    key_value = key_value.replace(&quot;10Si&quot;,&quot;10元付费私聊&quot;).replace(&quot;39Si&quot;,&quot;39元付费私聊&quot;).replace(&quot;WeizhiFufeiSi&quot;,&quot;未知付费私聊&quot;)
    key_value = key_value.replace(&quot;BlankSi&quot;,&quot;空白私聊&quot;).replace(&quot;FreeSi&quot;,&quot;免费私聊&quot;).replace(&quot;StarSi&quot;,&quot;星推官私聊&quot;)

    
    array_result = [
        {
            &quot;fields&quot;:key_value
        }
    ]
    
    ret = {
        &quot;array_result&quot;:array_result
    }
    
    return ret
```
这段脚本的核心逻辑很简单：把特定的英文字符映射成对应的中文字符，拼接成新字符串：

```
[
   {
      &quot;fields&quot;:{
          &quot;列名1&quot;:列里边的内容1,
          &quot;列名2&quot;:列里边的内容2,
          &quot;列名3&quot;:列里边的内容3,
          以上类推
      } 
   }
]
```
字符串生成后，直接传给下一个节点处理。

### 第 6 个节点——把统计结果写入飞书多维表格
![](img/e3a40552ef03e1d1c1459387fad018fc.png)
这里用的是飞书多维表格官方插件，无需手写代码。但和前一个节点一样，数据得先组织成指定格式的字符串，才能写入表格。

### 第 7 个节点——结束
![](img/993abff550b7a7177ae94b38ddbb5678.png)
结束节点是工作流里必不可少的一环。我最后输出的，就是数据写入飞书多维表格是否成功的状态。

# 开发过程中的几点体会

## 真正的技术动力源于实际需求

无论在行动家小组还是拉新小组，我都注意到同一种现象：某款工具一旦走红，大家就蜂拥而试。当我问起想深入哪个AI领域时，常听到的答复是：

我想钻研Claude Code。

你们讲不讲扣子？

workbuddy我不太会用。

他们很少思考：我真正的应用场景是什么？我的核心需求是什么？

即使提到需求，也往往非常模糊：

1）我想赚钱

2）我需要办公提效

3）我有一家线下店，希望能有客流进店

这就好比有人向AI抛出一个模糊的问题，AI自然只能给出泛泛而谈的答案。于是有人抱怨AI不太管用，却没意识到问题出在需求表述不够清晰。

搞清楚真正需求，才是让技术为我们服务的起点；不纠结于技术细节，才是第二步。起初我觉得飞书多维表里的多选字段很难用代码拆分，后来发现用Python列表就能轻松搞定。

这个问题一度让我困扰了整整一周。只要弄明白自己的需求——就是对那一列的多选数据做分类——而不是死磕技术实现有多难，问题很快就迎刃而解了。

## 用第一性原理拆解复杂问题

运用第一性原理共有六步：拆解系统、质疑假设、删减冗余、逐项优化、提速运转、实现自动化。

### 第一步：把系统拆解到最小单元

系统化思维的核心，是把某件事当成系统来审视。拆解意味着把它拆成最基本、不可再分的单元。公式是：系统 = 要素 × 连接关系 × 环境。

在我这场数据拆解里，要素是三名销售，连接关系涉及渠道来源和转化方式，环境则是每一期的转化周期。

### 第二步：对每个要素发出质疑

针对拆解后的每个要素，问一句：这真有必要吗？质疑必须立足于拆解之上，没拆解就谈不上有效质疑。

起初我只把付费单独拆出来，没细分付费种类。后来又把10元、39元等单独拆成独立要素。

最初我直接在结束节点展示处理结果，结果显示格式杂乱，名字还是英文夹拼音，只有自己能看懂。后来才改用飞书多维表格来保存最终统计数据。

### 第三步：砍掉冗余，保留精华

基于质疑结果重新设计系统：去掉不必要的环节，合并可合并的部分，用新方法取代旧方法。

过去我为每个分类都写大量 if...else... 语句，如下所示：

![](img/0f271c9e1aa5716f16421f97689479bb.png)

类似的代码至少得写六段，总共 6 × 27 = 162 段。后来我借用编程中的"封装"思路，把相似代码抽出来封装成一个函数，如下：

```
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
```

这样一来，至少节省了一百多行代码。

### 第四步：对关键项逐一打磨

系统精简后，才着手对保留下来的关键项进行深度优化。

到此，工作流各个节点基本搭好。不过优化之路还很长，最近比较忙，暂时没深入展开。

### 第五步：提升系统运转速度

系统进入最佳状态后，再加杠杆、提速度。

我写代码时，每写一段就自己测一下，确认没问题再写下一个功能。等几十个变量都设置妥当，整个工作流实现起来就快多了。

### 第六步：让系统自动跑起来

系统稳定且运转加快后，就用自动化工具让它自动跑起来。

Coze 本身就是基于自动化流程运行的，这一点就不必赘述。

## 不要让臆想的困难挡住去路

起初我把技术准备得差不多，却迟迟没去梳理业务问题，也不推进工作流，总担心里面的逻辑自己搞不清楚。

后来拉着销冠浩哥一起梳理，才发现只要迈出第一步，后面其实并不难。

这其实是人类追求完美的天性在作祟：要不就不做，要做就要做到最好。我自己也曾掉进这个陷阱，想要一次性做好，只待在舒适区里。

《福格行为模型》指出，如果对任何事情都抱有"不做大事就干脆放弃"的想法，只会让你苛责自己、充满失望。

我们不该被自己想象中的困难拦住，应该直接起飞，空中加油，尝试用微步骤让自己动起来。

## 把开发当作一种挑战与乐趣

猫哥（腾云猫）看到我在开发这个工作流，对我说："你可以用Codex来帮忙开发。"

我说，现在很多人过度依赖AI，我想亲自开发一遍，这样能更清楚地理解业务，也能吃透Coze工作流。

我曾读过一段英文，自己翻译成中文：AI是一个工具，能实现知识民主化。有人用AI是为了什么都不用做，而有人用AI是为了有机会学习一切内容。

我把这次开发工作流当成一次挑战自我、学习新知识的机会。

## 因信念而看见可能

有人对我说：等你做出工作流，我自己核算一下，没问题了再开始学习。

这就是"看见了才相信"。我以前也劝他多学工作流，他一直有点抗拒。

我以前是程序员，坚信这个销售统计工作流一定能实现。因为相信，所以看见，最终实现了100倍效率提升。最关键的是，不再需要人工费力，能把精力投入到更有价值的事情上。

## 改变的动力来自正向反馈

BJ Fogg在《Tiny Habits》（《福格行为模型》）里有一句名言：People change best by feeling good, not by feeling bad.

中文意思是：感觉良好，改变最佳；感觉糟糕，改变极差。

开发工作流时，我也遇到过不少问题，甚至熬夜。每次实现想要的功能，就会对自己说："太棒了，这问题都难不倒你，你真是太牛了。"

如果深夜还没搞定，也会鼓励自己："你遇到这个问题都没放弃，还在坚持，也太厉害了。"

总之就是给自己正反馈，永远不让自己感到挫折，不让自己难受，这样才能保持持续改变的动力。

# 结语

特别感谢洋哥，我时常看到他的辛苦，没有他就没有这个破局的生态。

感谢破局里的众多同事，正是他们营造的积极向上的氛围，让我感受到了极大的温暖。

有人帮我算过命，说我贵人缘深，确实身边有很多贵人，给了我很多帮助。