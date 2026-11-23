# n8n工作流：一键自动监控X/Twitter平台，保姆级使用教程

> 来源：[https://fcnyd8nggrgd.feishu.cn/docx/LyesdhHzSozeDdx7IsRcOj4rnFb](https://fcnyd8nggrgd.feishu.cn/docx/LyesdhHzSozeDdx7IsRcOj4rnFb)

> 小伙伴们，大家好，我是李李，前大厂资深前端开发，All in AI，深耕 AI 编程、智能体领域，近期跟着福哥团队一起深度学习和使用 n8n 中。

AI 圈一天，人间一年。手动刷 X 太累了！

稍微一两天不看，感觉就错过了一个时代。今天 OpenAI 发布了新模型，明天某个开源项目又有了重大突破，各路大神在 X 上讨论得热火朝天。想跟上节奏，就得不停地刷 Sam Altman、Andrew Ng 这些大佬的账号，还得盯着各大 AI 公司的官方动态。但谁又有那么多时间呢？手动刷效率也低，还容易漏掉关键信息。

今天我们换一个玩法，通过 n8n 这个自动化工具结合 RSSHub 搭建一个自动化监控的“情报站”。它可以自动帮你盯着你想关注的 AI 大佬和公司，把他们最新的动态、想法全都抓回来，整整齐齐地放在你的飞书表格里，等着你批阅。

# 效果展示

![](img/f402b1955083e83a4ccd5ae1f9151028.png)

![](img/51c413cf08d46c6de198f64cbcc7d8cd.png)

# 工作流拆解

![](img/e648eeb74d6322f8ac8cb48844928fba.png)

## n8n 环境搭建

[《从新手到极客的n8n成长地图》第一站](https://fcnyd8nggrgd.feishu.cn/docx/KaT0dD7ZuorRU4x38FDcCAqJnCg)

## 飞书多维表格使用

[n8n中如何使用飞书多维表格](https://fcnyd8nggrgd.feishu.cn/docx/Xf0tdbhU6otcOgx7BA1cpsT3nlb)

### 如何获取个人账户ID

> 官方文档（飞书开放平台）：https://open.feishu.cn/document/faq/trouble-shooting/how-to-obtain-openid

通过手机号获取个人账户ID：https://open.feishu.cn/document/server-docs/contact-v3/user/batch_get_id?appId=cli_a80cae260f3b900d

![](img/0dd10f6d20961123a15cdb882580c483.png)

## 创建多维表格

+   通用数据表模版

![](img/7ac021ef4f914673d868f0ef64e7eef5.png)

```
// 配置字段 可自行扩展修改

作者（author） 文本类型

标题（title） 文本类型

内容（content） 文本类型

内容片段（contentSnippet） 文本类型

链接（link） 超链接类型

发布时间（pubDate） 日期格式

采集时间 日期格式 新纪录自动填写创建
```

+   监控账户列表

![](img/09d81d016fb39ccff35f32b31155218c.png)

```
// 配置字段 可自行扩展

作者 文本类型

ID 文本类型

平台 单选 （X/Twitter、...可扩展多平台：Youtube、TikTok、小红书、公众号、抖音）

类别 多选 （针对 X/Twitter 平台：posts、media）

继续监控 单选（是、否）
```

## RSSHub 本地部署

> 部署参考文档：https://docs.rsshub.app/zh/deploy/

### 创建文件夹

> 创建一个新的文件夹：RSSHub

![](img/8d8ab6c9faffe66fc1591bd5971b46ea.png)

### 安装 Docker 客户端

> https://www.docker.com/

+   下载系统对应的安装包，安装即可。（已安装可忽略）

![](img/13d379846abfd6b549a18b652310e41e.png)

### Docker Compose 部署

#### 安装

+   下载 docker-compose.yml

```
wget https://raw.githubusercontent.com/DIYgod/RSSHub/master/docker-compose.yml
```

![](img/401d89a71c8d7b75ec2bba73bf5eb107.png)

+   创建 .env 文件并关联到 docker-compose.yml 文件中，方便后期集中配置系统配置和平台登录账户信息

![](img/c65adabd9aa9a6a2b1e94146dad40009.png)

```
services:
    rsshub:
        # two ways to enable puppeteer:
        # * comment out marked lines, then use this image instead: diygod/rsshub:chromium-bundled
        # * (consumes more disk space and memory) leave everything unchanged
        image: diygod/rsshub # or ghcr.io/diygod/rsshub
        restart: always
        ports:
            - &quot;1200:1200&quot;
        env_file:
            - .env
        environment:
            NODE_ENV: production
            CACHE_TYPE: redis
            REDIS_URL: &quot;redis://redis:6379/&quot;
            PUPPETEER_WS_ENDPOINT: &quot;ws://browserless:3000&quot; # marked
        healthcheck:
            test: [&quot;CMD&quot;, &quot;curl&quot;, &quot;-f&quot;, &quot;http://localhost:1200/healthz&quot;]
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
            test: [&quot;CMD&quot;, &quot;curl&quot;, &quot;-f&quot;, &quot;http://localhost:3000/pressure&quot;] # marked
            interval: 30s # marked
            timeout: 10s # marked
            retries: 3 # marked

    redis:
        image: redis:alpine
        restart: always
        volumes:
            - redis-data:/data
        healthcheck:
            test: [&quot;CMD&quot;, &quot;redis-cli&quot;, &quot;ping&quot;]
            interval: 30s
            timeout: 10s
            retries: 5
            start_period: 5s

volumes:
    redis-data:
```

![](img/a3513cfa225a50f1e5015cffc1764610.png)

+   获取网页版（https://x.com） TWITTER_AUTH_TOKEN

![](img/af753358922180ccf6515c2e56e2d526.png)

```
# 系统配置：https://docs.rsshub.app/zh/deploy/config

# 账户配置：参考对应使用文档提供的参数

# X (Twitter) https://docs.rsshub.app/zh/routes/popular#x-twitter
TWITTER_USERNAME=&lt;用户名&gt;
TWITTER_PASSWORD=&lt;密码&gt;
TWITTER_AUTH_TOKEN=&lt;获取对应平台token&gt;
```

+   启动部署

```
docker-compose up -d
```

+   成功部署

![](img/336c3b4eabba9bd3053ce5be8fc9892c.png)

+   访问：http://localhost:1200

![](img/8ce59228aa8fa4a0905bda6931879da2.png)

#### 更新

+   更新镜像、配置文件

```
docker-compose pull
```

+   重启容器

```
docker-compose down &amp;&amp; docker-compose up -d
```

## 创建工作流

### 添加定时触发 Schedule Trigger 节点

定时自动化执行处理。（目前自动获取前一天发布的信息，可自行调整逻辑以及 2.5.13 对应数据格式化的逻辑）

+   设置时区

![](img/8d1d36e6564359209e39d6ef46f49660.png)

![](img/3954421122b002ad957216232c783373.png)

+   设置触发条件（每日凌晨自动触发）

![](img/744caa89de5b3c7abbdc89d7d5e8de59.png)

![](img/fafeb4f8021d161d5de5cf2feafba52d.png)

### 添加 Edit Fields (Set) 节点

设置变量，统一处理。

![](img/7550051da7fa56388fda7a11760e5ac5.png)

![](img/6f21233b45c795dc12d218d0ed9d4d40.png)

```
// 多维表格
多维表格Token String
&lt;配置多维表格Token&gt;

// 需要监控的账户表
监控账户列表Table String
&lt;配置多维表格数据表Table&gt;

// 收集信息表
X/Twitter Table String
&lt;配置多维表格数据表Table&gt;

// 消息接收ID 参考上述获取流程
消息接收者ID String
&lt;配置获取的接收账户ID&gt;
```

### 添加 Feishu 社区节点

通过 Feishu 社区节点获取对应监控账户信息，社区节点安装参考上述文档。

![](img/14b73c653820d73ae1e61ff22a91a8ca.png)

![](img/568cb9dd4ceef7d4704c33750bce6c73.png)

![](img/70266e6cfefd07fc7d6d1e396ef88093.png)

![](img/2224aa548aaba4681a36f570da9abbda.png)

### 添加 If 节点

判断多维表格是否有需要监控的账户信息。

![](img/d5825488765f81d93cfed1c64c7a4537.png)

![](img/961ae30f58ac29ef06fd7936204b4de4.png)

### 添加 Code 节点

获取到监控账户信息，对数据进行格式化处理，方便后续处理和扩展。

![](img/6aabe76aa5d2904a637d1df17285456b.png)

![](img/0ab500edb46cda0718efbbbb5baabff3.png)

![](img/3acb28d044ff5783ba5063793391db4f.png)

```
// 可以约定好输出输出，然后让 AI 输出代码即可

// 从输入中获取项目列表，并确保关键字段存在。
const items = $input.first().json.data.items.filter(item =&gt;
  item.fields[&#x27;作者&#x27;] &amp;&amp;
  item.fields[&#x27;ID&#x27;] &amp;&amp;
  item.fields[&#x27;平台&#x27;] &amp;&amp;
  item.fields[&#x27;继续监控&#x27;] === &quot;是&quot;
);

// 使用 .reduce() 方法将项目分组到一个新对象中。
// &#x27;acc&#x27; 是累加器（我们的最终对象），&#x27;item&#x27; 是循环中的当前项目。
const groupedByPlatform = items.reduce((acc, item) =&gt; {
  // 获取平台名称用作键（例如：&quot;X（Twitter）&quot;）
  const platformKey = item.fields[&#x27;平台&#x27;];

  // 如果这个平台的键在结果对象中还不存在，
  // 就将其初始化为一个空数组。
  if (!acc[platformKey]) {
    acc[platformKey] = [];
  }

  // 创建格式化后的记录。
  // 注意：我已将 item.fields[&#x27;作者&#x27;][0] 修正为 item.fields[&#x27;作者&#x27;][0].text
  // 以便获取实际的作者名字字符串，这很可能是你需要的。
  const record = {
    author: item.fields[&#x27;作者&#x27;][0].text,
    id: item.fields.ID[0].text,
    category: item.fields[&#x27;类别&#x27;]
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

### 添加 If 节点

判断上一步格式化的数据是否有对应的 X/Twitter 账户信息。

![](img/dbe5849e43146e834bf73998520d1e1e.png)

![](img/6240315755a059e55ed16b7d7e276e11.png)

### 添加 Split Out 节点

对上一个节点返回的数据进行拆分处理，方便后续处理遍历。

![](img/76aeb1ee257d6175acc001a4ecfddb67.png)

![](img/dcab69c4a8fedea6de96169355654e4c.png)

### 添加 Loop Over Items 节点

基于上一步拆分的数据，进行循环处理监控处理逻辑。

![](img/6aea6b6f9439cab34b11d7763985f147.png)

![](img/2539027363844793cff950256c66e669.png)

![](img/ccd61fca611f912f31c71e0031985eb1.png)

### 添加 Wait 节点

添加等待节点，控制数据获取频率。

![](img/ac38b1a9f656d7a659dc4ec449feff2b.png)

![](img/aa29751afc56a57c2e5d8e4b08a6b7ce.png)

### 添加 Switch 节点

处理 Posts 和 Media 类型多路分支数据获取。

![](img/65dd37d5f32713022747c11e86bfa6d3.png)

![](img/64de217077d11d7370a3a2e4fd4f4f23.png)

### 添加 RSS Read 节点

通过本地部署的 RSSHub 服务，配置对应的 RSS 地址，从而获取账户信息。（权限配置参考上述流程）

![](img/abe55cec8e78a0a24388d2694d16f481.png)

```
// RSS 订阅地址

// 访问 docker 主机
http://host.docker.internal:1200

// Media
路由：/twitter/media/:id/:routeParams?
参数：
id：用户id
routeParams：额外参数

// Posts
路由：/twitter/user/:id/:routeParams?
参数：
id：用户id
routeParams：额外参数
```

+   获取账户对应 Posts 数据

![](img/9ed6e1648d31dc5251bf13be5871a959.png)

```
// 表达式

http://host.docker.internal:1200/twitter/user/{{ $json.id }}
```

![](img/a37ff1b4f6cf9da5da1bc149c36ca4be.png)

+   获取账户对应 Media 数据

![](img/179b60a5d7198a526bd11659dd8400f2.png)

```
// 表达式

http://host.docker.internal:1200/twitter/media/{{ $json.id }}
```

![](img/cc1670a58b58da584ad128d1bf86b169.png)

+   异常分支连接到循环开始节点，继续处理下一个循环

![](img/c91ad2b73095502ff0e5ed638ecc0ceb.png)

![](img/dfa49fb240f77025a548297381fdda58.png)

### 添加 Merge 节点

合并上一节点对应两个分支获取到的数据信息，后续节点统一处理。

![](img/b4b14d0215f6b68e207504efac020733.png)

![](img/2264ac15c3784a373cd3eab3ef880be7.png)

### 添加 Code 节点

格式**化上一节点合**并的数据，过滤数据（获取前一天发布的信息）、格式化数据表数据（多维表格批量更新记录）、输出最开始聚合的变量（由于 n8n 中遍历会重新初始化上下文，会导致 Set 节点添加的字段丢失，无法直接通过节点获取，需要通过 Code 节点提供的特殊变量 $input 直接访问节点的原始输出）。

![](img/d7ede7a4bbc6cbd69b45fa93e7e10b8d.png)

![](img/4515f79c691c344dd8023a2103b1358e.png)

![](img/9db242d2c9405d880315fed52bdd5dfa.png)

```
// 可以约定好输出输出，然后让 AI 输出代码即可

// --- 1. 在这里修改天数 ---
// 设置要从几天前开始获取数据（一直获取到当前时刻）
// 例如: 3 代表获取从3天前的此刻，到现在的此刻之间的所有数据
const daysAgo = 1;

// --- 2. 统一在 UTC 时区下，定义时间范围 ---

// 获取当前的 UTC 时间作为筛选的结束点
const endTimeUTC = DateTime.now().setZone(&#x27;utc&#x27;);

// 计算筛选的开始时间点
const startTimeUTC = endTimeUTC.minus({ days: daysAgo });


// --- 3. 获取、筛选并格式化数据 ---
const allItems = $input.all();

const records = allItems
  .filter(item =&gt; {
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
    return itemDate &gt;= startTimeUTC &amp;&amp; itemDate &lt;= endTimeUTC;
  })
  .map(item =&gt; ({
    fields: {
      &quot;作者（author）&quot;: item.json.author,
      &quot;标题（title）&quot;: item.json.title,
      &quot;内容（content）&quot;: item.json.content,
      &quot;内容片段（contentSnippet）&quot;: item.json.contentSnippet,
      &quot;链接（link）&quot;: {
        text: item.json.link,
        link: item.json.link
      },
      &quot;发布时间（pubDate）&quot;: DateTime.fromISO(item.json.isoDate).toMillis()
    }
  }));

// 返回筛选和格式化后的记录
return {
  token: $(&#x27;字段聚合&#x27;).first().json[&quot;多维表格Token&quot;],
  tableId: $(&#x27;字段聚合&#x27;).first().json[&quot;X/Twitter Table&quot;],
  userId: $(&#x27;字段聚合&#x27;).first().json[&quot;消息接收者ID&quot;],
  records: JSON.stringify({
    records
  })
};
```

### 添加 Feishu 社区节点

根据上一点格式化的数据进行数据记录批量更新以及异常信息提醒。

![](img/57b48b016a7a6244c1e953c03c5e5a36.png)

![](img/9fa879f32438d8c4a47200abc8ae0faf.png)

+   批量更新数据记录

![](img/f2f6c329633fcb6f7aac8d661d663d4d.png)

![](img/df11813b1e7eb6bbc3fb035226148761.png)

![](img/a5815760e2e9a932689fc4379de1662c.png)

+   异常信息提醒

通过消息提醒异常处理信息，需要开通对应消息权限，参考上述多维表格使用流程。

![](img/2957aac689f036c0bbfbc07d332e0612.png)

![](img/9a126cf824e2fa5a668c67d9637533a2.png)

![](img/467cc9d13b2e40a5b58558cb1c498526.png)

![](img/028a707ce2882db3e3870b0ad54ab162.png)

### 完成整个工作流的搭建

保存测试无误后激活工作流，开始自动化处理。

![](img/55d1e20244a70a1cf0c2d080ae2633b9.png)

# 扩展延伸

只盯着单一的平台还不够，AI 信息是全网流动的。但是不要慌，目前的工作流可扩展性极强，我们可以继续升级。

+   全网多平台监控（Youtube、TikTok、小红书、公众号、抖音等等）

添加对应分支处理，通过 RSSHub 提供的订阅地址，获取对应信息，然后分类存储到多维表格即可。

+   AI 分析内容（速读摘要、分析技术趋势）

添加大模型，让它帮忙总结和分析，再把结果存回多维表格即可。

# 总结

通过上述案例，我们可以把一个耗费大量精力和时间的体力活，变成一个自动化、智能化的系统。它帮你把时间花在真正有价值的地方——理解信息，而不是搜集信息。

自动化工具真正的价值：它让你在信息爆炸的时代里，拥有自己的“千里眼”和“顺风耳”。

期望能够对你有所帮助！