# Trae + 设计 MCP ：实现 UI 到网页自动化

> 来源：[https://drwnsc5veu.feishu.cn/docx/OujjdCI9qoe09VxoeU0c4KG5nZc](https://drwnsc5veu.feishu.cn/docx/OujjdCI9qoe09VxoeU0c4KG5nZc)

大家好，我是小林，今天字节旗下的 Trae 大更新，不少功能还是挺实用的，花了一天时间在测试研究。

实现的场景是，在某个设计平台设计好 UI 图，利用 MCP，直接让 Trae 调用 UI 图的分享链接生成网页。

分为两部分，一是内置智能体，二是自定义智能体，二是在一的基础上包了一层，效果一样的。

### 一、官方内置智能体

需要科学上网条件+Node.js 环境，Node.js 不懂可以看上面的高德 MCP 配置。

#### 1、进入 Figma 设计平台官方

https://figma.com/

#### 2、点击左上角的账户

![](img/4684be688d202e31436dcf28bc24ae27.png)

#### 3、点击 Settings 设置

![](img/0d0bfdc0557c488566df93e2056166af.png)

#### 4、同意权限

![](img/7db8a5b526b26529169872524d911280.png)

#### 5、点击 Security 创建 token

![](img/d931de9774e3956515cd0d79a8a98400.png)

#### 6、输入你自己起的 token 名称

![](img/d0acb17bef81f763ee10f29ecaf47ef4.png)

注意：底部的读写权限全部打开。

#### 7、创建成功，这里的 token 要保存好

![](img/dc50a3bc0c53481b72d67b0c1932a92d.png)

#### 8、打开 Trae 添加 Figma MCP

![](img/8a83a2e88e57913004f0e67b667632f3.png)

#### 9、将上面生成的 token 输入到这个位置

![](img/63739f0a765db0781bbd8059968fbc57.png)

注意，这里我用的是 Github 举例，因为我已经添加完 Figma 的了。

#### 10、点击确认即可生成

![](img/1138b72df2ce7184940582d0c8c93130.png)

#### 11、打开 figma 设计一个网页

![](img/b159db92195b7385d186f9a9739db777.png)

这里为方便演示，我直接用的是 figma 提供的模板。

#### 12、生成后点击右上角的 share 复制链接

![](img/9d800a78bf4bfad1a630e804f23fdd7f.png)

阅读权限 can view 记得打开，设置为 Anyone 所有人可阅读。

#### 13、打开 Trae 对话框，让 Trae 按照设计好的原型图生成网页

![](img/29f4f820e2d4469dc3e1b85bf612f7d2.png)

```

请按照我提供的 figma 链接内容生成单个静态前端页面，UI 要严格还原设计稿，不要有自己的想法在里面。

figma 链接：贴你自己的链接
```

#### 14、Trae 开始生成代码

![](img/8bafa761e5761deef196f6ee771031c4.png)

#### 15、效果演示

![](img/57d1ba817dc11445e7a18a4719cf6d5a.png)

国内版的 Trae 模型能力有限，只有 Deepseek 和豆包，所以效果差，但是流程已经通了，等模型能力跃迁，这些都不是问题。

#### 16、我贴一下源代码，大家可以体验下。

##### 1）html 文件代码

```
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;zh-CN&quot;&gt;
&lt;head&gt;
    &lt;meta charset=&quot;UTF-8&quot;&gt;
    &lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1.0&quot;&gt;
    &lt;title&gt;Figma设计稿实现&lt;/title&gt;
    &lt;link rel=&quot;stylesheet&quot; href=&quot;style.css&quot;&gt;
    &lt;!-- 引入 Tailwind CSS --&gt;
    &lt;script src=&quot;https://cdn.tailwindcss.com&quot;&gt;&lt;/script&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;div class=&quot;app-container&quot;&gt;
        &lt;header class=&quot;app-bar&quot;&gt;
            &lt;div class=&quot;leading-icon&quot;&gt;
                &lt;div class=&quot;icon-container&quot;&gt;
                    &lt;svg class=&quot;icon&quot; viewBox=&quot;0 0 24 24&quot;&gt;
                        &lt;!-- 用户图标SVG代码 --&gt;
                    &lt;/svg&gt;
                &lt;/div&gt;
            &lt;/div&gt;
            &lt;h1 class=&quot;title&quot;&gt;Title&lt;/h1&gt;
            &lt;div class=&quot;trailing-icons&quot;&gt;
                &lt;div class=&quot;icon-container&quot;&gt;
                    &lt;svg class=&quot;icon&quot; viewBox=&quot;0 0 24 24&quot;&gt;
                        &lt;!-- 通知图标SVG代码 --&gt;
                    &lt;/svg&gt;
                &lt;/div&gt;
                &lt;div class=&quot;icon-container&quot;&gt;
                    &lt;svg class=&quot;icon&quot; viewBox=&quot;0 0 24 24&quot;&gt;
                        &lt;!-- 设置图标SVG代码 --&gt;
                    &lt;/svg&gt;
                &lt;/div&gt;
            &lt;/div&gt;
        &lt;/header&gt;
        
        &lt;main class=&quot;content&quot;&gt;
            &lt;!-- 新增根据 Figma 设计稿生成的内容 --&gt;
            &lt;div class=&quot;bg-yellow-400 p-10&quot;&gt;
                &lt;h2 class=&quot;text-4xl font-bold text-center&quot;&gt;Figma basics&lt;/h2&gt;
                &lt;div class=&quot;flex justify-center mt-8&quot;&gt;
                    &lt;img src=&quot;assets/vector_124.svg&quot; alt=&quot;Vector 124&quot; class=&quot;w-32 h-32&quot;&gt;
                    &lt;img src=&quot;assets/vector_125.svg&quot; alt=&quot;Vector 125&quot; class=&quot;w-32 h-32 ml-4&quot;&gt;
                &lt;/div&gt;
            &lt;/div&gt;
        &lt;/main&gt;
    &lt;/div&gt;
&lt;/body&gt;
&lt;/html&gt;
```

##### 2）css 代码

```
:root {
    --primary-color: #FEF7FF;
    --secondary-color: #E8DEF8;
    --text-primary: #1D1B20;
    --text-secondary: #49454F;
    --border-radius: 28px;
}

body {
    margin: 0;
    padding: 0;
    font-family: &#x27;Roboto&#x27;, sans-serif;
    background-color: var(--primary-color);
    color: var(--text-primary);
}

.app-container {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
}

.app-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 12px;
    border-bottom: 1px solid #CAC4D0;
}

.icon-container {
    width: 48px;
    height: 48px;
    display: flex;
    justify-content: center;
    align-items: center;
    border-radius: 100px;
    background-color: var(--secondary-color);
}

.icon {
    width: 24px;
    height: 24px;
}
```

### 二、自定义智能体

这部分的意思是把上述的 MCP 包成一个智能体，其他没有什么区别。

#### 1、进入 Trae 的聊天对话，创建智能体

![](img/67326e10fab90cfc94be9aa88b36f242.png)

#### 2、工具引用刚刚创建好的 MCP 服务

![](img/e1bfa02ac89ebc095123bacde9e636f1.png)

提示词这块 Trae 官方给的建议：

```
根据用户提供的 Figma 链接，精准还原 UI 设计，
生成语义化、响应式的前端页面代码。
代码结构清晰，遵循行业最佳实践，
视觉细节与设计稿高度一致，
默认使用 [React + Tailwind]（可按实际替换），
需支持多端适配。禁止擅自修改设计内容，确保忠实还原。
```

#### 3、点击创建即可生成

![](img/3760f397ef19d0843fac25d1fca068a9.png)

其他路径和内置智能体一样，不再重述。