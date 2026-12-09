# Roadmap and decisions

**Current deliverable.** This repository contains the design handbook and illustrative fixtures. The stages below are a proposed build order. They carry no release dates or claims of implementation. Use the [implementation checklist](../TODO.md) for individual tasks and acceptance checks.

## Proposed milestones

| Stage | What a user can do at the end | How to demonstrate it |
| --- | --- | --- |
| 1. Local edit, run and recover | Open a browser workspace without an account, select an initial C or C++ profile, run on the device, save and export. | A C17 multi-file program, a C23 program and a C++17 standard-library program compile and run on the advertised profiles. Show a failed build, Stop, a warm rerun and import into a fresh browser profile. Publish download measurements and target limits. |
| 2. Desktop IDE | Open the exported project in a Rust-based desktop app, work in a local folder and choose a sandbox or trusted native target. | The same portable project yields the expected output. Show diagnostics, a recoverable save conflict and a useful message for an unavailable standard. Document the tested OS/toolchain matrix. |
| 3. Notebook prototype | Read a `.ccnb`, run individual cells out of order, inspect state through later runs and restart in a known order. | Demonstrate the [example session](notebooks.md), a failed cell with a correct source line, repeated execution and safe behavior around side effects. Record the engine decision and format limits. |
| 4. Academy pilot | Complete a reviewed sequence on the website or the IDE's Academy tab, from a short lesson to an exercise with a personal input file. | Give a class the same brief. Verify comparable inputs, reproducibility after export, cross-client checks, accessible feedback, playback of the reviewed French and English chapter videos in both clients, and an independent teacher's content review. |
| Academy world map, alongside the pilot | Navigate a global pixel-art map and matching isometric chapter areas to open exercises. | Show two distinct regions and a matching isometric prototype, test selection and checked progress in both clients, review original artwork and measure classroom performance before expanding chapter by chapter. [World map](academy/world-map.md) |
| 5. Broader IDE and advanced study | Choose more tested dialects, use deeper navigation and debugging, and follow specialized C/C++ tracks. | Publish tested support per target, exercise the debugger with a real project, and publish reviewed prerequisites, examples and rubrics for each added track. |
| Optional Academy companion, after the checker is dependable | Receive progressive, bilingual debugging hints without being given the solution. | Compare reviewed rules with optional on-device inference, verify consent, source localization, guardrails and disable behavior. Do not block the ordinary Academy on AI. |
| Later, by separate decision | Opt into account sync, install supported extensions or pursue a Klisson certificate. Each can advance independently when its prerequisites are met. | Sync needs restore and conflict tests. Extensions need a tested permission model and clear terms. Certification comes after mature courses, credible assessment and credential verification. |

Editorial design and low-cost notebook experiments can proceed while the first runtime is being evaluated. A milestone closes when someone can repeat its demonstration from a documented build.

## Decisions already given

