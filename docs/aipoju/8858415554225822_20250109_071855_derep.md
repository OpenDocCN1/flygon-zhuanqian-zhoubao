# 实操记录：让AI帮我写出一个DeepSeek V3的VSCode插件

> 作者 Peter｜2025-01-09 07:18 发布于原文（链接：https://wx.zsxq.com/dweb2/index/topic_detail/8858415554225822）

我是 Peter，刚加入赚钱这个圈子，日常主要跟前端打交道，全栈也能接😄 拿这篇文章当见面礼：手把手带你用 AI 造一个能在 VSCode 里写代码的插件。

## 💎 为什么要自己造

群里有人夸 DeepSeek 好用，我起了好奇心，想去插件市场找个基于 DeepSeek 模型的编码插件。翻来翻去，没找到。转头上搜索引擎查，一片空白；跑去问 ChatGPT，答不知道；最后连 DeepSeek V3 本尊都说没有。

现成的路走不通，那就自己铺一条——立刻开工。

## 💎 开工前要备的东西

- 对话入口：https://www.deepseekv3.com/cn/chat —— 负责跟我聊天、把代码吐出来
- 密钥申请：https://platform.deepseek.com/api_keys —— 插件运行时生成代码要用
- 接口文档：https://api-docs.deepseek.com/zh-cn/api/create-completion —— 代码补全接口怎么调，看这份

顺便提一句价格：注册就直接送 500 万 token，这么大方，几乎等于白嫖，国产 OpenAI 的名头没白叫。

篇幅有限，完整版我放在飞书里了：https://xau9ezy4llw.feishu.cn/wiki/HfJuwZmxjiymsekcFPNc0SOUn4K?from=from_copylink

有想聊的，欢迎来找我~

---

## 飞书文档同步内容

### 💎 起因

同上的那段：市场没有、搜索没有、问谁都答没有，于是自己动手。

### 💎 三轮回合，把插件问出来

打开 https://www.deepseekv3.com/cn/chat，我开始了对话。

**第一轮：DeepSeek V3 有对应的编码插件吗**

它的回答大意是：截至 2023 年 10 月，V3 是个语言模型，本身不附带插件形态，但能通过 API 被塞进各类环境里辅助写代码。它能干的事包括生成片段、讲解逻辑、给优化建议、帮忙定位 bug。想要插件级别的体验，就得自己把它接进 VS Code、Jupyter Notebook 这类工具里。

**第二轮：那具体怎么接**

它给了四条路子：

1. **直接调 API**：用 requests 之类的库发 HTTP 请求，prompt 进去、代码出来。

```python
import requests

url = "https://api.deepseek.com/v3/completions"
headers = {"Authorization": "Bearer <你的密钥>", "Content-Type": "application/json"}
body = {"prompt": "写一个求阶乘的 Python 函数", "max_tokens": 100, "temperature": 0.7}

r = requests.post(url, json=body, headers=headers)
print(r.json()["choices"][0]["text"] if r.status_code == 200 else r.text)
```

2. **写成 VS Code 扩展**：装好 Node.js 和 yo 生成器，用 `yo code` 起项目，在扩展里发请求，再把结果写回当前编辑器。
3. **在 Notebook 里用**：Python 脚本调接口，把返回内容贴进 cell。
4. **用现成的助手**：GitHub Copilot、Codeium 这类已经封装好了，不想折腾可以直接上。

**第三轮：那就开发一个调用 V3 的 VSCode 插件**

它给出的方案分两步。

第一步，搭环境：装 Node.js，然后 `npm install -g yo generator-code`，跑 `yo code` 选 TypeScript 或 JavaScript 模板，进目录 `npm install axios`。

第二步，改 `src/extension.ts`：注册一个命令，弹出输入框收提示词，带着密钥请求接口，把返回的代码插入光标位置。

