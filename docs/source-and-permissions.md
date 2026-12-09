# Licences and commercial permissions

**Owner decision, 2026-12-07.** Klisson is open source. First-party platform code is licensed under the GNU Affero General Public License, version 3 or any later version (AGPL-3.0-or-later). Course material and this handbook are licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0). Code examples are licensed under MIT No Attribution (MIT-0).

**Owner decisions, 2026-12-09.** Klisson's software stays free forever and is never sold, under an [open edition pledge](free-forever.md#the-open-edition-pledge). A separate commercial licence for a use the AGPL does not allow is not planned and not offered; it could only return through a new, public owner decision that keeps the pledge. [Klisson stays free](free-forever.md)

**Rationale.** The AGPL requires anyone who distributes Klisson, or offers a modified version to users over a network, to provide the complete corresponding source to those recipients or users under the same licence. It does not require a public release. Distributing a closed product built on Klisson, or running a closed modified version as a network service, is therefore not allowed, while Klisson still meets the [Open Source Definition](https://opensource.org/osd) and stays eligible for programmes that require an open source licence. The accepted trade-off: anyone may sell or host Klisson, changed or unchanged, provided they meet those source obligations. [AGPL-3.0 summary](https://choosealicense.com/licenses/agpl-3.0/)

## What each licence covers

| Material | Terms | Licence text |
| --- | --- | --- |
| Platform source code: the browser IDE, desktop IDE, course website software, shared packages and build scripts in Klisson-net software repositories | AGPL-3.0-or-later. Each software repository carries its own copy as `LICENSE` when it publishes code. | [AGPL-3.0-or-later](../LICENSES/AGPL-3.0-or-later.txt) |
| This handbook, lesson and exercise text, hints written for the Academy and its companion, and original datasets | CC BY-SA 4.0. Adaptations must credit the source and use the same licence. | [CC BY-SA 4.0](../LICENSES/CC-BY-SA-4.0.txt) |
| Code examples: code blocks in lessons and in this handbook, starter code and the files in [`examples/`](../examples/) | MIT-0. Copy them into any work without attribution or conditions. | [MIT-0](../LICENSES/MIT-0.txt) |
| Programs that learners and other users write | Belong to their authors. Klisson's licences cover Klisson, not the user's work. Runtime libraries linked into a compiled program keep their own licences. | — |
| Third-party dependencies, compilers, libraries, AI models and reused teaching material | Keep their own licences and notices. Record each one with its licence (F-07, AI-13). Material adapted into a lesson must be compatible with CC BY-SA 4.0; non-commercial material, such as Project Euler's CC BY-NC-SA archive, is not. [Authoring and sources](academy/authoring.md) | — |
| Chapter videos, with their captions and transcripts | CC BY-SA 4.0, like the lessons. The licence does not license the presenter's image or voice for any other use, and a reuse must not suggest that the presenter endorses it. Third-party music, footage or other material in a video keeps its own terms and is credited. | [CC BY-SA 4.0](../LICENSES/CC-BY-SA-4.0.txt) |
| The Klisson name and logo | Not covered by these licences. Their use is set out in the [trademark policy](trademark-policy.md). | — |

Code licensed under the AGPL must use dependencies whose licences are compatible with it. Check compatibility as part of each dependency review. [Security and quality](security-and-quality.md)

## Commercial use

Anyone may use Klisson commercially under its open licences, as the table shows. No commercial licence is offered for uses the AGPL does not allow (owner decision, 2026-12-09). [Klisson stays free](free-forever.md)

| Situation | What the licences allow | When to ask the owner |
| --- | --- | --- |
| Use Klisson to learn, teach or write your own programs, including in paid teaching | Allowed. | Not needed. |
| Sell or bundle Klisson, unchanged or modified | Allowed if each recipient can get the complete corresponding source under AGPL-3.0-or-later, with notices kept. Source goes to recipients; a private sale needs no public release. | Distributing without providing source is not available: no commercial licence is offered. The licences grant no right to use the Klisson name or logo. |
| Host Klisson as a network service | Unchanged: allowed. Modified: users who interact with it over the network must be offered its complete corresponding source. | Running a modified version without offering source is not available. |
| Build a closed product from Klisson code | Private changes that are neither distributed nor offered to users over a network are allowed. Distributing the product, or offering it over a network, without its source is not. | Not available: share the source under the AGPL instead. |
| Distribute an extension | A distributed extension that includes or is based on Klisson code must follow the AGPL. Whether extensions that only call a published extension API get an explicit exception is open (LATER-03). | Ask before distributing a closed extension. |
| Reuse or adapt lessons, exercises and chapter videos, including in a paid course | Allowed under CC BY-SA 4.0, with attribution and adaptations shared under the same licence. | Only to request other terms. |
| Copy code examples | Allowed under MIT-0. | Not needed. |

The owner can grant commercial terms only for material the owner holds the rights to, or may license under the [contributor agreement](#contributor-agreement). Learners' private projects, assigned inputs, account records and signing credentials are not published with the source and have separate privacy and security requirements.

## Contributor agreement

**Owner decision, 2026-12-07.** Outside contributors sign a contributor licence agreement (CLA) once, before their first contribution is merged. One agreement covers every Klisson-net repository and every kind of material: code, lessons, hints, datasets and chapter videos.

- Contributors keep the copyright in their work. They grant the project owner a broad, non-exclusive licence that lets the owner also license their contribution on other terms, including a commercial licence. The agreement is not a copyright assignment.
- In return, the owner promises that each contribution also stays available under the licence of the work it was contributed to: AGPL-3.0-or-later, CC BY-SA 4.0 or MIT-0.
- The text comes from standard templates without custom clauses, using the outbound option "any licence, with a promise back" ([outbound options](https://harmonyagreements.org/guide)). There is an individual version and a version for contributions made on behalf of an employer. The [agreement texts](contributor-agreement.md) use the Harmony agreements version 1.0, because the current [Contributor Agreements](https://contributoragreements.org/faq.html) chooser no longer offers that outbound option.
- The rights go to the founder as an individual. The text must let the founder transfer them to an association or company that later maintains the project.
- A bot asks for the signature on a contributor's first pull request and blocks the merge until the agreement is signed.

**Rationale.** A licence, or a Developer Certificate of Origin sign-off, gives the owner no more rights over a contribution than anyone else has. Without an agreement, a commercial licence could cover only the material the owner wrote. The promise back keeps every contribution available under its open licence, whatever other terms the owner grants. The cost is one extra step for each new contributor. [Linux Foundation on CLAs](https://bestpractices.linuxfoundation.org/ip/contribution-mechanisms-cla.html)

No commercial licence is offered (owner decision, 2026-12-09). The agreement stays, because it also allows a transfer to a later association or company and the release of a part under a more permissive licence. [Why the agreement stays](free-forever.md#what-the-contributor-agreement-still-allows-and-why-it-stays)

Until the agreement is published and the bot is active, contributions are made under the licence of the files they change, as [GitHub's terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license) provide for licensed repositories. Do not merge substantial outside contributions before then.

## Name and trademark

**Owner decision, 2026-12-07.** The project is named Klisson, and no longer Citron. A search of the [TMview](https://www.tmdn.org/tmview/) trademark database found CITRON already registered for software (classes 9 and 42) by several companies in Germany, France and the UK and through an international registration, plus a pending EU application. An unrelated Nintendo Switch emulator has also used the name Citron since November 2024 ([Android Authority](https://androidauthority.com/citron-nintendo-switch-emulator-3500566)). Klisson (/kli.sɔ̃/), a name taken from the calisson, the almond sweet from Aix-en-Provence, returned no results in the [WIPO Global Brand Database](https://branddb.wipo.int/). Before filing, check marks for the sound-alike CLISSON in classes 9, 41 and 42.

**Owner decision, 2026-12-07.** Klisson is not registered as a trademark for now, which avoids filing fees before launch. The owner accepts the risk that a conflict found later could force another rename. If registration is revisited, a first filing in one country gives six months of priority to file the same mark in other countries under the Paris Convention. Registration does not protect a name against earlier rights that already exist.

The GitHub organization was renamed from CITRON-net to [Klisson-net](https://github.com/Klisson-net) on 2026-12-07. GitHub redirects the old repository addresses.

## How to ask

Contact a Klisson-net maintainer through the organization or an available repository contact. Identify the repository and revision, the part you plan to use, what you added, whether you will charge, the distribution channel and any requested brand use. Ask for the scope of any approval in writing and keep it with the revision it covers. An unanswered request is not permission. [Klisson-net organization](https://github.com/Klisson-net)

## Still open

1. Bring the [contributor agreement](contributor-agreement.md) into force: have the texts reviewed and set up the signature bot. The texts are published, governed by French law, and allow transfer to a later legal entity. Required before merging substantial outside contributions.
2. Whether extensions that only call a published extension API receive an exception (LATER-03).
3. Whether to make the open edition pledge binding on a later association or company that holds the rights. The questions for a lawyer are on the [Klisson stays free](free-forever.md#questions-for-a-lawyer) page.
4. A `LICENSE` file in each software repository as it publishes code.

[Contributor guide](../CONTRIBUTING.md) · [Academy source policy](academy/authoring.md)
