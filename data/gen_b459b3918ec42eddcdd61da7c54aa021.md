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