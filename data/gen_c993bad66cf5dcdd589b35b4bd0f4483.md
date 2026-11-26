[PRE0]
📁 进入你的项目目录 wewe-rss：

cd <你的项目目录>/wewe-rss

🐍 使用虚拟环境里的 Python 解释器，执行选题库构建脚本：

.venv\Scripts\python.exe scripts\build_topic_lib.py

[PRE1]
✅ 选题库同步完成后，通过飞书机器人推送一条完成通知：

.venv\Scripts\python.exe scripts\send_feishu_msg.py "今日公众号选题库同步完成，共 X 篇"

[PRE2]
⚙️ 部署时需要配置以下环境变量：

- TZ=Asia/Shanghai
- CRON_EXPRESSION=30 10 * * *
- UPDATE_DELAY_TIME=120
- MAX_REQUEST_PER_MINUTE=30

[PRE3]
# 启动 wewe-rss 服务

🚀 先切换到项目根目录：

cd <你的项目目录>/wewe-rss

🐳 以守护进程方式启动容器：

docker compose -f docker-compose.local.yml up -d

🔍 检查当前容器运行状态：

docker ps

📋 查看容器运行日志：

docker logs wewe-rss

🛑 停止并移除 wewe-rss 容器：

docker compose -f docker-compose.local.yml down

🔌 在 PowerShell 中激活 Python 虚拟环境：

.venv\Scripts\Activate.ps1

🔄 运行选题库同步脚本：

.venv\Scripts\python.exe scripts\build_topic_lib.py

📨 向群聊发送测试消息：

.venv\Scripts\python.exe scripts\send_feishu_msg.py "测试消息"

🔗 使用 WorkBuddy 飞书连接器，解析飞书表格链接：

lark-cli base +url-resolve --url "<你的飞书表格URL>" --as user

[PRE4]