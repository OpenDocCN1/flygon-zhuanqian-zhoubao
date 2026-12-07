# 腾讯云跑 n8n，这套流程最省心







想把 n8n 放在腾讯云上？我的建议很直接：轻量应用服务器配上 Docker，跑生产够用，价格也划算，从开机到能用花不了多少时间。具体怎么走，看下面。

* * *

### ✅ 一、先把机器买回来

*   1.

    配置怎么挑

*   机型：轻量应用服务器

*   系统盘镜像：Ubuntu 22.04，Docker 26 已经预装好

*   规格：2 核 4G，年付 188 元起

*   带宽：最低 5Mbps

*   机房：挑离自己最近的那个

*   1.


*   2.

    打开腾讯云官网，找到「轻量应用服务器」入口

*   3.


* * *

### ✅ 二、连上你的服务器

方式一：用 OrcaTerm（更省事）

*   控制台里点「登录」，终端类型选「OrcaTerm」，直接在网页里敲命令

方式二：走 SSH

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

### ✅ 三、用 Docker 把 n8n 装起来

第一步，把镜像拉下来（版本挑最新的就行）

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

> 下载龟速的话，换成国内的镜像源会舒服很多：

> 

> 进阿里云容器镜像服务：  

> [https://cr.console.aliyun.com](https://cr.console.aliyun.com)，登录后在左侧找到「镜像加速器」，把给你的专属地址抄下来，改掉 docker 的配置文件，再重启 docker 服务就生效了。

> 

>   

第二步，让容器跑起来

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

> **⚠️ 命令里的 `你的服务器IP` 别照抄，换成真实的公网 IP。** \*

### ✅ 四、放行端口（安全组/防火墙）

*   1.

    回到腾讯云控制台，进入「轻量应用服务器」

*   2.

    选中实例，点「更多」→「管理」→「防火墙」

*   3.

    新增一条规则：

    *   协议选 TCP

    *   端口填 5678

    *   来源写 0.0.0.0/0，也可以只允许特定 IP

    *   备注写清是 n8n 的管理端口

* * *

### ✅ 五、打开页面，完成初始化

*   1.

    浏览器地址栏输入 http://你的服务器IP:5678

*   2.

    第一次进来会让你建管理员：

    *   填邮箱和密码（8 位以上，要带数字和大写字母）

    *   点「Next」，搞定

### ✅ 六、想更正规一点（可选）：套上域名和 HTTPS

1.解析域名

在域名商后台加一条 A 记录：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

2.把 Nginx 和 Certbot 装上

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

3.写反向代理配置  

> **要改的文件是 `/etc/nginx/sites-available/n8n`**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

让配置生效：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

4.签一张证书

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**走完这几步，`https://n8n.你的域名.com` 就能加密访问了。**  

### **✅ 七、备份和日常维护**

*   数据存在这个目录：`/var/lib/docker/volumes/n8n_data`

*   记得按时备份它

*   定时任务或者腾讯云快照，挑一个用

*   想更稳妥，把 Basic Auth 或 OAuth 打开（做法参考 n8n 官方文档）

### **✅总结**

整个流程可以压成六句话：

① 买一台轻量服务器，系统选 Ubuntu，Docker 已就绪  

② 用 OrcaTerm 或 SSH 登进去  

③ 拉镜像、起容器  

④ 5678 端口放出来  

⑤ 浏览器访问，建好账号  

⑥ 想要域名和 HTTPS 就补上这一步  

想省事的话，还有一键脚本（域名和 HTTPS 都包含在内）可用：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

> 补充一句：腾讯云现在已经能用应用模板直接创建 n8n，走模板这条路部署起来更快，踩坑也少，值得先试一次（见下图）。

![image.png](img/56e0bfdb30fc1f22b6745ba6fdb1eb3a.png)  

* * *