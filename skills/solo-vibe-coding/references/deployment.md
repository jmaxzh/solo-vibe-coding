# Production deployment and release

Use for production configuration, application packaging, deployment, release verification, and rollback. Read the existing deployment configuration, scripts, runbooks, and target-host information before choosing an approach. Project checks and CI pipeline execution follow [quality criteria and automated checks](quality-and-ci.md); this reference covers production deployment decisions and operations.

For existing self-hosted services, images, Cloudflare templates, and monitoring dashboards, see [deployment and operations references](resources/deployment.md).

## Deployment targets

Targets follow the project's choice, otherwise the [personal defaults](preferences.md#deployment). For SSR and other server-side rendering on Cloudflare, verify the framework adapter, runtime compatibility, and dynamic-request costs, and keep business backend services on the backend host. Native desktop and mobile packages follow their own distribution channels.

Before selecting a configuration, check current [static asset billing and limits](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/) and the pricing of each metered service actually used, such as SSR/Worker invocations, builds, and storage, against expected usage; do not assume the whole deployment is free. In GitHub Actions, check and build on the [selected runner](quality-and-ci.md), then deploy to an identified Cloudflare account with a scoped API token from CI secrets, following the chosen CLI's CI authentication guidance. Keep credentials out of source and frontend bundles.

## Upstream guidance

### Cloudflare frontend

<!-- skill: cloudflare/skills@cloudflare -->
- **cloudflare**: [Source](https://github.com/cloudflare/skills/blob/main/skills/cloudflare/SKILL.md), [Skill page](https://skills.sh/cloudflare/skills/cloudflare). Official product-selection and tooling entry; product choices serve only frontend needs under the targets above.

<!-- skill: cloudflare/skills@frameworks-on-cloudflare -->
- **frameworks-on-cloudflare**: [Source](https://github.com/cloudflare/skills/blob/main/skills/frameworks-on-cloudflare/SKILL.md), [Skill page](https://skills.sh/cloudflare/skills/frameworks-on-cloudflare). For framework setup and deployment, inspect rendering mode, adapter, and existing configuration before reading the matching framework guide, for Next.js its dedicated entry. Keep the project's framework; verify frontend rendering and access to VPS APIs.

<!-- skill: cloudflare/skills@wrangler -->
- **wrangler**: [Source](https://github.com/cloudflare/skills/blob/main/skills/wrangler/SKILL.md), [Skill page](https://skills.sh/cloudflare/skills/wrangler). For projects using Wrangler: the installed version's configuration, CI authentication, deployment, versioning, and rollback guidance.

<!-- skill: cloudflare/skills@cf-cli -->
- **cf-cli**: [Source](https://github.com/cloudflare/skills/blob/main/skills/cf-cli/SKILL.md), [Skill page](https://skills.sh/cloudflare/skills/cf-cli). For projects using Cloudflare CLI (`cf`): current commands and unattended CI authentication. Choose the CLI through the official product or framework guidance and existing configuration; check release maturity and project compatibility before adoption or migration.

### VPS backend and release operations

<!-- skill: affaan-m/ecc@deployment-patterns -->
- **deployment-patterns**: [Source](https://github.com/affaan-m/ecc/blob/main/skills/deployment-patterns/SKILL.md), [Skill page](https://skills.sh/affaan-m/ecc/deployment-patterns). Production configuration, deployment strategies, health checks, release verification, and rollback. Adapt examples to the actual stack, deployment tools, and host capacity.

Choose the deployment strategy and resource allocation by the target host's resources, the project's cost constraints, and acceptable downtime. For rollback, keep usable prior release artifacts and account for database migration compatibility. Upstream staging verification becomes a pre-release check within the project's existing verification process.

Keep deployment configuration, operating instructions, and rollback commands under the [project knowledge conventions](project-knowledge.md). Deploy and release only within the user's authorization, reporting the actual target, release identifier, verification results, and rollback readiness.
