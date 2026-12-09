# REL-01b evidence (2026-12-09)

> **Archived** on 2026-12-09 from the project's working files. Apart from this note, the files are unchanged. PR #17 was merged on 2026-12-09 by rebase as website_ide [`baf85f2`](https://github.com/Klisson-net/website_ide/commit/baf85f2); `ffd658f` below is the branch commit.

Task: REL-01b, C23 binary and exact-width formatted I/O and `0b` parsing.
Pull request: https://github.com/Klisson-net/website_ide/pull/17 (commit `ffd658f`, branch `claude/project-thread-0r77xf`).
Toolchain: `@yowasp/clang` 21.1.4-3 (wasi-libc `93bd1f60`), Node 26.14.0, pnpm 12.26.0. Native reference: Ubuntu clang 18.1.3 with glibc 2.39.

| File | What it shows |
| --- | --- |
| `c23-compat-check.log` | `pnpm check --markdown`: all checks pass, 14 units in c23 and c2y, 141 inventory items, 58 provided with the overlay |
| `c23-compat-crosscheck.log` | `pnpm crosscheck`: every unit identical to glibc (strtol-binary 10 046 lines, printf-c23 180, scanf-c23 3 000, inttypes-binary 16) |
| `c23-compat-vitest.log` | module unit tests, 14 of 14 |
| `workspace-test.log` | workspace `pnpm test` |
| `toolchain-bundle.log` | toolchain bundle after re-pin: reproducible, 23.5 MB gzip of the 30 MB budget |
| `fault-injection.json` | the 12 planted faults and what caught each. In the first run, one `swprintf` fault was missed; it is caught after the new buffer-size test. Another planted change turned out to be unobservable |
| `fault-injection-runner.py` | the script that planted, ran and restored each fault |

The lint, typecheck, format check and build all passed (exit 0). The browser e2e tests were not run, because no IDE code changed.
