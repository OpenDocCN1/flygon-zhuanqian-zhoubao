# OpenClaw多Agent实操指南：打造你的AI“一人军团”

大家好，我是龙哥，专注AI自动化领域，线下已开展几十场AI提效技术实操培训。

如果你还没有搭建过OpenClaw，建议先阅读《如何零成本获取腾讯云服务器、安装OpenClaw并接入飞书机器人》这篇基础教程；如果你已经完成部署，那么下面的内容就是为你准备的进阶指南。

整套流程采用保姆级SOP设计，照着步骤操作即可，就算不懂技术的老年人也能轻松上手。

![](img/1d55492ddea9d4a07649cf47ef20e295.png)

# 效果呈现

![](img/feed2108bfab85f2a8b2a18db0576a2a.png)

![](img/b16fa07344b2efb6e4e3515f8be81265.png)

![](img/c7604e97672b9fa19067b572a8d180ee.png)

## 多Agent配置全流程

整体配置可以拆解为以下五个核心环节：

1. 批量创建飞书应用  
2. 搭建主飞书机器人  
3. 并行配置多个机器人  
4. 发布各机器人版本  
5. 后续新增机器人  

## 第一步：批量建立飞书应用

你打算配置几个AI员工，就需要创建对应数量的应用。示例中我们设置6个员工，其中“龙_总管”承担主机器人的角色。

![](img/b0ad277729c8cf3edb15805175c44467.png)

### 在飞书开放平台创建应用

访问飞书开放平台：https://open.feishu.cn/app，创建一个企业自建应用。

![](img/6429381b06e55cff7b80304d4661379e.png)

![](img/ba35e0e6e4e96269cefcea2f9c904cdf.png)

### 获取凭证信息

复制生成的AppID和AppSecret，建议将其暂存到文本文件中，以备后用。

![](img/641edac546a3f17dfdaef98a9629199c.png)

### 添加机器人

点击“添加机器人”即可，其余设置暂时跳过。

![](img/d3cec3163c87f9e18302b9d709217aef.png)

### 批量导入权限代码

导入权限前，请先清空现有代码，然后粘贴下方提供的权限代码块。

![](img/3ce41720a62613735a565d06757c16a5.png)

批量导入权限

