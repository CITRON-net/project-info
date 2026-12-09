# Foundations that are costly to add later

**Proposal, 2026-12-09.** Some qualities cost little when the first lines of code respect them and a great deal once hundreds of components, stored files and classrooms depend on the opposite. The founder asked for a review of these long-term concerns so that everything built from now on is ready for them. This page records that review: what the handbook and checklist already cover, and, for each gap, why it is costly later, a rule for new code, a test that could disprove the rule, and a checklist task. Nothing on this page is implemented yet, and each rule stays a proposal until the founder accepts it.

**How to use this page.** Before starting a task, check whether it touches a section below and apply its rule. If a rule turns out to be wrong, change it here with the reason rather than quietly ignoring it. Interface languages, scripts and right-to-left layout have their own page and tasks (I18N), so this page only points to them where text is involved.

## Already covered

The review found these concerns already handled well enough that new rules would only repeat them. A task listed here still has to be done; the point is that its design already prevents a costly retrofit.

| Concern | Where it is handled |
| --- | --- |
| Interface languages, scripts and right-to-left layout | Owner direction of 2026-12-09, with its own handbook page and I18N tasks |
| Boundaries between untrusted source, compiler, guest program, imports, storage and toolchain | [Minimal threat model](security-and-quality.md#minimal-threat-model) (F-10); the browser IDE build already sets a restrictive Content Security Policy (`apps/ide/vite.config.ts` in website_ide) |
| One workspace shared by the browser and desktop apps | [Repository and package map](https://github.com/Klisson-net/desktop-ide/blob/main/docs/repositories-and-packages.md) and [desktop host](https://github.com/Klisson-net/desktop-ide/blob/main/docs/desktop-host.md) (F-01, F-11); `packages/core` in website_ide is compiled without DOM or Node.js types, so it cannot depend on the browser by accident |
| Replacing the editor | Editor adapter boundary (IDE-20, LATER-05) in [technology stack](technology-stack.md#editor-engine-and-adapter-boundary) |
| Offline use and toolchain updates | WEB-13, WEB-15, SITE-06 and the service worker row of the [technology stack](technology-stack.md#preferred-stack) |
| Project, notebook and course formats | CORE-01 (the project manifest already has `formatVersion` 0 and reports an unsupported version), NB-01 and NB-11, AC-01, AC-02 and AC-10 |
| Accounts and sync | Deferred with conditions (LATER-01, LATER-02); [persistence table](architecture.md#persistence-and-recovery) and origin separation in the threat model |
| Accessibility target and themes | WCAG 2.2 AA proposed in [interface design](interface.md#checks-for-a-design-review); IDE-18, AC-14, MAP-11 and REL-05 |
| Performance on the minimum device | [Budgets](architecture.md#first-targets) agreed in F-03; WEB-13, REL-06 and MAP-12; the toolchain bundle budget is already checked in CI |
| Dependency review and release versioning | F-07, F-09 and REL-10 |

[Security and engineering quality](security-and-quality.md) · [Technical architecture](architecture.md) · [Implementation checklist](../TODO.md)
