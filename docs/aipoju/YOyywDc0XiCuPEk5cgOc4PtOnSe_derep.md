# Claude Code自动采素材库，手机也能直接操作（可直接复制部署）

> 来源：https://my.feishu.cn/docx/RebddPK7wod0n7x0QqGcSh0hn2f

# 躬行实践，方知真谛

- 观星

大家好，我是观星。2024年4月辞职，专心投入AI方向。以下是我的身份标签：

+ 🎖️ 破局行动家/星火师  
+ 🎖️ 退役特种兵  
+ ⌨️ AI 写作与设计变现项目·聚光矩阵投流  
+ 🎥 AI 副业 IP  
+ 💰 AI 赛道变现突破100万  
+ 💰 带领1000+学员实现200万+变现  
+ 精华帖：【AI 代写】关于如何蛊惑我妈通过代写月入5000+  
+ 精华贴：【胎教级教程】提示词 0-1 入门到入土，一条价值1.2万的提示词商单拆解  
+ 精华帖：【胎教级】小红书聚光投放3个月从0到月利润15万+  
+ 精华帖：【AI工作流】PPT/商业计划书获客 - 抖音自然流  
+ 精华帖：【万字复盘】AI设计变现，一年拿下SU7Ultra  

最近我一直在研究 OpenClaw 养虾。

![](img/a35c2af34335234afe0d6e5b19084004.png)

坦白说，一开始我也挺兴奋——一群 AI Agent 自动跑任务，听起来挺酷。但实际玩了半个月后，我得出一个可能不太讨喜“养虾”玩家的结论：

龙虾只是干活的，真正的大脑其实是 Claude Code。

不是说 OpenClaw 一无是处，它确实能跑通很多场景。问题是 Bug 实在太多——任务跑着跑着就莫名其妙挂了、Agent 之间互相掐架、配置稍微复杂点就开始抽风。动不动就自己把自己改坏了，医者不能自医，我花在排查问题上的时间反而比干正事还多。更重要的是，龙虾能做的事，Claude Code 一句话就能搞定，而且更稳、更灵活，出错了还能自己修复。龙虾更多只是给你一个窗口和定时自动化。

龙虾适合什么？适合「规则明确、重复度高」的简单任务，比如定时发消息、固定格式回复。但凡涉及需要理解上下文、做判断、处理异常的活儿——比如采集内容、分析竞品、提炼知识点——Claude Code 完胜。

所以我后来把核心工作流全部迁到 Claude Code 上，龙虾只保留了几个纯机械的定时任务。

踩过不少坑，走过不少弯路。这篇帖子就是把我最终跑通的、对普通人真正有用的那套流程完整拆解出来。不讲花里胡哨的概念，就讲：怎么让 AI 把你散落在全网的知识、数据、素材，自动采集回来、读完、提炼成你随时能用的东西。

---

先说我之前遇到的问题，你大概率也有——

去年我加入了不少付费社群、购买了十几套课程、关注了一百多个竞争对手账号。

结果呢？精华帖浏览完就忘，飞书文档保存了未阅读，公众号文章收藏了却成了吃灰。最离谱的一次是写方案时，明明记得有位大咖分享过一个非常棒的拆解框架，翻了半天也没找到——最后只好凭记忆瞎写。

这种「信息明明看过，用的时候死活找不到」的感觉，我猜你也有。

后来我想通了一件事：问题不在于「学得不够多」，而在于没有一个系统帮你把看过的东西沉淀下来。你的脑袋应该用来思考，不该用来当硬盘。

所以我搭建了这套系统——向 AI 下达一条指令，它帮你：

```
采集 → 全文阅读 → 提炼知识点 → 结构化归档 → 存入你的知识库
```

知识星球的精华帖、飞书里的文档、公众号的长文、竞品账号的内容、行业数据……全部都能采集。

手机也能运行——通勤路上下达一条指令，到了公司打开电脑就能看到整理好的笔记。

![](img/7430c8f81858365be022f3ab5ad028c0.png)

![](img/2ae310c45cd9147ca33062b0e8294af5.png)

这篇教程就是我实际在用的完整工作流，打磨完直接开源。你不用懂代码——把本文丢给你的 Claude Code，它会自动安装所有工具、跑完整个流程，遇到需要你操作的地方（比如拿 Cookie、登录账号）会一步步引导你。

---

## 📖 本文导览

> 全文篇幅较长，按需跳读。第一次使用的朋友从头开始阅读即可，AI 会自动引导你。

---

## 🛠️ 第零步：搭建你的 AI 工作站（已安装的可跳过）

> 本方案由 Obsidian、Claude Code、Claudian 三部分组成。接下来我会手把手教你从零安装，Claude Code 读到此处也会自动排查并补全缺少的组件。

### 一句话概括这三者的分工

```
┌─────────────────────────────────────────────┐
│  Obsidian（知识库软件）                        │
│  ┌───────────────────────────────────────┐  │
│  │  Claudian 插件（AI 管家）               │  │
│  │  ┌─────────────────────────────────┐  │  │
│  │  │  Claude Code（AI 大脑）           │  │  │
│  │  │  负责执行所有采集、分析、写入操作    │  │  │
│  │  └─────────────────────────────────┘  │  │
│  │  负责把 Claude Code 嵌入 Obsidian       │  │
│  └───────────────────────────────────────┘  │
│  负责存储和展示你的所有笔记                     │
└─────────────────────────────────────────────┘
```

简单来说：

+ **Obsidian** = 本地知识仓库，笔记本地存储，支持检索与双向链接，数据永不丢失  
+ **Claude Code** = AI 的大脑与执行端，负责完成采集、分析、写文件等全部动作  
+ **Claudian** = 沟通桥梁，让你直接在 Obsidian 内和 Claude Code 对话，无需切换终端  

---

### 一、安装 Obsidian（约 5 分钟）

1. **下载**：访问 https://obsidian.md/download ，下载适合你系统的版本  

1. **安装**：  
   - **Windows**：双击 .exe 文件，建议安装到 D 盘（例如 D:\Tools\Obsidian）  
   - **Mac**：双击 .dmg 文件，将图标拖入应用程序文件夹  

1. **创建知识库**：首次打开 → 点击「新建知识库」→ 起个名字 → 选择位置 → 创建  

1. **基础设置**：  
   - 若界面为英文 → ⚙️ 设置 → 常规 → 语言 → 简体中文 → 重启  
   - **开启第三方插件**（必做）：⚙️ 设置 → 第三方插件 → 关闭安全模式 → 确认  

> ✅ 出现「已安装插件」区域，即表示 Obsidian 搭建完成。

---

### 二、部署 Claude Code（约 10 分钟）

> ⚠️ Claude Code 是整套体系的核心引擎。安装它不仅仅是下载软件那么简单，必须走完安装、登录、验证三步，Claudian 才能正常运作。

