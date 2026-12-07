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

WCAG 2.2 AA is the proposed accessibility target. Claim conformance only for a tested release and documented scope. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

[User guide](user-guide.md) · [Project overview](../README.md)
