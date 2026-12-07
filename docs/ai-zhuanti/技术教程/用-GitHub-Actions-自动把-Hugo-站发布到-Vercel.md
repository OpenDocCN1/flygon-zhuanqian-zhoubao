# 用 GitHub Actions 自动把 Hugo 站发布到 Vercel


> 本系列「Hugo 自动化部署实战」的开篇之作。

各位好，我是 XXX。这个系列将一步步拆解，如何借助 GitHub Actions 把 Hugo 静态站点自动发布到各类主流托管平台。  
首篇聚焦 Vercel，手把手教你搭建 GitHub Actions 流水线，完成 Hugo 站点的自动编译与部署。在凭据管理方面，我们会把多平台信息封装进一个 JSON 字符串，统一存进 GitHub Secret，更安全、更易维护。  
后续章节还会讲解 GitHub Pages、Netlify、Cloudflare Pages 以及 Firebase Hosting 的部署方式，建议持续关注。

## 把 Hugo 站上线到 Vercel 的六大环节

整体流程可以概括为以下步骤：

1. 环境准备：账号与工具齐全。  
2. 站点检查：确认 Hugo 项目结构无误。  
3. Vercel 后台：新建项目并导出部署凭据。  
4. GitHub 密钥：JSON 格式安全保存凭据。  
5. 流水线编写：自动化构建与发布逻辑。  
6. 提交验证：触发部署并核对结果。

## 1. 环境准备

动手之前，请先把以下资源就绪：

*   **GitHub 账号与仓库**：Hugo 代码需要托管在 GitHub 上。  
*   **Vercel 账号**：前往 vercel.com 注册，用于承载你的静态站点。  
*   **Node.js 与包管理工具**：Vercel CLI 基于 Node.js，GitHub Actions 环境会调用它完成发布。本地也建议安装 Node.js（nodejs.org），方便执行 CLI 操作。  
*   **本地 Hugo**：安装 Hugo（gohugo.io/installation）便于本地开发与预览。若主题或内容涉及 SASS/SCSS，请务必安装 Hugo 的 extended 版本。

## 2. Hugo 站点确认

本教程默认你已经拥有一个可正常运行的 Hugo 站点。

*   如果是从零开始，执行 `hugo new site <站点名>` 初始化项目。  
*   把主题安装并配置到项目中。  
*   本地执行 `hugo server`，确认站点能顺利编译并预览。

## 3. Vercel 后台配置

需要在 Vercel 上建立一个项目来接收部署，并获取必要的 API 凭据。

### 3.1 建立项目连接

1. 登录你的 Vercel 账号。  
2. 在仪表板点击 "Add New..." → "Project"。  
3. 选择 "Continue with Git Repository"，从列表中挑选存放 Hugo 代码的 GitHub 仓库。  
4. Vercel 可能会自动识别框架并给出默认构建设置，先接受即可。随后我们会**在 Vercel 项目设置里关闭自动构建**，把构建控制权完全交给 GitHub Actions。  
5. 完成项目导入。

### 3.2 提取 API 凭据

这三个凭据是 GitHub Actions 调用 Vercel API 的关键。

**获取 VERCEL_TOKEN（访问令牌）：**

1. 打开 Vercel 控制面板，点击右上角个人头像，进入 "Settings"。  
2. 左侧导航栏选择 "Tokens"。  
3. 点击 "Create" 按钮。  
4. 为令牌命名，例如 `GitHub Actions - Hugo Vercel Deploy`。  
5. 选择令牌作用范围（Scope），通常是个人账户或特定 Vercel 团队。  
6. （可选但推荐）设置过期日期。  
7. 点击 "Create Token"。**关键：生成后立即复制令牌值，它只显示这一次，之后无法再次查看，请妥善保存。**

**获取 VERCEL_ORG_ID 和 VERCEL_PROJECT_ID：**

推荐通过 Vercel CLI 获取特定项目的 orgId 与 projectId，这是最可靠的方式。

