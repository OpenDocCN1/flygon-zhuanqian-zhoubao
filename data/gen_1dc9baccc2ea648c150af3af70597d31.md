# 从零构建AI写作助手：DeepSeek对接与交互升级

## DeepSeek API对接实践：密钥管理与容错设计

接入DeepSeek API的重点工作，包括接口凭证的完整管理，以及错误处理和重试机制的构建。

在功能设计上，我计划增加一个设置页面，让用户能够自行填写模型相关参数，系统再依据这些信息发起API调用。此前我们已经实现过类似功能，因此在开发新模块时，必须严格遵守既定的项目目录结构，避免随意新增文件；同时，新功能的上线不得牵连既有模块，并在读取其他文件内容时注意防止冲突。

[PRE0]

[PRE1]

### 5）接口请求代码实现

[PRE2]

### 6）AI对话窗口的构建

在开发过程中，我意识到一个不足之处：此前生成的文章内容直接渲染在正文输入框中，缺乏一个独立的对话交互区，使用体验并不理想。因此，有必要引入一个AI对话框，让用户可以与助手沟通，将满意的结果再同步到文章编辑区。整个改动过程应尽量保持其他功能原貌，避免大幅度改动。

为了实现这一目标，我完成了以下调整：

新建了AIDialog组件，内置：
- 对话历史记录展示
- 提示词输入框
- 生成、续写、清空、采用等操作按钮
- 生成字数配置
- 进度条状态提示
- 异常处理逻辑

对编辑器组件进行了优化：
- 撤销了在编辑器中直接呈现AI生成内容的做法
- 接入了基于AI对话框的新方法
- 精简了内容插入流程

同步更新了模块导出配置，确保新组件能被正确引用。

此次重构带来的变化：
- 用户能够在独立的对话窗口中与AI交互
- 可以回顾完整的对话历史
- 支持多轮生成，直到内容令人满意
- 只有点击“采用”后，内容才会写入文章
- 保留了原有的续写能力，但操作界面更加直观友好

具体操作步骤：
- 点击“生成”或“续写”按钮，唤起AI对话框
- 在对话框内输入提示词，并设置期望生成的字数
- 可多次生成不同版本，对比后决定
- 点击“采用内容”，将最终结果插入文章中
- 或者关闭对话框，放弃本次操作

对话框界面如下：

[PRE3]

[PRE4]

### 7）真实AI服务的调用

接下来需要接通真正的AI服务，调用前面已配置好的DeepSeek接口。

[PRE5]

至此，AI写作功能应该可以正常运作。标准使用流程如下：

首先，在系统设置里填入API密钥；
接着，创建项目并新建章节；
然后，使用生成或续写能力：
- 点击“生成”按钮，开始新内容创作；
- 点击“续写”按钮，在现有文本基础上继续写作；
- 在弹出的对话框中输入提示词；
- 等待AI完成内容生成；
- 确认采用生成的内容。

[PRE6]python
def _make_request(self, payload: Dict[str, Any], retry_count: int = 0):

    try:

        response = requests.post(

            self.api_url,

            json=payload,

            headers=self.headers,

            timeout=self.timeout

        )

        if response.status_code == 200:

            return response.json()

        if retry_count &lt; self.MAX_RETRIES:

            time.sleep(self.RETRY_DELAY * (retry_count + 1))

            return self._make_request(payload, retry_count + 1)

    except requests.exceptions.Timeout:

        if retry_count &lt; self.MAX_RETRIES:

            return self._make_request(payload, retry_count + 1)

[PRE7]python

def add_dialog_history(self, role: str, content: str):

    try:

        with self.Session() as session:

            history = AIDialogHistory(role=role, content=content)

            session.add(history)

            session.commit()

            return history

    except SQLAlchemyError as e:

        logger.error(f&quot;添加对话历史记录失败: {e}&quot;)

        return None

[PRE8]

## 4.**阶段成果：文字花园中的首次收获**

这部分内容由AI以Markdown格式撰写，具体如下：

[PRE9]

# 三**、前路漫漫：持续探索AI与文学的边界**

以下是AI写作助手生成的总结文字：

---

经过半天的紧锣密鼓开发，这款AI写作软件终于初现轮廓。它能高效产出高质量文本，让用户在创作时切实感受到AI的助力；提供便捷的提示词存储功能，防止灵感稍纵即逝；实现了强大的自动上下文能力，使文字更加连贯自然。这些成果让我感到欣慰，也看到了AI写作的无限潜力。

这款软件仅仅是一个起点。未来，我计划继续优化功能，使其更智能、更人性化：

- 增加多语言支持，覆盖更多用户群体；
- 开发模板功能，快速生成特定类型文本；
- 搭建用户社区，让创作者分享灵感、交流经验。

在这条未知的探索之路上，我将不断前行，寻找技术与文学更多结合的可能性。

在代码与文字的交织中，我看到了技术与文学共生之美。这款AI写作软件，既是我技术实践的结晶，也是对文学的一次致敬。它让我明白，技术可以成为文字的翅膀，但文字的灵魂，永远来源于人类的心灵。在这段复盘的终点，我写下这篇总结，既是对过去的回顾，也是对未来的期许。愿我们在探索的道路上，不断前行，寻找永恒的美。