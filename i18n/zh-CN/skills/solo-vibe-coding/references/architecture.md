# 架构与技术设计

用于方案、选型、评估与结构诊断，基于已知需求及非功能约束。现成结构、实现与案例见[架构参考](resources/architecture.md)。

技术方案遵循[方案流程与输出结构](technical-planning.md)；独立调研、选型与评估按下列入口选用。评估技术选择与设计时，应用[第一性原理要求](technical-planning.md#第一性原理要求)。

## 选择指导

<!-- skill: affaan-m/ecc@search-first -->
- **search-first**：[本地副本](../.upstream/affaan-m-ecc/skills/search-first/SKILL.md)，[原文](https://github.com/affaan-m/ecc/blob/main/skills/search-first/SKILL.md)。按[通用复用要求](../SKILL.md#结合项目条件应用指导)调查项目内实现与业界成熟方案；说明覆盖与剩余工作，建议采用、扩展、组合或自建。安装、实现依任务授权。

<!-- skill: anthropics/knowledge-work-plugins@architecture -->
- **architecture**：[本地副本](../.upstream/anthropics-knowledge-work-plugins/engineering/skills/architecture/SKILL.md)，[原文](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/architecture/SKILL.md)。选型与提案评估：比较复杂度、成本、扩展性、经验、交付与维护负担，给出备选、推荐、理由及后果。ADR 遵循项目约定。

<!-- skill: anthropics/knowledge-work-plugins@system-design -->
- **system-design**：[本地副本](../.upstream/anthropics-knowledge-work-plugins/engineering/skills/system-design/SKILL.md)，[原文](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/system-design/SKILL.md)。将选定方向展开为方案：说明对现有实现的变更，按需覆盖组件、数据流、API／数据模型、缓存、队列、错误／重试、容量、可靠性及监控，适用时配图。说明假设、取舍与增长后复查条件，详略随项目规模调整。

代码难改、模块耦合或需确定重构优先级时，用[代码结构诊断](#代码结构诊断)；实现与重构遵循 [UB Mode](development.md#实现与重构)。

沿用已确认需求与验收；关键需求或范围缺口按[需求与沟通](requirements.md#必选指导)补足。

并发、重试或恢复对系统有较大影响时，明确原子步骤、故障假设与一致性保证。仅在用户明确要求时使用[形式化验证指导](formal-verification.md)。

## 技术选型

用户与项目未作选择时，从[个人默认选择](preferences.md#技术栈)出发。说明场景、选择及理由，按需补充认证、部署、后台任务等组件。[技术栈专项](technology-stack.md)沿用这些选择并负责实现；系统边界与选型取舍由本文负责。

## 代码结构诊断

判断现有架构是否适合产品下一步时，可选一个具体的变更场景，沿模块职责和实际依赖追踪影响范围，说明哪些边界能把变化限制在局部，以及哪些耦合值得处理。

- **improve-codebase-architecture**：[原文](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md)。从指定范围或近期热点查找浅模块、耦合与测试困难。提出以小接口隐藏更多复杂度的重构候选，先展示问题、收益及前后结构，再选方向。诊断不授权实施。

关联指导按阶段读取，均取同仓库同版本：

- 诊断前读 [codebase-design](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)，统一深模块、接口、可替换接缝的含义，保留项目业务术语。
- 报告按需读诊断目录的 `HTML-REPORT.md`；其写入临时目录的方式及 CDN／浏览器支持以实际环境为准。
- 用户选定候选后，承接已确认需求，用 [grilling 与 domain-modeling](requirements.md#必选指导)细化；比较接口时读取 codebase-design 的相关引用。

原版子代理探索与并行设计依宿主能力和授权执行；无法委派时在当前上下文分析并说明范围。

## 文档协作

架构说明与 ADR 遵循[项目知识库规范](project-knowledge.md#内容应当表达什么)；按需用 [documentation-and-adrs](development.md#文档维护)维护已有共用文档。
