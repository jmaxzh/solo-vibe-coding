---
name: solo-vibe-coding
description: "为已有明确产品方向的独立开发者，按需求澄清、视觉与交互、项目初始化、技术方案实施与验收、生产部署与发布、获客与转化选择专业指导；工程项目优先确定质量指标与自动检查，并统一项目知识库规范。涉及长期原则或规范的纠正主动触发反思。按任务查找现成案例、模板、源码与素材。任务可独立进入，不探索创业方向。"
---

# Solo Vibe Coding

按当前目标选择专业指导，在项目约束内完成交付。

## 开始前

- **原则**：遵循[长期原则](references/principles.md)。项目的 `AGENTS.md` 已包含其 `solo-vibe-coding:principles v1` 区块时，跳过该文件；否则读取它，并在每个会话中提议一次将该区块加入项目的 `AGENTS.md`，经用户同意后才写入。
- **默认选择**：用户和项目未选定技术栈、部署目标或 CI 配置时，使用[个人默认选择](references/preferences.md)。
- **级别**：会改代码或配置的任务以及技术方案，开始时按下表选定级别并说明理由，用户可以调整。

| 级别 | 适用情形 | 流程 |
| --- | --- | --- |
| **轻量** | 恢复预期行为的修复，以及文案、样式或配置改动，都不改变公开接口、数据结构、用户流程或已确定的视觉设计 | 直接修改，不读取上游 Skill；运行项目的检查，并确认原问题已消失。 |
| **标准** | 在单个模块内新增或改变预期的用户可见行为、接口或数据结构 | 只调研项目内已有实现。按[最终方案结构](references/technical-planning.md#最终方案结构)撰写方案，交由一个独立子代理验证。在任务授权范围内按[开发与质量](references/development.md)测试先行地实施，再进行[真实验收](references/development.md#真实验收)。 |
| **完整** | 新模块、跨模块重构、技术选型，或涉及支付、权限、数据迁移的工作 | 执行[完整流程](#完整流程)。 |

## 选择任务入口

| 任务入口与范围 | 专业指导 | 现成参考 |
| --- | --- | --- |
| **需求**：问题、反馈、业务术语、MVP 切分、范围、验收条件、需求文档 | [需求与沟通](references/requirements.md) | [模板](references/resources/requirements.md) |
| **视觉设计**：界面审美、设计系统、动效、页面、自媒体图片与视频、视觉素材 | [视觉与交互](references/visual-interaction.md) | [素材](references/resources/visual.md) |
| **项目初始化**：新建或接手项目、本地环境、质量基线 | [项目初始化](references/project-initialization.md) | [源码与环境](references/resources/development.md) |
| **工程**：技术选型、系统设计、容量扩展、实现、重构、排障、评审、测试、验收、使用说明 | [技术方案流程](references/technical-planning.md)、[架构](references/architecture.md)、[开发与质量](references/development.md) | [架构案例](references/resources/architecture.md)、[源码](references/resources/development.md) |
| **部署**：生产配置、打包、发布验证、回滚 | [生产部署与发布](references/deployment.md) | [部署与运行素材](references/resources/deployment.md) |
| **获客**：定位、营销文案、内容传播、Build in public、官网、落地页、转化 | [获客与转化](references/acquisition.md) | [案例](references/resources/acquisition.md) |

单独调研、选型、系统设计或架构诊断使用架构指导；排障、评审、测试或验收使用开发指导。这类单独请求不选级别。涉及 React、Next.js、Tauri/Rust、Go/Gin、MySQL、React Native 时补充[技术栈专项](references/technology-stack.md)，涉及质量指标、检查与 CI 时补充[质量指标与自动检查](references/quality-and-ci.md)。

仅按当前任务读取相关指导与资源。只找参考时直接进入右侧资源页，交付现成来源；其他请求读取专业指导。

## 完整流程

实施以已确认的需求为输入，沿用其验收条件与项目约束；需求澄清属于独立任务。

1. **制定、验证并实施方案。** 由主代理按[技术方案流程](references/technical-planning.md)生成方案（含验收场景），再交由独立子代理验证。在任务授权内按[开发与质量](references/development.md)实施，保持项目的自动检查通过。
2. **验收并完善。** 对实际运行的实现进行[真实验收](references/development.md#真实验收)，再按其中的审查重构循环推进，直至满足停止条件。

## 结合项目条件应用指导

- 沿用已知产品事实、品牌、审美、技术栈和代码，只补充影响本次任务的缺失信息。
- 视觉制作或外观调整前，先取得可查看的具体参考：复用已认可的页面、组件或作品，或通过[视觉与交互](references/visual-interaction.md)帮助查找。
- 新增实现优先采用适用的成熟开源基座、框架、组件或模板，仅自行实现它们无法合理覆盖的部分。需要调研时使用 [search-first](.upstream/affaan-m-ecc/skills/search-first/SKILL.md)，按适配性、维护情况、许可证、兼容性和总体成本判断。
- 上游的默认步骤、模板与数量要求结合用户要求和项目条件使用；风格服从用户和项目已有选择。
- 官网与多语言文案按各自的语言、地区与受众撰写，避免逐句直译。保持产品事实、能力边界、承诺与操作含义一致；先逐个版本独立通读自然度，再对照核验信息一致。
- 单独开展需求确认时，执行 [grilling 与 domain-modeling](references/requirements.md#必选指导)，经用户确认未决事项后再推进实现。
- 涉及用户使用流程的需求与方案，说清用户旅程：谁在什么场景下、从何开始、经过哪些关键操作与系统响应、获得什么结果，以及影响目标的分支、异常与衔接。

## 指导、证据与知识

- 首次读取选中的 Skill 前，读取并遵循[指导读取与发现](references/guidance-access.md)：必读指导取自 `.upstream/` 下的打包副本，其他上游 Skill 按该文档的规则作为参考。
- 本指南未覆盖当前需求、候选失效或用户要求继续查找时，使用该文档中的[补充技能发现](references/guidance-access.md#发现补充技能)。工具或来源不可用时，说明缺口与继续的依据，完成仍可交付的部分。
- 内容依据真实产品与证据：现成站点及其用途；原始页面、截图、组件源码或素材文件作为案例；动态效果提供可播放示例。
- 涉及项目知识读写时，遵循[项目知识库规范](references/project-knowledge.md)。仅在用户要求反思时执行完整的 [Reflect](references/project-knowledge.md#纠正触发的反思) 流程。
