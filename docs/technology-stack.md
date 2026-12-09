# Klisson technology stack and architecture decision

**Decision date:** 2026-12-07. **Status:** founder-approved architectural direction; candidate libraries, versions, deployment providers and performance claims require implementation evidence. This supersedes the earlier requirement to use Rust for most software and dependencies. It does not change the local-execution, open source, security, accessibility or incremental development commitments.

## Principles

- Permanent account-free access to the core IDE, notebooks and Academy. No server compilation or mandatory login at launch.
- Local-first: source, execution, progress and preferences remain on the device unless the user deliberately exports or opts into a later service. Offline operation after downloading required assets is a goal to test, not a promise of availability before setup.
- Share contracts and implementations across public applications, embedded exercises, notebooks and future desktop UI. Keep compute, persistence, rendering and content decoupled.
- Use maintained, portable components, pinned reproducible releases, and a small deployment footprint. No premature microservices, custom compiler, full extension marketplace or all-Rust frontend.
- Prefer stable, independently testable changes over rapid feature accumulation. Follow [incremental development](development-workflow.md).

## Preferred stack

| Layer | Choice / candidate | Rationale and boundary |
| --- | --- | --- |
| Primary web language | TypeScript (strict mode) | Typed contracts, broad browser integration and shared logic; compiles to JavaScript. |
| Public site | Astro | Static HTML and selective React islands, minimal JS for reading pages. |
| Interactive apps | React + Vite | Reusable IDE, notebook and Academy UI; lazy route bundles. Astro uses Vite internally. |
| Styling and state | Tailwind CSS + shared design tokens; Zustand candidate | Accessible consistent themes; local component state first, external store only for genuinely shared state. |
| Editor and terminal | Monaco Editor; xterm.js | Mature editing and terminal rendering, not the full VS Code extension system or a real shell by themselves. |
| Compiler and linker | LLVM/Clang + LLD built to Wasm; pinned sysroot and libc/libc++ | Real C/C++ compilation in a worker; separate browser-runnable compiler from the emitted program target. |
| Browser runtime | WebAssembly + limited WASI host | Separate execution worker with bounded capabilities, resources and cancellation. |
| Language intelligence | clangd / LSP | Desktop candidate; browser port, index size and latency require separate validation. |
| Storage | OPFS; IndexedDB with Dexie candidate; Cache API | File bytes, metadata/progress, replaceable asset caches; versioned adapters and exports. |
| Academy graphics | PixiJS; Three.js | Top-down pixel-art map and matching isometric chapter scenes from shared world data. |
| Interface languages | ICU MessageFormat catalogues (library chosen in I18N-02) + browser `Intl` | Every interface text by key, plurals per language, logical CSS for right-to-left; code views always left to right. [Interface languages](languages.md) |
| Content | Markdown / constrained MDX + JSON schemas | Versioned lessons, translations and exercise definitions independent of UI; never execute arbitrary learner-supplied MDX. |
| Offline | Service worker / PWA | Cache explicitly versioned routes/assets, show availability and manage updates. |
| Build & CI | pnpm, GitHub Actions | Lockfile, pinned Node/pnpm, reproducible build and deployment checks. |
| Testing | Vitest + Playwright | Contract/unit fixtures, real browser flows and target matrix; Rust tests when applicable. |
| Hosting | Cloudflare Pages + R2 candidates | Static distribution; large toolchain objects separate from site assets; provider-independent manifests. |
| Future desktop | Tauri + Rust | Shared React workspace with native file/process integration and limited IPC; evaluate Wasmtime for desktop sandbox. |
| Future accounts | Supabase Auth + PostgreSQL candidates | Optional cloud sync behind adapters; no initial backend, gated by sustained funding and privacy review. |

Rust compiled to Wasm remains an option for a measured compute bottleneck, portable parser or native/shared algorithm. It does not inherently accelerate DOM-heavy rendering and creates binding, packaging and debugging overhead. Prototype with TypeScript first, profile, and compare before introducing a Rust module. Native desktop integration is a natural Rust use case. Exact versions and dependencies must pass their own review.

## System layout and contracts

