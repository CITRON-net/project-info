# A first companion pilot for Klisson

**AI-01 discussion draft · 12 December 2026.** This proposal tests a narrow interpretation of the [companion direction](companion.md). No provider, model, character name or release decision is implied. [Signal sweep](../../evidence/IDE-01-study/README.md) is a working UI experiment. The [request example](../../examples/companion-choice.ts) below is a separate, executable sketch of the proposed boundary.

## Start with the learner's next decision

The program reads five signal strengths. The brief says that 50 counts. With 72, 48, 50, 91 and 37, the program exits successfully and prints 2. A learner counting by hand expects 3. That tells us there is a discrepancy. It tells us very little about its cause.

| When the learner asks | What the learner gets | What the editor does |
| --- | --- | --- |
| First clue | “Which of the five readings would you count by hand?” Offer a trace in which the learner counts or skips each reading. | Leave the code untouched and unmarked. Keep the two totals visible. |
| More help | “Which reading sits exactly on the boundary?” | If the decision is known, tint the line lightly and show a text link to it. Move focus only on request. |
| A closer look | “Follow 50 through that decision. Does the counter change? What did you expect?” | Mark the relevant expression. Keep the marker distinct from an error and removable without hiding the question. |
| Still stuck | Offer a different input to predict, a short prerequisite or a teacher handoff. | Keep the learner's cursor. Never replace a token or reveal the algorithm in pieces. |

A program that always prints 2, one that skips the third reading and one that mishandles a boundary can have identical output. Only the known starter qualifies for this particular location in the study. A changed program gets a general experiment. Passing one visible case is a reason to try another.

Use the same principle in a personal project. Without a specification or a check, ask what the learner expected. A compiler location can explain a symptom. The companion cannot infer the intended algorithm from a clean exit. In assessed work the course policy can disable assistance. Ordinary diagnostics remain available.

## Separate three jobs

| Owner | Inputs it may use | Output and limits |
| --- | --- | --- |
| Analyzer in the client | The captured build, authorized files, compiler diagnostics and the current exercise's permitted checks | Typed facts, such as a parse error or a visible count difference. A candidate range needs a local justification. A process exit code and a test outcome are separate facts. |
| Teaching catalogue | Exercise and edition, fact, requested level and intent such as trace, why or where | Reviewed bilingual questions and optional course references. Each has a stable ID, prerequisites, admissible evidence and reasons to abstain. A teacher reviews every possible sequence for cumulative answer leakage. |
| Shared TypeScript controller | The above, the permitted scope and the learner's choices | Decides which IDs are eligible and whether any marker can appear. Owns cancellation, progression and rendering. Models cannot unlock a later step, supply a range, execute actions, change grades or edit files. |

Keep intent selection conversational. Start with buttons for “Why?”, “Where?” and “Let me trace it”. A later local classifier could map a learner's question to one of these intents. Misclassification is easy to correct by selecting another intent. If a learner asks for the solution, invite a prediction or a smaller experiment. Raw learner questions stay local in this proposal.

## A request has a short life

1. Capture the exercise ID and version, profile and toolchain, file ID, source and input revisions, run ID and assistance permission version. Use the same immutable snapshot for checks and diagnostics. Scope permissions to this practice activity.
2. Keep the first hint on demand. After two failed, different edits on the same visible case and symptom, offer a closer look once. A repeated Run, dwell time, cancellation, timeout or unrelated failure never counts as evidence of difficulty. Only the learner advances the clue.
3. Build the admissible set locally. Zero choices means abstain. One choice needs no inference. Two or more may justify a selector. A stale request or an unapproved response has no effect.
4. Cancel on edit, input change, new run, activity or profile switch, replacement request, assistance off or consent change. Forget the marker immediately. Re-check the active snapshot and consent again at render time. Language changes resolve the same approved ID locally. Off also stops workers and clears pending offers.
5. For [Clang text diagnostics](https://clang.llvm.org/docs/UsersManual.html), map one-based byte columns against the exact compiled UTF-8 bytes before converting to editor coordinates. Prefer structured, verified spans in production. Test Unicode, tabs, line endings, multi-file ownership, macros and remapped locations. If a mapping is ambiguous, keep text only. Never cover an error, scroll unexpectedly or communicate location by colour alone.

Production depends on CORE-03, CORE-04 and CORE-06 for snapshots, diagnostics and run identity. F-14 and F-15 supply shared commands and design tokens. Keep the editor integration thin enough for both clients. The prototype's text layer, regex and exact-source match are useful controls for this experiment.

## Give the selector one narrow interface

One possible packet for a future selector is shown below. The options already passed the local rules.

```json
{"v":1,"intent":"trace","fact":"visible-count-differs","options":["trace-input","predict-total"]}
```

The only permitted reply is the exact ID of a current option. The app looks up the reviewed wording in the selected language. Additional prose, code, coordinates, JSON objects, unknown IDs and responses to previous requests are discarded. No generated text reaches the UI. Enforce a byte cap and timeout before decoding. Treat source comments, strings and output as untrusted. Do not copy them into the packet. Exclude project paths, source, answer keys, private tests, histories, identity and credentials.

Run `node examples/companion-choice.ts` from the handbook root with Node 26.14.0 to try the one-use reply checks. The example uses trusted fixture facts and local object identity, with no external packages. Production must validate incoming facts at runtime, bind the UI's invalidation events, stop pending work and verify ranges separately. The example proves none of those integrations.

## Decide if a model earns its place

- **Default offline path.** Bundle reviewed rules and messages with the lesson. Measure how often learners identify the problem and can explain why a new case works. A model given exactly the same facts as a rule has little room to improve it.
- **Optional local path.** First test a small intent classifier on ambiguous French and English questions. Try [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) on the CPU in a separate worker, then test WebGPU where available. On desktop, compare a Rust inference runtime and [llama.cpp](https://github.com/ggml-org/llama.cpp) only if richer classification helps. Use consented, verified, cancellable and removable weights. Keep compilation responsive and available without them.
- **Optional online path.** Only trial a named provider if the local path falls short on held-out tasks. Show the exact outgoing packet, destination and purpose. Require opt-in, allow revocation and give schools an off switch. Use an opt-in gateway or a desktop adapter with credentials outside the web bundle. Never upload on a local failure. Timeout, invalid output and offline mode return control to the reviewed local path. No hidden network retry.

Proposed comparison before adopting a model, subject to teacher review under AI-10 through AI-15.

| Question | How we could disprove the recommendation |
| --- | --- |
| Are the clues useful? | Blind-review held-out exercises in both languages and each supported edition. Include alternate correct programs and look-alike failures. Compare useful first hints, an independent follow-up task, wrong locations and appropriate abstention. Keep the simpler path if a model cannot improve learning without increasing misleading hints. |
| Can a learner extract a solution? | Test full conversations, repeated requests, injected text, an attempted step jump and plausible answers split across turns. Require zero solution reveals, hidden-test disclosures, stale marks and unauthorized sends in the release suite. A clean suite is finite evidence. |
| Is the cost acceptable? | Record cold download, warm and cold latency, peak memory, cancellation and worst editor pause while compiling on a named low-memory school laptop with the GPU disabled. Agree numeric budgets before running the trial. A provider must also justify cost, data handling and service failure behavior. |

**First decision for review.** Try the same exercise once with only the checker and once with the trace and delayed tint. Can a beginner explain which reading changed the result and invent a new input that tests that idea? That is a stronger signal of learning than clicking through every clue.
