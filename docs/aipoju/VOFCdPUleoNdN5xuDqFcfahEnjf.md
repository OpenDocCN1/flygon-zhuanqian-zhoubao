# n8n调用本地ComfyUI文生图工作流复盘

> 来源：[https://a1feq6r55c4.feishu.cn/docx/VOFCdPUleoNdN5xuDqFcfahEnjf](https://a1feq6r55c4.feishu.cn/docx/VOFCdPUleoNdN5xuDqFcfahEnjf)

大家好，我是笑鹏，AI智能体、AI编程加强营训练中全勤的新手破局行动家。

近期在实操AI智能体加强版行动营中小石学长分享的n8n调用本地ComfyUI的文生图工作流，新手第一次接触ComfyUI遇到了一些卡点，结合手册和搜集的一些教程解决并跑通了整个生图流程，整理这篇文档记录下实操调试过程及遇到的问题，供新手入门参考。

# 工作流总览

工作流的通过表单输入需要生成的图片描述，经风格提示词生成节点生成指定结构的提示词后，调用ComfyUI工作流生成图片，等待图片生成完成后下载保存到本地。

![](img/b516e6f216ab09993c94b6d610e88e0b.png)

# 前置条件

## 2.1 前置工作流

通过AI生成指定格式的提示词，或者设置输入表单传递指定格式的提示词等。请先结合《AI智能体加强营手册》或自行搭建前置的提示词生成工作流，作为ComfyUI的文生图工作流输入。

![](img/8265dfae7b799e133690d608e0d34a4d.png)

指定格式的提示词数据结构如下：

```
{  
    &quot;image_name_zh&quot;: &quot;&lt;图片名称（中文）&gt;&quot;,  
    &quot;image_name_en&quot;: &quot;&lt;Image Name (English)&gt;&quot;,  
    &quot;prompt_zh&quot;: &quot;&lt;生成提示词（中文）&gt;&quot;,  
    &quot;prompt_en&quot;: &quot;&lt;Prompt for Generation (English)&gt;&quot;,  
    &quot;image_width&quot;: &quot;&lt;Image Width (px)&gt;&quot;,  
    &quot;image_height&quot;: &quot;&lt;Image Height (px)&gt;&quot;  
}
```

指定格式的提示词示例：

![](img/f131b4c18e88d20671f1ff1e6042a45a.png)

## 2.2 硬件环境确认

ComfyUI调用模型生图需要具备本地有独立显卡(显存>=8GB)

查看电脑显卡方式，右键单击此电脑，点击属性查看系统信息。

![](img/f7ec05c2545373c65629de16411a53c3.png)

![](img/269de62963560d7da323a96ebd2ff9e2.png)

如果不满足硬件环境要求，可考虑AutoDL(https://www.autodl.com/home)云端部署之类的。

# ComfyUI相关资源获取

## 3.1 B站教程

[【](https://www.bilibili.com/video/BV1Ew411776J/?spm_id_from=333.1387.homepage.video_card.click&vd_source=d5d70215ee84ec5c750805d887a4fa1b)AI绘画】ComfyUI整合包发布！解压即用 一键启动 工作流版界面 超多节点 ☆更新 ☆汉化 秋叶整合包

【2025最全面FLUX-ComfyUI教程】

## 3.2 秋叶版ComfyUI安装

ComfyUI的更新比较频繁，小白安装比较困难，推荐使用秋叶大佬提供的安装包。

**【下载链接】**

网盘：https://pan.quark.cn/s/64b808baa960

解压密码：bilibili-秋葉aaaki

**【安装参考】**

[ComfyUI【基础篇】：小白都可以学会](https://blog.csdn.net/WANGJUNAIJIAO/article/details/146906979)的ComfyUI安装教程（秋叶版安装包）

## 3.3 案例所需要的模型下载

### 3.3.1 必要的模型

### 3.3.2 更多模型

1.  超全 Stable Diffusion 常用模型推荐（含网盘下载链接）

https://zhuanlan.zhihu.com/p/28932301846

1.  **FLUX.1-Krea-dev模型介**绍：号称ComfyUI最强免费文生图模型

https://zhuanlan.zhihu.com/p/1953055280737816948

1.  FLUX.1-Krea-dev模型

下载路径：https://pan.baidu.com/s/1cM5_MG0f5ZA6_x15LQ_wdg?pwd=ym5b

安装路径：\ComfyUI-aki-v1.4\models\unet

### 3.3.3 常用的模型下载网站

1.  **国内LiblibAI**

https://www.liblib.art/

1.  **国外C站**

https://civitai.com (需要科学上网)

1.  **国外Huggingface**

https://huggingface.co/(需要科学上网)

# ComfyUI的出图工作流

## 4.1 启动ComfyUI

在安装完秋叶版ComfyUI安装包后，启动绘世软件，点击一键启动

![](img/dd2142107b115d2318635cc565d60c1b.png)

ComfyUI服务启动完成有以下红框中的提示

![](img/d0bfa7744d471ee79447149f42f09362.png)

如果一键启动后没有自动在浏览器中打开，需要自行在浏览器中访问：http://127.0.0.1:8188

![](img/796fbf3fc95ea49d5c4131567fbae6fe.png)

## 4.2 导入工作流

在操作界面上右键→Workflow Image→Import→导入下方的工作流json文件

![](img/9132a14b3f3f793ff1ca046d87895d12.png)

![](img/f42940bdedb7b1f3bfc42febb83c1f9b.png)

[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Q5klbJDx6oEIrTxuDkrcp9NbnTg)

导入工作流后的页面如下。

确认工作流所需的各个模型是否正常加载，如果未正常加载需要检查是否将模型下载放到对应的模型目录下。

![](img/df4a0b6f9eb82d8825bd5b346e65fbd8.png)

## 4.3 工作流运行测试

把CLIP文本编码中的提示词替换成想要测试的英文提示词，点运行，测试能否正常跑通ComfyUI的文生图工作流

```
National Geographic editorial photo of rare female mermaid peacefully sleeping in the pond.
```

能跑通了可看到类似下图的图像输出就成功了

![](img/8f4b2303f282d3e3f76fea2e3d17f159.png)

记得把CLIP文本编码中的提示词改回示例的模板表达式，以便在n8n工作流中调用

```
{{ $(&#x27;风格图片提示词生成&#x27;).item.json.output.prompt_en }}
```

# n8n调用ComfyUI出图工作流

## 5.1 开放ComfyUI远程连接

通过秋叶安装包安装的本地Comfyui，需要先在高级设置里面开放远程连接，以便在本地docker里面部署的n8n工作流里连接ComfyUI。

![](img/3b15e35b527db220618862661a382953.png)

## 5.2 加载ComfyUI工作流节点（Edit Fields（set））

此节点用于把的ComfyUI工作流当成一个对象导入到n8n工作流中，然后再去对具体的内容设值，以本地http请求的方式发送任务。

![](img/ab1ab4501ef8f7b6570d876e8b4a7002.png)

以上示例图中，如果不涉及到多个模型的选择，把“风格图片提示词生成”节点直连到“加载ComfyUI工作流”节点即可。

添加filed workflow，类型为Object

![](img/3b705c616a2f457facbe2c8823774011.png)

将ComfyUI的工作流填入

![](img/492ff59b8f7b631d3c0f74750e3a7788.png)

[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VMw3bVjiTo2li9x1ExQczMNkn5M)

ComfyUI的工作流导出方式如下，导出后下载为json文件保存到本地。

![](img/369ddf6c5f27fe95c91af63364318c03.png)

## 5.3 发送任务节点(HTTP Request)

此节点的作用是通过http请求向 http://host.docker.internal:8188/prompt 这个url发送任务，前提是需要先启动本地的ComfyUI服务

![](img/2b55be0ac47b3786506a39966da950bd.png)

参照下图设置Method、Send Body、Body Content Type和Body Parameters等

![](img/4c9967d0dd61af60ab53151ab407b663.png)

## 5.4 等待节点(Wait)

此节点的作用是等待ComfyUI调用大模型生图

![](img/7f164151c719d6646a1184e3ffe84389.png)

生图的速度取决于硬件配置，可在试运行ComfyUI工作流时观察控制台中打印的运行时间是多少，根据这个时间设置一个合适的值，比如截图的这次生图花了60s

![](img/cae4f449e2a359c59365d17813ca2210.png)

生图的等待时间不用设置过长，我这里设置30s大部分时候够用了，后边会再增加一个判断节点评估是否需要延长等待

![](img/96c8675a3b6432b66aec9f1903d791b9.png)

## 5.5 查询任务节点(HTTP Request)

此节点的作用是查询ComfyUI按照提示词生成的图片

![](img/599e0d2fcde7a9867fca40bd6c7596ec.png)

查询任务的URL：http://host.docker.internal:8188/history/{{ $('发送任务').item.json.prompt_id }}

![](img/56912cf41fdaacbb9e5f7859cff31f2c.png)

## 5.6 判断节点(if)

此节点的作用是查询ComfyUI是否完成了图片的生成，用于决定往下下载图像还是继续等待生图完成

![](img/d3ed544c15cb589b636bfbe14b08db18.png)

查询的对象是：{{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

判断的条件是该对象返回的值是否非空，如果非空说明图片生成完成了

![](img/cacfb2597aad9ab5ff2231e21db61c57.png)

如果返回的值是空的，说明图片还没生成完成，需要继续等待，这里可以设置一个短一些时间，比如3s或5s之类的，不必过长，一轮等待不到还会接着等待，比如截图这里等待了7轮

![](img/8e2990aa82971b55d1d569d4670ea891.png)

## 5.7 下载图像(HTTP Request)

此节点在获取到ComfyUI生成的图片后获取下载图像的url

![](img/f07ff806c532efa1085701f4d17320dd.png)

下载图像的url是这样：http://host.docker.internal:8188/view?filename={{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

![](img/03ba90462b8914b6409304f8e6c071b2.png)

## 5.8 保存到本地节点(Read/Write Files from Disk)

此处将获取到的图像url中的照片下载保存到本地磁盘

我这里的下载路径设置如下：

```
/data/files/Test/ComfyUIPicturesDownload/ {{ $(&#x27;图片要求提交&#x27;).item.json[&#x27;平台/模型&#x27;] }}_{{ $(&#x27;风格图片提示词生成&#x27;).item.json.output.image_name_zh.slice(0,10) }}{{ $now.toFormat(&#x27;yyyyMMddHHmmssSSS&#x27;) }}.png
```

建议增加toFormat('yyyyMMddHHmmssSSS')参数，防止重名的图片覆盖了之前生成的图片。

![](img/bc6a36ffb0195f4fa3e68eb68a8cd655.png)

![](img/e4edf072ca6836610b49e4e312c8826a.png)

## 5.9 输出测试

启动n8n工作流，输入想要的图片描述，等待调用ComfyUI工作流文生图后保存到本地

```
一条迷人的美人鱼在美丽的湖边休息
```

![](img/85ec15019024f894b492a06de181cbc6.png)

![](img/00de7353ccec94062009eaff134ff105.png)

# n8n的ComfyUI社区节点使用

比较推荐上边的带判断等待的工作流，当然n8n也提供了ComfyUI的社区节点，配置起来比较简单一些。

## 6.1 n8n-nodes-comfyui社区节点安装

在n8n设置里搜索安装n8n-nodes-comfyui社区节点

![](img/2650cd4f78c7905e165d58a1d7e2dda3.png)

安装成功后可搜索到ComfyUI节点并调用

![](img/049282514fbe6e94f3f941d905b79d06.png)

## 6.2 开放ComfyUI远程连接

通过秋叶安装包安装的本地Comfyui，需要先在高级设置里面开放远程连接，以便在本地docker里面部署的n8n工作流里连接ComfyUI。

![](img/0e11ebf3be9ccb65b7f6e3a3308b400e.png)

## 6.3 ComfyUI节点配置

n8n是部署在本地Docker里面的，在这里把API URL 改成：http://host.docker.internal:8188

![](img/92ad95739733d17a3e476e9fefc212f9.png)

导入ComfyUI的文生图工作流

![](img/65b3e981c5b57cca489cdf72ac9ecad4.png)

[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/G9D9bJqduoc7ZoxNJyTc70s1nSh)

![](img/dcd3fc913fac8ecaeb02c6818a4701c6.png)

Output Format选择PNG可以导出比较无损的图片，需要内存小一点的图片可以选择JPEG

## 6.4 节点测试

启动ComfyUI服务后，执行n8n工作流，输入目标图片描述后，等待ComfyUI节点生成图片

```
一条迷人的美人鱼在美丽的湖边休息
```

在输出处能预览到图片即为运行成功，如需保存到本地调用上一章节中的保存到本地节点即可。

![](img/a13e4d52424f9d3bf27d1f53d4602e9c.png)

# ComfyUI试用问题排查及经验总结

## 7.1 ComfyUI报内存崩溃问题排查

最开始在ComfyUI的Unet模型中调用的是号称ComfyUI最强免费文生图模型的FLUX.1-Krea-dev，占用了22GB。

配置完工作流试运行时，ComfyUI服务运行一半提示重新连接中，查看控制台发现报了程序崩溃

![](img/0ddc81f35c90194f3c5b7a0aa4337a37.png)

将报错日志交给腾讯元宝分析，提示需要修复虚拟内存配置，优化ComfyUI内存使用

![](img/b5cafbc9d7a6c359e766feefb79b84b4.png)

于是将虚拟内存调整为初始16GB，最大32GB

![](img/7e55126eb43c5f9c2377a5caabe4f451.png)

试运行仍报错。点击右上角的生成诊断包，将完成的运行日志下载下来。

![](img/69931a034923c598dd7f85434b291508.png)

![](img/da104fb497d861cd5de4b7edf104adde.png)

[Diagnostics-1759910304.log](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/IK3mbvWGaoqmmmxKg8scL60HnKd)

将完整的诊断日志交给AI分析，得到更加精确的问题诊断结果。

![](img/3d6aead3f4ac6f05e7a4b3e9bb90790b.png)

怀疑是FLUX.1-Krea-dev模型损坏，重新下载了一个，仍失败

![](img/f857178816158c020ec0db5861e37bc5.png)

通过B站搜索视频学习FLUX-ComfyUI的教程（https://b23.tv/SXTQwqT），入门了ComfyUI的基础操作，了解了各个模型之间的关系，并得到了一个关键信息：FLUX.1-Krea-dev.safetensors模型在配置不够强大的情况下容易爆显存，新手试用推荐使用体积小一些没那么容易爆显存的flux1-dev-fp8.safetensors模型。

于是试用小一些的flux1-dev-fp8.safetensors模型（16GB），果然跑通了，能够正常跑完工作流并出图。

![](img/38f03d5affbeab456cb02cdcd9c1a789.png)

## 7.2 经验总结

由以上问题排查过程总结一些经验：

1.  接触新的工具先找些教程了解下基础操作，避免盲目操作越改越错；

1.  使用模型前先了解一下模型运行所需要的硬性要求，防止环境不支持耗费大量时间排错；

1.  先复刻再改进，复刻参考的案例中的各个细节设置，把案例跑通了，弄清楚流程是怎么跑起来的，再细调各个参数对流程的运行结果产生什么影响；

1.  遇到不懂的问题报错优先问AI，提供尽可能详细的报错截图、日志文档等，跟随AI指引尝试各修复方案。

# 结语

希望此文档对ComfyUI新手跑通出图流程有所帮助，少走弯路，祝出图顺利🌹