```ts
import * as vscode from 'vscode';
import axios from 'axios';

export function activate(ctx: vscode.ExtensionContext) {
  const cmd = vscode.commands.registerCommand('deepseek.generateCode', async () => {
    const ed = vscode.window.activeTextEditor;
    if (!ed) return vscode.window.showErrorMessage('没有打开的编辑器');

    const ask = await vscode.window.showInputBox({
      prompt: '描述你想要的代码',
      placeHolder: '例如：写一个求阶乘的 Python 函数'
    });
    if (!ask) return vscode.window.showErrorMessage('提示词为空');

    try {
      const res = await axios.post(
        'https://api.deepseek.com/v3/completions',
        { prompt: ask, max_tokens: 100, temperature: 0.7 },
        { headers: {
            'Authorization': `Bearer ${'填入你的密钥'}`,
            'Content-Type': 'application/json'
        }}
      );
      const text = res.data.choices[0].text;
      ed.edit(b => b.insert(ed.selection.active, text));
      vscode.window.showInformationMessage('代码已生成');
    } catch (e: any) {
      vscode.window.showErrorMessage('生成失败：' + e.message);
    }
  });

  ctx.subscriptions.push(cmd);
}
```

余下的收尾（打包、调试、发布）在飞书原文里接着写，就不在这儿堆了。

# 我让DeepSeek写VS Code插件，连翻三次车

事情起因很简单：我想让 DeepSeek 帮我攒一个能自动生成代码的 VS Code 插件。它给方案给得很痛快，代码一屏一屏往外倒，我照着敲，结果一路翻车。过程挺值得记录，尤其是最后那个「AI 一本正经胡说」的环节。

## DeepSeek 给的第一版代码

TypeScript 版本长这样：

```ts
} catch (error) {
    vscode.window.showErrorMessage('Failed to generate code: ' + error.message);
}
});
context.subscriptions.push(disposable);
}
export function deactivate() {}
```

JavaScript 版本（src/extension.js）：

```js
const vscode = require('vscode');
const axios = require('axios');

function activate(context) {
    let disposable = vscode.commands.registerCommand('deepseek.generateCode', async function () {
        const editor = vscode.window.activeTextEditor;
        if (!editor) {
            vscode.window.showErrorMessage('No active editor found.');
            return;
        }
        const prompt = await vscode.window.showInputBox({
            prompt: 'Enter your code generation prompt',
            placeHolder: 'e.g., Write a Python function to calculate the factorial of a number.'
        });
        if (!prompt) {
            vscode.window.showErrorMessage('No prompt provided.');
            return;
        }
        const apiUrl = 'https://api.deepseek.com/v3/completions';
        const apiKey = 'your_api_key_here';
        try {
            const response = await axios.post(apiUrl, {
                prompt: prompt,
                max_tokens: 100,
                temperature: 0.7
            }, {
                headers: {
                    'Authorization': `Bearer ${apiKey}`,
                    'Content-Type': 'application/json'
                }
            });
            const generatedCode = response.data.choices[0].text;
            editor.edit(editBuilder => {
                const position = editor.selection.active;
                editBuilder.insert(position, generatedCode);
            });
            vscode.window.showInformationMessage('Code generated successfully!');
        } catch (error) {
            vscode.window.showErrorMessage('Failed to generate code: ' + error.message);
        }
    });
    context.subscriptions.push(disposable);
}

function deactivate() {}
module.exports = { activate, deactivate };
```

## 步骤 3：把命令写进 package.json

命令 `deepseek.generateCode` 必须登记，否则菜单里根本找不到：

```json
{"contributes": {"commands": [{"command": "deepseek.generateCode","title": "Generate Code with DeepSeek"}]}}
```

## 步骤 4：跑起来试试

按 F5 进调试，VS Code 会另开一扇窗口把你的插件加载进去。然后 Ctrl+Shift+P（macOS 上是 Cmd+Shift+P），搜 Generate Code with DeepSeek，回车，随便丢一句提示词进去，比如「写一个 Python 阶乘函数」，代码就该出现在光标处。

它的原话总结是：插件靠 DeepSeek V3 的接口出代码，记得把 apiKey 换成自己的，max_tokens 和 temperature 可以按需调。

## 我照着干，然后炸了

终端里依次执行：

```
yarn global add yo generator-code
yo code
cd deepseekv3-vscode
yarn install
yarn run watch
```

一运行就报错。翻代码才发现：依赖压根没装。补上 `yarn add axios`，再 watch，再运行——照旧报错，插件死活测不起来。

## 于是回头问它，它甩给我 14 条

它说别急，我们一条条排。清单如下：

1. 先看 yarn 和 vsce 在不在：`yarn --version`、`vsce --version`，缺了就 `npm install -g yarn vsce`。
2. 项目目录里补 `yarn install`，把依赖补齐。
3. 检查 `.vscode/launch.json`，大概是这个形状：

