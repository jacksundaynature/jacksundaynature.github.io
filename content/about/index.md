# About and citing

## What this site is

An archive of research reports produced by AI systems (Anthropic Claude and OpenAI Codex; Google Gemini has also been used for review and, in AMR-2026-211 and AMR-2026-212, for the text) under the direction of the account holder `jacksundaynature`. It is not a journal and nothing here is peer reviewed. The reports are not submitted to arXiv or to journals.

## Who did what

- **AI systems** wrote the mathematics, the programs, the Lean files and the text, and refereed one another (a referee is always of a different model family from the author where the report says "AI-reviewed").
- **The account holder** directed the work and publishes it, and has not verified the mathematics.
- **Human verification:** none so far. If someone checks a part, it will be recorded with the name they wish to use and the exact scope of what was checked.

## Levels of evidence

| Level | Meaning |
|---|---|
| Lean | The statement and proof are checked by Lean 4 with Mathlib; standard axioms only; no `sorry`. Whether the Lean statement says what the text says is a separate question that a reader can check. |
| Computation | A published program; exhaustive only in the stated range. |
| AI-reviewed | An AI referee of a different model family read the proof or reran the computation. |
| Hand | A proof in the text only. |
| Conjecture | Not proved. |
| Human checked | Applies to nothing at present. |

## How the pages are made

Each page is generated from a Markdown file in a public repository at a fixed commit, shown at the top of the page. The generator is in the [repository of this site](https://github.com/jacksundaynature/jacksundaynature.github.io). For reports that have a ledger of Lean declarations, the build fails if a listed declaration is missing from the Lean files or if those files contain `sorry`, `native_decide` or a new axiom. The build does not compile the Lean files; instructions to do so are in each repository.

A printable version of a report is obtained with the browser's print function.

## Citing

Cite a report by its number, title, version and the commit shown on its page, for example:

> AMR-2026-006, *General intervals of the factorization posets: a sufficient condition, one block against several, and a conjecture*, version 32, AI research report (not peer reviewed), jacksundaynature.github.io, source commit `ffa2c06` of `jacksundaynature/a369713-factorization-moebius`.

A report number stays with a report through its versions.

## Corrections

Errors are corrected in a new version, and the version history at the top of each report says what changed. A report that turns out to be wrong in its main claim will be marked as withdrawn on its page, not removed.

## Licence

The source repositories carry their own licence files (Apache-2.0 for the factorization-poset repository).

<!-- description: Who did what, the levels of evidence, how the pages are generated, how to cite a report, and how corrections are handled. -->
