⚠️ 特别提醒：脚本中使用的字段名必须逐一对应，不能写错。尤其是「文章ID」「公众号」「标题」「发布时间」「封面图」「文章链接」「正文文本」「抓取时间」「更新时间」这几个字段，如果名称不一致，同步过程会直接报错。

补充几个字段类型的小细节：

- 文章ID：必须选「文本」类型，不要用数字类型。微信文章ID可能是带字母或特殊字符的字符串，数字类型会无法容纳。
- 发布时间、抓取时间、更新时间：三者的类型都选「日期时间」，这样飞书才能按时间排序和筛选，后续查找很方便。
- 封面图和文章链接：设为「超链接」类型，点击就能直接打开对应链接。
- 正文文本：用「文本」类型即可。不过飞书文本字段有大约5万字符的上限，文章特别长时会被截断。别担心，完整正文已经存在本地CSV/SQLite里，不受影响。

6.2 获取 base_token 和 table_id 的两种途径

同步脚本需要用到两个参数：base_token 和 table_id。如何拿到？下面两条路都可以。

第一种方式：用 lark-cli 解析 URL（推荐，需要 WorkBuddy 飞书连接器）。如果你已经装好 WorkBuddy 并接入了飞书连接器，执行命令：

lark-cli base +url-resolve --url "<你的飞书表格URL>" --as user

返回结果类似：

{
  "base_token": "Jymfb8GFxaubydsLcgicQnOdnCe",
  "table_id": "tblXCfGNUH8if6pC"
}

第二种方式：直接从 URL 里找。飞书多维表格的 URL 长这样：

https://a0e3bazi4ho.feishu.cn/wiki/YewUwZw3xi9gOAkXLVOcf97Dnrh?table=tblXCfGNUH8if6pC&view=vew5AW58lU

URL 中 table= 后面的那串字符就是 table_id。而 base_token 并不会直接显示在地址栏，需要用飞书开发者工具或 lark-cli 来获取。

（配图：飞书表格 URL 中 table_id 的位置标注）

拿到两个值后，先记录下来，后面写脚本要用。理解一下这两个参数的含义：base_token 是飞书多维表格的唯一标识，相当于表格的「身份证」；table_id 则代表表格文件里的某一张子表。因为一个多维表格可能包含多张子表，同步之前一定要确认 table_id 对应的正是你想写入的目标子表。

至于如何查看 base_token，再补充一个手动方法：在飞书网页版打开多维表格，按 F12 进入开发者工具，切换到 Network 标签，刷新页面，然后找到以 bitable/v1/ 开头的请求，它的 URL 里就有 base_token 参数。当然，最省事的办法还是在 WorkBuddy 里执行 lark-cli base +url-resolve 命令。

七、Python 同步脚本配置指南

这一章将带你完成 Python 同步脚本的完整配置。主要任务有四件事：创建目录、复制脚本、填写 .env 配置文件、安装依赖，最后再跑一遍测试验证。

7.1 新建 scripts 目录和 .env 文件

打开终端，进入项目目录，输入：

cd <你的项目目录>/wewe-rss
mkdir scripts

完成后的项目目录结构大致如下：

wewe-rss/
├── data/                        # wewe-rss 数据库（容器自动创建）
├── docker-compose.local.yml
├── scripts/                     # 本章节创建的 Python 脚本放这里
└── topic-lib/                   # 脚本运行后生成的本地选题库（自动创建）

接着在项目根目录创建一个空白文件 .env（Windows 系统可用 type nul > .env 命令）。后面像 base_token、table_id、chat_id 这类敏感信息都会放在这个文件里。

7.2 创建 build_topic_lib.py

在 scripts 目录下新建 build_topic_lib.py，把完整代码复制进去。这个脚本的作用是：增量抓取 wewe-rss 监控公众号的昨日文章，补充正文文本，保存到本地 SQLite 并导出 Excel/CSV 备份，同时同步到飞书多维表格。

脚本的几个设计约束如下：

- 每天运行一次（建议安排在早上 08:00）
- 只处理每个公众号“昨天”发布的文章
- 只使用 wewe-rss 已有的 RSS 数据，不直接访问微信文章页
- 按文章 ID 在飞书多维表格中更新或插入

配置方面，脚本会优先读取环境变量；如果变量不存在，则从项目根目录的 .env 文件中加载。必填项包括 FEISHU_BASE_URL、FEISHU_BASE_TOKEN、FEISHU_TABLE_ID，如果缺失，启动时就会报错并给出提示。其他可选配置还有 FEISHU_VIEW_ID、FEISHU_TEXT_MAX_LENGTH 等。

代码内部还实现了 HTTP 会话重试机制、SQLite 数据库初始化（自动创建 topic_articles 表和 sync_log 表，并兼容旧表结构补齐 link 列）、以及时间工具等模块。具体代码较长，建议直接复制完整版本并保存运行。

以上配置完成后，执行一次脚本即可测试同步是否正常。