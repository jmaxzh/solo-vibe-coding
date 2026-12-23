# Solo Vibe Coding

**Expert methods. One skill for your agent.**

[中文](README.zh-CN.md)

A single Agent Skill for people building products independently with AI and a clear goal. Add reusable working methods to your existing coding assistant: select relevant specialist guidance, build on suitable existing work, establish appropriate engineering checks, and keep project agreements for later changes. You can confirm important choices without first mastering every technical discipline.

Choose among six task entry points: requirements clarification; visual design and interaction; project initialization; technical planning, implementation, and acceptance; production deployment and release; and acquisition and conversion. Architecture, technology choices, troubleshooting, reviews, and testing remain available through the technical delivery entry point.

Engineering projects prioritize quality criteria and automated checks and share project knowledge conventions. Each topic can be entered independently; this skill does not explore startup ideas.

## Install

Use a coding agent that supports [Agent Skills](https://agentskills.io/specification). The skill reads upstream instructions remotely, so the agent needs access to local files and remote text. Browsers, renderers, CLIs, accounts, and API credentials depend on the selected task.

With Node.js 22.20+ and npm, run from your product project:

```sh
npx skills add jmaxzh/solo-vibe-coding --skill solo-vibe-coding
```

Choose your coding agent when prompted. Installation is project-local by default; add `-g` for use across projects. See the [Skills CLI installation reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) for supported sources and options.

To install from a local checkout:

```sh
npx skills add /path/to/solo-vibe-coding --skill solo-vibe-coding
```

For manual installation, download or clone the repository and copy the entire `skills/solo-vibe-coding/` directory into your agent's documented skill location, keeping its references, metadata, and license together. Follow your host's instructions for reloading skills.

## Use

Select the skill through your agent's supported interface. For hosts with explicit `$skill-name` invocation, examples include:

```text
Use $solo-vibe-coding to turn this feedback into a scoped feature spec:
users want to adjust notification frequency in settings. Follow this project's conventions.
```

```text
Use $solo-vibe-coding to review this change for simplification opportunities, overengineering,
and compliance with project rules and code style. Report findings.
```

```text
Use $solo-vibe-coding to improve our landing page's message and visual design.
Keep our existing brand and technology stack.
```

```text
Use $solo-vibe-coding to build a functional tool page with forms, results, and state feedback.
Add suitable imagery and motion while retaining our existing technology stack.
```

```text
Use $solo-vibe-coding to build a static portfolio page with a particle background
and scroll-driven storytelling.
```

```text
Use $solo-vibe-coding to turn real product screens into a WeChat cover,
a Xiaohongshu carousel, and a vertical short video. Keep a consistent visual style,
adapt composition and pacing to each platform, and deliver assets and editable source.
```

The [skill entry point](skills/solo-vibe-coding/SKILL.md) offers six task entry points, backed by specialist guidance, six catalogs of existing references and assets, and two technology and quality references, with shared references for remote reading and project knowledge conventions. The agent reads selected upstream skills and necessary references on demand; those external skills do not need installation or registration. Actual execution depends on available tools and user authorization. When a source or tool is unavailable, the guide calls for reporting that gap and the work actually completed.

## Website

The [bilingual website](https://jmaxzh.github.io/solo-vibe-coding/) introduces the six task entry points and engineering delivery method. Follow the [getting-started guide](https://jmaxzh.github.io/solo-vibe-coding/getting-started/) to install the skill, or choose a request from the [task guides](https://jmaxzh.github.io/solo-vibe-coding/guides/) for your own project.

## Maintaining this repository

The website source lives in `website/`, independently of the installable skill package. See its [README](website/README.md) for development, checks, GitHub Pages publishing, and rollback. After editing either skill package, run `python scripts/check_skill.py`; link checks and thresholds are in [CONSTRAINTS.md](CONSTRAINTS.md). The [maintainer knowledge index](docs/README.md) links to architecture, specifications, decisions, and testing.

## Languages and layout

```text
AGENTS.md                              Repository instructions
README.md                              English project overview
README.zh-CN.md                        Chinese project overview
LICENSE                                MIT license
CONSTRAINTS.md                         Website and skill quality standards
website/                               Bilingual static website and checks
.github/workflows/website.yml          Website checks and Pages publishing
.github/workflows/skill-checks.yml     Skill structure and link checks
.github/workflows/skill-links-monthly.yml Monthly full link check
scripts/check_skill.py                 Skill structure and bilingual checks
lychee.toml                            External link check settings
evals/                                 Skill trigger and task evals run with Codex
docs/README.md                         Project knowledge index
docs/decisions.md                      Decision index and links to ADRs
skills/solo-vibe-coding/                Default English skill package
  SKILL.md                             Skill entry point
  agents/openai.yaml                   Host interface metadata
  references/                          Task, supplementary, and shared references
    resources/                         Existing examples, templates, source, and assets
  LICENSE.txt                          License carried with the package
i18n/zh-CN/AGENTS.md                    Chinese repository instructions
i18n/zh-CN/skills/solo-vibe-coding/      Chinese skill with matching structure
```

English is the default distributed version. The [Chinese skill](i18n/zh-CN/skills/solo-vibe-coding/SKILL.md) preserves the corresponding content and structure for maintainers. It is the same skill in another language, not an additional capability. Keep both versions aligned when maintaining content.

## License and sources

Original repository content is available under the [MIT License](LICENSE). The skill's topic references link to upstream skills and resources. Linked instructions, software, templates, fonts, media, trademarks, and services retain their respective licenses and terms; this repository does not relicense them or imply affiliation with their authors. Check the selected source's license, dependencies, access, and costs before use.
