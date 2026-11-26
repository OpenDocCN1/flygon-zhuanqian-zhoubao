# n8n联动本地ComfyUI文生图：完整复盘与避坑指南

本文作者：笑鹏，AI智能体和AI编程加强营全勤学员，也是从零起步的破局实践者。接下来分享的是围绕小石学长“n8n调用本地ComfyUI文生图”工作流的实操记录。作为ComfyUI新手，我在实践中遇到了多个卡点，后来查阅手册并整合网络教程，最终把整条出图线路跑通。下面把调试全过程和踩坑点汇总出来，供入门者参考。

# 工作流总览

整体链路如下：先在表单中填写想要生成的图片描述，经过“风格提示词生成”节点把它整理成固定格式，接着触发ComfyUI工作流进行出图，图片出来后自动下载并存入本地。

![](img/b516e6f216ab09993c94b6d610e88e0b.png)

# 前置条件

## 2.1 前置工作流

你需要先准备好能输出特定格式提示词的前置环节，无论是让AI生成规范词条，还是直接在表单中传入标准提示，都可以。建议对照《AI智能体加强营手册》，或者自己搭建一个前置提示词流程，作为ComfyUI文生图的数据输入。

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

指定格式的提示词示例如下：

![](img/f131b4c18e88d20671f1ff1e6042a45a.png)

## 2.2 硬件环境确认

本地运行ComfyUI模型出图，必须配备独立显卡，显存至少8GB。查看方法：在桌面上右键点击“此电脑”，选择“属性”查看系统信息。若本地配置不达标，可以考虑AutoDL（https://www.autodl.com/home）等云端部署方案。

![](img/f7ec05c2545373c65629de16411a53c3.png)

![](img/269de62963560d7da323a96ebd2ff9e2.png)

# ComfyUI相关资源获取

## 3.1 B站教程

【AI绘画】ComfyUI整合包发布！解压即用 一键启动 工作流版界面 超多节点 ☆更新 ☆汉化 秋叶整合包

【2025最全面FLUX-ComfyUI教程】

## 3.2 秋叶版ComfyUI安装

ComfyUI更新频繁，新手手动安装门槛较高，建议直接使用秋叶大佬整合的安装包。

**下载链接**

夸克网盘：https://pan.quark.cn/s/64b808baa960

解压密码：bilibili-秋葉aaaki

**安装参考**

推荐参考这篇《ComfyUI【基础篇】：小白都可以学会》（秋叶版安装包教程）：https://blog.csdn.net/WANGJUNAIJIAO/article/details/146906979

## 3.3 案例所需要的模型下载

### 3.3.1 必要的模型

### 3.3.2 更多模型

1. Stable Diffusion常用模型大集合（附网盘下载地址）

https://zhuanlan.zhihu.com/p/28932301846

2. FLUX.1-Krea-dev模型介绍：被公认为ComfyUI最强免费文生图模型

https://zhuanlan.zhihu.com/p/1953055280737816948

3. FLUX.1-Krea-dev模型文件

下载链接：https://pan.baidu.com/s/1cM5_MG0f5ZA6_x15LQ_wdg?pwd=ym5b

存放目录：\ComfyUI-aki-v1.4\models\unet

### 3.3.3 常用的模型下载网站

1. 国内平台LiblibAI

https://www.liblib.art/

2. 海外C站

https://civitai.com（需要科学上网）

3. 海外Huggingface

https://huggingface.co/（需要科学上网）

# ComfyUI的出图工作流

## 4.1 启动ComfyUI

安装完秋叶版ComfyUI后，启动绘世软件，点击“一键启动”。

![](img/dd2142107b115d2318635cc565d60c1b.png)

服务启动成功后会出现红框提示。

![](img/d0bfa7744d471ee79447149f42f09362.png)

若浏览器未自动弹出，请手动访问：http://127.0.0.1:8188

![](img/796fbf3fc95ea49d5c4131567fbae6fe.png)

## 4.2 导入工作流

在操作页面右键点击，选择Workflow Image → Import，导入提供的工作流json文件。

![](img/9132a14b3f3f793ff1ca046d87895d12.png)

![](img/f42940bdedb7b1f3bfc42febb83c1f9b.png)

工作流文件：[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Q5klbJDx6oEIrTxuDkrcp9NbnTg)

导入后，核对各模型是否正常加载；如有缺失，请检查模型文件是否放在正确目录。

![](img/df4a0b6f9eb82d8825bd5b346e65fbd8.png)

## 4.3 工作流运行测试

将CLIP文本编码里的提示词换成你想测试的英文内容，点击运行，验证ComfyUI文生图流程是否跑通。

```
National Geographic editorial photo of rare female mermaid peacefully sleeping in the pond.
```

看到类似下图的图像输出即为成功。

![](img/8f4b2303f282d3e3f76fea2e3d17f159.png)

