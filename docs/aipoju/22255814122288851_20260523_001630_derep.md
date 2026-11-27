# 开源语音克隆工具Fish Audio S2，值得一试吗？

想体验零成本声音克隆？开源大模型Fish Audio S2可以帮你实现。它需要本地运行，对硬件要求较高，官方建议显存24G以上。不过我用16G显存加128G内存，在Windows上完整跑通，虽然速度较慢，但各项功能正常。

## **模型文件下载**

先去HuggingFace仓库[https://huggingface.co/fishaudio/s2-pro/tree/main]把模型文件下载到本地。打开Windows命令行，切换到存放模型的文件夹，路径可以参照我的：D:\\大模型\\models\\fishaudios2-pro

![](img/20435742430f713acc14122a8ba0499f.png)

接着执行hd命令，将模型拉取到当前目录：

hd download fishaudio/s2-pro --local-dir .

下载完成后，本地目录结构如图所示。

![](img/c2b46784b698ea5a37bb45cf27ebee3e.png)

## **源代码获取**

前往GitHub项目页[https://github.com/fishaudio/fish-speech]将源码下载到本地。

![](img/736d4ead324f603bdf2c969f058e4bd2.png)

然后在源码根目录下新建checkpoints文件夹，并在其内部创建s2-pro子目录，把下载好的模型文件移入这个s2-pro文件夹中。

![](img/ef6b78e39b478e623bc3276ae7d90809.png)

## **配置pip镜像源**

为加速依赖包下载，建议配置pip国内镜像。在%APPDATA%\\pip\\pip.ini文件中写入镜像地址，若文件或路径不存在，请自行创建。通过CMD执行cd %APPDATA%即可进入该目录（例如我的路径是C:\\Users\\admin\\AppData\\Roaming），然后按如下内容编辑pip.ini：

\[global\]

index-url = https://pypi.tuna.tsinghua.edu.cn/simple/

extra-index-url = https://mirrors.aliyun.com/pypi/simple/

## **环境依赖安装**

以下是环境搭建与依赖安装步骤：

新建Python 3.12虚拟环境：

conda create -n fish-speech python=3.12

激活环境：

conda activate fish-speech

安装ffmpeg，版本至少为4，版本过低会导致后续语音克隆运行异常：

conda install ffmpeg

根据自己的CUDA版本安装GPU相关依赖（可选cu126、cu128、cu129；我的设备CUDA版本为13.2）：

pip install -e .[cu129]

再安装对应CUDA版本的PyTorch：

pip3 install torch torchvision torchaudio torchcodec -f https://mirrors.aliyun.com/pytorch-wheels/cu132

至此部署基本完成，下面的命令可以跳过。我把它们保留下来，是因为官方文档中也有记载：

pip install uv

uv sync --python 3.12 --extra cu129

## **启动网页界面**

运行以下命令启动：

python tools\\run_webui.py

在浏览器打开：[http://127.0.0.1](http://127.0.0.1):7860

上传一段自己录制的九秒音频，然后随意输入一段文本。

![](img/ae42cdaa9acdcde98850f6c66f335bdf.png)

![](img/666be28a4de53b71175fb0ae2e2219c9.png)

查看运行日志显示，合成这段13秒长的语音总共耗时1小时12分37秒，音色带有一点电子音，但整体语调和我的原声非常接近。

## **部署真实感受**

如果你在部署过程中遇到困难，那非常正常，不用太在意。我花了好几天才最终跑通，中间踩过不少坑。更换新的部署环境，大概率还会遇到各种意料之外的问题。