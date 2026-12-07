# Klisson C Notebook (`.ccnb`)

**Direction.** A learner should be able to read a notebook like a Colab document, run a particular cell, and use the resulting state in a later run. A statement such as `lemons += 2;` should work without requiring the learner to write a `main` function. `.ccnb` is the intended extension. “Klisson C Notebook” is a working expansion.

**Proposal.** The following example, file layout and execution rules give the first prototype something concrete to test. The on-disk format and the rules for combining C or C++ cells are still open.

## One notebook, two run orders

The [complete example file](../examples/first-session.ccnb) is a UTF-8 JSON document. After its introductory Markdown, it has these four runnable cells in page order.

| Cell | Kind | Source |
| --- | --- | --- |
| Headers | Declarations | `#include <stdio.h>` |
| Start | Code | `int lemons = 3;` |
| Add | Code | `lemons += 2;` |
| Show | Code | `printf("%d\n", lemons);` |

| Action from a fresh session | Expected result |
| --- | --- |
| Run Headers → Start → **Show** | Show prints `3`. Skipping Add has an observable effect. |
| Now run **Add → Show** | Show prints `5`. The earlier initialization remains in scope. |
| Run **Add → Show** once more | Show prints `7`. Each successful execution of Add changes the running value once. |
| Choose **Restart and Run All** | Start with empty state, then run Headers → Start → Add → Show. Show prints `5`. |

The execution counter records when a cell last ran. Its page position only determines where it appears and when **Run All** reaches it. Reordering cells does not itself execute code.

## What goes in the file

| Field | Draft meaning |
| --- | --- |
| `format` | Exact string `klisson-notebook` identifies this document family. |
| `formatVersion` | Integer `0` marks this experimental layout. A future stable version needs a documented reader and migration plan. |
| `language` and `standard` | The example requests `c` and `c17`. A future C++ profile must name the dialect and record its tested support. Preserve an unavailable selection when opening. |
| `cells` | Ordered list. Each cell has a unique, stable string `id`, a `kind` and a UTF-8 `source` string. Moving a cell keeps its ID. |
| `kind` | `markdown` for notes, `declarations` for headers and file-scope declarations or helper definitions, `code` for statements and block-scope declarations in the shared implicit `main` context. |

The example stores editable content only. Execution counts, live memory, buffers, open files and handles are session data. Open a received or downloaded file idle. For an unknown version, preserve the original file and offer read-only inspection or export. Report malformed files, duplicate IDs and unsupported cell kinds without overwriting the input. If saved output is added later, define its size limits, trust rules and how the reader marks it stale.

## Behaviors to test

| Situation | Proposed behavior |
| --- | --- |
| A cell uses a variable before it has been declared | Give the compiler diagnostic in that cell. Continue from the last successful state after a compile error. |
| An executed cell is edited, moved or deleted | Update the document immediately. Mark affected results or, conservatively, the session as stale. Offer a clean restart and run in page order. |
| A learner runs a statement cell twice | Execute the statement once per request. A second declaration of the same name can produce a normal redeclaration diagnostic. |
| A cell crashes or the learner presses Stop | Keep the source and collected diagnostics. If the runtime cannot preserve a consistent session, mark it ended and require restart. Do not promise to undo external effects. |
| A cell needs standard input or writes a file | Make input and virtual-file permissions explicit. Earlier visible output and file writes must never be silently duplicated to reconstruct state. |
| A notebook contains an explicit `main` or a mix of definitions and statements | The first prototype may ask the author to use separate cells or open a standalone project. Report what is supported and show the original cell and line. |

## Implementation experiment

Compare a long-lived compiler/interpreter session with compiling a recorded sequence of successful snippets into a fresh translation unit. An incremental session must retain scope and recover predictably after errors. Reconstruction can demonstrate the integer example using a generated enclosing function, source mapping and capture of the newly requested output. It re-executes prior computations, so its early test set should be limited to deterministic snippets with captured text output.

Before enabling replay for general code, settle how input consumption, file changes, randomness, time, pointers and C++ object lifetimes behave. Repeating prior side effects can corrupt a result even when the last line of output looks right. If a capability cannot be supported faithfully, report it as unavailable for that notebook target. Keep the `.ccnb` reader independent of the chosen execution engine.

The evaluation should also try macros, helper functions, shadowing, a return from the implicit body and destructors in C++. Record which examples worked on each target, how diagnostics map to cell IDs and lines, and the cost of the hundredth cell execution. The choice of engine, implicit-scope rules and any C++ behavior beyond tested examples remain open for the prototype. [Architecture](architecture.md) · [Decision register](roadmap.md#open-decisions)
