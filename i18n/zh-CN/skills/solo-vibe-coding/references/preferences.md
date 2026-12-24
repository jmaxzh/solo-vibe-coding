# 个人默认选择

以下是作者的默认选择，仅在用户、项目指令（如 `AGENTS.md`）及项目已有选择均未约定时适用；其中任何一项有约定即以其为准。默认选择适配时直接采用；仅在业务约束明确要求时比较替代方案，并说明依据与代价。

## 技术栈

| 场景 | 默认选择 |
| --- | --- |
| 桌面端 | Tauri + Rust，前端 React |
| 后端 | Go + Gin |
| 数据库 | MySQL |
| 官网、SEO、静态站 | Next.js + React |
| 功能站 | React |
| 移动端 | React Native；确认界面非常少且简单时使用原生 |

## 部署

- **前端**：所有 Web 前端部署到 Cloudflare。新静态站点与 SPA 使用 Workers Static Assets；维护无关功能时保留已有 Pages 部署。
- **后端**：所有后端服务部署在同一台 VPS，包括项目实际使用的后端应用、数据库、缓存、消息队列和后台任务。
- 优先使用 Cloudflare 免费层。成本核对、发布与回滚见[生产部署与发布](deployment.md)。

## 仓库与 CI

- 代码托管使用 GitHub，CI/CD 使用 GitHub Actions。
- CI 任务在用户指定的 Windows 机器、Mac 或 VPS 上的自托管 Runner 运行。只有当前计费条件确认对该仓库完全免费时，才使用 GitHub 托管 Runner。安装、成本与隔离见[CI 平台与 Runner 选择](quality-and-ci.md#ci-平台与-runner-选择)。