```json
{"version": "0.2.0","configurations": [{"name": "Run Extension","type": "extensionHost","request": "launch","args": ["--extensionDevelopmentPath=${workspaceFolder}"],"outFiles": ["${workspaceFolder}/out/**/*.js"],"preLaunchTask": "npm: watch"}]}
```

4. 检查 `.vscode/tasks.json` 里的编译任务：

```json
{"version": "2.0.0","tasks": [{"type": "npm","script": "watch","problemMatcher": ["$tsc-watch"],"isBackground": true,"presentation": {"reveal": "never"},"group": {"kind": "build","isDefault": true}}]}
```

5. `package.json` 里 `main` 要指向真正的入口，命令也要登记：

```json
{"main": "./out/extension.js","contributes": {"commands": [{"command": "deepseek.generateCode","title": "Generate Code with DeepSeek"}]}}
```

6. 确认 TypeScript 真的编译过了，跑 `yarn run watch`，正常会看到 `tsc -watch -p ./` 的字样。
7. apiKey 和 apiUrl 有没有换成真实值，填错必然调不通。
8. F5 调试，在新窗口里执行命令，没反应就翻调试控制台。
9. 调试控制台里的报错要仔细看，常见三类：接口请求挂了、TS 编译没过、命令没注册上。
10. 加 `console.log` 打点，比如打印「Sending request to DeepSeek API...」和 response.data。
11. 输出通道用 Ctrl+Shift+U（macOS 是 Cmd+Shift+U）打开，选 DeepSeek Code Generator。
12. 请求失败就把 error 里的细节挖出来：

```js
catch (error) {
    console.error('API Error:', error.response?.data || error.message);
    vscode.window.showErrorMessage('Failed to generate code: ' + error.message);
}
```

13. 测试时得有个打开的文档，没有活动编辑器它没地方插代码。
14. 用 Developer: Show Running Extensions 确认插件确实加载了。

结论：按这套走基本能定位问题；还不行就把错误日志贴给它。

## 真凶其实特别朴素

我缺的是全局工具链。执行 `npm install -g yarn vsce` 之后，代码终于跑起来了。

接着 F5、开新窗口、调命令、输提示词——又翻车。这次弹的是接口访问失败。

## 顺手发现：AI 也会睁眼说瞎话

我去官网翻 API 文档，一对照，它前面给的接口写法根本不对。这不就是那句老话，「ChatGPT 也可能会犯错，请核查重要信息」。圈里人对此太熟了：AI 会用极其自信的语气编出一段不存在的东西。加上那版界面实在谈不上好看，我决定让它继续改。

## Round 4：换 SDK，顺便把界面收拾一下

我的要求：UI 美化，改用 DeepSeek V3 的 Node.js SDK 重写。

它回得也很干脆，先装 SDK：

```
yarn add deepseek-v3-sdk
# 或者
npm install -g deepseek-v3-sdk
```

然后给出新版 src/extension.ts：

```ts
import * as vscode from 'vscode';
import { DeepSeekV3 } from 'deepseek-v3-sdk';

export function activate(context: vscode.ExtensionContext) {
    const outputChannel = vscode.window.createOutputChannel('DeepSeek Code Generator');

    let disposable = vscode.commands.registerCommand('deepseek.generateCode', async () => {
        const editor = vscode.window.activeTextEditor;
        if (!editor) {
            vscode.window.showErrorMessage('No active editor found.');
            return;
        }

        const codeType = await vscode.window.showQuickPick([
            'Python Function',
            'JavaScript Function',
            'TypeScript Interface',
            'Custom Prompt'
        ], {
            placeHolder: 'Select the type of code you want to generate'
        });

        if (!codeType) {
            vscode.window.showErrorMessage('No code type selected.');
            return;
        }

        let prompt = '';
        if (codeType === 'Custom Prompt') {
            prompt = await vscode.window.showInputBox({
                prompt: 'Enter your custom code generation prompt',
                placeHolder: 'e.g., Write a Python function to calculate the factorial of a number.'
            });
        } else {
            prompt = `Write a ${codeType} to ${codeType.toLowerCase()}.`;
        }

        if (!prompt) {
```

到这儿它就断了。

## 一点感受

