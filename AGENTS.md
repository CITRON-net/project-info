# Working on Klisson

Klisson is a free, open source C/C++ platform in design. **Use TypeScript for web UI and shared web contracts, WebAssembly for local C/C++ execution, and Rust for the future native host and justified modules.** Follow the [technology stack decision](docs/technology-stack.md). Stability, security and professional-quality engineering apply from the first implementation. In this repository the deliverable is documentation and illustrative examples.

## Before changing anything

1. Read the [public overview](README.md) and [roadmap and decisions](docs/roadmap.md). Identify the audience, target and whether the item is founder direction, a proposal or an open decision.
2. Read the technical or editorial page for the change. Check the implementation repository and its own instructions when reporting implemented behavior. A plan or a predecessor project's capability is insufficient evidence of a shipped Klisson feature.
3. Preserve the user's stated scope. For a new recommendation, give the reason and a test that could disprove it. Record an owner decision when it actually happens.

## One brick at a time

**Mandatory workflow for AI-assisted changes.** Implement only one explicitly requested, independently reviewable feature or fix per task and commit, including necessary focused tests and documentation. Use a task ID from the [implementation checklist](TODO.md) where applicable. Inspect existing edits and the relevant design first; state scope, non-goals and acceptance checks. Do not refactor, reformat, rename, upgrade dependencies or change unrelated behavior without a task-specific reason. If expanding scope is necessary, explain why and obtain approval before doing so. Review the entire diff, report actual verification and limitations, and commit/push only as authorized by the founder. Never overwrite unrelated edits. [Incremental development policy](docs/development-workflow.md)

## Guidance by task

- **IDE and runtime.** Share typed contracts and reusable components across clients. Use Rust for native integration or benchmark-justified modules; review new dependencies and deviations from the agreed stack. Preserve local operation, explicit language standards, bounded execution, actionable diagnostics and exportable work. Verify behavior on the actual advertised target. [Architecture](docs/architecture.md) · [Security and quality](docs/security-and-quality.md)
- **Notebook.** Respect `.ccnb`, selectable cell order and the implicit-`main` use case. Keep session state separate from the document. Treat schema version 0 and the proposed execution semantics as experimental. Maintain the example and its expected run orders together. [Notebook proposal](docs/notebooks.md)
- **Academy.** Use edition-specific sources, original teaching material, reviewed solutions and versioned generators. Keep one exercise identity and grading contract across the website and IDE. Personal inputs are for practice. Preserve the optional companion's learning-only scope, progressive hints, local preference and no-solution policy; no model may grade, edit learner code or bypass the checker. [Companion](docs/academy/companion.md) [Authoring guide](docs/academy/authoring.md)
- **Academy map.** Preserve the top-down pixel-art world and matching isometric chapter views, stable content IDs, original assets, accessible list navigation and measured classroom performance. Keep map presentation separate from grading. [World map](docs/academy/world-map.md)
- **Interface.** Keep editing and learning accessible to a keyboard user and readable on a projector. Preserve clear save locations, execution targets and state labels in both themes. [Interface design](docs/interface.md)
- **Foundations.** Apply the rules that are costly to retrofit from the first line of a feature: versioned stored records under a local profile, portable project paths, named commands, design tokens, accessibility and error codes checked in CI, local-only problem reports, an erasable data inventory, generated licence notices, relocatable builds and enforced size budgets. [Foundations that are costly to add later](docs/long-term-foundations.md)
- **Rights.** Describe Klisson as open source. Platform code is AGPL-3.0-or-later, course material and this handbook are CC BY-SA 4.0, and code examples are MIT-0. Keep software, course material, dependencies, extensions and student work distinct. Commercial licences and the terms still open are the owner's decisions. [Licences and permissions](docs/source-and-permissions.md)

## Leave a verifiable handoff

Identify the paths changed, the actual checks performed and any remaining open choice. For a documentation-only change, verify links, samples, claims and terminology. For an implementation experiment, record reproducible inputs, target/toolchain versions, output and limitations before updating the roadmap. Archive each finished task's logs, screenshots and scripts in its folder under [`evidence/`](evidence/README.md), which says what to keep and what to leave out. Keep private user data and credentials out of examples.

This file is the shared briefing for Codex, ChatGPT and Claude. Each implementation repository has its own `AGENTS.md`, imported by its `CLAUDE.md`, that links back here and lists that repository's setup, build and check commands: [website_ide](https://github.com/Klisson-net/website_ide/blob/main/AGENTS.md) and [desktop-ide](https://github.com/Klisson-net/desktop-ide/blob/main/AGENTS.md). A new implementation repository gets the same pair of files in its first commit. In a new chat without a repository, provide this file or its GitHub URL explicitly along with the local project instructions.
