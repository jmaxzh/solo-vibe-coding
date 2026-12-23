# Technology-specific guidance

Use for implementation, framework usage, performance, security, data access, and operations once technology choices are made. Defaults: [personal defaults](preferences.md#technology-stack); engineering discipline and verification: [development and quality](development.md); standards and check entry points: [quality criteria and automated checks](quality-and-ci.md).

## Responsibilities and adaptation

- Upstream frameworks, ORMs, logging libraries, hosts, directories, coverage targets, and fixed procedures adapt to the user's requirements and the project's choices, quality standards, and knowledge conventions. Technology examples do not justify migration or additional dependencies.
- Check dependency manifests, lockfiles, and runtime versions first. For APIs, caching, permissions, builds, or platform differences, confirm examples against the target version's official documentation and actual verification. Where topics overlap, the primary entry below owns the concern.
- Upstream review suggestions apply within the current implementation scope; formal reviews use the [code-review entry point](development.md#code-review-and-debugging).

| Current problem | Primary entry |
| --- | --- |
| React Web loading, waterfalls, bundle size, rendering performance | vercel-react-best-practices |
| React component interfaces, composition, state boundaries | vercel-composition-patterns |
| Next.js App Router, RSC, routing, data, caching | nextjs-app-router-patterns; React performance rules as needed |
| Measuring and diagnosing Web LCP, INP, CLS | core-web-vitals |
| Tauri configuration, IPC, permissions, packaging, updates | tauri-v2 |
| Rust ownership, errors, types, language practices | rust-best-practices; rust-async-patterns for Tokio |
| Go implementation, tests, concurrency, performance, security, data access, observability | Go and Gin specialists |
| Go GitHub Actions | [Go CI under quality criteria and automated checks](quality-and-ci.md#upstream-guidance) |
| MySQL schema, indexes, SQL, locks, migrations, operations | mysql; golang-database for the Go caller side |
| React Native implementation, lists, navigation, interaction | vercel-react-native-skills |
| React Native startup, memory, native threads, sustained frame drops | react-native-best-practices |
| React Native version and native-project upgrades | upgrading-react-native |
| Container images, build stages, runtime images | multi-stage-dockerfile |

Visual direction, component motion, and accessibility belong to [visual design and interaction](visual-interaction.md); Web testing and browser operations to [development and quality](development.md#testing-and-verification).

## React and Next.js

<!-- skill: vercel-labs/agent-skills@vercel-react-best-practices -->
- **vercel-react-best-practices**: [Source](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md), [Skill page](https://skills.sh/vercel-labs/agent-skills/vercel-react-best-practices). Pick `rules/` files by the issue. React Native uses the mobile entries below; Tauri's React frontend takes only suitable client-side rules.

<!-- skill: vercel-labs/agent-skills@vercel-composition-patterns -->
- **vercel-composition-patterns**: [Source](https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md), [Skill page](https://skills.sh/vercel-labs/agent-skills/vercel-composition-patterns). Component-level composition only; cross-module structure belongs to [architecture guidance](architecture.md). Use React 19 APIs according to the project version.

<!-- skill: wshobson/agents@nextjs-app-router-patterns -->
- **nextjs-app-router-patterns**: [Source](https://github.com/wshobson/agents/blob/main/plugins/frontend-mobile-development/skills/nextjs-app-router-patterns/SKILL.md), [Skill page](https://skills.sh/wshobson/agents/nextjs-app-router-patterns). Details are in `references/details.md`. Check async parameters, cache defaults, and invalidation APIs against the project's Next.js version; Pages Router projects keep their router. Next.js examples do not move business APIs owned by Go + Gin.

<!-- skill: addyosmani/web-quality-skills@core-web-vitals -->
- **core-web-vitals**: [Source](https://github.com/addyosmani/web-quality-skills/blob/main/skills/core-web-vitals/SKILL.md), [Skill page](https://skills.sh/addyosmani/web-quality-skills/core-web-vitals). Diagnose from real-user data and lab traces; before measuring, read the same repository's `skills/performance/references/MEASUREMENT.md`. This entry owns metrics and measurement evidence, the React entry the code patterns, and [motion guidance](visual-interaction.md#motion-and-interaction) the animation implementation. From source alone, report causes as awaiting validation; after fixes, separate lab retests from real-user metrics that need accumulated traffic.

## Tauri and Rust

<!-- skill: nodnarbnitram/claude-code-extensions@tauri-v2 -->
- **tauri-v2**: [Source](https://github.com/nodnarbnitram/claude-code-extensions/blob/main/plugins/cce-tauri/skills/tauri-v2/SKILL.md), [Skill page](https://skills.sh/nodnarbnitram/claude-code-extensions/tauri-v2). v2 only; check permission scope, IPC types, and platform support against the [official documentation](https://v2.tauri.app/), and choose locks and parameter types by actual concurrency and lifecycle. Update and distribution guidance applies only to those tasks.

<!-- skill: apollographql/skills@rust-best-practices -->
- **rust-best-practices**: [Source](https://github.com/apollographql/skills/blob/main/skills/rust-best-practices/SKILL.md), [Skill page](https://skills.sh/apollographql/skills/rust-best-practices). Project standards for test organization, assertion counts, lint strictness, and dependencies prevail; judge copy, move, and iteration examples by type semantics and verify by compiling.

<!-- skill: wshobson/agents@rust-async-patterns -->
- **rust-async-patterns**: [Source](https://github.com/wshobson/agents/blob/main/plugins/systems-programming/skills/rust-async-patterns/SKILL.md), [Skill page](https://skills.sh/wshobson/agents/rust-async-patterns). Only for Rust async problems, keeping Tauri's existing runtime and command model; details are in `references/details.md`.

## Go and Gin

For existing Gin implementation samples, see [Gin Examples](resources/development.md#gin-examples).

These specialists come from [samber/cc-skills-golang](https://github.com/samber/cc-skills-golang). Gin routing, middleware, binding, and response APIs follow the project version and [official documentation](https://gin-gonic.com/en/docs/); Go specialists own language and runtime foundations.

<!-- skill: samber/cc-skills-golang@golang-code-style -->
- **golang-code-style**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-code-style/SKILL.md). Declarations, control flow, readability, and comments; existing formatting and lint configuration prevail, and UB Mode and Ponytail keep engineering discipline.

<!-- skill: samber/cc-skills-golang@golang-error-handling -->
- **golang-error-handling**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-error-handling/SKILL.md). Error wrapping, inspection, propagation, and handling boundaries; external business-error mapping keeps the interface contract.

<!-- skill: samber/cc-skills-golang@golang-testing -->
- **golang-testing**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-testing/SKILL.md). Table-driven tests, fixtures, mocks, integration isolation, fuzzing, races, and goroutine leaks. Engineering discipline and quality standards set test goals and investment; existing test naming, build tags, and frameworks come first.

<!-- skill: samber/cc-skills-golang@golang-concurrency -->
- **golang-concurrency**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-concurrency/SKILL.md). Goroutine lifecycles, channel ownership, synchronization, worker pools, `errgroup`, and `singleflight`; owns concurrency correctness.

<!-- skill: samber/cc-skills-golang@golang-context -->
- **golang-context**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-context/SKILL.md). Designing or troubleshooting context propagation, cancellation, timeout, deadline, and request-value contracts across API boundaries.

<!-- skill: samber/cc-skills-golang@golang-performance -->
- **golang-performance**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-performance/SKILL.md). Choose optimizations by measured bottlenecks; for measurement methods, read the same repository's `skills/golang-benchmark/SKILL.md`, comparing benchmarks in comparable environments without resource contention. Fault reproduction and root-cause verification follow [debugging guidance](development.md#code-review-and-debugging).

<!-- skill: samber/cc-skills-golang@golang-security -->
- **golang-security**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-security/SKILL.md). When the Go change involves input, authentication, files, networking, cryptography, or secrets, check the matching injection, SSRF, path, cookie, and log-privacy risks within the task scope; [Go CI](quality-and-ci.md#upstream-guidance) owns scanner integration.

<!-- skill: samber/cc-skills-golang@golang-database -->
- **golang-database**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-database/SKILL.md). Go-side parameterized queries, scanning and NULL, resource closure, transactions, connection pools, and batching. Keep the existing ORM or driver and adapt example placeholders to it; the mysql entry owns schema, indexes, query plans, and migration SQL.

<!-- skill: samber/cc-skills-golang@golang-observability -->
- **golang-observability**: [Source](https://github.com/samber/cc-skills-golang/blob/main/skills/golang-observability/SKILL.md). Logs, metrics, traces, profiling, alerts, and dashboards. Keep existing logging libraries and monitoring systems, choosing signals by runtime risk and cost. [analytics](acquisition.md#conversion-tracking-and-marketing-tasks) owns marketing events, funnels, and attribution; business events have one shared definition.

## MySQL

For existing application schemas, see [DrawSQL Templates](resources/architecture.md#drawsql-templates).

<!-- skill: planetscale/database-skills@mysql -->
- **mysql**: [Source](https://github.com/planetscale/database-skills/blob/main/skills/mysql/SKILL.md), [Skill page](https://skills.sh/planetscale/database-skills/mysql). Verify with data scale, read/write patterns, and evidence such as `EXPLAIN`. Hosting, charset/collation, primary keys, time types, and data models follow project needs and compatibility constraints; upstream defaults serve to compare options.

## React Native

<!-- skill: vercel-labs/agent-skills@vercel-react-native-skills -->
- **vercel-react-native-skills**: [Source](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-native-skills/SKILL.md), [Skill page](https://skills.sh/vercel-labs/agent-skills/vercel-react-native-skills). Primary mobile implementation entry; read `rules/` as needed. Adapt Expo, FlashList, image, animation, and navigation libraries to the existing project. Reference React Web rules only when separate Web code actually needs them.

<!-- skill: callstackincubator/agent-skills@react-native-best-practices -->
- **react-native-best-practices**: [Source](https://github.com/callstackincubator/agent-skills/blob/main/skills/react-native-best-practices/SKILL.md), [Skill page](https://skills.sh/callstackincubator/agent-skills/react-native-best-practices). Only for observed or measurable performance problems, reading references by the measurements. Ordinary component, list, and animation work stays with the Vercel entry; do not apply both generic rule sets at once.

<!-- skill: callstackincubator/agent-skills@upgrading-react-native -->
- **upgrading-react-native**: [Source](https://github.com/callstackincubator/agent-skills/blob/main/skills/upgrading-react-native/SKILL.md), [Skill page](https://skills.sh/callstackincubator/agent-skills/upgrading-react-native). Version upgrades only, including Expo SDK compatibility. The task sets the target version; report actual iOS and Android build and runtime results separately.

## Container builds

<!-- skill: github/awesome-copilot@multi-stage-dockerfile -->
- **multi-stage-dockerfile**: [Source](https://github.com/github/awesome-copilot/blob/main/skills/multi-stage-dockerfile/SKILL.md), [Skill page](https://skills.sh/github/awesome-copilot/multi-stage-dockerfile). Container delivery for Go, Next.js, and other projects. Choose base images, glibc/musl, CGO, and target architecture by runtime dependencies. CI build and release steps belong to the [quality and automation entry](quality-and-ci.md).
