# Templates and components

Use for complete sites, page sections, and modifiable source; check assets, fonts, and platform dependencies per template.

## Sites and sections

<!-- resource: https://www.framer.com/marketplace/templates/ -->
### Framer Marketplace
- [Template entry](https://www.framer.com/marketplace/templates/): full-site templates for software, AI, SaaS, portfolios, agencies, commerce, and others; free and paid options mixed.
- AI: select a concrete template preview and screenshots, specifying typography, hero, sections, and animation being referenced; use corresponding editing capabilities inside Framer. A platform template does not imply complete source directly usable in an existing React repository.
- Agent Templates with design systems or skills can assist editing; specific capabilities depend on the item and platform access permissions.

<!-- resource: https://webflow.com/templates -->
### Webflow Templates
- [Template entry](https://webflow.com/templates): many industry-specific complete templates, including free categories, marketing pages, personal sites, and CMS.
- AI: reference complete sites, responsiveness, and motion, or edit in the user-selected Webflow environment. Do not infer that a publicly browsable demo makes a paid template downloadable.

<!-- resource: https://astro.build/themes/ -->
### Astro Themes
- [Theme entry](https://astro.build/themes/): public websites, blogs, portfolios, documentation, and content sites, with free and commercial themes.
- AI: choose a theme suited to the requirement with accessible source, follow its GitHub/repository entry to actual files, license, and stack, and inspect the specific theme's implementation quality.

<!-- resource: https://21st.dev/ -->
### 21st.dev
- [Entry](https://21st.dev/): community components, templates, themes, heroes, shaders, backgrounds, icons, and application examples, with previews, sources, and copyable prompts for AI.
- AI: select a concrete item and provide prompts, source, or registry information to the current model; prioritize explaining adaptation to the existing theme.
- Access: assess free access and paid or member capabilities per item.

<!-- skill: 21st-dev/skill@21st -->
- Optional catalog guidance: [21st](https://github.com/21st-dev/skill/blob/main/skills/21st/SKILL.md), [Skill page](https://skills.sh/21st-dev/skill/21st); formerly `21st-cli-use`. For existing components, themes, or templates, use its `find` search and retrieval guidance with an available CLI or equivalent connected catalog tools. CLI access requires login or an API key, and code retrieval is subject to quotas. The skill also covers generation; reference discovery uses existing catalog items.

<!-- resource: https://www.shadcnblocks.com/ -->
### Shadcnblocks
- [Entry](https://www.shadcnblocks.com/): many Hero, Feature, Pricing, Bento, navigation, app-shell, and other responsive sections, plus complete templates and components.
- AI: use specific block source or Shadcn CLI/registry integration, usually for React, Tailwind, and shadcn/ui; complete templates also cover Next.js / Astro.
- Access: free resources and Pro content coexist; obtain source for the specific section or template.

<!-- resource: https://ui.shadcn.com/blocks -->
### shadcn/ui Blocks and Registry
- [Official Blocks](https://ui.shadcn.com/blocks): copyable source blocks for dashboards, sidebars, tables, charts, authentication, and more; the official page states they are free and open source.
- AI: read specific previews and files and adapt them to the project. [Registry documentation](https://ui.shadcn.com/docs/registry) explains code distribution and addresses. A registry can distribute components, pages, themes, configuration, and other files; inspect actual content before use.
- This is a component and specification source; it does not automatically determine the project's aesthetic direction. Interface-task guidance can supplement the corresponding design judgment.

<!-- resource: https://cruip.com/ -->
### Cruip
- [Entry](https://cruip.com/): cohesive marketing, SaaS, and dashboard templates covering Next.js, Astro, Tailwind, and others.
- AI: after obtaining authorized template access, read actual source and extend the existing design system. Most templates are paid; check individual free resources by item.

<!-- resource: https://tailwindcss.com/plus/templates -->
### Tailwind Plus
- [Template entry](https://tailwindcss.com/plus/templates): a source of commercial Tailwind website templates.
- AI: read template source when purchase and authorized access already exist, extracting layouts/components and adapting them to the existing project. When access is restricted, use available previews as visual references.

## Free component libraries

<!-- resource: https://www.hyperui.dev/ -->
### HyperUI
- [Entry](https://www.hyperui.dev/): Tailwind CSS v4 components in plain HTML for applications and marketing pages, many with dark mode; use it when the project should not add a component dependency.
- AI usage: [llms.txt](https://www.hyperui.dev/llms.txt) lists every page, and each page has a Markdown version at the same path plus `.md`; an MCP server is at `https://hyperui.dev/mcp`.
- Access: free, MIT ([source](https://github.com/markmead/hyperui)), no login.

<!-- resource: https://flowbite.com/ -->
### Flowbite
- [Entry](https://flowbite.com/): Tailwind CSS components with JavaScript behavior such as modals, dropdowns, and date pickers; use it for interactive pages without React.
- AI usage: the site refuses scripts, so read the [GitHub source](https://github.com/themesberg/flowbite) and its README.
- Access: the core library is MIT; the Figma design system and full Blocks collection belong to paid Flowbite Pro.

<!-- resource: https://daisyui.com/ -->
### daisyUI
- [Entry](https://daisyui.com/): a Tailwind CSS plugin with component class names and switchable themes, independent of any JavaScript framework; version 5 requires Tailwind CSS 4.
- AI usage: [llms.txt](https://daisyui.com/llms.txt) holds the full class reference. It tells agents to apply daisyUI to all UI work; follow it only in projects that chose daisyUI.
- Access: the library is free, MIT ([source](https://github.com/saadeghi/daisyui)); the official [Blueprint MCP](https://daisyui.com/blueprint/) needs a paid license.

<!-- resource: https://coss.com/ui -->
### coss ui
- [Entry](https://coss.com/ui): React components built on Base UI and Tailwind CSS, plus assembled "particles" such as forms and tables; formerly Origin UI. Use it for application interfaces whose code you own.
- AI usage: [llms.txt](https://coss.com/ui/llms.txt) links a Markdown page per component.
- Access: free, MIT ([source](https://github.com/cosscom/ui)), no login.

## Email templates

<!-- resource: https://react.email/templates -->
### React Email Templates
- [Entry](https://react.email/templates): welcome, verification, login code, password reset, receipt, and notification emails written as React components.
- AI usage: the [Markdown list](https://react.email/templates.md) links each template's preview and source; [llms.txt](https://react.email/llms.txt) covers the library.
- Access: free, MIT ([source](https://github.com/resend/react-email)). Community templates recreate other companies' emails: replace their names, logos, and copy.
