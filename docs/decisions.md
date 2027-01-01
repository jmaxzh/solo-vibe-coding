# 决策索引

本索引保留官网的产品、设计、工程与发布选择，以及 Skill 包的维护方式，并记录其历史取舍。当前页面范围由 D49 和 [ADR 0015](adr/0015-focused-website-content.md) 确定；早期涉及示意、社区场景、案例、报价工具和文章保留的条目为历史记录，不再约束当前官网。其余主题以对应当前规范和后续 ADR 为准。

重要取舍由 ADR 说明；稳定操作与参数由各主维护文档和代码维护。新增具有持续影响的选择时补充此表；重要选择或其依据变化时，更新对应 ADR 及此表。

| 编号 | 选择 | 依据与代价 | 主维护位置 |
| --- | --- | --- | --- |
| D01 | 面向已有产品方向的独立开发者，主要行动为开始使用 | 对应 Skill 既有范围；不扩大为创业方向探索服务 | [需求](specs/website.md) |
| D02 | 首页、快速开始、任务指南、构建日志作为首版内容 | 覆盖理解、尝试与持续了解；新增主题需要真实内容支撑 | [ADR 0002](adr/0002-content-and-languages.md) |
| D03 | 默认英文、独立中文网址、同主题切换 | 与仓库语言一致且便于独立索引；增加翻译维护成本 | [ADR 0002](adr/0002-content-and-languages.md) |
| D04 | 展示六类任务，示例写明预期交付 | 以具体用法解释能力；保留实际执行对工具与授权的依赖 | [需求](specs/website.md) |
| D05 | 使用暖白、石墨黑、橙色与深色任务工作台 | 符合已确认的视觉方向，示例成为主角；不同色面分别验证对比度 | [ADR 0003](adr/0003-visual-and-interaction.md) |
| D06 | Manrope、IBM Plex Mono 自托管，中文使用系统字体 | 保留视觉识别并减少第三方运行时请求；随站分发字体许可 | [ADR 0003](adr/0003-visual-and-interaction.md) |
| D07 | Logo、插图、分享卡片保留 SVG 源，分享卡另有 PNG | 图形与界面同源、便于修改，PNG 兼容分享平台；更新时重生成 | [官网 README](../website/README.md) |
| D08 | Astro 静态生成，交互使用小型原生脚本 | 支持多页、Markdown 与 HTML 正文；需要 Node 构建环境 | [ADR 0001](adr/0001-static-site-and-github-pages.md) |
| D09 | 官网独立位于 website/，仅发布 dist/ | Skill 分发和研究档案与官网产物边界清楚；独立维护 npm 依赖 | [架构](architecture.md) |
| D10 | GitHub Pages 默认项目网址，无自定义域名 | 用户确认，已有公开仓库可用；需要正确处理项目路径 | [ADR 0001](adr/0001-static-site-and-github-pages.md) |
| D11 | 依赖锁文件与 Actions 完整 SHA 固定版本 | 保证可重复构建；升级需要主动检查兼容性与验证 | [官网 README](../website/README.md) |
| D12 | CI 使用公开仓库免费标准 Linux runner，不启用依赖缓存 | 已核对公开仓库与官方计费条件；每次从锁文件安装，避免持久主机处理外部 PR | [ADR 0001](adr/0001-static-site-and-github-pages.md) |
| D13 | 同一检查入口用于本地、PR 与主分支；仅主分支部署 | 防止未验证代码发布；流水线通过不代表已启用分支保护 | [质量标准](../CONSTRAINTS.md) |
| D14 | 任务切换与复制渐进增强，FAQ 使用原生 details | 保留无 JavaScript 阅读与导航；两种运行方式都需验证 | [ADR 0003](adr/0003-visual-and-interaction.md) |
| D15 | 每页独立元数据、自身 canonical、双向 hreflang 与 sitemap | 让主题与语言关系可理解；项目路径纳入所有公开网址 | [ADR 0004](adr/0004-discoverability-and-evidence.md) |
| D16 | 结构化数据描述真实创作、页面与文章 | 与可见内容一致；不以无依据评分满足富结果条件 | [ADR 0004](adr/0004-discoverability-and-evidence.md) |
| D17 | 不将项目目录 robots.txt 作为有效抓取规则 | 协议只读取域名根目录文件；部署时核对根目录实际状态 | [ADR 0004](adr/0004-discoverability-and-evidence.md) |
| D18 | 首版 GEO 侧重清晰正文、来源、作者与真实日期 | 可理解与可核验；不把可选 AI 索引文件当成收录保证 | [ADR 0004](adr/0004-discoverability-and-evidence.md) |
| D19 | 首版使用站长工具观察搜索表现，不加载分析 SDK | 减少页面依赖；暂不提供站内行为漏斗或可验证安装量 | [ADR 0004](adr/0004-discoverability-and-evidence.md) |
| D20 | 用静态产物验证、浏览器交互与 axe 建立质量基线 | 覆盖发布关键风险；不能替代全部人工无障碍或真实用户性能 | [测试说明](testing.md) |
| D21 | 单日 Pages 构建产物保留，仅部署 job 获写入权限 | 缩短存储周期与权限暴露；历史回退通过源码重建执行 | [官网 README](../website/README.md) |
| D22 | 按主题维护当前有效的项目知识 | 文档服务于交付物的理解、使用和维护；重要决策保留必要依据 | [知识库入口](README.md) |
| D23 | 研究档案单独变更不触发官网构建 | 档案不是发布输入，可在发布后补全证据；源码与当前规范仍触发完整检查 | [官网 README](../website/README.md) |
| D24 | 面向目标明确但没有完整技术判断力的使用者 | 承接用户明确的服务对象，专业方法由助手按任务选用 | [ADR 0005](adr/0005-user-outcomes-and-audiences.md) |
| D25 | 从用户想做的事和可用成果进入，替代专业分类首屏 | 用户可用自己的目标开始；六类专业能力在 Skill 内保留 | [当前需求](specs/website.md) |
| D26 | 提供可计算、校验与下载的报价工具作为实际示例 | 直接体验结果；增加本地脚本和十进制库，无后端服务 | [历史范围与移除决定](adr/0015-focused-website-content.md) |
| D27 | 上手从环境检查和安装走到打开成果及继续修改 | Codex CLI/IDE 为明确主路径，其他助手按需展开；安装与实际制作效果分别验证 | [ADR 0005](adr/0005-user-outcomes-and-audiences.md) |
| D28 | 维护知识留在仓库维护入口，网站提供用户用法与更新 | 避免把内部追溯材料当成用户阅读任务；仍保留开源与许可入口 | [ADR 0005](adr/0005-user-outcomes-and-audiences.md) |
| D29 | 保留既有页面及场景锚点，编辑已有公开文章为用户成果介绍 | 减少旧链接退化，原制作过程由版本历史与维护档案保留 | [当前架构](architecture.md) |
| D30 | 产品定义、FAQ、SEO/GEO 元数据和分享卡片按新受众对齐 | 语义与用户收益一致；不承诺收录、排名或 AI 引用 | [当前需求](specs/website.md#seo-与-geo) |
| D31 | 工程验证和目标用户产品验收分别记录 | 自动检查证明功能与技术条件；实际理解与首次制作仍需观察用户 | [测试说明](testing.md) |
| D32 | 报价使用锁定版本 Big.js，金额按阶段四舍五入到分 | 避免十进制中点因浮点误差少算一分，页面与 CSV 共用金额；增加小型 MIT 依赖及升级检查成本 | [当前架构](architecture.md#依赖与外部系统) |
| D33 | 官网以现有Agent增加的指导组织价值定位 | 回答为何额外安装Skill；通用成品能力不足以证明增量效果 | [ADR 0006](adr/0006-skill-increment-and-case-evidence.md) |
| D34 | 将指令事实、实际行为和比较效果分别表达 | 源码可证明指导要求，提效或效果领先需真实对照；不将官网工程测试归因于Skill | [当前需求](specs/website.md) |
| D35 | 用同模型、同项目和同需求的两轮任务观察 | 新会话延续各组文件，共同验收和补救规则；少量样本不代表一般优势 | [ADR 0006](adr/0006-skill-increment-and-case-evidence.md) |
| D36 | 共同环境故障保留原结果，登记同等条件的新批次 | 不将工具限制当作Skill效果，也不删除超时、失败和缺失成本 | [ADR 0006](adr/0006-skill-increment-and-case-evidence.md) |
| D37 | 真实任务、截图及起始项目独立作为用户内容发布 | 案例事实与资源由网站独立维护，不在运行或构建时读取过程档案；增加静态资源维护成本 | [当前架构](architecture.md) |
| D38 | 保留报价工具、场景和既有文章URL | 报价工具作为次级体验，实际Skill任务承担增量说明；维护旧链接与用户入口 | [当前需求](specs/website.md) |
| D39 | 首页使用浅蓝渐变、居中标题与宽幅助手使用示意（视觉由 D42 替代） | 对应明确的视觉参考与完整叙事；增加长页内容维护与滚动量 | [ADR 0007](adr/0007-homepage-assistant-preview.md) |
| D40 | 四个痛点常驻，首屏默认设计任务并同步四类需求与检查目标 | 用户可同时辨认困难，再按任务开始；示意与实际证据分别标注 | [当前需求](specs/website.md) |
| D41 | 首页视觉覆盖限定在首页，内页按类型后续延展 | 控制公共样式影响；暂时保留两种页面视觉，需核对跨页体验 | [ADR 0007](adr/0007-homepage-assistant-preview.md) |
| D42 | 首页采用深色开发者分栏构图（视觉由D43替代），保留任务示意与内容数据 | 更换整体版式、突出实际用法并控制滚动量；审美与用户理解仍需分别确认 | [ADR 0008](adr/0008-dark-developer-homepage.md) |
| D43 | 首页采用原创光环、可暂停的粒子空间与大字叙事（曾由D44替代，现由D48恢复），任务示意独立呈现 | 响应沉浸视觉目标；增加图像与有界动效成本，审美及理解效果另行验证 | [ADR 0009](adr/0009-immersive-orbit-homepage.md) |
| D44 | 首页采用奶油白与钴蓝折纸海报、编辑式网格和横向任务流程（视觉由D45替代） | 复用视觉主角与全页一致性的制作方法，验证另一种独立风格；用户审美与理解效果分别确认 | [ADR 0010](adr/0010-cobalt-editorial-homepage.md) |
| D45 | 首页采用玻璃折射与全幅电影感构图，替代D44（视觉由D46替代） | 以认可版直接比较空间/材质/尺度，保留原能力；经隔离制作与审查，由用户授权正式发布 | [ADR 0011](adr/0011-prism-homepage-candidate.md) |
| D46 | 首页采用暖黑、黑钛与铜色内光，横向任务选择与宽幅证据区（视觉由D47替代） | 按已提炼的设计规范制作另一版供用户检查；保持原有功能与工程体系，审美复用效果待用户判断 | [ADR 0012](adr/0012-ember-titanium-homepage.md) |
| D47 | 官网采用象牙白、炭黑与朱橙金属装配视觉，共享到内页（由D48回退） | 大字与原创雕塑建立首屏主角；静态响应式图像控制运行成本，保留双语、任务与真实证据路径 | [ADR 0013](adr/0013-precision-assembly-homepage.md) |
| D48 | 恢复首次认可的金属深空光环版，官网代码以f2b27f3为准 | 用户明确要求停止风格试验并回退；用新提交恢复整套官网，保留后续历史与无关Skill修改 | [ADR 0014](adr/0014-restore-first-approved-homepage.md) |
| D49 | 官网聚焦六类能力、交付方法和安装使用 | 完整移除示意、社区痛点、执行记录、功能工具与探索模块及依赖；旧地址返回 404，降低公开内容和维护成本 | [ADR 0015](adr/0015-focused-website-content.md) |
| D50 | Skill 包用标准库脚本检查结构与双语对应，用 lychee 检查外链；PR 只查新增外链，每月全量检查并开 issue | 失效引用在合并前或月度检查中暴露，而不是在用户任务中途；PR 不因无关站点波动失败；lychee 无法检查的站点按所有者决定不做人工核对，失效时不会被发现 | [质量标准](../CONSTRAINTS.md#skill-包检查) |
| D51 | Skill 效果在装有 Codex 的测试机上用自写的 `evals/codex_eval.py` 评测：20 个触发用例与 6 个带“不加载”对照的任务用例，结果不入库 | 按所有者决定使用测试机上的 Codex，不为 Claude Code 评测配置令牌。promptfoo 有 Codex 提供方 [`openai:codex-sdk`](https://www.promptfoo.dev/docs/providers/openai-codex-sdk/)，但默认运行 Codex SDK（支持 >=0.156.1 <0.175.0）自带的 CLI，与测试机的 0.180 不同；可用 `codex_path_override` 指向本机 CLI，但 promptfoo 要求其版本与 SDK 锁定的版本一致，否则须关闭版本检查，该组合未经验证；它不能在读到 `SKILL.md` 时停止，触发用例会跑完整任务。所有者因此选择自写运行器（只用 Python 标准库），代价是自行维护；Claude Code 未覆盖，样本只作观察 | [测试说明](testing.md#skill-效果评测) |
| D52 | 工作流要求遵循的必读上游 Skill 以原文副本放在两个技能包的隐藏目录 `.upstream/` 中分发，由 vendir 为英文包锁定提交、中文包复制，每周开 PR 经审查更新；其余上游 Skill 仍按最新版读取原文，仅作参考 | 实际调用集中在少数必读文件，上游持续改动，远程读取约四成得到摘要而非原文；点目录让跳过点目录或不扫描嵌套目录的宿主不把副本注册为独立技能，Grok Build 与 OpenCode 2.0 及更早版本仍会注册，Cursor 未验证；必读指导最多滞后上游一周加审查时间，每包增加约 92 KB，每次同步与锁定检查都要获取上游完整历史 | [ADR 0016](adr/0016-bundle-must-read-upstream-guidance.md) |
| D53 | 每个任务都适用的长期原则独立成带版本的区块，Skill 加载时遵循，用户可自行放进用户级或项目的指令文件，Skill 不提议写入；个人默认集中到一处；会改代码或配置的任务与技术方案分轻量、标准、完整三级；触发描述不变 | 用户加入区块后，原则在不加载 Skill 的任务中也能生效，小改动不必走完整流程；没有加入区块时，不加载 Skill 的任务不受约束，级别可能选错；两版短描述经评测都没有减少误触发，因此未采用 | [ADR 0017](adr/0017-lasting-principles-and-task-tiers.md) |
| D54 | 同一仓库的参考技能合成一条并由脚本展开检查链接，删除四个无用或重复的条目；视觉素材按类别拆分并补充，写明取用方式、许可与付费条件 | 减少需要逐条维护的链接，补上配色、字体、图表、音视频等缺口；助手需按路径规则拼出地址，素材站点条款会变化 | [ADR 0018](adr/0018-catalog-of-upstream-skills-and-assets.md) |
| D55 | 大需求只写五条原则（先找参考，先发散再收敛，先重构再逐领域确认，支线不多做，分清谁定的），放在需求指导中，不写分步流程 | 来自所有者对一次真实大需求梳理的总结；所有者要求假设模型足够聪明，只提供私域信息和少量关键原则；每个需求任务多读这几行，只评测了第一轮回复 | [需求指导](../i18n/zh-CN/skills/solo-vibe-coding/references/requirements.md#大需求)、[测试说明](testing.md#大需求梳理) |

细粒度视觉参数与交互状态以 [global.css](../website/src/styles/global.css) 和组件为准，依赖以锁文件为准。历史评审与执行证据从 [研究档案](https://github.com/jmaxzh/solo-vibe-coding/tree/2267e32ca261929a644547406a8bcf49ef939252/docs/research) 查阅。
