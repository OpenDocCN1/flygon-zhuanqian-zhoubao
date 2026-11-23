# 手把手教你使用OpenClaw搭建多Agents打造你的一人军团

> 来源：[https://my.feishu.cn/docx/T3dQdvUrRoOpNhx9JnFc5yOInPd](https://my.feishu.cn/docx/T3dQdvUrRoOpNhx9JnFc5yOInPd)

> 你好，我是龙哥，AI自动化专家，在线下做过几十场AI提效技术实操培训

[手把手教你白嫖腾讯云服务器并安装OpenClaw和接入飞书机器人](https://my.feishu.cn/wiki/TaF7whlWbiuHFTkS9KIcsb3PnHc?from=from_copylink)有部署过OpenClaw的同学请移步：

依然是保姆级SOP，跟着步骤操作就好，老奶奶都行。

![](img/1d55492ddea9d4a07649cf47ef20e295.png)

# 效果展示

![](img/feed2108bfab85f2a8b2a18db0576a2a.png)

![](img/b16fa07344b2efb6e4e3515f8be81265.png)

![](img/c7604e97672b9fa19067b572a8d180ee.png)

## 多Agents配置流程说明

1.  首先无脑创建6个如下应用

1.  添加主飞书机器人

1.  同时配置多个机器人

1.  开始发布各个机器人版本

1.  后续新增机器人

## 一：首先无脑创建6个应用

如下图：你需要多少个员工，你就加多少个应用，我这里是6个员工，其中：龙_总管 这个机器人是主机器人）

![](img/b0ad277729c8cf3edb15805175c44467.png)

##### 创建应用

打开飞开开放平台：https://open.feishu.cn/app 创建企业自建应用

![](img/6429381b06e55cff7b80304d4661379e.png)

![](img/ba35e0e6e4e96269cefcea2f9c904cdf.png)

##### 获取APPID和 APP Secret

复制AppID和App Secret 备用 （可以放到txt文件里）

![](img/641edac546a3f17dfdaef98a9629199c.png)

##### 添加机器人

点击添加就行，其余动作先不做

![](img/d3cec3163c87f9e18302b9d709217aef.png)

##### 批量导入权限

注意导入时先清空原来的代码，然后复制下面的权限代码

![](img/3ce41720a62613735a565d06757c16a5.png)

批量导入权限

[可复制内容](https://my.feishu.cn/wiki/ZcdMwDywbikbvPkGpEscHp3anZ7#share-O8Y4dRRjBoPkjWxd5GJcJi2InPy)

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

把以上动作重复6遍，获得6个APPID和6个AppSecret，如下图

![](img/b3067d931962f320378b0a2c7fa29043.png)

## 二：添加主飞书机器人

详细也可以参考教程：[手把手教你白嫖腾讯云服务器并安装OpenClaw和接入飞书机器人](https://my.feishu.cn/wiki/TaF7whlWbiuHFTkS9KIcsb3PnHc?from=from_copylink)

##### 配置好模型和通道

![](img/e1920d29e1039778e6e29d0d6f5fef84.png)

##### 设置飞书机器人事件回调

![](img/bbbf6c11bb7d08a6d82b0ab8ac25a7cf.png)

![](img/a508fb1ab2bb04cb656f5b1f2315c12e.png)

![](img/90473bdb7daf13644f76d3720caf2ed1.png)

##### 发布飞书版本

![](img/51ab5dcd6a9182a6ef45fcc02e9ad034.png)

![](img/9c77ff4fa2ad50d12c6507ed9bb28061.png)

##### 测试飞书机器人功能

发布成功后，在飞书搜索小龙虾，比如我使用手机飞书APP

![](img/3621870ac2a73bde8036a7b5d08e98c3.png)

![](img/b62ff9910378a7993a257fc861883b0e.png)

##### 报错了，飞书账号没有添加到openclaw

![](img/e7d26f3c6ef00e95c54b42db8da09098.png)

##### 链接远程服务器后台

![](img/ec5f8775d716801ef9f1909a2e31635f.png)

扫码登录

![](img/29e92279bc39f438bc8e6de63127ac5e.png)

输入飞书授权码，回车

```
openclaw pairing approve feishu 你的授权码
```

![](img/283cd54d7cb6d3c06f4d067d9ab4abb3.png)

##### 再回到飞书APP的小龙虾机器人测试

![](img/702e14d942beb17c966bbd36e55a00f4.png)

测试OK，龙_总管机器人搭建完毕

## 三：同时配置多个机器人

如图我前面创建的机器人：其中**龙_总管**机器人已经配置好了，现在配置其他的机器人。

![](img/16ed8f1599dabf230c26060fbe8163dd.png)

##### 创建子机器人工作空间

创建文件夹，命令行如下workspace-你的助理名字(law)

```
mkdir -p /root/.openclaw/workspace-law
mkdir -p /root/.openclaw/workspace-money
mkdir -p /root/.openclaw/workspace-info
mkdir -p /root/.openclaw/workspace-content
mkdir -p /root/.openclaw/workspace-dev
mkdir -p /root/.openclaw/workspace-ops
```

然后把上面的命令行直接粘贴到OpenClaw服务器环境中，点击回车

![](img/a46c752c79d4f73acf3a3bbdf5a0e8fb.png)

然后刷新看看有没有文件夹生成

![](img/62aff5f9cb00ef470671fa1e23a172f5.png)

##### 配置工作空间

打开文件：/root/.openclaw/openclaw.json，在这里面修改文件

![](img/05ac02d929b35489ab3079067c5f7d7c.png)

注意openclaw.json文件中中四个参数：agents，channels，bindings,tools 需要修改，不懂就直接参考我的配置，但你注意，appId和appsecret需要是你自己的，其余直接搬运我的就行了。

> 直接把下面的内容复制到粘贴到openclaw.json中，然后把必要的appID和appsecret替换掉，其余你可以不变，重要的是先跑通多机器人，后面你自己做差异化，

>

> **注意:只覆盖四个参数：agents，channels，bin**dings,tools，其余内容不要动，

> openclaw.json最好用AI帮你检查，自己修改很容易出错。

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

##### 检查文件配置并重启openclaw

![](img/2d165af9b1cf8ab1976270bcca3614c5.png)

![](img/5d676b951b97a22bc283a6b1e81a873d.png)

按我的截图来检查你的文件配置

配置改完后，重启 Gateway 让配置生效。

##### 查看一下飞书通道状态

```
openclaw channels status --probe
```

![](img/608546b9b25aa735a9b0ee9ab2d5481f.png)

所有的子机器人状态都是running，至此我的子机器人都部署成功了

## 四：开始发布各个机器人版本

##### 给其他机器人配置事件

我前面没有给其他机器人配置事件，现在来开始配置事件

![](img/a934ddc7298f7d10293f79f3109dd48f.png)

![](img/cc99c69f617f151980df3aa133a0a5c9.png)

![](img/0597c05b233dfc787aa4c93bc2c14264.png)

![](img/89ea968ab617a8ea708dad95941db927.png)

点击确认添加之后就去发布版本

![](img/b27650d9663d5e5df31375fdf70b14bb.png)

点击下面保存，然后确认发布即可

查看发布的应用

![](img/550179381d1651fd4edb48e8d050eeae.png)

选择机器人龙_内容，来对话一下，给他人设和身份

我下面的内容是随便写的

![](img/86a3ad17d14d1f043927d85e7d995adb.png)

来看看他的身份

![](img/f3d0b9b33b744beb865085cc59fda7c8.png)

![](img/4e8644f444f6e3e8b1eb5530b739de2f.png)

循环把其他的子机器人也发布一下。

##### 搭建群组

点击加号创建群组

![](img/d6ae24fed633d41bc4db31e4bcff0d39.png)

![](img/229d06590e15573e50e1a382c1b26fdb.png)

![](img/3e6ff50ac1e61def19006d323daf37a9.png)

![](img/2eb8467c04a4237f8985ccb5c4d97a91.png)

![](img/16c3c2e3e659d7a4a701da4b1c59c3db.png)

![](img/465eb54ece0d9237f630a4af1883b590.png)

![](img/8b0fc2990c7421c6425aca83a8219332.png)

![](img/93d3b0377ac0a4952fc304b87eac7a4a.png)

其他的助力机器人都按上面步骤操作上线机器人

![](img/98c2414116013e6b72eaa6e0e0fab9e2.png)

## 五，新增一个AI员工

后续如果要新增AI员工管理人事的

##### 首先在飞书后台 https://open.feishu.cn/app  创建应用

![](img/7aed79210b79f8b42ef8bccccd2e278e.png)

##### 获取APPID和APP Secret

![](img/6799c80a9f45dfa66d2724e09dfa5fc6.png)

##### 和（龙_总管）机器人通话添加新的机器人

```
再添加一个飞书机器人 机器人的
App ID：新应用的APPID
App Secret：新应用的APP Secret
```

![](img/167f2f5469b8f7b40b43cb934b56d593.png)

##### 设置新机器人的一些信息如下图：

```
新机器人账户名称：hr(龙_人事)，创建一个新的agent，工作空间：/root/.openclaw/workspace-hr
```

给到飞书，回车，

> PS: 如果长时间没响应可以去看看腾讯云上看看。我这里确实有创建一个工作空间workspace-hr

![](img/2f4ec2d0d080d0271d72d19ad25b569b.png)

我们把openclaw重启一下吧

```
openclaw gateway restart
```

![](img/304ff12e22abe30108448452a772fed5.png)

##### 设置权限并发布新版本

[💎手把手教你使用OpenClaw和多Agents打造你的一人军团](https://my.feishu.cn/wiki/TkF5wruibiADs4krNubcb9HQnDb#share-CVvgdFBWto3zjJx9falcgUoKnVg)置权限，导入权限，发布版本，参考：

![](img/ea1e2ce00e3261078a29ea6eb9050be6.png)

##### 打开应用并设置应用

![](img/7add4a03038278394b9da241dd50b17d.png)

![](img/ebe5c472e6bcc862c36cb0a5f9e1d97e.png)

##### 把人事龙这个机器人拉入群聊

![](img/3077b5018eb674b4c4839eb8bfc19708.png)

![](img/45029aadcc785d83d4daaf091ed4af0c.png)

![](img/c98707059430acb87cd4d59df2d5d065.png)

至此一人军团搭建完毕，其他的SOUL.md,skill下一篇来分享

## 六：关于我：

为了方便联系，有问题私我

【昵称】龙哥

【所在地区】湖北人在深圳

【介绍】

10年+程序员

头部AI社群文曲星

头部AI社群OpenClaw教练，N8N教练，RPA教练，智能体教练

三件比较有成就的事儿

①公众号副业变现7位数

②公众号单日涨粉4000+，学员3天涨粉2万

③25年组AI线下实操局50场，实操触达人次1000人，12篇AI精华帖