# 本地ComfyUI文生图工作流接入n8n实战复盘

我是笑鹏，AI智能体与AI编程加强营的全勤学员，也是一名新手破局行动家。最近跟着营里小石学长分享的“n8n调用本地ComfyUI文生图”工作流进行实操。作为ComfyUI新手，我踩过不少坑，后来查阅手册和教程，终于把整个出图流程跑通了。这篇文档把调试过程和遇到的问题梳理了一遍，希望能给刚入门的朋友们提供参考。

# 工作流总览

整个流程的运作逻辑是：在表单中输入想要生成的图片描述，由风格提示词生成节点将其整理成特定结构的提示词，随后调用ComfyUI工作流进行图片生成，出图完成后再下载并保存到本地。

[PRE0]

# 前置条件

## 2.1 前置工作流

你需要先有一套能输出指定格式提示词的前置流程，可以是利用AI生成特定格式的提示词，也可以是通过输入表单直接传入规范化的提示词。建议参考《AI智能体加强营手册》，或者自己搭建一套前置的提示词生成工作流，作为ComfyUI文生图流程的输入端。

[PRE1]

指定格式的提示词数据结构如下：

[PRE2]

指定格式的提示词示例如下：

[PRE3]

## 2.2 硬件环境确认

在本地运行ComfyUI模型出图，必须配备独立显卡，且显存容量不低于8GB。查看方法：在桌面右键点击“此电脑”，选择“属性”即可查看系统信息。

[PRE4]

[PRE5]

如果本地硬件达不到要求，也可以考虑使用AutoDL（https://www.autodl.com/home）这类云端部署方案。

# ComfyUI相关资源获取

## 3.1 B站教程

【AI绘画】ComfyUI整合包发布！解压即用 一键启动 工作流版界面 超多节点 ☆更新 ☆汉化 秋叶整合包

【2025最全面FLUX-ComfyUI教程】

## 3.2 秋叶版ComfyUI安装

ComfyUI版本迭代很快，新手自行安装容易遇到困难，因此推荐使用秋叶大佬提供的整合安装包。

**【下载链接】**

网盘：https://pan.quark.cn/s/64b808baa960

解压密码：bilibili-秋葉aaaki

**【安装参考】**

《ComfyUI【基础篇】：小白都可以学会》的ComfyUI安装教程（秋叶版安装包），地址：https://blog.csdn.net/WANGJUNAIJIAO/article/details/146906979

## 3.3 案例所需要的模型下载

### 3.3.1 必要的模型

### 3.3.2 更多模型

1. 超全 Stable Diffusion 常用模型推荐（含网盘下载链接）

https://zhuanlan.zhihu.com/p/28932301846

2. **FLUX.1-Krea-dev模型介绍**：被誉为ComfyUI最强免费文生图模型

https://zhuanlan.zhihu.com/p/1953055280737816948

3. FLUX.1-Krea-dev模型

下载路径：https://pan.baidu.com/s/1cM5_MG0f5ZA6_x15LQ_wdg?pwd=ym5b

安装路径：\ComfyUI-aki-v1.4\models\unet

### 3.3.3 常用的模型下载网站

1. **国内LiblibAI**

https://www.liblib.art/

2. **国外C站**

https://civitai.com（需要科学上网）

3. **国外Huggingface**

https://huggingface.co/（需要科学上网）

# ComfyUI的出图工作流

## 4.1 启动ComfyUI

安装完秋叶版ComfyUI后，启动绘世软件并点击“一键启动”。

[PRE6]

ComfyUI服务启动成功后，界面会出现红框提示信息。

[PRE7]

如果一键启动后浏览器没有自动打开页面，请手动访问：http://127.0.0.1:8188

[PRE8]

## 4.2 导入工作流

在操作界面上点击右键，依次选择Workflow Image → Import，导入下方的工作流json文件。

[PRE9]

[PRE10]

[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Q5klbJDx6oEIrTxuDkrcp9NbnTg)

导入工作流后，页面会显示相应界面。请确认工作流所需的各个模型已正常加载；如果有模型加载失败，请检查是否已将模型文件放入对应的模型目录。

[PRE11]

## 4.3 工作流运行测试

将CLIP文本编码节点中的提示词替换为你想测试的英文提示词，点击运行，验证ComfyUI文生图工作流能否正常跑通。

[PRE12]

如果看到类似下图的图像输出，说明测试成功。

[PRE13]

测试通过后，记得把CLIP文本编码里的提示词改回示例中的模板表达式，这样才能在n8n工作流中正确调用。

[PRE14]

# n8n调用ComfyUI出图工作流

## 5.1 开放ComfyUI远程连接

通过秋叶安装包安装的本地ComfyUI，需要先在高级设置中开启远程连接功能，才能让本地Docker中部署的n8n工作流连接到ComfyUI。

[PRE15]

## 5.2 加载ComfyUI工作流节点（Edit Fields（set））

这个节点的作用是将ComfyUI工作流作为一个对象导入n8n工作流，随后再对其中的具体内容进行赋值，最后以本地HTTP请求的形式发送任务。

[PRE16]

如上图所示，如果不涉及多个模型的切换，可以直接把“风格图片提示词生成”节点连接到“加载ComfyUI工作流”节点。

