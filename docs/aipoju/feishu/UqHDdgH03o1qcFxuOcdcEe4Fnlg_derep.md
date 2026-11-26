# 零基础也能用ChatGPT开发自己的Chrome浏览器插件

> 来源：[https://zzi7a49xoa.feishu.cn/docx/UqHDdgH03o1qcFxuOcdcEe4Fnlg](https://zzi7a49xoa.feishu.cn/docx/UqHDdgH03o1qcFxuOcdcEe4Fnlg)

## 写在前面

你好，我是熊猫Jay。你是否曾被某个Chrome扩展程序深深吸引，甚至冒出“我也能开发一个”的念头？没有编程经验，真的能实现这个想法吗？

无论你是专业开发者，还是完全没有代码基础的朋友，这篇内容都是为你量身打造的。我们将带你逐步完成第一个Chrome扩展程序。

本文（和配套视频）不是要教你做出画面多么漂亮、功能多么华丽的扩展程序。我们要传达的是：只需用简短的提示词描述简单需求，让ChatGPT提供代码，再通过逐步排查问题，最终拿到满足自己需求的插件。

你可能会想：“这听起来太离谱了，不懂代码的人真的能做吗？况且熊猫Jay本身有程序员背景，我们可没有！” 的确可以做。本文将结合视频带领大家进行实践，我不做任何主观干涉，下面直接进入实践环节。

## 阅读完本文，你将学会下列内容

+ 插件开发的入门知识  
+ 如何编写demo代码  
+ 如何定位问题  
+ 结合案例利用ChatGPT快速上手  
+ 插件开发的最佳实践  

## 本期视频包含以下章节

> 想要把制作流程讲透彻，我录制了一套视频，手把手带你实战谷歌扩展开发，哪怕没有开发经验也能快速上手。

视频大纲如下：

+ 培训大纲  
+ 环境准备  
+ 核心文件  
+ 演示案例  
+ 利用ChatGPT开放插件的最佳实践  

建议你先完整看一遍视频并跟着操作，有不明白的地方可以回到文档对照。视频资源如下：

![](img/d3bbc8f7deea7673adf75114c53a7d9b.png)

[任何人都可以利用ChatGPT开启自己的小插件.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Rbo2b6yYloPwCHxVVKYcJF0snjc)

## 在开始之前，请准备好下列开发工具

+ Chrome 浏览器（必须）  
+ 文本编辑器（如：VS Code, Sublime Text, Atom，txt也可以，必须）  
+ ChatGPT账号（必须）

演示视频里用到的是 Sublime Text，下载页面：https://www.sublimetext.com/

## 下面要介绍的几个关键文件

讲起来可能稍微枯燥，但对理解开发流程、后期排错都很有帮助。如果你没有开发经验，看到这里可能会觉得有点晕，没关系，简单理解就行。暂时不明白也可以先跳过。

### manifest.json

这是扩展的主配置文件，JSON 格式，必须位于项目根目录。你可以把它看作浏览器扩展的设计蓝图，里面包含下面这些关键信息：

+ 插件名称、描述、版本号、图标  
+ 需要申请的权限和扩展 API  
+ 指定相关文件，例如后台脚本 background.js、弹出窗口页面 popup.html 以及 JavaScript 文件 popup.js 等等  

不同尺寸图标对应的使用场景如下：

+ 128×128：用于谷歌应用商店展示  
+ 48×48：用于扩展管理页面显示（chrome://extensions）  
+ 16×16：用于插件图标  

图标需要采用 PNG 格式，关于图标尺寸的详细说明可参考：https://developer.chrome.com/docs/extensions/mv3/manifest/icons/

### background.js

后台脚本，负责监听浏览器事件、读取数据并协调任务，常见的例子包括：

+ 插件被安装时  
+ 新标签页创建时  
+ 新书签添加时  
+ 插件图标被点击时……

> 注意事项：

+ 此文件可以调用所有 [扩展 API](https://developer.chrome.com/docs/extensions/reference/)  
+ 不能使用全局窗口提供的 DOM API  
+ 不能直接修改网页内容  

### popup.html

扩展的主要交互界面，用来展示核心信息。它可以包含下列功能：

+ 显示当前标签页列表  
+ 查看当前标签页的其他信息  
+ 用户点击插件图标即可打开  
+ 用户离开页面后自动关闭……

视频里的案例，比如：**自动分组浏览器Tab** 的设置窗口，或是 **分割图片为四等份** 的文件上传界面。

![](img/8969394624b41cf3eb86ddfc78be74c0.png)

![](img/f605553452b4c5f62232ad176d014c42.png)

### content-script.js

借助这个文件，插件可以把代码注入到指定页面中，既能访问和修改网页内容，也能与浏览器页面互动。常见的操作有：

+ 向页面插入元素  
+ 修改页面样式  
+ 修改页面上的 DOM 元素  

### options.html

用于配置扩展设置的页面。例如，一个开关按钮，让用户决定是否启用某项功能。

![](img/5f3bb96d6c9bbb69b6ba4f25700628b5.png)

![](img/1af978f5c68834dcb7784c3e3635eb51.png)

### 其他常见文件

+ sidepanel.html：在用户浏览指定页面时提供辅助  
+ popup.js：弹出窗口对应的 JavaScript 文件  
+ css 文件：样式文件，用于提升界面美观度  
+ ……

## 先跑通一个简单的Demo

有助于快速找到手感，之后再写功能更复杂的插件就会得心应手！

### 1. 编写 manifest.json

manifest.json 是 Chrome 扩展的配置文件，里面包含名称、描述、版本、权限等信息。下面给出一个基础示例：

```
{
  &quot;manifest_version&quot;: 3,
  &quot;name&quot;: &quot;My First Chrome Extension&quot;,
  &quot;version&quot;: &quot;1.0&quot;,
  &quot;action&quot;: {
    &quot;default_popup&quot;: &quot;popup.html&quot;,
    &quot;default_icon&quot;: &quot;icon.png&quot;
  },
  &quot;background&quot;: {
    &quot;service_worker&quot;: &quot;background.js&quot;
  },
  &quot;permissions&quot;: [&quot;notifications&quot;],
  &quot;icons&quot;: {
    &quot;16&quot;: &quot;icon.png&quot;,
    &quot;48&quot;: &quot;icon.png&quot;,
    &quot;128&quot;: &quot;icon.png&quot;
  }
}

```

### 2. 在 background.js 里监听事件

可以监听并处理浏览器事件。比如，下面这段代码会在每个新标签页打开时弹出一个通知：

```
chrome.runtime.onMessage.addListener((message, sender, sendResponse) =&gt; {
  if (message.command === &#x27;createNotification&#x27;) {
    chrome.notifications.create({
      type: &#x27;basic&#x27;,
      iconUrl: &#x27;icon.png&#x27;,
      title: &#x27;Button clicked!&#x27;,
      message: &#x27;The button was clicked.&#x27;
    });
  }
});
```

### 3. 实现 popup.html 和 popup.js

popup.html 是点击扩展图标时弹出的窗口 HTML 文件。例如，下面代码创建了一个带按钮的弹出窗口：

```
&lt;!DOCTYPE html&gt;
&lt;html&gt;
  &lt;body&gt;
    &lt;button id=&quot;myButton&quot;&gt;Click me!&lt;/button&gt;
    &lt;script src=&quot;popup.js&quot;&gt;&lt;/script&gt;
  &lt;/body&gt;
&lt;/html&gt;

```

popup.js 中可以添加事件监听器来处理用户交互。例如，下面代码在点击按钮时显示通知：

```
document.getElementById(&#x27;myButton&#x27;).addEventListener(&#x27;click&#x27;, function() {
  chrome.runtime.sendMessage({ command: &#x27;createNotification&#x27; });
});

```

### 4. 把扩展程序加载到 Chrome

开发完成之后，需要在 Chrome 浏览器里加载扩展程序：

1. 打开 Chrome 浏览器，点击右上角三个点，进入“更多工具” > “扩展程序”。  

![](img/f8dbbb2ceca5085f04ef3615ba1b4dda.png)

1. 开启右上角的开发者模式。  

![](img/0bb6b94946be05efeb927e6215372bb6.png)

1. 点击“加载已解压的扩展程序”，然后选择插件的文件夹 demo-01。  

![](img/e39dcad6cf70dca2450f3d9d4728758c.png)  
![](img/6145e5a5356f626a47f388cbe7cb3d6f.png)  

[demo-01.zip](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/Nk1mbjMVQoAs6GxWVmncaRMdnve)

夸克下载链接：https://pan.quark.cn/s/0f42823c18a3  

![](img/ae084d22e1685bca1c04d52813572157.png)

1. 使用插件，查看效果。  

![](img/344689648d84a68909f82bae34f70fb0.png)

> 常见问题解答

> Q：部署代码后，点击按钮没有弹出通知，怎么办？

> 需要先开启浏览器通知权限，该案例才能正常运行。设置 Chrome 通知权限的步骤如下：

1. 打开 Chrome 浏览器。  
1. 点击浏览器右上角的三个点（Mac 上为三个横线），选择“设置”。  
1. 在设置页面左侧菜单中，点击“隐私和安全”。  
1. 在右侧页面中，点击“网站设置”。  
1. 在下一个页面中，找到并点击“通知”。  
1. 在这里，你可以设置允许哪些网站发送通知，禁止哪些网站发送通知。若希望所有网站都能发送通知，可关闭“禁止所有网站发送通知”选项。  
1. 如果插件需要在 Chrome 未运行时显示通知，还需在系统设置中允许 Chrome 发送通知。具体操作因操作系统而异。

## 插件打包与上架（可选）

如果你是新手，可以先跳过，等需要时再回来查看。

### 打包插件

如果插件已经完成并通过测试，可以打包以便发布：

1. 在扩展程序页面，点击“打包扩展程序”。  
1. 选择插件根目录，然后点击“打包扩展程序”。  

操作完成后，会生成一个 .crx 文件和一个 .pem 文件。.crx 文件就是可发布的 Chrome 扩展，.pem 文件是你的私钥，请妥善保管。

### 发布插件

最后，你可以在 Chrome 应用商店发布扩展：

1. 访问 Chrome 应用商店开发者中心。  
1. 点击“新增项目”，上传你的 .crx 文件。  
1. 填写扩展详情，包括名称、描述、图标、截图等。  
1. 提交扩展等待审核。  

以上就是开发和发布 Chrome 扩展的基本流程。希望能帮你开启 Chrome 扩展开发之旅！

## 问题排查指南（必读）

### 常见排查方式

#### 查看交互页面控制台

> 适合初学者，以及没有开发经验的小伙伴！

JavaScript 运行错误通常会在浏览器控制台显示。你可以在 Chrome 开发者工具中查看这些错误：

1. 点击插件图标  
1. 右击页面空白处  
1. 点击 Inspect  
1. 打开 DevTools 后切换到 Console（控制台）  
1. 查看区域内是否有报错信息，可以通过搜索引擎或 ChatGPT 寻找修复方案  

![](img/b9892e8ab27ee0425dd9f0e9205ffc44.png)  
![](img/b16d051f31bf7f038d4cfb6ea96116ca.png)

#### 查看插件背景页的控制台（重要）

> 适合初学者和没有开发经验的小伙伴，该排查方式在视频教程中出现频率很高，请大家认真学习！

如果插件包含背景页，也可以查看背景页控制台。在 chrome://extensions/ 页面，点击插件下的“背景页”，即可打开背景页开发者工具。具体步骤如下：

1. 输入链接或点击右侧 扩展程序入口 进入该页面  
1. 找到待排查的插件  
1. 点击 Errors 查看错误  
1. 或者点击 第4步 的链接查看错误，效果与 第3步 类似  

![](img/723a4957573768d1384be23aa2195302.png)

第3步显示的报错内容。

![](img/40e124eeb066060fe4cc9bda09e07fda.png)

第4步显示的报错内容，与第3步一致！

![](img/72ebd9711ba0a8def17162102bf39ccf.png)

### 其他排查方式

> 适合有开发经验、或者想要深入学习插件开发的小伙伴们！  
> 没有开发经验的小伙伴，暂时忽略！

1. 在代码里加入 console.log，可以帮助你查看变量值，了解代码执行过程。  
1. 很多问题源于 manifest.json 配置错误，确保文件路径和权限配置正确。  
1. 使用 Chrome API 时，建议先阅读官方文档，了解使用方法和限制。例如使用 chrome.notifications API 时，可查阅 notifications API 文档。  
1. 熟练掌握 Chrome 开发者工具和其他调试工具，能大幅提升解决问题的能力。官方调试文档：https://developer.chrome.com/docs/devtools/javascript/

## 实战案例展示

> 具体每个案例的操作步骤，可以参考培训视频章节里的视频内容。  
> 可以根据下方每个案例提供的对话链接，观察我与 ChatGPT 的对话过程。

### 分割图片为四等份

**解决痛点**：

想要 Midjourney 生成的四张图片，但操作相对繁琐。

![](img/c614d34417e5f98f48018b1636b795e7.png)

**核心功能**：

1. 用户可以上传 MJ 图片或其他图片，程序自动拆分成四等份  
1. 拆分完成后，程序自动将图片下载到本地  

**提示词**：

```
你是一位资深程序员，能够熟练开发google浏览器插件。我需要请你帮我开发一个插件，用于将用户上传的图片，平均切分为4张图片，并自动下载到本地电脑上，请告诉我实现的步骤，并给出完整的代码
```

**ChatGPT 对话历史**：https://chat.openai.com/share/0d52e479-f549-4a0f-9807-c7cf21eee5e8

### 自动分组浏览器 Tab

**解决痛点**：

1. 浏览器标签页过多时，容易混乱  
1. 无法自动分组，手动分组很麻烦  

![](img/04e853893f2423157fb78118ae2085b4.png)

**核心功能**：

1. 用户可以配置域名、组名、颜色  
1. 用户打开新页面或刷新页面时，将按照域名自动分组  

**提示词**：

```
# 角色: 你是一位资深程序员，能够熟练开发google浏览器插件。

# 背景: 我需要开发一个插件，用于将google浏览器的tab自动分组, 根据配置的域名自动分组.
## 功能1: 点击插件, 可以输出需要设置的域名, 分组名称, 和分组的颜色, 颜色有(Blue、Red、Grey、Yellow、Green)
## 功能2: 点击保存后, 页面消失,显示“保存成功”
## 功能3: 当在浏览器打开对应域名的链接, 后台将自动根据分组名称,和颜色, 进行分组. 
### 3.1 若打开新链接时,没有分组,则创建分组
### 3.2 若打开新链接时,已经存在相同域名的分组, 则自动合并

# 目的: 通过插件,如果用户打开过多的浏览器tab, 这样看着会比较混乱. 自动分组后, 会显得更加整洁和干净.

# 任务:
## 任务1:请告诉我需要准备的文件
## 任务2:请输出每个文件对应的代码, 注意重要的代码需要增加注释, 确保没有编程经验的人也能看懂
## 任务3:请检查代码是否存在问题
## 任务4:请告诉我步骤方式和注意点
```

ChatGPT 对话记录：https://chat.openai.com/share/22a71318-be9e-41fa-8129-5b1c17218fce

# 用 GPT 做插件开发，这份实操建议值得收藏

在借助 GPT 构建浏览器插件之前，先把需求“拆碎”。不要试图一次性描述整个功能，而应该把每个细节拆成最小单元，确保每一点只承担一个具体动作。写需求时，可以套用用户故事的模板：是谁、在什么场景下、执行了什么操作、最终产生了什么结果。

接下来是提示词的编写。网上流传的提示词公式和技巧很多，但核心原则只有一条——把意思说清楚，别留模糊地带。模板只是工具，真正重要的是表述到位。如果你还没系统学习过提示词，建议先阅读这篇万字长文：[万字解读 ChatGPT 提示词最佳实践](https://sif8f6uboze.feishu.cn/docx/H2C2devTSoZBRUx1m6YcOoFynuh)。把基础吃透了，再去钻研复杂的结构化提示词，会轻松很多。

等到代码构思清楚后，就可以进入部署阶段。GPT 通常会给出安装插件的步骤，你只需要照着做，装完之后记得测试一遍。

测试时难免会遇到插件没按预期运行的情况。这时候不要只说“大概哪里不对”，而应该把完整的错误信息提取出来，交给 GPT 定位问题。如果你不确定怎么定位，可以参考“快速定位问题”相关章节。

功能验证也不是一次就完事的。建议多轮测试，一直跑到完全符合预期为止。哪怕第一次回答没解决问题，也不要放弃，继续把错误反馈给 GPT，直到功能跑通。

还有一个容易被忽略的细节：对话太长会触发 Token 限制，导致 GPT“失忆”。如果已经聊了很多轮，建议开一个新对话窗口，把当前的完整代码和需求背景再次发送过去，重新开始提问，这样更稳妥。

# Chrome 浏览器插件开发，这些最佳实践要牢记

开发 Chrome 扩展程序时，权限申请要遵循“最小权原则”。只请求真正需要的权限，既能让用户明白你为什么要这些权限，也能减少他们的安全顾虑。

使用 content_scripts 时要格外小心。这类脚本会在用户浏览网页时注入代码，容易和页面原有的脚本发生冲突。尽量别用全局变量，对事件监听器和定时器也要谨慎处理。

后台脚本（background 页）适合处理浏览器事件。即使用户没有打开你的插件弹窗或界面，它依然能在后台运行，响应相关事件。

充分利用 Chrome 提供的扩展 API。不管是操作标签页、读写 Cookie，还是显示通知，这些接口都能帮你更高效地实现功能。

准备发布到 Chrome Web Store 之前，务必仔细核对平台的所有政策要求，确保合规。

不要忽视用户体验。站在使用者角度思考：插件怎么用更顺手？界面够不够清晰？有没有足够的指引和帮助信息？让用户一看就懂、一用就会。

错误处理要做得扎实。除了常规的 try-catch，还要考虑网络波动、用户输入非法内容等复杂场景，给出合理的兜底方案。

最后，建议多读读谷歌官方的插件开发文档：[Chrome 扩展官方文档 (MV3)](https://developer.chrome.com/docs/extensions/mv3/)。文档读得多了，你在跟 GPT 沟通时能提出更专业的问题，后续做复杂插件也会更得心应手。

# 结语

这篇文章带你快速梳理了 Chrome 插件的开发流程、示例、典型案例和最佳实践，希望能为你的产品打开新思路，或者帮你开发出提升效率的小工具。在实际实践中，你一定还会碰撞出更多想法。如果对文中内容有任何疑问或建议，欢迎随时来交流！