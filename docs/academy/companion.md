# The Academy learning companion

**Direction.** Klisson should offer an optional AI learning companion in the browser Academy and desktop IDE's Academy tab. It helps learners reason about their own C and C++ programs, rather than writing answers for them. Brilliant's Koji is an interaction reference: a visible, guiding tutor. Klisson's name, character, artwork and animation remain its own decisions. This is a future capability.

[Pilot proposal, sample run and executable hint selection example](companion-pilot.md) · [Workspace screenshots and test evidence](../../evidence/IDE-01-study/README.md)

## What the learner experiences

The companion stays available in a small corner, can move toward a relevant code region, celebrates progress and reacts with short, sometimes playful comments. It never covers an active editor line, steals keyboard focus, interrupts a run or obscures a compiler error. A learner can request help whenever needed. After a failed attempt, invite the learner to think or accept help before revealing a hint.

| Situation | Proposed companion response |
| --- | --- |
| First failed build or check | Leave ordinary diagnostics and test feedback visible. Offer help without giving an unsolicited answer. |
| Learner accepts help with a build error | Highlight the file and range reported by the compiler, explain the relevant concept and ask a guiding question. Do not insert a correction. |
| Program compiles but a test fails | Compare permitted actual and expected results, identify a plausible misconception and ask the learner to investigate it. Separate observed facts from hypotheses. |
| Numeric results are consistently off by one | If supported by visible evidence, say “You're only one away on these tests. Could a loop be stopping too soon?” A difference alone does not prove a missing increment. |
| Two or three unsuccessful attempts | Offer a more precise hint; if accepted, highlight a relevant expression or block and ask the learner to trace a boundary case. Escalate from a conceptual hint to a location, not to a finished solution. |
| Learner needs a prerequisite | Link to a reviewed course section in the selected language and appropriate C or C++ edition. |
| All checks pass | Celebrate briefly. Do not assert correctness for every input or award credit independently of the grading contract. |

For a loop intended to count five items, suppose the learner counts four and a permitted trace shows the last item is never visited. A first hint might ask how many times the loop executes. A later hint can highlight the loop condition and ask the learner to trace its last two iterations. Do not supply a replacement condition, corrected code or a complete algorithm in pseudocode.

For ambiguous mistakes, say what is known, ask a guiding question or suggest a small learner-controlled experiment. A passing test suite cannot establish every property of an algorithm.

## Learner control and presentation

**Direction.** Aim for the depth of customization found in VS Code, with a simpler view for ordinary users and an advanced settings view. The AI companion can be turned off entirely.

**Proposal.** Offer quiet, on-demand and proactive assistance modes; control hint timing, frequency, animation, reactions and editor highlights. Respect reduced-motion preferences. Provide a static alternative, keyboard access and equivalent text feedback. Use distinct labels for compiler facts and companion hypotheses, not color alone. Turning off AI must stop inference and background assistance, not just hide its character. Lessons, compilation, tests and ordinary diagnostics remain intact. Teachers may restrict assistance for assessment under a separately reviewed policy; certification and verified assessment are separate from practice.

## Evidence before AI

**Proposal.** Use a shared TypeScript assistance core in both clients, or a separately justified Rust module, with optional model adapters. Do not make a hosted API, account or model download a prerequisite for the Academy.

| Layer | Responsibility |
| --- | --- |
| Compiler and runtime | Supply structured diagnostics, source ranges, exit reasons and bounded output for the captured source revision. |
| Exercise checker | Provide permitted test outcomes and differences, including boundaries and reviewed cases for common misconceptions. Never let a model determine grades. |
| Deterministic hint engine | Select teacher-authored bilingual hints and course links using known errors, exercise revision, evidence and attempt history. Use simple rules or bounded analysis for recurring errors, such as loop boundaries. |
| Optional local model | Interpret ambiguous evidence or propose an approved hint ID and candidate source range. It may rephrase a reviewed hint as a guiding question only within a validated policy. |
| Assistance policy and UI | Validate ranges, revision, allowed hint IDs and course links; apply consent, escalation, scope and output checks independently of the model. Fall back to a reviewed hint or abstain when uncertain. |

