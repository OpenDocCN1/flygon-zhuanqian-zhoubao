# Obsidian 接 AI 大模型：8 家平台逐步配置指南

想让 Obsidian 也拥有 AI 对话能力？这篇指南涵盖国内 5 家和海外 3 家主流平台，从注册账号到成功对话，每一步都标清楚点哪里，新手照做即可。

## 先理清几个基础概念（约 1 分钟读完）

**API**  
类似“后门通道”。平时你登录 ChatGPT 官网聊天，而 API 则让你在 Obsidian 等任意软件里直接调用 AI 能力。

**API Key**  
相当于“一把钥匙”。AI 公司颁发给你，凭此钥匙 Obsidian 才能与 AI 通信，也用于识别身份和扣费，人人不同。

**Base URL**  
即 AI 服务的“地址”。告诉 Obsidian AI 所在服务器的位置，凭钥匙敲门，即可建立连接。

**模型名称**  
同一家 AI 公司常有多个模型，好比餐厅菜单上的不同菜品，你需要指定想点哪一个。

**费用**  
国内大部分平台对新用户有免费额度，足够使用数月。OpenAI 需要先充值，其余海外平台多也有免费额度。下文会逐一标注。

---

## 第一步：安装 Copilot 插件（所有方案通用）

无论接入哪家，都要先装好插件。推荐「Copilot」，界面友好、配置简单。

1. 启动 Obsidian。  
2. 点左下角齿轮图标打开设置。  
3. 左侧列表找到“第三方插件”并点开。  
4. 若页面中间显示“安全模式：已开启”，旁边有个紫色/蓝色开关，点击关闭，弹出确认框后选择“关闭安全模式”。  
5. 页面会出现“浏览社区插件市场”按钮，点击。  
6. 等待加载（慢的话见文末“插件装不上怎么办”），加载完后出现搜索框。  
7. 搜索框输入 Copilot，找到作者 Logan Yang、图标为机器人脑袋的“Copilot”，点击进入。  
8. 点“安装”，等几秒钟，按钮变为“启用”后再点一次。  
9. 关闭设置窗口。  
10. 验证：看右侧边栏图标区，是否出现聊天气泡💬图标。点击它，若能展开 AI 聊天面板（暂时还不能对话，因为没填 Key），说明插件安装成功。

---

## 第二步：选定 AI 平台并获取 API Key

下面列出 8 个主流平台，任选其一即可，无需全注册。

**我的推荐：**

- 零基础新手、不想折腾、国内用户 → DeepSeek 或 硅基流动（免费额度多、无需科学上网、模型聪明）  
- 想用最聪明模型 → DeepSeek 或 Claude  
- 想用稳定的老牌服务 → OpenAI  

---

### 🇨🇳 国内方案一：DeepSeek（强烈推荐）

**为什么选它**  
目前国内最强大模型之一，推理能力出众，价格极低（比 OpenAI 便宜几十倍），注册送免费额度，无需科学上网。

**费用情况**  
新用户注册送 500 万 tokens（可对话几千次），用完后充值也很便宜，1 元能用很久。

**注册并获取 API Key**

在浏览器地址栏键入 https://platform.deepseek.com/ 并回车。页面打开后点右上角“注册”（英文界面找“Sign Up”）。输入手机号，获取验证码，填入，设置密码，完成注册。注册后自动登录，进入控制台。左侧菜单找到“API Keys”（或“API密钥”）并点击。右侧出现“创建 API Key”（或“Create API Key”），点击。弹出框中为密钥起个名字，例如 obsidian，确定。屏幕会显示一串以 sk- 开头的密钥，**必须立即复制**！选中后按 Ctrl+C，粘贴到记事本保存。该密钥只显示一次，关闭后再也找不到。

**你将得到：**

- API Key：sk-xxxxxxxxxxxxxxxx  
- Base URL：https://api.deepseek.com/v1  
- Model Name：deepseek-chat（日常对话）或 deepseek-reasoner（深度思考）

**在 Copilot 里配置**

回到 Obsidian，点左下角齿轮，左侧列表下翻至“第三方插件”区域，找到“Copilot”并进入设置。找到“LLM Provider”或“AI Provider Settings”区域。点“Add Custom Model”（添加自定义模型）。在弹出表单里如实填写，每个字都要准确。填完后点“Save”或“Add”。回到 Copilot 设置主页，找到“Default Model”下拉菜单，选择刚添加的“DeepSeek”。关闭设置。

**验证是否成功**

点击右侧边栏聊天气泡💬图标打开 AI 聊天面板。底部输入框输入“你好，请做一下自我介绍”并回车。几秒后 AI 回复并自我介绍为 DeepSeek，即配置成功！🎉

若报错，检查 API Key 是否完整、Base URL 是否有误。最常见问题：Base URL 末尾多了斜杠或少了 /v1。

---

### 🇨🇳 国内方案二：智谱 AI（GLM 模型）

