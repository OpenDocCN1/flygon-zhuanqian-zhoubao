# OpenClaw 进阶清单





我是杰克王，在 AI 算法一线摸爬滚打六年。这篇内容，是我个人折腾 OpenClaw 的经验总结，也吸收了社区里不少好用的实践。我和龙虾搭子🦞“沈万三”一起整理成文，希望能给正在上路的你一点帮助。

## 一、值得先装的 OpenClaw Skills

### 1. openclaw-backup（建议第一优先）
它负责给 .openclaw 目录做周期性备份。养 OpenClaw 最怕配置被改坏，有了它就能随时回滚。建议在改配置、批量安装 Skill 之前先备份一次，给自己留条后路。

### 2. free-ride
核心是低成本使用。OpenRouter 上有不少免费模型，这个 Skill 会帮你整理，并按能力排序。额度不足时还能自动切到免费模型，让任务继续。注意：不要让 OpenClaw 直接安装，可能弄坏配置；最好按 Skill 页面手动设置，或者让 Claude Code 代劳。

### 3. tavily-search
别让 OpenClaw 用 curl/wget 硬抓网页，这样很浪费 Token。它是 ClawHub 上关注度最高的搜索 Skill 之一，返回结果更适配 AI 阅读，比直接丢给浏览器搜索省得多。每月还有 1000 次额度可用。

### 4. self-improving-agent
这是 OpenClaw 自我成长的关键。命令失败、用户纠正、接口报错、知识过时，它都会自动记录到 .learnings。其中有价值的部分，还会沉淀到 SOUL.md、AGENTS.md，让能力越用越厚。

### 5. playwright-mcp
浏览器自动化组件。装好后，OpenClaw 能打开网页、点击元素、填写表单、截图，也能执行 JS。爬页面、跑表单、做页面测试都能胜任。

### 6. find-skills
如果你不确定有没有现成的 Skill 可用，可以装上它，用自然语言让 OpenClaw 语义检索。不过别一次装太杂。

### 7. summarize
丢一个文件或链接进去，它就能给出摘要。本地资料、YouTube 视频、播客、PDF、图片都支持。

### 8. 其他维度
![](img/f5e4423cee4367ed7c396cb83e1aedfd.png)

## 二、Skills 管理：别让它越长越乱

### 1. 定期清理
Skills 安装门槛低，结果很容易膨胀，甚至混入低质量或互相冲突的内容。建议每隔一段时间，用能力更强的模型做一次扫描，把没价值、打架、重复的 Skill 清掉。

### 2. 注意过期
Skill 也会过时。比如 clawddocs，原本用来指导模型配置 OpenClaw，但现在版本变化太大，它已经跟不上，实际已失效。

## 三、值得试的好案例

### 1. Daily Paper
信息爆炸时代，推荐盯住 huggingface.co/papers 的 Daily Paper。让 Agent 每天抓取论文，再提炼核心观点，能帮你更快掌握 AI 前沿。注意：Agent 直接访问该页面可能不稳定，可以借助 jina.ai。

### 2. Summary
这是 Agent 的常用能力。围绕 Subscribe 作者做定期梳理，再打分、筛选，把高价值内容挑出来。

### 3. DeepResearch
遇到需要深挖的信息，可以启用 Agent 的 DeepResearch 模式。需要提醒的是，最终效果受模型能力影响，模型越强，成果越扎实。

### 4. RAG Tutor
把学习材料放到 Workspace/Agent_xx/Memory/xxx.md，Agent 就能变成你所在领域的私人导师。借助 OpenClaw，可以用比较快的方式搭出专属 RAG 学习助手。

### 5. ComfyUI 本地文生图/文生视频
调用云端文生图、文生视频接口通常要花钱。自己部署 OpenClaw 后，可以用 ComfyUI 在本机搭建图像、视频生成接口，让 Agent 调本地模型产出内容。

### 6. TTS 语音本地部署
我在本机跑了 qwen3-tts，用来做语音合成。拿来做读新闻的定时任务挺合适。参考项目：github.com/kapi2800/qwen3-tts-apple-silicon

