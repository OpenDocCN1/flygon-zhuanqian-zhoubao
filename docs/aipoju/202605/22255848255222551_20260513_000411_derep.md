# OpenClaw更新后飞书机器人不回复，扩展组件需手动装

把 OpenClaw 升到 v2026.5.7 之后，飞书机器人突然不回消息了。控制面板能正常打开，网关也能启动，但机器人对消息毫无反应。下面记录排查与修复过程，顺便把混乱的模型列表也清理了一遍。

## 先清理模型列表

打开后台页面，原先有 22 个模型、7 个供应商，眼花缭乱。仔细核对后发现不少重复：
- glm 和 bigmodel 都指向智谱，只是密钥不同；
- qwen 和 bailian 共用一套密钥，模型有重叠；
- codex 是 ChatGPT 代理，基本不使用；
- 部分 deepseek 配置里，密钥还停留在“请填写”这种占位符。

于是决定精简：只保留 4 家供应商，删除重复和废弃项。清理后模型从 22 个缩减到 16 个，供应商从 7 个减到 4 个，重复配置和占位符密钥全部去除。

保留的 4 家供应商：
- bigmodel（智谱 GLM，Anthropic 协议）：glm-5.1、glm-5、glm-4.7
- bailian（百炼聚合，OpenAI 协议）：qwen3.6-plus、kimi-k2.5 等共 9 款
- minimax（OpenAI 协议）：MiniMax-M2.7、Text-01
- deepseek（OpenAI 协议）：V4-Pro、V4-Flash

## 升级过程

正好看到新版本 v2026.5.7，就顺手安装了：

cd D:\openclaw
npm update openclaw
node D:\openclaw\node_modules\openclaw\dist\index.js --version
# 输出：OpenClaw 2026.5.7 (eeef486)

版本确认无误后，重启了网关，原以为一切ok。

## 机器人不回复，日志是关键

升级后，飞书机器人不回复任何消息。开始逐项排查：

1. 网关健康：请求返回 {"ok":true,"status":"live"}，服务本身正常。
2. 飞书凭证：获取 tenant_access_token 成功，code 为 0，令牌有效。
3. 网关日志：发现重要线索
   feishu[main]: bot info probe timed out after 30000ms
   AxiosError: timeout of 30000ms exceeded
   看似是飞书 API 超时，但用 curl 手动请求同一接口却正常，说明既非网络问题，也非凭证问题。
4. 插件加载：对比新旧版本启动日志，旧版本里有 feishu，新版本列表中已没有它。
5. 插件目录：查看 D:\openclaw\node_modules\openclaw\dist\extensions\，确实找不到 feishu 文件夹。

## 问题根源：飞书组件被独立出去了

v2026.5.7 把飞书通道从内置插件拆成了独立的 npm 包 @openclaw/feishu，发布到插件市场。旧版本把它放在 dist/extensions/feishu/ 目录，新版直接删除了该目录。

这意味着：核心包更新后，飞书扩展不会自动安装，需要用户手动添加。

## 三步修复

第一步：停止旧网关
cd D:\openclaw
node node_modules\openclaw\dist\index.js gateway stop

第二步：安装飞书扩展
cd D:\openclaw
node node_modules\openclaw\dist\index.js plugins install @openclaw/feishu

安装完成后会提示关联依赖并写入配置，建议重启网关。

第三步：重启网关
node D:\openclaw\node_modules\openclaw\dist\index.js gateway --port 18789

重启后查看日志：
http server listening (7 plugins: browser, device-pair, feishu, file-transfer, memory-core, phone-control, talk-voice)
...
两个飞书账号都已连上，机器人恢复正常回复。

## 两点提醒

1. 每次更新 OpenClaw 后，都要手动执行 plugins install @openclaw/feishu，然后重启网关。这是外部扩展机制的要求，核心包升级不会自动带上外部扩展。
2. 若要修改控制面板里的模型列表，只需编辑 openclaw.json 中的 models.providers，然后重启网关。注意 OpenClaw 有两层配置：全局配置决定面板显示内容，Agent 级别的 agents/{id}/agent/models.json 只对单个智能体生效，不影响面板。

## 总结

踩坑后总结三条：
- 升级完不要只看面板，先查日志里的扩展加载情况；
- v2026.5.7 之后，飞书是外部扩展，升级时要手动安装；
- 模型配置分两层，面板读取的是全局配置。

使用 OpenClaw 的朋友，升级时记得检查扩展列表，别像我一样被沉默的飞书机器人折腾一圈。