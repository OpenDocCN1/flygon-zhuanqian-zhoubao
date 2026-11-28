# Codex 接 API：不折腾网络







安装文件不便直传，请到飞书文档自取：

https://pa3qr8fhvzg.feishu.cn/docx/K56qdX21uoBpJLxfq9GcxvK7n0e?from=from_copylink

# 一、先把 Codex 装好

## (1) Windows 端

### 1 打开 Microsoft Store

在桌面左下角搜索框键入 Microsoft Store，启动商店。

![](img/7da326489f95e3f97e407996295bdb37.png)

### 2 找到 Codex 并装上

检索 Codex，看到条目后点安装。

![](img/d31c833994dcab5831b6a8298909a196.png)![](img/b5e4eb14b5b93b401e2046263075ae6e.png)

### 3 商店白屏？用 VSCode 绕一下

若商店页面只显示空白，可改走 VSCode 路线。

VSCode 可取两种：官网包或本地文件。

1 官网包（需自备代理）：https://code.visualstudio.com/Download

2 本地文件（更稳妥）：

VSCodeUserSetup-x64-1.118.1.exe

首次启动会进入引导，按页面提示走完；英文不熟可截图翻译。

![](img/dfd5fa4098e51e671c7236f8df636b9b.png)

![](img/cb5382283625aa05645eb59d1a3d8b34.png)

Codex 扩展就位后，按图中步骤打开。

![](img/be34faaf910679e305271b067372d835.png)

### 4 从官网直接取 Codex（需自备代理）

1 用 Chrome 访问：https://chatgpt.com/codex/cloud

进入 Codex 应用区。

![](img/4bf42f04ef0980a0bb20becfbad27111.png)

选取 Windows 包。

![](img/3a95c817d92b245728f47aee00e6a0d6.png)

在浏览器下载列表里找到文件。

![](img/f0dd2344d5050effdee902da7d2719de.png)

双击运行。

![](img/af94378a851b1b796ae384bfc5746639.png)

### 5 离线包方案

Codex Installer.exe

部分机器可由此装好；若不理想，回到上面任一方式。

## (2) Mac 端

官方获取地址（需自备代理）

Apple Silicon 芯片 Mac：

https://persistent.oaistatic.com/codex-app-prod/Codex.dmg

Intel 芯片 Mac：

https://persistent.oaistatic.com/codex-app-prod/Codex-latest-x64.dmg

官方页面：

https://developers.openai.com/codex/app

# 二、准备 API 中转运行环境（注意：这里说的是 API 中转，并非网络代理）

## (1) Windows 版

### 1 获取 Node.js

入口：https://node.org.cn/en

选择获取 Node.js。

![](img/8743ac040ee636d3a12f51d5f506345f.png)

取 Windows 包。

![](img/af2d8f009a96deb491d48adf0fd953a7.png)

安装时连续下一页，但遇到该选项务必勾选 Automatically install。

![](img/82019537a752a3fb96bd2fc97ce226c2.png)

### 2 呼出运行窗口

按 Win+R，输入 cmd。

![](img/a895d84e05bb61009d3c919d35e6b5aa.png)

### 3 验证 Node.js

命令行里键入 node -v，若回显版本，说明就绪。

![](img/8ed030234b9ae62b80921e92de3bb0ba.png)

某些机器会显示另一种画面，只要无错误，也算完成。

![](img/ed5286620de5b67b5da0f6f1cd4d9e16.png)

### 4 装入 Codex CLI

确认 Node.js 可用后，执行：

npm install -g @openai/codex

粘贴并回车，等待流程结束。

![](img/35dad9eaa7722a62a6b41e78551bcc59.png)

通常很快；如果拖过五分钟仍没结束，可切国内源：

npm config set registry https://registry.npmmirror.com

npm install -g @openai/codex

![](img/2fbc7d6fa274037a7130d8c051f2b29f.png)

看到完成提示后，键入 codex 验证。

![](img/8f07fe6ec28b1200092be74452d0f53b.png)

Windows 到此结束，可用 cc-switch 接 API：

https://pa3qr8fhvzg.feishu.cn/docx/K56qdX21uoBpJLxfq9GcxvK7n0e#share-GLXmd63sgoqLy1xe2bEcFo1KnkE

## (2) Mac 版

### 1 获取 Node.js

入口：https://node.org.cn/en

### 2 搜索终端

从顶部搜索栏输入终端并启动。

![](img/e698fdd84d641128a323c7d59d2084b1.png)

### 3 检查 Node.js

终端键入 node -v，出现版本即可继续。

![](img/7b54a9786bee5ef52de9cc7ce56bf163.png)

### 4 装入 Codex CLI

Node.js 就绪后执行：

npm install -g @openai/codex

