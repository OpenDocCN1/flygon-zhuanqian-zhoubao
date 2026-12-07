# 别只看概念，亲手搭一个MCP Server：最快上手路径

钻研MCP超过100小时后，我终于悟出一个道理：学MCP和学AI编程一样，最有效的方法就是亲手实践，自己搭一个出来。

不打算在这里重复MCP的基础定义。

直接进入正题。我开发并上线了第一个MCP Server，专门为Cursor等AI编程工具提供免费的文生图功能，解决在搭建网站或批量生成SEO文章时找不到合适配图的痛点。

你可能也有同感：Claude 4、Gemini 2.5、DeepSeek R1-0528等模型现在能画出设计感极强的网页界面，但它们本身不是多模态图像模型，所以网站或App需要插图时，只能先用占位图顶着，或者从开源图库找资源——可那些图不但容易加载失败，还经常跟页面主题完全不搭。

我的MCP Server就是要改变这个现状。它能让Cursor、Trae、Claude Code等AI编程助手根据对网站主题的理解，自动调用AI绘图接口，在指定位置生成匹配的配图。

先看一个球鞋交易平台首页的例子👇

![](img/09b8d16733e80b89647ebe354fcdff68.png)

接入我的MCP后，页面变成了这样👇，图片不仅质量上乘，细节上也和描述的球鞋型号完全一致。

![](img/a570b8b328b07e63c3fe55e06bb7fd2c.png)

下面拆解我用Cursor一小时左右完成这个MCP的全过程（你也可以换用自己熟悉的AI编程工具）。

**第一步：收集MCP开发文档**

![](img/acd87167c65e6b48e441babcbe449ae3.png)

MCP是Anthropic在2024年底提出的概念，而大部分主流大模型的训练数据截止于2023年底或2024年中旬，也就是说，绝大多数模型对“什么是MCP”“如何开发MCP”并没有内置认知。

Anthropic官网（https://modelcontextprotocol.io/tutorials/building-mcp-with-llms）提供了开发指南。以我的项目为例，需要获取两份资料：

1、https://modelcontextprotocol.io/llms-full.txt

2、https://github.com/modelcontextprotocol/typescript-sdk/blob/main/README.md

把第一份llm-full.txt下载下来，再根据你选用的技术栈（TypeScript或Python）下载对应的SDK自述文件，将它们放在MCP开发文件夹的根目录里。

![](img/385f98cadbfb7e440805d59eb80d2d5b.png)

**第二步：下达开发指令**

文档准备好后，就可以把需求告诉AI了。在Cursor里开发时，有个关键操作：主动@这两个文件，这样Cursor会调用更多token来充分读取上下文（MCP文档上下文超过10000行，确实很长）。

我的需求描述如下：

请参考 @mcprule.txt @mcprule-ts.txt 这两个文档，帮我开发一个用于网页设计图片生成的MCP服务。

具体场景是：用户在用AI设计网页时，如果页面出现占位图等图片占位，就通过该MCP调用AI绘图模型，生成对应的英文提示词图片，并将图片填充到网站相应区域。

文生图的调用方式如下，注意API密钥由MCP客户端传入，不要硬编码在服务端：

import requests

import json

from PIL import Image

from io import BytesIO

url = 'https://api-inference.modelscope.cn/v1/images/generations'

payload = {

'model': 'MusePublic/489_ckpt_FLUX_1',#ModelScope Model-Id,required

'prompt': 'A golden cat'# required

}

headers = {

'Authorization': 'Bearer API_KEY',

'Content-Type': 'application/json'

}

response = requests.post(url, data=json.dumps(payload, ensure_ascii=False).encode('utf-8'), headers=headers)

response_data = response.json()

image = Image.open(BytesIO(requests.get(response_data['images'][0]['url']).content))

image.save('result_image.jpg')

你可能注意到，我在提示里附了一段示例代码，因为MCP需要调用绘图API，所以你需要自己挑一个大模型，并提供调用示例供AI参考。我这次选用了阿里魔搭社区上的Flux.1模型（https://modelscope.cn/models/MusePublic/489_ckpt_FLUX_1），一方面觉得效果不错，另一方面是希望MCP用户都能免费调用（魔搭社区目前给每个用户每天2000次免费API额度）。

![](img/202d7390d2a9d5cef9d37d59d8bc21d4.png)

**第三步：修Bug与测试**

需求发出后，AI生成的MCP可能完全符合预期，也可能出现各种Bug。这时就用自然语言持续表达你的想法，让AI自测自改即可。

![](img/cae30f594377f9bf15145412d776d2b6.png)

**第四步：打包发布npm包**

开发完成后，你可以把MCP Server写入Mcp Json进行调用，但这里有个小问题。

![](img/6fff8ba522f741a987570ce83bdb1feb.png)

你会看到一行代码是这样的：

"args": ["/Users/alchain/11/MCP_FLUX_WEB/dist/index.js"],

这是本地文件路径。

你当然可以把代码开源到Github，让用户自行下载配置，但体验不够友好。

更好的办法是把MCP Server打包成npm包，相当于把你的资源标准化为一个Node服务，给MCP配上一个公域的“入口”。

同样只需用自然语言表达，例如：

“帮我把这个Node服务打包并上传为npx包。”

在此之前，先去Node官网（https://www.npmjs.com/）注册一个账号，发布时需要登录。

![](img/893aa626793b19a09f87992501fb0583.png)

我发布的MCP Server npm地址是：https://www.npmjs.com/package/@alchain/mcp-flux-web-image-generator

**第五步：配置与使用**

一切就绪后，你就能自己配置这个MCP服务，或者分享给其他人使用。

我开发的MCP Server配置代码如下：

{

"mcpServers": {

"ai-image-generator": {

"command": "npx",

"args": ["@alchain/mcp-flux-web-image-generator@latest"],

"env": {

"MODELSCOPE_API_KEY": "your-modelscope-api-key-here"

}

}

}

API密钥可以通过这个链接获取：ModelScope 魔搭社区（https://modelscope.cn/my/myaccesstoken）

在Cursor里增加MCP的入口如下👇

![](img/522e720340b32079c0f414bc55371f47.png)

点击“New MCP Server”后，可能会出现类似这样的界面👇

![](img/328bd54a2391394e2abd50081fd38da8.png)

看到这些代码不要紧张，直接全选，用cmd+k或ctrl+k，让AI帮你把代码补全就行。

![](img/1d0404f15cdf0159e355ad625efe8198.png)

配置成功后，就能随时用自然语言说出你想要的图片需求，也能让Cursor帮你把图直接配上去。

![](img/136977a8b2a7b02309ee82508ec773ab.png)

文章写得不算短，但实际操作起来很简单。建议你亲自试一遍，跑通之后，你对MCP的理解会提升一个台阶。