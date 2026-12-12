# IDE-01 · Signal sweep design study

12 December 2026 · [website_ide #23](https://github.com/Klisson-net/website_ide/pull/23) · [reviewed tree at 6499dc2](https://github.com/Klisson-net/website_ide/tree/6499dc266a3dce00ebceb13dd77434a10fa337a313f21fbccbb787fa5a44e473) · [how to run it](https://github.com/Klisson-net/website_ide/blob/6499dc266a3dce00ebceb13dd77434a10fa337a313f21fbccbb787fa5a44e473/apps/ide/STUDIO.md).

This is a prototype review. IDE-01 and the AI tasks remain open. The ordinary IDE keeps its own entry point. Kip is a working name. All examples here are synthetic.

![A learner has requested the second clue. The decision line is marked, with the input and both counts still visible.](shots/clue.png)

[Before any hint](shots/start.png) · [French, light theme, third clue](shots/fr.png) · [Compiler diagnostic after non-ASCII text](shots/diagnostic.png) · [Narrow editor](shots/mobile.png)

## What was observed

Debian 13, Linux x86-64, Node 26.14.0, pnpm 12.26.0, Vite 8.4.1, Vitest 5.1.2, Playwright 1.65.2, headless Chromium 158.0.8127.0 and axe-core 4.10.3. The compiler bundle was `c-yowasp-clang-21.1.4-3-1164ca161e1d`, C17, wasm32-wasip1. The packaging script ran under Python 3.12.16.

| Check | Result and record |
| --- | --- |
| Repository checks | [Format](logs/ui-format.log), [lint](logs/ui-lint.log) and [typecheck](logs/ui-typecheck.log) exited successfully. [226 tests in 21 files](logs/ui-test.log) passed. This count belongs to this branch alone. |
| Build | Both [ordinary](logs/ui-build.log) and [study](logs/ui-studio.log) builds succeeded. Both report Vite's Node-only filesystem externalization in the compiler dependency. |
| Loopback server | [Served run](logs/served.log) passed with 19 HTTP(S) requests, all to the local origin. |
| Standalone review copy | [Packaging](logs/pack.log) produced a 32,076,320-byte HTML file. In a fresh [offline browser context](logs/offline.log) it compiled the starter and changed programs, with zero HTTP(S) requests observed. |
| Visual and keyboard checks | Both runs checked 11 widths from 320 to 1440 CSS pixels, keyboard Run and export, focus, reduced motion preference, forced colors and five axe scans. No violations in those automated scans. Screenshots above come from the offline run. |

## Exercises and negative cases

- The initial screen labels an example result. Run independently reproduced a clean exit with output 2 for `72 48 50 91 37`. The visible exercise expected 3. No clue opened automatically. The three requests produced a question, a line and an expression. A learner could count each reading, turn off marks and change language without changing code.
- A learner edit removed the mark before a new build. A corrected program passed the visible check. A comment added to the original program left its wrong output unchanged, but the prototype withheld the location. New input alone retired the result.
- An invalid token after `/*é🚀*/ ` produced `main.c:2:12`. The marked character was `?`. With assistance off the same compiler error remained visible. A running infinite loop was edited and then stopped. Its report was stale and the next run succeeded.
- The script checked source export byte for byte and verified the packaged copy included the licence notice. See [verify.cjs](verify.cjs) for the exact operations, assertions and timeouts.

## Repeat the review

Check out the website commit above, set `RECORD` to the absolute path of this evidence folder, and work from the website repository root. Provide `AXE` as the absolute path of axe-core 4.10.3's `axe.min.js` to include the scans. `CHROMIUM` can select an installed Chromium executable. This run used the Linux @sparticuz/chromium binary because the usual Playwright browser download was unavailable. The test tools are external to the product dependency set.

```sh
pnpm install --frozen-lockfile
pnpm format:check
pnpm lint
pnpm typecheck
pnpm test
pnpm build
pnpm --filter @klisson/ide exec vite build --mode studio
python3 -m http.server 4182 --bind 127.0.0.1 --directory apps/ide/dist/studio
```

In a second terminal at the same website root with the same environment, run the following.

```sh
node "$RECORD/verify.cjs" http://127.0.0.1:4182/studio.html
out="$(mktemp -d)"
mkdir "$out/shots"
python3 "$RECORD/pack.py" "$out/Klisson-Studio.html" 6499dc266a3dce00ebceb13dd77434a10fa337a313f21fbccbb787fa5a44e473
node "$RECORD/verify.cjs" "$out/Klisson-Studio.html" "$out/shots"
```

[pack.py](pack.py) embeds the built application, notices and compressed compiler files. It adapts Vite's emitted worker references for a local file, retains the runtime's integrity checks and denies network connections in the review copy. It depends on this exact build shape. Recheck the script and rerun the tests if the bundler or compiler changes. This is a review convenience. It makes no change to the deployed content security policy or the regular IDE's offline capabilities.

## Limits

Only Chromium on Linux was exercised for the study. Real phones still need testing. Keyboard checks and automatic scans leave manual assistive technology review open. No student sessions, additional compiler profiles, general bug inference, provider evaluation or performance measurements on classroom PCs were conducted. The five-second timer is a UI convenience. It does not replace runtime limits. The regular CI browser tests use the default page.

The HTML, dependencies, build output and compiler files are omitted because they are large generated artifacts. Raw text logs keep the build machine's temporary paths. Images were reduced to 256 colours for the archive. This evidence does not close a checklist item.
