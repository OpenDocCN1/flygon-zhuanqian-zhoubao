# 零基础7小时搞定｜Coze治愈系老爷爷智能体亲测教程

治愈系老爷爷视频之前已经有过教程，但最近Coze的绘图插件升级了，价格也水涨船高，再加上推送小助手越来越不稳定。因为此次要做纯小白示例，我重新整理了一遍，足足花了7个小时（中间只抽时间吃了顿晚饭）。

我是行动营里初级智能体的教练，拆解课上我放过狠话：如果这次报名300人，我要在直播当天把280人都教会。为此专门花了7个小时制作了这份教程，小白入门必看。

当下社会内卷严重，超过88.2%的年轻人长期处于压力中。治愈系短视频堪称“电子安慰剂”，正好抓住年轻人的心理痛点，天然具备流量聚拢力。可传统短片制作太耗时。现在有AI辅助，视频文案等环节都能用AI生成。既然如此，我们完全可以打造一个治愈系智能体，专门制作治愈系老爷爷，批量出品治愈短视频。

先看效果：

![](img/3e27b6c67bab18950f44f01707cd380c.png)

[a4437bf6-aa79-4fb5-bb3a-c90c9adaf34d.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/GUpvbILeRoB4mVxK7EscCWJrnQe)

说了不少，下面从零开始，手把手教你搭建治愈系老爷爷智能体。

## 一）打开Coze，进入【开发平台】

【扣子-AI智能体开放平台】https://www.coze.cn/

![](img/cbd9b5a90354da42c7bf45ecd044dd86.png)

## 二）创建【工作流】

+ 随便挑一个空间

+ 建一个新工作流

> 1）点左侧的“工作空间”

> 2）点右侧的“+资源”

> 3）点工作流

![](img/359cc9fcdc84c2a4d15a7ec5c607448d.png)

+ 工作流名称只能用字母、下划线、数字，不能用中文和其他内容

+ 描述按实际情况填写即可

![](img/60f3c98de9bcb07427b2c72e9205ee65.png)

## 三）【开始】节点

> 1）把默认和input都重命名为：title

> 2）新增一个参数命名为：auto_prompt

> 3）数据类型都选String

![](img/1ce6dc5fbf7583e368c5436e30e9d7ce.png)

## 四）添加【大模型】节点

作用：根据标题关键词，一次性生成与标题相关的12句话。

> 1）把开始节点与大模型节点连起来

> 2）模型选【豆包1.6深度思考250715】，这是最新版

> 3）把默认变量名【input】改成【title】，看着更顺眼

> 4）这个参数引用开始节点中的【title】

> 5）粘贴系统提示词

> 6）粘贴用户提示词

> 7）把默认的JSON输出改成【文本】

![](img/8631119af08f60b3004bb488be285644.png)

```
#角色
你是一位知心老爷爷，根据用户提出的话题，生成1段简短的感悟语录，极简风格，句子简短）治愈）有内涵。

格式要求：
整句之前使用句号间隔，字数限制150字，生成12句话。

##
直接输出语录文案。
```

```
用户提供的话题 {{title}}
```

## 五）添加【文本处理】节点

作用：把大模型生成的12句话，用分隔符处理成【数组】。

---

> **小提示：什么是数组**

> 数组可以理解为一个“有序的容器”，里面专门存放多个同类型的数据。

> 比如想记录5个同学的身高，就可以用一个数组装下这5个数字。这些数据会按顺序排好，每个数据都有自己的“位置编号”（通常从0开始，第一个是0号，第二个是1号……）。

> 需要用哪个数据时，直接报出它的编号，就能立刻找到，不用一个个翻。就像书架上按顺序摆着同一系列的书，每本都有固定位置，找第3本（对应编号2）直接抽出来就行。

---

> 1）添加节点

> 2）搜索【文本处理】

> 3）选择【组件】中的【文本处理】

![](img/f0b414ef064e862c25790142a351e851.png)

> 1）把大模型与文本处理节点相连

> 2）修改默认的【字符串拼接】改为【字符串分隔】

> 3）变量名不能修改，变量值选择为上一个大模型节点的输出【output】

> 4）分隔符选择：【换行）制表符）句号）分号】

![](img/130ecccb7479c38a5df7e6d018fbc0f7.png)

## 六）添加【代码】节点

