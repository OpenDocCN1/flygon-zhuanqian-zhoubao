# 免费领5000万Tokens！Cherry Studio接入DeepSeek-R1全流程指南







## 第一步：注册PPIO派欧云，领取算力代金券

先在手机端打开派欧云的注册页面：https://ppinfra.com/user/register?invited_by=Z🐧MF8

平台现有限时活动：邀请好友注册并完成实名认证后，邀请方与受邀方均可获得50元代金券，折合约5000万条大模型API调用额度（仅限大模型API服务），仅新用户可参与。

![](img/620c7f7c8555e27a43bd115ad47b7226.png)

## 第二步：在派欧云后台生成API密钥

1. 用电脑浏览器打开PPIO派欧云官网：https://ppinfra.com/

![](img/9e4dad32a5e63c47d708ff868889a3bb.png)

2. 使用注册时的手机号登录，进入API密钥管理页面进行查看与管理。

![](img/79b8f63f037a7075990bf72e7aa39c14.png)

3. 首次登录时系统会自动生成一条默认密钥，你也可以点击“+ 创建”按钮新建密钥。

![](img/e57d23b90661b0913e0f55247e9ba85e.png)

随便设置一个密钥名称，把系统随机生成的密钥字符串复制下来，妥善保存到文档中，后续配置时需要用到。

## 第三步：下载并安装Cherry Studio

Cherry Studio是一款全能型AI助手，目前提供Windows、Linux和MacOS三个版本的电脑客户端，暂未推出手机移动端应用。

官方网站：https://cherry-ai.com/

项目文档：https://docs.cherry-ai.com/

软件下载：https://cherry-ai.com/download

若无法打开官网，可通过百度网盘备用链接下载所需版本：https://pan.baidu.com/s/1EgMxS-pdb4wq1zMdxjHNpw?pwd=mcy2

## 第四步：在Cherry Studio中配置派欧云API

安装完成后，按以下步骤将派欧云的API接入Cherry Studio：

![](img/c7584775be67b1d95150e31048ed48e0.png)

第一步：供应商名称填“派欧云”（也可自定义其他名称）；

![](img/07b9ec0e83f7d6dc8a0449543fc7e349.png)

第二步：供应商类型选择“OpenAI”，点击确定。

第三步：API Key（密钥）从派欧云控制台复制刚才生成的密钥并粘贴进来。（参考派欧云API文档）

第四步：API地址（结尾必须带#符号，可直接复制）：https://api.ppinfra.com/v3/openai/chat/completions#

第五步：点击“添加”，在模型名称栏粘贴以下任一模型ID：

![](disableDownload)

![](img/07cb110913972447cfda37d31a79790f.png)

可选模型列表如下，支持添加多个：

deepseek/deepseek-r1/community  
deepseek/deepseek-v3/community  
deepseek/deepseek-r1  
deepseek/deepseek-v3  
deepseek/deepseek-r1-distill-llama-70b  
deepseek/deepseek-r1-distill-qwen-32b  
deepseek/deepseek-r1-distill-qwen-14b  
deepseek/deepseek-r1-distill-llama-8b  
qwen/qwen-2.5-72b-instruct  
qwen/qwen-2-vl-72b-instruct  
meta-llama/llama-3.2-3b-instruct  
qwen/qwen2.5-32b-instruct  
baichuan/baichuan2-13b-chat  
meta-llama/llama-3.1-70b-instruct  
meta-llama/llama-3.1-8b-instruct  
01-ai/yi-1.5-34b-chat  
01-ai/yi-1.5-9b-chat  
thudm/glm-4-9b-chat  
qwen/qwen-2-7b-instruct  

第六步：填写完成后点击“检查”，出现“连接成功”提示后，回到对话助手界面，点击对话框中的@符号，从列表中选择对应模型，即可将配置好的模型当作聊天好友来使用。

![](img/c123da37584d91bbf568e1af6646ae15.png)

![](img/a85a8ba41563f91bd98e91f806d7e63d.png)

第七步：此外，还可以接入本地知识库，将其用作本地写作助手。

![](img/01cee305840bdc6b28870f342cb3a06d.png)