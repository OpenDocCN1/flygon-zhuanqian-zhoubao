# AI全栈开发：从数据库到上线的实战流程

生成的数据表DDL可能非常多，表与表之间的关系复杂，一眼难以看清管理逻辑。这时候，可以请AI根据DDL直接绘制ER图，直观梳理数据结构：

[PRE0]

[PRE1]mermaid

erDiagram

  users ||--o{ orders : places

  orders ||--|{ order_items : contains

[PRE2]

只需把上一步生成的数据库DDL直接交给AI即可，输入其他文档反而可能导致结果不准确。

## 构建后端接口

当竞品分析文档、需求文档、页面原型和数据库DDL全部到位后，就可以开始开发后端接口了。

我会在项目代码仓库里新建一个markdown文件，把关于这个产品的所有已知文档路径和文本信息整理进去，作为AI的提示词：

[PRE3]

我个人习惯前端用Vue3，后端用Go，并且一直维护一个已经初始化的Go语言脚手架。通常会把脚手架的介绍也放入提示词，确保AI严格遵守我的开发规范。如果没有现成脚手架，可以先跟AI讨论技术方案，也可以直接让AI自行决定。

这个提示词看起来并不长，但它实际上引用了大量文档，上下文非常庞大，所以我一般会使用GPT最新模型的high模式或extra high模式，比如gpt-5.2-codex high来完成。

## 生成接口文档

到生成接口文档这一步，其实非常简单。因为我的后端是基于Go+Gin框架开发的，所有接口都定义在cmd/main.go文件中，所以直接写一个提示词，让AI生成curl版本的接口文档：

[PRE4]

curl -X POST "http://192.168.0.106:9710/api/auth/register" \

     -H "Content-Type: application/json" \

     -d '{

       "username": "testuser",

       "password": "password123",

       "email": "test@example.com"

     }'

[PRE5]json

{

  "username": "testuser",     // string, required, 用户名 (3-50字符)

  "password": "password123",  // string, required, 密码 (6-20字符)

  "email": "test@example.com" // string, required, 邮箱地址

}

[PRE6]json

{

  "code": 200,

  "message": "success",

  "data": {

    "user": {

      "id": 1,

      "uuid": "550e8400-e29b-41d4-a716-446655440000",

      "username": "testuser",

      "email": "test@example.com",

      "phone": "",

      "email_verified": false,

      "phone_verified": false,

      "nickname": "",

      "avatar": "",

      "gender": 0,

      "birthday": null,

      "bio": null,

      "status": 1,

      "role": "user",

      "last_login_at": null,

      "last_login_ip": null,

      "oauth_provider": null,

      "subscription_status": null,

      "subscription_expires_at": null,

      "created_at": "2025-10-28T10:00:00Z",

      "updated_at": "2025-10-28T10:00:00Z"

    }

  }

}

[PRE7]

我本地的codex无法执行curl命令，因此使用Claude Code配合Kimi来生成接口文档。执行完毕后，会得到一个curl版本的接口文档文件，放在docs/prd目录下面。

## 前端页面开发

前端开发的速度会非常快。因为之前那些脏活、累活、容易返工的工作，基本都在文档阶段已经消化掉了。

到这一步，我手里已经有了这些“确定性输入”：

✅ 竞品分析文档（了解别人怎么做、哪里做得好）

✅ 需求文档（功能边界明确，不凭拍脑袋）

✅ 高保真页面原型（清楚页面“应该长什么样”）

✅ 数据库DDL + ER图（数据结构一目了然）

✅ curl版接口文档（接口字段和返回结构已全部定死）

开发时使用的提示词：

[PRE8]

可以把docs目录里的文件复制一份到前端仓库，然后直接引用。

模型选择方面，我通常先用GPT 5.2完成一次性开发，再用Gemini 3 Pro统一优化整站样式，让页面看起来更有设计感。AI执行完之后，简单优化一下，基本上就能运行起来了。

## 使用与修复循环

接下来，就进入了我上一篇文章中讲过的“用 → 发现问题 → 写清楚 → 交给 AI → 验证 → 再用”这个循环。

AI开发出来的产品，尤其是面向用户的产品，最初只能做到60分，里面还有很多细节需要完善，交互也需要调整，这些东西AI是无法感知到的。需要我们亲自作为真实用户，一个功能一个按钮地去点，一步步把流程跑顺、跑通！

我之前在 [AI+产品开发：三天开发的英语网站让我获得了黑客松第四名的成绩，还拿到了2000元的商单](https://egtmutdg24.feishu.cn/docx/T3gbdLgpior5zXxtcUYcjOgZnVg?from=from_copylink) 这篇文章中详细讲过这个流程。

核心就是 用 → 发现问题 → 写清楚 → 交给 AI → 验证 → 再用 这4个步骤，在使用过程中不断发现问题、解决问题，完善网站中的各种细节，直到把主要的影响用户主流程的问题都处理掉。但是总会还有些细节没处理到，也没关系，我们可以先上线，然后用户反馈时及时解决就可以了。

这里有几个示例：

[PRE9]

[PRE10]

[PRE11]

上面这几个问题，都是我在用AI把前端功能开发后，在实际使用时发现的，然后一个一个发给AI让他进行修复。

直到把这些核心流程上的问题都解决了，就可以进入下一步的部署了。

# 部署上线

[【保姆级】神器 宝塔Linux面板，帮你把用AI编程工具开发的网站快速发上线](https://egtmutdg24.feishu.cn/docx/SYKfdy8zooQp61xlKmGcgthenib?from=from_copylink)

[Claude Code+宝塔面板：Nodejs/Next.js 网站上线部署的喂饭级教程，前端后端分分钟搞定！](https://egtmutdg24.feishu.cn/docx/NabXdXqiCoZNtNx7ourci8rWn5c?from=from_copylink)

上线部署的教程我之前写过文章，也在视频号上发过视频教程，大家可以自行去查看，这里不再赘述了。

我使用的部署工具主要是Jenkins的流水线，也是让AI帮我编写的，使用起来很方便，但是配置起来很复杂！有能力的可以自己查找资料配置下。线上环境使用的是nginx+docker。

# 推广与销售