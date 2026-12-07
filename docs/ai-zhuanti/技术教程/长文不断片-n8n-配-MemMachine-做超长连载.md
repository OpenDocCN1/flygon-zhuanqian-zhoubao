# 长文不断片：n8n 配 MemMachine 做超长连载

> 作者｜后端小肥肠

> 发布日期：2025-12-23 02:10:10

> 原文地址：https://wx.zsxq.com/dweb2/index/topic_detail/45811825181814188

各位好，小肥肠来了。这次直接冲击模型最容易掉链子的地方——记性。AI 写长篇，常出现越写越忘，前文的伏笔和人物设定逐渐失效。我的办法是把 **n8n** 和 **MemMachine** 组合起来，做一条稳定续写、几乎不丢设定的超长连载生产线：先搭蓝图，再持续更新，长度可以不断叠加，故事保持连贯，成稿自动进入飞书。想让模型写出百万字还不让人物跑偏？这篇从基础讲起，照着做就能上手。

## 

![](img/f2121d48107c943d4e84a149ae7d89e6.png)

上一版小说自动化发布后，大家最常提的要求就是“篇幅能不能更长”，短篇已经不够过瘾。基于 **MemMachine**，我把旧方案升级成可以绕开模型上下文窗口的 **n8n 超长连载方案**。先在群内测试，大家用起来反响不错。

![](img/8e98fe430c1826514a59ea2a06650db7.png)

整条流程可以分成两段：

![](img/230aeb3869e2a5f315a4a632a308985c.png)

**第一段**是把本地作品导入飞书资料库。这样就能按自定义资料生成不同题材、不同文风的故事。

![](img/ee915881f7b0cb2bd94b03b6e1f76b30.png)

**第二段**是调用资料库里的作品作为参照，再接入 **MemMachine** 的记忆能力持续续写，示例流程已经推进到第16章。

![](img/a1ec994e591073d33a4019879120f472.png)

每章体量约2000—3000字，模型本身的上下文容量已经不再构成阻碍。

下面进入实操部分。**文末会提供已配置完成的 MemMachine 安装包**，**你无需重复处理环境，解压后即可部署~**

