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

英文包 `skills/solo-vibe-coding/` 与中文包 `i18n/zh-CN/skills/solo-vibe-coding/` 在仓库根目录执行下列命令。两包的隐藏目录 `.upstream/` 存放必读上游指导的原文副本：`vendir.yml` 只为英文包定义来源与包含的文件，各来源的提交由 `vendir.lock.yml` 锁定；每次同步后，中文包的 `.upstream/` 替换为英文包副本的复制。

| 命令 | 依据与判定 |
| --- | --- |
| `python scripts/check_skill.py` | 两包 `SKILL.md` 的名称为 `solo-vibe-coding`；名称与描述须为单行值（普通或带引号），描述不超过规范上限 1024 字符；`SKILL.md` 不超过 8 KiB；包内链接与锚点有效、大小写与实际文件一致且不指向包外；每个 `skill` 与 `resource` 来源标记带有对应链接；skills.sh 链接须写成 Markdown 行内链接，其中的技能页只能出现在 `skill` 标记块内，并与该标记的仓库和名称一致；同一仓库的多个技能可合成一条，写成 `<!-- skills: 所有者/仓库@分支 dir=路径规则 -->`，路径规则含一个 `{name}` 或 `{path}` 并以 `/SKILL.md` 结尾，表格前的说明须写出仓库链接、分支与同一路径规则，表格至少列出两个技能、名称不重复，表格各行须连续且以 `|` 开头，使用 `{path}` 时第二列以行内代码给出路径，正文出现这种路径规则而上方没有标记时报错；两包文件清单、来源标记、合并条目展开后的文件与外链一致。`.upstream/` 下的副本按第三方原文处理：去掉围栏代码块（任意缩进，含紧跟列表标记的围栏）、缩进代码块、行内代码与 HTML 注释后，提取行内链接、引用式链接定义和 `href` 属性，只检查其相对链接指向包内存在的文件（以 `/` 开头的从来源目录 `.upstream/<来源>/` 解析），不检查锚点、来源标记与体积；副本中的 Markdown 文件须为 UTF-8（可带 BOM），否则报 `not UTF-8`；两包副本按 LF 换行比较须逐字节相同。`skill` 标记下一行条目中第一个指向打包 `SKILL.md` 的链接即条目的本地副本，该文件 frontmatter 的名称（去掉未加引号的行尾注释）须与标记一致。`vendir.yml` 须有英文包目录 `skills/solo-vibe-coding/.upstream` 并列出来源；每个来源的 `includePaths` 须是块式列表中的确切路径，写成流式列表、含通配符、含无法识别的行或没有条目时报 “cannot read includePaths”；列出的文件须在两包中存在；每个来源目录的顶层须至少有一个文件名以 `LICENSE`、`LICENCE`、`COPYING` 或 `NOTICE` 开头（不区分大小写）的文件。vendir 默认（`legalPaths`）会复制来源仓库根目录的 `LICENSE`、`LICENCE`、`NOTICE` 与 `COPYRIGHT` 类文件（可带 `.md`、`.txt`、`.rst`），`COPYING` 须在 `includePaths` 中列出。任一错误以非零状态退出；单个参考文件超过 25 KiB 只提示。体积按 LF 换行计算，Windows 与 CI 结果一致。 |
| `python scripts/check_skill.py --family-links skills i18n/zh-CN/skills > family-links.md` | 把合并条目展开成各技能文件的链接，供下一条命令检查；路径不存在或表格读不出时以非零状态退出；`family-links.md` 不入库。 |
| `lychee --config lychee.toml skills i18n/zh-CN/skills README.md README.zh-CN.md family-links.md` | 只检查 http/https 外链，返回 2xx 才算可访问，限流返回的 429 也算失败；本机地址视为示例，不检查；`.upstream/` 下的副本不检查：lychee 默认跳过以点开头的目录，副本的链接归上游维护，变化由每周更新报告审查。使用与 CI 相同的 lychee v0.24.2。 |

8 KiB 是结构调整时为 `SKILL.md` 定下的体积目标。lychee 无法检查的 Pexels、Webflow、shadcnblocks、Unsplash、Lapa Ninja、recent.design、Flowbite、Coolors、Page Flows、Uppbeat、Behance、Meta 广告资料库，以及 Pixabay 与 Product Hunt 的首页（返回 403、HTTP/2 错误、持续 429、从 GitHub 运行环境访问时返回反机器人页面或间歇返回 403，或对 lychee 间歇返回 500 而普通请求正常）不在自动检查内。