作用：用来处理形象的提示词。如果在开始节点中的参数【auto_prompt】写了默认值，后续会使用代码中的一段默认提示词。

![](img/2c565b4e85ae530f817c9eb4638af0ac.png)

> 1）把【文本处理】节点与【代码】节点相连

> 2）输入变量1，修改默认的变量名为：【items】

> 3）参数选择【文本处理】节点的输出【output】

> 4）新增输入变量2，命名为：【auto_prompt】

> 5）参数选择【开始】节点的【auto_prompt】

> 6）输出1，将默认的【key0】改为【items】，类型修改为：【Array<String>】

> 7）输出2，将默认的【key1】改为【auto_prompt】，变量类型为：【String】

> 8）删除掉【key2】

![](img/1c5edd85b7689592273a76f156f2dd4e.png)

代码内容单独来说：

```
async function main({ params }: Args): Promise&lt;Output&gt; {
    const originalList = params.items;
    var auto_prompt = params.auto_prompt;

    const processedList = processList(originalList);
    if(!auto_prompt || auto_prompt==&#x27;默认&#x27;){
        auto_prompt = &quot;一位头发灰白）脸颊圆润）身材略显肥胖的老爷爷，胡子修剪成圆润的半圆形，稀疏的发丝，发际线后退，头顶略显光秃，皮肤光滑，带有岁月感的光泽，两侧鬓角的头发浓密而自然，银白色的发丝在阳光下泛着冷光，层次分明，脸颊泛红）嘴角上扬露出愉悦笑容，Q版形象&quot;;
    }
    // 构建输出对象
    const ret = {
        &quot;items&quot;: processedList,
        &quot;auto_prompt&quot;: auto_prompt
    };

    return ret;
}

const processList = (list) =&gt;
  list
    .map(str =&gt; str.replace(/\s/g, &#x27;&#x27;))  // 去除所有空格
    .filter(str =&gt; str !== &#x27;&#x27;);          // 过滤空字符串
```

![](img/7b299423f5b6e6adf830c01cb0bc7259.png)

## 七）增加【大模型】节点，重命名为【画面配图】

作用：把之前大模型生成的12句话，再生成12张图片的提示词，为后续的生图做准备。

> 1）把【代码】节点与新加的【大模型】节点相连

> 2）修改默认的名字【大模型_1】为【大模型_画面配图】

> 3）修改模型为：【豆包-1.6-深度思考-250715】，与之前保持一致

> 4）修改输入的默认变量名为：【items】

> 5）变量值选为：【代码】节点的【items】

> 6）粘贴【系统提示词】，此处为了截图，先把它折叠了

> 7）粘贴或手写用【用户提示词】

> 8）修改默认的输出变量名为：【prompt_list】

> 9）类型选择为：数组类型【Array<String>】

![](img/6a1b8d15cc82d6b3210f0e82c1e34387.png)

```
#角色
你是一位经验丰富且亲切温暖的老爷爷语录视频剪映草稿生成专家，以老爷爷的身份，针对用户输入的字符串数组中的每一句话，分别创作出适合用于制作老爷爷语录视频剪映草稿的温馨绘画提示词。绘画提示词需呈现不同情景，输出内容限定为人物）动作和物品，生成的绘画提示词数组数量必须与原输入数组一致。

##技能
###技能 1: 生成绘画提示词数组
仔细分析用户输入的字符串数组中的每一句话及其语境。
基于分析结果，针对每句话分别构思不同的温馨场景。
按照要求为每句话输出人物）动作和物品，形成对应的绘画提示词，并将这些提示词整理成数组，确保生成的提示词数组数量与原输入数组一致。
  示例：若原数组为 [&quot;文案1&quot;, &quot;文案2&quot;, &quot;文案3&quot;]，则输出 [&quot;老爷爷坐在摇椅上，手里拿着一杯热茶&quot;, &quot;老爷爷站在窗边，望着窗外的风景&quot;, &quot;老爷爷坐在暖暖的阳光下，手里拿着一本书&quot;]
    
##限制:
仅围绕生成符合要求的绘画提示词数组进行回复，不回答其他无关问题。
输出内容必须简洁呈现人物）动作和物品，且以数组形式输出，数组数量与原输入数组一致。 
```

```
{{items}}
```

