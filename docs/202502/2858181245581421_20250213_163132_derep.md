# 一台电脑装下 DeepSeek：Ollama 上手记







这回换个玩法，把大模型搬到本地试一试。注意，只是走一遍安装流程找找感觉，真到生产环境，我依然会选 API 或者网页端。

要让 DeepSeek 在本机转起来，得先有 Ollama 打底。这是一款开源的大语言模型服务工具，专门把“本地跑 LLM”这件事变简单。

![](img/906d80a3053d3f511606def45ddcbacf.png)

## 1、先把 Ollama 装上

先确认自己用的是哪套系统，再去挑对应的安装包。

官方下载入口

[https://ollama.com/download](https://ollama.com/download)

## 2、再把 deepseek-r1 拉下来

模型有多个参数档位，按机器的“体质”来挑就行：内存和显卡一般的，7B 或 1.5B 足够；机器够猛，直接上 32B 也不虚。

![](img/55fd120e8ea0e67ec83f4b2b6a72c081.png)

模型仓库在这里翻

[https://ollama.com/search](https://ollama.com/search)

![](img/c83d1fe946adb76edb7b39c2f6d19f75.png)

拿 1.5B 举例，一行命令即可跑起来：

ollama run deepseek-r1:1.5b

![](img/bc4da7c40ce723fddcf2e13059afb611.png)

装好之后，就可以开始发问了。

![](img/ac38cecaf38d308c3d270f45493c159a.png)

## 3、想要网页式对话（可选）

给 Chrome 装上 page-assist 插件，聊天窗口直接开在浏览器里。

page-assist 项目地址

[https://github.com/n4ze3m/page-assist](https://github.com/n4ze3m/page-assist)

![](img/b614da0a34388b5959ffeca0166a8c5a.png)

## 4、MacOS 用户：三行命令走完全程

我这台是 MacOS，brew 早就备好了，于是全程交给它来装 Ollama。再强调一次，本地这套只是玩票性质，不承接真实业务。

brew install ollama

ollama serve

ollama run deepseek-r1:1.5b

第一行负责把 Ollama 抓下来。

第二行让 Ollama 服务启动，它得在后台一直待着，不能关。

第三行是下载并运行 DeepSeek：记得另开一个终端窗口来敲这条命令。

我选的是 1.5b 档，体积在 1.1G 上下。