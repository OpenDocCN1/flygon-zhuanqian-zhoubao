# 把 X/Twitter 动态搬进飞书表：n8n 自动化工作流全攻略

做 AI 相关工作的朋友应该都有同感：X 上的信息更新速度实在惊人，隔一两天不看，感觉就脱节了。OpenAI 这边刚发布新模型，那边开源社区又冒出新的突破项目；Sam Altman 和 Andrew Ng 这类高频输出的博主，再加上各家 AI 机构的官方账号，动态几乎没停过。全部靠手动刷，既费时间又容易漏掉关键内容。

先自我介绍一下：我叫李李，早年在互联网大厂写前端，现在 All in AI，专注 AI 编程和智能体方向，最近跟着福哥团队一起折腾 n8n。今天想分享一套我常用的组合打法：让 n8n 负责定时调度和数据清洗，RSSHub 负责把 X/Twitter 的内容转成标准 RSS 源，最终自动写入飞书多维表。你只需要把要监控的账号在表里维护好，剩下的事交给自动化跑。

详细的图文步骤我也整理成了一份飞书文档：https://fcnyd8nggrgd.feishu.cn/docx/LyesdhHzSozeDdx7IsRcOj4rnFb

![](img/44e13307e30e81efc4576150d9864688.png)![](img/6abd5daf01f0e798e0b53540ff1f6f88.png)![](img/6ae77984b514b9de3438d1682d1da550.png)

---

## 跑通后是什么效果

完成后你会得到一张自动更新的飞书表，每条记录都包含作者、标题、正文、摘要、原文链接、发布时间和采集时间；同时用另一张“监控名单”来维护要追踪的账号，想增加或暂停某个账号，直接改表即可。

整体流程一句话就能说清：定时器触发 → 读取监控名单 → RSSHub 拉取内容 → 清洗过滤 → 批量写入飞书表。

## 前置准备：n8n 与飞书

### 先把 n8n 跑起来

n8n 的基础安装与环境配置，参考《从新手到极客的 n8n 成长地图》第一站的内容即可，这里不再展开。

### 飞书开放平台：拿 OpenID

要让 n8n 把数据写进飞书，先得解决“写给哪个用户”的问题。在飞书开放平台获取个人 OpenID，有两种途径：

- 官方说明：https://open.feishu.cn/document/faq/trouble-shooting/how-to-obtain-openid
- 通过手机号反查用户 ID：https://open.feishu.cn/document/server-docs/contact-v3/user/batch_get_id?appId=cli_a80cae260f3b900d

### 建两张多维表

先建一张信息汇总表，模板选用系统自带的“数据表通用模板”，字段可按需增减：

| 字段 | 类型 |
|---|---|
| 作者（author） | 文本 |
| 标题（title） | 文本 |
| 内容（content） | 文本 |
| 内容片段（contentSnippet） | 文本 |
| 链接（link） | 超链接 |
| 发布时间（pubDate） | 日期 |
| 采集时间 | 日期（新记录自动填当前时间） |

再建一张监控名单，专门登记要盯的账号：

| 字段 | 类型 |
|---|---|
| 作者 | 文本 |
| ID | 文本 |
| 平台 | 单选，当前选 X/Twitter，也可扩成 YouTube / TikTok / 📕 / 👸号 / 抖音 |
| 类别 | 多选，针对 X/Twitter 时填 posts、media |
| 继续监控 | 单选（是 / 否） |

## 在本地启动 RSSHub 服务

要稳定拿到 X 上的内容，建议在自己机器上跑一个 RSSHub 实例。

**1. 新建目录并安装 Docker**

先创建一个名为 `RSSHub` 的文件夹作为项目目录。然后到 https://www.docker.com/ 下载安装 Docker，装过可跳过。

**2. 下载编排文件**

```bash
wget https://raw.githubusercontent.com/DIYgod/RSSHub/master/docker-compose.yml
```

**3. 准备 `.env`**

再新建 `.env` 文件，并在 `docker-compose.yml` 中用 `env_file` 把它挂进来。这样系统配置和平台登录信息都可以集中在同一个文件里维护。

`docker-compose.yml` 内容如下：

