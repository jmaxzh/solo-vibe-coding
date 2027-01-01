# 需求与沟通

用于既有产品方向内的问题讨论、方案探索、业务概念澄清、MVP 切分、功能范围和验收条件。区分已确认内容、待决问题与假设。

现成 PRD 与用户故事地图模板见[需求参考](resources/requirements.md)。

## 必选指导

<!-- skill: mattpocock/skills@grilling -->
- **grilling**：[本地副本](../.upstream/mattpocock-skills/skills/productivity/grilling/SKILL.md)，[原文](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)。

<!-- skill: mattpocock/skills@domain-modeling -->
- **domain-modeling**：[本地副本](../.upstream/mattpocock-skills/skills/engineering/domain-modeling/SKILL.md)，[原文](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md)。

需求确认必须执行这两项；它们取代 grill-with-docs，上游的 grill-with-docs 现在只是调用这两个 Skill。从本地副本读取并执行二者，包括与 domain-modeling 一同打包的术语表格式和 ADR 格式。

从已有上下文与已确认结论出发，澄清本次范围内尚未明确的决策，经用户确认达成共识后再推进实现。范围变化时复核受影响的决策。技术可行性与系统约束参考[架构与技术设计](architecture.md)。

第一轮就提出所有影响结果且当前能够回答的未决决策，不只问最前面的几个，相关的小决策合并为一个问题。从功能如何触发一直梳理到用户最终得到什么，找出这些决策：范围、选项与默认值、项目尚不支持的环节、已有用户与数据，以及例外情况。只有当另一个未决答案可能取消某项决策或改变它的选项时，才留到后续轮次，并写明留下的是哪项决策、在等哪个答案；需求较大时，留下的决策可按主题概括。

对于影响较大、常规测试难覆盖的行为，在功能 spec 中用业务术语写明前置条件、允许的状态转换和必须保持的不变量，例如同一支付事件最多产生一条记账记录。这些为[形式化验证](formal-verification.md)提供具体目标。

## 大需求

需求跨多个业务领域、几轮问答定不清时：

- **先找参考。** 提出范围或方案前，先主动找出同类产品和开源项目，附链接和推荐理由，请用户确认参考哪几个；之后每个问题都附上它们的做法。
- **先发散，再收敛。** 需求和技术方案一起讨论，先弄清完整版本，再对照用户原话里的核心目标，定下当前版本做什么、大概怎么做。
- **先重构，再确认。** 需求和方案两份文档用同一套领域划分，正文只写最终结论；先主线（走通核心目标必需的领域）后支线，逐个领域请用户确认。
- **支线不多做。** 主线依赖的必须做，其余保持产品现状。
- **分清谁定的。** 用户没回答不算同意；既没有参考、也没经用户确认的内容，单独列出。

## 按需补充

整理中发现新的缺口时，补充到当前需求澄清中。

| 当前问题 | 可选技能 |
| --- | --- |
| 梳理复杂用户旅程或切分 MVP，区分首版必需与后置能力 | user-story-mapping |
| 将功能整理为目标、范围、行为与验收条件 | write-spec |

<!-- skill: anthropics/knowledge-work-plugins@write-spec -->
- **write-spec**：[原文](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/write-spec/SKILL.md)。面向产品需求的 PRD 结构，含优先级与成功指标；涉及接口、数据契约、错误与兼容性时，结合实现与架构参考补足必要技术内容。

### 用户旅程与 MVP 切分

<!-- skill: deanpeters/product-manager-skills@user-story-mapping -->
- **user-story-mapping**：[原文](https://github.com/deanpeters/product-manager-skills/blob/main/skills/user-story-mapping/SKILL.md)，[技能页](https://skills.sh/deanpeters/product-manager-skills/user-story-mapping)。将用户目标分解为活动、步骤与任务，并划分版本范围。需要时读取同目录的 `template.md` 和 `examples/sample.md`；关联的用户画像与 JTBD 技能仅在已有上下文存在相关缺口时补充。

切分 MVP 时，从已知用户、目标与使用场景出发，选择让用户从开始到获得结果、完成一次有价值任务所需的最少能力，包含必要依赖与失败处理。写明首版必需、后置能力及划分理由，并为完整路径定义可观察的验收条件；保留范围遵守项目质量标准。简单流程可用简短清单或表格表达。确认的范围与验收条件补充到对应 spec。

## 文档协作

确认的需求按[项目知识库规范](project-knowledge.md)补充到已有功能 spec 与术语表的相应主题，未确认构想明确标注。需要专业文档维护指导时，读取[开发与质量中的 documentation-and-adrs](development.md#文档维护)。
