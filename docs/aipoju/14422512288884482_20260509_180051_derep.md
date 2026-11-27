# 零成本替代：Claude Desktop接入阿里百炼Coding Platform

Claude Desktop的官方订阅每月200美元（约合人民币1400元），实在让人心疼。后来发现，用阿里百炼Coding Platform（每月200元）搭配OpenClaw Gateway做代理，使用体验几乎一样，成本却能压到原来的十分之一。下面把整个配置过程和踩坑经验整理出来，照着做就行。

## 适合谁用

- 你想用Claude Desktop，却觉得官方订阅太贵；
- 你手头已经有阿里百炼Coding Plan的额度；
- 你希望通过OpenClaw Gateway统一管理AI接口调用。

## 准备工作

动手之前，请确保以下条件已满足：

- OpenClaw已安装，Gateway服务能正常运行；
- 已开通阿里百炼Coding Plan，并获取到API Key；
- 已安装Claude Desktop。

## 获取百炼凭证

登录阿里百炼控制台，记录下以下信息：

- Base URL；
- API Key（格式类似 sk-sp-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx）；
- 模型名称：qwen3.6-plus。

## 配置步骤

### 第一步：定位Claude Desktop配置文件

macOS用户，配置文件位于：

~/Library/Application Support/Claude-3p/configLibrary/

该目录下会有一个以 `fa1e2ca9` 开头的 JSON 文件（每台电脑ID不同），完整路径示例如下：

~/Library/Application Support/Claude-3p/configLibrary/fa1e2ca9-xxxx-xxxx-xxxx-xxxxxxxxxxxx.json

### 第二步：写入网关配置

用文本编辑器打开该 JSON 文件，填入如下内容：

{
  "inferenceProvider": "gateway",
  "inferenceGatewayBaseUrl": "",
  "inferenceGatewayApiKey": "你的API Key",
  "inferenceGatewayAuthScheme": "x-api-key",
  "inferenceModels": [
    {
      "name": "qwen3.6-plus"
    }
  ]
}

### 特别注意：inferenceModels 不能省

这是最容易卡壳的地方。如果不填写 `inferenceModels`，Claude Desktop 会沿用默认模型名 `claude-sonnet-4-20250514` 发送请求，百炼端会直接返回 400 错误，提示该模型不受支持。加上这个字段，相当于告诉桌面客户端：“不要用默认模型，只调用这一个。”

### 第三步：彻底重启客户端

这里有个关键点：不是单纯关掉窗口，而必须彻底退出进程。

- macOS：按 `Cmd + Q`；
- Windows：右键任务栏图标，选择退出。

停顿约 3 秒后再重新打开。我曾犯过只关窗口不结束进程的错误，改了半天配置毫无反应，白白浪费了十几分钟。

### 第四步：验证是否成功

打开 Claude Desktop 发一条消息试试。如果能正常收到回复，说明配置已经生效。

## 常见问题

**Q：连接测试出现 404 该怎么办？**

大可不必担心。Claude Desktop 启动时会去探测 `/v1/models` 接口，而百炼并未提供这个端点，因此返回 404 是正常现象。真正决定聊天能否正常的是 `/v1/messages` 接口是否返回 200。如果你想进一步确认，可以用 `curl` 命令测试百炼的 `/v1/messages`，看到 HTTP 200 即可。

**Q：配置好了还是提示模型不支持（400）？**

排查两点：

1. JSON 里有没有写 `inferenceModels` 字段？
2. 是否彻底退出了客户端？必须用 `Cmd + Q` 完全退出，单纯关窗口不算。

**Q：Claude Code CLI 和桌面版配置一样吗？**

不一样。CLI 的配置在 `~/.claude/settings.json`，桌面版使用上述 JSON 文件，两者完全隔离，需要分别配置。

## 成本对照

| 方案 | 月费 | 说明 |
|------|------|------|
| Claude 官方订阅 | $200（约 ¥1400） | 直接调用 Claude 模型 |
| 百炼 Coding Plan | ¥200 | 经网关代理，使用 qwen3.6-plus |
| 百炼按量付费 | 按 token 计费 | 使用量小的话更划算 |

## 总结

把整个流程浓缩成三点：

1. 把网关配置写入 Claude Desktop 的 JSON 文件；
2. 一定要补充 `inferenceModels` 字段；
3. 用 `Cmd + Q` 彻底退出并重启客户端。

完成配置后，Claude Desktop 的使用体验与之前没有区别，只是后端模型换成了阿里百炼的，每月能省下一千多元。