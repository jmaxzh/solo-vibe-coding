# 质量标准

本文件定义 `website/` 与两个 Skill 包的工程验收标准。官网标准见前四节，Skill 包检查见[最后一节](#skill-包检查)；Skill 内容的写法继续遵循仓库及对应语言目录的指令。

## 必须通过的检查

在 `website/` 执行 `npm ci` 后：

| 命令 | 依据与阻断条件 |
| --- | --- |
| `npm run check` | Astro 与 TypeScript 严格检查；错误阻断交付。 |
| `npm run build` | 生成完整静态站；构建错误阻断发布。 |
| `npm run verify` | 检查产物中的内链、锚点、项目路径、双语对应、标题摘要、canonical、分享图片、结构化数据、sitemap、维护入口混入与体积；任一失败阻断发布。 |
| `npm run test:e2e` | Chromium 中检查安装与任务路径、交付方法、更新与版本核对、语言切换、复制、移动端、关闭 JavaScript 后的正文、动画控制、移除地址的 404，以及 axe 严重或关键无障碍问题；失败阻断发布。 |

`npm run validate` 依次执行前三项。浏览器验证使用 Playwright；首次在本地安装匹配浏览器：`npx playwright install chromium`。CI 使用 `npx playwright install --with-deps chromium`。

## 产物与内容标准

- 正文预渲染为 HTML，任务指南、完整需求和安装命令在禁用 JavaScript 时仍可阅读。
- 英文和中文页面覆盖相同任务、边界与安装方式；每个内容页面具有对应语言页面；当前公开页面为中英文首页、开始使用、任务指南及共用 404，共七个 HTML。
- 内部网址包含 `/solo-vibe-coding/`；404 页面不进入 sitemap。
- 每个页面恰有一个主标题，具有独立标题、摘要和自身 canonical；hreflang 双向对应。
- 项目能力、依赖、许可证与仓库内容一致；任务需求说明预期交付，不冒充实际执行结果。
- 页面不发布未验证的用户数量、评价、增长或提效数据；指令事实不作为效果证明，研究档案不是构建或运行输入。
- 官网用户阅读路径不链接本仓库的维护知识库、ADR、工作流或研究档案；通过仓库维护入口继续保留追溯材料。
- 单个 HTML 文件不超过 100 KiB；构建后的 JavaScript 总计不超过 60 KiB；整个发布目录不超过 5 MiB。阈值用于保持内容站轻量，实际判定源于 `website/scripts/verify-build.mjs`。

## 自动化范围

公开仓库使用标准 `ubuntu-latest` runner，PR 和主分支运行相同检查。只有受信任的主分支更新或手动主分支执行可以发布；部署 job 才获得 Pages 写入和 OIDC 权限。发布目录为 `website/dist/`。

工作流检查与仓库分支保护是不同配置。是否设置必需检查，以 GitHub 仓库实际设置为准，不由工作流文件推断。

## 人工与上线验证

发布前检查桌面、手机、键盘焦点与减少动态效果；自动化无障碍检查只覆盖可检测问题。发布后核对实际 Pages 网址、语言页面、资源与 sitemap 的 HTTP 状态。

搜索引擎收录、排名、AI 引用、真实用户性能和实际安装量需要上线数据；本地检查不替代这些结果。验证方法见 [测试与发布](docs/testing.md)，重大决策见 [决策索引](docs/decisions.md)。

## Skill 包检查

英文包 `skills/solo-vibe-coding/` 与中文包 `i18n/zh-CN/skills/solo-vibe-coding/` 在仓库根目录执行：

| 命令 | 依据与判定 |
| --- | --- |
| `python scripts/check_skill.py` | 两包 `SKILL.md` 的名称为 `solo-vibe-coding`；名称与描述须为单行值（普通或带引号），描述不超过规范上限 1024 字符；`SKILL.md` 不超过 12 KiB；包内链接与锚点有效、大小写与实际文件一致且不指向包外；每个 `skill` 与 `resource` 来源标记带有对应链接；skills.sh 链接须写成 Markdown 行内链接，其中的技能页只能出现在 `skill` 标记块内，并与该标记的仓库和名称一致；两包文件清单、来源标记与外链一致。任一错误以非零状态退出；单个参考文件超过 25 KiB 只提示。体积按 LF 换行计算，Windows 与 CI 结果一致。 |
| `lychee --config lychee.toml skills i18n/zh-CN/skills README.md README.zh-CN.md` | 只检查 http/https 外链，返回 2xx 才算可访问，限流返回的 429 也算失败；本机地址视为示例，不检查。使用与 CI 相同的 lychee v0.24.2。 |

12 KiB 为当前英文 `SKILL.md`（约 10.3 KiB）留出增长余量，结构精简后收紧。lychee 无法检查的 Pexels、Webflow、shadcnblocks、Unsplash、Lapa Ninja 与 recent.design（返回 403、HTTP/2 错误、持续 429、从 GitHub 运行环境访问时返回反机器人页面，或对 lychee 间歇返回 500 而普通请求正常）不在自动检查内。

skills.sh 对不存在的技能页也返回 200，lychee 无法发现其失效；上述规则只保证技能页与标记一致。标记对应的 GitHub 链接按仓库归属检查：技能文件被移走时 GitHub 链接失效，lychee 会发现，此时须同时更新标记与技能页；技能只改名而文件路径不变，或仓库改名后旧地址重定向，检查都会通过，需要在上游更新时核对。

两个工作流使用 `ubuntu-latest`，Actions 以完整 SHA 固定：

- `.github/workflows/skill-checks.yml` 在每个 PR、主分支推送和手动运行时执行上述两项，lychee 从官方发布包安装并核对 SHA-256。PR 与主分支推送只检查新出现的链接：对每个改动的 Markdown 文件，分别完整解析改动前后的内容，取改动后才有的链接；新增了 lychee 无法解析的链接时，与全量检查一样判为失败；修改 `lychee.toml` 或任一链接检查工作流时，以及手动运行时，检查全部链接。同一 PR 的新提交会取消该 PR 较早的运行，其他运行各自独立，不会互相取消或替换。仓库把它设为必需检查后，PR 上的失败才会阻止合并；是否已设置以仓库实际设置为准。
- `.github/workflows/skill-links-monthly.yml` 在每月 1 日和手动运行时检查全部链接。定时运行未成功（失败、取消或超时）时，自动新建或更新标题为 “Monthly skill link check failed” 的 issue；只有该任务获得 issue 写入权限。公开仓库连续 60 天无活动时 GitHub 会停用这个定时工作流，需要在 Actions 页面重新启用；它与 PR 检查分开，停用不影响 PR 与推送检查。
