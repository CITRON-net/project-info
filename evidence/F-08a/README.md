# F-08a: Klisson stays free

**Task.** F-08a, record that Klisson stays free and the rules that keep it reusable ([implementation checklist](../../TODO.md)).

**Pull request.** project-info [#28](https://github.com/Klisson-net/project-info/pull/28), merged on 2026-12-09 by the founder.

| Commit on `main` | Task | Change |
| --- | --- | --- |
| `5babebe` | F-08a | First version: foundations for an optional commercial licence |
| `0e01cb5` | F-08b, F-08c | Task lines for per-file licence markers and lawyer-drafted terms |
| `788d87f` | F-08a | Founder decisions: free forever, open edition pledge, no commercial licence; page renamed [docs/free-forever.md](../../docs/free-forever.md) |
| `f988a27` | F-08c | "Earning around Klisson" section; F-08c rescoped to the first paid offer |
| `2cd9fa3` | F-08a | Founder decision "permissive first" for dependencies |

**Owner decisions recorded, all on 2026-12-09:**

- The software is never sold, and the open edition pledge is adopted.
- No commercial licence is offered ("not planned, door left shut", chosen on a decision card).
- Any income comes only from offers around the software.
- Dependencies are permissive first. Copyleft is a rare, recorded exception and never part of learners' programs.

## Results

Checks run on `main` at `2cd9fa3` after the merge.

| Check | Result | File |
| --- | --- | --- |
| Relative links and anchors in the 7 changed files | 172 checked, 0 broken | [relative-links.log](relative-links.log), produced by [check_links.py](check_links.py) |
| External sources cited on the new page | 20 checked: 18 answer HTTP 200, and the 2 EUR-Lex addresses answer 202, which is its response to automated clients | [external-links.log](external-links.log) |
| Licences of everything the browser IDE ships, website_ide `dc5d101` | All permissive: MIT, ISC, MIT OR Apache-2.0, Apache-2.0 WITH LLVM-exception, BSD-2-Clause, BSD-3-Clause, CC0-1.0 | [dependency-licences.txt](dependency-licences.txt) |
| Authors of every commit on `main` of the three repositories | Only the founder's account (SLAKER) and the AI assistant (Claude), so no outside contributions | [commit-authors.txt](commit-authors.txt) |
| Contributor agreement check on the last pull request commit | `license/cla` success | [cla-status.txt](cla-status.txt) |

## What was checked by reading, not by a script

Each claim below was checked against its cited source on 2026-12-09:

- The dates of the Cyber Resilience Act and the Product Liability Directive.
- The Commission's CRA guidance of 27 July 2026.
- The VAT exemption threshold and the electronic invoicing calendar.
- The consumer mediator obligation.
- The French training-provider declaration and the CPF rules.
- The INPI fees.
- SignPath's licence condition.
- Google's AGPL policy.
- The assistant's terms on outputs.

## Limits

- Documentation only, and not legal or tax advice. The page asks a lawyer and an accountant to confirm each point before any paid offer.
- The CRA guidance was read through secondary summaries, not the Official Journal text.
- French government sites refused automated reading, so the consumer-law and training points rely on practical guides that cite the law.
- Sources disagree on the higher VAT tolerance threshold, so the page gives only the 37,500 € base.
- The dependency list covers the browser IDE only. The desktop app ships no code yet.