[可复制内容](https://my.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-O8YdRRjBoPkjWxd5GJcJi2InPy)

```
{    &quot;scopes&quot;: {
        &quot;tenant&quot;: [
          &quot;aily:file:read&quot;,
          &quot;aily:file:write&quot;,
          &quot;application:application.app_message_stats.overview:readonly&quot;,
          &quot;application:application:self_manage&quot;,
          &quot;application:bot.menu:write&quot;,
          &quot;cardkit:card:write&quot;,
          &quot;contact:contact.base:readonly&quot;,
          &quot;contact:user.employee_id:readonly&quot;,
          &quot;corehr:file:download&quot;,
          &quot;docs:document.content:read&quot;,
          &quot;event:ip_list&quot;,
          &quot;im:chat&quot;,
          &quot;im:chat.access_event.bot_p2p_chat:read&quot;,
          &quot;im:chat.members:bot_access&quot;,
          &quot;im:chat:readonly&quot;,
          &quot;im:message&quot;,
          &quot;im:message.group_at_msg:readonly&quot;,
          &quot;im:message.group_msg&quot;,
          &quot;im:message.p2p_msg:readonly&quot;,
          &quot;im:message:readonly&quot;,
          &quot;im:message:send_as_bot&quot;,
          &quot;im:resource&quot;,
          &quot;sheets:spreadsheet&quot;,
          &quot;wiki:wiki:readonly&quot;
        ],
        &quot;user&quot;: [
          &quot;aily:file:read&quot;,
          &quot;aily:file:write&quot;,
          &quot;contact:contact.base:readonly&quot;,
          &quot;im:chat.access_event.bot_p2p_chat:read&quot;
        ]
      }
    }
```

![](img/d29b736cc0d303c7f4f26301a15ca8d9.png)

![](img/8ef230cc6a02e5328b525f2a6d501be9.png)

将上述操作完整重复六遍，最终你会得到6组APPID和对应的AppSecret，如图所示：

![](img/b3067d931962f320378b0a2c7fa29043.png)

## 第二步：配置主飞书机器人

更详细的背景操作可参考：《零成本搭建腾讯云服务器并部署OpenClaw、接入飞书机器人完整教程》。

### 配置模型与通道

![](img/e1920d29e1039778e6e29d0d6f5fef84.png)

### 设置飞书机器人事件回调

![](img/bbbf6c11bb7d08a6d82b0ab8ac25a7cf.png)

![](img/a508fb1ab2bb04cb656f5b1f2315c12e.png)

![](img/90473bdb7daf13644f76d3720caf2ed1.png)

### 发布飞书应用版本

![](img/51ab5dcd6a9182a6ef45fcc02e9ad034.png)

![](img/9c77ff4fa2ad50d12c6507ed9bb28061.png)

### 功能测试

发布成功后，在飞书中搜索“小龙虾”（示例中使用手机端飞书APP）进行测试。

![](img/3621870ac2a73bde8036a7b5d08e98c3.png)

![](img/b62ff9910378a7993a257fc861883b0e.png)

### 若遇报错：飞书账号未加入OpenClaw

![](img/e7d26f3c6ef00e95c54b42db8da09098.png)

### 链接远程服务器后台

![](img/ec5f8775d716801ef9f1909a2e31635f.png)

扫码完成登录。

![](img/29e92279bc39f438bc8e6de63127ac5e.png)

输入飞书授权码后按回车键。

```
openclaw pairing approve feishu 你的授权码
```

![](img/283cd54d7cb6d3c06f4d067d9ab4abb3.png)

### 最终验证

回到飞书APP中的“小龙虾”机器人再次测试，一切正常则表示主机器人“龙_总管”已成功搭建。

![](img/702e14d942beb17c966bbd36e55a00f4.png)

## 第三步：同时配置多个机器人

前面创建的机器人中，主机器人“龙_总管”已经配置完成，现在开始设置其余辅助机器人。

![](img/16ed8f1599dabf230c26060fbe8163dd.png)

### 建立子机器人工作空间

创建文件夹，命名方式为workspace-你的助理名称（示例使用law）。

```
mkdir -p /root/.openclaw/workspace-law
mkdir -p /root/.openclaw/workspace-money
mkdir -p /root/.openclaw/workspace-info
mkdir -p /root/.openclaw/workspace-content
mkdir -p /root/.openclaw/workspace-dev
mkdir -p /root/.openclaw/workspace-ops
```

将上述命令直接粘贴到OpenClaw所在的服务器环境中，按回车执行。

![](img/a46c752c79d4f73acf3a3bbdf5a0e8fb.png)

刷新页面，查看对应文件夹是否已生成。

![](img/62aff5f9cb00ef470671fa1e23a172f5.png)

### 修改配置文件

打开文件：/root/.openclaw/openclaw.json，在此处进行修改。

![](img/05ac02d929b35489ab3079067c5f7d7c.png)

需要重点调整四个参数：agents、channels、bindings、tools。如果不清楚如何填写，可以直接参考示例配置，但务必将appId和appsecret替换为你自己的，其余部分可以直接沿用。

> 把以下内容复制并粘贴到openclaw.json中，只替换必要的appID和appsecret，其余保持不变。关键是先让多机器人跑通，随后再进行个性化调整。

> **重要提醒：仅覆盖agents、channels、bindings、tools四个字段，其余内容不要修改。**

> 建议使用AI工具帮你检查openclaw.json，手动修改JSON格式非常容易出错。

[可复制内容](https://my.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-RTXqdG4ZtoNkhvxqUnAcHeALnlg)

```

  &quot;agents&quot;: {
   &quot;list&quot;: [
      {
        &quot;id&quot;: &quot;main&quot;,
        &quot;default&quot;: true,
        &quot;name&quot;: &quot;龙_总管&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace&quot;
      },
      {
        &quot;id&quot;: &quot;law&quot;,
        &quot;name&quot;: &quot;龙_法务&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-law&quot;
      },
      {
        &quot;id&quot;: &quot;money&quot;,
        &quot;name&quot;: &quot;龙_财务&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-money&quot;
      },
      {
        &quot;id&quot;: &quot;info&quot;,
        &quot;name&quot;: &quot;龙_资讯&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-info&quot;
      },
      {
        &quot;id&quot;: &quot;content&quot;,
        &quot;name&quot;: &quot;龙_内容&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-content&quot;
      },
      {
        &quot;id&quot;: &quot;dev&quot;,
        &quot;name&quot;: &quot;龙_开发&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-dev&quot;
      },
      {
        &quot;id&quot;: &quot;ops&quot;,
        &quot;name&quot;: &quot;龙_运营&quot;,
        &quot;workspace&quot;: &quot;/root/.openclaw/workspace-ops&quot;
      }
    ]
  },
  &quot;channels&quot;: {
    &quot;feishu&quot;: {
      &quot;enabled&quot;: true,
      &quot;dmPolicy&quot;: &quot;open&quot;,
      &quot;groupPolicy&quot;: &quot;open&quot;,
        &quot;accounts&quot;: {
        &quot;main&quot;: {
          &quot;appId&quot;: &quot;机器人的APPID&quot;,
          &quot;appSecret&quot;: &quot;机器人的APPSecret&quot;
        },
        &quot;law&quot;: {
           &quot;appId&quot;: &quot;机器人的APPID&quot;,
          &quot;appSecret&quot;: &quot;机器人的APPSecret&quot;
        },
        &quot;money&quot;: {
          &quot;appId&quot;: &quot;机器人的APPID&quot;,
          &quot;appSecret&quot;: &quot;机器人的APPSecret&quot;
        },
        &quot;info&quot;: {
         &quot;appId&quot;: &quot;机器人的APPID&quot;,
         &quot;appSecret&quot;: &quot;机器人的APPSecret&quot;
        },
        &quot;content&quot;: {
         &quot;appId&quot;: &quot;机器人的APPID&quot;,
         &quot;appSecret&quot;: &quot;机器人的APPSecret&quot;
        },
         &quot;dev&quot;: {
          &quot;appId&quot;: &quot;机器人的APPID&quot;,
          &quot;appSecret&quot;: &quot;机器人的APPSecret&quot;
        },
        &quot;ops&quot;: {
          &quot;appId&quot;: &quot;机器人的APPID&quot;,
          &quot;appSecret&quot;: &quot;机器人的APPSecret&quot;
        }
      }
    }
  },
  &quot;bindings&quot;: [
     { &quot;agentId&quot;: &quot;main&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;main&quot; } },
    { &quot;agentId&quot;: &quot;law&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;law&quot; } },
    { &quot;agentId&quot;: &quot;money&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;money&quot; } },
    { &quot;agentId&quot;: &quot;info&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;info&quot; } },
    { &quot;agentId&quot;: &quot;content&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;content&quot; } },
    { &quot;agentId&quot;: &quot;dev&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;dev&quot; } },
    { &quot;agentId&quot;: &quot;ops&quot;, &quot;match&quot;: { &quot;channel&quot;: &quot;feishu&quot;, &quot;accountId&quot;: &quot;ops&quot; } }
  ],
  &quot;tools&quot;: {
    &quot;agentToAgent&quot;: {
      &quot;enabled&quot;: true,
        &quot;allow&quot;: [&quot;main&quot;, &quot;law&quot;, &quot;money&quot;, &quot;info&quot;, &quot;content&quot;, &quot;dev&quot;, &quot;ops&quot;]
    }
  }

```

##### 核对配置文件并重启 OpenClaw
![](img/2d165af9b1cf8ab1976270bcca3614c5.png)
![](img/5d676b951b97a22bc283a6b1e81a873d.png)
对照下方截图，核查你的配置文件是否正确
配置保存之后，重启 Gateway 使其生效

##### 查看飞书频道运行状态
```
openclaw channels status --probe
```
![](img/608546b9b25aa735a9b0ee9ab2d5481f.png)
每个子机器人都显示 running，至此我的子机器人全部部署完毕

## 四：启动各机器人版本的发布
##### 为其他机器人添加事件订阅
此前我未为其他机器人配置事件，现在开始补充设置
![](img/a934ddc7298f7d10293f79f3109dd48f.png)
![](img/cc99c69f617f151980df3aa133a0a5c9.png)
![](img/0597c05b233dfc787aa4c93bc2c14264.png)
![](img/89ea968ab617a8ea708dad95941db927.png)
点击确认添加后，即可进入发布流程
![](img/b27650d9663d5e5df31375fdf70b14bb.png)
保存设置后，点击确认发布
查看已发布的应用
![](img/550179381d1651fd4edb48e8d050eeae.png)
挑选机器人“龙_内容”进行对话，为其设定人设与身份
下方示例内容仅供参考，可随意填写
![](img/86a3ad17d14d1f043927d85e7d995adb.png)
查看其身份信息
![](img/f3d0b9b33b744beb865085cc59fda7c8.png)
![](img/4e8644f444f6e3e8b1eb5530b739de2f.png)
重复上述步骤，将其余子机器人逐一发布

##### 建立群组
点击“+”号新建群聊
![](img/d6ae24fed633d41bc4db31e4bcff0d39.png)
![](img/229d06590e15573e50e1a382c1b26fdb.png)
![](img/3e6ff50ac1e61def19006d323daf37a9.png)
![](img/2eb8467c04a4237f8985ccb5c4d97a91.png)
![](img/16c3c2e3e659d7a4a701da4b1c59c3db.png)
![](img/465eb54ece0d9237f630a4af1883b590.png)
![](img/8b0fc2990c7421c6425aca83a8219332.png)
![](img/93d3b0377ac0a4952fc304b87eac7a4a.png)
其余协助机器人也参照上述步骤完成上线
![](img/98c2414116013e6b72eaa6e0e0fab9e2.png)

## 五：增加一位 AI 员工
如需后续新增负责人事管理的 AI 员工

##### 第一步：在飞书开发者后台 https://open.feishu.cn/app 创建应用
![](img/7aed79210b79f8b42ef8bccccd2e278e.png)

##### 第二步：获取 APP ID 与 APP Secret
![](img/6799c80a9f45dfa66d2724e09dfa5fc6.png)

##### 第三步：与（龙_总管）机器人对话，添加新机器人
```
再添加一个飞书机器人 机器人的
App ID：新应用的APPID
App Secret：新应用的APP Secret
```
![](img/167f2f5469b8f7b40b43cb934b56d593.png)

##### 第四步：按下图设置新机器人信息
```
新机器人账户名称：hr(龙_人事)，创建一个新的agent，工作空间：/root/.openclaw/workspace-hr
```
将信息输入飞书后回车确认

> 温馨提示：若长时间无响应，可前往腾讯云查看。我本人已创建一个工作空间 workspace-hr
![](img/2f4ec2d0d080d0271d72d19ad25b569b.png)
现在重启 OpenClaw
```
openclaw gateway restart
```
![](img/304ff12e22abe30108448452a772fed5.png)

##### 第五步：配置权限并发布新版本
关于权限设置、权限导入及版本发布，可参考：
[💎手把手教你使用OpenClaw和多Agents打造你的一人军团](https://my.feishu.cn/wiki/TkF5wruibiADs4krNubcb9HQnDb#share-CVvgdFBWto3zjJx9falcgUoKnVg)
![](img/ea1e2ce00e3261078a29ea6eb9050be6.png)

##### 第六步：打开应用并完成设置
![](img/7add4a03038278394b9da241dd50b17d.png)
![](img/ebe5c472e6bcc862c36cb0a5f9e1d97e.png)

##### 第七步：将人事龙机器人拉入群聊
![](img/3077b5018eb674b4c4839eb8bfc19708.png)
![](img/45029aadcc785d83d4daaf091ed4af0c.png)
![](img/c98707059430acb87cd4d59df2d5d065.png)
至此，一人军团已搭建完成。其余 SOUL.md 与 skill 的内容，将在下一篇分享

## 六：关于我
如需联系或有问题，欢迎私信
【昵称】龙哥
【所在地】湖北，现居深圳
【个人简介】
10 年以上开发经验
头部 AI 社群“文曲星”
头部 AI 社群 OpenClaw 教练、N8N 教练、RPA 教练、智能体教练
三项主要成就：
① 公众号副业变现七位数
② 公众号单日增粉 4000+，学员三天涨粉 2 万
③ 25 年组 AI 线下实操局 50 场，线下触达人次 1000 人，发布 12 篇 AI 精华帖