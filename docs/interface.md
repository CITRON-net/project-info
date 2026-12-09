# Interface design

**Direction.** Klisson should feel familiar to someone who uses a JetBrains IDE or VS Code, and approachable to a learner running one line for the first time. Kerbal Space Program 2 is a reference for spatial typography, instrument panels and clear icon shapes. The Academy draws on the terminal feel of Claude's CLI. Klisson needs its own typography, artwork, icons and sounds wherever used.

## The coding workspace

Keep the source editor central. A collapsible file tree sits to one side. The run target, standard, Run and Stop occupy a predictable toolbar. A lower panel holds standard input, output and diagnostics. On a narrow window the tree and output can become switchable panels while the active file and run result stay easy to find.

| Task | Interaction to prototype |
| --- | --- |
| Write comfortably | Syntax highlighting, indentation, paired delimiters, undo/redo, find and replace, line numbers and keyboard shortcuts. Support normal text selection, paste and input methods. |
| Understand a project | File tabs, project search, navigation to a definition, completion and inline diagnostics. Use the same profile for the editor and the build. |
| Run and inspect | Show downloading, compiling, running, stopped and finished states in words. A clickable diagnostic opens its line. Keep build errors distinct from program output. |
| Debug a desktop project | Leave room for breakpoints, stepping, variable inspection and a call stack as the native tools mature. Advertise controls as their targets gain support. |
| Read a notebook | Give each cell a run control, a clear code or text label, its output directly below it and an execution count distinct from page position. Changes since execution need a text indicator. |

### Terminal placement

**Direction (2026-12-08).** The user chooses how the program terminal appears, in the browser IDE and in the desktop app alike. It can float as a window that the user drags anywhere, which shows students that their program runs as a separate instance. It can also be docked in the workspace's lower panel, as in VS Code or CLion. Switching between the two takes one action and the choice is remembered. This is one of many features the founder wants users to be able to choose, so the preference belongs to the general settings system (IDE-17) rather than to the terminal code. [IDE-22](../TODO.md#3-core-ide-and-persistence)

- **One terminal, two layouts.** Both layouts host the same xterm.js adapter (IDE-20). Switching moves the terminal without restarting or interrupting the program, and keeps its scrollback and input. Compiler diagnostics stay in the docked output panel either way.
- **Usable without dragging.** A floating window also moves and resizes with the keyboard, stays reachable on screen and has a reset to its default position. WCAG 2.2 asks for an alternative to dragging. A narrow window or 200% zoom falls back to the docked panel.
- **Stored with the device, not the project.** The layout is an interface preference kept with the user's settings. It never changes the `.ccnb` or project files, so a shared project opens in each person's own layout.
- **Possible later steps (not committed).** On desktop, the floating terminal could become a real operating-system window through the Rust host's multi-window support, with its own reviewed permissions. On the web, it could open in a separate browser window. That window must keep the cross-origin isolation required for interactive input (WEB-14), and a pop-up blocker must leave the in-page window available. Each would be its own task after IDE-22.

### Terminal welcome banner