测试结束后，记得把CLIP里的提示词改回示例模板表达式，以便后续在n8n中调用。

```
{{ $(&#x27;风格图片提示词生成&#x27;).item.json.output.prompt_en }}
```

# n8n调用ComfyUI出图工作流

## 5.1 开放ComfyUI远程连接

用秋叶安装包搭建的本地ComfyUI，需要先在高级设置里开启远程连接，这样本地Docker里的n8n工作流才能连接ComfyUI。

![](img/3b15e35b527db220618862661a382953.png)

## 5.2 加载ComfyUI工作流节点（Edit Fields（set））

这个节点的作用是把ComfyUI工作流作为对象导入n8n，再对具体内容赋值，通过本地HTTP请求下发任务。

![](img/ab1ab4501ef8f7b6570d876e8b4a7002.png)

如示意图所示，若不涉及多模型切换，可直接将“风格图片提示词生成”节点连到“加载ComfyUI工作流”节点。

添加字段workflow，类型选择Object。

![](img/3b705c616a2f457facbe2c8823774011.png)

把ComfyUI工作流内容填入该字段。

![](img/492ff59b8f7b631d3c0f74750e3a7788.png)

工作流文件：[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VMw3bVjiTo2li9x1ExQczMNkn5M)

工作流的导出方式如下，导出后下载为json文件保存到本地。

![](img/369ddf6c5f27fe95c91af63364318c03.png)

## 5.3 发送任务节点(HTTP Request)

该节点通过HTTP请求向 http://host.docker.internal:8188/prompt 发送生图任务，前提是本地ComfyUI服务已启动。

![](img/2b55be0ac47b3786506a39966da950bd.png)

请按下图配置Method、Send Body、Body Content Type、Body Parameters等参数。

![](img/4c9967d0dd61af60ab53151ab407b663.png)

## 5.4 等待节点(Wait)

该节点用于等待ComfyUI调用大模型完成出图。

![](img/7f164151c719d6646a1184e3ffe84389.png)

出图速度取决于硬件配置，可以参考试运行时控制台打印的耗时来设置等待时长，例如截图中本次出图耗时60秒。

![](img/cae4f449e2a359c59365d17813ca2210.png)

等待时间不宜过长，我设置的是30秒，大部分情况足够。后续会加一个判断节点，评估是否需要延长等待。

![](img/96c8675a3b6432b66aec9f1903d791b9.png)

## 5.5 查询任务节点(HTTP Request)

该节点用于查询ComfyUI按提示词生成的图片结果。

![](img/599e0d2fcde7a9867fca40bd6c7596ec.png)

查询地址：http://host.docker.internal:8188/history/{{ $('发送任务').item.json.prompt_id }}

![](img/56912cf41fdaacbb9e5f7859cff31f2c.png)

## 5.6 判断节点(if)

该节点判断ComfyUI是否完成出图，决定是继续等待还是进入图片下载。

![](img/d3ed544c15cb589b636bfbe14b08db18.png)