让 AI 写代码这件事，真正花时间的从来不是写，而是排错：缺依赖、缺全局工具、接口地址不对、配置没对上。它给的方案看着完整，落到本机就是另一回事。所以官方文档该翻还得翻，报错日志该看还得看——把它当一个手速很快的实习生，而不是一个不会出错的架构师。

AI写插件翻车：DeepSeek接入VS Code

本来只想给编辑器加一个“自动写代码”的入口，没想到刚开工就被AI带偏了。它给出的方案里提到 deepseek-v3-sdk，看起来像模像样，可实际安装时根本找不到这个包。继续追问，它仍然说得非常笃定。最后只能回到官方文档，申请API密钥，把方案改成更可靠的调用方式。

这次调整的核心，是不再依赖虚构的SDK，而是使用OpenAI兼容客户端访问DeepSeek接口。初始化时需要两个关键配置：接口地址和密钥。接口地址指向DeepSeek的beta服务，密钥则通过环境变量读取，避免直接暴露。

核心文件可以放在 src/extension.ts。功能流程并不复杂：用户执行命令后，插件先确认当前是否有编辑器；如果没有，就提示无法继续。随后弹出选择项，让用户决定要生成Python函数、JavaScript函数、TypeScript接口，还是自己填写需求。选择完成后，插件会展示进度状态，并向模型发送请求。结果返回后，代码会被插入到当前光标位置，同时写入输出面板，方便排查问题。

整个实现可以拆成四个模块：第一是注册命令，把入口挂到扩展上下文；第二是创建输出通道，用于展示生成内容和错误信息；第三是收集用户输入，包括类型选择和自定义提示；第四是调用接口并处理返回结果。只要这四步顺畅，插件的基本闭环就完成了。

调试时，先用 yarn run watch 启动监听，再按F5打开新的扩展窗口。在新窗口里打开命令面板，搜索 Generate Code with DeepSeek，选择生成类型或输入自定义内容。正常情况下，代码会出现在当前文件中，输出面板也会同步显示。

这一轮折腾下来，最大的收获不是代码本身，而是提醒：AI生成的示例只能当草稿。尤其是涉及第三方依赖、API地址、密钥和版本差异时，必须以官方文档为准。把密钥配置、接口调用和编辑器交互理顺之后，这个代码生成小工具才算真正落地。

# 第 5 轮：给插件装上一块聊天屏

## 先说上一版的收尾

前面那段代码走到最后，其实已经把主干搭完了：调用 `openai.completions.create`，模型填 `deepseek-chat`，把提示词塞进 `prompt`，`max_tokens` 给到 1280；拿到 `completion.choices[0].text` 之后，用 `editor.edit` 把生成结果插到光标所在位置，再弹一句 “Code generated successfully!”，同时把代码写进 outputChannel 并 `show()` 出来。出错也不会闷着，`catch` 里既 `console.error`，又用 `showErrorMessage` 报给用户，错误详情同样落到输出通道。最后 `context.subscriptions.push(disposable)` 完成命令注册，`deactivate` 留空收尾。

问题也很直白：界面太糙了，用起来不像个正经工具。于是我把需求丢回给 DeepSeek，让它接着改。

## 第 5 轮

**我提的要求**

把交互做成 ChatGPT 那种聊天窗的样子，另外补一个进度提示。

**它给的答复**

改造思路是围绕聊天式交互加进度反馈展开的，具体落在三处：

一是聊天界面本身，改用 `vscode.WebviewPanel` 承载，视觉上贴近 ChatGPT 的对话页；二是等待反馈，借 `vscode.window.withProgress` 弹出进度条，让用户知道 AI 还在处理；三是真正的多轮交互，输入框里的问题提交后，回答会即时渲染在对话区域里。

## 重写后的代码

