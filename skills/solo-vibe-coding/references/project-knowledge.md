# Project knowledge conventions

Use to locate, add, and maintain project knowledge so that all skills share one scheme for document ownership, storage, and updates. Paths are relative to the product project; create files only as content requires.

## Determine document locations

First inspect project instructions, README, documentation entry points, and relevant documents, keeping established directories, names, and formats. Each document category has one storage convention; categories without one use the defaults below. For duplicates or contradictions, determine the primary location from content, references, and current implementation, and correct or explain the differences within the task's scope.

| Content | Default location | What to retain |
| --- | --- | --- |
| Project usage entry point | `README.md` | Purpose, setup, common commands, links to detailed documentation |
| Knowledge navigation | `docs/README.md` | Topic links to existing documents with short descriptions, no duplicated content |
| Current system structure | `docs/architecture.md` | Modules and boundaries, dependencies, key data flows, runtime forms, current constraints |
| Feature specification | `docs/specs/<feature>.md` | Goals and scope, key behavior and scenarios, necessary interface or data constraints, errors and boundaries, acceptance and verification basis |
| Important architectural decisions | `docs/adr/<nnnn>-<decision>.md` | Context, choice, alternatives, tradeoffs, consequences; continue existing numbering |
| Business terminology | `GLOSSARY.md` | Domain concepts, precise definitions, relationships; retain existing mappings for multiple domain contexts |
| Cross-task testing knowledge | `docs/testing.md` | Lasting test strategy, commands, test-data constraints, known coverage gaps |
| Project quality standards and check entry point | `CONSTRAINTS.md` | Applicable criteria, thresholds or baselines, actual check commands, timing, blocking rules, exceptions; reference tool configuration and pipelines |

Where OpenAPI, JSON Schema, Protobuf, or generated interface documentation exists, reference those source files; specs add only behavior, error, and compatibility constraints. Implementation details and executable tests belong in code and tests; project knowledge explains reusable intent, boundaries, and operating methods.

## Documents shared by multiple skills

- Name documents by feature, domain, or system topic, not one set per skill; other documents link to the primary one.
- Product requirements and necessary technical constraints for one feature may share a spec. When content must be split, divide it by topic, cross-link the documents, and state what each covers.
- Upstream default directories, filenames, and templates yield to the project's conventions and existing structures: merge useful content into the right place, and use templates only to fill gaps, not to create a second document for a topic or rearrange unrelated content.
- When a task uses several skills, later guidance keeps updating the same document. Read existing content before adding, preserve valid constraints, tradeoffs, and qualifications, and check the actual differences this task introduces.
- Navigation links to the primary location; update links when indexed documents are added, moved, or deleted. A small knowledge base may use the project README as its entry point until it needs a separate index.

## What content should express

**Feature specs** scale with complexity and include only relevant content, without empty sections or duplicated code; link existing tests, interface definitions, and related decisions.

**Architecture documentation** describes the current system and labels proposed work. Keep the reasons for important choices in ADRs and link the decisions in effect.

**ADRs** are for important decisions with real tradeoffs, lasting relevance, and a high cost of change. Retain existing directory and heading formats, otherwise use the table's structure; update the ADR when the choice or its rationale changes.

**The glossary** defines business concepts so requirements, code, and documents use the same terms; implementation details and specs stay in their own documents.

Distinguish confirmed requirements, current implementation, and ideas awaiting validation. Code and tests show current behavior and requirements express intent; when they disagree, explain the discrepancy and its basis and resolve it by the task's intent. Mark uncertainty.

## When to maintain documents

- Changes to feature behavior, public interfaces, important constraints, operation, or testing ship with their documentation updates.
- Confirmed, stable conclusions of lasting value go to the relevant usage instructions, spec, architecture, or terminology with their necessary rationale and related decisions. Operating instructions and constraints should be self-contained, usable without chat history.
- When no persistent knowledge changes, no document is needed merely because a skill was used. Stay within the current request rather than reorganizing the whole project.

### Reflect on corrections

<!-- skill: backnotprop/pstack@reflect -->
- **Reflect**: [Local copy](../.upstream/backnotprop-pstack/skills/reflect/SKILL.md), [Source](https://github.com/backnotprop/pstack/blob/main/skills/reflect/SKILL.md), [Skill page](https://skills.sh/backnotprop/pstack/reflect).

Proposing rule changes after corrections is a [lasting principle](principles.md). Reflect improves reusable skill behavior; project-specific design principles and conventions stay in their primary project documents rather than becoming cross-project skill rules.

Run Reflect's full workflow from the local copy only when the user asks for reflection, retaining its filtering and approval-before-editing requirements. Reuse explicit authorization only within its agreed scope; present the proposed changes and destination before seeking any additional approval. Edit the maintained skill source when available, not an installation cache or an overriding copy; use the upstream installation-copy workflow only for skills without a maintained source.