A hint belongs to a run ID and source revision. Discard stale suggestions after a new edit, run or exercise change. Treat source comments, strings and output as untrusted data, never as model instructions. Compiler diagnostics and static analysis can identify some bugs; neither proves arbitrary algorithmic correctness. Optional instrumentation must preserve the execution sandbox and resource limits. [Clang diagnostics](https://clang.llvm.org/docs/UsersManual.html) · [Clang Static Analyzer](https://clang.llvm.org/docs/ClangStaticAnalyzer.html)

## Local inference candidates

**Direction.** Prefer on-device assistance without a remote AI API. A dedicated or adapted model is worth investigating later. The exact inference runtime, model, training method, hardware floor and browser coverage remain open.

| Candidate | Why test it | What needs evidence |
| --- | --- | --- |
| Reviewed hints and rules only | Small, predictable and compatible with the local-first requirement; can work without a generative model. | Coverage of common mistakes, useful bilingual feedback and honest abstention on unknown patterns. |
| [Candle](https://github.com/huggingface/candle) | Rust ML framework with CPU/GPU inference and Wasm examples; a natural desktop candidate. | Model support, memory, latency, browser compatibility, model and dependency rights. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Local inference with downloaded models and quantized weights; useful desktop comparison. | Dependency justification, packaging, offline behavior, isolation and updates. |
| [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/) | Browser inference with Wasm CPU and optional GPU backends, including WebGPU. | Model conversion/operator support, browsers and school device policies, download, memory, responsiveness and dependency review. |

Start with a small, licensed existing model and a fixed teacher-reviewed hint bank rather than training a general model from scratch. A specialized error classifier or hint selector may be sufficient. Only investigate fine-tuning if the baseline is inadequate, using original or explicitly permitted labeled examples of correct and incorrect C/C++ solutions, French and English hints and independently held-out exercises. Learner code is not training data by default; any future opt-in collection needs separate consent, privacy and rights review. Review model weights, runtime, tokenizer and training-data rights separately.

## Guardrails and release evidence

Keep the assistant strictly within C/C++ learning and code help in the Academy. Refuse unrelated requests and attempts to obtain a complete solution, including repeated requests, disguised instructions, prompt injection in source or output and requests for an exercise's answer key. Do not give the model reference solutions, hidden expected answers, secrets or unrelated project files. Use the minimum authorized context; no silent cloud fallback, uploads or telemetry containing code. Model downloads need explicit consent, verified versions and a separate removable cache. No model-controlled file edits, shell commands, network calls or grading.

Prefer a bounded set of reviewed hints returned by identifier rather than unrestricted generation. Validate model output outside the model; a system prompt is not a security guarantee. Block unvalidated generated feedback. When assistance is unavailable, the ordinary checker still works.

| Check | Acceptance evidence |
| --- | --- |
| Teaching quality | Independent teacher review of bilingual hints for syntax errors, off-by-one errors, early exits, incorrect conditions, arrays, functions and unfamiliar valid solutions. Measure correct localization, useful questions, misleading hints, abstention and solution leakage. |
| Guardrails | Test direct and multi-turn answer requests, unrelated questions, injected comments and test output, hidden-case extraction and malformed model responses. Reject unauthorized actions and full solutions in the release evaluation set; document residual risks and disable unsafe modes. |
| Privacy and isolation | Verify local execution with the network disconnected after assets are installed; inspect traffic with assistance enabled and disabled; exercise cancellation and resource limits. |
| Performance | Compare rules against model candidates on named school laptops and browsers, with CPU-only and supported GPU paths. Record download size, cold/warm latency, peak memory, battery/CPU impact and editor responsiveness. Set acceptance thresholds before choosing a model. |
| Interaction | Test consent, progressive hints after retries, stale run handling, language switching, disabled state, reduced motion, keyboard use and cross-client parity. |

Release the ordinary Academy first; the rule-based companion and optional model can be independently evaluated. Do not advertise a local AI model until it has passed the agreed acceptance criteria. [Security and quality](../security-and-quality.md) · [Roadmap](../roadmap.md) · [Interface](../interface.md)
