---
name: solo-vibe-coding
description: "Select specialist guidance for independent developers with an established product direction across requirements clarification, visual design and interaction, project initialization, technical planning through implementation and acceptance, production deployment and release, and acquisition and conversion. Prioritize quality criteria and automated checks in engineering projects and unify project knowledge conventions. Proactively reflect on corrections to lasting principles and conventions. Find existing examples, templates, source code, and assets by task. Tasks can be entered independently; does not explore startup ideas."
---

# Solo Vibe Coding

Select specialist guidance by the requested result and deliver within project constraints.

## Before starting

- **Principles**: follow the [lasting principles](references/principles.md). If the project's `AGENTS.md` already contains its `solo-vibe-coding:principles v1` block, skip the file. Otherwise read it and, once per session, offer to add the block to `AGENTS.md`; write it only after the user agrees.
- **Defaults**: where the user and project have not chosen a technology stack, deployment target, or CI setup, use the [personal defaults](references/preferences.md).
- **Tier**: for tasks that change code or configuration and for technical plans, choose a tier and state it with the reason at the start; the user can change it.

| Tier | When | Workflow |
| --- | --- | --- |
| **Light** | Fixes that restore intended behavior, and copy, styles, or configuration, changing no public interface, data structure, user flow, or agreed visual design | Change directly without reading upstream skills; run the project's checks and confirm the original problem is gone. |
| **Standard** | Adds or changes intended user-visible behavior, an interface, or a data structure within one module | Research only existing implementations in the project. Write the plan in the [final plan structure](references/technical-planning.md#final-plan-structure) and have one independent subagent verify it. Implement test-first within task authorization under [development and quality](references/development.md), then perform [real-user acceptance](references/development.md#real-user-acceptance). |
| **Full** | New module, cross-module refactor, technology selection, or work touching payments, permissions, or data migration | [Full workflow](#full-workflow). |

## Select a task entry point

| Task and scope | Guidance | Existing references |
| --- | --- | --- |
| **Requirements**: problems, feedback, business terms, MVP slicing, scope, acceptance criteria, requirement documents | [Requirements and communication](references/requirements.md) | [Templates](references/resources/requirements.md) |
| **Visual design**: interface aesthetics, design systems, motion, pages, social images and video, visual assets | [Visual design and interaction](references/visual-interaction.md) | [Assets](references/resources/visual.md) |
| **Project initialization**: start or take over a project, local environment, quality baseline | [Project initialization](references/project-initialization.md) | [Code and setups](references/resources/development.md) |
| **Engineering**: technology choices, system design, scaling, implementation, refactoring, troubleshooting, reviews, tests, acceptance, usage documentation | [Technical planning workflow](references/technical-planning.md), [Architecture](references/architecture.md), [Development and quality](references/development.md) | [Architecture cases](references/resources/architecture.md), [Code](references/resources/development.md) |
| **Deployment**: production configuration, packaging, release verification, rollback | [Production deployment and release](references/deployment.md) | [Deployment assets](references/resources/deployment.md) |
| **Acquisition**: positioning, marketing copy, distribution, building in public, websites, landing pages, conversion | [Acquisition and conversion](references/acquisition.md) | [Examples](references/resources/acquisition.md) |

Standalone research, technology selection, system design, or architecture diagnosis use the architecture guide; troubleshooting, reviews, tests, or acceptance use the development guide. Such standalone requests need no tier. Add [technology-specific guidance](references/technology-stack.md) for React, Next.js, Tauri/Rust, Go/Gin, MySQL, and React Native, and [quality criteria and automated checks](references/quality-and-ci.md) for quality criteria, checks, and CI.

Read only guidance and resources relevant to the task. Reference-only requests use the resource column and return existing sources; other requests use the specialist guidance.

## Full workflow

Implementation starts from a confirmed requirement, keeping its acceptance criteria and project constraints; clarification is a separate task.

1. **Plan, verify, implement.** The main agent generates the plan and delegates independent verification to subagents, following the [technical planning workflow](references/technical-planning.md), including acceptance scenarios. Implement within task authorization under [development and quality](references/development.md), keeping the project's automated checks passing.
2. **Accept and refine.** Perform [real-user acceptance](references/development.md#real-user-acceptance) on the running implementation, then follow its review and refactoring loop until its stopping condition is met.

## Apply guidance to project conditions

- Retain known product facts, brand, aesthetics, technology stack, and code; fill only information gaps that affect the task.
- Before producing visuals or changing appearance, obtain a concrete, viewable reference: reuse an approved page, component, or work, or help find one through [visual design and interaction](references/visual-interaction.md).
- For new implementation, prefer suitable mature open-source foundations, frameworks, components, or templates, writing custom code only for gaps they cannot reasonably cover. When research is needed, use [search-first](.upstream/affaan-m-ecc/skills/search-first/SKILL.md) to assess fit, maintenance, licensing, compatibility, and total cost.
- Adapt upstream default steps, templates, and quantity requirements to the user's requirements and project conditions; style follows existing user and project choices.
- Write website and multilingual copy for each language, locale, and audience instead of translating sentence by sentence. Preserve product facts, capability boundaries, commitments, and what each action does; read each version alone for naturalness, then compare them for consistent facts.
- When confirming requirements as a separate task, execute [grilling and domain-modeling](references/requirements.md#required-guidance), and obtain the user's confirmation of unresolved decisions before implementation.
- Requirements and plans involving user workflows explain the user journey: user and situation, starting point, key actions and system responses, outcome, and the branches, failures, and handoffs that affect the goal.

## Guidance, evidence, and knowledge

- Before reading the first selected skill, read and follow [reading guidance and discovery](references/guidance-access.md): must-read guidance comes from its bundled copy under `.upstream/`, other upstream skills are reference under that document's rules.
- When this guide does not cover the need, a candidate is unavailable, or the user asks for more, use its [supplementary skill discovery](references/guidance-access.md#discover-supplementary-skills). If tools or sources are unavailable, state the gap and the basis for continuing, and deliver what still can be.
- Base content on real products and evidence: existing sites with their uses; original pages, screenshots, component source, or asset files as examples; playable examples for dynamic effects.
- When reading or writing project knowledge, follow [project knowledge conventions](references/project-knowledge.md). Run the full [Reflect](references/project-knowledge.md#reflect-on-corrections) workflow only when the user asks for it.
