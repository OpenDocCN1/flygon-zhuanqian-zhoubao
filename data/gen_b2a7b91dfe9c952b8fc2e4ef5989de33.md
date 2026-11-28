# n8n 生图实操：即梦、ComfyUI、Liblib 三条路全拆解

先把一段数据清洗的代码摆在前面。它的作用是从返回结果里取出宽和高，把非数字字符全部剔掉后转成整数，再限制在合理区间内并按 64 对齐，最后连同中文提示词一起塞回 json。

```javascript
const iw = it.json?.output?.image_width;

const ih = it.json?.output?.image_height;

const toInt = (s, def) => {

  const n = Number(String(s ?? '').replace(/[^\d.-]/g, ''));

  return Number.isFinite(n) ? Math.trunc(n) : def;

};

// 即梦接口的硬性要求：必须是正整数、有取值区间，通常还要按 64 的整数倍对齐
const normalize = (n, min=512, max=2048, step=64) => {

  n = Math.min(Math.max(n, min), max);

  return Math.round(n / step) * step;

};

const width  = normalize(toInt(iw, 1024));

const height = normalize(toInt(ih, 1024));

return {

  json: {

    ...it.json,

    prompt_zh: String(it.json?.output?.prompt_zh ?? ''),

    width,     // 只保留 number

    height     // 只保留 number

  }

};
```

n8n 里调即梦，两条路子，各有各的取舍

方法一（可选）：

即梦的 API 其实托管在火山引擎上，第一步是去把对应服务开通：<https://www.volcengine.com/product/jimeng>

image.png

进到「即梦 AI-图片生成」的产品详情页。

image.png

照着页面上的四步指引依次操作，最后就能在 n8n 里通过 HTTP 节点，或者 n8n 自带的 jimeng 节点，把 AI 绘画能力用起来。

image.png

这里要先拿到密钥并妥善保存，后面配置即梦节点凭证时要用到它。

image.png

感兴趣的可以动手试试，文档在这儿：<https://www.volcengine.com/docs/85621/1756900>

image.png

大致思路如下，其中授权相关的那项参数处理起来最麻烦。

image.png

方法二（推荐）：

从设置页进入社区节点：<https://www.npmjs.com/search?q=jimeng>，搜索 jimeng，官方认证的那个叫 n8n-nodes-jimeng。

image.png

回到社区节点安装页 <http://localhost:5678/settings/community-nodes> 把它装上。

image.png

看到安装成功的提示，就说明搞定了。

image.png

接着回工作流页面搜 jimeng，能搜到这个节点，其他扩展节点也是同样的套路，后面遇到别的也能照此办理。

image.png

展开节点列表，这次只要文生图那一个就够了。

image.png

然后是建凭证——插件节点的取法有点特别。

image.png

按 F12 打开开发者工具，切到 Application，在 cookies 里找到 jimeng 的 sessionid。

image.png

填进该节点的凭证里保存即可。

image.png

image.png

保存好凭证后启动工作流，填表单、做变量引入和调试。

image.png

把路由里对应的字段拖到对应位置。

image.png

跑完会出来四张图。

image.png

这里有个坑要提醒：即梦对图片宽高的要求是数字类型，千万别传字符串。

image.png

前端页面上同样能看到这四张图。

image.png

想把图全都存下来，加一个 code 节点，命名「展开图片List」。

```javascript
// 输入示例：{ list: ["https://...0.png","https://...1.png","https://...2.png","https://...3.png"] }

const urls = $json.list || [];

return urls.map((u, i) => ({ json: { url: u, index: i + 1 }}));
```

后面接 HTTP 节点，逐个请求 URL 就能下载。

image.png

再往下接「写入到磁盘」节点。

image.png

文件名可以用下面这个表达式拼出来：

/data/files/1/{{ $('图片要求提交').item.json['平台/模型'] }}_{{ $('风格图片提示词生成').item.json.output.image_name_zh.slice(0,10) }}.png

补充一句：方法3可以翻回前面那套即梦 4.0 工作流，那里能用上最新的即梦 4.0 模型。

6、ComfyUI 本地部署（难）

这条路要求机器上有独立显卡，显存至少 8GB。想确认自己电脑的显卡配置，右键「此电脑」选属性就能看。

image.png

image.png

它的好处是自由度高、花费相对可控，只要显卡性能过关，用起来相当痛快。

image.png

要在 n8n 里装 ComfyUI 节点，才能直接驱动本地的 comfyui。

image.png

包名是 n8n-nodes-comfyui，复制之后。

image.png

到 <http://localhost:5678/settings/community-nodes> 完成安装。

image.png

装好后节点会出现在列表里，回工作流页面搜一下能搜到，就说明成功了。

image.png

image.png

接着在 n8n 中新建 ComfyUI 凭证。

image.png

如果你是用秋叶整合包装的本机 ComfyUI，记得先在高级设置里把远程连接打开，不然本地 Docker 里的 n8n 连不上。

image.png

n8n 跑在本地 Docker 里时，这里的 API URL 改成：<http://host.docker.internal:8188>

image.png

部署在云端就填对应地址加端口号，不知道地址的话可以 Win+R 调出 CMD，执行 ipconfig 看 IPv4 的内容。

image.png

image.png

导出的 ComfyUI 工作流要选 API 这种类型。

image.png

在意画质就用 PNG，想省内存就选 JPEG。

image.png

想让调用更稳定，可以用 Edit Fields（set）节点，把 comfyui 工作流当成一个对象整体导进 n8n，再逐项赋值，以本地 HTTP 请求的方式把任务发出去。

image.png

image.png

