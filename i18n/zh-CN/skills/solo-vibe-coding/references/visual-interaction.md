# 视觉与交互

只需现成案例、模板、图标、字体或媒体时，直接进入[视觉参考与素材](resources/visual.md)，无须加载制作技能。官网目的、文案和传播见[获客与转化](acquisition.md)；排障与通用测试见[开发与质量](development.md)。

## 先取得具体参考

没有足以覆盖任务的已认可页面、组件或作品时，从[视觉参考与素材](resources/visual.md)查找可查看的参考；只找参考的任务交付参考即结束。随后选择对应工作流：可复用设计约束与交接用 [reference-design-contract](#参考分析与设计交接)，对照已确认设计实现或精修 UI 用 [impeccable](#界面与审美)，位图用 [imagegen](#图片与静态素材)，借鉴参考风格制作新视频用 [hyperframes](#视频与媒体制作)，重建参考视频用 [reverse-any-video](#视频与媒体制作)。读取其任务相关引用，遵循原文的方法与停止条件。制作期间保留参考；参考未能确定的部分说明为适配或未知。

## 按交付目标选择能力

按目标产物、参考、已有实现与可用工具选择主指导，独立缺口由补充技能填补。

### 按交付场景组合能力

| 交付物 | 组合示例 |
| --- | --- |
| 功能页：工具、表单、设置、仪表盘与编辑器 | 在已有设计系统内用 impeccable 或 frontend-design；Emil 或 GSAP 补充状态反馈；图片生成或 algorithmic-art 用于插画、空状态与可视化。保留真实数据、加载、空态、错误与键盘操作所需的行为；验证结合[开发与质量](development.md)。 |
| 静态页：官网、落地页、作品集、文章与活动页 | impeccable 或 frontend-design；imagegen 或 baoyu-image-gen 制作主视觉；canvas-design 处理静态构图；algorithmic-art 或 gsap-scrolltrigger 制作粒子、滚动与视差；视频用 Remotion 或 HyperFrames。结构与文案见[获客与转化](acquisition.md)。 |
| 自媒体素材：封面、海报、图卡、演示与短视频 | 静态图用图片生成、canvas-design 与 baoyu 技能；Remotion 或 HyperFrames 用真实产品画面与素材制作视频；algorithmic-art 和 GSAP 补充生成式动态。选题与平台见[渠道选择](acquisition.md#渠道选择)。 |

跨载体沿用品牌与真实产品素材，按载体调整构图、比例、文字密度和节奏。检查实际产物：页面的响应式、可操作状态与动效降级；图片的尺寸、裁切与可读性；视频的导出、音画同步与首尾画面。保留用户需要的可编辑源码或生成参数，说明预览与最终文件的位置。

### 素材取用原则

说明每个参考借鉴的构图、字体、色彩、密度或动作节奏。付费、账号、下载与授权范围以所选条目为准。优先与当前技术栈兼容的素材；选择参考不等于迁移框架。

## 制作指导

### 参考分析与设计交接

<!-- skill: nexu-io/open-design@reference-design-contract -->
- **reference-design-contract**：[原文](https://github.com/nexu-io/open-design/blob/main/skills/reference-design-contract/SKILL.md)，[技能页](https://skills.sh/nexu-io/open-design/reference-design-contract)。将截图、URL 或品牌材料转为 `DESIGN.md`、`design-contract.md` 和 `implementation-handoff.md`。需要文件写入能力；可复用交接值得产出三份文档时使用；实现与验证交给制作指导。

### 界面与审美

<!-- skill: anthropics/skills@frontend-design -->
- **frontend-design**：[原文](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md)，[技能页](https://skills.sh/anthropics/skills/frontend-design)。有辨识度的新界面与官网，依据参考与产品语境设计。

<!-- skill: nextlevelbuilder/ui-ux-pro-max-skill@ui-ux-pro-max -->
- **ui-ux-pro-max**：[原文](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/ui-ux-pro-max/SKILL.md)，[技能页](https://skills.sh/nextlevelbuilder/ui-ux-pro-max-skill/ui-ux-pro-max)。风格、配色、字体组合及图表与技术栈资料，用于建立设计依据；按原文的引用与 CSV 路径读取数据。

<!-- skill: pbakaus/impeccable@impeccable -->
- **impeccable**：[原文](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/SKILL.md)，[技能页](https://skills.sh/pbakaus/impeccable/impeccable)。设计、评审与精修。已有确认设计稿时，读取[参考稿实现](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/new-work-comp.md)和[新制作与完成检查](https://github.com/pbakaus/impeccable/blob/main/.agents/skills/impeccable/reference/new-work.md)；局部精修用 `critique` 或 `polish`，其他任务用对应分支。满足所选分支的工具与评审要求；模型评审和引擎检查分别报告。

<!-- skill: leonxlnx/taste-skill@design-taste-frontend -->
- **design-taste-frontend / Taste Skill**：[原文](https://github.com/leonxlnx/taste-skill/blob/main/skills/taste-skill/SKILL.md)，[技能页](https://skills.sh/leonxlnx/taste-skill/design-taste-frontend)。以视觉构思为主的官网、落地页与作品展示，含浏览器实看；源码目录为 `skills/taste-skill`。项目 brief 优先于其风格。

<!-- skill: emilkowalski/skills@emil-design-eng -->
- **emil-design-eng**：[原文](https://github.com/emilkowalski/skills/blob/main/skills/emil-design-eng/SKILL.md)，[技能页](https://skills.sh/emilkowalski/skills/emil-design-eng)。产品本体的界面手感：反馈、状态、弹簧、中断与感知性能；只做动画见[动效与交互](#动效与交互)。

<!-- skill: vercel-labs/agent-skills@web-design-guidelines -->
- **web-design-guidelines**：[原文](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md)，[技能页](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines)。按 Vercel 的 [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/main/command.md) 检查界面。

<!-- skill: anthropics/skills@theme-factory -->
- **theme-factory**：[原文](https://github.com/anthropics/skills/blob/main/skills/theme-factory/SKILL.md)，[技能页](https://skills.sh/anthropics/skills/theme-factory)。幻灯片、文档、报告和 HTML 的配色与字体主题。

<!-- skill: anthropics/skills@web-artifacts-builder -->
- **web-artifacts-builder**：[原文](https://github.com/anthropics/skills/blob/main/skills/web-artifacts-builder/SKILL.md)，[技能页](https://skills.sh/anthropics/skills/web-artifacts-builder)。带状态或路由的复杂 Claude HTML artifacts；其打包方法先适配宿主。不要为套用它把仓库页面迁到 artifact 环境。

<!-- skill: ibelick/skills@baseline-ui -->
- **baseline-ui**：[原文](https://github.com/ibelick/skills/blob/main/skills/baseline-ui/SKILL.md)。界面实现的基础规范。

<!-- skill: addyosmani/web-quality-skills@accessibility -->
- **accessibility**：[原文](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md)，[技能页](https://skills.sh/addyosmani/web-quality-skills/accessibility)。键盘、焦点、语义、可访问名称、读屏及对比度，用于 web-design-guidelines 评审后发现的问题或深入检查。用实际页面、自动检查和人工交互验证；工具分数不能代替无障碍结论。浏览器测试见[测试与验证](development.md#测试与验证)。

<!-- skill: ibelick/skills@fixing-metadata -->
- **fixing-metadata**：[原文](https://github.com/ibelick/skills/blob/main/skills/fixing-metadata/SKILL.md)。页面元数据问题。

<!-- skill: anthropics/skills@brand-guidelines -->
- **brand-guidelines**：[原文](https://github.com/anthropics/skills/blob/main/skills/brand-guidelines/SKILL.md)。仅用于 Anthropic 品牌；通用项目主题用 theme-factory 或上述界面指导。

#### Stitch 界面制作

来源：[Google Labs Stitch Skills](https://github.com/google-labs-code/stitch-skills)。提示与设计指导可作为文本使用；生成、编辑和导出需要 Stitch 工具与项目访问能力。`react:components` 即 `stitch::react-components`。

<!-- skill: google-labs-code/stitch-skills@stitch::generate-design -->
- **stitch::generate-design**：[原文](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-design/skills/generate-design/SKILL.md)，[技能页](https://skills.sh/google-labs-code/stitch-skills/stitch::generate-design)。根据文本、图片或 mockup 生成、编辑界面或生成变体；业务逻辑另行实现。

<!-- skill: google-labs-code/stitch-skills@enhance-prompt -->
- **enhance-prompt**：[原文](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-utilities/skills/enhance-prompt/SKILL.md)，[技能页](https://skills.sh/google-labs-code/stitch-skills/enhance-prompt)。将 UI 描述转为含布局、风格、组件和设计 token 的 Stitch 提示。

<!-- skill: google-labs-code/stitch-skills@design-md -->
- **design-md**：[原文](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-utilities/skills/design-md/SKILL.md)，[技能页](https://skills.sh/google-labs-code/stitch-skills/design-md)。从 Stitch 项目归纳语义化设计系统。

<!-- skill: google-labs-code/stitch-skills@stitch::react-components -->
- **stitch::react-components**：[原文](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-build/skills/react-components/SKILL.md)，[技能页](https://skills.sh/google-labs-code/stitch-skills/stitch::react-components)。将 Stitch 设计转为模块化 Vite/React 组件或同步既有组件。

<!-- skill: google-labs-code/stitch-skills@stitch-loop -->
- **stitch-loop**：[原文](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-utilities/skills/stitch-loop/SKILL.md)，[技能页](https://skills.sh/google-labs-code/stitch-skills/stitch-loop)。用户选择时，在 Stitch 中迭代建站。

### 图片与静态素材

位图、排版成图、SVG/代码图形或可编辑 UI 按实际产物选择：图片中的界面不等于已实现的产品。baoyu 技能来自 [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)，需要相应后端、凭据与脚本运行环境。

<!-- skill: openai/skills@imagegen -->
- **imagegen**：[原文](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md)，[技能页](https://skills.sh/openai/skills/imagegen)。生成与编辑位图，包括参考图变体与透明背景素材。优先宿主图像工具；CLI 后备路径需要用户明确要求及 API 凭据。目视验图不等于像素差异验收。

<!-- skill: anthropics/skills@canvas-design -->
- **canvas-design**：[原文](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md)，[技能页](https://skills.sh/anthropics/skills/canvas-design)。先定视觉表达的 PNG/PDF 静态作品，如海报与少量文字的设计；不用于网页。

<!-- skill: jimliu/baoyu-skills@baoyu-image-gen -->
- **baoyu-image-gen**：[原文](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-image-gen/SKILL.md)，[技能页](https://skills.sh/jimliu/baoyu-skills/baoyu-image-gen)。API 图片生成与编辑，适合多供应商或批量工作。

<!-- skill: jimliu/baoyu-skills@baoyu-cover-image -->
- **baoyu-cover-image**：[原文](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-cover-image/SKILL.md)，[技能页](https://skills.sh/jimliu/baoyu-skills/baoyu-cover-image)。按类型、色板、情绪和比例形成可复用的封面风格。

<!-- skill: jimliu/baoyu-skills@baoyu-infographic -->
- **baoyu-infographic**：[原文](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-infographic/SKILL.md)，[技能页](https://skills.sh/jimliu/baoyu-skills/baoyu-infographic)。按信息结构布局的图解。

<!-- skill: jimliu/baoyu-skills@baoyu-xhs-images -->
- **baoyu-xhs-images**：[原文](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/SKILL.md)，[技能页](https://skills.sh/jimliu/baoyu-skills/baoyu-xhs-images)。面向中文内容、小红书或轮播图的连续图卡。

<!-- skill: jimliu/baoyu-skills@baoyu-slide-deck -->
- **baoyu-slide-deck**：[原文](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-slide-deck/SKILL.md)，[技能页](https://skills.sh/jimliu/baoyu-skills/baoyu-slide-deck)。从内容和大纲生成逐页演示图。不假称图片为可编辑源文件；需要可编辑演示文稿时，检查实际输出并选择适配能力。

<!-- skill: jimliu/baoyu-skills@baoyu-article-illustrator -->
- **baoyu-article-illustrator**：[原文](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-article-illustrator/SKILL.md)。文章配图；只在用户要求时追加。

<!-- skill: jimliu/baoyu-skills@baoyu-comic -->
- **baoyu-comic**：[原文](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-comic/SKILL.md)。漫画式解释与故事画面。

### 动效与交互

组件反馈与中断用 Emil；节奏与编排用 motion-design；时间线、滚动和 SVG 用 GSAP；粒子用 algorithmic-art；交互 3D 用 threejs。表现强度服务实际用途，兼顾响应、可中断性、移动端和 reduced-motion。GSAP 官方技能来自 [greensock/gsap-skills](https://github.com/greensock/gsap-skills)，只读所需模块。

<!-- skill: greensock/gsap-skills@gsap-core -->
- **[gsap-core](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-core/SKILL.md)**：tween、变换、缓动和 stagger；[技能页](https://skills.sh/greensock/gsap-skills/gsap-core)。

<!-- skill: greensock/gsap-skills@gsap-timeline -->
- **[gsap-timeline](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-timeline/SKILL.md)**：时间线与多段编排。

<!-- skill: greensock/gsap-skills@gsap-scrolltrigger -->
- **[gsap-scrolltrigger](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-scrolltrigger/SKILL.md)**：滚动触发、pin、scrub、视差与横向滚动；[技能页](https://skills.sh/greensock/gsap-skills/gsap-scrolltrigger)。

<!-- skill: greensock/gsap-skills@gsap-react -->
- **[gsap-react](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-react/SKILL.md)**：React 使用与清理。

<!-- skill: greensock/gsap-skills@gsap-plugins -->
- **[gsap-plugins](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-plugins/SKILL.md)**：Flip、Draggable、SplitText、SVG 等插件。

<!-- skill: greensock/gsap-skills@gsap-performance -->
- **[gsap-performance](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-performance/SKILL.md)**：性能与实现问题。

<!-- skill: greensock/gsap-skills@gsap-utils -->
- **[gsap-utils](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-utils/SKILL.md)**：工具函数。

<!-- skill: greensock/gsap-skills@gsap-frameworks -->
- **[gsap-frameworks](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-frameworks/SKILL.md)**：其他框架下的用法。

<!-- skill: lottiefiles/motion-design-skill@motion-design -->
- **motion-design**：[原文](https://github.com/LottieFiles/motion-design-skill/blob/main/skills/motion-design/SKILL.md)，[技能页](https://skills.sh/lottiefiles/motion-design-skill/motion-design)。动效人格、时间、缓动与编排；它是设计指导，不是 Lottie 文件。

<!-- skill: emilkowalski/skills@animate -->
- **animate**：[原文](https://github.com/emilkowalski/skills/blob/main/skills/animate/SKILL.md)，[技能页](https://skills.sh/emilkowalski/skills/animate)。实现所请求的动画，包括曲线、时长与中断。

<!-- skill: emilkowalski/skills@review-animations -->
- **review-animations**：[原文](https://github.com/emilkowalski/skills/blob/main/skills/review-animations/SKILL.md)。审阅现有动画。

<!-- skill: emilkowalski/skills@improve-animations -->
- **improve-animations**：[原文](https://github.com/emilkowalski/skills/blob/main/skills/improve-animations/SKILL.md)。用户要求系统改善现有动画时使用。

<!-- skill: emilkowalski/skills@animation-performance -->
- **animation-performance**：[原文](https://github.com/emilkowalski/skills/blob/main/skills/animation-performance/SKILL.md)。动画性能。

<!-- skill: anthropics/skills@algorithmic-art -->
- **algorithmic-art**：[原文](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md)，[技能页](https://skills.sh/anthropics/skills/algorithmic-art)。p5.js 生成式艺术，如粒子与流场，输出 HTML/JS 查看器，用于视觉实验与展示背景。

<!-- skill: mengto/skills@threejs -->
- **threejs**：[原文](https://github.com/mengto/skills/blob/main/agent-skills/web-design/threejs/SKILL.md)，[技能页](https://skills.sh/mengto/skills/threejs)。网页 3D，如交互首屏与模型加载；权衡素材与性能成本。

<!-- skill: mengto/skills@gsap -->
- **gsap（MengTo）**：[原文](https://github.com/mengto/skills/blob/main/agent-skills/web-design/gsap/SKILL.md)，[技能页](https://skills.sh/mengto/skills/gsap)。综合网页动画；GSAP API 与框架接入问题优先查官方模块。

<!-- skill: ibelick/skills@fixing-motion-performance -->
- **fixing-motion-performance**：[原文](https://github.com/ibelick/skills/blob/main/skills/fixing-motion-performance/SKILL.md)，[技能页](https://skills.sh/ibelick/skills/fixing-motion-performance)。诊断并修正动画性能问题。

<!-- skill: kylezantos/design-motion-principles@design-motion-principles -->
- **design-motion-principles**：[原文](https://github.com/kylezantos/design-motion-principles/blob/main/skills/design-motion-principles/SKILL.md)，[技能页](https://skills.sh/kylezantos/design-motion-principles/design-motion-principles)。第三方对 Emil、Jakub Krehel、Jhey Tompkins 公开动效实践的归纳，不是创作者自己的技能。

### 视频与媒体制作

精确展示 UI 与文字用程序化视频；生成式片段和声音用实际可用的媒体后端。已有视频工程沿用；新工程结合可用渲染环境选择：复用 React 组件选 Remotion，HTML/GSAP 制作选 HyperFrames。Remotion 技能来自 [remotion-dev/skills](https://github.com/remotion-dev/skills)。交付时区分源码、预览、静态封面与已导出视频。生成前核对所选工具、凭据与费用。

<!-- skill: coreyhaines31/marketingskills@video -->
- **video**：[原文](https://github.com/coreyhaines31/marketingskills/blob/main/skills/video/SKILL.md)，[技能页](https://skills.sh/coreyhaines31/marketingskills/video)。产品演示、讲解视频、官网与 YouTube 视频及长视频拆短片；根据已有素材选择录屏、程序化、生成片段或数字人等方式。选题与传播见[获客与转化](acquisition.md#内容传播与公开开发)。

<!-- skill: remotion-dev/skills@remotion-best-practices -->
- **[remotion-best-practices](https://github.com/remotion-dev/skills/blob/main/skills/remotion-best-practices/SKILL.md)**：[技能页](https://skills.sh/remotion-dev/skills/remotion-best-practices)。Remotion 子技能与参考的路由入口。

<!-- skill: remotion-dev/skills@remotion-create -->
- **[remotion-create](https://github.com/remotion-dev/skills/blob/main/skills/remotion-create/SKILL.md)**：新建 composition 或视频项目。

<!-- skill: remotion-dev/skills@remotion-render -->
- **[remotion-render](https://github.com/remotion-dev/skills/blob/main/skills/remotion-render/SKILL.md)**：渲染视频与静帧。

<!-- skill: remotion-dev/skills@remotion-studio -->
- **[remotion-studio](https://github.com/remotion-dev/skills/blob/main/skills/remotion-studio/SKILL.md)**：预览与 Studio。

<!-- skill: remotion-dev/skills@remotion-captions -->
- **[remotion-captions](https://github.com/remotion-dev/skills/blob/main/skills/remotion-captions/SKILL.md)**：字幕。

<!-- skill: remotion-dev/skills@remotion-markup -->
- **[remotion-markup](https://github.com/remotion-dev/skills/blob/main/skills/remotion-markup/SKILL.md)**：React 视频布局与元素。

<!-- skill: remotion-dev/skills@remotion-interactivity -->
- **[remotion-interactivity](https://github.com/remotion-dev/skills/blob/main/skills/remotion-interactivity/SKILL.md)**：Studio 中可编辑、可选择的元素。

<!-- skill: remotion-dev/skills@remotion-multimedia -->
- **[remotion-multimedia](https://github.com/remotion-dev/skills/blob/main/skills/remotion-multimedia/SKILL.md)**：剪裁、裁切与媒体信息。

<!-- skill: remotion-dev/skills@remotion-maps -->
- **[remotion-maps](https://github.com/remotion-dev/skills/blob/main/skills/remotion-maps/SKILL.md)**：地图、路线与地理视频。

<!-- skill: remotion-dev/skills@remotion-saas -->
- **[remotion-saas](https://github.com/remotion-dev/skills/blob/main/skills/remotion-saas/SKILL.md)**：视频应用或视频 SaaS。

<!-- skill: remotion-dev/skills@remotion-docs -->
- **[remotion-docs](https://github.com/remotion-dev/skills/blob/main/skills/remotion-docs/SKILL.md)**：现行 API。

<!-- skill: remotion-dev/skills@remotion-upgrade -->
- **[remotion-upgrade](https://github.com/remotion-dev/skills/blob/main/skills/remotion-upgrade/SKILL.md)**：升级已有工程。

<!-- skill: remotion-dev/skills@remotion-license -->
- **[remotion-license](https://github.com/remotion-dev/skills/blob/main/skills/remotion-license/SKILL.md)**：实际用途下的授权与费用条件。

<!-- skill: heygen-com/hyperframes@hyperframes -->
- **hyperframes**：[原文](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md)，[技能页](https://skills.sh/heygen-com/hyperframes/hyperframes)。用 HTML 与 GSAP 制作视频，含字幕、音频与可参数化渲染。参考驱动的视频读取 [look](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/look.md) 了解风格，读取 [review](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/review.md) 做画面检查与修正。需要其 CLI、媒体工具与渲染环境；按所选功能核对账号和费用条件。

<!-- skill: heygen-com/hyperframes@reverse-any-video -->
- **reverse-any-video**：[原文](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/SKILL.md)，[技能页](https://skills.sh/heygen-com/hyperframes/reverse-any-video)。将提供的视频重建为可编辑 HyperFrames 工程。需要 HyperFrames Pro、账号权限、CLI 与媒体工具，以及源内容所需的生成能力。遵循其[开始与交付指导](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/references/start.md)及有限修正循环；说明近似处理与剩余差异。

<!-- skill: heygen-com/hyperframes@media-use -->
- **media-use**：[原文](https://github.com/heygen-com/hyperframes/blob/main/skills/media-use/SKILL.md)，[技能页](https://skills.sh/heygen-com/hyperframes/media-use)。查找或生成图片、音频、配音、数字人、转录、抠像与调色素材。部分为本地能力，部分依赖 HeyGen 登录、额度或付费：逐项以当前环境和用户范围为准。图像生成不等于视频时间线渲染。

<!-- skill: heygen-com/hyperframes@remotion-to-hyperframes -->
- **remotion-to-hyperframes**：[原文](https://github.com/heygen-com/hyperframes/blob/main/skills/remotion-to-hyperframes/SKILL.md)。将 Remotion 工程迁移到 HyperFrames。

<!-- skill: fal-ai-community/skills@fal-video-generation -->
- **fal-video-generation**：[原文](https://github.com/fal-ai-community/skills/blob/main/skills/fal-video-generation/SKILL.md)，[技能页](https://skills.sh/fal-ai-community/skills/fal-video-generation)。片段生成与转换，如图像动画、扩展与升格；需要对应模型、端点与调用工具。

<!-- skill: fal-ai-community/skills@genmedia -->
- **genmedia**：[原文](https://github.com/fal-ai-community/skills/blob/main/skills/genmedia/SKILL.md)。终端发现模型、查看 schema、上传与运行；需要 CLI 与服务凭据。

<!-- skill: fal-ai-community/skills@fal-media -->
- **fal-media**：[原文](https://github.com/fal-ai-community/skills/blob/main/skills/fal-media/SKILL.md)。对应 MCP 宿主的媒体入口；不假定当前可用。
