# 四大云平台实测OpenClaw部署，避坑保姆级指南

早上被手机消息提示音吵醒，打开一看，是很久没联系的老铁。他看到我发的内容，对OpenClaw很感兴趣，但苦于没有Mac设备，又担心公司办公电脑里存满核心资料，不方便在本地随意搭建，就想问问能不能在云上部署，哪家靠谱？

把关于OpenClaw部署的各种传闻在脑子里过了一遍。各大云厂商都宣传部署门槛极低，号称零基础即可上手，但我心里总觉得不太踏实。为了给老铁一个可靠答案（纯粹是出于帮忙，绝非本人想蹭热度），我决定亲自把阿里云、腾讯云、火山云、MiniMax这四家主流云平台都部署一遍，摸清哪个好用，也顺便帮大家绕开坑。

这篇文章花了我大约半个月的伙食费，内容非常密集，完整版已同步到飞书文档：https://my.feishu.cn/wiki/HzoTw2DieiEUkDkWEILcLJYWnoc?from=from_copylink

---

【飞书文档内同步】

四大云平台实测OpenClaw部署，避坑保姆级指南

早上被手机消息提示音吵醒，打开一看，是很久没联系的老铁。他看到我发的内容，对OpenClaw很感兴趣，但苦于没有Mac设备，又担心公司办公电脑里存满核心资料，不方便在本地随意搭建，就想问问能不能在云上部署，哪家靠谱？

把关于OpenClaw部署的各种传闻在脑子里过了一遍。各大云厂商都宣传部署门槛极低，号称零基础即可上手，但我心里总觉得不太踏实。为了给老铁一个可靠答案（纯粹是出于帮忙，绝非本人想蹭热度），我决定亲自把阿里云、腾讯云、火山云、MiniMax这四家主流云平台都部署一遍，摸清哪个好用，也顺便帮大家绕开坑。

这篇文章花了我大约半个月的伙食费，内容非常密集，完整版已同步到飞书文档：https://my.feishu.cn/wiki/HzoTw2DieiEUkDkWEILcLJYWnoc?from=from_copylink

---

## 一、先搞定飞书机器人（四家云平台通用）

无论最终选择哪家云厂商，飞书都是国内OpenClaw对接最广泛的通知工具，也是本次部署无法回避的环节，所以得先把飞书端配置好。

### 1、在飞书开放平台创建机器人

前往飞书开放平台：https://open.feishu.cn/

登录成功后，进入开发者后台。

image.png

### 2、新建企业自建应用

image.png

填写相关信息完成创建；

image.png

### 3、添加机器人能力

image.png

### 4、开通消息权限

在权限管理里，启用飞书消息相关权限。点击“批量导入/导出权限”，把下面这段JSON导入；

{
  "scopes": {
    "tenant": [
      "im:message",
      "im:message.p2p_msg:readonly",
      "im:message.group_at_msg:readonly",
      "im:message:send_as_bot",
      "im:resource",
      "contact:user.base:readonly",
      "im:message.group_msg",
      "im:message:readonly",
      "im:message:update",
      "im:message:recall",
      "im:message.reactions:read",
      "docx:document:readonly",
      "drive:drive:readonly",
      "wiki:wiki:readonly",
      "bitable:app:readonly",
      "task:task:read",
      "contact:contact.base:readonly",
      "docx:document",
      "docx:document.block:convert",
      "drive:drive",
      "wiki:wiki",
      "bitable:app",
      "task:task:write"
    ],
    "user": []
  }
}

image.png

开通后权限状态如下图所示；

image.png

### 5、设置事件订阅与回调

image.png

订阅事件时，点击订阅方式旁边的编辑图标，选择“使用长连接接收事件”。

注意：若OpenClaw侧尚未填写App ID与App Secret，保存长连接时大概率会提示“应用未建立长连接”，因为服务端连接尚未建立；

image.png

配置完成后，搜索“接收”相关事件并开通即可；

image.png

到这里事件配置就全部完成了。

image.png

### 6、发布应用版本

最后新建一个版本并发布。

至此飞书端配置全部搞定。

## 二、阿里云ECS部署实操

### 1、购买阿里云实例

https://www.aliyun.com/activity/ecs/clawdbot#J_003


image.png

建议选国外站点，因为阿里云上的OpenClaw版本偏旧，还是2月9日那个版本。