1. **安装 Vercel CLI**（如尚未安装）：

   ```
        
        ```

2. **登录 Vercel CLI**：终端执行登录命令，按提示在浏览器完成授权。

   ```
        
        ```

3. **关联本地项目与 Vercel 项目**：在 Hugo 项目根目录执行链接命令。CLI 会引导你确认当前目录、选择 Vercel scope（个人账号或团队）、关联已在 Vercel UI 上创建的 Hugo 项目（或让 CLI 新建一个）。

   ```
        
        ```

4. **读取生成的配置文件**：链接成功后，Vercel CLI 在项目根目录生成 `.vercel/project.json`。打开该文件，大致内容如下：

   ```
        
        ```

   从中复制 `orgId` 作为 `VERCEL_ORG_ID`，`projectId` 作为 `VERCEL_PROJECT_ID`。

### 3.3 让 Vercel 不自行构建

因为构建交给 GitHub Actions，需要告诉 Vercel 不要自己尝试构建。

1. 在 Vercel 控制面板进入该项目。  
2. 点击 "Settings" 标签页，选择 "Build & Development Settings"。  
3. 找到 **"BuildCommand"** 一栏，把内容清空，或填入无害命令，例如 `echo "Site is prebuilt and deployed by GitHub Actions"`。  
4. **"OutputDirectory"** 保持 Hugo 默认的 `public`，或在构建命令清空后此项影响不大。  
5. **"InstallCommand"** 字段也可清空。  
6. 点击底部的 "Save" 按钮。

这样 Vercel 收到 Git 推送后不会自动构建，而是等待 GitHub Action 通过 API 进行发布。

## 4. 将凭据写入 GitHub 密钥

为在 GitHub Actions 中安全使用部署凭据，我们将其存入名为 `DEPLOY_SECRETS_JSON` 的 GitHub Secret。该 Secret 包含一个 JSON 字符串，内部装有所有目标平台（目前仅 Vercel）所需的必要信息。

1. 进入你的 Hugo 项目 GitHub 仓库页面。  
2. 点击仓库顶部的 "Settings" 标签页。  
3. 左侧菜单下滑至 "Security" 部分，点击 "Secrets and variables" → "Actions"。  
4. 在 "Repository secrets" 区域，点击 "New repository secret"。  
5. **新建 Secret：**  
   *   **Name：** `DEPLOY_SECRETS_JSON`  
   *   **Secret (Value)：** 粘贴以下 JSON 结构。**请务必把 `YOUR_...` 占位符替换为步骤 3.2 中获取的实际 Vercel 凭据。** 随后系列教程会继续向此 JSON 对象追加其他平台的凭据。

   ```
        
        ```

   **重要提示：** 确保粘贴的是合法 JSON 格式字符串，可使用在线 JSON 验证工具检查其正确性。

6. 点击 "Add secret"。

## 5. 编写自动化部署脚本

接下来编写一个 GitHub Actions 工作流（YAML 文件），定义自动化构建与发布到 Vercel 的完整流程。

在 Hugo 项目根目录下创建 `.github/workflows/` 文件夹（若不存在）。在该文件夹中新建 YAML 文件，例如 `deploy-hugo-site.yml`（通用文件名，未来可扩展至多平台发布）。

将以下内容粘贴到 `deploy-hugo-site.yml`：

```

```

## 6. 推送代码并确认上线

### 6.1 把流水线文件推送到 GitHub

1. 确保 `.github/workflows/deploy-hugo-site.yml` 已保存在本地 Hugo 项目中。  
2. 将此文件添加到 Git 暂存区，提交它，然后推送到你的 GitHub 仓库的 `main`（或你的主）分支：

   ```
    
    ```

### 6.2 观察 Actions 运行情况

