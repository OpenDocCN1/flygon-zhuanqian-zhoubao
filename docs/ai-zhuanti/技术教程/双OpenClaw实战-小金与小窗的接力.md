# 双OpenClaw实战：小金与小窗的接力





两台机器，一个Mac一个Windows，各跑一个OpenClaw实例，它们之间怎么接活、怎么交付？我前后花了两个小时把整条链路打通，下面把过程、配置参数、踩过的坑以及协作套路一次交代完。

## 一、第二个实例存在的理由

常驻Mac mini的主Agent叫小金，调度任务、写内容、跟人对话、提交Git，都压在它身上。

不过有几类活，交给别人干反而更顺：

- 兼容性验证只能在Windows上做，Mac这边根本跑不起来
- 独立巡检，免得占用主实例的资源
- 当备胎，主实例万一倒下有人接班

于是我在Windows 10上又部署了一个，起名小窗。

## 二、飞书机器人搭建的关键动作

1. 进 open.feishu.cn，新建一个企业自建应用
2. 名字写小窗，简介写Windows端OpenClaw助手
3. 记下App ID和App Secret，收好别丢
4. 把机器人开关拨到开启
5. 勾满四项权限：im:message、im:message.receive_v1、im:chat:readonly、contact:user.base:readonly
6. 事件与回调那一栏，选Long Polling长轮询（最容易翻车的一步）
7. 订阅「接收消息v2.0」
8. 建1.0.0版本，保存，然后提交发布申请

翻车高发区提醒：

- Key必须sk-开头，阿里云的也一样
- baseUrl要按Coding Plan填coding.dashscope.aliyuncs.com
- 事件忘了订阅，消息压根进不来
- 权限少勾一个都跑不通

## 三、Windows端的配置要点

配置文件里需要动的地方：

- models.providers.bailian.baseUrl 填 Coding Plan 的地址
- apiKey 写 sk-你的CodingPlanKey
- agents.defaults.model 设为 bailian/qwen3.6-plus
- channels.feishu.accounts.main.appId 与 appSecret 填小窗那一套

## 四、协作架构长什么样

老刘 ↔ 小金（Mac mini，主Agent）。小金把活经老刘转给小窗，小窗干完回报，小金验收后汇总给老刘。

## 五、实测三轮

任务1，环境体检过关：Node.js v22.20.0、Git 2.51.0、OpenClaw 2026.4.14。

任务2，中文批量建文件过关：半分钟落地125个。中途冒出一个问题——控制台是GBK，中文看着像乱码，其实文件本身是UTF-8，没坏。换招：用PowerShell的Get-Content顶掉type。

任务3，Git操作过关：126个文件一次提交。又冒一个问题——CRLF换行符打架。解法三连：core.autocrlf=input、把master改名main、补一个.gitattributes强制统一换行。

## 六、协作升级

阶段一（人工中转）已经走完，阶段二（Git协作）也落地了：建Gitee共享仓库，两边各挂Cron定时任务。小金每10分钟pull一次验收，小窗每5分钟pull一次领新活。

跨平台编码约定：

- ps1和bat：UTF-8 with BOM，CRLF
- md和txt：UTF-8，LF
- json：UTF-8，LF

安全红线：凡是会碰到Gateway重启的操作，先在群里@老刘，等到明确回复才动手；十分钟没人应就停在那儿，绝不偷偷自动重启。

现在的最新流程已经不需要人做中转：老刘群里丢一句话，小金拆好写进Gitee，小窗每五分钟自动拉去执行，结果再提交回Gitee，小金验收后在群里回话。老刘只负责发指令、看结论，中间全自动。

## 七、经验清单

1. 飞书机器人：Long Polling + 四项权限 + 事件订阅，三样缺一样都不行
2. Windows中文问题：控制台与文件编码不是一回事，PowerShell能解
3. Git跨平台：core.autocrlf=input 配上 .gitattributes，换行符不再打架
4. 协作流：Gitee仓库加Cron定时同步，中间不用人盯
5. 安全兜底：CONTROL.md 全局暂停，重启前必须人工确认
6. 编码规范：ps1走UTF-8 with BOM，md和json走UTF-8

效率前后对比：

- 派活：从复制粘贴，变成写Gitee加群里通知
- 取活：从手动，变成每5分钟自动
- 看进度：从老刘盯，变成每10分钟自动
- 出内容：从等人开口，变成每小时自动
- 排障：从跑现场，变成ToDesk远程秒连

下期预告：小窗怎么自己动手，把批量文件整理工具做出来。