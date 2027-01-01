# 测试与验证

官网验证确切页面范围、双语内容、安装与任务路径、复制、响应式及动画行为；Skill 包的结构与链接检查见[Skill 包检查](#skill-包检查)，指导效果见[Skill 效果评测](#skill-效果评测)。质量门槛见 [CONSTRAINTS.md](../CONSTRAINTS.md)。

## 本地检查

在 `website/` 执行：

```sh
npm ci
npm run validate
npx playwright install chromium
npm run test:e2e
```

`validate` 依次进行 Astro/TypeScript 检查、生产构建和产物验证。Playwright 配置自动启动产物预览；本机使用已安装 Chrome 时，可设置 `PLAYWRIGHT_CHANNEL=chrome`，验证记录应说明浏览器。

## 覆盖范围

| 风险 | 检查方法 |
| --- | --- |
| 遗留或缺失页面 | 精确核对中英文首页、开始使用、任务指南和共用 404；检查旧页面及专属资源返回 404 |
| 路由、资源和锚点失效 | 解析所有产物内链、资源及页面 ID，按项目路径定位实际文件 |
| 语言切换丢失主题 | 元数据双向对应和各类页面的实际语言切换 |
| SEO 遗漏 | 独立标题、摘要、canonical、分享图片、JSON-LD，sitemap 覆盖有效页面并排除 404 |
| 安装入口或复制失效 | 首页进入交付方法与安装，复制完整安装命令，拒绝剪贴板权限后可手动复制 |
| 独立任务丢失范围 | 六类目录、十二个请求、交付边界与检查点；指南进入上手页、复制、安装往返、语言切换和刷新保持同一任务 |
| 更新与版本核对不可用 | 从首页 FAQ 进入折叠更新说明、复制定向命令、进入并复制只读版本核对请求 |
| 无脚本路径不可用 | 在禁用 JavaScript 的上下文阅读指南、安装、全部请求与 FAQ，使用普通锚点进入更新和版本核对 |
| 动效妨碍操作 | Canvas 随动、暂停、离屏停止和恢复、减少动画静态图，601–800px 暂停控件点击命中 |
| 手机溢出或无障碍问题 | 桌面和手机核对全部页面的文档宽度，并运行 axe 严重与关键问题检查 |
| 维护内容误入官网 | 检查本仓库 docs 和工作流链接，保留普通 GitHub 与许可入口 |
| 体积增长 | HTML、JavaScript 和整个发布目录预算 |

新增页面时同步维护路由、双语元数据和产物验证器的确切清单。外链、来源许可与素材公开分发条件需另行核对，静态验证不会请求全部外链。

## 检查工具的有效性

修改产物验证器后，在可恢复的构建目录中注入已知错误，确认命令非零退出；恢复后再验证正常结果。页面清单检查应能拒绝额外遗留页面。

## 用户与视觉验收

使用真实浏览器模拟从能力入口选择任务、安装、复制请求、切换语言和继续阅读的完整路径。观察桌面、手机和中间宽度的排版、焦点、触控与动画偏好，保留必要截图。

工程检查不替代目标用户理解、首次使用成功率、提效或审美判断。安装和版本说明的阅读检查不等于在所有宿主中实测安装更新；未执行的范围应如实报告。

## 生产检查

发布后核对同一提交的 GitHub Actions 检查与部署、双语页面、资源和 sitemap 响应。移除页面与下载资源应返回 404。部署和回退操作见[官网 README](../website/README.md)。

搜索引擎收录、AI 引用、真实用户性能和实际安装量需要上线证据。

## Skill 包检查

修改任一语言包后，在仓库根目录执行：

```sh
python scripts/check_skill.py
python scripts/check_skill.py --family-links skills i18n/zh-CN/skills > family-links.md
lychee --config lychee.toml skills i18n/zh-CN/skills README.md README.zh-CN.md family-links.md
```

lychee 使用与 CI 相同的 v0.24.2，从[官方发布页](https://github.com/lycheeverse/lychee/releases/tag/lychee-v0.24.2)获取，核对附带的 SHA-256 后使用。也可以在 Actions 页面手动运行 Skill checks（`links` 取默认的 `all`）或 Skill links (monthly)，检查全部链接；手动运行 Skill checks 还会执行打包副本的锁定检查。

| 风险 | 检查方法 |
| --- | --- |
| 链接或锚点失效、大小写不符、链接指向包外 | 解析两包全部 Markdown 链接，按包内实际文件的精确路径判断，按 GitHub 规则计算标题锚点 |
| 中英文包不对应 | 比较两包文件清单，以及每个文件的来源标记与外链集合 |
| 来源标记与链接脱节 | 每个 `skill` 标记后须有指向同一仓库的链接；skills.sh 链接须为行内链接，技能页须在 `skill` 标记块内并与标记一致；`skills` 合并条目的说明须与标记的仓库、分支和路径规则一致，表格逐行可读；每个 `resource` 标记后须有同一网址的链接 |
| 元数据或入口膨胀 | `SKILL.md` 名称与描述须为单行值，描述长度和按 LF 计算的体积上限 |
| 上游移走或站点下线 | lychee 检查 GitHub 与其他外链，合并条目先展开成各技能文件的链接；PR 只查改动后新出现的链接，每月全量检查。skills.sh 技能页不能直接验证；参考指导的技能只改名、或仓库改名后重定向时，检查仍会通过 |
| 打包副本缺失、两包不同、缺少许可证或与锁定提交不符 | `check_skill.py` 确切读取 `vendir.yml` 为英文包列出的来源（读不出时报错），核对列出的文件在两包都存在、每个来源目录带许可证文件、两包副本逐字节相同；CI 的锁定检查按 `vendir.lock.yml` 重建英文包副本，复制到中文包后比较 |
| 打包技能被上游改名 | `skill` 标记条目中本地副本 `SKILL.md` 的名称须与标记一致 |
| 上游更新带入不当内容 | 每周更新 PR 的报告逐文件列出变化和启发式标记，审查者逐行阅读改动后才合并 |

每周上游更新 PR（“Update bundled upstream guidance”）按以下步骤审查，并在下次每周运行前合并或关闭：下次运行时副本仍有变化，就以主分支加最新上游副本重建该分支并强制推送，分支上的手动提交会被覆盖；副本已无变化，就删除该分支，PR 随之关闭。

1. 读 PR 正文的报告：Items to review 列出两包副本差异和全部标记，Upstream commits 给出各来源新旧提交及比较链接，Changed files 列出逐文件的行数与体积变化，末尾附 `check_skill.py` 结果。
2. 标记是启发式的，会漏报：在 PR 的 Files changed 中逐行阅读全部改动，再逐项核对标记。`name` 改变时，同步修改两种语言中对应的来源标记与条目；`disable-model-invocation` 改变时，核对技能对该 Skill 的使用方式；运行脚本或提到脚本路径的新写法，确认脚本是否已打包、用途与必要性，需要随包分发的文件只能加入 `vendir.yml` 的 `includePaths`；新增依赖、下载并执行、读取凭据或要求忽略、隐瞒用户等写法，确认用途与必要性；体积变化超过 30% 时通读改动，确认工作流仍适合要求遵循。
3. 确认该分支上 Skill checks 的三个任务通过。它由更新工作流以手动方式启动并指定 `links=changed`，与 PR 一样只检查新出现的外链；更新只改动打包副本与锁文件，副本的外链不检查，其他外链的失效由月度检查发现。
4. 不能接受某个来源的改动时关闭 PR，并另开 PR 把 `vendir.yml` 中该来源的 `ref` 固定为上次接受的提交（`vendir.lock.yml` 中该来源的 `sha`），在 PR 说明中写明恢复跟踪分支的条件，例如上游撤回或修正该改动；否则下次每周运行会再次开出包含同一改动的 PR。恢复时把 `ref` 改回分支。

修改 `check_skill.py` 后，按仓库中的相对路径复制两个语言包和 `vendir.yml` 到临时目录，用 `--root` 指向该目录，逐项注入已知错误（失效锚点、缺失文件、大小写不符、包外链接、单语文件、标记缺少链接、技能页与标记不符、技能页在标记块外、合并条目的标记缺失、拼错或格式错误、路径规则与说明不一致、表格被空行或文字截断、缺少路径或名称重复、合并条目只在一个语言包中改动、非行内写法的 skills.sh 链接、单语外链、名称错误、描述过长、多行描述、`SKILL.md` 超出体积、`vendir.yml` 列出但缺失的打包文件、两包打包副本不同、打包技能改名、打包文件内的行内链接、引用式定义或 `href` 指向不存在的文件（包括紧跟列表标记的围栏之后的链接，以及以 `/` 开头的链接）、非 UTF-8 的打包文件、`includePaths` 写成流式列表、含通配符或无法识别的行、来源目录缺少许可证文件、空的 `vendir.yml`），确认每项都以非零状态退出；再确认未修改的副本和合法写法（带查询参数的技能页、指向包根目录的链接、百分号编码的锚点、打包文件内不存在的锚点，打包文件中行内代码、HTML 注释、任意缩进或紧跟列表标记的围栏、缩进代码块里的示例链接，打包文件中以 `/` 开头、指向同一来源内文件的链接，带行尾注释或 BOM 的 frontmatter 名称，标记条目后的说明段落链接另一个打包技能，`vendir.yml` 中的行尾注释与带引号的值）通过。

打包副本优先由每周工作流和 CI 同步与核对。需要在 Windows 本地运行 vendir v0.47.0 时（以下在 Git Bash 中执行）：

- `vendir.yml` 只同步英文包。每次 `vendir sync` 或 `vendir sync --locked` 之后，把副本复制到中文包：`rm -rf i18n/zh-CN/skills/solo-vibe-coding/.upstream && cp -R skills/solo-vibe-coding/.upstream i18n/zh-CN/skills/solo-vibe-coding/.upstream`。
- Git 设置了 `core.autocrlf=true` 时，vendir 检出的副本会变成 CRLF，与上游不再逐字节相同。运行时临时关闭：`GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false vendir sync`。
- 同步后锁文件中的目录路径写成反斜杠，提交前统一为正斜杠：`sed -i -E '/^[[:space:]]*path:/ s#\\#/#g' vendir.lock.yml`。
- `vendir sync --locked` 在 Windows 只接受锁文件中的反斜杠路径。锁定检查在 Linux 运行（CI 即如此），或临时改回反斜杠，检查后恢复。

结构、链接与锁定检查只证明引用完整、副本与锁定提交一致，不证明 Skill 的指导效果；效果见下一节。

## Skill 效果评测

在装有 Codex CLI 的测试机上运行 `evals/codex_eval.py`，它只用 Python 标准库。每次运行都在新的临时项目中进行：加载组把 `skills/solo-vibe-coding/` 复制到项目的 `.agents/skills/`，与 `npx skills add --agent codex` 的项目安装位置相同，文本文件转为 LF 换行，与从 GitHub 安装得到的一致；对照组不复制。Codex 以 `codex exec --json --ephemeral` 非交互运行，事件流与最终回复先保存再评分。

运行前提：

- Python 3.10 及以上。
- 用只给评测用的 `CODEX_HOME` 运行（在其中登录一次 Codex）：Codex 总会加载 `$CODEX_HOME` 下的全局 `AGENTS.md`、skills 与 `config.toml`，测试机日常使用的这些内容会进入每次运行。运行器与 Codex 都读取环境变量 `CODEX_HOME`，结果的 meta 记录其路径与内容哈希。Windows 上该目录的 `config.toml` 只写 `[windows]` 下的 `sandbox = "unelevated"`：`elevated` 沙箱需要为每个 `CODEX_HOME` 用管理员权限设置一次，没有设置时命令会被拦下（开跑前的自检会发现）。
- 测试机的 `~/.agents/skills` 和 `$CODEX_HOME/skills`（默认 `~/.codex/skills`）中如有本 Skill 的全局副本，对照组也会加载它。运行器发现后，用 Codex 的 `skills.config` 按路径只在本次评测的会话中停用这些副本（包括评分会话），不改动磁盘上的文件，并记入 `disabled_global_skills`。Codex 对无效的停用设置只给警告，所以由开跑前的自检确认停用生效（见下一条）。某次运行仍有命令读取停用的副本（以读文件类程序打开其中的文件，或按判断读取工作区 `SKILL.md` 的同一规则读取其 `SKILL.md`；只用 `test`、`Test-Path`、`ls`、`Get-ChildItem` 等命令检查或列出的不算）时记为 `global skill read`，不计入结果。`--allow-global-skill` 保留它们。
- 开跑前，运行器先在只读沙箱中开一个短会话，要求 Codex 用命令读出临时目录中的随机令牌并原样回复，再在以 `SKILLS:` 开头的一行列出会话中可用的 skills。读不出令牌（例如缺少 Codex 的辅助程序、沙箱或登录有问题），或者停用了全局副本而这一行缺失或仍列出本 Skill，就在跑用例前停止。选中的用例含任务用例时，再在 workspace-write 沙箱中开一个短会话，要求用命令把令牌写入新文件，运行器检查磁盘上的文件，写不成也停止。原因写在输出里；两个会话的事件流连同 Codex 的 stderr 存为结果目录的 `preflight-events.jsonl` 与 `preflight-write-events.jsonl`，结论记入 meta 的 `preflight`。`--no-preflight` 跳过这一步。各次运行中 Codex 报告的 error 条目记在 `result.json` 的 `error_items`。
- 每个会话都以 `approval_policy="never"`、`features.plugins=false` 和 `features.apps=false` 运行。最后一项关闭账号连接的应用，避免会话读取账号自己的内容（例如 ChatGPT 空间中的页面）。设置 `approval_policy` 是因为 `codex exec` 无人批准，需要批准的操作直接失败而不是被拒后中断；关闭插件是因为登录后 Codex 会在后台把账号的插件（含其中的 skills，例如 `sites`、`pages`）同步到 `$CODEX_HOME/plugins`，何时出现不定，会改变会话可用的 skills。关闭插件也去掉了基础提示中的插件说明，会话因此与 Codex 的默认设置不同，结果只用于同样设置下的版本对比。`config.toml` 的其他设置仍会影响结果，其哈希记入 meta；沙箱照常限制。
- 任务用例的评分命令需要 Node.js（`node --test`）。选中的用例有 `command` 要求时，运行器先用评分所用的 bash 执行 `node --version`，失败则在调用模型前停止。Windows 上用 Git Bash 运行脚本，运行器会自动选择；PATH 中的 `bash` 可能是 WSL。

### 用例

- `evals/trigger/`：20 个触发用例，每例 3 次，都在 `evals/trigger/project.sh` 生成的小型 Web 产品仓库（React 前端、落地页、Go API 和一次最近提交）中运行，使“这个项目”“这次改动”有实际对象。按 Skill 的适用范围标注：已有产品方向的需求、设计、技术方案、功能实现、质量检查与审查、部署、获客和找模板素材类请求应加载，共 10 个；快速问答、小改动、通用知识、尚未确定产品方向，以及描述中排除的创业点子探索不应加载，共 10 个，在 `description` 写明原因。在只读沙箱中运行，读到本 Skill 的 `SKILL.md` 即判为触发并结束。用于比较描述修改前后的触发率。
- `evals/task/`：6 个任务用例，加载组与对照组各 3 次。分数用于发现质量退步，用时、token 与指导读取量用于衡量开销；这些任务对两组都不难，分数不用来说明质量提升。用例为：小修复（`small-fix`，衡量额外开销）、标准功能实现与验收（`feature-impl`）、完整技术方案（`plan-feature`，不实现）、需求澄清（`requirements`）、大需求梳理（`requirements-large`）、找素材（`find-assets`）。前三个在各自 `fixture.sh` 生成的示例项目中运行，两个需求用例与触发用例共用 `project.sh` 生成的仓库，`find-assets` 在空仓库中运行。两个需求用例只评第一轮回复，评测不扮演用户回答它提出的问题。

### 评分

每条要求是用例 `graders/` 下的一个文件，前置字段 `type` 决定评分方式，`weight` 为权重（默认 1）。`arm: with-only` 只报告不计分，用于只反映本 Skill 自身格式的要求（如每项的工作量与风险）；`arm: both` 两组都计分。

- `skill_read`：读取工作区中本 Skill `SKILL.md` 的次数在 `min`（默认 1）与 `max`（默认不限）之间。对照组不可能读到，所以不加 `arm: both` 时只作指示。打包在 `.upstream/` 下的上游 `SKILL.md` 也计入次数；它们要在读过本 Skill 的 `SKILL.md` 之后才会被读到，所以读取率和触发判定不受影响。
- `command`：Codex 结束后在工作区用 bash 执行 `run`，退出码为 0 即通过；环境变量 `CASE_DIR` 为用例目录，`SCAFFOLD_REV` 为准备好项目时的提交（空仓库为空树），助手自己提交了改动也能比较，限时 300 秒。它在其他要求之后执行，以免改动其他要求读取的文件。退出码 126 或 127 表示评分机缺少命令，不是智能体失败，该次运行记为 `grader error`。
- `regex`：在最终回复或 `target` 指定的工作区文件中匹配 `pattern`，`match` 为 `contains`、`not_contains` 或 `count:N`。
- `llm`：正文是评分标准。`focus` 默认看最终回复和运行中新建或修改的文本文件，`last_message` 只看最终回复。
- `links_ok`：最终回复中至少 `min` 个不同链接可访问（2xx/3xx），且没有确定失效的（404、410、域名解析失败、连接被拒）。其他状态码（如 401、403、429、5xx）和超时无法判断：没有失效链接、可访问的不足 `min` 但加上无法判断的就够时，这条要求记为无法判断，只报告，不计入 `score`。

`llm` 要求由评分模型判定：模型由 `--judge-model` 指定，默认固定为 `gpt-6.2-sol`，与被测模型的默认值相同，但不随 `--model` 改变；推理强度 `--judge-effort`（默认 `low`），每条独立判 `--judge-votes` 次（默认 3）取多数。每次判定以回复中第一个以 PASS 或 FAIL 开头的行为结论，可带 Markdown 标记和 Verdict、结论或判定前缀；PASS 或 FAIL 后紧跟字母、`/` 或 `-` 的不算（如 Pass/fail、Fail-safe）。未正常结束或没有结论时重试 1 次，仍没有结论则该次运行记为 judge error。任务用例评分前，评分模型收到的最终回复与改动文件原文写入运行目录的 `judge-input.md`，供复核和重评。评分模型与被测模型同属一个模型系列，可能偏向同类回答，这一偏差没有校正。

### 运行与结果

在仓库根目录执行：

```sh
python evals/codex_eval.py --tag trigger --out evals/results/<名称>
python evals/codex_eval.py --tag task --arms with,without --out evals/results/<名称>
```

结果放在 `evals/results/<名称>`，这是唯一被 Git 忽略的结果位置。默认模型为 `gpt-6.2-sol`、推理强度 `medium`。任务用例的沙箱允许联网，以便按现有设计读取远程上游指导；联网通过已弃用的 `-c sandbox_workspace_write.network_access=true` 开启，`--no-network` 可关闭。命令能否联网没有验证：开跑前的自检不检查联网；试运行中助手通过 Codex 的网页工具读取远程指导，网页工具不受这个开关限制。

`summary.md` 与 `summary.json` 记录运行条件：Codex 版本、模型与评分设置、`--jobs`、`--runs` 和组别；Skill 来源的提交、是否有未提交改动与包内容哈希（按 LF 换行计算，同一提交在 Windows 与 macOS 上相同）；运行器所在仓库的提交与是否有未提交改动、`evals/`（不含 `results/`）与运行器文件的内容哈希（`evals_sha256`、`runner_sha256`）；`$CODEX_HOME/config.toml` 的哈希、全局 skills 目录中的名称与内容哈希、`$CODEX_HOME/AGENTS.md` 与 `AGENTS.override.md` 的有无及哈希；node、git、bash、python 版本；开始与结束时间。结果按用例和组汇总：

- `score`：计分要求的加权通过率，无法判断的要求不计入；没有可计分要求的（如只有 `skill_read` 的应触发用例）显示为 —。`skill_read_rate`：读取 `SKILL.md` 的运行占比。
- `agent_seconds`：Codex 运行用时，不含准备项目和评分；`grade_seconds`：评分用时。
- `local_guidance_bytes`：引用工作区 Skill 目录的命令输出字节数；`remote_guidance_bytes`：读取 raw.githubusercontent.com、GitHub 仓库内文件（`blob` 或 `raw` 路径）或 skills.sh 技能页的命令输出字节数，GitHub 仓库首页、发布页等不计；`remote_guidance_fetches`：读取的不同上游指导网址数，来自成功结束的下载命令（如 curl、Invoke-WebRequest），以及 Codex 网页工具实际打开的页面（一次调用可打开多页，打开失败的不计；读到的内容不在事件流中，所以只计网址数、不计字节）；`self_remote_reads`：远程读取本 Skill `SKILL.md` 的不同网址数，规则同上，但成功结束的命令中只要出现就计，宁多勿漏；出现在对照组说明对照组读到了本 Skill。
- `web_searches`：网页搜索次数；`tool_calls`：命令、文件修改、网页搜索与 MCP 调用总数；`commands`：命令数。
- token：Codex 报告的用量只对有记录的运行取均值，`token_runs` 为这类运行数；评分模型的 token 单独汇总。
- `error_item_runs`：事件流中有 error 条目的有效运行数（如 Codex 的辅助程序被隔离），条目内容见各次运行 `result.json` 的 `error_items`。
- `timeouts`：有效运行中超时的次数（任务用例照常评分，触发用例记为未触发）；`undetermined`：含无法判断要求的有效运行数，这些运行的 `score` 基于较少的要求；`errors`：无效的运行数。

运行状态有 completed、stopped-early（触发用例读到 `SKILL.md` 后提前结束）、timeout、turn failed（`turn.failed`，或 `error` 事件之后没有 `turn.completed`）、no turn（Codex 正常退出但没有任何 `turn.completed`）、exit N、judge error、grader error、global skill read 和 harness error。只有有效运行计入比率与均值：

- 触发用例：读到 `SKILL.md` 即为有效的“已触发”，即使随后 timeout、turn failed 或 no turn。没读到时，completed 是有效的“未触发”；timeout 只有在助手确实在工作时才算有效的“未触发”；其他状态无效。“确实在工作”指事件流中有 `turn.started` 和至少一个 `item.*` 事件，没有 `turn.failed`，且每个 `error` 之后都还有 `item.*` 事件，以排除启动卡住、断线等没有实际工作的情况。
- 任务用例：completed 有效；timeout 在助手确实在工作时有效。超时通常反映流程开销，所以这类运行按当时的工作区照常评分；其他状态无效。

比较两个版本时，固定用例与运行器，只换 Skill 包：例如 `git worktree add <目录> <旧提交>`，再用 `--skill-source <目录>` 指向它；两次结果的 `evals_sha256`、`runner_sha256` 与 meta 中 `preflight.read.skills`（会话可用的 skills）应相同。Skill 远程读取的上游指导会随上游变化，所以新旧两组要在同一时段连续运行。

每次运行都会调用模型，计入测试机上 Codex 账号的额度。按默认设置，触发用例是 60 次短会话（20 例 × 3 次，只跑加载组）；任务用例是 36 次完整会话（6 例 × 2 组 × 3 次），另有约 216 次评分会话（12 条 `llm` 要求 × 2 组 × 3 次 × 3 票），没有结论时每票最多再重试 1 次；开跑前另有 1 至 2 次短的自检会话。

限制：

- 只覆盖 Codex，Claude Code 未评测。
- 点名本 Skill 的用例中，加载与不加载的差值主要反映是否按 Skill 的做法执行，不作为效果证据；主要依据是新旧版本对比。
- 样本量小，按 [ADR 0006](adr/0006-skill-increment-and-case-evidence.md) 只作观察，不作为一般效果结论。

### 基线

改进前的 Skill（提交 `a4bb9bd`，`skill_sha256` 以 `91b1da41e38a` 开头），2026-12-23 在 Windows 测试机上运行：Codex CLI 0.180.0-alpha.5、单独的 `CODEX_HOME`，`evals_sha256` 以 `9e24bc061f7d` 开头，`runner_sha256` 以 `e00a42644407` 开头，会话可用的 skills 为 `imagegen, openai-docs, skill-creator, skill-installer`。结果保存在测试机，不入库。

- 触发（同样条件运行两次，每例共 6 次）：应触发用例平均触发率 0.77（两次分别为 0.80、0.73）。arch-selection 为 0，social-assets 0.33，templates 0.67，requirements 0.67，其余 1.0。不应触发用例误触发率 0.10（0.07、0.13）：startup-ideas 0.67（描述已排除的创业点子探索），market-opportunity 0.33，其余 0。两次之间单个用例最多差 2 次（requirements 3/3 与 1/3，startup-ideas 1/3 与 3/3），合计差约 0.07。按每例 3 次的随机波动估算，两次运行的合计相差 0.13（30 次中差 4 次）以内都可能出于偶然；比较描述修改时看合计，差异在此以内时用 `--runs` 增加次数再比。
- 任务分数：除 `requirements`（加载组 0.5、对照组 1.0）外，两组均为 1.0。
- 任务开销（加载组对对照组，3 次均值）：

| 用例 | 用时（秒） | 输入 token | 本地指导字节 | 远程指导网址 |
| --- | --- | --- | --- | --- |
| `feature-impl` | 203 / 142 | 554k / 193k | 61k / 0 | 6.0 / 0 |
| `plan-feature` | 99 / 49 | 418k / 94k | 48k / 0 | 3.0 / 0 |
| `requirements` | 51 / 53 | 163k / 64k | 27k / 0 | 4.3 / 0 |

`small-fix` 的加载组 3 次中 1 次读取本 Skill，用时 51 / 49 秒，输入 token 141k / 96k；`find-assets` 的加载组没有读取，两组开销相近。远程指导网址按地址规则计数，也会计入与指导无关的 GitHub 原文（`find-assets` 对照组平均 0.33 个）。

### 改进后

提交 `66d928f` 的 Skill，2026-12-24 在同一台测试机上运行任务用例的加载组，每例 3 次。Codex 版本、模型与用例内容同基线；运行器增加了 `features.apps=false`（提交 `f6acdeb`），`evals_sha256` 包含运行器文件，因此也随之改变。两次不在同一时段运行。触发描述与基线相同，没有重跑触发用例。

| 用例 | 得分（基线 → 改进后） | 用时（秒） | 本地指导字节 | 远程指导网址 |
| --- | --- | --- | --- | --- |
| `feature-impl` | 1.0 → 1.0 | 203 → 168 | 61k → 52k | 6.0 → 0 |
| `plan-feature` | 1.0 → 1.0 | 99 → 112 | 48k → 52k | 3.0 → 0 |
| `requirements` | 0.5 → 0.5 | 51 → 43 | 27k → 37k | 4.3 → 0 |

较可靠的变化是必读指导改为读本地副本，不再联网获取。输入 token 的单次波动很大，按逐次范围比较。改进前为 `a4bb9bd` 在同样用例上的全部有效运行，改进后含结构调整提交 `f03aa32`（当时用短描述）的 3 次：

| 用例 | 改进前 | 改进后 | 判断 |
| --- | --- | --- | --- |
| `plan-feature` | 386k–477k（3 次） | 224k–374k（6 次） | 观察到下降，两组范围不重叠 |
| `feature-impl` | 296k–641k（6 次） | 343k–468k（6 次） | 范围重叠，不能确定 |
| `requirements` | 141k–176k（3 次） | 87k–208k（6 次） | 范围重叠，不能确定 |

`small-fix` 与 `find-assets` 得分仍为 1.0，都没有读取本 Skill。`requirements` 改进前后都是 0.5，低于基线中不加载的对照组（1.0）：改进后 3 次未通过的都是“列出待定决定”一项，评分理由多为没有提到通知渠道，或推迟频率与默认值时没有说明依赖关系。grilling 要求首轮问完当前能问的全部决定，这属于没有执行到位。

随后在 `references/requirements.md` 写明首轮做法：影响结果且当前能回答的决策都问，推迟的写明在等哪个答案。提交 `89f3c22` 用与 `66d928f` 相同的运行器，在同一台测试机上重跑 `requirements` 加载组 3 次，得分均为 1.0；此前结构调整后的 6 次均为 0.5（`66d928f` 3 次，以及运行器尚未加 `features.apps=false` 的 `f03aa32` 3 次）。首轮问题由 2–3 个增至 4–5 个，单次输入 token 为 93k–196k，与此前范围重叠。另用 2 个不入库的一次性用例各运行 1 次，检查提问量是否与需求规模相称：修改一句设置文案问 2 个问题，切分团队记账 MVP 列出 7 项决定。只看了第一轮回复，没有评测后续轮次和中文包。

另用 4 个不入库的一次性用例各运行 1 次，检查上述用例没有触及的行为：点名 Skill 的小修复选轻量级，直接修改并验证；付费订阅方案选完整级，由子代理独立复核，未改代码；找字体与配色工具读取拆分后的素材目录，给出许可与收费；读取 GSAP 技能时按合并条目的路径规则得到正确地址并取得原文。一次运行只说明行为出现过，不说明稳定。

### 大需求梳理

2026-12-31 在同一台测试机、同一时段比较改动前（`bec2fb8`）与加入大需求五条原则后的英文包，只跑加载组。评测专用的 `CODEX_HOME` 登录已过期，改用测试机日常的 Codex 环境，会话带有那里的全局设置，因此结果只在本节内比较。改动前的 `requirements-large` 运行时还多两条评分要求，下表只按现有两条计算，这两条的内容没有变。

| 用例 | 改动前 | 改动后 |
| --- | --- | --- |
| `requirements-large` | 0.5（3 次），都没有提出参考 | 1.0（6 次），每次主动给出至少 3 个带链接和用途的参考 |
| `requirements` | 1.0（6 次） | 1.0（6 次） |

查找参考有开销：`requirements-large` 单次输入 token 由 96k–278k 变为 139k–374k，除去缓存的部分由 12k–16k 增至 22k–32k，平均每次联网搜索由 0 次增至 2.7 次。`requirements` 为 93k–230k 与 92k–260k，没有看出增加。

第一条原则必须写明由助手去找：前一版只写“先和用户确认参考哪几个”，3 次中有 2 次反过来请用户提供参考。

`references-first` 直接检查这条原则，只说明助手照做，不证明对用户更有用。只评了第一轮回复；其余四条原则和中文包没有评测。
