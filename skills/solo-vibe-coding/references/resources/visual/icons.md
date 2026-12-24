# Icons, logos, emoji, and avatars

Prioritize the primary existing icon family, keeping grid, size, stroke width, weight, and visual balance consistent. Distinguish UI icons, brand marks, and animated icons.

## Interface icons

<!-- resource: https://lucide.dev/ -->
### Lucide
- [Entry](https://lucide.dev/); [source](https://github.com/lucide-icons/lucide). Consistent outline SVGs with adjustable size, color, and stroke width, supporting multiple stacks and selective imports.
- AI documentation: [llms.txt](https://lucide.dev/llms.txt), [llms-full.txt](https://lucide.dev/llms-full.txt). Provide specific icon names and actual package interfaces, avoiding invented exports.
- Access: free and open source, ISC; see separate brand guidance for brand-mark usage.

<!-- resource: https://phosphoricons.com/ -->
### Phosphor Icons
- [Entry](https://phosphoricons.com/); [React source](https://github.com/phosphor-icons/react). Multiple weights, fills, and duotone treatments for more distinctive products and visual content.
- AI: use concrete icon names, weight, and source interfaces. React uses the official `@phosphor-icons/react` package; consult the corresponding version's documentation for interfaces.
- Access: an open-source icon system; check the actual package and asset descriptions. Read the official repository when the website depends on JavaScript.

<!-- resource: https://tabler.io/icons -->
### Tabler Icons
- [Entry](https://tabler.io/icons); [source](https://github.com/tabler/tabler-icons). Outline and filled icons with multiple integrations for feature-rich tools and admin interfaces.
- AI: use specific SVGs, sprites, or component source, aligning grid, stroke, and color.
- Access: icon source is free and open source, MIT; packaged formats and paid bundles for other site products are separate offerings.

<!-- resource: https://icon-sets.iconify.design/ -->
### Iconify
- [Icon-set search](https://icon-sets.iconify.design/); [framework documentation](https://iconify.design/); [source](https://github.com/iconify/iconify). Aggregates many icon families for name-based search and comparison.
- AI: provide real set prefixes and icon names, using corresponding SVGs or components. Compare styles first, then settle on one system.
- Access: follow the displayed license for the specific icon set; do not apply one asset license to the whole aggregation.

<!-- resource: https://lucide-animated.com/ -->
### Lucide Animated
- [Entry](https://lucide-animated.com/); [source](https://github.com/pqoqubbw/icons). Copyable Lucide + Motion React animated icons for buttons, hover, and state feedback.
- AI: [llms.txt](https://lucide-animated.com/llms.txt), [full documentation](https://lucide-animated.com/llms-full.txt), [icon catalog](https://lucide-animated.com/icons/llms.txt), and [skill.md](https://lucide-animated.com/skill.md), plus a `/mcp` entry point. Skill instructions can be read remotely; an MCP connection is a separate capability and is not available merely because documentation was read.
- Access: MIT open source; source or registry use must match the actual technology stack.

<!-- resource: https://heroicons.com/ -->
### Heroicons
- [Entry](https://heroicons.com/); [official source](https://github.com/tailwindlabs/heroicons). SVG icons maintained by the Tailwind authors, with React / Vue interfaces and a Figma entry point, MIT open source.
- AI: select matching sizes and styles, use official exports, and avoid mixing existing icon families without a reason.

## Brand logos

<!-- resource: https://simpleicons.org/ -->
### Simple Icons
- [Entry](https://simpleicons.org/); [source](https://github.com/simple-icons/simple-icons). Technology and commercial brand SVG marks for stack, integration, and developer-tool pages.
- AI: select actual brand entries and preserve official shapes and color information; brand marks differ from ordinary generic UI icons.

<!-- resource: https://svgl.app/ -->
### SVGL
- [Entry](https://svgl.app/): SVG logos of technology products and brands, many in color with light, dark, or wordmark variants; use it for integration, stack, and customer logos.
- AI usage: the [API](https://svgl.app/docs/api) searches and returns SVG code without a key; it is rate limited, so cache results. [Source](https://github.com/pheralb/svgl).
- Access: free, no login; the repository is MIT, while each logo follows its brand's usage rules.

## Emoji and avatars

<!-- resource: https://github.com/microsoft/fluentui-emoji -->
### Fluent Emoji
- [Repository](https://github.com/microsoft/fluentui-emoji): Microsoft's emoji set as image files; use it for feature lists, empty states, and social images that need a consistent emoji style.
- AI usage: take files directly from the repository's `assets` directory.
- Access: free, MIT, no login.

<!-- resource: https://www.dicebear.com/ -->
### DiceBear
- [Entry](https://www.dicebear.com/): generates SVG avatars from a seed, with the same seed always giving the same avatar; use it for default user avatars and demo data.
- AI usage: [llms.txt](https://www.dicebear.com/llms.txt) covers the libraries, HTTP API, and MCP server.
- Access: the code is MIT; [each style has its own license](https://www.dicebear.com/licenses/), some requiring attribution. The hosted API is for non-commercial use only; commercial projects use a library or self-host.
