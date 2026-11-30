# 本地 ComfyUI 联动 n8n 文生图：新手实操全记录

各位好，我是XXX，AI 智能体与 AI 编程加强营全勤学员，自称从零起步的实践者。

最近在 AI 智能体加强版行动营里，我把本地 ComfyUI 接到了 n8n，用来做文字转图片。初次接触 ComfyUI 时被各种细节卡住，后来对着手册和教程一步步摸索，终于把端到端的出图链路打通。这篇笔记把排坑过程和避坑经验整理出来，供刚入门的朋友参考。因为截图较多，详细步骤请移步飞书文档：[https://a1feq6r55c4.feishu.cn/docx/VOFCdPUleoNdN5xuDqFcfahEnjf?from=from_copylink](https://a1feq6r55c4.feishu.cn/docx/VOFCdPUleoNdN5xuDqFcfahEnjf?from=from_copylink)

## 整体链路

先在表单里写下想要绘制的图片描述，再通过“风格提示词生成”模块把描述整理成特定结构，接着触发 ComfyUI 工作流生成画面，图片完成后下载并保存到本地。

## 前置准备

### 2.1 提示词字段规范

对接 ComfyUI 前，得先准备符合规范的提示词数据。数据可以由 AI 自动生成，也可以在表单里手动填写。建议参考《AI智能体加强营手册》，或者自己搭建前置的提示词生成流程，作为 ComfyUI 文字转图片的输入端。

向 ComfyUI 传递的提示词结构如下：

```json
{  
    "image_name_zh": "<图片名称（中文）>",  
    "image_name_en": "<Image Name (English)>",  
    "prompt_zh": "<生成提示词（中文）>",  
    "prompt_en": "<Prompt for Generation (English)>",  
    "image_width": "<Image Width (px)>",  
    "image_height": "<Image Height (px)>"  
}
```

具体的填写示例请参考文档里的配图。

### 2.2 硬件环境核查

本地跑 ComfyUI 做图，必须装有独立显卡，显存至少 8GB。查看方法：右键点击“此电脑”，选“属性”，查看系统信息。本地硬件达标不了的话，可以考虑 AutoDL（https://www.autodl.com/home）这类云端部署方案。

## 资源汇总

### 3.1 B 站教程

推荐两个 B 站教程：秋叶整合包发布视频（解包即用，一键启动，自带工作流界面，节点丰富，已更新并汉化）；2025 最全面的 FLUX-ComfyUI 教程。

### 3.2 安装秋叶整合包

ComfyUI 更新频繁，新手手动安装容易踩坑，建议直接用秋叶大佬的整合包。

- 下载地址：https://pan.quark.cn/s/64b808baa960  
- 解压密码：bilibili-秋葉aaaki  
- 安装参考：ComfyUI【基础篇】：小白都可以学会的ComfyUI安装教程（秋叶版安装包）

### 3.3 模型下载

#### 3.3.1 必要模型

按工作流需求下载对应模型，放到指定目录。

#### 3.3.2 进阶模型

- 超全 Stable Diffusion 常用模型推荐（含网盘下载链接）：https://zhuanlan.zhihu.com/p/28932301846  
- FLUX.1-Krea-dev模型介绍：号称 ComfyUI 最强免费文生图模型：https://zhuanlan.zhihu.com/p/1953055280737816948  
- FLUX.1-Krea-dev 模型下载：https://pan.baidu.com/s/1cM5_MG0f5ZA6_x15LQ_wdg?pwd=ym5b  
- 放置路径：\ComfyUI-aki-v1.4\models\unet

#### 3.3.3 模型下载站点

- 国内 LiblibAI：https://www.liblib.art/  
- 国外 C 站：https://civitai.com（需要🪜）  
- 国外 Huggingface：https://huggingface.co/（需要🪜）

## ComfyUI 本地出图步骤

### 4.1 启动 ComfyUI

装完秋叶整合包后，打开程序点击“一键启动”。服务启动成功会出现红框提示。如果浏览器没自动弹出，手动访问 http://127.0.0.1:8188。

### 4.2 导入工作流

操作界面右键 → Workflow Image → Import，导入提供的 ComfyUI.json 文件。导入后确认各模型是否正常加载，没加载上就检查模型是否放在对应目录。

### 4.3 本地验证

把 CLIP 文本编码里的提示词换成想测试的英文描述，点运行。示例：National Geographic editorial photo of rare female mermaid peacefully sleeping in the pond。看到类似图像输出就说明本地流程跑通了。测试完记得把提示词改回模板表达式 {{ $('风格图片提示词生成').item.json.output.prompt_en }}，这样 n8n 才能正常调用。

## n8n 调用 ComfyUI 生成画面

### 5.1 开放远程连接

秋叶安装包里的本地 ComfyUI，需要在高级设置里开放远程连接，才能让本地 Docker 中的 n8n 工作流连上它。

### 5.2 载入工作流对象（Edit Fields / Set）

这个模块的作用是把 ComfyUI 工作流当成一个对象导入 n8n，再对内容赋值，最后用本地 HTTP 请求发送任务。不涉及多模型切换时，可以直接把“风格图片提示词生成”节点连到“加载 ComfyUI 工作流”节点。

添加一个名为 workflow、类型为 Object 的字段，把 ComfyUI 工作流填进去。工作流导出方式：在 ComfyUI 里导出并下载为 JSON 文件。

### 5.3 发送生成任务（HTTP Request）

该模块通过 HTTP 请求向 http://host.docker.internal:8188/prompt 发送生图任务，前提是本地 ComfyUI 服务已启动。请参照示例设置 Method、Send Body、Body Content Type 和 Body Parameters。

### 5.4 等待画面生成（Wait）

此模块用于等待 ComfyUI 调用大模型完成作图。出图速度取决于硬件配置，建议先试运行一次，查看控制台打印的耗时，据此设置合适的等待时长，例如示例中耗时 60 秒。不过等待时间不宜设得太长，此处设 30 秒大多数场景够用，后续会增加一个判断节点来决定是否需要延长等待。

### 5.5 查询生成结果（HTTP Request）

用来查询 ComfyUI 按照提示词生成的图片。查询地址：http://host.docker.internal:8188/history/{{ $('发送任务').item.json.prompt_id }}

### 5.6 判断是否完成（If）

判断 ComfyUI 是否已经生成图片，决定是进入下载环节还是继续等待。检查对象是：{{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}。返回值非空说明图片已生成；为空说明还未完成，需要继续等待，此时可设置较短的间隔，比如 3 秒或 5 秒，一轮没出来还会接着等，示例中等待了 7 轮。

### 5.7 下载图片（HTTP Request）

拿到图片信息后，通过该模块获取图片下载链接。链接格式：http://host.docker.internal:8188/view?filename={{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

### 5.8 保存到本地（Read/Write Files from Disk）

将获取到的图片下载并保存到本地磁盘。此处的保存路径设置如下：

/data/files/Test/ComfyUIPicturesDownload/ {{ $('图片要求提交').item.json['平台/模型'] }}_{{ $('风格图片提示词生成').item.json.output.image_name_zh.slice(0,10) }}{{ $now.toFormat('yyyyMMddHHmmssSSS') }}.png

建议增加 toFormat('yyyyMMddHHmmssSSS') 参数，生成带时间戳的文件名，防止新图片覆盖旧图片。

### 5.9 端到端验证

启动 n8n 工作流，输入想要的图片描述，等待调用 ComfyUI 工作流生图后自动保存到本地。示例场景：一条迷人的美人鱼在美丽的湖边休息。

## n8n ComfyUI 社区节点方案

上面这套带判断等待的流程比较推荐，不过 n8n 也提供了 ComfyUI 社区节点，配置起来更简单一些。

### 6.1 安装社区节点

在 n8n 设置中搜索安装 n8n-nodes-comfyui 社区节点。安装成功后，就能在节点列表中找到 ComfyUI 并进行调用。

### 6.2 开放远程连接

同样需要在高级设置里开放本地 ComfyUI 的远程连接，方便 Docker 内的 n8n 访问。

### 6.3 节点配置

由于 n8n 部署在本地 Docker 中，此处 API URL 填写 http://host.docker.internal:8188。导入 ComfyUI 文字转图片工作流 ComfyUI.json。Output Format 选择 PNG 可以导出无损图片，若需要文件更小，可以选择 JPEG。

### 6.4 节点测试

启动 ComfyUI 服务后，运行 n8n 工作流，输入目标图片描述，等待 ComfyUI 节点生成图片。示例：一条迷人的美人鱼在美丽的湖边休息。在输出端能预览到图片即为运行成功。如需保存到本地，沿用前一章节中的“保存到本地”模块即可。

## 问题排查与经验总结

### 7.1 内存崩溃排查

起初我在 Unet 模型里用的是被誉为 ComfyUI 最强免费文生图模型的 FLUX.1-Krea-dev，占用了 22GB 显存。试运行一半时，ComfyUI 服务提示重新连接，控制台显示程序崩溃。把报错日志交给腾讯元宝分析，建议修复虚拟内存配置、优化 ComfyUI 内存使用。于是把虚拟内存设为初始 16GB、最大 32GB，试运行仍报错。接着点击右上角生成诊断包，下载完整运行日志 Diagnostics-1759910304.log，再把完整日志交给 AI 分析，得到更精确的诊断结果。曾怀疑是 FLUX.1-Krea-dev.safetensors 模型损坏，重新下载后仍失败。后来在 B 站看 FLUX-ComfyUI 教程（https://b23.tv/SXTQwqT），入门了 ComfyUI 基础操作，理清了各模型关系，并得到关键信息：配置不够强大时，FLUX.1-Krea-dev.safetensors 容易爆显存，新手建议换成体积更小、不易爆显存的 flux1-dev-fp8.safetensors 模型。改用 flux1-dev-fp8.safetensors（16GB）后，流程终于跑通，能正常出图。

### 7.2 经验总结

排查过程总结出这些经验：

- 接触新工具先找教程了解基础操作，别盲目改，避免越改越错。
- 用模型前先了解硬件硬性要求，别让环境不支持浪费大量时间排错。
- 先复刻再优化：严格照搬参考案例各项设置，把案例跑通，搞清楚流程怎么跑起来的，再微调参数看对结果有什么影响。
- 遇到不懂的报错，优先问 AI，尽量提供详细报错截图、日志文档，跟着 AI 指引尝试各种修复方案。

## 结语

希望这份复盘对 ComfyUI 新手打通出图流程有帮助，少走弯路，祝画面顺利生成🌹