#### 2.1 安装 Claude Code 命令行工具

**Windows 用户：**

1. 按 Win + X → 选择「终端(管理员)」或「PowerShell(管理员)」  

1. 粘贴并执行：

```
irm https://claude.ai/install.ps1 | iex
```

1. 关闭当前窗口，重新打开一个新窗口（让系统识别新安装的命令）  

1. 输入 `claude --version`，看到版本号即代表成功  

> ❌ 提示需要 Git Bash？→ 先执行 `winget install Git.Git` 安装 Git，重新打开窗口后再安装一次  

> ❌ 提示找不到命令？→ 关闭所有 PowerShell 窗口重新打开。若仍不行，重启电脑。

**Mac 用户：**

1. 打开终端（Command + 空格 → 搜索「终端」）  

1. 粘贴并执行：

```
curl -fsSL https://claude.ai/install.sh | bash
```

1. 输入 `claude --version`，看到版本号即代表成功  

#### 2.2 首次运行并完成登录认证（最关键的一步！）

安装 CLI 之后，你需要**运行一次 `claude` 完成登录认证**，否则后面的 Claudian 会报错无法连接。

1. 在终端（PowerShell / Terminal）中输入：

```
claude
```

1. 首次运行会弹出浏览器，让你**登录 Anthropic 账号**：  
   - 已有账号 → 直接登录  
   - 没有账号 → 点击注册，使用邮箱注册一个  
   - 登录成功后浏览器会显示「认证成功」，回到终端  

1. 终端会出现 Claude Code 的交互界面，表示连接成功  

1. 输入 `/exit` 退出（或按 Ctrl+C）  

> ⚠️ **必须完成这一步！** Claudian 插件本质上是在 Obsidian 里调用 Claude Code，如果 Claude Code 本身未登录，Claudian 会直接报错。

#### 2.3 选择 AI 服务方案

Claude Code 需要一个有效的订阅才能使用：

> 💡 Pro 和 Max 可以在闲鱼代充，比官方便宜。

#### 2.4 验证 Claude Code 是否可用

```
claude &quot;你好，请回复一句话确认你能正常工作&quot;
```

看到 AI 回复了内容 → ✅ Claude Code 部署完成！

> ❌ 报错 401 或 authentication failed？→ 重新执行 `claude` 登录一次  

> ❌ 报错 subscription required？→ 你的 Anthropic 账号没有有效订阅，去 claude.ai 开通  

---

### 三、安装 Claudian 插件（约 10 分钟）

> Claude Code 本身已能独立运行。装上 Claudian 只是为了让你在 Obsidian 界面内直接和 AI 对话，免去频繁打开终端的麻烦。

1）安装 BRAT（插件安装器）

Obsidian 设置 → 第三方插件 → 点击「浏览」→ 搜索 BRAT → 安装 → 启用  

2）使用 BRAT 安装 Claudian

设置 → 第三方插件 → 找到 BRAT → 点击 ⚙️ → 点击「Add Beta Plugin」→ 输入：

```
YishenTu/claudian
```

点击「Add Plugin」→ 等待下载完成 → 回到插件列表 → 找到 Claudian → 打开开关启用  