添加filed字段，类型设置为Object。

[PRE17]

将ComfyUI的工作流内容填入该字段。

[PRE18]

[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/VMw3bVjiTo2li9x1ExQczMNkn5M)

ComfyUI工作流的导出方法如下，导出后下载为json文件并保存到本地。

[PRE19]

## 5.3 发送任务节点(HTTP Request)

此节点用于通过HTTP请求向 http://host.docker.internal:8188/prompt 这个地址发送生图任务，前提是本地ComfyUI服务已经启动。

[PRE20]

请参照下图设置Method、Send Body、Body Content Type和Body Parameters等参数。

[PRE21]

## 5.4 等待节点(Wait)

此节点用于等待ComfyUI调用大模型完成图片生成。

[PRE22]

生图速度取决于硬件配置，可以在试运行ComfyUI工作流时查看控制台打印的运行时间，据此设置合适的等待时长，例如截图中这次生图耗时60秒。

[PRE23]

等待时间不必设得过长，我这里设置了30秒，大多数情况下已经足够。之后还会增加一个判断节点，用来评估是否需要继续延长等待。

[PRE24]

## 5.5 查询任务节点(HTTP Request)

此节点用于查询ComfyUI根据提示词生成的图片结果。

[PRE25]

查询任务的URL为：http://host.docker.internal:8188/history/{{ $('发送任务').item.json.prompt_id }}

[PRE26]

## 5.6 判断节点(if)

此节点用于判断ComfyUI是否已经完成图片生成，从而决定是继续等待，还是进入图片下载环节。

[PRE27]

查询的对象是：{{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

判断条件是该对象返回的值是否非空；如果非空，说明图片已生成完成。

[PRE28]

如果返回值为空，说明图片尚未生成完毕，需要继续等待。此时可以设置一个较短的等待时间，比如3秒或5秒，不需要太长。即使一轮等待后仍未完成，也会继续进入下一轮等待，例如截图中总共等待了7轮。

[PRE29]

## 5.7 下载图像(HTTP Request)

当获取到ComfyUI生成的图片后，通过此节点获取图像下载地址。

[PRE30]

下载图像的URL格式为：http://host.docker.internal:8188/view?filename={{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

[PRE31]

## 5.8 保存到本地节点(Read/Write Files from Disk)

此节点负责将获取到的图像URL中的照片下载并保存到本地磁盘。

我设置的下载路径如下：

[PRE32]

建议在路径中增加toFormat('yyyyMMddHHmmssSSS')参数，避免同名图片互相覆盖。

[PRE33]

[PRE34]

## 5.9 输出测试

启动n8n工作流，输入想要的图片描述，等待调用ComfyUI工作流完成文生图，并将图片保存到本地。

[PRE35]

[PRE36]

[PRE37]

# n8n的ComfyUI社区节点使用

相比上面那个带判断等待的自定义工作流，n8n还提供了ComfyUI的社区节点，配置起来相对更简单。

## 6.1 n8n-nodes-comfyui社区节点安装

在n8n设置中搜索并安装n8n-nodes-comfyui社区节点。

[PRE38]

安装成功后，即可在节点列表中搜索到ComfyUI节点并进行调用。

[PRE39]

## 6.2 开放ComfyUI远程连接

同样，通过秋叶安装包安装的本地ComfyUI，需要先在高级设置里开放远程连接，以便在本地Docker中部署的n8n工作流里连接ComfyUI。

[PRE40]

## 6.3 ComfyUI节点配置

由于n8n部署在本地Docker中，这里需要将API URL设置为：http://host.docker.internal:8188

[PRE41]

导入ComfyUI的文生图工作流。

[PRE42]

[ComfyUI.json](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/G9D9bJqduoc7ZoxNJyTc70s1nSh)

[PRE43]

Output Format选择PNG可以导出比较无损的图片，如果需要更小的文件体积，可以选择JPEG。

## 6.4 节点测试

启动ComfyUI服务后，执行n8n工作流，输入目标图片描述，等待ComfyUI节点完成图片生成。

[PRE44]

在输出处能看到图片预览即表示运行成功；如果需要将图片保存到本地，可以调用上一章节中的“保存到本地”节点。

[PRE45]

# ComfyUI试用问题排查及经验总结

## 7.1 ComfyUI报内存崩溃问题排查

最初我在ComfyUI的Unet模型中调用的是号称“ComfyUI最强免费文生图模型”的FLUX.1-Krea-dev，该模型显存占用高达22GB。

配置完工作流并试运行时，ComfyUI服务运行到一半提示重新连接中，查看控制台发现程序已崩溃。

[PRE46]

我将报错日志交给腾讯元宝分析，分析结果提示需要修复虚拟内存配置，并优化ComfyUI的内存使用。

[PRE47]

于是我将虚拟内存调整为初始16GB，最大32GB。

[PRE48]

不过试运行时仍然报错。随后我点击了右上角的“生成诊断包”，并下载了完整的运行日志。

[PRE49]

[PRE50]

[Diagnostics-1759910304.log](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/IK3mbvWGaoqmmmxKg8scL60HnKd)

将完整的诊断日志交给AI分析，能够得到更加精确的问题诊断结果。