- Development should proceed one reviewable feature or fix per AI task and commit, with explicit scope, verification and founder control. [Incremental development](development-workflow.md)
- The core tools should be free, modern, stable and open source, with C and C++ standards selectable for a project.
- 2026-12-07: the TypeScript-first web architecture with React/Astro, local Clang/Wasm and future Rust/Tauri native integration replaces the earlier mandatory Rust-first policy. Security, maintenance and professional code quality remain mandatory. [Technology stack and decision record](technology-stack.md)
- 2026-12-08: Monaco Editor is the editor for both the browser IDE and the desktop app, behind a small editor adapter so it can be replaced. The Rust desktop host does the native work. An own Rust editor engine is a long-term side project with no timeline (LATER-05). [Editor engine and adapter boundary](technology-stack.md#editor-engine-and-adapter-boundary)
- 2026-12-09: the browser C23 library compatibility module will be published as a small standalone repository on the owner's own GitHub account, entirely MIT-0 including its tests, that other projects using wasi-libc or musl can reuse until the C library adds those functions, rather than as a fork of either C library. Extensive automated testing is a condition of publishing it. Planned after REL-01c (REL-11). [Implementation checklist](../TODO.md)
- 2026-12-07: the first targets are C17, C23 and C++17; the two latest Chrome, Edge, Firefox and Safari releases plus Firefox ESR; and a 4 GB RAM laptop or Chromebook as the minimum device. A project is either C or C++. The goal is every C edition, chosen per project. [First targets](architecture.md#first-targets)
- 2026-12-07: the desktop IDE targets Windows 11 and 10, the three latest macOS releases on Apple silicon, and current Ubuntu LTS and Debian stable releases. [First targets](architecture.md#first-targets)
- Local browser execution, local saving, a desktop IDE, `.ccnb` notebooks and a shared Academy are part of the vision.
- The Academy should use a distinctive top-down pixel-art world map with a map for each chapter, zoomable matching isometric 3D areas, visible chapter names and exercise locations. [World map](academy/world-map.md)
- Every Academy chapter should include an integrated French and English video, initially produced by the founder and later by approved contributors.
- Advanced exercises should be able to give learners personal datasets after file handling has been taught.
- 2026-12-07: Klisson is open source. Platform code uses AGPL-3.0-or-later, course material and this handbook use CC BY-SA 4.0, and code examples use MIT-0. Distributing Klisson, or offering a modified version over a network, without providing its source needs a separate commercial licence from the owner. [Licences and permissions](source-and-permissions.md) Since 2026-12-09 no commercial licence is offered (below).
- 2026-12-07: outside contributors sign a contributor licence agreement. It lets the owner also license their contributions commercially, and promises that each contribution stays available under its open licence. [Contributor agreement](source-and-permissions.md#contributor-agreement)
- 2026-12-07: the project is renamed Klisson, because CITRON is already registered by other companies for software. The name is not registered as a trademark for now; the owner accepts the risk of another rename. [Name and trademark](source-and-permissions.md#name-and-trademark)
- 2026-12-07: chapter videos, with their captions and transcripts, use CC BY-SA 4.0, like the lessons. [Licences and permissions](source-and-permissions.md#what-each-licence-covers)
- 2026-12-09: Klisson's software stays free forever and is never sold, under an open edition pledge. No commercial licence is planned or offered. Any future income comes only from offers around the software, such as certificates, each decided separately. [Klisson stays free](free-forever.md)
- The optional Academy companion should coach rather than solve, prefer local inference and remain fully disableable. Provide simple and advanced customization.
- Account-free use is permanent; optional accounts and sync are deferred until demand, sustainable funding and privacy/recovery gates justify them. Certificates belong after the platform and courses are established.

## Web-first implementation sequencing

Prioritize the local compiler experiment and shared core, then the minimal browser IDE, public website and Academy pilot. Notebooks and language intelligence can advance in parallel after the core is stable; native desktop integration follows shared UI validation and is not required for the website launch. Accounts, extensions and certification remain independently gated. The detailed sequence and acceptance checks are in [Technology stack](technology-stack.md#implementation-sequence). Existing milestone numbers remain identifiers rather than a strict dependency chain.

## Open decisions

| Decision | Candidate to test or question to answer | Evidence that would settle it |
| --- | --- | --- |
| Further editions | Browser and desktop targets are decided. Which further C and C++ editions can be supported well on them? | Per-edition language and library coverage on each target, and a desktop compile/link/run matrix. [First targets](architecture.md#first-targets) |
| Desktop and web UI | Prototype shared React/TypeScript UI with Monaco, xterm.js and a future Rust/Tauri host. Validate language services and debugger integration per target. | Keyboard and screen-reader trials, typing responsiveness, multi-file diagnostics, dependency and maintenance review. |
| Notebook execution and interchange | How should state, declarations, redefinition, side effects, C++ lifetime and older files behave? Is a persistent kernel or restricted reconstruction suitable? | The same cell-order fixtures on candidate engines, a file-write case and an interrupted session. Record limits before assigning a stable format version. |
| Academy world map | Prototype PixiJS and Three.js over shared map data. Which art direction, zoom transition and rendering budgets produce a coherent overhead and isometric world? | Founder-reviewed art prototype, matching landmarks and exercise anchors, accessible fallback, and measured browser/desktop classroom performance. |
| Chapter video delivery | Which hosting, player and optional offline cache fit both clients without making videos a prerequisite? | Play both language versions, check captions and chapter links, and continue written practice after a media failure. Review rights, privacy and delivery cost. |
| Individual assignments | Should every advanced exercise have a generator? How are revisions and profile recovery presented to a class? | A pilot using two clients, a restored backup, an independent reference solution and teacher review of difficulty. |
| Academy assistance | Which rule-based hints, local model and runtime, if any, improve learning without giving away solutions? | Held-out bilingual exercise review, adversarial tests, network and hardware measurements, and a comparison with the rule-only baseline. [Companion](academy/companion.md) |
| Remaining rights terms | Contributor agreement signature bot, an exception for extensions that only call a published API, and whether to make the open edition pledge binding on a later organization. | Owner approval and legal review of any custom terms. [Permissions](source-and-permissions.md#still-open) · [Klisson stays free](free-forever.md) |
| Interface languages | Who translates and reviews the next languages (Latin-script ones such as Spanish and Italian first, then possibly Chinese, Arabic, Russian, Japanese and Korean; founder, 2026-12-09), which translation platform to use, and whether the Academy follows into further languages? | A pseudo-locale and a right-to-left pseudo-locale passing the browser tests, a reviewed sample language with a non-Latin script, and translator availability. [Interface languages](languages.md#open-decisions) |
| Accounts and credentials | Is account sync valuable enough to operate? What would a Klisson certificate attest to? | Demonstrated demand, a privacy and recovery design for sync, and a separately reviewed assessment and verification model for certificates. |

When a decision is made, record its date, scope, rationale, evidence and consequences in the relevant design page. Update this table and the user-facing guide in the same change.

[Project overview](../README.md) · [Technical architecture](architecture.md)