检查对象：{{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

判断条件：该对象返回值是否非空。非空说明图片已生成。

![](img/cacfb2597aad9ab5ff2231e21db61c57.png)

若返回为空，说明图片还没生成完毕，需继续等待。此时可设较短等待，如3秒或5秒，无需太长。哪怕一轮未完成，也会继续下一轮，例如截图中共等了7轮。

![](img/8e2990aa82971b55d1d569d4670ea891.png)

## 5.7 下载图像(HTTP Request)

拿到ComfyUI生成的图片后，通过本节点获取图像下载链接。

![](img/f07ff806c532efa1085701f4d17320dd.png)

下载链接格式：http://host.docker.internal:8188/view?filename={{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

![](img/03ba90462b8914b6409304f8e6c071b2.png)

## 5.8 保存到本地节点(Read/Write Files from Disk)

本节点负责把获取到的图像URL中的图片下载并保存到本地磁盘。

我设置的下载路径如下：

```
/data/files/Test/ComfyUIPicturesDownload/ {{ $(&#x27;图片要求提交&#x27;).item.json[&#x27;平台/模型&#x27;] }}_{{ $(&#x27;风格图片提示词生成&#x27;).item.json.output.image_name_zh.slice(0,10) }}{{ $now.toFormat(&#x27;yyyyMMddHHmmssSSS&#x27;) }}.png
```

建议路径里加上toFormat('yyyyMMddHHmmssSSS')参数，防止同名图片被覆盖。

![](img/bc6a36ffb0195f4fa3e68eb68a8cd655.png)

![](img/e4edf072ca6836610b49e4e312c8826a.png)

## 5.9 输出测试

启动n8n工作流，输入想要的图片描述，等待调用ComfyUI工作流完成文生图，并保存到本地。

```
一条迷人的美人鱼在美丽的湖边休息
```

![](img/85ec15019024f894b492a06de181cbc6.png)

![](img/00de7353ccec94062009eaff134ff105.png)

# n8n的ComfyUI社区节点使用

对比上面带判断等待的自定义流程，n8n还提供了ComfyUI社区节点，配置更简单。

## 6.1 n8n-nodes-comfyui社区节点安装

在n8n设置里搜索并安装n8n-nodes-comfyui社区节点。

![](img/2650cd4f78c7905e165d58a1d7e2dda3.png)

安装成功后，节点列表可搜到ComfyUI节点并调用。

![](img/049282514fbe6e94f3f941d905b79d06.png)

## 6.2 开放ComfyUI远程连接

同样，秋叶安装包安装的本地ComfyUI，需先在高级设置里开放远程连接，以便本地Docker里的n8n工作流连接ComfyUI。

![](img/0e11ebf3be9ccb65b7f6e3a3308b400e.png)

## 6.3 ComfyUI节点配置

n8n部署在本地Docker中，此处API URL需改为：http://host.docker.internal:8188

![](img/92ad95739733d17a3e476e9fefc212f9.png)

导入ComfyUI文生图工作流。

![](img/65b3e981c5b57cca489cdf72ac9ecad4.png)

[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/G9D9bJqduoc7ZoxNJyTc70s1nSh)

![](img/dcd3fc913fac8ecaeb02c6818a4701c6.png)

Output Format选PNG可导出较无损图片，需要更小体积可选JPEG。

## 6.4 节点测试

启动ComfyUI服务后，执行n8n工作流，输入目标图片描述，等待ComfyUI节点完成图片生成。

```
一条迷人的美人鱼在美丽的湖边休息
```

在输出处能预览到图片即表示成功；如需保存到本地，可调用上一章节中的“保存到本地”节点。

![](img/a13e4d52424f9d3bf27d1f53d4602e9c.png)

# ComfyUI试用问题排查及经验总结

## 7.1 ComfyUI报内存崩溃问题排查

起初我在ComfyUI的Unet模型中调用的是被号称为“ComfyUI最强免费文生图模型”的FLUX.1-Krea-dev，占用显存高达22GB。

配置完工作流试运行时，ComfyUI服务运行一半提示重新连接，控制台显示程序崩溃。

![](img/0ddc81f35c90194f3c5b7a0aa4337a37.png)

把报错日志交给腾讯元宝分析，结果提示需要修复虚拟内存配置，优化ComfyUI内存占用。

![](img/b5cafbc9d7a6c359e766feefb79b84b4.png)

于是将虚拟内存设为初始16GB，最大32GB。

![](img/7e55126eb43c5f9c2377a5caabe4f451.png)

不过试运行仍报错。随后我点击右上角“生成诊断包”，下载了完整运行日志。

![](img/69931a034923c598dd7f85434b291508.png)

![](img/da104fb497d861cd5de4b7edf104adde.png)

日志文件：[Diagnostics-1759910304.log](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/IK3mbvWGaoqmmmxKg8scL60HnKd)

把完整诊断日志交给AI分析，能得到更精确的问题诊断。

![](img/3d6aead3f4ac6f05e7a4b3e9bb90790b.png)
显存爆满？先别怀疑模型坏了

起初我怀疑是 FLUX.1-Krea-dev 模型文件损坏，便重新下载了一份，结果问题依旧，始终无法正常运行。

![](img/f857178816158c020ec0db5861e37bc5.png)
转机出现在 B 站的一期 FLUX-ComfyUI 入门教程里（https://b23.tv/SXTQwqT）。跟着视频走一遍，我快速掌握了 ComfyUI 的基础操作，也理清了各模型之间的关系。教程里透露了一个关键细节：FLUX.1-Krea-dev.safetensors 对显存要求较高，显卡配置一般时非常容易爆显存，新手更适合先上手体积更小的 flux1-dev-fp8.safetensors。

我随即更换了 flux1-dev-fp8.safetensors（约 16GB），工作流顺利跑通，也成功出图了。

![](img/38f03d5affbeab456cb02cdcd9c1a789.png)
## 7.2 实操心得

把这次排坑经历复盘一下，总结出几条实用建议：

1. 刚接触新工具，先找教程把基础操作过一遍，别凭感觉乱试，越改越容易出错；
2. 装模型之前，先确认硬件是否满足硬性要求，避免因为环境不支持而浪费大量时间排错；
3. 先复刻再改进：完全照着参考案例把各项设置复现一遍，跑通整个流程并搞懂原理后，再微调参数观察效果；
4. 报错时优先求助 AI，附上详细的报错截图和日志文件，按照 AI 的指引逐一尝试修复方案。

# 送给新手的话

希望这份记录能帮到正在摸索 ComfyUI 出图流程的朋友，少走弯路，祝大家出图顺利🌹