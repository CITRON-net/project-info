# Technical architecture

**Direction (updated 2026-12-07).** TypeScript is the default for web applications and shared web contracts; WebAssembly is the browser execution target; Rust is reserved for the native desktop host and justified modules. Learners write real C and C++. Language versions are a user choice. Opening the website should be enough to compile and run a supported project on the user's own computer.

**Direction and proposal.** Start with an Astro public site, React workspace UI, shared TypeScript core and browser/native host adapters. Account-free use is permanent; account services are deferred. The [technology stack decision](technology-stack.md) records the approved direction, preferred dependencies and proof gates. No exact dependency versions or compiler release have been validated.

## What belongs where

| Component | Responsibility and candidate technology |
| --- | --- |
| Shared TypeScript core | Represent projects, standard profiles, notebook cells, diagnostics, Academy records and dataset versions. Keep contracts independent of DOM APIs, native paths and wall-clock time; share fixtures with Rust host adapters. |
| Public website | Astro static pages with React islands only where useful; lazy-load the IDE, Academy map and compiler. |
| Browser workspace | React + TypeScript with Vite, Monaco Editor and xterm.js candidates behind adapters. Measure input latency, accessibility and classroom performance. |
| Desktop IDE | Evaluate Tauri 2 with the same workspace UI and a Rust host for authorized folder operations and process management. A small, typed set of commands limits what the webview can request. |
| C/C++ tools | Evaluate Clang, LLD and target-specific C/C++ libraries. Try clangd for desktop completion, navigation and diagnostics. Record toolchain components, browser bindings and editor dependencies with their purpose, maintenance costs, licences and update paths. |
| Academy content | Share versioned lessons, original exercise contracts, generators and reference cases across both clients. Keep the content independent of the UI and learner progress. |
| Academy world map | Share versioned region layouts, terrain/landmark coordinates and stable chapter/exercise anchors. Evaluate PixiJS for 2D and Three.js for isometric 3D presentation adapters over the same world data. Keep learner progress independent of rendering and bound map asset/resource costs. [Map proposal](academy/world-map.md) |

