# Trae + Figma MCP：UI 设计稿自动生成网页

改编自飞书文档。

近期，字节旗下的 Trae 迎来了重大版本更新，其中不少新功能非常实用。我专门花了一整天进行了深度测试和研究。

本次教程的核心场景是：在设计平台完成 UI 稿后，通过 MCP 让 Trae 直接读取设计图的分享链接，自动生成对应网页。整个过程分为官方内置智能体和自定义智能体两种方式，后者在前者基础上封装了一层智能体，最终效果相当。

## 一、官方内置智能体

使用前需满足两个条件：科学上网以及已安装 Node.js 环境。如果对 Node.js 不太了解，可以参考之前关于高德 MCP 的配置说明。

第一步：访问 Figma 官方网站 https://figma.com/

第二步：点击左上角的个人账户入口 ![](img/4684be688d202e31436dcf28bc24ae27.png)

第三步：进入 Settings 设置页面 ![](img/0d0bfdc0557c488566df93e2056166af.png)

第四步：同意相关权限申请 ![](img/7db8a5b526b26529169872524d911280.png)

第五步：在 Security 选项卡中创建访问令牌 ![](img/d931de9774e3956515cd0d79a8a98400.png)

第六步：为令牌自定义一个名称 ![](img/d0acb17bef81f763ee10f29ecaf47ef4.png)
提示：请确保底部的读写权限全部开启。

第七步：令牌生成后，请务必妥善保存该字符串 ![](img/dc50a3bc0c53481b72d67b0c1932a92d.png)

第八步：在 Trae 中添加 Figma MCP 服务 ![](img/8a83a2e88e57913004f0e67b667632f3.png)

第九步：把刚才生成的令牌填入指定位置 ![](img/63739f0a765db0781bbd8059968fbc57.png)
备注：此处以 GitHub 为例演示，因 Figma 此前已配置完成。

第十步：点击确认按钮完成生成 ![](img/1138b72df2ce7184940582d0c8c93130.png)

第十一步：在 Figma 中设计网页界面 ![](img/b159db92195b7385d186f9a9739db777.png)
说明：演示时直接调用了 Figma 自带的模板。

第十二步：设计完成后，点击右上角的 Share 按钮并复制链接 ![](img/9d800a78bf4bfad1a630e804f23fdd7f.png)
注意：阅读权限需设为 can view，且访问范围选择 Anyone（所有人可读）。

第十三步：打开 Trae 的对话框，指令让其根据设计原型生成网页 ![](img/29f4f820e2d4469dc3e1b85bf612f7d2.png) ```

请按照我提供的 figma 链接内容生成单个静态前端页面，UI 要严格还原设计稿，不要有自己的想法在里面。

figma 链接：贴你自己的链接
```

第十四步：Trae 开始编写代码 ![](img/8bafa761e5761deef196f6ee771031c4.png)

第十五步：查看最终效果演示 ![](img/57d1ba817dc11445e7a18a4719cf6d5a.png)

需要说明的是，国内版 Trae 的模型目前仅支持 Deepseek 和豆包，生成效果相对一般，但整个流程已经跑通。随着模型能力未来的提升，这些限制都会得到解决。

第十六步：下面附上完整源代码，供大家体验参考。

HTML 文件代码 ```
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

CSS 样式代码 ```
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

## 二、自定义智能体

第二种方式是将上述 MCP 封装为自定义智能体，其余操作与内置方式基本一致。

第一步：进入 Trae 聊天界面，创建一个新智能体 ![](img/67326e10fab90cfc94be9aa88b36f242.png)

第二步：在工具引用中关联刚才创建好的 MCP 服务 ![](img/e1bfa02ac89ebc095123bacde9e636f1.png)
关于提示词，可参考 Trae 官方提供的建议：```
根据用户提供的 Figma 链接，精准还原 UI 设计，
生成语义化、响应式的前端页面代码。
代码结构清晰，遵循行业最佳实践，
视觉细节与设计稿高度一致，
默认使用 [React + Tailwind]（可按实际替换），
需支持多端适配。禁止擅自修改设计内容，确保忠实还原。
```

第三步：点击创建按钮即可完成生成 ![](img/3760f397ef19d0843fac25d1fca068a9.png)

后续步骤与官方内置智能体相同，此处不再赘述。