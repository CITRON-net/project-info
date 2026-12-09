# I18N-01 — Language-readiness rules for every interface

| | |
| --- | --- |
| Task | I18N-01, adopt language-readiness rules for every interface |
| Pull request | project-info [#26](https://github.com/Klisson-net/project-info/pull/26), merged 2026-12-09 by Celeste |
| Commits on main | `ee1eeac` rules, page and I18N tasks; `0206b2e` Monaco and new-language decisions; `0ad00e7` language order; `d500929` translation and review |
| Deliverable | [Interface languages and writing directions](../../docs/languages.md), checklist section [3B](../../TODO.md#3b-interface-languages), a "Languages" bullet in [AGENTS.md](../../AGENTS.md) |
| Audited code | website_ide `main` at `dc5d101` (2026-12-09) |

This task changes documentation only. Its checks are the links and claims of the new pages, and the audit of the browser IDE against the rules.

## Results

| Check | Result | File |
| --- | --- | --- |
| Relative links and heading anchors in every handbook Markdown file (outside `evidence/`), after the merge | 0 broken | [link-check.log](link-check.log), script [linkcheck.py](linkcheck.py) |
| Upstream limits named on the page | monaco-editor #4869 and #5291, xterm.js #701 and vscode #86667 all open; `Intl.MessageFormat` listed under TC39 Stage 1 | [upstream-status.txt](upstream-status.txt) |
| `Intl` examples on the page (French `12,3 Mo`, plural categories) | As stated: French `12,3 Mo`; Russian has `one`, `few`, `many` for whole numbers, Arabic six categories, Japanese one | [intl-check.log](intl-check.log) |
| External non-GitHub links (Noto, CLDR plural chart, desktop-host page) | HTTP 200 on 2026-12-09 | Described only; the cloud proxy refuses github.com web pages, so GitHub links were checked through the API instead |
| Founder review | Accepted and merged; decisions recorded in the page: wait for Monaco's own right-to-left fix, no new languages until the I18N checks pass, then Latin-script languages first (Spanish, Italian), later possibly Chinese, Arabic, Russian, Japanese, Korean; AI first drafts reviewed by fluent users | PR #26 |

## Audit of website_ide `dc5d101`

No code was changed; each gap is assigned to a later task.

| Gap | Where | Task |
| --- | --- | --- |
| About 30 interface strings are hard-coded in English | `App.tsx`, `Workspace.tsx`, `run-view.ts`, `index.html` title | I18N-03 |
| `<html lang="en">` is fixed and has no `dir` | `index.html` | I18N-03 |
| Sentences embed English details from packages: `Could not download the C compiler (${message})`, `Something went wrong: ${message.replace(/\.$/, "")}` | `run-view.ts` | I18N-03 |
| The runtime's `failed` outcome has only an English message, no code (`The compiler stopped: …`, `Another build is still running.`). The toolchain's `BundleError` already has codes. | `browser-runtime/src/client.ts`, `compiler-worker.ts` | I18N-03 |
| Download size uses `toFixed(1)` and a literal "MB" instead of `Intl.NumberFormat` | `run-view.ts` | I18N-03 |
| The code text area and the output and diagnostics panels have no `dir="ltr"`, so they would turn right to left in Arabic or Hebrew | `Workspace.tsx` | I18N-05 |
| A few physical sizes (`max-width`, `width`, `margin-bottom`, `min-height`); no `left`/`right` anywhere, which is good | `app.css` | I18N-05 |
| stderr is marked by colour and italics, and italics usually do not exist in Chinese, Japanese and Korean fonts | `app.css` `.stderr` | I18N-05 |
| 31 test assertions find elements by English text (`name: "Run"`, `toHaveText("Running")`) | `apps/ide/e2e/*` | I18N-03 |
Already fine: fonts fall back to `system-ui` and `monospace`, and the CSS has no `left` or `right`. Developer-only errors such as the one in `main.tsx` may stay in English.

## Limits

- The `Intl` output was produced by Node 22.23.5, the shell's default, not the pinned Node 26.14.0. The PR description said Node 26 by mistake. Both use the same ICU data source and the browser IDE does not run this code yet, so I18N-03 checks the formats again in the three browser engines.
- Right-to-left rendering, fonts and input methods were not tried in a browser; that is I18N-05 and I18N-06.
- The audit read the source files by hand and with `grep`; the lint rules that will enforce the rules come with I18N-03 and I18N-05.
