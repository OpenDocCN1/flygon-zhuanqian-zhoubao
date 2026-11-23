# 🌟财会刚需！用智能体X飞书多维表格XRPA，单日识别并记录30000张发票，工作提效60倍

> 来源：[https://svox0dxsvym.feishu.cn/docx/A6jXdqq5Mo71oZxfj6ocCeyNndy](https://svox0dxsvym.feishu.cn/docx/A6jXdqq5Mo71oZxfj6ocCeyNndy)

你好，我是龙哥，RPA教练和AI智能体教练,专注于使用RPA，AI智能体，AI编程等AI技术提效。

最近在接触一些B端客户，深入交流后，发现B端需求更强烈，付费意愿更强，所以就想去了解B端的需求。

了解后发现了财会人员每天核对发票特别辛苦，如果能用AI来识别发票就不用那么辛苦了，而我发现这个我能做，于是萌生了做这套解决方案的的想法。

最**终这套方案我落地了，财会人员只需要把正规发票准备好就行了，然后使用工作流X飞书**多维表格XRPA就能一天识别30000张发票并统计发票明细，以前财会人员核对发票并记录至少需要3分钟，而我这套解决方案只需要3秒，直接提效60倍，省心省时省力，而且准确非常高，而且直接把人从枯燥重复的工作中解放出来了。

> 看完记得文末点赞，你的点赞就是对我的一份认可，感谢！

### 体验地址：

https://www.coze.cn/s/Y7GrH7T1sSM/

### 看效果视频

![](img/b9f8a927b8fb5fa951d5b123ffcde2d4.png)

[发票识别智能体.MP4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/DFEkbR16BovAHZxPERpcAO4YnOh)

这套落地方案氛围3个部分：发票识别插件制作，工作流制作和RPA制作（备选）。

# 发票识别插件制作

我在做这套解决方案时，第一时间就想到去找有没有能识别发票的，结果很遗憾试了很多插件，结果没一个能打的，于是不得不自己来做一个图片识别插件了。

插件制作详细教程：[yyds! 自己造轮子，在Coze平台上开发自己的插件](https://svox0dxsvym.feishu.cn/wiki/VKujwCqNfiC2FMkfS4kc2sZRnCe)

### 效果图

![](img/78a34987be1862beb45b4bae83a8c556.png)

| ### 创建插件 |  |
| --- | --- |
| 像创建工作流一样，点击创建插件 | ![](img/420f65130d7505605fd94392d0f2dd5f.png) |
| 点击新建插件 | ![](img/ddcdbcc586ee83042ffb6dc2818162f3.png) |
| 点击创建工具，进入下一个页面。 | ![](img/8be2096865904d4cd00826502ce3f0ad.png) |
| ### 获取发票识别API |  |
| 发票识别API获取 | API入口： |
|  |  |
| 获取到APIKey和一些代码 | ![](img/9d28b1f32d6d60d28225270be46b01b5.png) |
| 第一步添加依赖包DashScope | ![](img/484cf283d35eee8491d9a9fd70f63952.png) |
| 点击创建工具后，然后点击元数据，这里添加一些字段 | ![](img/b22d5f4872af57506c16498725be8c8d.png) |
| 粘贴上面代码， |  |
| 插件发布之后就可以在工作流中使用了，如果你还要给别人用，那就需要上架到市场，看自己需要。 |  |

###

# 工作流制作

### 工作流全貌

![](img/ed02cb4faa0c2dec27c5ad85b7dc4fc5.png)

| 创建工作流 |  |
| --- | --- |
| 开始节点 | ![](img/8bebdeddd77ec8a26ca408c9b013b5f3.png) |
| 发票插件 | ![](img/3b3e8c6d42a38fe0c19c659cce755b7e.png) |
| 把发票导出来的数据整理成字典格式方便备用 | ![](img/c9a731294d5a5d8bd39400f49ca71e49.png) |
| 预处理插入飞书的数据，因为我们插入飞书多维表格的数据都是键值对的，我这里用代码的方式来处理，简单快捷。 | ![](img/3f446324688de98f410feb4f432906dd.png) |
| 预处理插入飞书的数据，因为我们插入飞书多维表格的数据都是键值对的，我这里用代码的方式来处理，简单快捷。 | 代码复制：[可复制内容](https://svox0dxsvym.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-P0wldVbeHoJHxgxOQ7bcto3onxf) |
| 添加飞书多维表格节点 |  |
| 结束节点 | ![](img/882321e7bcaaa18eefe6fba8eb63832b.png) |
| 测试工作流 |  |
|  | ![](img/3d7200f86d832a19730dbe5c87f78b87.png) |
| 工作流测试完成后，就可以用智能体包装一下 |  |
| 回到创建智能体的页面 |  |
| 创建好智能体后， |  |
| 添加快捷指令 | ![](img/5a29c95153c33b952e679c15ee7c36cb.png) |
| 编辑快捷指令，这里注意哈， | ![](img/9a824de242874c915239046feb00fd29.png) |
| 测试 | 上传一张发票后测试，提示成功，就可以了。 |
| 提交发布即可 | ![](img/67f31e971ac42ccaed5fd028303a1c76.png) |
| 插入成功 | ![](img/dbd3fd65623e685dfec858e952312b98.png) |

# RPA制作

在写RPA的时候，我发现可以直接在RPA中用阿里百炼API来进行发票识别，然后把识别的发票数据上传到飞书多维表格，这种方式更高效，我没必要为了炫技而非要加上智能体。

![](img/07c25c655afaef59b442bee614cbe3f6.png)

这里有2个方案：

少量发票数据，可以直接用手机上传发票，直接上传。

大量的发票，可以直接用RPA批量识别上传到飞书

后续有空可以写一个RPA识别发票教程，更高效。

欢迎一键三连！