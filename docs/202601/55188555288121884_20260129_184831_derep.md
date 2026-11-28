# 十分钟做出会成长的AI小说助手


发布：2026-01-29 18:48:31  
原文：https://wx.zsxq.com/dweb2/index/topic_detail/55188555288121884

我是XXX。最近 Agent Skills 在技术圈热度很高。这篇我用 Claude Code 演示一个思路：不用额外编写粘合脚本，十分钟做出一个本地写作助手。它可以吸收参考资料、提炼文风，并把成稿保存到电脑里。建议先收藏，再跟着做。

## Agent Skills 到底是什么

可以把 Agent Skills 理解为给本地 AI 安装“可执行能力”的一套规范。Claude Code 负责思考，Skills 则提供可调用的工具。它通过目录结构说明任务方法，让模型能够调用终端、读写文件、运行脚本，在本地环境中完成真实工作，而不只是给建议。

![](img/f675e99ff8ff829e7e11d180efca1344.png)

## 和 Coze、n8n 的差异

这三个产品定位不同，适合的场景也不一样。下面从形态、交互、数据访问、运行位置等角度做对比：

| 对比项 | Coze | n8n | Agent Skills |
| --- | --- | --- | --- |
| 主要用途 | 低代码 AI 应用搭建 | 流程自动化编排 | 本地智能体扩展规范 |
| 使用方式 | 对话或网页操作 | 可视化节点连线 | 命令行与本地文件 |
| 数据获取 | 上传资料或接入知识库 | 通过 API、Webhook 连接 | 直接读取电脑里的文件 |
| 部署环境 | 云端托管 | 云端或私有化部署 | 完全本地运行 |
| 扩展方法 | 工作流、插件 | 连接器 | Markdown 规则加脚本 |
| 优势 | 上手快，发布方便 | 适合复杂流程和数据转换 | 极简直接，能调用终端能力 |

## 适合哪些场景

Agent Skills 并非要替代市面所有工具，它更适合本地流程自动化。除了这次的小说助手，本地资料分析、代码审计等任务也能派上用场。

![](img/7c59900252023663ebe5f59b6ac9d7e6.png)

延伸阅读：https://pa23ntdf1gf.feishu.cn/wiki/EdR1wP6NqifvCYkwyMucK6a2nhd?from=from_copylink

## 动手做小说写作助手

### 准备 Claude Code 与豆包模型

如果本机已经配置好 Claude Code，可以跳过这部分。

1. 确认 Node.js 版本不低于 18，可执行 `node -v` 查看。
2. 打开终端，运行 `npm install -g @anthropic-ai/claude-code`。
3. 安装完成后输入 `claude`，若正常启动说明安装成功。
4. 在 PowerShell 中执行 `notepad $HOME\.claude\settings.json`，打开配置文件。
5. 保存以下配置，把占位内容替换成你的火山方舟 API Key：

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "你的火山方舟API Key",
    "ANTHROPIC_BASE_URL": "https://ark.cn-beijing.volces.com/api/coding",
    "ANTHROPIC_MODEL": "doubao-seed-code-preview-latest",
    "API_TIMEOUT_MS": "300000"
  }
}
```

6. 进入任意项目目录，启动 `claude`，输入 `/status`，确认模型已经切换为 Doubao-Seed-Code。

### 搭建技能目录

技能结构可以按下面方式组织：

```text
my-skill/
├── SKILL.md          # 必填：说明与元数据
├── scripts/          # 可选：脚本代码
├── references/       # 可选：参考文本
└── assets/           # 可选：模板或素材
```

创建对应文件夹后，在 `SKILL.md` 中写明技能用途和触发方式，再把参考小说放进 `references`。

它之所以能不断靠近你想要的效果，是因为你可以持续补充样章。参考文本越多，Agent 扫描到的风格信息越丰富，后续生成也会更贴近目标。这就是本地技能带来的持续成长感。

### 测试效果

1. 回到 `.claude` 的上级目录，在路径栏输入 `cmd` 并打开终端。
2. 运行 `claude`，询问“现在有哪些skill”。
3. 给出主题，例如“写一本小说，主题是末日来临，废柴男主拯救了世界”。
4. 它会先学习参考资料，归纳写作方法，再开始创作。
5. 几分钟后，生成的小说会以 txt 文件保存到本地，可以打开查看。

## 最后说两句

以前 AI 助手多停留在聊天窗口，现在它能操作文件、执行脚本，进入实际生产环节。Agent Skills 的意义正在于此。