```mermaid
flowchart TD
    Site["Astro public website"] --> IDE["React IDE / notebooks"]
    Site --> Academy["React Academy / map"]
    IDE --> Core["Shared TypeScript core and editor"]
    Academy --> Core
    Core --> Browser["Browser host: Clang Wasm + WASI"]
    Core --> Local["Local persistence: OPFS / IndexedDB"]
    Core --> Desktop["Future Rust / Tauri host"]
    Local -. optional sync .-> Cloud["Future Auth + PostgreSQL"]
```

The core owns portable project, profile, diagnostic, run, exercise and notebook contracts, not DOM rendering or native file handles. UI applications consume the same compiler, editor, persistence and validation adapters. Capture immutable source snapshots, run IDs and typed diagnostics; never let stale results update newer code. An illustrative contract (not a frozen API):

```ts
interface CompilerProfile {
  language: "c" | "cpp";
  standard: string;
  toolchainId: string;
  target: string;
  sysrootId: string;
  optimization: 0 | 1 | 2 | 3;
  warnings: boolean;
}
interface ProgressStorage {
  load(): Promise<unknown>;
  save(progress: unknown): Promise<void>;
  export(): Promise<Blob>;
}
```

Replace unknown with a versioned validated progress schema before release. Define separate compile/run, cancel, storage and language-service interfaces and test them against fixtures. Use an embeddable editor component with IDE, notebook, exercise and read-only modes. Course authors should not need React or graphics knowledge.

## Editor engine and adapter boundary

**Decision (2026-12-08).** Monaco Editor is the editor for both the browser IDE and the desktop app. On the desktop, the Tauri webview shows the same Monaco-based workspace, and the Rust host does the native work: folders and files, native compilers, processes and the sandbox. Monaco must stay highly customizable (themes, keybindings, fonts, diagnostics and the modes listed above).

**Adapter boundary.** Monaco is a replaceable implementation, not part of the shared contracts. IDE, notebook and exercise code talk to a small editor interface owned by the shared editor package (IDE-20): open and replace a document, read and apply edits, selections and cursors, diagnostics markers, read-only state, themes, keybindings and focus, and change events. Monaco types stay inside the Monaco adapter. A second engine then needs a new adapter and the same adapter tests, not changes across the workspace.