```yaml
services:
    rsshub:
        # two ways to enable puppeteer:
        # * comment out marked lines, then use this image instead: diygod/rsshub:chromium-bundled
        # * (consumes more disk space and memory) leave everything unchanged
        image: diygod/rsshub # or ghcr.io/diygod/rsshub
        restart: always
        ports:
            - "1200:1200"
        env_file:
            - .env
        environment:
            NODE_ENV: production
            CACHE_TYPE: redis
            REDIS_URL: "redis://redis:6379/"
            PUPPETEER_WS_ENDPOINT: "ws://browserless:3000" # marked
        healthcheck:
            test: ["CMD", "curl", "-f", "http://localhost:1200/healthz"]
            interval: 30s
            timeout: 10s
            retries: 3
        depends_on:
            - redis
            - browserless # marked
    browserless: # marked
        image: browserless/chrome # marked
        restart: always # marked
        ulimits: # marked
            core: # marked
                hard: 0 # marked
                soft: 0 # marked
        healthcheck: # marked
            test: ["CMD", "curl", "-f", "http://localhost:3000/pressure"] # marked
            interval: 30s # marked
            timeout: 10s # marked
            retries: 3 # marked
    redis:
        image: redis:alpine
        restart: always
        volumes:
            - redis-data:/data
        healthcheck:
            test: ["CMD", "redis-cli", "ping"]
            interval: 30s
            timeout: 10s
            retries: 5
            start_period: 5s

volumes:
    redis-data:
```

**4. 填写 X 平台凭证**

打开网页版 https://x.com 获取 `TWITTER_AUTH_TOKEN`，然后按下面这个结构填入 `.env`，尖括号里的内容替换成你自己的：

```
# 系统级配置参考：https://docs.rsshub.app/zh/deploy/config
# 账号参数按对应路由文档填写
# X (Twitter) 路由文档：https://docs.rsshub.app/zh/routes/popular#x-twitter
TWITTER_USERNAME=<你的用户名>
TWITTER_PASSWORD=<你的密码>
TWITTER_AUTH_TOKEN=<网页端获取的token>
```

**5. 启动并验证**

```bash
docker-compose up -d
```

稍等片刻，访问 http://localhost:1200 确认服务正常即可。

以后更新镜像或调整配置时，先拉新再重建容器：

```bash
docker-compose pull
docker-compose down && docker-compose up -d
```

## 在 n8n 画布上串联各节点

下面按顺序把 n8n 工作流搭起来。

**第一步：定时触发**

拖入 Schedule Trigger 节点，先设置时区，再让它在每天凌晨自动执行一次。当前逻辑默认抓取前一天的动态，想回溯更多天，可以在后面的代码里改参数。

**第二步：集中定义变量**

放置 Edit Fields (Set) 节点，把飞书相关参数集中放到这里，方便后续节点引用：

| 变量名 | 类型 | 填入内容 |
|---|---|---|
| 多维表格Token | String | `<配置多维表格Token>` |
| 监控账户列表Table | String | `<配置多维表格数据表Table>` |
| X/Twitter Table | String | `<配置多维表格数据表Table>` |
| 消息接收者ID | String | `<配置获取的接收账户ID>` |

**第三步：读取监控名单**

这一步需要依赖飞书多维表格的读取节点，安装方式见文首飞书文档。配置好之后，用它把监控名单里的账号记录捞出来。

**第四步：名单判空**

接一个 If 节点，检查读回来的结果是否为空；没有可监控的账号就直接结束流程，避免无效请求。

**第五步：把账号信息按平台分组**

插入 Code 节点，对账号列表做格式化。代码会先检查关键字段是否存在，只保留“继续监控”为“是”的记录，再按平台归组：