[Tauri frontend guidance](https://v2.tauri.app/start/frontend/) · [Tauri capabilities](https://v2.tauri.app/security/capabilities/) · [clangd features](https://clangd.llvm.org/features)

**Proposal.** Keep the Academy assistance policy and deterministic hint selection in shared TypeScript code or a separately justified Rust module. An optional model adapter may run locally in a separate bounded worker or process; it receives only authorized evidence and cannot execute commands or grade work. [Learning companion architecture](academy/companion.md#evidence-before-ai)

## Execution targets

```mermaid
flowchart TD
    Action["Run from the IDE, notebook or Academy"] --> Snapshot["Capture source, profile and inputs"]
    Snapshot --> Target{"Execution target"}
    Target -->|Browser| Web["Browser compiler and Wasm runner"]
    Target -->|Desktop sandbox| Wasm["Desktop Wasm runner"]
    Target -->|Trusted desktop project| Native["Native compiler and child process"]
    Web --> Result["Diagnostics, output and exit reason"]
    Wasm --> Result
    Native --> Result
```

**Browser.** Download a versioned compiler bundle on demand. A worker runs a browser-hosted compiler and linker against a pinned sysroot (headers, libraries and startup files). The resulting WebAssembly program receives a limited WASI interface for streams and a virtual project directory. A native WASI SDK can build Wasm on a development machine. Delivering this experience in a browser also requires a *browser-runnable compiler and linker* and a compatible WASI host. Prove the whole path on both C and C++. [WASI SDK](https://github.com/WebAssembly/wasi-sdk) · [WASI](https://wasi.dev/)

**Desktop sandbox.** Start classroom projects, notebooks and imported exercises in a disposable Wasm workspace. A Rust runtime such as Wasmtime is a candidate. Use the same input fixtures and virtual filenames as the browser. Snapshot selected project files for each run. Present any generated files to the user before writing them back. [Wasmtime security model](https://docs.wasmtime.dev/security.html)

**Desktop native.** Let a user select a trusted project, an installed compiler and its libraries. Identify the selected executable and version before building. Run native output as a child process with the current user's OS permissions. A separate process helps with cancellation and crash recovery. Native build scripts and executables can still access that user's resources. Opening a downloaded project must leave execution under the user's control.

Across targets, attach a run ID and source revision to diagnostics, exit reason, duration and bounded output. Preserve edits made during compilation. A late result belongs to the revision that produced it. A stopped or obsolete run must never mark a newer Academy answer correct.

## Language standards and libraries

A saved profile should identify **language, ISO dialect, compiler build, target, sysroot/standard library and enabled extensions**. The language determines the driver, headers and runtime libraries. **Owner decision, 2026-12-07:** a project is either C or C++, never both. A `.c` file belongs to a C project and a `.cpp` file to a C++ project; a header follows the project's language. The browser loads only the C package for a C project and adds the C++ standard library only for a C++ project. Pass an explicit dialect. Never silently substitute the compiler default when reopening a project.

| Prototype profile | Evidence needed before offering it |
| --- | --- |
| C17, browser and desktop sandbox | Compile and link multiple `.c` and `.h` files. Run standard input/output, file I/O and negative diagnostic cases on both hosts. |
| C23, browser and desktop sandbox | Run the C17 cases with `-std=c23`, plus C23 additions such as `bool` and `nullptr` as keywords, `constexpr` objects, `typeof`, `#embed` and `<stdckdint.h>`. Headers such as `<stdbit.h>` come from the C library, not Clang: record any gap separately. |
| C++17, browser and desktop sandbox | Compile separate translation units and link the selected C++ standard library. Run strings, containers, RAII and I/O. Record the status of exceptions, threads and locale support separately. |
| Further published dialects, including C89, C99, C11, C++20 and C++23 | The owner's goal is every published C edition, chosen per project. Add profiles for older and newer standards as tested. Publish compiler feature coverage, library gaps and target restrictions. Distinguish experimental draft modes in the selector. |
| Native desktop profiles | Probe the user's installed compiler, dialect flags, target and libraries. Explain unsupported combinations and preserve the original selection. |

C23 and C++23 are commonly named for their revision cycles. Their published ISO editions are ISO/IEC 9899:2024 and ISO/IEC 14882:2024. A compiler accepting a flag is only one part of support. Record the test results alongside upstream language and library status in the release matrix. [C standard](https://www.iso.org/standard/82075.html) · [C++ standard](https://www.iso.org/standard/83626.html) · [Clang C status](https://clang.llvm.org/c_status.html) · [Clang C++ status](https://clang.llvm.org/cxx_status.html)

## First targets

**Owner decision, 2026-12-07 (F-03).** The first version is built and tested against these targets. Each release's test matrix fixes the exact versions.

| Area | Target |
| --- | --- |
| Language profiles | C17, C23 and C++17. C23 ships once the browser compile tests pass for its language and library features. |
| Browsers | The two latest major releases of Chrome, Edge, Firefox and Safari, plus the current Firefox ESR, on Windows, macOS, Linux and ChromeOS. On 2026-12-07 these were Chrome 158 and 159, Edge 157 and 158, Firefox 160 and 161, Firefox ESR 153 and Safari 26 and 27. [Chrome releases](https://chromiumdash.appspot.com/releases) · [Edge releases](https://learn.microsoft.com/deployedge/microsoft-edge-relnote-stable-channel) · [Firefox release calendar](https://whattrainisitnow.com/calendar/) |
| Phones and tablets | Not supported at first. Monaco does not support mobile browsers. [Monaco FAQ](https://github.com/microsoft/monaco-editor) |
| Minimum device | A laptop or Chromebook with 4 GB of RAM and an Intel N4500 or N100, or MediaTek Kompanio 520, class processor. The typical device is an 8 GB Windows laptop. [Google education device guide](https://services.google.com/fh/files/misc/find-your-chromebook.pdf) |
| Desktop operating systems | Windows 11, and Windows 10 22H2 while Microsoft still ships security updates for it (consumer updates run to October 2027), on x64. The three latest macOS releases on Apple silicon: macOS 27, 26 and 15 on 2026-12-07. Current Ubuntu LTS releases and Debian stable on x64: Ubuntu 24.04 and 26.04 and Debian 13 on 2026-12-07. Intel Macs and Chromebooks use the browser IDE. [Tauri prerequisites](https://v2.tauri.app/start/prerequisites) · [macOS 27](https://www.macrumors.com/2026/09/14/macos-golden-gate-marks-the-end-of-an-era-2/) |

**Desktop signing.** Notarized macOS builds need an Apple Developer Program membership (99 USD a year). Windows installers distributed directly need a code-signing certificate; Microsoft's Artifact Signing is open to individual developers only in the USA and Canada. MSIX packages published through the Microsoft Store are signed by Microsoft at no cost. SignPath Foundation's free signing for open source accepts only projects without commercial dual-licensing; since no commercial licence is offered (owner decision, 2026-12-09), Klisson may qualify, at SignPath's discretion. Linux packages need no paid certificate. Choose packages and signing in DESK-10. [Windows signing options](https://learn.microsoft.com/windows/apps/package-and-deploy/code-signing-options) · [SignPath terms](https://signpath.org/terms) · [Apple enrolment](https://developer.apple.com/support/enrollment/)

The interactive input bridge must not require JavaScript Promise Integration (JSPI) while Safari 26 is in the matrix. JSPI reached every engine only on 2026-09-14, with Safari 27. [JSPI support](https://web-platform-dx.github.io/web-features-explorer/features/wasm-jspi)

**Performance budgets.** Starting limits, to be confirmed by measurement on the minimum device (WEB-13).

| Budget | Limit |
| --- | --- |
| First download for a C project: compiler, linker, C library and headers, compressed | 30 MB |
| C++ standard library, downloaded on the first C++ build, compressed | 5 MB |
| Warm compile and run, one-file C program | 2 s |
| Warm compile and run, C++17 program using `iostream` and `vector` | 5 s |
| Start to first output with the toolchain cached | 10 s |
| Editor typing latency | 50 ms |
| Browser tab memory during a C++ compile | 1.5 GB |

WEB-01 measured the whole Clang 21 toolchain at 26.5 MB gzip (17.5 MB Brotli), of which the compiler and linker were 22.1 MB. Splitting by language therefore saves a few megabytes of download; the larger saving for C projects is compile time and memory. Evidence: `experiments/web-01-clang-wasm` in the [browser IDE repository](https://github.com/Klisson-net/website_ide).

If the C++17 `vector` program misses its budget or crashes the tab on the minimum device, raise the C++ minimum to 8 GB or ship C first. If school IT pins an older Safari or Firefox ESR, test it or document the gap.

## Persistence and recovery

| Data | Proposed store | Recovery contract |
| --- | --- | --- |
| Browser drafts, files and progress | Prefer OPFS for project/notebook bytes and IndexedDB (Dexie candidate) for versioned metadata, progress and settings. Provide an IndexedDB fallback where appropriate; prototype consistency across stores. | Confirm “saved in this browser” after commit. On quota failure keep the current edit, free replaceable assets first and offer export. |
| Compiler downloads | Versioned, digest-checked cache separate from user documents. | Stage and verify the whole bundle before activation. An interrupted update can be retried without losing drafts or mixing compiler and sysroot versions. |
| A folder chosen in the browser | Feature-detect directory access, request permission on user action and provide import/download everywhere. | On revocation keep the browser draft and offer reconnection. A browser-private store and a user-visible disk folder have different save indicators. |
| Desktop files | A folder chosen by the user, normal source files and `.ccnb` notebooks. | Write a temporary sibling and replace safely where supported. Detect on-disk changes since opening. Preserve both edits if they conflict. |
| Optional future account | Opt-in copies of selected projects or progress. Keep local-only operation available. | Version writes, retain both sides of conflicts, and cover export, restore and deletion before enabling sync. |

Keep related files and their revision metadata consistent during a save. Use revision checks for concurrent tabs. Preview an import and preserve the original bytes before migration or recovery. Test export and restore in a fresh browser profile, including the standard selection, active dataset and notebook source. A downloaded backup should work without an account. [Origin-private file system](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system) · [Directory picker compatibility](https://developer.mozilla.org/en-US/docs/Web/API/Window/showDirectoryPicker) · [Storage quotas](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)

## The first engineering experiment

Build a two-file C17 project and a C++17 project using `std::vector` in a clean browser profile. Compile, edit, rerun, stop a long run, export, and reopen on desktop. Record browser/OS, compiler and libraries, cold download bytes and time, warm build time, high-water memory where measurable, and behavior on a school laptop. Try disconnecting after the first successful load and record exactly what still works. Use those observations to pick the first supported profiles and publish any limits.

CODEX_C already documents a worker-based C17 pipeline, prepared input, virtual files and a pinned compiler bundle. It gives Klisson a control case for these experiments. Its implementation and release claims belong to the separate teaching project. [CODEX_C architecture at the reviewed revision](https://github.com/S-L-A-K-E-R/CODEX_C/blob/46aaf1ed8f66a2007e23a585c27ad47dbd2645d1/docs/ARCHITECTURE.md)

[Technology stack](technology-stack.md) · [Security and engineering quality](security-and-quality.md) · [Notebook design](notebooks.md) · [Roadmap](roadmap.md)