**Long-term idea, no timeline.** The founder would like Klisson to become a fully Rust project over time. Once the main platform is finished, a side project may build a desktop editor engine in Rust, from scratch or by reusing open source work. This is tracked as LATER-05 in the [implementation checklist](../TODO.md#10-later-independent-decisions) and is not a prerequisite for any milestone. For comparison, Code::Blocks, Geany and Notepad++ embed Scintilla, Dev-C++ uses SynEdit, and JetBrains IDEs use the editor of their own IntelliJ Platform.

Candidates to study when the item starts, each needing a licence and maintenance review against AGPL-3.0-or-later:

| Candidate | What it offers | Licence to confirm at the time |
| --- | --- | --- |
| [Zed](https://github.com/zed-industries/zed) | Rope, multi-buffer and editor crates, and the GPUI framework | Mostly GPL-3.0-or-later; GPUI is Apache-2.0 |
| [Lapce](https://github.com/lapce/lapce) | Pure-Rust editor with the Floem UI framework and a rope inherited from xi-editor | Apache-2.0 |

Whatever is chosen must pass the same adapter tests as Monaco, plus the accessibility, input-latency and projector checks in IDE-18 and IDE-20, before it replaces Monaco anywhere. The browser IDE keeps Monaco unless a Rust engine compiled to WebAssembly is separately measured and approved.

## Browser compiler and runtime

Load the compiler on first use, show progress, verify an authenticated manifest and cache by version/digest. Compile with a pinned Clang/LLD and sysroot, producing a Wasm guest, then run with a restricted WASI host in a separate worker. Never expose live filesystem handles, arbitrary network or account tokens to the guest. Apply compile/run timeouts, memory/output/file quotas and independent cancellation; terminate/recreate workers as necessary. Render output as text. WebAssembly alone does not provide a complete OS or sufficient security without careful host imports.

Start with C17, C23 and C++17 fixtures. Add C89/C99/C11 and C++98/11/14/20/23 or later profiles only after real language and library coverage checks. [First targets](architecture.md#first-targets) Explicitly identify compiler version, standard, optimization/warnings, target and libraries; never silently downgrade. A compiler accepting a flag does not imply full ISO or library support.

```sh
# Illustrative command for a configured toolchain, not a browser shell:
clang --target=wasm32-wasi -std=c17 -O0 -Wall -Wextra main.c -o main.wasm
```

Test multiple files, headers, stdio and file I/O, C++ containers/RAII, diagnostics and interruption. Interactive scanf needs a verified input bridge; evaluate shared memory/Atomics in a worker with cross-origin isolation (COOP/COEP) or an alternative compatible approach. Provide a clearly labelled prepared-input mode if interactive input is unavailable. Test repeated prompts, EOF and Stop while waiting. Threads, sockets, debugging, native OS libraries, C++ exceptions and custom libraries are target-dependent; expose only tested capabilities. WASI SDK alone does not supply a browser-hosted compiler. Evaluate BrowserCC or other maintained builds; use Emscripten when appropriate for a different web target, not as proof of a browser-resident compiler.

## Website, routing and shared source

Proposed routes on one initial application origin:

| Route | Responsibility |
| --- | --- |
| / | Welcome, project overview and launch links |
| /ide | Browser IDE |
| /academy | Courses, progress and world map |
| /notebooks | Portable .ccnb notebook experience |
| /docs | User and developer documentation |
| /download | Desktop information when available |
| /community | Contributions and project links |
| /support | Donations and funding transparency |
| /account | Reserved for future optional accounts |

Do not load compiler or map assets on the landing page. Share storage on the same origin initially; review origin isolation before authenticated services, and verify cross-origin asset headers, embedded media, CSP, routing/reloads and offline navigation. An authenticated site must not weaken runner isolation.

The existing organization has dedicated repositories: [desktop-ide](https://github.com/Klisson-net/desktop-ide), [website_ide](https://github.com/Klisson-net/website_ide) and this handbook. A `website_courses` repository for the course website is planned. Preserve existing repos and names. The preferred software layout is a shared pnpm workspace/monorepo or explicitly versioned shared packages across those repos. Logical package boundaries: core, compiler, editor, storage, ui, i18n and shared Academy contracts; application boundaries: public web, IDE, Academy, future desktop. Toolchain builds and educational content may live separately if release and authoring workflows justify it. Choose actual repo mapping after inspecting current organization changes; no repo rename, migration or duplication is authorized by this document.

## Academy and notebooks

Use original top-down pixel-art maps with PixiJS and matching isometric scenes with Three.js as candidates. Share versioned chapter/region IDs, terrain, coordinates, landmarks and exercise anchors; no progress depends on rendering. Keep chapter labels and exercise links synchronized, lazy-load scenes, suspend background rendering, and provide keyboard/list and reduced-motion fallbacks. Preserve bilingual lessons, videos, original exercises, personal file challenges, deterministic checking and the optional learning companion policy. See [world map](academy/world-map.md), [authoring](academy/authoring.md), [companion](academy/companion.md) and [notebooks](notebooks.md). The .ccnb format and out-of-order cell semantics remain separate engineering experiments.

## Local data and future accounts

| Data | Initial storage |
| --- | --- |
| Project sources, folders, notebook documents | OPFS with feature-detected fallback |
| Progress, XP, achievements, revisions and settings | IndexedDB (Dexie candidate) |
| Theme/language boot preferences | localStorage when appropriate |
| Compiler, media and replaceable assets | versioned Cache API / OPFS |

Browser-private storage is not a user-visible disk folder or a backup. Request persistent storage where appropriate, handle denied requests/quota/eviction and provide ZIP/project/notebook/progress export and restore. Feature-detect directory access; preserve drafts when permissions are revoked. Cross-store commits need revision checks and recoverable journaling or another tested consistency strategy.

Cloud sync later can add an authenticated storage adapter, selected-project opt-in, conflict-safe synchronization, recovery, account deletion, data export and per-project authorization. Keep local-only usage independent of account availability. Public profiles, online sharing, classroom management and certificates need separate privacy/security and assessment decisions. Never require cloud signup for ordinary learning. No hosted execution, telemetry or learner-code uploads by default.

## Deployment and sustainability

Begin with static hosting and a custom domain, GitHub source and CI, HTTPS, and a versioned artifact host. Cloudflare Pages/R2 is a preferred candidate, not an irrevocable provider choice. Pages has documented per-file size limits (check current limits before deploying); larger compiler bundles may need R2 or equivalent. Confirm correct Wasm MIME, range/download support, CORS/CORP, COOP/COEP and cache headers in production. Use custom domains and portable build artifacts; track current quotas, billing, operations, storage, request costs, media delivery, alerts and rollback.

Illustrative launch budget, not a quote: a typical domain might cost EUR 10–30/year, static hosting and artifact distribution could fit free allowances, and no database/auth/server compilation is required. Actual domain, requests, storage, video hosting and traffic can change the total. Before enabling accounts, evaluate real monthly recurring donations, recurring costs, a contingency buffer, privacy/support workload and spending limits; choose free or paid auth/database only when justified. Free tiers may change and are not an SLA.

For capacity planning: 10,000 daily users x 10 runs/day x 30 days = 3,000,000 local compile/run requests, not server compilation jobs. 10,000 first downloads x 65 MB = 650 GB of initial transfer, assuming a 65 MB package (illustrative, not measured). Updates, retries and cache eviction increase transfer. Measure actual package size and classroom startup rather than promising a fixed download or zero hosting bill.

## Implementation sequence

Each stage is a collection of separate checklist bricks, not a single commit. Use the existing [TODO](../TODO.md) IDs, record reproducible tests, and obtain founder approval before expanding scope.

| Order | Work | Evidence gate |
| --- | --- | --- |
| 1 | Local runtime proof | C17 multi-file and C23 fixtures, C++17 vector fixture, interactive input, cancellation, bounded guest, cold/warm timing and cached/offline rerun. |
| 2 | Shared core | Versioned project/run/storage interfaces and fixtures; export/import and failure recovery. |
| 3 | Browser IDE MVP | Monaco/terminal, file tree, Run/Stop, diagnostics, profile selector, save and export on advertised browsers. |
| 4 | Public website | Astro routes, responsive bilingual navigation, documentation, donation information and static deployment without compiler download on homepage. |
| 5 | Academy | Reviewed course pilot, shared checker/editor, progress, original map with coherent 2D/isometric prototype and accessible fallback. |
| 6 | Advanced tooling | Notebooks, broader language profiles, language intelligence/debugging and offline enhancements, individually validated. Notebook research may run earlier. |
| 7 | Desktop | Shared UI in Tauri, Rust permissions, real folders, portable sandbox and explicitly trusted native toolchain. |
| 8 | Connected ecosystem | Optional accounts and sync only when sustainable; extensions, classrooms and certificates separately reviewed. |

Publish measured results on named school hardware, browser/OS versions, exact tools, memory, input latency, download bytes, compile time, storage recovery, accessibility and security tests. Do not mark checklist items complete based on this design decision alone. Dependency licence and attribution review is mandatory, including compatibility with Klisson's AGPL-3.0-or-later code licence. [Licences and permissions](source-and-permissions.md)

## Primary references

- [TypeScript](https://www.typescriptlang.org/) · [React](https://react.dev/) · [Astro](https://docs.astro.build/) · [Vite](https://vite.dev/) · [pnpm](https://pnpm.io/)
- [Monaco](https://github.com/microsoft/monaco-editor) · [xterm.js](https://xtermjs.org/) · [clangd](https://clangd.llvm.org/)
- [BrowserCC](https://github.com/BertalanD/browsercc) · [WASI SDK](https://github.com/WebAssembly/wasi-sdk) · [browser WASI shim](https://github.com/bjorn3/browser_wasi_shim) · [Emscripten](https://emscripten.org/) · [SharedArrayBuffer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer)
- [OPFS](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system) · [Dexie](https://dexie.org/) · [PixiJS](https://pixijs.com/) · [Three.js](https://threejs.org/)
- [Tailwind](https://tailwindcss.com/) · [Zustand](https://zustand.docs.pmnd.rs/) · [Vitest](https://vitest.dev/) · [Playwright](https://playwright.dev/)
- [Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/) · [R2 pricing](https://developers.cloudflare.com/r2/pricing/) · [Tauri](https://v2.tauri.app/) · [Supabase](https://supabase.com/docs) · [PostgreSQL](https://www.postgresql.org/)

[Architecture](architecture.md) · [Security and quality](security-and-quality.md) · [Roadmap](roadmap.md) · [Implementation checklist](../TODO.md)
