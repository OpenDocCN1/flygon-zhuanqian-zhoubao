# AI 原生组织的一线员工实践，coze打造销售统计系统

> 来源：[https://my.feishu.cn/docx/ONHedoI0yofYoDxGv1fcCmPhnLr](https://my.feishu.cn/docx/ONHedoI0yofYoDxGv1fcCmPhnLr)

# 背景和意义

破局的流量来源有点广，有 10 元产品、39 元产品、星推官、公众号等，我们目前销售还有 3 个人，每个人还是多个企微账号，有很多转化来源，然后我们其实还有一种分类——转化方法，还分为私聊转化和直播转化。

就单单看看我们的人数和转化方法，就有 3 * 2 = 6 种，然后算上其他各种流量来源，我在设置变量的时候，发现足足设置了 40+ 变量，基本上把各种情况都给考虑到了。

每次统计，人工统计花 30 分钟，都是基本时长，99 %可能比这个时间还要长，而现在我开发出来的工作流经过同等数据量测算，只需要 15 秒。

![](img/97a7a49bd99760a5a5cd2ab8ce940b86.png)

时间缩短了，这还只是其中一个优点，最主要是人工统计，一不小心就会选择某一个列中的某一多选选项，进而算错，而工作流只要思维逻辑转成代码之后不错，基本上在计算过程中不会搞错。

# 使用前提

[Workflow-AnalyzeData_SiliaoZhibo-draft-6732](https://my.feishu.cn/wiki/Z8kRwDb1uihcVXkmTSGcPCcknUd?from=from_copylink)把自己开发的工作流完全给公开出来，给大家一个zip文件（ 点击   里边就可以下载），大家可以根据自己的需求，更改成符合自己业务的版本。

这个工作流适合使用飞书多维表格进行记录的业务，但是想要导入Coze的话，就需要开通它的会员，不过你只需要开通第一个月会员，后边就可以不用开通了。

# 工作流拆解

## 整体节点

![](img/906914bdcadbe1b5c524203d6a7eac2a.png)

一共是 7 个大的节点。

第 1 个节点——开始，这个是所有工作流都必须有的，需要自己输入工作流的数据放到这个节点。

第 2 个节点——筛选的条件，这个节点是代码节点，就是形成一个json数据，生成一个筛选的条件，这样方便从飞书多维表格里边筛选出来对应的数据。

第 3 个节点——飞书多维表格查询数据，飞书多维表格官方插件的查询节点，就是直接从飞书多维表格里边把数据筛选出来。

第 4 个节点——进行统计的循环，循环节点，里边有业务逻辑的处理代码和中间变量的设置，是这个工作流中的最重要节点。

第 5 个节点——格式化数据方便添加，代码节点，把统计出来的数据形成飞书多维表格添加能够接受的格式。

第 6 个节点——统计数据存入多维飞书表格，飞书多维表格官方插件的添加节点，把查询出来的数据存入到飞书多维表格里边。

第 7 个节点——结束，这个是所有工作流都需要的节点，可以用来显示最后的结果。

## 详细节点拆解

接下来，我会一个节点一个节点给大家详细讲解，让大家看看这个工作流的实现过程。

### 第 1 个节点——开始节点

开始节点是所有工作流必须的，少了这个就无法执行了，这个节点主要的作用是把我们需要工作流处理的数据给输入到工作流里边，说起来工作流的本质其实就是 IPO（Input-Process-Output，也就是输入-处理-输出），就是输入给工作流数据，之后工作流进行处理，然后工作流输出结果。

![](img/3cf837a5ef7151cbdb16eb6d066b581d.png)

我这边在开始节点里边需要输入 3 个变量：

一个变量是yuanbiao，我们自己原先记录数据的飞书多维表格链接。

一个变量是 Jilubiao，统计出来的数据，进行记录的飞书多维表格链接。

还有最后一个变量是qishu，这个是输入我们这边统计的期数。

### 第 2 个节点——筛选的条件

![](img/978d7b9ab6dc6d6862ae4047621a537e.png)

这个节点是代码节点，里边就是我自己写的代码。

需要输入一个变量——qishu，这个就是我们在开始节点输入的变量。

主要作用是形成一个 json 字符串对象输出给下一个节点，因为咱们这边不是直接使用自然语言来描述飞书多维表格的筛选条件，需要向下边这样的json字符串：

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

这个就是特定格式，具体的可以看飞书官方官网的解释 https://open.larkoffice.com/document/docs/bitable-v1/app-table-record/record-filter-guide

我其实在这里边形成的飞书多维表格筛选条件是：

1）体验营期数开班日期是特定的期数

2）3 天无理由退款期没有申请退款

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

最后这个节点就是输出 myCondition 这个json字符串对象。

### 第 3 个节点——飞书多维表格查询数据

![](img/893855a1fef04acf0286cb79908414e7.png)

这个节点是飞书官方插件，用来查询飞书多维表格的插件，这个只需要咱们输入需要查询的飞书多维表格链接（app_token）、前边筛选的条件节点形成的json字符串对象（filter）和查询出来的条数（page_size)。

这个是需要按照它的查询条件填写就可以了，相当于它把代码给我们写完了，它最后输出一些特定格式的数据，方便我们后边处理。

### 第 4 个节点——进行统计的循环

![](img/82dde9d9f4c6d51a51fc364af8d9e5c7.png)

![](img/2bad2f89a159ed21990b0b04812dc69f.png)

这[统计销售分享工作流](https://my.feishu.cn/wiki/Z8kRwDb1uihcVXkmTSGcPCcknUd?from=from_copylink)整个工作流的最重要节点，它是循环加上代码处理业务逻辑，因为设置的变量超过 40 个，没有办法全部截图出来。大家可以到    下载zip文件导入到coze里边进行查看。

我这边讲解一下这个节点的整体逻辑，我们有 3 个销售，每个销售至少有 2 个企微账号，然后还需要区分私聊成单和直播成单，还有各个渠道来源，这样算起来就是一共是 40 多个变量，我们需要区分每一个销售所有的渠道来源，这样才能精细化管理。

Python整体代码如下：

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

我接下来一部分代码一部分代码讲解一下。

```
import json
```

第一行代码，这个是引用外部代码，不需要我们自己来写代码就可以实现一些功能，再简单来说，就是拿别人的代码实现自己的目标。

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

这部分代码【份额计算】，就要是同时加上我们三个销售，那就是每个人分得 1/3，要是只加上两个销售，那就是每个人分得 1/2，要是只加上一个人，那就是划分给这个人。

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

这些是把所有的变量都从输入里边获取出来，方便我们后边进行处理。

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

这些就是区分出来对应的销售名下的成交单子，并且区分是直播出单还是私聊出单。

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

我们的流量来源比较广泛，这段代码就是把流量来源区分开，结合着上边【份额计算】的代码，就可以把每个销售每个渠道直播出单还是私聊出单都能统计出来。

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

使用两个变量，把我们想要传递到下一个节点的数据保存起来，方便传递。

```
 return result
```

这个是所有程序最后一句话，就是把程序运行的结果返回。

### 第 5 个节点——格式化数据方便添加

![](img/87ed8a560d1522ef111a7fb69e8c6758.png)

这个节点就是代码节点，里边是我写的代码，第 4 个节点输出的变量是 key:value 的这样的字符串，但 key 是英文的变量名，需要在这个节点里边把 key 中的值改成中文的飞书多维表格列名。代码如下：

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

这段代码里边其实就是把一些特定的英文字符使用另外的特定中文字符进行替换。然后形成如下的字符串：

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

然后就是输出到下一个节点。

### 第 6 个节点——统计数据存入多维飞书表格

![](img/e3a40552ef03e1d1c1459387fad018fc.png)

这个节点是飞书多维表格官方插件，不用自己写，但是像第 5 个节点那样把数据整理成一定格式的字符串才能把数据放到飞书多维表格里边。

### 第 7 个节点——结束

![](img/993abff550b7a7177ae94b38ddbb5678.png)

结束节点，这个是工作流都不可缺少的。我这边最后输出的就是飞书多维表格存入数据之后是否成功的信息。

# 开发出来的感悟

## 需求才是推动技术发展最终动力

我不管是在行动家组服务中还是在拉新组服务中，都发现了一个问题，就是大家看到了一个爆火的工具，都会一拥而上。一问到，你想要了解什么AI方向。

就会有以下类似的回答：

我想要学习Claude Code。

你们这教扣子不？

workbuddy不怎么会用。

其实他们不会考虑，自己到底有什么应用场景，我到底是什么需求。

就算是说到需求的时候，也是非常模糊的需求：

1）我想要赚钱

2）办公提效是我需要的

3）我有一个线下店，我想要人来我店里边

就像很多人问 AI 一个模糊的问题，那么 AI 也只能给一个大而全的回答，很多人会说，AI 真垃圾，而不是想着把自己的需求更加明确化。

明确需求其实是能够让技术帮助我们的第一步。不陷入了技术的细枝末节里边，这个是让技术很好帮助我们的第二步。我刚开始以为飞书多维表格里边的多选选项，很难使用代码进行区分出来每个选项，但其实后边发现直接使用 Python 里边的数组，很容易就解决了。

这个当时卡了我有一周，其实只要明确自己的需求，这是把这个列里边多选数据进行分类，而不是只考虑技术到底是多难，其实就可以把这个问题很快解决。

## 应用第一性原理，能够解决很多问题

第一性原理的应用是有六步：系统化拆解，质疑一切，应删则删，逐项优化，加快运转，自动化

### 第一步，系统化拆解

系统化思维，就是要把一件事当作一个系统去思考。拆解就是把它分解到最小不可再分的单元，使用到的公式：系统 = 要素 * 连接关系 * 环境。

我需要进行数据拆解，要素就是 3 个销售，连接关系就是渠道来源、转化方式，环境是每期转化周期。

### 第二步，质疑一切

对每一个要素问真的需要吗？质疑必须建立在拆解之后，没有拆解就无法有效质疑。

我刚开始是把付费拆了出来，但是没有把付费的详细种类给拆出来。后边又拆出来 10 元、39 元等两个要素。

我原先直接把最后处理的信息展示在结束节点里边，但是发现这样展示没有格式，名字还是英文加拼音，只能我看懂，后边我才改成了使用飞书多维表格存储最后的统计出来的数据。

### 第三步，应删则删

在质疑的基础上，重新设计系统。删掉不必要的，合并可以合并的，用新方法替代旧方法。

我原先是一个分类就写了很多 if...else... 的代码，如下：

![](img/0f271c9e1aa5716f16421f97689479bb.png)

这样类似的代码，我需要至少 6 段，这样就是相当于 6 * 27 = 162 段代码，我后边使用了编码里边的一种方法——封装，直接把相似的代码，给提取出来，写成了一个函数，代码如下：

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

一下子，就至少省了 100 多行代码了。

### 第四步，逐项优化

系统精简之后，才开始对每个保留下来的关键项做深度优化。

我到这一步，其实已经把工作流整体的几个节点设置完成。后边还有很长的路要走，因为我这边还需要接着优化，不过最近确实是比较忙了。

### 第五步，加快运转

系统已经是最优状态后，给它加杠杆、提速度。

我其实是每次写一些代码，就会自己测试一下，这样测试过之后，确定可以了，才开始写下一个功能。其实当几十个变量设置之后，我的工作流实现起来就快了很多。

### 第六步，自动化

当系统稳健、周转加快之后，使用自动化工具自动运转。

Coze 本来就是使用自动化的流程进行运转的，我就不用着重说明这点了。

## 不要被自己想象中的困难拦住

我刚开始把技术都搞了差不多，却迟迟没有去梳理业务问题，没有接着去把工作流推进，总感觉这里边的逻辑，我会搞不明白。

后来还是拉着我们的销冠浩哥一起梳理了一下，发现迈出来第一步之后，其实后边就是没有那么难的。

其实这是人类天性中追求完美的天性导致的失败因素，就是很多人就会想，要不做就不做，要做就做到最好。我就是陷入这里边的，想要一步做好，就在自己舒适圈里边做事。

《福格行为模型》里边说，对任何事都抱有不做大事就干脆放弃的想法，只会让你苛责自己、充满失望。

我们不要被自己想象中的困难拦住，就应该是，直接起飞，空中加油，就应该尝试着使用微步骤让自己动起来。

## 以挑战为乐趣

猫哥（腾云猫）见到我开发这个工作，他讲，你可以使用 Codex 来帮助你开发呀。

我说，现在很多人过分依靠 AI，我是想要自己开发一下，这样可以能够对于咱们业务了解更清楚，然后理解一下 Coze 工作流。

我听过一段话，那是一段英文，我自己翻译成中文就是：

AI 是一个工具，它是可以实现知识的民主化，有些人使用 AI 是为了让自己不用做任何事情，而有些人使用 AI 是为了让自己能够有机会学习一切内容。

我是把这次开发工作流当成一个挑战自己的机会，当成一个学习的机会。

## 因为相信，所以看见

有人对我说，你做出来工作流之后，我需要自己也算一下，要是没有问题，我再开始学习。

这是因为看见，所以相信的话语，我以前也劝他多多学习工作流，他有些抗拒。

我以前做过程序员，我坚定这个销售统计工具流能够实现的决心，因为相信，所以看见，最后实现了 100 倍效率的提升，最主要还是不需要人工费力了，可以把精力放到更有价值的地方。

## 持续改变自己，就要让自己感觉良好

在 BJ Fogg 《Tiny Habits》（《福格行为模型》）书中有这样一句话：People change best by feeling good, not by feeling bad.

中文的意思就是：感觉良好，改变最佳，感觉糟糕，改变极差。

我开发工作流的时候，也遇到很多问题。也有搞到深夜的时候，每次把自己想要的功能给实现了之后，就会说，太棒了，这问题都难不倒你，你真是太牛了。

要是深夜还没有搞定，也会告诉自己，你遇到这个问题，都没有放弃，还在坚持，这个也太厉害了。

反正就是给自己一个正反馈，永远不让自己感到有挫折的时候，永远不让自己感到难受，这样才可以让自己有持续的动力去改变。

# 写在最后

感谢洋哥，因为我很多时候是看得见洋哥的辛苦，没有他就没有破局的生态。

感谢破局的很多同事，因为他们营造的积极向上的氛围，让我感受到极度的温暖。

有人帮我算过命，说我会有很多贵人缘，确实自己身边是有很多贵人的，帮助我很多。