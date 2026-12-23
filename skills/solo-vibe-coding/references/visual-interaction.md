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

<!-- skill: anthropics/skills@frontend-design -->
- **frontend-design**: [Source](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md), [Skill page](https://skills.sh/anthropics/skills/frontend-design). Distinctive new interfaces and public websites, shaped by the reference and product context.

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

<!-- skill: anthropics/skills@theme-factory -->
- **theme-factory**: [Source](https://github.com/anthropics/skills/blob/main/skills/theme-factory/SKILL.md), [Skill page](https://skills.sh/anthropics/skills/theme-factory). Color and typography themes for slides, documents, reports, and HTML.

<!-- skill: anthropics/skills@web-artifacts-builder -->
- **web-artifacts-builder**: [Source](https://github.com/anthropics/skills/blob/main/skills/web-artifacts-builder/SKILL.md), [Skill page](https://skills.sh/anthropics/skills/web-artifacts-builder). Complex Claude HTML artifacts with state or routing; adapt its packaging to the host. Do not move repository pages into an artifact environment to use it.

<!-- skill: ibelick/skills@baseline-ui -->
- **baseline-ui**: [Source](https://github.com/ibelick/skills/blob/main/skills/baseline-ui/SKILL.md). Baseline conventions for interface implementation.

<!-- skill: addyosmani/web-quality-skills@accessibility -->
- **accessibility**: [Source](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md), [Skill page](https://skills.sh/addyosmani/web-quality-skills/accessibility). Keyboard, focus, semantics, names, screen readers, and contrast, for found issues or deeper checks after a web-design-guidelines review. Verify on real pages with automated and manual checks; a tool score is not an accessibility conclusion. Browser tests: [testing and verification](development.md#testing-and-verification).

<!-- skill: ibelick/skills@fixing-metadata -->
- **fixing-metadata**: [Source](https://github.com/ibelick/skills/blob/main/skills/fixing-metadata/SKILL.md). Page metadata issues.

<!-- skill: anthropics/skills@brand-guidelines -->
- **brand-guidelines**: [Source](https://github.com/anthropics/skills/blob/main/skills/brand-guidelines/SKILL.md). Anthropic's brand only; general project themes use theme-factory or the guides above.

#### Stitch interface production

Source: [Google Labs Stitch Skills](https://github.com/google-labs-code/stitch-skills). Prompt and design guidance work as text; generating, editing, and exporting need Stitch tools and project access. `react:components` is `stitch::react-components`.

<!-- skill: google-labs-code/stitch-skills@stitch::generate-design -->
- **stitch::generate-design**: [Source](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-design/skills/generate-design/SKILL.md), [Skill page](https://skills.sh/google-labs-code/stitch-skills/stitch::generate-design). Generates, edits, or varies interfaces from text, images, or mockups; business logic is implemented separately.

<!-- skill: google-labs-code/stitch-skills@enhance-prompt -->
- **enhance-prompt**: [Source](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-utilities/skills/enhance-prompt/SKILL.md), [Skill page](https://skills.sh/google-labs-code/stitch-skills/enhance-prompt). Turns UI descriptions into Stitch prompts with layout, style, components, and design tokens.

<!-- skill: google-labs-code/stitch-skills@design-md -->
- **design-md**: [Source](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-utilities/skills/design-md/SKILL.md), [Skill page](https://skills.sh/google-labs-code/stitch-skills/design-md). Derives a semantic design system from a Stitch project.

<!-- skill: google-labs-code/stitch-skills@stitch::react-components -->
- **stitch::react-components**: [Source](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-build/skills/react-components/SKILL.md), [Skill page](https://skills.sh/google-labs-code/stitch-skills/stitch::react-components). Converts Stitch designs into modular Vite/React components or syncs existing ones.

<!-- skill: google-labs-code/stitch-skills@stitch-loop -->
- **stitch-loop**: [Source](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-utilities/skills/stitch-loop/SKILL.md), [Skill page](https://skills.sh/google-labs-code/stitch-skills/stitch-loop). Iterative site building in Stitch, when the user chooses it.

### Images and static assets

Choose raster, composed image, SVG or code graphics, or editable UI by the actual artifact: a pictured interface is not an implemented product. baoyu skills come from [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) and need their backend, credentials, and script runtime.

<!-- skill: openai/skills@imagegen -->
- **imagegen**: [Source](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md), [Skill page](https://skills.sh/openai/skills/imagegen). Raster generation and editing, including reference variants and transparent assets. Prefer the host's image tool; the CLI fallback needs an explicit user request and API credentials. Visual inspection is not pixel-difference acceptance.

<!-- skill: anthropics/skills@canvas-design -->
- **canvas-design**: [Source](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md), [Skill page](https://skills.sh/anthropics/skills/canvas-design). Concept-first static PNG/PDF works such as posters and low-text designs; not for websites.

<!-- skill: jimliu/baoyu-skills@baoyu-image-gen -->
- **baoyu-image-gen**: [Source](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-image-gen/SKILL.md), [Skill page](https://skills.sh/jimliu/baoyu-skills/baoyu-image-gen). API image generation and editing, for multiple providers or batch work.

<!-- skill: jimliu/baoyu-skills@baoyu-cover-image -->
- **baoyu-cover-image**: [Source](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-cover-image/SKILL.md), [Skill page](https://skills.sh/jimliu/baoyu-skills/baoyu-cover-image). Reusable cover styles by type, palette, mood, and ratio.

<!-- skill: jimliu/baoyu-skills@baoyu-infographic -->
- **baoyu-infographic**: [Source](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-infographic/SKILL.md), [Skill page](https://skills.sh/jimliu/baoyu-skills/baoyu-infographic). Diagrams laid out by information structure.

<!-- skill: jimliu/baoyu-skills@baoyu-xhs-images -->
- **baoyu-xhs-images**: [Source](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/SKILL.md), [Skill page](https://skills.sh/jimliu/baoyu-skills/baoyu-xhs-images). Image-card sequences for Chinese content, Xiaohongshu, or carousels.

<!-- skill: jimliu/baoyu-skills@baoyu-slide-deck -->
- **baoyu-slide-deck**: [Source](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-slide-deck/SKILL.md), [Skill page](https://skills.sh/jimliu/baoyu-skills/baoyu-slide-deck). Slide images from content and an outline. Never present them as editable source files; when an editable presentation is required, check the actual output and choose a suitable capability.

<!-- skill: jimliu/baoyu-skills@baoyu-article-illustrator -->
- **baoyu-article-illustrator**: [Source](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-article-illustrator/SKILL.md). Article illustrations; add only when requested.

<!-- skill: jimliu/baoyu-skills@baoyu-comic -->
- **baoyu-comic**: [Source](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-comic/SKILL.md). Comic-style explanations and story scenes.

### Motion and interaction

Emil for component feedback and interruption; motion-design for rhythm and choreography; GSAP for timelines, scroll, and SVG; algorithmic-art for particles; threejs for interactive 3D. Match intensity to the use; cover responsiveness, interruption, mobile, and reduced motion. Official GSAP skills come from [greensock/gsap-skills](https://github.com/greensock/gsap-skills); read only the module needed.

<!-- skill: greensock/gsap-skills@gsap-core -->
- **[gsap-core](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-core/SKILL.md)**: Tweens, transforms, easing, and stagger; [skill page](https://skills.sh/greensock/gsap-skills/gsap-core).

<!-- skill: greensock/gsap-skills@gsap-timeline -->
- **[gsap-timeline](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-timeline/SKILL.md)**: Timelines and multi-step choreography.

<!-- skill: greensock/gsap-skills@gsap-scrolltrigger -->
- **[gsap-scrolltrigger](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-scrolltrigger/SKILL.md)**: Scroll triggers, pin, scrub, parallax, and horizontal scrolling; [skill page](https://skills.sh/greensock/gsap-skills/gsap-scrolltrigger).

<!-- skill: greensock/gsap-skills@gsap-react -->
- **[gsap-react](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-react/SKILL.md)**: React usage and cleanup.

<!-- skill: greensock/gsap-skills@gsap-plugins -->
- **[gsap-plugins](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-plugins/SKILL.md)**: Flip, Draggable, SplitText, SVG, and other plugins.

<!-- skill: greensock/gsap-skills@gsap-performance -->
- **[gsap-performance](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-performance/SKILL.md)**: Performance and implementation issues.

<!-- skill: greensock/gsap-skills@gsap-utils -->
- **[gsap-utils](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-utils/SKILL.md)**: Utility functions.

<!-- skill: greensock/gsap-skills@gsap-frameworks -->
- **[gsap-frameworks](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-frameworks/SKILL.md)**: Use in other frameworks.

<!-- skill: lottiefiles/motion-design-skill@motion-design -->
- **motion-design**: [Source](https://github.com/LottieFiles/motion-design-skill/blob/main/skills/motion-design/SKILL.md), [Skill page](https://skills.sh/lottiefiles/motion-design-skill/motion-design). Motion personality, timing, easing, and choreography; design guidance, not a Lottie file.

<!-- skill: emilkowalski/skills@animate -->
- **animate**: [Source](https://github.com/emilkowalski/skills/blob/main/skills/animate/SKILL.md), [Skill page](https://skills.sh/emilkowalski/skills/animate). Implements a requested animation, including curves, duration, and interruption.

<!-- skill: emilkowalski/skills@review-animations -->
- **review-animations**: [Source](https://github.com/emilkowalski/skills/blob/main/skills/review-animations/SKILL.md). Reviews existing animations.

<!-- skill: emilkowalski/skills@improve-animations -->
- **improve-animations**: [Source](https://github.com/emilkowalski/skills/blob/main/skills/improve-animations/SKILL.md). When the user asks to systematically improve existing animations.

<!-- skill: emilkowalski/skills@animation-performance -->
- **animation-performance**: [Source](https://github.com/emilkowalski/skills/blob/main/skills/animation-performance/SKILL.md). Animation performance.

<!-- skill: anthropics/skills@algorithmic-art -->
- **algorithmic-art**: [Source](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md), [Skill page](https://skills.sh/anthropics/skills/algorithmic-art). p5.js generative art such as particles and flow fields, as an HTML/JS viewer for experiments and showcase backgrounds.

<!-- skill: mengto/skills@threejs -->
- **threejs**: [Source](https://github.com/mengto/skills/blob/main/agent-skills/web-design/threejs/SKILL.md), [Skill page](https://skills.sh/mengto/skills/threejs). Web 3D such as interactive heroes and model loading; weigh asset and performance costs.

<!-- skill: mengto/skills@gsap -->
- **gsap (MengTo)**: [Source](https://github.com/mengto/skills/blob/main/agent-skills/web-design/gsap/SKILL.md), [Skill page](https://skills.sh/mengto/skills/gsap). Broad web animation; for GSAP API and framework questions, prefer the official modules.

<!-- skill: ibelick/skills@fixing-motion-performance -->
- **fixing-motion-performance**: [Source](https://github.com/ibelick/skills/blob/main/skills/fixing-motion-performance/SKILL.md), [Skill page](https://skills.sh/ibelick/skills/fixing-motion-performance). Diagnoses and fixes animation performance.

<!-- skill: kylezantos/design-motion-principles@design-motion-principles -->
- **design-motion-principles**: [Source](https://github.com/kylezantos/design-motion-principles/blob/main/skills/design-motion-principles/SKILL.md), [Skill page](https://skills.sh/kylezantos/design-motion-principles/design-motion-principles). A third-party synthesis of the motion practice of Emil, Jakub Krehel, and Jhey Tompkins, not their own skills.

### Video and media production

Programmatic video for precise UI and text; an available media backend for generated clips and audio. Keep existing video projects; for a new one, choose Remotion for React reuse or HyperFrames for HTML/GSAP, given the available rendering environment. Remotion skills come from [remotion-dev/skills](https://github.com/remotion-dev/skills). In delivery, distinguish source, previews, static covers, and exported video. Before generating, check the selected tool, credentials, and costs.

<!-- skill: coreyhaines31/marketingskills@video -->
- **video**: [Source](https://github.com/coreyhaines31/marketingskills/blob/main/skills/video/SKILL.md), [Skill page](https://skills.sh/coreyhaines31/marketingskills/video). Product demos, explainers, website and YouTube videos, and long-to-short clips; picks recording, programmatic, generated, or avatar methods from existing material. Topics and distribution: [acquisition and conversion](acquisition.md#content-distribution-and-building-in-public).

<!-- skill: remotion-dev/skills@remotion-best-practices -->
- **[remotion-best-practices](https://github.com/remotion-dev/skills/blob/main/skills/remotion-best-practices/SKILL.md)**: [Skill page](https://skills.sh/remotion-dev/skills/remotion-best-practices). Routing entry to Remotion subskills and references.

<!-- skill: remotion-dev/skills@remotion-create -->
- **[remotion-create](https://github.com/remotion-dev/skills/blob/main/skills/remotion-create/SKILL.md)**: New composition or video project.

<!-- skill: remotion-dev/skills@remotion-render -->
- **[remotion-render](https://github.com/remotion-dev/skills/blob/main/skills/remotion-render/SKILL.md)**: Render video and stills.

<!-- skill: remotion-dev/skills@remotion-studio -->
- **[remotion-studio](https://github.com/remotion-dev/skills/blob/main/skills/remotion-studio/SKILL.md)**: Preview and Studio.

<!-- skill: remotion-dev/skills@remotion-captions -->
- **[remotion-captions](https://github.com/remotion-dev/skills/blob/main/skills/remotion-captions/SKILL.md)**: Captions.

<!-- skill: remotion-dev/skills@remotion-markup -->
- **[remotion-markup](https://github.com/remotion-dev/skills/blob/main/skills/remotion-markup/SKILL.md)**: React video layouts and elements.

<!-- skill: remotion-dev/skills@remotion-interactivity -->
- **[remotion-interactivity](https://github.com/remotion-dev/skills/blob/main/skills/remotion-interactivity/SKILL.md)**: Editable, selectable elements in Studio.

<!-- skill: remotion-dev/skills@remotion-multimedia -->
- **[remotion-multimedia](https://github.com/remotion-dev/skills/blob/main/skills/remotion-multimedia/SKILL.md)**: Trimming, cropping, and media information.

<!-- skill: remotion-dev/skills@remotion-maps -->
- **[remotion-maps](https://github.com/remotion-dev/skills/blob/main/skills/remotion-maps/SKILL.md)**: Maps, routes, and geographic videos.

<!-- skill: remotion-dev/skills@remotion-saas -->
- **[remotion-saas](https://github.com/remotion-dev/skills/blob/main/skills/remotion-saas/SKILL.md)**: Video applications or video SaaS.

<!-- skill: remotion-dev/skills@remotion-docs -->
- **[remotion-docs](https://github.com/remotion-dev/skills/blob/main/skills/remotion-docs/SKILL.md)**: Current APIs.

<!-- skill: remotion-dev/skills@remotion-upgrade -->
- **[remotion-upgrade](https://github.com/remotion-dev/skills/blob/main/skills/remotion-upgrade/SKILL.md)**: Upgrade an existing project.

<!-- skill: remotion-dev/skills@remotion-license -->
- **[remotion-license](https://github.com/remotion-dev/skills/blob/main/skills/remotion-license/SKILL.md)**: License and cost conditions for the intended use.

<!-- skill: heygen-com/hyperframes@hyperframes -->
- **hyperframes**: [Source](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md), [Skill page](https://skills.sh/heygen-com/hyperframes/hyperframes). HTML and GSAP video with captions, audio, and parameterized rendering. For reference-informed video, read [look](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/look.md) for style and [review](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/review.md) for frame checks and repairs. Needs its CLI, media tools, and renderer; check account and cost conditions per feature.

<!-- skill: heygen-com/hyperframes@reverse-any-video -->
- **reverse-any-video**: [Source](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/SKILL.md), [Skill page](https://skills.sh/heygen-com/hyperframes/reverse-any-video). Rebuilds a supplied video as an editable HyperFrames project. Needs HyperFrames Pro, account access, the CLI, and media tools, plus any generation the source requires. Follow its [start and handoff guidance](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/references/start.md) and bounded repair loop; report approximations and remaining differences.

<!-- skill: heygen-com/hyperframes@media-use -->
- **media-use**: [Source](https://github.com/heygen-com/hyperframes/blob/main/skills/media-use/SKILL.md), [Skill page](https://skills.sh/heygen-com/hyperframes/media-use). Finds or generates images, audio, voiceovers, avatars, transcripts, cutouts, and grading. Some features are local; others need HeyGen login, credits, or payment: check each against the environment and user scope. Image generation is not video-timeline rendering.

<!-- skill: heygen-com/hyperframes@remotion-to-hyperframes -->
- **remotion-to-hyperframes**: [Source](https://github.com/heygen-com/hyperframes/blob/main/skills/remotion-to-hyperframes/SKILL.md). Migrate a Remotion project to HyperFrames.

<!-- skill: fal-ai-community/skills@fal-video-generation -->
- **fal-video-generation**: [Source](https://github.com/fal-ai-community/skills/blob/main/skills/fal-video-generation/SKILL.md), [Skill page](https://skills.sh/fal-ai-community/skills/fal-video-generation). Clip generation and transformation, such as image animation, extension, and frame-rate upconversion; needs the model, endpoint, and a calling tool.

<!-- skill: fal-ai-community/skills@genmedia -->
- **genmedia**: [Source](https://github.com/fal-ai-community/skills/blob/main/skills/genmedia/SKILL.md). Terminal model discovery, schemas, uploads, and runs; needs the CLI and service credentials.

<!-- skill: fal-ai-community/skills@fal-media -->
- **fal-media**: [Source](https://github.com/fal-ai-community/skills/blob/main/skills/fal-media/SKILL.md). Media entry for its MCP host; do not assume it is available.
