# Solo Vibe Coding

**Expert methods. One skill for your agent.**

[中文](README.zh-CN.md)

A single Agent Skill for people building products independently with AI and a clear goal. Add reusable working methods to your existing coding assistant: select relevant specialist guidance, build on suitable existing work, establish appropriate engineering checks, and keep project agreements for later changes. You can confirm important choices without first mastering every technical discipline.

Choose among six task entry points: requirements clarification; visual design and interaction; project initialization; technical planning, implementation, and acceptance; production deployment and release; and acquisition and conversion. Architecture, technology choices, troubleshooting, reviews, and testing remain available through the technical delivery entry point.

Engineering projects prioritize quality criteria and automated checks and share project knowledge conventions. Each topic can be entered independently; this skill does not explore startup ideas.

## Install

Use a coding agent that supports [Agent Skills](https://agentskills.io/specification). Must-read upstream guidance ships with the skill package; other upstream instructions are read remotely when selected, so the agent needs access to local files and remote text. Browsers, renderers, CLIs, accounts, and API credentials depend on the selected task.

With Node.js 22.20+ and npm, run from your product project:

```sh
npx skills add jmaxzh/solo-vibe-coding --skill solo-vibe-coding
```

Choose your coding agent when prompted. Installation is project-local by default; add `-g` for use across projects. See the [Skills CLI installation reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) for supported sources and options.

To install from a local checkout:

```sh
npx skills add /path/to/solo-vibe-coding --skill solo-vibe-coding
```

For manual installation, download or clone the repository and copy the entire `skills/solo-vibe-coding/` directory into your agent's documented skill location, keeping its references, bundled upstream guidance in the hidden `.upstream/` folder, metadata, and licenses together. Follow your host's instructions for reloading skills.

### Keep the principles on for every task

Small tasks may not load the skill. Five working principles, such as reporting actual results and reusing existing work first, apply to them too once they are in your project's `AGENTS.md`. Ask your agent:

```text
Copy the block in references/principles.md of the installed solo-vibe-coding skill into AGENTS.md
at the project root, unchanged and with its markers. Keep the existing content, and replace an older
copy of the block instead of adding a second one. Show me the change before writing it.
```

Codex reads `AGENTS.md`. Claude Code 2.1.277 or later [reads it too](https://code.claude.com/docs/en/memory#agents-md) when the working directory and its parents have no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` (your user-level `~/.claude/CLAUDE.md` does not count); otherwise add the line `@AGENTS.md` to a `CLAUDE.md` next to `AGENTS.md`, creating it if needed. If the block is missing, the skill reads the principles from its own files and offers once per session to add it.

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

The [skill entry point](skills/solo-vibe-coding/SKILL.md) offers six task entry points, backed by specialist guidance, six catalogs of existing references and assets, and two technology and quality references, with shared references for reading guidance and project knowledge conventions. The upstream skills the workflow requires ship as unmodified copies in the package's hidden `.upstream/` folder; the agent reads other selected upstream skills and necessary references from their sources on demand. Neither needs a separate installation. The copies sit in a dot folder, so hosts that skip dot folders or do not scan nested skill folders do not register them as separate skills: tested with Codex 0.180 and Claude Code 2.1.312, and confirmed in the source of Gemini CLI, VS Code Copilot 1.151.1, and OpenCode 2.1 and later. According to their source, Grok Build and OpenCode 2.0 and earlier still register them as separate skills; Cursor is unverified. Actual execution depends on available tools and user authorization. When a source or tool is unavailable, the guide calls for reporting that gap and the work actually completed.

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
.github/workflows/upstream-update.yml  Weekly upstream update pull request
scripts/check_skill.py                 Skill structure and bilingual checks
scripts/upstream_report.py             Upstream update review report
lychee.toml                            External link check settings
vendir.yml                             Bundled upstream sources
vendir.lock.yml                        Locked upstream commits
evals/                                 Skill trigger and task evals run with Codex
docs/README.md                         Project knowledge index
docs/decisions.md                      Decision index and links to ADRs
skills/solo-vibe-coding/                Default English skill package
  SKILL.md                             Skill entry point
  agents/openai.yaml                   Host interface metadata
  references/                          Task, supplementary, and shared references
    resources/                         Existing examples, templates, source, and assets
  .upstream/                           Bundled must-read upstream guidance
  LICENSE.txt                          License carried with the package
i18n/zh-CN/AGENTS.md                    Chinese repository instructions
i18n/zh-CN/skills/solo-vibe-coding/      Chinese skill with matching structure
```

English is the default distributed version. The [Chinese skill](i18n/zh-CN/skills/solo-vibe-coding/SKILL.md) preserves the corresponding content and structure for maintainers. It is the same skill in another language, not an additional capability. Keep both versions aligned when maintaining content.

## License and sources

Original repository content is available under the [MIT License](LICENSE). The skill package also bundles unmodified copies of some upstream skills, each under its own MIT or Apache-2.0 license, with the license file beside the copy. The skill's topic references link to other upstream skills and resources. Bundled and linked instructions, software, templates, fonts, media, trademarks, and services retain their respective licenses and terms; this repository does not relicense them or imply affiliation with their authors. Check the selected source's license, dependencies, access, and costs before use.