原文地址：[https://pa23ntdf1gf.feishu.cn/wiki/CTplwRZHgi6VLhk9yPSc7EfwnFe?from=from\_copylink](https://pa23ntdf1gf.feishu.cn/wiki/CTplwRZHgi6VLhk9yPSc7EfwnFe?from=from_copylink)

---

### 同步正文

【文档正文】

长文不断片：n8n 配 MemMachine 做超长连载

各位好，小肥肠来了。这次直接冲击模型最容易掉链子的地方——记性。AI 写长篇，常出现越写越忘，前文的伏笔和人物设定逐渐失效。我的办法是把 n8n 和 MemMachine 组合起来，做一条稳定续写、几乎不丢设定的超长连载生产线：先搭蓝图，再持续更新，长度可以不断叠加，故事保持连贯，成稿自动进入飞书。想让模型写出百万字还不让人物跑偏？这篇从基础讲起，照着做就能上手。

1. 成品效果

上一版小说自动化发布后，大家最常提的要求就是“篇幅能不能更长”，短篇已经不够过瘾。基于 MemMachine，我把旧方案升级成可以绕开模型上下文窗口的 n8n 超长连载方案。先在群内测试，大家用起来反响不错。

image.png

整条流程可以分成两段：

image.png

第一段是把本地作品导入飞书资料库。这样就能按自定义资料生成不同题材、不同文风的故事。

image.png

第二段是调用资料库里的作品作为参照，再接入 MemMachine 的记忆能力持续续写，示例流程已经推进到第16章。

image.png

每章体量约2000—3000字，模型本身的上下文容量已经不再构成阻碍。

image.png

下面进入实操部分，文末有已配置完成的 MemMachine 安装包，无需重复处理环境，解压后即可部署~

2. 架构拆解与准备

2.1 超长连载如何运转

章节内容会统一保存在 MemMachine 中；完成一章后，正文会写入记忆空间，后续需要时再读取前一章的信息。

Gemini_Generated_Image_52xu5f52xu5f52xu.png

2.2 通过 Docker 运行 MemMachine

MemMachine 是一个开源项目，定位为智能体通用记忆层（Universal Memory Layer）。它要处理的是大语言模型常见的“无状态”问题，让智能体具备长期记忆、个性化认知和上下文理解能力。

当前模型反应很快，但很容易忘记之前说过的话；对话关闭或切换模型后，偏好与历史常常丢失。MemMachine 相当于外部大脑，像一本长期记事本，自动保存对话、习惯偏好（例如不吃香菜）和历史事件。

这样做的好处是，记忆可以跨越会话和模型持续存在。过一段时间回来，或者更换其他模型，只要接入该系统，它就能识别用户身份并回忆此前交流，不需要反复解释。AI 也会从每次都要重新认识的新对象，变成能够记住过往的老朋友。

源码地址：https://github.com/MemMachine/MemMachine

image.png

进入页面后，可以使用 git clone，也可以直接下载压缩包，下载后的目录结构如下。

image.png

只要配置好 .env、docker-compose.yml、configuration.yml 三个文件，就能在本地通过 Docker 部署。如果需要现成压缩包，可在文末按要求获取。

部署操作也不复杂：在文件所在目录打开 cmd，在命令提示符中执行 docker compose up -d 即可。

image.png

部署成功后访问 http://localhost:8080/docs，看到如下界面即表示完成。

image.png

3. 搭建步骤


整体运行逻辑如下：

1. 用户通过表单提交主题和领域

2. 系统根据领域信息，在飞书资料库中匹配对应作品素材

3. 结合素材与用户主题，生成大纲和章节梗概数组

4. 在 MemMachine 创建 project，并获得 project_id

5. 开始循环生成各章内容

6. 根据 project_id 调取前一章信息

7. 综合前文提要、整体大纲和本章梗概，扩写当前章节

8. 将章节内容写入飞书表格

9. 总结本章要点，并携带 project_id 回写 MemMachine

image.png

初始化项目(HTTP Request)：位于大纲生成节点之前，用于在 MemMachine 新建 project，后续章节都会归属该 project。

image.png

相比旧版，变化主要集中在章节生成环节，所以下面重点说明这一部分：

image.png

读取记忆（HTTP Request）：根据 project_id 提取该 project 中保存的记忆。例如当前为第3章，则返回前2章；若当前为第1章，则返回空数据。

image.png

获取章节梗概(Code inJavaScript)：在读取记忆（HTTP Request）后点击【+】添加 Code inJavaScript 节点，用于从已有章节列表中取最后一项。若传入2章数据，则取第2章。

image.png

章节编写（AI Agent）：在获取章节梗概(Code inJavaScript)后点击【+】添加 AI Agent 节点，结合小说摘要、第2章梗概与结尾、第3章梗概来生成第3章，从而改善长文不连贯、人物 OOC 等问题。

fc2435a29e6a639a2001fe6513cb2e63.png

Code1（将数据改为飞书表格适配形式）：在章节编写（AI Agent）后点击【+】添加 Code inJavaScript 节点，将正文转换为飞书表格可接收的结构。

image.png

写入飞书（Bitable:table:record:add bitable）：在 Code1（将数据改为飞书表格适配形式）后点击【+】添加 Bitable:table:record:add bitable 节点。该节点来自 n8n 社区，用于把数据写入飞书表格，配置方式可参考《n8n+Coze+飞书：👸号对标文章一键录入+深度拆解，打造你的【爆款素材库】》。

image.png

总结（AI Agent）：在写入飞书（Bitable:table:record:add bitable）后点击【+】添加 AI Agent 节点，对章节编写（AI Agent）生成的内容进行提炼，保留结尾信息，便于下一章衔接。

image.png

存入记忆（HTTP Request）：在总结（AI Agent）后点击【+】添加 HTTP Request 节点，调用 MemMachine 接口，把章节内容保存到 project。

image.png

以上为完整流程。动手能力强的朋友可以照着实践。该方案已加入小肥肠行动家社群，如需方案原件，可加入社群后进入空间直接使用。

4. 结尾

到这里，一个可自我迭代、具备长期记忆的超长篇生成方案已经完成。它的意义不只是写故事，而是展示了 MemMachine 与 n8n 组合的潜力。当记忆从模型本身分离出来，交给 Agent 管理长期状态，AI 就不再只是对话结束就忘记的问答工具，而是能随剧情发展的创作伙伴。

如果内容对你有帮助，请点赞、收藏、转发支持一下小肥肠，我们下期见~

FAdtbpWO8oE8soxurGMcIfCHnPd.png