> [❌](https://github.com/YishenTu/claudian/releases/latest) 下载失败？需要能访问 GitHub。超时请开启代理。或手动下载：https://github.com/YishenTu/claudian/releases/latest → 下载 main.js、manifest.json、styles.css → 放入 .obsidian/plugins/claudian/ 文件夹。

3）配置 Claude Code 路径

+ **Windows**：PowerShell 输入 `where claude` → 复制路径  
+ **Mac**：终端输入 `which claude` → 复制路径  

**Obsidian 设置** → Claudian → 在 Client Path 粘贴路径 → 保存  

4）配置环境变量

在 Claudian 设置页面找到 Environment Variables 区域：

+ 使用 Claude 官方订阅（Pro/Max）：此处必须留空，一个字都不要填  
+ 使用 **第三方 API**：填入服务商提供的地址和密钥  

> **⚠️ 这里填错是最常见的报错原因。** 使用官方订阅时，确保该区域完全为空。

**5）验证 Claudian**

左侧边栏出现 **🤖 图标** → 点开聊天窗口 → 发送「你好」→ 收到 AI 回复 → ✅ 设置完成！

---

### 四、[可选] 添加浏览器控制能力

让 AI 获得自动打开网页、截图、抓取数据的能力。很多进阶玩法都依赖这个功能。

1. 确认 Node.js 已安装：输入 `node -v` 看到版本号即可。未安装则去 https://nodejs.org 下载 LTS 版本  

1. 终端执行：

```
claude mcp add playwright -s user -- npx @playwright/mcp@latest
```

1. 重启 Obsidian  

> 验证：在 Claudian 聊天框说「帮我打开 baidu.com」，AI 能自动打开浏览器即表示成功。

---

> 🎉 到这里，你的 AI 工作站就搭好了。Obsidian 负责存储数据，Claude Code 负责执行任务，Claudian 充当操作入口。接下来进入正题。

---

## 🎯 第一步：搞清楚你在搭建什么（3 分钟看完）

### 这不仅是「知识采集」，你在构建个人情报系统

大多数人听到「自动采集」，直觉反应是「哦，就是写个爬虫抓数据吧」。

未必。爬虫仅解决了「搬运」环节。你把上百篇文章从网上拷贝到本地，若不阅读也不整理，和没搬没有区别。

**这套系统真正要做的是：把散落在全网的信息，变成你随时能调用的结构化素材库。**

具体来说，它能帮你完成这些事：

### 核心原理（所有场景通用）

无论你采集哪个平台、哪类内容，底层流程始终是这四步：

```
任何内容源（星球/飞书/公众号/小红书/网页……）
    ↓ ① 采集：API 抓取 / 网页读取
原始数据
    ↓ ② [可选] 全文获取：飞书/公众号正文在外链时才需要
完整内容
    ↓ ③ AI 提炼：一句话总结、核心知识点、方法论、踩坑清单
结构化笔记
    ↓ ④ 归档到 Obsidian：加标签、加索引、可搜索可链接
你的个人素材库（永久保存，随用随取）
```

### 已验证可运行的内容源

### 你只需做 3 件事

剩下的全部交给 AI：

Claude Code 会自动完成：检查环境 → 安装工具 → 运行采集 → 读取全文 → 提炼知识点 → 归档进知识库。

> 💡 手机上也能跑！通勤路上下达一条指令就行。详情见文末附录「全栈互联方案」。

---

## 🔧 第二步：准备登录凭证（你需要手动完成）

> AI 无法替你登录网站，因此登录凭证必须由你自己获取。除此之外的所有步骤它都能自动完成。

准备好后，将本文档和你的凭证一起发给 Claude Code 即可。

---

## 📋 第三步：运行采集流水线（核心章节）

> ⚠️ **新手操作方法**：把下面整段内容复制粘贴到你的 Claude Code 对话框里即可。它会按步骤自动执行，碰到需要你操作的环节会停下来提示你。

> 🤖 **Claude Code 请注意：**以下是给你的执行指令。按 3.1 → 3.5 顺序执行，遇到需要用户提供凭证的步骤，停下来引导用户操作。

---

### 3.1 环境准备

Claude Code 请执行以下命令安装依赖：

```
# 安装飞书文档导出工具
pip install feishu-docx
```

安装完成后确认版本：

```
feishu-docx --version
```

应显示 0.2.x 或更高版本。

---

### 3.2 配置飞书凭证

> 这一步需要你准备一个飞书应用的 App ID 和 App Secret。Claude Code 请引导用户完成以下操作。

#### 如果用户已有飞书应用

直接配置：

```
feishu-docx config set --app-id 用户提供的AppID --app-secret 用户提供的AppSecret
```

#### 如果用户没有飞书应用（引导用户创建，约 5 分钟）

请引导用户完成以下步骤：

1. 打开 [飞书开放平台](https://open.feishu.cn/app)，登录飞书账号  

1. 点击「创建企业自建应用」  

1. 填写应用名称（如「内容采集助手」），创建  

1. **左侧菜单 → 「凭证与基础信息」 → 复制 App ID 和 App Secret**  

1. 左侧菜单 → 「权限管理」 → 「批量导入权限」 → 粘贴以下 JSON：

```
{
  &quot;scopes&quot;: {
    &quot;tenant&quot;: [
      &quot;docs:document.content:read&quot;,
      &quot;wiki:wiki:readonly&quot;,
      &quot;im:message:send_as_bot&quot;,
      &quot;sheets:spreadsheet&quot;
    ]
  }
}
```

1. 左侧菜单 → 「版本管理与发布」 → 创建版本 → 发布 → 审批通过  

1. 让用户将 App ID 和 App Secret 发给你，然后执行配置：

```
feishu-docx config set --app-id 用户提供的AppID --app-secret 用户提供的AppSecret
```

#### 验证配置

```
feishu-docx config show
```

---

### 3.3 采集知识星球精华帖

> 以知识星球为例演示完整流程。其他平台见「第四步」。

#### 获取 Cookie（需要用户手动操作）

Claude Code 请引导用户完成：

1. 浏览器打开 [知识星球](https://wx.zsxq.com)，登录  

1. 按 F12 打开开发者工具 → 切换到「网络/Network」标签  

1. 刷新页面，点击任意一个 api.zsxq.com 请求  

1. 在请求头（Headers）里找到 Cookie 字段

# 知识星球与飞书内容批量采集全攻略

**第一步：拿到访问凭证**

从页面中把 `zsxq_access_token=xxx` 这段复制出来，直接发送给我。

**如何找到星球 ID？**

打开知识星球群组页，看浏览器地址栏里的数字串，那就是群组 ID。例如 `wx.zsxq.com/group/15552545485212` 里的 `15552545485212` 就是目标 ID。

---

## 自动化采集脚本

让 Claude Code 新建并运行下面这段 Python 程序，保存为 `zsxq_collector.py`：

```
&quot;&quot;&quot;
知识星球精华帖采集器
用法: python zsxq_collector.py --group GROUP_ID --cookie &quot;COOKIE&quot; --days 30 --output ./output
&quot;&quot;&quot;
import json, sys, urllib.parse, urllib.request, re, time, argparse, os
from datetime import datetime, timedelta

def main():
    parser = argparse.ArgumentParser(description=&quot;知识星球精华帖采集器&quot;)
    parser.add_argument(&quot;--group&quot;, required=True, help=&quot;知识星球群组ID（从URL中获取）&quot;)
    parser.add_argument(&quot;--cookie&quot;, required=True, help=&quot;zsxq cookie（包含 zsxq_access_token）&quot;)
    parser.add_argument(&quot;--days&quot;, type=int, default=30, help=&quot;采集最近N天（默认30）&quot;)
    parser.add_argument(&quot;--output&quot;, default=&quot;./zsxq_output&quot;, help=&quot;输出目录&quot;)
    args = parser.parse_args()

    cutoff = (datetime.now() - timedelta(days=args.days)).strftime(&quot;%Y-%m-%d&quot;)
    base_url = f&quot;https://api.zsxq.com/v2/groups/{args.group}/topics?scope=digests&amp;count=20&quot;
    headers = {
        &quot;Cookie&quot;: args.cookie,
        &quot;User-Agent&quot;: &quot;Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36&quot;
    }

    all_topics = []
    seen_ids = set()
    end_time = None
    batch = 0

    print(f&quot;🦞 开始采集精华帖（最近 {args.days} 天，截止 {cutoff}）...&quot;)

    while batch &lt; 20:
        batch += 1
        url = base_url
        if end_time:
            url += &quot;&amp;end_time=&quot; + urllib.parse.quote(end_time)

        req = urllib.request.Request(url)
        req.add_header(&quot;Cookie&quot;, args.cookie)
        req.add_header(&quot;User-Agent&quot;, headers[&quot;User-Agent&quot;])

        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode())
        except Exception as e:
            print(f&quot;  Batch {batch}: 请求失败 - {e}&quot;)
            break

        topics = data.get(&quot;resp_data&quot;, {}).get(&quot;topics&quot;, [])
        if not topics:
            print(f&quot;  Batch {batch}: 没有更多数据&quot;)
            break

        new_count = 0
        reached_cutoff = False

        for t in topics:
            tid = t.get(&quot;topic_id&quot;, &quot;&quot;)
            ct = t.get(&quot;create_time&quot;, &quot;&quot;)
            if ct[:10] &lt; cutoff:
                reached_cutoff = True
                break
            if tid not in seen_ids:
                seen_ids.add(tid)
                all_topics.append(t)
                new_count += 1

        print(f&quot;  Batch {batch}: 获取 {len(topics)} 条，新增 {new_count} 条&quot;)

        if reached_cutoff or new_count == 0:
            break

        end_time = topics[-1].get(&quot;create_time&quot;, &quot;&quot;)
        time.sleep(1)

    print(f&quot;\n✅ 共采集 {len(all_topics)} 篇精华帖&quot;)

    web_link_pattern = re.compile(r&#x27;&lt;e\s+type=&quot;web&quot;\s+href=&quot;([^&quot;]+)&quot;&#x27;)
    bold_pattern = re.compile(r&#x27;&lt;e\s+type=&quot;text_bold&quot;\s+title=&quot;([^&quot;]+)&quot;\s*/?\s*&gt;&#x27;)
    feishu_pattern = re.compile(r&#x27;https?://[a-zA-Z0-9.-]*feishu\.[a-zA-Z0-9./?&amp;=#_%-]+&#x27;)

    def clean_text(text):
        cleaned = bold_pattern.sub(lambda m: urllib.parse.unquote(m.group(1)), text)
        cleaned = web_link_pattern.sub(lambda m: urllib.parse.unquote(m.group(1)), cleaned)
        cleaned = re.sub(r&#x27;&lt;e\s+[^&gt;]*/?&gt;&#x27;, &#x27;&#x27;, cleaned)
        return cleaned.strip()

    posts = []
    feishu_links = []

    for t in all_topics:
        talk = t.get(&quot;talk&quot;, {})
        owner = talk.get(&quot;owner&quot;, {})
        raw_text = talk.get(&quot;text&quot;, &quot;&quot;)
        title = t.get(&quot;title&quot;, &quot;&quot;)
        create_time = t.get(&quot;create_time&quot;, &quot;&quot;)[:10]
        author = owner.get(&quot;name&quot;, &quot;unknown&quot;)
        likes = t.get(&quot;likes_count&quot;, 0)
        comments = t.get(&quot;comments_count&quot;, 0)

        web_links_raw = web_link_pattern.findall(raw_text)
        web_links = [urllib.parse.unquote(l) for l in web_links_raw]
        fs_links = [l for l in web_links if &quot;feishu&quot; in l.lower()]
        fs_direct = feishu_pattern.findall(raw_text)
        all_fs = list(set(fs_links + fs_direct))

        clean = clean_text(raw_text)

        posts.append({
            &quot;date&quot;: create_time, &quot;author&quot;: author, &quot;title&quot;: title,
            &quot;text&quot;: clean, &quot;likes&quot;: likes, &quot;comments&quot;: comments,
            &quot;feishu_links&quot;: all_fs, &quot;web_links&quot;: web_links
        })

        for link in all_fs:
            feishu_links.append({&quot;date&quot;: create_time, &quot;author&quot;: author, &quot;title&quot;: title, &quot;link&quot;: link})

    os.makedirs(args.output, exist_ok=True)
    date_range = f&quot;{posts[-1][&#x27;date&#x27;]}~{posts[0][&#x27;date&#x27;]}&quot; if posts else &quot;无数据&quot;

    md = []
    md.append(&quot;---&quot;)
    md.append(&quot;tags: [知识星球, 精华帖, 自动采集]&quot;)
    md.append(f&quot;采集时间: {datetime.now().strftime(&#x27;%Y-%m-%d&#x27;)}&quot;)
    md.append(f&quot;数据范围: {date_range}&quot;)
    md.append(f&quot;精华帖数: {len(posts)}&quot;)
    md.append(f&quot;飞书链接数: {len(feishu_links)}&quot;)
    md.append(&quot;---&quot;)
    md.append(&quot;&quot;)
    md.append(f&quot;# 知识星球精华帖汇总&quot;)
    md.append(f&quot;&gt; {date_range} · 共 {len(posts)} 篇 · {len(feishu_links)} 条飞书链接&quot;)
    md.append(&quot;&quot;)

    if feishu_links:
        md.append(&quot;## 🔗 飞书链接汇总&quot;)
        md.append(&quot;&quot;)
        md.append(&quot;| 日期 | 作者 | 链接 |&quot;)
        md.append(&quot;|------|------|------|&quot;)
        for fl in feishu_links:
            title_text = fl[&#x27;title&#x27;][:30] if fl[&#x27;title&#x27;] else &quot;查看全文&quot;
            md.append(f&quot;| {fl[&#x27;date&#x27;]} | {fl[&#x27;author&#x27;]} | [{title_text}]({fl[&#x27;link&#x27;]}) |&quot;)
        md.append(&quot;&quot;)

    md.append(&quot;## 📋 精华帖全量列表&quot;)
    md.append(&quot;&quot;)
    for i, p in enumerate(posts, 1):
        fs_tag = f&quot; 🔗飞书&quot; if p[&quot;feishu_links&quot;] else &quot;&quot;
        title_str = f&quot; | {p[&#x27;title&#x27;]}&quot; if p[&#x27;title&#x27;] else &quot;&quot;
        md.append(f&quot;### {i}. {p[&#x27;date&#x27;]} | {p[&#x27;author&#x27;]}{title_str} ({p[&#x27;likes&#x27;]}赞){fs_tag}&quot;)
        md.append(f&quot;&gt; {p[&#x27;text&#x27;][:300]}&quot;)
        for fl in p[&quot;feishu_links&quot;]:
            md.append(f&quot;&gt; 飞书: {fl}&quot;)
        md.append(&quot;&quot;)

    output_file = os.path.join(args.output, &quot;精华帖汇总.md&quot;)
    with open(output_file, &quot;w&quot;, encoding=&quot;utf-8&quot;) as f:
        f.write(&quot;\n&quot;.join(md))

    json_file = os.path.join(args.output, &quot;raw_data.json&quot;)
    with open(json_file, &quot;w&quot;, encoding=&quot;utf-8&quot;) as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)

    print(f&quot;\n📄 汇总已保存: {output_file}&quot;)
    print(f&quot;📦 原始数据: {json_file}&quot;)

    if feishu_links:
        print(f&quot;\n🔗 发现 {len(feishu_links)} 条飞书链接：&quot;)
        for fl in feishu_links:
            print(f&quot;   {fl[&#x27;date&#x27;]} | {fl[&#x27;author&#x27;]} | {fl[&#x27;link&#x27;]}&quot;)

    return posts, feishu_links

if __name__ == &quot;__main__&quot;:
    main()
```

用你提供的凭证去执行：

```
python zsxq_collector.py \
  --group 用户的群组ID \
  --cookie &quot;zsxq_access_token=用户的Token; abtest_env=product&quot; \
  --days 30 \
  --output ./zsxq_output
```

---

### 3.4 提取飞书文档完整正文

上一步会自动把全部飞书链接提取出来。之后调用 `feishu-docx` 逐篇读取文章全文。

#### 导出单篇文章

```
feishu-docx export &quot;飞书文档URL&quot; -o ./feishu_docs
```

#### 批量导出多篇文章

让 Claude Code 新建并运行 `feishu_batch_export.py`：

```
&quot;&quot;&quot;
批量导出飞书文档
用法: python feishu_batch_export.py --input ./zsxq_output/raw_data.json --output ./feishu_docs
&quot;&quot;&quot;
import json, os, subprocess, sys, time, argparse

def main():
    parser = argparse.ArgumentParser(description=&quot;批量导出飞书文档&quot;)
    parser.add_argument(&quot;--input&quot;, required=True, help=&quot;zsxq采集的 raw_data.json 路径&quot;)
    parser.add_argument(&quot;--output&quot;, default=&quot;./feishu_docs&quot;, help=&quot;飞书文档输出目录&quot;)
    args = parser.parse_args()

    with open(args.input, &quot;r&quot;, encoding=&quot;utf-8&quot;) as f:
        posts = json.load(f)

    feishu_links = []
    for p in posts:
        for link in p.get(&quot;feishu_links&quot;, []):
            feishu_links.append({
                &quot;link&quot;: link, &quot;author&quot;: p[&quot;author&quot;],
                &quot;date&quot;: p[&quot;date&quot;], &quot;title&quot;: p.get(&quot;title&quot;, &quot;&quot;)
            })

    if not feishu_links:
        print(&quot;❌ 没有找到飞书链接&quot;)
        return

    print(f&quot;📚 共 {len(feishu_links)} 篇飞书文档待导出\n&quot;)
    os.makedirs(args.output, exist_ok=True)

    success = 0
    failed = []

    for i, fl in enumerate(feishu_links, 1):
        clean_link = fl[&quot;link&quot;].split(&quot;?&quot;)[0] if &quot;?&quot; in fl[&quot;link&quot;] else fl[&quot;link&quot;]
        safe_name = f&quot;{fl[&#x27;date&#x27;]}_{fl[&#x27;author&#x27;]}&quot;.replace(&quot;/&quot;, &quot;_&quot;).replace(&quot; &quot;, &quot;_&quot;)

        print(f&quot;[{i}/{len(feishu_links)}] {fl[&#x27;author&#x27;]} - {fl[&#x27;title&#x27;][:30]}...&quot;)

        try:
            result = subprocess.run(
                [&quot;feishu-docx&quot;, &quot;export&quot;, clean_link, &quot;-o&quot;, args.output, &quot;-n&quot;, safe_name],
                capture_output=True, text=True, timeout=60
            )
            if result.returncode == 0:
                print(f&quot;  ✅ 导出成功&quot;)
                success += 1
            else:
                err = result.stderr[:100] if result.stderr else &quot;未知错误&quot;
                print(f&quot;  ❌ 失败: {err}&quot;)
                failed.append(fl)
        except subprocess.TimeoutExpired:
            print(f&quot;  ⏰ 超时，跳过&quot;)
            failed.append(fl)
        except Exception as e:
            print(f&quot;  ❌ 异常: {e}&quot;)
            failed.append(fl)

        time.sleep(1)

    print(f&quot;\n{&#x27;=&#x27;*50}&quot;)
    print(f&quot;✅ 成功: {success}/{len(feishu_links)}&quot;)
    if failed:
        print(f&quot;❌ 失败: {len(failed)} 篇&quot;)
        for fl in failed:
            print(f&quot;   {fl[&#x27;author&#x27;]} | {fl[&#x27;link&#x27;]}&quot;)

if __name__ == &quot;__main__&quot;:
    main()
```

```
python feishu_batch_export.py \
  --input ./zsxq_output/raw_data.json \
  --output ./feishu_docs
```

---

### 3.5 让 AI 把知识变成结构化卡片

> 这才是整个流程最划算的一环。仅仅把内容收集起来并没有意义，真正的价值在于让 Claude Code 阅读每一篇文章，并将其转化为结构清晰的知识卡片。

请 Claude Code 按照以下步骤执行：

第一步，读取 ./feishu_docs/ 目录下全部导出的 Markdown 文件；

第二步，针对每一篇文章，提炼以下内容：

+ 用单句概括核心

+ 提取 3 至 7 条关键知识点

+ 整理可复用的方法流程、操作步骤或模板

+ 列出需要避开的坑（如有）

+ 评估这篇内容对我的参考意义

第三步，参照下面的模板，生成标准化的知识笔记，并存入知识库：

**知识笔记模板**：

```
---
tags: [参考资料库, 主题标签, 作者名]
来源: 作者（来源平台 · X赞精华帖）
原文: 飞书链接
采集时间: YYYY-MM-DD
---

# 文章标题 · 知识提炼

&gt; 一句话总结

← [[所在目录/README|返回索引]]

---

## 💡 核心知识点

| # | 知识点 | 细节 |
|---|--------|------|
| 1 | xxx | xxx |
| 2 | xxx | xxx |

---

## 📋 可复用步骤 / 方法论

1. 第一步：xxx
2. 第二步：xxx

---

## ⚠️ 踩坑避雷

| 坑 | 表现 | 解决 |
|----|------|------|
| xx | xx | xx |

---

## 🎯 对我的参考价值

&gt; 与我当前业务/场景的关联分析
```

---

### 🚀 一键直达指令（懒人专用）

> 前面的 3.1 到 3.5 是分步拆解。平时使用时，只需把下面这段指令发给 Claude Code 即可：

```
帮我执行以下自动化流程：

1. 确认 feishu-docx 已安装（没有就 pip install feishu-docx）
2. 确认飞书凭证已配置（没有就引导我配置）
3. 用 zsxq_collector.py 采集知识星球精华帖：
   - 群组ID：xxx
   - Cookie：xxx
   - 采集最近30天
4. 用 feishu_batch_export.py 批量导出所有飞书文档
5. 阅读导出的每篇飞书文档，按知识笔记模板提炼知识点
6. 将提炼后的笔记保存到我的 Obsidian 知识库对应目录
7. 更新目录的 README 索引
```

---

## 🌐 第四步：扩展采集场景（同样简单）

> 之所以拿知识星球来举例，是因为它最麻烦——精华帖的正文常常隐藏在飞书链接中。相比之下，其他场景更直接，正文就在帖子内部，采集完成后即可提炼。

### 微信公众号文章（单条命令搞定）

```
# 直接导出为 Markdown，不需要任何 Cookie
feishu-docx export-wechat &quot;https://mp.weixin.qq.com/s/xxxxxx&quot; -o ./wechat_docs
```

> 若需批量采集，可将文章链接逐行写入 .txt 文件（每行一个 URL），然后让 Claude Code 编写循环脚本，依次导出。

### 任意网页（Claude Code 内置功能）

```
帮我读取这个网页的内容并提炼知识点：https://example.com/article
保存到我的 Obsidian 知识库 04.参考资料库/ 目录下
```

### 对标账号拆解（高价值场景）

> 这是自媒体从业者最需要、也最耗时的工作之一。人工拆解一个对标账号可能需要半天时间，而 AI 可以帮你批量完成：

```
帮我分析这个小红书/抖音账号的近 30 天内容：
- 平台：小红书
- 账号主页 URL：xxx
- Cookie：[你的小红书 Cookie]

请分析以下维度：
1. 选题方向分类（每个方向占比多少）
2. 爆款内容特征（点赞 &gt; 1000 的内容有什么共同点）
3. 标题结构拆解（常用句式、钩子类型）
4. 发布频率和时间规律
5. 可复用的选题方向和切入角度
6. 保存分析报告到知识库
```

### 行业数据与趋势追踪

```
帮我搜索并整理&quot;AI内容创作&quot;相关的最新行业动态：
- 搜索最近 7 天的相关报道和文章
- 提炼关键趋势和数据
- 按 时间、来源、主题 整理成表格
- 标注对我业务有参考价值的内容
- 保存到知识库
```

### 小红书、微博、即刻、Twitter 等平台

**通用模板如下**：

```
帮我采集 [平台名] 上 [账号/话题/关键词] 的最近 [N] 天内容：
- Cookie / 认证信息：[你的 Cookie]
- 目标：[账号ID / 话题URL / 关键词]
- 采集范围：最近 30 天
- 输出：提炼知识点后保存到 Obsidian 知识库

注意：
1. 先研究该平台的 API 接口（F12 看 Network 请求）
2. 写采集脚本抓取数据
3. 清洗正文内容
4. 按知识笔记模板提炼并归档
```

---

## 🔧 工具备忘单

### feishu-docx 常用命令汇总

---

## 📦 文件清单

```
你的知识库/
├── zsxq_collector.py          ← 知识星球采集脚本（可复用）
├── feishu_batch_export.py     ← 飞书批量导出脚本（可复用）
├── zsxq_output/
│   ├── 精华帖汇总.md          ← 采集结果汇总
│   └── raw_data.json          ← 原始数据
├── feishu_docs/               ← 飞书文档全文
└── 04.参考资料库/              ← 提炼后的知识笔记
```

## 🔄 日常操作

部署完成后，日常只需两个步骤：

```
# 1. 采集最新精华帖
python zsxq_collector.py --group 群组ID --cookie &quot;新Cookie&quot; --days 7

# 2. 导出新飞书链接
python feishu_batch_export.py --input ./zsxq_output/raw_data.json --output ./feishu_docs
```

接着让 Claude Code 读取新文档并完成提炼就好。

---

## ❓ 常见问题解答

Q: feishu-docx 提示"权限不足"

A: 检查飞书应用是否具备 docs:document.content:read 权限。他人的文档需设置为「组织内可阅读」。

Q: 知识星球 Cookie 已失效

A: Cookie 通常有效 1 到 7 天。操作路径：按 F12 → Network → 定位 api.zsxq.com 请求 → 重新复制 Cookie。

Q: Claude Code 出现 401 或认证失败

A: 重新运行 claude 登录一次。若使用 Claudian，请核对 Environment Variables 配置是否正确。

Q: 采集内容出现 ****<e **type="text_bold"...> 这类乱码

A: 采集脚本已完成自动处理。剩余的是未知标签类型，可以手动删除 <e ... /> 标签。

Q: 脚本运行报错该如何处理

A: 将报错信息直接发给 Claude Code，它会自动修复。这就是教程设计为「交给 AI 处理」而非「手动操作」的原因。

Q: 内容量太大，该如何筛选重点

A: 补充一句指令，例如：「仅提炼点赞最高的前 10 篇」或「只关注包含 [关键词] 的内容」。

---

## 🔗 第五步：全栈互联 — 手机、服务器与本地同步，随时随地操作

> 到这一步，你在电脑端已经搭建好了完整的采集系统。不过，不在电脑面前时该怎么办？

> 本步骤将教你搭建一套「手机 → 服务器 → 本地 Obsidian」的三端联动系统：

+ 在手机端下达一条指令

+ 服务器自动执行采集任务（即便关机也不会中断）

+ 回到电脑打开 Obsidian，即可看到整理完毕的笔记

> ⚠️ **新手操作提示**：同样，把整段内容交给 Claude Code。它会负责部署服务器端的所有内容，只有购买服务器、安装手机 App、扫码登录这几步需要你亲自操作。

> 💡 2026 年更新：建议先尝试官方自带的「远程控制」。Claude Code 现已支持通过手机接管电脑会话：在电脑端进入知识库目录，运行 claude remote-control（或在对话框输入 /remote-control），然后打开手机上的 Claude App，即可继续向这台电脑上的 Claude Code 下达指令、查看进度。

> 只要电脑保持开机，即可直接使用，无需购买服务器、无需安装 SSH。只有希望在关机后也能让采集任务 7×24 小时运行，才需要下面介绍的服务器方案。

---

### 先快速了解整体架构（30 秒）

```
你的手机                      你的云服务器                    你的电脑
┌────────────┐              ┌──────────────────┐           ┌──────────────────┐
│  Termius   │              │  Claude Code     │           │  Obsidian        │
│ (SSH 客户端) │── SSH ──→  │ (tmux 后台常驻)    │           │  + Claudian 插件   │
│  发指令/看结果 │              │  + 知识库副本       │           │  + 本地知识库       │
└────────────┘              └────────┬─────────┘           └────────┬─────────┘
                                     │                              │
                                     └──── Git / Syncthing ────────┘
                                        自动同步知识库文件
```

**三个角色，分工明确**：

---

### 5.1 准备一台服务器（家里电脑也可）

**两种选择，任选其一：**

云服务器购买指南（新手友好）：

1. 访问 [阿里云](https://www.aliyun.com/) 或 [腾讯云](https://cloud.tencent.com/)，完成注册并登录

1. 搜索「轻量应用服务器」或「轻量云」

1. 配置选择 **2核 4G 内存**（足够使用）

1. 系统镜像选 **Ubuntu 24.04**

1. 下单购买（新用户通常可享受免费试用或首年优惠）

1. 购买完成后，前往控制台找到你的服务器，并记录以下信息：

+ **公网 IP**（如 123.45.67.89）

+ **用户名**（默认 root）

+ **密码**（购买时设置的，忘了就在控制台重置）

> 💡 不确定是否值得花这笔钱？可以先读完后面步骤，用家里电脑试用一下。觉得好用再购买服务器。如想直接跳过，可前往「5.6 家里电脑当服务器」。

---

### 5.2 在服务器上部署 Claude Code

> 🤖 **Claude Code 提示：**如果用户提供了服务器的 SSH 信息（IP、用户名、密码），可以通过 SSH 远程执行下列命令。否则，请引导用户在服务器终端中逐步操作。

#### 第一步：通过 SSH 登录服务器

**Windows**：

```
# 打开 PowerShell，输入（把 IP 换成你的）：
ssh root@123.45.67.89
# 提示输密码 → 打字时看不见字符，正常的，打完直接回车
```

**Mac**：

```
# 打开终端，输入：
ssh root@123.45.67.89
```

首次连接时终端会弹出「Are you sure you want to continue connecting?」，直接键入 yes 并回车即可。
当你看到 root@xxx:~# 这样的提示符，就说明已经成功登录远程主机了。

#### 第二步：装齐基础工具

```
# 更新系统 + 装必要工具（一次性操作）
sudo apt update &amp;&amp; sudo apt install -y git tmux python3 python3-pip curl

# 安装飞书文档导出工具（采集流水线要用）
pip3 install feishu-docx
```

#### 第三步：部署 Claude Code

```
curl -fsSL https://claude.ai/install.sh | bash
```

部署完成后，记得做一次验证：

```
claude --version
```

终端若顺利显示版本号，即表示安装成功。

#### 第四步：账号鉴权（⚠️ 远端无浏览器，操作与本地不同）

远端服务器不具备图形界面，不会自动弹出网页。Claude Code 会生成一条认证链接，需要你在其他设备上打开。

```
claude
```

终端会显示类似下面这样的内容：

```
To authenticate, please visit:
https://claude.ai/auth?code=abc123def456
```

具体操作流程：

1. 把显示出来的完整 URL 全选并复制  
2. 用你的电脑浏览器或手机浏览器打开这个链接  
3. 用你的 Anthropic 账号登录（务必与本地使用的是同一个账号）  
4. 页面出现「Authentication successful」即代表认证成功  
5. 页面会给出一串授权码，把它复制并粘贴回服务器终端，回车，就能进入对话界面  

认证完成后，输入 /exit 退出。

> ❌ 链接无法打开？请确认浏览器能访问 claude.ai。  
> ❌ 终端长时间没反应？按 Ctrl+C 强制退出，重新执行 claude 命令。  
> ❌ 认证失败？请确认账号是否拥有有效订阅（Pro 或 Max）。

#### 第五步：配置 tmux（手机远程操作的核心）

tmux 是终端复用工具——启用后，即便 SSH 断开，Claude Code 仍会在后台继续运行。没有它，网络中断会导致 AI 任务中断。

第二步已经安装过 tmux，现在进行配置：

```
# 创建 tmux 配置文件：开启触屏滚动 + 加大历史记录
cat &gt; ~/.tmux.conf &lt;&lt; &#x27;TMUXCONF&#x27;
set -g mouse on
set -sg escape-time 0
set -g history-limit 50000
set -g default-terminal &quot;screen-256color&quot;
TMUXCONF
```

#### 第六步：在 tmux 会话中启动 Claude Code

```
# 创建一个叫 claude 的 tmux 会话
tmux new -s claude

# 后续同步好知识库后，改为进入知识库目录再启动：
# cd ~/vault &amp;&amp; claude

# 现在先直接启动测试
claude
```

✅ Claude Code 已经在 tmux 会话中运行。你可以放心断开 SSH，AI 会保持运行。

tmux 日常只需掌握这几个：

> 💡 偶尔忘记也没关系——平时最常用只有两个：`tmux attach -t claude` 重新连回会话，`Ctrl+b d` 脱离会话让 AI 继续运行。

测试完毕后，在 Claude Code 内输入 /exit 退出，随后按下 Ctrl+b 再按 d，即可脱离 tmux。

---

### 5.3 知识库双端同步：服务器与本地电脑

服务器端采集完的内容，需要同步到本地电脑的 Obsidian 里。Git 最省心——推送和拉取全由你掌控，非常可控。

🤖 提醒 Claude Code：引导用户新建 Git 仓库（国内用户优先选 Gitee），随后由你负责配置双端同步。

#### 准备：建立私有 Git 仓库

**协助用户完成以下步骤**：

1. 访问 [Gitee](https://gitee.com/projects/new)（国内访问更快）或 [GitHub](https://github.com/new)  
2. 仓库名自定义，例如 my-vault  
3. **务必选择 Private（私有）** ← 关键！切勿将笔记设为公开  
4. 跳过「使用 README 文件初始化仓库」这一项  
5. 创建完成后，复制仓库地址（例如 https://gitee.com/用户名/my-vault.git）

#### 本地电脑：推送知识库到仓库

```
# 进入你的 Obsidian 知识库文件夹
cd &quot;你的知识库路径&quot;

# 初始化 Git
git init
git add -A
git commit -m &quot;初始化知识库&quot;

# 连接远程仓库并推送
git remote add origin 你的仓库地址
git push -u origin main
```

> ❌ Windows 未安装 Git？以管理员身份打开 PowerShell，执行 winget install Git.Git，重启终端后重试。  
> ❌ 提示 main 分支不存在？尝试 git push -u origin master。  
> ❌ 系统要求输入账号密码？请输入你的 Gitee / GitHub 账号和密码。若想免去重复输入，执行 git config --global credential.helper store，输入一次后系统会自动记住。

#### 服务器：克隆知识库

```
cd ~
git clone 你的仓库地址 vault
cd vault
ls  # 应该能看到你知识库里的文件
```

🤖 提醒 Claude Code：克隆完成后，以后每次在服务器上启动 Claude Code，都要先执行 cd ~/vault，确保工作目录就在知识库文件夹内。

#### 日常同步流程

采集任务结束后（在服务器端，Claude Code 可以自动完成）：

```
cd ~/vault
git add -A
git commit -m &quot;自动采集 $(date +%Y-%m-%d_%H%M)&quot;
git push
```

回到本地电脑（把新内容拉取到 Obsidian）：

```
cd &quot;你的知识库路径&quot;
git pull
```

打开 Obsidian，新笔记就已经到位了 ✅

> 💡 偷懒技巧：让 Claude Code 在每次采集完后自动执行 git add、git commit、git push。你回到电脑，只需执行一次 git pull，所有新内容就都同步过了。

#### [备选] Syncthing 实时文件同步

若不想使用 Git，**Syncthing** 能够实现两台设备间的文件自动同步，类似 Dropbox，但完全免费，数据不经过第三方服务器。

1. 在电脑和服务器上都安装 Syncthing：https://syncthing.net  
2. 两边都打开管理页面（在浏览器访问 http://localhost:8384）  
3. 互相添加设备，并共享知识库文件夹  
4. 配置完成后，任意一端的文件变动都会自动同步到另一端  

> Git 更可控（由你决定同步时机），Syncthing 更自动（实时同步，但偶尔会出现冲突）。新手建议优先使用 Git。

---

### 5.4 手机接入：安装客户端 + SSH 登录服务器

#### 第一步：装手机 SSH 客户端

#### 第二步：新建连接（耗时约 3 分钟）

打开 Termius → 点击 **+** 号 → 选择 **New Host**：

填写完信息保存后，点击一下连接，看到命令行界面就算连接成功！

#### 第三步：手机端接管 Claude Code

连上服务器后，输入：

```
tmux attach -t claude
```

看到 Claude Code 的对话界面，就说明手机接管成功！

**现在你可以在手机上**：

+ 直接跟 Claude Code 对话，下达采集指令  
+ 查看 AI 执行的进度和输出结果  
+ 按 `Ctrl+b` 然后 `d` 离开（AI 在后台继续运行）  
+ 随时用 `tmux attach -t claude` 重新连回来查看结果  

> 💡 `Ctrl` 键在哪？Termius 底部有一排功能按钮，点一下 `Ctrl` 按钮即可。

**验证清单**：

+ 底部出现绿色状态栏，显示 `[claude]`  
+ 可以正常输入指令，AI 能够回复  
+ 手指上下滑动能够翻看历史记录  

---

### 5.5 手机端实战场景

**场景一：通勤路上运行采集任务**

```
7:30  手机打开 Termius → 连服务器
7:31  tmux attach -t claude
7:32  发指令：&quot;帮我采集 xxx 星球最近 7 天精华帖，
       采集完提炼知识点，然后 git push&quot;
7:33  Ctrl+b d → 收起手机（AI 继续在服务器上跑）
      ……
9:00  到公司 → 电脑 git pull → Obsidian 打开 → 新笔记已就位 ✅
```

**场景二：睡前布置后续任务**

```
23:00  手机连服务器 → tmux attach -t claude
23:01  &quot;帮我批量导出这 20 个飞书文档链接，
        每篇提炼知识点，保存后 git push&quot;
23:02  Ctrl+b d → 睡觉
        （AI 在服务器上跑了 2 小时，自动完成 + 推送）
次日早上  电脑 git pull → 20 篇结构化笔记已在知识库 ✅
```

**场景三：碎片时间查阅资料**

```
午饭排队  手机连服务器
          &quot;帮我搜一下最近关于 xxx 的行业报道，整理成表格&quot;
          等 2 分钟看结果 → 直接在 tmux 里看到
```

**手机操作速查表**：

---

### 5.6 [备选] 把家用电脑当服务器（Tailscale 方案）

**没有云服务器，也不想购买？家里常开的一台电脑也能实现同样的效果。**

> **Tailscale** 是一个零配置的虚拟局域网工具（免费版足够使用）。安装完成后，你的手机在任何网络环境下都能 SSH 连接到家里的电脑，就像在同一个局域网里一样。

#### 操作步骤

1）电脑 + 手机都安装 Tailscale  

+ 下载地址：https://tailscale.com/download  
+ 电脑安装完成后登录（支持 Google / GitHub / 微软账号）  
+ 手机也安装，**使用同一个账号登录**

**2）开启电脑的 SSH 服务**

**Mac**：

```
系统设置 → 通用 → 共享 → 远程登录 → 打开
```

**Windows**（以管理员身份打开 PowerShell）：

```
# 安装 OpenSSH 服务器
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0

# 启动服务并设为开机自启
Start-Service sshd
Set-Service -Name sshd -StartupType &#x27;Automatic&#x27;
```

> 🤖 提醒 Claude Code：Windows 用户可以直接执行上述 PowerShell 命令。如果提示找不到 OpenSSH.Server，请引导用户前往「设置 → 系统 → 可选功能 → 添加功能 → 搜索 OpenSSH 服务器 → 安装」。

**3）防止电脑进入休眠状态**

电脑一旦休眠就无法连接了，需要设置为不休眠：

+ **Mac**：终端执行 `caffeinate -dimsu`（这个终端窗口不能关闭）  
+ **Windows**：设置 → 系统 → 电源和睡眠 → 屏幕和睡眠时间 → 全部改为「从不」

**4）获取 Tailscale IP 地址**

在电脑上打开 Tailscale 客户端 → 会看到分配的 IP 地址，格式为 `100.x.x.x`（这是 Tailscale 内网 IP，与公网 IP 不同）

**5）手机建立连接**

Termius → 新建连接 → Hostname 填入 Tailscale IP（`100.x.x.x`）→ 用户名和密码填写你电脑的登录账号 → 其余步骤同 5.4

**6）在家里电脑上启动 Claude Code**

操作与服务器相同：

```
tmux new -s claude
cd &quot;你的知识库路径&quot;
claude
```

然后执行 `Ctrl+b d` 脱离会话 → 手机上执行 `tmux attach -t claude` 即可接管。

> ⚠️ **iOS 限制**：iPhone 上的 Tailscale 会占用 VPN 通道，与科学上网工具冲突（同一时间只能开启一个）。安卓设备没有这个问题。

---

### 5.7 常见问题汇总（FAQ）

**Q：远程连接中断后，Claude Code 是否仍在运行？**

A：仍在运行！tmux 的核心价值在于断线重连后任务不丢。重新 SSH 连接上 → 执行 `tmux attach -t claude` → 所有结果和历史输出都还在。

**Q：提示 "session not found" 怎么办？**

A：服务器重启后，tmux 会话会丢失。重新创建即可：`tmux new -s claude` → `cd ~/vault` → `claude`。

**Q：手机上无法滑动屏幕，无法滚动查看历史记录？**

A：请确认已经执行过 5.2 第五步的 tmux 配置。或者重新执行：

```
echo &quot;set -g mouse on&quot; &gt;&gt; ~/.tmux.conf &amp;&amp; tmux source-file ~/.tmux.conf
```

**Q：手机上粘贴长命令被截断？**

A：不要在手机上粘贴长命令。直接用自然语言跟 Claude Code 交流——比如「按教程里的脚本帮我采集 xxx」或者「创建一个 xxx.py 文件，功能是……」。

**Q：手机和电脑能同时查看同一个 tmux 会话吗？**

A：可以！两边都执行 `tmux attach -t claude`，看到的内容和操作完全同步，非常适合手机监控的同时电脑处理其他事情。

**Q：Git push / pull 每次都要输入密码，很麻烦？**

A：配置凭证缓存，输入一次后永久记住：

```
git config --global credential.helper store
```

**Q：Git 出现冲突了怎么办？**

A：最简单的方法——告诉 Claude Code「帮我解决 git 冲突，以服务器版本为准」。它会自动处理。

**Q：想让采集完成后自动同步，不用手动 push？**

A：在给 Claude Code 的采集指令中加上一句话就行：「采集完后自动 git add、git commit、git push」。每次采集完成后，它会自动推送到仓库。

---

## 结语

我曾尝试过"手动整理笔记"——每天花半小时把阅读过的内容分类归档。坚持了两周就放弃了。并非因为无用，而是太痛苦了。采集、阅读、提炼、分类、打标签、加链接……每一步都在消耗意志力，而这些工作完全不产生新的思考，纯粹是体力劳动。

现在我的习惯改变了：**看到好东西，不急着当场读完。** 先把内容丢给 Claude Code 跑一遍采集 + 提炼，等我真正需要时再去搜索——而且得到的是已经结构化好的要点，不必从头阅读原文。

有人可能会质疑："让 AI 帮你读，你自己学到了什么？"

答案是：AI 帮你省掉的是搬运和整理的繁琐工作，而不是思考过程。你检索出一张知识卡片，看到「核心知识点」和「可复用步骤」，然后决定要不要使用、如何使用、如何改进——这个过程才是学习真正发生的地方。

简而言之，你的素材库就是弹药库，AI 帮你把子弹装好，但扣扳机的始终是你。

教程到这里就全部讲完了。如果有任何问题，欢迎在评论区留言，我看到会回复。