**Direction (2026-12-08).** The program terminal can greet the user with a small, colourful design, in the spirit of modern command-line tools such as Claude's CLI. It can show the user's name and information about the software and the runtime. It must be optional and very easy to turn off. [IDE-23](../TODO.md#3-core-ide-and-persistence)

- **Klisson's own look.** Use the calisson emblem and the brand colours (purple, cream and orange), drawn as original text art. Do not copy another product's banner, typeface or mascot.
- **Useful content.** The display name the user chose, if any, the Klisson version, the project's language and standard (for example C17), the compiler and toolchain version, and where the program runs (browser sandbox or native). An optional short tip can follow. Without a display name, the banner shows no personal data.
- **Easy to turn off.** One setting in the general settings system (IDE-17) chooses full, one line or off, and the choice persists. The founder decides the default when the task starts.
- **Kept apart from the program.** The IDE draws the banner before the program starts. It never reaches the program's input or output, so checking, exercises, exports and copied output see only what the program printed.
- **Accessible and calm.** Colours keep their contrast in both themes and on a projector, and the information stays readable as plain text. An animation is short and never delays the run; with reduced motion the banner is static. Assistive technology hears one short summary line rather than the artwork.

### ASCII art in loading states

**Direction (2026-12-08).** Small pieces of ASCII or dot-matrix art can appear here and there in the interface, notably while something loads, such as the toolchain download or a compile. A piece may be chosen at random so that waits feel alive. The founder's inspirations (an ASCII rocket, a circle of typewriter characters, halftone dot shapes and a dot-matrix night scene) are style references only. Every piece is original Klisson art in the brand colours. [IDE-24](../TODO.md#3-core-ide-and-persistence) · [ASCII art references](ascii-art-references.md)

- **A small, extensible set.** Each piece is a data file with its frames, colours, alt text and licence, reviewed like any other asset. Adding a piece never needs code changes, and tests can fix the random choice so screenshots stay stable.
- **Decoration, not information.** The real state stays in words beside the art: downloading, compiling, the percentage and Cancel. The art never hides progress or delays work.
- **The same rules as the banner.** A switch next to the terminal banner setting (IDE-23) turns the art off. Reduced motion shows a still frame, nothing flashes more than three times a second, both themes and a projector stay readable, and assistive technology hears the progress rather than the characters.
- **Light on classroom hardware.** Art is plain text, not large images. Animation pauses in a hidden tab and stays within the minimum device's performance budget.

## Languages and writing directions

**Direction (2026-12-09).** The interface will be offered in many languages, including Chinese, Japanese, Korean, Russian, Arabic and Hebrew. In a right-to-left language the workspace mirrors: the file tree moves to the other side and pointing icons flip. The source editor, the program terminal and the output panels stay left to right, as in VS Code and CLion. Every screen follows the [rules for every interface](languages.md#rules-for-every-interface) from its first version. [I18N tasks](../TODO.md#3b-interface-languages)

## The Academy

Use monospace accents, text prompts, thin rules and a restrained terminal palette for the learning path. The learning path is an explorable top-down pixel-art world, with selectable chapter regions that zoom into matching isometric 3D areas and individual exercise locations. A brief glow on a completed challenge can mark progress. Keep the world original and spatially consistent across both views; retain a conventional accessible curriculum list. [World map and chapter exploration](academy/world-map.md) Long lessons, reading text and the code editor need calm, flat backgrounds. Keep core exercises, optional practice and advanced extensions distinguishable by labels and shapes.

The spatial display face belongs on short headings and navigation. Use a legible reading face for instructions and a code face that distinguishes `0/O`, `1/l/I` and braces. Design light and dark themes from the start. In light mode, a teacher should be able to project a compiler diagnostic at the back of a classroom. ASCII illustrations that convey information need a text equivalent.

## Settings and the learning companion

**Direction.** Provide a simple settings view for ordinary preferences and an advanced view with VS Code-like customization depth. Keep the optional Academy companion available in a corner without displacing the editor. Its movement, reactions, highlights, hint frequency and complete disable switch should be controllable. Respect keyboard focus, reduced motion and both themes. [Learning companion](academy/companion.md)

## Checks for a design review

- Complete the edit → run → diagnose → fix loop using the keyboard. Focus remains visible, and the editor provides a way to move focus back to the surrounding controls.
- Announce run completion and errors to assistive technology without announcing every output byte. Label icon buttons, preserve reading order and pair color with text or shape.
- With reduced motion enabled, replace movement, parallax, shine and pulsing effects with static states. Core actions should remain available during transitions.
- At 200% zoom or in a narrow window, reach the active code, run controls and error message. Check both themes for contrast and test on a projector.
- In the pseudo-locale, no text stays plain English or gets clipped. In the right-to-left pseudo-locale, the layout mirrors and the code stays left to right.

WCAG 2.2 AA is the proposed accessibility target. Claim conformance only for a tested release and documented scope. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

[User guide](user-guide.md) · [Project overview](../README.md)
