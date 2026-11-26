# 抖音悬疑短视频一键出片工作流

我是小林。

做短视频素材多、门槛高、耗时长。有没有更简单的方式：只需提供文案，就能直接得到一条完整短视频？

答案是可以的。这套工作流文件可直接导入自己的 Coze 空间。（可复制文档见文章末尾）

[PRE0]

[Workflow-xiaoshuotuiwen_xuanyi-draft-6293.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/R0iqbwkiGoIGrWxzvk2ckCA3nZY)

**悬疑故事工作流演示**：

[PRE1]

[PRE2]

**最终成片示例：**

[PRE3]

[d3ee5583-334e-4135-b483-b3c74ca80a0d.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/OSOYbIYd2oeekhx753RcOFtZnUg)

本文聚焦抖音视频生成，接下来跟着我的步伐，一起搭建这套悬疑故事视频工作流。

## 一）工作流拆解

1. 用主题产出故事脚本。
2. 从脚本中提炼视频标题。
3. 按分镜文案出图并配备解说音频。
4. 把生成素材整合在一起。
5. 将合成结果写入剪映草稿箱。

（全部大模型使用 DeepSeek-v3-0324）

## 二）工作流搭建

### 1、按主题生成故事文案

#### 1）起始节点

[PRE4]

[PRE5]

#### 2）故事文案生成节点

选用大模型节点，模型为 DeepSeek-v3-0324，

**输入：**起始节点的 wenan

[PRE6]

**输出**：变量名 conrent，类型 String

[PRE7]

**系统指令：**

[PRE8]

**用户指令：**

[PRE9]

### 2、由文案生成视频标题

**节点类型：**大模型

**输入：**故事文案节点输出的 content

[PRE10]

**输出：**变量名 output，类型 String

[PRE11]

**系统指令：**

[PRE12]

**用户指令：**

[PRE13]

### 3、根据分镜文案生成画面和配音

该阶段包含 4 个节点，共 4 步。

[PRE14]

#### 1）分镜文案节点

**节点类型：**大模型

**输入：**故事文案节点输出的 content

[PRE15]

**输出：**先选 Array Object，子项设为 String

[PRE16]

**系统指令：**

[PRE17]

**用户指令：**

[PRE18]

#### 2）分镜图片提示词生成节点

**节点类型：**大模型

**输入：**分镜文案节点输出的 scenes

[PRE19]

**输出：**先选 Array Object，子项设为 String

[PRE20]

**系统指令：**