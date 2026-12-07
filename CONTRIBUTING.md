# Contributing to Klisson's foundations

This repository is the public handbook for a project in design. Contributions can clarify a user workflow, document an engineering experiment, improve an exercise, or turn a proposal into a decision with supporting evidence.

| Change | Start with | What to include |
| --- | --- | --- |
| Product behavior or interface | [User guide](docs/user-guide.md) and [interface design](docs/interface.md) | Describe what a user does, what they see and whether the behavior is proposed or available in a named build. |
| Web/native architecture, runtime or saving | [Architecture](docs/architecture.md) and [quality expectations](docs/security-and-quality.md) | State the target, compiler/library versions, working example and any limits or data-recovery implications. |
| Notebook behavior or format | [Notebook proposal](docs/notebooks.md) and [example](examples/first-session.ccnb) | Include the cell order, expected output or diagnostic, and what happens after restart. Keep the fixture and specification consistent. |
| A lesson or exercise | [Curriculum](docs/academy/curriculum.md) and [authoring guide](docs/academy/authoring.md) | Name the learning goal, prerequisite, language edition, original source or inspiration, inputs and independently checked results. |
| A new project decision | [Roadmap and open decisions](docs/roadmap.md) | Record what was decided, by whom and when, with the evidence and affected documents. |

Keep each change to one independently reviewable feature or fix, with a specific goal, non-goals, verification evidence and a focused commit. AI-assisted work follows the same scope and review policy. [Incremental development](docs/development-workflow.md)

Use a descriptive issue or pull request in this repository for a documentation change. Check relative links, source citations and examples before submitting. Route implementation changes to the corresponding [desktop IDE](https://github.com/Klisson-net/desktop-ide) or [browser IDE](https://github.com/Klisson-net/website_ide) repository. Course website changes will have their own repository once it exists. Contributions are made under the licence of the files they change: CC BY-SA 4.0 for documentation and course material, MIT-0 for code examples and AGPL-3.0-or-later for platform code. Once the project's contributor licence agreement is published, outside contributors sign it once before their first contribution is merged. [Contributor agreement](docs/source-and-permissions.md#contributor-agreement) Changes to licence terms belong to the project owner. [Licences and permissions](docs/source-and-permissions.md)

For work with Codex or ChatGPT, share the [agent instructions](AGENTS.md) together with the task and the relevant design page. The [Claude entry point](CLAUDE.md) imports the same instructions.
