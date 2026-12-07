# Klisson Academy

**Direction.** The Academy should become a dependable place to learn C and C++, from a first program through advanced subjects. A learner can open the same lesson on the website or in the desktop IDE's **Academy** tab. Klisson publishes and maintains its own curriculum. Language specifications and their working groups remain the authorities for language rules.

## What a lesson feels like

A teacher shares a link to a chapter on loops. The learner reads a short explanation, predicts the output of a small program, runs it and changes one line. The first exercise asks them to apply that idea from a brief. A harder extension adds a genuine new constraint. They can come back to their draft after class or take the files to the desktop IDE.

This approach draws on CODEX_C's short runnable lessons, core exercises, optional practice, gold extensions and projects. Klisson can carry the teaching sequence forward while writing, reviewing and sourcing its own material. French and English editions with shared exercise IDs are a starting direction for classroom use. [CODEX_C teaching specification](https://github.com/S-L-A-K-E-R/CODEX_C/blob/46aaf1ed8f66a2007e23a585c27ad47dbd2645d1/docs/PRODUCT_SPECIFICATION.md) · [CODEX_C attribution](https://github.com/S-L-A-K-E-R/CODEX_C/blob/46aaf1ed8f66a2007e23a585c27ad47dbd2645d1/ATTRIBUTION.md)

## Explore the Academy world

**Direction.** Each chapter occupies a distinctive region in a global, top-down pixel-art map. Select a chapter to zoom into its matching isometric 3D area, see the chapter title and navigate individual exercises. The map follows the curriculum and the learner's checked progress in both Academy clients. Direct lesson links and a conventional curriculum list remain available. [World map and chapter exploration](world-map.md)

## Chapter videos

**Direction.** Every chapter should have an integrated video in French and in English, recorded initially by the founder and later by approved contributors. Learners can watch within the chapter on the website or the desktop IDE's Academy tab, then return to the same explanation, example or exercise without leaving their work.

**Proposal.** Keep both recordings tied to the same chapter ID and revision. Offer language selection, playback controls, captions, a transcript and links from relevant video segments to written material. Do not autoplay or make watching a requirement for solving an exercise. The written course and exercises remain usable when a video cannot be loaded or a learner works offline. Video hosting, caching and delivery remain open. [Authoring and sources](authoring.md)

## Learning companion

An optional companion should explain compiler diagnostics, guide the learner toward logic errors after unsuccessful attempts and link to relevant material, without solving the exercise for them. The same assistance policy applies in the browser and desktop Academy. [Learning companion](companion.md)

## Proposed C learning path

The sequence below sets prerequisites. A teacher should also be able to link directly to the topic a class is studying.

| Stage | Topics | A task that demonstrates the outcome |
| --- | --- | --- |
| 1. First programs | Compile and run, `main`, types, variables, expressions and formatted output | Calculate and print the cost of several crates. Explain the effect of integer division. |
| 2. Decisions and repetition | Comparisons, Boolean conditions, `if`, `switch`, `for`, `while` and simple input | Read a series of counts and report the first day a target is reached. |
| 3. Organizing a program | Functions, parameters, return values, scope, headers and multiple source files | Move unit conversion into a function and call it from two files. |
| 4. Collections and representation | Arrays, strings, bounds, pointers, value vs address, structs and enums | Keep a collection of named items, look one up and update it through a function. |
| 5. Working with files | Opening, reading, parsing, end-of-file, error handling, closing and writing | Analyze a supplied log, then solve the same contract with an individually generated file. |
| 6. Resource management and algorithms | Dynamic allocation, ownership conventions, data structures, sorting, searching and complexity | Build an index over a dataset and explain how memory use changes as it grows. |
| 7. Advanced tracks | Portability and undefined behavior, testing and debugging, toolchains, systems topics and selected standard-library features | Compare implementations under two named profiles and explain any target-dependent result. |

A lesson names its language edition whenever the choice affects an example. For instance, a loop-counter declaration in the `for` initializer suits a C99-or-later lesson. A C90 edition of that lesson can declare the counter at the beginning of the enclosing block. Maintain an edition-specific source note when publishing each variant.

## Proposed C++ learning path

C++ learners should start with idiomatic C++ and the standard library. The C path is available independently.

| Stage | Topics | A task that demonstrates the outcome |
| --- | --- | --- |
| First programs | Streams, types, initializers, decisions, loops and functions | Read measurements, convert their units and print a summary. |
| Values and collections | `std::string`, `std::vector`, references, `const`, iteration and algorithms | Group and sort a collection, explaining when a function receives a copy. |
| Types and lifetime | Classes, invariants, constructors, destructors, ownership, RAII and file streams | Encapsulate a file reader and show when it releases its resource. |
| Generic and larger programs | Templates, iterators, standard algorithms, build structure and testing | Implement a reusable operation and test it with two element types. |
| Advanced tracks | Move semantics, concurrency, performance and newer library facilities | Investigate a concrete workload on a profile that supports the feature being studied. |

## Exercises, progress and certificates

Core tasks establish an outcome, optional tasks provide another route to practice, and advanced extensions give a reason to revisit earlier code. Make sample inputs, expected output, constraints and hints visible. After file handling has been taught, use per-learner data for selected harder exercises. Browser and desktop should agree on the exercise revision, generated bytes and checks. [Worked challenge](press-log.md)

Track lesson completion, exercise attempts and drafts against stable IDs. A translated prompt should keep the same checks. A changed input contract needs a new revision so an old solution can still be understood. Restore a learner's local progress from an export before considering account-based progress.

Certificates are a long-term possibility after the IDE, course coverage and exercise review process are established. A future Klisson credential would need a published scope, standard/profile, assessment rubric, verification and an accessibility plan. It should identify the issuer and explain how the assessment established the learner's own work.

[Authoring and sources](authoring.md) · [Roadmap](../roadmap.md)
