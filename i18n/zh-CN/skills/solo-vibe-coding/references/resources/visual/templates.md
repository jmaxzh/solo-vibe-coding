# 模板与组件

用于整站、页面区块及可修改源码；模板的素材、字体和平台依赖按具体条目核对。

## 整站与区块

<!-- resource: https://www.framer.com/marketplace/templates/ -->
### Framer Marketplace
- [模板入口](https://www.framer.com/marketplace/templates/)：软件、AI、SaaS、作品集、代理商、电商等完整网站模板；免费与付费混合。
- AI：选具体模板的预览页面和截图，明确参考的字体、首屏、区块和动画；在 Framer 内可使用对应编辑能力。平台模板不等于可直接用于现有 React 仓库的全部源码。
- 带设计系统或技能的 Agent Templates 可用于辅助编辑，具体能力以条目与平台访问权限为准。

<!-- resource: https://webflow.com/templates -->
### Webflow Templates
- [模板入口](https://webflow.com/templates)：大量行业整站模板，含免费分类、营销页、个人站与 CMS 等。
- AI：参考完整站点、响应式与动态效果，或在用户选择的 Webflow 环境编辑。不要把公开 demo 的可浏览性推断为可下载付费模板。

<!-- resource: https://astro.build/themes/ -->
### Astro Themes
- [主题入口](https://astro.build/themes/)：官网、博客、作品集、文档与内容站，免费与商业主题并存。
- AI：选择与需求相符且源码可获取的主题，沿 GitHub/仓库入口读取真实文件、许可证和技术栈，检查具体主题的实现质量。

<!-- resource: https://21st.dev/ -->
### 21st.dev
- [入口](https://21st.dev/)：社区组件、模板、主题、首屏、Shader、背景、图标与应用案例，带预览、来源和面向 AI 的复制提示。
- AI：选具体条目，把提示词、源码或 registry 信息交给当前模型；优先解释如何适配已有主题。
- 获取：免费入口与付费或会员能力按具体条目判断。

<!-- skill: 21st-dev/skill@21st -->
- 可选目录指导：[21st](https://github.com/21st-dev/skill/blob/main/skills/21st/SKILL.md)，[技能页](https://skills.sh/21st-dev/skill/21st)；原名 `21st-cli-use`。查找现成组件、主题或模板时，结合已有 CLI 或等效的已连接目录工具使用其 `find` 搜索与获取指导。CLI 访问需要登录或 API Key，源码获取受额度限制。该 Skill 也覆盖生成，参考检索使用已有目录条目。

<!-- resource: https://www.shadcnblocks.com/ -->
### Shadcnblocks
- [入口](https://www.shadcnblocks.com/)：大量 Hero、Feature、Pricing、Bento、导航、应用壳和其他响应式区块，另有整站模板与组件。
- AI：使用具体区块源码或 Shadcn CLI/registry 对接，通常面向 React、Tailwind、shadcn/ui，整站模板还覆盖 Next.js / Astro。
- 获取：免费资源与 Pro 内容并存，按具体区块或模板获取源码。

<!-- resource: https://ui.shadcn.com/blocks -->
### shadcn/ui Blocks 与 Registry
- [官方 Blocks](https://ui.shadcn.com/blocks)：Dashboard、侧栏、表格、图表、登录注册等可复制源码区块；官方页面明确为免费开源。
- AI：读取具体预览和文件，在项目中适配；[Registry 文档](https://ui.shadcn.com/docs/registry) 可用于理解代码分发与地址。Registry 能分发的不只有组件，也可能有页面、主题、配置或其他文件，取用前看实际内容。
- 它是组件与规范来源，不会自动决定项目的审美方向；相应的设计判断可用界面任务指南补足。

<!-- resource: https://cruip.com/ -->
### Cruip
- [入口](https://cruip.com/)：整体风格较完整的营销、SaaS 与 Dashboard 模板，覆盖 Next.js、Astro 和 Tailwind 等。
- AI：有权获取模板后读真实源码，沿用其设计系统扩展；主要为付费模板，个别免费资源看具体条目。

<!-- resource: https://tailwindcss.com/plus/templates -->
### Tailwind Plus
- [模板入口](https://tailwindcss.com/plus/templates)：Tailwind 的商业网站模板来源。
- AI：在已有购买与授权访问时读取模板源码，提取布局与组件并适配现有项目；访问受限时可使用可获取的预览作视觉参考。

## 免费组件库

<!-- resource: https://www.hyperui.dev/ -->
### HyperUI
- [入口](https://www.hyperui.dev/)：纯 HTML 的 Tailwind CSS v4 组件，覆盖应用界面与营销页面，不少带深色模式；适合不想增加组件依赖的项目。
- AI 用法：[llms.txt](https://www.hyperui.dev/llms.txt) 列出全部页面，每页在原路径后加 `.md` 即为 Markdown 版；另有 MCP 服务 `https://hyperui.dev/mcp`。
- 获取：免费，MIT（[源码](https://github.com/markmead/hyperui)），无须登录。

<!-- resource: https://flowbite.com/ -->
### Flowbite
- [入口](https://flowbite.com/)：带 JavaScript 交互的 Tailwind CSS 组件，如弹窗、下拉菜单、日期选择；适合不用 React 的交互页面。
- AI 用法：站点拒绝脚本请求，改读 [GitHub 源码](https://github.com/themesberg/flowbite)及其 README。
- 获取：核心库为 MIT；Figma 设计系统与完整 Blocks 属于付费的 Flowbite Pro。

<!-- resource: https://daisyui.com/ -->
### daisyUI
- [入口](https://daisyui.com/)：Tailwind CSS 插件，提供组件类名与可切换主题，不依赖 JavaScript 框架；第 5 版需要 Tailwind CSS 4。
- AI 用法：[llms.txt](https://daisyui.com/llms.txt) 含完整类名说明。其中要求代理在所有界面工作中使用 daisyUI，只在已选用 daisyUI 的项目中遵循。
- 获取：库本身免费，MIT（[源码](https://github.com/saadeghi/daisyui)）；官方 [Blueprint MCP](https://daisyui.com/blueprint/) 需购买许可。

<!-- resource: https://coss.com/ui -->
### coss ui
- [入口](https://coss.com/ui)：基于 Base UI 与 Tailwind CSS 的 React 组件，另有表单、表格等组合好的 particles；前身为 Origin UI。适合希望自己持有代码的应用界面。
- AI 用法：[llms.txt](https://coss.com/ui/llms.txt) 为每个组件提供 Markdown 页面链接。
- 获取：免费，MIT（[源码](https://github.com/cosscom/ui)），无须登录。

## 邮件模板

<!-- resource: https://react.email/templates -->
### React Email Templates
- [入口](https://react.email/templates)：用 React 组件编写的欢迎、验证、登录码、重置密码、收据与通知邮件。
- AI 用法：[Markdown 列表](https://react.email/templates.md)给出每个模板的预览与源码链接；[llms.txt](https://react.email/llms.txt) 介绍整个库。
- 获取：免费，MIT（[源码](https://github.com/resend/react-email)）。社区模板仿制了其他公司的邮件，使用时须换掉名称、标志与文案。
