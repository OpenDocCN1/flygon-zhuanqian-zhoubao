# chinese-novelist-skill：长篇网文AI写作全流程实操







最近有不少读者留言，希望我能把 AI 长篇网文写作助手 chinese-novelist-skill 的具体使用方法拆解得更细一些。

其实这是一款通用型智能体，无论是在 OpenCode、ClaudeCode、龙虾、Hermes，还是 Obsidian+Claudian+ClaudeCode 等环境里，用法都大体相同，无外乎“安装 + 调用”两步，非常省事。

上一次的配置教程稍微有点复杂，夹带了👸号排版和 Obsidian 插件等内容。这次我重新梳理、大幅精简，去掉冗余，只求让你尽快跑通。

下面，我就以 Windows 系统上的原生 OpenCode 为例，演示如何使用这个技能。

## 一、安装步骤

先从 GitHub 技能库把它下载下来：

[https://github.com/PenglongHuang/chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill)

![](img/c9cd868ff4677853831c4573ec4ce440.png)

将文件保存到 C:\Users\admin\.claude\skills 路径下。请注意，这里的 admin 应该替换为你自己电脑的登录账号。

这个目录原本属于 ClaudeCode，ClaudeCode 可以直接识别其中的技能。OpenCode 与 ClaudeCode 在很大程度上兼容，也能读取该目录下的技能，不会受影响。

如果你想单独为 OpenCode 配置专属目录，也可以将文件放到 C:\Users\<你的用户名>\.config\opencode\skills 下。

![](img/6db6718cb62c79112e294423596f084c.png)

解压打开后，你会看到目录内容和 GitHub 上保持一致。

![](img/41f7ec8ff7a6947193bb95eb916655a8.png)

建议仔细阅读 SKILL.md 以及 references 子目录里的 Markdown 文档，从中了解这个智能体的工作原理。

![](img/08d92f10bc05a9949139b587a20f4f4e.png)

## 二、运作逻辑

简单来说，就是先根据你的选择，建立小说大纲和人物档案，然后依据这两份文件生成下一章内容。

![](img/697c05b08cdaac1cd2f74fc287d33b29.png)

每完成一章，程序会自动进行一致性检查和字数检查。如果不达标，会反复修改直到合格。之后，智能体会把本章梗概总结出来，写入大纲，对每一章都留下粗略的描述。

![](img/715f0a6d97a159a13aa913831253e35a.png)

在撰写下一章时，以前各章的梗概都会被再次加载进上下文，交给大模型参考。大模型生成新章节时，上下文中包含：

- 大纲里对新章节的单句概括
- 之前每一章的内容梗概
- 人物档案

大模型会结合这些信息，以及智能体提示词中内置的各种创作技巧，写出新章节。

## 三、使用流程

先新建一个小说文件夹，在该目录下打开 CMD 窗口，输入 opencode。接着告诉 OpenCode 你想写一部长篇小说，OpenCode 会调用 chinese-novelist-skill 跟你交互，获取你对故事的各项参数设置，随后就开始自动完成每一章节的撰写。

![](img/59dd350668dd49c572cb1f3b9dcaa8b7.png)

![](img/bd00ea7f1cee5c0b5599ff6e07913db3.png)

![](img/f866c5b0fb876df8d6a9de53c4ec1bdf.png)

![](img/4448834de10aef6949f472db64a86454.png)

总而言之，只要安装好这个技能，不论你使用哪个 AI 编程环境，都能派上用场。只需告知小说类型，它就能自动帮你完成从大纲搭建、人物设定到分章生成的全部过程，并辅以字数核对和一致性校验，保障输出质量。