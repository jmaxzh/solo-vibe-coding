# Personal defaults

These are the author's defaults. They apply only where the user, the project's instructions (such as `AGENTS.md`), and its existing choices are silent; any of those takes precedence. Adopt a fitting default directly; compare alternatives only when business constraints clearly require it, explaining the basis and costs.

## Technology stack

| Scenario | Default |
| --- | --- |
| Desktop | Tauri + Rust, with React frontend |
| Backend | Go + Gin |
| Database | MySQL |
| Public website, SEO, static site | Next.js + React |
| Functional web application | React |
| Mobile | React Native; native development when the interface is confirmed to have very few, simple screens |

## Deployment

- **Frontend**: all web frontends on Cloudflare. New static sites and SPAs use Workers Static Assets; existing Pages deployments stay during unrelated maintenance.
- **Backend**: all backend services on a single VPS, including the application and the databases, caches, message queues, and background workers the project actually uses.
- Prefer Cloudflare's free tier. [Production deployment](deployment.md) covers verifying costs, releases, and rollback.

## Repository and CI

- GitHub for hosting and GitHub Actions for CI/CD.
- Run jobs on a self-hosted runner on the user's designated Windows machine, Mac, or VPS. Use GitHub-hosted runners only when current billing confirms they are fully free for the repository. [CI platform and runner selection](quality-and-ci.md#ci-platform-and-runner-selection) covers setup, costs, and isolation.
