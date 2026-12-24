# Visual design and interaction

If only existing examples, templates, icons, fonts, or media are needed, go directly to [visual references and assets](resources/visual.md) without loading production skills. Website purpose, copy, and distribution: [acquisition and conversion](acquisition.md); troubleshooting and general testing: [development and quality](development.md).

## Start from a concrete reference

When no approved page, component, or work covers the task, find a viewable reference through [visual references and assets](resources/visual.md); reference-only requests end with delivering it. Then take the matching workflow: [reference-design-contract](#reference-analysis-and-design-handoff) for reusable design constraints and handoff, [impeccable](#interface-design-and-aesthetics) to implement or refine UI against an approved design, [imagegen](#images-and-static-assets) for raster images, [hyperframes](#video-and-media-production) for a new video in a reference's style, or [reverse-any-video](#video-and-media-production) to rebuild a reference video. Read its task-specific references and follow its methods and stopping conditions. Keep the reference at hand, and describe what it does not establish as adaptations or unknowns.

## Select capabilities by deliverable

Choose a lead guide by target artifact, reference, existing implementation, and available tools; fill independent gaps with supporting skills.

### Combine capabilities by deliverable

| Deliverable | Example combination |
| --- | --- |
| Functional pages: tools, forms, settings, dashboards, editors | impeccable or frontend-design within the existing design system; Emil or GSAP for state feedback; image generation or algorithmic-art for illustrations, empty states, and visualizations. Keep real-data, loading, empty, error, and keyboard behavior; verify with [development and quality](development.md). |
| Static pages: websites, landing pages, portfolios, articles, events | impeccable or frontend-design; imagegen or baoyu-image-gen for hero images; canvas-design for static composition; algorithmic-art or gsap-scrolltrigger for particles, scroll, and parallax; Remotion or HyperFrames for video. Structure and copy: [acquisition and conversion](acquisition.md). |
| Social assets: covers, posters, carousels, demos, short videos | Image generation, canvas-design, and baoyu skills for stills; Remotion or HyperFrames for videos from real product screens and assets; algorithmic-art and GSAP for generative motion. Topics and platforms: [channel selection](acquisition.md#channel-selection). |

Across media, keep the brand and real product assets; adapt composition, ratio, text density, and pacing. Check the deliverable itself: pages for responsiveness, operable states, and motion fallbacks; images for size, cropping, and legibility; video for the export, audio sync, and first and last frames. Keep the editable sources or generation parameters the user needs, and give preview and final-file locations.

### Asset selection principles

Say what each reference contributes: composition, typography, color, density, or motion rhythm. Payment, accounts, downloads, and license scope depend on the item. Prefer assets compatible with the current stack; choosing a reference does not migrate frameworks.

## Production guidance

### Reference analysis and design handoff

<!-- skill: nexu-io/open-design@reference-design-contract -->
- **reference-design-contract**: [Source](https://github.com/nexu-io/open-design/blob/main/skills/reference-design-contract/SKILL.md), [Skill page](https://skills.sh/nexu-io/open-design/reference-design-contract). Turns screenshots, URLs, or brand material into `DESIGN.md`, `design-contract.md`, and `implementation-handoff.md`. Needs file writing; use when a reusable handoff is worth three documents; implementation and verification use the production guides.

### Interface design and aesthetics

<!-- skills: anthropics/skills@main dir=skills/{name}/SKILL.md -->
From [anthropics/skills](https://github.com/anthropics/skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| frontend-design | Distinctive new interfaces and public websites, shaped by the reference and product context. |
| theme-factory | Color and typography themes for slides, documents, reports, and HTML. |

<!-- skill: nextlevelbuilder/ui-ux-pro-max-skill@ui-ux-pro-max -->
- **ui-ux-pro-max**: [Source](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md), [Skill page](https://skills.sh/nextlevelbuilder/ui-ux-pro-max-skill/ui-ux-pro-max). Styles, palettes, font pairings, and chart and stack data for a design basis; read data through its reference and CSV paths.

<!-- skill: pbakaus/impeccable@impeccable -->
- **impeccable**: [Source](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/SKILL.md), [Skill page](https://skills.sh/pbakaus/impeccable/impeccable). Design, review, and polish. With an approved comp, read [reference-comp implementation](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/new-work-comp.md) and [new work and finishing](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/new-work.md); local refinement uses `critique` or `polish`, other tasks the matching branch. Meet the branch's tool and reviewer requirements; report model reviews and engine checks separately.

<!-- skill: leonxlnx/taste-skill@design-taste-frontend -->
- **design-taste-frontend / Taste Skill**: [Source](https://github.com/leonxlnx/taste-skill/blob/main/skills/taste-skill/SKILL.md), [Skill page](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend). Concept-led websites, landing pages, and showcases with in-browser checks; source directory `skills/taste-skill`. The project brief overrides its style.

<!-- skill: emilkowalski/skills@emil-design-eng -->
- **emil-design-eng**: [Source](https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md), [Skill page](https://skills.sh/emilkowalski/skills/emil-design-eng). Interface feel in the product: feedback, states, springs, interruption, perceived performance; animation alone: [motion and interaction](#motion-and-interaction).

<!-- skill: vercel-labs/agent-skills@web-design-guidelines -->
- **web-design-guidelines**: [Source](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md), [Skill page](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines). Reviews interfaces against Vercel's [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md).

<!-- skills: ibelick/skills@main dir=skills/{name}/SKILL.md -->
From [ibelick/skills](https://github.com/ibelick/skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| baseline-ui | Baseline conventions for interface implementation. |
| fixing-metadata | Page metadata issues. |

<!-- skill: addyosmani/web-quality-skills@accessibility -->
- **accessibility**: [Source](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md), [Skill page](https://skills.sh/addyosmani/web-quality-skills/accessibility). Keyboard, focus, semantics, names, screen readers, and contrast, for found issues or deeper checks after a web-design-guidelines review. Verify on real pages with automated and manual checks; a tool score is not an accessibility conclusion. Browser tests: [testing and verification](development.md#testing-and-verification).

#### Stitch interface production

Prompt and design guidance work as text; generating, editing, and exporting need Stitch tools and project access. `react:components` is `stitch::react-components`.

<!-- skills: google-labs-code/stitch-skills@main dir=plugins/{path}/SKILL.md -->
From [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills), at `plugins/{path}/SKILL.md` on `main`:

| Skill | Path | Use |
| --- | --- | --- |
| stitch::generate-design | `stitch-design/skills/generate-design` | Generates, edits, or varies interfaces from text, images, or mockups; business logic is implemented separately. |
| enhance-prompt | `stitch-utilities/skills/enhance-prompt` | Turns UI descriptions into Stitch prompts with layout, style, components, and design tokens. |
| design-md | `stitch-utilities/skills/design-md` | Derives a semantic design system from a Stitch project. |
| stitch::react-components | `stitch-build/skills/react-components` | Converts Stitch designs into modular Vite/React components or syncs existing ones. |
| stitch-loop | `stitch-utilities/skills/stitch-loop` | Iterative site building in Stitch, when the user chooses it. |

### Images and static assets

Choose raster, composed image, SVG or code graphics, or editable UI by the actual artifact: a pictured interface is not an implemented product. baoyu skills need their backend, credentials, and script runtime.

<!-- skill: openai/skills@imagegen -->
- **imagegen**: [Source](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md), [Skill page](https://skills.sh/openai/skills/imagegen). Raster generation and editing, including reference variants and transparent assets. Prefer the host's image tool; the CLI fallback needs an explicit user request and API credentials. Visual inspection is not pixel-difference acceptance.

<!-- skill: anthropics/skills@canvas-design -->
- **canvas-design**: [Source](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md), [Skill page](https://skills.sh/anthropics/skills/canvas-design). Concept-first static PNG/PDF works such as posters and low-text designs; not for websites.

<!-- skills: JimLiu/baoyu-skills@main dir=skills/{name}/SKILL.md -->
From [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| baoyu-image-gen | API image generation and editing, for multiple providers or batch work. |
| baoyu-cover-image | Reusable cover styles by type, palette, mood, and ratio. |
| baoyu-infographic | Diagrams laid out by information structure. |
| baoyu-xhs-images | Image-card sequences for Chinese content, Xiaohongshu, or carousels. |
| baoyu-slide-deck | Slide images from content and an outline. Never present them as editable source files; when an editable presentation is required, check the actual output and choose a suitable capability. |
| baoyu-article-illustrator | Article illustrations; add only when requested. |
| baoyu-comic | Comic-style explanations and story scenes. |

### Motion and interaction

Emil for component feedback and interruption; motion-design for rhythm and choreography; GSAP for timelines, scroll, and SVG; algorithmic-art for particles; threejs for interactive 3D. Match intensity to the use; cover responsiveness, interruption, mobile, and reduced motion. For GSAP, read only the module needed.

<!-- skills: greensock/gsap-skills@main dir=skills/{name}/SKILL.md -->
From [greensock/gsap-skills](https://github.com/greensock/gsap-skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| gsap-core | Tweens, transforms, easing, and stagger. |
| gsap-timeline | Timelines and multi-step choreography. |
| gsap-scrolltrigger | Scroll triggers, pin, scrub, parallax, and horizontal scrolling. |
| gsap-react | React usage and cleanup. |
| gsap-plugins | Flip, Draggable, SplitText, SVG, and other plugins. |
| gsap-performance | Performance and implementation issues. |
| gsap-utils | Utility functions. |
| gsap-frameworks | Use in other frameworks. |

<!-- skill: lottiefiles/motion-design-skill@motion-design -->
- **motion-design**: [Source](https://github.com/LottieFiles/motion-design-skill/blob/main/skills/motion-design/SKILL.md), [Skill page](https://skills.sh/lottiefiles/motion-design-skill/motion-design). Motion personality, timing, easing, and choreography; design guidance, not a Lottie file.

<!-- skills: emilkowalski/skills@main dir=skills/{name}/SKILL.md -->
From [emilkowalski/skills](https://github.com/emilkowalski/skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| animate | Implements a requested animation, including curves, duration, and interruption. |
| review-animations | Reviews existing animations. |
| improve-animations | When the user asks to systematically improve existing animations. |
| animation-performance | Animation performance. |

<!-- skill: anthropics/skills@algorithmic-art -->
- **algorithmic-art**: [Source](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md), [Skill page](https://skills.sh/anthropics/skills/algorithmic-art). p5.js generative art such as particles and flow fields, as an HTML/JS viewer for experiments and showcase backgrounds.

<!-- skill: mengto/skills@threejs -->
- **threejs**: [Source](https://github.com/mengto/skills/blob/main/agent-skills/web-design/threejs/SKILL.md), [Skill page](https://skills.sh/mengto/skills/threejs). Web 3D such as interactive heroes and model loading; weigh asset and performance costs.

<!-- skill: ibelick/skills@fixing-motion-performance -->
- **fixing-motion-performance**: [Source](https://github.com/ibelick/skills/blob/main/skills/fixing-motion-performance/SKILL.md), [Skill page](https://skills.sh/ibelick/skills/fixing-motion-performance). Diagnoses and fixes animation performance.

### Video and media production

Programmatic video for precise UI and text; an available media backend for generated clips and audio. Keep existing video projects; for a new one, choose Remotion for React reuse or HyperFrames for HTML/GSAP, given the available rendering environment. In delivery, distinguish source, previews, static covers, and exported video. Before generating, check the selected tool, credentials, and costs.

<!-- skill: coreyhaines31/marketingskills@video -->
- **video**: [Source](https://github.com/coreyhaines31/marketingskills/blob/main/skills/video/SKILL.md), [Skill page](https://skills.sh/coreyhaines31/marketingskills/video). Product demos, explainers, website and YouTube videos, and long-to-short clips; picks recording, programmatic, generated, or avatar methods from existing material. Topics and distribution: [acquisition and conversion](acquisition.md#content-distribution-and-building-in-public).

<!-- skills: remotion-dev/skills@main dir=skills/{name}/SKILL.md -->
From [remotion-dev/skills](https://github.com/remotion-dev/skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| remotion-best-practices | Routing entry to Remotion subskills and references. |
| remotion-create | New composition or video project. |
| remotion-render | Render video and stills. |
| remotion-studio | Preview and Studio. |
| remotion-captions | Captions. |
| remotion-markup | React video layouts and elements. |
| remotion-interactivity | Editable, selectable elements in Studio. |
| remotion-multimedia | Trimming, cropping, and media information. |
| remotion-maps | Maps, routes, and geographic videos. |
| remotion-saas | Video applications or video SaaS. |
| remotion-docs | Current APIs. |
| remotion-upgrade | Upgrade an existing project. |
| remotion-license | License and cost conditions for the intended use. |

<!-- skills: heygen-com/hyperframes@main dir=skills/{name}/SKILL.md -->
From [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| hyperframes | HTML and GSAP video with captions, audio, and parameterized rendering. For reference-informed video, read [look](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/look.md) for style and [review](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/review.md) for frame checks and repairs. Needs its CLI, media tools, and renderer; check account and cost conditions per feature. |
| reverse-any-video | Rebuilds a supplied video as an editable HyperFrames project. Needs HyperFrames Pro, account access, the CLI, and media tools, plus any generation the source requires. Follow its [start and handoff guidance](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/references/start.md) and bounded repair loop; report approximations and remaining differences. |
| media-use | Finds or generates images, audio, voiceovers, avatars, transcripts, cutouts, and grading. Some features are local; others need HeyGen login, credits, or payment: check each against the environment and user scope. Image generation is not video-timeline rendering. |
| remotion-to-hyperframes | Migrate a Remotion project to HyperFrames. |

<!-- skills: fal-ai-community/skills@main dir=skills/{name}/SKILL.md -->
From [fal-ai-community/skills](https://github.com/fal-ai-community/skills), at `skills/{name}/SKILL.md` on `main`:

| Skill | Use |
| --- | --- |
| fal-video-generation | Clip generation and transformation, such as image animation, extension, and frame-rate upconversion; needs the model, endpoint, and a calling tool. |
| genmedia | Terminal model discovery, schemas, uploads, and runs; needs the CLI and service credentials. |
| fal-media | Media entry for its MCP host; do not assume it is available. |

