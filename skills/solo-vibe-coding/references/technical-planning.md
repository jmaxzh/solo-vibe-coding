# Technical planning workflow and output structure

Use when generating technical plans from confirmed requirements, carrying forward their acceptance criteria and project constraints. When technology choices are unspecified, use the [personal defaults](preferences.md#technology-stack). Full-tier plans follow the whole workflow below; standard-tier plans research only the project, use the [final plan structure](#final-plan-structure), and are verified by one independent subagent.

## First-principles requirements

Before planning, break the problem down to basic facts: what the code should guarantee, what guarantees it, and when it is not guaranteed. Derive the root cause and the plan from those facts, not from analogy or symptoms.

## Required workflow

The main agent generates and revises the plan. Execute all four stages in order, scaling depth to the task and reusing findings that still apply.

1. **Research with [search-first](../.upstream/affaan-m-ecc/skills/search-first/SKILL.md).** Inspect similar implementations, conventions, and reusable capabilities in the project, then mature industry solutions, open-source implementations, components, or templates. Identify sources, coverage, gaps, and whether to reuse, extend, or reference them. If nothing fits, state the search scope and reasons.
2. **Evaluate with [architecture](../.upstream/anthropics-knowledge-work-plugins/engineering/skills/architecture/SKILL.md).** Compare suitability, complexity, cost, scalability, familiarity, delivery time, and maintenance. Choose what to adopt, adapt, reference, or build, with reasons, consequences, and remaining work. An evident choice still needs a brief assessment; alternatives need not be manufactured.
3. **Design with [system-design](../.upstream/anthropics-knowledge-work-plugins/engineering/skills/system-design/SKILL.md).** Develop the chosen direction into an implementable plan in the structure below: changes and reuse in the existing system, interfaces, data flows, failure handling, capacity, reliability, assumptions, and validation. Findings that invalidate a choice go back to research and evaluation before the design is final.
4. **Verify with independent subagents.** The completed plan must be verified by independent subagents; choose their number and division of work by scope, complexity, risk, and cost. They review against confirmed requirements, project constraints, the plan, and original evidence, without inheriting the plan-generation conversation. The main agent corrects confirmed issues and has affected parts rechecked.

Keep necessary sources and decisions in the plan. Planning delivers design and recommendations; installation and implementation follow task authorization. Independent research or review requests use the relevant [architecture entry](architecture.md).

## Final plan structure

Partition horizontally by business domain, stating each domain's responsibility, boundary, and cross-domain contracts. Within each domain, organize vertically into **Data structures → Logic algorithms → Control algorithms**.

| Layer | What to explain |
| --- | --- |
| Data structures | Data types, representations, organization, relationships, and invariants, in memory and in storage where needed. |
| Logic algorithms | Business rules, relations, calculations, and correctness conditions: what must hold between the inputs and intended results. |
| Control algorithms | How that logic is applied: evaluation order, branching, iteration, search, scheduling, concurrency, I/O, and failure recovery where relevant. |

Data structures follow Niklaus Wirth's [Algorithms + Data Structures = Programs](https://people.inf.ethz.ch/wirth/Books.pdf) ([revised text](https://people.inf.ethz.ch/wirth/AD.pdf)); logic and control follow Robert Kowalski's [Algorithm = Logic + Control](https://www.doc.ic.ac.uk/~rak/papers/algorithm%20=%20logic%20%2B%20control.pdf): distinguish what is true from how to solve for it. Map responsibilities to code and runtime boundaries using project conventions.

Present the plan in this order:

1. **Overall recommendation and basis:** references, reuse, and technical choices.
2. **Each affected domain:** its responsibility, then Data structures, Logic algorithms, and Control algorithms. A simple task can have one domain; briefly note retained designs in unchanged layers.
3. **Cross-domain collaboration and implementation:** interfaces and end-to-end flows; for each independent work item, its changes, verification, small/medium/large effort, and low/medium/high risk, with reasons, assumptions, and unknowns. Effort covers changes, reuse, integration, and verification; risk covers likelihood, consequences, and mitigation. Define scenarios for [real-user acceptance](development.md#real-user-acceptance): environment and representative data, user actions, expected responses and outcomes, important failure branches, and necessary evidence, reusing scenarios that still apply.