```ts
import * as vscode from 'vscode';
import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://api.deepseek.com/beta',
  apiKey: 'api密钥，请看'
});

export function activate(context: vscode.ExtensionContext) {
  const cmd = vscode.commands.registerCommand('deepseek.startChat', async () => {
    const panel = vscode.window.createWebviewPanel(
      'deepseekChat',
      'DeepSeek Chat',
      vscode.ViewColumn.One,
      { enableScripts: true, retainContextWhenHidden: true }
    );

    panel.webview.html = renderChatPage();

    panel.webview.onDidReceiveMessage(async (msg) => {
      if (msg.command !== 'sendMessage') return;

      const question = msg.text;
      panel.webview.postMessage({ command: 'addMessage', sender: 'user', text: question });

      try {
        await vscode.window.withProgress(
          {
            location: vscode.ProgressLocation.Notification,
            title: 'DeepSeek is: ' + err.message
        });
      }
    });
  });

  context.subscriptions.push(cmd);
}

function renderChatPage(): string {
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>DeepSeek Chat</title>
<style>
  body { font-family: Arial, sans-serif; margin: 0; height: 100vh;
         display: flex; flex-direction: column; }
  #chat { flex: 1; overflow-y: auto; padding: 10px; border-bottom: 1px solid #ddd; }
  .message { margin-bottom: 10px; white-space: pre-wrap; font-family: monospace; }
  .user { color: blue; } .ai { color: green; } .error { color: red; }
  #input { display: flex; padding: 10px; }
  #input input { flex: 1; padding: 10px; border: 1px solid #ddd; border-radius: 5px; }
  #input button { margin-left: 10px; padding: 10px 20px; background: #0078d4;
                  color: #fff; border: none; border-radius: 5px; cursor: pointer; }
</style>
</head>
<body>
  <div id="chat"></div>
  <div id="input">
    <input id="messageInput" type="text" placeholder="Type your message here..." />
    <button onclick="sendMessage()">Send</button>
  </div>
<script>
  const vscode = acquireVsCodeApi();
  window.addEventListener('message', (event) => {
    const m = event.data;
    if (m.command !== 'addMessage') return;
    const box = document.getElementById('chat');
    const line = document.createElement('div');
    line.className = 'message ' + m.sender;
    line.textContent = m.text;
    box.appendChild(line);
    box.scrollTop = box.scrollHeight;
  });
  function sendMessage() {
    const field = document.getElementById('messageInput');
    if (!field.value) return;
    vscode.postMessage({ command: 'sendMessage', text: field.value });
    field.value = '';
  }
</script>
</body>
</html>`;
}

export function deactivate() {}
```

## 改动重点

**对话页**：`WebviewPanel` 撑起整个界面，标题栏写 “DeepSeek Chat”，`enableScripts` 打开脚本能力，`retainContextWhenHidden` 保证面板被遮住再切回来时内容不丢。用户的问题和 AI 的答复都往同一个滚动容器里追加，新消息进来自动滚到底部。

**等待提示**：请求发出前后包一层 `withProgress`，位置选在 `ProgressLocation.Notification`，文案是 “DeepSeek is thinking...”，`cancellable` 设为 false。响应回来，提示自动收走。

**双向通信**：前端通过 `acquireVsCodeApi()` 拿到通道，`sendMessage()` 把输入内容 post 出去并清空输入框；后端收到后先回显用户那句话，再取模型输出回传，前端按 `sender` 上色——用户蓝、AI 绿、异常红。

## 用起来是什么感觉

敲下回车，VSCode 的通知区立刻浮出一条进度条，告诉你模型正在琢磨；等它答完，进度条自己消失，回复就落在聊天区里。

## 举个例子

输入 “Write a Python function to calculate the factorial of a number.”，对话区里会冒出这样一段：

```python
def factorial(n):
```

后面接着展开完整实现，全程都在聊天窗里完成，不用再靠插代码到编辑器这种笨办法。

# 一小时搭出 VSCode 对话区

把原本只能单次产出的生成器，改成可以连续问答的交互区，我大约花了一个小时。下面给出可直接运行的源码、配置与实操记录。

## 落地代码

主文件：`src/extension.ts`

```ts
import * as vscode from 'vscode';
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: 'https://api.deepseek.com/beta',
  apiKey: process.env.DEEPSEEK_API_KEY || 'YOUR_KEY'
});

