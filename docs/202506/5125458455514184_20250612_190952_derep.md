# Hugo 上线 Netlify：GitHub Actions 全自动流水线搭建







想让 Hugo 博客每次 push 后自己打包并送到 Netlify？这篇手把手带你把 GitHub Actions 调通。做法上我们走一条更省心的路线：把 Netlify 的部署凭据塞进一个 JSON 格式的 GitHub Secret 里统一管理，既集中又不容易泄露。

## 概述：Hugo 到 Netlify 的自动化部署流程

整体拆成五步走：

*   1.

    **备料**: 账户和本地工具先备齐。

*   2.

    **Netlify 侧准备**: 建好承载站点，并把 API 凭据取到手。

*   3.

    **GitHub Secrets 落库**: 令牌与站点 ID 放进加密变量里。

*   4.

    **编写工作流**: 用 YAML 把打包、上传、发布的动作串起来。

*   5.

    **跑一遍并核对**: 推代码触发流程，再检查线上结果。

## 1\. 前置准备

动手前请确认下面几样东西到位：

*   **GitHub 账号与代码仓库**: Hugo 项目的源码要放在 GitHub 上。

*   **Netlify 账号**: 静态站点的落脚处 ([netlify.com](https://www.netlify.com/))。

*   **Node.js 与 npm/yarn**: GitHub Actions 里要调用的 Netlify CLI 本质是个 Node 包，本机也建议装一份 Node ([nodejs.org](https://nodejs.org/))。

*   **Hugo 本地环境**: 日常开发、打包、预览都离不开它 ([gohugo.io/installation](https://gohugo.io/installation/))。主题或内容里用到 SASS/SCSS 的话，记得挑 **extended** 版本。

## 2\. Netlify 平台配置

交给 Actions 干活之前，Netlify 这边还有几件事要办。

### 2.1. 在 Netlify 创建站点

*   1.

    **登进后台**: 打开 [app.netlify.com](https://app.netlify.com/)。

*   2.

    **靠导入仓库来建站点**:

    *   在团队面板里点 "Add new site"，再选 "Import an existing project"。

    *   Git 提供方挑 "GitHub"。

    *   给 Netlify 授权访问 GitHub，并在列表里选中你的 Hugo 仓库。

*   3.

    **构建设置先随便填（后面会交出去）**:

    *   Netlify 一般会自动识别项目类型。

    *   "Build command" 和 "Publish directory" 可以先沿用它的猜测（比如 `hugo` 和 `public`），也可以空着。

    *   点 "Deploy site"，让它跑一次初始部署也无妨。

*   4.

    **最关键的一步：关掉 Netlify 自带的自动构建**: 既然打包发布都归 GitHub Actions 管，就得拦住 Netlify 在每次 push 时自己动手。

    *   打开刚建好的站点。

    *   找到 "Site configuration"（有的界面叫 "Site settings"）里的 "Build & deploy"。

    *   在 "Continuous Deployment" 下的 "Builds" 区块点 "Edit settings"，把选项切成 **"Stop builds"**。

    *   保存。这样后续只有我们写的工作流能触发发布。

### 2.2. 获取 Netlify API 凭据

要让 Actions 替你往 Netlify 推东西，得准备两样凭据：

*   **A. Netlify 个人访问令牌 (Personal Access Token - PAT)**:

    *   1.

        在 Netlify 界面右上角点开头像，选 "User settings"。

    *   2.

        左侧菜单里进 "Applications"。

    *   3.

        往下翻到 "Personal access tokens"，点 "New access token"。

    *   4.

        起个一眼能认出来的名字，比如 `GitHub Actions Hugo Deployer`。

    *   5.

        点 "Generate token"。

    *   6.

        **生成后立刻复制。这串字符只露一次面，存好，第 3 步要用。**

*   **B. Netlify 站点 ID (API ID)**:  

    它用来指明到底发布到哪一个站点。

    *   1.

        进入你在 Netlify 上的目标 Hugo 站点。

    *   2.

        打开 "Site configuration"（或 "Site settings"）。

    *   3.

        在 "Site details"（也可能是 "General" 下的 "Site details"）里找到 **"API ID"** 并复制。

## 3\. GitHub Secrets 配置

拿到的凭据统一收进一个叫 `DEPLOY_SECRETS_JSON` 的 Secret 里。日后要接 Vercel 之类的新平台，也往同一个 JSON 里加字段就行。

*   1.

    打开 Hugo 项目在 GitHub 上的仓库页。

*   2.

    依次点 "Settings" → "Secrets and variables" → "Actions"。

*   3.

    **新建或改写 `DEPLOY_SECRETS_JSON`**:

    *   已经存在（比如之前配过 Vercel）就点 "Update"。

    *   还没有就点 "New repository secret"。

*   4.

    **填内容**:

    *   **Name:** `DEPLOY_SECRETS_JSON`

    *   **Value:** 把下面的 JSON 骨架贴进去或做增量修改，所有 `YOUR_...` 都换成 2.2 里取到的真实值。已有别的平台配置就原样保留，再补一段 `netlify`。

        textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

        ```
        
        ```

        **整段必须是一个能被解析的合法 JSON 字符串。**

*   5.

    点 "Save secret"（更新场景则是 "Update secret"）。

## 4\. 创建 GitHub Actions 工作流

下面动手写（或补写）`.github/workflows/deploy-hugo-site.yml`，把编译 Hugo 和推送 Netlify 这两件事都装进去。

**`.github/workflows/deploy-hugo-site.yml` 内容示例：**

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

**工作流关键部分解释:**

*   **`build` Job**:

    *   拉代码、装 Hugo，跑 `hugo --minify` 完成打包。

    *   把产物目录 `public/` 作为名为 `hugo-build-output` 的 artifact 传上去。

*   **`deploy_netlify` Job**:

    *   `needs: build`: 前面那个 job 成功了才轮到它。

    *   `env`: 靠 `fromJson()` 从 `DEPLOY_SECRETS_JSON` 里挑出 `auth_token` 和 `site_id`，分别塞进 `NETLIFY_AUTH_TOKEN` 与 `NETLIFY_SITE_ID`。Netlify CLI 会自己认这两个变量。

    *   `Download build artifact`: 把 `hugo-build-output` 取回到 `./deploy_dir`。

    *   `Setup Node.js` 与 `Install Netlify CLI`: 把 CLI 的运行环境搭好。

    *   `Deploy to Netlify`: 执行 `netlify deploy`。

        *   `--dir=./deploy_dir`: 指定发布 `./deploy_dir` 里的内容。

        *   `--prod`: 声明这是一次正式发布，主域名随之更新。

        *   `--message "..."`: 可选参数，在 Netlify 的发布记录里留一条备注，这里附带触发本次构建的 commit SHA，回溯问题很方便。

## 5\. 执行与验证

### 5.1. 提交工作流文件

*   1.

    在本地仓库里保存对 `.github/workflows/deploy-hugo-site.yml` 的改动。

*   2.

    提交，然后推到 GitHub 的 `main`（或你的主干分支）：

    textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

    ```
    
    ```

### 5.2. 监控 GitHub Actions

*   1.

    推完代码，切到仓库的 "Actions" 页面。

*   2.

    名为 "Build Hugo Site & Deploy" 的流程应该已经跑起来了。

*   3.

    点进这次运行，翻 `build` 与 `deploy_netlify` 两个 job 的日志，确认 `deploy_netlify` 里每一步都绿灯。

### 5.3. 验证 Netlify 部署

*   1.

    `deploy_netlify` 结束后，日志末尾一般会甩出一个线上地址（形如 `Live URL: https://your-site-name.netlify.app`）。

*   2.

    Netlify 后台里显示的生产域名同样可以打开。

*   3.

    用浏览器访问该地址，看看页面、样式、功能是否都正常。

*   4.

    站点下的 "Deploys" 区块能翻到历次发布记录和对应日志。

## 6\. 故障排除与最佳实践 (Netlify 相关)

*(下面几条按常见坑和实际项目情况增补)*

*   **鉴权失败**: 回头核对 `NETLIFY_AUTH_TOKEN`、`NETLIFY_SITE_ID` 的值对不对，以及在 `DEPLOY_SECRETS_JSON` 里的层级路径有没有写错。

*   **目录指错**: `netlify deploy --dir` 指的必须是含 `index.html` 及全部静态资源的那一层。

*   **构建设置**: 再确认一次 Netlify 站点已经处于 "Stop builds" 状态。

*   **Netlify 专属文件**: 用了 `_redirects`、`_headers` 或 `netlify.toml`（Functions、Build Plugins 等场景）的话，它们得出现在 Hugo 产物目录的最外层，也就是最终被打包上传并发布的那一层。

* * *

到这里，你的工作流已经能兼顾「Hugo 打包 + Netlify 发布」，凭据也集中在一处收着，安全性有保障。