**为什么选它**  
清华系团队打造，国内老牌 AI 平台，模型稳定，有免费额度，全中文界面，新手友好。

**费用情况**  
新用户有免费额度（通常几百万 tokens）。glm-4-flash 模型完全免费不限量。

**注册并获取 API Key**

浏览器打开 https://open.bigmodel.cn/。点右上角“注册”，用手机号注册（输入号码 → 获取验证码 → 填入 → 设密码 → 完成）。注册成功后登录，进入“开发者控制台”。左侧菜单找到“API密钥”或“API Keys”并点击。点“创建 API 密钥”按钮。复制显示的一长串字符，粘贴到记事本保存。

**你将得到：**

- API Key：刚复制的那串  
- Base URL：https://open.bigmodel.cn/api/paas/v4  
- Model Name：glm-4-flash（免费）或 glm-4-plus（更聪明，收费）

**在 Copilot 里配置**

Obsidian → 齿轮 → 左侧找到“Copilot” → 点击。找到“Add Custom Model” → 点击。填写上述信息。保存，把默认模型切换为“智谱 AI”，关闭设置。

**验证**

右侧聊天面板 → 输入“你好” → 发送 → AI 回复即成功。

---

### 🇨🇳 国内方案三：通义千问（阿里云）

**为什么选它**  
阿里巴巴出品，性能强劲，尤其擅长中文理解和长文本处理。

**费用情况**  
新用户有免费额度。qwen-turbo 模型非常便宜。阿里常搞活动送额度。

**注册并获取 API Key**

浏览器打开 https://dashscope.aliyun.com/。点右上角“登录/注册”。有支付宝可直接扫码登录（最方便），没有则用手机号注册阿里云账号。登录后进入“百炼控制台”。左侧菜单找到“API-KEY 管理”并点击。若页面提示需开通服务，点“开通”（免费，不扣费）。点“创建新的 API-KEY”按钮，系统生成密钥，点“复制”按钮复制，粘贴到记事本保存。

**你将得到：**

- API Key：刚复制的  
- Base URL：https://dashscope.aliyuncs.com/compatible-mode/v1  
- Model Name：qwen-turbo（快且便宜）或 qwen-plus（更聪明）或 qwen-max（最强）

**在 Copilot 里配置**

进入 Copilot 设置 → Add Custom Model → 填写。保存 → 切换默认模型 → 验证。

---

### 🇨🇳 国内方案四：硅基流动 SiliconFlow（免费模型最多）

**为什么选它**  
模型聚合平台，上面有众多免费模型（包括 Qwen、DeepSeek、ChatGLM 等），注册一个平台即可用多家模型。新手想免费体验多种模型，选这个很合适。

**费用情况**  
很多模型完全免费。注册还送额度用于收费模型。

**注册并获取 API Key**

浏览器打开 https://cloud.siliconflow.cn/ 并回车。点右上角“注册”，手机号注册，验证码，完成注册并登录。登录后在控制台，左侧菜单找到“API密钥”并点击。点“新建 API 密钥”，起个名字（比如 ob），确定，复制显示的密钥保存。

**你将得到：**

- API Key：刚复制的  
- Base URL：https://api.siliconflow.cn/v1  
- Model Name（免费模型，任选）：  
  - Qwen/Qwen2.5-7B-Instruct（通义千问小杯，免费）  
  - deepseek-ai/DeepSeek-V2.5（DeepSeek，免费）  
  - THUDM/glm-4-9b-chat（智谱，免费）  
  - Pro/Qwen/Qwen2.5-7B-Instruct（加速版，免费）

**在 Copilot 里配置**

保存 → 切换默认模型 → 验证。

---

### 🇨🇳 国内方案五：月之暗面 Kimi

**为什么选它**  
Kimi 擅长处理超长文本（支持 20 万字长文），若经常需要 AI 总结很长文章或文档，很合适。

**费用情况**  
新用户有免费额度。moonshot-v1-8k 模型价格适中。

**注册并获取 API Key**

浏览器打开 https://platform.moonshot.cn/ 并回车。点“注册”，用手机号注册登录。登录后进入控制台，左侧菜单找到“API Key 管理”并点击。点“新建”，起名字，创建，复制密钥保存。

**你将得到：**

- API Key：刚复制的  
- Base URL：https://api.moonshot.cn/v1  
- Model Name：moonshot-v1-8k（普通对话）或 moonshot-v1-32k（长文本）或 moonshot-v1-128k（超长文本）

**在 Copilot 里配置**

保存 → 切换默认模型 → 验证。

---

### 🌍 海外方案一：OpenAI（GPT-4o / ChatGPT）

**为什么选它**  
最老牌 AI，全球使用最广泛，生态最成熟。GPT-4o 综合能力很强。

**费用情况**  
⚠️ 没有免费额度。必须先充值才能用。最低充值 5 美元。需要国外信用卡（Visa/Mastercard）。

