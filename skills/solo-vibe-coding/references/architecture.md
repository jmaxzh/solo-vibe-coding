# Architecture and technical design

Use for technical plans, selection, review, and code-structure diagnosis, based on known requirements and nonfunctional constraints. Find schemas, implementations, and cases in [architecture references](resources/architecture.md).

Plans follow the [planning workflow and structure](technical-planning.md); standalone research, selection, or review use the entries below. Evaluate technical choices and designs under the [first-principles requirements](technical-planning.md#first-principles-requirements).

## Select guidance

<!-- skill: affaan-m/ecc@search-first -->
- **search-first**: [Local copy](../.upstream/affaan-m-ecc/skills/search-first/SKILL.md), [Source](https://github.com/affaan-m/ecc/blob/main/skills/search-first/SKILL.md). Survey project implementations and mature external solutions under the [shared reuse criteria](../SKILL.md#apply-guidance-to-project-conditions); report coverage and remaining work, recommending adoption, extension, composition, or custom implementation. Installation and implementation follow task authorization.

<!-- skill: anthropics/knowledge-work-plugins@architecture -->
- **architecture**: [Local copy](../.upstream/anthropics-knowledge-work-plugins/engineering/skills/architecture/SKILL.md), [Source](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/architecture/SKILL.md). Technology selection and proposal review: compare complexity, cost, scalability, experience, delivery time, and maintenance; give alternatives, the recommendation, reasons, and consequences. ADRs follow project conventions.

<!-- skill: anthropics/knowledge-work-plugins@system-design -->
- **system-design**: [Local copy](../.upstream/anthropics-knowledge-work-plugins/engineering/skills/system-design/SKILL.md), [Source](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/system-design/SKILL.md). Develop the selected direction into a plan: changes to the existing implementation and, as needed, components, flows, APIs/data models, caching, queues, errors/retries, capacity, reliability, and monitoring, with diagrams where helpful. State assumptions, tradeoffs, and growth conditions to revisit; scale detail to the project.

Hard-to-change code, coupling, or refactoring priorities use [code-structure diagnosis](#code-structure-diagnosis); implementation and refactoring follow [UB Mode](development.md#implementation-and-refactoring).

Retain confirmed requirements and acceptance criteria; address material requirement or scope gaps through [requirements and communication](requirements.md#required-guidance).

For high-impact concurrency, retries, or recovery, state atomic steps, failure assumptions, and consistency guarantees. Use the [formal verification guide](formal-verification.md) only on explicit user request.

## Technology selection

Without a user or project choice, start from the [personal defaults](preferences.md#technology-stack). Explain the scenario, choice, and reasons, adding authentication, deployment, background tasks, or other components as needed. [Technology-specific guidance](technology-stack.md) keeps these choices and covers implementation; system boundaries and selection tradeoffs stay here.

## Code-structure diagnosis

To judge whether the architecture supports the product's next step, consider tracing one concrete change scenario through module responsibilities and actual dependencies; explain which boundaries contain the change and which coupling is worth addressing.

- **improve-codebase-architecture**: [Source](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md). Inspect the specified scope or recent hotspots for shallow modules, coupling, and testing difficulties. Propose smaller interfaces hiding more complexity, showing problems, benefits, and before/after structure before choosing a direction. Diagnosis does not authorize implementation.

Read related guidance by stage, from the same repository and version:

- Before diagnosis, read [codebase-design](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md) for deep modules, interfaces, and replaceable seams; retain project business terms.
- For reports, read the diagnosis directory's `HTML-REPORT.md` as needed; its temporary-directory output and CDN/browser use depend on the environment.
- After the user selects a candidate, refine from confirmed requirements with [grilling and domain-modeling](requirements.md#required-guidance); for interface comparisons, read the relevant codebase-design references.

Upstream subagent exploration and parallel design run as host capabilities and authorization allow; otherwise analyze locally and report the scope.

## Document collaboration

Architecture documents and ADRs follow [project knowledge conventions](project-knowledge.md#what-content-should-express); use [documentation-and-adrs](development.md#documentation-maintenance) as needed to maintain existing shared documents.
