# 30秒读完1小时文献量！手把手打造论文总结Agent

各位好，我是后端小肥肠。论文旺季又到了，面对成堆的参考文献，你是不是也在发愁要怎么读完？本期我将手把手教你做一个Agent Skill。只要把PDF源文件交给它，它就能自动生成文献总结报告，再也不用靠人工一篇篇啃，让AI帮你把最乏味的前期调研给搞定。

拿参考文献来说，真正让人头疼的通常不是理解困难，而是篇数太多根本读不过来。旧式做法是一本本翻开PDF，手动划重点，再费劲地分类汇总，既耗时又易错，关键结论很可能漏掉。

[PRE0]

在这篇教程里，我们将一步步搭建这个Agent Skill。核心思路是用PyMuPDF4LLM把PDF论文精准拆解，再交给AI做深度解读与总结。你只需要提供文件，系统就能自动产出结构化报告，彻底告别低效的人工研读，让AI承担起最枯燥的前期调研工作。

[PRE1]

先看实际效果，下方是原始PDF文件：

[PRE2]

处理后生成的总结报告如下：

[PRE3]

完整教程可查阅：https://pa23ntdf1gf.feishu.cn/wiki/SNPDwJyqWiyIo3kdZX9caRPAnQe?from=from_copylink

---

### 飞书文档内容

【飞书文档内容】

30秒读完1小时文献量！手把手打造论文总结Agent

各位好，我是后端小肥肠。论文旺季又到了，面对成堆的参考文献，你是不是也在发愁要怎么读完？本期我将手把手教你做一个Agent Skill。只要把PDF源文件交给它，它就能自动生成文献总结报告，再也不用靠人工一篇篇啃，让AI帮你把最乏味的前期调研给搞定。

1. 引言

拿参考文献来说，真正让人头疼的通常不是理解困难，而是篇数太多根本读不过来。旧式做法是一本本翻开PDF，手动划重点，再费劲地分类汇总，既耗时又易错，关键结论很可能漏掉。

在这篇教程里，我们将一步步搭建这个Agent Skill。核心思路是用PyMuPDF4LLM把PDF论文精准拆解，再交给AI做深度解读与总结。你只需要提供文件，系统就能自动产出结构化报告，彻底告别低效的人工研读，让AI承担起最枯燥的前期调研工作。

2. 前期准备

2.1 痛点拆解

在科研或深度学习过程中，大家通常会遇到两个核心难题：一是信息量过大，二是论文格式很难解析。有了Agent Skill，这些枯燥、重复、容易出错的前期调研工作都能实现自动化。AI的角色也从简单的翻译工具，升级为能直接操作本地文件、精准拆解结构、输出专业简报的科研数字助手。

2.2 技术选型

开发前需要做几件事：

1. 安装Python（网上教程很多，自行根据系统安装即可）

2. 安装PyMuPDF4LLM，在命令行执行：

pip install pymupdf4llm

3. 接入大模型，这里使用的是Doubao-Seed-Code，具体接入方式可参考相关教程。

3. 具体实施

3.1 搭建项目目录

本次Agent Skill的目录规划如下：

xfc-paper-summary/

├── SKILL.md          # 必填：使用说明 + 元数据

├── scripts/          # 可选：可执行脚本

├── references/       # 可选：参考资料

└── assets/           # 可选：模板及素材

先按照这个结构创建文件夹。

3.2 编写文献提取代码

进入xfc-paper-summary/scripts/，新建process.py，填入以下代码：

import pymupdf4llm

import os

import sys

def extract_pdf_to_markdown(input_path: str) -> str:

    if os.path.isabs(input_path) and os.path.exists(input_path):

        target_path = input_path

    else:

        target_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", input_path)

    if not os.path.exists(target_path):

        raise FileNotFoundError(f"未找到文献文件，请检查路径是否正确: {target_path}")

    markdown_text = pymupdf4llm.to_markdown(target_path)

    return markdown_text

if __name__ == "__main__":

    if len(sys.argv) > 1:

        pdf_input = sys.argv[1]

    else:

        assets_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")

        if not os.path.exists(assets_dir):

            os.makedirs(assets_dir)

        pdf_files = [f for f in os.listdir(assets_dir) if f.endswith(".pdf")]

        if not pdf_files:

            print("Error: assets 目录下没有找到 PDF 文件，请提供绝对路径或放入 assets 中。")

            sys.exit(1)

        print(f"检测到 assets 中的文献: {', '.join(pdf_files)}")

        pdf_input = pdf_files[0]

    try:

        print(f"--- 正在解析文献: {pdf_input} ---")

        md = extract_pdf_to_markdown(pdf_input)

        print(md) 

    except Exception as e:

        print(f"解析过程中出现故障: {e}")

        sys.exit(1)

代码里会判断输入的是不是绝对路径，如果不是，就会去assets文件夹里找；接着调用pymupdf4llm库，把本来是图片或二进制格式的PDF论文，转换成带格式的Markdown纯文本。

3.3 编写SKILL.md

进入xfc-paper-summary/，新建SKILL.md文件，下面是编写思路，具体细节可以在豆包里进一步扩充：

---

name: xfc-paper-summary

description: 资深论文解析专家。支持自动解析本地PDF并生成结构化总结报告。

---

提示词要点：

1. 调用 .claude/skills/xfc-paper-summary/scripts/process.py 解析文献

2. 深度拆解与总结，需要拆解为以下框架

- 研究背景

- 核心方法论

- 实验结论

- 局限与启发

3. 使用 `write_to_file` 工具将总结后的内容写入 .claude/skills/xfc-paper-summary/reference/ 文件夹下

3.4 实测调用

回到.claude上级目录，在文件路径处输入cmd打开命令提示符窗口：

输入 "claude"

输入 "帮我分析总结这个文献 D:/wx/紫砂产业现存问题与策略_杨施雨.pdf"

可以看到claude code自主调用了skill并完成了文献的拆解和总结

我们只要跟随claude code的牵引流程，不停选择yes，即可完成总结文档的写入。

以上就是整个skill构建的完整流程拆解，动手能力强的读者可以跟着教程实践一遍。

4. 结语

这种基于Agent Skill的开发思路，本质上是让AI拥有了操作本地文件和执行特定算法的能力。不仅是论文总结，你可以举一反三，将其应用在财务报表分析、技术文档库整理等更多场景中。

如本次分享对你有帮助，欢迎一键三连支持小肥肠，我们下期再见~