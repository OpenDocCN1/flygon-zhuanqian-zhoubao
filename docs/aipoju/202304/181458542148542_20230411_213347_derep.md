# ChatGLM-6B离线部署实操指南

先看效果：![](img/c31951dc39401ea5308aabcaf2a1dab9.png)

说说部署时踩过的坑：显存太小根本加载不了模型，期间换了不少块显卡，最后还是力不从心，确实挺“烧钱”的！>-<

模型介绍：

这是清华大学THUDM团队开源的ChatGLM-6B，一款能够直接部署到个人电脑上的中英双语对话模型，断网之后照样可以和AI畅聊。它基于General Language Model (GLM)架构，参数量达到62亿，经过大约1万亿个中英文标识符的双语训练，再通过监督微调、反馈自助和人类反馈强化学习等方式优化，生成的回答非常贴近人类偏好。得益于模型量化技术，普通消费级显卡也能跑起来，INT4量化等级下最低只需6GB显存即可实现本地部署。

部署流程：

### 第一步：安装Python
安装细节这里就不赘述，具体步骤可以参考这篇文章：初入Python，不得不做的事。

### 第二步：下载模型包
模型下载地址：huggingface.co/THUDM/chatglm-6b/tree/main

把全部文件下载到本地。如果单个模型文件超过1GB，下载速度较慢，可以改用清华大学提供的云盘链接：cloud.tsinghua.edu.cn/d/fb9f16d6dc8f482596c2/。下载完成后，将所有文件放入名为chatglm-6b的文件夹中。

### 第三步：下载程序包
程序代码地址：github.com/THUDM/ChatGLM-6B

把第二步下载好的模型包，放进ChatGLM-6B-main这个目录里面。

### 第四步：安装依赖并启动
进入ChatGLM-6B-main目录，在顶部地址栏输入cmd打开命令行窗口，依次输入以下命令安装所需依赖：
pip install -r requirements.txt
pip install gradio

安装完成后，运行web_demo.py，然后把程序输出信息中红框标注的网址复制到浏览器，就可以开始使用了。

### 注意事项
1、若出现"Could not find module 'nvcuda.dll'"报错，或者Mac系统提示"RuntimeError: Unknown platform: darwin"，请打开并编辑web_demo.py文件，把其中所有的THUDM/chatglm-6b替换为chatglm-6b。

2、项目默认采用FP16模式运行，该模式需要12GB以上的显卡才能正常工作，所以如果你的显存不足，需要手动修改代码进行调整。