![](img/bb743f135e1d731588c29fec453f7af6.png)

无报错即成功；接着键入 codex 运行。

常见错误可这样修：

![](img/f6ad21afb1d4b79ea8ef339971552741.png)

mkdir -p ~/.npm-global

npm config set prefix ~/.npm-global

echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.zshrc

source ~/.zshrc

npm install -g @openai/codex

整段粘贴后回车；若要求密码，照常输入。

Mac 到此结束，可用 cc-switch 接 API：

https://pa3qr8fhvzg.feishu.cn/docx/K56qdX21uoBpJLxfq9GcxvK7n0e#share-GLXmd63sgoqLy1xe2bEcFo1KnkE

# 三、拿到自己的 API 密钥（已持有可跳过）

## （1）注册中转平台

入口：https://api.shqbb.com/register?aff=sw0f

### 1 建账号

点入注册页，设置用户名与密码并记牢，然后登录。

![](img/2d8bd5587197540a0923c13ab3dff5b6.png)

### 2 买额度并充值

可到淘宝买额度，再回站内兑换。

该入口对应此商家，也可换别家；每家会配自己的中转地址。我试过多家，这家降智更少、价格更低，约为官方便宜三成。若你已有可用接口，也可直接使用自己的。

![](img/862fe2a14ef15183c093587bc61dbd39.png)![](img/7f292e0b38063908cc74591d10c68573.png)

1 鼠标移到头像，打开钱包管理。

![](img/692cec3b15dafacf3703d3ad522a01ef.png)

2 填入淘宝取得的兑换码。

![](img/1965dd7d1b4c78bec43eb2c3254cc092.png)![](img/44f291c8df1b29e00a8e5c88c01dd0a0.png)

### 3 兑换后建立令牌

1 进入令牌页。

![](img/ca3d7e207672110b6eaa4bc1db595dca.png)

2 新增一条。

![](img/9babca411a3f817bcb5f09f9b2a381f0.png)

名称随意，分组选 GPT/Codex pro 渠道，期限设为永久，额度设为不限，其余不改，提交。

![](img/2f93beffe8fb0eb11aa61cdd32af42f1.png)

### 4 保存密钥

回到令牌列表，复制并妥善留存。

![](img/32842cc102048371e7f82252a9398386.png)

### 5 取接口地址

1 看控制台旁边的 API 信息。

![](img/bba6277f348f6c3f1442a95d9cc2636d.png)

2 先选 https://api.shqbb.com；若不通，再换线路。

注意：在 cc-switch 里填写时，末尾补 /v1。

示例：

https://api.shqbb.com/v1

![](img/081562baa96786e61c56e3773bbe9f8d.png)

# 四、cc-switch 接入（配置 API 调用，不是网络代理）

## （1）取得 cc-switch

### 获取入口

1 GitHub 页面（需自备代理）

https://github.com/farion1231/cc-switch

2 Windows 包，保存到本机：

CC-Switch-v3.12.3-Windows-Portable (1).zip

3 Mac 包，保存到本机：

CC-Switch-v3.14.1-macOS.dmg

## (2) 在 cc-switch 里添加你的 API

### 1 打开首页，选 GPT

当前用 Codex，因此进入 GPT 图标。

![](img/ecad6ff34ad43bb8e6963380be15185f.png)

### 2 先补一个官方账号

建议先加官方账户，方便日后切个人号。

按加号，选 OpenAI Official，保存。

![](img/78fb68ae7b15d7daa69b1bae7f705631.png)![](img/7ecbdd5d34357c8c1150b0349c874838.png)

### 3 添加自定义账号

先拿两样东西：密钥与接口地址。前文已说明，找不到可回看。

1 进入 GPT 图标页，按加号。

![](img/78fb68ae7b15d7daa69b1bae7f705631.png)

2 选自定义。

![](img/ac9a4275044cfb5a739defe34ccd2634.png)

名称随便，官网链接留空，API Key 粘贴密钥，接口地址带 /v1，模型名填 gpt-5.5，其余不动，保存。

![](img/6bcbf45671a20b78dad9473268d25f3b.png)

### 4 启用

保存后点启用。

![](img/698561a8e55700cf6ffe9bd1fb4f1852.png)

初次启用若要求登录，选其他方式。

![](img/12529fd5b99fea054e3acd5e10ec17b8.png)

填入先前复制的密钥。

![](img/01c03c0bd850b9b3f23b09db87cba4a3.png)

启用成功后随意提问；能回复就说明通了，可正式使用。

![](img/0168fcbbe27694c44052686227f2cea7.png)

# 五、其他提醒

若按上述完成，第四章末也走完，对话后 Codex 正常回复，说明没问题，可开始用。

若使用中报错，可找购买 API 的商家客服协助。