image.png

老用户记得找找优惠券，能省则省。

image.png

进入支付页面，确认订单信息后付款。支付完成，点击进入管理控制台继续操作。

image.png

### 2、安装步骤

进入控制台后，能清晰看到服务器基础信息。

image.png

强烈建议给服务器设置强度高的密码，增强安全性。

image.png

密码设好后，使用阿里云Web终端“Workbench”登录操作。

image.png

进入Workbench后，看到满屏命令行界面，别急，跟着命令走，目标就在前方。

image.png

先在系统中执行下面命令，看看openclaw-gateway是否正常启动：

ps -ef|grep openclaw-gateway

image.png

到这里服务器先搁一边，接下来去阿里云百炼获取APIKey。

### 3、获取APIKey

这一步必不可少。用阿里云服务器，首选阿里云百炼；如果预算充足，也建议使用Claude，毕竟只有Claude才能真正测出OpenClaw的能力边界。

登录地址：https://cn.aliyun.com/benefit/?from_alibabacloud=

image.png

购买完成后，进入控制台，在APIKey里点击生成，

image.png

生成后，复制APIKey，并启用它。

image.png

切回连接服务器的终端，把刚才生成的APIKey贴到下面位置。

注意：有个小坑。如果你用SSH登录服务器，并且以root身份进入，你是找不到.openclaw文件夹的，因为它在admin目录下。只需执行下面命令切回admin用户：

# 切换至admin

su - admin

# 检查是否存在

cd ~ && ls -al

image.png

# 编辑配置文件

vim ~/.openclaw/openclaw.json

把下面的内容完整替换进openclaw.json，同时把YOUR_API_KEY换成你的Coding Plan API Key；

