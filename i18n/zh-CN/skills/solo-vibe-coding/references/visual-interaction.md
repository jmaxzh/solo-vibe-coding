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

<!-- skills: anthropics/skills@main dir=skills/{name}/SKILL.md -->
来自 [anthropics/skills](https://github.com/anthropics/skills)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| frontend-design | 有辨识度的新界面与官网，依据参考与产品语境设计。 |
| theme-factory | 幻灯片、文档、报告和 HTML 的配色与字体主题。 |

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

<!-- skills: ibelick/skills@main dir=skills/{name}/SKILL.md -->
来自 [ibelick/skills](https://github.com/ibelick/skills)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| baseline-ui | 界面实现的基础规范。 |
| fixing-metadata | 页面元数据问题。 |

<!-- skill: addyosmani/web-quality-skills@accessibility -->
- **accessibility**：[原文](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md)，[技能页](https://skills.sh/addyosmani/web-quality-skills/accessibility)。键盘、焦点、语义、可访问名称、读屏及对比度，用于 web-design-guidelines 评审后发现的问题或深入检查。用实际页面、自动检查和人工交互验证；工具分数不能代替无障碍结论。浏览器测试见[测试与验证](development.md#测试与验证)。

#### Stitch 界面制作

提示与设计指导可作为文本使用；生成、编辑和导出需要 Stitch 工具与项目访问能力。`react:components` 即 `stitch::react-components`。

<!-- skills: google-labs-code/stitch-skills@main dir=plugins/{path}/SKILL.md -->
来自 [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)，位于 `main` 分支的 `plugins/{path}/SKILL.md`：

| Skill | 路径 | 用途 |
| --- | --- | --- |
| stitch::generate-design | `stitch-design/skills/generate-design` | 根据文本、图片或 mockup 生成、编辑界面或生成变体；业务逻辑另行实现。 |
| enhance-prompt | `stitch-utilities/skills/enhance-prompt` | 将 UI 描述转为含布局、风格、组件和设计 token 的 Stitch 提示。 |
| design-md | `stitch-utilities/skills/design-md` | 从 Stitch 项目归纳语义化设计系统。 |
| stitch::react-components | `stitch-build/skills/react-components` | 将 Stitch 设计转为模块化 Vite/React 组件或同步既有组件。 |
| stitch-loop | `stitch-utilities/skills/stitch-loop` | 用户选择时，在 Stitch 中迭代建站。 |

### 图片与静态素材

位图、排版成图、SVG/代码图形或可编辑 UI 按实际产物选择：图片中的界面不等于已实现的产品。baoyu 技能需要相应后端、凭据与脚本运行环境。

<!-- skill: openai/skills@imagegen -->
- **imagegen**：[原文](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md)，[技能页](https://skills.sh/openai/skills/imagegen)。生成与编辑位图，包括参考图变体与透明背景素材。优先宿主图像工具；CLI 后备路径需要用户明确要求及 API 凭据。目视验图不等于像素差异验收。

<!-- skill: anthropics/skills@canvas-design -->
- **canvas-design**：[原文](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md)，[技能页](https://skills.sh/anthropics/skills/canvas-design)。先定视觉表达的 PNG/PDF 静态作品，如海报与少量文字的设计；不用于网页。

<!-- skills: JimLiu/baoyu-skills@main dir=skills/{name}/SKILL.md -->
来自 [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| baoyu-image-gen | API 图片生成与编辑，适合多供应商或批量工作。 |
| baoyu-cover-image | 按类型、色板、情绪和比例形成可复用的封面风格。 |
| baoyu-infographic | 按信息结构布局的图解。 |
| baoyu-xhs-images | 面向中文内容、小红书或轮播图的连续图卡。 |
| baoyu-slide-deck | 从内容和大纲生成逐页演示图。不假称图片为可编辑源文件；需要可编辑演示文稿时，检查实际输出并选择适配能力。 |
| baoyu-article-illustrator | 文章配图；只在用户要求时追加。 |
| baoyu-comic | 漫画式解释与故事画面。 |

### 动效与交互

组件反馈与中断用 Emil；节奏与编排用 motion-design；时间线、滚动和 SVG 用 GSAP；粒子用 algorithmic-art；交互 3D 用 threejs。表现强度服务实际用途，兼顾响应、可中断性、移动端和 reduced-motion。GSAP 只读所需模块。

<!-- skills: greensock/gsap-skills@main dir=skills/{name}/SKILL.md -->
来自 [greensock/gsap-skills](https://github.com/greensock/gsap-skills)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| gsap-core | tween、变换、缓动和 stagger。 |
| gsap-timeline | 时间线与多段编排。 |
| gsap-scrolltrigger | 滚动触发、pin、scrub、视差与横向滚动。 |
| gsap-react | React 使用与清理。 |
| gsap-plugins | Flip、Draggable、SplitText、SVG 等插件。 |
| gsap-performance | 性能与实现问题。 |
| gsap-utils | 工具函数。 |
| gsap-frameworks | 其他框架下的用法。 |

<!-- skill: lottiefiles/motion-design-skill@motion-design -->
- **motion-design**：[原文](https://github.com/LottieFiles/motion-design-skill/blob/main/skills/motion-design/SKILL.md)，[技能页](https://skills.sh/lottiefiles/motion-design-skill/motion-design)。动效人格、时间、缓动与编排；它是设计指导，不是 Lottie 文件。

<!-- skills: emilkowalski/skills@main dir=skills/{name}/SKILL.md -->
来自 [emilkowalski/skills](https://github.com/emilkowalski/skills)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| animate | 实现所请求的动画，包括曲线、时长与中断。 |
| review-animations | 审阅现有动画。 |
| improve-animations | 用户要求系统改善现有动画时使用。 |
| animation-performance | 动画性能。 |

<!-- skill: anthropics/skills@algorithmic-art -->
- **algorithmic-art**：[原文](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md)，[技能页](https://skills.sh/anthropics/skills/algorithmic-art)。p5.js 生成式艺术，如粒子与流场，输出 HTML/JS 查看器，用于视觉实验与展示背景。

<!-- skill: mengto/skills@threejs -->
- **threejs**：[原文](https://github.com/mengto/skills/blob/main/agent-skills/web-design/threejs/SKILL.md)，[技能页](https://skills.sh/mengto/skills/threejs)。网页 3D，如交互首屏与模型加载；权衡素材与性能成本。

<!-- skill: ibelick/skills@fixing-motion-performance -->
- **fixing-motion-performance**：[原文](https://github.com/ibelick/skills/blob/main/skills/fixing-motion-performance/SKILL.md)，[技能页](https://skills.sh/ibelick/skills/fixing-motion-performance)。诊断并修正动画性能问题。

### 视频与媒体制作

精确展示 UI 与文字用程序化视频；生成式片段和声音用实际可用的媒体后端。已有视频工程沿用；新工程结合可用渲染环境选择：复用 React 组件选 Remotion，HTML/GSAP 制作选 HyperFrames。交付时区分源码、预览、静态封面与已导出视频。生成前核对所选工具、凭据与费用。

<!-- skill: coreyhaines31/marketingskills@video -->
- **video**：[原文](https://github.com/coreyhaines31/marketingskills/blob/main/skills/video/SKILL.md)，[技能页](https://skills.sh/coreyhaines31/marketingskills/video)。产品演示、讲解视频、官网与 YouTube 视频及长视频拆短片；根据已有素材选择录屏、程序化、生成片段或数字人等方式。选题与传播见[获客与转化](acquisition.md#内容传播与公开开发)。

<!-- skills: remotion-dev/skills@main dir=skills/{name}/SKILL.md -->
来自 [remotion-dev/skills](https://github.com/remotion-dev/skills)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| remotion-best-practices | Remotion 子技能与参考的路由入口。 |
| remotion-create | 新建 composition 或视频项目。 |
| remotion-render | 渲染视频与静帧。 |
| remotion-studio | 预览与 Studio。 |
| remotion-captions | 字幕。 |
| remotion-markup | React 视频布局与元素。 |
| remotion-interactivity | Studio 中可编辑、可选择的元素。 |
| remotion-multimedia | 剪裁、裁切与媒体信息。 |
| remotion-maps | 地图、路线与地理视频。 |
| remotion-saas | 视频应用或视频 SaaS。 |
| remotion-docs | 现行 API。 |
| remotion-upgrade | 升级已有工程。 |
| remotion-license | 实际用途下的授权与费用条件。 |

<!-- skills: heygen-com/hyperframes@main dir=skills/{name}/SKILL.md -->
来自 [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| hyperframes | 用 HTML 与 GSAP 制作视频，含字幕、音频与可参数化渲染。参考驱动的视频读取 [look](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/look.md) 了解风格，读取 [review](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/review.md) 做画面检查与修正。需要其 CLI、媒体工具与渲染环境；按所选功能核对账号和费用条件。 |
| reverse-any-video | 将提供的视频重建为可编辑 HyperFrames 工程。需要 HyperFrames Pro、账号权限、CLI 与媒体工具，以及源内容所需的生成能力。遵循其[开始与交付指导](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/references/start.md)及有限修正循环；说明近似处理与剩余差异。 |
| media-use | 查找或生成图片、音频、配音、数字人、转录、抠像与调色素材。部分为本地能力，部分依赖 HeyGen 登录、额度或付费：逐项以当前环境和用户范围为准。图像生成不等于视频时间线渲染。 |
| remotion-to-hyperframes | 将 Remotion 工程迁移到 HyperFrames。 |

<!-- skills: fal-ai-community/skills@main dir=skills/{name}/SKILL.md -->
来自 [fal-ai-community/skills](https://github.com/fal-ai-community/skills)，位于 `main` 分支的 `skills/{name}/SKILL.md`：

| Skill | 用途 |
| --- | --- |
| fal-video-generation | 片段生成与转换，如图像动画、扩展与升格；需要对应模型、端点与调用工具。 |
| genmedia | 终端发现模型、查看 schema、上传与运行；需要 CLI 与服务凭据。 |
| fal-media | 对应 MCP 宿主的媒体入口；不假定当前可用。 |

