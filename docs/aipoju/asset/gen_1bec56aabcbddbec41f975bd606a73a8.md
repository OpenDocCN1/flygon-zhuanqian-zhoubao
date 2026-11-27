# 手把手搞定：用 GitHub Actions 把 Hugo 站部署到 Vercel

> 作者：Sol  
> 这是“Hugo 自动化部署实战”系列的第一篇。

各位好，我是 Sol。这个系列会一步步拆解，怎么用 GitHub Actions 把 Hugo 静态站自动发布到各类主流托管平台。本期先从 Vercel 开始，重点聊一件事：怎样把部署凭据打包成一个 JSON 字符串，安全地存在 GitHub 密钥里，再由 Actions 自动完成构建与上线。接下来的篇章还会覆盖 GitHub Pages、Netlify、Cloudflare Pages 和 Firebase Hosting，敬请期待。

## 1. 入门前你需要准备什么

动手之前，请先确认以下条件都已就绪：

- **GitHub 账号和仓库**：你的 Hugo 项目代码要托管在 GitHub 上。
- **Vercel 账号**：前往 vercel.com 注册，用来托管你的静态站点。
- **Node.js 与 npm/yarn**：Vercel CLI 是 Node.js 包，GitHub Actions 环境会用它来执行部署。本地也装一下 Node.js（nodejs.org），方便做一些 CLI 操作。
- **Hugo（本地安装）**：本地装好 Hugo（gohugo.io/installation），以便开发和预览。如果你的主题或内容涉及 SASS/SCSS，请务必安装 Hugo 的 **extended** 版本。

## 2. 让你的 Hugo 项目跑起来

本教程默认你手头已经有一个可正常运行的 Hugo 站点。

- 若是从零开始，可以使用 `hugo new site <站点名称>` 初始化项目。
- 把主题安装并正确配置。
- 在本地执行 `hugo server`，确认站点能顺利构建并预览。

## 3. 在 Vercel 后台初始化项目

我们需要在 Vercel 上建好一个项目来接收部署，并把 API 相关的凭据拿到手。

### 3.1 创建或关联 Vercel 项目

1. 登录 Vercel 账号。
2. 点击仪表板上的 "Add New..." → "Project"。
3. 选择 "Continue with Git Repository"，然后从列表中挑选你的 Hugo 项目所在的 GitHub 仓库。
4. Vercel 可能会自动识别框架并给出默认构建配置，先接受即可，但要记得到项目设置里把它的**自动构建关掉**，把控制权完全交给 GitHub Actions。
5. 完成项目的导入。

### 3.2 获取 VERCEL_TOKEN、VERCEL_ORG_ID 和 VERCEL_PROJECT_ID

这三个凭据是 GitHub Actions 以编程方式与 Vercel API 交互的关键。

**获取 VERCEL Token：**

1. 在 Vercel Dashboard，点击右上角头像，选择 "Settings"。
2. 左侧导航栏选 "Tokens"。
3. 点击 "Create" 按钮。
4. 给 Token 起个描述性名称，例如 `GitHub Actions - Hugo Vercel Deploy`。
5. 选择 Token 的作用范围（Scope），通常是个人账号或你想部署到的特定 Vercel 团队。
6. （可选但推荐）设置一个过期日期。
7. 点击 "Create Token"。**关键提示：生成后立即复制 Token 值，它只显示这一次，之后就再也看不到了，请妥善保存，留作后用。**

**获取 VERCEL_ORG_ID 和 VERCEL_PROJECT_ID：**

推荐使用 Vercel CLI，这是拿到特定项目关联的 orgId 和 projectId 最可靠的方法。

1. **安装 Vercel CLI**（如果尚未安装）：

   [PRE0]

2. **登录 Vercel CLI**：在终端运行登录命令，并按提示在浏览器中完成授权。

   [PRE1]

3. **链接本地项目到 Vercel 项目**：在你的 Hugo 项目根目录下运行链接命令。CLI 会引导你确认当前目录、选择 Vercel scope（个人账号或团队）、关联你在 Vercel UI 上为该 Hugo 项目创建的现有项目（或让 CLI 新建一个）。

   [PRE2]

4. **查看生成的配置**：链接成功后，Vercel CLI 会在项目根目录下创建 `.vercel/project.json` 文件。打开它，内容大致如下：

   [PRE3]

   从中复制 `orgId`（作为 `VERCEL_ORG_ID`）和 `projectId`（作为 `VERCEL_PROJECT_ID`）的值。

### 3.3 配置 Vercel 项目，跳过其自身构建

因为我们将用 GitHub Actions 来构建 Hugo 站点，需要告诉 Vercel 不要自己尝试构建。

1. 在 Vercel Dashboard 进入你为本站点设置的 Vercel Project。
2. 点击 "Settings" 标签页，选择 "Build & Development Settings"。
3. 找到 **"BuildCommand"** 字段，将其**清空**，或设为一个无害的命令，例如 `echo "Site is prebuilt and deployed by GitHub Actions"`。
4. **"OutputDirectory"** 字段保持 Hugo 默认的 `public` 即可，或者构建命令已清空时此项影响不大。
5. **"InstallCommand"** 字段也可以清空。
6. 点击页面底部的 "Save" 按钮。

这样 Vercel 收到 Git 推送时就不会自动构建，而是等待 GitHub Action 通过 API 进行部署。

## 4. 把凭据安全存进 GitHub

