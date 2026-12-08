# Contributor agreement

**Status: not yet in force.** The agreement texts are complete. They take effect once the owner turns on the signature bot. Until then, contributions are made under the licence of the files they change. [Licences and permissions](source-and-permissions.md#contributor-agreement)

Outside contributors sign once, before their first contribution is merged. One agreement covers every Klisson-net repository and every kind of material: code, lessons, hints, datasets and chapter videos. The project owner does not sign it.

| Who contributes | Agreement |
| --- | --- |
| You, on your own behalf | [Individual agreement](cla/individual.md) |
| You, as part of your job or on behalf of a company, school or other organization | [Entity agreement](cla/entity.md), signed by someone allowed to sign for the organization. Section 3(c) of the individual agreement also accepts the employer's written approval. |
| A learner under 18 | The individual agreement, signed by a parent or guardian (Section 3(c)). |

## What you agree to

This summary is not legal advice; the agreement text governs.

- You keep the copyright in your work and can still use it however you like (Section 2.1(a)).
- You give the project owner a non-exclusive licence to your contribution, and a patent licence for it, so the owner can license it on other terms, including a commercial licence (Sections 2.1 to 2.3).
- In return, the owner promises to also keep your contribution available under the licence that the work you contributed to used on the day you submitted it: AGPL-3.0-or-later, CC BY-SA 4.0 or MIT-0 (Section 2.3).
- You confirm that you have the right to contribute the work (Section 3).

## How to sign

Once the bot is active, it comments on your first pull request in any Klisson-net repository. Read the agreement, then sign with the link in that comment while signed in to GitHub. The pull request cannot be merged until you have signed.

For the entity agreement, the person signing for the organization fills in the "You" block, signs it and sends it to the owner by email as a PDF, to Celeste.VANDAMME@outlook.com. List the GitHub accounts that contribute for the organization. The owner records them so that the bot accepts their pull requests.

## Material you do not own

Submit only work you wrote yourself, or that your organization owns, as your contribution. For anything else, such as a library, an image, a dataset or text from another project:

1. Put it in a separate commit and pull request, with no changes of your own mixed in.
2. Mark the pull request description "Not a Contribution", and name the author, the source address and the licence.
3. Use only material whose licence is compatible with the files it joins. [Licences and permissions](source-and-permissions.md) · [Academy sources](academy/authoring.md)

A maintainer decides whether to accept it. Third-party material keeps its own licence and notices.

## Why these texts

**Choice of template.** The owner decided on 2026-12-07 to use standard templates without custom clauses, with the outbound option "any licence, with a promise back", in an individual and an entity version. The texts are the Harmony Contributor License Agreements version 1.0 with outbound Option Five. Only the options are selected and the placeholders filled. [Harmony agreements](https://www.harmonyagreements.org/agreements.html) · [Harmony guide](https://harmonyagreements.org/guide)

The current [Contributor Agreements chooser](https://contributoragreements.org/ca-cla-chooser/) (checked 2026-12-07, version `7b15a98`) no longer offers that outbound option. Its options limit the owner to listed open source licences, to the licences already in use, or to no outbound commitment at all. None of them allows a commercial licence and also promises the open licence back, so the Harmony template is used instead.

**Transfer to a later organization.** The copyright and patent licences are granted as "transferable" (Sections 2.1(b) and 2.2), and Section 6.3 allows the owner to assign the rights to a third party, such as an association or company that later maintains Klisson, on condition that it agrees in writing to the same obligations, including the promise back. A lawyer should still review the texts before they take effect.

**Licence of the texts.** The Harmony templates are licensed under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Each agreement file keeps that credit and is not covered by the handbook's CC BY-SA 4.0 licence.

## Before the agreement takes effect

The owner:

1. Fills in the owner's legal name and contact address, and the governing law in Section 6.1. Done on 2026-12-08: Simon Céleste VANDAMME, Celeste.VANDAMME@outlook.com, French law.
2. Has the texts reviewed, if possible by a lawyer.
3. Sets up the signature bot (below) and records the date the agreement takes effect on this page.
4. Changes the status line at the top of this page and of both texts.

## Setting up the signature bot

**Recommendation.** Use [CLA Assistant](https://cla-assistant.io/), which SAP hosts free of charge (source: [cla-assistant/cla-assistant](https://github.com/cla-assistant/cla-assistant), Apache-2.0). It checks every pull request in the linked repositories and stores who signed which version. Its GitHub Actions variant, [contributor-assistant/github-action](https://github.com/contributor-assistant/github-action), was archived on 2026-03-23, so it is not used. Test that disproves the choice: the hosted service fails to report a status on a test pull request, or its terms do not suit the project.

Steps for the owner, as organization owner:

1. Create a public GitHub Gist containing the final [individual agreement](cla/individual.md).
2. Sign in to cla-assistant.io with GitHub, choose **Configure CLA**, select the Klisson-net organization so every repository is covered, and link the Gist.
3. Add bots, such as Dependabot, and the owner's own account to the allow list, so that they are not asked to sign.
4. In each repository's branch rules for `main`, require the `license/cla` status check.
5. Open a test pull request from a second account to check the comment, the signature and the status check, then close it.
6. To change the agreement later, edit the Gist. CLA Assistant then asks contributors to sign the new version.

CLA Assistant stores each signer's GitHub account and signing time. Mention this wherever contributors are told about the agreement.

[Licences and permissions](source-and-permissions.md) · [Contributor guide](../CONTRIBUTING.md)
