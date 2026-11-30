# 👸号躺更新利器：OpenClaw+Claude，读对标、写文、配图、存草稿全自动

大家好，我是XXX。之前发布的OpenClaw云端安装教程获得不少读者肯定[喂饭级教程！免费部署云端 OpenClaw + 打通飞书，自动抓取 ClawHub 技能并写入飞书表格](https://pa23ntdf1gf.feishu.cn/wiki/EV17wLkcJiZSKUkl6QacsGKZnVD?from=from_copylink)。不少读者私信催更本地部署与多智能体方案，请放心，这些内容我会陆续更新。今天先分享一个更直接的实战：只需一句指令，就能读取对标账号文章，围绕你给定的主题写好正文并配图，直接存入👸号草稿箱。

关注我内容的朋友应该知道，我在👸号AI工具方面摸爬滚打了一阵子，做过爆款漫画系列，也搞过基于Coze和n8n的写稿流程。

可能有人会好奇：“XXX，明明已经有了Coze和n8n，何必再费劲折腾OpenClaw加Claude Skills？”

为了帮大家规避不必要的弯路，我做了个直观对比：

![](img/564a891978a8e613890b35d27a20f990.png)

话不多说，先看实际效果。给飞书发一条指令：参考[对标文章多维表格]里对标文章的风格，写一篇春季减肥变美的文章，文中要配图。

![](img/1b0aaa2a59bfe0128f9fbc6c54435a5d.png)

打开草稿箱，文章已经被精准写入。接下来只需要简单审阅，点一下发布即可。等提示词调教到位、成片质量稳定后，你甚至可以把整个账号交给OpenClaw打理。到时候，我们什么都不用操心，只需定时去查看流量主收益就好。

![](img/754c860a4a736ce13184a58be0eb5d1a.png)



回顾之前那篇入门教程，核心内容是教大家如何在腾讯云零成本部署OpenClaw，并打通飞书，实现自动从ClawHub抓取技能信息并写入飞书多维表格。涉及服务器领取、系统重装、插件集成、飞书权限配置等完整流程，感兴趣的朋友可以回顾查看。

到这里，本期分享就告一段落。如果对你有启发，欢迎点赞在看转发支持一下XXX，我们下期再见~

飞书下指令，👸号自动出草稿：OpenClaw + Claude Skills 实战

大家好，我是XXX。上期的 OpenClaw 云端安装指南反响不错，不少读者留言想要本地部署和多智能体教程，这些内容我已经排进更新计划，会陆续推出。本期教程更实用：在飞书里发一句话，AI 就能读取你整理好的对标账号文章，围绕指定主题写出正文，并自动写进👸号草稿箱。

1. 方案背景：为什么尝试 OpenClaw + Claude Skills？

老读者应该知道，我在👸号 AI 领域做过不少探索，比如之前走红的漫画系列，还有基于 Coze 和 n8n 的写稿工作流。

既然已有 Coze 和 n8n，为什么还要折腾 OpenClaw 加上 Claude Skills？

为了帮大家少走弯路，我做了个直观的对比。

先看今天工具的实际效果。直接在飞书下达指令：参考[对标文章多维表格]里面对标文章的风格，写一篇春季减肥变美的文章，文章中要有配图。

image.png

片刻之后，👸号后台草稿箱里就多了一篇新稿。接下来你只需快速浏览，确认无误即可点击发布。等到提示词调教顺畅、出稿质量稳定，甚至可以把整个账号交给 OpenClaw 打理，平时无需操心，只需定期查看流量主收益就行。

image.png

2. 环境准备与前置条件

OpenClaw 联手“🛰️👸号智能内容助手（wechat-article-writer）”完成一次发文，完整链路如下：

1. 用户向 OpenClaw 发送指令；
2. OpenClaw 从飞书表格读取对标账号文章；
3. OpenClaw 调用🛰️👸号智能内容助手（Claude Skill）完成文章创作、排版，并推送到草稿箱；
4. OpenClaw 告知用户文章已成功存入草稿箱。

5a4255fc-fd2b-4a9c-a41e-ebe7cbb6dbfd.jpg

2.1 安装 Claude Code

Claude Code 的安装步骤，我在前文《从 n8n 到 Claude Skills：轻松搞定📕美食手账，3 分钟出图，小白也能会！》里已经详细说明，这里就不赘述。

2.2 将对标账号文章写入飞书表格

👸号对标账号文章的整理方法，我在之前的 n8n 系列教程《👸号对标文章一键录入+深度拆解，打造你的【爆款素材库】》里有详细讲解，可以回去查看。

3. 构建并上架 Claude Skill，实现👸号自动发文

言归正传，开始动手搭建 Skill，推荐的目录结构如下：

wechat-article-writer/

├── SKILL.md          # 必填：使用说明 + 元数据

├── scripts/          # 必填：可执行代码

├── config.json       # 必填：配置文件

└── output/           # 必填：输出图片的目录

你在本地随便找个文件夹，按这个结构新建 Skill 项目就行。

image.png

3.1 编写 SKILL.md，设计六步自动化闭环

SKILL.md 可以理解为整个 Skill 的“说明书”或“大脑”。在这里，我们为 OpenClaw 定义了六步全自动核心工作流：

AI 生成文章 → AI 生成封面图 → AI 智能配图 → 图片压缩优化 → Markdown 转🛰️ HTML → 推入草稿箱。

image.png

为了让大模型精准执行，提示词（Prompt）的设计至关重要。受限于篇幅，这里我把最核心的 Prompt 指令和防止发散的系统设定先隐藏起来。基本思路是强制大模型必须按顺序执行，不允许跳步。

3.2 六个 Python 脚本，像流水线一样协同作业

光靠 SKILL.md 这个“总指挥”还不够，真正让功能跑起来的是 scripts/ 目录下的 6 个 Python 脚本。我把整个发文流程像流水线一样拆分成了 6 个独立模块。

image.png

它们的功能和依赖如下表所示：

脚本

功能

依赖

write_article.py

AI 生成文章

DeepSeek API

generate_image.py

AI 生成封面图

豆包 AI 生图

add_article_images.py

智能配图

本地图片生成后进行智能配图

compress_image.py

图片压缩优化

Pillow（Python）

format_article.py

Markdown 转 HTML

request（Python）

publish_draft.py

推送草稿箱

request（Python）

接下来我逐个拆解这 6 个脚本的核心逻辑。

f8560126-b751-4ede-bf52-cace2ecd57fb.jpg

1. write_article.py

write_article.py 的核心职责是围绕用户设定的主题和风格，调用 DeepSeek API 生成文章初稿并保存为 Markdown 文件。代码里预设了 4 种写作风格：干货、情感、资讯、活泼，如果不指定就默认使用干货风格。核心代码结构如下（可以将其投喂给豆包进行代码衍生编写）：

import argparse 

import os 

import json 

from datetime import datetime 

from openai import OpenAI 

STYLE_PROMPTS = { 

    "干货": "专业、信息密度高、有实用价值...", 

    "情感": "温暖、有共情力、有故事感...", 

    "资讯": "简洁、客观，信息密度高...", 

    "活泼": "轻松、幽默、接地气...", 

} 

def write_article(topic, style="干货", keywords="", length=1500, title_hint=""): 

    # 第一步：组装提示词

    # 第二步：调用 DeepSeek 接口

    # 第三步：写入 Markdown 文件

    # 第四步：输出元数据

    pass 

2. generate_image.py

generate_image.py 对接了豆包 AI 生图接口（Seedream4.5），它的作用是根据文章的语意来生成适配封面图。核心代码结构如下：

import requests

def generate_cover_image(topic, title="", style="干货"):

    # 第一步：组装生图提示词（结合主题与风格）

    # 第二步：请求豆包接口生成图片

    # 第三步：将图片下载并保存到本地

    pass

3. add_article_images.py

add_article_images.py 会自动扫描你文章里的 ## 小标题，像个真人编辑一样，在合适的位置自动插入正文配图。核心代码结构如下：

def analyze_article_structure(md_content):

    # 第一步：识别文章结构，定位所有 ## 标题

    # 第二步：确定配图插入点

    # 第三步：生成配图并嵌入 Markdown

    pass

4. compress_image.py

这个脚本极其关键！经常发👸号的朋友肯定被🛰️图片大小限制折磨过（封面图不能超过 64KB）。为了防止后续上传疯狂报错，这个脚本依托了 Pillow 库，把刚刚生成的所有图片在本地进行一波无损裁剪和极致压缩。核心代码结构如下：

from PIL import Image

def compress_image(input_path, output_path=None, target_size=(900, 500), quality=85):

    # 第一步：加载图片

    # 第二步：裁剪至目标宽高比

    # 第三步：缩放并按指定质量保存

    pass

5. format_article.py

🛰️👸号后台不支持直接贴 Markdown，format_article.py 的作用是把 Markdown 转成🛰️兼容的 HTML 格式。它还会把你本地的配图全部传到🛰️永久素材库里，并替换成合适的🛰️ URL。不然你直接发出去，文章里的图片会显示不了。核心代码结构如下：

import re

def md_to_wechat_html(md_content, base_dir=None, access_token=None):

    # 第一步：解析 Markdown 语法（标题、段落、列表、图片等）

    # 第二步：生成🛰️可识别的 HTML 并内联样式

    # 第三步：把图片上传至🛰️素材库，并替换为对应 URL

    pass

6. publish_draft.py

这个脚本拿着前面搞定的一切（授权 token、封面 media_id、HTML 正文），直接通过🛰️官方 API 将内容存进你的👸号草稿箱里。核心代码结构如下：

import requests

def get_access_token(appid, appsecret):

    # 拉取🛰️凭证（支持本地缓存）

def upload_thumb(access_token, image_path):

    # 将封面图上传为永久素材

def add_draft(access_token, title, html_content, thumb_media_id):

    # 新建草稿并返回媒体 ID

    pass

3.3 在 config.json 中填入密钥与授权

整个流程中，我们需要雇佣 DeepSeek 来代笔写文、呼叫豆包 AI 来画图，最后还要让脚本有权限把文章塞进你自己的👸号里。所以，要有一个统一配置 API 密钥的文件 config.json，在里面填入对应的 API 密钥和账号授权信息，这套流水线才能真正跑起来。

配置文件的格式如下：

{ 
  "deepseek_api_key": "sk-xxxxxxxxxxxxxxxx", 
  "deepseek_model": "deepseek-chat", 
  "doubao_api_key": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx", 
  "appid": "wx1234567890abcdef", 
  "appsecret": "1234567890abcdef1234567890abcdef"
}

配置项说明：深度求索接口密钥、对应模型名称、豆包接口密钥、👸号 AppID、👸号 AppSecret。

4. 技能对接 OpenClaw，实测发文

🛰️👸号智能内容助手集成到 OpenClaw 很简单，只需要将自研 Skill 上传到服务器 /root/.openclaw/workspace/skills/ 目录即可。

image.png

上传后可以和 OpenClaw 对话二次确认 Skill 已经正确加载。

image.png

由于样式有点少我让 OpenClaw 多加了几个额外的样式。

image.png

输入生文指令：利用wechat-article-writer，参考[对标文章多维表格]里面对标文章的风格，写一篇春季减肥变美的文章，文章中要有配图，暖色排版风格

image.png

等待几分钟，新的草稿就生成在了👸号草稿箱中。

image.png

以上就是本期教程的完整内容，动手能力强的读者可以跟着教程实践一遍。

5. 结语

从最初的手动排版，到后来用 Coze、n8n 折腾半自动化，再到今天用 OpenClaw + Claude Skills 跑通这条全自动的生文 - 生图 - 排版 - 发布闭环，我们见证了 AI 工具的飞速进化。在这个过程中，我们最大的收获不只是写出了几行代码，而是将自己从繁琐的机械劳动中解放了出来。

如本次分享对你有帮助，欢迎一键三连支持一下XXX，我们下期再见~

QMqGb3poSoGWVIxm8RWcvjsDnGe.png