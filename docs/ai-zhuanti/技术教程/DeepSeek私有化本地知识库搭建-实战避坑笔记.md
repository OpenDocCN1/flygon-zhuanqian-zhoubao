# DeepSeek私有化本地知识库搭建：实战避坑笔记

想在自己的机器上搭建私有化的 DeepSeek 知识库？下面这几个实际遇到的坑和解决办法，能帮你省不少时间。

## 一、WSL2 安装进度卡在 0% 的解决办法

如果你在安装 Windows 子系统时，界面显示“正在安装：适用于 Linux 的 Windows 子系统”却迟迟停留在 0%，不要盲目等待，尝试从 GitHub 直接拉取安装包：

```bash
wsl --install --web-download
```

若卡住的界面是“正在安装：Ubuntu”，则改用下面这条指令：

```bash
wsl --install -d Ubuntu --web-download
```

遇到无响应的安装命令，可以按下 `Ctrl + Pause` 组合键强行中断。

Windows 10 用户可参考这个官方分享链接进行操作：  
https://platform.lingyiwanwu.com/share?shareId=8cf8045c2d48031ae1339646e2a70928b1f6e555aed3c3e29537d4ccf4ce05ed

## 二、ollama 拉取模型越来越慢？试试重新启动下载

使用 `ollama run` 下载大模型时，经常出现开头速度很快，随后越来越慢的情况。

处理方法很简单：先用 `Ctrl + C` 中断当前下载，然后再次执行 `ollama run` 命令，通常就能恢复正常速度并完成拉取。

## 三、xinference 使用 Docker Compose 部署步骤

经过多轮测试验证，以下配置可以正常运行。

第一步：在 xinference 目录下新建一个名为 `docker-compose.yaml` 的文件，粘贴如下内容：

```yaml
version: '3.8'

services:
  xinference:
    image: xprobe/xinference:latest
    container_name: xinference
    volumes:
      - "f:/xinference:/xinference"
    environment:
      - XINFERENCE_HOME=/xinference
    ports:
      - "9997:9997"
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              capabilities: [gpu]
    command: xinference-local -H 0.0.0.0 --log-level debug
```

第二步：在终端中运行以下命令即可后台启动：

```bash
docker-compose up -d
```

按照以上步骤操作，基本就能避开私有化本地知识库搭建中的常见问题。