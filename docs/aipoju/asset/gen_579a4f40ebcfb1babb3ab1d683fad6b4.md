# 5分钟吃透吴恩达2小时Claude Code课

> 原作者：骁哥AI编程  
> 发布时间：2025-09-04 05:24:43  
> 原文链接：https://wx.zsxq.com/dweb2/index/topic_detail/8854551118218512

吴恩达与Anthropic合作推出了Claude Code官方课程。骁哥利用两天午休时间刷完，并把两小时内容浓缩成这篇速览。适合想快速了解、但没时间看完整课程的人。

先抓住上手核心：上下文、计划、记忆。

结构化上下文可以这样写：

Context：当前现状、入口、依赖、相关文件等。  
Goal：可验收的产出目标。  
Examples：输入与输出示例。  
Constraints：性能、安全、兼容性、禁止修改范围、风格要求等。  
Methodology：先写失败测试，再实现，再跑全量测试；复杂任务可切到Plan Mode。

三个关键提效点：

1. Plan Mode：用 Shift + Tab 先生成计划，确认后再执行。  
2. 思考增强：提示词里加入 think、think harder、ultrathink，复杂任务更稳。  
3. 项目记忆：用 /init 生成，用 @path/to/file.md 导入，用 # ... 随手补充。

黄金工作流可以这样跑：

1. 用 /init 生成 CLAUDE.md，沉淀团队规范、依赖、启动命令和常见坑。  
2. Plan Mode 配合 think 系列提示词，先看方案再动手，减少返工。  
3. 上下文太杂时用 /compact 压缩摘要；效果不好就 /clear。  
4. TDD 调试：不要急着改 Bug，先写一个能复现问题的测试，再让测试通过。  
5. Subagents 方案博弈：让多个子智能体分别给出 A/B/C 方案，再选最优。  
6. Git Worktree × 多会话：每个需求独立目录、独立 Claude 会话，最后合并。  
7. GitHub App 集成：执行 /install-github-app 后，PR 可自动审查；在 Issue 里 @claude 还能远程改码并提 PR。  
8. MCP 扩展：接入 Figma 看设计稿，接入 Playwright 操作浏览器做验证，让 AI 有“眼睛”和“手”。

课程里有两个代表性实战：

A. Notebook → 工程化 → Streamlit 仪表盘  
思路是用 read_notebook 解析后按 SoC 拆分：data_loader.py、metrics_calculator.py、瘦 Notebook；再生成 Streamlit 交互仪表盘交付。价值在于逻辑解耦、可测试、可复用，让分析成果产品化，而不是只能演示。

B. Figma → Next.js → Playwright 验证  
分两阶段：先做视觉复刻，通过 Figma MCP 抽取设计并生成高质量前端；再接入真实 API 和数据源。最后用 Playwright MCP 做 UI 回归截图对比，打通从设计到上线。

几个可直接改用的提示词方向：

- 双智能体方案对比：并行启动两个子智能体，各自提出候选方案；比较安全性、扩展性、复杂度、维护成本；暂时不要写代码。  
- Plan Mode 深度思考：进入 Plan Mode，并深度思考；先给出分步修改计划、风险和备选方案；等待确认后再改动。  
- TDD 修复 Bug：先写一个能稳定复现问题的 pytest，并 mock 外部依赖；随后修复代码，让所有测试通过。  
- 生成 ASCII 流程图：画出端到端流程的 ASCII 图，包括前端、后端、向量检索、LLM、响应。

常用命令速查：

1. claude：启动  
2. claude -r / --resume：恢复会话  
3. /init：生成 CLAUDE.md  
4. /memory：编辑记忆  
5. # ...：写入记忆  
6. /clear：清空  
7. /compact [instr]：摘要续写  
8. /mcp：管理 MCP  
9. /agents：子智能体  
10. /install-github-app：GitHub 集成，支持 PR 审查与远程修复

最后，骁哥从 Cursor 转到 Claude 后给出一个很直接的结论：Claude Code 的编码质量明显强于 Cursor。当然，二手总结只能用于查漏补缺，真正想吃透，还是建议去看原课程：https://learn.deeplearning.ai/

下期见。