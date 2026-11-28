# Coze正式开源！零基础本地搭建完整指南







# 前言

你好，我是XXX。

提到智能体，大部分做AI的朋友应该都听说过Coze（扣子），它目前是国内规模最大的智能体搭建平台。不过刷自媒体时，你可能会遇到某些观点：认为Coze跟真正的智能体没关系，只是人为拼凑出来的工作流。

在我看来，眼下的AI要想具备智能体能力，靠的就是人工搭建工作流。只要能达成目标，不管叫它智能体还是工作流，都无关紧要。

将来AI Agent或许能自行编排流程，但就目前而言，仍离不开人工介入。这也正是扣子、N8N、Dify这类工作流平台得到快速发展的原因。

重点来了：Coze现在开源啦！

![](img/851bb2d0e57e2f13a4f6f5237dc34578.png)

项目采用Apache 2.0开源协议，如果对协议内容不太清楚，可以问问DeepSeek。

![](img/e6e851e0ec01e6e28c67a3786885d8bc.png)

下面我就带大家亲手把Coze装到本地！

# **1.环境要求**

这个项目得跑在Docker里。通俗点说，Docker是个开源平台，能实现应用的自动化部署、运行和管理，把程序以及全部依赖打包进独立、可移植的容器中。

![](img/cc6f406bc6d96d44ceab30659475a1c8.png)

下载页面：https://docs.docker.com/desktop/setup/install/windows-install/

我用的是Windows系统，所以下面全部按Windows来演示。进入上面的网址后，找到红框位置下载Docker，安装完毕即可。

![](img/44bce72c2c45b999ec8074777697e324.png)

# **2.克隆项目**

代码仓库：https://github.com/coze-dev/coze-studio

打开仓库页面。

![](img/27ae898300a00a95cf83a04492e87ac2.png)

电脑装有Git的，可以直接用Git命令把代码拉到本地；没有Git也没关系，直接下载ZIP压缩包解压就行。不管哪种方式，最终都能拿到同样的项目文件。

![](img/b930bc01d67a3ae104d414687d7dfcb9.png)

![](img/d1163f8c8752545570eaae4084a17df8.png)

# **3.配置模型**

Coze Studio是一款基于大语言模型的AI应用开发平台。首次启动开源版之前，必须先在项目里配置模型服务，否则后面新建智能体或工作流时，就无法正常挑选模型。

本篇以火山方舟模型为例，演示如何给Coze Studio配置模型服务。如果你想用OpenAI等其他在线模型服务，请对照模型配置文档正确填写配置文件。

大白话就是：先把大模型配好，否则没法干活。

## **3.1复制大模型配置文件**

进入路径：\coze-studio\backend\conf\model\template

这里Coze内置了多种大模型模板，涵盖豆包、DeepSeek、ChatGPT等。作为演示，我们挑选doubao1.6模型。

把红框标出的文件复制，然后粘贴到上一级目录。

![](img/cdf63af4fa1a81c5e9eaf36bcf876a5f.png)

![](img/21156ff028bddcc3bdd730da0e45649c.png)

用编辑器打开这个文件，没有专业代码编辑器的话，记事本也能打开。

修改并保存以下字段：id、meta.conn_config.api_key、meta.conn_config.model。

![](img/ed3b8c4e344f4e2f42d527b04180318f.png)

id：Coze Studio里的模型ID，由开发者自己定义，必须是非0整数，且在全局唯一。

api_key：在线模型服务的API Key，本示例中对应火山方舟的API Key。

model：在线模型服务的模型ID，本示例中对应火山方舟doubao-seed-1.6接入点的Endpoint ID。

## **3.2获取api_key**

地址：https://console.volcengine.com/auth/login

首先登录火山云平台。

![](img/87b9bf129330eb5b130c4e2e694add4f.png)

登录之后，点击右上角的控制台。

![](img/451f2a81f91f91bfe9538ef89c62506f.png)

