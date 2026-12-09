# Commercial licence: foundations

**Owner direction, 2026-12-09.** No commercial licence is planned or for sale, and Klisson stays open source. The founder asked for the foundations of an optional commercial licence to be laid now, like any other licensing work, and for the details to be left to a specialist. This page records those foundations in plain language: how a second licence would work, who might want one, what stays free whatever happens, what to watch for, and the questions for a lawyer. It is not legal advice and contains no licence text. Every rule marked **Proposal** stays a proposal until the founder accepts it.

The adopted licences and the contributor agreement are on the [licences and permissions](source-and-permissions.md) page. This page builds on them and changes none of them.

## In short

- Klisson's code is published under the AGPL. Anyone may use, change, sell or host it, as long as they share the source of what they distribute or offer over a network. A version once published stays available under the AGPL for good, and the proposed [pledge](#what-stays-free-forever) keeps future versions open too.
- A commercial licence would be a second, separate permission for the same code, for someone who wants to keep their changes to Klisson private. Buying it gives no extra features; it gives different terms.
- The owner can only sell that permission for what the owner holds the rights to: the owner's own work and contributions made under the [contributor agreement](contributor-agreement.md). Third-party code, such as the compiler or React, keeps its own licence and is never part of the sale.
- Selling even one licence makes the sale a commercial activity in the eyes of EU product rules (the Cyber Resilience Act and the new Product Liability Directive) and of French business, tax and website rules. None of that applies while nothing is sold, and most of it can wait until a first sale is close.
- What costs little now and a great deal later: keeping every dependency under a licence that a closed product can use, keeping every outside contribution under the contributor agreement, and marking which licence and owner each file has.

## How dual licensing works

The same code is offered on two sets of terms. The person receiving it chooses one.

