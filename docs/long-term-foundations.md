# Foundations that are costly to add later

**Proposal, 2026-12-09.** Some qualities cost little when the first lines of code respect them and a great deal once hundreds of components, stored files and classrooms depend on the opposite. The founder asked for a review of these long-term concerns so that everything built from now on is ready for them. This page records that review: what the handbook and checklist already cover, and, for each gap, why it is costly later, a rule for new code, a test that could disprove the rule, and a checklist task. Nothing on this page is implemented yet, and each rule stays a proposal until the founder accepts it.

**How to use this page.** Before starting a task, check whether it touches a section below and apply its rule. If a rule turns out to be wrong, change it here with the reason rather than quietly ignoring it. Interface languages, scripts and right-to-left layout have their own page and tasks (I18N), so this page only points to them where text is involved.

## Already covered

The review found these concerns already handled well enough that new rules would only repeat them. A task listed here still has to be done; the point is that its design already prevents a costly retrofit.

| Concern | Where it is handled |
| --- | --- |
| Interface languages, scripts and right-to-left layout | Owner direction of 2026-12-09, with its own handbook page and I18N tasks |
| Boundaries between untrusted source, compiler, guest program, imports, storage and toolchain | [Minimal threat model](security-and-quality.md#minimal-threat-model) (F-10); the browser IDE build already sets a restrictive Content Security Policy (`apps/ide/vite.config.ts` in website_ide) |
| One workspace shared by the browser and desktop apps | [Repository and package map](https://github.com/Klisson-net/desktop-ide/blob/main/docs/repositories-and-packages.md) and [desktop host](https://github.com/Klisson-net/desktop-ide/blob/main/docs/desktop-host.md) (F-01, F-11); `packages/core` in website_ide is compiled without DOM or Node.js types, so it cannot depend on the browser by accident |
| Replacing the editor | Editor adapter boundary (IDE-20, LATER-05) in [technology stack](technology-stack.md#editor-engine-and-adapter-boundary) |
| Offline use and toolchain updates | WEB-13, WEB-15, SITE-06 and the service worker row of the [technology stack](technology-stack.md#preferred-stack) |
| Project, notebook and course formats | CORE-01 (the project manifest already has `formatVersion` 0 and reports an unsupported version), NB-01 and NB-11, AC-01, AC-02 and AC-10 |
| Accounts and sync | Deferred with conditions (LATER-01, LATER-02); [persistence table](architecture.md#persistence-and-recovery) and origin separation in the threat model |
| Accessibility target and themes | WCAG 2.2 AA proposed in [interface design](interface.md#checks-for-a-design-review); IDE-18, AC-14, MAP-11 and REL-05 |
| Performance on the minimum device | [Budgets](architecture.md#first-targets) agreed in F-03; WEB-13, REL-06 and MAP-12; the toolchain bundle budget is already checked in CI |
| Dependency review and release versioning | F-07, F-09 and REL-10 |

## What was missing, ranked by importance

The rank weighs how much a fix would cost later against how soon the first affected code is written. Each section below follows the same order.

| Rank | Concern | Why it is costly later | Tasks |
| --- | --- | --- | --- |
| 1 | [Stored data and exchanged files carry a version](#1-stored-data-and-exchanged-files-carry-a-version) | Data written by a released version stays on learners' devices for years. Without a version, an ID and a revision on each record, a later release cannot migrate it safely or sync it. | F-13 |
| 2 | [Project files that survive every operating system](#2-project-files-that-survive-every-operating-system) | A project can hold `Main.c` and `main.c` in the browser, then lose one when unpacked on Windows or macOS. Renaming files later also means rewriting learners' `#include` lines. | CORE-08, IDE-11 (wording) |
| 3 | [Every action is a named command](#3-every-action-is-a-named-command) | Custom shortcuts, a command palette, desktop menus and extensions all need a list of every action. If buttons call code directly, each of those features has to rewire every button. | F-14 |
| 4 | [Colours and sizes come from design tokens](#4-colours-and-sizes-come-from-design-tokens) | Every colour written directly into a component has to be found again for each new theme, contrast mode or brand change. SITE-03 plans shared tokens only after the IDE is built. | F-15 |
| 5 | [Accessibility checked on every change](#5-accessibility-checked-on-every-change) | REL-05 audits accessibility just before release. By then the file tree, tabs, floating terminal and map exist, and fixing their keyboard and screen reader behaviour means rewriting them. | F-16, definition of done |
| 6 | [Personal data: show it, export it, erase it](#6-personal-data-show-it-export-it-erase-it) | Export-everything and erase-everything are hard to make complete once data is spread over stores nobody listed. A public site also needs its legal and privacy notices from its first day. | IDE-25, SITE-07 |
| 7 | [Licence notices and the source link ship with every build](#7-licence-notices-and-the-source-link-ship-with-every-build) | Collecting notices by hand for each release is error-prone and grows with every dependency. The AGPL source link must be right from the first public deployment, and mirrors inherit it. | F-07a |
| 8 | [Vulnerability reports and EU product-security rules](#8-vulnerability-reports-and-eu-product-security-rules) | No private channel exists for security reports. EU Cyber Resilience Act duties would apply if the software were ever supplied commercially, and a bill of materials cannot be rebuilt for releases already shipped. | F-17 |
| 9 | [Errors have codes; problem reports stay on the device](#9-errors-have-codes-problem-reports-stay-on-the-device) | Without telemetry, user reports are the only way to learn about classroom bugs, and they help only if they identify the build and the error. Adding codes after hundreds of messages exist means auditing every one. | F-18 |
| 10 | [Classrooms, school networks and self-hosting](#10-classrooms-school-networks-and-self-hosting) | Thirty learners starting together download about 700 MB through one school connection; school filters block unknown addresses; some schools want their own copy. Each is easy if no address is hard-coded and storage has profiles, and costly otherwise. | F-19, LATER-06 |
| 11 | [Performance budgets enforced by CI](#11-performance-budgets-enforced-by-ci) | The app's own code grows a little with each change. On a 4 GB Chromebook each dependency counts, and removing a heavy one late is a rewrite. Only the toolchain size is checked automatically today. | F-20 |

## 1. Stored data and exchanged files carry a version

**Why it is costly later.** Once a release writes drafts, settings or progress into a learner's browser, those bytes stay there for years and cannot be fixed in place. A later release that cannot tell which version wrote a record cannot tell an old layout from a corrupted one. Two tabs running different releases after an update can overwrite each other's data. Records without stable IDs and revisions would have to be migrated blind before any sync or export-everything feature could work.

**Already in place.** The project manifest has `formatVersion` 0 and reports an unsupported version without guessing (CORE-01). The `.ccnb` draft has a format version (NB-01), Academy records have revisions (AC-01, AC-10), and IDE-11 asks for versioned drafts. What is missing is one rule that every stored record and exchanged file follows, a rule for data written by a newer release, a profile namespace and a list of every store.

**Rule for new code.**

- **One envelope.** Every record Klisson stores (settings, draft metadata, progress, attempts, assignment keys, recovery copies) and every file it exports (project archive, `.ccnb`, progress backup, exercise pack) states its kind and format version. Each user record also has a random stable ID, never a storage auto-increment number, a revision that increases on every write, and the Klisson version that last wrote it.
- **Forward migrations, tested on real old data.** A release that changes a format ships a migration from every supported older version. It keeps the old bytes until the migrated copy is committed, and its tests use fixtures written by the actual older release.
- **Newer data is never rewritten.** A record written by a newer Klisson, for example by a tab left open across an update or by a newer desktop install, opens read-only. Its bytes are kept, and the message says which version is needed. Nothing "repairs" it.
- **A profile namespace from the start.** All learner data lives under a local profile ID, even while there is only one profile. This costs one path segment now. It makes export and erase (section 6), shared classroom computers (section 10) and a later sync possible without moving anyone's data.
- **A data inventory.** One registry in the storage package lists each store: its record kinds, where it lives (OPFS, IndexedDB, Cache Storage or `localStorage`), whether it holds user data or a replaceable cache, and how long it is kept. Code cannot open a store that is not registered, so export-everything and erase-everything can never miss one.
- **Settings have scopes.** Each setting has a stable ID, a type, a default and a scope: device (layout, theme), profile (display name, companion), project (language standard) or managed (preset by a school, section 10). IDE-17 implements the settings; the scope decides where a value is stored and what travels with an exported project.
- **Public links are a format too.** Chapter, exercise and documentation addresses use stable content IDs (AC-03) and keep redirecting after a rename, because teachers paste them into their own course documents.

**Test that could disprove the rule.** Open fixtures written by the previous release and by an invented future release. Any data lost in migration, or any future record that gets rewritten, shows the rule is not enforced.

**Task.** F-13 in [section 0 of the checklist](../TODO.md#0-project-foundations-and-engineering-gates). IDE-11, IDE-17, IDE-21 and AC-10 build on it.

## 2. Project files that survive every operating system

**Why it is costly later.** The browser's virtual file system is case-sensitive and accepts any Unicode name. The file systems that Windows and macOS use by default ignore letter case, and macOS also treats the composed and decomposed spellings of an accented letter such as `é` as the same name. A project with both `Main.c` and `main.c`, or with two spellings of `é`, works in the browser and then silently loses a file when a learner unpacks the export on a school's Windows computer or opens it in the desktop app. Once learners have such projects, fixing them needs a renaming migration that also rewrites their `#include` lines. Line endings and encodings have the same shape of problem: a silent conversion on the first save changes every line of a file a teacher handed out.

**Already in place.** CORE-01 stores each path and each file's bytes exactly as given, and finds duplicate paths by exact comparison. CORE-08 will reject traversal and malformed paths. Neither yet mentions paths that only collide on another operating system.

**Rule for new code.**

- **Store exactly, refuse what will not travel.** Paths stay stored exactly as typed (CORE-01). A new, renamed or imported path is refused when it would collide with another path in the project after case folding and Unicode NFC normalization, or when Windows cannot create it: reserved names such as `CON`, `NUL`, `COM1` or `LPT1` with any extension, the characters `< > : " | ? *` and control characters, and names ending in a dot or a space. An imported project that breaks the rule opens with a clear report and a suggested rename, never a silent one.
- **File contents stay bytes.** Saving keeps each file's line endings and byte order mark. The Monaco model holds one line-ending style per document, so a file with mixed line endings is reported before the first save changes it. A file that is not valid UTF-8 opens read-only with an explicit "convert to UTF-8" action, never a silent re-encoding.

**Test that could disprove the rule.** Create `Main.c` next to `main.c`, and `é.c` in both Unicode forms: each second file must be refused. Edit one line of a CRLF file with a byte order mark and save it: only that line's bytes may change.

**Task.** The done-when criteria of CORE-08 (paths) and IDE-11 (saving) gain these checks. No new task is needed.

## 3. Every action is a named command

**Why it is costly later.** The founder wants deep, VS Code-like customization, many user choices, full keyboard use, a desktop app with its own menus and, later, extensions. All of these need the same thing: a list of every action the user can take, each with a stable name. If buttons and shortcuts call code directly, then rebinding shortcuts, adding a command palette, building the desktop menu bar, opening actions to extensions and auditing keyboard access each mean finding and rewiring every button in the app.

**Already in place.** IDE-06 asks that shortcuts do not trap focus, IDE-17 brings settings, the [interface checks](interface.md#checks-for-a-design-review) require the whole edit, run and fix loop by keyboard, and LATER-03 evaluates extensions. Nothing yet defines a shared command model.

**Rule for new code.**

- **Register once, use everywhere.** Each user action (Run, Stop, Save, Export, New file, Next diagnostic, Switch terminal layout and so on) is registered once with a stable ID such as `klisson.run`, a translatable label, an icon, a condition that says when it is available, and its default shortcuts. Toolbars, menus, a command palette, the desktop menu bar and shortcut handling invoke commands by ID and never call the feature directly.
- **Shortcuts are data.** Each command has default shortcuts per platform (Ctrl on Windows, Linux and ChromeOS, Cmd on macOS). The user can override them in settings (IDE-17), and conflicts are reported. The editor's own shortcuts go through the same table via the editor adapter (IDE-20).
- **Every keyboard layout works.** On a French AZERTY keyboard, the digits, `/` and `[` need Shift or AltGr, so a default such as Ctrl+/ may be impossible to press. Each default is tested with US, French AZERTY and German QWERTZ layouts, and every command stays reachable without a shortcut, through the palette or a menu.
- **The same registries serve first-party features and future extensions.** Commands, settings, themes and panels are registered the same way by built-in features, so LATER-03 can later open some registries to extensions with permissions, without a second architecture.

**Test that could disprove the rule.** A browser test walks every interactive control of the IDE and fails if one performs an action that is not a registered command. A rebound Run shortcut still works after a reload.

**Task.** F-14 in section 0, to land before IDE-01 grows more controls.

## 4. Colours and sizes come from design tokens

**Why it is costly later.** Each component that writes a colour, size or animation time directly has to be revisited for every new theme, a high-contrast mode, Windows contrast themes, a brand change or the Academy's look. SITE-03 plans shared design tokens, but it comes after the IDE tasks, by which time the IDE would have its own colours to untangle.

**Already in place.** Light and dark themes, projector legibility and reduced motion are required (IDE-18, interface checks), and the brand colours are decided. The IDE page has very little styling so far, so the cost of starting with tokens is close to nothing.

**Rule for new code.**

- **One token package** shared by the IDE, Academy, public site and desktop app: colours by role (surface, text, accent, error, warning, success, focus ring, diagnostics, the terminal's 16 ANSI colours), type scale, spacing, corner radius and animation durations. Components use tokens only, and a lint rule flags a raw colour value outside the token files.
- **Themes are token sets.** Light and dark come first, and the editor and terminal themes are generated from the same tokens. The interface also follows the operating system's forced-colours mode (Windows contrast themes) with system colours, and respects `prefers-contrast` and `prefers-reduced-motion`.
- **Meaning never depends on colour alone.** Errors and warnings differ by icon and word as well as colour, which also serves colour-blind learners.
- **Sizes follow the user.** Text sizes are relative (`rem`), so the browser's font size setting and 200% zoom work. Spacing uses logical start and end properties, as the interface languages rules require for right-to-left scripts.

**Test that could disprove the rule.** In the browser tests, emulate forced colours and dark mode and enlarge the default font: every control keeps a visible boundary, label and focus ring. A raw `#hex` colour added to a component fails lint.

**Task.** F-15 in section 0. SITE-03 then reuses the package instead of creating its own.

## 5. Accessibility checked on every change

**Why it is costly later.** Accessibility is checked by IDE-18 once and audited by REL-05 just before a release. By then the custom widgets (file tree, tabs, floating terminal, notebook cells, world map) already exist, and fixing their keyboard and screen reader behaviour means rewriting them. Schools and public bodies often ask about accessibility before adopting a tool; in France, public services follow the RGAA, which is based on WCAG.

**Already in place.** WCAG 2.2 AA is the proposed target, and the interface checks describe the keyboard loop, announcements, zoom and reduced motion. The current IDE page already keeps Run and Stop focusable with `aria-disabled` and announces its status with `role="status"`. Nothing yet checks accessibility automatically on each change.

**Rule for new code.**

- **Part of every UI task.** The done-when of each task that changes the interface includes: usable with the keyboard alone, visible focus, names and roles for assistive technology, and a passing automated scan. Native HTML elements come before custom widgets; a custom widget follows the matching [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) pattern.
- **An automated scan in CI.** An accessibility scanner (axe-core is the candidate, under MPL-2.0, subject to dependency review) runs in the browser tests on every page state they reach, in all three engines, and any violation fails CI. Automated scans find only part of the problems, so each UI task also records a short manual keyboard pass, and REL-05 keeps the screen reader audit (NVDA on Windows, VoiceOver on macOS, ChromeVox on ChromeOS).
- **Not only for a mouse.** No action is available only on hover, click targets are at least 24 by 24 CSS pixels (WCAG 2.2 criterion 2.5.8), and every drag has an alternative. This also keeps a later touch or tablet version cheap, since many school Chromebooks have touch screens.

**Test that could disprove the rule.** In a test branch, add a button without a name and remove a focus outline: CI must fail on both.

**Task.** F-16 in section 0, and a line in the checklist's definition of done.

## 6. Personal data: show it, export it, erase it

**Why it is costly later.** Klisson's no-account, local-first design avoids most personal data handling, which is a real strength. The IDE still stores drafts, progress, an optional display name and assignment keys on the device; the hosting provider sees visitors' IP addresses; and many learners are children. Export-everything and erase-everything are hard to make complete once data is spread over stores nobody listed. A public French website also needs a legal notice (*mentions légales*) from its first day.

**Already in place.** No telemetry, uploads or third-party scripts on the IDE pages ([threat model](security-and-quality.md#minimal-threat-model) and the build's Content Security Policy); SITE-06 checks that ordinary use uploads nothing and puts embedded video behind consent; LATER-01 requires a data map before accounts; the [user guide](user-guide.md#know-where-the-work-is-saved) explains browser storage. Nothing yet lets a learner see or erase all of it, and no legal or privacy page is planned.

**Rule for new code.**

- **Collect nothing by default, and keep it that way.** No analytics, fingerprinting, or third-party fonts and scripts on application pages. Under EU rules, storage that is strictly necessary for a feature the user asked for needs no cookie banner; analytics or embedded third-party media would. Personal fields stay optional and minimal: without accounts, Klisson never asks for an email address, real name, age or school.
- **A "Your data in this browser" view**, driven by the data inventory (F-13): what is stored, how much, and two actions, export everything as one importable archive and erase everything after offering that export. Erasing one local profile on a shared computer uses the same code.
- **Legal and privacy pages before the public launch**, in French and English, linked from every page including the IDE: who publishes the site and who hosts it, and in plain language what is stored where, what the host logs and how to erase it.
- **Children by design.** Under French law (article 45 of the *loi Informatique et Libertés*), a learner under 15 cannot consent alone where processing relies on consent; a parent must consent too. Keeping everything local and free of consent-based processing avoids this. Any future feature that would rely on consent, such as accounts or opt-in crash reports, needs an age-appropriate design first. [CNIL recommendation](https://www.cnil.fr/fr/recommandation-4-rechercher-le-consentement-dun-parent-pour-les-mineurs-de-moins-de-15-ans)

**Test that could disprove the rule.** After a scripted session that uses every feature, erase everything, then inspect OPFS, IndexedDB, Cache Storage, `localStorage` and service worker caches: no user record may remain. Export, erase and import on a fresh profile must restore the session.

**Tasks.** IDE-25 (the data view) and SITE-07 (legal and privacy pages). This is a design rule, not legal advice; SITE-07 includes a check by someone qualified.

## 7. Licence notices and the source link ship with every build

**Why it is costly later.** Section 13 of the AGPL requires anyone who runs a modified version for users over a network to offer those users the version's source. The browser IDE is used over a network, so every deployed build should link to the exact source it was built from; a school or fork that hosts a modified copy inherits that duty, and the link makes it easy for them. The licences of bundled dependencies (React, Monaco, xterm.js, LLVM, wasi-libc and others) also require their notices to ship with the app. Gathering this by hand for each release is error-prone and gets harder with every dependency, while generating it in the build is cheap now.

**Already in place.** F-07 will inventory dependency licences, and the toolchain bundle already carries its compiler and C library notices (website_ide `packages/toolchain`). The notices for the app's own JavaScript dependencies and the source link are still open.

**Rule for new code.**

- **The build writes what it is.** Each build writes a version file (Klisson version, git commit, toolchain bundle ID) and a generated third-party notice file listing every bundled package with its licence and copyright text. Both are served with the app and reachable from the About panel.
- **The source of this exact build is one click away.** The About panel and the site footer link to the source at that commit. A fork or school mirror points the link at its own source by setting one build variable.
- **Unknown licences stop the build.** CI fails when a dependency's licence is unknown or not on a founder-approved list compatible with AGPL-3.0-or-later.

**Test that could disprove the rule.** Build and open About: the commit matches the checkout, and the notice file lists React, Monaco and LLVM. In a test branch, add a dependency with an unapproved licence: CI must fail.

**Task.** F-07a in section 0, a focused part of F-07.

## 8. Vulnerability reports and EU product-security rules

**Why it is costly later.** Klisson runs untrusted programs and will ship a desktop app with updates, so people will find security problems and need a private way to report them. On 2026-12-09 none of the three repositories has a security policy, and GitHub's private vulnerability reporting is turned off on all three. Separately, the EU Cyber Resilience Act (CRA) covers software made available in the course of a commercial activity. Its reporting duties for actively exploited vulnerabilities started on 11 September 2026, and most of its obligations apply from 11 December 2027. Free software developed outside any commercial activity is excluded. Since 2026-12-09 the software is never sold and no commercial licence is offered ([Klisson stays free](free-forever.md)), so Klisson most likely stays outside the CRA; paid offers around it, such as certificates, are services rather than products, but a lawyer should confirm this before the first one. A product in scope needs documented vulnerability handling, a software bill of materials, security updates for a stated support period and conformity documentation. A bill of materials made at release time costs little; one rebuilt for releases already shipped costs a lot. [CRA timeline](https://natlawreview.com/article/cyber-resilience-act-11-september-2026-key-starting-point-reporting-obligations) · [Commission guidance, July 2026](https://www.lexisnexis.co.uk/legal/news/commission-publishes-non-binding-guidance-on-cyber-resilience-act-implementation)

**Already in place.** Advisory tracking and affected and fixed versions (REL-10), release evidence and rollback (F-09), pinned and digest-checked toolchains (WEB-02).

**Rule for new code.**

- **A way to report privately.** A security policy for the organization (`SECURITY.md` in its `.github` repository, so it covers every repository) names the private channel, the expected response time and the supported versions. GitHub's private vulnerability reporting is turned on for each repository.
- **A bill of materials for each release.** Every release produces a software bill of materials in a standard format (CycloneDX or SPDX) for the web app, the toolchain bundle and later the desktop app, kept with the release evidence (F-09).
- **A stated support period.** Each release line says how long it receives security fixes, and the affected and fixed versions are published (REL-10).
- **An answer on the CRA before the first paid offer.** Before anything around Klisson is first sold, such as a certificate, or the first desktop release ships, the founder gets a legal opinion on whether the CRA applies and in which role, and records it on the [licences page](source-and-permissions.md).

**Test that could disprove the rule.** A test report sent through the private channel reaches the founder. A release's bill of materials lists the same packages as the lockfile and the toolchain manifest.

**Task.** F-17 in section 0.

## 9. Errors have codes; problem reports stay on the device

**Why it is costly later.** Klisson promises no telemetry, so reports from learners and teachers are the only way to learn about bugs in classrooms. A report helps only if it says exactly which build, browser, toolchain and error were involved. Stable error codes also let messages be translated and documented, and let the Academy companion's hints refer to them. Adding codes after hundreds of messages are written means auditing every one of them.

**Already in place.** REL-09 plans an issue template without private source code, the security page asks that diagnostics carry no source text or personal data, and the core package already returns coded errors such as `unsupported-version` and `duplicate-path` (website_ide `packages/core/src/manifest.ts`). There is no app-wide rule yet and no way to produce a report.

**Rule for new code.**

- **Every user-facing error has a code.** It carries a stable code (for example `toolchain.download.digest-mismatch`), a translatable message with parameters, a suggested next step and structured details for developers. Code never inspects message text to decide what happened. The core package's codes are the start of this pattern.
- **Failures are caught at the edges.** Each panel has an error boundary, and workers' `error` events and unhandled promise rejections are caught. A crash keeps the learner's drafts safe and exportable and records the error code locally.
- **A problem report the user copies, never one that is sent.** An About panel shows the Klisson version and build commit, the browser and operating system, the toolchain bundle ID, the settings that matter and the latest error codes, with a Copy report button. Source code and personal fields stay out unless the user adds them. Nothing is sent anywhere.
- **Remote crash reporting is a separate decision.** If it is ever wanted, it is opt-in, has its own privacy review and respects the rules for children in section 6.

**Test that could disprove the rule.** Force a toolchain digest failure and a rendering crash: the copied report contains both codes and the build commit, contains no source text, and the network log shows no request.

**Task.** F-18 in section 0. REL-09's issue template then asks for the report.

## 10. Classrooms, school networks and self-hosting

**Why it is costly later.** A class of 30 starting at once downloads about 30 × 23.5 MB, roughly 700 MB, through one school connection. School IT filters block unknown addresses, service workers or large downloads. Some schools will want to host Klisson on their own server, for privacy or for a network without internet access, and the AGPL allows it. Shared computers mix several learners' drafts in one browser profile. Each of these is easy if the app never hard-codes an address and stores data under profiles (F-13), and costly if addresses and assumptions are spread through the code.

**Already in place.** The IDE already finds the toolchain relative to the app's base address (`import.meta.env.BASE_URL` in website_ide `apps/ide/src/Workspace.tsx`), WEB-15 plans a selectable toolchain host, the user guide covers shared school computers, and AC-15 runs a classroom pilot. Nothing yet tests the build from another address, guides school IT, or measures a whole class starting together.

**Rule for new code.**

- **No hard-coded addresses.** The app, toolchain and media locations come from relative URLs or one deployment configuration file, so the same build runs from Klisson's host, a mirror or a school server, at the root or under a sub-path.
- **A guide for school IT.** A short page lists the addresses to allow, the headers the server must send (including those needed for interactive input), download sizes, how to mirror or self-host the static files, and how to load the toolchain on each computer before the lesson.
- **Measure a class, not one learner.** WEB-13 also measures 30 simultaneous first loads on a limited school-like connection. If that is too slow, resumable downloads (HTTP range requests; WEB-03 currently restarts an interrupted file from its beginning) or a school mirror come next.
- **Room for shared computers and school presets.** The profile namespace (F-13) makes "switch learner" and "erase my data at the end of the lesson" possible, and the managed settings scope lets a school preset or lock settings such as the language standard or the companion. Whether to build these is LATER-06.

**Test that could disprove the rule.** Serve the same production build from another origin under a sub-path and run the browser tests: they must all pass. A CI check finds no absolute Klisson address in the built files.

**Tasks.** F-19 in section 0 (relocatable build and IT guide) and LATER-06 (shared computers and school-managed settings).

## 11. Performance budgets enforced by CI

**Why it is costly later.** The agreed budgets cover the toolchain download, compile times, typing latency and memory, but only the toolchain bundle's size is checked automatically. The app's own JavaScript grows a little with each change, and on a 4 GB Chromebook every dependency counts. Removing a heavy dependency after features are built on it amounts to a rewrite, whereas a failing check on the day it is added costs one conversation.

**Already in place.** The [budget table](architecture.md#first-targets) (F-03), the toolchain bundle check against its 30 MB budget, WEB-06's browser test that keeps the longest main-thread pause under 250 ms, and the measurements planned in WEB-13, REL-06 and MAP-12.

**Rule for new code.**

- **Budgets for the app itself.** Add limits for the compressed code loaded before the editor is usable, for each lazily loaded part (editor, terminal, Academy map) and for the public landing page, which must load no IDE code (SITE-01). The founder approves the numbers after the current build is measured, and they join the budget table.
- **CI fails over budget.** Raising a budget is a reviewed change with a reason, never a silent edit.
- **Size is part of dependency review.** F-07's review of a new dependency records its compressed size in the app.
- **Typing latency is measured.** Once the editor adapter exists (IDE-20), the browser tests measure typing latency against the 50 ms budget, next to WEB-06's main-thread pause test.

**Test that could disprove the rule.** In a test branch, import a large library into the first-loaded code: CI must fail and show the size difference.

**Task.** F-20 in section 0.

## Decisions for the founder

These choices change the product or carry legal weight, so they are the founder's. The recommended option comes first; work can start on it while the choice is open.

- **A separate high-contrast theme at launch, or forced-colours support only (section 4).** Recommended: follow the operating system's forced-colours mode at launch, which is cheap with tokens and covers Windows contrast themes, and add a hand-designed high-contrast Klisson theme later if teachers ask for it.
- **Who the legal notice names as publisher (section 6).** French law requires a site to identify its publisher. A non-professional individual may name only the host, provided the host has their identity; someone acting professionally, for example by selling certificates or other paid offers, must give their own name and contact details. Recommended: name only the host while nothing is sold, since the software is never sold (2026-12-09), and check with a lawyer or the host's guidance before launch and again before the first paid offer. [Legal notice obligations](https://cms.law/fr/fra/legal-updates/editeurs-de-site-internet-soignez-vos-mentions-legales)
- **Whether the EU Cyber Resilience Act applies to Klisson (section 8).** Most likely not while the software is never sold (2026-12-09); it would if the software were supplied commercially, with most duties from 11 December 2027. Recommended: get a legal opinion before the first paid offer around Klisson or the first desktop release, and meanwhile build the cheap parts (security policy, private reporting, bills of materials), which help either way.
- **Turning on private vulnerability reporting (section 8).** This is a repository setting only an owner can change, and it is off on all three repositories. Recommended: turn it on now for project-info, website_ide and desktop-ide.
- **Remote crash reports, ever (section 9).** Recommended: no, keep copy-and-paste reports only, at least until accounts exist; revisit only with an opt-in design and a privacy review.
- **Profiles on shared computers and school-managed settings (section 10, LATER-06).** Recommended: keep the profile namespace and the managed scope in the data model now, which costs almost nothing, and decide after the AC-15 classroom pilot whether to build profile switching and school presets.

[Security and engineering quality](security-and-quality.md) · [Technical architecture](architecture.md) · [Implementation checklist](../TODO.md)