1. 一旦你将更改推送到 GitHub，导航到你的仓库页面。  
2. 点击顶部的 "Actions" 标签页。  
3. 你应该会看到一个名为 "Build Hugo Site & Deploy"（或你在 YAML 文件中定义的 `name`）的工作流实例正在运行或已排队。  
4. 点击该工作流运行实例，你可以查看 `build` job 和 `deploy_vercel` job 的详细日志。  
5. 仔细检查每个步骤的输出，确保没有报告错误。

### 6.3 验证发布结果

1. 当 `deploy_vercel` job 成功完成后，其日志输出通常会包含一个指向你已发布站点的生产环境 URL（例如 `Production: https://your-project-name.vercel.app`）。  
2. 在你的 Web 浏览器中打开这个 URL。  
3. 验证你的 Hugo 站点是否已成功发布并且所有内容均按预期显示。

## 7. 常见问题排查与优化建议

*   **密钥相关问题**  
    若 Vercel CLI 报告 "No existing credentials found" 或认证失败：  
    *   仔细检查 `DEPLOY_SECRETS_JSON` Secret 的内容。确保它是一个有效的 JSON 字符串，并且键名（如 `vercel`、`vercel_token`、`vercel_projectId`、`vercel_orgId`）与你在工作流 `env` 部分中用于 `fromJson()` 解析的路径完全匹配。  
    *   临时调试（谨慎操作！）：你可以在工作流中临时添加一个步骤来打印环境变量的一部分，以验证 Secret 是否被正确解析和设置（例如 `echo "Token prefix: ${VERCEL_TOKEN:0:5}"`）。**重要：调试完成后，务必立即移除这些打印敏感信息的行，并删除包含这些日志的 Actions 运行记录。**

*   **Hugo 编译失败**  
    查看 GitHub Actions 中 `Build Hugo site` 步骤的日志。Hugo 通常会提供关于错误的明确信息，例如模板错误、内容文件问题或配置（`hugo.toml`/`config.toml`）错误。

*   **Vercel 发布失败**  
    查看 `Deploy to Vercel Production` 步骤的日志。Vercel CLI 会报告具体的错误信息。  
    常见的可能原因包括：无效的 Vercel Token，不正确的 Project ID 或 Org ID，或者 Vercel 服务端的临时问题。  
    **再次确认你已在 Vercel 项目设置中正确清空了 "BuildCommand"** ，以防止 Vercel 尝试与 GitHub Actions 同时构建。

*   **构建产物问题**  
    如果 `Download build artifact` 步骤失败，请检查 `build` job 中的 `Upload build artifact` 步骤是否成功完成，并确认 artifact 的 `name`（在 `upload-artifact` 和 `download-artifact` 中）是否完全匹配。  
    确保 `path` 参数在上传和下载时都指向了正确的目录。

*   **版本锁定**  
    为了提高构建的稳定性和可重复性，考虑在工作流文件中为 Actions（如 `actions/checkout@v4`、`peaceiris/actions-hugo@v2`、`actions/setup-node@v4`）和工具（如 Hugo 版本 `hugo-version: '0.123.7'`、Node.js 版本 `node-version: '20.x'`）指定更精确的版本号，而不是总是依赖 `latest` 或大版本号。

*   **安全建议**  
    *   定期审查并按需轮换你的 Vercel Access Token。  
    *   遵循最小权限原则：如果你的 GitHub Actions 工作流只需要读取仓库内容，则在 `permissions` 块中明确指定 `contents: read`。

---

恭喜你完成了本系列教程的第一部分！你现在已经掌握了如何使用 GitHub Actions 和集中的 JSON Secret 将 Hugo 站点发布到 Vercel。

[https://hugo-theme-doc.vercel.app/](https://hugo-theme-doc.vercel.app/)

![image.png](img/83bb2bae5303e6e652831a3c5467c198.png)

接下来的教程，我们将带你了解如何把 Hugo 站点上线到更多平台，像是 GitHub Pages、Firebase Hosting、Cloudflare Pages 和 Netlify。最棒的是，之前搭建好的 `build` 流程和 `DEPLOY_SECRETS_JSON` 结构，大概率可以直接沿用，不用重头再来。