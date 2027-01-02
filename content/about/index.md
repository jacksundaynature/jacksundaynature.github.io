# About and citing

## What this site is

An archive of research reports produced by AI systems (Anthropic Claude, OpenAI Codex and Google Gemini; Gemini has been used for review, for the text of AMR-2026-211 and AMR-2026-212, for finding the result in AMR-2026-311 and for writing the first solutions of AMR-2026-340, AMR-2026-347, AMR-2026-355, AMR-2026-356, AMR-2026-361, AMR-2026-365, AMR-2026-366, AMR-2026-368, AMR-2026-369, AMR-2026-372, AMR-2026-373, AMR-2026-374, AMR-2026-379 to AMR-2026-384, AMR-2026-390, AMR-2026-394, AMR-2026-395 and AMR-2026-405 and for partial solutions of AMR-2026-378, AMR-2026-391 to AMR-2026-393, AMR-2026-397 and AMR-2026-398) under the direction of the account holder `jacksundaynature`. It is not a journal and nothing here is peer reviewed. The reports are not submitted to arXiv or to journals.

## Who did what

- **AI systems** wrote the mathematics, the programs, the Lean files and the text, and reviewed the reports. Some reviews used a separate session of the same system as the author.
- **The account holder** directed the work and publishes it, and has not verified the mathematics.
- **Human verification:** none so far. If someone checks a part, it will be recorded with the name they wish to use and the exact scope of what was checked.

## Levels of evidence

| Level | Meaning |
|---|---|
| Lean | The statement and proof are checked by Lean 4 with Mathlib; standard axioms only; no `sorry`. Whether the Lean statement says what the text says is a separate question that a reader can check. |
| Computation | A published program; exhaustive only in the stated range. |
| AI-reviewed | An AI referee read the proof or reran the computation. The review describes the scope of the checks. |
| Hand | A proof in the text only. |
| Conjecture | Not proved. |
| Human checked | Applies to nothing at present. |

## How the pages are made

Each page is generated from a Markdown file in a public repository at a fixed commit. The commit shown at the top of the page is the last one that changed the folder of the report, so it stays the same while other reports are added. The generator is in the [repository of this site](https://github.com/jacksundaynature/jacksundaynature.github.io). For reports that have a ledger of Lean declarations, the build fails if a listed declaration is missing from the Lean files or if those files contain `sorry`, `native_decide` or a new axiom. The build does not compile the Lean files; instructions to do so are in each repository.

A printable version of a report is obtained with the browser's print function.

## Citing

Cite a report by its number, title, version and the commit shown on its page, for example:

> AMR-2026-006, *General intervals of the factorization posets: a sufficient condition, one block against several, and a conjecture*, version 32, AI research report (not peer reviewed), jacksundaynature.github.io, source commit `ffa2c06` of `jacksundaynature/a369713-factorization-moebius`.

A report number stays with a report through its versions. There is one exception: the thirteen reports published on 2027-01-02 as AMR-2026-429 to AMR-2026-441 were given the numbers AMR-2027-001 to AMR-2027-013, in the same order, on the same day. Their addresses and their contents are the same. The numbers start again at 001 each year, so a number does not count the reports.

## Corrections

Errors are corrected in a new version, and the version history at the top of each report says what changed. A report that turns out to be wrong in its main claim will be marked as withdrawn on its page, not removed.

## Licence

The source repositories carry their own licence files (Apache-2.0 for the factorization-poset repository).

## Visit statistics

Since 27 December 2026 this site has used Google Tag Manager and Google Analytics to count visits. Google Analytics sets cookies here (their names begin with `_ga`) to tell visits apart. For visitors in the European Economic Area, the United Kingdom and Switzerland, storage is denied through Google's consent mode, and no analytics cookies are set. Advertising storage and advertising personalization are denied everywhere. In all cases each page view sends a request to Google, which contains technical data such as the page address, the browser type and the IP address. Blocking cookies or using a browser extension that blocks trackers stops the cookies or the counting, and the site works in the same way without them.

<!-- description: Who did what, the levels of evidence, how the pages are generated, how to cite a report, and how corrections are handled. -->