前提是最基础的文生图流程得先在本地 ComfyUI 里跑通，再导出到 n8n。

```json
{

  "8": {

    "inputs": {

      "samples": [

        "31",

        0

      ],

      "vae": [

        "39",

        0

      ]

    },

    "class_type": "VAEDecode",

    "_meta": {

      "title": "VAE解码"

    }

  },

  "9": {

    "inputs": {

      "filename_prefix": "ComfyUI",

      "images": [

        "8",

        0

      ]

    },

    "class_type": "SaveImage",

    "_meta": {

      "title": "保存图像"

    }

  },

  "27": {

    "inputs": {

      "width": 1280,

      "height": 720,

      "batch_size": 1

    },

    "class_type": "EmptySD3LatentImage",

    "_meta": {

      "title": "空Latent_SD3"

    }

  },

  "31": {

    "inputs": {

      "seed": 462462031137045,

      "steps": 20,

      "cfg": 1,

      "sampler_name": "euler",

      "scheduler": "simple",

      "denoise": 1,

      "model": [

        "38",

        0

      ],

      "positive": [

        "41",

        0

      ],

      "negative": [

        "42",

        0

      ],

      "latent_image": [

        "27",

        0

      ]

    },

    "class_type": "KSampler",

    "_meta": {

      "title": "K采样器"

    }

  },

  "38": {

    "inputs": {

      "unet_name": "flux1-dev-fp8.safetensors",

      "weight_dtype": "default"

    },

    "class_type": "UNETLoader",

    "_meta": {

      "title": "UNET加载器"

    }

  },

  "39": {

    "inputs": {

      "vae_name": "ae.safetensors"

    },

    "class_type": "VAELoader",

    "_meta": {

      "title": "VAE加载器"

    }

  },

  "40": {

    "inputs": {

      "clip_name1": "clip_l.safetensors",

      "clip_name2": "t5xxl_fp8_e4m3fn.safetensors",

      "type": "flux",

      "device": "default"

    },

    "class_type": "DualCLIPLoader",

    "_meta": {

      "title": "双CLIP加载器"

    }

  },

  "41": {

    "inputs": {

      "clip_l": "{{ $('风格图片提示词生成').item.json.output.prompt_en }}",

      "t5xxl": "{{ $('风格图片提示词生成').item.json.output.prompt_en }}",

      "guidance": 3.5,

      "clip": [

        "40",

        0

      ]

    },

    "class_type": "CLIPTextEncodeFlux",

    "_meta": {

      "title": "CLIP文本编码Flux"

    }

  },

  "42": {

    "inputs": {

      "conditioning": [

        "41",

        0

      ]

    },

    "class_type": "ConditioningZeroOut",

    "_meta": {

      "title": "条件零化"

    }

  }

}
```

工作流以 API 形式导出后，复制进 n8n 的 ComfyUI 节点，把里面 clip_l 和 t5xxl 的内容换成前面生成好的提示词值。

image.png

启动本地 comfyui，向 <http://host.docker.internal:8188/prompt> 这个地址发送任务。

image.png

查询任务的地址：<http://host.docker.internal:8188/history/{{ $('发送任务').item.json.prompt_id }}>

image.png

出图快慢取决于本地显卡性能和分辨率，先估个时间用 wait 等一会儿，10 秒、30 秒都行。

image.png

再用 If 节点判断有没有值返回：

{{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}

image.png

有值就去下图，没值就继续循环等待，再查一次。

image.png

本地 ComfyUI 界面里也能看到当前工作流的进度。

image.png

取图的地址是这样：

<http://host.docker.internal:8188/view?filename={{ $('查询任务').item.json[$('发送任务').item.json.prompt_id].outputs['9'].images[0].filename }}>

同样是 GET 请求拿到最终图片。

image.png

最后用 Read/Write Files from Disk 把文件保存到本地。

image.png

7、liblib（推荐）

Liblib 算是国内挺能打的 SD 套壳平台，sd webui、comfyui 这些都能顺手用起来。要是本机显卡带不动，又想玩 SD，Liblib 是个比较合适的平台。

在 n8n 里同样是通过它的 API 来调用，地址：<https://www.liblib.art/apis>

网页端操作起来比较省心，API 那边参数不少，授权主要靠 AccessKey 和 SecretKey，接口及参数详情可以看《LiblibAI x 星流 图像大模型API 使用说明》。

新用户登录会赠送 500 积分。

image.png

实测下来，带 Lora 的文生图每调用一次消耗 15 积分。

64423d5993a5dc6c730f6ff7c7e284e6c918ee3164fb43364549a979f54d089a.png

0ea431dbeed0d34d07864e92b3a588c87beaa4b70bb306b1d7721a4a8c105837.png

设置参数里需要填的字段如下。

image.png

整个节点长这样。

image.png

节点结构偏复杂，重点是提前把这些参数配好。

把下面这段 json 直接粘到 n8n 工作流编辑页面。

```json
{

  "nodes": [

    {

      "parameters": {

        "method": "POST",

        "url": "=https://openapi.liblibai.cloud{{ $('设置参数').item.json['Liblib 生图'] }}?AccessKey={{ $('设置参数').item.json['Liblib AccessKey'] }}&Signature={{ $json.signature }}&Timestamp={{ $('设置参数').item.json['Timestamp'] }}&SignatureNonce={{ $('设置参数').item.json['SignatureNonce'] }}\n\n\n",

        "sendHeaders": true,

        "headerParameters": {

          "parameters": [

            {

              "name": "Content-Type",

              "value": "application/json"

            }

          ]

        },

        "sendBody": true,

        "specifyBody": "json",