为了在 GitHub Actions 中安全使用部署凭据，我们将它们存入一个名为 `DEPLOY_SECRETS_JSON` 的 GitHub Secret。这个 Secret 会包含一个 JSON 字符串，里面装有所有目标平台（目前是 Vercel）所需的必要信息。

1. 导航到你的 Hugo 项目 GitHub 仓库页面。
2. 点击仓库顶部的 "Settings" 标签页。
3. 左侧菜单向下滚动到 "Security" 部分，点击 "Secrets and variables" → "Actions"。
4. 在 "Repository secrets" 部分，点击 "New repository secret" 按钮。
5. **创建 Secret：**
   - **Name**：`DEPLOY_SECRETS_JSON`
   - **Secret (Value)**：粘贴以下 JSON 结构。**务必将 `YOUR_...` 占位符替换为步骤 3.2 中获取到的实际 Vercel 凭据。** 随着系列教程推进，我们会向这个 JSON 对象追加其他平台的凭据。

   [PRE4]

   **重要提示：** 确保粘贴的是有效的 JSON 格式字符串，可以用在线 JSON 验证工具检查正确性。

6. 点击 "Add secret"。

## 5. 编写 GitHub Actions 自动化脚本

现在来写一个 GitHub Actions 工作流（YAML 文件），定义自动化构建和部署到 Vercel 的完整流程。

在你的 Hugo 项目根目录下，创建 `.github/workflows/` 文件夹（如果不存在）。在此文件夹中新建一个 YAML 文件，例如 `deploy-hugo-site.yml`（一个通用的文件名，因为未来可能扩展到多个平台部署）。

将以下内容粘贴到 `deploy-hugo-site.yml` 文件中：

[PRE5]

## 6. 推送代码、跑通流程、确认上线

### 6.1 提交工作流文件到 GitHub

1. 确保新创建的 `.github/workflows/deploy-hugo-site.yml` 已保存在本地 Hugo 项目中。
2. 把文件加入 Git 暂存区，提交，然后推送到 GitHub 仓库的 `main`（或主）分支：

   [PRE6]

### 6.2 监控 Actions 运行

1. 推送更改后，进入 GitHub 仓库页面。
2. 点击顶部的 "Actions" 标签页。
3. 你应该会看到一个名为 "Build Hugo Site & Deploy"（或你在 YAML 中定义的 `name`）的工作流实例正在运行或已排队。
4. 点击该工作流运行记录，查看 `build` job 和 `deploy_vercel` job 的详细日志。
5. 仔细检查每个步骤的输出，确保没有报错。

### 6.3 验证部署

1. 当 `deploy_vercel` job 成功完成后，日志输出通常会包含一个指向已部署站点的生产环境 URL（例如 `Production: https://your-project-name.vercel.app`）。
2. 在浏览器中打开这个 URL。
3. 验证 Hugo 站点是否已成功部署，所有内容是否按预期显示。

## 7. 出问题怎么办？以及一些建议

- **Secrets 问题**  
  如果 Vercel CLI 报告 "No existing credentials found" 或认证失败：  
  - 仔细检查 `DEPLOY_SECRETS_JSON` Secret 的内容，确保它是有效的 JSON 字符串，且键名（如 `vercel`、`vercel_token`、`vercel_projectId`、`vercel_orgId`）与工作流 `env` 部分中 `fromJson()` 解析的路径完全匹配。  
  - 临时调试（谨慎操作）：可在工作流中临时加一步打印部分环境变量，验证 Secret 是否被正确解析（例如 `echo "Token prefix: ${VERCEL_TOKEN:0:5}"`）。**调试完成后，务必立即移除打印敏感信息的行，并删除包含这些日志的 Actions 运行记录。**

- **Hugo 构建失败**  
  查看 GitHub Actions 中 `Build Hugo site` 步骤的日志。Hugo 通常会给出明确错误信息，例如模板错误、内容文件问题或配置（`hugo.toml`/`config.toml`）错误。

- **Vercel 部署失败**  
  查看 `Deploy to Vercel Production` 步骤的日志。Vercel CLI 会报告具体错误。常见原因包括：无效的 Vercel Token、不正确的 Project ID 或 Org ID、Vercel 服务端临时问题。**再次确认你已在 Vercel 项目设置中正确清空了 "BuildCommand"**，防止 Vercel 与 GitHub Actions 同时构建。

- **Artifact 问题**  
  如果 `Download build artifact` 步骤失败，检查 `build` job 中的 `Upload build artifact` 步骤是否成功，并确认 artifact 的 `name`（在 `upload-artifact` 和 `download-artifact` 中）完全匹配。同时确保 `path` 参数在上传和下载时都指向了正确的目录。

- **版本固定**  
  为了提高构建稳定性和可重复性，建议在工作流文件中为 Actions（如 `actions/checkout@v4`、`peaceiris/actions-hugo@v2`、`actions/setup-node@v4`）和工具（如 Hugo 版本 `hugo-version: '0.123.7'`、Node.js 版本 `node-version: '20.x'`）指定更精确的版本号，而不是总依赖 `latest` 或大版本号。

- **安全性**  
  - 定期审查并按需轮换 Vercel Access Token。  
  - 遵循最小权限原则：如果工作流只需要读取仓库内容，在 `permissions` 块中明确指定 `contents: read`。

---

恭喜！你已经完成本系列教程的第一部分，掌握了如何使用 GitHub Actions 和统一的 JSON 密钥，将 Hugo 站点部署到 Vercel。

[https://hugo-theme-doc.vercel.app/](https://hugo-theme-doc.vercel.app/)

[PRE7]