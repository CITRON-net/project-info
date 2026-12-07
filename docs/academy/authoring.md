# Writing an Academy lesson or exercise

Aim for a learner who knows the listed prerequisites and has ten minutes to get started. Give them one observable goal, enough context to try it, an input they can inspect and feedback they can act on. Each published unit should have a named maintainer or reviewer and a source trail that another teacher can check.

## The content contract

| Record | What the author supplies |
| --- | --- |
| Lesson | Stable ID and revision, language and standard, prerequisites, learning outcome, original explanation, a complete runnable example and a suggested change to try. |
| Chapter video | Chapter ID and revision, French and English recordings, presenter and reviewer, captions/transcripts in the corresponding language, asset or provider identifier, rights and any time-coded links to lesson sections. |
| Exercise | Stable ID and revision, target/profile, prerequisites, original task, starter files, inputs and bounds, output and comparison rules, error behavior, sample, hints and completion criteria. |
| Verification | A reference solution or independently derived answer, cases for common mistakes and boundaries, and a check on every advertised runtime. Include a human review prompt for requirements such as algorithm choice, resource ownership or readability. |
| Companion hints | Reviewed French and English guiding questions, misconception and evidence triggers, escalation level, relevant chapter section, permitted source range or localization rule, and cases where the hint must abstain. Keep reference answers out of model context. |
| Source note | Author, title, edition or revision, URL or bibliography, chapter/clause when relevant, access or review date, how it informed the unit, and the licence or written permission for any reused material. |
| Individual dataset, when used | Generator version, exercise revision, stable assignment key, input constraints, expected-answer calculation, at least one public test vector and the recovery/export behavior. |

Teach a concept before requiring it. Distinguish invalid inputs that students must handle from inputs the generator guarantees. State whether whitespace is significant. Avoid checks that depend on the machine's pointer addresses, undefined behavior or a particular C library's `rand()` sequence. Use a code review or explanation when output alone cannot establish the learning outcome.

## Recording and reviewing chapter videos

The founder produces the first French and English recordings; future contributors can propose their own original recordings for review. Both versions should teach the same learning outcomes and use examples checked against the lesson's language standard and revision. Review the technical explanation, captions, audio, on-screen code legibility and links in both languages before publication. Publish each recording, with its captions and transcript, under CC BY-SA 4.0, like the written lesson. Record permission for third-party footage, audio or other reused material, and credit it with its own terms. [Licences](../source-and-permissions.md#what-each-licence-covers) When a chapter changes, mark outdated recordings and review both versions before claiming they match the new revision.

Keep video metadata separate from learner progress. A missing or unavailable video must not hide the written chapter or prevent practice. Hosting, playback and optional offline downloads are implementation decisions. [Curriculum](curriculum.md#chapter-videos)

## Individual input files

Give each local learner profile a random, opaque assignment key. Keep it with the learner's export. Use the same key, exercise ID, exercise revision and generator version to reproduce a file across retries and hosts. A real name, email or institutional identifier is unnecessary. Generate bytes using a specified algorithm and encoding, then derive the expected result independently of the learner's program.

Offer a small shared sample for discussion before issuing the personal file. Keep input sizes, value ranges and required edge cases comparable across learners. A regenerated assignment with a new version gets a new identity. Preserve earlier files and drafts, including when a learner imports a backup. A digest helps identify the exact bytes used for a report or dispute.

Personal inputs make one copied numeric answer less useful and still allow students to discuss algorithms together. Public generators and client-side checks are inspectable. Use them for practice and feedback. Any future verified assessment needs its own assessment and identity design. [Worked example with reproducible inputs](press-log.md)

## Which references to use

For an older classroom dialect or a lesson about a language change, consult the [edition-by-edition C and C++ reference](standards.md).

| Source | How it should inform a unit |
| --- | --- |
| Published ISO C and C++ standards | Use the edition being taught for normative language claims. Cite the edition and applicable clause. Start with the publication record and identify the corresponding edition for older-standard lessons. [C, ISO/IEC 9899](https://www.iso.org/standard/82075.html) · [C++, ISO/IEC 14882](https://www.iso.org/standard/83626.html) |
| WG14 and WG21 | Use committee papers for change history, draft wording and defect reports. Cite the document number, date and draft status. Check it against the published edition before describing a feature as standard. [WG14, C](https://www.open-std.org/jtc1/sc22/wg14/) · [WG21, C++](https://www.open-std.org/jtc1/sc22/wg21/) |
| Teaching books | K. N. King's *C Programming: A Modern Approach*, second edition, is useful for C99-era fundamentals. Jens Gustedt's *Modern C* covers C23 in its C23 edition. Bjarne Stroustrup's *Programming: Principles and Practice Using C++*, third edition, offers a C++ teaching sequence. Record the edition used for each unit. [King, publisher](https://wwnorton.co.uk/books/9780393979503-c-programming) · [Gustedt, author](https://gustedt.gitlabpages.inria.fr/modern-c/) · [Stroustrup, author](https://www.stroustrup.com/programming.html) |
| W3Schools | Use the topic sequence as a supplementary beginner reference. Cross-check technical claims and write Klisson's own explanations, examples and exercises. [C tutorial](https://www.w3schools.com/c/) · [Terms](https://www.w3schools.com/about/about_copyright.asp) |
| Advent of Code | Take inspiration from an approachable shared sample followed by an individual input file. Write a new task and generator. The organizer asks people to keep puzzle text and personal inputs out of public repositories. [Advent of Code FAQ](https://adventofcode.com/about) |
| Project Euler | Use its mathematical problem-solving approach for inspiration. Its main problem archive has CC BY-NC-SA 4.0 terms and other content has different terms. Link to a problem or write an original exercise. Review applicable terms before adapting anything. [Project Euler copyright](https://projecteuler.net/copyright) |
| Codewars | Use focused practice and progressive difficulty as design references. Link learners to the original kata for further practice. Keep Klisson prompts, tests and solutions original unless rights for a specific reuse are documented. [Codewars terms](https://www.codewars.com/about/terms-of-service) |
| CODEX_C | Use the founder's existing teaching sequence and exercise formats as a predecessor. Inspect attribution and underlying rights item by item before bringing content across. [Content authoring](https://github.com/S-L-A-K-E-R/CODEX_C/blob/46aaf1ed8f66a2007e23a585c27ad47dbd2645d1/docs/CONTENT_AUTHORING.md) · [Attribution](https://github.com/S-L-A-K-E-R/CODEX_C/blob/46aaf1ed8f66a2007e23a585c27ad47dbd2645d1/ATTRIBUTION.md) |

The default editorial practice is to write original explanations, tasks, sample data, tests and artwork. A citation records provenance. Actual reuse also needs a compatible licence or permission, with the required attribution carried into both clients.

[Curriculum](curriculum.md) · [Project permissions](../source-and-permissions.md)
