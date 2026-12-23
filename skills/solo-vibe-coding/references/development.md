# Development and quality

Use for local setup, implementation, code review, debugging, and testing in an existing project. For existing open-source products, Gin examples, and local Compose setups, see [development references](resources/development.md).

| Current problem | Optional skills |
| --- | --- |
| Quality standards, check tools, CI, or local automated checks | [Quality criteria and automated checks](quality-and-ci.md) |
| Local environment, dependency services, development data, and debugging setup | [Local environment and debugging preparation](#local-environment-and-debugging-preparation); docker-patterns for containerized services |
| Implement a defined change; behavior-preserving refactoring | UB Mode leads engineering discipline; Ponytail supports simplification and reuse |
| Accept the running implementation as its users would | [Real-user acceptance](#real-user-acceptance) |
| Explore Web or native iOS/Android user journeys and reproduce issues | dogfood (Vercel for Web, Callstack for mobile) |
| Review for overengineering or code that can be removed | ponytail-review |
| Review compliance with project rules and code style | Project instructions, conventions, and formatting/lint configuration |
| Errors, unexpected behavior, performance issues, intermittent faults | debugging-strategies |
| Corroborate a suspected cause or compare plausible causes | parallel-debugging |
| [Default-stack](preferences.md#technology-stack) implementation, performance, security, data access, operations | [Technology-specific guidance](technology-stack.md) |
| Formal verification the user explicitly requests | [Formal verification](formal-verification.md) |
| Properties over generated inputs for serialization, normalization, algorithms, or data structures, or differential comparison with a trusted reference implementation | property-based-testing |
| JS/TS async, mock, component, and API tests | javascript-testing-patterns |
| Playwright test authoring, critical user journeys, flaky tests | playwright-best-practices |
| End-to-end tests in an existing Cypress project | The Cypress portion of e2e-testing-patterns |
| Operate a browser through a CLI, inspect pages, reproduce user journeys | playwright-cli |
| Maintain usage instructions, API documentation, constraints, cautions, ADRs | documentation-and-adrs |

Resolve material uncertainty in requirements or technical proposals through [requirements and communication](requirements.md) or [architecture and technical design](architecture.md).

## Real-user acceptance

After implementation, accept the running application against the confirmed requirement and planned scenarios: simulate the target user completing a task from entry point to outcome, with browser, desktop, mobile, or CLI tools suited to the product. Keep the project's acceptance standards; to define them, use constraint-driven-development under [quality criteria and automated checks](quality-and-ci.md#upstream-guidance).

1. **Prepare the acceptance environment.** Start the application through the project's startup process, with the necessary services and representative data.
2. **Exercise complete user journeys.** Within the requirement's scope, cover critical paths, important branches, and failure cases, checking user-visible feedback and outcomes, including state changes, persistence, and cross-module handoffs. Record steps, actual results, and evidence against expected outcomes.
3. **Determine acceptance status.** Acceptance passes when the applicable scenarios and required project checks pass. Fix failures and repeat affected scenarios, expanding the scope as their impact requires. Material verification gaps, such as a missing environment, an unavailable tool, or an unexecuted scenario, leave acceptance incomplete.

For user-perspective exploration and issue reproduction within the requirement's scope:

<!-- skill: vercel-labs/agent-browser@dogfood -->
- **dogfood (Vercel, Web)**: [Source](https://github.com/vercel-labs/agent-browser/blob/main/skill-data/dogfood/SKILL.md). Cover edge cases and error states, keeping reproducible screenshots, videos, and steps. Read its issue taxonomy and report template from the same version. Its CLI workflow requires agent-browser and a browser; when using suitable host browser tools instead, report the method actually used.

<!-- skill: callstack/agent-device@dogfood -->
- **dogfood (Callstack, iOS/Android)**: [Source](https://github.com/callstack/agent-device/blob/main/skills/dogfood/SKILL.md). Requires agent-device 0.14.0+ and the target device or simulator/emulator; as the original instructs, read `agent-device help dogfood` for the matching workflow and collect runtime evidence.

In the full workflow, enter the loop below once initial acceptance passes; the Standard tier ends at acceptance.

### Post-acceptance review and refactoring loop

Repeat **non-bug code review → behavior-preserving refactoring → targeted re-acceptance → another review**, scoped to the current change and necessary connected code. Each completed review counts as one round.

- **Review:** Use [ponytail-review and project-rule/code-style checks](#code-review-and-debugging) for implementation necessity, duplication, excessive abstraction, readability, and project conventions. Base findings on actual code; a review with no verified issues passes. Stop after a review that passes or once the review count exceeds 3, without starting another refactor.
- **Refactor:** Address verified findings with clear benefits, preserving accepted user behavior, interface contracts, error handling, and data side effects, under the [implementation and refactoring](#implementation-and-refactoring) discipline.
- **Re-accept:** After every refactor, rerun affected user scenarios and automated checks. Reuse valid initial results for unaffected areas; repeat full acceptance only when the impact warrants it. If re-acceptance fails, correct or revert the refactor and verify again before the next review.

Handle bugs found in review as defect fixes, re-accepting affected scenarios. Report the review count, stopping reason, remaining findings, and final acceptance status; reaching the round limit does not establish review or acceptance success.

## Local environment and debugging preparation

Follow the project's setup instructions and existing native or containerized workflow. Prepare the required runtimes, dependencies, and local environment variables, start only the services actually needed, run applicable database migrations and development-data initialization, then start the application and verify service connectivity and a critical application path. Preserve existing local data; distinguish first-time initialization from repeatable startup.

<!-- skill: affaan-m/ecc@docker-patterns -->
- **docker-patterns**: [Source](https://github.com/affaan-m/ecc/blob/main/skills/docker-patterns/SKILL.md), [Skill page](https://skills.sh/affaan-m/ecc/docker-patterns). Docker and Compose for local dependency services; read it when containerized development is needed. Image builds use [container build guidance](technology-stack.md#container-builds); production operations use [production deployment and release](deployment.md).

Keep repeatable setup, startup, shutdown, and verification commands in the project's existing usage documentation.

## Implementation and refactoring

<!-- skill: unclebob/ub-mode@ub-mode -->
- **UB Mode**: [Local copy](../.upstream/unclebob-ub-mode/SKILL.md), [Source](https://github.com/unclebob/ub-mode/blob/master/SKILL.md). Primary engineering discipline: make behavior correct before improving structure, drive minimal implementation of public behavior with failing tests, and verify after every change. When tests are impractical, explain why and verify another effective way instead of writing tests that only confirm their own implementation.

<!-- skill: DietrichGebert/ponytail@ponytail -->
- **Ponytail**: [Local copy](../.upstream/dietrichgebert-ponytail/skills/ponytail/SKILL.md), [Source](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md). Choose the smallest complete implementation and shortest working diff that meet requirements and project quality standards. Prefer existing project capabilities, then standard library or platform features, then installed dependencies, before new code. Check affected callers, tests, configuration, and exports; preserve error handling, security, and conventions.

Ponytail never lowers project quality standards for a shorter diff or smaller self-test. An explicit architectural refactor follows the selected proposal, with scope and behavior set by requirements and acceptance criteria. Upstream modes apply only within the current task and the user's choices.

If UB Mode's `crapper`, `dryer`, and `mutator` tools are not actually available, use [quality criteria and automated checks](quality-and-ci.md) to select project tools for complexity and coverage, duplication, and mutation testing, without claiming they implement the upstream metrics. Project standards set the scope and exceptions of upstream numeric criteria. Commits, pushes, and worktree cleanup follow user authorization and workspace rules; default skill steps do not provide additional authorization.

## Code review and debugging

In the full workflow, code review runs inside the [post-acceptance loop](#post-acceptance-review-and-refactoring-loop); standalone review and debugging requests use the guidance below directly. Review the current diff and connected code against the requirements, agreed proposal, acceptance criteria, and applicable project rules and code style. Reuse conclusions only for unchanged requirements, code, and context; review new or affected changes.

<!-- skill: DietrichGebert/ponytail@ponytail-review -->
- **ponytail-review**: [Local copy](../.upstream/dietrichgebert-ponytail/skills/ponytail-review/SKILL.md), [Source](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail-review/SKILL.md). Apply its Lean checks to the diff and connected code, and verify findings. For verified simplification opportunities, cite locations, give concrete smaller complete alternatives, and justify estimated removable lines; otherwise, briefly report no findings. Preserve required behavior, correctness, safety, and necessary verification. The review is read-only and separate from feature acceptance; fixes follow task authorization.

- **Project rules and code style**: Check the code under review against applicable `AGENTS.md`, project documentation, formatting/lint configuration, and conventions in surrounding code. Cite locations and the rule or convention for verified deviations, distinguishing them from personal preferences, and state the review scope. Default to terminal reports; GitHub comments require user authorization.

<!-- skill: wshobson/agents@debugging-strategies -->
- **debugging-strategies**: [Source](https://github.com/wshobson/agents/blob/main/plugins/developer-essentials/skills/debugging-strategies/SKILL.md). Choose methods from its four-stage framework according to fault evidence; read `references/tools-and-techniques.md` for tool selection and advanced techniques. Distinguish verified root causes from unverified hypotheses.

<!-- skill: wshobson/agents@parallel-debugging -->
- **parallel-debugging**: [Source](https://github.com/wshobson/agents/blob/main/plugins/agent-teams/skills/parallel-debugging/SKILL.md). Suits faults that span modules or resist initial investigation. Use its Analysis of Competing Hypotheses to cross-check evidence and determine root causes, with debugging-strategies for investigation techniques.

## Testing and verification

<!-- skill: trailofbits/skills@property-based-testing -->
- **property-based-testing**: [Source](https://github.com/trailofbits/skills/blob/main/plugins/property-based-testing/skills/property-based-testing/SKILL.md), [Skill page](https://skills.sh/trailofbits/skills/property-based-testing). Read the relevant generation, review, failure-analysis, or library reference from the same version.

  - **Properties:** Derive roundtrips, idempotence, and domain invariants from requirements, interface contracts, and domain rules, not implementation logic. Generate inputs within the contract and its important boundaries; check that cases exercise the intended behavior and assertions catch violations.
  - **Differential comparisons:** Compare against a trusted old implementation, independent library, or simple model, with the same inputs under comparable conditions, checking return values, errors, and state changes. Allowed differences come from the contract; investigate disagreements instead of assuming the old implementation is correct.
  - **Failures:** Preserve replay information, including the seed where applicable, and the minimized counterexample. Distinguish implementation defects, incorrect properties, input-domain problems, and reference defects; turn confirmed defects into deterministic regression tests.

  Stay within the project's test framework and execution budget; add dependencies only as project requirements and existing authorization allow. These tests add sampled evidence to example tests; [formal verification](formal-verification.md) has its own methods and guarantees.

<!-- skill: wshobson/agents@javascript-testing-patterns -->
- **javascript-testing-patterns**: [Source](https://github.com/wshobson/agents/blob/main/plugins/javascript-typescript/skills/javascript-testing-patterns/SKILL.md). Jest, Vitest, and Testing Library patterns; use only for that stack, adapting example framework configuration and data cleanup to the project.

<!-- skill: currents-dev/playwright-best-practices-skill@playwright-best-practices -->
- **playwright-best-practices**: [Source](https://github.com/currents-dev/playwright-best-practices-skill/blob/main/playwright-best-practices/SKILL.md), [Skill page](https://skills.sh/currents-dev/playwright-best-practices-skill/playwright-best-practices). Primary guidance for Playwright tests; read the reference matching the concern: authoring, debugging, flaky tests, or infrastructure. Use its component/API portions only when the project has selected Playwright; existing Jest/Vitest tests remain under javascript-testing-patterns. For Go tests, see [technology-specific guidance](technology-stack.md#go-and-gin).

<!-- skill: wshobson/agents@e2e-testing-patterns -->
- **e2e-testing-patterns**: [Source](https://github.com/wshobson/agents/blob/main/plugins/developer-essentials/skills/e2e-testing-patterns/SKILL.md). Existing Cypress projects only: read its Cypress patterns and related debugging references.

<!-- skill: microsoft/playwright-cli@playwright-cli -->
- **playwright-cli**: [Source](https://github.com/microsoft/playwright-cli/blob/main/skills/playwright-cli/SKILL.md), [Skill page](https://skills.sh/microsoft/playwright-cli/playwright-cli). Needs a working CLI and browser; use suitable host browser tools when available. playwright-best-practices owns persistent test design and implementation; interaction alone does not establish regression tests. Web browser verification cannot replace Tauri Rust/IPC or React Native native-side verification.

## Documentation maintenance

<!-- skill: addyosmani/agent-skills@documentation-and-adrs -->
- **documentation-and-adrs**: [Source](https://github.com/addyosmani/agent-skills/blob/main/skills/documentation-and-adrs/SKILL.md). For README, API documentation, known limitations, cautions, and decision records, record reasons, tradeoffs, and applicability, following existing ADR conventions and [project knowledge conventions](project-knowledge.md).

Implement test patterns as test code in the project; update related documents when behavior, interfaces, or operating methods change.