{
  "meta": {
    "lastTouchedVersion": "2026.2.9",
    "lastTouchedAt": "2026-02-10T14:08:39.023Z"
  },
  "wizard": {
    "lastRunAt": "2026-02-10T08:05:20.034Z",
    "lastRunVersion": "2026.2.9",
    "lastRunCommand": "onboard",
    "lastRunMode": "local"
  },
  "auth": {
    "profiles": {
      "alibaba-cloud:default": {
        "provider": "alibaba-cloud",
        "mode": "api_key"
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "bailian": {
        "baseUrl": "https://coding.dashscope.aliyuncs.com/v1",
        "apiKey": "YOUR_API_KEY",
        "api": "openai-completions",
        "models": [
          {
            "id": "qwen3.5-plus",
            "name": "qwen3.5-plus",
            "reasoning": false,
            "input": [
              "text",
              "image"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-max-2026-01-23",
            "name": "qwen3-max-2026-01-23",
            "reasoning": false,
            "input": [
              "text"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-next",
            "name": "qwen3-coder-next",
            "reasoning": false,
            "input": [
              "text"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 262144,
            "maxTokens": 65536
          },
          {
            "id": "qwen3-coder-plus",
            "name": "qwen3-coder-plus",
            "reasoning": false,
            "input": [
              "text"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "MiniMax-M2.5",
            "name": "MiniMax-M2.5",
            "reasoning": false,
            "input": [
              "text"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 1000000,
            "maxTokens": 65536
          },
          {
            "id": "glm-5",
            "name": "glm-5",
            "reasoning": false,
            "input": [
              "text"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "glm-4.7",
            "name": "glm-4.7",
            "reasoning": false,
            "input": [
              "text"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 202752,
            "maxTokens": 16384
          },
          {
            "id": "kimi-k2.5",
            "name": "kimi-k2.5",
            "reasoning": false,
            "input": [
              "text",
              "image"
            ],
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            },
            "contextWindow": 262144,
            "maxTokens": 32768
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "bailian/qwen3.5-plus"
      },
      "models": {
        "bailian/qwen3.5-plus": {},
        "bailian/qwen3-max-2026-01-23": {},
        "bailian/qwen3-coder-next": {},
        "bailian/qwen3-coder-plus": {},
        "bailian/MiniMax-M2.5": {},
        "bailian/glm-5": {}
      }
    }
  }
}

# OpenClaw 云部署全实测：四家平台费用与避坑指南

OpenClaw 近期很火，但不少新手落地时容易卡壳：该选哪家云？安装流程复杂吗？每月大概要花多少钱？我亲身跑通了阿里云、腾讯云、火山云、MiniMax MaxClaw 四条路径，把购买入口、安装细节、飞书打通方式和实际开支都整理出来，供你直接参考。

## 一、阿里云部署实录：从配置到飞书打通

阿里云部署完成后，需要修改配置文件，填入模型和插件字段。可直接复制下方配置片段：

```json
        "bailian/glm-4.7": {},

        "bailian/kimi-k2.5": {}

      }

    }

  },

  "messages": {

    "ackReactionScope": "group-mentions"

  },

  "commands": {

    "native": true,

    "nativeSkills": true

  },

  "cron": {

    "enabled": true

  },

  "hooks": {

    "internal": {

      "enabled": true,

      "entries": {

        "boot-md": {

          "enabled": true

        },

        "command-logger": {

          "enabled": true

        },

        "session-memory": {

          "enabled": true

        }

      }

    }

  },

  "gateway": {

    "port": 11796,

    "mode": "local",

    "bind": "lan",

    "controlUi": {

      "basePath": "baeee18a",

      "allowInsecureAuth": true

    },

    "auth": {

      "mode": "token",

      "token": "e187e68951502801078ea5d32cea04e7"

    },

    "remote": {

      "token": "e187e68951502801078ea5d32cea04e7"

    },

    "reload": {

      "mode": "restart"

    },

    "tailscale": {

      "mode": "off",

      "resetOnExit": false

    },

    "http": {

      "endpoints": {

        "chatCompletions": {

          "enabled": true

        },

        "responses": {

          "enabled": true

        }

      }

    },

    "nodes": {

      "denyCommands": [

        "camera.snap",

        "camera.clip",

        "screen.record",

        "calendar.add",

        "contacts.add",

        "reminders.add"

      ]

    }

  },

  "plugins": {

    "entries": {

      "alibaba-cloud-auth": {

        "enabled": false

      },

      "qqbot": {

        "enabled": true

      },

      "dingtalk": {

        "enabled": true

      },

      "wecom": {

        "enabled": true

      }

    },

    "installs": {

      "qqbot": {

        "source": "path",

        "sourcePath": "/home/admin/qqbot",

        "installPath": "/home/admin/.openclaw/extensions/qqbot",

        "version": "1.4.4",

        "installedAt": "2026-02-10T14:06:13.661Z"

      },

      "dingtalk": {

        "source": "npm",

        "spec": "https://github.com/soimy/clawdbot-channel-dingtalk.git",

        "installPath": "/home/admin/.openclaw/extensions/dingtalk",

        "version": "2.5.1",

        "installedAt": "2026-02-10T14:07:10.219Z"

      },

      "wecom": {

        "source": "path",

        "sourcePath": "/home/admin/openclaw-plugin-wecom",

        "installPath": "/home/admin/.openclaw/extensions/wecom",

        "version": "1.2.1",

        "installedAt": "2026-02-10T14:08:38.715Z"

      }

    }

  }

}
```

官方配置详情可参考：https://help.aliyun.com/zh/model-studio/openclaw-coding-plan

配置完成后，按键盘的 Esc 输入以下命令保存。

:wq

接着执行网关重启命令：

openclaw gateway restart

重启后，可先使用终端进行沟通：

openclaw tui

image.png

### 4、飞书接入

飞书配置可直接跳到第一节查看。飞书配置完毕后，我们让 OpenClaw 自己安装飞书，使用下面一段话和 OpenClaw 进行沟通：

我给你飞书的 App ID : cli_a92**********  和 App Secret : eEOGF********************，你帮我配置 openclaw channels，你配置好告诉我，我来重启网关；

image.png

然后使用命令重启即可：

openclaw gateway restart

### 5、效果演示

如果配置正常，在飞书发布的那一瞬间，就已经通了，现在就可以愉快的沟通啦！

image.png

### 6、成本

本次安装费用如下：

42 元（2 核 2G 的阿里服务器，原价 57 元，减 15 元代金券）+ 7.9 元（阿里 Cloud API 会员）= 49.9 元；

中规中矩，没上 50 元，但安装稍显复杂，没玩过服务器的人稍微有些难度。

## 二、腾讯云部署实录：性价比之选

腾讯云可以说是我买过最多的云服务商，所以当他刚刚上线 OpenClaw 服务器，我就马上入手了一台。

### 1、腾讯云购买通道

先登录：https://cloud.tencent.com/product/lighthouse

找到 OpenClaw 活动进行购买；

image.png

选择立即部署我的 AI 代理；

image.png

这里我们可以直接选择下面两种服务器，如果预算够的话，建议还是要 2 核 4G 的，毕竟有些 OpenClaw 的插件也吃内存，同时这和刚才的阿里服务器一比是不是便宜了很多🤭。

image.png

在选择国外站点时，尽量别选亚洲国家。

image.png

可以加入 1 元/年的 50GB 存储，还是挺划算的；

image.png

支付完成后，等待 1 分钟后，即可进入服务器控制台：

image.png

### 2、腾讯云安装步骤

进入控制台就可以看到正在运行的服务器。

image.png

这里我们需要看一下服务器的防火墙，看是否存在 18789 端口，如果存在，则 OpenClaw 的端口是通常的。

接着我们找到应用管理，这里可以统一配置模型、通道和技能；

image.png

选择模型，这里我选用的是 Moonshot Al（Kimi 国内）和 Kimi K2.5，同时输入 Kimi API。

image.png

image.png

KimiAPI 可以从官网申请 https://platform.moonshot.cn/console/api-keys

image.png

通道我们选择飞书，前提是飞书已经创建好，这里模糊的请看第一节，同样将 App ID 和 App Secret 填入，即可完成通道配置。

image.png

image.png

安装技能这项，我们可以使用 https://clawhub.ai/ 找到最适合你的，进行安装，比如我们安装 “self-improving-agent ”Skill，将名字直接输入，点击安装技能即可。

image.png

安装成功后可以看到最下方已经安装完毕了，

image.png

### 3、效果

这里有一点要注意，如果在沟通的时候出现以下情况：

image.png

我们只需在服务器终端执行以下命令即可；

# AD4KRVDS 是 OpenClaw 返回给飞书的动态码，换成你的即可

openclaw pairing approve feishu AD4KRVDS

image.png

至此腾讯云的安装步骤全部完成，下面我们一起来看看效果。

image.png

### 4、成本

腾讯云说起来成本要低，配置还要高，说实话真不错！

16.5 元/月（199 元/年 2 核 4G 的服务器）+ 10 元的 KimiAPI 费用 = 26.5 元；

成本马上就下来了，如果单看服务器的话，腾讯比阿里便宜 2 倍还多！

## 三、火山云部署实录：配置更高的替代方案

有了腾讯云的前车之鉴，我反而对用火山云部署有了更多的期待，当然成本因素居多🙂。

### 1、火山云购买和配置

进入购买通道：https://www.volcengine.com/activity/clawdbot

image.png

官网给了明确的安装步骤，我用了四步完成了配置和购买。

第一步、选择模板购买

在购买阶段，我们直接使用火山提供应用模板购买，同时选择国外站点，服务器暂时选 2 核 4G 的。

image.png

第二步、选择模型

这里直接可以对 OpenClaw 进行模型配置，我们选择 doubao-seed-2.0-code，然后点击创建 APIKey；同时填写服务器登录密码。

image.png

在 APIKey 管理页面，选择创建 APIKey 即可。

image.png

接着我们点击左边栏的开通管理将所有大模型一键开通。

image.png

然后回到选择模型处，点击右边的刷新，把 APIKey 选好即可。

image.png

第三步、安全策略

输入登录密码和确认密码，同时勾选角色授权，方便后续的升级。

image.png

第四步、高级配置

进入高级配置，这里消息依然选择飞书，同样在第一节配置好飞书后，填入 App ID 和 App Secret；

image.png

至此，我们就可以付费购买服务器了，确认阶段我们就能发现确实有一个月的 Cloud 会员；

image.png

支付完成后我们进入控制台；

image.png

### 第五步、测试服务器终端和飞书

服务器几乎不用做任何调整，点击远程连接；

image.png

选择 ECS Terminal 的 Web 登录入口。

image.png

登录后使用下面命令，开启与 OpenClaw 的沟通模式：

openclaw tui

image.png

目前终端已经可用，接下来我们再用飞书沟通的时候可能会遇到下面的情况；

image.png

还是老规矩，在终端执行通讯命令；

# 8EPTZXQD 是 OpenClaw 返回给飞书的动态码，换成你的即可

openclaw pairing approve feishu 8EPTZXQD

然后我们一起来看看效果，不错已经通了！

image.png

### 2、成本

使用火山云配置 OpenClaw，成本看起来中规中矩，亮点是买服务器搭配 Cloud 会员，不得不说，还得是你呀，哈哈！

64.9 元/月（2 核 4G 的服务器 + 豆包 API），单看服务器的话，虽然费用略高于阿里，但服务器的配置变高了！

## 四、MiniMax 一键安装实录：无需服务器的懒人方案

为啥说 MiniMax 是一键安装，是因为官方自己封装了 OpenClaw 称作 MaxClaw，10 秒钟即可部署完成。

image.png

这里你根本不用买服务器，而且官网赠送每天 200 积分来使用 MiniMax 模型的 API，成本只差一个 39 的会员，可以尝试！

### 1、MaxClaw 部署

登录：https://agent.minimaxi.com/ ，可以从左边栏，或者中间对话框上方的广告中进入 MaxClaw 的部署；

image.png

这里我们需要开通一个入门版的会员才能部署 MaxClaw，点击左下角找到升级按钮；

image.png

选择 39 元的套餐即可；

image.png

点击立即开始；

image.png

MaxClaw 提供了预置的专家配置，大家可以根据自己的要求进行选择；

image.png

选择后等待 1 分钟左右，即可完成创建；

image.png

### 2、配置飞书

这次配置飞书我们只需要提前在根据第 6 节完成飞书配置即可，同样记录飞书应用的 App ID 和 App Secret，然后敲入以下提示词和 MaxClaw 沟通，让他来帮你安装，完成后他会告诉你配置完成，这时候你直接配置飞书的事件订阅即可。

我给你飞书的 App ID: cli_a92**********  和 App Secret：eEOGF********************，你来给我配置好这个通道；

image.png

配置好飞书且发版后，我们尝试连接看看；

image.png

看来是没问题，不过和他多聊了两句后，我也搞清楚了 MaxClaw 的部署逻辑，其实就是统一集群部署；关于每个你的 MaxClaw 能分多少 CPU 和 内存，这就要看并发使用人数了，就目前的测试的速度应该不会比 2 核 2G 的服务器差。

a0852517693ecbbf6a8882a55a7e05ac.jpg

2a4a6c0b5a38ae1ee05b7358f2a03674.jpg

### 3、成本

本次的成本非常明确就是每月 39 元，包含服务器和 MiniMax 2.5 模型的 API 费用，但是由于没有单独服务器这里无法横向比较，但就速度来说不输上面的阿里。

## 五、总结与选型建议

经过一天的测试，总共花费 阿里云 49.9 元，腾讯云 209 元（年费）、火山云 64.9 元、MiniMax 39 元，一圈下来，感觉越部署越轻松，到了 MaxClaw 连服务器都不用维护，动动嘴就给你装好了，对小白非常友好。

下面我做了一个表大家多维度对比一下，来挑选适合自己的部署环境，我呢就先去找人接手了🤣。

| 部署云 | 海外节点 | 选择 | 配置 | 大模型搭配（偏国内） | 部署难度 | 支持自由部署 openclaw | 费用(月) |
|--------|----------|------|------|----------------------|----------|------------------------|----------|
| 阿里云 | 支持 | 2 核 2G | 阿里云百炼 | 中等 | 支持 | ¥49.9 |
| 腾讯云 | 支持 | 2 核 4G | 混元等主流大模型 | 低 | 支持 | ¥26.5 |
| 火山云 | 支持 | 2 核 4G | 豆包、Kimi、DeepSeek、GLM | 低 | 支持 | ¥64.9 |
| MiniMax | 不支持 | 动态分配 | MiniMax | 没难度 | 不支持 | ¥39 |

经过对比，大家心里应该也有数了，肯定有伙伴要问还有好多云服务器可以部署呀，非得这些吗？当然不是，这只是给没玩过云部署的小白玩家一个参考。

这次测试最大的感悟就是空虚感，OpenClaw 出来一个月了，有的大佬都用它打造了自己的个人工作室挣到了去年一年的钱；有的用它赋能团队效能加速工作效率提升好几倍！

部署只是敲门砖，最好带着目的去部署，多去 https://clawhub.ai/ 上找找自己感兴趣的 Skill，想好用 OpenClaw 干什么，这才不会盲目地买台服务器去部署，那点小小的部署成就其实微不足道，您说对不对🙂。