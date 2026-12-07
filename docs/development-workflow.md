# Incremental development and AI-assisted contributions

**Direction.** The founder remains in control of Klisson's implementation. AI accelerates individual development tasks, one small, reviewable feature or fix at a time. A slower series of understandable commits is preferable to a large, opaque implementation. This applies across all Klisson repositories and to every AI coding tool.

## A single development brick

1. Choose one task with an observable outcome, preferably from the [implementation checklist](../TODO.md). State the affected repository, allowed files or modules, prerequisites, expected behavior, non-goals and acceptance checks.
2. Before editing, read the local instructions and relevant handbook section, inspect the current branch and working diff, and identify the smallest implementation and test plan. Ask for clarification if the task needs a product decision.
3. Implement only the requested change and its necessary tests or documentation. Preserve unrelated behavior, interfaces and existing user edits. Avoid opportunistic refactoring, restyling, dependency updates, broad formatting, renames or speculative features.
4. If a necessary change outside the agreed scope is discovered, explain the reason, alternatives and affected behavior before proceeding; seek founder approval for an expanded scope. Separate independent fixes into separate tasks.
5. Review the complete diff against the original request. Check that the feature works, existing relevant behavior remains intact and edge cases are covered. Report actual commands, results, untested targets and limitations; do not claim a check passed if it was not run.
6. Present the focused diff and test evidence to the founder for review. Commit only the approved scope with a descriptive message. Push when authorized; never rewrite shared history or mix unrelated work into that commit.
7. Mark the task complete only once its acceptance evidence is recorded. Start the next brick as a separate task, prompt and commit.

A single feature can require changes in multiple files or layers; the boundary is one coherent purpose, not one file. Split oversized features into independently verifiable bricks. A failed experiment can be documented separately without declaring it a shipped feature.

## Reusable task brief

```text
Task / checklist ID:
Repository and starting branch:
One requested outcome:
Relevant handbook sections:
Allowed scope and necessary dependencies:
Non-goals / behavior to preserve:
Acceptance checks:
Commit and push permission:
```

Ask the assistant to inspect the proposed diff for scope creep before committing, including unexpected file changes, dependency churn, unrelated formatting and regressions. Use the existing tests and appropriate target builds; run a manual reproduction if the behavior is visual or interactive.

## Example

A task to add a C17 Run button should not also redesign the editor or implement C++ support. A minimal disabled/running state, cancellation behavior if explicitly in scope, and tests for the specified action can be included as part of the task. If the run pipeline is absent, record that prerequisite rather than silently implementing an entire compiler architecture in the same commit.

[Agent instructions](../AGENTS.md) · [Contributor guide](../CONTRIBUTING.md) · [Engineering quality](security-and-quality.md) · [Roadmap](roadmap.md)
