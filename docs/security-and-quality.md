# Security and engineering quality

**Direction.** Professional TypeScript and Rust engineering and maintained toolchains are requirements from the first implementation. **Proposal.** The controls below are acceptance criteria for future releases. Security claims should identify the exact build, host, capabilities and tests that support them.

## Protect the user's machine and work

Klisson handles untrusted source programs, notebook documents, exercise packs and extension packages. The editor decides which files, inputs and runtime capabilities to provide. A normal browser run should keep source and program input on the device.

| Boundary | Design to implement | Evidence to collect |
| --- | --- | --- |
| Browser compiler and runner | Keep work off the UI thread. Give the guest only the required WASI imports and a disposable virtual directory. Bound compile time, runtime, memory, output and file growth separately. Enforce cancellation from outside the worker. | Stop a long build and a long run. Verify bounded output, a responsive editor, isolated files and a usable next run. |
| Web UI and document rendering | Render program output as text. Sanitize notebook Markdown, use a restrictive Content Security Policy and gate imported resources. Keep host APIs, account data and live folder handles outside the guest. | Import a notebook containing markup. It opens for reading, runs only after a user action, and only approved resources load. |
| Desktop host | Scope IPC commands to selected folders and operations, validate paths after resolution, and account for symlinks. Keep the native compiler and run controls restricted to a deliberately trusted project. | A sandboxed run can read only mounted input. A native run identifies its permission level. Revoking folder access prevents future writes and preserves the edit. |
| Extensions | Prototype versioned manifests with declared capabilities. Evaluate isolated Wasm extensions first. Show the user which project resources an extension requests and make grants revocable. | A sample extension with no filesystem capability cannot access project files. Revoking or disabling it leaves the workspace usable. |
| Distribution and updates | Pin tools, verify digests against a trusted release manifest and authenticate the manifest and desktop updates. Keep release credentials apart from builds of contributor changes. Stage complete bundles before activation. | A corrupted bundle is rejected. An interrupted update recovers to a known-compatible, permitted version. Publish component versions, notices and fixes with the release. |

A browser worker keeps the UI responsive. The guest's actual authority comes from its host imports and the browser origin's privileges. A Wasm linear-memory cap covers guest memory only. Measure and bound the compiler, host buffers and virtual files separately. Assess stricter origin separation before the runner shares a site with any authenticated service. [WebAssembly security](https://webassembly.org/docs/security/) · [Tauri capabilities](https://v2.tauri.app/security/capabilities/) · [OWASP web frontend guidance](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html)

## Web and Rust implementation and maintenance

- Use TypeScript strict mode, checked runtime schemas for untrusted inputs and worker/IPC boundaries, pinned pnpm dependencies and a committed lockfile. Run type checking, formatting/linting, unit tests (Vitest candidate) and browser end-to-end tests (Playwright candidate), including actual production builds. Keep browser secrets out of client bundles and review dependencies and advisories.

- Prefer maintained dependencies in each applicable ecosystem. For a substantial dependency, record what it provides, the alternatives considered, its licence, update source and test coverage. Compilers, platform webviews and accessibility-capable editors are sensible places to evaluate that trade-off.
- Keep workarounds for upstream gaps removable, and review them on a schedule. The browser C23 library compatibility module (REL-01a) is checked against musl and wasi-libc every three months; each check is logged with the next due date in its [upstream log](https://github.com/Klisson-net/website_ide/blob/main/packages/c23-compat/UPSTREAM.md). After 20 checks (about five years), the routine stops and the approach returns to the owner for a decision.
- Pin a supported stable Rust release in `rust-toolchain.toml`, declare the minimum supported Rust version where relevant and commit the application `Cargo.lock`. Update through reviewed changes that run the target matrix. Track LLVM, sysroots and web dependencies as well as Cargo packages. [Rust toolchain overrides](https://rust-lang.github.io/rustup/overrides.html) · [Cargo lockfiles](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html)
- Use safe Rust by default. Keep necessary `unsafe` or FFI in small modules with documented safety invariants and focused tests. Bound parsing and allocations. Handle recoverable errors explicitly and give users a way to export an unsaved edit.
- Watch upstream security advisories, including RustSec. Triage affected targets, test a fix and publish the affected and fixed versions. If a pinned runtime becomes unsafe to offer, retain access to project source and explain how to choose a supported profile. [RustSec Advisory Database](https://rustsec.org/)

## Review a candidate release

| Area | Acceptance evidence |
| --- | --- |
| Web and integration | Run the documented pnpm typecheck, lint, test, production build and browser end-to-end checks; record browser versions and results. |
| Rust and integration (when present) | Run `cargo fmt --all -- --check`, `cargo clippy --workspace --all-targets --locked -- -D warnings` and `cargo test --workspace --locked` in the applicable implementation workspace. Build the actual Wasm and native targets with their supported features. |
| C/C++ profiles | Compile, link and execute programs on each advertised profile. Include a multi-file case, standard-library use and a diagnostic tied to the correct editor line. Document gaps with the compiler version. |
| Persistence | Round-trip an export, load the previous supported format, simulate an interrupted write and keep both copies of concurrent edits. Check a fresh browser profile and a desktop project folder. |
| Notebook and Academy | Check out-of-order cells, failure recovery and a clean run in page order. Reproduce the same assigned exercise bytes and reference answer on both clients. |
| Classroom usability | Measure first download and warm runs on named hardware and browsers. Complete the essential workflow with a keyboard, both themes, reduced motion and a screen reader. |

These are checks for implementation repositories as they appear. A documentation change here can be verified by following the links, validating the examples and checking the stated source.

## Optional Academy assistance

Treat model input and output as untrusted. Enforce scope, consent, source revisions, approved hints, resource limits and the no-solution policy outside the model. Keep learner code local by default, avoid exposing answer keys, verify model downloads and disable inference when assistance is off. Require adversarial, bilingual pedagogical, privacy and performance checks before release. [Companion release evidence](academy/companion.md#guardrails-and-release-evidence)

## If accounts or hosted services are proposed

Map which source files, progress records and identifiers leave the device and for what purpose. Design authorization for each project, private storage, transport security, account recovery, retention, deletion and export before enabling uploads. Keep diagnostics free of source text and personal data by default. Hosted execution would introduce a separate service for running untrusted programs and would need its own isolation, resource and abuse review.

[Execution and storage](architecture.md) · [Roadmap](roadmap.md)