| | Open source licence (always available) | Commercial licence (optional, on request) |
| --- | --- | --- |
| Licence | AGPL-3.0-or-later, unchanged | A contract with the owner, drafted by a lawyer before the first sale |
| Price | Free | Paid |
| What you may do | Use, study, change, sell and host Klisson | The same |
| What you must do | Give the complete source of what you distribute, or of a modified version that users reach over a network, to those recipients or users | Whatever the contract says, typically keep the notices and pay; no duty to share changes |
| Features and security fixes | All of them, at the same time as anyone else ([pledge](#what-stays-free-forever)) | The same, no more |

This is the model used for decades by projects such as [Qt](https://www.qt.io/licensing/), which is offered under open source licences and under a commercial licence. It differs from "open core", where paid editions get features the open edition lacks, and from "source available" licences, which are not open source. The proposed [pledge](#what-stays-free-forever) rules out both for Klisson.

### Who might ask for one

A commercial licence is only useful to someone who wants to do something the AGPL does not allow, or whose own rules forbid the AGPL. Examples:

- An education company that wants to embed a modified Klisson editor and runtime in its own closed learning platform, offered to schools over the internet, without publishing its changes.
- A maker of robotics or electronics kits that wants to ship a modified desktop app with its closed product.
- A company whose internal policy bans AGPL software altogether, even unchanged. Some large companies publish such policies, [Google](https://opensource.google/documentation/reference/using/agpl-policy) for example, so they buy a commercial licence for peace of mind rather than for a specific change.
- A publisher that wants to print Klisson lessons in a closed textbook without the ShareAlike condition of CC BY-SA. The owner can grant other terms for lessons the owner wrote, or that were contributed under the agreement, but not for material adapted from third parties.

A school, teacher or company that is happy to share its changes needs nothing: the AGPL already allows it, including for paid courses and paid hosting.

### Ways to earn money that need no commercial licence

Paid support, training, a hosted service for classrooms, donations, sponsorships and grants are all possible with the open source licences alone. They are listed here so that a commercial licence is never the only option considered. Paid support or hosting can still count as a commercial activity under EU product rules, so the [lawyer questions](#questions-for-a-lawyer) cover them too.

## What a commercial licence can and cannot cover

| Material | Can the owner license it on other terms? | Why |
| --- | --- | --- |
| Platform code written by the owner, including code written with an AI assistant under the owner's direction | Yes | The owner holds the rights, subject to the AI question in the [lawyer questions](#questions-for-a-lawyer). |
| Outside contributions made under the contributor agreement | Yes | Option Five of the [agreement](contributor-agreement.md) allows any licence, with the promise that the contribution also stays available under its open licence. |
| Outside contributions made without the agreement | No | They are licensed only under the AGPL. A commercial licence would need the author's written permission or a rewrite of that part. |
| Third-party dependencies: compiler, C library, React, Monaco, xterm.js and others | No | They keep their own licences. The buyer receives them under those licences, which is why they must allow use in a closed product ([dependency rule](#1-every-dependency-must-allow-a-closed-product)). |
| Code examples and the C23 compatibility runtime (MIT-0) | Nothing to sell | MIT-0 already lets anyone use them in any way, without conditions. |
| Lessons, hints, datasets and videos written by the owner or contributed under the agreement (CC BY-SA 4.0) | Yes | Same reasoning as for code. A video's licence never covers the presenter's image or voice for another use. |
| Teaching material adapted from third parties | No | It stays under the third party's terms. |
| AI models, if the companion ever ships one | No | Third-party models keep their own licences, some of which restrict commercial use or redistribution. Record each model's licence (AI-13). |
| Extensions written by others | No | They belong to their authors. Whether extensions that only call a published interface get an exception is open (LATER-03). |
| Programs and projects written by learners | Never | They belong to their authors. Klisson's licences cover Klisson, not the user's work. |
| The Klisson name and logo | Separately | A commercial licence grants no brand rights by itself. Brand use follows the [trademark policy](trademark-policy.md). |

## What stays free forever

**Proposal: the open edition pledge.** Contributors and users of dual-licensed projects often fear that the open version will one day be closed or left behind. Clear promises, made before any sale, prevent that fear. The founder is asked to adopt these four, published on this page and linked from the README:

1. **Same software.** Every feature of a commercially licensed copy of Klisson is also in the open source release, at the same time. A commercial licence sells different terms, never more features.
2. **Security fixes for everyone.** A security fix reaches the open source release no later than any commercially licensed copy.
3. **Always open source.** Klisson's own code stays available under AGPL-3.0-or-later, or another licence approved by the [Open Source Initiative](https://opensource.org/licenses), and is never moved to a "source available" licence. For outside contributions this is already a binding promise in Section 2.3 of the contributor agreement; the pledge extends it to the owner's own work.
4. **Learning stays free.** Course material stays under CC BY-SA 4.0, code examples under MIT-0, and learners' work belongs to the learners.

**Why it matters.** When owners changed the licence of their open source projects to restrict competitors (MongoDB in 2018, Elastic in 2021, HashiCorp's Terraform in 2023), large parts of their communities left and maintained open forks, [OpenSearch](https://opensearch.org/) and [OpenTofu](https://opentofu.org/manifesto/). Elastic later [added the AGPL back](https://www.elastic.co/blog/elasticsearch-is-open-source-again). Qt shows the other path: the [KDE Free Qt Foundation](https://kde.org/community/whatiskde/kdefreeqtfoundation/) agreement has guaranteed the open edition since 1998, and Qt is still dual-licensed today.

**Later option.** If an association or company ever holds Klisson's rights, a written agreement like the KDE one could make the pledge binding on it. Not needed now.

**Test that could disprove it.** Before any release, compare the feature list and the security fixes of the commercially licensed build with the open source release; any difference breaks the pledge.

## What to watch for

Each subsection gives the reason, the rule for now and, where there is one, the task that carries it.

### 1. Every dependency must allow a closed product

**Why.** A commercial licence is worthless if the product also contains code that a closed product may not use. One strong copyleft dependency, such as a GPL library, would force a buyer to publish their changes anyway, and removing it after features rely on it means a rewrite. A non-commercial licence, such as CC BY-NC, is worse: it blocks the sale outright and also conflicts with the AGPL.

**Proposal: licence classes for anything shipped in a Klisson build** (the app, the toolchain bundle, the desktop installer, the course site). Development tools that are not shipped, such as linters and test runners, are only checked for compatibility with the AGPL.

| Class | Licences | Rule |
| --- | --- | --- |
| Allowed | MIT, MIT-0, BSD-2-Clause, BSD-3-Clause, ISC, 0BSD, Zlib, Apache-2.0, Apache-2.0 WITH LLVM-exception, Unicode-3.0, CC0-1.0, and these combined with OR | Add after the usual dependency review (F-07). |
| Review case by case | MPL-2.0, LGPL, EPL-2.0, other weak copyleft; CC BY 4.0 for content; any custom licence | Founder decision recorded in the dependency review. Weak copyleft can be usable if the library's own files stay unchanged and separable, but a browser bundle makes that harder. |
| Not allowed | GPL, AGPL (other than Klisson's own), SSPL, EUPL; non-commercial or "source available" terms (CC BY-NC, BUSL, Commons Clause, Elastic License); unknown or missing licence | Do not ship. Find an alternative or ask the founder before any work depends on it. |

This list is what F-07a's CI check uses as the "founder-approved list".

**State on 2026-12-09.** Every component shipped by the browser IDE at website_ide `main` (`dc5d101`) is in the allowed class, from its `package.json` and the toolchain bundle's notices:

| Component | Licence | Note |
| --- | --- | --- |
| React, React DOM, scheduler | MIT | |
| `@bjorn3/browser_wasi_shim` 0.4.2 | MIT OR Apache-2.0 | |
| `@yowasp/clang` 21.1.4-3 packaging | ISC in `package.json`, Apache-2.0 in its repository | Both allowed; which one applies is still open (F-07) |
| LLVM, Clang, LLD, compiler-rt 21.1.4 | Apache-2.0 WITH LLVM-exception | |
| wasi-libc, with parts of musl, cloudlibc, dlmalloc and fts | MIT, BSD-style, Apache-2.0 (with and without LLVM-exception), public domain | Linked into learners' programs, which therefore never carry Klisson's AGPL |
| Planned: Monaco, xterm.js, Tauri, Astro | MIT; MIT; MIT OR Apache-2.0; MIT | Check again when each is adopted |

**Desktop native tools.** If the desktop app ever bundles a GPL tool, such as GCC or GDB, instead of calling one already installed on the computer, ask the lawyer first whether shipping it beside a commercially licensed app is acceptable.

**Task.** F-07 and F-07a.

### 2. Every outside contribution must be under the agreement

**Why.** A single outside contribution merged without the contributor agreement stays AGPL-only. A buyer could not receive that part, and finding and rewriting it years later is slow and uncertain.

**State on 2026-12-09.** Every commit on `main` of project-info, website_ide and desktop-ide is authored by the founder's account or by the AI assistant working for her; there is no outside contribution yet. CLA Assistant is active on the organization and reported `license/cla` as signed on project-info pull request #27.

**Rules for now:**

- Require the `license/cla` status check in the branch rules of every repository, so that no pull request can be merged without it (step 4 of the [bot setup](contributor-agreement.md#setting-up-the-signature-bot)).
- Have the agreement texts reviewed by a lawyer and update their status line (steps 2 and 4 of [before the agreement takes effect](contributor-agreement.md#before-the-agreement-takes-effect)).
- Keep third-party material marked "Not a Contribution" in its own pull request, as the agreement page already asks, so that it is never mistaken for owned code.
- If anything is ever merged without the agreement, record it, with its files, in the repository's notes, so that it can be rewritten or cleared before a sale.

### 3. Each file says its licence and owner

**Why.** Today the licence of a file follows from its repository and folder, and one package, `@klisson/c23-compat`, already mixes AGPL and MIT-0 files. A buyer's lawyer will ask which files are covered and who wrote them. Answering from the history of thousands of files is expensive; a short header added when each file is created is free.

**Proposal.** Adopt the [REUSE specification](https://reuse.software/spec/) from the Free Software Foundation Europe: each file carries an `SPDX-License-Identifier` and an `SPDX-FileCopyrightText` line, or is covered by a `REUSE.toml` file for files that cannot hold a comment, and a check in CI fails when a file has no licence. Third-party files keep their own licence lines. Adding the tool is a dependency change that needs its own review.

**Task.** F-08b.

### 4. The name is not registered

**Why.** A commercial licence grants no right to the Klisson name, but a buyer may want to say that their product is "based on Klisson" or to ship it under the name. The name is not a registered trademark ([decision of 2026-12-07](source-and-permissions.md#name-and-trademark)), so it is weaker against a company that registers a similar name first. A French filing costs 190 € for one class and 40 € for each additional class, for ten years ([INPI fees applicable from 2 July 2026](https://www.legalplace.fr/guides/prix-depot-marque-inpi/)), and gives six months of priority to file abroad.

**Rule for now.** Keep the decision not to register. Revisit it before the first sale, after the planned check for the sound-alike CLISSON in classes 9, 41 and 42.

### 5. Selling makes the seller a business

**Why.** Selling licences is a professional activity. In France it needs a business status and brings tax and website duties. These are recorded here so that they are not discovered on the day of a first sale. An accountant or lawyer confirms each one then.

- **Who sells.** The contributor agreement grants the rights to the founder as an individual and lets them be transferred to a later association or company. Selling as an individual needs a registered status, such as micro-entrepreneur, with a SIRET number. Selling through a company changes who signs and who is liable. Choose before the first sale.
- **VAT.** Under the French VAT exemption for small businesses (*franchise en base*), sales of services are invoiced without VAT while yearly turnover stays under a threshold, 37,500 € for services in 2026 ([Bpifrance Création](https://bpifrance-creation.fr/encyclopedie/fiscalite-lentreprise/tva/franchise-base-tva)). Sources disagree on the higher tolerance threshold for the year it is exceeded, so the accountant confirms the exact figures. Sales to buyers in other EU countries follow different rules (reverse charge for businesses, the EU One-Stop Shop for consumers).
- **Electronic invoices.** Every French business must be able to receive electronic invoices since 1 September 2026, and small businesses, micro-entrepreneurs included, must issue them from 1 September 2027 ([calendar](https://www.cegid.com/fr/facture-electronique-obligatoire/calendrier-facture-electronique/)).
- **Website legal notice.** A professional publisher must name themselves on the website, not only the host. This is already a pending decision for SITE-07 ([foundations page](long-term-foundations.md#decisions-for-the-founder)).
- **Terms of sale.** A sale to a business needs general terms of sale (*conditions générales de vente*); a sale to a consumer needs more, including withdrawal rights for digital content.

### 6. EU product rules apply to what is sold

**Why.** Two EU laws exempt free and open source software developed or supplied outside a commercial activity, and both apply once something is sold.

- **Cyber Resilience Act** ([Regulation (EU) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj)). In force since 10 December 2024. Reporting of actively exploited vulnerabilities applies from 11 September 2026, and the other duties from 11 December 2027. The Commission's guidance, adopted on 27 July 2026, says that charging for a commercial edition makes its supply a commercial activity, while unconditional donations do not ([summary of C(2026) 5252](https://cvdportal.com/cra-guidance/c-2026-5252), [plain-language reading](https://openresource.dev/articles/cyber-resilience-act-for-maintainers/)). A sold Klisson licence would therefore make the founder the manufacturer of the product sold, with duties for vulnerability handling, a bill of materials, security updates for a stated support period, conformity documentation and a CE marking. Whether the AGPL release of the same code then also falls in scope is not settled by the summaries; it is a question for the lawyer. The cheap parts (a security policy, private vulnerability reporting and bills of materials) are already planned in F-17 and help either way.
- **Product Liability Directive** ([Directive (EU) 2024/2853](https://eur-lex.europa.eu/eli/dir/2024/2853/oj)). It treats software as a product and applies to products placed on the market after 9 December 2026. Free and open source software supplied outside a commercial activity is excluded; a paid licence brings that product into scope ([IBA analysis](https://www.ibanet.org/European-Product-Liability-Directive-liability-for-software)). The damage covered includes the destruction or corruption of a person's non-professional data, such as a learner's files, and the liability cannot be removed by contract. Ask about insurance before a first sale.

### 7. Some free programmes exclude projects that sell licences

**Why.** Some services free for open source projects exclude projects that sell commercial licences. SignPath Foundation's free code signing is one; the handbook already rules it out for that reason ([desktop signing](architecture.md#first-targets)). Before a first sale, check the terms of every free programme Klisson then uses, such as code signing, hosting credits and grants.

### 8. Commercial buyers expect promises

**Why.** Companies buying a commercial licence usually expect a warranty, an indemnity against third-party intellectual property claims, support and a limit on liability. Each one is a risk the seller takes on, and an indemnity in particular depends on knowing exactly what the product contains (sections 1 to 3). The lawyer drafts these; the founder decides which to offer.

## Steps before a first sale

None of these is needed while nothing is sold. Together they are the gate for F-08c.

1. The founder decides on the [pledge](#what-stays-free-forever) and publishes it.
2. The dependency classes are in force in CI (F-07a) and no shipped component is outside the allowed class.
3. Every repository requires the contributor agreement check, and the agreement texts are reviewed.
4. Each file states its licence and owner (F-08b).
5. A business status is chosen and registered; VAT and invoicing are set up with an accountant.
6. A lawyer has answered the [questions below](#questions-for-a-lawyer) and drafted the standard commercial terms.
7. The trademark decision is revisited.
8. The legal notice names the professional publisher (SITE-07), and this page and the [licences page](source-and-permissions.md) record the outcome.

## Questions for a lawyer

Prepared so that one consultation can cover them. The lawyer should know French and EU software and consumer law.

**Licence terms**

1. Draft standard commercial licence terms for the platform code: scope (embedding, distribution, network use), duration, per-seat or per-deployment pricing, warranty, indemnity and liability limits.
2. Draft terms for course material on other terms than CC BY-SA 4.0, for material the owner wrote or received under the agreement.
3. Confirm that the open edition pledge, as written, creates no unwanted obligation, and whether it should be binding.
4. Confirm that the commercial terms can cover the AGPL's "or later" wording without conflict.

**Ownership**

5. Review the contributor agreement texts (Harmony 1.0, Option Five, French law) and confirm they allow the commercial licence and a later transfer to an association or company.
6. Most code so far was written with an AI assistant under the founder's direction. Confirm that the founder holds whatever rights exist in it (the assistant's terms [assign the provider's rights in outputs to the user](https://www.anthropic.com/legal/consumer-terms)), and whether parts with little human creative input are protected by copyright at all, which affects both the AGPL and the value of a commercial licence.
7. Confirm how to handle a contribution merged without the agreement, if one ever is.

**Product rules**

8. Under the Cyber Resilience Act, if the founder sells a commercial licence, which product is placed on the market, does the AGPL release of the same code fall in scope too, which category applies, and in which role (manufacturer, or steward if an association later holds the code)?
9. Do paid support, a paid hosted classroom service or paid training, without any licence sale, count as a commercial activity under the Cyber Resilience Act and the Product Liability Directive?
10. What insurance covers liability under the Product Liability Directive for a learning tool used by children?
11. Is shipping a GPL tool beside a commercially licensed desktop app acceptable (desktop native tools)?

**Business, tax and the website**

12. Which status suits the sale of licences by the founder: micro-entrepreneur, company or a later association, and how is licence income taxed?
13. VAT for sales to businesses and consumers in France, the EU and elsewhere, and the electronic invoicing duties.
14. The legal notice once the publisher is professional, and terms of sale for business and consumer buyers.

**Brand**

15. Whether to register Klisson before the first sale, in which classes and countries, after checking CLISSON.

## What this page does not do

It grants no licence, sets no price and contains no binding text. It does not change the AGPL, CC BY-SA 4.0 or MIT-0 licences, the contributor agreement or the trademark policy. Nobody has been contacted about it.

[Licences and permissions](source-and-permissions.md) · [Contributor agreement](contributor-agreement.md) · [Trademark policy](trademark-policy.md) · [Foundations that are costly to add later](long-term-foundations.md) · [Implementation checklist](../TODO.md)
