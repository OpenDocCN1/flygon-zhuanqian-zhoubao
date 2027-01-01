# 2核2G服务器如何运行 Multica+飞书+OpenCode：内存优化实战

最近一直在搭建个人AI员工工作台：用阿里云一台 **2核2G（实际可用1.8GiB）** 小服务器，自托管了 **Multica**（包含Postgres、前端、后端）+ **飞书机器人** + **OpenCode** + **赚钱 CLI**。

刚部署好没多久，正聊着，服务器突然断联。登录机器查 `dmesg`，发现掉进经典陷阱——**OOM（内存溢出）**，内核直接强杀了 `opencode` 进程。

排查后问题很明显：

- 整机物理内存仅 **1.8GiB**；
- `multica-postgres-1` 单独占用 **345.5MiB**，里面还有十多个空闲 `idle` 连接；
- `multica-frontend-1` 占用 200MiB、`multica-backend-1` 占用 45MiB；
- 系统虽然配了 **4GiB Swap**，但 `vm.swappiness = 0`，内核拒绝把空闲内存交换出去；
- `opencode` 处理复杂任务时峰值高达 **1GiB**，直接顶爆整机内存。

我习惯做工程研发15年，不急着加钱升配，先把现有资源榨干。修改了 **3个配置**，节省了 **270MiB+ 常驻内存**，目前运行稳定。分享给同样在用低配服务器跑 AI 员工的朋友：

## 第一步：调整 Swap 换出策略（`vm.swappiness`）

小内存机器配了 Swap 却把 `swappiness` 设为 `0`，等于白配置。将其调整为 `60`，让长期空闲的后台页面平滑换出，给活跃的 AI 进程留出物理内存缓冲：

```bash
# 修改 /etc/sysctl.conf
vm.swappiness = 60

# 立即生效
sysctl -w vm.swappiness=60
```

## 第二步：降低 PostgreSQL 内存参数

Docker 中 `pgvector/pg17` 默认 `shared_buffers=128MB`、`max_connections=100`，对个人自托管来说严重过剩。

在 `docker-compose.selfhost.yml` 的 `postgres` 服务下添加启动参数：

```yaml
  postgres:
    image: pgvector/pgvector:pg17
    command:
      - "postgres"
      - "-c"
      - "shared_buffers=64MB"
      - "-c"
      - "max_connections=30"
      - "-c"
      - "work_mem=2MB"
      - "-c"
      - "maintenance_work_mem=32MB"
      - "-c"
      - "effective_cache_size=128MB"
```

## 第三步：收紧后端数据库连接池

光改数据库还不够，后端默认会保留大量空闲连接。在 `.env` 里收紧连接池和搜索内存上限：

```env
DATABASE_MAX_CONNS=10
DATABASE_MIN_CONNS=2
DATABASE_SEARCH_WORK_MEM_MB=16
```

然后重建容器使其生效：

```bash
docker compose -f docker-compose.selfhost.yml up -d postgres backend
```

## 调优前后数据对比

| 指标                      | 调优前         | 调优后             | 变化           |
| :----------------------- | :-----------: | :---------------: | :------------: |
| `multica-postgres-1` 内存 | `345.5 MiB` | **`42.07 MiB`** | **-303 MiB** |
| `multica-backend-1` 内存  | `45.46 MiB` | **`19.6 MiB`**  | **-26 MiB**  |
| 整机已用内存                  | `1.2 GiB`   | **`971 MiB`**   | 明显下降         |
| 整机可用内存                  | `622 MiB`   | **`899 MiB`**   | **+277 MiB** |

**小提醒**：这套参数专门针对 2C2G 个人/小团队自托管，日常使用几乎无感知；如果以后并发提高或升级到 4G+ 内存，删除这几行恢复默认即可。

同样在折腾 Multica、OpenCode 或低配服务器自托管 AI 员工的朋友，欢迎评论区交流踩坑经验！

#AI风向标# #AI工具# #赚钱说说#
