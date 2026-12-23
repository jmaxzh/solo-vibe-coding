# Formal verification

Start a formal verification workflow only when the user explicitly requests formal verification, model checking, a formal proof, or maintenance of a formal check. Weigh the benefit against setup, rerun, and maintenance costs, and adopt checks under [project quality standards](quality-and-ci.md).

## Choose a method

- **Event ordering and state combinations**: for new TLA+ model checks of concurrency, retries, locks, or state transitions, use Everystate below if it supports the model, unless the user or project has chosen another checker. Model the smallest scenario that exercises the property, with actual atomic steps, failures, and consistency assumptions. A passing design model proves only that model; implementation conformance needs separate evidence.
- **Properties of code inputs and data structures**: prefer a verifier that works on the actual code and language; when none is available, consider [property-based tests](development.md#testing-and-verification) on the real code. Distinguish sampled testing, checks within stated bounds, and proofs under explicit assumptions.

## Establish and maintain a check

1. State the property, the harm from violating it in business terms, and the assumptions and bounds that limit the guarantee; the requirement stays in the feature spec.
2. Map model actions or proof obligations to the covered files, functions, and shared-state access, and check that modeled atomic steps match the implementation. Record the mapping, reproducible tool version, command, and last commit confirmed to match the code.
3. Run the check and prove it works by introducing a relevant defect into the guarded code in an isolated, reversible scope; restore and rerun. Replay counterexamples against the code before calling them implementation bugs. Distinguish modeling errors, actual defects, and inconclusive or unexecuted checks; report the resulting guarantee and exclusions.
4. Recheck the mapping when covered code, properties, or assumptions change, including moved functions and new writers of guarded state. Update verification from the intended behavior and code, rerun affected checks, and advance the sync record only after confirming both correspondence and results. A changed property needs a requirements basis; a stale model passing proves nothing about changed code.

Version models, harnesses, and properties with the project, and run them through the existing local/CI entry point.

## Upstream guidance

Generate a project-local verify skill only when a reusable skill entry is needed, keeping existing commands and document ownership.

<!-- skill: mattzcarey/everystate@formal-verification -->
- **Everystate formal-verification** for TLA+ model checking and counterexample traces. [Source](https://github.com/mattzcarey/everystate/blob/main/skills/formal-verification/SKILL.md) · [Skill page](https://skills.sh/mattzcarey/everystate/formal-verification)

<!-- skill: cursor/plugins@create-formal-verification-skill -->
- **create-formal-verification-skill**: [Source](https://github.com/cursor/plugins/blob/main/pstack/skills/create-formal-verification-skill/SKILL.md), [Skill page](https://skills.sh/cursor/plugins/create-formal-verification-skill). Select a costly, hard-to-test failure, establish one useful check, demonstrate that it detects a relevant defect, and leave a reproducible project entry.

<!-- skill: cursor/plugins@maintain-formal-verification-skill -->
- **maintain-formal-verification-skill**: [Source](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-formal-verification-skill/SKILL.md), [Skill page](https://skills.sh/cursor/plugins/maintain-formal-verification-skill). Bring existing verification back in line after changes, including merges or refactors that skipped checks; distinguish drift, intended behavior changes, and bugs.

For the Cursor creation workflow's TLA+/TLC route, read [statechart](https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md) from the same version and check its TypeScript runtime, mise, Java/TLC, and any requested image-rendering dependencies against the actual host. Inspect scripts before execution. Source instructions do not establish tool availability or expand task authorization.
