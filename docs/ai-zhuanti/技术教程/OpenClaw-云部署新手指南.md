# OpenClaw 云部署新手指南





## 部署路线一：腾讯云 Lighthouse 轻量服务器

**OpenClaw(Clawdbot) 已经可以在该平台首发使用。**  
它可对接企业🛰️、🐧、钉钉、飞书等常见 IM。  
用 Lighthouse 来跑，主要有这些好处：

✅ 上手快：不用折腾复杂参数，迅速跑起来  
✅ 长期在线：全天候待命，随时接收问题  
✅ 环境独立：隔离运行，本地资料更放心  

个人看法：说到底是买云服务器，外面只是包了一层。  
信息出处：[https://cloud.tencent.com/act/pro/lighthouse-moltbot](https://cloud.tencent.com/act/pro/lighthouse-moltbot)

![image.png](img/64e83a02a8da6792f2ea5a1c81bc3ca0.png)

### 1.1 开一台 Lighthouse，新手也能直接上手

*   🔥🔥🔥[玩转OpenClaw｜云上OpenClaw(Clawdbot)一键秒级部署指南](https://cloud.tencent.com/developer/article/2624003)

买一台 Lighthouse 实例即可快速部署，不需要复杂设置，零基础也能操作。

*   访问入口：[https://cloud.tencent.com/act/pro/lighthouse-moltbot](https://cloud.tencent.com/act/pro/lighthouse-moltbot)

*   必须是新用户，否则无法购买

    ![222.png](img/67ca8844db0b3e2d323835b482dc0bc4.png)  

*   如果此前买过 2c2g，就不能再买

![111.png](img/f15c3a795d4a22a4094a9c58b7944d58.png)  

*   可选方案只有 188 元/年，配置限定为 2 核 4G

    ![3333.png](img/4f85eb36de042079563facfc237731f6.png)  

### 1.2 调整 SSH 端口，减少被反复爆破的风险

相关代码可复制使用。

```

```

### 1.3 防火墙设置：停用 22 端口，放行 666 端口

![44444.png](img/01e2826dd42d83c9106ce69a0839b6ba.png)  

补充：  
如果服务器上还有其他业务，可以直接重装现有的 Lighthouse 实例。  
在重装页面里，选择“使用应用模板 > AI智能体 > OpenClaw（Clawdbot）”，登录凭证选“重装后设置”。

### 1.4 挑选模型

进入腾讯云控制台，找到已经部署 OpenClaw 的 Lighthouse 实例（也就是刚购买的服务器）。  
点进去后进入实例管理页。![b19570e84f16688e85083a15f6d54d39.png](img/c2c1e6fed9ba7980eaef5ebd96662f26.png)  

切到“应用管理”标签页，会看到对应界面：

这里我选用的是 DeepSeek（深度求索）

## 1.2 对接飞书

*   前往飞书开放平台，新建“企业自建应用”  

    [https://open.feishu.cn/app?lang=zh-CN![c457b109b94ae75e1fe01f3bf44491cb.png](img/2ff233f1ce021d9ba89d2c59290e96a6.png)](https://open.feishu.cn/app?lang=zh-CN)  

*     

*   添加机器人

*   ![0aa76559222792d1e295ca59b8e675ba.png](img/8e972e5c448f190364109344d1f0bdcd.png)  

*   获取 AppID 与 AppSecret

在左侧菜单里找到“凭据与基础信息”，进入后查看。  
页面里会有“App ID”和“App Secret”，点右侧复制，先存到记事本或备忘录（注意别外泄）。  
后面配置时还会用到。

![8888.png](img/ededea5d2fdff77c596fb18a575757cd.png)  

#### 1.2.2 通道设置（填写飞书机器人 App ID 和 App Secret）

#### 1.2.3 飞书机器人配置细节

*   事件设置

打开飞书应用管理页，在左侧找到“事件与回调”，进入页面。  
在“事件配置”标签里选择“长连接接收事件”，然后保存。

原理：

![图片.png](img/19b36a4a101167b94454921a8a8c22de.png)  

再点“事件配置”里的“添加事件”，  
在列表里搜索并添加“接收消息”，点“确认添加”，  
按提示把权限开通即可。

*   回调设置

进入“事件与回调-回调配置”，订阅方式选“使用长连接接收回调”，  
点保存就行，不需要再填其他地址，配置会自动生效。

#### 1.2.4 权限设置

*   在飞书应用管理页，左侧进入“权限管理”，点“批量导入权限”，会弹出导入窗口

*   把下面代码复制进去，替换弹窗里原有的 JSON，点“下一步，确认新增权限”，再点“申请开通”，确认后等权限导入完成

*   格式化

```

```

![8cfb5050d03583f5ee02c7476eee23c6.png](img/5a97c6e48c029d5416f6486c8a7c8940.png)  

### 1.2.5 开始和飞书机器人对话

前面步骤完成后，就可以私聊飞书机器人了。  
第一次聊天可能会报错：  

![image (1).png](img/9c1f1be24ffa0c4c0b5b2bba71d81827.png)  

打开：  

[https://open.feishu.cn/app](https://open.feishu.cn/app)

*   1.

    **查看权限列表**：

*   系统会列出需要授权的范围

*   主要是 `contact:contact.base:readonly`（联系人基础信息只读权限）

*   1.

    点击“同意授权”按钮

*   2.

    **完成授权**后，页面会自动跳转

#### 飞书机器人（小王同学的产品愿景助手）能否加进群聊

目前还不行，因为缺少企业认证后的对外发布能力，先不展开。

## 1.2 对接 🐧

*   到 [https://q.qq.com/](https://q.qq.com/) 注册

*   设置超级管理员

*   需要人脸识别

*     

*   新建一个 🐧Bot 机器人

*   在 🐧 机器人管理页拿到当前机器人的 AppID 和 AppSecret，复制后存到记事本或备忘录（注意数据安全，别泄露）

## 参考资料

*   修改 SSH 端口的方法

*   [https://cloud.tencent.com/developer/article/2404379](https://cloud.tencent.com/developer/article/2404379)

*   快速部署指南

*   [https://cloud.tencent.com/developer/article/2624003](https://cloud.tencent.com/developer/article/2624003)

*   在云上快速接入 OpenClaw(Clawdbot) 到飞书的说明

*   [https://cloud.tencent.com/developer/article/2626151](https://cloud.tencent.com/developer/article/2626151)

*   为应用开启对外共享能力

*   [https://open.feishu.cn/document/develop-robots/add-bot-to-external-group](https://open.feishu.cn/document/develop-robots/add-bot-to-external-group)

*   在云上快速接入 OpenClaw(Clawdbot) 到 🐧 的说明

*   [https://cloud.tencent.com/developer/article/2626045](https://cloud.tencent.com/developer/article/2626045)