```javascript
// 可以约定好输出输出，然后让 AI 输出代码即可

// 从输入中获取项目列表，并确保关键字段存在。

const items = $input.first().json.data.items.filter(item =>

  item.fields['作者'] &&

  item.fields['ID'] &&

  item.fields['平台'] &&

  item.fields['继续监控'] === "是"

);

// 使用 .reduce() 方法将项目分组到一个新对象中。

// 'acc' 是累加器（我们的最终对象），'item' 是循环中的当前项目。

const groupedByPlatform = items.reduce((acc, item) => {

  // 获取平台名称用作键（例如："X（Twitter）"）

  const platformKey = item.fields['平台'];

  // 如果这个平台的键在结果对象中还不存在，

  // 就将其初始化为一个空数组。

  if (!acc[platformKey]) {

    acc[platformKey] = [];

  }

  // 创建格式化后的记录。

  // 注意：我已将 item.fields['作者'][0] 修正为 item.fields['作者'][0].text

  // 以便获取实际的作者名字字符串，这很可能是你需要的。

  const record = {

    author: item.fields['作者'][0].text,

    id: item.fields.ID[0].text,

    category: item.fields['类别']

  };

  // 将新创建的记录添加到对应平台的数组中。

  acc[platformKey].push(record);

  // 返回累加器（acc），以便在下一次迭代中使用。

  return acc;

}, {}); // 累加器的初始值是一个空对象 {}。

// 返回最终的分组对象。

// 这样包装可以使其成为一个单独的数据项，方便后续节点处理。

return [{

  json: groupedByPlatform

}];
```

**第六步：确认 X/Twitter 分组存在**

再放一个 If 节点，判断上一步输出的对象里有没有 `X/Twitter` 这个分组；没有就跳过抓取逻辑。

**第七步：拆分并循环**

用 Split Out 节点把分组对象拆成多条独立记录，让后续能逐个账号处理；再接 Loop Over Items 节点进入循环。循环开始处放一个 Wait 节点，控制请求间隔，避免频率太高。

**第八步：Posts / Media 分流抓取**

在循环内部用 Switch 节点根据类别拆出两条分支，两条分支都用 RSS Read 节点读取本地 RSSHub 数据。RSS 基础地址是：

```text
http://host.docker.internal:1200
```

Posts 走 `/twitter/user/:id/:routeParams?`，拼出来的地址是：

```text
http://host.docker.internal:1200/twitter/user/{{ $json.id }}
```

Media 走 `/twitter/media/:id/:routeParams?`，拼出来的地址是：

```text
http://host.docker.internal:1200/twitter/media/{{ $json.id }}
```

`:id` 即账户 ID，`routeParams` 为可选参数。X 账号的授权信息在部署 RSSHub 时已经配好，这里只需拼地址。如果某个账号抓取异常，把异常分支接回循环开始端，就能继续处理下一个账号。

**第九步：合并两路结果**

用 Merge 节点把 Posts 和 Media 两条分支的数据汇成一路，方便后续统一清洗。

**第十步：过滤时间并格式化飞书字段**

最后一个 Code 节点负责两件事：按时间范围过滤数据（默认取前一天到当前时刻的内容）；把记录整理成飞书多维表格批量更新需要的结构。

这里有个 n8n 的坑要提醒：循环会让上下文被重置，Set 节点里定义的字段在循环内无法直接引用，所以代码里需要通过特殊变量 `$input` 访问节点的原始输出，再进入过滤和映射逻辑：

```javascript
// 可以约定好输出输出，然后让 AI 输出代码即可

// --- 1. 在这里修改天数 ---
// 设置要从几天前开始获取数据（一直获取到当前时刻）
// 例如: 3 代表获取从3天前的此刻，到现在的此刻之间的所有数据
const daysAgo = 1;

// --- 2. 统一在 UTC 时区下，定义时间范围 ---
// 获取当前的 UTC 时间作为筛选的结束点
const endTimeUTC = DateTime.now().setZone('utc');

// 计算筛选的开始时间点
const startTimeUTC = endTimeUTC.minus({ days: daysAgo });

// --- 3. 获取、筛选并格式化数据 ---
const allItems = $input.all();

const records = allItems
  .filter(item => {
    // 确保 json.isoDate 字段存在
    if (!item.json.isoDate) {
      return false;
    }
    // 将输入的 UTC 时间字符串解析为 DateTime 对象
    const itemDate = DateTime.fromISO(item.json.isoDate);
    // 检查日期是否有效
    if (!itemDate.isValid) {
      return false;
    }
    // 【核心筛选逻辑】
    // 判断日期是否落在 [N天前的此刻, 当前此刻] 的范围内
    return itemDate >= startTimeUTC && itemDate <= endTimeUTC;
  })
  .map(item => ({
    fields: {
      "作者（author）": item.json.author,
      "标题（title）": item.json.title,
```