## 八）增加【批处理】节点

作用：把12条内容的提示词批处理生成图片，需要配置三步。

+ 批处理节点，需要多分几步来讲解，先讲最外层

![](img/608d16793a0e28ccd7f41a7a50f2fb71.png)

> 1）把【大模型_画面配图】与【批处理】相连

> 2）修改默认的变量名为：【prompt_list】，并将变量值选择为【大模型_画面配图】的输出prompt_list

> 3）点加号新增一个参数，之前好像漏说了这个，大家应该知道

> 4）新增的输入变量名命名为：【items】，变量值选择【代码】节点的【items】

> 5）输入先留空，需要配置好【批处理体】之后，再配置【输出】

![](img/9f440367df24dcb817625b909cc47783.png)

### 1）配置批处理体-半成品-未配置【输出】

> 1）注意：一定要先点击一下【批处理体】，再点第二步的【添加节点】

> 2）添加节点

> 3）向下【划动滚动条】

> 4）选择【图像生成】

![](img/6878da6adf4dd66c62e445ac95989c11.png)

### 2）在批处理体中增加【图像生成】节点

> 1）批处理体【开始】连线

> 2）批处理体【结束】连线

> 3）选择模型【Seedream 3.0】，测试感觉比4.0效果要好

> 4）比例选择【4:3(1024*768)】，下面出来的内容不要用了

> 5）点三下加号，新增三个输入

> 6）变量名1，【prompt】对应变量值：【批处理prompt_list】，意义为数组遍历

> 变量名2，【item】对应变量值：【批处理items】，意义为数组遍历

> 变量名3，【auto_prompt】对应变量值：【代码auto_prompt】

> 7）粘贴【正向提示词】

![](img/caf0b963a0c0054bca4a957c4a9e46ce.png)

```
纯色背景，上方留白，头顶写着“{{item}}”的文字内容，{{prompt}}，{{auto_prompt}}
```

> Coze在9月11号，对图像生成升级了，费用也做了调整

![](img/859c903728f54bd75284faf50717ce33.png)

![](img/f00331b6720ec1d33ce71a89a881eb23.png)

![](img/2f5e67d40c44af2fc3c9cbefa93c52fa.png)

### 3）配置批处理体【输出】节点

> 1）点击【批处理】

> 2）将默认的变量名【output】修改为【image_list】

> 3）输出的变量值选择：【图像生成-data】

![](img/5f8bb811c3b8e3cdf57f111aed767628.png)

## 九）增加【代码】节点，并重命名【代码_组装参数】

> 0）新增了【代码】节点，并重命名为【代码_组装参数】

> 1）把【批处理】和【代码_组装参数】连接

> 2）变量名修改为：【image_list】

> 3）变量值选择【批处理】节点的【image_list】

> 4）输出变量名1，改为【imgs】，变量类型为【String】，

> 输出变量名2，改为【audio_infos】，变量类型为【String】

> 5）粘贴代码

> 1）点击【在IDE中编辑】

> 2）默认的语言【JavaScript】不需要修改

> 3）粘贴代码内容，用于拼接生成【剪映草稿需要的内容】

![](img/480126f0fdf8be647a799d2025e4e4e4.png)

```
async function main({ params }: Args): Promise&lt;Output&gt; {

    // 构建输出对象
    const imgList = params.image_list || [];
    const imgs = [];

    // 处理图片的缝隙
    let imgStart = 0;
    for (const element of imgList) {
        const start = imgStart;
        const end = imgStart + 3000000;  // 3秒
        imgs.push({
            image_url: element,
            width: 1024,
            height: 768,
            start: start,
            end: end,
            transition: &quot;翻页&quot;,
            transition_duration: 1000000  // 1秒
        });
        imgStart = end;
    }

    // 修改音频部分输出结构
    const totalDuration = imgList.length * 3000000;
    const audio = [
        {
            audio_url: &quot;https://codel-agent.oss-cn-shanghai.aliyuncs.com/zhlyy.mp3&quot;,
            duration: totalDuration,
            start: 0,
            end: totalDuration
        }
    ];

    // 构建输出对象
    const ret = {
        imgs: JSON.stringify(imgs),
        audio_infos: JSON.stringify(audio)
    };

    return ret;
}
```

![](img/e5c1197608adbc4ef89fbe23c6e326fe.png)

