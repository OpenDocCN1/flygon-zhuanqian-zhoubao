# 我的第一个RPA商单项目：船舶信息自动化获取实战分享，到手小一千元！

> 来源：[https://avlbylannnh.feishu.cn/docx/FHAzdj3iNoGL16x9MBVcxFisnfd](https://avlbylannnh.feishu.cn/docx/FHAzdj3iNoGL16x9MBVcxFisnfd)

# 引言

大家好，我是Rovy，一名专注于RPA+Agent应用实践的开发者。最近完成了自己第一个RPA商单项目，内容是围绕“船舶信息获取”展开的自动化流程开发。项目周期一个月，最终客户满意结单，到手920元，也趁机考了影刀RPA高级认证。今天把整个过程梳理记录一下，希望对大家有帮助！

---

# 一、项目背景和任务内容

![](img/5f2fd0fab1da4373a78b82809dee3a27.png)

这次的RPA项目是朋友介绍的，客户需要实现一个关于船期信息采集、邮件抓取与Excel整理的自动化系统，具体需求如下：

+   **网页表单提交+数据下载**

+   Foxmail邮件客户端中抓取邮件内容，导出为Excel

+   整理Excel，将多个单元格数据合并处理

总价700，店铺抽成后实际到手560，后续因新增功能加了400，最终结算920元。

---

# 二、流程设计与技术路线

任务虽然不算特别复杂，但涉及系统比较多：浏览器网页、Foxmail客户端、Excel数据处理，每一步都不能出错。以下是我自己整理的完整流程：

![](img/264598d4e6b26745d0fbdaca360de441.png)

> 首先从这个表里面读取信息，然后进行船舶信息的查询。这里对应的就是影刀流程里面的循环操作。

![](img/2e4fc468f8015bdd550feaf0ff26b4d0.png)

## 1）Foxmail邮件提取

这里要从邮件里面读取内容并整理成特定的格式。

![](img/a0a5c7106e524e553efa40e9dbae3d88.png)

+   读取特定主题（如 ITINERARY）的邮件内容；

+   抓取后处理到 Excel 特定格式；

+   遇到难以抓取的区域，使用剪贴板方案绕过技术限制。

![](img/7443f2d4708cd4acd53bd5ea8d616a59.png)

## 2）网页数据下载

要从不同的网站获取船舶信息，进行更新。

![](img/173337aa5578e2e89170b05fdf3a94de.png)

![](img/831f2ae1a5f3a25a660bc446dfd8442d.png)

包括多个船务平台：

+   **HiFleet**

+   **船讯网**

+   **G2官网**

+   **津港通**

每个平台都有不同的结构，抓取过程需要用影刀RPA进行元素识别 + xpath定位。

![](img/b06f263efec84d98ef108e2f3fd1ed38.png)

![](img/8f5585b2781271d83ef7593abaeb3b2b.png)

## 3）Excel数据整合

使用excel来整理爬取的信息。

![](img/548c4548db21d41ea3ee4cf6daba9074.png)

+   提取船名+港口+时间等字段；

+   多个单元格合并为统一格式；

+   部分需要格式转换，处理时间字符串等。

![](img/d5f5cb89b7cf51876548bebf7daf5485.png)

![](img/e72c79e9ffa7765da070467d5ff52a6c.png)

---

## 4）发送邮件

这里从excel里面读取内容，然后到foxmail发送即可。不过里面还是有一些细节需要处理，也要注意加一些异常处理。

![](img/623035c3c8e4179ee844f4479ecd6932.png)

# 三、开发过程中的挑战

做的过程中也遇到不少坑，这里简单做个记录：

### 📧 邮件客户端数据抓取

Foxmail无法直接获取正文，只能靠间接方式处理，最终采用“全选 + 粘贴”方法解决，灵感来自客户所谓的“笨方法”。

注：有问题要多和用户沟通，很多时候能提高解决问题的效率。

### 🧭 网页风控机制

如船讯网会触发风控机制，需要处理“搜索不到”“文件 no data”的情况，写了判断逻辑自动跳过或提示错误。

### 📊 Excel格式复杂

+   多Sheet页管理；

+   动态拆分港口和对应事件；

+   用 Python 对数据进行格式化，如处理事件格式为 ETA 0900 21 FEB 2025。

---

# 四、使用AI赋能

整个流程用到了影刀RPA + Python 脚本协同开发，字符串的处理也是这个项目的一大难点。

看似需要用编程技术，其实小白也完全可以使用AI来搞定。描述好需求就可以了。

这里简单说一说，思路都是类似的，要懂得借助AI。

比如：这里要做一个格式转换

![](img/395a3e4af5c3780e335a94550ce32c1b.png)

直接询问AI，让其生成python代码

处理港口和时间事件的 Python 函数

![](img/2ecdd6b3bd9aab9e9d5ef7084b00c13a.png)

注意！复杂格式处理用 PyCharm 本地开发测试好，再集成到影刀执行节点里，提升调试效率。

## 具体案例

### 问题描述

这两个船名搜索出来的元素不固定，不能唯一捕获目的地

```
KIWI ARROW
```

```
PETREL ARROW
```

![](img/8ca36bbdd559e9f769ac790e28ea05bf.png)

![](img/1140c08d58ed41c8d73c5b7582d80d24.png)

![](img/619fba0006da191d4c2563e776025bf2.png)

### 解决方案

问AI

![](img/88f18b737883d01b0325e8afafdaf217.png)

```
给出捕获这个元素下面元素值的xpath路径【/html/body/div[13]/div[2]/div/div[4]/div/div[1]/div[1]/table/tbody/tr[6]/th[2]】


【&lt;tr&gt;                                                                                                                                                                                                                                              &lt;th&gt;船长：&lt;/th&gt;                                                                                                                                                                                                                               &lt;td id=&quot;si__length&quot; title=&quot;200米&quot;&gt;200米&lt;/td&gt;                                                                                                                                                                                                                                 &lt;th class=&quot;xh-highlight&quot;&gt;目的地：&lt;/th&gt;                                                                                                                                                                                                                             &lt;td id=&quot;si_dest&quot; title=&quot;PECHY&quot; class=&quot;&quot;&gt;PECHY&lt;/td&gt;                                                                                                                                                                                                                    &lt;/tr&gt;】
```

```
**从你的HTML****结构来**看，给定的XPath路径 /html/body/div[13]/div[2]/div/div[4]/div/div[1]/div[1]/table/tbody/tr[6]/th[2] 指向的是一个 &lt;th&gt; 元素，而你想要的是获取其下方的具体值，即 &lt;td&gt; 的内容。
在提供的HTML片段中：
目的地： 对应的 &lt;th&gt; 标签的下一个 &lt;td&gt; 是： 
&lt;td id=&quot;si_dest&quot; title=&quot;PECHY&quot; class=&quot;&quot;&gt;PECHY&lt;/td&gt;
 这个 &lt;td&gt; 存储了 &quot;PECHY&quot;。
适用于捕获该元素（目的地值 &quot;PECHY&quot;）的 XPath路径
/html/body/div[13]/div[2]/div/div[4]/div/div[1]/div[1]/table/tbody/tr[6]/td[@id=&#x27;si_dest&#x27;]
或者更通用的：
//td[@id=&#x27;si_dest&#x27;]
这个XPath会直接定位 id=&quot;si_dest&quot; 的 &lt;td&gt;，不依赖完整路径，适用于结构可能变化的情况。
如果你希望基于 &quot;目的地：&quot; 这个 &lt;th&gt; 动态查找其对应的 &lt;td&gt;，可以使用：
//th[contains(text(),&#x27;目的地：&#x27;)]/following-sibling::td[1]
这个XPath会先找到 &quot;目的地：&quot; 的 &lt;th&gt;，然后选择它的下一个 &lt;td&gt;，即 &quot;PECHY&quot;。
```

![](img/dc2709d6ffbe4f82837c2599b02e07df.png)

修改流程

![](img/e5dd0eda00827f8fd4c48eeb90a4b974.png)

---

# 五、客户反馈与测试记录

![](img/861eedd2b4dd33f01448e0888e5ef416.png)

项目过程多次测试与客户沟通，典型反馈包括：

+   “船名搜索不全，需要补全关键词”

+   “导出文件无数据时应跳过”

+   “Excel里只有一个sheet需要兼容”

最终优化后，客户测试通过，成功上线。

![](img/b75343c97ee403a7d8fea5bca2140ce0.png)

# 六、技术方面经验总结和分享

下面分享一些具体这个项目中遇到的问题以及实际解决方法。

## 元素捕获偏移

> 这个有点坑，周五晚上排查了两小时无果，后面又弄了一小时。问题在于没有安装流程来排查，直接影刀帮助中心查找相关教程，逐个排查即可。

现象

![](img/44fdc543cfe688cc3ec57a30bb474c30.png)

然后尝试了其他浏览器，也是这种情况

初步判断系统设置的问题

影刀帮助中心查找类似问题

https://www.yingdao.com/yddoc/rpa/710836109175132160?

![](img/f249a4f66174539468aee665cc72e332.png)

尝试原因四的解决办法，解决

![](img/67c0524236224e20dfefbadac59ce445.png)

## 字体

![](img/ed774fefbfa3fae269039e4c900875fa.png)

![](img/b09ac7c23abfcf2d34f91b64f61a125b.png)

![](img/02e127a96acf31c827a5a8aa944e7559.png)

![](img/013342aa80c6dda7706d7ddeb184750c.png)

## 关闭win窗口

![](img/0d0882dc34da6ce78b78cb226bcf6a56.png)

![](img/cfd503ab4a295b8db4b63291cbdbf70c.png)

### 通配符

#### 一、通配符（Wildcard）

+   **定义**： 通配符通常用于文件匹配或简单字符串匹配，常见于操作系统（如 Linux、Windows）。

+   **常见符号**：

+   *：表示任意多个字符（包括零个）。

+   ?：表示任意单个字符。

+   **举例**：

+   *写邮件* 能匹配所有包含「写邮件」的字符串，例如：

+   今天我要写邮件给他

+   写邮件的格式

+   怎么写邮件

+   **用途**： 通常用于简单匹配，例如文件名过滤、简单的文本搜索。

#### 二、正则表达式（Regular Expression）

+   **定义**： 正则表达式是一种功能更强大、更灵活的文本匹配工具，广泛用于字符串匹配、查找、替换等场景。

+   **常用符号**：

+   .*：匹配任意多个任意字符（包括零个）。

+   .+：匹配任意多个任意字符（至少一个）。

+   .?：匹配任意单个字符或无字符（即字符可选）。

+   ^：匹配字符串的开始。

+   $：匹配字符串的结尾。

+   [abc]：匹配a、b或c中的一个。

+   \d：匹配数字，\w匹配字母、数字、下划线。

+   **举例**：

+   .*写邮件.* 表示匹配包含「写邮件」的任意字符串。

+   ^写邮件.* 表示匹配以「写邮件」开头的字符串。

+   **用途**： 常用于复杂的数据验证、数据提取、文本替换、搜索引擎查询等。

#### 三、通配符和正则表达式的关系

+   通配符可以理解为正则表达式的**极简化版本**。

+   通配符适合简单场景，正则表达式功能更强大，适合复杂、灵活的文本处理场景。

+   大部分通配符可以转换为正则表达式（如通配符*对应正则.*），但反之不一定成立，正则表达式比通配符能力更强。

#### 举个对比的例子：

#### 总结：

+   **通配符**：简单易懂，适合初级匹配需求。

+   **正则表达式**：功能强大灵活，适合更复杂的文本处理。

## 调用python模块处理复杂数据

需要格式化数据

```
[&#x27;Xingang&#x27;, &#x27;27 Jan 2025\n\n09:00\n\nArrived&#x27;, &#x27;10 Feb 2025\n\n17:00\n\nBerthed&#x27;, &#x27;16 Feb 2025\n\n16:42\n\nDeparted&#x27;, &#x27;19 Feb 2025\n\n06:42\n\nArrived&#x27;, &#x27;28 Mar 2025\n\n13:52\n\nEst. Arrival&#x27;, &#x27;Zarate&#x27;, &#x27;2 Apr 2025\n\n22:18\n\nEst. Arrival&#x27;, &#x27;3 Apr 2025\n\n10:18\n\nEst. Berth&#x27;, &#x27;5 Apr 2025\n\n10:18\n\nEst. Departure&#x27;]
```

```
[&#x27;Taicang&#x27;, &#x27;Santos&#x27;]
```

为

```
[&#x27;Xingang&#x27;, &#x27;5 Mar 2025\n\n00:00\n\nEst. Arrival&#x27;, &#x27;10 Mar 2025\n\n00:00\n\nEst. Berth&#x27;, &#x27;13 Mar 2025\n\n12:00\n\nEst. Departure&#x27;, &#x27;Callao&#x27;, &#x27;16 Apr 2025\n\n09:17\n\nEst. Arrival&#x27;, &#x27;26 Apr 2025\n\n09:17\n\nEst. Berth&#x27;, &#x27;1 May 2025\n\n09:17\n\nEst. Departure&#x27;]
```

这里涉及到两个列表的联合处理以及一系列操作，比较复杂，故考虑使用python来处理

先在pycharm中来编写函数并测试，这里可借助AI快速生成代码

![](img/cbd502c675e108f253f202396fdb864c.png)

> 不使用影刀相关包，可直接清空模板代码

在pycharm中调试没问题，则直接复制函数到这里

![](img/4487fdb3853b6db791bf8de65daaee24.png)

代码

```
**def**** sp**lit_po**rt**s(raw_data**, **midd**le**_**por**ts):**
   ** **&quot;&quot;&quot;****
  **  拆分原始数据**列表，**将数据拆分为二维列表：**
 **    ** - 若**数据只有首港和末**港（共8个**元素），**则分别提取首****港和末**港（各3**个事**件**）
 **     - 若**数据包含中间**港口，则**数据**格**式为：**
   **    **    ** 首**港 (1个名称 + 3**个事****件)**** +**
   **    **     中间港口 (**每个****1个**事件，名称由middle_p**or**ts提供**) +
**            **末港**** (****1个**名称 +** 3个事**件)

**    参数****:
 **    **   **raw_data: 原**始数**据**列表，**每个元素为一行文本
 **  **    ** middl****e_p****ort**s: 中间港**口名**称列表

    返**回:**
   **  ** **  r**esul**t_li**st: **拆分后的二维****列表，**每个子列**表第**一**个元素**为港口名称，
 **  ** **   **        **      **后续元素**为对应的事件**信**息
  ** ** &quot;&quot;**&quot;**
   ** #** 过滤****掉空字**符串
 **   **clean**ed**_data = **[li**ne for** l**ine **in raw****_da**ta i**f lin**e.st**rip**()]

 **  ** result_**list **= []

    # 情况1：只有首港和末港（共8个元素）
    if len(cleaned_data) == 8:
        first_port = cleaned_data[0]
        first_events = cleaned_data[1:4]
        result_list.append([first_port] + first_events)

        last_port = cleaned_data[4]
        last_events = cleaned_data[5:8]
        result_list.append([last_port] + last_events)

    # 情况2：包含中间港口
    # 数据格式要求：总元素数 = 8 + len(middle_ports)
    elif len(cleaned_data) == len(middle_ports) + 8:
        idx = 0
        first_port = cleaned_data[idx]
        first_events = cleaned_data[idx + 1: idx + 4]
        result_list.append([first_port] + first_events)
        idx += 4

        for port_name in middle_ports:
            event = cleaned_data[idx]
            result_list.append([port_name, event])
            idx += 1

        last_port = cleaned_data[idx]
        last_events = cleaned_data[idx + 1: idx + 4]
        result_list.append([last_port] + last_events)
        idx += 4
    else:
        print(&quot;数据格式不匹配！&quot;)

    return result_list

def process_event(event_str):
    &quot;&quot;&quot;
    对单个事件字符串进行处理：
      - 按换行符分割，得到日期、时间和事件描述
      - 去掉时间中的冒号
      - 将日期中的月份转换为大写（假设格式为 &quot;DD Mon YYYY&quot;）
      - 根据事件描述确定前缀：
          Arrived/Est. Arrival → ETA
          Berthed/Est. Berth   → ETB
          Departed/Est. Departure → ETD

    返回格式为：&quot;&lt;prefix&gt; &lt;time_without_colon&gt; &lt;day&gt; &lt;MONTH&gt; &lt;year&gt;&quot;
    &quot;&quot;&quot;
    parts = event_str.split(&quot;\n\n&quot;)
    if len(parts) &lt; 3:
        return &quot;&quot;
    date_str, time_str, event_desc = parts[0], parts[1], parts[2]

    # 去掉时间中的冒号
    time_no_colon = time_str.replace(&quot;:&quot;, &quot;&quot;)

    # 将日期中的月份转换为大写（假设格式为 &quot;DD Mon YYYY&quot;）
    date_parts = date_str.split()
    if len(date_parts) &gt;= 3:
        day = date_parts[0]
        mon = date_parts[1].upper()
        year = date_parts[2]
        formatted_date = f&quot;{day} {mon} {year}&quot;
    else:
        formatted_date = date_str

    # 根据事件描述确定前缀（全部转为小写后匹配）
    event_desc_lower = event_desc.lower()
    if &quot;arrived&quot; in event_desc_lower or &quot;est. arrival&quot; in event_desc_lower:
        prefix = &quot;ETA&quot;
    elif &quot;berthed&quot; in event_desc_lower or &quot;est. berth&quot; in event_desc_lower:
        prefix = &quot;ETB&quot;
    elif &quot;departed&quot; in event_desc_lower or &quot;est. departure&quot; in event_desc_lower:
        prefix = &quot;ETD&quot;
    else:
        prefix = &quot;&quot;

    return f&quot;{prefix} {time_no_colon} {formatted_date}&quot;

def format_ports(result_list):
    &quot;&quot;&quot;
    对split_ports函数返回的二维列表进行进一步处理。
    对于每个内层列表（格式：[港口名称, 事件1, 事件2, ...]），
    将事件字符串转换为指定格式，并以逗号分隔，
    最终输出格式为二维列表，每个子列表包含:
        [港口名称, &quot;&lt;事件1&gt;,&lt;事件2&gt;,&lt;事件3&gt;&quot;]

    例如：
      输入：[&#x27;Xingang&#x27;, &#x27;27 Jan 2025\n\n09:00\n\nArrived&#x27;, ...]
      输出： [&quot;Xingang&quot;, &quot;ETA 0900 27 JAN 2025,ETB 1700 10 FEB 2025,ETD 1642 16 FEB 2025&quot;]
    &quot;&quot;&quot;
    formatted_list = []
    for port_data in result_list:
        port_name = port_data[0]
        formatted_events = [process_event(event_str) for event_str in port_data[1:]]
        formatted_str = &quot;,&quot;.join(formatted_events)
        formatted_list.append([port_name, formatted_str])
    return formatted_list

def process_data(raw_data, middle_ports):
    &quot;&quot;&quot;
    新建函数 process_data 接受两个入参：raw_data和middle_ports，
    调用 split_ports 和 format_ports，将原始数据处理为最终的二维列表格式，
    每个子列表格式为 [港口名称, &quot;格式化后的事件字符串&quot;]。
    &quot;&quot;&quot;
    # 根据原始数据的实际内容判断是否存在中间港口
    # 过滤空字符串后判断长度
    cleaned = [line for line in raw_data if line.strip()]
    if len(cleaned) == 8:
        result = split_ports(raw_data, [])
    else:
        result = split_ports(raw_data, middle_ports)
    return format_ports(result)

def transpose_matrix(matrix):
    &quot;&quot;&quot;
    对二维列表（矩阵）进行转置，并返回转置后的矩阵。

    参数:
    matrix (list of list): 输入的二维列表

    返回:
    list of list: 转置后的矩阵
    &quot;&quot;&quot;
    if not matrix or not matrix[0]:  # 处理空矩阵情况
        return []

    return list(map(list, zip(*matrix)))

def flatten_matrix(matrix):
    &quot;&quot;&quot;
    将二维列表转换为一维列表，以 &#x27;港口名, 时间信息, 港口名, 时间信息...&#x27; 的方式排列。

    参数:
    matrix (list of list): 输入的二维列表，每一行以[港口名, 时间信息1, 时间信息2, ...]的格式存储

    返回:
    list: 展平后的一维列表
    &quot;&quot;&quot;
    flattened_list = []
    for row in matrix:
        port_name = row[0]  # 提取港口名
        times = row[1:]  # 提取时间信息
        for time in times:
            flattened_list.append(port_name)  # 先添加港口名
            flattened_list.append(time)  # 再添加时间信息

    return flattened_list

def main():
    # 示例数据1：只有首港和末港
    raw_data1 = [
        &#x27;Xingang&#x27;,
        &#x27;5 Mar 2025\n\n00:00\n\nEst. Arrival&#x27;,
        &#x27;10 Mar 2025\n\n00:00\n\nEst. Berth&#x27;,
        &#x27;13 Mar 2025\n\n12:00\n\nEst. Departure&#x27;,
        &#x27;Callao&#x27;,
        &#x27;16 Apr 2025\n\n09:17\n\nEst. Arrival&#x27;,
        &#x27;26 Apr 2025\n\n09:17\n\nEst. Berth&#x27;,
        &#x27;1 May 2025\n\n09:17\n\nEst. Departure&#x27;
    ]

    # 示例数据2：包含中间港口
    raw_data2 = [
        &#x27;Xingang&#x27;,
        &#x27;27 Jan 2025\n\n09:00\n\nArrived&#x27;,
        &#x27;10 Feb 2025\n\n17:00\n\nBerthed&#x27;,
        &#x27;16 Feb 2025\n\n16:42\n\nDeparted&#x27;,
        # 中间港口对应的事件（顺序与middle_ports一一对应）
        &#x27;19 Feb 2025\n\n06:42\n\nArrived&#x27;,
        &#x27;28 Mar 2025\n\n13:52\n\nEst. Arrival&#x27;,
        &#x27;Zarate&#x27;,
        &#x27;2 Apr 2025\n\n22:18\n\nEst. Arrival&#x27;,
        &#x27;3 Apr 2025\n\n10:18\n\nEst. Berth&#x27;,
        &#x27;5 Apr 2025\n\n10:18\n\nEst. Departure&#x27;
    ]

    middle_ports = [&#x27;Taicang&#x27;, &#x27;Santos&#x27;]

    # 此处示例使用 raw_data2
    result = process_data(raw_data2, middle_ports)

    print(&quot;最终处理结果（二维列表）:&quot;)
    for item in result:
        print(item)

# if __name__ == &#x27;__main__&#x27;:
#     main()

```

影刀可视化流程总调用函数

![](img/01e93d677a824c00471d5dc30d60c57b.png)

![](img/261c637fe24c3d84e53e1c9d83906df5.png)

最后可以调试模式或者打印看一下结果即可

## 网页元素捕获

框住的文本元素没法和其他内容同时匹配

![](img/2482308fc4a0cee3f1fbd1bceb8c7621.png)

分别提取，然后拼接数据

![](img/5f722042947c02083de96c523ce84849.png)

代码

```
# 示例数据
raw_data1 = [
    &#x27;Xingang&#x27;,
    &#x27;5 Mar 2025\n\n00:00\n\nEst. Arrival&#x27;,
    &#x27;10 Mar 2025\n\n00:00\n\nEst. Berth&#x27;,
    &#x27;13 Mar 2025\n\n12:00\n\nEst. Departure&#x27;,
    &#x27;Callao&#x27;,
    &#x27;16 Apr 2025\n\n09:17\n\nEst. Arrival&#x27;,
    &#x27;26 Apr 2025\n\n09:17\n\nEst. Berth&#x27;,
    &#x27;1 May 2025\n\n09:17\n\nEst. Departure&#x27;
]

raw_data2 = [
    &#x27;Xingang&#x27;,
    &#x27;27 Jan 2025\n\n09:00\n\nArrived&#x27;,
    &#x27;10 Feb 2025\n\n17:00\n\nBerthed&#x27;,
    &#x27;16 Feb 2025\n\n16:42\n\nDeparted&#x27;,
    # 中间港口对应的事件（顺序与【中间港口名列表】一一对应）
    &#x27;19 Feb 2025\n\n06:42\n\nArrived&#x27;,
    &#x27;28 Mar 2025\n\n13:52\n\nEst. Arrival&#x27;,
    &#x27;Zarate&#x27;,
    &#x27;2 Apr 2025\n\n22:18\n\nEst. Arrival&#x27;,
    &#x27;3 Apr 2025\n\n10:18\n\nEst. Berth&#x27;,
    &#x27;5 Apr 2025\n\n10:18\n\nEst. Departure&#x27;
]

中间港口名列表 = [&#x27;Taicang&#x27;, &#x27;Santos&#x27;]

# 选择使用哪份数据
raw_data = raw_data2  # 可切换为 raw_data1

# 过滤掉空字符串（如果有）
cleaned_data = [line for line in raw_data if line.strip()]

result_list = []

# 情况1：只有首港和末港（共 8 个元素）
if len(cleaned_data) == 8:
    # 处理首港（1 个名称 + 3 个事件）
    first_port = cleaned_data[0]
    first_events = cleaned_data[1:4]
    result_list.append([first_port] + first_events)

    # 处理末港（1 个名称 + 3 个事件）
    last_port = cleaned_data[4]
    last_events = cleaned_data[5:8]
    result_list.append([last_port] + last_events)

# 情况2：包含中间港口
# 根据公式：总元素数 = 8 + 中间港口数
elif len(cleaned_data) == len(中间港口名列表) + 8:
    idx = 0
    # 处理首港（1 个名称 + 3 个事件）
    first_port = cleaned_data[idx]
    first_events = cleaned_data[idx + 1: idx + 4]
    result_list.append([first_port] + first_events)
    idx += 4

    # 处理中间港口：名称由中间港口名列表提供，每个港口只有 1 个事件
    for port_name in 中间港口名列表:
        event = cleaned_data[idx]
        result_list.append([port_name, event])
        idx += 1

    # 处理末港（1 个名称 + 3 个事件）
    last_port = cleaned_data[idx]
    last_events = cleaned_data[idx + 1: idx + 4]
    result_list.append([last_port] + last_events)
    idx += 4

else:
    print(&quot;数据格式不匹配！&quot;)

print(result_list)
```

## 文本拆分

这里拆分注意，还是要理解代码，确定所有情况

![](img/8f1f363a4d13ae41cd3cfc837f9e49e6.png)

这里特殊情况下

```
&#x27;XINGANG*L10 TERMINAL    ATA 1119LT 21 FEB,  ATB 1733LT 22 FEB,2025 *ETD 28 FEB&#x27;
```

就无法正确拆分，得用更多空格来拆分

![](img/2a2088a353916ab607fa8ab275ce85bd.png)

代码

```
# region 列表拆分代码
# import re
#
# # 假设这是给定的原始列表
# splited_list = [
#     &#x27;XINGANG*L10 TERMINAL    ATA 1119LT 21 FEB,  ATB 1733LT 22 FEB,2025 *ETD 28 FEB&#x27;,
#     &#x27;        MANZANILLO                                                ETA RVTG&#x27;,
#     &#x27;        SANDINO/CORINTO in OO                          ETA RVTG&#x27;,
#     &#x27;        CALDERA                                                        ETA RVTG&#x27;,
#     &#x27;XINGANG*L10 TERMINAL    ATA 1119LT 21 FEB,  ATB 1733LT 22 FEB,2025 *ETD 28 FEB&#x27;
# ]
#
# # 定义一个函数来拆分每一项内容
# def split_content(item):
#     # 去除首尾空白
#     item = item.strip()
#     # 使用正则表达式来按两个或更多连续空格或制表符拆分
#     parts = re.split(r&#x27;[ \t]{3,}&#x27;, item)  # 3个或更多连续空格，或者Tab符
#     return parts
#
# # 使用列表推导式拆分每一项并直接覆盖到splited_list变量
# splited_list = [split_content(item) for item in splited_list]
#
# # 打印最终的二维列表
# print(splited_list)
# endregion
```

# 七、最终交付和后续跟进

![](img/7c692df3ccf31242589ad9e05b7ab7c9.png)

项目最终结算920元，客户满意，表示后续还有可能合作，也希望我能长期维护工具。代码已发给客户，并承诺后期支持调试服务。

关于发版本和迁移的具体方案，可参考我整理的这篇文档哦

[影刀应用迁移教程](https://avlbylannnh.feishu.cn/docx/FtESdpqUkoWGHaxXIplcSYsjnbc?from=from_copylink)

![](img/926e9276f3a7bd963fcb2ffb26c9b039.png)

---

# 八、工作时间线

这里简单列了一下我做一单的时间和内容，供有需要的朋友参考。第一单还是本着学东西的想法去的，时间花费还是不少的。

### 20250227

时长：2h

概述：晚上群里接单的，看需求和请教群友

### 20250228

时长：7h

概述：下午需求梳理和理解2h,和客户沟通1h，代码编写4h

### 20250301

时长：8h

概述：下午需求梳理和理解2h,和客户沟通1h，代码编写5h

### 20250302

时长：6h

概述：下午需求梳理和理解1h, 代码编写5h

### 20250303

时长：0h

概述：客户测试RPA问题

### 20250304

时长：4h

概述：测试问题反馈相关, 代码编写

### 20250311-20250314

时长：3h + 5h

概述：客户提出新需求，周二到周四沟通达成和代码初步编写3h，周五远程调试测试5h

### 20250317-20250323

时长：5.5h

概述：客户提出新需求，周二到周四沟通0.5h，周五远程调试测试5h

---

# 九、小结

这次RPA商单让我收获很多：

+   **项目协作能力提升**：中间不断沟通，逐步明确需求。

+   **流程拆解与逻辑能力提升**：复杂业务拆成可执行逻辑。

+   **代码能力实战巩固**：Python处理字符串格式、Excel批量操作、xpath定位等。

特别感谢闯哥、茉莉、爽姐等的建议指导，帮我顺利走过这段旅程。

这是我第一个落地的RPA商单，虽然金额不高，但对我意义重大：

> “第一次真正靠技能接了实战项目，赚到了属于自己的第一桶金！”

我也会继续研究RPA、AI编程等方向，争取早日打造自己的自动化工具产品线~

---

# 十、关于Rovy

+   持续学习者，曾几个月内把考研英语从70分突破到90分

+   人工智能方向研三在读（已拿国企offer），熟悉AI工具的底层原理和使用

+   RPA+Agent应用实践的开发者，影刀高级认证已拿（两周速通）

+   擅长：RPA + Agent

+   目前研究方向：RPA + Agent + Cursor

+   目标：持续积累作品与案例，做一个有实战能力的RPA开发者！

欢迎有兴趣的小伙伴多多链接交流哦~

![](img/b7a0eea7af7cf9de00f47e6b3154f303.png)