export function activate(context: vscode.ExtensionContext) {
  context.subscriptions.push(
    vscode.commands.registerCommand('deepseek.openDialog', async () => {
      const panel = vscode.window.createWebviewPanel(
        'deepseekDialog',
        'DeepSeek Dialog',
        vscode.ViewColumn.One,
        { enableScripts: true, retainContextWhenHidden: true }
      );

      panel.webview.html = `<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
        body{font-family:Arial,sans-serif;margin:0;display:flex;flex-direction:column;height:100vh}
        #log{flex:1;overflow:auto;padding:10px;border-bottom:1px solid #ddd}
        .msg{margin-bottom:8px;white-space:pre-wrap}
        .human{color:blue}.model{color:green}.failure{color:red}
        #bar{display:flex;padding:10px}
        #bar input{flex:1;padding:8px}
        #bar button{margin-left:8px;padding:8px 16px}
      </style></head><body>
      <div id="log"></div>
      <div id="bar">
        <input id="box" placeholder="输入内容"/>
        <button onclick="submit()">发送</button>
      </div>
      <script>
        const api = acquireVsCodeApi();
        addEventListener('message', e => {
          const d = e.data;
          if (d.type === 'push') {
            const row = document.createElement('div');
            row.className = 'msg ' + d.role;
            row.textContent = d.value;
            const log = document.getElementById('log');
            log.appendChild(row);
            log.scrollTop = log.scrollHeight;
          }
        });
        function submit() {
          const box = document.getElementById('box');
          if (box.value) {
            api.postMessage({ type: 'ask', value: box.value });
            box.value = '';
          }
        }
      </script></body></html>`;

      panel.webview.onDidReceiveMessage(async (e) => {
        if (e.type !== 'ask') return;
        panel.webview.postMessage({ type: 'push', role: 'human', value: e.value });
        try {
          await vscode.window.withProgress(
            { location: vscode.ProgressLocation.Notification, title: '模型正在整理回复', cancellable: false },
            async () => {
              const result = await client.completions.create({
                model: 'deepseek-chat',
                prompt: e.value,
                max_tokens: 1280
              });
              const answer = result.choices[0].text;
              panel.webview.postMessage({ type: 'push', role: 'model', value: answer });
            }
          );
        } catch (err: any) {
          panel.webview.postMessage({ type: 'push', role: 'failure', value: '生成失败：' + err.message });
        }
      });
    })
  );
}

export function deactivate() {}
```

配置：`package.json`

```json
{
  "name": "deepseek-dialog",
  "displayName": "DeepSeek Dialog",
  "description": "Chat with DeepSeek in VS Code",
  "version": "0.0.1",
  "publisher": "your-publisher-name",
  "engines": { "vscode": "^1.75.0" },
  "activationEvents": ["onCommand:deepseek.openDialog"],
  "main": "./out/extension.js",
  "contributes": {
    "commands": [
      { "command": "deepseek.openDialog", "title": "Open DeepSeek Dialog" }
    ]
  },
  "scripts": {
    "vscode:prepublish": "npm run compile",
    "compile": "tsc -p ./",
    "watch": "tsc -watch -p ./",
    "lint": "eslint src --ext ts",
    "test": "npm run compile && node ./out/test/runTest.js"
  },
  "devDependencies": {
    "@types/vscode": "^1.75.0",
    "@types/node": "16.x",
    "eslint": "^8.0.1",
    "typescript": "^4.8.4"
  },
  "dependencies": { "openai": "^4.0.0" }
}
```

外观最后如配图（2025-01-08 22.42.26）。发起请求时，视窗边缘会浮现反馈动效（2025-01-08 22.42.53），避免空等。

开头那段递归示例（基线返回 1，其余乘以自身）只是早期联通测试，跑通后可删。

## 6. 收尾说明

改造后，产出不再是一次性输入输出，而更像常见对话式 AI：双方来回交流，配合反馈动效，操作更有感知。整体思路并不复杂，关键是把网页视图和主进程之间的通道理顺。

## 🚀 收尾感受

从开工到跑通大约六十多分钟，生成式辅助确实能压缩开发周期。开发者应尽早把这些能力接进日常工具链，尽快提升能力层级，避免被新工具甩开💔

## 实操难点

模型给出的程序并非总能源码即用。出现失败时，可让它帮忙定位原因，再按建议排查；若仍不通过，就回到接口说明，核对参数用法——资料比猜测更可靠。

## 下一轮打磨

主体能力已经跑通，外观仍需继续打磨，接下来两件事排上日程：

1. 把对话区域放进 VSCode 左侧边栏，形成常驻交互区（参考图：2025-01-08 22.53.14）。
2. 增加依据前文内容的补全：只输入少量字符就能预测后续片段，体验更顺滑。

结尾再说一句：谢谢阅读，欢迎留言聊聊你的实现思路～