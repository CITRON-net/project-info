# Environment check, 8 Dec 2026

> **Archived** on 2026-12-09 from the project's working files. Apart from this note and one rename, the files are unchanged: `format:check.log` is now `format-check.log`, because Windows does not allow a colon in a file name. This check belongs to no checklist task.

Cloud container check before coding resumes. Nothing was committed or pushed.

## Setup
- Node.js 26.14.0 (official linux-x64 tarball, SHA-256 checked against nodejs.org SHASUMS256.txt; the container ships Node 22), pnpm 12.26.0.
- website_ide `main` at 2597393 (WEB-04 merge).
- Playwright: the pinned version expects Chromium build 1255, the container has 1243. A temporary, uncommitted config wrapper set `executablePath` to `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` and was deleted afterwards. Chromium only: Firefox and Safari are not available here.
- Native clang for crosscheck: Ubuntu clang 18.1.3.

## Results (logs/)
| Check | Log | Result |
| --- | --- | --- |
| `pnpm format:check` | format-check.log | pass |
| `pnpm lint` | lint.log | pass, 0 warnings |
| `pnpm test` | test.log | 12 files, 101 tests passed |
| `pnpm typecheck` | typecheck.log | pass |
| `pnpm build` | build.log | pass |
| `pnpm test:e2e` as written | e2e.log | fails: Chromium 1255 not installed (environment, not code) |
| e2e with the 1243 wrapper | e2e-cloud.log | 11 passed (1 IDE smoke, 10 toolchain bundle) |
| c23-compat `check` | check.log | 10 units in c23 and c2y, all passed |
| c23-compat `crosscheck` | crosscheck.log | all passed |
| toolchain `bundle` | bundle.log | 23.5 MB gzip of 30 MB budget, matches pin |