skills.sh 对不存在的技能页也返回 200，lychee 无法发现其失效；上述规则只保证技能页与标记一致。标记对应的 GitHub 链接按仓库归属检查：技能文件被移走时 GitHub 链接失效，lychee 会发现，此时须同时更新标记与技能页；技能只改名而文件路径不变，或仓库改名后旧地址重定向，检查都会通过，需要在上游更新时核对；打包的必读技能改名由 `check_skill.py` 发现。

三个工作流使用 `ubuntu-latest`，Actions 以完整 SHA 固定：

- `.github/workflows/skill-checks.yml` 在每个 PR、主分支推送和手动运行时执行上述检查及打包副本的锁定检查，lychee 从官方发布包安装并核对 SHA-256。PR 与主分支推送只检查新出现的链接：对每个改动的 Markdown 文件，分别完整解析改动前后的内容（含合并条目展开的链接），取改动后才有的链接；新增了 lychee 无法解析的链接时，与全量检查一样判为失败。手动运行的输入 `links` 默认为 `all`，检查全部链接；设为 `changed` 时同样只检查新出现的链接，以当前分支与默认分支的分叉点（`git merge-base`）为改动前的版本。修改 `lychee.toml`、`scripts/check_skill.py` 或任一链接检查工作流时，检查全部链接。锁定检查（Bundled upstream lock）在 `vendir.yml`、`vendir.lock.yml`、该工作流或任一包的打包副本有改动时，以及手动运行时执行：用 carvel-dev/setup-action 安装 vendir v0.47.0，运行 `vendir sync --locked` 按锁定提交重建英文包副本并复制到中文包，结果与仓库中的副本不同即失败；需要获取各来源的完整历史，超时为 20 分钟。同一 PR 的新提交会取消该 PR 较早的运行，其他运行各自独立，不会互相取消或替换。仓库把它设为必需检查后，PR 上的失败才会阻止合并；是否已设置以仓库实际设置为准。
- `.github/workflows/skill-links-monthly.yml` 在每月 1 日和手动运行时检查全部链接。定时运行未成功（失败、取消或超时）时，自动新建或更新标题为 “Monthly skill link check failed” 的 issue；只有该任务获得 issue 写入权限。公开仓库连续 60 天无活动时 GitHub 会停用这个定时工作流，需要在 Actions 页面重新启用；它与 PR 检查分开，停用不影响 PR 与推送检查。
- `.github/workflows/upstream-update.yml` 在每周一 03:30 UTC 和手动运行时执行，只在默认分支运行（定时运行总在默认分支，从其他分支手动运行时跳过）。它执行 `vendir sync`，把英文包副本更新到 `vendir.yml` 所指分支的最新提交，每个来源只获取一次，再复制到中文包。副本有变化时，用 `scripts/upstream_report.py` 生成逐文件报告并附上 `check_skill.py` 的结果，经 peter-evans/create-pull-request 在 `upstream/auto-update` 分支新建或更新标题为 “Update bundled upstream guidance” 的 PR，再用 `gh workflow run` 在该分支启动 Skill checks（以 `GITHUB_TOKEN` 创建的 PR 不触发 pull_request 运行），并指定 `links=changed`，与 PR 一样只检查新出现的链接。副本没有变化时还原 `vendir.lock.yml`，只有锁定提交变化不开 PR；上次运行的 PR 仍开着时，create-pull-request 按 `delete-branch: true` 删除该分支，PR 随之关闭。报告中的标记是启发式的，只供审查、不阻断，审查者仍须阅读 PR 中每一行改动：行数与体积变化、frontmatter 中 `name` 或 `disable-model-invocation` 的变化、新增脚本或依赖、体积变化超过 30%，新增行中运行脚本或提到脚本路径的写法（并标出不在打包副本中的相对路径）、下载并执行、凭据文件与密钥变量名、要求忽略用户指令或对用户隐瞒等可疑写法，以及锁定提交的变化与比较链接。来自上游的字符串（frontmatter 值、提交标题、改动行）都以行内代码显示，`check_skill.py` 的输出放在比其中任何反引号串都长的代码围栏内。阻断规则仍由该分支上的 Skill checks 执行，针对副本的是 `check_skill.py` 错误与锁定检查；能否阻止合并同样以仓库是否设为必需检查为准。工作流依赖仓库设置 “Allow GitHub Actions to create and approve pull requests”，所有者已开启；运行失败不开 issue，在 Actions 页面查看。定时运行同样受 60 天无活动停用规则影响。
