# 图标、标志、Emoji 与头像

优先沿用主要图标家族，保持网格、大小、线宽、粗细和视觉重量一致；区分 UI 图标、品牌标志和动态图标。

## 界面图标

<!-- resource: https://lucide.dev/ -->
### Lucide
- [入口](https://lucide.dev/)；[源码](https://github.com/lucide-icons/lucide)。统一线性 SVG，可调大小、颜色、线宽，支持多个技术栈与按需引入。
- AI 文档：[llms.txt](https://lucide.dev/llms.txt)、[llms-full.txt](https://lucide.dev/llms-full.txt)。可以给具体图标名和实际包接口，避免模型发明不存在的 export。
- 获取：免费开源，ISC；品牌标志用途另看其品牌说明。

<!-- resource: https://phosphoricons.com/ -->
### Phosphor Icons
- [入口](https://phosphoricons.com/)；[React 源码](https://github.com/phosphor-icons/react)。不同重量、填充与双色等表现，适合更有性格的产品与图文素材。
- AI：用具体图标名、weight 和源码接口，React 使用官方包 `@phosphor-icons/react`，具体接口以对应版本文档为准。
- 获取：开源图标体系，实际包和资产看对应说明。网站依赖 JavaScript 时可读官方仓库。

<!-- resource: https://tabler.io/icons -->
### Tabler Icons
- [入口](https://tabler.io/icons)；[源码](https://github.com/tabler/tabler-icons)。描边与填充，多种集成方式，适合功能丰富的工具与后台。
- AI：具体 SVG、sprite 或组件源码，可统一网格、线宽和色彩。
- 获取：图标源码免费开源、MIT；网站另有打包格式与其他产品付费包，不能混为一谈。

<!-- resource: https://icon-sets.iconify.design/ -->
### Iconify
- [图标集搜索](https://icon-sets.iconify.design/)；[框架文档](https://iconify.design/)；[源码](https://github.com/iconify/iconify)。聚合大量图标家族，适合按名称检索并比较不同体系。
- AI：给出真实图标集前缀与名称，使用对应 SVG 或组件；先比较风格，再固定一个体系。
- 获取：按具体图标集展示的授权使用，不能给整个聚合库套一个统一资产授权。

<!-- resource: https://lucide-animated.com/ -->
### Lucide Animated
- [入口](https://lucide-animated.com/)；[源码](https://github.com/pqoqubbw/icons)。Lucide + Motion 的可复制 React 动态图标，适合按钮、悬停与状态反馈。
- AI：[llms.txt](https://lucide-animated.com/llms.txt)、[完整文档](https://lucide-animated.com/llms-full.txt)、[图标目录](https://lucide-animated.com/icons/llms.txt)、[skill.md](https://lucide-animated.com/skill.md)，并提供 `/mcp` 入口。Skill 文档可直接远程读取；MCP 连接是独立能力，不因读了文档就视作已经可用。
- 获取：MIT 开源，源码或 registry 取用须与实际技术栈匹配。

<!-- resource: https://heroicons.com/ -->
### Heroicons
- [入口](https://heroicons.com/)；[官方源码](https://github.com/tailwindlabs/heroicons)。Tailwind 作者维护的 SVG 图标，有 React / Vue 接口与 Figma 入口，MIT 开源。
- AI：选择相符的大小与样式，沿官方导出使用，不与现有图标家族无理由混用。

## 品牌标志

<!-- resource: https://simpleicons.org/ -->
### Simple Icons
- [入口](https://simpleicons.org/)；[源码](https://github.com/simple-icons/simple-icons)。技术与商业品牌的 SVG 标志，适合技术栈、集成和开发者工具页面。
- AI：选择真实品牌条目，保持官方图形与颜色信息；品牌标志不同于普通通用 UI 图标。

<!-- resource: https://svgl.app/ -->
### SVGL
- [入口](https://svgl.app/)：技术产品与品牌的 SVG 标志，不少是彩色，并有浅色、深色或文字标版本；适合集成、技术栈与客户标志展示。
- AI 用法：[API](https://svgl.app/docs/api) 无须密钥即可搜索并返回 SVG 代码；有频率限制，结果应缓存。[源码](https://github.com/pheralb/svgl)。
- 获取：免费，无须登录；仓库为 MIT，各标志仍遵循所属品牌的使用规则。

## Emoji 与头像

<!-- resource: https://github.com/microsoft/fluentui-emoji -->
### Fluent Emoji
- [仓库](https://github.com/microsoft/fluentui-emoji)：微软的 Emoji 图片文件；适合功能列表、空状态与社交配图中需要统一 Emoji 风格的场景。
- AI 用法：直接从仓库的 `assets` 目录取文件。
- 获取：免费，MIT，无须登录。

<!-- resource: https://www.dicebear.com/ -->
### DiceBear
- [入口](https://www.dicebear.com/)：由种子值生成 SVG 头像，同一种子始终得到同一头像；适合默认用户头像与演示数据。
- AI 用法：[llms.txt](https://www.dicebear.com/llms.txt) 介绍各语言库、HTTP API 与 MCP 服务。
- 获取：代码为 MIT；[各风格许可证不同](https://www.dicebear.com/licenses/)，部分要求署名。官方托管的 API 仅限非商业用途，商业项目使用库或自行部署。
