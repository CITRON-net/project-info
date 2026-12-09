# Interface languages and writing directions

**Direction (founder, 2026-12-09).** The website, the browser IDE and the desktop app should become available in many languages, including those that do not use the Latin alphabet: Chinese, Japanese and Korean, Russian and other Cyrillic languages, and right-to-left languages such as Arabic and Hebrew. Everything coded from now on must be ready for that, even while only a few languages ship. Retrofitting translation and right-to-left layout into finished screens is expensive; following a few rules from the first line of code is cheap.

French and English remain the first two languages, as in the [roadmap](roadmap.md). Which languages come next, and when, is an [open decision](#open-decisions). Interface text and course material are translated separately: a new interface language does not promise translated lessons or videos, which travel with the course content ([curriculum](academy/curriculum.md), AC-01). Work is tracked as I18N-01 to I18N-08 in the [implementation checklist](../TODO.md#3b-interface-languages).

## What changes from one language to another

| Difference | Examples | What the interface needs |
| --- | --- | --- |
| Script and fonts | Chinese characters, Cyrillic, Arabic, Devanagari, Thai | A font that has the characters, and correct line breaking. |
| Writing direction | Arabic, Hebrew, Persian and Urdu read right to left | The whole layout mirrored: the file tree moves to the other side, back arrows point the other way. |
| Text length | German is often a third longer than English; Chinese is often shorter | Layouts that stretch and wrap instead of fixed widths. |
| Grammar | English has two plural forms, Russian has three for whole numbers, Arabic six, Japanese one | Whole sentences with plural and gender rules, never sentences glued together from pieces. |
| Numbers and dates | `12.3 MB` in English, `12,3 Mo` in French; day and month in different orders | Formatting through the browser's `Intl` objects, never by hand. |
| Typing | Chinese, Japanese and Korean use an input method that composes a word before committing it; French keyboards are AZERTY | Editors, terminals and shortcuts that respect composition and other keyboard layouts. |

## Rules for every interface

These rules apply to the browser IDE, the public website, the Academy and the desktop app, and to every shared package. An assistant changing interface code follows them without being asked.

1. **No hard-coded interface text.** Everything a user can read or hear comes from a message catalogue, looked up by a stable key: labels, buttons, status lines, errors, `aria-label`, `title`, `alt`, `placeholder` and the page title. Text only developers see, such as log lines, test names and errors that report a programming mistake, stays in English.
2. **Whole messages with named placeholders.** Never build a sentence from fragments, because word order differs between languages. Write `Finished with exit code {code}` as one message so a translator can move `{code}`. Plurals and other variants use ICU MessageFormat `plural` and `select`, which follow the [CLDR plural rules](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html) of each language. The catalogue format and library are chosen in I18N-02.
3. **Packages report codes, not sentences.** The runtime, toolchain loader, storage and the desktop host return a stable code with structured details, for example `{ code: "download", file, status }`. The interface turns that into text in the user's language. A technical detail shown to the user, such as a compiler diagnostic or a browser engine's trap message, is displayed verbatim and labelled as such, not translated. [Desktop host](https://github.com/Klisson-net/desktop-ide/blob/main/docs/desktop-host.md) handlers already return structured errors.
4. **Numbers, sizes, dates and lists through `Intl`.** Use `Intl.NumberFormat` (including units such as megabytes), `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat`, `Intl.ListFormat`, `Intl.PluralRules` and `Intl.Collator` for sorting names. Values that belong to the code keep the digits the compiler prints: exit codes, line and column numbers, byte offsets and C literals.
5. **Language and direction are declared.** The page's `<html>` element carries the current language in `lang` and its direction in `dir`, both updated when the user switches language. Text in another language than the page, such as a language's own name in a language menu, carries its own `lang`. Each language's metadata (BCP 47 tag, own name, direction) is data, never a condition in code.
6. **Layout follows the writing direction.** CSS uses logical properties: `margin-inline-start` rather than `margin-left`, `padding-inline`, `inset-inline-end`, `inline-size`, `text-align: start` and `float: inline-start`. With Tailwind, use the logical utilities (`ms-*`, `pe-*`, `start-*`) and the `rtl:` variant. Flexbox and grid already follow `dir`. Code that positions things in JavaScript, such as the floating terminal (IDE-22) or a tooltip, works in start and end coordinates or mirrors in right-to-left. Arrow-key navigation in tabs, trees and menus follows the visual direction.
7. **Icons that point are mirrored; icons that show objects are not.** Back and forward, chevrons, "open panel" arrows and progress that moves along a line flip in right-to-left. A play triangle, a check mark, a clock, the Klisson emblem, code braces and ASCII art do not.
8. **Code always stays left to right.** The source editor, program terminal, output and diagnostic panels, file paths, compiler options and command lines are always `dir="ltr"`, whatever the interface language, as in VS Code and CLion. Arabic or Hebrew text inside a string literal, a comment or program output is still the user's text and must stay readable (see [known limits](#known-limits)).
9. **User text inside a sentence is isolated.** A file name, project name or display name placed inside an interface message is wrapped in `<bdi>` or Unicode isolates, so a Hebrew file name in an English sentence, or an English one in an Arabic sentence, does not scramble the punctuation around it.
10. **Layouts stretch.** Text containers have no fixed width or height; buttons and tabs grow with their label and wrap when needed. Plan for text 40% longer than English, and much more for one- or two-word labels. Truncated text keeps its full version reachable by keyboard and screen reader. No text inside images.
11. **Emphasis that works in every script.** Chinese, Japanese and Korean fonts rarely have italics, and many scripts have no capital letters. Do not rely on italics, `text-transform: uppercase` or letter spacing to carry meaning; pair colour with a shape, a border or a word instead. Case changes in code use the user's locale (`toLocaleUpperCase(locale)`), since Turkish and others differ.
12. **Fonts fall back to the system.** Interface text uses the operating system's fonts (`system-ui`), which cover every script on the target systems. A brand display face, likely Latin-only, always falls back to them. The code font stack ends with a generic `monospace` so Chinese, Japanese and Korean characters still appear, at double width. Bundled fonts, such as [Noto](https://fonts.google.com/noto) subsets, load only for a language that needs them, and only if I18N-06 finds a target system without coverage; they count against the download budget.
13. **Input methods and keyboards work.** Editors, terminal input and search fields let input-method composition finish before acting on keys (`compositionstart`/`compositionend`, `event.isComposing`). Shortcuts are tested on AZERTY and on a non-Latin layout, and none depends on a character that some keyboards cannot type.
14. **Language choice is the user's.** The first visit follows the browser's or system's preferred languages, falling back through the chain (`fr-CA`, then `fr`, then the default). The user can change it in settings (IDE-17) and on the website; the choice is a device preference kept with the other boot preferences, never in project files. Switching language never loses a draft or interrupts a run. The language menu shows each language in its own name and script: Français, 日本語, العربية.

## Checks that prove it

| Check | What it catches | Task |
| --- | --- | --- |
| Lint rule against literal text in JSX and in `aria-label`, `title`, `alt` and `placeholder` | New hard-coded interface text | I18N-03 |
| Catalogue check in CI | A key missing from a language, an unused key, malformed ICU syntax, placeholders that differ from the source message | I18N-04 |
| Pseudo-locale: every message accented, bracketed and about 40% longer | Hard-coded text (it stays plain), clipped or overlapping text | I18N-04 |
| Right-to-left pseudo-locale with screenshots in Chromium, Firefox and WebKit | Physical left/right CSS, unmirrored icons, an editor or terminal that turned right to left | I18N-05 |
| Lint rule against physical CSS properties and Tailwind utilities (`margin-left`, `ml-*`, `text-align: left` and so on) | New left/right layout | I18N-05 |
| Sample text in each target script in the interface, code, output and file names, plus input-method typing | Missing glyphs, broken line breaks, composition bugs | I18N-06 |

End-to-end tests find elements by role, label key or test ID rather than by English text, so they keep working in every language.

## Known limits

- **Monaco and a right-to-left page.** Monaco does not support a right-to-left container ([monaco-editor #4869](https://github.com/microsoft/monaco-editor/issues/4869), [#5291](https://github.com/microsoft/monaco-editor/issues/5291), open on 2026-12-09), so the editor's container must be set to `dir="ltr"` explicitly (rule 8). The display of right-to-left text inside a line of code is also imperfect ([vscode #86667](https://github.com/microsoft/vscode/issues/86667), open on 2026-12-09). **Founder decision (2026-12-09):** this is minor; wait for Monaco to fix it upstream and check again in I18N-06 rather than work around it. The explicit left-to-right container stays, since it costs one attribute.
- **xterm.js and right-to-left output.** xterm.js does not reorder right-to-left text ([xterm.js #701](https://github.com/xtermjs/xterm.js/issues/701), open on 2026-12-09). A program printing Arabic or Hebrew may show its letters in the wrong visual order in the terminal. I18N-06 measures this and proposes a mitigation, for example a plain output view with normal text layout as an option beside the terminal.
- **Native ICU MessageFormat.** Browsers do not yet offer it: the [`Intl.MessageFormat` proposal](https://github.com/tc39/proposal-intl-messageformat), based on Unicode MessageFormat 2, is at Stage 1 of the TC39 process (checked 2026-12-09). A library is needed until then (I18N-02).

## Open decisions

- **Next languages.** Who translates and reviews them, and when each one starts. **Founder direction (2026-12-09):** no further languages for now. Prepare every interface first; add languages later, once the I18N checks show it all works technically. The order is then: other Latin-script languages first, such as Spanish and Italian; after them, possibly Chinese, Arabic, Russian, Japanese, Korean and others. Because the rules apply from the start, the later scripts and right-to-left writing need no redesign when their turn comes.
- **Default language** when none of the user's preferred languages is offered. English is proposed.
- **Who translates.** **Founder direction (2026-12-09):** interface text is first translated with AI, then reviewed by people who use Klisson and speak the language, such as students and friends. Later, with more users, translation problems are gathered from their own reports. The CI catalogue checks still catch broken placeholders and missing messages in AI output, and a language is offered only once a fluent reviewer has read it (I18N-07).
- **Reporting a translation problem.** A link in the interface opens a pre-filled report that the user reads and sends themselves, naming the language, the message key and the screen; nothing is sent automatically. Reporting through an issue needs no contributor agreement; a correction sent as a pull request does.
- **Translation platform.** For example Weblate (open source) or Crowdin, or files reviewed in pull requests only (I18N-07).
- **Course material.** Whether, and when, the Academy follows the interface into further languages, and what a learner sees for a chapter that has no translation yet.

[Interface design](interface.md) · [Technology stack](technology-stack.md) · [Implementation checklist](../TODO.md#3b-interface-languages) · [Roadmap](roadmap.md)
