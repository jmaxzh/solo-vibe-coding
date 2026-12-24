# Quality criteria and automated checks

Use to define quality standards, check tools, and CI when starting or taking over an engineering project. Match checks to the technology stack, risk, and project size; temporary scripts and documentation-only repositories also need an applicable minimal baseline, without application testing, coverage, or compilation requirements forced onto them.

## CI platform and runner selection

Hosting, CI platform, and runner follow the [personal defaults](preferences.md#repository-and-ci); apply the runner choice to upstream workflow templates and every job, including reusable workflows.

- **Target and environment**: follow GitHub's [runner setup](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/add-runners) and [runner reference](https://docs.github.com/en/actions/reference/runners/self-hosted-runners). Match `runs-on` labels or groups to the designated host, OS, and architecture, with a host-specific label when one machine is required. Check connectivity, online state, required tools, shell, and startup behavior. Docker container actions and service containers require a Linux runner with Docker. The runner host and application deployment target are separate choices.
- **Cost**: "fully free" for GitHub-hosted runners means current [billing conditions](https://docs.github.com/en/actions/concepts/billing-and-usage) cover the selected runner and repository at no cost, such as standard runners in public repositories; a limited private-repository allowance does not count. Check artifact and cache storage costs separately. When the designated runner is unavailable, report the queue or environment gap rather than silently switching to a paid runner. If existing configuration conflicts with these constraints, explain the conflict and follow the current task; never change the execution environment or expand spending authorization on your own.
- **Execution boundary**: keep untrusted PR code away from persistent hosts with production access or deployment credentials, using an isolated runner or a verified free hosted runner for those jobs. Restrict deployment credentials to trusted release jobs.

## Establishment sequence and delivery

1. **Identify the current state**: measure the existing baseline from current configuration, tests and coverage, builds, and pipelines before identifying gaps.
2. **Define standards**: list applicable dimensions, thresholds or baselines, actual commands, timing, and whether failures block or warn. Ask the user only when goals, costs, or tradeoffs that affect choices are unclear. Keep existing quality documentation; otherwise write root `CONSTRAINTS.md` and reference it from existing project instructions or documentation entry points.
3. **Implement checks**: turn standards into versioned configuration and one repeatable local entry point, such as a package-manager script, Make target, or check script. State installation, versions, and necessary environment; critical check failures or tool errors return a nonzero exit code.
4. **Establish automatic execution**: when supported, connect the selected runner, invoking the same local entry point for applicable checks on PRs and main-branch updates. Verify required checks or equivalent merge rules; a workflow file alone does not block merging.
5. **Verify effectiveness**: in an isolated or reversible scope, verify with real commands that known violations are rejected, valid examples pass, and check-tool failures cannot count as success. Clean up temporary examples.

When the hosting platform, permissions, or environment cannot run CI, deliver the local check entry point and applicable pre-commit or pre-push hooks, explaining activation and timing. Do not present hooks or manual commands as equivalent to protected-branch gates. Without an available hook, at least keep a shared command and run it before task delivery. Once CI becomes available, connect the same entry point without redefining standards.

## Selecting criteria

| Dimension | What to define |
| --- | --- |
| Formatting and static analysis | Project formatting, lint, type or language static checks, severity |
| Behavior and coverage | Test levels for critical behavior, commands, applicable changed-code or total coverage baseline |
| Compilation and build | Applicable compilation, packaging, artifact-integrity checks |
| Complexity and duplication | Tool-supported complexity and duplication metrics and measurement scope; mutation testing when needed |
| Architectural dependencies | Confirmed module boundaries, forbidden dependencies, cycle checks; sound design still requires architectural analysis |
| Formal checks the project has or the user explicitly requests | [Formal verification](formal-verification.md): property, code/model coverage, assumptions and bounds, resource limits, command; timeouts, unknown results, or incomplete exploration are inconclusive |
| Other risks | Product-relevant security, performance, size, accessibility, and other executable checks with required runtime environment |

Each standard must point to real commands and decision configuration; explain inapplicable dimensions. Use measured baselines and gradual tightening for existing debt, without mechanically imposing coverage or complexity numbers. Layer fast, task-completion, and full checks by duration. Local and CI checks share configuration and decision sources; documents reference configuration rather than keeping a second set of thresholds.

Fix the causes of check failures. Changes that reduce assertions, skip tests, expand ignore scopes, or lower thresholds need evidence and explicit reporting; record justified exceptions with scope, reason, and review conditions. Reports distinguish standards defined, commands run, pipelines executed, and merge gates enforced.

## Upstream guidance

<!-- skill: addyosmani/agent-skills@constraint-driven-development -->
- **constraint-driven-development**: [Local copy](../.upstream/addyosmani-agent-skills/skills/constraint-driven-development/SKILL.md), [Source](https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md). Executable standards from project tools and measured baselines, tightened incrementally. Use its interview and `CONSTRAINTS.md` template only for actual information gaps, within project conventions; its referenced `interview-me` is not bundled, so read it from the same upstream repository as [reference guidance](guidance-access.md#reference-guidance) only when that interviewing method is needed. Its `references/floor-guard.md` and `scripts/quality-gate.mjs` are bundled beside it. When copying the decision script is necessary, inspect and verify the bundled source and its dependencies rather than only copying command examples from the entry point; run it only with the user's authorization.

<!-- skill: addyosmani/agent-skills@ci-cd-and-automation -->
- **ci-cd-and-automation**: [Source](https://github.com/addyosmani/agent-skills/blob/main/skills/ci-cd-and-automation/SKILL.md). Pipeline triggers, caching, parallelism, reports, and failure feedback for project checks; its examples assume Node/TypeScript and GitHub Actions. Use [production deployment and release](deployment.md) for production deployment, release verification, and rollback, only within corresponding task scopes.

<!-- skill: samber/cc-skills-golang@golang-continuous-integration -->
- **golang-continuous-integration**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-continuous-integration/SKILL.md), [Skill page](https://skills.sh/samber/cc-skills-golang/golang-continuous-integration). For GitHub Actions in Go projects, prefer this entry for tests, race checks, lint, vulnerability scanning, and builds; use ci-cd-and-automation for other stacks or platforms and for gaps it does not cover. Choose tool versions from `go.mod`, existing configuration, and current compatibility; read its `assets/` templates as needed. Add GoReleaser, Codecov, dependency bots, and automated review only when the project needs them; code review still uses the [existing entry point](development.md#code-review-and-debugging).