**前提条件**  
⚠️ 需要科学上网工具（VPN）。没有的话建议用国内方案。

**注册并获取 API Key**

确保科学上网工具已打开。浏览器打开 https://platform.openai.com/ 并回车。点“Sign up”注册，可用邮箱，也可用 Google 账号直接登录。注册过程中可能需验证手机号。⚠️ 国内手机号可能无法使用。如遇此问题，需国外手机号（可用接码平台）或改用国内方案。注册成功并登录后，进入 OpenAI 控制台。先充值：点左侧菜单“Settings”→“Billing”→“Add payment method”，绑定信用卡，充值至少 5 美元。充值完成后，点左侧菜单“API keys”→“Create new secret key”，起个名字，点“Create secret key”。⚠️ 屏幕显示密钥（sk- 开头），立刻复制保存！只显示一次！

**你将得到：**

- API Key：sk-xxxxxxxx  
- Base URL：https://api.openai.com/v1  
- Model Name：gpt-4o-mini（便宜实用）或 gpt-4o（更强但更贵）或 gpt-4.1-mini（最新的）

**在 Obsidian Copilot 里配置**

Copilot 原生支持 OpenAI，配置更简单：Obsidian → 齿轮 → 左侧找 Copilot → 点击。设置页找到“OpenAI API Key”输入框（通常在最上面显眼位置），直接粘贴 sk- 密钥。找到“Default Model”，下拉菜单选 gpt-4o-mini 或 gpt-4o。保存关闭，完成。

---

### 🌍 海外方案二：Claude（Anthropic）

**为什么选它**  
Claude 公认写作能力最强、最“聪明”的模型之一，特别擅长长文写作、分析、编程。若经常让 AI 写文章、做分析，Claude 是首选。

**费用情况**  
新用户注册有 5 美元免费额度（可能随时间变化），用完后需充值。

**前提条件**  
⚠️ 需要科学上网。注册可能需要国外手机号。

**注册并获取 API Key**

开启科学上网。浏览器打开 https://console.anthropic.com/ 并回车。点“Sign up”，用邮箱或 Google 账号注册。注册过程中需验证手机号（可能需要国外号码）。注册成功登录后，在控制台找到“API Keys”（左侧菜单）并点击。点“Create Key”，起名字，创建，复制密钥保存（以 sk-ant- 开头）。

**你将得到：**

- API Key：sk-ant-xxxxxxxx  
- Base URL：https://api.anthropic.com/v1  
- Model Name：claude-sonnet-4-20250514（性价比最高）或 claude-opus-4-20250514（最强）

**在 Obsidian Copilot 里配置**

Copilot 通常原生支持 Anthropic/Claude：Copilot 设置页面 → 找到“Anthropic API Key”输入框 → 粘贴密钥。默认模型选 Claude 相关选项。若没有专门的 Anthropic 配置项，就用自定义模型方式。

⚠️ 注意：Claude API 格式与 OpenAI 不完全一样。若 Copilot 有专门“Anthropic”选项就用那个；若只能选 OpenAI Compatible，可能需换用下文“中转方案”。

---

### 🌍 海外方案三：Google Gemini

**为什么选它**  
Google 的 Gemini 模型免费额度多，综合能力强。API 申请最简单，有 Google 账号即可。

**费用情况**  
Gemini 1.5 Flash 有大量免费额度（每分钟 15 次请求），个人用完全够。

**前提条件**  
⚠️ 需要科学上网。需要 Google 账号。

**注册并获取 API Key**

开启科学上网。浏览器打开 https://aistudio.google.com/ 并回车。用 Google 账号登录（无账号先去 gmail.com 注册一个）。登录后进入 Google AI Studio 界面，点左侧菜单“Get API key”（获取 API 密钥）。点“Create API key”，选一个 Google Cloud 项目（无则点“Create API key in new project”自动创建新项目）。几秒后密钥生成，点“Copy”复制，保存到记事本（密钥以 AIza 开头）。

**你将得到：**

- API Key：AIzaSy...  
- Base URL：https://generativelanguage.googleapis.com/v1beta/openai  
- Model Name：gemini-2.0-flash（免费快速）或 gemini-1.5-pro（更强）

**在 Obsidian Copilot 里配置**

若 Copilot 有专门的 Google/Gemini 选项，直接填 API Key 并选模型即可。若没有，用自定义模型方式（Google 现已支持 OpenAI 兼容格式）：保存 → 验证。

---

## 🔀 替代方案：用中转站（解决海外模型访问问题）

如果你在访问海外 AI 平台时遇到网络限制，可以考虑使用中转站作为备选方案，绕过直接连接的障碍，让 Obsidian 顺利调用海外模型。具体操作请根据所选中转服务的指引进行配置。

---

配置完成后，你就可以在 Obsidian 里随时调用 AI 了，无论是笔记润色、内容总结还是代码辅助，都能大幅提升效率。选一个最适合自己的平台，动手试一下吧！