后面的链接、发布时间等字段，照同样的 `"字段名": 值` 结构继续在 map 里补全；补完后把 `records` 作为最终输出，交给飞书表格更新节点批量写入即可。

## 跑通之后还能做什么

这条链路闭环后，还可以继续扩展：把监控范围扩到 YouTube / TikTok / 📕 / 👸号 / 抖音等平台，调整抓取频率，增加新内容提醒，或者把数据接到其他分析工具里。所有配置细节都在文首的飞书文档中，按步骤操作即可复现。

# 别再做“人肉搜集器”了！一套工作流，让你从全网爆款到技术趋势一网打尽

每天早上醒来，你是不是要先刷一遍新闻、技术社区、社交平台，生怕错过什么重要信息？好不容易刷完一圈，时间没了，脑子还一团浆糊——因为你把大半精力都耗在了“找信息”上，而不是“懂信息”上。

其实，这件事完全可以交给自动化工具去干。今天分享一个我亲测好用的搭建思路，不用写多复杂的代码，利用现成的RSS源和在线表格，就能给自己配一套“信息雷达”，实现全天候自动监测、分类存储、异常提醒，甚至还能让AI帮你做摘要和趋势分析。

## 第一步：让数据自动“排队进场”

这套系统的起点，是用RSS订阅把分散在各个角落的更新源统一拉取过来。关键的一步是**格式化数据**——别一听“格式化”就头大，本质上就是把你抓到的每一条信息，整理成一个表格能读懂的标准字段。

具体来说，你需要从每条推送里提取这几样东西：
- 正文内容（content）
- 正文的摘要片段（contentSnippet）
- 原文链接（link）
- 发布时间（pubDate，这里要注意转成毫秒时间戳，方便排序）

别小看这一步，数据整齐了，后面批量入库才能不报错。整理好之后，再配置几个关键参数——多维表格的Token、对应的数据表ID、消息接收者ID，以及组装好的记录数组（records）。这里其实是在为后面的“批量写入”做弹药准备。

## 第二步：批量入库 + 异常提醒，缺一不可

数据格式化好了，下一步就是把它批量写进你的多维表格。可以参考“Feishu社区节点”的方式，一次更新多条记录，省去逐条手填的麻烦。这相当于给你的表格装了个“自动收货”入口，新信息源源不断地自己进来。

但自动化不能光顾着跑，还得会“喊救命”。所以记得加一个**异常提醒**功能：一旦某条数据写入失败、或者接口报错，系统能立刻发消息通知你。这样你就不用像个侦探一样天天盯着日志找Bug了。当然，要实现消息通知，需要提前开通对应的消息权限，具体路径可以参照多维表格的使用流程来设置。

等一切调试通过、测试无异常，别忘了**激活工作流**，让它开始7×24小时自动运转。

## 第三步：解锁“全网监控”和“AI智囊”

只盯一个平台远远不够，毕竟信息是全网流动的。好在这套系统的扩展性非常强，只需要再加几个分支，就能从单一信息源升级成全网雷达：

- **多平台监控**：把YouTube、TikTok、📕、👸号、抖音等平台的RSS订阅地址（可通过RSSHub获取）添加进来，同样做分支处理，抓到的内容按来源分类存进多维表格。这样，你的“千里眼”就覆盖了全网主流内容池。

- **AI内容分析**：在流程中插入一个大模型节点，让AI帮你做速读摘要，甚至分析某个技术趋势。分析结果再存回多维表格，那就相当于给系统配备了一个“智囊团”。

## 最后说两句

别看这套系统搭建起来要花点心思，但一旦跑起来，你就彻底告别了“手动搬砖”的日子。它把那些重复、耗时、毫无技术含量却无比繁琐的信息搜集工作，全部自动化、智能化，让你把宝贵的精力用来做真正有意义的事——理解信息、洞察趋势，而不是当个“人肉搬运工”。

所谓自动化工具的价值，就在于此：在信息爆炸的时代，它让你拥有自己的“千里眼”和“顺风耳”，从此不再被洪流淹没，而是站在高处，看清潮水的方向。

希望这个思路，能帮你从今天开始，把时间还给自己。