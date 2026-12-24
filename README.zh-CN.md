# Solo Vibe Coding

**给你的 Agent，一套做产品的专业方法。**

[English](README.md)

为目标明确、希望借助 AI 独立做出产品的人提供的单一 Agent Skill。在现有编程助手中加入可复用的工作方法：按任务选择专业指导，复用合适的已有实现，建立适当的工程检查，并保留后续修改需要的项目约定。你可以确认重要选择，无须先掌握每个技术环节。

按六个任务入口选择指导：需求澄清、视觉与交互、项目初始化、技术方案实施与验收、生产部署与发布、获客与转化。架构、技术选型、排障、评审和测试等专业指导继续由技术交付入口按需调用。

工程项目优先确定质量指标并建立自动检查，共用项目知识库规范。各范畴可以独立进入，不探索创业方向。

## 安装

使用支持 [Agent Skills](https://agentskills.io/specification) 的编程助手。必读的上游指导随技能包分发，其余上游原文在选用时远程读取，因此助手需要能够读取本地文件和获取远程文本。浏览器、渲染器、CLI、账号及 API 凭据按所选任务需要提供。

安装 Node.js 22.20+ 与 npm 后，在产品项目中执行：

```sh
npx skills add jmaxzh/solo-vibe-coding --skill solo-vibe-coding
```

按提示选择编程助手，默认安装到当前项目；添加 `-g` 可跨项目使用。支持的来源与选项见 [Skills CLI 安装参考](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)。

从本地仓库安装：

```sh
npx skills add /path/to/solo-vibe-coding --skill solo-vibe-coding
```

手动安装时，下载或克隆仓库，将完整的 `skills/solo-vibe-coding/` 目录复制到助手规定的技能位置，保留参考文件、隐藏目录 `.upstream/` 中打包的上游指导、元数据与许可证。重载技能的方式按宿主说明执行。

### 让原则在每个任务中生效

小任务可能不会加载 Skill。把五条工作原则（例如按实际结果汇报、先复用已有成果）写进项目的 `AGENTS.md`，这些任务也会遵循。可以把这段话发给助手：

```text
把已安装的 solo-vibe-coding 技能中 references/principles.md 的区块连同标记原样复制到
项目根目录的 AGENTS.md。保留已有内容；已有旧版区块时替换它，不要再加一份。写入前先给我看改动。
```

Codex 会读取 `AGENTS.md`。Claude Code 2.1.277 及以后版本在工作目录及其上级目录都没有 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md` 时[也会读取](https://code.claude.com/docs/en/memory#agents-md)（用户级的 `~/.claude/CLAUDE.md` 不算）；否则在与 `AGENTS.md` 同级的 `CLAUDE.md` 中加一行 `@AGENTS.md`，没有就新建。没有这个区块时，Skill 从自带文件读取原则，并在每个会话中提议一次加入。

## 使用

通过编程助手支持的界面选择技能。支持 `$技能名` 显式调用的宿主可使用以下示例：

```text
使用 $solo-vibe-coding，把这条反馈整理成范围明确的功能规格：
用户希望在设置页调整通知频率。沿用项目已有规范。
```

```text
使用 $solo-vibe-coding，评审这次变更的精简空间、过度设计，
以及项目规则与代码风格的遵守情况，并报告发现。
```

```text
使用 $solo-vibe-coding，改善落地页的价值表达与视觉设计。
沿用已有品牌和技术栈。
```

```text
使用 $solo-vibe-coding，制作工具的功能页，完善表单、结果展示与状态反馈，
结合适合的图片和动效，沿用已有技术栈。
```

```text
使用 $solo-vibe-coding，制作带粒子背景和滚动叙事的静态作品展示页。
```

```text
使用 $solo-vibe-coding，根据真实产品画面制作公众号封面、小红书图卡与竖屏短视频，
保持统一视觉风格，按各平台调整构图与节奏，交付素材与可编辑源文件。
```

[技能入口](skills/solo-vibe-coding/SKILL.md) 提供六个任务入口，按需调用专业指导、六份现成参考与素材目录和技术、质量两类专项参考，并共用指导读取与项目知识库规范。工作流要求遵循的上游技能以未修改的副本放在技能包的隐藏目录 `.upstream/` 中；其他选中的上游技能及必要引用由助手按需从来源读取。两者都无须另行安装。副本放在以点开头的目录中，跳过点目录或不扫描嵌套技能目录的宿主因此不会把它们注册为独立技能：已实测 Codex 0.180 与 Claude Code 2.1.312，并从源码核实 Gemini CLI、VS Code Copilot 1.151.1 及 OpenCode 2.1 及以后版本；据源码，Grok Build 与 OpenCode 2.0 及更早版本仍会把它们注册为独立技能，Cursor 未验证。实际执行取决于可用工具和用户授权。来源或工具不可用时，指南要求说明缺口和实际完成的工作。

## 官网

[双语官网](https://jmaxzh.github.io/solo-vibe-coding/zh-CN/)介绍六类任务入口与工程交付方法。按照[开始使用指南](https://jmaxzh.github.io/solo-vibe-coding/zh-CN/getting-started/)安装 Skill，或从[任务指南](https://jmaxzh.github.io/solo-vibe-coding/zh-CN/guides/)选择需求，用于自己的项目。

## 维护这个仓库

官网源码位于 `website/`，与可安装的技能包独立维护。本地开发、检查、GitHub Pages 发布与回退方法见其 [README](website/README.md)。修改任一语言的技能包后执行 `python scripts/check_skill.py`；外链检查与阈值见 [CONSTRAINTS.md](CONSTRAINTS.md)。[维护知识库入口](docs/README.md) 汇集架构、需求、决策与测试说明。

## 语言与目录

```text
AGENTS.md                              仓库指令
README.md                              英文项目介绍
README.zh-CN.md                        中文项目介绍
LICENSE                                MIT 许可证
CONSTRAINTS.md                         官网与技能质量标准
website/                               双语静态官网与检查
.github/workflows/website.yml          官网检查与 Pages 发布
.github/workflows/skill-checks.yml     技能结构与链接检查
.github/workflows/skill-links-monthly.yml 每月全量外链检查
.github/workflows/upstream-update.yml  每周上游更新 PR
scripts/check_skill.py                 技能结构与双语对应检查
scripts/upstream_report.py             上游更新审查报告
lychee.toml                            外链检查设置
vendir.yml                             打包的上游来源
vendir.lock.yml                        锁定的上游提交
evals/                                 用 Codex 运行的技能触发与任务评测
docs/README.md                         项目知识库入口
docs/decisions.md                      决策索引与 ADR 入口
skills/solo-vibe-coding/                默认英文技能包
  SKILL.md                             技能入口
  agents/openai.yaml                   宿主界面元数据
  references/                          任务、专项与共用规范参考
    resources/                         现成案例、模板、源码与素材
  .upstream/                           打包的必读上游指导
  LICENSE.txt                          随技能包提供的许可证
i18n/zh-CN/AGENTS.md                    中文仓库指令
i18n/zh-CN/skills/solo-vibe-coding/      结构对应的中文技能
```

默认分发英文版本。[中文技能](i18n/zh-CN/skills/solo-vibe-coding/SKILL.md) 为维护者保留对应内容与结构，是同一技能的另一语言版本，不是新增能力。维护内容时同步两种语言。

## 许可证与来源

项目原创内容使用 [MIT 许可证](LICENSE)。技能包还打包了部分上游技能的未修改副本，各自沿用 MIT 或 Apache-2.0 许可证，许可证文件放在副本旁。技能各范畴参考链接到其他上游技能与资源。打包和链接的上游指导、软件、模板、字体、媒体、商标和服务保留各自许可证与条款，本仓库不重新授权这些内容，也不表示与其作者存在关联。使用前核对所选来源的许可、依赖、访问条件及费用。
