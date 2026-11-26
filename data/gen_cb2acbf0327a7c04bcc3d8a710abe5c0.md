> 小提示：timezone 固定为 `"Asia/Shanghai"`。

五）智能进阶：日程助手结合天气与地图

只会管理日程还远远不够，真正称得上“智能”的助手，应该能在合适的场景里给出更贴心的服务。怎么实现？可以从一个情境化思维框架切入。

1、情境化思维框架

- 核心任务：先想清楚用户到底要做什么。
- 相关信息：再看哪些信息能帮用户做出判断。
- 主动建议：最后想想还能主动提供什么额外价值。

2、场景示例

1）场景1：有天气感知的出行规划

用户说“明天上午9点去上海出差”，智能助手会在后台快速行动：

- 创建“上海出差”日程
- 查询上海明日天气
- 结合天气情况生成出行建议

最后，日程会呈现为：

- 📍 地点：上海市
- 🌤️ 天气：小雨转多云，15-22°C
- 💡 建议：伞记得带，最好穿长袖
- 🚗 交通：早出发 15 分钟更稳妥

2）场景2：智能补充地点信息

用户说“下周一下午3点在国贸开会”，助手会自动完成：

- 搜索“国贸”的具体位置
- 给出详细地址与交通建议
- 根据距离估算出发时间

3、落地方式：借助高德地图 MCP 完成技术实现

高德地图 Endpoint 可以这样配置：

- SSE 模式：`https://mcp.amap.com/sse?key=你的高德API密钥`
  image.png
- HTTP Streamable 模式：`https://mcp.amap.com/mcp?key=你的高德API密钥`
  image.png

API 密钥获取地址：`https://console.amap.com/dev/key/app`
image.png
image.png
image.png

到这里，智能日程助理的核心功能已经全部就位。不过，它目前还只能待在 n8n 的聊天界面里，没法直接对外提供能力。

七、让 AI Agent 走出聊天界面：Webhook 化改造

一）现状分析：能力很强，场景却受限

当前助理的画像：

- ✅ 功能完善：可以完成日程的查询、新增与删除
- ✅ 智能交互：能听懂自然语言指令
- ❌ 使用受限：只能在 n8n 的聊天窗口里操作
- ❌ 场景单一：不方便接入其他应用

突破方向很清晰：用 Webhook 把 AI Agent 从“仅限内部使用”变成“可对外调用”的开放服务。

二）Webhook 改造三步走

1、架构转换思维

聊天模式 → API 服务模式，这个转换能带来三个优势：

- 可访问性：不再受平台限制，哪里都能调用
- 可集成性：能轻松嵌入到已有系统中
- 可扩展性：触发方式不再单一，玩法更丰富

2、改造步骤

1）Step 1：替换触发器

原来的 Chat Trigger 只能在 n8n 界面里进行交互；换成 Webhook 后，外部请求也可以直接唤起工作流。具体做法：移除“When chat message received”节点，新增“Webhook”节点，HTTP 方法设置为 POST，然后复制生成的 Webhook URL。

2）Step 2：调整数据流

改造前的数据格式：

```json
{
  "chatInput": "明天下午2点开会",
  "sessionId": "abc123"
}
```

Webhook 接收到的格式：

```json
{
  "content": "明天下午2点开会",
  "device": "xxx's 的 Iphone"
}
```

image.png

在 Edit Fields 节点里完成字段映射：

```json
{
  "calendar_id": "feishu.cn_NI8AGnpzHwTHwcXLtzcX7c@group.calendar.feishu.cn",
  "content": "{{ $json.body.content }}",
  "session_id": "{{ $json.body.device }}"
}
```

image.png

3）Step 3：添加响应机制

在流程末尾添加 Respond to Webhook 节点，把返回内容的格式配置好，调用方就能实时拿到结果。

image.png

三）iPhone 快捷指令集成

更有意思的玩法来了：用 iPhone 的快捷指令，做一个支持语音控制的日程助理。

1、Step 1：添加语音识别

在动作列表里找到“听写文本”，让它负责把语音转成文字。默认语言选“中文（简体）”，提示文本写“请说出您的日程安排指令”，停止听写设为“自动”。

image.png
image.png
image.png

2、Step 2：配置 Webhook 地址

搜索并添加“URL”动作，地址填写：

`https://your-n8n-instance.com/webhook/calendar-assistant`

这就是你的 n8n 工作流对外暴露的 Webhook 地址。

image.png
image.png

3、Step 3：发送 HTTP 请求

加入“获取URL内容”动作，请求方式选择 POST，Body 格式选 JSON，并按下面的结构填写请求内容：

```json
{
  "content": "[听写的文本]",
  "device": "[设备详细信息]"
}
```

image.png
image.png
image.png

4、Step 4：语音反馈

再加入“朗读文本”动作，朗读内容选择上一步拿到的返回结果；语音可以选喜欢的中文音色，语速按个人习惯调整。

image.png
image.png

5、Step 5：完成设置

最后点击“完成”，给快捷指令起个名字：“智能日程助手”。

image.png

这里需要特别提个醒：目前这个 Webhook 在公网上相当于“裸奔”，任何人拿到链接都能调用，安全隐患不容忽视。在后续的“安全性与凭证”章节中，会专门讲解如何保护 Webhook。

四）完整的 iPhone 快捷指令流程

整个语音调度的链路是这样的：

用户说话 → 听写文本（语音转文字） → 获取URL内容（把指令发给 n8n） → AI Agent 执行处理 → 返回结果 → 朗读文本（文字转语音）

写在最后

技术存在的最终目的，从来不是为了展示复杂度，而是让复杂的事情变得简单。当 AI Agent 能理解“帮我安排周末出行”这种模糊需求，并自动完成规划时，我们看到的不仅是能力的进步，更是人机交互方式的一次深层变革。

未来已来，它不是慢慢靠近，而是跳跃式抵达。

你手里的这套 AI Agent 技能，也不只是一段编程技巧，更像一把打开未来之门的钥匙。在 AI 重新定义一切的时代，真正掌握 Agent 思维的人，会站在变革的最前沿。

所以，你准备好迎接这个智能化的未来了吗？