# WEB-05 evidence: build and run a C17 file in the browser IDE

> **Archived** on 2026-12-09 from the project's working files. Apart from this note, text files are unchanged; the screenshots and terminal images were re-encoded as 256-colour PNG (2.0 MB instead of 5.0 MB). Merged on 2026-12-09 by rebase as website_ide [`34660a6`](https://github.com/Klisson-net/website_ide/commit/34660a6), [`b1ac5b1`](https://github.com/Klisson-net/website_ide/commit/b1ac5b1) and [`4256f8f`](https://github.com/Klisson-net/website_ide/commit/4256f8f); the commit IDs below are the branch's, before the rebase.

Task: **WEB-05 — Implement C17 single-file build and execution.** Done when: hello-world fixture compiles and runs on each initial browser.

Pull request: [Klisson-net/website_ide#16](https://github.com/Klisson-net/website_ide/pull/16), branch `claude/project-thread-heisdd`, commits `1f4601f` `feat(WEB-05)`, `7860706` `ci(WEB-05)` and `c4f4124` `test(WEB-05)`, on top of `main` at `2597393`.

Everything here was produced on 2026-12-08 in the cloud session: Linux x86-64, Node 26.14.0, pnpm 12.26.0, Playwright 1.65.2 with Chromium 159.0.8154.6, Firefox 159.0 and WebKit 27.2. The IDE was the production build (`pnpm build`), served by `vite preview` on `localhost`.

## Result

The hello-world fixture (`packages/browser-runtime/fixtures/c17-hello`) compiles and runs in the IDE in all three engines, printing `Hello, world!` with exit code 0 and no compiler messages.

| Check                                        | Result                                       |
| -------------------------------------------- | -------------------------------------------- |
| `pnpm format:check`, `lint`, `typecheck`, `build` | Pass                                    |
| `pnpm test` (unit)                           | 152 of 152                                   |
| `pnpm test:e2e`, Chromium + Firefox + WebKit | 45 of 45 (toolchain 30, IDE 15)              |
| Deliberate faults                            | 5 of 5 caught                                |
| Colour check without the colour fix          | Fails in all 3 engines; passes with the fix  |
| `pnpm --filter @klisson/toolchain bundle`    | Unchanged, equal to the pin                  |
| CI at `c4f4124`, Linux, three engines        | Toolchain 30 of 30, IDE 15 of 15             |
| CI at `c4f4124`, WebKit on macOS (`macos-26`) | Toolchain 10 of 10, IDE 5 of 5              |

## Files

### `screenshots/` (browser, deviceScaleFactor 2)

One folder per engine, `chromium/`, `firefox/` and `webkit/`, each with the same steps:

| File                             | What it shows                                                                                    |
| -------------------------------- | ------------------------------------------------------------------------------------------------ |
| `1-ready.png`                    | The page as it opens: starter `main.c`, Run, "Ready. The first run downloads the C compiler."  |
| `2-hello-world.png`              | After the first Run in a fresh profile: "Finished: exit code 0", output `Hello, world!`         |
| `3-warning-stderr-exit-3.png`    | A warning in the compiler messages, stdout and stderr in order (stderr in colour and italics), exit code 3 |
| `4-compile-error.png`            | An undeclared identifier: "Build failed", the compiler's message, nothing run                   |
| `5-runtime-error.png`            | `abort()`: "The program stopped with an error: RuntimeError: …", the output before it kept       |
| `6-second-visit-from-cache.png`  | After a reload in a persistent profile: same result, no bundle file downloaded                   |
| `chromium/7-dark-theme.png`      | Screenshot 3 in the dark theme                                                                   |

`before-colour-fix/` holds two screenshots taken before the fix, where stderr had no colour of its own (see below).

### `terminal/` (terminal output as images)

| File                                  | Log it shows                      |
| ------------------------------------- | --------------------------------- |
| `1-e2e-all-engines.png`               | `logs/e2e-all-engines.log`        |
| `2-unit-tests.png`                    | `logs/unit-tests-summary.txt`     |
| `3-fault-injection.png`               | `logs/fault-injection.txt`        |
| `4-colour-check.png`                  | `logs/colour-check.txt`           |
| `5-format-lint-typecheck-build.png`   | `logs/format-lint-typecheck-build.log` |

### `logs/` (raw)

| File | Contents |
| ---- | -------- |
| `e2e-all-engines.log` | Final `pnpm test:e2e`, three engines, after the CI commit |
| `e2e-chromium-feature-commit.log`, `e2e-ide-firefox-webkit-feature-commit.log` | The same tests at the feature commit, Chromium through `pnpm test:e2e` and the IDE's tests in Firefox and WebKit through a temporary local configuration (not committed) |
| `e2e-toolchain-firefox-webkit-before-persistent-profile.log` | The toolchain check in Firefox (10 of 10) and WebKit (8 of 10) before the two cache cases moved to a persistent profile |
| `ephemeral-context-check.txt` | Why: in WebKit's default (ephemeral) context, the toolchain cache is empty after a reload |
| `unit-tests.log`, `unit-tests-summary.txt` | All 152 unit tests by name, and the count per package |
| `fault-injection.txt` | The 5 faults, the line each changed and the test that failed |
| `colour-check.txt` | The stderr colour check without and with the fix |
| `format-lint-typecheck-build.log`, `toolchain-bundle.log` | The other checks |
| `browser-runs-summary.json` | Per engine: version, status lines in order, timings, the trap message, bundle requests on the second visit |
| `console-<engine>.log` | Everything each browser logged during the screenshot run |
| `webkit-screenshot-csp-check.txt` | Why `console-webkit.log` has 5 CSP messages (see below) |
| `dev-server-check.txt` | Run on `pnpm dev` in the three engines |
| `endless-loop-observation.json` | A program that never ends: status stays "Running", typing still works (Chromium) |
| `ci-macos-webkit-first-run.log` | First macOS run (`7860706`): one WEB-03 case waited only 5 s for the download to reach `sysroot-c.tar` |
| `slow-download-repro.log` | That failure reproduced by delaying `llvm.core.wasm` 8 s: old wait fails, new wait passes (Chromium, WebKit) |
| `toolchain-e2e-after-macos-fix.log`, `format-lint-typecheck-after-macos-fix.log` | Local checks after the fix |
| `ci-linux-web-job-c4f4124.log`, `ci-macos-webkit-job-c4f4124.log` | The green CI jobs on the last commit |

## What was injected or changed for these checks

- **Deliberate faults** (each applied to one file, then the file was restored byte for byte, checked by MD5): no cache store in the compiler worker; stdout and stderr swapped; warnings hidden after a successful build; `-std=gnu17` instead of `-std=c17`; runner worker not terminated.
- **Colour bug found by the screenshots.** The build rewrites `light-dark()` for older browsers, and that fallback needs `color-scheme` declared in CSS. Without it stderr had no colour of its own in either theme. The fix adds `color-scheme: light dark` to `apps/ide/src/app.css`; a browser test now compares the stdout and stderr styles in both themes, and it fails without the fix.
- **Routes in the browser tests:** the manifest answered with HTTP 404 once (failed download, then Run again). The toolchain check also injects altered files, as in WEB-02 to WEB-04.
- **Temporary, not committed:** a Playwright configuration with the three engines, used before the CI commit added them, a test that counted cache entries after a reload, and a copy of the toolchain test with `llvm.core.wasm` delayed by 8 s.

## Observations and limits

- **Timings** (on `localhost` in the cloud container, so indicative only; WEB-13 measures real ones): first run, which downloads 84 MB, checks it, starts the compiler, then builds and runs, took 3.8 s in Chromium, 4.6 s in Firefox and 4.4 s in WebKit. Later runs took 0.1 to 0.2 s. A second visit with the compiler from the browser cache took 1.4 to 1.9 s.
- **Trap messages differ by engine:** for `abort()`, Chromium says `RuntimeError: unreachable`, Firefox `RuntimeError: unreachable executed`, and WebKit `RuntimeError: Unreachable code should not be executed (evaluating 'e.exports._start()')`.
- **Firefox console warning** ("WebAssembly module validated with warning … out of order function index"): it comes from the compiler's own WebAssembly modules, also on the toolchain check page, not from the programs built. It is a warning, not an error.
- **WebKit CSP messages in `console-webkit.log`:** each Playwright screenshot in WebKit logs one "Refused to apply a stylesheet" message, because Playwright injects a style and the page's Content Security Policy blocks it. With no screenshot taken, the page logs nothing (`webkit-screenshot-csp-check.txt`). The browser tests take no screenshots and check that nothing is logged.
- **Not covered:** branded Chrome and Edge, Safari itself, Firefox ESR, real devices. CI runs WebKit on macOS (`macos-26`), closer to Safari than WebKit on Linux, and it passes. The macOS runner is slower: the clean-browser toolchain case took 11 to 12 s there against 5 to 7 s on Linux.
- **Feature limits (later tasks):** one C17 file (CORE-02, WEB-10, WEB-11); empty stdin and output shown when the program ends (WEB-07, WEB-14); no Stop, timeout or output limit (WEB-08); capability and isolation tests (WEB-09, WEB-12); editor responsiveness during a run is observed, not yet tested (WEB-06).