## 四、省 Token 的实操心得

想省 Token，不能只靠一句口号，得经常提醒 OpenClaw 自己想辙。以下是我从 Memory 里沉淀出的经验：

### 1. 大文件别全量读，抓关键片段
不要一上来把整个大文件塞进去，取关键部分即可。

### 2. 上下文别开太大
一般 100k 就够；窗口过大，后续响应会明显变慢，甚至出岔子。

### 3. Heartbeat 选低成本模型
Kimi、GLM、MiniMax 等国产模型都可以。Heartbeat 每次可能带十几 k System Prompt，用便宜模型更划算。

### 4. 前台先保命，重活交给后台
前台要快速回应用户，不适合扛大任务。具体活儿可以交给便宜的 Sub-agent。

### 5. 批量启动 Sub-agent 时带上 ANNOUNCE_SKIP
避免大量 Token 倒灌主 Agent，改用查 Log 的方式取结果。

### 6. Exec 输出尽量收紧
1. 用 grep -c 取代 grep | wc -l
2. 用 tail -5 取代整份日志
3. 用 du -sh 取代 ls -la

Exec 的 stdout 都是成本，管道越短越好。

### 7. 控制报错堆栈
错误栈很吃 Token，一个 Python traceback 就可能 2k+。可以在 Exec 里用 2>/dev/null，或 2>&1 | tail-3 截掉多余 stderr。

### 8. 没有依赖的工具调用合并发起
同时请求 3 个 Exec，比连续做 3 次更省，因为少了一轮 assistant→user，也少解析一次 System Prompt。

### 9. 同一文件别反复读
要记住哪些内容已经进入上下文。

### 10. Compaction 完成后别急着回灌
刚压缩完，最怕为了保险又把所有文件读一遍，这样压缩等于没做。只读当前任务真正需要的。

## 五、踩坑与处理建议

### 1. 让 Codex 或 Cursor 帮忙安装
全自动流程更省心。OpenClaw 改自己的配置时，偶尔会把自己搞挂。

### 2. 明确前台优先响应
别在前台干等长任务。让它后台跑，先回用户，避免 sleep。前台卡住真的很折磨。

### 3. 把工作流放进 Git 项目
给 OpenClaw 设置 Git 改动权限，并把任务目标讲清楚。

### 4. 让 OpenClaw 维护项目里的实用小工具
可以要求它整理常用脚本，同时清理文档，别把垃圾堆进去。

### 5. 主 Agent 可以用 Claude Opus
但上下文别拉太大，超过 100k 后响应会变慢。我的体感是，Claude Opus 比 GPT5 系列更主动干活。

### 6. Codex 比 Sub-agent 更划算
可以让 OpenClaw 说：真任务开 tmux 交给 Codex。给 Codex 的指令别太复杂，要经常检查，明确目标，让它自己改、自己验收。（也可以用便宜模型，并妥善处理 Sub-agent 交互。）

### 7. Codex 修改偏谨慎
通常不太会乱来，但遇到做不出的问题，可能长时间卡住。

### 8. Codex 运行环境可能不同
比如某些 Key 拿不到，需要主 Agent 一直盯着。

### 9. Heartbeat 可以更勤快
用它查看任务目标和 Codex 进度，但别选贵的模型。每次带十几 k System Prompt，便宜点更稳。

### 10. Heartbeat 一直说没进展
可能任务 hang 住了，需要排查。可以直接把这句话告诉 OpenClaw。

## 六、ClawHub 使用小抄

### 1. ClawHub
ClawHub 可以理解为 OpenClaw 的 Skills 市场，可以用命令管理 Skills。常用：

1.  clawhub search 关键词 - 搜索 Skills
2.  clawhub install skill-slug - 安装指定 Skill
3.  clawhub list - 查看已装 Skills
4.  clawhub update --all - 全量更新（谨慎）
5.  clawhub sync - 同步并备份本地 Skills

[https://github.com/VoltAgent/awesome-openclaw-skills/tree/main](https://github.com/VoltAgent/awesome-openclaw-skills/tree/main)