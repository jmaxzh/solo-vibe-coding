# Acquisition and conversion

Base messages on actual capabilities, progress, and evidence; distinguish qualitative advice from verified effects. Existing copy, emails, ads, and product journeys: [acquisition references](resources/acquisition.md).

| Current problem | Optional skills |
| --- | --- |
| Audience, problem solved, and value expression | product-marketing, copywriting, copy-editing |
| Distribution approaches, offers, messaging psychology | marketing-ideas, offers, marketing-psychology |
| Social posts, development logs, content mix, building in public | social, content-strategy; launch for major announcements |
| WeChat Official Account drafts, X posts, media uploads | baoyu-post-to-wechat, baoyu-post-to-x |
| Small tools as an acquisition entry point | free-tools |
| Website or landing-page structure and calls to action | landing-page |
| Page conversion, tracking and attribution, scheduled marketing tasks | cro, analytics, marketing-loops |

Page visuals, images, video, and templates: [visual design and interaction](visual-interaction.md). User problems and interview feedback: [requirements and communication](requirements.md).

## Product positioning and copy

<!-- skills: coreyhaines31/marketingskills@main dir=skills/{name}/SKILL.md -->
From [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| product-marketing | Product definition, audience, differentiation, objections, alternatives, brand voice, and evidence from existing code, copy, or an explicit idea; the upstream `.agents/product-marketing.md` format is optional for a maintained document. |
| copywriting | Page purpose, hero, selling points, CTAs, and objections for the audience the user specifies. Without reviews, customer counts, or revenue, support the message with real demonstrations and explanations. |
| copy-editing | Improves clarity, tone, specificity, and evidence in existing copy, preserving required content and personal voice. |
| marketing-psychology | Explains decisions, perceived value, and page messaging; a psychological framework is not evidence that a message works. |
| marketing-ideas | Marketing approaches filtered by product stage, goals, audience, and resources. |
| offers | Deliverables, benefits, promises, and the structure of a commercial offer. |

## Content distribution and building in public

Build content from actual prototypes, visual experiments, implementation challenges, or usage evidence. Drafting, scheduling, and actual publication are separate outcomes; deliver the one the user asks for. Adapt Chinese platforms to their own context.

<!-- skills: coreyhaines31/marketingskills@main dir=skills/{name}/SKILL.md -->
From [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| social | Stories, openings, platform adaptation, reuse, and scheduling for X, LinkedIn, Instagram, TikTok, Facebook, and others. |
| content-strategy | Content pillars, topics, searchable and shareable assets, buying stages, and resources for product content and SEO. |
| launch | Launches, early access, waitlists, and Product Hunt across owned, rented, and borrowed channels, including repeated announcements. |
| free-tools | Engineering as Marketing: whether a small tool such as a checker or calculator has standalone value, serves the same audience, and leads to the main product, weighed against upkeep and distribution effort; judge by actual leads and trials. |

The [ship-post](https://github.com/coreyhaines31/marketingskills/blob/main/skills/social/references/ship-post.md) reference of social, readable directly, finds actual changes in commits and diffs, confirms the users' earlier difficulty and the change with the developer, then drafts separate X and subreddit versions. Without user reports, do not invent pain points, feedback, growth, revenue, or claims of being several times faster. When nothing new is visible, say so or suggest not posting this time; do not present dependency updates as user outcomes.

### Channel selection

Reuse one update's facts and assets across channels, adapting audience, language, and format to each. Covers, illustrations, posters, carousels, and video: [capability combinations by deliverable](visual-interaction.md#combine-capabilities-by-deliverable); asset-only tasks can start there.

| Channel | Content guidance | Production and publication |
| --- | --- | --- |
| Product website | content-strategy for articles and development updates; copywriting for page value and CTAs | [Interface design and aesthetics](visual-interaction.md#interface-design-and-aesthetics) |
| WeChat Official Account | content-strategy, adapted to Chinese long-form reading | baoyu-post-to-wechat saves drafts; illustrations: [images and static assets](visual-interaction.md#images-and-static-assets) |
| Xiaohongshu | social, adapted to the platform | [baoyu-xhs-images](visual-interaction.md#images-and-static-assets) for image cards; publishing needs separate capabilities |
| X | social; ship-post for code progress | baoyu-post-to-x fills posts and uploads media |
| YouTube | content-strategy for topics and series | [Video production](visual-interaction.md#video-and-media-production) for demos, explainers, and reuse; uploads need the account and tools |

### WeChat Official Account and X operations

Read only after drafting, when content must actually go to the platform; execution needs the account, tools, and runtime. Report saving, filling, uploading, and publication separately; publication and mass messaging need user authorization.

<!-- skills: JimLiu/baoyu-skills@main dir=skills/{name}/SKILL.md -->
From [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| baoyu-post-to-wechat | Formats Markdown, HTML, or plain-text articles and multi-image posts into Official Account drafts. API: Official Account credentials and IP allowlisting; browser: Chrome and a signed-in session; scripts: Bun or another supported runtime. |
| baoyu-post-to-x | Fills text, images, video, or long-form articles in real Chrome, with browser control chosen by user requirements and available tools. Needs X login (long-form articles need matching account privileges) and Bun or another supported runtime. |

## Websites and landing pages

A website can have several messaging entry points; a landing page serves one explicit purpose. Choose structure and copy here; visual design and implementation: [interface design and aesthetics](visual-interaction.md#interface-design-and-aesthetics); existing Stitch designs: [Stitch](visual-interaction.md#stitch-interface-production).

<!-- skill: mengto/skills@landing-page -->
- **landing-page**: [Source](https://github.com/mengto/skills/blob/main/agent-skills/web-design/landing-page/SKILL.md), [Skill page](https://skills.sh/mengto/skills/landing-page). Page purpose, audience, core value, hero, information order, visual evidence, and CTAs; classic, narrative, minimal, or comparison structure by message.

## Conversion tracking and marketing tasks

Work from actual pages, traffic, events, and execution conditions; judge effects by sample size, observation window, and attribution definition. Tracking code: [development and quality](development.md).

<!-- skills: coreyhaines31/marketingskills@main dir=skills/{name}/SKILL.md -->
From [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| cro | Value proposition, headlines, CTAs, hierarchy, evidence, objections, and process friction. |
| analytics | Tracking plans, events, UTM, GA4/GTM/PostHog/Mixpanel, and data quality. |
| marketing-loops | Scheduled or event-triggered marketing tasks; needs an execution environment. |

## Name compatibility

`product-marketing-context` → `product-marketing`; `social-content` → `social`; `free-tool-strategy` → `free-tools`; `launch-strategy` → `launch`; `page-cro` → `cro`; `analytics-tracking` → `analytics`.
