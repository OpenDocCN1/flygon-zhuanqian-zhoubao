# 我的素材库是怎么「自己长大」的 — 手机上也能直接操作Claude Code自动采集（可直接复制部署）

> 来源：[https://my.feishu.cn/docx/RebddPK7wod0n7x0QqGcSh0hn2f](https://my.feishu.cn/docx/RebddPK7wod0n7x0QqGcSh0hn2f)

# **纸上得来终觉浅，绝知此事要躬行**

#   - 观星

> **大家好，我是观星，2**4 年 4 月辞职 ALL IN AI，我的标签：

+   **🎖️ 破局行动家/星火师**

+   **🎖️ 退役特种兵**

+   ⌨️ AI 写作/设计变现项目·聚光矩阵投流

+   **🎥 AI 副业 IP**

+   💰 AI 赛道变现 100W+

+   **💰 ****带**领1000+学员变现200W+

+   精华帖：【AI 代写】关于如何蛊惑我妈通过代写月入 5000+

+   精华贴：[【胎教级教程】提示词 0-1 入门到入](https://t.zsxq.com/19BmaJ3Bn)土，一条价值 1.2W 的提示词商单拆解

+   精华帖：【胎教级】小红书聚光投放 3 个月从 0 到月利润 15 万+

+   精华帖：【AI工作流】PPT/商业计划书获客 - 抖音自然流

+   精华帖：【万字复盘】AI设计变现，一年拿下SU7Ultra

最近一直在折腾** OpenClaw 养虾。**

![](img/a35c2af34335234afe0d6e5b19084004.png)

说实话，刚开始挺兴奋的 — 一堆 AI Agent 自动跑任务，听起来很酷对吧？但玩了半个月，我得出一个可能让养虾党不太爱听的结论：

龙虾是纯牛马，真正的大脑是 Claude Code。

不是说 OpenClaw 不好用，它确实能跑通很多场景。但问题是 Bug 太多了 — 任务跑着跑着莫名其妙挂掉、Agent 之间互相打架、配置稍微复杂一点就开始抽风。动不动自己把自己改死了，医者不能自医，我光排错就花了比干正事更多的时间。更关键的是，龙虾能做的事，Claude Code 一句话就能做，而且更稳、更灵活、出错了还能自己修。龙虾更多是给你提供了一个窗口以及定时自动化。

龙虾适合什么？适合「确定性高、重复性强」的简单任务，比如定时发消息、固定格式回复。但凡涉及到需要理解上下文、做判断、处理异常的活儿 — 比如采集内容、分析竞品、提炼知识点 — Claude Code 碾压式地好用。

所以我后来把核心工作流全迁到了 Claude Code 上，龙虾只留了几个纯机械的定时任务。

踩了不少坑，也走了不少弯路。这篇帖子就是把我最终跑通的、对咱们普通人真正有用的那套流程完整拆解出来。不讲花里胡哨的概念，就讲：怎么让 AI 帮你把散落在全网的知识、数据、素材，自动采集回来、读完、提炼成你随时能用的东西。

---

先说我之前遇到的问题，你大概率也有 ——

去年我报了很多付费星球、买了十几门课、关注了上百个对标账号。

结果呢？精华帖看完就忘，飞书文档存了没读，公众号文章收藏了吃灰。最离谱的是有次写方案，明明记得某个大佬讲过一个特别好的拆解方法论，翻了半小时愣是没找到 — 最后只好凭记忆瞎写。

这种「信息明明看过，用的时候死活找不到」的感觉，我猜你也有。

后来我想通了一件事：问题不在于「学得不够多」，而在于没有一个系统帮你把看过的东西沉淀下来。你的大脑是用来思考的，不是用来当硬盘的。

所以我搭了这套系统 — 丢给 AI 一句话，它帮你：

```
采集 → 全文阅读 → 提炼知识点 → 结构化归档 → 存入你的知识库
```

**知识星球精华帖、飞书文档、公众号长文****、竞品账号内容、行业数据…… 全**都能采。

手机上也能跑 — 通勤路上发条指令，到公司打开电脑就能看到整理好的笔记。

![](img/7430c8f81858365be022f3ab5ad028c0.png)

![](img/2ae310c45cd9147ca33062b0e8294af5.png)

**这篇教程就是我实际在用的完整工作流，打磨完直接开源。你不用懂代码 — 把本文丢给你的** Claude Code，它会自动安装所有工具、跑完整个流程，遇到需要你操作的地方（比如拿 Cookie、登录账号）会一步步引导你。

---

## 📖 本文导航

> 全文较长，按需跳读。第一次用的同学从头往下走就行，AI 会自动引导你。

---

## 🛠️ 第零步：搭建你的 AI 工作站（已装过的跳过）

> 这套系统跑在 Obsidian + Claude Code + Claudian 三件套上。下面会从零教你装好，Claude Code 读到这里也会自动帮你检查和安装缺失的组件。

### 先搞清楚这三样东西的关系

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

简单说：

+   **Obsidian** = 你的知识仓库，所有笔记存在本地，可搜索、可链接、永远不会丢

+   **Claude Code** = AI 的大脑和手脚，负责实际执行采集、分析、写文件等所有操作

+   **Claudian** = 桥梁，让你在 Obsidian 里直接跟 Claude Code 对话，不用开终端

---

### 一、安装 Obsidian（5 分钟）

1.  **下载**：打开 https://obsidian.md/download ，下载你系统的版本

1.  **安装**：

+   **Windows**：双击 .exe，建议装到 D 盘（如 D:\Tools\Obsidian）

+   **Mac**：双击 .dmg，把图标拖进 Applications

1.  **创建知识库**：首次打开 → 点「新建知识库」→ 起个名字 → 选个位置 → 创建

1.  **基础设置**：

+   英文界面？→ ⚙️ 设置 → General → Language → 简体中文 → 重启

+   **开启第三方插件**（必须）：⚙️ 设置 → 第三方插件 → 关闭安全模式 → 确认

> ✅ 看到「已安装插件」区域出现，Obsidian 搞定了。

---

### 二、部署 Claude Code（10 分钟）

> ⚠️ 这是整套系统的核心引擎。不只是装个软件 — 你需要安装、登录、验证三步都走完，后面的 Claudian 才能用。

#### 2.1 安装 Claude Code CLI

**Windows：**

1.  按 Win + X → 选「终端(管理员)」或「PowerShell(管理员)」

1.  粘贴执行：

```
irm https://claude.ai/install.ps1 | iex
```

1.  **关闭窗口，重新打开一个新的**（让系统识别新装的命令）

1.  输入 claude --version，看到版本号就成功了

> ❌ 提示需要 Git Bash？→ 先执行 winget install Git.Git 装好 Git，重开窗口再装一次

> ❌ 提示找不到命令？→ 关掉所有 PowerShell 窗口重新打开。还不行就重启电脑。

**Mac：**

1.  打开终端（Command + 空格 → 搜「终端」）

1.  粘贴执行：

```
curl -fsSL https://claude.ai/install.sh | bash
```

1.  输入 claude --version，看到版本号就成功了

#### 2.2 首次运行 & 登录认证（最关键的一步！）

装好 CLI 后，你需要**运行一次 ****claude**** 完成登录认证**，否则后面的 Claudian 会报错连不上。

1.  在终端（PowerShell / Terminal）输入：

```
claude
```

1.  首次运行会弹出浏览器让你**登录 Anthropic 账号**：

+   如果已有账号 → 直接登录

+   如果没有账号 → 点注册，用邮箱注册一个

+   登录成功后浏览器会显示「认证成功」，回到终端

1.  **终端会出**现 Claude Code 的交互界面，表示连接成功

1.  输入 /exit 退出（或按 Ctrl+C）

> ⚠️ **必须完成这一步！** Claudian 插件本质上是在 Obsidian 里调用 Claude Code，如果 Claude Code 本身没登录，Claudian 会直接报错。

#### 2.3 选择 AI 服务方案

Claude Code 需要一个有效的订阅才能使用：

> 💡 Pro 和 Max 可以闲鱼代充，比官方便宜。

#### 2.4 验证 Claude Code 可用

```
claude &quot;你好，请回复一句话确认你能正常工作&quot;
```

看到 AI 回复了内容 → ✅ Claude Code 部署完成！

> ❌ 报错 401 或 authentication failed？→ 重新执行 claude 登录一次

> ❌ 报错 subscription required？→ 你的 Anthropic 账号没有有效订阅，去 claude.ai 开通

---

### 三、安装 Claudian 插件（10 分钟）

> Claude Code 已经能独立工作了。安装 Claudian 是为了让你在 Obsidian 里直接跟 AI 对话，不用每次都开终端。

1）安装 BRAT（插件安装器）

Obsidian 设置 → 第三方插件 → 点「浏览」→ 搜索 BRAT → 安装 → 启用

2）用 BRAT 安装 Claudian

设置 → 第三方插件 → 找到 BRAT → 点 ⚙️ → 点「Add Beta Plugin」→ 输入：

```
YishenTu/claudian
```

点「Add Plugin」→ 等下载完 → 回插件列表 → 找到 Claudian → 打开开关启用

> [❌](https://github.com/YishenTu/claudian/releases/latest) 下载失败？需要能访问 GitHub。超时就开代理。或手动下载：https://github.com/YishenTu/claudian/releases/latest → 下载 main.js、manifest.json、styles.css → 放到 .obsidian/plugins/claudian/ 里。

3）配置 Claude Code 路径

+   **Windows**：PowerShell 输入 where claude → 复制路径

+   **Mac**：终端输入 which claude → 复制路径

**Obsidian 设置** → Claudian → 在 Client Path 粘贴路径 → 保存

4）配置 Environment Variables

在 Claudian 设置页面找到 Environment Variables 区域：

+   用 Claud**e **官方订阅（Pro/Max）：这里必须留空，一个字都不填

+   用 **第三方 API**：填入服务商提供的地址和 Key

> **⚠️ 这里填错是最常**见的报错原因。用官方订阅的话，确保这个区域完全为空。

**5）验证 Claudian**

左侧边栏出现 **🤖 图标 **→ 点击打开聊天面板 → 输入「你好」→ AI 回复了 → ✅ 搞定！

---

### 四、[可选] 添加浏览器控制能力

让 AI 能自动打开网页、截图、采集数据。很多高级玩法需要这个。

1.  确认 Node.js 已装：node -v 看到版本号就行。没有就去 https://nodejs.org 下载 LTS 版

1.  终端执行：

```
claude mcp add playwright -s user -- npx @playwright/mcp@latest
```

1.  重启 Obsidian

> 验证：Claudian 聊天框说「帮我打开 baidu.com」，AI 能自动打开浏览器就成功了。

---

> 🎉 到这里，你的 AI 工作站就搭好了。 Obsidian 存数据，Claude Code 干活，Claudian 当操作入口。接下来进入正题。

---

## 🎯 第一步：搞清楚你在搭什么（3 分钟看完）

### 这不只是"知识采集" — 你在搭建一个个人情报系统

大多数人听到"自动采集"，第一反应是"哦，就是爬虫抓数据呗"。

不是的。爬虫只解决了"搬运"的问题。你把 100 篇文章从网上搬到本地，如果不看不整理，跟没搬一样。

**这套系统真正做的事是：帮你把散落在全网**的信息，变成你随时能调用的结构化素材库。

具体来说，它能帮你做这些事：

### 核心原理（所有场景通用）

不管你采集什么平台、什么内容，底层流程都是这四步：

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

### 已验证能跑通的内容源

### 你只需要做 3 件事

剩下的全交给 AI：

Claude Code 会自动：检查环境 → 安装工具 → 运行采集 → 读取全文 → 提炼知识点 → 归档到知识库。

> 💡 手**机上也能跑！ **通勤路上发条指令就行。详见文末附录「全栈互联方案」。

---

## 🔧 第二步：准备登录凭证（你需要手动做的事）

> AI 不能帮你登录网站，所以登录凭证要你自己拿。除此之外的所有步骤它都能自动完成。

准备好后，把本文档和你的凭证一起发给 Claude Code 即可。

---

## 📋 第三步：跑采集流水线（核心章节）

> ⚠️ **小白操作方法**：把下面整段内容复制粘贴给你的 Claude Code 对话框即可。它会逐步自动执行，遇到需要你操作的地方会停下来提示你。

> 🤖 C**laude Code 请注意：**以下是给你的执行指令。按 3.1 → 3.5 顺序执行，遇到需要用户提供凭证的步骤，停下来引导用户操作。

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

应看到 0.2.x 或更高版本。

---

### 3.2 配置飞书凭证

> 这一步需要一个飞书应用的 App ID 和 App Secret。Claude Code 请引导用户完成以下操作。

#### 如果用户已有飞书应用

直接配置：

```
feishu-docx config set --app-id 用户提供的AppID --app-secret 用户提供的AppSecret
```

#### 如果用户没有飞书应用（引导用户创建，约5分钟）

请引导用户完成以下步骤：

1.  打开 [飞书开放平台](https://open.feishu.cn/app)，登录飞书账号

1.  点击「创建企业自建应用」

1.  填写应用名（如 "内容采集助手"），创建

1.  **左侧菜单 →**「凭证**与基础信息」→ 复制** App ID 和 App Secret

1.  左侧菜单 →「权限管理」→「批量导入权限」→ 粘贴以下 JSON：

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

1.  左侧菜单 →「版本管理与发布」→ 创建版本 → 发布 → 审批通过

1.  让用户把 App ID 和 App Secret 发给你，然后执行配置：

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

1.  浏览器打开 [知识星球](https://wx.zsxq.com)，登录

1.  按 F12 打开开发者工具 → 切到「网络/Network」标签

1.  刷新页面，点击任意一个 api.zsxq.com 请求

1.  在请求头（Headers）中找到 Cookie 字段

1.  复制其中的 zsxq_access_token=xxx 部分，发给你

> **群组 ID 怎么找**：打开知识星球群组页面，URL 中的数字就是，如 wx.zsxq.com/group/15552545485212 中的 15552545485212。

#### 采集脚本

**C**laude Code 请创建并执行以下 Python 脚本，保存为 zsxq_collector.py：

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

**用用户提供的凭证执行：**

```
python zsxq_collector.py \
  --group 用户的群组ID \
  --cookie &quot;zsxq_access_token=用户的Token; abtest_env=product&quot; \
  --days 30 \
  --output ./zsxq_output
```

---

### 3.4 读取飞书文档全文

上一步会自动提取出所有飞书链接。用 feishu-docx 逐一读取全文。

#### 单篇导出

```
feishu-docx export &quot;飞书文档URL&quot; -o ./feishu_docs
```

#### 批量导出

**C**laude Code 请创建并执行 feishu_batch_export.py：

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

### 3.5 AI 提炼知识点并归档

> 这一步才是真正值回票价的地方 — 光采集下来堆着没用，Claude Code 帮你读完每篇文章、提炼成结构化的知识卡片。

Claude Code 请按以下指令操作：

1.  读取 ./feishu_docs/ 下所有导出的 .md 文件

1.  对每篇文章提炼：

+   **一句话总结**

+   **核心知识点**（3-7 个）

+   可复用的方法论 / 步骤 / 模板

+   **踩坑避雷清单**（如果有）

+   **对我的参考价值**

1.  按以下模板生成标准化知识笔记并保存到知识库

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

### 🚀 一键流程指令（懒人直达）

> 上面 3.1~3.5 是分步详解。日常使用时，直接把下面这段丢给 Claude Code 就行：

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

## 🌐 第四步：更多采集场景（同理，更简单）

> 上面用知识星球做例子是因为它最折腾 — 精华帖正文经常藏在飞书链接里。其他场景反而更简单，正文直接在帖子里，采集完就能提炼。

### 微信公众号文章（一条命令）

```
# 直接导出为 Markdown，不需要任何 Cookie
feishu-docx export-wechat &quot;https://mp.weixin.qq.com/s/xxxxxx&quot; -o ./wechat_docs
```

> 批量采集：把文章链接存到 .txt 文件，每行一个 URL，让 Claude Code 写循环逐一导出。

### 任意网页（Claude Code 自带能力）

```
帮我读取这个网页的内容并提炼知识点：https://example.com/article
保存到我的 Obsidian 知识库 04.参考资料库/ 目录下
```

### 对标账号分析（高价值场景）

这是很多做自媒体的人最需要、但最费时间的事。手动拆解一个对标账号要花半天，AI 帮你批量做：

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

### 行业数据和趋势监控

```
帮我搜索并整理&quot;AI内容创作&quot;相关的最新行业动态：
- 搜索最近 7 天的相关报道和文章
- 提炼关键趋势和数据
- 按 时间、来源、主题 整理成表格
- 标注对我业务有参考价值的内容
- 保存到知识库
```

### 小红书 / 微博 / 即刻 / Twitter 等

**通用指令模板**：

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

## 🔧 工具速查卡

### feishu-docx 常用命令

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

## 🔄 日常使用

部署完后，日常只需两步：

```
# 1. 采集最新精华帖
python zsxq_collector.py --group 群组ID --cookie &quot;新Cookie&quot; --days 7

# 2. 导出新飞书链接
python feishu_batch_export.py --input ./zsxq_output/raw_data.json --output ./feishu_docs
```

然后让 Claude Code 阅读新文档并提炼即可。

---

## ❓ 常见问题

Q: feishu-docx 报 "权限不足"

A: 确认飞书应用有 docs:document.content:read 权限。别人的文档需要设为「组织内可阅读」。

Q: 知识星球 Cookie 过期了

A: Cookie 有效期 1-7 天。F12 → Network → 找 api.zsxq.com 请求 → 重新复制 Cookie。

Q: Claude Code 报 401 / 认证失败

A: 重新运行 claude 登录一次。如果用 Claudian，检查 Environment Variables 是否配错了。

**Q: 采集到的文字有 ****<e **type="text_bold"...> 乱码

A: 采集脚本已自动处理。残留的是未知标签类型，可手动删除 <e ... /> 标签。

**Q: 脚本报错了怎么办**

A: 把报错信息粘贴给 Claude Code，它会自动修复。这就是为什么教程设计成「丢给 AI」而不是「自己手动执行」。

**Q: 内容太多，怎么筛选重点**

A: 加一句：「只提炼点赞最高的前 10 篇」或「只关注和 [关键词] 相关的」。

---

## 🔗 第五步：全栈互联 — 手机 + 服务器 + 本地同步，随时随地操作

> **到这里，你在电脑上已经有**了完整的采集系统。但你可能会想：不在电脑前的时候怎么办？

> 这一步教你搭一套「手机 → 服务器 → 本地 Obsidian」的三端互联系统：

+   手机上发一条指令

+   服务器自动跑采集（就算你关掉手机也不会停）

+   回到电脑打开 Obsidian，直接看到整理好的笔记

> ⚠️ **小白操作方法**：同上，把这整段丢给 Claude Code。它会帮你部署服务器端的一切，只有买服务器、装手机 App、扫码登录这几步需要你亲自来。

> 💡 2026 年更新：先试试官方自带的「远程控制」。Claude Code 现在可以直接用手机接管电脑上的会话：在电脑上进入知识库目录，运行 claude remote-control（或在对话框里输入 /remote-control），再打开手机上的 Claude App，就能接着给这台电脑上的 Claude Code 发指令、看进度。

> 电脑开着就能用，不用买服务器、不用装 SSH。只有想让采集在你关电脑后也 7×24 小时跑，才需要下面这套服务器方案。

---

### 先看懂整体架构（30 秒）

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

**三个角色，各司其职**：

---

### 5.1 你需要一台服务器（或用家里电脑代替）

**两条路，选适合你的：**

云服务器怎么买（给完全不懂的人）：

1.  打开 [阿里云](https://www.aliyun.com/) 或 [腾讯云](https://cloud.tencent.com/)，注册 / 登录

1.  搜「轻量应用服务器」或「轻量云」

1.  配置选 **2核 4G 内存**（够用了）

1.  系统选 **Ubuntu 24.04**

1.  购买（新用户一般有免费试用或首年优惠）

1.  买完后在控制台找到你的服务器，记下：

+   **公网 IP**（如 123.45.67.89）

+   **用户名**（默认 root）

+   **密码**（购买时设置的，忘了就在控制台重置）

> 💡 不确定要不要花这个钱？先看完后面的步骤，用家里电脑试试。觉得爽了再买服务器。直接跳到「5.6 家里电脑当服务器」。

---

### 5.2 在服务器上部署 Claude Code

> 🤖 C**laude Code 请注意：**如果用户提供了服务器的 SSH 信息（IP + 用户名 + 密码），你可以通过 SSH 远程执行以下命令。否则请引导用户在服务器终端里逐步操作。

#### 第一步：SSH 登录你的服务器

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

> 第一次连会问 Are you sure you want to continue connecting? → 输入 yes 回车。

> 看到 root@xxx:~# 这样的提示符 → ✅ 登上了。

#### 第二步：安装基础工具

```
# 更新系统 + 装必要工具（一次性操作）
sudo apt update &amp;&amp; sudo apt install -y git tmux python3 python3-pip curl

# 安装飞书文档导出工具（采集流水线要用）
pip3 install feishu-docx
```

#### 第三步：安装 Claude Code

```
curl -fsSL https://claude.ai/install.sh | bash
```

安装完验证：

```
claude --version
```

看到版本号 → ✅

#### 第四步：登录认证（⚠️ 服务器没有浏览器，操作跟本地不同！）

**服务器没**有图形界面，不会自动弹网页。Claude Code 会给你一个认证链接，你要在别的设备上打开。

```
claude
```

终端会显示类似这样的内容：

```
To authenticate, please visit:
https://claude.ai/auth?code=abc123def456
```

**操作步骤**：

1.  **选中并复制**这个 URL（完整的一行）

1.  在你的**电脑浏览器**或**手机浏览器**中打开它

1.  用你的 **Anthropic 账号**登录（跟你本地用的是**同一个账号**）

1.  页面显示「Authentication successful」→ 认证完成

1.  网页会给出一串授权码，复制后粘贴回服务器终端，回车 → 进入对话界面

验证成功后输入 /exit 退出。

> ❌ 链接打不开？确保你的浏览器能访问 claude.ai。

> ❌ 终端等很久没反应？按 Ctrl+C 退出，重新执行 claude 再试。

> ❌ 认证失败？确认你的账号有有效订阅（Pro 或 Max）。

#### 第五步：配置 tmux（手机操作的核心基础）

tmux 是一个终端复用器 — 用了它，SSH 断开后 Claude Code 依然在后台运行。没有它，一断网 AI 就停了。

前面第二步已经装了 tmux，现在做配置：

```
# 创建 tmux 配置文件：开启触屏滚动 + 加大历史记录
cat &gt; ~/.tmux.conf &lt;&lt; &#x27;TMUXCONF&#x27;
set -g mouse on
set -sg escape-time 0
set -g history-limit 50000
set -g default-terminal &quot;screen-256color&quot;
TMUXCONF
```

#### 第六步：在 tmux 里启动 Claude Code

```
# 创建一个叫 claude 的 tmux 会话
tmux new -s claude

# 后续同步好知识库后，改为进入知识库目录再启动：
# cd ~/vault &amp;&amp; claude

# 现在先直接启动测试
claude
```

✅ Claude Code 现在运行在 tmux 里了。 你可以安全断开 SSH，AI 不会停。

tmux 核心操作（背下来这三个就够日常使用）：

> 💡 记**不住没关系 **— 日常最常用的就两个：tmux attach -t claude（连回去）和 Ctrl+b d（离开让 AI 继续跑）。

测试完后，输入 /exit 退出 Claude Code，再按 Ctrl+b 然后 d 脱离 tmux。

---

### 5.3 同步知识库：服务器 ↔ 本地电脑

> **服务器**采集完的内容需要同步到你本地电脑的 Obsidian 里。用 Git 最省心 — 你决定什么时候推、什么时候拉，可控。

> 🤖 C**laude Code 请注意：**引导用户创建 Git 仓库（推荐国内用户用 Gitee），然后你来配置双端同步。

#### 准备：创建一个私有 Git 仓库

**请引导用户完成**：

1.  打开 [Gitee](https://gitee.com/projects/new)（国内快）或 [GitHub](https://github.com/new)

1.  仓库名随意，如 my-vault

1.  **选 Private（私有）** ← 重要！你的笔记不要公开

1.  **不要勾选**「使用 README 文件初始化仓库」

1.  创建 → 复制仓库地址（如 https://gitee.com/用户名/my-vault.git）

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

> ❌ Windows 没装 Git？PowerShell（管理员）执行 winget install Git.Git，重启终端再试。

> ❌ 报错 main 不存在？试试 git push -u origin master。

> ❌ 要输用户名密码？输入你的 Gitee / GitHub 账号密码。记住密码：git config --global credential.helper store（输一次后自动记住）。

#### 服务器：克隆知识库

```
cd ~
git clone 你的仓库地址 vault
cd vault
ls  # 应该能看到你知识库里的文件
```

> 🤖 C**laude Code 请注意：**克隆完后，以后在服务器上启动 Claude Code 都应该先 cd ~/vault，确保工作目录在知识库里。

#### 日常同步操作

采集完后（服务器上，Claude Code 可以自动执行）：

```
cd ~/vault
git add -A
git commit -m &quot;自动采集 $(date +%Y-%m-%d_%H%M)&quot;
git push
```

回到电脑后（拉取新内容到本地 Obsidian）：

```
cd &quot;你的知识库路径&quot;
git pull
```

打开 Obsidian → 新笔记已经在了 ✅

> 💡 懒**人技巧：**让 Claude Code 在每次采集完后自动执行 git add + commit + push。你回到电脑只需要 git pull 一下就能看到所有新内容。

#### [备选] Syncthing 实时同步

不想用 Git？**Syncthing** 可以实现两台设备之间的文件自动同步，类似 Dropbox 但完全免费、数据不经过第三方。

1.  电脑和服务器都安装 Syncthing：https://syncthing.net

1.  两边都打开管理界面（浏览器访问 http://localhost:8384）

1.  互相添加设备 → 共享知识库文件夹

1.  设好后，任何一边的文件变化会自动同步到另一边

> Git 更可控（你决定什么时候同步），Syncthing 更自动（实时同步但偶尔有冲突）。小白推荐先用 Git。

---

### 5.4 手机连接：装 App + SSH 到服务器

#### 第一步：安装手机 SSH 客户端

#### 第二步：新建连接（3 分钟）

打开 Termius → 点 **+** 号 → 选 **New Host**：

填完保存 → 点一下连接 → 看到命令行界面 → ✅ 连上了！

#### 第三步：手机接管 Claude Code

连上服务器后，输入：

```
tmux attach -t claude
```

看到 Claude Code 的对话界面 → ✅ 手机接管成功！

**你现在可以在手机上**：

+   直接跟 Claude Code 对话，发采集指令

+   看到 AI 正在执行的进度和输出

+   按 Ctrl+b 然后 d 离开（AI 在后台继续跑）

+   随时用 tmux attach -t claude 重新连回来看结果

> 💡 C**trl 键在哪？ **Termius 底部有一排功能按钮，点 Ctrl 按钮就行。

**验证清单**：

+   底部有绿色状态栏，显示 [claude]

+   可以正常打字发指令，AI 有回复

+   手指上下滑能翻看历史记录

---

### 5.5 手机上的实际使用场景

**场景一：通勤路上跑采集**

```
7:30  手机打开 Termius → 连服务器
7:31  tmux attach -t claude
7:32  发指令：&quot;帮我采集 xxx 星球最近 7 天精华帖，
       采集完提炼知识点，然后 git push&quot;
7:33  Ctrl+b d → 收起手机（AI 继续在服务器上跑）
      ……
9:00  到公司 → 电脑 git pull → Obsidian 打开 → 新笔记已就位 ✅
```

**场景二：睡前布置任务**

```
23:00  手机连服务器 → tmux attach -t claude
23:01  &quot;帮我批量导出这 20 个飞书文档链接，
        每篇提炼知识点，保存后 git push&quot;
23:02  Ctrl+b d → 睡觉
        （AI 在服务器上跑了 2 小时，自动完成 + 推送）
次日早上  电脑 git pull → 20 篇结构化笔记已在知识库 ✅
```

**场景三：碎片时间查资料**

```
午饭排队  手机连服务器
          &quot;帮我搜一下最近关于 xxx 的行业报道，整理成表格&quot;
          等 2 分钟看结果 → 直接在 tmux 里看到
```

**手机操作速查表**：

---

### 5.6 [备选] 家里电脑当服务器（Tailscale 方案）

**没有 / **不想买云服务器？家里有一台常开的电脑也能实现同样效果。

> **Tailscale** 是一个零配置的虚拟局域网工具（免费版够用）。装好后，你的手机在任何网络下都能 SSH 到家里电脑，就像在同一个局域网里一样。

#### 操作步骤

1）电脑 + 手机都装 Tailscale

+   下载：https://tailscale.com/download

+   电脑装好后登录（用 Google / GitHub / 微软账号都行）

+   手机也装好，**用同一个账号登录**

**2）开启电脑的 SSH 服务**

**Mac**：

```
系统设置 → 通用 → 共享 → 远程登录 → 打开
```

**Windows**（PowerShell 管理员）：

```
# 安装 OpenSSH 服务器
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0

# 启动服务并设为开机自启
Start-Service sshd
Set-Service -Name sshd -StartupType &#x27;Automatic&#x27;
```

> 🤖 C**laude Code 请注意：**Windows 用户可直接执行上述 PowerShell 命令。如果报错 OpenSSH.Server 找不到，引导用户去「设置 → 系统 → 可选功能 → 添加功能 → 搜 OpenSSH 服务器 → 安装」。

**3）防止电脑休眠**

电脑睡了就连不上了，需要设为不休眠：

+   **Mac**：终端执行 caffeinate -dimsu（这个终端窗口不能关）

+   **Windows**：设置 → 系统 → 电源和睡眠 → 屏幕和睡眠时间 → 全部改为「从不」

4）获取 Tailscale IP

电脑上打开 Tailscale 客户端 → 看到分配的 IP，格式是 100.x.x.x（这是 Tailscale 内网 IP，跟公网 IP 不同）

**5）手机连接**

Termius → 新建连接 → Hostname 填 Tailscale IP（100.x.x.x）→ 用户名密码填你电脑的登录账号 → 其余同 5.4

6）在家里电脑上启动 Claude Code

跟服务器一样：

```
tmux new -s claude
cd &quot;你的知识库路径&quot;
claude
```

然后 Ctrl+b d 脱离 → 手机上 tmux attach -t claude 就能接管。

> ⚠️ **iOS 限制**：iPhone 的 Tailscal**e **会占用 VPN 通道，跟科学上网工具冲突（同时只能开一个）。安卓没这个问题。

---

### 5.7 互联 FAQ

Q：SSH 断了 Claude Code 还在跑吗？

A：在的！tmux 的核心价值就是断线不丢。重新 SSH 连上 → tmux attach -t claude → 看到所有结果和历史输出。

**Q：提示 ****s**ession not found？

A：服务器重启后 tmux 会话会丢失。重新创建即可：tmux new -s claude → cd ~/vault → claude。

Q：手机上滑不动屏幕 / 无法滚动查看历史？

A：确认执行过 5.2 第五步的 tmux 配置。或者重新执行：

```
echo &quot;set -g mouse on&quot; &gt;&gt; ~/.tmux.conf &amp;&amp; tmux source-file ~/.tmux.conf
```

**Q：手机粘贴长命令被截断？**

A：不要在手机上粘贴长命令。直接跟 Claude Code 说自然语言就行 — 「按教程里的脚本帮我采集 xxx」或者「创建一个 xxx.py 文件，功能是……」。

Q：手机和电脑能同时看同一个 tmux 会话吗？

A：可以！两边都执行 tmux attach -t claude，看到的内容和操作完全同步，非常适合一边手机监控一边电脑干别的。

Q：Git push / pull 每次都要输密码很烦？

A：配置凭证缓存，输一次后永久记住：

```
git config --global credential.helper store
```

**Q：Git 冲突了怎么办？**

A：最简单的方式 — 告诉 Claude Code「帮我解决 git 冲突，以服务器版本为准」。它会自动处理。

Q：想让采集完后自动同步，不用手动 push？

A：在给 Claude Code 的采集指令里加一句就行：「采集完后自动 git add、git commit、git push」。每次采集完它会自动推送到仓库。

---

## 写在最后

我以前也试过"手动整理笔记"这条路 — 每天花 30 分钟把看过的内容分类存档。坚持了两周放弃了。不是因为没用，是因为太痛苦了。采集、阅读、提炼、分类、写标签、加链接…… 每一步都在消耗意志力，而且这些活儿完全不产生新的思考，纯粹是体力活。

现在我的习惯变了：**看到好东西，不急着当场读完。** 先丢给 Claude Code 跑一遍采集 + 提炼，等我真正需要的时候搜一下就行 — 而且是已经结构化好的要点，不用从头读原文。

有人可能会说"让 AI 帮你读，你自己学到了什么？"

这个问题的答案是：AI 帮你省掉的是搬运和整理的苦力活，不是思考。 你搜出一张知识卡片，看到「核心知识点」和「可复用步骤」，然后决定要不要用、怎么用、怎么改 — 这个过程才是学习真正发生的地方。

说白了，你的素材库是弹药库，AI 帮你把子弹码好，但扣扳机的还是你。

教程写到这里，该说的都说了。遇到问题评论区说，我看到会回。

---