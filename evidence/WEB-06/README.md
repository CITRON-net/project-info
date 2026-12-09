# WEB-06 evidence: responsive run state and stoppable workers

> **Archived** on 2026-12-09 from the project's working files. Apart from this note, text files are unchanged; the screenshots were re-encoded as 256-colour PNG (0.7 MB instead of 1.9 MB). PR #19 was merged on 2026-12-09 by rebase as website_ide [`3a33c6c`](https://github.com/Klisson-net/website_ide/commit/3a33c6c); `34980a2` below is the branch commit.

Task: WEB-06, "Add worker execution and responsive run state". Done when the editor stays usable during compile and run, and stopped workers release their resources.

Change: website_ide [PR #19](https://github.com/Klisson-net/website_ide/pull/19), commit `34980a2`, branch `claude/project-thread-7dea9e`.
Local run: 9 Dec 2026 on Linux x86-64 (cloud container), with Node 26.14.0, pnpm 12.26.0 and Playwright 1.65.2 (Chromium 159, Firefox 159, WebKit 27.2).

## Results

| Check | Result | Raw output |
| --- | --- | --- |
| Format, lint, typecheck | pass | [logs/format-lint-typecheck.log](logs/format-lint-typecheck.log) |
| Unit tests (`pnpm test`) | 165 of 165 pass (13 new) | [logs/unit-tests.log](logs/unit-tests.log) |
| Build and toolchain bundle | pass, 23.5 MB gzip, pin unchanged | [logs/build.log](logs/build.log), [logs/toolchain-bundle.log](logs/toolchain-bundle.log) |
| Browser tests, all engines | 30 of 30 toolchain tests; 26 of 27 IDE tests on that run | [logs/e2e-all-engines.log](logs/e2e-all-engines.log) |
| The failing WebKit test, fixed | 6 of 6 after the fix | [logs/e2e-download-stop-after-persistent-profile.log](logs/e2e-download-stop-after-persistent-profile.log) |
| Responsiveness measurements | see the table below | [logs/responsiveness-measurements.txt](logs/responsiveness-measurements.txt) |
| CI on PR #19 (`34980a2`) | all 3 jobs green: Linux 30 + 27 of 27 in Chromium, Firefox and WebKit; macOS 26 WebKit 10 + 9 of 9 | [logs/ci-linux-web-job-34980a2.log](logs/ci-linux-web-job-34980a2.log), [logs/ci-macos-webkit-job-34980a2.log](logs/ci-macos-webkit-job-34980a2.log) |

The WebKit failure was "Stop during the compiler download". WebKit's default test context works like private browsing, and there the files the stopped worker had saved were downloaded again. The test now uses a persistent profile, as the WEB-05 second-visit test does, and passes in all three engines.

### Editor usable during a run

While each run was busy, the test typed one key every 40 ms into the editor. A page timer measured the longest pause of the page's main thread, with a limit of 250 ms. All typed characters arrived, in order.

| Engine | During | Keys typed | Median key | Slowest key | Longest main-thread pause |
| --- | --- | --- | --- | --- | --- |
| Chromium | First download, start and compile | 108 | 5 ms | 16 ms | 19 ms |
| Chromium | A program that never ends | 41 | 5 ms | 31 ms | 16 ms |
| Chromium | An 8 s build | 20 | 5 ms | 26 ms | 14 ms |
| Firefox | First download, start and compile | 110 | 9 ms | 31 ms | 13 ms |
| Firefox | A program that never ends | 39 | 8 ms | 14 ms | 7 ms |
| Firefox | An 8 s build | 18 | 7 ms | 26 ms | 10 ms |
| WebKit | First download, start and compile | 103 | 11 ms | 64 ms | 142 ms |
| WebKit | A program that never ends | 41 | 5 ms | 15 ms | 6 ms |
| WebKit | An 8 s build | 17 | 10 ms | 34 ms | 8 ms |

In CI the longest main-thread pauses were 9 to 17 ms in Chromium and Firefox, and 4 to 56 ms in WebKit on Linux. In WebKit on macOS they were 8 to 10 ms.

### Stopped workers released

Pressing Stop terminates the busy worker, and Playwright reported each one as closed:

- **While running:** the runner worker closed. The compiler worker was kept, and the next run reused it.
- **While compiling:** the compiler worker closed. The next run started a new one.
- **While downloading:** the compiler worker closed. The next run downloaded only the file that was in progress; the files verified before Stop came from the browser cache.

In each case the source was kept as typed, and the page said in words where the run had stopped.

## Deliberate faults (7 of 7 caught)

Each fault was put in by hand, run against the relevant tests, then removed.

| Fault | Caught by | Log |
| --- | --- | --- |
| F1: Stop does not terminate the busy worker | 2 unit tests | [F1.log](fault-injection/F1.log) |
| F2: a worker keeps its handlers after a phase ends | 4 unit tests | [F2.log](fault-injection/F2.log) |
| F3: `dispose()` does not stop the current run | 1 unit test | [F3.log](fault-injection/F3.log) |
| F4: the Stop button does nothing | browser test (status stays "Running") | [F4.log](fault-injection/F4.log) |
| F5: a stopped build keeps its compiler worker | browser test (worker not closed) | [F5.log](fault-injection/F5.log) |
| F6: the program runs on the page's main thread | browser test (page frozen) | [F6.log](fault-injection/F6.log) |
| F7: the page blocks for 1 s during the compile stage | browser test (main-thread pause 994 ms, limit 250 ms) | [F7.log](fault-injection/F7.log) |

F1 to F3 were applied with [fault-runner-units.py](fault-injection/fault-runner-units.py) (summary: [results-F1-F2-F3.json](fault-injection/results-F1-F2-F3.json)). F4 to F7 were applied by hand in Chromium, because that script hung on its wait for the preview server to end.

## Screenshots

Taken in [chromium/](screenshots/chromium/), [firefox/](screenshots/firefox/) and [webkit/](screenshots/webkit/), from the production build at 2× scale:

1. `1-ready-stop-unavailable.png`: Stop is shown but unavailable before a run.
2. `2-running-typing-stop-available.png`: a program that never ends is running, text has been typed into the editor, and Stop is available.
3. `3-stopped-while-running.png`: "Stopped the program before it finished. Press Run to start again."
4. `4-compiling-large-file.png`: the 8 s build in progress.
5. `5-stopped-while-compiling.png`: "Stopped while compiling main.c. Press Run to start again."

## Limits

- **Output of a stopped program.** It is lost, because output arrives only when a program ends. WEB-07 adds streaming.
- **Not yet built.** Timeouts, memory and output limits, and automatic stopping, are WEB-08.
- **Cost of stopping a build.** The next run prepares a new compiler, which takes a few seconds.
- **Browsers.** Only engines were tested here. Branded Chrome, Edge and Safari, and Firefox ESR, were not run. CI adds WebKit on macOS.
- **Memory.** "Released" is shown by the browser reporting the worker as ended. Memory in bytes is not measured; that is WEB-12 and WEB-13.
