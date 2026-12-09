# REL-01c part 1 evidence (2026-12-09)

> **Archived** on 2026-12-09 from the project's working files. Apart from this note, the files are unchanged. PR #18 was merged on 2026-12-09 by rebase as website_ide [`dc5d101`](https://github.com/Klisson-net/website_ide/commit/dc5d101); `880e378` below is the branch commit. REL-01c itself stays open.

Task: REL-01c, first part: the exact C23 `<math.h>` functions and the `<float.h>` macros. REL-01c stays open for the approximating functions, the narrowing operations, `<tgmath.h>` and the version macros.
Pull request: https://github.com/Klisson-net/website_ide/pull/18 (commit `880e378`, branch `claude/project-thread-0r77xf`).
Toolchain: `@yowasp/clang` 21.1.4-3 (wasi-libc `93bd1f60`), Node 26.14.0, pnpm 12.26.0. Native reference: Ubuntu clang 18.1.3 with glibc 2.39.

| File | What it shows |
| --- | --- |
| `c23-compat-check.log` | `pnpm check --markdown`: all checks pass, 18 units, 142 items, 80 provided with the overlay |
| `c23-compat-crosscheck.log` | `pnpm crosscheck`: identical to glibc (math-rounding 20 106 lines, math-minmax 20 100, math-ieee-bits 39 831); float-snan skipped with its reason |
| `workspace-test.log` | workspace `pnpm test` |
| `toolchain-bundle.log` | toolchain bundle after re-pin: 23.5 MB gzip of the 30 MB budget |
| `fault-injection-faults.json`, `fault-injection-results.json` | 14 planted faults and what caught each: 13 caught; the 14th cannot be observed on wasm32 |
| `fault-injection-runner.py` | the script that planted, ran and restored each fault |
| `clang-crash-fmaximum_numl.c` | minimal program that crashes the pinned Clang when compiled with the overlay's declaration replaced by a plain one (or with `__builtin_fmaximum_numl` directly) |

Lint, typecheck, the format check and the build passed (exit 0). The browser e2e tests are left to CI.