接着点击左侧方框进入火山方舟。

![](img/b40aff30661119ab351eaf688e7e79a6.png)

进入后，点击API Key管理。

![](img/1c1d2fb0ae15357b745be2c7b5103daa.png)

然后创建一个API Key。

![](img/335ebdd13c38116a3e7d61a0f0f4ceef.png)

![](img/150b3172bec185b05e58eaeeb233978a.png)

拿到API Key后，复制并粘贴到刚才那个文件的api字段里。

![](img/7452682e1a024a0dea2ba6cf93237580.png)

![](img/cf52122b9b2bd2cba8ba3d75838bd3d7.png)

## **3.3获取Endpoint ID**

依然在火山方舟操作：点击在线推理、自定义推理接入点、创建推理接入点。

![](img/cd7d2cbd417d0dc64ff5407d1e74783a.png)

填上相关信息。

![](img/ba67ea691282f9fd0fec9efe4add4c83.png)

挑选模型时需要实名认证，按指引完成认证就行，模型直接选第一个。

![](img/4753ead98e988c31dd69dd3515a30053.png)

最后点击开通模型并接入。

![](img/23bd85fa2a6d87e6ece3e398b932dacc.png)

然后回到刚才的页面。

![](img/f211b70f6c09a0ced035b283f6ada5da.png)

红框内显示的就是Endpoint ID，复制后粘贴到model ID处即可。

![](img/c0dd6bf11baf9f171083ad1097901fb3.png)

# **4.部署启动**

## **4.1创建环境文件**

来到目录：\coze-studio\docker，右键复制.env.example文件。

![](img/36d11e1300be29eb9728b4562aef99c8.png)

粘贴。

![](img/2f5feaf4a8a235000261c47a8860ed97.png)

把文件重命名为.env。

![](img/035e78bd0f9a12592e00d1bcd2fe2db0.png)

注意，后缀必须是.env。

![](img/c3eccf7888238ea398308331f59d01b4.png)

点击确定，文件就创建好了。

![](img/1b8a0f585c801d4a71c523b56e320aed.png)

## **4.2部署启动**

在当前文件夹打开cmd命令行窗口。

![](img/6b35306721c61c3d24dbb25d58ee2bad.png)

输入命令：docker compose --profile "\*" up -d

![](img/a720c7c94edee7938c67f04573c84e0e.png)

记得先启动Docker。

![](img/10420ab4af8059eb3eccdc3792d37421.png)

实测开启网络加速，部署下载会更顺畅。

![](img/ab63c1bdd7c818b64258f6acf7e98842.png)

首次部署需要等待一段时间，等下载完成并启动服务后，用浏览器访问 http://localhost:8888/ 就能打开Coze Studio了。

![](img/95a444126319f027e2e79e48528571aa.png)

## **4.3报错解决**

我的系统是Windows，启动过程中遇到报错：service "elasticsearch-setup" didn't complete successfully: exit 127。

![](img/da8a95e23f93a2d2f8c7658bc9181b94.png)

通过DeepSeek排查，这是Windows特有的问题。

![](img/3f0e09f573caf473ef2369a8d882adbc.png)

解决办法：进入目录 coze-studio\docker\volumes\elasticsearch，用VS Code（我用的是Cursor）打开红框中的setup_es.sh文件。

![](img/f8d903a7bbab3ecdf8d9e0f58b3f787b.png)

打开后查看右下角，显示的是CRLF，改成LF就能解决了！

![](img/8e0ab6243009ecb783727a54367a0037.png)

实际使用中，目前的开源版本确实精简了不少功能。不过如果你有开发能力，完全可以在这个基础上打造自己想要的东西。正因为开源，我相信会有很多技术大神把Coze玩出花样！

而且现在Coze每天只送500积分，根本不够用，本地部署的Coze非常适合新手拿来练手！

看到这里就给我点个赞吧，你的点赞是我创作的动力。