# Requirements and communication

Use for discussing problems, exploring solutions, clarifying business concepts, slicing an MVP, and defining feature scope and acceptance criteria within an existing product direction. Separate confirmed content, open decisions, and assumptions.

For existing PRD and user-story-map templates, see [requirements references](resources/requirements.md).

## Required guidance

<!-- skill: mattpocock/skills@grilling -->
- **grilling**: [Local copy](../.upstream/mattpocock-skills/skills/productivity/grilling/SKILL.md), [Source](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md).

<!-- skill: mattpocock/skills@domain-modeling -->
- **domain-modeling**: [Local copy](../.upstream/mattpocock-skills/skills/engineering/domain-modeling/SKILL.md), [Source](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md).

Both are required for requirements confirmation; they replace grill-with-docs, which upstream now only calls these two. Read and execute both from the local copies, including the glossary and ADR formats bundled beside domain-modeling.

Starting from existing context and confirmed conclusions, clarify unresolved decisions within the current scope; implement only after the user confirms a shared understanding. Revisit affected decisions when the scope changes. Technical feasibility and system constraints come from [architecture and technical design](architecture.md).

In the first round, ask every open decision that affects the result and can be answered now, not only the first few, grouping small related ones into one question. To find them, trace the feature from what starts it to what the user ends up with: scope, choices and defaults, steps the project does not support yet, existing users and data, and exceptions. Hold a decision for a later round only when another open answer could remove it or change its choices, and name both the held decision and the answer it waits for; for a large requirement, name held decisions by topic.

For high-impact behavior that ordinary tests struggle to cover, state preconditions, allowed state transitions, and invariants in the feature spec in business terms, such as one payment event producing at most one ledger entry. These give [formal verification](formal-verification.md) a concrete target.

## Large requirements

When a requirement spans several business domains and a few rounds of questions cannot settle it:

- **Find references first.** Before proposing scope or an approach, find similar products and open-source projects yourself, give links and a reason for each, and have the user confirm which ones to use as references; after that, include how they handle it in every question.
- **Explore, then converge.** Discuss requirements and the technical approach together. Establish the complete version first, then check it against the core goals in the user's own words to settle what the current version does and roughly how.
- **Restructure, then confirm.** The requirements and plan documents share one division into domains, and their body states only final conclusions. Ask the user to confirm one domain at a time: first the main line, the domains needed to achieve the core goals, then the side lines.
- **Keep side lines minimal.** Do what the main line depends on; leave everything else as the product is today.
- **Keep clear who decided.** No answer from the user is not agreement; list separately whatever has neither a reference nor the user's confirmation.

## Optional guidance

Bring gaps found while organizing content back into the requirements clarification.

| Current problem | Optional skills |
| --- | --- |
| Organize a complex user journey or slice an MVP, separating first-release essentials from deferred capabilities | user-story-mapping |
| Organize a feature into goals, scope, behavior, and acceptance criteria | write-spec |

<!-- skill: anthropics/knowledge-work-plugins@write-spec -->
- **write-spec**: [Source](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/write-spec/SKILL.md). A PRD structure for product requirements, including priorities and success metrics; add necessary interface, data-contract, error, and compatibility content from implementation and architecture references.

### User journeys and MVP slicing

<!-- skill: deanpeters/product-manager-skills@user-story-mapping -->
- **user-story-mapping**: [Source](https://github.com/deanpeters/product-manager-skills/blob/main/skills/user-story-mapping/SKILL.md), [Skill page](https://skills.sh/deanpeters/product-manager-skills/user-story-mapping). Maps the user's goal into activities, steps, and tasks with release boundaries. Read the same directory's `template.md` and `examples/sample.md` when useful; related persona and JTBD skills are needed only when existing context leaves a relevant gap.

When slicing an MVP, start from the known user, goal, and scenario, and select the minimum capabilities that complete one valuable journey from start to outcome, including necessary dependencies and failure handling. State the first-release essentials, deferred capabilities, and reasons for the boundary, with observable acceptance criteria for the whole journey; the retained scope meets project quality standards. A simple flow can use a short list or table. Add the confirmed scope and acceptance criteria to the relevant spec.

## Document collaboration

Add confirmed requirements to the existing feature spec and glossary topics under the [project knowledge conventions](project-knowledge.md), labeling unconfirmed ideas. For specialist documentation guidance, read [documentation-and-adrs in development and quality](development.md#documentation-maintenance).