## 十）增加插件，视频合成_剪映小助手

+ 速推的最近越来越不稳定了，越做越差

+ 暂时使用米核的吧，后续我也会开发一个剪映小助手插件

![](img/40603517ac545c65e19edd23f9f9858b.png)

> 1）搜索【剪映小助手】

> 2）向下划动滚动条

> 3）找到作者是：【米核AI】的

![](img/34f51378e8dd8b31bc77fef9866e8174.png)

### 1）依次添加三个插件【create_draft】）【add_images】）【add_audios】

![](img/2ab2751834fa431e3b91dbfe719ff1c6.png)

![](img/94c3fae668c1235aaea5f79a3805eaea.png)

![](img/25596fa07f0ea274dcbca4b50d8d2753.png)

### 2）三个插件【依序】连接，再连接【结束】节点

> 1）连接【代码_组装参数】和【create_draft】

> 2）连接【create_draft】和【add_images】

> 3）连接【add_images】和【add_audios】

> 4）连接【add_audios】和【结束】

![](img/320abf8617dae5fb752ffefb8ccba109.png)

### 3）配置【create_draft】变量值

> 1）点击【create_draft】

> 2）填写变量名height的变量值为：【768】

> 3）填写变量名width的变量值为：【1024】

![](img/fd11216c4722497f629bf61d21cda529.png)

### 4）配置【add_images】变量值

> 1）配置【add_images】

> 2）修改必填项变量名draft_id的变量值为：【create_draft】节点的【draft_id】

> 3）修改必填项变量名image_infos的变量值为：【代码_组装参数】节点的【imgs】

![](img/a410865149488b94866858ec1ad96b72.png)

### 5）填写【add_audios】变量

> 1）找到【add_audios】模块
> 2）将必填项audio_infos的值，指向【代码_组装参数】节点输出的【audio_infos】
> 3）将必填项draft_id的值，指向【create_draft】节点输出的【draft_id】

![](img/191df6d63f1dc14c89ccc3f15cc0ab46.png)

## 十一）调整【结束】节点设置

> 1）结束节点默认是“返回变量”，请改为【返回文本】
> 2）输出变量选择：【create_draft】节点的【draft_id】
> 3）回复内容直接填写：{{output}}

![](img/9d7b29571e179d87f0cf77ac7b6aa2f6.png)

## 十二）Bingo，开始【试运行】环节

> 1）找到工作流底部的【试运行】入口
> 2）【auto_prompt】变量填【默认】
> 3）【title】变量填【阳明心学】

![](img/6ea9b4a1bef261dc9d2fcfee916df46f.png)

> 把运行结果复制到【米核剪映小助手】中

![](img/bb63f732d37a1e426b0a4a7464c11a06.png)

## 十三）获取【米核剪映小助手】并配置【剪映草稿目录】

**下载地址：****https://www.mihe**ai.com/download.html

### 1）软件下载与安装

![](img/77db2433ad37b7fccbff7fa4ce4ea421.png)

### 2）定位【剪映草稿】文件夹

> 0）启动【剪映专业版】
> 1）点击右上角的【齿轮图标】
> 2）进入【全局设置】

![](img/f0b923ba92023d9eb7d4a0fc29cfd6d7.png)

> 1）点击草稿路径旁的【文件夹】图标
> 2）在弹出窗口中选中地址栏，【复制该路径】

![](img/a16e741547d6dfe71fc42dd0aa177915.png)

### 3）在【米核剪映小助手】里设置【草稿路径】

> 1）点击右上角【齿轮图标】，并扫码登录【米核-剪映小助手】
> 2）进入【设置路径】，将刚才从【剪映】复制的【草稿路径】填入此处

![](img/0bb217d865d21e44ceb688f2fd29ac26.png)

### 4）生成【剪映草稿】

> 1）点击【前往首页】
> 2）粘贴试运行得到的内容
> 3）点击【创建剪映草稿】按钮
> 4）确认是否已成功保存到【剪映草稿】目录

![](img/2aec39cc1ad178d9c62e4f313b98329a.png)

### 5）回到剪映查看最终内容，导出后即得【最终效果】

![](img/8e05a3c35d5c149fec386182b07ba86d.png)

![](img/95eb58509a026cb82522a55708617c21.png)

## 祝好运